# Lot 17 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_17.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `securite-acoustique-2__Q3__001`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q4__000`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lit la figure à 110 dB au lieu de 86 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».

### Fiche `securite-acoustique-2__Q4__001`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lit la figure à 110 dB au lieu de 86 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q5__000`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q5__001`
Question Q5 (1,25 pt) : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.
Corrigé (pour toi seulement) : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler log(d'/d) = (L − L')/10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' = d·10^((L − L')/10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d' ≈ 6,3×10^3 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire : distance irréaliste dans un atelier.

### Fiche `securite-acoustique-2__Q6__000`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I3 = 1,0×10^−1 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 110 dB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix du casque justifié par l'intervalle 65–80 dB.

### Fiche `securite-acoustique-2__Q6__001`
Question Q6 (1,5 pt) : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)
Corrigé (pour toi seulement) : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : additionner les intensités des trois sources.
    → à la place, l'élève commet cette erreur : Additionne les niveaux en dB (≈ 276 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I3 = 1,0×10^−1 W/m².
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 110 dB.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix du casque justifié par l'intervalle 65–80 dB.
    → à la place, l'élève commet cette erreur : Choisit les bouchons sans comparer à 80 dB.

---
## Exercice : Sécurité acoustique (canon anti-grêle)
Contexte et données : Canon anti-grêle : puissance acoustique P = 503 W ; I = P/(4π·d²) ; I0 = 1,00×10^−12 W/m² ; L = 10·log(I/I0). Document 1 (bruits courts) : entre 135 et 137 dB, mise à disposition de protections individuelles (PICB), information et formation, examen audiométrique proposé ; entre 137 et 140 dB, port obligatoire des PICB… ; exposition quotidienne inférieure à 80 dB : pas d'obligation. L2 = L1 − 20·log(d2/d1). Sur le plan, la distance canon–habitation HC mesure 11,4 cm, à l'échelle 1 cm pour 100 m. Bruit ambiant à l'habitation : LH = 65 dB ; détonation mesurée à l'habitation : L2 = 75 dB. Émergence sonore εS = L(son) − L(ambiant), maximum +5 dB le jour et +3 dB la nuit. Document 2 : à 1 000 Hz, le coefficient d'absorption le plus élevé est celui de la mousse faces lisses (b). Le silencieux réduit le bruit de 14 dB.

### Fiche `securite-acoustique__Q1__000`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__001`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Oublie le 4π.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q2__000`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `securite-acoustique__Q3__000`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__001`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `securite-acoustique__Q4__000`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Utilise 10·log au lieu de 20·log.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `securite-acoustique__Q4__001`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q5__000`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__001`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q6__000`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__001`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.
    → à la place, l'élève commet cette erreur : Fait le rapport 75/65.

### Fiche `securite-acoustique__Q7__000`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__001`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q8__000`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q8__001`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q9__000`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 61 dB à l'habitation.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q9__001`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 61 dB à l'habitation.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Ne compare pas au niveau ambiant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

---
## Exercice : Slam dunk au golf
Contexte et données : Radar placé derrière la joueuse : fE = 21,125 GHz ; |Δf| = 2·fE·v/c ; mesure |Δf| = 4 225 Hz. c = 3,00×10^8 m/s ; g = 9,81 m/s². Balle de masse m = 46 g, centre de masse G à h = 3,0 cm du sol, à d = 1,5×10^2 m du trou ; vitesse initiale v0 faisant l'angle α avec Ox ; frottements et rotation négligés ; référentiel terrestre galiléen, repère (O, i, j) avec j vers le haut. Slam dunk : la balle tombe directement dans le trou (y(d) = 0). Joueuse amateure : α = 39°, v0 = 30 m/s.

### Fiche `slam-dunk-au-golf__Q1__000`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__001`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q2__000`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__001`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (60 m/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `slam-dunk-au-golf__Q3__000`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__001`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q4__000`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__001`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.

### Fiche `slam-dunk-au-golf__Q5__000`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__001`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Terme en x² correct.
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `slam-dunk-au-golf__Q6__000`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Cite la masse de la balle.

### Fiche `slam-dunk-au-golf__Q6__001`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q7__000`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : y(d) = 0 (ou portée = d).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `slam-dunk-au-golf__Q7__001`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : y(d) = 0 (ou portée = d).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

---
## Exercice : Traitement de surface d'une pièce de jeu d'échecs
Contexte et données : Anodisation de l'aluminium en alumine Al2O3 dans un bain d'acide sulfurique. Acide sulfurique commercial : M = 98,1 g/mol, densité 1,83, titre massique 98 %, pictogramme « corrosif ». M(Al2O3) = 102 g/mol ; ρeau = 1,0 kg/L ; couples Al2O3/Al, H+/H2, O2/H2O ; F = 96 500 C/mol ; anode = électrode siège d'une oxydation, cathode = siège d'une réduction. La pièce est l'anode, la cathode est en graphite. Électrolyse : 40 min à I = 0,55 A. Coloration possible si l'épaisseur d'alumine est d'au moins 15 µm ; ρalumine = 3,97 g/cm³ ; masse théorique d'alumine 0,23 g ; surface de la pièce 25 cm² ; épaisseur réelle ≈ 19 µm.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__001`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 83 %.
    → à la place, l'élève commet cette erreur : Calcule 23/19 = 121 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__001`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__000`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__001`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Utilise la densité à la place du titre massique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__000`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__001`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forcée.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__000`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Parle de réduction.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__001`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__000`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__001`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Dit que le gaz est du dioxygène.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__000`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__001`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.
