@id: jeu-d-evasion
@titre: Jeu d'évasion
@source: Labolycée — Bac 2026 Asie J2, exercice 1
@discipline: physique
@theme: Mouvement dans un champ de pesanteur uniforme ; circuit RC ; interférences
@contexte: Partie 1 : un projectile est lancé depuis un point M0 situé à la hauteur H = HB + HT (HB = 0,300 m hauteur du lanceur sur la table, HT hauteur de la table à régler) avec une vitesse v0 = 5,60 m·s−1 faisant un angle α = 43° avec l'horizontale ; chute libre, g = 9,81 m·s−2, repère (Oxz), axe z vertical vers le haut. Le centre C de la serrure est à la distance horizontale D = 3,00 m et à la hauteur hC = 1,00 m. Partie 2 : condensateur C = 47 µF initialement chargé sous U0 = 5,0 V, déchargé à t = 0 dans un conducteur ohmique R réglable ; l'aiguille d'une horloge tourne entre uC = 4,0 V et uC = 1,0 V et doit tourner exactement 14 s. Annexe : trois courbes de décharge uC(t) notées R1, R2, R3 (pour R1, uC = 1,85 V atteint à t ≈ 10 s). Partie 3 : laser rouge λ = 650 nm, deux fentes d'écartement b réglable, écran à D = 0,30 m ; interfrange i = λD/b ; les cinq cellules photosensibles sont espacées de façon que la distance ℓ = 2,0×10^−2 m entre les cellules extrêmes corresponde à 4 interfranges.

## Q1 0.75
E: Exprimer les coordonnées du vecteur accélération du centre de masse M du projectile en appliquant la deuxième loi de Newton.
R: Système {projectile}, référentiel terrestre galiléen, seule force le poids : m·a = m·g donc a = g ; ax = 0 et az = −g.
C 0.25 raisonnement: Système, référentiel galiléen, chute libre (poids seul).
C 0.5 expression: ax = 0 ; az = −g.
X 2: Écrit az = +g alors que l'axe z est vers le haut.
X 1: Ajoute une force de poussée dans le sens du mouvement.

## Q2 1.0
E: Montrer que les équations horaires sont x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + H.
R: Primitives : vx = v0·cos α, vz = −g·t + v0·sin α (conditions initiales sur la vitesse), puis x = v0·cos α·t, z = −½ g t² + v0·sin α·t + H (x(0) = 0, z(0) = H).
C 0.25 expression: Coordonnées de v0 : v0·cos α et v0·sin α.
C 0.25 expression: Vecteur vitesse vx = v0 cos α ; vz = −g t + v0 sin α.
C 0.5 raisonnement: Deuxième primitive avec les conditions initiales x(0) = 0, z(0) = H.
X 1: Inverse cos et sin pour les coordonnées de v0.
X 3: Oublie la constante H dans z(t).

## Q3 0.75
E: En déduire l'équation de la trajectoire z(x) = −g/(2v0²cos²α)·x² + x·tan α + H.
R: t = x/(v0 cos α) reporté dans z(t) : z(x) = −g x²/(2 v0² cos²α) + x·tan α + H.
C 0.25 raisonnement: Élimination du temps : t = x/(v0 cos α).
C 0.5 expression: Substitution menant à l'expression demandée (sin/cos = tan).
X 1: Écrit t = x·v0·cos α.
X 2: Oublie le carré du cosinus.

## Q4 1.5
E: Déterminer et calculer la hauteur HT de la table à régler pour que le projectile passe par le centre C de la serrure. (Résolution de problème)
R: En x = D, z = hC avec H = HB + HT : HT = hC − HB + g D²/(2 v0² cos²α) − D·tan α = 1,00 − 0,300 + 9,81 × 3,00²/(2 × 5,60² × cos²43°) − 3,00 × tan 43° ≈ 0,53 m.
C 0.25 raisonnement: Condition : z(D) = hC.
C 0.25 raisonnement: H = HB + HT.
C 0.5 expression: Expression littérale de HT.
C 0.5 calcul: HT ≈ 0,53 m (calculatrice en degrés).
X 4: Calculatrice en radians : résultat aberrant.
X 2: Prend H = HT en oubliant HB.
X 3: Erreur de signe sur le terme en tan α.

## Q5 1.0
E: Montrer que la tension uC lors de la décharge vérifie duC/dt + uC/τ = 0 et donner τ en fonction de R et C.
R: Loi des mailles uR + uC = 0 ; loi d'Ohm uR = R·i ; i = dq/dt = C·duC/dt ; donc R·C·duC/dt + uC = 0, soit duC/dt + uC/(RC) = 0 avec τ = R·C.
C 0.25 connaissance: Loi des mailles et loi d'Ohm citées.
C 0.25 expression: i = C·duC/dt.
C 0.5 expression: Équation obtenue avec τ = R·C.
X 3: τ = R/C.
X 2: i = C·uC (sans dérivée).

## Q6 1.0
E: Vérifier que uC(t) = A·exp(−t/τ) est solution et exprimer A.
R: duC/dt = −(A/τ)·exp(−t/τ) ; duC/dt + uC/τ = 0 : vérifié. À t = 0, uC = A = U0 donc A = U0 = 5,0 V.
C 0.5 raisonnement: Dérivée et vérification de l'équation.
C 0.5 expression: A = U0 par la condition initiale.
X 1: Dérive exp(−t/τ) en exp(−t/τ)/τ (oubli du signe −).
X 2: Prend A = 0 ou A = 1,0 V.

## Q7 0.75
E: Déterminer laquelle des trois courbes de décharge (R1, R2, R3) correspond à une rotation de l'aiguille de 14 s (entre 4,0 V et 1,0 V).
R: On lit les dates où uC = 4,0 V et uC = 1,0 V sur chaque courbe : R2 donne une durée trop courte, R3 trop longue ; seule R1 donne 14 s.
C 0.25 raisonnement: Méthode : lecture des dates pour uC = 4,0 V et 1,0 V.
C 0.5 conclusion: Courbe R1 retenue.
X 2: Choisit R3 (la plus lente).
X 1: Lit seulement la date où uC = 1,0 V depuis t = 0.

## Q8 0.75
E: Déduire de la courbe choisie la valeur de la constante de temps τ.
R: À t = τ, uC = 0,37·U0 = 1,85 V ; sur la courbe R1 on lit τ ≈ 10 s.
C 0.25 raisonnement: uC(τ) = 0,37 U0 = 1,85 V (ou tangente à l'origine).
C 0.5 lecture: τ ≈ 10 s.
X 1: Utilise 0,63 U0 pour une décharge.
X 2: Lit la date à laquelle uC = 1,0 V.

## Q9 0.75
E: Calculer la valeur de la résistance R que les joueurs doivent choisir.
R: R = τ/C = 10/47×10^−6 ≈ 2,1×10^5 Ω.
C 0.25 expression: R = τ/C.
C 0.5 calcul: R ≈ 2,1×10^5 Ω.
X 1: R = τ·C.
X 2: Oublie la conversion des µF et trouve 0,21 Ω.

## Q10 0.5
E: Nommer le phénomène responsable de l'alternance de zones sombres et lumineuses au fond de la boîte.
R: Les interférences (lumineuses).
C 0.5 connaissance: Interférences.
X 1: Diffraction seule.

## Q11 0.5
E: Définir l'interfrange i.
R: Distance entre les milieux de deux franges brillantes (ou sombres) consécutives.
C 0.5 connaissance: Distance entre deux franges de même nature consécutives.
X 1: Distance entre une frange brillante et une frange sombre voisines.

## Q12 1.75
E: Déterminer l'écartement b des fentes à régler pour que le centre de chaque cellule reçoive de la lumière. (Résolution de problème)
R: Les cinq cellules doivent être sur des franges brillantes : ℓ = 4i donc i = ℓ/4 ; i = λD/b donc b = 4λD/ℓ = 4 × 650×10^−9 × 0,30/2,0×10^−2 = 3,9×10^−5 m = 39 µm.
C 0.5 raisonnement: Cellules au centre de franges brillantes : ℓ = 4i.
C 0.5 expression: b = λD/i = 4λD/ℓ.
C 0.5 calcul: b ≈ 3,9×10^−5 m.
C 0.25 unite: Conversion de λ en m (et résultat en m ou µm).
X 1: Prend ℓ = 5i (compte les cellules au lieu des intervalles).
X 2: Écrit b = i·D/λ.
X 4: Garde λ en nm et obtient 3,9×10^4.
