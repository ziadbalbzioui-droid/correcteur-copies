# Lot 108 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_108.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le satellite TESS
Contexte et données : Système TOI 270 : étoile E et exoplanètes 1 et 2 en orbites circulaires uniformes. G = 6,67×10^−11 SI ; petits angles : sin α ≈ tan α ≈ α. Données : R1 = 6,77×10^6 km ; R2 = 1,08×10^7 km ; T2 = 11,4 jours ; rE = 2,63×10^5 km ; ME = 7,68×10^29 kg. Référentiel centré sur E, galiléen ; repère de Frenet (P, uT, uN), uN dirigé vers E. Transit de l'exoplanète 1 : ΔPlum = (r1/rE)² ; lecture sur la figure 3 : ΔPlum ≈ 0,004 ; le transit (angle α balayé) dure environ 0,8 h ; figure 2 : sin α = (r1 + rE)/R1.

### Fiche `le-satellite-tess__Q6__010`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans lien avec la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.

### Fiche `le-satellite-tess__Q6__011`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.

### Fiche `le-satellite-tess__Q6__012`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q6__013`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans lien avec la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-satellite-tess__Q6__014`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-satellite-tess__Q6__015`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q6__016`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.

### Fiche `le-satellite-tess__Q6__017`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans lien avec la relation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q7__002`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__003`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
    → à la place, l'élève commet cette erreur : Lit 0,996 au lieu de la diminution.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.
    → à la place, l'élève commet cette erreur : Oublie la racine (r1 ≈ 1,1×10^3 km).

### Fiche `le-satellite-tess__Q7__004`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
    → à la place, l'élève commet cette erreur : Lit 0,996 au lieu de la diminution.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__005`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
    → à la place, l'élève commet cette erreur : Lit 0,996 au lieu de la diminution.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.
    → à la place, l'élève commet cette erreur : Oublie la racine (r1 ≈ 1,1×10^3 km).

### Fiche `le-satellite-tess__Q7__006`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
    → à la place, l'élève commet cette erreur : Lit 0,996 au lieu de la diminution.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__007`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__008`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__009`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__010`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__011`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__012`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q7__013`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
    → à la place, l'élève commet cette erreur : Lit 0,996 au lieu de la diminution.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__014`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__015`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.
    → à la place, l'élève commet cette erreur : Oublie la racine (r1 ≈ 1,1×10^3 km).

### Fiche `le-satellite-tess__Q7__016`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__017`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-satellite-tess__Q8__002`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__003`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__004`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__005`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__006`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Proportionnalité avec 360 alors que α est en radians.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__007`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Utilise rE seul ou r1 seul.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-satellite-tess__Q8__008`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Utilise rE seul ou r1 seul.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-satellite-tess__Q8__009`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__010`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `le-satellite-tess__Q8__011`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__012`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Utilise rE seul ou r1 seul.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Proportionnalité avec 360 alors que α est en radians.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `le-satellite-tess__Q8__013`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Proportionnalité avec 360 alors que α est en radians.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__014`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Utilise rE seul ou r1 seul.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Proportionnalité avec 360 alors que α est en radians.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `le-satellite-tess__Q8__015`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5 jours.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).

### Fiche `le-satellite-tess__Q8__016`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée du transit ≈ 0,8 h.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Proportionnalité avec 360 alors que α est en radians.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-satellite-tess__Q8__017`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ (r1 + rE)/R1 (petits angles).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : 2π parcouru en T1.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

---
## Exercice : Le Schweppes : un bon antipaludique ?
Contexte et données : Traitement du paludisme : 3 prises par jour de 8 mg de quinine par kg de masse corporelle, pendant 7 jours. Quinine : M = 324 g/mol ; la molécule contient un groupe hydroxyle OH ; dibase Q de pKA 4,4 et 9,0 (formes QH2^2+, QH+, Q). Le spectre d'émission de fluorescence d'une solution acidifiée de quinine est maximal vers 450 nm. Sous UV : QH2^2+ fluorescence bleue, QH+ violette, Q non fluorescente. If = K·I0·C. Étalonnage : solution mère S0 à C0 = 1,30×10^−5 mol/L ; étalons de Vf = 10,0 mL : S1 5,20×10^−6 → 728 ; S2 3,25×10^−6 → 480 ; S3 1,68×10^−6 → 253 ; S4 1,30×10^−6 → 219 ; S5 0,65×10^−6 → 116 (If en u.a.). La courbe If = f(C) est une droite passant par l'origine. Schweppes dilué 100 fois : If = 319 u.a., ce qui se lit C ≈ 2,2×10^−6 mol/L. Limite pour les boissons tonic : 100 mg/L. Partie B : 20,0 mL de Schweppes dégazé titrés par la soude CB = 0,100 mol/L ; AH3 + 3HO− → A^3− + 3H2O ; VBéq = 13,2 mL (maximum de la dérivée), pHéq ≈ 8,3. Couples CO2,H2O/HCO3− et HCO3−/CO3^2−. Concentration maximale admissible en acide citrique : 7,8×10^−2 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__002`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__003`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__004`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__005`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__006`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapide, unique, totale (les trois).
    → à la place, l'élève commet cette erreur : Choisit « lente » ou « non totale ».

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__007`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapide, unique, totale (les trois).
    → à la place, l'élève commet cette erreur : Choisit « lente » ou « non totale ».

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__008`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__009`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__010`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Rapide, unique, totale (les trois).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__011`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapide, unique, totale (les trois).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
