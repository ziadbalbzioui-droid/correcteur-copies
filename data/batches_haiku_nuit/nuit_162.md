# Lot 162 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_162.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__006`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Utilise 6 mg/L au lieu de 2 mg/L (1 032 g).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__007`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__008`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__009`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion m³ → L et m = 344 g.
    → à la place, l'élève commet cette erreur : Oublie la conversion m³ → L.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__010`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__011`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__012`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__013`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Utilise 6 mg/L au lieu de 2 mg/L (1 032 g).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion m³ → L et m = 344 g.
    → à la place, l'élève commet cette erreur : Oublie la conversion m³ → L.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__014`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Utilise 6 mg/L au lieu de 2 mg/L (1 032 g).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__015`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__016`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Utilise 6 mg/L au lieu de 2 mg/L (1 032 g).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion m³ → L et m = 344 g.
    → à la place, l'élève commet cette erreur : Oublie la conversion m³ → L.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__017`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__002`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__003`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__004`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__005`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__006`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__007`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__008`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__009`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__010`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__011`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__012`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__013`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__014`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__015`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__016`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__017`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__002`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 4,4×10^3 s ≈ 1,2 h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__003`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Δt = V·DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Compare des secondes à 2 sans conversion.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__004`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Δt = V·DV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 4,4×10^3 s ≈ 1,2 h.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__005`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__006`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__007`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__008`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__009`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__010`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__011`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Δt = V·DV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 4,4×10^3 s ≈ 1,2 h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__012`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Compare des secondes à 2 sans conversion.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__013`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 4,4×10^3 s ≈ 1,2 h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__014`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__015`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = V/DV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 4,4×10^3 s ≈ 1,2 h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Compare des secondes à 2 sans conversion.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__016`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Compare des secondes à 2 sans conversion.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__017`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 4,4×10^3 s ≈ 1,2 h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 h : possible.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__002`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__003`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__004`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__005`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Oriente la poussée vers le bas.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__006`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__007`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Directions et sens corrects, forces qui se compensent.
    → à la place, l'élève commet cette erreur : Oriente la poussée vers le bas.
