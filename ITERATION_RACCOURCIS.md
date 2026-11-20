# Itération anti-raccourcis entre les deux moitiés de la génération

Instructions pour la session cloud qui génère la **moitié 2** (lots `nuit_090` à `nuit_179`). AVANT de lancer la
génération, analyse les copies de la moitié 1 (`nuit_000` à `nuit_089`) pour repérer les **raccourcis** (indices de
forme qui permettent de deviner la note sans lire le contenu), corrige les consignes du générateur, régénère les lots
de la moitié 2, puis seulement génère. But : que la moitié 2 n'ait pas les tics de la moitié 1.

## Étape A — mesurer
1. `git pull --rebase`, puis `python3 scripts/raccourcis.py --lots "nuit_0[0-8]?" --json /tmp/moitie1.json --exemples 3`.
   Si moins de 300 copies sont analysées, saute directement à l'étape D (pas assez de données pour conclure) et note-le.
2. Pour comparaison : `python3 scripts/raccourcis.py --lots "lot_??"` (pilote de 1 000 copies, AVANT les règles anti-raccourcis
   actuelles : « je pense que » −0,35, « c'est bon » −0,24, première personne « je » ×5 dans les copies fausses, longueur r = +0,35).

## Étape B — trier les alertes : FORME ou CONTENU ?
- **Raccourci de FORME (à corriger)** : ton (doute, assurance), personne (« je »), ponctuation, formules toutes faites
  d'ouverture ou de fin, mise en page (lignes vides, majuscules), longueur, connecteurs (« donc », « mais »), soin.
  Test : « un vrai élève qui a faux pourrait-il écrire exactement ça en ayant juste ? » Si oui et que le générateur le
  réserve à un côté, c'est un raccourci.
- **CONTENU légitime (ne pas toucher)** : notions de physique, unités, étapes de méthode, valeurs numériques, termes du
  corrigé (« équivalence », « demi-vie »…). Qu'une bonne copie contienne la bonne méthode n'est pas un biais.
- Pour trancher, tu peux lire les extraits du rapport JSON et au plus ~20 copies tirées au hasard avec un petit script
  Python (champ `copie` seulement). Ne lis jamais un lot `.md` ni un fichier de sortie entier.

## Étape C — corriger puis régénérer la moitié 2
1. Pour chaque raccourci de forme (écart > 0,15 avec ≥ 10 copies, ou motif ×2,5 de forme, ou longueur |r| > 0,25) :
   ajoute ou précise une puce dans la règle **6 ter** de `CONSIGNES` (`scripts/make_batches_haiku.py`). Puce courte,
   générale et positive (dire quoi faire, ex. « la première personne apparaît aussi souvent dans les copies justes que
   fausses »), sans citer de chiffres ni d'exemples de copies. Si le biais vient d'un profil, corrige `config/profils.json`.
   Si le style reste très lié à la note, tu peux passer `p_swap` de `style_de` de 0,2 à 0,3 (pas plus).
2. N'ajoute pas plus d'une dizaine de lignes au total. Ne modifie NI les fiches (`data/specs*.jsonl`), NI les grilles
   (`data/exercices/`), NI `pipeline.py`, NI la logique VALIDÉ/RATÉ : seules la forme et les consignes de style changent.
3. Régénère UNIQUEMENT les lots de la moitié 2 (composition des lots inchangée, déterministe) :
   `python3 scripts/make_batches_haiku.py --specs data/specs.jsonl --n 100000 --exclure-suffixes 000,001 --prefixe nuit --relatif --out data/batches_haiku_nuit --a-partir-de 90`
4. Contrôle : `git status --short` ne doit montrer que des `nuit_09x.md`/`nuit_1xx.md`, le script, éventuellement
   `profils.json` et `styles_echanges.json` (seulement si p_swap a changé). Aucun lot `nuit_000` à `nuit_089`.
   Vérifie aussi `python3 -c "import ast,sys; ast.parse(open('scripts/make_batches_haiku.py').read())"`.
5. Écris `data/copies_haiku/FEEDBACK_MOITIE1.md` : tableau des alertes (indice, écart/ratio, forme ou contenu), décision
   pour chacune, et le diff des consignes. Puis
   `git add -A scripts config data/batches_haiku_nuit data/copies_haiku/FEEDBACK_MOITIE1.md && git commit -m "Itération anti-raccourcis après moitié 1" && git pull --rebase && git push`.

## Étape D — générer la moitié 2
Suis `RUN_HAIKU_NUIT.md` pour les lots 090 à 179 (vagues de 10 sous-agents Haiku, check, commit + pull --rebase + push).

## Étape E — boucle de vérification finale
Quand la moitié 2 est faite : `python3 scripts/raccourcis.py --lots "nuit_09?,nuit_1??" --json /tmp/moitie2.json`.
Dans `data/copies_haiku/BILAN_NUIT.md`, mets côte à côte pilote / moitié 1 / moitié 2 pour les alertes principales
(écarts, ratio de « je », r longueur) et dis si l'itération a réduit les raccourcis, lesquels restent, et ce que tu
changerais au prochain lancement (sans le faire).
