#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py — Ven 27-11-2026 (Paris), lot W2c du plan R505. Simulation uniquement : on
mesure des gains passés, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Ce programme porte les DEUX mesures de ressemblance de R-505 version 2 (texte accepté par Jean-Luc le
27-11-2026 à 18h38, etudes/R505_V2/R505_v2_corps.md), différentes PARCE QUE les questions diffèrent (la loi, « Une
version, est-ce une autre stratégie ? ») : « combien de chances le hasard a-t-il eues ? » et « perdent-elles ensemble ? ».
1. LE COMPTE DES ESSAIS k (étape 5) : « les versions de la stratégie RÉELLEMENT envoyées au juge, et les autres
   stratégies déjà RÉELLEMENT jugées » (décision de Jean-Luc du 27-11-2026 à 16h46, A-1082) ; « les versions aux trades
   presque identiques comptent pour UN essai, regroupées par la mesure, valeur la plus prudente fixée avant chaque
   jugement » (décision du 14-11-2026 à 13h44, A-772 : « une méthode de regroupement […] programmée, […] déterministe,
   […] faite systématiquement à chaque fois ») ; nom du programme choisi par Jean-Luc le 14-11 à 14h01 (A-772). La
   méthode est celle de l'expert du 14-11-2026 (etudes/PLAN_V7_SOUS_L_OUTIL_PLANNING/rapports_du_11-11-2026/
   EXPERT_ESSAIS_SEMBLABLES_Sam_14-11-2026.md, §3 ④ et §4 point 2, scripts gardés au dépôt sous
   etudes/PLAN_V7_SOUS_L_OUTIL_PLANNING/preuves/EXPERT_ESSAIS_SEMBLABLES_SCRIPTS_Sam_14-11-2026/) : le « k équivalent
   par simulation du maximum » — on tire des statistiques sous l'hypothèse « aucune version ne vaut rien » avec
   EXACTEMENT la corrélation mesurée des gains quotidiens, on prend le maximum, on cherche la barre que ce maximum ne
   passe que 5 fois sur 100, et k est le nombre de versions INDÉPENDANTES qui auraient cette barre ; « la valeur la plus
   prudente » est « la plus haute du rééchantillonnage et du calcul plein » (loi, « À PRÉCISER », point ⑨ ; « 168
   aujourd'hui » pour C5).
2. LA RESSEMBLANCE POUR LA MISE EN SERVICE (étape 6 ⑤) : « elles se ressemblent si leurs gains quotidiens sont corrélés
   à 0,5 ou plus, OU si elles détiennent la même action le même jour au moins une fois sur deux ; elles entrent en
   service par ordre de mérite, chacune seulement si elle ne ressemble à aucune déjà en service » (décision de Jean-Luc
   du 14-11-2026 à 18h58, « Ok pour la une », A-791). Le dénominateur de « une fois sur deux » est repris TEL QUEL du
   collège (loi, « À PRÉCISER », point ⑥ ; DEFINIR_STRATEGIES_QUI_SE_RESSEMBLENT_Sam_14-11-2026.md, §4 point 2) :
   « nombre de (action, jour) communs ÷ nombre de (action, jour) de la plus petite des deux ».

① RÔLE — Mesurer, à UN seul endroit (R-708 : deux implémentations d'une même chose divergent toujours), le nombre
  effectif d'essais k du juge et la ressemblance de deux stratégies pour la mise en service ; et CALIBRER les deux
  mesures sur les chiffres publiés de l'expert et du collège du 14-11-2026 avant tout autre usage (préférences §9bis :
  « un motif de recherche se calibre sur un cas connu avant de servir »).
② CONTEXTE D'APPEL — Au 27-11-2026 : les épreuves tests/EPREUVES_DE_LA_RESSEMBLANCE_Ven_27-11-2026.py, et la ligne de
  commande du calibrage :
    python3 -B programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py <racine> --calibrer-c5 [--raccourci] [--processus=N]
      [--figer-le-temoin]   (09-12-2026 : écrit le témoin EXACT du k plein et du k prudent, CHEMIN_DU_TEMOIN_DU_K_PLEIN)
  (sans « --raccourci » : les 2 695 versions rejouées une à une, plus de 2 minutes, à jouer sur GitHub, code
  « EssaisRessemblance » de tests/LANCEMENT_DES_EPREUVES.json). DESTINÉ au juge (contrôle 1 de l'étape 5, le Sharpe
  dégonflé, programmes/MODULE_SHARPE_DEGONFLE.py — depuis A-1152 du 02-12-2026, N = le nombre de GROUPES formés par
  `regrouper_en_disant_la_methode` — algorithme ONC des auteurs depuis le lot SHFIX, repli Bonferroni depuis le lot
  ONC-REPLI, groupes d'ONC éclatés par les liens significatifs (Spearman et chevauchement des jours actifs) depuis le
  lot ONC-ECLATE —, et non plus k) et à la mise
  en service (étape 6 ⑤) quand la courbe du compte au jour le jour de chaque version existera (A-1071, lot W2b du plan R505) : AUCUN programme du circuit ne
  l'appelle encore. Il exige numpy, que le circuit du soir n'installe pas.
③ ENTRÉE — Voir chaque fonction ; la ligne de commande ci-dessus.
④ CONDITIONS D'ENTRÉE — Python 3.9 et plus ; numpy (une matrice de corrélation de milliers de versions et sa
  décomposition ne se calculent pas en Python pur).
⑤ SORTIE — Le chargement ne rend rien ; la ligne de commande sort par un code : 0 calibrage reproduit · 1 calibrage NON
  reproduit (l'écart est affiché) · 2 calcul impossible (argument, fichier, exception).
⑥ TRAITEMENT — Voir chaque fonction ; `main` pour la ligne de commande.
⑦ UNITÉ — Les gains quotidiens sont dans une unité quelconque, la MÊME pour toute la série (euros chez l'expert,
  fraction du compte chez le juge) : une corrélation ne dépend pas de l'unité. k est un nombre d'essais (entier ≥ 1).
  Les dates sont au format AAAA-MM-JJ.
⑧ POURQUOI — Voir le sens en tête. La simulation du maximum est retenue parce qu'elle « ne dépend d'aucun seuil choisi,
  et c'est exactement la question posée » (expert, §4 point 2) ; les autres méthodes divergent de 65 à 2 509 sur nos
  données (Nyholt, Galwey, Li et Ji, regroupements à seuil ; expert, §3, point 4 de la lecture).
⑨ CE QUI CLOCHE — ① DEPUIS LE LOT SERIESK (28-11-2026), la série quotidienne de chaque version est écrite par la
  moulinette (`JOUER_LES_VERSIONS.series_des_versions`, fabrication de `MODULE_COURBE_DU_COMPTE.courbe_du_compte`, lot
  W2b) et LUE ici (`lire_les_series_par_version`) : le calibrage de k ne la refait plus. RESTE une seconde fabrication,
  `_serie_valorisee_chaque_soir`, pour la seule ressemblance EN UN JETON du calibrage (affichée, non comparée) et les
  épreuves tests/EPREUVES_DE_LA_RESSEMBLANCE : la moulinette n'écrit que les séries en jetons illimités ; à remplacer
  quand la mise en service lira des séries « un jeton » écrites par le circuit (R-708). `_jouer_les_versions_de_c5`
  n'est plus appelé par le calibrage (gardé : rien ne se supprime sans accord). ② La contre-expertise
  du 14-11-2026 (CONTRE_EXPERTISE_ESSAIS_SEMBLABLES_Sam_14-11-2026.md, §4 ; « corrections appliquées sans question »,
  A-774) demandait le quantile du maximum de la statistique DU JUGE par rééchantillonnage stationnaire, sur la famille
  entière en un seul maximum ; la loi v2 a retenu le nombre de l'expert (point ⑨) : ce programme suit la loi, l'écart est
  signalé dans la note de livraison. ③ La loi ne dit pas sur quelle période se mesurent les séries : l'expert demande
  « la partie de réglage, jamais ceux de la partie d'examen » (§4 point 3) ; c'est à l'appelant de passer les 70 %.
  ④ « Plus d'une fois sur deux » (collège, §3, lecture 1) contre « au moins la moitié » et « ≥ 0,5 » (collège, §4 point
  2 et script `combine.py`) et « au moins une fois sur deux » (loi) : le programme applique « ≥ », comme la définition
  et le script du collège ; signalé dans la note.
⑩ EFFET — Les fonctions de mesure ne lisent ni n'écrivent rien, sauf `lire_les_seuils` et `strategies_deja_jugees`
  (lecture), et les deux lecteurs de séries. Le calibrage lance la moulinette (JOUER_LES_VERSIONS) dans un processus,
  sur un dossier temporaire qu'il efface, et le juge en mémoire (`JUGE_DES_STRATEGIES.jouer`) pour les cinq versions de
  la ressemblance affichée ; il n'écrit rien sous la racine.
⑪ TERMINAISON — Le chargement rend la main ; `main` sort par sys.exit.
⑫ DÉFINITIONS
  une version : une stratégie déclinée par la moulinette ; « une version est équivalent à une nouvelle stratégie »
    (Jean-Luc, 31-10-2026 à 15h51, A-666)
  le gain quotidien : la variation du compte d'une version d'une séance à la suivante, frais compris le jour de sortie
  le k équivalent : le nombre de versions indépendantes dont le meilleur dépasserait la même barre, 5 fois sur 100
  le chevauchement : la part des jours de position de la plus petite des deux stratégies où l'autre tient la même
    action le même jour
"""
import hashlib
import io
import json
import math
import os
import sys
from datetime import datetime
from statistics import NormalDist

# LA PROCÉDURE DE L'EXPERT DU 14-11-2026, FIXÉE AVANT TOUT JUGEMENT (A-772 : « déterministe ») — mesurer_k_effectif.py,
# §4 : graine 20261114 ; 20 000 tirages pour le calcul plein, par lots de 2 000 ; rééchantillonnage des séances par
# blocs de 20, 10 fois, 10 000 tirages chacun. Ce sont des CHOIX TECHNIQUES de la méthode (loi, « À PRÉCISER » :
# fixés à la programmation), pas des seuils de décision : le seul seuil, le risque global 0,05, se lit à la table de la loi.
GRAINE = 20261114
# TIRAGES DU CALCUL PLEIN : 200 000 depuis le 09-12-2026 (décision transmise par le coordinateur, avis d'expert demandé
# par Jean-Luc le 09-12-2026 à 18h55, « Que ferait un expert ? » : ne PAS desserrer la tolérance de ±5 %, tirer plus).
# Mesure (2 450 versions de C5E10-OBS-V1, six graines) : à 20 000 tirages, le k plein varie autour du centre de PLUS que
# la tolérance de la référence ; à 200 000, de moins — chiffres aux lignes « BRUIT À 20000 TIRAGES » et « BRUIT À 200000
# TIRAGES » de etudes/R505_V2/preuves/REFK/mes_k_plein_200000.log (jamais recopiés ici, R-708). Les 20 000 de l'expert
# ci-dessus restent l'histoire de sa procédure.
TIRAGES = 200000
TIRAGES_PAR_LOT = 2000
REECHANTILLONNAGES = 10
LONGUEUR_DES_BLOCS = 20
TIRAGES_PAR_REECHANTILLONNAGE = 10000

# LES CHIFFRES DE RÉFÉRENCE QUE LE CALIBRAGE DOIT REPRODUIRE — SUR LA PARTIE DE RÉGLAGE (lot I1FIX2, 28-11-2026).
# A-1127 (décision de Jean-Luc du 28-11-2026 à 19h29) : l'outil se vérifie sur la même période que tout le reste, la
# partie de réglage des 70 % de C5E10-OBS-V1 (témoin refait, A-1124 : 2024-01-02 -> 2025-07-24), contre des chiffres
# recalculés À PART de l'outil, par un calculateur qui suit la méthode de l'expert du 14-11-2026 sans lire ce
# programme : etudes/R505_V2/preuves/REFK/REFK_LIVRE.md (« VERDICT : LIVRÉ », 28-11-2026 à 20h03, §4, sortie
# mes_reglage.log). Le calculateur a d'abord retrouvé au chiffre près les chiffres de l'expert sur l'ancien témoin (§3).
# Les 245 versions d'univers FGR seul n'ont aucune opération sur cette période : elles sont EXCLUES de la corrélation
# et du maximum (expert, ligne 64 : « versions sans aucune opération (exclues de la corrélation) »), il en reste 2 450.
# REFK §4 : « CORRÉLATIONS (paires de versions) : médiane 0.016 · moyenne 0.123 · part > 0,9 : 0.017 · part < 0,1 :
# 0.690 » ; « MAXIMUM SIMULÉ (20 000 tirages, graine 20261114) : barre z à 5 % = 3.357 -> k équivalent = 127 (exact
# 127.01) » ; « univers TTE : 245 versions -> k équivalent 11.7 », URW 12.3, DG 9.7, « TTE,ENGI,V » (l'univers entier)
# 12.9 ; « 7 versions qui ne diffèrent QUE par le tp […] -> k équivalent 3.00 » ; « 407 séances 2024-01-02 ->
# 2025-08-05 ». TOLÉRANCES : les chiffres sans hasard sont égaux à la précision publiée ; un k simulé a ±5 %, le bruit de
# simulation MESURÉ par la contre-expertise du 14-11 (§2, F : « 168 dans un tirage, 161 dans un autre de 40 000 —
# ±5 % » ; correction technique appliquée sans question, A-774) — REFK mesure 122,0 à 128,1 sur cinq autres graines.
# CHIFFRES CI-DESSUS = HISTOIRE DU 28-11-2026 (séries SANS dividendes), gardés pour la trace. EN VIGUEUR depuis A-1260
# (09-12-2026, témoin avec dividendes) : ceux du fichier CHEMIN_DES_REFERENCES_DU_CALIBRAGE, lus par
# `lire_les_references_du_calibrage` — aucun chiffre de référence n'est recopié dans ce programme (R-708).
# NON VÉRIFIÉS, RETIRÉS DE LA COMPARAISON (façon de calculer non écrite par l'expert, REFK §3) : le rang, « mêmes
# achats et même sortie », les groupes à 0,7 et 0,9, la silhouette, le rééchantillonnage par blocs (REFK en donne au
# plus 123,24, sous k : la valeur prudente de l'outil doit seulement être ≥ son calcul plein). Les chiffres de
# ressemblance du COLLÈGE (tp 2 % / 3 %, 2 % / 8 %, DG / TTE, un jeton) portaient sur l'ancienne période et n'ont pas
# été recalculés : AFFICHÉS, non comparés. Nyholt 2286.4, Li & Ji 151.0, Galwey 53.0, 17 groupes à 0,5 : l'outil ne
# les calcule pas (affichages de l'expert, non retenus par sa méthode) : rien à comparer.
# LA RÉFÉRENCE NE VIT PLUS ICI (lot I1FIX3, 29-11-2026, défaut I1-9 de Cowork du 28-11-2026 à 23h55 : « quiconque
# modifie l'outil peut modifier la référence au même endroit, dans le même commit, sans qu'aucune épreuve ne rougisse »).
# Elle vit dans un fichier de DONNÉES, au dépôt, à côté des programmes À PART qui l'ont calculée et de leurs sorties
# capturées : chaque nombre y porte sa source (fichier, ligne exacte, texte du nombre), et l'épreuve
# tests/EPREUVES_DE_LA_RESSEMBLANCE_Ven_27-11-2026.py la confronte à ces lignes sans passer par cet outil.
CHEMIN_DES_REFERENCES_DU_CALIBRAGE = "etudes/R505_V2/preuves/REFK/REFERENCES_DU_CALIBRAGE_REFK.json"


def lire_les_references_du_calibrage(racine):
    """Rend les chiffres de référence du calibrage, lus au fichier de REFK versé au dépôt.

    ① RÔLE — Lire à UN seul endroit la référence d'A-1127 (Jean-Luc, 28-11-2026 à 19h29 : « calculée par un autre
      chemin que l'outil, sinon l'outil serait comparé à lui-même »).
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` ; l'épreuve de la ressemblance lit le même fichier par elle-même.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Le fichier CHEMIN_DES_REFERENCES_DU_CALIBRAGE existe sous la racine, en JSON, avec une clé
      « references » ; sinon ValueError (jamais une référence par défaut).
    ⑤ SORTIE — UNE valeur : le dictionnaire « references » du fichier (les couples valeur-tolérance sont des listes).
      [rend: 1]
    ⑥ TRAITEMENT — lire, décoder, vérifier la présence de chaque clé attendue.
    ⑦ UNITÉ — Celles du calibrage (corrélations, séances, versions, nombres d'essais, tirages).
    ⑧ POURQUOI — I1-9 : la référence lue dans le programme vérifié n'était pas vérifiable.
    ⑨ CE QUI CLOCHE — Le fichier peut être modifié à la main ; l'épreuve confronte chaque nombre à la sortie capturée
      du programme à part (et ces sorties se refont par les programmes du dossier, « comment_refaire »).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    import json
    chemin = os.path.join(racine, CHEMIN_DES_REFERENCES_DU_CALIBRAGE)
    try:
        with open(chemin, encoding="utf-8") as f:
            ref = json.load(f)["references"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise ValueError("références du calibrage illisibles (%s) : %s" % (type(e).__name__, chemin))
    attendues = ("correlation_mediane", "correlation_moyenne", "part_au_dessus_de_0_9", "part_sous_0_1", "seances",
                 "versions_avec_operations", "versions_sans_operation", "barre_pleine", "k_plein",
                 "tirages_des_sous_familles", "sous_familles", "tolerance_relative_du_k_simule")
    manque = [c for c in attendues if c not in ref]
    if manque:
        raise ValueError("références du calibrage : clés absentes %s dans %s" % (manque, chemin))
    return ref


# LE TÉMOIN DU k PLEIN ET DU k PRUDENT (non-régression, décision transmise par le coordinateur le 09-12-2026, avis d'expert
# demandé par Jean-Luc à 18h55 ; étendu au k prudent le 09-12-2026, relecteur neuf du tour 3, D1) : à graine et tirages
# fixés, l'outil doit rendre ce qu'il rendait quand le témoin a été pris — le k plein, la barre, CHAQUE k rééchantillonné
# et le k prudent, que le juge emploie (`compter_les_essais` : k des versions = ⌈k prudent⌉) — à
# TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN près, en PLUS de la comparaison du k plein à la référence indépendante de REFK
# (dont la tolérance, lue au fichier de références, est bien plus large). Le nom du fichier est gardé (« K_PLEIN ») : il
# est lu par son chemin, et le renommer ne changerait rien au contrôle.
CHEMIN_DU_TEMOIN_DU_K_PLEIN = "temoins/TEMOIN_K_PLEIN_DU_CALIBRAGE_C5E10-OBS-V1.json"
# LES CLÉS DU TÉMOIN, à UN seul endroit (lues par `lire_le_temoin_du_k_plein`, écrites par `ecrire_le_temoin_du_k_plein`).
# « procedure » : les réglages que la mesure a RÉELLEMENT employés (`mesurer_le_nombre_effectif`, champ « procedure ») —
# un témoin pris avec d'autres blocs ou un autre nombre de rééchantillonnages ne vaut pas pour l'outil du jour.
# « empreinte_des_donnees » : `empreinte_des_donnees_du_calibrage`, pour dire si un écart vient des DONNÉES ou du CODE.
CLES_DU_TEMOIN = ("graine", "tirages", "k_plein", "barre_pleine", "k_par_reechantillonnage", "k_prudent", "procedure",
                  "empreinte_des_donnees")
# TOLÉRANCE RELATIVE DU TÉMOIN (09-12-2026, relecteur neuf du tour 2 ; correction évidente sous la règle de Jean-Luc du
# 13-11-2026 : « Ne pas lui demander d'autorisation pour une correction évidente : une épreuve qui compare à un état
# figé … on lui dit "j'ai fait ça, on est OK" »). Écrite ICI SEULEMENT (R-708) ; l'épreuve E12 de la ressemblance la
# lit et l'éprouve des deux côtés.
# POURQUOI PAS L'ÉGALITÉ : elle est IMPOSSIBLE entre machines. Mesuré par le relecteur, même machine, même numpy 2.5.3,
# seul le noyau BLAS changeant : des k plein qui diffèrent du témoin à la septième décimale relative (valeurs dans la
# note de livraison du 09-12-2026, « CINQUIÈME TEMPS », echanges/A_RELIRE.md au commit 4882abcf0). GitHub installe
# numpy 2.2.6 sous Python 3.11 (certifier.yml, FABRIQUER_LE_CIRCUIT_PUBLIC.py) et change de processeur d'un passage à
# l'autre : l'égalité y rougirait sans aucune régression.
# CE QUE CETTE TOLÉRANCE VOIT, ET CE QU'ELLE LAISSE PASSER (corrigé le 09-12-2026, relecteur neuf du tour 3, D1 et D3) :
# elle voit toute dérive de l'outil de PLUS de TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN, en relatif, sur l'une des valeurs
# du témoin (k plein, barre, chaque k rééchantillonné, k prudent) — ainsi un lot de tirages perdu, ou le rééchantillonnage
# retiré ou changé (blocs d'une autre longueur). Elle laisse passer une dérive PLUS PETITE : MESURÉ le 09-12-2026 sur les
# séries de REFK (reglage.npz, 200 000 tirages, graine de l'expert), le quantile pris au rang voisin déplace le k plein de
# 7,2e-5 (rang supérieur) à 7,6e-5 (d'un rang au suivant), sous la tolérance — un saut d'un rang du quantile n'est donc
# PAS vu ; « un tirage perdu » non plus (3,7e-6). Ce n'est pas l'égalité : c'est le prix de la tenue entre machines.
TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN = 1e-4


def lire_le_temoin_du_k_plein(racine):
    """Rend le témoin exact du k plein et du k prudent du calibrage, ou None s'il n'existe pas.

    ① RÔLE — Lire à UN seul endroit le témoin de non-régression de la mesure du calibrage.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` ; l'épreuve E12 de la ressemblance.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Le fichier CHEMIN_DU_TEMOIN_DU_K_PLEIN, s'il existe, est un JSON qui porte toutes les clés de
      CLES_DU_TEMOIN ; sinon ValueError, qui nomme les clés absentes (un témoin pris avant le 09-12-2026 au soir ne porte
      que le k plein et la barre : il faut le refiger).
    ⑤ SORTIE — UNE valeur : le dictionnaire, ou None si le fichier n'existe pas.
      [rend: 1]
    ⑥ TRAITEMENT — lire, décoder, vérifier les clés.
    ⑦ UNITÉ — Nombre d'essais (k) ; écart réduit z (barre) ; tirages ; empreintes sha256 en hexadécimal.
    ⑧ POURQUOI — Une référence à tolérance ne voit pas une dérive de l'outil plus petite que la tolérance ; le témoin à
      graine fixe la voit, à TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN près (voir ce nom : ce qu'elle voit, ce qu'elle laisse
      passer, et pourquoi l'égalité stricte était impossible entre machines).
    ⑨ CE QUI CLOCHE — Les écarts d'arithmétique entre machines ont été mesurés sur le k plein, entre noyaux BLAS sous numpy
      2.5.3 seulement ; ni numpy 2.2.6 (GitHub) ni les k rééchantillonnés n'ont été mesurés entre machines : s'ils
      s'écartaient de plus que TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN, refiger le témoin sur la machine de référence.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    import json
    chemin = os.path.join(racine, CHEMIN_DU_TEMOIN_DU_K_PLEIN)
    if not os.path.isfile(chemin):
        return None
    try:
        with open(chemin, encoding="utf-8") as f:
            t = json.load(f)
        manque = [c for c in CLES_DU_TEMOIN if c not in t]
    except (OSError, ValueError, TypeError) as e:
        raise ValueError("témoin du k plein illisible (%s) : %s" % (type(e).__name__, chemin))
    if manque:
        raise ValueError("témoin du k plein : clés absentes %s dans %s — le refiger : --calibrer-c5 --figer-le-temoin "
                         "sur une copie du dépôt" % (manque, chemin))
    return t


def juger_le_k_plein(k_plein, barre_pleine, ref, temoin):
    """Rend les deux jugements du k plein du calibrage : contre la référence indépendante, et contre le témoin exact.

    ① RÔLE — Les deux comparaisons du k plein, à UN seul endroit, éprouvables sans rejouer le calibrage.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` ; l'épreuve E12 de la ressemblance.
    ③ ENTRÉE — `k_plein`, `barre_pleine` : ce que l'outil vient de mesurer · `ref` : les références de REFK
      (`lire_les_references_du_calibrage`) · `temoin` : `lire_le_temoin_du_k_plein` (ou None).
    ④ CONDITIONS D'ENTRÉE — `ref["k_plein"]` = [valeur, tolérance absolue].
    ⑤ SORTIE — TROIS valeurs : bon contre la référence (à sa tolérance) ; bon contre le témoin (k plein et barre chacun à
      TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN près, en relatif, à la même graine et au même nombre de tirages que
      l'outil) ; la raison (vide si les deux sont bons).
      [rend: 3]
    ⑥ TRAITEMENT — |k − référence| ≤ tolérance ; témoin absent → faux ; témoin d'une autre graine ou d'un autre nombre de
      tirages → faux ; sinon |k − témoin| ≤ tolérance relative × |témoin|, et de même pour la barre.
    ⑦ UNITÉ — Nombre d'essais ; écart réduit z ; la tolérance du témoin est une fraction (sans unité).
    ⑧ POURQUOI — Voir CHEMIN_DU_TEMOIN_DU_K_PLEIN et TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN : le témoin voit toute
      dérive de plus que cette tolérance, que la référence (bien plus large) laisserait passer ; il laisse passer une
      dérive plus petite (mesures au commentaire de la tolérance) ; l'égalité stricte était impossible entre machines.
      Le k prudent et les k rééchantillonnés sont jugés à part, par `juger_le_k_prudent`.
    ⑨ CE QUI CLOCHE — Voir `lire_le_temoin_du_k_plein` ⑨.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    bon_ref = abs(k_plein - ref["k_plein"][0]) <= ref["k_plein"][1]
    raisons = [] if bon_ref else ["k plein %r hors de %r ± %r" % (k_plein, ref["k_plein"][0], ref["k_plein"][1])]
    if temoin is None:
        bon_exact = False
        raisons.append("témoin exact absent (%s)" % CHEMIN_DU_TEMOIN_DU_K_PLEIN)
    elif temoin["graine"] != GRAINE or temoin["tirages"] != TIRAGES:
        bon_exact = False
        raisons.append("témoin pris à la graine %r et %r tirages, l'outil tire %r fois à la graine %r"
                       % (temoin["graine"], temoin["tirages"], TIRAGES, GRAINE))
    else:
        tol = TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN
        bon_exact = (abs(k_plein - temoin["k_plein"]) <= tol * abs(temoin["k_plein"])
                     and abs(barre_pleine - temoin["barre_pleine"]) <= tol * abs(temoin["barre_pleine"]))
        if not bon_exact:
            raisons.append("k plein %r et barre %r, témoin %r et %r (tolérance relative %g)"
                           % (k_plein, barre_pleine, temoin["k_plein"], temoin["barre_pleine"], tol))
    return bon_ref, bon_exact, " ; ".join(raisons)


def juger_le_k_prudent(mesure, temoin):
    """Rend le jugement du k prudent et des k rééchantillonnés contre le témoin exact (relecteur neuf du tour 3, D1).

    ① RÔLE — Juger la part de la mesure que le juge EMPLOIE (k prudent) et celle qui la fait (les k rééchantillonnés),
      que le jugement du k plein ne voit pas.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` ; l'épreuve E12 de la ressemblance.
    ③ ENTRÉE — `mesure` : ce que `mesurer_le_nombre_effectif` vient de rendre (clés « procedure »,
      « k_par_reechantillonnage », « k_prudent ») · `temoin` : `lire_le_temoin_du_k_plein` (ou None).
    ④ CONDITIONS D'ENTRÉE — Les nombres de la mesure et du témoin sont des flottants.
    ⑤ SORTIE — DEUX valeurs : bon (booléen) ; la raison (vide si bon).
      [rend: 2]
    ⑥ TRAITEMENT — témoin absent → faux · un réglage de la procédure (alpha, graine, tirages, rééchantillonnages,
      longueur des blocs, tirages par rééchantillonnage) différent entre la mesure et le témoin → faux · un nombre de k
      rééchantillonnés différent → faux · sinon chaque k rééchantillonné, dans l'ordre, et le k prudent, à
      TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN près en relatif.
    ⑦ UNITÉ — Nombre d'essais ; la tolérance est une fraction.
    ⑧ POURQUOI — Le juge emploie le k PRUDENT (`compter_les_essais` : k des versions = ⌈k prudent⌉), et le seul contrôle
      du calibrage sur lui, k prudent ≥ k plein, est vrai par construction (k prudent = le plus haut de k plein et des k
      rééchantillonnés) : mesuré par le relecteur du tour 3, retirer le rééchantillonnage ou changer la longueur des blocs
      passait le calibrage. Le k prudent seul ne suffit pas non plus : il vaut le k plein quand chaque k rééchantillonné
      est plus bas (cas du 09-12-2026), et le retrait du rééchantillonnage ne le changerait pas ; d'où les k
      rééchantillonnés un par un, et le nombre de rééchantillonnages.
    ⑨ CE QUI CLOCHE — Voir `lire_le_temoin_du_k_plein` ⑨ (les k rééchantillonnés n'ont pas été mesurés entre machines).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if temoin is None:
        return False, "témoin exact absent (%s)" % CHEMIN_DU_TEMOIN_DU_K_PLEIN
    reglages = ("alpha", "graine", "tirages", "reechantillonnages", "longueur_des_blocs", "tirages_par_reechantillonnage")
    autres = ["%s %r (témoin %r)" % (c, mesure["procedure"].get(c), temoin["procedure"].get(c)) for c in reglages
              if mesure["procedure"].get(c) != temoin["procedure"].get(c)]
    if autres:
        return False, "réglages de la mesure différents de ceux du témoin : " + ", ".join(autres)
    kb, tb = list(mesure["k_par_reechantillonnage"]), list(temoin["k_par_reechantillonnage"])
    if len(kb) != len(tb):
        return False, "%d k rééchantillonnés, le témoin en a %d" % (len(kb), len(tb))
    tol = TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN
    hors = ["n°%d : %r (témoin %r)" % (i + 1, k, t) for i, (k, t) in enumerate(zip(kb, tb)) if abs(k - t) > tol * abs(t)]
    if abs(mesure["k_prudent"] - temoin["k_prudent"]) > tol * abs(temoin["k_prudent"]):
        hors.append("k prudent %r (témoin %r)" % (mesure["k_prudent"], temoin["k_prudent"]))
    if hors:
        return False, "hors de la tolérance relative %g : %s" % (tol, " ; ".join(hors))
    return True, ""


def empreinte_des_donnees_du_calibrage(ids, seances, series, chemin_de_la_table):
    """Rend l'empreinte des données d'entrée de la mesure du calibrage : séries de réglage, table des dividendes (D5).

    ① RÔLE — Dire, quand le témoin n'est pas tenu, si les DONNÉES ont changé depuis qu'il a été pris, ou si c'est le CODE.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` (écriture du témoin et message d'écart) ; l'épreuve E12 de la ressemblance.
    ③ ENTRÉE — `ids` : les versions mesurées, dans l'ordre des lignes · `seances` : les dates des colonnes · `series` :
      la matrice des gains quotidiens (une ligne par version) · `chemin_de_la_table` : le fichier de la table des
      dividendes que la moulinette lit.
    ④ CONDITIONS D'ENTRÉE — `series` a len(ids) lignes et len(seances) colonnes ; la table existe (sinon OSError).
    ⑤ SORTIE — UNE valeur : {« series_de_reglage » : sha256, « table_des_dividendes » : sha256}, en hexadécimal.
      [rend: 1]
    ⑥ TRAITEMENT — séries : sha256 du texte « séances » puis, par version, son identifiant et chaque gain écrit au
      millionième d'euro (« %.6f », zéro négatif écrit sans signe) · table : sha256 des octets du fichier.
    ⑦ UNITÉ — Euros (séries) ; empreintes sans unité.
    ⑧ POURQUOI — Relecteur neuf du tour 3 (D5) : le message du témoin ne disait pas si l'écart venait du code ou des
      données. Le k ne dépend que des séries et du code : des séries identiques désignent le code. Le millionième d'euro
      rend l'empreinte insensible à un bruit d'arithmétique très en dessous, sans cacher un dividende (des euros).
    ⑨ CE QUI CLOCHE — La table entière est empreinte : une ligne ajoutée hors de la période de réglage la change sans
      toucher aux séries ; le message le dit (`origine_de_l_ecart`), il ne conclut que sur les séries.
    ⑩ EFFET — Lit la table.
    ⑪ TERMINAISON — Rend la main ; lève OSError si la table manque.
      [sort: non]
    """
    import hashlib
    h = hashlib.sha256(("séances;" + ";".join(seances) + "\n").encode("utf-8"))
    for vid, ligne in zip(ids, series):
        texte = ";".join(("%.6f" % (float(x) + 0.0)).replace("-0.000000", "0.000000") for x in ligne)
        h.update(("%s;%s\n" % (vid, texte)).encode("utf-8"))
    with open(chemin_de_la_table, "rb") as f:
        table = hashlib.sha256(f.read()).hexdigest()
    return {"series_de_reglage": h.hexdigest(), "table_des_dividendes": table}


def origine_de_l_ecart(temoin, empreinte):
    """Rend la phrase qui dit d'où vient un écart au témoin : « DONNÉES CHANGÉES » ou « CODE » (D5).

    ① RÔLE — Orienter celui qui lit un calibrage rouge : refiger (données voulues) ou chercher la régression (code).
    ② CONTEXTE D'APPEL — `calibrer_sur_c5`, quand le témoin n'est pas tenu ; l'épreuve E12 de la ressemblance.
    ③ ENTRÉE — `temoin` : `lire_le_temoin_du_k_plein` (ou None) · `empreinte` : `empreinte_des_donnees_du_calibrage`.
    ④ CONDITIONS D'ENTRÉE — Le témoin porte « empreinte_des_donnees » (garanti par `lire_le_temoin_du_k_plein`).
    ⑤ SORTIE — UNE valeur : la phrase (« » si le témoin est absent).
      [rend: 1]
    ⑥ TRAITEMENT — séries de réglage différentes → « DONNÉES CHANGÉES », en disant si la table des dividendes a changé
      aussi ; séries identiques → « CODE », en disant si la table a changé sans effet sur les séries.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir `empreinte_des_donnees_du_calibrage` ⑧.
    ⑨ CE QUI CLOCHE — « CODE » couvre aussi l'arithmétique d'une autre machine au-delà de la tolérance (voir
      `lire_le_temoin_du_k_plein` ⑨).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if temoin is None:
        return ""
    avant = temoin["empreinte_des_donnees"]
    table = avant.get("table_des_dividendes") != empreinte["table_des_dividendes"]
    if avant.get("series_de_reglage") != empreinte["series_de_reglage"]:
        return ("DONNÉES CHANGÉES : les séries de réglage ne sont plus celles du témoin (%s) — refiger le témoin si le "
                "changement est voulu" % ("la table des dividendes a changé aussi" if table else
                                          "même table des dividendes : cours, versions ou moulinette"))
    return ("CODE : séries de réglage identiques à celles du témoin%s — l'écart vient du programme"
            % (" (la table des dividendes a changé, sans effet sur ces séries)" if table else ""))


def ecrire_le_temoin_du_k_plein(racine, mesure, empreinte):
    """Écrit le témoin exact du k plein et du k prudent (« --figer-le-temoin »), jamais à la main (R-728).

    ① RÔLE — Figer ce que l'outil rend à graine et tirages fixés, et l'empreinte des données mesurées.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` avec « --figer-le-temoin », seulement quand le k plein est bon contre la
      référence indépendante (on ne fige pas une valeur fausse).
    ③ ENTRÉE — `racine` ; `mesure` : ce que `mesurer_le_nombre_effectif` vient de rendre ; `empreinte` :
      `empreinte_des_donnees_du_calibrage` des séries mesurées.
    ④ CONDITIONS D'ENTRÉE — Le dossier de la racine est inscriptible ; le sous-dossier du témoin est créé s'il manque.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — JSON : les clés de CLES_DU_TEMOIN (graine et tirages lus dans la procédure de la mesure), le rôle,
      l'heure de Paris ; json écrit chaque flottant au bit près (repr).
    ⑦ UNITÉ — Nombre d'essais (k) ; écart réduit z (barre) ; tirages ; empreintes hexadécimales.
    ⑧ POURQUOI — R-728 : le témoin se calcule, il ne s'écrit pas à la main ; une comparaison à
      TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN près ne vaut que contre une valeur écrite au bit près par le même calcul.
    ⑨ CE QUI CLOCHE — Écrase le témoin en place : l'ancien se garde aux archives par celui qui refige.
    ⑩ EFFET — Écrit le fichier CHEMIN_DU_TEMOIN_DU_K_PLEIN sous la racine.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import json
    from zoneinfo import ZoneInfo
    chemin = os.path.join(racine, CHEMIN_DU_TEMOIN_DU_K_PLEIN)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    contenu = {"graine": mesure["procedure"]["graine"], "tirages": mesure["procedure"]["tirages"],
               "k_plein": mesure["k_plein"], "barre_pleine": mesure["barre_pleine"],
               "k_par_reechantillonnage": list(mesure["k_par_reechantillonnage"]), "k_prudent": mesure["k_prudent"],
               "procedure": mesure["procedure"], "empreinte_des_donnees": empreinte}
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(dict({"role": "Témoin EXACT de la mesure du calibrage de C5E10-OBS-V1 (2 450 versions avec opérations, "
                                "partie de réglage) — k plein, barre, chaque k rééchantillonné, k prudent, réglages de la "
                                "procédure et empreinte des données mesurées — écrit par "
                                "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py --calibrer-c5 --figer-le-temoin. Le calibrage exige, "
                                "aux mêmes réglages, un écart relatif au plus égal à TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN "
                                "sur chaque valeur (l'égalité stricte est impossible entre machines). Simulation uniquement."},
                       **contenu, ecrit_le=datetime.now(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%d_%Hh%M")),
                  f, ensure_ascii=False, indent=1)
        f.write("\n")


def lire_les_seuils(racine):
    """Rend la table des seuils de la loi telle que la porte du juge la compose : le REGISTRE, puis les seuils en attente.

    ① RÔLE — Lire le risque global (« 0,05 » de « 0,05 ÷ k ») et les deux seuils de ressemblance là où ils vivent, jamais
      dans ce code (R-728, R-743 ②).
    ② CONTEXTE D'APPEL — `compter_les_essais` et `se_ressemblent` quand l'appelant ne passe pas de table ; `main` ; les
      épreuves.
    ③ ENTRÉE — `racine` : la racine d'un dépôt (gouvernance/REGISTRE_REGLES.md et le fichier des seuils en attente).
    ④ CONDITIONS D'ENTRÉE — programmes/MODULE_JUGEMENT.py et programmes/CONTRATS_DES_FICHIERS.py sous la racine.
    ⑤ SORTIE — UNE valeur : la table {clé : {"valeur", "sens", "source"}}.
      [rend: 1]
    ⑥ TRAITEMENT — ① `MODULE_JUGEMENT.table_de_la_loi` sur le texte du REGISTRE · ② recouvrir par
      `MODULE_JUGEMENT.table_des_seuils_en_attente` — le même ordre que `JUGER_UNE_FICHE.juger_une_fiche`.
    ⑦ UNITÉ — Des textes.
    ⑧ POURQUOI — La table est composée une fois, par les fonctions du juge (R-708) ; ce programme ne relit rien à sa façon.
    ⑨ CE QUI CLOCHE — La composition « REGISTRE puis en attente » est écrite deux fois (ici et dans JUGER_UNE_FICHE) :
      deux lignes, à fusionner à l'installation de R-505 v2 au REGISTRE (étape I1), quand le fichier en attente disparaît.
    ⑩ EFFET — Lit deux fichiers ; ajoute programmes/ au chemin d'import.
    ⑪ TERMINAISON — Rend la main ; lève OSError ou ValueError si le REGISTRE manque ou si sa table est illisible.
      [sort: non]
    """
    dossier = os.path.join(racine, "programmes")
    if dossier not in sys.path:
        sys.path.insert(0, dossier)
    import MODULE_JUGEMENT as MJ
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        table = MJ.table_de_la_loi(f.read())
    table.update(MJ.table_des_seuils_en_attente(racine))
    return table


def risque_global(table):
    """Rend le risque global de la loi, le « 0,05 » de « 0,05 ÷ k », lu à la table.

    ① RÔLE — Donner le niveau de la simulation du maximum : la barre que le meilleur des essais sans valeur ne passe que
      « 0,05 » du temps (n°42, A-1070 : « au seuil 0,05 ÷ k »).
    ② CONTEXTE D'APPEL — `compter_les_essais` ; les épreuves.
    ③ ENTRÉE — `table` : le rendu de `lire_les_seuils`.
    ④ CONDITIONS D'ENTRÉE — programmes/ dans le chemin d'import (MODULE_JUGEMENT).
    ⑤ SORTIE — UNE valeur : le risque, un nombre dans ]0, 1[.
      [rend: 1]
    ⑥ TRAITEMENT — `MODULE_JUGEMENT.seuil_de_la_loi(table, "seuil_de_preuve", k=1)` : « 0,05 ÷ k » avec k = 1.
    ⑦ UNITÉ — Une probabilité.
    ⑧ POURQUOI — Le même nombre que la barre du juge, lu par la même fonction (R-708) ; la méthode de l'expert est la
      définition M_eff = log(1−α)/log(1−α_loc), avec le α du juge.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si la case est illisible ou vaut 1.
      [sort: non]
    """
    import MODULE_JUGEMENT as MJ
    alpha, raison = MJ.seuil_de_la_loi(table, "seuil_de_preuve", k=1)
    if alpha is None or not 0.0 < alpha < 1.0:
        raise ValueError("risque global illisible à la table de la loi : %s" % (raison or alpha))
    return alpha


def seuils_de_ressemblance(table):
    """Rend les deux seuils de la ressemblance pour la mise en service, lus à la table.

    ① RÔLE — Lire « corrélés à 0,5 ou plus » et « au moins une fois sur deux » (A-791) à un seul endroit.
    ② CONTEXTE D'APPEL — `se_ressemblent`, `mettre_en_service` ; les épreuves.
    ③ ENTRÉE — `table` : le rendu de `lire_les_seuils`.
    ④ CONDITIONS D'ENTRÉE — programmes/ dans le chemin d'import.
    ⑤ SORTIE — DEUX valeurs : le seuil de corrélation et le seuil de chevauchement, chacun dans ]0, 1].
      [rend: 2]
    ⑥ TRAITEMENT — `seuil_de_la_loi` pour `ressemblance_correlation_minimum` et `ressemblance_chevauchement_minimum`
      (domaine « proba », MODULE_JUGEMENT.DOMAINES_DES_CLES_DE_LA_TABLE).
    ⑦ UNITÉ — Une corrélation ; une part.
    ⑧ POURQUOI — La table de la loi v2 porte la ligne « ressemblance » en prose (« corrélation des gains quotidiens ≥
      0,5, ou même action le même jour ≥ 1 fois sur 2 ») : les deux nombres vivent, en attendant l'installation de la loi
      au REGISTRE (I1), dans donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv, comme la PBO du lot L3.
    ⑨ CE QUI CLOCHE — Aucune référence de strictesse : un seuil RELEVÉ (0,7) passerait et laisserait entrer des doublons
      (collège, §3, lecture 2) ; à ajouter avec la loi (REFERENCES_DE_STRICTESSE de MODULE_JUGEMENT).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si une case est illisible.
      [sort: non]
    """
    import MODULE_JUGEMENT as MJ
    rendu = []
    for cle in ("ressemblance_correlation_minimum", "ressemblance_chevauchement_minimum"):
        s, raison = MJ.seuil_de_la_loi(table, cle)
        if s is None:
            raise ValueError("seuil de ressemblance illisible : %s" % raison)
        rendu.append(s)
    return rendu[0], rendu[1]


def _matrice(series):
    """Rend les séries quotidiennes en matrice numpy, une ligne par version, après contrôle.

    ① RÔLE — Refuser une entrée qui fausserait la corrélation sans le dire (R-734).
    ② CONTEXTE D'APPEL — `mesurer_le_nombre_effectif`, `empreinte_des_series`.
    ③ ENTRÉE — `series` : une liste de listes ou un tableau numpy, n lignes × T séances, alignées sur le même calendrier.
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : le tableau float64 (n, T).
      [rend: 1]
    ⑥ TRAITEMENT — conversion ; refus si la forme n'est pas 2 dimensions, si n < 1 ou T < 2, si une valeur n'est pas finie.
    ⑦ UNITÉ — Celle des séries.
    ⑧ POURQUOI — Une valeur manquante (NaN) rendrait toute la matrice NaN, et la barre avec elle.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError.
      [sort: non]
    """
    import numpy as np
    X = np.asarray(series, dtype=np.float64)
    if X.ndim != 2 or X.shape[0] < 1 or X.shape[1] < 2:
        raise ValueError("séries : il faut n ≥ 1 lignes de T ≥ 2 séances, reçu la forme %r" % (X.shape,))
    if not np.isfinite(X).all():
        raise ValueError("séries : %d valeur(s) non finie(s)" % int((~np.isfinite(X)).sum()))
    return X


def empreinte_des_series(series):
    """Rend l'empreinte des séries mesurées, pour prouver plus tard sur QUOI k a été fixé.

    ① RÔLE — « Fixée avant chaque jugement » (A-772) : l'empreinte relie le k écrit au verdict aux séries exactes.
    ② CONTEXTE D'APPEL — `compter_les_essais`.
    ③ ENTRÉE — `series` : comme `_matrice`.
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : « sha256:<64 caractères> ».
      [rend: 1]
    ⑥ TRAITEMENT — sha256 de la forme puis des octets float64 petit-boutistes, ligne par ligne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une empreinte ne dépend ni de la machine ni de l'ordre des octets.
    ⑨ CE QUI CLOCHE — L'ordre des lignes compte : deux appelants qui rangent les versions autrement ont deux empreintes ;
      le k, lui, ne change pas DEPUIS le lot I1FIX3 (29-11-2026, W2c-1) : le signe de chaque vecteur propre est fixé
      (`_racine_de_la_correlation`), et un ordre permuté redonne le même k aux arrondis près (épreuve E2g) ; avant,
      Cowork mesurait 20,04 contre 19,98 pour les mêmes séries permutées.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (par `_matrice`).
      [sort: non]
    """
    import numpy as np
    X = _matrice(series)
    h = hashlib.sha256(("%d,%d;" % X.shape).encode())
    h.update(np.ascontiguousarray(X, dtype="<f8").tobytes())
    return "sha256:" + h.hexdigest()


def _racine_de_la_correlation(X):
    """Rend A tel que A Aᵀ soit la matrice de corrélation de Pearson des lignes de X, construite comme l'expert.

    ① RÔLE — Fabriquer des tirages gaussiens qui ont EXACTEMENT la corrélation mesurée (expert, §3 ④).
    ② CONTEXTE D'APPEL — `mesurer_le_nombre_effectif`.
    ③ ENTRÉE — `X` : n × T, aucune ligne constante.
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : A, n × n.
      [rend: 1]
    ⑥ TRAITEMENT — ① R = `numpy.corrcoef(X)` · ② valeurs et vecteurs propres (`numpy.linalg.eigh`) · ②bis le SIGNE de
      chaque vecteur propre fixé : sa composante de plus grande valeur absolue (la première en cas d'égalité) est rendue
      positive (lot I1FIX3, W2c-1) · ③ valeurs négatives (arrondis) ramenées à 0 · ④ A = V × √w — les gestes de
      mesurer_k_effectif.py, dans cet ordre, plus ②bis.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — À l'identique de l'expert : sur la machine du Chat, le 27-11-2026, cette construction redonne
      EXACTEMENT sa barre (3,434) et son k (168,0) avec sa graine ; une autre construction de même loi (C g, C les lignes
      centrées réduites, essayée ce jour) donnait 152 avec la même graine et 154 à 169 avec d'autres — le bruit de
      simulation, pas une erreur.
    ⑨ CE QUI CLOCHE — Jusqu'au lot I1FIX3 (29-11-2026, défaut W2c-1 de Cowork), le signe d'un vecteur propre était
      laissé à la bibliothèque de calcul (LAPACK) : sur une autre machine, ou les versions rangées autrement, la même
      graine donnait d'autres tirages, donc un k différent dans le bruit de simulation (A-772 exige une mesure
      « déterministe »). Le signe est désormais fixé (②bis) : le k ne dépend plus ni de l'ordre des versions ni du
      signe choisi par LAPACK ; il reste les arrondis du calcul en flottants (de l'ordre de 1e-12 sur w et V) et les
      valeurs propres MULTIPLES, dont la base n'est pas unique (non rencontrées sur nos séries, non éprouvées). Ce
      geste s'écarte de l'expert et de REFK (signes de LAPACK) : les tirages diffèrent, dans le bruit de simulation,
      que la tolérance de ±5 % couvre (bruit mesuré sous 5 % à 200 000 tirages, REFK/bruit_200000.txt).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    w, V = np.linalg.eigh(np.corrcoef(X))
    # W2c-1 (lot I1FIX3) : un signe par vecteur propre, indépendant de LAPACK et de l'ordre des lignes
    V = V * np.where(V[np.argmax(np.abs(V), axis=0), np.arange(V.shape[1])] < 0, -1.0, 1.0)
    return V * np.sqrt(np.clip(w, 0.0, None))


def _barre_du_maximum(A, rng, tirages, alpha):
    """Rend la barre que le maximum de statistiques corrélées (sans aucune valeur) ne dépasse qu'avec la probabilité alpha.

    ① RÔLE — Le cœur de la méthode de l'expert (`barre_du_max`, mesurer_k_effectif.py).
    ② CONTEXTE D'APPEL — `mesurer_le_nombre_effectif`.
    ③ ENTRÉE — `A` : la racine de la corrélation (`_racine_de_la_correlation`) · `rng` : un générateur numpy · `tirages` : un multiple de
      TIRAGES_PAR_LOT · `alpha` : le risque global.
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : la barre (un nombre de la loi normale centrée réduite).
      [rend: 1]
    ⑥ TRAITEMENT — par lots de TIRAGES_PAR_LOT : z = A × (gaussiennes indépendantes, une par colonne de A), maximum par tirage (test
      unilatéral) ; puis le quantile 1 − alpha des maxima.
    ⑦ UNITÉ — Écarts-types.
    ⑧ POURQUOI — Les lots bornent la mémoire (n × 2 000 nombres à la fois) et gardent l'ordre des tirages de l'expert.
      Le quantile est pris à 1 − alpha : 0,95 pour alpha = 0,05 (1,0 − 0,05 == 0,95 en flottants, vérifié).
    ⑨ CE QUI CLOCHE — L'hypothèse gaussienne : la contre-expertise du 14-11 mesure qu'elle SOUS-estime la barre par
      rapport au rééchantillonnage stationnaire (k presque doublé sur la famille jugeable) — sens anti-prudent, consigné.
    ⑩ EFFET — Fait avancer `rng`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    if tirages % TIRAGES_PAR_LOT:
        raise ValueError("tirages = %r : il faut un multiple de %d" % (tirages, TIRAGES_PAR_LOT))
    maxima = [(A @ rng.standard_normal((A.shape[1], TIRAGES_PAR_LOT))).max(axis=0)
              for _ in range(tirages // TIRAGES_PAR_LOT)]
    return float(np.quantile(np.concatenate(maxima), 1.0 - alpha))


def k_de_la_barre(barre, alpha):
    """Rend le nombre de versions INDÉPENDANTES dont la barre, au même risque global, serait celle-ci.

    ① RÔLE — Convertir une barre en nombre d'essais : k = alpha ÷ (1 − Φ(barre)) (expert, §3 ④ ; c'est la barre de
      Bonferroni du juge, « 0,05 ÷ k », lue à l'envers).
    ② CONTEXTE D'APPEL — `mesurer_le_nombre_effectif` ; les épreuves.
    ③ ENTRÉE — `barre` : un nombre · `alpha` : le risque global.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : k (un nombre réel, non arrondi).
      [rend: 1]
    ⑥ TRAITEMENT — `statistics.NormalDist().cdf`.
    ⑦ UNITÉ — Des essais.
    ⑧ POURQUOI — Φ⁻¹(1 − 0,05/k) est la barre du juge pour k essais indépendants ; inverser donne le k qui a la même barre.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ZeroDivisionError si la barre est hors de portée des flottants (> 38).
      [sort: non]
    """
    return alpha / (1.0 - NormalDist().cdf(barre))


def mesurer_le_nombre_effectif(series, alpha, graine=GRAINE, tirages=TIRAGES, reechantillonnages=REECHANTILLONNAGES,
                               longueur_des_blocs=LONGUEUR_DES_BLOCS,
                               tirages_par_reechantillonnage=TIRAGES_PAR_REECHANTILLONNAGE):
    """Mesure le nombre effectif d'essais de n versions par la simulation du maximum, calcul plein et rééchantillonné.

    ① RÔLE — La mesure de l'expert du 14-11-2026 (§3 ④ et son incertitude), geste pour geste (mesurer_k_effectif.py).
    ② CONTEXTE D'APPEL — `compter_les_essais` ; le calibrage ; les épreuves.
    ③ ENTRÉE — `series` : n versions × T séances de gains quotidiens, alignés · `alpha` : le risque global (lu à la loi
      par `risque_global`) · `graine`, `tirages`, `reechantillonnages`, `longueur_des_blocs`,
      `tirages_par_reechantillonnage` : les réglages de la procédure, par défaut ceux de l'expert.
    ④ CONDITIONS D'ENTRÉE — numpy ; aucune version sans aucun gain non nul (écart-type nul) : refusée, nommée par son
      rang ; T > longueur_des_blocs.
    ⑤ SORTIE — UNE valeur : un dictionnaire — n_versions, n_seances, barre_pleine, k_plein, k_par_reechantillonnage
      (liste), k_prudent (le plus haut de k_plein et des k rééchantillonnés, non arrondi), procedure (les réglages).
      [rend: 1]
    ⑥ TRAITEMENT — ① n = 1 : k = 1, sans tirage · ② racine de la corrélation de Pearson des lignes · ③ barre du
      maximum, TIRAGES tirages, puis k · ④ REECHANTILLONNAGES fois : T ÷ longueur_des_blocs blocs de séances
      consécutives tirés au hasard (début dans [0, T − longueur_des_blocs[), versions devenues muettes dans l'échantillon
      écartées, racine recalculée, barre sur tirages_par_reechantillonnage, k · ⑤ le plus prudent = le plus haut
      (loi, « À PRÉCISER », point ⑨). UN SEUL générateur, graine fixe, consommé dans cet ordre (celui de l'expert).
    ⑦ UNITÉ — Des essais (nombres réels).
    ⑧ POURQUOI — Le rééchantillonnage dit l'incertitude de la corrélation estimée sur T séances ; « prendre la valeur
      prudente (la plus haute du rééchantillonnage et du calcul plein : 168 aujourd'hui) » (expert, §4 point 2).
    ⑨ CE QUI CLOCHE — ① k peut dépasser n par le seul bruit de simulation quand les versions sont presque
      indépendantes : c'est `compter_les_essais` qui le borne à n. ② Les versions muettes dans un échantillon en sont
      écartées (choix de l'expert, gardé) : elles font baisser ce k-là. ③ Le temps croît comme n² × tirages : l'expert
      écrivait 7 s pour le calcul plein de 2 695 versions ; sur la machine du Chat, 12 s pour le calcul plein, et le
      rééchantillonnage en plus (durées dans la note de livraison) — au-delà de 2 minutes avec le jeu des versions.
    ⑩ EFFET — Aucun (le générateur est local).
    ⑪ TERMINAISON — Rend la main ; lève ValueError.
      [sort: non]
    """
    import numpy as np
    X = _matrice(series)
    n, T = X.shape
    procedure = {"methode": "simulation du maximum (expert du 14-11-2026), plus haut du calcul plein et du "
                            "rééchantillonnage par blocs", "alpha": alpha, "graine": graine, "tirages": tirages,
                 "reechantillonnages": reechantillonnages, "longueur_des_blocs": longueur_des_blocs,
                 "tirages_par_reechantillonnage": tirages_par_reechantillonnage}
    muettes = [i for i in range(n) if not X[i].std() > 0]
    if muettes:
        raise ValueError("%d version(s) sans aucun gain non nul (rangs %s) : leur corrélation n'existe pas"
                         % (len(muettes), muettes[:10]))
    if n == 1:
        return {"n_versions": 1, "n_seances": T, "barre_pleine": None, "k_plein": 1.0, "k_par_reechantillonnage": [],
                "k_prudent": 1.0, "procedure": procedure}
    if T <= longueur_des_blocs:
        raise ValueError("T = %d séances : il en faut plus que la longueur des blocs (%d)" % (T, longueur_des_blocs))
    rng = np.random.default_rng(graine)
    barre = _barre_du_maximum(_racine_de_la_correlation(X), rng, tirages, alpha)
    k_plein = k_de_la_barre(barre, alpha)
    k_blocs = []
    for _ in range(reechantillonnages):
        debuts = rng.integers(0, T - longueur_des_blocs, size=T // longueur_des_blocs)
        colonnes = np.concatenate([np.arange(s, s + longueur_des_blocs) for s in debuts])
        Xb = X[:, colonnes]
        actives = Xb.std(axis=1) > 0
        if actives.sum() < 2:
            k_blocs.append(float(actives.sum()))
            continue
        k_blocs.append(k_de_la_barre(_barre_du_maximum(_racine_de_la_correlation(Xb[actives]), rng,
                                                        tirages_par_reechantillonnage, alpha), alpha))
    return {"n_versions": n, "n_seances": T, "barre_pleine": barre, "k_plein": k_plein,
            "k_par_reechantillonnage": k_blocs, "k_prudent": max([k_plein] + k_blocs), "procedure": procedure}


def strategies_deja_jugees(racine, avant, entrees=None, meme_envoi=None):
    """Compte les stratégies déjà RÉELLEMENT jugées, d'après le journal des jugements (le registre des essais), hors du même envoi.

    ① RÔLE — La seconde moitié de k : « et les autres stratégies déjà RÉELLEMENT jugées ; pas les lignes du registre
      jamais jugées » (A-1082) ; « rejuger crée un nouveau verdict daté […] et il compte dans k » (loi, « À PRÉCISER »,
      point ⑩). A-1082, À FAIRE : « compter k par programme à partir du journal des jugements, jamais à la main » ; le
      journal des jugements est le registre des essais, où `JUGER_UNE_FICHE.juger_une_fiche` inscrit le résultat de
      chaque regard (lot I1FIX2, 28-11-2026 : le dossier verdicts/ lu jusque-là n'a aucun écrivain — défaut D1 du
      relecteur neuf de I1FIX).
    ② CONTEXTE D'APPEL — `compter_les_essais` ; les épreuves (avec `entrees`).
    ③ ENTRÉE — `racine` : la racine du dépôt · `avant` : l'instant du jugement, un TEXTE ISO avec fuseau,
      AAAA-MM-JJTHH:MM:SS+01:00 · `entrees` : les entrées du registre déjà lues ({nom : entrée}), ou None pour les lire
      par `TENIR_LE_REGISTRE_DES_ESSAIS.lire_le_registre(racine)` · `meme_envoi` (lot M1FUS3, 03-12-2026 ; RESTREINT
      au lot M1FUS6) : None, ou le NOM du préenregistrement EN COURS (le reçu du regard qui se juge, 16 caractères ;
      exemple de la répétition générale : le reçu de l'envoi [RG-MERE-E01-0001, RG-MERE-E01-0002]).
    ④ CONDITIONS D'ENTRÉE — Les entrées suivent les contrats ENTREE_PREENREGISTREMENT et ENTREE_RESULTAT ; un
      jugement est une entrée RESULTAT dont le `resultat` porte les clés de `CONTRATS_DES_FICHIERS.RESULTAT_D_UN_JUGEMENT`.
    ⑤ SORTIE — DEUX valeurs : le nombre de jugements comptés, et la liste des (fiche_id, horodatage_paris) comptés
      (les jugements écartés comme « même envoi » n'y sont pas).
      [rend: 2]
    ⑥ TRAITEMENT — ① `avant` : texte ISO avec fuseau, sinon refus · ② lire le registre si `entrees` est None ; un
      défaut du registre → refus · ③ pour chaque entrée RESULTAT : `resultat` absent (échec du calcul) ou sans les clés
      d'un jugement (un calcul du juge sans verdict) → ignorée · ④ un verdict hors de MOTS_DU_VERDICT → refus ·
      ⑤ comptée si son `horodatage_paris` ≤ `avant` et si le verdict n'est pas « NON JUGEABLE » ; la fiche est lue au
      préenregistrement qu'elle ferme · ⑥ `meme_envoi` donné : le jugement qui FERME ce préenregistrement (son champ
      `preenregistrement` est ce nom) n'est pas compté — c'est le regard en cours, déjà dans k des versions ; TOUT
      autre jugement compte, celui d'une sœur de la même marque sous un autre reçu compris (lot M1FUS6).
    ⑦ UNITÉ — Des jugements.
    ⑧ POURQUOI — « NON JUGEABLE » dit qu'il manquait un champ de la déclaration : rien n'a été jugé (contrôle ① de la
      version 1). Chaque jugement compte UN, même pour une stratégie à plusieurs versions : la loi compte « les autres
      stratégies ». « ≤ » et non « < » : le registre est lu au moment du jugement, donc toute entrée qu'il porte a été
      écrite avant ; deux jugements dans la même seconde ne doivent pas se manquer. Un registre abîmé refuse au lieu de
      rendre 0, comme `TENIR_LE_REGISTRE_DES_ESSAIS.nombre_d_essais` (R-734) : un jugement perdu sous-compterait k et
      élargirait la barre 0,05 ÷ k.
      LE MÊME ENVOI (⑥, défaut « 5a » de l'essai M1-FUSION2, 03-12-2026) : R-505 v2, étape 5, « le juge les regarde UNE
      SEULE FOIS sur les 30 % » — toutes les versions envoyées par une même moulinette forment UN envoi, compté UNE fois
      par k des versions (`compter_les_essais`, sur les séries de toutes ses versions). Sans ⑥, la version jugée en
      premier devenait une « autre stratégie jugée » pour la suivante : k = 2 puis 3 dans la répétition générale, pour
      le même envoi — k dépendait de l'ORDRE des jugements, et une même version comptait deux fois.
      LA RESTRICTION (lot M1FUS6, bloquant B1 (c) du superviseur R-759 du 03-12-2026, décision du Chat par délégation,
      A-1160, A-1184, 10h25 : « RESTREINDRE l'exclusion 5a au seul reçu de l'envoi en cours. Ne la retire pas ») :
      depuis le lot M1FUS4, toutes les versions d'une marque se jugent sous UN reçu ; un jugement d'une sœur sous un
      AUTRE reçu est un autre regard, et l'écarter retirait de k un jugement réel (attaque A6 : k 2, autres 0, après
      un jugement solitaire de la sœur).
    ⑨ CE QUI CLOCHE — ⓪ AUJOURD'HUI, ⑥ N'ÉCARTE RIEN : `JUGER_UNE_FICHE` compte k AVANT d'inscrire le résultat de son
      reçu ; ⑥ garde seulement qu'un résultat du reçu en cours, s'il existait, ne se compte pas lui-même. ① Ces lectures (NON JUGEABLE exclu ; un jugement = 1 quelles que soient ses versions ; le jugement
      d'une même fiche, rejugée, compte aussi) sont des choix du lot, signalés dans la note : la loi ne les dit pas mot à
      mot. ② Le registre est lu au dépôt distant (`lire_le_registre`, un fetch) : un dépôt distant illisible rend k
      INCONNU (refus), jamais 0. ③ Le contrat ENTREE_ESSAI_COMMUNS disait de `horodatage_paris` « n'ordonne rien » : il
      ordonne désormais ce compte (contrat mis à jour au même geste).
    ⑩ EFFET — Lit le registre des essais (réseau : fetch) quand `entrees` est None.
    ⑪ TERMINAISON — Rend la main ; lève ValueError pour un instant, un registre ou un verdict illisible ; git peut ne
      pas revenir (celui de `lire_le_registre`).
      [sort: non]
    """
    dossier = os.path.join(racine, "programmes")
    if dossier not in sys.path:
        sys.path.insert(0, dossier)
    import CONTRATS_DES_FICHIERS as CT
    if not isinstance(avant, str):
        raise ValueError("instant du jugement : un texte ISO avec fuseau est attendu, pas %s" % type(avant).__name__)
    limite = datetime.fromisoformat(avant)
    if limite.tzinfo is None:
        raise ValueError("instant du jugement sans fuseau : %r" % (avant,))
    if entrees is None:
        import TENIR_LE_REGISTRE_DES_ESSAIS as TR
        entrees, defauts = TR.lire_le_registre(racine)
        if defauts:
            raise ValueError("registre des essais abîmé : %s" % defauts[0])
    comptes = []
    for nom in sorted(entrees):
        e = entrees[nom]
        if e.get("nature") != "RESULTAT":
            continue
        res = e.get("resultat")
        if not isinstance(res, dict) or any(c not in res for c in CT.RESULTAT_D_UN_JUGEMENT):
            continue
        if res["verdict"] not in CT.MOTS_DU_VERDICT:
            raise ValueError("jugement %s : mot %r hors de MOTS_DU_VERDICT" % (nom, res["verdict"]))
        d = datetime.fromisoformat(e["horodatage_paris"])
        if d.tzinfo is None:
            raise ValueError("jugement %s : horodatage sans fuseau %r" % (nom, e["horodatage_paris"]))
        if d <= limite and res["verdict"] != "NON JUGEABLE":
            fiche = (entrees.get(e.get("preenregistrement")) or {}).get("fiche_id", "")
            # ⑥ LE REGARD EN COURS : déjà compté dans k des versions (R-505 v2, étape 5, « une seule fois »)
            if meme_envoi is not None and e.get("preenregistrement") == meme_envoi:
                continue
            comptes.append((fiche, e["horodatage_paris"]))
    return len(comptes), comptes


def compter_les_essais(series_des_versions_envoyees, racine, avant, table=None, entrees_du_registre=None,
                       meme_envoi=None, **procedure):
    """Rend k, le nombre d'essais du juge, fixé AVANT le jugement : versions envoyées regroupées par ressemblance + autres.

    ① RÔLE — La valeur de k que le contrôle 1 de l'étape 5 (Sharpe dégonflé, N = k) et la barre 0,05 ÷ k emploient
      (A-1082, A-772, A-774 ; loi, table des seuils, ligne « k »).
    ② CONTEXTE D'APPEL — Destiné au juge, juste avant le regard unique sur les 30 % ; aucun appelant au 27-11-2026.
    ③ ENTRÉE — `series_des_versions_envoyees` : les gains quotidiens de CHAQUE version envoyée au juge, mesurés sur les
      70 % (expert, §4 point 3), une ligne par version · `racine` · `avant` : l'instant du jugement, texte ISO avec fuseau ·
      `table` : la table des seuils, ou None pour `lire_les_seuils(racine)` · `entrees_du_registre` : les entrées du
      registre des essais déjà lues, ou None pour les lire (voir `strategies_deja_jugees`) · `meme_envoi` : None, ou
      le nom du préenregistrement en cours, passé à `strategies_deja_jugees` (lot M1FUS3, restreint au lot M1FUS6) · `procedure` : les réglages
      de `mesurer_le_nombre_effectif`, par défaut ceux de l'expert.
    ④ CONDITIONS D'ENTRÉE — Celles de `mesurer_le_nombre_effectif` et de `strategies_deja_jugees`.
    ⑤ SORTIE — UNE valeur : un dictionnaire — k (entier ≥ 1), k_des_versions (entier), autres_strategies_jugees
      (entier), verdicts_comptes, mesure (le rendu de `mesurer_le_nombre_effectif`), empreinte_des_series, avant.
      [rend: 1]
    ⑥ TRAITEMENT — ① alpha lu à la loi · ② mesure · ③ k_des_versions = ⌈k_prudent⌉, borné à n (une version ne vaut
      jamais plus d'un essai) · ④ + les jugements déjà inscrits au registre des essais, hors du même envoi
      (`meme_envoi`) · ⑤ l'empreinte des séries.
    ⑦ UNITÉ — Des essais.
    ⑧ POURQUOI — Arrondi vers le HAUT : la valeur la plus prudente (A-772) ; le Sharpe dégonflé exige un entier
      (programmes/MODULE_SHARPE_DEGONFLE.py). Borne à n : au-delà, c'est le bruit de simulation (⑨ ① de la mesure).
    ⑨ CE QUI CLOCHE — ① Les autres stratégies s'ajoutent une par une, en Bonferroni : la contre-expertise mesure que
      « 168 + 69 » dépasse un peu le risque visé (0,0517 pour 0,05), la loi l'additionne pourtant (« plus les autres
      stratégies ») ; signalé. ② Ce dictionnaire n'est écrit nulle part : le verdict (contrat VERDICT, champ « k ») doit
      le porter — K_DU_VERDICT décrit encore le compte de la version 1 (lignes du registre), à revoir par le lot du juge.
    ⑩ EFFET — Lit des fichiers (seuils) et le registre des essais (réseau).
    ⑪ TERMINAISON — Rend la main ; lève ValueError ; git peut ne pas revenir (`strategies_deja_jugees`).
      [sort: non]
    """
    if table is None:
        table = lire_les_seuils(racine)
    alpha = risque_global(table)
    mesure = mesurer_le_nombre_effectif(series_des_versions_envoyees, alpha, **procedure)
    k_versions = min(int(math.ceil(mesure["k_prudent"] - 1e-9)), mesure["n_versions"])
    k_versions = max(k_versions, 1)
    autres, comptes = strategies_deja_jugees(racine, avant, entrees_du_registre, meme_envoi=meme_envoi)
    return {"k": k_versions + autres, "k_des_versions": k_versions, "autres_strategies_jugees": autres,
            "verdicts_comptes": comptes, "mesure": mesure,
            "empreinte_des_series": empreinte_des_series(series_des_versions_envoyees), "avant": avant}


def lire_les_series_par_version(chemin, frontiere=None):
    """Lit un fichier de séries quotidiennes au format du contrat et rend {version : {date : gain}}, ou None et la raison.

    ① RÔLE — LA lecture unique (R-708) d'un FICHIER au format SERIE_D_UNE_VERSION_ENVOYEE, à côté des résultats de la
      moulinette (`calibrer_sur_c5`) ou d'une tranche (`JOUER_LES_VERSIONS.assembler`) — lot SERIESK, 28-11-2026. Le
      chemin du juge porte, depuis A-1294 (05-12-2026), un relevé de morceaux lu par `lire_les_series_d_un_envoi` ; les
      deux lecteurs partagent l'analyse, `_lire_les_lignes`.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` ; `JOUER_LES_VERSIONS.assembler` ; les épreuves. (Le juge lit, depuis
      A-1294, par `lire_les_series_d_un_envoi`, qui passe par la MÊME boucle, `_lire_les_lignes`.)
    ③ ENTRÉE — `chemin` : le fichier · `frontiere` : la frontière 70/30 (AAAA-MM-JJ) ou None.
    ④ CONDITIONS D'ENTRÉE — Le fichier, s'il existe, a l'en-tête du contrat ; dates AAAA-MM-JJ ; gains en euros, finis.
    ⑤ SORTIE — DEUX valeurs : ({id_version : {date : gain}} ; None si le fichier manque, est illisible, porte une date
      en double pour une version ou, `frontiere` donnée, une date à la frontière ou après) et la raison (vide si tout
      est lu).
      [rend: 2]
    ⑥ TRAITEMENT — ① absent → (None, raison) · ② en-tête confronté au contrat · ③ chaque ligne : gain fini, date non
      répétée pour la version, date avant la frontière si elle est donnée.
    ⑦ UNITÉ — Euros par séance.
    ⑧ POURQUOI — k se mesure sur les 70 % (expert, §4 point 3 ; R-505 v2, étape 3) : une date des 30 % dans les séries
      est refusée ici dès que l'appelant connaît la frontière, jamais seulement supposée absente.
    ⑨ CE QUI CLOCHE — Sans `frontiere` (le juge, `k_du_juge`, ne la passe pas au 28-11-2026), la garantie des 70 %
      repose sur l'écrivain (`JOUER_LES_VERSIONS.series_des_versions`, qui refuse).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; ne lève pas sur un fichier mal formé.
      [sort: non]
    """
    if not os.path.isfile(chemin):
        return None, ("séries des versions envoyées au juge absentes (%s) : k par ressemblance (A-1082) incalculable"
                      % chemin)
    try:
        with open(chemin, encoding="utf-8", newline="") as f:
            return _lire_les_lignes(f, frontiere)
    except (OSError, ValueError, KeyError, TypeError) as ex:
        return None, "séries illisibles : %s: %s" % (type(ex).__name__, ex)


def _lire_les_lignes(texte, frontiere):
    """Analyse un texte de séries quotidiennes au format du contrat ; rend {version : {date : gain}}, ou None et la raison.

    ① RÔLE — LA boucle d'analyse des séries (R-708), extraite le 05-12-2026 (A-1294) de `lire_les_series_par_version`
      pour que le fichier unique et le flux des morceaux passent par les MÊMES lignes de code : mêmes octets lus, mêmes
      chiffres rendus.
    ② CONTEXTE D'APPEL — `lire_les_series_par_version` (un fichier ouvert) ; `lire_les_series_d_un_envoi` (le flux des
      morceaux, décodé par io.TextIOWrapper).
    ③ ENTRÉE — `texte` : un itérable de lignes de texte, ouvert en utf-8 avec newline="" (exemple : le fichier
      `e2/RESULTATS_IND-001-RETEST_E01_SERIES_QUOTIDIENNES.csv` ouvert, ou le flux de ses 18 morceaux) · `frontiere` :
      la frontière 70/30 (AAAA-MM-JJ) ou None.
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_les_series_par_version`.
    ⑤ SORTIE — DEUX valeurs : ({id_version : {date : gain}} ou None) et la raison (vide si tout est lu).
      [rend: 2]
    ⑥ TRAITEMENT — ① en-tête confronté au contrat · ② chaque ligne : gain fini, date avant la frontière si elle est
      donnée, date non répétée pour la version · ③ une erreur de lecture (OSError, ValueError, KeyError, TypeError) →
      (None, « séries illisibles : … »).
    ⑦ UNITÉ — Euros par séance.
    ⑧ POURQUOI — Voir `lire_les_series_par_version` ; l'extraction est la condition de l'égalité exigée par le
      superviseur R-759 du 05-12-2026 (« le même analyseur lit les mêmes octets »).
    ⑨ CE QUI CLOCHE — Un refus rend la main AVANT la fin du texte : l'appelant d'un flux doit le vider lui-même s'il veut
      vérifier les empreintes (`lire_les_series_d_un_envoi` le fait).
    ⑩ EFFET — Lit l'itérable.
    ⑪ TERMINAISON — Rend la main ; ne lève pas sur un texte mal formé.
      [sort: non]
    """
    import csv
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
    import CONTRATS_DES_FICHIERS as CT
    par_version = {}
    try:
        r = csv.DictReader(texte)
        if list(r.fieldnames or []) != list(CT.SERIE_D_UNE_VERSION_ENVOYEE):
            return None, "en-tête %r, contrat %r" % (r.fieldnames, list(CT.SERIE_D_UNE_VERSION_ENVOYEE))
        for ligne in r:
            g = float(ligne["gain_eur"])
            if not math.isfinite(g):
                return None, "gain non fini pour %s le %s" % (ligne["id_version"], ligne["date"])
            if frontiere is not None and ligne["date"] >= frontiere:
                return None, ("%s le %s : séance à la frontière 70/30 (%s) ou après — k se mesure sur les 70 %% "
                              "seulement" % (ligne["id_version"], ligne["date"], frontiere))
            d = par_version.setdefault(ligne["id_version"], {})
            if ligne["date"] in d:
                return None, "date en double pour %s : %s" % (ligne["id_version"], ligne["date"])
            d[ligne["date"]] = g
    except (OSError, ValueError, KeyError, TypeError) as ex:
        return None, "séries illisibles : %s: %s" % (type(ex).__name__, ex)
    return par_version, ""


def morceaux_temoignes(ch):
    """Rend les morceaux de séries qu'une chaîne TÉMOIGNE à son journal : [(k, fichier relatif à la chaîne)], ou None.

    ① RÔLE — Dire, d'après le journal de la chaîne et lui seul, quels morceaux de séries existent et dans quel ordre
      (A-1294 ; superviseur R-759 du 05-12-2026, §1 points 1, 5 ② et 6 « n ancré au journal »). Écrit UNE fois (R-708)
      pour l'écrivain du relevé, PREPARER_J1PREP et la porte du juge.
    ② CONTEXTE D'APPEL — `releve_des_morceaux` (donc `ecrire_le_releve_des_morceaux`) ; `PREPARER_J1PREP.preparer` ;
      `JUGER_UNE_FICHE._morceaux_de_l_envoi` (④bis de `_refus_de_l_envoi`).
    ③ ENTRÉE — `ch` : le dossier de la chaîne (exemple réel : `<racine>/CHAINE_IND-001-RETEST_E01`).
    ④ CONDITIONS D'ENTRÉE — Le journal de la chaîne (`VERIFIER_LA_CHAINE.JOURNAL`) se lit.
    ⑤ SORTIE — DEUX valeurs : la liste [(k, fichier)] dans l'ordre de k entier, k = 0 … n − 1, `fichier` en
      séparateurs « / » (exemple : (0, « e2/tranche_0_SERIES_QUOTIDIENNES.csv »)) — ou None ; et la raison (vide si lue).
      [rend: 2]
    ⑥ TRAITEMENT — ① les témoins du journal (`VERIFIER_LA_CHAINE.temoins`, la dernière ligne d'une étape fait foi) ·
      ② chaque étape « 2-tranche-<k> » : k écrit en chiffres décimaux sans zéro de tête, sinon refus · ③ aucune →
      refus · ④ les k doivent être EXACTEMENT 0 … n − 1, n = le nombre de témoins · ⑤ pour chaque k,
      `CONTRATS_DES_FICHIERS.chemin_des_series_a_cote` du fichier témoigné.
    ⑦ UNITÉ — Des morceaux.
    ⑧ POURQUOI — Piège P-C du superviseur : une version sans ligne compte comme série PLATE ; un morceau oublié ferait
      passer ses quelque 175 versions pour plates, sans alerte. Le nombre de morceaux se lit donc à ce que la chaîne
      PROUVE (son journal), jamais à ce que dit le relevé seul.
    ⑨ CE QUI CLOCHE — ① Le journal ne témoigne pas les SÉRIES, seulement les tranches (superviseur §4 5e) : le lien
      « tranche k → ses séries » est le nom calculé, et les octets des séries sont fixés par le relevé. ② Une tranche
      relancée a deux lignes au journal : la dernière fait foi (comme `temoins`).
    ⑩ EFFET — Lit le journal.
    ⑪ TERMINAISON — Rend la main ; ne lève pas.
      [sort: non]
    """
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import CONTRATS_DES_FICHIERS as CT
    import VERIFIER_LA_CHAINE as VC
    try:
        t = VC.temoins(ch)
    except VC.Impossible as e:
        return None, "journal de la chaîne illisible : %s" % e
    pref = "2-tranche-"
    par_k = {}
    for etape, (fichier, _h) in t.items():
        if not etape.startswith(pref):
            continue
        rang = etape[len(pref):]
        if not (rang.isdigit() and rang.isascii() and str(int(rang)) == rang):
            return None, "témoin %r au journal : le rang de la tranche n'est pas un entier écrit sans zéro de tête" % etape
        par_k[int(rang)] = fichier
    if not par_k:
        return None, "aucune tranche témoignée « 2-tranche-<k> » au journal de %s" % os.path.basename(ch)
    n = len(par_k)
    if sorted(par_k) != list(range(n)):
        return None, "tranches témoignées aux rangs %s : il faut exactement 0 à %d" % (sorted(par_k), n - 1)
    return [(k, CT.chemin_des_series_a_cote(par_k[k]).replace(os.sep, "/")) for k in range(n)], ""


class _FluxDesMorceaux(io.RawIOBase):
    """Le flux « en-tête du morceau 0 + corps des morceaux dans l'ordre donné », haché au passage.

    ① RÔLE — Faire lire n morceaux comme UN fichier (A-1294 ; superviseur §1 point 6 f) : l'analyseur reçoit exactement
      les octets de l'assemblé, et chaque morceau ainsi que le flux entier sont hachés pendant la lecture.
    ② CONTEXTE D'APPEL — `releve_des_morceaux` (pour calculer les empreintes) ; `lire_les_series_d_un_envoi` (pour lire
      et vérifier), sous io.BufferedReader et io.TextIOWrapper.
    ③ ENTRÉE — `chemins` : la liste [(k, chemin absolu du morceau)] DANS L'ORDRE DE LECTURE (l'appelant la trie par k
      entier).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Un objet lisible (`readinto`), et après lecture : `sha_par_k` {k : sha256 hexadécimal du fichier
      entier}, `reuni` (hashlib, le flux), `ecarts` (textes), `fini` (vrai quand tous les morceaux ont été lus).
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque morceau, dans l'ordre : ① ouvrir · ② lire sa première ligne ; pour le premier, elle est
      l'en-tête de référence et passe dans le flux ; pour les suivants, elle doit être, octet pour octet, cet en-tête
      (sinon un écart est noté) et elle est SAUTÉE · ③ le reste passe dans le flux par blocs d'un Mio · ④ le sha256 du
      fichier entier (première ligne comprise) est noté par k ; le flux rendu est haché dans `reuni`.
    ⑦ UNITÉ — Des octets.
    ⑧ POURQUOI — Mesure du superviseur (IND-001-RETEST E01) : ce flux redonne l'assemblé à l'octet (sha256
      identique) ; c'est ce qui rend la réparation DE FOND : le même analyseur lit les mêmes octets.
    ⑨ CE QUI CLOCHE — Le flux ne JUGE rien : il note. Comparer les empreintes au relevé et exiger `fini` est le travail
      de l'appelant, AVANT de rendre un résultat (`lire_les_series_d_un_envoi`).
    ⑩ EFFET — Lit les fichiers.
    ⑪ TERMINAISON — Chaque lecture rend la main ; la fin du dernier morceau rend 0 octet.
      [sort: non]
    """
    BLOC = 1 << 20

    def __init__(self, chemins):
        """Prépare le flux.

        ① RÔLE — Retenir l'ordre des morceaux et mettre à zéro les compteurs et les empreintes.
        ② CONTEXTE D'APPEL — Les deux appelants de la classe : `releve_des_morceaux` et `lire_les_series_d_un_envoi`.
        ③ ENTRÉE — `self` : le flux en construction · `chemins` : la liste [(k, chemin absolu du morceau)], dans
          l'ordre de lecture.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Initialiser l'objet io, puis les compteurs (rang du morceau, fichier ouvert, tampon, position),
          l'en-tête, le hachage du flux `reuni`, `sha_par_k`, `ecarts` et `fini`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Aucun morceau n'est ouvert ici : l'ouverture se fait à la lecture (`_remplir`), un à la fois.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun : ne lit aucun fichier.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        super().__init__()
        self._chemins = list(chemins)
        self._i = -1
        self._f = None
        self._h = None
        self._tampon = b""
        self._pos = 0
        self.entete = None
        self.reuni = hashlib.sha256()
        self.sha_par_k = {}
        self.ecarts = []
        self.fini = False

    def readable(self):
        """Dit que le flux se lit.

        ① RÔLE — Répondre « oui » à la question que io pose à tout flux brut avant de le lire.
        ② CONTEXTE D'APPEL — `io.BufferedReader`, dans `lire_les_series_d_un_envoi`.
        ③ ENTRÉE — `self` : le flux.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : True.
          [rend: 1]
        ⑥ TRAITEMENT — Rendre True.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — `io.RawIOBase` répond « non » par défaut, et `io.BufferedReader` refuse alors de lire.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return True

    def _remplir(self):
        """Met le bloc suivant du flux dans le tampon ; rend faux à la fin du dernier morceau.

        ① RÔLE — Avancer le flux d'un bloc.
        ② CONTEXTE D'APPEL — `readinto` et `vider`.
        ③ ENTRÉE — `self` : le flux, avec son morceau ouvert ou aucun.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : vrai si un bloc non vide est prêt dans le tampon, faux après le dernier morceau.
          [rend: 1]
        ⑥ TRAITEMENT — ① aucun morceau ouvert : ouvrir le suivant ; s'il n'y en a plus, noter `fini` et rendre faux ·
          ② lire sa première ligne et la hacher dans l'empreinte du morceau ; pour le morceau 0, elle devient l'en-tête
          et passe dans le flux ; pour les suivants, elle doit être cet en-tête (sinon un écart est noté) et elle est
          sautée · ③ lire un bloc d'au plus un Mio, le hacher, le donner et rendre vrai · ④ morceau épuisé : le fermer,
          noter son sha256 par k, et passer au suivant.
        ⑦ UNITÉ — Des octets.
        ⑧ POURQUOI — Une lecture bornée en mémoire (un Mio) : les morceaux d'IND-001 font environ 195 Mo.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Ouvre, lit et ferme les morceaux ; hache.
        ⑪ TERMINAISON — Rend la main ; lève OSError si un morceau ne s'ouvre pas.
          [sort: non]
        """
        while True:
            if self._f is None:
                if self._i + 1 >= len(self._chemins):
                    self.fini = True
                    return False
                self._i += 1
                k, chemin = self._chemins[self._i]
                self._f = open(chemin, "rb")
                self._h = hashlib.sha256()
                premiere = self._f.readline()
                self._h.update(premiere)
                if self._i == 0:
                    self.entete = premiere
                    bloc = premiere
                else:
                    if premiere != self.entete:
                        self.ecarts.append("morceau %s : sa première ligne n'est pas l'en-tête du morceau 0" % k)
                    bloc = b""
                if bloc:
                    self._donner(bloc)
                    return True
            bloc = self._f.read(self.BLOC)
            if bloc:
                self._h.update(bloc)
                self._donner(bloc)
                return True
            self._f.close()
            self._f = None
            self.sha_par_k[self._chemins[self._i][0]] = self._h.hexdigest()

    def _donner(self, bloc):
        """Pose un bloc dans le tampon et le hache dans le flux.

        ① RÔLE — Le seul endroit où le flux rendu est haché.
        ② CONTEXTE D'APPEL — `_remplir`.
        ③ ENTRÉE — `self` : le flux · `bloc` : des octets non vides.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Hacher le bloc dans `reuni`, puis le poser comme tampon, position remise à zéro.
        ⑦ UNITÉ — Des octets.
        ⑧ POURQUOI — `reuni` doit être exactement ce que l'analyseur reçoit : un seul point de passage le garantit.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Hache ; remplace le tampon.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.reuni.update(bloc)
        self._tampon, self._pos = bloc, 0

    def readinto(self, b):
        """Copie dans `b` les octets suivants du flux ; rend leur nombre (0 à la fin).

        ① RÔLE — L'interface de lecture que io attend d'un flux brut.
        ② CONTEXTE D'APPEL — `io.BufferedReader`, dans `lire_les_series_d_un_envoi`.
        ③ ENTRÉE — `self` : le flux · `b` : un tampon modifiable fourni par io.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le nombre d'octets copiés, un entier ; 0 à la fin du dernier morceau.
          [rend: 1]
        ⑥ TRAITEMENT — ① tampon épuisé : `_remplir` ; faux → rendre 0 · ② copier au plus la taille de `b` · ③ avancer
          la position.
        ⑦ UNITÉ — Des octets.
        ⑧ POURQUOI — Rendre 0 seulement à la fin : io lit ce 0 comme la fin du fichier.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit dans `b` ; lit les morceaux par `_remplir`.
        ⑪ TERMINAISON — Rend la main ; lève OSError par `_remplir`.
          [sort: non]
        """
        if self._pos >= len(self._tampon) and not self._remplir():
            return 0
        n = min(len(b), len(self._tampon) - self._pos)
        b[:n] = self._tampon[self._pos:self._pos + n]
        self._pos += n
        return n

    def vider(self):
        """Lit jusqu'au bout ce qui reste, pour hacher chaque morceau en entier.

        ① RÔLE — Finir les empreintes quand l'analyse s'est arrêtée avant la fin (refus), ou quand on veut seulement
          hacher.
        ② CONTEXTE D'APPEL — `releve_des_morceaux` et `lire_les_series_d_un_envoi`.
        ③ ENTRÉE — `self` : le flux.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Jeter le reste du tampon, puis appeler `_remplir` jusqu'à ce qu'il rende faux, en jetant chaque
          bloc.
        ⑦ UNITÉ — Des octets.
        ⑧ POURQUOI — Une raison d'empreinte prime sur une raison d'analyse : il faut donc toutes les empreintes, même
          quand l'analyse a refusé tôt.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit et hache les morceaux restants.
        ⑪ TERMINAISON — Rend la main ; lève OSError par `_remplir`.
          [sort: non]
        """
        self._pos = len(self._tampon)
        while self._remplir():
            self._pos = len(self._tampon)

    def close(self):
        """Ferme le morceau ouvert, puis le flux.

        ① RÔLE — Ne laisser aucun fichier ouvert.
        ② CONTEXTE D'APPEL — `releve_des_morceaux` et `lire_les_series_d_un_envoi` (dans leur `finally`) ; io.
        ③ ENTRÉE — `self` : le flux.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Fermer le morceau ouvert s'il y en a un, puis fermer l'objet io.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Une lecture arrêtée en cours de morceau (refus de l'analyse) laisserait sinon un fichier ouvert.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Ferme un fichier.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        if self._f is not None:
            self._f.close()
            self._f = None
        super().close()


def releve_des_morceaux(racine, ch):
    """Calcule, sans rien écrire, les lignes du relevé des morceaux d'une chaîne.

    ① RÔLE — Mesurer les morceaux d'une chaîne (taille, sha256, sha256 du flux réuni) au format RELEVE_DES_MORCEAUX
      (A-1294 ; superviseur §1 point 3).
    ② CONTEXTE D'APPEL — `ecrire_le_releve_des_morceaux` ; `PREPARER_J1PREP.preparer` (ses gestes numérotés 3 et 4,
      AVANT toute écriture, sur la chaîne de la copie de la moulinette).
    ③ ENTRÉE — `racine` : la racine sous laquelle vit la chaîne · `ch` : le dossier de la chaîne (exemple :
      `<racine>/CHAINE_IND-001-RETEST_E01`).
    ④ CONDITIONS D'ENTRÉE — `ch` est sous `racine` ; ses morceaux témoignés existent.
    ⑤ SORTIE — DEUX valeurs : la liste des lignes (dictionnaires aux clés RELEVE_DES_MORCEAUX, valeurs en texte, dans
      l'ordre de k) ou None ; et la raison (vide si mesurée).
      [rend: 2]
    ⑥ TRAITEMENT — ① `morceaux_temoignes` · ② `chaine` = le chemin de `ch` relatif à `racine`, en « / », sans « .. » ·
      ③ le flux `_FluxDesMorceaux` lu jusqu'au bout ; un écart d'en-tête → refus · ④ une ligne par morceau : n, k,
      fichier, taille (os.path.getsize), sha256, sha256 du flux.
    ⑦ UNITÉ — Octets.
    ⑧ POURQUOI — Une seule fabrication des empreintes (R-708), lue par l'écrivain et par la garde de PREPARER.
    ⑨ CE QUI CLOCHE — Lit les 195 Mo des morceaux d'IND-001 (une lecture, hachée).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; ne lève pas sur un morceau absent (la raison le dit).
      [sort: non]
    """
    racine, ch = os.path.abspath(racine), os.path.abspath(ch)
    morceaux, r = morceaux_temoignes(ch)
    if morceaux is None:
        return None, r
    chaine = os.path.relpath(ch, racine).replace(os.sep, "/")
    if chaine.startswith("..") or chaine == ".":
        return None, "la chaîne %s n'est pas sous la racine %s" % (ch, racine)
    flux = _FluxDesMorceaux([(k, os.path.join(ch, f)) for k, f in morceaux])
    try:
        flux.vider()
        tailles = {k: os.path.getsize(os.path.join(ch, f)) for k, f in morceaux}
    except OSError as e:
        return None, "morceau illisible : %s" % e
    finally:
        flux.close()
    if flux.ecarts:
        return None, " ; ".join(flux.ecarts)
    reuni = flux.reuni.hexdigest()
    return [{"chaine": chaine, "n": str(len(morceaux)), "k": str(k), "fichier": f, "octets": str(tailles[k]),
             "sha256": flux.sha_par_k[k], "sha256_reuni": reuni} for k, f in morceaux], ""


def ecrire_le_releve_des_morceaux(racine, ch, fiche_ids):
    """Écrit LE relevé des morceaux d'une chaîne au chemin SERIES_DES_VERSIONS_ENVOYEES de chaque version donnée.

    ① RÔLE — L'écrivain UNIQUE du relevé (R-708 ; A-1294 ; superviseur §1 point 4).
    ② CONTEXTE D'APPEL — `PREPARER_J1PREP.preparer` (geste ⑦, sur le dépôt où la chaîne vient d'être posée) ;
      `ENCHAINER_LA_MOULINETTE.faire`, étape « juger » (sur la copie de la moulinette) ; l'outil d'épreuve
      tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py.
    ③ ENTRÉE — `racine` : la racine (le dépôt ou la copie) · `ch` : le dossier de la chaîne sous cette racine ·
      `fiche_ids` : les identifiants des versions (exemple : [« IND-001-RETEST-E01-0007 »]).
    ④ CONDITIONS D'ENTRÉE — Celles de `releve_des_morceaux`.
    ⑤ SORTIE — UNE valeur : la liste des chemins écrits, relatifs à la racine, dans l'ordre de `fiche_ids`.
      [rend: 1]
    ⑥ TRAITEMENT — ① `releve_des_morceaux` ; refus → ValueError · ② les mêmes octets (en-tête RELEVE_DES_MORCEAUX,
      lignes dans l'ordre de k, fin de ligne « \\n ») écrits sous chaque version, par un fichier provisoire renommé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le relevé reste au chemin de la version (piège P-A : `commit_j1prep` et la garde A4 repèrent le commit
      J1PREP par lui) ; il porte le sha256 complet de chaque morceau (piège P-B) ; les séries ne sont plus copiées 131
      fois (195 Mo chacune pour IND-001).
    ⑨ CE QUI CLOCHE — Hache les morceaux une fois par appel, quel que soit le nombre de versions.
    ⑩ EFFET — Écrit un fichier par version (et crée son dossier).
    ⑪ TERMINAISON — Rend la main ; lève ValueError (refus) ou OSError.
      [sort: non]
    """
    import csv
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import CONTRATS_DES_FICHIERS as CT
    lignes, r = releve_des_morceaux(racine, ch)
    if lignes is None:
        raise ValueError("relevé des morceaux impossible : %s" % r)
    tampon = io.StringIO()
    w = csv.DictWriter(tampon, fieldnames=CT.RELEVE_DES_MORCEAUX, lineterminator="\n")
    w.writeheader()
    w.writerows(lignes)
    octets = tampon.getvalue().encode("utf-8")
    ecrits = []
    for fid in fiche_ids:
        f = os.path.join(os.path.abspath(racine), CT.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=fid))
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f + ".en_cours", "wb") as s:
            s.write(octets)
        os.replace(f + ".en_cours", f)
        ecrits.append(os.path.relpath(f, os.path.abspath(racine)))
    return ecrits


def lire_le_releve_des_morceaux(racine, chemin_du_releve):
    """Lit et contrôle un relevé des morceaux (structure, rien d'autre, tailles) ; rend son contenu ou None et la raison.

    ① RÔLE — Le lecteur UNIQUE du relevé (R-708), parties a à e du superviseur R-759 du 05-12-2026 (§1 point 6).
    ② CONTEXTE D'APPEL — `lire_les_series_d_un_envoi` ; `JUGER_UNE_FICHE._morceaux_de_l_envoi` (④bis de la porte).
    ③ ENTRÉE — `racine` : la racine du dépôt · `chemin_du_releve` : le fichier (exemple :
      `<racine>/donnees/SERIES_DES_VERSIONS_ENVOYEES_AU_JUGE/IND-001-RETEST-E01-0007.csv`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : {chaine, n, sha256_reuni, morceaux : [(k, fichier, octets, sha256)] dans l'ordre de k
      ENTIER} ou None ; et la raison (vide si le relevé est conforme).
      [rend: 2]
    ⑥ TRAITEMENT — a) en-tête = RELEVE_DES_MORCEAUX, au moins une ligne, `chaine`, `n` et `sha256_reuni` identiques sur
      toutes les lignes, entiers et empreintes bien formés · b) les k : aucun manquant, aucun hors de 0 … n − 1, aucun
      en double · c) `chaine` et `fichier` sont des chemins relatifs normalisés, sans « .. », et les fichiers sont deux
      à deux distincts · d) RIEN D'AUTRE : les fichiers de la chaîne dont le nom finit par SUFFIXE_DES_SERIES_A_COTE sont
      EXACTEMENT les `fichier` du relevé · e) chaque morceau a la taille `octets`.
    ⑦ UNITÉ — Octets, morceaux.
    ⑧ POURQUOI — Piège P-C (un morceau manquant ferait des séries plates en silence) ; d) est une propriété et non une
      énumération : elle refuse aussi l'assemblé s'il revenait sur main. Les tailles d'abord : échouer vite.
    ⑨ CE QUI CLOCHE — ① Ne lit pas les octets des morceaux : les empreintes sont vérifiées par
      `lire_les_series_d_un_envoi`. ② Ne sait pas si `n` est celui du journal : c'est la porte qui le confronte
      (`JUGER_UNE_FICHE._morceaux_de_l_envoi`). ③ Dans la copie de la moulinette, l'assemblé est À CÔTÉ des morceaux :
      d) y refuse (la porte du juge ne juge que main, où PREPARER_J1PREP ne le pose pas).
    ⑩ EFFET — Lit le relevé ; liste le dossier de la chaîne.
    ⑪ TERMINAISON — Rend la main ; ne lève pas.
      [sort: non]
    """
    import csv
    import posixpath
    import re
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import CONTRATS_DES_FICHIERS as CT
    if not os.path.isfile(chemin_du_releve):
        return None, ("séries des versions envoyées au juge absentes (%s) : k par ressemblance (A-1082) incalculable"
                      % chemin_du_releve)
    try:
        with open(chemin_du_releve, encoding="utf-8", newline="") as f:
            r = csv.DictReader(f)
            if list(r.fieldnames or []) != list(CT.RELEVE_DES_MORCEAUX):
                return None, "relevé des morceaux : en-tête %r, contrat %r" % (r.fieldnames, list(CT.RELEVE_DES_MORCEAUX))
            lignes = list(r)
    except (OSError, ValueError, csv.Error) as e:
        return None, "relevé des morceaux illisible : %s: %s" % (type(e).__name__, e)
    # a) LA STRUCTURE
    if not lignes:
        return None, "relevé des morceaux vide : aucun morceau"
    for cle in ("chaine", "n", "sha256_reuni"):
        if len({l[cle] for l in lignes}) != 1:
            return None, "relevé des morceaux : `%s` n'est pas le même sur toutes les lignes" % cle
    # 64 chiffres hexadécimaux minuscules, sans motif compilé : un motif de 64 caractères hexadécimaux est pris par le
    # contrôle E8 du circuit public pour un motif de jeton (CircuitPublic, passage 47517477476, Z0 rouge ; décision de
    # Jean-Luc du 05-12-2026 à 14h43) ; même réponse que l'ancien `re.compile(r"[0-9a-f]{64}\Z").match`.
    def hexa_64(s):
        """Dit si un texte est une empreinte sha256 bien formée : exactement 64 chiffres hexadécimaux minuscules.

        ① RÔLE — Contrôler la forme des colonnes `sha256` et `sha256_reuni` du relevé des morceaux, partie a) de
          `lire_le_releve_des_morceaux`.
        ② CONTEXTE D'APPEL — `lire_le_releve_des_morceaux` seule (fonction interne), une fois par ligne et par colonne.
        ③ ENTRÉE — `s` : le texte de la cellule (une cellule vide arrive en "", l'appelant remplace None par "").
        ④ CONDITIONS D'ENTRÉE — `s` est un texte (str).
        ⑤ SORTIE — UNE valeur : vrai si `s` fait 64 caractères, tous parmi 0 à 9 et a à f ; faux sinon.
          [rend: 1]
        ⑥ TRAITEMENT — ① longueur égale à 64 · ② chaque caractère dans la liste des seize chiffres hexadécimaux
          minuscules ; s'arrête au premier caractère hors de la liste.
        ⑦ UNITÉ — Caractères.
        ⑧ POURQUOI — Une empreinte mal formée ne peut être comparée à aucune autre : le relevé est refusé avant de
          lire les morceaux (piège P-C du superviseur R-759 du 05-12-2026). Écrite SANS motif compilé : un motif de
          64 caractères hexadécimaux est pris par le contrôle E8 du circuit public pour un motif de jeton
          (CircuitPublic, passage 47517477476, Z0 rouge ; décision de Jean-Luc du 05-12-2026 à 14h43) ; même réponse
          que le motif qu'elle remplace.
        ⑨ CE QUI CLOCHE — ① Les majuscules sont refusées : une empreinte écrite en majuscules par un autre outil
          serait rejetée (côté sévère ; `ecrire_le_releve_des_morceaux` écrit en minuscules). ② Ne dit pas que
          l'empreinte est JUSTE, seulement qu'elle est bien formée : la vérification des octets vit dans
          `lire_les_series_d_un_envoi`.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Parcours borné par 64 caractères ; rend la main.
          [sort: non]
        """
        return len(s) == 64 and all(c in "0123456789abcdef" for c in s)
    # entier écrit sans zéro en tête, chiffres ASCII seulement, sans motif compilé (même raison que `hexa_64`) ; même
    # réponse que l'ancien `re.compile(r"(0|[1-9][0-9]*)\Z").match`.
    def entier_ascii(s):
        """Dit si un texte est un entier naturel bien écrit : chiffres ASCII seuls, sans zéro en tête (sauf « 0 »).

        ① RÔLE — Contrôler la forme des colonnes `n`, `k` et `octets` du relevé des morceaux, partie a) de
          `lire_le_releve_des_morceaux`, avant tout `int()`.
        ② CONTEXTE D'APPEL — `lire_le_releve_des_morceaux` seule (fonction interne), une fois par ligne et par colonne.
        ③ ENTRÉE — `s` : le texte de la cellule (une cellule vide arrive en "", l'appelant remplace None par "").
        ④ CONDITIONS D'ENTRÉE — `s` est un texte (str).
        ⑤ SORTIE — UNE valeur : vrai si `s` est « 0 » ou une suite de chiffres 0 à 9 qui ne commence pas par 0 ; faux
          pour le texte vide, un signe, une espace, un point, un chiffre non ASCII ou un zéro en tête.
          [rend: 1]
        ⑥ TRAITEMENT — ① texte non vide · ② chaque caractère parmi 0 à 9 · ③ « 0 » seul, ou premier caractère
          différent de 0.
        ⑦ UNITÉ — Caractères.
        ⑧ POURQUOI — `int()` accepterait « +3 », « 03 », « 3 » entouré d'espaces ou des chiffres d'autres écritures :
          deux relevés différents donneraient le même rang, et un rang en double passerait la partie b). Écrite SANS
          motif compilé, pour la même raison que `hexa_64` (contrôle E8 du circuit public ; décision de Jean-Luc du
          05-12-2026 à 14h43) ; même réponse que le motif qu'elle remplace.
        ⑨ CE QUI CLOCHE — Aucune borne haute : un entier immense est accepté ici, et c'est la suite (rangs de 0 à
          n − 1, tailles des fichiers) qui le refuse.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Parcours borné par la longueur de `s` ; rend la main.
          [sort: non]
        """
        return s != "" and all(c in "0123456789" for c in s) and (s == "0" or s[0] != "0")
    for l in lignes:
        if not (entier_ascii(l["n"] or "") and entier_ascii(l["k"] or "") and entier_ascii(l["octets"] or "")):
            return None, "relevé des morceaux : n, k ou octets n'est pas un entier : %r" % dict(l)
        if not (hexa_64(l["sha256"] or "") and hexa_64(l["sha256_reuni"] or "")):
            return None, "relevé des morceaux : empreinte mal formée (64 caractères hexadécimaux) : %r" % dict(l)
    n = int(lignes[0]["n"])
    ks = [int(l["k"]) for l in lignes]
    # b) LES RANGS : aucun manquant, aucun en trop, aucun en double
    manquants = [k for k in range(n) if k not in ks]
    if manquants:
        return None, "relevé des morceaux : morceau(x) manquant(s) %s sur %d (une version absente serait comptée plate)" % (manquants, n)
    en_trop = sorted(k for k in ks if not 0 <= k < n)
    if en_trop:
        return None, "relevé des morceaux : rang(s) %s hors de 0 à %d" % (en_trop, n - 1)
    doubles = sorted({k for k in ks if ks.count(k) > 1})
    if doubles:
        return None, "relevé des morceaux : rang(s) en double %s" % doubles
    # c) LES CHEMINS
    chaine = lignes[0]["chaine"]
    for p in [chaine] + [l["fichier"] for l in lignes]:
        if (not p or p.startswith("/") or "\\" in p or posixpath.normpath(p) != p or ".." in p.split("/")
                or p == "."):
            return None, "relevé des morceaux : chemin %r refusé (relatif, normalisé, sans « .. »)" % p
    fichiers = [l["fichier"] for l in lignes]
    if len(set(fichiers)) != len(fichiers):
        return None, "relevé des morceaux : un même fichier pour deux rangs"
    ch = os.path.join(racine, *chaine.split("/"))
    # d) RIEN D'AUTRE : les séries présentes dans la chaîne sont exactement celles du relevé
    presents = {os.path.relpath(os.path.join(d, x), ch).replace(os.sep, "/")
                for d, _s, xs in os.walk(ch) for x in xs if x.endswith(CT.SUFFIXE_DES_SERIES_A_COTE)}
    if presents != set(fichiers):
        return None, ("relevé des morceaux : la chaîne %s porte d'autres séries que le relevé (en plus %s, absentes %s)"
                      % (chaine, sorted(presents - set(fichiers))[:3], sorted(set(fichiers) - presents)[:3]))
    # e) LES TAILLES, d'abord : échouer vite
    morceaux = sorted((int(l["k"]), l["fichier"], int(l["octets"]), l["sha256"]) for l in lignes)
    for k, f, octets, _h in morceaux:
        try:
            taille = os.path.getsize(os.path.join(ch, *f.split("/")))
        except OSError as e:
            return None, "morceau %d illisible : %s" % (k, e)
        if taille != octets:
            return None, "morceau %d : %d octets, le relevé en annonce %d (tronqué ou changé)" % (k, taille, octets)
    return {"chaine": chaine, "n": n, "sha256_reuni": lignes[0]["sha256_reuni"], "morceaux": morceaux}, ""


def lire_les_series_d_un_envoi(racine, chemin_du_releve, frontiere=None):
    """Lit les séries d'un envoi en morceaux, relevé vérifié ; rend la MÊME paire que `lire_les_series_par_version`.

    ① RÔLE — Le lecteur des séries que le juge emploie depuis A-1294 (superviseur R-759 du 05-12-2026, §1 point 6 f) :
      il rend exactement ce que `lire_les_series_par_version` rendait sur l'assemblé, et rien avant d'avoir vérifié
      toutes les empreintes.
    ② CONTEXTE D'APPEL — `lire_les_series_des_versions_envoyees` (k du juge, sans frontière) ;
      `JUGER_UNE_FICHE._surapprentissage` (PBO) et `_donnees_du_sharpe_de_l_envoi` (groupes et N du Sharpe dégonflé),
      avec la frontière.
    ③ ENTRÉE — `racine` · `chemin_du_releve` : le relevé (chemin SERIES_DES_VERSIONS_ENVOYEES d'une version) ·
      `frontiere` : AAAA-MM-JJ ou None.
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_le_releve_des_morceaux` et de `lire_les_series_par_version`.
    ⑤ SORTIE — DEUX valeurs : ({id_version : {date : gain}} ou None) et la raison (vide si tout est lu).
      [rend: 2]
    ⑥ TRAITEMENT — ① `lire_le_releve_des_morceaux` (a à e) · ② le flux des morceaux DANS L'ORDRE DE k ENTIER (et non
      l'ordre alphabétique, où tranche_10 passe avant tranche_2), décodé comme l'ouverture d'un fichier (utf-8,
      newline="") · ③ analysé par `_lire_les_lignes`, la boucle de `lire_les_series_par_version` · ④ le flux vidé
      jusqu'au bout · ⑤ AUCUN résultat rendu avant : tout lu, aucun écart d'en-tête, le sha256 de chaque morceau égal
      au relevé, le sha256 du flux égal à `sha256_reuni` · ⑥ une raison d'empreinte prime sur une raison d'analyse.
    ⑦ UNITÉ — Euros par séance.
    ⑧ POURQUOI — Couvre la lecture partielle, le fichier tronqué, le pointeur LFS, la retouche et l'ordre (superviseur,
      §4 points 2 et 3). Le même analyseur lit les mêmes octets : aucun chiffre ne peut changer.
    ⑨ CE QUI CLOCHE — ① Sans frontière (k du juge), la garantie des 70 % repose sur l'écrivain, comme avant. ② Hache
      les morceaux à chaque lecture (trois fois par envoi : k, PBO, Sharpe dégonflé ; environ 195 Mo pour IND-001).
    ⑩ EFFET — Lit le relevé et les morceaux.
    ⑪ TERMINAISON — Rend la main ; ne lève pas sur un fichier mal formé.
      [sort: non]
    """
    releve, r = lire_le_releve_des_morceaux(racine, chemin_du_releve)
    if releve is None:
        return None, r
    ch = os.path.join(racine, *releve["chaine"].split("/"))
    ordre = releve["morceaux"]          # dans l'ordre de k ENTIER : trié UNE fois, par `lire_le_releve_des_morceaux`
    flux = _FluxDesMorceaux([(k, os.path.join(ch, *f.split("/"))) for k, f, _o, _h in ordre])
    try:
        texte = io.TextIOWrapper(io.BufferedReader(flux, _FluxDesMorceaux.BLOC), encoding="utf-8", newline="")
        par_version, raison = _lire_les_lignes(texte, frontiere)
        flux.vider()
    except OSError as e:
        return None, "morceau illisible : %s" % e
    finally:
        flux.close()
    verification = _empreintes_du_flux(flux, ordre, releve["sha256_reuni"])
    if verification:
        return None, verification
    return par_version, raison


def _empreintes_du_flux(flux, ordre, reuni):
    """Dit si un flux lu a les empreintes du relevé ; rend la raison, vide si tout concorde.

    ① RÔLE — La vérification qui précède tout résultat (superviseur §1 point 6 f).
    ② CONTEXTE D'APPEL — `lire_les_series_d_un_envoi`, après la lecture.
    ③ ENTRÉE — `flux` : le `_FluxDesMorceaux` lu · `ordre` : les morceaux du relevé [(k, fichier, octets, sha256)] ·
      `reuni` : le sha256 du flux réuni attendu, en hexadécimal.
    ④ CONDITIONS D'ENTRÉE — Le flux a été vidé.
    ⑤ SORTIE — UNE valeur : la raison du refus, ou "" si tout concorde.
      [rend: 1]
    ⑥ TRAITEMENT — Dans cet ordre, la première faute trouvée est rendue : 1. tout n'a pas été lu · 2. un écart
      d'en-tête · 3. le sha256 d'un morceau n'est pas celui du relevé · 4. le sha256 du flux n'est pas `reuni`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une retouche, une troncature compensée ou un autre ordre ne passent pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not flux.fini:
        return "lecture des morceaux interrompue : tous n'ont pas été lus"
    if flux.ecarts:
        return "séries en morceaux : " + " ; ".join(flux.ecarts)
    for k, f, _o, h in ordre:
        if flux.sha_par_k.get(k) != h:
            return "morceau %d (%s) CHANGÉ : son sha256 n'est pas celui du relevé" % (k, f)
    if flux.reuni.hexdigest() != reuni:
        return "séries en morceaux : le flux réuni n'a pas le sha256 du relevé (ordre ou contenu changé)"
    return ""


def lire_les_series_des_versions_envoyees(racine, fiche_id):
    """Rend les gains quotidiens de chaque version envoyée au juge pour une fiche, alignés sur leurs séances communes.

    ① RÔLE — Donner à `compter_les_essais` son entrée, lue à UN endroit déclaré au contrat
      (`CONTRATS_DES_FICHIERS.SERIES_DES_VERSIONS_ENVOYEES`, champs `SERIE_D_UNE_VERSION_ENVOYEE`).
    ② CONTEXTE D'APPEL — `k_du_juge`.
    ③ ENTRÉE — `racine` : le dépôt · `fiche_id` : l'identifiant de la fiche jugée.
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_les_series_par_version`.
    ⑤ SORTIE — DEUX valeurs : (la liste des séries, une par version, toutes de la même longueur ; None si le fichier
      manque ou est illisible) et la raison (texte vide si tout est lu).
      [rend: 2]
    ⑥ TRAITEMENT — ① chemin du contrat : depuis A-1294 (05-12-2026), le RELEVÉ DES MORCEAUX · ②
      `lire_les_series_d_un_envoi` (relevé et morceaux vérifiés ; absent, illisible ou refusé → (None, raison)) ·
      ③ calendrier = l'union triée des dates · ④ chaque version alignée par `aligner_sur_le_calendrier` (0 les jours
      sans gain), dans l'ordre trié des identifiants.
    ⑦ UNITÉ — Euros par séance.
    ⑧ POURQUOI — A-1082 (Jean-Luc, 27-11-2026 à 16h46, « 1 ») : k compte les versions RÉELLEMENT envoyées au juge,
      regroupées par ressemblance de leurs gains quotidiens (A-772) ; ces gains doivent donc être lus, pas supposés.
    ⑨ CE QUI CLOCHE — ① DEPUIS LE LOT SERIESK (28-11-2026), la moulinette écrit ces séries
      (`JOUER_LES_VERSIONS.series_des_versions`, à côté de chaque tranche) ; depuis A-1294, PREPARER_J1PREP et l'étape
      juger de l'enchaîneur écrivent à ce chemin le relevé des morceaux (`ecrire_le_releve_des_morceaux`) ; une fiche
      jugée hors de la chaîne n'en a pas : k reste INCONNU. ② Les gains doivent être mesurés sur les
      70 % (expert, §4 point 3) : sans la frontière, ce lecteur ne le vérifie pas (voir `lire_les_series_par_version`).
    ⑩ EFFET — Lit le relevé et les morceaux.
    ⑪ TERMINAISON — Rend la main ; ne lève pas sur un fichier mal formé (rend None et la raison).
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as CT
    chemin = os.path.join(racine, CT.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=fiche_id))
    par_version, raison = lire_les_series_d_un_envoi(racine, chemin)
    if par_version is None:
        return None, raison.replace(chemin, os.path.relpath(chemin, racine))
    if not par_version:
        return None, "aucune version dans %s" % os.path.relpath(chemin, racine)
    cal = sorted({d for v in par_version.values() for d in v})
    return [aligner_sur_le_calendrier(par_version[v], cal) for v in sorted(par_version)], ""


def k_du_juge(racine, fiche_id, avant, table=None, recu=None):
    """Rend k, le nombre d'essais que le juge emploie, PAR `compter_les_essais` — la seule source de k du juge.

    ① RÔLE — Le point où le juge prend k (contrôle 1, Sharpe dégonflé N = k ; contrôle 2, barre 0,05 ÷ k) : réunion I1
      du 28-11-2026, contradiction C3 de la relecture V2 — `JUGE_DES_STRATEGIES.k_a_la_date` (lignes du registre) ne
      décide plus, il n'est plus qu'affiché.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.juger_une_fiche`, une fois par jugement.
    ③ ENTRÉE — `racine` · `fiche_id` · `avant` : l'instant du jugement, un TEXTE ISO avec fuseau,
      AAAA-MM-JJTHH:MM:SS+01:00 (un objet datetime est refusé par `strategies_deja_jugees`, ValueError → k None ; lot
      I1FIX2, défaut D5) · `table` : la table des seuils ou None · `recu` : le nom du préenregistrement en cours (le
      regard de la porte), ou None (lot M1FUS6).
    ④ CONDITIONS D'ENTRÉE — Celles de `lire_les_series_des_versions_envoyees` et de `compter_les_essais`.
    ⑤ SORTIE — TROIS valeurs : k (entier ≥ 1) ou None ; le dictionnaire de `compter_les_essais` ou None ; la raison.
      [rend: 3]
    ⑥ TRAITEMENT — ① lire les séries · ② absentes → (None, None, raison) · ③ `compter_les_essais` avec
      `meme_envoi=recu` ; une ValueError ou une ImportError (numpy) → (None, None, raison). (Lot M1FUS6 : la lecture
      de la marque de la fiche, ②bis du lot M1FUS3, est retirée avec la restriction de ⑥ de `strategies_deja_jugees` :
      elle ne servait qu'à elle.)
    ⑦ UNITÉ — Des essais.
    ⑧ POURQUOI — A-1082 (Jean-Luc, 27-11-2026 à 16h46) : « le nombre qui divise la barre de 5 % (k) compte les versions
      de la stratégie réellement envoyées au juge […] ET les autres stratégies déjà réellement jugées ; PAS les lignes
      du registre jamais jugées ».
      LE MÊME ENVOI (lot M1FUS3, défaut « 5a » ; restreint au reçu en cours au lot M1FUS6, B1 (c) du superviseur
      R-759) : un envoi se juge sous UN reçu ; seul son propre jugement ne compte pas pour lui-même.
    ⑨ CE QUI CLOCHE — ① Voir ⑨ ① de `lire_les_series_des_versions_envoyees` : sans écrivain des séries, k est None.
      ② Voir ⑨ ⓪ de `strategies_deja_jugees`.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    series, r = lire_les_series_des_versions_envoyees(racine, fiche_id)
    if series is None:
        return None, None, r
    try:
        d = compter_les_essais(series, racine, avant, table=table, meme_envoi=recu)
    except (ValueError, ImportError) as ex:
        return None, None, "compter_les_essais : %s: %s" % (type(ex).__name__, ex)
    return d["k"], d, ""


def aligner_sur_le_calendrier(gains_par_date, calendrier):
    """Rend la liste des gains d'une stratégie, jour par jour du calendrier commun, 0 les jours sans gain.

    ① RÔLE — Mettre deux stratégies sur les MÊMES jours avant de les corréler (loi : « le risque est de […] mal aligner
      les dates »).
    ② CONTEXTE D'APPEL — L'appelant de `se_ressemblent` et de `mettre_en_service` ; les épreuves.
    ③ ENTRÉE — `gains_par_date` : {AAAA-MM-JJ : gain} · `calendrier` : la liste des séances communes.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des gains, de la longueur du calendrier.
      [rend: 1]
    ⑥ TRAITEMENT — ① calendrier trié, sans doublon, sinon refus · ② une date des gains hors du calendrier → refus ·
      ③ un jour du calendrier sans gain → 0.
    ⑦ UNITÉ — Celle des gains.
    ⑧ POURQUOI — Un jour sans position ne gagne rien : 0 est exact (collège : série « valorisée chaque soir », nulle hors
      position). Une date hors calendrier serait un gain perdu en silence.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError.
      [sort: non]
    """
    cal = list(calendrier)
    if cal != sorted(set(cal)):
        raise ValueError("calendrier non trié ou avec doublons")
    hors = sorted(set(gains_par_date) - set(cal))
    if hors:
        raise ValueError("%d date(s) de gain hors du calendrier, dont %s" % (len(hors), hors[:3]))
    return [float(gains_par_date.get(d, 0.0)) for d in cal]


def jours_en_position(operations, dates_de_cotation):
    """Rend l'ensemble des (action, jour) où une stratégie est en position.

    ① RÔLE — Fabriquer ce que compare le chevauchement (collège, §4 point 1 : « la liste des (action, jour) où elle est en
      position »).
    ② CONTEXTE D'APPEL — L'appelant de `se_ressemblent` ; le calibrage ; les épreuves.
    ③ ENTRÉE — `operations` : des dictionnaires à clés « valeur », « date_entree », « date_sortie » (forme des opérations
      de `JUGE_DES_STRATEGIES.jouer`) · `dates_de_cotation` : {valeur : séances où elle cote}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de couples (valeur, AAAA-MM-JJ).
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque opération, chaque séance de cotation de sa valeur entre l'entrée et la sortie, bornes
      COMPRISES (comme le script `ressemblance.py` du collège, `series`).
    ⑦ UNITÉ — Des jours de position.
    ⑧ POURQUOI — Le jour d'entrée et le jour de sortie, la position est tenue : le prix de ces jours compte dans le gain.
    ⑨ CE QUI CLOCHE — Une valeur absente de `dates_de_cotation` est refusée, jamais ignorée.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError.
      [sort: non]
    """
    jours = set()
    for o in operations:
        m = o["valeur"]
        if m not in dates_de_cotation:
            raise ValueError("valeur %r sans dates de cotation" % (m,))
        if o["date_sortie"] < o["date_entree"]:
            raise ValueError("opération %r : sortie avant l'entrée" % (o,))
        jours.update((m, d) for d in dates_de_cotation[m] if o["date_entree"] <= d <= o["date_sortie"])
    return jours


def correlation_des_gains(gains_a, gains_b):
    """Rend la corrélation de Pearson de deux séries de gains quotidiens alignées.

    ① RÔLE — La première mesure de la ressemblance (A-791 : « gains quotidiens corrélés à 0,5 ou plus »).
    ② CONTEXTE D'APPEL — `se_ressemblent` ; les épreuves.
    ③ ENTRÉE — `gains_a`, `gains_b` : deux listes de même longueur (≥ 2), déjà alignées (`aligner_sur_le_calendrier`).
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : la corrélation, dans [−1, 1].
      [rend: 1]
    ⑥ TRAITEMENT — `numpy.corrcoef`.
    ⑦ UNITÉ — Sans unité.
    ⑧ POURQUOI — La mesure de toute la littérature (López de Prado ; Meucci ; collège §1).
    ⑨ CE QUI CLOCHE — Peu d'opérations donnent une corrélation bruitée (collège, §6 (b)) : non corrigé, comme la loi.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (longueurs, série constante).
      [sort: non]
    """
    import numpy as np
    X = _matrice([gains_a, gains_b]) if len(gains_a) == len(gains_b) else None
    if X is None:
        raise ValueError("séries de longueurs différentes : %d et %d" % (len(gains_a), len(gains_b)))
    if not (X[0].std() > 0 and X[1].std() > 0):
        raise ValueError("une série est constante : sa corrélation n'existe pas")
    return float(np.corrcoef(X)[0, 1])


def chevauchement(jours_a, jours_b):
    """Rend la part des jours de position de la plus petite des deux stratégies où l'autre tient la même action.

    ① RÔLE — La seconde mesure de la ressemblance (A-791 : « la même action le même jour au moins une fois sur deux »),
      dénominateur repris TEL QUEL du collège (loi, « À PRÉCISER », point ⑥ ; collège, §4 point 2 : « nombre de (action,
      jour) communs ÷ nombre de (action, jour) de la plus petite des deux »).
    ② CONTEXTE D'APPEL — `se_ressemblent` ; les épreuves.
    ③ ENTRÉE — `jours_a`, `jours_b` : deux ensembles de (valeur, jour), rendus par `jours_en_position`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une part dans [0, 1].
      [rend: 1]
    ⑥ TRAITEMENT — |A ∩ B| ÷ min(|A|, |B|).
    ⑦ UNITÉ — Une part.
    ⑧ POURQUOI — La plus petite au dénominateur : une stratégie entièrement contenue dans une autre est un doublon, même
      si l'autre joue aussi ailleurs (collège, §3, lecture 3 : tp 2 % contre tp 8 %, corrélées à 0,35 seulement).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si une stratégie n'a aucun jour de position.
      [sort: non]
    """
    a, b = set(jours_a), set(jours_b)
    if not a or not b:
        raise ValueError("une stratégie sans aucun jour de position : chevauchement indéfini")
    return len(a & b) / min(len(a), len(b))


def se_ressemblent(gains_a, gains_b, jours_a, jours_b, table):
    """Dit si deux stratégies font le même pari, au sens de la mise en service (A-791).

    ① RÔLE — Appliquer la définition décidée : corrélation ≥ seuil OU chevauchement ≥ seuil.
    ② CONTEXTE D'APPEL — `mettre_en_service` ; les épreuves.
    ③ ENTRÉE — `gains_a`, `gains_b` : les gains alignés · `jours_a`, `jours_b` : les jours de position des deux
      stratégies · `table` : la table des seuils.
    ④ CONDITIONS D'ENTRÉE — Celles de `correlation_des_gains` et de `chevauchement`.
    ⑤ SORTIE — UNE valeur : {"correlation", "chevauchement", "semblables" (booléen), "par" (les critères atteints)}.
      [rend: 1]
    ⑥ TRAITEMENT — les deux mesures, puis les deux comparaisons « ≥ ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « ≥ » : la loi dit « 0,5 ou plus » et « au moins une fois sur deux » ; le collège écrit « ≥ 0,5 » dans sa
      définition et son script (`combine.py` : semblables sauf si ρ < 0,5 et chevauchement < 0,5).
    ⑨ CE QUI CLOCHE — Le collège écrit aussi « plus d'une fois sur deux » (§3, lecture 1) : l'égalité exacte à 0,5 est
      tranchée ici par la définition, signalé dans la note.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError.
      [sort: non]
    """
    s_rho, s_chev = seuils_de_ressemblance(table)
    rho = correlation_des_gains(gains_a, gains_b)
    chev = chevauchement(jours_a, jours_b)
    par = [c for c, oui in (("correlation", rho >= s_rho), ("chevauchement", chev >= s_chev)) if oui]
    return {"correlation": rho, "chevauchement": chev, "semblables": bool(par), "par": par}


ONC_ESSAIS = 10      # répétitions de la boucle des K (« n_init »), chacune avec un départ au hasard différent
ONC_GRAINE = 0       # graine fixe : le même jeu de versions rend toujours les mêmes groupes (rejouable)
ONC_ITERATIONS = 300  # plafond des itérations de Lloyd d'un k-moyennes (il s'arrête avant, dès que rien ne bouge)
# LE PLAFOND DU NOMBRE DE GROUPES (lot ONC, 02-12-2026, choix de méthode délégué A-1166, à tracer par le Chat A-1160) :
# le plus grand K essayé par le k-moyennes de base d'ONC, à chaque étage. SEUL ENDROIT où il est écrit ; lu par
# `regrouper_en_disant_la_methode` quand `plafond` vaut None. Les auteurs essaient K = 2 … N − 1 (« k = 2, …, N − 1 »,
# section 8.1 ; annexe A.2 : `maxNumClusters=corr0.shape[1]-1`) : hors de portée au-delà de quelques centaines de
# versions (le coût croît comme N⁴). 30 = le plus grand plafond mesuré sous 10 minutes à la taille de C5 (2 695
# versions : 224 s, machine locale à 2 cœurs). FIDÈLE tant que le vrai nombre de groupes ne dépasse pas 30 (mesuré :
# 3, 12 et 30 familles retrouvées exactement) ; AU-DELÀ, ONC NE PLAFONNE PAS PROPREMENT, IL S'EFFONDRE (mesuré :
# 60 familles → 2 à 6 groupes) : N sous-estimé, verdict plus indulgent. Le « contrôle des deux plafonds » (ONC refait
# à la moitié, refus si la partition change) est RETIRÉ le 09-12-2026 (lot ONC-REPLI, délégation de Jean-Luc du
# 06-12-2026, avis d'expert du 09-12-2026) : mesuré sur le banc 2 (240 idées fictives), il levait 26 fois dont 11 sur
# des partitions justes, et laissait passer 14 effondrements sur 17. Depuis : N = groupes d'ONC au plafond ; si ONC lève
# ou rend au moins ce plafond − 1 groupes, REPLI : chaque version vivante est son propre groupe (Bonferroni) —
# `regrouper_en_disant_la_methode`, ⑥ ④. L'effondrement SOUS le plafond (60 versions indépendantes → 2 groupes, défaut
# ONC-2 du 09-12-2026) est traité par l'éclatement du lot ONC-ECLATE (`eclater_les_groupes`, ⑥ ⑤ du regroupement).
ONC_PLAFOND_DES_GROUPES = 30


def _distances_entre_lignes(X):
    """Rend la matrice des distances euclidiennes entre les lignes de X.

    ① RÔLE — La « distance des distances » de l'algorithme ONC, et la base des silhouettes.
    ② CONTEXTE D'APPEL — `_silhouettes` (via `_onc_base` et `_onc`).
    ③ ENTRÉE — `X` : tableau numpy n × p.
    ④ CONDITIONS D'ENTRÉE — numpy ; nombres finis.
    ⑤ SORTIE — UNE valeur : tableau n × n, diagonale nulle, symétrique, ≥ 0.
      [rend: 1]
    ⑥ TRAITEMENT — ‖a‖² + ‖b‖² − 2 a·b, ramené à 0 s'il est négatif (arrondi), racine ; diagonale mise à 0 ; symétrisé.
      Depuis le lot ONC (02-12-2026), les mêmes opérations dans le même ordre sont faites EN PLACE : au plus deux
      tableaux n × n vivants (10 000 versions : 800 Mo chacun) ; égalité au bit près avec l'ancienne écriture (E8c).
    ⑦ UNITÉ — celle de X (une distance tirée des corrélations, sans unité).
    ⑧ POURQUOI — López de Prado et Lewis (2019), section 8.1 : la classification porte sur une « distance of
      distances » (distance euclidienne entre les lignes de la matrice des distances de corrélation).
    ⑨ CE QUI CLOCHE — La forme développée perd des chiffres pour deux lignes très proches (racine d'un petit nombre) :
      sans effet sur l'ordre des distances au point de changer un groupe, non mesuré au-delà des épreuves.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    sq = (X * X).sum(axis=1)
    # lot ONC : mêmes opérations, dans le même ordre, faites EN PLACE (au plus deux tableaux n × n vivants au lieu de
    # quatre ou cinq : 10 000 versions = 800 Mo par tableau) ; égalité au bit près éprouvée (E8)
    g = X @ X.T
    g *= 2.0
    d2 = sq[:, None] + sq[None, :]
    d2 -= g
    del g
    d2[d2 < 0] = 0.0
    np.sqrt(d2, out=d2)
    np.fill_diagonal(d2, 0.0)
    d = d2 + d2.T
    del d2
    d /= 2.0
    return d


def _k_moyennes(X, K, rng):
    """Rend les étiquettes d'un k-moyennes à K groupes sur les lignes de X, départ « k-means++ » tiré par `rng`.

    ① RÔLE — La classification de base de l'algorithme ONC (une partition en K groupes).
    ② CONTEXTE D'APPEL — `_onc_base`.
    ③ ENTRÉE — `X` : tableau numpy n × p · `K` : nombre de groupes · `rng` : un `numpy.random.Generator`.
    ④ CONDITIONS D'ENTRÉE — 2 ≤ K ≤ n − 1 ; nombres finis.
    ⑤ SORTIE — UNE valeur : tableau numpy de n étiquettes entières de 0 à K − 1, chaque étiquette employée au moins
      une fois.
      [rend: 1]
    ⑥ TRAITEMENT — ① départ k-means++ : un premier centre tiré au hasard, chaque suivant tiré avec une probabilité
      proportionnelle au carré de la distance au centre le plus proche (uniforme parmi les points restants si toutes
      ces distances sont nulles) · ② Lloyd : chaque point au centre le plus proche (égalité → le plus petit numéro),
      chaque centre à la moyenne de ses points ; un groupe vidé reçoit, parmi les points d'un groupe qui en compte
      plusieurs, le plus éloigné de son centre (K ≤ n − 1 : un tel groupe existe toujours) ·
      ③ arrêt dès que les étiquettes ne changent plus, au plus ONC_ITERATIONS tours. Lot ONC (02-12-2026) : mêmes
      calculs, même ordre, mêmes tirages de `rng`, écrits sans boucle Python sur les points (masque des centres pris,
      carrés en place, ‖x‖² calculé une fois, boucle des groupes vidés seulement s'il y en a, membres d'un groupe par
      un tri stable) ; étiquettes identiques au bit près à l'ancienne écriture (E8b).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — López de Prado et Lewis (2019), section 8.1 : ONC part du k-moyennes et choisit K ; k-means++
      (Arthur et Vassilvitskii, 2007) est le départ d'usage. Écrit ici en numpy pour ne dépendre d'aucune autre
      bibliothèque (le circuit n'installe que numpy) et pour être rejouable avec une graine.
    ⑨ CE QUI CLOCHE — ① Un k-moyennes trouve un optimum LOCAL : ONC compense en répétant les départs (ONC_ESSAIS).
      ② Coût MESURÉ (lot ONC) : chaque tour lit le tableau n × p entier ; sur les lignes de D (p = n), un k-moyennes
      coûte de l'ordre de (K + tours) × n² opérations — c'est la MÉTHODE (dimension = nombre de versions), pas
      l'écriture.
    ⑩ EFFET — Fait avancer `rng` ; alloue un tampon d'au plus 2 000 000 nombres (16 Mo) le temps du départ, rendu
      ensuite par « tampon = None » (un « del » ferait lire à pyflakes un nom indéfini dans `carres`).
    ⑪ TERMINAISON — Au plus ONC_ITERATIONS tours ; rend la main.
      [sort: non]
    """
    import numpy as np
    n = X.shape[0]
    centres = [int(rng.integers(n))]
    pris = np.zeros(n, dtype=bool)          # lot ONC : un masque au lieu de « i not in centres » (O(n·K²) en Python)
    pris[centres[0]] = True
    # lot ONC : (X − X[c])² sommé par ligne, calculé en place par tranches de lignes (mêmes opérations, mêmes bits :
    # chaque ligne est sommée seule, comme avant), sans allouer deux tableaux n × p par centre
    tranche = max(1, min(n, 2_000_000 // max(1, X.shape[1])))
    tampon = np.empty((tranche, X.shape[1]))

    def carres(c):
        """Rend, pour chaque ligne de X, le carré de sa distance à la ligne `c`.

        ① RÔLE — Le poids du départ k-means++.
        ② CONTEXTE D'APPEL — `_k_moyennes`, à chaque centre tiré.
        ③ ENTRÉE — `c` : position d'une ligne de X.
        ④ CONDITIONS D'ENTRÉE — 0 ≤ c < n.
        ⑤ SORTIE — UNE valeur : tableau de n nombres ≥ 0.
          [rend: 1]
        ⑥ TRAITEMENT — Par tranches de lignes : différence, carré, somme de chaque ligne, dans le tampon.
        ⑦ UNITÉ — Celle de X, au carré.
        ⑧ POURQUOI — Mêmes bits que « ((X − X[c]) ** 2).sum(axis=1) » (chaque ligne sommée seule), sans deux tableaux
          n × p par centre (E8b).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit dans le tampon.
        ⑪ TERMINAISON — Boucle bornée ; rend la main.
          [sort: non]
        """
        out = np.empty(n)
        for a in range(0, n, tranche):
            b = min(n, a + tranche)
            t = tampon[: b - a]
            np.subtract(X[a:b], X[c], out=t)
            np.multiply(t, t, out=t)
            out[a:b] = t.sum(axis=1)
        return out
    d2 = carres(centres[0])
    while len(centres) < K:
        restants = np.flatnonzero(~pris)    # mêmes positions, même ordre croissant que l'ancienne liste
        poids = d2[restants]
        s = poids.sum()
        if s > 0:
            c = int(restants[rng.choice(len(restants), p=poids / s)])
        else:
            c = int(restants[rng.integers(len(restants))])
        centres.append(c)
        pris[c] = True
        d2 = np.minimum(d2, carres(c))
    # réparation BaremeFrais (passage 46980210976, 02-12-2026) : le tampon est rendu par « = None » et non par « del » :
    # un « del » d'un nom que lit `carres` fait lire à pyflakes (E12) un nom indéfini dans `carres` (faux positif à
    # l'exécution : `carres` n'est plus appelée après) ; le tampon reste rendu dès la fin du départ, comme avant
    tampon = None
    C = X[centres].copy()
    large = n * K * X.shape[1] > 4_000_000
    xx = (X * X).sum(axis=1)[:, None] if large else None   # lot ONC : calculé une fois, identique à chaque tour
    etiquettes = None
    for _ in range(ONC_ITERATIONS):
        dist = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2) if not large else (
            xx + (C * C).sum(axis=1)[None, :] - 2.0 * (X @ C.T))
        nouvelles = dist.argmin(axis=1)
        if np.bincount(nouvelles, minlength=K).min() == 0:   # lot ONC : la boucle des groupes vidés, seulement s'il y en a
            for k in range(K):
                if not (nouvelles == k).any():
                    tailles = np.bincount(nouvelles, minlength=K)
                    candidats = np.where(tailles[nouvelles] > 1)[0]
                    loin = int(candidats[dist[candidats, nouvelles[candidats]].argmax()])
                    nouvelles[loin] = k
        if etiquettes is not None and (nouvelles == etiquettes).all():
            break
        etiquettes = nouvelles
        ordre = np.argsort(etiquettes, kind="stable")      # lot ONC : les membres de chaque groupe, en ordre croissant
        bornes = np.concatenate(([0], np.cumsum(np.bincount(etiquettes, minlength=K))))
        C = np.array([X[ordre[bornes[k]:bornes[k + 1]]].mean(axis=0) for k in range(K)])
    return etiquettes


def _silhouettes(Dx, etiquettes):
    """Rend la silhouette de chaque point (Rousseeuw, 1987), sur une matrice de distances.

    ① RÔLE — La mesure de qualité d'une partition dans ONC.
    ② CONTEXTE D'APPEL — `_onc_base`, `_onc`.
    ③ ENTRÉE — `Dx` : distances n × n · `etiquettes` : n étiquettes.
    ④ CONDITIONS D'ENTRÉE — numpy ; au moins deux groupes.
    ⑤ SORTIE — UNE valeur : tableau de n silhouettes entre −1 et 1.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque point : a = distance moyenne aux AUTRES points de son groupe ; b = la plus petite
      distance moyenne aux points d'un autre groupe ; s = (b − a) ÷ max(a, b), 0 si ce maximum est nul ; un point seul
      dans son groupe vaut 0. Lot ONC (02-12-2026) : calcul par tableaux, chaque nombre étant le même quotient, le
      même minimum et la même différence que dans l'ancienne boucle par point ; égalité au bit près (E8a).
    ⑦ UNITÉ — sans unité.
    ⑧ POURQUOI — López de Prado et Lewis (2019), section 8.1 : « we utilize the silhouette score introduced by
      Rousseeuw [1987] » ; la convention 0 pour un point seul est celle de Rousseeuw.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError s'il y a moins de deux groupes (l'ancienne boucle levait la même,
      par « min » d'une liste vide).
      [sort: non]
    """
    import numpy as np
    labs = np.asarray(etiquettes)
    uniques, pos = np.unique(labs, return_inverse=True)   # lot ONC : `pos` sans « uniques.index » (O(n·K) en Python)
    pos = pos.ravel()
    n, K = len(labs), len(uniques)
    if K < 2:
        raise ValueError("silhouettes : au moins deux groupes exigés")
    ordre = np.argsort(pos, kind="stable")                # membres de chaque groupe, en ordre croissant
    bornes = np.concatenate(([0], np.cumsum(np.bincount(pos, minlength=K))))
    sommes = np.stack([Dx[:, ordre[bornes[j]:bornes[j + 1]]].sum(axis=1) for j in range(K)], axis=1)
    tailles = np.diff(bornes).astype(float)
    # lot ONC : la boucle par point devient un calcul par tableau ; chaque nombre est le MÊME quotient, la même
    # comparaison, la même différence que dans la boucle (épreuve E8 : au bit près)
    ti = tailles[pos]
    lignes = np.arange(n)
    with np.errstate(divide="ignore", invalid="ignore"):
        a = sommes[lignes, pos] / (ti - 1.0)
        moy = sommes / tailles[None, :]
        moy[lignes, pos] = np.inf
        b = moy.min(axis=1)
        m = np.maximum(a, b)
        s = np.where(m <= 0, 0.0, (b - a) / m)
    s[ti <= 1] = 0.0
    return s


def _qualite(s):
    """Rend la qualité d'un ensemble de silhouettes : moyenne ÷ écart-type (le « t » des silhouettes).

    ① RÔLE — Le critère de choix d'ONC.
    ② CONTEXTE D'APPEL — `_onc_base`, `_onc`.
    ③ ENTRÉE — `s` : tableau de silhouettes.
    ④ CONDITIONS D'ENTRÉE — au moins une valeur.
    ⑤ SORTIE — UNE valeur : un nombre réel, ou ±inf si l'écart-type est nul et la moyenne non nulle, 0 si les deux
      sont nuls.
      [rend: 1]
    ⑥ TRAITEMENT — moyenne ÷ écart-type (numpy, écart-type de population, comme la référence des auteurs).
    ⑦ UNITÉ — sans unité.
    ⑧ POURQUOI — López de Prado et Lewis (2019), annexe A.1 : la qualité est la moyenne des silhouettes divisée par
      leur écart-type, « the t-value of the silhouette scores ».
    ⑨ CE QUI CLOCHE — L'infini (silhouettes toutes égales et non nulles : groupes parfaitement séparés) est un choix
      technique d'ici : il classe cette partition au-dessus de toute autre.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    m, e = float(np.mean(s)), float(np.std(s))
    if e > 0:
        return m / e
    return 0.0 if m == 0 else (float("inf") if m > 0 else float("-inf"))


def _onc_base(D, Dx, plafond, rng):
    """Rend la meilleure partition de base d'ONC : k-moyennes répétés pour K de 2 à `plafond`, gardé au meilleur « t ».

    ① RÔLE — Le premier étage d'ONC (« base clustering »).
    ② CONTEXTE D'APPEL — `_onc`.
    ③ ENTRÉE — `D` : distances de corrélation m × m, D = √((1 − R) ÷ 2) · `Dx` : distances entre les lignes de D
      (`_distances_entre_lignes(D)`) · `plafond` : le plus grand K essayé · `rng` : générateur numpy.
    ④ CONDITIONS D'ENTRÉE — m ≥ 3 ; 2 ≤ plafond ≤ m − 1 ; D et Dx calculés par `_onc` sur la même matrice R.
    ⑤ SORTIE — DEUX valeurs : la liste des groupes (listes de positions 0..m−1) et le tableau des silhouettes.
      [rend: 2]
    ⑥ TRAITEMENT — pour chaque essai (ONC_ESSAIS) et chaque K de 2 à `plafond` : k-moyennes sur
      les lignes de D, silhouettes sur la distance entre lignes de D, qualité ; on garde la meilleure qualité
      (strictement meilleure : à égalité, la première trouvée).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — López de Prado et Lewis (2019), section 8.1 et annexe A.1 : deux boucles (K, puis les départs), « we
      select the clustering with the highest q ».
    ⑨ CE QUI CLOCHE — K = 1 n'est jamais essayé (la silhouette n'existe pas pour un seul groupe) : ONC rend toujours au
      moins deux groupes. Coût : ONC_ESSAIS × (plafond − 1) k-moyennes sur une matrice m × m — MESURÉ au lot ONC
      (02-12-2026, séries fictives, machine locale à 2 cœurs) : 2 695 versions, plafond 10 : 23 à 72 s ; 20 : 109 à
      131 s ; 30 : 224 s. Sans plafond (m − 1), le coût croît comme m⁴ : 200 versions 25 à 34 s, 2 695 hors de portée.
    ⑩ EFFET — Fait avancer `rng`.
    ⑪ TERMINAISON — Boucles bornées ; rend la main.
      [sort: non]
    """
    import numpy as np
    meilleur = None
    for _ in range(ONC_ESSAIS):
        for K in range(2, plafond + 1):
            lab = _k_moyennes(D, K, rng)
            s = _silhouettes(Dx, lab)
            q = _qualite(s)
            if meilleur is None or q > meilleur[0]:
                meilleur = (q, lab, s)
    _, lab, s = meilleur
    groupes = [np.flatnonzero(lab == u).tolist() for u in np.unique(lab)]   # lot ONC : sans boucle Python O(m·K)
    return groupes, s


def _onc(R, plafond, rng):
    """Rend les groupes d'ONC (positions 0..m−1) : la base, puis la reprise des groupes de qualité sous la moyenne.

    ① RÔLE — L'algorithme ONC entier (« optimal number of clusters ») sur une matrice de corrélation.
    ② CONTEXTE D'APPEL — `regrouper_en_disant_la_methode` ; lui-même, sur un sous-ensemble.
    ③ ENTRÉE — `R` : corrélation m × m · `plafond` : le plus grand K, ou None (m − 1) · `rng` : générateur numpy.
    ④ CONDITIONS D'ENTRÉE — numpy ; corrélations finies.
    ⑤ SORTIE — UNE valeur : la liste des groupes, chacun une liste de positions.
      [rend: 1]
    ⑥ TRAITEMENT — ① m ≤ 2 : chaque version seule (aucun K entre 2 et m − 1) · ② la base (`_onc_base`) · ③ qualité de
      chaque groupe (moyenne ÷ écart-type de ses silhouettes) ; les groupes SOUS la moyenne de ces qualités sont à
      reprendre ; moins de deux → la base est rendue · ④ sinon, ONC refait sur les seules versions de ces groupes ;
      la partition neuve = groupes gardés + groupes refaits, silhouettes recalculées sur toutes les versions ; elle est
      gardée si la moyenne de ses qualités de groupe DÉPASSE la moyenne des qualités des groupes repris, sinon la base.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — López de Prado et Lewis (2019), section 8.1 et annexe A.2 : « Those clusters with quality greater or
      equal than average remain unchanged » ; les autres sont reclassés, et le résultat neuf n'est gardé que s'il
      améliore la qualité.
    ⑨ CE QUI CLOCHE — ① La comparaison de l'étape ④ (moyenne de la partition neuve contre moyenne des seuls groupes
      repris) suit la référence des auteurs telle que comprise ici ; non confrontée à leur code ligne à ligne. ② m ≤ 2
      → chaque version seule : convention d'ici (prudente : N le plus grand), ONC ne dit rien de ce cas.
      ③ ÉCART À LA SOURCE relevé au lot ONC (02-12-2026), NON TRANCHÉ : la version SSRN de l'article (« This
      version » du 01-11-2018, annexe A.2, page 16) écrit `if len(redoClusters)<=2:` — la base est rendue quand DEUX
      groupes ou moins sont sous la moyenne ; ce code ne la rend qu'à UN ou moins (`len(reprendre) <= 1`). La même
      version écrit `if newTstatMean<=meanRedoTstat:` (base gardée), conforme à l'étape ④. Non corrigé ici : le
      changement modifierait les groupes ; à consigner au BACKLOG par le Chat. ④ Le plafond est appliqué à chaque
      étage (min(plafond, m − 1)) ; la version SSRN passe `corrTmp.shape[1]-1` à l'étage imbriqué (sans plafond).
    ⑩ EFFET — Fait avancer `rng`.
    ⑪ TERMINAISON — Chaque appel imbriqué porte sur un sous-ensemble STRICT (des groupes sous la moyenne ne peuvent
      pas être tous les groupes) : la récursion finit.
      [sort: non]
    """
    import numpy as np
    m = R.shape[0]
    if m <= 2:
        return [[i] for i in range(m)]
    pl = m - 1 if plafond is None else max(2, min(plafond, m - 1))
    D = np.sqrt(np.clip((1.0 - R) / 2.0, 0.0, None))
    Dx = _distances_entre_lignes(D)                    # lot ONC : calculées une fois, servent aussi à l'étape ④
    groupes, s = _onc_base(D, Dx, pl, rng)
    qual = [_qualite(s[g]) for g in groupes]
    moyenne = float(np.mean(qual))
    reprendre = [j for j, q in enumerate(qual) if q < moyenne]
    if len(reprendre) <= 1:
        return groupes
    pos = [i for j in reprendre for i in groupes[j]]
    sous = _onc(R[np.ix_(pos, pos)], plafond, rng)
    neufs = [groupes[j] for j in range(len(groupes)) if j not in reprendre] + [[pos[i] for i in g] for g in sous]
    lab = np.zeros(m, dtype=int)
    for j, g in enumerate(neufs):
        lab[g] = j
    s2 = _silhouettes(Dx, lab)
    q_neuve = float(np.mean([_qualite(s2[g]) for g in neufs]))
    q_reprise = float(np.mean([qual[j] for j in reprendre]))
    return neufs if q_neuve > q_reprise else groupes


# LOT ONC-ECLATE (09-12-2026) : le risque global des liens entre versions n'est PLUS écrit ici (R-708, « deux écritures
# d'une même chose divergent toujours ») : `regrouper_en_disant_la_methode` le lit à la loi par `risque_global`, sur la
# racine du dépôt qui porte ce programme (réparation R-a, avis du superviseur R-759 du 09-12-2026 vers 21h).
RACINE_DU_PROGRAMME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _rangs_moyens(X):
    """Rend, ligne par ligne, les rangs de X, les ex aequo recevant la moyenne de leurs rangs.

    ① RÔLE — Préparer la corrélation de SPEARMAN (corrélation de Pearson des rangs) de `liens_significatifs`.
    ② CONTEXTE D'APPEL — `liens_significatifs`.
    ③ ENTRÉE — `X` : tableau numpy m × T de nombres finis.
    ④ CONDITIONS D'ENTRÉE — numpy ; T ≥ 1.
    ⑤ SORTIE — UNE valeur : tableau m × T de rangs de 1 à T (flottants ; des ex aequo partagent leur rang moyen).
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque ligne : tri stable ; les valeurs égales forment un bloc ; chaque bloc reçoit la moyenne
      de ses rangs (premier + dernier) ÷ 2.
    ⑦ UNITÉ — Un rang, sans unité.
    ⑧ POURQUOI — Les gains d'une version sont CREUX (C5 : médiane 91 % de jours sans opération, mesure du superviseur
      du 09-12-2026) : tous les jours à zéro sont ex aequo ; le rang moyen est la convention de la corrélation de
      Spearman avec ex aequo.
    ⑨ CE QUI CLOCHE — Boucle Python sur les lignes : environ m tris de T valeurs (2 450 × 407 : de l'ordre de la
      seconde, non mesuré à part).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Boucle bornée par m ; rend la main.
      [sort: non]
    """
    import numpy as np
    m, T = X.shape
    rangs = np.empty((m, T), dtype=float)
    for i in range(m):
        ordre = np.argsort(X[i], kind="mergesort")
        trie = X[i][ordre]
        debut_de_bloc = np.r_[True, trie[1:] != trie[:-1]]
        bloc = np.cumsum(debut_de_bloc) - 1
        premiers = np.flatnonzero(debut_de_bloc)
        derniers = np.r_[premiers[1:], T] - 1
        moyen = (premiers + derniers) / 2.0 + 1.0
        rangs[i, ordre] = moyen[bloc]
    return rangs


def _liens_de_spearman(X, risque):
    """Rend la matrice des liens de SPEARMAN : deux versions sont liées si leur corrélation de rangs est significativement > 0.

    ① RÔLE — Le premier des deux tests d'un lien (lot ONC-ECLATE) : la corrélation de Spearman des gains, z de Fisher,
      au risque global `risque` pour l'ensemble des paires (Bonferroni). `liens_significatifs` n'en garde que les liens
      AUSSI significatifs par le chevauchement des jours actifs (réparation R-a).
    ② CONTEXTE D'APPEL — `liens_significatifs` ; les épreuves tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py
      (E6 : propriété « les liens R-a sont un sous-ensemble de ceux-ci », calibrages des bancs nuls).
    ③ ENTRÉE — `X` : tableau numpy m × T des gains des versions vivantes (aucune ligne constante) · `risque` : le risque
      global des liens, une probabilité dans ]0, 1[ (lue à la loi par l'appelant, jamais écrite ici).
    ④ CONDITIONS D'ENTRÉE — numpy ; nombres finis ; aucune ligne constante (une ligne constante n'a pas de rang
      variable : sa corrélation serait indéfinie, et la comparaison d'un NaN rend « pas de lien »).
    ⑤ SORTIE — UNE valeur : tableau booléen m × m, symétrique, diagonale fausse.
      [rend: 1]
    ⑥ TRAITEMENT — ① m < 2 ou T ≤ 3 → aucun lien (la statistique exige T − 3 > 0) · ② rangs moyens de chaque ligne
      (`_rangs_moyens`), corrélation de Pearson des rangs = Spearman (`numpy.corrcoef`) · ③ z de Fisher :
      atanh(ρs) × √(T − 3) (formule de la décision du 09-12-2026), ρs borné à ± (1 − 1e-12) · ④ seuil : le quantile
      1 − risque ÷ P de la loi normale, P = m(m − 1) ÷ 2 paires (unilatéral : seule une ressemblance POSITIVE lie deux
      essais) · ⑤ lien si z > seuil ; diagonale fausse.
    ⑦ UNITÉ — Corrélation sans unité ; risque : probabilité.
    ⑧ POURQUOI — DÉFAUT ONC-2 (RELU de Cowork, 09-12-2026 18h55) : sur 60 versions INDÉPENDANTES, ONC rend 2 groupes
      (il n'essaie jamais K = 1 et coupe le bruit en deux paquets ; corrélation interne mesurée 0,008), et la meilleure
      de 60 versions de pur hasard passait le Sharpe dégonflé (0,954 avec N = 2 contre 0,485 avec N = 60, mesure de
      Cowork). Bailey et López de Prado (2014) comptent N ESSAIS INDÉPENDANTS : deux versions sans lien sont deux
      essais. Le lien est un test CONTRE ZÉRO, de seuil CALCULÉ par le risque global et le nombre de paires — pas un
      seuil de corrélation choisi. SPEARMAN ET NON PEARSON (condition du superviseur R-759 du 09-12-2026) : sur des
      gains creux, le z de Fisher de Pearson est faux — mesure du superviseur sur un banc nul de 2 000 séries (9 % de
      jours actifs, loi de Student à 3 degrés) : 2 881 faux liens au seuil Bonferroni avec Pearson pour 0,05 attendu,
      2 avec Spearman. DEPUIS LA RÉPARATION R-a, le chevauchement retire aussi ces faux liens de Pearson sur des séries
      creuses ; Spearman reste nécessaire sur des séries DENSES à queues épaisses, où le chevauchement est forcé et ne
      filtre rien — MESURÉ au lot (09-12-2026, 400 séries nulles × 407 séances, Student 2,5 degrés, graines 1 / 2 / 3) :
      Pearson 28 / 30 / 23 faux liens, Spearman 0 / 0 / 0 (épreuve E6.8).
    ⑨ CE QUI CLOCHE — ① SEUL, CE TEST EST INDULGENT SUR DES SÉRIES TRÈS CREUSES : la loi du z de Fisher pour Spearman
      est asymptotique et tombe quand presque tous les jours sont ex aequo à zéro. MESURÉ AU LOT (09-12-2026, avant
      20h50) : 400 séries nulles de 407 séances (graine 7) : 586 faux liens à 1 % de jours actifs (N = 40 au lieu de
      400), 115 à 2 % (N = 297), 27 à 3 % (N = 376), 4 à 5 % (N = 397), 1 à 9 %, pour 0,05 attendu ; C5 permuté (marges
      réelles) : 17 à 18 faux liens (mesure de l'auteur du lot) ; dans C5, 415 versions sur 2 450 (17 %) ont au plus
      20 jours actifs sur 407. C'est pourquoi `liens_significatifs` exige AUSSI le chevauchement (réparation R-a).
      ② Deux matrices m × m de plus (rangs corrélés, z) : à 10 000 versions, environ 800 Mo chacune, non mesuré.
      ③ La variance de Fieller, Hartley et Pearson (1957) pour le z de Spearman (diviser T − 3 par 1,06) n'est PAS
      appliquée — MESURÉ au lot (banc nul ci-dessus, 1 / 2 / 3 % de jours actifs) : 549 / 103 / 21 faux liens au lieu
      de 586 / 115 / 27, sans effet utile ; question CLOSE (décision du superviseur R-759 du 09-12-2026 vers 21h).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    m, T = X.shape
    liens = np.zeros((m, m), dtype=bool)
    if m < 2 or T <= 3:
        return liens
    with np.errstate(invalid="ignore", divide="ignore"):
        rs = np.corrcoef(_rangs_moyens(X))
    rs = np.clip(rs, -1.0 + 1e-12, 1.0 - 1e-12)
    z = np.arctanh(rs) * np.sqrt(T - 3)
    seuil = NormalDist().inv_cdf(1.0 - risque / (m * (m - 1) / 2.0))
    liens = z > seuil
    np.fill_diagonal(liens, False)
    return liens


def chevauchement_minimal(a, b, T, seuil):
    """Rend M(a, b) : le plus petit nombre de jours actifs COMMUNS que le hasard n'atteint qu'avec une probabilité < seuil.

    ① RÔLE — Le second test d'un lien (réparation R-a du lot ONC-ECLATE) : deux versions actives `a` et `b` jours sur
      `T` séances, leurs jours actifs placés au hasard (jours permutés), ont un nombre de jours communs de loi
      HYPERGÉOMÉTRIQUE ; M est le plus petit k tel que P(au moins k jours communs) < `seuil`.
    ② CONTEXTE D'APPEL — `liens_significatifs` (une fois par couple distinct de nombres de jours actifs) ; l'épreuve E6
      (confrontation à un calcul exact en fractions sur de petits cas).
    ③ ENTRÉE — `a`, `b` : nombres de jours actifs (entiers de 0 à T) · `T` : nombre de séances (entier ≥ 1) ·
      `seuil` : la probabilité à ne pas atteindre (dans ]0, 1[ ; `liens_significatifs` passe risque ÷ P).
    ④ CONDITIONS D'ENTRÉE — 0 ≤ a ≤ T, 0 ≤ b ≤ T, entiers.
    ⑤ SORTIE — UNE valeur : un entier. 0 quand le chevauchement est FORCÉ (le plus petit et le plus grand chevauchement
      possibles sont égaux : il ne dit rien, le test ne s'applique pas) ; min(a, b) + 1 (inatteignable : aucun lien
      possible) quand même le chevauchement total n'est pas assez rare ; sinon le M cherché.
      [rend: 1]
    ⑥ TRAITEMENT — ① bornes du chevauchement : de max(0, a + b − T) à min(a, b) ; égales → 0 · ② logarithme de chaque
      probabilité, log C(a, k) + log C(T − a, b − k) − log C(T, b) (`math.lgamma`, calcul exact, sans scipy) ·
      ③ queues P(≥ k) cumulées depuis le haut en logarithmes (`numpy.logaddexp.accumulate`) · ④ le premier k dont la
      queue est < seuil ; aucun → min(a, b) + 1.
    ⑦ UNITÉ — Un nombre de séances.
    ⑧ POURQUOI — Les faux liens de Spearman sur des séries très creuses (⑨ ① de `_liens_de_spearman`) viennent de
      quelques jours actifs qui tombent ensemble par hasard ; le superviseur R-759 (09-12-2026 vers 21h, réparation
      jugée DE FOND) exige que le chevauchement lui-même dépasse le hasard, au même risque Bonferroni. Calculé
      EXACTEMENT par paire de nombres (a, b), pas par une approximation : le seuil est très petit (0,05 ÷ 3 000 025
      paires pour C5, environ 1,7e-8). Le cas FORCÉ (une version active toutes les séances) rend 0 : la décision ne le
      traite pas — sans cette exception, deux familles DENSES (aucun jour à zéro) ne seraient jamais liées (12 × 5
      denses → 60 groupes au lieu de 12), alors que Spearman y est fiable ; écart à la décision DIT au A_RELIRE.
    ⑨ CE QUI CLOCHE — ① Les permutations supposent les jours INTERCHANGEABLES ; des jours actifs groupés par régime de
      marché gonflent le chevauchement réel : M reste alors côté INDULGENT par rapport au vrai, jamais en dessous
      d'aujourd'hui (les liens retenus sont un sous-ensemble des liens de Spearman, hors série entière identique, A-1369 et A-1373). ② Effet de seuil près du cas
      forcé : une version active 404 jours sur 407 n'est presque jamais liée (il faudrait que ses 3 jours inactifs
      coïncident), une active 407 jours l'est par Spearman seul — écart côté SÉVÈRE, non mesuré sur C5 (aucune version
      de C5 n'est active plus de 77 % des séances, mesuré au témoin). ③ Logarithmes en flottants : un k dont la queue
      est à quelques ulp du seuil peut basculer ; sans effet mesuré.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Boucle bornée par min(a, b) − max(0, a + b − T) + 1 ≤ T + 1 termes ; rend la main.
      [sort: non]
    """
    import numpy as np
    bas, haut = max(0, a + b - T), min(a, b)
    if bas == haut:
        return 0
    k = np.arange(bas, haut + 1)
    lg = math.lgamma          # log C(n, j) = lg(n + 1) − lg(j + 1) − lg(n − j + 1)
    total = lg(T + 1) - lg(b + 1) - lg(T - b + 1)
    lp = np.array([(lg(a + 1) - lg(x + 1) - lg(a - x + 1)) + (lg(T - a + 1) - lg(b - x + 1) - lg(T - a - b + x + 1))
                   - total for x in map(int, k)])
    queue = np.logaddexp.accumulate(lp[::-1])[::-1]
    sous = np.flatnonzero(queue < math.log(seuil))
    return int(k[sous[0]]) if sous.size else haut + 1


def seuils_de_kendall(n_max, seuil):
    """Rend crit(n) pour n de 0 à `n_max` : le plus grand nombre d'inversions I tel que P(I ≤ i) < `seuil` sous le hasard.

    ① RÔLE — Le troisième test d'un lien (consigne du superviseur R-759 du 10-12-2026, 03h17-03h50, défaut ONC-9 ;
      BACKLOG A-1368) : sur n jours communs, deux versions sans lien ont un ordre des gains indépendant ; le nombre I
      de paires de jours mal ordonnées (inversions) suit alors la loi EXACTE des inversions d'une permutation au
      hasard (nombres de Mahonian). crit(n) est la borne au-dessous de laquelle ce hasard est plus rare que `seuil`.
    ② CONTEXTE D'APPEL — `liens_significatifs` (une fois par appel, jusqu'au plus grand nombre de jours communs des
      paires candidates) ; l'épreuve E8c (confrontation à l'énumération des permutations et au calcul en fractions).
    ③ ENTRÉE — `n_max` : entier ≥ 0, le plus grand nombre de jours communs à couvrir · `seuil` : probabilité dans
      ]0, 1[ (`liens_significatifs` passe risque ÷ P).
    ④ CONDITIONS D'ENTRÉE — numpy.
    ⑤ SORTIE — UNE valeur : une liste de `n_max` + 1 entiers ; l'élément n vaut crit(n), ou −1 quand aucun i ne
      convient (même I = 0 n'est pas assez rare : n trop petit, aucun lien possible).
      [rend: 1]
    ⑥ TRAITEMENT — ① n = 0 et n = 1 : une seule valeur possible, I = 0 de probabilité 1 → −1 · ② récurrence EN
      PROBABILITÉS : la loi à n jours est la moyenne de n copies de la loi à n − 1 jours décalées de 0 à n − 1
      (le n-ième jour ajoute de 0 à n − 1 inversions, chacune avec la probabilité 1 ÷ n), calculée par une somme
      cumulée et une différence · ③ fonction de répartition par somme cumulée ; crit(n) = (premier i où elle atteint
      `seuil`) − 1 (`numpy.searchsorted`).
    ⑦ UNITÉ — Un nombre de paires de jours.
    ⑧ POURQUOI — DÉFAUT ONC-9 (RELU de Cowork du 10-12-2026, 03h00) : des versions de pur hasard actives les MÊMES jours
      passent le chevauchement (il est réel) et le z de Fisher de Spearman (√(T − 3), T toutes les séances) les lie,
      alors que l'échantillon utile n'est que de n jours communs : 200 versions → N = 2, et la meilleure passait le
      Sharpe dégonflé. Le superviseur R-759 exige une loi EXACTE sur les jours communs, sans scipy (absent du circuit
      GitHub), et une propriété calculée — jamais un nombre de jours minimal écrit dans le code. Le cas « aucun i
      possible » (crit = −1) est la décision A-1368 (10-12-2026, application de A-666, Jean-Luc le 31-10-2026 à 15h51,
      « une version est équivalent à une nouvelle stratégie », et de la décision n°109 du 01-11-2026 à 13h23, « Le
      plus sévère des deux pour chaque garde-fou ») : une version trop peu active pour être rattachée à une autre par
      un test valide compte pour un essai à part.
    ⑨ CE QUI CLOCHE — ① La loi suppose les jours sans ex aequo ; `liens_significatifs` compte un ex aequo CONTRE le
      lien, ce qui rend le test plus sévère que la loi (jamais plus indulgent). ② Probabilités en flottants : très
      petites (1 ÷ n! sous-dépasse vers 0 au-delà de n ≈ 170), mais elles sont alors très au-dessous du seuil et la
      comparaison reste juste ; un i dont la répartition est à quelques ulp du seuil peut basculer (E8c le confronte
      aux fractions exactes pour n ≤ 12, sans écart). ③ Mémoire : n_max (n_max − 1) ÷ 2 + 1 flottants (407 séances :
      environ 83 000).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Boucle bornée par `n_max` ; rend la main.
      [sort: non]
    """
    import numpy as np
    crit = [-1] * (int(n_max) + 1)
    loi = np.array([1.0])
    for n in range(2, int(n_max) + 1):
        cumul = np.concatenate(([0.0], np.cumsum(np.concatenate((loi, np.zeros(n - 1))))))
        haut = np.arange(1, len(loi) + n)
        loi = (cumul[haut] - cumul[np.maximum(haut - n, 0)]) / n
        crit[n] = int(np.searchsorted(np.cumsum(loi), seuil, side="left")) - 1
    return crit


def inversions_sur_les_jours_communs(X, paires, lot=4_000_000):
    """Rend, pour chaque paire de versions, n (jours actifs communs) et I (paires de ces jours CONTRE le lien).

    ① RÔLE — Mesurer la statistique du test de Kendall de `liens_significatifs` (consigne du superviseur R-759 du
      10-12-2026, défaut ONC-9) sur les SEULS jours où les deux versions sont actives.
    ② CONTEXTE D'APPEL — `liens_significatifs`, sur les seules paires déjà liées par Spearman ET le chevauchement ;
      l'épreuve E8d.
    ③ ENTRÉE — `X` : tableau numpy m × T des gains · `paires` : tableau d'entiers k × 2 (indices de lignes de X) ·
      `lot` : le nombre d'éléments d'un tableau de travail (paires × n × n), pour borner la mémoire.
    ④ CONDITIONS D'ENTRÉE — numpy ; nombres finis. Un jour ACTIF est un jour de gain non nul (comme `chevauchement_minimal`).
    ⑤ SORTIE — DEUX valeurs : deux tableaux d'entiers de longueur k, n et I, dans l'ordre de `paires`.
      [rend: 2]
    ⑥ TRAITEMENT — ① jours communs de chaque paire (X ≠ 0 des deux côtés), n = leur nombre · ② les paires de même n
      traitées ensemble, par paquets d'au plus `lot` éléments : gains des jours communs dans l'ordre des séances,
      signes des écarts de chaque couple de jours pour chacune des deux versions · ③ I = nombre de couples de jours
      (a < b) dont le produit des signes est ≤ 0 : discordants, ET ex aequo en x ou en y — un ex aequo compte CONTRE
      le lien.
    ⑦ UNITÉ — n : des séances ; I : des paires de séances.
    ⑧ POURQUOI — Le superviseur R-759 (10-12-2026) : l'échantillon utile de deux versions creuses est le nombre de
      jours communs, pas T ; un ex aequo n'apporte aucune preuve d'ordre commun, il ne peut donc pas plaider pour le
      lien (sinon deux séries constantes par paliers se lieraient sans aucune preuve, cas E8d).
    ⑨ CE QUI CLOCHE — ① Coût en n² par paire (tableaux paires × n × n) : MESURÉ sur C5 (385 012 paires candidates,
      n de 5 à 311, médiane 28) dans la durée de `liens_significatifs`, voir son ⑨. ② Un jour actif dont le gain vaut
      exactement zéro compte comme inactif (même convention que le chevauchement).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Boucles bornées par le nombre de valeurs distinctes de n et le nombre de paquets ; rend la main.
      [sort: non]
    """
    import numpy as np
    paires = np.asarray(paires, dtype=np.int64).reshape(-1, 2)
    k = len(paires)
    n = np.zeros(k, dtype=np.int64)
    inv = np.zeros(k, dtype=np.int64)
    if k == 0:
        return n, inv
    A = X != 0
    for debut in range(0, k, 20000):
        p = paires[debut:debut + 20000]
        n[debut:debut + 20000] = (A[p[:, 0]] & A[p[:, 1]]).sum(axis=1)
    for v in np.unique(n):
        v = int(v)
        if v < 2:
            continue
        ou = np.flatnonzero(n == v)
        haut = np.triu(np.ones((v, v), dtype=bool), 1)
        par = max(1, lot // (v * v))
        for debut in range(0, len(ou), par):
            q = ou[debut:debut + par]
            i, j = paires[q, 0], paires[q, 1]
            communs = A[i] & A[j]
            x = X[i][communs].reshape(len(q), v)
            y = X[j][communs].reshape(len(q), v)
            sx = np.sign(x[:, :, None] - x[:, None, :]).astype(np.int8)
            sy = np.sign(y[:, :, None] - y[:, None, :]).astype(np.int8)
            contre = (sx * sy <= 0) & haut
            inv[q] = contre.sum(axis=(1, 2))
    return n, inv


def liens_par_gains_identiques(X):
    """Rend la matrice des paires de versions dont la SÉRIE ENTIÈRE est identique : mêmes jours de trade, mêmes gains au centime.

    ① RÔLE — La preuve d'identité de A-1373 (qui précise A-1369) : deux versions dont les jours actifs sont EXACTEMENT
      les mêmes et dont le gain arrondi au centime est le même CHAQUE séance, du premier au dernier jour, avec au moins
      un jour actif, sont le MÊME essai ; `liens_significatifs` les lie après le test exact de Kendall, quel que soit le
      nombre de jours actifs. Toute autre paire n'est pas liée par ici.
    ② CONTEXTE D'APPEL — `liens_significatifs` ; les épreuves E8e et E6.5 / E6.6 de
      tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py.
    ③ ENTRÉE — `X` : tableau numpy m × T des gains EN EUROS, une ligne par version, une colonne par séance.
    ④ CONDITIONS D'ENTRÉE — numpy ; nombres finis ; gains en euros (le juge passe les gains des 70 % en euros,
      ⑦ de `JUGER_UNE_FICHE._donnees_du_sharpe_de_l_envoi`). Un jour ACTIF est un jour de gain non nul.
    ⑤ SORTIE — UNE valeur : tableau booléen m × m, symétrique, diagonale fausse.
      [rend: 1]
    ⑥ TRAITEMENT — ① jours actifs (gain ≠ 0) et gains arrondis au centime (`numpy.rint` de gains × 100) de chaque
      version · ② une clé par version : ses jours actifs suivis de ses centimes, sur les T séances · ③ versions de même
      clé = même étiquette (`numpy.unique` par lignes) · ④ liées = même étiquette ET au moins un jour actif.
    ⑦ UNITÉ — Euros ; jours : des séances.
    ⑧ POURQUOI — A-1373, décision de Jean-Luc du 10-12-2026 à 12h41 (« 1 », à la question « 1. Série entière identique
      (recommandé) : mêmes jours, mêmes gains […] · 2. Garder « jours communs » ») : deux versions ne comptent pour UN
      SEUL essai que si leur série entière est identique. Elle précise A-1369 (décision du 10-12-2026 à 08h53, « Oui et
      tu le document en total autoportance aux bons endroits ») dont la formulation « chaque jour où elles ont toutes
      deux une opération » venait du Chat : codée ainsi, deux versions DIFFÉRENTES qui ne partageaient qu'UN trade
      (forcément de même gain ce jour-là) étaient liées, et des versions tirées au hasard dans un même flux de trades
      PASSAIENT le contrôle 1 (12 cas sur 12, défaut B1 du relecteur neuf du 10-12-2026, pointe ea41f15c8). Exemple
      réel MESURÉ le 10-12-2026 sur le témoin de C5 : C5E10-OBS-V1-E01-0389 et -0444 (prise de bénéfice 3 %, horizon
      5 séances, univers VIE) ne diffèrent que par le stop, 1,5 % contre 2 %, que le cours n'a jamais touché : mêmes
      19 jours de trade, mêmes gains — deux photocopies d'un même billet.
    ⑨ CE QUI CLOCHE — ① Sur des gains qui ne sont PAS en euros (des fractions, par exemple 0,012), l'arrondi au
      centime confond des valeurs différentes : l'unité est une condition d'entrée, non vérifiée ici. ② Deux versions
      qui ne diffèrent que d'un centime un seul jour ne sont pas liées : c'est voulu (A-1373, « ne regrouper que des
      copies parfaites ») ; une différence d'arrondi de calcul flottant au demi-centime pourrait séparer deux copies
      (non observé sur C5 : 8 760 paires de copies, 298 groupes, MESURÉ le 10-12-2026). ③ Mémoire : une clé de 2 × T
      entiers par version et une matrice m × m de booléens (C5 : 2 450 × 814 et 2 450 × 2 450).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Aucune boucle Python ; rend la main.
      [sort: non]
    """
    import numpy as np
    X = np.asarray(X, dtype=float)
    actifs = X != 0
    centimes = np.rint(X * 100.0).astype(np.int64)
    cle = np.concatenate([actifs.astype(np.int64), centimes], axis=1)
    _u, etiquettes = np.unique(cle, axis=0, return_inverse=True)
    etiquettes = np.asarray(etiquettes).ravel()
    identiques = (etiquettes[:, None] == etiquettes[None, :]) & actifs.any(axis=1)[:, None]
    np.fill_diagonal(identiques, False)
    return identiques


def liens_significatifs(X, risque):
    """Rend la matrice des LIENS : (Spearman ET chevauchement ET Kendall exact sur les jours communs) OU série entière identique.

    ① RÔLE — Dire, pour chaque paire de versions vivantes, si elles sont le MÊME essai : leurs gains se ressemblent
      PLUS que le hasard ne le ferait, au risque global `risque` pour l'ensemble des paires (Bonferroni), ou leur SÉRIE
      ENTIÈRE est identique (mêmes jours de trade, mêmes gains au centime, A-1373). C'est la propriété d'ÉCLATEMENT des groupes d'ONC (lot
      ONC-ECLATE). Un lien par ressemblance exige les TROIS : la corrélation de Spearman (`_liens_de_spearman`), un
      nombre de jours actifs communs au moins égal à M (`chevauchement_minimal`), et peu d'inversions d'ordre sur ces
      jours communs selon la loi exacte (`seuils_de_kendall`, `inversions_sur_les_jours_communs`). Un lien par
      identité vient de `liens_par_gains_identiques`.
    ② CONTEXTE D'APPEL — `regrouper_en_disant_la_methode` (plafond None) ; les épreuves
      tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py.
    ③ ENTRÉE — `X` : tableau numpy m × T des gains des versions vivantes, EN EUROS (aucune ligne constante) ·
      `risque` : le risque global des liens, une probabilité dans ]0, 1[, OBLIGATOIRE (lue à la loi par l'appelant,
      `risque_global` ; ce programme ne l'écrit nulle part, R-708).
    ④ CONDITIONS D'ENTRÉE — numpy ; nombres finis ; aucune ligne constante ; gains en euros (l'égalité au centime n'a
      de sens qu'en euros, ⑨ ① de `liens_par_gains_identiques`). Un jour ACTIF est un jour de gain non nul.
    ⑤ SORTIE — UNE valeur : tableau booléen m × m, symétrique, diagonale fausse ; INCLUS dans la réunion des liens de
      `_liens_de_spearman` et de `liens_par_gains_identiques` (aucun autre lien ajouté).
      [rend: 1]
    ⑥ TRAITEMENT — ① les liens de Spearman · ② m < 2 ou T ≤ 3 → ceux-ci (aucun) · ③ jours actifs de chaque version
      (gains ≠ 0) et jours communs de chaque paire (produit matriciel des indicatrices) · ④ M pour chaque couple
      distinct de nombres de jours actifs, au seuil risque ÷ P, P = m(m − 1) ÷ 2 (`chevauchement_minimal`) ·
      ⑤ candidats = lien de Spearman ET jours communs ≥ M · ⑥ sur les seuls candidats : n jours communs et I
      inversions (discordances ET ex aequo, `inversions_sur_les_jours_communs`) ; crit(n) par la loi exacte, une fois
      jusqu'au plus grand n (`seuils_de_kendall`) ; lien gardé si I ≤ crit(n) (crit = −1 : aucun lien) · ⑦ OU série
      entière identique : mêmes jours actifs et même gain au centime chaque séance, au moins un jour actif
      (`liens_par_gains_identiques`).
    ⑦ UNITÉ — Gains : euros ; jours : des séances ; risque : probabilité.
    ⑧ POURQUOI — Réparation R-a, jugée DE FOND par le superviseur R-759 (09-12-2026 vers 21h), décision du Chat sous la
      délégation de Jean-Luc du 06-12-2026 à 00h19 (« je te donne délégation sur les decisions qui seront données par
      l'expert ») : Spearman seul crée des faux liens sur des séries très creuses (⑨ ① de `_liens_de_spearman` : 586 /
      115 / 27 / 4 / 1 à 1 / 2 / 3 / 5 / 9 % de jours actifs, 17-18 sur C5 permuté), ce qui rendait le juge INDULGENT.
      LE TEST DE KENDALL (lot ONC-KENDALL, consigne du superviseur R-759 du 10-12-2026, 03h17-03h50) répare le défaut
      ONC-9 (RELU de Cowork du 10-12-2026 à 03h00) : des versions de pur hasard actives les MÊMES jours passaient le
      chevauchement (il est réel) et le z de Fisher de Spearman, calculé comme si l'échantillon faisait T séances alors
      qu'il n'en fait que n jours communs — 200 versions de hasard à 9 % → N = 2, la meilleure PASSAIT le Sharpe
      dégonflé (11 cas sur 18). La loi exacte des inversions sur les jours communs ne lie plus que ce qui est prouvé ;
      une version trop peu active pour qu'aucun test exact la rattache compte pour un essai à part : BACKLOG A-1368 du
      10-12-2026, application de la décision de Jean-Luc du 31-10-2026 à 15h51 (A-666, « une version est équivalent à
      une nouvelle stratégie ») et de la décision n°109 du 01-11-2026 à 13h23 (« Le plus sévère des deux pour chaque
      garde-fou »). L'IDENTITÉ (BACKLOG A-1369, décision de Jean-Luc du 10-12-2026 à 08h53, « Oui et tu le document
      en total autoportance aux bons endroits », PRÉCISÉE par A-1373, décision de Jean-Luc du 10-12-2026 à 12h41,
      « 1 » : série entière identique, mêmes jours, mêmes gains) : deux séries identiques au centime, jour pour jour, ne
      surviennent pas par hasard — l'identité EST la preuve, même sur peu de jours ; exemple réel MESURÉ le 10-12-2026
      sur le témoin de C5 : C5E10-OBS-V1-E01-0389 et -0444 ne diffèrent que par le stop (1,5 % contre 2 %), que le
      cours n'a jamais touché : mêmes 19 jours de trade, mêmes gains — deux photocopies d'un même billet, pas deux
      chances de gagner par hasard. L'identité sur les seuls jours COMMUNS (première écriture, mots du Chat) liait deux
      versions qui ne partageaient qu'un trade : défaut B1 du relecteur neuf du 10-12-2026, réparé. MESURÉ le
      10-12-2026 sur le témoin de C5 (épreuve E1) : 12 groupes avant le lot, 132 avec Kendall seul, 22 avec
      l'identité (8 760 paires de copies entières, 298 groupes de copies).
    ⑨ CE QUI CLOCHE — ① Voir ⑨ ① de `chevauchement_minimal` : jours supposés interchangeables ; des jours actifs groupés
      par régime de marché gonflent le chevauchement. ② Un jour actif dont le gain vaut exactement zéro (position tenue
      sans variation) compte comme inactif. ③ FAMILLES CO-ACTIVES DE GAINS INDÉPENDANTS (défaut ONC-9) : RÉPARÉ par le
      test de Kendall — banc nul co-actif 200 × 407 à 1 / 1,5 / 2 / 3 / 5 / 9 %, graines 1 à 3 : 2 faux liens au total
      contre 94 478 sans Kendall (épreuve E8b) ; 18 cas de Cowork : N ≥ 0,95 m et contrôle 1 BLOQUE partout (E8).
      ④ DEPUIS KENDALL, LE CHEVAUCHEMENT EST REDONDANT SUR LES BANCS NULS : sans lui (sabotage S6), les bancs E6.1,
      E6.2 et E6.5 restent à 0 faux lien (MESURÉ) ; il ne fait plus que refuser des paires de même ordre dont le
      chevauchement n'est pas prouvé (côté SÉVÈRE, épreuve E6.9). ⑤ L'IDENTITÉ peut, en principe, sortir des liens de
      Spearman (la propriété éprouvée est « liens ⊆ Spearman ∪ identiques », E6.6) ; MESURÉ le 10-12-2026 : sur C5
      réel, 8 760 paires identiques, 0 hors Spearman ; sur C5 PERMUTÉ (chaque version mélangée dans le temps, graine
      11), 0 paire identique et 0 lien. (Avec l'identité sur les seuls jours communs, C5 permuté en avait 1 335 : des
      versions DIFFÉRENTES qui se croisaient sur un ou quelques jours de même gain — défaut B1, réparé par A-1373.)
      ⑥ Le test de Kendall ne porte que sur les paires déjà candidates (Spearman ET chevauchement) : coût mesuré sur C5
      (2 450 versions, 385 012 candidates) : environ 23 s le 10-12-2026 au matin ; l'identité par série entière coûte
      environ 0,3 s ; `liens_significatifs` entier : 19 s puis 31 s sur la machine du Chat (2 processeurs), deux mesures
      du 10-12-2026 vers 13h.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Boucles bornées par le nombre de couples distincts (au plus (T + 1)²), de paquets de paires et de
      lignes ; rend la main.
      [sort: non]
    """
    import numpy as np
    base = _liens_de_spearman(X, risque)
    m, T = X.shape
    if m < 2 or T <= 3:
        return base
    seuil = risque / (m * (m - 1) / 2.0)
    A = (X != 0).astype(np.float64)
    communs = np.rint(A @ A.T).astype(np.int64)
    valeurs, rang = np.unique(np.rint(A.sum(axis=1)).astype(np.int64), return_inverse=True)
    table = np.zeros((len(valeurs), len(valeurs)), dtype=np.int64)
    for p in range(len(valeurs)):
        for q in range(p, len(valeurs)):
            table[p, q] = table[q, p] = chevauchement_minimal(int(valeurs[p]), int(valeurs[q]), T, seuil)
    M = table[rang][:, rang]
    assez = communs >= M
    liens = base & assez
    np.fill_diagonal(liens, False)
    # consigne du superviseur R-759 du 10-12-2026 (défaut ONC-9 ; A-1368) : Kendall EXACT sur les seuls jours communs,
    # calculé sur les seules paires déjà liées ; le ET garde « sous-ensemble des liens d'avant »
    paires = np.argwhere(np.triu(liens, 1))
    n, inversions = inversions_sur_les_jours_communs(X, paires)
    crit = np.array(seuils_de_kendall(int(n.max()) if len(n) else 0, seuil), dtype=np.int64)
    garde = inversions <= crit[n]
    kendall = np.zeros_like(liens)
    kendall[paires[garde, 0], paires[garde, 1]] = True
    liens = liens & (kendall | kendall.T)
    # A-1369 précisée par A-1373 (Jean-Luc, 10-12-2026 12h41) : une série entière identique (mêmes jours, mêmes gains au
    # centime) est le même essai
    liens = liens | liens_par_gains_identiques(X)
    return liens


def eclater_les_groupes(groupes, liens):
    """Rend les groupes d'ONC ÉCLATÉS : chaque groupe est remplacé par les composantes connexes de ses liens INTERNES.

    ① RÔLE — Garantir la propriété du lot ONC-ECLATE : deux versions ne restent dans un même groupe que si une chaîne
      de liens significatifs (`liens_significatifs`) les relie SANS SORTIR de leur groupe d'ONC.
    ② CONTEXTE D'APPEL — `regrouper_en_disant_la_methode` (plafond None) ; les épreuves.
    ③ ENTRÉE — `groupes` : liste de groupes, chacun une liste de positions 0..m−1, chaque position dans un groupe et un
      seul · `liens` : tableau booléen m × m de `liens_significatifs`.
    ④ CONDITIONS D'ENTRÉE — numpy ; les positions de `groupes` couvrent 0..m−1 exactement une fois.
    ⑤ SORTIE — UNE valeur : la liste des groupes éclatés (listes de positions), au moins autant que `groupes`.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque groupe : la sous-matrice de ses liens ; parcours en largeur depuis chaque position non
      vue, en n'avançant que par des liens entre positions DU MÊME groupe ; chaque parcours est un groupe éclaté.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — PLANCHER N ≥ N d'ONC par construction : un groupe n'est jamais fusionné avec un autre, il ne peut que
      se couper ; la correction ne peut donc que rendre le juge PLUS SÉVÈRE (N plus grand, barre du Sharpe dégonflé
      plus haute), jamais plus indulgent. Le parcours limité au groupe évite le défaut SH-1 (des familles différentes
      enchaînées de proche en proche à travers tout l'envoi) : la chaîne ne joue qu'à l'intérieur d'un groupe d'ONC.
    ⑨ CE QUI CLOCHE — Dans un groupe, la chaîne joue encore (A lié à B, B à C : A et C ensemble même sans lien direct).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Chaque position est visitée une fois par groupe ; rend la main.
      [sort: non]
    """
    import numpy as np
    eclates = []
    for g in groupes:
        g = list(g)
        sous = liens[np.ix_(g, g)]
        vu = np.zeros(len(g), dtype=bool)
        for depart in range(len(g)):
            if vu[depart]:
                continue
            front = np.zeros(len(g), dtype=bool)
            front[depart] = True
            vu[depart] = True
            membres = [depart]
            while front.any():
                atteints = sous[front].any(axis=0) & ~vu
                vu |= atteints
                membres.extend(np.flatnonzero(atteints).tolist())
                front = atteints
            eclates.append(sorted(g[i] for i in membres))
    return eclates


def grouper_les_versions_semblables(indices, gains, plafond=None):
    """Rend les seuls groupes de `regrouper_en_disant_la_methode` (même entrée, même calcul), sans la méthode.

    ① RÔLE — Garder la signature d'avant le lot ONC-REPLI (09-12-2026) pour les appelants qui n'ont besoin que des
      groupes : le banc des stratégies simulées, les épreuves, les mesures.
    ② CONTEXTE D'APPEL — `BANC_DES_STRATEGIES_SIMULEES` ; les épreuves. Le JUGE n'appelle PAS cette fonction : il appelle
      `regrouper_en_disant_la_methode`, pour que la méthode retenue voyage avec N jusqu'au verdict.
    ③ ENTRÉE — `indices` : les identifiants des versions · `gains` : {identifiant : série des gains} · `plafond` : None
      (le plafond du juge, avec repli et éclatement) ou un plafond explicite (ONC brut) — comme
      `regrouper_en_disant_la_methode`.
    ④ CONDITIONS D'ENTRÉE — Celles de `regrouper_en_disant_la_methode`.
    ⑤ SORTIE — UNE valeur : la liste des groupes (première valeur de `regrouper_en_disant_la_methode`).
      [rend: 1]
    ⑥ TRAITEMENT — appeler `regrouper_en_disant_la_methode`, garder sa première valeur.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une seule implémentation du regroupement (R-708 : deux écritures d'une même chose divergent
      toujours) ; changer la signature aurait demandé de reprendre tous les appelants du banc et des épreuves.
    ⑨ CE QUI CLOCHE — La méthode (ONC, éclatement ou repli) est PERDUE ici : un appelant qui rapporte N doit appeler
      `regrouper_en_disant_la_methode`. Le banc B2 l'appelle encore ainsi : ses tableaux ne disent pas quelles idées
      sont passées au repli (à consigner au BACKLOG par le Chat).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Celle de `regrouper_en_disant_la_methode`.
      [sort: non]
    """
    return regrouper_en_disant_la_methode(indices, gains, plafond)[0]


# LES MÉTHODES DU NOMBRE D'ESSAIS du Sharpe dégonflé (lot ONC-REPLI, 09-12-2026 ; ONC_ECLATE au lot ONC-ECLATE du même
# jour) : la liste admise vit au contrat, CONTRATS_DES_FICHIERS.METHODES_DU_NOMBRE_D_ESSAIS, lue par le lecteur (le juge) ;
# l'écrivain (ici) écrit ses mots une seconde fois (défaut ONC-7, accepté d'office ; l'épreuve E9j les confronte).
METHODE_ONC = "ONC"
METHODE_REPLI = "REPLI_BONFERRONI"
METHODE_ECLATE = "ONC_ECLATE"


def regrouper_en_disant_la_methode(indices, gains, plafond=None, risque=None):
    """Range des versions en groupes de versions semblables PAR L'ALGORITHME DES AUTEURS (ONC), et dit la méthode retenue.

    ① RÔLE — Former, à UN SEUL endroit (R-708), les groupes sur lesquels le Sharpe dégonflé mesure N (le nombre de
      groupes) et V (la variance des Sharpe de groupe) : R-505 v2, ligne `sharpe_degonfle_ecart_des_essais` (A-1137,
      Jean-Luc 29-11-2026 12h43 ; A-1152, Jean-Luc 02-12-2026 13h43, « comme chez les auteurs » ; A-1156, 17h10) ; et
      DIRE, sans jamais s'arrêter en erreur sur un échec d'ONC, si N vient d'ONC éclaté (lot ONC-ECLATE) ou du repli
      prudent (lot ONC-REPLI).
    ② CONTEXTE D'APPEL — Le juge (`JUGER_UNE_FICHE._donnees_du_sharpe_de_l_envoi`, plafond None), avant
      `MODULE_JUGEMENT.mesurer_le_sharpe_degonfle_par_groupes` ; `grouper_les_versions_semblables` (le banc, les
      épreuves).
    ③ ENTRÉE — `indices` : les identifiants des versions · `gains` : {identifiant : gains quotidiens alignés sur un même
      calendrier, 70 %} · `plafond` : le plus grand nombre de groupes essayé par le k-moyennes de base ; None (le juge)
      = ONC_PLAFOND_DES_GROUPES, lu à l'appel, AVEC la règle du repli ; un entier = ONC brut à ce plafond, SANS repli
      (un entier ≥ nombre de versions − 1 = la référence des auteurs sans plafond : épreuves et mesures seulement) ·
      `risque` : le risque global des liens de l'éclatement ; None (le juge, le banc) = lu à la loi par
      `risque_global(lire_les_seuils(RACINE_DU_PROGRAMME))` au moment de l'éclatement (R-708 : jamais écrit ici) ; une
      probabilité = imposée (épreuves).
    ④ CONDITIONS D'ENTRÉE — numpy ; identifiants distincts et comparables entre eux (tri) ; séries de même longueur
      (au moins deux séances), nombres finis.
    ⑤ SORTIE — TROIS valeurs : la liste des groupes (chaque groupe la liste triée de ses identifiants ; liste triée ;
      chaque version envoyée dans UN groupe et un seul) ; la méthode, un des mots de
      CONTRATS_DES_FICHIERS.METHODES_DU_NOMBRE_D_ESSAIS : METHODE_ECLATE ou METHODE_REPLI quand `plafond` vaut None
      (le juge), METHODE_ONC pour un plafond explicite ou aucune version ; la raison (texte : vide pour METHODE_ONC ;
      les deux comptes pour METHODE_ECLATE ; la condition qui a joué pour METHODE_REPLI).
      [rend: 3]
    ⑥ TRAITEMENT — ① identifiants triés (le résultat ne dépend pas de l'ordre reçu) ; doublons ou séries illisibles →
      ValueError (une donnée fausse n'est pas un échec d'ONC) · ② une version dont toutes les valeurs sont égales
      (aucune opération) n'a pas de corrélation : elle forme un groupe seule · ③ les autres (« vivantes ») : matrice
      des corrélations de leurs gains (`numpy.corrcoef`), puis ONC (`_onc`) avec un générateur de graine ONC_GRAINE ·
      ④ LA RÈGLE DU REPLI (lot ONC-REPLI), seulement quand `plafond` vaut None : si ONC lève une exception (quelle
      qu'elle soit), OU rend un nombre de groupes ≥ ONC_PLAFOND_DES_GROUPES − 1, chaque version vivante devient son
      propre groupe (k = nombre de versions, Bonferroni) ; la méthode vaut alors METHODE_REPLI et la raison dit
      laquelle des deux conditions a joué. Aucun second passage d'ONC · ⑤ L'ÉCLATEMENT (lot ONC-ECLATE), seulement
      quand `plafond` vaut None et que le repli n'a pas joué : le risque lu à la loi si `risque` vaut None (illisible →
      le repli, raison dite) ; liens significatifs entre versions vivantes, Spearman ET chevauchement des jours actifs
      (`liens_significatifs`, réparation R-a) ET Kendall exact sur les jours communs, OU série entière identique
      (mêmes jours de trade, mêmes gains au centime ; lot ONC-KENDALL du 10-12-2026 : BACKLOG A-1368, A-1369 et A-1373, détail au ⑧ de
      `liens_significatifs` ; C5 : 22 groupes
      au lieu de 12, MESURÉ par l'épreuve E1), puis chaque groupe d'ONC remplacé par les composantes connexes de ses liens internes
      (`eclater_les_groupes`) ; PLANCHER : si l'éclatement rendait moins de groupes qu'ONC (impossible par
      construction), le repli joue, raison dite ; la méthode vaut METHODE_ECLATE et la raison donne les deux comptes ·
      ⑥ un plafond explicite : ONC brut, METHODE_ONC, raison vide, ni repli ni éclatement.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — LE DÉFAUT SH-1 (Cowork, RELU de travail-r505-SHARPE, d6de22555, et de travail-r505-B2, ed63253ba,
      02-12-2026) : l'ancien regroupement réunissait les « composantes connexes » du graphe « se ressemblent »
      (corrélation ≥ 0,5 OU chevauchement ≥ 0,5, A-791) ; si A ressemble à B et B à C, les trois faisaient un groupe
      même si A et C diffèrent — sur le banc B2, 98 idées sur 236 avaient MOINS de groupes que de familles construites
      pour différer, jamais plus. LES AUTEURS FORMENT LES GROUPES PAR ONC : López de Prado et Lewis, « Detection of
      false investment strategies using unsupervised learning methods », Quantitative Finance 19(9), 2019,
      p. 1555-1565 (SSRN 3167017), section 8.1 (« We denote this algorithm ONC, since it searches for the optimal
      number of clusters within a correlation matrix ») et annexes A.1-A.2 ; leur section 10 : « ONC extracts from a
      series of backtests the number of effectively uncorrelated trials ». CHOIX DE MÉTHODE tranché par le Chat par
      délégation (A-1160) au lot SHFIX, 02-12-2026 : A-1152 et A-1156 ont choisi « la façon publiée » parce qu'elle se
      défend et se vérifie. LA RÈGLE DU REPLI (lot ONC-REPLI, 09-12-2026, décision prise sous la délégation de
      Jean-Luc du 06-12-2026, sur avis d'expert du 09-12-2026 et mesures) REMPLACE le contrôle des deux plafonds
      (ONC refait à la moitié du plafond, ValueError « plafond d'ONC insuffisant » si la partition changeait) :
      MESURÉ sur le banc 2 (240 idées fictives, /tmp/couloir_c/resultats.csv, hors dépôt), ce contrôle levait 26 fois
      dont 11 sur des partitions justes, et laissait passer 14 partitions effondrées sur 17 ; l'expert : les fusions de
      familles corrélées à ~0,65 ne sous-estiment pas le nombre d'essais INDÉPENDANTS que compte le Sharpe dégonflé ;
      le nombre effectif par valeurs propres (Li et Ji, Nyholt), MESURÉ 3 à 14 fois au-dessus du vrai nombre de
      familles, n'est PAS retenu (pas de max(N_ONC, N_eff)) ; aucun seuil de corrélation interne des groupes (il
      rejetterait C5). Le repli est le côté sévère : N au plus grand, la barre du Sharpe dégonflé au plus haut.
      L'ÉCLATEMENT (lot ONC-ECLATE, 09-12-2026, défaut ONC-2 du RELU de Cowork de 18h55 ; avis du superviseur R-759
      « DE FOND, à une condition : Spearman » ; décision du Chat sous la délégation de Jean-Luc du 06-12-2026 00h19,
      la réparation ne pouvant que rendre le juge plus sévère) : ONC n'essaie jamais K = 1 et coupe des versions
      INDÉPENDANTES en deux paquets (60 versions de bruit : 2 groupes, corrélation interne 0,008 ; MESURÉ) ; la
      meilleure de 60 versions de pur hasard passait alors le Sharpe dégonflé (Cowork : 0,954 avec N = 2, 0,485 avec
      N = 60). L'AVIS D'EXPERT DU 09-12 AU MATIN (« aucun seuil de corrélation interne ») EST AMENDÉ : il visait un
      seuil de corrélation MOYENNE (0,7) qui aurait rejeté C5 ; l'éclatement teste un LIEN CONTRE ZÉRO, de seuil
      implicite CALCULÉ (risque 0,05 ÷ nombre de paires), pas choisi. Mesures du superviseur (09-12-2026) : C5 réel
      (2 450 versions × 407 séances, médiane 91 % de jours à zéro) → 12 groupes avec ONC et 12 après éclatement ;
      banc nul de 2 000 séries creuses (9 % de jours actifs, Student à 3 degrés) : 2 faux liens avec Spearman, 2 881
      avec Pearson, pour 0,05 attendu ; N (ONC → éclaté Spearman) : 60 indépendantes creuses 2 → 59, 200 → 200,
      12 × 5 creuses ρ 0,65 : 2 → 15, 40 × 3 creuses ρ 0,65 : 2 → 53. REMESURÉ au lot ONC-ECLATE (09-12-2026, entre 20h20 et 20h44,
      formule de la décision, générateur des épreuves tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py, graine 1) :
      C5 réel 12 → 12 ; 60 indépendantes creuses : ONC 9 → 60 ; 200 : ONC 2 → 200 ; 12 × 5 denses ρ 0,65 : 12 → 12 ;
      12 × 5 creuses : 2 → 12 ; 40 × 3 creuses : 2 → 41 (les écarts aux chiffres du superviseur viennent du tirage, le
      sens est le même). K = 1 dans ONC rejeté (N = 1 serait plus indulgent encore).
    ⑨ CE QUI CLOCHE — ① ONC rend toujours au moins DEUX groupes dès que deux versions ou plus ont une corrélation :
      N = 1 n'arrive plus qu'avec une seule version envoyée (propriété de la méthode publiée, ⑨ de `_onc_base`).
      ② LE PLAFOND (lot ONC, 02-12-2026) : sans plafond, ONC_ESSAIS × (m − 2) k-moyennes sur une matrice m × m, coût
      en m⁴ (MESURÉ : 120 versions 16 s, 200 versions 25 à 34 s ; les 2 695 versions de C5 hors de portée). Le juge
      passe donc par ONC_PLAFOND_DES_GROUPES (30 : 2 695 versions en 224 s, mesuré localement). Limite MESURÉE :
      quand le vrai nombre de groupes dépasse le plafond, ONC peut s'effondrer (N de 2 à 16 pour 60 ou 100 familles)
      SANS atteindre le plafond − 1 : le repli ne le voit pas, N est alors sous-estimé et le verdict plus indulgent.
      L'avis d'expert du 09-12-2026 juge ce cas sans effet pour des familles corrélées à ~0,65 (fusions de familles
      qui ne sont pas des essais indépendants) ; pour des familles VRAIMENT indépendantes en nombre supérieur au
      plafond, rien ne le détecte (à consigner au BACKLOG par le Chat). ③ Le repli sur ≥ plafond − 1 s'applique aussi
      quand le plafond ne tronque pas la méthode (31 versions vivantes ou moins : ONC peut rendre jusqu'à m − 1
      groupes) : alors chaque version seule, au lieu de m − 1 ou m − 2 groupes — prudent, écart d'un ou deux essais.
      ④ Toute exception d'ONC déclenche le repli, y compris une faute de programmation : la raison porte son type et
      son message, rendus visibles au verdict (jamais silencieux), mais une faute de code n'y est pas distinguée d'un
      échec numérique. ⑤ C5 (étude de l'expert du 14-11-2026, etudes/PLAN_V7_SOUS_L_OUTIL_PLANNING/
      rapports_du_11-11-2026/EXPERT_ESSAIS_SEMBLABLES_Sam_14-11-2026.md) : 11 univers presque sans corrélation entre
      eux, « groupes dont la corrélation moyenne interne ≥ 0.7 : 33 » — si ONC y rend 29 groupes ou plus, le juge
      passe au repli (N = nombre de versions vivantes, plusieurs milliers) (THÉORIQUE — ONC n'a pas été joué sur les
      versions réelles). ⑥ Les tableaux des bancs B1 et B2 ont été mesurés avec l'ancien regroupement : à rejouer.
      ⑦ Le chevauchement des jours en position (A-791) n'entre plus dans les groupes : les auteurs ne regardent que les
      corrélations des rendements. ⑧ Le repli ne s'applique pas à un plafond donné explicitement : une exception d'ONC
      y remonte telle quelle (les épreuves et les mesures veulent ONC brut). ⑨ L'éclatement peut dépasser le vrai nombre
      de familles quand les liens d'une famille sont faibles (12 × 5 creuses ρ 0,65 → 15) : écart dans le sens SÉVÈRE.
      Une famille corrélée NÉGATIVEMENT à elle-même n'existe pas ; deux versions de corrélation négative ne sont
      jamais liées (test unilatéral). ⑩ Le seuil de ① (plafond − 1) se juge sur le compte d'ONC AVANT éclatement. ⑪ L'AVIS
      D'EXPERT DU 09-12-2026 AU MATIN, « aucun seuil de corrélation interne », EST AMENDÉ par le lot ONC-ECLATE : il visait
      un seuil de corrélation MOYENNE interne (0,7) qui aurait rejeté C5 ; l'éclatement ne fixe aucun seuil de
      corrélation, il teste chaque LIEN CONTRE ZÉRO, seuil implicite calculé (risque global de la loi ÷ nombre de paires). SPEARMAN
      ET NON PEARSON parce que les gains sont CREUX (C5 : médiane 91 % de jours à zéro) : sur un banc nul de 2 000
      séries creuses (environ 2 millions de paires sans aucun lien), Pearson donne 2 881 faux liens, Spearman 2, pour
      0,05 attendu (mesure du superviseur R-759 du 09-12-2026) ; Spearman SEUL reste très au-dessus de l'attendu sur
      des séries très creuses (586 faux liens à 1 % de jours actifs, ⑨ ① de `_liens_de_spearman`) : d'où le
      chevauchement des jours actifs exigé en plus (réparation R-a, superviseur R-759 du 09-12-2026 vers 21h ; 0 faux
      lien mesuré à 1 / 2 / 3 / 5 / 9 %, ⑧ de `liens_significatifs`). Le risque des liens est le risque global de la loi,
      lu au REGISTRE de la racine qui porte ce programme (RACINE_DU_PROGRAMME), pas à celle de l'appelant : pour le juge,
      c'est le même dépôt. ⑫ L'exception du chevauchement FORCÉ (`chevauchement_minimal` rend 0 : une version active
      toutes les séances) n'est pas dans la décision du superviseur : écart dit au A_RELIRE, à confirmer.
    ⑩ EFFET — Avec `plafond` None et `risque` None, lit le REGISTRE et le fichier des seuils en attente
      (`lire_les_seuils`), et ajoute programmes/ au chemin d'import ; sinon aucun.
    ⑪ TERMINAISON — Boucles bornées (voir `_onc`) ; rend la main, ou lève ValueError pour des DONNÉES fausses
      (doublons, séries de longueurs différentes ou non finies) — jamais pour un échec d'ONC quand `plafond` vaut None.
      [sort: non]
    """
    import numpy as np
    ids = sorted(indices)
    if len(set(ids)) != len(ids):
        raise ValueError("identifiants de versions en double")
    if not ids:
        return [], METHODE_ONC, ""
    X = np.array([[float(x) for x in gains[i]] for i in ids], dtype=float)
    if X.ndim != 2 or X.shape[1] < 2 or not np.isfinite(X).all():
        raise ValueError("gains : séries de même longueur (≥ 2 séances) et finies exigées")
    constantes = [j for j in range(len(ids)) if not X[j].max() > X[j].min()]
    vivantes = [j for j in range(len(ids)) if j not in constantes]
    groupes = [[ids[j]] for j in constantes]
    methode, raison = METHODE_ONC, ""
    if vivantes:
        R = np.corrcoef(X[vivantes]) if len(vivantes) > 1 else np.ones((1, 1))
        R = np.clip(R, -1.0, 1.0)
        rng = np.random.default_rng(ONC_GRAINE)
        repli_possible = plafond is None
        plafond = ONC_PLAFOND_DES_GROUPES if plafond is None else plafond
        # lot ONC-REPLI (09-12-2026) : LA RÈGLE DU REPLI (plafond None seulement) — un échec d'ONC ou un N au plafond − 1
        # ne sont jamais rendus comme N d'ONC, ni en erreur : chaque version vivante est son propre groupe, et la raison
        # le dit ; un plafond explicite laisse remonter l'exception (⑨ ⑧)
        try:
            trouves = _onc(R, plafond, rng)
        except Exception as e:   # toute exception d'ONC : le repli, jamais un arrêt (⑨ ④)
            if not repli_possible:
                raise
            trouves = None
            raison = "ONC a échoué (%s: %s)" % (type(e).__name__, e)
        if repli_possible and trouves is not None and len(trouves) >= plafond - 1:
            raison = ("ONC rend %d groupes, au moins le plafond − 1 (%d − 1) : le vrai nombre de groupes peut dépasser "
                      "le plafond" % (len(trouves), plafond))
        if repli_possible and not raison and risque is None:
            # lot ONC-ECLATE, réparation R-a (09-12-2026) : le risque des liens se lit à la loi, une seule écriture (R-708) ;
            # illisible → le repli, raison dite (jamais un arrêt, jamais un risque inventé)
            try:
                risque = risque_global(lire_les_seuils(RACINE_DU_PROGRAMME))
            except Exception as e:
                raison = "risque global des liens illisible à la loi (%s: %s)" % (type(e).__name__, e)
        if repli_possible and not raison:
            # lot ONC-ECLATE (09-12-2026) : chaque groupe d'ONC éclaté en composantes de liens significatifs (Spearman ET
            # chevauchement des jours actifs, réparation R-a, ET Kendall exact sur les jours communs, lot ONC-KENDALL du
            # 10-12-2026, A-1368), jamais fusionné — plancher N ≥ N d'ONC
            eclates = eclater_les_groupes(trouves, liens_significatifs(X[vivantes], risque))
            if len(eclates) < len(trouves):
                raison = ("éclatement : %d groupes, moins que les %d d'ONC (plancher violé)" % (len(eclates), len(trouves)))
            else:
                methode = METHODE_ECLATE
                raison_eclate = ("ONC rend %d groupes ; éclatés en %d par les liens significatifs, Spearman, "
                                 "chevauchement des jours actifs et Kendall exact sur les jours communs (risque %s lu à "
                                 "la loi ÷ %d paires)"
                                 % (len(trouves), len(eclates), risque, len(vivantes) * (len(vivantes) - 1) // 2))
                trouves = eclates
        if raison:
            methode = METHODE_REPLI
            trouves = [[i] for i in range(len(vivantes))]
        elif methode == METHODE_ECLATE:
            raison = raison_eclate
        for g in trouves:
            groupes.append([ids[vivantes[i]] for i in g])
    return sorted(sorted(g) for g in groupes), methode, raison


def mettre_en_service(candidats, table):
    """Choisit, par ordre de mérite, les stratégies qui entrent en service sans jamais deux qui font le même pari.

    ① RÔLE — La règle gloutonne de l'étape 6 ⑤ : « elles entrent en service par ordre de mérite, chacune seulement si elle
      ne ressemble à aucune déjà en service » (A-791).
    ② CONTEXTE D'APPEL — Destiné à la mise en service (étape 6), après les contrôles ① à ④ ; les épreuves.
    ③ ENTRÉE — `candidats` : liste DÉJÀ RANGÉE par ordre de mérite (étape 6, point 4, A-797 : d'abord le plus petit creux, puis
      la meilleure probabilité de réussite, calculé ailleurs), chaque élément {"id", "gains" (alignés), "jours"} ·
      `table` : la table des seuils.
    ④ CONDITIONS D'ENTRÉE — identifiants distincts ; séries de même longueur.
    ⑤ SORTIE — DEUX valeurs : la liste des identifiants en service, dans l'ordre ; {identifiant écarté : (identifiant en
      service auquel il ressemble, mesure)}.
      [rend: 2]
    ⑥ TRAITEMENT — pour chaque candidat dans l'ordre : comparer à chacun de ceux déjà en service ; au premier semblable,
      l'écarter (il reste mesuré, collège §4 point 4) ; sinon, l'ajouter.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Pas de grappes : « pas d'algorithme instable ni d'enchaînement (A ressemble à B, B à C, mais A pas à C) »
      (collège, §4 point 4).
    ⑨ CE QUI CLOCHE — Le mérite n'est pas calculé ici (A-797) : un ordre faux donne un service faux.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError.
      [sort: non]
    """
    ids = [c["id"] for c in candidats]
    if len(ids) != len(set(ids)):
        raise ValueError("identifiants en double parmi les candidats")
    en_service, ecartes = [], {}
    for c in candidats:
        for s in en_service:
            m = se_ressemblent(c["gains"], s["gains"], c["jours"], s["jours"], table)
            if m["semblables"]:
                ecartes[c["id"]] = (s["id"], m)
                break
        else:
            en_service.append(c)
    return [c["id"] for c in en_service], ecartes


# ------------------------------------------------------------------------------------------------------------------
# LE CALIBRAGE SUR C5 (2024-2026, années de RÉGLAGE de C5 : aucun regard sur des années d'examen, préambule du plan §4)
# ------------------------------------------------------------------------------------------------------------------

def _preparer_c5(racine):
    """Rend ce qu'il faut pour rejouer les versions de C5E10-OBS-V1 E01 comme l'expert (preparer.py), sur une racine.

    ① RÔLE — Reprendre la préparation de l'expert (lecteur de cours, référentiel, module des positions, fiche mère).
    ② CONTEXTE D'APPEL — `_jouer_les_versions_de_c5`.
    ③ ENTRÉE — `racine` : la racine d'une COPIE du dépôt.
    ④ CONDITIONS D'ENTRÉE — donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv et son témoin ; le registre.
    ⑤ SORTIE — UNE valeur : un dictionnaire (J, JV, versions, temoin, cours, lecture, mnemo, mod_pos, fiche).
      [rend: 1]
    ⑥ TRAITEMENT — les appels de preparer.py, chemin changé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les mêmes fonctions du juge que l'expert (R-708) : 0 écart au témoin est la preuve.
    ⑨ CE QUI CLOCHE — Le lecteur lit le fichier de cours du jour (donnees/cours_maitre.csv, qui grandit) : la période du
      témoin borne le jeu ; une révision du passé changerait le jeu, et l'écart au témoin le dirait.
    ⑩ EFFET — Lit des fichiers ; ajoute programmes/ au chemin d'import.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import csv
    dossier = os.path.join(racine, "programmes")
    if dossier not in sys.path:
        sys.path.insert(0, dossier)
    import JOUER_LES_VERSIONS as JV
    import JUGE_DES_STRATEGIES as J
    import CONTRATS_DES_FICHIERS as contrat
    base = os.path.join(racine, "donnees", "combinatoires")
    with open(os.path.join(base, "COMBINATOIRE_C5E10-OBS-V1_E01.csv"), encoding="utf-8-sig") as f:
        versions = list(csv.DictReader(f))
    with open(os.path.join(base, "TEMOIN_RESULTATS_C5E10-OBS-V1_E01.csv"), encoding="utf-8-sig") as f:
        temoin = {r["id_version"]: r for r in csv.DictReader(f)}
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, lecture = J.lire_par_le_lecteur(racine, os.path.relpath(J.fichiers_de_cours(racine)[0], racine), mnemo)
    mod_pos = J.charger_module(J.trouver(racine, "MODULE_POSITIONS.py"), "pos")
    fiche = contrat.fiches_du_registre(J.trouver(racine, contrat.NOM_DU_REGISTRE_DES_STRATEGIES)).get("C5E10-OBS-V1")
    return {"J": J, "JV": JV, "versions": versions, "temoin": temoin, "cours": cours, "lecture": lecture,
            "mnemo": mnemo, "mod_pos": mod_pos, "fiche": fiche, "racine": racine}


_ETAT = {}


def _jouer_une(v):
    """Joue UNE version de C5 et la confronte au témoin (fonction de processus, état lu dans `_ETAT`).

    ① RÔLE — Le geste de jouer_toutes.py pour une version.
    ② CONTEXTE D'APPEL — `_jouer_les_versions_de_c5`, directement ou par un processus fils.
    ③ ENTRÉE — `v` : une ligne de la combinatoire.
    ④ CONDITIONS D'ENTRÉE — `_ETAT["p"]` posé par `_preparer_c5`.
    ⑤ SORTIE — TROIS valeurs : l'identifiant, les opérations, vrai si nombre d'opérations et gain net égalent le témoin.
      [rend: 3]
    ⑥ TRAITEMENT — fusionner la fiche et la version, signal, `J.jouer` sur la période et au barème du témoin.
    ⑦ UNITÉ — Euros (gain net).
    ⑧ POURQUOI — Tolérance 0,006 € : celle de l'expert (jouer_toutes.py).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève AssertionError si une valeur est inconnue du juge.
      [sort: non]
    """
    p = _ETAT["p"]
    J, t = p["J"], p["temoin"][v["id_version"]]
    f = p["JV"].fusionner(p["fiche"], v)
    J.porte_0(f)
    ops, inconnus = J.jouer(f, p["cours"], p["mnemo"], J.signal_de_la_fiche(p["racine"], f), p["mod_pos"],
                            periode=(t["periode_debut"], t["periode_fin"]), lecture=p["lecture"], bareme=t["bareme"])
    assert not inconnus, inconnus
    r = J.resumer(ops)
    ok = str(r["n"]) == t["operations"] and abs((r.get("net", 0.0) if r["n"] else 0.0) - float(t["gain_net_euros"])) < 0.006
    return v["id_version"], ops, ok


def _initialiser(racine):
    """Pose l'état de préparation dans un processus (initialiseur du lot de processus).
    ① RÔLE — Préparer une fois par processus.
    ② CONTEXTE D'APPEL — `multiprocessing.Pool(initializer=…)` ; `_jouer_les_versions_de_c5`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Ne rend rien.
      [rend: rien]
    ⑥ TRAITEMENT — `_ETAT["p"] = _preparer_c5(racine)`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les processus fils ne partagent pas la mémoire du père.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit `_ETAT`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    _ETAT["p"] = _preparer_c5(racine)


def _jouer_les_versions_de_c5(racine, raccourci, processus):
    """Rejoue les 2 695 versions de C5E10-OBS-V1 E01 (ou les 2 450 « une valeur seule », en raccourci) et rend leurs opérations.

    ① RÔLE — Retrouver le matériau de l'expert : les opérations de chaque version, 0 écart au témoin.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5`.
    ③ ENTRÉE — `racine` · `raccourci` : vrai pour ne jouer que les versions à une valeur et reconstituer l'univers
      entier · `processus` : nombre de processus.
    ④ CONDITIONS D'ENTRÉE — Celles de `_preparer_c5`.
    ⑤ SORTIE — QUATRE valeurs : {identifiant : opérations}, la liste des versions (lignes de la combinatoire), une liste
      de lignes de compte rendu, et le nombre total d'écarts (témoin, somme, rejeu direct).
      [rend: 4]
    ⑥ TRAITEMENT — ① jouer (en raccourci : les versions sans virgule dans l'univers) · ② compter les écarts au témoin ·
      ③ en raccourci : pour CHACUNE des 245 versions « univers entier », vérifier au témoin que nombre d'opérations et
      gain net sont la somme de ses 10 valeurs seules, puis rejouer directement 15 d'entre elles (tirées avec la graine)
      et vérifier que leurs opérations sont exactement la réunion de celles des valeurs seules ; enfin poser cette
      réunion comme opérations de la version.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Rejouer les 2 695 versions dépasse 2 minutes sur la machine du Chat (mesuré : 0,5 s par version à 10
      valeurs) ; l'expert a mesuré « UNIVERS ENTIER = SOMME DES 10 VALEURS SEULES : écart max 0.000000 EUR/jour » en
      jetons illimités. Le raccourci repose sur cette identité, VÉRIFIÉE à chaque passage (③), jamais supposée.
    ⑨ CE QUI CLOCHE — En raccourci, 230 des 245 versions « univers entier » ne sont pas rejouées directement : seule leur
      somme au témoin est vérifiée. Le passage complet (sans raccourci) se joue sur GitHub.
    ⑩ EFFET — Lance des processus fils ; lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; un processus fils bloqué ne rendrait pas la main (aucun délai posé).
      [sort: non]
    """
    import random
    from multiprocessing import Pool
    _initialiser(racine)
    p = _ETAT["p"]
    versions, temoin = p["versions"], p["temoin"]
    a_jouer = [v for v in versions if not raccourci or "," not in v["univers"]]
    if processus > 1:
        with Pool(processus, initializer=_initialiser, initargs=(racine,)) as pool:
            res = pool.map(_jouer_une, a_jouer, chunksize=25)
    else:
        res = [_jouer_une(v) for v in a_jouer]
    ops = {vid: o for vid, o, _ in res}
    lignes = ["JOUÉES : %d versions ; écarts au témoin : %d" % (len(res), sum(not ok for _, _, ok in res))]
    ecarts = sum(not ok for _, _, ok in res)
    if raccourci:
        cle = {(v["tp"], v["sl"], v["horizon"], v["univers"]): v["id_version"] for v in versions}
        entieres = [v for v in versions if "," in v["univers"]]
        e_t = 0
        for v in entieres:
            ids = [cle[(v["tp"], v["sl"], v["horizon"], m)] for m in v["univers"].split(",")]
            n = sum(int(temoin[i]["operations"]) for i in ids)
            g = sum(float(temoin[i]["gain_net_euros"]) for i in ids)
            t = temoin[v["id_version"]]
            if n != int(t["operations"]) or abs(g - float(t["gain_net_euros"])) > 0.006 * len(ids):
                e_t += 1
        random.seed(GRAINE)
        echantillon = random.sample(entieres, 15)

        def forme(o):
            """Écrit une opération sous une forme comparable.
            ① RÔLE — Comparer deux listes d'opérations sans dépendre de l'ordre.
            ② CONTEXTE D'APPEL — `_jouer_les_versions_de_c5`.
            ③ ENTRÉE — `o` : une opération.
            ④ CONDITIONS D'ENTRÉE — —
            ⑤ SORTIE — UNE valeur : un tuple trié de (clé, valeur arrondie au millionième).
              [rend: 1]
            ⑥ TRAITEMENT — trier les clés, arrondir les flottants.
            ⑦ UNITÉ — —
            ⑧ POURQUOI — Les flottants d'une somme peuvent différer au dernier chiffre.
            ⑨ CE QUI CLOCHE — —
            ⑩ EFFET — Aucun.
            ⑪ TERMINAISON — Rend la main.
              [sort: non]"""
            return tuple(sorted((k, round(x, 6) if isinstance(x, float) else x) for k, x in o.items()))
        e_d = 0
        for v in echantillon:
            _vid, directes, ok = _jouer_une(v)
            union = [o for m in v["univers"].split(",") for o in ops[cle[(v["tp"], v["sl"], v["horizon"], m)]]]
            if not ok or sorted(map(forme, directes)) != sorted(map(forme, union)):
                e_d += 1
        for v in entieres:
            ops[v["id_version"]] = sorted(
                (o for m in v["univers"].split(",") for o in ops[cle[(v["tp"], v["sl"], v["horizon"], m)]]),
                key=lambda o: (o["date_entree"], o["valeur"]))
        lignes.append("RACCOURCI : %d versions univers entier ; écarts au témoin à la somme des 10 valeurs seules : %d ; "
                      "rejeu direct de 15 (graine %d) : opérations différentes de la réunion : %d" % (len(entieres), e_t,
                                                                                                  GRAINE, e_d))
        ecarts += e_t + e_d
    lignes.append("ÉCARTS TOTAUX : %d" % ecarts)
    return ops, versions, lignes, ecarts


def _un_jeton(ops):
    """Rend les opérations qu'un seul jeton aurait prises : une opération n'entre qu'après la sortie de la précédente.

    ① RÔLE — Le mode « un jeton » du collège, reconstruit depuis les opérations (`un_jeton` de ressemblance.py).
    ② CONTEXTE D'APPEL — `calibrer_sur_c5`.
    ③ ENTRÉE — `ops` : les opérations en jetons illimités.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste retenue.
      [rend: 1]
    ⑥ TRAITEMENT — tri par (entrée, valeur) ; garder si l'entrée est STRICTEMENT après la dernière sortie gardée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Reproduire les chiffres du collège ; le collège l'écrit lui-même « reconstruit depuis les opérations,
      pas tiré de MODULE_POSITIONS » (§6 (f)).
    ⑨ CE QUI CLOCHE — Calibrage seulement : en service, le mode un jeton vient du circuit, pas de cette fonction.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    gardees, fin = [], ""
    for o in sorted(ops, key=lambda x: (x["date_entree"], x["valeur"])):
        if o["date_entree"] > fin:
            gardees.append(o)
            fin = o["date_sortie"]
    return gardees


def _serie_valorisee_chaque_soir(ops, close, dates_m, rang):
    """Rend le gain quotidien en euros d'une liste d'opérations, valorisé chaque soir à la clôture (méthode de l'expert).

    ① RÔLE — Fabriquer la série de l'expert (jouer_toutes.py du 14-11-2026, écrit AVANT les dividendes R-113), COMPLÉTÉE
      du dividende depuis A-1260 (09-12-2026), pour le calibrage et comme construction INDÉPENDANTE de la moulinette.
    ② CONTEXTE D'APPEL — `calibrer_sur_c5` ; les épreuves E1a (ressemblance) et T2a (séries quotidiennes).
    ③ ENTRÉE — `ops` · `close` : {valeur : {date : clôture}} · `dates_m` : {valeur : séances du calendrier} · `rang` :
      {date : rang dans le calendrier}.
    ④ CONDITIONS D'ENTRÉE — numpy ; chaque opération porte `dividende` (euros, nombre, 0 sans détachement), comme le
      juge l'écrit : une clé absente LÈVE KeyError, jamais un zéro silencieux (une opération d'avant R-113 serait
      prise pour une opération sans dividende).
    ⑤ SORTIE — UNE valeur : le tableau des gains, une case par séance.
      [rend: 1]
    ⑥ TRAITEMENT — quantité = 100 000 ÷ prix d'entrée ; chaque séance tenue, quantité × (clôture − précédente), le prix
      de sortie le jour de sortie ; frais retirés le jour de sortie ; dividende (`o["dividende"]`, euros, calculé UNE
      fois par le juge, R-113) ajouté le jour de sortie, jour où la moulinette le porte (`courbe_du_compte` : dernier
      jour = mise + gain net) — A-1260, lot du 09-12-2026.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — L'expert l'a contrôlée, sur des opérations SANS dividende : « la série quotidienne reconstruite redonne
      le gain net de chaque version (écart max 0,000000 €) » ; depuis A-1260 (témoin avec dividendes, Jean-Luc,
      04-12-2026 à 20h41) le gain net compte le dividende, que cette série ajoute donc le jour de sortie.
    ⑨ CE QUI CLOCHE — SECONDE fabrication d'une courbe de compte (la première sera celle du lot W2b, A-1071) : à
      remplacer dès qu'elle existe (R-708) — mais elle sert AUSSI de construction indépendante à T2a, qui deviendrait une
      décoration si elle appelait la courbe de la moulinette. Le MONTANT du dividende est lu dans l'opération (calculé
      par le juge) et son JOUR est la sortie, comme dans la moulinette : ni T2a ni E1a ne jugent l'un ou l'autre de
      façon indépendante (relecture du 09-12-2026).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import numpy as np
    s = np.zeros(len(rang))
    for o in ops:
        q, m, prec = 100000.0 / o["pe"], o["valeur"], o["pe"]
        for d in dates_m[m]:
            if o["date_entree"] <= d <= o["date_sortie"]:
                c = o["px"] if d == o["date_sortie"] else close[m][d]
                s[rang[d]] += q * (c - prec)
                prec = c
        s[rang[o["date_sortie"]]] -= o["frais"]
        s[rang[o["date_sortie"]]] += o["dividende"]
    return s


def calibrer_sur_c5(racine, raccourci=True, processus=2, figer_le_temoin=False):
    """Reproduit les chiffres publiés de l'expert et du collège du 14-11-2026 sur C5, et dit s'ils sont reproduits.

    ① RÔLE — Le CALIBRAGE OBLIGATOIRE avant tout usage des deux mesures (mandat du lot W2c ; préférences §9bis) ;
      depuis le lot I1FIX2 (28-11-2026, A-1127), contre les chiffres de la PARTIE DE RÉGLAGE recalculés à part (REFK).
    ② CONTEXTE D'APPEL — `main` (« --calibrer-c5 ») ; l'épreuve longue « EssaisRessemblance » sur GitHub (plus de 2
      minutes : la moulinette joue les 2 695 versions).
    ③ ENTRÉE — `racine` : une COPIE du dépôt · `figer_le_temoin` : écrire le témoin exact du k plein, des k
      rééchantillonnés et du k prudent, avec l'empreinte des données (09-12-2026), si la référence indépendante est tenue · `raccourci`, `processus` : SANS EFFET depuis le lot SERIESK
      (28-11-2026) — les séries viennent de la moulinette, qui joue toujours toutes les versions, en un processus ;
      gardés pour les appels existants.
    ④ CONDITIONS D'ENTRÉE — Celles de `_preparer_c5` ; programmes/JOUER_LES_VERSIONS.py sous la racine ; numpy ; la
      table des dividendes déclarée au contrat TABLE_DES_DIVIDENDES sous la racine ; le témoin exact, s'il existe, porte
      toutes ses clés (sinon ValueError : le refiger).
    ⑤ SORTIE — DEUX valeurs : vrai si TOUT est reproduit, et la liste des lignes du compte rendu.
      [rend: 2]
    ⑥ TRAITEMENT — ① LA MOULINETTE (lot SERIESK, 28-11-2026) : JOUER_LES_VERSIONS lancé sur la combinatoire de C5
      dans un dossier temporaire ; il se compare lui-même au témoin et écrit les résultats ET les séries quotidiennes
      (une seule fabrication : `MODULE_COURBE_DU_COMPTE.courbe_du_compte`) ; code non nul → non reproduit · ② LIRE les
      séries (`lire_les_series_par_version`, frontière 70/30 des résultats : une séance des 30 % est refusée), calendrier
      = union de leurs dates ; somme de chaque série arrondie au centime = gain net du TÉMOIN (lu ici, à part) ; une
      version sans série doit avoir 0 opération au témoin ·
      ③ compter séances, versions avec et sans opération ·
      ④ statistiques des corrélations des paires (chiffres sans hasard, égaux à la précision publiée) · ⑤ k par
      `mesurer_le_nombre_effectif` au risque lu à la loi (k plein dans la tolérance du fichier de références, lue et
      jamais écrite ici, R-708 ; k prudent ≥ k plein) ; témoin exact : k plein et barre (`juger_le_k_plein`), k
      rééchantillonnés et k prudent (`juger_le_k_prudent`), et, s'il n'est pas tenu, l'origine de l'écart, DONNÉES ou
      CODE (`origine_de_l_ecart`) · ⑥ k plein
      des sous-familles (TTE, URW, DG, univers entier, tp seul) à ±5 %, à 200 000 tirages (bruit mesuré sous 5 %) · ⑦ ressemblance en un jeton (collège) :
      AFFICHÉE, non comparée.
    ⑦ UNITÉ — Euros pour les séries ; essais pour k.
    ⑧ POURQUOI — Les références sont lues par `lire_les_references_du_calibrage` (fichier de REFK au dépôt, avec leurs sources) : A-1127 (Jean-Luc,
      28-11-2026 à 19h29 : vérifier l'outil sur la partie de réglage, contre un calcul fait à part) et
      etudes/R505_V2/preuves/REFK/REFK_LIVRE.md (§4). Les 245 versions sans opération sont exclues comme l'écrit
      l'expert (ligne 64) ; `mesurer_le_nombre_effectif` les refuserait (versions muettes).
      IND-001-RETEST n'est PAS rejouée : sur 2024-2026 elle serait jouée sur ses propres années d'examen (les 30 % des 20
      ans), interdit par le préambule du plan (§4) ; le chiffre du collège « 0,26 ; 21 % » reste donc non reproduit.
    ⑨ CE QUI CLOCHE — ① Le calibrage prouve le programme sur la partie de réglage de C5 (407 séances), pas la valeur de
      la mesure sur les 20 ans. ①bis La moulinette est lancée sur le fichier de cours par défaut (le maître), comme le
      témoin ; elle dure plus de 2 minutes (épreuve longue). ② La ressemblance pour la mise en service (A-791) n'a plus de référence vérifiée : les
      chiffres du collège portaient sur l'ancienne période. ③ Les sous-familles de REFK sont tirées l'une après l'autre
      avec un même générateur ; l'outil reprend le même flux (un générateur pour toutes, dans l'ordre de REFK), mais un autre
      LAPACK (GitHub) peut signer autrement les vecteurs propres : la bande de ±5 % reste la règle.
    ⑩ EFFET — Lance la moulinette dans un processus ; écrit puis efface un dossier temporaire ; n'écrit rien sous la
      racine (JOUER est lancé avec -B et écrit dans le dossier temporaire), SAUF avec `figer_le_temoin` : le témoin
      exact, CHEMIN_DU_TEMOIN_DU_K_PLEIN sous la racine. Lit la table des dividendes pour son empreinte.
    ⑪ TERMINAISON — Rend la main ; la moulinette est bornée à 3 000 s (TimeoutExpired remonte à `main`, code 2).
      [sort: non]
    """
    import csv
    import shutil
    import subprocess
    import tempfile
    import time
    import numpy as np
    debut = time.time()
    lignes = []
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as CT
    f_comb = os.path.join(racine, "donnees", "combinatoires", "COMBINATOIRE_C5E10-OBS-V1_E01.csv")
    with open(f_comb, encoding="utf-8-sig") as f:
        versions = list(csv.DictReader(f))
    with open(os.path.join(racine, "donnees", "combinatoires", "TEMOIN_RESULTATS_C5E10-OBS-V1_E01.csv"),
              encoding="utf-8-sig") as f:
        temoin = {r["id_version"]: r for r in csv.DictReader(f)}
    # ① LA MOULINETTE ÉCRIT LES SÉRIES (lot SERIESK) : ce programme ne les refait plus (R-708)
    tmp = tempfile.mkdtemp(prefix="SERIESK_calibrage_")
    try:
        f_res = os.path.join(tmp, "RESULTATS_C5E10-OBS-V1_E01.csv")
        r_m = subprocess.run([sys.executable, "-B", os.path.join(racine, "programmes", "JOUER_LES_VERSIONS.py"), racine,
                              f_comb, f_res], capture_output=True, text=True, timeout=3000)
        sortie_m = (r_m.stdout + r_m.stderr).strip().splitlines()
        lignes.append("MOULINETTE (JOUER_LES_VERSIONS) : code %d en %.0f s" % (r_m.returncode, time.time() - debut))
        lignes.extend("  " + l for l in sortie_m if l.startswith(("TÉMOIN DE RÉSULTATS", "SÉRIES QUOTIDIENNES", "ARRÊT")))
        if r_m.returncode != 0:
            lignes.extend("  " + l for l in sortie_m[-8:])
            lignes.append("CALIBRAGE : NON REPRODUIT (la moulinette n'a pas écrit ses séries)")
            return False, lignes
        with open(f_res, encoding="utf-8") as f:
            frontieres = {r["frontiere_70_30"] for r in csv.DictReader(f)}
        if len(frontieres) != 1:
            lignes.append("CALIBRAGE : NON REPRODUIT (frontières 70/30 multiples dans les résultats : %s)" % sorted(frontieres))
            return False, lignes
        frontiere = frontieres.pop()
        lues, raison = lire_les_series_par_version(CT.chemin_des_series_a_cote(f_res), frontiere)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if lues is None:
        lignes.append("SÉRIES ÉCRITES PAR LA MOULINETTE REFUSÉES : %s" % raison)
        lignes.append("CALIBRAGE : NON REPRODUIT")
        return False, lignes
    # ② LECTURE : calendrier = union des dates (contrat) ; chaque série redonne le gain net du témoin au centime
    ids_tous = [v["id_version"] for v in versions]
    ids = [v for v in ids_tous if v in lues]
    cal = sorted({d for g in lues.values() for d in g})
    X = np.array([aligner_sur_le_calendrier(lues[v], cal) for v in ids])
    ecarts_net = [v for j, v in enumerate(ids) if "%.2f" % X[j].sum() != temoin[v]["gain_net_euros"]]
    sans_serie_avec_ops = [v for v in ids_tous if v not in lues and temoin[v]["operations"] != "0"]
    etrangeres = sorted(set(lues) - set(ids_tous))
    recon = max(abs(X[j].sum() - float(temoin[v]["gain_net_euros"])) for j, v in enumerate(ids))
    lignes.append("SÉRIES LUES : %d versions × %d séances %s -> %s · somme ≠ gain net du témoin au centime : %d %s · "
                  "versions sans série mais avec opérations au témoin : %d %s · versions hors combinatoire : %d · écart "
                  "max au témoin %.6f EUR" % (len(ids), len(cal), cal[0], cal[-1], len(ecarts_net), ecarts_net[:3],
                                               len(sans_serie_avec_ops), sans_serie_avec_ops[:3], len(etrangeres), recon))
    ok = not ecarts_net and not sans_serie_avec_ops and not etrangeres
    ref = lire_les_references_du_calibrage(racine)   # I1-9 (lot I1FIX3) : hors de l'outil, au dépôt
    tol = ref["tolerance_relative_du_k_simule"]
    # A-1127 / REFK : les versions SANS AUCUNE OPÉRATION (série nulle, corrélation non définie) sont EXCLUES de la
    # corrélation et du maximum, comme l'écrit l'expert (ligne 64) ; la moulinette ne leur écrit aucune ligne
    actives = [j for j in range(len(ids)) if X[j].std() > 0]
    bon_n = (len(cal) == ref["seances"] and len(actives) == ref["versions_avec_operations"]
             and len(ids_tous) - len(actives) == ref["versions_sans_operation"])
    ok = ok and bon_n
    lignes.append("SÉRIES : %d versions × %d séances ; %d avec opérations, %d sans (exclues de la corrélation) "
                  "(référence %d séances, %d, %d) %s" % (len(ids_tous), len(cal), len(actives), len(ids_tous) - len(actives),
                                                         ref["seances"], ref["versions_avec_operations"],
                                                         ref["versions_sans_operation"], "REPRODUIT" if bon_n else "ÉCART"))
    Xa = X[actives]
    ida = [ids[j] for j in actives]
    R = np.corrcoef(Xa)
    iu = np.triu_indices(len(ida), 1)
    stats = {"correlation_mediane": float(np.median(R[iu])), "correlation_moyenne": float(R[iu].mean()),
             "part_au_dessus_de_0_9": float((R[iu] > 0.9).mean()), "part_sous_0_1": float((R[iu] < 0.1).mean())}
    for c, x in stats.items():
        bon = abs(x - ref[c][0]) <= ref[c][1]
        ok = ok and bon
        lignes.append("%-24s %.4f (référence %.3f) %s" % (c, x, ref[c][0], "REPRODUIT" if bon else "ÉCART"))
    alpha = risque_global(lire_les_seuils(racine))
    t = time.time()
    m = mesurer_le_nombre_effectif(Xa, alpha)
    kb = m["k_par_reechantillonnage"]
    # L'EMPREINTE DES DONNÉES MESURÉES (D5, 09-12-2026) : séries de réglage et table des dividendes que la moulinette a
    # lue — son chemin vient du contrat (CONTRATS_DES_FICHIERS, contrat « TABLE_DES_DIVIDENDES »), jamais écrit ici
    tables = sorted({c for d in (CT.CONTRATS_PAR_FICHIER, CT.FICHIERS_A_VENIR) for c, v in d.items()
                     if v[0] == "TABLE_DES_DIVIDENDES"})
    if len(tables) != 1:
        raise ValueError("table des dividendes : %d fichier(s) déclaré(s) au contrat TABLE_DES_DIVIDENDES" % len(tables))
    empreinte = empreinte_des_donnees_du_calibrage(ida, cal, Xa, os.path.join(racine, tables[0]))
    # DEUX JUGEMENTS DU k PLEIN (09-12-2026) : contre la référence indépendante de REFK, à sa tolérance ; contre le témoin
    # EXACT de l'outil, à graine et tirages fixés. « --figer-le-temoin » l'écrit, seulement si la référence est tenue.
    # PLUS LE JUGEMENT DU k PRUDENT ET DES k RÉÉCHANTILLONNÉS contre le même témoin (D1, relecteur neuf du tour 3) : le
    # juge emploie le k prudent, et « k prudent ≥ k plein » est vrai par construction.
    if figer_le_temoin and abs(m["k_plein"] - ref["k_plein"][0]) <= ref["k_plein"][1]:
        ecrire_le_temoin_du_k_plein(racine, m, empreinte)
        lignes.append("TÉMOIN EXACT DU k PLEIN ET DU k PRUDENT ÉCRIT : %s (k plein %r, barre %r, k prudent %r)"
                      % (CHEMIN_DU_TEMOIN_DU_K_PLEIN, m["k_plein"], m["barre_pleine"], m["k_prudent"]))
    temoin_k = lire_le_temoin_du_k_plein(racine)
    bon_plein, bon_exact, raison_k = juger_le_k_plein(m["k_plein"], m["barre_pleine"], ref, temoin_k)
    bon_prudent_temoin, raison_prudent = juger_le_k_prudent(m, temoin_k)
    # le rééchantillonnage n'a pas de référence (façon de calculer non écrite par l'expert) : la propriété de la valeur
    # prudente (jamais sous le calcul plein) reste vérifiée, et le témoin ci-dessus en fige les valeurs
    bon_prudent = m["k_prudent"] >= m["k_plein"]
    ok = ok and bon_plein and bon_exact and bon_prudent and bon_prudent_temoin
    lignes.append("k plein CONTRE LE TÉMOIN (graine %d, %d tirages, tolérance relative %g) : %s%s"
                  % (GRAINE, TIRAGES, TOLERANCE_RELATIVE_DU_TEMOIN_DU_K_PLEIN, "TENU" if bon_exact else "ÉCART",
                     "" if bon_exact else " — " + raison_k))
    lignes.append("k prudent et k rééchantillonnés CONTRE LE TÉMOIN (%d rééchantillonnages, blocs de %d, %d tirages "
                  "chacun) : %s%s" % (m["procedure"]["reechantillonnages"], m["procedure"]["longueur_des_blocs"],
                                     m["procedure"]["tirages_par_reechantillonnage"],
                                     "TENU" if bon_prudent_temoin else "ÉCART",
                                     "" if bon_prudent_temoin else " — " + raison_prudent))
    if temoin_k is not None and not (bon_exact and bon_prudent_temoin):
        lignes.append("ORIGINE DE L'ÉCART AU TÉMOIN : " + origine_de_l_ecart(temoin_k, empreinte))
    lignes.append("k : risque lu à la loi %.4g ; barre %.3f (référence %.3f) ; k plein %.2f (référence %.2f ± %.1f %%) %s ; "
                  "rééchantillonné de %.0f à %.0f, médiane %.0f (NON VÉRIFIÉ — façon de calculer non écrite par "
                  "l'expert) ; k prudent %.1f %s (%.0f s)"
                  % (alpha, m["barre_pleine"], ref["barre_pleine"], m["k_plein"], ref["k_plein"][0],
                     100 * ref["k_plein"][1] / ref["k_plein"][0],   # la tolérance PROPRE au k plein (A-1260, bruit mesuré)
                     "REPRODUIT" if bon_plein else "ÉCART", min(kb), max(kb), float(np.median(kb)), m["k_prudent"],
                     "≥ k plein" if bon_prudent else "SOUS LE k PLEIN", time.time() - t))
    # LES SOUS-FAMILLES (REFK §4 ; expert, complement_par_valeur.py) : k plein de chaque univers, et des 7 versions qui
    # ne diffèrent que par le tp (univers entier, sl 2,5 %, 20 séances), à ±5 %
    rang_a = {v: j for j, v in enumerate(ida)}
    entier = next(v["univers"] for v in versions if "," in v["univers"])
    familles = {"TTE": [v["id_version"] for v in versions if v["univers"] == "TTE"],
                "URW": [v["id_version"] for v in versions if v["univers"] == "URW"],
                "DG": [v["id_version"] for v in versions if v["univers"] == "DG"],
                "UNIVERS_ENTIER": [v["id_version"] for v in versions if v["univers"] == entier],
                "TP_SEUL": [v["id_version"] for v in versions if v["univers"] == entier
                            and float(v["sl"]) == 0.025 and float(v["horizon"]) == 20.0]}
    # LE MÊME FLUX DE TIRAGES QUE LA RÉFÉRENCE : un générateur NEUF de graine GRAINE, puis les sous-familles L'UNE APRÈS
    # L'AUTRE dans l'ordre TTE, URW, DG, univers entier, tp seul (REFK §4, script `mesurer.py` : « générateur NEUF de même
    # graine, sous-familles dans l'ordre affiché », calibré sur l'expert, complement_par_valeur.py). Mesuré le 28-11-2026
    # sur les séries de REFK : ce flux redonne 11.66 · 12.31 · 9.68 · 12.94 · 3.00 ; un générateur neuf par sous-famille
    # donnait 3.20 pour le tp seul, hors de la bande de ±5 % (passage GitHub 46182150327)
    rng = np.random.default_rng(GRAINE)
    for nom, membres in familles.items():
        sel = [rang_a[v] for v in membres if v in rang_a]
        attendu = ref["sous_familles"][nom]
        if not sel:
            ok = False
            lignes.append("SOUS-FAMILLE %s : aucune version avec opérations ÉCART" % nom)
            continue
        kf = k_de_la_barre(_barre_du_maximum(_racine_de_la_correlation(Xa[sel]), rng, ref["tirages_des_sous_familles"],
                                             alpha), alpha)
        bon = abs(kf - attendu) <= tol * attendu
        ok = ok and bon
        lignes.append("SOUS-FAMILLE %-15s %d versions : k plein %.2f (référence %.2f ± %.0f %%) %s"
                      % (nom, len(sel), kf, attendu, 100 * tol, "REPRODUIT" if bon else "ÉCART"))
    # LA RESSEMBLANCE EN UN JETON (collège) : AFFICHÉE, NON COMPARÉE — les chiffres publiés portaient sur l'ancienne
    # période et n'ont pas été recalculés sur la partie de réglage (A-1127, REFK)
    cle = {(v["tp"], v["sl"], v["horizon"], v["univers"]): v["id_version"] for v in versions}
    table = lire_les_seuils(racine)
    # les opérations des SEULES versions affichées, rejouées par le jeu du calibrage, et valorisées sur le calendrier lu
    _initialiser(racine)
    p = _ETAT["p"]
    par_id = {v["id_version"]: v for v in versions}
    affichees = {cle[x] for x in (("0.02", "0.025", "20", entier), ("0.03", "0.025", "20", entier),
                                  ("0.08", "0.025", "20", entier), ("0.04", "0.025", "20", "DG"),
                                  ("0.04", "0.025", "20", "TTE"))}
    ops = {vid: _jouer_une(par_id[vid])[1] for vid in sorted(affichees)}
    rang = {d: i for i, d in enumerate(cal)}
    valeurs = sorted({o["valeur"] for o_s in ops.values() for o in o_s})
    close = {m: {b["date"]: b["close"] for b in p["cours"][m]} for m in valeurs}
    dates_m = {m: [d for d in sorted(close[m]) if d in rang] for m in valeurs}
    for nom, a, b in (("tp2_tp3", ("0.02", "0.025", "20", entier), ("0.03", "0.025", "20", entier)),
                      ("tp2_tp8", ("0.02", "0.025", "20", entier), ("0.08", "0.025", "20", entier)),
                      ("dg_tte", ("0.04", "0.025", "20", "DG"), ("0.04", "0.025", "20", "TTE"))):
        va, vb = cle[a], cle[b]
        oa, ob = _un_jeton(ops[va]), _un_jeton(ops[vb])
        mesure = se_ressemblent(list(_serie_valorisee_chaque_soir(oa, close, dates_m, rang)),
                                list(_serie_valorisee_chaque_soir(ob, close, dates_m, rang)),
                                jours_en_position(oa, dates_m), jours_en_position(ob, dates_m), table)
        lignes.append("RESSEMBLANCE %s (%s contre %s, un jeton) : ρ = %.3f · chevauchement = %.3f · semblables : %s "
                      "(NON VÉRIFIÉ — référence du collège sur l'ancienne période, non recalculée)"
                      % (nom, va, vb, mesure["correlation"], mesure["chevauchement"], mesure["semblables"]))
    lignes.append("CALIBRAGE : %s (durée totale %.0f s)" % ("REPRODUIT" if ok else "NON REPRODUIT", time.time() - debut))
    return ok, lignes


def main(argv):
    """La ligne de commande : « <racine> --calibrer-c5 [--raccourci] [--processus=N] [--figer-le-temoin] ».

    ① RÔLE — Lancer le calibrage et rendre un code de sortie qui peut rougir (R-734).
    ② CONTEXTE D'APPEL — À la main ; l'épreuve longue « EssaisRessemblance ».
    ③ ENTRÉE — `argv` : les arguments.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Ne rend rien : sort par 0 (reproduit), 1 (non reproduit), 2 (impossible).
      [rend: rien]
    ⑥ TRAITEMENT — lire les arguments ; `calibrer_sur_c5` ; afficher le compte rendu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un calibrage qui n'a pas pu tourner ne doit jamais sortir en 0.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche ; lance le calibrage.
    ⑪ TERMINAISON — SORT DU PROGRAMME par sys.exit.
      [sort: oui]
    """
    args = [a for a in argv if not a.startswith("--")]
    options = [a for a in argv if a.startswith("--")]
    processus = 2
    for o in options:
        if o.startswith("--processus="):
            processus = int(o.split("=", 1)[1])
        elif o not in ("--calibrer-c5", "--raccourci", "--figer-le-temoin"):
            print("option inconnue : %s" % o)
            sys.exit(2)
    if len(args) != 1 or "--calibrer-c5" not in options:
        print(__doc__.split("②")[1].split("③")[0])
        sys.exit(2)
    try:
        ok, lignes = calibrer_sur_c5(os.path.abspath(args[0]), "--raccourci" in options, processus,
                                     "--figer-le-temoin" in options)
    except Exception as e:  # R-734 : tout échec est un code non nul, jamais un 0
        print("CALIBRAGE IMPOSSIBLE : %s : %s" % (type(e).__name__, e))
        sys.exit(2)
    print("\n".join(lignes))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
