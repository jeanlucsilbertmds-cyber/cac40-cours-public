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
du lot REFK) et le N réellement employé, et `--assembler-b2` rend le tableau à deux colonnes (Sharpe dégonflé des
auteurs / calcul A) avec un VERDICT : le dégonflage a-t-il agi ? Le Sharpe dégonflé des auteurs et les groupes viennent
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
  `BancT0` à `BancT3`, une tranche d'idées par place) : `python3 -B programmes/BANC_DES_STRATEGIES_SIMULEES.py <racine>
  --tranche <i> <n> --idees=<m>` (ou `--tranche=<i>/<n>`) ; puis
  à la main : `python3 -B programmes/BANC_DES_STRATEGIES_SIMULEES.py --assembler SORTIE1.txt SORTIE2.txt …`. Les épreuves
  tests/EPREUVES_DU_BANC_DES_STRATEGIES_SIMULEES_Mer_02-12-2026.py l'importent. Banc B2 : famille `Banc2` (tranches
  `Banc2T0` à `Banc2T3`, arguments « --idees=240 --banc=B2 »), puis `--assembler-b2 SORTIE1.txt …` ; épreuves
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
⑩ EFFET — Lit les fichiers de la racine nommés au ④ ; écrit sur la sortie standard ; n'écrit aucun fichier.
⑪ TERMINAISON — Chaque idée est bornée (nombre de versions, de tirages et de séances fixés) ; aucun appel réseau.
"""

import itertools
import json
import math
import os
import random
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
TIRAGES_DU_HASARD_70 = 199        # 1 ÷ 199 < 0,0051 : résolution du p des 70 % assez fine pour la plus petite largeur
CALCULS_DU_CONTROLE_1 = ("dsr_groupes", "dsr_toutes", "dsr_auteurs", "gain_zero")
# dsr_groupes : la loi (A-1095 N = k ; A-1137 V sur les groupes) · dsr_toutes : V sur toutes les versions envoyées ·
# dsr_auteurs : N = nombre de groupes ET V sur les groupes (le découpage unique des auteurs, López de Prado 2018 ; la
# grille le rendrait INCONNU quand N < k, MODULE_JUGEMENT l. 4588) · gain_zero : calcul A, « gain > 0 à 0,05 ÷ k »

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
    return {"JS": JS, "J": J, "QJ": QJ, "C2": C2, "CC": CC, "SD": SD, "SU": SU, "CE": CE, "D": D, "JF": JF, "MP": mp}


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


def _types_perdants(ops, types, J, seuil):
    """Rend la liste des types de marché où les opérations perdent « à coup sûr », ou None si un calcul tombe.
    ① RÔLE — Condition « aucune perte à coup sûr dans un type où la version joue » (étape 4 ③ et étape 5 ③)
    ② `jouer_une_idee`
    ③ `ops` : opérations · `types` : {date : type} du jour même · `J` : MODULE_JUGEMENT · `seuil` : 5 %, lu
    ④ —
    ⑤ une liste ou None
      [rend: 1]
    ⑥ grouper par type du jour du signal (INCONNU écarté, A-1117) ; `J.probabilite_epoque_perdante` avec le nombre d'observations indépendantes `J.observations_independantes` ; perdant si p < seuil
    ⑦ euros, probabilités
    ⑧ R-708 : les fonctions du juge
    ⑨ un type sans opération passe (A-1113)
    ⑩ —
    ⑪ rend.
      [sort: non]
    """
    par = {}
    for o in ops:
        t = types.get(o["date_signal"], "INCONNU")
        if t != "INCONNU":
            par.setdefault(t, []).append(o)
    perdants = []
    for t, os_ in sorted(par.items()):
        if len(os_) < 2:
            continue
        try:
            n = J.observations_independantes(os_).get("n_observations")
            p = J.probabilite_epoque_perdante([o["net"] for o in os_], n).get("p_perdante")
        except (ValueError, ZeroDivisionError):
            return None
        if p is not None and p < seuil:
            perdants.append(t)
    return perdants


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


def jouer_une_idee(racine, M, S, graine, talent, derive, memoire=True, banc="B1"):
    """Fait passer UNE idée (voir `_jouer_une_idee`), avec ou sans la mémoire des écarts (`EcartEnMemoire`).
    ① RÔLE — enveloppe
    ② `main`, épreuves
    ③ `racine`, `M`, `S`, `graine`, `talent`, `derive`, `banc` : ceux de `_jouer_une_idee` · `memoire` : vrai par défaut ; faux pour l'épreuve E4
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
        return _jouer_une_idee(racine, M, S, graine, talent, derive, banc)
    with EcartEnMemoire(M):
        return _jouer_une_idee(racine, M, S, graine, talent, derive, banc)


def _jouer_une_idee(racine, M, S, graine, talent, derive, banc="B1"):
    """Fait passer UNE idée fictive (16 versions) par toute la méthode ; rend ce que chaque filtre a dit.

    ① RÔLE — Le cœur du banc.
    ② CONTEXTE D'APPEL — `main` (une fois par idée), les épreuves.
    ③ ENTRÉE — `racine` · `M` (modules) · `S` (seuils, `lire_les_seuils_du_banc`) · `graine` · `talent` θ · `derive`
      (fraction par an) · `banc` : « B1 » (16 versions qui partagent leurs signaux, 20 valeurs) ou « B2 » (des familles
      qui diffèrent vraiment, `familles_de_l_idee`, 40 valeurs).
    ④ CONDITIONS D'ENTRÉE — Celles des modules appelés.
    ⑤ SORTIE — UNE valeur : un dictionnaire sérialisable : paramètres, avantage, PBO, et par largeur du filtre large :
      versions envoyées, k, groupes, et par version envoyée les états des contrôles du juge ; plus, par version, les
      états de l'étape 4. Au banc B2 en plus : « familles » (réglages de chaque famille) et « calibrage » (versions,
      versions actives, groupes et k plein mesurés sur TOUTES les versions actives, 70 %) ; et, par version jugée,
      « n_auteurs » : le N réellement employé par le Sharpe dégonflé des auteurs.
      [rend: 1]
    ⑥ TRAITEMENT — ① monde et signaux (B2 : familles) · ② découpage du jour même par `QJ.decoupage_du_jour_meme` sur l'indice fictif,
      avec les réglages lus (`D.lire_les_reglages`) · ③ chaque version jouée par `JS.jouer_une_entree` (frais du
      barème réel ; « net » = gain frais ET glissement payés, R-505 v2 étape 4 ①) · ④ coupure : frontière par
      `J.frontiere_de_la_fiche`, bande par `J.coupure_70_30`, partage confronté à ses comptes · ⑤ courbes du compte
      (`CC.courbe_du_compte`) sur 70 % et 30 % · ⑥ PBO sur les 70 %, toutes versions (`SU.probabilite_de_surapprentissage`)
      · ⑦ étape 4 par version : gain > 0 ; p70 < 1/N (`J.probabilite_que_le_gain_soit_du_hasard`) ; jour au hasard du
      même type sur les 70 % (`C2.tirer_le_jour_au_hasard` puis `C2.controle_2` « 70 » à chaque largeur) ; types
      perdants · ⑧ pour chaque largeur : versions envoyées ; k = `CE.mesurer_le_nombre_effectif` (k prudent arrondi au
      dessus, borné par le nombre envoyé ; 1 si une seule) ; groupes ; contrôle 1 par les trois calculs ; contrôle 2
      (`C2.controle_2` « 30 ») ; types ; Kelly (`JF._kelly`).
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
    if banc == "B2":
        monde = fabriquer_le_monde(graine, derive, n_valeurs=N_VALEURS_B2)
        descr = familles_de_l_idee(monde, graine + 1, talent)
        sig = None
    elif banc == "B1":
        monde = fabriquer_le_monde(graine, derive)
        sig = fabriquer_les_signaux(monde, graine + 1, talent)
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
    caches = {}

    def entree_de(tp, sl, h):
        """Rend la mécanique d'achat d'une version, avec sa mémoire.
        ① mécanique du juge
        ② `_jouer_une_idee`
        ③ `tp` : objectif · `sl` : stop · `h` : horizon
        ④ —
        ⑤ une fonction (v, j)
          [rend: 1]
        ⑥ envelopper `JS.jouer_une_entree`
        ⑦ fractions, séances
        ⑧ R-708 ; « net » = frais et glissement payés (R-505 v2)
        ⑨ —
        ⑩ —
        ⑪ rend.
          [sort: non]
        """
        cle = (tp, sl, h)
        cache = caches.setdefault(cle, {})
        def e(v, j):
            """Joue un achat.
            ① un achat
            ② banc, jour au hasard
            ③ `v` : valeur · `j` : rang d'achat
            ④ —
            ⑤ une opération ou None
              [rend: 1]
            ⑥ `JS.jouer_une_entree`, une fois par (v, j)
            ⑦ euros
            ⑧ les tirages reviennent souvent sur les mêmes achats
            ⑨ —
            ⑩ remplit la mémoire
            ⑪ rend.
              [sort: non]
            """
            if (v, j) not in cache:
                o = JS.jouer_une_entree(v, cours[v], j, tp, sl, h, MP, None, None, seances=dates)
                # le gain jugé : la seule définition (lot V, R-708), plus une copie locale
                cache[(v, j)] = J.operation_au_gain_juge(o)
            return cache[(v, j)]
        return e
    def admis(v, j):
        """Achat permis ?
        ① règle d'achat du juge
        ② banc, jour au hasard
        ③ `v` : valeur · `j` : rang
        ④ —
        ⑤ booléen
          [rend: 1]
        ⑥ `JS.achat_admis`
        ⑦ —
        ⑧ R-708
        ⑨ —
        ⑩ —
        ⑪ rend.
          [sort: non]
        """
        return JS.achat_admis(v, cours[v], j, None)

    seances70, seances30 = dates[:i_f], dates[i_f + 1:]
    par_version = []
    for de in descr:
        tp, sl, h = de["v"][-3:]
        e = entree_de(tp, sl, h)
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
                            "g70": k70["gains_eur"], "r30": k30["rendements"], "emb": emb})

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
        rendu = C2.tirer_le_jour_au_hasard(o70, cours, pv["univ"], pv["e"], admis, periode70, dec, TIRAGES_DU_HASARD_70)
        e4["hasard70"] = {}
        for L in LARGEURS_DU_FILTRE_LARGE:
            r2 = C2.controle_2(o70, rendu, "70", largeur=L)
            e4["hasard70"][str(L)] = r2["etat"]
            e4["p_hasard70"] = r2["valeur"]
        tp70 = _types_perdants(o70, dec.types, J, S["epoque_perdante"])
        e4["types70"] = "INCONNU" if tp70 is None else ("BLOQUE" if tp70 else "PASSE")
        e4["base"] = bool(e4["gain70"] > 0 and e4["p70"] is not None and e4["p70"] < s70
                          and e4["types70"] == "PASSE")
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
        pv["rendu30"] = C2.tirer_le_jour_au_hasard(o30, cours, pv["univ"], pv["e"], admis, periode30, dec, n30)
        tp30 = _types_perdants(o30, dec.types, J, S["epoque_perdante"])
        e5["types30"] = "INCONNU" if tp30 is None else ("BLOQUE" if tp30 else "PASSE")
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
    par_largeur = {}
    for L in LARGEURS_DU_FILTRE_LARGE:
        env = [i for i in candidats if par_version[i]["e4"]["hasard70"][str(L)] == "PASSE"]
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
                # LE calcul unique (lot SHARPE, A-1152) : N = nombre de groupes, V = variance des Sharpe de groupe
                m, r = J.mesurer_le_sharpe_degonfle_par_groupes(pv["r30"], [[par_version[x]["r30"] for x in g]
                                                                           for g in groupes],
                                                                versions_envoyees=len(env))   # SH-2
                j["n_auteurs"] = None if m is None else m["nombre_d_essais"]
                j["dsr_auteurs"] = "INCONNU" if m is None else ("PASSE" if 1.0 - m["sharpe_degonfle"] < S["dsr_risque"]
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
        par_largeur[str(L)] = res

    sortie = {"graine": graine, "talent": talent, "derive": derive, "pbo": pbo, "pbo_raison": pbo_raison,
              "versions": [{"v": pv["v"], "e4": pv["e4"], "e5": pv.get("e5")} for pv in par_version],
              "par_largeur": par_largeur}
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
      choisi, jour au hasard, types et Kelly tous « PASSE » ; un INCONNU ne valide jamais (DÉL-D26).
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
        if all(j[c] == "PASSE" for c in (calcul_1, "hasard30", "types30", "kelly")):
            ok.append(int(i))
    return sorted(ok)


def lire_les_idees(chemins):
    """Relit les lignes « IDEE {json} » de sorties du banc.
    ① RÔLE — Réunir les tranches jouées sur GitHub
    ② `assembler`
    ③ `chemins` : chemins de SORTIE.txt
    ④ fichiers lisibles
    ⑤ une liste de dictionnaires, et le nombre de lignes « ÉCHEC » vues
      [rend: 2]
    ⑥ lire, garder les lignes qui commencent par « IDEE », décoder
    ⑦ —
    ⑧ une tranche peut être rejouée : un doublon (même graine, talent, dérive) est refusé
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
                    cle = (d["graine"], d["talent"], d["derive"])
                    if cle in vus:
                        raise ValueError("idée en double : %r (%s)" % (cle, ch))
                    vus.add(cle)
                    idees.append(d)
                elif l.startswith("ÉCHEC "):
                    echecs += 1
    return idees, echecs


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
    def wilson(x, n, z=1.96):
        """Texte « p % (x/n) [bas ; haut] » avec la fourchette de Wilson à 95 %.
        ① —
        ② `assembler`
        ③ `x` : succès · `n` : effectif · `z` : quantile (1,96)
        ④ —
        ⑤ un texte
          [rend: 1]
        ⑥ formule de Wilson
        ⑦ pourcents
        ⑧ fourchette honnête sur de petits effectifs
        ⑨ —
        ⑩ —
        ⑪ rend.
          [sort: non]
        """
        if n == 0:
            return "—"
        p = x / n
        d = 1 + z * z / n
        c = (p + z * z / (2 * n)) / d
        m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
        return "%5.1f %% (%d/%d) [%.1f ; %.1f]" % (100 * p, x, n, 100 * max(0, c - m), 100 * min(1, c + m))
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
                l += "\n        %-12s passe : %s" % (c, wilson(sum(1 for j in js if j[c] == "PASSE"), len(js)))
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
    ⑥ TRAITEMENT — Fourchette de Wilson (1927).
    ⑦ UNITÉ — Pour cent.
    ⑧ POURQUOI — Dire l'incertitude d'un petit compte (0 sur 96 ne veut pas dire 0 %).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if n == 0:
        return "—"
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return "%d/%d (%.0f %%) [%.1f ; %.1f]" % (x, n, 100 * p, 100 * max(0, c - m), 100 * min(1, c + m))


def assembler_b2(idees, racine=None):
    """Rend le TABLEAU DU BANC B2 (texte) et dit si le dégonflage a AGI ; deux valeurs.

    ① RÔLE — Comparer, sur LES MÊMES idées à plusieurs groupes, le contrôle 1 par le Sharpe dégonflé des auteurs
      (« dsr_auteurs » : N = nombre de groupes, V = variance des Sharpe de groupe, calcul unique du lot SHARPE) et par
      le calcul A (« gain_zero » : gain > 0 à 0,05 ÷ k), aux deux seuils de PBO ; montrer le calibrage (groupes par idée)
      et vérifier que le dégonflage AGIT (N > 1 dans la majorité des idées où une version est jugée).
    ② CONTEXTE D'APPEL — `main` (« --assembler-b2 »), les épreuves.
    ③ ENTRÉE — `idees` : les rendus de `jouer_une_idee(..., banc="B2")` relus du JSON · `racine` : la racine où lire la
      référence du calibrage (None : la racine du dépôt de ce programme).
    ④ CONDITIONS D'ENTRÉE — Chaque idée porte « calibrage », « pbo_seuils » et, par version jugée, « n_auteurs ».
    ⑤ SORTIE — DEUX valeurs : le texte ; « agit » (booléen : plus de la moitié des idées jugées ont N > 1).
      [rend: 2]
    ⑥ TRAITEMENT — ① calibrage : distribution des groupes (toutes versions actives), moyennes des rapports groupes ÷
      versions et k plein ÷ versions, confrontées au rapport réel lu dans REFERENCE_DU_CALIBRAGE (k plein ÷ versions
      avec opérations) · ② N employé : pour chaque idée où au moins une version est jugée à la largeur du tableau, le
      plus grand « n_auteurs » ; distribution ; part des N > 1 · ③ le tableau à deux colonnes : part des idées dont au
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
    n_emp = [max((j.get("n_auteurs") or 0) for j in d["par_largeur"][L]["juge"].values()) for d in jugees]
    dn = {}
    for x in n_emp:
        dn[x] = dn.get(x, 0) + 1
    plus = sum(1 for x in n_emp if x > 1)
    agit = bool(jugees) and plus * 2 > len(jugees)
    lignes.append("2. LE DÉGONFLAGE AGIT-IL ? N employé par le Sharpe dégonflé des auteurs (le plus grand de l'idée), sur "
                  "les %d idées où au moins une version est jugée (largeur %s)" % (len(jugees), L))
    lignes.append("   N : nombre d'idées — " + ", ".join("%s : %d" % (n, dn[n]) for n in sorted(dn)))
    lignes.append("   N > 1 : %s" % _wilson(plus, len(jugees)))
    lignes.append("   VERDICT : " + ("LE DÉGONFLAGE AGIT (N > 1 dans la majorité des idées jugées)" if agit else
                                     "LE DÉGONFLAGE N'AGIT PAS — le banc ne prouve rien sur le Sharpe dégonflé"))
    lignes.append("")
    talents = sorted({d["talent"] for d in idees})
    def tableau(sel, titre):
        """Le tableau à deux colonnes d'un ensemble d'idées.

        ① RÔLE — Écrire le tableau Sharpe dégonflé des auteurs / calcul A.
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
        out = [titre, "| PBO | talent | Sharpe dégonflé (auteurs) | calcul A (gain > 0 à 0,05 ÷ k) |", "|---|---|---|---|"]
        for nom_pbo, s_pbo in sorted(seuils_pbo.items(), key=lambda x: -x[1]):
            for t in talents:
                st = [d for d in sel if d["talent"] == t]
                quoi = "FAUSSES validées" if t == 0 else "vraies reconnues"
                a = sum(1 for d in st if decider(d, None, L, "dsr_auteurs", s_pbo))
                b = sum(1 for d in st if decider(d, None, L, "gain_zero", s_pbo))
                out.append("| %g | θ = %g (%s) | %s | %s |" % (s_pbo, t, quoi, _wilson(a, len(st)), _wilson(b, len(st))))
        return out
    lignes += tableau(idees, "3. LE TABLEAU — part des idées dont au moins une version est validée, deux marchés réunis")
    for dr in sorted({d["derive"] for d in idees}):
        lignes.append("")
        lignes += tableau([d for d in idees if d["derive"] == dr], "   marché à dérive %g par an" % dr)
    js = [j for d in idees for j in d["par_largeur"][L]["juge"].values()]
    lignes.append("")
    lignes.append("4. VERSIONS JUGÉES : %d · Sharpe dégonflé passe %s · calcul A passe %s · A sans DSR %d · DSR sans A %d"
                  % (len(js), _wilson(sum(1 for j in js if j["dsr_auteurs"] == "PASSE"), len(js)),
                     _wilson(sum(1 for j in js if j["gain_zero"] == "PASSE"), len(js)),
                     sum(1 for j in js if j["gain_zero"] == "PASSE" and j["dsr_auteurs"] != "PASSE"),
                     sum(1 for j in js if j["dsr_auteurs"] == "PASSE" and j["gain_zero"] != "PASSE")))
    return "\n".join(lignes), agit


def tranche_des_idees(n_idees, i, n, graine0=None):
    """Rend la liste (graine, talent, dérive) des idées de la tranche i sur n.
    ① RÔLE — Répartir les idées entre les places GitHub sans doublon
    ② `main`, les épreuves
    ③ `n_idees` : nombre total · `i` : rang de la tranche · `n` : nombre de tranches · `graine0` : None (GRAINE, banc
      B1) ou GRAINE_B2
    ④ 0 ≤ i < n
    ⑤ une liste
      [rend: 1]
    ⑥ idée m → talent TALENTS[m % len], dérive DERIVES[(m // len) % 2], graine GRAINE + 1000 m ; la tranche i prend les m ≡ i (mod n)
    ⑦ —
    ⑧ chaque tranche a le même mélange de talents et de dérives
    ⑨ —
    ⑩ —
    ⑪ rend.
      [sort: non]
    """
    if not 0 <= i < n:
        raise ValueError("tranche %d/%d" % (i, n))
    out = []
    for m in range(n_idees):
        if m % n == i:
            tal = TALENTS if graine0 is None else TALENTS_B2
            t = tal[m % len(tal)]
            dr = DERIVES_ANNUELLES[(m // len(TALENTS)) % len(DERIVES_ANNUELLES)]
            out.append(((GRAINE if graine0 is None else graine0) + 1000 * m, t, dr))
    return out


def main(argv):
    """Joue une tranche d'idées, ou assemble des sorties.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D'APPEL — Voir ② de l'en-tête.
    ③ ENTRÉE — `argv` : « <racine> --tranche=i/n [--idees=m] [--banc=B1|B2] », ou « <racine> --tranche i n
      [--idees=m] [--banc=B1|B2] » (mots séparés : la forme qu'impose une famille de tranches de la table des épreuves
      longues, dont les arguments « {k} » et « {n} » sont des mots entiers), ou « --assembler f1 f2 … » (banc B1), ou
      « --assembler-b2 f1 f2 … » (banc B2 : code 1 aussi si le dégonflage n'a PAS agi).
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
    if argv[:1] == ["--assembler-b2"]:
        if len(argv) < 2:
            print("usage : --assembler-b2 SORTIE1.txt …")
            return 2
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
        idees, echecs = lire_les_idees(argv[1:])
        if not idees:
            print("aucune idée lue")
            return 1
        print(assembler(idees))
        print("\nÉchecs relevés dans les sorties : %d" % echecs)
        return 1 if echecs else 0
    argv = list(argv)
    if "--tranche" in argv:          # forme en mots séparés, celle d'une famille de tranches : --tranche {k} {n}
        r = argv.index("--tranche")
        if len(argv) < r + 3:
            print("usage : --tranche i n")
            return 2
        argv[r:r + 3] = ["--tranche=%s/%s" % (argv[r + 1], argv[r + 2])]
    pos = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    mal = [a for a in argv if a.startswith("--") and ("=" not in a or a[2:].split("=", 1)[0] not in ("tranche",
                                                                                                   "idees", "banc"))]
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
    banc = opts.get("banc", "B1")
    if banc not in ("B1", "B2"):
        print("banc inconnu : %r (B1 ou B2)" % banc)
        return 2
    M = _charger(racine)
    S = lire_les_seuils_du_banc(racine, M)
    print("BANC %s — tranche %d/%d, %d idées au total ; seuils lus : PBO %r, risque DSR %r, Kelly %r, époque %r"
          % (banc, i, n, n_idees, S["pbo"], S["dsr_risque"], S["kelly_min"], S["epoque_perdante"]), flush=True)
    code, faites = 0, 0
    for (g, t, dr) in tranche_des_idees(n_idees, i, n, GRAINE_B2 if banc == "B2" else None):
        t0 = time.time()
        try:
            r = jouer_une_idee(racine, M, S, g, t, dr, banc=banc)
        except Exception as x:   # une idée qui tombe est dite, et le code devient 1 (R-734)
            print("ÉCHEC graine %d talent %g dérive %g : %s: %s" % (g, t, dr, type(x).__name__, str(x)[:300]),
                  flush=True)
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
