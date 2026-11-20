# Lot 059 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_059.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__008`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éjection d'électrons d'un métal sous l'effet de la lumière.
    → à la place, l'élève commet cette erreur : Dit que le métal émet des photons quand on l'éclaire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).
    → à la place, l'élève commet cette erreur : Affirme que c'est l'intensité lumineuse qui permet l'éjection.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__009`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éjection d'électrons d'un métal sous l'effet de la lumière.
    → à la place, l'élève commet cette erreur : Dit que le métal émet des photons quand on l'éclaire.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__010`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).
    → à la place, l'élève commet cette erreur : Affirme que c'est l'intensité lumineuse qui permet l'éjection.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__011`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éjection d'électrons d'un métal sous l'effet de la lumière.
    → à la place, l'élève commet cette erreur : Dit que le métal émet des photons quand on l'éclaire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).
    → à la place, l'élève commet cette erreur : Affirme que c'est l'intensité lumineuse qui permet l'éjection.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__012`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).
    → à la place, l'élève commet cette erreur : Affirme que c'est l'intensité lumineuse qui permet l'éjection.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__013`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éjection d'électrons d'un métal sous l'effet de la lumière.
    → à la place, l'élève commet cette erreur : Dit que le métal émet des photons quand on l'éclaire.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__014`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__015`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__016`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__017`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éjection d'électrons d'un métal sous l'effet de la lumière.
    → à la place, l'élève commet cette erreur : Dit que le métal émet des photons quand on l'éclaire.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__002`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité Hz (ou s^−1) et 2 chiffres significatifs.
    → à la place, l'élève commet cette erreur : Donne le résultat en J ou sans unité.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__003`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité Hz (ou s^−1) et 2 chiffres significatifs.
    → à la place, l'élève commet cette erreur : Donne le résultat en J ou sans unité.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__004`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__005`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__006`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
    → à la place, l'élève commet cette erreur : Écrit νS = h/Wext.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J et valeur ≈ 1,0×10^15.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité Hz (ou s^−1) et 2 chiffres significatifs.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__007`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J et valeur ≈ 1,0×10^15.
    → à la place, l'élève commet cette erreur : Oublie la conversion eV → J (résultat ≈ 6,5×10^33 Hz).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__008`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__009`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité Hz (ou s^−1) et 2 chiffres significatifs.
    → à la place, l'élève commet cette erreur : Donne le résultat en J ou sans unité.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__010`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__011`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__012`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
    → à la place, l'élève commet cette erreur : Écrit νS = h/Wext.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__013`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J et valeur ≈ 1,0×10^15.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__014`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J et valeur ≈ 1,0×10^15.
    → à la place, l'élève commet cette erreur : Oublie la conversion eV → J (résultat ≈ 6,5×10^33 Hz).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__015`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__016`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : νS = Wext/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__017`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__002`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__003`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__004`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__005`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : λ = c·νS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (2,9×10^−5 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__006`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (2,9×10^−5 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__007`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : λ = c·νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__008`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__009`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__010`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine ultraviolet justifié (λ < 400 nm).
    → à la place, l'élève commet cette erreur : Annonce le domaine infrarouge.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__011`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__012`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__013`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__014`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine ultraviolet justifié (λ < 400 nm).
    → à la place, l'élève commet cette erreur : Annonce le domaine infrarouge.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__015`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__016`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (2,9×10^−5 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine ultraviolet justifié (λ < 400 nm).
    → à la place, l'élève commet cette erreur : Annonce le domaine infrarouge.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__017`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__002`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : λ < λS donc énergie plus faible.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion explicite : énergie du photon suffisante, effet produit.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__003`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : λ < λS donc énergie plus faible.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion explicite : énergie du photon suffisante, effet produit.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__004`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion explicite : énergie du photon suffisante, effet produit.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__005`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : λ < λS donc énergie plus faible.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion explicite : énergie du photon suffisante, effet produit.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__006`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion explicite : énergie du photon suffisante, effet produit.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__007`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion explicite : énergie du photon suffisante, effet produit.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__008`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion explicite : énergie du photon suffisante, effet produit.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__009`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion explicite : énergie du photon suffisante, effet produit.
    → à la place, l'élève commet cette erreur : Affirme sans comparer à aucune grandeur seuil.
