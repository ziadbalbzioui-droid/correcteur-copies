# Lot 165 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_165.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__012`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Venturi.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__013`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Venturi.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__014`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Venturi.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__015`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Venturi.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__016`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Venturi.
    → à la place, l'élève commet cette erreur : Répond « effet Doppler ».

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__017`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Venturi.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__002`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__003`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, avec zA = zB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__004`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__005`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, avec zA = zB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__006`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Erreur de signe : ½ρ(vB² − vA²).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__007`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Erreur de signe : ½ρ(vB² − vA²).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__008`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__009`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__010`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__011`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, avec zA = zB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Erreur de signe : ½ρ(vB² − vA²).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__012`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Erreur de signe : ½ρ(vB² − vA²).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__013`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, avec zA = zB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__014`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__015`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de pB − pA.
    → à la place, l'élève commet cette erreur : Erreur de signe : ½ρ(vB² − vA²).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__016`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, avec zA = zB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__017`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__002`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__003`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
    → à la place, l'élève commet cette erreur : Oublie le ½ (−2,2×10^5 Pa).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__004`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__005`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__006`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__007`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.
    → à la place, l'élève commet cette erreur : Pas d'interprétation du signe.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__008`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__009`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.
    → à la place, l'élève commet cette erreur : Pas d'interprétation du signe.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__010`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
    → à la place, l'élève commet cette erreur : Oublie le ½ (−2,2×10^5 Pa).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.
    → à la place, l'élève commet cette erreur : Pas d'interprétation du signe.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__011`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__012`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__013`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__014`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.
    → à la place, l'élève commet cette erreur : Pas d'interprétation du signe.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__015`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.
    → à la place, l'élève commet cette erreur : Pas d'interprétation du signe.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__016`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__017`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : chute de pression, aspiration de l'air.
    → à la place, l'élève commet cette erreur : Pas d'interprétation du signe.

---
## Exercice : Un parfum de rose
Contexte et données : Géraniol G (alcool, groupe hydroxyle entouré sur la représentation) et éthanoate de géranyle EG (ester). Table IR : O–H alcool 3 200–3 700 cm^−1 (forte) ; O–H acide 2 500–3 200 (très large) ; C–H 2 800–3 300 ; C=O 1 700–1 800 (forte, fine). Figure 1 : spectre avec une bande forte et fine vers 1 740 cm^−1 et aucune bande large entre 3 200 et 3 700 cm^−1. MG = 154,25 g/mol ; MEG = 196,29 g/mol ; densités : solution d'acide ≈ 1,0 ; géraniol 0,89 ; EG 0,92. Mécanisme en 5 étapes : H+ consommé à l'étape 1 et régénéré à l'étape 5 ; l'étape 4 libère une espèce A. Protocole : VA = 50 mL d'acide éthanoïque à CA = 1,0 mol/L + mG = 7,7 g de géraniol, deux gouttes d'acide sulfurique, chauffage à 55 °C pendant 2 h, puis séparation des phases dans une ampoule à décanter. Titrage de l'acide restant dans la phase aqueuse par la soude CB = 1,0 mol/L : VE = 32,8 mL (méthode des tangentes). Parfum : dose sans risque < 17,75 mg de géraniol par kg ; 0,001 % en masse de géraniol ; 0,15 mL par pulvérisation ; densité du parfum 0,84 ; personne de 65 kg.

### Fiche `un-parfum-de-rose__Q10__002`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__003`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `un-parfum-de-rose__Q10__004`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__005`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__006`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__007`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `un-parfum-de-rose__Q10__008`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__009`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__010`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `un-parfum-de-rose__Q10__011`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Calcule 3,3/5,0 = 66 % (utilise l'acide restant).

### Fiche `un-parfum-de-rose__Q10__012`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Calcule 3,3/5,0 = 66 % (utilise l'acide restant).

### Fiche `un-parfum-de-rose__Q10__013`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).
