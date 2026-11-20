# Lot 139 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_139.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Physique et raccordements routiers
Contexte et données : Une clothoïde raccorde une ligne droite à un arc de cercle : l'accélération y augmente linéairement avec le temps jusqu'à une valeur maximale constante sur l'arc de cercle. Figure 2 : sur la portion rectiligne OP, l'accélération est nulle. Référentiel terrestre galiléen. Véhicule assimilé à un point M, vitesse de norme constante v = 15,0 m/s. Programme Python : lignes 11 et 12, vx.append((x[i+1]-x[i])/dt) et vy.append((y[i+1]-y[i])/dt). Tableau (t en s ; a en m/s²) : 1,50 → 0,1587 ; 3,00 → 0,3218 ; 4,50 → 0,4824 ; 6,00 → 0,6411 ; 7,50 → 0,8070 ; 9,00 → 0,9506. Arc de cercle de centre C et de rayon r = 75,0 m. Forces : poids P, réaction R de la chaussée, frottement f (dans le plan vertical perpendiculaire à la route) ; cinq schémas proposés, seul le schéma 5 montre P et R qui se compensent et f dirigée vers C. Véhicule de 1 200 kg : f maximale de 10 400 N sur chaussée sèche et de 7 200 N sur chaussée humide. Plusieurs panneaux de limitation de vitesse sont proposés.

### Fiche `physique-et-raccordement-routier__Q8__008`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

### Fiche `physique-et-raccordement-routier__Q8__009`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
    → à la place, l'élève commet cette erreur : Oublie la racine carrée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__010`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `physique-et-raccordement-routier__Q8__011`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__012`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__013`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
    → à la place, l'élève commet cette erreur : Oublie la racine carrée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__014`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

### Fiche `physique-et-raccordement-routier__Q8__015`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
    → à la place, l'élève commet cette erreur : Oublie la racine carrée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

### Fiche `physique-et-raccordement-routier__Q8__016`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

### Fiche `physique-et-raccordement-routier__Q8__017`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

---
## Exercice : Phytoremédiation
Contexte et données : Dépollution d'un sol viticole contenant du cuivre. M(Cu) = 63,5 g/mol ; teneur limite pour l'agriculture biologique mt = 150 mg/kg de terre ; masse de cuivre extraite par cycle de culture me = 90 mg/kg. Protocole : 1 kg de terre dans 1 L d'eau, filtration, solution S0 (1 L). V1 = 50,0 mL de S0 + iodure de potassium en excès : 2Cu2+ + 4I− → 2CuI(s) + I2. Le diiode est titré par le thiosulfate c2 = 2,0×10^−2 mol/L : I2 + 2S2O3^2− → 2I− + S4O6^2− ; VE = 15,0 mL.

### Fiche `phytoremediation__Q1__002`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand la solution change de couleur ».

### Fiche `phytoremediation__Q1__003`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q1__004`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand les quantités des deux réactifs sont égales ».

### Fiche `phytoremediation__Q1__005`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `phytoremediation__Q1__006`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand la solution change de couleur ».

### Fiche `phytoremediation__Q1__007`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand les quantités des deux réactifs sont égales ».

### Fiche `phytoremediation__Q1__008`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand la solution change de couleur ».

### Fiche `phytoremediation__Q1__009`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand les quantités des deux réactifs sont égales ».

### Fiche `phytoremediation__Q1__010`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q1__011`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `phytoremediation__Q1__012`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `phytoremediation__Q1__013`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q1__014`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q1__015`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q1__016`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand les quantités des deux réactifs sont égales ».

### Fiche `phytoremediation__Q1__017`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q2__002`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `phytoremediation__Q2__003`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__004`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__005`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `phytoremediation__Q2__006`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `phytoremediation__Q2__007`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__008`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__009`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `phytoremediation__Q2__010`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `phytoremediation__Q2__011`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__012`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__013`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__014`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__015`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__016`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__017`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S2O3^2− réducteur (cède des électrons).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `phytoremediation__Q3__002`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.

### Fiche `phytoremediation__Q3__003`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(I2) = n(S2O3^2−)/2.
    → à la place, l'élève commet cette erreur : n(I2) = n(S2O3^2−).

### Fiche `phytoremediation__Q3__004`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(I2) = n(S2O3^2−)/2.
    → à la place, l'élève commet cette erreur : n(I2) = n(S2O3^2−).

### Fiche `phytoremediation__Q3__005`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.

### Fiche `phytoremediation__Q3__006`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.

### Fiche `phytoremediation__Q3__007`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.

### Fiche `phytoremediation__Q3__008`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(I2) = n(S2O3^2−)/2.
    → à la place, l'élève commet cette erreur : n(I2) = 2·n(S2O3^2−).

### Fiche `phytoremediation__Q3__009`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.
