# Lot 028 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_028.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Datation d'une roche lunaire (Apollo 17)
Contexte et données : Datation par la méthode rubidium-strontium d'une roche lunaire rapportée par Apollo 17. Noyaux : Rb-86 (Z=37, A=86), Rb-87 (Z=37, A=87), Sr-86 (Z=38, A=86), Sr-87 (Z=38, A=87). Demi-vie du rubidium 87 : t1/2 = 4,88×10^10 ans. Le rubidium 87 se désintègre en strontium 87 stable. Loi de décroissance (relation 1) : N(t) = N0·exp(−λt). Modélisation des mesures (figure 1) : y = 0,0650·x + 0,6990 avec y = N(Sr87)/N(Sr86) et x = N(Rb87)/N(Sr86). Relation théorique : y = (exp(λ·tR) − 1)·x + [N(Sr87)/N(Sr86)]0.

### Fiche `datation__Q1__010`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__011`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Choisit (Rb-86 ; Sr-86) parce qu'ils ont le même nombre 86.

### Fiche `datation__Q1__012`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__013`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Donne la bonne paire sans aucune justification.

### Fiche `datation__Q1__014`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__015`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Choisit (Rb-86 ; Sr-86) parce qu'ils ont le même nombre 86.

### Fiche `datation__Q1__016`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__017`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q2__002`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__003`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__004`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__005`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__006`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des lois de conservation (charge et nombre de masse).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `datation__Q2__007`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Fait apparaître une particule alpha He(4,2).

### Fiche `datation__Q2__008`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Écrit un positon e(0,+1) au lieu d'un électron (erreur de signe sur Z).

### Fiche `datation__Q2__009`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des lois de conservation (charge et nombre de masse).
    → à la place, l'élève commet cette erreur : Écrit l'équation sans mentionner ni vérifier les lois de conservation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__010`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des lois de conservation (charge et nombre de masse).
    → à la place, l'élève commet cette erreur : Écrit l'équation sans mentionner ni vérifier les lois de conservation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Fait apparaître une particule alpha He(4,2).

### Fiche `datation__Q2__011`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__012`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `datation__Q2__013`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__014`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__015`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des lois de conservation (charge et nombre de masse).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Fait apparaître une particule alpha He(4,2).

### Fiche `datation__Q2__016`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__017`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q3__002`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Nomme la particule « neutron » ou « proton ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__003`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Nomme la particule « neutron » ou « proton ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__004`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Nomme la particule « neutron » ou « proton ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__005`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Écrit « radioactivité bêta » sans préciser le signe.

### Fiche `datation__Q3__006`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Nomme la particule « neutron » ou « proton ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Écrit « radioactivité bêta » sans préciser le signe.

### Fiche `datation__Q3__007`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__008`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__009`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__010`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Écrit « radioactivité bêta » sans préciser le signe.

### Fiche `datation__Q3__011`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Annonce une radioactivité β+.

### Fiche `datation__Q3__012`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Annonce une radioactivité β+.

### Fiche `datation__Q3__013`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__014`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q3__015`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.

### Fiche `datation__Q3__016`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Nomme la particule « neutron » ou « proton ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Écrit « radioactivité bêta » sans préciser le signe.

### Fiche `datation__Q3__017`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation__Q4__002`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `datation__Q4__003`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__004`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Parle de « la moitié de la durée de vie » de l'élément.

### Fiche `datation__Q4__005`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Dit « le temps pour que tous les noyaux se désintègrent ».

### Fiche `datation__Q4__006`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__007`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__008`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Parle de « la moitié de la durée de vie » de l'élément.

### Fiche `datation__Q4__009`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__010`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__011`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Dit « le temps pour que tous les noyaux se désintègrent ».
