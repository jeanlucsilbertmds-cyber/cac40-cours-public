#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_DRAPEAU_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_DRAPEAU.py aux réglages des fiches DRAPEAU-10-5 (C-118).
Les sept épreuves E1 à E7 sont décrites dans tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à
la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_DRAPEAU_Ven_01-01-2027.py <racine> [--saboter]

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
MODULE = "programmes/MODULE_SIGNAL_DRAPEAU.py"
R = {"mat": 10, "pause": 5, "hausse": 0.1, "ecart": 0.05, "exclues": B.R204}


def lent(cases, debut, seances, r):
    """L'état de chaque soir, lu dans la table. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `cases`,
    `debut`, `seances`, `r` : voir le banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux ou None par séance.
    [rend: 1] ⑥ TRAITEMENT — en fractions exactes ; la pause est serrée si chaque paire de clôtures est assez proche.
    ⑦ UNITÉ — — ⑧ POURQUOI — comparer les paires n'est pas chercher un maximum. ⑨ CE QUI CLOCHE — à un milliardième du seuil, on est « pile »
    dessus, donc pas au-delà : 9 soirs réels sont à 10 % ou 5 % pile (LG le 08-06-2009 : écart de 5 %). ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    from fractions import Fraction as Q
    from itertools import permutations
    rendu, h, e, pile = [], Q(str(r["hausse"])), Q(str(r["ecart"])), Q(1, 10 ** 9)
    for k in range(len(cases)):
        haut, pied = k - r["pause"], k - r["pause"] - r["mat"]
        lus = cases[k - r["pause"] + 1:k + 1] if pied >= debut[k] else [None]
        if None in lus or not cases[haut] or not cases[pied]:
            rendu.append(None)
            continue
        c = [Q(b["close"]) for b in lus]
        rendu.append(Q(cases[haut]["close"]) / Q(cases[pied]["close"]) - 1 - h > pile
                     and all((a - b) / c[-1] - e < -pile for a, b in permutations(c, 2)))
    return rendu


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    def cas(clotures, **r):
        """Les rangs de séance signalés sur A, à côté de Z ; None = pas de cours ; `r` : réglages changés. ① RÔLE — un cas. ② CONTEXTE D'APPEL — `mains`. ③ ENTRÉE — `clotures`, `r`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : les rangs, comptés en séances de bourse. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        j = B.jours(len(clotures))
        a = [{"date": d, "close": c} for d, c in zip(j, clotures) if c]
        vue = B.marche_de(J, {"A": a, "Z": [{"date": d, "close": 1} for d in j]})
        return [j.index(a[x["i"]]["date"]) for x in m["signaux_drapeau"](a, vue.pour("A"), **dict(R, exclues=[], **r))]
    mat = [100, 101, 102, 103, 104, 105, 106, 107, 108, 109]
    court = {"mat": 2, "pause": 2}
    x = [("l'exemple de l'ÉTUDE 10", cas(mat + [112, 110, 114, 111, 113, 112]), [15]),
         ("pause trop large : 109 à 115", cas(mat + [112, 109, 115, 111, 113, 112]), []),
         ("mât de 10 % pile", cas(mat + [110, 110, 110, 110, 110, 110]), []),
         ("mât de 10,5 %", cas(mat + [110.5, 110, 110, 110, 110, 110]), [15]),
         ("quinze séances : trop court", cas(mat[1:] + [115, 115, 115, 115, 115, 115]), []),
         ("petit drapeau 2 et 2, deux soirs de suite", cas([100, 105, 111, 112, 112, 112], hausse=0.05, **court), [4, 5]),
         ("écart de 5 % pile", cas([100, 105, 120, 105, 100], **court), []), ("et 4,8 %", cas([100, 105, 120, 105, 100.2], **court), [4]),
         ("un cours absent dans la pause", cas([100, 105, 111, None, 112], **court), []),
         ("le pied du mât absent", cas([None, 105, 111, 112, 112], **court), [])]
    trouves = []
    for v in ("TOTALENERGIES", "RENAULT", "CAPGEMINI"):
        s = [b for b in cours.get(v, []) if "2003-01-01" <= b["date"] <= "2003-12-31"]
        c = [b["close"] for b in s]
        vrais = [s[k]["date"] for k in range(15, len(s)) if c[k - 5] / c[k - 15] - 1 > 0.1 and (max(c[k - 4:k + 1]) - min(c[k - 4:k + 1])) / c[k] < 0.05]
        g = m["signaux_drapeau"](s, B.marche_de(J, {"A": s}).pour("A"), **dict(R, exclues=[]))
        x.append(("vraies séances de 2003, %s" % v, [s[q["i"]]["date"] for q in g], vrais))
        trouves += vrais
    return x + [("au moins un vrai drapeau en 2003", bool(trouves), True)]


CAS = [{"fiche": "DRAPEAU-10-5", "fonction": "signaux_drapeau", "reglages": R, "lent": lent, "achats": (3866, "d86108ac83fed5dd")}]
REFUS = [{"mat": 0}, {"pause": 1}, {"hausse": 10}, {"ecart": 5}, {"ecart": True}]
SABOTAGES = {
    "S1 mât d'une séance trop court": ("(pause, pause + mat)", "(pause, pause + mat - 1)", "E1", "DRAPEAU-10-5"),
    "S2 haut du mât ce soir": ("(pause, pause + mat)", "(0, pause + mat)", "E3", "DRAPEAU-10-5"),
    "S3 pause d'une séance trop longue": ("seances, pause, 1)", "seances, pause + 1, 1)", "E3", "DRAPEAU-10-5"),
    "S4 mât de 10 % pile admis": ("(1 + hausse) * (1 + F.TOLERANCE)", "(1 + hausse) * (1 - F.TOLERANCE)", "E3", "DRAPEAU-10-5"),
    "S5 écart de 5 % pile admis": ("ecart * c[-1] * (1 - F.TOLERANCE)", "ecart * c[-1] * (1 + F.TOLERANCE)", "E3", "DRAPEAU-10-5"),
    "S6 écart rapporté au plus bas": ("ecart * c[-1] * (1 - F", "ecart * min(c) * (1 - F", "E1", "DRAPEAU-10-5"),
    "S7 lit la séance suivante": ("c = serie.close[debut:k + 1]", "c = serie.close[debut:k + 2]", "E4", "DRAPEAU-10-5"),
}


if __name__ == "__main__":
    sys.exit(B.jouer(sys.argv, __doc__, MODULE, CAS, mains, REFUS, SABOTAGES))
