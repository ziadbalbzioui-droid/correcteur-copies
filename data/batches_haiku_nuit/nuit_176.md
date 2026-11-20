# Lot 176 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_176.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Utilisation médicale du technétium
Contexte et données : Le technétium 99 (Tc, Z = 43) est obtenu par désintégration β− du molybdène 99 (Mo, Z = 42). Diagramme (N,Z) : isotopes stables du molybdène Mo95, Mo96, Mo97, Mo98 (et d'autres). Demi-vies : Mo99 66 h (β−) ; Tc99* 6 h (émission γ). h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; E = h·ν ; rayons γ pour ν > 3×10^19 Hz. ETc = 141 keV ; A0 ≈ 700 MBq ; dN/dt + λN = 0 ; A = λ·N. Précautions tant que l'activité dépasse 3 % de A0. Thallium 201 : demi-vie 3,04 jours, γ de 167 keV, 0,8267 €/MBq, 1 injection ; technétium 99 : 6 h, 141 keV, 0,0378 €/MBq, 2 injections.

### Fiche `utilisation-medicale-du-technetium__Q6__002`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Protection contre les rayonnements ionisants γ.
    → à la place, l'élève commet cette erreur : Dit que le plomb empêche la contamination bactérienne.

### Fiche `utilisation-medicale-du-technetium__Q6__003`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__004`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Protection contre les rayonnements ionisants γ.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `utilisation-medicale-du-technetium__Q6__005`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__006`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__007`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__008`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Protection contre les rayonnements ionisants γ.
    → à la place, l'élève commet cette erreur : Dit que le plomb empêche la contamination bactérienne.

### Fiche `utilisation-medicale-du-technetium__Q6__009`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__010`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__011`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Protection contre les rayonnements ionisants γ.
    → à la place, l'élève commet cette erreur : Dit que le plomb empêche la contamination bactérienne.

### Fiche `utilisation-medicale-du-technetium__Q6__012`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__013`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__014`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Protection contre les rayonnements ionisants γ.
    → à la place, l'élève commet cette erreur : Dit que le plomb empêche la contamination bactérienne.

### Fiche `utilisation-medicale-du-technetium__Q6__015`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Protection contre les rayonnements ionisants γ.
    → à la place, l'élève commet cette erreur : Dit que le plomb empêche la contamination bactérienne.

### Fiche `utilisation-medicale-du-technetium__Q6__016`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q6__017`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q7__002`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__003`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t) = N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `utilisation-medicale-du-technetium__Q7__004`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__005`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__006`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__007`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t) = N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `utilisation-medicale-du-technetium__Q7__008`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t) = N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `utilisation-medicale-du-technetium__Q7__009`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__010`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t) = N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `utilisation-medicale-du-technetium__Q7__011`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__012`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__013`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t) = N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `utilisation-medicale-du-technetium__Q7__014`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forme générale K·e^(−λt).
    → à la place, l'élève commet cette erreur : Solution en e^(+λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t) = N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `utilisation-medicale-du-technetium__Q7__015`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__016`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q7__017`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale N(0) = N0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q8__002`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__003`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__004`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__005`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__006`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__007`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__008`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__009`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__010`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__011`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__012`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__013`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__014`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__015`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q8__016`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__017`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·N0·e^(−λt).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification A0 = λ·N0.
    → à la place, l'élève commet cette erreur : Écrit A0 = N0.

### Fiche `utilisation-medicale-du-technetium__Q9__002`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__003`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.
