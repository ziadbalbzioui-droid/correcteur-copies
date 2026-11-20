# Grilles de notation — à valider

Pour chaque question, vérifier : le corrigé est-il juste ? les critères couvrent-ils tout le barème ?
les erreurs proposées sont-elles réalistes ? Cocher la case quand c'est validé ; corriger directement
le fichier data/exercices/<id>.json sinon, puis relancer `python scripts/validate_exercices.py`.

## Acidité des sols (9 pts) — `acidite-des-sols`
*Labolycée — Bac 2026 Asie J1, exercice 1* — chimie, Acide-base ; pH ; stœchiométrie

**Contexte** : Acide fulvique (groupes entourés : alcool, acide carboxylique, cétone). Couples H2CO3/HCO3− (pKA1) et HCO3−/CO3^2− (pKA2). Figure 2 (diagramme de distribution) : espèce 1 majoritaire à pH faible, espèce 2 au milieu, espèce 3 à pH élevé ; les courbes 1 et 2 se croisent à pH ≈ 6,4. Terre de bruyère : pH ≈ 5. Chaulage avec Ca(OH)2 : solution S, m = 0,250 g dans V = 200 mL ; Ke = 1,00×10^−14 ; M(Ca(OH)2) = 74,0 g/mol ; 1 ha = 1,00×10^4 m² ; 1 t = 1,00×10^3 kg. Figure 3 : pour 100 g de terre, il faut n = 2,5 mmol d'ions calcium pour atteindre pH = 6,50. Masse de sol à chauler (en tonnes) : mc = 1,4×S×e (S en m², e en m). Parcelle de 1,00 ha traitée sur 10,0 cm, pH visé 6,50.

### Q1 (0,75 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Compléter le tableau de l'annexe avec les familles des groupes entourés.

**Corrigé** : Alcool, acide carboxylique, cétone.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,75 | connaissance | Familles correctes. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Préciser la famille qui contribue à l'acidité de la molécule.

**Corrigé** : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Acide carboxylique. |
| C2 | 0,25 | raisonnement | Justification : cède un proton H+. |

Erreurs typiques : [C1] Répond « alcool ». ; [C2] Pas de justification.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.

**Corrigé** : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Espèce 1 = H2CO3. |
| C2 | 0,25 | lecture | Espèce 2 = HCO3−. |
| C3 | 0,25 | lecture | Espèce 3 = CO3^2−. |

Erreurs typiques : [C1] Inverse les espèces 1 et 3.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.

**Corrigé** : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Amphotère (ampholyte). |
| C2 | 0,25 | raisonnement | Acide d'un couple et base de l'autre. |

Erreurs typiques : [C1] Répond « neutre ». ; [C2] Pas de justification.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Donner l'expression de KA1.

**Corrigé** : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | expression | KA1 = [HCO3−][H3O+]/([H2CO3]·c°). |

Erreurs typiques : [C1] Expression inversée. ; [C1] Fait apparaître [H2O].

Tolérances : c° omise acceptée si cohérente.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).

**Corrigé** : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | pKA1 = −log KA1. |
| C2 | 0,25 | expression | Propriété log(a·b) = log a + log b. |
| C3 | 0,25 | expression | Identification de pH = −log[H3O+] et réarrangement. |

Erreurs typiques : [C3] Erreur de signe : pH = pKA1 − log(…). ; [C2] Écrit log(a/b) = log a / log b.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.

**Corrigé** : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Concentrations égales ⇒ pH = pKA1. |
| C2 | 0,25 | lecture | Intersection des courbes 1 et 2. |
| C3 | 0,25 | lecture | pKA1 ≈ 6,4. |

Erreurs typiques : [C2] Utilise l'intersection des courbes 2 et 3 (≈ 10,3). ; [C1] Lecture sans justification.

Tolérances : 6,3 à 6,5.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).

**Corrigé** : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison pH < pKA1. |
| C2 | 0,25 | conclusion | H2CO3. |

Erreurs typiques : [C2] Répond HCO3−.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Écrire l'équation de dissolution de Ca(OH)2(s) dans l'eau.

**Corrigé** : Ca(OH)2(s) → Ca2+(aq) + 2HO−(aq).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | equation | Ca(OH)2 → Ca2+ + 2HO−. |

Erreurs typiques : [C1] Oublie le coefficient 2. ; [C1] Écrit Ca+.

- [ ] grille validée

### Q10 (1 pt)
**Énoncé** : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.

**Corrigé** : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | n(HO−) = 2·n(Ca(OH)2). |
| C2 | 0,25 | expression | n = m/M. |
| C3 | 0,25 | unite | V = 0,200 L. |
| C4 | 0,25 | calcul | 3,38×10^−2 mol/L. |

Erreurs typiques : [C1] Oublie le facteur 2 (1,69×10^−2). ; [C3] V = 200 L.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : En déduire le pH de la solution S.

**Corrigé** : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | [H3O+] = Ke/[HO−]. |
| C2 | 0,25 | calcul | pH ≈ 12,5. |

Erreurs typiques : [C2] Calcule −log[HO−] = 1,5. ; [C1] Ignore Ke.

Méthodes alternatives : pOH = 1,47 puis pH = 14 − pOH.

- [ ] grille validée

### Q12 (2 pt)
**Énoncé** : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)

**Corrigé** : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Masse de sol 1,4×10^3 t (e = 0,100 m). |
| C2 | 0,25 | lecture | 2,5 mmol pour 100 g lus à pH 6,50. |
| C3 | 0,25 | unite | Conversion des tonnes en g. |
| C4 | 0,25 | raisonnement | Proportionnalité pour la parcelle entière. |
| C5 | 0,25 | calcul | n(Ca2+) ≈ 3,5×10^4 mol. |
| C6 | 0,25 | raisonnement | n(Ca(OH)2) = n(Ca2+). |
| C7 | 0,25 | calcul | m ≈ 2,6 t. |
| C8 | 0,25 | conclusion | Commentaire sur la vraisemblance. |

Erreurs typiques : [C1] e = 10,0 m (cm non converti). ; [C6] n(Ca(OH)2) = n(Ca2+)/2. ; [C2] Lit la quantité pour pH = 5.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Acidité totale d'un vin (4 pts) — `acidite-totale-d-un-vin`
*Labolycée — Bac 2024 Amérique du Nord J2, exercice 3* — chimie, Acide-base ; titrage ; incertitudes

**Contexte** : L'acide tartrique possède deux groupes hydroxyle (OH) et deux groupes carboxyle (COOH). Données : pKA(H2CO3/HCO3−) = 6,4 ; pKA(HCO3−/CO3^2−) = 10,3 ; M(H2SO4) = 98,1 g/mol ; M(acide tartrique) = 150,0 g/mol. Indicateurs : jaune d'alizarine R 1,9–3,3 ; bleu de bromothymol 6,0–7,6 ; phénolphtaléine 8,2–10,0. u(moyenne) = s/√n ; comparaison : |Xmes − Xref|/u. Le vin est dégazé sous vide pour éliminer l'acide carbonique, puis titré par la soude ; l'équivalence est atteinte à pH = 7,0 ; pH du vin entre 2,70 et 3,70. Acidité totale AT = concentration en masse équivalente en H2SO4 ; réglementation : 3,0 à 6,0 g/L. H2SO4 + 2HO− → SO4^2− + 2H2O ; CB = 0,100 mol/L ; VA = 5,0 mL ; VB = 3,5 mL. Valeur souhaitée par le viticulteur : 3,45 g/L. Dix mesures (g/L) : 3,41 ; 3,38 ; 3,52 ; 3,45 ; 3,43 ; 3,45 ; 3,44 ; 3,41 ; 3,42 ; 3,40 (écart-type s ≈ 3,84×10^−2). En Alsace, AT est exprimée en équivalent acide tartrique (diacide H2A) : propositions a. 3,0–6,0 g/L ; b. 4,6–9,2 g/L ; c. 1,8–3,2 g/L.

### Q1 (0,25 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Reproduire la formule topologique de l'acide tartrique et entourer les groupes caractéristiques.

**Corrigé** : Deux groupes OH et deux groupes COOH entourés.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Groupes entourés. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Nommer les familles fonctionnelles correspondant aux groupes de l'acide tartrique.

**Corrigé** : Groupe hydroxyle → alcool ; groupe carboxyle → acide carboxylique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Alcool. |
| C2 | 0,25 | connaissance | Acide carboxylique. |

Erreurs typiques : [C2] Nomme les COOH « esters ». ; [C1] Nomme les OH « phénols ».

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Décrire le diagramme de prédominance des couples H2CO3/HCO3− et HCO3−/CO3^2−.

**Corrigé** : pH < 6,4 : H2CO3 prédomine ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Frontières à 6,4 et 10,3. |
| C2 | 0,25 | raisonnement | Ordre H2CO3 / HCO3− / CO3^2− quand le pH augmente. |

Erreurs typiques : [C2] Ordre inversé. ; [C1] Une seule frontière.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : En déduire pourquoi il faut éliminer l'acide carbonique avant le titrage.

**Corrigé** : Au pH du vin (2,7–3,7 < 6,4), l'acide carbonique H2CO3 prédomine ; étant un acide, il réagirait avec HO− et fausserait le titrage.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Au pH du vin, H2CO3 est la forme présente. |
| C2 | 0,25 | raisonnement | Il serait titré par la soude : résultat faussé. |

Erreurs typiques : [C1] Dit que CO3^2− prédomine dans le vin. ; [C2] Justifie seulement par « les bulles gênent ».

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, l'indicateur coloré à utiliser.

**Corrigé** : Le pH à l'équivalence (7,0) doit être dans la zone de virage : bleu de bromothymol (6,0–7,6).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Critère : pHéq dans la zone de virage. |
| C2 | 0,25 | conclusion | Bleu de bromothymol. |

Erreurs typiques : [C2] Choisit la phénolphtaléine. ; [C1] Choisit d'après le pH du vin (jaune d'alizarine).

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).

**Corrigé** : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence avec le facteur 2. |
| C2 | 0,25 | calcul | CA = 3,5×10^−2 mol/L. |
| C3 | 0,25 | calcul | AT ≈ 3,4 g/L. |

Erreurs typiques : [C1] Oublie le facteur 2 (AT ≈ 6,9 g/L). ; [C3] Utilise la masse molaire de l'acide tartrique.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.

**Corrigé** : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L. |
| C2 | 0,25 | unite | Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales). |

Erreurs typiques : [C1] Divise par n au lieu de √n. ; [C2] Écrit 3,431 ± 0,0121.

- [ ] grille validée

### Q8 (0,25 pt)
**Énoncé** : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.

**Corrigé** : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | conclusion | z ≈ 1 (< 2), donc en accord. |

Erreurs typiques : [C1] Conclut au désaccord car 3,43 ≠ 3,45.

Tolérances : Cohérent avec les valeurs de Q7.

- [ ] grille validée

### Q9 (0,25 pt)
**Énoncé** : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.

**Corrigé** : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Rapport des masses molaires (150,0/98,1), d'où la proposition b. |

Erreurs typiques : [C1] Choisit c (rapport inversé). ; [C1] Choisit a sans justification.

- [ ] grille validée

## Analyse d'un comprimé d'aspirine (4 pts) — `analyse-d-un-comprime`
*Labolycée — Bac 2026 Centres étrangers 1 J1, exercice 3* — chimie, Spectroscopie IR ; titrage pH-métrique

**Contexte** : Comprimé d'aspirine 500 mg saisi par les douanes. L'aspirine contient un groupe carboxyle (COOH) et un groupe ester (COO–C) sur un cycle benzénique. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; O–H alcool 3 200–3 400 ; C=O ester 1 700–1 740 ; C=O acide 1 680–1 710 (fines). Le spectre de l'échantillon présente une bande large entre 2 500 et 3 200 cm^−1 et des bandes fortes et fines vers 1 700 cm^−1. Solution S : comprimé dissous dans V = 500,0 mL ; Va = 20,0 mL titrés par la soude Cb = 1,00×10^−2 mol/L, préparée à partir de C0 = 5,00×10^−2 mol/L. Verrerie : fioles jaugées 50,0 / 100,0 / 200,0 mL ; pipettes jaugées 1,0 / 2,0 / 10,0 / 25,0 mL. Courbe pH-métrique : la méthode des tangentes donne VE ≈ 8,8 mL. Tolérance de la pharmacopée : ±15 % de la masse affichée ; M(aspirine) = 180,2 g/mol.

### Q1 (0,5 pt)
**Énoncé** : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.

**Corrigé** : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Carboxyle → acide carboxylique. |
| C2 | 0,25 | connaissance | Ester → ester. |

Erreurs typiques : [C2] Nomme le groupe ester « cétone » ou « éther ». ; [C1] Confond groupe caractéristique et famille (« groupe acide carboxylique »).

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Justifier que le spectre IR peut correspondre à celui de l'aspirine.

**Corrigé** : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Bande O–H acide (2 500–3 200 cm^−1, large). |
| C2 | 0,25 | lecture | Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine. |

Erreurs typiques : [C1] Attribue la bande large à un O–H d'alcool. ; [C2] Ne relie pas les bandes aux groupes de la molécule.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.

**Corrigé** : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Facteur de dilution 5 (ou C0·V0 = Cb·Vb). |
| C2 | 0,25 | conclusion | Pipette de 10,0 mL et fiole de 50,0 mL. |

Erreurs typiques : [C2] Pipette de 2,0 mL et fiole de 100,0 mL (facteur 50). ; [C1] Facteur inversé (0,2).

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).

**Corrigé** : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Réactifs AH et HO−. |
| C2 | 0,25 | equation | Produits A− et H2O, équation équilibrée. |

Erreurs typiques : [C2] Produit H3O+. ; [C1] Écrit A− + HO−.

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Définir l'équivalence d'un titrage.

**Corrigé** : Les réactifs ont été introduits dans les proportions stœchiométriques.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Réactifs dans les proportions stœchiométriques (changement de réactif limitant). |

Erreurs typiques : [C1] « Quand le pH vaut 7 ». ; [C1] « Quand les volumes sont égaux ».

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Déterminer le volume à l'équivalence en précisant la méthode.

**Corrigé** : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Méthode nommée (tangentes ou dérivée). |
| C2 | 0,25 | lecture | VE ≈ 8,8 mL. |

Erreurs typiques : [C2] Lit le volume à pH = 7. ; [C1] Aucune méthode indiquée.

Tolérances : 8,5 à 9,1 mL.

- [ ] grille validée

### Q7 (1,25 pt)
**Énoncé** : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)

**Corrigé** : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence n(AH) = Cb·VE. |
| C2 | 0,25 | raisonnement | Facteur 25 (on n'a titré que 20 mL sur 500 mL). |
| C3 | 0,25 | calcul | m ≈ 0,40 g. |
| C4 | 0,25 | calcul | Intervalle 425–575 mg. |
| C5 | 0,25 | conclusion | Non commercialisable. |

Erreurs typiques : [C2] Oublie le facteur 25 (masse ≈ 16 mg). ; [C4] Calcule ±15 mg au lieu de ±15 %. ; [C5] Conclut commercialisable malgré m < 425 mg.

Tolérances : Cohérent avec la valeur de VE. ; Démarche partielle valorisée.

Méthodes alternatives : Comparer l'écart relatif (500 − 400)/500 = 20 % > 15 %.

- [ ] grille validée

## Au bonheur des hippocampes (5 pts) — `au-bonheur-des-hippocampes`
*Labolycée — Bac 2024 Asie J1, exercice 3* — physique, Thermodynamique ; transferts thermiques

**Contexte** : Aquarium fermé par un couvercle, parois et couvercle en plexiglas : H = 0,40 m ; L = 0,60 m ; P = 0,40 m ; épaisseur e = 8,0×10^−3 m ; λPMMA = 0,17 W·m^−1·°C^−1. Eau souhaitée à 26 °C (hippocampes : entre 24 et 28 °C) ; air ambiant constant à 20 °C. Φ = Δθ/Rth ; Rth = e/(ST·λ) ; conduction par les 4 parois latérales et le couvercle seulement (pas le fond). Puissance solaire absorbée PS ≈ 30 W, chauffage électrique coupé. Équation : m·c·dθ/dt + θ/Rth = θair/Rth + PS ; solution θ(t) = θ0·e^(−t/τ) + (θair + Rth·PS)·(1 − e^(−t/τ)), τ = m·c·Rth. Données : m = 100 kg ; c = 3 930 J·kg^−1·°C^−1 ; θ0 = 26 °C ; Rth = 0,046 °C/W.

### Q1 (0,5 pt)
**Énoncé** : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.

**Corrigé** : Conduction, convection, rayonnement.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Conduction, convection et rayonnement. |

Erreurs typiques : [C1] Cite « évaporation » et « isolation ». ; [C1] N'en cite que deux.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.

**Corrigé** : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | conclusion | 20 °C. |
| C2 | 0,25 | raisonnement | Transfert du chaud vers le froid jusqu'à l'équilibre thermique. |

Erreurs typiques : [C1] Répond 0 °C. ; [C2] Pas d'explication.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.

**Corrigé** : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Surface : 4 parois latérales + couvercle, sans le fond. |
| C2 | 0,25 | calcul | ST = 1,04 m². |
| C3 | 0,25 | calcul | Rth ≈ 4,5×10^−2 °C/W. |

Erreurs typiques : [C1] Compte aussi le fond (ST = 1,28 m²). ; [C3] e laissée en mm. ; [C1] Ne compte que le couvercle.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.

**Corrigé** : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Puissance de chauffage = flux perdu (régime permanent). |
| C2 | 0,25 | calcul | Pth = 6/0,046 ≈ 130 W. |

Erreurs typiques : [C2] Utilise Δθ = 26 °C. ; [C2] Calcule Δθ × Rth.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.

**Corrigé** : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison 30 W < 130 W. |
| C2 | 0,25 | conclusion | La température baisse. |

Erreurs typiques : [C2] Dit que la température augmente grâce au Soleil. ; [C1] Aucune comparaison.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.

**Corrigé** : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | PS reçue du Soleil (rayonnement). |
| C2 | 0,25 | connaissance | Puissance perdue vers l'air ambiant à travers les parois. |

Erreurs typiques : [C2] Inclut le chauffage électrique (pourtant coupé). ; [C1] Inverse reçu et perdu.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Estimer la valeur du temps caractéristique τ.

**Corrigé** : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | τ ≈ 1,8×10^4. |
| C2 | 0,25 | unite | Unité s. |

Erreurs typiques : [C1] Divise par Rth au lieu de multiplier. ; [C2] Unité en J ou absente.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Déterminer la température finale θf vers laquelle tend l'eau.

**Corrigé** : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Limite de l'exponentielle nulle. |
| C2 | 0,25 | calcul | θf ≈ 21 °C. |

Erreurs typiques : [C2] Répond θf = θ0 = 26 °C. ; [C2] Calcule 20 + 30/0,046.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.

**Corrigé** : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | θf < 24 °C : sortie de l'intervalle à terme. |
| C2 | 0,25 | calcul | Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ. |
| C3 | 0,25 | conclusion | Soleil seul insuffisant sur une journée. |

Erreurs typiques : [C1] Conclut que c'est faisable car 21 °C est « proche » de 24 °C. ; [C2] Aucune estimation temporelle.

Tolérances : Argument qualitatif avec τ ≈ 5 h accepté pour C2.

- [ ] grille validée

## Bilan thermique d'un avion en altitude de croisière (6 pts) — `bilan-thermique-d-un-avion-en-altitude-de-croisiere`
*Labolycée — Bac 2026 Métropole J1 (sujet SI, partie sciences physiques), exercice B* — physique, Thermodynamique ; transferts thermiques

**Contexte** : Fuselage modélisé par un cylindre creux : L = 60 m ; r = 2,8 m ; V(air) = 1,4×10^3 m³ ; e = 0,30 m ; λ = 0,030 W·m^−1·K^−1 ; Tint = 20 °C ; Text = −53 °C ; capacité thermique de l'habitacle C = 1,9×10^6 J/K ; cair = 1,0×10^3 J·kg^−1·K^−1 ; ρair = 1,3 kg/m³ ; Rth = e/(2π·λ·r·L) ; ΔT = Rth·Φ. Transferts aux extrémités négligés, régime permanent. Les passagers fournissent Ppass = 14 kW à l'air de l'habitacle ; PCVC = puissance apportée par le dispositif de chauffage, ventilation et climatisation.

### Q1 (0,5 pt)
**Énoncé** : Indiquer le sens du transfert thermique par conduction à travers le fuselage. Justifier.

**Corrigé** : Du chaud vers le froid : de l'intérieur (20 °C) vers l'extérieur (−53 °C).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Transfert spontané du chaud vers le froid. |
| C2 | 0,25 | conclusion | De l'intérieur vers l'extérieur. |

Erreurs typiques : [C2] De l'extérieur vers l'intérieur (le froid entre). ; [C1] Pas de justification.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Montrer que Φcond = (Tint − Text)·2π·λ·r·L/e.

**Corrigé** : Tint − Text = Rth·Φcond ⇒ Φcond = (Tint − Text)/Rth avec Rth = e/(2πλrL), d'où l'expression.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Relation ΔT = Rth·Φ. |
| C2 | 0,25 | expression | Φ = ΔT/Rth. |
| C3 | 0,25 | expression | Substitution de Rth. |

Erreurs typiques : [C2] Φ = ΔT·Rth. ; [C3] Inverse e et 2πλrL.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Vérifier que Φcond ≈ 7,7 kW.

**Corrigé** : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ΔT = 73 K (signe correct). |
| C2 | 0,25 | calcul | Φ ≈ 7,7 kW. |

Erreurs typiques : [C1] Prend ΔT = 20 − 53 = −33. ; [C2] Oublie le 2π.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.

**Corrigé** : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Cair = ρair·V·cair. |
| C2 | 0,25 | calcul | ≈ 1,8×10^6 J/K. |
| C3 | 0,25 | conclusion | Comparaison avec C (légèrement inférieure, explication). |

Erreurs typiques : [C1] Cair = cair·V/ρair. ; [C3] Pas de comparaison.

- [ ] grille validée

### Q5 (1 pt)
**Énoncé** : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.

**Corrigé** : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Premier principe ΔU = W + Q avec W = 0. |
| C2 | 0,25 | raisonnement | Température constante ⇒ ΔU = 0. |
| C3 | 0,25 | raisonnement | Bilan des puissances avec les bons signes (Φcond cédé). |
| C4 | 0,25 | expression | PCVC = Φcond − Ppass. |

Erreurs typiques : [C3] Compte Φcond comme reçu. ; [C2] Écrit ΔU = Q ≠ 0.

- [ ] grille validée

### Q6 (1 pt)
**Énoncé** : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.

**Corrigé** : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | PCVC ≈ −6,3 kW. |
| C2 | 0,25 | raisonnement | Interprétation du signe négatif. |
| C3 | 0,25 | conclusion | Climatisation. |
| C4 | 0,25 | unite | Unité kW (ou W). |

Erreurs typiques : [C3] Conclut chauffage. ; [C1] Calcule Ppass − Φcond = +6,3 kW puis conclut chauffage.

- [ ] grille validée

### Q7 (1,5 pt)
**Énoncé** : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)

**Corrigé** : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Puissance nette reçue : 6,3 kW. |
| C2 | 0,25 | calcul | Énergie en 1 h ≈ 2,3×10^7 J (3 600 s). |
| C3 | 0,25 | expression | E = Cair·(Tdéf − Tint). |
| C4 | 0,25 | calcul | Tdéf ≈ 32 à 33 °C. |
| C5 | 0,25 | unite | Unités cohérentes (J, K/°C). |
| C6 | 0,25 | conclusion | Commentaire (inconfort des passagers). |

Erreurs typiques : [C2] Prend Δt = 1 (heure non convertie). ; [C1] Utilise 14 kW sans retirer les pertes. ; [C6] Pas de commentaire.

Tolérances : Utiliser C = 1,9×10^6 J/K (≈ 32 °C) est accepté. ; Démarche partielle valorisée.

- [ ] grille validée

## Cargo dirigeable (5 pts) — `cargo-dirigeable`
*Labolycée — Bac 2025 Amérique du Sud J2, exercice 3* — physique, Fluides ; gaz parfait ; lois de Newton

**Contexte** : Dirigeable : V = 180 000 m³ ; masse avant remplissage md = 65 t. Données : MHe = 4,0 g/mol ; R = 8,314 J·K^−1·mol^−1 ; T(K) = θ(°C) + 273 ; 1,0 bar = 1,0×10^5 Pa ; g = 9,8 m/s². Rempli d'hélium (gaz parfait) à P = 1,1 bar et θ = 25 °C. Propositions pour la poussée d'Archimède : Pa = ρair·V·g ; Pa = mair·V·g ; Pa = −ρair·V·g (vecteurs). Lecture sur la figure 1 : ρair(3 000 m) ≈ 0,87 kg/m³ ; ρair diminue avec l'altitude. Partie 2 : réservoir d'eau, diamètre en A dA = 3,0 m, sortie en B dB = 15 cm, ρeau = 1 000 kg/m³, H = zA − zB = 30 m ; Bernoulli : P + ½ρv² + ρgz = constante ; Dv = v·S ; pressions en A et B égales à la pression atmosphérique. Charge : morceau de bois de 8 t.

### Q1 (0,75 pt)
**Énoncé** : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.

**Corrigé** : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | m = P·V·M/(R·T). |
| C2 | 0,25 | unite | Conversions : bar → Pa, °C → K. |
| C3 | 0,25 | calcul | ≈ 3,2×10^7 g = 32 t. |

Erreurs typiques : [C2] Utilise T = 25 sans conversion en K. ; [C2] Garde P en bar. ; [C3] Résultat en g interprété comme des kg.

- [ ] grille validée

### Q2 (0,25 pt)
**Énoncé** : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.

**Corrigé** : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g). |

Erreurs typiques : [C1] Choisit ρair·V·g. ; [C1] Choisit sans justification.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Calculer la poussée d'Archimède à 3 000 m d'altitude.

**Corrigé** : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | ρair ≈ 0,87 kg/m³ lu sur la figure. |
| C2 | 0,25 | calcul | Pa ≈ 1,5×10^6 N. |

Erreurs typiques : [C1] Utilise ρair au niveau du sol (1,2 kg/m³). ; [C2] Utilise la masse volumique de l'hélium.

Tolérances : ρair entre 0,85 et 0,9.

- [ ] grille validée

### Q4 (0,25 pt)
**Énoncé** : Préciser comment l'intensité de cette force évolue avec l'altitude.

**Corrigé** : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Diminue, car ρair diminue. |

Erreurs typiques : [C1] Dit qu'elle augmente car le dirigeable « monte ».

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.

**Corrigé** : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | 1re loi de Newton citée (ou 2e avec a = 0). |
| C2 | 0,25 | expression | P + Pa = 0 (vecteurs). |

Erreurs typiques : [C1] Cite la 3e loi de Newton (actions réciproques). ; [C2] Écrit Pa > P pour « voler ».

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.

**Corrigé** : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge). |
| C2 | 0,25 | expression | mcharge = Pa/g − mHe − md. |
| C3 | 0,25 | calcul | ≈ 60 t. |

Erreurs typiques : [C1] Oublie la masse de l'hélium (≈ 92 t). ; [C2] Oublie de diviser Pa par g.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.

**Corrigé** : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | vA/vB = SB/SA = (dB/dA)². |
| C2 | 0,25 | calcul | Rapport ≈ 2,5×10^−3, d'où la conclusion. |

Erreurs typiques : [C1] Rapport des diamètres non élevé au carré (0,05). ; [C2] Conclut sans calculer le rapport.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).

**Corrigé** : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0. |
| C2 | 0,25 | expression | vB = √(2gH) avec zA − zB = H. |

Erreurs typiques : [C1] Oublie de justifier la suppression du terme vA. ; [C2] Erreur de signe sur zA − zB.

- [ ] grille validée

### Q9 (1 pt)
**Énoncé** : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)

**Corrigé** : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Volume d'eau à vider = 8 m³. |
| C2 | 0,25 | calcul | Débit Dv ≈ 0,43 m³/s (section π·dB²/4). |
| C3 | 0,25 | calcul | Δt ≈ 19 s. |
| C4 | 0,25 | conclusion | Commentaire critique (modèle idéal, durée sous-estimée). |

Erreurs typiques : [C2] Utilise le diamètre au lieu du rayon dans π·r². ; [C1] Confond la masse et le volume (8 000 m³). ; [C4] Pas de commentaire.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Coloration de la laine (5 pts) — `coloration-de-la-laine`
*Labolycée — Bac 2026 Métropole J1, exercice 3* — chimie, Mécanisme réactionnel ; rendement ; titrage ; incertitudes

**Contexte** : Synthèse d'un colorant à partir d'acide sulfanilique (M = 173,2 g/mol) et de β-naphtol (M = 144,2 g/mol), avec l'acide nitreux HNO2 en excès ; colorant M = 328,3 g/mol ; stœchiométrie 1 : 1 : 1 entre acide sulfanilique, β-naphtol et colorant. Étape 1 du mécanisme : l'ion nitrite NO2− (oxygène porteur d'une charge négative et de doublets non liants) réagit avec H+. Masses introduites : 0,87 g d'acide sulfanilique et 0,72 g de β-naphtol ; masse obtenue 1,53 g. Spectre d'absorption du colorant : maximum vers 480 nm (bleu) ; sur le cercle chromatique, la couleur complémentaire du bleu est l'orange. Vinaigre à 8° : C0 attendue = 1,360 mol/L ; VA = 10,0 mL de vinaigre dilué 10 fois titrés par la soude CB = 0,10 mol/L (bleu de thymol) ; CH3COOH + HO− → CH3COO− + H2O. Douze titrages : VE1 = 13,50 mL ; les concentrations C vont de 1,350 à 1,375 mol/L. Propositions : moyenne 1,9155 / 1,3750 / 1,3621 ; écart-type 0,009 / 0,237 / 1,370. u(Cmoy) = σ/√n ; compatibilité : |x − xref|/u(x).

### Q1 (0,25 pt)
**Énoncé** : Définir un intermédiaire réactionnel.

**Corrigé** : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Formé puis consommé au cours du mécanisme. |

Erreurs typiques : [C1] Confond avec un catalyseur (consommé puis régénéré).

- [ ] grille validée

### Q2 (0,25 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Souligner les deux intermédiaires réactionnels sur l'annexe.

**Corrigé** : Sur l'annexe.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Intermédiaires soulignés. |

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.

**Corrigé** : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Site donneur : doublet non liant de O− (riche en électrons). |
| C2 | 0,25 | raisonnement | Site accepteur : H+ (lacune). |

Erreurs typiques : [C1] Désigne l'azote comme site donneur sans justification. ; [C2] Inverse donneur et accepteur.

- [ ] grille validée

### Q4 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Dessiner les flèches courbes de chaque étape.

**Corrigé** : Sur l'annexe.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Flèches correctes. |

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Déterminer, en justifiant, la masse maximale de colorant.

**Corrigé** : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Quantités initiales ≈ 5,0×10^−3 mol chacune. |
| C2 | 0,25 | raisonnement | Réactif limitant ou proportions stœchiométriques. |
| C3 | 0,25 | calcul | mmax ≈ 1,6 g. |

Erreurs typiques : [C3] Additionne les masses des réactifs (1,59 g) sans raisonnement molaire. ; [C2] Prend HNO2 comme réactif limitant.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Déterminer le rendement de la synthèse.

**Corrigé** : ρ = 1,53/1,64 ≈ 0,93 = 93 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | ρ = mexp/mmax. |
| C2 | 0,25 | calcul | ≈ 93 %. |

Erreurs typiques : [C1] Rapport inversé (107 %).

Tolérances : Cohérent avec Q5 (95 % avec 1,6 g arrondi).

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Déterminer la couleur du colorant à l'aide de son spectre.

**Corrigé** : Maximum d'absorption vers 480 nm (bleu) ; la couleur perçue est la complémentaire : orange.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Maximum d'absorption vers 480 nm (bleu). |
| C2 | 0,25 | conclusion | Couleur complémentaire : orange. |

Erreurs typiques : [C2] Répond bleu (couleur absorbée).

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Démontrer comment obtenir C pour le titrage n°1 à partir de VE1 = 13,50 mL.

**Corrigé** : Équivalence : Cdiluée·VA = CB·VE ; dilution 10 fois : C = 10·CB·VE/VA = 10×0,10×13,50/10,0 = 1,35 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence (stœchiométrie 1:1). |
| C2 | 0,25 | calcul | Facteur 10 et C ≈ 1,35 mol/L. |

Erreurs typiques : [C2] Oublie la dilution (0,135 mol/L). ; [C1] Inverse VA et VE.

- [ ] grille validée

### Q9 (0,25 pt)
**Énoncé** : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.

**Corrigé** : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | 1,3621 et 0,009. |

Erreurs typiques : [C1] Choisit 1,3750 (valeur maximale).

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.

**Corrigé** : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | u = σ/√12 ≈ 0,003. |
| C2 | 0,25 | unite | C = 1,362 mol/L (décimales cohérentes avec u). |

Erreurs typiques : [C1] Divise par 12. ; [C2] Écrit 1,3621 ± 0,003.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).

**Corrigé** : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | z ≈ 0,7. |
| C2 | 0,25 | conclusion | z < 2 : accord. |

Erreurs typiques : [C2] Conclut au désaccord car les valeurs diffèrent.

- [ ] grille validée

## Combustible MOX pour limiter les déchets nucléaires (5 pts) — `combustible-mox-pour-limiter-les-dechets-radioactifs`
*Labolycée — Bac 2025 Amérique du Nord J2, exercice 2* — physique, Nucléaire

**Contexte** : Âge de la Terre : 4,5 milliards d'années ; M(Pu239) = 239 g/mol ; NA = 6,02×10^23 mol^−1. Demi-vies : U(238,92) 4,5×10^9 ans ; U(235,92) 7,04×10^8 ans ; Pu(239,94) 24 110 ans ; Np(235,93) 396 jours ; Ba(140,56) 12,8 jours ; Pu(235,94) 25 min ; Kr(93,36) 1,3 s. Fission : U(235,92) + n → Kr(93,36) + Ba(140,56) + 3n. U238 capture un neutron pour donner U239, qui subit deux désintégrations β− successives jusqu'à Pu239 (passage par le neptunium Np, Z = 93). Pu(239,94) → U(235,92) + He(4,2). N(t) = N0·e^(−λt). A = λ·N (Bq). Classification des déchets : vie longue si demi-vie > 31 ans ; haute activité HA si > 10^6 Bq/g ; pour HA et vie longue : pas encore de filière opérationnelle (stockage profond à l'étude).

### Q1 (0,5 pt)
**Énoncé** : Donner la composition du noyau d'uranium 235.

**Corrigé** : 92 protons et 235 − 92 = 143 neutrons.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | 92 protons. |
| C2 | 0,25 | calcul | 143 neutrons. |

Erreurs typiques : [C2] Annonce 235 neutrons. ; [C1] Inverse protons et neutrons.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.

**Corrigé** : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition des isotopes. |
| C2 | 0,25 | conclusion | Uranium 238 seulement. |

Erreurs typiques : [C2] Cite aussi Np(235,93) ou Pu(235,94) (même nombre de masse). ; [C1] Pas de justification.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.

**Corrigé** : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Demi-vie de U238 comparable à l'âge de la Terre. |
| C2 | 0,25 | raisonnement | Demi-vie de Pu239 très petite devant l'âge de la Terre. |

Erreurs typiques : [C2] Dit que le plutonium n'est pas radioactif. ; [C1] Ne compare pas les demi-vies à l'âge de la Terre.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.

**Corrigé** : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | 3 neutrons produits pour 1 consommé. |
| C2 | 0,25 | raisonnement | Ces neutrons provoquent d'autres fissions. |

Erreurs typiques : [C2] Dit que les noyaux de krypton et de baryum se fissionnent à leur tour. ; [C1] Ne mentionne pas les neutrons produits.

- [ ] grille validée

### Q5 (1 pt)
**Énoncé** : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.

**Corrigé** : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Capture : U238 + n → U239. |
| C2 | 0,25 | equation | U239 → Np239 + e(0,−1). |
| C3 | 0,25 | equation | Np239 → Pu239 + e(0,−1). |
| C4 | 0,25 | connaissance | Particule émise : électron. |

Erreurs typiques : [C2] Écrit un positon e(0,+1). ; [C3] Nombre de masse qui change lors de la désintégration β−. ; [C4] Répond « neutron ».

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).

**Corrigé** : Émission d'un noyau d'hélium : radioactivité α.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Radioactivité α. |

Erreurs typiques : [C1] Répond β+.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.

**Corrigé** : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | N(t1/2) = N0/2 injecté dans la loi. |
| C2 | 0,25 | expression | λ = ln2/t1/2. |
| C3 | 0,25 | unite | Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1. |

Erreurs typiques : [C3] Garde t1/2 en années (λ ≈ 2,9×10^−5). ; [C2] λ = t1/2/ln2.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)

**Corrigé** : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Vie longue (24 110 ans > 31 ans). |
| C2 | 0,25 | expression | A = λ·NA·m/M pour 1 g. |
| C3 | 0,25 | calcul | ≈ 2,3×10^9 Bq/g : haute activité. |
| C4 | 0,25 | conclusion | Pas de filière opérationnelle : intérêt du recyclage en MOX. |

Erreurs typiques : [C2] Oublie la constante d'Avogadro (N = m/M). ; [C3] Classe le plutonium en faible activité. ; [C4] Conclusion sans lien avec la gestion des déchets.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Contrôle d'un médicament (ibuprofène) (5 pts) — `controle-d-un-medicament`
*Labolycée — Bac 2024 Asie J2, exercice 2 (corrigé partiel complété)* — chimie, Spectroscopie IR ; titrage colorimétrique

**Contexte** : Boîte d'ibuprofène étiquetée 200 mg. L'ibuprofène possède un groupe carboxyle (acide carboxylique), noté R–COOH. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; C=O acide carboxylique 1 680–1 710 cm^−1 (forte). Le spectre de l'échantillon montre une bande large autour de 3 000 cm^−1 et une bande forte et fine vers 1 700 cm^−1. Protocole : l'ibuprofène d'un comprimé est mis dans une fiole de 100 mL ; on en prélève 20 mL, on ajoute 50 mL d'eau et 5 gouttes de rouge de crésol ; titrage par la soude Cb = 2,5×10^−2 mol/L. M(ibuprofène) = 206,28 g/mol ; pKA = 4,91 ; pH à l'équivalence ≈ 8,1 ; zone de virage du rouge de crésol : 7,2–8,8 ; virage à Vb,eq = 15,5 mL. L'ibuprofène est commercialisé en 100, 200 ou 400 mg.

### Q1 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Écrire la formule semi-développée de l'ibuprofène.

**Corrigé** : Formule semi-développée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Formule correcte. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.

**Corrigé** : Groupe carboxyle (–COOH), famille des acides carboxyliques.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Groupe carboxyle. |
| C2 | 0,25 | connaissance | Famille des acides carboxyliques. |

Erreurs typiques : [C1] Nomme le groupe « hydroxyle ». ; [C2] Famille des alcools ou des cétones.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.

**Corrigé** : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Bande O–H acide (2 500–3 200 cm^−1, large). |
| C2 | 0,25 | lecture | Bande C=O vers 1 700 cm^−1. |

Erreurs typiques : [C1] Attribue la bande large à un O–H d'alcool lié. ; [C2] Ne cite qu'une seule bande.

- [ ] grille validée

### Q4 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter le montage légendé du titrage.

**Corrigé** : Burette (soude), erlenmeyer, agitateur magnétique, potence.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Montage légendé. |

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Écrire la réaction support du titrage (ibuprofène noté R–COOH).

**Corrigé** : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Réactifs R–COOH et HO−. |
| C2 | 0,25 | equation | Produits R–COO− et H2O. |

Erreurs typiques : [C2] Produit R–COOH2+. ; [C1] Fait réagir H3O+.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Expliquer le rôle du rouge de crésol lors du titrage.

**Corrigé** : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Couleur différente selon le pH. |
| C2 | 0,25 | connaissance | Le virage repère l'équivalence. |

Erreurs typiques : [C2] Dit qu'il accélère la réaction. ; [C2] Dit qu'il « neutralise » l'acide.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).

**Corrigé** : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | pHéq dans la zone de virage. |
| C2 | 0,25 | conclusion | Indicateur adapté (avec éventuelle nuance). |

Erreurs typiques : [C1] Compare la zone de virage au pKA (4,91). ; [C2] Conclut inadapté car 8,1 ≠ 7.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).

**Corrigé** : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence n(RCOOH) = Cb·Vb,eq. |
| C2 | 0,25 | calcul | ≈ 3,9×10^−4 mol dans 20 mL. |
| C3 | 0,25 | raisonnement | Facteur 5 (20 mL prélevés sur 100 mL). |
| C4 | 0,25 | calcul | m ≈ 400 mg. |

Erreurs typiques : [C3] Oublie le facteur 5 (m ≈ 80 mg). ; [C3] Utilise un facteur 70/20 en comptant les 50 mL d'eau ajoutés. ; [C2] Garde Vb,eq en mL.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.

**Corrigé** : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | ≈ 400 mg correspond à une forme commercialisée. |
| C2 | 0,25 | conclusion | Différent des 200 mg annoncés : erreur d'étiquetage. |

Erreurs typiques : [C2] Conclut à un défaut de fabrication. ; [C1] Ne fait pas le lien avec les formes commercialisées.

Tolérances : Cohérent avec la valeur trouvée en Q8.

- [ ] grille validée

## Datation d'une roche du site de Meymac (6 pts) — `datation-d-une-roche`
*Labolycée — Bac 2025 Métropole J1, exercice 2* — physique, Nucléaire

**Contexte** : Datation au strontium 87 issu de la désintégration du rubidium 87. Données : t1/2(Rb87) = 49,2×10^9 a ; λ = 1,41×10^−11 a^−1 ; datation d'un échantillon de 1 g possible tant qu'il reste au moins Nmin = 2,0×10^9 noyaux de Rb87. Extrait du diagramme (N,Z) : la flèche part de Rb(87,37) vers Sr(87,38). Échantillon de 1 g contenant à sa formation NRb(0) = 5,8×10^20 noyaux ; le rapport 5,8×10^20 / 2,0×10^9 est compris entre 2^38 et 2^39. Le site a plusieurs centaines de millions d'années. Équation différentielle : dNRb/dt = −λ·NRb. Équation 1 : NSr(t) = NSr(0) + NSr formé(t). Équation 3 : y = b + (e^(λt) − 1)·x. Modélisation des mesures (figure 1) : y = 0,7105 + 0,0042·x.

### Q1 (0,25 pt)
**Énoncé** : Rappeler la définition de noyaux isotopes.

**Corrigé** : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Même nombre de protons, nombre de neutrons différent. |

Erreurs typiques : [C1] Même nombre de masse A et Z différent (confusion avec isobares). ; [C1] Même nombre de neutrons.

Tolérances : « même élément chimique, nombre de nucléons différent » accepté.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).

**Corrigé** : Rb(87,37) → Sr(87,38) + e(0,−1).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Noyau fils Sr-87 correctement identifié sur le diagramme. |
| C2 | 0,25 | equation | Équation équilibrée avec e(0,−1) (conservation de A et Z). |

Erreurs typiques : [C1] Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens). ; [C2] Écrit e(0,+1).

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Préciser à quel type de désintégration correspond cette transformation nucléaire.

**Corrigé** : Particule émise : électron → radioactivité β−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Radioactivité β−. |

Erreurs typiques : [C1] Répond β+. ; [C1] Répond « fission ».

Tolérances : Cohérent avec l'équation écrite en Q2 (pas de double sanction).

- [ ] grille validée

### Q4 (0,25 pt)
**Énoncé** : Rappeler la définition du temps de demi-vie t1/2.

**Corrigé** : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Moitié des noyaux initialement présents désintégrés. |

Erreurs typiques : [C1] « Moitié de la durée de vie du noyau ».

Tolérances : N(t1/2) = N0/2 accepté.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).

**Corrigé** : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Relation N(n·t1/2) = N0/2^n. |
| C2 | 0,25 | raisonnement | Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin. |
| C3 | 0,25 | conclusion | n max = 38 (et non 39), justifié par l'encadrement. |

Erreurs typiques : [C3] Conclut n = 39. ; [C1] Écrit N = N0/(2n) au lieu de N0/2^n. ; [C2] Donne 38 sans justification.

Méthodes alternatives : Calcul par logarithme : n = ln(N0/Nmin)/ln2 ≈ 38,1 → 38.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.

**Corrigé** : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Durée maximale 38×t1/2 ≈ 1,9×10^12 a. |
| C2 | 0,25 | conclusion | Comparaison avec l'âge du site (centaines de millions d'années) → adapté. |

Erreurs typiques : [C1] Calcule 38/t1/2 ou oublie la puissance de 10. ; [C2] Conclut sans comparer à l'âge du site.

Tolérances : Cohérence avec la valeur de n trouvée en Q5.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.

**Corrigé** : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Dérivée correcte : −λ·NRb(0)·e^(−λt). |
| C2 | 0,25 | raisonnement | Conclusion : on retrouve −λ·NRb(t), donc solution. |

Erreurs typiques : [C1] Dérivée sans le facteur −λ. ; [C2] Dérive correctement mais ne conclut pas.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.

**Corrigé** : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Écriture Nmin = NRb(0)·e^(−λ·tf). |
| C2 | 0,25 | expression | Passage au ln correct. |
| C3 | 0,25 | expression | Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct). |

Erreurs typiques : [C3] tf = (1/λ)·ln(Nmin/NRb(0)) (signe faux, durée négative). ; [C2] ln(a·e^b) développé incorrectement.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.

**Corrigé** : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | tf ≈ 1,9×10^12 a. |
| C2 | 0,25 | conclusion | Comparaison : même ordre de grandeur / même valeur que Q6. |

Erreurs typiques : [C1] Utilise log décimal, trouve ≈ 8×10^11 a. ; [C2] Pas de comparaison avec Q6.

Tolérances : Report d'une expression fausse de Q8 traité sans double sanction.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).

**Corrigé** : NSr formé(t) = NRb(0) − NRb(t).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Idée : chaque Rb désintégré donne un Sr. |
| C2 | 0,25 | expression | NSr formé(t) = NRb(0) − NRb(t). |

Erreurs typiques : [C2] NSr formé = NRb(t) − NRb(0) (signe inversé). ; [C2] NSr formé = NRb(0) + NRb(t).

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).

**Corrigé** : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Exprimer NRb(0) = NRb(t)·e^(λt). |
| C2 | 0,25 | raisonnement | Substitution et factorisation aboutissant à l'égalité. |

Erreurs typiques : [C1] Écrit NRb(0) = NRb(t)·e^(−λt). ; [C2] Recopie le résultat sans démonstration.

- [ ] grille validée

### Q12 (0,75 pt)
**Énoncé** : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).

**Corrigé** : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Identification du coefficient directeur 0,0042 = e^(λt) − 1. |
| C2 | 0,25 | expression | t = ln(1,0042)/λ. |
| C3 | 0,25 | calcul | t ≈ 3,0×10^8 a avec unité. |

Erreurs typiques : [C1] Identifie 0,7105 à e^(λt) − 1. ; [C2] t = ln(0,0042)/λ (oubli du +1). ; [C3] Résultat sans unité ou en secondes sans conversion.

Tolérances : Valeur entre 2,9 et 3,0×10^8 a acceptée.

- [ ] grille validée

## Datation d'une roche lunaire (Apollo 17) (4 pts) — `datation`
*Labolycée — Bac 2026 Asie J2, exercice 2* — physique, Nucléaire

**Contexte** : Datation par la méthode rubidium-strontium d'une roche lunaire rapportée par Apollo 17. Noyaux : Rb-86 (Z=37, A=86), Rb-87 (Z=37, A=87), Sr-86 (Z=38, A=86), Sr-87 (Z=38, A=87). Demi-vie du rubidium 87 : t1/2 = 4,88×10^10 ans. Le rubidium 87 se désintègre en strontium 87 stable. Loi de décroissance (relation 1) : N(t) = N0·exp(−λt). Modélisation des mesures (figure 1) : y = 0,0650·x + 0,6990 avec y = N(Sr87)/N(Sr86) et x = N(Rb87)/N(Sr86). Relation théorique : y = (exp(λ·tR) − 1)·x + [N(Sr87)/N(Sr86)]0.

### Q1 (0,5 pt)
**Énoncé** : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).

**Corrigé** : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition des isotopes : même Z, nombre de neutrons (ou A) différent. |
| C2 | 0,25 | raisonnement | Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z. |

Erreurs typiques : [C1] Définit les isotopes comme ayant le même nombre de masse A. ; [C2] Choisit (Rb-86 ; Sr-86) parce qu'ils ont le même nombre 86. ; [C2] Donne la bonne paire sans aucune justification.

Tolérances : « même élément chimique » accepté à la place de « même Z ».

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.

**Corrigé** : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Utilisation des lois de conservation (charge et nombre de masse). |
| C2 | 0,25 | equation | Équation correcte avec la particule e(0,−1). |

Erreurs typiques : [C2] Écrit un positon e(0,+1) au lieu d'un électron (erreur de signe sur Z). ; [C2] Fait apparaître une particule alpha He(4,2). ; [C1] Écrit l'équation sans mentionner ni vérifier les lois de conservation.

Tolérances : Lois de Soddy implicites acceptées si l'équation est équilibrée et écrite proprement.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.

**Corrigé** : La particule émise est un électron ; il s'agit d'une radioactivité β−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Particule émise : électron. |
| C2 | 0,25 | connaissance | Radioactivité β−. |

Erreurs typiques : [C2] Annonce une radioactivité β+. ; [C1] Nomme la particule « neutron » ou « proton ». ; [C2] Écrit « radioactivité bêta » sans préciser le signe.

Tolérances : Cohérence avec une équation fausse en Q2 : pas de double sanction si le raisonnement est cohérent.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.

**Corrigé** : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2). |

Erreurs typiques : [C1] Parle de « la moitié de la durée de vie » de l'élément. ; [C1] Dit « le temps pour que tous les noyaux se désintègrent ».

Tolérances : La relation N(t1/2) = N0/2 seule est acceptée.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.

**Corrigé** : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Point de départ : N(t1/2) = N0/2 injecté dans la relation 1. |
| C2 | 0,25 | expression | exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien. |
| C3 | 0,25 | expression | Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ. |

Erreurs typiques : [C3] Oublie le signe moins et écrit ln(1/2) = ln 2. ; [C2] Passe au log décimal (log) au lieu du ln. ; [C1] Part directement du résultat à démontrer (raisonnement circulaire).

Méthodes alternatives : Partir de exp(λ·t1/2) = 2 directement.

- [ ] grille validée

### Q6 (1,25 pt)
**Énoncé** : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)

**Corrigé** : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1. |
| C2 | 0,25 | expression | Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2. |
| C3 | 0,25 | calcul | Valeur tR ≈ 4,4×10^9 ans. |
| C4 | 0,25 | unite | Unité (années) et nombre de chiffres significatifs cohérent. |
| C5 | 0,25 | conclusion | Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent). |

Erreurs typiques : [C1] Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1. ; [C2] Écrit tR = ln(0,0650)/λ (oubli du +1), d'où un âge négatif. ; [C3] Utilise λ = t1/2/ln2 (relation inversée), valeur absurde. ; [C5] Ne commente pas le résultat ou affirme que la roche est plus vieille que l'Univers sans s'en étonner.

Tolérances : Valeur entre 4,4 et 4,5×10^9 ans acceptée. ; Démarche partielle valorisée même si elle n'aboutit pas.

Méthodes alternatives : Calcul de λ numériquement d'abord (λ ≈ 1,42×10^−11 an^−1) puis tR.

- [ ] grille validée

## Des batteries à flux redox organiques (5 pts) — `des-batteries-a-flux-redox-organiques`
*Labolycée — Bac 2024 Amérique du Nord J1, exercice 2* — chimie, Piles ; oxydoréduction ; énergie

**Contexte** : Batterie à flux : deux réservoirs d'électrolytes, une cellule électrochimique et une membrane laissant passer les ions H+. Couples BQDS/H2BQDS et AQS/H2AQS. Décharge : BQDS + H2AQS → H2BQDS + AQS. Figure 1 : l'électrolyte 1 est du côté de l'électrode positive, l'électrolyte 2 du côté de l'électrode négative. Cellule : 250 A pendant 6,0 h ; concentrations apportées en BQDS et H2AQS : 1,0 mol/L ; seuls 70 % des électrons contribuent au courant. NA = 6,02×10^23 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. Système de 60 cellules en série : Usystème = 60 V, I = 250 A. Seuil du marché : énergie volumique d'au moins 10 Wh/L (énergie / volume total d'électrolytes).

### Q1 (0,5 pt)
**Énoncé** : Écrire les deux demi-équations électroniques des couples mis en jeu.

**Corrigé** : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | BQDS + 2H+ + 2e− = H2BQDS. |
| C2 | 0,25 | equation | AQS + 2H+ + 2e− = H2AQS. |

Erreurs typiques : [C1] Oublie les H+. ; [C2] Un seul électron.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.

**Corrigé** : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Oxydant = espèce qui capte des électrons. |
| C2 | 0,25 | conclusion | BQDS oxydant, H2AQS réducteur. |

Erreurs typiques : [C2] Inverse oxydant et réducteur. ; [C1] Définit l'oxydant comme une espèce qui cède des électrons.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.

**Corrigé** : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Réduction (consommation d'électrons) à la borne positive. |
| C2 | 0,25 | conclusion | BQDS = électrolyte 1. |

Erreurs typiques : [C2] Répond électrolyte 2. ; [C1] Associe oxydation et borne positive.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.

**Corrigé** : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | H+ produits côté négatif et consommés côté positif. |
| C2 | 0,25 | conclusion | De l'électrolyte 2 vers l'électrolyte 1. |

Erreurs typiques : [C2] Sens inverse. ; [C1] Dit que les H+ suivent les électrons dans le circuit.

Tolérances : Cohérent avec Q3.

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.

**Corrigé** : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Q = I·Δt avec Δt en s. |

Erreurs typiques : [C1] Δt en heures (1 500 C).

- [ ] grille validée

### Q6 (1 pt)
**Énoncé** : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).

**Corrigé** : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | n(e−) = Q/F. |
| C2 | 0,25 | raisonnement | Facteur 2 : n(BQDS) = n(e−)/2. |
| C3 | 0,25 | calcul | Vth ≈ 28 L. |
| C4 | 0,25 | calcul | Vréel = Vth/0,70 ≈ 40 L. |

Erreurs typiques : [C2] Oublie le facteur 2 (56 L). ; [C4] Multiplie par 0,70 (20 L).

- [ ] grille validée

### Q7 (0,25 pt)
**Énoncé** : Déterminer le volume total de chaque électrolyte pour 60 cellules.

**Corrigé** : 60×40 = 2,4×10^3 L par électrolyte.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | 2,4×10^3 L. |

Erreurs typiques : [C1] Oublie la multiplication par 60.

Tolérances : Cohérent avec Q6.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.

**Corrigé** : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Doubler la quantité de matière des électrolytes (volume ou concentration). |

Erreurs typiques : [C1] Propose de doubler le nombre de cellules (la puissance change).

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).

**Corrigé** : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | P = 1,5×10^4 W. |
| C2 | 0,25 | calcul | E = 9,0×10^4 Wh (Δt en h). |

Erreurs typiques : [C2] Δt en secondes avec une unité Wh. ; [C1] Utilise U = 1 V.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.

**Corrigé** : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | EV ≈ 19 Wh/L (volume total des deux électrolytes). |
| C2 | 0,25 | conclusion | > 10 Wh/L : oui. |

Erreurs typiques : [C1] Divise par un seul volume (38 Wh/L). ; [C2] Pas de comparaison au seuil.

Tolérances : Cohérent avec Q7 et Q9.

- [ ] grille validée

## Des écoulements sanguins (5 pts) — `des-ecoulements-sanguins`
*Labolycée — Bac 2025 Nouvelle-Calédonie J1, exercice 2* — physique, Mécanique des fluides

**Contexte** : Bernoulli sur une ligne de courant : PA + ρ·g·zA + ½ρvA² = PB + ρ·g·zB + ½ρvB². 1 mmHg = différence de pression entre deux points d'une colonne de mercure immobile séparés de 1 mm. En statique, vA = vB = 0. ρsang = 1,05×10^3 kg/m³ ; ρHg = 13,6×10^3 kg/m³ ; g = 9,81 N/kg. Valve aortique modélisée par des cylindres de diamètres dA et dB, écoulement horizontal. Rétrécissement serré si : vitesse maximale > 4 m/s en sortie de valve ; différence de pression > 50 mmHg ; section en B < 1 cm². Patient : vA = 1,0 m/s, vB = 4,2 m/s, dA = 20,2 mm. Partie B, loi de Poiseuille : |ΔP| = R·Dv avec R = 64·η·L/(π·d^4) selon l'énoncé (R inversement proportionnelle à d^4). P1 (artère) = 16,0×10^3 Pa ; P2 (veine) = 1,3×10^3 Pa ; résistance d'un capillaire R = 1,0×10^16 SI ; débit dans l'artère 5×10^−6 m³/s ; le texte parle d'un réseau de plusieurs millions de capillaires ; sur la figure 3, le diamètre d'un capillaire est très inférieur à celui d'une artère ou d'une veine.

### Q1 (0,75 pt)
**Énoncé** : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.

**Corrigé** : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Bernoulli avec vA = vB = 0. |
| C2 | 0,25 | expression | ΔP = ρHg·g·Δz. |
| C3 | 0,25 | calcul | ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure. |

Erreurs typiques : [C3] Utilise la masse volumique du sang (≈ 10 Pa). ; [C3] Oublie la conversion mm → m.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).

**Corrigé** : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | PA − PB = ½ρ(vB² − vA²). |
| C2 | 0,25 | calcul | ≈ 8,7×10^3 Pa. |
| C3 | 0,25 | calcul | ≈ 66 mmHg (division par 133). |

Erreurs typiques : [C1] Écrit ½ρ(vB − vA)² (carré de la différence). ; [C3] Multiplie par 133 au lieu de diviser. ; [C1] Signe inversé (PA − PB négatif).

- [ ] grille validée

### Q3 (1,25 pt)
**Énoncé** : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)

**Corrigé** : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Critère de vitesse vérifié (4,2 > 4 m/s). |
| C2 | 0,25 | raisonnement | Critère de pression vérifié (≈ 66 > 50 mmHg). |
| C3 | 0,25 | expression | Conservation du débit : SB = SA·vA/vB. |
| C4 | 0,25 | calcul | SB ≈ 0,76 cm² (section avec le rayon dA/2). |
| C5 | 0,25 | conclusion | Les trois critères sont vérifiés : rétrécissement serré. |

Erreurs typiques : [C4] Utilise le diamètre au lieu du rayon dans π·r² (≈ 3 cm²). ; [C3] Écrit SB = SA·vB/vA. ; [C5] Ne vérifie qu'un ou deux critères avant de conclure.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.

**Corrigé** : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | R inversement proportionnelle à d^4. |
| C2 | 0,25 | lecture | Diamètre du capillaire bien plus petit (figure 3). |

Erreurs typiques : [C1] Dit que R est proportionnelle à d. ; [C2] Invoque la longueur sans parler du diamètre.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Calculer le débit volumique du sang dans un capillaire.

**Corrigé** : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Dv = |ΔP|/R. |
| C2 | 0,25 | calcul | ≈ 1,5×10^−12. |
| C3 | 0,25 | unite | m³/s. |

Erreurs typiques : [C1] Dv = R·ΔP. ; [C2] Utilise P1 seul au lieu de P1 − P2.

- [ ] grille validée

### Q6 (1 pt)
**Énoncé** : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).

**Corrigé** : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Le débit de l'artère est la somme des débits des capillaires. |
| C2 | 0,25 | expression | NC = Dv(artère)/Dv(capillaire). |
| C3 | 0,25 | calcul | NC ≈ 3×10^6. |
| C4 | 0,25 | conclusion | Accord avec « plusieurs millions ». |

Erreurs typiques : [C2] Rapport inversé (NC ≈ 3×10^−7). ; [C4] Pas de comparaison au texte.

Tolérances : Cohérent avec la valeur de Q5.

- [ ] grille validée

## Eau de Quinton (4 pts) — `eau-de-quinton`
*Labolycée — Bac 2025 Métropole J2, exercice 2* — chimie, Dilution ; titrage conductimétrique ; incertitudes

**Contexte** : Conductivités molaires ioniques (S·m²/mol) : Cl− 7,63×10^−3 ; Ag+ 6,19×10^−3 ; NO3− 7,14×10^−3 ; Na+ 5,01×10^−3. M(Cl) = 35,5 g/mol ; eau de mer bretonne : 19,4 g/L d'ions chlorure ; sang : 100 à 110 mmol/L ; isotonique si [Cl−] est dans cet intervalle. Eau de Quinton isotonique = eau commerciale (hypertonique, assimilée à l'eau de mer) diluée 5 fois. Titrage : V1 = 10,0 mL d'eau hypertonique + 200 mL d'eau, titrés par le nitrate d'argent C2 = 3,00×10^−1 mol/L ; précipité AgCl. Simulation Python (figure 2) : A diminue puis devient nulle après l'équivalence ; B nulle jusqu'à l'équivalence puis croît ; C croît en permanence ; D constante. Ligne 15 : V_E = … Figure A1 : la conductivité diminue puis augmente, équivalence à VE = 18,0 mL. u(C) = C·√((u(V1)/V1)² + (u(VE)/VE)² + (u(C2)/C2)²), avec u(VE) = 0,5 mL, u(V1) = 0,02 mL, u(C2) = 2×10^−3 mol/L.

### Q1 (0,5 pt)
**Énoncé** : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.

**Corrigé** : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | V0 = 20,0 mL. |
| C2 | 0,25 | connaissance | Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes. |

Erreurs typiques : [C1] Prélève 5 mL. ; [C2] Utilise une éprouvette graduée.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Vérifier le caractère isotonique de la solution préparée.

**Corrigé** : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | C1 ≈ 109 mmol/L. |
| C2 | 0,25 | conclusion | Dans l'intervalle : isotonique. |

Erreurs typiques : [C1] Oublie la division par 5 (546 mmol/L). ; [C1] Compare des g/L à des mmol/L.

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Écrire l'équation de la réaction du titrage.

**Corrigé** : Ag+(aq) + Cl−(aq) → AgCl(s).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Ag+ + Cl− → AgCl(s). |

Erreurs typiques : [C1] Fait apparaître les ions spectateurs Na+ et NO3− dans le produit.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).

**Corrigé** : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | A = Cl− et B = Ag+ justifiés. |
| C2 | 0,25 | raisonnement | C = NO3− et D = Na+ justifiés. |

Erreurs typiques : [C1] Inverse A et B. ; [C2] Inverse C et D.

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).

**Corrigé** : V_E = C_1*V_1/C_2

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | V_E = C_1*V_1/C_2. |

Erreurs typiques : [C1] V_E = C_2*V_1/C_1.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Expliquer l'évolution de la conductivité au cours du dosage.

**Corrigé** : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue. |
| C2 | 0,25 | raisonnement | Après : ajout d'Ag+ et NO3−, donc σ augmente. |

Erreurs typiques : [C1] Dit que σ diminue car les ions disparaissent tous. ; [C2] Oublie la phase après l'équivalence.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.

**Corrigé** : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | VE = 18,0 mL (intersection des deux droites). |
| C2 | 0,25 | calcul | C1 = 0,540 mol/L (sans tenir compte des 200 mL). |
| C3 | 0,25 | calcul | Cm ≈ 19,2 g/L. |

Erreurs typiques : [C2] Utilise V1 = 210 mL. ; [C3] Divise par M au lieu de multiplier.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).

**Corrigé** : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | u(CQuinton) ≈ 0,6 g/L. |
| C2 | 0,25 | calcul | z ≈ 0,3. |
| C3 | 0,25 | conclusion | Accord. |

Erreurs typiques : [C1] Mélange mL et L dans les rapports. ; [C3] Conclut au désaccord car 19,2 ≠ 19,4.

Tolérances : Cohérent avec Q7.

- [ ] grille validée

## Étude d'un herbicide (4 pts) — `etude-d-un-herbicide`
*Labolycée — Bac 2025 Amérique du Sud J1, exercice 3* — chimie, Nomenclature ; dilution ; titrage pH-métrique

**Contexte** : Acide pélargonique = acide nonanoïque C8H17COOH (9 carbones, groupe carboxyle). Concentration en masse indiquée par le fabricant : 43,06 g/L ; M = 158 g/mol ; u(cm) = 1,2 g/L ; compatibilité si |x − xref|/u(x) ≤ 2. Matériel : fioles jaugées de 50,0 / 100,0 / 200,0 mL ; pipettes jaugées de 2,0 / 5,0 / 10,0 / 20,0 mL ; éprouvettes ; soude C = 1,00×10^−2 mol/L. Solution S = herbicide dilué 10 fois ; VS = 5,0 mL titrés. Courbe pH-métrique : la méthode des tangentes (ou le maximum de la dérivée) donne VE = 14,4 mL et pH à l'équivalence ≈ 8,6. Indicateurs : hélianthine 3,2–4,4 (rouge/jaune) ; BBT 6,0–7,6 (jaune/bleu) ; indicateur TA 8,2–9,8 (incolore/rose).

### Q1 (0,5 pt)
**Énoncé** : Justifier le nom « acide nonanoïque ».

**Corrigé** : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | 9 carbones : préfixe non. |
| C2 | 0,25 | connaissance | Groupe carboxyle : acide …oïque. |

Erreurs typiques : [C1] Compte 8 carbones (oubli du C du COOH). ; [C2] Associe le suffixe à un alcool.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.

**Corrigé** : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Facteur 10 : Vfiole = 10·Vpipette. |
| C2 | 0,25 | connaissance | Pipette jaugée et fiole jaugée adaptées. |
| C3 | 0,25 | connaissance | Étapes : compléter au trait de jauge et homogénéiser. |

Erreurs typiques : [C2] Utilise une éprouvette pour prélever. ; [C1] Pipette de 10 mL et fiole de 200 mL (facteur 20).

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Définir l'équivalence d'un titrage.

**Corrigé** : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Proportions stœchiométriques. |

Erreurs typiques : [C1] « pH = 7 ».

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Déterminer VE en explicitant la démarche.

**Corrigé** : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Méthode nommée (tangentes ou dérivée). |
| C2 | 0,25 | lecture | VE ≈ 14,4 mL. |

Erreurs typiques : [C2] Lit le volume à pH = 7. ; [C1] Aucune démarche.

Tolérances : 14,0 à 14,8 mL.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.

**Corrigé** : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence (1:1). |
| C2 | 0,25 | calcul | CapS ≈ 2,9×10^−2 mol/L. |
| C3 | 0,25 | raisonnement | Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L. |

Erreurs typiques : [C3] Oublie le facteur 10. ; [C1] Inverse VS et VE.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).

**Corrigé** : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Cm ≈ 45,5 g/L. |
| C2 | 0,25 | conclusion | z ≈ 2 ≤ 2 : cohérent. |

Erreurs typiques : [C1] Divise par M au lieu de multiplier. ; [C2] Conclut sans calculer z.

Tolérances : Cohérent avec Q5.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Choisir l'indicateur coloré adapté au titrage. Justifier.

**Corrigé** : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | pHE ≈ 8,6. |
| C2 | 0,25 | conclusion | Indicateur TA (zone contenant pHE). |

Erreurs typiques : [C2] Choisit le BBT car « neutre ». ; [C1] Ne lit pas le pH à l'équivalence.

- [ ] grille validée

### Q8 (0,25 pt)
**Énoncé** : Préciser le changement de couleur observé à l'équivalence.

**Corrigé** : Incolore → rose.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Incolore → rose. |

Erreurs typiques : [C1] Rose → incolore.

Tolérances : Cohérent avec l'indicateur choisi en Q7.

- [ ] grille validée

## Étude d'un vernis à ongles (9 pts) — `etude-d-un-vernis-a-ongles`
*Labolycée — Bac 2025 Amérique du Nord J1, exercice 1* — chimie, Synthèse organique ; extraction ; dosage spectrophotométrique

**Contexte** : Synthèse de l'éthanoate d'éthyle CH3COOC2H5 (acide éthanoïque + éthanol, acide sulfurique, chauffage à reflux). Étape 1 du mécanisme : flèche courbe d'un doublet non liant d'un oxygène vers H+. Protocole : V1 = 11,7 mL d'éthanol, V2 = 14,3 mL d'acide éthanoïque, 5 gouttes d'acide sulfurique, reflux 15 min (étape 1) ; ampoule à décanter avec 50 mL d'eau salée, élimination de la phase aqueuse (étape 2) ; lavage par l'hydrogénocarbonate de sodium, séchage, filtration (étape 3). Données (M en g/mol ; ρ en g/mL ; solubilité dans l'eau salée) : acide éthanoïque 60,0 ; 1,05 ; très grande — éthanol 46,1 ; 0,789 ; très grande — éthanoate d'éthyle 88,1 ; 0,902 ; presque nulle — acide sulfurique 98,0 ; très grande — eau salée ρ = 1,15. Couples CO2,H2O/HCO3− et CH3COOH/CH3COO−. Volume d'ester obtenu : 12,0 mL ; acide éthanoïque en excès. Propositions : A, éthanol en excès ; B, doubler l'acide sulfurique ; C, éliminer l'eau formée. Dosage du pigment Fe2O3 (optimum à 5 % en masse) : solution mère C0 = 3,58×10^−4 mol/L d'ions Fe2+ ; étalons de 50,0 mL avec Vi = 2,0 à 12,0 mL (S5 : 10,0 mL). Spectre d'absorption : maximum vers 510 nm. Courbe d'étalonnage A = f(C) : droite passant par l'origine ; A = 0,360 correspond à C = 32 µmol/L. Échantillon : m = 0,0103 g de vernis dans 50,0 mL ; Fe2O3 + 6H3O+ → 2Fe3+ + 9H2O ; chaque Fe3+ devient un Fe2+ ; As = 0,360 ; M(Fe2O3) = 159,7 g/mol.

### Q1 (0,75 pt)
**Énoncé** : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.

**Corrigé** : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Formule semi-développée correcte. |
| C2 | 0,25 | connaissance | Groupe ester identifié. |
| C3 | 0,25 | connaissance | Famille des esters. |

Erreurs typiques : [C1] Inverse les chaînes : CH3CH2–CO–O–CH3. ; [C3] Famille des acides carboxyliques.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Justifier le sens de la flèche courbe de la première étape du mécanisme.

**Corrigé** : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Site donneur : doublet non liant de O. |
| C2 | 0,25 | raisonnement | Site accepteur : H+ (lacune électronique). |

Erreurs typiques : [C1] Dit que la flèche va de H+ vers O. ; [C2] Pas de justification.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.

**Corrigé** : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition (accélère, régénéré). |
| C2 | 0,25 | raisonnement | Absent de l'équation-bilan. |

Erreurs typiques : [C1] Dit qu'il augmente le rendement.

- [ ] grille validée

### Q4 (0,25 pt)
**Énoncé** : Indiquer l'étape du protocole qui correspond à une extraction.

**Corrigé** : L'étape 2 (ampoule à décanter avec de l'eau salée).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Étape 2. |

Erreurs typiques : [C1] Répond étape 3 (lavage et purification).

- [ ] grille validée

### Q5 (1 pt)
**Énoncé** : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.

**Corrigé** : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison des masses volumiques (0,902 < 1,15). |
| C2 | 0,25 | conclusion | Phase organique (ester) en haut. |
| C3 | 0,25 | lecture | Phase aqueuse : acide, éthanol, acide sulfurique (solubilités). |
| C4 | 0,25 | raisonnement | Transformation non totale : réactifs encore présents. |

Erreurs typiques : [C2] Place l'ester en bas. ; [C3] Met l'éthanol dans la phase organique.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.

**Corrigé** : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Équation acido-basique correcte. |
| C2 | 0,25 | connaissance | Dioxyde de carbone. |

Erreurs typiques : [C2] Dihydrogène. ; [C1] Fait réagir HCO3− comme un acide.

- [ ] grille validée

### Q7 (1,5 pt)
**Énoncé** : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)

**Corrigé** : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | n = ρ·V/M. |
| C2 | 0,25 | calcul | nexp ≈ 0,123 mol. |
| C3 | 0,25 | raisonnement | Éthanol limitant : nmax = n(éthanol). |
| C4 | 0,25 | calcul | nmax ≈ 0,200 mol. |
| C5 | 0,25 | expression | Rendement = nexp/nmax. |
| C6 | 0,25 | calcul | ≈ 61 %. |

Erreurs typiques : [C3] Prend l'acide éthanoïque comme limitant. ; [C1] Utilise le volume comme une quantité de matière. ; [C5] Rapport inversé.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.

**Corrigé** : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | A justifiée (excès de réactif). |
| C2 | 0,25 | raisonnement | B rejetée (catalyseur sans effet sur le rendement). |
| C3 | 0,25 | raisonnement | C discutée (élimination d'un produit, montage nécessaire). |

Erreurs typiques : [C2] Choisit B. ; [C1] Choisit sans justifier.

Tolérances : C acceptée si l'élimination de l'eau est justifiée par le déplacement d'équilibre.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.

**Corrigé** : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL. |
| C2 | 0,25 | expression | C5 = C0·V0/V5. |
| C3 | 0,25 | calcul | ≈ 7,16×10^−5 mol/L. |

Erreurs typiques : [C2] C5 = C0·V5/V0. ; [C1] Éprouvette graduée.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.

**Corrigé** : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | ≈ 510 nm. |
| C2 | 0,25 | raisonnement | Justification par l'absorbance maximale. |

Erreurs typiques : [C1] Choisit la longueur d'onde de la couleur perçue (rouge).

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.

**Corrigé** : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Loi A = k·C. |
| C2 | 0,25 | lecture | Droite passant par l'origine. |

Erreurs typiques : [C2] Parle d'une droite sans mentionner l'origine.

- [ ] grille validée

### Q12 (1 pt)
**Énoncé** : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.

**Corrigé** : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | C ≈ 32 µmol/L. |
| C2 | 0,25 | calcul | n(Fe2+) = C·V = 1,6×10^−6 mol. |
| C3 | 0,25 | raisonnement | n(Fe3+) = n(Fe2+). |
| C4 | 0,25 | raisonnement | n(Fe2O3) = n(Fe3+)/2. |

Erreurs typiques : [C4] Multiplie par 2 au lieu de diviser. ; [C2] Volume en mL.

- [ ] grille validée

### Q13 (0,5 pt)
**Énoncé** : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).

**Corrigé** : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Pourcentage ≈ 1,2 %. |
| C2 | 0,25 | conclusion | < 5 % : non optimal. |

Erreurs typiques : [C1] Oublie de multiplier par 100. ; [C2] Conclut optimal.

- [ ] grille validée

## Étude d'une lessive multi-usages (4 pts) — `etude-d-une-lessive-multi-usages`
*Labolycée — Bac 2025 Métropole septembre J1, exercice 2* — chimie, Acide-base ; titrage pH-métrique

**Contexte** : Lessive au carbonate de sodium (annoncé entre 30 et 60 % en masse). M(Na2CO3) = 106,0 g/mol ; pKA1(CO2,aq/HCO3−) = 6,4 ; pKA2(HCO3−/CO3^2−) = 10,3. Figure 1 (diagramme de distribution) : courbe 1 majoritaire à pH faible, courbe 2 au milieu, courbe 3 à pH élevé ; les courbes 2 et 3 se croisent à 50 % pour pH = 10,3. Protocole : 4,0 g de lessive dissous dans une fiole de 100,0 mL, solution diluée 10 fois, 50,0 mL titrés par HCl à cA = 1,0×10^−1 mol/L. Figure 2 : première équivalence à Véq1 = 7,5 mL (extremum de la dérivée), seconde à Véq2 = 16,9 mL. Pour du carbonate de sodium pur, Véq2 = 2·Véq1.

### Q1 (0,25 pt)
**Énoncé** : Représenter le diagramme de prédominance des espèces associées à CO2(aq).

**Corrigé** : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Frontières 6,4 et 10,3 avec l'ordre correct. |

Erreurs typiques : [C1] Ordre inversé.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.

**Corrigé** : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Courbes 1 et 3 attribuées avec justification par le pH. |
| C2 | 0,25 | conclusion | Courbe 2 = HCO3−. |

Erreurs typiques : [C1] Inverse les courbes 1 et 3. ; [C2] Associe sans justifier.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Expliquer comment retrouver pKA2 sur la figure 1.

**Corrigé** : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Relation pH = pKA + log(base/acide) ou égalité des concentrations. |
| C2 | 0,25 | lecture | Intersection des courbes 2 et 3 à pH = 10,3. |

Erreurs typiques : [C2] Utilise l'intersection des courbes 1 et 2. ; [C1] Pas de justification.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.

**Corrigé** : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | CO3^2− + H2O ⇄ HCO3− + HO−. |
| C2 | 0,25 | raisonnement | Capte un proton / formation de HO−. |

Erreurs typiques : [C1] Produit H3O+. ; [C2] Dit que l'ion carbonate cède un proton.

- [ ] grille validée

### Q5 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Schéma légendé du dispositif de titrage pH-métrique.

**Corrigé** : Burette (HCl), bécher, pH-mètre, agitateur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Schéma légendé. |

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.

**Corrigé** : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées. |

Erreurs typiques : [C1] Éprouvette graduée.

- [ ] grille validée

### Q7 (0,25 pt)
**Énoncé** : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.

**Corrigé** : CO3^2− + H3O+ → HCO3− + H2O.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | CO3^2− + H3O+ → HCO3− + H2O. |

Erreurs typiques : [C1] Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)

**Corrigé** : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Véq1 = 7,5 mL. |
| C2 | 0,25 | raisonnement | Relation à l'équivalence (1:1) et facteur 10 de dilution. |
| C3 | 0,25 | calcul | m(Na2CO3) ≈ 1,6 g dans 100 mL. |
| C4 | 0,25 | conclusion | w ≈ 40 %, conforme à l'annonce. |

Erreurs typiques : [C1] Utilise Véq2 = 16,9 mL. ; [C2] Oublie la dilution. ; [C4] Pas de comparaison à 30–60 %.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q9 (0,25 pt)
**Énoncé** : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.

**Corrigé** : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | conclusion | Rapport > 2, donc présence d'autres bases. |

Erreurs typiques : [C1] Conclut à la présence d'acides.

- [ ] grille validée

## HOPE, l'espoir du dihydrogène vert (5 pts) — `hope-l-espoir-du-dihydrogene-vert`
*Labolycée — Bac 2026 Amérique du Nord J2, exercice 2* — chimie, Électrolyse ; oxydoréduction

**Contexte** : Production de dihydrogène vert par électrolyse de l'eau de mer, alimentée par une éolienne qui a produit 922 MWh en décembre 2023 (31 jours). Données : M(H) = 1,0 g/mol ; NA = 6,0×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol ; couples H+(aq)/H2(g) et O2(g)/H2O(ℓ) ; 1 Wh = 3 600 J ; Q = I·Δt. Électrolyse au laboratoire : U = 4,74 V ; I = 7,25 mA ; Δt = 6 min 47 s. L'industriel espère produire 400 kg de H2 par jour.

### Q1 (0,25 pt)
**Énoncé** : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.

**Corrigé** : 922/31 ≈ 29,7 MWh par jour.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | 922/31 ≈ 29,7 MWh. |

Erreurs typiques : [C1] Divise par 30 ou par 365.

- [ ] grille validée

### Q2 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Compléter le document 2 avec le sens du courant et des électrons.

**Corrigé** : Courant sortant de la borne + du générateur, électrons en sens inverse.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Sens corrects. |

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.

**Corrigé** : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | 2H+ + 2e− = H2. |
| C2 | 0,25 | equation | 2H2O = O2 + 4H+ + 4e−. |
| C3 | 0,25 | raisonnement | Réduction à l'électrode reliée à la borne −, oxydation à la borne +. |

Erreurs typiques : [C2] Demi-équation de l'eau non équilibrée (charges ou H). ; [C3] Inverse anode et cathode.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.

**Corrigé** : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Combinaison des demi-équations avec le même nombre d'électrons. |
| C2 | 0,25 | equation | 2H2O → 2H2 + O2. |

Erreurs typiques : [C1] Additionne sans égaliser les électrons. ; [C2] Garde des H+ et des électrons dans le bilan.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.

**Corrigé** : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | n(e−) = I·Δt/F. |
| C2 | 0,25 | unite | Conversions : Δt = 407 s, I en A. |
| C3 | 0,25 | calcul | ≈ 3,06×10^−5 mol. |

Erreurs typiques : [C2] Prend Δt = 6,47 min. ; [C1] n = I·Δt·F. ; [C2] Garde I en mA.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.

**Corrigé** : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | n(H2) = n(e−)/2. |
| C2 | 0,25 | connaissance | M(H2) = 2,0 g/mol. |
| C3 | 0,25 | calcul | m ≈ 3,06×10^−5 g. |

Erreurs typiques : [C1] Prend n(H2) = n(e−) puis M = 1,0 g/mol (résultat juste par compensation). ; [C1] n(H2) = 2·n(e−).

- [ ] grille validée

### Q7 (1 pt)
**Énoncé** : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)

**Corrigé** : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | E = U·I·Δt. |
| C2 | 0,25 | calcul | E ≈ 14,0 J au laboratoire. |
| C3 | 0,25 | raisonnement | Proportionnalité avec 400 kg = 4,00×10^5 g. |
| C4 | 0,25 | calcul | E400 ≈ 1,8×10^11 J. |

Erreurs typiques : [C3] Oublie de convertir 400 kg en g. ; [C1] E = U·I (oubli de Δt).

Tolérances : Démarche partielle valorisée.

Méthodes alternatives : Passer par n(H2) = 2×10^5 mol, n(e−) = 4×10^5 mol, Q = n·F, E = U·Q.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.

**Corrigé** : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Conversion en MWh (≈ 51 MWh). |
| C2 | 0,25 | conclusion | Comparaison avec 29,7 MWh et commentaire. |

Erreurs typiques : [C1] Multiplie par 3 600 au lieu de diviser. ; [C2] Conclut que c'est cohérent sans comparer.

Tolérances : Cohérent avec les valeurs de Q1 et Q7.

- [ ] grille validée

## Installation d'un panneau routier (5 pts) — `installation-d-un-panneau-routier`
*Labolycée — Bac 2025 Nouvelle-Calédonie J2, exercice 3* — physique, Effet photoélectrique ; effet Doppler

**Contexte** : Panneau lumineux alimenté par un panneau solaire (silicium, gap Egap = 1,12 eV entre bande de valence et bande de conduction) avec batterie et radar. Données : h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; Ps = 1 000 W/m² ; vlim = 30 km/h ; vitesse seuil d'allumage 25 km/h ; fE = 24,125 GHz ; |Δf| = 2·fE·v/c. Figure 2 : le spectre solaire au sol s'étend d'environ 300 à 2 500 nm, l'essentiel de la puissance se situe entre 400 et 1 100 nm. Panneau : Umax = 23,76 V ; Imax = 0,89 A ; rendement annoncé 12 % ; dimensions 795 × 220 mm. Véhicule qui s'approche : |Δf| = 2 010 Hz. Batterie de 4 000 mAh ; Imoyenne = 0,79 A.

### Q1 (0,5 pt)
**Énoncé** : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.

**Corrigé** : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Absorption d'un photon d'énergie suffisante (≥ Egap). |
| C2 | 0,25 | connaissance | Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant. |

Erreurs typiques : [C1] Dit que c'est la chaleur du Soleil qui libère les électrons. ; [C2] Parle d'émission de photons par le silicium.

- [ ] grille validée

### Q2 (0,25 pt)
**Énoncé** : Citer une autre application de ce phénomène.

**Corrigé** : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Une application pertinente (capteur photo, détecteur, spectrophotomètre…). |

Erreurs typiques : [C1] Cite le laser. ; [C1] Cite la fibre optique.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).

**Corrigé** : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | λseuil = h·c/Egap. |
| C2 | 0,25 | unite | Conversion eV → J. |
| C3 | 0,25 | calcul | λseuil ≈ 1,11×10^−6 m. |

Erreurs typiques : [C2] Oublie de convertir les eV. ; [C1] λ = Egap/(h·c).

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.

**Corrigé** : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | L'essentiel du spectre solaire est à λ < 1 110 nm. |
| C2 | 0,25 | conclusion | Photons suffisamment énergétiques : silicium adapté. |

Erreurs typiques : [C1] Raisonne à l'envers : il faut λ > λseuil. ; [C2] Conclut sans utiliser la figure.

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Donner l'expression littérale du rendement du panneau photovoltaïque.

**Corrigé** : η = Pélectrique max / Preçue.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | η = Pél / Preçue (puissance utile sur puissance reçue). |

Erreurs typiques : [C1] Rapport inversé.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.

**Corrigé** : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Pél = Umax·Imax et Preçue = Ps·S. |
| C2 | 0,25 | unite | Surface en m² (0,795×0,220). |
| C3 | 0,25 | calcul | η ≈ 12 %, conforme. |

Erreurs typiques : [C2] Surface en mm² sans conversion. ; [C1] Inclut l'épaisseur dans la surface.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Nommer et décrire le principe physique du radar.

**Corrigé** : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Effet Doppler. |
| C2 | 0,25 | connaissance | Décalage de fréquence dû au mouvement relatif source/récepteur. |

Erreurs typiques : [C1] Parle de diffraction ou de réflexion totale. ; [C2] Nomme l'effet sans le décrire.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.

**Corrigé** : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | conclusion | Fréquence reçue supérieure. |
| C2 | 0,25 | raisonnement | Justification : rapprochement / λ apparente plus courte. |

Erreurs typiques : [C1] Répond « inférieure ». ; [C2] Aucune justification.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).

**Corrigé** : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | v ≈ 12,5 m/s ≈ 45 km/h. |
| C2 | 0,25 | conclusion | Comparaison avec 25 km/h : le panneau s'allume. |

Erreurs typiques : [C1] Oublie le facteur 2 (90 km/h). ; [C2] Compare des m/s à des km/h.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.

**Corrigé** : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Δt = Q/I ≈ 5,1 h (mAh converti en Ah). |
| C2 | 0,25 | conclusion | Commentaire pertinent. |

Erreurs typiques : [C1] Oublie la conversion mAh → Ah (≈ 5 063 h). ; [C2] Pas de commentaire.

- [ ] grille validée

## L'acide azélaïque dans les cosmétiques (5 pts) — `l-acide-azelaique-dans-les-cosmetiques`
*Labolycée — Bac 2026 Centres étrangers 1 J2, exercice 2* — chimie, Nomenclature ; acide-base ; titrage

**Contexte** : Acide azélaïque HOOC–(CH2)7–COOH : diacide faible AH2, pKa1 = 4,55, pKa2 = 5,50. Nomenclature : nonane = 9 carbones ; acide carboxylique « acide …oïque » ; préfixe di pour 2 groupes identiques. pH de la peau ≈ 4,7. Sérum annoncé à 10 % en masse : flacon de 30,0 mL dilué dans une fiole de 100,0 mL ; Va = 10,0 mL de solution diluée titrés par la soude Cb = 0,200 mol/L ; AH2 + 2HO− → A^2− + 2H2O ; VE = 17,3 mL (méthode des tangentes). dsérum = 1,03 ; ρeau = 1,00 g/mL ; M = 188,2 g/mol ; u(w) = 0,4 %.

### Q1 (0,25 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Écrire la formule topologique de l'acide azélaïque.

**Corrigé** : Chaîne de 9 C avec COOH aux deux extrémités.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Formule correcte. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Identifier les groupes caractéristiques et nommer la fonction chimique associée.

**Corrigé** : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Deux groupes carboxyle. |
| C2 | 0,25 | connaissance | Fonction acide carboxylique. |

Erreurs typiques : [C1] Identifie un groupe hydroxyle et un groupe carbonyle séparés. ; [C2] Fonction ester.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Nommer l'acide azélaïque en nomenclature officielle.

**Corrigé** : 9 carbones et deux groupes COOH : acide nonanedioïque.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comptage de 9 carbones (COOH compris). |
| C2 | 0,25 | connaissance | Acide nonanedioïque. |

Erreurs typiques : [C1] Compte 7 carbones (heptane). ; [C2] Oublie le préfixe di.

Tolérances : « acide nonandioïque » accepté.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Établir le diagramme de prédominance de l'acide azélaïque.

**Corrigé** : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Frontières 4,55 et 5,50. |
| C2 | 0,25 | raisonnement | Ordre AH2 / AH− / A^2−. |

Erreurs typiques : [C2] Ordre inversé. ; [C1] Une seule frontière.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Déterminer la forme prédominante à pH = 4,7.

**Corrigé** : 4,55 < 4,7 < 5,50 : AH− prédomine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Situer 4,7 dans le diagramme. |
| C2 | 0,25 | conclusion | AH−. |

Erreurs typiques : [C2] Répond AH2.

Tolérances : Cohérent avec le diagramme de Q4.

- [ ] grille validée

### Q6 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Schématiser et légender le montage du titrage.

**Corrigé** : Burette (soude), bécher (sérum dilué), pH-mètre, agitateur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Montage légendé. |

- [ ] grille validée

### Q7 (1,5 pt)
**Énoncé** : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)

**Corrigé** : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | VE ≈ 17,3 mL (tangentes ou dérivée). |
| C2 | 0,25 | raisonnement | Relation à l'équivalence avec le facteur 2. |
| C3 | 0,25 | expression | m = Cb·VE·M/2. |
| C4 | 0,25 | calcul | ≈ 0,33 g dans la prise d'essai. |
| C5 | 0,25 | raisonnement | Facteur 10 (10,0 mL sur 100,0 mL). |
| C6 | 0,25 | conclusion | 3,3 g dans le flacon. |

Erreurs typiques : [C2] Oublie le facteur 2 (6,5 g). ; [C5] Utilise le facteur 30/100. ; [C1] VE lu au pH = 7.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.

**Corrigé** : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Masse du sérum ≈ 30,9 g (densité). |
| C2 | 0,25 | calcul | w ≈ 10,5 %. |
| C3 | 0,25 | conclusion | Comparaison avec 10 % en tenant compte de u(w) : cohérent. |

Erreurs typiques : [C1] Divise par 30,0 mL (oublie la densité). ; [C3] Conclut non conforme car 10,5 ≠ 10.

Tolérances : Cohérent avec Q7.

- [ ] grille validée

## L'ammoniac, un futur carburant pour les transports maritimes (9 pts) — `l-ammoniac-un-futur-carburant-pour-les-transports`
*Labolycée — Bac 2024 Centres étrangers 1 J2, exercice 1* — chimie, Acide-base ; titrage ; avancement ; électrolyse

**Contexte** : NH3 : Z(N) = 7 ; électronégativités χ(N) = 3,04, χ(H) = 2,20, χ(O) = 3,44 ; molécule pyramidale. pKA(NH4+/NH3) = 9,2. Indicateurs : hélianthine 3,1–4,4 ; rouge de méthyle 4,2–6,2 ; BBT 6,0–7,6 (jaune/bleu) ; thymolphtaléine 9,3–10,5. Expérience du jet d'eau, puis ajout de BBT ; solution d'ammoniac de pH 11,0. Titrage simulé de VB = 20,0 mL par HCl CA = 0,100 mol/L : méthode des tangentes, Véq = 10,0 mL et pHéq ≈ 5,5. Synthèse : 6,0 mol de N2 + 6,0 mol de H2 donnent 0,80 mol de NH3. Projet de Pilbara : 640 t de H2 par an ; rendement de production d'ammoniac de 20 %. Électrodes : 2H+ + 2e− → H2 ; 2H2O → O2 + 4H+ + 4e−. L'électrode A est reliée à la borne négative, l'électrode B à la borne positive ; 4,0 mL de gaz recueillis côté A et 2,0 mL côté B. Vm = 24 L/mol ; NA = 6,02×10^23 ; e = 1,6×10^−19 C ; Q = I·Δt = ne·NA·e ; durée 3 min 20 s ; I = 0,16 A ; M(H) = 1,0 ; M(N) = 14,0 g/mol.

### Q1 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter le schéma de Lewis de NH3.

**Corrigé** : N lié à 3 H avec un doublet non liant.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Schéma correct. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.

**Corrigé** : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Liaisons N–H polarisées (différence d'électronégativité 0,84). |
| C2 | 0,25 | raisonnement | Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène). |

Erreurs typiques : [C2] Conclut que NH3 est apolaire car symétrique. ; [C1] Argumente avec la masse molaire.

Tolérances : Argument « liaisons hydrogène » seul partiellement accepté.

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Définir une base selon Brönsted.

**Corrigé** : Espèce capable de capter un proton H+.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Capte un proton H+. |

Erreurs typiques : [C1] Cède un proton.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction de l'ammoniac avec l'eau.

**Corrigé** : NH3 + H2O ⇄ NH4+ + HO−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | equation | NH3 + H2O ⇄ NH4+ + HO−. |

Erreurs typiques : [C1] Produit H3O+. ; [C1] Charges non conservées.

Tolérances : Simple flèche acceptée.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : En déduire, en justifiant, la couleur de la solution avec le BBT.

**Corrigé** : Formation d'ions HO− : pH > 7,6, donc le BBT est bleu.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Formation de HO− : solution basique (pH > 7,6). |
| C2 | 0,25 | conclusion | Bleu. |

Erreurs typiques : [C2] Jaune. ; [C1] Pas de justification.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Indiquer l'espèce prédominante à pH = 11,0, à l'aide d'un diagramme de prédominance.

**Corrigé** : pH 11,0 > pKA = 9,2 : NH3 prédomine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Diagramme : NH4+ si pH < 9,2, NH3 au-dessus. |
| C2 | 0,25 | conclusion | NH3. |

Erreurs typiques : [C2] Répond NH4+.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Écrire l'équation support du titrage.

**Corrigé** : NH3 + H3O+ → NH4+ + H2O.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | equation | NH3 + H3O+ → NH4+ + H2O. |

Erreurs typiques : [C1] Fait réagir HO− avec H3O+.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Justifier l'utilisation du rouge de méthyle pour ce titrage.

**Corrigé** : pHéq ≈ 5,5, compris dans la zone de virage du rouge de méthyle (4,2–6,2).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | pHéq ≈ 5,5. |
| C2 | 0,25 | raisonnement | Zone de virage contenant pHéq. |

Erreurs typiques : [C1] Suppose pHéq = 7.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Déterminer la concentration CB de la solution d'ammoniac.

**Corrigé** : Véq = 10,0 mL ; CB·VB = CA·Véq ⇒ CB = 0,100×10,0/20,0 = 5,0×10^−2 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Véq = 10,0 mL. |
| C2 | 0,25 | raisonnement | Relation à l'équivalence (1:1). |
| C3 | 0,25 | calcul | 5,0×10^−2 mol/L. |

Erreurs typiques : [C2] Inverse VB et Véq.

- [ ] grille validée

### Q10 (0,25 pt)
**Énoncé** : Écrire l'équation de synthèse de l'ammoniac.

**Corrigé** : N2 + 3H2 → 2NH3.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | N2 + 3H2 → 2NH3. |

Erreurs typiques : [C1] N2 + H2 → NH3 non équilibrée.

- [ ] grille validée

### Q11 (0,75 pt)
**Énoncé** : Déterminer l'avancement final xf, le comparer à xmax et conclure.

**Corrigé** : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | xf = 0,40 mol. |
| C2 | 0,25 | calcul | xmax = 2,0 mol (H2 limitant). |
| C3 | 0,25 | conclusion | xf < xmax : non totale. |

Erreurs typiques : [C1] xf = 0,80 mol. ; [C2] xmax = 6,0 mol (N2 limitant).

- [ ] grille validée

### Q12 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Indiquer les flèches représentant le sens du courant et celui des électrons (figure 4).

**Corrigé** : Courant : flèche ③ ; électrons : flèche ②.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | lecture | Flèches correctes. |

- [ ] grille validée

### Q13 (0,75 pt)
**Énoncé** : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.

**Corrigé** : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Borne − : apport d'électrons, réduction. |
| C2 | 0,25 | conclusion | A : H2. |
| C3 | 0,25 | conclusion | B : O2. |

Erreurs typiques : [C2] Inverse les gaz. ; [C1] Pas de justification.

- [ ] grille validée

### Q14 (0,5 pt)
**Énoncé** : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).

**Corrigé** : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | 2H2O → 2H2 + O2. |
| C2 | 0,25 | raisonnement | Rapport des volumes 2:1 conforme. |

Erreurs typiques : [C1] Équation non simplifiée (H+ et e− restants). ; [C2] Associe 4,0 mL à O2.

- [ ] grille validée

### Q15 (0,5 pt)
**Énoncé** : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.

**Corrigé** : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Q = 32 C (Δt = 200 s). |
| C2 | 0,25 | calcul | ne ≈ 3,3×10^−4 mol. |

Erreurs typiques : [C1] Δt = 3,20 min. ; [C2] Multiplie par NA·e.

- [ ] grille validée

### Q16 (0,5 pt)
**Énoncé** : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.

**Corrigé** : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | n(H2) = ne/2. |
| C2 | 0,25 | calcul | V ≈ 4,0 mL, comparé à l'expérience. |

Erreurs typiques : [C1] n(H2) = ne (8,0 mL).

Tolérances : Cohérent avec Q15.

- [ ] grille validée

### Q17 (0,75 pt)
**Énoncé** : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)

**Corrigé** : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Stœchiométrie n(NH3) = 2/3·n(H2). |
| C2 | 0,25 | calcul | Masse théorique ≈ 3,6×10^3 t. |
| C3 | 0,25 | calcul | Avec rendement : ≈ 720 t, et commentaire. |

Erreurs typiques : [C1] Utilise n(NH3) = 3/2·n(H2). ; [C3] Divise par 0,20 au lieu de multiplier. ; [C2] M(H2) = 1,0 g/mol.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## L'effet photoélectrique et ses applications (6 pts) — `l-effet-photoelectrique-et-ses-applications`
*Labolycée — Bac 2026 Amérique du Nord J1, exercice 2* — physique, Effet photoélectrique

**Contexte** : Expérience de Lenard : électrode de zinc éclairée dans un tube à vide. Données : h = 6,63×10^−34 J·s ; Wext(Zn) = 4,3 eV ; me = 9,11×10^−31 kg ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; E = h·ν = h·c/λ. Partie 2 : panneau photovoltaïque rectangulaire 1 346 mm × 1 112 mm ; Plum = E×S. Lecture sur la figure 2 : puissance électrique maximale Pmax = 140 W pour un éclairement de 800 W/m². Consommation annuelle du particulier : 7 500 kWh, dont la moitié à couvrir ; rendement moyen annuel 10 % ; énergie surfacique reçue 4,1 kWh/m² par jour.

### Q1 (0,5 pt)
**Énoncé** : Décrire l'effet photoélectrique.

**Corrigé** : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Éjection d'électrons d'un métal sous l'effet de la lumière. |
| C2 | 0,25 | connaissance | Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction). |

Erreurs typiques : [C1] Dit que le métal émet des photons quand on l'éclaire. ; [C2] Affirme que c'est l'intensité lumineuse qui permet l'éjection.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.

**Corrigé** : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | νS = Wext/h. |
| C2 | 0,25 | calcul | Conversion eV → J et valeur ≈ 1,0×10^15. |
| C3 | 0,25 | unite | Unité Hz (ou s^−1) et 2 chiffres significatifs. |

Erreurs typiques : [C2] Oublie la conversion eV → J (résultat ≈ 6,5×10^33 Hz). ; [C1] Écrit νS = h/Wext. ; [C3] Donne le résultat en J ou sans unité.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.

**Corrigé** : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | λS = c/νS. |
| C2 | 0,25 | calcul | λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité. |
| C3 | 0,25 | conclusion | Domaine ultraviolet justifié (λ < 400 nm). |

Erreurs typiques : [C3] Annonce le domaine infrarouge. ; [C2] Erreur de puissance de 10 (2,9×10^−5 m). ; [C1] λ = c·νS.

Tolérances : Valeur entre 280 et 300 nm acceptée.

Méthodes alternatives : λS = h·c/Wext directement.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.

**Corrigé** : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext). |
| C2 | 0,25 | conclusion | Conclusion explicite : énergie du photon suffisante, effet produit. |

Erreurs typiques : [C1] Raisonne à l'envers : λ < λS donc énergie plus faible. ; [C2] Affirme sans comparer à aucune grandeur seuil.

Méthodes alternatives : Calcul de Ephoton = 4,97 eV > 4,3 eV.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Montrer, par un bilan d'énergie, que v = √(2h(ν − νS)/me).

**Corrigé** : Ephoton = Wext + Ec ⇒ hν = hνS + ½·me·v² ⇒ v² = 2h(ν − νS)/me ⇒ v = √(2h(ν − νS)/me).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Bilan : Ephoton = Wext + Ec (relation d'Einstein). |
| C2 | 0,25 | expression | Remplacement : hν = hνS + ½·me·v². |
| C3 | 0,25 | expression | Isolement correct de v. |

Erreurs typiques : [C1] Écrit Ec = Ephoton + Wext. ; [C3] Oublie le facteur 2 ou la racine.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Calculer la valeur de cette vitesse.

**Corrigé** : ν = c/λ = 1,2×10^15 Hz ; v = √(2×6,63×10^−34×(1,2×10^15 − 1,04×10^15)/9,11×10^−31) ≈ 4,9×10^5 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Calcul de ν = c/λ puis v ≈ 4,9×10^5. |
| C2 | 0,25 | unite | Unité m/s et chiffres significatifs cohérents. |

Erreurs typiques : [C1] Remplace ν par λ = 250×10^−9 dans la formule. ; [C1] Oublie la racine carrée (≈ 2,4×10^11). ; [C2] Unité absente.

Tolérances : Valeur entre 4,5 et 5,2×10^5 m/s selon les arrondis.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.

**Corrigé** : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Paramètre : la fréquence (ou longueur d'onde). |
| C2 | 0,25 | conclusion | Augmenter ν (ou diminuer λ). |

Erreurs typiques : [C1] Répond l'intensité lumineuse. ; [C2] Dit d'augmenter la longueur d'onde.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).

**Corrigé** : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | η = Pél max / Preçue avec Preçue = E·S. |
| C2 | 0,25 | lecture | Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m). |
| C3 | 0,25 | calcul | η ≈ 12 %. |

Erreurs typiques : [C2] Garde les dimensions en mm, rendement absurde. ; [C1] Inverse le rapport (η = E·S/P > 1). ; [C3] Donne η = 0,117 % (confusion pourcentage).

Tolérances : Entre 11 et 12 %.

- [ ] grille validée

### Q9 (1 pt)
**Énoncé** : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)

**Corrigé** : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Énergie à produire = 3 750 kWh. |
| C2 | 0,25 | calcul | Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %). |
| C3 | 0,25 | calcul | Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur). |
| C4 | 0,25 | conclusion | Commentaire sur le réalisme du projet. |

Erreurs typiques : [C2] Oublie le facteur 365 (raisonne sur une journée). ; [C1] Prend 7 500 kWh au lieu de la moitié. ; [C2] Oublie le rendement de 10 %. ; [C4] Aucun commentaire.

Tolérances : 16 à 18 panneaux accepté selon arrondis. ; Démarche partielle valorisée.

Méthodes alternatives : Raisonner par panneau : énergie produite par un panneau par an ≈ 225 kWh, puis N = 3 750/225.

- [ ] grille validée

## L'odeur de jasmin (4 pts) — `l-odeur-de-jasmin`
*Labolycée — Bac 2026 Métropole J1, exercice 2* — chimie, Cinétique ; synthèse organique ; Python

**Contexte** : Synthèse de l'éthanoate de benzyle (C9H10O2, ester) : C2H4O2 + C7H8O ⇄ C9H10O2 + H2O. Données : acide éthanoïque ρ = 1,05 g/mL, M = 60,1 g/mol ; alcool benzylique ρ = 1,04 g/mL, M = 108 g/mol ; ester ρ = 1,05 g/mL, M = 150 g/mol. Protocole : mélange contenant 75 % en volume d'alcool benzylique et 25 % d'acide éthanoïque, avec de l'acide sulfurique (catalyseur) ; 8 tubes de V = 2,0 mL dans un bain thermostaté ; à chaque date, le contenu d'un tube est versé dans de l'eau distillée glacée (étape C), puis l'acide restant est dosé par la soude à 0,20 mol/L. Tableau (t en min → n_ac en mmol) : 2,0 → 6,1 ; 5,5 → 4,1 ; 10,5 → 3,6 ; 15 → 3,3 ; 20 → 3,2 ; 30 → 3,1 ; 40 → 3,0 ; 60 → 2,9. Programme Python : ligne 7 n_0ac = 0.0087 ; ligne 18 à compléter (calcul de n_EB[i]). Courbe en annexe : n_EB tend vers 5,8 mmol ; n_EB = 2,9 mmol vers t ≈ 2 min ; la tangente à l'origine passe par le point M (3 min ; 0,0045 mol). À t = 20 min, v = 6,7×10^−3 mol·L^−1·min^−1. Alcool en excès, rendement de 67 %.

### Q1 (0,25 pt)
**Énoncé** : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.

**Corrigé** : Groupe ester (–COO–), famille des esters.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Groupe ester → famille des esters. |

Erreurs typiques : [C1] Répond « acide carboxylique ». ; [C1] Répond « cétone ».

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Identifier le rôle de l'étape C (versement dans l'eau glacée).

**Corrigé** : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Stopper (ou fortement ralentir) la réaction à la date t. |
| C2 | 0,25 | raisonnement | Justification par les facteurs cinétiques (température, dilution). |

Erreurs typiques : [C1] Dit que l'eau sert à dissoudre l'ester. ; [C2] Pas de justification cinétique.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Établir que n_ac(t) = n0,ac − n_EB(t).

**Corrigé** : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | n_ac consommé = n_EB formé (coefficients 1:1). |
| C2 | 0,25 | expression | n_ac consommé = n0,ac − n_ac(t), d'où la relation. |

Erreurs typiques : [C2] Écrit n_ac(t) = n0,ac + n_EB(t). ; [C1] Recopie la relation sans la justifier.

Tolérances : Tableau d'avancement accepté.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.

**Corrigé** : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | V_ac = 25 % de 2,0 mL. |
| C2 | 0,25 | calcul | n = ρ·V/M ≈ 8,7×10^−3 mol. |

Erreurs typiques : [C1] Prend V = 2,0 mL d'acide (n ≈ 0,035 mol). ; [C2] Utilise la masse molaire de l'alcool.

Méthodes alternatives : n0,ac = n_ac(60 min) + n_EB(60 min) = 2,9 + 5,8 = 8,7 mmol.

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Compléter la ligne 18 du programme (calcul de n_EB[i]).

**Corrigé** : n_EB[i] = n_0ac - n_ac[i]

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | n_EB[i] = n_0ac - n_ac[i]. |

Erreurs typiques : [C1] n_EB[i] = n_ac[i] - n_0ac.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.

**Corrigé** : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition : x(t1/2) = xf/2. |
| C2 | 0,25 | lecture | Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min. |

Erreurs typiques : [C1] « Moitié de la durée totale de la réaction ». ; [C2] Prend xmax/2 au lieu de xf/2.

Tolérances : 1,5 à 3 min.

- [ ] grille validée

### Q7 (0,25 pt)
**Énoncé** : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.

**Corrigé** : v_EB = (1/V)·dn_EB/dt.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | v_EB = (1/V)·dn_EB/dt. |

Erreurs typiques : [C1] v = V·dn/dt. ; [C1] Signe moins (formule de disparition).

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.

**Corrigé** : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min. |
| C2 | 0,25 | calcul | Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1. |

Erreurs typiques : [C2] Oublie de diviser par V. ; [C2] Garde V en mL.

Tolérances : 0,6 à 0,9 mol·L^−1·min^−1.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).

**Corrigé** : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Facteur : concentration des réactifs. |
| C2 | 0,25 | raisonnement | Les réactifs sont consommés, donc la vitesse diminue. |

Erreurs typiques : [C1] Cite la température (pourtant constante, bain thermostaté). ; [C1] Cite le catalyseur qui « s'use ».

- [ ] grille validée

### Q10 (0,25 pt)
**Énoncé** : Proposer une modification du protocole permettant d'optimiser le rendement.

**Corrigé** : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Élimination d'un produit (Dean-Stark / distillation). |

Erreurs typiques : [C1] Ajouter plus de catalyseur. ; [C1] Mettre encore plus d'alcool alors qu'il est déjà en excès, sans justification.

- [ ] grille validée

## La couleur des scarabées (5 pts) — `la-couleur-des-scarabees`
*Labolycée — Bac 2025 Métropole septembre J2, exercice 2* — physique, Interférences ; incertitudes ; Python

**Contexte** : Carapace formée de couches transparentes alternées d'indice fort et faible, d'épaisseur e. On ne considère que l'interférence entre les deux premiers rayons réfléchis. nfort = 1,7. Différence de chemin optique (incidence normale) : δ = 2·nfort·e − λ/2. Compatibilité : |x − xref|/u(x). Couleurs : 470 nm bleu ; 530 nm vert ; 590 nm jaune ; 750 nm rouge. On prend l'ordre k = 0. Figure 3 (scarabée vert) : 9 couches s'étendent sur d = 1,9 cm, et l'échelle de 1 µm mesure 2,6 cm. Programme Python : la ligne 8 tire aléatoirement d dans un intervalle (rd.uniform(a, b, Nsim), en cm) ; la ligne 11 calcule e en multipliant par 1 000 un résultat en µm ; sortie : u(e) = 2,557… nm et e_moyen = 75,48… nm. Figure 5, zone 2 : 9 couches sur 1,9 cm, avec une échelle de 1 µm mesurant 1,8 cm.

### Q1 (0,25 pt)
**Énoncé** : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.

**Corrigé** : δ = k·λ, k entier.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | δ = k·λ. |

Erreurs typiques : [C1] δ = (k + ½)·λ.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Montrer que e = (k + ½)·λ/(2·nfort).

**Corrigé** : 2·nfort·e − λ/2 = k·λ ⇒ 2·nfort·e = (k + ½)·λ ⇒ e = (k + ½)·λ/(2·nfort).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Égalité δ = k·λ avec l'expression de δ. |
| C2 | 0,25 | expression | Isolement correct de e. |

Erreurs typiques : [C2] Erreur de signe : (k − ½). ; [C1] Recopie le résultat sans calcul.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Déterminer l'épaisseur des couches pour λ = 530 nm (k = 0) et préciser la couleur apparente.

**Corrigé** : e = λ/(4·nfort) = 530/(4×1,7) ≈ 78 nm ; couleur verte.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | e ≈ 78 nm. |
| C2 | 0,25 | lecture | Couleur verte. |

Erreurs typiques : [C1] Oublie le ½ (e = 0). ; [C1] Calcule λ/(2nfort) = 156 nm.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : À partir de la figure 3, déterminer l'épaisseur moyenne e d'une couche en explicitant la méthode la plus précise.

**Corrigé** : On mesure plusieurs couches à la fois : 9 couches sur 1,9 cm. Échelle 1 µm ↔ 2,6 cm : e = (1,9/9)/2,6 µm ≈ 8,1×10^−2 µm = 81 nm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Mesurer plusieurs couches pour gagner en précision. |
| C2 | 0,25 | lecture | Utilisation de l'échelle (1 µm ↔ 2,6 cm). |
| C3 | 0,25 | calcul | e ≈ 81 nm. |

Erreurs typiques : [C1] Mesure une seule couche. ; [C2] Utilise l'échelle à l'envers.

Tolérances : 75 à 85 nm.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Indiquer une source d'incertitude dans la mesure de e.

**Corrigé** : Précision de la règle (graduation au mm), irrégularité des couches, difficulté à repérer le début et la fin d'une couche…

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Une source d'incertitude pertinente. |

Erreurs typiques : [C1] Cite « l'erreur humaine » sans précision. ; [C1] Cite la longueur d'onde de la lumière.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Compléter la ligne 8 du programme avec des valeurs appropriées en cm.

**Corrigé** : d_mes = rd.uniform(1.8, 2.0, Nsim) : d = 1,9 cm à ±0,1 cm près.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Intervalle centré sur 1,9 cm. |
| C2 | 0,25 | expression | Bornes cohérentes avec la précision de lecture (1,8 et 2,0). |

Erreurs typiques : [C2] Intervalle en µm ou en nm. ; [C1] Intervalle non centré (0 à 1,9).

Tolérances : 1,85–1,95 accepté.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Justifier la présence du nombre 1 000 à la ligne 11 du programme.

**Corrigé** : Le calcul donne e en µm ; 1 µm = 1 000 nm : conversion en nm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Conversion µm → nm (1 µm = 1 000 nm). |

Erreurs typiques : [C1] Dit que 1 000 est le nombre de simulations. ; [C1] Conversion cm → m.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Écrire le résultat de la mesure de e_moyen (u avec un chiffre significatif) et discuter la compatibilité avec la valeur de Q3.

**Corrigé** : u(e) = 3 nm ; e = 75 ± 3 nm. z = |75 − 78|/3 = 1 < 2 : compatible.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | e = 75 ± 3 nm. |
| C2 | 0,25 | conclusion | z ≈ 1 < 2 : compatible. |

Erreurs typiques : [C1] Recopie toutes les décimales du programme. ; [C2] Conclut incompatible car 75 ≠ 78.

- [ ] grille validée

### Q9 (1 pt)
**Énoncé** : Estimer la longueur d'onde des interférences constructives dans la zone 2 et proposer une hypothèse pour sa couleur. (Résolution de problème.)

**Corrigé** : Zone 2 : 9 couches sur 1,9 cm avec 1 µm ↔ 1,8 cm : e = (1,9/9)/1,8 ≈ 0,117 µm = 117 nm. k = 0 : λ = 4·nfort·e = 4×1,7×117 ≈ 8,0×10^2 nm : limite du rouge et de l'infrarouge, zone probablement rouge.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Mesure de plusieurs couches avec la bonne échelle. |
| C2 | 0,25 | calcul | e ≈ 1,2×10^2 nm. |
| C3 | 0,25 | expression | λ = 4·nfort·e. |
| C4 | 0,25 | conclusion | λ ≈ 800 nm : hypothèse rouge (ou proche de l'infrarouge). |

Erreurs typiques : [C1] Utilise l'échelle de la figure 3 (2,6 cm). ; [C3] λ = 2·nfort·e. ; [C4] Conclut bleu.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## La face cachée de la Lune (5 pts) — `la-face-cachee-de-la-lune`
*Labolycée — Bac 2025 Centres étrangers 1 J1, exercice 3* — physique, Gravitation ; ondes électromagnétiques ; nucléaire

**Contexte** : G = 6,67×10^−11 SI ; ML = 7,34×10^22 kg ; MT = 5,97×10^24 kg ; RL = 1,74×10^6 m ; dT-L = 384 400 km ; distance Terre–satellite relais Queqiao 2 : 449 600 km ; distance Queqiao 2–sonde Chang'e 6 : 65 000 km ; c = 3,00×10^8 m/s. Lune modélisée par un point L en orbite circulaire, référentiel géocentrique galiléen, interaction Terre–Lune seule. La Lune tourne sur elle-même en environ 28 jours. Bande UHF : 300 à 3 000 MHz ; micro-ondes : longueurs d'onde d'environ 1 mm à 1 m. Radon 222 (Rn, Z = 86) issu de U238 via le radium 226 (Ra, Z = 88). Demi-vies : U238 4,5 milliards d'années ; Ra226 1 600 ans ; Rn222 4 jours. Mesures de Chang'e 6 : activité du radon constante.

### Q1 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Schématiser la Terre, la Lune, le repère de Frenet et la force subie par la Lune.

**Corrigé** : Force dirigée de L vers T.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Schéma correct. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.

**Corrigé** : F(T/L) = G·MT·ML/dT-L² · uN.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Norme G·MT·ML/dT-L². |
| C2 | 0,25 | expression | Sens +uN. |

Erreurs typiques : [C1] Ajoute le rayon de la Lune à la distance. ; [C2] Écrit uT.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).

**Corrigé** : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | 2e loi de Newton et identification dans Frenet. |
| C2 | 0,25 | expression | v = √(G·MT/dT-L). |
| C3 | 0,25 | expression | T = 2π·dT-L/v, d'où l'expression demandée. |

Erreurs typiques : [C2] Fait apparaître ML dans la vitesse. ; [C3] Écrit T = v/(2πd).

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.

**Corrigé** : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | dT-L en mètres. |
| C2 | 0,25 | calcul | T ≈ 2,4×10^6 s ≈ 27,5 jours. |
| C3 | 0,25 | conclusion | Périodes égales : rotation synchrone, même face. |

Erreurs typiques : [C1] Distance laissée en km. ; [C3] Dit que la Lune ne tourne pas sur elle-même.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.

**Corrigé** : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | λ entre 0,10 m et 1,0 m. |
| C2 | 0,25 | conclusion | Domaine des micro-ondes. |

Erreurs typiques : [C1] Oublie la conversion MHz → Hz. ; [C2] Annonce l'infrarouge.

Tolérances : « Ondes radio » accepté s'il est cohérent avec le document.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.

**Corrigé** : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Trajet par le relais : somme des deux distances. |
| C2 | 0,25 | calcul | Δt ≈ 1,7 s, avec un commentaire. |

Erreurs typiques : [C1] Utilise la distance Terre–Lune seule (1,28 s). ; [C2] Distances en km sans conversion.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.

**Corrigé** : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Équation équilibrée avec He(4,2). |
| C2 | 0,25 | connaissance | Radioactivité α. |

Erreurs typiques : [C1] Particule émise e(0,−1). ; [C2] Répond β−.

- [ ] grille validée

### Q8 (0,25 pt)
**Énoncé** : Définir la demi-vie d'un noyau radioactif.

**Corrigé** : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Moitié des noyaux initiaux désintégrés. |

Erreurs typiques : [C1] « Moitié de la durée de vie ».

- [ ] grille validée

### Q9 (0,25 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Tracer l'allure de N = f(t) pour le radon 222 et y représenter la demi-vie.

**Corrigé** : Exponentielle décroissante, N0/2 à 4 jours.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Allure correcte. |

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.

**Corrigé** : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Demi-vie du radon comparable à une semaine. |
| C2 | 0,25 | raisonnement | Comparaison avec les demi-vies trop longues de Ra et U. |

Erreurs typiques : [C2] Ne compare pas aux autres noyaux. ; [C1] Dit qu'il faut une demi-vie très longue pour que le traceur dure.

- [ ] grille validée

## La lessive de cendre (4 pts) — `la-lessive-de-cendre`
*Labolycée — Bac 2026 Amérique du Nord J2, exercice 3* — chimie, Acide-base ; titrage

**Contexte** : Couples H2CO3/HCO3− ; HCO3−/CO3^2− ; H3O+/H2O ; H2O/HO−. M(K2CO3) = 138,0 g/mol ; Ke = 1,0×10^−14, pKe = 14,0. Solution S : m = 3,0 g de K2CO3 dissous dans 100,0 mL (K2CO3 → 2K+ + CO3^2−) ; pH(S) = 11,8. Titrage : solution S0 de lessive diluée 10 fois (S1) ; V1 = 10,0 mL de S1 titrés par HCl à cA = 5,00×10^−3 mol/L ; équation support CO3^2− + 2H3O+ → H2CO3 + 2H2O ; Veq = 17,0 mL. Étiquette d'une lessive commerciale (5 kg de linge) : eau dure → entre 6,0×10^−3 et 1,0×10^−2 mol d'espèces basiques, soit 50 à 150 mL de lessive commerciale. L'eau est dure.

### Q1 (0,25 pt)
**Énoncé** : Définir une espèce basique selon Brönsted.

**Corrigé** : Espèce capable de capter un (ou plusieurs) proton(s) H+.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Espèce capable de capter un proton H+. |

Erreurs typiques : [C1] « Espèce qui libère des ions HO− » (définition d'Arrhenius). ; [C1] « Espèce qui cède un proton ».

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Calculer la concentration en ions carbonate dans la solution S.

**Corrigé** : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | C = m/(M·V) ≈ 0,22 mol/L. |
| C2 | 0,25 | raisonnement | Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3. |

Erreurs typiques : [C1] V en mL (C = 2,2×10^−4 mol/L). ; [C2] Multiplie par 2 (confusion avec K+).

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Écrire l'équation de la réaction entre CO3^2− et H2O.

**Corrigé** : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | CO3^2− + H2O ⇄ HCO3− + HO−. |

Erreurs typiques : [C1] Produit H3O+ au lieu de HO−. ; [C1] Équation non équilibrée en charges.

Tolérances : Flèche simple acceptée.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : En déduire la concentration en ions HO− dans S (pH = 11,8).

**Corrigé** : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)). |
| C2 | 0,25 | calcul | ≈ 6,3×10^−3 mol/L. |

Erreurs typiques : [C1] Calcule [HO−] = 10^−11,8. ; [C2] Erreur de signe dans l'exposant.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.

**Corrigé** : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison : [HO−] ≪ C. |
| C2 | 0,25 | conclusion | Réaction non totale, donc base faible. |

Erreurs typiques : [C2] Conclut base forte car le pH est élevé. ; [C1] Pas de comparaison chiffrée.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Écrire les demi-équations acido-basiques et justifier l'équation support du titrage CO3^2− + 2H3O+ → H2CO3 + 2H2O.

**Corrigé** : CO3^2− + H+ = HCO3− ; HCO3− + H+ = H2CO3 ; H3O+ = H2O + H+. Deux étapes : CO3^2− + H3O+ → HCO3− + H2O puis HCO3− + H3O+ → H2CO3 + H2O ; leur somme donne l'équation support.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Demi-équations des couples du carbonate et de l'eau. |
| C2 | 0,25 | raisonnement | Combinaison justifiant l'équation globale. |

Erreurs typiques : [C1] Écrit les demi-équations avec des électrons. ; [C2] Recopie l'équation sans justification.

Tolérances : Utilisation du couple H3O+/H2O à la place de H2O/HO− acceptée (erreur de l'énoncé).

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Déterminer la concentration en ions carbonate de la lessive S0. (Résolution de problème.)

**Corrigé** : À l'équivalence : n(H3O+) versé = 2·n(CO3^2−) ⇒ c1 = cA·Veq/(2·V1) = 5,00×10^−3×17,0/(2×10,0) ≈ 4,25×10^−3 mol/L. Dilution par 10 : c0 = 4,25×10^−2 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence avec le facteur 2. |
| C2 | 0,25 | calcul | c1 ≈ 4,25×10^−3 mol/L. |
| C3 | 0,25 | raisonnement | Facteur de dilution : c0 = 10·c1 ≈ 4,25×10^−2 mol/L. |

Erreurs typiques : [C1] Oublie le facteur 2 (c1 = 8,5×10^−3). ; [C3] Oublie la dilution. ; [C1] Place le facteur 2 du mauvais côté.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Déterminer un encadrement du volume de lessive de cendre à utiliser pour une eau dure. Commenter.

**Corrigé** : 6,0×10^−3 ≤ n ≤ 1,0×10^−2 mol ; V = n/c0 ⇒ 0,14 L ≤ V ≤ 0,24 L. C'est plus que les 50 à 150 mL de lessive commerciale.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Intervalle de quantité pour une eau dure. |
| C2 | 0,25 | calcul | Entre 0,14 et 0,24 L. |
| C3 | 0,25 | conclusion | Comparaison avec la lessive commerciale (volume plus grand). |

Erreurs typiques : [C1] Utilise l'intervalle d'une eau très dure. ; [C2] Calcule V = n·c0. ; [C3] Pas de commentaire.

Tolérances : Cohérent avec c0 trouvée en Q7.

- [ ] grille validée

## La physique au service du vigneron (11 pts) — `la-physique-au-service-du-vigneron`
*Labolycée — Bac 2025 Métropole septembre J1, exercice 1* — physique, Circuit RC ; thermodynamique ; poussée d'Archimède

**Contexte** : Partie 1, capteur de niveau capacitif : une tige conductrice isolée trempe dans le jus conducteur et forme un condensateur plan. Montage de laboratoire : feuille d'aluminium de largeur ℓ = 41 cm, isolant d'épaisseur e = 80 µm, contact avec le liquide sur une hauteur h. SC = h·ℓ ; C = ε·SC/e. Circuit de charge : E = 5,0 V, R = 6,0×10^6 Ω, condensateur initialement déchargé, interrupteur basculé en position 2 à t = 0. Lectures : figure 5, uC atteint 0,63×E = 3,15 V à t ≈ 0,11 s ; figure 6, droite C(h) : C = 18 nF correspond à h = 12 cm. Partie 2 : θjus = 18 °C ; θext = 22 °C ; cuve V = 2 m³, S = 9 m² ; PF = 0,127·mjus (W, kg) ; ΦP = A·S·(θext − θjus), A = 12 W·m^−2·K^−1 ; ρjus = 1 090 kg/m³ ; CJ·Δθ = (ΦP + P + PF)·Δt. Partie 3, mustimètre : poussée d'Archimède πA = ρ·V·g ; m0 = 55 g ; tube large immergé V0 = 49 mL ; tube fin de section ST = 5×10^−5 m², hauteur immergée hT ; plage de mesure hT de 1 cm à 14 cm.

### Q1 (0,25 pt)
**Énoncé** : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.

**Corrigé** : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Le liquide constitue une armature, qui doit être conductrice. |

Erreurs typiques : [C1] Dit que le liquide doit être isolant pour séparer les armatures.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.

**Corrigé** : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | C = ε·h·ℓ/e. |
| C2 | 0,25 | conclusion | C augmente avec h. |

Erreurs typiques : [C2] Conclut que C diminue. ; [C1] Affirme sans utiliser la relation.

- [ ] grille validée

### Q3 (1 pt)
**Énoncé** : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).

**Corrigé** : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Loi des mailles uR + uC = E. |
| C2 | 0,25 | connaissance | Loi d'Ohm uR = R·i. |
| C3 | 0,25 | expression | i = C·duC/dt. |
| C4 | 0,25 | expression | Combinaison et forme finale. |

Erreurs typiques : [C1] Écrit uR = uC + E. ; [C3] Écrit i = C·uC.

- [ ] grille validée

### Q4 (1,25 pt)
**Énoncé** : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.

**Corrigé** : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Dérivée de uC et substitution dans l'équation. |
| C2 | 0,25 | raisonnement | Identification (égalité vraie pour tout t). |
| C3 | 0,25 | expression | τ = R·C. |
| C4 | 0,25 | expression | B = E. |
| C5 | 0,25 | raisonnement | Condition initiale uC(0) = 0 ⇒ A = −E. |

Erreurs typiques : [C5] Prend A = E (oubli de la condition initiale). ; [C3] τ = R/C. ; [C1] Dérivée sans le facteur −1/τ.

- [ ] grille validée

### Q5 (1,5 pt)
**Énoncé** : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)

**Corrigé** : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Démarche : τ (figure 5), puis C, puis h (figure 6). |
| C2 | 0,25 | connaissance | uC(τ) = 0,63·E ≈ 3,15 V. |
| C3 | 0,25 | lecture | τ ≈ 0,11 s. |
| C4 | 0,25 | calcul | C = τ/R ≈ 18 nF. |
| C5 | 0,25 | lecture | Lecture sur la figure 6. |
| C6 | 0,25 | conclusion | htest ≈ 12 cm. |

Erreurs typiques : [C2] Utilise 37 % de E (méthode de la décharge). ; [C4] Calcule C = R·τ. ; [C6] Résultat sans unité.

Tolérances : τ entre 0,10 et 0,12 s ; h entre 11 et 13 cm. ; Démarche partielle valorisée.

Méthodes alternatives : Méthode de la tangente à l'origine pour τ.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).

**Corrigé** : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Transfert du chaud vers le froid. |
| C2 | 0,25 | conclusion | De l'air extérieur vers le jus. |

Erreurs typiques : [C2] Du jus vers l'extérieur. ; [C1] Pas de justification.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Calculer le flux thermique ΦP à travers les parois.

**Corrigé** : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ΦP ≈ 432 W. |
| C2 | 0,25 | unite | Unité W. |

Erreurs typiques : [C1] Utilise des températures en K pour l'une seulement. ; [C1] Oublie la surface S.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.

**Corrigé** : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | mjus = ρ·V = 2 180 kg. |
| C2 | 0,25 | calcul | PF ≈ 277 W. |

Erreurs typiques : [C1] Prend mjus = 2 kg. ; [C2] Divise par 0,127.

- [ ] grille validée

### Q9 (1,25 pt)
**Énoncé** : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.

**Corrigé** : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Température constante ⇒ Δθ = 0. |
| C2 | 0,25 | expression | P = −ΦP − PF. |
| C3 | 0,25 | calcul | P ≈ −7×10^2 W. |
| C4 | 0,25 | unite | Unité et chiffres significatifs. |
| C5 | 0,25 | conclusion | Interprétation du signe : l'échangeur refroidit le jus. |

Erreurs typiques : [C2] P = ΦP + PF (signe positif, l'échangeur « chauffe »). ; [C5] Aucune interprétation du signe. ; [C2] P = ΦP − PF.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.

**Corrigé** : Son poids et la poussée d'Archimède exercée par le jus.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Poids. |
| C2 | 0,25 | connaissance | Poussée d'Archimède. |

Erreurs typiques : [C2] Cite une « force de flottaison » et une réaction du support. ; [C2] Cite des frottements.

- [ ] grille validée

### Q11 (1,25 pt)
**Énoncé** : Montrer que hT = m0/(ρjus·ST) − V0/ST.

**Corrigé** : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Principe d'inertie : P = πA. |
| C2 | 0,25 | expression | m0 = ρjus·V. |
| C3 | 0,25 | raisonnement | Volume immergé V = V0 + ST·hT. |
| C4 | 0,25 | expression | Développement correct. |
| C5 | 0,25 | expression | Expression finale de hT. |

Erreurs typiques : [C3] Oublie le volume V0 du tube large. ; [C1] Écrit P > πA. ; [C5] Erreur de signe sur le terme V0/ST.

- [ ] grille validée

### Q12 (0,5 pt)
**Énoncé** : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.

**Corrigé** : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Utilisation de l'expression de hT (ρjus au dénominateur). |
| C2 | 0,25 | conclusion | hT augmente : le mustimètre s'enfonce. |

Erreurs typiques : [C1] Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule. ; [C2] Conclut que hT diminue.

Tolérances : Argument par la poussée d'Archimède (il faut plus de volume immergé) accepté.

- [ ] grille validée

### Q13 (0,75 pt)
**Énoncé** : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).

**Corrigé** : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | ρmin ↔ hT maximale = 14 cm. |
| C2 | 0,25 | unite | Conversions (g → kg, mL → m³, cm → m). |
| C3 | 0,25 | calcul | ρmin ≈ 9,8×10^2 kg/m³. |

Erreurs typiques : [C1] Utilise hT = 1 cm. ; [C2] Mélange mL et m³.

- [ ] grille validée

### Q14 (0,75 pt)
**Énoncé** : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).

**Corrigé** : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | ρjus < ρmin. |
| C2 | 0,25 | raisonnement | hT > 14 cm : le mustimètre s'enfonce complètement. |
| C3 | 0,25 | conclusion | Lecture des graduations impossible. |

Erreurs typiques : [C2] Dit que le mustimètre remonte. ; [C3] Ne conclut pas sur l'impossibilité de la mesure.

- [ ] grille validée

## La physique s'invite sur un terrain de rugby (6 pts) — `la-physique-s-invite-sur-un-terrain-de-rugby`
*Labolycée — Bac 2025 Nouvelle-Calédonie J2, exercice 2* — physique, Mouvement dans un champ de pesanteur ; énergie ; Python

**Contexte** : Chandelle au rugby : ballon assimilé à un point G, référentiel terrestre galiléen, axes (Ox, Oz) avec Oz vers le haut, frottements négligés. g = 9,81 m/s² ; v0 = 20,5 m/s (l'énoncé écrit km/h par erreur ; le corrigé utilise m/s) ; h = 90 cm ; α = 70°. Le joueur récupère le ballon à t = 3,82 s. Julien Marchand sprinte à 25,7 km/h en moyenne. Programme Python : ligne 8, m = 0.440 (kg) ; ligne 9, g = 9.81 ; ligne 26, … = (vx**2 + vz**2)**(1/2) ; ligne 27, … = 0.5 * m * v**2 ; lignes 28 (Ep) et 29 (Em) à compléter, avec Ep = 0 si z = 0. Figure 3 : courbe 1 constante ; courbe 2 faible au départ, maximale au sommet ; courbe 3 élevée au départ, minimale au sommet. Le ballon est récupéré à 2,90 m d'altitude.

### Q1 (0,5 pt)
**Énoncé** : En précisant la loi utilisée, exprimer ax(t) et az(t).

**Corrigé** : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | 2e loi de Newton citée et appliquée (poids seul). |
| C2 | 0,25 | expression | ax = 0 ; az = −g. |

Erreurs typiques : [C2] az = +g. ; [C1] Loi non citée.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.

**Corrigé** : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Primitivation de a avec les conditions initiales sur v. |
| C2 | 0,25 | expression | Primitivation de v. |
| C3 | 0,25 | raisonnement | Conditions initiales x(0) = 0, z(0) = h. |

Erreurs typiques : [C1] Inverse cos et sin. ; [C3] z(0) = 0.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.

**Corrigé** : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0). |
| C2 | 0,25 | calcul | z ≈ 0 (quelques cm), calculatrice en degrés. |

Erreurs typiques : [C2] Calculatrice en radians. ; [C1] Calcule x(3,97) au lieu de z.

Méthodes alternatives : Résoudre l'équation du second degré z(t) = 0.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).

**Corrigé** : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | z ≈ 2,9 m. |
| C2 | 0,25 | unite | h converti en m (0,90) et unité. |

Erreurs typiques : [C2] h = 90. ; [C1] Oublie le terme h.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.

**Corrigé** : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparer à la vitesse horizontale du ballon. |
| C2 | 0,25 | calcul | vx ≈ 7,0 m/s ≈ 25 km/h. |
| C3 | 0,25 | conclusion | Conclusion cohérente (il réussit). |

Erreurs typiques : [C1] Compare à v0. ; [C2] Oublie de convertir en km/h.

Tolérances : Méthode par la distance horizontale x(3,82) parcourue en 3,82 s acceptée.

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : Relever dans le code la masse du ballon.

**Corrigé** : m = 0,440 kg.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | m = 0,440 kg. |

Erreurs typiques : [C1] Répond 9,81.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Identifier les grandeurs calculées aux lignes 26 et 27.

**Corrigé** : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Ligne 26 : norme de la vitesse. |
| C2 | 0,25 | lecture | Ligne 27 : énergie cinétique. |

Erreurs typiques : [C1] Ligne 26 : « accélération ». ; [C2] Ligne 27 : énergie mécanique.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Compléter les lignes 27, 28 et 29 du programme.

**Corrigé** : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Ec = 0.5*m*v**2. |
| C2 | 0,25 | expression | Ep = m*g*z. |
| C3 | 0,25 | expression | Em = Ec + Ep. |

Erreurs typiques : [C2] Ep = m*g*h (h constant). ; [C3] Em = Ec − Ep.

Tolérances : Petites erreurs de syntaxe tolérées.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.

**Corrigé** : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Courbe 1 = Em (constante). |
| C2 | 0,25 | raisonnement | Courbe 2 = Ep, courbe 3 = Ec, justifiées. |

Erreurs typiques : [C2] Inverse Ep et Ec. ; [C1] Attribue sans justifier.

- [ ] grille validée

### Q10 (0,25 pt)
**Énoncé** : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.

**Corrigé** : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Em constante, donc frottements non pris en compte. |

Erreurs typiques : [C1] Dit que les frottements sont pris en compte car Ec varie.

- [ ] grille validée

### Q11 (0,75 pt)
**Énoncé** : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)

**Corrigé** : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Conservation de l'énergie mécanique entre les deux états. |
| C2 | 0,25 | expression | v = √(v0² + 2g(h0 − h)). |
| C3 | 0,25 | calcul | v ≈ 19,5 m/s ≈ 70 km/h. |

Erreurs typiques : [C2] Signe de (h0 − h) inversé (v > v0). ; [C3] Oublie la conversion en km/h.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## La viscosité du glycérol (6 pts) — `la-viscosite-du-glycerol`
*Labolycée — Bac 2025 Centres étrangers 1 J2, exercice 3* — physique, 2e loi de Newton ; incertitudes

**Contexte** : Bille métallique de masse m et de rayon R lâchée sans vitesse initiale dans un fluide ; axe Oz vertical vers le bas. Forces : poids P ; poussée d'Archimède A, verticale vers le haut, A = ρF·VF·g ; frottement F, vertical vers le haut, F = k·v. Référentiel terrestre galiléen. Solution admise : v = vlim·(1 − e^(−t/τ)), τ = m/k. Autre expression : k = 6π·η·R. Données : m = 3,30×10^−5 kg ; Vbille = 4,19×10^−9 m³ ; R = 1,00×10^−3 m ; ρglycérol = 1 260 kg/m³ ; g = 9,81 m/s² ; L = 5,0×10^−1 m ; expérience 1 : Δt = 50,9 s. Document 3 (η en kg·m^−1·s^−1) : 1,47 ; 1,50 ; 1,48 ; 1,45 ; 1,52 ; 1,46. u(moyenne) = σn−1/√N ; σn−1 = 2,6×10^−2 ; ηref = 1,49 ; compatibilité : |X − Xref|/u(X).

### Q1 (0,5 pt)
**Énoncé** : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.

**Corrigé** : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système et référentiel galiléen précisés. |
| C2 | 0,25 | expression | P + A + F = m·a (vecteurs). |

Erreurs typiques : [C2] Écrit P − A − F = m·a sans vecteurs ni projection. ; [C1] Système et référentiel non précisés.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.

**Corrigé** : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Projection sur Oz orienté vers le bas. |
| C2 | 0,25 | expression | Signes corrects : P positif, A et F négatifs. |
| C3 | 0,25 | expression | az = dv/dt, d'où l'équation (1). |

Erreurs typiques : [C2] Poussée d'Archimède comptée positivement. ; [C3] Ne justifie pas az = dv/dt.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.

**Corrigé** : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Mouvement rectiligne uniforme. |
| C2 | 0,25 | raisonnement | a = 0. |

Erreurs typiques : [C1] Annonce un mouvement uniformément accéléré. ; [C2] Dit que a = g.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : À l'aide de l'équation (1), exprimer k quand v = vlim.

**Corrigé** : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | dv/dt = 0 en régime permanent. |
| C2 | 0,25 | expression | k = g(m − ρF·VF)/vlim. |

Erreurs typiques : [C2] k = g(m + ρF·VF)/vlim. ; [C2] k = vlim/(g(m − ρF·VF)).

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Déterminer l'unité de k par une analyse des unités.

**Corrigé** : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4). |
| C2 | 0,25 | unite | kg·s^−1 (ou N·s·m^−1). |

Erreurs typiques : [C2] Trouve kg·m·s^−1. ; [C1] Donne l'unité sans démarche.

Méthodes alternatives : À partir de F = k·v : N/(m·s^−1) = kg·s^−1.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).

**Corrigé** : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Égalité des deux expressions de k. |
| C2 | 0,25 | expression | Isolement correct de η. |

Erreurs typiques : [C2] Place 6πR au numérateur.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).

**Corrigé** : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Mouvement uniforme entre les graduations, donc v = L/Δt. |
| C2 | 0,25 | calcul | ≈ 9,82×10^−3 m/s. |

Erreurs typiques : [C2] Calcule Δt/L. ; [C1] Ne justifie pas l'emploi de L/Δt.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Calculer la viscosité du glycérol avec les données de l'expérience n°1.

**Corrigé** : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | VF = Vbille. |
| C2 | 0,25 | calcul | η ≈ 1,47. |
| C3 | 0,25 | unite | Unité kg·m^−1·s^−1. |

Erreurs typiques : [C2] Oublie le terme de poussée d'Archimède (η ≈ 1,78). ; [C2] Oublie le facteur π.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).

**Corrigé** : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Moyenne ≈ 1,48. |
| C2 | 0,25 | calcul | u = σ/√N ≈ 0,011. |
| C3 | 0,25 | unite | Écriture du résultat avec incertitude (1 chiffre significatif) et unité. |

Erreurs typiques : [C2] Divise par N au lieu de √N. ; [C3] Garde 5 décimales sur l'incertitude.

Tolérances : u = 0,01 ou 0,02 accepté.

- [ ] grille validée

### Q10 (0,75 pt)
**Énoncé** : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).

**Corrigé** : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011). |
| C2 | 0,25 | raisonnement | Comparaison au seuil (2). |
| C3 | 0,25 | conclusion | Mesures fiables / compatibles. |

Erreurs typiques : [C2] Compare l'écart brut 0,01 sans tenir compte de l'incertitude. ; [C3] Conclut « non fiable » car η̄ ≠ ηref.

- [ ] grille validée

## La Wemba-mania (lancer franc) (5 pts) — `la-wemba-mania`
*Labolycée — Bac 2026 Amérique du Nord J1, exercice 3* — physique, Mouvement dans un champ de pesanteur uniforme

**Contexte** : Lancer franc de Victor Wembanyama ; ligne de lancer franc à 4,2 m du centre du panier. Ballon soumis uniquement à son poids, référentiel terrestre galiléen. Données : g = 9,81 m/s² ; diamètre du ballon d = 25 cm ; diamètre du panier D = 0,45 m ; hauteur du cerceau h = 3,05 m. À t = 0, le ballon quitte la main en G0 (x0 = 0 ; y0 = h = 3,05 m). Lectures : figure 2, x(t) est une droite passant par l'origine modélisée par x = 4,0·t ; figure 3, vy(t) est une droite décroissante d'ordonnée à l'origine vy0 = 5,0 m/s. Le joueur lâche le ballon à la verticale de la ligne de lancer franc.

### Q1 (0,5 pt)
**Énoncé** : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.

**Corrigé** : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | x(t) linéaire / droite sur la figure 2, donc vx constante. |
| C2 | 0,25 | conclusion | Mouvement rectiligne uniforme selon Ox. |

Erreurs typiques : [C2] Conclut à un mouvement uniformément accéléré. ; [C1] Affirme « uniforme » sans justification.

Tolérances : Justification par l'absence de force horizontale (ax = 0) acceptée.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Déterminer, à l'aide de la figure 2, la valeur de vx.

**Corrigé** : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | vx = dx/dt = coefficient directeur de la droite. |
| C2 | 0,25 | calcul | vx = 4,0 m/s avec unité. |

Erreurs typiques : [C2] Unité absente ou en m. ; [C1] Lit une valeur de x au lieu de la pente.

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Déterminer, à l'aide de la figure 3, la valeur de vy0.

**Corrigé** : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | vy0 = 5,0 m/s (lecture à t = 0). |

Erreurs typiques : [C1] Donne la pente (−9,8) au lieu de l'ordonnée à l'origine.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.

**Corrigé** : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | v0 = √(vx² + vy0²) ≈ 6,4 m/s. |
| C2 | 0,25 | expression | Relation trigonométrique correcte pour α. |
| C3 | 0,25 | calcul | α ≈ 51° (calculatrice en degrés). |

Erreurs typiques : [C1] Additionne les composantes : v0 = 9,0 m/s. ; [C3] Calculatrice en radians (α ≈ 0,90). ; [C2] Utilise tan α = vx/vy0 (angle complémentaire, 39°).

Méthodes alternatives : tan α = vy0/vx = 1,25 ⇒ α ≈ 51°.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.

**Corrigé** : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système, référentiel galiléen et bilan des forces (poids seul). |
| C2 | 0,25 | expression | 2e loi de Newton : a = g. |
| C3 | 0,25 | expression | Projection : ax = 0 et ay = −g. |

Erreurs typiques : [C3] Écrit ay = +g (orientation de l'axe ignorée). ; [C1] Ajoute une force de poussée « du lancer ».

- [ ] grille validée

### Q6 (1 pt)
**Énoncé** : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.

**Corrigé** : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Primitivation de a pour obtenir v(t). |
| C2 | 0,25 | raisonnement | Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0). |
| C3 | 0,25 | expression | Primitivation de v pour obtenir x(t), y(t). |
| C4 | 0,25 | raisonnement | Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9. |

Erreurs typiques : [C2] Oublie les constantes d'intégration. ; [C4] Écrit −g·t² au lieu de −½·g·t². ; [C4] Prend y0 = 0.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.

**Corrigé** : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Élimination du temps : t = x/4,0. |
| C2 | 0,25 | calcul | Substitution et coefficients −0,31 et 1,3 retrouvés. |

Erreurs typiques : [C2] Oublie de mettre 4,0 au carré : −1,2x². ; [C1] Remplace x par t sans justification.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)

**Corrigé** : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m). |
| C2 | 0,25 | calcul | y ≈ 3,04 m (ou x ≈ 4,19 m). |
| C3 | 0,25 | conclusion | Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi. |

Erreurs typiques : [C1] Cherche la hauteur maximale de la trajectoire à la place. ; [C3] Conclut sans tenir compte des diamètres du ballon et du panier. ; [C2] Erreur de calcul : oublie le carré de 4,2.

Tolérances : Démarche partielle valorisée.

Méthodes alternatives : Résoudre −0,31x² + 1,3x = 0 ⇒ x = 1,3/0,31 ≈ 4,19 m.

- [ ] grille validée

## La yaourtière (5,5 pts) — `la-yaourtiere`
*Labolycée — Bac 2026 Métropole J2, exercice 2* — physique, Thermodynamique

**Contexte** : Système {S} : yaourtière avec 7 pots (700 mL de lait, 2 g de ferments). Chauffage de 8 h : étape A (de 20 °C à 43 °C, durée ΔtA) puis étape B (maintien à 43 °C). Données : 1 kWh = 3 600 kJ ; PA = 150 W ; PB = 20 W ; C = 4,0×10^3 J/K ; θfab = 43 °C ; θamb = 20 °C ; 85 % de l'énergie électrique est transférée au système pendant A. Coûts : 1 kWh = 0,20 € ; 1 L de lait = 1,05 € ; 2 g de ferments = 0,64 € ; 1 yaourt du commerce = 0,35 €. Partie 2 : pot {P} placé au réfrigérateur. Φ = h·S·(θ − θréfri) avec h = 10 W·m^−2·K^−1, S = 0,019 m² ; m = 0,19 kg ; θréfri = 4,0 °C ; θ0 = 30 °C ; cY = 2,5×10^3 J·kg^−1·K^−1. Modèle : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec τ = m·cY/(h·S).

### Q1 (0,5 pt)
**Énoncé** : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.

**Corrigé** : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ. |
| C2 | 0,25 | calcul | Q = 4,0×10^3×23 = 9,2×10^4 J. |

Erreurs typiques : [C2] Convertit seulement une des températures en kelvins (Δθ faux). ; [C1] Utilise Q = m·c·Δθ avec la masse de lait seule.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.

**Corrigé** : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | ΔtA = Q/(0,85·PA). |
| C2 | 0,25 | calcul | ΔtA ≈ 7,2×10^2 s ≈ 12 min. |
| C3 | 0,25 | conclusion | ΔtB = 8 h − ΔtA ≈ 7 h 48 min. |

Erreurs typiques : [C1] Divise par PA sans le facteur 0,85, ou multiplie par 0,85. ; [C3] Erreur de conversion secondes → minutes.

- [ ] grille validée

### Q3 (1 pt)
**Énoncé** : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.

**Corrigé** : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Coût des ingrédients (lait 0,74 € + ferments 0,64 €). |
| C2 | 0,25 | calcul | Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh. |
| C3 | 0,25 | calcul | Coût par yaourt ≈ 0,20 € (division par 7). |
| C4 | 0,25 | conclusion | Comparaison avec 0,35 € : argument vérifié. |

Erreurs typiques : [C2] Oublie la conversion J → kWh (coût électrique énorme). ; [C3] Oublie de diviser par 7. ; [C2] Néglige l'étape B ou l'étape A.

Tolérances : Estimation entre 0,19 et 0,21 €. ; Négliger l'électricité en le justifiant est partiellement accepté.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.

**Corrigé** : Conduction, convection, rayonnement.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Conduction, convection et rayonnement (les trois). |

Erreurs typiques : [C1] Cite « évaporation » à la place du rayonnement. ; [C1] N'en cite que deux.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.

**Corrigé** : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Φ0 ≈ 4,9 W. |
| C2 | 0,25 | unite | Unité W. |
| C3 | 0,25 | raisonnement | Le flux diminue car l'écart de température diminue. |

Erreurs typiques : [C1] Utilise θ0 = 43 °C. ; [C3] Affirme que le flux reste constant.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.

**Corrigé** : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | θfinale = 4,0 °C (équilibre thermique). |
| C2 | 0,25 | expression | ΔU = m·cY·(θf − θ0). |
| C3 | 0,25 | calcul | ≈ −12 kJ, interprété comme une perte. |

Erreurs typiques : [C1] Annonce 0 °C. ; [C3] Signe non interprété ou résultat positif présenté comme un gain.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.

**Corrigé** : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Δt0 = Q/Φ0. |
| C2 | 0,25 | calcul | Δt0 ≈ 2,4×10^3 s (≈ 40 min). |

Erreurs typiques : [C1] Δt0 = Q·Φ0. ; [C2] Oublie de convertir kJ en J.

Tolérances : Cohérent avec la valeur de Φ0 trouvée en Q5.

- [ ] grille validée

### Q8 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Tracer l'allure de θ(t) et faire apparaître une méthode graphique de détermination de τ.

**Corrigé** : Décroissance exponentielle de 30 °C vers l'asymptote 4 °C ; la tangente à l'origine coupe l'asymptote en t = τ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Allure et méthode de la tangente. |

- [ ] grille validée

### Q9 (0,25 pt)
**Énoncé** : Comparer τ à Δt0. Commenter.

**Corrigé** : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | conclusion | τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant). |

Erreurs typiques : [C1] Calcule τ = h·S/(m·cY). ; [C1] Compare sans commenter.

- [ ] grille validée

## Le cyclotron Arronax (11 pts) — `le-cyclotron-arronax`
*Labolycée — Bac 2026 Centres étrangers 1 J2, exercice 1* — physique, Mouvement dans un champ électrique uniforme ; nucléaire

**Contexte** : Cyclotron : ions H− accélérés entre deux plaques (zone accélératrice), émis en O sans vitesse initiale, axe Ox orienté dans le sens du mouvement. Données : m = 1,67×10^−27 kg ; q = −e = −1,6×10^−19 C ; d = 5,0 mm ; U = 65 kV ; E = U/d ; 1 eV = 1,60×10^−19 J ; g = 9,81 N/kg. À chaque passage entre les plaques, gain d'énergie cinétique 1,0×10^−14 J ; deux passages par tour ; énergie cinétique de sortie 70 MeV. Partie 2 : O (Z = 8), F (Z = 9) ; E = h·c/λ, h = 6,63×10^−34 J·s ; protons H(1,1) sur cible d'oxygène 18, avec production d'un neutron. Le fluor 18 se désintègre par radioactivité β+, photons d'énergie moyenne 511 keV ; domaine gamma pour λ < 10^−11 m environ. Examen : injection, 1 h d'attente, 30 min de clichés, sortie à 2 h. dN/dt = −λN ; t1/2 = ln2/λ. Lectures graphiques : t1/2 ≈ 6 500 s ; à t = 5 400 s, il reste 57 % des noyaux.

### Q1 (0,75 pt)
**Énoncé** : Montrer que le poids de l'ion H− est négligeable devant la force électrique.

**Corrigé** : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | P = m·g et Fe = e·U/d. |
| C2 | 0,25 | calcul | Rapport Fe/P ≈ 10^14 (conversions kV et mm). |
| C3 | 0,25 | conclusion | Conclusion : poids négligeable. |

Erreurs typiques : [C2] Oublie de convertir d en m et U en V. ; [C1] Écrit Fe = e·U·d.

Tolérances : Comparer les valeurs (P ≈ 1,6×10^−26 N, Fe ≈ 2,1×10^−12 N) est accepté.

- [ ] grille validée

### Q2 (0,75 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Reproduire la figure 2 et représenter Fe et E.

**Corrigé** : Fe dans le sens du mouvement (vers la droite), E de sens opposé car q < 0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,75 | raisonnement | Fe vers la droite, E vers la gauche. |

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.

**Corrigé** : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système, référentiel, 2e loi de Newton avec Fe seule. |
| C2 | 0,25 | expression | m·a = q·E avec q = −e et E orienté selon −i. |
| C3 | 0,25 | expression | ax = e·U/(m·d) (signe positif). |

Erreurs typiques : [C3] Obtient ax = −e·U/(m·d) (signes mal gérés). ; [C1] Inclut le poids dans le bilan sans le négliger.

- [ ] grille validée

### Q4 (1 pt)
**Énoncé** : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².

**Corrigé** : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Primitivation de ax. |
| C2 | 0,25 | raisonnement | Condition initiale vx(0) = 0. |
| C3 | 0,25 | expression | Primitivation de vx. |
| C4 | 0,25 | raisonnement | Condition initiale x(0) = 0. |

Erreurs typiques : [C2] Ignore les constantes d'intégration. ; [C3] Oublie le facteur ½.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).

**Corrigé** : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Détermination de tS tel que x(tS) = d. |
| C2 | 0,25 | expression | vsortie = √(2eU/m). |
| C3 | 0,25 | calcul | vsortie ≈ 3,5×10^6 m/s. |

Erreurs typiques : [C3] Oublie la racine (≈ 1,2×10^13). ; [C1] Prend tS = d/v sans justification.

Méthodes alternatives : Théorème de l'énergie cinétique : ½mv² = eU.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.

**Corrigé** : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Ec = ½·m·v². |
| C2 | 0,25 | calcul | Valeur ≈ 1,0×10^−14 J. |

Erreurs typiques : [C1] Ec = m·v² (oubli du ½). ; [C2] Oublie le carré de v.

Méthodes alternatives : Ec = e·U = 1,6×10^−19×65×10^3.

- [ ] grille validée

### Q7 (1 pt)
**Énoncé** : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)

**Corrigé** : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | Conversion 70 MeV → J. |
| C2 | 0,25 | raisonnement | Nombre de passages = Ec,S / Ec par passage. |
| C3 | 0,25 | raisonnement | Deux passages par tour. |
| C4 | 0,25 | calcul | N = 560 tours. |

Erreurs typiques : [C3] Oublie les deux passages par tour (1 120 tours). ; [C1] Oublie le facteur 10^6 du MeV.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).

**Corrigé** : H(1,1) + O(18,8) → F(18,9) + n(1,0).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Réactifs et produits corrects. |
| C2 | 0,25 | equation | Conservation de A et Z vérifiée. |

Erreurs typiques : [C2] Écrit F(19,9). ; [C1] Oublie le neutron.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.

**Corrigé** : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Positon, symbole e(0,+1). |
| C2 | 0,25 | equation | Noyau fils O(18,8). |
| C3 | 0,25 | equation | Équation équilibrée (A et Z). |

Erreurs typiques : [C1] Électron e(0,−1). ; [C2] Noyau fils Ne(18,10).

- [ ] grille validée

### Q10 (1 pt)
**Énoncé** : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.

**Corrigé** : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | λ = h·c/E avec conversion keV → J. |
| C2 | 0,25 | calcul | λ ≈ 2,4×10^−12 m. |
| C3 | 0,25 | conclusion | Domaine gamma, d'où la gamma-caméra. |
| C4 | 0,25 | unite | Unité (m ou pm) et chiffres significatifs cohérents. |

Erreurs typiques : [C1] Oublie le facteur 10^3 du keV. ; [C3] Annonce le domaine des rayons X ou UV.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.

**Corrigé** : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Dérivée correcte. |
| C2 | 0,25 | raisonnement | On retrouve l'équation différentielle. |

Erreurs typiques : [C1] Dérivée sans le facteur −λ.

- [ ] grille validée

### Q12 (0,75 pt)
**Énoncé** : Définir puis déterminer graphiquement t1/2 du fluor 18.

**Corrigé** : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition du temps de demi-vie. |
| C2 | 0,25 | lecture | Méthode : lecture de l'abscisse pour N/N0 = 50 %. |
| C3 | 0,25 | lecture | t1/2 ≈ 6 500 s. |

Erreurs typiques : [C2] Lit l'abscisse pour 37 % (confusion avec τ). ; [C1] « Moitié du temps de vie ».

Tolérances : 6 300 à 6 700 s.

- [ ] grille validée

### Q13 (0,5 pt)
**Énoncé** : Calculer la constante radioactive λ du fluor 18.

**Corrigé** : λ = ln2/t1/2 = ln2/6 500 ≈ 1,07×10^−4 s^−1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | λ ≈ 1,1×10^−4. |
| C2 | 0,25 | unite | Unité s^−1. |

Erreurs typiques : [C1] λ = t1/2/ln2. ; [C2] Unité en s.

Tolérances : Cohérent avec la valeur de t1/2 lue.

- [ ] grille validée

### Q14 (0,5 pt)
**Énoncé** : Déterminer le pourcentage de traceur restant après l'analyse des clichés.

**Corrigé** : Durée écoulée : 1 h + 30 min = 5 400 s. Lecture : ≈ 57 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Durée de 1 h 30 = 5 400 s. |
| C2 | 0,25 | lecture | ≈ 57 % (lecture ou calcul e^(−λt)). |

Erreurs typiques : [C1] Prend 2 h (sortie du patient). ; [C1] Prend seulement 30 min.

Tolérances : 55 à 59 %.

Méthodes alternatives : Calcul : e^(−1,07×10^−4×5400) ≈ 0,56.

- [ ] grille validée

### Q15 (1 pt)
**Énoncé** : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.

**Corrigé** : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Condition N/N0 < 0,01. |
| C2 | 0,25 | expression | t = −ln(0,01)/λ. |
| C3 | 0,25 | calcul | t ≈ 4,3×10^4 s ≈ 12 h. |
| C4 | 0,25 | conclusion | Commentaire sur la courte durée / faible exposition. |

Erreurs typiques : [C2] t = ln(0,01)/λ (durée négative). ; [C1] Utilise 1 au lieu de 0,01. ; [C4] Pas de commentaire.

Méthodes alternatives : Raisonnement en demi-vies : 2^−7 ≈ 0,8 % ⇒ environ 7 t1/2 ≈ 12,6 h.

- [ ] grille validée

## Le gallate de propyle (4 pts) — `le-gallate-de-propyle`
*Labolycée — Bac 2024 Amérique du Nord J1, exercice 3* — chimie, Synthèse organique ; mécanisme ; stœchiométrie

**Contexte** : Synthèse du gallate de propyle (E310) à partir d'acide gallique et de propan-1-ol, en présence d'ions H+ (indiqués au-dessus de la flèche). Le groupe carboxyle de l'acide gallique devient un groupe ester. Mécanisme en 5 étapes : l'espèce A, formée à l'étape 4, est consommée à une étape suivante. Teneur maximale autorisée : 200 mg par kg d'aliment. M(acide gallique) = 170,1 g/mol ; M(gallate de propyle) = 212,2 g/mol ; ρ(huile d'olive) = 0,91 kg/L ; propan-1-ol en excès ; rendement 60 % ; stœchiométrie 1:1.

### Q1 (0,5 pt)
**Énoncé** : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.

**Corrigé** : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Carboxyle → acide carboxylique. |
| C2 | 0,25 | connaissance | Ester → ester. |

Erreurs typiques : [C1] Cite les groupes hydroxyle du cycle (non modifiés). ; [C2] Nomme la famille « éther ».

- [ ] grille validée

### Q2 (0,75 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter les flèches courbes de l'étape 3.

**Corrigé** : Sur l'annexe.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,75 | raisonnement | Flèches correctes. |

- [ ] grille validée

### Q3 (0,75 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter le schéma de Lewis de A ; justifier qu'il s'agit d'un intermédiaire réactionnel.

**Corrigé** : Schéma de Lewis ; A est formé puis consommé.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,75 | connaissance | Schéma et justification. |

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Indiquer le rôle des ions H+ lors de la transformation.

**Corrigé** : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Catalyseur. |
| C2 | 0,25 | raisonnement | Justification : absent du bilan / accélère la réaction. |

Erreurs typiques : [C1] Le présente comme un réactif. ; [C2] Dit qu'il augmente le rendement.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Indiquer l'intérêt d'introduire le propan-1-ol en excès.

**Corrigé** : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Augmenter le rendement. |

Erreurs typiques : [C1] Dit que l'excès accélère la réaction (seule justification).

- [ ] grille validée

### Q6 (1 pt)
**Énoncé** : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)

**Corrigé** : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | m(huile) = 455 kg et m(gallate) = 91 g. |
| C2 | 0,25 | calcul | n(gallate) ≈ 0,43 mol. |
| C3 | 0,25 | raisonnement | Prise en compte du rendement : division par 0,60. |
| C4 | 0,25 | calcul | m(acide gallique) ≈ 120 g, avec un commentaire. |

Erreurs typiques : [C3] Multiplie par 0,60 au lieu de diviser. ; [C1] Oublie la masse volumique (500 kg).

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Le kéfir de fruit (9 pts) — `le-kefir-de-fruit`
*Labolycée — Bac 2026 Métropole J2, exercice 1* — chimie, Titrage conductimétrique ; cinétique ; spectroscopie IR ; extraction

**Contexte** : Titrage conductimétrique de V1 = 250,0 mL d'eau du robinet par le nitrate d'argent C = 1,00×10^−2 mol/L : Ag+ + Cl− → AgCl(s). M(Cl) = 35,5 g/mol ; λ(Cl−) = 7,6 ; λ(NO3−) = 7,1 ; λ(Ag+) = 6,2 mS·m²/mol. Programme Python : ligne 4 « V1 = … » (volume titré en mL), ligne 5 « C = … » (mol/L), ligne 7 « VE = … », lignes 11 et 13 déjà écrites sur le modèle [valeur pour V = 0, V = VE, V = Vmax] ; ligne 15 « nproduit = [ … ] » (AgCl formé), volumes en mL convertis par 0.001. Figure 2 : σ diminue légèrement puis augmente ; les deux droites se coupent à VE = 10,8 mL. Teneur maximale en chlorure pour la fermentation : 2 g/L. Fermentation : C6H12O6 → 2 CH3CH2OH + 2 CO2(g) ; M(glucose) = 180,0 g/mol ; VBoisson = 1 L ; 20 g de glucose introduits ; suivi de la concentration en éthanol. Figure 3 : ln Cglu en fonction de t, droite d'équation ln Cglu = −5,34×10^−6·t − 2,22 ; t1/2 = ln2/k. Recette : fermenter au moins 24 h. IR : O–H 3 200–3 700 cm^−1 (forte, large) ; C=O 1 650–1 730 (forte, fine) ; C=C 1 620–1 680. Spectre B : bande forte et large vers 3 200–3 400 cm^−1 ; spectre A : pas de bande O–H. Seul l'acide citrique possède des liaisons O–H (le citral est un aldéhyde). Solubilités : limonène et citral très peu solubles dans l'eau, convenables dans l'acétate d'éthyle, grandes dans le cyclohexane ; acide citrique grande dans l'eau et dans l'acétate d'éthyle, nulle dans le cyclohexane. Miscibilité avec l'eau : acétate d'éthyle faible, cyclohexane nulle. CCM : l'extrait K donne une seule tache, à la même hauteur que l'acide citrique A.

### Q1 (0,25 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Schématiser le dispositif de titrage.

**Corrigé** : Burette (nitrate d'argent), bécher (eau du robinet), conductimètre, agitateur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Schéma légendé. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Compléter les lignes 4 et 5 du programme par une valeur numérique.

**Corrigé** : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | V1 = 250.0. |
| C2 | 0,25 | lecture | C = 1E-2 (ou 0.01). |

Erreurs typiques : [C1] V1 = 0.25 alors que le programme travaille en mL. ; [C2] C = 1E2.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Compléter la ligne 7 par l'expression du volume à l'équivalence.

**Corrigé** : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Relation à l'équivalence C·VE = C1·V1. |
| C2 | 0,25 | expression | VE = C1*V1/C. |

Erreurs typiques : [C2] VE = C*V1/C1.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).

**Corrigé** : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | 0 au départ, C·VE ensuite (constant après l'équivalence). |
| C2 | 0,25 | unite | Conversion mL → L (×0.001). |

Erreurs typiques : [C1] Écrit C*Vmax pour V = Vmax. ; [C2] Oublie la conversion des mL.

- [ ] grille validée

### Q5 (0,25 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Tracer l'évolution de la quantité d'ions nitrate.

**Corrigé** : Droite croissante passant par l'origine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Tracé correct. |

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.

**Corrigé** : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Remplacement de Cl− par NO3−. |
| C2 | 0,25 | raisonnement | λ(NO3−) < λ(Cl−), donc diminution. |
| C3 | 0,25 | raisonnement | Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation. |

Erreurs typiques : [C2] Dit que σ diminue car « les ions disparaissent ». ; [C3] Oublie la phase après l'équivalence.

- [ ] grille validée

### Q7 (1 pt)
**Énoncé** : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)

**Corrigé** : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | VE ≈ 10,8 mL (intersection des droites). |
| C2 | 0,25 | expression | Cm = C·VE·M(Cl)/V1. |
| C3 | 0,25 | calcul | ≈ 1,5×10^−2 g/L. |
| C4 | 0,25 | conclusion | Très inférieur à 2 g/L : utilisable. |

Erreurs typiques : [C1] Lit le minimum de σ de façon imprécise (ou 15 mL). ; [C2] Oublie de multiplier par M. ; [C4] Pas de conclusion.

Tolérances : 10,5 à 11,0 mL. ; Démarche partielle valorisée.

- [ ] grille validée

### Q8 (0,25 pt)
**Énoncé** : Citer une autre méthode pour suivre la cinétique de la fermentation.

**Corrigé** : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Méthode pertinente (pression ou volume de CO2, masse…). |

Erreurs typiques : [C1] Propose une CCM.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.

**Corrigé** : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Restant = initial − consommé. |
| C2 | 0,25 | raisonnement | Stœchiométrie : consommé = néth/2. |
| C3 | 0,25 | expression | néth = Céth·VBoisson. |

Erreurs typiques : [C2] Écrit consommé = 2·néth. ; [C1] Recopie la relation sans justification.

Méthodes alternatives : Tableau d'avancement.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.

**Corrigé** : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | v = −dCglu/dt. |
| C2 | 0,25 | expression | Ordre 1 : v = k·Cglu, d'où l'équation. |

Erreurs typiques : [C1] Oublie le signe moins. ; [C2] v = k·Cglu².

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.

**Corrigé** : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Dérivée correcte. |
| C2 | 0,25 | raisonnement | Somme nulle vérifiée. |

Erreurs typiques : [C1] Dérivée sans le facteur −k.

- [ ] grille validée

### Q12 (0,5 pt)
**Énoncé** : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.

**Corrigé** : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | ln Cglu = ln Cglu(0) − k·t. |
| C2 | 0,25 | lecture | La figure montre une droite. |

Erreurs typiques : [C1] Écrit ln(a·e^b) = ln a × b. ; [C2] Parle de proportionnalité.

- [ ] grille validée

### Q13 (0,75 pt)
**Énoncé** : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.

**Corrigé** : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22. |
| C2 | 0,25 | calcul | m ≈ 19,5 g. |
| C3 | 0,25 | conclusion | Cohérent avec les 20 g. |

Erreurs typiques : [C1] Prend Cglu(0) = −2,22. ; [C1] Utilise 10^−2,22.

- [ ] grille validée

### Q14 (0,75 pt)
**Énoncé** : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).

**Corrigé** : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | k = 5,34×10^−6 s^−1 (opposé de la pente). |
| C2 | 0,25 | calcul | t1/2 ≈ 1,3×10^5 s ≈ 36 h. |
| C3 | 0,25 | conclusion | Conclusion cohérente avec les 24 h de la recette. |

Erreurs typiques : [C1] Prend k = −5,34×10^−6 (négatif). ; [C2] Oublie la conversion en heures pour comparer à 24 h.

- [ ] grille validée

### Q15 (0,5 pt)
**Énoncé** : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.

**Corrigé** : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Bande O–H large sur le spectre B. |
| C2 | 0,25 | conclusion | B = acide citrique, A = citral. |

Erreurs typiques : [C2] Inverse les deux spectres. ; [C1] Justifie par la bande C=O, commune aux deux.

- [ ] grille validée

### Q16 (0,5 pt)
**Énoncé** : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.

**Corrigé** : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Critères : solubilité des trois espèces et non-miscibilité avec l'eau. |
| C2 | 0,25 | conclusion | Acétate d'éthyle. |

Erreurs typiques : [C2] Choisit le cyclohexane (non miscible) sans voir l'acide citrique. ; [C1] Ignore le critère de miscibilité.

- [ ] grille validée

### Q17 (0,25 pt)
**Énoncé** : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.

**Corrigé** : Une seule tache dans K, à la même hauteur que A : acide citrique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Même hauteur de migration que A : acide citrique. |

Erreurs typiques : [C1] Répond citral.

- [ ] grille validée

## Le Mölkky (6 pts) — `le-molkky`
*Labolycée — Bac 2025 Polynésie J1, exercice 2* — physique, Mouvement dans un champ de pesanteur uniforme ; énergie ; Python

**Contexte** : Bâton de masse m lancé, soumis uniquement à son poids, référentiel terrestre galiléen. Repère : Ox horizontal, Oy vertical vers le haut ; à t = 0, G est en (0 ; h), vitesse initiale v0 faisant l'angle α avec l'horizontale. Données : v0 = 4,9 m/s ; h = 0,70 m ; α = 30° ; g = 9,8 m/s². Le joueur a 41 points et doit atteindre exactement 50 ; quille 9 (9 points) à xq9 = 3,0 m, quille 1 à 4,0 m, quille 5 à 5,0 m ; quilles assimilées à des points au sol ; pas de rebond. Programme Python (figure 3) : ligne 18 Ec = 0.5*0.4*(vx[i]**2 + vy[i]**2) ; ligne 20 Ep = 0.4*9.81*y[i] ; ligne 22 « Em = » à compléter. Figure 4 : courbe A croissante au début du vol puis décroissante, courbe B décroissante au début puis croissante, courbe C constante ; la courbe de Ep s'annule à t ≈ 0,7 s.

### Q1 (0,75 pt)
**Énoncé** : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).

**Corrigé** : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a). |
| C2 | 0,25 | expression | a = g (poids seul). |
| C3 | 0,25 | expression | ax = 0 ; ay = −g. |

Erreurs typiques : [C1] Énonce le principe d'inertie à la place. ; [C3] ay = +g.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Établir vx(t) et vy(t).

**Corrigé** : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Primitivation de a. |
| C2 | 0,25 | expression | Coordonnées de v0 : v0·cos α et v0·sin α. |
| C3 | 0,25 | raisonnement | Détermination des constantes par les conditions initiales. |

Erreurs typiques : [C2] Inverse cos et sin. ; [C3] Oublie les constantes d'intégration.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.

**Corrigé** : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Primitivation de vx et vy. |
| C2 | 0,25 | raisonnement | Conditions initiales x(0) = 0, y(0) = h. |
| C3 | 0,25 | expression | Équations horaires finales correctes. |

Erreurs typiques : [C2] Prend y(0) = 0. ; [C3] Oublie le ½ devant g·t².

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Montrer que y(x) = −0,27x² + 0,58x + 0,70.

**Corrigé** : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Élimination de t et expression littérale de y(x). |
| C2 | 0,25 | calcul | Coefficients −0,27 et 0,58 retrouvés. |

Erreurs typiques : [C2] Calculatrice en radians (coefficients faux). ; [C1] Oublie le carré de cos α.

- [ ] grille validée

### Q5 (1 pt)
**Énoncé** : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)

**Corrigé** : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Il faut renverser la quille 9 seule (41 + 9 = 50). |
| C2 | 0,25 | raisonnement | Démarche : calculer y pour x = 3,0 m (ou x pour y = 0). |
| C3 | 0,25 | calcul | y(3,0) ≈ 0 m (≈ 1 cm). |
| C4 | 0,25 | conclusion | Conclusion : la quille 9 tombe, partie gagnée. |

Erreurs typiques : [C1] Vise la quille 5 ou additionne plusieurs quilles. ; [C3] Erreur de calcul : oublie le carré de 3,0. ; [C4] Ne conclut pas sur la victoire.

Tolérances : Démarche partielle valorisée.

Méthodes alternatives : Résoudre y = 0 : x ≈ 3,0 m.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : À partir de la figure 3, déterminer la masse m du bâton. Justifier.

**Corrigé** : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Identification dans le code (ligne 18 ou 20). |
| C2 | 0,25 | conclusion | m = 0,4 kg. |

Erreurs typiques : [C2] Répond m = 0,5 kg. ; [C1] Donne 0,4 kg sans justification.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Compléter la ligne 22 pour calculer l'énergie mécanique Em.

**Corrigé** : Em = Ec + Ep

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | expression | Em = Ec + Ep (ou Ecl[i] + Epl[i]). |

Erreurs typiques : [C1] Em = Ec − Ep. ; [C1] Em = Ec * Ep.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.

**Corrigé** : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | A = Ep (altitude qui augmente au début). |
| C2 | 0,25 | raisonnement | B = Ec (vitesse qui diminue au début). |
| C3 | 0,25 | raisonnement | C = Em constante (conservation, poids seul). |

Erreurs typiques : [C1] Inverse Ec et Ep. ; [C3] Attribue C sans justifier la conservation.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.

**Corrigé** : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Durée de vol ≈ 0,7 s (Ep = 0). |
| C2 | 0,25 | calcul | x(0,7 s) ≈ 3,0 m : quille 9 atteinte. |

Erreurs typiques : [C1] Prend la date du sommet de la trajectoire. ; [C2] Utilise sin au lieu de cos dans x(t).

- [ ] grille validée

## Le réfrigérateur (6 pts) — `le-refrigerateur`
*Labolycée — Bac 2025 Métropole septembre J2, exercice 3* — physique, Thermodynamique ; gaz parfait ; pression

**Contexte** : Partie 1 : bouteille d'eau S, VS = 1,5 L, ρS = 1,00 kg/L, cS = 4,18×10^3 J·K^−1·kg^−1, θidéale = 16 °C. Loi de Newton : Φ = α·(θréfri − θ(t)) reçu par S, α = 0,50 W/K. Modèle : θ(t) = A·e^(−t/τ) + B. Lectures sur la figure 1 : θ(0) ≈ 20,5 °C, asymptote ≈ 7,0 °C, la tangente à l'origine coupe l'asymptote à t ≈ 12×10^3 s. Équation différentielle : dθ/dt + θ/τ = θréfri/τ, avec τ = ρS·VS·cS/α. Solution : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec θ0 = 20,4 °C et θréfri = 6,8 °C. Partie 2 : air assimilé à un gaz parfait, PV = nRT, R = 8,314 J·K^−1·mol^−1, Vréfri = 0,15 m³, Tamb = 293 K, Pamb = 1 009,1×10^2 Pa, g = 9,8 N/kg ; porte fermée : système fermé ; température stabilisée à 277 K ; pression réellement mesurée à 277 K ≈ 1 009,1×10^2 Pa. Figure 2 : 3 s après la fermeture, Pintérieure ≈ 1 008,55×10^2 Pa. Porte assimilée à une plaque de surface 1,2 m².

### Q1 (0,25 pt)
**Énoncé** : Caractériser qualitativement le phénomène de convection.

**Corrigé** : Transfert thermique par déplacement de matière, dans les fluides (liquides et gaz).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Transfert avec mouvement de matière, dans un fluide. |

Erreurs typiques : [C1] Décrit la conduction (de proche en proche sans déplacement de matière). ; [C1] Décrit le rayonnement.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, le sens du transfert thermique Q.

**Corrigé** : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Transfert spontané du chaud vers le froid. |
| C2 | 0,25 | conclusion | De la bouteille vers l'air du réfrigérateur (Q < 0 pour S). |

Erreurs typiques : [C2] Dit que le froid entre dans la bouteille. ; [C1] Aucune justification.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).

**Corrigé** : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | θ(0) = A + B et limite B. |
| C2 | 0,25 | lecture | B ≈ 7,0 °C (asymptote). |
| C3 | 0,25 | calcul | A ≈ 13,5 °C, unités précisées. |

Erreurs typiques : [C1] Écrit θ(0) = A. ; [C3] Donne A = 20,5 °C. ; [C3] Oublie les unités.

Tolérances : Lectures à ±0,5 °C.

- [ ] grille validée

### Q4 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Montrer graphiquement que τ ≈ 12×10^3 s (construction sur l'annexe).

**Corrigé** : Tangente à l'origine, intersection avec l'asymptote à t = τ ≈ 12×10^3 s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | lecture | Construction de la tangente à l'origine. |

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).

**Corrigé** : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Premier principe : ΔU = Q, W = 0. |
| C2 | 0,25 | expression | ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt. |
| C3 | 0,25 | expression | Relation finale correcte. |

Erreurs typiques : [C2] Écrit Q = Φ/Δt. ; [C3] Erreur de signe : (θ − θréfri).

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Établir l'expression de tidéale en fonction de τ, θ0, θréfri et θidéale.

**Corrigé** : θidéale − θréfri = (θ0 − θréfri)·e^(−t/τ) ⇒ tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Isoler l'exponentielle. |
| C2 | 0,25 | expression | tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)). |

Erreurs typiques : [C2] Oublie le signe moins. ; [C1] Oublie de soustraire θréfri.

Méthodes alternatives : tidéale = τ·ln((θ0 − θréfri)/(θidéale − θréfri)).

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Calculer tidéale (θidéale = 16 °C) et indiquer si c'est cohérent avec le graphique.

**Corrigé** : tidéale = −12×10^3×ln((16 − 6,8)/(20,4 − 6,8)) ≈ 4,7×10^3 s. Sur le graphique, θ = 16 °C vers 4,7×10^3 s : cohérent.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | tidéale ≈ 4,7×10^3 s. |
| C2 | 0,25 | conclusion | Vérification sur le graphique : cohérent. |

Erreurs typiques : [C1] Utilise τ = 12 s. ; [C2] Pas de vérification graphique.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Expliquer pourquoi P/T peut être considéré constant lors du refroidissement (système fermé).

**Corrigé** : P/T = n·R/Vréfri ; système fermé ⇒ n constant ; volume constant ⇒ P/T constant.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | P/T = n·R/V. |
| C2 | 0,25 | raisonnement | n et V constants (système fermé, volume fixe). |

Erreurs typiques : [C2] Justifie par « la température est constante ». ; [C1] Écrit P/T = n·V/R.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Calculer la pression finale Pfinale à 277 K dans ce modèle.

**Corrigé** : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Pf = P0·Tf/T0. |
| C2 | 0,25 | calcul | Pf ≈ 9,54×10^4 Pa. |

Erreurs typiques : [C1] Pf = P0·T0/Tf (pression qui augmente). ; [C2] Températures converties en °C.

- [ ] grille validée

### Q10 (0,25 pt)
**Énoncé** : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).

**Corrigé** : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système non fermé : entrée d'air par les joints. |

Erreurs typiques : [C1] Invoque une erreur de mesure du thermomètre.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : À l'aide de la figure 2, justifier qu'il peut être difficile de rouvrir la porte 3 s après sa fermeture.

**Corrigé** : Pintérieure ≈ 1 008,55×10^2 Pa < Pamb : l'air extérieur pousse plus fort sur la porte que l'air intérieur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Pintérieure ≈ 1 008,55×10^2 Pa à t1 + 3 s. |
| C2 | 0,25 | raisonnement | Pintérieure < Pextérieure : force pressante extérieure plus grande. |

Erreurs typiques : [C2] Affirme que la pression intérieure est plus grande. ; [C1] Lit la pression avant la fermeture.

- [ ] grille validée

### Q12 (0,5 pt)
**Énoncé** : Déterminer la valeur et la direction de la résultante des forces pressantes sur la porte (S = 1,2 m²) à Δt = 3 s. Commenter.

**Corrigé** : F = (Pamb − Pint)·S = (1 009,1 − 1 008,55)×10^2×1,2 ≈ 66 N, perpendiculaire à la porte, dirigée vers l'intérieur du réfrigérateur. Équivaut au poids d'environ 6,7 kg : ouverture difficile.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | F = ΔP·S ≈ 66 N. |
| C2 | 0,25 | conclusion | Direction (perpendiculaire, vers l'intérieur) et commentaire. |

Erreurs typiques : [C1] Calcule Pamb·S ≈ 1,2×10^5 N. ; [C2] Oublie la direction.

- [ ] grille validée

## Le satellite TESS (5,5 pts) — `le-satellite-tess`
*Labolycée — Bac 2026 Métropole J2, exercice 3* — physique, Satellites, lois de Kepler ; transit planétaire

**Contexte** : Système TOI 270 : étoile E et exoplanètes 1 et 2 en orbites circulaires uniformes. G = 6,67×10^−11 SI ; petits angles : sin α ≈ tan α ≈ α. Données : R1 = 6,77×10^6 km ; R2 = 1,08×10^7 km ; T2 = 11,4 jours ; rE = 2,63×10^5 km ; ME = 7,68×10^29 kg. Référentiel centré sur E, galiléen ; repère de Frenet (P, uT, uN), uN dirigé vers E. Transit de l'exoplanète 1 : ΔPlum = (r1/rE)² ; lecture sur la figure 3 : ΔPlum ≈ 0,004 ; le transit (angle α balayé) dure environ 0,8 h ; figure 2 : sin α = (r1 + rE)/R1.

### Q1 (0,5 pt)
**Énoncé** : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.

**Corrigé** : F = G·M2·ME/R2² · uN.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Norme G·M2·ME/R2². |
| C2 | 0,25 | expression | Sens +uN (vers l'étoile). |

Erreurs typiques : [C1] R2 non élevé au carré. ; [C2] Écrit −uN.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.

**Corrigé** : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | 2e loi de Newton appliquée (système, référentiel). |
| C2 | 0,25 | connaissance | Accélération normale v²/R2 dans le repère de Frenet. |
| C3 | 0,25 | expression | v2 = √(G·ME/R2). |

Erreurs typiques : [C3] v2 = √(G·ME/R2²). ; [C2] Écrit aN = v/R2.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Établir que ME = 4π²·R2³/(G·T2²).

**Corrigé** : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | v2 = 2πR2/T2. |
| C2 | 0,25 | raisonnement | Égalité des deux expressions de v2. |
| C3 | 0,25 | expression | Mise au carré et isolement de ME. |

Erreurs typiques : [C1] v2 = πR2/T2 (oubli du 2). ; [C3] Oublie d'élever 2π au carré.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Vérifier que ME calculée est voisine de la valeur du tableau.

**Corrigé** : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | R2 en m et T2 en s. |
| C2 | 0,25 | calcul | ME ≈ 7,7×10^29 kg, comparée au tableau. |

Erreurs typiques : [C1] Garde R2 en km. ; [C1] Garde T2 en jours.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.

**Corrigé** : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | T²/R³ identique pour les deux exoplanètes. |
| C2 | 0,25 | expression | T1 = T2·(R1/R2)^(3/2). |
| C3 | 0,25 | calcul | T1 ≈ 5,7 jours. |

Erreurs typiques : [C2] Rapport des rayons inversé (T1 ≈ 23 jours). ; [C1] Utilise T/R = constante.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.

**Corrigé** : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Appui sur la relation (r1 au numérateur). |
| C2 | 0,25 | conclusion | Plus grande exoplanète ⇒ ΔPlum plus grande. |

Erreurs typiques : [C2] Conclut que ΔPlum diminue. ; [C1] Affirmation sans lien avec la relation.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Vérifier que r1 ≈ 1,7×10^4 km.

**Corrigé** : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | ΔPlum ≈ 0,004. |
| C2 | 0,25 | calcul | r1 = rE·√ΔPlum ≈ 1,7×10^4 km. |

Erreurs typiques : [C2] Oublie la racine (r1 ≈ 1,1×10^3 km). ; [C1] Lit 0,996 au lieu de la diminution.

- [ ] grille validée

### Q8 (1,25 pt)
**Énoncé** : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)

**Corrigé** : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Durée du transit ≈ 0,8 h. |
| C2 | 0,25 | expression | α ≈ (r1 + rE)/R1 (petits angles). |
| C3 | 0,25 | raisonnement | Proportionnalité : 2π parcouru en T1. |
| C4 | 0,25 | calcul | T1 ≈ 5 jours. |
| C5 | 0,25 | conclusion | Comparaison avec Q5 (5,66 jours). |

Erreurs typiques : [C2] Utilise rE seul ou r1 seul. ; [C3] Proportionnalité avec 360 alors que α est en radians. ; [C5] Pas de comparaison.

Tolérances : Démarche partielle valorisée. ; 4,5 à 5,5 jours.

- [ ] grille validée

## Le Schweppes : un bon antipaludique ? (9 pts) — `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante`
*Labolycée — Bac 2025 Amérique du Nord J2, exercice 1* — chimie, Fluorescence ; dosage par étalonnage ; titrage pH-métrique

**Contexte** : Traitement du paludisme : 3 prises par jour de 8 mg de quinine par kg de masse corporelle, pendant 7 jours. Quinine : M = 324 g/mol ; la molécule contient un groupe hydroxyle OH ; dibase Q de pKA 4,4 et 9,0 (formes QH2^2+, QH+, Q). Le spectre d'émission de fluorescence d'une solution acidifiée de quinine est maximal vers 450 nm. Sous UV : QH2^2+ fluorescence bleue, QH+ violette, Q non fluorescente. If = K·I0·C. Étalonnage : solution mère S0 à C0 = 1,30×10^−5 mol/L ; étalons de Vf = 10,0 mL : S1 5,20×10^−6 → 728 ; S2 3,25×10^−6 → 480 ; S3 1,68×10^−6 → 253 ; S4 1,30×10^−6 → 219 ; S5 0,65×10^−6 → 116 (If en u.a.). La courbe If = f(C) est une droite passant par l'origine. Schweppes dilué 100 fois : If = 319 u.a., ce qui se lit C ≈ 2,2×10^−6 mol/L. Limite pour les boissons tonic : 100 mg/L. Partie B : 20,0 mL de Schweppes dégazé titrés par la soude CB = 0,100 mol/L ; AH3 + 3HO− → A^3− + 3H2O ; VBéq = 13,2 mL (maximum de la dérivée), pHéq ≈ 8,3. Couples CO2,H2O/HCO3− et HCO3−/CO3^2−. Concentration maximale admissible en acide citrique : 7,8×10^−2 mol/L.

### Q1 (0,5 pt)
**Énoncé** : Justifier le suffixe « -ol » dans le nom officiel de la quinine.

**Corrigé** : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Groupe hydroxyle présent. |
| C2 | 0,25 | connaissance | Famille des alcools (suffixe -ol). |

Erreurs typiques : [C2] Associe -ol aux phénols ou aux acides. ; [C1] Cite le groupe carbonyle.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.

**Corrigé** : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Maximum vers 450 nm. |
| C2 | 0,25 | conclusion | Lumière bleue. |

Erreurs typiques : [C2] Annonce une lumière jaune (couleur complémentaire). ; [C1] Ne lit pas le spectre.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.

**Corrigé** : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Frontières à 4,4 et 9,0. |
| C2 | 0,25 | raisonnement | Ordre QH2^2+ / QH+ / Q quand le pH augmente. |
| C3 | 0,25 | conclusion | Couleurs bleue / violette / aucune. |

Erreurs typiques : [C2] Ordre inversé (Q prédomine à pH acide). ; [C3] Attribue le violet à QH2^2+.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Calculer le volume de solution mère S0 à prélever pour préparer S4.

**Corrigé** : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Conservation de la matière : C0·V0 = C4·V4. |
| C2 | 0,25 | calcul | V0 = 1,00 mL. |

Erreurs typiques : [C1] V0 = C0·V4/C4 (100 mL).

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Indiquer le protocole pour préparer S4, en précisant la verrerie.

**Corrigé** : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Pipette jaugée de 1,00 mL. |
| C2 | 0,25 | connaissance | Fiole jaugée de 10,0 mL. |
| C3 | 0,25 | connaissance | Étapes : compléter au trait de jauge et homogénéiser. |

Erreurs typiques : [C1] Utilise une éprouvette graduée. ; [C3] Remplit la fiole d'eau d'abord puis ajoute la solution mère.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Justifier l'allure de la courbe If = f(Cf).

**Corrigé** : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | K et I0 constants : proportionnalité. |
| C2 | 0,25 | lecture | Droite passant par l'origine. |

Erreurs typiques : [C2] Parle d'une droite qui ne passe pas par l'origine (affine). ; [C1] Invoque la loi de Beer-Lambert sans lien avec la relation donnée.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).

**Corrigé** : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Lecture Cf ≈ 2,2×10^−6 mol/L. |
| C2 | 0,25 | raisonnement | Multiplication par 100. |
| C3 | 0,25 | calcul | C ≈ 2,2×10^−4 mol/L. |

Erreurs typiques : [C2] Oublie le facteur de dilution. ; [C2] Divise par 100.

Tolérances : 2,1 à 2,3×10^−4 mol/L.

Méthodes alternatives : Calcul par proportionnalité avec un étalon ou le coefficient directeur.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Indiquer si le Schweppes respecte le critère de 100 mg/L.

**Corrigé** : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Cm ≈ 71 mg/L. |
| C2 | 0,25 | conclusion | Inférieur à 100 mg/L : respecté. |

Erreurs typiques : [C1] Divise par M au lieu de multiplier. ; [C1] Compare des g/L à des mg/L sans conversion.

Tolérances : Cohérent avec la valeur de Q7.

- [ ] grille validée

### Q9 (1 pt)
**Énoncé** : Expliquer si une personne de 50 kg peut utiliser le Schweppes pour traiter le paludisme. (Résolution de problème.)

**Corrigé** : Une prise = 8×50 = 400 mg de quinine. Volume nécessaire = 400/71 ≈ 5,6 L par prise, trois fois par jour : irréaliste, le Schweppes ne permet pas de traiter le paludisme.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Masse par prise : 400 mg. |
| C2 | 0,25 | expression | V = m/Cm. |
| C3 | 0,25 | calcul | ≈ 5,6 L par prise. |
| C4 | 0,25 | conclusion | Irréaliste (3 prises par jour) : non. |

Erreurs typiques : [C1] Oublie la masse corporelle (8 mg seulement). ; [C2] V = Cm/m. ; [C4] Conclut que c'est possible.

Tolérances : Raisonnement sur la dose journalière (1,2 g, ≈ 17 L) accepté. ; Démarche partielle valorisée.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).

**Corrigé** : Rapide, unique et totale.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Rapide, unique, totale (les trois). |

Erreurs typiques : [C1] Choisit « lente » ou « non totale ». ; [C1] N'en cite que deux.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Justifier la nécessité de dégazer la boisson avant le titrage.

**Corrigé** : Le CO2 dissous est l'acide du couple CO2,H2O/HCO3− ; il réagirait avec HO− et fausserait le titrage de l'acide citrique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Le CO2 dissous est un acide. |
| C2 | 0,25 | raisonnement | Il consommerait des HO− : volume équivalent faussé. |

Erreurs typiques : [C1] Dit que les bulles gênent la lecture du pH-mètre (seule justification). ; [C2] Ne dit pas en quoi le titrage serait faussé.

- [ ] grille validée

### Q12 (1 pt)
**Énoncé** : Déterminer, en détaillant la démarche, la concentration CA en acide citrique (VBéq = 13,2 mL).

**Corrigé** : À l'équivalence : n(AH3) = n(HO−)/3 ⇒ CA·VA = CB·VBéq/3 ⇒ CA = 0,100×13,2/(3×20,0) ≈ 2,20×10^−2 mol/L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition de l'équivalence (proportions stœchiométriques). |
| C2 | 0,25 | lecture | VBéq = 13,2 mL (méthode de la dérivée ou des tangentes). |
| C3 | 0,25 | expression | CA = CB·VBéq/(3·VA). |
| C4 | 0,25 | calcul | CA ≈ 2,2×10^−2 mol/L. |

Erreurs typiques : [C3] Oublie le facteur 3 (6,6×10^−2 mol/L). ; [C3] Multiplie par 3 au lieu de diviser.

- [ ] grille validée

### Q13 (0,5 pt)
**Énoncé** : Comparer CA à la concentration maximale admissible (7,8×10^−2 mol/L).

**Corrigé** : 2,2×10^−2 < 7,8×10^−2 mol/L : la limite n'est pas dépassée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison explicite. |
| C2 | 0,25 | conclusion | Conforme. |

Erreurs typiques : [C2] Conclut non conforme par erreur de lecture des puissances de 10.

Tolérances : Cohérent avec la valeur de Q12.

- [ ] grille validée

### Q14 (0,75 pt)
**Énoncé** : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.

**Corrigé** : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | La zone de virage doit contenir pHéq. |
| C2 | 0,25 | lecture | pHéq ≈ 8,3. |
| C3 | 0,25 | conclusion | Changement à pH 9,0 > 8,3 : imparfaitement adaptée. |

Erreurs typiques : [C3] Utilise la frontière 4,4. ; [C2] Suppose pHéq = 7.

Tolérances : Conclusion « utilisable avec une légère erreur par excès » acceptée si elle est justifiée.

- [ ] grille validée

## Le trombone de Koenig (5 pts) — `le-trombone-de-koenig`
*Labolycée — Bac 2025 Centres étrangers 1 J2, exercice 2* — physique, Interférences ; ondes sonores ; Python

**Contexte** : Deux tubes en U (un fixe, un mobile) ; un haut-parleur émet un son de fréquence fixe, un microphone relié à un oscilloscope mesure le signal en sortie. Ondes de même amplitude, sans amortissement. Décalage nul : chemins de même longueur. Expérience 1 : tube décalé de d ; expérience 2 : tube décalé de D. Figure 4 (oscilloscope) : CH1 (GBF) de grande amplitude, CH2 (microphone) d'amplitude quasi nulle ; l'expérience 1 correspond à une opposition de phase au niveau du microphone. Quand le tube mobile est tiré de D, chaque onde du tube mobile parcourt 2D de plus. D1 = 4,35 cm (plus petit décalage donnant des interférences constructives) pour f = 4 032 Hz. Programme Python (figure 5) : les lignes 8 et 9 forment une boucle qui calcule, pour chaque couple (Dk, k) mesuré, la célérité v = 2·Dk·f/k et l'ajoute à une liste ; Vson est ensuite la moyenne de ces valeurs ; la ligne 16 doit calculer Lambda.

### Q1 (0,5 pt)
**Énoncé** : Justifier en quoi le trombone de Koenig vérifie les conditions nécessaires à l'observation d'interférences au niveau du microphone.

**Corrigé** : Les deux ondes proviennent de la même source : elles ont la même fréquence et un déphasage constant (ondes cohérentes).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Même fréquence (même source). |
| C2 | 0,25 | connaissance | Déphasage constant (ondes cohérentes). |

Erreurs typiques : [C2] Exige que les ondes soient en phase. ; [C1] Parle de même amplitude seulement.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Préciser le type d'interférences observé sur la figure 4 et justifier s'il est associé à l'expérience 1 ou à l'expérience 2.

**Corrigé** : Signal du microphone d'amplitude quasi nulle : interférences destructives (ondes en opposition de phase), associées à l'expérience 1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Amplitude du signal du microphone quasi nulle. |
| C2 | 0,25 | conclusion | Interférences destructives. |
| C3 | 0,25 | raisonnement | Expérience 1 (opposition de phase). |

Erreurs typiques : [C2] Annonce des interférences constructives. ; [C3] Associe la figure à l'expérience 2.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Exprimer la différence de marche δ en fonction de D.

**Corrigé** : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Le chemin est allongé de D de chaque côté du U. |
| C2 | 0,25 | expression | δ = 2D. |

Erreurs typiques : [C2] δ = D. ; [C2] δ = D/2.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).

**Corrigé** : δ = k·λ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | δ = k·λ. |

Erreurs typiques : [C1] δ = (k + ½)·λ (condition destructive). ; [C1] δ = k/λ.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Montrer que Dk = (k/2)·(v/f).

**Corrigé** : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Égalité 2Dk = k·λ. |
| C2 | 0,25 | connaissance | λ = v/f. |
| C3 | 0,25 | expression | Dk = k·v/(2f). |

Erreurs typiques : [C2] λ = v·f. ; [C3] Perd le facteur 2.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).

**Corrigé** : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | v = 2·Dk·f/k avec k = 1. |
| C2 | 0,25 | calcul | v ≈ 351 m/s (D converti en m). |
| C3 | 0,25 | conclusion | Valeur cohérente avec la célérité du son dans l'air. |

Erreurs typiques : [C2] Garde D en cm (v ≈ 35 000 m/s). ; [C1] Prend k = 2. ; [C3] Aucun regard critique.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Expliquer l'intérêt des lignes 8 et 9 du programme.

**Corrigé** : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Boucle sur toutes les mesures. |
| C2 | 0,25 | raisonnement | Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne). |

Erreurs typiques : [C2] Dit que ces lignes « affichent le graphique ». ; [C1] Paraphrase le code sans expliquer son intérêt.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.

**Corrigé** : Lambda = Vson / f

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | expression | Relation λ = v/f. |
| C2 | 0,25 | lecture | Utilisation des noms de variables du programme (Vson, f). |

Erreurs typiques : [C1] Lambda = Vson * f. ; [C2] Utilise un nom de variable inexistant (c, v).

Tolérances : Lambda = 2*D1 accepté pour k = 1.

- [ ] grille validée

## Les pluies acides (9 pts) — `les-pluies-acides-2`
*Labolycée — Bac 2025 Métropole septembre J2, exercice 1* — chimie, Acide-base ; cinétique ; gaz parfait ; titrage

**Contexte** : M(CaCO3) = 100,1 g/mol ; M(SO2) = 64,1 g/mol ; R = 8,31 J·K^−1·mol^−1 ; c° = 1 mol/L. Pluie non polluée : pH ≈ 5,6 ; [CO2(aq)] = 1,3×10^−5 mol/L à l'équilibre. Figure 1 (distribution) : les courbes de CO2(aq) et HCO3− se croisent à pH ≈ 6,3–6,4. Acide nitrique : solution commerciale c0 = 15,2 mol/L diluée 400 fois pour obtenir 2,00 L ; pH mesuré : 1,42. Simulation : fiole de 330 mL avec 50 mL d'acide chlorhydrique (volume de gaz 280 mL), T = 295 K, 2,0 g de CaCO3. Expérience 1 : HCl à 1,0×10^−1 mol/L, CaCO3 en poudre, t1/2 à déterminer ; expérience 2 : 2,0×10^−1 mol/L, poudre, t1/2 = 80 s ; expérience 3 : 2,0×10^−1 mol/L, morceaux, t1/2 = 1,6×10^3 s. CaCO3 + 2H3O+ → CO2(g) + Ca2+ + 3H2O, totale ; pCO2 = n·R·T/V. Figure 3 (expérience 1) : pCO2 tend vers 2,2×10^4 Pa ; pCO2 = 1,1×10^4 Pa à t ≈ 250 s. Normes SO2 : objectif de qualité 50 µg/m³ (moyenne annuelle) ; valeur limite 125 µg/m³ (moyenne journalière) ; seuil d'information 300 µg/m³ (moyenne horaire). 18,5 m³ d'air barbotés pendant 7 jours dans H2O2 (en excès) : H2O2 + SO2 + 2H2O → 2H3O+ + SO4^2− ; titrage par la soude cb = 1,0×10^−2 mol/L, VE = 4,0 mL.

### Q1 (0,5 pt)
**Énoncé** : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.

**Corrigé** : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | CO2 + 2H2O ⇄ HCO3− + H3O+. |
| C2 | 0,25 | raisonnement | Formation de H3O+, donc acidité. |

Erreurs typiques : [C1] Produit HO−. ; [C1] Équation non équilibrée en H.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.

**Corrigé** : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Concentrations égales ⇒ pH = pKA. |
| C2 | 0,25 | lecture | Intersection des courbes CO2/HCO3− vers 6,3–6,4. |

Erreurs typiques : [C2] Utilise l'intersection HCO3−/CO3^2−.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).

**Corrigé** : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | [HCO3−] = [H3O+] (stœchiométrie). |
| C2 | 0,25 | expression | Expression de KA, puis substitution. |

Erreurs typiques : [C2] KA inversée.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.

**Corrigé** : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | [H3O+] = √(KA·[CO2]). |
| C2 | 0,25 | calcul | [H3O+] ≈ 2,6×10^−6 mol/L. |
| C3 | 0,25 | calcul | pH ≈ 5,6. |

Erreurs typiques : [C1] Oublie la racine carrée. ; [C2] Utilise KA = 6,4 au lieu de 10^−6,4.

Tolérances : Avec pKA = 6,4 : pH ≈ 5,7, accepté.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).

**Corrigé** : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | V0 = V1/400. |
| C2 | 0,25 | calcul | 5,00 mL. |
| C3 | 0,25 | connaissance | Pipette jaugée et fiole jaugée de 2,00 L. |

Erreurs typiques : [C2] Calcule 0,5 mL. ; [C3] Éprouvette graduée.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.

**Corrigé** : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Acide fort : réaction totale, [H3O+] = c. |
| C2 | 0,25 | calcul | c = 3,8×10^−2 mol/L. |
| C3 | 0,25 | conclusion | pH calculé 1,42 = pH mesuré. |

Erreurs typiques : [C2] Utilise c0 sans dilution (pH négatif). ; [C1] Pas d'hypothèse explicite.

- [ ] grille validée

### Q7 (1 pt)
**Énoncé** : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.

**Corrigé** : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | n(CaCO3) ≈ 2,0×10^−2 mol. |
| C2 | 0,25 | calcul | n(H3O+) = 5,0×10^−3 mol. |
| C3 | 0,25 | raisonnement | H3O+ limitant (coefficient 2). |
| C4 | 0,25 | conclusion | n(CO2)max = 2,5×10^−3 mol. |

Erreurs typiques : [C3] Prend CaCO3 comme limitant. ; [C3] Oublie le coefficient 2.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.

**Corrigé** : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | p ≈ 2,2×10^4 Pa. |
| C2 | 0,25 | expression | n = pV/(RT). |
| C3 | 0,25 | unite | V = 280×10^−6 m³. |
| C4 | 0,25 | conclusion | n ≈ 2,5×10^−3 mol : transformation totale. |

Erreurs typiques : [C3] V en mL ou en L. ; [C3] Utilise 330 mL.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Estimer t1/2 de l'expérience 1 en expliquant la démarche.

**Corrigé** : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Proportionnalité p–x : chercher pfinal/2. |
| C2 | 0,25 | lecture | t1/2 ≈ 250 s. |

Erreurs typiques : [C1] Prend la moitié de la durée de l'expérience.

Tolérances : 200 à 300 s.

- [ ] grille validée

### Q10 (0,75 pt)
**Énoncé** : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.

**Corrigé** : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Comparaison de deux expériences ne différant que par un paramètre. |
| C2 | 0,25 | raisonnement | Facteur identifié (concentration ou surface de contact). |
| C3 | 0,25 | conclusion | Lien avec la dégradation des bâtiments. |

Erreurs typiques : [C1] Compare les expériences 1 et 3 (deux paramètres changent). ; [C2] Cite la température (non étudiée).

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.

**Corrigé** : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | expression | n(SO2) = n(H3O+)/2. |

Erreurs typiques : [C1] n(SO2) = 2·n(H3O+).

- [ ] grille validée

### Q12 (1,5 pt)
**Énoncé** : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)

**Corrigé** : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Équivalence : n(H3O+) = cb·VE. |
| C2 | 0,25 | calcul | n(SO2) = 2,0×10^−5 mol. |
| C3 | 0,25 | calcul | m(SO2) ≈ 1,3×10^−3 g. |
| C4 | 0,25 | calcul | cm ≈ 69 µg/m³. |
| C5 | 0,25 | conclusion | Comparaison aux normes (> 50, < 125). |
| C6 | 0,25 | conclusion | Critique des hypothèses (absorption totale, moyenne sur 7 jours). |

Erreurs typiques : [C2] Oublie la division par 2. ; [C4] Erreur de conversion g → µg. ; [C6] Aucune critique.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Mesure de l'épaisseur d'un film alimentaire (11 pts) — `mesure-de-l-epaisseur-d-un-film-alimentaire`
*Labolycée — Bac 2025 Métropole J2, exercice 1* — physique, Circuit RC ; condensateur ; interférences

**Contexte** : Condensateur plan : C = ε0·εr·S/e, ε0 = 8,85×10^−12 F/m ; εr(film) = 2,3 ; εr(air) = 1,0 ; épaisseur de référence du film 7,6 µm ; compatibilité |x − xref|/u(x). Armatures en aluminium de 21 cm × 28 cm séparées par une couche de film. Circuit : R = 1,00 kΩ, E = 4,9 V, interrupteur fermé à t = 0. Figure 3 : uC croît vers 4,9 V et vaut 3,1 V à t ≈ 70 µs. Valeur moyenne mesurée : C = 69,8 nF ; u(efilm) = 1,0 µm. Modèle avec couche d'air : C' = ε0·S/(eair/εr,air + efilm/εr,film). Pesée : rouleau de 29 cm × 30 m, ρfilm = 1,25×10^3 kg/m³, mfilm = 70,56 g. Interférométrie : ordre p = δ/λ ; relation 1 : p = β·efilm/λ + ½ ; figure 6b : spectre de la lumière captée présentant des maxima d'intensité ; figure 7 : p en fonction de 1/λ, droite modélisée par p = 22 443×(1/λ) + 0,51 (λ en nm) ; β = 3,02.

### Q1 (1 pt)
**Énoncé** : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.

**Corrigé** : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Loi des mailles. |
| C2 | 0,25 | connaissance | Loi d'Ohm et i = C·duC/dt. |
| C3 | 0,25 | expression | Mise sous la forme demandée. |
| C4 | 0,25 | expression | τ = R·C. |

Erreurs typiques : [C2] Écrit i = C·uC. ; [C4] τ = R/C.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).

**Corrigé** : Quand t → ∞, uC → E (condensateur chargé), donc A = E.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Régime permanent ou substitution dans l'équation. |
| C2 | 0,25 | expression | A = E. |

Erreurs typiques : [C2] A = E/τ. ; [C1] Donne A = E sans justification.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Exprimer uC(τ) en fonction de E.

**Corrigé** : uC(τ) = E(1 − e^−1) ≈ 0,63·E.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | uC(τ) = E(1 − e^−1). |
| C2 | 0,25 | calcul | ≈ 0,63·E. |

Erreurs typiques : [C2] 0,37·E.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.

**Corrigé** : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | uC(τ) ≈ 3,1 V. |
| C2 | 0,25 | raisonnement | Méthode : abscisse du point d'ordonnée 3,1 V. |
| C3 | 0,25 | lecture | τ ≈ 70 µs. |

Erreurs typiques : [C1] Utilise 0,37×E. ; [C3] Lit le temps où uC atteint E.

Tolérances : 65 à 75 µs.

Méthodes alternatives : Méthode de la tangente à l'origine.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : En déduire une valeur expérimentale de C.

**Corrigé** : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | C = τ/R. |
| C2 | 0,25 | calcul | ≈ 70 nF (conversions µs et kΩ). |

Erreurs typiques : [C2] Oublie la conversion kΩ → Ω. ; [C1] C = R·τ.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.

**Corrigé** : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | e = ε0·εr·S/C. |
| C2 | 0,25 | unite | S en m² (0,21×0,28) et C en F. |
| C3 | 0,25 | calcul | ≈ 17 µm. |

Erreurs typiques : [C2] Surface en cm². ; [C1] Oublie εr.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).

**Corrigé** : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | z ≈ 9. |
| C2 | 0,25 | raisonnement | Comparaison au seuil 2. |
| C3 | 0,25 | conclusion | Désaccord. |

Erreurs typiques : [C3] Conclut à l'accord. ; [C1] Mélange m et µm.

Tolérances : Cohérent avec la valeur de Q6.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.

**Corrigé** : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Cas eair = 0. |
| C2 | 0,25 | expression | C' = ε0·εr,film·S/efilm. |
| C3 | 0,25 | raisonnement | Cas efilm = 0. |
| C4 | 0,25 | expression | C' = ε0·εr,air·S/eair. |

Erreurs typiques : [C3] Ne traite qu'un seul cas limite. ; [C2] Simplification algébrique fausse.

- [ ] grille validée

### Q9 (1 pt)
**Énoncé** : Déterminer eair en prenant efilm = 7,6 µm. Commenter.

**Corrigé** : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Isolement de eair. |
| C2 | 0,25 | calcul | ε0·S/C' ≈ 7,5×10^−6 m. |
| C3 | 0,25 | calcul | eair ≈ 4,2 µm. |
| C4 | 0,25 | conclusion | Commentaire (non négligeable). |

Erreurs typiques : [C1] Oublie de diviser efilm par εr,film. ; [C4] Pas de commentaire.

- [ ] grille validée

### Q10 (0,75 pt)
**Énoncé** : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).

**Corrigé** : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | e = m/(ρ·ℓ·L). |
| C2 | 0,25 | unite | Conversions g → kg, cm → m. |
| C3 | 0,25 | calcul | ≈ 6,5 µm. |

Erreurs typiques : [C2] Masse laissée en g. ; [C1] e = ρ·ℓ·L/m.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Préciser la relation entre δ et λ pour des interférences constructives.

**Corrigé** : δ = k·λ (k entier).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | δ = k·λ. |

Erreurs typiques : [C1] δ = (k + ½)·λ.

- [ ] grille validée

### Q12 (0,75 pt)
**Énoncé** : Préciser, sans calcul, le phénomène observé quand β·efilm/λ est entier.

**Corrigé** : Alors p = entier + ½ : δ = (k + ½)λ, interférences destructives.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | p est demi-entier. |
| C2 | 0,25 | raisonnement | δ = (k + ½)·λ. |
| C3 | 0,25 | conclusion | Interférences destructives. |

Erreurs typiques : [C3] Conclut constructives. ; [C1] Oublie le terme ½.

- [ ] grille validée

### Q13 (0,5 pt)
**Énoncé** : Expliquer l'origine des maxima d'intensité du spectre de la figure 6b.

**Corrigé** : Longueurs d'onde pour lesquelles les interférences entre les rayons ① et ② sont constructives.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Interférences constructives pour ces longueurs d'onde. |

Erreurs typiques : [C1] Attribue les maxima au spectre de la source.

- [ ] grille validée

### Q14 (0,75 pt)
**Énoncé** : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.

**Corrigé** : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Fonction affine de 1/λ. |
| C2 | 0,25 | raisonnement | Ordonnée à l'origine 0,51 ≈ ½. |
| C3 | 0,25 | conclusion | Cohérent. |

Erreurs typiques : [C2] Ne commente pas l'ordonnée à l'origine. ; [C1] Parle de proportionnalité.

- [ ] grille validée

### Q15 (1 pt)
**Énoncé** : En déduire efilm (β = 3,02). Commenter.

**Corrigé** : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Identification : pente = β·efilm. |
| C2 | 0,25 | calcul | efilm ≈ 7,4 µm. |
| C3 | 0,25 | unite | Unité cohérente (nm → µm). |
| C4 | 0,25 | conclusion | Comparaison avec 7,6 µm et avec les autres méthodes. |

Erreurs typiques : [C2] Multiplie par β au lieu de diviser. ; [C3] Annonce 7,43 m. ; [C4] Pas de comparaison.

- [ ] grille validée

## Mostiglass, le vitrage moustiquaire rafraîchissant (6 pts) — `mostiglass-le-vitrage-moustiquaire-rafraichissant`
*Labolycée — Bac 2025 Amérique du Nord J2, exercice 3* — physique, Diffraction ; mécanique des fluides

**Contexte** : Vitrage perforé de fentes. Partie 1, diffraction par une fente de largeur ℓ : D = 3,00 m (u(D) = 0,01 m), λ = 650 nm, largeur de la tache centrale d = 6,0 mm (u(d) = 0,5 mm) ; θ = demi-angle de la tache centrale. Compatibilité : quotient |x − xref|/u(x) ; u(ℓ) = ℓ·√((u(d)/d)² + (u(D)/D)²) ; valeur de référence ℓ = 0,55 mm. Partie 2, effet Venturi : tunnel d'air chaud. Figure 5a (sans Mostiglass) : en régime permanent, T1 ≈ T2. Figure 5b (avec Mostiglass) : T1 ≈ 32 °C, T2 ≈ 27 °C. Données : v1 = 2,0 m/s ; ρair = 1,2 kg/m³ ; section du tunnel S0 = 4,0×10^−2 m² ; SA = 1,8×10^−3 m² (entrée des fentes) ; SB = 0,95×10^−3 m² (sortie) ; Dv = v·S ; Bernoulli horizontal : ½ρvA² + pA = ½ρvB² + pB ; T(K) = T(°C) + 273 ; ΔT/T = Δp/p avec T = température d'entrée en K et pA = 1,01×10^5 Pa.

### Q1 (0,5 pt)
**Énoncé** : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.

**Corrigé** : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ). |

Erreurs typiques : [C1] Dit que l'ouverture doit être très grande devant λ. ; [C1] Répond « il faut un laser ».

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.

**Corrigé** : θ = λ/ℓ (θ en radians).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | θ = λ/ℓ. |
| C2 | 0,25 | unite | θ en radians (ou les unités de λ et ℓ précisées). |

Erreurs typiques : [C1] θ = ℓ/λ. ; [C2] θ exprimé en degrés.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.

**Corrigé** : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | tan θ = (d/2)/D dans le triangle rectangle. |
| C2 | 0,25 | expression | θ ≈ d/(2D). |
| C3 | 0,25 | expression | Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d. |

Erreurs typiques : [C1] Utilise d au lieu de d/2 (obtient ℓ = λD/d). ; [C3] Recopie la formule finale sans la déduire.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : En déduire la valeur de la largeur ℓ de la fente.

**Corrigé** : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ℓ ≈ 6,5×10^−4 m. |
| C2 | 0,25 | unite | Conversions (nm, mm) et unité du résultat. |

Erreurs typiques : [C2] Oublie de convertir d en m. ; [C1] Oublie le facteur 2 (0,33 mm).

Tolérances : Cohérent avec la relation de Q3.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.

**Corrigé** : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès). |
| C2 | 0,25 | calcul | Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7. |
| C3 | 0,25 | conclusion | Comparaison à 2 (ou seuil usuel) : compatible. |

Erreurs typiques : [C3] Conclut à l'incompatibilité car 0,65 ≠ 0,55. ; [C1] Mélange mm et m dans les rapports. ; [C3] Compare le quotient à 1.

Tolérances : Seuil de 2 ou 3 accepté s'il est annoncé.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.

**Corrigé** : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Écarts lus : ≈ 0 sans, ≈ 5 °C avec. |
| C2 | 0,25 | conclusion | La Mostiglass rafraîchit l'air : intérêt confirmé. |

Erreurs typiques : [C1] Lit les températures pendant le régime transitoire. ; [C2] Ne conclut pas.

Tolérances : Écart entre 4 et 6 °C.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Justifier, par la conservation du débit volumique, que v1 = v2.

**Corrigé** : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | v1·S1 = v2·S2. |
| C2 | 0,25 | raisonnement | Section constante S0, donc v1 = v2. |

Erreurs typiques : [C2] Invoque Bernoulli au lieu du débit. ; [C1] Écrit v1/S1 = v2/S2.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Calculer vA et vB par la conservation du débit volumique.

**Corrigé** : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | v1·S0 = vA·SA = vB·SB. |
| C2 | 0,25 | calcul | vA ≈ 44 m/s. |
| C3 | 0,25 | calcul | vB ≈ 84 m/s. |

Erreurs typiques : [C1] Rapport des sections inversé (vitesses < 2 m/s). ; [C3] Erreur de puissance de 10 sur SB.

- [ ] grille validée

### Q9 (1,25 pt)
**Énoncé** : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)

**Corrigé** : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Δp = ½ρ(vA² − vB²). |
| C2 | 0,25 | calcul | Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi). |
| C3 | 0,25 | unite | T d'entrée convertie en K (≈ 305 K). |
| C4 | 0,25 | calcul | ΔT ≈ −9 K. |
| C5 | 0,25 | conclusion | Comparaison aux 5 °C et critique des hypothèses. |

Erreurs typiques : [C3] Utilise T = 32 (°C) dans ΔT/T. ; [C2] Signe positif, conclut à une hausse de pression. ; [C5] Pas de comparaison avec l'expérience.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Mouvement sur un plan incliné (5 pts) — `mouvement-sur-un-plan-incline`
*Labolycée — Bac 2026 Métropole J1 (sujet SI, partie sciences physiques), exercice A* — physique, 2e loi de Newton ; cinématique

**Contexte** : Mobile sur un plan incliné à θ = 30°, mouvement rectiligne selon Ox (axe le long du plan), référentiel terrestre galiléen, départ de O sans vitesse ; frottements non pris en compte dans le modèle. m = 0,275 kg ; g = 9,80 m/s². Modèle : ax = 4,92 m/s², ay = 0 ; vx = ax·t ; x = ½·ax·t². Mesures : figure 3a, x(0,3 s) ≈ 0,18 m ; figure 3b, v(t) est une droite passant par l'origine, avec v ≈ 1,9 m/s à t = 0,40 s.

### Q1 (0,75 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter le poids P et la réaction normale R du plan incliné.

**Corrigé** : P vertical vers le bas, R perpendiculaire au plan.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,75 | connaissance | Schéma correct. |

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Écrire la deuxième loi de Newton.

**Corrigé** : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | ΣF = m·a (vecteurs). |
| C2 | 0,25 | connaissance | Condition : référentiel galiléen. |

Erreurs typiques : [C1] Écrit ΣF = m·v. ; [C2] Oublie le référentiel galiléen.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.

**Corrigé** : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Projection de la 2e loi de Newton sur Oy. |
| C2 | 0,25 | lecture | ay = 0 dans la modélisation. |
| C3 | 0,25 | conclusion | Résultante portée par Ox. |

Erreurs typiques : [C1] Justifie par « le mobile descend » sans utiliser la loi. ; [C3] Conclut que la résultante est verticale.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Calculer x à t = 0,3 s avec la modélisation.

**Corrigé** : x = ½×4,92×0,3² ≈ 0,22 m.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | x ≈ 0,22 m. |
| C2 | 0,25 | unite | Unité et chiffres significatifs. |

Erreurs typiques : [C1] Oublie le carré de t (0,74 m). ; [C1] Oublie le ½.

- [ ] grille validée

### Q5 (1 pt)
**Énoncé** : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.

**Corrigé** : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | x ≈ 0,18 m. |
| C2 | 0,25 | raisonnement | Comparaison avec 0,22 m. |
| C3 | 0,25 | raisonnement | Valeur mesurée plus petite que le modèle. |
| C4 | 0,25 | conclusion | Explication par les frottements négligés. |

Erreurs typiques : [C1] Lit la vitesse sur la figure 3b. ; [C4] Attribue l'écart à g mal connu.

Tolérances : 0,17 à 0,19 m.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Déterminer graphiquement l'accélération avec la figure 3b.

**Corrigé** : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | a = coefficient directeur de v(t). |
| C2 | 0,25 | lecture | Lecture de deux points de la droite. |
| C3 | 0,25 | calcul | a ≈ 4,8 m/s². |

Erreurs typiques : [C1] Calcule v/t en un seul point lu sur la figure 3a. ; [C3] Unité m/s.

Tolérances : 4,6 à 5,0 m/s².

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.

**Corrigé** : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison 4,8 vs 4,92. |
| C2 | 0,25 | conclusion | Pas exactement la même valeur. |
| C3 | 0,25 | conclusion | Explication par les frottements. |

Erreurs typiques : [C2] Affirme que c'est exactement la même valeur. ; [C3] Explique par la masse du mobile.

Tolérances : Cohérent avec Q6.

- [ ] grille validée

## Ne jamais mélanger eau de Javel et acide (9 pts) — `ne-jamais-melanger-eau-de-javel-et-acide`
*Labolycée — Bac 2024 Asie J1, exercice 1* — chimie, Acide-base ; oxydoréduction ; titrage ; cinétique

**Contexte** : Eau de Javel : pH entre 11,5 et 12,5 ; couple HClO/ClO−, pKA = 7,5 ; C0(ClO−) = 0,40 mol/L. Mélange de 1 L d'eau de Javel et de 1 L d'acide chlorhydrique : solution Sm de pH ≈ 0. Couples HClO/Cl2 (HClO oxydant) et Cl2/Cl− (Cl− réducteur). Réaction : Cl− + HClO + H3O+ ⇄ Cl2(g) + 2H2O, supposée totale, HClO limitant (0,40 mol). Vm(Cl2) = 24 L/mol à 20 °C sous 1 atm. Acide chlorhydrique commercial : M(HCl) = 36,5 g/mol, w = 23 %, ρ = 1 120,0 g/L. Titrage : solution S = acide commercial dilué 500 fois (1,0 L) ; VS = 20,0 mL titrés par la soude Cb = 2,0×10^−2 mol/L ; document 2 : maximum de dpH/dVb à Véq = 14,0 mL. Dégradation de l'eau de Javel : 2ClO− + 2H2O → 2Cl− + O2 + 2H2O ; « à conserver au frais ». Document 3 : C(ClO−) décroît depuis 0,40 mol/L ; à 30 °C, C = 0,20 mol/L au bout d'environ 100 jours ; la décroissance est plus rapide à 35 °C et plus lente à 20 °C ; à 20 °C, après 540 jours, C ≈ 0,05 mol/L. La bouteille de l'étudiant était ouverte depuis 18 mois à 20 °C.

### Q1 (0,5 pt)
**Énoncé** : Représenter le diagramme de prédominance du couple HClO/ClO−.

**Corrigé** : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Frontière à pH = pKA = 7,5. |
| C2 | 0,25 | raisonnement | HClO à gauche, ClO− à droite. |

Erreurs typiques : [C2] Inverse acide et base.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Indiquer l'espèce prédominante dans l'eau de Javel.

**Corrigé** : pH ≈ 12 > 7,5 : ClO− prédomine.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5. |
| C2 | 0,25 | conclusion | ClO− prédomine. |

Erreurs typiques : [C2] Répond HClO. ; [C1] Affirme sans comparer au pKA.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.

**Corrigé** : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison pH ≪ pKA. |
| C2 | 0,25 | conclusion | HClO largement majoritaire. |

Erreurs typiques : [C1] Compare au pH de l'eau de Javel.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.

**Corrigé** : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Cl2 + 2e− = 2Cl−. |
| C2 | 0,25 | equation | Conservation de Cl, O, H dans la demi-équation de HClO. |
| C3 | 0,25 | equation | Conservation de la charge (2H+, 2e−). |

Erreurs typiques : [C2] Oublie le coefficient 2 devant HClO. ; [C3] Électrons du mauvais côté.

Tolérances : Écriture avec H3O+ acceptée.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.

**Corrigé** : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Combinaison avec élimination des électrons. |
| C2 | 0,25 | equation | Simplification jusqu'à l'équation donnée. |

Erreurs typiques : [C1] Additionne sans éliminer les électrons.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.

**Corrigé** : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | HClO limitant, stœchiométrie 1:1. |
| C2 | 0,25 | conclusion | n(Cl2) = 0,40 mol. |

Erreurs typiques : [C1] Divise par 2 (0,20 mol).

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).

**Corrigé** : V = n·Vm = 0,40×24 = 9,6 L.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | V = n·Vm. |
| C2 | 0,25 | calcul | 9,6 L. |

Erreurs typiques : [C1] V = n/Vm.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.

**Corrigé** : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Masse de HCl dans 1 L = w·ρ. |
| C2 | 0,25 | expression | CA = w·ρ/M. |
| C3 | 0,25 | calcul | ≈ 7,1 mol/L. |

Erreurs typiques : [C1] Utilise w = 23 au lieu de 0,23. ; [C2] Oublie ρ.

- [ ] grille validée

### Q9 (0,25 pt)
**Énoncé** : Écrire l'équation support du titrage.

**Corrigé** : H3O+ + HO− → 2H2O.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | H3O+ + HO− → 2H2O. |

Erreurs typiques : [C1] Fait réagir Cl−.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).

**Corrigé** : VA = 1,0 L/500 = 2,0 mL.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Conservation de la matière : VA = V/500. |
| C2 | 0,25 | calcul | 2,0 mL. |

Erreurs typiques : [C2] Erreur de conversion (0,2 mL).

- [ ] grille validée

### Q11 (0,75 pt)
**Énoncé** : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.

**Corrigé** : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Pipette jaugée de 2,0 mL. |
| C2 | 0,25 | connaissance | Fiole jaugée de 1 L. |
| C3 | 0,25 | connaissance | Étapes : compléter au trait de jauge, homogénéiser. |

Erreurs typiques : [C1] Prélève à l'éprouvette. ; [C3] Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

- [ ] grille validée

### Q12 (1 pt)
**Énoncé** : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)

**Corrigé** : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Véq = 14,0 mL. |
| C2 | 0,25 | raisonnement | Relation à l'équivalence (1:1). |
| C3 | 0,25 | raisonnement | Facteur de dilution 500. |
| C4 | 0,25 | conclusion | CA ≈ 7,0 mol/L : conforme à Q8. |

Erreurs typiques : [C3] Oublie la dilution. ; [C1] Lit Véq au pH = 7 de façon imprécise.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q13 (0,75 pt)
**Énoncé** : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».

**Corrigé** : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition (x = xf/2). |
| C2 | 0,25 | raisonnement | Réaction totale : C = C0/2 = 0,20 mol/L. |
| C3 | 0,25 | lecture | t1/2 ≈ 100 jours. |

Erreurs typiques : [C2] Lit l'abscisse où C = 0,20 sur une autre courbe. ; [C1] « Moitié de la durée totale ».

- [ ] grille validée

### Q14 (0,5 pt)
**Énoncé** : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.

**Corrigé** : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Comparaison des t1/2 des trois courbes. |
| C2 | 0,25 | conclusion | Plus la température est élevée, plus la réaction est rapide. |

Erreurs typiques : [C2] Conclusion inversée.

- [ ] grille validée

### Q15 (0,25 pt)
**Énoncé** : Justifier la recommandation « à conserver au frais ».

**Corrigé** : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Basse température : dégradation ralentie. |

Erreurs typiques : [C1] Invoque l'évaporation du produit.

- [ ] grille validée

### Q16 (0,5 pt)
**Énoncé** : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.

**Corrigé** : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | C ≈ 0,05 mol/L après environ 540 jours à 20 °C. |
| C2 | 0,25 | raisonnement | Moins de ClO−, donc moins de Cl2 formé. |

Erreurs typiques : [C1] Utilise la courbe à 35 °C. ; [C2] Pas de lien avec la quantité de Cl2.

- [ ] grille validée

## Performances des bolomètres de Planck (5 pts) — `performances-des-bolometres-de-planck`
*Labolycée — Bac 2025 Polynésie J1, exercice 3* — physique, Thermodynamique ; ondes électromagnétiques

**Contexte** : Fond diffus cosmologique (CMB) de température TCMB = 2,725 K ; bolomètre sensible à f0 = 217 GHz ; c = 3,00×10^8 m/s. Domaines : infrarouge de 0,8 µm à 1 mm (le tableau écrit « 0,8 à 1 mm ») ; micro-ondes de 1 à 300 mm ; radio de 0,1 à 1 km. P = σ·T^4·S, σ = 5,67×10^−8 W·m^−2·K^−4 ; SCMB = 9,93×10^−8 m² ; un filtre sélectionne 25,2 % de la puissance. Psyst = −(T − T0)/Rth, puissance reçue par un système à la température T en contact avec un thermostat à T0. Partie sensible à la température T, thermostat plus froid à TT. Équation : dT/dt + T/(Rcontact·Cbolo) = PCMB/Cbolo + TT/(Rcontact·Cbolo). TT = 0,100 K ; Rcontact = 3,75×10^9 K/W ; Cbolo = 0,40×10^−12 J/K ; 1 W = 1 J/s. Solution : T(t) = TT + T1·(1 − e^(−t/τ)). Mesure fiable après 5τ ; chaque zone du ciel est balayée pendant 14 ms.

### Q1 (0,5 pt)
**Énoncé** : Calculer la longueur d'onde λ0 associée à f0 et nommer le domaine du spectre.

**Corrigé** : λ0 = c/f0 = 3,00×10^8/217×10^9 ≈ 1,38×10^−3 m = 1,38 mm : micro-ondes.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | λ0 ≈ 1,38 mm. |
| C2 | 0,25 | lecture | Domaine des micro-ondes. |

Erreurs typiques : [C1] Oublie le facteur 10^9 des GHz. ; [C2] Annonce l'infrarouge.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Montrer que la puissance reçue à travers le filtre vaut PCMB = 7,82×10^−14 W.

**Corrigé** : PCMB = 0,252×σ·T^4·S = 0,252×5,67×10^−8×2,725^4×9,93×10^−8 ≈ 7,82×10^−14 W.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | PCMB = 0,252·σ·T^4·S. |
| C2 | 0,25 | calcul | ≈ 7,82×10^−14 W. |

Erreurs typiques : [C1] Oublie le facteur 0,252. ; [C2] T au carré au lieu de la puissance 4.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.

**Corrigé** : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | PT = −(T − TT)/Rcontact. |
| C2 | 0,25 | raisonnement | T > TT (thermostat plus froid). |
| C3 | 0,25 | conclusion | PT < 0 : énergie cédée par la partie sensible. |

Erreurs typiques : [C1] Oublie le signe moins. ; [C3] Interprète PT < 0 comme une énergie reçue.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.

**Corrigé** : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Somme des puissances reçues × Δt. |
| C2 | 0,25 | expression | Qtot = (PCMB − (T − TT)/Rcontact)·Δt. |

Erreurs typiques : [C2] Oublie Δt. ; [C2] Signe + devant (T − TT)/Rcontact.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.

**Corrigé** : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | ΔU = W + Q avec les grandeurs nommées. |
| C2 | 0,25 | unite | Unité : joule. |

Erreurs typiques : [C1] Écrit ΔU = W − Q sans convention. ; [C2] Unité en watts.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.

**Corrigé** : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | K·W^−1·J·K^−1 = J/W. |
| C2 | 0,25 | raisonnement | W = J/s donc unité s. |
| C3 | 0,25 | calcul | τ = 1,5×10^−3 s. |

Erreurs typiques : [C3] Erreur de puissance de 10 (1,5 s). ; [C2] Ne conclut pas sur la seconde.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Donner l'expression de T1 et sa valeur.

**Corrigé** : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Régime permanent ou limite t → ∞. |
| C2 | 0,25 | expression | T1 = Rcontact·PCMB. |
| C3 | 0,25 | calcul | T1 ≈ 2,9×10^−4 K. |

Erreurs typiques : [C2] T1 = Rcontact·PCMB + TT. ; [C2] T1 = PCMB/Rcontact.

Méthodes alternatives : Injecter la solution dans l'équation différentielle et identifier.

- [ ] grille validée

### Q8 (0,75 pt)
**Énoncé** : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).

**Corrigé** : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | 5τ = 7,5 ms. |
| C2 | 0,25 | raisonnement | Comparaison avec 14 ms. |
| C3 | 0,25 | conclusion | Mesure fiable. |

Erreurs typiques : [C2] Compare τ (et non 5τ) à 14 ms. ; [C3] Conclut non fiable.

Tolérances : Cohérent avec la valeur de τ trouvée en Q6.

- [ ] grille validée

## Physique et raccordements routiers (5 pts) — `physique-et-raccordement-routier`
*Labolycée — Bac 2025 Amérique du Nord J1, exercice 2* — physique, 2e loi de Newton ; repère de Frenet ; Python

**Contexte** : Une clothoïde raccorde une ligne droite à un arc de cercle : l'accélération y augmente linéairement avec le temps jusqu'à une valeur maximale constante sur l'arc de cercle. Figure 2 : sur la portion rectiligne OP, l'accélération est nulle. Référentiel terrestre galiléen. Véhicule assimilé à un point M, vitesse de norme constante v = 15,0 m/s. Programme Python : lignes 11 et 12, vx.append((x[i+1]-x[i])/dt) et vy.append((y[i+1]-y[i])/dt). Tableau (t en s ; a en m/s²) : 1,50 → 0,1587 ; 3,00 → 0,3218 ; 4,50 → 0,4824 ; 6,00 → 0,6411 ; 7,50 → 0,8070 ; 9,00 → 0,9506. Arc de cercle de centre C et de rayon r = 75,0 m. Forces : poids P, réaction R de la chaussée, frottement f (dans le plan vertical perpendiculaire à la route) ; cinq schémas proposés, seul le schéma 5 montre P et R qui se compensent et f dirigée vers C. Véhicule de 1 200 kg : f maximale de 10 400 N sur chaussée sèche et de 7 200 N sur chaussée humide. Plusieurs panneaux de limitation de vitesse sont proposés.

### Q1 (0,5 pt)
**Énoncé** : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.

**Corrigé** : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | a = 0. |
| C2 | 0,25 | conclusion | Mouvement rectiligne uniforme. |

Erreurs typiques : [C2] Annonce un mouvement circulaire. ; [C2] Dit « uniforme » sans « rectiligne ».

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.

**Corrigé** : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Dérivée discrète de vx : (vx[i+1] − vx[i])/dt. |
| C2 | 0,25 | expression | Idem pour vy, avec une syntaxe cohérente avec le programme. |

Erreurs typiques : [C1] Utilise x au lieu de vx. ; [C1] Multiplie par dt au lieu de diviser.

Tolérances : Petites erreurs de syntaxe Python tolérées si la formule est juste.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.

**Corrigé** : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Méthode : rapport a/t, ou tracé de a(t). |
| C2 | 0,25 | calcul | a/t ≈ 0,107 pour toutes les valeurs. |
| C3 | 0,25 | conclusion | Proportionnalité, donc augmentation linéaire. |

Erreurs typiques : [C1] Dit seulement « a augmente quand t augmente ». ; [C2] Ne calcule qu'un seul rapport.

Méthodes alternatives : Écarts constants entre valeurs successives (≈ 0,16 m/s² toutes les 1,5 s).

- [ ] grille validée

### Q4 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Tracer les vecteurs uN et uT du repère de Frenet en M (annexe).

**Corrigé** : uT tangent dans le sens du mouvement, uN vers le centre C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Vecteurs correctement orientés. |

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.

**Corrigé** : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Expression générale de a dans Frenet. |
| C2 | 0,25 | raisonnement | v constante ⇒ dv/dt = 0. |

Erreurs typiques : [C1] Inverse les composantes normale et tangentielle. ; [C2] Affirme sans justifier.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).

**Corrigé** : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | a = 3,00 m/s². |
| C2 | 0,25 | conclusion | Longueur 3,0 cm, dirigé vers C. |

Erreurs typiques : [C1] Calcule v/r = 0,2 m/s². ; [C2] Oriente le vecteur vers l'extérieur du virage.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.

**Corrigé** : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | 2e loi de Newton : somme des forces = m·a. |
| C2 | 0,25 | raisonnement | P et R se compensent, donc f = m·a dirigée vers C. |
| C3 | 0,25 | conclusion | Schéma 5. |

Erreurs typiques : [C2] Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »). ; [C3] Choisit un schéma où P et R ne se compensent pas.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)

**Corrigé** : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Condition m·v²/r ≤ fmax. |
| C2 | 0,25 | expression | vmax = √(r·fmax/m). |
| C3 | 0,25 | calcul | vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h. |
| C4 | 0,25 | conclusion | Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable). |

Erreurs typiques : [C4] Choisit d'après la chaussée sèche (90 km/h). ; [C3] Oublie la conversion m/s → km/h. ; [C2] Oublie la racine carrée.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Phytoremédiation (5 pts) — `phytoremediation`
*Labolycée — Bac 2026 Asie J2, exercice 3* — chimie, Titrage indirect ; oxydoréduction

**Contexte** : Dépollution d'un sol viticole contenant du cuivre. M(Cu) = 63,5 g/mol ; teneur limite pour l'agriculture biologique mt = 150 mg/kg de terre ; masse de cuivre extraite par cycle de culture me = 90 mg/kg. Protocole : 1 kg de terre dans 1 L d'eau, filtration, solution S0 (1 L). V1 = 50,0 mL de S0 + iodure de potassium en excès : 2Cu2+ + 4I− → 2CuI(s) + I2. Le diiode est titré par le thiosulfate c2 = 2,0×10^−2 mol/L : I2 + 2S2O3^2− → 2I− + S4O6^2− ; VE = 15,0 mL.

### Q1 (0,5 pt)
**Énoncé** : Définir l'équivalence d'un titrage.

**Corrigé** : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Réactifs introduits dans les proportions stœchiométriques. |

Erreurs typiques : [C1] « Quand la solution change de couleur ». ; [C1] « Quand les quantités des deux réactifs sont égales ».

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.

**Corrigé** : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−. |
| C2 | 0,25 | connaissance | I2 oxydant (capte des électrons). |
| C3 | 0,25 | connaissance | S2O3^2− réducteur (cède des électrons). |

Erreurs typiques : [C2] Inverse oxydant et réducteur. ; [C1] Demi-équations non équilibrées en charges.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).

**Corrigé** : n1(I2) = nE(S2O3^2−)/2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | expression | n(I2) = n(S2O3^2−)/2. |

Erreurs typiques : [C1] n(I2) = 2·n(S2O3^2−). ; [C1] n(I2) = n(S2O3^2−).

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Écrire la relation entre n1(I2) formé et n0(Cu2+) présents dans V1.

**Corrigé** : 2 Cu2+ donnent 1 I2 (I− en excès) : n0(Cu2+) = 2·n1(I2).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Cu2+ limitant (I− en excès). |
| C2 | 0,25 | raisonnement | Lecture des coefficients 2 et 1. |
| C3 | 0,25 | expression | n0(Cu2+) = 2·n1(I2). |

Erreurs typiques : [C3] n1(I2) = 2·n0(Cu2+). ; [C1] Ne précise pas le réactif limitant.

Méthodes alternatives : Tableau d'avancement.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : En déduire que n0(Cu2+) = 3,0×10^−4 mol.

**Corrigé** : n0 = 2·n1 = 2×nE/2 = c2·VE = 2,0×10^−2×15,0×10^−3 = 3,0×10^−4 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Combinaison : n0 = c2·VE. |
| C2 | 0,25 | calcul | 3,0×10^−4 mol (VE en L). |

Erreurs typiques : [C2] VE laissé en mL. ; [C1] Facteur 2 mal placé (7,5×10^−5 mol).

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Calculer la masse de cuivre présente dans 1 kg de terre.

**Corrigé** : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Facteur 20 (1 L / 50 mL). |
| C2 | 0,25 | expression | m = n·M. |
| C3 | 0,25 | calcul | ≈ 0,38 g. |

Erreurs typiques : [C1] Oublie le facteur 20 (19 mg). ; [C2] m = n/M.

- [ ] grille validée

### Q7 (1,25 pt)
**Énoncé** : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)

**Corrigé** : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Masse à extraire = masse présente − 150 mg. |
| C2 | 0,25 | unite | Mêmes unités (mg/kg). |
| C3 | 0,25 | calcul | N ≈ 2,6. |
| C4 | 0,25 | raisonnement | Arrondi à l'entier supérieur. |
| C5 | 0,25 | conclusion | Nmin = 3. |

Erreurs typiques : [C1] Divise 381 par 90 sans retirer 150 (≈ 4,2). ; [C4] Arrondit à 2. ; [C2] Mélange g et mg.

Tolérances : Cohérent avec Q6. ; Démarche partielle valorisée.

- [ ] grille validée

## Points de règlement au tennis de table (11 pts) — `points-de-reglement-au-tennis-de-table`
*Labolycée — Bac 2024 Amérique du Nord J2, exercice 1 (symboles de la figure 6 reconstitués)* — physique, Chute libre ; énergie ; effet Doppler ; Python

**Contexte** : Balle de 2,7 g, diamètre 40 mm ; g = 9,81 N/kg. Article 2.6.2 : la balle lancée verticalement doit s'élever d'au moins 16 cm. Article 2.1.3 : lâchée de 30 cm, la balle doit rebondir d'environ 23 cm. Balle ponctuelle M, frottements négligés, référentiel terrestre galiléen, axes Ox horizontal et Oy vertical vers le haut. Figure 2 : la chronophotographie du lancer montre un mouvement vertical vers le haut. Figure 3 : v(t) est une droite décroissante passant par A(0 ms ; 3,2 m/s) et B(300 ms ; 0,2 m/s). À t = 0, M est en O avec la vitesse v0. Programme python 1, ligne 6 : v_0 = np.sqrt(2*g*h_max) ; python 2, ligne 8 à compléter : v_ini = … (en km/h). Figure 6 (chute depuis 30 cm puis rebond à t = 0,24 s) : pendant la chute, les ronds (⚫) croissent depuis 0, les triangles (▲) décroissent et les carrés (■) restent constants. Après le rebond : t = 0,27 s : Ec = 5,4 mJ, Epp = 1,3 mJ ; t = 0,29 s : Ec = 4,5 mJ, Epp = 2,2 mJ ; t = 0,32 s : Ec = Epp = 3,4 mJ. Cinémomètre Doppler placé face au joueur : f0 = 24,125 GHz ; |Δf| = 2·f0·v/c ; mesure |Δf| = 4 470 Hz ; record du monde du smash : 112,5 km/h.

### Q1 (0,5 pt)
**Énoncé** : Exprimer les composantes ax et ay de l'accélération de M.

**Corrigé** : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | 2e loi de Newton avec le poids seul. |
| C2 | 0,25 | expression | ax = 0 ; ay = −g. |

Erreurs typiques : [C2] ay = +g.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.

**Corrigé** : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Mouvement vertical : vx = 0. |
| C2 | 0,25 | raisonnement | v = √(vx² + vy²) = vy. |

Erreurs typiques : [C1] Dit que vx est constante non nulle. ; [C2] Affirmation sans justification.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : En déduire que v(t) = −g·t + v0.

**Corrigé** : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | dvy/dt = −g. |
| C2 | 0,25 | expression | Primitivation. |
| C3 | 0,25 | raisonnement | Condition initiale v(0) = v0. |

Erreurs typiques : [C3] Oublie la constante. ; [C1] Signe de g faux.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Justifier sans calcul que ce modèle est en accord avec la figure 3.

**Corrigé** : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Points alignés sur une droite décroissante. |
| C2 | 0,25 | raisonnement | Lien pente ↔ −g et ordonnée à l'origine ↔ v0. |

Erreurs typiques : [C2] Parle d'une fonction linéaire passant par l'origine. ; [C1] Calcule au lieu de justifier.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : En déduire une valeur de g.

**Corrigé** : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | g = −pente. |
| C2 | 0,25 | lecture | Deux points bien choisis sur la droite. |
| C3 | 0,25 | calcul | g ≈ 10 m/s² (ms convertis). |

Erreurs typiques : [C3] Garde t en ms (g = 0,01). ; [C1] Donne g négatif.

Tolérances : 9,5 à 10,5 m/s².

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.

**Corrigé** : Frottements de l'air négligés, imprécision du pointage…

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Une origine pertinente (frottements, pointage, lecture). |

Erreurs typiques : [C1] Dit que g change avec la masse de la balle.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Montrer que y(t) = −½·g·t² + v0·t.

**Corrigé** : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | dy/dt = v(t). |
| C2 | 0,25 | expression | Primitivation correcte (facteur ½). |
| C3 | 0,25 | raisonnement | Condition initiale y(0) = 0. |

Erreurs typiques : [C2] Oublie le ½. ; [C3] Pas de constante.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).

**Corrigé** : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Au sommet, v = 0 ⇒ tmax = v0/g. |
| C2 | 0,25 | expression | hmax = v0²/(2g). |
| C3 | 0,25 | expression | v0 = √(2g·hmax). |
| C4 | 0,25 | lecture | Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée). |

Erreurs typiques : [C1] Prend y = 0 au sommet. ; [C2] Erreur algébrique : hmax = v0²/g.

Méthodes alternatives : Conservation de l'énergie mécanique : ½mv0² = m·g·hmax.

- [ ] grille validée

### Q9 (0,25 pt)
**Énoncé** : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.

**Corrigé** : h_max = 0.16 (m).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | 0,16 (en m). |

Erreurs typiques : [C1] Saisit 16.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Calculer la valeur minimale de v0 affichée.

**Corrigé** : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ≈ 1,8. |
| C2 | 0,25 | unite | m/s. |

Erreurs typiques : [C1] Avec h = 16 : 17,7 m/s. ; [C1] Oublie la racine.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.

**Corrigé** : v_ini = 3.6*v_0

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | expression | Multiplication par 3,6. |

Erreurs typiques : [C1] Divise par 3,6. ; [C1] Multiplie par 3 600.

- [ ] grille validée

### Q12 (0,75 pt)
**Énoncé** : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.

**Corrigé** : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | ⚫ = Ec (vitesse croissante depuis 0). |
| C2 | 0,25 | raisonnement | ▲ = Epp (altitude décroissante). |
| C3 | 0,25 | raisonnement | ■ = Em (constante). |

Erreurs typiques : [C1] Inverse Ec et Epp. ; [C3] Associe sans justifier.

- [ ] grille validée

### Q13 (0,75 pt)
**Énoncé** : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.

**Corrigé** : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Relevé de plusieurs couples (Ec, Epp). |
| C2 | 0,25 | calcul | Em = Ec + Epp ≈ 6,7 mJ à chaque date. |
| C3 | 0,25 | conclusion | Conservation vérifiée. |

Erreurs typiques : [C1] Un seul point utilisé. ; [C2] Calcule Ec − Epp.

- [ ] grille validée

### Q14 (1 pt)
**Énoncé** : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)

**Corrigé** : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Au sommet, Ec = 0 et Em = Epp. |
| C2 | 0,25 | expression | h' = Em/(m·g). |
| C3 | 0,25 | calcul | h' ≈ 25 cm (masse en kg, mJ en J). |
| C4 | 0,25 | conclusion | Comparaison aux 23 cm du règlement. |

Erreurs typiques : [C3] Masse en g (h' = 0,25 mm). ; [C4] Pas de comparaison.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q15 (0,5 pt)
**Énoncé** : Expliquer pourquoi la situation illustre l'effet Doppler.

**Corrigé** : L'onde émise est réfléchie par la balle en mouvement par rapport au récepteur : la fréquence reçue diffère de la fréquence émise.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Réflexion sur un objet en mouvement. |
| C2 | 0,25 | connaissance | Fréquence reçue différente de la fréquence émise. |

Erreurs typiques : [C1] Dit que c'est le cinémomètre qui bouge.

- [ ] grille validée

### Q16 (0,5 pt)
**Énoncé** : Déterminer le signe du décalage Doppler quand la balle s'approche du cinémomètre.

**Corrigé** : À l'approche, fR > f0 : Δf = fR − f0 > 0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Fréquence reçue plus grande à l'approche. |
| C2 | 0,25 | conclusion | Δf > 0 (avec la convention fR − f0). |

Erreurs typiques : [C2] Δf < 0.

Tolérances : Convention inverse acceptée si elle est explicitée.

- [ ] grille validée

### Q17 (0,5 pt)
**Énoncé** : Calculer la vitesse de ce smash (|Δf| = 4 470 Hz).

**Corrigé** : v = |Δf|·c/(2f0) = 4 470×3,00×10^8/(2×24,125×10^9) ≈ 27,8 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | v = Δf·c/(2f0). |
| C2 | 0,25 | calcul | ≈ 27,8 m/s. |

Erreurs typiques : [C1] Oublie le facteur 2. ; [C2] GHz non convertis.

- [ ] grille validée

### Q18 (0,5 pt)
**Énoncé** : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).

**Corrigé** : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Conversion ≈ 100 km/h. |
| C2 | 0,25 | conclusion | Même ordre de grandeur. |

Erreurs typiques : [C1] Compare des m/s à des km/h. ; [C2] Confond ordre de grandeur et égalité.

Tolérances : Cohérent avec Q17.

- [ ] grille validée

## Radar pédagogique équipé d'un panneau solaire (6 pts) — `radar-pedagogique-equipe-d-un-panneau-solaire`
*Labolycée — Bac 2025 Centres étrangers 1 J1, exercice 2* — physique, Photovoltaïque ; effet Doppler ; cinématique

**Contexte** : Panneau photovoltaïque 850 mm × 950 mm, rendement annoncé 20 % ; Plum = E×S ; éclairement moyen E = 600 W/m². Figure 3 : sur la courbe P(U) à 600 W/m², le maximum vaut 100 W. Modèle de radar en classe : émetteur et récepteur d'ultrasons fixes, plaque sur un chariot à vitesse constante. Température 21,0 °C, donc v(son) = 344,25 m/s (tableau). Δf = 2·fE·vchariot/v. Chronophotographie (figure 7) : 13 intervalles entre t0 = 0 et t13 = 0,429 s ; positions x6 = 19,8 cm, x8 = 26,2 cm, x10 = 32,8 cm, x12 = 39,3 cm. Figure 8a (courbe A) : points à peu près constants autour de 0,096 m/s ; figure 8b (courbe B) : droite passant par l'origine et par le point (0,25 s ; 0,024 m). Figure 9 (chariot immobile) : 5 périodes du signal reçu entre 20 µs et 138 µs. Chariot en mouvement vers le radar : Δf = 22,7 Hz.

### Q1 (0,5 pt)
**Énoncé** : Justifier, avec la figure 3, que la puissance électrique maximale vaut Pm = 100 W dans les conditions d'éclairement du radar.

**Corrigé** : L'éclairement est de 600 W/m² ; sur la courbe P(U) correspondant à 600 W/m², le maximum vaut 100 W.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Choix de la courbe à 600 W/m². |
| C2 | 0,25 | lecture | Maximum de P lu à 100 W. |

Erreurs typiques : [C1] Lit la courbe I(U) au lieu de P(U). ; [C1] Utilise la courbe d'un autre éclairement.

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Calculer le rendement η du panneau. Conclure.

**Corrigé** : η = Pm/(E·S) = 100/(600×0,850×0,950) ≈ 0,206 = 20,6 % ≈ 20 % annoncé.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | η = Pm/(E·S). |
| C2 | 0,25 | calcul | ≈ 21 % (surface en m²). |
| C3 | 0,25 | conclusion | Conforme à la valeur annoncée. |

Erreurs typiques : [C2] Dimensions laissées en mm. ; [C1] Rapport inversé.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Décrire qualitativement l'effet Doppler.

**Corrigé** : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Décalage de fréquence dû au mouvement relatif. |
| C2 | 0,25 | connaissance | Sens du décalage (rapprochement → fréquence plus élevée). |

Erreurs typiques : [C2] Inverse le sens du décalage. ; [C1] Parle d'un changement de vitesse de l'onde.

- [ ] grille validée

### Q4 (1 pt)
**Énoncé** : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.

**Corrigé** : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−2/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−2/0,066 ≈ 9,85×10^−2 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6). |
| C2 | 0,25 | calcul | Intervalle de temps 2×0,429/13 ≈ 0,066 s. |
| C3 | 0,25 | calcul | v7 ≈ 9,7×10^−2 m/s. |
| C4 | 0,25 | calcul | v11 ≈ 9,9×10^−2 m/s. |

Erreurs typiques : [C2] Prend 0,429 s comme intervalle. ; [C1] Divise x7 par t7. ; [C3] Garde les positions en cm sans le dire.

Tolérances : Résultat en cm/s accepté s'il est cohérent.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).

**Corrigé** : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | A = vx justifié (valeurs proches de Q4, constantes). |
| C2 | 0,25 | raisonnement | B = x justifié (croissante). |
| C3 | 0,25 | lecture | Justification appuyée sur les valeurs des figures. |

Erreurs typiques : [C1] Inverse A et B. ; [C3] Associe sans justification.

- [ ] grille validée

### Q6 (0,75 pt)
**Énoncé** : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.

**Corrigé** : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Méthode : coefficient directeur de x(t) ou moyenne de vx. |
| C2 | 0,25 | lecture | Point de lecture correct (0,25 s ; 0,024 m). |
| C3 | 0,25 | calcul | ≈ 9,6×10^−2 m/s. |

Erreurs typiques : [C2] Lecture d'un point hors de la droite. ; [C3] Calcule t/x.

Tolérances : 9 à 10×10^−2 m/s.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.

**Corrigé** : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | TR ≈ 23,6 µs (mesure sur plusieurs périodes). |
| C2 | 0,25 | calcul | f = 1/T ≈ 42 kHz. |
| C3 | 0,25 | raisonnement | Chariot immobile : fE = fR. |

Erreurs typiques : [C1] Mesure une seule période imprécisément (ou 138 µs/5). ; [C3] Ne justifie pas l'égalité fE = fR.

- [ ] grille validée

### Q8 (1 pt)
**Énoncé** : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.

**Corrigé** : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | vchariot = Δf·v/(2fE). |
| C2 | 0,25 | lecture | v = 344,25 m/s à 21 °C. |
| C3 | 0,25 | calcul | ≈ 9,3×10^−2 m/s. |
| C4 | 0,25 | conclusion | Comparaison : valeurs proches. |

Erreurs typiques : [C2] Utilise c = 3,00×10^8 m/s. ; [C1] Oublie le facteur 2. ; [C4] Pas de comparaison.

- [ ] grille validée

## Satellites de communication (6 pts) — `satellites-de-communication`
*Labolycée — Bac 2026 Asie J1, exercice 2* — physique, Satellites, lois de Kepler

**Contexte** : Satellite de masse m sur orbite circulaire géostationnaire d'altitude h, soumis uniquement à la force gravitationnelle de la Terre (centre O, masse MT, rayon RT). Repère de Frenet (S, uN, uT). Document : les satellites géostationnaires survolent toujours la même zone (antenne fixe, large couverture, peu de satellites suffisent) ; les satellites LEO (400 à 1 000 km) ont un délai de transmission plus court mais il en faut des milliers (encombrement, pannes, débris, impact environnemental). Figure 1 : T² en fonction de r³ est une droite passant par l'origine, coefficient directeur k = 9,85×10^−14 s²·m^−3. Données : G = 6,67×10^−11 SI ; RT = 6,38×10^3 km ; période de rotation de la Terre TT = 23 h 56 min 4 s ; c = 3,00×10^8 m/s.

### Q1 (0,25 pt)
**Énoncé** : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.

**Corrigé** : Le référentiel géocentrique.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Référentiel géocentrique. |

Erreurs typiques : [C1] Répond « référentiel terrestre ». ; [C1] Répond « héliocentrique ».

- [ ] grille validée

### Q2 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Compléter le schéma de l'annexe en représentant la force gravitationnelle FOS.

**Corrigé** : Vecteur appliqué en S, dirigé de S vers O.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Vecteur en S orienté vers O. |

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.

**Corrigé** : FOS = G·m·MT/(RT + h)² · uN.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Norme G·m·MT/(RT + h)² (distance RT + h, au carré). |
| C2 | 0,25 | expression | Direction et sens : +uN (vers le centre). |

Erreurs typiques : [C1] Utilise h² au lieu de (RT + h)². ; [C2] Écrit −uN ou uT. ; [C1] Distance non élevée au carré.

- [ ] grille validée

### Q4 (1 pt)
**Énoncé** : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.

**Corrigé** : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système, référentiel galiléen, 2e loi de Newton appliquée. |
| C2 | 0,25 | expression | a = G·MT/(RT+h)² · uN. |
| C3 | 0,25 | connaissance | Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT. |
| C4 | 0,25 | conclusion | Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme. |

Erreurs typiques : [C3] Confond les composantes : (dv/dt) sur uN. ; [C4] Affirme « uniforme car circulaire » sans identification. ; [C1] Oublie de préciser le système et le référentiel.

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Définir la période de révolution T du satellite.

**Corrigé** : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Durée d'un tour complet autour de la Terre. |

Erreurs typiques : [C1] Confond avec la période de rotation du satellite sur lui-même.

- [ ] grille validée

### Q6 (1,25 pt)
**Énoncé** : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.

**Corrigé** : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Exploitation de la figure : T² = k·r³ (proportionnalité). |
| C2 | 0,25 | raisonnement | Géostationnaire ⇒ T = TT. |
| C3 | 0,25 | unite | Conversion TT = 86 164 s et RT en m. |
| C4 | 0,25 | expression | h = (T²/k)^(1/3) − RT. |
| C5 | 0,25 | calcul | h ≈ 3,59×10^7 m ≈ 36 000 km. |

Erreurs typiques : [C2] Prend T = 24 h exactement ou T = 365 jours. ; [C4] Oublie de soustraire RT (donne r ≈ 42 000 km). ; [C3] Garde T en heures. ; [C4] Prend une racine carrée au lieu d'une racine cubique.

Tolérances : T = 24 h accepté avec une valeur proche (≈ 35 900 km).

Méthodes alternatives : Utiliser la 3e loi de Kepler T²/r³ = 4π²/(G·MT) (mais MT non donnée).

- [ ] grille validée

### Q7 (1 pt)
**Énoncé** : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.

**Corrigé** : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Δt = h/c. |
| C2 | 0,25 | calcul | Δt1 ≈ 0,12 s. |
| C3 | 0,25 | calcul | Δt2 ≈ 3,3×10^−3 s. |
| C4 | 0,25 | conclusion | Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1). |

Erreurs typiques : [C2] Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s). ; [C1] Écrit Δt = c/h. ; [C4] Pas de comparaison.

Tolérances : Aller-retour (2h/c) accepté si cohérent pour les deux.

- [ ] grille validée

### Q8 (1,25 pt)
**Énoncé** : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.

**Corrigé** : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Avantage géostationnaire : antenne fixe / large couverture / peu de satellites. |
| C2 | 0,25 | conclusion | Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7). |
| C3 | 0,25 | conclusion | Avantage LEO : délai faible (lien avec Q7). |
| C4 | 0,25 | lecture | Inconvénient LEO : milliers de satellites nécessaires. |
| C5 | 0,25 | lecture | Inconvénient LEO : débris, pannes, encombrement, impact environnemental. |

Erreurs typiques : [C2] Ne fait pas le lien avec les durées calculées. ; [C5] Oublie l'impact environnemental et les débris. ; [C1] Inverse les avantages des deux types de satellites.

Tolérances : Présentation en tableau ou en texte.

- [ ] grille validée

## Sécurité acoustique en atelier (5 pts) — `securite-acoustique-2`
*Labolycée — Bac 2026 Asie J1, exercice 3* — physique, Intensité sonore

**Contexte** : Protection individuelle obligatoire à partir de 85 dB ; niveau perçu après atténuation acceptable entre 65 et 80 dB. Échelle du document : autour de 85 dB → zone d'inconfort / risque (seuil de danger). L = 10·log(I/I0), I0 = 1,0×10^−12 W/m². Ouvrier sur machine d'intensité I1 = 3,0×10^−4 W/m² ; collègue à proximité : L2 = 80 dB. Figure 1 (atténuation selon le niveau reçu) : à 86 dB, casque et bouchons atténuent de la même façon ; à 110 dB, casque ≈ 36 dB d'atténuation, bouchons ≈ 26 dB. Machine d'usinage : L = 110 dB à d = 20 m ; L' = L − 10·log(d'/d).

### Q1 (0,5 pt)
**Énoncé** : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).

**Corrigé** : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Application de L = 10·log(I/I0). |
| C2 | 0,25 | calcul | L1 ≈ 85 dB avec unité. |

Erreurs typiques : [C2] Utilise ln au lieu de log (≈ 196 dB). ; [C1] Oublie le facteur 10 (8,5 dB).

- [ ] grille validée

### Q2 (0,25 pt)
**Énoncé** : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.

**Corrigé** : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Inconfort / seuil de risque, cohérent avec L1. |

Erreurs typiques : [C1] Annonce le seuil de douleur.

Tolérances : Cohérence avec une valeur fausse de L1 en Q1.

- [ ] grille validée

### Q3 (1 pt)
**Énoncé** : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).

**Corrigé** : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | I2 = I0·10^(L2/10). |
| C2 | 0,25 | calcul | I2 = 1,0×10^−4 W/m². |
| C3 | 0,25 | raisonnement | Addition des intensités (et non des niveaux). |
| C4 | 0,25 | calcul | Ltotal ≈ 86 dB. |

Erreurs typiques : [C3] Additionne les niveaux : 85 + 80 = 165 dB. ; [C1] I2 = I0·10^L2 (oubli du /10). ; [C3] Fait la moyenne des niveaux.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).

**Corrigé** : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Lecture de la figure à 86 dB : atténuations identiques. |
| C2 | 0,25 | conclusion | Conclusion : pas de mode plus adapté. |

Erreurs typiques : [C2] Recommande le casque « parce qu'il couvre toute l'oreille ». ; [C1] Lit la figure à 110 dB au lieu de 86 dB.

- [ ] grille validée

### Q5 (1,25 pt)
**Énoncé** : Machine d'usinage seule (110 dB à 20 m) : calculer la distance d' pour avoir un niveau inférieur à 85 dB. Commenter.

**Corrigé** : log(d'/d) = (L − L')/10 ⇒ d' = d·10^((L − L')/10) = 20×10^2,5 ≈ 6,3×10^3 m = 6,3 km. Impossible de s'éloigner autant dans un atelier : il faut une protection.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Isoler log(d'/d) = (L − L')/10. |
| C2 | 0,25 | expression | d' = d·10^((L − L')/10). |
| C3 | 0,25 | calcul | d' ≈ 6,3×10^3 m. |
| C4 | 0,25 | unite | Unité et chiffres significatifs. |
| C5 | 0,25 | conclusion | Commentaire : distance irréaliste dans un atelier. |

Erreurs typiques : [C2] d' = d·10^(L − L') (oubli du /10, distance gigantesque). ; [C1] Inverse L et L' (d' < 20 m). ; [C5] Aucun commentaire.

- [ ] grille validée

### Q6 (1,5 pt)
**Énoncé** : Déterminer, en justifiant, le mode de protection à utiliser en période de travail intensif (machine de l'ouvrier, outil du collègue, machine d'usinage à 20 m). (Résolution de problème.)

**Corrigé** : I3 = 10^−12×10^11 = 1,0×10^−1 W/m². Itotal = 3,0×10^−4 + 1,0×10^−4 + 1,0×10^−1 ≈ 1,004×10^−1 W/m² ⇒ Ltotal ≈ 110 dB (la machine masque les autres). Casque : 110 − 36 = 74 dB (dans [65 ; 80]) ; bouchons : 110 − 26 = 84 dB (> 80). Le casque serre-tête est nécessaire.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Idée : additionner les intensités des trois sources. |
| C2 | 0,25 | calcul | I3 = 1,0×10^−1 W/m². |
| C3 | 0,25 | calcul | Ltotal ≈ 110 dB. |
| C4 | 0,25 | lecture | Atténuations à 110 dB : casque ≈ 36 dB, bouchons ≈ 26 dB. |
| C5 | 0,25 | calcul | Niveaux perçus : ≈ 74 dB (casque) et ≈ 84 dB (bouchons). |
| C6 | 0,25 | conclusion | Choix du casque justifié par l'intervalle 65–80 dB. |

Erreurs typiques : [C1] Additionne les niveaux en dB (≈ 276 dB). ; [C6] Choisit les bouchons sans comparer à 80 dB. ; [C4] Lit les atténuations à 86 dB.

Tolérances : Raisonnement qualitatif (la machine domine, figure 1 favorable au casque) partiellement valorisé. ; Démarche partielle valorisée.

Méthodes alternatives : Argument qualitatif : 110 dB ≫ 86 dB donc Ltotal ≈ 110 dB.

- [ ] grille validée

## Sécurité acoustique (canon anti-grêle) (5 pts) — `securite-acoustique`
*Labolycée — Bac 2024 Centres étrangers 1bis, exercice 2* — physique, Intensité sonore

**Contexte** : Canon anti-grêle : puissance acoustique P = 503 W ; I = P/(4π·d²) ; I0 = 1,00×10^−12 W/m² ; L = 10·log(I/I0). Document 1 (bruits courts) : entre 135 et 137 dB, mise à disposition de protections individuelles (PICB), information et formation, examen audiométrique proposé ; entre 137 et 140 dB, port obligatoire des PICB… ; exposition quotidienne inférieure à 80 dB : pas d'obligation. L2 = L1 − 20·log(d2/d1). Sur le plan, la distance canon–habitation HC mesure 11,4 cm, à l'échelle 1 cm pour 100 m. Bruit ambiant à l'habitation : LH = 65 dB ; détonation mesurée à l'habitation : L2 = 75 dB. Émergence sonore εS = L(son) − L(ambiant), maximum +5 dB le jour et +3 dB la nuit. Document 2 : à 1 000 Hz, le coefficient d'absorption le plus élevé est celui de la mousse faces lisses (b). Le silencieux réduit le bruit de 14 dB.

### Q1 (0,5 pt)
**Énoncé** : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.

**Corrigé** : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | I1 ≈ 40 W/m². |
| C2 | 0,25 | unite | Unité W/m². |

Erreurs typiques : [C1] Oublie le 4π. ; [C2] Unité en dB.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Montrer que L1 = 136 dB.

**Corrigé** : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | L = 10·log(I/I0). |
| C2 | 0,25 | calcul | ≈ 136 dB. |

Erreurs typiques : [C1] Utilise ln. ; [C2] Oublie le facteur 10.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.

**Corrigé** : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Bonne ligne du tableau (bruits courts, 135–137 dB). |
| C2 | 0,25 | conclusion | Conseils correspondants (PICB, information, audiogramme). |

Erreurs typiques : [C1] Utilise la colonne « exposition quotidienne 8 h ». ; [C2] Recommande l'arrêt immédiat de toute activité.

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.

**Corrigé** : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | d2 ≈ 1,14×10^3 m (échelle utilisée). |
| C2 | 0,25 | expression | Application de L2 = L1 − 20·log(d2/d1). |
| C3 | 0,25 | calcul | L2 ≈ 75 dB. |

Erreurs typiques : [C1] Prend d2 = 11,4 m. ; [C2] Utilise 10·log au lieu de 20·log.

Tolérances : d2 entre 1,1 et 1,2 km selon la mesure.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.

**Corrigé** : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison au seuil de 80 dB. |
| C2 | 0,25 | conclusion | Pas de risque lié au niveau. |

Erreurs typiques : [C1] Compare au seuil de 135 dB. ; [C2] Conclut à un danger auditif.

Tolérances : Cohérent avec Q4.

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).

**Corrigé** : εS = 75 − 65 = 10 dB.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | εS = 10 dB. |

Erreurs typiques : [C1] Fait le rapport 75/65.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Commenter ce résultat au regard du code de la santé publique.

**Corrigé** : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison aux limites de +5 dB et +3 dB. |
| C2 | 0,25 | conclusion | Non conforme : nuisance ou stress. |

Erreurs typiques : [C2] Conclut conforme. ; [C1] Pas de comparaison chiffrée.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.

**Corrigé** : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Lecture des coefficients à 1 000 Hz. |
| C2 | 0,25 | conclusion | Mousse faces lisses (b). |

Erreurs typiques : [C1] Choisit d'après les hautes fréquences. ; [C2] Choisit la mousse mélamine sans justification.

- [ ] grille validée

### Q9 (1 pt)
**Énoncé** : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.

**Corrigé** : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Niveau à 1 m réduit : 122 dB. |
| C2 | 0,25 | calcul | L2 ≈ 61 dB à l'habitation. |
| C3 | 0,25 | raisonnement | Comparaison au niveau ambiant (émergence ≤ 0). |
| C4 | 0,25 | conclusion | Plus de risque d'émergence (au moins le jour). |

Erreurs typiques : [C1] Soustrait 14 dB à l'émergence au lieu du niveau émis. ; [C3] Ne compare pas au niveau ambiant.

Tolérances : Raisonnement direct 75 − 14 = 61 dB accepté.

Méthodes alternatives : L2 = 75 − 14 = 61 dB directement.

- [ ] grille validée

## Slam dunk au golf (6 pts) — `slam-dunk-au-golf`
*Labolycée — Bac 2025 Asie J2, exercice 2* — physique, Effet Doppler ; mouvement dans un champ de pesanteur

**Contexte** : Radar placé derrière la joueuse : fE = 21,125 GHz ; |Δf| = 2·fE·v/c ; mesure |Δf| = 4 225 Hz. c = 3,00×10^8 m/s ; g = 9,81 m/s². Balle de masse m = 46 g, centre de masse G à h = 3,0 cm du sol, à d = 1,5×10^2 m du trou ; vitesse initiale v0 faisant l'angle α avec Ox ; frottements et rotation négligés ; référentiel terrestre galiléen, repère (O, i, j) avec j vers le haut. Slam dunk : la balle tombe directement dans le trou (y(d) = 0). Joueuse amateure : α = 39°, v0 = 30 m/s.

### Q1 (0,5 pt)
**Énoncé** : Nommer le phénomène physique lié au décalage de fréquence.

**Corrigé** : L'effet Doppler.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | connaissance | Effet Doppler. |

Erreurs typiques : [C1] Répond « diffraction ». ; [C1] Répond « effet photoélectrique ».

- [ ] grille validée

### Q2 (0,75 pt)
**Énoncé** : Calculer la vitesse initiale v0 de la balle.

**Corrigé** : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | v = c·Δf/(2fE). |
| C2 | 0,25 | unite | fE converti en Hz. |
| C3 | 0,25 | calcul | v0 ≈ 30 m/s. |

Erreurs typiques : [C1] Oublie le facteur 2 (60 m/s). ; [C2] Garde fE en GHz.

- [ ] grille validée

### Q3 (0,75 pt)
**Énoncé** : Déterminer les expressions de ax et ay.

**Corrigé** : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système, référentiel, bilan des forces (poids seul). |
| C2 | 0,25 | expression | 2e loi de Newton : a = g. |
| C3 | 0,25 | expression | ax = 0 ; ay = −g. |

Erreurs typiques : [C3] ay = +g. ; [C1] Ajoute une force de frappe.

- [ ] grille validée

### Q4 (1,25 pt)
**Énoncé** : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.

**Corrigé** : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Primitivation de a. |
| C2 | 0,25 | expression | Coordonnées de v0 : v0·cos α et v0·sin α. |
| C3 | 0,25 | raisonnement | Constantes déterminées par les conditions initiales sur la vitesse. |
| C4 | 0,25 | expression | Primitivation de v. |
| C5 | 0,25 | raisonnement | Conditions initiales sur la position : x(0) = 0, y(0) = h. |

Erreurs typiques : [C2] Inverse cos et sin. ; [C5] Prend y(0) = 0. ; [C4] Oublie le ½.

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.

**Corrigé** : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Élimination du temps : t = x/(v0·cos α). |
| C2 | 0,25 | expression | Terme en x² correct. |
| C3 | 0,25 | expression | sin α/cos α = tan α. |

Erreurs typiques : [C2] Oublie le carré de cos α. ; [C1] Remplace t par x/v0.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.

**Corrigé** : La vitesse initiale v0 et l'angle α (h est fixée par le tee).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | v0. |
| C2 | 0,25 | connaissance | α. |

Erreurs typiques : [C2] Cite la masse de la balle. ; [C1] Cite g.

- [ ] grille validée

### Q7 (1,5 pt)
**Énoncé** : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)

**Corrigé** : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Condition : y(d) = 0 (ou portée = d). |
| C2 | 0,25 | unite | h en m (0,030) et d = 150 m. |
| C3 | 0,25 | calcul | Calculatrice en degrés. |
| C4 | 0,25 | calcul | y(150) ≈ −82 m (ou portée ≈ 90 m). |
| C5 | 0,25 | raisonnement | Interprétation : la balle tombe avant le trou. |
| C6 | 0,25 | conclusion | Slam dunk raté. |

Erreurs typiques : [C3] Calculatrice en radians. ; [C2] h = 3,0 m. ; [C5] Interprète y négatif comme « la balle passe au-dessus ».

Tolérances : Démarche partielle valorisée.

Méthodes alternatives : Résoudre y(x) = 0 : portée ≈ 90 m < 150 m.

- [ ] grille validée

## Traitement de surface d'une pièce de jeu d'échecs (5 pts) — `traitement-de-surface-d-une-piece-de-jeu-d-echecs`
*Labolycée — Bac 2025 Métropole septembre J1, exercice 3* — chimie, Électrolyse ; oxydoréduction

**Contexte** : Anodisation de l'aluminium en alumine Al2O3 dans un bain d'acide sulfurique. Acide sulfurique commercial : M = 98,1 g/mol, densité 1,83, titre massique 98 %, pictogramme « corrosif ». M(Al2O3) = 102 g/mol ; ρeau = 1,0 kg/L ; couples Al2O3/Al, H+/H2, O2/H2O ; F = 96 500 C/mol ; anode = électrode siège d'une oxydation, cathode = siège d'une réduction. La pièce est l'anode, la cathode est en graphite. Électrolyse : 40 min à I = 0,55 A. Coloration possible si l'épaisseur d'alumine est d'au moins 15 µm ; ρalumine = 3,97 g/cm³ ; masse théorique d'alumine 0,23 g ; surface de la pièce 25 cm² ; épaisseur réelle ≈ 19 µm.

### Q1 (0,25 pt)
**Énoncé** : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.

**Corrigé** : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Corrosif, donc gants, lunettes et blouse. |

Erreurs typiques : [C1] Parle de produit inflammable.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.

**Corrigé** : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Masse d'acide pur 90 g. |
| C2 | 0,25 | calcul | Prise en compte du titre : ≈ 92 g. |

Erreurs typiques : [C2] Multiplie par 0,98 (88 g). ; [C1] Utilise la densité à la place du titre massique.

- [ ] grille validée

### Q3 (0,25 pt)
**Énoncé** : Une électrolyse est-elle une transformation spontanée ou forcée ?

**Corrigé** : Forcée : le générateur impose la circulation des électrons.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Forcée. |

Erreurs typiques : [C1] Répond spontanée.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.

**Corrigé** : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Demi-équation équilibrée. |
| C2 | 0,25 | raisonnement | Oxydation, donc anode. |

Erreurs typiques : [C1] Nombre d'électrons faux (3e−). ; [C2] Parle de réduction.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.

**Corrigé** : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | 2H+ + 2e− = H2. |
| C2 | 0,25 | raisonnement | Gaz formé : H2. |

Erreurs typiques : [C1] Utilise le couple O2/H2O (oxydation). ; [C2] Dit que le gaz est du dioxygène.

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.

**Corrigé** : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Combinaison avec le facteur 3 et simplification. |

Erreurs typiques : [C1] Additionne sans égaliser les électrons.

- [ ] grille validée

### Q7 (0,75 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Indiquer sur le schéma : sens des électrons, bornes du générateur, sens des ions.

**Corrigé** : Sur l'annexe.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,75 | raisonnement | Schéma correct. |

- [ ] grille validée

### Q8 (1,25 pt)
**Énoncé** : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)

**Corrigé** : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Q = I·Δt. |
| C2 | 0,25 | expression | n(e−) = Q/F. |
| C3 | 0,25 | raisonnement | n(Al2O3) = n(e−)/6. |
| C4 | 0,25 | unite | Δt = 2 400 s. |
| C5 | 0,25 | calcul | m ≈ 0,23 g. |

Erreurs typiques : [C3] Utilise n(Al2O3) = n(e−)/2 ou /3. ; [C4] Δt = 40 (minutes).

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Avec un rendement de 100 %, déterminer si la coloration est possible.

**Corrigé** : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | e ≈ 23 µm (conversions). |
| C2 | 0,25 | conclusion | Comparaison avec 15 µm : possible. |

Erreurs typiques : [C1] Conversion cm → µm fausse. ; [C2] Pas de comparaison.

- [ ] grille validée

### Q10 (0,25 pt)
**Énoncé** : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.

**Corrigé** : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ≈ 83 %. |

Erreurs typiques : [C1] Calcule 23/19 = 121 %.

Tolérances : Cohérent avec Q9.

- [ ] grille validée

## Traitement des eaux d'un bassin d'orage (6 pts) — `traitement-des-eaux-d-un-bassin-d-orage`
*Labolycée — Bac 2025 Amérique du Nord J1, exercice 3* — physique, Poussée d'Archimède ; mécanique des fluides

**Contexte** : Bouée instrumentée : son immersion ne doit pas dépasser 20 % de son volume. Vbouée = 6,7×10^−3 m³ ; m = 1,0 kg ; ρeau = 1,00×10^3 kg/m³ ; g = 9,81 N/kg ; A = ρf·Vf·g. Taux de dioxygène normal : 6 à 8 mg/L ; le taux est descendu à 4 mg/L. Aérateur à jet : conduite horizontale qui se rétrécit, dA = 55 mm, dB = 33 mm, vA = 5,6 m/s. Veau du bassin = 172 m³. Bernoulli : p + ½ρv² + ρgz = constante ; eau incompressible, régime permanent. Propositions pour le débit : DV = v/S ; DV = S·v ; DV = v²·S. L'eau doit être évacuée en moins de 2 h ; l'aérateur fait assimiler 6 mg de dioxygène par litre d'eau brassé.

### Q1 (0,5 pt)
**Énoncé** : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.

**Corrigé** : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Poids et poussée d'Archimède nommés. |
| C2 | 0,25 | connaissance | Directions et sens corrects, forces qui se compensent. |

Erreurs typiques : [C1] Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement. ; [C2] Oriente la poussée vers le bas.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Déterminer le volume immergé Vimm de la bouée à l'équilibre.

**Corrigé** : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Égalité P = A. |
| C2 | 0,25 | calcul | Vimm = 1,0×10^−3 m³. |

Erreurs typiques : [C2] Vimm = ρeau/m. ; [C1] Utilise le volume total de la bouée dans A.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : En déduire la proportion du volume immergé par rapport au volume total. Commenter.

**Corrigé** : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ≈ 15 %. |
| C2 | 0,25 | conclusion | Comparaison à 20 % : condition respectée. |

Erreurs typiques : [C1] Rapport inversé (6,7). ; [C2] Pas de comparaison à 20 %.

Tolérances : Cohérent avec Q2.

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.

**Corrigé** : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | Analyse des unités (DV en m³/s). |
| C2 | 0,25 | conclusion | DV = S·v. |

Erreurs typiques : [C2] Choisit v²·S. ; [C1] Choix sans analyse des unités.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Montrer que le débit volumique vaut DV = 1,3×10^−2 m³/s.

**Corrigé** : DV = SA·vA = π(dA/2)²·vA = π×(27,5×10^−3)²×5,6 ≈ 1,3×10^−2 m³/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | SA = π(dA/2)². |
| C2 | 0,25 | calcul | DV ≈ 1,3×10^−2 m³/s (mm convertis). |

Erreurs typiques : [C1] Utilise π·dA² (diamètre au lieu du rayon). ; [C2] Diamètre laissé en mm.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Par la conservation du débit, montrer que vB = 16 m/s.

**Corrigé** : SA·vA = SB·vB ⇒ vB = vA·(dA/dB)² = 5,6×(55/33)² ≈ 16 m/s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | vB = vA·(dA/dB)². |
| C2 | 0,25 | calcul | ≈ 16 m/s. |

Erreurs typiques : [C1] Rapport non élevé au carré (9,3 m/s). ; [C1] Rapport inversé (2,0 m/s).

- [ ] grille validée

### Q7 (0,25 pt)
**Énoncé** : Nommer le phénomène observé en B responsable de l'aspiration de l'air.

**Corrigé** : Effet Venturi.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Effet Venturi. |

Erreurs typiques : [C1] Répond « effet Doppler ».

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).

**Corrigé** : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Bernoulli écrit entre A et B, avec zA = zB. |
| C2 | 0,25 | expression | Isolement correct de pB − pA. |

Erreurs typiques : [C2] Erreur de signe : ½ρ(vB² − vA²). ; [C1] Ne justifie pas la suppression des termes ρgz.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Calculer Δp. Commenter.

**Corrigé** : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Δp ≈ −1,1×10^5 Pa. |
| C2 | 0,25 | conclusion | Interprétation : chute de pression, aspiration de l'air. |

Erreurs typiques : [C1] Oublie le ½ (−2,2×10^5 Pa). ; [C2] Pas d'interprétation du signe.

- [ ] grille validée

### Q10 (0,5 pt)
**Énoncé** : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.

**Corrigé** : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Augmentation nécessaire : 6 − 4 = 2 mg/L. |
| C2 | 0,25 | calcul | Conversion m³ → L et m = 344 g. |

Erreurs typiques : [C1] Utilise 6 mg/L au lieu de 2 mg/L (1 032 g). ; [C2] Oublie la conversion m³ → L.

- [ ] grille validée

### Q11 (0,5 pt)
**Énoncé** : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).

**Corrigé** : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Proportionnalité : V = m/6 mg/L. |
| C2 | 0,25 | calcul | ≈ 57 m³. |

Erreurs typiques : [C2] Oublie la conversion g → mg. ; [C1] Multiplie par 6 au lieu de diviser.

- [ ] grille validée

### Q12 (0,75 pt)
**Énoncé** : Déterminer si l'oxygénation peut être faite en moins de deux heures.

**Corrigé** : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Δt = V/DV. |
| C2 | 0,25 | calcul | ≈ 4,4×10^3 s ≈ 1,2 h. |
| C3 | 0,25 | conclusion | Comparaison à 2 h : possible. |

Erreurs typiques : [C1] Δt = V·DV. ; [C3] Compare des secondes à 2 sans conversion.

Tolérances : Cohérent avec Q5 et Q11.

- [ ] grille validée

## Un parfum de rose (5 pts) — `un-parfum-de-rose`
*Labolycée — Bac 2025 Métropole J2, exercice 3* — chimie, Synthèse organique ; mécanisme ; titrage

**Contexte** : Géraniol G (alcool, groupe hydroxyle entouré sur la représentation) et éthanoate de géranyle EG (ester). Table IR : O–H alcool 3 200–3 700 cm^−1 (forte) ; O–H acide 2 500–3 200 (très large) ; C–H 2 800–3 300 ; C=O 1 700–1 800 (forte, fine). Figure 1 : spectre avec une bande forte et fine vers 1 740 cm^−1 et aucune bande large entre 3 200 et 3 700 cm^−1. MG = 154,25 g/mol ; MEG = 196,29 g/mol ; densités : solution d'acide ≈ 1,0 ; géraniol 0,89 ; EG 0,92. Mécanisme en 5 étapes : H+ consommé à l'étape 1 et régénéré à l'étape 5 ; l'étape 4 libère une espèce A. Protocole : VA = 50 mL d'acide éthanoïque à CA = 1,0 mol/L + mG = 7,7 g de géraniol, deux gouttes d'acide sulfurique, chauffage à 55 °C pendant 2 h, puis séparation des phases dans une ampoule à décanter. Titrage de l'acide restant dans la phase aqueuse par la soude CB = 1,0 mol/L : VE = 32,8 mL (méthode des tangentes). Parfum : dose sans risque < 17,75 mg de géraniol par kg ; 0,001 % en masse de géraniol ; 0,15 mL par pulvérisation ; densité du parfum 0,84 ; personne de 65 kg.

### Q1 (0,5 pt)
**Énoncé** : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.

**Corrigé** : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Groupe hydroxyle, famille des alcools. |
| C2 | 0,25 | connaissance | Éthanoate de géranyle : ester. |

Erreurs typiques : [C1] Nomme le groupe « carboxyle ». ; [C2] Classe l'EG dans les cétones.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.

**Corrigé** : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H. |
| C2 | 0,25 | conclusion | Éthanoate de géranyle. |

Erreurs typiques : [C2] Attribue le spectre au géraniol. ; [C1] Ne justifie que par une seule bande, sans parler de l'absence de O–H.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.

**Corrigé** : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition : accélère la réaction, régénéré, absent du bilan. |
| C2 | 0,25 | lecture | H+ (consommé à l'étape 1, régénéré à l'étape 5). |

Erreurs typiques : [C2] Désigne le géraniol comme catalyseur. ; [C1] Dit qu'un catalyseur augmente le rendement.

- [ ] grille validée

### Q4 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter les flèches courbes des étapes 1, 2 et 5.

**Corrigé** : Flèches du doublet vers le site accepteur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Flèches correctes. |

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.

**Corrigé** : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | A = H2O et équation correcte. |

Erreurs typiques : [C1] A = H3O+.

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : Indiquer l'intérêt de chauffer le mélange.

**Corrigé** : La température est un facteur cinétique : la transformation est plus rapide.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Accélérer la réaction (facteur cinétique). |

Erreurs typiques : [C1] Dit que le chauffage rend la réaction totale.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.

**Corrigé** : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Comparaison des densités. |
| C2 | 0,25 | conclusion | Phase organique en haut, phase aqueuse en bas, contenus précisés. |

Erreurs typiques : [C2] Place la phase organique en bas. ; [C1] Aucune justification par la densité.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.

**Corrigé** : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | n(acide) = 5,0×10^−2 mol. |
| C2 | 0,25 | calcul | n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1. |

Erreurs typiques : [C1] VA laissé en mL. ; [C2] Utilise la masse molaire de l'ester.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).

**Corrigé** : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Équation support correcte. |
| C2 | 0,25 | calcul | n = CB·VE ≈ 3,3×10^−2 mol. |

Erreurs typiques : [C2] Lit VE au point où pH = 7. ; [C1] Fait titrer l'ester par la soude.

- [ ] grille validée

### Q10 (0,25 pt)
**Énoncé** : Déterminer le rendement de l'estérification.

**Corrigé** : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ≈ 34 % (acide consommé / n max). |

Erreurs typiques : [C1] Calcule 3,3/5,0 = 66 % (utilise l'acide restant).

Tolérances : Cohérent avec la valeur de Q9.

- [ ] grille validée

### Q11 (0,75 pt)
**Énoncé** : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)

**Corrigé** : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | Dose maximale ≈ 1,15 g. |
| C2 | 0,25 | calcul | Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés). |
| C3 | 0,25 | conclusion | N ≈ 9×10^5 et commentaire. |

Erreurs typiques : [C2] Utilise 0,001 au lieu de 0,001 % (facteur 100). ; [C1] Mélange mg et g. ; [C3] Pas de commentaire.

Tolérances : Démarche partielle valorisée.

- [ ] grille validée

## Une batterie comestible (5 pts) — `une-batterie-comestible`
*Labolycée — Bac 2024 Amérique du Nord J2, exercice 2* — chimie, Piles ; oxydoréduction

**Contexte** : Pile comestible : électrode CA/R recouverte de 0,75 mg de riboflavine R (C17H20N4O6, M = 376,36 g/mol ; couple C17H18N4O6/C17H20N4O6) et électrode CA/Q recouverte de 0,60 mg de quercétine Q (C15H10O7, M = 302,24 g/mol ; couple C15H10O7/C15H12O7). Séparateur : film d'algue Nori imbibé d'une solution d'hydrogénosulfate de sodium. Fonctionnement : 0,65 V, 48 µA pendant Δt = 12 min. NA = 6,02×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. À l'électrode de quercétine : C15H10O7 + 2H+ + 2e− = C15H12O7. Figure 2 : courbe a croissante, courbe b décroissante (tension en fonction du temps). Figure 3 : capacité de la pile comestible ≈ 10 µAh. Figure 4 : pile NiMH de 1,2 V et 0,048 Wh.

### Q1 (0,5 pt)
**Énoncé** : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.

**Corrigé** : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Riboflavine identifiée comme réducteur du couple. |
| C2 | 0,25 | equation | Demi-équation équilibrée (2H+ et 2e− du côté des produits). |

Erreurs typiques : [C2] Écrit la demi-équation dans le sens de la réduction. ; [C2] Oublie les H+.

Tolérances : Signe « = » accepté.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.

**Corrigé** : Elle cède des électrons : c'est un réducteur qui subit une oxydation.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Oxydation = perte d'électrons. |
| C2 | 0,25 | conclusion | La riboflavine subit une oxydation. |

Erreurs typiques : [C2] Répond réduction. ; [C1] Définit l'oxydation comme un gain d'électrons.

Tolérances : Cohérent avec la demi-équation de Q1.

- [ ] grille validée

### Q3 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Compléter le schéma de la pile (bornes, sens du courant et des électrons).

**Corrigé** : CA/R borne négative, CA/Q borne positive.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Schéma correct. |

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.

**Corrigé** : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Assure la circulation des ions (ferme le circuit). |
| C2 | 0,25 | connaissance | Électroneutralité / séparation des réactifs. |

Erreurs typiques : [C1] Dit que des électrons circulent dans le film. ; [C2] Dit que le film sert seulement à rendre la pile comestible.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Déterminer la charge électrique Q délivrée pendant 12 min.

**Corrigé** : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | unite | Conversions µA → A et min → s. |
| C2 | 0,25 | calcul | Q ≈ 3,5×10^−2 C. |

Erreurs typiques : [C1] Garde Δt en minutes. ; [C1] Utilise 48 A.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.

**Corrigé** : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | ne = Q/F. |
| C2 | 0,25 | calcul | ≈ 3,6×10^−7 mol. |

Erreurs typiques : [C1] ne = Q·F. ; [C1] ne = Q/e (nombre d'électrons, pas une quantité de matière).

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.

**Corrigé** : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | n(Q) consommée = ne/2. |
| C2 | 0,25 | calcul | n(Q) initiale ≈ 2,0×10^−6 mol (mg → g). |
| C3 | 0,25 | conclusion | ≈ 9 %, donc pas déchargée. |

Erreurs typiques : [C1] Prend n(Q) = ne (18 %). ; [C2] Masse laissée en mg. ; [C3] Conclut « déchargée ».

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.

**Corrigé** : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | La tension augmente pendant la charge. |
| C2 | 0,25 | lecture | Courbe a. |

Erreurs typiques : [C2] Choisit la courbe b. ; [C1] Pas d'explication.

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.

**Corrigé** : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | Q = E/U. |
| C2 | 0,25 | calcul | Q = 4,0×10^−2 Ah. |
| C3 | 0,25 | conclusion | Comparaison avec ≈ 10 µAh : application limitée. |

Erreurs typiques : [C1] Q = E·U. ; [C3] Compare sans convertir les µAh.

- [ ] grille validée

## Une synthèse non totale, l'estérification (4 pts) — `une-synthese-non-totale-l-esterification`
*Labolycée — Bac 2026 Centres étrangers 1 J2, exercice 3* — chimie, Synthèse organique ; équilibre chimique

**Contexte** : Protocole : 0,150 mol d'acide éthanoïque + 0,150 mol d'éthanol, 0,5 mL d'acide sulfurique concentré, pierre ponce, réfrigérant à eau, chauffage à reflux 1 h. Trois montages proposés : montage 1 = distillation ; montage 2 = chauffage à reflux (élément 1 : chauffe-ballon ; élément 2 : réfrigérant à boules vertical) ; montage 3 = Dean-Stark. M(H) = 1,0 ; M(C) = 12,0 ; M(O) = 16,0 g/mol. Équation : CH3COOH + C2H5OH ⇄ CH3COOC2H5 + H2O. Qr = (n_ester·n_eau)/(n_acide·n_alcool). (K − 1)τ² + 2Kτ + K = 0 avec K = 4,0 ; solutions τ1 = 0,67 et τ2 = 2,0.

### Q1 (0,75 pt)
**Énoncé** : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.

**Corrigé** : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Montage 2 : chauffage à reflux. |
| C2 | 0,25 | connaissance | Chauffe-ballon : la température accélère la réaction. |
| C3 | 0,25 | connaissance | Réfrigérant : condense les vapeurs, évite les pertes. |

Erreurs typiques : [C1] Choisit la distillation (montage 1). ; [C2] Dit que le chauffage déplace l'équilibre / augmente le rendement.

Tolérances : Montage 3 accepté s'il est correctement justifié.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.

**Corrigé** : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Catalyseur. |
| C2 | 0,25 | connaissance | Augmente la vitesse (sans modifier l'état final). |

Erreurs typiques : [C2] Dit qu'il augmente le rendement. ; [C1] Le présente comme un réactif.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Calculer la masse d'ester si la réaction était totale.

**Corrigé** : Mélange stœchiométrique : n_ester,max = 0,150 mol ; M(C4H8O2) = 88,0 g/mol ; m = 0,150×88,0 = 13,2 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | M(ester) = 88,0 g/mol. |
| C2 | 0,25 | calcul | m = 13,2 g. |

Erreurs typiques : [C1] Formule brute de l'ester fausse (M erronée). ; [C2] Utilise n = 0,300 mol.

- [ ] grille validée

### Q4 (1 pt)
**Énoncé** : Rappeler la définition du taux d'avancement ; montrer que K = τ²/(1 − τ)².

**Corrigé** : τ = xf/xmax. Tableau d'avancement : à l'équilibre n_ester = n_eau = xf et n_acide = n_alcool = n0 − xf ; xmax = n0 ⇒ xf = τ·n0. K = xf²/(n0 − xf)² = τ²n0²/(n0²(1 − τ)²) = τ²/(1 − τ)².

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | τ = xf/xmax. |
| C2 | 0,25 | raisonnement | Quantités à l'équilibre (tableau d'avancement). |
| C3 | 0,25 | expression | xmax = n0 et xf = τ·n0. |
| C4 | 0,25 | expression | Simplification jusqu'à τ²/(1 − τ)². |

Erreurs typiques : [C1] τ = xmax/xf. ; [C2] Quantités à l'équilibre fausses (n0 + xf).

- [ ] grille validée

### Q5 (0,25 pt)
**Énoncé** : Choisir, en justifiant, le taux d'avancement final réel parmi τ1 = 0,67 et τ2 = 2,0.

**Corrigé** : xf ≤ xmax donc τ ≤ 1 : τ = 0,67.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | τ ≤ 1, donc τ1 = 0,67. |

Erreurs typiques : [C1] Choisit 2,0 (« plus grand rendement »).

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Déterminer la masse d'ester produite.

**Corrigé** : n_ester = τ·n0 = 0,67×0,150 ≈ 0,10 mol ; m = 0,10×88,0 ≈ 8,8 g.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | m = τ·n0·M (ou τ × 13,2 g). |
| C2 | 0,25 | calcul | ≈ 8,8 g. |

Erreurs typiques : [C1] Divise par τ. ; [C2] Utilise τ = 2,0.

Tolérances : Cohérent avec Q3 et Q5.

- [ ] grille validée

### Q7 (0,5 pt)
**Énoncé** : Proposer deux modifications pour améliorer le rendement.

**Corrigé** : Éliminer l'eau au fur et à mesure (montage Dean-Stark) ; mettre un réactif en excès.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Élimination d'un produit (eau ou ester). |
| C2 | 0,25 | connaissance | Excès d'un réactif. |

Erreurs typiques : [C1] Propose d'ajouter plus de catalyseur. ; [C2] Propose de chauffer plus longtemps.

- [ ] grille validée

## Utilisation médicale du technétium (6 pts) — `utilisation-medicale-du-technetium`
*Labolycée — Bac 2025 Métropole septembre (secours), exercice 3* — physique, Nucléaire ; photons

**Contexte** : Le technétium 99 (Tc, Z = 43) est obtenu par désintégration β− du molybdène 99 (Mo, Z = 42). Diagramme (N,Z) : isotopes stables du molybdène Mo95, Mo96, Mo97, Mo98 (et d'autres). Demi-vies : Mo99 66 h (β−) ; Tc99* 6 h (émission γ). h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; E = h·ν ; rayons γ pour ν > 3×10^19 Hz. ETc = 141 keV ; A0 ≈ 700 MBq ; dN/dt + λN = 0 ; A = λ·N. Précautions tant que l'activité dépasse 3 % de A0. Thallium 201 : demi-vie 3,04 jours, γ de 167 keV, 0,8267 €/MBq, 1 injection ; technétium 99 : 6 h, 141 keV, 0,0378 €/MBq, 2 injections.

### Q1 (0,25 pt)
**Énoncé** : Donner la composition du noyau de molybdène 99.

**Corrigé** : 42 protons et 57 neutrons.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | 42 protons et 57 neutrons. |

Erreurs typiques : [C1] 99 neutrons.

- [ ] grille validée

### Q2 (0,5 pt)
**Énoncé** : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.

**Corrigé** : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition des isotopes. |
| C2 | 0,25 | lecture | Deux isotopes stables du molybdène correctement cités. |

Erreurs typiques : [C2] Cite Tc99 (même nombre de masse). ; [C2] Cite un isotope instable.

- [ ] grille validée

### Q3 (0,5 pt)
**Énoncé** : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.

**Corrigé** : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | equation | Équation équilibrée. |
| C2 | 0,25 | connaissance | Électron. |

Erreurs typiques : [C1] Écrit e(0,+1). ; [C2] Répond « photon ».

- [ ] grille validée

### Q4 (0,5 pt)
**Énoncé** : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.

**Corrigé** : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Définition du temps de demi-vie. |
| C2 | 0,25 | raisonnement | Argument : demi-vie de Mo99 ≈ 3 jours. |

Erreurs typiques : [C2] Raisonne avec la demi-vie de Tc (6 h) seulement. ; [C1] « Moitié de la durée de vie ».

- [ ] grille validée

### Q5 (0,75 pt)
**Énoncé** : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.

**Corrigé** : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | ν = E/h avec conversion keV → J. |
| C2 | 0,25 | calcul | ν ≈ 3,4×10^19 Hz. |
| C3 | 0,25 | conclusion | Domaine γ, compatible. |

Erreurs typiques : [C1] Oublie le facteur 10^3 du keV. ; [C3] Annonce le domaine X sans comparer.

- [ ] grille validée

### Q6 (0,25 pt)
**Énoncé** : Justifier l'utilisation d'un protège-seringue au verre plombé.

**Corrigé** : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Protection contre les rayonnements ionisants γ. |

Erreurs typiques : [C1] Dit que le plomb empêche la contamination bactérienne.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.

**Corrigé** : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | connaissance | Forme générale K·e^(−λt). |
| C2 | 0,25 | raisonnement | Condition initiale N(0) = N0. |
| C3 | 0,25 | expression | N(t) = N0·e^(−λt). |

Erreurs typiques : [C1] Solution en e^(+λt). ; [C2] Ne détermine pas la constante.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : Montrer que A(t) = A0·e^(−λt).

**Corrigé** : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | A = λ·N0·e^(−λt). |
| C2 | 0,25 | raisonnement | Identification A0 = λ·N0. |

Erreurs typiques : [C2] Écrit A0 = N0.

- [ ] grille validée

### Q9 (0,5 pt)
**Énoncé** : Montrer que λ = ln2/t1/2.

**Corrigé** : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | N(t1/2) = N0/2. |
| C2 | 0,25 | expression | Passage au ln et signe correct. |

Erreurs typiques : [C2] Erreur de signe sur ln(1/2).

- [ ] grille validée

### Q10 (0,75 pt)
**Énoncé** : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).

**Corrigé** : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Condition A = 0,03·A0. |
| C2 | 0,25 | expression | t = −ln(0,03)·t1/2/ln2. |
| C3 | 0,25 | calcul | ≈ 30 h. |

Erreurs typiques : [C1] Utilise 3 au lieu de 0,03. ; [C2] Oublie le signe moins (durée négative).

Méthodes alternatives : Raisonnement en demi-vies : 5 demi-vies ≈ 3 %, soit environ 30 h.

- [ ] grille validée

### Q11 (0,75 pt)
**Énoncé** : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.

**Corrigé** : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | lecture | Avantage justifié (une seule injection). |
| C2 | 0,25 | lecture | Inconvénient identifié. |
| C3 | 0,25 | raisonnement | Justification de l'inconvénient avec les données. |

Erreurs typiques : [C1] Présente la demi-vie plus longue comme un avantage sans nuance. ; [C3] Inconvénient non justifié.

- [ ] grille validée

## Viscosimètre à chute de bille (5 pts) — `viscosimetre-a-chute-de-bille`
*Labolycée — Bac 2025 Métropole J1, exercice 3* — physique, 2e loi de Newton ; chute avec frottement

**Contexte** : Bille d'acier en chute verticale dans l'huile C ; axe Oz vertical vers le bas, vecteur unitaire k. Données : ρh = 8,31×10^2 kg/m³ ; ρb = 1,06×10^3 kg/m³ ; r = 0,993 mm ; g = 9,81 m/s² ; Vb = (4/3)π·r³ ; compatibilité : |x − xref|/u(x). Forces : poids P ; poussée d'Archimède PA = −ρh·Vb·g·k ; frottement f = −α·ηC·v·k, avec α = 1,92×10^−2 m. vlim = 5,37 mm/s ; ηréf = 0,093 N·m^−2·s ; u(ηC) = 0,003 N·m^−2·s. Solution : v(t) = vlim·(1 − e^(−t/τ)), τ = 4ρb·π·r³/(3α·ηC). Hauteur du tube ≈ 15 cm.

### Q1 (0,5 pt)
**Énoncé** : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.

**Corrigé** : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | expression | ηC = f/(α·v). |
| C2 | 0,25 | unite | Analyse : N/(m·m·s^−1) = N·m^−2·s. |

Erreurs typiques : [C2] Oublie que α est en m. ; [C1] Écrit ηC = f·α·v.

- [ ] grille validée

### Q2 (0,25 pt)
**Énoncé** : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.

**Corrigé** : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Augmente, car proportionnelle à v. |

Erreurs typiques : [C1] Dit qu'elle diminue.

- [ ] grille validée

### Q3 (0,5 pt) — *non textuelle, exclue de la génération*
**Énoncé** : Représenter sur un schéma, en justifiant, les forces appliquées à la bille à la vitesse limite.

**Corrigé** : Poids vers le bas ; poussée d'Archimède et frottement vers le haut ; somme nulle (principe d'inertie).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,5 | raisonnement | Schéma des forces qui se compensent. |

- [ ] grille validée

### Q4 (0,75 pt)
**Énoncé** : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).

**Corrigé** : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Principe d'inertie : somme des forces nulle. |
| C2 | 0,25 | expression | Projection : P = PA + f. |
| C3 | 0,25 | expression | m = ρb·Vb et expression finale. |

Erreurs typiques : [C2] Signe de la poussée d'Archimède faux (ρb + ρh). ; [C1] Utilise m·a ≠ 0 en régime permanent.

- [ ] grille validée

### Q5 (0,5 pt)
**Énoncé** : Calculer ηC (vlim = 5,37 mm/s).

**Corrigé** : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | ηC ≈ 0,089 N·m^−2·s. |
| C2 | 0,25 | unite | Conversions (mm → m) et unité. |

Erreurs typiques : [C2] Oublie de convertir r et vlim en m. ; [C1] Utilise r² au lieu de r³.

- [ ] grille validée

### Q6 (0,5 pt)
**Énoncé** : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).

**Corrigé** : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | z ≈ 1,3. |
| C2 | 0,25 | conclusion | z < 2 : accord. |

Erreurs typiques : [C2] Compare z à 1 et conclut au désaccord. ; [C1] Oublie la valeur absolue.

Tolérances : Cohérent avec la valeur obtenue en Q5.

- [ ] grille validée

### Q7 (0,75 pt)
**Énoncé** : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.

**Corrigé** : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | Système, référentiel, 2e loi de Newton. |
| C2 | 0,25 | expression | Projection avec les bons signes. |
| C3 | 0,25 | expression | Mise sous la forme demandée. |

Erreurs typiques : [C2] Frottement compté positivement. ; [C3] Oublie de diviser tous les termes par m.

- [ ] grille validée

### Q8 (0,5 pt)
**Énoncé** : En déduire l'équation différentielle dv/dt + (3α·ηC/(4ρb·π·r³))·v = g·(1 − ρh/ρb).

**Corrigé** : a = dv/dt et m = ρb·Vb = ρb·(4/3)π·r³ : dv/dt = g(1 − ρh/ρb) − 3α·ηC·v/(4ρb·π·r³).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | raisonnement | a = dv/dt et m = ρb·Vb. |
| C2 | 0,25 | expression | Remplacement de Vb et forme finale. |

Erreurs typiques : [C2] Erreur dans le remplacement de Vb (facteur 3/4 inversé).

- [ ] grille validée

### Q9 (0,75 pt)
**Énoncé** : Calculer τ avec ηréf ; justifier que la vitesse est pratiquement égale à vlim durant tout le mouvement (tube de 15 cm).

**Corrigé** : τ = 4×1,06×10^3×π×(0,993×10^−3)³/(3×1,92×10^−2×0,093) ≈ 2,4×10^−3 s. Régime permanent atteint après environ 5τ ≈ 0,012 s, négligeable devant la durée de chute (0,15/5,37×10^−3 ≈ 28 s).

| Critère | Pts | Nature | Attendu |
|---|---|---|---|
| C1 | 0,25 | calcul | τ ≈ 2,4×10^−3 s. |
| C2 | 0,25 | raisonnement | Régime permanent atteint après environ 5τ. |
| C3 | 0,25 | conclusion | Comparaison avec la durée de parcours (≈ 28 s) ou la distance : hypothèse justifiée. |

Erreurs typiques : [C1] Erreur de puissance de 10 sur r³. ; [C3] Ne compare à rien.

Méthodes alternatives : Distance parcourue pendant 5τ ≈ 0,064 mm ≪ 15 cm.

- [ ] grille validée
