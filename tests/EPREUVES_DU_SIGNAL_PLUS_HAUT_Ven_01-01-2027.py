#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_PLUS_HAUT_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_PLUS_HAUT.py aux réglages des fiches PLUS-HAUT-20 (C-115) et PLUS-HAUT-252
(C-292), et, par ses sabotages, programmes/MODULE_SIGNAL_FENETRES.py. Les sept épreuves E1 à E7 sont décrites dans
tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_PLUS_HAUT_Ven_01-01-2027.py <racine> [--saboter]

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
MODULE = "programmes/MODULE_SIGNAL_PLUS_HAUT.py"
H20 = {"nombre": 20, "mesure": "cloture", "calme": 0, "presence": 0.95, "exclues": B.R204}
H252 = {"nombre": 252, "mesure": "plus_haut", "calme": 21, "presence": 0.95, "exclues": B.R204}


def lent(cases, debut, seances, r):
    """L'état de chaque soir, lu dans la table. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `cases`,
    `debut`, `seances`, `r` : voir le banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux ou None par séance.
    [rend: 1] ⑥ TRAITEMENT — compter combien de prix d'avant ne sont PAS dépassés ; le calme se lit sur la liste finie.
    ⑦ UNITÉ — — ⑧ POURQUOI — compter n'est pas chercher un maximum. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
    [sort: non]
    """
    n, champ, nu = r["nombre"], {"cloture": "close", "plus_haut": "high"}[r["mesure"]], []
    for k, b in enumerate(cases):
        avant = [x[champ] for x in cases[max(debut[k], k - n):k] if x]
        nu.append(None if b is None or k < n or len(avant) * 100 < n * 95 else not sum(p >= b["close"] for p in avant))
    rendu = []
    for k, e in enumerate(nu):
        passe = [nu[q] for q in range(k - r["calme"], k) if q >= debut[k] and cases[q]] if k >= r["calme"] else [None]
        calme_lu = k - r["calme"] >= debut[k] or not r["calme"]
        rendu.append(e if not e else None if not calme_lu or None in passe else True not in passe)
    return rendu


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    def cas(clotures, n, mesure="cloture", calme=0, presence=1, hauts=None):
        """Les rangs de séance signalés sur A, à côté de Z qui a tous ses cours ; None = pas de cours. ① RÔLE — un cas.
        ② CONTEXTE D'APPEL — `mains`. ③ ENTRÉE — `clotures`, `n`, `mesure`, `calme`, `presence`, `hauts`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur : les rangs. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        j = B.jours(len(clotures))
        a = [{"date": d, "close": c, "high": h} for d, c, h in zip(j, clotures, hauts or clotures) if c]
        z = [{"date": d, "close": 1.0, "high": 1.0} for d in j]
        g = m["signaux_plus_haut"](a, B.marche_de(J, {"A": a, "Z": z}).pour("A"), n, mesure, calme, presence, [])
        return [j.index(a[x["i"]]["date"]) for x in g]
    x = [("dépasser, pas égaler", cas([10, 12, 11, 12, 13], 3), [4]),
         ("chaque soir compte", cas([10, 9, 11, 12], 2), [2, 3]),
         ("vingt clôtures entre 90 et 100, puis 100,50 (exemple de l'ÉTUDE 10)", cas([90 + k % 11 for k in range(20)] + [100.5], 20), [20]),
         ("trop tôt : 20 séances avant, pas 19", cas(list(range(1, 21)), 20), []),
         ("un cours absent sur 20 passe", cas([5] * 7 + [None] + [5] * 12 + [6], 20, presence=0.95), [20]),
         ("deux cours absents, non", cas([5] * 7 + [None] * 2 + [5] * 11 + [6], 20, presence=0.95), []),
         ("un cours plus ancien ne compte pas", cas([9, 5, 5, 5, 6], 3), [4]),
         ("le prix le plus haut en séance", cas([10, 10, 10, 11, 13], 3, "plus_haut", hauts=[10, 12, 10, 11, 13]), [4]),
         ("calme 2 : le deuxième plus haut se tait", cas([5, 5, 6, 7, 7, 7, 8], 2, calme=2), [6]),
         ("calme 3 : il faut pouvoir lire 3 soirs avant", cas([5, 5, 5, 5, 6], 2, calme=3), []),
         ("calme 2 : et là on peut", cas([5, 5, 5, 5, 6], 2, calme=2), [4])]
    s = [b for b in cours["TOTALENERGIES"] if "2005-01-01" <= b["date"] <= "2005-02-28"]
    vrais = [b["date"] for k, b in enumerate(s) if k >= 20 and b["close"] > max(q["close"] for q in s[k - 20:k])]
    g = m["signaux_plus_haut"](s, B.marche_de(J, {"TOTALENERGIES": s}).pour("TOTALENERGIES"), 20, "cloture", 0, 1, [])
    return x + [("vraies lignes de TotalEnergies, janvier et février 2005", [s[q["i"]]["date"] for q in g], vrais or "aucun cas")]


CAS = [{"fiche": "PLUS-HAUT-20", "fonction": "signaux_plus_haut", "reglages": H20, "lent": lent, "achats": (20472, "6c3594b983d62278")},
       {"fiche": "PLUS-HAUT-252", "fonction": "signaux_plus_haut", "reglages": H252, "lent": lent, "achats": (727, "1411edac4119552e"),
        "large": {"calme": 0}}]
REFUS = [{"nombre": 0}, {"nombre": True}, {"nombre": "20"}, {"calme": -1}, {"mesure": "haut"}]
SABOTAGES = {
    "S1 égaler suffit": ("serie.close[k] > max(", "serie.close[k] >= max(", "E3", "PLUS-HAUT-20"),
    "S2 le soir compté dans sa fenêtre": ("[d:k])", "[d:k + 1])", "E1", "PLUS-HAUT-20"),
    "S3 fenêtre d'une séance trop courte": ("seances[:-1], nombre, presence)", "seances[:-1], nombre - 1, presence)", "E1", "PLUS-HAUT-20"),
    "S4 clôtures au lieu des plus hauts": ('"plus_haut": "high"', '"plus_haut": "close"', "E3", "PLUS-HAUT-252"),
    "S5 calme ignoré": ("range(1, calme + 1) if ce_soir else ()", "()", "E3", "PLUS-HAUT-252"),
    "S6 calme d'une séance trop court": ("range(1, calme + 1)", "range(1, calme)", "E1", "PLUS-HAUT-252"),
    "S7 lit la clôture suivante": ("serie.close[k] > max(", "serie.close[min(k + 1, len(serie.close) - 1)] > max(", "E4", "PLUS-HAUT-20"),
    "S8 commun : présence ignorée": ("k + 1 - d >= presence * nombre - TOLERANCE", "k + 1 - d >= 1", "E3", "PLUS-HAUT-20", "commun"),
    "S9 commun : banques non exclues": ("    if marche.valeur in exclues:\n        return None\n", "", "E5", "PLUS-HAUT-20", "commun"),
    "S10 commun : indice ignoré": ("        if serie.valeur not in _membres_du_soir(serie.marche, jour):\n            continue\n", "",
                                   "E6", "PLUS-HAUT-20", "commun"),
    "S11 commun : passé d'avant le morceau oublié": ("avant = passe[:max(0, len(passe) - premier - 1)]", "avant = []", "E1",
                                                     "PLUS-HAUT-20", "commun"),
    "S12 commun : cours nul admis": ("or (x == 0 and champ != \"volume\")", "", "E7", "PLUS-HAUT-20", "commun"),
    "S13 commun : calendrier de la fin de la série": ("seances_du_marche(serie.marche, jour,", "seances_du_marche(serie.marche, serie.dates[-1],",
                                                      "E1", "PLUS-HAUT-20", "commun"),
}

if __name__ == "__main__":
    sys.exit(B.jouer(sys.argv, __doc__, MODULE, CAS, mains, REFUS, SABOTAGES))
