# Lot 167 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_167.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Un parfum de rose
Contexte et données : Géraniol G (alcool, groupe hydroxyle entouré sur la représentation) et éthanoate de géranyle EG (ester). Table IR : O–H alcool 3 200–3 700 cm^−1 (forte) ; O–H acide 2 500–3 200 (très large) ; C–H 2 800–3 300 ; C=O 1 700–1 800 (forte, fine). Figure 1 : spectre avec une bande forte et fine vers 1 740 cm^−1 et aucune bande large entre 3 200 et 3 700 cm^−1. MG = 154,25 g/mol ; MEG = 196,29 g/mol ; densités : solution d'acide ≈ 1,0 ; géraniol 0,89 ; EG 0,92. Mécanisme en 5 étapes : H+ consommé à l'étape 1 et régénéré à l'étape 5 ; l'étape 4 libère une espèce A. Protocole : VA = 50 mL d'acide éthanoïque à CA = 1,0 mol/L + mG = 7,7 g de géraniol, deux gouttes d'acide sulfurique, chauffage à 55 °C pendant 2 h, puis séparation des phases dans une ampoule à décanter. Titrage de l'acide restant dans la phase aqueuse par la soude CB = 1,0 mol/L : VE = 32,8 mL (méthode des tangentes). Parfum : dose sans risque < 17,75 mg de géraniol par kg ; 0,001 % en masse de géraniol ; 0,15 mL par pulvérisation ; densité du parfum 0,84 ; personne de 65 kg.

### Fiche `un-parfum-de-rose__Q2__016`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__017`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q3__002`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__003`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Dit qu'un catalyseur augmente le rendement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__004`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__005`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__006`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Dit qu'un catalyseur augmente le rendement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__007`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H+ (consommé à l'étape 1, régénéré à l'étape 5).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `un-parfum-de-rose__Q3__008`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__009`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__010`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H+ (consommé à l'étape 1, régénéré à l'étape 5).
    → à la place, l'élève commet cette erreur : Désigne le géraniol comme catalyseur.

### Fiche `un-parfum-de-rose__Q3__011`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__012`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__013`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__014`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Dit qu'un catalyseur augmente le rendement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__015`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__016`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__017`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q5__002`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : A = H3O+.

### Fiche `un-parfum-de-rose__Q5__003`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__004`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `un-parfum-de-rose__Q5__005`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `un-parfum-de-rose__Q5__006`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__007`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__008`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : A = H3O+.

### Fiche `un-parfum-de-rose__Q5__009`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__010`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : A = H3O+.

### Fiche `un-parfum-de-rose__Q5__011`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__012`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__013`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__014`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `un-parfum-de-rose__Q5__015`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__016`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__017`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q6__002`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__003`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__004`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Dit que le chauffage rend la réaction totale.

### Fiche `un-parfum-de-rose__Q6__005`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__006`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `un-parfum-de-rose__Q6__007`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__008`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__009`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__010`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `un-parfum-de-rose__Q6__011`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__012`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Dit que le chauffage rend la réaction totale.

### Fiche `un-parfum-de-rose__Q6__013`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__014`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Dit que le chauffage rend la réaction totale.

### Fiche `un-parfum-de-rose__Q6__015`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Dit que le chauffage rend la réaction totale.

### Fiche `un-parfum-de-rose__Q6__016`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q6__017`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Dit que le chauffage rend la réaction totale.
