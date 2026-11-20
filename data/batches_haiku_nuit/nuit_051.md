# Lot 051 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_051.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Installation d'un panneau routier
Contexte et données : Panneau lumineux alimenté par un panneau solaire (silicium, gap Egap = 1,12 eV entre bande de valence et bande de conduction) avec batterie et radar. Données : h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; Ps = 1 000 W/m² ; vlim = 30 km/h ; vitesse seuil d'allumage 25 km/h ; fE = 24,125 GHz ; |Δf| = 2·fE·v/c. Figure 2 : le spectre solaire au sol s'étend d'environ 300 à 2 500 nm, l'essentiel de la puissance se situe entre 400 et 1 100 nm. Panneau : Umax = 23,76 V ; Imax = 0,89 A ; rendement annoncé 12 % ; dimensions 795 × 220 mm. Véhicule qui s'approche : |Δf| = 2 010 Hz. Batterie de 4 000 mAh ; Imoyenne = 0,79 A.

### Fiche `installation-d-un-panneau-routier__Q6__008`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `installation-d-un-panneau-routier__Q6__009`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `installation-d-un-panneau-routier__Q6__010`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
    → à la place, l'élève commet cette erreur : Surface en mm² sans conversion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__011`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
    → à la place, l'élève commet cette erreur : Surface en mm² sans conversion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__012`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `installation-d-un-panneau-routier__Q6__013`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
    → à la place, l'élève commet cette erreur : Surface en mm² sans conversion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__014`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__015`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
    → à la place, l'élève commet cette erreur : Surface en mm² sans conversion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `installation-d-un-panneau-routier__Q6__016`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__017`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q7__002`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `installation-d-un-panneau-routier__Q7__003`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `installation-d-un-panneau-routier__Q7__004`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `installation-d-un-panneau-routier__Q7__005`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Nomme l'effet sans le décrire.

### Fiche `installation-d-un-panneau-routier__Q7__006`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__007`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__008`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__009`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Nomme l'effet sans le décrire.

### Fiche `installation-d-un-panneau-routier__Q7__010`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__011`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__012`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__013`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Nomme l'effet sans le décrire.

### Fiche `installation-d-un-panneau-routier__Q7__014`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q7__015`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Nomme l'effet sans le décrire.

### Fiche `installation-d-un-panneau-routier__Q7__016`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Parle de diffraction ou de réflexion totale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif source/récepteur.
    → à la place, l'élève commet cette erreur : Nomme l'effet sans le décrire.

### Fiche `installation-d-un-panneau-routier__Q7__017`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q8__002`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Répond « inférieure ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__003`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Répond « inférieure ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__004`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__005`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__006`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune justification.

### Fiche `installation-d-un-panneau-routier__Q8__007`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune justification.

### Fiche `installation-d-un-panneau-routier__Q8__008`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `installation-d-un-panneau-routier__Q8__009`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__010`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune justification.

### Fiche `installation-d-un-panneau-routier__Q8__011`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune justification.

### Fiche `installation-d-un-panneau-routier__Q8__012`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `installation-d-un-panneau-routier__Q8__013`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune justification.

### Fiche `installation-d-un-panneau-routier__Q8__014`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Répond « inférieure ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__015`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Répond « inférieure ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune justification.

### Fiche `installation-d-un-panneau-routier__Q8__016`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue supérieure.
    → à la place, l'élève commet cette erreur : Répond « inférieure ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__017`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q9__002`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.

### Fiche `installation-d-un-panneau-routier__Q9__003`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.

### Fiche `installation-d-un-panneau-routier__Q9__004`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.

### Fiche `installation-d-un-panneau-routier__Q9__005`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `installation-d-un-panneau-routier__Q9__006`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__007`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__008`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__009`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
