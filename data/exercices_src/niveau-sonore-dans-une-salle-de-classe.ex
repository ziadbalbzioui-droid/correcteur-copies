@id: niveau-sonore-dans-une-salle-de-classe
@titre: Niveau sonore dans une salle de classe
@source: Labolycée — Bac 2026 Métropole J2 (sujet SI, partie sciences physiques), exercice A
@discipline: physique
@theme: Intensité sonore
@contexte: Niveau ambiant Lamb = 35 dB quand les élèves sont silencieux. Voix de l'enseignante : 70 dB à 1,0 m. I0 = 1,0×10^−12 W·m−2 ; L = 10·log(I/I0) ; source ponctuelle : I = k/d². Dernier rang à 8,0 m. La voix est audible si son niveau dépasse de 15 dB celui du bruit ambiant. Bavardages : surplus d'intensité Ibavardage = 1,0×10^−8 W·m−2 qui s'ajoute au bruit ambiant de 35 dB.

## Q1 0.75
E: Montrer que l'intensité sonore reçue à 1,0 m de l'enseignante vaut I1m = 1,0×10^−5 W·m−2.
R: I = I0·10^(L/10) = 1,0×10^−12 × 10^7 = 1,0×10^−5 W·m−2.
C 0.25 expression: Inversion de la relation : I = I0·10^(L/10).
C 0.5 calcul: I1m = 1,0×10^−5 W·m−2.
X 1: Écrit I = I0·10^L ou I = 10·log(L).
X 2: Erreur de puissance : 1,0×10^−6.

## Q2 0.75
E: En déduire que l'intensité sonore à 8,0 m vaut environ I8m = 1,6×10^−7 W·m−2.
R: I ∝ 1/d² : distance multipliée par 8, intensité divisée par 64 : I8m = 1,0×10^−5/64 = 1,6×10^−7 W·m−2.
C 0.25 raisonnement: Intensité divisée par d² (facteur 8² = 64).
C 0.5 calcul: I8m ≈ 1,6×10^−7 W·m−2.
X 1: Divise par 8 seulement (1,3×10^−6).
X 2: Multiplie par 64.

## Q3 0.5
E: Rappeler comment se nomme ce type d'atténuation sonore.
R: Atténuation géométrique.
C 0.5 connaissance: Atténuation géométrique.
X 1: Atténuation par absorption.

## Q4 1.25
E: Montrer que le niveau de la voix à 8,0 m vaut environ 52 dB et conclure sur l'audibilité au dernier rang quand les élèves sont silencieux.
R: L8m = 10 log(1,6×10^−7/1,0×10^−12) ≈ 52 dB ; 52 − 35 = 17 dB > 15 dB : la voix est audible.
C 0.5 calcul: L8m ≈ 52 dB.
C 0.25 raisonnement: Écart 52 − 35 = 17 dB comparé à 15 dB.
C 0.5 conclusion: Voix audible au dernier rang.
X 1: Calcule 10 log(I8m) sans diviser par I0.
X 2: Compare 52 dB à 15 dB seulement.

## Q5 0.75
E: Montrer que le bruit ambiant et les bavardages représentent une intensité totale d'environ 1,3×10^−8 W·m−2.
R: Les intensités s'additionnent : Itot = I0·10^3,5 + 1,0×10^−8 = 3,2×10^−9 + 1,0×10^−8 ≈ 1,3×10^−8 W·m−2.
C 0.25 raisonnement: Ce sont les intensités qui s'additionnent (pas les niveaux).
C 0.5 calcul: Itot ≈ 1,3×10^−8 W·m−2.
X 1: Additionne les niveaux en décibels.
X 2: Oublie l'intensité du bruit ambiant de 35 dB.

## Q6 1.0
E: L'enseignante ne change pas son niveau d'intensité sonore. Déterminer si l'élève du dernier rang peut encore suivre le cours.
R: Ltot = 10 log(1,3×10^−8/1,0×10^−12) ≈ 41 dB ; 52 − 41 = 11 dB < 15 dB : l'élève ne peut plus suivre correctement.
C 0.5 calcul: Ltot ≈ 41 dB.
C 0.5 conclusion: Écart de 11 dB < 15 dB : cours plus suivi correctement.
X 1: Calcule Ltot = 35 + 40 = 75 dB.
X 2: Conclut que c'est audible sans comparer à 15 dB.
