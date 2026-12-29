#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_BANC_DES_STRATEGIES_SIMULEES_Mer_02-12-2026.py — étape B1 du plan R505. Simulation uniquement.

LE SENS EN TÊTE — Le banc (programmes/BANC_DES_STRATEGIES_SIMULEES.py) dira à Jean-Luc combien de stratégies sans talent
la méthode R-505 v2 valide à tort, et combien de vraies elle reconnaît (A-1094). Un banc faux donnerait un tableau faux,
et Jean-Luc figerait des seuils dessus (A-1126). Ces épreuves vérifient une PROPRIÉTÉ chacune ; `--saboter` fausse ce que
chaque épreuve teste et exige qu'elle ROUGISSE (une épreuve qui reste verte quand on retire ce qu'elle teste est une
décoration, R-731).

① RÔLE — Éprouver le banc.
② CONTEXTE D'APPEL — `python3 -B tests/EPREUVES_DU_BANC_DES_STRATEGIES_SIMULEES_Mer_02-12-2026.py <racine> [--saboter]`.
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; `--saboter`.
④ CONDITIONS D'ENTRÉE — numpy ; les fichiers lus par le banc (son ④).
⑤ SORTIE — Le code : 0 tout vert (et, avec --saboter, chaque sabotage a fait rougir son épreuve) · 1 sinon · 2 ligne
  de commande fausse.
⑥ TRAITEMENT — E1 à E12 (voir chaque fonction), puis les sabotages S1 à S13.
⑦ UNITÉ — Fractions, euros, séances.
⑧ POURQUOI — R-731, R-732 (E7 lit de VRAIES lignes du REGISTRE et des réglages des types de marché), R-734 (E9).
⑨ CE QUI CLOCHE — E2 et E3 sont statistiques, à graine fixe : déterministes, mais une graine changée pourrait les faire
  basculer près de leur tolérance (marges : 3 écarts-types pour E2, facteur 5 pour E3).
⑩ EFFET — Écrit sur la sortie standard ; n'écrit aucun fichier.
⑪ TERMINAISON — Bornée (mondes réduits) ; environ 1 à 2 minutes, le double avec --saboter.
"""

import json
import os
import sys

RESULTATS = []


def ok(nom, cond, detail=""):
    """Note un résultat. ① noter ② épreuves ③ nom, condition, détail ④ — ⑤ la condition ⑥ ajouter, afficher ⑦ — ⑧ —
    ⑨ — ⑩ affiche ⑪ rend. [rend: 1] [sort: non]"""
    RESULTATS.append((nom, bool(cond)))
    print("%s %s %s" % ("VERT " if cond else "ROUGE", nom, detail), flush=True)
    return bool(cond)


def _petit(B):
    """Réduit le monde pour les épreuves. ① réduire ② épreuves ③ module ④ — ⑤ l'ancien réglage ⑥ affecter ⑦ séances
    ⑧ durée ⑨ — ⑩ modifie le module ⑪ rend. [rend: 1] [sort: non]"""
    avant = (B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR)
    B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR = 1100, 8, 30
    return avant


def e1_determinisme(B):
    """E1 — même graine, même monde ; autre graine, autre monde. ① ② ③ module ④ — ⑤ booléen ⑥ comparer les clôtures
    ⑦ — ⑧ un banc non reproductible ne se relit pas ⑨ — ⑩ — ⑪ rend. [rend: 1] [sort: non]"""
    a = B.fabriquer_le_monde(7, 0.0, 400, 3)
    b = B.fabriquer_le_monde(7, 0.0, 400, 3)
    c = B.fabriquer_le_monde(8, 0.0, 400, 3)
    return ok("E1 déterminisme", a["clotures"] == b["clotures"] and a["clotures"] != c["clotures"])


def e2_derive(B):
    """E2 — la dérive moyenne du marché fictif vaut le paramètre (à 3 écarts-types). ① ② ③ module ④ — ⑤ booléen ⑥
    monde de 100 000 séances, 2 valeurs ; rendement moyen clôture/ouverture−1 + ouverture/clôture veille−1 ≈ jour ⑦
    fraction par séance ⑧ la dérive nulle doit être nulle, sinon les idées « sans talent » gagneraient par le marché
    sans qu'on le sache ⑨ tolérance 0,00015 par séance ⑩ — ⑪ rend. [rend: 1] [sort: non]"""
    res = []
    for derive in (0.0, 0.06):
        m = B.fabriquer_le_monde(11, derive, 100000, 2)
        r = []
        for v, s in m["cours"].items():
            for t in range(1, len(s)):
                r.append(s[t]["close"] / s[t - 1]["close"] - 1.0)
        moy = sum(r) / len(r)
        res.append((derive, moy))
    bon = all(abs(moy - d / 252.0) < 0.00015 for d, moy in res)
    return ok("E2 dérive moyenne = paramètre", bon, " ; ".join("dérive %g : %.6f (attendu %.6f)" % (d, m, d / 252)
                                                               for d, m in res))


def e3_talent(B):
    """E3 — θ = 0 ne donne aucun avantage ; θ = 0,4 en donne un. ① ② ③ module ④ — ⑤ booléen ⑥ trois graines ⑦
    fraction à 10 séances ⑧ c'est la VÉRITÉ CONNUE du banc ⑨ seuils : |avantage(0)| < 0,001, avantage(0,4) > 0,005
    ⑩ — ⑪ rend. [rend: 1] [sort: non]"""
    m = B.fabriquer_le_monde(21, 0.0, 1500, 8)
    a0 = [B.fabriquer_les_signaux(m, g, 0.0, 60)["avantage"] for g in (1, 2, 3)]
    a4 = [B.fabriquer_les_signaux(m, g, 0.4, 60)["avantage"] for g in (1, 2, 3)]
    bon = all(abs(x) < 0.001 for x in a0) and all(x > 0.005 for x in a4)
    return ok("E3 talent connu", bon, "θ=0 : %s ; θ=0,4 : %s" % (["%.4f" % x for x in a0], ["%.4f" % x for x in a4]))


def e4_memoire(B, racine, M, S):
    """E4 — la mémoire des écarts ne change aucun résultat. ① ② ③ module, racine, modules, seuils ④ — ⑤ booléen ⑥ jouer
    la même idée avec et sans mémoire, comparer le JSON ⑦ — ⑧ ⑧ d'EcartEnMemoire ⑨ — ⑩ — ⑪ rend. [rend: 1]
    [sort: non]"""
    a = B.jouer_une_idee(racine, M, S, 31, 0.8, 0.0, memoire=True)
    b = B.jouer_une_idee(racine, M, S, 31, 0.8, 0.0, memoire=False)
    ja, jb = json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True)
    return ok("E4 mémoire sans effet", ja == jb, "%d caractères" % len(ja)), a


def e5_partage(B, M):
    """E5 — le partage 70/30 du banc égale la coupure du juge, et ne laisse aucune opération des 30 % dans les 70 %.
    ① ② ③ module, modules ④ — ⑤ booléen ⑥ fabriquer des opérations sur un monde, partager, recompter avec
    `coupure_70_30` sur chaque part ⑦ séances ⑧ R-708 ⑨ — ⑩ — ⑪ rend. [rend: 1] [sort: non]"""
    J = M["J"]
    m = B.fabriquer_le_monde(41, 0.0, 800, 3)
    dates = m["dates"]
    rang = {d: i for i, d in enumerate(dates)}
    ops = [{"date_signal": dates[i], "net": 1.0, "date_entree": dates[i + 1], "date_sortie": dates[i + 5],
            "valeur": "F01"} for i in range(0, 790, 3)]
    fr = J.frontiere_de_la_fiche({}, dates, None)
    try:
        o70, o30, emb = B.partager_70_30(J, ops, dates, rang, fr, 10)
    except RuntimeError as x:
        return ok("E5 partage 70/30", False, str(x))
    c70 = J.coupure_70_30(o70, dates, horizon=10, frontiere=fr)
    c30 = J.coupure_70_30(o30, dates, horizon=10, frontiere=fr)
    bon = (c70["n_30"] == 0 and c70["n_ecartes"] == 0 and c30["n_70"] == 0 and c30["n_ecartes"] == 0
           and max(rang[o["date_signal"]] for o in o70) < rang[fr] - emb)
    return ok("E5 partage 70/30", bon, "70 : %d, 30 : %d, bande %d" % (len(o70), len(o30), emb))


def e6_decider(B):
    """E6 — la combinaison : PBO au-dessus du seuil → rien ; un INCONNU ne valide pas ; tout PASSE → validée.
    ① ② ③ module ④ — ⑤ booléen ⑥ idées fabriquées ⑦ — ⑧ DÉL-D26 ; grille l. 4595-4612 ⑨ — ⑩ — ⑪ rend.
    [rend: 1] [sort: non]"""
    tout = {"dsr_groupes": "PASSE", "dsr_toutes": "PASSE", "dsr_a1239": "PASSE", "gain_zero": "PASSE",
            "hasard30": "PASSE", "types30": "PASSE", "kelly": "PASSE"}
    idee = {"pbo": 0.05, "par_largeur": {"0.1": {"juge": {"3": dict(tout), "5": dict(tout, hasard30="INCONNU")}}}}
    a = B.decider(idee, None, "0.1", "dsr_groupes", 0.05)        # PBO égale au seuil : passe (comme la grille)
    b = B.decider(dict(idee, pbo=0.06), None, "0.1", "dsr_groupes", 0.05)
    c = B.decider(dict(idee, pbo=None), None, "0.1", "dsr_groupes", 0.30)
    return ok("E6 combinaison", a == [3] and b == [] and c == [], "%r %r %r" % (a, b, c))


def e7_vraies_lignes(B, racine, S, M):
    """E7 (R-732) — les seuils et réglages du banc sont ceux des VRAIES lignes des fichiers. ① ② ③ module, racine,
    seuils, modules ④ — ⑤ booléen ⑥ relire à la main la ligne « | surapprentissage_maximum | » du REGISTRE et la
    ligne de fenetre_de_volatilite des réglages ; comparer ⑦ fractions, séances ⑧ un seuil mal lu fausserait tout le
    tableau ⑨ le format des lignes est supposé « | clé | valeur | » et CSV ⑩ lit ⑪ rend. [rend: 1] [sort: non]"""
    lu = None
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        for l in f:
            cs = [c.strip() for c in l.split("|")]
            if len(cs) > 2 and cs[1] == "surapprentissage_maximum":
                lu = float(cs[2].replace(",", ".").split()[0])
                break
    reg = M["D"].lire_les_reglages(racine)
    brut = open(os.path.join(racine, "donnees", "REGLAGES_DES_TYPES_DE_MARCHE.csv"), encoding="utf-8").read()
    bon = (lu is not None and S["pbo"]["registre"] == lu and "fenetre_de_volatilite" in brut
           and reg["fenetre_de_volatilite"] > 0)
    return ok("E7 vraies lignes (R-732)", bon, "PBO REGISTRE lue à la main %r, banc %r ; fenêtre %r"
              % (lu, S["pbo"]["registre"], reg.get("fenetre_de_volatilite")))


def e8_structure(B, idee):
    """E8 — dans une idée jouée : les groupes partagent EXACTEMENT les versions envoyées ; 1 ≤ k ≤ envoyées ; chaque
    envoyée a ses contrôles ; les envoyées passent l'étape 4. ① ② ③ module, idée (d'E4) ④ — ⑤ booléen ⑥ parcourir
    ⑦ — ⑧ un groupe en double ou une version perdue fausserait V et k ⑨ — ⑩ — ⑪ rend. [rend: 1] [sort: non]"""
    bon, det = True, []
    for L, r in idee["par_largeur"].items():
        env = r["envoyees"]
        if not env:
            continue
        plat = sorted(i for g in r["groupes"] for i in g)
        bon &= plat == sorted(env) and 1 <= r["k"] <= len(env) and sorted(int(i) for i in r["juge"]) == sorted(env)
        # lot E4-2 (05-12-2026) : la colonne « aucun » n'applique pas le filtre large (superviseur R-759, condition ②)
        bon &= all(idee["versions"][i]["e4"]["base"] and (L == B.SANS_FILTRE
                                                          or idee["versions"][i]["e4"]["hasard70"][L] == "PASSE")
                   for i in env)
        det.append("%s:%d env, k=%d, %d groupe(s)" % (L, len(env), r["k"], len(r["groupes"])))
    return ok("E8 structure de l'idée", bon and bool(det), " ; ".join(det) or "aucune version envoyée")


def e9_code_de_sortie(B, racine):
    """E9 (R-734) — une idée qui tombe rend le code 1. ① ② ③ module, racine ④ — ⑤ booléen ⑥ remplacer
    `jouer_une_idee` par une fonction qui lève, lancer `main` sur une tranche d'une idée ⑦ — ⑧ R-734 ⑨ — ⑩ affiche
    ⑪ rend. [rend: 1] [sort: non]"""
    vraie = B.jouer_une_idee
    def tombe(*a, **k):
        raise ValueError("idée qui tombe (épreuve E9)")
    B.jouer_une_idee = tombe
    try:
        code = B.main([racine, "--tranche=0/1", "--idees=1"])
        code_mots = B.main([racine, "--tranche", "0", "1", "--idees=1"])     # la forme de la famille de tranches
    finally:
        B.jouer_une_idee = vraie
    return ok("E9 une idée qui tombe rend 1", code == 1 and code_mots == 1, "codes %r %r" % (code, code_mots))


def e10_assemblage(B, idee):
    """E10 — les sorties se relisent, un doublon est refusé, le tableau compte juste. ① ② ③ module, idée (d'E4) ④ — ⑤
    booléen ⑥ écrire deux fichiers temporaires (deux idées, puis la même deux fois), relire, assembler ; vérifier la
    part attendue pour une combinaison calculée à part par `decider` ⑦ — ⑧ une tranche rejouée ne doit pas compter
    double ⑨ — ⑩ écrit puis efface deux fichiers temporaires ⑪ rend. [rend: 1] [sort: non]"""
    import tempfile
    tout = {"dsr_groupes": "PASSE", "dsr_toutes": "PASSE", "dsr_a1239": "PASSE", "gain_zero": "PASSE",
            "hasard30": "PASSE", "types30": "PASSE", "kelly": "PASSE", "p_hasard30": 0.001,
            "n_auteurs": 2, "n_a1239": 2}
    # n_auteurs, n_a1239 (28-12-2026) : depuis le 11-12-2026 (A-1395), le tableau est REFUSÉ si une case lue manque à une
    # version jugée ; l'idée fabriquée les porte, et le refus est vérifié sur la même idée sans l'une d'elles.
    pl = json.loads(json.dumps(idee["par_largeur"]))
    pl["0.1"] = dict(pl["0.1"], juge={"0": tout})                 # une version validée de force : le compte doit être 1
    a = dict(idee, pbo_seuils={"registre": 0.3, "attente": 0.05})
    b = dict(a, graine=a["graine"] + 1, pbo=0.01, par_largeur=pl)
    d = tempfile.mkdtemp(prefix="banc_e10_")
    f1, f2 = os.path.join(d, "un.txt"), os.path.join(d, "deux.txt")
    with open(f1, "w", encoding="utf-8") as f:
        f.write("IDEE " + json.dumps(a) + "\nIDEE " + json.dumps(b) + "\nÉCHEC graine 1 : essai\n")
    with open(f2, "w", encoding="utf-8") as f:
        f.write("IDEE " + json.dumps(a) + "\n")
    idees, echecs = B.lire_les_idees([f1])
    try:
        B.lire_les_idees([f1, f2])
        doublon_refuse = False
    except ValueError:
        doublon_refuse = True
    texte = B.assembler(idees)
    trouee = json.loads(json.dumps(idees))
    del trouee[1]["par_largeur"]["0.1"]["juge"]["0"]["n_a1239"]
    try:
        refuse = B.DEBUT_D_UN_REFUS_DE_MESURE in str(B.assembler(trouee))
    except ValueError as x:
        refuse = B.DEBUT_D_UN_REFUS_DE_MESURE in str(x)
    x = (1 if B.decider(a, None, "0.1", "gain_zero", 0.3) else 0) + (1 if B.decider(b, None, "0.1", "gain_zero", 0.3)
                                                                       else 0)
    attendu = "(%d/2)" % x
    ligne = [l for l in texte.splitlines() if "largeur 0.1 " in l and "gain_zero" in l and "registre" in l]
    bon = len(idees) == 2 and echecs == 1 and doublon_refuse and bool(ligne)
    suite = texte.split(ligne[0])[1].splitlines()[1] if ligne else ""
    bon = bon and attendu in suite and refuse
    for f_ in (f1, f2):
        os.remove(f_)
    os.rmdir(d)
    return ok("E10 assemblage", bon, "%d idées, %d échec, doublon refusé %s, case absente refusée %s, attendu %s dans « %s »"
              % (len(idees), echecs, doublon_refuse, refuse, attendu, suite.strip()))


def e11_types_par_le_juge(B, racine, M, S, idee):
    """E11 — la condition des types de marché du banc EST celle du juge (A-1241, R-708). ① ② ③ ④ — ⑤ booléen
    ⑥ (a) deux pertes presque égales (−2 105 et −2 110 €, cas N18) dans un type, 40 trades dispersés dans un autre : l'écart-type du seul type les dit perdantes à coup sûr, la variance regroupée non → PASSE ; (b) 40 pertes nettes dans un type → BLOQUE ; (c) aucune opération → INCONNU ; (d) la fonction du juge remplacée par une qui bloque toujours : le banc doit la suivre, et n'envoyer aucune version d'une idée dont il envoyait des versions ⑦ euros
    ⑧ note_nuit_lot_2, point 8 : (a) voit l'ancien calcul, (d) voit TOUT calcul refait de son côté, même juste ⑨ — ⑩ remplace la fonction du juge le temps de (d) ⑪ rend. [rend: 1] [sort: non]"""
    import datetime
    J, seuil = M["J"], S["epoque_perdante"]

    def suite(nets, debut, type_):
        jour, faites = datetime.date.fromisoformat(debut), []
        for i, net in enumerate(nets):
            d = [(jour + datetime.timedelta(days=30 * i + n)).isoformat() for n in (0, 1, 4)]
            types[d[0]] = type_
            faites.append({"valeur": "V%d" % (i % 5), "date_signal": d[0], "date_entree": d[1], "date_sortie": d[2],
                           "net": float(net)})
        return faites
    types = {}
    deux = ("HAUSSE_CALME", "BAISSE_AGITEE")
    larges = suite([(-1) ** i * 3000 + 400 + 7 * i for i in range(40)], "2001-01-01", deux[0])
    stops = suite([-2105, -2110], "2006-01-01", deux[1])
    pertes = suite([-2000 - 25 * (i % 7) for i in range(40)], "2007-01-01", deux[1])
    seul = J.probabilite_epoque_perdante([o["net"] for o in stops], 2)["p_perdante"]
    vus = (B._etat_des_types(larges + stops, types, J, seuil), B._etat_des_types(larges + pertes, types, J, seuil),
           B._etat_des_types([], types, J, seuil))
    a = ok("E11 types de marché : jugement du juge", seul < seuil and vus == ("PASSE", "BLOQUE", "INCONNU"),
           "p du seul type %.4f ; %s" % (seul, vus))
    envoyees = [len(x["envoyees"]) for x in idee["par_largeur"].values()]
    vraie = J.controle_ou_la_version_joue
    J.controle_ou_la_version_joue = lambda *x, **k: dict(vraie(*x, **k), etat="BLOQUE")
    try:
        apres = B.jouer_une_idee(racine, M, S, 31, 0.8, 0.0)
    finally:
        J.controle_ou_la_version_joue = vraie
    apres = [len(x["envoyees"]) for x in apres["par_largeur"].values()]
    b = ok("E11 types de marché : le banc suit la fonction du juge", max(envoyees) > 0 and max(apres) == 0,
           "versions envoyées %s puis %s" % (envoyees, apres))
    return a and b


def e12_historique_du_juge(B, racine, M, S):
    """E12 — l'historique du réglage donné à l'examen est celui du juge (A-1668). ① ② ③ ④ — ⑤ booléen ⑥ le juge rejoue la version sur des cours
    COUPÉS à la fin du réglage ; ici ces achats sont rejoués de la même façon, par la même mécanique, et les euros investis chaque séance du
    réglage doivent être ceux de `B.historique_du_reglage` ; l'épreuve discrimine : les achats d'après la purge en donnent d'autres ⑦ euros
    ⑧ relecture du 28-12-2026, § 4 ⑨ — ⑩ — ⑪ rend. [rend: 1] [sort: non]"""
    import COMMUN
    import numpy as np
    J, C2, JS, MP = M["J"], M["C2"], M["JS"], M["MP"]
    monde = B.fabriquer_le_monde(41, 0.06)
    signaux = B.fabriquer_les_signaux(monde, 42, 0.4)["A"]
    dates, cours = monde["dates"], monde["cours"]
    rang, noms, h = {d: i for i, d in enumerate(dates)}, sorted(cours), COMMUN.HORIZON_AUCUNE      # sans délai : des achats débordent sur la frontière

    def jouer(c):
        e, admis = C2.mecanique_du_tirage(JS, c, 0.30, 0.20, h, MP, None, None, None, {}, seances=dates)
        ops = [(v, j, e(v, j)) for v, j in signaux if j < len(c[v]) and admis(v, j)]
        return [dict(o, valeur=v, date_signal=dates[j - 1]) for v, j, o in ops if o is not None], admis
    ops, admis = jouer(cours)
    frontiere = J.frontiere_de_la_fiche({}, dates, None)
    bande = 21                      # celle d'une version sans délai ; `partager_70_30` ne connaît que les durées chiffrées du banc
    x = B.historique_du_reglage(ops, dates, rang, frontiere, bande)
    o70 = [o for o in x["operations"] if not J.deborde(o, frontiere)]
    du_juge = jouer({v: [b for b in s if b["date"] <= x["fin"]] for v, s in cours.items()})[0]
    marche = J.seances_du_marche(cours, noms, dates, admis, dict.fromkeys(dates, "HAUSSE_CALME"), None, dates[-1])
    investis = [J.gains_et_exposes(J.positions_de_la_version(o, cours, noms, dates, admis, None), marche)[1][:rang[x["fin"]] + 1]
                for o in (x["operations"], du_juge, o70)]
    ecart, purge = float(np.abs(investis[0] - investis[1]).max()), float(np.abs(investis[2] - investis[1]).max())
    return ok("E12 historique du réglage = celui du juge", len(x["operations"]) == len(du_juge) > len(o70) and ecart < 1.0 and purge > 1000,
              "%d achats, juge %d, après purge %d ; écart %.4f €, après purge %.0f €" % (len(x["operations"]), len(du_juge), len(o70), ecart, purge))


def toutes(B, racine, M, S):
    """Joue E1 à E11 ; rend la liste des booléens. ① ② ③ ④ — ⑤ liste ⑥ dans l'ordre ⑦ — ⑧ — ⑨ — ⑩ affiche ⑪ rend.
    [rend: 1] [sort: non]"""
    r = [e1_determinisme(B), e2_derive(B), e3_talent(B)]
    r4, idee = e4_memoire(B, racine, M, S)
    r += [r4, e5_partage(B, M), e6_decider(B), e7_vraies_lignes(B, racine, S, M), e8_structure(B, idee),
          e9_code_de_sortie(B, racine), e10_assemblage(B, idee),
          e11_types_par_le_juge(B, racine, M, S, idee),
          e12_historique_du_juge(B, racine, M, S)]
    return r


def saboter(B, racine, M, S):
    """Chaque sabotage fausse ce qu'une épreuve teste ; l'épreuve doit ROUGIR. ① ② ③ ④ — ⑤ booléen (tous ont mordu)
    ⑥ poser, jouer l'épreuve, défaire ⑦ — ⑧ R-731 ⑨ — ⑩ modifie le module le temps d'un sabotage ⑪ rend.
    [rend: 1] [sort: non]"""
    import random as _r
    mordus = []

    def un(nom, poser, defaire, epreuve):
        poser()
        try:
            res = epreuve()
            res = res[0] if isinstance(res, tuple) else res
        except Exception as x:   # une épreuve qui lève sous sabotage a rougi
            print("   (le sabotage fait lever : %s)" % x)
            res = False
        finally:
            defaire()
        mordus.append(ok("SABOTAGE %s mord" % nom, not res))

    # S1 — la graine ignorée : E1 doit rougir
    vrai_monde = B.fabriquer_le_monde
    un("S1 graine ignorée", lambda: setattr(B, "fabriquer_le_monde", lambda g, d, n=None, v=None: vrai_monde(1, d, n, v)),
       lambda: setattr(B, "fabriquer_le_monde", vrai_monde), lambda: e1_determinisme(B))
    # S2 — la dérive oubliée dans le marché : E2 doit rougir
    def sans_derive(g, d, n=None, v=None):
        return vrai_monde(g, 0.0, n, v)
    un("S2 dérive oubliée", lambda: setattr(B, "fabriquer_le_monde", sans_derive),
       lambda: setattr(B, "fabriquer_le_monde", vrai_monde), lambda: e2_derive(B))
    # S3 — le talent ignoré : E3 doit rougir
    vrais_signaux = B.fabriquer_les_signaux
    un("S3 talent ignoré", lambda: setattr(B, "fabriquer_les_signaux", lambda m, g, t, s=None: vrais_signaux(m, g, 0.0, s)),
       lambda: setattr(B, "fabriquer_les_signaux", vrais_signaux), lambda: e3_talent(B))
    # S4 — la mémoire qui oublie le rang j dans sa clé : E4 doit rougir
    vraie_entree = B.EcartEnMemoire.__enter__
    def entree_fausse(self):
        self.origine = self.G.ecart_estime_avant
        origine, mem = self.origine, self.memoire
        def env(serie, j, *a, **k):
            cle = id(serie)
            if cle not in mem:
                mem[cle] = origine(serie, j, *a, **k)
            return mem[cle]
        self.G.ecart_estime_avant = env
        return self
    un("S4 mémoire sans le rang", lambda: setattr(B.EcartEnMemoire, "__enter__", entree_fausse),
       lambda: setattr(B.EcartEnMemoire, "__enter__", vraie_entree), lambda: e4_memoire(B, racine, M, S))
    # S5 — le partage décalé d'une séance (la bande oubliée) : E5 doit rougir
    vrai_partage = B.partager_70_30
    def partage_faux(J, ops, dates, rang, fr, h):
        i_f = rang[fr]
        return ([o for o in ops if rang[o["date_signal"]] < i_f], [o for o in ops if rang[o["date_signal"]] > i_f], 0)
    un("S5 bande oubliée", lambda: setattr(B, "partager_70_30", partage_faux),
       lambda: setattr(B, "partager_70_30", vrai_partage), lambda: e5_partage(B, M))
    # S6 — la PBO ignorée par la combinaison : E6 doit rougir
    vrai_decider = B.decider
    def decider_sans_pbo(idee, s, L, c1, sp):
        return vrai_decider(dict(idee, pbo=0.0), s, L, c1, sp)
    un("S6 PBO ignorée", lambda: setattr(B, "decider", decider_sans_pbo),
       lambda: setattr(B, "decider", vrai_decider), lambda: e6_decider(B))
    # S7 — un ancien seuil de PBO lu à la place de celui du REGISTRE : E7 doit rougir. (28-12-2026 : le sabotage échangeait
    # les deux seuils ; ils valent tous deux 0,30 depuis A-1157, l'échange ne changeait plus rien.)
    vrai_pbo = dict(S["pbo"])
    un("S7 ancien seuil de PBO (0,05)", lambda: S.update(pbo=dict(vrai_pbo, registre=0.05)),
       lambda: S.update(pbo=vrai_pbo), lambda: e7_vraies_lignes(B, racine, S, M))
    # S8 — un groupe en double : E8 doit rougir
    # Réunion 3 (02-12-2026) : la cible était `B.grouper_les_semblables`, que le banc n'appelle plus depuis le lot
    # SHARPE (S8 muet, hérité, dit par la réunion 2) ; le banc groupe désormais par le calcul du juge (ONC) : c'est lui
    # que le sabotage double.
    vrai_grouper = M["CE"].grouper_les_versions_semblables
    def grouper_double(idx, g, plafond=None):
        gs = vrai_grouper(idx, g, plafond)
        return gs + gs[:1]
    def e8_sabote():
        idee = B.jouer_une_idee(racine, M, S, 31, 0.8, 0.0)
        return e8_structure(B, idee)
    un("S8 groupe en double", lambda: setattr(M["CE"], "grouper_les_versions_semblables", grouper_double),
       lambda: setattr(M["CE"], "grouper_les_versions_semblables", vrai_grouper), e8_sabote)
    # S9 — main qui avale l'échec : E9 doit rougir
    vrai_main = B.main
    def main_muet(argv):
        vrai_main(argv)
        return 0
    un("S9 échec avalé", lambda: setattr(B, "main", main_muet), lambda: setattr(B, "main", vrai_main),
       lambda: e9_code_de_sortie(B, racine))
    # S10 — la relecture qui accepte les doublons : E10 doit rougir
    vraie_lecture = B.lire_les_idees
    def lecture_sans_doublon(chemins):
        idees, e = [], 0
        for ch in chemins:
            with open(ch, encoding="utf-8") as f:
                for l in f:
                    if l.startswith("IDEE "):
                        idees.append(json.loads(l[5:]))
                    elif l.startswith("ÉCHEC "):
                        e += 1
        return idees, e
    def e10_sabote():
        idee = B.jouer_une_idee(racine, M, S, 31, 0.8, 0.0)
        return e10_assemblage(B, idee)
    un("S10 doublons acceptés", lambda: setattr(B, "lire_les_idees", lecture_sans_doublon),
       lambda: setattr(B, "lire_les_idees", vraie_lecture), e10_sabote)
    # S11 et S12 — le banc recalcule les types de son côté : l'ancien calcul (écart-type du seul type), puis une copie
    # JUSTE du calcul du juge ; E11 doit rougir aux deux (R-708 : même juste, une copie divergera)
    vrai_etat = B._etat_des_types

    def recalcul(regroupee):
        def etat(ops, types, J, seuil):
            par = {}
            for o in ops:
                par.setdefault(types[o["date_signal"]], []).append(o)
            n = lambda os_: J.observations_independantes(os_).get("n_observations")   # noqa: E731
            tous = ([o["net"] for o in ops], n(ops)) if regroupee and ops else ()
            ps = [J.probabilite_epoque_perdante([o["net"] for o in os_], n(os_), *tous)["p_perdante"]
                  for t, os_ in par.items() if t != "INCONNU" and len(os_) > 1]
            return "INCONNU" if not ops else "BLOQUE" if any(p is not None and p < seuil for p in ps) else "PASSE"
        return etat

    def e11_sabote():
        return e11_types_par_le_juge(B, racine, M, S, B.jouer_une_idee(racine, M, S, 31, 0.8, 0.0))
    for nom, regroupee in (("S11 types recalculés sur le seul type", False), ("S12 types recalculés, copie juste", True)):
        un(nom, lambda r=regroupee: setattr(B, "_etat_des_types", recalcul(r)),
           lambda: setattr(B, "_etat_des_types", vrai_etat), e11_sabote)
    # S13 — l'historique d'après la purge remis (l'écart du banc avec le juge, réparé le 28-12-2026) : E12 doit rougir
    vrai_historique = B.historique_du_reglage

    def apres_la_purge(ops, dates, rang, frontiere, bande):
        r_ = vrai_historique(ops, dates, rang, frontiere, bande)
        return dict(r_, operations=[o for o in r_["operations"] if not M["J"].deborde(o, frontiere)])
    un("S13 historique d'après la purge", lambda: setattr(B, "historique_du_reglage", apres_la_purge),
       lambda: setattr(B, "historique_du_reglage", vrai_historique), lambda: e12_historique_du_juge(B, racine, M, S))
    return all(mordus)


def main(argv):
    """Point d'entrée. ① lancer ② ligne de commande ③ racine [--saboter] ④ — ⑤ code 0/1/2 ⑥ charger, réduire le
    monde, jouer, saboter ⑦ — ⑧ R-731 ⑨ — ⑩ affiche ⑪ rend. [rend: 1] [sort: non]"""
    pos = [a for a in argv if not a.startswith("--")]
    opts = [a for a in argv if a.startswith("--")]
    if len(pos) != 1 or any(o != "--saboter" for o in opts):
        print("usage : EPREUVES_DU_BANC… <racine> [--saboter]")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import BANC_DES_STRATEGIES_SIMULEES as B
    M = B._charger(racine)
    S = B.lire_les_seuils_du_banc(racine, M)
    _petit(B)
    verts = toutes(B, racine, M, S)
    sab = True
    if "--saboter" in opts:
        sab = saboter(B, racine, M, S)
    mordus = [c for n, c in RESULTATS if n.startswith("SABOTAGE")]
    print("BILAN : %d épreuve(s), %d rouge(s) sans sabotage%s" % (
        len(verts), sum(1 for c in verts if not c),
        (" ; sabotages : %d/%d mordent (les ROUGE affichés pendant les sabotages sont attendus)"
         % (sum(mordus), len(mordus))) if "--saboter" in opts else ""))
    return 0 if all(verts) and sab else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
