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

## Principe (à lire avant de toucher quoi que ce soit)
Un lien forme ↔ note n'est PAS forcément un défaut : dans de vraies copies, les élèves faibles rédigent souvent moins bien
et les copies justes sont souvent plus longues. Nos corrélations viennent du style du générateur (Haiku), pas de mesures
sur de vraies copies, et nous n'avons PAS de vraies copies pour comparer. Donc :
- l'objectif n'est PAS de ramener les écarts à zéro (cela rendrait les copies irréalistes) ;
- on ne corrige que ce qui est très probablement un ARTEFACT du générateur ; dans le doute, on signale sans corriger ;
- la robustesse du correcteur sera vérifiée plus tard par des tests d'invariance (même contenu, forme différente),
  pas en aseptisant les données.

## Étape B — trier les alertes en trois catégories
- **À CORRIGER** : tic de forme pur, ET très probablement exagéré par le générateur, ET fort (écart > 0,20 avec ≥ 20
  copies, ou ratio ≥ ×4). Exemples typiques : formule toute faite répétée (« c'est bon », « voilà », « donc le
  diagramme est fait »), marque de doute réservée presque exclusivement aux copies fausses, même phrase d'ouverture
  stéréotypée. Test : « un vrai élève qui a juste écrirait-il aussi ça, et le générateur le réserve-t-il quasi
  exclusivement aux copies fausses ? »
- **À SIGNALER SEULEMENT (ne pas corriger)** : tout ce qui peut refléter une vraie tendance des élèves ou du contenu :
  mots grammaticaux et affirmations (« c'est », « pas », « ne », « est »), négations (souvent une affirmation physique
  fausse, ex. « la réaction n'est pas totale »), longueur, soin/orthographe, abréviations, première personne si l'écart
  est modéré. Ces cas vont dans le rapport avec ton interprétation, sans changement de consignes.
- **CONTENU légitime (ignorer)** : notions de physique, unités, étapes de méthode, valeurs, termes du corrigé.
- Pour trancher, tu peux lire les extraits du rapport JSON et au plus ~20 copies tirées au hasard avec un petit script
  Python (champ `copie` seulement). Ne lis jamais un lot `.md` ni un fichier de sortie entier.

## Étape C — corriger (seulement la catégorie « À CORRIGER ») puis régénérer la moitié 2
0. S'il n'y a AUCUNE alerte « À CORRIGER », ne modifie rien, ne régénère rien : écris seulement FEEDBACK_MOITIE1.md
   (étape C.5) et passe à l'étape D. C'est un résultat parfaitement acceptable.
1. Pour chaque alerte « À CORRIGER » : ajoute ou précise une puce dans la règle **6 ter** de `CONSIGNES`
   (`scripts/make_batches_haiku.py`). Puce courte, générale, formulée en termes de VARIÉTÉ (ex. « évite les formules de
   conclusion toutes faites, dans les copies justes comme fausses ») et non d'interdiction de traits réalistes. Ne
   demande jamais au générateur de supprimer un trait d'un niveau d'élève (pas de « les élèves faibles ne doivent pas
   hésiter ») ; ne cite ni chiffres ni exemples de copies. Ne touche pas à `p_swap` ni aux profils, sauf si un profil
   IMPOSE littéralement le tic en cause.
2. Au plus 5 lignes ajoutées au total. Ne modifie NI les fiches (`data/specs*.jsonl`), NI les grilles
   (`data/exercices/`), NI `pipeline.py`, NI la logique VALIDÉ/RATÉ.
3. Régénère UNIQUEMENT les lots de la moitié 2 (composition des lots inchangée, déterministe) :
   `python3 scripts/make_batches_haiku.py --specs data/specs.jsonl --n 100000 --exclure-suffixes 000,001 --prefixe nuit --relatif --out data/batches_haiku_nuit --a-partir-de 90`
4. Contrôle : `git status --short` ne doit montrer que des `nuit_09x.md`/`nuit_1xx.md`, le script, éventuellement
   `profils.json`. Aucun lot `nuit_000` à `nuit_089`, et `styles_echanges.json` inchangé.
   Vérifie aussi `python3 -c "import ast; ast.parse(open('scripts/make_batches_haiku.py').read())"`.
5. Écris `data/copies_haiku/FEEDBACK_MOITIE1.md` : tableau de TOUTES les alertes (indice, écart/ratio, catégorie
   À CORRIGER / À SIGNALER / CONTENU, justification en une phrase), le diff des consignes s'il y en a un, et une
   section « Hypothèses à vérifier sur de vraies copies » listant les corrélations signalées mais non corrigées. Puis
   `git add -A scripts config data/batches_haiku_nuit data/copies_haiku/FEEDBACK_MOITIE1.md && git commit -m "Itération anti-raccourcis après moitié 1" && git pull --rebase && git push`.

## Étape D — générer la moitié 2
Suis `RUN_HAIKU_NUIT.md` pour les lots 090 à 179 (vagues de 10 sous-agents Haiku, check, commit + pull --rebase + push).

## Étape E — boucle de vérification finale
Quand la moitié 2 est faite : `python3 scripts/raccourcis.py --lots "nuit_09?,nuit_1??" --json /tmp/moitie2.json`.
Dans `data/copies_haiku/BILAN_NUIT.md`, mets côte à côte pilote / moitié 1 / moitié 2 pour les alertes principales
(écarts, ratio de « je », r longueur) et dis si les artefacts corrigés ont diminué, sans chercher à ce que tout soit
à zéro. Rappelle que ces chiffres ne disent rien du réalisme tant qu'ils ne sont pas comparés à de vraies copies, et
liste ce que tu changerais au prochain lancement (sans le faire).
