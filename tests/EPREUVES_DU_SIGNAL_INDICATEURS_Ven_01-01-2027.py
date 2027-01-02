#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_INDICATEURS_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_INDICATEURS.py, le module commun à dix-huit anciennes stratégies (flux
d'argent, survente, MFI, variation sur dix jours, volume cumulé), aux réglages de leurs fiches. Les vrais cours sont ceux du
témoin des 20 ans, COUPÉS AU 12-10-2018, dernière séance avant l'examen (R-505) : rien d'après n'est regardé.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_INDICATEURS_Ven_01-01-2027.py <racine> [--fiches=<csv>] [--saboter]
  --fiches : lire les dix-huit fiches dans ce tableau (mêmes colonnes) tant qu'elles ne sont pas au registre des stratégies.

LES ÉPREUVES
  I1 vrais cours : pour six actions (deux avec --saboter), chaque fiche rend les signaux d'un second calcul, lent, écrit ici
     avec ses propres formules et ses propres seuils : une fiche mal remplie rougit aussi.
  I2 vrais cours, toutes les actions : le nombre d'achats de chaque fiche et l'empreinte de leur liste, figés le 01-01-2027.
  I3 à la main : chaque indicateur sur deux à quatre séances ; et deux vraies suites de cours de Vinci, le 08-10-2009
     (variation sur 10 séances) et le 13-08-2009 (volume cumulé), posées à la main.
  I4 le seuil : pile dessus, la veille ou le jour, ne déclenche pas un passage ; un stochastique de 20 exactement, que le calcul
     rend à 19,999999999999186, n'est pas « sous 20 ».
  I5 pas d'avenir : les cours coupés à trois soirs rendent exactement les signaux passés ; et la série réduite à la mémoire
     déclarée donne la même décision, à des soirs de signal et à des soirs répartis.
  I6 les banques : les clés `exclues` de chaque fiche sont celles de BNP, GLE, ACA et CS (R-204) ; aucune ne signale.
  I7 `premier_soir` : un état qui dure trois soirs signale trois fois, ou une seule.
  I9 L'EXEMPLE DE CHAQUE MODULE DE SIGNAL DU DÉPÔT (DR-1, 02-01-2027), pas seulement de celui-ci : lu par le lecteur même de
     l'épreuve « ne voit pas l'avenir », il est écrit une seule fois, sur une seule ligne, complet (la fonction et sa mémoire
     l'acceptent), et c'est celui d'une fiche dès qu'une fiche nomme cette fonction ; une fonction sans fiche, ou un module
     sans exemple que ses fiches font jouer, est NOMMÉ. Sinon
     cette épreuve joue un signal que personne n'emploie, ou ne peut pas le jouer du tout. Contre-essais : l'exemple d'avant la
     correction, écrit sur deux lignes ; un exemple d'aucune fiche ; un réglage oublié.
  I8 réglages, dates, cours et volumes mal formés : ValueError ; le juge accepte les dix-huit fiches.
LES SABOTAGES (--saboter) — chacun change le module en mémoire ; l'épreuve NOMMÉE doit rougir. I2 n'y est pas rejouée.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée, avec son témoin des 20 ans, son référentiel et son registre des stratégies.
④ CONDITIONS D'ENTRÉE — Les dix-huit fiches au registre, ou `--fiches`.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage.
⑥ TRAITEMENT — les épreuves ; puis, par sabotage, le module changé en mémoire et les mêmes épreuves, en petit.
⑦ UNITÉ — Euros ; titres ; séances.
⑧ POURQUOI — R-731, R-732. Le fichier maître (2024 et après) n'est pas lu : il est après la date d'examen.
⑨ CE QUI CLOCHE — Le second calcul est du même auteur que le module ; il ne couvre que six actions ; les comptes figés d'I2 viennent du
  module lui-même (second calcul joué une fois sur les 75 actions le 01-01-2027, à part). Dans I1 et I2, les colonnes
  d'une même série sont gardées d'une fiche à l'autre, pour tenir en moins d'une minute.
⑩ EFFET — Lit seulement.
⑪ TERMINAISON — Boucles bornées par le nombre de séances. [sort: oui — code]
"""
import ast
import csv
import hashlib
import importlib.util
import inspect
import json
import os
import re
import statistics
import sys
import tempfile
import types

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("epreuve_retour_moyenne", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py"))
commun = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(commun)

MODULE, FIN, CHAUFFE = "programmes/MODULE_SIGNAL_INDICATEURS.py", commun.FIN, 100
# fiche : (règle du second calcul, achats, début de l'empreinte de leur liste)
FICHES = {
    "FLUX20-BANDE-BASSE": (lambda x, t: x.passe("cmf20", t, 0) and x.cote(x.c[t], 1.02 * x.bande(t)[0]) < 0, 963, "7bd27c32ff3c5482"),
    "FLUX14-CCI-SOUS-75": (lambda x, t: x.passe("cmf14", t, 0) and x.cote(x.cci(t, 14), -75) < 0, 1444, "3a9f5e8511c5abbf"),
    "FLUX14-MFI-BAS": (lambda x, t: x.passe("cmf14", t, 0) and x.cote(x.mfi(t, 10), 35) < 0, 1174, "6af62fd27097c9eb"),
    "FLUX20-CCI-SOUS-50": (lambda x, t: x.passe("cmf20", t, 0) and x.cote(x.cci(t, 20), -50) < 0, 1718, "d0cab74031534268"),
    "FLUX20-DEMARKER-BAS": (lambda x, t: x.passe("cmf20", t, 0) and x.cote(x.demarker(t, 14), 0.30) < 0, 736, "60f4753258d9d68b"),
    "BOLLINGER-TRES-BAS": (lambda x, t: x.bande(t)[0] < x.bande(t)[1] and x.cote(
        x.c[t] - x.bande(t)[0], 0.05 * (x.bande(t)[1] - x.bande(t)[0])) < 0, 12499, "ce593a17d7f01006"),
    "BANDE-BASSE-TOUCHEE": (lambda x, t: x.cote(x.b[t], x.bande(t)[0]) <= 0 < x.cote(x.c[t], x.bande(t)[0]), 9664, "34dd73896c2c4293"),
    "FLUX14-SEUL": (lambda x, t: x.passe("cmf14", t, 0), 8130, "b6070e2372464519"),
    "CCI20-REMONTE-100": (lambda x, t: x.passe("cci20", t, -100), 7064, "96935ab58e6eeeee"),
    "DOUBLE-SURVENTE-14": (lambda x, t: x.cote(x.k(t), 20) < 0 and x.cote((x.k(t) + x.k(t - 1) + x.k(t - 2)) / 3, 20) < 0
                     and x.cote(x.rsi[t], 35) < 0, 9930, "037cb1b96456b001"),
    "FLUX14-BANDE-BASSE": (lambda x, t: x.passe("cmf14", t, 0) and x.cote(x.c[t], x.bande(t)[0]) < 0, 121, "e6f6a5a09833e9ce"),
    "OBV-MONTE-COURS-BAISSE": (lambda x, t: x.obv[t] > x.obv[t - 5] and x.c[t] < x.c[t - 5], 12009, "cf73d94e6e11cc43"),
    "MFI14-REMONTE-20": (lambda x, t: x.passe("mfi14", t, 20), 1274, "61989bb8d02a625b"),
    "VARIATION10-POSITIVE": (lambda x, t: x.c[t - 1] < x.c[t - 11] and x.c[t] > x.c[t - 10], 10482, "0a4b5e37e5e74926"),
    "FLUX20-SEUL": (lambda x, t: x.passe("cmf20", t, 0), 6767, "6e5776e97b784aa7"),
    "FLUX20-MACD-NEGATIF": (lambda x, t: x.passe("cmf20", t, 0) and x.macd(t) < 0, 2770, "7ab544d0c18c788e"),
    "FLUX20-RSI-SOUS-35": (lambda x, t: x.passe("cmf20", t, 0) and x.cote(x.rsi[t], 35) < 0, 176, "db1afa14569c7cf1"),
    "FLUX20-STOCHASTIQUE-BAS": (lambda x, t: x.passe("cmf20", t, 0) and x.cote(x.k(t), 40) < 0, 1692, "ffd983381539ee41"),
}
# nom : (texte du module, remplaçant, épreuve qui doit rougir)
SABOTAGES = {
    "S1 le jour pile au seuil admis": ("v[t - 1] < x < v[t]", "v[t - 1] < x <= v[t]", "I4"),
    "S2 la veille pile au seuil admise": ("v[t - 1] < x < v[t]", "v[t - 1] <= x < v[t]", "I4"),
    "S3 passage vers le bas": ("v[t - 1] < x < v[t]", "v[t - 1] > x > v[t]", "I1"),
    "S4 position au lieu de passage": ("v[t - 1] < x < v[t]", "x < v[t]", "I1"),
    "S5 états oubliés": ("compare(v[t], x) for v, compare, x in tenus", "True for v, compare, x in tenus", "I1"),
    "S6 états de la veille": ("all(v[t] is not None and compare(v[t], x)", "all(v[t - 1] is not None and compare(v[t - 1], x)", "I1"),
    "S7 lit la séance suivante": ("fenetre = valeurs[t - n + 1:t + 1]", "fenetre = valeurs[t - n + 2:t + 2]", "I5"),
    "S8 seuil sans arrondi": ("round(x, DECIMALES)", "x", "I4"),
    "S9 chauffe oubliée": ("range(max(1, chauffe), ", "range(1, ", "I1"),
    "S10 banques non exclues": ("    if marche.valeur in exclues:\n        return []\n", "", "I6"),
    "S11 premier soir ignoré": (" and not (premier_soir and vrai(t - 1))", "", "I7"),
    "S12 MFI sur la clôture": ("typique = [(h + b + c) / 3 for", "typique = [c for", "I3"),
    "S13 DeMarker sur les plus bas inversés": ("max(b[t - 1] - b[t], 0.0)", "max(b[t] - b[t - 1], 0.0)", "I3"),
    "S14 écart-type divisé par n − 1": ("for c in f) / n)\n        return", "for c in f) / (n - 1))\n        return", "I3"),
    "S15 volume cumulé sans les baisses": ("v * ((x > y) - (x < y))", "v * (x > y)", "I3"),
    "S16 variation d'une séance trop courte": ('_fenetres(s["close"], n + 1, lambda f: 100.0', '_fenetres(s["close"], n, lambda f: 100.0', "I3"),
    "S17 MACD sans lissage final": ("_ELAN.macd(s[\"close\"], rapide, lente, signal)", "_ELAN.macd(s[\"close\"], rapide, lente, 1)", "I3"),
    "S18 mémoire d'une séance trop courte": ("[INDICATEURS[c[0]][2](*c[1]) + 1 for", "[INDICATEURS[c[0]][2](*c[1]) for", "I5"),
    "S19 cours nul admis": (' or x == 0 and c != "volume"', "", "I8"),
    "S20 aucune condition admise": (" or not passages + etats:", ":", "I8"),
}


class Lent:
    """Un morceau de série et ses indicateurs, recalculés par d'autres formules que celles du module.

    ① RÔLE — La référence indépendante d'I1. ② CONTEXTE D'APPEL — `eprouver`. ③ ENTRÉE — `serie` : un morceau sans trou.
    ④ CONDITIONS D'ENTRÉE — Plus de CHAUFFE séances. ⑤ SORTIE — L'objet. [rend: 0]
    ⑥ TRAITEMENT — sommes de Wilder à l'ancienne (somme − somme ÷ 14 + valeur du jour) ; MACD par poids explicites ; écart-type
      par le module statistics ; volume cumulé depuis l'origine ; le reste séance par séance. Un écart au seuil de moins d'un
      dix-millionième compte pour une égalité.
    ⑦ UNITÉ — Euros, titres. ⑧ POURQUOI — Deux chemins différents vers le même nombre. ⑨ CE QUI CLOCHE — Même auteur.
    ⑩ EFFET — Garde ses résultats. ⑪ TERMINAISON — Rend la main. [sort: non]
    """

    def __init__(self, serie):
        """Lit la série. ① RÔLE — construire. ② CONTEXTE D'APPEL — `eprouver`. ③ ENTRÉE — `self` · `serie`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — colonnes, RSI, volume cumulé, MACD.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]
        """
        self.h, self.b, self.c, self.v = ([float(x[q]) for x in serie] for q in ("high", "low", "close", "volume"))
        self.garde, n, c = {}, len(serie), self.c
        self.rsi, haut, bas = [None] * n, 0.0, 0.0
        for t in range(1, n):
            garde = 1.0 if t <= 14 else 13 / 14
            haut, bas = haut * garde + max(0.0, c[t] - c[t - 1]), bas * garde + max(0.0, c[t - 1] - c[t])
            if t >= 14 and haut + bas > 0:
                self.rsi[t] = 100 * haut / (haut + bas)
        self.obv = [0.0]
        for t in range(1, n):
            self.obv.append(self.obv[-1] + (self.v[t] if c[t] > c[t - 1] else -self.v[t] if c[t] < c[t - 1] else 0.0))
        self.ecart = [self.lisse(c, t, 12) - self.lisse(c, t, 26) for t in range(n)]

    @staticmethod
    def lisse(x, t, n):
        """La moyenne exponentielle au rang t. ① RÔLE — MACD. ② CONTEXTE D'APPEL — `__init__`, `macd`. ③ ENTRÉE — la liste, le
        rang, la durée. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — 400 poids, puis le départ.
        ⑦ UNITÉ — — ⑧ POURQUOI — sans récurrence. ⑨ CE QUI CLOCHE — au-delà de 400 séances, le reste pèse 4e-14.
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        a, somme, poids = 2 / (n + 1), 0.0, 1.0
        for q in range(t, max(0, t - 400), -1):
            somme, poids = somme + poids * a * x[q], poids * (1 - a)
        return somme + poids * x[max(0, t - 400)]

    def macd(self, t):
        """L'histogramme au rang t. ① RÔLE — C-185. ② CONTEXTE D'APPEL — FICHES. ③ ENTRÉE — `t`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — euros. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        return self.ecart[t] - self.lisse(self.ecart, t, 9)

    @staticmethod
    def cote(x, seuil):
        """−1 dessous, 0 pile, +1 au-dessus. ① RÔLE — le seuil. ② CONTEXTE D'APPEL — FICHES, `passe`. ③ ENTRÉE — `x`, `seuil`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur ; 0 si `x` n'existe pas. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        return 0 if x is None or abs(x - seuil) < 1e-7 else 1 if x > seuil else -1

    def passe(self, nom, t, seuil):
        """Dit si l'indicateur vient de passer au-dessus. ① RÔLE — les passages. ② CONTEXTE D'APPEL — FICHES. ③ ENTRÉE — `nom` :
        « cmf14 »… · `t` · `seuil`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — garde les valeurs. ⑪ TERMINAISON — rend. [sort: non]
        """
        for q in (t - 1, t):
            if (nom, q) not in self.garde:
                self.garde[nom, q] = getattr(self, nom[:-2])(q, int(nom[-2:]))
        return self.cote(self.garde[nom, t - 1], seuil) < 0 < self.cote(self.garde[nom, t], seuil)

    def cmf(self, t, n):
        """Le flux d'argent. ① RÔLE — CMF. ② CONTEXTE D'APPEL — `passe`. ③ ENTRÉE — `t`, `n`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — (2 × clôture − haut − bas) ÷ (haut − bas), pondéré par le volume, sans
        les séances figées. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        q = [i for i in range(t - n + 1, t + 1) if self.h[i] != self.b[i]]
        volume = sum(self.v[i] for i in q)
        return sum(self.v[i] * (2 * self.c[i] - self.h[i] - self.b[i]) / (self.h[i] - self.b[i]) for i in q) / volume if volume else None

    def typique(self, i):
        """Le prix typique. ① RÔLE — CCI, MFI. ② CONTEXTE D'APPEL — `cci`, `mfi`. ③ ENTRÉE — `i`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — euros. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        return (self.h[i] + self.b[i] + self.c[i]) / 3

    def cci(self, t, n):
        """L'écart à la moyenne. ① RÔLE — CCI. ② CONTEXTE D'APPEL — FICHES, `passe`. ③ ENTRÉE — `t`, `n`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur, 0 si tout est figé. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        x = [self.typique(i) for i in range(t - n + 1, t + 1)]
        ecart = sum(abs(y - sum(x) / n) for y in x) / n
        return (x[-1] - sum(x) / n) / (0.015 * ecart) if ecart else 0.0

    def mfi(self, t, n):
        """La force avec volumes. ① RÔLE — MFI. ② CONTEXTE D'APPEL — FICHES, `passe`. ③ ENTRÉE — `t`, `n`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur ou None. [rend: 1] ⑥ TRAITEMENT — 100 − 100 ÷ (1 + hausses ÷ baisses). ⑦ UNITÉ — —
        ⑧ POURQUOI — la forme d'origine. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        plus = moins = 0.0
        for i in range(t - n + 1, t + 1):
            x, y = self.typique(i), self.typique(i - 1)
            plus, moins = plus + (x * self.v[i] if x > y else 0), moins + (x * self.v[i] if x < y else 0)
        return 100 - 100 / (1 + plus / moins) if moins else 100.0 if plus else None

    def demarker(self, t, n):
        """Le DeMarker, de 0 à 1. ① RÔLE — C-45. ② CONTEXTE D'APPEL — FICHES. ③ ENTRÉE — `t`, `n`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur ou None. [rend: 1] ⑥ TRAITEMENT — deux moyennes. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        j = range(t - n + 1, t + 1)
        haut = sum(self.h[i] - self.h[i - 1] for i in j if self.h[i] > self.h[i - 1]) / n
        bas = sum(self.b[i - 1] - self.b[i] for i in j if self.b[i] < self.b[i - 1]) / n
        return haut / (haut + bas) if haut + bas else None

    def k(self, t):
        """Le stochastique %K(14). ① RÔLE — C-55, C-187. ② CONTEXTE D'APPEL — FICHES. ③ ENTRÉE — `t`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur ; un nombre énorme si la fourchette est nulle. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI —
        ne jamais être « sous » un seuil. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        haut, bas = max(self.h[t - 13:t + 1]), min(self.b[t - 13:t + 1])
        return 100 - 100 * (haut - self.c[t]) / (haut - bas) if haut > bas else 1e9

    def bande(self, t):
        """Les bandes de Bollinger (20, 2). ① RÔLE — C-37, C-47, C-49, C-60. ② CONTEXTE D'APPEL — FICHES. ③ ENTRÉE — `t`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — statistics. ⑦ UNITÉ — euros. ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — garde. ⑪ TERMINAISON — rend. [sort: non]
        """
        if t not in self.garde:
            f = self.c[t - 19:t + 1]
            m, e = statistics.fmean(f), statistics.pstdev(f)
            self.garde[t] = (m - 2 * e, m + 2 * e)
        return self.garde[t]


def eprouver(code, J, cours, lecture, mnemo, fiches, racine, petit):
    """Joue I1 à I8 sur un texte de module.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `main`, une fois par texte (vrai ou saboté).
    ③ ENTRÉE — `code` · `J`, `cours`, `lecture`, `mnemo` : voir `lire_les_cours` · `fiches` : {identifiant : fiche} · `racine` ·
      `petit` : vrai pour un sabotage (deux actions, sans I2).
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom : (vrai si tenu, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le texte. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    m = {"__file__": os.path.join(racine, MODULE), "__name__": "signal_eprouve"}
    exec(compile(code, MODULE, "exec"), m)
    f, memoire, r = m["signaux_indicateurs"], m["memoire_signaux_indicateurs"], {}
    reg = {n: json.loads(x["reglages_signal"]) for n, x in fiches.items()}
    vu = lambda v: types.SimpleNamespace(valeur=v)
    libres = sorted((v for v in cours if v not in set(sum((x["exclues"] for x in reg.values()), []))), key=lambda v: (-len(cours[v]), v))
    choisies = libres[:2] if petit else libres[:60:10]
    joues = {v: J.couper_aux_trous(cours[v], lecture["trous"].get(v, [])) for v in (choisies if petit else cours)}
    gardes, d_origine = {id(x): None for s in joues.values() for x in s}, m["_colonnes"]

    def colonnes(serie):
        """Garde les colonnes des séries connues. ① RÔLE — ne pas recalculer un indicateur pour chaque fiche. ② CONTEXTE D'APPEL —
        le module. ③ ENTRÉE — `serie`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — garde. ⑪ TERMINAISON — rend. [sort: non]
        """
        if id(serie) not in gardes:
            return d_origine(serie)
        gardes[id(serie)] = gardes[id(serie)] or d_origine(serie)
        return gardes[id(serie)]
    m["_colonnes"] = colonnes
    signaux = {n: {v: [[x["i"] for x in f(s, vu(v), **reg[n])] for s in joues[v]] for v in joues} for n in reg}
    ecarts, vus = [], 0
    for v in choisies:
        for k, s in enumerate(joues[v]):
            if len(s) > CHAUFFE:
                lent = Lent(s)
                for n, (regle, _a, _e) in FICHES.items():
                    attendus = [t for t in range(CHAUFFE, len(s)) if regle(lent, t)]
                    vus += len(attendus)
                    faux = set(attendus) ^ set(signaux[n][v][k])
                    ecarts += [(n, v, s[t]["date"]) for t in sorted(faux)]
    r["I1 vrais cours : les signaux du second calcul"] = (
        not ecarts and vus > 1000, "%d actions, %d signaux, %d écart(s) %s" % (len(choisies), vus, len(ecarts), ecarts[:2]))
    if not petit:
        seances = [d for d in lecture["seances"] if d <= FIN]
        suivante, mal = dict(zip(seances, seances[1:])), {}
        for n, (_r, nombre, empreinte) in FICHES.items():
            a = sorted("%s %s" % (s[i]["date"], v) for v in joues for s, l in zip(joues[v], signaux[n][v]) for i in l
                       if s[i]["date"] in suivante and J.dans_l_indice(lecture["passages"].get(v, []), suivante[s[i]["date"]]))
            lu = (len(a), hashlib.sha256("\n".join(a).encode("utf-8")).hexdigest()[:16])
            if lu != (nombre, empreinte):
                mal[n] = lu
        r["I2 vrais cours : les achats figés"] = (not mal, "18 fiches, %d achats en tout ; différents : %s"
                                                  % (sum(x[1] for x in FICHES.values()), mal or "aucun"))
    jours = ["2001-%02d-%02d" % (1 + k // 28, 1 + k % 28) for k in range(40)]
    serie = lambda c, h=None, b=None, v=None: [
        {"date": d, "close": x, "high": y, "low": z, "volume": w}
        for d, x, y, z, w in zip(jours, c, h or c, b or c, v or [100.0] * len(c))]
    dernier = lambda nom, durees, s: m["_valeurs"](d_origine(s), nom, durees)[-1]
    rangs = lambda s, passages=(), etats=(), soir=False: [
        x["i"] for x in f(s, vu("A"), passages=list(passages), etats=list(etats), premier_soir=soir, chauffe=0, exclues=[])]
    vinci = [39.46, 38.5, 38.12, 39.45, 38.9, 38.66, 37.65, 36.9, 37.62, 38.68, 38.5, 39.25]      # du 23-09 au 08-10-2009
    vinci_5 = serie([36.31, 36.34, 35.97, 35.76, 35.91, 36.19],                                  # du 06-08 au 13-08-2009
                    v=[1887404, 1527404, 1684427, 1502488, 1431606, 1809854])
    main_ = {
        "cmf : (50 − 150) ÷ 400": (dernier("cmf", [2], serie([11, 9], [12, 12], [8, 8], [100, 300])), -0.25),
        "cci : 3 ÷ (0,015 × 2)": (dernier("cci", [3], serie([10, 11, 15])), 100),
        "mfi : 2200 ÷ 3200": (dernier("mfi", [2], serie([10, 11, 10], v=[100, 200, 100])), 68.75),
        "mfi, prix typique : 11 puis 10 alors que la clôture monte": (dernier("mfi", [1], serie([10, 11], [13, 11], [10, 8])), 0),
        "demarker : 2 ÷ 3": (dernier("demarker", [2], serie([9, 10, 9], [10, 12, 11], [8, 9.5, 8.5])), 66.666666667),
        "rsi": (dernier("rsi", [2], serie([10, 11, 10, 9])), 25),
        "%D : (30 + 60 + 90) ÷ 3": (dernier("stochastique_d", [1, 3], serie([30, 60, 90], [100] * 3, [0.0001] * 3)), 59.99996),
        # moyenne 3 : 10, 10, puis (12 + 10) ÷ 2 = 11 ; écarts 0, 0, 1 ; leur moyenne 3 : 1 ÷ 3
        "macd : 1 − 1 ÷ 3": (dernier("macd_histogramme", [1, 3, 3], serie([10, 10, 10, 10, 12])), 2 / 3),
        "position : (14 − 8) ÷ 16": (dernier("bollinger_position", [2, 2], serie([10, 14])), 0.75),
        "clôture ÷ bande : 14 ÷ 8": (dernier("cloture_sur_bande_basse", [2, 2], serie([10, 14])), 1.75),
        "plus bas ÷ bande : 6 ÷ 8": (dernier("plus_bas_sur_bande_basse", [2, 2], serie([10, 14], b=[10, 6])), 0.75),
        "Vinci 08-10-2009 : 39,25 ÷ 38,50": (dernier("roc", [10], serie(vinci)), 1.948051948),
        "Vinci 07-10-2009 : 38,50 ÷ 39,46": (dernier("roc", [10], serie(vinci[:-1])), -2.43284338),
        "Vinci 08-10-2009, signal": (rangs(serie(vinci), [["roc", [10], 0]]), [11]),
        "Vinci 13-08-2009, volume cumulé": (dernier("obv_variation", [5], vinci_5), 1581949),
        "Vinci 13-08-2009, signal": (rangs(vinci_5, (), [["obv_variation", [5], ">", 0], ["roc", [5], "<", 0]]), [5]),
    }
    faux = {n: x for n, x in main_.items() if x[0] is None or isinstance(x[0], list) and x[0] != x[1]
            or not isinstance(x[0], list) and abs(x[0] - x[1]) > 1e-4 * (n[0] == "%") + 1e-8}
    r["I3 à la main"] = (not faux, "%d cas, faux : %s" % (len(main_), faux or "aucun"))
    roc = lambda *c: rangs(serie(c), [["roc", [1], 0]])
    pile = serie([36.23], [36.79], [36.09])
    x = [roc(10, 9, 10), roc(10, 9, 9), roc(10, 10, 11), roc(10, 9, 9, 10), roc(10, 11, 12), roc(10, 11, 10)]
    x += [100.0 * (36.23 - 36.09) / (36.79 - 36.09) < 20, rangs(serie([36.5, 36.23], [36.79] * 2, [36.09] * 2), (), [["stochastique_k", [1], "<", 20]]),
          dernier("stochastique_k", [1], pile)]
    r["I4 le seuil"] = (x == [[2], [], [], [], [], [], True, [], 20.0], x)
    faux, vus = [], 0
    for n in reg:
        besoin = memoire(**reg[n])
        for v in choisies[:2]:
            s, l = max(zip(joues[v], signaux[n][v]), key=lambda y: len(y[0]))
            for coupe in {len(s) // 3, (l[len(l) // 2] if l else 200) + 1, len(s) - 1}:
                vus += 1
                if [y["i"] for y in f(s[:coupe], vu(v), **reg[n])] != [i for i in l if i < coupe]:
                    faux.append((n, v, "coupé au " + s[coupe - 1]["date"]))
            admis = [i for i in l if i >= besoin - 1]
            for i in {*admis[::max(1, len(admis) // 8)], *range(besoin - 1, len(s), max(1, (len(s) - besoin) // 8))}:
                court = s[i - besoin + 1:i + 1]
                vus += 1
                if any(y["i"] == len(court) - 1 for y in f(court, vu(v), **reg[n])) != (i in l):
                    faux.append((n, v, "mémoire, " + s[i]["date"]))
    for c, e in (([["roc", [3], 0]], []), ([], [["bollinger_position", [3, 1], "<", 0.3]]), ([["mfi", [4], 50]], [])):
        # sans chauffe, la mémoire déclarée n'est plus cachée par elle
        q = dict(passages=c, etats=e, premier_soir=True, chauffe=0, exclues=[])
        s, besoin = joues[choisies[0]][0][:600], memoire(**q)
        l = {y["i"] for y in f(s, vu("A"), **q)}
        for i in range(50, len(s)):
            vus += 1
            if any(y["i"] == besoin - 1 for y in f(s[i - besoin + 1:i + 1], vu("A"), **q)) != (i in l):
                faux.append((c or e, "mémoire sans chauffe", s[i]["date"]))
    r["I5 pas d'avenir, mémoire déclarée"] = (vus > 1000 and not faux, "%d décisions coupées, %d écart(s) %s" % (vus, len(faux), faux[:2]))
    banques = sorted(mnemo[c] for c in ("BNP", "GLE", "ACA", "CS"))
    court = {v: cours[v][-1500:] for v in banques}
    sans = {v: len(f(court[v], vu(v), **dict(reg["FLUX20-SEUL"], exclues=[]))) for v in banques}
    avec = [(n, v) for n in reg for v in banques if f(court[v][-300:], vu(v), **reg[n])]
    r["I6 banques exclues"] = (all(sorted(x["exclues"]) == banques for x in reg.values()) and not avec and all(sans.values()),
                               "%s ; sans l'exclusion %s ; avec %s" % (banques, sans, avec[:2] or "aucun"))
    etat = [["roc", [1], "<", 0]]
    x = [rangs(serie([10, 9, 8, 7, 8, 7]), (), etat), rangs(serie([10, 9, 8, 7, 8, 7]), (), etat, True), rangs([], (), etat), rangs(serie([5]), (), etat)]
    r["I7 premier soir"] = (x == [[1, 2, 3, 5], [1, 5], [], []], x)
    a, bon = serie([10, 9, 8, 11]), dict(passages=[["roc", [1], 0]], etats=[], premier_soir=False, chauffe=0, exclues=[])
    mal = lambda champ, x: [dict(b, **{champ: x}) if k == 1 else b for k, b in enumerate(a)]
    refus = {n: dict(bon, **q) for n, q in {
        "aucune condition": {"passages": []}, "passages en texte": {"passages": "roc"}, "indicateur inconnu": {"passages": [["rocc", [1], 0]]},
        "durée 0": {"passages": [["roc", [0], 0]]}, "durée en texte": {"passages": [["roc", ["1"], 0]]}, "durée vraie": {"passages": [["roc", [True], 0]]},
        "une durée de trop": {"passages": [["roc", [1, 2], 0]]}, "seuil en texte": {"passages": [["roc", [1], "0"]]},
        "seuil infini": {"passages": [["roc", [1], float("inf")]]}, "largeur nulle": {"etats": [["bollinger_position", [20, 0], "<", 0]]},
        "comparaison inconnue": {"etats": [["roc", [1], "=", 0]]}, "case manquante": {"etats": [["roc", [1], "<"]]},
        "premier soir en nombre": {"premier_soir": 1}, "chauffe négative": {"chauffe": -1}, "exclues en texte": {"exclues": "AXA"}}.items()}
    admis = [n for n, q in refus.items() if not commun.leve(lambda: f(a, vu("A"), **q)) or not commun.leve(lambda: memoire(**q))]
    series = {"marché absent": (a, None), "ordre inverse": (a[::-1], vu("A")), "date en double": (a + a[-1:], vu("A")),
              "clôture nulle": (mal("close", 0), vu("A")), "clôture vide": (mal("close", ""), vu("A")), "haut NaN": (mal("high", float("nan")), vu("A")),
              "volume négatif": (mal("volume", -1), vu("A")), "volume absent": (mal("volume", None), vu("A"))}
    admis += [n for n, (s, marche) in series.items() if not commun.leve(lambda: f(s, marche, **bon))]
    admis += ["bon réglage refusé"] if [x["i"] for x in f(a, vu("A"), **bon)] != [3] else []
    admis += [n for n, x in fiches.items() if x["module_signal"] != MODULE or x["fonction_signal"] != "signaux_indicateurs"
              or not J.porte_0(x)[0] or J.manques_du_jeu(x) or commun.leve(lambda: J.signal_de_la_fiche(racine, x))]
    r["I8 refus, et fiches acceptées par le juge"] = (not admis, "%d refus, %d fiches ; à tort : %s" % (len(refus) + len(series), len(fiches), admis or "aucun"))
    return r


def exemples_mal_ecrits(racine, arrivee, textes=None):
    """Dit quels modules de signal ont un exemple de réglages que l'épreuve d'arrivée ne jouerait pas comme une vraie fiche.

    ① RÔLE — I9. ② CONTEXTE D'APPEL — `exemples`. ③ ENTRÉE — `racine` · `arrivee` : l'épreuve d'arrivée, chargée · `textes` :
    {nom de fichier : un autre texte pour ce module}, pour un contre-essai. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : les défauts, en texte ; les modules sans fiche ou sans exemple ; combien de modules lus. [rend: 3]
    ⑥ TRAITEMENT — pour chaque module déclaré : compter les lignes « reglages_signal = » de sa déclaration ; lire l'exemple avec
    `exemple_de_la_declaration` ; le donner à la fonction (sa signature) et à sa fonction de mémoire (ses contrôles) ; le chercher
    parmi les fiches du registre. ⑦ UNITÉ — — ⑧ POURQUOI — le superviseur du 02-01-2027 : l'exemple de ce module tenait sur deux
    lignes, l'épreuve lisait des réglages vides, et 36 stratégies auraient été refusées à tort. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — charge les modules. ⑪ TERMINAISON — rend. [sort: non]
    """
    juge, fiches = arrivee.juge(racine), {}
    for x in arrivee.contrat(racine).lire_les_fiches(racine).values():
        if (x.get("module_signal") or "").strip().lower() not in juge.VIDE and not juge.manques_du_signal(x):
            texte = (x.get("reglages_signal") or "").strip()
            fiches.setdefault((os.path.basename(x["module_signal"].strip()), x["fonction_signal"].strip()), []).append(
                {} if texte.lower() in juge.VIDE else json.loads(texte))
    defauts, sans_fiche, lus, dossier = [], [], 0, os.path.join(racine, "programmes")
    for nom in sorted(n for n in os.listdir(dossier) if n.endswith(".py")):
        chemin = os.path.join(dossier, nom)
        if juge.declaration_de_signal(chemin)[1]:
            continue
        lus += 1
        with tempfile.TemporaryDirectory() as d:
            if nom in (textes or {}):
                with open(os.path.join(d, nom), "w", encoding="utf-8") as fh:
                    fh.write(textes[nom])
            fonction, texte = arrivee.exemple_de_la_declaration(os.path.join(d, nom) if nom in (textes or {}) else chemin)
            with open(os.path.join(d, nom) if nom in (textes or {}) else chemin, encoding="utf-8") as fh:
                ecrits = len(re.findall(r"^\s*reglages_signal\s*=", ast.get_docstring(ast.parse(fh.read())) or "", re.M))
        if fonction is None:            # pas d'exemple : rien de faux n'est joué si les fiches nomment ce module
            if ecrits or not any(n == nom for n, _f in fiches):
                defauts.append("%s : %s" % (nom, texte))
            else:
                sans_fiche.append(nom + " (sans exemple, joué par ses fiches)")
            continue
        spec = importlib.util.spec_from_file_location("exemple_de_" + nom[:-3].replace("-", "_"), chemin)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        f, memoire, reglages = getattr(m, fonction, None), getattr(m, "memoire_" + fonction, None), json.loads(texte)
        try:
            inspect.signature(f).bind([], **dict(reglages, **({"marche": None} if "marche" in inspect.signature(f).parameters else {})))
            memoire and memoire(**reglages)
        except (TypeError, ValueError) as e:
            defauts.append("%s : exemple refusé, %s (%s)" % (nom, texte, e))
            continue
        if ecrits != 1:
            defauts.append("%s : %d lignes « reglages_signal = » au lieu d'une" % (nom, ecrits))
        elif (nom, fonction) not in fiches:
            sans_fiche.append(nom)
        elif reglages not in fiches[nom, fonction]:
            defauts.append("%s : l'exemple n'est celui d'aucune fiche, %s" % (nom, texte))
    return defauts, sans_fiche, lus


def exemples(racine):
    """Joue I9. ① RÔLE — l'épreuve et ses contre-essais. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : tenu ou non ; le détail. [rend: 2] ⑥ TRAITEMENT — les vrais modules ; puis trois textes abîmés de ce
    module-ci, qui doivent chacun rougir, et lui seul. ⑦ UNITÉ — — ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — — ⑩ EFFET — charge les
    modules. ⑪ TERMINAISON — rend. [sort: non]
    """
    spec = importlib.util.spec_from_file_location("epreuve_d_arrivee", os.path.join(
        racine, "tests", "EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py"))
    arrivee = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arrivee)
    defauts, sans_fiche, lus = exemples_mal_ecrits(racine, arrivee)
    nom = os.path.basename(MODULE)
    with open(os.path.join(racine, MODULE), encoding="utf-8") as fh:
        code = fh.read()
    muets = []
    for essai, avant, apres in (("sur deux lignes", '"premier_soir": false, "chauffe": 100,', '"premier_soir": false,\n        "chauffe": 100,'),
                                ("d'aucune fiche", '["mfi", [10], "<", 35]', '["mfi", [10], "<", 36]'),
                                ("réglage oublié", '"premier_soir": false, "chauffe": 100,', '"premier_soir": false,')):
        if code.count(avant) != 1:
            raise ValueError("I9, %s : texte trouvé %d fois" % (essai, code.count(avant)))
        vus = exemples_mal_ecrits(racine, arrivee, {nom: code.replace(avant, apres)})[0]
        muets += [] if [x for x in vus if x not in defauts and x.startswith(nom)] else [essai]
    return not defauts and lus > 20 and not muets, "%d modules, défauts : %s ; sans fiche ou sans exemple : %s ; contre-essais muets : %s" % (
        lus, defauts or "aucun", ", ".join(sans_fiche) or "aucun", muets or "aucun")


def main(argv):
    """La ligne de commande.

    ① RÔLE — Lancer. ② CONTEXTE D'APPEL — Le lancement. ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — Voir l'usage.
    ⑤ SORTIE — UNE valeur : le code. [rend: 1]
    ⑥ TRAITEMENT — les épreuves ; avec --saboter, chaque sabotage : son texte doit se trouver UNE fois dans le module, et l'épreuve
      nommée doit rougir ; une erreur du module saboté ne compte pas comme une dent.
    ⑦ UNITÉ — — ⑧ POURQUOI — Un sabotage vu ailleurs que prévu ne prouve pas l'épreuve qu'il vise.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Imprime. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    places = [a for a in argv[1:] if not a.startswith("--")]
    options = [a for a in argv[1:] if a.startswith("--")]
    if len(places) != 1 or any(o != "--saboter" and not o.startswith("--fiches=") for o in options):
        print(__doc__)
        return 2
    racine = os.path.abspath(places[0])
    J, cours, lecture, mnemo = commun.lire_les_cours(racine)
    import CONTRATS_DES_FICHIERS as C
    tableau = ([o[9:] for o in options if o.startswith("--fiches=")] or [os.path.join(racine, C.REGISTRE_DES_STRATEGIES)])[0]
    with open(tableau, encoding="utf-8-sig", newline="") as fh:
        fiches = {x["id"]: x for x in csv.DictReader(fh) if x["id"] in FICHES}   # la dernière ligne fait foi (R-727)
    if set(fiches) != set(FICHES):
        raise ValueError("fiches absentes de %s : %s" % (tableau, sorted(set(FICHES) - set(fiches))))
    with open(os.path.join(racine, MODULE), encoding="utf-8") as fh:
        code = fh.read()
    print("%d fiches, %d actions, dernière séance lue %s" % (len(fiches), len(cours), max(s[-1]["date"] for s in cours.values())))
    mauvais = []
    for nom, (tenu, detail) in eprouver(code, J, cours, lecture, mnemo, fiches, racine, False).items():
        print("  %s %s — %s" % ("VERT " if tenu else "ROUGE", nom, detail), flush=True)
        mauvais += [] if tenu else [nom]
    tenu, detail = exemples(racine)
    print("  %s I9 l'exemple de chaque module de signal — %s" % ("VERT " if tenu else "ROUGE", detail), flush=True)
    mauvais += [] if tenu else ["I9"]
    if "--saboter" in options:
        rouges = [n for n, (tenu, _d) in eprouver(code, J, cours, lecture, mnemo, fiches, racine, True).items() if not tenu]
        print("  %s sans sabotage, en petit — rouges %s" % ("VERT " if not rouges else "ROUGE", rouges))
        mauvais += rouges
    for nom, (avant, apres, vise) in SABOTAGES.items() if "--saboter" in options else ():
        if code.count(avant) != 1:
            raise ValueError("%s : texte trouvé %d fois" % (nom, code.count(avant)))
        try:
            rouges = [n.split()[0] for n, (tenu, _d) in
                      eprouver(code.replace(avant, apres), J, cours, lecture, mnemo, fiches, racine, True).items() if not tenu]
        except Exception as e:
            rouges = ["PLANTAGE %s : %s" % (type(e).__name__, e)]
        print("  %s %s — visé %s, rouges %s" % ("MORD       " if vise in rouges else "NE MORD PAS", nom, vise, " · ".join(rouges)), flush=True)
        mauvais += [] if vise in rouges else [nom]
    print("VERDICT : %s" % ("conforme" if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
