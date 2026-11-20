# Lot 136 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_136.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Performances des bolomètres de Planck
Contexte et données : Fond diffus cosmologique (CMB) de température TCMB = 2,725 K ; bolomètre sensible à f0 = 217 GHz ; c = 3,00×10^8 m/s. Domaines : infrarouge de 0,8 µm à 1 mm (le tableau écrit « 0,8 à 1 mm ») ; micro-ondes de 1 à 300 mm ; radio de 0,1 à 1 km. P = σ·T^4·S, σ = 5,67×10^−8 W·m^−2·K^−4 ; SCMB = 9,93×10^−8 m² ; un filtre sélectionne 25,2 % de la puissance. Psyst = −(T − T0)/Rth, puissance reçue par un système à la température T en contact avec un thermostat à T0. Partie sensible à la température T, thermostat plus froid à TT. Équation : dT/dt + T/(Rcontact·Cbolo) = PCMB/Cbolo + TT/(Rcontact·Cbolo). TT = 0,100 K ; Rcontact = 3,75×10^9 K/W ; Cbolo = 0,40×10^−12 J/K ; 1 W = 1 J/s. Solution : T(t) = TT + T1·(1 − e^(−t/τ)). Mesure fiable après 5τ ; chaque zone du ciel est balayée pendant 14 ms.

### Fiche `performances-des-bolometres-de-planck__Q6__002`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__003`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__004`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la seconde.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (1,5 s).

### Fiche `performances-des-bolometres-de-planck__Q6__005`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la seconde.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__006`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__007`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__008`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (1,5 s).

### Fiche `performances-des-bolometres-de-planck__Q6__009`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__010`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `performances-des-bolometres-de-planck__Q6__011`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__012`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la seconde.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `performances-des-bolometres-de-planck__Q6__013`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__014`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (1,5 s).

### Fiche `performances-des-bolometres-de-planck__Q6__015`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__016`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (1,5 s).

### Fiche `performances-des-bolometres-de-planck__Q6__017`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : W = J/s donc unité s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q7__002`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = Rcontact·PCMB.
    → à la place, l'élève commet cette erreur : T1 = PCMB/Rcontact.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `performances-des-bolometres-de-planck__Q7__003`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Injecter la solution dans l'équation différentielle et identifier.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__004`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou limite t → ∞.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `performances-des-bolometres-de-planck__Q7__005`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__006`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou limite t → ∞.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = Rcontact·PCMB.
    → à la place, l'élève commet cette erreur : T1 = PCMB/Rcontact.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `performances-des-bolometres-de-planck__Q7__007`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__008`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou limite t → ∞.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = Rcontact·PCMB.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `performances-des-bolometres-de-planck__Q7__009`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__010`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou limite t → ∞.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__011`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = Rcontact·PCMB.
    → à la place, l'élève commet cette erreur : T1 = Rcontact·PCMB + TT.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__012`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `performances-des-bolometres-de-planck__Q7__013`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `performances-des-bolometres-de-planck__Q7__014`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__015`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__016`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Injecter la solution dans l'équation différentielle et identifier.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__017`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q8__002`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `performances-des-bolometres-de-planck__Q8__003`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__004`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__005`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Compare τ (et non 5τ) à 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Conclut non fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__006`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__007`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__008`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Compare τ (et non 5τ) à 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `performances-des-bolometres-de-planck__Q8__009`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Compare τ (et non 5τ) à 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `performances-des-bolometres-de-planck__Q8__010`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__011`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Compare τ (et non 5τ) à 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__012`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Conclut non fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__013`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Conclut non fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__014`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__015`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__016`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__017`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Compare τ (et non 5τ) à 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

---
## Exercice : Physique et raccordements routiers
Contexte et données : Une clothoïde raccorde une ligne droite à un arc de cercle : l'accélération y augmente linéairement avec le temps jusqu'à une valeur maximale constante sur l'arc de cercle. Figure 2 : sur la portion rectiligne OP, l'accélération est nulle. Référentiel terrestre galiléen. Véhicule assimilé à un point M, vitesse de norme constante v = 15,0 m/s. Programme Python : lignes 11 et 12, vx.append((x[i+1]-x[i])/dt) et vy.append((y[i+1]-y[i])/dt). Tableau (t en s ; a en m/s²) : 1,50 → 0,1587 ; 3,00 → 0,3218 ; 4,50 → 0,4824 ; 6,00 → 0,6411 ; 7,50 → 0,8070 ; 9,00 → 0,9506. Arc de cercle de centre C et de rayon r = 75,0 m. Forces : poids P, réaction R de la chaussée, frottement f (dans le plan vertical perpendiculaire à la route) ; cinq schémas proposés, seul le schéma 5 montre P et R qui se compensent et f dirigée vers C. Véhicule de 1 200 kg : f maximale de 10 400 N sur chaussée sèche et de 7 200 N sur chaussée humide. Plusieurs panneaux de limitation de vitesse sont proposés.

### Fiche `physique-et-raccordement-routier__Q1__002`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement circulaire.

### Fiche `physique-et-raccordement-routier__Q1__003`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Dit « uniforme » sans « rectiligne ».
