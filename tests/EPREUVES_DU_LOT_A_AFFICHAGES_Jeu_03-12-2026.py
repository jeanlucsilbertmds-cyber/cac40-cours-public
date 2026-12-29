#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU LOT A — ce que le verdict de R-505 v2 AFFICHE, SANS DÉCIDER (Jeu 03-12-2026, Paris). Simulation
uniquement : des opérations fabriquées et seize lignes réelles du journal des trades simulés ; aucun ordre réel.

① RÔLE — Éprouver, ligne par ligne de la grille (AFF-1 à AFF-11, AFF-ORIGINE-DU-GAIN, AFF-DEUX-PROBABILITES,
  AFF-RETIRES-PAR-LA-PURGE, AFF-JOURS-PAR-TYPE), l'afficheur qui la porte, en l'APPELANT directement ; éprouver que
  les affichages ne changent JAMAIS le verdict (avec ou sans affichage : même verdict, même code de sortie) ; éprouver
  le mode « revente » d'`etalon_hasard`, la durée observée, et le nombre retiré par la purge toujours rendu.
② CONTEXTE D'APPEL — À la main : `python3 -B tests/EPREUVES_DU_LOT_A_AFFICHAGES_Jeu_03-12-2026.py [RACINE]`
  (RACINE : le dépôt qui contient ce fichier par défaut) ; `--sabotage=NOM` rejoue tout sur une COPIE de programmes/
  sabotée et dit si le cas visé rougit ; `--sabotage=tous` les joue tous ; `--un-cas CAS RACINE` (protocole du
  prouveur des lignes, réunion 3 bis) joue le cas CAS seul.
③ ENTRÉE — argv : la racine, et facultativement `--sabotage=NOM` ; ou `--un-cas CAS RACINE` (et rien d'autre).
④ CONDITIONS D'ENTRÉE — `programmes/` sous la racine ; `donnees/claude_journal_trades.csv` (lu, jamais écrit).
⑤ SORTIE — UN code de sortie : 0 si tout passe (ou, en sabotage, si chaque sabotage MORD), 1 sinon ; 2 si une épreuve
  n'a pas pu tourner (R-734). Une ligne OK/ÉCHEC par cas. Sous `--un-cas` : 0 vert, 1 rouge, 2 cas inconnu ou
  arguments faux.
⑥ TRAITEMENT — Les cas A1 à A15 (un par ligne de la grille, nommés par la ligne), P1 à P5 (propriétés : table des
  afficheurs = contrat ; non-interférence au niveau de la fonction et de la porte ; contrat de l'état ; la porte joue la
  revente), R1 (vraies lignes du journal des trades).
⑦ UNITÉ — Gains en euros ; durées en séances ; dates AAAA-MM-JJ.
⑧ POURQUOI — R-731 (épreuves avec sabotages, chaque sabotage doit faire rougir son cas), R-732 (un cas d'une vraie
  ligne), R-734 (une épreuve qui n'a pas tourné rend un code non nul) ; le contrôle de la grille exige que l'épreuve
  d'une ligne BRANCHÉE appelle sa fonction (arbre syntaxique) : chaque cas appelle la sienne.
⑨ CE QUI CLOCHE — ① La porte n'est pas jouée de bout en bout ici (elle exige un dépôt git propre et pousse un regard) :
  la répétition générale le fait. P2b remplace la grille par un rendu fixe pour comparer « avec » et « sans ».
  ② Les lignes NON BRANCHÉES (AFF-6, AFF-7, le côté 70 % d'AFF-ORIGINE-DU-GAIN, AFF-RETIRES-PAR-LA-PURGE côté porte)
  sont éprouvées sur leur ÉTAT NON_BRANCHE, pas sur une mesure. (Lot des manques du juge, 05-12-2026 : le côté 70 %
  d'AFF-ORIGINE-DU-GAIN est branché ; A12 l'éprouve absent, l'épreuve des manques du juge l'éprouve présent.)
⑩ EFFET — Écrit des copies dans des dossiers temporaires, supprimés à la fin.
⑪ TERMINAISON — Rend la main en quelques secondes par passage ; `--sabotage=tous` relance le programme une fois par
  sabotage (sous-processus borné à 120 s chacun).
"""
import copy
import csv
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import types as _types

# PROTOCOLE D'UN CAS (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS, « --un-cas CAS RACINE » ; réunion 3 bis, 03-12-2026) : le
# prouveur des lignes joue un cas seul — sans lui, une ligne qui cite un cas de ce fichier serait NON_ÉPROUVÉE
UN_CAS = sys.argv[2] if sys.argv[1:2] == ["--un-cas"] and len(sys.argv) == 4 else None
ARGS = [sys.argv[3]] if UN_CAS else [a for a in sys.argv[1:] if not a.startswith("--")]
OPTIONS = [] if UN_CAS else [a for a in sys.argv[1:] if a.startswith("--")]
RACINE = os.path.abspath(ARGS[0]) if ARGS else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# LE CODE peut venir d'une copie sabotée (--code=), les DONNÉES viennent toujours de la racine
CODE = next((o.split("=", 1)[1] for o in OPTIONS if o.startswith("--code=")), os.path.join(RACINE, "programmes"))
sys.path.insert(0, CODE)

ECHECS = []


def ok(nom, cond, detail=""):
    """Note un cas. ① RÔLE — une ligne OK/ÉCHEC · ⑤ SORTIE — aucune · ⑩ EFFET — imprime, modifie ECHECS."""
    print(("OK     " if cond else "ÉCHEC  ") + nom + ("" if cond else "  ← %r" % (detail,)))
    if not cond:
        ECHECS.append(nom)


def cas(nom):
    """Décorateur : un cas qui lève est un ÉCHEC nommé (R-734), jamais un silence. ⑤ SORTIE — la fonction enveloppée."""
    def enveloppe(f):
        def g():
            try:
                f()
            except Exception as e:  # noqa: BLE001
                ok(nom + " (n'a pas pu tourner)", False, "%s: %s" % (type(e).__name__, e))
        g.__name__ = f.__name__
        return g
    return enveloppe


def op(entree, sortie, net, valeur="AAA", motif="TP"):
    """Une opération fabriquée. ⑤ SORTIE — un dictionnaire aux champs lus."""
    return {"valeur": valeur, "date_signal": entree, "date_entree": entree, "date_sortie": sortie, "net": float(net),
            "motif": motif}


def ctrl(etat="PASSE", valeur=None, seuil=None, raison="", detail=None):
    """Un contrôle au contrat CONTROLE_DU_VERDICT. ⑤ SORTIE — un dictionnaire."""
    return {"etat": etat, "valeur": valeur, "seuil": seuil, "raison": raison, "role": "AFFICHAGE",
            "detail": detail or {}}


def rendu_type():
    """Un rendu de grille fabriqué, aux valeurs connues. ⑤ SORTIE — un dictionnaire."""
    ep = [{"type_de_marche": "HAUSSE_CALME", "debut": "2025-06-02", "fin": "2025-12-31", "n_seances": 139,
           "n_operations": 12, "observations_retenues": 11, "gain_moyen_eur": 410.0, "p_perdante": 0.08,
           "gagnante": True, "note": "",
           # A-1255 (04-12-2026, 20h14) : la colonne « pertes plus fréquentes qu'ailleurs » du contrat EPOQUE_DU_VERDICT
           "p_pertes_plus_frequentes": 0.62, "alerte_pertes_plus_frequentes": ""},
          {"type_de_marche": "HAUSSE_AGITEE", "debut": "2025-06-10", "fin": "2025-07-01", "n_seances": 15,
           "n_operations": 3, "observations_retenues": 3, "gain_moyen_eur": -120.0, "p_perdante": 0.4,
           "gagnante": False, "note": "trop peu pour prouver une perte",
           "p_pertes_plus_frequentes": 0.2, "alerte_pertes_plus_frequentes": ""}]
    return {"verdict": "NON TRANCHÉE", "motif": "MESURE MANQUANTE sharpe_degonfle",
            "premier_controle_bloquant": "sharpe_degonfle", "seuil_de_preuve": 0.025, "seuil_du_hasard": 0.025,
            "non_terminees": {"n": 0},
            "controles": {
                "gain_bat_zero": ctrl("PASSE", 0.004, 0.025),
                "surapprentissage": ctrl("PASSE", 0.12, 0.30),
                "epoques": ctrl("PASSE", detail={"epoques": ep, "epoques_gagnantes": 1,
                                                 "minimum_d_epoques_gagnantes": 1}),
                "observations_independantes": ctrl("PASSE", 14, 9, detail={"minimum_a_782": 9}),
                "taux_face_au_point_mort": ctrl("PASSE", 51.3, 47.98, detail={"taux_pct": 73.3, "n_wilson": 14}),
                "borne_basse_du_gain": ctrl("PASSE", 380.0, 0)}}


OPS = [op("2025-06-%02d" % (2 + i), "2025-06-%02d" % (4 + i), n, valeur=("AAA", "BBB")[i % 2])
       for i, n in enumerate([900, -400, 650, 300, -250, 1200, 80, -600, 500, 700, 250, -100, 400, 950, 60])]


def hasard_de(mode, gains):
    """Un rendu d'étalon fabriqué d'un mode. ⑤ SORTIE — un dictionnaire."""
    g = sorted(float(x) for x in gains)
    return {"mode": mode, "n_tirages": len(g), "gains_des_tirages": g, "gain_median": g[len(g) // 2],
            "gain_95pct": g[int(0.95 * len(g))], "durees_observees": [1, 2, 2], "durees_nulles_rejouees_a_zero": 0}


def p_a_la_main(net, gains):
    """La part des tirages qui font au moins aussi bien, CALCULÉE ICI à la main (oracle). ⑤ SORTIE — un nombre."""
    return (1 + sum(1 for g in gains if g >= net)) / (1 + len(gains))


NET = math.fsum(o["net"] for o in OPS)                                  # 4 640 €
G_VALEUR = [NET - 3000 + 100 * i for i in range(40)]                    # 10 tirages font au moins aussi bien
G_JOUR = [NET - 5000 + 10 * i for i in range(40)]                       # aucun
G_REVENTE = [NET - 2000 + 100 * i for i in range(40)]                   # 20


def mesures_type():
    """Les mesures fabriquées. ⑤ SORTIE — un dictionnaire au format de `mesures_de_la_porte`."""
    return {"ops": copy.deepcopy(OPS),
            "hasard": [hasard_de("meme_type", G_JOUR), hasard_de("valeur", G_VALEUR), hasard_de("revente", G_REVENTE)],
            "declaration": {"raison": "Les vendeurs forcés d'une chute brutale cèdent sous la valeur ; on achète leur "
                                      "panique."},
            "periode": ("2025-06-01", "2025-12-31"), "mesures_externes": {}, "k_du_registre": 3}


import AFFICHER_LE_VERDICT as AV  # noqa: E402
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import MODULE_JUGEMENT as J  # noqa: E402


# ── UN CAS PAR LIGNE DE LA GRILLE ─────────────────────────────────────────────────────────────────────────────────
@cas("A1")
def a1():
    e, v, _c, _r = AV.afficher_la_raison(rendu_type(), mesures_type())
    ok("A1 AFF-1 la raison de la déclaration est recopiée telle quelle", e == "MONTRE" and v.startswith("Les vendeurs"),
       (e, v))
    e, v, _c, r = AV.afficher_la_raison(rendu_type(), dict(mesures_type(), declaration=None))
    ok("A1b AFF-1 déclaration non lue → INCONNU, avec sa raison", e == "INCONNU" and v is None and r, (e, r))


@cas("A2")
def a2():
    e, p, conf, _r = AV.afficher_le_temoin(rendu_type(), mesures_type())
    attendu = p_a_la_main(NET, G_VALEUR)
    ok("A2 AFF-2 l'action au hasard : p = (1 + 10) ÷ 41, calculé à la main", e == "MONTRE" and abs(p - attendu) < 1e-12
       and abs(attendu - 11 / 41) < 1e-12 and conf["tirages"] == 40, (e, p, attendu))
    e, v, conf, r = AV.afficher_l_avantage_du_moment(rendu_type(), mesures_type())
    ok("A2b AFF-2 p = 0,268 ≥ barre 0,025 : la phrase de la loi s'affiche, mot pour mot",
       e == "MONTRE" and v is True and r == "l'avantage vient du moment — à comparer au fonds indiciel", (e, v, r))
    m = mesures_type()
    m["hasard"][1] = hasard_de("valeur", G_JOUR)
    e, v, conf, r = AV.afficher_l_avantage_du_moment(rendu_type(), m)
    ok("A2c AFF-2 p = 1 ÷ 41 < 0,025 : la phrase ne s'affiche pas", e == "MONTRE" and v is False and r == "",
       (e, v, r, conf))


@cas("A3")
def a3():
    e, p, conf, _r = AV.afficher_la_revente_au_hasard(rendu_type(), mesures_type())
    ok("A3 AFF-3 la revente au hasard : p = (1 + 20) ÷ 41", e == "MONTRE" and abs(p - 21 / 41) < 1e-12, (e, p))
    # LE MODE « revente » D'etalon_hasard, sur une série fabriquée : achat à j, revente à j + d (oracle à la main)
    serie = [{"date": "2025-01-%02d" % (i + 1), "open": 100.0 + i, "high": 100.0 + i, "low": 100.0 + i,
              "close": 100.0 + i} for i in range(20)]
    ops = [op("2025-01-02", "2025-01-04", 1.0), op("2025-01-05", "2025-01-08", 1.0),
           op("2025-01-10", "2025-01-10", 1.0)]                               # durées 2, 3, 0
    appels = []

    def revendre(v, j, d):
        appels.append(d)
        return {"net": serie[min(j + d, 19)]["close"] - serie[j]["open"]}   # +d par construction
    h = J.etalon_hasard(ops, {"AAA": serie}, ["AAA"], 0.04, 0.025, 5, None, mode="revente", n_tirages=50,
                        revendre=revendre)
    ok("A3b le mode « revente » mesure les durées observées 0, 2, 3 (en lignes, sans calendrier)",
       h.get("durees_observees") == [0, 2, 3], h.get("durees_observees"))
    # lot V (A-1081 ③) : la durée 0 réellement observée est rejouée à 0, jamais portée à 1
    ok("A3c chaque tirage revend les TROIS mêmes achats à une durée tirée, 0 rejoué à 0 et compté",
       h["jouees_par_tirage_min"] == 3 and set(appels) == {0, 2, 3} and h["durees_nulles_rejouees_a_zero"] > 0
       and all(g in range(0, 10) for g in h["gains_des_tirages"]), (h["gains_des_tirages"][:5], set(appels)))
    try:
        J.etalon_hasard(ops, {"AAA": serie}, ["AAA"], 0.04, 0.025, 5, None, mode="revente", n_tirages=5)
        refuse = False
    except ValueError:
        refuse = True
    ok("A3d sans `revendre`, le mode « revente » refuse (R-708 : aucune seconde mécanique)", refuse)
    cal = ["2025-01-%02d" % i for i in (2, 3, 6, 7, 8)]          # le 4 et le 5 ne sont pas au calendrier
    ok("A3e durée au calendrier : 2025-01-03 → 2025-01-07 = 2 séances (le 6 et le 7)",
       J.duree_observee(op("2025-01-03", "2025-01-07", 0), serie, cal) == 2,
       J.duree_observee(op("2025-01-03", "2025-01-07", 0), serie, cal))


@cas("A4")
def a4():
    e, v, conf, _r = AV.afficher_le_taux_face_au_point_mort(rendu_type(), mesures_type())
    ok("A4 AFF-4 Wilson 51,3 % face au point mort 47,98 %, lus dans la grille", e == "MONTRE" and v == 51.3
       and conf["point_mort_pct"] == 47.98 and conf["taux_pct"] == 73.3, (e, v, conf))


@cas("A5")
def a5():
    e, v, _c, _r = AV.afficher_le_pire_cas_en_argent(rendu_type(), mesures_type())
    ok("A5 AFF-5 le pire cas en argent = la borne basse de la grille, 380 €", e == "MONTRE" and v == 380.0, (e, v))


@cas("A6")
def a6():
    # Attendu calculé à la main (06-12-2026), série PX1GR mensuelle du dépôt : achat clôture 2025-05 = 24 815,50,
    # vente clôture 2025-12 = 26 323,56 ; 100 000 × 26 323,56 / 24 815,50 = 106 077,09 € ; frais 150,00 + 0,15 % ×
    # 106 077,09 = 309,12 € ; gain 6 077,09 − 309,12 = 5 767,97 €. Stratégie : somme des 15 « net » d'OPS = 4 640 €.
    serie = AV.lire_px1gr_mensuel(RACINE)  # les DONNÉES viennent toujours de la racine, même code saboté
    e, v, _c, r = AV.afficher_l_achat_conservation(rendu_type(), mesures_type(), serie=serie, aujourd_hui="2026-12-06")
    ok("A6 AFF-6 MONTRE l'achat-conservation de PX1GR sur la période, frais compris (5 767,97 €) à côté de la "
       "stratégie (4 640 €)", e == "MONTRE" and v["gain_achat_conservation_eur"] == 5767.97
       and v["gain_strategie_eur"] == 4640.0 and v["mois_achat"] == "2025-05", (e, v, r))
    e, v, _c, r = AV.afficher_l_achat_conservation(rendu_type(), dict(mesures_type(), periode=("2026-06-01",
                                                   "2026-12-04")), aujourd_hui="2026-12-06")
    ok("A6b AFF-6 mois de fin non clos → INCONNU, jamais un chiffre", e == "INCONNU" and v is None and "pas clos" in r,
       (e, r))
    e, v, _c, r = AV.afficher_l_achat_conservation(rendu_type(), mesures_type(), serie={"2025-05": 1.0},
                                                   aujourd_hui="2026-12-06")
    ok("A6c AFF-6 mois absent de la série → INCONNU", e == "INCONNU" and v is None and "sans clôture" in r, (e, r))


@cas("A7")
def a7():
    e, v, _c, r = AV.afficher_les_reglages_voisins(rendu_type(), dict(mesures_type(), raisons_des_70={
        "carte_des_voisins": "fiche non marquée de moulinette"}))
    ok("A7 AFF-7 carte non reçue de la porte → INCONNU avec la raison de la porte (lot R3B)",
       e == "INCONNU" and v is None and "non marquée" in r, (e, v, r))
    m = dict(mesures_type(), carte_des_voisins={"attendus": 26, "trouves": 26, "gagnants_70": 25})
    e, v, _c, _r = AV.afficher_les_reglages_voisins(rendu_type(), m)
    ok("A7b la carte reçue est montrée telle quelle (sans seuil)", e == "MONTRE" and v["gagnants_70"] == 25, (e, v))


@cas("A8")
def a8():
    e, v, conf, _r = AV.afficher_le_gain_moyen(rendu_type(), mesures_type())
    bb = J.borne_basse_gain(OPS)
    ok("A8 AFF-8 gain moyen = 4 640 ÷ 15 et sa fourchette par `borne_basse_gain`", e == "MONTRE"
       and abs(v - 4640 / 15) < 1e-9 and conf["borne_basse_5pct"] == bb["borne_basse_5pct"]
       and conf["borne_haute_95pct"] == bb["borne_haute_95pct"], (e, v, conf))
    e, v, conf, _r = AV.afficher_la_probabilite_de_gain(rendu_type(), mesures_type())
    ok("A8b AFF-8 probabilité de gain 73,3 % et sa borne de Wilson 51,3 %, lues dans la grille",
       e == "MONTRE" and v == 73.3 and conf["wilson_bas_pct"] == 51.3, (e, v, conf))


@cas("A9")
def a9():
    e, v, _c, _r = AV.afficher_les_types_de_marche(rendu_type(), mesures_type())
    ok("A9 AFF-9 résultat par type (deux types), colonne « pertes plus fréquentes qu'ailleurs » (A-1255) et PBO 0,12", e == "MONTRE" and v["pbo"] == 0.12
       and [t["type_de_marche"] for t in v["par_type"]] == ["HAUSSE_CALME", "HAUSSE_AGITEE"]
       and v["par_type"][1]["p_perdante"] == 0.4
       # A-1255 : la colonne « pertes plus fréquentes qu'ailleurs » est montrée, avec son intitulé
       and v["par_type"][0]["p_pertes_plus_frequentes"] == 0.62 and v["par_type"][1]["alerte_pertes_plus_frequentes"] == ""
       and v["intitules"]["p_pertes_plus_frequentes"] == "pertes plus fréquentes qu'ailleurs", (e, v))


@cas("A10")
def a10():
    import MESURER_LES_INDICATEURS as MI
    e, v, _c, r = AV.afficher_sortino_et_calmar(rendu_type(), mesures_type())
    attendu = MI.mesurer_les_indicateurs(OPS, C.JETONS_ILLIMITES, ("2025-06-01", "2025-12-31"),
                                         os.path.dirname(CODE))
    ok("A10 AFF-10 Sortino et Calmar = ceux de MESURER_LES_INDICATEURS (R-708)", e == "MONTRE"
       and v["sortino"] == attendu["sortino"] and v["calmar"] == attendu["calmar"] and v["sortino"] is not None
       and abs(v["sortino"] - MI.sortino([o["net"] for o in OPS])) < 1e-12, (e, v, r))


@cas("A11")
def a11():
    e, v, conf, _r = AV.afficher_les_operations_necessaires(rendu_type(), mesures_type())
    ok("A11 AFF-11 opérations nécessaires = minimum d'A-782 du contrôle ④ (9), à côté des 14 observations",
       e == "MONTRE" and v == 9 and conf["observations_independantes"] == 14, (e, v, conf))


@cas("A12")
def a12():
    e, v, _c, r = AV.afficher_l_origine_du_gain(rendu_type(), mesures_type())
    # LOT DES MANQUES DU JUGE (05-12-2026) : le côté 70 % est branché (relu du fichier de résultats de la moulinette) ;
    # ABSENT des mesures, il rend INCONNU et le dit — l'état NON_BRANCHE ne s'emploie plus (épreuve M6 du lot)
    ok("A12 AFF-ORIGINE-DU-GAIN : jour, action, revente sur les 30 % ; côté 70 % absent → INCONNU et dit",
       e == "INCONNU" and v["70"] is None and abs(v["30"]["jour"] - 1 / 41) < 1e-12
       and abs(v["30"]["action"] - 11 / 41) < 1e-12 and abs(v["30"]["revente"] - 21 / 41) < 1e-12 and "70" in r,
       (e, v, r))


@cas("A13")
def a13():
    e, v, _c, _r = AV.afficher_les_deux_probabilites(rendu_type(), mesures_type())
    ok("A13 AFF-DEUX-PROBABILITES : 0,004 (gain dû au hasard) et 0,12 (surapprentissage)",
       e == "MONTRE" and v == {"gain_du_au_hasard": 0.004, "surapprentissage": 0.12}, (e, v))


@cas("A14")
def a14():
    e, v, _c, r = AV.afficher_les_retires_par_la_purge(rendu_type(), mesures_type())
    ok("A14 AFF-RETIRES-PAR-LA-PURGE : nombre non reçu de la porte → INCONNU, dit (lot R3B)", e == "INCONNU"
       and v is None and "porte" in r, (e, r))
    cal = ["2025-01-%02d" % i for i in range(1, 31)]
    c = J.coupure_70_30([], cal, horizon=5, frontiere="2025-01-25")
    ok("A14b `coupure_70_30` rend TOUJOURS le nombre purgé (0 sans opération, horizon chiffré)",
       c.get("n_purgees") == 0, c)
    e, v, conf, _r = AV.afficher_les_retires_par_la_purge(rendu_type(), dict(mesures_type(), purge=c))
    ok("A14c le nombre reçu de la coupure est montré tel quel", e == "MONTRE" and v == 0
       and conf["embargo_seances"] == c["embargo_seances"], (e, v, conf))


@cas("A15")
def a15():
    e, v, _c, _r = AV.afficher_les_jours_par_type(rendu_type(), mesures_type())
    ok("A15 AFF-JOURS-PAR-TYPE : 139 et 15 séances, 12 et 3 opérations, lus dans le contrôle ⑦",
       e == "MONTRE" and [(t["n_seances"], t["n_operations"]) for t in v] == [(139, 12), (15, 3)], (e, v))


# ── LES PROPRIÉTÉS ────────────────────────────────────────────────────────────────────────────────────────────────
@cas("P1")
def p1():
    ok("P1 la table des afficheurs porte EXACTEMENT les clés du contrat AFFICHAGES_DU_VERDICT",
       set(AV.AFFICHEURS) == set(C.AFFICHAGES_DU_VERDICT),
       sorted(set(AV.AFFICHEURS) ^ set(C.AFFICHAGES_DU_VERDICT)))
    with open(os.path.join(RACINE, "donnees", "GRILLE_R505_V2.csv"), encoding="utf-8") as f:
        lignes = [l for l in csv.DictReader(f, delimiter=";")]
    a_couvrir = {l["identifiant"] for l in lignes if l["identifiant"].startswith("AFF-")
                 and l["etat"] == "DÉCIDÉ_NON_BRANCHÉ"}
    couvertes = {ligne for ligne, _f in AV.AFFICHEURS.values()}
    ok("P1b chaque ligne AFF-* non branchée de la grille a au moins un afficheur", a_couvrir <= couvertes,
       sorted(a_couvrir - couvertes))


@cas("P2")
def p2():
    r0, m0 = rendu_type(), mesures_type()
    r, m = copy.deepcopy(r0), copy.deepcopy(m0)
    vieux = dict(AV.AFFICHEURS)

    def mechant(rendu, mesures):
        rendu["verdict"] = "RÉFUTÉE"
        rendu["controles"].clear()
        mesures["ops"].clear()
        raise RuntimeError("panne d'afficheur")
    try:
        AV.AFFICHEURS["raison"] = ("AFF-1", mechant)
        a = AV.afficher_le_verdict(r, m)
    finally:
        AV.AFFICHEURS.clear()
        AV.AFFICHEURS.update(vieux)
    ok("P2 un afficheur qui modifie et lève ne touche NI le rendu NI les mesures", r == r0 and m == m0)
    ok("P2b sa panne devient INCONNU, dite, et les autres affichages sortent", a["raison"]["etat"] == "INCONNU"
       and "panne" in a["raison"]["raison"] and a["temoin"]["etat"] == "MONTRE", a["raison"])
    ok("P2c chaque affichage porte exactement les champs AFFICHAGE_DU_VERDICT, avec un état admis",
       all(list(x) == C.AFFICHAGE_DU_VERDICT and x["etat"] in C.ETATS_D_UN_AFFICHAGE for x in a.values()))


SCRIPT_DE_LA_PORTE = r'''
import sys
sys.path.insert(0, sys.argv[1])
import JUGER_UNE_FICHE as JF, AFFICHER_LE_VERDICT as AV, MODULE_JUGEMENT as J
FIXE = %r
J.grille_de_validation = lambda table, **e: __import__("copy").deepcopy(FIXE)
if sys.argv[2] == "sans":
    AV.afficher_le_verdict = lambda r, m: {}
etat = {"table": {}, "lu": {"k_du_registre": 3}, "decl": {"raison": "x"}}
r = JF._rendre(etat, %r)
print(repr({k: v for k, v in r.items() if k != "affichages"}))
sys.exit(0 if r["verdict"].startswith("Valid") else 3)
'''


@cas("P3")
def p3():
    fixe = rendu_type()
    entrees = {"ops": OPS, "hasard": mesures_type()["hasard"]}
    sorties = {}
    with tempfile.TemporaryDirectory() as d:
        chemin = os.path.join(d, "porte.py")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(SCRIPT_DE_LA_PORTE % (fixe, entrees))
        for mode in ("avec", "sans"):
            p = subprocess.run([sys.executable, "-B", chemin, CODE, mode], capture_output=True, text=True, timeout=120)
            sorties[mode] = (p.returncode, p.stdout.strip(), p.stderr.strip()[-300:])
    ok("P3 LA PORTE (`JUGER_UNE_FICHE._rendre`), avec ou sans affichage : même verdict, même rendu, même code de "
       "sortie", sorties["avec"][:2] == sorties["sans"][:2] and sorties["avec"][0] == 3
       and "NON TRANCHÉE" in sorties["avec"][1], sorties)


@cas("P4")
def p4():
    vrai = {"etat": "MONTRE", "valeur": 1, "confiance": None, "raison": ""}
    faux = dict(vrai, etat="PASSE")
    e_vrai = [x for x in C._ecarts_d_un_verdict("v", {"affichages": {"temoin": vrai}}) if "ETATS_D_UN_AFFICHAGE" in x]
    e_faux = [x for x in C._ecarts_d_un_verdict("v", {"affichages": {"temoin": faux}}) if "ETATS_D_UN_AFFICHAGE" in x]
    ok("P4 le contrat refuse un état d'affichage hors ETATS_D_UN_AFFICHAGE (« PASSE »), admet « MONTRE »",
       not e_vrai and len(e_faux) == 1, (e_vrai, e_faux))


@cas("P5")
def p5():
    import JUGER_UNE_FICHE as JF
    import COMMUN
    appels, entrees = [], []
    vieux = (JF.J.etalon_hasard, JF.QJ.decoupage_par_defaut, JF.JS.jouer_une_entree)
    try:
        JF.QJ.decoupage_par_defaut = lambda racine: None
        # une opération du juge porte toujours `net_glissement_paye` ; la revente rend le gain JUGÉ (réunion 2, A-1068 (c))
        JF.JS.jouer_une_entree = lambda *a: entrees.append(a) or {"net": 0.0, "net_glissement_paye": -5.0}
        revendues = []

        def etalon(*a, **k):
            appels.append(k["mode"])
            if k["mode"] == "revente":
                revendues.append(k["revendre"]("AAA", 3, 2))
            return {"mode": k["mode"]}
        JF.J.etalon_hasard = etalon
        jeu = {"ops": OPS, "cours": {"AAA": []}, "lecture": {"seances": ["2025-01-02"]}, "mod_pos": None,
               "tp": 0.04, "sl": 0.025, "h": 5, "univ": ["AAA"], "periode": None, "recu": None}
        JF._hasard(RACINE, jeu, 0.05)
    finally:
        JF.J.etalon_hasard, JF.QJ.decoupage_par_defaut, JF.JS.jouer_une_entree = vieux
    a = entrees[0] if entrees else ()
    ok("P5 la porte joue « revente » et la revend par la SEULE mécanique, sans objectif (∞) ni stop (STOP_AUCUN), "
       "à la durée tirée", "revente" in appels and len(a) > 6 and a[3] == float("inf") and a[4] is COMMUN.STOP_AUCUN
       and a[5] == 2 and [r.get("net") for r in revendues] == [-5.0], (appels, a[:6], revendues))


# ── LA VRAIE LIGNE (R-732) ────────────────────────────────────────────────────────────────────────────────────────
@cas("R1")
def r1():
    with open(os.path.join(RACINE, "donnees", "claude_journal_trades.csv"), encoding="utf-8") as f:
        lignes = list(csv.DictReader(f))
    bv = next(l for l in lignes if l["valeur"] == "BUREAU_VERITAS" and l["date_entree"] == "2026-07-27")
    urw = next(l for l in lignes if l["valeur"] == "UNIBAIL_RODAMCO" and l["date_entree"] == "2026-08-21")
    ops = [op(l["date_entree"], l["date_sortie"], l["pnl_net_eur"], l["valeur"], l["motif_sortie"]) for l in (bv, urw)]
    e, v, _c, _r = AV.afficher_le_gain_moyen(rendu_type(), {"ops": ops})
    ok("R1 vraies lignes du journal (Bureau Veritas +6 884,75 €, Unibail −2 796,25 €) : gain moyen 2 044,25 €",
       e == "MONTRE" and abs(v - 2044.25) < 1e-9, (e, v))
    jours = ["2026-07-%02d" % d for d in (24, 27, 28, 29, 30, 31)]       # jours ouvrés, aucun férié ces jours-là
    ok("R1b la vraie opération de Bureau Veritas, achetée le 27-07 et vendue le 29-07, a duré 2 séances",
       J.duree_observee(ops[0], [], jours) == 2, J.duree_observee(ops[0], [], jours))


# ── LES SABOTAGES (R-731) : remplacement unique dans une copie de programmes/ ; le cas visé doit rougir ──────────────
SABOTAGES = [
    ("S01_raison_lue_ailleurs", "AFFICHER_LE_VERDICT.py", 'texte = str(decl.get("raison") or "").strip()',
     'texte = str(decl.get("hypothese") or "").strip()', "A1"),
    ("S02_temoin_lit_le_jour", "AFFICHER_LE_VERDICT.py", 'p, n, r, h = _p_du_mode(mesures, "valeur")\n    if p is None:\n'
     '        return INCONNU, None, None, r\n    return MONTRE, p, {"tirages": n, "gain_strategie_eur"',
     'p, n, r, h = _p_du_mode(mesures, "meme_type")\n    if p is None:\n        return INCONNU, None, None, r\n'
     '    return MONTRE, p, {"tirages": n, "gain_strategie_eur"', "A2"),
    ("S03_phrase_inversee", "AFFICHER_LE_VERDICT.py", "montre = p >= seuil", "montre = p < seuil", "A2b"),
    ("S04_duree_fixe", "MODULE_JUGEMENT.py", "d = durees[r.randrange(len(durees))]", "d = durees[-1]", "A3c"),
    ("S05_duree_decalee", "MODULE_JUGEMENT.py", "        return k - i\n", "        return k - i + 1\n", "A3e"),
    ("S06_taux_lu_ailleurs", "AFFICHER_LE_VERDICT.py",
     'c = _controle(rendu, "taux_face_au_point_mort")\n    if c.get("valeur") is None:',
     'c = _controle(rendu, "borne_basse_du_gain")\n    if c.get("valeur") is None:', "A4"),
    ("S07_pire_cas_lu_ailleurs", "AFFICHER_LE_VERDICT.py", 'c = _controle(rendu, "borne_basse_du_gain")',
     'c = _controle(rendu, "gain_bat_zero")', "A5"),
    ("S08_achat_conservation_invente", "AFFICHER_LE_VERDICT.py", '    return MONTRE, comparaison, None, ""',
     '    return MONTRE, dict(comparaison, gain_achat_conservation_eur=0.0), None, ""', "A6"),
    ("S09_voisins_carte_jetee", "AFFICHER_LE_VERDICT.py", '    return MONTRE, carte, None, ""',
     '    return MONTRE, None, None, ""', "A7"),
    ("S10_gain_moyen_faux", "AFFICHER_LE_VERDICT.py", 'moyenne = math.fsum(o["net"] for o in ops) / len(ops)',
     'moyenne = math.fsum(o["net"] for o in ops) / (len(ops) + 1)', "A8"),
    ("S11_types_sans_p_perdante", "AFFICHER_LE_VERDICT.py",
     '("type_de_marche", "gain_moyen_eur", "p_perdante", "gagnante", "note")',
     '("type_de_marche", "gain_moyen_eur", "gagnante", "note")', "A9"),
    # A-1255 (04-12-2026, 20h14) : l'afficheur perd la colonne « pertes plus fréquentes qu'ailleurs »
    ("S11b_types_sans_colonne_du_signe", "AFFICHER_LE_VERDICT.py",
     '"note") + C.COLONNES_DES_PERTES_PLUS_FREQUENTES', '"note")', "A9"),
    ("S12_sortino_remplace", "AFFICHER_LE_VERDICT.py", '{"sortino": m.get("sortino"), "calmar": m.get("calmar")}',
     '{"sortino": m.get("kelly"), "calmar": m.get("calmar")}', "A10"),
    ("S13_minimum_perdu", "AFFICHER_LE_VERDICT.py", 'n = d.get("minimum_a_782", c.get("seuil"))',
     'n = c.get("valeur")', "A11"),
    # lot des manques du juge (05-12-2026) : la boucle des trois modes de l'afficheur, recalée, même sens
    ("S14_origine_sans_revente", "AFFICHER_LE_VERDICT.py", '("revente", "revente")):', '("revente", "valeur")):',
     "A12"),
    ("S15_deux_probas_echangees", "AFFICHER_LE_VERDICT.py",
     'g, s = _controle(rendu, "gain_bat_zero"), _controle(rendu, "surapprentissage")',
     's, g = _controle(rendu, "gain_bat_zero"), _controle(rendu, "surapprentissage")', "A13"),
    ("S16_purge_muette_sans_operation", "MODULE_JUGEMENT.py",
     '"embargo_seances": embargo_seances, "n_purgees": 0}', '"embargo_seances": embargo_seances}', "A14b"),
    ("S17_jours_sans_seances", "AFFICHER_LE_VERDICT.py",
     '("type_de_marche", "n_seances", "n_operations", "observations_retenues")',
     '("type_de_marche", "n_operations", "observations_retenues")', "A15"),
    ("S18_table_amputee", "AFFICHER_LE_VERDICT.py", '    "jours_par_type": ("AFF-JOURS-PAR-TYPE", afficher_les_jours_par_type),\n',
     '', "P1"),
    ("S19_sans_copie", "AFFICHER_LE_VERDICT.py", "r, m = copy.deepcopy(rendu), copy.deepcopy(mesures or {})",
     "r, m = rendu, (mesures or {})", "P2"),
    ("S19b_copie_partagee", "AFFICHER_LE_VERDICT.py",
     "        r, m = copy.deepcopy(rendu), copy.deepcopy(mesures or {})\n",
     "        r = copy.deepcopy(rendu)\n        m = _m = (_m if cle != C.AFFICHAGES_DU_VERDICT[0] else "
     "copy.deepcopy(mesures or {}))\n", "P2b"),
    ("S20_panne_qui_leve", "AFFICHER_LE_VERDICT.py", "except Exception as e:  # noqa: BLE001 — un affichage",
     "except ZeroDivisionError as e:  # noqa: BLE001 — un affichage", "P2"),   # P2 lève : « n'a pas pu tourner »
    ("S21_l_affichage_decide", "JUGER_UNE_FICHE.py",
     '    r["affichages"] = AV.afficher_le_verdict(r, AV.mesures_de_la_porte(etat, entrees))\n',
     '    r["affichages"] = AV.afficher_le_verdict(r, AV.mesures_de_la_porte(etat, entrees))\n'
     '    if r["affichages"]:\n        r["verdict"] = "RÉFUTÉE"\n', "P3"),
    ("S22_etat_non_controle", "CONTRATS_DES_FICHIERS.py",
     'if isinstance(a, dict) and a.get("etat") not in ETATS_D_UN_AFFICHAGE:', "if False:", "P4"),
    # LOT DES MANQUES DU JUGE (05-12-2026) : la revente vit dans `MODULE_CONTROLE_2_DU_HASARD.mecanique_de_la_revente`
    # (écrite une fois pour la porte et la moulinette, R-708) ; S23 et S23b y sont recalés, même sens
    ("S23_revente_avec_objectif", "MODULE_CONTROLE_2_DU_HASARD.py",
     'juge.jouer_une_entree(v, cours[v], j, float("inf"), COMMUN.STOP_AUCUN, d, mod_pos, lecture, None, recu,\n',
     'juge.jouer_une_entree(v, cours[v], j, 0.04, 0.025, d, mod_pos, lecture, None, recu,\n', "P5"),
    ("S24_revente_non_jouee", "JUGER_UNE_FICHE.py", 'MODES_DU_HASARD = ("meme_type", "valeur", "revente")',
     'MODES_DU_HASARD = ("meme_type", "valeur")', "P5"),
    # réunion 2 : la revente au hasard payée hors glissement alors que la stratégie le paie (A-1068 (c), R-708)
    ("S23b_revente_hors_glissement", "MODULE_CONTROLE_2_DU_HASARD.py",
     "        return J.operation_au_gain_juge(\n            juge.jouer_une_entree(v, cours[v], j, float(",
     "        return (\n            juge.jouer_une_entree(v, cours[v], j, float(", "P5"),
]


def saboter(nom):
    """Joue UN sabotage sur une copie de programmes/ ; rend (mord, détail).
    ① RÔLE — R-731 · ② `main` · ③ le nom · ④ le texte remplacé existe UNE fois, sinon le sabotage est faux (rend
    False) · ⑤ DEUX valeurs [rend: 2] · ⑥ copier, remplacer, relancer ce programme sur la copie (`--code=`), lire si
    le cas visé est en ÉCHEC · ⑦ — · ⑧ un sabotage qui ne mord pas dit une épreuve décorative · ⑨ — · ⑩ écrit dans un
    dossier temporaire, supprimé · ⑪ sous-processus borné à 120 s [sort: non]"""
    _n, fichier, avant, apres, vise = next(s for s in SABOTAGES if s[0] == nom)
    with tempfile.TemporaryDirectory() as d:
        copie = os.path.join(d, "programmes")
        shutil.copytree(CODE, copie, ignore=shutil.ignore_patterns("__pycache__"))
        chemin = os.path.join(copie, fichier)
        with open(chemin, encoding="utf-8") as f:
            t = f.read()
        if t.count(avant) != 1:
            return False, "texte à saboter trouvé %d fois dans %s" % (t.count(avant), fichier)
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(t.replace(avant, apres))
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), RACINE, "--code=" + copie],
                           capture_output=True, text=True, timeout=120)
    rouges = [l for l in p.stdout.splitlines() if l.startswith("ÉCHEC  ")]
    mord = any(l.split()[1] == vise for l in rouges) and p.returncode != 0
    return mord, "code %d ; rouges : %s" % (p.returncode, [l.split()[1] for l in rouges])


def main():
    """Joue les cas, ou les sabotages. ⑤ UN code de sortie [rend: 1] · ⑪ rend la main [sort: non]"""
    sab = next((o.split("=", 1)[1] for o in OPTIONS if o.startswith("--sabotage=")), None)
    if sab:
        noms = [s[0] for s in SABOTAGES] if sab == "tous" else [sab]
        muets = []
        for nom in noms:
            mord, detail = saboter(nom)
            print(("MORD   " if mord else "MUET   ") + nom + "  — " + detail)
            if not mord:
                muets.append(nom)
        print("SABOTAGES : %d, muets : %s" % (len(noms), muets or "aucun"))
        return 0 if not muets else 1
    tous = (a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, p1, p2, p3, p4, p5, r1)
    if sys.argv[1:2] == ["--un-cas"]:
        # le cas seul, dans ce processus : 0 vert, 1 rouge (un ÉCHEC, ou une exception rendue en ÉCHEC par `cas`),
        # 2 cas inconnu ou arguments faux
        f = {g.__name__.upper(): g for g in tous}.get(UN_CAS)
        if f is None:
            print("UN CAS : cas inconnu ou arguments faux : %s" % sys.argv[2:])
            return 2
        f()
        return 0 if not ECHECS else 1
    for f in tous:
        f()
    print("ÉCHECS : %d" % len(ECHECS))
    return 0 if not ECHECS else 1


if __name__ == "__main__":
    sys.exit(main())
