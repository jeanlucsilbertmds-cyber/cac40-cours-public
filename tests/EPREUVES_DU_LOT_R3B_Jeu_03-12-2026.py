#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver les lignes du lot R3B : la comparaison « avec et sans les cours qui suivent » est
une fonction de programmes/ (E3-SIGNAL-SANS-AVENIR) ; le nombre retiré par la purge naît sur les 70 %, voyage dans
RESULTATS_DES_VERSIONS et s'affiche (AFF-RETIRES-PAR-LA-PURGE) ; la carte des réglages voisins s'affiche sans seuil
(AFF-7) ; le Sharpe dégonflé forme ses groupes et son N sur TOUTES les versions jouées (A-1239, E3-VERSION-EST-UN-ESSAI) ;
AFF-6 dit INCONNU tant que la série PX1GR manque. Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py <racine> [--sans-sabotages]
    python3 -B tests/EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py --un-cas <CAS> <racine>      (protocole du prouveur)
    Rien n'est écrit dans la racine. Les racines fictives sont des dossiers temporaires de VRAIS fichiers, effacés.

LE SENS EN TÊTE — Les décisions sur lesquelles reposent ces cas :
  · loi R-505 v2, étape 3, n°49, A-674, A-692 : « on le calcule sur chaque jour […] une fois avec tous les cours, une
    fois en cachant ce qui suit ce jour ; si une décision change, le programme est refusé » ;
  · A-1106 : « Une opération retirée par la purge ne compte d'aucun côté ; leur nombre est affiché » ;
  · A-1066 (Jean-Luc, 27-11-2026 à 13h25) : « la carte des voisins reste AFFICHÉE comme diagnostic, sans seuil
    couperet » ;
  · A-1239 (Jean-Luc, 03-12-2026 à 21h15, « 1 ») : « la barre du juge (Sharpe dégonflé) compte toutes les versions
    jouées, regroupées par ressemblance » ; les versions sans opération entrent comme séries plates (A-1237) ; le
    contrôle 2 garde son k (A-1082) ;
  · A-210 décision 4 (« PX1GR est la bonne référence »), A-315, A-1231 : la source d'AFF-6 est tranchée, la série
    manque.
LES CAS :
  SA1  E3-SIGNAL-SANS-AVENIR  `COMPARER_L_ARRIVEE_DES_SIGNAUX.comparer` : un signal honnête (décide sur la veille et le
                        jour) passe ; un signal qui lit le lendemain est refusé (« signalé sur la série … seulement »).
  PU1  AFF-RETIRES-PAR-LA-PURGE  `JOUER_LES_VERSIONS.retirees_par_la_purge_70` : une opération des 70 % revendue après
                        la frontière est comptée (1), aucune → 0 ; la colonne est au contrat RESULTATS_DES_VERSIONS ;
                        `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage` la lit sur une chaîne fictive et
                        `afficher_les_retires_par_la_purge` la MONTRE ; le VRAI fichier assemblé d'IND-001-RETEST
                        (R-732 ; joué avant ce lot) → la raison « joué avant le lot R3B », jamais un zéro inventé.
  VO1  AFF-7            `AFFICHER_LE_VERDICT.carte_des_reglages_voisins` sur les VRAIS VOISINAGE.csv et
                        VOISINAGE_DU_JUGE.csv (R-732) : 26 voisins attendus (un cran, produit), 24 joués, 2 manquants
                        nommés, gagnants comptés ; la même carte par la porte (`mesures_des_70_pour_l_affichage`) ; la
                        carte des VRAIS résultats d'IND-001-RETEST E01 (réglages seulement) ; l'afficheur la montre.
  SD1  E3-VERSION-EST-UN-ESSAI · contrôle 1  `JUGER_UNE_FICHE._donnees_du_sharpe_de_l_envoi` et `_sharpe_degonfle`
                        sur une chaîne fictive : 6 versions jouées dont 2 sans opération, 2 envoyées → les groupes
                        couvrent les 6 (`versions_couvertes` = 6, `versions_jouees` = 6, 2 plates) ; le calcul refuse
                        des groupes qui ne couvrent que les versions envoyées.
  AC1  AFF-6            l'afficheur rend INCONNU « série PX1GR absente », jamais un chiffre.
LES SABOTAGES (R-731) : chacun fausse UN programme d'une copie de vrais fichiers et rejoue ses cas visés par
« --un-cas » ; au moins un doit tomber.

① RÔLE — Voir ci-dessus. ② CONTEXTE D'APPEL — À la main, le prouveur des lignes (« --un-cas »), le circuit des
  épreuves sur GitHub. ③ ENTRÉE — la racine d'un dépôt. ④ CONDITIONS D'ENTRÉE — DONNEES_LUES présentes ; numpy (SD1).
⑤ SORTIE — le code : 0 tout vert, 1 un rouge ou un sabotage qui ne mord pas, 2 impossible de jouer (R-734).
⑥ TRAITEMENT — `main`. ⑦ UNITÉ — euros, séances, dates AAAA-MM-JJ. ⑧ POURQUOI — R-731, R-732, R-734.
⑨ CE QUI CLOCHE — ① SA1 n'éprouve pas la boucle du soir de l'épreuve d'arrivée (34 min) : elle importe la même
  fonction ; sa série de sabotages est à REJOUER sur GitHub. ② PU1 et VO1 n'éprouvent pas l'APPEL dans
  `JOUER_LES_VERSIONS.main` (il faudrait jouer la moulinette) ni dans `_avant_le_regard` (il faudrait la porte entière) :
  ils sont relus. ③ SD1 remplace la frontière du juge par une date fixe.
⑩ EFFET — Dossiers temporaires, effacés. ⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné (300 s).
"""
import csv
import importlib.util
import os
import random
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
TEMPS_D_UN_CAS = 300
VRAI_ASSEMBLE = "etudes/IND-001-RETEST/moulinette_a_blanc_2024-2026/RESULTATS_IND-001-RETEST_E01.csv"
DONNEES_LUES = ("donnees/combinatoires/VOISINAGE.csv", "donnees/combinatoires/VOISINAGE_DU_JUGE.csv", VRAI_ASSEMBLE)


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


def _chaine(w, C, VC, lignes, champs):
    """Écrit une chaîne fictive CHAINE_S_E01 (résultats assemblés + journal « 2-assembler »). ① RÔLE — le terrain de la
    porte. ② CONTEXTE D'APPEL — PU1, VO1, SD1. ③ ENTRÉE — le dossier, le contrat, VERIFIER_LA_CHAINE, les lignes, les
    champs. ④ —. ⑤ SORTIE — Aucune valeur. [rend: rien] ⑥ TRAITEMENT — écrire. ⑦ —. ⑧ POURQUOI — éprouver la LECTURE de
    la porte. ⑨ CE QUI CLOCHE — le journal n'a qu'une étape. ⑩ EFFET — écrit sous `w`. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    ch = VC.dossier(w, "S", "E01")
    os.makedirs(ch, exist_ok=True)
    with open(os.path.join(ch, "assemble.csv"), "w", encoding="utf-8", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=champs, extrasaction="ignore")
        wr.writeheader()
        for l in lignes:
            wr.writerow(dict({c: "" for c in champs}, **l))
    with open(os.path.join(ch, VC.JOURNAL), "w", encoding="utf-8", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(VC.CHAMPS)
        wr.writerow(["2-assembler", "assemble.csv", "0" * 64, "2026-12-03T21:00"])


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


def _fiche(C, vid):
    """Une fiche marquée de moulinette. ⑤ SORTIE — UNE valeur. [rend: 1] ⑪ rend la main. [sort: non]"""
    return {"id": vid, C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: C.MARQUE_DE_MOULINETTE + " S E01"}


def cas_sa1(racine):
    """E3-SIGNAL-SANS-AVENIR. ① RÔLE — la comparaison refuse un signal qui lit le lendemain, garde l'honnête.
    ② CONTEXTE D'APPEL — `main`, `--un-cas SA1`. ③ ENTRÉE — la racine. ④ —. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — une série de 60 séances (prix tirés, graine fixe) ; honnête : signale j si close[j] < close[j-1] ;
    tricheur : signale j si close[j+1] > close[j] ; `comparer(sig, s, dans)` sans mémoire. ⑦ UNITÉ — rangs.
    ⑧ POURQUOI — n°49, A-674. ⑨ —. ⑩ —. ⑪ rend la main. [sort: non]"""
    M = module(racine, "COMPARER_L_ARRIVEE_DES_SIGNAUX", "cmp_sa1")
    h = random.Random(20261203)
    s = [{"date": "2025-%02d-%02d" % (1 + i // 25, 1 + i % 25), "close": 100 + h.gauss(0, 3)} for i in range(60)]
    honnete = lambda x: [{"i": j} for j in range(1, len(x)) if x[j]["close"] < x[j - 1]["close"]]
    tricheur = lambda x: [{"i": j} for j in range(len(x) - 1) if x[j + 1]["close"] > x[j]["close"]]
    m_h, n_h, sig_h, _hh = M.comparer(honnete, s, lambda d: True)
    m_t, _n_t, _s_t, _ht = M.comparer(tricheur, s, lambda d: True)
    ok = m_h is None and n_h == 60 and sig_h > 0 and m_t is not None and "seulement" in m_t
    return ok, "honnête : %s, %d dates, %d signalées · tricheur : %s" % (m_h, n_h, sig_h, (m_t or "")[:120])


def cas_pu1(racine):
    """AFF-RETIRES-PAR-LA-PURGE. ① RÔLE — le nombre naît sur les 70 %, voyage, s'affiche. ② CONTEXTE D'APPEL — `main`,
    `--un-cas PU1`. ③ ENTRÉE — la racine. ④ —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — ① 60 séances, frontière
    à la 41e, horizon 5 : A (signal rang 2, vendue rang 6) gardée, B (signal rang 10, vendue rang 45, APRÈS la
    frontière) purgée → 1 ; sans B → 0 ; sans aucune opération → 0, horizon 5 et « aucune » (réunion 3 bis, S16) · ② la colonne au contrat · ③ chaîne fictive portant « 1 » → la porte rend
    n_purgees 1, l'afficheur MONTRE 1 · ④ le VRAI fichier assemblé (sans la colonne) → raison, purge None.
    ⑦ UNITÉ — opérations. ⑧ POURQUOI — A-1106. ⑨ —. ⑩ dossiers temporaires. ⑪ rend la main. [sort: non]"""
    JV = module(racine, "JOUER_LES_VERSIONS", "jouer_pu1")
    MJ = module(racine, "MODULE_JUGEMENT", "jug_pu1")
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_pu1")
    JF = module(racine, "JUGER_UNE_FICHE", "juger_pu1")
    AV = module(racine, "AFFICHER_LE_VERDICT", "aff_pu1")
    cal = ["2025-%02d-%02d" % (1 + i // 25, 1 + i % 25) for i in range(60)]

    def op(i, k, net):
        return {"valeur": "AAA", "date_signal": cal[i], "date_entree": cal[i + 1], "date_sortie": cal[k],
                "net": net, "net_glissement_paye": net - 1.0, "motif": "TP"}
    A, B = op(2, 6, 100.0), op(10, 45, -50.0)
    n1 = JV.retirees_par_la_purge_70(MJ, [A, B], set(cal), 5, cal[40])
    n0 = JV.retirees_par_la_purge_70(MJ, [A], set(cal), 5, cal[40])
    # réunion 3 bis (S16 du lot A, avis du superviseur R-759 de la réunion 3) : AUCUNE opération — JOUER appelle
    # `retirees_par_la_purge_70` sans condition ; la coupure doit rendre 0, horizon chiffré comme « aucune »
    vides = (JV.retirees_par_la_purge_70(MJ, [], set(cal), 5, cal[40]),
             JV.retirees_par_la_purge_70(MJ, [], set(cal), None, cal[40]))
    au_contrat = C.COLONNE_DES_RETIREES_PAR_LA_PURGE_70 in C.RESULTATS_DES_VERSIONS
    w = tempfile.mkdtemp(prefix="r3b_pu1_")
    try:
        _chaine(w, C, JF.VC, [{"id_version": "S-E01-0001", "embargo_seances": "21",
                               C.COLONNE_DES_RETIREES_PAR_LA_PURGE_70: str(n1)}], list(C.RESULTATS_DES_VERSIONS))
        m = JF.mesures_des_70_pour_l_affichage(w, _fiche(C, "S-E01-0001"))
        e, v, conf, _r = AV.afficher_les_retires_par_la_purge({}, {"purge": m["purge"]})
        shutil.rmtree(w)
        w = tempfile.mkdtemp(prefix="r3b_pu1v_")
        vrai = list(csv.DictReader(open(os.path.join(racine, VRAI_ASSEMBLE), encoding="utf-8")))
        _chaine(w, C, JF.VC, vrai[:50], list(vrai[0].keys()))
        mv = JF.mesures_des_70_pour_l_affichage(w, _fiche(C, vrai[0]["id_version"]))
    finally:
        shutil.rmtree(w, ignore_errors=True)
    ok = (n1 == 1 and n0 == 0 and vides == (0, 0) and au_contrat and (m["purge"] or {}).get("n_purgees") == 1 and e == "MONTRE" and v == 1
          and mv["purge"] is None and "avant le lot R3B" in mv["raisons"]["purge"])
    return ok, "purgées %s / %s / sans opération %s · au contrat %s · porte %s · affiché %s %s · vrai fichier : %s" % (
        n1, n0, vides, au_contrat, m["purge"], e, v, mv["raisons"]["purge"][:90])


def _lignes_de_grille(D, sans):
    """Les 27 combinaisons tp 3-5 %, sl 2-3 %, horizon 5-15 autour du centre (4 %, 2,5 %, 10) moins `sans`.
    ⑤ SORTIE — UNE valeur : liste de lignes de résultats. [rend: 1] ⑪ rend la main. [sort: non]"""
    lignes, k = [], 0
    for tp in ("0.03", "0.04", "0.05"):
        for sl in ("0.02", "0.025", "0.03"):
            for hz in ("5", "10", "15"):
                k += 1
                vid = "S-E01-%04d" % k
                if vid in sans:
                    continue
                lignes.append({"id_version": vid, "tp": tp, "sl": sl, "horizon": hz, "univers": "AC",
                               "quand_jouer": "toujours", "operations_70": "10",
                               "gain_net_euros_70": "%.2f" % (100.0 if k % 2 else -100.0)})
    # une version d'un autre univers aux mêmes réglages : jamais un voisin
    lignes.append({"id_version": "S-E01-0099", "tp": "0.03", "sl": "0.02", "horizon": "5", "univers": "BNP",
                   "quand_jouer": "toujours", "operations_70": "1", "gain_net_euros_70": "1.00"})
    return lignes


def cas_vo1(racine):
    """AFF-7. ① RÔLE — la carte des voisins, sans seuil, sur les vrais fichiers de voisinage. ② CONTEXTE D'APPEL —
    `main`, `--un-cas VO1`. ③ ENTRÉE — la racine. ④ —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — ① 27 versions
    (centre S-E01-0014 : 4 %, 2,5 %, 10), deux retirées (0001, 0027) et une d'un autre univers → 26 attendus, 24
    trouvés, 2 manquants, gagnants = voisins impairs trouvés · ② la porte sur une chaîne fictive (VOISINAGE copiés) →
    la même carte · ③ les VRAIS résultats d'IND-001-RETEST E01 (R-732) : la carte de la version 0001 se calcule (réglages
    seulement, aucun chiffre lu) · ④ l'afficheur MONTRE la carte. ⑦ UNITÉ — euros. ⑧ POURQUOI — A-1066.
    ⑨ — ⑩ dossiers temporaires. ⑪ rend la main. [sort: non]"""
    AV = module(racine, "AFFICHER_LE_VERDICT", "aff_vo1")
    D = module(racine, "DECLINER_LES_STRATEGIES", "decl_vo1")
    PR = module(racine, "PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES", "prep_vo1")
    COM = module(racine, "COMMUN", "commun_vo1")
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_vo1")
    JF = module(racine, "JUGER_UNE_FICHE", "juger_vo1")
    vois = {x["parametre"]: x for x in PR.lire_tableau(os.path.join(racine, DONNEES_LUES[0]))}
    juge = COM.lire_reglages_du_voisinage_du_juge(os.path.join(racine, DONNEES_LUES[1]))
    lignes = _lignes_de_grille(D, {"S-E01-0001", "S-E01-0027"})
    carte, r = AV.carte_des_reglages_voisins(lignes, "S-E01-0014", vois, juge)
    attendus_gagnants = sum(1 for l in lignes if l["univers"] == "AC" and l["id_version"] != "S-E01-0014"
                            and float(l["gain_net_euros_70"]) > 0)
    w = tempfile.mkdtemp(prefix="r3b_vo1_")
    try:
        for rel in DONNEES_LUES[:2]:
            os.makedirs(os.path.dirname(os.path.join(w, rel)), exist_ok=True)
            shutil.copyfile(os.path.join(racine, rel), os.path.join(w, rel))
        _chaine(w, C, JF.VC, lignes, list(C.RESULTATS_DES_VERSIONS))
        m = JF.mesures_des_70_pour_l_affichage(w, _fiche(C, "S-E01-0014"))
    finally:
        shutil.rmtree(w, ignore_errors=True)
    vrai = list(csv.DictReader(open(os.path.join(racine, VRAI_ASSEMBLE), encoding="utf-8")))
    cv, rv = AV.carte_des_reglages_voisins(vrai, vrai[0]["id_version"], vois, juge)
    e, v, _c, _r = AV.afficher_les_reglages_voisins({}, {"carte_des_voisins": carte})
    ok = (carte is not None and carte["attendus"] == 26 and carte["trouves"] == 24 and len(carte["manquants"]) == 2
          and carte["gagnants_70"] == attendus_gagnants and all(x["id_version"] != "S-E01-0099" for x in carte["voisins"])
          and m["carte_des_voisins"] == carte and cv is not None and cv["attendus"] > 0 and e == "MONTRE" and v == carte)
    return ok, "carte : %s attendus, %s trouvés, manquants %s, gagnants %s (attendu %d) · porte identique %s · vraie " \
               "ligne : %s attendus, %s trouvés (%s) · affiché %s" % (
                   (carte or {}).get("attendus"), (carte or {}).get("trouves"), (carte or {}).get("manquants"),
                   (carte or {}).get("gagnants_70"), attendus_gagnants, m["carte_des_voisins"] == carte,
                   (cv or {}).get("attendus"), (cv or {}).get("trouves"), rv, e)


def cas_sd1(racine):
    """A-1239 · E3-VERSION-EST-UN-ESSAI. ① RÔLE — N et les groupes du Sharpe dégonflé sur TOUTES les versions jouées.
    ② CONTEXTE D'APPEL — `main`, `--un-cas SD1`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — numpy. ⑤ SORTIE — DEUX
    valeurs. [rend: 2] ⑥ TRAITEMENT — ① chaîne fictive : 6 versions jouées (assemblé), séries des 70 % pour 4 (gains
    tirés, graine fixe, 80 séances de 2024), 2 sans opération · ② 2 versions envoyées, chacune avec un jeu des 30 % (5
    opérations sur 40 séances de 2025, clôtures fixes) · ③ `_donnees_du_sharpe_de_l_envoi` → jouees 6, plates 2, groupes
    couvrant les 6 · ④ `_sharpe_degonfle` pour la première → versions_couvertes 6, versions_jouees 6, 2 jugées sur les
    30 % · ⑤ le calcul REFUSE des groupes qui ne couvrent que les 2 envoyées quand 6 ont été jouées. ⑦ UNITÉ — euros,
    fractions. ⑧ POURQUOI — A-1239 (Bailey et López de Prado 2014 : « chaque backtest lancé »). ⑨ ⑨ ③ de l'en-tête.
    ⑩ dossiers temporaires. ⑪ rend la main. [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_sd1")
    JF = module(racine, "JUGER_UNE_FICHE", "juger_sd1")
    MJ = module(racine, "MODULE_JUGEMENT", "jug_sd1")
    h = random.Random(20261203)
    d70 = ["2024-%02d-%02d" % (1 + i // 20, 1 + i % 20) for i in range(80)]
    d30 = ["2025-%02d-%02d" % (1 + i // 20, 1 + i % 20) for i in range(40)]
    ids = ["S-E01-%04d" % k for k in range(1, 7)]
    series = {v: {d: round(h.gauss(10, 300), 2) for d in d70 if h.random() < 0.6} for v in ids[:4]}
    w = tempfile.mkdtemp(prefix="r3b_sd1_")
    try:
        _chaine(w, C, JF.VC, [{"id_version": v} for v in ids], list(C.RESULTATS_DES_VERSIONS))
        # A-1294 (05-12-2026) : les séries en morceaux (un par version qui en a), le relevé par l'outil unique
        morceaux = [[[v, d, g] for d, g in sorted(s.items())] for v, s in series.items()]
        f = os.path.join(w, _outil_des_morceaux().poser(w, JF.VC.dossier(w, "S", "E01"), morceaux, [ids[0]],
                                                        JF.KR, JF.VC, C)[0])
        JF.JS.frontiere_au_calendrier = lambda fiche, racine=None: ("2025-01-01",)
        cours = {"AAA": [{"date": d, "close": 100.0 + i % 7} for i, d in enumerate(d30)]}
        etats = {}
        for n, v in enumerate(ids[:2]):
            ops = [{"valeur": "AAA", "date_entree": d30[4 * k + n], "date_sortie": d30[4 * k + n + 3],
                    "net": 50.0 * (1 if (k + n) % 3 else -1), "pe": 100.0 + (4 * k + n) % 7, "motif": "TP"}
                   for k in range(5)]
            etats[v] = {"jeu": {"ops": ops, "cours": cours}, "seances_d_examen": d30, "fiche": _fiche(C, v),
                        "raisons": {}}
        envoi = JF._donnees_du_sharpe_de_l_envoi(w, ids[:2], etats, f)
        m, r = JF._sharpe_degonfle(w, _fiche(C, ids[0]), None, envoi)
    finally:
        shutil.rmtree(w, ignore_errors=True)
    couverts = sum(len(g) for g in envoi.get("groupes") or [])
    a = [0.001 * ((i % 5) - 2) for i in range(40)]
    refus, raison_refus = MJ.mesurer_le_sharpe_degonfle_par_groupes(a, [[a], [a[::-1]]], versions_envoyees=6)
    ok = (not envoi.get("raison") and envoi.get("jouees") == ids and envoi.get("plates") == 2 and couverts == 6
          and m is not None and m.get("versions_couvertes") == 6 and m.get("versions_jouees") == 6
          and m.get("versions_jugees_sur_les_30") == 2 and refus is None and "6 ont été envoyées" in raison_refus)
    return ok, "envoi : raison %r, jouées %s, plates %s, couvertes %d, groupes %d · mesure : %s · groupes partiels : %s" % (
        envoi.get("raison"), len(envoi.get("jouees") or []), envoi.get("plates"), couverts,
        len(envoi.get("groupes") or []), {k: (m or {}).get(k) for k in ("versions_couvertes", "nombre_d_essais",
                                                                        "versions_jouees")} if m else r,
        raison_refus[:80])


def cas_ac1(racine):
    """AFF-6. ① RÔLE — INCONNU dit, jamais un chiffre. ② `main`, `--un-cas AC1`. ③ la racine. ④ —. ⑤ DEUX valeurs.
    [rend: 2] ⑥ appeler l'afficheur. ⑦ —. ⑧ A-210, A-315, A-1231. ⑨ —. ⑩ —. ⑪ rend la main. [sort: non]"""
    AV = module(racine, "AFFICHER_LE_VERDICT", "aff_ac1")
    e, v, c, r = AV.afficher_l_achat_conservation({}, {})
    return e == "INCONNU" and v is None and c is None and "absentes des mesures" in r, "%s %s %s" % (e, v, r[:80])


CAS = [("SA1", cas_sa1), ("PU1", cas_pu1), ("VO1", cas_vo1), ("SD1", cas_sd1), ("AC1", cas_ac1)]
CAS_LONGS = []
# (nom, ce qui est faussé, programme, ancre exacte, remplacement, cas qui doivent tomber)
SABOTAGES = [
    ("R1", "comparer ne regarde plus que la série coupée", "COMPARER_L_ARRIVEE_DES_SIGNAUX.py",
     "        if coupes[j] != (j in entiere):\n", "        if False:\n", ["SA1"]),
    ("R2", "la purge n'est plus comptée", "JOUER_LES_VERSIONS.py",
     '    return int(c["n_purgees"])\n', '    return 0\n', ["PU1"]),
    # réunion 3 bis : S16 du lot A porté ici — sans opération, la coupure ne rend plus le nombre purgé
    ("R12", "sans opération, la coupure ne rend plus n_purgees (S16 du lot A)", "MODULE_JUGEMENT.py",
     '"embargo_seances": embargo_seances, "n_purgees": 0}', '"embargo_seances": embargo_seances}', ["PU1"]),
    # R3 réancré le 09-12-2026 (A-1349, cause 04 des rouges du certificat du 09-12 à 09h55 : « trouvée 0 fois ») : E4-2
    # (A-1301, 05-12-2026) a ajouté des colonnes APRÈS celle de la purge ; même geste saboté : la colonne sort du contrat.
    ("R3", "la colonne sort du contrat", "CONTRATS_DES_FICHIERS.py",
     "    COLONNE_DES_RETIREES_PAR_LA_PURGE_70,\n    # E4-2 (A-1301)", "    # E4-2 (A-1301)", ["PU1"]),
    ("R4", "une colonne absente devient zéro", "JUGER_UNE_FICHE.py",
     "    if texte.isdigit():\n", "    texte = texte or \"0\"\n    if texte.isdigit():\n", ["PU1"]),
    ("R5", "les voisins ignorent l'univers", "AFFICHER_LE_VERDICT.py",
     "        if any(D.reglage_d_une_version(l, p)[1] != fixes[p] for p in fixes):\n            continue\n", "", ["VO1"]),
    ("R6", "deux crans au lieu du réglage du juge", "AFFICHER_LE_VERDICT.py",
     '    n = int(reglages_du_juge["pas_de_part_et_d_autre"])\n',
     '    n = int(reglages_du_juge["pas_de_part_et_d_autre"]) + 1\n', ["VO1"]),
    ("R7", "les groupes ne couvrent que les versions envoyées", "JUGER_UNE_FICHE.py",
     # ancre recalée au lot ONC-REPLI (09-12-2026) : le juge appelle `regrouper_en_disant_la_methode` (même sabotage)
     "        groupes, methode, r_methode = KR.regrouper_en_disant_la_methode(list(jouees), gains, None)\n",
     "        groupes, methode, r_methode = KR.regrouper_en_disant_la_methode(list(versions), gains, None)\n", ["SD1"]),
    ("R8", "N ne compte que les versions envoyées", "JUGER_UNE_FICHE.py",
     '    jouees = envoi.get("jouees") or envoi["versions"]\n', '    jouees = envoi["versions"]\n', ["SD1"]),
    ("R9", "les versions sans opération écartées", "JUGER_UNE_FICHE.py",
     "    par_version, plates, r_c = series_de_toutes_les_versions_jouees(par_version, jouees)\n"
     "    if par_version is None:\n        return {\"versions\": versions,",
     "    jouees = [v for v in jouees if v in par_version]; plates, r_c = 0, ''\n"
     "    if par_version is None:\n        return {\"versions\": versions,", ["SD1"]),
    ("R10", "membres sans série ignorés du compte", "MODULE_SHARPE_DEGONFLE.py",
     "    couvertes = sum(len(g) for g in groupes) + sum(sans)\n", "    couvertes = sum(len(g) for g in groupes)\n",
     ["SD1"]),
    ("R11", "AFF-6 invente un chiffre", "AFFICHER_LE_VERDICT.py",
     "        return INCONNU, None, None, \"INCONNU — période ou opérations absentes des mesures\"\n",
     "        return MONTRE, 0.0, None, \"\"\n", ["AC1"]),
]


def jouer_un_cas(racine, nom):
    """Joue un cas dans CE processus. ① RÔLE — le protocole « --un-cas ». ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la racine, le nom. ④ CONDITIONS D'ENTRÉE — un nom de CAS. ⑤ SORTIE — DEUX valeurs : vrai/faux, détail.
    [rend: 2] ⑥ TRAITEMENT — une exception est un rouge (R-734). ⑦ —. ⑧ POURQUOI — le prouveur. ⑨ —. ⑩ celui du cas.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    try:
        return dict(CAS + CAS_LONGS)[nom](os.path.abspath(racine))
    except Exception as e:  # noqa: BLE001
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def _copie_sabotee(source, cible, avant, apres, travail):
    """Une racine de VRAIS fichiers : programmes/ et tests/ copiés, DONNEES_LUES copiées, UN programme faussé.
    ① RÔLE — terrain d'un sabotage. ② `main`. ③ la source, le programme, l'ancre, le remplacement, le dossier.
    ④ l'ancre existe une fois (vérifié par `main`). ⑤ UNE valeur : le dossier. [rend: 1] ⑥ copytree, copyfile, réécrire.
    ⑦ —. ⑧ ne jamais écrire dans la source. ⑨ —. ⑩ écrit sous `travail`. ⑪ rend la main. [sort: non]"""
    d = tempfile.mkdtemp(prefix="sab_", dir=travail)
    for x in ("programmes", "tests"):
        shutil.copytree(os.path.join(source, x), os.path.join(d, x), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for rel in DONNEES_LUES:
        os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
        shutil.copyfile(os.path.join(source, rel), os.path.join(d, rel))
    f = os.path.join(d, "programmes", cible)
    texte = open(f, encoding="utf-8").read()
    os.remove(f)
    open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
    return d


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ② le bas du fichier. ③ `argv`. ④ —. ⑤ UNE valeur : 0, 1 ou 2. [rend: 1]
    ⑥ « --un-cas CAS RACINE » : ce cas seul (2 : cas inconnu) ; sinon les cas, puis, verts et sans
    « --sans-sabotages », chaque sabotage rejoue ses cas visés dans un processus neuf ; ancre absente ou double → 2.
    ⑦ —. ⑧ R-731, R-734. ⑨ un sabotage ne rejoue que ses cas visés. ⑩ dossiers temporaires. ⑪ rend la main ;
    processus bornés. [sort: non]"""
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
    travail = tempfile.mkdtemp(prefix="lot_r3b_", dir=base)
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
