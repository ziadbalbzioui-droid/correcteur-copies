# Lot 168 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_168.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `un-parfum-de-rose__Q7__002`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__003`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__004`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Aucune justification par la densité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `un-parfum-de-rose__Q7__005`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Place la phase organique en bas.

### Fiche `un-parfum-de-rose__Q7__006`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__007`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__008`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `un-parfum-de-rose__Q7__009`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Aucune justification par la densité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__010`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Place la phase organique en bas.

### Fiche `un-parfum-de-rose__Q7__011`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__012`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Place la phase organique en bas.

### Fiche `un-parfum-de-rose__Q7__013`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Aucune justification par la densité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Place la phase organique en bas.

### Fiche `un-parfum-de-rose__Q7__014`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Aucune justification par la densité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__015`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Aucune justification par la densité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__016`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique en haut, phase aqueuse en bas, contenus précisés.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `un-parfum-de-rose__Q7__017`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q8__002`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : VA laissé en mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `un-parfum-de-rose__Q8__003`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'ester.

### Fiche `un-parfum-de-rose__Q8__004`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `un-parfum-de-rose__Q8__005`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : VA laissé en mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__006`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : VA laissé en mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__007`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'ester.

### Fiche `un-parfum-de-rose__Q8__008`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'ester.

### Fiche `un-parfum-de-rose__Q8__009`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `un-parfum-de-rose__Q8__010`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__011`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : VA laissé en mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__012`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__013`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__014`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : VA laissé en mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__015`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__016`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__017`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(acide) = 5,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : VA laissé en mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `un-parfum-de-rose__Q9__002`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__003`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__004`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__005`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__006`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__007`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__008`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = CB·VE ≈ 3,3×10^−2 mol.

### Fiche `un-parfum-de-rose__Q9__009`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = CB·VE ≈ 3,3×10^−2 mol.

### Fiche `un-parfum-de-rose__Q9__010`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = CB·VE ≈ 3,3×10^−2 mol.

### Fiche `un-parfum-de-rose__Q9__011`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `un-parfum-de-rose__Q9__012`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__013`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Lit VE au point où pH = 7.

### Fiche `un-parfum-de-rose__Q9__014`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `un-parfum-de-rose__Q9__015`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = CB·VE ≈ 3,3×10^−2 mol.

### Fiche `un-parfum-de-rose__Q9__016`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = CB·VE ≈ 3,3×10^−2 mol.

### Fiche `un-parfum-de-rose__Q9__017`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

---
## Exercice : Une batterie comestible
Contexte et données : Pile comestible : électrode CA/R recouverte de 0,75 mg de riboflavine R (C17H20N4O6, M = 376,36 g/mol ; couple C17H18N4O6/C17H20N4O6) et électrode CA/Q recouverte de 0,60 mg de quercétine Q (C15H10O7, M = 302,24 g/mol ; couple C15H10O7/C15H12O7). Séparateur : film d'algue Nori imbibé d'une solution d'hydrogénosulfate de sodium. Fonctionnement : 0,65 V, 48 µA pendant Δt = 12 min. NA = 6,02×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. À l'électrode de quercétine : C15H10O7 + 2H+ + 2e− = C15H12O7. Figure 2 : courbe a croissante, courbe b décroissante (tension en fonction du temps). Figure 3 : capacité de la pile comestible ≈ 10 µAh. Figure 4 : pile NiMH de 1,2 V et 0,048 Wh.

### Fiche `une-batterie-comestible__Q1__002`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__003`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
