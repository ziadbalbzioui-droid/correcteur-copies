@id: j-ai-froid-aux-pieds-sur-le-carrelage
@titre: « J'ai froid aux pieds sur le carrelage, je préfère le parquet ! »
@source: Labolycée — Bac 2026 Amérique du Nord J2, exercice 1
@discipline: physique
@theme: Thermodynamique ; transferts thermiques ; incertitudes
@contexte: Effusivité d'un matériau E = √(λ·cv), λ conductivité thermique (J·K−1·m−1·s−1), cv = C/V capacité thermique volumique (J·K−1·m−3). λbois = 0,14 ; λcarrelage = 1,3 ; λsilicone = 0,80 J·K−1·m−1·s−1. Ceau = meau·ceau avec ceau = 4,18×10^3 J·K−1·kg−1. ΔU = C·ΔT pour un système incompressible. Calorimètre (aucun travail ni transfert avec l'extérieur) : 720 g d'eau à 25,4 °C, carrelage introduit à 39,7 °C, équilibre à 25,9 °C. Volume du carrelage 5,50×10^−5 m3. Ebois = 0,476×10^3 ; Esilicone = 0,756×10^3 ; Ecarrelage = 1,60×10^3 J·K−1·m−2·s−1/2. T(K) = θ(°C) + 273. Température de contact : Tcalcul.AB = (EA·TA + EB·TB)/(EA + EB). Silicone à 34,1 °C, bois à 19,6 °C, contact mesuré θmesure.SB = 28,3 °C ; silicone-carrelage : Tmesure.SC = 297,2 K, Tcalcul.SC = 297,4 K ; incertitude type 0,2 °C. Poche de silicone dans un thermostat eau/glace à 0 °C ; loi de Newton φ = h·S·(θT − θ) ; τ = Csilicone/(h·S) ; θ(t) = (θ(0) − θT)·e^(−t/τ) + θT. Csilicone = 179 J·K−1, S = 0,0172 m2, hair-silicone = 3,51 J·s−1·K−1·m−2. Courbe expérimentale et modèle fournis en annexe.

## Q1 0.75
E: Montrer que l'effusivité s'exprime en J·K−1·m−2·s−1/2.
R: E = λ^1/2·cv^1/2 → (J·K−1·m−1·s−1)^1/2·(J·K−1·m−3)^1/2 = J·K−1·m−2·s−1/2.
C 0.25 expression: E écrit comme produit λ^1/2 × cv^1/2 (racine du produit).
C 0.5 unite: Analyse d'unités menée jusqu'à J·K−1·m−2·s−1/2.
X 1: Écrit E = λ × cv sans la racine.
X 2: Additionne les exposants de m de façon fausse et obtient m−3/2.
T: Raisonnement par dimensions accepté.

## Q2 0.25
E: Indiquer le sens dans lequel s'opère le transfert thermique entre le corps chaud et le corps froid.
R: Du corps chaud (carrelage) vers le corps froid (eau).
C 0.25 connaissance: Transfert du carrelage (chaud) vers l'eau (froide).
X 1: Transfert de l'eau vers le carrelage.

## Q3 0.75
E: Rappeler le premier principe de la thermodynamique, en définir les termes et leurs unités. L'appliquer au système dans le calorimètre.
R: ΔU = W + Q, énergies en joules (ΔU variation d'énergie interne, W travail, Q transfert thermique). Dans le calorimètre W = 0 et Q = 0 donc ΔU = 0.
C 0.25 connaissance: ΔU = W + Q.
C 0.25 connaissance: Termes définis, unité joule.
C 0.25 raisonnement: Application : W = 0 et Q = 0 donc ΔU(eau + carrelage) = 0.
X 1: Écrit ΔU = W − Q.
X 3: Conclut ΔU = Q ≠ 0 en oubliant que le calorimètre est isolé.
X 2: Donne les énergies en watts.

## Q4 0.5
E: Montrer que la variation d'énergie interne de l'eau dans le calorimètre vaut 1,50×10^3 J.
R: ΔUeau = meau·ceau·ΔT = 0,720 × 4,18×10^3 × (25,9 − 25,4) = 1,50×10^3 J.
C 0.25 expression: ΔUeau = meau·ceau·(θf − θi).
C 0.25 calcul: Application numérique avec m = 0,720 kg donnant 1,50×10^3 J.
X 2: Garde m = 720 (g) et trouve 1,50×10^6 J.
X 1: Utilise ΔT = 39,7 − 25,9.
T: Pas besoin de convertir en kelvin (même écart).

## Q5 0.75
E: En déduire que la capacité thermique du morceau de carrelage vaut Ccarrelage = 109 J·K−1.
R: ΔUeau + ΔUcarrelage = 0 donc Ccarrelage = −ΔUeau/(θf − θcarrelage) = −1,50×10^3/(25,9 − 39,7) = 109 J·K−1.
C 0.25 raisonnement: ΔUcarrelage = −ΔUeau.
C 0.25 expression: Ccarrelage = −ΔUeau/ΔTcarrelage.
C 0.25 calcul: ΔT carrelage = 25,9 − 39,7 = −13,8 °C et résultat 109 J·K−1.
X 1: Oublie le signe et écrit ΔUcarrelage = ΔUeau.
X 3: Prend ΔT = 39,7 − 25,4.

## Q6 0.5
E: Calculer la valeur de la capacité thermique volumique du carrelage cv carrelage (volume 5,50×10^−5 m3).
R: cv = C/V = 109/5,50×10^−5 = 1,98×10^6 J·K−1·m−3.
C 0.25 calcul: cv ≈ 1,98×10^6.
C 0.25 unite: Unité J·K−1·m−3.
X 1: Calcule C × V.
X 2: Donne l'unité J·K−1.

## Q7 0.5
E: Montrer que l'effusivité du carrelage vaut Ecarrelage = 1,60×10^3 J·K−1·m−2·s−1/2.
R: E = √(1,3 × 1,98×10^6) = 1,6×10^3 J·K−1·m−2·s−1/2.
C 0.25 expression: E = √(λcarrelage·cv).
C 0.25 calcul: Valeur ≈ 1,6×10^3.
X 1: Oublie la racine et obtient 2,6×10^6.
X 2: Utilise λ du bois.

## Q8 0.5
E: Justifier la cohérence des valeurs d'effusivité des matériaux par rapport au texte d'introduction.
R: Ebois est environ 3 fois plus faible que Ecarrelage : le bois se réchauffe vite en surface (faible effusivité) alors que le carrelage absorbe l'énergie sans se réchauffer, comme le dit le texte.
C 0.25 raisonnement: Comparaison chiffrée : Ebois < Ecarrelage.
C 0.25 conclusion: Lien avec le texte : forte effusivité (carrelage) absorbe sans se réchauffer, faible effusivité (bois) chauffe en surface.
X 1: Affirme que le bois a la plus grande effusivité.
X 2: Compare les valeurs sans faire le lien avec le texte.

## Q9 0.25
E: Exprimer la valeur de Tmesure.SB en kelvin.
R: Tmesure.SB = 28,3 + 273 = 301,3 K.
C 0.25 calcul: 301,3 K (ou 301 K).
X 1: Soustrait 273 et obtient −244,7 K.

## Q10 0.75
E: Calculer la valeur de la température de contact théorique Tcalcul.SB entre la poche de silicone et le bois.
R: Tcalcul.SB = [0,756×10^3 × (34,1 + 273) + 0,476×10^3 × (19,6 + 273)]/(0,756×10^3 + 0,476×10^3) ≈ 301,5 K soit ≈ 28 °C.
C 0.25 expression: Relation appliquée avec Esilicone et Ebois.
C 0.25 unite: Températures converties en kelvin.
C 0.25 calcul: Résultat ≈ 301,5 K (≈ 28 °C).
X 3: Inverse les effusivités des deux matériaux.
X 2: Calcule en degrés Celsius sans conversion puis ajoute 273 au mauvais endroit.
T: Le calcul en °C donne le même résultat ici (relation barycentrique) : accepté s'il est cohérent.

## Q11 0.75
E: Comparer les températures de contact mesurées Tmesure.SB et Tmesure.SC aux températures calculées et conclure.
R: 301,3 K mesuré contre 301,5 K calculé ; 297,2 K contre 297,4 K : écarts de 0,2 K égaux à l'incertitude type (z = 1 < 2) : mesures en accord avec le modèle.
C 0.25 calcul: Écarts calculés (0,2 K) pour les deux contacts.
C 0.25 raisonnement: Écart comparé à l'incertitude type (ou z-score ≤ 2).
C 0.25 conclusion: Conclusion : modèle validé.
X 2: Compare les écarts à zéro et conclut à un désaccord.
X 3: Conclut sans comparer à l'incertitude.

## Q12 0.5
E: Expliquer les raisons de la sensation décrite dans le titre de l'exercice.
R: La température de contact avec le carrelage (297,2 K) est plus basse qu'avec le bois (301,3 K) car le carrelage a une plus forte effusivité : le transfert thermique depuis le pied est plus important, d'où la sensation de froid.
C 0.25 raisonnement: Tcontact carrelage < Tcontact bois.
C 0.25 conclusion: Lien avec l'effusivité et un transfert thermique plus important depuis le pied.
X 1: Dit que le carrelage est réellement plus froid que le bois.
X 2: Évoque seulement la conductivité sans comparer les températures de contact.

## Q13 0.25
E: Préciser quel transfert thermique supplémentaire, lié à la présence d'eau liquide, apparaît dans le thermostat.
R: Un transfert par convection.
C 0.25 connaissance: Convection.
X 1: Rayonnement.

## Q14 0.25
E: Donner l'expression du transfert thermique Q en fonction du flux thermique φ pendant une durée très petite Δt.
R: Q = φ·Δt.
C 0.25 expression: Q = φ × Δt.
X 1: Q = φ/Δt.

## Q15 1.25
E: Montrer, par application du premier principe au silicone, que la température vérifie dθ/dt + θ/τ = θT/τ avec τ = Csilicone/(h·S).
R: ΔU = Q (W = 0), Csilicone·Δθ = φ·Δt = h·S·(θT − θ)·Δt ; quand Δt → 0 : dθ/dt = (h·S/Csilicone)(θT − θ) = (θT − θ)/τ, d'où dθ/dt + θ/τ = θT/τ.
C 0.25 raisonnement: Premier principe : ΔU = Q car W = 0.
C 0.25 expression: Csilicone·Δθ = φ·Δt.
C 0.25 expression: Introduction de la loi de Newton φ = h·S·(θT − θ).
C 0.25 raisonnement: Passage à la dérivée dθ/dt quand Δt → 0.
C 0.25 expression: Identification de 1/τ = h·S/Csilicone et forme finale.
X 3: Écrit φ = h·S·(θ − θT) et obtient un signe faux.
X 2: Écrit Csilicone·Δθ = φ/Δt.
X 5: Pose τ = h·S/Csilicone.

## Q16 0.5
E: Comparer les deux courbes de l'annexe (mesures et modèle) et commenter.
R: Les courbes ne se superposent pas parfaitement mais sont assez proches : le modèle exponentiel est compatible avec l'expérience.
C 0.25 raisonnement: Constat d'écarts faibles entre courbe expérimentale et modèle.
C 0.25 conclusion: Modèle jugé compatible.
X 2: Conclut que le modèle est faux à cause du moindre écart.

## Q17 0.75
E: Déterminer la valeur du temps caractéristique τ par construction graphique (annexe).
R: Tangente à l'origine : elle coupe l'asymptote θ = θT = 0 °C (axe des temps) en t = τ ≈ 1×10^3 s (modèle : 1,04×10^3 s).
C 0.25 raisonnement: Méthode : tangente à l'origine et intersection avec l'asymptote θT.
C 0.5 lecture: τ ≈ 1×10^3 s.
X 1: Trace la tangente à un point quelconque de la courbe au lieu de l'origine.
X 2: Lit τ ≈ 5×10^3 s (durée du régime transitoire).
T: Méthode des 37 % (θ = 0,37 θ(0)) acceptée.
A: Lecture directe dans l'équation du modèle : τ = 1,04×10^3 s.

## Q18 0.75
E: Calculer heau-silicone sachant que Csilicone = 179 J·K−1 et S = 0,0172 m2.
R: h = Csilicone/(τ·S) = 179/(1×10^3 × 0,0172) ≈ 1×10^1 J·s−1·K−1·m−2.
C 0.25 expression: h = Csilicone/(τ·S).
C 0.25 calcul: Valeur ≈ 10 (selon le τ trouvé).
C 0.25 unite: Unité J·s−1·K−1·m−2.
X 1: h = τ·S/Csilicone.
X 3: Oublie l'unité.

## Q19 0.5
E: Comparer les deux coefficients conducto-convectifs et indiquer le fluide dans lequel le pied se refroidit le plus vite.
R: heau-silicone (≈ 10) > hair-silicone (3,51) : le flux est plus grand dans l'eau, le pied se refroidit plus vite dans l'eau.
C 0.25 raisonnement: Comparaison heau > hair.
C 0.25 conclusion: Le pied se refroidit plus vite dans l'eau.
X 2: Conclut que l'air refroidit plus vite.
