#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_VENTE_UNIQUE (agent A) — Mer 11-11-2026 (Paris) — plan V7, bloc 4 : « le juge vend de toutes les façons ».
Simulation uniquement — aucun ordre réel, jamais.

LE SENS EN TÊTE. Le 11-11-2026, la décision « quand et à quel prix vendre » vit à UN endroit,
`programmes/MODULE_POSITIONS.vendre` : le juge des stratégies (`jouer_une_entree`), le circuit du soir
(`TENIR_LES_POSITIONS.cloturer`) l'appellent — le radar garde son recalcul indépendant (A-208 ⑤) ; les deux seuils se
posent par `seuils_de_vente` (arrondis à cinq décimales, décision de Jean-Luc du 07-11-2026 à 15h49, n°311) et le prix
de convention par `prix_de_convention`. Deux implémentations d'une même chose divergent toujours (R-708). Une durée
« aucune » (contrat du lot 0, `programmes/COMMUN.py`) devient jouable par le juge et tenable par le soir. Le soir ne
donne plus de signal à une fiche que le juge refuse (BACKLOG A-706 ④), et continue de tenir les positions quand
aucune fiche n'est VIVANTE (message du Chat du 11-11-2026 à 02h35). Ce fichier prouve ces propriétés, et que chaque
épreuve a des dents : chaque sabotage retire une protection et au moins une épreuve doit rougir (R-731).

CE QUI EST ÉPROUVÉ :
  V1 « garder » : une série qui s'arrête avant l'échéance rend None ; « vendre » vend à la dernière clôture.
  V2 « aucune » : `vendre` ne vend que sur un seuil ; sans seuil, « garder » rend None, « vendre » la dernière clôture
     sous le motif FIN_DES_DONNEES (décision de Jean-Luc du 12-11-2026 à 09h18 ; HORIZON avant le 13-11-2026).
  V3 VRAIE LIGNE (R-732), témoin du golden : ENGIE achetée le 17-06-2024 à 13,25 ; plus haut du 21-06 = 13,78 =
     l'objectif arrondi : vendue le 21-06 à 13,78 (n°311 ; avant, le juge vendait le 24-06).
  V4 refus : horizon 0, True, 20.0, « 20 », None ; fin des données inconnue ; seuils ambigus → ValueError.
  V5 LA MÊME VENTE PARTOUT, sur les vraies séries du témoin (ENGIE, VINCI, AIRBUS), chaque séance d'achat dont
     l'échéance est connue : le juge, le soir (une position fabriquée comme `entrer` la fabrique) et le radar rendent
     le même motif, la même date, le même prix réel (le juge et le soir) — SAUF, depuis le lot D (03-12-2026), une
     position où le juge crédite un dividende (R-113, A-656) : le soir ne l'applique pas encore (A-555, A-644).
  V6 le soir et « aucune » : sans le réglage du soir (donnees/REGLAGES_DU_SOIR.csv, À DÉCIDER, 12-11-2026), la fiche
     n'est pas réglée ; avec « accepter » : `reglages_du_registre` → `horizon_connu` rend HORIZON_AUCUNE (jamais 20),
     `completer_echeances` écrit « aucune », `cloturer` garde la position sans seuil touché et la vend à l'objectif.
  V7 `fiche_suivie` (juge) : une fiche à l'achat « CLOSE » est refusée ; la vraie fiche C5E10-OBS-V1 est acceptée.
  V8 VALEURS CONNUES écrites à la main, motif par motif (TP, TP_GAP, SL, SL_GAP, HORIZON, garder, fin des données) :
     `vendre` et `prix_de_convention`. Le radar garde son recalcul INDÉPENDANT (A-208 ⑤) : il n'est plus éprouvé ici.
  V14 `juger` refuse tout horizon illisible (N2 du relecteur, tour 2).
  V12 `juger` JUGE une fiche « aucune » (lot A645, 02-12-2026 : avant, refus nommé MOTIF_AUCUNE_NON_TRANCHEE, retiré ;
      la coupure purge, A-1106) ; V13 l'embargo proposé exclut les 30 % et la fin des données.
  V9 propriété R-708 par l'arbre syntaxique : le soir n'appelle pas `tester_seance`.
  V11 le juge joue une fiche « aucune » (ENGIE du témoin) : aucune vente à l'échéance ; la fin des données porte
      FIN_DES_DONNEES, et seulement à la dernière séance.
  V15 (13-11-2026, décision de Jean-Luc du 12-11-2026 à 09h18) `resumer` met À PART les positions FIN_DES_DONNEES :
      hors du compte, de la réussite, du total et des motifs ; leur nombre et leur gain ou perte du moment dans une
      case `fin_des_donnees` ; sans elles, la sortie d'avant, à l'identique (aucune case de plus).
  V16 (13-11-2026) même chose sur la VRAIE série ENGIE du témoin jouée « aucune » : total = somme des seules ventes.
  V17 (13-11-2026, défaut D-A du relecteur neuf de la vente, tour 2) PROPRIÉTÉ : sur la VRAIE ligne de position
      C5E10-OBS-V1 / TOTALENERGIES, `positions_sans_horizon_du_soir` la signale ⇔ `completer_echeances` lui donnerait
      un horizon de repli ; fiche intacte → rien ; « aucune », « sans stop » → signalée avec le refus nommé ;
      stratégie absente → « absente du registre » ; position pas encore OUVERTE → non signalée.
  V10 DE BOUT EN BOUT, `TENIR_LES_POSITIONS.py` sur une copie : (a) aucune fiche VIVANTE, une position en attente
      d'entrée (Vinci, signal du 06-06-2024) → code 0, vendue au stop le 07-06 à 110,76 ; (b) la fiche
      C5E10-OBS-V1 refusée (achat « CLOSE ») et un signal VINCI (univers d'elle seule), avec un champ
      « garde_du_soir » dans le fichier des signaux → code 0, refus dit, aucune position ouverte ; (c) JONCTION :
      le détecteur puis le teneur, univers « TTE,ZZZ » : aucune position pour la fiche refusée (LC-1) ;
      (d) (13-11-2026, D-A) la VRAIE position C5E10-OBS-V1 / TOTALENERGIES ouverte, sa fiche passée à « aucune » :
      code 1, « SANS HORIZON LU AU SOIR », le fichier des positions inchangé à l'octet, aucun « repli a 20 » ;
      (e) témoin de (d), fiche intacte : code 0, pas d'arrêt.

USAGE : python3 -B tests/EPREUVES_DE_LA_VENTE_UNIQUE_A_Mer_11-11-2026.py <racine du dépôt> [--saboter | nom]
CODE : 0 si Z0 est tout vert et que chaque sabotage fait rougir au moins une épreuve ; 1 sinon ; 2 si une cible de
sabotage est introuvable.
Chaque épreuve travaille sur une COPIE temporaire : `programmes/` copié, `donnees/` et `temoins/` en liens
symboliques, sauf les fichiers que l'épreuve écrit (registre, positions, journal, signaux), copiés.

① RÔLE — Prouver la vente unique du bloc 4 et la garde du soir côté positions. ② CONTEXTE D'APPEL — À la main ; par
la certification (`programmes/CERTIFIER_LA_VERSION.py`), qui lance chaque fichier de tests/ avec la racine, puis avec
« --saboter ». ③ ENTRÉE — la racine, et facultativement « --saboter » ou un nom. ④ CONDITIONS D'ENTRÉE — le témoin du
golden sous temoins/, `donnees/cours_maitre.csv`, le registre des stratégies avec C5E10-OBS-V1. ⑤ SORTIE — le code de
sortie, une ligne par épreuve rouge. [rend: 1] ⑥ TRAITEMENT — pour Z0 puis chaque sabotage : copier, saboter, jouer
V1-V9 dans un sous-processus de la copie, puis V10 par deux lancements du programme du soir. ⑦ UNITÉ — seuils en
FRACTIONS, prix en euros, horizon en séances. ⑧ POURQUOI — voir le sens en tête. ⑨ CE QUI CLOCHE — V5 ne compare
que les séances d'achat dont l'échéance est dans la série (le soir garde, le juge vend : la différence voulue) ; la
copie en liens symboliques suppose que le programme du soir n'écrit, sous donnees/, que les positions et le journal
(vérifié par lecture de `tenir_pour_de_vrai` le 11-11-2026 ; un autre fichier écrit le serait dans le dépôt).
⑩ EFFET — dossiers temporaires, effacés. ⑪ TERMINAISON — chaque sous-processus est borné à 900 s. [sort: oui — code]
"""
import csv, json, os, shutil, subprocess, sys, tempfile

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEPOT = os.path.abspath(_args[0] if _args else ".")
MODP, BAN = "programmes/MODULE_POSITIONS.py", "programmes/JUGE_DES_STRATEGIES.py"
TEN, C5 = "programmes/TENIR_LES_POSITIONS.py", "programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py"
sys.path.insert(0, os.path.join(DEPOT, "programmes"))
import CONTRATS_DES_FICHIERS as _K  # le chemin du registre se lit au contrat (R-708 ; G1 de l'épreuve du registre des stratégies, enquête du 15-11-2026, C3)
sys.path.pop(0)
ECRITS = (_K.NOM_DU_REGISTRE_DES_STRATEGIES, "claude_positions_ouvertes.csv", "claude_journal_trades.csv", "signaux_du_jour.json",
          "cours_maitre.csv")   # le maître est copié : V10c en retire la séance du 10-11-2026

SABOTAGES = {
    "Z0": [],
    # S1, S2, S6 recalées le 27-11-2026 (lot L2, A-950) sur `vendre` au calendrier et sur `cloturer`, qui passe la DATE
    # d'échéance ; même intention.
    "S1_garder_vend_quand_meme": [(MODP, '    if fin_des_donnees == "garder" or j + 1 >= len(serie):', '    if j + 1 >= len(serie):')],
    "S2_aucune_lue_comme_vingt": [(MODP, '        if aucune:\n            echeance = None\n',
                                   '        if aucune:\n            echeance = serie[min(j + 20, len(serie) - 1)]["date"]\n')],
    "S3_seuils_bruts": [(MODP, '    return float("%.5f" % (prix_entree * (1.0 + tp))), float("%.5f" % (prix_entree * (1.0 - sl)))',
                         '    return prix_entree * (1.0 + tp), prix_entree * (1.0 - sl)')],
    "S4_horizon_flottant_accepte": [(MODP, '    if not aucune and (type(h) is not int or h <= 0):', '    if not aucune and h <= 0:')],
    "S5_seuils_ambigus_acceptes": [(MODP, '    if en_euros and en_fractions:\n        raise', '    if False:\n        raise')],
    "S6_soir_vend_a_la_fin_des_donnees": [(TEN, 'dict({"objectif": tp, "stop": sl}, **_duree), "garder")',
                                           'dict({"objectif": tp, "stop": sl}, **_duree), "vendre")')],
    "S7_horizon_connu_filtre_aucune": [(TEN, '    if h is HORIZON_AUCUNE:\n        return h\n    return h if', '    return h if')],
    # S8 recalé le 12-11-2026 (mission VENTE tour 2) : le soir lit l'horizon par `lecture_du_soir` du juge.
    "S8_reglages_relit_par_lire_horizon": [(BAN, '    h = lire_horizon_ou_aucune(fiche.get("horizon", ""))\n    if h is HORIZON_AUCUNE and not soir_accepte_aucune(racine):',
                                            '    h = lire_horizon(fiche.get("horizon", ""))\n    if h is HORIZON_AUCUNE and not soir_accepte_aucune(racine):')],
    # S9 = M9 du relecteur neuf du 11-11-2026 : le prix de convention d'une échéance devient l'objectif.
    "S9_convention_horizon_a_l_objectif": [(MODP, '    if motif.startswith("TP"):\n        return objectif\n    return prix_sortie',
                                            '    if motif.startswith("TP"):\n        return objectif\n    return objectif')],
    # S10 retourné le 02-12-2026 (lot A645) : `juger` juge « aucune » ; le sabotage remet un refus.
    "S10_juger_refuse_aucune": [(BAN, '    _h_emb = h\n', '    if h is HORIZON_AUCUNE:\n        raise ValueError("NON JUGEABLE — aucune")\n    _h_emb = h\n')],
    "S15_embargo_mesure_sur_les_30_et_la_fin_des_donnees": [(BAN, '        if o["date_signal"] > frontiere or o["motif"] in ("HORIZON", MOTIF_FIN_DES_DONNEES):\n            continue',
                                                             '        if False:\n            continue')],
    "S17_juger_juge_un_horizon_illisible": [(BAN, '    if h is None:\n        raise ValueError("fiche %s non jugeable : horizon illisible %r"',
                                             '    if False:\n        raise ValueError("fiche %s non jugeable : horizon illisible %r"')],
    "S16_convention_gap_au_prix_reel": [(MODP, '    if motif.startswith("SL"):\n        return stop', '    if motif.startswith("SL"):\n        return prix_sortie')],
    "S11_refus_du_juge_muet": [(BAN, '    if not porte[0]:\n        return None, None,', '    if False:\n        return None, None,')],
    # S18 (LC-1, RELU Cowork ab8fc49f) : le contrôle du référentiel retiré de `fiche_suivie` — la jonction V10c rougit.
    "S18_referentiel_non_controle": [(BAN, '    if inconnus:\n        return None, None,', '    if False:\n        return None, None,')],
    # S19 : le teneur ne demande plus au juge (`fiche_suivie`) : il donne les signaux à toute fiche VIVANTE. Cible recalée
    # le 10-12-2026 (A-1372 cause 4 : le teneur passe les cours et la lecture au juge et garde les valeurs) ; même intention.
    "S19_teneur_sans_la_garde": [(TEN, '            _sig_j, _valeurs_j, _refus = juge.fiche_suivie(base, ligne, _mnemo_du_juge, cours, lecture)',
                                  '            _sig_j, _valeurs_j, _refus = None, [], None')],
    "S12_aucune_vivante_arrete_tout": [(TEN, "les positions deja ouvertes sont tenues.\")\n", "les positions deja ouvertes sont tenues.\")\n        return 1\n")],
    "S13_completer_sans_aucune": [(TEN, '        if h is HORIZON_AUCUNE:\n            if ancienne not in', '        if False:\n            if ancienne not in')],
    # 13-11-2026 — décision de Jean-Luc du 12-11-2026 à 09h18 (positions ouvertes à la fin des données mises à part).
    "S20_fin_des_donnees_ecrite_horizon": [(MODP, '    motif = _motif_fin_des_donnees() if aucune else "HORIZON"', '    motif = "HORIZON"')],
    # S21 recalé le 02-12-2026 (lot A645) sur `resumer` d'après la réunion I1 (règle unique `est_non_terminee`, 28-11) :
    # sa cible n'existait plus (ARRET, code 2, passage 46887366092) ; même intention.
    # S21 retourné le 02-12-2026 (lot A645, A-1154 remplace A-1108) : il REMET l'exclusion de la fin des données
    # dans `resumer` ; V15 et V16 rougissent.
    "S21_resumer_exclut_la_fin_des_donnees": [(BAN, '    ouvertes = [o for o in ops if _non_terminee(o)]\n',
                                                '    ouvertes = [o for o in ops if _non_terminee(o)]\n    ops = [o for o in ops if not _non_terminee(o)]\n')],
    "S22_resumer_oublie_la_case_a_part": [(BAN, '              if ouvertes else {})', '              if False else {})')],
    "S23_embargo_compte_la_fin_des_donnees": [(BAN, '        if o["date_signal"] > frontiere or o["motif"] in ("HORIZON", MOTIF_FIN_DES_DONNEES):',
                                                '        if o["date_signal"] > frontiere or o["motif"] == "HORIZON":')],
    # 13-11-2026 — défaut D-A du relecteur neuf de la vente, tour 2 (position ouverte tenue à 20 séances de repli).
    # S24 réécrit le 13-11-2026 (décision de Jean-Luc de 16h30) : la position signalée n'est plus mise à part — le
    # soir la tient au repli de 20 séances. V10d rougit (sa ligne change).
    "S24_soir_tient_au_repli": [(TEN, '        positions = [p for p in positions if not any(p is q for q in a_part)]', '        a_part = []')],
    # S27 : retrait du SIGNALEMENT — la sortie du pas dit toujours 0, le pas de fin ne rougit jamais. V10d rougit.
    "S27_signalement_retire": [(TEN, '    _ligne_du_pas = "positions_signalees=%d" % len(_sans_horizon)', '    _ligne_du_pas = "positions_signalees=0"')],
    # S28 : retrait du PAS DE FIN du circuit — V10f rougit.
    "S28_pas_de_fin_retire": [(".github/workflows/collecte_abc.yml",
                               "        if: always() && steps.tenir_les_positions.outputs.positions_signalees != '' && "
                               "steps.tenir_les_positions.outputs.positions_signalees != '0'\n", "        if: false\n")],
    # S29 / S30 (superviseur R-759 E1F phase 2, M-2) : l'id renommé d'un seul côté — V10f rougit.
    "S29_id_renomme_cote_tenir": [(".github/workflows/collecte_abc.yml", "        id: tenir_les_positions\n",
                                   "        id: tenir_positions\n")],
    "S30_id_renomme_cote_if": [(".github/workflows/collecte_abc.yml",
                                "        if: always() && steps.tenir_les_positions.outputs.positions_signalees != '' && "
                                "steps.tenir_les_positions.outputs.positions_signalees != '0'\n",
                                "        if: always() && steps.tenir_positions.outputs.positions_signalees != '' && "
                                "steps.tenir_positions.outputs.positions_signalees != '0'\n")],
    # S31 / S32 / S33 (superviseur R-759 E1F, N-1 + N-2, 14-11-2026) : le pas rouge neutralisé, son job neutralisé,
    # « Tenir » sauté par un `if` — V10f rougit.
    "S31_pas_rouge_en_continue_on_error": [(".github/workflows/collecte_abc.yml",
                                            "        id: rougir_si_une_position_a_ete_signalee\n",
                                            "        id: rougir_si_une_position_a_ete_signalee\n"
                                            "        continue-on-error: true\n")],
    "S32_job_du_pas_rouge_en_continue_on_error": [(".github/workflows/collecte_abc.yml", "  collecte:\n    runs-on:",
                                                   "  collecte:\n    continue-on-error: true\n    runs-on:")],
    "S33_tenir_saute_par_un_if": [(".github/workflows/collecte_abc.yml", "        id: tenir_les_positions\n",
                                   "        id: tenir_les_positions\n        if: false\n")],
    # S34 (superviseur R-759 du tour 2 de R-207bis, 14-11-2026, N-2) : la GARDE PARTAGÉE faussée (elle attend une
    # condition inversée) — V10f rougit, et l'épreuve du départage R-207bis rougit sous le même sabotage : une seule garde.
    "S34_garde_partagee_faussee": [("tests/GARDE_DU_PAS_ROUGE.py", "outputs.%s != '0'\"", "outputs.%s == '0'\"")],
    "S25_controle_sans_objet": [(TEN, "        if (p.get(\"statut\") or \"\").strip() != OUVERTE or horizon_connu(p, reglages) is not None:",
                                  "        if (p.get(\"statut\") or \"\").strip() != OUVERTE or True:")],
    "S26_controle_sur_toute_position": [(TEN, "        if (p.get(\"statut\") or \"\").strip() != OUVERTE or horizon_connu(p, reglages) is not None:",
                                          "        if horizon_connu(p, reglages) is not None:")],
    "S14_juge_relit_par_lire_horizon": [(BAN, '    h = lire_horizon_ou_aucune(fiche["horizon"])\n    if h is None:', '    h = lire_horizon(fiche["horizon"])\n    if h is None:')],
}

CODE = r'''
import sys, os, json, glob, ast, csv
sys.path.insert(0, "programmes")
from CONTRATS_DES_FICHIERS import REGISTRE_DES_STRATEGIES, NOM_DU_REGISTRE_DES_STRATEGIES
import MODULE_POSITIONS as P, JUGE_DES_STRATEGIES as B, TENIR_LES_POSITIONS as T, COMMUN
import importlib.util
sp = importlib.util.spec_from_file_location("c5", glob.glob("programmes/MODULE_C5_ETENDU_10_*.py")[0])
C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
A = COMMUN.HORIZON_AUCUNE
res = {}
def note(nom, ok, det):
    res[nom] = [bool(ok), str(det)[:300]]
def essai(nom, f):
    try:
        f()
    except Exception as e:
        note(nom, False, "leve %s : %s" % (type(e).__name__, e))
def b(d, o, h, l, c):
    return {"date": "2026-01-%02d" % d, "open": o, "high": h, "low": l, "close": c, "volume": 1000}
cours = B.charger_cours(glob.glob("temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN*.csv")[0])
F = {"tp": 0.04, "sl": 0.025}

def v1():
    s = [b(1, 100, 100, 100, 100)] + [b(2 + i, 100, 101, 99, 100 + i / 10) for i in range(5)]
    g = P.vendre(s, 1, dict(F, horizon=20), "garder")
    v = P.vendre(s, 1, dict(F, horizon=20), "vendre")
    e = P.vendre(s, 1, dict(F, horizon=3), "garder")
    o = (g, (v["motif"], v["date_sortie"]), (e["motif"], e["date_sortie"], e["px"]))
    note("V1 garder : None avant l'echeance ; vendre : derniere cloture ; echeance dans la serie : vendue", o == (None, ("HORIZON", "2026-01-06"), ("HORIZON", "2026-01-05", 100.3)), o)
essai("V1", v1)

def v2():
    s = [b(1, 100, 100, 100, 100)] + [b(2 + i, 100, 101, 99, 100) for i in range(30)] + [b(32, 100, 104.5, 99.5, 104)]
    t = P.vendre(s, 1, dict(F, horizon=A), "garder")
    s2 = s[:-1]
    g = P.vendre(s2, 1, dict(F, horizon=A), "garder")
    v = P.vendre(s2, 1, dict(F, horizon=A), "vendre")
    o = ((t["motif"], t["date_sortie"], t["px"]), g, (v["motif"], v["date_sortie"]))
    note("V2 aucune : vendue a l'objectif a la 31e seance ; sans seuil, garder None, vendre : FIN_DES_DONNEES a la derniere cloture",
         o == (("TP", "2026-01-32", 104.0), None, ("FIN_DES_DONNEES", "2026-01-31")), o)
essai("V2", v2)

def v3():
    s = cours["ENGIE"]; j = [k for k, x in enumerate(s) if x["date"] == "2024-06-17"][0]
    r = P.vendre(s, j, dict(F, horizon=20), "vendre")
    o = (s[j]["open"], r["motif"], r["date_sortie"], r["px"], P.seuils_de_vente(13.25, 0.04, 0.025))
    note("V3 vraie ligne ENGIE 17-06-2024 : vendue le 21-06 a 13,78 (seuils a 5 decimales, n°311)",
         o == (13.25, "TP", "2024-06-21", 13.78, (13.78, 12.91875)), o)
essai("V3", v3)

def v4():
    s = [b(1, 100, 100, 100, 100)] + [b(2 + i, 100, 101, 99, 100) for i in range(5)]
    o = []
    for nom, vente, fin in (("h0", dict(F, horizon=0), "vendre"), ("vrai", dict(F, horizon=True), "vendre"),
                            ("flottant", dict(F, horizon=20.0), "vendre"), ("texte", dict(F, horizon="20"), "vendre"),
                            ("None", dict(F, horizon=None), "vendre"), ("fin", dict(F, horizon=5), "attendre"),
                            ("ambigu", dict(F, horizon=5, objectif=104.0, stop=97.5), "garder")):
        try:
            P.vendre(s, 1, vente, fin); o.append((nom, "rien leve"))
        except ValueError:
            o.append((nom, "ValueError"))
    note("V4 refus : horizon 0, True, 20.0, texte, None ; fin inconnue ; seuils ambigus", all(x[1] == "ValueError" for x in o), o)
essai("V4", v4)

def v5():
    ecarts, n, admis = [], 0, []
    for val in ("ENGIE", "VINCI", "AIRBUS"):
        s = cours[val]
        for j in range(1, len(s) - 21):
            juge = B.jouer_une_entree(val, s, j, 0.04, 0.025, 20, P, None, "HIST_FORFAIT_300")
            o, st = P.seuils_de_vente(s[j]["open"], 0.04, 0.025)
            pos = dict(strategie="X", valeur=val, date_signal=s[j - 1]["date"], date_entree=s[j]["date"],
                       prix_entree="%.5f" % s[j]["open"], tp="%.5f" % o, sl="%.5f" % st,
                       horizon_fin=T.echeance(s, s[j]["date"], 20), statut="OUVERTE", comptabilite="un_jeton",
                       regles_pre_trade="", explication="", frais_non_chiffrables="")
            tr, _r, _i = T.cloturer([pos], {val: s}, P, bareme="HIST_FORFAIT_300")
            n += 1
            if not tr:
                ecarts.append((val, j, "absent")); continue
            t0 = tr[0]
            a = (juge["motif"], juge["date_sortie"], "%.5f" % juge["px"])
            bb = (t0["motif_sortie"], t0["date_sortie"], t0["prix_sortie"])
            if a != bb:
                # LOT D (03-12-2026) : le juge applique R-113 (A-656), le soir pas encore (il n'a pas les dividendes à
                # venir, A-555 ; écart connu, A-644). Un écart est ADMIS seulement si le juge a crédité un dividende
                # pendant la position ; tout autre écart reste rouge.
                if juge.get("dividende", 0) > 0:
                    admis.append((val, s[j]["date"]))
                else:
                    ecarts.append((val, s[j]["date"], a, bb))
    # le radar garde son recalcul INDEPENDANT (A-208 ⑤, decision de Jean-Luc du 14-08-2026) : il n'est pas compare ici.
    note("V5 la meme vente : juge et soir sur trois vraies series", n > 1500 and not ecarts,
         "%d achats, %d ecarts : %s · %d ecarts admis (dividende credite par le juge, R-113, lot D)"
         % (n, len(ecarts), ecarts[:2], len(admis)))
essai("V5", v5)

def v6():
    import tempfile
    d = tempfile.mkdtemp()
    reg = os.path.join(d, "donnees"); os.makedirs(reg)
    src = REGISTRE_DES_STRATEGIES
    lignes = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    champs = list(lignes[0].keys())
    for l in lignes:
        if l["id"] == "C5E10-OBS-V1":
            l["horizon"] = "aucune"
    # LE REGISTRE EST REFERMÉ AVANT D'ÊTRE RELU (A-1614 ①, 22-12-2026) : ouvert sans « with », il était relu à moitié
    # écrit ; selon sa longueur, les dernières fiches manquaient, et le cas rougissait sans défaut du programme éprouvé.
    with open(os.path.join(reg, NOM_DU_REGISTRE_DES_STRATEGIES), "w", encoding="utf-8", newline="") as f_registre:
        w = csv.DictWriter(f_registre, fieldnames=champs)
        w.writeheader(); w.writerows(lignes)
    sys.modules.pop("JUGE_DES_STRATEGIES", None)
    # LE RÉGLAGE DU SOIR (12-11-2026, mission VENTE tour 2) : sans lui, le soir refuse « aucune » (valeur la plus
    # stricte, À DÉCIDER par Jean-Luc) ; V6 éprouve la tenue d'une position « aucune » quand il l'accepte.
    r0 = T.reglages_du_registre(d)
    open(os.path.join(reg, "REGLAGES_DU_SOIR.csv"), "w", encoding="utf-8").write(
        "reglage,valeur,etat,qui_decide,raison\nhorizon_aucune_au_soir,accepter,EPREUVE,-,V6\n")
    r = T.reglages_du_registre(d)
    p = dict(strategie="C5E10-OBS-V1", valeur="AIRBUS", date_signal="2026-01-01", date_entree="2026-01-02",
             prix_entree="100.00000", tp="104.00000", sl="97.50000", horizon_fin="EN_ATTENTE", statut="OUVERTE",
             comptabilite="un_jeton", regles_pre_trade="", explication="", frais_non_chiffrables="")
    s = [b(1, 100, 100, 100, 100)] + [b(2 + i, 100, 101, 99, 100) for i in range(28)]
    hc, hd = T.horizon_connu(p, r), T.horizon_de(p, r, 20)
    T.completer_echeances([p], {"AIRBUS": s}, r)
    fin = p["horizon_fin"]
    tr1, rest1, _ = T.cloturer([p], {"AIRBUS": s}, P, bareme="HIST_FORFAIT_300")
    s2 = s + [b(30, 100, 104.2, 99.5, 104)]
    tr2, rest2, _ = T.cloturer([p], {"AIRBUS": s2}, P, bareme="HIST_FORFAIT_300")
    o = ("C5E10-OBS-V1" in r0, hc is A, hd is A, fin, len(tr1), len(rest1), [(x["motif_sortie"], x["date_sortie"]) for x in tr2])
    note("V6 le soir et aucune : refusee sans le reglage ; acceptee : jamais 20, echeance « aucune », gardee 28 seances, vendue a l'objectif",
         o == (False, True, True, "aucune", 0, 1, [("TP", "2026-01-30")]), o)
essai("V6", v6)

def v7():
    from CONTRATS_DES_FICHIERS import fiches_du_registre, chemin_du_registre
    f = fiches_du_registre(chemin_du_registre("."))["C5E10-OBS-V1"]
    mn = B.table_mnemoniques(B.trouver(".", "REFERENTIEL_VALEURS"))
    a = B.fiche_suivie(".", f, mn)[2]
    r = B.fiche_suivie(".", dict(f, entree="CLOSE"), mn)[2]
    note("V7 refus du juge : C5E10-OBS-V1 acceptee, la meme a l'achat CLOSE refusee", a is None and bool(r), (a, r))
essai("V7", v7)

def v8():
    # VALEURS CONNUES, ECRITES A LA MAIN (demande du Chat du 11-11-2026) : achat 100, objectif +4 % = 104, stop -2,5 % = 97,5.
    def serie(*jours):
        return [b(1, 100, 100, 100, 100)] + [b(2 + i, *x) for i, x in enumerate(jours)]
    plat = (100, 101, 99, 100)
    cas = {
        "TP": (serie((100, 104.5, 99.5, 104.2), plat, plat), 3, "garder", ("TP", "2026-01-02", 104.0, 104.0)),
        "TP_GAP": (serie(plat, (105, 106, 104.5, 105.5), plat), 3, "garder", ("TP_GAP", "2026-01-03", 105.0, 104.0)),
        "SL": (serie((100, 100.5, 97.0, 97.2), plat, plat), 3, "garder", ("SL", "2026-01-02", 97.5, 97.5)),
        "SL_GAP": (serie(plat, (96.0, 96.5, 95.0, 95.5), plat), 3, "garder", ("SL_GAP", "2026-01-03", 96.0, 97.5)),
        "HORIZON": (serie(plat, plat, plat, (100, 101, 99, 100.7), plat), 3, "garder", ("HORIZON", "2026-01-05", 100.7, 100.7)),
        "garder": (serie(plat, plat), 3, "garder", None),
        "vendre_fin": (serie(plat, (100, 101, 99, 100.3)), 3, "vendre", ("HORIZON", "2026-01-03", 100.3, 100.3)),
    }
    obt, ok = {}, True
    for k, (s, h, fin, att) in cas.items():
        r = P.vendre(s, 1, dict(F, horizon=h), fin)
        o = None if r is None else (r["motif"], r["date_sortie"], r["px"],
                                    P.prix_de_convention(r["motif"], r["px"], r["objectif"], r["stop"]))
        obt[k] = o
        ok = ok and o == att
    d = (P.prix_de_convention("TP_GAP", 105.0, 104.0, 97.5), P.prix_de_convention("SL_GAP", 96.0, 104.0, 97.5),
         P.prix_de_convention("HORIZON", 100.7, 104.0, 97.5), P.prix_de_convention("TP", 104.0, 104.0, 97.5),
         P.prix_de_convention("SL", 97.5, 104.0, 97.5))
    ok = ok and d == (104.0, 97.5, 100.7, 104.0, 97.5)
    note("V8 valeurs connues, motif par motif : vendre et prix_de_convention (TP, TP_GAP, SL, SL_GAP, HORIZON, garder)", ok, (obt, d))
essai("V8", v8)

def v9():
    trouve = []
    for f in ("programmes/TENIR_LES_POSITIONS.py",):
        arbre = ast.parse(open(f, encoding="utf-8").read())
        for fn in ast.walk(arbre):
            if isinstance(fn, ast.FunctionDef) and not fn.name.startswith("_calibrage") and fn.name != "_tests":
                for n in ast.walk(fn):
                    if isinstance(n, ast.Call) and ((isinstance(n.func, ast.Attribute) and n.func.attr == "tester_seance")
                                                    or (isinstance(n.func, ast.Name) and n.func.id == "tester_seance")):
                        trouve.append((os.path.basename(f), fn.name, n.lineno))
    note("V9 R-708 : le soir n'appelle pas tester_seance", not trouve, trouve)
essai("V9", v9)
def v11():
    # le juge joue une fiche « aucune » : chaque opération sort sur un seuil ou à la fin des données, jamais à 20
    s = cours["ENGIE"]
    sig = B.SignalNomme(lambda x: [{"i": k} for k in range(0, len(x) - 1, 40)], {}, "epreuve A, V11")
    fiche = {"id": "A-V11", "tp": "+4%", "sl": "-3%", "horizon": "aucune", "univers": "ENGI", "entree": "DÉFAUT",
             "donnees_demandees": "cours", "periode": ""}
    mnemo = B.table_mnemoniques(glob.glob("donnees/REFERENTIEL_VALEURS_*.csv")[0])
    ops, _ = B.jouer(fiche, {"ENGIE": s}, mnemo, sig, P, bareme="HIST_FORFAIT_300")
    fins = sorted({o["motif"] for o in ops})
    derniere = s[-1]["date"]
    # depuis le 13-11-2026 (décision de Jean-Luc du 12-11-2026 à 09h18) : la fin des données porte FIN_DES_DONNEES,
    # jamais HORIZON, et seulement à la dernière séance
    longs = [o for o in ops if o["motif"] == "HORIZON" or (o["motif"] == "FIN_DES_DONNEES" and o["date_sortie"] != derniere)]
    note("V11 le juge joue « aucune » : sorties sur seuil, ou FIN_DES_DONNEES seulement a la fin des donnees",
         len(ops) > 10 and not longs and "FIN_DES_DONNEES" in fins
         and set(fins) <= {"TP", "SL", "TP_GAP", "SL_GAP", "FIN_DES_DONNEES"},
         "%d op, motifs %s, HORIZON ou fin avant la derniere seance %d" % (len(ops), fins, len(longs)))
essai("V11", v11)
def v12():
    s = cours["ENGIE"]
    sig = B.SignalNomme(lambda x: [{"i": k} for k in range(0, len(x) - 1, 40)], {}, "epreuve A, V12")
    fiche = {"id": "A-V12", "tp": "+4%", "sl": "-3%", "horizon": "aucune", "univers": "ENGI", "entree": "DÉFAUT",
             "donnees_demandees": "cours", "periode": ""}
    mnemo = B.table_mnemoniques(glob.glob("donnees/REFERENTIEL_VALEURS_*.csv")[0])
    ops, _ = B.jouer(fiche, {"ENGIE": s}, mnemo, sig, P, bareme="HIST_FORFAIT_300")
    import MODULE_JUGEMENT as J, io, contextlib
    S = importlib.util.module_from_spec(importlib.util.spec_from_file_location("st", sorted(glob.glob("programmes/MODULE_STATISTIQUES_*.py"))[-1]))
    S.__spec__.loader.exec_module(S)   # lot A645 : le juge va désormais jusqu'au voisinage, qui appelle S
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            B.juger(fiche, ops, {"ENGIE": s}, {x["date"] for x in s}, J, S, P, mnemo, None, (sig,), None, "HIST_FORFAIT_300",
                    racine=".")
        o = "juge sans refus"
    except Exception as e:
        o = "refus : %s : %s" % (type(e).__name__, e)
    note("V12 juger juge une fiche « aucune » (lot A645 ; la coupure purge, A-1106)", o == "juge sans refus", o)
essai("V12", v12)

def v13():
    cal = ["2026-01-%02d" % d for d in range(1, 31)]
    op = lambda sig, ent, sor, m: {"date_signal": sig, "date_entree": ent, "date_sortie": sor, "motif": m}
    ops = [op("2026-01-01", "2026-01-02", "2026-01-05", "TP"),      # 3 seances, apprentissage : compte
           op("2026-01-02", "2026-01-03", "2026-01-30", "HORIZON"), # fin des donnees (avant le 13-11-2026) : exclue
           op("2026-01-03", "2026-01-04", "2026-01-30", "FIN_DES_DONNEES"), # fin des donnees (depuis) : exclue
           op("2026-01-21", "2026-01-22", "2026-01-29", "SL")]      # apres la frontiere (30 %) : exclue
    d = B.duree_d_embargo_sans_horizon(ops, cal, "2026-01-20")
    note("V13 embargo de « aucune » : ni les 30 %, ni la fin des donnees (3 seances attendues)", d == 3, d)
essai("V13", v13)

def v15():
    # `resumer` COMPTE les positions encore ouvertes à la fin des données au dernier cours et les redit à part
    # (A-1154, Jean-Luc 02-12-2026 à 16h04, qui remplace A-1108 et la mise à part du 12-11-2026)
    # date de sortie posée (lot A645, 02-12-2026) : sans elle, toute opération est « non terminée » depuis la règle
    # unique de la réunion I1 (28-11-2026, `est_non_terminee`), et V15 rougissait sur main
    op = lambda m, net: {"motif": m, "net": net, "date_sortie": "2026-01-02"}
    avec = B.resumer([op("TP", 3000.0), op("SL", -2000.0), op("FIN_DES_DONNEES", -10000.0), op("FIN_DES_DONNEES", 25.5)])
    sans = B.resumer([op("TP", 3000.0), op("SL", -2000.0)])
    seules = B.resumer([op("FIN_DES_DONNEES", -10000.0)])
    attendu_sans = {"n": 2, "wr": 50.0, "wr_exact": 50.0, "net": 1000.0, "motifs": {"SL": 1, "TP": 1}}
    o = (avec, sans, seules)
    note("V15 resumer : FIN_DES_DONNEES comptee au dernier cours dans le compte, la reussite, le total et les motifs (A-1154) ; redite a part ; sans elles, sortie d'avant",
         avec == {"n": 4, "wr": 50.0, "wr_exact": 50.0, "net": -8974.5,
                  "motifs": {"SL": 1, "TP": 1, "FIN_DES_DONNEES": 2}, "fin_des_donnees": {"n": 2, "net": -9974.5}}
         and sans == attendu_sans
         and seules == {"n": 1, "wr": 0.0, "wr_exact": 0.0, "net": -10000.0, "motifs": {"FIN_DES_DONNEES": 1},
                        "fin_des_donnees": {"n": 1, "net": -10000.0}}, o)
essai("V15", v15)

def v16():
    # VRAIE série : ENGIE du témoin, jouée « aucune » ; le total ne compte que les ventes, la case à part le reste
    s = cours["ENGIE"]
    sig = B.SignalNomme(lambda x: [{"i": k} for k in range(0, len(x) - 1, 40)], {}, "epreuve A, V16")
    fiche = {"id": "A-V16", "tp": "+4%", "sl": "-3%", "horizon": "aucune", "univers": "ENGI", "entree": "DÉFAUT",
             "donnees_demandees": "cours", "periode": ""}
    mnemo = B.table_mnemoniques(glob.glob("donnees/REFERENTIEL_VALEURS_*.csv")[0])
    ops, _ = B.jouer(fiche, {"ENGIE": s}, mnemo, sig, P, bareme="HIST_FORFAIT_300")
    r = B.resumer(ops)
    ventes = [o for o in ops if o["motif"] != "FIN_DES_DONNEES"]
    fin = [o for o in ops if o["motif"] == "FIN_DES_DONNEES"]
    ok = (len(fin) >= 1 and r["n"] == len(ops) and r["net"] == round(sum(o["net"] for o in ops), 2)
          and r["fin_des_donnees"] == {"n": len(fin), "net": round(sum(o["net"] for o in fin), 2)}
          and r["motifs"].get("FIN_DES_DONNEES") == len(fin))
    note("V16 vraie serie ENGIE « aucune » : total = ventes ET fin des donnees au dernier cours (A-1154) ; redite a part", ok,
         (r, len(ventes), len(fin)))
essai("V16", v16)

def v17():
    # D-A (relecteur neuf de la vente, tour 2) : une position OUVERTE dont la fiche n'a pas d'horizon au soir est signalée
    # ⇔ `completer_echeances` lui donnerait le repli. VRAIE LIGNE (R-732) : donnees/claude_positions_ouvertes.csv,
    # relevée le 13-11-2026 (la même que la mesure du relecteur).
    import tempfile, shutil
    vraie = {"strategie": "C5E10-OBS-V1", "valeur": "TOTALENERGIES", "date_signal": "2026-11-09", "date_entree": "2026-11-10",
             "prix_entree": "78.00000", "tp": "81.12000", "sl": "76.05000", "horizon_fin": "EN_ATTENTE", "statut": "OUVERTE",
             "comptabilite": "un_jeton", "regles_pre_trade": "", "explication": "", "frais_non_chiffrables": ""}
    serie = {"TOTALENERGIES": [{"date": "2026-11-10", "open": 78.0, "high": 79.0, "low": 77.0, "close": 78.5, "volume": 1}]}
    src = list(csv.DictReader(open(REGISTRE_DES_STRATEGIES, encoding="utf-8-sig")))
    champs = list(src[0].keys())
    obs = [l for l in src if l["id"] == "C5E10-OBS-V1"][-1]   # la dernière ligne fait foi (n°83)
    cas = {"intacte": ([], vraie), "aucune": ([dict(obs, horizon="aucune")], vraie),
           "sans stop": ([dict(obs, sl="sans stop")], vraie), "absente": ([], dict(vraie, strategie="INCONNUE-V17")),
           "pas encore ouverte": ([dict(obs, horizon="aucune")], dict(vraie, statut="EN_ATTENTE_ENTREE"))}
    vus, ecarts = {}, []
    for nom, (ajout, pos) in cas.items():
        d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "donnees"))
        try:
            with open(os.path.join(d, REGISTRE_DES_STRATEGIES), "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=champs); w.writeheader(); w.writerows(src + ajout)
            sig = T.positions_sans_horizon_du_soir(d, [dict(pos)], B)
            _, inc = T.completer_echeances([dict(pos)], serie, T.reglages_du_registre(d), 20)
            repli = any("repli" in x for x in inc)
            vus[nom] = [x[2][:40] for x in sig]
            if bool(sig) != repli:
                ecarts.append((nom, sig, inc))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    ok = (not ecarts and vus["intacte"] == [] and vus["pas encore ouverte"] == [] and len(vus["aucune"]) == 1
          and "aucune" in vus["aucune"][0] and len(vus["sans stop"]) == 1 and "sans stop" in vus["sans stop"][0]
          and vus["absente"] == ["absente du registre"])
    note("V17 D-A : position ouverte sans horizon au soir signalee <=> repli de completer_echeances ; vraie ligne TOTALENERGIES",
         ok, (vus, ecarts))
essai("V17", v17)
def v14():
    # N2 du relecteur neuf (tour 2) : un horizon illisible n'obtient pas de verdict de `juger`.
    s = cours["ENGIE"]
    sig = B.SignalNomme(lambda x: [{"i": k} for k in range(0, len(x) - 1, 40)], {}, "epreuve A, V14")
    base = {"id": "A-V14", "tp": "+4%", "sl": "-3%", "horizon": "20", "univers": "ENGI", "entree": "DÉFAUT",
            "donnees_demandees": "cours", "periode": ""}
    mnemo = B.table_mnemoniques(glob.glob("donnees/REFERENTIEL_VALEURS_*.csv")[0])
    ops, _ = B.jouer(base, {"ENGIE": s}, mnemo, sig, P, bareme="HIST_FORFAIT_300")
    import MODULE_JUGEMENT as J, io, contextlib
    S = importlib.util.module_from_spec(importlib.util.spec_from_file_location("st", sorted(glob.glob("programmes/MODULE_STATISTIQUES_*.py"))[-1]))
    o = []
    for hz in ("", None, 0, "0", "aucun", "sans", "-5", "inf"):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                B.juger(dict(base, horizon=hz), ops, {"ENGIE": s}, {x["date"] for x in s}, J, S, P, mnemo, None, (sig,), None, "HIST_FORFAIT_300")
            o.append((hz, "verdict rendu"))
        except ValueError as e:
            o.append((hz, "refus" if "horizon illisible" in str(e) else "autre : %s" % e))
    note("V14 juger refuse tout horizon illisible (\"\", None, 0, \"0\", aucun, sans, -5, inf)", len(ops) >= 5 and all(x[1] == "refus" for x in o), o)
essai("V14", v14)
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def copie(sab):
    """Fabrique une copie sabotée : programmes copiés, donnees/temoins en liens sauf les fichiers écrits.

    ① RÔLE — isoler chaque épreuve. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — le nom du sabotage. ④ CONDITIONS
    D'ENTRÉE — chaque texte visé est présent UNE fois. ⑤ SORTIE — le dossier. [rend: 1] ⑥ TRAITEMENT — copier
    programmes/, lier les fichiers de donnees/ et temoins/ (copier ceux de ECRITS), appliquer le sabotage.
    ⑦ UNITÉ — — ⑧ POURQUOI — le dépôt fait 564 Mo ; une copie entière par sabotage coûterait des minutes. ⑨ CE QUI
    CLOCHE — voir ⑨ de l'en-tête. ⑩ EFFET — crée un dossier temporaire. ⑪ TERMINAISON — rend la main ou lève
    LookupError. [sort: non]
    """
    d = tempfile.mkdtemp(prefix="vente_unique_")
    shutil.copytree(os.path.join(DEPOT, "programmes"), os.path.join(d, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    # le circuit du soir est copié aussi (13-11-2026) : V10f lit son pas de fin, S28 le retire
    shutil.copytree(os.path.join(DEPOT, ".github", "workflows"), os.path.join(d, ".github", "workflows"))
    # la garde partagée des pas rouges est copiée aussi (14-11-2026) : V10f la charge d'ici, S34 la sabote
    os.makedirs(os.path.join(d, "tests"))
    shutil.copy(os.path.join(DEPOT, "tests", "GARDE_DU_PAS_ROUGE.py"), os.path.join(d, "tests", "GARDE_DU_PAS_ROUGE.py"))
    for rep in ("donnees", "temoins", "gouvernance"):
        os.makedirs(os.path.join(d, rep))
        for f in os.listdir(os.path.join(DEPOT, rep)):
            src = os.path.join(DEPOT, rep, f)
            if rep == "donnees" and f in ECRITS:
                shutil.copy(src, os.path.join(d, rep, f))
            else:
                os.symlink(src, os.path.join(d, rep, f))
    for f, a, b in SABOTAGES[sab]:
        p = os.path.join(d, f)
        t = open(p, encoding="utf-8").read()
        if t.count(a) != 1:
            shutil.rmtree(d)
            raise LookupError("sabotage %s : texte visé présent %d fois dans %s" % (sab, t.count(a), f))
        open(p, "w", encoding="utf-8").write(t.replace(a, b))
    return d


def run(d, *args):
    """Lance `python3 -B <args>` dans la copie, sans le fichier de sortie du pas de la machine qui joue l'épreuve.

    ① RÔLE — Jouer un programme de la copie comme un soir sans GitHub. ② CONTEXTE D'APPEL — `epreuves`,
    `bout_en_bout`. ③ ENTRÉE — `d` : la copie · `args` : le programme et ses arguments. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le code de sortie, la sortie standard et d'erreur réunies. [rend: 2]
    ⑥ TRAITEMENT — retirer GITHUB_OUTPUT de l'environnement transmis, puis lancer. ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve ne dépend que du dépôt. Sur GitHub, la certification de nuit porte GITHUB_OUTPUT : le
      programme du soir y écrivait « positions_signalees=0 » au lieu de l'afficher, et V10e, qui le lit à l'écran,
      rougissait chaque nuit depuis le 12-11-2026, verte sur la machine du Chat (enquête du 15-11-2026, C6 ; cause
      établie le 15-11-2026 en rejouant l'épreuve sous la mesure de la certification avec GITHUB_OUTPUT posé : V10e
      rouge, mêmes trois dernières lignes que la nuit du 14-11). V10d pose son propre fichier et ne passe pas par ici.
    ⑨ CE QUI CLOCHE — Les autres variables de la machine passent ; seule celle-ci a été vue faire changer un verdict.
    ⑩ EFFET — Lance un processus. ⑪ TERMINAISON — Borné à 900 s. [sort: non]
    """
    env = {k: v for k, v in os.environ.items() if k != "GITHUB_OUTPUT"}
    r = subprocess.run([sys.executable, "-B", *args], cwd=d, capture_output=True, text=True, timeout=900, env=env)
    return r.returncode, r.stdout + r.stderr


def bout_en_bout(d):
    """V10 : deux lancements du programme du soir sur la copie. Rend {nom: [vert, détail]}.

    ① RÔLE — éprouver le vrai chemin du soir. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — la copie. ④ CONDITIONS
    D'ENTRÉE — le registre de la copie est un fichier (ECRITS). ⑤ SORTIE — un dictionnaire de deux épreuves.
    [rend: 1] ⑥ TRAITEMENT — (a) registre sans VIVANTE, position Vinci en attente, séance du 07-06-2024 ; (b) registre
    où C5E10-OBS-V1 achète « CLOSE », signal VINCI, champ garde_du_soir. ⑦ UNITÉ — — ⑧ POURQUOI — voir l'en-tête.
    ⑨ CE QUI CLOCHE — V10f LIT le YAML du circuit (par la garde partagée `tests/GARDE_DU_PAS_ROUGE.py` depuis le
    14-11-2026), il ne l'EXÉCUTE pas : il énumère des façons de ne pas rougir
    (pas rouge absent, id mal lu, pas sans always() après lui, continue-on-error sur « Tenir », le pas rouge ou leur
    job, `if` autre que always() sur « Tenir »). Restent INVISIBLES : `|| true` ou `set +e` dans un `run`, un
    `shell:` changé, un `exit 1` placé dans une branche qui ne s'exécute pas, un `timeout` ; seul un vrai passage
    GitHub avec une position signalée prouve que le passage rougit (superviseur R-759 E1F N-1, 14-11-2026 : ces
    résidus se consignent, ils ne se chassent pas un par un). ⑩ EFFET — réécrit quatre fichiers de la copie. ⑪ TERMINAISON — borné à 900 s par lancement.
    [sort: non]
    """
    sys.path.insert(0, os.path.join(DEPOT, "programmes"))
    import CONTRATS_DES_FICHIERS as K
    sys.path.pop(0)
    res = {}
    f_reg = os.path.join(d, K.REGISTRE_DES_STRATEGIES)
    origine = list(csv.DictReader(open(os.path.join(DEPOT, K.REGISTRE_DES_STRATEGIES), encoding="utf-8-sig")))
    champs = list(origine[0].keys())

    def ecrire(lignes, signaux, positions):
        with open(f_reg, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=champs); w.writeheader(); w.writerows(lignes)
        with open(os.path.join(d, "donnees", "signaux_du_jour.json"), "w", encoding="utf-8") as fh:
            json.dump(signaux, fh)
        with open(os.path.join(d, "donnees", "claude_positions_ouvertes.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(K.POSITION)); w.writeheader(); w.writerows(positions)
        with open(os.path.join(d, "donnees", "claude_journal_trades.csv"), "w", encoding="utf-8", newline="") as fh:
            csv.DictWriter(fh, fieldnames=list(K.TRADE)).writeheader()

    def lire(f):
        return list(csv.DictReader(open(os.path.join(d, "donnees", f), encoding="utf-8-sig")))

    attente = dict(strategie="C5E10-OBS-V1", valeur="VINCI", date_signal="2024-06-06", date_entree="",
                   prix_entree="EN_ATTENTE", tp="EN_ATTENTE", sl="EN_ATTENTE", horizon_fin="EN_ATTENTE",
                   statut="EN_ATTENTE_ENTREE", comptabilite="jetons_illimites", regles_pre_trade="", explication="epreuve")
    # (a) AUCUNE FICHE VIVANTE — fermées par leur ÉTAT DE VIE depuis le 18-11-2026 (étape E8, A-644 ; R-513 ① : le soir
    # choisit ses fiches sur `etat_vie` par `suivie_par_le_soir` du contrat ; `statut` n'est plus qu'un affichage)
    lignes = [dict(l, etat_vie="VECUE-PUIS-ARCHIVEE") if _K.suivie_par_le_soir(l) else l for l in origine]
    ecrire(lignes, {"seance": "2024-06-07", "signaux": []}, [attente])
    c, o = run(d, TEN, d)
    j = lire("claude_journal_trades.csv")
    ok = c == 0 and [(x["valeur"], x["date_sortie"], x["motif_sortie"], x["prix_sortie"]) for x in j] == [
        ("VINCI", "2024-06-07", "SL", "110.76000")]
    res["V10a aucune fiche VIVANTE : code 0, la position Vinci est tenue et vendue au stop"] = [ok, "code %d · %s · %s" % (
        c, [(x["valeur"], x["date_sortie"], x["motif_sortie"], x["prix_sortie"]) for x in j], o.strip()[-160:])]
    # (b) FICHE REFUSÉE PAR LE JUGE, champ garde_du_soir
    lignes = [dict(l, entree="CLOSE") if l["id"] == "C5E10-OBS-V1" else l for l in origine]
    sig = {"seance": "2024-06-07", "garde_du_soir": {"refusees": ["C5E10-OBS-V1"]},
           "signaux": [{"valeur": "VINCI", "date_signal": "2024-06-07", "cmf": 0.01, "cci": -120.0, "close": 113.0}]}
    ecrire(lignes, sig, [])
    c, o = run(d, TEN, d)
    pos = lire("claude_positions_ouvertes.csv")
    ok = c == 0 and not pos and "FICHE C5E10-OBS-V1 REFUSEE PAR LE JUGE" in o
    res["V10b fiche refusee par le juge : aucun signal attribue, refus dit, code 0 (garde_du_soir ignore)"] = [
        ok, "code %d · %d position(s) · %s" % (c, len(pos), o.strip()[-200:])]
    # (c) JONCTION (RELU Cowork ab8fc49f, LC-1) : le DÉTECTEUR puis le TENEUR sur le même registre — l'univers de
    # C5E10-QA-V1 devient « TTE,ZZZ » (ZZZ absent du référentiel), le maître perd la séance du 10-11-2026 (signal
    # TOTALENERGIES du 09-11, mesuré par Cowork). Les fiches qui reçoivent un signal ⊆ les fiches suivies.
    f_m = os.path.join(d, "donnees", "cours_maitre.csv")
    lignes_m = open(os.path.join(DEPOT, "donnees", "cours_maitre.csv"), encoding="utf-8").read().splitlines(True)
    # RÉPARÉ LE 11-11-2026 (mission VENTE) PAR UNE PROPRIÉTÉ : le maître s'arrête au 09-11-2026, quelle que soit sa
    # longueur. Avant, seule la séance du 10-11 était retirée ; dès que le circuit du soir a versé celle du 11-11, la
    # dernière séance n'était plus le 09-11, le détecteur ne voyait plus le signal TOTALENERGIES et V10c rougissait,
    # sur `main` 15f2c5eb comme sur la branche (mesuré le 11-11-2026 à 22h40). En-tête gardé (première ligne).
    open(f_m, "w", encoding="utf-8").write("".join(l for k, l in enumerate(lignes_m)
                                                   if k == 0 or l.split(",")[1] <= "2026-11-09"))
    lignes = [dict(l, univers="TTE,ZZZ") if l["id"] == "C5E10-QA-V1" else l for l in origine]
    ecrire(lignes, {"seance": "2026-11-09", "signaux": []}, [])
    cd, od = run(d, "programmes/DETECTER_LES_SIGNAUX_GITHUB.py", ".")
    sj = json.load(open(os.path.join(d, "donnees", "signaux_du_jour.json"), encoding="utf-8"))
    c, o = run(d, TEN, d)
    pos = lire("claude_positions_ouvertes.csv")
    # un refus PARTIEL n'est pas écrit dans le fichier (garde_du_soir seulement quand la garde mord) : il se lit dans ce
    # que le détecteur affiche, « ⛔ GARDE DU SOIR — la fiche X n'est PAS suivie ».
    import re
    refusees = set(re.findall(r"⛔ GARDE DU SOIR — la fiche (\S+) n'est PAS suivie", od))
    vivantes = {l["id"] for l in lignes if _K.suivie_par_le_soir(l)}
    suivies = vivantes - refusees
    recoivent = {p["strategie"] for p in pos}
    ok = (cd == 0 and c == 0 and "C5E10-QA-V1" in refusees and bool(recoivent) and recoivent <= suivies
          and "C5E10-QA-V1" not in recoivent)
    res["V10c jonction detecteur puis teneur : les fiches qui recoivent un signal sont parmi les fiches suivies (TTE,ZZZ)"] = [
        ok, "detecteur %d, teneur %d, refusees %s, recoivent %s, %d position(s) · %s" % (
            cd, c, sorted(refusees), sorted(recoivent), len(pos), (od + o).strip()[-200:])]
    open(f_m, "w", encoding="utf-8").write("".join(lignes_m))
    # (d), (e) et (f) — DÉFAUT D-A (relecteur neuf de la vente, tour 2, 12-11-2026), forme du superviseur R-759 du
    # tour 3 et DÉCISION DE JEAN-LUC du 13-11-2026 à 16h30 (« s'il y a un changement de paramètre, une stratégie […]
    # c'est une autre stratégie ») : la VRAIE position C5E10-OBS-V1 / TOTALENERGIES (relevée le 13-11-2026), sa fiche
    # passée à « aucune » SUR PLACE (dernière ligne ajoutée, n°83) = erreur de manipulation. Attendu : code 0, la
    # position SIGNALÉE recopiée telle quelle, une AUTRE position (C5E10-QA-V1, fiche intacte) TENUE (échéance
    # posée), `positions_signalees=1` dans le fichier GITHUB_OUTPUT, aucun repli à 20 séances.
    vraie = dict(strategie="C5E10-OBS-V1", valeur="TOTALENERGIES", date_signal="2026-11-09", date_entree="2026-11-10",
                 prix_entree="78.00000", tp="81.12000", sl="76.05000", horizon_fin="EN_ATTENTE", statut="OUVERTE",
                 comptabilite="un_jeton", regles_pre_trade="", explication="", frais_non_chiffrables="")
    autre = dict(vraie, strategie="C5E10-QA-V1")
    obs = [l for l in origine if l["id"] == "C5E10-OBS-V1"][-1]
    derniere = max(l.split(",")[1] for l in lignes_m[1:] if l.count(",") >= 2)
    ecrire(origine + [dict(obs, horizon="aucune")], {"seance": derniere, "signaux": []}, [vraie, autre])
    f_out = os.path.join(d, "sortie_du_pas.txt")
    r_ = subprocess.run([sys.executable, "-B", TEN, d], cwd=d, capture_output=True, text=True, timeout=900,
                        env=dict(os.environ, GITHUB_OUTPUT=f_out))
    c, o = r_.returncode, r_.stdout + r_.stderr
    pos = lire("claude_positions_ouvertes.csv")
    sortie = open(f_out, encoding="utf-8").read() if os.path.exists(f_out) else ""
    signalee = [p for p in pos if p["strategie"] == "C5E10-OBS-V1"]
    # TENUE = échéance posée si elle reste ouverte, ou clôturée au journal (les vrais cours peuvent toucher l'objectif
    # ou le stop depuis le 10-11-2026) : dans les deux cas le soir l'a traitée ; recopiée telle quelle, elle échoue.
    tenue = [p for p in pos if p["strategie"] == "C5E10-QA-V1" and p["horizon_fin"] not in ("", "EN_ATTENTE")]
    tenue += [t for t in lire("claude_journal_trades.csv") if t.get("strategie") == "C5E10-QA-V1"]
    ok = (c == 0 and "POSITION(S) SIGNALEE(S)" in o and "TOTALENERGIES (C5E10-OBS-V1)" in o and "aucune" in o
          and signalee == [vraie] and len(tenue) == 1
          and "positions_signalees=1" in sortie.split() and "horizon inconnu pour la strategie" not in o)
    # (le calibrage affiche « pas de repli a 20 » : c'est l'INCIDENT du repli qui est cherché, mesuré le 13-11-2026)
    res["V10d D-A : fiche modifiee sur place, position signalee laissee telle quelle, l'autre tenue, code 0, sortie du pas 1"] = [
        ok, "code %d · signalee %s · tenue %s · sortie %r · %s" % (
            c, signalee == [vraie], [t.get("horizon_fin") or t.get("motif") for t in tenue], sortie.strip(), o.strip()[-260:])]
    # (f) LE PAS DE FIN DU CIRCUIT : il existe, il lit la sortie du pas du teneur, il rougit (exit 1), il tourne
    # même après un pas rouge (always()) et il vient APRÈS tout pas sans always() (sinon un pas rouge le sauterait).
    # UNE SEULE GARDE (superviseur R-759 du tour 2 de R-207bis, 14-11-2026, N-2) : la propriété vit dans
    # tests/GARDE_DU_PAS_ROUGE.py, que l'épreuve du départage R-207bis appelle aussi pour chaque sortie écrite par le
    # teneur. Elle est CHARGÉE DEPUIS LA COPIE (copiée par `copie`), pour que le sabotage S34 de la garde l'atteigne ;
    # chargée par chemin, et non importée, pour ne pas dépendre du dossier du script. Elle reprend tout ce que V10f
    # vérifiait (pas rouge unique, always(), place, continue-on-error sur le pas, son job ou « Tenir », id lu qui existe
    # et précède, « Tenir » qui lance le teneur sans autre if que always()) et y ajoute la forme exacte du if et
    # « exit 1 » en dernière ligne, que l'ancien V10f ne voyait pas (condition inversée, exit 0 : mesuré par le
    # superviseur). La clé du résultat est inchangée, au caractère près.
    import importlib.util as _iu
    _sp = _iu.spec_from_file_location("garde_du_pas_rouge_copie", os.path.join(d, "tests", "GARDE_DU_PAS_ROUGE.py"))
    _G = _iu.module_from_spec(_sp)
    _sp.loader.exec_module(_G)
    _manques = _G.garde_du_pas_rouge(open(os.path.join(d, ".github", "workflows", "collecte_abc.yml"),
                                          encoding="utf-8").read(), "positions_signalees", TEN)
    res["V10f le pas de fin rougit sur une position signalee, apres tout pas sans always(), et lit l'id du pas Tenir"] = [
        not _manques, " · ".join(_manques) or "garde du pas rouge : rien ne manque"]
    ecrire(origine, {"seance": derniere, "signaux": []}, [vraie])
    c, o = run(d, TEN, d)
    ok = c == 0 and "POSITION(S) SIGNALEE(S)" not in o and "positions_signalees=0" in o
    res["V10e temoin de V10d, fiche intacte : code 0, aucun signalement"] = [ok, "code %d · %s" % (c, o.strip()[-200:])]
    return res


def epreuves(sab):
    d = copie(sab)
    try:
        c, o = run(d, "-c", CODE)
        ligne = [l for l in o.splitlines() if l.startswith("RESULTATS ")]
        res = json.loads(ligne[-1][10:]) if ligne else {"CODE": [False, o[-400:]]}
        res.update(bout_en_bout(d))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return res


def main():
    choix = list(SABOTAGES) if "--saboter" in sys.argv else (["Z0"] + _args[1:2] if len(_args) > 1 else ["Z0"])
    # L'ÉPREUVE SE JOUE TOUJOURS COMME SUR GITHUB (enquête du 15-11-2026, C6) : un fichier GITHUB_OUTPUT leurre est
    # posé ; `run` doit le retirer, sinon V10e rougit ici aussi, et le leurre doit rester vide.
    leurre = tempfile.NamedTemporaryFile(prefix="vente_unique_sortie_du_pas_", delete=False)
    leurre.close()
    os.environ["GITHUB_OUTPUT"] = leurre.name
    code = 0
    # le leurre est effacé sur TOUS les chemins — arrêt (code 2), exception, fin normale (relecture Cowork de
    # travail-cert2, N2 : un leurre vide restait dans /tmp après un arrêt) ; il n'est LU que sur le chemin normal
    try:
        for sab in choix:
            try:
                res = epreuves(sab)
            except LookupError as e:
                print("ARRET : %s" % e)
                return 2
            rouges = [k for k, v in res.items() if not v[0]]
            print("== %s : %d vertes, %d rouges%s" % (sab, len(res) - len(rouges), len(rouges),
                                                     "  <-- ATTENDU : 0 rouge" if sab == "Z0" and rouges else ""))
            for k in rouges:
                print("     ROUGE %s · %s" % (k, res[k][1]))
            if (sab == "Z0") == bool(rouges):
                code = 1
                if sab != "Z0":
                    print("     NE MORD PAS")
        ecrit = open(leurre.name, encoding="utf-8").read()
    finally:
        if os.path.exists(leurre.name):
            os.remove(leurre.name)
    if ecrit:
        print("     ROUGE le fichier de sortie du pas de la machine a reçu : %r" % ecrit[:200])
        code = 1
    print("CODE %d" % code)
    return code


if __name__ == "__main__":
    sys.exit(main())
