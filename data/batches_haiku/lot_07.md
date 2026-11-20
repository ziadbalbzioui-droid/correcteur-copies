# Lot 07 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_07.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : L'odeur de jasmin
Contexte et données : Synthèse de l'éthanoate de benzyle (C9H10O2, ester) : C2H4O2 + C7H8O ⇄ C9H10O2 + H2O. Données : acide éthanoïque ρ = 1,05 g/mL, M = 60,1 g/mol ; alcool benzylique ρ = 1,04 g/mL, M = 108 g/mol ; ester ρ = 1,05 g/mL, M = 150 g/mol. Protocole : mélange contenant 75 % en volume d'alcool benzylique et 25 % d'acide éthanoïque, avec de l'acide sulfurique (catalyseur) ; 8 tubes de V = 2,0 mL dans un bain thermostaté ; à chaque date, le contenu d'un tube est versé dans de l'eau distillée glacée (étape C), puis l'acide restant est dosé par la soude à 0,20 mol/L. Tableau (t en min → n_ac en mmol) : 2,0 → 6,1 ; 5,5 → 4,1 ; 10,5 → 3,6 ; 15 → 3,3 ; 20 → 3,2 ; 30 → 3,1 ; 40 → 3,0 ; 60 → 2,9. Programme Python : ligne 7 n_0ac = 0.0087 ; ligne 18 à compléter (calcul de n_EB[i]). Courbe en annexe : n_EB tend vers 5,8 mmol ; n_EB = 2,9 mmol vers t ≈ 2 min ; la tangente à l'origine passe par le point M (3 min ; 0,0045 mol). À t = 20 min, v = 6,7×10^−3 mol·L^−1·min^−1. Alcool en excès, rendement de 67 %.

### Fiche `l-odeur-de-jasmin__Q2__000`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `l-odeur-de-jasmin__Q2__001`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Pas de justification cinétique.

### Fiche `l-odeur-de-jasmin__Q3__001`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q4__000`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q5__001`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].
    → à la place, l'élève commet cette erreur : n_EB[i] = n_ac[i] - n_0ac.

### Fiche `l-odeur-de-jasmin__Q6__000`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__001`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q7__000`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__001`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q8__000`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q8__001`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q9__000`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__001`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

---
## Exercice : La couleur des scarabées
Contexte et données : Carapace formée de couches transparentes alternées d'indice fort et faible, d'épaisseur e. On ne considère que l'interférence entre les deux premiers rayons réfléchis. nfort = 1,7. Différence de chemin optique (incidence normale) : δ = 2·nfort·e − λ/2. Compatibilité : |x − xref|/u(x). Couleurs : 470 nm bleu ; 530 nm vert ; 590 nm jaune ; 750 nm rouge. On prend l'ordre k = 0. Figure 3 (scarabée vert) : 9 couches s'étendent sur d = 1,9 cm, et l'échelle de 1 µm mesure 2,6 cm. Programme Python : la ligne 8 tire aléatoirement d dans un intervalle (rd.uniform(a, b, Nsim), en cm) ; la ligne 11 calcule e en multipliant par 1 000 un résultat en µm ; sortie : u(e) = 2,557… nm et e_moyen = 75,48… nm. Figure 5, zone 2 : 9 couches sur 1,9 cm, avec une échelle de 1 µm mesurant 1,8 cm.

### Fiche `la-couleur-des-scarabees__Q1__000`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q2__000`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de e.

### Fiche `la-couleur-des-scarabees__Q2__001`
Question Q2 (0,5 pt) : Montrer que e = (k + ½)·λ/(2·nfort).
Corrigé (pour toi seulement) : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité δ = k·λ avec l'expression de δ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de e.
    → à la place, l'élève commet cette erreur : Erreur de signe : (k − ½).

### Fiche `la-couleur-des-scarabees__Q3__000`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 78 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `la-couleur-des-scarabees__Q3__001`
Question Q3 (0,5 pt) : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.
Corrigé (pour toi seulement) : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 78 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur verte.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `la-couleur-des-scarabees__Q4__000`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 81 nm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-couleur-des-scarabees__Q4__001`
Question Q4 (0,75 pt) : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.
Corrigé (pour toi seulement) : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesurer plusieurs couches pour gagner en précision.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'échelle (1 µm ↔ 2,6 cm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 81 nm.

### Fiche `la-couleur-des-scarabees__Q5__000`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une source d'incertitude pertinente.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `la-couleur-des-scarabees__Q5__001`
Question Q5 (0,5 pt) : Indiquer une source d'incertitude dans la mesure de e.
Corrigé (pour toi seulement) : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une source d'incertitude pertinente.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `la-couleur-des-scarabees__Q6__000`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle centré sur 1,9 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).
    → à la place, l'élève commet cette erreur : Intervalle en µm ou en nm.

### Fiche `la-couleur-des-scarabees__Q6__001`
Question Q6 (0,5 pt) : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.
Corrigé (pour toi seulement) : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle centré sur 1,9 cm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bornes cohérentes avec la précision de lecture (1,8 et 2,0).

### Fiche `la-couleur-des-scarabees__Q7__000`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q7__001`
Question Q7 (0,5 pt) : Justifier la présence du nombre 1 000 à la ligne 11 du programme.
Corrigé (pour toi seulement) : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion µm → nm (1 µm = 1 000 nm).

### Fiche `la-couleur-des-scarabees__Q8__000`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Conclut incompatible car 75 ≠ 78.

### Fiche `la-couleur-des-scarabees__Q8__001`
Question Q8 (0,5 pt) : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.
Corrigé (pour toi seulement) : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = 75 ± 3 nm.
    → à la place, l'élève commet cette erreur : Recopie toutes les décimales du programme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 < 2 : compatible.
    → à la place, l'élève commet cette erreur : Conclut incompatible car 75 ≠ 78.

### Fiche `la-couleur-des-scarabees__Q9__000`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = 4·nfort·e.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).

### Fiche `la-couleur-des-scarabees__Q9__001`
Question Q9 (1 pt) : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)
Corrigé (pour toi seulement) : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure de plusieurs couches avec la bonne échelle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 1,2×10^2 nm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = 4·nfort·e.
    → à la place, l'élève commet cette erreur : λ = 2·nfort·e.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge).
    → à la place, l'élève commet cette erreur : Conclut bleu.

---
## Exercice : La face cachée de la Lune
Contexte et données : G = 6,67×10^−11 SI ; ML = 7,34×10^22 kg ; MT = 5,97×10^24 kg ; RL = 1,74×10^6 m ; dT-L = 384 400 km ; distance Terre–satellite relais Queqiao 2 : 449 600 km ; distance Queqiao 2–sonde Chang'e 6 : 65 000 km ; c = 3,00×10^8 m/s. Lune modélisée par un point L en orbite circulaire, référentiel géocentrique galiléen, interaction Terre–Lune seule. La Lune tourne sur elle-même en environ 28 jours. Bande UHF : 300 à 3 000 MHz ; micro-ondes : longueurs d'onde d'environ 1 mm à 1 m. Radon 222 (Rn, Z = 86) issu de U238 via le radium 226 (Ra, Z = 88). Demi-vies : U238 4,5 milliards d'années ; Ra226 1 600 ans ; Rn222 4 jours. Mesures de Chang'e 6 : activité du radon constante.

### Fiche `la-face-cachee-de-la-lune__Q10__000`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__001`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q2__000`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__001`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q3__000`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(G·MT/dT-L).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__001`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-face-cachee-de-la-lune__Q4__000`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `la-face-cachee-de-la-lune__Q5__000`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q5__001`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q6__001`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Utilise la distance Terre–Lune seule (1,28 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q7__000`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec He(4,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q8__000`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__001`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initiaux désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».

---
## Exercice : La lessive de cendre
Contexte et données : Couples H2CO3/HCO3− ; HCO3−/CO3^2− ; H3O+/H2O ; H2O/HO−. M(K2CO3) = 138,0 g/mol ; Ke = 1,0×10^−14, pKe = 14,0. Solution S : m = 3,0 g de K2CO3 dissous dans 100,0 mL (K2CO3 → 2K+ + CO3^2−) ; pH(S) = 11,8. Titrage : solution S0 de lessive diluée 10 fois (S1) ; V1 = 10,0 mL de S1 titrés par HCl à cA = 5,00×10^−3 mol/L ; équation support CO3^2− + 2H3O+ → H2CO3 + 2H2O ; Veq = 17,0 mL. Étiquette d'une lessive commerciale (5 kg de linge) : eau dure → entre 6,0×10^−3 et 1,0×10^−2 mol d'espèces basiques, soit 50 à 150 mL de lessive commerciale. L'eau est dure.

### Fiche `la-lessive-de-cendre__Q1__001`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q2__000`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Multiplie par 2 (confusion avec K+).

### Fiche `la-lessive-de-cendre__Q2__001`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q3__000`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__001`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q4__000`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Calcule [HO−] = 10^−11,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q5__000`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction non totale, donc base faible.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
