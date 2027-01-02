#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_COMPARER_LES_JUGES_Sam_02-01-2027.py — Sam 02-01-2027 (Paris). SIMULATION UNIQUEMENT : idées FABRIQUÉES, aucun
cours réel, aucun ordre réel, jamais.

LE SENS EN TÊTE — programmes/COMPARER_LES_JUGES.py joue des stratégies fabriquées et compare des juges. Ses chiffres serviront à
choisir la règle du juge : chaque épreuve vérifie UNE propriété, et `--saboter` fausse ce qu'elle teste et exige qu'elle rougisse.
① RÔLE — Éprouver le programme avant l'envoi sur GitHub. ② CONTEXTE D'APPEL — `python3 -B tests/EPREUVES_DE_COMPARER_LES_JUGES_Sam_02-01-2027.py
<racine> [--saboter]`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — numpy. ⑤ SORTIE — 0 tout vert (et chaque sabotage a mordu), 1 sinon, 2 usage.
⑥ TRAITEMENT — un marché réduit (1 500 séances) ; voir chaque épreuve. ⑦ UNITÉ — — ⑧ POURQUOI — R-731, R-732. ⑨ CE QUI CLOCHE — Le calibrage sur les
résultats connus du banc est fait à part (`--calibrer`) : il demande les sorties du banc, qui ne sont pas au dépôt. ⑩ EFFET — Écrit sur la sortie, et des fichiers temporaires.
⑪ TERMINAISON — Bornée.
"""
import json
import os
import sys
import tempfile


def epreuves(racine):
    """Joue toutes les épreuves ; rend la liste des fautes.
    ① RÔLE — Le jeu entier ② `main`, et une fois par sabotage ③ `racine` ④ — ⑤ une liste de textes « E… : … » [rend: 1] ⑥ voir chaque bloc ⑦ — ⑧ — ⑨ — ⑩ réduit le marché le temps du jeu ⑪ bornée. [sort: non]"""
    import COMPARER_LES_JUGES as C
    import numpy as np
    B, faux = C.B, []

    def exige(nom, vrai, quoi):
        """Note une faute. ① noter ② les épreuves ③ nom, condition, texte ④ — ⑤ — [rend: rien] ⑥ — ⑦ — ⑧ — ⑨ — ⑩ remplit ⑪ rend. [sort: non]"""
        if not vrai:
            faux.append("%s : %s" % (nom, quoi))
    # E1 — des idées neuves, une seule fois chacune, quelle que soit la découpe
    g = [d["graine"] for w in range(400) for d in C.idees_du_monde(w)]
    banc = [x[0] for x in B.tranche_des_idees(320, 0, 1, None, 96)] + [x[0] for x in B.tranche_des_idees(240, 0, 1, B.GRAINE_B2)]
    exige("E1", len(set(g)) == len(g) and not set(g) & set(banc), "graines en double, ou déjà jouées par le banc")
    # E2 — Benjamini-Hochberg, exemple de l'article de 1995 (15 p, à 5 % : les 4 plus petites)
    ps = [0.0001, 0.0004, 0.0019, 0.0095, 0.0201, 0.0278, 0.0298, 0.0344, 0.0459, 0.3240, 0.4262, 0.5719, 0.6528, 0.7590, 1.0]
    exige("E2", C.bh(ps, 0.05) == [True] * 4 + [False] * 11 and C.bh([0.06, 0.07, 0.08], 0.10) == [True] * 3, "Benjamini-Hochberg : %r" % C.bh(ps, 0.05))
    R = C.Regles(racine)
    M, S, L = R.M, R.S, str(R.largeur)
    avant = B.N_SEANCES
    B.N_SEANCES = 1500
    try:
        d = dict(C.idees_du_monde(0)[-3], talent=0.6)
        # E3 — le banc seul, sans observation ni mémoire, dit la même chose ; le juge « actuel » valide les mêmes versions
        seul = json.loads(json.dumps(B.jouer_une_idee(racine, M, S, d["graine_du_monde"], d["talent"], d["derive"])))
        d3 = dict(d, graine_de_jeu=d["graine_du_monde"])
        with C.Remplacer(C.memoires(M)):
            rec, r, monde = C.jouer_et_mesurer(racine, M, S, d3, L, colonnes=B.COLONNES_DU_FILTRE_LARGE)
        ec = C.differences(json.loads(json.dumps(r)), seul)[0]
        exige("E3", not ec, "le banc observé diffère du banc seul : %s" % ec[:2])
        e = C.preparer([json.loads(json.dumps(rec))])[0]
        nom = next(iter(C.JUGES))
        x = C.JUGES[nom][0](R, e)
        miennes = sorted(i for p, i in (x["passees"] if x else ()) if e["k"] * p < R.has)
        siennes = B.decider(seul, None, L, B.CALCUL_EN_VIGUEUR, R.pbo)
        exige("E3", siennes, "l'épreuve ne dit rien : le banc ne valide aucune version")
        exige("E3", miennes == siennes, "juge actuel : %r, banc : %r" % (miennes, siennes))
        col = seul["par_largeur"][L]
        exige("E3", (e["envoyees"], e["k"]) == (col["envoyees"], col["k"]) and {j["n_a1239"] for j in col["juge"].values()} == {C.n_actuel(e)}, "envoyées, k ou N")
        # E4 — les mesures des versions que le banc n'a pas envoyées existent, et celles envoyées sont les siennes
        exige("E4", all(v["p_meteo30"] is not None and v["p_gain30"] is not None for v in e["V"]), "une version sans mesure d'examen")
        exige("E4", all(abs(e["V"][int(i)]["p_meteo30"] - j["p_hasard30"]) <= 1e-9 * j["p_hasard30"] for i, j in col["juge"].items()), "contrôle 2 différent de celui du banc")
        # E5 — les séries écrites redonnent les mesures : un « groupe » d'une seule stratégie a ses deux p
        s = C.deballer(e["series"])
        c = e["V"][e["championne"]]
        ind, ty = monde["marche30"]
        p1, p2 = C.juger_un_groupe(R, [e], {"indice": ind, "types": ty})
        exige("E5", abs(p1 - R.p_du_gain(c, e["T30"], 1, "30e")) < 1e-3 and abs(p2 - c["p_meteo30"]) < 2e-3, "groupe d'une stratégie : %r, attendu %r et %r" % ((p1, p2), R.p_du_gain(c, e["T30"], 1, "30e"), c["p_meteo30"]))
        achats = C.dates_d_achat(s, 0)
        exige("E5", len(achats) == e["V"][0]["n70"] + e["V"][0]["n30"] and 0 < achats[0] and achats[-1] < 1500 and abs(s["jour30"].astype(float).sum() * 1000.0 - c["gain30"]) < 200, "dates d'achat ou gains du jour")
        # E6 — une mauvaise difficile : chaque opération change de la même somme, le contrôle 2 n'en sait rien
        z = dict(d3, talent=0.0, graine_de_jeu=C.idees_du_monde(0)[6]["graine"])
        with C.Remplacer(C.memoires(M)):
            a = C.preparer([C.jouer_et_mesurer(racine, M, S, z, L, monde)[0]])[0]
            b = C.preparer([C.jouer_et_mesurer(racine, M, S, dict(z, vise=0.0), L, monde)[0]])[0]
        for i, (x, y) in enumerate(zip(a["V"], b["V"])):
            plus = [-C.NEUTRES[tuple(a["reglages"][i][-3:])][g] - d["derive"] / 252 * C.MISE * C.NEUTRES[tuple(a["reglages"][i][-3:])][2 + g] for g in (0, 1)]
            vu = (y["gain70"] - x["gain70"]) / x["n70"]
            exige("E6", min(plus) < vu < max(plus) and x["p_meteo30"] == y["p_meteo30"] and x["n70"] == y["n70"], "version %d : %+.1f € par opération, hors de %r" % (i, vu, plus))
            exige("E6", x["n70c"] <= x["n70"] and y["p70c"] is not None and x["p_meteo30c"] == y["p_meteo30c"], "compte à 5 places, version %d" % i)
        # E7 — une jumelle partage environ 80 % des achats de son modèle, une autre copie presque aucun
        sig = [(C.signaux_d_une_jumelle(B.fabriquer_les_signaux) if q else B.fabriquer_les_signaux)(monde, g0, 0.0)["A"] for q, g0 in ((0, 5), (1, 5), (0, 9))]
        part = [len(set(sig[0]) & set(x)) / len(sig[0]) for x in sig[1:]]
        exige("E7", 0.75 < part[0] < 0.87 and part[1] < 0.1, "achats partagés : %r" % part)
    finally:
        B.N_SEANCES = avant
    # E8 — N : seize versions d'un seul groupe envoyées ; le Sharpe dégonflé baisse quand N monte
    f = {"groupe": [0] * 15 + [1], "envoyees": list(range(15))}
    exige("E8", (C.n_actuel(f), C.n_versions_envoyees(f), C.n_groupes_envoyes(f)) == (2, 15, 1), "les trois façons de compter N")
    v = {"sharpe30": 0.06, "asym30": 0.0, "aplat30": 3.0}
    q = [R.p_du_gain(v, 900, n) for n in (1, 2, 15)]
    exige("E8", q[0] < 0.05 < q[1] < q[2], "contrôle 1 selon N : %r" % q)
    # E9 — le milieu de la zone : trois versions en ligne, on prend celle du centre, pas la plus chanceuse
    h = {"championne": 0, "reglages": [["A", 1, 1, 10], ["A", 1, 1, 20], ["A", 2, 1, 20], ["B", 9, 9, 9]],
         "V": [{"gain70": 1, "p70": p} for p in (0.001, 0.02, 0.03, 0.5)]}
    exige("E9", (C.la_meilleure(h, 0.1), C.le_milieu(h, 0.1)) == (0, 1), "choix d'une version")
    # E11 — le compte à places : une action tenue n'est pas rachetée, trois positions au plus, une place vendue resert le lendemain
    rg = {"d%02d" % i: i for i in range(20)}
    ops = [{"valeur": v, "date_entree": "d%02d" % x, "date_sortie": "d%02d" % y} for v, x, y in (("A", 1, 5), ("A", 3, 9), ("B", 2, 8), ("C", 5, 7), ("D", 6, 9), ("A", 6, 7), ("C", 8, 9))]
    for graine in range(5):
        pris = C.compte_a_places(ops, rg, graine, 2)
        exige("E11", [(o["valeur"], o["date_entree"]) for o in pris] in ([("A", "d01"), ("B", "d02"), (v, "d06")] + ([("C", "d08")] if v == "A" else []) for v in "AD"), "compte à 2 places : %r" % [(o["valeur"], o["date_entree"]) for o in pris])
    # E12 — plafond de 5 % : seule sur sa liste, une stratégie à p = 0,07 passe Benjamini-Hochberg et pas le juge de l'expert 1
    seule = [{"p": 0.07, "k": 1, "gagne": True}]
    exige("E12", C.bh10(R, seule) == ["validée"] and C.trois_classes(R, seule) == ["à suivre"] and C.trois_classes(R, [{"p": 0.01, "k": 1, "gagne": True}]) == ["validée"], "plafond de 5 %")
    # E10 — une tranche manquante refuse le tableau
    with tempfile.TemporaryDirectory() as t:
        ch = os.path.join(t, "SORTIE.txt")
        with open(ch, "w", encoding="utf-8") as o:
            o.write("BANC JUGES — tranche 0/2, 36 idées au total ; filtre large 0.5\nFIN DE TRANCHE 0/2 : 0 idée(s) jouée(s), code 0\n")
        vrai, sys.stdout = sys.stdout, open(os.devnull, "w", encoding="utf-8")
        try:
            code = C.main([racine, "--comparer", ch])
        finally:
            sys.stdout.close()
            sys.stdout = vrai
        exige("E10", code == 1, "tranche absente : code %r" % code)
    assert np
    return faux + epreuves_de_la_comparaison(racine)


def idee_inventee(C, niveau, monde=0, copie=0, vrai=None, **v0):
    """Fabrique une idée préparée, 16 versions du banc B1, sans rien jouer.
    ① RÔLE — Éprouver la comparaison en une seconde ② `epreuves_de_la_comparaison` ③ `C` ; niveau, monde, copie ; `vrai` : gain vrai de toutes les versions ; `v0` : mesures changées partout ④ — ⑤ une idée [rend: 1] ⑥ une version moyenne qui passe tout, sauf ce que
    dit `v0` ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    v = {c: 0.01 for c in C.CHAMPS}
    v.update({"gain70": 9e4, "gain70c": 9e4, "gain30": 3e4, "gain30c": 3e4, "n70": 600, "n30": 250, "types70": 1, "types30": 1, "kelly": 0.2, "sharpe30": 0.15, "sharpe30e": 0.15, "sharpe30c": 0.15, "asym30": 0.0, "aplat30": 3.0,
              "asym30e": 0.0, "aplat30e": 3.0, "asym30c": 0.0, "aplat30c": 3.0})
    v.update(v0)
    e = {"monde": monde, "graine": 1000 * monde + copie, "banc": "B1", "derive": 0.0, "niveau": niveau, "copie": copie, "talent": 0.0, "case": "base", "N": 16, "T30": 900, "pbo": 0.1, "groupe": [0] * 16,
         "reglages": [list(x) for x in C.B.versions_de_l_idee()], "quand": None, "series": None, "V": [dict(v) for _ in range(16)], "vrai": [vrai] * 16, "championne": 0, "championne_c": 0, "k": 2}
    e["envoyees"] = [i for i in range(16) if v["p70"] < 1 / 16 and v["gain70"] > 0 and v["p_meteo70"] < 0.5]
    return e


def epreuves_de_la_comparaison(racine):
    """Éprouve la partie qui COMPARE (les huit corrections du relecteur du 02-01-2027) ; rend les fautes.
    ① RÔLE — Une propriété par correction ② `epreuves`, et une fois par sabotage S9 à S14 ③ `racine` ④ — ⑤ une liste de textes [rend: 1] ⑥ des idées inventées (`idee_inventee`) : rien n'est joué ⑦ — ⑧ R-731 ⑨ l'essai sur de vraies mesures est fait à part, sur 54 idées ⑩ —
    ⑪ rend. [sort: non]"""
    import random
    import COMPARER_LES_JUGES as C
    faux, R, conseille = [], C.Regles(racine), "EXPERT 1, compte à 5 places"

    def exige(nom, vrai, quoi):
        """Note une faute. ① noter ② les épreuves ③ nom, condition, texte ④ — ⑤ — [rend: rien] ⑥ — ⑦ — ⑧ — ⑨ — ⑩ remplit ⑪ rend. [sort: non]"""
        if not vrai:
            faux.append("%s : %s" % (nom, quoi))

    def validee(j, e):
        """Une idée seule. ① juger ② les épreuves ③ juge, idée ④ — ⑤ un booléen [rend: 1] ⑥ — ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        return C.juger(R, j, [e])[0][0] == "validée"
    # E13 — mauvaises au bord : un seul contrôle les retient, celui qui a été mesuré
    perd = dict(gain70=-1e5, gain70c=-1e5, gain30=-3e4, gain30c=-3e4, p70=0.9, p70c=0.9, p_gain30=0.9, p_gain30c=0.9, sharpe30=-0.1, types30=0, types70=0, kelly=-0.1)
    for p, attendu in ((0.001, True), (0.06, False)):
        m = C.au_bord(R, idee_inventee(C, "nulle", vrai=-400, p_meteo30=p, p_meteo30c=p, p_meteo70=p, p_meteo70c=p, **perd), "marche")
        exige("E13", all(validee(j, m) == attendu for j in (next(iter(C.JUGES)), conseille)) and C.fausse(m, 0), "portée par le marché, hasard %g : attendu %r" % (p, attendu))
        f = C.au_bord(R, idee_inventee(C, "zero", vrai=0, p_gain30=p, p_gain30c=p, p_meteo30=0.9, p_meteo30c=0.9, p_meteo70=0.9, p_meteo70c=0.9), "frais")
        exige("E13", validee(conseille, f) == attendu and C.fausse(f, 0) and f["envoyees"] == list(range(16)), "mangée par les frais, gain %g : attendu %r" % (p, attendu))
    # E14 — sans les réglages 5/3 et 3/6 : huit versions, la championne est refaite, l'envoi aussi
    e = idee_inventee(C, "zero", vrai=0)
    interdit = next(i for i, x in enumerate(e["reglages"]) if x[1:3] == [0.05, 0.03])
    e["V"][interdit]["p70c"] = 0.0001
    e["championne_c"] = interdit
    f = C.sans_deux_reglages(R, e)
    exige("E14", f["N"] == 8 and len(f["V"]) == 8 and not {tuple(x[1:3]) for x in f["reglages"]} & {(0.05, 0.03), (0.03, 0.06)} and f["V"][f["championne_c"]]["p70c"] == 0.01, "versions ou championne")
    exige("E14", f["envoyees"] == list(range(8)) and C.envoi(R, e, 1 / 16) == e["envoyees"] and f["k"] == 3, "envoi refait : %r, k %r" % (f["envoyees"], f["k"]))
    # E15 — la fourchette suit le nombre de MARCHÉS, pas le nombre d'idées ; zéro cas n'est pas une certitude
    groupes, seules = C.fourchette({w: [10 * (w < 2), 10] for w in range(10)}), C.fourchette({w: [w < 20, 1] for w in range(100)})
    exige("E15", groupes[0] == seules[0] == 20.0 and groupes[2] - groupes[1] > 2 * (seules[2] - seules[1]), "fourchettes : %r, %r" % (groupes, seules))
    exige("E15", C.fourchette({w: [0, 3] for w in range(280)})[2] == 300 / 280, "zéro cas sur 280 marchés")
    exige("E15", C.crochets((0.0, 0.0, 0.0)) == "aucune vue" and C.crochets((1.0, 0.5, 2.0)) == "1.0 % [0.5 ; 2.0]", "zéro cas écrit comme une certitude")
    # E16 — bonne, mauvaise ou entre deux, et le gain nul compte parmi les fautes
    exige("E16", [C.classe(idee_inventee(C, "faible", vrai=x), 150.0) for x in (151, 120, -1)] == ["bonne", "entre deux", "mauvaise"] and C.classe(idee_inventee(C, "faible", vrai=120), 100.0) == "bonne", "classe d'une idée")
    b = idee_inventee(C, "forte", vrai=300)
    b["vrai"][3] = -5.0
    exige("E16", C.fausse(b, 3) and not C.fausse(b, 2), "une version sans gain validée doit compter comme une faute")
    # E17 — listes : une idée par marché, deux jumelles ensemble, et le compte de chaque juge
    res = C.ranger([idee_inventee(C, "forte", w, c, 300) for w in range(20) for c in range(3)])
    a, j = C.tirer(res, 20, False, list(range(20)), random.Random(1)), C.tirer(res, 10, True, list(range(20)), random.Random(1))
    exige("E17", len({e["monde"] for e in a}) == 20 and len(j) == 10 and len({e["monde"] for e in j}) == 5 and max(e["copie"] for e in j) == 1, "tirage des listes")
    mau = C.ranger([C.au_bord(R, idee_inventee(C, "zero", w, 0, 0, p_meteo30=0.0001, p_meteo30c=0.0001), "marche") for w in range(20)])
    avant, C.TIRAGES_DES_MARCHES = C.TIRAGES_DES_MARCHES, 5
    try:
        v = C.mesurer_des_listes(R, res, mau, 6, 4, False, list(range(20)), random.Random(1), 5)[conseille][0]
    finally:
        C.TIRAGES_DES_MARCHES = avant
    exige("E17", v[:4] == [6.0, 4.0, 100.0, 40.0], "6 bonnes et 4 fausses toutes validées : %r" % v[:4])
    # E18 — les limites sont écrites, et la phrase fausse a disparu
    texte = open(C.__file__, encoding="utf-8").read()
    exige("E18", "la limite exacte des deux contrôles, 5" not in texte and all(x in C.LIMITES for x in ("MOINS DUR", "3,6 ans", "CONSTANT", "20 achats", "FAIBLE")), "limites du tableau")
    return faux


def sabotages(C):
    """Rend les sabotages : (nom, objet, attribut, remplaçant, épreuve qui doit rougir).
    ① RÔLE — Prouver que les épreuves mordent ② `main` ③ `C` : le programme ④ — ⑤ une liste [rend: 1] ⑥ — ⑦ — ⑧ R-731 ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    gst, mem, ing, fou = C.gain_sans_talent, C.memoires, C.idees_du_monde, C.fourchette
    return [("S1 Benjamini-Hochberg sans le rang", C, "bh", lambda ps, r: [p <= r for p in ps], "E2"),
            ("S2 N toujours égal à 1", C, "n_actuel", lambda e: 1, "E3"),
            ("S3 mauvaise difficile décalée de 500 €", C, "gain_sans_talent", lambda *a: gst(*a) + 500.0, "E6"),
            ("S4 table de Kendall sans aucun lien", C, "memoires", lambda M: [(m, n, (lambda k, s: [-1] * (k + 1)) if n == "seuils_de_kendall" else f) for m, n, f in mem(M)], "E3"),
            ("S5 graines du banc", C, "idees_du_monde", lambda w: [dict(d, graine=C.B.GRAINE + 1000 * w) for d in ing(w)], "E1"),
            ("S7 action rachetée", C, "compte_a_places", lambda o, r, g, n: sorted(o, key=lambda x: x["date_entree"])[:3], "E11"),
            ("S8 sans plafond", C, "bh10_plafond", C.bh10, "E12"),
            ("S6 jumelle sans modèle", C, "PART_COMMUNE", 0.3, "E7"),
            ("S9 au bord du marché sans corriger le gain", C, "au_bord", lambda R, e, b: dict(e, niveau=b), "E13"),
            ("S10 réglages gardés", C, "REGLAGES_FAUSSES", (), "E14"),
            ("S11 fourchette sur les idées, pas les marchés", C, "fourchette", lambda m, *a: fou({(w, i): [x[0] / x[1], 1] for w, x in m.items() for i in range(x[1])}), "E15"),
            ("S12 gain nul non compté", C, "fausse", lambda e, i: e["niveau"] not in C.BONNES, "E16"),
            ("S13 plusieurs idées d'un marché", C, "tirer", lambda r, n, s, m, g: [e for w in m for L in r.get(w, ()) for e in L][:n], "E17"),
            ("S14 limites effacées", C, "LIMITES", "", "E18")]


def main(argv):
    """Joue, et sabote si demandé. ① RÔLE — Point d'entrée ② ligne de commande ③ `argv` ④ — ⑤ le code [rend: 1] ⑥ épreuves ; puis chaque sabotage, qui doit faire rougir l'épreuve nommée ⑦ — ⑧ — ⑨ — ⑩ écrit ⑪ rend. [sort: non]"""
    if not argv or set(argv[1:]) - {"--saboter"}:
        print("usage : <racine> [--saboter]")
        return 2
    racine = os.path.abspath(argv[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import COMPARER_LES_JUGES as C
    faux = epreuves(racine)
    print("\n".join("ROUGE " + x for x in faux) or "VERT  E1 à E18", flush=True)
    rate = 0
    for nom, objet, attribut, autre, attendue in (sabotages(C) if "--saboter" in argv else ()):
        with C.Remplacer([(objet, attribut, autre)]):
            try:
                f = (epreuves_de_la_comparaison if int(attendue[1:]) >= 13 else epreuves)(racine)
            except Exception as x:   # noqa: BLE001 — une épreuve qui tombe n'est pas une épreuve qui rougit
                f = ["TOMBÉE : %s: %s" % (type(x).__name__, x)]
        ok = any(x.startswith(attendue + " ") for x in f)
        rate += not ok
        print("%s %s — %s" % ("mord " if ok else "RATE ", nom, f[:1]), flush=True)
    return 1 if faux or rate else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
