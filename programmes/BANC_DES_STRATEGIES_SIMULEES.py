#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BANC_DES_STRATEGIES_SIMULEES.py — Mer 02-12-2026 (Paris), étape B1 du plan R505. SIMULATION UNIQUEMENT : des
stratégies FICTIVES jouées dans un marché FICTIF ; aucun cours réel n'est lu, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — R-505 version 2 (texte accepté par Jean-Luc le 27-11-2026 à 18h38) empile des filtres : sur les 70 %,
« gain positif », « gain net et pas de justesse (p70 < 1/N) », « mieux que le jour au hasard, filtre large », « aucune
perte à coup sûr dans un type de marché » ; sur les 30 %, « le gain est réel » (Sharpe dégonflé), « nettement mieux que
le jour au hasard (0,05 ÷ k) », « aucune perte à coup sûr par type », « probabilité de surapprentissage (PBO) sous son
seuil », « Kelly ≥ 0,05 ». Chaque filtre en plus est une chance de plus de rejeter une vraie bonne stratégie par malchance,
et deux filtres peuvent mesurer la même chose (A-1094, Jean-Luc, 27-11-2026 à 18h53 : « voir si l'empilement de toutes
nos filtres et nos sélections est toujours cohérent par rapport à la littérature, par rapport aux maths, par rapport aux
stats »). La seule façon de le savoir est une MESURE : faire passer la méthode entière sur des stratégies SANS talent et
des stratégies au talent CONNU d'avance, et compter, filtre par filtre puis tous ensemble, les fausses validées et les
vraies reconnues. Le banc le fait, et compare en plus, sur les mêmes stratégies :
  · le contrôle 1 par le SHARPE DÉGONFLÉ (calcul B, gardé) et par « gain > 0 à 0,05 ÷ k » (calcul A) — A-1095 ;
  · l'écart des Sharpe V du Sharpe dégonflé mesuré SUR LES GROUPES de versions semblables (A-1137, Jean-Luc, 29-11-2026
    à 12h43, « 1 ») et, pour voir ce que ce choix change, sur toutes les versions envoyées ;
  · les seuils de PBO lus au REGISTRE installé (0,30) et aux seuils en attente (0,05) — A-1093 ;
  · plusieurs largeurs du filtre large du jour au hasard sur les 70 %, à fixer « par programme et éprouvée par
    simulation (fausses stratégies sans avantage) avant de servir » (A-1081).
BANC B2 (lot B2, 02-12-2026 ; Jean-Luc à 15h04 : « Pour choisir entre les deux, il faut que les deux étaient bien
testés ») : au B1, les 16 versions d'une idée forment toujours UN groupe, et le Sharpe dégonflé des auteurs y joue N = 1,
sans dégonfler. Le mode `--banc=B2` donne à chaque idée 2 à 6 FAMILLES qui diffèrent vraiment (univers, « quand
jouer », horizons ; `familles_de_l_idee`), mesure les groupes sur toutes les versions (« calibrage », comparé au k réel
du lot REFK) et le N réellement employé. `--assembler-b2` rend le tableau du banc B2 : le Sharpe dégonflé EN VIGUEUR
(A-1239) contre le calcul A, et un VERDICT « le dégonflage a-t-il agi ? » calculé sur le N de ce même calcul affiché
(`N_DU_CALCUL`, défaut D3 du 11-12-2026). Le tableau publié le 02-12-2026 opposait le Sharpe dégonflé des auteurs au
calcul A ; depuis le lot E4-2 (05-12-2026) cette colonne des auteurs était devenue une copie d'A-1239, et A-1395
(11-12-2026) l'a retirée. Le Sharpe dégonflé des auteurs (son N, « n_auteurs ») et les groupes viennent
désormais du calcul UNIQUE du lot SHARPE (`J.mesurer_le_sharpe_degonfle_par_groupes`,
`CE.grouper_les_versions_semblables`), aux deux bancs.
Depuis la réunion 3 (02-12-2026, décision du Chat de 21h33, A-1160 : « le banc est un outil d'étude ; il suit le
calcul publié, jamais l'inverse ») : ces groupes sont ceux d'ONC sur les gains des 70 % (lot SHFIX, A-1152, plafond du
juge), et non plus ceux de la table de ressemblance ; « au B1, UN groupe » est la mesure d'AVANT, que ONC change
(note de SHFIX : au moins deux groupes par idée). Les tableaux B1/B2 déjà publiés sont à rejouer.
Le banc NE TRANCHE RIEN : Jean-Luc choisit au vu des résultats (A-1126, 28-11-2026 à 18h44 : « Non, je veux voir les
résultats du banc avant de choisir »).

① RÔLE — Fabriquer un marché fictif et des idées de stratégie fictives déclinées en versions, les faire passer par les
  calculs de la méthode installés sur main (importés, jamais recopiés, R-708), et écrire, idée par idée, ce que chaque
  filtre a laissé passer ; puis, en mode `--assembler`, réunir les sorties en un tableau de comparaison.
② CONTEXTE D'APPEL — Sur GitHub (famille d'épreuves longues `Banc` de tests/LANCEMENT_DES_EPREUVES.json, tranches
  `BancT0`, `BancT1`…, autant qu'en dit cette table, une tranche d'idées par place) : `python3 -B programmes/BANC_DES_STRATEGIES_SIMULEES.py <racine>
  --tranche <i> <n> --idees=<m>` (ou `--tranche=<i>/<n>`) ; puis
  à la main : `python3 -B programmes/BANC_DES_STRATEGIES_SIMULEES.py --assembler SORTIE1.txt SORTIE2.txt …`. Les épreuves
  tests/EPREUVES_DU_BANC_DES_STRATEGIES_SIMULEES_Mer_02-12-2026.py l'importent. Banc B2 : famille `Banc2` (tranches
  `Banc2T0`, `Banc2T1`…, arguments « --idees=240 --banc=B2 »), puis `--assembler-b2 SORTIE1.txt …` ; épreuves
  tests/EPREUVES_DU_BANC_B2_A_PLUSIEURS_GROUPES_Mer_02-12-2026.py.
③ ENTRÉE — La racine d'un dépôt (pour les programmes, le barème des frais, les réglages des types de marché et les
  seuils) ; la tranche ; le nombre d'idées. Aucun fichier de cours n'est lu.
④ CONDITIONS D'ENTRÉE — Python 3.9 et plus ; numpy (PBO, compte des essais) ; la racine porte programmes/,
  donnees/BAREME_FRAIS.csv, donnees/VALEURS_TTF.csv, donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv,
  gouvernance/REGISTRE_REGLES.md et les seuils en attente lus par `MODULE_JUGEMENT.table_des_seuils_en_attente`.
⑤ SORTIE — Le code de sortie : 0 si toutes les idées de la tranche ont été jugées · 1 si une idée n'a pas pu l'être ou si
  un contrôle interne a échoué (R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0) · 2 ligne de commande
  fausse. Sur la sortie standard : une ligne « IDEE {json} » par idée, puis un résumé de la tranche.
⑥ TRAITEMENT — Voir `main`, `jouer_une_idee` et `assembler`.
⑦ UNITÉ — Gains en EUROS pour 100 000 € par opération ; rendements en FRACTION par séance ; probabilités en fractions ;
  horizons en SÉANCES.
⑧ POURQUOI — A-1094 (méthode entière sur le banc), A-1095, A-1093, A-1137, A-1081, A-1126 ; le banc tourne sur GitHub
  (économie du forfait, A-1130). Les DATES du marché fictif commencent le 1980-01-01 : avant le 01-08-2012, le barème
  réel n'applique que le courtage (MODULE_POSITIONS.valeur_taxee ne lit aucune liste de taxe), ce qui évite d'inventer
  une liste de valeurs taxées ; ces dates ne correspondent à AUCUN cours réel (prix tirés au hasard).
⑨ CE QUI CLOCHE — ① Le talent est FABRIQUÉ : une part θ des signaux est tirée parmi les achats dont le rendement des 10
  séances suivantes dépasse la médiane ; un vrai talent a d'autres formes (le banc mesure la méthode contre CE talent).
  ② Le marché fictif est plus simple que le CAC 40 (un facteur de marché à deux régimes, 20 valeurs, bêta 1). ③ Le
  réglage « quand jouer » n'est pas décliné : toutes les versions jouent « toujours ». ④ Chaque idée est jugée seule :
  k ne compte pas les « autres stratégies déjà jugées » (A-1082), qui feraient monter la barre. ⑤ Les comparaisons de
  la grille (PBO ≤ seuil, 1 − DSR < seuil, Kelly ≥ seuil, p < seuil) sont REFAITES ici (`decider`) faute d'une
  fonction exposée par `MODULE_JUGEMENT.grille_de_validation`, qui exige en plus la déclaration, les années et le
  regard d'une vraie fiche ; les inégalités sont celles de la grille, lues le 02-12-2026 (lignes 4595-4612). ⑥ Le
  partage 70/30 des opérations est refait ici et CONFRONTÉ aux comptes de `MODULE_JUGEMENT.coupure_70_30` (écart =
  arrêt), parce que la coupure ne rend que des résumés. ⑦ Le regroupement des versions semblables pour V (A-1137) prend
  les composantes connexes du graphe « se ressemblent » (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.se_ressemblent`) :
  CHOIX TECHNIQUE du banc, la loi ne dit pas comment former les groupes. ⑧ Banc B2 : les familles, leurs réglages et
  les talents (TALENTS_B2) sont des CHOIX TECHNIQUES ; le seuil p70 < 1/N y vaut 1/(16 × familles), plus sévère qu'au
  B1 ; `grouper_les_semblables` n'est plus appelée (remplacée par le calcul unique) mais n'est pas retirée sans
  accord (R-751 ⑩) ; le tableau de B1 (`assembler`) écrit encore 1/16 en dur (défaut B1-4).
⑩ EFFET — Lit les fichiers de la racine nommés au ④ ; écrit sur la sortie standard. Deux écrivains seulement, hors du mode
  « tranche » : `--fixer-la-largeur` (la vraie ligne) et `poser_une_largeur_d_essai` (une copie jetable, épreuves seules) ;
  `declarer_une_racine_jetable` (lot C9a) écrit la MARQUE d'une racine d'épreuve, jamais une ligne de seuil.
⑪ TERMINAISON — Chaque idée est bornée (nombre de versions, de tirages et de séances fixés) ; aucun appel réseau.
"""

import itertools
import json
import math
import os
import random
import re
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))

# LES RÉGLAGES DU BANC — CHOIX TECHNIQUES du banc, déclarés ici (ce ne sont PAS des seuils de la loi : les seuils sont
# LUS dans les fichiers de la racine par `lire_les_seuils_du_banc`).
GRAINE = 20261202                 # même graine → mêmes mondes, mêmes idées, mêmes sorties
DEBUT_FICTIF = (1980, 1, 1)       # dates FICTIVES (voir ⑧ de l'en-tête)
N_SEANCES = 3000                  # ≈ 12 ans de bourse : assez pour 70/30 et les blocs de la PBO
N_VALEURS = 20
SIGNAUX_PAR_VALEUR = 50           # environ 1 000 signaux par idée sur les 12 ans
HORIZON_DU_TALENT = 10            # séances : le rendement « à venir » qui définit un signal informé
TALENTS = (0.0, 0.0, 0.10, 0.20, 0.40)   # part des signaux informés ; 0 deux fois : les idées sans talent comptent double
# (mesure locale du 02-12-2026 sur une idée : θ = 0,3 → +1,07 % de rendement à 10 séances au-dessus de la moyenne)
DERIVES_ANNUELLES = (0.0, 0.06)   # dérive du marché fictif : nulle, puis haussière (≈ un marché d'actions)
OBJECTIFS = (0.03, 0.05)          # versions : objectif × stop × horizon × variante de signal = 16 versions
STOPS = (0.03, 0.06)
HORIZONS = (10, 20)
VARIANTES = ("A", "B")            # B garde la moitié des signaux de A : des versions semblables, pas identiques
LARGEURS_DU_FILTRE_LARGE = (0.05, 0.10, 0.20, 0.30, 0.50)   # candidats comparés (A-1081) ; aucun n'est décidé
# LA COLONNE « aucun » (lot E4-2, 05-12-2026 ; superviseur R-759 du 05-12-2026, condition ② ; A-1305) : le filtre large
# n'est PAS appliqué (ni p, ni INCONNU ne bloquent) — ce n'est PAS L = 1, qui bloquerait p = 1 et les INCONNU. Elle est
# la RÉFÉRENCE de la contrainte « sans plus de fausses validées que sans filtre » d'A-1301, jamais une candidate.
SANS_FILTRE = "aucun"
COLONNES_DU_FILTRE_LARGE = tuple(str(L) for L in LARGEURS_DU_FILTRE_LARGE) + (SANS_FILTRE,)
# Le nombre de tirages du jour au hasard des 70 % n'est plus écrit ici (lot E4-2, condition ⑥ ; R-708) : il vit dans
# MODULE_CONTROLE_2_DU_HASARD.TIRAGES_DU_FILTRE_LARGE (199), lu au jeu, le MÊME que celui de la moulinette.
CALCULS_DU_CONTROLE_1 = ("dsr_groupes", "dsr_toutes", "gain_zero", "dsr_a1239")
# RETIRÉE le 11-12-2026 (A-1395, décision de Jean-Luc à 13h00, mot exact « 1 ») : la colonne « dsr_auteurs ». Elle
# était tirée, dans `_jouer_une_idee`, de la variable `m` APRÈS que celle-ci avait été réécrasée par le calcul A-1239 :
# une COPIE de « dsr_a1239 » (défaut PC-3 du RELU PRÉPARATOIRE de Cowork du 11-12-2026), et la confrontation
# « dsr_a1239 ≠ dsr_auteurs » du banc des tricheurs valait 0 par construction. Avis retenu : un faux contrôle est pire
# qu'aucun ; le calcul en vigueur (A-1239) reste ; une vraie comparaison au Sharpe dégonflé des auteurs (Bailey &
# López de Prado 2014) demande un seuil d'écart décidé par Jean-Luc, plus tard (BACKLOG A-1395). « n_auteurs », le N
# du calcul des auteurs (groupes des versions envoyées), reste écrit : il est vraiment calculé (E2 de ShB1 le confronte
# au calcul unique). Le verdict du tableau B2 ne le lit plus depuis le 11-12-2026 (défaut D3) : il lit « n_a1239 ».
# dsr_a1239 (lot E4-2) : le calcul EN VIGUEUR de la grille — groupes ONC et N sur TOUTES les versions jouées de l'idée
# (A-1239, Jean-Luc 03-12-2026 à 21h15), V sur les seules versions envoyées, comme `JUGER_UNE_FICHE._sharpe_de_l_envoi`
CALCUL_EN_VIGUEUR = "dsr_a1239"
# LE N DE CHAQUE CALCUL DU CONTRÔLE 1 QUI EN ÉCRIT UN (11-12-2026, défaut D3 du RELU PRÉPARATOIRE 3 de Cowork) : le
# nom de la case où `_jouer_une_idee` écrit le N employé par ce calcul. Le verdict « LE DÉGONFLAGE AGIT-IL ? »
# d'`assembler_b2` lit le N du calcul qu'il AFFICHE par cette table, jamais un nom écrit à part : il lisait
# « n_auteurs » (le N du calcul des auteurs, groupes des seules versions envoyées) sous une colonne « dsr_a1239 »
# (N sur toutes les versions jouées) — deux calculs, un seul verdict (R-708 : deux implémentations d'une même chose
# divergent toujours).
N_DU_CALCUL = {CALCUL_EN_VIGUEUR: "n_a1239"}
MARQUE_A1239 = "A-1239"           # écrite dans chaque idée jouée par ce code ; la règle de la largeur l'exige

# LES CASES D'E4-2 (lot E4-2, 05-12-2026 ; A-1301 : « Le banc reçoit les cases « sans talent, forte dérive » et
# « achats groupés » » ; expert E4-2 §C ; superviseur §3.4 ③ ④). Elles s'AJOUTENT aux idées de base (option
# --idees-e42=m), avec leur propre graine : les idées de base restent celles d'avant, au bit près.
GRAINE_E4_2 = 20261205
# La dérive de la case « forte dérive » : CHOIX TECHNIQUE, la plus petite de (0,12 ; 0,24 ; 0,36) qui fait passer
# p70 < 1/16 à au moins une version sans talent dans au moins une idée sur quatre (`mesurer_la_forte_derive`, sortie
# gardée : voir DERIVE_FORTE_MESURE). Raison : au banc B1, 0 % des versions sans talent passaient p70 < 1/16 (expert
# E4-2 §C) — le rôle propre du filtre large, écarter ce que la hausse du marché porte, n'avait jamais été éprouvé.
DERIVES_FORTES_ESSAYEES = (0.12, 0.24, 0.36)
DERIVE_FORTE = 0.12               # retenue par la mesure ci-dessous (la plus petite qui suffit)
# DERIVE_FORTE_MESURE — sortie de `--mesurer-la-derive` sur essai-e42, le 05-12-2026 (Paris), 21,3 s en local, 4 idées
# θ = 0, graines GRAINE_E4_2 + 900 000 + 1000 q ; gardée aussi dans PLAN_R505/preuves/E4_2_ECRITE.md :
#   « dérive 0.12 : 2 idée(s) sur 4 … ; 4 version(s) sur 64 » · « dérive 0.24 : 3 idée(s) sur 4 … ; 21 version(s) sur
#   64 » · « dérive 0.36 : 4 idée(s) sur 4 … ; 43 version(s) sur 64 » · « DÉRIVE RETENUE : 0.12 »
# La case « achats groupés » : les signaux ne tombent que les JOURS DE CHUTE du marché fictif — la part
# PART_DES_JOURS_DE_CHUTE des séances où l'indice baisse le plus (CHOIX TECHNIQUE : 5 %, assez pour ~150 jours sur
# 3 000 séances, assez peu pour que 20 valeurs achètent souvent le même jour, « vingt achats nés de la même chute »,
# A-1071).
PART_DES_JOURS_DE_CHUTE = 0.05
# dsr_groupes : la loi (A-1095 N = k ; A-1137 V sur les groupes) · dsr_toutes : V sur toutes les versions envoyées ·
# (dsr_auteurs : RETIRÉE le 11-12-2026, A-1395 — c'était une copie de dsr_a1239, voir CALCULS_DU_CONTROLE_1) · gain_zero : calcul A, « gain > 0 à 0,05 ÷ k »

# LE BANC B2 (02-12-2026, Jean-Luc à 15h04 : « Pour choisir entre les deux, il faut que les deux étaient bien testés »).
# Au banc B1, les 16 versions d'une idée forment TOUJOURS un seul groupe : N = 1, aucun dégonflage. Au banc B2, une idée
# est faite de FAMILLES qui diffèrent vraiment — univers, « quand jouer », horizons — et chaque famille est déclinée en
# 16 versions comme au B1. CHOIX TECHNIQUES du banc, calibrés pour que le rapport « groupes ÷ versions » ressemble au
# rapport « k ÷ versions » mesuré sur IND-001 / C5E10 par le lot SERIESK (k plein 122,49 pour 2 450 versions, 0,050).
GRAINE_B2 = 20261203              # autre graine que B1 : d'autres mondes
N_VALEURS_B2 = 40                 # comme le CAC 40 : de quoi donner à chaque famille un univers propre
FAMILLES_PAR_IDEE_B2 = (2, 3, 4, 5, 6)   # tirées au hasard, une par idée ; 1 retiré : une idée à une famille est le
# cas du banc B1, déjà mesuré (N = 1 partout) : il ne dirait rien de neuf
VALEURS_PAR_FAMILLE_B2 = 8        # univers d'une famille, tiré parmi les 40 (deux familles peuvent se recouper)
SIGNAUX_PAR_VALEUR_B2 = 50        # la densité de B1 par valeur : environ 400 signaux par famille sur les 12 ans
TALENTS_B2 = (0.0, 0.0, 0.20, 0.40, 0.60)   # θ = 0,1 retiré, θ = 0,6 ajouté : avec 30 par valeur, mesure locale du
# 02-12-2026, θ = 0,1 et 0,2 n'envoyaient AUCUNE version au juge (p70 < 1/N, N = 16 × familles, plus sévère qu'au B1)
QUAND_JOUER_B2 = ("toujours", "calme", "agite")   # régime du marché fictif où la famille a le droit d'acheter
HORIZONS_B2 = ((3, 5), (10, 20), (30, 40))        # paires d'horizons (séances) : des familles courtes, moyennes, longues


def _charger(racine):
    """Importe les modules de la méthode depuis la racine et les rend.

    ① RÔLE — Donner au banc les calculs installés (R-708 : on importe, on ne recopie pas).
    ② CONTEXTE D'APPEL — `main`, les épreuves.
    ③ ENTRÉE — `racine` : la racine d'un dépôt ou d'une copie.
    ④ CONDITIONS D'ENTRÉE — racine/programmes porte les modules nommés.
    ⑤ SORTIE — UNE valeur : un dictionnaire {nom court : module}.
      [rend: 1]
    ⑥ TRAITEMENT — mettre racine/programmes en tête du chemin d'import ; importer ; charger MODULE_POSITIONS par le
      chargeur du juge (comme `JUGER_UNE_FICHE`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les épreuves éprouvent le banc sur une COPIE : les modules doivent venir de la racine donnée.
    ⑨ CE QUI CLOCHE — Un module déjà importé d'une autre racine n'est pas rechargé (un seul banc par processus).
    ⑩ EFFET — Modifie sys.path.
    ⑪ TERMINAISON — Rend la main ou lève ImportError.
      [sort: non]
    """
    p = os.path.join(os.path.abspath(racine), "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import JUGE_DES_STRATEGIES as JS
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import MODULE_COURBE_DU_COMPTE as CC
    import MODULE_SHARPE_DEGONFLE as SD
    import MODULE_SURAPPRENTISSAGE as SU
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as CE
    import DATER_LES_TYPES_DE_MARCHE as D
    import JUGER_UNE_FICHE as JF
    mp = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos_banc")
    import CONTRATS_DES_FICHIERS as CT
    return {"JS": JS, "J": J, "QJ": QJ, "C2": C2, "CC": CC, "SD": SD, "SU": SU, "CE": CE, "D": D, "JF": JF, "MP": mp,
            "CT": CT}


def lire_les_seuils_du_banc(racine, M):
    """Lit dans les fichiers de la racine tous les seuils dont le banc a besoin.

    ① RÔLE — Ne jamais écrire un seuil de la loi dans le code (R-708, R-728).
    ② CONTEXTE D'APPEL — `main`, les épreuves.
    ③ ENTRÉE — `racine` ; `M` : les modules de `_charger`.
    ④ CONDITIONS D'ENTRÉE — Le REGISTRE installé porte la table de la loi ; les seuils en attente sont lisibles.
    ⑤ SORTIE — UNE valeur : {« table_loi », « attente », « pbo » : {nom : seuil}, « dsr_risque », « kelly_min »,
      « epoque_perdante », « table_ressemblance »}.
      [rend: 1]
    ⑥ TRAITEMENT — table de la loi (`table_de_la_loi` du REGISTRE) ; seuils en attente ; les DEUX seuils de PBO comparés
      (A-1093) : celui du REGISTRE installé et celui des seuils en attente ; risque du Sharpe dégonflé et Kelly ;
      seuil d'une époque perdante (version 1 de la loi : `epoque_perdante`, devenu `type_de_marche_perdant` en v2, même
      valeur 5 %) ; seuils de ressemblance.
    ⑦ UNITÉ — Fractions.
    ⑧ POURQUOI — A-1093 : « comparer 0,05 et 0,30 sur le banc avant de figer » ; les deux valeurs vivent dans deux
      fichiers à ce jour (REGISTRE v1 installé : 0,30 ; seuils en attente : 0,05).
    ⑨ CE QUI CLOCHE — Si un seuil manque, on lève : le banc ne devine pas.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    J, CE = M["J"], M["CE"]
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        loi = J.table_de_la_loi(f.read())
    att = J.table_des_seuils_en_attente(racine)
    def val(table, cle):
        """Lit un seuil ou lève.
        ① lire un seuil
        ② `lire_les_seuils_du_banc`
        ③ `table` : table de seuils · `cle` : clé
        ④ —
        ⑤ le seuil
          [rend: 1]
        ⑥ `J.seuil_de_la_loi`
        ⑦ fraction
        ⑧ R-708
        ⑨ —
        ⑩ —
        ⑪ rend ou lève ValueError.
          [sort: non]
        """
        v, r = J.seuil_de_la_loi(table, cle)
        if v is None:
            raise ValueError("seuil %r illisible : %s" % (cle, r))
        return v
    pbo = {"registre": val(loi, "surapprentissage_maximum"), "attente": val(att, "surapprentissage_maximum")}
    return {"table_loi": loi, "attente": att, "pbo": pbo,
            "dsr_risque": val(att, "sharpe_degonfle_risque_maximum"),
            "kelly_min": val(loi, "kelly_minimum"), "epoque_perdante": val(loi, "epoque_perdante"),
            "table_ressemblance": CE.lire_les_seuils(racine)}


def fabriquer_le_monde(graine, derive_annuelle, n_seances=None, n_valeurs=None):
    """Fabrique un marché FICTIF : séances, cours de chaque valeur, indice.

    ① RÔLE — Donner aux idées fictives un marché où jouer, sans aucun cours réel.
    ② CONTEXTE D'APPEL — `jouer_une_idee`, les épreuves.
    ③ ENTRÉE — `graine` (entier) · `derive_annuelle` (fraction par an, 0,06 = +6 %) · `n_seances` · `n_valeurs` (None :
      N_SEANCES et N_VALEURS lus au moment de l'appel).
    ④ CONDITIONS D'ENTRÉE — n_seances ≥ 300, n_valeurs ≥ 2.
    ⑤ SORTIE — UNE valeur : {« dates » : séances AAAA-MM-JJ (jours ouvrés depuis DEBUT_FICTIF), « cours » : {valeur :
      [{date, open, high, low, close, volume}]}, « clotures » : {valeur : {date : clôture}}, « indice » : {date :
      niveau}, « regimes » : liste de 0 (calme) / 1 (agité) par séance}.
      [rend: 1]
    ⑥ TRAITEMENT — un facteur de marché à deux régimes (chaîne de Markov, passage au régime agité 1 % par séance,
      retour au calme 4 % : 20 % du temps agité en moyenne ; calme : dérive + 0,03 %, écart-type 0,8 % par séance ;
      agité : dérive − 0,12 %, écart-type 2 % ; 0,8 × 0,03 − 0,2 × 0,12 = 0 : la dérive MOYENNE est exactement
      `derive_annuelle` ÷ 252) ; chaque valeur = marché + bruit propre (1,2 %) ; ouverture = clôture veille × petit écart ;
      plus haut / plus bas autour ; indice = moyenne des clôtures.
    ⑦ UNITÉ — Prix en euros fictifs ; rendements en fractions par séance.
    ⑧ POURQUOI — Les types de marché (hausse / baisse × calme / agité) doivent exister pour que le jour au hasard « du
      même type » et le contrôle par type aient un sens.
    ⑨ CE QUI CLOCHE — Voir ⑨ ② de l'en-tête.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Boucles bornées par n_seances × n_valeurs.
      [sort: non]
    """
    import datetime
    n_seances = N_SEANCES if n_seances is None else n_seances      # lus à l'appel : les épreuves réduisent le monde
    n_valeurs = N_VALEURS if n_valeurs is None else n_valeurs
    rng = random.Random(graine)
    d = datetime.date(*DEBUT_FICTIF)
    dates = []
    while len(dates) < n_seances:
        if d.weekday() < 5:
            dates.append(d.isoformat())
        d += datetime.timedelta(days=1)
    mu = derive_annuelle / 252.0
    regime, regimes, marche = 0, [], []
    for _ in range(n_seances):
        if regime == 0 and rng.random() < 0.01:
            regime = 1
        elif regime == 1 and rng.random() < 0.04:
            regime = 0
        regimes.append(regime)
        marche.append(rng.gauss(mu + 0.0003, 0.008) if regime == 0 else rng.gauss(mu - 0.0012, 0.020))
    cours, clotures = {}, {}
    for i in range(n_valeurs):
        v = "F%02d" % (i + 1)
        p, serie = 20.0 + 60.0 * rng.random(), []
        for t, dt in enumerate(dates):
            o = p * (1.0 + rng.gauss(0.0, 0.003))
            c = max(o * (1.0 + marche[t] + rng.gauss(0.0, 0.012)), 0.01)
            serie.append({"date": dt, "open": o, "high": max(o, c) * (1.0 + abs(rng.gauss(0.0, 0.004))),
                          "low": min(o, c) * (1.0 - abs(rng.gauss(0.0, 0.004))), "close": c, "volume": 100000})
            p = c
        cours[v] = serie
        clotures[v] = {b["date"]: b["close"] for b in serie}
    indice = {dt: sum(cours[v][t]["close"] for v in cours) / n_valeurs for t, dt in enumerate(dates)}
    return {"dates": dates, "cours": cours, "clotures": clotures, "indice": indice, "regimes": regimes}


def fabriquer_les_signaux(monde, graine, talent, signaux_par_valeur=None, valeurs=None, jours_permis=None):
    """Fabrique les signaux d'une idée (variantes A et B) au talent CONNU d'avance.

    ① RÔLE — Donner au banc des idées sans talent (θ = 0) et au talent connu (θ > 0).
    ② CONTEXTE D'APPEL — `jouer_une_idee`, les épreuves.
    ③ ENTRÉE — `monde` (de `fabriquer_le_monde`) · `graine` · `talent` θ : part des signaux INFORMÉS, entre 0 et 1 ·
      `signaux_par_valeur` (None : SIGNAUX_PAR_VALEUR lu à l'appel) · `valeurs` (None : toutes ; sinon l'ensemble des
      valeurs où l'idée achète — banc B2) · `jours_permis` (None : tous ; sinon une fonction du rang d'achat j qui dit
      si un signal est permis ce jour-là — banc B2, « quand jouer »). Avec les deux à None, le calcul et les tirages
      sont ceux du banc B1, au bit près.
    ④ CONDITIONS D'ENTRÉE — 0 ≤ θ ≤ 1 ; au moins un achat possible.
    ⑤ SORTIE — UNE valeur : {« A » : [(valeur, rang d'achat j)], « B » : idem, « avantage » : rendement moyen à
      HORIZON_DU_TALENT séances des achats de A moins celui de tous les achats possibles (fraction), « n_bons »}.
      [rend: 1]
    ⑥ TRAITEMENT — F(v, j) = clôture(j − 1 + H) ÷ ouverture(j) − 1 pour chaque achat possible (achat à l'ouverture du
      lendemain du signal, R-601) ; « bons » = achats où F dépasse la médiane ; chaque signal est tiré parmi les bons
      avec la probabilité θ, sinon parmi tous ; B garde un signal de A sur deux et tire les autres de la même façon.
    ⑦ UNITÉ — Rangs de séance ; fractions.
    ⑧ POURQUOI — Un talent connu d'avance est la seule façon de mesurer le taux de VRAIES reconnues ; θ = 0 tire tous
      les signaux sans regarder l'avenir : c'est la stratégie sans talent, dont le taux de validation est le taux de
      FAUSSES validées. L'achat est à l'ouverture du lendemain, comme `jouer_une_entree` (j = rang de l'achat).
    ⑨ CE QUI CLOCHE — Voir ⑨ ① de l'en-tête. Les doublons (même valeur, même jour) sont retirés.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Bornée par le nombre de valeurs × séances.
      [sort: non]
    """
    if not 0.0 <= talent <= 1.0:
        raise ValueError("talent %r hors de [0, 1]" % (talent,))
    signaux_par_valeur = SIGNAUX_PAR_VALEUR if signaux_par_valeur is None else signaux_par_valeur
    rng = random.Random(graine)
    H = HORIZON_DU_TALENT
    tous, fut = [], {}
    n_valeurs_jouees = 0
    for v, serie in monde["cours"].items():
        if valeurs is not None and v not in valeurs:      # B2 : l'univers propre d'une famille
            continue
        n_valeurs_jouees += 1
        for j in range(1, len(serie) - H):
            if jours_permis is not None and not jours_permis(j):   # B2 : « quand jouer » de la famille
                continue
            f = serie[j - 1 + H]["close"] / serie[j]["open"] - 1.0
            tous.append((v, j))
            fut[(v, j)] = f
    med = sorted(fut.values())[len(fut) // 2]
    bons = [x for x in tous if fut[x] > med]
    n = signaux_par_valeur * n_valeurs_jouees
    def tirer():
        """Tire un signal.
        ① un signal
        ② `fabriquer_les_signaux`
        ③ —
        ④ —
        ⑤ (valeur, j)
          [rend: 1]
        ⑥ parmi les bons avec la probabilité θ, sinon parmi tous
        ⑦ rangs
        ⑧ le talent connu
        ⑨ —
        ⑩ avance le générateur
        ⑪ rend.
          [sort: non]
        """
        return rng.choice(bons) if rng.random() < talent else rng.choice(tous)
    a = sorted(set(tirer() for _ in range(n)))
    b = sorted(set([x for i, x in enumerate(a) if i % 2 == 0] + [tirer() for _ in range(len(a) // 2)]))
    moy = sum(fut.values()) / len(fut)
    avantage = sum(fut[x] for x in a) / len(a) - moy
    return {"A": a, "B": b, "avantage": avantage, "n_bons": len(bons)}


def jours_de_chute(monde, part=None):
    """Rend la fonction « jour permis » de la case « achats groupés » : les achats dont la veille est un jour de chute.

    ① RÔLE — Fabriquer des idées dont les achats sont GROUPÉS dans le temps (expert E4-2 §① : le tirage par opération
      indépendante y devient trop indulgent ; A-1301 : la case « achats groupés »).
    ② CONTEXTE D'APPEL — `_jouer_une_idee` (case « groupes ») ; les épreuves.
    ③ ENTRÉE — `monde` (de `fabriquer_le_monde`) · `part` : la part des séances retenues (None : PART_DES_JOURS_DE_CHUTE).
    ④ CONDITIONS D'ENTRÉE — 0 < part < 1 ; au moins deux séances.
    ⑤ SORTIE — UNE valeur : une fonction du rang d'ACHAT j, vraie si la séance j − 1 (le signal) est un jour de chute.
      [rend: 1]
    ⑥ TRAITEMENT — rendement de l'indice fictif de chaque séance (clôture ÷ clôture de la veille − 1) ; les
      round(part × séances) plus fortes baisses (au moins une) forment l'ensemble des jours de chute.
    ⑦ UNITÉ — Rangs de séance.
    ⑧ POURQUOI — Des achats nés de la même chute ne sont qu'une preuve (A-1071) : la case mesure ce que le filtre en
      laisse passer sans talent, à comparer à la largeur.
    ⑨ CE QUI CLOCHE — Les jours de chute sont choisis sur TOUT le monde fictif (les 70 % et les 30 %) : c'est un choix de
      fabrication du signal (le signal fictif connaît déjà l'avenir pour θ > 0), sans effet sur le tirage du hasard.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    part = PART_DES_JOURS_DE_CHUTE if part is None else part
    if not 0.0 < part < 1.0:
        raise ValueError("part des jours de chute hors de ]0, 1[ : %r" % (part,))
    dates = monde["dates"]
    ind = monde["indice"]
    rend = [(ind[dates[t]] / ind[dates[t - 1]] - 1.0, t) for t in range(1, len(dates))]
    rend.sort()
    chute = {t for _, t in rend[:max(1, int(round(part * len(dates))))]}

    def permis(j):
        """Dit si l'achat au rang `j` est permis : la veille doit être un jour de chute.

        ① RÔLE — Le filtre « jour permis » du monde fictif.
        ② CONTEXTE D'APPEL — `fabriquer_les_signaux`, qui reçoit cette fonction de la fonction englobante.
        ③ ENTRÉE — `j` : le rang d'achat dans les dates du monde fictif, un entier.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : un booléen, vrai si la séance `j - 1` est un jour de chute.
          [rend: 1]
        ⑥ TRAITEMENT — Chercher `j - 1` dans l'ensemble des jours de chute calculé par la fonction englobante.
        ⑦ UNITÉ — Des rangs de séance.
        ⑧ POURQUOI — Des achats nés de la même chute ne sont qu'une preuve (A-1071) : ce filtre fabrique des achats
          groupés.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return (j - 1) in chute
    return permis


def versions_de_l_idee():
    """Rend la liste des versions d'une idée : (variante, objectif, stop, horizon).

    ① RÔLE — Décliner une idée en versions semblables, comme la moulinette décline une stratégie.
    ② CONTEXTE D'APPEL — `jouer_une_idee`, les épreuves.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de 16 quadruplets.
      [rend: 1]
    ⑥ TRAITEMENT — produit cartésien des réglages du banc.
    ⑦ UNITÉ — Objectif et stop en fractions ; horizon en séances.
    ⑧ POURQUOI — Des versions qui partagent leurs signaux se ressemblent : c'est ce qui fait que k < N et que V par
      groupes diffère de V sur toutes (A-1137).
    ⑨ CE QUI CLOCHE — 16 versions : bien moins que les 21 000 d'IND-001-RETEST (le banc ne mesure pas l'effet d'un N
      très grand sur la PBO, que l'article décrit : PBO de 0,75 à 0,85 avec 200 versions sans talent).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return list(itertools.product(VARIANTES, OBJECTIFS, STOPS, HORIZONS))


def familles_de_l_idee(monde, graine, talent):
    """Fabrique les FAMILLES d'une idée du banc B2 et leurs versions (16 par famille).

    ① RÔLE — Donner à une idée des versions qui diffèrent VRAIMENT (univers, « quand jouer », horizons), pour que ses
      versions forment plusieurs groupes de versions semblables, comme dans la réalité (lot SERIESK : k plein 122,49
      pour 2 450 versions d'IND-001 / C5E10).
    ② CONTEXTE D'APPEL — `_jouer_une_idee` (banc B2), les épreuves.
    ③ ENTRÉE — `monde` (de `fabriquer_le_monde`) · `graine` (entier) · `talent` θ (le même pour toutes les familles :
      c'est l'idée qui a ou n'a pas de talent).
    ④ CONDITIONS D'ENTRÉE — Le monde porte au moins VALEURS_PAR_FAMILLE_B2 valeurs ; 0 ≤ θ ≤ 1.
    ⑤ SORTIE — UNE valeur : la liste des versions, chacune {« v » : (famille, variante, objectif, stop, horizon),
      « signaux » : [(valeur, j)], « univers » : valeurs triées de la famille}, et, en tête de chaque famille, ses
      réglages dans « famille » : {valeurs, quand, horizons, avantage, n_signaux}.
      [rend: 1]
    ⑥ TRAITEMENT — F tiré dans FAMILLES_PAR_IDEE_B2 ; pour chaque famille : VALEURS_PAR_FAMILLE_B2 valeurs tirées
      parmi celles du monde, un « quand jouer » tiré dans QUAND_JOUER_B2 (calme : régime 0 le jour du signal ; agité :
      régime 1), une paire d'horizons tirée dans HORIZONS_B2, des signaux par `fabriquer_les_signaux` (au talent θ,
      SIGNAUX_PAR_VALEUR_B2 par valeur, sur l'univers et les jours permis) ; versions : variante × objectif × stop ×
      horizon de la paire, comme `versions_de_l_idee`.
    ⑦ UNITÉ — Fractions (objectif, stop) ; séances (horizons, rangs).
    ⑧ POURQUOI — Banc B2 (02-12-2026) : au banc B1, N = 1 partout, le Sharpe dégonflé des auteurs n'y a jamais
      dégonflé (preuve du lot SHARPE) ; « Pour choisir entre les deux, il faut que les deux étaient bien testés »
      (Jean-Luc, 02-12-2026, 15h04).
    ⑨ CE QUI CLOCHE — Les familles d'une même idée partagent le marché fictif : leurs versions peuvent encore se
      ressembler (corrélation des gains quotidiens ≥ 0,5) et se réunir de proche en proche ; le nombre de groupes est
      donc MESURÉ (`_jouer_une_idee`, « calibrage »), jamais supposé égal à F.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Bornée par F × (valeurs × séances).
      [sort: non]
    """
    rng = random.Random(graine)
    univ = sorted(monde["cours"])
    reg = monde["regimes"]
    n_fam = rng.choice(FAMILLES_PAR_IDEE_B2)
    out = []
    for f in range(n_fam):
        vals = sorted(rng.sample(univ, VALEURS_PAR_FAMILLE_B2))
        quand = rng.choice(QUAND_JOUER_B2)
        hs = rng.choice(HORIZONS_B2)
        if quand == "toujours":
            permis = None
        else:
            r_voulu = 0 if quand == "calme" else 1
            permis = (lambda j, r_voulu=r_voulu: reg[j - 1] == r_voulu)
        sig = fabriquer_les_signaux(monde, rng.randrange(1 << 30), talent, SIGNAUX_PAR_VALEUR_B2, set(vals), permis)
        fam = {"valeurs": vals, "quand": quand, "horizons": list(hs), "avantage": sig["avantage"],
               "n_signaux": [len(sig["A"]), len(sig["B"])]}
        for (var, tp, sl, h) in itertools.product(VARIANTES, OBJECTIFS, STOPS, hs):
            out.append({"v": (f, var, tp, sl, h), "signaux": sig[var], "univers": vals, "famille": fam})
    return out


def _sharpe(xs):
    """Sharpe NON annualisé d'une série (moyenne ÷ écart-type sans biais), ou None si l'écart-type est nul.
    ① RÔLE — Sharpe d'un groupe ou d'une version pour V (A-1137)
    ② `jouer_une_idee`
    ③ `xs` : liste de rendements
    ④ ≥ 2 valeurs
    ⑤ un nombre ou None
      [rend: 1]
    ⑥ moyenne, écart-type n − 1
    ⑦ sans unité, par séance
    ⑧ même unité que MODULE_SHARPE_DEGONFLE (⑦ de ce module)
    ⑨ —
    ⑩ —
    ⑪ rend.
      [sort: non]
    """
    n = len(xs)
    if n < 2:
        return None
    m = sum(xs) / n
    v = sum((x - m) ** 2 for x in xs) / (n - 1)
    return m / math.sqrt(v) if v > 0 else None


def grouper_les_semblables(indices, gains70, jours70, table, CE):
    """Range les versions envoyées en groupes de versions semblables (composantes connexes).

    ① RÔLE — Former les groupes dont V (variance des Sharpe de groupe) est mesurée (A-1137).
    ② CONTEXTE D'APPEL — `jouer_une_idee`, les épreuves.
    ③ ENTRÉE — `indices` : rangs des versions envoyées · `gains70` : {rang : gains quotidiens alignés, 70 %} ·
      `jours70` : {rang : ensemble (valeur, date) en position} · `table` : seuils de ressemblance · `CE` : le module.
    ④ CONDITIONS D'ENTRÉE — Celles de `CE.se_ressemblent`.
    ⑤ SORTIE — UNE valeur : une liste de groupes (listes de rangs), triée.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque paire, `se_ressemblent` ; union-find sur les paires semblables.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — López de Prado (2018) regroupe les essais semblables avant de mesurer la variance des Sharpe ; la
      ressemblance est celle de la loi (corrélation ≥ 0,5 OU chevauchement ≥ 0,5, A-791), lue au fichier.
    ⑨ CE QUI CLOCHE — Voir ⑨ ⑦ de l'en-tête (choix technique du banc). Une version qui ne trade pas (gains nuls)
      fait lever `correlation_des_gains` : elle forme alors un groupe seule.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — n² ÷ 2 paires, n ≤ 16.
      [sort: non]
    """
    parent = {i: i for i in indices}
    def chef(i):
        """Rend le représentant du groupe de i.
        ① union-find
        ② `grouper_les_semblables`
        ③ `i` : rang d'une version
        ④ —
        ⑤ un rang
          [rend: 1]
        ⑥ remonter en compressant
        ⑦ —
        ⑧ —
        ⑨ —
        ⑩ modifie `parent`
        ⑪ rend (chaîne finie).
          [sort: non]
        """
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for a, b in itertools.combinations(indices, 2):
        try:
            r = CE.se_ressemblent(gains70[a], gains70[b], jours70[a], jours70[b], table)
        except (ValueError, ZeroDivisionError, FloatingPointError):
            continue
        if r.get("semblables"):
            parent[chef(a)] = chef(b)
    g = {}
    for i in indices:
        g.setdefault(chef(i), []).append(i)
    return sorted(sorted(x) for x in g.values())


def _etat_des_types(ops, types, J, seuil):
    """Rend l'état du contrôle « elle ne perd à coup sûr dans aucun type de marché où elle joue », PAR LE JUGE.
    ① RÔLE — Donner au banc la condition des types de marché (étape 4 ③ et étape 5 ③) telle que le juge la rend
    ② CONTEXTE D'APPEL — `_jouer_une_idee`, sur les 70 % puis sur les 30 % ; donc les bancs B1, B2 et tricheurs
    ③ ENTRÉE — `ops` : opérations (`date_signal`, `date_entree`, `date_sortie`, `net`) · `types` : {date : type} du jour même · `J` : MODULE_JUGEMENT · `seuil` : `epoque_perdante`, lu à la table
    ④ CONDITIONS D'ENTRÉE — `seuil` dans ]0, 1[
    ⑤ SORTIE — « PASSE », « BLOQUE » ou « INCONNU »
      [rend: 1]
    ⑥ TRAITEMENT — l'`etat` de `J.controle_ou_la_version_joue`, avec le réglage « toujours » (les versions du banc jouent tous les jours) ; AUCUN calcul ici
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708. Jusqu'au 28-12-2026, le banc refaisait ce calcul avec l'écart-type du SEUL type, alors que le juge prend celui de TOUS les trades (variance regroupée, A-1241) : deux stops presque égaux suffisaient à bloquer, et le banc pouvait refuser une version que le juge laisse passer (note_nuit_lot_2, point 8)
    ⑨ CE QUI CLOCHE — les passages de banc d'avant cette date portent l'ancien calcul : à rejouer
    ⑩ EFFET — —
    ⑪ TERMINAISON — rend la main, ou lève ValueError (seuil hors bornes).
      [sort: non]
    """
    return J.controle_ou_la_version_joue(ops, {"quand_jouer": "toujours", "types_du_jour_meme": types,
                                               "jour_meme": True}, seuil)["etat"]


def partager_70_30(J, ops, dates, rang, frontiere, horizon):
    """Partage les opérations d'une version en 70 % et 30 %, et confronte le partage à la coupure du juge.

    ① RÔLE — Donner au banc les LISTES d'opérations de chaque part (la coupure du juge ne rend que des résumés).
    ② CONTEXTE D'APPEL — `_jouer_une_idee`, les épreuves (E5).
    ③ ENTRÉE — `J` (MODULE_JUGEMENT) · `ops` (cases `date_signal`, `net`) · `dates` (calendrier) · `rang` ({date :
      rang}) · `frontiere` (de `J.frontiere_de_la_fiche`) · `horizon` (séances).
    ④ CONDITIONS D'ENTRÉE — La frontière est une séance du calendrier.
    ⑤ SORTIE — TROIS valeurs : les opérations des 70 %, celles des 30 %, la largeur de la bande (séances).
      [rend: 3]
    ⑥ TRAITEMENT — ① `J.coupure_70_30` donne la bande (le plus grand de 21 et de l'horizon) et les comptes · ② 70 % =
      signal de rang < rang de la frontière − bande ; 30 % = rang > rang de la frontière (la règle de la coupure,
      MODULE_JUGEMENT l. 1387-1394, lue le 02-12-2026) ; depuis la réunion 2 (lot COUPURE, A-1144), les 70 % excluent
      aussi toute vente sur la frontière ou après (`J.deborde`, la purge de la coupure à horizon chiffré) · ③ comptes différents de ceux de la coupure → RuntimeError.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Voir ⑨ ⑥ de l'en-tête : la règle est refaite, donc confrontée à chaque appel.
    ⑨ CE QUI CLOCHE — La confrontation porte sur les COMPTES, pas sur l'identité de chaque opération.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève RuntimeError.
      [sort: non]
    """
    c = J.coupure_70_30(ops, dates, horizon=horizon, frontiere=frontiere)
    emb = c["embargo_seances"]
    i_f = rang[frontiere]
    o70 = [o for o in ops if rang[o["date_signal"]] < i_f - emb and not J.deborde(o, frontiere)]
    o30 = [o for o in ops if rang[o["date_signal"]] > i_f]
    if (c.get("n_70"), c.get("n_30")) != (len(o70), len(o30)):
        raise RuntimeError("partage 70/30 du banc ≠ coupure du juge : %r contre %r"
                           % ((len(o70), len(o30)), (c.get("n_70"), c.get("n_30"))))
    return o70, o30, emb


def historique_du_reglage(ops, dates, rang, frontiere, bande):
    """Rend l'historique que le hasard à météo égale demande à l'examen, tel que le juge le donne.

    ① RÔLE — Aligner le banc sur `JUGER_UNE_FICHE.achats_du_reglage` (A-1668 ; relecture du 28-12-2026, § 4) : TOUS les achats du
      réglage, y compris ceux que la purge retire des 70 % parce qu'ils se vendent sur la frontière ou après.
    ② CONTEXTE D'APPEL — `_jouer_une_idee`, une fois par version ; l'épreuve E12.
    ③ ENTRÉE — `ops` : toutes les opérations de la version · `dates`, `rang` : le calendrier et le rang de chaque date · `frontiere` ·
      `bande` : les séances retirées avant elle.
    ④ CONDITIONS D'ENTRÉE — la frontière est au calendrier, à plus de `bande` séances du début.
    ⑤ SORTIE — UNE valeur : {debut, fin, operations}, la forme que lit `MODULE_JUGEMENT.comparer_a_meteo_egale`.
      [rend: 1]
    ⑥ TRAITEMENT — fin = la dernière séance avant la bande ; les achats faits AVANT cette séance : le juge coupe les cours à
      cette séance, et sa mécanique ne joue pas un achat tombé sur la dernière.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — L'argent d'un achat purgé était investi pendant le réglage : l'oublier abaisse la moyenne passée.
    ⑨ CE QUI CLOCHE — Le juge vend à `fin` une position encore ouverte ; ici elle garde sa vraie vente. Sans effet : `comparer_a_meteo_egale`
      met à zéro l'argent investi pendant la bande, et ne lit jamais les gains de l'historique.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    fin = rang[frontiere] - bande - 1
    return {"debut": dates[0], "fin": dates[fin], "operations": [o for o in ops if rang[o["date_signal"]] + 1 < fin]}


class EcartEnMemoire:
    """Garde en mémoire, le temps d'UNE idée, l'écart estimé de `MODULE_GLISSEMENT.ecart_estime_avant`.

    ① RÔLE — Éviter de recalculer 8 fois (une par réglage de sortie) le même écart estimé d'une même séance : mesuré le
      02-12-2026 en local, ce calcul prenait 140 s sur 268 s d'une idée.
    ② CONTEXTE D'APPEL — `jouer_une_idee` (« with EcartEnMemoire(M) : … ») ; les épreuves (E4 : mêmes résultats avec et
      sans la mémoire).
    ③ ENTRÉE — `M` : les modules de `_charger` (MODULE_GLISSEMENT est importé par le juge).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — L'objet ; `__enter__` rend l'objet, `__exit__` rend None.
      [rend: 1]
    ⑥ TRAITEMENT — remplacer, le temps du bloc, la fonction du module par une enveloppe qui range le résultat sous la
      clé (identité de la série, j, fenêtre, estimateur) ; garder une référence à chaque série vue (son identité ne peut
      pas être reprise par un autre objet tant qu'elle vit) ; remettre la fonction d'origine en sortie, même sur
      exception.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La fonction ne lit que la série et le rang (⑥ de MODULE_GLISSEMENT.ecart_estime_avant) : la mettre en
      mémoire ne change aucun résultat ; l'épreuve E4 le vérifie, et rougit si la clé oublie un champ.
    ⑨ CE QUI CLOCHE — Remplacer une fonction d'un module le temps d'un bloc est un geste fort : il est borné au bloc et
      au processus du banc (jamais dans le circuit).
    ⑩ EFFET — Modifie MODULE_GLISSEMENT.ecart_estime_avant le temps du bloc.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def __init__(self, M):
        """Prépare la mémoire.
        ① construire
        ② `jouer_une_idee`
        ③ `self` · `M` : modules
        ④ —
        ⑤ —
          [rend: rien]
        ⑥ ranger
        ⑦ —
        ⑧ —
        ⑨ —
        ⑩ —
        ⑪ rend.
          [sort: non]
        """
        import MODULE_GLISSEMENT as G
        self.G, self.memoire, self.series, self.origine = G, {}, [], None

    def __enter__(self):
        """Pose l'enveloppe.
        ① poser
        ② with
        ③ `self`
        ④ —
        ⑤ l'objet
          [rend: 1]
        ⑥ remplacer la fonction
        ⑦ —
        ⑧ ⑧ de la classe
        ⑨ —
        ⑩ modifie le module
        ⑪ rend.
          [sort: non]
        """
        self.origine = self.G.ecart_estime_avant
        origine, mem, garde = self.origine, self.memoire, self.series

        def enveloppe(serie, j, *a, **k):
            """Écart estimé en mémoire.
            ① mémoire
            ② `cout_du_glissement`
            ③ `serie`, `j`, `*a`, `**k` : ceux d'`ecart_estime_avant`
            ④ —
            ⑤ l'écart ou None
              [rend: 1]
            ⑥ chercher, sinon calculer et ranger
            ⑦ fraction
            ⑧ ⑧ de la classe
            ⑨ —
            ⑩ remplit la mémoire
            ⑪ rend.
              [sort: non]
            """
            cle = (id(serie), j, a, tuple(sorted(k.items())))
            if cle not in mem:
                garde.append(serie)
                mem[cle] = origine(serie, j, *a, **k)
            return mem[cle]
        self.G.ecart_estime_avant = enveloppe
        return self

    def __exit__(self, *exc):
        """Remet la fonction d'origine.
        ① défaire
        ② with
        ③ `self` · `*exc` : l'exception éventuelle (ignorée)
        ④ —
        ⑤ None
          [rend: 1]
        ⑥ remettre
        ⑦ —
        ⑧ ⑥ de la classe
        ⑨ —
        ⑩ modifie le module
        ⑪ rend.
          [sort: non]
        """
        self.G.ecart_estime_avant = self.origine
        return None


def jouer_une_idee(racine, M, S, graine, talent, derive, memoire=True, banc="B1", case="base"):
    """Fait passer UNE idée (voir `_jouer_une_idee`), avec ou sans la mémoire des écarts (`EcartEnMemoire`).
    ① RÔLE — enveloppe
    ② `main`, épreuves
    ③ `racine`, `M`, `S`, `graine`, `talent`, `derive`, `banc`, `case` : ceux de `_jouer_une_idee` · `memoire` : vrai par défaut ; faux pour l'épreuve E4
    ④ —
    ⑤ le rendu de `_jouer_une_idee`
      [rend: 1]
    ⑥ ouvrir la mémoire, jouer, la refermer
    ⑦ —
    ⑧ ⑧ d'EcartEnMemoire
    ⑨ —
    ⑩ ⑩ d'EcartEnMemoire
    ⑪ rend.
      [sort: non]
    """
    if not memoire:
        return _jouer_une_idee(racine, M, S, graine, talent, derive, banc, case)
    with EcartEnMemoire(M):
        return _jouer_une_idee(racine, M, S, graine, talent, derive, banc, case)


def _jouer_une_idee(racine, M, S, graine, talent, derive, banc="B1", case="base"):
    """Fait passer UNE idée fictive (16 versions) par toute la méthode ; rend ce que chaque filtre a dit.

    ① RÔLE — Le cœur du banc.
    ② CONTEXTE D'APPEL — `main` (une fois par idée), les épreuves.
    ③ ENTRÉE — `racine` · `M` (modules) · `S` (seuils, `lire_les_seuils_du_banc`) · `graine` · `talent` θ · `derive`
      (fraction par an) · `banc` : « B1 » (16 versions qui partagent leurs signaux, 20 valeurs) ou « B2 » (des familles
      qui diffèrent vraiment, `familles_de_l_idee`, 40 valeurs) · `case` (lot E4-2) : « base » (les idées d'avant),
      « forte_derive » (θ = 0 attendu, dérive forte passée par l'appelant) ou « groupes » (signaux les seuls jours de
      chute, `jours_de_chute`) ; B1 seulement.
    ④ CONDITIONS D'ENTRÉE — Celles des modules appelés ; une case inconnue, ou une case d'E4-2 au banc B2, lève
      ValueError.
    ⑤ SORTIE — UNE valeur : un dictionnaire sérialisable : paramètres, avantage, PBO, et par largeur du filtre large :
      versions envoyées, k, groupes, et par version envoyée les états des contrôles du juge ; plus, par version, les
      états de l'étape 4. Au banc B2 en plus : « familles » (réglages de chaque famille) et « calibrage » (versions,
      versions actives, groupes et k plein mesurés sur TOUTES les versions actives, 70 %) ; et, par version jugée,
      « n_auteurs » : le N réellement employé par le Sharpe dégonflé des auteurs. Depuis le lot E4-2 : « case »,
      « controle_1 » = MARQUE_A1239, la colonne « aucun » dans « par_largeur », et par version jugée « dsr_a1239 »,
      « n_a1239 » ; à l'étape 4, « p_hasard70 », « tirages_hasard70 », « raison_hasard70 ».
      [rend: 1]
    ⑥ TRAITEMENT — ① monde et signaux (B2 : familles) · ② découpage du jour même par `QJ.decoupage_du_jour_meme` sur l'indice fictif,
      avec les réglages lus (`D.lire_les_reglages`) · ③ chaque version jouée par `JS.jouer_une_entree` (frais du
      barème réel ; « net » = gain frais ET glissement payés, R-505 v2 étape 4 ①) · ④ coupure : frontière par
      `J.frontiere_de_la_fiche`, bande par `J.coupure_70_30`, partage confronté à ses comptes · ⑤ courbes du compte
      (`CC.courbe_du_compte`) sur 70 % et 30 % · ⑥ PBO sur les 70 %, toutes versions (`SU.probabilite_de_surapprentissage`)
      · ⑦ étape 4 par version : gain > 0 ; p70 < 1/N (`J.probabilite_que_le_gain_soit_du_hasard`, jugé par
      `C2.juger_la_barre`) ; jour au hasard du même type sur les 70 % (`C2.tirer_le_jour_au_hasard`, 
      `C2.TIRAGES_DU_FILTRE_LARGE` tirages, mesuré UNE fois par `C2.mesurer_le_hasard`, jugé à chaque largeur par
      `C2.juger_la_barre` ; « aucun » : non appliqué) ; la mécanique de l'achat par `C2.mecanique_du_tirage` (une
      mémoire par idée, partagée par réglage de sortie) ; types
      perdants · ⑧ pour chaque largeur : versions envoyées ; k = `CE.mesurer_le_nombre_effectif` (k prudent arrondi au
      dessus, borné par le nombre envoyé ; 1 si une seule) ; groupes ; contrôle 1 par les trois calculs ; contrôle 2
      (`C2.controle_2` « 30 ») ; types ; Kelly (`JF._kelly`) ; contrôle 1 EN VIGUEUR (A-1239) : groupes ONC formés
      UNE fois sur les gains des 70 % de TOUTES les versions (série plate sans opération), N = toutes les versions,
      V = 1/(T − 1) depuis A-1385 (`J.mesurer_le_sharpe_degonfle_par_groupes`, `membres_sans_serie`).
    ⑦ UNITÉ — Euros, fractions.
    ⑧ POURQUOI — A-1094 ① : « faire passer toute la méthode sur le banc […] et mesurer, filtre par filtre puis tous
      ensemble, le taux de fausses stratégies validées et le taux de vraies reconnues ».
    ⑨ CE QUI CLOCHE — Les tirages du jour au hasard sur les 30 % sont faits UNE fois avec le nombre exigé par la barre
      la plus stricte (k = 16) et comparés à chaque barre : même résultat qu'un tirage par barre, en moins de calcul,
      à la graine près. Le p du calcul A (gain > 0) est calculé une fois au seuil le plus strict, pour la même raison.
    ⑩ EFFET — Lit les réglages des types de marché et le barème ; aucune écriture.
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    JS, J, QJ, C2, CC, SD, SU, CE, D, JF, MP = (M[x] for x in ("JS", "J", "QJ", "C2", "CC", "SD", "SU", "CE", "D", "JF",
                                                               "MP"))
    import numpy as np
    if case not in ("base", "forte_derive", "groupes") or (banc != "B1" and case != "base"):
        raise ValueError("case %r inconnue au banc %r (les cases d'E4-2 sont du banc B1)" % (case, banc))
    if banc == "B2":
        monde = fabriquer_le_monde(graine, derive, n_valeurs=N_VALEURS_B2)
        descr = familles_de_l_idee(monde, graine + 1, talent)
        sig = None
    elif banc == "B1":
        monde = fabriquer_le_monde(graine, derive)
        sig = fabriquer_les_signaux(monde, graine + 1, talent,
                                    jours_permis=jours_de_chute(monde) if case == "groupes" else None)
    else:
        raise ValueError("banc inconnu : %r" % (banc,))
    dates, cours, clot = monde["dates"], monde["cours"], monde["clotures"]
    reg = D.lire_les_reglages(racine)
    dec = QJ.decoupage_du_jour_meme(monde["indice"], reg["fenetre_de_volatilite"], reg["centile_d_agitation"])
    univ = sorted(cours)
    rang = {d: i for i, d in enumerate(dates)}
    fr = J.frontiere_de_la_fiche({}, dates, None)
    i_f = rang[fr]
    if banc == "B1":
        descr = [{"v": x, "signaux": sig[x[0]], "univers": univ} for x in versions_de_l_idee()]
    N = len(descr)
    # LA MÉCANIQUE UNIQUE DU TIRAGE (lot E4-2, 05-12-2026 ; superviseur R-759, condition ⑤ ; R-708) : `entree_de` et
    # `admis`, écrits ici jusque-là, sont ceux de `C2.mecanique_du_tirage` ; une mémoire par idée, partagée par réglage
    # de sortie (la clé d'avant, (tp, sl, h), plus le barème)
    memoire = {}
    admis = C2.mecanique_du_tirage(JS, cours, None, None, None, MP, None, None, None, None, seances=dates)[1]

    seances70, seances30 = dates[:i_f], dates[i_f + 1:]
    par_version = []
    for de in descr:
        tp, sl, h = de["v"][-3:]
        e = C2.mecanique_du_tirage(JS, cours, tp, sl, h, MP, None, None, None, memoire, seances=dates)[0]
        ops = []
        for (v, j) in de["signaux"]:
            if admis(v, j):
                o = e(v, j)
                if o is not None:
                    ops.append(dict(o, valeur=v, date_signal=dates[j - 1]))
        o70, o30, emb = partager_70_30(J, ops, dates, rang, fr, h)
        k70 = CC.courbe_du_compte(o70, seances70, clot)
        k30 = CC.courbe_du_compte(o30, seances30, clot)
        par_version.append({"v": de["v"], "univ": de["univers"], "e": e, "o70": o70, "o30": o30, "r70": k70["rendements"],
                            "g70": k70["gains_eur"], "r30": k30["rendements"], "emb": emb,
                            "reglage": historique_du_reglage(ops, dates, rang, fr, emb)})

    # ⑥ LA PBO, sur les 70 %, TOUTES les versions (étape 5, contrôle 5)
    mat = np.array([pv["r70"] for pv in par_version]).T
    try:
        pbo = float(SU.probabilite_de_surapprentissage(mat)["pbo"])
    except (ValueError, ArithmeticError) as x:
        pbo, pbo_raison = None, str(x)
    else:
        pbo_raison = ""

    # ⑦ L'ÉTAPE 4, version par version
    periode70 = (dates[0], dates[i_f - 1])
    periode30 = (dates[i_f + 1], dates[-1])
    s70 = 1.0 / N
    for pv in par_version:
        o70 = pv["o70"]
        e4 = {"n70": len(o70), "gain70": sum(o["net"] for o in o70)}
        try:
            e4["p70"] = J.probabilite_que_le_gain_soit_du_hasard(o70, s70)
        except ValueError as x:
            e4["p70"], e4["p70_raison"] = None, str(x)[:120]
        rendu = C2.tirer_le_jour_au_hasard(o70, cours, pv["univ"], pv["e"], admis, periode70, dec,
                                           C2.TIRAGES_DU_FILTRE_LARGE)
        m = C2.mesurer_le_hasard(o70, rendu)
        e4["p_hasard70"], e4["tirages_hasard70"], e4["raison_hasard70"] = m["valeur"], m["tirages"], m["raison"][:120]
        e4["hasard70"] = {SANS_FILTRE: "NON APPLIQUÉ"}
        for L in LARGEURS_DU_FILTRE_LARGE:
            e4["hasard70"][str(L)] = ("INCONNU" if m["raison"] else
                                      C2.juger_la_barre(m["valeur"], m["tirages"], L)[0])
        e4["types70"] = _etat_des_types(o70, dec.types, J, S["epoque_perdante"])
        e4["p70_etat"] = C2.juger_la_barre(e4["p70"], None, s70)[0]
        e4["base"] = bool(e4["gain70"] > 0 and e4["p70_etat"] == "PASSE" and e4["types70"] == "PASSE")
        pv["e4"] = e4

    # contrôles des 30 % qui ne dépendent pas de k : calculés une fois par version qui pourrait être envoyée
    k_max = N
    s_gain_strict, _ = J.seuil_de_la_loi(S["table_loi"], "seuil_de_preuve", k_max)
    s_has_strict, _ = J.seuil_de_la_loi(S["table_loi"], "seuil_du_hasard", k_max)
    n30 = C2.nombre_de_tirages(s_has_strict)
    table_c2 = {"seuil_du_hasard": S["table_loi"]["seuil_du_hasard"]}
    if "tirages_du_hasard_maximum" in S["attente"]:
        table_c2["tirages_du_hasard_maximum"] = S["attente"]["tirages_du_hasard_maximum"]
    candidats = [i for i, pv in enumerate(par_version) if pv["e4"]["base"]]
    for i in candidats:
        pv = par_version[i]
        o30 = pv["o30"]
        e5 = {"n30": len(o30), "gain30": sum(o["net"] for o in o30), "sharpe30": _sharpe(pv["r30"])}
        try:
            e5["p_gain30"] = J.probabilite_que_le_gain_soit_du_hasard(o30, s_gain_strict)
        except ValueError as x:
            e5["p_gain30"], e5["p_gain30_raison"] = None, str(x)[:120]
        # l'historique du réglage, celui du juge (A-1668)
        pv["rendu30"] = C2.tirer_le_jour_au_hasard(o30, cours, pv["univ"], pv["e"], admis, periode30, dec, n30,
                                                   reglage=pv["reglage"])
        e5["types30"] = _etat_des_types(o30, dec.types, J, S["epoque_perdante"])
        kel, kr = JF._kelly(racine, None, o30)
        e5["kelly"] = None if kel is None else kel["kelly"]
        pv["e5"] = e5

    # ⑧ PAR LARGEUR DU FILTRE LARGE : envoyées, k, groupes, contrôles 1 et 2
    # Réunion 3 (02-12-2026, décision du Chat de 21h33, A-1160) : le regroupement est celui du juge, ONC sur les gains
    # (lot SHFIX, A-1152) ; le banc suit le calcul publié — les jours en position n'y servent plus.
    gains70 = {}
    for i in candidats:
        pv = par_version[i]
        gains70[i] = list(pv["g70"])
    # LE CONTRÔLE 1 EN VIGUEUR (A-1239, Jean-Luc 03-12-2026 à 21h15 ; lot E4-2) : les groupes et N sur TOUTES les versions
    # jouées de l'idée, une fois — une version sans opération y entre comme série plate (`g70` de la courbe du compte)
    try:
        groupes_tous = CE.grouper_les_versions_semblables(list(range(N)), {i: list(pv["g70"])
                                                                            for i, pv in enumerate(par_version)}, None)
        raison_tous = ""
    except ValueError as x:
        groupes_tous, raison_tous = None, str(x)[:120]
    par_largeur = {}
    for L in COLONNES_DU_FILTRE_LARGE:
        env = envoyees_de_la_colonne(candidats, [pv["e4"] for pv in par_version], L)
        res = {"envoyees": env, "k": None, "groupes": None, "juge": {}}
        if env:
            if len(env) == 1:
                k = 1
            else:
                mk = CE.mesurer_le_nombre_effectif(np.array([gains70[i] for i in env]), 0.05)
                k = max(1, min(len(env), int(math.ceil(mk["k_prudent"] - 1e-9))))
            groupes = CE.grouper_les_versions_semblables(env, gains70, None)   # ONC, plafond du juge
            res["k"], res["groupes"] = k, groupes
            sh_toutes = [par_version[i]["e5"]["sharpe30"] for i in env]
            sh_groupes = []
            for g in groupes:
                moy = [sum(par_version[i]["r30"][t] for i in g) / len(g) for t in range(len(seances30))]
                sh_groupes.append(_sharpe(moy))
            s_gain, _ = J.seuil_de_la_loi(S["table_loi"], "seuil_de_preuve", k)
            for i in env:
                pv = par_version[i]
                e5 = pv["e5"]
                j = {}
                for nom, sh in (("dsr_groupes", sh_groupes), ("dsr_toutes", sh_toutes)):
                    if k > 1 and (len([x for x in sh if x is not None]) < 2):
                        j[nom] = "INCONNU"
                        continue
                    m, r = J.mesurer_le_sharpe_degonfle(pv["r30"], k, [x for x in sh if x is not None])
                    j[nom] = "INCONNU" if m is None else ("PASSE" if 1.0 - m["sharpe_degonfle"] < S["dsr_risque"]
                                                         else "BLOQUE")
                # LE calcul unique (lot SHARPE, A-1152) : N = nombre de groupes ; V = 1/(T − 1) depuis A-1385
                m, r = J.mesurer_le_sharpe_degonfle_par_groupes(pv["r30"], [[par_version[x]["r30"] for x in g]
                                                                           for g in groupes],
                                                                versions_envoyees=len(env))   # SH-2
                j["n_auteurs"] = None if m is None else m["nombre_d_essais"]
                # A-1239 : N sur toutes les versions jouées, les membres non envoyés comptés sans série ; V = 1/(T − 1)
                # (A-1385), qui ne dépend plus des séries des groupes
                if groupes_tous is None:
                    m = None
                else:
                    _e = set(env)
                    m, r = J.mesurer_le_sharpe_degonfle_par_groupes(
                        pv["r30"], [[par_version[x]["r30"] for x in g if x in _e] for g in groupes_tous],
                        versions_envoyees=N, membres_sans_serie=[sum(1 for x in g if x not in _e) for g in groupes_tous])
                j[N_DU_CALCUL[CALCUL_EN_VIGUEUR]] = None if m is None else m["nombre_d_essais"]   # « n_a1239 »
                j["dsr_a1239"] = "INCONNU" if m is None else ("PASSE" if 1.0 - m["sharpe_degonfle"] < S["dsr_risque"]
                                                             else "BLOQUE")
                p = e5["p_gain30"]
                j["gain_zero"] = "INCONNU" if p is None else ("PASSE" if p < s_gain else "BLOQUE")
                c2 = C2.controle_2(pv["o30"], pv["rendu30"], "30", k=k, table=table_c2)
                j["hasard30"] = c2["etat"]
                j["p_hasard30"] = c2["valeur"]
                j["types30"] = e5["types30"]
                j["kelly"] = ("INCONNU" if e5["kelly"] is None else
                              ("PASSE" if e5["kelly"] >= S["kelly_min"] else "BLOQUE"))
                res["juge"][str(i)] = j
        par_largeur[L] = res

    sortie = {"graine": graine, "talent": talent, "derive": derive, "pbo": pbo, "pbo_raison": pbo_raison,
              "versions": [{"v": pv["v"], "e4": pv["e4"], "e5": pv.get("e5")} for pv in par_version],
              "par_largeur": par_largeur, "case": case, "controle_1": MARQUE_A1239,
              "groupes_a1239": None if groupes_tous is None else len(groupes_tous), "raison_a1239": raison_tous}
    if banc == "B1":
        sortie["avantage"], sortie["n_signaux"] = sig["avantage"], [len(sig["A"]), len(sig["B"])]
        return sortie
    # ⑨ B2 — LE CALIBRAGE : groupes et k plein sur TOUTES les versions actives (au moins une opération sur les 70 %),
    # comme le lot SERIESK a mesuré k sur les 2 450 versions d'IND-001 qui ont des opérations (245 sans, exclues)
    familles = []
    for de in descr:
        if de["famille"] not in familles:
            familles.append(de["famille"])
    sortie["banc"] = "B2"
    sortie["familles"] = familles
    sortie["avantage"] = sum(f["avantage"] for f in familles) / len(familles)
    sortie["n_signaux"] = [sum(f["n_signaux"][0] for f in familles), sum(f["n_signaux"][1] for f in familles)]
    actives = [i for i, pv in enumerate(par_version) if pv["o70"]]
    gains_t = {i: list(par_version[i]["g70"]) for i in actives}
    gr_t = CE.grouper_les_versions_semblables(actives, gains_t, None)   # ONC, plafond du juge (réunion 3)
    k_plein = (CE.mesurer_le_nombre_effectif(np.array([gains_t[i] for i in actives]), 0.05)["k_plein"]
               if len(actives) > 1 else float(len(actives)))
    sortie["calibrage"] = {"versions": N, "actives": len(actives), "groupes": len(gr_t), "k_plein": k_plein,
                           "familles": len(familles)}
    return sortie


def envoyees_de_la_colonne(candidats, e4_par_version, colonne):
    """Rend les versions envoyées au juge dans une colonne du filtre large (une largeur, ou « aucun »).

    ① RÔLE — Dire, en un seul endroit, ce que la colonne « aucun » veut dire : le filtre large n'est PAS appliqué
      (superviseur R-759 du 05-12-2026, condition ② : « pas de filtre » n'est pas L = 1, qui bloquerait p = 1 et les
      INCONNU).
    ② CONTEXTE D'APPEL — `_jouer_une_idee`, une fois par colonne ; l'épreuve E8 du lot E4-2.
    ③ ENTRÉE — `candidats` : rangs des versions qui passent les autres conditions de l'étape 4 · `e4_par_version` : la
      case « e4 » de chaque version (rang → dictionnaire, « hasard70 » : {colonne : état}) · `colonne` : texte d'une
      largeur de LARGEURS_DU_FILTRE_LARGE, ou SANS_FILTRE.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des rangs envoyés, dans l'ordre des candidats.
      [rend: 1]
    ⑥ TRAITEMENT — « aucun » : tous les candidats ; sinon ceux dont l'état du filtre à cette largeur est PASSE.
    ⑦ UNITÉ — Rangs.
    ⑧ POURQUOI — La colonne « aucun » est la RÉFÉRENCE de la règle d'A-1301 (A-1305).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if colonne == SANS_FILTRE:
        return list(candidats)
    return [i for i in candidats if e4_par_version[i]["hasard70"][colonne] == "PASSE"]


def decider(idee, S, largeur, calcul_1, seuil_pbo):
    """Rend, pour une idée jouée et UNE combinaison de choix, la liste des versions validées.

    ① RÔLE — Combiner les contrôles comme le fait la grille du juge, pour une combinaison de choix à comparer.
    ② CONTEXTE D'APPEL — `assembler`, les épreuves.
    ③ ENTRÉE — `idee` : le rendu de `jouer_une_idee` (relu du JSON) · `S` : non lu (gardé pour la signature) ·
      `largeur` : texte d'une largeur du filtre large · `calcul_1` : un de CALCULS_DU_CONTROLE_1 · `seuil_pbo` : nombre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des rangs des versions validées (vide si aucune).
      [rend: 1]
    ⑥ TRAITEMENT — PBO ≤ seuil (une PBO égale passe, comme la grille) ; puis, pour chaque version envoyée : contrôle 1
      choisi, jour au hasard, types et Kelly tous « PASSE » ; un INCONNU ne valide jamais (DÉL-D26), une case absente
      non plus (lot E4-2 : `largeur` peut valoir « aucun », et `calcul_1` « dsr_a1239 », absent des idées d'avant).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑨ ⑤ de l'en-tête.
    ⑨ CE QUI CLOCHE — Recopie des inégalités de la grille (⑨ ⑤ de l'en-tête).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    pbo = idee.get("pbo")
    if pbo is None or not pbo <= seuil_pbo:
        return []
    res = idee["par_largeur"][largeur]
    ok = []
    for i, j in res["juge"].items():
        # .get (lot E4-2) : une idée d'avant ce lot n'a pas « dsr_a1239 » — absent = jamais PASSE (DÉL-D26)
        if all(j.get(c) == "PASSE" for c in (calcul_1, "hasard30", "types30", "kelly")):
            ok.append(int(i))
    return sorted(ok)


COLONNES_DE_LA_GRILLE = ("hasard30", "types30", "kelly")   # les cases que `decider` exige en plus du contrôle 1
# Les autres cases d'une version jugée que les tableaux LISENT ou affichent (superviseur R-759 du 11-12-2026 :
# `assembler_b2` lit « n_auteurs » ; retiré, l'assemblage n'était pas refusé et « agit » passait de vrai à faux). La
# liste reste écrite À LA MAIN : la déduire de ce que chaque assembleur lit (propriété) est inscrit au BACKLOG, A-1395.
# Depuis le 11-12-2026 (défaut D3), `assembler_b2` lit « n_a1239 » et plus « n_auteurs » ; « n_auteurs » reste dans la
# liste (règle la plus stricte : un refus de trop ne fausse aucun verdict) — son retrait attend la liste par propriété.
COLONNES_LUES_EN_PLUS = ("n_auteurs", "n_a1239", "p_hasard30")
DEBUT_D_UN_REFUS_DE_MESURE = "REFUS DU TABLEAU DE MESURE"


def refus_des_colonnes_absentes(idees, calculs):
    """Rend les raisons de REFUSER un tableau de mesure : une colonne de calcul absente d'une version jugée.

    ① RÔLE — LE test unique (R-708) qui empêche un tableau de mesure de compter un calcul ABSENT comme « non PASSE ».
      Appelé par `assembler` (banc B1), `assembler_b2` (banc B2) et `BANC_DES_TRICHEURS.assembler`.
    ② CONTEXTE D'APPEL — En tête de ces trois assembleurs ; les épreuves (E11 du banc des tricheurs, E12 du banc B2).
    ③ ENTRÉE — `idees` : les idées relues (`lire_les_idees`, qui pose « _sortie ») · `calculs` : les noms des colonnes
      que le tableau LIT dans chaque version jugée (ex. ("dsr_a1239", "gain_zero", "hasard30", "types30", "kelly")).
    ④ CONDITIONS D'ENTRÉE — Chaque idée a « par_largeur » {largeur : {« juge » : {rang : {colonne : état}}}}.
    ⑤ SORTIE — UNE valeur : une liste de textes, vide = toutes les colonnes lues sont présentes partout ; sinon une
      phrase par (colonne, sortie), qui nomme la colonne, la sortie (la tranche) et le nombre de versions touchées.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque idée, chaque largeur, chaque version jugée, chaque colonne de `calculs` : clé absente →
      comptée sous (colonne, « _sortie » de l'idée, ou « sortie inconnue »).
    ⑦ UNITÉ — Comptes de versions jugées.
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026 sur 3ceeb6fc3 (« RUSTINE, À REPRENDRE », BLOQUANT selon A-1057) :
      les preuves publiées etudes/R505_V2/preuves/B2/T0.txt à T3.txt n'ont AUCUNE colonne « dsr_a1239 » ; `decider`
      la lisait par `.get`, absente = jamais PASSE (DÉL-D26), et le tableau B2 rendait « θ = 0 (FAUSSES validées)
      0/94 (0 %) [0.0 ; 3.9] » — sous les 5 % d'A-1381 : la porte P-BANC se serait ouverte sur un calcul absent.
      Décision du Chat, 11-12-2026 vers 14h15, règle la plus stricte, À CONFIRMER par Jean-Luc (BACKLOG A-1395) :
      dans un tableau de MESURE, une colonne absente fait refuser l'assemblage ; DÉL-D26 (un INCONNU ne valide
      jamais) reste vrai pour la grille du juge, où une case présente vaut INCONNU, pas pour un tableau de mesure.
    ⑨ CE QUI CLOCHE — Une colonne PRÉSENTE mais d'un autre calcul (une copie sous un autre nom, le cas PC-3) ne se
      voit pas ici ; une valeur présente hors de PASSE/BLOQUE/INCONNU n'est pas refusée ici.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    manques = {}
    for d in idees:
        for res in (d.get("par_largeur") or {}).values():
            for j in (res.get("juge") or {}).values():
                for c in calculs:
                    if c not in j:
                        k = (c, d.get("_sortie") or "sortie inconnue")
                        manques[k] = manques.get(k, 0) + 1
    return ["colonne « %s » absente de %d version(s) jugée(s) — sortie %s : un calcul absent ne compte pas « non "
            "PASSE » dans un tableau de mesure (décision du Chat du 11-12-2026, à confirmer par Jean-Luc, A-1395)"
            % (c, n, s) for (c, s), n in sorted(manques.items())]


def texte_du_refus_de_mesure(refus):
    """Rend le texte affiché à la place d'un tableau refusé.
    ① RÔLE — Un seul texte pour les trois assembleurs (R-708).
    ② CONTEXTE D'APPEL — `assembler`, `assembler_b2`, `BANC_DES_TRICHEURS.assembler`.
    ③ ENTRÉE — `refus` : rendu non vide de `refus_des_colonnes_absentes`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, qui commence par DEBUT_D_UN_REFUS_DE_MESURE.
      [rend: 1]
    ⑥ TRAITEMENT — Une ligne de tête, une ligne par raison.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Aucun chiffre d'un tableau refusé n'est rendu, pour qu'il ne soit pas recopié.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "\n".join(["%s — aucun tableau n'est rendu :" % DEBUT_D_UN_REFUS_DE_MESURE] + ["  · " + r for r in refus])


def lire_les_idees(chemins):
    """Relit les lignes « IDEE {json} » de sorties du banc.
    ① RÔLE — Réunir les tranches jouées sur GitHub
    ② `assembler`
    ③ `chemins` : chemins de SORTIE.txt
    ④ fichiers lisibles
    ⑤ une liste de dictionnaires, et le nombre de lignes « ÉCHEC » vues ; chaque dictionnaire reçoit la clé
      « _sortie » (le chemin lu), pour que `refus_des_colonnes_absentes` nomme la tranche
      [rend: 2]
    ⑥ lire, garder les lignes qui commencent par « IDEE », décoder
    ⑦ —
    ⑧ une tranche peut être rejouée : un doublon (même graine, talent, dérive, case — « base » si absente) est refusé
    ⑨ —
    ⑩ lit
    ⑪ rend ou lève ValueError sur un doublon.
      [sort: non]
    """
    idees, vus, echecs = [], set(), 0
    for ch in chemins:
        with open(ch, encoding="utf-8") as f:
            for l in f:
                if l.startswith("IDEE "):
                    d = json.loads(l[5:])
                    cle = (d["graine"], d["talent"], d["derive"], d.get("case", "base"))
                    if cle in vus:
                        raise ValueError("idée en double : %r (%s)" % (cle, ch))
                    vus.add(cle)
                    d["_sortie"] = ch   # pour nommer la tranche dans un refus (`refus_des_colonnes_absentes`)
                    idees.append(d)
                elif l.startswith("ÉCHEC "):
                    echecs += 1
    return idees, echecs


def tranches_qui_manquent(chemins):
    """Rend les raisons de refuser un assemblage : tranche absente, coupée, en double, ou d'un autre découpage.
    ① RÔLE — Ne jamais rendre un tableau sur une partie des idées sans le dire
    ② `main` (« --assembler », « --assembler-b2 »)
    ③ `chemins` : chemins de SORTIE.txt
    ④ fichiers lisibles
    ⑤ une liste de phrases, vide si tout y est
      [rend: 1]
    ⑥ l'en-tête « BANC <banc> — tranche i/n, <m> idées au total » et la ligne « FIN DE TRANCHE i/n : <k> idée(s) jouée(s) » de chaque
      sortie : un seul banc, un seul n, un seul m ; chaque i de 0 à n-1 une fois ; autant de lignes « IDEE » que la fin en annonce
    ⑦ —
    ⑧ superviseur R-759 du 24-12-2026, S-6 : trois sorties sur quatre rendaient un tableau, code 0, « Échecs relevés : 0 » ; R-734
    ⑨ —
    ⑩ lit
    ⑪ rend.
      [sort: non]
    """
    refus, vues, decoupages = [], [], set()
    for ch in chemins:
        with open(ch, encoding="utf-8") as f:
            texte = f.read()
        tetes = re.findall(r"^BANC (\S+) — tranche (\d+)/(\d+), (\d+) idées au total", texte, re.M)
        fins = re.findall(r"^FIN DE TRANCHE (\d+)/(\d+) : (\d+) idée", texte, re.M)
        if len(tetes) != 1:
            refus.append("%s : %d en-tête(s) de tranche, attendu 1" % (ch, len(tetes)))
            continue
        banc, i, n, m = tetes[0]
        decoupages.add((banc, n, m))
        vues.append(int(i))
        if len(fins) != 1 or fins[0] != (i, n, str(len(re.findall(r"^IDEE ", texte, re.M)))):
            refus.append("%s : tranche %s/%s coupée ou incomplète (fin lue : %s)" % (ch, i, n, fins))
    if len(decoupages) != 1:
        return refus + ["%d découpages différents : %s" % (len(decoupages), sorted(decoupages))]
    n = int(next(iter(decoupages))[1])
    manquent, doubles = [i for i in range(n) if i not in vues], sorted({i for i in vues if vues.count(i) > 1})
    return refus + (["tranche(s) absente(s) sur %d : %s" % (n, ", ".join(map(str, manquent)))] if manquent else []) + (
        ["tranche(s) en double : %s" % ", ".join(map(str, doubles))] if doubles else [])


def assembler(idees, S=None):
    """Rend le TABLEAU DE COMPARAISON (texte) à partir des idées jouées.

    ① RÔLE — Donner à Jean-Luc, pour le rendez-vous RDV2, les taux de fausses validées et de vraies reconnues de chaque
      combinaison de choix, et le passage filtre par filtre.
    ② CONTEXTE D'APPEL — `main --assembler`, les épreuves.
    ③ ENTRÉE — `idees` : liste de rendus de `jouer_une_idee` · `S` : les seuils (pour lire les deux seuils de PBO) ;
      None → les seuils de PBO sont pris dans le champ « pbo_seuils » des idées (écrit par `main`).
    ④ CONDITIONS D'ENTRÉE — Au moins une idée.
    ⑤ SORTIE — UNE valeur : le texte du tableau.
      [rend: 1]
    ⑥ TRAITEMENT — ① par (dérive, talent) : nombre d'idées ; ② pour chaque combinaison largeur × calcul 1 × seuil de
      PBO : part des idées dont AU MOINS une version est validée (le risque qui compte : la stratégie part en direct) ;
      ③ filtre par filtre : part des versions qui passent chaque filtre de l'étape 4, puis de l'étape 5 parmi les
      envoyées ; ④ k moyen, groupes moyens, cas où V par groupes est INCONNU (moins de 2 groupes pour k ≥ 2) ;
      ⑤ concordance des contrôles 1 et 2 (combien de versions passent l'un sans l'autre).
    ⑦ UNITÉ — Pourcentages, avec l'effectif entre parenthèses et la fourchette à 95 % de Wilson.
    ⑧ POURQUOI — A-1094 ① ; A-1126 : Jean-Luc choisit au vu de ce tableau.
    ⑨ CE QUI CLOCHE — Les fourchettes sont larges avec quelques dizaines d'idées par case : elles sont AFFICHÉES.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    refus = refus_des_colonnes_absentes(idees, CALCULS_DU_CONTROLE_1 + COLONNES_DE_LA_GRILLE
                                        + COLONNES_LUES_EN_PLUS)   # R-708, A-1395
    if refus:
        return texte_du_refus_de_mesure(refus)

    def wilson(x, n, z=1.96):
        """Texte « p % (x/n) [bas ; haut] » avec la fourchette de Wilson à 95 %.
        ① —
        ② `assembler`
        ③ `x` : succès · `n` : effectif · `z` : quantile (1,96)
        ④ —
        ⑤ un texte
          [rend: 1]
        ⑥ la fourchette de `MODULE_JUGEMENT.bornes_de_wilson` (la seule, R-708, depuis le 10-12-2026), rognée à
          [0 ; 100] pour l'affichage
        ⑦ pourcents
        ⑧ fourchette honnête sur de petits effectifs
        ⑨ —
        ⑩ importe MODULE_JUGEMENT (`_modules_de_l_ecrivain_d_essai`)
        ⑪ rend.
          [sort: non]
        """
        if n == 0:
            return "—"
        bas, haut = _modules_de_l_ecrivain_d_essai()[1].bornes_de_wilson(x, n, z)
        return "%5.1f %% (%d/%d) [%.1f ; %.1f]" % (100 * (x / n), x, n, 100 * max(0, bas), 100 * min(1, haut))
    seuils_pbo = (S["pbo"] if S else idees[0]["pbo_seuils"])
    lignes = ["TABLEAU DU BANC — %d idées fictives (16 versions chacune)" % len(idees), ""]
    cases = sorted({(d["derive"], d["talent"]) for d in idees})
    lignes.append("Idées par case (dérive annuelle, talent) : " + ", ".join(
        "(%g, %g) : %d" % (a, b, sum(1 for d in idees if (d["derive"], d["talent"]) == (a, b))) for a, b in cases))
    lignes.append("Avantage moyen fabriqué (rendement à 10 séances au-dessus de la moyenne) : " + ", ".join(
        "θ=%g : %+.4f" % (t, sum(d["avantage"] for d in idees if d["talent"] == t)
                         / max(1, sum(1 for d in idees if d["talent"] == t)))
        for t in sorted({d["talent"] for d in idees})))
    lignes.append("")
    lignes.append("1. PART DES IDÉES DONT AU MOINS UNE VERSION EST VALIDÉE (θ = 0 : FAUSSES validées ; θ > 0 : VRAIES "
                  "reconnues)")
    for L in LARGEURS_DU_FILTRE_LARGE:
        for c1 in CALCULS_DU_CONTROLE_1:
            for nom_pbo, s_pbo in sorted(seuils_pbo.items()):
                l = "  largeur %-4g · contrôle 1 %-11s · PBO ≤ %-4g (%s) :" % (L, c1, s_pbo, nom_pbo)
                for a, b in cases:
                    sel = [d for d in idees if (d["derive"], d["talent"]) == (a, b)]
                    x = sum(1 for d in sel if decider(d, None, str(L), c1, s_pbo))
                    l += "\n      dérive %g, θ %g : %s" % (a, b, wilson(x, len(sel)))
                lignes.append(l)
    lignes.append("")
    lignes.append("2. FILTRE PAR FILTRE (versions ; les filtres de l'étape 5 parmi les versions ENVOYÉES)")
    for a, b in cases:
        sel = [d for d in idees if (d["derive"], d["talent"]) == (a, b)]
        vs = [v for d in sel for v in d["versions"]]
        n = len(vs)
        def part(f):
            """Part des versions qui vérifient f.
            ① —
            ② `assembler`
            ③ `f` : prédicat
            ④ —
            ⑤ texte
              [rend: 1]
            ⑥ compter
            ⑦ pourcents
            ⑧ —
            ⑨ —
            ⑩ —
            ⑪ rend.
              [sort: non]
            """
            return wilson(sum(1 for v in vs if f(v)), n)
        lignes.append("  dérive %g, θ %g — %d versions" % (a, b, n))
        lignes.append("    étape 4 gain70 > 0           : " + part(lambda v: v["e4"]["gain70"] > 0))
        lignes.append("    étape 4 p70 < 1/N            : " + part(lambda v: v["e4"]["p70"] is not None
                                                                      and v["e4"]["p70"] < 1.0 / 16))
        lignes.append("    étape 4 aucun type perdant   : " + part(lambda v: v["e4"]["types70"] == "PASSE"))
        for L in LARGEURS_DU_FILTRE_LARGE:
            lignes.append("    étape 4 hasard large %-5g    : " % L
                          + part(lambda v, L=L: v["e4"]["hasard70"][str(L)] == "PASSE"))
        lignes.append("    PBO (par idée) ≤ seuil       : " + ", ".join(
            "%g : %s" % (s, wilson(sum(1 for d in sel if d["pbo"] is not None and d["pbo"] <= s), len(sel)))
            for s in sorted(seuils_pbo.values())))
        for L in LARGEURS_DU_FILTRE_LARGE:
            js = [j for d in sel for j in d["par_largeur"][str(L)]["juge"].values()]
            ks = [d["par_largeur"][str(L)]["k"] for d in sel if d["par_largeur"][str(L)]["k"]]
            gs = [len(d["par_largeur"][str(L)]["groupes"]) for d in sel if d["par_largeur"][str(L)]["groupes"]]
            inc = sum(1 for j in js if j["dsr_groupes"] == "INCONNU")
            l = "    largeur %g : %d envoyées, k moyen %s, groupes moyens %s, V par groupes INCONNU %d" % (
                L, len(js), ("%.2f" % (sum(ks) / len(ks))) if ks else "—",
                ("%.2f" % (sum(gs) / len(gs))) if gs else "—", inc)
            for c in CALCULS_DU_CONTROLE_1 + ("hasard30", "types30", "kelly"):
                l += "\n        %-12s passe : %s" % (c, wilson(sum(1 for j in js if j.get(c) == "PASSE"), len(js)))
            seul1 = sum(1 for j in js if j["dsr_groupes"] == "PASSE" and j["hasard30"] != "PASSE")
            seul2 = sum(1 for j in js if j["dsr_groupes"] != "PASSE" and j["hasard30"] == "PASSE")
            l += "\n        concordance : DSR (groupes) sans hasard30 %d · hasard30 sans DSR %d" % (seul1, seul2)
            lignes.append(l)
    return "\n".join(lignes)


REFERENCE_DU_CALIBRAGE = "etudes/R505_V2/preuves/REFK/REFERENCES_DU_CALIBRAGE_REFK.json"   # k plein réel (lot REFK)
LARGEUR_DU_TABLEAU_B2 = "0.1"     # la largeur du filtre large du tableau B2 : celle des tableaux de B1 (sans effet mesuré)


def _wilson(x, n, z=1.96):
    """Texte « x/n (p %) [bas ; haut] » avec la fourchette de Wilson à 95 %.

    ① RÔLE — Donner la fourchette d'une proportion.
    ② CONTEXTE D'APPEL — `assembler_b2`, les épreuves.
    ③ ENTRÉE — `x` succès · `n` essais · `z` (1,96 : 95 %).
    ④ CONDITIONS D'ENTRÉE — 0 ≤ x ≤ n.
    ⑤ SORTIE — UNE valeur : un texte (« — » si n = 0).
      [rend: 1]
    ⑥ TRAITEMENT — Fourchette de Wilson (1927) par `MODULE_JUGEMENT.bornes_de_wilson`, la seule à deux bornes (R-708,
      A-1381, 10-12-2026 : la porte du premier verdict recalcule la même borne haute) ; rognée à [0 ; 100] ici, pour
      l'affichage seulement.
    ⑦ UNITÉ — Pour cent.
    ⑧ POURQUOI — Dire l'incertitude d'un petit compte (0 sur 96 ne veut pas dire 0 %). Une seule formule : la borne
      affichée par le banc est celle que la porte recalcule.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Importe MODULE_JUGEMENT (`_modules_de_l_ecrivain_d_essai`) à son premier appel.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if n == 0:
        return "—"
    bas, haut = _modules_de_l_ecrivain_d_essai()[1].bornes_de_wilson(x, n, z)
    return "%d/%d (%.0f %%) [%.1f ; %.1f]" % (x, n, 100 * (x / n), 100 * max(0, bas), 100 * min(1, haut))


def assembler_b2(idees, racine=None):
    """Rend le TABLEAU DU BANC B2 (texte) et dit si le dégonflage a AGI ; deux valeurs.

    ① RÔLE — Comparer, sur LES MÊMES idées à plusieurs groupes, le contrôle 1 par le Sharpe dégonflé EN VIGUEUR
      (« dsr_a1239 » : groupes ONC, N sur toutes les versions jouées, A-1239 ; V = 1/(T − 1) depuis A-1385 — depuis
      le 11-12-2026, A-1395 : la colonne « dsr_auteurs », lue ici avant, était une copie de « dsr_a1239 » et a été
      retirée ; le tableau le dit) et par le calcul A (« gain_zero » : gain > 0 à 0,05 ÷ k), aux deux seuils de PBO ; montrer le calibrage (groupes par idée)
      et vérifier que le dégonflage AGIT (N > 1 dans la majorité des idées où une version est jugée).
    ② CONTEXTE D'APPEL — `main` (« --assembler-b2 »), les épreuves.
    ③ ENTRÉE — `idees` : les rendus de `jouer_une_idee(..., banc="B2")` relus du JSON · `racine` : la racine où lire la
      référence du calibrage (None : la racine du dépôt de ce programme).
    ④ CONDITIONS D'ENTRÉE — Chaque idée porte « calibrage », « pbo_seuils » et, par version jugée, le N du calcul
      affiché (`N_DU_CALCUL[CALCUL_EN_VIGUEUR]`, « n_a1239 »).
    ⑤ SORTIE — DEUX valeurs : le texte ; « agit » (booléen : plus de la moitié des idées jugées ont N > 1). Une colonne
      lue absente d'une version jugée (`refus_des_colonnes_absentes`, A-1395) : le texte de refus et « agit » faux.
      [rend: 2]
    ⑥ TRAITEMENT — ① calibrage : distribution des groupes (toutes versions actives), moyennes des rapports groupes ÷
      versions et k plein ÷ versions, confrontées au rapport réel lu dans REFERENCE_DU_CALIBRAGE (k plein ÷ versions
      avec opérations) · ② N employé : pour chaque idée où au moins une version est jugée à la largeur du tableau, le
      plus grand N du calcul AFFICHÉ (`N_DU_CALCUL[CALCUL_EN_VIGUEUR]`, « n_a1239 » ; avant le 11-12-2026 :
      « n_auteurs », défaut D3) ; distribution ; part des N > 1 · ③ le tableau à deux colonnes : part des idées dont au
      moins une version est validée (`decider`), par talent (θ = 0 : FAUSSES validées ; θ > 0 : VRAIES reconnues), les
      deux marchés réunis, avec la fourchette de Wilson ; puis le même tableau par marché · ④ désaccords version par
      version entre les deux calculs.
    ⑦ UNITÉ — Comptes d'idées ; pour cent.
    ⑧ POURQUOI — Banc B2 (Jean-Luc, 02-12-2026, 15h04 : « Pour choisir entre les deux, il faut que les deux étaient
      bien testés ») : un tableau où le Sharpe dégonflé n'a jamais dégonflé (N = 1, banc B1) ne le teste pas ; le
      verdict le dit au lieu de le laisser deviner.
    ⑨ CE QUI CLOCHE — La « majorité » se compte sur les idées où au moins une version est JUGÉE : les idées sans talent
      n'envoient presque rien au juge, elles n'y pèsent donc presque pas. Le seuil « plus de la moitié » est celui de
      la consigne du lot, pas de la loi.
    ⑩ EFFET — Lit la référence du calibrage.
    ⑪ TERMINAISON — Rend la main ; lève OSError / KeyError si la référence manque.
      [sort: non]
    """
    col = CALCUL_EN_VIGUEUR            # la colonne affichée ET le calcul dont le verdict lit le N (défaut D3)
    col_n = N_DU_CALCUL[col]
    refus = refus_des_colonnes_absentes(idees, (col, "gain_zero") + COLONNES_DE_LA_GRILLE
                                        + COLONNES_LUES_EN_PLUS)   # R-708, A-1395
    if refus:
        return texte_du_refus_de_mesure(refus), False
    racine = racine or os.path.dirname(ICI)
    with open(os.path.join(racine, REFERENCE_DU_CALIBRAGE), encoding="utf-8") as f:
        ref = json.load(f)["references"]
    k_reel, v_reel = ref["k_plein"][0], ref["versions_avec_operations"]
    L = LARGEUR_DU_TABLEAU_B2
    seuils_pbo = idees[0]["pbo_seuils"]
    lignes = ["TABLEAU DU BANC B2 — %d idées fictives à plusieurs familles (simulation uniquement)" % len(idees), ""]
    cal = [d["calibrage"] for d in idees]
    dist = {}
    for c in cal:
        dist[c["groupes"]] = dist.get(c["groupes"], 0) + 1
    r_g = sum(c["groupes"] / c["actives"] for c in cal if c["actives"]) / max(1, sum(1 for c in cal if c["actives"]))
    r_k = sum(c["k_plein"] / c["actives"] for c in cal if c["actives"]) / max(1, sum(1 for c in cal if c["actives"]))
    lignes.append("1. CALIBRAGE — groupes de versions semblables sur TOUTES les versions actives de chaque idée (70 %)")
    lignes.append("   versions par idée : de %d à %d ; familles par idée : %s" % (
        min(c["versions"] for c in cal), max(c["versions"] for c in cal),
        ", ".join("%d : %d" % (f, sum(1 for c in cal if c["familles"] == f)) for f in sorted({c["familles"] for c in cal}))))
    lignes.append("   groupes par idée (nombre de groupes : nombre d'idées) : " + ", ".join(
        "%d : %d" % (g, dist[g]) for g in sorted(dist)))
    lignes.append("   groupes ÷ versions actives, moyenne : %.3f · k plein ÷ versions actives, moyenne : %.3f" % (r_g, r_k))
    lignes.append("   réalité (lot REFK, IND-001 / C5E10) : k plein %.2f ÷ %d versions avec opérations = %.3f"
                  % (k_reel, v_reel, k_reel / v_reel))
    lignes.append("")
    jugees = [d for d in idees if d["par_largeur"][L]["juge"]]
    n_emp = [max((j[col_n] or 0) for j in d["par_largeur"][L]["juge"].values()) for d in jugees]
    dn = {}
    for x in n_emp:
        dn[x] = dn.get(x, 0) + 1
    plus = sum(1 for x in n_emp if x > 1)
    agit = bool(jugees) and plus * 2 > len(jugees)
    lignes.append("2. LE DÉGONFLAGE AGIT-IL ? N employé par le Sharpe dégonflé en vigueur (A-1239, « %s » ; le plus "
                  "grand de l'idée), sur les %d idées où au moins une version est jugée (largeur %s)"
                  % (col_n, len(jugees), L))
    lignes.append("   N : nombre d'idées — " + ", ".join("%s : %d" % (n, dn[n]) for n in sorted(dn)))
    lignes.append("   N > 1 : %s" % _wilson(plus, len(jugees)))
    lignes.append("   VERDICT : " + ("LE DÉGONFLAGE AGIT (N > 1 dans la majorité des idées jugées)" if agit else
                                     "LE DÉGONFLAGE N'AGIT PAS — le banc ne prouve rien sur le Sharpe dégonflé"))
    lignes.append("")
    talents = sorted({d["talent"] for d in idees})
    def tableau(sel, titre):
        """Le tableau à deux colonnes d'un ensemble d'idées.

        ① RÔLE — Écrire le tableau Sharpe dégonflé en vigueur (A-1239) / calcul A (A-1395 : plus la copie « auteurs »).
        ② CONTEXTE D'APPEL — `assembler_b2`.
        ③ ENTRÉE — `sel` : les idées · `titre` : la ligne de titre.
        ④ CONDITIONS D'ENTRÉE — Celles de `assembler_b2`.
        ⑤ SORTIE — UNE valeur : une liste de lignes.
          [rend: 1]
        ⑥ TRAITEMENT — `decider` pour chaque calcul, chaque seuil de PBO et chaque talent.
        ⑦ UNITÉ — Comptes d'idées, pour cent.
        ⑧ POURQUOI — Une lecture simple pour Jean-Luc.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        out = [titre, "| PBO | talent | Sharpe dégonflé en vigueur (A-1239) | calcul A (gain > 0 à 0,05 ÷ k) |",
               "|---|---|---|---|"]
        for nom_pbo, s_pbo in sorted(seuils_pbo.items(), key=lambda x: -x[1]):
            for t in talents:
                st = [d for d in sel if d["talent"] == t]
                quoi = "FAUSSES validées" if t == 0 else "vraies reconnues"
                a = sum(1 for d in st if decider(d, None, L, col, s_pbo))
                b = sum(1 for d in st if decider(d, None, L, "gain_zero", s_pbo))
                out.append("| %g | θ = %g (%s) | %s | %s |" % (s_pbo, t, quoi, _wilson(a, len(st)), _wilson(b, len(st))))
        return out
    lignes += ["NOTE (A-1395, décision de Jean-Luc du 11-12-2026 à 13h00) : la colonne « Sharpe dégonflé des auteurs » "
               "est RETIRÉE — elle était une copie du calcul A-1239 ; le Sharpe dégonflé affiché est le calcul en vigueur "
               "(A-1239). La comparaison au calcul des auteurs (Bailey & López de Prado 2014) attend un seuil d'écart "
               "décidé par Jean-Luc.", ""]
    lignes += tableau(idees, "3. LE TABLEAU — part des idées dont au moins une version est validée, deux marchés réunis")
    for dr in sorted({d["derive"] for d in idees}):
        lignes.append("")
        lignes += tableau([d for d in idees if d["derive"] == dr], "   marché à dérive %g par an" % dr)
    js = [j for d in idees for j in d["par_largeur"][L]["juge"].values()]
    lignes.append("")
    lignes.append("4. VERSIONS JUGÉES : %d · Sharpe dégonflé en vigueur (A-1239) passe %s · calcul A passe %s · A sans "
                  "DSR %d · DSR sans A %d"
                  % (len(js), _wilson(sum(1 for j in js if j[col] == "PASSE"), len(js)),
                     _wilson(sum(1 for j in js if j["gain_zero"] == "PASSE"), len(js)),
                     sum(1 for j in js if j["gain_zero"] == "PASSE" and j[col] != "PASSE"),
                     sum(1 for j in js if j[col] == "PASSE" and j["gain_zero"] != "PASSE")))
    return "\n".join(lignes), agit


def cases_e4_2():
    """Rend le cycle des idées d'E4-2 : (case, talent, dérive), lu au moment de l'appel.
    ① RÔLE — Dire, en un seul endroit, quelles idées les cases d'E4-2 ajoutent
    ② `tranche_des_idees`, les épreuves
    ③ —
    ④ DERIVE_FORTE fixée (sinon ValueError : la case n'a pas de dérive)
    ⑤ une liste de six triplets
      [rend: 1]
    ⑥ forte dérive deux fois (θ = 0 seulement, superviseur §3.4 ③) ; achats groupés à θ = 0 et θ = 0,20 (un talent de
      TALENTS), dans les deux marchés de DERIVES_ANNUELLES (§3.4 ④)
    ⑦ talents et dérives en fractions
    ⑧ la forte dérive est la case que le filtre doit écarter : elle pèse double, comme θ = 0 dans TALENTS
    ⑨ CHOIX TECHNIQUE du banc (le talent 0,20 et le poids double), pas un seuil de la loi
    ⑩ —
    ⑪ rend ou lève ValueError.
      [sort: non]
    """
    if DERIVE_FORTE is None:
        raise ValueError("DERIVE_FORTE n'est pas fixée : mesurer d'abord (--mesurer-la-derive)")
    return [("forte_derive", 0.0, DERIVE_FORTE), ("forte_derive", 0.0, DERIVE_FORTE),
            ("groupes", 0.0, DERIVES_ANNUELLES[0]), ("groupes", 0.0, DERIVES_ANNUELLES[1]),
            ("groupes", 0.20, DERIVES_ANNUELLES[0]), ("groupes", 0.20, DERIVES_ANNUELLES[1])]


def tranche_des_idees(n_idees, i, n, graine0=None, n_e42=0):
    """Rend la liste (graine, talent, dérive, case) des idées de la tranche i sur n.
    ① RÔLE — Répartir les idées entre les places GitHub sans doublon
    ② `main`, les épreuves
    ③ `n_idees` : nombre d'idées de base · `i` : rang de la tranche · `n` : nombre de tranches · `graine0` : None (GRAINE, banc
      B1) ou GRAINE_B2 · `n_e42` : nombre d'idées des cases d'E4-2 en plus (B1 seulement ; 0 : comme avant)
    ④ 0 ≤ i < n
    ⑤ une liste
      [rend: 1]
    ⑥ idée m → talent TALENTS[m % len], dérive DERIVES[(m // len) % 2], graine GRAINE + 1000 m, case « base » ; la tranche
      i prend les m ≡ i (mod n) ; puis l'idée d'E4-2 q (0 ≤ q < n_e42) → `cases_e4_2()`[q % 6], graine GRAINE_E4_2 +
      1000 q, prise par la tranche (n_idees + q) mod n
    ⑦ —
    ⑧ l'union des tranches rend les mêmes idées quel que soit n (le mélange d'une tranche, lui, dépend de n) ; les idées de base sont celles d'avant le lot E4-2
    ⑨ —
    ⑩ —
    ⑪ rend ou lève ValueError.
      [sort: non]
    """
    if not 0 <= i < n:
        raise ValueError("tranche %d/%d" % (i, n))
    if n_e42 and graine0 is not None:
        raise ValueError("les cases d'E4-2 sont du banc B1")
    out = []
    for m in range(n_idees):
        if m % n == i:
            tal = TALENTS if graine0 is None else TALENTS_B2
            t = tal[m % len(tal)]
            dr = DERIVES_ANNUELLES[(m // len(TALENTS)) % len(DERIVES_ANNUELLES)]
            out.append(((GRAINE if graine0 is None else graine0) + 1000 * m, t, dr, "base"))
    if n_e42:
        cyc = cases_e4_2()
        for q in range(n_e42):
            if (n_idees + q) % n == i:
                c, t, dr = cyc[q % len(cyc)]
                out.append((GRAINE_E4_2 + 1000 * q, t, dr, c))
    return out


def p70_des_versions_sans_talent(racine, M, graine, derive):
    """Rend, pour une idée SANS talent (θ = 0) du banc B1, l'état de p70 < 1/N de chacune de ses versions.

    ① RÔLE — La mesure qui fixe DERIVE_FORTE (superviseur R-759 du 05-12-2026, §3.4 ③) : seule l'étape 4 ① ② est jouée,
      sans hasard ni 30 % (une idée entière coûte ≈ 34 s sur GitHub, B1).
    ② CONTEXTE D'APPEL — `mesurer_la_forte_derive` ; les épreuves (E8).
    ③ ENTRÉE — `racine` · `M` (modules de `_charger`) · `graine` · `derive` (fraction par an).
    ④ CONDITIONS D'ENTRÉE — Celles de `_jouer_une_idee`.
    ⑤ SORTIE — UNE valeur : la liste, par version, de (p70 ou None, état de `C2.juger_la_barre(p70, None, 1/N)`).
      [rend: 1]
    ⑥ TRAITEMENT — monde, signaux θ = 0, versions jouées par `C2.mecanique_du_tirage`, partage 70/30 confronté à la coupure,
      p70 par `J.probabilite_que_le_gain_soit_du_hasard(o70, 1/N)`.
    ⑦ UNITÉ — Probabilités.
    ⑧ POURQUOI — Les mêmes appels que `_jouer_une_idee` (R-708) ; la case « forte dérive » n'éprouve le filtre que si des
      versions sans talent passent p70 < 1/N.
    ⑨ CE QUI CLOCHE — Les gains jugés ici ne sont pas ceux de l'idée entière jouée plus tard (autre graine) : la mesure
      choisit la dérive, elle ne prédit pas le banc.
    ⑩ EFFET — Exécute le module des positions.
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    JS, J, C2, MP = M["JS"], M["J"], M["C2"], M["MP"]
    monde = fabriquer_le_monde(graine, derive)
    sig = fabriquer_les_signaux(monde, graine + 1, 0.0)
    dates, cours = monde["dates"], monde["cours"]
    rang = {d: i for i, d in enumerate(dates)}
    fr = J.frontiere_de_la_fiche({}, dates, None)
    vs = versions_de_l_idee()
    N = len(vs)
    memoire, out = {}, []
    for (var, tp, sl, h) in vs:
        e, admis = C2.mecanique_du_tirage(JS, cours, tp, sl, h, MP, None, None, None, memoire, seances=dates)
        ops = []
        for (v, j) in sig[var]:
            if admis(v, j):
                o = e(v, j)
                if o is not None:
                    ops.append(dict(o, valeur=v, date_signal=dates[j - 1]))
        o70 = partager_70_30(J, ops, dates, rang, fr, h)[0]
        try:
            p = J.probabilite_que_le_gain_soit_du_hasard(o70, 1.0 / N)
        except ValueError:
            p = None
        out.append((p, C2.juger_la_barre(p, None, 1.0 / N)[0]))
    return out


def mesurer_la_forte_derive(racine, derives=None, n_idees=4):
    """Mesure, pour chaque dérive essayée, combien d'idées sans talent ont au moins une version qui passe p70 < 1/N.

    ① RÔLE — Choisir DERIVE_FORTE par une règle fixée d'avance (superviseur §3.4 ③) : la plus petite dérive de
      DERIVES_FORTES_ESSAYEES qui fait passer p70 < 1/16 à au moins une version sans talent dans au moins une idée sur
      quatre, à graine fixe.
    ② CONTEXTE D'APPEL — `main --mesurer-la-derive <racine>` ; sa sortie est gardée (DERIVE_FORTE_MESURE).
    ③ ENTRÉE — `racine` · `derives` (None : DERIVES_FORTES_ESSAYEES) · `n_idees` (4).
    ④ CONDITIONS D'ENTRÉE — Celles de `_charger`.
    ⑤ SORTIE — DEUX valeurs : la dérive retenue (ou None si aucune ne suffit) ; les lignes de texte de la mesure.
      [rend: 2]
    ⑥ TRAITEMENT — graines GRAINE_E4_2 + 900 000 + 1000 q (q < n_idees), les mêmes pour chaque dérive ;
      `p70_des_versions_sans_talent` ; une idée compte si une de ses versions passe ; règle ci-dessus.
    ⑦ UNITÉ — Dérives en fraction par an ; comptes d'idées et de versions.
    ⑧ POURQUOI — Au banc B1, 0 % des versions sans talent passaient p70 < 1/16 (expert E4-2 §C) : sans cette case, le
      rôle propre du filtre large n'est jamais éprouvé.
    ⑨ CE QUI CLOCHE — Quatre idées : la mesure est grossière (c'est ce que demandait le superviseur).
    ⑩ EFFET — Aucun hors l'écran.
    ⑪ TERMINAISON — Bornée.
      [sort: non]
    """
    derives = DERIVES_FORTES_ESSAYEES if derives is None else derives
    M = _charger(racine)
    lignes, retenue = [], None
    for dr in sorted(derives):
        idees_ok, vers_ok, total = 0, 0, 0
        for q in range(n_idees):
            r = p70_des_versions_sans_talent(racine, M, GRAINE_E4_2 + 900000 + 1000 * q, dr)
            n = sum(1 for _, etat in r if etat == "PASSE")
            vers_ok += n
            total += len(r)
            idees_ok += 1 if n else 0
        lignes.append("dérive %g : %d idée(s) sur %d avec au moins une version sans talent qui passe p70 < 1/16 ; "
                      "%d version(s) sur %d" % (dr, idees_ok, n_idees, vers_ok, total))
        if retenue is None and idees_ok >= 1:
            retenue = dr
    lignes.append("DÉRIVE RETENUE : %s" % (retenue,))
    return retenue, lignes


def compter_par_colonne(idees, seuil_pbo, calcul_1=None):
    """Rend, pour chaque colonne du filtre large (largeurs et « aucun »), les comptes ENTIERS de la règle d'A-1301.

    ① RÔLE — V = idées AVEC talent (θ > 0) dont au moins une version est validée de bout en bout (vraies reconnues) ;
      F = idées SANS talent (θ = 0) dont au moins une version est validée (fausses validées) ; au total et par case.
    ② CONTEXTE D'APPEL — `regle_de_la_largeur`, `rapport_par_largeur`, les épreuves (E9).
    ③ ENTRÉE — `idees` : rendus relus du JSON · `seuil_pbo` : la PBO maximale EN VIGUEUR · `calcul_1` : None
      (CALCUL_EN_VIGUEUR).
    ④ CONDITIONS D'ENTRÉE — Chaque idée porte « par_largeur » à chaque colonne du filtre large, « derive » et « talent »
      (sinon KeyError). Les cases d'une version jugée sont lues par `decider` avec `.get` : une case de calcul ABSENTE
      n'y lève rien et compte « non PASSE » (superviseur R-759 du 11-12-2026) — ce comptage ne passe pas par
      `refus_des_colonnes_absentes` ; voir BACKLOG A-1395 (deux gardes à rapprocher).
    ⑤ SORTIE — UNE valeur : {colonne : {« V », « F », « par_case » : {(case, dérive, talent) : compte}}}.
      [rend: 1]
    ⑥ TRAITEMENT — `decider(idée, None, colonne, calcul_1, seuil_pbo)` non vide → l'idée compte.
    ⑦ UNITÉ — Idées.
    ⑧ POURQUOI — « bout en bout » = validées par le juge des 30 %, avec les choix EN VIGUEUR lus (superviseur §3.4 ⑥).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    c1 = CALCUL_EN_VIGUEUR if calcul_1 is None else calcul_1
    out = {}
    for col in COLONNES_DU_FILTRE_LARGE:
        V = F = 0
        par = {}
        for d in idees:
            cle = (d.get("case", "base"), d["derive"], d["talent"])
            x = 1 if decider(d, None, col, c1, seuil_pbo) else 0
            par[cle] = par.get(cle, 0) + x
            if d["talent"] > 0:
                V += x
            else:
                F += x
        out[col] = {"V": V, "F": F, "par_case": par}
    return out


def _choisir(comptes, admis):
    """Choisit la colonne admise qui reconnaît le plus de vraies stratégies ; à égalité exacte, la plus large.

    ① RÔLE — Le choix final de la règle de la largeur (A-1301).
    ② CONTEXTE D'APPEL — `regle_de_la_largeur`.
    ③ ENTRÉE — `comptes` : {colonne : {« V » : vraies reconnues, « F » : fausses validées, …}} · `admis` : les
      colonnes admises, des textes qui se lisent en nombre.
    ④ CONDITIONS D'ENTRÉE — Chaque colonne de `admis` est une clé de `comptes`.
    ⑤ SORTIE — UNE valeur : la colonne choisie, ou None si `admis` est vide.
      [rend: 1]
    ⑥ TRAITEMENT — Rendre None si `admis` est vide ; sinon le maximum selon (V, largeur lue en nombre).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La règle d'A-1301 : « garder celle qui fait reconnaître le plus de vraies stratégies … ; à égalité,
      la plus large ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not admis:
        return None
    return max(admis, key=lambda L: (comptes[L]["V"], float(L)))


def regle_de_la_largeur(idees, seuil_pbo, echecs=0):
    """Applique la règle d'A-1301 (lecture d'A-1305) aux idées du banc ; rend la largeur à écrire, ou les refus.

    ① RÔLE — Le programme de la règle (A-1301, décision de Jean-Luc du 05-12-2026 vers 01h05 : « parmi les largeurs
      comparées au banc (dont « pas de filtre »), garder celle qui fait reconnaître le plus de vraies stratégies de bout
      en bout, sans plus de fausses validées que sans filtre ; à égalité, la plus large »). LECTURE RETENUE (A-1305,
      délégué, à revoir par Jean-Luc) : « aucun » est la RÉFÉRENCE, les candidates sont LARGEURS_DU_FILTRE_LARGE.
    ② CONTEXTE D'APPEL — `appliquer_la_regle_de_la_largeur` ; les épreuves (E9).
    ③ ENTRÉE — `idees` : rendus relus · `seuil_pbo` : PBO maximale en vigueur · `echecs` : lignes « ÉCHEC » lues.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {« largeur » : texte de la colonne retenue ou None, « refus » : liste de raisons (vide si une
      largeur est rendue), « comptes », « choix_total », « choix_par_case »}.
      [rend: 1]
    ⑥ TRAITEMENT — ① refus si : un échec ; aucune idée ; une idée sans la marque A-1239 ou sans la colonne « aucun » ;
      aucune idée de la case « forte_derive » ou « groupes » · ② comptes ENTIERS par colonne · ③ admises au total :
      F(L) ≤ F(aucun) ; admises case par case : F_c(L) ≤ F_c(aucun) dans CHAQUE case sans talent · ④ choix = le plus de
      V parmi les admises, égalité EXACTE → la plus large (aucune marge) · ⑤ refus si : aucune admise ; les deux
      lectures de « sans plus de fausses » choisissent autrement ; V(aucun) > V(choix) (question à Jean-Luc : rouvrir
      A-1081 ?) ; aucune version sans talent de la case « forte_derive » n'a passé p70 < 1/N (rôle du filtre non éprouvé).
    ⑦ UNITÉ — Comptes d'idées.
    ⑧ POURQUOI — Superviseur R-759 du 05-12-2026, §3.5 : le programme NE DEVINE PAS ; tout désaccord remonte à Jean-Luc.
    ⑨ CE QUI CLOCHE — « Case par case » ne porte que sur la contrainte des fausses (les deux lectures que nomme le
      superviseur) ; le maximum de V se lit au total.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    refus = []
    if echecs:
        refus.append("%d idée(s) en échec dans les sorties" % echecs)
    if not idees:
        refus.append("aucune idée lue")
        return {"largeur": None, "refus": refus}
    vieilles = sum(1 for d in idees if d.get("controle_1") != MARQUE_A1239 or SANS_FILTRE not in d.get("par_largeur", {}))
    if vieilles:
        refus.append("%d idée(s) jouée(s) avant A-1239 ou sans la colonne « aucun » : banc à rejouer" % vieilles)
    for c in ("forte_derive", "groupes"):
        if not any(d.get("case") == c for d in idees):
            refus.append("aucune idée de la case « %s » : le banc n'est pas complet (A-1301)" % c)
    if refus:
        return {"largeur": None, "refus": refus}
    comptes = compter_par_colonne(idees, seuil_pbo)
    candidats = [str(L) for L in LARGEURS_DU_FILTRE_LARGE]
    ref = comptes[SANS_FILTRE]
    admis_total = [L for L in candidats if comptes[L]["F"] <= ref["F"]]
    cases0 = [c for c in ref["par_case"] if c[2] == 0]
    admis_case = [L for L in candidats if all(comptes[L]["par_case"][c] <= ref["par_case"][c] for c in cases0)]
    choix, choix_c = _choisir(comptes, admis_total), _choisir(comptes, admis_case)
    if choix is None:
        refus.append("aucune largeur n'a au plus autant de fausses validées que « aucun » (%d)" % ref["F"])
    elif choix != choix_c:
        refus.append("les deux lectures de « sans plus de fausses » divergent : au total %s, case par case %s — question "
                     "à Jean-Luc" % (choix, choix_c))
    elif ref["V"] > comptes[choix]["V"]:
        refus.append("« aucun » reconnaît STRICTEMENT plus de vraies (%d) que la largeur choisie %s (%d) : question à "
                     "Jean-Luc — rouvrir A-1081 ou non (A-1305)" % (ref["V"], choix, comptes[choix]["V"]))
    fortes = [v for d in idees if d.get("case") == "forte_derive" and d["talent"] == 0 for v in d["versions"]]
    if not any(v["e4"].get("p70_etat") == "PASSE" for v in fortes):
        refus.append("aucune version sans talent de la case « forte dérive » n'a passé p70 < 1/N : le rôle propre du "
                     "filtre n'est pas éprouvé")
    return {"largeur": None if refus else choix, "refus": refus, "comptes": comptes, "choix_total": choix,
            "choix_par_case": choix_c}


def rapport_par_largeur(idees, seuil_pbo):
    """Rend le tableau par colonne du filtre large : vraies, fausses, envoyées, k, passage du filtre seul à θ = 0.

    ① RÔLE — Le rapport demandé par le superviseur (§3.4 ⑤), affiché avec la règle.
    ② CONTEXTE D'APPEL — `appliquer_la_regle_de_la_largeur`.
    ③ ENTRÉE — `idees` · `seuil_pbo`.
    ④ CONDITIONS D'ENTRÉE — Celles de `compter_par_colonne`.
    ⑤ SORTIE — UNE valeur : une liste de lignes.
      [rend: 1]
    ⑥ TRAITEMENT — par colonne : V et F avec Wilson ; envoyées et k moyens par idée ; part des versions sans talent dont
      le filtre seul passe (à comparer à L).
    ⑦ UNITÉ — Comptes, pour cent.
    ⑧ POURQUOI — Montrer l'incertitude (Wilson) et la case « achats groupés » à côté de L.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    comptes = compter_par_colonne(idees, seuil_pbo)
    nv = sum(1 for d in idees if d["talent"] > 0)
    nf = len(idees) - nv
    out = ["colonne | vraies reconnues | fausses validées | envoyées moy. | k moy. | filtre seul θ=0 (base / groupes)"]
    for col in COLONNES_DU_FILTRE_LARGE:
        env = [len(d["par_largeur"][col]["envoyees"]) for d in idees]
        ks = [d["par_largeur"][col]["k"] for d in idees if d["par_largeur"][col]["k"]]
        txt = []
        for c in ("base", "groupes", "forte_derive"):
            vs = [v for d in idees if d["talent"] == 0 and d.get("case", "base") == c for v in d["versions"]]
            x = sum(1 for v in vs if col == SANS_FILTRE or v["e4"]["hasard70"][col] == "PASSE")
            txt.append("%s %s" % (c, _wilson(x, len(vs))))
        out.append("%s | %s | %s | %.2f | %s | %s" % (col, _wilson(comptes[col]["V"], nv), _wilson(comptes[col]["F"], nf),
                                                     sum(env) / max(1, len(env)),
                                                     ("%.2f" % (sum(ks) / len(ks))) if ks else "—", " · ".join(txt)))
    return out


LIGNE_DE_LA_LARGEUR = "hasard_filtre_large_70"
VALEUR_EN_ATTENTE = "EN ATTENTE"

# LA LARGEUR D'ESSAI DES ÉPREUVES (superviseur R-759 du 05-12-2026 à 03h58, SUPERVISEUR_LARGEUR_ESSAI.md, verdict DE FOND
# sous huit conditions ; diagnostic ROUGES_REU9B.md, cause C1). Les épreuves de la chaîne (RG, E1, Enchainer, Tri) doivent
# jouer TRIER dans l'état FUTUR où la largeur est un nombre, sans que la vraie ligne quitte « EN ATTENTE » (A-1301 :
# « avant toute application à IND-001 »). Elles posent donc une largeur d'ESSAI dans leur copie JETABLE, par UN seul
# écrivain, ici, à côté du seul écrivain réel (`appliquer_la_regle_de_la_largeur`) — R-708 : deux écritures d'une même
# ligne divergent toujours.
# La MARQUE commence la source écrite : une largeur d'essai se reconnaît à sa source (`largeur_d_essai_presente`).
MARQUE_DE_LA_LARGEUR_D_ESSAI = "LARGEUR D'ESSAI FABRIQUÉE PAR UNE ÉPREUVE — PAS LA VRAIE (A-1301)"
# 0,45 et non 0,50 (condition ② du superviseur, mandat inversé) : 0,50 est la candidate la plus large, celle qu'A-1301
# choisit « si le banc ne sépare aucune largeur » ; une largeur d'essai à 0,50 qui fuirait serait INDISCERNABLE par sa
# valeur d'une vraie. À 0,45, une fuite se voit deux fois : par la marque, et par une valeur que `--fixer-la-largeur`
# ne peut pas écrire (il n'écrit qu'une candidate). Les épreuves LISENT cette constante, jamais « 0,45 » en clair.
LARGEUR_D_ESSAI = 0.45
if any(abs(LARGEUR_D_ESSAI - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE) or not 0.0 < LARGEUR_D_ESSAI < 1.0:
    # garde-fou au chargement : la liste des candidates est LUE (LARGEURS_DU_FILTRE_LARGE), jamais recopiée
    raise RuntimeError("LARGEUR_D_ESSAI %r est une candidate du banc %r, ou hors de ]0, 1[ : une fuite serait "
                       "indiscernable d'une vraie largeur (superviseur R-759 du 05-12-2026, condition ②)"
                       % (LARGEUR_D_ESSAI, LARGEURS_DU_FILTRE_LARGE))


class LargeurDEssaiRefusee(RuntimeError):
    """Le refus de `poser_une_largeur_d_essai` : rien n'a été écrit (ou l'ancien octet a été remis).

    ① RÔLE — Distinguer un refus voulu de l'écrivain d'essai d'une autre erreur. ② CONTEXTE D'APPEL — Levée par
    `poser_une_largeur_d_essai` ; rattrapée par les épreuves (P2 à P4 de tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py).
    ③ ENTRÉE — Le texte du refus. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui attend un refus doit le reconnaître à son type, pas à un mot du message.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — —
    """


def _modules_de_l_ecrivain_d_essai():
    """Importe, depuis le dossier de CE programme, les deux modules dont l'écrivain d'essai a besoin.

    ① RÔLE — Donner à `poser_une_largeur_d_essai` et `largeur_d_essai_presente` le seul lecteur de la largeur
      (`MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large`), la seule lecture de la table des seuils
      (`MODULE_JUGEMENT.table_des_seuils_en_attente`), la seule comparaison d'adresse au dépôt commun
      (`TENIR_LE_REGISTRE_DES_ESSAIS._depot_commun`) et le seul lanceur git (`TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`).
    ② CONTEXTE D'APPEL — `poser_une_largeur_d_essai`, `largeur_d_essai_presente`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — Les modules vivent à côté de ce fichier (programmes/).
    ⑤ SORTIE — TROIS valeurs : MODULE_CONTROLE_2_DU_HASARD, MODULE_JUGEMENT, TENIR_LE_REGISTRE_DES_ESSAIS.
      [rend: 3]
    ⑥ TRAITEMENT — mettre le dossier de ce programme en tête du chemin d'import s'il n'y est pas ; importer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : on importe, on ne recopie pas. Le dossier de CE programme et non une racine passée : l'audit
      du soir charge le banc de la racine auditée (`importlib`), les épreuves celui de leur racine.
    ⑨ CE QUI CLOCHE — Un module déjà importé sous le même nom depuis une autre racine est réutilisé (comme `_charger`,
      ⑨) : même code tant que les deux racines portent le même commit.
    ⑩ EFFET — Modifie sys.path ; exécute le haut des modules à leur premier import.
    ⑪ TERMINAISON — Rend la main ou lève ImportError.
      [sort: non]
    """
    if ICI not in sys.path:
        sys.path.insert(0, ICI)
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import MODULE_JUGEMENT as J
    import TENIR_LE_REGISTRE_DES_ESSAIS as TR
    return C2, J, TR


def largeur_d_essai_presente(racine):
    """Dit si la ligne de la largeur, sous cette racine, est une largeur d'ESSAI (fabriquée par une épreuve).

    ① RÔLE — Le contrôle « jamais une largeur d'essai au vrai dépôt » (superviseur R-759 du 05-12-2026, condition ④),
      écrit ICI, à côté de la marque (R-708).
    ② CONTEXTE D'APPEL — `programmes/audit_ecosysteme.py` chaque soir sur le vrai dépôt ($GITHUB_WORKSPACE) ;
      `appliquer_la_regle_de_la_largeur` avant son refus « n'est pas EN ATTENTE » ; `largeur_pour_une_epreuve` et
      TRIER_LES_VARIANTES (lot C9a) ; les épreuves P1, P6, P8 et P9.
    ③ ENTRÉE — `racine` : la racine d'un dépôt ou d'une copie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai (largeur d'essai), faux (pas une largeur d'essai) ou None (la table est illisible :
      on ne sait pas) ; et le texte qui le dit (valeur, 80 premiers caractères de la source, ou la raison).
      [rend: 2]
    ⑥ TRAITEMENT — ① `MODULE_JUGEMENT.table_des_seuils_en_attente(racine)` · ② la clé illisible ou absente → None ·
      ③ vrai si la SOURCE COMMENCE par `MARQUE_DE_LA_LARGEUR_D_ESSAI` · ④ vrai aussi si la VALEUR est un nombre
      (`MODULE_JUGEMENT.seuil_de_la_loi`) qui n'est aucune des candidates `LARGEURS_DU_FILTRE_LARGE` (le seul écrivain
      réel n'écrit qu'une candidate) · ⑤ faux sinon (« EN ATTENTE… », ou une candidate sans marque).
    ⑦ UNITÉ — Une probabilité pour la valeur.
    ⑧ POURQUOI — Condition ④ du superviseur : une largeur d'essai qui fuit au vrai dépôt (poussée par erreur) doit se
      voir le soir même. C'est une PROPRIÉTÉ de la ligne (sa source, sa valeur), pas un compte : renommer un fichier ne
      change pas son avis. Il ne vit dans aucun des 39 fichiers du juge (l'empreinte eed6b2a48f7be068 bougerait).
      Depuis le lot C9a (05-12-2026), TRIER l'appelle AUSSI : une largeur d'essai hors d'une racine déclarée jetable
      (`racine_jetable`) l'arrête — la marque lui dit s'il tourne dans une copie, ce qu'il ne savait pas avant (A-861).
    ⑨ CE QUI CLOCHE — ① Le résiduel « une fuite poussée, puis un tri le même jour, avant l'audit de 22h » (déclaré par
      le superviseur du 05-12-2026 à 03h58) est fermé par la garde de TRIER (lot C9a) ; l'audit reste le filet du soir.
      ② Une largeur d'essai qu'on aurait écrite à la main SANS marque et à
      une valeur candidate n'est pas reconnue (geste délibéré, hors des épreuves ; le contrôle AST P5 garde l'écrivain).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; aucun appel qui puisse ne pas revenir.
      [sort: non]
    """
    _C2, J, _TR = _modules_de_l_ecrivain_d_essai()
    try:
        table = J.table_des_seuils_en_attente(racine)
    except (OSError, ValueError) as ex:
        return None, "seuils en attente illisibles : %s: %s" % (type(ex).__name__, ex)
    ligne = table.get(LIGNE_DE_LA_LARGEUR) if isinstance(table, dict) else None
    if not ligne or ligne.get("valeur") == "ILLISIBLE":
        return None, "ligne « %s » illisible ou absente : %s" % (LIGNE_DE_LA_LARGEUR,
                                                                  (ligne or {}).get("sens", "table illisible"))
    source = ligne.get("source") or ""
    texte = "valeur %r · source « %s »" % (ligne.get("valeur"), source[:80])
    if source.startswith(MARQUE_DE_LA_LARGEUR_D_ESSAI):
        return True, texte
    valeur, _r = J.seuil_de_la_loi(table, LIGNE_DE_LA_LARGEUR)
    if valeur is not None and not any(abs(valeur - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE):
        return True, texte + " (nombre hors des candidates %r)" % (LARGEURS_DU_FILTRE_LARGE,)
    return False, texte


def poser_une_largeur_d_essai(racine_de_la_copie, valeur=LARGEUR_D_ESSAI):
    """Écrit une largeur d'ESSAI à la ligne « EN ATTENTE » des seuils d'une copie JETABLE, ou refuse sans rien écrire.

    ① RÔLE — Le SEUL écrivain d'essai de `hasard_filtre_large_70` (superviseur R-759 du 05-12-2026, conditions ① et
      ②) : faire jouer aux épreuves de la chaîne un TRIER qui lit un nombre, sans que la vraie ligne quitte
      « EN ATTENTE DU BANC (A-1301) ».
    ② CONTEXTE D'APPEL — Les épreuves SEULEMENT : la répétition générale (`fabriquer`), E1 (`fabriquer_r`), les épreuves
      d'ENCHAINER (phase « avant », sur la copie), celles du tri (`fausse_racine`), et P1 à P6 de
      tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py. AUCUN programme de programmes/ ne l'appelle : P5 le
      vérifie par analyse syntaxique (condition ③).
    ③ ENTRÉE — `racine_de_la_copie` : la racine d'une COPIE (nom changé le 05-12-2026, lot C9a : « racine_jetable »
      est désormais le nom de la fonction qui le vérifie) · `valeur` : la largeur, `LARGEUR_D_ESSAI` par défaut.
    ④ CONDITIONS D'ENTRÉE — Refus (LargeurDEssaiRefusee, RIEN d'écrit) si l'une manque :
      ⓪ (lot C9a, 05-12-2026 ; défaut C9-20 du RELU de Cowork 949295b93, superviseur R-759 SUPERVISEUR_C9) la racine a
        été DÉCLARÉE JETABLE par celui qui l'a fabriquée : `racine_jetable` rend vrai (marque dans le dossier .git,
        ou fichier ignoré à la racine d'une copie sans git ; ni clonée, ni poussée, ni recopiée ailleurs) ;
      ① `valeur` est un nombre de ]0, 1[ qui n'est AUCUNE des candidates du banc (condition ②) ;
      ② le fichier des seuils n'est ni un lien symbolique, ni un lien dur (`st_nlink` > 1), et son chemin réel reste
        sous le chemin réel de la racine (condition ①-1 : écrire à travers un lien écrirait le vrai fichier) ;
      ③ `git rev-parse --show-toplevel` dans la racine : code 0 → le fichier des réglages du sommet ET celui de la
        racine du banc se lisent, et le sommet n'est PAS le dépôt commun : refus si
        `TENIR_LE_REGISTRE_DES_ESSAIS._depot_commun(sommet)` (la seule comparaison d'adresse, R-708) rend vrai ET que
        l'adresse du dépôt commun écrite au sommet est celle qu'écrit la racine du banc ; code ≠ 0 → seulement avec
        « not a git repository » (on ne sait pas → on n'écrit pas, R-734) ;
      ④ la ligne `hasard_filtre_large_70` existe EXACTEMENT une fois et sa valeur COMMENCE par « EN ATTENTE ».
    ⑤ SORTIE — UNE valeur : la largeur relue (un nombre).
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôles ④ ⓪ à ④ · ② remplacer la valeur (« 0,45 », virgule) et la source par
      `MARQUE_DE_LA_LARGEUR_D_ESSAI + " — avant : " + ancienne source` (rien ne se perd) · ③ écrire un fichier
      provisoire puis `os.replace` (casse tout lien résiduel) · ④ relire par
      `MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large` ET exiger que la source lue commence par la marque ; écart →
      remettre l'ancien octet (fichier provisoire puis `os.replace`) et lever.
    ⑦ UNITÉ — Une probabilité.
    ⑧ POURQUOI — ROUGES_REU9B (passage GitHub 47461819801) : 17 épreuves sur 21 rouges par la seule garde E4-2 de TRIER
      (largeur « EN ATTENTE » → code 1) ; la RG perdait ses 45 sabotages, E1 sa propriété BEB-PASSE. La garde doit rester
      entière au vrai dépôt (A-1301, A-1305 ⑦) : la seule voie sans toucher au code de production est d'écrire la ligne
      dans la COPIE. Refus par PROPRIÉTÉS (condition ① du superviseur) : un critère unique laisserait passer les liens
      symboliques de `fausse_racine` (Tri) et les liens durs de `fabriquer_r` (E1, programmes/).
    ⑨ CE QUI CLOCHE — ① Une racine de production SANS .git (la moulinette, A-861) n'est pas vue par ④ ③ : depuis le
      lot C9a, ④ ⓪ la refuse (aucune marque), et le contrôle P5 (aucun appel dans programmes/) la garde aussi. La garde
      par adresse (④ ③) reste en SECOND FILET : une racine déclarée qui viserait le dépôt commun est encore refusée. ② Un dépôt dont le fichier des réglages nomme un AUTRE
      dépôt commun que la racine du banc est accepté quelle que soit son origine : c'est le geste des dépôts fabriqués
      (épreuve J, RG) ; dans un vrai clone il faudrait réécrire un fichier versionné (geste délibéré, vu par l'audit
      du soir s'il fuit). ÉCART au superviseur R-759 du 05-12-2026 (condition ①-2 : « `_depot_commun` rend vrai →
      refus ») : mesuré à l'écriture, `_depot_commun` rend VRAI dans le dépôt D de la RG (ses réglages nomment son nu
      local), que le superviseur voulait accepté. ③ `lancer_git` n'a pas de délai.
    ⑩ EFFET — Réécrit UNE ligne de donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv sous la racine jetable ; lance
      git en lecture (`rev-parse`, `config --get`).
    ⑪ TERMINAISON — Rend la main ou lève LargeurDEssaiRefusee. Un de mes appels peut-il ne pas revenir ? git (sans
      délai), en principe instantané en lecture locale.
      [sort: non]
    """
    import csv
    import io
    C2, _J, TR = _modules_de_l_ecrivain_d_essai()
    import CONTRATS_DES_FICHIERS as CT
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)) or not 0.0 < float(valeur) < 1.0 \
            or any(abs(float(valeur) - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE):
        raise LargeurDEssaiRefusee("valeur d'essai %r : un nombre de ]0, 1[ hors des candidates %r est exigé"
                                   % (valeur, LARGEURS_DU_FILTRE_LARGE))
    racine = os.path.abspath(racine_de_la_copie)
    # ⓪ LA DÉCLARATION (lot C9a, 05-12-2026 ; C9-20 du RELU de Cowork 949295b93) : une ADRESSE ne dit pas « jetable »
    # (cas A, C, D, H du RELU : clone à origine locale, distant « upstream », www.github.com, copie posée DANS un clone —
    # tous écrits avant ce lot) ; seule la déclaration de celui qui a fabriqué la racine le dit.
    jetable, texte_j = racine_jetable(racine)
    if jetable is not True:
        raise LargeurDEssaiRefusee("racine %s NON DÉCLARÉE JETABLE (%s) : seule une racine fabriquée par une épreuve et "
                                   "déclarée par `declarer_une_racine_jetable` reçoit une largeur d'essai (C9-20)"
                                   % (racine, texte_j))
    chemin = os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE)
    # ① LES LIENS (condition ①-1)
    if os.path.islink(chemin):
        raise LargeurDEssaiRefusee("%s est un LIEN SYMBOLIQUE (vers %s) : écrire à travers lui écrirait le vrai "
                                   "fichier" % (chemin, os.path.realpath(chemin)))
    if not os.path.isfile(chemin):
        raise LargeurDEssaiRefusee("%s absent" % chemin)
    if os.stat(chemin).st_nlink > 1:
        raise LargeurDEssaiRefusee("%s est un LIEN DUR (%d noms) : écrire dedans écrirait l'autre nom"
                                   % (chemin, os.stat(chemin).st_nlink))
    reel_r, reel_f = os.path.realpath(racine), os.path.realpath(chemin)
    if os.path.commonpath([reel_r, reel_f]) != reel_r:
        raise LargeurDEssaiRefusee("le chemin réel %s sort de la racine %s (un dossier lié ?)" % (reel_f, reel_r))
    # ② LE DÉPÔT (condition ①-2) : rev-parse REMONTE les dossiers — une racine sans .git posée DANS un clone est vue
    code, sortie, err = TR.lancer_git(racine, ["rev-parse", "--show-toplevel"])
    if code == 0:
        sommet = sortie.decode("utf-8", "replace").strip()
        du_sommet = TR._reglage(sommet, "depot_des_regards", TR.ADRESSE)[0]
        du_banc = TR._reglage(os.path.dirname(ICI), "depot_des_regards", TR.ADRESSE)[0]
        if du_sommet is None or du_banc is None:
            raise LargeurDEssaiRefusee("racine dans le dépôt git %s : le fichier des réglages (du dépôt %s, ou de la "
                                       "racine du banc %s) ne se lit pas : on ne sait pas si c'est le dépôt commun, on "
                                       "n'écrit pas (R-734)" % (sommet, "absent" if du_sommet is None else "lu",
                                                                os.path.dirname(ICI)))
        commun, _raison = TR._depot_commun(sommet)
        # Le dépôt commun est celui que nomme la racine du BANC (le vrai fichier des réglages, versionné). Un dépôt
        # FABRIQUÉ par l'épreuve J (donc la RG : `poser_le_depot_commun`) nomme son propre dépôt nu local comme dépôt
        # commun : `_depot_commun` y rend vrai, mais ce n'est pas LE dépôt commun → accepté (écart mesuré au
        # superviseur, qui attendait « D de la RG → accepté » de `_depot_commun` seul).
        if commun and du_sommet["valeur"] == du_banc["valeur"]:
            raise LargeurDEssaiRefusee("racine dans le dépôt git %s dont l'origine EST le dépôt commun : une largeur "
                                       "d'essai n'y entre jamais (A-1301)" % sommet)
    elif "not a git repository" not in err:
        raise LargeurDEssaiRefusee("git rev-parse rend %d (%s) : on ne sait pas si la racine est dans un dépôt, on "
                                   "n'écrit pas (R-734)" % (code, err.strip()[:200]))
    # ③ LA LIGNE (condition ①-3)
    brut = open(chemin, "rb").read()
    lignes = brut.decode("utf-8").split("\n")
    rangs = [i for i, l in enumerate(lignes) if l.startswith(LIGNE_DE_LA_LARGEUR + ",")]
    if len(rangs) != 1:
        raise LargeurDEssaiRefusee("%d ligne(s) « %s » dans %s (une exactement)" % (len(rangs), LIGNE_DE_LA_LARGEUR,
                                                                                    chemin))
    champs = next(csv.reader([lignes[rangs[0]]]))
    if len(champs) != 4 or not champs[1].strip().startswith(VALEUR_EN_ATTENTE):
        raise LargeurDEssaiRefusee("la valeur actuelle %r n'est pas « EN ATTENTE » : on ne pose pas une largeur "
                                   "d'essai par-dessus une valeur chiffrée (un double appel est une faute d'épreuve)"
                                   % (champs[1] if len(champs) > 1 else None))
    texte_v = ("%.2f" % float(valeur)).replace(".", ",")
    champs[1] = texte_v
    champs[3] = MARQUE_DE_LA_LARGEUR_D_ESSAI + " — avant : " + champs[3]
    f = io.StringIO()
    csv.writer(f, lineterminator="").writerow(champs)
    lignes[rangs[0]] = f.getvalue()

    def remplacer(octets):
        """Écrit le fichier des seuils d'un coup : provisoire, puis `os.replace`.

        ① RÔLE — L'écriture atomique du fichier des seuils.
        ② CONTEXTE D'APPEL — La fonction englobante, deux fois au plus : l'écriture de la largeur d'essai, puis, si la
          relecture ne la retrouve pas, la remise des anciens octets.
        ③ ENTRÉE — `octets` : le contenu entier à écrire. Le chemin vient de la fonction englobante.
        ④ CONDITIONS D'ENTRÉE — Le provisoire (chemin + « .essai_en_cours ») n'existe pas.
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Ouvrir le provisoire en création exclusive (« x »), écrire, puis `os.replace` vers le chemin.
        ⑦ UNITÉ — Des octets.
        ⑧ POURQUOI — `os.replace` remplace le nom : un lien résiduel est cassé, jamais suivi.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit un fichier.
        ⑪ TERMINAISON — Rend la main, ou lève OSError.
          [sort: non]
        """
        provisoire = chemin + ".essai_en_cours"
        with open(provisoire, "xb") as g:
            g.write(octets)
        os.replace(provisoire, chemin)

    remplacer("\n".join(lignes).encode("utf-8"))
    lu, raison = C2.largeur_du_filtre_large(racine)
    present, _t = largeur_d_essai_presente(racine)
    if lu is None or abs(lu - float(valeur)) > 1e-12 or present is not True:
        remplacer(brut)
        raise LargeurDEssaiRefusee("relu %r (%s), marque %s au lieu de %s : l'ancien fichier est remis"
                                   % (lu, raison, present, texte_v))
    return lu


NOM_DE_LA_MARQUE_JETABLE = "RACINE_JETABLE_D_EPREUVE"
# LA RACINE JETABLE (lot C9a, 05-12-2026 ; défaut C9-20 du RELU de Cowork, commit 949295b93 ; superviseur R-759
# SUPERVISEUR_C9.md, verdict DE FOND) : « seule une racine déclarée jetable par celui qui l'a fabriquée reçoit une largeur
# d'essai, et la déclaration ne voyage ni par clone, ni par archive, ni par poussée ». La MARQUE est un fichier :
#   · racine au sommet d'un dépôt git → `<dossier git>/RACINE_JETABLE_D_EPREUVE` (le dossier .git ne se clone, ne
#     s'archive ni ne se pousse) ;
#   · racine hors de tout dépôt git → `<racine>/RACINE_JETABLE_D_EPREUVE`, motif ajouté au .gitignore de la racine ;
# et elle porte le CHEMIN RÉEL de la racine déclarée : recopiée ailleurs (cp -r, copytree), elle ne vaut plus.
MOTIF_DE_LA_MARQUE_JETABLE = "/" + NOM_DE_LA_MARQUE_JETABLE


def _lieu_git_de_la_racine(racine):
    """Dit si une racine est dans un dépôt git, et où sont son sommet et son dossier git.

    ① RÔLE — La seule lecture du LIEU git d'une racine pour la déclaration jetable (`declarer_une_racine_jetable`,
      `racine_jetable`) : deux lectures divergeraient (R-708).
    ② CONTEXTE D'APPEL — `declarer_une_racine_jetable`, `racine_jetable`.
    ③ ENTRÉE — `racine` : un chemin absolu.
    ④ CONDITIONS D'ENTRÉE — git installé.
    ⑤ SORTIE — TROIS valeurs : l'état (« git », « hors git » ou « inconnu »), le couple (sommet réel, dossier git
      absolu) pour « git » et None sinon, le texte de l'erreur de git (vide si aucune).
      [rend: 3]
    ⑥ TRAITEMENT — `git rev-parse --show-toplevel --absolute-git-dir` par `TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`
      (environnement purgé de GIT_DIR et consorts) : code 0 → « git » ; « not a git repository » → « hors git » ;
      toute autre erreur, ou git absent → « inconnu ».
    ⑦ UNITÉ — Des chemins.
    ⑧ POURQUOI — `rev-parse` REMONTE les dossiers : une copie sans .git posée DANS un clone est vue dans le clone (cas H
      du RELU). Le dossier git d'un « worktree » est le sien (.git/worktrees/<nom>), propre à ce worktree.
    ⑨ CE QUI CLOCHE — Un dépôt refusé par git (« dubious ownership ») rend « inconnu » : refus bruyant, voulu (R-734).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? git (sans délai), en lecture locale.
      [sort: non]
    """
    _C2, _J, TR = _modules_de_l_ecrivain_d_essai()
    try:
        code, sortie, err = TR.lancer_git(racine, ["rev-parse", "--show-toplevel", "--absolute-git-dir"])
    except (OSError, RuntimeError) as ex:
        return "inconnu", None, "%s: %s" % (type(ex).__name__, ex)
    if code == 0:
        lignes = sortie.decode("utf-8", "replace").splitlines()
        if len(lignes) != 2:
            return "inconnu", None, "rev-parse rend %r" % (lignes,)
        return "git", (os.path.realpath(lignes[0]), lignes[1]), ""
    if "not a git repository" in err:
        return "hors git", None, err.strip()
    return "inconnu", None, err.strip()[:200]


def racine_jetable(racine):
    """Dit si une racine a été DÉCLARÉE jetable par celui qui l'a fabriquée, et si cette déclaration vaut ICI.

    ① RÔLE — La propriété que vérifient `poser_une_largeur_d_essai` (④ ⓪) et TRIER_LES_VARIANTES (une largeur d'ESSAI
      hors d'une racine jetable → ARRÊT) : défaut C9-20 du RELU de Cowork (949295b93), réparation du superviseur R-759
      (SUPERVISEUR_C9.md).
    ② CONTEXTE D'APPEL — `poser_une_largeur_d_essai` ; `declarer_une_racine_jetable` (déjà déclarée ?) ;
      programmes/TRIER_LES_VARIANTES.py `main` ; les épreuves P7 à P9 de tests/EPREUVES_DU_FILTRE_LARGE_E4_2.
    ③ ENTRÉE — `racine` : la racine d'un dépôt ou d'une copie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai (déclarée, et la déclaration vaut ici), faux (non), ou None (on ne sait pas : git
      a échoué) ; et le texte qui le dit.
      [rend: 2]
    ⑥ TRAITEMENT — ① `_lieu_git_de_la_racine` · ② « git » : vrai SEULEMENT si la racine EST le sommet du dépôt (chemins
      réels égaux) et si `<dossier git>/RACINE_JETABLE_D_EPREUVE` est un fichier ordinaire (pas un lien) qui porte le
      chemin réel de ce sommet ; une marque posée à la racine du dépôt (même suivie, même au bon chemin) n'est PAS lue
      · ③ « hors git » : vrai SEULEMENT si `<racine>/RACINE_JETABLE_D_EPREUVE` est un fichier ordinaire qui porte le
      chemin réel de la racine · ④ « inconnu » : None.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une ADRESSE ne dit pas « jetable » (cas A, C, D, H du RELU : origine locale, distant « upstream »,
      www.github.com, copie posée dans un clone → largeur d'essai ÉCRITE dans un vrai clone, mesuré par Cowork) ; la
      garde « fichier suivi par git » proposée par Cowork refusait aussi le dépôt D de la RG. La marque dans .git ne
      se clone ni ne se pousse ; le chemin qu'elle porte la rend fausse si on la recopie ailleurs. Propriété, pas
      énumération : renommer un fichier ne change pas l'avis de ce contrôle.
    ⑨ CE QUI CLOCHE — ① Une copie faite AU MÊME CHEMIN qu'une racine jetable effacée hériterait de sa marque si on la
      recopiait avec elle (geste délibéré). ② Un geste à la main (écrire la marque soi-même) n'est pas empêché : le
      périmètre est l'erreur d'agent, pas le faussaire (limite J1, décidée par Jean-Luc le 12-11-2026 à 08h58, A-708).
    ⑩ EFFET — Lance git en lecture ; lit un fichier.
    ⑪ TERMINAISON — Rend la main ; git sans délai (lecture locale).
      [sort: non]
    """
    racine = os.path.abspath(racine)
    etat, lieu, err = _lieu_git_de_la_racine(racine)
    if etat == "inconnu":
        return None, "git ne dit pas si %s est dans un dépôt : %s" % (racine, err)
    if etat == "git":
        sommet, dossier_git = lieu
        if os.path.realpath(racine) != sommet:
            return False, "%s est un SOUS-DOSSIER du dépôt git %s (une copie posée dans un clone n'est pas jetable)" % (
                racine, sommet)
        marque, attendu = os.path.join(dossier_git, NOM_DE_LA_MARQUE_JETABLE), sommet
    else:
        marque, attendu = os.path.join(racine, NOM_DE_LA_MARQUE_JETABLE), os.path.realpath(racine)
    if os.path.islink(marque) or not os.path.isfile(marque):
        return False, "aucune marque %s (%s)" % (marque, "lien" if os.path.islink(marque) else "absente")
    try:
        lu = open(marque, encoding="utf-8").read().strip()
    except (OSError, UnicodeDecodeError) as ex:
        return None, "marque %s illisible : %s" % (marque, ex)
    if lu != attendu:
        return False, "la marque %s nomme %r, pas %r : elle a été recopiée d'ailleurs" % (marque, lu[:120], attendu)
    return True, "déclarée jetable (%s)" % marque


def declarer_une_racine_jetable(racine):
    """Déclare JETABLE une racine que l'appelant vient de fabriquer : pose la marque qu'exige `racine_jetable`.

    ① RÔLE — Le geste du FABRICANT d'une racine d'épreuve (C9-20, superviseur R-759 SUPERVISEUR_C9.md) : seule une
      racine ainsi déclarée reçoit une largeur d'essai (`poser_une_largeur_d_essai`) et peut être triée avec elle
      (TRIER_LES_VARIANTES).
    ② CONTEXTE D'APPEL — Les fabricants des épreuves : `fabriquer` de tests/EPREUVES_J_PORTE_D_ENTREE (le dépôt D, aussi
      celui de la RG), `fausse_racine` du Tri, la RG, la phase « avant » d'Enchainer, `fabriquer_r` des épreuves par
      propriétés, `_copie_jetable` de tests/EPREUVES_DU_FILTRE_LARGE_E4_2. AUCUN programme de programmes/ (P5bis).
    ③ ENTRÉE — `racine` : la racine fabriquée.
    ④ CONDITIONS D'ENTRÉE — Refus (LargeurDEssaiRefusee, rien d'écrit) si : ① git ne dit pas où est la racine
      (« inconnu », R-734) · ② la racine est dans un dépôt git sans en être le sommet (déclarer marquerait le dépôt
      entier) · ③ la racine est le sommet d'un dépôt git qui porte DÉJÀ un commit (`rev-parse --verify HEAD` code 0) —
      un vrai clone en porte toujours : on ne déclare jetable qu'un dépôt qu'on vient de créer · ④ un nom de la marque
      existe déjà comme lien. Une racine DÉJÀ jetable (`racine_jetable` vrai) est acceptée telle quelle, rien n'est
      réécrit (deux fabricants successifs, comme J puis la RG).
    ⑤ SORTIE — UNE valeur : le chemin de la marque.
      [rend: 1]
    ⑥ TRAITEMENT — ① déjà jetable → rendre la marque · ② « git » : écrire le chemin réel du sommet dans
      `<dossier git>/RACINE_JETABLE_D_EPREUVE` · ③ « hors git » : écrire le chemin réel de la racine dans
      `<racine>/RACINE_JETABLE_D_EPREUVE`, et ajouter `MOTIF_DE_LA_MARQUE_JETABLE` au .gitignore de la racine s'il n'y
      est pas (fichier provisoire puis `os.replace` : un .gitignore qui serait un LIEN vers le vrai dépôt, comme dans
      la fausse racine du Tri, est remplacé, jamais écrit à travers) · ④ relire par `racine_jetable` : faux → lever.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir `racine_jetable` ⑧. Le .gitignore : une copie sans git qui deviendrait un dépôt (`git add -A` des
      épreuves par propriétés, `enregistrer_r`) n'engage pas la marque.
    ⑨ CE QUI CLOCHE — ① Une copie sans git fabriquée par l'appelant et dont le .gitignore change d'octets : un contrôle
      qui comparerait la copie au dépôt fichier par fichier le verrait (aucun relevé à ce jour). ② Une racine sans
      git qui devient un dépôt PERD sa déclaration (la marque de la racine n'est plus lue) : redéclarer après `git init`.
    ⑩ EFFET — Écrit UN fichier (la marque) et, hors git, réécrit le .gitignore de la racine ; lance git en lecture.
    ⑪ TERMINAISON — Rend la main ou lève LargeurDEssaiRefusee ; git sans délai (lecture locale).
      [sort: non]
    """
    racine = os.path.abspath(racine)
    etat, lieu, err = _lieu_git_de_la_racine(racine)
    if racine_jetable(racine)[0] is True:
        return os.path.join(lieu[1] if etat == "git" else racine, NOM_DE_LA_MARQUE_JETABLE)
    if etat == "inconnu":
        raise LargeurDEssaiRefusee("git ne dit pas si %s est dans un dépôt (%s) : on ne déclare rien (R-734)"
                                   % (racine, err))

    def ecrire(chemin, texte):
        """Écrit un fichier d'un coup : provisoire, puis `os.replace`.

        ① RÔLE — L'écriture de la marque et du .gitignore.
        ② CONTEXTE D'APPEL — `declarer_une_racine_jetable`, la fonction englobante.
        ③ ENTRÉE — `chemin` : le fichier à écrire · `texte` : son contenu entier.
        ④ CONDITIONS D'ENTRÉE — Le provisoire (chemin + « .declaration_en_cours ») n'existe pas.
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Ouvrir le provisoire en création exclusive (« x »), écrire en utf-8, puis `os.replace` vers
          `chemin`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — `os.replace` remplace le NOM : un lien est remplacé, jamais suivi.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit un fichier.
        ⑪ TERMINAISON — Rend la main, ou lève OSError.
          [sort: non]
        """
        provisoire = chemin + ".declaration_en_cours"
        with open(provisoire, "x", encoding="utf-8") as g:
            g.write(texte)
        os.replace(provisoire, chemin)

    if etat == "git":
        sommet, dossier_git = lieu
        if os.path.realpath(racine) != sommet:
            raise LargeurDEssaiRefusee("%s est un SOUS-DOSSIER du dépôt git %s : le déclarer jetable marquerait le "
                                       "dépôt entier (cas H du RELU)" % (racine, sommet))
        _C2, _J, TR = _modules_de_l_ecrivain_d_essai()
        code_h, _s, _e = TR.lancer_git(racine, ["rev-parse", "--verify", "-q", "HEAD"])
        if code_h == 0:
            raise LargeurDEssaiRefusee("le dépôt git %s porte déjà un commit : on ne déclare jetable qu'un dépôt qu'on "
                                       "vient de créer (un vrai clone en porte toujours, cas A, C, D du RELU)" % sommet)
        marque = os.path.join(dossier_git, NOM_DE_LA_MARQUE_JETABLE)
        if os.path.islink(marque):
            raise LargeurDEssaiRefusee("la marque %s est un LIEN" % marque)
        ecrire(marque, sommet + "\n")
    else:
        marque = os.path.join(racine, NOM_DE_LA_MARQUE_JETABLE)
        if os.path.islink(marque):
            raise LargeurDEssaiRefusee("la marque %s est un LIEN" % marque)
        ecrire(marque, os.path.realpath(racine) + "\n")
        ignore = os.path.join(racine, ".gitignore")
        avant = open(ignore, encoding="utf-8").read() if os.path.isfile(ignore) else ""
        if MOTIF_DE_LA_MARQUE_JETABLE not in avant.splitlines():
            ecrire(ignore, avant + ("" if not avant or avant.endswith("\n") else "\n") + MOTIF_DE_LA_MARQUE_JETABLE + "\n")
    vu, texte = racine_jetable(racine)
    if vu is not True:
        raise LargeurDEssaiRefusee("déclaration posée (%s) mais relue %s : %s" % (marque, vu, texte))
    return marque


def largeur_pour_une_epreuve(racine_de_la_copie):
    """Rend la largeur du filtre large qu'une épreuve doit employer dans sa copie : la VRAIE si elle est chiffrée, sinon
    la largeur d'ESSAI, posée par le seul écrivain d'essai.

    ① RÔLE — Réparation de SC-1 (superviseur R-759 du 05-12-2026, SUPERVISEUR_C9.md, mesuré) : une fois la vraie ligne
      chiffrée par `--fixer-la-largeur`, `poser_une_largeur_d_essai` refuse (« la valeur actuelle '0,50' n'est pas
      « EN ATTENTE » ») et les cinq appelants (Tri, RG, Enchainer, ProprietesChaine, E4-2) tombaient rouges. Ils passent
      tous par cette fonction, écrite à côté de l'écrivain (R-708).
    ② CONTEXTE D'APPEL — `fausse_racine` du Tri, `fabriquer` de la RG, la phase « avant » d'Enchainer,
      `poser_la_largeur_d_essai_dans` des épreuves par propriétés, P9 de tests/EPREUVES_DU_FILTRE_LARGE_E4_2.
    ③ ENTRÉE — `racine_de_la_copie` : la racine d'une copie, DÉCLARÉE jetable si une largeur d'essai doit y être posée.
    ④ CONDITIONS D'ENTRÉE — Lève LargeurDEssaiRefusee si : la ligne ne se lit pas (`largeur_d_essai_presente` None) ;
      la ligne porte DÉJÀ une largeur d'essai (double pose : faute d'épreuve) ; la ligne n'est ni un nombre ni
      « EN ATTENTE… » ; ou l'écrivain refuse (racine non déclarée, liens, dépôt commun…).
    ⑤ SORTIE — UNE valeur : la largeur que TRIER lira dans cette copie (un nombre).
      [rend: 1]
    ⑥ TRAITEMENT — ① `MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large` et `largeur_d_essai_presente` · ② un nombre
      qui n'est PAS une largeur d'essai → le rendre, rien n'est posé · ③ une largeur d'essai déjà là → lever · ④ sinon
      (la ligne n'est pas un nombre) → `poser_une_largeur_d_essai`, qui exige « EN ATTENTE » et la déclaration.
    ⑦ UNITÉ — Une probabilité.
    ⑧ POURQUOI — Les épreuves doivent jouer TRIER sur la largeur que la production lira : la vraie dès qu'elle existe,
      une largeur d'essai marquée tant qu'elle attend (A-1301). Les attendus se calculent sur la largeur LUE, jamais
      sur 0,45 en clair.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Peut réécrire UNE ligne du fichier des seuils de la copie (par l'écrivain d'essai) ; lance git en lecture.
    ⑪ TERMINAISON — Rend la main ou lève LargeurDEssaiRefusee.
      [sort: non]
    """
    C2, _J, _TR = _modules_de_l_ecrivain_d_essai()
    racine = os.path.abspath(racine_de_la_copie)
    lu, raison = C2.largeur_du_filtre_large(racine)
    present, texte = largeur_d_essai_presente(racine)
    if present is None:
        raise LargeurDEssaiRefusee("la ligne de la largeur ne se lit pas dans %s : %s" % (racine, texte))
    if present is True:
        raise LargeurDEssaiRefusee("%s porte DÉJÀ une largeur d'essai (%s) : une seconde pose est une faute d'épreuve"
                                   % (racine, texte))
    if lu is not None:
        return lu
    return poser_une_largeur_d_essai(racine)


def appliquer_la_regle_de_la_largeur(racine, chemins, passage):
    """Lit les sorties du banc, applique la règle d'A-1301 et écrit la largeur à la ligne « EN ATTENTE » des seuils.

    ① RÔLE — Le mode `--fixer-la-largeur` : le SEUL écrivain de `hasard_filtre_large_70` (R-728 : ce qui se calcule ne
      s'écrit pas à la main).
    ② CONTEXTE D'APPEL — `main --fixer-la-largeur <racine> --passage=<n°> SORTIE…` (local, < 2 min : relecture de JSON).
    ③ ENTRÉE — `racine` : le dépôt dont le fichier des seuils est réécrit · `chemins` : les sorties des tranches du banc
      complété (GitHub) · `passage` : le numéro du passage GitHub qui les a produites (texte non vide).
    ④ CONDITIONS D'ENTRÉE — La ligne existe et sa valeur COMMENCE par « EN ATTENTE » ; sinon refus (changer une largeur
      fixée appartient à Jean-Luc, et jamais après IND-001). Une largeur d'ESSAI (`largeur_d_essai_presente`) est
      refusée en nommant sa cause (« une largeur d'ESSAI a fui au vrai dépôt »), avant le refus générique.
    ⑤ SORTIE — UNE valeur : le code (0 écrit ; 1 refus, rien d'écrit).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire les idées · ② PBO maximale en vigueur lue aux seuils en attente (`surapprentissage_maximum`) ·
      ③ `rapport_par_largeur`, `regle_de_la_largeur` ; refus → afficher et rendre 1 · ④ lire le fichier, trouver
      l'unique ligne, refuser si la valeur n'est pas « EN ATTENTE… » · ⑤ écrire valeur « 0,50 » (virgule) et source
      (date de Paris, A-1301, sha256 des sorties, passage) par un fichier provisoire · ⑥ relire par
      `MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large` ; écart → remettre l'ancien fichier, rendre 1 · ⑦ afficher
      les empreintes avant/après et l'ancienne ligne (R-721 : réversible).
    ⑦ UNITÉ — Probabilité.
    ⑧ POURQUOI — A-1301 ; superviseur §3.5.
    ⑨ CE QUI CLOCHE — Le numéro de passage est déclaré par l'appelant, non vérifié contre GitHub.
    ⑩ EFFET — Réécrit donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv sous la racine (une ligne).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import csv
    import datetime
    import hashlib
    import io
    from zoneinfo import ZoneInfo
    if not str(passage or "").strip():
        print("REFUS : le numéro du passage GitHub manque (--passage=)")
        return 1
    idees, echecs = lire_les_idees(chemins)
    M = _charger(racine)
    att = M["J"].table_des_seuils_en_attente(racine)
    seuil_pbo, r = M["J"].seuil_de_la_loi(att, "surapprentissage_maximum")
    if seuil_pbo is None:
        print("REFUS : PBO maximale illisible : %s" % r)
        return 1
    if idees and all(SANS_FILTRE in d.get("par_largeur", {}) for d in idees):
        for l in rapport_par_largeur(idees, seuil_pbo):
            print("  " + l)
    res = regle_de_la_largeur(idees, seuil_pbo, echecs)
    print("RÈGLE D'A-1301 : choix au total %s · case par case %s" % (res.get("choix_total"), res.get("choix_par_case")))
    if res["refus"]:
        for x in res["refus"]:
            print("REFUS : %s" % x)
        print("RIEN N'EST ÉCRIT")
        return 1
    chemin = os.path.join(racine, M["CT"].SEUILS_EN_ATTENTE_DU_REGISTRE)
    brut = open(chemin, "rb").read()
    texte = brut.decode("utf-8")
    lignes = texte.split("\n")
    rangs = [i for i, l in enumerate(lignes) if l.startswith(LIGNE_DE_LA_LARGEUR + ",")]
    if len(rangs) != 1:
        print("REFUS : %d ligne(s) « %s » dans %s" % (len(rangs), LIGNE_DE_LA_LARGEUR, chemin))
        return 1
    ancienne = lignes[rangs[0]]
    champs = next(csv.reader([ancienne]))
    # condition ④ du superviseur R-759 du 05-12-2026 : nommer la cause AVANT le refus générique
    essai, texte_e = largeur_d_essai_presente(racine)
    if essai is not False:
        print("REFUS : %s (%s) — rien n'est écrit"
              % ("une largeur d'ESSAI a fui au vrai dépôt : la ligne doit revenir à « EN ATTENTE » (git) avant tout "
                 "calcul" if essai else "la ligne de la largeur ne se lit pas", texte_e))
        return 1
    if len(champs) != 4 or not champs[1].strip().startswith(VALEUR_EN_ATTENTE):
        print("REFUS : la valeur actuelle %r n'est pas « EN ATTENTE » : une largeur fixée ne se réécrit pas ici "
              "(Jean-Luc décide, jamais après IND-001)" % (champs[1] if len(champs) > 1 else None))
        return 1
    valeur = ("%.2f" % float(res["largeur"])).replace(".", ",")
    quand = datetime.datetime.now(ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y à %Hh%M")
    emp_s = ", ".join("%s %s" % (os.path.basename(c), hashlib.sha256(open(c, "rb").read()).hexdigest()[:16])
                      for c in chemins)
    champs[1] = valeur
    champs[3] = ("calculé par BANC_DES_STRATEGIES_SIMULEES --fixer-la-largeur le %s (Paris) selon A-1301 (lecture "
                 "A-1305) ; sorties %s ; passage GitHub %s ; avant : %s" % (quand, emp_s, passage, champs[3]))
    f = io.StringIO()
    csv.writer(f, lineterminator="").writerow(champs)
    lignes[rangs[0]] = f.getvalue()
    provisoire = chemin + ".en_cours"
    with open(provisoire, "x", encoding="utf-8", newline="") as g:
        g.write("\n".join(lignes))
    os.replace(provisoire, chemin)
    lu, r = M["C2"].largeur_du_filtre_large(racine)
    if lu is None or abs(lu - float(res["largeur"])) > 1e-12:
        with open(chemin, "wb") as g:
            g.write(brut)
        print("REFUS : relu %r (%s) au lieu de %s : l'ancien fichier est remis" % (lu, r, valeur))
        return 1
    print("ANCIENNE LIGNE : %s" % ancienne)
    print("EMPREINTE AVANT %s · APRÈS %s" % (hashlib.sha256(brut).hexdigest(),
                                            hashlib.sha256(open(chemin, "rb").read()).hexdigest()))
    print("ÉCRIT : %s = %s dans %s" % (LIGNE_DE_LA_LARGEUR, valeur, chemin))
    return 0


def main(argv):
    """Joue une tranche d'idées, ou assemble des sorties.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D'APPEL — Voir ② de l'en-tête.
    ③ ENTRÉE — `argv` : « <racine> --tranche=i/n [--idees=m] [--banc=B1|B2] », ou « <racine> --tranche i n
      [--idees=m] [--banc=B1|B2] » (mots séparés : la forme qu'impose une famille de tranches de la table des épreuves
      longues, dont les arguments « {k} » et « {n} » sont des mots entiers), ou « --assembler f1 f2 … » (banc B1), ou
      « --assembler-b2 f1 f2 … » (banc B2 : code 1 aussi si le dégonflage n'a PAS agi) ; pour les deux, code 1 si une colonne lue manque à une
      version jugée (`refus_des_colonnes_absentes`, A-1395).
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — UNE valeur : le code de sortie (0, 1 ou 2, voir ⑤ de l'en-tête).
      [rend: 1]
    ⑥ TRAITEMENT — lire les arguments ; en mode jeu : charger, lire les seuils, jouer chaque idée de la tranche,
      écrire « IDEE {json} » ou « ÉCHEC … » ; résumé ; en mode assemblage : lire, assembler, écrire.
    ⑦ UNITÉ — Secondes pour les durées.
    ⑧ POURQUOI — Une idée qui tombe ne cache pas les autres, mais rend le code 1 (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sur la sortie standard.
    ⑪ TERMINAISON — Rend le code.
      [sort: non]
    """
    if argv[:1] == ["--fixer-la-largeur"]:
        pos = [a for a in argv[1:] if not a.startswith("--")]
        pas = [a.split("=", 1)[1] for a in argv[1:] if a.startswith("--passage=")]
        if len(pos) < 2 or len(pas) != 1 or any(a.startswith("--") and not a.startswith("--passage=") for a in argv[1:]):
            print("usage : --fixer-la-largeur <racine> --passage=<n°> SORTIE1.txt …")
            return 2
        return appliquer_la_regle_de_la_largeur(pos[0], pos[1:], pas[0])
    if argv[:1] == ["--mesurer-la-derive"]:
        if len(argv) != 2:
            print("usage : --mesurer-la-derive <racine>")
            return 2
        t0 = time.time()
        retenue, lignes = mesurer_la_forte_derive(argv[1])
        for l in lignes:
            print(l)
        print("durée %.1f s" % (time.time() - t0))
        return 0 if retenue is not None else 1
    if argv[:1] == ["--assembler-b2"]:
        if len(argv) < 2:
            print("usage : --assembler-b2 SORTIE1.txt …")
            return 2
        refus = tranches_qui_manquent(argv[1:])
        if refus:
            print("ASSEMBLAGE REFUSÉ — aucun tableau n'est rendu :\n  · " + "\n  · ".join(refus))
            return 1
        idees, echecs = lire_les_idees(argv[1:])
        if not idees or any(d.get("banc") != "B2" for d in idees):
            print("aucune idée lue, ou une idée qui n'est pas du banc B2")
            return 1
        texte, agit = assembler_b2(idees)
        print(texte)
        print("\nÉchecs relevés dans les sorties : %d" % echecs)
        return 1 if (echecs or not agit) else 0
    if argv[:1] == ["--assembler"]:
        if len(argv) < 2:
            print("usage : --assembler SORTIE1.txt …")
            return 2
        refus = tranches_qui_manquent(argv[1:])
        if refus:
            print("ASSEMBLAGE REFUSÉ — aucun tableau n'est rendu :\n  · " + "\n  · ".join(refus))
            return 1
        idees, echecs = lire_les_idees(argv[1:])
        if not idees:
            print("aucune idée lue")
            return 1
        texte = assembler(idees)
        print(texte)
        print("\nÉchecs relevés dans les sorties : %d" % echecs)
        return 1 if (echecs or texte.startswith(DEBUT_D_UN_REFUS_DE_MESURE)) else 0
    argv = list(argv)
    if "--tranche" in argv:          # forme en mots séparés, celle d'une famille de tranches : --tranche {k} {n}
        r = argv.index("--tranche")
        if len(argv) < r + 3:
            print("usage : --tranche i n")
            return 2
        argv[r:r + 3] = ["--tranche=%s/%s" % (argv[r + 1], argv[r + 2])]
    pos = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    mal = [a for a in argv if a.startswith("--") and ("=" not in a or a[2:].split("=", 1)[0] not in (
        "tranche", "idees", "banc", "idees-e42"))]
    if len(pos) != 1 or mal or "tranche" not in opts:
        print("usage : BANC_DES_STRATEGIES_SIMULEES.py <racine> --tranche=i/n (ou --tranche i n) [--idees=m]")
        return 2
    racine = pos[0]
    try:
        i, n = (int(x) for x in opts["tranche"].split("/"))
    except ValueError:
        print("tranche illisible : %r" % opts["tranche"])
        return 2
    n_idees = int(opts.get("idees", "80"))
    n_e42 = int(opts.get("idees-e42", "0"))
    banc = opts.get("banc", "B1")
    if banc not in ("B1", "B2"):
        print("banc inconnu : %r (B1 ou B2)" % banc)
        return 2
    M = _charger(racine)
    S = lire_les_seuils_du_banc(racine, M)
    print("BANC %s — tranche %d/%d, %d idées au total ; seuils lus : PBO %r, risque DSR %r, Kelly %r, époque %r"
          % (banc, i, n, n_idees, S["pbo"], S["dsr_risque"], S["kelly_min"], S["epoque_perdante"]), flush=True)
    code, faites = 0, 0
    for (g, t, dr, case) in tranche_des_idees(n_idees, i, n, GRAINE_B2 if banc == "B2" else None, n_e42):
        t0 = time.time()
        try:
            r = jouer_une_idee(racine, M, S, g, t, dr, banc=banc, case=case)
        except Exception as x:   # une idée qui tombe est dite, et le code devient 1 (R-734)
            print("ÉCHEC graine %d talent %g dérive %g case %s : %s: %s" % (g, t, dr, case, type(x).__name__,
                                                                          str(x)[:300]), flush=True)
            code = 1
            continue
        r["pbo_seuils"] = S["pbo"]
        r["duree_s"] = round(time.time() - t0, 1)
        print("IDEE " + json.dumps(r, ensure_ascii=False, sort_keys=True), flush=True)
        faites += 1
    print("FIN DE TRANCHE %d/%d : %d idée(s) jouée(s), code %d" % (i, n, faites, code), flush=True)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
