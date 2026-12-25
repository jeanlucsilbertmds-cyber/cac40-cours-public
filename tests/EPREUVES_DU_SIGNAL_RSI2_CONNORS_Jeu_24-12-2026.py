#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_RSI2_CONNORS_Jeu_24-12-2026.py — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_RSI2_CONNORS.py aux réglages de la fiche CONNORS-RSI2-SOUS5, lus au
registre : le signal du module est comparé à un second calcul, écrit ici en fractions exactes, sur les vrais cours du
fichier maître (R-732) ; puis les bords ; puis les sabotages. Depuis le 25-12-2026 (A-1656) : le réglage `achat` = « etat »,
la règle du livre (acheter tant que le RSI est sous le seuil), et la preuve que sans lui rien ne change.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_RSI2_CONNORS_Jeu_24-12-2026.py <racine> [--saboter]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée ; ses donnees/cours_maitre.csv et son registre des stratégies.
④ CONDITIONS D'ENTRÉE — La fiche est au registre.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage.
⑥ TRAITEMENT — les épreuves ; puis, par sabotage, le module changé en mémoire et les mêmes épreuves.
⑦ UNITÉ — RSI de 0 à 100 ; des séances.
⑧ POURQUOI — Le module n'avait pas d'épreuve à lui, seulement un cas dans celle du signal nommé (R-731).
⑨ CE QUI CLOCHE — N'éprouve pas que la définition de Wilder soit celle du livre : question ouverte, écrite dans la fiche.
⑩ EFFET — Lit seulement.
⑪ TERMINAISON — Boucles bornées par le nombre de séances. [sort: oui — code]
"""
import csv
import json
import os
import sys
from fractions import Fraction

FICHE, MODULE = "CONNORS-RSI2-SOUS5", "programmes/MODULE_SIGNAL_RSI2_CONNORS.py"
# nom : (texte du module, remplaçant)
SABOTAGES = {
    "S1 seuil compris": ("and r < seuil):", "and r <= seuil):"),
    "S2 état au lieu du passage": ("rv >= seuil and ", ""),
    "S3 moyenne d'une séance trop courte": ("sum(clotures[i - tendance + 1:i + 1]) / tendance", "sum(clotures[i - tendance + 2:i + 1]) / (tendance - 1)"),
    "S4 sous la moyenne": ("clotures[i] <= sum", "clotures[i] >= sum"),
    "S5 lissage oublié": ("(mb * (periode - 1) + baisses[k]) / periode", "baisses[k]"),
    "S6 séance d'avant la moyenne admise": ("if i + 1 < tendance:", "if i + 2 < tendance:"),
    "S7 état : seuil compris": ("r is None or r >= seuil", "r is None or r > seuil"),
    "S8 état joué comme un passage": ('if achat == "etat":', "if False:"),
    "S9 l'état devient le réglage par défaut": ('tendance, achat="passage"):\n    """Rend les séances', 'tendance, achat="etat"):\n    """Rend les séances'),
    "S10 un mot inconnu accepté": ("if achat not in ACHATS_ADMIS:", "if False:"),
}


def temoin(clotures, periode, seuil, tendance, etat=False):
    """Le second calcul, en fractions exactes. [rend: 1] ①–⑪ : les rangs signalés ; `clotures` : des Fraction. [sort: non]"""
    rsi, h, b = [None] * len(clotures), Fraction(0), Fraction(0)
    for k in range(1, len(clotures)):
        d = clotures[k] - clotures[k - 1]
        hausse, baisse = max(d, Fraction(0)), max(-d, Fraction(0))
        if k <= periode:
            h, b = h + hausse / periode, b + baisse / periode
        else:
            h, b = h + (hausse - h) / periode, b + (baisse - b) / periode
        if k >= periode and h + b:
            rsi[k] = 100 * h / (h + b)
    return [i for i in range(max(1, tendance - 1), len(clotures))
            if rsi[i] is not None and rsi[i] < seuil and (etat or rsi[i - 1] is not None and seuil <= rsi[i - 1])
            and clotures[i] * tendance > sum(clotures[i - tendance + 1:i + 1])]


def eprouver(code, series, reglages):
    """Joue les épreuves sur un texte de module. [rend: 1] ①–⑪ : {nom : (vrai si tenu, détail)}. [sort: non]"""
    m = {}
    exec(compile(code, MODULE, "exec"), m)

    def signaux(clotures, *regles):
        """Les rangs signalés. [rend: 1] ①–⑪ : appelle le module. [sort: non]"""
        return [s["i"] for s in m["signaux_rsi2"]([{"close": c} for c in clotures], *regles)]
    regles = [reglages[c] for c in ("periode", "seuil", "tendance")]
    res, attendus, ecarts = {}, 0, []
    for v, l in series.items():
        t = temoin([Fraction(c) for c in l], *regles)
        attendus += len(t)
        if signaux([float(c) for c in l], *regles) != t:
            ecarts.append(v)
    res["R1 vrais cours : le module rend les signaux du second calcul"] = (
        attendus > 100 and not ecarts, "%d valeurs, %d signaux, valeurs en écart %s" % (len(series), attendus, ecarts))
    main = m["rsi_wilder"]([10, 11, 10, 9], 2)
    res["R2 RSI à la main sur 10, 11, 10, 9"] = (main == [None, None, 50.0, 25.0], main)
    x = [signaux([10, 11, 10, 9], 2, s, 0) for s in (25, 25.0001)]
    res["R3 pile au seuil : pas d'achat"] = (x == [[], [3]], x)
    x = [signaux([5.0] * 300, *regles), signaux([], *regles), signaux([5.0], *regles)]
    res["R4 série plate, vide, d'une séance : aucun signal"] = (x == [[], [], []], x)
    monte = [100.0, 101.0, 103.0]
    x = [signaux(monte + [102.0], 2, 90, n) for n in (4, 5)]
    res["R5 moyenne : jouée dès que ses séances y sont, pas avant"] = (x == [[3], []], x)
    memoire = m["memoire_signaux_rsi2"](*regles)
    longue = [float(c) for c in max(series.values(), key=len)]
    vus, faux = set(signaux(longue, *regles)), 0
    for i in range(memoire - 1, len(longue)):
        faux += (i in vus) != (memoire - 1 in signaux(longue[i - memoire + 1:i + 1], *regles))
    res["R6 mémoire déclarée : la décision ne change pas avec ces seules séances"] = (
        memoire == regles[2] and not faux, "%d séances, %d décisions, %d différentes" % (memoire, len(longue) - memoire + 1, faux))
    attendus = passages = 0
    ecarts = []
    for v, l in series.items():
        t, x = temoin([Fraction(c) for c in l], *regles, etat=True), signaux([float(c) for c in l], *regles, "etat")
        p = signaux([float(c) for c in l], *regles, "passage")
        attendus, passages = attendus + len(t), passages + len(p)
        if x != t or not set(p) <= set(x) or p != signaux([float(c) for c in l], *regles):
            ecarts.append(v)
    res["R7 achat « etat » : le second calcul ; il contient tous les passages ; sans le réglage, le passage"] = (
        attendus > passages > 100 and not ecarts, "%d achats en état, %d au passage, valeurs en écart %s" % (attendus, passages, ecarts))
    x = [signaux([10, 11, 10, 9, 9.5], 2, s, 0, "etat") for s in (25, 25.0001, 60)]
    res["R8 état à la main : pile au seuil, pas d'achat ; deux soirs de suite, deux achats"] = (x == [[], [3], [2, 3, 4]], x)
    leve = []
    for mot in ("état", "", None, True):
        try:
            signaux([1.0, 2.0, 3.0], *regles, mot)
        except ValueError:
            leve.append(mot)
    res["R9 un mot inconnu est refusé"] = (len(leve) == 4, leve)
    return res


def main(argv):
    """La ligne de commande. [rend: 1] ①–⑪ : voir USAGE et ⑤ de l'en-tête. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1:
        print(__doc__)
        return 2
    sys.path.insert(0, os.path.join(pos[0], "programmes"))
    import CONTRATS_DES_FICHIERS as C
    fiche = C.fiches_du_registre(os.path.join(pos[0], C.REGISTRE_DES_STRATEGIES))[FICHE]
    reglages, series = json.loads(fiche["reglages_signal"]), {}
    with open(os.path.join(pos[0], "donnees", "cours_maitre.csv"), encoding="utf-8-sig") as fh:
        for l in csv.DictReader(fh):
            series.setdefault(l["valeur"], []).append(l["close"])
    with open(os.path.join(pos[0], *fiche["module_signal"].split("/")), encoding="utf-8") as fh:
        code = fh.read()
    print("fiche %s : %s %s" % (FICHE, fiche["fonction_signal"], reglages))
    res = eprouver(code, series, reglages)
    for nom, (tenu, detail) in res.items():
        print("  %s %s — %s" % ("VERT " if tenu else "ROUGE", nom, detail))
    mauvais = [n for n, (tenu, _d) in res.items() if not tenu]
    for nom, (avant, apres) in SABOTAGES.items() if "--saboter" in argv else ():
        if code.count(avant) != 1:
            raise ValueError("%s : texte trouvé %d fois" % (nom, code.count(avant)))
        rouges = [n.split()[0] for n, (tenu, _d) in eprouver(code.replace(avant, apres), series, reglages).items() if not tenu]
        print("  %s %s — %s" % ("MORD       " if rouges else "NE MORD PAS", nom, " · ".join(rouges)))
        mauvais += [] if rouges else [nom]
    print("VERDICT : %s" % ("conforme" if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
