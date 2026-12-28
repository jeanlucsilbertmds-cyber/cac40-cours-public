#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU SHARPE DÉGONFLÉ PAR GROUPES (lot SHARPE du plan R505, Mer 02-12-2026). Simulation uniquement : on
mesure des rendements passés ou fictifs, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Décision de Jean-Luc du 02-12-2026 à 13h43 (BACKLOG A-1152, « Oui, prends la façon publiée ») : au
contrôle 1 du juge (R-505 v2, étape 5), le Sharpe dégonflé de Bailey et López de Prado (2014) prend N = le NOMBRE DE
GROUPES de versions semblables. DEPUIS LA DÉCISION DE JEAN-LUC DU 10-12-2026 À 20h32 (BACKLOG A-1385, « 1 et documente
absolument en autoportant ») : V, la variance des Sharpe essayés (« le niveau de la chance »), n'est plus mesurée sur
les groupes envoyés — elle vaut 1/(T − 1), la variance du Sharpe sous le pur hasard (Lo 2002), T = nombre de séances
jugées ; le refus « moins de deux Sharpe de groupe définis… V n'existe pas », qui rendait le contrôle INCONNU, a
disparu par construction (E1f, E1i ; sabotages S2, S25, S26). Le calcul vit à UN SEUL endroit
(`MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes`, groupes formés par
`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.grouper_les_versions_semblables`, mesureur du juge
`MODULE_JUGEMENT.mesurer_le_sharpe_degonfle_par_groupes`). Ces épreuves prouvent qu'il est juste, qu'il REPRODUIT AU BIT
PRÈS le calcul « à la façon des auteurs » que fait le banc (programmes/BANC_DES_STRATEGIES_SIMULEES.py,
`_jouer_une_idee` : N = nombre de groupes des versions envoyées, celui qui donne « n_auteurs »), et l'état publié par B1
dans sa colonne historique « dsr_auteurs » (etudes/R505_V2/preuves/B1/T0.txt à T3.txt, écrits avant que la colonne
devienne une copie d'A-1239), et que chaque sabotage les fait rougir. Depuis le 11-12-2026 (A-1395, décision de
Jean-Luc à 13h00), le banc n'écrit plus de colonne « dsr_auteurs » : c'était une copie de « dsr_a1239 », et la sonde
d'E2 la lisait — E2 comparait donc le calcul des auteurs à une copie du calcul A-1239. La sonde lit désormais le
résultat du calcul des auteurs lui-même, avant que la variable soit réécrasée — E12 le prouve (sabotage S29).

① RÔLE — Éprouver le calcul du contrôle 1 à la façon des auteurs.
② CONTEXTE D'APPEL — À la main ou par GitHub (code « ShB1 » de tests/LANCEMENT_DES_EPREUVES.json) :
    python3 -B tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py <racine>
        E1 à E5, et E2 sur UNE idée du banc (environ 40 s)
    … <racine> --saboter            chaque sabotage, sur une copie (environ 2 min)
    … <racine> <NOM_DU_SABOTAGE>    un seul sabotage
    … <racine> --reproduire-b1 [--tranche <k> <n>]   E2 sur les idées de B1 où au moins une version est jugée
        (134 sur 320). D'un tenant : coupée à 19 136 s au passage GitHub 48911004157 (90 idées sur 134, environ 212 s
        par idée ; « environ 1 h 30 », écrit ici jusqu'au 12-12-2026, était faux). Sur GitHub : famille « ShB1 » de
        tests/LANCEMENT_DES_EPREUVES.json, 6 tranches ShB1T0 à ShB1T5 (A-1378, action A3, Jean-Luc 12-12-2026 13h42),
        environ 3 200 à 5 900 s chacune ; répartition éprouvée par tests/EPREUVES_DES_TRANCHES_DE_SHB1_Sam_12-12-2026.py
    … <copie> --cas [--avec-b1]     usage interne des sabotages
③ ENTRÉE — La racine d'un dépôt : programmes/, gouvernance/REGISTRE_REGLES.md, donnees/cours_maitre.csv,
  donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv, etudes/R505_V2/preuves/B1/T0.txt à T3.txt.
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy (le banc et la ressemblance l'exigent).
⑤ SORTIE — Une ligne VERT/ROUGE par cas, puis « VERDICT ». UNE valeur : le code de sortie — 0 tout est vert (ou, avec
  --saboter, chaque sabotage a fait rougir) · 1 un rouge (ou un sabotage resté vert) · 2 l'épreuve n'a pas pu tourner
  (donnée manquante, ancre de sabotage introuvable, option inconnue — R-734).
⑥ TRAITEMENT — E1 calcul sur un cas écrit à la main, confronté à un calcul indépendant (module statistics) · E2
  reproduction du banc : le banc est rejoué tel quel, avec deux SONDES posées en mémoire (jamais sur le disque) qui
  relèvent ses groupes, ses séries et la probabilité de son calcul des auteurs (avant le réécrasement par A-1239) ; on refait groupes et probabilité par le calcul
  unique, et l'on exige l'égalité EXACTE avec le banc et l'état publié dans T*.txt · E3 cas réel (cours de
  donnees/cours_maitre.csv, 2025-2026, achat-conservation de cinq valeurs, l'une en deux versions) · E4 le seuil est
  LU dans le fichier des seuils (0,05 → PASSE, 0,01 → BLOQUE pour 1 − p = 0,03) · E5 la grille confronte à k les
  versions couvertes, pas N · E6 (lot SHFIX, défaut SH-2 de Cowork) les groupes doivent couvrir EXACTEMENT les
  versions envoyées au juge : groupes partiels ou version comptée deux fois → refus, INCONNU à la grille · E7 (lot
  SHFIX, défaut SH-1) les groupes sont formés par ONC, l'algorithme des auteurs : familles fictives retrouvées, une
  version « pont » ne les fusionne pas (l'ancien regroupement, refait dans l'épreuve, les fusionne : cas calibré) ·
  E1c, E1h et E3c (lot SHFIX, défaut SH-3) : la série d'un groupe est agrégée en inverse des variances · E8 (lot
  ONC) l'écriture accélérée d'ONC rend les mêmes nombres au bit près que celle du lot SHFIX (anciennes écritures
  recopiées comme témoins, empreintes de quatre cas fixes ; E8e, réparation BaremeFrais du 02-12-2026 : `carres` à
  plusieurs tranches dont une partielle) · E9 (lot ONC) le plafond est lu à un seul endroit
  (ONC_PLAFOND_DES_GROUPES) ; (lot ONC-REPLI, 09-12-2026) le contrôle des deux plafonds est RETIRÉ : un jeu
  « instable » rend la partition d'ONC, ONC qui lève ou qui rend au moins plafond − 1 groupes passe au repli
  Bonferroni (chaque version seule), jamais d'erreur, la méthode toujours dite · E10 (lot ONC-REPLI) la méthode et sa
  raison montent jusqu'au détail du contrôle 1 de la grille ; une méthode fausse ou un repli muet → INCONNU · E11
  (A-1385, points du superviseur R-759 du 10-12-2026) T, qui fait V = 1/(T − 1), est la longueur de la série jugée :
  une série de groupe d'une autre longueur → refus nommé (sabotage S27) ; T jamais pris sur une série de groupe (S28) ·
  E12 (défaut D2 du RELU PRÉPARATOIRE 3 de Cowork, 11-12-2026) la sonde relève le calcul des auteurs sur une idée B2
  FABRIQUÉE où les deux N diffèrent (4 contre 3) ; sabotage S29 : la sonde remise après le réécrasement par A-1239,
  qu'E2 ne voit pas (N égaux sur B1 → probabilités égales au bit depuis A-1385).
⑦ UNITÉ — Rendements : fractions par séance ; Sharpe par séance ; probabilités : fractions.
⑧ POURQUOI — R-731 et R-740 : une épreuve par propriété, un cas réel (R-732), des sabotages qui doivent rougir.
⑨ CE QUI CLOCHE — ① MESURÉ : dans les 320 idées de B1, chaque idée forme UN SEUL groupe ; E2 n'éprouve donc que le
  chemin N = 1 ; le chemin à plusieurs groupes est éprouvé par E1 et E3 seulement. Le sabotage « V sur toutes les
  versions » ne peut donc PAS faire rougir E2 (N = 1 n'emploie pas V) : il rougit par E1 et E3. ② E2 rejoue le banc sur
  la version COURANTE des modules : un écart d'état avec T*.txt peut venir d'un module changé depuis B1, pas du calcul ;
  la raison est affichée.
⑩ EFFET — Écrit des copies temporaires (sabotages), effacées à la fin ; n'écrit rien dans la racine.
⑪ TERMINAISON — Rend un code de sortie ; un sous-processus de sabotage est borné à 900 s.
"""
import glob
import json
import math
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import types

IDEE_LOCALE = 20550202        # l'idée de B1 la plus courte qui porte des PASSE et des BLOQUE (25 s au banc)
# E12 (défaut D2 du RELU PRÉPARATOIRE 3 de Cowork, 11-12-2026) : une idée du banc B2 dans un monde RÉDUIT, où le N des
# auteurs et le N d'A-1239 DIFFÈRENT (mesuré le 11-12-2026 : 124 versions jugées, toutes à n_auteurs 4 / n_a1239 3,
# 51 s) ; la même que IDEE_REDUITE de tests/EPREUVES_DU_BANC_B2_A_PLUSIEURS_GROUPES_Mer_02-12-2026.py
IDEE_A_N_DIFFERENTS = (20261203, 0.6, 0.0)   # graine, talent, dérive
B1 = "etudes/R505_V2/preuves/B1"
SEUILS = "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv"

# LES SONDES : deux lignes ajoutées EN MÉMOIRE au texte du banc, après deux ancres qui doivent exister une fois chacune.
SONDES = [
    ('            res["k"], res["groupes"] = k, groupes\n',
     '            _SONDE.append(("groupes", L, list(env), groupes, {i: list(par_version[i]["r30"]) for i in env},\n'
     '                           {i: list(gains70[i]) for i in env}, None))\n'),   # réunion 3 : le banc groupe par ONC,
    # sans jours en position (décision du Chat de 21h33) ; la place reste, jamais lue par E2
    # A-1395 (11-12-2026) : la sonde est posée JUSTE APRÈS le calcul des auteurs (celui qui donne « n_auteurs »), avant
    # que `m` soit réécrasé par le calcul A-1239. Avant, elle lisait la colonne « dsr_auteurs », qui était une COPIE de
    # « dsr_a1239 » (m réécrasé) — colonne retirée ce jour ; l'état est calculé ici, au seuil du banc.
    ('                j["n_auteurs"] = None if m is None else m["nombre_d_essais"]\n',
     '                _SONDE.append(("dsr", L, i, None if m is None else m["sharpe_degonfle"], "INCONNU" if m is None else '
     '("PASSE" if 1.0 - m["sharpe_degonfle"] < S["dsr_risque"] else "BLOQUE")))\n'),
]

# LES SABOTAGES : (fichier, texte exact, remplacement, rejouer E2 ?). Chacun doit faire rougir au moins un cas.
SABOTAGES = {
    "S1_N_egal_k_remis": ("programmes/MODULE_SHARPE_DEGONFLE.py", "    ng = len(groupes)\n",
                          "    ng = sum(len(g) for g in groupes)\n", True),
    # A-1385 (10-12-2026) : l'ancien S2 (« V sur toutes les versions » au lieu des groupes) n'a plus d'objet — V ne se
    # mesure plus sur aucune liste de Sharpe ; son ancre (« sharpes = [sharpe_d_un_groupe(g) for g in groupes] »)
    # n'existait d'ailleurs plus depuis le lot R3B, ce qui faisait rendre 2 à « --saboter » (ANCRE MANQUANTE). Les trois
    # gardes d'A-1385 ont chacune leur sabotage : V remesurée sur les groupes, V = 1/T au lieu de 1/(T − 1), le refus
    # « moins de deux Sharpe » remis.
    "S2_V_remesuree_sur_les_groupes": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                       "        v = variance_des_sharpe_du_hasard(m[\"n_observations\"])\n",
                                       "        v = (lambda s: sum((x - sum(s) / len(s)) ** 2 for x in s) / (len(s) - 1))("
                                       "[x for x in sharpes if x is not None])\n", False),
    "S25_V_sur_T_au_lieu_de_T_moins_1": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                         "    return 1.0 / (n_observations - 1)\n", "    return 1.0 / n_observations\n",
                                         False),
    "S26_refus_moins_de_deux_remis": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                      "        m = moments_des_rendements(rendements)\n",
                                      "        if len([x for x in sharpes if x is not None]) < 2:\n"
                                      "            raise ValueError(\"moins de deux Sharpe de groupe définis : V n'existe pas\")\n"
                                      "        m = moments_des_rendements(rendements)\n", False),
    # A-1385, points du superviseur R-759 du 10-12-2026 : la vérification des longueurs retirée (E11a, E11b rougissent),
    # puis T pris sur une série de groupe au lieu de la série jugée (E11c rougit : sans série de groupe, pas de T)
    "S27_longueurs_non_verifiees": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                    "    if raison_longueurs:\n        raise ValueError(raison_longueurs)\n", "", False),
    "S28_T_pris_sur_une_serie_de_groupe": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                           "        v = variance_des_sharpe_du_hasard(m[\"n_observations\"])\n",
                                           "        v = variance_des_sharpe_du_hasard(len(next(s for g in groupes for s in g)))\n",
                                           False),
    "S3_tout_en_un_groupe": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                             "        trouves = _onc(R, plafond, rng)\n",
                             "        trouves = [list(range(len(vivantes)))]\n", False),
    "S4_garde_D2_sur_N": ("programmes/MODULE_JUGEMENT.py", '"sharpe_degonfle": "versions_couvertes"}',
                          '"sharpe_degonfle": "nombre_d_essais"}', False),
    "S5_seuil_ecrit_dans_le_code": ("programmes/MODULE_JUGEMENT.py",
                                    '    s_dsr, r_dsr = seuil_de_la_loi(table, "sharpe_degonfle_risque_maximum")\n',
                                    '    s_dsr, r_dsr = 0.05, ""\n', False),
    "S6_moyenne_simple_remise": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                 "        poids.append(1.0 / vs if vs > 0 else 0.0)\n",
                                 "        poids.append(1.0)\n", False),
    # lot SHFIX (défaut SH-2) : le refus des groupes partiels retiré, puis le mesureur qui ne transmet plus le compte
    # réunion 3 (décision du Chat de 21h33) : le banc revient à un regroupement qui n'est pas celui du juge
    "S17_banc_hors_ONC": ("programmes/BANC_DES_STRATEGIES_SIMULEES.py",
                          "            groupes = CE.grouper_les_versions_semblables(env, gains70, None)   # ONC, plafond du juge\n",
                          "            groupes = [sorted(env)]\n", True),
    # défaut D2 (RELU PRÉPARATOIRE 3 de Cowork, 11-12-2026) : la ligne « n_auteurs », ancre de la sonde, remise APRÈS
    # le réécrasement de `m` par le calcul A-1239 — la sonde relève alors la probabilité d'A-1239 (l'ancien défaut
    # PC-3). E2 reste vert (N égaux sur B1, A-1385 : probabilités égales au bit) ; E12, à N différents, doit rougir.
    "S29_sonde_apres_le_reecrasement_A1239": (
        "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
        '                j["n_auteurs"] = None if m is None else m["nombre_d_essais"]\n'
        '                # A-1239 : N sur toutes les versions jouées, les membres non envoyés comptés sans série ; V = 1/(T − 1)\n'
        '                # (A-1385), qui ne dépend plus des séries des groupes\n'
        '                if groupes_tous is None:\n'
        '                    m = None\n'
        '                else:\n'
        '                    _e = set(env)\n'
        '                    m, r = J.mesurer_le_sharpe_degonfle_par_groupes(\n'
        '                        pv["r30"], [[par_version[x]["r30"] for x in g if x in _e] for g in groupes_tous],\n'
        '                        versions_envoyees=N, membres_sans_serie=[sum(1 for x in g if x not in _e) for g in groupes_tous])\n'
        '                j[N_DU_CALCUL[CALCUL_EN_VIGUEUR]] = None if m is None else m["nombre_d_essais"]   # « n_a1239 »\n',
        '                # A-1239 : N sur toutes les versions jouées, les membres non envoyés comptés sans série ; V = 1/(T − 1)\n'
        '                # (A-1385), qui ne dépend plus des séries des groupes\n'
        '                if groupes_tous is None:\n'
        '                    m = None\n'
        '                else:\n'
        '                    _e = set(env)\n'
        '                    m, r = J.mesurer_le_sharpe_degonfle_par_groupes(\n'
        '                        pv["r30"], [[par_version[x]["r30"] for x in g if x in _e] for g in groupes_tous],\n'
        '                        versions_envoyees=N, membres_sans_serie=[sum(1 for x in g if x not in _e) for g in groupes_tous])\n'
        '                j[N_DU_CALCUL[CALCUL_EN_VIGUEUR]] = None if m is None else m["nombre_d_essais"]   # « n_a1239 »\n'
        '                j["n_auteurs"] = None if m is None else m["nombre_d_essais"]\n',
        True),
    "S7_groupes_partiels_acceptes": ("programmes/MODULE_SHARPE_DEGONFLE.py", "    if couvertes != versions_envoyees:\n",
                                     "    if False:\n", False),
    # ancre recalée le 10-12-2026 (A-1385) : depuis le lot R3B (03-12-2026, d769f6afe) l'appel du mesureur porte
    # « versions_envoyees=versions_envoyees, » suivi de membres_sans_serie ; l'ancienne ancre (« …)\n ») n'existait
    # plus et « --saboter » s'arrêtait là (ANCRE MANQUANTE, code 2), sans jouer S9 à S24. Le sabotage est le même :
    # le mesureur transmet le nombre de séries reçues au lieu du compte des versions envoyées.
    "S8_compte_non_transmis": ("programmes/MODULE_JUGEMENT.py",
                               "versions_envoyees=versions_envoyees,\n",
                               "versions_envoyees=sum(len(g) for g in series_par_groupe),\n", False),
    # lot SHFIX (défaut SH-1) : ONC privé du choix de K (K = 2 toujours). La « distance des distances » et la reprise
    # des groupes faibles n'ont PAS de sabotage qui morde (silhouette sur 1 − R au lieu de la distance des distances :
    # resté vert le 02-12-2026) : dit dans la note, passe ④.
    "S9_K_fige_a_2": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                      "        for K in range(2, plafond + 1):\n", "        for K in range(2, 3):\n", False),
    "S10_version_vide_dans_ONC": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                  "if not X[j].max() > X[j].min()]\n", "if False]\n", False),
    # lot ONC (02-12-2026) : le plafond ignoré (retour à m − 1), puis abaissé sous le nombre de familles de E9 ; le
    # contrôle des deux plafonds retiré ; l'accélération faussée en trois points (groupes vidés non repris, quotient
    # des silhouettes, dernier bit des distances)
    "S11_plafond_ignore": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                           "        plafond = ONC_PLAFOND_DES_GROUPES if plafond is None else plafond\n",
                           "        plafond = len(vivantes) if plafond is None else plafond\n", False),
    "S12_plafond_a_10": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py", "ONC_PLAFOND_DES_GROUPES = 30\n",
                         "ONC_PLAFOND_DES_GROUPES = 10\n", False),
    # (« centre déjà pris remis au tirage » : resté VERT le 02-12-2026 — mutant équivalent, un point à distance nulle
    # d'un centre a le même vecteur que lui ; retiré, dit dans la note)
    "S13_groupes_vides_non_repris": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                     "        if np.bincount(nouvelles, minlength=K).min() == 0:",
                                     "        if False:", False),
    "S14_silhouette_a_sur_ti": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                "        a = sommes[lignes, pos] / (ti - 1.0)\n",
                                "        a = sommes[lignes, pos] / ti\n", False),
    "S15_distances_faussees_d_un_bit": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py", "    d2 -= g\n",
                                        "    d2 -= g\n    d2 *= 1.0000000000000002\n", False),
    # réparation BaremeFrais (passage 46980210976) : la tranche partielle de `carres` prend le tampon entier — vu par
    # E8e seul (E8b n'a qu'une tranche, pleine)
    "S18_tranche_partielle_pleine": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                     "            t = tampon[: b - a]\n", "            t = tampon\n", False),
    # même réparation : la seconde tranche n'est plus écrite (distances nulles, sans exception) — vu par E8e seul
    "S19_seconde_tranche_a_zero": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                   "            out[a:b] = t.sum(axis=1)\n",
                                   "            out[a:b] = t.sum(axis=1) if a == 0 else 0.0\n", False),
    # lot ONC-REPLI (09-12-2026) : l'ancien S16 (contrôle des deux plafonds retiré) n'a plus d'objet — le contrôle
    # n'existe plus. Chaque garde de la règle du repli a son sabotage : le repli au plafond retiré, la borne déplacée
    # d'un cran, l'exception d'ONC qui remonte, la méthode perdue en route (juge, grille), un repli sans raison accepté
    "S16_repli_au_plafond_retire": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                    "        if repli_possible and trouves is not None and len(trouves) >= plafond - 1:\n",
                                    "        if False:\n", False),
    "S20_borne_du_repli_au_plafond": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                      "and len(trouves) >= plafond - 1:\n", "and len(trouves) >= plafond:\n", False),
    "S21_exception_d_ONC_qui_remonte": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                                       "            if not repli_possible:\n                raise\n",
                                       "            raise\n", False),
    "S22_methode_non_transmise_au_juge": ("programmes/JUGER_UNE_FICHE.py",
                                          "             methode_du_nombre_d_essais=envoi[\"methode_du_nombre_d_essais\"],\n",
                                          "", False),
    "S23_grille_perd_la_methode": ("programmes/MODULE_JUGEMENT.py",
                                   "    gardes = list(attendus) + [c for c in (CT.CHAMPS_FACULTATIFS_DES_CONTROLES.get(cle) "
                                   "or {}) if c in detail]\n", "    gardes = list(attendus)\n", False),
    "S24_repli_sans_raison_accepte": ("programmes/CONTRATS_DES_FICHIERS.py",
                                      "        if m == METHODES_DU_NOMBRE_D_ESSAIS[1] and not r.strip():\n",
                                      "        if False:\n", False),
}

ROUGES = []


def ok(nom, cond, detail=""):
    """Écrit une ligne VERT ou ROUGE et retient les rouges.
    ① RÔLE — le verdict d'un cas · ② CONTEXTE D'APPEL — chaque épreuve · ③ ENTRÉE — nom, condition, détail ·
    ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — UNE valeur : la condition, en booléen [rend: 1] · ⑥ TRAITEMENT — imprimer ·
    ⑦ UNITÉ — — · ⑧ POURQUOI — sortie capturée (R-740) · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — imprime, modifie ROUGES ·
    ⑪ TERMINAISON — rend. [sort: non]"""
    print("  %s %s%s" % ("VERT " if cond else "ROUGE", nom, ("  — %s" % (detail,))[:400] if detail != "" else ""),
          flush=True)
    if not cond:
        ROUGES.append(nom)
    return bool(cond)


def modules(racine):
    """Importe les modules du calcul depuis la racine.
    ① RÔLE — un seul chargement · ② CONTEXTE D'APPEL — `main` · ③ ENTRÉE — la racine · ④ CONDITIONS D'ENTRÉE —
    racine/programmes existe · ⑤ SORTIE — UNE valeur : (SD, CE, J) [rend: 1] · ⑥ TRAITEMENT — chemin d'import en tête,
    import · ⑦ UNITÉ — — · ⑧ POURQUOI — les sabotages tournent dans un processus neuf par copie · ⑨ CE QUI CLOCHE — un
    module déjà importé d'une autre racine ne se recharge pas (un processus par racine) · ⑩ EFFET — modifie sys.path ·
    ⑪ TERMINAISON — rend ou lève ImportError. [sort: non]"""
    p = os.path.join(os.path.abspath(racine), "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import MODULE_SHARPE_DEGONFLE as SD
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as CE
    import MODULE_JUGEMENT as J
    return SD, CE, J


def seuil_lu(racine, J):
    """Rend le seuil du contrôle 1 LU dans le fichier des seuils (jamais écrit ici).
    ① RÔLE — la barre de la loi · ② CONTEXTE D'APPEL — E2, E4 · ③ ENTRÉE — racine, J · ④ CONDITIONS D'ENTRÉE — le
    fichier des seuils lisible · ⑤ SORTIE — UNE valeur : le seuil (fraction) [rend: 1] · ⑥ TRAITEMENT —
    `J.table_des_seuils_en_attente` puis `J.seuil_de_la_loi` · ⑦ UNITÉ — fraction · ⑧ POURQUOI — le seuil se lit dans la
    loi · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — lit un fichier · ⑪ TERMINAISON — rend ou lève ValueError. [sort: non]"""
    v, r = J.seuil_de_la_loi(J.table_des_seuils_en_attente(racine), "sharpe_degonfle_risque_maximum")
    if v is None:
        raise ValueError("seuil du contrôle 1 illisible : %s" % r)
    return v


def etat(p, seuil):
    """Rend l'état du contrôle 1 pour une probabilité (None → INCONNU).
    ① RÔLE — la règle de la grille (1 − p < seuil) · ② CONTEXTE D'APPEL — E2 · ③ ENTRÉE — p, seuil · ④ — ·
    ⑤ SORTIE — UNE valeur : « PASSE », « BLOQUE » ou « INCONNU » [rend: 1] · ⑥ — comparaison stricte · ⑦ — fraction ·
    ⑧ — comme la grille et le banc · ⑨ — — · ⑩ — aucun · ⑪ — rend. [sort: non]"""
    return "INCONNU" if p is None else ("PASSE" if 1.0 - p < seuil else "BLOQUE")


# ── E1 : un cas écrit à la main, confronté à un calcul indépendant ─────────────────────────────────────────────────
def e1(SD, J):
    """E1 — Le calcul par groupes est juste sur un cas écrit à la main.
    ① RÔLE — exactitude · ② CONTEXTE D'APPEL — `suite_rapide` · ③ ENTRÉE — SD, J · ④ — · ⑤ SORTIE — aucune
    [rend: 0] · ⑥ TRAITEMENT — cinq versions en trois groupes ; Sharpe de groupe refaits par `statistics` ; la
    formule de `SD.sharpe_degonfle` (calibrée sur l'article par ailleurs) reçoit N = 3 et V = 1/(T − 1) = 1/11, écrit
    ici à la main (A-1385, Jean-Luc 10-12-2026 à 20h32 : V théorique du pur hasard, Lo 2002) ; E1d, E1f et E1i
    éprouvent qu'aucune série de groupe n'entre dans V et que le refus « moins de deux Sharpe » a disparu ·
    ⑦ — · ⑧ — R-731 · ⑨ — — · ⑩ — imprime · ⑪ — rend. [sort: non]"""
    a = [0.012, -0.004, 0.009, 0.001, -0.007, 0.015, 0.003, -0.002, 0.008, 0.004, -0.001, 0.006]
    b = [0.010, -0.002, 0.007, 0.002, -0.006, 0.012, 0.004, -0.003, 0.006, 0.005, 0.000, 0.004]
    c = [-0.003, 0.005, -0.001, 0.004, 0.002, -0.006, 0.001, 0.003, -0.002, 0.000, 0.005, -0.004]
    d = [0.002, 0.001, 0.003, -0.004, 0.006, 0.000, -0.002, 0.004, 0.001, 0.002, -0.003, 0.005]
    e = [0.003, 0.000, 0.002, -0.003, 0.005, 0.001, -0.001, 0.003, 0.002, 0.001, -0.002, 0.004]
    groupes = [[a, b], [c], [d, e]]

    def sh_ref(series):
        """Sharpe d'ensemble refait par statistics, séries agrégées en inverse des variances (calcul indépendant).
        ① RÔLE — référence · ② E1 · ③ séries · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ poids 1 ÷ variance normés, série
        agrégée, moyenne ÷ stdev · ⑦ par séance · ⑧ indépendance (lot SHFIX, SH-3 : López de Prado et Lewis 2019,
        annexe A.4) · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        w = [1 / statistics.variance(s) for s in series]
        w = [x / sum(w) for x in w]
        agr = [sum(wi * xi for wi, xi in zip(w, x)) for x in zip(*series)]
        return statistics.mean(agr) / statistics.stdev(agr)

    def sh_simple(series):
        """Sharpe de la moyenne SIMPLE (l'ancienne façon, pour prouver que le cas distingue les deux).
        ① RÔLE — témoin · ② E1 · ③ séries · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ moyenne, stdev · ⑦ par séance ·
        ⑧ calibrer le cas sur un résultat qui doit différer · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        moy = [statistics.mean(x) for x in zip(*series)]
        return statistics.mean(moy) / statistics.stdev(moy)
    shs = [sh_ref(g) for g in groupes]
    mo = SD.moments_des_rendements(a)
    v_hasard = 1.0 / 11        # A-1385 : V = 1/(T − 1), T = 12 séances jugées (la série a), écrit à la main
    ref = SD.sharpe_degonfle(mo["sharpe"], 3, v_hasard, mo["n_observations"], mo["asymetrie"],
                             mo["aplatissement"])["probabilite"]
    r = SD.sharpe_degonfle_par_groupes(a, groupes, versions_envoyees=5)
    ok("E1a N = nombre de groupes (3), versions couvertes = 5",
       r["nombre_d_essais"] == 3 and r["nombre_de_groupes"] == 3 and r["versions_couvertes"] == 5,
       (r["nombre_d_essais"], r["versions_couvertes"]))
    ok("E1b probabilité = calcul indépendant (V = 1/11 écrit à la main, A-1385), à 1e-12, et V rendue = 1/11",
       abs(r["probabilite"] - ref) < 1e-12 and r["variance_des_sharpe"] == v_hasard, (r["probabilite"], ref,
                                                                                         r["variance_des_sharpe"]))
    ok("E1c Sharpe de chaque groupe = calcul indépendant, à 1e-12",
       all(abs(x - y) < 1e-12 for x, y in zip(r["sharpes_des_groupes"], shs)), (r["sharpes_des_groupes"], shs))
    ok("E1h le cas distingue l'inverse des variances de la moyenne simple (groupes [a, b] et [d, e])",
       abs(sh_ref(groupes[0]) - sh_simple(groupes[0])) > 1e-6 and abs(sh_ref(groupes[2]) - sh_simple(groupes[2])) > 1e-6,
       (sh_ref(groupes[0]), sh_simple(groupes[0])))
    # A-1385 : l'ancien E1d (« V sur les groupes ≠ V sur toutes les versions ») n'a plus d'objet. À sa place : le cas
    # DISTINGUE la V théorique de la V mesurée sur les groupes (sinon E1b ne verrait pas une V remesurée, sabotage S2),
    # et changer les séries des groupes, à N égal, ne change pas la probabilité (aucune série de groupe n'entre dans V).
    mesuree = statistics.variance(shs)
    ref_mesuree = SD.sharpe_degonfle(mo["sharpe"], 3, mesuree, mo["n_observations"], mo["asymetrie"],
                                     mo["aplatissement"])["probabilite"]
    autres = SD.sharpe_degonfle_par_groupes(a, [[c], [d, e], [b, [x * 3 for x in c]]], versions_envoyees=5)
    ok("E1d V ne vient d'aucun groupe : le cas distingue V théorique et V mesurée, et d'autres groupes (N = 3) "
       "rendent la même probabilité au bit", abs(ref_mesuree - ref) > 1e-6 and autres["probabilite"] == r["probabilite"],
       (ref, ref_mesuree, autres["probabilite"]))
    un = SD.sharpe_degonfle_par_groupes(a, [[a, b, c, d, e]], versions_envoyees=5)
    ok("E1e un seul groupe → N = 1, identique au Sharpe probabiliste de seuil zéro (au bit près)",
       un["nombre_d_essais"] == 1 and un["probabilite"] == SD.sharpe_degonfle_d_une_serie(a, 1, [])["probabilite"],
       un["probabilite"])
    # A-1385 : ce cas rendait « moins de deux Sharpe de groupe définis… V n'existe pas » → INCONNU ; il est mesuré.
    m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, [[a], [[0.001] * 12]], versions_envoyees=2)
    ref2 = SD.sharpe_degonfle(mo["sharpe"], 2, v_hasard, mo["n_observations"], mo["asymetrie"],
                              mo["aplatissement"])["probabilite"]
    ok("E1f deux groupes dont un sans Sharpe (écart-type nul) → MESURÉ (A-1385 : le refus « moins de deux Sharpe » a "
       "disparu), N = 2, V = 1/11", m is not None and raison == "" and m["nombre_d_essais"] == 2
       and abs(m["sharpe_degonfle"] - ref2) < 1e-12 and m["variance_des_sharpe"] == v_hasard, (raison, ref2,
                                                                                              (m or {}).get("sharpe_degonfle")))
    # A-1385, le cas du défaut (/tmp/c1_repro/repro.py en petit) : UNE famille envoyée (2 versions dans le groupe 1),
    # 3 groupes ONC sur toutes les versions jouées (N = 3), les groupes 2 et 3 sans aucune série des 30 % (versions
    # jouées non envoyées) → un seul Sharpe de groupe défini ; avant : INCONNU quelle que soit la qualité
    m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, [[a, b], [], []], versions_envoyees=42,
                                                        membres_sans_serie=[0, 20, 20])
    ref3 = SD.sharpe_degonfle(mo["sharpe"], 3, v_hasard, mo["n_observations"], mo["asymetrie"],
                              mo["aplatissement"])["probabilite"]
    ok("E1i une seule famille envoyée, N = 3 (deux groupes sans série) → MESURÉ, N = 3, V = 1/11, jamais INCONNU",
       m is not None and raison == "" and m["nombre_d_essais"] == 3 and m["versions_couvertes"] == 42
       and abs(m["sharpe_degonfle"] - ref3) < 1e-12, (raison, ref3, (m or {}).get("sharpe_degonfle")))
    m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, groupes, versions_envoyees=5)
    ok("E1g le mesureur du juge porte les champs du contrat (sharpe_degonfle, nombre_d_essais, versions_couvertes)",
       m is not None and m["sharpe_degonfle"] == r["probabilite"] and m["nombre_d_essais"] == 3
       and m["versions_couvertes"] == 5, raison)


# ── E6 : les groupes doivent couvrir TOUTES les versions envoyées (lot SHFIX, défaut SH-2) ─────────────────────────
def e6(SD, J):
    """E6 — Une liste de groupes partielle, ou une version comptée deux fois, est refusée ; un calcul complet ne change pas.
    ① RÔLE — éprouver le refus ⓪ de `sharpe_degonfle_par_groupes` (SH-2 : « k=168, N=1 groupe(s), versions
    couvertes=170 -> PASSE » alors que 2 695 versions étaient envoyées) · ② CONTEXTE D'APPEL — `suite_rapide` ·
    ③ ENTRÉE — SD, J · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — aucune [rend: 0] · ⑥ TRAITEMENT — (a) le cas de Cowork en
    petit : 6 versions envoyées, un seul groupe de 4 fourni → refus au calcul, INCONNU au mesureur ; (b) une version
    comptée deux fois (7 séries pour 6 envoyées) → refus ; (c) compte absent → TypeError ; (d) compte booléen ou nul →
    refus ; (e) groupes complets → probabilité identique au bit à celle d'avant le lot (mêmes N, V) ; (f) la grille,
    nourrie de la mesure refusée, rend INCONNU · ⑦ UNITÉ — fractions par séance · ⑧ POURQUOI — R-731 : chaque
    propriété neuve a son épreuve et son sabotage (S7, S8) · ⑨ CE QUI CLOCHE — le refus compte des séries, il ne les
    identifie pas (⑨ ⑤ du calcul) · ⑩ EFFET — imprime · ⑪ TERMINAISON — rend. [sort: non]"""
    a = [0.012, -0.004, 0.009, 0.001, -0.007, 0.015, 0.003, -0.002, 0.008, 0.004, -0.001, 0.006]
    b = [0.010, -0.002, 0.007, 0.002, -0.006, 0.012, 0.004, -0.003, 0.006, 0.005, 0.000, 0.004]
    c = [-0.003, 0.005, -0.001, 0.004, 0.002, -0.006, 0.001, 0.003, -0.002, 0.000, 0.005, -0.004]
    d = [0.002, 0.001, 0.003, -0.004, 0.006, 0.000, -0.002, 0.004, 0.001, 0.002, -0.003, 0.005]
    e = [0.003, 0.000, 0.002, -0.003, 0.005, 0.001, -0.001, 0.003, 0.002, 0.001, -0.002, 0.004]
    f = [0.001, 0.002, -0.001, 0.003, -0.002, 0.004, 0.000, 0.002, -0.001, 0.003, 0.001, -0.002]

    def refus(appel):
        """Rend le texte de l'erreur levée par `appel`, ou None s'il n'a rien levé.
        ① RÔLE — capter un refus · ② E6 · ③ une fonction sans argument · ④ — · ⑤ UNE valeur [rend: 1] ·
        ⑥ appeler, capter ValueError et TypeError · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        try:
            appel()
        except (ValueError, TypeError) as x:
            return "%s: %s" % (type(x).__name__, x)
        return None
    x = refus(lambda: SD.sharpe_degonfle_par_groupes(a, [[a, b, c, d]], versions_envoyees=6))
    ok("E6a groupes partiels (4 versions couvertes sur 6 envoyées) → refus du calcul",
       x is not None and "couvrent 4" in x, x)
    m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, [[a, b, c, d]], versions_envoyees=6)
    ok("E6b le même cas au mesureur du juge → mesure None et la raison (contrôle INCONNU)",
       m is None and "couvrent 4" in raison, raison)
    x = refus(lambda: SD.sharpe_degonfle_par_groupes(a, [[a, b], [c, d], [e, f, a]], versions_envoyees=6))
    ok("E6c une version comptée deux fois (7 séries pour 6 envoyées) → refus", x is not None and "couvrent 7" in x, x)
    x = refus(lambda: SD.sharpe_degonfle_par_groupes(a, [[a, b], [c, d], [e, f]]))
    ok("E6d compte des versions envoyées absent → refus (argument obligatoire)", x is not None and "TypeError" in x, x)
    x = [refus(lambda v=v: SD.sharpe_degonfle_par_groupes(a, [[a, b], [c, d], [e, f]], versions_envoyees=v))
         for v in (True, 0, 6.0)]
    ok("E6e compte booléen, nul ou non entier → refus", all(y is not None for y in x), x)
    g = [[a, b], [c, d], [e, f]]
    r = SD.sharpe_degonfle_par_groupes(a, g, versions_envoyees=6)
    mo = SD.moments_des_rendements(a)
    ref = SD.sharpe_degonfle(mo["sharpe"], 3, 1.0 / 11, 12, mo["asymetrie"], mo["aplatissement"])["probabilite"]
    ok("E6f groupes complets → probabilité identique au bit au calcul direct (N = 3, V = 1/(T − 1) = 1/11, A-1385), "
       "versions envoyées recopiées", r["probabilite"] == ref and r["versions_envoyees"] == 6
       and r["versions_couvertes"] == 6, (r["probabilite"], ref))
    t = {"sharpe_degonfle_risque_maximum": {"valeur": "0,05", "sens": "", "source": "E6"}}
    c1 = J.grille_de_validation(t, "2", 3, mesures_externes={"sharpe_degonfle": m})["controles"]["sharpe_degonfle"]
    ok("E6g la grille nourrie de la mesure refusée rend INCONNU", c1["etat"] == "INCONNU", c1)


# ── E7 : les groupes des auteurs (ONC) ne s'enchaînent pas (lot SHFIX, défaut SH-1) ─────────────────────────────
def e7(CE):
    """E7 — ONC retrouve des familles construites pour différer, et une version « pont » ne les fusionne pas.
    ① RÔLE — éprouver `CE.grouper_les_versions_semblables` (ONC) contre le défaut SH-1 de Cowork (« deux familles
    différentes peuvent être fusionnées de proche en proche ») · ② CONTEXTE D'APPEL — `suite_rapide` · ③ ENTRÉE — CE ·
    ④ CONDITIONS D'ENTRÉE — numpy · ⑤ SORTIE — aucune [rend: 0] · ⑥ TRAITEMENT — trois facteurs fictifs de 200
    séances (graine fixe) ; trois familles de cinq versions (facteur + bruit, corrélation ≈ 0,8 dans la famille) ;
    (a) sans pont : ONC rend EXACTEMENT les trois familles ; (b) avec une version « pont » (facteur 1 + facteur 2) :
    l'ancien regroupement (composantes connexes, corrélation ≥ 0,5, refait ici en Python pur) FUSIONNE les familles 1
    et 2 — le cas est donc discriminant —, ONC ne met jamais une version de la famille 1 avec une de la famille 2 ;
    (c) chaque version dans un groupe et un seul ; (d) le résultat ne dépend pas de l'ordre reçu ni de l'appel
    (graine fixe) ; (e) une version sans opération forme un groupe seule · ⑦ UNITÉ — fractions par séance ·
    ⑧ POURQUOI — R-731 ; un cas qui doit ÉCHOUER sous l'ancienne méthode (calibrage) · ⑨ CE QUI CLOCHE — familles
    fictives, bien séparées : la finesse d'ONC sur des familles qui se recouvrent n'est pas éprouvée ici (banc B2) ·
    ⑩ EFFET — imprime · ⑪ TERMINAISON — rend. [sort: non]"""
    import random
    rnd = random.Random(20261202)
    T = 200
    fac = [[rnd.gauss(0, 0.01) for _ in range(T)] for _ in range(3)]
    gains = {}
    for f in range(3):
        for v in range(5):
            gains["F%d_%d" % (f + 1, v)] = [x + rnd.gauss(0, 0.005) for x in fac[f]]
    familles = sorted(sorted(k for k in gains if k.startswith("F%d" % (f + 1))) for f in range(3))
    gr = CE.grouper_les_versions_semblables(list(gains), gains)
    ok("E7a sans pont : ONC rend exactement les trois familles", gr == familles, gr)

    def corr(x, y):
        """Corrélation de Pearson en Python pur. ① RÔLE — témoin indépendant · ② E7 · ③ deux séries · ④ — · ⑤ UNE
        valeur [rend: 1] · ⑥ statistics · ⑦ — · ⑧ indépendance · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        mx, my = statistics.mean(x), statistics.mean(y)
        num = sum((a - mx) * (b - my) for a, b in zip(x, y))
        return num / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    avec = dict(gains)
    avec["PONT"] = [a + b for a, b in zip(fac[0], fac[1])]
    ids = sorted(avec)
    parent = {i: i for i in ids}

    def chef(i):
        """Union-find témoin. ① RÔLE — l'ancien regroupement refait · ② E7 · ③ un identifiant · ④ — · ⑤ UNE valeur
        [rend: 1] · ⑥ remonter · ⑦ — · ⑧ calibrage · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        while parent[i] != i:
            i = parent[i]
        return i
    for x in ids:
        for y in ids:
            if x < y and corr(avec[x], avec[y]) >= 0.5:
                parent[chef(x)] = chef(y)
    ancien = {}
    for i in ids:
        ancien.setdefault(chef(i), []).append(i)
    fusion_ancienne = any(any(k.startswith("F1") for k in g) and any(k.startswith("F2") for k in g)
                          for g in ancien.values())
    ok("E7b calibrage : l'ancien regroupement (composantes connexes) FUSIONNE les familles 1 et 2 par le pont",
       fusion_ancienne, sorted(len(g) for g in ancien.values()))
    gr = CE.grouper_les_versions_semblables(ids, avec)
    melange = [g for g in gr if any(k.startswith("F1") for k in g) and any(k.startswith("F2") for k in g)]
    ok("E7c avec le pont : ONC ne met aucune version de la famille 1 avec une de la famille 2", not melange, gr)
    tous = sorted(k for g in gr for k in g)
    ok("E7d chaque version dans un groupe et un seul", tous == ids, len(tous))
    gr2 = CE.grouper_les_versions_semblables(list(reversed(ids)), avec)
    ok("E7e même résultat quel que soit l'ordre reçu, d'un appel à l'autre", gr2 == gr, gr2)
    avec["VIDE"] = [0.0] * T
    gr3 = CE.grouper_les_versions_semblables(sorted(avec), avec)
    # RESSERRÉ LE 28-12-2026 : depuis le repli d'ONC (09-12-2026), une version vide laissée dans les corrélations fait
    # échouer ONC, et le repli rend CHAQUE version seule — « VIDE » aussi : l'ancienne exigence restait verte et S10 ne
    # mordait plus. Les autres versions doivent garder EXACTEMENT leurs groupes : la version vide n'y change rien.
    ok("E7f une version sans opération forme un groupe seule, et les groupes des autres ne bougent pas",
       sorted(gr3) == sorted(gr + [["VIDE"]]), gr3)


# ── E8 et E9 : lot ONC (02-12-2026) — l'écriture accélérée rend les MÊMES nombres ; le plafond est lu à UN endroit ──
def _ancien_k_moyennes(np, X, K, rng, iterations):
    """L'ancienne écriture du k-moyennes (lot SHFIX, 2fe202f74), recopiée TELLE QUELLE comme témoin.
    ① RÔLE — témoin indépendant de E8b · ② `e8` · ③ numpy, X, K, rng, plafond d'itérations · ④ 2 ≤ K ≤ n − 1 ·
    ⑤ UNE valeur : les étiquettes [rend: 1] · ⑥ celui de 2fe202f74, mot pour mot · ⑦ — · ⑧ prouver « mêmes
    étiquettes » sans garder l'ancien module · ⑨ — · ⑩ fait avancer rng · ⑪ borné. [sort: non]"""
    n = X.shape[0]
    centres = [int(rng.integers(n))]
    d2 = ((X - X[centres[0]]) ** 2).sum(axis=1)
    while len(centres) < K:
        restants = np.array([i for i in range(n) if i not in centres])
        poids = d2[restants]
        s = poids.sum()
        if s > 0:
            c = int(restants[rng.choice(len(restants), p=poids / s)])
        else:
            c = int(restants[rng.integers(len(restants))])
        centres.append(c)
        d2 = np.minimum(d2, ((X - X[c]) ** 2).sum(axis=1))
    C = X[centres].copy()
    etiquettes = None
    for _ in range(iterations):
        dist = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2) if n * K * X.shape[1] <= 4_000_000 else (
            (X * X).sum(axis=1)[:, None] + (C * C).sum(axis=1)[None, :] - 2.0 * (X @ C.T))
        nouvelles = dist.argmin(axis=1)
        for k in range(K):
            if not (nouvelles == k).any():
                tailles = np.bincount(nouvelles, minlength=K)
                candidats = np.where(tailles[nouvelles] > 1)[0]
                loin = int(candidats[dist[candidats, nouvelles[candidats]].argmax()])
                nouvelles[loin] = k
        if etiquettes is not None and (nouvelles == etiquettes).all():
            break
        etiquettes = nouvelles
        C = np.array([X[etiquettes == k].mean(axis=0) for k in range(K)])
    return etiquettes


def _anciennes_silhouettes(np, Dx, etiquettes):
    """L'ancienne écriture des silhouettes (boucle par point, 2fe202f74), recopiée TELLE QUELLE comme témoin.
    ① RÔLE — témoin de E8a · ② `e8` · ③ numpy, distances, étiquettes · ④ deux groupes au moins · ⑤ UNE valeur
    [rend: 1] · ⑥ mot pour mot · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    labs = np.asarray(etiquettes)
    uniques = sorted(set(int(x) for x in labs))
    n = len(labs)
    sommes = np.stack([Dx[:, labs == u].sum(axis=1) for u in uniques], axis=1)
    tailles = np.array([(labs == u).sum() for u in uniques], dtype=float)
    pos = np.array([uniques.index(int(x)) for x in labs])
    s = np.zeros(n)
    for i in range(n):
        ti = tailles[pos[i]]
        if ti <= 1:
            continue
        a = sommes[i, pos[i]] / (ti - 1)
        autres = [sommes[i, j] / tailles[j] for j in range(len(uniques)) if j != pos[i]]
        b = min(autres)
        m = max(a, b)
        s[i] = 0.0 if m <= 0 else (b - a) / m
    return s


def _anciennes_distances(np, X):
    """L'ancienne écriture de la distance entre lignes (2fe202f74), témoin de E8c. ① RÔLE — témoin · ② `e8` ·
    ③ numpy, X · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ mot pour mot · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    sq = (X * X).sum(axis=1)
    d2 = sq[:, None] + sq[None, :] - 2.0 * (X @ X.T)
    d2[d2 < 0] = 0.0
    d = np.sqrt(d2)
    np.fill_diagonal(d, 0.0)
    return (d + d.T) / 2.0


def _familles_fictives(np, m, F, T, graine, bruit):
    """Rend des versions FICTIVES : F facteurs, chaque version = son facteur + un bruit (graine fixe).
    ① RÔLE — données d'épreuve (aucun cours réel) · ② `e8`, `e9` · ③ taille, familles, séances, graine, bruit ·
    ④ — · ⑤ TROIS valeurs : identifiants, {id : gains}, familles (listes triées, triées) [rend: 3] ·
    ⑥ numpy.random.default_rng · ⑦ fractions par séance · ⑧ rejouable · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(graine)
    fac = rng.normal(0, 0.01, (F, T))
    fam = np.arange(m) % F
    X = fac[fam] + rng.normal(0, 0.01 * bruit, (m, T))
    ids = ["V%03d" % i for i in range(m)]
    familles = sorted(sorted(ids[i] for i in range(m) if fam[i] == f) for f in range(F))
    return ids, {ids[i]: X[i].tolist() for i in range(m)}, familles


# Empreintes des groupes rendus par l'ANCIEN code (lot SHFIX, 2fe202f74), relevées le 02-12-2026 au lot ONC :
# (versions, familles, graine, bruit, plafond) → (N, sha256 du JSON des groupes, 16 premiers caractères)
EMPREINTES_ONC_SHFIX = {(40, 5, 1, 0.3, 39): (5, "94f8a4daf1c2a1b5"), (60, 12, 2, 1.5, 10): (2, "c1e28cdb479accd1"),
                        (16, 3, 1, 0.8, 15): (3, "1b59a004da6dd6cc"), (45, 4, 7, 2.5, 44): (3, "3366dee4cbe72cc2")}


def e8(CE):
    """E8 — L'écriture accélérée d'ONC (lot ONC) rend les mêmes nombres que celle du lot SHFIX, au bit près.
    ① RÔLE — prouver que l'accélération ne change AUCUN résultat · ② `suite_rapide` · ③ CE · ④ numpy ·
    ⑤ aucune [rend: 0] · ⑥ (a) silhouettes, (b) étiquettes du k-moyennes (même graine), (c) distances entre lignes :
    46 tirages chacun (tailles, K et dimensions au hasard, un tiers avec des points en double : égalités et groupes
    vidés ; 6 dégénérés à deux points distincts, où le départ tire au hasard uniforme), confrontés aux anciennes écritures recopiées ci-dessus, égalité des bits exigée ; (d) groupes entiers sur
    quatre cas fixes, confrontés aux empreintes relevées avec l'ancien code · ⑦ — · ⑧ mission du lot ONC, point 3 :
    « même graine, mêmes groupes, prouvé sur cas fixes » · ⑨ cas fictifs de 16 à 89 versions : l'égalité à 200 et
    2 695 versions a été mesurée une fois, hors épreuve (note du lot ONC) ; (e) E8e : trois k-moyennes à 13 × 250 000,
    où `carres` passe par deux tranches dont une partielle (les 46 tirages n'en font qu'une) · ⑩ imprime · ⑪ rend.
    [sort: non]"""
    import hashlib
    import numpy as np
    ecarts = {"a": [], "b": [], "c": []}
    for g in range(46):
        rng = np.random.default_rng(g)
        n = int(rng.integers(3, 90))
        K = int(rng.integers(2, n))
        X = rng.normal(size=(n, int(rng.integers(2, 120))))
        if g % 3 == 0:
            X[: n // 2] = X[0]
        if g >= 40:      # dégénéré : deux points distincts seulement, K > 2 — le départ tire au hasard UNIFORME parmi
            n = 6 + g    # les points restants (toutes les distances sont nulles) : seul cas où le masque des centres
            K = 3 + (g % 4)   # déjà pris change le tirage
            X = np.repeat(rng.normal(size=(2, 5)), [n // 2, n - n // 2], axis=0)
        lab_a = _ancien_k_moyennes(np, X, K, np.random.default_rng(g), CE.ONC_ITERATIONS)
        lab_n = CE._k_moyennes(X, K, np.random.default_rng(g))
        if not np.array_equal(lab_a, lab_n):
            ecarts["b"].append(g)
        Dx_a = _anciennes_distances(np, X)
        if not np.array_equal(Dx_a.view(np.int64), CE._distances_entre_lignes(X).view(np.int64)):
            ecarts["c"].append(g)
        if not np.array_equal(_anciennes_silhouettes(np, Dx_a, lab_a).view(np.int64),
                              CE._silhouettes(Dx_a, lab_a).view(np.int64)):
            ecarts["a"].append(g)
    ok("E8a silhouettes : 46 tirages identiques au bit près à l'ancienne boucle", not ecarts["a"], ecarts["a"][:5])
    ok("E8b k-moyennes : 46 tirages (dont 6 dégénérés), mêmes étiquettes que l'ancienne écriture (même graine)",
       not ecarts["b"], ecarts["b"][:5])
    ok("E8c distances entre lignes : 46 tirages identiques au bit près", not ecarts["c"], ecarts["c"][:5])
    # E8e (réparation BaremeFrais, passage 46980210976, 02-12-2026) : les 46 tirages de E8b ont au plus 119 colonnes,
    # donc UNE seule tranche dans `carres` (tranche = n) — le chemin à plusieurs tranches, dont une partielle, n'était
    # jamais parcouru. 13 lignes × 250 000 colonnes : tranche = 2 000 000 // 250 000 = 8, deux tranches (8 puis 5).
    faux_e = []
    for g in range(3):
        Xe = np.random.default_rng(100 + g).normal(size=(13, 250_000))
        if not np.array_equal(_ancien_k_moyennes(np, Xe, 3, np.random.default_rng(g), CE.ONC_ITERATIONS),
                              CE._k_moyennes(Xe, 3, np.random.default_rng(g))):
            faux_e.append(g)
        del Xe
    ok("E8e k-moyennes à plusieurs tranches (13 × 250 000, tranches de 8 puis 5) : mêmes étiquettes, 3 graines",
       not faux_e, faux_e)
    rendu = {}
    for cas, attendu in sorted(EMPREINTES_ONC_SHFIX.items()):
        m, F, graine, bruit, plafond = cas
        ids, gains, _ = _familles_fictives(np, m, F, 120, graine, bruit)
        gr = CE.grouper_les_versions_semblables(ids, gains, plafond)
        rendu[cas] = (len(gr), hashlib.sha256(json.dumps(gr).encode()).hexdigest()[:16])
    faux = {c: (rendu[c], a) for c, a in EMPREINTES_ONC_SHFIX.items() if rendu[c] != a}
    ok("E8d groupes entiers : 4 cas fixes, mêmes groupes que l'ancien code (empreintes)", not faux, faux)


def e9(CE):
    """E9 — Le plafond d'ONC est lu à UN SEUL endroit (ONC_PLAFOND_DES_GROUPES) ; LA RÈGLE DU REPLI (lot ONC-REPLI).
    ① RÔLE — éprouver le plafond du lot ONC et la règle du repli du lot ONC-REPLI (09-12-2026, délégation de Jean-Luc
    du 06-12-2026, avis d'expert du 09-12-2026) : N = groupes d'ONC au plafond ; ONC qui lève, ou qui rend au moins
    plafond − 1 groupes → chaque version vivante seule (Bonferroni) ; jamais d'erreur ; la méthode toujours dite ·
    ② `suite_rapide` · ③ CE · ④ numpy · ⑤ aucune [rend: 0] ·
    ⑥ (a) 60 versions fictives, 12 familles de 5 (graine 1) : sans plafond donné, les 12 familles EXACTEMENT, méthode
    « ONC », raison vide ; un témoin posé sur `_onc_base` relève le plafond reçu : le premier vaut la constante ;
    (b) calibrage — la constante abaissée à 10 le temps d'un appel : les 12 familles ne sont PLUS rendues par ONC
    (effondrement ou repli) ; (c) un plafond donné explicitement fait EXACTEMENT les mêmes appels de la base que le
    chemin sans plafond (plus de second passage à la moitié du plafond) ; (d) 120 versions, 20 familles — le jeu que
    l'ancien contrôle des deux plafonds REFUSAIT : la partition d'ONC est rendue (20 familles), méthode « ONC », sans
    erreur ; (e) calibrage de (d) : au plafond 15 (l'ancienne moitié) la partition DIFFÈRE — le jeu est bien
    « instable » au sens de l'ancien contrôle ; (f) ONC qui lève (`_onc` remplacé le temps d'un appel par une fonction
    qui lève RuntimeError) : 60 versions + 1 plate → 61 groupes d'une version, méthode « REPLI_BONFERRONI », la raison
    nomme RuntimeError ; et au plafond EXPLICITE, l'exception remonte (⑨ ⑧ du regroupement) ; (g) la borne : `_onc`
    remplacé par une partition de plafond − 2 groupes → rendue telle quelle (« ONC ») ; de plafond − 1 groupes → repli ;
    (h) un cas NATUREL : 90 versions, 30 familles de 3 (graine 1, bruit 0,3) → ONC rend 30 groupes ≥ 29 → repli,
    90 groupes, la raison dit « 30 groupes » ; calibrage : au plafond explicite 30, ONC brut rend les 30 familles
    exactement ; (i) `grouper_les_versions_semblables` rend la première valeur de `regrouper_en_disant_la_methode` ;
    (j) les trois mots de la méthode sont ceux du contrat (METHODES_DU_NOMBRE_D_ESSAIS). LOT ONC-ECLATE (09-12-2026) :
    sans plafond donné, la méthode attendue en (a), (d) et (g) est « ONC_ECLATE » (les groupes d'ONC éclatés par les liens
    de Spearman significatifs, jamais moins), sa raison donne le compte d'ONC ; (b) lit ce compte ; l'éclatement
    lui-même est éprouvé par tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py · ⑦ — · ⑧ mission du lot ONC,
    points 4 et 5 ; lot ONC-REPLI ; R-731 · ⑨ (g) simule ONC : la borne est éprouvée sur la règle, pas sur un jeu où
    ONC rendrait 28 ou 29 groupes de lui-même · ⑩ remplace la constante, `_onc_base` ou `_onc` le temps d'un appel,
    remis même en cas d'erreur · ⑪ rend. [sort: non]"""
    import numpy as np
    import CONTRATS_DES_FICHIERS as CT
    ids, gains, familles = _familles_fictives(np, 60, 12, 200, 1, 0.6)
    vus = []
    base = CE._onc_base

    def temoin(D, Dx, plafond, rng):
        """Témoin du plafond reçu. ① RÔLE — relever · ② `e9` · ③ ceux de `_onc_base` · ④ — · ⑤ DEUX valeurs, celles de
        `_onc_base` [rend: 2] · ⑥ noter, appeler · ⑦ — · ⑧ preuve de lecture · ⑨ — · ⑩ modifie `vus` · ⑪ rend.
        [sort: non]"""
        vus.append(plafond)
        return base(D, Dx, plafond, rng)
    try:
        CE._onc_base = temoin
        gr, meth, raison = CE.regrouper_en_disant_la_methode(ids, gains)
        vus_none = list(vus)
        del vus[:]
        CE.grouper_les_versions_semblables(ids, gains, CE.ONC_PLAFOND_DES_GROUPES)
        vus_explicite = list(vus)
    finally:
        CE._onc_base = base
    p = CE.ONC_PLAFOND_DES_GROUPES
    ok("E9a plafond de la constante (%r) : les 12 familles exactement, méthode ONC_ECLATE (lot ONC-ECLATE), la raison "
       "donne les deux comptes ; la base reçoit d'abord la constante" % p, gr == familles and meth == "ONC_ECLATE"
       and "ONC rend 12 groupes" in raison and "éclatés en 12" in raison and vus_none[:1] == [p],
       (len(gr), meth, raison, vus_none[:6]))
    garde = CE.ONC_PLAFOND_DES_GROUPES
    try:
        CE.ONC_PLAFOND_DES_GROUPES = 10
        bas_g, bas_m, bas_r = CE.regrouper_en_disant_la_methode(ids, gains)
    finally:
        CE.ONC_PLAFOND_DES_GROUPES = garde
    # lot ONC-ECLATE : l'éclatement peut rendre les 12 familles même quand ONC s'effondre ; le calibrage se lit donc sur
    # le compte d'ONC AVANT éclatement, écrit dans la raison (ou sur le repli)
    ok("E9b calibrage : la constante abaissée à 10 fait mordre le plafond (ONC ne rend plus 12 groupes : effondrement "
       "ou repli)", bas_m == "REPLI_BONFERRONI" or "ONC rend 12 groupes" not in bas_r, (len(bas_g), bas_m, bas_r[:90]))
    ok("E9c sans plafond donné, EXACTEMENT les appels de la base du plafond explicite (plus de passage à la moitié)",
       vus_none == vus_explicite and len(vus_none) >= 1, (vus_none[:8], vus_explicite[:8]))
    ids2, gains2, familles2 = _familles_fictives(np, 120, 20, 200, 1, 0.6)
    try:
        g2, m2, r2 = CE.regrouper_en_disant_la_methode(ids2, gains2)
        leve = ""
    except Exception as x:   # l'ancienne règle levait ValueError ici : un ROUGE dit, jamais un arrêt
        g2, m2, r2, leve = [], None, "", "%s: %s" % (type(x).__name__, x)
    ok("E9d 120 versions, 20 familles (refusé par l'ancien contrôle des deux plafonds) : la partition d'ONC est rendue, "
       "20 familles exactement, méthode ONC_ECLATE, sans erreur", not leve and g2 == familles2 and m2 == "ONC_ECLATE"
       and "ONC rend 20 groupes" in r2,
       (leve[:120], len(g2), m2, r2[:80]))
    moitie = CE.grouper_les_versions_semblables(ids2, gains2, CE.ONC_PLAFOND_DES_GROUPES // 2)
    ok("E9e calibrage de E9d : au plafond 15 (l'ancienne moitié) la partition DIFFÈRE (le jeu est « instable »), au "
       "plafond explicite 30 les 20 familles", moitie != familles2
       and CE.grouper_les_versions_semblables(ids2, gains2, 30) == familles2, len(moitie))
    # (f) ONC qui lève — une version plate en plus reste seule, comme les vivantes
    gains_f = dict(gains, PLATE=[0.0] * 200)
    vrai_onc = CE._onc

    def onc_qui_leve(R, plafond, rng):
        """ONC en échec simulé. ① RÔLE — lever · ② `e9` · ③ ceux de `_onc` · ④ — · ⑤ aucune [rend: 0] · ⑥ lever ·
        ⑦ — · ⑧ éprouver le repli · ⑨ — · ⑩ — · ⑪ lève RuntimeError. [sort: oui — RuntimeError]"""
        raise RuntimeError("échec simulé d'ONC")
    try:
        CE._onc = onc_qui_leve
        try:
            gf, mf, rf = CE.regrouper_en_disant_la_methode(list(gains_f), gains_f)
            lf = ""
        except Exception as x:
            gf, mf, rf, lf = [], None, "", "%s: %s" % (type(x).__name__, x)
        try:
            CE.grouper_les_versions_semblables(ids, gains, 30)
            remonte = ""
        except RuntimeError as x:
            remonte = str(x)
    finally:
        CE._onc = vrai_onc
    ok("E9f ONC qui lève → REPLI_BONFERRONI : 61 groupes d'une version (60 vivantes + 1 plate), la raison nomme "
       "l'exception, aucune erreur", not lf and mf == "REPLI_BONFERRONI" and "RuntimeError" in rf
       and gf == sorted([v] for v in gains_f), (lf[:100], mf, rf[:100], len(gf)))
    ok("E9f' au plafond EXPLICITE, l'exception d'ONC remonte (ONC brut, sans repli)", "échec simulé" in remonte, remonte)

    # (g) la borne plafond − 1
    def onc_a(n):
        """Rend un ONC simulé qui rend n groupes. ① RÔLE — la borne · ② `e9` · ③ n · ④ — · ⑤ UNE valeur : la fonction
        [rend: 1] · ⑥ répartir les positions en n groupes · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        return lambda R, plafond, rng: [list(range(R.shape[0]))[j::n] for j in range(n)]
    try:
        CE._onc = onc_a(p - 2)
        g28, m28, r28 = CE.regrouper_en_disant_la_methode(ids, gains)
        CE._onc = onc_a(p - 1)
        g29, m29, r29 = CE.regrouper_en_disant_la_methode(ids, gains)
    finally:
        CE._onc = vrai_onc
    # lot ONC-ECLATE : sous la borne, les groupes d'ONC sont ÉCLATÉS (jamais moins) ; la partition simulée ici coupe
    # chaque famille en morceaux sans lien entre eux : l'éclatement les sépare, d'où plus de 28 groupes
    ok("E9g borne : %d groupes (plafond − 2) → pas de repli, ONC_ECLATE, au moins %d groupes, la raison dit « ONC rend %d "
       "groupes »" % (p - 2, p - 2, p - 2), m28 == "ONC_ECLATE" and len(g28) >= p - 2
       and ("ONC rend %d groupes" % (p - 2)) in r28, (m28, len(g28), r28[:80]))
    ok("E9g' borne : %d groupes (plafond − 1) → REPLI_BONFERRONI, 60 groupes d'une version" % (p - 1),
       m29 == "REPLI_BONFERRONI" and len(g29) == 60 and all(len(g) == 1 for g in g29) and "%d groupes" % (p - 1) in r29,
       (m29, len(g29), r29[:100]))
    # (h) un cas naturel au plafond
    ids3, gains3, familles3 = _familles_fictives(np, 90, 30, 200, 1, 0.3)
    g3, m3, r3 = CE.regrouper_en_disant_la_methode(ids3, gains3)
    ok("E9h cas naturel : 90 versions, 30 familles → ONC rend 30 ≥ 29 → REPLI_BONFERRONI, 90 groupes d'une version",
       m3 == "REPLI_BONFERRONI" and g3 == sorted([v] for v in ids3) and "30 groupes" in r3, (m3, len(g3), r3[:100]))
    ok("E9h' calibrage : au plafond explicite 30, ONC brut rend les 30 familles exactement",
       CE.grouper_les_versions_semblables(ids3, gains3, 30) == familles3)
    ok("E9i `grouper_les_versions_semblables` = première valeur de `regrouper_en_disant_la_methode`",
       CE.grouper_les_versions_semblables(ids3, gains3) == g3 and CE.grouper_les_versions_semblables(ids, gains) == gr)
    ok("E9j les trois mots de la méthode sont ceux du contrat (lot ONC-ECLATE)",
       (CE.METHODE_ONC, CE.METHODE_REPLI, CE.METHODE_ECLATE) == tuple(CT.METHODES_DU_NOMBRE_D_ESSAIS),
       CT.METHODES_DU_NOMBRE_D_ESSAIS)


# ── E11 : la source de T (A-1385, points du superviseur R-759 du 10-12-2026) ───────────────────────────────────────
def e11(SD, J):
    """E11 — T, qui fait V = 1/(T − 1), est la longueur de la série JUGÉE, et chaque série de groupe a cette longueur.
    ① RÔLE — éprouver `MODULE_SHARPE_DEGONFLE.raison_contre_les_longueurs_des_series` et la source de T ·
    ② CONTEXTE D'APPEL — `suite_rapide` · ③ ENTRÉE — SD, J · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — aucune
    [rend: 0] · ⑥ TRAITEMENT — (a) série jugée de 12 séances, une série du groupe 2 de 11 → refus du calcul, la raison
    nomme T = 12 et « groupe 2 : 11 » · (b) le même cas au mesureur du juge → mesure None et la raison des longueurs,
    jamais un INCONNU muet · (c) deux groupes SANS aucune série (versions jouées non envoyées), N = 2 → V = 1/11 =
    1/(T − 1), T pris sur la série jugée, probabilité identique au bit au calcul direct ; chaque cas qui plante est un
    ROUGE dit · ⑦ UNITÉ — fractions par séance ; T en séances · ⑧ POURQUOI — A-1385 (décision de Jean-Luc du
    10-12-2026 à 20h32 : V = 1/(T − 1)) ; le superviseur R-759 qui l'a jugée « DE FOND » a relevé qu'aucun sabotage ne
    portait sur la source de T et que rien ne vérifiait les longueurs : (a) et (b) rougissent sans la vérification
    (S27), (c) rougit quand T est pris sur une série de groupe (S28) · ⑨ CE QUI CLOCHE — (c) est un cas que le juge ne
    produit pas (la version jugée est toujours dans un groupe avec sa série) : c'est le seul cas où la source de T se
    voit de l'extérieur, puisque la vérification rend toutes les longueurs égales · ⑩ EFFET — imprime ·
    ⑪ TERMINAISON — rend. [sort: non]"""
    a = [0.012, -0.004, 0.009, 0.001, -0.007, 0.015, 0.003, -0.002, 0.008, 0.004, -0.001, 0.006]
    b = [0.010, -0.002, 0.007, 0.002, -0.006, 0.012, 0.004, -0.003, 0.006, 0.005, 0.000, 0.004]
    c11 = [-0.003, 0.005, -0.001, 0.004, 0.002, -0.006, 0.001, 0.003, -0.002, 0.000, 0.005]   # 11 séances
    try:
        x = None
        try:
            SD.sharpe_degonfle_par_groupes(a, [[a, b], [c11]], versions_envoyees=3)
        except ValueError as err:
            x = str(err)
        ok("E11a série de groupe de 11 séances, série jugée de 12 → refus du calcul, la raison nomme T = 12 et "
           "« groupe 2 : 11 »", x is not None and "T = 12" in x and "groupe 2 : 11" in x, x)
    except Exception as err:   # un plantage est un ROUGE dit (R-734)
        ok("E11a a planté", False, "%s: %s" % (type(err).__name__, err))
    try:
        m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, [[a, b], [c11]], versions_envoyees=3)
        ok("E11b le même cas au mesureur du juge → mesure None et la raison des longueurs (jamais un INCONNU muet)",
           m is None and "longueurs des séries différentes" in raison and "T = 12" in raison, raison)
    except Exception as err:
        ok("E11b a planté", False, "%s: %s" % (type(err).__name__, err))
    try:
        mo = SD.moments_des_rendements(a)
        ref = SD.sharpe_degonfle(mo["sharpe"], 2, 1.0 / 11, 12, mo["asymetrie"], mo["aplatissement"])["probabilite"]
        r = SD.sharpe_degonfle_par_groupes(a, [[], []], versions_envoyees=5, membres_sans_serie=[3, 2])
        ok("E11c aucune série de groupe, N = 2 → V = 1/11 (T pris sur la série jugée), probabilité identique au bit",
           r["variance_des_sharpe"] == 1.0 / 11 and r["probabilite"] == ref and r["nombre_d_essais"] == 2,
           (r["variance_des_sharpe"], r["probabilite"], ref))
    except Exception as err:
        ok("E11c a planté", False, "%s: %s" % (type(err).__name__, err))



def e10(racine, J):
    """E10 — La méthode du nombre d'essais (lot ONC-REPLI) monte jusqu'au détail du contrôle 1 du juge, jamais muette.
    ① RÔLE — prouver que « ONC » ou « REPLI_BONFERRONI » et sa raison sont visibles là où N est rapporté · ② `suite_rapide`
    · ③ racine, J · ④ fichiers lisibles · ⑤ aucune [rend: 0] · ⑥ (a) `JUGER_UNE_FICHE._sharpe_degonfle` sur un envoi
    fictif (3 versions, 3 groupes, méthode REPLI_BONFERRONI) : la mesure porte la méthode et la raison ; (b) la grille
    (cas 2) garde la méthode et la raison dans le `detail` du contrôle 1, à côté de `nombre_d_essais` ; (c) une mesure
    SANS ces champs (ancien chemin, mesures fabriquées) reste décidée ; (d) méthode hors contrat, repli sans raison,
    ONC avec raison, un champ sur deux, ONC_ECLATE sans raison (lot ONC-ECLATE) → INCONNU, la raison dit l'écart ;
    ONC_ECLATE avec raison → gardée · ⑦ fractions · ⑧ lot ONC-REPLI : « rien de
    silencieux » · ⑨ le chemin réel `_donnees_du_sharpe_de_l_envoi` → envoi est éprouvé par
    tests/EPREUVES_DES_SERIES_EN_MORCEAUX_Sam_05-12-2026.py (④bis) et la répétition générale (envoi « PLAFOND ») ·
    ⑩ — · ⑪ rend. [sort: non]"""
    import JUGER_UNE_FICHE as JF
    serie = [0.01, -0.004, 0.006, 0.002, -0.001, 0.008, 0.003, -0.002, 0.005, 0.001] * 6
    r30 = {"A": serie, "B": [x * 0.5 + 0.001 for x in serie], "C": [x * -0.3 + 0.002 for x in serie]}
    envoi = {"versions": ["A", "B", "C"], "jouees": ["A", "B", "C"], "plates": 0, "rendements_30": r30,
             "groupes": [["A"], ["B"], ["C"]], "methode_du_nombre_d_essais": "REPLI_BONFERRONI",
             "raison_de_la_methode": "ONC a échoué (RuntimeError: simulé)", "raison": ""}
    m, r = JF._sharpe_degonfle(racine, {"id": "A"}, [], envoi=envoi)
    ok("E10a le mesureur du juge porte la méthode et sa raison", m is not None
       and m.get("methode_du_nombre_d_essais") == "REPLI_BONFERRONI"
       and m.get("raison_de_la_methode") == envoi["raison_de_la_methode"] and m.get("nombre_d_essais") == 3,
       (r, {k: (m or {}).get(k) for k in ("methode_du_nombre_d_essais", "raison_de_la_methode", "nombre_d_essais")}))
    t = table_du_juge(racine, J)
    base_m = {"sharpe_degonfle": 0.97, "nombre_d_essais": 2, "versions_couvertes": 10}

    def c1(mesure):
        """Le contrôle 1 de la grille. ① RÔLE — lire · ② `e10` · ③ la mesure · ④ — · ⑤ UNE valeur [rend: 1] ·
        ⑥ `J.grille_de_validation` cas 2, k = 10 · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        return J.grille_de_validation(t, "2", 10, mesures_externes={"sharpe_degonfle": mesure})["controles"][
            "sharpe_degonfle"]
    rep = dict(base_m, methode_du_nombre_d_essais="REPLI_BONFERRONI", raison_de_la_methode="ONC rend 29 groupes")
    c = c1(rep)
    d = c.get("detail") or {}
    ok("E10b la grille garde la méthode et la raison au détail du contrôle 1, à côté de nombre_d_essais",
       c["etat"] == "PASSE" and d.get("methode_du_nombre_d_essais") == "REPLI_BONFERRONI"
       and d.get("raison_de_la_methode") == "ONC rend 29 groupes" and d.get("nombre_d_essais") == 2, c)
    c = c1(dict(base_m, methode_du_nombre_d_essais="ONC", raison_de_la_methode=""))
    ok("E10b' méthode ONC, raison vide : gardée", c["etat"] == "PASSE"
       and (c.get("detail") or {}).get("methode_du_nombre_d_essais") == "ONC", c)
    c = c1(dict(base_m, methode_du_nombre_d_essais="ONC_ECLATE", raison_de_la_methode="ONC rend 2 groupes ; éclatés en 2"))
    ok("E10b'' méthode ONC_ECLATE avec ses deux comptes : gardée (lot ONC-ECLATE)", c["etat"] == "PASSE"
       and (c.get("detail") or {}).get("methode_du_nombre_d_essais") == "ONC_ECLATE", c)
    c = c1(base_m)
    ok("E10c une mesure sans les champs facultatifs reste décidée (PASSE), sans méthode inventée", c["etat"] == "PASSE"
       and "methode_du_nombre_d_essais" not in (c.get("detail") or {}), c)
    for nom, mes, mot in (("méthode hors contrat", dict(rep, methode_du_nombre_d_essais="NEFF"), "HORS CONTRAT"),
                          ("repli sans raison", dict(rep, raison_de_la_methode="  "), "SANS raison"),
                          ("éclatement sans raison", dict(rep, methode_du_nombre_d_essais="ONC_ECLATE",
                                                          raison_de_la_methode=""), "SANS raison"),
                          ("ONC avec une raison", dict(rep, methode_du_nombre_d_essais="ONC"), "avec une raison"),
                          ("un champ sur deux", dict(base_m, methode_du_nombre_d_essais="ONC"), "en partie")):
        c = c1(mes)
        ok("E10d %s → INCONNU, la raison le dit" % nom, c["etat"] == "INCONNU" and mot in str(c.get("raison")),
           (c["etat"], str(c.get("raison"))[:140]))

# ── E3 : un cas réel, cours de donnees/cours_maitre.csv ────────────────────────────────────────────────────────────
def e3(racine, SD, CE):
    """E3 — Cas réel : cinq valeurs du CAC 40 en achat-conservation, 2025-2026, l'une en deux versions.
    ① RÔLE — R-732 : un cas tiré de vraies lignes · ② CONTEXTE D'APPEL — `suite_rapide` · ③ ENTRÉE — racine, SD, CE ·
    ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv avec ces valeurs en 2025-2026 · ⑤ SORTIE — aucune [rend: 0] ·
    ⑥ TRAITEMENT — rendements de clôture à clôture sur les dates communes ; versions : ACCOR, ACCOR à demi-position
    (corrélation 1), AIRBUS, ENGIE, ORANGE ; groupes par ONC (lot SHFIX) ; probabilité confrontée au calcul
    indépendant (séries de groupe en inverse des variances) · ⑦ UNITÉ — fractions par séance · ⑧ POURQUOI — des cours (pas des résultats de stratégie), sur
    2025-2026 seulement (aucun regard sur 2000-2023) · ⑨ CE QUI CLOCHE — l'achat-conservation n'est pas une version de
    stratégie : seul le calcul est éprouvé · ⑩ EFFET — lit un fichier · ⑪ TERMINAISON — rend. [sort: non]"""
    import csv
    voulues = ("ACCOR", "AIRBUS", "ENGIE", "ORANGE")
    clos = {v: {} for v in voulues}
    with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            if ligne["valeur"] in clos and "2025-01-01" <= ligne["date"] <= "2026-11-30":
                clos[ligne["valeur"]][ligne["date"]] = float(ligne["close"])
    dates = sorted(set.intersection(*[set(x) for x in clos.values()]))
    if len(dates) < 100:
        raise FileNotFoundError("cours_maitre.csv : %d dates communes seulement" % len(dates))
    rend = {v: [clos[v][d1] / clos[v][d0] - 1.0 for d0, d1 in zip(dates, dates[1:])] for v in voulues}
    versions = {"ACCOR": rend["ACCOR"], "ACCOR_DEMI": [x / 2 for x in rend["ACCOR"]], "AIRBUS": rend["AIRBUS"],
                "ENGIE": rend["ENGIE"], "ORANGE": rend["ORANGE"]}
    groupes = CE.grouper_les_versions_semblables(sorted(versions), versions)
    ok("E3a cas réel : ACCOR et sa demi-position sont dans le MÊME groupe ; %d groupes en tout" % len(groupes),
       any("ACCOR" in g and "ACCOR_DEMI" in g for g in groupes) and 2 <= len(groupes) <= 4, groupes)
    series = [[versions[x] for x in g] for g in groupes]
    r = SD.sharpe_degonfle_par_groupes(versions["AIRBUS"], series, versions_envoyees=len(versions))
    shs = []
    for g in series:
        w = [1 / statistics.variance(s) for s in g]
        w = [x / sum(w) for x in w]
        agr = [sum(wi * xi for wi, xi in zip(w, x)) for x in zip(*g)]
        shs.append(statistics.mean(agr) / statistics.stdev(agr))
    mo = SD.moments_des_rendements(versions["AIRBUS"])
    t = len(dates) - 1                      # séances jugées : un rendement par paire de dates communes
    ref = SD.sharpe_degonfle(mo["sharpe"], len(groupes), 1.0 / (t - 1), t,
                             mo["asymetrie"], mo["aplatissement"])["probabilite"]
    ok("E3b cas réel : probabilité d'AIRBUS = calcul indépendant à 1e-12 (N = %d, T = %d séances, V = 1/(T − 1), "
       "A-1385)" % (len(groupes), t), abs(r["probabilite"] - ref) < 1e-12 and r["nombre_d_essais"] == len(groupes),
       (r["probabilite"], ref))
    ok("E3c cas réel : les Sharpe de groupe (agrégés en inverse des variances) sont rendus, à titre d'information, "
       "= calcul indépendant à 1e-12", all(abs(x - y) < 1e-12 for x, y in zip(r["sharpes_des_groupes"], shs)),
       (r["sharpes_des_groupes"], shs))


# ── E4 et E5 : la grille du juge ───────────────────────────────────────────────────────────────────────────────────
def table_du_juge(racine, J):
    """La table du juge : celle du REGISTRE, recouverte par les seuils en attente (comme la porte du juge).
    ① RÔLE — table · ② E4, E5 · ③ racine, J · ④ fichiers lisibles · ⑤ UNE valeur : la table [rend: 1] ·
    ⑥ `table_de_la_loi` puis mise à jour par `table_des_seuils_en_attente` · ⑦ — · ⑧ comme `JUGER_UNE_FICHE` ·
    ⑨ — · ⑩ lit deux fichiers · ⑪ rend. [sort: non]"""
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        t = dict(J.table_de_la_loi(f.read()))
    t.update(J.table_des_seuils_en_attente(racine))
    return t


def e4_e5(racine, J):
    """E4 — le seuil est LU ; E5 — la grille confronte à k les versions couvertes, pas N.
    ① RÔLE — l'intégration à la grille · ② `suite_rapide` · ③ racine, J · ④ fichiers lisibles · ⑤ aucune [rend: 0] ·
    ⑥ E4 : 1 − p = 0,03, seuil du fichier (0,05) → PASSE ; même fichier recopié avec 0,01 → BLOQUE · E5 : N = 2
    groupes < k = 10 avec 10 versions couvertes → décidé ; 9 versions couvertes → INCONNU · ⑦ fractions · ⑧ A-1152,
    D2 · ⑨ — · ⑩ écrit une copie temporaire · ⑪ rend. [sort: non]"""
    m = {"sharpe_degonfle": 0.97, "nombre_d_essais": 2, "versions_couvertes": 10}

    def c1(table, mesure, k=10):
        """État du contrôle 1 rendu par la grille.
        ① RÔLE — lire la grille · ② E4, E5 · ③ table, mesure, k · ④ — · ⑤ UNE valeur : le contrôle [rend: 1] ·
        ⑥ `J.grille_de_validation` cas 2 · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        return J.grille_de_validation(table, "2", k, mesures_externes={"sharpe_degonfle": mesure})["controles"][
            "sharpe_degonfle"]
    t = table_du_juge(racine, J)
    c = c1(t, m)
    ok("E4a seuil du fichier (%r) : 1 − p = 0,03 → PASSE" % (c.get("seuil"),), c["etat"] == "PASSE"
       and c["seuil"] == seuil_lu(racine, J), c)
    d = tempfile.mkdtemp(prefix="sharpe_e4_")
    try:
        os.makedirs(os.path.join(d, "donnees"))
        with open(os.path.join(racine, SEUILS), encoding="utf-8") as f:
            texte = f.read()
        ancien = 'sharpe_degonfle_risque_maximum,"0,05"'
        if texte.count(ancien) != 1:
            raise FileNotFoundError("ligne %r absente ou en double dans %s" % (ancien, SEUILS))
        with open(os.path.join(d, SEUILS), "w", encoding="utf-8") as f:
            f.write(texte.replace(ancien, 'sharpe_degonfle_risque_maximum,"0,01"'))
        t2 = dict(t)
        t2.update(J.table_des_seuils_en_attente(d))
        c = c1(t2, m)
        ok("E4b le même cas avec le fichier porté à 0,01 → BLOQUE (le seuil est lu, pas écrit dans le code)",
           c["etat"] == "BLOQUE" and c["seuil"] == 0.01, c)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    c = c1(t, m)
    ok("E5a N = 2 groupes < k = 10, 10 versions couvertes → contrôle décidé (pas INCONNU)", c["etat"] == "PASSE", c)
    c = c1(t, dict(m, versions_couvertes=9))
    ok("E5b 9 versions couvertes < k = 10 → INCONNU (D2 : la correction ne couvre pas tout)", c["etat"] == "INCONNU", c)
    c = c1(t, {"sharpe_degonfle": 0.97, "nombre_d_essais": 10})
    ok("E5c une mesure sans versions couvertes (ancien calcul N = k) → INCONNU", c["etat"] == "INCONNU", c)


# ── E2 : la reproduction du banc B1 ────────────────────────────────────────────────────────────────────────────────
def lire_b1(racine):
    """Rend {graine : idée} des résultats publiés de B1.
    ① RÔLE — la référence · ② E2 · ③ racine · ④ T0.txt à T3.txt présents · ⑤ UNE valeur : le dictionnaire [rend: 1]
    · ⑥ lignes « IDEE {json} » · ⑦ — · ⑧ — · ⑨ — · ⑩ lit quatre fichiers · ⑪ rend ou lève FileNotFoundError.
    [sort: non]"""
    fichiers = sorted(glob.glob(os.path.join(racine, B1, "T[0-3].txt")))
    if len(fichiers) != 4:
        raise FileNotFoundError("%s/T0.txt à T3.txt : %d fichier(s)" % (B1, len(fichiers)))
    out = {}
    for f in fichiers:
        with open(f, encoding="utf-8") as h:
            for ligne in h:
                if ligne.startswith("IDEE "):
                    d = json.loads(ligne[5:])
                    out[d["graine"]] = d
    return out


def banc_sonde(racine):
    """Charge le banc avec ses deux sondes posées EN MÉMOIRE.
    ① RÔLE — relever ce que le banc calcule sans le recopier · ② E2 · ③ racine · ④ les ancres existent une fois
    chacune · ⑤ UNE valeur : le module [rend: 1] · ⑥ lire le texte, insérer chaque sonde après son ancre, exécuter ·
    ⑦ — · ⑧ le banc n'expose ni ses séries ni sa probabilité · ⑨ une ancre changée → FileNotFoundError (code 2) ·
    ⑩ aucun sur le disque · ⑪ rend. [sort: non]"""
    chemin = os.path.join(racine, "programmes", "BANC_DES_STRATEGIES_SIMULEES.py")
    with open(chemin, encoding="utf-8") as f:
        texte = f.read()
    for ancre, sonde in SONDES:
        if texte.count(ancre) != 1:
            raise FileNotFoundError("ancre de sonde introuvable ou en double dans le banc : %r" % ancre[:60])
        texte = texte.replace(ancre, ancre + sonde)
    mod = types.ModuleType("BANC_SONDE")
    mod.__file__ = chemin
    mod._SONDE = []
    exec(compile(texte, chemin, "exec"), mod.__dict__)
    return mod


def e2(racine, idees, SD, CE, J):
    """E2 — Le calcul unique reproduit AU BIT PRÈS le calcul des auteurs du banc (celui de « n_auteurs », lu par la
    sonde avant que `m` soit réécrasé par A-1239 ; A-1395), et l'état publié par B1 (colonne historique de ses T*.txt).
    ① RÔLE — preuve de reproduction · ② `suite_rapide` (une idée) ; « --reproduire-b1 » (une tranche) · ③ racine, liste
    de graines, modules · ④ celles de `lire_b1` et `banc_sonde` · ⑤ aucune [rend: 0] · ⑥ pour chaque idée : rejouer
    le banc sondé ; pour chaque largeur, prendre LES GROUPES DU BANC (depuis la réunion 3, décision du Chat de 21h33 :
    ceux d'ONC, comme le juge), exiger qu'ils couvrent exactement les versions envoyées ET qu'ils soient ceux de
    `CE.grouper_les_versions_semblables(env, gains, None)` ; pour chaque version envoyée, refaire la probabilité par `J.mesurer_le_sharpe_degonfle_par_groupes` (égalité
    EXACTE exigée avec la probabilité du banc) et l'état au seuil lu (égalité exigée avec le banc ; avec T*.txt
    seulement là où les groupes publiés par B1 sont ceux du banc — ailleurs B1 est PÉRIMÉ, compté et dit) ·
    ⑦ fractions · ⑧ A-1152, R-708 · ⑨ voir ⑨ ② de l'en-tête · ⑩ imprime · ⑪ rend. [sort: non]"""
    ref = lire_b1(racine)
    banc = banc_sonde(racine)
    M = banc._charger(racine)
    S = banc.lire_les_seuils_du_banc(racine, M)
    seuil = seuil_lu(racine, J)
    tous = banc.tranche_des_idees(320, 0, 1)
    # (graine, talent, dérive, case) depuis le lot E4-2 : l'ancien dépaquetage à trois valeurs faisait PLANTER E2
    # (« too many values to unpack », mesuré le 11-12-2026 sur e40887012, avant A-1395) ; n_e42 = 0 : toutes « base »
    params = {x[0]: (x[1], x[2]) for x in tous}
    for g in idees:
        if g not in ref or g not in params:
            raise FileNotFoundError("idée %r absente de B1 ou du banc" % g)
        del banc._SONDE[:]
        t, dr = params[g]
        r = banc.jouer_une_idee(racine, M, S, g, t, dr)
        publie = ref[g]["par_largeur"]
        groupes_par_L = {x[1]: x for x in banc._SONDE if x[0] == "groupes"}
        n, ecarts_p, ecarts_banc, ecarts_pub, ecarts_g, perime = 0, [], [], [], [], set()
        for _, L, env, gr_banc, r30, g70, j70 in groupes_par_L.values():
            if sorted(v for grp in gr_banc for v in grp) != sorted(env):
                ecarts_g.append((L, gr_banc, env))
            # Réunion 3 : le banc suit le calcul publié — ses groupes sont ceux du juge (ONC, plafond du juge)
            elif sorted(sorted(x) for x in gr_banc) != sorted(sorted(x) for x in
                                                             CE.grouper_les_versions_semblables(env, g70, None)):
                ecarts_g.append((L, "groupes du banc différents de ceux du juge (ONC)", gr_banc))
        for x in banc._SONDE:
            if x[0] != "dsr":
                continue
            _, L, i, p_banc, e_banc = x
            _, _, env, gr_banc, r30, g70, j70 = groupes_par_L[L]
            m, _r = J.mesurer_le_sharpe_degonfle_par_groupes(r30[i], [[r30[v] for v in grp] for grp in gr_banc],
                                                             versions_envoyees=len(env))
            p = None if m is None else m["sharpe_degonfle"]
            n += 1
            if p != p_banc:
                ecarts_p.append((L, i, p_banc, p))
            if etat(p, seuil) != e_banc:
                ecarts_banc.append((L, i, e_banc, etat(p, seuil)))
            pub_L = publie.get(str(L), publie.get(L, {}))
            # Réunion 3 (décision du Chat de 21h33, A-1160) : le banc groupe par ONC, B1 a été publié avec les groupes de
            # la table de ressemblance. L'état publié ne se compare qu'à groupes ÉGAUX ; sinon B1 est PÉRIMÉ pour cette
            # largeur (compté et dit, à rejouer) — la reproduction au bit du banc, elle, reste exigée partout.
            if sorted(sorted(x) for x in (pub_L.get("groupes") or [])) != sorted(sorted(x) for x in gr_banc):
                perime.add(L)
                continue
            e_pub = pub_L.get("juge", {}).get(str(i), {}).get("dsr_auteurs")   # colonne historique des fichiers B1
            if etat(p, seuil) != e_pub:
                ecarts_pub.append((L, i, e_pub, etat(p, seuil)))
        ok("E2 idée %d : %d versions jugées ; groupes, probabilités (au bit) et états identiques au banc, et à B1 là où "
           "ses groupes sont ceux du banc (groupes par largeur : %s ; largeurs où B1 est PÉRIMÉ, groupes changés par "
           "ONC : %d)" % (g, n, sorted({len(v[3]) for v in groupes_par_L.values()}), len(perime)),
           n > 0 and not (ecarts_p or ecarts_banc or ecarts_pub or ecarts_g),
           {"groupes": ecarts_g[:2], "proba": ecarts_p[:2], "etat_banc": ecarts_banc[:2], "etat_B1": ecarts_pub[:2],
            "nb": (len(ecarts_g), len(ecarts_p), len(ecarts_banc), len(ecarts_pub))})
        del r


def e12(racine, J):
    """E12 — Défaut D2 (RELU PRÉPARATOIRE 3 de Cowork, 11-12-2026) : la sonde relève bien le calcul DES AUTEURS, et non
    celui d'A-1239, sur une idée où les deux N DIFFÈRENT.
    ① RÔLE — mordre le déplacement de la sonde, qu'E2 ne voit pas · ② `suite_rapide` (avec E2) · ③ racine, J ·
    ④ celles de `banc_sonde` · ⑤ aucune [rend: 0] · ⑥ jouer IDEE_A_N_DIFFERENTS au banc B2 sondé, dans le monde réduit
    des épreuves du banc B2 (mêmes réglages que leur `reduire`) ; compter les versions jugées où « n_auteurs » ≠
    « n_a1239 » (il en faut au moins une, sinon le cas ne distingue rien et rougit) ; pour chaque version relevée par la
    sonde, refaire la probabilité des auteurs par `J.mesurer_le_sharpe_degonfle_par_groupes` sur les groupes du banc et
    exiger l'égalité EXACTE · ⑦ fractions · ⑧ depuis A-1385 (V = 1/(T − 1)), les probabilités des auteurs et d'A-1239
    coïncident au bit quand les N sont égaux, ce qui est le cas de toutes les idées de B1 : E2 reste vert si la sonde lit
    A-1239 (Cowork l'a mesuré : « VERT E2 idée 20550202 … conforme »). Ici N vaut 4 pour les auteurs et 3 pour A-1239 :
    une sonde déplacée rend une autre probabilité · ⑨ l'idée est FABRIQUÉE (monde réduit), pas une idée publiée ;
    environ 50 s · ⑩ imprime · ⑪ rend. [sort: non]"""
    banc = banc_sonde(racine)
    banc.N_SEANCES, banc.N_VALEURS_B2, banc.VALEURS_PAR_FAMILLE_B2, banc.SIGNAUX_PAR_VALEUR_B2 = 1400, 16, 4, 50
    banc.FAMILLES_PAR_IDEE_B2 = (3,)
    M = banc._charger(racine)
    S = banc.lire_les_seuils_du_banc(racine, M)
    g, t, dr = IDEE_A_N_DIFFERENTS
    del banc._SONDE[:]
    r = banc.jouer_une_idee(racine, M, S, g, t, dr, banc="B2")
    jugees = [j for res in r["par_largeur"].values() for j in res["juge"].values()]
    n_diff = sum(1 for j in jugees if j["n_auteurs"] != j["n_a1239"])
    groupes_par_L = {x[1]: x for x in banc._SONDE if x[0] == "groupes"}
    n, ecarts = 0, []
    for x in banc._SONDE:
        if x[0] != "dsr":
            continue
        _, L, i, p_banc, e_banc = x
        _, _, env, gr_banc, r30, g70, j70 = groupes_par_L[L]
        m, _r = J.mesurer_le_sharpe_degonfle_par_groupes(r30[i], [[r30[v] for v in grp] for grp in gr_banc],
                                                         versions_envoyees=len(env))
        n += 1
        if (None if m is None else m["sharpe_degonfle"]) != p_banc:
            ecarts.append((L, i, p_banc, None if m is None else m["sharpe_degonfle"]))
    ok("E12 idée B2 %d à N différents : la sonde relève le calcul des auteurs, au bit (%d versions jugées, %d à "
       "n_auteurs ≠ n_a1239, %d relevées)" % (g, len(jugees), n_diff, n),
       n_diff > 0 and n == len(jugees) and not ecarts, {"ecarts": ecarts[:2], "nb": len(ecarts)})


def suite_rapide(racine, avec_b1):
    """E1, E3 à E11, et E2 sur l'idée locale et E12 (idée B2 à N différents) si demandé.
    ① RÔLE — la suite · ② `main` · ③ racine, booléen · ④ — · ⑤ UNE valeur : le code (0, 1, 2) [rend: 1] ·
    ⑥ enchaîner ; une donnée manquante → 2 · ⑦ — · ⑧ R-734 · ⑨ — · ⑩ imprime · ⑪ rend. [sort: non]"""
    try:
        SD, CE, J = modules(racine)
        etapes = [("E1", lambda: e1(SD, J)), ("E3", lambda: e3(racine, SD, CE)), ("E4-E5", lambda: e4_e5(racine, J)),
                  ("E6", lambda: e6(SD, J)), ("E7", lambda: e7(CE)), ("E8", lambda: e8(CE)),
                  ("E9", lambda: e9(CE)), ("E10", lambda: e10(racine, J)), ("E11", lambda: e11(SD, J))]
        if avec_b1:
            etapes.append(("E2", lambda: e2(racine, [IDEE_LOCALE], SD, CE, J)))
            etapes.append(("E12", lambda: e12(racine, J)))   # défaut D2 : la sonde, à N différents
        for nom, f in etapes:
            try:
                f()
            except (FileNotFoundError, OSError):
                raise
            except Exception as x:   # une épreuve qui plante est un ROUGE dit, jamais un arrêt muet (R-734)
                ok("%s a planté" % nom, False, "%s: %s" % (type(x).__name__, x))
    except (FileNotFoundError, OSError) as x:
        print("DONNÉE MANQUANTE : %s" % x)
        return 2
    print("== %d rouge(s)%s" % (len(ROUGES), (" : " + " ; ".join(ROUGES)) if ROUGES else ""))
    return 1 if ROUGES else 0


def copie_sabotee(racine, nom):
    """Rend une copie minimale de la racine où le sabotage `nom` est posé.
    ① RÔLE — saboter sans toucher la racine · ② `saboter` · ③ racine, nom · ④ l'ancre existe une fois · ⑤ UNE
    valeur : le dossier [rend: 1] · ⑥ copier programmes/, le REGISTRE, les deux fichiers de données, B1 ; remplacer ·
    ⑦ — · ⑧ R-731 · ⑨ — · ⑩ écrit un dossier temporaire · ⑪ rend ou lève FileNotFoundError. [sort: non]"""
    fichier, avant, apres, _ = SABOTAGES[nom]
    d = tempfile.mkdtemp(prefix="sharpe_sab_")
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for f in ("gouvernance/REGISTRE_REGLES.md", "donnees/cours_maitre.csv", SEUILS, "emp.py"):
        if os.path.exists(os.path.join(racine, f)):
            os.makedirs(os.path.dirname(os.path.join(d, f)) or d, exist_ok=True)
            shutil.copy(os.path.join(racine, f), os.path.join(d, f))
    shutil.copytree(os.path.join(racine, B1), os.path.join(d, B1))
    for x in glob.glob(os.path.join(racine, "donnees", "*.csv")):
        cible = os.path.join(d, "donnees", os.path.basename(x))
        if not os.path.exists(cible) and os.path.getsize(x) < 5_000_000:
            shutil.copy(x, cible)
    p = os.path.join(d, fichier)
    with open(p, encoding="utf-8") as f:
        texte = f.read()
    if texte.count(avant) != 1:
        shutil.rmtree(d, ignore_errors=True)
        raise FileNotFoundError("ancre du sabotage %s introuvable ou en double dans %s" % (nom, fichier))
    with open(p, "w", encoding="utf-8") as f:
        f.write(texte.replace(avant, apres))
    return d


def saboter(racine, noms):
    """Joue chaque sabotage dans un processus neuf et exige un rouge.
    ① RÔLE — R-731 · ② `main` · ③ racine, noms · ④ — · ⑤ UNE valeur : le code [rend: 1] · ⑥ copie sabotée,
    sous-processus « --cas » (avec E2 si le sabotage le demande), code 1 attendu · ⑦ — · ⑧ une épreuve qui reste verte
    sabotée est une décoration · ⑨ — · ⑩ efface ses copies · ⑪ chaque sous-processus borné à 900 s. [sort: non]"""
    code = 0
    for nom in noms:
        try:
            d = copie_sabotee(racine, nom)
        except FileNotFoundError as x:
            print("ANCRE MANQUANTE : %s" % x)
            return 2
        try:
            arg = [sys.executable, "-B", os.path.abspath(__file__), d, "--cas"] + (
                ["--avec-b1"] if SABOTAGES[nom][3] else [])
            p = subprocess.run(arg, capture_output=True, text=True, timeout=900)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        rouges = [l.strip() for l in p.stdout.splitlines() if l.strip().startswith("ROUGE")]
        mord = p.returncode == 1 and rouges and any(l.startswith("== ") for l in p.stdout.splitlines())
        print("  %s %s — code %d, %d rouge(s)%s" % ("MORD " if mord else "TAIT ", nom, p.returncode, len(rouges),
                                                     (" : " + " | ".join(r[:110] for r in rouges)) if rouges else (p.stdout[-300:]
                                                                                              + p.stderr[-300:])),
              flush=True)
        if not mord:
            code = 1
    return code


def main(argv):
    """Le chef d'orchestre.
    ① RÔLE — lire la ligne de commande · ② la ligne de commande · ③ argv · ④ — · ⑤ UNE valeur : le code [rend: 1] ·
    ⑥ voir ② de l'en-tête · ⑦ — · ⑧ — · ⑨ — · ⑩ imprime · ⑪ rend. [sort: non]"""
    if not argv:
        print(__doc__.split("② CONTEXTE D'APPEL")[1].split("③ ENTRÉE")[0])
        return 2
    racine = os.path.abspath(argv[0])
    reste = argv[1:]
    if reste[:1] == ["--cas"]:
        return suite_rapide(racine, "--avec-b1" in reste)
    if not reste:
        c = suite_rapide(racine, True)
        print("VERDICT : %s" % ("conforme" if c == 0 else "NON CONFORME"))
        return c
    if reste == ["--saboter"]:
        c = saboter(racine, list(SABOTAGES))
        print("VERDICT : %s" % ("chaque sabotage mord" if c == 0 else "NON CONFORME"))
        return c
    if len(reste) == 1 and reste[0] in SABOTAGES:
        return saboter(racine, reste)
    if reste == ["--reproduire-b1"] or (len(reste) == 4 and reste[:2] == ["--reproduire-b1", "--tranche"]):
        try:
            k, n = (int(reste[2]), int(reste[3])) if len(reste) == 4 else (0, 1)
            SD, CE, J = modules(racine)
            banc = banc_sonde(racine)
            ref = lire_b1(racine)
            # seules les idées où B1 a jugé au moins une version (134 sur 320 au 02-12-2026) : les autres n'appellent
            # pas le contrôle 1, rien n'y est à reproduire
            # (graine, talent, dérive, case) depuis le lot E4-2 : le dépaquetage à trois valeurs rendait le code 2 en
            # 0 s sur GitHub (ShB1, passage 48785619870, 11-12-2026, « too many values to unpack (expected 3) »)
            tranche = banc.tranche_des_idees(320, k, n)
            # P3 (RELU PRÉPARATOIRE 3 de Cowork, 11-12-2026) : une graine absente de B1 est une donnée manquante —
            # code 2, « non jugé » (R-734), jamais une KeyError rendue en code 1 (« rouge »)
            absentes = [idee[0] for idee in tranche if idee[0] not in ref]
            if absentes:
                raise FileNotFoundError("%d graine(s) de la tranche absente(s) de %s : %r" % (len(absentes), B1,
                                                                                           absentes[:5]))
            graines = [idee[0] for idee in tranche
                       if any(r["juge"] for r in ref[idee[0]]["par_largeur"].values())]
            print("REPRODUCTION DE B1 : tranche %d/%d, %d idée(s) jugée(s)" % (k, n, len(graines)), flush=True)
            e2(racine, graines, SD, CE, J)
        except (FileNotFoundError, OSError, ValueError) as x:
            print("DONNÉE MANQUANTE OU TRANCHE ILLISIBLE : %s" % x)
            return 2
        print("== %d rouge(s)" % len(ROUGES))
        print("VERDICT : %s" % ("conforme" if not ROUGES else "NON CONFORME"))
        return 1 if ROUGES else 0
    print("option inconnue : %r" % (reste,))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
