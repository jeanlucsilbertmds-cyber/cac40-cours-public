#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_VENTES_DU_LIVRE_ET_DU_SIGNAL_VARIABLE_Ven_25-12-2026.py — Ven 25-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve le « temps 2 » de Connors (BACKLOG A-1656, A-645, A-542) : ① les autres ventes du livre — moyenne des
10 dernières clôtures, plus haut des 7 dernières, RSI sur 2 séances au-dessus de 65, 70, 75 — et ② les réglages du SIGNAL
essayés par la moulinette, dont le nouveau « nombre de séances de suite au-dessus de la moyenne ». AUCUNE STRATÉGIE RÉELLE N'EST
JOUÉE : les vrais cours ne servent qu'à des DATES et des PRIX de vente ; tout gain vient de cours fabriqués.

USAGE
    python3 -B tests/EPREUVES_DES_VENTES_DU_LIVRE_ET_DU_SIGNAL_VARIABLE_Ven_25-12-2026.py <racine> [--saboter]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main ; par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée.
④ CONDITIONS D'ENTRÉE — Celles de tests/EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py, dont ce programme emprunte la copie,
  le sabotage et l'affichage (R-708).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage ou cible introuvable.
⑥ TRAITEMENT — Remplacer CODE et SABOTAGES du programme emprunté, puis appeler son `main`.
⑦ UNITÉ — euros ; séances ; fractions pour les seuils ; points de RSI.
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — La chaîne entière n'est pas jouée ici (deux minutes par passage) : elle l'a été à la main sur vingt ans de
  cours fabriqués, voir etudes/CONCEPTION_TEMPS_2_CONNORS_2026-12-25.md.
⑩ EFFET — dossiers temporaires, effacés.
⑪ TERMINAISON — chaque sous-processus est borné à 600 s. [sort: oui — code]
"""
import importlib.util
import os
import sys

MP, CO, FC = "programmes/MODULE_POSITIONS.py", "programmes/COMMUN.py", "programmes/FAIRE_LA_FICHE_COMPLETE.py"
PR, DE = "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", "programmes/DECLINER_LES_STRATEGIES.py"
JV, EN = "programmes/JOUER_LES_VERSIONS.py", "programmes/ENCHAINER_LA_MOULINETTE.py"
HT, AV, JF = "programmes/MODULE_SIGNAL_RSI2_HAUSSE_TENUE.py", "programmes/AFFICHER_LE_VERDICT.py", "programmes/JUGER_UNE_FICHE.py"
MT = "programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py"
SABOTAGES = {
    "T01 RSI au seuil pile accepté": (MP, "rsi > seuil + 1e-9", "rsi >= seuil"),
    "T02 mémoire du lissage trop courte": (MP, "debut = max(0, k + 1 - R.memoire_signaux_rsi2(2, seuil, 0))", "debut = max(0, k + 1 - 4)"),
    "T03 plus haut sans l'égalité": (MP, 'serie[k]["close"] >= max(serie[i]["close"] for i in range(k - nombre + 1, k + 1))', 'serie[k]["close"] > max(serie[i]["close"] for i in range(k - nombre + 1, k))'),
    "T04 plus haut de séance au lieu de clôture": (MP, '>= max(serie[i]["close"] for i', '>= max(serie[i]["high"] for i'),
    "T05 plus haut sans assez de clôtures": (MP, "return k + 1 >= nombre and serie", "return serie"),
    "T06 plus haut d'une séance de trop": (MP, "for i in range(k - nombre + 1, k + 1))\n\n\ndef _rsi", "for i in range(max(0, k - nombre), k + 1))\n\n\ndef _rsi"),
    "T07 deux règles, une calcul": (MP, '"plus haut": _cloture_au_plus_haut', '"plus haut": _cloture_au_dessus_de_sa_moyenne'),
    "T08 la règle hors de la clé": (CO, "(autre.regle, autre.nombre) == (self.regle, self.nombre)", "autre.nombre == self.nombre"),
    "T31 un seuil de RSI lu comme une période": (CO, "        if self.regle != MOYENNE:", "        if False:"),
    "T09 RSI2 > 100 accepté": (CO, "([0-9]{1,3})$\"), 1, 99,", "([0-9]{1,3})$\"), 1, 999,"),
    "T10 la fiche complète dit toujours la moyenne": (FC, '"le matin qui suit la %s" % signal.en_francais()', '"le matin qui suit la première clôture au-dessus de la moyenne des %d dernières" % signal.nombre'),
    "T11 séances de suite : une de moins suffit": (HT, 'de_suite[s["i"]] >= seances_au_dessus]', 'de_suite[s["i"]] >= seances_au_dessus - 1]'),
    "T12 séances de suite : jamais remises à zéro": (HT, "            de_suite[i] = (de_suite[i - 1] if i else 0) + 1\n", "            de_suite[i] = max(de_suite[:i] or [0]) + 1\n"),
    "T13 séances de suite ignorées": (HT, "    if seances_au_dessus == 1 or not trouves:", "    if True:"),
    "T14 mémoire déclarée trop courte": (HT, "tendance + seances_au_dessus - 1)", "tendance)"),
    "T15 PREPARER accepte un réglage inconnu": (PR, "for n in voulus if n not in lus]\n    lignes, ecrire", "for n in () if n not in lus]\n    lignes, ecrire"),
    "T16 PREPARER touche les tableaux d'avant": (PR, "    varie = any(p.startswith(PREFIXE_DU_SIGNAL) for p in voisinage)", "    varie = bool(fiche.get('reglages_signal'))"),
    "T17 PREPARER oublie la valeur de la fiche": (PR, "            lues.insert(0, sienne)\n", "            pass\n"),
    "T18 DECLINER n'éprouve pas les combinaisons": (DE, "    for combinaison in itertools.product(*listes.values()):", "    for combinaison in ():"),
    "T19 DECLINER accepte un nom inconnu": (DE, "for n in siennes if n not in lus]", "for n in ()]"),
    "T20 réglage défaut nommé dans la version": (DE, "for n, x in choisis.items() if x[0] != valeur_au_registre(PREFIXE_DU_SIGNAL + n, fiche)}", "for n, x in choisis.items()}"),
    "T21 le jeu ignore le signal de la version": (JV, 'REGLAGES_FACULTATIFS = ("quand_jouer", "reglages_signal")', 'REGLAGES_FACULTATIFS = ("quand_jouer",)'),
    "T22 fusion fausse acceptée": (JV, '    if "reglages_signal" in version and', '    if False and'),
    "T23 la version jugée garde le signal de la mère": (EN, 'for c in ("reglages_signal",) if c in v)', "for c in ())"),
    "T24 signal non déclaré accepté": (DE, "        if COLONNE_DU_SIGNAL in v:\n", "        if False:\n"),
    "T25 la fiche complète tait le signal": (FC, '    if "reglages_signal" in v:', "    if False:"),
    "T26 un voisin pris dans un autre signal": (AV, '"quand_jouer", "reglages_signal")}', '"quand_jouer")}'),
    "T27 la porte ne lit pas le signal des versions": (JF, " if _sig else lignes\n", " if False else lignes\n"),
    "T28 deux écritures d'un nombre, deux versions": (PR, '        return ("nombre", float(v)), v\n', '        return ("nombre", repr(v)), v\n'),
    "T30 l'affichage tait les valeurs à essayer": (PR, 'l["valeurs_a_essayer"] or (\n', '(\n'),
    "T32 une ligne inconnue du voisinage ignorée": (PR, "for p in voisinage if p not in connus and", "for p in () if p not in connus and"),
    "T33 des ventes pour une fiche à objectif ignorées": (PR, "    if VENTES_AU_VOISINAGE in voisinage and COMMUN", "    if False and COMMUN"),
    "T34 le témoin accepte une fiche à stop": (MT, " or not COMMUN.est_le_mot_du_stop_aucun(f[\"sl\"])", ""),
    "T29 les ventes du voisinage ignorées": (PR, "            if VENTES_AU_VOISINAGE in voisinage:", "            if False:"),
}

CODE = r'''
import contextlib, csv, datetime, hashlib, io, itertools, json, os, random, shutil, sys, tempfile
from fractions import Fraction
sys.path.insert(0, "programmes")
import COMMUN, MODULE_POSITIONS as P, JUGE_DES_STRATEGIES as B, MODULE_CONTROLE_2_DU_HASARD as C2
import CONTRATS_DES_FICHIERS as K, JOUER_LES_VERSIONS as JV, FAIRE_LA_FICHE_COMPLETE as FC, VERIFIER_LA_CHAINE as VC
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PR, DECLINER_LES_STRATEGIES as DE
import MODULE_SIGNAL_RSI2_CONNORS as R2, MODULE_SIGNAL_RSI2_HAUSSE_TENUE as HT
S, A, V = COMMUN.STOP_AUCUN, COMMUN.HORIZON_AUCUNE, COMMUN.lire_vente_sur_signal
VENTES = ["clôture > MM5", "clôture > MM10", "clôture = plus haut de 7", "RSI2 > 65", "RSI2 > 70", "RSI2 > 75"]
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
def b(d, o, c=None):
    """Une séance de janvier 2026. [rend: 1] [sort: non]"""
    c = o if c is None else c
    return {"date": "2026-01-%02d" % d, "open": float(o), "high": float(max(o, c)), "low": float(min(o, c)), "close": float(c), "volume": 1000}
def vente(s, j, t, sl=S, h=A, fin="vendre", **k):
    """(motif, date, prix) d'une vente. [rend: 1] [sort: non]"""
    r = P.vendre(s, j, {"tp": V(t), "sl": sl, "horizon": h}, fin, **k)
    return r and (r["motif"], r["date_sortie"], r["px"])
REELS = {}
for l in csv.DictReader(open("donnees/cours_maitre.csv", encoding="utf-8-sig")):
    REELS.setdefault(l["valeur"], []).append(l)
FLOTTANTS = {v: [dict(x, **{c: float(x[c]) for c in ("open", "high", "low", "close")}) for x in s] for v, s in REELS.items()}
FICHES = K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES)
TENUE = {"periode": 2, "seuil": 5, "tendance": 200, "achat": "etat", "seances_au_dessus": 1}
FICHE = dict(FICHES["CONNORS-RSI2-LIVRE"], id="EPREUVE-TENUE", module_signal="programmes/MODULE_SIGNAL_RSI2_HAUSSE_TENUE.py",
             fonction_signal="signaux_rsi2_hausse_tenue", reglages_signal=json.dumps(TENUE))
VOIS = {r["parametre"]: r for r in csv.DictReader(open("donnees/combinatoires/VOISINAGE.csv", encoding="utf-8"))}
def voisinage(**listes):
    """Le voisinage commun plus des lignes ; « signal_x » se lit « signal.x ». [rend: 1] [sort: non]"""
    d = dict(VOIS)
    for p, l in listes.items():
        p = p.replace("signal_", "signal.", 1) if p.startswith("signal_") else p
        d[p] = dict(d.get(p, {"unite": "", "raison": "épreuve"}), liste=l)
    return d
def valides(lignes):
    """Le tableau validé, ramené à un seul stop, une durée, un moment. [rend: 1] [sort: non]"""
    un = {"sl": "sans stop", "horizon": "aucune", "quand_jouer": "toujours"}
    return [dict(l, valide_par="Jean-Luc le 25-12-2026" if l["jouable"] == "OUI" else "", valeurs_a_essayer=un.get(l["parametre"], l["valeurs_a_essayer"])) for l in lignes]
def tableau(fiche=FICHE, **listes):
    """Le tableau validé et ses manques. [rend: 2] [sort: non]"""
    lignes, manques = PR.preparer(fiche, voisinage(**listes), "E01", "2026-12-25 15h00 Paris", set())
    return valides(lignes), manques
GRILLE = dict(vente_sur_signal=";".join(VENTES), signal_seuil="10;5;2;1", signal_tendance="100;150;200", signal_seances_au_dessus="1;20;50;100")

@cas("F01 le mot de chaque vente : lu exactement, écrit pareil, jamais deviné ; la table du calcul a les mêmes règles")
def _():
    lus = [str(V(x)) for x in VENTES + ["  Cloture = Plus Haut  de 7 ", "rsi2>65", "RSI 2 > 65"]]
    non = [V(x) for x in ("plus haut de 7", "clôture = plus haut de 1", "RSI2 > 0", "RSI2 > 100", "RSI14 > 70", "RSI2 < 65", "RSI2 >= 65", "RSI2 > 65,5", "clôture > plus haut de 7")]
    distinctes = len({V(x) for x in VENTES} | {V("clôture = plus haut de 10")})
    lever = []
    for f in (lambda: COMMUN.VenteSurSignal(7, "inconnue"), lambda: COMMUN.VenteSurSignal(1, COMMUN.PLUS_HAUT), lambda: COMMUN.VenteSurSignal(True)):
        with contextlib.suppress(ValueError):
            f(); lever.append(1)
    ok = lus == VENTES + ["clôture = plus haut de 7", "RSI2 > 65", "RSI2 > 65"] and non == [None] * 9 and distinctes == 7 and not lever and V("RSI2 > 65") != V("clôture = plus haut de 65") \
        and V("clôture > MM5").periode == 5 and not hasattr(V("RSI2 > 65"), "periode")
    return ok and set(P.SIGNAUX_DE_VENTE) == set(COMMUN.FAMILLES_DE_VENTE_SUR_SIGNAL), (lus, non, distinctes, lever)

@cas("F02 Safran, avril 2025, calculé à la main : la date et le prix de chaque vente")
def _():
    s = FLOTTANTS["SAFRAN"]
    d = [x["date"] for x in s]
    j, i = d.index("2025-04-07"), d.index("2025-04-16")
    c = [x["close"] for x in s]
    # à la main, au 15-04 : clôture 215,5 ; les dix dernières font 2152,1 (moyenne 215,21) ; les six d'avant plafonnent à 212,0
    k = d.index("2025-04-15")
    main = c[k] == 215.5 and round(sum(c[k - 9:k + 1]), 6) == 2152.1 and max(c[k - 6:k]) == 212.0
    # RSI du 15-04, à la main : chaque variation compte deux fois moins que la suivante. Hausses 4,7/2 + 6,1/4 + 11,5/16 + 10,1/64
    # = 4,7516 ; baisses 7,3/8 + 10,9/32 + 17/128 + 14,9/256 + 11,2/512 = 1,4660 ; 100 x 4,7516 / 6,2176 = 76,4 : au-dessus de 75
    h, bb = 4.7 / 2 + 6.1 / 4 + 11.5 / 16 + 10.1 / 64, 7.3 / 8 + 10.9 / 32 + 17 / 128 + 14.9 / 256 + 11.2 / 512
    main = main and 76.3 < 100 * h / (h + bb) < 76.5
    un = [vente(s, j, t) for t in VENTES]
    deux = [vente(s, i, t) for t in VENTES[2:]]
    ok = un == [("SIGNAL", "2025-04-11", 213.9)] + [("SIGNAL", "2025-04-16", 214.9)] * 5
    # acheté le 16-04 (RSI du soir 65,8) : vendu dès le 17 au seuil 65 ; à 70 et 75, comme au plus haut de 7, après le 23-04 (219,4)
    return main and ok and deux == [("SIGNAL", "2025-04-24", 219.4), ("SIGNAL", "2025-04-17", 214.3), ("SIGNAL", "2025-04-24", 219.4), ("SIGNAL", "2025-04-24", 219.4)], (main, un, deux)

@cas("F03 tous les achats possibles des vrais cours, cinq ventes : mêmes dates et prix qu'un second calcul, en fractions exactes")
def _():
    n, faux, motifs = 0, [], {}
    for v, s in FLOTTANTS.items():
        ex = [Fraction(x["close"]) for x in REELS[v]]
        def rsi(k):
            """RSI de Wilder, écrit autrement : une somme pondérée par des demis. [rend: 1] [sort: non]"""
            h = q = Fraction(0)
            for m in range(max(1, k - 45), k + 1):      # les deux premières variations pèsent pareil : la moyenne de départ
                e, w = ex[m] - ex[m - 1], Fraction(1, 2 ** (k - max(m, 2) + 1))
                h, q = (h + e * w, q) if e > 0 else (h, q - e * w)
            return None if h + q == 0 else 100 * h / (h + q)
        s = s[:260]
        ex = ex[:260]
        r = [rsi(k) if k >= 2 else None for k in range(len(s))]
        regles = {"clôture > MM10": [k >= 9 and ex[k] * 10 > sum(ex[k - 9:k + 1]) for k in range(len(s))],
                  "clôture = plus haut de 7": [k >= 6 and all(ex[k] >= ex[m] for m in range(k - 6, k)) for k in range(len(s))]}
        for t in (65, 70, 75):
            regles["RSI2 > %d" % t] = [x is not None and x > t for x in r]
        for t, oui in regles.items():
            for j in range(0, len(s) - 1, 3):
                k = next((k for k in range(j, len(s)) if oui[k]), None)
                a = ("FIN_DES_DONNEES", s[-1]["date"], s[-1]["close"]) if k is None or k + 1 == len(s) else ("SIGNAL", s[k + 1]["date"], s[k + 1]["open"])
                n += 1
                motifs[a[0]] = motifs.get(a[0], 0) + 1
                if vente(s, j, t) != a:
                    faux.append((v, t, s[j]["date"]))
    return n > 15000 and motifs["SIGNAL"] > 15000 and not faux, "%d achats, %s, %d faux %s" % (n, motifs, len(faux), faux[:3])

@cas("F04 la mémoire du lissage : la vente ne dépend ni du début ni de la fin de la série reçue, et traverse un trou")
def _():
    s = FLOTTANTS["SAFRAN"]
    ref = [vente(s, j, "RSI2 > 70") for j in range(200, 300)]
    debut = [vente(s[100:], j - 100, "RSI2 > 70") for j in range(200, 300)]
    fin = [vente(s[:400], j, "RSI2 > 70") for j in range(200, 300)]
    # un trou après la 4e séance : pour la vente, le RSI continue (43,3 au 22-01) ; pour l'achat, il repart de zéro (33,3)
    q = [b(1, 100), b(2, 90), b(3, 80), b(4, 70), b(20, 72), b(21, 60), b(22, 66), b(23, 67)]
    c = [x["close"] for x in q]
    entier, coupe = R2.rsi_wilder(c, 2)[6], R2.rsi_wilder(c[4:], 2)[2]
    trou = (round(entier, 2), round(coupe, 2), vente(q, 3, "RSI2 > 40"))
    return ref == debut == fin and trou == (43.33, 33.33, ("SIGNAL", "2026-01-23", 67.0)), (ref == debut, ref == fin, trou)

@cas("F05 les bords : pile au seuil, égalité au plus haut, cours immobile, historique court, signal du dernier jour, séance d'achat")
def _():
    s = [b(i + 1, c) for i, c in enumerate((10, 11, 10, 11, 12))]            # RSI : 50, 75 pile, 87,5 (à la main)
    pile = R2.rsi_wilder([x["close"] for x in s], 2)[2:] == [50.0, 75.0, 87.5]
    a = vente(s + [b(6, 13)], 3, "RSI2 > 75"), vente(s + [b(6, 13)], 3, "RSI2 > 74")
    egal = [b(i + 1, c) for i, c in enumerate((9, 12, 10, 11, 12, 8))]
    e = vente(egal, 3, "clôture = plus haut de 4"), vente([b(i, 100) for i in range(1, 9)], 5, "clôture = plus haut de 7"), vente([b(i, 100) for i in range(1, 9)], 5, "RSI2 > 65")
    court = vente([b(1, 10), b(2, 11), b(3, 12), b(4, 13)], 0, "clôture = plus haut de 3"), vente([b(1, 10), b(2, 11), b(3, 12), b(4, 13)], 0, "RSI2 > 65")
    dernier = [vente(s, 3, t, fin=f, sl=.2, h=9) for t in ("clôture = plus haut de 5", "RSI2 > 75") for f in ("vendre", "garder")]
    ok = a == (("SIGNAL", "2026-01-06", 13.0), ("SIGNAL", "2026-01-05", 12.0)) and e == (("SIGNAL", "2026-01-06", 8.0), ("SIGNAL", "2026-01-08", 100.0), ("FIN_DES_DONNEES", "2026-01-08", 100.0))
    return pile and ok and court == (("SIGNAL", "2026-01-04", 13.0),) * 2 and dernier == [("FIN_DES_DONNEES", "2026-01-05", 12.0), None] * 2, (pile, a, e, court, dernier)

r_ = random.Random(25122026)
jours = [str(datetime.date(2024, 1, 2) + datetime.timedelta(days=k)) for k in range(530) if (datetime.date(2024, 1, 2) + datetime.timedelta(days=k)).weekday() < 5]
FICTIFS = {}
for v in ("BOUYGUES", "SAFRAN"):
    x, FICTIFS[v] = 100.0, []
    for d in jours:
        o = x * (1 + r_.gauss(0, .006)); x = o * (1.0006 + r_.gauss(0, .012))
        FICTIFS[v].append({"date": d, "open": o, "high": max(o, x) * 1.004, "low": min(o, x) * .996, "close": x, "volume": 1000})
MN = {"EN": "BOUYGUES", "SAF": "SAFRAN"}

@cas("F06 le jour au hasard : chaque vente a sa mémoire, revendue par la même règle")
def _():
    mem, dates, faux, vus = {}, P.calendrier_des_seances(FICTIFS), 0, []
    e = {t: C2.mecanique_du_tirage(B, FICTIFS, V(t), .10, A, P, None, None, None, mem, seances=dates)[0] for t in VENTES + ["clôture = plus haut de 65"]}
    for j in range(60, 330, 6):
        ligne = []
        for t in e:
            o, seul = e[t]("SAFRAN", j), B.jouer_une_entree("SAFRAN", FICTIFS["SAFRAN"], j, V(t), .10, A, P, None, seances=dates)
            faux += (seul["date_sortie"], seul["px"]) != (o["date_sortie"], o["px"])
            ligne.append(o["date_sortie"])
        vus.append(tuple(ligne))
    differents = all(any(x[p] != x[q] for x in vus) for p in range(6) for q in range(p))
    return not faux and differents and len([k for k in mem if isinstance(k, tuple) and len(k) == 4]) == 7, (faux, differents, len(mem))

@cas("F07 les séances de suite : à 1, le signal du livre à l'identique ; au-delà, un second calcul ; rien ne lit l'avenir")
def _():
    n, faux, tot = 0, [], {}
    for v, s in list(FLOTTANTS.items()) + list(FICTIFS.items()):
        c = [x["close"] for x in s]
        for seuil, mm, suite in ((10, 100, 1), (10, 200, 20), (25, 50, 20), (25, 20, 50), (25, 20, 3)):
            livre = R2.signaux_rsi2(s, 2, seuil, mm, "etat")
            lu = HT.signaux_rsi2_hausse_tenue(s, 2, seuil, mm, "etat", suite)
            attendu = livre if suite == 1 else [x for x in livre if x["i"] - suite + 1 >= mm - 1 and all(c[k] > sum(c[k - mm + 1:k + 1]) / mm for k in range(x["i"] - suite + 1, x["i"] + 1))]
            n += len(livre); tot[suite] = tot.get(suite, 0) + len(lu)
            if lu != attendu:
                faux.append((v, seuil, mm, suite))
            m = HT.memoire_signaux_rsi2_hausse_tenue(2, seuil, mm, "etat", suite)
            for x in lu[-3:]:
                if x["i"] + 1 >= m and [y["i"] for y in HT.signaux_rsi2_hausse_tenue(s[x["i"] + 1 - m:x["i"] + 1], 2, seuil, mm, "etat", suite)][-1:] != [m - 1]:
                    faux.append(("mémoire", v, suite))
    lever = 0
    for z in ({"seances_au_dessus": 0}, {"seances_au_dessus": True}, {"seances_au_dessus": 20, "tendance": 0}, {"seuil": 200}, {"seances_au_dessus": 2.5}):
        try:
            HT.signaux_rsi2_hausse_tenue([], **dict(TENUE, **z))
        except ValueError:
            lever += 1
    exemple = [[x["i"] for x in HT.signaux_rsi2_hausse_tenue([{"close": z} for z in (10, 9, 11, 12, 14, 13)], 2, 99, 2, "etat", k)] for k in (1, 2, 3)]
    return n > 3000 and min(tot.values()) > 20 and not faux and lever == 5 and exemple == [[2, 3, 4], [3, 4], [4]], (n, tot, faux[:4], lever, exemple)

@cas("F08 sans ligne « signal. », rien ne change : tableau et combinatoire de six fiches, à l'octet, empreinte prise avant ce lot")
def _():
    h = hashlib.sha256()
    codes = {(l.get("mnemonique") or "").strip().upper() for l in csv.DictReader(open([x for x in __import__("glob").glob("donnees/REFERENTIEL_VALEURS*.csv")][0], encoding="utf-8-sig")) if not (l.get("hors_univers") or "").strip()} - {""}
    for f in ("CONNORS-RSI2-SOUS5", "CONNORS-RSI2-LIVRE", "IND-001-RETEST", "IND-003-RETEST", "FORCE-REL-252", "C5E10-QA-V1"):
        lignes, manques = PR.preparer(FICHES[f], VOIS, "E01", "h", codes)
        h.update(json.dumps([lignes, manques], ensure_ascii=False).encode())
        lignes = [dict(l, prepare_le="2026-12-25", valide_par="Jean-Luc le 25-12-2026" if l["jouable"] == "OUI" else "") for l in lignes]
        h.update(json.dumps([DE.verifier(lignes, FICHES[f], codes), DE.decliner(lignes)], ensure_ascii=False).encode())
    return h.hexdigest()[:16] == "37e2dd581ba1b58c", h.hexdigest()[:16]

@cas("F09 PREPARER : la grille du temps 2, chaque réglage du signal montré, valeur de la fiche ajoutée, refus nommés")
def _():
    t, manques = tableau(**GRILLE)
    par = {l["parametre"]: l for l in t}
    vus = {p: (par[p]["jouable"], par[p]["valeurs_a_essayer"]) for p in par if p.startswith("signal.") or p == "tp"}
    attendu = {"tp": ("OUI", "RSI2 > 65;RSI2 > 70;RSI2 > 75;clôture = plus haut de 7;clôture > MM10;clôture > MM5"), "signal.periode": ("NON", ""), "signal.seuil": ("OUI", "10;5;2;1"),
               "signal.tendance": ("OUI", "100;150;200"), "signal.achat": ("NON", ""), "signal.seances_au_dessus": ("OUI", "1;20;50;100")}
    ajout = {l["parametre"]: l for l in tableau(signal_seuil="10;2")[0]}["signal.seuil"]["valeurs_a_essayer"]
    refus = [len(tableau(**x)[1]) for x in ({"signal_seuill": "10"}, {"signal_seuil": "10;5,5"}, {"signal_seuil": "5;5.0"}, {"signal_seuil": ""}, {"vente_sur_signal": "clôture > MM5;RSI2 > 200"})]
    ok = vus == attendu and not manques and PR.nombre_de_versions(t) == 288 and ajout == "5;10;2" and refus == [1] * 5 and not any(p.startswith("duree_c") for p in par)
    return ok, (manques, vus, PR.nombre_de_versions(t), ajout, refus)

@cas("F10 DECLINER : refuse avant le jeu un nom inconnu, une valeur ou une combinaison que le signal refuserait, un tableau qui ment")
def _():
    t, _m = tableau(**GRILLE)
    change = lambda p, **z: [dict(l, **z) if l["parametre"] == p else l for l in t]
    mauvais = [change("signal.seuil", valeurs_a_essayer="5;200"), change("signal.tendance", valeurs_a_essayer="200;0"), change("signal.seuil", parametre="signal.seuill"),
               change("signal.periode", valeur_fiche="3"), change("signal.seuil", valeur_fiche="10"), change("signal.seuil", valide_par=""), [l for l in t if l["parametre"] != "signal.achat"],
               change("signal.seuil", valeurs_a_essayer="10;2"), change("signal.seuil", valeurs_a_essayer="5;5.0")]
    en_trop = DE.verifier(t + [dict(change("signal.periode", parametre="signal.seuill")[[l["parametre"] for l in t].index("signal.periode")])], FICHE, set())
    return DE.verifier(t, FICHE, set()) == [] and len(en_trop) == 1 and "pas de réglage « seuill »" in en_trop[0] and all(DE.verifier(x, FICHE, set()) for x in mauvais), [(DE.verifier(x, FICHE, set()) or ["RIEN"])[0][:90] for x in [t] + mauvais]

def versions_de(**listes):
    """Les versions d'une grille. [rend: 2] [sort: non]"""
    return DE.decliner(tableau(**listes)[0], FICHE)

@cas("F11 288 versions, 288 empreintes ; celle de la fiche garde son texte et son empreinte ; fusion relue sans écart")
def _():
    col, vs = versions_de(**GRILLE)
    lire = B.lire_module_du_jour(".")
    emp = [JV.empreinte_de_la_version(B, FICHE, v, lire) for v in vs]
    marque = [v for v in vs if v["version_de_la_fiche"]]
    ecarts = sum(bool(JV.controler_fusion(B, JV.fusionner(FICHE, v), v)) for v in vs)
    faux = JV.controler_fusion(B, dict(JV.fusionner(FICHE, vs[0]), reglages_signal=FICHE["reglages_signal"]), vs[0])
    refus = JV.refus_des_versions(K, B, P, ".", dict(FICHE, univers="SAF"), [dict(v, univers="SAF") for v in vs[:3]])
    ok = len(vs) == len(set(emp)) == len({v["id_version"] for v in vs}) == 288 and len(marque) == 1 and marque[0]["reglages_signal"] == FICHE["reglages_signal"] \
        and JV.empreinte_de_la_version(B, FICHE, marque[0], lire) == B.empreinte_des_reglages(FICHE, lire)[0] and not ecarts and len(faux) == 1 and refus == []
    return ok and col[-3:] == ["reglages_signal", "versions_dans_l_essai", "version_de_la_fiche"], (len(set(emp)), col, marque, ecarts, faux, refus)

@cas("F12 un réglage non nommé par la fiche (« achat » par défaut) varie, sans changer l'empreinte de la version identique")
def _():
    f = FICHES["CONNORS-RSI2-SOUS5"]
    lignes, m = PR.preparer(f, voisinage(signal_achat="passage;etat"), "E01", "2026-12-25 15h00 Paris", set())
    t = [dict(l, valide_par="Jean-Luc le 25-12-2026" if l["jouable"] == "OUI" else "") for l in lignes]
    vs = DE.decliner(t, f)[1]
    marque = [v for v in vs if v["version_de_la_fiche"]]
    lire = B.lire_module_du_jour(".")
    ok = not m and DE.verifier(t, f, set()) == [] and len(vs) == 6300 and len(marque) == 1 and marque[0]["reglages_signal"] == f["reglages_signal"]
    return ok and JV.empreinte_de_la_version(B, f, marque[0], lire) == B.empreinte_des_reglages(f, lire)[0] and {v["reglages_signal"] for v in vs} == {f["reglages_signal"], '{"periode": 2, "seuil": 5, "tendance": 200, "achat": "etat"}'}, (m, len(vs), marque)

@cas("F13 le jeu : deux versions qui ne diffèrent que par le signal n'achètent pas aux mêmes dates ; chacune achète là où SON signal le dit")
def _():
    _c, vs = versions_de(signal_seuil="30;5;10", signal_tendance="20;200", signal_seances_au_dessus="1;5")
    f0, vus = dict(FICHE, periode="2024-01-02 -> 2026-06-01"), {}
    for v in vs:
        f = JV.fusionner(f0, dict(v, univers="EN,SAF"))
        ops, inconnus = B.jouer(f, FICTIFS, MN, B.signal_de_la_fiche(".", f), P)
        g = json.loads(v["reglages_signal"])
        attendu = sorted((w, s[x["i"]]["date"]) for w, s in FICTIFS.items() for x in HT.signaux_rsi2_hausse_tenue(s, **g) if x["i"] + 1 < len(s))
        vus[v["reglages_signal"]] = (sorted((o["valeur"], o["date_signal"]) for o in ops), attendu)
    joues = {k: tuple(a) for k, (a, _b) in vus.items()}
    return len(vs) == 12 and all(set(a) <= set(q) and len(q) - len(a) <= 2 for a, q in vus.values()) and len(set(joues.values())) >= 10, {k: len(a) for k, a in joues.items()}

@cas("F14 la déclaration datée : le signal varié sans être déclaré est refusé, valeur par valeur")
def _():
    _c, vs = versions_de(signal_seuil="10;5;2", signal_tendance="100;200")
    g = {"tp": ["clôture > MM5"], "sl": ["sans stop"], "horizon": ["aucune"], "univers": "COMPOSITION DU JOUR"}
    n = lambda **z: len(DE.versions_hors_de_la_declaration(vs, dict(g, **{"signal." + k: x for k, x in z.items()})))
    lus = (n(), n(seuil=[10, 5, 2]), n(seuil=[10, 5], tendance=[100, 200]), n(seuil=[10, 5.0, 2], tendance=[100, 200]))
    sans = [{k: x for k, x in v.items() if k != "reglages_signal"} for v in vs]
    return lus == (5, 3, 2, 0) and DE.versions_hors_de_la_declaration(sans, g) == [], lus

@cas("F15 le carnet : deux lancements qui ne diffèrent que par le signal, deux empreintes ; la même grille, une seule")
def _():
    import TENIR_LE_CARNET_DES_RESULTATS as TC
    e = lambda **z: TC.empreinte_des_reglages_du_lancement("a" * 16, versions_de(**z)[1])
    x = [e(signal_seuil="5;10"), e(signal_seuil="5;2"), e(signal_seuil="5;10"), e(signal_tendance="200;10")]
    return len(set(x)) == 3 and x[0] == x[2], x

@cas("F16 la version jugée porte SON signal au registre, et son empreinte est celle du jeu")
def _():
    import ENCHAINER_LA_MOULINETTE as EM
    d = tempfile.mkdtemp()
    try:
        reg = os.path.join(d, EM.REG); os.makedirs(os.path.dirname(reg)); shutil.copyfile(EM.REG, reg)
        with open(reg, encoding="utf-8-sig", newline="") as fh:
            champs = next(csv.reader(fh))
        with open(reg, "a", encoding="utf-8", newline="") as fh:
            csv.DictWriter(fh, champs, lineterminator="\n").writerow(FICHE)
        _c, vs = versions_de(signal_seuil="5;1", signal_seances_au_dessus="1;50")
        lire, faux = B.lire_module_du_jour("."), []
        for v in vs:
            EM.ajouter_la_fiche(d, FICHE["id"], "E01", v)
            f = K.fiches_du_registre(reg)[v["id_version"]]
            faux += [v["id_version"]] * (B.empreinte_des_reglages(f, lire)[0] != JV.empreinte_de_la_version(B, FICHE, v, lire))
        return len(vs) == 4 and not faux, faux
    finally:
        shutil.rmtree(d)

@cas("F17 la fiche complète : chaque vente en français, et les réglages de l'achat quand ils varient, jamais sinon")
def _():
    v = {"sl": "0.1", "horizon": "aucune", "quand_jouer": "toujours"}
    t = [FC.reglage(dict(v, tp=x))[0] for x in VENTES[1:4]]
    ok = ["moyenne des 10 dernières ou à" in t[0], "la plus haute des 7 dernières ou à" in t[1], "RSI sur 2 séances dépasse 65 ou à" in t[2]]
    deux = [FC.reglage(dict(v, tp="RSI2 > 65", reglages_signal=json.dumps(dict(TENUE, seances_au_dessus=n)))) for n in (1, 50)]
    return all(ok) and deux[0] != deux[1] and "seances au dessus 50" in " ".join(deux[1]) and "Réglages" not in " ".join(FC.reglage(dict(v, tp="0.04"))), (t, deux[1])

@cas("F18 la carte des voisins : seulement parmi les versions du même signal, lues par la porte dans la combinatoire")
def _():
    import AFFICHER_LE_VERDICT as AF, JUGER_UNE_FICHE as JF
    regl = [json.dumps(dict(TENUE, seuil=s)) for s in (5, 2)]
    lignes = [{"id_version": "S-E01-%04d" % n, "tp": tp, "sl": sl, "horizon": h, "univers": "AC", "operations_70": "10", "gain_net_euros_70": "1.00", "reglages_signal": g}
              for n, (g, tp, sl, h) in enumerate(itertools.product(regl, ("0.03", "0.04", "0.05"), ("0.02", "0.025", "0.03"), ("5", "10", "15")), 1)]
    juge = COMMUN.lire_reglages_du_voisinage_du_juge("donnees/combinatoires/VOISINAGE_DU_JUGE.csv")
    rang = {l["id_version"]: l["reglages_signal"] for l in lignes}
    c, r = AF.carte_des_reglages_voisins(lignes, "S-E01-0041", VOIS, juge)
    ok = c and c["trouves"] == 26 and {rang[x["id_version"]] for x in c["voisins"]} == {regl[1]}
    d = tempfile.mkdtemp()
    try:
        ch = VC.dossier(d, "S", "E01"); os.makedirs(ch); os.makedirs(d + "/donnees/combinatoires")
        for x in ("VOISINAGE.csv", "VOISINAGE_DU_JUGE.csv"):
            shutil.copyfile("donnees/combinatoires/" + x, d + "/donnees/combinatoires/" + x)
        for nom, l in (("comb.csv", lignes), ("res.csv", [{k: x for k, x in l.items() if k != "reglages_signal"} for l in lignes])):
            with open(os.path.join(ch, nom), "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, list(l[0])); w.writeheader(); w.writerows(l)
        VC.temoigner(ch, "1-decliner", "comb.csv"); VC.temoigner(ch, "2-assembler", "res.csv")
        vu = []
        AF.carte_des_reglages_voisins, vrai = (lambda l, *a: (vu.extend(l), vrai(l, *a))[1]), AF.carte_des_reglages_voisins
        try:
            JF.mesures_des_70_pour_l_affichage(d, {"id": "S-E01-0041", K.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: K.MARQUE_DE_MOULINETTE + " S E01"})
        finally:
            AF.carte_des_reglages_voisins = vrai
        porte = [l.get("reglages_signal") for l in vu] == [l["reglages_signal"] for l in lignes]
    finally:
        shutil.rmtree(d)
    return ok and porte, (r, c and c["trouves"], porte, len(vu))

@cas("F19 le tri : un nouvel essai qui varie le signal compte ses versions, et se voit refusé s'il ne rejoue pas l'essai d'avant")
def _():
    import TRIER_LES_VARIANTES as TR
    d = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(d, TR.DOSSIER_DES_DECLINAISONS))
        def poser(essai, **z):
            """Écrit le tableau d'un essai. [rend: 1] [sort: non]"""
            t = [dict(l, essai=essai) for l in tableau(**z)[0]]
            with open(os.path.join(d, TR.DOSSIER_DES_DECLINAISONS, "%s%s_%s.csv" % (TR.PREFIXE_DES_DECLINAISONS, FICHE["id"], essai)), "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, list(t[0])); w.writeheader(); w.writerows(t)
            return PR.nombre_de_versions(t)
        poser("E01", signal_seuil="5;10")
        n = poser("E02", signal_seuil="5;10;2")
        plus = TR.essais_de_l_idee_non_rejoues(d, FICHE["id"], ["E02"], n)
        n3 = poser("E02", signal_seuil="5;2")
        moins = TR.essais_de_l_idee_non_rejoues(d, FICHE["id"], ["E02"], n3)
        return n == 3 and plus == [] and len(moins) == 1 and "1 de ses versions manquent" in moins[0], (n, plus, moins)
    finally:
        shutil.rmtree(d)

@cas("F20 le soir refuse aussi les nouvelles ventes ; l'empreinte les distingue ; le contrat les admet au laboratoire")
def _():
    lire, refus = B.lire_module_du_jour("."), 0
    for t in VENTES:
        try:
            B.lecture_du_soir(".", dict(FICHE, tp=t, sl="-10%", horizon="20"))
        except ValueError as e:
            refus += "vendue sur signal" in str(e)
    e = {B.empreinte_des_reglages(dict(FICHE, tp=t), lire) for t in VENTES}
    m = [K.manques_du_contrat(dict(FICHE, tp=t), ".") for t in VENTES]
    return refus == 6 and len(e) == 6 and all(x[1] for x in e) and m == [[]] * 6, (refus, len(e), m)
@cas("F21 ce que PREPARER affiche : les valeurs à essayer comme avant, et les réglages du signal qui pourraient varier")
def _():
    d, s = tempfile.mkdtemp(), io.StringIO()
    try:
        with contextlib.redirect_stdout(s):
            code = PR.main([K.REGISTRE_DES_STRATEGIES, "CONNORS-RSI2-SOUS5", "donnees/combinatoires/VOISINAGE.csv", "E77", d])
    finally:
        shutil.rmtree(d)
    t = s.getvalue()
    return code == 0 and "essayer=2;3;4;5;6;7;8\n" in t and t.count("NON JOUABLE (A-542)") == 3 and t.count("NON JOUABLE (A-546)") == 2 \
        and "au voisinage) : periode 2 · seuil 5 · tendance 200 · achat passage" in t and "FABRIQUERA : 3150" in t, (code, t[:350])

@cas("F22 le voisinage : une ligne inconnue est refusée et nommée ; des ventes, pour une fiche à objectif, aussi ; le reste passe")
def _():
    m = lambda f, *noms: PR.preparer(f, dict(VOIS, **{n: {"liste": "RSI2 > 65", "unite": "", "raison": "épreuve"} for n in noms}), "E01", "h", set())[1]
    a_objectif, vendue = FICHES["CONNORS-RSI2-SOUS5"], FICHES["CONNORS-RSI2-LIVRE"]
    inconnus = {n: m(vendue, n) for n in ("Signal.seuil", "signal_seuil", "univers", "tP", "", "Vente_sur_signal")}
    ventes = m(a_objectif, PR.VENTES_AU_VOISINAGE)
    ok = all(len(x) == 1 and "« %s »" % n in x[0] and "ignorée" in x[0] for n, x in inconnus.items())
    return ok and len(ventes) == 1 and PR.VENTES_AU_VOISINAGE in ventes[0] and "ignorée" in ventes[0] and m(vendue, PR.VENTES_AU_VOISINAGE) == m(vendue) == m(a_objectif) == [], (inconnus, ventes)

@cas("F23 le témoin « comme le livre » lit chaque vente du livre pour ce qu'elle est, et refuse nommément objectif, stop ou durée")
def _():
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
    livre, dits = FICHES["CONNORS-RSI2-LIVRE"], []
    for change in ({"tp": "+4.0%"}, {"sl": "-5.0%"}, {"horizon": "10j"}):
        try:
            dits.append(str(MT.lire_la_regle(".", dict(livre, **change))[1]))
        except ValueError as e:
            dits.append("règle du livre" in str(e))
    lues = [str(MT.lire_la_regle(".", dict(livre, tp=t))[1]) for t in VENTES]
    return dits == [True] * 3 and lues == [str(MT.COMMUN.lire_vente_sur_signal(t)) for t in VENTES] and len(set(lues)) == len(VENTES), (dits, lues)
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def main(argv):
    """La ligne de commande : le programme du temps 1, avec les cas et les sabotages d'ici. [rend: 1] ①–⑪ : voir l'en-tête.
    [sort: non]"""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py")
    spec = importlib.util.spec_from_file_location("epreuves_du_temps_1", chemin)
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    base.CODE, base.SABOTAGES, base.__doc__ = CODE, SABOTAGES, __doc__
    return base.main(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
