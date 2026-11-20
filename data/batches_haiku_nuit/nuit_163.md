# Lot 163 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_163.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Traitement des eaux d'un bassin d'orage
Contexte et données : Bouée instrumentée : son immersion ne doit pas dépasser 20 % de son volume. Vbouée = 6,7×10^−3 m³ ; m = 1,0 kg ; ρeau = 1,00×10^3 kg/m³ ; g = 9,81 N/kg ; A = ρf·Vf·g. Taux de dioxygène normal : 6 à 8 mg/L ; le taux est descendu à 4 mg/L. Aérateur à jet : conduite horizontale qui se rétrécit, dA = 55 mm, dB = 33 mm, vA = 5,6 m/s. Veau du bassin = 172 m³. Bernoulli : p + ½ρv² + ρgz = constante ; eau incompressible, régime permanent. Propositions pour le débit : DV = v/S ; DV = S·v ; DV = v²·S. L'eau doit être évacuée en moins de 2 h ; l'aérateur fait assimiler 6 mg de dioxygène par litre d'eau brassé.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__008`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Oriente la poussée vers le bas.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__009`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__010`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__011`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__012`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__013`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__014`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Oriente la poussée vers le bas.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__015`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__016`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Oriente la poussée vers le bas.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__017`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__002`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__003`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__004`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__005`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__006`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__007`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__008`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__009`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__010`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__011`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__012`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__013`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__014`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__015`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__016`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__017`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
    → à la place, l'élève commet cette erreur : Utilise le volume total de la bouée dans A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__002`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Rapport inversé (6,7).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__003`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__004`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 20 %.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__005`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Rapport inversé (6,7).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 20 %.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__006`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__007`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__008`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__009`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__010`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__011`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__012`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__013`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Rapport inversé (6,7).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__014`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__015`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Rapport inversé (6,7).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__016`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 20 % : condition respectée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__017`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 15 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__002`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités (DV en m³/s).
    → à la place, l'élève commet cette erreur : Choix sans analyse des unités.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : DV = S·v.
    → à la place, l'élève commet cette erreur : Choisit v²·S.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__003`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__004`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__005`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités (DV en m³/s).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : DV = S·v.
    → à la place, l'élève commet cette erreur : Choisit v²·S.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__006`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités (DV en m³/s).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__007`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__008`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__009`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : DV = S·v.
    → à la place, l'élève commet cette erreur : Choisit v²·S.
