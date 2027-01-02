#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_COMPARER_LES_JUGES_AUX_BETAS_Sam_02-01-2027.py — Sam 02-01-2027 (Paris). SIMULATION UNIQUEMENT : idées FABRIQUÉES, aucun ordre réel, jamais.

LE SENS EN TÊTE — programmes/COMPARER_LES_JUGES_AUX_BETAS.py rejoue le banc des juges avec des actions de bêta différent et des mauvaises aux gains simulés. Chaque épreuve
vérifie UNE propriété, et `--saboter` fausse ce qu'elle teste et exige qu'elle rougisse.
① RÔLE — Éprouver le programme avant l'envoi sur GitHub. ② CONTEXTE D'APPEL — `python3 -B <ce fichier> <racine> <chemin de JUGER_LA_LISTE.py> [--saboter]`. ③ ENTRÉE — la racine ; le juge simple, non installé.
④ CONDITIONS D'ENTRÉE — numpy. ⑤ SORTIE — 0 tout vert (et chaque sabotage a mordu), 1 sinon, 2 usage. ⑥ TRAITEMENT — marchés réduits (900 séances) ; voir chaque épreuve. ⑦ UNITÉ — — ⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — L'ancien banc, rejoué contre ses sorties publiées, se vérifie à part : elles ne sont pas au dépôt. ⑩ EFFET — Écrit sur la sortie, et des fichiers temporaires. ⑪ TERMINAISON — Bornée.
"""
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile


def epreuves(racine, simple, faux):
    """Joue toutes les épreuves ; rend les fautes.
    ① RÔLE — Le jeu entier ② `main`, et une fois par sabotage ③ `racine` ; `simple` : chemin de JUGER_LA_LISTE.py ; `faux` : une liste vide, remplie au fur et à mesure pour rester lisible si une épreuve tombe ④ — ⑤ la même liste de textes « F… : … » [rend: 1] ⑥ voir chaque bloc ⑦ — ⑧ — ⑨ — ⑩ — ⑪ bornée. [sort: non]"""
    import COMPARER_LES_JUGES_AUX_BETAS as X
    C, B = X.C, X.B

    def exige(nom, vrai, quoi):
        """Note une faute. ① noter ② les épreuves ③ nom, condition, texte ④ — ⑤ — [rend: rien] ⑥ — ⑦ — ⑧ — ⑨ — ⑩ remplit ⑪ rend. [sort: non]"""
        if not vrai:
            faux.append("%s : %s" % (nom, quoi))
    # F1 — les bêtas viennent de la source citée, et aucun cours après le 15-10-2018 n'est lu : illisible, il ferait tomber la lecture
    with tempfile.TemporaryDirectory() as t, open(os.path.join(racine, X.COURS_DES_BETAS), encoding="utf-8") as f:
        ch = os.path.join(t, X.COURS_DES_BETAS)
        os.makedirs(os.path.dirname(ch))
        with open(ch, "w", encoding="utf-8") as o:
            for l in f:
                c = l.split(",")
                if c[1] == "date" or c[1] < "2002":
                    o.write(l)
                elif c[1] in ("2018-10-16", "2023-12-29"):
                    o.write(",".join(c[:2] + ["INTERDIT"] * 5 + c[7:]))
        try:
            lus = len(X.mesurer_les_betas(t))
        except ValueError as x:
            lus = str(x)
        propre = isinstance(lus, int) and lus > 25
        exige("F1", propre, "un cours d'examen a été lu : %r" % lus)
    # les vrais cours ne s'ouvrent que si la coupe vient d'être prouvée sur la copie : un sabotage de la date ne doit pas les lire
    exige("F1", not propre or X.mesurer_les_betas(racine) == sorted(X.BETAS), "BETAS n'est pas ce que dit sa source")
    # F2 — bêtas à 1 : le marché du banc, au quinzième chiffre ; sinon chaque action suit le marché selon son bêta
    with C.Remplacer([(B, "N_SEANCES", 900)]):
        banc, un, monde, porteur = B.fabriquer_le_monde(5, 0.0, n_valeurs=20), X.fabriquer_le_monde_aux_betas(5, 0.0, 20, [1.0] * 20), X.fabriquer_le_monde_aux_betas(5, 0.0, 20), X.fabriquer_le_monde_aux_betas(5, 0.24, 20)
    ec = C.differences(json.loads(json.dumps({k: un[k] for k in banc})), json.loads(json.dumps(banc)))[0]
    exige("F2", not ec, "à bêta 1, le marché change : %s" % ec[:2])
    r = {v: [b["close"] / b["open"] for b in monde["cours"][v]] for v in monde["cours"]}
    r1 = {v: [b["close"] / b["open"] for b in banc["cours"][v]] for v in monde["cours"]}
    m = [[(x - y) / (monde["betas"][v] - 1.0) for x, y in zip(r[v], r1[v])] for v in r if abs(monde["betas"][v] - 1.0) > 0.1]
    exige("F2", m and all(abs(a - b) < 1e-9 for s in m[1:] for a, b in zip(s, m[0])), "l'écart au banc n'est pas (bêta − 1) × le marché")
    calme = [x for x, g in zip(m[0] if m else [], banc["regimes"]) if g == 0]
    exige("F2", 0.007 < (sum(x * x for x in calme) / max(1, len(calme))) ** 0.5 < 0.009, "ce qui multiplie le bêta n'est pas la hausse du marché")
    exige("F2", all(b["low"] <= min(b["open"], b["close"]) <= max(b["open"], b["close"]) <= b["high"] for s in monde["cours"].values() for b in s), "plus haut ou plus bas impossible")
    plus = [b["close"] / b["open"] - y for v in r for b, y in zip(porteur["cours"][v], r[v])]
    exige("F2", porteur["regimes"] == monde["regimes"] and abs(sum(plus) / len(plus) - 0.24 / 252) < 1e-4, "le marché porteur n'est pas le même marché, en plus haut")
    b40 = X.betas_du_monde(3, 40)
    exige("F2", abs(sum(b40) / 40 - 1) < 1e-12 and 0.5 < min(b40) < 0.62 and 1.5 < max(b40) < 1.65 and b40 != sorted(b40), "répartition des bêtas : %r" % sorted(b40))
    # F3 — ce que choisit chaque sorte
    sig = lambda sorte, talent, **k: X.signaux_de_la_sorte(sorte, B.fabriquer_les_signaux, 630)(monde, 11, talent, **k)
    be = monde["betas"]
    hasard, rem = (sig(s, 0.0)["A"] for s in ("marche", "remuante"))
    lim = [x for g in range(8) for x in X.signaux_de_la_sorte("limite", B.fabriquer_les_signaux, 630)(monde, 100 * g, 0.0)["A"]]
    haut = set(sorted(be, key=lambda v: -be[v])[:5])
    exige("F3", {v for v, _ in rem} == haut and 0.75 < len(rem) / len(hasard) < 1.05, "remuantes : %d achats contre %d" % (len(rem), len(hasard)))
    moy = sum(be[v] for v, _ in lim) / len(lim)
    exige("F3", abs(moy - 1.05) < 0.012, "bêta moyen sous la barre : %.3f" % moy)
    sain, use = sig("faible", 0.4), sig("faible_usee", 0.4)
    avant, apres = ([{s for s in z["A"] if (s[1] > 630) == q} for z in (sain, use)] for q in (False, True))
    exige("F3", avant[0] == avant[1] and len(apres[0] & apres[1]) < 0.2 * len(apres[0]), "une bonne usée doit garder ses achats de réglage, pas ceux d'examen")
    vus = []
    X.signaux_de_la_sorte("faible_usee", lambda mo, g, th, *a, **k: vus.append(th) or sain, 630)(monde, 11, 0.4)
    exige("F3", vus == [0.4, 0.4 * 0.8], "talent à l'examen : %r" % vus)
    # F4 — des idées neuves, une seule fois chacune ; une usée partage les signaux de réglage de la même bonne
    ids = [d for w in range(252) for d in X.idees_du_monde(w)]
    vieilles = {d["graine"] for w in range(400) for d in C.idees_du_monde(w)}
    exige("F4", len({d["graine"] for d in ids}) == len(ids) == 252 * 18 and not vieilles & {d["graine"] for d in ids}, "graines")
    jeux = {(d["monde"], d["sorte"], d["copie"]): d["graine_de_jeu"] for d in ids}
    exige("F4", all(g == jeux[w, s[:-5], c] for (w, s, c), g in jeux.items() if s.endswith("_usee")), "jumelage des usées")
    # F5 — de bout en bout : deux petites tranches, puis le tableau ; hors du bloc, l'ancien banc est intact
    intact = lambda: [getattr(m, n) for m, n, _ in X.reglages_du_banc()]
    avant = intact()
    with tempfile.TemporaryDirectory() as t, C.Remplacer([(X, "N_SEANCES", 900), (C, "IDEES_PAR_MONDE", 18)]):
        chemins = []
        for k in (0, 1):
            s = io.StringIO()
            with contextlib.redirect_stdout(s):
                code = X.main([racine, "--tranche", str(k), "2", "--idees=36"]) if k == 0 else 0
            texte = s.getvalue() if k == 0 else open(chemins[0], encoding="utf-8").read().replace("tranche 0/2", "tranche 1/2").replace("TRANCHE 0/2", "TRANCHE 1/2").replace('"monde":0', '"monde":1').replace('"graine":2000000', '"graine":3000000')
            chemins.append(os.path.join(t, "S%d" % k))
            with open(chemins[-1], "w", encoding="utf-8") as o:
                o.write(texte)
            exige("F5", code == 0 and texte.count("\nIDEE ") == 18 and "MONDE {" not in texte, "tranche %d : code %r\n%s" % (k, code, texte[:300]))
        exige("F5", all(a is b or a == b for a, b in zip(avant, intact())), "l'ancien banc n'est pas remis en état")
        idees = C.lire(chemins[:1])[0]
        d = {(e["sorte"], e["copie"]): e for e in idees}
        exige("F5", all(v["p_meteo30"] is None for e in idees if e["sorte"] == "remuante" for v in e["V"]) and any(v["p_meteo30"] is not None for v in d["marche", 0]["V"]), "la barre du bêta ne répond pas aux remuantes")
        exige("F5", len({v["sharpe30"] for e in idees if e["sorte"] == "marche" for v in e["V"]}) > 40 and max(v["sharpe30"] for e in idees for v in e["V"]) < 1.0, "le gain des mauvaises n'est pas simulé")
        exige("F5", len(idees[0]["groupe"]) == 16 and None not in idees[0]["groupe"], "N ne se compte pas sur toutes les versions")
        for args, attendu, mot in ((chemins, 0, "5. UN SEUL MARCHÉ"), (chemins[:1], 1, "REFUSÉE")):
            s = io.StringIO()
            with contextlib.redirect_stdout(s):
                code = X.main([racine, "--comparer"] + args + ["--juge-simple=" + simple, "--tirages=2"])
            exige("F5", code == attendu and mot in s.getvalue(), "tableau : code %r, %s" % (code, s.getvalue()[-200:]))
    # F6 — les juges : les deux seuils du contrôle B, la part par liste, et N mesuré qui change le juge actuel
    spec = importlib.util.spec_from_file_location("E_JUGES", os.path.join(racine, "tests", "EPREUVES_DE_COMPARER_LES_JUGES_Sam_02-01-2027.py"))
    E = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(E)
    spec = importlib.util.spec_from_file_location("JUGER_LA_LISTE", simple)
    L = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(L)
    R = C.Regles(racine)
    juges = X.les_juges(R, L)
    idee = lambda **v: dict(E.idee_inventee(C, "faible", vrai=300, **v), part_de_k=0.3)
    oui = lambda e: [bool(ex(e)) and dec([ex(e)])[0] for ex, dec in juges.values()]
    exige("F6", oui(idee(p_meteo30=0.03))[2:] == [True, False, False] and oui(idee(p_meteo30=0.02))[2:] == [True] * 3, "seuil du contrôle B : %r" % oui(idee(p_meteo30=0.03)))
    liste = lambda la: [juges[j][1]([juges[j][0](dict(x, graine=i)) for i, x in enumerate(la)]) for j in list(juges)[2:]]
    autres = lambda p, n: [idee(p_meteo30=p, p_gain30=p, gain70=1e5 * 2 ** i) for i in range(n)]
    dix = liste([idee(p_meteo30=0.008, p_gain30=0.008)] + autres(0.9, 9))
    exige("F6", [x[0] for x in dix] == [True, True, False], "première barre d'une liste de 10 : %r" % dix)
    moyenne = idee(p_meteo30=0.02, p_gain30=0.02, gain70=7e7)
    quatre = [liste([moyenne] + t + autres(0.9, 5))[2][0] for t in (autres(0.0001, 4), autres(0.0001, 1) * 4)]
    exige("F6", quatre == [True, False], "quatre très bonnes différentes, puis quatre copies d'une seule : %r" % quatre)
    seize = idee(sharpe30=0.06, p70=0.0001, p_meteo30=0.0001)
    exige("F6", oui(seize)[:2] == [True, True] and oui(dict(seize, groupe=list(range(16))))[:2] == [False, False], "N mesuré : %r" % oui(seize))
    exige("F6", oui(idee(p70=0.01, p_meteo30=0.0001))[:2] == [True, False], "tri à 1 ÷ 450")
    return faux


def sabotages(X, racine):
    """Rend les sabotages : (nom, objet, attribut, remplaçant, épreuve qui doit rougir).
    ① RÔLE — Prouver que les épreuves mordent ② `main` ③ `X` : le programme ; `racine` ④ — ⑤ une liste [rend: 1] ⑥ — ⑦ — ⑧ R-731 ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    monde, sorte, idees, juges, regl = X.fabriquer_le_monde_aux_betas, X.signaux_de_la_sorte, X.idees_du_monde, X.les_juges, X.reglages_du_banc
    return [("S1 cours d'examen lus", X, "FIN_DU_REGLAGE", "2024-01-01", "F1"),
            ("S2 tous les bêtas à 1", X, "fabriquer_le_monde_aux_betas", lambda g, d, n, b=None: monde(g, d, n, [1.0] * n), "F2"),
            ("S3 bêtas tirés au hasard", X, "betas_du_monde", lambda g, n: [0.5 + i / n for i in range(n)], "F2"),
            ("S4 remuantes sans choix", X, "signaux_de_la_sorte", lambda s, f, fr: f if s == "remuante" else sorte(s, f, fr), "F3"),
            ("S5 limite trop haute", X, "BETA_A_LA_LIMITE", 1.20, "F3"),
            ("S6 talent non usé", X, "TALENT_RESTANT", 1.0, "F3"),
            ("S7 graines de l'ancien banc", X, "GRAINE_DES_BETAS", X.C.GRAINE_NEUVE, "F4"),
            ("S8 barre du bêta levée", X.B._charger(racine)["J"], "BETA_MAXIMUM_A_METEO_EGALE", 9.0, "F5"),
            ("S9 juge simple à un seul seuil", X, "les_juges", lambda R, L: {j: (x if i != 3 else list(juges(R, L).values())[2]) for i, (j, x) in enumerate(juges(R, L).items())}, "F6"),
            ("S10 N supposé à 1", X.C, "n_actuel", lambda e: 1, "F6")]


def main(argv):
    """Joue, et sabote si demandé. ① RÔLE — Point d'entrée ② ligne de commande ③ `argv` ④ — ⑤ le code [rend: 1] ⑥ épreuves ; puis chaque sabotage, qui doit faire rougir l'épreuve nommée ⑦ — ⑧ — ⑨ — ⑩ écrit ⑪ rend. [sort: non]"""
    if len(argv) < 2 or not os.path.isfile(argv[1]) or set(argv[2:]) - {"--saboter"}:
        print("usage : <racine> <chemin de JUGER_LA_LISTE.py> [--saboter]")
        return 2
    racine, simple = os.path.abspath(argv[0]), os.path.abspath(argv[1])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import COMPARER_LES_JUGES_AUX_BETAS as X
    faux = epreuves(racine, simple, [])
    print("\n".join("ROUGE " + x for x in faux) or "VERT  F1 à F6", flush=True)
    rate = 0
    for nom, objet, attribut, autre, attendue in (sabotages(X, racine) if "--saboter" in argv else ()):
        with X.C.Remplacer([(objet, attribut, autre)]):
            f = []
            try:
                epreuves(racine, simple, f)
            except Exception as x:   # noqa: BLE001 — une épreuve qui tombe n'est pas une épreuve qui rougit
                f += ["TOMBÉE : %s: %s" % (type(x).__name__, x)]
        ok = any(x.startswith(attendue + " ") for x in f)
        rate += not ok
        print("%s %s — %s" % ("mord " if ok else "RATE ", nom, [x[:160] for x in f[:2]]), flush=True)
    return 1 if faux or rate else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
