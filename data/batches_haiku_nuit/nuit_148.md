# Lot 148 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_148.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Radar pédagogique équipé d'un panneau solaire
Contexte et données : Panneau photovoltaïque 850 mm × 950 mm, rendement annoncé 20 % ; Plum = E×S ; éclairement moyen E = 600 W/m². Figure 3 : sur la courbe P(U) à 600 W/m², le maximum vaut 100 W. Modèle de radar en classe : émetteur et récepteur d'ultrasons fixes, plaque sur un chariot à vitesse constante. Température 21,0 °C, donc v(son) = 344,25 m/s (tableau). Δf = 2·fE·vchariot/v. Chronophotographie (figure 7) : 13 intervalles entre t0 = 0 et t13 = 0,429 s ; positions x6 = 19,8 mm, x8 = 26,2 mm, x10 = 32,8 mm, x12 = 39,3 mm. Figure 8a (courbe A) : points à peu près constants autour de 0,096 m/s ; figure 8b (courbe B) : droite passant par l'origine et par le point (0,25 s ; 0,024 m). Figure 9 (chariot immobile) : 5 périodes du signal reçu entre 20 µs et 138 µs. Chariot en mouvement vers le radar : Δf = 22,7 Hz.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__010`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
    → à la place, l'élève commet cette erreur : Parle d'un changement de vitesse de l'onde.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens du décalage (rapprochement → fréquence plus élevée).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__011`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
    → à la place, l'élève commet cette erreur : Parle d'un changement de vitesse de l'onde.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens du décalage (rapprochement → fréquence plus élevée).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__012`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens du décalage (rapprochement → fréquence plus élevée).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__013`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens du décalage (rapprochement → fréquence plus élevée).
    → à la place, l'élève commet cette erreur : Inverse le sens du décalage.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__014`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens du décalage (rapprochement → fréquence plus élevée).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__015`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens du décalage (rapprochement → fréquence plus élevée).
    → à la place, l'élève commet cette erreur : Inverse le sens du décalage.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__016`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens du décalage (rapprochement → fréquence plus élevée).
    → à la place, l'élève commet cette erreur : Inverse le sens du décalage.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__017`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
    → à la place, l'élève commet cette erreur : Parle d'un changement de vitesse de l'onde.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens du décalage (rapprochement → fréquence plus élevée).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__002`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__003`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
    → à la place, l'élève commet cette erreur : Prend 0,429 s comme intervalle.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Garde les positions en cm sans le dire.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__004`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
    → à la place, l'élève commet cette erreur : Divise x7 par t7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Garde les positions en cm sans le dire.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__005`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Garde les positions en cm sans le dire.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__006`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__007`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__008`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
    → à la place, l'élève commet cette erreur : Prend 0,429 s comme intervalle.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__009`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Garde les positions en cm sans le dire.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__010`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__011`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__012`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__013`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__014`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__015`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
    → à la place, l'élève commet cette erreur : Prend 0,429 s comme intervalle.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__016`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v11 ≈ 9,9×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__017`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−3/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−3/0,066 ≈ 9,85×10^−2 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__002`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification appuyée sur les valeurs des figures.
    → à la place, l'élève commet cette erreur : Associe sans justification.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__003`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification appuyée sur les valeurs des figures.
    → à la place, l'élève commet cette erreur : Associe sans justification.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__004`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__005`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification appuyée sur les valeurs des figures.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__006`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = x justifié (croissante).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification appuyée sur les valeurs des figures.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__007`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = x justifié (croissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__008`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__009`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__010`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification appuyée sur les valeurs des figures.
    → à la place, l'élève commet cette erreur : Associe sans justification.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__011`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__012`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__013`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = x justifié (croissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__014`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__015`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__016`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__017`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = vx justifié (valeurs proches de Q4, constantes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__002`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__003`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de lecture correct (0,25 s ; 0,024 m).
    → à la place, l'élève commet cette erreur : Lecture d'un point hors de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,6×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcule t/x.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__004`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__005`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__006`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__007`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de lecture correct (0,25 s ; 0,024 m).
    → à la place, l'élève commet cette erreur : Lecture d'un point hors de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__008`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__009`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__010`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__011`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de lecture correct (0,25 s ; 0,024 m).
    → à la place, l'élève commet cette erreur : Lecture d'un point hors de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,6×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
