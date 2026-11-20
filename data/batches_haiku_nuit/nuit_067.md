# Lot 067 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_067.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La couleur des scarabées
Contexte et données : Carapace formée de couches transparentes alternées d'indice fort et faible, d'épaisseur e. On ne considère que l'interférence entre les deux premiers rayons réfléchis. nfort = 1,7. Différence de chemin optique (incidence normale) : δ = 2·nfort·e − λ/2. Compatibilité : |x − xref|/u(x). Couleurs : 470 nm bleu ; 530 nm vert ; 590 nm jaune ; 750 nm rouge. On prend l'ordre k = 0. Figure 3 (scarabée vert) : 9 couches s'étendent sur d = 1,9 cm, et l'échelle de 1 µm mesure 2,6 cm. Programme Python : la ligne 8 tire aléatoirement d dans un intervalle (rd.uniform(a, b, Nsim), en cm) ; la ligne 11 calcule e en multipliant par 1 000 un résultat en µm ; sortie : u(e) = 2,557… nm et e_moyen = 75,48… nm. Figure 5, zone 2 : 9 couches sur 1,9 cm, avec une échelle de 1 µm mesurant 1,8 cm.

### Fiche `la-couleur-des-scarabees__Q7__008`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Conversion cm → m.

### Fiche `la-couleur-des-scarabees__Q7__009`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__010`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Dit que 1 000 est le nombre de simulations.

### Fiche `la-couleur-des-scarabees__Q7__011`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__012`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Dit que 1 000 est le nombre de simulations.

### Fiche `la-couleur-des-scarabees__Q7__013`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__014`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__015`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__016`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Dit que 1 000 est le nombre de simulations.

### Fiche `la-couleur-des-scarabees__Q7__017`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Conversion cm → m.

### Fiche `la-couleur-des-scarabees__Q8__002`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__003`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Conclut incompatible car 75 ≠ 78.

### Fiche `la-couleur-des-scarabees__Q8__004`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__005`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Conclut incompatible car 75 ≠ 78.

### Fiche `la-couleur-des-scarabees__Q8__006`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__007`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__008`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__009`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-couleur-des-scarabees__Q8__010`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Conclut incompatible car 75 ≠ 78.

### Fiche `la-couleur-des-scarabees__Q8__011`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__012`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Conclut incompatible car 75 ≠ 78.

### Fiche `la-couleur-des-scarabees__Q8__013`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__014`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__015`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-couleur-des-scarabees__Q8__016`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 < 2 : compatible.

### Fiche `la-couleur-des-scarabees__Q8__017`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = 75 ± 3 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-couleur-des-scarabees__Q9__002`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__003`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-couleur-des-scarabees__Q9__004`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__005`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__006`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__007`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__008`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__009`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : λ = 2·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__010`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : λ = 2·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__011`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__012`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : Utilise l'échelle de la figure 3 (2,6 cm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__013`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__014`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure de plusieurs couches avec la bonne échelle.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : λ = 2·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__015`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

### Fiche `la-couleur-des-scarabees__Q9__016`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 1,2×10^2 nm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__017`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : λ = 2·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

---
## Exercice : La face cachée de la Lune
Contexte et données : G = 6,67×10^−11 SI ; ML = 7,34×10^22 kg ; MT = 5,97×10^24 kg ; RL = 1,74×10^6 m ; dT-L = 384 400 km ; distance Terre–satellite relais Queqiao 2 : 449 600 km ; distance Queqiao 2–sonde Chang'e 6 : 65 000 km ; c = 3,00×10^8 m/s. Lune modélisée par un point L en orbite circulaire, référentiel géocentrique galiléen, interaction Terre–Lune seule. La Lune tourne sur elle-même en environ 28 jours. Bande UHF : 300 à 3 000 MHz ; micro-ondes : longueurs d'onde d'environ 1 mm à 1 m. Radon 222 (Rn, Z = 86) issu de U238 via le radium 226 (Ra, Z = 88). Demi-vies : U238 4,5 milliards d'années ; Ra226 1 600 ans ; Rn222 4 jours. Mesures de Chang'e 6 : activité du radon constante.

### Fiche `la-face-cachee-de-la-lune__Q10__002`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.

### Fiche `la-face-cachee-de-la-lune__Q10__003`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.

### Fiche `la-face-cachee-de-la-lune__Q10__004`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.

### Fiche `la-face-cachee-de-la-lune__Q10__005`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.

### Fiche `la-face-cachee-de-la-lune__Q10__006`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.

### Fiche `la-face-cachee-de-la-lune__Q10__007`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__008`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__009`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.
