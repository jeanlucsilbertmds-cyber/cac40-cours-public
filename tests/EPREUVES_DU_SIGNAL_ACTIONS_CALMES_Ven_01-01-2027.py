#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_ACTIONS_CALMES_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_ACTIONS_CALMES.py aux réglages des fiches ACTIONS-CALMES-252 (C-310).
Les sept épreuves E1 à E7 sont décrites dans tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à
la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_ACTIONS_CALMES_Ven_01-01-2027.py <racine> [--saboter]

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
MODULE = "programmes/MODULE_SIGNAL_ACTIONS_CALMES.py"
R = {"periode": 252, "minimum": 240, "nombre": 4, "exclues": B.R204}


def lent(tab, dans, seances, r):
    """Les achats de tous les mois. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `tab`, `dans`, `seances`,
    `r` : voir le banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : l'ensemble des (jour, action). [rend: 1]
    ⑥ TRAITEMENT — l'écart-type par la bibliothèque `statistics` ; retirer le plus petit, `nombre` fois. ⑦ UNITÉ — —
    ⑧ POURQUOI — une autre formule et pas de tri. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    import statistics
    rendu, n = set(), r["periode"]
    for k in range(n, len(seances)):
        if seances[k][5:7] == seances[k - 1][5:7]:
            continue
        note = {}
        for v, (cases, debut) in tab.items():
            if cases[k] and dans(v, seances[k]):
                x = [cases[q]["close"] / cases[q - 1]["close"] for q in range(max(k - n, debut[k]) + 1, k + 1) if cases[q] and cases[q - 1]]
                if len(x) >= r["minimum"]:
                    note[v] = statistics.stdev(x)
        for _tour in range(min(r["nombre"], len(note))):
            v = min(note, key=note.get)
            rendu.add((seances[k], v))
            del note[v]
    return rendu


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    def cas(jeu, n, mini, nombre, dates, exclues=()):
        """Les jours signalés par action ; `jeu` : {action : clôtures}, None = pas de cours. ① RÔLE — un cas. ② CONTEXTE D'APPEL — `mains`. ③ ENTRÉE — `jeu`, `n`, `mini`, `nombre`, `dates`, `exclues`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : les rangs, comptés en séances de bourse. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        s = {v: [{"date": d, "close": c} for d, c in zip(dates, l) if c] for v, l in jeu.items()}
        vue = B.marche_de(J, s)
        return {v: [s[v][x["i"]]["date"][5:] for x in m["signaux_actions_calmes"](s[v], vue.pour(v), n, mini, nombre, list(exclues))] for v in s}
    D = ["2001-01-29", "2001-01-30", "2001-01-31", "2001-02-01", "2001-02-02", "2001-03-01"]
    jeu = {"A": [100, 101, 100, 101, 100, 101], "B": [100, 110, 100, 110, 100, 110], "C": [100, 120, 100, 120, 100, 120]}
    plate = dict(jeu, A=[50] * 6)
    ecart = lambda s: round(m["agitation"](s, [q["date"] for q in s], {q["date"]: p["date"] for p, q in zip(s, s[1:])}, 2), 12)
    x = [("la plus calme des trois", cas(jeu, 2, 2, 1, D), {"A": ["02-01", "03-01"], "B": [], "C": []}),
         ("les deux plus calmes", cas(jeu, 2, 2, 2, D), {"A": ["02-01", "03-01"], "B": ["02-01", "03-01"], "C": []}),
         ("A exclue AVANT le classement : B prend la place", cas(jeu, 2, 2, 1, D, ["A"]), {"A": [], "B": ["02-01", "03-01"], "C": []}),
         ("pas assez de passé en février", cas(jeu, 4, 4, 1, D), {"A": ["03-01"], "B": [], "C": []}),
         ("à égalité, l'ordre du nom", cas(dict(plate, B=[70] * 6), 2, 2, 1, D), {"A": ["02-01", "03-01"], "B": [], "C": []}),
         ("une hausse régulière de 5 % par jour est calme",
          cas({"A": [100 * 1.05 ** k for k in range(6)], "B": [100, 101, 99, 101, 99, 101]}, 2, 2, 1, D), {"A": ["02-01", "03-01"], "B": []}),
         ("un cours absent : la variation qui l'enjambe ne compte pas",
          cas({"A": [100, 101, None, 101, 100, 101], "B": jeu["B"]}, 3, 2, 1, D), {"A": ["03-01"], "B": ["02-01"]}),
         ("racine de 0,02", ecart([{"date": d, "close": q} for d, q in zip(D, (100, 110, 99))]), round(0.02 ** 0.5, 12))]
    t = [b for b in cours["TOTALENERGIES"] if b["date"] <= "2001-01-31"][-3:]
    a, b = (q["close"] / p["close"] - 1 for p, q in zip(t, t[1:]))
    return x + [("trois vraies séances de TotalEnergies, janvier 2001", ecart(t), round(abs(a - b) / 2 ** 0.5, 12))]


CAS = [{"fiche": "ACTIONS-CALMES-252", "fonction": "signaux_actions_calmes", "reglages": R, "lent_marche": lent, "achats": (856, "abb364794e44064f"),
        "large": {"nombre": 40}}]
REFUS = [{"periode": 1}, {"minimum": 253}, {"minimum": 1}, {"nombre": 0}, {"nombre": True}]
SABOTAGES = {
    "S1 les plus agitées": ("< (la_sienne, marche.valeur)", "> (la_sienne, marche.valeur)", "E3", "ACTIONS-CALMES-252"),
    "S2 une action de trop": ("(devant, nombre))) < nombre\n", "(devant, nombre + 1))) <= nombre\n", "E3", "ACTIONS-CALMES-252"),
    "S3 banques classées": ("if v not in exclues and mesure", "if mesure", "E3", "ACTIONS-CALMES-252"),
    "S4 variation à travers une séance absente": (" if veille.get(q) == p", "", "E3", "ACTIONS-CALMES-252"),
    "S5 distance à zéro au lieu de la moyenne": ("(y - m) ** 2", "y ** 2", "E3", "ACTIONS-CALMES-252"),
    "S6 fenêtre trop courte": ("marche.membres(jour, periode + 1)", "marche.membres(jour, periode)", "E1", "ACTIONS-CALMES-252"),
    "S7 tous les soirs": ("not F.ouvre_un_mois(seances) or", "", "E1", "ACTIONS-CALMES-252"),
    "S8 classement du dernier jour": ("marche.membres(jour, periode + 1)", "dict(marche.membres(jour, periode + 1), **marche.membres(serie.dates[-1], periode + 1))", "E4",
                                      "ACTIONS-CALMES-252"),
}


if __name__ == "__main__":
    sys.exit(B.jouer(sys.argv, __doc__, MODULE, CAS, mains, REFUS, SABOTAGES))
