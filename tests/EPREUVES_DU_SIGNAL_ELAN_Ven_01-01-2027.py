#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_ELAN_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_ELAN.py aux réglages des fiches TSI-ACHATS-MM200 (C-42), MACD-FLUX-MM200 (C-43), ADX-HAUSSE-5 (C-48) et MACD-REDEVIENT-POSITIF (C-51).
Les sept épreuves E1 à E7 sont décrites dans tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à
la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_ELAN_Ven_01-01-2027.py <racine> [--saboter]

① RÔLE — Voir le sens. ② CONTEXTE D'APPEL — À la main, ou par la certification. ③ ENTRÉE — `<racine>`. ④ CONDITIONS D'ENTRÉE —
Le témoin des 20 ans est dans la copie. ⑤ SORTIE — UNE valeur, le code : 0, 1 ou 2. ⑥ TRAITEMENT — Le banc. ⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732. ⑨ CE QUI CLOCHE — Voir le banc. ⑩ EFFET — Lit seulement. ⑪ TERMINAISON — Bornée. [sort: oui — code]
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("banc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils",
                                                                   "BANC_D_UN_SIGNAL.py"))
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)
MODULE = "programmes/MODULE_SIGNAL_ELAN.py"
COMMUNS = {"chauffe": 250, "presence": 0.95, "exclues": B.R204}
TSI = dict({"longue": 25, "courte": 13, "flux": 20, "seuil_flux": 0.05, "tendance": 200, "achat": "passage"}, **COMMUNS)
MFLUX = dict({"rapide": 12, "lente": 26, "signal": 9, "flux": 14, "seuil_flux": 0.2, "tendance": 200, "achat": "passage"}, **COMMUNS)
ADX = dict({"periode": 14, "seuil": 25, "recul": 5, "achat": "passage"}, **COMMUNS)
MACD = dict({"rapide": 12, "lente": 26, "signal": 9}, **COMMUNS)


def suivie(valeurs, n, poids):
    """Une moyenne qui se rapproche de chaque nouvelle valeur d'une part `poids`, partie de la moyenne des n premières.
    ① RÔLE — la brique du calcul lent, écrite autrement que dans le module. ② CONTEXTE D'APPEL — les calculs lents. ③ ENTRÉE —
    `valeurs` : {rang : nombre}, rangs qui se suivent · `n` · `poids`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
    {rang : moyenne}. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    rangs, rendu = sorted(valeurs), {}
    for p, k in enumerate(rangs):
        if p == n - 1:
            rendu[k] = sum(valeurs[q] for q in rangs[:n]) / n
        elif p >= n:
            rendu[k] = rendu[k - 1] + poids * (valeurs[k] - rendu[k - 1])
    return rendu


def e(valeurs, n):
    """La moyenne exponentielle. ① RÔLE — voir `suivie`. ② CONTEXTE D'APPEL — les calculs lents. ③ ENTRÉE — `valeurs`, `n`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {rang : moyenne}. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    return suivie(valeurs, n, 2 / (n + 1))


def histogramme(b, r):
    """L'histogramme du MACD. ① RÔLE — C-43, C-51. ② CONTEXTE D'APPEL — les calculs lents. ③ ENTRÉE — `b` : les séances · `r`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {rang : euros}. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    c = {k: x["close"] for k, x in enumerate(b)}
    a, l = e(c, r["rapide"]), e(c, r["lente"])
    d = {k: a[k] - l[k] for k in l}
    s = e(d, r["signal"])
    return {k: d[k] - s[k] for k in s}


def flux(b, k, n):
    """Les achats nets rapportés au volume. ① RÔLE — C-42, C-43. ② CONTEXTE D'APPEL — les calculs lents. ③ ENTRÉE — `b`, `k`, `n`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : de −1 à 1. [rend: 1] ⑥ TRAITEMENT — la variation de la ligne
    accumulation/distribution sur n séances ÷ le volume de ces séances. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    l = b[k - n + 1:k + 1]
    ligne = sum((2 * x["close"] - x["high"] - x["low"]) / (x["high"] - x["low"]) * float(x["volume"] or 0) for x in l if x["high"] > x["low"])
    v = sum(float(x["volume"] or 0) for x in l)
    return ligne / v if v else 0.0


def force(b, n):
    """L'ADX par les sommes de Wilder. ① RÔLE — C-48. ② CONTEXTE D'APPEL — `lent`. ③ ENTRÉE — `b`, `n`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {rang : ADX}. [rend: 1] ⑥ TRAITEMENT — avec l'amplitude vraie, comme dans son livre ; le module s'en
    passe parce qu'elle se simplifie. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
    [sort: non]
    """
    hausse, baisse, ampli = {}, {}, {}
    for k in range(1, len(b)):
        h, l = b[k]["high"] - b[k - 1]["high"], b[k - 1]["low"] - b[k]["low"]
        hausse[k], baisse[k] = (max(h, 0), 0) if h > l else (0, max(l, 0)) if l > h else (0, 0)
        ampli[k] = max(b[k]["high"] - b[k]["low"], abs(b[k]["high"] - b[k - 1]["close"]), abs(b[k]["low"] - b[k - 1]["close"]))
    p, m, t = (suivie(x, n, 1 / n) for x in (hausse, baisse, ampli))
    dx = {}
    for k in t:
        plus, moins = (100 * x[k] / t[k] if t[k] else 0 for x in (p, m))
        dx[k] = 100 * abs(plus - moins) / (plus + moins) if plus + moins else 0
    return suivie(dx, n, 1 / n)


def lent(regle):
    """Fabrique le calcul lent d'une des quatre règles. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — CAS. ③ ENTRÉE — `regle` :
    (séances connues, réglages) → une fonction du rang qui rend la liste des conditions, ou None. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la fonction attendue par le banc. [rend: 1] ⑥ TRAITEMENT — un passé par morceau entre deux longs trous ;
    la chauffe et la moyenne longue se comptent dans la table. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    def calcul(cases, debut, seances, r):
        """Le calcul lent. ① RÔLE — voir `lent`. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `cases`, `debut`, `seances`, `r` : voir le
        banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux ou None par séance. [rend: 1] ⑥ TRAITEMENT — —
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        rendu, n = [None] * len(cases), r["chauffe"]
        for d in sorted(set(debut)):
            places = [k for k in range(d, len(cases)) if cases[k] and debut[k] == d]
            f = regle([cases[k] for k in places], r) if places else None
            for p, k in enumerate(places):
                if k + 1 < n or sum(1 for q in places[max(0, p - n + 1):p + 1] if q > k - n) * 100 < n * 95:
                    continue
                x = f(p)
                if x is not None and r.get("recul"):
                    a = cases[k - r["recul"]] if k - r["recul"] >= d else None
                    x = None if a is None else x + [cases[k]["close"] > a["close"]]
                if x is not None and r.get("tendance"):
                    l = [cases[q]["close"] for q in places[max(0, p - r["tendance"] + 1):p + 1] if q > k - r["tendance"]]
                    x = None if len(l) * 100 < r["tendance"] * 95 else x + [cases[k]["close"] * len(l) > sum(l)]
                rendu[k] = None if x is None else all(x)
        return rendu
    return calcul


def regle_macd(b, r):
    """C-51. ① RÔLE — une règle. ② CONTEXTE D'APPEL — `lent`. ③ ENTRÉE — `b`, `r`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
    la fonction du rang. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    h = histogramme(b, r)
    return lambda p: [h[p] > 0] if p in h else None


def regle_macd_flux(b, r):
    """C-43. ① RÔLE — une règle. ② CONTEXTE D'APPEL — `lent`. ③ ENTRÉE — `b`, `r`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
    la fonction du rang. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    h = histogramme(b, r)
    return lambda p: [h[p] > 0 and h[p] > h[p - 1] and flux(b, p, r["flux"]) > r["seuil_flux"]] if p - 1 in h else None


def regle_tsi(b, r):
    """C-42. ① RÔLE — une règle. ② CONTEXTE D'APPEL — `lent`. ③ ENTRÉE — `b`, `r`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
    la fonction du rang. [rend: 1] ⑥ TRAITEMENT — le signe du TSI est celui de son numérateur : on ne divise pas. ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    t = e(e({k: b[k]["close"] - b[k - 1]["close"] for k in range(1, len(b))}, r["longue"]), r["courte"])
    return lambda p: [t[p] > 0 and flux(b, p, r["flux"]) > r["seuil_flux"]] if p in t else None


def regle_adx(b, r):
    """C-48. ① RÔLE — une règle. ② CONTEXTE D'APPEL — `lent`. ③ ENTRÉE — `b`, `r`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
    la fonction du rang. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    f = force(b, r["periode"])
    return lambda p: [f[p] > r["seuil"]] if p in f else None


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    def cas(f, clotures, **r):
        """Les rangs signalés sur une seule action A ; une clôture, ou (plus haut, plus bas, clôture). ① RÔLE — un cas. ② CONTEXTE
        D'APPEL — `mains`. ③ ENTRÉE — `f` : le nom du signal · `clotures` · `r` : ses réglages. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : les rangs. [rend: 1] ⑥ TRAITEMENT — volume 1. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        s = [c if isinstance(c, tuple) else (c, c, c) for c in clotures]
        a = [{"date": d, "high": h, "low": b, "close": c, "volume": 1} for d, (h, b, c) in zip(B.jours(len(s)), s)]
        return [x["i"] for x in m[f](a, B.marche_de(J, {"A": a}).pour("A"), **dict(r, presence=1, exclues=[]))]
    rond = lambda l: [None if x is None else round(x, 6) for x in l]
    p = {"rapide": 1, "lente": 2, "signal": 1, "chauffe": 5}
    h = m["macd"]([10, 10, 10, 13, 10, 10], 1, 2, 2)
    bas, haut = (12, 8, 8), (12, 8, 12)
    c42 = {"longue": 1, "courte": 1, "flux": 2, "seuil_flux": 0.05, "tendance": 2, "achat": "passage", "chauffe": 5}
    c48 = {"periode": 1, "seuil": 25, "recul": 1, "achat": "passage", "chauffe": 3}
    x = [("moyenne exponentielle de 3 : 1, 2, 3, 5", rond(m["moyenne_exponentielle"]([1, 2, 3, 5], 3)), [None, None, 2, 3.5]),
         ("et après un début vide", rond(m["moyenne_exponentielle"]([None, 1, 2, 3, 5], 3)), [None, None, None, 2, 3.5]),
         # moyenne 2 : 10, 10, 12, 10,667, 10,222 ; écart : 0, 0, 1, −0,667, −0,222 ; sa moyenne 2 : 0, 0,667, −0,222, −0,222
         ("MACD 1, 2, 2", rond(h), [None, None, 0, round(1 / 3, 6), round(-4 / 9, 6), 0]),
         ("TSI 1, 1 : le signe de la variation", rond(m["tsi"]([10, 12, 11, 11, 14], 1, 1)), [None, 100, -100, None, 100]),
         ("TSI 2, 1 : 2, −1, 3", rond(m["tsi"]([10, 12, 11, 14], 2, 1)), [None, None, round(100 * 0.5 / 1.5, 6), round(100 * 13 / 15, 6)]),
         ("ADX d'une montée sans recul", rond(m["adx"]([1, 2, 3, 4, 5], [0, 1, 2, 3, 4], 2)), [None, None, None, 100, 100]),
         # sens +2 puis −1 : lissés 2 → 1 et 0 → 0,5 ; écart relatif (1 − 0,5) ÷ 1,5 = 33,33 ; avant : 100 ; moyenne 66,67
         ("ADX 2 : +2, +2, −1", rond(m["adx"]([10, 12, 14, 14], [5, 7, 9, 8], 2)), [None, None, None, round(200 / 3, 6)]),
         # rang 9 : 1 − 0,667 > 0 ; rang 11 : −1,111 + 0,519 < 0 ; rang 12 : −0,370 + 0,420 > 0, le cours ne baisse plus
         ("MACD 1, 2, 2 : le premier soir au-dessus de zéro", cas("signaux_macd", [10] * 9 + [13, 14, 10, 10, 14], rapide=1, lente=2, signal=2, chauffe=6), [9, 12]),
         ("C-42, trois conditions : le soir où tout devient vrai", cas("signaux_tsi_accumulation", [bas] * 6 + [haut, haut, bas], **c42), []),
         ("C-42, seuil dépassé au deuxième soir", cas("signaux_tsi_accumulation", [bas] * 6 + [haut, (14, 10, 14), (15, 11, 15)], **c42), [7]),
         ("C-48 : tendance forte et plus haut que la veille", cas("signaux_adx_hausse", [9, 9, 9, 9, 10, 11, 8, 9], **c48), [4, 7]),
         ("C-48, chaque soir", cas("signaux_adx_hausse", [9, 9, 9, 9, 10, 11, 8, 9], **dict(c48, achat="etat")), [4, 5, 7])]
    s = [b for b in cours["TOTALENERGIES"] if b["date"] >= "2003-01-01"][:60]
    ligne = flux(s, 59, 20)
    return x + [("flux sur 20 vraies séances de TotalEnergies : la ligne accumulation/distribution ÷ le volume",
                 round(m["_C5"]._c5e10_cmf(s, 20)[59], 12), round(ligne, 12))]


CAS = [{"fiche": "MACD-REDEVIENT-POSITIF", "fonction": "signaux_macd", "reglages": MACD, "lent": lent(regle_macd), "achat": "passage", "achats": (6256, "a24459e3529b4c7b")},
       {"fiche": "MACD-FLUX-MM200", "fonction": "signaux_macd_flux", "reglages": MFLUX, "lent": lent(regle_macd_flux), "achats": (3710, "37970910bf6ce353")},
       {"fiche": "TSI-ACHATS-MM200", "fonction": "signaux_tsi_accumulation", "reglages": TSI, "lent": lent(regle_tsi), "achats": (4377, "9c353bc3b19ac9d8")},
       {"fiche": "ADX-HAUSSE-5", "fonction": "signaux_adx_hausse", "reglages": ADX, "lent": lent(regle_adx), "achats": (6530, "0b097a78df689443")}]
_M = [{"rapide": 30}, {"rapide": 0}, {"chauffe": 40}, {"signal": True}]
REFUS = {"signaux_macd": _M, "signaux_macd_flux": _M + [{"seuil_flux": 20}, {"achat": "oui"}, {"tendance": 0}],
         "signaux_tsi_accumulation": [{"longue": 0}, {"seuil_flux": 5}, {"achat": ""}, {"chauffe": 50}],
         "signaux_adx_hausse": [{"periode": 0}, {"seuil": 0}, {"seuil": 100}, {"recul": 0}, {"achat": None}]}
SABOTAGES = {
    "S1 MACD sans sa moyenne": ("None if s is None else e - s", "None if s is None else e", "E3", "MACD-REDEVIENT-POSITIF"),
    "S2 état au lieu du passage": ('                       "passage", ', '                       "etat", ', "E3", "MACD-REDEVIENT-POSITIF"),
    "S3 poids de Wilder dans l'exponentielle": ("2 / (periode + 1)", "1 / periode", "E3", "MACD-REDEVIENT-POSITIF"),
    "S4 l'accélération oubliée": ("h[k] > h[k - 1]) + ((w[k] > seuil_flux,) if h[k] > max(0, h[k - 1])", "True) + ((w[k] > seuil_flux,) if h[k] > 0", "E1", "MACD-FLUX-MM200"),
    "S5 flux non exigé en C-43": ("((w[k] > seuil_flux,) if h[k]", "(() if h[k]", "E1", "MACD-FLUX-MM200"),
    "S6 moyenne 200 inversée": ("None if m is None else serie.close[k] > m", "None if m is None else serie.close[k] < m", "E3", "TSI-ACHATS-MM200"),
    "S7 TSI lissé une seule fois": ("moyenne_exponentielle(moyenne_exponentielle(l, longue), courte)", "moyenne_exponentielle(l, longue)", "E1",
                                    "TSI-ACHATS-MM200"),
    "S8 flux non exigé en C-42": ("((w[k] > seuil_flux,) if t[k]", "(() if t[k]", "E3", "TSI-ACHATS-MM200"),
    "S9 les deux sens le même jour": ("h if h > b and h > 0", "h if h > 0", "E1", "ADX-HAUSSE-5"),
    "S10 lit l'ADX du lendemain": ("a[k] > seuil,", "a[min(k + 1, len(a) - 1)] > seuil,", "E4", "ADX-HAUSSE-5"),
    "S11 recul d'une séance de moins": ("seances[-1 - recul]", "seances[-recul]", "E3", "ADX-HAUSSE-5"),
    "S12 chauffe oubliée": (" or F.debut_de_fenetre(serie, k, seances, chauffe, presence) is None", "", "E1", "MACD-REDEVIENT-POSITIF"),
}


def jouer(cas):
    """Lance le banc sur une partie des règles. ① RÔLE — couper l'épreuve en deux. ② CONTEXTE D'APPEL — ce fichier et
    EPREUVES_DU_SIGNAL_ELAN_TSI_ET_ADX. ③ ENTRÉE — `cas` : une partie de CAS. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le
    code. [rend: 1] ⑥ TRAITEMENT — les sabotages qui visent ces règles seulement. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — imprime. ⑪ TERMINAISON — rend. [sort: non]
    """
    noms = {c["fiche"] for c in cas}
    return B.jouer(sys.argv, __doc__, MODULE, cas, mains, REFUS, {n: s for n, s in SABOTAGES.items() if s[3] in noms}, coupes=4)


if __name__ == "__main__":
    # deux règles ici, les deux autres dans EPREUVES_DU_SIGNAL_ELAN_TSI_ET_ADX : chaque épreuve tient en moins d'une minute
    sys.exit(jouer(CAS[:2]))
