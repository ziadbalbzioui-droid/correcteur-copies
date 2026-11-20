# Lot 027 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_027.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Datation d'une roche du site de Meymac
Contexte et données : Datation au strontium 87 issu de la désintégration du rubidium 87. Données : t1/2(Rb87) = 49,2×10^9 a ; λ = 1,41×10^−11 a^−1 ; datation d'un échantillon de 1 g possible tant qu'il reste au moins Nmin = 2,0×10^9 noyaux de Rb87. Extrait du diagramme (N,Z) : la flèche part de Rb(87,37) vers Sr(87,38). Échantillon de 1 g contenant à sa formation NRb(0) = 5,8×10^20 noyaux ; le rapport 5,8×10^20 / 2,0×10^9 est compris entre 2^38 et 2^39. Le site a plusieurs centaines de millions d'années. Équation différentielle : dNRb/dt = −λ·NRb. Équation 1 : NSr(t) = NSr(0) + NSr formé(t). Équation 3 : y = b + (e^(λt) − 1)·x. Modélisation des mesures (figure 1) : y = 0,7105 + 0,0042·x.

### Fiche `datation-d-une-roche__Q7__008`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__009`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__010`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Dérive correctement mais ne conclut pas.

### Fiche `datation-d-une-roche__Q7__011`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__012`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__013`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__014`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `datation-d-une-roche__Q7__015`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Dérive correctement mais ne conclut pas.

### Fiche `datation-d-une-roche__Q7__016`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `datation-d-une-roche__Q7__017`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q8__002`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__003`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `datation-d-une-roche__Q8__004`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
    → à la place, l'élève commet cette erreur : ln(a·e^b) développé incorrectement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__005`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__006`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
    → à la place, l'élève commet cette erreur : ln(a·e^b) développé incorrectement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).
    → à la place, l'élève commet cette erreur : tf = (1/λ)·ln(Nmin/NRb(0)) (signe faux, durée négative).

### Fiche `datation-d-une-roche__Q8__007`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__008`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__009`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__010`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).
    → à la place, l'élève commet cette erreur : tf = (1/λ)·ln(Nmin/NRb(0)) (signe faux, durée négative).

### Fiche `datation-d-une-roche__Q8__011`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__012`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
    → à la place, l'élève commet cette erreur : ln(a·e^b) développé incorrectement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).
    → à la place, l'élève commet cette erreur : tf = (1/λ)·ln(Nmin/NRb(0)) (signe faux, durée négative).

### Fiche `datation-d-une-roche__Q8__013`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__014`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).
    → à la place, l'élève commet cette erreur : tf = (1/λ)·ln(Nmin/NRb(0)) (signe faux, durée négative).

### Fiche `datation-d-une-roche__Q8__015`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
    → à la place, l'élève commet cette erreur : ln(a·e^b) développé incorrectement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__016`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__017`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q9__002`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Utilise log décimal, trouve ≈ 8×10^11 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

### Fiche `datation-d-une-roche__Q9__003`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `datation-d-une-roche__Q9__004`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__005`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Utilise log décimal, trouve ≈ 8×10^11 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `datation-d-une-roche__Q9__006`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

### Fiche `datation-d-une-roche__Q9__007`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Utilise log décimal, trouve ≈ 8×10^11 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__008`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

### Fiche `datation-d-une-roche__Q9__009`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__010`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Utilise log décimal, trouve ≈ 8×10^11 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__011`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Utilise log décimal, trouve ≈ 8×10^11 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__012`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `datation-d-une-roche__Q9__013`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

### Fiche `datation-d-une-roche__Q9__014`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__015`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `datation-d-une-roche__Q9__016`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : même ordre de grandeur / même valeur que Q6.

### Fiche `datation-d-une-roche__Q9__017`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

---
## Exercice : Datation d'une roche lunaire (Apollo 17)
Contexte et données : Datation par la méthode rubidium-strontium d'une roche lunaire rapportée par Apollo 17. Noyaux : Rb-86 (Z=37, A=86), Rb-87 (Z=37, A=87), Sr-86 (Z=38, A=86), Sr-87 (Z=38, A=87). Demi-vie du rubidium 87 : t1/2 = 4,88×10^10 ans. Le rubidium 87 se désintègre en strontium 87 stable. Loi de décroissance (relation 1) : N(t) = N0·exp(−λt). Modélisation des mesures (figure 1) : y = 0,0650·x + 0,6990 avec y = N(Sr87)/N(Sr86) et x = N(Rb87)/N(Sr86). Relation théorique : y = (exp(λ·tR) − 1)·x + [N(Sr87)/N(Sr86)]0.

### Fiche `datation__Q1__002`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__003`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__004`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `datation__Q1__005`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__006`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
    → à la place, l'élève commet cette erreur : Définit les isotopes comme ayant le même nombre de masse A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `datation__Q1__007`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
    → à la place, l'élève commet cette erreur : Définit les isotopes comme ayant le même nombre de masse A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Donne la bonne paire sans aucune justification.

### Fiche `datation__Q1__008`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
    → à la place, l'élève commet cette erreur : Définit les isotopes comme ayant le même nombre de masse A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `datation__Q1__009`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
