#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU HASARD À MÉTÉO ÉGALE (A-1668) — SIMULATION UNIQUEMENT, cours INVENTÉS, aucun ordre réel, jamais.

LE SENS : le contrôle « mieux que le hasard » compare la version à un placement sans idée dans la même météo, sans aucun tirage
(`MODULE_JUGEMENT.comparer_a_meteo_egale` ; décisions de Jean-Luc du 28-12-2026 à 17h26 et 23h02 : elle remplace l'ancien tirage au sort).

LES ÉPREUVES
  RETRAIT — plus aucun programme ne définit ni n'appelle l'ancien tirage (motif décalé), ses aides, sa règle des placements ou l'interrupteur.
  MAIN — deux cas entiers calculés à la main (2 actions, 6 séances, 2 achats) : au réglage, puis à l'examen avec son historique.
  SOMME — monde avec trous et arrêts de cotation : la somme de G est le gain brut réel, au centime ; vente au stop comprise.
  SEANCES — G, E et R refaits position par position par un calcul naïf.
  BORDS — jour non compté, ventes au saut d'ouverture, échéance sans cours, achat mal chiffré, bande retirée.
  COMPTE — 19 achats : INCONNU ; 20 : mesuré ; jour absent : INCONNU ; barre de l'examen ; achats refusés.
  PRIX_FIXE — une version à prix fixé (forme de C-105) est mesurée, et le contrôle dit qu'il ne prouve rien : INCONNU.
  AGITATION — plus de la moitié des achats dans un marché agité : la phrase est écrite, et la fiche complète la porte.
  BETA — des actions plus remuantes que les autres : INCONNU ; le bêta moyen est celui d'un calcul naïf.
  VERDICT — le verdict affiche « trop sévère », et tait une probabilité qui ne prouve rien.
  TAILLE — le banc des achats groupés (A-1471) : une version sans talent passe à peu près au taux annoncé, une version à talent passe.
  METEO — une météo datée après coup est refusée par son nom ; celle du dépôt ne change pas quand on ôte l'avenir.
  REGLAGE — avant le regard, le juge rejoue le réglage (prix inventés) : confronté à la ligne de la moulinette, sans lire l'examen.
  CONTRE — contre2.c, le programme de la contre-expertise (copie exacte) : mêmes notes 1 et 2, durée longue et durée d'examen.
  COND — cond.c, le programme du superviseur (copie exacte), vide des mondes et ses notes ; ce code retrouve chaque note.
Avec `--saboter` : les SABOTAGES, chacun sur une copie de programmes/ ; chacun doit rougir SUR LA LIGNE qui dit sa raison.

① RÔLE — Prouver le calcul, ses gardes, et le retrait de l'ancien.
② CONTEXTE D'APPEL — à la main ; la nuit (tests/LANCEMENT_DES_EPREUVES.json).
③ ENTRÉE — `<racine>` · `--seule=<ÉPREUVE>` · `--saboter` : les sabotages, et eux seuls.
④ CONDITIONS D'ENTRÉE — numpy ; gcc pour COND et CONTRE.
⑤ SORTIE — 0 tout vert · 1 un rouge · 2 usage, ou contrôle qui n'a pas pu tourner (R-734).
  [rend: 1]
⑥ TRAITEMENT — les épreuves ; avec `--saboter`, les sabotages.
⑦ UNITÉ — Euros pour 100 000 € ; séances.
⑧ POURQUOI — R-731 ; étapes 17 à 19.
⑨ CE QUI CLOCHE — Aucune vraie ligne (R-732) : la consigne du 28-12-2026 interdit les vrais cours. La part de fausses alertes n'est pas
  remesurée : cond.c l'a mesurée, et ce code retrouve ses notes.
⑩ EFFET — Dossiers temporaires créés puis supprimés.
⑪ TERMINAISON — Bornée ; sous-processus à 300 s.
  [sort: non]
"""
import math
import os
import random
import shutil
import subprocess
import sys
import tempfile
import types as _types

FORMES = ("isolees", "grappes", "meme_jour", "sans_reponse")
RETIRES = {"_tirer_le_motif_decale", "grappes_du_motif", "etiquettes_du_motif", "actions_permises_au_depart", "ESSAIS_DU_MOTIF", "juger_les_placements",
           "ecrire_les_placements", "MARGE_DES_PLACEMENTS_LOG10", "RAISON_PLACEMENTS_70", "CASE_SANS_ACTIONS_PERMISES", "METEO_EGALE_ACCEPTEE"}
TYPES = ("HAUSSE_CALME", "HAUSSE_AGITEE", "BAISSE_CALME", "BAISSE_AGITEE")
SEANCES_C, DEPART_C, VALEURS_C = 1200, 250, 63
REGLES_C = {0: "C107", 1: "C110", 2: "C102", 3: "C105", 4: "C327", 8: "OBJ5_STOP10", 10: "AGITE", 13: "METEO"}


def monde(graine, n_v=12, n_t=420, trous=True):
    """Fabrique un petit monde sans numpy : cours, dates, types ; des séances manquent, deux actions s'arrêtent. [rend: 3] [sort: non]"""
    r = random.Random(graine)
    dates = ["%04d-%02d-%02d" % (2001 + i // 336, 1 + i % 336 // 28, 1 + i % 28) for i in range(n_t)]
    cours, typ, t = {}, {}, 0
    for i, d in enumerate(dates):
        t = r.randrange(4) if r.random() < 0.05 else t
        typ[d] = "INCONNU" if i < 15 else TYPES[t]
    for k in range(n_v):
        c, serie = 50.0 + k, []
        for i in range(n_t if not trous or k > 1 else 150 + 100 * k):
            o = c * math.exp(r.gauss(0, 0.008))
            f = o * math.exp(r.gauss(0, 0.015))
            if not trous or i in (0, n_t - 1) or r.random() > 0.02:
                serie.append({"date": dates[i], "open": round(o, 4), "close": round(f, 4), "high": max(o, f), "low": min(o, f)})
                c = f
        cours["V%02d" % k] = serie
    return cours, dates, typ


def jouer(cours, v, j, duree, a_l_ouverture=False):
    """Achète à l'ouverture de `j`, vend `duree` lignes plus tard ; None à la dernière séance. [rend: 1] [sort: non]"""
    s = cours[v]
    if j + 1 >= len(s):
        return None
    k = min(j + duree, len(s) - 1)
    ouvre = a_l_ouverture and k == j + duree
    px = s[k]["open"] if ouvre else s[k]["close"]
    return {"pe": s[j]["open"], "px": px, "net": 1e5 * (px / s[j]["open"] - 1) - 300.0, "date_sortie": s[k]["date"],
            "motif": "SIGNAL" if ouvre else "HORIZON", "date_entree": s[j]["date"], "date_signal": s[j - 1]["date"], "valeur": v}


def version(forme, cours, r):
    """Rend les achats inventés d'une forme : isolés, en grappes, le même jour, ou presque sans arrêt. [rend: 1] [sort: non]"""
    ops, noms = [], sorted(cours)
    if forme == "isolees":
        pris = [(v, j) for j in range(30, 390, 30) for v in [noms[2 + r.randrange(10)]]]
    elif forme == "grappes":
        pris = [(v, j + i) for j in range(40, 360, 80) for v in [noms[2 + r.randrange(10)]] for i in range(4)]
    elif forme == "meme_jour":
        pris = [(v, j) for j in range(40, 380, 60) for v in r.sample(noms[2:], 3)]
    else:
        pris = [(v, j) for v in noms for j in range(20, len(cours[v]) - 1) if r.random() < 0.2]
    for v, j in pris:
        o = jouer(cours, v, j, 3 + (j % 4), a_l_ouverture=j % 2 == 0)
        if o is not None:
            ops.append(o)
    return ops


def jugees_de(ops, typ):
    """Les achats dont la météo est connue. [rend: 1] [sort: non]"""
    return [o for o in ops if typ[o["date_signal"]] != "INCONNU"]


def principal(argv):
    """Joue les épreuves ; rend 0, 1 ou 2 (⑤ de l'en-tête). [rend: 1] [sort: non]"""
    pos = [a for a in argv if not a.startswith("--")]
    opts = [a for a in argv if a.startswith("--")]
    if len(pos) != 1 or any(o != "--saboter" and not o.startswith("--seule=") for o in opts):
        print("usage : <racine> [--seule=RETRAIT|MAIN|SOMME|SEANCES|BORDS|COMPTE|PRIX_FIXE|AGITATION|VERDICT|ECRAN|BETA|TAILLE|METEO|REGLAGE|CONTRE|COND | --saboter]")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import numpy as np
    import COMMUN
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import MODULE_JUGEMENT as J
    seule = next((o.split("=", 1)[1] for o in opts if o.startswith("--seule=")), None)
    rouges = []

    def dire(ok, texte):
        print(("VERT  " if ok else "ROUGE ") + texte, flush=True)
        if not ok:
            rouges.append(texte)

    def a_jouer(e):
        return seule in (None, e) and "--saboter" not in opts

    def tirer(cours, typ, ops, prix_fixe=None, admis=lambda v, j: True, **k):
        def entree(v, j):
            return jouer(cours, v, j, 5)
        entree.achat_a_prix_fixe = prix_fixe
        return J.etalon_hasard(ops, cours, list(cours), None, None, None, None, mode="meme_type", n_tirages=199, entree=entree,
                               admis=admis, decoupage=_types.SimpleNamespace(jour_meme=True, nom="inventé", types=typ), **k)
    cours, dates, typ = monde(1)
    versions = {f: version(f, cours, random.Random(7)) for f in FORMES}
    noms, grande = sorted(cours), versions["sans_reponse"]
    if a_jouer("RETRAIT"):
        import ast
        vus, lus, dossier = [], 0, os.path.join(racine, "programmes")
        for nom in sorted(x for x in os.listdir(dossier) if x.endswith(".py")):
            with open(os.path.join(dossier, nom), encoding="utf-8") as f:
                arbre = ast.parse(f.read())
            lus += 1
            for n in ast.walk(arbre):      # définitions, noms lus ou écrits, attributs, et noms demandés en texte (`_contrat("…")`)
                mot = getattr(n, "name", None) or getattr(n, "id", None) or getattr(n, "attr", None) or getattr(n, "value", None)
                if isinstance(mot, str) and mot in RETIRES:
                    vus.append("%s l. %s : %s" % (nom, getattr(n, "lineno", "?"), mot))
        dire(not vus and lus > 50, "RETRAIT : aucune trace de l'ancien calcul dans %d programmes : %s" % (lus, vus[:4]))
    if a_jouer("MAIN"):
        # À LA MAIN. Ouverture = clôture de la veille : aucune nuit. Météo de d0 à d5 : H H B B H H ; celle de la VEILLE des séances 1
        # à 5 : H H B B H. Indice R : +5 %, −5 %, +5 %, +5 %, 0. Achat de A le jour 1 à 100, vendu le soir 110 : G1 = 10 000, E1 = 100 000.
        # Achat de B le jour 3 à 90, vendu le jour 4 à 99 : G3 = 0, G4 = 10 000, E3 = E4 = 100 000. M(H) = 100 000 ÷ 3 ; M(B) = 100 000.
        # X = 8 333,33 · 1 666,67 · −5 000 · 5 000 · 0. Somme 10 000 ; somme des carrés 122 222 222 ; note = 3 ÷ √11 = 0,9045 ; p = 0,183.
        d = ["d%d" % i for i in range(6)]
        c = {"A": [100, 110, 110, 121, 121, 121], "B": [100, 100, 90, 90, 99, 99]}
        petit = {v: [{"date": d[i], "open": float(x[max(0, i - 1)]), "close": float(x[i])} for i in range(6)] for v, x in c.items()}
        ops = [{"valeur": "A", "date_signal": "d0", "date_sortie": "d1", "px": 110.0, "motif": "HORIZON"},
               {"valeur": "B", "date_signal": "d2", "date_sortie": "d4", "px": 99.0, "motif": "HORIZON"}]
        plancher, J.ACHATS_MINIMUM_A_METEO_EGALE = J.ACHATS_MINIMUM_A_METEO_EGALE, 2
        try:
            a = tirer(petit, dict(zip(d, ("HAUSSE_CALME",) * 2 + ("BAISSE_CALME",) * 2 + ("HAUSSE_CALME",) * 2)), ops)["a_meteo_egale"]
        finally:
            J.ACHATS_MINIMUM_A_METEO_EGALE = plancher
        dire(a["seances"] == 5 and a["note_toute_la_periode"] is not None and abs(a["note_toute_la_periode"] - 3 / math.sqrt(11)) < 1e-12,
             "MAIN : note 1 = %s, à la main 0,9045 (3 ÷ √11)" % a["note_toute_la_periode"])
        # NOTE 2. Moyenne des séances déjà passées : H 100 000 (la première prend la sienne), H 100 000, B 100 000, B 100 000, H 50 000.
        # X2 = 5 000 · 5 000 · −5 000 · 5 000 · 0. Somme 10 000 ; racine des carrés 10 000 ; note 2 = 1.
        dire(a["note_seances_passees"] is not None and abs(a["note_seances_passees"] - 1) < 1e-12,
             "MAIN : note 2 = %s, à la main 1" % a["note_seances_passees"])
        dire(a["note"] == a["note_toute_la_periode"] is not None, "MAIN : la plus faible est gardée (%s)" % a["note"])
        dire(a["p"] is not None and abs(a["p"] - 0.1829) < 1e-4, "MAIN : probabilité %s, table de la courbe en cloche 0,1829" % a["p"])
        dire(a["ce_qui_est_juge"] == "à météo égale, avant frais ; ne juge pas le choix de la météo" and len(a["limites"]) == 10
             and any("dividendes" in x for x in a["limites"]) and any("cesse de coter" in x for x in a["limites"]),
             "MAIN : la fiche dit ce qui est jugé, et ses dix limites, dividendes compris")
        dire(any(all(m in x for m in ("11 à 13", "20 achats", "4 à 9", "1 à 4", "avant le regard")) for x in a["limites"]), "MAIN : la limite du peu d'achats garde ses chiffres")
        dire(any("26 à 34" in x and "97 à 98" in x for x in a["limites"]) and any("12 à 13" in x and "4,8" in x for x in a["limites"]),
             "MAIN : les familles mal jugées gardent leurs chiffres")
        # L'EXAMEN, même marché, météo H tous les jours, examen dès d2 (séances 3 à 5) ; l'achat de A est au réglage. E jugé : 100 000,
        # 100 000, 0. Note 1 : M = 66 666,67 ; X = −3 333,33 · 6 666,67 · 0 ; note 1 ÷ √5 = 0,4472. Note 2, historique 100 000 puis 0 :
        # M2 = 50 000 puis 66 666,67 ; X2 = −2 500 · 6 666,67 · 0 ; note 4 166,67 ÷ 7 120,00 = 0,5852.
        J.ACHATS_MINIMUM_A_METEO_EGALE = 1
        try:
            x = tirer(petit, {j: "HAUSSE_CALME" for j in d}, ops[1:], periode=("d2", "d5"),
                      reglage={"debut": "d0", "operations": ops[:1]})["a_meteo_egale"]
        finally:
            J.ACHATS_MINIMUM_A_METEO_EGALE = plancher
        dire(x["seances"] == 3 and abs(x["note_toute_la_periode"] - 1 / math.sqrt(5)) < 1e-12,
             "MAIN examen : note 1 = %s, à la main 0,4472 (1 ÷ √5)" % x["note_toute_la_periode"])
        dire(abs(x["note_seances_passees"] - (25 / 6) / math.sqrt(6.25 + 400 / 9)) < 1e-12,
             "MAIN examen : note 2 = %s, à la main 0,5852, historique du réglage compris" % x["note_seances_passees"])
    jugees = [o for o in grande if typ[o["date_signal"]] != "INCONNU"]
    stops = [dict(o, px=o["pe"] * 0.9, motif="SL") if i % 7 == 0 else o for i, o in enumerate(jugees)]
    oui = lambda v, j: True  # noqa: E731
    debut = min(d for d in dates if typ[d] != "INCONNU")
    marche = J.seances_du_marche(cours, noms, dates, oui, typ, debut, dates[-1])
    positions = J.positions_de_la_version(stops, cours, noms, dates, oui, None)
    gains, exposes = J.gains_et_exposes(positions, marche)
    if a_jouer("SOMME"):
        brut = math.fsum(1e5 * (o["px"] / o["pe"] - 1) for o in stops)
        dire(abs(float(gains.sum()) - brut) < 0.01, "SOMME : %d achats, somme de G = gain brut réel, écart %.7f €" % (
            len(stops), abs(float(gains.sum()) - brut)))
    if a_jouer("SEANCES"):
        rg, pn = {d: i for i, d in enumerate(dates)}, marche["part_de_la_nuit"]
        g, e = [0.0] * len(dates), [0.0] * len(dates)
        for o in stops:
            s = {rg[x["date"]]: x for x in cours[o["valeur"]]}
            b, k, q, c = rg[o["date_entree"]], rg[o["date_sortie"]], 1e5 / o["pe"], o["pe"]
            for t in range(b, k + 1):
                nuit_seule = t == k and o["motif"] == "SIGNAL"
                e[t] += q * c * ((1 - pn) if t == b else pn if nuit_seule else 1)
                f = o["px"] if t == k else s[t]["close"] if t in s else c
                g[t] += q * (f - c)
                c = f
        dire(max(abs(a - x) for a, x in zip(g, gains)) < 1e-5, "SEANCES : gain de chaque séance, calcul naïf retrouvé")
        dire(max(abs(a - x) for a, x in zip(e, exposes)) < 1e-4, "SEANCES : euros investis de chaque séance, calcul naïf retrouvé")
        r, nn, jj = [[] for _ in dates], [], []
        for v in noms:
            for a, x in zip(cours[v], cours[v][1:]):
                if a["date"] >= debut:
                    r[rg[x["date"]]].append((x["close"] / a["close"] - 1, x["open"] / a["close"] - 1, x["close"] / x["open"] - 1))
        moy = [[math.fsum(z[i] for z in l) / len(l) for i in range(3)] if l else [0.0] * 3 for l in r]
        nn, jj = math.fsum(m[1] ** 2 for m in moy), math.fsum(m[2] ** 2 for m in moy)
        dire(max(abs(m[0] - x) for m, x in zip(moy, marche["indice"])) < 1e-12 and abs(pn - nn / (nn + jj)) < 1e-12,
             "SEANCES : gain moyen de l'indice et part de la nuit (%.2f), calcul naïf retrouvé" % pn)
        dire([t >= 0 for t in marche["types"][1:]] == [typ[d] != "INCONNU" for d in dates[:-1]], "SEANCES : la météo est celle de la veille")
        court = J.comparer_a_meteo_egale(stops[:60], cours, noms, oui, (debut, dates[150]), _types.SimpleNamespace(jour_meme=True, types=typ))
        dire(court["a_meteo_egale"]["seances"] == max(151, max(rg[o["date_sortie"]] for o in stops[:60])) - rg[debut],
             "SEANCES : comptées jusqu'à la dernière vente (%s)" % court["a_meteo_egale"]["seances"])
    if a_jouer("BORDS"):
        # TROIS TROUS DU RELECTEUR (28-12-2026). ① Un jour sans aucune action permise, pendant une position : rien ne se perd en silence.
        o = next(x for x in jugees if x["motif"] == "HORIZON" and 100 < dates.index(x["date_sortie"]) < 300
                 and dates.index(x["date_sortie"]) - dates.index(x["date_entree"]) >= 3)
        trou = dates[dates.index(o["date_sortie"]) - 1]
        vide = lambda v, j: cours[v][j]["date"] != trou  # noqa: E731
        a = tirer(cours, typ, [x for x in jugees if x["date_entree"] != trou], admis=vide)["a_meteo_egale"]
        dire(a["p"] is None and "un jour dont la météo" in a["impossible"], "BORDS : position tenue un jour non compté → %s" % (a["impossible"] or "acceptée")[:60])
        # ② Les ventes à l'OUVERTURE qui ne disent pas « signal » : le saut sous le stop, le saut sur l'objectif, l'échéance sans cours.
        d, prix = ["e%d" % i for i in range(5)], [(100, 100), (100, 102), (103, 104), (110, 108), (108, 108)]
        seule_ = {"Z": [{"date": x, "open": float(u), "close": float(w)} for x, (u, w) in zip(d, prix)]}
        for motif, attendu in (("SL_GAP", True), ("TP_GAP", True), ("SIGNAL", True), ("HORIZON", True), ("SL", False), ("TP", False)):
            q = J.positions_de_la_version([{"valeur": "Z", "date_signal": "e0", "date_sortie": "e3", "px": 110.0, "motif": motif}], seule_, ["Z"], d, oui, None)
            dire(bool(q["a_l_ouverture"][0]) == attendu, "BORDS : vente %s au cours d'ouverture → %s" % (motif, "ouverture" if attendu else "en séance"))
        q = J.positions_de_la_version([{"valeur": "Z", "date_signal": "e0", "date_sortie": "e3", "px": 108.0, "motif": "HORIZON"}], seule_, ["Z"], d, oui, None)
        dire(not q["a_l_ouverture"][0], "BORDS : échéance au cours de clôture → clôture")
        # ③ Un achat refusé rend INCONNU avec sa raison ; il ne lève pas : après le regard, l'examen serait dépensé.
        for nom, faux, ancien in (("à l'examen", dict(jugees[0], pe=1.0), None), ("au réglage", None, dict(jugees[0], pe=1.0))):
            ici_ = sorted(jugees, key=lambda x: x["date_signal"])
            juge = [x for x in ici_ if x["date_signal"] >= dates[60]][:40]
            k = {"periode": (dates[60], dates[-1]), "reglage": {"debut": dates[15], "operations": [ancien] if ancien else []}}
            try:
                m = C2.mesurer_le_hasard(juge, tirer(cours, typ, juge if ancien else [dict(juge[0], pe=1.0)] + juge[1:], **k))
                dire(m["valeur"] is None and "calcul impossible" in m["raison"], "BORDS : achat mal chiffré %s → INCONNU, nommé" % nom)
            except ValueError:
                dire(False, "BORDS : achat mal chiffré %s → erreur, l'examen serait dépensé" % nom)
        # ④ La bande retirée entre réglage et examen n'entre pas dans la moyenne passée : le résultat est celui d'un monde sans elle.
        g = lambda **p: tirer(cours, typ, juge, periode=(dates[60], dates[-1]), reglage=dict({  # noqa: E731
            "debut": dates[15], "operations": [x for x in ici_ if x["date_sortie"] <= dates[40]]}, **p))["a_meteo_egale"]
        avec, sans_ = g(), g(fin=dates[40])
        ip = J.positions_de_la_version(juge, cours, noms, dates, oui, None)
        ia = J.positions_de_la_version([x for x in ici_ if dates[15] <= x["date_signal"] and x["date_sortie"] <= dates[40]], cours, noms, dates, oui, None)
        mm = J.seances_du_marche(cours, noms, dates, oui, typ, dates[15], dates[-1])
        g1, e1 = J.gains_et_exposes(ip, mm)
        e0 = J.gains_et_exposes(ia, mm)[1]
        garde = [t for t in range(len(dates)) if mm["comptee"][t] and (t <= 40 or t > 60)]
        cumul, nb, xs = {}, {}, []
        for t in garde:
            y, x = int(mm["types"][t]), float(e1[t] if t > 60 else e0[t])
            if t > 60:
                xs.append(float(g1[t]) - (cumul[y] / nb[y] if nb.get(y) else x) * float(mm["indice"][t]))
            cumul[y], nb[y] = cumul.get(y, 0.0) + x, nb.get(y, 0) + 1
        naive = math.fsum(xs) / math.sqrt(math.fsum(x * x for x in xs))
        dire(abs(sans_["note_seances_passees"] - naive) < 1e-9 and abs(avec["note_seances_passees"] - naive) > 1e-6,
             "BORDS : bande retirée exclue de l'historique, calcul naïf retrouvé")
    if a_jouer("COMPTE"):
        table = J.table_de_la_loi_et_des_seuils_en_attente(racine)
        table = table[0] if isinstance(table, tuple) else table
        examen = {"periode": (dates[60], dates[-1]), "reglage": {"debut": dates[15], "operations": [o for o in jugees
                                                                                          if o["date_signal"] < dates[60]]}}
        tous, jugees = jugees, sorted((o for o in jugees if o["date_signal"] >= dates[60]), key=lambda o: o["date_signal"])
        sans_passe = tirer(cours, typ, jugees[:20], periode=examen["periode"])
        c = C2.controle_2(jugees[:20], sans_passe, "30", k=40, table=table)
        dire(c["etat"] == "INCONNU" and "historique du réglage" in c["raison"], "COMPTE : examen sans l'historique du réglage → INCONNU, nommé")
        for n in (19, 20):
            rendu = tirer(cours, typ, jugees[:n], **examen)
            m, c = C2.mesurer_le_hasard(jugees[:n], rendu), C2.controle_2(jugees[:n], rendu, "30", k=40, table=table)
            dire((m["valeur"] is None) == (n < 20) and (c["etat"] == "INCONNU") == (n < 20), "COMPTE : %d achats → %s" % (n, c["etat"]))
        a = rendu["a_meteo_egale"]
        dire(c["valeur"] == a["p"] and c["tirages"] == 0 and m["tirages"] is None and c["a_meteo_egale"] is a,
             "COMPTE : p lue sans tirage, sans règle des placements, k = 40 compris")
        seuil = J.seuil_de_la_loi(table, C2.CLE_DU_SEUIL_STRICT, 40)[0]
        etats = [C2.controle_2(jugees[:20], dict(rendu, a_meteo_egale=dict(a, p=p)), "30", k=40, table=table)["etat"]
                 for p in (seuil / 1.01, seuil)]
        dire(etats == ["PASSE", "BLOQUE"], "COMPTE : sous 0,05 ÷ k PASSE, égale à la barre BLOQUE : %s" % etats)
        jugees = tous
        sans = {d: t for d, t in typ.items() if d != jugees[5]["date_signal"]}
        m = C2.mesurer_le_hasard(jugees, tirer(cours, sans, jugees))
        dire(m["valeur"] is None and "A-1118" in m["raison"], "COMPTE : un jour absent du découpage → INCONNU")
        x = m["cases"]["a_meteo_egale"]["impossible"]
        dire(x.startswith("%d achat(s) un jour absent" % sum(o["date_signal"] == jugees[5]["date_signal"] for o in jugees)) and "pas assez" not in x, "COMPTE : un jour absent se dit, jamais « pas assez d'achats »")
        tard = {d: "INCONNU" if d <= dates[40] else t for d, t in typ.items()}
        m = C2.mesurer_le_hasard(jugees, tirer(cours, tard, jugees))
        dire(m["cases"]["operations_exclues_sans_type"] == sum(o["date_signal"] <= dates[40] for o in jugees) > 0 and m["valeur"] is not None,
             "COMPTE : les achats sans météo connue sont exclus et comptés (%s)" % m["cases"]["operations_exclues_sans_type"])
        for nom, faux, regle in (("en double", jugees[:1] * 2, oui), ("mauvais prix", [dict(jugees[0], pe=1.0)], oui),
                                 ("hors de l'indice", jugees[:1], lambda v, j: False)):
            try:
                J.positions_de_la_version(faux, cours, noms, dates, regle, None)
                dire(False, "COMPTE : achat %s accepté" % nom)
            except ValueError:
                dire(True, "COMPTE : achat %s refusé" % nom)
    if a_jouer("PRIX_FIXE"):
        import MODULE_POSITIONS as MP
        ordre, ops = COMMUN.AchatAPrixFixe(1), []
        for v in noms:
            for j in range(20, len(cours[v]) - 6, 9):
                p = MP.prix_d_achat_fixe(cours[v], j, ordre, dates)
                if p is not None and typ[cours[v][j - 1]["date"]] != "INCONNU":
                    b = cours[v][j + 5]
                    ops.append({"valeur": v, "date_signal": cours[v][j - 1]["date"], "date_sortie": b["date"], "px": b["close"], "pe": p,
                                "motif": "HORIZON", "net": 0.0})
        sous = sum(o["pe"] < cours[o["valeur"]][[s["date"] for s in cours[o["valeur"]]].index(o["date_signal"]) + 1]["open"] for o in ops)
        try:
            m = C2.mesurer_le_hasard(ops, tirer(cours, typ, ops, prix_fixe=ordre))
        except ValueError as x:
            m = {"valeur": None, "raison": str(x)}
        a = (m.get("cases") or {}).get("a_meteo_egale") or {"p": None, "note": None}
        dire(a["p"] is not None and sous > 10, "PRIX_FIXE : %d achats, dont %d sous l'ouverture : la note est calculée (%s)" % (len(ops), sous, m["raison"][:50]))
        dire(m["valeur"] is None and "ne prouve rien" in m["raison"] and len(m["raison"]) <= 151, "PRIX_FIXE : le contrôle dit qu'il ne prouve rien")
        table = J.table_de_la_loi_et_des_seuils_en_attente(racine)
        rendu = tirer(cours, typ, ops, prix_fixe=ordre)
        rendu["a_meteo_egale"] = dict(rendu["a_meteo_egale"], p=1e-9, historique_du_reglage=True)
        c = [C2.controle_2(ops, rendu, "30", k=1, table=table[0] if isinstance(table, tuple) else table), C2.controle_2(ops, rendu, "70", largeur=0.5)]
        dire([x["etat"] for x in c] == ["INCONNU"] * 2, "PRIX_FIXE : même avec une probabilité minuscule, INCONNU au tri et à l'examen")
    if a_jouer("AGITATION"):
        phrases = [J.avertissement_de_l_agitation({"HAUSSE_AGITEE": n, "BAISSE_AGITEE": 1, "HAUSSE_CALME": 10}) for n in (9, 10)]
        dire(phrases[0] == "" and "trop sévère" in phrases[1] and "0,9" in phrases[1] and "11 achats sur 21" in phrases[1], "AGITATION : 10 achats agités sur 20, rien ; 11 sur 21, la phrase")
        agites = [o for o in jugees_de(grande, typ) if typ[o["date_signal"]].endswith("AGITEE")]
        a = tirer(cours, typ, agites)["a_meteo_egale"]
        dire(any("trop sévère" in x for x in a["avertissements"]) and a["p"] is not None, "AGITATION : la note porte la phrase, le résultat ne change pas")
        import CONTRATS_DES_FICHIERS as CT
        import FAIRE_LA_FICHE_COMPLETE as FC
        ligne = dict.fromkeys(CT.RESULTATS_DES_VERSIONS, "")
        ligne.update({CT.COLONNE_P70: "0.01", CT.COLONNE_P_HASARD_70: "0.0001", CT.COLONNE_TIRAGES_HASARD_70: CT.SANS_TIRAGE_A_METEO_EGALE, "gain_net_euros_70": "10",
                      CT.colonne_par_type("operations", "jour_meme", "BAISSE_AGITEE"): "30", CT.colonne_par_type("operations", "jour_meme", "HAUSSE_CALME"): "5"})
        texte = "\n".join(FC.lignes_du_seul_reglage(ligne))
        dire("30 achats sur 35" in texte and "moins de 0,001" in texte, "AGITATION : la fiche complète porte la phrase, et n'écrit pas « 0,000 »")
        texte = "\n".join(FC.lignes_du_seul_reglage(dict(ligne, **{CT.COLONNE_TIRAGES_HASARD_70: "199"})))
        dire("ancien calcul" in texte and "fait mieux" not in texte, "AGITATION : une fiche d'avant dit « à refaire », jamais « il fait mieux »")
    if a_jouer("VERDICT"):
        import AFFICHER_LE_VERDICT as AV
        rendu = tirer(cours, typ, [o for o in jugees_de(grande, typ) if typ[o["date_signal"]].endswith("AGITEE")])
        a = rendu["a_meteo_egale"]
        voir = lambda **k: AV.afficher_l_origine_du_gain({}, {"ops": [{"net": 1.0}], "hasard": [dict(rendu, a_meteo_egale=dict(a, **k))]})  # noqa: E731
        _e, v, _c, r = voir(p=0.0123)
        dire(v["30"]["jour"] == 0.0123 and r.startswith("ATTENTION, contrôle trop sévère"), "VERDICT : la probabilité et « trop sévère » se lisent")
        _e, v, _c, r = voir(p=0.0123, avertissements=[])
        dire("trop sévère" not in r, "VERDICT : sans avertissement, rien n'est ajouté")
        for case, mot in (("ne_prouve_rien", J.PRIX_FIXE_NE_PROUVE_RIEN), ("impossible", "à météo égale : essai")):
            _e, v, _c, r = voir(p=0.0123, **{case: mot})
            dire(v["30"]["jour"] is None and mot in r, "VERDICT : %s → aucune probabilité, la raison à la place" % case)
    if a_jouer("ECRAN"):      # ce que Jean-Luc lit : le vrai programme du verdict, une fausse porte qui rend trois verdicts
        import ENCHAINER_LA_MOULINETTE as EN
        porte = ("NOTE_AUCUN_REGARD_INSCRIT = LIGNE_REGARD_DEPENSE = 'x'\n"
                 "def juger_un_envoi(racine, qui, versions, cas):\n"
                 "    m = lambda etat, raison, *a: {'verdict': 'V', 'motif': 'NE BAT PAS LE HASARD', 'controles': {'bat_le_hasard': {'etat': etat, "
                 "'raison': raison, 'detail': {'a_meteo_egale': {'avertissements': list(a)}}}}}\n"
                 "    return {'A': m('BLOQUE', '', 'ATTENTION, trop sévère'), 'B': m('INCONNU', 'ne prouve rien'), 'C': m('BLOQUE', ''), "
                 "'D': {'verdict': 'NON JUGEABLE', 'motif': 'refus'}}\n")
        tmp = tempfile.mkdtemp(prefix="ecran_meteo_")
        try:
            os.mkdir(os.path.join(tmp, "programmes"))
            with open(os.path.join(tmp, "programmes", "PORTE.py"), "w", encoding="utf-8") as f:
                f.write(porte)
            p = subprocess.run([sys.executable, "-B", "-c", EN.PROGRAMME_DU_VERDICT, "programmes/PORTE.py", "S", "E01", "2", '["A", "B", "C", "D"]', "sortie.json"],
                               cwd=tmp, capture_output=True, text=True, timeout=60)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        lus = [x.strip() for x in p.stdout.splitlines()]
        dire(p.returncode == 0 and len(lus) == 6 and lus[0].startswith("VERDICT A") and lus[1].endswith(": ATTENTION, trop sévère") and lus[2].startswith("VERDICT B")
             and lus[3].endswith(": ne prouve rien") and lus[4].startswith("VERDICT C") and lus[5].startswith("VERDICT D"), "ECRAN : l'avertissement et la raison "
             "du contrôle sous leur verdict, rien sous les autres (%s)" % (p.stderr[-120:] or len(lus)))
    if a_jouer("BETA"):
        g, dd = random.Random(11), dates
        com = [g.gauss(0, 0.01) for _ in dd]
        vif, noms_b = {}, ["B%02d" % k for k in range(12)]
        for k, v in enumerate(noms_b):
            c, vif[v] = 100.0, []
            for i, d in enumerate(dd):
                o, c = c, c * (1 + (0.5 + 0.1 * k) * com[i] + g.gauss(0, 0.004))
                vif[v].append({"date": d, "open": o, "close": c})
        ty = {d: TYPES[(i // 20) % 4] for i, d in enumerate(dd)}

        def naif(ops):
            """Le bêta moyen des achats, action par action, sans numpy. [rend: 1] [sort: non]"""
            gain = {v: [0.0] + [x["close"] / a["close"] - 1 for a, x in zip(vif[v], vif[v][1:])] for v in noms_b}
            tous = [math.fsum(gain[v][i] for v in noms_b) / 12 for i in range(len(dd))]

            def beta(v, i):
                d0 = max(0, i - 250) + 1
                x, y = tous[d0:i + 1], gain[v][d0:i + 1]
                mx, my = math.fsum(x) / len(x), math.fsum(y) / len(y)
                return math.fsum((a - mx) * (b - my) for a, b in zip(x, y)) / math.fsum((a - mx) ** 2 for a in x)
            rendus = []
            for o in ops:
                i = dd.index(o["date_signal"])
                rendus.append(beta(o["valeur"], i) / (math.fsum(beta(v, i) for v in noms_b) / 12))
            return math.fsum(rendus) / len(rendus)
        for nom, choix, voulu in (("les trois plus remuantes", noms_b[9:], True), ("toutes, au hasard", noms_b, False), ("les trois plus calmes", noms_b[:3], False)):
            ops = [x for x in (jouer(vif, g.choice(choix), j, 3) for j in range(80, 380, 5)) if x]
            rendu = tirer(vif, ty, ops)
            a, m = rendu["a_meteo_egale"], C2.mesurer_le_hasard(ops, rendu)
            dire(abs(a["beta_des_achats"] - naif(ops)) < 1e-9, "BETA %s : %.3f, calcul naïf retrouvé" % (nom, a["beta_des_achats"]))
            dire((m["valeur"] is None and "plus remuantes" in m["raison"]) == voulu and a["p"] is not None, "BETA %s → %s" % (nom, m["raison"][:60] or "jugée"))
        # LA BARRE ELLE-MÊME (29-12-2026, relecture D6) : deux actions, B06 et B07, dosées pour tomber de part et d'autre de 1,06
        for dose, voulu in (((6, 6, 7), False), ((6, 7, 7, 6, 7), True), ((7,), True)):
            rendu = tirer(vif, ty, [x for x in (jouer(vif, noms_b[dose[i % len(dose)]], j, 3) for i, j in enumerate(range(80, 380, 5))) if x])
            a = rendu["a_meteo_egale"]
            dire(bool(a["ne_prouve_rien"]) == voulu, "BETA, de part et d'autre de la barre : %.3f → %s" % (a["beta_des_achats"], "INCONNU" if voulu else "jugée"))
        # LA MOYENNE CONTOURNÉE (D3) : vives dans la hausse, calmes dans la baisse
        ops = [x for x in (jouer(vif, g.choice(noms_b[8:10] if ty[dd[j - 1]].startswith("HAUSSE") else noms_b[:3]), j, 3) for j in range(80, 380, 4)) if x]
        a = tirer(vif, ty, ops)["a_meteo_egale"]
        hausse = [o for o in ops if ty[o["date_signal"]].startswith("HAUSSE")]
        dire(a["beta_des_achats"] < 1.06 and "en marché haussier" in a["ne_prouve_rien"] and len(a["ne_prouve_rien"]) <= 151, "BETA : vives dans la hausse, calmes dans la "
             "baisse : moyenne %.2f, mais INCONNU" % a["beta_des_achats"])
        dire(abs(a["beta_des_achats_en_hausse"] - naif(hausse)) < 1e-9, "BETA en marché haussier : %.3f, calcul naïf retrouvé" % a["beta_des_achats_en_hausse"])
        a = tirer(vif, ty, hausse[:19] + [o for o in ops if o not in hausse])["a_meteo_egale"]
        dire(a["beta_des_achats_en_hausse"] is None and not a["ne_prouve_rien"], "BETA : 19 achats en marché haussier → trop peu pour les regarder seuls")
        jeunes = [x for x in (jouer(vif, noms_b[11], j, 1) for j in range(2, 40)) if x]
        a = tirer(vif, ty, jeunes)["a_meteo_egale"]
        dire(a["beta_des_achats"] is None and any("non mesurée" in x for x in a["avertissements"]), "BETA : moins de 60 séances avant les achats → non mesurée, dit")
    if a_jouer("TAILLE"):
        import BANC_DES_TRICHEURS as BT
        for cas, talent, bas, haut in (("meme_jour_5", 0.0, 0.02, 0.09), ("grappe_meme_10", 0.0, 0.02, 0.09), ("grappe_meme_5", 1.0, 0.5, 1.0)):
            t = BT.taux_du_controle_2(cas, 200, 1, 20261228, talent=talent)
            # quelques versions à très peu d'actions distinctes tombent, par chance, sur des remuantes : INCONNU, jamais plus d'une sur dix
            autres = [x for x in t["inconnus"] if "plus remuantes" not in x]
            dire(t["rejet_05"] is not None and bas <= t["rejet_05"] <= haut and not autres and sum(t["inconnus"].values()) <= 20,
                 "TAILLE %s, talent %s : %.3f acceptées au seuil de 5 %% sur %d ; %d INCONNU pour actions remuantes ; %s" % (
                     cas, talent, t["rejet_05"], t["n"], sum(t["inconnus"].values()), autres))
    if a_jouer("METEO"):
        import MODULE_QUAND_JOUER as QJ
        apres = QJ.decoupage_depuis_des_lignes([{"date": d, "type": t} for d, t in typ.items()], "daté après coup", False)
        try:
            J.comparer_a_meteo_egale(jugees, cours, noms, oui, None, apres)
            refus = "accepté"
        except ValueError as x:
            refus = str(x)
        dire("MÉTÉO DATÉE APRÈS COUP refusée" in refus and "daté après coup" in refus, "METEO : une météo datée après coup → %s" % refus[:70])
        g = random.Random(3)
        niveaux, x = {}, 3000.0
        for i in range(900):
            x *= math.exp(g.gauss(0, 0.02 if i // 60 % 3 == 0 else 0.008))
            niveaux["%04d-%02d-%02d" % (2001 + i // 336, 1 + i % 336 // 28, 1 + i % 28)] = x
        entiere, js = QJ.decoupage_du_jour_meme(niveaux, 20, 0.8), sorted(niveaux)
        pareil = all(QJ.decoupage_du_jour_meme({d: niveaux[d] for d in js[:n]}, 20, 0.8).types == {d: entiere.types[d] for d in js[:n]}
                     for n in range(300, 900, 37))
        dire(pareil and entiere.jour_meme and len(set(entiere.types.values())) == 5,
             "METEO : celle du dépôt, recalculée sans l'avenir à 17 dates : aucun jour ne change")
    if a_jouer("REGLAGE"):
        _reglage_avant_le_regard(racine, dire, J, C2)
    if a_jouer("CONTRE"):
        code = _contre_contre2(J, np, COMMUN, tirer, dire)
        if code:
            return code
    if a_jouer("COND"):
        code = _contre_cond(J, np, COMMUN, tirer, dire)
        if code:
            return code
    if "--saboter" in opts:
        for nom, avant, apres, visee, ligne in SABOTAGES:
            code, vus = _saboter(racine, avant, apres, visee)
            dire(code == 1 and bool(vus) and all(x.startswith("ROUGE " + ligne) for x in vus),
                 "SABOTAGE %s, sur la seule ligne « %s » : code %s, %s" % (nom, ligne, code, (vus or ["aucun rouge"])[0][:80]))
    return 1 if rouges else 0


def _contre_cond(J, np, COMMUN, tirer, dire):
    """Compile cond.c, relit deux mondes et ses notes, confronte. Rend 0, ou 2 s'il n'a pas pu tourner. [rend: 1] [sort: non]"""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "donnees_meteo_egale", "cond.c"), encoding="utf-8") as f:
        source = f.read()
    ancre = '    printf("%d,%s,%d,%.1f,%.3f",m,nom[r]'
    vidage = '    {FILE*F=fopen(getenv("VIDAGE"),"ab");static int vu_=-1;int H_[4]={r,nop,m,vu_!=m};fwrite(H_,sizeof H_,1,F);if(vu_!=m){vu_=m;' \
        'fwrite(O,sizeof O,1,F);fwrite(C,sizeof C,1,F);fwrite(Lo,sizeof Lo,1,F);fwrite(typ,sizeof typ,1,F);fwrite(in,sizeof in,1,F);}' \
        'for(int i=0;i<nop;i++){int c=op[i];double w[5]={pd[c],pv[c],kx[c],vo[c],vp[c]};fwrite(w,sizeof w,1,F);}' \
        'fwrite(vrai,sizeof vrai,1,F);fclose(F);}\n'
    if shutil.which("gcc") is None or source.count(ancre) != 1:
        print("COND n'a pas pu tourner : gcc absent, ou texte introuvable dans cond.c (R-734)")
        return 2
    n_v, n_t = VALEURS_C, SEANCES_C
    commande = ["0", "2", "2", "0", str(sum(1 << r for r in REGLES_C)), "1"]
    tmp = tempfile.mkdtemp(prefix="cond_")
    try:
        # deux fabrications : telle quelle (nombres courts, notes imprimées à 3 décimales), et en nombres longs avec le vidage
        for nom, texte, plus in (("a", source, []), ("b", source.replace(ancre, vidage + ancre), ["-Dfloat=double"])):
            with open("%s/%s.c" % (tmp, nom), "w", encoding="utf-8") as f:
                f.write(texte)
            subprocess.run(["gcc", "-O2", "-w", "-DTT=%d" % n_t, "-DND=1", "-o", "%s/%s" % (tmp, nom), "%s/%s.c" % (tmp, nom), "-lm"] + plus,
                           check=True, timeout=300)
        lignes = subprocess.run([tmp + "/a"] + commande, check=True, timeout=300, capture_output=True, text=True).stdout.splitlines()
        subprocess.run([tmp + "/b"] + commande, check=True, timeout=300, env=dict(os.environ, VIDAGE=tmp + "/v"), stdout=subprocess.DEVNULL)
        with open(tmp + "/v", "rb") as f:
            brut = f.read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    imprimees = {(int(x[0]), x[1]): x for x in (y.split(",") for y in lignes)}
    dates, noms, o, vues = ["S%05d" % t for t in range(n_t)], ["V%02d" % v for v in range(n_v)], [0], set()

    def lire(genre, n):
        t = np.frombuffer(brut, genre, n, o[0])
        o[0] += t.nbytes
        return t
    vraie_mesure, parts = J.seances_du_marche, []

    def un_quart(*a):       # cond.c pose la nuit à un quart de la séance, vrai de ses cours ; ici elle est mesurée, on la remplace
        m = vraie_mesure(*a)
        parts.append(m["part_de_la_nuit"])
        return dict(m, part_de_la_nuit=0.25)
    while o[0] < len(brut):
        r, nop, monde_, neuf = lire("i4", 4).tolist()
        if neuf:
            ouv, clo, bas = (lire("f8", n_v * n_t).reshape(n_v, n_t) for _ in range(3))
            typ_c, dedans = lire("i4", n_t), lire("i1", n_v * n_t).reshape(n_t, n_v)
            cours = {noms[v]: [{"date": dates[t], "open": float(ouv[v, t]), "close": float(clo[v, t]), "low": float(bas[v, t])}
                               for t in range(n_t)] for v in range(n_v)}
            typ = {dates[t]: TYPES[typ_c[t]] for t in range(n_t)}
        w, vrai = lire("f8", 5 * nop).reshape(nop, 5), lire("f8", 6)
        ops = [{"date_signal": dates[int(t)], "valeur": noms[int(v)], "date_sortie": dates[int(k)], "px": px, "motif": "SIGNAL" if u else "SL"}
               for t, v, k, u, px in w]
        k = dict(prix_fixe=COMMUN.AchatAPrixFixe(5) if r == 3 else None, admis=lambda v, j: bool(dedans[j - 1, int(v[1:])]),
                 periode=(dates[DEPART_C], dates[-1]))
        J.seances_du_marche = un_quart
        try:
            a = tirer(cours, typ, ops, **k)["a_meteo_egale"]
        finally:
            J.seances_du_marche = vraie_mesure
        libre = tirer(cours, typ, ops, **k)["a_meteo_egale"]
        x = imprimees[monde_, REGLES_C[r]]
        ecart = max(abs(a["note_toute_la_periode"] - vrai[4]), abs(a["note_avec_une_seule_attente"] - vrai[3])) if a["note"] is not None else 9.0
        # C105 : le dépôt arrondit le prix fixé à cinq décimales, cond.c non
        dire(ecart < (1e-5 if r == 3 else 1e-9) and abs(a["note_toute_la_periode"] - float(x[34])) < 0.0011
             and abs(0.5 * math.erfc(a["note_toute_la_periode"] / math.sqrt(2)) - float(x[30])) < 0.0011,
             "COND monde %d, %s : %d achats, écart de note 1 %.0e ; imprimée retrouvée ; part de la nuit mesurée %.2f : note changée de %.3f"
             % (monde_, REGLES_C[r], nop, ecart, parts[-1], abs(libre["note"] - a["note"])))
        vues.add((monde_, r))
    dire(len(vues) == 2 * len(REGLES_C), "COND : %d confrontations" % len(vues))
    return 0


def _reglage_avant_le_regard(racine, dire, J, C2):
    """Joue `achats_du_reglage` puis `_hasard` du juge sur trois actions aux prix INVENTÉS, 2000-2023. [rend: rien] [sort: non]"""
    import csv
    import datetime
    import CONTRATS_DES_FICHIERS as CF
    import JOUER_LES_VERSIONS as JV
    import JUGE_DES_STRATEGIES as JS
    import JUGER_UNE_FICHE as JF
    with open(os.path.join(racine, *CF.REGISTRE_DES_STRATEGIES.split("/")), encoding="utf-8") as f:
        fiche = [x for x in csv.DictReader(f) if x["id"] == "CONNORS-TROIS-BAISSES-LIVRE"][-1]
    fiche = dict(fiche, id="INVENTEE-1", univers="AI, BN, OR", periode="2000-01-03 -> 2023-12-29")
    g, jour, dates, cours = random.Random(5), datetime.date(2000, 1, 3), [], {}
    while jour <= datetime.date(2023, 12, 29):
        if jour.weekday() < 5:
            dates.append(jour.isoformat())
        jour += datetime.timedelta(1)
    for v in ("AI", "BN", "OR"):
        c, cours[v] = 50.0, []
        for d in dates:
            o = c * math.exp(g.gauss(0, 0.005))
            c = o * math.exp(g.gauss(0, 0.012))
            cours[v].append({"date": d, "open": round(o, 3), "high": round(max(o, c) * 1.003, 3), "low": round(min(o, c) * 0.997, 3),
                             "close": round(c, 3), "volume": 1000.0})
    mp, signal = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos_reglage"), JS.signal_de_la_fiche(racine, fiche)
    mnemo, bornes, tous = {v: v for v in cours}, ("2000-01-03", "2023-12-29"), set(dates)
    # la garde M (composition du jour) et la famille lisent les vraies tables : remplacées, ce n'est pas elles qu'on éprouve
    vrais = JS.garde_composition, JF.VC.famille_deja_jouee, JF._resultats_assembles_de_l_envoi, JS.jouer, JF.QJ.decoupage_par_defaut
    ligne, vus = {}, []
    JS.garde_composition, JF.VC.famille_deja_jouee = (lambda *a, **k: ("", "")), (lambda *a: [])
    JF._resultats_assembles_de_l_envoi = lambda *a: ([ligne], "")
    try:
        frontiere = J.frontiere_de_la_fiche(fiche, tous, bornes)
        fin, _ = J.fin_de_la_partie_de_reglage(tous, 4, frontiere)
        jeton, _ = JS.jeton_de_reglage(racine, fiche, tous, bornes, 4, fin, J)
        fin_des_achats = dates[dates.index(fin) - 5]
        ops, _ = JS.jouer(fiche, JV.cours_coupes_a(cours, fin), mnemo, signal, mp, periode=(bornes[0], fin_des_achats), recu=jeton)
        r70 = JV.partie_de_reglage(J, ops, tous, 4, frontiere)[1]          # la ligne, écrite comme la moulinette l'écrit
        ligne.update({"id_version": "INVENTEE-1", "horizon": "4", "frontiere_70_30": frontiere, "periode_debut": bornes[0],
                      "periode_fin": fin_des_achats, "operations_70": str(r70["n"]), "gain_net_euros_70": "%.2f" % r70["net"]})

        def jouer_vu(f, c, *a, **k):
            vus.append((max(s[-1]["date"] for s in c.values()), type(k.get("recu")).__name__))
            return vrais[3](f, c, *a, **k)
        JS.jouer = jouer_vu

        def rejouer():
            try:
                return JF.achats_du_reglage(racine, fiche, cours, None, mnemo, signal, mp, None)
            except Exception as e:  # noqa: BLE001 — comme `_preparer_le_jeu` : fermé par défaut
                return None, "%s : %s" % (type(e).__name__, str(e)[:60])
        x, raison = rejouer()
        dire(x is not None and len(x["operations"]) == len(ops) > 1000 and x["fin"] == fin and not raison,
             "REGLAGE : le réglage rejoué est celui de la moulinette (%s)" % (raison or "%d achats" % len(ops)))
        x = x or {"debut": bornes[0], "fin": fin, "operations": ops}
        dire(vus == [(fin, "JetonDeReglage")] and fin < frontiere, "REGLAGE : aucune séance après le %s n'est lue, examen dès le %s : %s" % (fin, frontiere, vus))
        for nom, cle, faux in (("nombre", "operations_70", "1"), ("gain", "gain_net_euros_70", "%.2f" % (r70["net"] + 0.02)),
                               ("frontière", "frontiere_70_30", "2018-10-15")):
            vrai, ligne[cle] = ligne[cle], faux
            y, raison = rejouer()
            ligne[cle] = vrai
            dire(y is None and bool(raison) and "€" not in raison, "REGLAGE : %s différent de la moulinette → refus avant le regard" % nom)
        JF.VC.famille_deja_jouee = lambda *a: ["C5"]
        y, raison = rejouer()
        dire(y is None and "famille déjà jouée" in raison, "REGLAGE : famille déjà jouée (C5) → refus avant le regard, nommé")
        # puis le vrai chemin du juge après le regard, sur l'examen INVENTÉ
        recu = JS.jeton_de_reglage
        examen = (frontiere, dates[-6])
        JF.QJ.decoupage_par_defaut = lambda r: _types.SimpleNamespace(jour_meme=True, nom="inventé", types={
            d: TYPES[(i // 45) % 4] for i, d in enumerate(dates)})
        garde, JS._garde_du_regard_unique = JS._garde_du_regard_unique, lambda *a, **k: None      # le reçu n'est pas l'objet ici
        try:
            ops_e, _ = vrais[3](fiche, cours, mnemo, signal, mp, periode=examen)
            jeu = {"ops": J.operations_au_gain_juge(ops_e), "cours": cours, "lecture": None, "mod_pos": mp, "tp": JS.seuil_de_la_fiche_ou_aucun(fiche, "tp"),
                   "sl": JS.seuil_de_la_fiche_ou_aucun(fiche, "sl"), "h": 4, "univ": list(cours), "periode": examen, "recu": None, "reglage": x}
            rendus, raison = JF._hasard_ou_sa_raison(racine, jeu, 0.05)
        finally:
            JS._garde_du_regard_unique = garde
        a = next(h for h in rendus if h["mode"] == "meme_type")["a_meteo_egale"]
        table = J.table_de_la_loi_et_des_seuils_en_attente(racine)
        c = C2.controle_2(jeu["ops"], next(h for h in rendus if h["mode"] == "meme_type"), "30", k=1, table=table[0] if isinstance(table, tuple) else table)
        dire(a["historique_du_reglage"] and a["p"] is not None and c["etat"] in ("PASSE", "BLOQUE") and len(rendus) == 3 and recu is JS.jeton_de_reglage,
             "REGLAGE : l'historique arrive jusqu'au contrôle de l'examen, qui conclut (%s)" % (a["impossible"] or "mesuré"))
    finally:
        JS.garde_composition, JF.VC.famille_deja_jouee, JF._resultats_assembles_de_l_envoi, JS.jouer, JF.QJ.decoupage_par_defaut = vrais


def _contre_contre2(J, np, COMMUN, tirer, dire):
    """Compile contre2.c avec un vidage, et confronte les deux notes. Rend 0, ou 2 s'il n'a pas pu tourner. [rend: 1] [sort: non]"""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "donnees_meteo_egale", "contre2.c"), encoding="utf-8") as f:
        texte = f.read()
    ajouts = [("static int NO;", "static double OPS_[200000][6];static int nops_;static int NO;"),
              ("BR+=w*(pv-pe);\n", "BR+=w*(pv-pe);{double*z=OPS_[nops_++];z[0]=v;z[1]=t;z[2]=pe;z[3]=k;z[4]=ouv;z[5]=pv;}\n"),
              ("NO=0;BR=0;\n", "NO=0;BR=0;nops_=0;\n"),
              ('   printf("%d %d %d %s', '   {FILE*F=fopen(getenv("VIDAGE"),"ab");if(r==0){fwrite(&T,4,1,F);for(int v=0;v<A;v++){fwrite(Cl[v],8,T,F);'
               'fwrite(Op[v],8,T,F);fwrite(Lw[v],8,T,F);fwrite(mem[v],1,T,F);}fwrite(ty,4,T,F);}int h_[2]={r,nops_};fwrite(h_,4,2,F);'
               'fwrite(OPS_,48,nops_,F);double n_[2]={D0(ty,E),DP(ty,E,W,0)};fwrite(n_,8,2,F);fclose(F);}\n   printf("%d %d %d %s')]
    if shutil.which("gcc") is None or any(texte.count(a) != 1 for a, _ in ajouts):
        print("CONTRE n'a pas pu tourner : gcc absent, ou texte introuvable dans contre2.c (R-734)")
        return 2
    for a, b in ajouts:
        texte = texte.replace(a, b)
    gardees = {0: "C102", 1: "C105", 2: "C107", 3: "C110", 8: "AGITE", 18: "chuteMM200", 19: "loin40", 20: "monte50"}
    vraie_mesure = J.seances_du_marche
    J.seances_du_marche = lambda *a: dict(vraie_mesure(*a), part_de_la_nuit=0.25)      # posée à un quart dans contre2.c aussi
    try:
        for duree, n in (("longue", 3001), ("examen", 1329)):
            tmp = tempfile.mkdtemp(prefix="contre_")
            try:
                with open(tmp + "/c.c", "w", encoding="utf-8") as f:
                    f.write(texte)
                subprocess.run(["gcc", "-O2", "-w", "-o", tmp + "/c", tmp + "/c.c", "-lm"], check=True, timeout=300)
                subprocess.run([tmp + "/c", "0", "1", "0", str(n)], check=True, timeout=300, stdout=subprocess.DEVNULL,
                               env=dict(os.environ, VIDAGE=tmp + "/v"))
                with open(tmp + "/v", "rb") as f:
                    brut = f.read()
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            o = [0]

            def lire(genre, m):
                x = np.frombuffer(brut, genre, m, o[0])
                o[0] += x.nbytes
                return x
            n_t = int(lire("i4", 1)[0])
            dates, noms, cours, dedans = ["S%05d" % t for t in range(n_t)], ["V%02d" % v for v in range(VALEURS_C)], {}, {}
            for v in noms:
                c, a, b = (lire("f8", n_t).tolist() for _ in range(3))
                cours[v] = [{"date": x, "open": y, "close": z, "low": w} for x, y, z, w in zip(dates, a, c, b)]
                dedans[v] = lire("i1", n_t).tolist()
            types = dict(zip(dates, (TYPES[y] for y in lire("i4", n_t))))
            debut, juge = 300, 300 if n > 3000 else 3471
            admis = lambda v, j: bool(dedans[v][j - 1])  # noqa: E731
            marche = J.seances_du_marche(cours, noms, dates, admis, types, dates[debut], dates[-1])
            ici = marche["comptee"]
            while o[0] < len(brut):
                r, nops = lire("i4", 2).tolist()
                w, vraies = lire("f8", 6 * nops).reshape(nops, 6).tolist(), lire("f8", 2).tolist()
                if r not in gardees:
                    continue
                ops = [{"valeur": noms[int(v)], "date_signal": dates[int(t)], "date_sortie": dates[int(k)], "px": px,
                        "motif": "SIGNAL" if u else "SL"} for v, t, _, k, u, px in w]
                ordre = COMMUN.AchatAPrixFixe(5) if r == 1 else None
                g, e = J.gains_et_exposes(J.positions_de_la_version(ops, cours, noms, dates, admis, None, ordre), marche)
                _, _, n1, n2 = J.noter_a_meteo_egale(g[ici], e[ici], marche["indice"][ici], marche["types"][ici],
                                                     (np.arange(n_t) > juge)[ici])
                ecart = max(abs(n1 - vraies[0]), abs(n2 - vraies[1]))
                # le chemin entier : à l'examen, les positions du réglage encore tenues n'y comptent plus, contre2.c les garde
                k = {"periode": (dates[juge], dates[-1])}
                if juge > debut:
                    k["reglage"] = {"debut": dates[debut], "operations": [x for x in ops if x["date_signal"] < dates[juge]]}
                a = tirer(cours, types, [x for x in ops if x["date_signal"] >= dates[juge]], ordre, admis, **k)["a_meteo_egale"]
                entier = "—" if a["note"] is None else "%.3f" % abs(a["note"] - min(vraies))
                dire(ecart < (1e-5 if r == 1 else 1e-8) and (juge > debut or a["note"] is None or float(entier) < 1e-3),
                     "CONTRE durée %s, %s : %d achats, écart des deux notes %.0e ; chemin entier : écart %s" % (duree, gardees[r], nops, ecart, entier))
    finally:
        J.seances_du_marche = vraie_mesure
    return 0


# nom · texte · remplacement · épreuve · début de la SEULE ligne qui doit rougir
SABOTAGES = [
    ("division retirée", "note = float(ecarts.sum()) / ampleur", "note = float(ecarts.sum())", "MAIN", "MAIN"),
    ("division retirée", "note = float(ecarts.sum()) / ampleur", "note = float(ecarts.sum())", "COND", "COND monde"),
    ("météo du jour au lieu de la veille", "np.array([-1] + [numeros.get(types_du_jour.get(d), -1) for d in cal[:-1]])",
     "np.array([numeros.get(types_du_jour.get(d), -1) for d in cal])", "SEANCES", "SEANCES : la météo est celle de la veille"),
    ("météo du jour au lieu de la veille", "np.array([-1] + [numeros.get(types_du_jour.get(d), -1) for d in cal[:-1]])",
     "np.array([numeros.get(types_du_jour.get(d), -1) for d in cal])", "COND", "COND monde"),
    ("M sur les seules séances investies", "exposes[ici & jugee].mean()", "exposes[ici & jugee & (exposes > 0)].mean()", "MAIN", "MAIN"),
    ("M sur les seules séances investies", "exposes[ici & jugee].mean()", "exposes[ici & jugee & (exposes > 0)].mean()", "COND", "COND monde"),
    ("une seule météo", "tout[ici] = exposes[ici & jugee].mean()", "tout[ici] = exposes[jugee].mean()", "MAIN", "MAIN : "),
    ("plancher de 20 achats retiré", "len(gardees) < ACHATS_MINIMUM_A_METEO_EGALE", "len(gardees) < 1", "COMPTE", "COMPTE : 19 achats"),
    ("plancher à 21", "ACHATS_MINIMUM_A_METEO_EGALE = 20 ", "ACHATS_MINIMUM_A_METEO_EGALE = 21 ", "COMPTE", "COMPTE : "),
    ("vrai prix de vente perdu", "q * (positions[\"prix_de_vente\"] - clo[v, plein])",
     "q * ((clo[v, k] if True else 0) - clo[v, plein])", "SOMME", "SOMME : "),
    ("séance d'achat comptée entière", "(1.0 - marche[\"part_de_la_nuit\"])", "1.0", "SEANCES", "SEANCES : euros investis"),
    ("vente à l'ouverture sans sa nuit", "marche[\"part_de_la_nuit\"] * (o & (k > b))", "0.0", "SEANCES", "SEANCES : euros investis"),
    ("indice de l'ouverture à la clôture", "b[\"close\"] / a - 1.0,", "b[\"close\"] / b[\"open\"] - 1.0,", "SEANCES", "SEANCES : gain moyen"),
    ("séances d'après les achats oubliées", "max(fin_des_achats, cal[int(positions[\"vente\"].max())])", "fin_des_achats", "SEANCES",
     "SEANCES : comptées"),
    ("prix fixé pris pour l'ouverture", "if achat_a_prix_fixe is None:", "if True:", "PRIX_FIXE", "PRIX_FIXE : "),
    ("achat non permis accepté", "not admis(v, j) or", "", "COMPTE", "COMPTE : achat hors de l'indice"),
    ("l'ancien calcul de retour", "def noter_a_meteo_egale(", "def grappes_du_motif(x):\n    return x\n\n\ndef noter_a_meteo_egale(", "RETRAIT", "RETRAIT : "),
    ("prix fixé jugé comme les autres", '"" if achat_a_prix_fixe is None else PRIX_FIXE_NE_PROUVE_RIEN', '""', "PRIX_FIXE", "PRIX_FIXE : "),
    ("ce qui ne prouve rien est jugé", '    if meteo["ne_prouve_rien"]:', "    if False:", "PRIX_FIXE", "PRIX_FIXE : "),
    ("avertissement tu", "    if 2 * agites <= tous:", "    if True:", "AGITATION", "AGITATION : "),
    ("avertissement pour tous", "    if 2 * agites <= tous:", "    if False:", "AGITATION", "AGITATION : 10 achats"),
    ("verdict : p affichée sans preuve", 'return None if r else m["p"], 0, r, h', 'return m["p"], 0, r, h', "VERDICT", "VERDICT : "),
    ("écran : avertissement tu", 'list(meteo.get("avertissements") or [])', "[]", "ECRAN", "ECRAN : "),
    ("écran : raison tue", 'if c.get("etat") == "INCONNU" and c.get("raison") else []', "if False else []", "ECRAN", "ECRAN : "),
    ("un jour absent dit « pas assez d'achats »", '% len(absents) if absents else', '% len(absents) if False else', "COMPTE", "COMPTE : un jour absent se dit"),
    ("verdict : trop sévère tu", 'a_lire = list(((h or {})', 'a_lire = list(({}', "VERDICT", "VERDICT : la probabilité"),
    ("barre à 1,35", "BETA_MAXIMUM_A_METEO_EGALE = 1.06", "BETA_MAXIMUM_A_METEO_EGALE = 1.35", "BETA", "BETA"),
    ("barre à 1,10", "BETA_MAXIMUM_A_METEO_EGALE = 1.06", "BETA_MAXIMUM_A_METEO_EGALE = 1.10", "BETA", "BETA, de part"),
    ("barre à 1,15", "BETA_MAXIMUM_A_METEO_EGALE = 1.06", "BETA_MAXIMUM_A_METEO_EGALE = 1.15", "BETA", "BETA, de part"),
    ("barre à 1,03", "BETA_MAXIMUM_A_METEO_EGALE = 1.06", "BETA_MAXIMUM_A_METEO_EGALE = 1.03", "BETA", "BETA"),
    ("marché haussier non regardé seul", "if sum(en_hausse) >= ACHATS_MINIMUM_A_METEO_EGALE:", "if False:", "BETA", "BETA : vives dans"),
    ("actions remuantes jugées", 'fiche[case] > BETA_MAXIMUM_A_METEO_EGALE:', 'False:', "BETA", "BETA"),
    ("bêta lu le jour de l'achat", 'positions["valeur"], positions["achat"] - 1', 'positions["valeur"], positions["achat"]', "BETA", "BETA "),
    ("la plus forte des deux notes", "retenue = min(notes)", "retenue = max(notes)", "MAIN", "MAIN : "),
    ("la séance du jour comptée dans le passé", "avant / np.maximum(np.arange(len(e)), 1)", "np.cumsum(e) / (np.arange(len(e)) + 1.0)", "MAIN",
     "MAIN"),
    ("la séance du jour comptée dans le passé", "avant / np.maximum(np.arange(len(e)), 1)", "np.cumsum(e) / (np.arange(len(e)) + 1.0)", "CONTRE",
     "CONTRE durée"),
    ("repartir de zéro à l'examen", "exposes = np.where(jugee, exposes, avant)", "ici = ici & jugee", "MAIN", "MAIN examen : note 2"),
    ("les gains du réglage entrent dans la note", "ecarts = (gains - retrait)[jugee]", "ecarts = gains - retrait", "MAIN", "MAIN examen : note"),
    ("météo datée après coup acceptée", "if du_jour_meme is not True:\n        raise ValueError(\"à météo",
     "if False:\n        raise ValueError(\"à météo", "METEO", "METEO : une météo datée après coup"),
    ("jour non compté accepté", "if (exposes[~ici] != 0).any() or (gains[~ici] != 0).any():", "if False:", "BORDS", "BORDS : position tenue un jour non compté"),
    ("échéance à l'ouverture jamais vue", "ouvre = o[\"px\"] == b[\"open\"] and o[\"px\"] != b[\"close\"]", "ouvre = False", "BORDS",
     "BORDS : vente HORIZON"),
    ("saut d'ouverture oublié", "(\"SIGNAL\", \"SL_GAP\", \"TP_GAP\")", "(\"SIGNAL\",)", "BORDS", "BORDS : vente "),
    ("achat mal chiffré : erreur après le regard", "except (ValueError, KeyError) as e:\n        fiche[\"impossible\"] = \"à météo égale, calcul",
     "except ZeroDivisionError as e:\n        fiche[\"impossible\"] = \"à météo égale, calcul", "BORDS", "BORDS : achat mal chiffré"),
    ("bande retirée comptée", "if fin_du_reglage is not None:", "if False:", "BORDS", "BORDS : bande retirée"),
    ("réglage rejoué non confronté", "    if str(r70[\"n\"]) != str(ligne[\"operations_70\"]) or ", "    if False and ", "REGLAGE", "REGLAGE : "),
    ("réglage rejoué sur tous les cours", "JV.cours_coupes_a(cours, fin), mnemo, signal, mod_pos,\n                             periode=(ligne",
     "cours, mnemo, signal, mod_pos,\n                             periode=(ligne", "REGLAGE", "REGLAGE"),
    ("historique perdu en route", "**({\"reglage\": jeu[\"reglage\"]} if mode == \"meme_type\" and jeu.get(\"reglage\") is not None else {})", "**{}",
     "REGLAGE", "REGLAGE : l'historique arrive"),
    ("examen sans historique accepté", "if part == \"30\" and isinstance(meteo, dict) and not meteo[\"historique_du_reglage\"]:", "if False:", "COMPTE",
     "COMPTE : examen sans l'historique"),
]


def _saboter(racine, avant, apres, visee):
    """Copie programmes/ (le reste en liens), remplace UNE fois `avant` dans le module qui le porte, relance. [rend: 2] [sort: non]"""
    tmp = tempfile.mkdtemp(prefix="sabot_meteo_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"), ignore=shutil.ignore_patterns("__pycache__"))
        for d in ("donnees", "gouvernance"):
            os.symlink(os.path.join(racine, d), os.path.join(tmp, d))
        chemin = None
        for nom in ("MODULE_JUGEMENT.py", "MODULE_CONTROLE_2_DU_HASARD.py", "JUGER_UNE_FICHE.py", "AFFICHER_LE_VERDICT.py", "ENCHAINER_LA_MOULINETTE.py"):      # le module qui porte le texte
            with open(os.path.join(tmp, "programmes", nom), encoding="utf-8") as f:
                if avant in f.read():
                    chemin = os.path.join(tmp, "programmes", nom)
                    break
        if chemin is None:
            return 2, ["le texte à saboter est introuvable"]
        with open(chemin, encoding="utf-8") as f:
            texte = f.read()
        if texte.count(avant) != 1:
            return 2, ["le texte à saboter figure %d fois" % texte.count(avant)]
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte.replace(avant, apres))
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--seule=" + visee], capture_output=True, text=True, timeout=300)
        return p.returncode, [x for x in p.stdout.splitlines() if x.startswith("ROUGE")] or p.stderr.splitlines()[-1:]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
