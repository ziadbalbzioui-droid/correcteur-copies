# Lot 020 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_020.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Combustible MOX pour limiter les déchets nucléaires
Contexte et données : Âge de la Terre : 4,5 milliards d'années ; M(Pu239) = 239 g/mol ; NA = 6,02×10^23 mol^−1. Demi-vies : U(238,92) 4,5×10^9 ans ; U(235,92) 7,04×10^8 ans ; Pu(239,94) 24 110 ans ; Np(235,93) 396 jours ; Ba(140,56) 12,8 jours ; Pu(235,94) 25 min ; Kr(93,36) 1,3 s. Fission : U(235,92) + n → Kr(93,36) + Ba(140,56) + 3n. U238 capture un neutron pour donner U239, qui subit deux désintégrations β− successives jusqu'à Pu239 (passage par le neptunium Np, Z = 93). Pu(239,94) → U(235,92) + He(4,2). N(t) = N0·e^(−λt). A = λ·N (Bq). Classification des déchets : vie longue si demi-vie > 31 ans ; haute activité HA si > 10^6 Bq/g ; pour HA et vie longue : pas encore de filière opérationnelle (stockage profond à l'étude).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__010`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Ne compare pas les demi-vies à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__011`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__012`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Ne compare pas les demi-vies à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__013`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Ne compare pas les demi-vies à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__014`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__015`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__016`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__017`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__002`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__003`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__004`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__005`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Dit que les noyaux de krypton et de baryum se fissionnent à leur tour.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__006`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__007`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__008`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3 neutrons produits pour 1 consommé.
    → à la place, l'élève commet cette erreur : Ne mentionne pas les neutrons produits.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__009`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Dit que les noyaux de krypton et de baryum se fissionnent à leur tour.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__010`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__011`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__012`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Dit que les noyaux de krypton et de baryum se fissionnent à leur tour.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__013`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Dit que les noyaux de krypton et de baryum se fissionnent à leur tour.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__014`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__015`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__016`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3 neutrons produits pour 1 consommé.
    → à la place, l'élève commet cette erreur : Ne mentionne pas les neutrons produits.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ces neutrons provoquent d'autres fissions.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__017`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3 neutrons produits pour 1 consommé.
    → à la place, l'élève commet cette erreur : Ne mentionne pas les neutrons produits.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Dit que les noyaux de krypton et de baryum se fissionnent à leur tour.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__002`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capture : U238 + n → U239.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Np239 → Pu239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Nombre de masse qui change lors de la désintégration β−.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__003`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__004`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__005`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Répond « neutron ».

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__006`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__007`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Np239 → Pu239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Nombre de masse qui change lors de la désintégration β−.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Répond « neutron ».

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__008`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capture : U238 + n → U239.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__009`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capture : U238 + n → U239.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Répond « neutron ».

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__010`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capture : U238 + n → U239.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : U239 → Np239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Répond « neutron ».

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__011`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__012`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__013`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : U239 → Np239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Écrit un positon e(0,+1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__014`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__015`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capture : U238 + n → U239.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : U239 → Np239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Écrit un positon e(0,+1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Np239 → Pu239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Nombre de masse qui change lors de la désintégration β−.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Répond « neutron ».

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__016`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__017`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__002`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__003`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__004`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__005`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__006`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__007`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__008`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__009`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__010`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__011`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
