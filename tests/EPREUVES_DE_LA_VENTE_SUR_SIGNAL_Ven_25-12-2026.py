#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py — Ven 25-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve la vente de Connors : revendre à l'ouverture qui suit la première clôture au-dessus de la moyenne
des 5 dernières (BACKLOG A-645, A-1656 ; décision de Jean-Luc du 25-12-2026 à 14h19). Elle s'écrit « clôture > MM5 » dans la
case `tp` de la fiche. AUCUNE STRATÉGIE RÉELLE N'EST JOUÉE : les vrais cours ne servent qu'à vérifier des DATES et des PRIX
de vente ; tout gain vient de cours fabriqués.

USAGE
    python3 -B tests/EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py <racine> [--saboter]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main ; par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée.
④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv (Safran, avril 2025), le registre, VOISINAGE.csv, le témoin du golden.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage ou cible introuvable.
⑥ TRAITEMENT — pour Z0 puis chaque sabotage : une copie de `programmes/`, les données par liens physiques, les cas joués
  dans un sous-processus.
⑦ UNITÉ — euros ; séances ; fractions pour les seuils.
⑧ POURQUOI — R-731 : tout code passe des épreuves écrites à la main, avec sabotages ; R-732 : un cas au moins vient d'une
  vraie ligne (Safran).
⑨ CE QUI CLOCHE — Les liens physiques partagent l'octet avec le dépôt : rien ici n'écrit dans donnees/. La chaîne entière
  est jouée ailleurs, sur des cours fabriqués : tests/EPREUVES_D_UN_SEUL_REGLAGE_SANS_STOP_Ven_25-12-2026.py.
⑩ EFFET — dossiers temporaires, effacés.
⑪ TERMINAISON — chaque sous-processus est borné à 600 s. [sort: oui — code]
"""
import concurrent.futures
import json
import os
import shutil
import subprocess
import sys
import tempfile

MP, JU, CO = "programmes/MODULE_POSITIONS.py", "programmes/JUGE_DES_STRATEGIES.py", "programmes/COMMUN.py"
PR, DE = "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", "programmes/DECLINER_LES_STRATEGIES.py"
JV, FC = "programmes/JOUER_LES_VERSIONS.py", "programmes/FAIRE_LA_FICHE_COMPLETE.py"
C2, CT = "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "programmes/CONTRATS_DES_FICHIERS.py"
J8, JF = "programmes/JUGER_SUR_8_CRITERES.py", "programmes/JUGER_UNE_FICHE.py"
TR, DM, MT = "programmes/TRIER_LES_VARIANTES.py", "programmes/DECOUPER_LA_MOULINETTE.py", "programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py"
# nom : (fichier, texte visé, remplaçant)
SABOTAGES = {
    "S01 vendu à la clôture du signal": (MP, '"px": b["open"], "motif": "SIGNAL", "date_sortie": b["date"]', '"px": serie[k - 1]["close"], "motif": "SIGNAL", "date_sortie": serie[k - 1]["date"]'),
    "S02 vendu une séance trop tard": (MP, "_signal_de_vente(serie, k - 1, signal):", "k - 2 >= j and _signal_de_vente(serie, k - 2, signal):"),
    "S03 moyenne sans le jour": (MP, "range(k - periode + 1, k + 1)", "range(k - periode, k)"),
    "S04 égal suffit": (MP, "- somme > 1e-9 * somme", "- somme >= -1e-9 * somme"),
    "S05 en dessous au lieu d'au-dessus": (MP, 'serie[k]["close"] * periode - somme >', 'somme - serie[k]["close"] * periode >'),
    "S06 séance d'achat ignorée": (MP, "if signal is not None and k > j and", "if signal is not None and k > j + 1 and"),
    "S07 signal du dernier jour vendu": (MP, "        aucune = True\n    motif", "        pass\n    motif"),
    "S08 objectif de 4 % gardé": (MP, 'if signal is not None:\n        objectif = float("inf")\n', "if signal is not None:\n        objectif = pe * 1.04\n"),
    "S09 le stop passe avant le signal de la veille": (MP, "        if signal is not None and k > j and", "        if signal is not None and tester_seance(b, objectif, stop) is None and k > j and"),
    "S10 moyenne calculée sans assez de clôtures": (MP, "    if k + 1 < periode:\n        return False\n", ""),
    "S11 deux ventes, une clé": (CO, "(autre.regle, autre.nombre) == (self.regle, self.nombre)  # noqa: E731\n    __hash__ = lambda self: hash((\"VenteSurSignal\", self.regle, self.nombre))", "True  # noqa: E731\n    __hash__ = lambda self: 1"),
    "S12 la vente se laisse calculer": (CO, "    __int__ = __index__ = __float__ = _refuser_le_calcul_de_la_vente\n", "    __int__ = __index__ = __float__ = lambda self: 0.04\n"),
    "S13 un mot presque juste est deviné": (CO, 'r"^cl[ôo]ture\\s*>\\s*mm\\s*([0-9]{1,3})$"', 'r"^.*mm\\s*([0-9]{1,3})$"'),
    "S14 clé de mémoire sans l'objectif": (C2, "memoire.setdefault((tp, sl, h, bareme), {})", "memoire.setdefault((sl, h, bareme), {})"),
    "S15 le hasard vend autrement": (C2, "juge.jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture, bareme, recu,", "juge.jouer_une_entree(v, cours[v], j, 0.04, sl, h, mod_pos, lecture, bareme, recu,"),
    "S16 le soir accepte": (JU, "        raise ValueError(MOTIF_VENTE_SUR_SIGNAL_AU_SOIR)\n", "        fiche = dict(fiche, tp='+4.0%')\n"),
    "S17 l'empreinte ne voit pas la vente": (JU, '            return ["mot", str(valeur)]\n', '            return ["mot", "vente"]\n'),
    "S18 un point mort inventé": (JU, "pm = None if sans_stop or sans_chiffre else J.point_mort_des_operations(tp,", "pm = None if sans_stop else J.point_mort_des_operations(0.04 if sans_chiffre else tp,"),
    "S19 le voisinage bouge un objectif": (JU, "_centre = {} if sans_chiffre else", '_centre = {"tp": 4.0} if sans_chiffre else'),
    "S20 PREPARER ajoute les objectifs": (PR, '        if p == "tp" and isinstance(v, str):', "        if False:"),
    "S21 DECLINER ne lit plus la vente": (DE, "        return COMMUN.lire_vente_sur_signal(t), str(COMMUN.lire_vente_sur_signal(t))\n", "        return None\n"),
    "S22 fusion fausse acceptée": (JV, "            if ventes[0] != ventes[1]:", "            if False:"),
    "S23 la fiche complète parle d'un objectif": (FC, "    if signal:\n        deux", "    if False:\n        deux"),
    "S24 le contrat calcule un objectif": (CT, "    if isinstance(tp, _COMMUN.VenteSurSignal):", "    if False:"),
    "S25 le juge à 8 critères joue avant de refuser": (J8, '        if banc.lire_vente_sur_signal(fiche.get("tp")) is not None:', "        if False:"),
    "S26 la porte du juge refuse la vente": (JF, 'tp, sl = JS.seuil_de_la_fiche_ou_aucun(fiche, "tp"),', 'tp, sl = JS.seuil_de_la_fiche(fiche, "tp"),'),
    "S27 témoin : vendu à la moyenne 10": (MT, "_signal_de_vente(serie, k, vente)", "_signal_de_vente(serie, k, COMMUN.VenteSurSignal(10))"),
    "S28 témoin : un signal en position achète encore": (MT, "or (i < libre + date_fixe and not tous)", "or False"),
    "S29 témoin 2 : cours non décalés": (MT, "serie[min(k + 1, len(serie) - 1)]", "serie[k]"),
    "S38 témoin 2 : acheté à l'ouverture": (MT, 'open=b["close"])', 'open=b["open"])'),
    "S39 témoin 1 : le fonds paie comme une action": (MT, ' - frais})', '})'),
    "S30 p70 vide quand il n'y a qu'une version": (JV, "1.0 / n_versions if n_versions > 1", "1.0 / n_versions if n_versions > 0"),
    "S31 le repère remplace la loi": (JV, "1.0 / n_versions if n_versions > 1", "1.0 / n_versions if n_versions > 9999"),
    "S32 sans stop pris pour un défaut de l'instrument": (JV, "sans_stop = p.returncode == 1 and", "sans_stop = False and"),
    "S33 toute panne pardonnée": (JV, "            and not any(\"EN ÉCHEC (ce n'est", "            and True or not any(\"EN ÉCHEC (ce n'est"),
    "S34 une seule tranche refusée": (DM, 'if d["tranches"] < 1:', 'if d["tranches"] < 2:'),
    "S35 la fiche tait la chance": (FC, 'o += lignes_du_seul_reglage(seul) if tous["operations"] else []', "pass"),
    "S36 la fiche tait les limites d'un seul réglage": (FC, '(v["id_version"] in rangs or seul)', '(v["id_version"] in rangs)'),
    "S37 le détail parle d'un objectif": (FC, 'if COMMUN.lire_vente_sur_signal(m.get("tp")):', "if False:"),
}

CODE = r'''
import ast, contextlib, csv, glob, hashlib, io, json, random, sys
from fractions import Fraction
sys.path.insert(0, "programmes")
import COMMUN, MODULE_POSITIONS as P, JUGE_DES_STRATEGIES as B, MODULE_CONTROLE_2_DU_HASARD as C2, MODULE_JUGEMENT as MJ
import CONTRATS_DES_FICHIERS as K, JOUER_LES_VERSIONS as JV, FAIRE_LA_FICHE_COMPLETE as FC
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PR, DECLINER_LES_STRATEGIES as DE
S, A, V = COMMUN.STOP_AUCUN, COMMUN.HORIZON_AUCUNE, COMMUN.lire_vente_sur_signal
MM5 = V("clôture > MM5")
res = {}
def cas(nom):
    """Joue un cas ; une exception le rend rouge. [rend: 1] [sort: non]"""
    def deco(f):
        """Lance f et note son rendu. [rend: 1] [sort: non]"""
        try:
            ok, det = f()
        except Exception as e:
            ok, det = False, "lève %s : %s" % (type(e).__name__, e)
        res[nom] = [bool(ok), str(det)[:260]]
        return f
    return deco
def b(d, o, c=None, h=None, l=None):
    """Une séance de janvier 2026. [rend: 1] [sort: non]"""
    c = o if c is None else c
    return {"date": "2026-01-%02d" % d, "open": float(o), "high": float(h or max(o, c)), "low": float(l or min(o, c)), "close": float(c), "volume": 1000}
def vente(r):
    """Ce qu'on compare d'une vente. [rend: 1] [sort: non]"""
    return r and (r["motif"], r["date_sortie"], r["px"])
def passe(clotures, debut=1):
    """Des séances plates : ouverture = clôture. [rend: 1] [sort: non]"""
    return [b(debut + i, c) for i, c in enumerate(clotures)]
REELS = {}
for l in csv.DictReader(open("donnees/cours_maitre.csv", encoding="utf-8-sig")):
    REELS.setdefault(l["valeur"], []).append(l)
FLOTTANTS = {v: [dict(x, **{c: float(x[c]) for c in ("open", "high", "low", "close")}) for x in s] for v, s in REELS.items()}
FICHES = K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES)
FICHE = dict(FICHES["CONNORS-RSI2-SOUS5"], id="EPREUVE-SIGNAL", tp="clôture > MM5", sl="sans stop", horizon="aucune")

@cas("V01 le mot : lu exactement, jamais deviné ; aucun calcul possible")
def _():
    lus = [str(V(x)) for x in ("clôture > MM5", " Cloture>mm5 ", "MM5", "clôture <= MM5", "clôture > MM1", "+4.0%", "", None, "clôture >= MM5", "clôture > MM10")]
    leves = 0
    for f in (lambda: float(MM5), lambda: 1 + MM5, lambda: MM5 * 2, lambda: MM5 > 0, lambda: 100 / MM5):
        try:
            f()
        except TypeError:
            leves += 1
    egaux = (MM5 == V("cloture > mm5"), MM5 == V("clôture > MM10"), len({MM5, V("clôture > MM5"), V("clôture > MM3")}))
    return (lus == ["clôture > MM5"] * 2 + ["None"] * 7 + ["clôture > MM10"] and leves == 5 and egaux == (True, False, 2)), (lus, leves, egaux)

@cas("V02 Safran, avril 2025, calculé à la main : signal le 10-04, vendu le 11-04 à l'ouverture, 213,90")
def _():
    s = FLOTTANTS["SAFRAN"]
    j = [x["date"] for x in s].index("2025-04-07")
    main = [s[j]["open"], s[j + 3]["close"]] == [196.5, 212.0] and round(212.0 * 5 - (218.3 + 201.3 + 211.4 + 200.5 + 212.0), 6) == 16.5 \
        and round(200.5 * 5 - (233.2 + 218.3 + 201.3 + 211.4 + 200.5), 6) == -62.2
    r = [vente(P.vendre(s, j, {"tp": MM5, "sl": sl, "horizon": A}, "vendre")) for sl in (S, .15)]
    serre = vente(P.vendre(s, j, {"tp": MM5, "sl": .025, "horizon": A}, "vendre"))
    return main and r == [("SIGNAL", "2025-04-11", 213.9)] * 2 and serre == ("SL", "2025-04-07", 191.5875), (main, r, serre)

@cas("V03 tous les achats possibles des vrais cours : mêmes ventes qu'un second calcul en fractions exactes")
def _():
    n = signaux = 0
    faux = []
    for v, s in FLOTTANTS.items():
        ex = [Fraction(x["close"]) for x in REELS[v]]
        haut = [k >= 4 and ex[k] * 5 > sum(ex[k - 4:k + 1]) for k in range(len(s))]
        suivant = None
        attendu = [None] * len(s)
        for k in range(len(s) - 1, -1, -1):        # la première clôture au-dessus, à partir de la séance d'achat
            suivant = k if haut[k] else suivant
            attendu[k] = suivant
        for j in range(0, len(s) - 1):
            k = attendu[j]
            a = ("FIN_DES_DONNEES", s[-1]["date"], s[-1]["close"]) if k is None or k + 1 == len(s) else ("SIGNAL", s[k + 1]["date"], s[k + 1]["open"])
            n += 1
            signaux += a[0] == "SIGNAL"
            if vente(P.vendre(s, j, {"tp": MM5, "sl": S, "horizon": A}, "vendre")) != a:
                faux.append((v, s[j]["date"]))
    return n > 25000 and signaux > 25000 and not faux, "%d achats, %d vendus sur signal, %d faux %s" % (n, signaux, len(faux), faux[:3])

@cas("V04 la séance d'achat compte : clôture d'achat au-dessus, vendu le lendemain matin")
def _():
    s = passe([100, 100, 100, 100]) + [b(5, 100, 110), b(6, 107, 90), b(7, 91, 120)]
    return vente(P.vendre(s, 4, {"tp": MM5, "sl": S, "horizon": A}, "vendre")) == ("SIGNAL", "2026-01-06", 107.0), P.vendre(s, 4, {"tp": MM5, "sl": S, "horizon": A}, "vendre")

@cas("V05 pile sur la moyenne, cours immobile, historique trop court : pas de signal")
def _():
    plat = [vente(P.vendre(passe([c] * 9), 4, {"tp": MM5, "sl": S, "horizon": A}, "vendre"))[0] for c in (100, 0.1, 13.37, 1e4 / 3)]
    court = vente(P.vendre(passe([100, 101, 102, 103, 104, 105]), 0, {"tp": MM5, "sl": S, "horizon": A}, "vendre"))
    return plat == ["FIN_DES_DONNEES"] * 4 and court == ("SIGNAL", "2026-01-06", 105.0), (plat, court)

@cas("V06 signal le dernier jour : position non terminée, jamais vendue, même avec une durée")
def _():
    s = passe([100, 99, 98, 97, 96, 95]) + [b(7, 95, 105)]
    o = [vente(P.vendre(s, 5, {"tp": MM5, "sl": .10, "horizon": h}, "vendre")) for h in (A, 20)]
    g = [P.vendre(s, 5, {"tp": MM5, "sl": .10, "horizon": h}, "garder") for h in (A, 20)]
    sans = vente(P.vendre(s[:6] + [b(7, 95, 94)], 5, {"tp": MM5, "sl": .10, "horizon": 20}, "vendre"))
    ok = o == [("FIN_DES_DONNEES", "2026-01-07", 105.0)] * 2 and g == [None, None] and sans == ("HORIZON", "2026-01-07", 94.0)
    return ok and MJ.est_non_terminee({"motif": o[1][0], "date_sortie": o[1][1]}), (o, g, sans)

@cas("V07 l'ordre des ventes : signal de la veille avant le stop d'ouverture ; stop en séance avant le signal du soir ; durée le même soir")
def _():
    base = passe([100, 100, 100, 100, 100])
    a = vente(P.vendre(base + [b(6, 100, 106), b(7, 80, 82)], 5, {"tp": MM5, "sl": .05, "horizon": A}, "vendre"))
    c = vente(P.vendre(base + [b(6, 100, 106, l=90), b(7, 105)], 5, {"tp": MM5, "sl": .05, "horizon": A}, "vendre"))
    d = vente(P.vendre(base + [b(6, 100, 90), b(7, 90, 120), b(8, 121)], 5, {"tp": MM5, "sl": S, "horizon": 1}, "vendre"))
    return (a, c, d) == (("SIGNAL", "2026-01-07", 80.0), ("SL", "2026-01-06", 95.0), ("HORIZON", "2026-01-07", 120.0)), (a, c, d)

@cas("V08 pas d'objectif : +30 % en séance ne vend pas")
def _():
    s = passe([100] * 5) + [b(6, 100, 95, h=130), b(7, 95, 94, h=140), b(8, 94, 110), b(9, 111)]
    r = P.vendre(s, 5, {"tp": MM5, "sl": S, "horizon": A}, "vendre")
    return vente(r) == ("SIGNAL", "2026-01-09", 111.0) and r["objectif"] == float("inf") and r["stop"] is S, r

@cas("V09 trou de cotation : moyenne sur les clôtures cotées, vente à la première ouverture cotée")
def _():
    cal = ["2026-01-%02d" % d for d in range(1, 13)]
    s = passe([100, 99, 98, 97]) + [b(7, 96, 95), b(8, 95, 104), b(12, 103, 90)]
    r = vente(P.vendre(s, 4, {"tp": MM5, "sl": S, "horizon": A}, "vendre", seances=cal))
    h = vente(P.vendre(s, 4, {"tp": MM5, "sl": S, "horizon": 3}, "vendre", seances=cal))
    return r == ("SIGNAL", "2026-01-12", 103.0) and h == ("SIGNAL", "2026-01-12", 103.0), (r, h)

@cas("V10 dividende : la moyenne reste sur les cours bruts (vente retardée), le dividende est compté, le stop baisse")
def _():
    s = passe([100, 100, 100, 100, 100]) + [b(6, 100, 99), b(7, 95, 96), b(8, 96, 97.5), b(9, 98)]
    det = [{"date": "2026-01-07", "rendement": 0.05}]
    r = P.vendre(s, 5, {"tp": MM5, "sl": .10, "horizon": A}, "vendre", dividendes=det)
    corrige = 96 * 5 > sum(x - 4.95 for x in (100, 100, 100, 99)) + 96      # cours corrigés : signal dès le 07
    return corrige and vente(r)[0] == "FIN_DES_DONNEES" and round(r["dividende"], 4) == 4.95 and round(r["stop"], 4) == 85.05, (corrige, r)

@cas("V11 les ventes d'avant ne bougent pas : 134 160 ventes du témoin, empreinte prise sur le code d'avant ce lot")
def _():
    c = B.charger_cours(glob.glob("temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN*.csv")[0])
    cal, h, n = P.calendrier_des_seances(c), hashlib.sha256(), 0
    for v in sorted(c):
        s = c[v]
        det = [{"date": s[k]["date"], "rendement": 0.01} for k in range(60, len(s), 120)]
        for tp, sl, ho in ((.04, .025, 20), (.04, S, 20), (.04, .025, A), (float("inf"), S, 5)):
            for j in range(0, len(s), 3):
                for fin in ("vendre", "garder"):
                    for d in (None, [x for x in det if x["date"] > s[j]["date"]]):
                        r = P.vendre(s, j, {"tp": tp, "sl": sl, "horizon": ho}, fin, seances=cal, dividendes=d)
                        n += 1
                        h.update(repr(sorted(r.items(), key=str) if r else r).encode())
    return (n, h.hexdigest()[:16]) == (134160, "aa5228db1d6d16a0"), (n, h.hexdigest()[:16])

# DES COURS FABRIQUÉS, au hasard et sans tendance, sous deux noms réels (la taxe se lit par nom)
r_ = random.Random(25122026)
import datetime
jours = [str(datetime.date(2024, 1, 2) + datetime.timedelta(days=k)) for k in range(900) if (datetime.date(2024, 1, 2) + datetime.timedelta(days=k)).weekday() < 5]
FICTIFS = {}
for v in ("BOUYGUES", "SAFRAN"):
    x, FICTIFS[v] = 100.0, []
    for d in jours:
        o = x * (1 + r_.gauss(0, .006)); x = o * (1 + r_.gauss(0, .015))
        FICTIFS[v].append({"date": d, "open": o, "high": max(o, x) * 1.004, "low": min(o, x) * .996, "close": x, "volume": 1000})

@cas("V12 le jour au hasard : revendu par la même règle, et la mémoire ne confond pas deux ventes")
def _():
    mem, dates = {}, P.calendrier_des_seances(FICTIFS)
    e = {t: C2.mecanique_du_tirage(B, FICTIFS, t, .10, A, P, None, None, None, mem, seances=dates)[0] for t in (MM5, V("clôture > MM20"), .04)}
    lus, motifs, faux = [], {}, 0
    for j in range(30, 400, 7):
        ligne = [e[t]("SAFRAN", j) for t in e]
        lus.append(tuple(o["date_sortie"] for o in ligne))
        for t, o in zip(e, ligne):
            motifs.setdefault(str(t), set()).add(o["motif"])
            seul = B.jouer_une_entree("SAFRAN", FICTIFS["SAFRAN"], j, t, .10, A, P, None, seances=dates)
            faux += (seul["date_sortie"], seul["px"], seul["motif"]) != (o["date_sortie"], o["px"], o["motif"])
    differents = sum(len(set(x)) > 1 for x in lus)
    relu = C2.mecanique_du_tirage(B, FICTIFS, V("cloture > mm5"), .10, A, P, None, None, None, mem, seances=dates)[0]("SAFRAN", 30)
    ok = not faux and differents > 20 and "SIGNAL" in motifs["clôture > MM5"] and "SIGNAL" not in motifs["0.04"] and len([k for k in mem if isinstance(k, tuple) and len(k) == 4]) == 3
    return ok and relu is mem[(MM5, .10, A, None)][("SAFRAN", 30)], (faux, differents, motifs, len(mem))

@cas("V13 le chiffrage d'une vente sur signal : frais des deux ordres, aucun glissement (enchère d'ouverture)")
def _():
    j = 40
    o = B.jouer_une_entree("SAFRAN", FICTIFS["SAFRAN"], j, MM5, S, A, P, None, "HIST_COURTAGE_SANS_TTF")
    q = 100000.0 / o["pe"]
    main = q * (o["px"] - o["pe"]) - .0015 * (100000.0 + q * o["px"])
    return o["motif"] == "SIGNAL" and abs(o["net"] - o["dividende"] - main) < 0.01 and o["glissement"] == 0.0, (o["motif"], o["net"], main, o["glissement"])

COURTS = {v: s[:260] for v, s in FICTIFS.items()}   # le juge entier est long : un an de séances suffit
def jouer_fictif(**cases):
    """Joue une fiche sur les cours fabriqués. [rend: 2] [sort: non]"""
    f = dict(FICHE, univers="EN,SAF", periode="2024-01-02 -> 2026-06-01", reglages_signal=json.dumps({"periode": 2, "seuil": 20, "tendance": 0, "achat": "etat"}), **cases)
    mn = {"EN": "BOUYGUES", "SAF": "SAFRAN"}
    return f, B.jouer(f, COURTS, mn, B.signal_de_la_fiche(".", f), P, periode=None)[0], mn

@cas("V14 le juge entier sur des cours fabriqués : joue, puis juge sans point mort ; seul le stop bouge au voisinage")
def _():
    st, textes = B.charger_module(B.trouver(".", "MODULE_STATISTIQUES"), "sta"), []
    for sl in ("sans stop", "-10%"):
        f, ops, mn = jouer_fictif(sl=sl)
        s = io.StringIO()
        with contextlib.redirect_stdout(s):
            B.juger(f, ops, COURTS, set(jours[:260]), MJ, st, P, mnemo=mn, mod_pos_sig=(B.signal_de_la_fiche(".", f),), racine=".")
        textes.append(s.getvalue())
    livre, t = textes
    m = {o["motif"] for o in ops}
    ok = len(ops) > 30 and "SIGNAL" in m and not any(x.startswith("TP") for x in m) and "POINT MORT           NON DEFINI — vente sur signal" in t \
        and "VOISINAGE            2 voisin(s)" in t and "TP clôture > MM5 . SL -9.00%" in t and "tp : vente sur signal" in t \
        and "VOISINAGE            0 voisin(s)" in livre and "stop « sans stop »" in livre
    return ok, (len(ops), sorted(m), [l.strip() for l in t.splitlines() if "MORT" in l or "VOISIN" in l or "bouge" in l or "perdant" in l or "non mesur" in l.lower()])

@cas("V15 supposer le pire : cours absent pendant la position, vendu au stop ; sans stop, test NON FAIT")
def _():
    s = passe([100] * 4 + [100]) + [b(6, 100, 95), b(7, 95, 104), b(12, 103)]
    cal = ["2026-01-%02d" % d for d in range(1, 13)]
    cours = {"SAFRAN": s}
    op = B.jouer_une_entree("SAFRAN", s, 5, MM5, .10, A, P, None, seances=cal)
    o = dict(op, valeur="SAFRAN", date_signal="2026-01-05", glissement_sensibilite={})
    pire, det = B.jouer_en_supposant_le_pire(dict(FICHE, sl="-10%"), [o], cours, {"seances": cal, "passages": {}}, P, "stop")
    rien, det2 = B.jouer_en_supposant_le_pire(FICHE, [o], cours, {"seances": cal, "passages": {}}, P, "stop")
    return op["motif"] == "SIGNAL" and len(det["au_stop"]) == 1 and pire[0]["px"] == 90.0 and rien is None and det2["non_fait"], (op["motif"], pire and (pire[0]["motif"], pire[0]["px"]), det2["motif"][:80])

@cas("V16 la fiche : porte 0 et contrat passent, la porte du juge la lit, l'empreinte voit la vente")
def _():
    lire = B.lire_module_du_jour(".")
    e = [B.empreinte_des_reglages(dict(FICHE, tp=t), lire) for t in ("clôture > MM5", "Cloture>mm5", "clôture > MM10", "+4.0%")]
    import JUGER_UNE_FICHE as JF
    nom = [n for n in dir(JF) if "reglages" in n.lower() and callable(getattr(JF, n))]
    lus = None
    for n in nom:
        with contextlib.suppress(Exception):
            x = getattr(JF, n)(FICHE)
            if isinstance(x, tuple) and isinstance(x[0], dict) and "tp" in x[0]:
                lus = x[0]
    refus = [K.manques_du_contrat(dict(FICHE, univers=u, sl=sl), ".") for u in ("SAF", "COMPOSITION DU JOUR") for sl in ("-10%", "sans stop")]
    ok = all(x[1] for x in e) and e[0] == e[1] and len({x[0] for x in e}) == 3 and lus and lus["tp"] == MM5 and refus == [[]] * 4
    return ok, (e, lus, refus)

@cas("V17 le soir et le radar refusent clairement, le contrat aussi pour une fiche suivie")
def _():
    f = dict(FICHE, sl="-10%", horizon="20", univers="SAF", etat_vie="QA")
    motifs = []
    try:
        B.lecture_du_soir(".", f); motifs.append("acceptée")
    except ValueError as e:
        motifs.append(str(e))
    motifs.append(str(B.fiche_suivie(".", f, {"SAF": "SAFRAN"})[2]))
    motifs.append(" ; ".join(K.manques_du_contrat(f, ".")))
    import TENIR_LES_POSITIONS as T
    return all("le soir ne sait pas suivre une position vendue sur signal" in m for m in motifs) and T.reglages_des_fiches(".", [f]) == {}, motifs

@cas("V18 la moulinette : 450 versions avec la grille commune, la vente seule, relue sans écart")
def _():
    vois = {r["parametre"]: r for r in csv.DictReader(open("donnees/combinatoires/VOISINAGE.csv", encoding="utf-8"))}
    lignes, manques = PR.preparer(FICHE, vois, "E01", "2026-12-25 15h00 Paris", set())
    tp = [l for l in lignes if l["parametre"] == "tp"][0]["valeurs_a_essayer"]
    n = PR.nombre_de_versions(lignes)
    lignes = [dict(l, valide_par="Jean-Luc le 25-12-2026") for l in lignes]
    motifs = DE.verifier(lignes, FICHE, set())
    versions = DE.decliner(lignes)[1]
    marque = [(x["tp"], x["sl"], x["horizon"], x["quand_jouer"]) for x in versions if x["version_de_la_fiche"]]
    ecarts = [JV.controler_fusion(B, JV.fusionner(FICHE, x), x) for x in versions]
    faux = [len(JV.controler_fusion(B, dict(JV.fusionner(FICHE, versions[0]), tp=t), versions[0])) for t in ("0.04", "clôture > MM10")]
    grille = {"tp": ["clôture > MM5"], "sl": ["sans stop"], "horizon": ["aucune"], "univers": "COMPOSITION DU JOUR"}
    hors = DE.versions_hors_de_la_declaration([x for x in versions if x["quand_jouer"] == "toujours"], grille)
    ok = (manques, tp, n, motifs, len(versions)) == ([], "clôture > MM5", 450, [], 450) and marque == [("clôture > MM5", "sans stop", "aucune", "toujours")] \
        and not any(ecarts) and faux == [1, 1] and len(hors) == 89
    return ok, (manques, tp, n, motifs, len(versions), marque, sum(map(bool, ecarts)), faux, len(hors))

@cas("V19 la fiche complète dit la vente en français, sans objectif")
def _():
    v = {"tp": "clôture > MM5", "sl": "0.1", "horizon": "aucune", "quand_jouer": "toujours"}
    t = " ".join(FC.reglage(v))
    m = {c: 0 for c in K.__dict__.get("MESURES_DE_LA_FICHE", ())}
    m.update({K.jours_pour_atteindre_l_objectif: None, "operations": 10, "gagnantes_en_fin_de_duree": 0, "sorties_objectif_pct": 0, "sorties_autres_pct": 90.0,
              "jours_du_pire_creux": 0, "pire_creux_eur": 0, "pire_creux_rattrape": "OUI", "gain_net_par_an_borne_basse_eur": None, "taux_reussite_pct": 50, "taux_reussite_borne_basse_pct": 30,
              "point_mort_constate_pct": None, "jours_entre_deux_gains": None, "gain_net_par_an_eur": 0, "plus_longue_serie_de_pertes": 1, "positions_jamais_vendues": 0})
    c = " ".join(FC.bloc_court(m, v["tp"]))
    return "Il vend le matin qui suit la première clôture au-dessus de la moyenne des 5 dernières ou à −10 %." in t and "Vendu sur le signal 90 fois sur 100." in c and "bjectif" not in t + c, (t, c)

@cas("V20 le juge à 8 critères refuse par son motif, avant de jouer")
def _():
    import JUGER_SUR_8_CRITERES as J8
    src = ast.unparse([n for n in ast.walk(ast.parse(open(J8.__file__, encoding="utf-8").read())) if isinstance(n, ast.FunctionDef) and any("TEXTE_POINT_MORT_VENTE_SUR_SIGNAL" in ast.unparse(x) for x in n.body)][-1])
    i, k = src.find("if banc.lire_vente_sur_signal(fiche.get('tp')) is not None"), src.find("banc.jouer(")
    return 0 < i < k, (i, k)

# ── UN SEUL RÉGLAGE, SANS STOP NI DURÉE, ET LE TÉMOIN (25-12-2026 à 15h, A-1656) ─────────────────────────────────────
import types, tempfile, os
LIVRE = FICHES["CONNORS-RSI2-LIVRE"]
REGLES = json.loads(LIVRE["reglages_signal"])
import MODULE_SIGNAL_RSI2_CONNORS as SR2
ACHAT = lambda **r: lambda s: SR2.signaux_rsi2(s, **dict(REGLES, **r))      # le signal du circuit, réglages au choix
MM = lambda n: V("clôture > MM%d" % n)

@cas("V21 le livre : ses trois exemples de 2007 retrouvés, dates et prix ; le circuit achète et vend le lendemain des mêmes jours")
def _():
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT, MODULE_SIGNAL_RSI2_CONNORS as SR
    juste, vu = MT.calibrer(".", *MT.lire_la_regle(".", LIVRE))
    autres = [MT.calibrer(".", ACHAT(**r), MM(n))[0] for r, n in (({"seuil": 2}, 5), ({}, 3), ({}, 10), ({"periode": 3}, 5))]
    l = list(csv.DictReader(open(MT.CALIBRAGE, encoding="utf-8")))
    s = [dict(date=x["date"], close=float(x["close"]), open=float(x["close"]), high=float(x["close"]), low=float(x["close"])) for x in l]
    rang = {x["date"]: i for i, x in enumerate(s)}
    signaux = {s[x["i"]]["date"] for x in SR.signaux_rsi2(s, **REGLES)}
    circuit = [P.vendre(s, rang[a] + 1, {"tp": V(LIVRE["tp"]), "sl": S, "horizon": A}, "vendre")["date_sortie"] for a, _p, _v, _q in MT.DU_LIVRE]
    lendemain = [s[rang[v] + 1]["date"] for _a, _p, v, _q in MT.DU_LIVRE]
    simple = lambda i: (lambda d: 100 * sum(max(x, 0) for x in d) / sum(map(abs, d)))([s[k]["close"] - s[k - 1]["close"] for k in (i - 1, i)])
    par_moyennes_simples = [simple(rang[a]) < 5 for a, _p, _v, _q in MT.DU_LIVRE]
    return juste and not any(autres) and {x[0] for x in MT.DU_LIVRE} <= signaux and circuit == lendemain, (vu, autres, circuit, par_moyennes_simples)

@cas("V22 le jeu du livre calculé à la main : une position ou tous les signaux, frais d'un fonds, rien après la dernière séance d'achat")
def _():
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
    # 210 séances qui montent de 1 ; baisses de 9, 10 puis 5 : RSI 10, puis 3,3 et 2,3, donc deux signaux ; puis une remontée
    c = [1000 + i for i in range(210)] + [1200, 1190, 1185, 1230, 1229]
    j = [str(datetime.date(2017, 1, 1) + datetime.timedelta(days=k)) for k in range(len(c))]
    une, tous = MT.jouer_a_la_cloture(j, c, ACHAT(), MM(5)), MT.jouer_a_la_cloture(j, c, ACHAT(), MM(5), True)
    main = [(j[211], 1190.0, j[213], 1230.0, True), (j[212], 1185.0, j[213], 1230.0, True)]
    ouverte = MT.jouer_a_la_cloture(j[:213], c[:213], ACHAT(), MM(5))
    o, = MT.temoin_de_l_indice(j, c, ACHAT(), MM(5), j[211], True, True)
    brut = 100000.0 * 40 / 1190
    net = brut - .0015 * (100000.0 + 100000.0 * 1230 / 1190)      # 2017 : courtage seul, un fonds ne paie pas la taxe
    sans, = MT.temoin_de_l_indice(j, c, ACHAT(), MM(5), j[211], True, False)
    ok = une == main[:1] and tous == main and ouverte == [(j[211], 1190.0, j[212], 1185.0, False)] and abs(o["net"] - net) < .01 and abs(sans["net"] - brut) < .01
    return ok and o["motif"] == "SIGNAL", (une, tous, ouverte, o["net"], net)

@cas("V31 témoin 2 : le circuit sur les cours décalés achète et vend aux clôtures d'un second calcul, dividende du lendemain compris")
def _():
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
    regles = {"periode": 2, "seuil": 20, "tendance": 0, "achat": "etat"}
    f = dict(FICHE, univers="EN,SAF", periode="2024-01-02 -> 2026-06-01", reglages_signal=json.dumps(regles))
    decales = {v: MT.decaler(s) for v, s in FICTIFS.items()}
    ops = B.jouer(f, decales, {"EN": "BOUYGUES", "SAF": "SAFRAN"}, B.signal_de_la_fiche(".", f), P, periode=None)[0]
    vus = sorted((o["valeur"], o["date_entree"], o["pe"], o["date_sortie"], o["px"], o["motif"] == "SIGNAL") for o in ops if o["date_entree"] > "2024-04")   # la première clôture se perd : le RSI de Wilder l'oublie vite
    attendu = sorted((v, *x) for v, s in FICTIFS.items() for x in MT.jouer_a_la_cloture([b_["date"] for b_ in s], [b_["close"] for b_ in s], ACHAT(**regles), MM(5), True) if x[0] > "2024-04")
    avec = [o for o in ops if o["dividende"]]
    memes_barres = all(len(decales[v]) == len(s) and [x["date"] for x in decales[v]] == [x["date"] for x in s] for v, s in FICTIFS.items())
    juste = all(o["frais"] > 0 for o in ops)
    return vus == attendu and len(vus) > 100 and memes_barres and juste, (len(vus), len(attendu), [x for x in zip(vus, attendu) if x[0] != x[1]][:2], len(avec))

@cas("V23 une seule version : p70 mesurée au repère 0,05 ; dès deux versions, au seuil 1/N, comme avant")
def _():
    recus = []
    mj = types.SimpleNamespace(operations_au_gain_juge=lambda o: o, probabilite_que_le_gain_soit_du_hasard=lambda o, s: (recus.append(s), .25)[1],
                               coupure_70_30=lambda *a, **k: {"operations_70": [{"net": 5.0}], "res_70": {"net": 5.0}, "embargo_seances": 1})
    vrai, JV.periode_des_signaux_70 = JV.periode_des_signaux_70, lambda *a: None
    try:
        cases = [JV.condition_e4_2_70(mj, None, [], [], A, None, None, n, *[None] * 5, **({"contrat": K} if "contrat" in JV.condition_e4_2_70.__code__.co_varnames[:JV.condition_e4_2_70.__code__.co_argcount] else {}))[K.COLONNE_P70] for n in (1, 2, 3150)]
    finally:
        JV.periode_des_signaux_70 = vrai
    return recus == [.05, .5, 1 / 3150] and cases == ["0.25"] * 3, (recus, cases)

@cas("V24 ce que le tri fait à N = 1 : gain, type de marché perdant et jour au hasard décident ; p70 n'écarte que 1")
def _():
    import TRIER_LES_VARIANTES as TR
    bon = {"horizon": "aucune", "operations_70": "500", "types_perdants_70": "0", "gain_net_euros_70": "10", "p70": "0.97", "p_hasard_70": "0.4", "tirages_hasard_70": "aucun, à météo égale", "placements_log10_hasard_70": ""}
    passe = lambda n=1, **c: TR.passe_le_critere(dict(bon, **c), [("gain_net_euros_70", ">", 0.0)], {"N": n, "largeur": .5})[0]
    vus = [passe(), passe(p70="1"), passe(p70=""), passe(gain_net_euros_70="-1"), passe(types_perdants_70="1"), passe(p_hasard_70="0.5"), passe(n=2), passe(n=2, p70="0.4")]
    return vus == [True, False, False, False, False, False, False, True], vus

@cas("V25 le juge rend 1 faute de stop : l'instrument reste calibré, et pour cette seule raison")
def _():
    pire = "    TEST EN SUPPOSANT LE PIRE (A-1388) : " + K.PIRE_NON_FAIT_SANS_STOP + "7 position(s) detenue(s)"
    fin = "FICHES EN ÉCHEC (1) : X — code de sortie 1 (R-734)"
    seul = JV.seul_empechement_sans_stop
    vus = [seul("\n".join(l), "X") for l in ([pire, fin], [fin], [pire], [pire, fin.replace("X", "Y")], [pire, "FICHES EN ÉCHEC (2) : X, Y — code"],
           [pire, "    EN ÉCHEC (ce n'est pas un refus) : ValueError : x", fin], [pire, "    VOISINAGE            : EN ÉCHEC — n'a pas", fin], [pire, pire, fin])]
    # le vrai juge écrit bien cette phrase (V15 le joue), et le vrai calibrage la lit
    import subprocess
    vrai, bon = subprocess.run, "calibrage sur le TEMOIN du golden\nOK, l'instrument est calibre\n5 operations . 1 % de reussite . 2 EUR\n"
    rendus = []
    for code, texte in ((0, bon), (1, bon + pire + "\n" + fin), (1, bon + fin), (1, pire + "\n" + fin), (2, bon + pire + "\n" + fin)):
        subprocess.run = lambda *a, **k: types.SimpleNamespace(returncode=code, stdout=texte, stderr="")
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                rendus.append(JV.calibrer_par_le_juge(".", "X")[0])
        finally:
            subprocess.run = vrai
    return vus == [True] + [False] * 7 and rendus == [True, True, False, False, False], (vus, rendus)

@cas("V26 une seule version, une seule tranche : le lanceur la demande, la machine la lit")
def _():
    import DECOUPER_LA_MOULINETTE as D, LANCER_UNE_STRATEGIE as L
    vrai, L.compter_les_versions = L.compter_les_versions, lambda ch: 1
    n = L.nombre_de_tranches("x", 64)[0]
    L.compter_les_versions = vrai
    d = tempfile.mkdtemp()
    os.makedirs(d + "/donnees/combinatoires")
    lus = []
    for t in (n, 0, True):
        json.dump({"strategie": "X", "essai": "E01", "tranches": t, "cours_du_maitre": False}, open(d + "/" + K.STRATEGIE_A_JOUER, "w"))
        try:
            lus.append(D.lire_la_strategie_a_jouer(d)["tranches"])
        except ValueError:
            lus.append("refus")
    return n == 1 and lus == [1, "refus", "refus"], (n, lus)

@cas("V27 la grille du livre : UNE version, « toujours », sans stop ni durée ; le jeu attend la validation de Jean-Luc")
def _():
    l = list(csv.DictReader(open("donnees/combinatoires/VARIABLES_DE_DECLINAISON_CONNORS-RSI2-LIVRE_E01.csv", encoding="utf-8")))
    non = [m for m in DE.verifier(l, LIVRE, set())]
    oui = [dict(x, valide_par="Jean-Luc le 25-12-2026") if x["jouable"] == "OUI" else x for x in l]
    motifs, v = DE.verifier(oui, LIVRE, set()), DE.decliner(oui)[1]
    une = [(x["tp"], x["sl"], x["horizon"], x["quand_jouer"], x["univers"], bool(x["version_de_la_fiche"])) for x in v]
    attend = all(x["valide_par"] for x in l if x["jouable"] == "OUI") or bool(non)
    return motifs == [] and attend and une == [("clôture > MM5", "sans stop", "aucune", "toujours", "COMPOSITION DU JOUR", True)] and K.manques_du_contrat(LIVRE, ".") == [], (motifs, une, len(non))

def mesures(**c):
    """Des mesures de fiche fabriquées. [rend: 1] [sort: non]"""
    m = dict.fromkeys(K.FICHE_COMPLETE, 1.0)
    m.update({"operations": 40, "periode_debut": "2000-01-03", "periode_fin": "2018-09-13", "pire_creux_eur": 5000.0, "pire_creux_rattrape": "NON", "jours_du_pire_creux": 100,
              "sorties_autres_pct": 97.0, "sorties_objectif_pct": 0.0, K.jours_pour_atteindre_l_objectif: None, "gagnantes_en_fin_de_duree": 0, "positions_jamais_vendues": 0, "positions_en_meme_temps": 3}, **c)
    return m
def fiche_fabriquee(tp, sl, horizon, i="V-0001", **c):
    """Une entrée de `texte_court`. [rend: 1] [sort: non]"""
    v = {"id_version": i, "tp": tp, "sl": sl, "horizon": horizon, "quand_jouer": "toujours"}
    m = mesures(tp=tp, **c)
    return (v, [FC.ORIGINE], {K.UN_JETON: m, K.JETONS_ILLIMITES: m}, 0)

@cas("V28 la fiche d'un seul réglage : tous ses chiffres, les limites, la chance face à 0,05, le jour au hasard ; retenue ou non")
def _():
    r = {"gain_net_euros_70": "900", "p70": "0.012", "p_hasard_70": "0.1", "tirages_hasard_70": "aucun, à météo égale", "types_perdants_70": "2", "raison_e4_2_70": ""}
    f = fiche_fabriquee("clôture > MM5", "sans stop", "aucune")
    t = [FC.texte_court("X", [f], [], 1, 0, "D", dict(r, **c)) for c in ({}, {"p70": "0.3"}, {"gain_net_euros_70": "-5"}, {"p70": "", "p_hasard_70": "", "raison_e4_2_70": "trop court"})]
    detail = FC.texte_detaille("X", "X", "E01", [f], [], 0)
    ok = all(-1 < x.find("1. TOUS LES SIGNAUX") < x.find("• Gain dû à la chance") < x.find("• Types de marché") < x.find("Décision du tri") < x.find("2. UNE POSITION") < x.find("Vos limites") and "bjectif" not in x and "None" not in x for x in t) \
        and "Un seul réglage essayé : il n'est pas retenu." in t[0] and "probabilité 0,012, sous le repère de 0,05." in t[0] and "placement sans idée, fait dans la même météo du marché : probabilité 0,100" in t[0] and "à coup sûr : 2" in t[0] \
        and "au-dessus du repère de 0,05" in t[1] and "sans objet, il perd" in t[2] and "non mesuré." in t[3] and "trop court" in t[3] and "bjectif" not in detail and "Vendu sur le signal 97 fois sur 100" in detail
    return ok, t[0]

@cas("V29 la fiche d'une grille ordinaire, à l'octet : empreinte reprise le 27-12-2026, le texte ayant changé (tous les signaux d'abord, A-1669)")
def _():
    h = hashlib.sha256()
    for tp, sl, ho in (("0.04", "0.025", "20"), ("0.055", "sans stop", "aucune"), ("0.02", "0.1", "aucune")):
        for c in ({}, {K.jours_pour_atteindre_l_objectif: 4, "sorties_objectif_pct": 41.0, "gagnantes_en_fin_de_duree": 3}, {"positions_jamais_vendues": 2, "sorties_autres_pct": 0.0}, {"operations": 0}):
            f = [fiche_fabriquee(tp, sl, ho, **c), fiche_fabriquee("0.03", "0.02", "10", "V-0002")]
            for rangs, ret in (([], 0), (["V-0001"], 0), (["V-0002", "V-0001"], 1)):
                h.update(FC.texte_court("X", f, rangs, 3150, ret, "D").encode())
                detail = FC.texte_detaille("X", "X", "E01", f, rangs, 12)
                limites = "\n\n" + FC.FAMILLES_MAL_JUGEES      # ajouté exprès le 29-12-2026 (A-1668) : là une fois, et rien d'autre n'a bougé
                h.update((detail.replace(limites, "") if detail.count(limites) == 1 else "limites absentes ou en double").encode())
    return h.hexdigest()[:16] == "3ff97abdcedcc517", h.hexdigest()[:16]

@cas("V30 surapprentissage à une seule version : INCONNU, dit ; la loi n'est pas changée (question à Jean-Luc)")
def _():
    import JUGER_UNE_FICHE as JF
    vrais = JF.JS.frontiere_au_calendrier, JF.KR.lire_les_series_d_un_envoi, JF.VC.marque_de
    JF.JS.frontiere_au_calendrier, JF.KR.lire_les_series_d_un_envoi, JF.VC.marque_de = (lambda *a: ("2018-10-15", "x")), (lambda *a, **k: ({"V-0001": {"2001-01-02": 5.0}}, "")), (lambda f: None)
    try:
        m, r = JF._surapprentissage(".", {"id": "V-0001"}, [])
    finally:
        JF.JS.frontiere_au_calendrier, JF.KR.lire_les_series_d_un_envoi, JF.VC.marque_de = vrais
    return m is None and "il en faut au moins deux" in r, (m, r)
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def passage(racine, sabotage):
    """Joue tous les cas sur une copie, sabotée ou non. [rend: 1] ①–⑪ : {cas: [vert, détail]} ; lève LookupError si le
    texte visé n'est pas trouvé exactement une fois. [sort: non]"""
    d = tempfile.mkdtemp(prefix="vente_sur_signal_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"), ignore=shutil.ignore_patterns("__pycache__"))
        for x in ("donnees", "temoins", "gouvernance"):
            shutil.copytree(os.path.join(racine, x), os.path.join(d, x), copy_function=os.link)
        shutil.copy2(os.path.join(racine, "emp.py"), d)
        os.makedirs(os.path.join(d, "tests", "temoins"))
        shutil.copy2(os.path.join(racine, "tests", "temoins", "SP500_CLOTURES_2006-07-20_2007-10-31.csv"), os.path.join(d, "tests", "temoins"))
        if sabotage:
            f, avant, apres = sabotage
            with open(os.path.join(d, f), encoding="utf-8") as fh:
                t = fh.read()
            if t.count(avant) != 1:
                raise LookupError("texte trouvé %d fois dans %s : %r" % (t.count(avant), f, avant[:80]))
            with open(os.path.join(d, f), "w", encoding="utf-8") as fh:
                fh.write(t.replace(avant, apres))
        p = subprocess.run([sys.executable, "-B", "-c", CODE], cwd=d, capture_output=True, text=True, timeout=600)
        lignes = [l for l in p.stdout.splitlines() if l.startswith("RESULTATS ")]
        return json.loads(lignes[-1][10:]) if lignes else {"CODE": [False, (p.stdout + p.stderr)[-600:]]}
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """La ligne de commande. [rend: 1] ①–⑪ : voir USAGE et ⑤ de l'en-tête. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1:
        print(__doc__)
        return 2
    racine, mauvais = os.path.abspath(pos[0]), []
    res = passage(racine, None)
    for nom, (ok, det) in res.items():
        print("  %s %s%s" % ("VERT " if ok else "ROUGE", nom, "" if ok else " — " + det))
        mauvais += [] if ok else [nom]
    if "--saboter" in argv:
        with concurrent.futures.ThreadPoolExecutor(2) as deux:   # deux sabotages à la fois, chacun dans sa copie
            passages = {nom: deux.submit(passage, racine, s) for nom, s in SABOTAGES.items()}
        for nom in SABOTAGES:
            try:
                rouges = [n.split()[0] for n, (ok, _d) in passages[nom].result().items() if not ok]
            except LookupError as e:
                print("ARRÊT : %s : %s" % (nom, e))
                return 2
            print("  %s %s — %s" % ("MORD       " if rouges else "NE MORD PAS", nom, " · ".join(rouges)), flush=True)
            mauvais += [] if rouges else [nom]
    print("VERDICT : %s" % ("conforme, %d cas%s" % (len(res), ", %d sabotages" % len(SABOTAGES) if "--saboter" in argv else "") if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
