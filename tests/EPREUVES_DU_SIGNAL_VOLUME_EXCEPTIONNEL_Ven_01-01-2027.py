#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_VOLUME_EXCEPTIONNEL_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_VOLUME_EXCEPTIONNEL.py aux réglages des fiches VOLUME-FORT-50 (C-138) et BOND-GROS-VOLUME (C-316).
Les sept épreuves E1 à E7 sont décrites dans tests/outils/BANC_D_UN_SIGNAL.py ; ce fichier n'écrit que le calcul lent, les cas à
la main et les sabotages.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_VOLUME_EXCEPTIONNEL_Ven_01-01-2027.py <racine> [--saboter]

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
MODULE = "programmes/MODULE_SIGNAL_VOLUME_EXCEPTIONNEL.py"
V50 = {"periode": 50, "part": 0.1, "fois": 0, "hausse": 0, "tendance": 0, "echeances": "ecartees", "presence": 0.95,
       "exclues": B.R204}
BOND = {"periode": 50, "part": 0, "fois": 3, "hausse": 0.05, "tendance": 200, "echeances": "gardees", "presence": 0.95,
        "exclues": B.R204}


def troisieme_vendredi(seances):
    """Les échéances mensuelles, par le calendrier de la bourse. ① RÔLE — une seconde définition. ② CONTEXTE D'APPEL — `lent`.
    ③ ENTRÉE — `seances`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : un ensemble de dates. [rend: 1] ⑥ TRAITEMENT — le 3e
    vendredi de chaque mois ; si la bourse est fermée, la dernière séance d'avant. ⑦ UNITÉ — — ⑧ POURQUOI — le module calcule
    Pâques ; ici on regarde les séances tenues. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    import calendar
    rendu = set()
    for a, mois in sorted({(int(d[:4]), int(d[5:7])) for d in seances}):
        v = "%04d-%02d-%02d" % (a, mois, [s[4] for s in calendar.monthcalendar(a, mois) if s[4]][2])
        rendu.add(max((d for d in seances if d <= v), default=v) if v <= seances[-1] else v)
    return rendu


def lent(cases, debut, seances, r):
    """L'état de chaque soir, lu dans la table. ① RÔLE — le calcul lent. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `cases`,
    `debut`, `seances`, `r` : voir le banc. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux ou None par séance.
    [rend: 1] ⑥ TRAITEMENT — pour le rang, trier la fenêtre et lire le volume qui ferme la part ; pour la moyenne, sommer en
    nombres entiers. ⑦ UNITÉ — — ⑧ POURQUOI — trier n'est pas compter. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
    [sort: non]
    """
    from fractions import Fraction as Q
    n, ech, rendu = r["periode"], lent.echeances.setdefault(seances[-1], None) or troisieme_vendredi(seances), []
    lent.echeances[seances[-1]] = ech
    prix = [Q(b["close"]) if b else None for b in cases] if r["tendance"] else None
    for k, b in enumerate(cases):
        w = float(b["volume"] or 0) if b else 0
        if not w:
            rendu.append(None)
            continue
        e = True
        if r["part"]:
            l = sorted((float(x["volume"]) for x in cases[max(debut[k], k - n + 1):k + 1] if x and x["volume"]), reverse=True)
            e = None if k + 1 < n or len(l) * 100 < n * 95 else w >= l[int(len(l) * r["part"] + 1e-9) - 1]
        if e and r["fois"]:
            l = [float(x["volume"]) for x in cases[max(debut[k], k - n):k] if x and x["volume"]]
            e = None if k < n or len(l) * 100 < n * 95 else w * len(l) >= r["fois"] * sum(l)
        if e and r["hausse"]:
            a = cases[k - 1] if k > debut[k] else None
            e = None if a is None else b["close"] - a["close"] >= r["hausse"] * a["close"] - 1e-9
        if e and r["echeances"] == "ecartees":
            e = seances[k] not in ech
        if e and r["tendance"]:
            l = [p for p in prix[max(debut[k], k - r["tendance"] + 1):k + 1] if p]
            e = None if k + 1 < r["tendance"] or len(l) * 100 < r["tendance"] * 95 else prix[k] * len(l) > sum(l)
        rendu.append(e)
    return rendu


lent.echeances = {}


def mains(m, J, cours):
    """Les cas à la main. ① RÔLE — E3. ② CONTEXTE D'APPEL — le banc. ③ ENTRÉE — `m` : le module · `J` · `cours`. ④ CONDITIONS
    D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des (nom, obtenu, attendu). [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
    """
    def cas(volumes, clotures=None, **r):
        """Les rangs de séance signalés sur A, à côté de Z qui a tous ses cours ; clôture None = pas de cours. ① RÔLE — un cas. ② CONTEXTE D'APPEL — `mains`. ③ ENTRÉE — `volumes`,
        `clotures`, `r` : les réglages changés. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : les rangs. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        j = B.jours(len(volumes))
        a = [{"date": d, "close": c, "volume": w} for d, c, w in zip(j, clotures or [10.0] * len(volumes), volumes) if c]
        z = [{"date": d, "close": 1.0, "volume": 1} for d in j]
        g = m["signaux_volume_exceptionnel"](a, B.marche_de(J, {"A": a, "Z": z}).pour("A"), **dict(V50, echeances="gardees", exclues=[], **r))
        return [j.index(a[x["i"]]["date"]) for x in g]
    p, fois = list(range(100, 149)), {"part": 0, "fois": 3, "periode": 2, "presence": 1}
    x = [("5e sur 50 : signal", cas(p + [144.5]), [49]), ("6e sur 50 : rien", cas(p + [143.5]), []),
         ("49 séances : rien", cas(p[1:] + [999]), []),
         ("trois volumes vides sur 50 : rien", cas([0, "", None] + p[3:] + [999]), []),
         ("deux vides : il faut être 4e sur 48", [cas([0, ""] + p[2:] + [145.5]), cas([0, ""] + p[2:] + [144.5])], [[49], []]),
         ("3 fois la moyenne des 2 d'avant, pile", cas([10, 20, 45], **fois), [2]),
         ("un peu moins", cas([10, 20, 44], **fois), []),
         ("hausse de 5 % pile", cas([10, 10, 30], [100, 100, 105], hausse=0.05, **fois), [2]),
         ("hausse de 4,9 %", cas([10, 10, 30], [100, 100, 104.9], hausse=0.05, **fois), []),
         ("+10 %, mais la veille n'a pas de cours : ce n'est pas le bond d'un jour",
          cas([10, 10, 30], [100, None, 110], hausse=0.05, **dict(fois, presence=0.5)), []),
         ("la même hausse avec un cours la veille", cas([10, 10, 30], [100, 100, 110], hausse=0.05, **dict(fois, presence=0.5)), [2]),
         ("au-dessus de la moyenne 3", cas([10, 10, 30], [100, 100, 101], tendance=3, **fois), [2]),
         ("sous la moyenne 3", cas([10, 10, 30], [100, 120, 101], tendance=3, **fois), [])]
    s = [b for b in cours["VIVENDI" if "VIVENDI" in cours else "TOTALENERGIES"] if b["date"] <= "2002-12-31"][-120:]
    attendus = [b["date"] for k, b in enumerate(s) if k >= 49 and sum(q["volume"] > b["volume"] for q in s[k - 49:k + 1]) < 5]
    g = m["signaux_volume_exceptionnel"](s, B.marche_de(J, {"A": s}).pour("A"), **dict(V50, echeances="gardees", exclues=[]))
    return x + [("120 vraies séances, fin 2002", [s[q["i"]]["date"] for q in g], attendus or "aucun cas")]


CAS = [{"fiche": "VOLUME-FORT-50", "fonction": "signaux_volume_exceptionnel", "reglages": V50, "lent": lent, "achats": (15378, "a68d68dc58ede378")},
       {"fiche": "BOND-GROS-VOLUME", "fonction": "signaux_volume_exceptionnel", "reglages": BOND, "lent": lent, "achats": (145, "24e41053a6fff240"),
        "large": {"hausse": 0.01, "fois": 1.5, "tendance": 0}}]
REFUS = [{"periode": 1}, {"part": 10}, {"part": 0, "fois": 0}, {"part": 0, "fois": 0.5}, {"hausse": 5}, {"tendance": -1},
         {"echeances": "oui"}, {"fois": True}]
SABOTAGES = {
    "S1 un rang de trop": ("if w > soir) + 1 > part", "if w > soir) > part", "E3", "VOLUME-FORT-50"),
    "S2 les volumes faibles": ("if w > soir) + 1 > part", "if w < soir) + 1 > part", "E3", "VOLUME-FORT-50"),
    "S3 fenêtre trop courte": ("seances, periode, presence) if k >= 0", "seances, periode - 1, presence) if k >= 0", "E1", "VOLUME-FORT-50"),
    "S4 volumes vides comptés présents": ("len(lus) >= presence * periode - F.TOLERANCE", "lus", "E3", "VOLUME-FORT-50"),
    "S5 échéances gardées": ('if echeances == "ecartees" and', "if False and", "E1", "VOLUME-FORT-50"),
    "S6 le soir du bond dans sa moyenne": ("volumes(k - 1, seances[:-1])", "volumes(k, seances)", "E3", "BOND-GROS-VOLUME"),
    "S7 hausse non exigée": ("return not hausse or serie", "return True or serie", "E3", "BOND-GROS-VOLUME"),
    "S8 sous la moyenne 200": ("serie.close[k] > m\n", "serie.close[k] < m\n", "E3", "BOND-GROS-VOLUME"),
    "S10 la veille sans cours admise": ("if not k or len(seances) < 2 or serie.dates[k - 1] != seances[-2]:", "if not k:", "E3", "BOND-GROS-VOLUME"),
    "S9 lit le volume du lendemain": ("soir = serie.volume[k]", "soir = serie.volume[min(k + 1, len(serie.volume) - 1)]", "E4", "VOLUME-FORT-50"),
}


if __name__ == "__main__":
    sys.exit(B.jouer(sys.argv, __doc__, MODULE, CAS, mains, REFUS, SABOTAGES))
