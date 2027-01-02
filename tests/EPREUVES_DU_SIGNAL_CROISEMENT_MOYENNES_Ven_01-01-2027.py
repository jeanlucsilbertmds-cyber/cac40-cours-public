#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_CROISEMENT_MOYENNES_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_CROISEMENT_MOYENNES.py aux réglages des fiches CROISEMENT-50-200 (C-199) et CROISEMENT-60-260 (C-206).
Les sept épreuves E1 à E7 sont décrites dans tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à
la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_CROISEMENT_MOYENNES_Ven_01-01-2027.py <racine> [--saboter]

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
MODULE = "programmes/MODULE_SIGNAL_CROISEMENT_MOYENNES.py"
C50 = {"courte": 50, "longue": 200, "presence": 0.95, "exclues": B.R204}
C60 = {"courte": 60, "longue": 260, "presence": 0.95, "exclues": B.R204}


def lent(cases, debut, seances, r):
    """L'état de chaque soir, lu dans la table. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `cases`,
    `debut`, `seances`, `r` : voir le banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux ou None par séance.
    [rend: 1] ⑥ TRAITEMENT — sommes glissantes en nombres entiers exacts ; comparer deux moyennes en croisant les produits.
    ⑦ UNITÉ — — ⑧ POURQUOI — sans aucun arrondi, une égalité est une vraie égalité. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend. [sort: non]
    """
    exact, rendu = [0 if b is None else int(b["close"] * 2 ** 60) for b in cases], []
    cumul, nombre = [0], [0]
    for b, x in zip(cases, exact):
        cumul.append(cumul[-1] + x)
        nombre.append(nombre[-1] + (b is not None))
    for k, b in enumerate(cases):
        l = [(cumul[k + 1] - cumul[max(debut[k], k + 1 - n)], nombre[k + 1] - nombre[max(debut[k], k + 1 - n)], n)
             for n in (r["courte"], r["longue"])]
        if b is None or k + 1 < r["longue"] or any(q * 100 < n * 95 for _s, q, n in l):
            rendu.append(None)
        else:
            rendu.append(l[0][0] * l[1][1] > l[1][0] * l[0][1])
    return rendu


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    def cas(clotures, courte, longue, presence=1):
        """Les rangs de séance signalés sur A, à côté de Z qui a tous ses cours ; None = pas de cours. ① RÔLE — un cas. ② CONTEXTE
        D'APPEL — `mains`. ③ ENTRÉE — `clotures`, `courte`, `longue`, `presence`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur :
        les rangs. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
        [sort: non]
        """
        j = B.jours(len(clotures))
        a = [{"date": d, "close": c} for d, c in zip(j, clotures) if c]
        g = m["signaux_croisement_moyennes"](a, B.marche_de(J, {"A": a, "Z": [{"date": d, "close": 1} for d in j]}).pour("A"),
                                            courte, longue, presence, [])
        return [j.index(a[x["i"]]["date"]) for x in g]
    x = [("1 et 3 séances : la veille à égalité compte comme dessous", cas([12, 9, 9, 12], 1, 3), [3]),
         ("toujours au-dessus : aucun passage", cas([1, 2, 3, 4, 5, 6], 1, 3), []),
         ("passage vers le bas : rien", cas([3, 6, 6, 1, 1], 1, 3), []),
         ("égalité ce soir : rien", cas([6, 3, 3, 3, 3], 1, 3), []),
         ("2 et 4 séances, deux passages", cas([8, 8, 4, 4, 8, 8, 4, 4, 8, 8], 2, 4), [5, 9]),
         ("premier soir calculable au-dessus : pas un passage", cas([1, 2, 3], 1, 3), []),
         ("la veille manque : le passage est perdu", cas([12, 9, 9, None, 12, 13], 2, 3, 0.5), []),
         # superviseur R-759 du 02-01-2027 (R5) : après un long trou, la veille n'a pas assez de séances ; son état est inconnu
         ("la veille est inconnue après un long trou : pas un passage", cas([5, 5, 5] + [None] * 17 + [1, 2, 9], 1, 3, 1), [])]
    s = [b for b in cours["TOTALENERGIES"] if b["date"] >= "2001-06-01"][:1000]
    moy = lambda k, n: sum(b["close"] for b in s[k - n + 1:k + 1]) / n
    vrais = [s[k]["date"] for k in range(200, 1000) if moy(k, 50) > moy(k, 200) and moy(k - 1, 50) <= moy(k - 1, 200)]
    g = m["signaux_croisement_moyennes"](s, B.marche_de(J, {"A": s}).pour("A"), 50, 200, 1, [])
    return x + [("1 000 vraies séances de TotalEnergies depuis juin 2001", [s[q["i"]]["date"] for q in g], vrais or "aucun cas")]


CAS = [{"fiche": "CROISEMENT-50-200", "fonction": "signaux_croisement_moyennes", "reglages": C50, "lent": lent, "achat": "passage",
        "achats": (437, "f94fd9f9a4a31c17")},
       {"fiche": "CROISEMENT-60-260", "fonction": "signaux_croisement_moyennes", "reglages": C60, "lent": lent, "achat": "passage",
        "achats": (331, "e045e1dc3d8340a7")}]
REFUS = [{"courte": 0}, {"courte": 300}, {"longue": "200"}, {"longue": True}]
SABOTAGES = {
    "S1 sens inverse": ("else c > l", "else c < l", "E3", "CROISEMENT-50-200"),
    "S2 état au lieu du passage": ('etat, "passage", ', 'etat, "etat", ', "E3", "CROISEMENT-50-200"),
    "S3 l'égalité suffit": ("else c > l", "else c >= l", "E3", "CROISEMENT-50-200"),
    "S4 moyenne longue remplacée par la clôture": ("for n in (courte, longue))", "for n in (1, longue))", "E1", "CROISEMENT-50-200"),
    "S5 courte trop longue d'une séance": ("for n in (courte, longue))", "for n in (courte + 1, longue))", "E1", "CROISEMENT-50-200"),
    "S6 lit l'avenir": ("F.moyenne(serie, k, seances,", "F.moyenne(serie, min(k + 1, len(serie.dates) - 1), seances,", "E4", "CROISEMENT-50-200"),
    "S7 commun : veille manquante admise": ("or serie.dates[k - 1] != seances[-2]\n", "\n", "E3", "CROISEMENT-50-200", "commun"),
    "S8 commun : veille inconnue prise pour fausse": ("etat(k - 1, seances[:-1]) is not False", "etat(k - 1, seances[:-1])", "E3",
                                                      "CROISEMENT-50-200", "commun"),
    "S9 commun : moyenne sur la durée et non sur les cours présents": ("/ (k + 1 - d)\n", "/ nombre\n", "E1", "CROISEMENT-50-200", "commun"),
}


if __name__ == "__main__":
    sys.exit(B.jouer(sys.argv, __doc__, MODULE, CAS, mains, REFUS, SABOTAGES))
