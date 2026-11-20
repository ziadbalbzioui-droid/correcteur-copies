# Lot 150 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_150.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Satellites de communication
Contexte et données : Satellite de masse m sur orbite circulaire géostationnaire d'altitude h, soumis uniquement à la force gravitationnelle de la Terre (centre O, masse MT, rayon RT). Repère de Frenet (S, uN, uT). Document : les satellites géostationnaires survolent toujours la même zone (antenne fixe, large couverture, peu de satellites suffisent) ; les satellites LEO (400 à 1 000 km) ont un délai de transmission plus court mais il en faut des milliers (encombrement, pannes, débris, impact environnemental). Figure 1 : T² en fonction de r³ est une droite passant par l'origine, coefficient directeur k = 9,85×10^−14 s²·m^−3. Données : G = 6,67×10^−11 SI ; RT = 6,38×10^3 km ; période de rotation de la Terre TT = 23 h 56 min 4 s ; c = 3,00×10^8 m/s.

### Fiche `satellites-de-communication__Q1__014`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.
    → à la place, l'élève commet cette erreur : Répond « héliocentrique ».

### Fiche `satellites-de-communication__Q1__015`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__016`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__017`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.
    → à la place, l'élève commet cette erreur : Répond « héliocentrique ».

### Fiche `satellites-de-communication__Q3__002`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `satellites-de-communication__Q3__003`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Distance non élevée au carré.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__004`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__005`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__006`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Utilise h² au lieu de (RT + h)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__007`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__008`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `satellites-de-communication__Q3__009`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__010`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Utilise h² au lieu de (RT + h)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__011`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__012`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Distance non élevée au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).
    → à la place, l'élève commet cette erreur : Écrit −uN ou uT.

### Fiche `satellites-de-communication__Q3__013`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).
    → à la place, l'élève commet cette erreur : Écrit −uN ou uT.

### Fiche `satellites-de-communication__Q3__014`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Distance non élevée au carré.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__015`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).
    → à la place, l'élève commet cette erreur : Écrit −uN ou uT.

### Fiche `satellites-de-communication__Q3__016`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Utilise h² au lieu de (RT + h)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q3__017`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction et sens : +uN (vers le centre).
    → à la place, l'élève commet cette erreur : Écrit −uN ou uT.

### Fiche `satellites-de-communication__Q4__002`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__003`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.

### Fiche `satellites-de-communication__Q4__004`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `satellites-de-communication__Q4__005`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Oublie de préciser le système et le référentiel.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__006`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.

### Fiche `satellites-de-communication__Q4__007`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__008`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.

### Fiche `satellites-de-communication__Q4__009`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__010`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Oublie de préciser le système et le référentiel.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__011`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Oublie de préciser le système et le référentiel.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__012`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__013`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Oublie de préciser le système et le référentiel.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = G·MT/(RT+h)² · uN.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__014`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q4__015`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.

### Fiche `satellites-de-communication__Q4__016`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Oublie de préciser le système et le référentiel.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Confond les composantes : (dv/dt) sur uN.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `satellites-de-communication__Q4__017`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen, 2e loi de Newton appliquée.
    → à la place, l'élève commet cette erreur : Oublie de préciser le système et le référentiel.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.
    → à la place, l'élève commet cette erreur : Affirme « uniforme car circulaire » sans identification.

### Fiche `satellites-de-communication__Q5__002`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confond avec la période de rotation du satellite sur lui-même.

### Fiche `satellites-de-communication__Q5__003`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__004`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__005`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__006`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confond avec la période de rotation du satellite sur lui-même.

### Fiche `satellites-de-communication__Q5__007`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__008`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `satellites-de-communication__Q5__009`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confond avec la période de rotation du satellite sur lui-même.

### Fiche `satellites-de-communication__Q5__010`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__011`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `satellites-de-communication__Q5__012`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__013`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confond avec la période de rotation du satellite sur lui-même.

### Fiche `satellites-de-communication__Q5__014`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__015`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.
