#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_M2_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver les lignes du lot M2 branchées le 03-12-2026 : la moulinette refuse une version
absente de la combinatoire déclarée et datée (E1-VERSIONS-DECLAREES) ; le témoin des 20 ans du 13-11 est en archives/,
celui du 02-12 seul vivant, et le nombre de séances lues est confronté au témoin figé (E3-TEMOIN-20-ANS,
E3-CONTROLE-20-ANS) ; la probabilité de surapprentissage porte sur toutes les versions jouées, celles sans opération
comptées comme une série plate (E3-PBO-TOUTES) ; la ligne « quand jouer » de VOISINAGE.csv porte les quatre types.
Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_M2_Jeu_03-12-2026.py <racine> [--sans-sabotages]
    python3 -B tests/EPREUVES_DU_LOT_M2_Jeu_03-12-2026.py --un-cas <CAS> <racine>      (protocole du prouveur)
    Rien n'est écrit dans la racine. Chaque cas travaille sur des COPIES EN VRAIS FICHIERS (jamais des liens : incident
    du lot M, une copie à liens avait écrit dans la source) ; chaque sabotage vit dans une racine faite de vrais
    fichiers (programmes/, tests/ et les seules données lues, DONNEES_LUES), effacée à la fin.

LE SENS EN TÊTE — Les décisions sur lesquelles reposent ces cas :
  · A-1199 (Jean-Luc, 03-12-2026 à 08h30) : « chaque version déclinée par la moulinette est une stratégie à part
    entière et reçoit SA PROPRE ligne de déclaration datée » ; A-541 : la combinatoire, « une ligne par variante »,
    chacune « entièrement figée » ; tri des questions du 03-12-2026, ligne 14 : datée et figée avant le jeu, elle sert
    de déclaration aux versions non envoyées → le circuit REFUSE de jouer une version hors de la combinatoire déclarée ;
  · instructions du projet §2 et §8 (une seule version vivante, l'ancienne en archives/ sous un nom qui dit pourquoi),
    tri ligne 15 ; loi R-505 v2, étape 3, « CONTRÔLE AJOUTÉ » : « elle vérifie qu'elle a bien lu les 20 ans (période et
    nombre de séances réellement lus) ; sinon elle refuse de jouer » ; A-1211 : le nombre n'était jamais confronté ;
  · loi R-505 v2, étape 3 : « elle calcule la probabilité de surapprentissage sur TOUTES les versions (A-654,
    A-1066) » ; décision technique DÉLÉGUÉE (A-1160 ③, à revoir par Jean-Luc) : le calcul existant à la porte, sur les
    séries de toutes les versions jouées, celles sans opération comme une série plate ;
  · A-1079 (Jean-Luc, 27-11-2026 à 16h30) : « il faut en déclarer peu (4 types + « toujours », par exemple) ».
LES CAS :
  D1  E1-VERSIONS-DECLAREES  `DECLINER_LES_STRATEGIES.versions_hors_de_la_declaration` et
                        `JOUER_LES_VERSIONS.versions_non_declarees` sur la VRAIE déclaration et le VRAI tableau
                        d'IND-001-RETEST (R-732) : les 3 150 versions déclinées passent ; tp 9 %, « HAUSSE » et univers
                        « TTE » refusés ; avant la date de la déclaration → aucune déclaration ; grille sans « quand
                        jouer » → seule « toujours » admise.
  T1  E3-TEMOIN-20-ANS  le témoin du 13-11 n'est plus dans temoins/, il est dans archives/ avec l'empreinte de son gel ;
                        un seul témoin des 20 ans vivant, celui que nomme PREPARER.COURS_DES_VINGT_ANS ; l'en-tête de
                        l'épreuve W2E le nomme ; `seances_du_temoin_fige` rend ses séances et refuse un octet changé ;
                        `seances_qui_different_du_temoin` : les VRAIES séances du maître (2024 et après, R-732) =
                        témoin ; trois mois retirés, un dimanche ajouté → refus.
  P1  E3-PBO-TOUTES     `JUGER_UNE_FICHE.series_de_toutes_les_versions_jouees` : une version jouée sans série reçoit
                        une série plate ; une série étrangère, aucune version → refus ; `_surapprentissage` sur une
                        racine fictive (chaîne, journal, résultats assemblés, séries) : nombre d'essais = versions
                        jouées, plates comprises.
  V1  VOISINAGE         la ligne « quand jouer » de VOISINAGE.csv porte « toujours » et les quatre types, lisibles par
                        MODULE_QUAND_JOUER ; la grille que fabrique PREPARER pour IND-001-RETEST les porte.
LES SABOTAGES (R-731) : chacun fausse UN programme d'une copie, rejoue ses cas visés par « --un-cas » ; au moins un
doit tomber.

① RÔLE — Voir ci-dessus. ② CONTEXTE D'APPEL — À la main, le prouveur des lignes (« --un-cas »), le circuit des
  épreuves sur GitHub. ③ ENTRÉE — la racine d'un dépôt. ④ CONDITIONS D'ENTRÉE — les fichiers de DONNEES_LUES.
⑤ SORTIE — le code : 0 tout vert, 1 un rouge ou un sabotage qui ne mord pas, 2 impossible de jouer (R-734).
⑥ TRAITEMENT — `main`. ⑦ UNITÉ — euros, séances, dates AAAA-MM-JJ. ⑧ POURQUOI — R-731, R-732, R-734.
⑨ CE QUI CLOCHE — ① D1 n'éprouve pas l'APPEL dans `JOUER_LES_VERSIONS.main` (il faudrait jouer la moulinette) : la
  fonction est éprouvée, l'appel est relu. ② T1 lit les DATES du témoin des 20 ans (jamais ses prix) et ne compare que
  sur 2024 et après. ③ P1 remplace la frontière du juge par une date fixe (la frontière n'est pas ce qu'on éprouve).
⑩ EFFET — Dossiers temporaires, effacés. ⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné (300 s).
"""
import csv
import hashlib
import importlib.util
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
TEMPS_D_UN_CAS = 300
ARCHIVE_13_11 = ("archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59"
                 "_REMPLACE_PAR_LE_TEMOIN_DU_02-12-2026_UNIVERS_B1.csv")
ANCIEN_13_11 = "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59.csv"
W2E = "tests/EPREUVES_DU_LOT_W2E_Ven_27-11-2026.py"
# LES DONNÉES QUE LES CAS LISENT : seules elles sont recopiées (en vrais fichiers) dans une racine de sabotage.
DONNEES_LUES = ("donnees/DECLARATIONS_DATEES.csv", _contrat_du_registre.REGISTRE_DES_STRATEGIES,
                "donnees/combinatoires/VARIABLES_DE_DECLINAISON_IND-001-RETEST_E01.csv",
                "donnees/combinatoires/VOISINAGE.csv", "donnees/cours_maitre.csv", ARCHIVE_13_11, W2E)


def module(racine, nom, alias):
    """Charge programmes/<nom>.py d'une racine. ① RÔLE — importer le VRAI code de la racine éprouvée.
    ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — la racine, le nom, un alias. ④ CONDITIONS D'ENTRÉE — le fichier existe.
    ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — programmes/ en tête de sys.path, importlib par chemin.
    ⑦ UNITÉ — —. ⑧ POURQUOI — une copie sabotée doit être celle qu'on importe. ⑨ CE QUI CLOCHE — sys.path garde la
    racine pour la suite du processus (un processus par cas sous « --un-cas »). ⑩ EFFET — exécute le haut du module.
    ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
    prog = os.path.join(racine, "programmes")
    if prog not in sys.path:
        sys.path.insert(0, prog)
    spec = importlib.util.spec_from_file_location(alias, os.path.join(prog, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def copier_en_vrais_fichiers(racine, rels, cible):
    """Recopie des fichiers de la racine sous `cible`, en VRAIS fichiers. ① RÔLE — un terrain où rien n'écrit dans la
    source. ② CONTEXTE D'APPEL — les cas, `_copie_sabotee`. ③ ENTRÉE — la racine, des chemins relatifs, la cible.
    ④ CONDITIONS D'ENTRÉE — chaque fichier existe. ⑤ SORTIE — Aucune valeur. [rend: rien] ⑥ TRAITEMENT —
    shutil.copyfile (suit un lien de la source : la copie est un vrai fichier). ⑦ UNITÉ — —. ⑧ POURQUOI — incident du
    lot M (des liens qui écrivaient dans la source). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `cible`.
    ⑪ TERMINAISON — Rend la main ou lève OSError. [sort: non]"""
    for rel in rels:
        dst = os.path.join(cible, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(racine, rel), dst)


def cas_d1(racine):
    """E1-VERSIONS-DECLAREES. ① RÔLE — la combinatoire jouée doit figurer dans la combinatoire déclarée et datée.
    ② CONTEXTE D'APPEL — `main`, `--un-cas D1`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — la déclaration, le
    registre et le tableau d'IND-001-RETEST. ⑤ SORTIE — DEUX valeurs : vert ?, détail. [rend: 2] ⑥ TRAITEMENT —
    ① `decliner` sur le VRAI tableau (R-732) · ② `versions_non_declarees` à l'heure du lot (après la déclaration du
    02-12-2026 19h45) : aucun refus · ③ trois versions faussées (tp, quand jouer, univers) : trois refus, nommés ·
    ④ à une heure ANTÉRIEURE à la déclaration : None · ⑤ grille sans liste « quand jouer » : HAUSSE_CALME refusée,
    « toujours » admise. ⑦ UNITÉ — versions. ⑧ POURQUOI — A-1199, A-541. ⑨ CE QUI CLOCHE — ⑨ ① de l'en-tête.
    ⑩ EFFET — une racine temporaire, effacée. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_d1")
    D = module(racine, "DECLINER_LES_STRATEGIES", "decliner_d1")
    JV = module(racine, "JOUER_LES_VERSIONS", "jouer_d1")
    w = tempfile.mkdtemp(prefix="lot_m2_d1_")
    try:
        copier_en_vrais_fichiers(racine, DONNEES_LUES[:3], w)
        tableau = D.lire_tableau(os.path.join(w, DONNEES_LUES[2]))
        _col, versions = D.decliner(tableau)
        apres = "2026-12-03T21:00:00+01:00"
        refus, lu = JV.versions_non_declarees(w, "IND-001-RETEST", versions, C, D, apres)
        fausses = [dict(versions[0], tp="0.09"), dict(versions[1], quand_jouer="HAUSSE"), dict(versions[2], univers="TTE")]
        refus3, _lu3 = JV.versions_non_declarees(w, "IND-001-RETEST", fausses + versions[3:10], C, D, apres)
        avant, lu_avant = JV.versions_non_declarees(w, "IND-001-RETEST", versions[:5], C, D, "2026-12-01T00:00:00+01:00")
        decl = C.declaration_de_la_fiche(w, "IND-001-RETEST", apres)
        grille = {k: v for k, v in json.loads(decl["reglages"])["grille"].items() if k != "quand_jouer"}
        sans_qj = D.versions_hors_de_la_declaration([dict(versions[0], quand_jouer="HAUSSE_CALME"),
                                                     dict(versions[0], quand_jouer="toujours")], grille)
        ok = (len(versions) == 3150 and refus == [] and len(refus3) == 3
              and [r.split(" — ")[0] for r in refus3] == [v["id_version"] for v in fausses]
              and avant is None and len(sans_qj) == 1 and versions[0]["id_version"] in sans_qj[0])
        return ok, ("%d versions déclinées, refus %s (%s) · faussées : %s · avant la déclaration : %s (%s) · sans liste "
                    "quand jouer : %s" % (len(versions), refus[:2], lu, refus3, avant, lu_avant, sans_qj))
    finally:
        shutil.rmtree(w, ignore_errors=True)


def cas_t1(racine):
    """E3-TEMOIN-20-ANS et le contrôle du nombre de séances. ① RÔLE — un seul témoin des 20 ans vivant ; les séances
    lues confrontées au témoin figé. ② CONTEXTE D'APPEL — `main`, `--un-cas T1`. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — le témoin vivant, l'archive, le maître, l'épreuve W2E. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — ① l'ancien chemin absent, l'archive présente avec l'empreinte du contrat (FICHIERS_DE_COURS_FIGES,
    clé = le chemin d'archive) · ② dans temoins/, un seul TEMOIN_VINGT_ANS_*.csv : celui de PREPARER · ③ l'en-tête de
    W2E nomme le vivant, plus l'ancien · ④ `seances_du_temoin_fige` sur une COPIE du vivant : 6 872 séances ; la copie
    à un octet changé → ValueError « empreinte » · ⑤ `seances_qui_different_du_temoin` : les séances du VRAI maître
    (R-732) → aucun refus, comptes égaux ; sans avril-juin 2025 → refus « absentes » ; avec un dimanche → refus « absentes
    du témoin ». ⑦ UNITÉ — séances. ⑧ POURQUOI — instructions §2, §8 ; loi étape 3 ; A-1211. ⑨ CE QUI CLOCHE — ⑨ ② de
    l'en-tête. ⑩ EFFET — une copie temporaire du témoin, effacée. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_t1")
    JV = module(racine, "JOUER_LES_VERSIONS", "jouer_t1")
    PM = module(racine, "PREPARER_LA_MOULINETTE_D_ESSAI", "pm_t1")
    vif = PM.COURS_DES_VINGT_ANS
    h = hashlib.sha256(open(os.path.join(racine, ARCHIVE_13_11), "rb").read()).hexdigest()
    archive_ok = (not os.path.exists(os.path.join(racine, ANCIEN_13_11))
                  and C.FICHIERS_DE_COURS_FIGES.get(ARCHIVE_13_11, {}).get("sha256") == h
                  and ANCIEN_13_11 not in C.FICHIERS_DE_COURS_FIGES)
    vivants = sorted(x for x in os.listdir(os.path.join(racine, "temoins"))
                     if x.startswith("TEMOIN_VINGT_ANS_") and x.endswith(".csv") and "MANIFESTE" not in x)
    un_seul = vivants == [os.path.basename(vif)]
    tete = open(os.path.join(racine, W2E), encoding="utf-8").read().split('"""')[1]
    w2e_ok = vif in tete and ANCIEN_13_11 not in tete
    w = tempfile.mkdtemp(prefix="lot_m2_t1_")
    try:
        copier_en_vrais_fichiers(racine, [vif], w)
        t = JV.seances_du_temoin_fige(w, vif, C.FICHIERS_DE_COURS_FIGES)
        with open(os.path.join(w, vif), "r+b") as fh:
            fh.seek(-2, 2)
            dernier = fh.read(1)
            fh.seek(-2, 2)
            fh.write(b"9" if dernier != b"9" else b"8")
        try:
            JV.seances_du_temoin_fige(w, vif, C.FICHIERS_DE_COURS_FIGES)
            change_refuse = False
        except ValueError as e:
            change_refuse = "empreinte" in str(e)
    finally:
        shutil.rmtree(w, ignore_errors=True)
    with open(os.path.join(racine, "donnees", "cours_maitre.csv"), encoding="utf-8", newline="") as fh:
        maitre = {l["date"] for l in csv.DictReader(fh)}
    m0, nl, nt = JV.seances_qui_different_du_temoin(maitre, t)
    trou = {d for d in maitre if not ("2025-04-01" <= d <= "2025-06-30")}
    m1, _a, _b = JV.seances_qui_different_du_temoin(trou, t)
    m2, _c, _d = JV.seances_qui_different_du_temoin(maitre | {"2025-03-02"}, t)   # un dimanche
    ok = (archive_ok and un_seul and w2e_ok and len(t) == 6872 and change_refuse and m0 is None and nl == nt > 700
          and m1 is not None and "absentes des cours lus" in m1 and m2 is not None and "absentes du témoin" in m2)
    return ok, ("archive %s · vivants %s · W2E %s · témoin %d séances, octet changé refusé %s · maître %s (%d/%d) · "
                "trou : %s · dimanche : %s" % (archive_ok, vivants, w2e_ok, len(t), change_refuse, m0, nl, nt, m1, m2))


def _outil_des_morceaux():
    """Charge tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py (A-1294). ① RÔLE — poser des séries en morceaux par l'outil
    unique, qui appelle l'écrivain officiel du relevé. ② les cas qui posent des séries. ③ —. ④ l'outil est à côté.
    ⑤ UNE valeur : le module. [rend: 1] ⑥ importlib par chemin. ⑦ —. ⑧ superviseur R-759 du 05-12-2026, §3 point 3 :
    « aucune épreuve ne fabrique un relevé à la main ». ⑨ —. ⑩ exécute le haut du module. ⑪ Rend la main. [sort: non]"""
    spec = importlib.util.spec_from_file_location(
        "poser_des_series_en_morceaux", os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils",
                                                     "POSER_DES_SERIES_EN_MORCEAUX.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _racine_pbo(racine, C, VC, ids, series, KR):
    """Fabrique une racine fictive pour `_surapprentissage`. ① RÔLE — le terrain de P1. ② CONTEXTE D'APPEL — `cas_p1`.
    ③ ENTRÉE — la racine source, le contrat, VERIFIER_LA_CHAINE, les identifiants joués, {id : {date : gain}}.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : le dossier, la fiche marquée. [rend: 2] ⑥ TRAITEMENT —
    MODULE_POSITIONS.py recopié ; la chaîne CHAINE_S_E01 : résultats assemblés (id_version), journal (étape
    « 2-assembler ») ; depuis A-1294, les séries en DEUX morceaux dans la chaîne et leur relevé au chemin du contrat,
    par tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py. ⑦ UNITÉ — euros. ⑧ POURQUOI — éprouver l'APPEL dans
    `_surapprentissage`. ⑨ CE QUI CLOCHE — le journal n'a qu'une étape. ⑩ EFFET — écrit un dossier temporaire.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    w = tempfile.mkdtemp(prefix="lot_m2_p1_")
    copier_en_vrais_fichiers(racine, ["programmes/MODULE_POSITIONS.py"], w)
    ch = VC.dossier(w, "S", "E01")
    os.makedirs(ch)
    with open(os.path.join(ch, "assemble.csv"), "w", encoding="utf-8", newline="") as fh:
        fh.write("id_version\n" + "".join(i + "\n" for i in ids))
    with open(os.path.join(ch, VC.JOURNAL), "w", encoding="utf-8", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(VC.CHAMPS)
        wr.writerow(["2-assembler", "assemble.csv", "0" * 64, "2026-12-03T21:00"])
    fiche = {"id": "S-E01-0001", C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: C.MARQUE_DE_MOULINETTE + " S E01"}
    # A-1294 (05-12-2026) : les séries en morceaux dans la chaîne (ici deux), le relevé au chemin du contrat, par l'outil
    lignes = [[v, d, g] for v, s in series.items() for d, g in sorted(s.items())]
    milieu = [i for i in range(1, len(lignes)) if lignes[i][0] != lignes[i - 1][0]][len(series) // 2 - 1]
    _outil_des_morceaux().poser(w, ch, [lignes[:milieu], lignes[milieu:]], [fiche["id"]], KR, VC, C)
    return w, fiche


def cas_p1(racine):
    """E3-PBO-TOUTES. ① RÔLE — toutes les versions jouées entrent dans la PBO, plates comprises. ② CONTEXTE D'APPEL —
    `main`, `--un-cas P1`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — numpy. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — ① la fonction seule : {A, B} et [A, B, C] → C plate, 1 ajoutée ; une série X étrangère → refus ;
    aucune version → refus · ② `_surapprentissage` sur une racine fictive : 6 versions jouées, 4 avec des gains tirés au
    hasard (graine fixe) sur 80 séances, 2 sans aucune opération → `nombre_d_essais` = 6 et 2 plates ; le même calcul
    sans les 2 plates au journal → 4 (la PBO change de matrice). ⑦ UNITÉ — euros, versions. ⑧ POURQUOI — loi étape 3 ;
    A-1160 ③. ⑨ CE QUI CLOCHE — ⑨ ③ de l'en-tête. ⑩ EFFET — racines temporaires, effacées.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_p1")
    JF = module(racine, "JUGER_UNE_FICHE", "juger_p1")
    VC = JF.VC
    c1, n1, r1 = JF.series_de_toutes_les_versions_jouees({"A": {"2024-01-02": 5.0}, "B": {}}, ["A", "B", "C"])
    c2, _n2, r2 = JF.series_de_toutes_les_versions_jouees({"X": {"2024-01-02": 1.0}}, ["A"])
    c3, _n3, r3 = JF.series_de_toutes_les_versions_jouees({"A": {}}, [])
    seul = bool(c1 is not None and c1.get("C") == {} and n1 == 1 and not r1 and c2 is None and r2 and c3 is None
                and r3)
    hasard = random.Random(20261203)
    dates = ["2024-%02d-%02d" % (1 + i // 20, 1 + i % 20) for i in range(80)]
    series = {"S-E01-%04d" % k: {d: round(hasard.gauss(10, 300), 2) for d in dates if hasard.random() < 0.6}
              for k in range(1, 5)}
    tous = sorted(series) + ["S-E01-0005", "S-E01-0006"]
    JF.JS.frontiere_au_calendrier = lambda fiche, racine=None: ("2025-01-02",)
    mesures = []
    for jouees in (tous, sorted(series)):
        w, fiche = _racine_pbo(racine, C, VC, jouees, series, JF.KR)
        try:
            m, r = JF._surapprentissage(w, fiche, None)
            mesures.append(((m or {}).get("nombre_d_essais"),
                            (m or {}).get("versions_sans_operation_comptees_plates"), r))
        finally:
            shutil.rmtree(w, ignore_errors=True)
    ok = seul and mesures[0][:2] == (6, 2) and mesures[1][:2] == (4, 0)
    return ok, "fonction seule %s (%s · %s · %s) · porte : 6 jouées %s · 4 jouées %s" % (
        seul, sorted(c1 or {}), r2[:60], r3[:40], mesures[0], mesures[1])


def cas_v1(racine):
    """VOISINAGE, ligne « quand jouer ». ① RÔLE — les quatre types y sont, lisibles. ② CONTEXTE D'APPEL — `main`,
    `--un-cas V1`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — VOISINAGE.csv, le registre, un référentiel.
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — ① la liste de la ligne, telle qu'écrite · ② chaque valeur lue par
    `MODULE_QUAND_JOUER.lire_quand_jouer` (« toujours » → None ; un type → un ensemble d'un type) · ③ la raison porte
    « DÉLÉGUÉ — À REVOIR PAR JEAN-LUC » et A-1079 · ④ PREPARER.preparer pour IND-001-RETEST porte la même liste.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1079, A-1160 ③. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    import glob
    PR = module(racine, "PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES", "preparer_v1")
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_v1")
    Q = module(racine, "MODULE_QUAND_JOUER", "quand_v1")
    vois = {r["parametre"]: r for r in PR.lire_tableau(os.path.join(racine, "donnees", "combinatoires", "VOISINAGE.csv"))}
    attendu = ["toujours", "HAUSSE_CALME", "HAUSSE_AGITEE", "BAISSE_CALME", "BAISSE_AGITEE"]
    liste = vois["quand_jouer"]["liste"].split(";")
    lus = [Q.lire_quand_jouer(v) for v in liste]
    lisibles = lus[0] is None and all(isinstance(x, (set, frozenset)) and len(x) == 1 for x in lus[1:])
    raison = vois["quand_jouer"]["raison"]
    raison_ok = "DÉLÉGUÉ — À REVOIR PAR JEAN-LUC" in raison and "A-1079" in raison and "QUELLES VALEURS ESSAYER" in raison
    reg = os.path.join(racine, *C.REGISTRE_DES_STRATEGIES.split("/"))     # le contrat de la racine (R-708)
    fiche = C.fiches_des_lignes(PR.lire_tableau(reg)).get("IND-001-RETEST")
    refs = sorted(glob.glob(os.path.join(racine, "donnees", "REFERENTIEL_VALEURS*.csv")))
    codes = {(l.get("mnemonique") or "").strip().upper() for l in PR.lire_tableau(refs[0])} - {""} if refs else set()
    lignes, manques = PR.preparer(fiche, vois, "E99", "heure", codes)
    fab = {l["parametre"]: l["valeurs_a_essayer"] for l in lignes}.get("quand_jouer", "")
    ok = liste == attendu and lisibles and raison_ok and fab.split(";") == attendu and not manques
    return ok, "liste %s · lisibles %s · raison %s · grille fabriquée %r · manques %s" % (liste, lisibles, raison_ok,
                                                                                       fab, manques)


CAS = [("D1", cas_d1), ("T1", cas_t1), ("P1", cas_p1), ("V1", cas_v1)]
CAS_LONGS = []
J = "JOUER_LES_VERSIONS.py"
# (nom, ce qui est faussé, programme, ancre exacte, remplacement, cas qui doivent tomber)
SABOTAGES = [
    ("S1", "un tp hors grille admis", "DECLINER_LES_STRATEGIES.py",
     "            if lu is None or lu[0] not in cles[p]:", "            if lu is None:", ["D1"]),
    ("S2", "« quand jouer » absent de la grille : tout admis", "DECLINER_LES_STRATEGIES.py",
     '        declare = grille.get(p, ["toujours"] if p == "quand_jouer" else None)',
     '        declare = grille.get(p, ["toujours", "HAUSSE_CALME"] if p == "quand_jouer" else None)', ["D1"]),
    # réunion 3 : l'ancre est devenue double (lot R3A, `case_des_types_de_la_declaration` lit la même ligne) ; elle porte
    # la ligne suivante de `versions_non_declarees`, la seule visée (une occurrence)
    ("S3", "déclaration postérieure au jeu acceptée", "JOUER_LES_VERSIONS.py",
     "        decl = contrat.declaration_de_la_fiche(base, sid, instant)\n    except FileNotFoundError:\n"
     "        return None, \"fichier des déclarations datées absent\"",
     '        decl = contrat.declaration_de_la_fiche(base, sid, "2099-01-01T00:00:00+01:00")\n    except FileNotFoundError:\n'
     '        return None, "fichier des déclarations datées absent"', ["D1"]),
    ("S4", "JOUER ne demande plus rien à DECLINER", "JOUER_LES_VERSIONS.py",
     "    return (declinaison.versions_hors_de_la_declaration(versions, grille, fiche),",
     "    return ([] if versions else declinaison.versions_hors_de_la_declaration(versions, grille, fiche),", ["D1"]),
    ("S5", "empreinte du témoin non vérifiée", "JOUER_LES_VERSIONS.py",
     "    if h.hexdigest() != declare[\"sha256\"]:", "    if False:", ["T1"]),
    ("S6", "seul le COMPTE des séances comparé, au total", "JOUER_LES_VERSIONS.py",
     "    manquent, en_trop = sorted(temoin - lues), sorted(lues - temoin)",
     "    manquent, en_trop = ([], []) if len(lues) >= len(temoin) - 70 else (sorted(temoin - lues), [])", ["T1"]),
    ("S7", "un jour en trop admis", "JOUER_LES_VERSIONS.py",
     "    if en_trop:\n        motifs.append(", "    if False:\n        motifs.append(", ["T1"]),
    ("S8", "contrat recalé sur l'ancien chemin du témoin", "CONTRATS_DES_FICHIERS.py",
     '    "archives/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59_REMPLACE_PAR_LE_TEMOIN_DU'
     '_02-12-2026_UNIVERS_B1.csv": {',
     '    "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Ven_13-11-2026_10h59.csv": {', ["T1"]),
    ("S9", "versions sans opération écartées", "JUGER_UNE_FICHE.py",
     "            complet[v] = {}\n            plates += 1", "            pass", ["P1"]),
    ("S10", "la porte n'appelle plus la complétion", "JUGER_UNE_FICHE.py",
     "        par_version, plates, r_c = series_de_toutes_les_versions_jouees(par_version, jouees)",
     "        plates, r_c = 0, ''", ["P1"]),
    ("S11", "série étrangère admise", "JUGER_UNE_FICHE.py",
     "    if etrangeres:\n        return None, 0,", "    if False:\n        return None, 0,", ["P1"]),
]


def jouer_un_cas(racine, nom):
    """Joue un cas dans CE processus. ① RÔLE — le protocole « --un-cas ». ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la racine, le nom. ④ CONDITIONS D'ENTRÉE — un nom de CAS. ⑤ SORTIE — DEUX valeurs : vrai/faux, détail.
    [rend: 2] ⑥ TRAITEMENT — une exception est un rouge (R-734). ⑦ UNITÉ — —. ⑧ POURQUOI — le prouveur.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du cas. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    try:
        return dict(CAS + CAS_LONGS)[nom](os.path.abspath(racine))
    except Exception as e:  # noqa: BLE001
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def _copie_sabotee(source, cible, avant, apres, travail):
    """Une racine de VRAIS fichiers : programmes/ et tests/ copiés, les données lues copiées, UN programme faussé.
    ① RÔLE — terrain d'un sabotage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la source, le programme, l'ancre, le
    remplacement, le dossier. ④ CONDITIONS D'ENTRÉE — l'ancre existe une fois. ⑤ SORTIE — UNE valeur : le dossier.
    [rend: 1] ⑥ TRAITEMENT — copytree de programmes/ et tests/ ; DONNEES_LUES, le témoin vivant et un référentiel
    recopiés en vrais fichiers. ⑦ UNITÉ — —. ⑧ POURQUOI — ne jamais écrire dans la source (incident du lot M).
    ⑨ CE QUI CLOCHE — un cas qui lirait un fichier hors de cette liste rougirait sans le sabotage (vu par le jeu non
    saboté : chaque sabotage ne compte que s'il fait tomber un cas vert). ⑩ EFFET — écrit sous `travail`.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    import glob
    d = tempfile.mkdtemp(prefix="sab_", dir=travail)
    for x in ("programmes", "tests"):
        shutil.copytree(os.path.join(source, x), os.path.join(d, x), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    vif = module(source, "PREPARER_LA_MOULINETTE_D_ESSAI", "pm_sab").COURS_DES_VINGT_ANS
    refs = [os.path.relpath(f, source) for f in sorted(glob.glob(os.path.join(source, "donnees", "REFERENTIEL_VALEURS*.csv")))]
    copier_en_vrais_fichiers(source, [r for r in DONNEES_LUES if not r.startswith("tests/")] + [vif] + refs[:1], d)
    os.makedirs(os.path.join(d, "temoins"), exist_ok=True)
    f = os.path.join(d, "programmes", cible)
    texte = open(f, encoding="utf-8").read()
    os.remove(f)
    open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
    return d


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ② CONTEXTE D'APPEL — le bas du fichier. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — ① « --un-cas CAS RACINE » :
    ce cas seul, 0/1 (2 : cas inconnu) · ② sinon les cas · ③ verts et sans « --sans-sabotages » : chaque sabotage
    rejoue ses cas visés dans un processus neuf ; un rouge au moins exigé ; ancre absente ou double → 2.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — un sabotage ne rejoue que ses cas visés.
    ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — rend la main ; processus bornés. [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS ; lot M1FUS12, A-1160)
        if len(argv) != 4 or argv[2] not in dict(CAS + CAS_LONGS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, detail = jouer_un_cas(argv[3], argv[2])
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], str(detail)[:600]))
        return 0 if ok else 1
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    for nom, _q, cible, avant, _a, _v in SABOTAGES:
        n = open(os.path.join(source, "programmes", cible), encoding="utf-8").read().count(avant)
        if n != 1:
            print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, cible))
            return 2
    rouge = False
    for nom, _f in CAS:
        ok, detail = jouer_un_cas(source, nom)
        rouge |= not ok
        print("%s %s : %s" % ("✅" if ok else "❌", nom, str(detail)[:600]))
    if rouge or "--sans-sabotages" in opts:
        return 1 if rouge else 0
    base = "/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm", os.W_OK) else None
    travail = tempfile.mkdtemp(prefix="lot_m2_", dir=base)
    try:
        for nom, quoi, cible, avant, apres, vises in SABOTAGES:
            d = _copie_sabotee(source, cible, avant, apres, travail)
            tombes = []
            for c in vises:
                p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", c, d],
                                   capture_output=True, text=True, cwd=d, timeout=TEMPS_D_UN_CAS)
                if p.returncode == 1:
                    tombes.append("%s (%s)" % (c, p.stdout.strip()[:200]))
            rouge |= not tombes
            print("%s %s %s (%s) → %s" % ("✅" if tombes else "❌", nom, quoi, cible,
                                          "tombe : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
            shutil.rmtree(d, ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
