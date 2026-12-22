#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_M_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver les lignes du lot M (moulinette et tri sur les 70 %) branchées le 03-12-2026 :
la moulinette LIT le découpage figé des types de marché et le découpage du jour même (E2-1, E2-5), garde pour chaque
version son résultat par type de marché (E3-MESURES-PAR-TYPE, A-1220 ②) et l'alerte sans vente au-delà de la 20e
séance (E3-S1) ; la combinatoire porte toujours les sœurs « sans délai » et « toujours » (E3-S2, A-1220 ①) ; la grille
d'une stratégie porte toujours « toujours », « sans stop » et « aucune » (A-1225) ; l'envoi au juge est exactement la
liste triée (E4-TOUTES). Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py <racine> [--sans-sabotages] [--long]
    python3 -B tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py --un-cas <CAS> <racine>      (protocole du prouveur)
    Rien n'est écrit dans la racine : chaque sabotage vit dans une copie de programmes/ sous un dossier temporaire
    (le reste de la racine y est LIÉ), effacé à la fin ; M7 (--long) joue dans une copie jetable.

LE SENS EN TÊTE — Les décisions sur lesquelles reposent ces cas :
  · A-1220 (Jean-Luc, 03-12-2026 à 14h23) : « on la juge seulement là où elle achète, mais est-ce que j'ai bien
    l'information quelque part qui est gardée de savoir comment elle se comporte ailleurs » → ① la sœur « toujours »
    de chaque combinaison est jouée ; ② le résultat par type de marché de chaque version est gardé ;
  · A-1099 (Jean-Luc, 27-11-2026 à 19h27) : la liste porte TOUJOURS la version « sans délai » ;
  · A-1222 : le figé des types de marché du lot T existe, la moulinette le LIT ; A-1105 : où une version joue se
    mesure le jour même ; loi R-505 v2, étape 3 : « mesure pour chacune le gain, les opérations, le résultat par
    époque et par type de marché » ; « LA SORTIE » ① : alerte sans vente au-delà de la 20e séance ;
  · A-1225 (Jean-Luc, 03-12-2026 à 15h06) et A-541 (« toutes les stratégies reçoivent la même grille ») : la grille
    vient de donnees/combinatoires/VOISINAGE.csv, la fiche ajoute, jamais ne retire ;
  · loi R-505 v2, étape 4 (A-775) : partent au juge TOUTES les versions bonnes sur les 70 %.
LES CAS :
  M1  E2-1, E2-5        `JOUER_LES_VERSIONS.lire_les_types_de_marche` et `lire_l_option_des_types_figes` : le VRAI figé
                        du contrat (R-732 : ses lignes de 2024 relues à la main, jamais 2000-2023), le découpage du jour
                        même égal à `decoupage_par_defaut` ; un figé à l'empreinte fausse est refusé ; l'option lue.
  M2  E3-MESURES-PAR-TYPE `JOUER_LES_VERSIONS.mesures_par_type` : opérations fictives sur un calendrier fictif, la vraie
                        coupe du juge ; rangement au SIGNAL (jour même) et à l'ACHAT (après coup) ; un jour sans type
                        → INCONNU ; les 30 % et la bande exclus ; garde-fou des sommes ; noms des colonnes du contrat.
  M3  E3-S1             `JOUER_LES_VERSIONS.operations_au_dela_de_l_alerte` : 25 séances aux 70 % comptée, 20 non,
                        25 dans les 30 % non.
  M4  E3-S2             `DECLINER_LES_STRATEGIES.soeurs_manquantes` sur le VRAI tableau d'IND-001-RETEST (R-732) :
                        rien ne manque ; sans « aucune », sans « toujours », sans ligne et fiche restreinte : refusé,
                        et `verifier` le dit.
  M5  A-1225            `PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.mots_toujours_presents` : la grille
                        fabriquée par `preparer` depuis le VRAI VOISINAGE.csv et la VRAIE fiche d'IND-001-RETEST porte
                        les trois mots ; un voisinage sans « sans stop » est refusé.
  M6  E4-TOUTES         `PREPARER_J1PREP.envoi_qui_n_est_pas_le_tri` : exact → rien ; moins, plus, double → refus.
  M8  (long, --long)    A-1221 : `REFAIRE_LE_TEMOIN_DES_RESULTATS.main` rejoue trois versions de C5E10-OBS-V1 (2024-2025)
                        SANS le témoin à côté, compte un chiffre changé à la main dans la COPIE du témoin, imprime.
  M7  (long, --long)    le VRAI JOUER, fiche d'essai ESSAI-C5-2000-2026 (A-853, famille déjà jouée ; essai déclaré
                        A-863) sur les 20 ans : les colonnes par type sont écrites, leurs sommes redonnent les « _70 »,
                        le figé écrit est celui du contrat. AUCUN chiffre de 2000-2023 n'est affiché.
LES SABOTAGES (R-731) : chacun fausse UN programme d'une copie, rejoue ses cas visés par « --un-cas » ; au moins un
doit tomber. Ceux qui visent M7 ne se jouent qu'avec --long.

① RÔLE — Voir ci-dessus. ② CONTEXTE D'APPEL — À la main, le prouveur des lignes (« --un-cas »), le circuit des
  épreuves sur GitHub (M7 et ses sabotages). ③ ENTRÉE — la racine d'un dépôt (programmes/, donnees/). ④ CONDITIONS
  D'ENTRÉE — le figé du contrat, sa fiche, l'indice, les réglages des types de marché, VOISINAGE.csv, le tableau
  d'IND-001-RETEST, le registre et le référentiel lisibles. ⑤ SORTIE — le code : 0 tout vert, 1 un rouge ou un sabotage
  qui ne mord pas, 2 impossible de jouer (R-734). ⑥ TRAITEMENT — `main`. ⑦ UNITÉ — euros, séances, dates AAAA-MM-JJ.
⑧ POURQUOI — R-731, R-732, R-734.
⑨ CE QUI CLOCHE — ① M1 ne prouve pas que le figé est JUSTE (lot T) : il prouve qu'il est LU tel qu'écrit. ② L'appel de
  `envoi_qui_n_est_pas_le_tri` dans `PREPARER_J1PREP.preparer` n'est éprouvé par aucun cas (il faudrait une chaîne
  complète) : nommé au superviseur. ③ M7 dépasse 2 minutes : il part sur GitHub. ④ Les chiffres de M7 dépendent des
  dividendes (lot D) : M7 ne compare que des sommes, jamais un chiffre figé.
⑩ EFFET — Dossiers temporaires, effacés. ⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné (300 s, 900 s
  pour M7).
"""
import csv
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
TEMPS_D_UN_CAS = 300
TEMPS_DE_M7 = 900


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


def cas_m1(racine):
    """E2-1, E2-5. ① RÔLE — la moulinette lit le figé nommé et le découpage du jour même. ② CONTEXTE D'APPEL — `main`,
    `--un-cas M1`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — figé du contrat, indice, réglages. ⑤ SORTIE — DEUX
    valeurs : vert ?, détail. [rend: 2] ⑥ TRAITEMENT — ① les séances de 2024 à 2026 du VRAI figé, lues par csv ici
    (R-732), contre `lire_les_types_de_marche` · ② « jour_meme » contre `decoupage_par_defaut` · ③ même chemin, empreinte
    fausse → ValueError « empreinte » · ④ `lire_l_option_des_types_figes` : défaut, option, option double.
    ⑦ UNITÉ — dates. ⑧ POURQUOI — A-1222, A-1105. ⑨ CE QUI CLOCHE — lit l'indice réel en entier (le jour même se
    calcule sur le passé) ; seules des dates de 2024 sont comparées. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_m1")
    JV = module(racine, "JOUER_LES_VERSIONS", "jouer_m1")
    MJ = module(racine, "MODULE_JUGEMENT", "jug_m1")
    Q = module(racine, "MODULE_QUAND_JOUER", "quand_m1")
    case = C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE
    chemin = case[len(C.MARQUE_DES_TYPES_DE_MARCHE_FIGES):].rsplit("@", 1)[0].strip()
    vraies = [l for l in csv.DictReader(open(os.path.join(racine, chemin), encoding="utf-8"))
              if l["date"] >= "2024-01-01"]
    seances = [l["date"] for l in vraies]
    # UNE RACINE DE DONNÉES À PART, FAITE DE VRAIES COPIES : la lecture du juge refuse un figé dont le chemin réel sort de
    # la racine (`lire_la_case_des_types_de_marche`, ③) ; une copie de sabotage ou du prouveur LIE donnees/, ce qui la
    # ferait refuser pour une autre raison que celle éprouvée.
    w = tempfile.mkdtemp(prefix="lot_m1_")
    try:
        for rel in (os.path.dirname(chemin), os.path.join("donnees", "sources_indice", "INDICE_CAC40.csv"),
                    os.path.join("donnees", "CALENDRIER_EURONEXT.csv"),
                    os.path.join("donnees", "REGLAGES_DES_TYPES_DE_MARCHE.csv")):
            src, dst = os.path.join(racine, rel), os.path.join(w, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            (shutil.copytree if os.path.isdir(src) else shutil.copyfile)(src, dst)
        return _cas_m1_sur(w, C, JV, MJ, Q, case, vraies, seances)
    finally:
        shutil.rmtree(w, ignore_errors=True)


def _cas_m1_sur(w, C, JV, MJ, Q, case, vraies, seances):
    """Le corps de M1 sur la racine de données `w`. ① RÔLE — voir `cas_m1`. ② CONTEXTE D'APPEL — `cas_m1`.
    ③ ENTRÉE — la racine de données, les modules, la case, les lignes réelles, leurs dates. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — ⑥ de `cas_m1`. ⑦ UNITÉ — dates. ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    d = JV.lire_les_types_de_marche(w, MJ, case, seances)
    attendu = {l["date"]: l["type"] for l in vraies}
    ok_fige = d.get("apres_coup") == attendu
    jm = Q.decoupage_par_defaut(w)
    ok_jm = d.get("jour_meme") == {s: jm.types.get(s, Q.INCONNU) for s in seances} and jm.jour_meme
    differents = sum(1 for s in seances if d["jour_meme"][s] != d["apres_coup"][s])
    faux = case.rsplit("@", 1)[0] + "@ 0000000000000000"
    try:
        JV.lire_les_types_de_marche(w, MJ, faux, seances)
        ok_refus, refus = False, "accepté"
    except ValueError as e:
        ok_refus, refus = "empreinte" in str(e), str(e)[:120]
    o1 = JV.lire_l_option_des_types_figes(["a", "b"], case)
    o2 = JV.lire_l_option_des_types_figes(["a", JV.OPTION_TYPES_FIGES + "X @ 1"], case)
    o3 = JV.lire_l_option_des_types_figes([JV.OPTION_TYPES_FIGES + "X", JV.OPTION_TYPES_FIGES + "Y"], case)
    ok_opt = o1 == (case, None) and o2 == ("X @ 1", None) and o3[0] is None and o3[1]
    # les deux découpages doivent différer quelque part, sinon confondre l'un avec l'autre passerait (sabotage S2)
    ok = ok_fige and ok_jm and ok_refus and ok_opt and differents > 0
    return ok, ("figé lu = lignes 2024-2026 du fichier %s · jour même = decoupage_par_defaut %s (%d séances sur %d où "
                "les deux diffèrent) · empreinte fausse refusée %s (%s) · option %s"
                % (ok_fige, ok_jm, differents, len(seances), ok_refus, refus, ok_opt))


def _calendrier(n=100):
    """Un calendrier fictif de `n` séances. ① RÔLE — terrain de M2 et M3. ② CONTEXTE D'APPEL — `cas_m2`, `cas_m3`.
    ③ ENTRÉE — n. ④ CONDITIONS D'ENTRÉE — n ≤ 300. ⑤ SORTIE — UNE valeur : liste de dates. [rend: 1] ⑥ TRAITEMENT —
    jours ouvrés depuis le 2030-01-01 (date fictive, aucun cours réel). ⑦ UNITÉ — dates. ⑧ POURQUOI — rien de réel n'est
    lu. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    import datetime as dt
    d, r = dt.date(2030, 1, 1), []
    while len(r) < n:
        if d.weekday() < 5:
            r.append(d.isoformat())
        d += dt.timedelta(days=1)
    return r


def _op(cal, i_signal, duree, net):
    """Une opération fictive. ① RÔLE — fabriquer. ② CONTEXTE D'APPEL — M2, M3. ③ ENTRÉE — calendrier, rang du signal,
    durée en séances, gain. ④ CONDITIONS D'ENTRÉE — rangs dans le calendrier. ⑤ SORTIE — UNE valeur : dict. [rend: 1]
    ⑥ TRAITEMENT — achat le lendemain du signal (R-601), vente `duree` séances après l'achat. ⑦ UNITÉ — euros.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    return {"valeur": "FICT", "date_signal": cal[i_signal], "date_entree": cal[i_signal + 1],
            "date_sortie": cal[i_signal + 1 + duree], "net": float(net), "motif": "TP" if net > 0 else "SL", "px": 1.0,
            # réunion 2 (lot V, A-1068 (c)) : le gain jugé et trié est glissement compris — 10 € de glissement fictif
            "net_glissement_paye": float(net) - 10.0}


def cas_m2(racine):
    """E3-MESURES-PAR-TYPE. ① RÔLE — le rangement par type de chaque version. ② CONTEXTE D'APPEL — `--un-cas M2`.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — 100 séances
    fictives, frontière à la 70e, horizon 5 ; opérations : A signal en HAUSSE_CALME mais achat en BAISSE_AGITEE (les
    deux découpages se séparent), B signal un jour sans type, C dans les 30 %, D dans la bande ; attendus écrits à la
    main ; `res_70` réel de `partie_de_reglage` ; `res_70` faussé → ValueError ; noms des colonnes au contrat.
    ⑦ UNITÉ — euros. ⑧ POURQUOI — A-1220 ②, loi étape 3. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_m2")
    JV = module(racine, "JOUER_LES_VERSIONS", "jouer_m2")
    MJ = module(racine, "MODULE_JUGEMENT", "jug_m2")
    cal = _calendrier()
    front = cal[70]
    A, B, Cc, D = _op(cal, 10, 3, 300), _op(cal, 20, 3, -200), _op(cal, 80, 3, 999), _op(cal, 60, 3, 555)
    ops = [A, B, Cc, D]
    jm = {s: "HAUSSE_CALME" for s in cal}
    del jm[B["date_signal"]]                      # jour sans type → INCONNU
    jm[A["date_entree"]] = "BAISSE_CALME"         # le lendemain du signal : un autre type, jamais lu par le jour même
    ac = {s: "BAISSE_AGITEE" for s in cal}
    ac[A["date_signal"]] = "HAUSSE_AGITEE"        # le jour du signal : un autre type, jamais lu par l'après coup
    _emb, r70 = JV.partie_de_reglage(MJ, [A, B], set(cal), 5, front)   # sans C et D : la coupe de main les refuserait
    d = JV.mesures_par_type(MJ, ops, set(cal), 5, front, {"jour_meme": jm, "apres_coup": ac}, r70, C)
    col = C.colonne_par_type
    ok_jm = (d[col("operations", "jour_meme", "HAUSSE_CALME")] == 1
             and d[col("gain_net_euros", "jour_meme", "HAUSSE_CALME")] == "290.00"     # 300 − 10 de glissement
             and d[col("operations", "jour_meme", "INCONNU")] == 1
             and d[col("gain_net_euros", "jour_meme", "INCONNU")] == "-210.00")
    ok_ac = (d[col("operations", "apres_coup", "BAISSE_AGITEE")] == 2
             and d[col("gain_net_euros", "apres_coup", "BAISSE_AGITEE")] == "80.00"
             and d[col("operations", "apres_coup", "HAUSSE_CALME")] == 0)
    try:
        JV.mesures_par_type(MJ, ops, set(cal), 5, front, {"jour_meme": jm, "apres_coup": ac}, {"n": 3, "net": 100.0}, C)
        ok_garde = False
    except ValueError:
        ok_garde = True
    noms = [col(m, dcp, t) for dcp in C.DECOUPAGES_MESURES_PAR_TYPE for t in C.TYPES_DE_MARCHE_ADMIS
            for m in C.MESURES_PAR_TYPE]
    ok_contrat = (set(noms) <= set(C.RESULTATS_DES_VERSIONS) and set(d) == set(noms) and len(noms) == 20
                  and C.DECOUPAGES_MESURES_PAR_TYPE == {"jour_meme": "date_signal", "apres_coup": "date_entree"}
                  and "types_de_marche_figes" in C.COLONNES_COMMUNES_A_UN_TRI)
    ok = ok_jm and ok_ac and ok_garde and ok_contrat and r70.get("n") == 2
    return ok, ("jour même au signal %s · après coup à l'achat %s · garde-fou des sommes %s · contrat %s · res_70 n=%s"
                % (ok_jm, ok_ac, ok_garde, ok_contrat, r70.get("n")))


def cas_m3(racine):
    """E3-S1. ① RÔLE — l'alerte sans vente. ② CONTEXTE D'APPEL — `--un-cas M3`. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — 25 séances aux 70 % (comptée), 20 aux
    70 % (non : « au-delà de la 20e »), 25 dans les 30 % (non) ; seuil lu au contrat. ⑦ UNITÉ — séances.
    ⑧ POURQUOI — principe du 23-10-2026. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_m3")
    JV = module(racine, "JOUER_LES_VERSIONS", "jouer_m3")
    MJ = module(racine, "MODULE_JUGEMENT", "jug_m3")
    cal = _calendrier(160)
    front = cal[110]
    ops = [_op(cal, 5, 25, 10), _op(cal, 40, 20, 10), _op(cal, 120, 25, 10)]
    import COMMUN as CO   # par son NOM (programmes/ est en tête de sys.path) : la sentinelle « aucune » est un objet unique
    n = JV.operations_au_dela_de_l_alerte(MJ, ops, set(cal), CO.HORIZON_AUCUNE, front, C.SEANCES_DE_L_ALERTE_SANS_VENTE)
    return (n == 1 and C.SEANCES_DE_L_ALERTE_SANS_VENTE == 20), "alerte : %s opération (attendu 1), seuil %s" % (
        n, C.SEANCES_DE_L_ALERTE_SANS_VENTE)


def _tableau_ind001(racine):
    """Le vrai tableau d'IND-001-RETEST (R-732). ① RÔLE — lire. ② CONTEXTE D'APPEL — M4. ③ ENTRÉE — la racine.
    ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — UNE valeur : liste de dicts. [rend: 1] ⑥ TRAITEMENT — csv.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-732. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    f = os.path.join(racine, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_IND-001-RETEST_E01.csv")
    return list(csv.DictReader(open(f, encoding="utf-8-sig")))


def _sans(lignes, parametre, valeur):
    """Copie du tableau où une valeur est retirée d'une ligne. ① RÔLE — fabriquer un défaut. ② CONTEXTE D'APPEL — M4.
    ③ ENTRÉE — lignes, paramètre, valeur. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT —
    filtre de la liste « ; ». ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend
    la main. [sort: non]"""
    r = []
    for l in lignes:
        l = dict(l)
        if l["parametre"] == parametre:
            l["valeurs_a_essayer"] = ";".join(v for v in l["valeurs_a_essayer"].split(";") if v.strip() != valeur)
        r.append(l)
    return r


def cas_m4(racine):
    """E3-S2, A-1220 ①. ① RÔLE — les sœurs « sans délai » et « toujours ». ② CONTEXTE D'APPEL — `--un-cas M4`.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — le tableau réel. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT —
    tableau réel → rien ; sans « aucune » → motif horizon ; sans « toujours » → motif quand_jouer ; sans ligne
    quand_jouer et fiche « HAUSSE » → motif ; `verifier` (fiche absente) porte le motif horizon. ⑦ UNITÉ — —.
    ⑧ POURQUOI — A-1099, A-1220. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    DL = module(racine, "DECLINER_LES_STRATEGIES", "decliner_m4")
    vrai = _tableau_ind001(racine)
    r0 = DL.soeurs_manquantes(vrai, None)
    r1 = DL.soeurs_manquantes(_sans(vrai, "horizon", "aucune"), None)
    r2 = DL.soeurs_manquantes(_sans(vrai, "quand_jouer", "toujours"), None)
    r3 = DL.soeurs_manquantes([l for l in vrai if l["parametre"] != "quand_jouer"], {"quand_jouer": "HAUSSE"})
    r4 = DL.soeurs_manquantes([l for l in vrai if l["parametre"] != "quand_jouer"], {"quand_jouer": ""})
    v = DL.verifier(_sans(vrai, "horizon", "aucune"), None, set())
    ok = (r0 == [] and len(r1) == 1 and "SANS DÉLAI" in r1[0] and len(r2) == 1 and "toujours" in r2[0]
          and len(r3) == 1 and r4 == [] and any("SANS DÉLAI" in m for m in v))
    return ok, "réel %s · sans aucune %s · sans toujours %s · fiche HAUSSE %s · fiche vide %s · verifier %s" % (
        r0, len(r1), len(r2), len(r3), r4, any("SANS DÉLAI" in m for m in v))


def cas_m5(racine):
    """A-1225. ① RÔLE — la grille porte toujours ses trois mots. ② CONTEXTE D'APPEL — `--un-cas M5`. ③ ENTRÉE — la
    racine. ④ CONDITIONS D'ENTRÉE — VOISINAGE.csv, registre, référentiel. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — `preparer` sur la VRAIE fiche d'IND-001-RETEST et le VRAI voisinage → aucun manque, et tp, sl, horizon
    égaux au tableau E01 de la fiche (R-732) ; le même voisinage sans « sans stop » → un manque nommé « sans stop ».
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1225, A-541. ⑨ CE QUI CLOCHE — « quand_jouer » diffère du tableau E01 (4 types en plus,
    absents du voisinage) : comparé à part, sans rougir. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    import glob
    PR = module(racine, "PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES", "preparer_m5")
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_m5")
    reg = os.path.join(racine, *C.REGISTRE_DES_STRATEGIES.split("/"))     # le contrat de la racine (R-708)
    fiche = C.fiches_des_lignes(PR.lire_tableau(reg)).get("IND-001-RETEST")
    ref = sorted(glob.glob(os.path.join(racine, "donnees", "REFERENTIEL_VALEURS*.csv")))[0]
    codes = {(l.get("mnemonique") or "").strip().upper() for l in PR.lire_tableau(ref)
             if not (l.get("hors_univers") or "").strip()} - {""}
    vois = {r["parametre"]: r for r in PR.lire_tableau(os.path.join(racine, "donnees", "combinatoires", "VOISINAGE.csv"))}
    lignes, manques = PR.preparer(fiche, vois, "E99", "heure", codes)
    fab = {l["parametre"]: l["valeurs_a_essayer"] for l in lignes}
    e01 = {l["parametre"]: l["valeurs_a_essayer"] for l in _tableau_ind001(racine)}
    memes = all(fab.get(p) == e01.get(p) for p in ("tp", "sl", "horizon"))
    vois2 = dict(vois)
    vois2["sl"] = dict(vois["sl"], liste=";".join(v for v in vois["sl"]["liste"].split(";") if v.strip() != "sans stop"))
    _l2, manques2 = PR.preparer(fiche, vois2, "E99", "heure", codes)
    direct = PR.mots_toujours_presents([l for l in lignes if l["parametre"] != "quand_jouer"])
    ok = manques == [] and memes and any("sans stop" in m for m in manques2) and any("toujours" in m for m in direct)
    return ok, ("voisinage réel : manques %s, tp/sl/horizon = tableau E01 %s · sans « sans stop » : %s · sans ligne "
                "quand_jouer : %s · quand_jouer fabriqué %r, E01 %r"
                % (manques, memes, manques2[:1], direct[:1], fab.get("quand_jouer"), e01.get("quand_jouer")))


def cas_m6(racine):
    """E4-TOUTES. ① RÔLE — l'envoi au juge est la liste triée. ② CONTEXTE D'APPEL — `--un-cas M6`. ③ ENTRÉE — la
    racine. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — exact (autre ordre) → "" ;
    moins, plus, double → motif. ⑦ UNITÉ — —. ⑧ POURQUOI — loi étape 4. ⑨ CE QUI CLOCHE — l'appel dans `preparer`
    n'est pas éprouvé ici. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    PJ = module(racine, "PREPARER_J1PREP", "j1prep_m6")
    tri = ["X-E01-0001", "X-E01-0002", "X-E01-0003"]
    e0 = PJ.envoi_qui_n_est_pas_le_tri(list(reversed(tri)), tri)
    e1 = PJ.envoi_qui_n_est_pas_le_tri(tri[:2], tri)
    e2 = PJ.envoi_qui_n_est_pas_le_tri(tri + ["X-E01-0009"], tri)
    e3 = PJ.envoi_qui_n_est_pas_le_tri(tri + tri[:1], tri)
    ok = e0 == "" and "non envoyée" in e1 and "hors du tri" in e2 and "deux fois" in e3
    return ok, "exact %r · moins %s · plus %s · double %s" % (e0, bool(e1), bool(e2), bool(e3))


def cas_m7(racine):
    """E2-1 par le chemin de `main` (LONG). ① RÔLE — le vrai JOUER écrit les colonnes du lot M. ② CONTEXTE D'APPEL —
    `--un-cas M7`, `--long`, GitHub. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — le témoin des 20 ans,
    PREPARER_LA_MOULINETTE_D_ESSAI. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — copie jetable sans .git,
    fiche d'essai préparée, JOUER --essai-sans-regard --cours=<20 ans> ; relire le fichier : `types_de_marche_figes` =
    le contrat ; pour chaque découpage, somme des types = `operations_70` et `gain_net_euros_70` (0,03 €) ; ligne
    « TYPES DE MARCHÉ : » affichée. Aucun chiffre affiché. ⑦ UNITÉ — —. ⑧ POURQUOI — prouver le branchement dans
    `main`, pas seulement les fonctions. ⑨ CE QUI CLOCHE — plus de 2 minutes. ⑩ EFFET — copie jetable effacée.
    ⑪ TERMINAISON — borné à TEMPS_DE_M7. [sort: non]"""
    C = module(racine, "CONTRATS_DES_FICHIERS", "contrats_m7")
    PM = module(racine, "PREPARER_LA_MOULINETTE_D_ESSAI", "prep_m7")
    travail = tempfile.mkdtemp(prefix="lot_m7_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    try:
        copie = os.path.join(travail, "copie")
        # symlinks=False : une copie de sabotage LIE donnees/ à la source ; la copie jetable en fait de VRAIS fichiers,
        # sinon la préparation de l'essai écrirait le registre de la SOURCE (constaté le 03-12-2026 au premier essai,
        # réparé ; le registre de la source a été remis par git checkout)
        shutil.copytree(racine, copie, symlinks=False,
                        ignore=shutil.ignore_patterns(".git", "etudes", "archives", "prompts_taches", "PILOTE_SOCLE*"))
        p = subprocess.run([sys.executable, "-B", os.path.join(copie, "programmes", "PREPARER_LA_MOULINETTE_D_ESSAI.py"),
                            copie], cwd=copie, capture_output=True, text=True, timeout=TEMPS_D_UN_CAS)
        if p.returncode:
            return False, "copie d'essai non préparée : %s" % (p.stdout + p.stderr)[-300:]
        out = os.path.join(travail, "R.csv")
        p = subprocess.run([sys.executable, "-B", os.path.join(copie, "programmes", "JOUER_LES_VERSIONS.py"), copie,
                            os.path.join(copie, PM.COMBINATOIRE), out, "--cours=" + PM.COURS_DES_VINGT_ANS,
                            "--essai-sans-regard"], cwd=copie, capture_output=True, text=True, timeout=TEMPS_DE_M7)
        if p.returncode or not os.path.exists(out):
            return False, "JOUER code %d : %s" % (p.returncode, (p.stdout + p.stderr)[-300:])
        lignes = list(csv.DictReader(open(out, encoding="utf-8")))
        ecarts = []
        for l in lignes:
            if l.get("types_de_marche_figes") != C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE:
                ecarts.append("figé écrit %r" % l.get("types_de_marche_figes"))
            for dcp in C.DECOUPAGES_MESURES_PAR_TYPE:
                n = sum(int(l[C.colonne_par_type("operations", dcp, t)]) for t in C.TYPES_DE_MARCHE_ADMIS)
                g = sum(float(l[C.colonne_par_type("gain_net_euros", dcp, t)]) for t in C.TYPES_DE_MARCHE_ADMIS)
                if n != int(l["operations_70"] or 0) or abs(g - float(l["gain_net_euros_70"] or 0)) > 0.03:
                    ecarts.append("%s : sommes par type différentes des « _70 »" % dcp)
            if l.get("operations_70_au_dela_de_l_alerte", "") == "":
                ecarts.append("alerte vide")
        ok = bool(lignes) and not ecarts and "TYPES DE MARCHÉ : " in p.stdout
        return ok, "%d ligne(s) · écarts %s" % (len(lignes), ecarts[:3])
    finally:
        shutil.rmtree(travail, ignore_errors=True)


def cas_m8(racine):
    """A-1221 (lot D) : le témoin des résultats se refait sans témoin à côté. ① RÔLE — éprouver
    `REFAIRE_LE_TEMOIN_DES_RESULTATS.main`. ② CONTEXTE D'APPEL — `--un-cas M8`. ③ ENTRÉE — la racine. ④ CONDITIONS
    D'ENTRÉE — la combinatoire et le témoin de C5E10-OBS-V1 (E01, 2024-2025, VRAIES lignes, R-732). ⑤ SORTIE — DEUX
    valeurs. [rend: 2] ⑥ TRAITEMENT — copie jetable sans .git ; dans la COPIE, la première version du témoin reçoit
    1 € de plus (un chiffre qui doit se voir changé) ; trois versions (« --tranche=0/900 ») ; attendus : code 0,
    « AUCUN TÉMOIN DE RÉSULTATS » (joué sans témoin), « 3 versions jouées, 3 dans l'ancien témoin », « 1 dont un
    chiffre change », les deux marques, et le témoin de la copie toujours là. ⑦ UNITÉ — euros. ⑧ POURQUOI — A-1221.
    ⑨ CE QUI CLOCHE — environ 25 s. ⑩ EFFET — copie effacée. ⑪ TERMINAISON — borné. [sort: non]"""
    travail = tempfile.mkdtemp(prefix="lot_m8_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    try:
        copie = os.path.join(travail, "copie")
        shutil.copytree(racine, copie, symlinks=False,
                        ignore=shutil.ignore_patterns(".git", "etudes", "archives", "prompts_taches", "PILOTE_SOCLE*"))
        comb = "donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv"
        tem = os.path.join(copie, "donnees", "combinatoires", "TEMOIN_RESULTATS_C5E10-OBS-V1_E01.csv")
        lignes = list(csv.DictReader(open(tem, encoding="utf-8-sig")))
        champs = list(lignes[0])
        lignes[0]["gain_net_euros"] = "%.2f" % (float(lignes[0]["gain_net_euros"]) + 1.0)
        with open(tem, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=champs)
            w.writeheader()
            w.writerows(lignes)
        p = subprocess.run([sys.executable, "-B", os.path.join(copie, "programmes", "REFAIRE_LE_TEMOIN_DES_RESULTATS.py"),
                            copie, comb, "--tranche=0/900"], cwd=copie, capture_output=True, text=True,
                           timeout=TEMPS_D_UN_CAS)
        o = p.stdout
        ok = (p.returncode == 0 and "AUCUN TÉMOIN DE RÉSULTATS" in o and "3 versions jouées, 3 dans l'ancien témoin" in o
              and ", 1 dont un chiffre change" in o and "=== DÉBUT DU TÉMOIN REFAIT ===" in o
              and "=== FIN DU TÉMOIN REFAIT ===" in o and os.path.isfile(tem))
        return ok, "code %d · %s" % (p.returncode, " | ".join(l for l in o.splitlines()
                                                              if l.startswith(("TÉMOIN REFAIT", "AUCUN TÉMOIN", "ARRÊT")))[:300])
    finally:
        shutil.rmtree(travail, ignore_errors=True)


CAS = [("M1", cas_m1), ("M2", cas_m2), ("M3", cas_m3), ("M4", cas_m4), ("M5", cas_m5), ("M6", cas_m6)]
CAS_LONGS = [("M7", cas_m7), ("M8", cas_m8)]

J = "JOUER_LES_VERSIONS.py"
# (nom, quoi, programme, texte d'origine, texte saboté, cas visés)
SABOTAGES = [
    ("S1", "figé illisible accepté", J, "    if types_figes is None:\n        raise ValueError(motif)",
     "    if False:\n        raise ValueError(motif)", ["M1"]),
    ("S2", "jour même remplacé par l'après coup", J,
     '"jour_meme": {d: jm.types.get(d, _Q.INCONNU) for d in seances_de_reglage}}',
     '"jour_meme": {d: types_figes.get(d, _Q.INCONNU) for d in seances_de_reglage}}', ["M1"]),
    ("S3", "rangement toujours au signal", J, "            sous = [o for o in ops if (types.get(o.get(cle_date)) or",
     "            sous = [o for o in ops if (types.get(o.get(\"date_signal\")) or", ["M2"]),
    ("S4", "garde-fou des sommes retiré", J, "        if n_somme != n_total or abs(math.fsum(nets) - net_total) > 0.03:",
     "        if False:", ["M2"]),
    ("S5", "pas de coupe par type (toutes les opérations)", J,
     "                n, net = r.get(\"n\", 0), (r.get(\"net\", 0.0) if r.get(\"n\") else 0.0)",
     "                n, net = len(sous), sum(o[\"net\"] for o in sous)", ["M2"]),
    ("S6", "alerte à la 20e séance comprise", J,
     "bisect.bisect_right(cal, o[\"date_entree\"]) > seuil]", "bisect.bisect_right(cal, o[\"date_entree\"]) >= seuil]",
     ["M3"]),
    ("S7", "alerte sans la coupe 70/30", J, "    return (c.get(\"res_70\") or {\"n\": 0}).get(\"n\", 0)",
     "    return len(longues)", ["M3"]),
    ("S8", "date de l'après coup = le signal", "CONTRATS_DES_FICHIERS.py",
     'DECOUPAGES_MESURES_PAR_TYPE = {"jour_meme": "date_signal", "apres_coup": "date_entree"}',
     'DECOUPAGES_MESURES_PAR_TYPE = {"jour_meme": "date_signal", "apres_coup": "date_signal"}', ["M2"]),
    ("SR2", "réunion 2 : gain par type hors glissement (frais et taxe seuls)", J,
     "    ops = mod_jug.operations_au_gain_juge(ops)\n    n_total, net_total", "    n_total, net_total", ["M2"]),
    ("S9", "sœur « sans délai » non exigée", "DECLINER_LES_STRATEGIES.py",
     '    if "horizon" in par and COMMUN.HORIZON_AUCUNE not in cles("horizon"):', "    if False:", ["M4"]),
    ("S10", "sœur « toujours » non exigée", "DECLINER_LES_STRATEGIES.py",
     "        if toujours not in cles(\"quand_jouer\"):", "        if False:", ["M4"]),
    ("S11", "verifier n'appelle plus les sœurs", "DECLINER_LES_STRATEGIES.py",
     "    motifs.extend(soeurs_manquantes(lignes, fiche))", "    pass", ["M4"]),
    ("S12", "preparer n'appelle plus les trois mots", "PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py",
     "    manques.extend(mots_toujours_presents(lignes))", "    pass", ["M5"]),
    ("S13", "« sans stop » non exigé", "PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py",
     '        "sl": (COMMUN.MOT_DU_STOP_AUCUN, COMMUN.est_le_mot_du_stop_aucun),',
     '        "sl": (COMMUN.MOT_DU_STOP_AUCUN, lambda v: True),', ["M5"]),
    ("S14", "envoi partiel accepté", "PREPARER_J1PREP.py", "    if manquent:\n", "    if False:\n", ["M6"]),
    ("S15", "envoi hors tri accepté", "PREPARER_J1PREP.py", "    if en_trop:\n", "    if False:\n", ["M6"]),
    ("S16", "main n'écrit plus les colonnes par type", J, "**dict(par_type, **colonne_d_essai))))",
     "**colonne_d_essai)))", ["M7"]),
    ("S17", "témoin laissé à côté de la combinatoire jouée", "REFAIRE_LE_TEMOIN_DES_RESULTATS.py",
     "                        os.path.join(dossier, nom), sortie,", "                        comb, sortie,", ["M8"]),
    ("S18", "aucun chiffre comparé", "REFAIRE_LE_TEMOIN_DES_RESULTATS.py",
     "if any(r[c] != ancien[r[\"id_version\"]].get(c) for c in CHIFFRES)]", "if False]", ["M8"]),
]


def jouer_un_cas(racine, nom):
    """Joue un cas dans CE processus. ① RÔLE — le protocole « --un-cas ». ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — la racine, le nom. ④ CONDITIONS D'ENTRÉE — un nom de CAS ou de CAS_LONGS. ⑤ SORTIE — DEUX valeurs :
    vrai/faux, détail. [rend: 2] ⑥ TRAITEMENT — une exception est un rouge (R-734). ⑦ UNITÉ — —. ⑧ POURQUOI — le
    prouveur. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du cas. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    try:
        return dict(CAS + CAS_LONGS)[nom](os.path.abspath(racine))
    except Exception as e:  # noqa: BLE001
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def _copie_sabotee(source, cible, avant, apres, travail):
    """Une racine dont programmes/ est copié et UN programme faussé ; le reste LIÉ. ① RÔLE — terrain d'un sabotage.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la source, le programme, l'ancre, le remplacement, le dossier.
    ④ CONDITIONS D'ENTRÉE — l'ancre existe une fois. ⑤ SORTIE — UNE valeur : le dossier. [rend: 1]
    ⑥ TRAITEMENT — copytree de programmes/, liens pour le reste (sauf .git). ⑦ UNITÉ — —. ⑧ POURQUOI — ne jamais écrire
    dans la source. ⑨ CE QUI CLOCHE — Le reste est LIÉ : un cas qui écrit sous donnees/ écrirait dans la source ; M7 recopie donc la
    racine en suivant les liens (vrais fichiers). ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    d = tempfile.mkdtemp(prefix="sab_", dir=travail)
    for x in os.listdir(source):
        if x == ".git":
            continue
        if x == "programmes":
            shutil.copytree(os.path.join(source, x), os.path.join(d, x),
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            os.symlink(os.path.join(source, x), os.path.join(d, x))
    f = os.path.join(d, "programmes", cible)
    texte = open(f, encoding="utf-8").read()
    os.remove(f)
    open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
    return d


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ② CONTEXTE D'APPEL — le bas du fichier. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — ① « --un-cas CAS RACINE » :
    ce cas seul, 0/1 (2 : cas inconnu) · ② sinon les cas (M7 avec --long) · ③ verts et sans « --sans-sabotages » :
    chaque sabotage (ceux de M7 avec --long) rejoue ses cas visés dans un processus neuf ; un rouge au moins exigé ;
    ancre absente ou double → 2. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — un sabotage ne rejoue que
    ses cas visés. ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — rend la main ; processus bornés. [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS ; lot M1FUS12, A-1160)
        if len(argv) != 4 or argv[2] not in dict(CAS + CAS_LONGS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, detail = jouer_un_cas(argv[3], argv[2])
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], str(detail)[:400]))
        return 0 if ok else 1
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages", "--long"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    long_ = "--long" in opts
    for nom, _q, cible, avant, _a, _v in SABOTAGES:
        n = open(os.path.join(source, "programmes", cible), encoding="utf-8").read().count(avant)
        if n != 1:
            print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, cible))
            return 2
    rouge = False
    for nom, _f in CAS + (CAS_LONGS if long_ else []):
        ok, detail = jouer_un_cas(source, nom)
        rouge |= not ok
        print("%s %s : %s" % ("✅" if ok else "❌", nom, str(detail)[:400]))
    if rouge or "--sans-sabotages" in opts:
        return 1 if rouge else 0
    longs = {n for n, _f in CAS_LONGS}
    travail = tempfile.mkdtemp(prefix="lot_m_")
    try:
        for nom, quoi, cible, avant, apres, vises in SABOTAGES:
            if set(vises) <= longs and not long_:
                print("⏭  %s %s : vise %s, joué avec --long (GitHub)" % (nom, quoi, ",".join(vises)))
                continue
            d = _copie_sabotee(source, cible, avant, apres, travail)
            tombes = []
            for c in vises:
                p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", c, d],
                                   capture_output=True, text=True, cwd=d,
                                   timeout=TEMPS_DE_M7 + 60 if c in longs else TEMPS_D_UN_CAS)
                if p.returncode == 1:
                    tombes.append("%s (%s)" % (c, p.stdout.strip()[:160]))
            rouge |= not tombes
            print("%s %s %s (%s) → %s" % ("✅" if tombes else "❌", nom, quoi, cible,
                                          "tombe : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
            shutil.rmtree(d, ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
