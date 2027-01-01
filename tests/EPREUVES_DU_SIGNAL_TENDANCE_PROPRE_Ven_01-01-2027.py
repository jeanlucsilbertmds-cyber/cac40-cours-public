#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_TENDANCE_PROPRE_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_TENDANCE_PROPRE.py aux réglages des fiches TENDANCE-PROPRE-252 (C-67).
Les sept épreuves E1 à E7 sont décrites dans tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à
la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_TENDANCE_PROPRE_Ven_01-01-2027.py <racine> [--saboter]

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
MODULE = "programmes/MODULE_SIGNAL_TENDANCE_PROPRE.py"
R = {"periode": 252, "hausse": 0, "presence": 0.95, "exclues": B.R204}


def lent(cases, debut, seances, r):
    """L'état de chaque soir, lu dans la table. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `cases`,
    `debut`, `seances`, `r` : voir le banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux ou None par séance.
    [rend: 1] ⑥ TRAITEMENT — additionner les variations une à une, en logarithmes, d'un cours connu au suivant.
    ⑦ UNITÉ — — ⑧ POURQUOI — un autre chemin que le rapport des deux bouts. ⑨ CE QUI CLOCHE — un cours égal à celui d'il y a un an
    donne une somme à 1e-12 près, prise pour zéro. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    import math
    n, rendu, haut, avant = r["periode"], [], [], None
    for b in cases:
        haut.append(0.0 if b is None or avant is None else math.log(b["close"]) - math.log(avant))
        avant = b["close"] if b else avant
    for k, b in enumerate(cases):
        bon = (b and k >= n and seances[k][:7] != seances[k - 1][:7] and k - n >= debut[k] and cases[k - n]
               and sum(1 for x in cases[k - n:k + 1] if x) * 100 >= (n + 1) * 95)
        rendu.append(bool(bon) and math.fsum(haut[k - n + 1:k + 1]) > 1e-12)
    return rendu


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    D = ["2001-01-30", "2001-01-31", "2001-02-01", "2001-02-02", "2001-02-28", "2001-03-01"]

    def cas(clotures, n, hausse=0, presence=1, dates=D):
        """Les rangs de séance signalés sur A, à côté de Z ; None = pas de cours. ① RÔLE — un cas. ② CONTEXTE D'APPEL — `mains`. ③ ENTRÉE — `clotures`, `n`, `hausse`, `presence`, `dates`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : les rangs, comptés en séances de bourse. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        a = [{"date": d, "close": c} for d, c in zip(dates, clotures) if c]
        vue = B.marche_de(J, {"A": a, "Z": [{"date": d, "close": 1} for d in dates]})
        return [dates.index(a[x["i"]]["date"]) for x in m["signaux_tendance_propre"](a, vue.pour("A"), n, hausse, presence, [])]
    x = [("en hausse sur 2 séances, aux deux premiers soirs de mois", cas([10, 9, 11, 9, 12, 13], 2), [2, 5]),
         ("égal : pas une hausse", cas([10, 9, 10, 13, 12, 13], 2), []), ("en baisse", cas([10, 9, 8, 9, 9, 7], 2), []),
         ("+10 % exigés, +10 % pile ne suffit pas", cas([100, 90, 110, 100, 90, 111], 2, 0.1), [5]),
         ("pas assez de passé en février", cas([10, 11, 12, 13, 14, 15], 3), [5]),
         ("le cours d'il y a 2 séances manque", cas([None, 9, 11, None, 12, 13], 2, 0, 0.5), []),
         ("la première séance manque : rien le lendemain", cas([10, 9, None, 12, 12, None], 2, 0, 0.5), [])]
    s = [b for b in cours["TOTALENERGIES"] if b["date"] >= "2003-01-01"][:400]
    vrais = [s[k]["date"] for k in range(252, 400) if s[k]["date"][:7] != s[k - 1]["date"][:7] and s[k]["close"] > s[k - 252]["close"]]
    g = m["signaux_tendance_propre"](s, B.marche_de(J, {"A": s}).pour("A"), 252, 0, 1, [])
    return x + [("400 vraies séances de TotalEnergies depuis 2003", [s[q["i"]]["date"] for q in g], vrais or "aucun cas")]


CAS = [{"fiche": "TENDANCE-PROPRE-252", "fonction": "signaux_tendance_propre", "reglages": R, "lent": lent, "achats": (4121, "d4d52573806dfd7e")}]
REFUS = [{"periode": 0}, {"periode": "252"}, {"hausse": -1}, {"hausse": True}]
SABOTAGES = {
    "S1 les actions en baisse": ("serie.close[k] > serie.close[avant]", "serie.close[k] < serie.close[avant]", "E3", "TENDANCE-PROPRE-252"),
    "S2 égal suffit": ("serie.close[k] > serie.close[avant]", "serie.close[k] >= serie.close[avant]", "E3", "TENDANCE-PROPRE-252"),
    "S3 une séance de moins": ("seances[-1 - periode]", "seances[-periode]", "E3", "TENDANCE-PROPRE-252"),
    "S4 présence ignorée": ("F.debut_de_fenetre(serie, k, seances, periode + 1, presence) is None", "len(seances) < periode + 1", "E1",
                            "TENDANCE-PROPRE-252"),
    "S5 premier cours du mois au lieu de la première séance": ("not F.ouvre_un_mois(seances) or", "", "E3", "TENDANCE-PROPRE-252"),
    "S6 lit la fin de la série": ("serie.close[k] > serie.close[avant]", "serie.close[-1] > serie.close[avant]", "E4", "TENDANCE-PROPRE-252"),
    "S7 seuil ignoré": (" * (1 + hausse)", "", "E3", "TENDANCE-PROPRE-252"),
}


if __name__ == "__main__":
    sys.exit(B.jouer(sys.argv, __doc__, MODULE, CAS, mains, REFUS, SABOTAGES))
