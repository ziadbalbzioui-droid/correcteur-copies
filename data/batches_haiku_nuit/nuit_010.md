# Lot 010 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_010.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Au bonheur des hippocampes
Contexte et données : Aquarium fermé par un couvercle, parois et couvercle en plexiglas : H = 0,40 m ; L = 0,60 m ; P = 0,40 m ; épaisseur e = 8,0×10^−3 m ; λPMMA = 0,17 W·m^−1·°C^−1. Eau souhaitée à 26 °C (hippocampes : entre 24 et 28 °C) ; air ambiant constant à 20 °C. Φ = Δθ/Rth ; Rth = e/(ST·λ) ; conduction par les 4 parois latérales et le couvercle seulement (pas le fond). Puissance solaire absorbée PS ≈ 30 W, chauffage électrique coupé. Équation : m·c·dθ/dt + θ/Rth = θair/Rth + PS ; solution θ(t) = θ0·e^(−t/τ) + (θair + Rth·PS)·(1 − e^(−t/τ)), τ = m·c·Rth. Données : m = 100 kg ; c = 3 930 J·kg^−1·°C^−1 ; θ0 = 26 °C ; Rth = 0,046 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q6__006`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Inverse reçu et perdu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__007`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__008`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__009`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__010`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__011`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__012`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__013`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__014`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Inverse reçu et perdu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__015`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Inverse reçu et perdu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__016`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Inverse reçu et perdu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__017`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q7__002`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__003`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Divise par Rth au lieu de multiplier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Unité en J ou absente.

### Fiche `au-bonheur-des-hippocampes__Q7__004`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__005`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `au-bonheur-des-hippocampes__Q7__006`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Divise par Rth au lieu de multiplier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `au-bonheur-des-hippocampes__Q7__007`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__008`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__009`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__010`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__011`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Unité en J ou absente.

### Fiche `au-bonheur-des-hippocampes__Q7__012`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Divise par Rth au lieu de multiplier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `au-bonheur-des-hippocampes__Q7__013`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__014`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Divise par Rth au lieu de multiplier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__015`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q7__016`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Unité en J ou absente.

### Fiche `au-bonheur-des-hippocampes__Q7__017`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 1,8×10^4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `au-bonheur-des-hippocampes__Q8__002`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.
    → à la place, l'élève commet cette erreur : Calcule 20 + 30/0,046.

### Fiche `au-bonheur-des-hippocampes__Q8__003`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.
    → à la place, l'élève commet cette erreur : Calcule 20 + 30/0,046.

### Fiche `au-bonheur-des-hippocampes__Q8__004`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__005`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__006`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `au-bonheur-des-hippocampes__Q8__007`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__008`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__009`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__010`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__011`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__012`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__013`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__014`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__015`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `au-bonheur-des-hippocampes__Q8__016`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__017`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q9__002`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf < 24 °C : sortie de l'intervalle à terme.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
    → à la place, l'élève commet cette erreur : Aucune estimation temporelle.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Soleil seul insuffisant sur une journée.

### Fiche `au-bonheur-des-hippocampes__Q9__003`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf < 24 °C : sortie de l'intervalle à terme.
    → à la place, l'élève commet cette erreur : Conclut que c'est faisable car 21 °C est « proche » de 24 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Soleil seul insuffisant sur une journée.

### Fiche `au-bonheur-des-hippocampes__Q9__004`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf < 24 °C : sortie de l'intervalle à terme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Soleil seul insuffisant sur une journée.

### Fiche `au-bonheur-des-hippocampes__Q9__005`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf < 24 °C : sortie de l'intervalle à terme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Soleil seul insuffisant sur une journée.

### Fiche `au-bonheur-des-hippocampes__Q9__006`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf < 24 °C : sortie de l'intervalle à terme.
    → à la place, l'élève commet cette erreur : Conclut que c'est faisable car 21 °C est « proche » de 24 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
    → à la place, l'élève commet cette erreur : Aucune estimation temporelle.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Soleil seul insuffisant sur une journée.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `au-bonheur-des-hippocampes__Q9__007`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf < 24 °C : sortie de l'intervalle à terme.
    → à la place, l'élève commet cette erreur : Conclut que c'est faisable car 21 °C est « proche » de 24 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Soleil seul insuffisant sur une journée.
