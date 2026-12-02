#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU SHARPE DÉGONFLÉ PAR GROUPES (lot SHARPE du plan R505, Mer 02-12-2026). Simulation uniquement : on
mesure des rendements passés ou fictifs, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Décision de Jean-Luc du 02-12-2026 à 13h43 (BACKLOG A-1152, « Oui, prends la façon publiée ») : au
contrôle 1 du juge (R-505 v2, étape 5), le Sharpe dégonflé de Bailey et López de Prado (2014) prend V = la variance des
Sharpe d'ensemble des GROUPES de versions semblables, et N = le NOMBRE DE GROUPES. Le calcul vit à UN SEUL endroit
(`MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes`, groupes formés par
`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.grouper_les_versions_semblables`, mesureur du juge
`MODULE_JUGEMENT.mesurer_le_sharpe_degonfle_par_groupes`). Ces épreuves prouvent qu'il est juste, qu'il REPRODUIT AU BIT
PRÈS la variante « dsr_auteurs » du banc B1 (programmes/BANC_DES_STRATEGIES_SIMULEES.py, résultats
etudes/R505_V2/preuves/B1/T0.txt à T3.txt), et que chaque sabotage les fait rougir.

① RÔLE — Éprouver le calcul du contrôle 1 à la façon des auteurs.
② CONTEXTE D'APPEL — À la main ou par GitHub (code « ShB1 » de tests/LANCEMENT_DES_EPREUVES.json) :
    python3 -B tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py <racine>
        E1 à E5, et E2 sur UNE idée du banc (environ 40 s)
    … <racine> --saboter            chaque sabotage, sur une copie (environ 2 min)
    … <racine> <NOM_DU_SABOTAGE>    un seul sabotage
    … <racine> --reproduire-b1 [--tranche <k> <n>]   E2 sur les idées de B1 où au moins une version est jugée
        (134 sur 320 ; environ 1 h 30 sur GitHub, code « ShB1 » de tests/LANCEMENT_DES_EPREUVES.json)
    … <copie> --cas [--avec-b1]     usage interne des sabotages
③ ENTRÉE — La racine d'un dépôt : programmes/, gouvernance/REGISTRE_REGLES.md, donnees/cours_maitre.csv,
  donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv, etudes/R505_V2/preuves/B1/T0.txt à T3.txt.
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy (le banc et la ressemblance l'exigent).
⑤ SORTIE — Une ligne VERT/ROUGE par cas, puis « VERDICT ». UNE valeur : le code de sortie — 0 tout est vert (ou, avec
  --saboter, chaque sabotage a fait rougir) · 1 un rouge (ou un sabotage resté vert) · 2 l'épreuve n'a pas pu tourner
  (donnée manquante, ancre de sabotage introuvable, option inconnue — R-734).
⑥ TRAITEMENT — E1 calcul sur un cas écrit à la main, confronté à un calcul indépendant (module statistics) · E2
  reproduction du banc : le banc est rejoué tel quel, avec deux SONDES posées en mémoire (jamais sur le disque) qui
  relèvent ses groupes, ses séries et sa probabilité « dsr_auteurs » ; on refait groupes et probabilité par le calcul
  unique, et l'on exige l'égalité EXACTE avec le banc et l'état publié dans T*.txt · E3 cas réel (cours de
  donnees/cours_maitre.csv, 2025-2026, achat-conservation de cinq valeurs, l'une en deux versions) · E4 le seuil est
  LU dans le fichier des seuils (0,05 → PASSE, 0,01 → BLOQUE pour 1 − p = 0,03) · E5 la grille confronte à k les
  versions couvertes, pas N.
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
B1 = "etudes/R505_V2/preuves/B1"
SEUILS = "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv"

# LES SONDES : deux lignes ajoutées EN MÉMOIRE au texte du banc, après deux ancres qui doivent exister une fois chacune.
SONDES = [
    ('            res["k"], res["groupes"] = k, groupes\n',
     '            _SONDE.append(("groupes", L, list(env), groupes, {i: list(par_version[i]["r30"]) for i in env},\n'
     '                           {i: list(gains70[i]) for i in env}, {i: set(jours70[i]) for i in env}))\n'),
    ('                j["dsr_auteurs"] = "INCONNU" if m is None else ("PASSE" if 1.0 - m["sharpe_degonfle"] < S["dsr_risque"]\n'
     '                                                               else "BLOQUE")\n',
     '                _SONDE.append(("dsr", L, i, None if m is None else m["sharpe_degonfle"], j["dsr_auteurs"]))\n'),
]

# LES SABOTAGES : (fichier, texte exact, remplacement, rejouer E2 ?). Chacun doit faire rougir au moins un cas.
SABOTAGES = {
    "S1_N_egal_k_remis": ("programmes/MODULE_SHARPE_DEGONFLE.py", "    ng = len(groupes)\n",
                          "    ng = sum(len(g) for g in groupes)\n", True),
    "S2_V_sur_toutes_les_versions": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                     "    sharpes = [sharpe_d_un_groupe(g) for g in groupes]\n",
                                     "    sharpes = [sharpe_d_un_groupe([s]) for g in groupes for s in g]\n", False),
    "S3_aucun_regroupement": ("programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                              '        if r.get("semblables"):\n            parent[chef(a)] = chef(b)\n',
                              '        if False:\n            parent[chef(a)] = chef(b)\n', True),
    "S4_garde_D2_sur_N": ("programmes/MODULE_JUGEMENT.py", '"sharpe_degonfle": "versions_couvertes"}',
                          '"sharpe_degonfle": "nombre_d_essais"}', False),
    "S5_seuil_ecrit_dans_le_code": ("programmes/MODULE_JUGEMENT.py",
                                    '    s_dsr, r_dsr = seuil_de_la_loi(table, "sharpe_degonfle_risque_maximum")\n',
                                    '    s_dsr, r_dsr = 0.05, ""\n', False),
    "S6_moyenne_du_groupe_faussee": ("programmes/MODULE_SHARPE_DEGONFLE.py",
                                     "    moy = [sum(s[j] for s in series) / len(series) for j in range(t)]\n",
                                     "    moy = [series[0][j] for j in range(t)]\n", False),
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
    [rend: 0] · ⑥ TRAITEMENT — cinq versions en trois groupes ; Sharpe de groupe et V refaits par `statistics` ; la
    formule de `SD.sharpe_degonfle` (calibrée sur l'article par ailleurs) reçoit N = 3 et ce V · ⑦ — · ⑧ — R-731 ·
    ⑨ — — · ⑩ — imprime · ⑪ — rend. [sort: non]"""
    a = [0.012, -0.004, 0.009, 0.001, -0.007, 0.015, 0.003, -0.002, 0.008, 0.004, -0.001, 0.006]
    b = [0.010, -0.002, 0.007, 0.002, -0.006, 0.012, 0.004, -0.003, 0.006, 0.005, 0.000, 0.004]
    c = [-0.003, 0.005, -0.001, 0.004, 0.002, -0.006, 0.001, 0.003, -0.002, 0.000, 0.005, -0.004]
    d = [0.002, 0.001, 0.003, -0.004, 0.006, 0.000, -0.002, 0.004, 0.001, 0.002, -0.003, 0.005]
    e = [0.003, 0.000, 0.002, -0.003, 0.005, 0.001, -0.001, 0.003, 0.002, 0.001, -0.002, 0.004]
    groupes = [[a, b], [c], [d, e]]

    def sh_ref(series):
        """Sharpe d'ensemble refait par statistics (calcul indépendant).
        ① RÔLE — référence · ② E1 · ③ séries · ④ — · ⑤ UNE valeur [rend: 1] · ⑥ moyenne, stdev · ⑦ par séance ·
        ⑧ indépendance · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
        moy = [statistics.mean(x) for x in zip(*series)]
        return statistics.mean(moy) / statistics.stdev(moy)
    shs = [sh_ref(g) for g in groupes]
    mo = SD.moments_des_rendements(a)
    ref = SD.sharpe_degonfle(mo["sharpe"], 3, statistics.variance(shs), mo["n_observations"], mo["asymetrie"],
                             mo["aplatissement"])["probabilite"]
    r = SD.sharpe_degonfle_par_groupes(a, groupes)
    ok("E1a N = nombre de groupes (3), versions couvertes = 5",
       r["nombre_d_essais"] == 3 and r["nombre_de_groupes"] == 3 and r["versions_couvertes"] == 5,
       (r["nombre_d_essais"], r["versions_couvertes"]))
    ok("E1b probabilité = calcul indépendant (statistics), à 1e-12", abs(r["probabilite"] - ref) < 1e-12,
       (r["probabilite"], ref))
    ok("E1c Sharpe de chaque groupe = calcul indépendant, à 1e-12",
       all(abs(x - y) < 1e-12 for x, y in zip(r["sharpes_des_groupes"], shs)), (r["sharpes_des_groupes"], shs))
    toutes = statistics.variance([sh_ref([s]) for g in groupes for s in g])
    ref_toutes = SD.sharpe_degonfle(mo["sharpe"], 3, toutes, mo["n_observations"], mo["asymetrie"],
                                    mo["aplatissement"])["probabilite"]
    ok("E1d V sur les groupes ≠ V sur toutes les versions (le cas distingue les deux façons)",
       abs(ref_toutes - ref) > 1e-6, (ref, ref_toutes))
    un = SD.sharpe_degonfle_par_groupes(a, [[a, b, c, d, e]])
    ok("E1e un seul groupe → N = 1, identique au Sharpe probabiliste de seuil zéro (au bit près)",
       un["nombre_d_essais"] == 1 and un["probabilite"] == SD.sharpe_degonfle_d_une_serie(a, 1, [])["probabilite"],
       un["probabilite"])
    m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, [[a], [[0.001] * 12]])
    ok("E1f deux groupes dont un sans Sharpe (écart-type nul) → mesure None et raison, jamais un nombre",
       m is None and "moins de deux Sharpe" in raison, raison)
    m, raison = J.mesurer_le_sharpe_degonfle_par_groupes(a, groupes)
    ok("E1g le mesureur du juge porte les champs du contrat (sharpe_degonfle, nombre_d_essais, versions_couvertes)",
       m is not None and m["sharpe_degonfle"] == r["probabilite"] and m["nombre_d_essais"] == 3
       and m["versions_couvertes"] == 5, raison)


# ── E3 : un cas réel, cours de donnees/cours_maitre.csv ────────────────────────────────────────────────────────────
def e3(racine, SD, CE):
    """E3 — Cas réel : cinq valeurs du CAC 40 en achat-conservation, 2025-2026, l'une en deux versions.
    ① RÔLE — R-732 : un cas tiré de vraies lignes · ② CONTEXTE D'APPEL — `suite_rapide` · ③ ENTRÉE — racine, SD, CE ·
    ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv avec ces valeurs en 2025-2026 · ⑤ SORTIE — aucune [rend: 0] ·
    ⑥ TRAITEMENT — rendements de clôture à clôture sur les dates communes ; versions : ACCOR, ACCOR à demi-position
    (mêmes jours, donc semblable), AIRBUS, ENGIE, ORANGE ; groupes par la loi (seuils lus) ; probabilité confrontée au
    calcul indépendant · ⑦ UNITÉ — fractions par séance · ⑧ POURQUOI — des cours (pas des résultats de stratégie), sur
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
    jours = {k: {(k.split("_")[0], d) for d in dates[1:]} for k in versions}
    table = CE.lire_les_seuils(racine)
    groupes = CE.grouper_les_versions_semblables(sorted(versions), versions, jours, table)
    ok("E3a cas réel : ACCOR et sa demi-position sont dans le MÊME groupe ; %d groupes en tout" % len(groupes),
       any("ACCOR" in g and "ACCOR_DEMI" in g for g in groupes) and 2 <= len(groupes) <= 4, groupes)
    series = [[versions[x] for x in g] for g in groupes]
    r = SD.sharpe_degonfle_par_groupes(versions["AIRBUS"], series)
    shs = []
    for g in series:
        moy = [statistics.mean(x) for x in zip(*g)]
        shs.append(statistics.mean(moy) / statistics.stdev(moy))
    mo = SD.moments_des_rendements(versions["AIRBUS"])
    ref = SD.sharpe_degonfle(mo["sharpe"], len(groupes), statistics.variance(shs), mo["n_observations"],
                             mo["asymetrie"], mo["aplatissement"])["probabilite"]
    ok("E3b cas réel : probabilité d'AIRBUS = calcul indépendant à 1e-12 (N = %d, T = %d séances)"
       % (len(groupes), len(dates) - 1), abs(r["probabilite"] - ref) < 1e-12 and r["nombre_d_essais"] == len(groupes),
       (r["probabilite"], ref))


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
    """E2 — Le calcul unique reproduit AU BIT PRÈS la variante « dsr_auteurs » du banc, et l'état publié par B1.
    ① RÔLE — preuve de reproduction · ② `suite_rapide` (une idée) ; « --reproduire-b1 » (une tranche) · ③ racine, liste
    de graines, modules · ④ celles de `lire_b1` et `banc_sonde` · ⑤ aucune [rend: 0] · ⑥ pour chaque idée : rejouer
    le banc sondé ; pour chaque largeur, refaire les groupes par `CE.grouper_les_versions_semblables` (égalité exigée) ;
    pour chaque version envoyée, refaire la probabilité par `J.mesurer_le_sharpe_degonfle_par_groupes` (égalité
    EXACTE exigée avec la probabilité du banc) et l'état au seuil lu (égalité exigée avec le banc ET avec T*.txt) ·
    ⑦ fractions · ⑧ A-1152, R-708 · ⑨ voir ⑨ ② de l'en-tête · ⑩ imprime · ⑪ rend. [sort: non]"""
    ref = lire_b1(racine)
    banc = banc_sonde(racine)
    M = banc._charger(racine)
    S = banc.lire_les_seuils_du_banc(racine, M)
    seuil = seuil_lu(racine, J)
    tous = banc.tranche_des_idees(320, 0, 1)
    params = {g: (t, dr) for g, t, dr in tous}
    for g in idees:
        if g not in ref or g not in params:
            raise FileNotFoundError("idée %r absente de B1 ou du banc" % g)
        del banc._SONDE[:]
        t, dr = params[g]
        r = banc.jouer_une_idee(racine, M, S, g, t, dr)
        publie = ref[g]["par_largeur"]
        groupes_par_L = {x[1]: x for x in banc._SONDE if x[0] == "groupes"}
        n, ecarts_p, ecarts_banc, ecarts_pub, ecarts_g = 0, [], [], [], []
        for _, L, env, gr_banc, r30, g70, j70 in groupes_par_L.values():
            gr = CE.grouper_les_versions_semblables(env, g70, j70, S["table_ressemblance"])
            if gr != gr_banc:
                ecarts_g.append((L, gr_banc, gr))
        for x in banc._SONDE:
            if x[0] != "dsr":
                continue
            _, L, i, p_banc, e_banc = x
            _, _, env, gr_banc, r30, g70, j70 = groupes_par_L[L]
            gr = CE.grouper_les_versions_semblables(env, g70, j70, S["table_ressemblance"])
            m, _r = J.mesurer_le_sharpe_degonfle_par_groupes(r30[i], [[r30[v] for v in grp] for grp in gr])
            p = None if m is None else m["sharpe_degonfle"]
            n += 1
            if p != p_banc:
                ecarts_p.append((L, i, p_banc, p))
            if etat(p, seuil) != e_banc:
                ecarts_banc.append((L, i, e_banc, etat(p, seuil)))
            e_pub = publie.get(str(L), publie.get(L, {})).get("juge", {}).get(str(i), {}).get("dsr_auteurs")
            if etat(p, seuil) != e_pub:
                ecarts_pub.append((L, i, e_pub, etat(p, seuil)))
        ok("E2 idée %d : %d versions jugées ; groupes, probabilités (au bit) et états identiques au banc et à B1 "
           "(groupes par largeur : %s)" % (g, n, sorted({len(v[3]) for v in groupes_par_L.values()})),
           n > 0 and not (ecarts_p or ecarts_banc or ecarts_pub or ecarts_g),
           {"groupes": ecarts_g[:2], "proba": ecarts_p[:2], "etat_banc": ecarts_banc[:2], "etat_B1": ecarts_pub[:2],
            "nb": (len(ecarts_g), len(ecarts_p), len(ecarts_banc), len(ecarts_pub))})
        del r


def suite_rapide(racine, avec_b1):
    """E1, E3, E4, E5, et E2 sur l'idée locale si demandé.
    ① RÔLE — la suite · ② `main` · ③ racine, booléen · ④ — · ⑤ UNE valeur : le code (0, 1, 2) [rend: 1] ·
    ⑥ enchaîner ; une donnée manquante → 2 · ⑦ — · ⑧ R-734 · ⑨ — · ⑩ imprime · ⑪ rend. [sort: non]"""
    try:
        SD, CE, J = modules(racine)
        etapes = [("E1", lambda: e1(SD, J)), ("E3", lambda: e3(racine, SD, CE)), ("E4-E5", lambda: e4_e5(racine, J))]
        if avec_b1:
            etapes.append(("E2", lambda: e2(racine, [IDEE_LOCALE], SD, CE, J)))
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
            graines = [g for g, _t, _d in banc.tranche_des_idees(320, k, n)
                       if any(r["juge"] for r in ref[g]["par_largeur"].values())]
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
