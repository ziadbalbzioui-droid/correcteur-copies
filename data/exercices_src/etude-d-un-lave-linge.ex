@id: etude-d-un-lave-linge
@titre: Étude d'un lave-linge
@source: Labolycée — Bac 2026 Métropole J1, exercice 1 (question Q13 du sujet écartée : erreur dans la figure)
@discipline: physique
@theme: Gaz parfait ; statique des fluides ; circuit RC ; transferts thermiques
@contexte: Cuve cubique de côté a = 60,0 cm (Vc = a³), test : remplissage à moitié ; débit d'eau Dv = 12×10^−3 m³·min−1. Chambre de compression cylindrique de rayon r = 3,0 cm reliée au bas de la cuve ; volume d'air initial V0 = 0,50 L à P0 = 1,01×10^5 Pa ; à l'arrêt du remplissage, hauteur d'eau dans la chambre h = 5,0 mm et pression P2 ; air gaz parfait à température constante (20 °C). Volume d'un cylindre V = π·R²·H. g = 9,81 N·kg−1 ; ρeau = 1,0×10^3 kg·m−3. Statique des fluides : P(z) + ρ·g·z = constante ; points A (surface de l'eau dans la cuve, à a/2) et B (surface de l'eau dans la chambre, à h). Cycle normal : ΔP = 150 Pa. Temporisateur : E = 4,5 V, R, C, interrupteur position 1 (charge) et 2 (décharge) ; le comparateur déclenche quand uR = E/3 ; C = 4,70 mF ; résistances disponibles 470 Ω, 5,0 kΩ, 100 kΩ ; durée voulue ≈ 30 s ; courbe de décharge (figure 3). Chauffage de Veau = 5,7 L de 20 °C à 30 °C, ceau = 4,18×10^3 J·kg−1·K−1, Pél = 2 kW intégralement transmis (Φ = Pél). Flux Φ = hc·S·(θthermo − θeau) ; sans brassage hc = 1,0×10^3, avec brassage 4,0×10^3 W·m−2·K−1 ; S = 0,020 m². Figures 4 et 5 : simulation (avec brassage) de la température de l'eau (30 °C atteints en 120 s sans tartre, 140 s avec 2 mm de tartre) et du thermoplongeur (≈ 56 °C à 120 s sans tartre).

## Q1 0.75
E: Exprimer la durée Δt1 pour remplir la cuve à moitié en fonction de Dv et a, puis la calculer en minutes.
R: Δt1 = (a³/2)/Dv = 0,600³/(2 × 12×10^−3) = 9 min.
C 0.25 expression: Δt1 = a³/(2Dv).
C 0.25 unite: a converti en mètres.
C 0.25 calcul: Δt1 = 9 min.
X 2: Garde a = 60,0 cm et obtient 9×10^6 min.
X 1: Oublie le facteur ½ (18 min).

## Q2 0.5
E: Justifier que la pression augmente dans la chambre de compression lors du remplissage.
R: L'eau qui monte réduit le volume de l'air ; à quantité et température constantes, P·V = constante (Boyle-Mariotte) donc P augmente.
C 0.25 raisonnement: Volume d'air diminue.
C 0.25 connaissance: P·V = constante à n et T fixés : P augmente.
X 2: Dit que la pression augmente car la température augmente.

## Q3 0.5
E: Exprimer le volume V2 de l'air à l'arrêt du remplissage en fonction de V0, r et h.
R: V2 = V0 − π·r²·h.
C 0.5 expression: V2 = V0 − π r² h.
X 1: V2 = V0 + π r² h.

## Q4 0.75
E: Exprimer P2 puis montrer que ΔP = P2 − P0 = P0·π·r²·h/(V0 − π·r²·h).
R: P0·V0 = P2·V2 donc P2 = P0·V0/(V0 − πr²h) ; ΔP = P0·[V0/(V0 − πr²h) − 1] = P0·πr²h/(V0 − πr²h).
C 0.25 expression: P2 = P0·V0/(V0 − πr²h).
C 0.5 raisonnement: Mise au même dénominateur menant à l'expression de ΔP.
X 1: Écrit P2 = P0·V2/V0.
X 2: Erreur de signe dans la soustraction.

## Q5 0.75
E: Calculer ΔP lors du test et commenter par rapport à un cycle normal (ΔP = 150 Pa).
R: πr²h = π × (3,0×10^−2)² × 5,0×10^−3 = 1,4×10^−5 m³ ; ΔP = 1,01×10^5 × 1,4×10^−5/(0,50×10^−3 − 1,4×10^−5) ≈ 2,9×10^3 Pa, bien supérieur à 150 Pa : en cycle normal la cuve est beaucoup moins remplie.
C 0.25 unite: Conversions (V0 en m³, r et h en m).
C 0.25 calcul: ΔP ≈ 2,9×10^3 Pa.
C 0.25 conclusion: Bien plus que 150 Pa : cuve moins remplie en cycle normal.
X 1: Garde V0 = 0,50 (L) avec r en m.
X 3: Ne commente pas l'écart.

## Q6 0.5
E: Retrouver la valeur de ΔP à l'aide de la loi fondamentale de la statique des fluides entre A et B.
R: ΔP = PB − PA = ρ·g·(zA − zB) = ρ·g·(a/2 − h) = 1,0×10^3 × 9,81 × (0,30 − 0,005) ≈ 2,9×10^3 Pa.
C 0.25 expression: ΔP = ρ·g·(zA − zB) avec zA − zB = a/2 − h.
C 0.25 calcul: ≈ 2,9×10^3 Pa.
X 1: Prend zA − zB = a (60 cm).

## Q7 0.5
E: Déterminer le volume d'eau contenu dans la cuve en fonctionnement normal (ΔP = 150 Pa).
R: H = ΔP/(ρg) = 150/(1,0×10^3 × 9,81) = 1,5×10^−2 m ; Veau = a²·H = 0,600² × 1,5×10^−2 ≈ 5,5×10^−3 m³ = 5,5 L.
C 0.25 calcul: Hauteur d'eau H ≈ 1,5 cm.
C 0.25 calcul: Veau ≈ 5,5 L.
X 1: Calcule H = ρ·g/ΔP.
X 2: Utilise a³ au lieu de a²·H.

## Q8 0.75
E: Montrer que uC + R·C·duC/dt = E lors de la charge.
R: Loi des mailles E = uR + uC ; loi d'Ohm uR = R·i ; i = C·duC/dt ; d'où E = RC·duC/dt + uC.
C 0.25 connaissance: Loi des mailles et loi d'Ohm.
C 0.25 expression: i = C·duC/dt.
C 0.25 expression: Équation obtenue.
X 2: i = C·uC.
X 1: E = uR − uC.

## Q9 0.5
E: Avec uC(t) = A·(1 − e^(−t/τ)), déterminer l'expression de A.
R: Quand t → ∞ le condensateur est chargé : uC = E = A, donc A = E.
C 0.25 raisonnement: Régime permanent (t → ∞) ou report dans l'équation.
C 0.25 expression: A = E.
X 2: A = −E.

## Q10 0.5
E: En déduire que uR(t) = E·e^(−t/τ).
R: uR = E − uC = E − E(1 − e^(−t/τ)) = E·e^(−t/τ).
C 0.5 raisonnement: uR = E − uC puis simplification.
X 1: Écrit uR = uC − E.

## Q11 0.5
E: Montrer que la date de fin de temporisation vaut tseuil = τ·ln 3.
R: E·e^(−tseuil/τ) = E/3 donc e^(−tseuil/τ) = 1/3, −tseuil/τ = −ln 3, tseuil = τ ln 3.
C 0.25 expression: E·e^(−tseuil/τ) = E/3.
C 0.25 raisonnement: Passage au logarithme : tseuil = τ ln 3.
X 2: Obtient tseuil = τ/ln 3 ou τ·ln(1/3).

## Q12 0.75
E: Déterminer la résistance à utiliser (parmi 470 Ω, 5,0 kΩ, 100 kΩ) pour une temporisation voisine de 30 s avec C = 4,70 mF.
R: R = Δt2/(C·ln 3) = 30/(4,70×10^−3 × ln 3) ≈ 5,8×10^3 Ω : on choisit R2 = 5,0 kΩ.
C 0.25 expression: R = Δt2/(C·ln 3).
C 0.25 calcul: R ≈ 5,8 kΩ.
C 0.25 conclusion: Choix de R2 = 5,0 kΩ.
X 2: Oublie la conversion des mF.
X 3: Choisit 100 kΩ.

## Q14 0.5
E: Déterminer graphiquement la constante de temps τexp du circuit lors de la décharge (figure 3) et commenter.
R: Tangente à l'origine (ou 37 % de la valeur initiale) : τexp ≈ 24 à 26 s ; Δt2 = τ ln 3 ≈ 26 à 29 s, conforme aux 30 s visées (RC = 23,5 s).
C 0.25 lecture: τexp ≈ 25 s (méthode explicitée).
C 0.25 conclusion: Cohérent avec RC et la temporisation voulue.
X 1: Utilise 63 % de la valeur initiale pour une décharge.
T: Toute méthode graphique correcte acceptée (le sujet présentait une ambiguïté sur le signe de uR).

## Q15 0.5
E: Nommer les trois modes de transfert thermique et indiquer celui qui peut être négligé lors du chauffage de l'eau.
R: Conduction, convection, rayonnement ; le rayonnement est négligeable (température du thermoplongeur trop basse).
C 0.25 connaissance: Les trois modes.
C 0.25 raisonnement: Rayonnement négligé.
X 2: Néglige la convection alors que l'eau est brassée.

## Q16 0.5
E: Montrer que le transfert thermique nécessaire pour chauffer l'eau de 20 °C à 30 °C vaut environ 0,24 MJ.
R: Q = ρ·V·c·Δθ = 1,0×10^3 × 5,7×10^−3 × 4,18×10^3 × 10 ≈ 2,4×10^5 J = 0,24 MJ.
C 0.25 expression: Q = m·c·Δθ avec m = ρ·V.
C 0.25 calcul: Q ≈ 0,24 MJ.
X 1: Garde V = 5,7 (L) avec ρ en kg·m−3.

## Q17 0.5
E: Calculer la durée de fonctionnement du thermoplongeur Δt3 en minutes.
R: Δt3 = Q/Pél = 2,4×10^5/2×10^3 ≈ 1,2×10^2 s ≈ 2 min.
C 0.25 expression: Δt3 = Q/P.
C 0.25 calcul: ≈ 2 min.
X 1: Calcule P/Q.

## Q18 0.75
E: Déterminer la température du thermoplongeur, avec et sans brassage, quand l'eau atteint 30 °C.
R: θthermo = θeau + Φ/(hc·S) : avec brassage 30 + 2×10^3/(4,0×10^3 × 0,020) = 55 °C ; sans brassage 30 + 100 = 130 °C.
C 0.25 expression: θthermo = θeau + Φ/(hc·S).
C 0.25 calcul: Avec brassage ≈ 55 °C.
C 0.25 calcul: Sans brassage ≈ 130 °C.
X 1: Oublie d'ajouter θeau.
X 2: Inverse les coefficients avec/sans brassage.

## Q19 0.5
E: À l'aide des figures 4 et 5, déterminer la durée de chauffage sans tartre puis la température atteinte par le thermoplongeur, et comparer à Q18.
R: 120 s pour passer de 20 à 30 °C sans tartre ; à 120 s, θthermo ≈ 56 °C, proche des 55 °C calculés.
C 0.25 lecture: Durée ≈ 120 s puis θthermo ≈ 56 °C.
C 0.25 conclusion: Cohérent avec la valeur avec brassage de Q18.
X 1: Lit la courbe « avec tartre ».

## Q20 0.5
E: À l'aide de la figure 4, montrer que le tartre augmente la consommation énergétique d'environ 15 %.
R: Avec tartre 140 s au lieu de 120 s : 140/120 ≈ 1,17 (120 × 1,15 = 138 s) ; à puissance constante E = P·Δt augmente d'environ 15 %.
C 0.25 lecture: Durées 120 s et 140 s.
C 0.25 raisonnement: E = P·Δt à P constante : augmentation ≈ 15 %.
X 1: Compare les températures au lieu des durées.
