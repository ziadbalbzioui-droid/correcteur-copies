# Lot 066 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_066.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-couleur-des-scarabees__Q4__006`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__007`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__008`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-couleur-des-scarabees__Q4__009`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Mesure une seule couche.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__010`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__011`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Mesure une seule couche.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-couleur-des-scarabees__Q4__012`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__013`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-couleur-des-scarabees__Q4__014`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q4__015`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-couleur-des-scarabees__Q4__016`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Utilise l'échelle à l'envers.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-couleur-des-scarabees__Q4__017`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesurer plusieurs couches pour gagner en précision.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
    → à la place, l'élève commet cette erreur : Utilise l'échelle à l'envers.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-couleur-des-scarabees__Q5__002`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__003`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__004`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une source d'incertitude pertinente.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `la-couleur-des-scarabees__Q5__005`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__006`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__007`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une source d'incertitude pertinente.
    → à la place, l'élève commet cette erreur : Cite la longueur d'onde de la lumière.

### Fiche `la-couleur-des-scarabees__Q5__008`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__009`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__010`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une source d'incertitude pertinente.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `la-couleur-des-scarabees__Q5__011`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__012`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__013`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__014`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__015`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__016`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une source d'incertitude pertinente.

### Fiche `la-couleur-des-scarabees__Q5__017`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une source d'incertitude pertinente.
    → à la place, l'élève commet cette erreur : Cite la longueur d'onde de la lumière.

### Fiche `la-couleur-des-scarabees__Q6__002`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Intervalle non centré (0 à 1,9).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__003`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__004`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__005`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Intervalle en µm ou en nm.

### Fiche `la-couleur-des-scarabees__Q6__006`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-couleur-des-scarabees__Q6__007`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-couleur-des-scarabees__Q6__008`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Intervalle non centré (0 à 1,9).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__009`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Intervalle non centré (0 à 1,9).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__010`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__011`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__012`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Intervalle en µm ou en nm.

### Fiche `la-couleur-des-scarabees__Q6__013`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Intervalle non centré (0 à 1,9).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__014`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__015`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Intervalle non centré (0 à 1,9).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `la-couleur-des-scarabees__Q6__016`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q6__017`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Intervalle en µm ou en nm.

### Fiche `la-couleur-des-scarabees__Q7__002`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__003`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Conversion cm → m.

### Fiche `la-couleur-des-scarabees__Q7__004`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__005`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__006`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__007`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).
    → à la place, l'élève commet cette erreur : Dit que 1 000 est le nombre de simulations.
