#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_ACHATS_DU_LIVRE_Sam_26-12-2026.py — Sam 26-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Éprouve les deux signaux d'achat ajoutés pour le livre de Connors (2009) : la somme des RSI(2) de deux séances
(C-104, MODULE_SIGNAL_RSI_CUMULE) et la clôture au plus bas de N séances (C-107 Double 7 et C-110, MODULE_SIGNAL_PLUS_BAS).
Depuis le 27-12-2026, deux de plus : N baisses de suite (C-102, MODULE_SIGNAL_BAISSES_DE_SUITE) et la fin de mois (C-100,
MODULE_SIGNAL_FIN_DE_MOIS), cas D01 à D06 ; leurs vrais cours s'arrêtent avant le 15-10-2018, années de réglage seules.
AUCUNE STRATÉGIE N'EST JOUÉE SUR DE VRAIS COURS : ils ne servent qu'à des DATES d'achat ; le juge ne joue que des cours fabriqués.

USAGE
    python3 -B tests/EPREUVES_DES_ACHATS_DU_LIVRE_Sam_26-12-2026.py <racine> [--saboter]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main ; par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée.
④ CONDITIONS D'ENTRÉE — Celles de tests/EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py, dont ce programme emprunte la copie,
  le sabotage et l'affichage (R-708).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage ou cible introuvable.
⑥ TRAITEMENT — Remplacer CODE et SABOTAGES du programme emprunté, puis appeler son `main`.
⑦ UNITÉ — séances ; points de RSI.
⑧ POURQUOI — R-731, R-732. CALIBRAGE : le livre ne donne, dans nos fiches, aucun exemple daté de ces trois règles. Le plus bas de
  10 jours est donc calé sur un compte fait par un autre programme le 09-10-2026 (fiche du chapitre 8, § 4bis et annexe A).
⑨ CE QUI CLOCHE — La chaîne entière (jeu, tri, fiche complète) n'est pas jouée ici.
⑩ EFFET — dossiers temporaires, effacés.
⑪ TERMINAISON — chaque sous-processus est borné à 600 s. [sort: oui — code]
"""
import importlib.util
import os
import sys

RC, PB = "programmes/MODULE_SIGNAL_RSI_CUMULE.py", "programmes/MODULE_SIGNAL_PLUS_BAS.py"
MT = "programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py"
BS, FM = "programmes/MODULE_SIGNAL_BAISSES_DE_SUITE.py", "programmes/MODULE_SIGNAL_FIN_DE_MOIS.py"
SABOTAGES = {
    "S01 somme égale au seuil acceptée": (RC, "sum(termes) < seuil:", "sum(termes) <= seuil:"),
    "S02 une séance de moins additionnée": (RC, "termes = rsi[i - seances + 1:i + 1] if", "termes = rsi[i - seances + 2:i + 1] if"),
    "S03 une séance de plus additionnée": (RC, "termes = rsi[i - seances + 1:i + 1] if", "termes = rsi[max(i - seances, 0):i + 1] if"),
    "S04 la somme ignorée": (RC, " and sum(termes) < seuil:", ":"),
    "S05 achat au passage seulement": (RC, 'seuil, tendance, "etat")\n    if not', 'seuil, tendance, "passage")\n    if not'),
    "S06 filtre de la moyenne oublié": (RC, 'periode, seuil, tendance, "etat")', 'periode, seuil, 0, "etat")'),
    "S07 mémoire du RSI cumulé trop courte": (RC, '0, "etat") + max(seances - 2, 0))', '0, "etat") - 60)'),
    "S08 zéro séance acceptée": (RC, "seances < 1:", "seances < 0:"),
    "S19 moyenne d'une seule clôture acceptée": (RC, "    if tendance == 1:", "    if False:"),
    "S09 RSI non défini compté pour zéro": (RC, "if None not in termes and sum(termes) < seuil", "if sum(t or 0 for t in termes) < seuil"),
    "S10 plus bas sans l'égalité": (PB, '["close"] <= min(b["close"] for b in serie[i - nombre + 1:i + 1])', '["close"] < min(b["close"] for b in serie[i - nombre + 1:i])'),
    "S11 plus bas d'une séance de moins": (PB, "for b in serie[i - nombre + 1:i + 1])", "for b in serie[i - nombre + 2:i + 1])"),
    "S12 plus bas d'une séance de trop": (PB, "for b in serie[i - nombre + 1:i + 1])", "for b in serie[max(i - nombre, 0):i + 1])"),
    "S13 plus bas de séance au lieu de clôture": (PB, '{"close": float(b["close"])}', '{"close": float(b["low"])}'),
    "S14 plus bas sans assez de clôtures": (PB, "range(nombre - 1, len(serie))", "range(1, len(serie))"),
    "S15 filtre retiré": (PB, "(not tendance or _POSITIONS", "(True or _POSITIONS"),
    "S16 filtre d'une autre longueur": (PB, "(serie, i, tendance))]", "(serie, i, tendance // 2))]"),
    "S17 mémoire du plus bas trop courte": (PB, "return max(nombre, tendance)", "return nombre"),
    "S20 témoin : achat de la veille": (MT, "        i = x[\"i\"]\n", "        i = max(x[\"i\"] - 1, 0)\n"),
    "S21 témoin : vendu au bout de 5 séances": (MT, "if P._signal_de_vente(serie, k, vente)), None)", "if k == i + 5), None)"),
    "S22 témoin : peut vendre le jour de l'achat": (MT, "for k in range(i + 1, len(serie)) if", "for k in range(i, len(serie)) if"),
    "S23 témoin : toute vente lue comme une moyenne": (MT, "P._signal_de_vente(serie, k, vente)", "P._cloture_au_dessus_de_sa_moyenne(serie, k, vente.nombre)"),
    "S24 témoin : toujours l'achat du RSI 2 jours": (MT, "return J.signal_de_la_fiche(racine, f), vente", "return J.signal_de_la_fiche(racine, C.fiches_du_registre(C.REGISTRE_DES_STRATEGIES)[FICHE]), vente"),
    "S25 baisses : une clôture égale compte": (BS, "clotures[k] < clotures[k - 1]", "clotures[k] <= clotures[k - 1]"),
    "S26 baisses : une de moins": (BS, "range(i - baisses + 1, i + 1)", "range(i - baisses + 2, i + 1)"),
    "S27 baisses : une de plus": (BS, "return i >= baisses and all(clotures[k] < clotures[k - 1] for k in range(i - baisses + 1, i + 1))", "return i > baisses and all(clotures[k] < clotures[k - 1] for k in range(i - baisses, i + 1))"),
    "S28 baisses : comparées au premier jour de la suite": (BS, "clotures[k] < clotures[k - 1]", "clotures[k] < clotures[i - baisses]"),
    "S29 baisses : des hausses": (BS, "clotures[k] < clotures[k - 1]", "clotures[k] > clotures[k - 1]"),
    "S30 baisses : lit le lendemain": (BS, "if finit_une_suite_de_baisses(clotures, i, baisses)]", "if finit_une_suite_de_baisses(clotures, min(i + 1, len(clotures) - 1), baisses)]"),
    "S31 baisses : mémoire trop courte": (BS, "    return baisses + 1\n", "    return baisses\n"),
    "S32 baisses : zéro accepté": (BS, "baisses < 1:", "baisses < 0:"),
    "S33 fin de mois : le premier jour exclu": (FM, "if premier_jour <= int(", "if premier_jour < int("),
    "S34 fin de mois : le dernier jour exclu": (FM, "[8:10]) <= dernier_jour", "[8:10]) < dernier_jour"),
    "S35 fin de mois : le mois lu pour le jour": (FM, '["date"])[8:10]', '["date"])[5:7]'),
    "S36 fin de mois : baisses oubliées": (FM, "            and _BAISSES.finit_une_suite_de_baisses(clotures, i, baisses)\n", ""),
    "S37 fin de mois : filtre retiré": (FM, "(not tendance or _POSITIONS", "(True or _POSITIONS"),
    "S38 fin de mois : filtre d'une autre longueur": (FM, "(serie, i, tendance))]", "(serie, i, tendance // 2))]"),
    "S39 fin de mois : mémoire trop courte": (FM, "return max(tendance, baisses + 1)", "return max(tendance // 2, baisses)"),
    "S40 fin de mois : fenêtre à l'envers acceptée": (FM, "not 1 <= premier_jour <= dernier_jour <= 31 or", "not (1 <= premier_jour <= 31 and 1 <= dernier_jour <= 31) or"),
    "S41 fin de mois : moyenne d'une clôture acceptée": (FM, " or tendance == 1:", ":"),
    "S18 nombre 1 accepté": (PB, "(x < 2 and not", "(x < 1 and not"),
}

CODE = r'''
import csv, datetime, json, random, sys
from fractions import Fraction
sys.path.insert(0, "programmes")
import COMMUN, MODULE_POSITIONS as P, JUGE_DES_STRATEGIES as B, CONTRATS_DES_FICHIERS as K, JOUER_LES_VERSIONS as JV
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PR, DECLINER_LES_STRATEGIES as DE
import MODULE_SIGNAL_RSI_CUMULE as RC, MODULE_SIGNAL_PLUS_BAS as PB
from CONTROLER_LES_COURS import normaliser_valeur
res = {}
def cas(nom):
    """Joue un cas ; une exception le rend rouge. [rend: 1] [sort: non]"""
    def deco(f):
        """Lance f et note son rendu. [rend: 1] [sort: non]"""
        try:
            ok, det = f()
        except Exception as e:
            ok, det = False, "lève %s : %s" % (type(e).__name__, e)
        res[nom] = [bool(ok), str(det)[:400]]
        return f
    return deco
def serie(*clotures):
    """Une série de clôtures ; le plus bas de séance est ailleurs, pour qu'on ne puisse pas les confondre. [rend: 1] [sort: non]"""
    return [{"close": float(c), "low": float(c) - (7 if k % 3 == 0 else 1)} for k, c in enumerate(clotures)]
def rangs(l):
    """Les rangs signalés. [rend: 1] [sort: non]"""
    return [x["i"] for x in l]
def leve(f, *a):
    """Vrai si f refuse par ValueError. [rend: 1] [sort: non]"""
    try:
        f(*a)
    except ValueError:
        return True
    return False
LIGNES = {}
for l in csv.DictReader(open("donnees/cours_maitre.csv", encoding="utf-8-sig")):
    LIGNES.setdefault(normaliser_valeur(l["valeur"]), {})[l["date"]] = l
REELS = {v: [d[k] for k in sorted(d)] for v, d in LIGNES.items()}

@cas("A01 RSI cumulé, à la main : somme, égalité au seuil, RSI pas encore défini, achat chaque jour sous le seuil")
def _():
    s = serie(10, 11, 10, 9)                                  # RSI : rien, rien, 50, 25
    deux, pile, dessus = RC.signaux_rsi_cumule(s, 2, 2, 80, 0), RC.signaux_rsi_cumule(s, 2, 2, 75, 0), RC.signaux_rsi_cumule(s, 2, 2, 75.1, 0)
    une, trois = RC.signaux_rsi_cumule(s, 2, 1, 60, 0), RC.signaux_rsi_cumule(s, 2, 3, 99, 0)
    t = serie(10, 11, 10, 9, 8, 7)                            # RSI : 50, 25, 12,5, 6,25 ; sommes de deux : 75, 37,5, 18,75
    suite = RC.signaux_rsi_cumule(t, 2, 2, 40, 0)
    ok = deux == [{"i": 3, "rsi_cumule": 75.0}] and pile == [] and rangs(dessus) == [3] and rangs(une) == [2, 3] and trois == []
    return ok and suite == [{"i": 4, "rsi_cumule": 37.5}, {"i": 5, "rsi_cumule": 18.75}], (deux, pile, dessus, une, trois, suite)

@cas("A02 RSI cumulé, vrais cours : mêmes dates qu'un second calcul en fractions exactes, à cinq réglages")
def _():
    n, faux = {}, []
    for v, s in REELS.items():
        ex = [Fraction(x["close"]) for x in s]
        r = [None] * len(s)
        for k in range(2, len(s)):                            # une somme pondérée par des demis, jamais le lissage
            h = q = Fraction(0)
            for m in range(max(1, k - 40), k + 1):
                e, w = ex[m] - ex[m - 1], Fraction(1, 2 ** (k - max(m, 2) + 1))
                h, q = (h + e * w, q) if e > 0 else (h, q - e * w)
            r[k] = float(100 * h / (h + q)) if h + q else None
        for x, y, t in ((2, 10, 200), (2, 10, 0), (2, 35, 200), (2, 50, 200), (3, 40, 50)):
            veut, somme = [], sum(ex[:t], Fraction(0))
            for k in range(len(s)):
                if t and k >= t:
                    somme += ex[k] - ex[k - t]
                if k + 1 < max(t, x) or None in r[k - x + 1:k + 1]:
                    continue
                if sum(r[k - x + 1:k + 1]) < y and (not t or ex[k] * t > somme):
                    veut.append(k)
            a = rangs(RC.signaux_rsi_cumule(s, 2, x, y, t))
            n[(x, y, t)] = n.get((x, y, t), 0) + len(a)
            faux += [(v, x, y, t)] * (a != veut)
    return not faux and min(n.values()) > 50, (n, faux[:3])

@cas("A03 RSI cumulé : la mémoire déclarée suffit, les réglages mal formés sont refusés")
def _():
    m = [RC.memoire_signaux_rsi_cumule(*a) for a in ((2, 2, 10, 200), (2, 2, 10, 0), (2, 5, 10, 0), (2, 1, 10, 0))]
    s, ecarts = REELS["SAFRAN"], 0
    for a in ((2, 2, 50, 0), (2, 2, 50, 200)):
        tous, k = {x["i"]: x["rsi_cumule"] for x in RC.signaux_rsi_cumule(s, *a)}, RC.memoire_signaux_rsi_cumule(*a)
        for i in range(k - 1, len(s)):
            f = [x["rsi_cumule"] for x in RC.signaux_rsi_cumule(s[i - k + 1:i + 1], *a) if x["i"] == k - 1]
            ecarts += (bool(f) != (i in tous)) or bool(f and abs(f[0] - tous[i]) > 1e-9)
    refus = [leve(RC.signaux_rsi_cumule, s, *a) for a in ((2, 0, 10, 200), (2, True, 10, 200), (2, 2.0, 10, 200), (2, 2, 100, 200), (0, 2, 10, 200), (2, 2, 10, -1), (2, 2, 10, 1))] + [leve(RC.memoire_signaux_rsi_cumule, 2, 2, 10, 1)]
    return m == [200, 68, 71, 68] and not ecarts and all(refus), (m, ecarts, refus)

@cas("T01 témoin « comme le livre » sur un INDICE INVENTÉ : les cinq règles du lot 1, lues dans leurs vraies lignes du registre, contre un second calcul")
def _():
    import math, MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
    h, x, c = random.Random(11), math.log(1000.0), []
    for k in range(1500):
        x += .0004 + h.gauss(0, .012)
        c.append(round(math.exp(x), 2))
    j = [str(datetime.date(2010, 1, 1) + datetime.timedelta(days=k)) for k in range(len(c))]
    def rsi(n):                                               # la note de Wilder, récrite ici par ses sommes pondérées
        r = [None] * len(c)
        for k in range(n, len(c)):
            e = [c[m] - c[m - 1] for m in range(1, k + 1)]
            p = [((n - 1) / n) ** (k - max(m, n)) for m in range(1, k + 1)]
            up, dn = sum(a * w for a, w in zip(e, p) if a > 0), sum(-a * w for a, w in zip(e, p) if a < 0)
            r[k] = 100 * up / (up + dn) if up + dn else None
        return r
    r2, r3 = rsi(2), rsi(3)
    haut = lambda k: k >= 199 and c[k] > sum(c[k - 199:k + 1]) / 200
    mm10 = lambda k: k >= 9 and c[k] > sum(c[k - 9:k + 1]) / 10
    regles = {"CONNORS-RSI-CUMULE-LIVRE": (lambda k: haut(k) and r2[k] + r2[k - 1] < 10, lambda k: r2[k] > 65),
              "CONNORS-DOUBLE-7-LIVRE": (lambda k: haut(k) and c[k] == min(c[k - 6:k + 1]), lambda k: c[k] == max(c[k - 6:k + 1])),
              "CONNORS-PLUS-BAS-10-LIVRE": (lambda k: k >= 9 and c[k] == min(c[k - 9:k + 1]), mm10),
              "CONNORS-PLUS-BAS-10-MM200-LIVRE": (lambda k: haut(k) and c[k] == min(c[k - 9:k + 1]), mm10),
              "CONNORS-RSI3-CUMULE-LIVRE": (lambda k: haut(k) and r3[k] + r3[k - 1] < 45, lambda k: r2[k] > 65)}
    fiches, vus = K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES), {}
    for sid, (achete, vend) in regles.items():
        tous, une, libre = [], [], 0
        for i in range(len(c) - 1):
            if achete(i):
                k = next((k for k in range(i + 1, len(c)) if vend(k)), None)
                fin = len(c) - 1 if k is None else k
                op = (j[i], c[i], j[fin], c[fin], k is not None)
                tous.append(op)
                if i >= libre:
                    une.append(op)
                    libre = fin
        regle = MT.lire_la_regle(".", fiches[sid])
        vus[sid] = (len(tous), len(une), MT.jouer_a_la_cloture(j, c, *regle, True) == tous and MT.jouer_a_la_cloture(j, c, *regle) == une)
    # une hausse continue : le signal de vente est vrai dès le jour de l'achat ; on ne vend que le lendemain
    monte = MT.jouer_a_la_cloture(j[:20], range(100, 120), lambda s: [{"i": 10}], MT.COMMUN.VenteSurSignal(5))
    vus["le jour de l'achat"] = (len(monte) * 5, 1, monte == [(j[10], 110.0, j[11], 111.0, True)])
    return all(ok and n >= 5 for n, _u, ok in vus.values()), vus

@cas("B01 plus bas, à la main : égalité, compte exact des clôtures, clôtures et non plus bas de séance, filtre")
def _():
    s = serie(10, 12, 11, 11, 13, 12, 11, 10)
    trois = rangs(PB.signaux_plus_bas(s, 3, 0))               # 12,11,11 → 3 ; 11,13,12 non ; 13,12,11 → 6 ; 12,11,10 → 7
    quatre = rangs(PB.signaux_plus_bas(s, 4, 0))              # 11,13,12,11 → 6 (égal) ; 13,12,11,10 → 7 ; 10,12,11,11 non
    t = serie(1, 1, 1, 20, 19, 18, 17)                        # moyenne de 6 au rang 6 : 76/6 = 12,7 ; au rang 5 : 60/6 = 10
    filtre, sans = rangs(PB.signaux_plus_bas(t, 2, 6)), rangs(PB.signaux_plus_bas(t, 2, 0))
    plat = rangs(PB.signaux_plus_bas(serie(*[5] * 6), 3, 0)), rangs(PB.signaux_plus_bas(serie(*[0.1] * 6), 3, 3))
    return trois == [3, 6, 7] and quatre == [6, 7] and filtre == [5, 6] and sans == [1, 2, 4, 5, 6] and plat == ([2, 3, 4, 5], []), (trois, quatre, filtre, sans, plat)

@cas("B02 plus bas, vrais cours : mêmes dates qu'un second calcul en fractions exactes, à quatre réglages")
def _():
    n, faux = {}, []
    for v, s in REELS.items():
        ex = [Fraction(x["close"]) for x in s]
        for nb, t in ((7, 200), (10, 0), (10, 200), (5, 50)):
            veut, somme = [], sum(ex[:t], Fraction(0))
            for k in range(len(s)):
                if t and k >= t:
                    somme += ex[k] - ex[k - t]
                if k + 1 >= max(t, nb) and all(ex[k] <= ex[k - m] for m in range(1, nb)) and (not t or ex[k] * t > somme):
                    veut.append(k)
            a = rangs(PB.signaux_plus_bas(s, nb, t))
            n[(nb, t)] = n.get((nb, t), 0) + len(a)
            faux += [(v, nb, t)] * (a != veut)
    return not faux and min(n.values()) > 500, (n, faux[:3])

@cas("B03 CALIBRAGE : les 1 332 et 3 421 plus bas de 10 jours comptés le 09-10-2026 par un autre programme ; Safran, 04-04-2025")
def _():
    n = [0, 0]
    for v, s in REELS.items():
        s = [x for x in s if x["date"] <= "2026-10-08"]       # la dernière séance du fichier ce jour-là
        for q, t in enumerate((200, 0)):                      # l'autre programme commence à la 200e séance et veut un lendemain
            n[q] += sum(199 <= i < len(s) - 1 for i in rangs(PB.signaux_plus_bas(s, 10, t)))
    saf = [x["date"] for x in REELS["SAFRAN"]]
    vu = {saf[i] for i in rangs(PB.signaux_plus_bas(REELS["SAFRAN"], 10, 200))}
    nu = {saf[i] for i in rangs(PB.signaux_plus_bas(REELS["SAFRAN"], 10, 0))}
    # le 07-04-2025 (201,30) est encore un plus bas, mais sous la moyenne 200 : seulement sans filtre
    return n == [1332, 3421] and "2025-04-04" in vu and "2025-04-07" not in vu and {"2025-04-04", "2025-04-07"} <= nu, n

@cas("B04 plus bas : la mémoire déclarée suffit, les réglages mal formés sont refusés")
def _():
    m = PB.memoire_signaux_plus_bas(7, 200), PB.memoire_signaux_plus_bas(10, 0)
    s, ecarts = REELS["SAFRAN"], 0
    for a in ((7, 200), (10, 0)):
        tous, k = set(rangs(PB.signaux_plus_bas(s, *a))), PB.memoire_signaux_plus_bas(*a)
        ecarts += sum((k - 1 in rangs(PB.signaux_plus_bas(s[i - k + 1:i + 1], *a))) != (i in tous) for i in range(k - 1, len(s)))
    refus = [leve(PB.signaux_plus_bas, s, *a) for a in ((1, 200), (0, 0), (True, 0), (7.0, 200), (7, 1), (7, -1), (7, False))]
    return m == (200, 10) and not ecarts and all(refus), (m, ecarts, refus)

import MODULE_SIGNAL_BAISSES_DE_SUITE as BS, MODULE_SIGNAL_FIN_DE_MOIS as FM
def datee(*jours_et_clotures):
    """Une série de (date, clôture). [rend: 1] [sort: non]"""
    return [{"date": j, "close": float(c)} for j, c in jours_et_clotures]
ANCIENS = {}                                                  # les années de réglage seules : rien à partir du 15-10-2018
for l in csv.DictReader(open("donnees/sources_yahoo/historique_long_repare.csv", encoding="utf-8-sig")):
    if l["date"] < "2018-10-15":
        ANCIENS.setdefault(l["valeur"], {})[l["date"]] = l
ANCIENS = {v: [d[k] for k in sorted(d)] for v, d in sorted(ANCIENS.items())}

@cas("D01 baisses de suite, à la main : compte exact, égalité qui interrompt, quatrième baisse, clôtures et non plus bas de séance")
def _():
    s = serie(12, 11, 10, 9, 8, 8, 7, 6, 5, 6, 5)
    trois, une = rangs(BS.signaux_baisses_de_suite(s, 3)), rangs(BS.signaux_baisses_de_suite(s, 1))
    # 10, 7, 8, 6 : chaque clôture sous la première, mais une hausse au milieu
    piege = rangs(BS.signaux_baisses_de_suite(serie(10, 7, 8, 6), 3))
    return trois == [3, 4, 8] and une == [1, 2, 3, 4, 6, 7, 8, 10] and piege == [] and BS.signaux_baisses_de_suite([], 3) == [], (trois, une, piege)

@cas("D02 baisses de suite, vrais cours de 2000 au 14-10-2018 : mêmes dates qu'un second calcul par compteur, à trois réglages")
def _():
    n, faux = {}, []
    for v, s in ANCIENS.items():
        ex = [Fraction(x["close"]) for x in s]
        for b in (3, 1, 5):
            compte, veut = 0, []
            for k in range(1, len(ex)):
                compte = compte + 1 if ex[k] - ex[k - 1] < 0 else 0
                veut += [k] * (compte >= b)
            a = rangs(BS.signaux_baisses_de_suite(s, b))
            n[b] = n.get(b, 0) + len(a)
            faux += [(v, b)] * (a != veut)
    return not faux and min(n.values()) > 500 and max(x[-1]["date"] for x in ANCIENS.values()) < "2018-10-15", (n, faux[:3])

@cas("D03 fin de mois, à la main : bornes comprises, le 31 et le 1er dehors, baisses exigées, filtre de tendance")
def _():
    s = datee(("2015-03-23", 9), ("2015-03-24", 10), ("2015-03-25", 9), ("2015-03-30", 8), ("2015-03-31", 7), ("2015-04-01", 6), ("2015-04-24", 5), ("2015-04-27", 20))
    lus = [rangs(FM.signaux_fin_de_mois(s, 24, 30, *a)) for a in ((0, 0), (1, 0), (2, 0), (0, 3))]
    # moyenne de 3 : au rang 2, 28/3 > 9 ; au rang 3, 9 > 8 ; au rang 7, 31/3 < 20
    return lus == [[1, 2, 3, 6, 7], [2, 3, 6], [3, 6], [7]], lus

@cas("D04 fin de mois, vrais cours de 2000 au 14-10-2018 : mêmes dates qu'un second calcul en fractions exactes, à quatre réglages")
def _():
    n, faux = {}, []
    for v, s in ANCIENS.items():
        ex, js = [Fraction(x["close"]) for x in s], [datetime.date.fromisoformat(x["date"]).day for x in s]
        for r in ((24, 30, 0, 200), (24, 30, 1, 200), (24, 30, 2, 0), (3, 8, 0, 50)):
            a, z, b, t = r
            veut, somme = [], sum(ex[:t], Fraction(0))
            for k in range(len(s)):
                if t and k >= t:
                    somme += ex[k] - ex[k - t]
                if js[k] in range(a, z + 1) and k >= b and all(ex[k - m] < ex[k - m - 1] for m in range(b)) and (not t or (k + 1 >= t and ex[k] * t > somme)):
                    veut.append(k)
            lu = rangs(FM.signaux_fin_de_mois(s, *r))
            n[r] = n.get(r, 0) + len(lu)
            faux += [(v, r)] * (lu != veut)
    return not faux and min(n.values()) > 500, ({str(k): x for k, x in n.items()}, faux[:3])

@cas("D05 les deux : la mémoire déclarée suffit, couper après le jour ne change rien, les réglages mal formés sont refusés")
def _():
    m = (BS.memoire_signaux_baisses_de_suite(3), FM.memoire_signaux_fin_de_mois(24, 30, 0, 200), FM.memoire_signaux_fin_de_mois(24, 30, 2, 0))
    s, ecarts = ANCIENS["SAFRAN"][-900:], 0
    for f, me, a in ((BS.signaux_baisses_de_suite, BS.memoire_signaux_baisses_de_suite, (3,)), (FM.signaux_fin_de_mois, FM.memoire_signaux_fin_de_mois, (24, 30, 0, 200)),
                     (FM.signaux_fin_de_mois, FM.memoire_signaux_fin_de_mois, (24, 30, 2, 0))):
        tous, k = set(rangs(f(s, *a))), me(*a)
        ecarts += sum((k - 1 in rangs(f(s[i - k + 1:i + 1], *a))) != (i in tous) for i in range(k - 1, len(s)))
    refus = [leve(BS.signaux_baisses_de_suite, s, x) for x in (0, -1, True, 3.0, "3")] + [leve(BS.memoire_signaux_baisses_de_suite, 0)]
    refus += [leve(FM.signaux_fin_de_mois, s, *a) for a in ((30, 24, 0, 200), (0, 30, 0, 200), (24, 32, 0, 200), (24, 30, -1, 200), (24, 30, 0, 1), (24, 30, 0, -1), (24.0, 30, 0, 200), (24, 30, False, 200))]
    return m == (4, 200, 3) and not ecarts and all(refus), (m, ecarts, refus)

@cas("D06 les lignes CONNORS-TROIS-BAISSES-LIVRE et CONNORS-FIN-DE-MOIS-LIVRE du registre : le juge charge leur signal, aux réglages du livre")
def _():
    vus, s = [], ANCIENS["SAFRAN"]
    for sid, veut in (("CONNORS-TROIS-BAISSES-LIVRE", BS.signaux_baisses_de_suite(s, 3)), ("CONNORS-FIN-DE-MOIS-LIVRE", FM.signaux_fin_de_mois(s, 24, 30, 0, 200))):
        f = K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES)[sid]
        vus.append((sid, B.signal_de_la_fiche(".", f).fonction(s, **json.loads(f["reglages_signal"])) == veut and len(veut) > 50, f["sl"], f["horizon"]))
    return all(ok and sl == "sans stop" and h == "4" for _i, ok, sl, h in vus), vus

MERE = K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES)["CONNORS-RSI2-LIVRE"]
def fiche(i, tp, module, fonction, reglages):
    """Une fiche à la forme de CONNORS-RSI2-LIVRE. [rend: 1] [sort: non]"""
    return dict(MERE, id=i, tp=tp, module_signal="programmes/%s.py" % module, fonction_signal=fonction, reglages_signal=json.dumps(reglages))
FICHES = [fiche("EPREUVE-C104", "RSI2 > 65", "MODULE_SIGNAL_RSI_CUMULE", "signaux_rsi_cumule", {"periode": 2, "seances": 2, "seuil": 10, "tendance": 200}),
          fiche("EPREUVE-C107", "clôture = plus haut de 7", "MODULE_SIGNAL_PLUS_BAS", "signaux_plus_bas", {"nombre": 7, "tendance": 200}),
          fiche("EPREUVE-C110", "clôture > MM10", "MODULE_SIGNAL_PLUS_BAS", "signaux_plus_bas", {"nombre": 10, "tendance": 0}),
          # deux règles de plus du livre, sans code de plus : l'essai du chapitre 6, et la stratégie 4 du chapitre 12
          fiche("EPREUVE-CHAP06", "clôture > MM10", "MODULE_SIGNAL_PLUS_BAS", "signaux_plus_bas", {"nombre": 10, "tendance": 200}),
          fiche("EPREUVE-CHAP12-4", "RSI2 > 65", "MODULE_SIGNAL_RSI_CUMULE", "signaux_rsi_cumule", {"periode": 3, "seances": 2, "seuil": 45, "tendance": 200})]
r_ = random.Random(26122026)
jours = [str(d) for d in (datetime.date(2024, 1, 2) + datetime.timedelta(days=k) for k in range(530)) if d.weekday() < 5]
FICTIFS = {}
for v in ("BOUYGUES", "SAFRAN"):
    x, FICTIFS[v] = 100.0, []
    for d in jours:
        o = x * (1 + r_.gauss(0, .006)); x = o * (1.0006 + r_.gauss(0, .012))
        FICTIFS[v].append({"date": d, "open": o, "high": max(o, x) * 1.004, "low": min(o, x) * .996, "close": x, "volume": 1000})

@cas("C01 le juge accepte les cinq fiches et, sur cours FABRIQUÉS, achète au lendemain de chaque signal et vend par la vente du livre")
def _():
    vus = []
    for f in FICHES:
        g = dict(f, univers="EN,SAF", periode="2024-01-02 -> 2026-06-01")
        manques, sig = K.manques_du_contrat(f, "."), B.signal_de_la_fiche(".", f)
        ops, _inconnus = B.jouer(g, FICTIFS, {"EN": "BOUYGUES", "SAF": "SAFRAN"}, sig, P)
        lus = {(o["valeur"], o["date_signal"], o["date_entree"], o["date_sortie"], o["px"]) for o in ops}
        veut = set()
        for v, s in FICTIFS.items():
            for i in rangs(sig.fonction(s, **json.loads(f["reglages_signal"]))):
                w = i + 1 < len(s) and P.vendre(s, i + 1, {"tp": COMMUN.lire_vente_sur_signal(f["tp"]), "sl": COMMUN.STOP_AUCUN, "horizon": COMMUN.HORIZON_AUCUNE}, "vendre")
                if w:
                    veut.add((v, s[i]["date"], s[i + 1]["date"], w["date_sortie"], w["px"]))
        vus.append((manques, len(ops), lus == veut))
    return all(m == [] and n >= 5 and ok for m, n, ok in vus), vus

@cas("C02 un seul réglage : la moulinette ne fabrique qu'UNE version, à l'empreinte de la fiche ; cinq fiches, cinq empreintes")
def _():
    vois, lire, vus = {r["parametre"]: r for r in csv.DictReader(open("donnees/combinatoires/VOISINAGE.csv", encoding="utf-8"))}, B.lire_module_du_jour("."), []
    for f in FICHES:
        lignes, m = PR.preparer(f, vois, "E01", "2026-12-26 16h30 Paris", set())
        un = {"sl": "sans stop", "horizon": "aucune", "quand_jouer": "toujours"}
        t = [dict(l, valide_par="Jean-Luc le 26-12-2026" if l["jouable"] == "OUI" else "", valeurs_a_essayer=un.get(l["parametre"], l["valeurs_a_essayer"])) for l in lignes]
        vs, e = DE.decliner(t, f)[1], B.empreinte_des_reglages(f, lire)[0]
        vus.append((m, len(vs), DE.verifier(t, f, set()), JV.empreinte_de_la_version(B, f, vs[0], lire) == e, e))
    return all(x[:4] == ([], 1, [], True) for x in vus) and len({x[4] for x in vus}) == 5, vus
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def main(argv):
    """La ligne de commande : le programme emprunté, avec les cas et les sabotages d'ici. [rend: 1] ①–⑪ : voir l'en-tête.
    [sort: non]"""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py")
    spec = importlib.util.spec_from_file_location("epreuves_du_temps_1", chemin)
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    base.CODE, base.SABOTAGES, base.__doc__ = CODE, SABOTAGES, __doc__
    return base.main(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
