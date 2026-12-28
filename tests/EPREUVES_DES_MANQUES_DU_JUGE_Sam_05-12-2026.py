#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DES MANQUES DU JUGE — Sam 05-12-2026 (Paris), lot des manques du juge (A-1347). SIMULATION UNIQUEMENT :
des opérations fabriquées, un monde fictif du banc et sept trades réels du journal des trades simulés ; aucun ordre
réel.

LE SENS EN TÊTE — Le juge refuse tout verdict tant que des critères décidés de la grille R-505 v2 ne sont pas branchés
(garde-fou A-1067). Ce lot en branche trois, tous des AFFICHAGES qui ne décident rien :
  · E4-4 et E5-4 (A-1071, A-1103 : « le nombre de séances qu'il faudrait pour voir le gain mesuré sur les 70 % […] est
    calculé et AFFICHÉ ») : la moulinette mesure la taille d'effet sur la courbe du compte des 70 %
    (`JOUER_LES_VERSIONS.effet_des_70`, `MODULE_COURBE_DU_COMPTE.effet_de_la_courbe`), l'écrit au fichier de résultats
    (`CONTRATS_DES_FICHIERS.cases_de_l_effet_70`), la porte la relit (`effet_70_de_la_ligne`,
    `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`) et l'afficheur fait le nombre de séances avec la barre du
    contrôle 1 (`AFFICHER_LE_VERDICT.afficher_assez_de_donnees`, `assez_de_donnees_de_l_effet`) ;
  · AFF-ORIGINE-DU-GAIN (A-1081 : jour, action, revente au hasard « joués DES DEUX CÔTÉS de la coupure ») : la
    moulinette tire l'action et la revente au hasard sur les 70 % (`JOUER_LES_VERSIONS.origine_du_gain_70`, la revente
    par `MODULE_CONTROLE_2_DU_HASARD.mecanique_de_la_revente`, écrite une fois pour la porte et elle), le jour étant
    p_hasard_70 (E4-2) ; l'afficheur montre les deux côtés.

USAGE : python3 -I tests/EPREUVES_DES_MANQUES_DU_JUGE_Sam_05-12-2026.py <racine> [--saboter]
        python3 -I tests/EPREUVES_DES_MANQUES_DU_JUGE_Sam_05-12-2026.py --un-cas CAS <racine>
CODE : 0 si tout est vert (et, avec --saboter, si chaque sabotage fait rougir au moins une épreuve) ; 1 sinon ; 2 si
l'épreuve n'a pas pu tourner (R-734) ou arguments faux.

① RÔLE — Éprouver les cas M1 à M9 (un par propriété), et avec --saboter, poser chaque sabotage dans une COPIE de
  programmes/, rejouer toutes les épreuves dans un processus neuf, exiger au moins un rouge.
② CONTEXTE D'APPEL — À la main (local, moins de deux minutes) ; le prouveur des lignes par `--un-cas`.
③ ENTRÉE — argv : la racine (le dépôt) ; `--saboter` ; ou `--un-cas CAS RACINE` ; `--code=DOSSIER` (interne : le code
  saboté, les données restent celles de la racine).
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/, donnees/claude_journal_trades.csv, donnees/cours_maitre.csv, le
  calendrier de la bourse, donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv ; numpy (banc).
⑤ SORTIE — UN code de sortie ; une ligne VERT/ROUGE par épreuve, une ligne MORD/MUET par sabotage, une ligne BILAN.
  [rend: 1]
⑥ TRAITEMENT — M1 contrat écrit/relu ; M2 deux chemins de l'analyse de puissance et un oracle écrit ici ; M3 effet des
  70 % ; M4 origine du gain des 70 % ; M5 la revente unique ; M6 les deux afficheurs ; M7 vraies lignes du journal ;
  M8 le pont de la porte ; M9 le branchement dans la moulinette et la porte.
⑦ UNITÉ — Gains en euros ; Sharpe par séance ; séances ; p sans unité.
⑧ POURQUOI — R-731 (épreuves et sabotages), R-732 (un cas d'une vraie ligne : M7), R-734 (une épreuve qui n'a pas tourné
  ne rend jamais 0). Aucune durée ni chemin temporaire n'est imprimé : la sortie se reproduit à l'identique.
⑨ CE QUI CLOCHE — ① La moulinette entière n'est pas jouée ici (calibrage par le juge, 20 ans de cours) : M9 éprouve
  son branchement par l'arbre syntaxique, M3 et M4 ses deux fonctions sur un monde fictif ; le jeu de bout en bout est
  celui des épreuves longues (lot M, répétition générale). ② M4 ne prouve pas que 199 tirages suffisent : c'est un
  CHOIX TECHNIQUE écrit dans `origine_du_gain_70` ⑧. ③ Le côté 70 % n'est pas joué sur de vraies données (les lignes
  du journal ne portent pas `net_glissement_paye`).
⑩ EFFET — Écrit et efface des dossiers temporaires (sabotages).
⑪ TERMINAISON — Rend la main ; chaque sous-processus de sabotage est borné à 300 s.
  [sort: oui]
"""
import ast
import copy
import csv
import io
import math
import os
import shutil
import subprocess
import sys
import tempfile
from statistics import NormalDist

UN_CAS = sys.argv[2] if sys.argv[1:2] == ["--un-cas"] and len(sys.argv) == 4 else None
ARGS = [sys.argv[3]] if UN_CAS else [a for a in sys.argv[1:] if not a.startswith("--")]
OPTIONS = [] if UN_CAS else [a for a in sys.argv[1:] if a.startswith("--")]
RACINE = os.path.abspath(ARGS[0]) if ARGS else None
CODE = next((o.split("=", 1)[1] for o in OPTIONS if o.startswith("--code=")),
            os.path.join(RACINE, "programmes") if RACINE else None)
if CODE:
    sys.path.insert(0, CODE)

ECHECS = []


def ok(nom, cond, detail=""):
    """Note une épreuve. ①une ligne VERT/ROUGE ②les cas ③nom, condition, détail ④— ⑤aucune ⑥ajoute aux échecs si faux
    ⑦— ⑧trace ⑨— ⑩écrit à l'écran ⑪rend la main. [rend: 0] [sort: non]"""
    print(("VERT  " if cond else "ROUGE ") + nom + ("" if cond else "  ← %s" % (detail,)))
    if not cond:
        ECHECS.append(nom)


def cas(nom):
    """Décorateur : un cas qui lève est un ROUGE nommé (R-734). ①envelopper ②les cas ③nom ④— ⑤la fonction ⑥try
    ⑦— ⑧jamais un silence ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    def enveloppe(f):
        """①envelopper ②cas ③f ④— ⑤g ⑥— ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
        def g():
            """①jouer le cas ②main ③— ④— ⑤aucune ⑥f() ⑦— ⑧— ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
            try:
                f()
            except Exception as e:  # noqa: BLE001
                ok(nom + " (n'a pas pu tourner)", False, "%s: %s" % (type(e).__name__, str(e)[:200]))
        g.__name__ = f.__name__
        return g
    return enveloppe


def _ligne_csv(cases):
    """Écrit une ligne au format RESULTATS_DES_VERSIONS et la relit, comme le fichier assemblé. ①aller-retour ②M1, M7,
    M8 ③{colonne : valeur} ④colonnes du contrat ⑤un dictionnaire {colonne : texte} ⑥DictWriter puis DictReader
    ⑦— ⑧l'écrivain et le lecteur confrontés au contrat ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    import CONTRATS_DES_FICHIERS as C
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=list(C.RESULTATS_DES_VERSIONS))
    w.writeheader()
    w.writerow(dict({c: "" for c in C.RESULTATS_DES_VERSIONS}, **cases))
    return next(csv.DictReader(io.StringIO(s.getvalue())))


def _monde():
    """Un monde fictif du banc, une version jouée par la vraie mécanique du juge. ①fabriquer ②M3, M4 ③— ④numpy
    ⑤un dictionnaire ⑥900 séances, 6 valeurs, 40 signaux par valeur ; frontière ; cours coupés 30 séances avant ;
    période jouée jusqu'à 60 séances avant ⑦euros ⑧les opérations ont toutes les cases du juge ⑨— ⑩— ⑪rend.
    [rend: 1] [sort: non]"""
    import BANC_DES_STRATEGIES_SIMULEES as B
    MB = B._charger(os.path.dirname(CODE))
    J, JS, MP = MB["J"], MB["JS"], MB["MP"]
    monde = B.fabriquer_le_monde(7, 0.06, n_seances=900, n_valeurs=6)
    sig = B.fabriquer_les_signaux(monde, 8, 0.3, signaux_par_valeur=40)
    dates, cours = monde["dates"], monde["cours"]
    fr = J.frontiere_de_la_fiche({}, dates, None)
    tp, sl, h = 0.04, 0.03, 10
    ops = []
    for (v, j) in sig["A"]:
        if JS.achat_admis(v, cours[v], j, None):
            o = JS.jouer_une_entree(v, cours[v], j, tp, sl, h, MP, None, None, seances=dates)
            if o is not None:
                ops.append(dict(o, valeur=v, date_signal=dates[j - 1]))
    i_f = dates.index(fr)
    derniere = dates[i_f - 30]
    coupes = {v: [b for b in s_ if b["date"] <= derniere] for v, s_ in cours.items()}
    return {"J": J, "JS": JS, "MP": MP, "dates": dates, "cours": cours, "coupes": coupes, "fr": fr, "tp": tp,
            "sl": sl, "h": h, "derniere": derniere, "per": (dates[0], dates[i_f - 60]),
            "ops": [o for o in ops if o["date_sortie"] <= derniere], "ops_30": [o for o in ops if o["date_entree"] > fr]}


# ── M1 — LE CONTRAT : l'écrivain et le lecteur, confrontés à RESULTATS_DES_VERSIONS ─────────────────────────────────────
@cas("M1")
def m1():
    import CONTRATS_DES_FICHIERS as C
    import MODULE_COURBE_DU_COMPTE as CC
    effet = {"mode": CC.AU_COURS, "sharpe_par_seance": 0.1 / 3, "asymetrie": -math.pi / 7, "aplatissement": math.e + 1,
             "n_seances": 4321}
    relu, r = C.effet_70_de_la_ligne(_ligne_csv(C.cases_de_l_effet_70(effet, "")))
    ok("M1a effet des 70 % écrit puis relu par le contrat : le même, au bit près, mode au cours", relu == effet and r == "",
       (relu, r))
    vide, rv = C.effet_70_de_la_ligne(_ligne_csv(C.cases_de_l_effet_70(None, "aucune opération sur les 70 %")))
    ok("M1b effet non mesuré : relu None, la raison de la moulinette dite", vide is None and "aucune opération" in rv,
       (vide, rv))
    ancien, ra = C.effet_70_de_la_ligne({"id_version": "X"})
    ok("M1c ligne d'avant le lot (sans les colonnes) : None et la raison", ancien is None and "avant le lot" in ra, ra)
    cases = dict(C.cases_de_l_origine_du_gain_70(0.125, 199, 0.75, 199, ""), **{C.COLONNE_P_HASARD_70: "0.03"})
    o, ro = C.origine_du_gain_70_de_la_ligne(_ligne_csv(cases))
    ok("M1d origine du gain des 70 % : jour = p_hasard_70, action et revente relues à leur place",
       o == {"jour": 0.03, "action": 0.125, "revente": 0.75} and ro == "", (o, ro))
    cases2 = dict(C.cases_de_l_origine_du_gain_70(None, None, 0.5, 199, "action : étalon de hasard sans tirages"),
                  **{C.COLONNE_P_HASARD_70: "", C.COLONNE_RAISON_E4_2_70: "hasard : aucune opération sur les 70 %"})
    o2, ro2 = C.origine_du_gain_70_de_la_ligne(_ligne_csv(cases2))
    ok("M1e un p manquant se dit (jour et action), la revente reste", o2["jour"] is None and o2["action"] is None
       and o2["revente"] == 0.5 and "jour" in ro2 and "action" in ro2, (o2, ro2))
    nouvelles = (list(C.COLONNES_DE_L_EFFET_70.values()) + [C.COLONNE_RAISON_EFFET_70, C.COLONNE_P_ACTION_AU_HASARD_70,
                 C.COLONNE_TIRAGES_ACTION_AU_HASARD_70, C.COLONNE_P_REVENTE_AU_HASARD_70,
                 C.COLONNE_TIRAGES_REVENTE_AU_HASARD_70, C.COLONNE_RAISON_ORIGINE_DU_GAIN_70])
    tri = open(os.path.join(CODE, "TRIER_LES_VARIANTES.py"), encoding="utf-8").read()
    lus = [c for c in nouvelles if c in tri] + [n for n in ("COLONNES_DE_L_EFFET_70", "COLONNE_P_ACTION_AU_HASARD_70",
                                                            "COLONNE_P_REVENTE_AU_HASARD_70", "effet_70_de_la_ligne",
                                                            "origine_du_gain_70_de_la_ligne") if n in tri]
    ok("M1f les dix colonnes sont au contrat, une fois, et le tri n'en lit aucune (un affichage ne décide pas)",
       all(C.RESULTATS_DES_VERSIONS.count(c) == 1 for c in nouvelles) and not lus, lus)


# ── M2 — L'ANALYSE DE PUISSANCE : deux chemins d'entrée, un seul calcul, et un oracle écrit ICI ────────────────────────
def _oracle(sr, g3, g4, seuil, puissance, sr0):
    """Le nombre de séances nécessaire, CALCULÉ ICI (Bailey et López de Prado 2012, éq. 13, étendue à une puissance).
    ①oracle ②M2 ③effet, barre ④— ⑤un entier ⑥1 + D × ((z(1−seuil) + z(puissance)) ÷ (SR − SR0))², arrondi au-dessus
    ⑦séances ⑧indépendant du module ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    d = 1 - g3 * sr + (g4 - 1) / 4 * sr * sr
    z = NormalDist().inv_cdf(1 - seuil) + NormalDist().inv_cdf(puissance)
    return math.ceil(1 + d * (z / (sr - sr0)) ** 2 - 1e-9)


@cas("M2")
def m2():
    import random
    import MODULE_COURBE_DU_COMPTE as CC
    import MODULE_SHARPE_DEGONFLE as SD
    g = random.Random(5)
    courbe = {"mode": CC.AU_COURS, "rendements": [g.gauss(0.002, 0.01) for _ in range(800)]}
    effet, r = CC.effet_de_la_courbe(courbe)
    a1 = CC.assez_de_donnees(courbe, 300, 1, None, 0.05, 0.80)
    b1 = CC.assez_de_donnees_de_l_effet(effet, 300, 0.0, 1, 0.05, 0.80)
    ok("M2a k = 1 : l'effet relu rend EXACTEMENT le rendu de la courbe (treize clés)", r == "" and a1 == b1,
       (a1["seances_necessaires"], b1["seances_necessaires"]))
    essais = [g.gauss(0.0, 0.03) for _ in range(20)]
    sr0 = SD.sharpe_degonfle_d_une_serie(courbe["rendements"], 20, essais)["sharpe_du_meilleur_hasard"]
    a20 = CC.assez_de_donnees(courbe, 300, 20, essais, 0.05 / 20, 0.80)
    b20 = CC.assez_de_donnees_de_l_effet(effet, 300, sr0, 20, 0.05 / 20, 0.80)
    ok("M2b k = 20 : avec SR0 lu au contrôle 1, même nombre de séances et même étiquette",
       a20 == b20 and sr0 > 0 and b20["sharpe_du_meilleur_hasard"] == sr0, (a20["seances_necessaires"],
                                                                            b20["seances_necessaires"]))
    attendu = _oracle(effet["sharpe_par_seance"], effet["asymetrie"], effet["aplatissement"], 0.05 / 20, 0.80, sr0)
    ok("M2c le nombre rendu = l'oracle écrit ici (%s séances)" % attendu, b20["seances_necessaires"] == attendu,
       (b20["seances_necessaires"], attendu))
    m = SD.moments_des_rendements(courbe["rendements"])
    ok("M2d l'effet = les moments de MODULE_SHARPE_DEGONFLE sur les RENDEMENTS de la courbe",
       (effet["sharpe_par_seance"], effet["asymetrie"], effet["aplatissement"], effet["n_seances"])
       == (m["sharpe"], m["asymetrie"], m["aplatissement"], 800), effet)
    juste = CC.assez_de_donnees_de_l_effet(effet, attendu, sr0, 20, 0.05 / 20, 0.80)
    court = CC.assez_de_donnees_de_l_effet(effet, attendu - 1, sr0, 20, 0.05 / 20, 0.80)
    ok("M2e ASSEZ à %s séances disponibles, PAS ASSEZ à une de moins, rôle AFFICHAGE" % attendu,
       juste["constat"] == CC.ASSEZ and court["constat"] == CC.PAS_ASSEZ
       and juste["role"] == court["role"] == CC.AFFICHAGE, (juste["constat"], court["constat"]))
    fautifs = [CC.assez_de_donnees_de_l_effet(None, 300, 0.0, 1, 0.05, 0.8),
               CC.assez_de_donnees_de_l_effet(dict(effet, mode=CC.LISSEE), 300, 0.0, 1, 0.05, 0.8),
               CC.assez_de_donnees_de_l_effet(effet, -1, 0.0, 1, 0.05, 0.8),
               CC.assez_de_donnees_de_l_effet(effet, 300, None, 1, 0.05, 0.8),
               CC.assez_de_donnees_de_l_effet(effet, 300, float("nan"), 1, 0.05, 0.8),
               CC.assez_de_donnees_de_l_effet(effet, 300, 0.0, 1, None, 0.8)]
    ok("M2f entrée fautive (effet absent, lissé, séances < 0, SR0 absent ou NaN, seuil absent) : INCONNU, jamais ASSEZ",
       all(f["constat"] == CC.INCONNU and f["raison"] for f in fautifs), [f["constat"] for f in fautifs])
    plat, rp = CC.effet_de_la_courbe({"mode": CC.AU_COURS, "rendements": [0.0] * 50})
    lisse, rl = CC.effet_de_la_courbe({"mode": CC.LISSEE, "rendements": courbe["rendements"]})
    ok("M2g effet d'une courbe plate ou lissée : None et la raison", plat is None and lisse is None and rp and rl,
       (rp, rl))


# ── M3 — LA TAILLE D'EFFET DES 70 % DANS LA MOULINETTE ──────────────────────────────────────────────────────────────────
@cas("M3")
def m3():
    import CONTRATS_DES_FICHIERS as C
    import JOUER_LES_VERSIONS as JV
    import MODULE_COURBE_DU_COMPTE as CC
    w = _monde()
    J = w["J"]
    s = set(w["dates"])
    r = JV.effet_des_70(J, CC, w["ops"], s, w["h"], w["fr"], w["per"][0], w["derniere"], w["coupes"], C)
    c70 = J.coupure_70_30(J.operations_au_gain_juge(w["ops"]), s, horizon=w["h"], frontiere=w["fr"],
                          rendre_les_operations=True)["operations_70"]
    cal = [d for d in w["dates"] if w["per"][0] <= d <= w["derniere"]]
    attendu, _r = CC.effet_de_la_courbe(CC.courbe_du_compte(c70, cal, CC.clotures_des_cours(w["coupes"])))
    relu, rr = C.effet_70_de_la_ligne(_ligne_csv(r))
    ok("M3a effet écrit = effet de la courbe des opérations des 70 %% (au gain jugé), %d séances" % len(cal),
       relu == attendu and rr == "" and relu["n_seances"] == len(cal) and len(c70) > 10, (relu, attendu, rr))
    ok("M3b l'épreuve discrimine : les opérations BRUTES (sans glissement) donnent un autre effet",
       C.effet_70_de_la_ligne(_ligne_csv(C.cases_de_l_effet_70(_effet_brut(w, cal), "")))[0] != attendu, "même effet")
    r0 = JV.effet_des_70(J, CC, [], s, w["h"], w["fr"], w["per"][0], w["derniere"], w["coupes"], C)
    ok("M3c aucune opération : cases vides et la raison", r0[C.COLONNE_RAISON_EFFET_70] == "aucune opération sur les 70 %"
       and all(r0[c] == "" for c in C.COLONNES_DE_L_EFFET_70.values()), r0)
    ok("M3d les opérations des 30 % existent dans ce monde et n'entrent pas (coupure)", len(w["ops_30"]) > 0
       and not any(o["date_entree"] > w["fr"] for o in c70), len(w["ops_30"]))


def _effet_brut(w, cal):
    """L'effet des opérations BRUTES des 70 % (gain frais et taxe, sans glissement). ①témoin discriminant ②M3b
    ③monde, calendrier ④— ⑤un effet ⑥coupure des brutes, courbe ⑦— ⑧prouver que M3a lit le gain jugé ⑨— ⑩— ⑪rend.
    [rend: 1] [sort: non]"""
    import MODULE_COURBE_DU_COMPTE as CC
    J = w["J"]
    brutes = [dict(o, net_glissement_paye=o["net"]) for o in w["ops"]]
    c = J.coupure_70_30(J.operations_au_gain_juge(brutes), set(w["dates"]), horizon=w["h"], frontiere=w["fr"],
                        rendre_les_operations=True)["operations_70"]
    return CC.effet_de_la_courbe(CC.courbe_du_compte(c, cal, CC.clotures_des_cours(w["coupes"])))[0]


# ── M4 — L'ORIGINE DU GAIN DES 70 % DANS LA MOULINETTE ───────────────────────────────────────────────────────────────────
@cas("M4")
def m4():
    import types as _types
    import CONTRATS_DES_FICHIERS as C
    import JOUER_LES_VERSIONS as JV
    import MODULE_CONTROLE_2_DU_HASARD as C2
    w = _monde()
    J, s = w["J"], set(w["dates"])
    appels = []

    def etalon(*a, **k):
        """①étalon relevé ②M4 ③ceux d'etalon_hasard ④— ⑤le rendu réel ⑥relève puis appelle ⑦— ⑧voir ce que JOUER
        demande ⑨— ⑩relève ⑪rend. [rend: 1] [sort: non]"""
        rendu = J.etalon_hasard(*a, **k)
        appels.append((k.get("mode"), k.get("n_tirages"), len(a[0]), k.get("periode"), callable(k.get("revendre")),
                       rendu))
        return rendu
    MJ = _types.SimpleNamespace(**{n: getattr(J, n) for n in dir(J) if not n.startswith("__")})
    MJ.etalon_hasard = etalon
    e, a = C2.mecanique_du_tirage(w["JS"], w["coupes"], w["tp"], w["sl"], w["h"], w["MP"], None, None, None, {},
                                  seances=w["dates"])
    r = JV.origine_du_gain_70(MJ, C2, w["JS"], w["ops"], s, w["h"], w["fr"], w["per"], w["coupes"], sorted(w["cours"]),
                              (w["tp"], w["sl"]), w["MP"], e, a, None, None, C)
    c = J.coupure_70_30(J.operations_au_gain_juge(w["ops"]), s, horizon=w["h"], frontiere=w["fr"],
                        rendre_les_operations=True)
    o70 = c["operations_70"]
    per = JV.periode_des_signaux_70(s, w["fr"], c["embargo_seances"], w["per"])
    ok("M4a deux étalons, « valeur » puis « revente », 199 tirages, sur les opérations des 70 %, période des signaux",
       [x[:4] for x in appels] == [("valeur", C2.TIRAGES_DU_FILTRE_LARGE, len(o70), per),
                                   ("revente", C2.TIRAGES_DU_FILTRE_LARGE, len(o70), per)]
       and C2.TIRAGES_DU_FILTRE_LARGE == 199 and appels[1][4], [x[:5] for x in appels])
    net = math.fsum(o["net"] for o in o70)
    pa, pr = (J.p_du_hasard(net, x[5]) for x in appels)
    ok("M4b p écrits = part des tirages battus (p_du_hasard sur le gain des 70 %), tirages exploités écrits",
       r[C.COLONNE_P_ACTION_AU_HASARD_70] == "%.6g" % pa[0] and r[C.COLONNE_P_REVENTE_AU_HASARD_70] == "%.6g" % pr[0]
       and r[C.COLONNE_TIRAGES_ACTION_AU_HASARD_70] == pa[1] and r[C.COLONNE_TIRAGES_REVENTE_AU_HASARD_70] == pr[1]
       and r[C.COLONNE_RAISON_ORIGINE_DU_GAIN_70] == "", r)
    ok("M4c l'épreuve discrimine : les deux p diffèrent (deux hasards distincts)", pa[0] != pr[0], (pa[0], pr[0]))
    r0 = JV.origine_du_gain_70(MJ, C2, w["JS"], [], s, w["h"], w["fr"], w["per"], w["coupes"], sorted(w["cours"]),
                               (w["tp"], w["sl"]), w["MP"], e, a, None, None, C)
    ok("M4d aucune opération : cases vides et la raison", r0[C.COLONNE_P_ACTION_AU_HASARD_70] == ""
       and r0[C.COLONNE_RAISON_ORIGINE_DU_GAIN_70] == "aucune opération sur les 70 %", r0)


# ── M5 — LA REVENTE AU HASARD, ÉCRITE UNE FOIS ──────────────────────────────────────────────────────────────────────────
@cas("M5")
def m5():
    import types as _types
    import COMMUN
    import MODULE_CONTROLE_2_DU_HASARD as C2
    vus = []
    juge = _types.SimpleNamespace(jouer_une_entree=lambda *a: vus.append(a) or {"net": 0.0, "net_glissement_paye": -5.0})
    rev = C2.mecanique_de_la_revente(juge, {"AAA": ["série"]}, "MP", "lecture", "reçu")
    o = rev("AAA", 3, 2)
    a = vus[0] if vus else ()
    ok("M5 revente : objectif infini, aucun stop (STOP_AUCUN), échéance d, barème des verdicts, reçu ; gain JUGÉ",
       a == ("AAA", ["série"], 3, float("inf"), COMMUN.STOP_AUCUN, 2, "MP", "lecture", None, "reçu")
       and a[4] is COMMUN.STOP_AUCUN and o.get("net") == -5.0, (a, o))
    import JUGER_UNE_FICHE as JF
    src = open(os.path.join(CODE, "JUGER_UNE_FICHE.py"), encoding="utf-8").read()
    f = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "_hasard")
    rev_porte = [ast.unparse(k.value) for n in ast.walk(f) if isinstance(n, ast.Call) for k in n.keywords
                 if k.arg == "revendre"]
    ok("M5b la porte prend sa revente à la même fonction (R-708)", rev_porte and all(
        x.startswith("C2.mecanique_de_la_revente(") for x in rev_porte) and JF.C2 is C2, rev_porte)


# ── M6 — LES DEUX AFFICHEURS ────────────────────────────────────────────────────────────────────────────────────────────
def _mesures_30():
    """Les mesures des 30 % fabriquées (trois modes de hasard). ①fabriquer ②M6 ③— ④— ⑤un dictionnaire ⑥gains connus
    ⑦euros ⑧p à la main ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    ops = [{"valeur": "A", "date_signal": "2025-06-02", "date_entree": "2025-06-02", "date_sortie": "2025-06-04",
            "net": 1000.0, "motif": "TP"}]
    h = [{"mode": m, "n_tirages": 4, "gains_des_tirages": g} for m, g in
         (("meme_type", [0.0, 0.0, 0.0, 0.0]), ("valeur", [2000.0, 0.0, 0.0, 0.0]), ("revente", [2000.0, 2000.0, 0, 0]))]
    return {"ops": ops, "hasard": h}


@cas("M6")
def m6():
    import AFFICHER_LE_VERDICT as AV
    import CONTRATS_DES_FICHIERS as C
    import MODULE_COURBE_DU_COMPTE as CC
    mes = dict(_mesures_30(), origine_du_gain_70={"jour": 0.01, "action": 0.2, "revente": 0.5},
               raisons_des_70={"origine_du_gain_70": ""})
    e, v, _c, r = AV.afficher_l_origine_du_gain({}, mes)
    ok("M6a origine du gain : les deux côtés présents → MONTRE, 30 % = 1/5, 2/5, 3/5, 70 % relus",
       e == "MONTRE" and v["30"] == {"jour": 0.2, "action": 0.4, "revente": 0.6}
       and v["70"] == {"jour": 0.01, "action": 0.2, "revente": 0.5} and r == "", (e, v, r))
    mes2 = dict(mes, origine_du_gain_70={"jour": 0.01, "action": None, "revente": 0.5},
                raisons_des_70={"origine_du_gain_70": "action : étalon de hasard sans tirages"})
    e2, _v2, _c2, r2 = AV.afficher_l_origine_du_gain({}, mes2)
    ok("M6b un p des 70 % manque → INCONNU, qui le nomme avec la raison de la moulinette",
       e2 == "INCONNU" and "action" in r2 and "sans tirages" in r2, (e2, r2))
    effet = {"mode": CC.AU_COURS, "sharpe_par_seance": 0.05, "asymetrie": 0.1, "aplatissement": 4.0, "n_seances": 2000}
    base = {"effet_des_70": effet, "puissance_visee": 0.8, "seances_des_30": 700, "raisons_des_70": {},
            "mesures_externes": {"sharpe_degonfle": {"sharpe_du_meilleur_hasard": 0.02, "nombre_d_essais": 7}}}
    rendu = {"seuil_de_preuve": 0.05 / 7}
    e3, n3, conf, r3 = AV.afficher_assez_de_donnees(rendu, base)
    att = CC.assez_de_donnees_de_l_effet(effet, 700, 0.02, 7, 0.05 / 7, 0.8)
    ok("M6c assez de données : MONTRE, le nombre = assez_de_donnees_de_l_effet (effet des 70 %, SR0 et N du contrôle 1, "
       "seuil de preuve du rendu)", e3 == "MONTRE" and n3 == att["seances_necessaires"] == _oracle(0.05, 0.1, 4.0,
                                                                                                    0.05 / 7, 0.8, 0.02)
       and conf == att, (e3, n3, att["seances_necessaires"]))
    _e4, n4, _c4, _r4 = AV.afficher_assez_de_donnees({"seuil_de_preuve": 0.05}, base)
    ok("M6d le seuil est LU au rendu (0,05 au lieu de 0,05 ÷ 7 change le nombre)", n4 != n3 and n4 is not None, (n3, n4))
    sans = dict(base, mesures_externes={})
    e5, n5, _c5, r5 = AV.afficher_assez_de_donnees(rendu, sans)
    ok("M6e contrôle 1 non mesuré (fiche seule) : INCONNU, et dit", e5 == "INCONNU" and n5 is None and "SR0" in r5, r5)
    sorties = AV.afficher_le_verdict(rendu, dict(_mesures_30(), **base))
    ok("M6f la clé « assez_de_donnees » est au contrat des affichages et à la table des afficheurs (ligne E5-4), jamais "
       "parmi les contrôles qui font le verdict", "assez_de_donnees" in C.AFFICHAGES_DU_VERDICT
       and AV.AFFICHEURS.get("assez_de_donnees", ("",))[0] == "E5-4" and "assez_de_donnees" not in
       C.CONTROLES_DU_VERDICT and sorties["assez_de_donnees"]["etat"] == "MONTRE", sorted(sorties)[:3])


# ── M7 — VRAIES LIGNES DU JOURNAL DES TRADES SIMULÉS, VRAIS COURS, VRAI CALENDRIER, VRAIE PUISSANCE (R-732) ──────────────
@cas("M7")
def m7():
    import CONTRATS_DES_FICHIERS as C
    import JUGE_DES_STRATEGIES as JS
    import MODULE_COURBE_DU_COMPTE as CC
    with open(os.path.join(RACINE, "donnees", "claude_journal_trades.csv"), encoding="utf-8") as f:
        # les trades refermés au plus tard le 13-11-2026 : le calendrier du dépôt dit CONSTATÉES leurs séances (au
        # 05-12-2026, la séance du 30-11-2026 y est encore PRÉVUE, et une courbe refuse une séance à venir)
        lignes = [l for l in csv.DictReader(f) if l["comptabilite"] == "jetons_illimites"
                  and l["date_sortie"] <= "2026-11-13"]
    vues, ops = set(), []
    for l in lignes:
        cle = (l["valeur"], l["date_entree"], l["date_sortie"])
        if cle not in vues:
            vues.add(cle)
            ops.append({"valeur": l["valeur"], "date_entree": l["date_entree"], "date_sortie": l["date_sortie"],
                        "net": float(l["pnl_net_eur"]), "pe": float(l["prix_entree"]), "motif": l["motif_sortie"]})
    mnemo = JS.table_mnemoniques(JS.trouver(RACINE, "REFERENTIEL_VALEURS"))
    cours, _lecture = JS.lire_par_le_lecteur(RACINE, "donnees/cours_maitre.csv", mnemo)
    seances = CC.seances_de_la_periode(RACINE, min(o["date_entree"] for o in ops), max(o["date_sortie"] for o in ops))
    courbe = CC.courbe_du_compte(ops, seances, CC.clotures_des_cours(cours))
    p, rp = CC.puissance_visee(RACINE)
    ok("M7a la puissance visée lue au vrai fichier des seuils : 0,80 (A-1231)", p == 0.8 and rp == "", (p, rp))
    effet, re_ = CC.effet_de_la_courbe(courbe)
    relu, rr = C.effet_70_de_la_ligne(_ligne_csv(C.cases_de_l_effet_70(effet, re_)))
    directe = CC.assez_de_donnees(courbe, 400, 1, None, 0.05, p)
    par_le_fichier = CC.assez_de_donnees_de_l_effet(relu, 400, 0.0, 1, 0.05, p)
    ok("M7b %d vraies opérations (Bureau Veritas, Unibail, Vinci…), %d séances : l'affichage par le fichier = le calcul "
       "direct sur la courbe (%s séances nécessaires)" % (len(ops), len(seances), directe["seances_necessaires"]),
       len(ops) == 7 and relu == effet and par_le_fichier == directe and directe["seances_necessaires"] is not None,
       (rr, directe["seances_necessaires"], par_le_fichier["seances_necessaires"]))
    ok("M7c la somme des gains de la courbe = la somme des gains nets du journal (aucun euro créé)",
       abs(math.fsum(courbe["gains_eur"]) - math.fsum(o["net"] for o in ops)) < 1e-6,
       (math.fsum(courbe["gains_eur"]), math.fsum(o["net"] for o in ops)))


# ── M8 — LE PONT DE LA PORTE : la ligne relue arrive aux afficheurs ─────────────────────────────────────────────────────
@cas("M8")
def m8():
    import AFFICHER_LE_VERDICT as AV
    import CONTRATS_DES_FICHIERS as C
    import JUGER_UNE_FICHE as JF
    import MODULE_COURBE_DU_COMPTE as CC
    effet = {"mode": CC.AU_COURS, "sharpe_par_seance": 0.04, "asymetrie": 0.2, "aplatissement": 5.0, "n_seances": 3000}
    cases = dict(C.cases_de_l_effet_70(effet, ""), **C.cases_de_l_origine_du_gain_70(0.1, 199, 0.3, 199, ""))
    cases.update({"id_version": "V-0001", C.COLONNE_P_HASARD_70: "0.02", C.COLONNE_DES_RETIREES_PAR_LA_PURGE_70: "3"})
    ligne = _ligne_csv(cases)
    vieux = JF._resultats_assembles_de_l_envoi
    try:
        JF._resultats_assembles_de_l_envoi = lambda racine, fiche: ([ligne], "")
        m70 = JF.mesures_des_70_pour_l_affichage(RACINE, {"id": "V-0001"})
    finally:
        JF._resultats_assembles_de_l_envoi = vieux
    ok("M8a la porte relit l'effet, l'origine du gain et la puissance des 70 %",
       m70["effet_des_70"] == effet and m70["origine_du_gain_70"] == {"jour": 0.02, "action": 0.1, "revente": 0.3}
       and m70["puissance_visee"] == 0.8 and m70["purge"]["n_purgees"] == 3, m70.get("raisons"))
    etat = {"mesures_des_70": m70, "lu": {}}
    entrees = {"courbe_du_compte": {"n_seances": 640}, "ops": [], "hasard": []}
    mes = AV.mesures_de_la_porte(etat, entrees)
    ok("M8b mesures_de_la_porte passe l'effet, l'origine, la puissance et les séances des 30 %",
       mes["effet_des_70"] == effet and mes["origine_du_gain_70"] == m70["origine_du_gain_70"]
       and mes["puissance_visee"] == 0.8 and mes["seances_des_30"] == 640, sorted(mes))
    anticipee = AV.mesures_de_la_porte({}, {})
    ok("M8c sortie anticipée : chaque mesure des 70 % est absente et sa raison dite",
       all(anticipee["raisons_des_70"].get(k) for k in ("origine_du_gain_70", "effet_des_70", "puissance_visee"))
       and anticipee["effet_des_70"] is None, anticipee["raisons_des_70"])


# ── M9 — LE BRANCHEMENT : la moulinette écrit les deux affichages pour chaque version ───────────────────────────────────
@cas("M9")
def m9():
    src = open(os.path.join(CODE, "JOUER_LES_VERSIONS.py"), encoding="utf-8").read()
    main_ = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "main")
    ecrits = set()
    for n in ast.walk(main_):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "update" \
                and ast.unparse(n.func.value) == "par_type" and n.args and isinstance(n.args[0], ast.Call):
            ecrits.add(ast.unparse(n.args[0].func))
    ok("M9a dans `main` de JOUER, la ligne de chaque version reçoit origine_du_gain_70 et effet_des_70",
       {"origine_du_gain_70", "effet_des_70"} <= ecrits, sorted(ecrits))
    import JOUER_LES_VERSIONS as JV
    import inspect
    params = list(inspect.signature(JV.origine_du_gain_70).parameters)
    appel = next(n for n in ast.walk(main_) if isinstance(n, ast.Call) and ast.unparse(n.func) == "origine_du_gain_70")
    ok("M9b l'appel de `main` passe les cours COUPÉS et le module des positions à leur place",
       len(appel.args) == len(params)
       and ast.unparse(appel.args[params.index("cours_du_jeu")]) == "cours_du_jeu"
       and ast.unparse(appel.args[params.index("mod_pos")]) == "mod_pos", [ast.unparse(a) for a in appel.args])


TOUS = (m1, m2, m3, m4, m5, m6, m7, m8, m9)

# ── LES SABOTAGES (R-731) : un remplacement unique dans une COPIE de programmes/ ; au moins une épreuve doit rougir ─────
SABOTAGES = [
    ("S01_effet_ecrit_tronque", "CONTRATS_DES_FICHIERS.py",
     'cases = {COLONNES_DE_L_EFFET_70[k]: "%.17g" % effet[k]', 'cases = {COLONNES_DE_L_EFFET_70[k]: "%.6g" % effet[k]'),
    ("S02_effet_relu_lisse", "CONTRATS_DES_FICHIERS.py", 'effet = {"mode": "au_cours"}', 'effet = {"mode": "lissee"}'),
    ("S03_origine_relue_de_travers", "CONTRATS_DES_FICHIERS.py",
     'sources = {"jour": COLONNE_P_HASARD_70, "action": COLONNE_P_ACTION_AU_HASARD_70,',
     'sources = {"jour": COLONNE_P_HASARD_70, "action": COLONNE_P_REVENTE_AU_HASARD_70,'),
    ("S04_sr0_du_controle_1_ignore", "MODULE_COURBE_DU_COMPTE.py",
     'return _etiqueter(rendu, effet.get("sharpe_par_seance"), effet.get("asymetrie"), effet.get("aplatissement"), s0,',
     'return _etiqueter(rendu, effet.get("sharpe_par_seance"), effet.get("asymetrie"), effet.get("aplatissement"), 0.0,'),
    ("S05_arrondi_en_dessous", "MODULE_COURBE_DU_COMPTE.py", "necessaires = int(math.ceil(brut - 1e-9))",
     "necessaires = int(brut)"),
    ("S06_effet_sur_les_euros", "MODULE_COURBE_DU_COMPTE.py", 'm = SD.moments_des_rendements(courbe["rendements"])',
     'm = SD.moments_des_rendements(courbe["gains_eur"])'),
    ("S07_calendrier_ampute", "JOUER_LES_VERSIONS.py", "calendrier = sorted(d for d in seances_de_la_fiche if debut <= d <= derniere)",
     "calendrier = sorted(d for d in seances_de_la_fiche if debut < d <= derniere)"),
    ("S08_effet_sur_les_brutes", "JOUER_LES_VERSIONS.py",
     "    jugees = mod_jug.operations_au_gain_juge(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70 = c.get(\"operations_70\") or []\n    if not ops70:\n        return contrat.cases_de_l_effet_70(",
     "    jugees = [dict(o, net_glissement_paye=o[\"net\"]) for o in ops]\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70 = c.get(\"operations_70\") or []\n    if not ops70:\n        return contrat.cases_de_l_effet_70("),
    ("S09_tirages_reduits", "JOUER_LES_VERSIONS.py",
     "n_tirages=mod_c2.TIRAGES_DU_FILTRE_LARGE, entree=entree, admis=admis,",
     "n_tirages=50, entree=entree, admis=admis,"),
    ("S10_revente_jouee_en_valeur", "JOUER_LES_VERSIONS.py", '    for mode in ("valeur", "revente"):\n        sup = {}',
     '    for mode in ("valeur", "valeur"):\n        sup = {}'),
    ("S11_origine_non_ecrite", "JOUER_LES_VERSIONS.py", "                par_type.update(origine_du_gain_70(",
     "                (origine_du_gain_70("),
    ("S12_effet_non_ecrit", "JOUER_LES_VERSIONS.py", "                par_type.update(effet_des_70(",
     "                (effet_des_70("),
    ("S13_origine_toujours_montree", "AFFICHER_LE_VERDICT.py",
     "    if raisons:\n        return INCONNU, valeur, None, \" ; \".join(raisons)\n    return MONTRE, valeur, None, \"\"",
     "    return MONTRE, valeur, None, \"\""),
    ("S14_seuil_fige", "AFFICHER_LE_VERDICT.py", 'sd.get("nombre_d_essais"),\n                                       rendu.get("seuil_de_preuve"), puissance)',
     'sd.get("nombre_d_essais"),\n                                       0.05, puissance)'),
    ("S15_pont_sans_effet", "AFFICHER_LE_VERDICT.py",
     '"origine_du_gain_70": m70.get("origine_du_gain_70"), "effet_des_70": m70.get("effet_des_70"),',
     '"origine_du_gain_70": m70.get("origine_du_gain_70"), "effet_des_70": None,'),
    ("S16_porte_sans_lecteur", "JUGER_UNE_FICHE.py",
     'rendu["effet_des_70"], rendu["raisons"]["effet_des_70"] = C.effet_70_de_la_ligne(ligne)',
     'rendu["effet_des_70"], rendu["raisons"]["effet_des_70"] = None, ""'),
    ("S17_revente_avec_stop", "MODULE_CONTROLE_2_DU_HASARD.py",
     'float("inf"), COMMUN.STOP_AUCUN, d, mod_pos, lecture, None, recu,\n',
     'float("inf"), 0.025, d, mod_pos, lecture, None, recu,\n'),
    ("S18_affichage_hors_contrat", "CONTRATS_DES_FICHIERS.py", '"nombre_d_essais", "assez_de_donnees")',
     '"nombre_d_essais")'),
    ("S19_porte_garde_sa_lambda", "JUGER_UNE_FICHE.py",
     "            revendre=C2.mecanique_de_la_revente(JS, cours, mod_pos, lecture, jeu[\"recu\"], achat=jeu.get(\"achat\")),",
     "            revendre=lambda v, j, d: J.operation_au_gain_juge(JS.jouer_une_entree(v, cours[v], j, float(\"inf\"), "
     "COMMUN.STOP_AUCUN, d, mod_pos, lecture, None, jeu[\"recu\"])),"),
]


def saboter(nom, fichier, avant, apres):
    """Pose UN sabotage dans une copie de programmes/ et rejoue toutes les épreuves dans un processus neuf.
    ①R-731 ②main ③le sabotage (None : la copie TÉMOIN, non sabotée) ④— ⑤DEUX valeurs : mord (vrai/faux), détail
    [rend: 2] ⑥copier programmes/ dans un dossier neuf où les autres entrées de la racine sont des LIENS (les modules
    cherchent leurs données à côté du code, ex. TABLE_DES_DIVIDENDES.csv) ; compter le texte (1 fois exactement, sinon
    échec), remplacer, relancer ce programme avec --code= ⑦— ⑧un sabotage qui ne mord pas dit une épreuve décorative ;
    la copie témoin doit sortir sans AUCUN rouge, sinon les rouges des sabotages ne prouvent rien ⑨les liens donnent à
    la copie les données de la racine : une épreuve qui y écrirait écrirait dans la racine (aucune n'écrit) ⑩écrit et
    efface un dossier temporaire ⑪sous-processus borné à 300 s [sort: non]"""
    with tempfile.TemporaryDirectory() as d:
        copie = os.path.join(d, "programmes")
        shutil.copytree(os.path.join(RACINE, "programmes"), copie, ignore=shutil.ignore_patterns("__pycache__"))
        for entree in os.listdir(RACINE):
            if entree not in ("programmes", ".git"):
                os.symlink(os.path.join(RACINE, entree), os.path.join(d, entree))
        if nom is not None:
            chemin = os.path.join(copie, fichier)
            with open(chemin, encoding="utf-8") as f:
                t = f.read()
            if t.count(avant) != 1:
                return False, "texte à saboter trouvé %d fois dans %s" % (t.count(avant), fichier)
            with open(chemin, "w", encoding="utf-8") as f:
                f.write(t.replace(avant, apres))
        p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), RACINE, "--code=" + copie],
                           capture_output=True, text=True, timeout=300)
    rouges = sorted({l.split()[1] for l in p.stdout.splitlines() if l.startswith("ROUGE ")})
    return bool(rouges) and p.returncode == 1, "rouges : %s" % (", ".join(rouges) or "aucun")


def main():
    """Joue les épreuves, puis les sabotages. ①lancer ②la ligne de commande ③argv ④une racine ⑤le code [rend: 1]
    ⑥cas seul ; ou tous les cas, BILAN ; --saboter : chaque sabotage, BILAN ⑦— ⑧R-734 ⑨— ⑩écrit ⑪rend [sort: non]"""
    if RACINE is None or not os.path.isdir(os.path.join(RACINE, "programmes")):
        print("usage : <racine> [--saboter] | --un-cas CAS <racine>")
        return 2
    if UN_CAS:
        f = {g.__name__.upper(): g for g in TOUS}.get(UN_CAS)
        if f is None:
            print("UN CAS : cas inconnu : %s" % UN_CAS)
            return 2
        f()
        return 0 if not ECHECS else 1
    for f in TOUS:
        f()
    print("BILAN DES ÉPREUVES : %d rouge(s) sur %d cas" % (len(ECHECS), len(TOUS)))
    if ECHECS or "--saboter" not in OPTIONS:
        return 0 if not ECHECS else 1
    temoin, detail = saboter(None, None, None, None)
    print(("TÉMOIN VERT  " if not temoin else "TÉMOIN ROUGE ") + "copie non sabotée — " + detail)
    if temoin:
        print("BILAN DES SABOTAGES : la copie témoin rougit, aucun sabotage ne prouve rien")
        return 1
    muets = []
    for nom, fichier, avant, apres in SABOTAGES:
        mord, detail = saboter(nom, fichier, avant, apres)
        print(("MORD   " if mord else "MUET   ") + nom + " — " + detail)
        if not mord:
            muets.append(nom)
    print("BILAN DES SABOTAGES : %d posés, %d muet(s)%s" % (len(SABOTAGES), len(muets),
                                                          (" : " + ", ".join(muets)) if muets else ""))
    return 0 if not muets else 1


if __name__ == "__main__":
    sys.exit(main())
