# Lot 153 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_153.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Sécurité acoustique en atelier
Contexte et données : Protection individuelle obligatoire à partir de 85 dB ; niveau perçu après atténuation acceptable entre 65 et 80 dB. Échelle du document : autour de 85 dB → zone d'inconfort / risque (seuil de danger). L = 10·log(I/I0), I0 = 1,0×10^−12 W/m². Ouvrier sur machine d'intensité I1 = 3,0×10^−4 W/m² ; collègue à proximité : L2 = 80 dB. Figure 1 (atténuation selon le niveau reçu) : à 86 dB, casque et bouchons atténuent de la même façon ; à 110 dB, casque ≈ 36 dB d'atténuation, bouchons ≈ 26 dB. Machine d'usinage : L = 110 dB à d = 20 m ; L' = L − 10·log(d'/d).

### Fiche `securite-acoustique-2__Q4__004`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lit la figure à 110 dB au lieu de 86 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».

### Fiche `securite-acoustique-2__Q4__005`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lit la figure à 110 dB au lieu de 86 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__006`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__007`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».

### Fiche `securite-acoustique-2__Q4__008`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__009`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lit la figure à 110 dB au lieu de 86 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».

### Fiche `securite-acoustique-2__Q4__010`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__011`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».

### Fiche `securite-acoustique-2__Q4__012`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__013`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__014`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».

### Fiche `securite-acoustique-2__Q4__015`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__016`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__017`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lit la figure à 110 dB au lieu de 86 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q5__002`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `securite-acoustique-2__Q5__003`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Inverse L et L' (d' < 20 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `securite-acoustique-2__Q5__004`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__005`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : d' = d·10^(L − L') (oubli du /10, distance gigantesque).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `securite-acoustique-2__Q5__006`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__007`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `securite-acoustique-2__Q5__008`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__009`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Inverse L et L' (d' < 20 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `securite-acoustique-2__Q5__010`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__011`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : d' = d·10^(L − L') (oubli du /10, distance gigantesque).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__012`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__013`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__014`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler log(d'/d) = (L − L')/10.
    → à la place, l'élève commet cette erreur : Inverse L et L' (d' < 20 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : d' = d·10^(L − L') (oubli du /10, distance gigantesque).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique-2__Q5__015`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique-2__Q5__016`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__017`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' = d·10^((L − L')/10).
    → à la place, l'élève commet cette erreur : d' = d·10^(L − L') (oubli du /10, distance gigantesque).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d' ≈ 6,3×10^3 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire : distance irréaliste dans un atelier.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `securite-acoustique-2__Q6__002`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
    → à la place, l'élève commet cette erreur : Lit les atténuations à 86 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.
    → à la place, l'élève commet cette erreur : Choisit les bouchons sans comparer à 80 dB.

### Fiche `securite-acoustique-2__Q6__003`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
    → à la place, l'élève commet cette erreur : Lit les atténuations à 86 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `securite-acoustique-2__Q6__004`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
    → à la place, l'élève commet cette erreur : Lit les atténuations à 86 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique-2__Q6__005`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.
    → à la place, l'élève commet cette erreur : Choisit les bouchons sans comparer à 80 dB.

### Fiche `securite-acoustique-2__Q6__006`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__007`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.
    → à la place, l'élève commet cette erreur : Choisit les bouchons sans comparer à 80 dB.

### Fiche `securite-acoustique-2__Q6__008`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__009`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Argument qualitatif : 110 dB ≫ 86 dB donc Ltotal ≈ 110 dB.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__010`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__011`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__012`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__013`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__014`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__015`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__016`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__017`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : additionner les intensités des trois sources.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

---
## Exercice : Sécurité acoustique (canon anti-grêle)
Contexte et données : Canon anti-grêle : puissance acoustique P = 503 W ; I = P/(4π·d²) ; I0 = 1,00×10^−12 W/m² ; L = 10·log(I/I0). Document 1 (bruits courts) : entre 135 et 137 dB, mise à disposition de protections individuelles (PICB), information et formation, examen audiométrique proposé ; entre 137 et 140 dB, port obligatoire des PICB… ; exposition quotidienne inférieure à 80 dB : pas d'obligation. L2 = L1 − 20·log(d2/d1). Sur le plan, la distance canon–habitation HC mesure 11,4 cm, à l'échelle 1 cm pour 100 m. Bruit ambiant à l'habitation : LH = 65 dB ; détonation mesurée à l'habitation : L2 = 75 dB. Émergence sonore εS = L(son) − L(ambiant), maximum +5 dB le jour et +3 dB la nuit. Document 2 : à 1 000 Hz, le coefficient d'absorption le plus élevé est celui de la mousse faces lisses (b). Le silencieux réduit le bruit de 14 dB.

### Fiche `securite-acoustique__Q1__002`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__003`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Oublie le 4π.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².
    → à la place, l'élève commet cette erreur : Unité en dB.

### Fiche `securite-acoustique__Q1__004`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__005`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².
