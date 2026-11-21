@id: etude-d-une-harpe-electrique
@titre: Étude d'une harpe électrique au service des abeilles domestiques
@source: Labolycée — Bac 2026 Centres étrangers 1 J1, exercice 1
@discipline: physique
@theme: Diffraction ; incertitudes ; photovoltaïque ; circuit RC ; énergie
@contexte: Harpe électrique contre les frelons asiatiques : fils en inox verticaux espacés de 2,7 cm, diamètre maximal de l'ordre de 0,5 mm. Partie 1 : fil de diamètre a éclairé par un laser de longueur d'onde λ, écran à la distance D ; tache centrale de largeur L ; θ = λ/a. Figure 3 : L en fonction de 1/a, points alignés sur une droite passant par l'origine (point lisible : 1/a = 1,6×10^3 m−1, L = 6,1×10^−3 m). Modélisation : k = 3,85×10^−6 m², u(k) = 0,05×10^−6 m². Fil étudié : L = 8,0 mm, u(L) = 0,5 mm ; u(a) = a·√[(u(k)/k)² + (u(L)/L)²] ; valeur affichée aref = 0,45 mm ; compatibilité si |x − xréf|/u(x) ≤ 2. Partie 2 : panneau photovoltaïque 640 mm × 550 mm, Plum = E·S, rendement annoncé 14 %, éclairement E = 1 000 W·m−2, puissance électrique maximale mesurée Pm = 50 W, intensité fournie I = 2,8 A ; batterie Qbatterie = 18,0 A·h, Q = I·Δt. Partie 3 : condensateur chargé sous U1 = 1 500 V dans la harpe ; au laboratoire, charge sous E = 5,0 V à travers R = 2,00 kΩ (condensateur initialement déchargé), courbe uC(t) fournie (figure 6) ; Econd = ½·C·U². Consommation du module électronique : 98,8 J par minute le jour (14 h 17 min) et 72,1 J par minute la nuit (9 h 43 min). Batterie : Ubatterie = 12,0 V, 1 A·h = 3 600 C, E = Q·U ; autonomie ≈ 6 jours ; au moins 1 000 frelons piégés par jour.

## Q1 0.5
E: Nommer le phénomène physique observé sur l'écran.
R: La diffraction.
C 0.5 connaissance: Diffraction.
X 1: Interférences.

## Q2 0.75
E: Exprimer l'angle caractéristique θ en fonction de la largeur L de la tache centrale et de D (approximation des petits angles).
R: tan θ ≈ θ = (L/2)/D donc θ = L/(2D).
C 0.25 raisonnement: Triangle rectangle et approximation tan θ ≈ θ.
C 0.5 expression: θ = L/(2D).
X 2: θ = L/D (oubli du facteur ½).
X 2: θ = D/(2L).

## Q3 0.75
E: En déduire L en fonction de λ, a et D et montrer que L est proportionnelle à 1/a.
R: θ = λ/a = L/(2D) donc L = 2λD/a = k·(1/a) avec k = 2λD.
C 0.5 expression: L = 2λD/a.
C 0.25 raisonnement: Identification de la proportionnalité L = k/a avec k = 2λD.
X 1: L = λD/(2a).
X 2: Affirme la proportionnalité sans identifier k.

## Q4 0.5
E: Justifier que les résultats expérimentaux de la figure 3 sont compatibles avec la modélisation L = k/a.
R: Les points sont alignés sur une droite passant par l'origine : L est proportionnelle à 1/a.
C 0.5 raisonnement: Droite passant par l'origine (proportionnalité).
X 1: Dit seulement que « L augmente quand 1/a augmente ».

## Q5 0.75
E: Déterminer la valeur de k en précisant la méthode utilisée.
R: Coefficient directeur de la droite moyenne à l'aide d'un point M : k = L/(1/a) = 6,1×10^−3/1,6×10^3 ≈ 3,8×10^−6 m².
C 0.25 raisonnement: k = coefficient directeur de la droite (point bien choisi sur la droite).
C 0.25 calcul: k ≈ 3,8×10^−6.
C 0.25 unite: Unité m².
X 1: Calcule l'inverse (1/a)/L.
X 3: Oublie l'unité ou donne des m.

## Q6 0.5
E: Calculer la valeur du diamètre a du fil (L = 8,0 mm) à partir de la modélisation.
R: a = k/L = 3,85×10^−6/8,0×10^−3 = 4,8×10^−4 m = 0,48 mm.
C 0.25 expression: a = k/L.
C 0.25 calcul: a ≈ 0,48 mm.
X 1: a = k·L.
X 2: Garde L en mm et trouve 4,8×10^−7.

## Q7 0.5
E: Calculer l'incertitude-type u(a).
R: u(a) = 4,81×10^−4 × √[(0,05/3,85)² + (0,5/8,0)²] ≈ 3×10^−5 m = 0,03 mm.
C 0.25 calcul: Application de la formule avec les bonnes valeurs.
C 0.25 calcul: u(a) ≈ 0,03 mm (un chiffre significatif).
X 1: Additionne u(k) et u(L) directement.
X 2: Garde 4 chiffres significatifs pour u(a).

## Q8 0.75
E: Vérifier la compatibilité du résultat avec la valeur affichée aref = 0,45 mm et conclure sur l'usage de ce fil.
R: z = |0,48 − 0,45|/0,03 = 1 ≤ 2 : compatible. Diamètre au plus ≈ 0,51 mm, de l'ordre de 0,5 mm : fil utilisable.
C 0.25 calcul: z ≈ 1.
C 0.25 raisonnement: Comparaison z ≤ 2 : compatible.
C 0.25 conclusion: Fil utilisable pour la harpe (≈ 0,5 mm).
X 2: Conclut à l'incompatibilité car 0,48 ≠ 0,45.
X 3: Ne conclut pas sur l'usage du fil.

## Q9 0.5
E: Nommer et décrire le phénomène de conversion d'énergie lumineuse en énergie électrique dans le panneau photovoltaïque.
R: L'effet photoélectrique : des photons suffisamment énergétiques arrachent des électrons au matériau, ce qui crée un courant.
C 0.25 connaissance: Effet photoélectrique.
C 0.25 connaissance: Description : photons qui arrachent des électrons.
X 1: Effet Doppler ou effet Joule.
X 2: Dit que la lumière « chauffe » le panneau.

## Q10 0.75
E: Calculer le rendement η du panneau (Pm = 50 W) et commenter.
R: η = Pm/(E·S) = 50/(1 000 × 0,640 × 0,550) = 0,14 = 14 %, conforme au rendement annoncé.
C 0.25 expression: η = Pm/(E·S).
C 0.25 calcul: η ≈ 14 % (S = 0,352 m²).
C 0.25 conclusion: Conforme à la valeur annoncée.
X 2: Garde les dimensions en mm et trouve un rendement absurde.
X 1: Calcule E·S/Pm.

## Q11 0.5
E: Estimer la durée de charge de la batterie si toute l'intensité du panneau (2,8 A) lui est fournie, et commenter.
R: Δt = Q/I = 18,0/2,8 ≈ 6,4 h : un peu long mais réalisable dans une journée ensoleillée.
C 0.25 calcul: Δt ≈ 6,4 h.
C 0.25 conclusion: Commentaire : possible en une journée.
X 1: Calcule Q × I.

## Q12 0.75
E: Montrer que la tension uC lors de la charge vérifie duC/dt + uC/τ = E/τ avec τ = R·C.
R: Loi des mailles E = uR + uC ; uR = R·i ; i = C·duC/dt ; donc E = RC·duC/dt + uC ; en divisant par τ = RC : duC/dt + uC/τ = E/τ.
C 0.25 connaissance: Loi des mailles et loi d'Ohm.
C 0.25 expression: i = C·duC/dt.
C 0.25 expression: Forme finale avec τ = RC.
X 3: τ = R/C.
X 1: Écrit E = uR − uC.

## Q13 0.5
E: La solution est uC(t) = A·e^(−t/τ) + E. Déterminer la valeur de A.
R: À t = 0 le condensateur est déchargé : 0 = A + E donc A = −E = −5,0 V.
C 0.25 raisonnement: Condition initiale uC(0) = 0.
C 0.25 calcul: A = −5,0 V.
X 2: A = +5,0 V.

## Q14 0.5
E: Déterminer la constante de temps τ en expliquant la méthode graphique.
R: À t = τ, uC = 0,63·E = 3,15 V ; on lit τ ≈ 49 µs.
C 0.25 raisonnement: uC(τ) = 0,63 E (ou tangente à l'origine).
C 0.25 lecture: τ ≈ 49 µs.
X 1: Utilise 0,37 E pour une charge.

## Q15 0.5
E: En déduire la valeur expérimentale de la capacité C.
R: C = τ/R = 49×10^−6/2,00×10^3 ≈ 2,5×10^−8 F = 25 nF.
C 0.25 expression: C = τ/R.
C 0.25 calcul: C ≈ 25 nF.
X 1: C = τ·R.
X 2: Oublie la conversion des µs ou des kΩ.

## Q16 0.5
E: Calculer l'énergie libérée par le condensateur (chargé sous U1 = 1 500 V) quand un frelon touche la harpe.
R: Econd = ½ × 2,5×10^−8 × 1 500² ≈ 2,8×10^−2 J.
C 0.25 raisonnement: Utilisation de U1 = 1 500 V (et non 5,0 V).
C 0.25 calcul: Econd ≈ 2,8×10^−2 J.
X 1: Utilise U = 5,0 V.
X 2: Oublie le carré de la tension.

## Q17 0.75
E: Calculer l'énergie consommée par le module électronique sur une journée et la comparer à celle délivrée pour électrocuter un frelon.
R: Jour : 857 min × 98,8 = 8,47×10^4 J ; nuit : 583 min × 72,1 = 4,20×10^4 J ; total ≈ 1,27×10^5 J, très supérieur à 2,8×10^−2 J par frelon.
C 0.25 unite: Conversion des durées en minutes (857 et 583 min).
C 0.25 calcul: Total ≈ 1,27×10^5 J.
C 0.25 conclusion: Énergie par frelon négligeable devant la consommation du module.
X 1: Convertit 14 h 17 min en 14,17 h.
X 2: Oublie la consommation de nuit.

## Q18 0.75
E: Indiquer, en justifiant, si le nombre de frelons électrocutés influence beaucoup l'autonomie de la batterie. (Résolution de problème)
R: Énergie de la batterie : 18,0 × 3 600 × 12,0 = 7,78×10^5 J ; le module consomme 6 × 1,27×10^5 = 7,6×10^5 J en 6 jours ; 6 000 frelons ne demandent que 6 000 × 2,8×10^−2 ≈ 1,7×10^2 J : le nombre de frelons n'influence pas l'autonomie.
C 0.25 calcul: Énergie stockée dans la batterie ≈ 7,8×10^5 J.
C 0.25 calcul: Énergie pour les frelons ≈ 1,7×10^2 J sur 6 jours.
C 0.25 conclusion: Influence négligeable sur l'autonomie.
X 1: Oublie la conversion A·h → C.
X 3: Conclut que les frelons vident la batterie.
