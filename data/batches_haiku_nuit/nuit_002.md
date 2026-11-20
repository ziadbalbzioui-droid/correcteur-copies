# Lot 002 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_002.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Acidité des sols
Contexte et données : Acide fulvique (groupes entourés : alcool, acide carboxylique, cétone). Couples H2CO3/HCO3− (pKA1) et HCO3−/CO3^2− (pKA2). Figure 2 (diagramme de distribution) : espèce 1 majoritaire à pH faible, espèce 2 au milieu, espèce 3 à pH élevé ; les courbes 1 et 2 se croisent à pH ≈ 6,4. Terre de bruyère : pH ≈ 5. Chaulage avec Ca(OH)2 : solution S, m = 0,250 g dans V = 200 mL ; Ke = 1,00×10^−14 ; M(Ca(OH)2) = 74,0 g/mol ; 1 ha = 1,00×10^4 m² ; 1 t = 1,00×10^3 kg. Figure 3 : pour 100 g de terre, il faut n = 2,5 mmol d'ions calcium pour atteindre pH = 6,50. Masse de sol à chauler (en tonnes) : mc = 1,4×S×e (S en m², e en m). Parcelle de 1,00 ha traitée sur 10,0 cm, pH visé 6,50.

### Fiche `acidite-des-sols__Q5__006`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Expression inversée.

### Fiche `acidite-des-sols__Q5__007`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__008`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Expression inversée.

### Fiche `acidite-des-sols__Q5__009`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__010`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Expression inversée.

### Fiche `acidite-des-sols__Q5__011`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__012`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `acidite-des-sols__Q5__013`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Fait apparaître [H2O].

### Fiche `acidite-des-sols__Q5__014`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__015`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__016`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__017`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q6__002`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 = −log KA1.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.
    → à la place, l'élève commet cette erreur : Erreur de signe : pH = pKA1 − log(…).

### Fiche `acidite-des-sols__Q6__003`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Propriété log(a·b) = log a + log b.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__004`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__005`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.
    → à la place, l'élève commet cette erreur : Erreur de signe : pH = pKA1 − log(…).

### Fiche `acidite-des-sols__Q6__006`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__007`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 = −log KA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__008`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__009`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Propriété log(a·b) = log a + log b.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.
    → à la place, l'élève commet cette erreur : Erreur de signe : pH = pKA1 − log(…).

### Fiche `acidite-des-sols__Q6__010`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__011`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__012`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__013`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__014`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__015`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 = −log KA1.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Propriété log(a·b) = log a + log b.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.
    → à la place, l'élève commet cette erreur : Erreur de signe : pH = pKA1 − log(…).

### Fiche `acidite-des-sols__Q6__016`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__017`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 = −log KA1.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Propriété log(a·b) = log a + log b.
    → à la place, l'élève commet cette erreur : Écrit log(a/b) = log a / log b.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.
    → à la place, l'élève commet cette erreur : Erreur de signe : pH = pKA1 − log(…).

### Fiche `acidite-des-sols__Q7__002`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 1 et 2.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 2 et 3 (≈ 10,3).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__003`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 1 et 2.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 2 et 3 (≈ 10,3).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `acidite-des-sols__Q7__004`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__005`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__006`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 1 et 2.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 2 et 3 (≈ 10,3).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `acidite-des-sols__Q7__007`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `acidite-des-sols__Q7__008`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `acidite-des-sols__Q7__009`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `acidite-des-sols__Q7__010`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `acidite-des-sols__Q7__011`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__012`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__013`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__014`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__015`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pKA1 ≈ 6,4.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `acidite-des-sols__Q7__016`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA1.
    → à la place, l'élève commet cette erreur : Lecture sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q7__017`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 1 et 2.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 2 et 3 (≈ 10,3).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q8__002`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH < pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H2CO3.

### Fiche `acidite-des-sols__Q8__003`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH < pKA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H2CO3.
    → à la place, l'élève commet cette erreur : Répond HCO3−.

### Fiche `acidite-des-sols__Q8__004`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH < pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H2CO3.

### Fiche `acidite-des-sols__Q8__005`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH < pKA1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H2CO3.

### Fiche `acidite-des-sols__Q8__006`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH < pKA1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H2CO3.
    → à la place, l'élève commet cette erreur : Répond HCO3−.

### Fiche `acidite-des-sols__Q8__007`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH < pKA1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H2CO3.
