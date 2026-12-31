#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU JEU ACCÉLÉRÉ — Mer 30-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE — Pour jouer une version plus vite, les programmes RETIENNENT des réponses déjà calculées (une date vérifiée,
les frais d'un jour, la taxe d'une action, un RSI, une revente au hasard) au lieu de les recalculer. Le danger d'une
mémoire : servir la réponse d'une AUTRE question. Cette épreuve pose chaque question deux fois, mémoire pleine puis
mémoire vide, et change ce dont la réponse dépend pour voir si la mémoire suit. Cours FICTIFS, tirés au hasard à graine
fixe : aucune stratégie réelle n'est jouée.

USAGE : python3 -B tests/EPREUVES_DU_JEU_ACCELERE_Mer_30-12-2026.py <racine> [--saboter] [--contre=<racine d'avant>]
CODE : 0 tout est vert (et, avec --saboter, chaque sabotage fait rougir le cas visé) ; 1 sinon ; 2 contrôle impossible (R-734).

① RÔLE — Prouver que l'accélération du 30-12-2026 ne change aucun chiffre, par des cas qui savent rougir (R-731).
② CONTEXTE D'APPEL — À la main avant livraison ; la certification de nuit.
③ ENTRÉE — argv : la racine ; --saboter ; --contre : une copie du dépôt d'avant, dont les chiffres doivent être les mêmes.
④ CONDITIONS D'ENTRÉE — programmes/ et donnees/ (barème, taxe, dividendes, composition) sous la racine.
⑤ SORTIE — UNE valeur, le code ; une ligne par cas et par sabotage. [rend: 1]
⑥ TRAITEMENT — Un programme fils par racine (deux racines dans un même Python partageraient leurs modules) calcule les cas
  et rend un texte JSON ; le père compare. Un sabotage = une copie de programmes/ où UN texte est remplacé.
⑦ UNITÉ — Euros ; séances ; fractions.
⑧ POURQUOI — L'essai du 30-12-2026 gardait la taxe dans une mémoire à part : après un changement de liste, il rendait
  l'ancienne réponse (cas C1). Mesuré par le relecteur du même jour.
⑨ CE QUI CLOCHE — Les cours fictifs évitent 2000-2023 (regard unique) : la taxe à 0,2 % et l'impôt de bourse de 2002 à 2007
  ne sont éprouvés que par C2 (frais seuls). C8 appelle la fonction de la moulinette qui revend au hasard, pas son `main` : les
  versions entières ont été comparées à part, fichier à fichier (30-12-2026). Un cours modifié SUR PLACE n'est pas vu.
⑩ EFFET — Écrit et efface un dossier temporaire ; rien dans la racine.
⑪ TERMINAISON — Rend la main : fils bornés à 280 s. [sort: oui — code de sortie]
"""
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile

# (nom, fichier, texte d'origine, texte saboté, cas qui doit rougir)
SABOTAGES = [
    ("la mémoire ne suit pas la table", "MODULE_POSITIONS.py", "garde is None or garde[0] is not source", "garde is None", "C1"),
    ("les frais ne suivent pas le barème", "MODULE_POSITIONS.py", '_memoire_liee("lignes du jour", toutes)', '_memoire_liee("lignes du jour", None)', "C1"),
    ("les dividendes ne suivent pas leur table", "MODULE_POSITIONS.py", '_memoire_liee("dividendes par valeur", _CACHE["dividendes"])',
     '_memoire_liee("dividendes par valeur", None)', "C1"),
    ("la taxe oublie l'année", "MODULE_POSITIONS.py", "(type(valeur), valeur, annee)", "(type(valeur), valeur)", "C2"),
    ("la taxe oublie l'action", "MODULE_POSITIONS.py", "(type(valeur), valeur, annee)", "(annee,)", "C2"),
    ("les frais oublient le jour", "MODULE_POSITIONS.py", "(nom, instrument, sens, date)\n", "(nom, instrument, sens)\n", "C2"),
    ("les frais oublient le sens", "MODULE_POSITIONS.py", "(nom, instrument, sens, date)\n", "(nom, instrument, date)\n", "C2"),
    ("une date refusée est retenue", "MODULE_POSITIONS.py", "    import datetime, re\n    if not isinstance(date, str) or",
     "    import datetime, re\n    _DATES_VERIFIEES.add(date)\n    if not isinstance(date, str) or", "C3"),
    ("les paires s'arrêtent trop tôt", "MODULE_JUGEMENT.py", "if lues[i][1] < lues[j][0]:", "if lues[i][1] <= lues[j][0]:", "C4"),
    ("la revente oublie la durée", "MODULE_CONTROLE_2_DU_HASARD.py", "question = (v, j, d)", "question = (v, j)", "C5"),
    ("la revente oublie le prix fixé", "MODULE_CONTROLE_2_DU_HASARD.py", "setdefault((achat, mod_pos.BAREME_DES_VERDICTS), {})", "setdefault((None, mod_pos.BAREME_DES_VERDICTS), {})", "C5"),
    ("la revente accepte d'autres cours", "MODULE_CONTROLE_2_DU_HASARD.py", "if any(a is not b for a, b in zip(vu, contexte)):", "if False:", "C5"),
    ("la revente accepte une autre lecture ou un autre reçu", "MODULE_CONTROLE_2_DU_HASARD.py", "contexte = (juge, cours, mod_pos, lecture, recu) +", "contexte = (juge, cours, mod_pos) +", "C5"),
    ("la revente accepte un autre module des positions", "MODULE_CONTROLE_2_DU_HASARD.py", "contexte = (juge, cours, mod_pos, lecture, recu) +", "contexte = (juge, cours, lecture, recu) +", "C5"),
    ("la revente accepte d'autres tables", "MODULE_CONTROLE_2_DU_HASARD.py", " + mod_pos.tables_du_gain()", "", "C5"),
    ("la revente oublie le barème des verdicts", "MODULE_CONTROLE_2_DU_HASARD.py", "setdefault((achat, mod_pos.BAREME_DES_VERDICTS), {})", "setdefault(achat, {})", "C5"),
    ("la mémoire des reventes n'a plus de borne", "MODULE_CONTROLE_2_DU_HASARD.py", "if len(gains) >= REVENTES_RETENUES_AU_PLUS:", "if False:", "C5"),
    ("la moulinette ne transmet pas le prix fixé", "JOUER_LES_VERSIONS.py", 'achat=getattr(entree, "achat_a_prix_fixe", None),', "achat=None,", "C8"),
    ("la moulinette ne partage pas la mémoire", "JOUER_LES_VERSIONS.py", "memoire=memoire_des_reventes)", "memoire=None)", "C8"),
    ("le dividende du jour d'achat est compté", "MODULE_POSITIONS.py", "bisect.bisect_right(dates, date_d_achat)",
     "bisect.bisect_left(dates, date_d_achat)", "C6"),
    ("le RSI lit la veille", "MODULE_POSITIONS.py", "return calcul(list(clotures), 2)[-1]", "return calcul(list(clotures), 2)[-2]", "C7"),
]


def calculer(racine):
    """Calcule les cas dans une racine et rend {cas : [vert, détail, chiffres]}.

    ① RÔLE — Le programme fils. ② CONTEXTE D'APPEL — `passer`, par sous-processus. ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — Celles du fichier. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1]
    ⑥ TRAITEMENT — Chaque cas compare une réponse à mémoire pleine à la même, mémoire vide ; `chiffres` est l'empreinte des
    réponses à mémoire pleine, pour --contre (une racine d'avant n'a pas les mémoires : ses cas C5 à contexte sont sautés).
    ⑦ UNITÉ — Euros. ⑧ POURQUOI — Voir ⑧ du fichier. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit la racine. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import datetime
    import inspect
    import COMMUN
    import JUGE_DES_STRATEGIES as JS
    import MODULE_CONTROLE_2_DU_HASARD as C2
    import MODULE_JUGEMENT as MJ
    P = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos")
    neuf = hasattr(P, "_memoire_liee")
    r, rendu = random.Random(20261230), {}

    def vider():
        P._CACHE.clear()
        getattr(P, "_DATES_VERIFIEES", set()).clear()
        if hasattr(P, "_dernier_rsi_2"):
            P._dernier_rsi_2.cache_clear()

    def dire(cas, vert, detail, chiffres=None):
        rendu[cas] = [bool(vert), detail, hashlib.sha256(repr(chiffres).encode()).hexdigest()[:16] if chiffres is not None else ""]

    def essayer(f, *a, **k):
        try:
            return f(*a, **k)
        except (ValueError, LookupError) as e:
            return "%s: %s" % (type(e).__name__, e)

    # C1 : la liste de la taxe change en cours de route (ce que font trois épreuves du dépôt)
    cle = ("tableau", "VALEURS_TTF.csv")
    P.valeur_taxee("BN", "2025-06-02")
    vraie = P._CACHE[cle]
    avant = P.valeur_taxee("BN", "2025-06-02")
    P._CACHE[cle] = [dict(l, assujettie="NON", taxee_jusqu_au="") if l["mnemonique"] == "BN" else l for l in vraie]
    change = P.valeur_taxee("BN", "2025-06-02")
    P._CACHE[cle] = [l for l in vraie if l["mnemonique"] != "BN"]
    retiree = essayer(P.valeur_taxee, "BN", "2025-06-02")
    P._CACHE[cle] = vraie
    # et le barème, et les dividendes, REMPLACÉS eux aussi
    b, dv = ("tableau", "BAREME_FRAIS.csv"), "dividendes"
    f0, d0 = P.cout_d_un_ordre("BN", "2025-06-02", "vente", 1e5)["courtage"], len(P.dividendes_de_la_position("BN", "2010-01-04")["detachements"])
    vb, vd = P._CACHE[b], P._CACHE[dv]
    P._CACHE[b] = [dict(l, taux_fraction="0.003") if l["taux_fraction"] == "0.0015" and l["nature"] == "courtage" else l for l in vb]
    P._CACHE[dv] = ({k: v[-1:] for k, v in vd[0].items()}, vd[1])
    f1, d1 = P.cout_d_un_ordre("BN", "2025-06-02", "vente", 1e5)["courtage"], len(P.dividendes_de_la_position("BN", "2010-01-04")["detachements"])
    P._CACHE[b], P._CACHE[dv] = vb, vd
    dire("C1", (f0, f1) == (150.0, 300.0) and d0 > 1 and d1 <= 1 and (avant, change, P.valeur_taxee("BN", "2025-06-02")) == (True, False, True) and "FraisNonChiffrables" in str(retiree),
         "taxe de Danone : %s ; liste changée : %s ; action retirée : %s ; courtage %s puis %s ; dividendes %d puis %d"
         % (avant, change, str(retiree)[:19], f0, f1, d0, d1))

    # C2 : 6 000 ordres, toutes périodes, mémoire pleine contre mémoire vide
    vider()
    actions = sorted({l["mnemonique"] for l in P._lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF")}) + ["INCONNUE"]
    jours = [(datetime.date(1995, 1, 2) + datetime.timedelta(days=i)).isoformat() for i in range(0, 11600, 3)]
    ordres = [(r.choice(actions), r.choice(jours), r.choice(["achat", "vente"]), round(10 ** r.uniform(2, 5.6), 2),
               r.choice([None, None, "HIST_FORFAIT_300", "HIST_COURTAGE_SANS_TTF", "ABSENT"]), r.choice(["action"] * 4 + ["etf"]))
              for _ in range(6000)]
    ordres += [("UG", d, "achat", 1e5, None, "action") for d in ("2021-01-20", "2021-01-15", "2021-01-16", "2021-01-04")]
    pleine = [essayer(P.cout_d_un_ordre, *o) for o in ordres * 2][len(ordres):]
    ecarts = 0
    for o, p in list(zip(ordres, pleine))[::5] + list(zip(ordres, pleine))[-4:]:
        # seules les mémoires neuves sont vidées : relire les fichiers à chaque ordre prendrait des minutes
        for k in ("lignes du jour", "lignes de la taxe", "dividendes par valeur"):
            P._CACHE.pop(k, None)
        ecarts += repr(essayer(P.cout_d_un_ordre, *o)) != repr(p)
    ug = [p["taxe"] > 0 for p in pleine[-4:]]
    dire("C2", not ecarts and ug == [False, True, False, True], "%d ordres, %d écarts ; Peugeot 2021 taxée : %s" % (len(ordres), ecarts, ug), pleine)

    # C3 : une date refusée l'est toujours, même demandée deux fois
    fausses = ["2025-13-45", "2025-02-30", "25-01-01", "", None, 20250101]
    refus = [str(essayer(P._date_du_calendrier, d, "essai")).startswith("ValueError") for d in fausses for _ in (0, 1)]
    dire("C3", all(refus) and P._date_du_calendrier("2024-02-29") == "2024-02-29", "%d refus sur %d" % (sum(refus), len(refus)))

    # C4 : les paires d'achats ouverts ensemble, contre l'essai de toutes les paires
    faux, tout = 0, []
    for _ in range(60):
        n = r.randint(2, 90)
        ops = []
        for _k in range(n):
            a = datetime.date(2024, 1, 1) + datetime.timedelta(days=r.randint(0, 120))
            ops.append({"valeur": "X", "date_entree": a.isoformat(), "net": round(r.uniform(-900, 900), 2),
                        "date_sortie": (a + datetime.timedelta(days=r.choice([0, 0, 1, 5, 20]))).isoformat()})
        res, tirage = MJ.compte_des_observations_independantes(ops)
        l = sorted((o["date_entree"], o["date_sortie"], o["net"]) for o in ops)
        toutes = [(i, j) for i in range(n) for j in range(i + 1, n) if not (l[i][1] < l[j][0] or l[j][1] < l[i][0])]
        faux += (tirage[1] if tirage else []) != toutes or res["paires_qui_se_chevauchent"] != len(toutes)
        tout.append(res)
    dire("C4", not faux, "60 listes, %d fausse(s)" % faux, tout)

    # LE MONDE FICTIF : trois actions, cours au hasard, des séances manquantes, deux périodes hors de la fenêtre 2000-2023
    def monde(graine):
        s, cours, cal = random.Random(graine), {}, []
        for debut, fin in ((datetime.date(1996, 1, 1), datetime.date(1997, 6, 30)), (datetime.date(2024, 1, 1), datetime.date(2025, 9, 30))):
            d = debut
            while d <= fin:
                if d.weekday() < 5:
                    cal.append(d.isoformat())
                d += datetime.timedelta(days=1)
        for periode, v in (("1", "DANONE"), ("2", "DANONE"), ("2", "AIRBUS"), ("2", "BUREAU_VERITAS")):
            p, serie = 50.0, []
            for d in cal:
                if (d < "2000") != (periode == "1") or s.random() < 0.03:
                    continue
                o = p * (1 + s.gauss(0, 0.012)); c = o * (1 + s.gauss(0, 0.018))
                serie.append({"date": d, "open": round(o, 3), "close": round(c, 3), "volume": 1000.0,
                              "high": round(max(o, c) * (1 + abs(s.gauss(0, 0.006))), 3), "low": round(min(o, c) * (1 - abs(s.gauss(0, 0.006))), 3)})
                p = c
            cours[v + periode] = serie
        return cours, cal
    cours, cal = monde(7)
    nom = lambda v: v[:-1]
    joue = lambda v, j, tp, sl, h, achat=None: essayer(JS.jouer_une_entree, nom(v), cours[v], j, tp, sl, h, P, None, None, None, cal,
                                                      **({} if achat is None else {"achat": achat}))
    ventes = [COMMUN.VenteSurSignal(5), COMMUN.VenteSurSignal(10, "sous la moyenne"), COMMUN.VenteSurSignal(7, "plus haut"),
              COMMUN.VenteSurSignal(65, "RSI 2"), COMMUN.VenteSurSignal(75, "RSI 2")]

    # C5 : la revente au hasard, avec et sans mémoire partagée ; prix fixé à part ; autres cours refusés
    cle_v = {nom(v): cours[v] for v in cours if v != "DANONE1"}
    lecture, prix = None, COMMUN.AchatAPrixFixe(1.0)
    questions = [(v, r.randint(80, 300), r.choice([0, 1, 2, 5, 20])) for v in cle_v for _ in range(60)]
    questions += [(v, len(cle_v[v]) - k, d) for v in cle_v for k in (1, 2, 4) for d in (1, 5)]      # la fin des cours
    seules = {a: [essayer(C2.mecanique_de_la_revente(JS, cle_v, P, lecture, None, a), *q) for q in questions] for a in (None, prix)}
    lire = lambda o: o if o is None or isinstance(o, str) else o["net"]
    if "memoire" in inspect.signature(C2.mecanique_de_la_revente).parameters:
        m, ecarts = {}, 0
        for tour in (0, 1):
            for a in (None, prix):
                f = C2.mecanique_de_la_revente(JS, cle_v, P, lecture, None, a, memoire=m)
                ecarts += sum(repr(lire(essayer(f, *q))) != repr(lire(s)) for q, s in zip(questions, seules[a]))
        # tout ce que lit une revente, changé un par un : la mémoire doit refuser
        P2 = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos2")
        ok = lambda *a: str(essayer(C2.mecanique_de_la_revente, *a, None, memoire=m)).startswith("ValueError")
        refus = {"cours": ok(JS, dict(cle_v), P, None, None), "lecture": ok(JS, cle_v, P, {}, None), "reçu": ok(JS, cle_v, P, None, "r")}
        P2._CACHE.update(P._CACHE)      # les mêmes tables : seul le module change
        refus["module"] = ok(JS, cle_v, P2, None, None)
        for t in ("BAREME_FRAIS.csv", "VALEURS_TTF.csv", "TABLE_DES_DIVIDENDES.csv"):
            garde = P._CACHE[("tableau", t)]
            P._CACHE[("tableau", t)] = list(garde); refus[t] = ok(JS, cle_v, P, None, None); P._CACHE[("tableau", t)] = garde
        # un autre barème des verdicts : de nouveaux gains, ceux d'un calcul sans mémoire
        ancien, P.BAREME_DES_VERDICTS = P.BAREME_DES_VERDICTS, "HIST_FORFAIT_300"
        f, g = (C2.mecanique_de_la_revente(JS, cle_v, P, None, None, None, **k) for k in ({"memoire": m}, {}))
        ecarts += sum(repr(lire(essayer(f, *q))) != repr(lire(essayer(g, *q))) for q in questions)
        P.BAREME_DES_VERDICTS = ancien
        # la borne : la mémoire se vide, les gains restent
        borne, C2.REVENTES_RETENUES_AU_PLUS, m2 = C2.REVENTES_RETENUES_AU_PLUS, 7, {}
        f = C2.mecanique_de_la_revente(JS, cle_v, P, None, None, None, memoire=m2)
        ecarts += sum(repr(lire(essayer(f, *q))) != repr(lire(x)) for q, x in zip(questions, seules[None]))
        plein = max(len(x) for x in m2.values() if isinstance(x, dict)); C2.REVENTES_RETENUES_AU_PLUS = borne
        dire("C5", not ecarts and all(refus.values()) and plein <= 7, "%d reventes × 6, %d écarts ; borne 7 : %d ; acceptés à tort : %s"
             % (len(questions), ecarts, plein, [k for k, x in refus.items() if not x] or "aucun"),
             [[lire(o) for o in seules[a]] for a in seules])
    else:
        dire("C5", True, "racine d'avant : sans mémoire", [[lire(o) for o in seules[a]] for a in seules])

    # C6 : le dividende détaché le jour de l'achat n'est pas reçu ; la liste rendue peut être changée sans salir la mémoire
    vider()
    P.dividendes_de_la_position("BN", "2024-01-02")
    lignes = P._CACHE["dividendes"][0]["BN"]
    d0 = [l["date_detachement"] for l in lignes if l["rendement"].strip()][-1]
    un = P.dividendes_de_la_position("BN", d0)
    veille = (datetime.date.fromisoformat(d0) - datetime.timedelta(days=1)).isoformat()
    deux = P.dividendes_de_la_position("BN", veille); garde = json.dumps(deux); deux["detachements"].clear()
    dire("C6", all(x["date"] > d0 for x in un["detachements"]) and json.dumps(P.dividendes_de_la_position("BN", veille)) == garde
         and d0 in garde, "détachement du %s" % d0, [P.dividendes_de_la_position(v, "2010-01-04") for v in ("BN", "DANONE", "BUREAU_VERITAS")])

    # C7 : toutes les façons de vendre, mémoire pleine contre mémoire vide ; RSI contre le module d'achat
    import MODULE_SIGNAL_RSI2_CONNORS as R
    cas = []
    for v in cours:
        for tp in [0.04, COMMUN.OBJECTIF_AUCUN] + ventes:
            for sl in (0.025, 0.10, COMMUN.STOP_AUCUN):
                for h in (0, 1, 5, 20, COMMUN.HORIZON_AUCUNE):
                    j = r.randint(75, len(cours[v]) - 1)
                    cas.append((v, j, tp, sl, h))
        cas += [(v, r.randint(75, len(cours[v]) - 1), t, COMMUN.STOP_AUCUN, h, prix) for t in ventes + [COMMUN.OBJECTIF_AUCUN] for h in (5, 20)]
    for c in cas:
        joue(*c)
    pleine = [repr(joue(*c)) for c in cas]
    ecarts = 0
    for c, p in zip(cas, pleine):
        if neuf:
            for k in ("lignes du jour", "lignes de la taxe", "dividendes par valeur"):
                P._CACHE.pop(k, None)
            P._DATES_VERIFIEES.clear(); P._dernier_rsi_2.cache_clear()
        ecarts += repr(joue(*c)) != p
    faux = 0
    for v in cours:
        rsi = R.rsi_wilder([b["close"] for b in cours[v]], 2)
        for k in range(70, len(cours[v])):
            for s in (65, 75):
                faux += P._rsi_2_au_dessus(cours[v], k, s) != (rsi[k] is not None and rsi[k] > s + 1e-9)
    achats = sum(p.startswith("{") for p in pleine)
    dire("C7", not ecarts and not faux and achats > 300, "%d achats joués sur %d, %d écarts ; RSI : %d faux" % (achats, len(cas), ecarts, faux), pleine)

    # C8 : QUATRE VERSIONS À LA SUITE dans la même mémoire, comme la moulinette : tous les jours ; les seuls jours « calmes »
    # (ce que fait « quand jouer » : il choisit les achats, rien d'autre) ; prix fixé ; tous les jours, durée courte. Une
    # action est ABSORBÉE en route : ses cours s'arrêtent, comme sur les vraies séries.
    import types
    import CONTRATS_DES_FICHIERS as K
    import JOUER_LES_VERSIONS as JV
    dates = [d for d in cal if d >= "2024"]
    monde8 = {v: (s if v != "AIRBUS" else [b for b in s if b["date"] < "2024-09-02"]) for v, s in cle_v.items()}
    fr = MJ.frontiere_de_la_fiche({}, dates, None)
    derniere = dates[dates.index(fr) - 30]
    coupes = {v: [b for b in s if b["date"] <= derniere] for v, s in monde8.items()}
    periode, m, tirage, sorties, vus = (dates[0], dates[dates.index(fr) - 60]), {}, {}, [], []
    espion = types.SimpleNamespace(**{n: getattr(C2, n) for n in dir(C2) if not n.startswith("__")})
    espion.mecanique_de_la_revente = lambda *a, **k: vus.append((k.get("achat"), k.get("memoire"))) or C2.mecanique_de_la_revente(*a, **k)
    accepte = "memoire_des_reventes" in inspect.signature(JV.origine_du_gain_70).parameters
    absorbees = 0
    for tous, achat, h in ((True, None, 10), (False, None, 10), (True, prix, 5), (True, None, 3)):
        ops, tp, sl = [], COMMUN.OBJECTIF_AUCUN if achat else 0.04, COMMUN.STOP_AUCUN if achat else 0.03
        for v in coupes:
            for j in range(2, len(coupes[v]), 3):
                if tous or int(coupes[v][j - 1]["date"][8:]) % 2:
                    o = JS.jouer_une_entree(v, coupes[v], j, tp, sl, h, P, None, None, None, dates, **({"achat": achat} if achat else {}))
                    if o is not None:
                        ops.append(dict(o, valeur=v, date_signal=coupes[v][j - 1]["date"]))
        absorbees += sum(o["valeur"] == "AIRBUS" and o["date_sortie"] == coupes["AIRBUS"][-1]["date"] for o in ops)
        e, a = C2.mecanique_du_tirage(JS, coupes, tp, sl, h, P, None, None, None, tirage, seances=dates, achat=achat)
        args = (JS, ops, set(dates), h, fr, periode, coupes, sorted(coupes), (tp, sl), P, e, a, None, None, K)
        sans = JV.origine_du_gain_70(MJ, C2, *args)
        avec = JV.origine_du_gain_70(MJ, espion, *args, memoire_des_reventes=m) if accepte else sans
        sorties.append((sans, avec))
    pareils = all(repr(x) == repr(y) for x, y in sorties)
    transmis = not accepte or ([x[0] for x in vus] == [None, None, prix, None] and all(x[1] is m for x in vus))
    differents = len({repr(x[0]) for x in sorties}) == 4
    dire("C8", pareils and transmis and differents and absorbees, "4 versions : mêmes cases avec et sans mémoire %s ; prix et mémoire transmis %s ; "
         "versions distinctes %s ; %d ventes à la fin d'une action absorbée" % (pareils, transmis, differents, absorbees), [x[0] for x in sorties])
    return rendu


def passer(racine):
    """Lance le fils sur une racine et rend ses cas. ① RÔLE — Isoler les modules d'une racine. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le dictionnaire, ou le texte de l'échec. [rend: 1]
    ⑥ TRAITEMENT — sous-processus, dernière ligne lue en JSON. ⑦ UNITÉ — — ⑧ POURQUOI — Voir ⑥ du fichier. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — 280 s au plus. [sort: non]"""
    try:
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--fils", racine], capture_output=True, text=True, timeout=280)
        return json.loads(p.stdout.strip().split("\n")[-1]) if p.returncode == 0 else (p.stderr or p.stdout)[-600:]
    except (subprocess.TimeoutExpired, ValueError, IndexError) as e:
        return "%s: %s" % (type(e).__name__, e)


def main(argv):
    """Joue les cas, puis la comparaison et les sabotages demandés. ① RÔLE — Le programme père. ② CONTEXTE D'APPEL — La ligne de
    commande. ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — Voir ⑥ du
    fichier. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Affiche. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    if len(argv) == 2 and argv[0] == "--fils":
        print(json.dumps(calculer(os.path.abspath(argv[1])))); return 0
    libres = [a for a in argv if not a.startswith("--")]
    contre = [a.split("=", 1)[1] for a in argv if a.startswith("--contre=")]
    if len(libres) != 1 or any(a.startswith("--") and a != "--saboter" and not a.startswith("--contre=") for a in argv):
        print(__doc__.split("USAGE")[1].split("①")[0]); return 2
    racine, code = os.path.abspath(libres[0]), 0
    base = passer(racine)
    if isinstance(base, str):
        print("CONTRÔLE IMPOSSIBLE : %s" % base); return 2
    for c, (vert, detail, chiffres) in sorted(base.items()):
        print("  %s  %s %s %s" % ("VERT " if vert else "ROUGE", c, detail, chiffres)); code |= not vert
    for r in contre:
        vieux = passer(os.path.abspath(r))
        if isinstance(vieux, str):
            print("CONTRÔLE IMPOSSIBLE sur la racine d'avant : %s" % vieux); return 2
        for c in sorted(base):
            if base[c][2]:
                pareil = base[c][2] == vieux[c][2]; code |= not pareil
                print("  %s  %s chiffres d'avant %s, d'aujourd'hui %s" % ("VERT " if pareil else "ROUGE", c, vieux[c][2], base[c][2]))
    if "--saboter" in argv:
        for nom, f, bon, mauvais, vise in SABOTAGES:
            with tempfile.TemporaryDirectory(prefix="jeu_accelere_") as d:
                shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"), ignore=shutil.ignore_patterns("__pycache__"))
                for x in os.listdir(racine):
                    if x != "programmes":
                        os.symlink(os.path.join(racine, x), os.path.join(d, x))
                chemin = os.path.join(d, "programmes", f)
                with open(chemin, encoding="utf-8") as s:
                    texte = s.read()
                if bon not in texte:
                    print("CONTRÔLE IMPOSSIBLE : texte à saboter introuvable (%s)" % nom); return 2
                with open(chemin, "w", encoding="utf-8") as s:
                    s.write(texte.replace(bon, mauvais))
                v = passer(d)
            pris = isinstance(v, dict) and not v[vise][0]; code |= not pris
            print("  %s  sabotage « %s » → %s %s" % ("PRIS " if pris else "MUET ", nom, vise, v[vise][1] if isinstance(v, dict) else v[-150:]))
    print("CODE %d" % code)
    return int(code)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
