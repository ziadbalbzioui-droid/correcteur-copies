# Lot 065 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_065.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-couleur-des-scarabees__Q1__004`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = (k + ½)·λ.

### Fiche `la-couleur-des-scarabees__Q1__005`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__006`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__007`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__008`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = (k + ½)·λ.

### Fiche `la-couleur-des-scarabees__Q1__009`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__010`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__011`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__012`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = (k + ½)·λ.

### Fiche `la-couleur-des-scarabees__Q1__013`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = (k + ½)·λ.

### Fiche `la-couleur-des-scarabees__Q1__014`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__015`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__016`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = (k + ½)·λ.

### Fiche `la-couleur-des-scarabees__Q1__017`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q2__002`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans calcul.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__003`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans calcul.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q2__004`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__005`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__006`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-couleur-des-scarabees__Q2__007`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q2__008`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__009`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__010`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__011`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__012`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q2__013`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__014`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q2__015`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__016`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans calcul.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q2__017`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité δ = k·λ avec l'expression de δ.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans calcul.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q3__002`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__003`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Oublie le ½ (e = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `la-couleur-des-scarabees__Q3__004`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `la-couleur-des-scarabees__Q3__005`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `la-couleur-des-scarabees__Q3__006`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__007`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `la-couleur-des-scarabees__Q3__008`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Oublie le ½ (e = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__009`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__010`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Oublie le ½ (e = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__011`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__012`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 78 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__013`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 78 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__014`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Calcule λ/(2nfort) = 156 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__015`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Calcule λ/(2nfort) = 156 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `la-couleur-des-scarabees__Q3__016`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 78 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q3__017`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 78 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur verte.

### Fiche `la-couleur-des-scarabees__Q4__002`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Utilise l'échelle à l'envers.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__003`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Mesure une seule couche.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Utilise l'échelle à l'envers.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__004`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__005`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Utilise l'échelle à l'envers.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.
