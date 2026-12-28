#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_VENTE_SOUS_LA_MOYENNE_Lun_28-12-2026.py — Lun 28-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve la vente « clôture < MMn » : revendre à l'ouverture qui suit la première clôture SOUS la moyenne des n
dernières (idée C-288, BACKLOG A-1659). PRÉPARÉE, NON VALIDÉE par Jean-Luc. AUCUNE STRATÉGIE RÉELLE N'EST JOUÉE et aucun gain
réel n'est lu : tout achat et toute vente sont sur des cours INVENTÉS ; deux vraies clôtures de Vinci, de 2010, ne servent qu'à
vérifier le signal, sans achat.

USAGE
    python3 -B tests/EPREUVES_DE_LA_VENTE_SOUS_LA_MOYENNE_Lun_28-12-2026.py <racine> [--saboter]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main ; par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée.
④ CONDITIONS D'ENTRÉE — Celles de tests/EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py, dont ce programme emprunte la copie,
  le sabotage et l'affichage (R-708) ; le témoin des 20 ans, lu jusqu'à la fin de 2010 seulement.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage ou cible introuvable.
⑥ TRAITEMENT — Remplacer CODE et SABOTAGES du programme emprunté, puis appeler son `main`.
⑦ UNITÉ — euros ; séances ; fractions pour les seuils.
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — La chaîne entière n'est pas jouée ici. Le second calcul est du même auteur que la règle.
⑩ EFFET — dossiers temporaires, effacés.
⑪ TERMINAISON — chaque sous-processus est borné à 600 s. [sort: oui — code]
"""
import importlib.util
import os
import sys

MP, CO, JV = "programmes/MODULE_POSITIONS.py", "programmes/COMMUN.py", "programmes/JOUER_LES_VERSIONS.py"
FC, MT = "programmes/FAIRE_LA_FICHE_COMPLETE.py", "programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py"
JU, CT = "programmes/JUGE_DES_STRATEGIES.py", "programmes/CONTRATS_DES_FICHIERS.py"
C2, DE = "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "programmes/DECLINER_LES_STRATEGIES.py"
SABOTAGES = {
    "X01 au-dessus au lieu de dessous": (MP, 'return total - nombre * serie[k]["close"] >', 'return nombre * serie[k]["close"] - total >'),
    "X02 pile sur la moyenne vend": (MP, '- nombre * serie[k]["close"] > 1e-9 * total', '- nombre * serie[k]["close"] >= -1e-9 * total'),
    "X03 arrondi pris pour un passage": (MP, '- nombre * serie[k]["close"] > 1e-9 * total', '- nombre * serie[k]["close"] > 0'),
    "X04 moyenne sans le jour": (MP, "for i in range(k + 1 - nombre, k + 1))", "for i in range(k - nombre, k))"),
    "X05 une clôture de trop": (MP, "for i in range(k + 1 - nombre, k + 1))", "for i in range(max(0, k - nombre), k + 1))"),
    "X06 calculée sans assez de clôtures": (MP, "    if nombre > k + 1:\n        return False\n", ""),
    "X07 la règle appelle le calcul d'une autre": (MP, '"sous la moyenne": _cloture_sous_sa_moyenne', '"sous la moyenne": _cloture_au_dessus_de_sa_moyenne'),
    "X08 règle sans calcul": (MP, '"sous la moyenne": _cloture_sous_sa_moyenne,', ""),
    "X09 le plus bas de séance au lieu de la clôture": (MP, 'return total - nombre * serie[k]["close"]', 'return total - nombre * serie[k]["low"]'),
    "X10 le mot se lit à l'envers": (CO, '    SOUS_LA_MOYENNE: ("clôture < MM%d"', '    SOUS_LA_MOYENNE: ("clôture > MM%d"'),
    "X11 « <= » deviné": (CO, 'ture\\s*<\\s*mm', 'ture\\s*<=?\\s*mm'),
    "X12 une seule clôture admise": (CO, '<\\s*mm\\s*([0-9]{1,3})$"), 2, 999,', '<\\s*mm\\s*([0-9]{1,3})$"), 1, 999,'),
    "X13 la phrase dit au-dessus": (CO, '"première clôture sous la moyenne des %d dernières"', '"première clôture au-dessus de la moyenne des %d dernières"'),
    "X14 lue comme une période d'au-dessus": (CO, "        if self.regle != MOYENNE:", "        if self.regle not in (MOYENNE, SOUS_LA_MOYENNE):"),
    "X15 deux règles, une clé": (CO, "(autre.regle, autre.nombre) == (self.regle, self.nombre)", "autre.nombre == self.nombre"),
    "X16 le soir accepte": (JU, "        raise ValueError(MOTIF_VENTE_SUR_SIGNAL_AU_SOIR)\n", "        fiche = dict(fiche, tp='+4.0%')\n"),
    "X17 l'empreinte ne voit pas la règle": (JU, '            return ["mot", str(valeur)]\n', '            return ["mot", "vente", valeur.nombre]\n'),
    "X18 fusion fausse acceptée": (JV, "            if ventes[0] != ventes[1]:", "            if False:"),
    "X19 la fiche complète récite la moyenne de Connors": (FC, '"le matin qui suit la %s" % signal.en_francais()', '"le matin qui suit la première clôture au-dessus de la moyenne des %d dernières" % signal.nombre'),
    "X20 le témoin vend à la moyenne de Connors": (MT, "_signal_de_vente(serie, k, vente)", "_signal_de_vente(serie, k, COMMUN.VenteSurSignal(vente.nombre))"),
    "X21 le hasard vend autrement": (C2, "juge.jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture, bareme, recu,", "juge.jouer_une_entree(v, cours[v], j, type(tp)(tp.nombre), sl, h, mod_pos, lecture, bareme, recu,"),
    "X22 le contrat calcule un objectif": (CT, "    if isinstance(tp, _COMMUN.VenteSurSignal):", "    if False:"),
    "X24 moyenne limitée à 250": (CO, '<\\s*mm\\s*([0-9]{1,3})$"), 2, 999,', '<\\s*mm\\s*([0-9]{1,3})$"), 2, 250,'),
    "X25 le juge croit à un objectif chiffré": (JU, 'sans_chiffre = isinstance(tp, VenteSurSignal) or', 'sans_chiffre = (isinstance(tp, VenteSurSignal) and tp.regle != "sous la moyenne") or'),
    "X26 point mort sans raison": (JU, 'if isinstance(tp, VenteSurSignal) else ""', 'if isinstance(tp, VenteSurSignal) and tp.regle != "sous la moyenne" else ""'),
    "X27 la fiche courte parle d'un objectif": (FC, '    signal = COMMUN.lire_vente_sur_signal(tp)\n    sans_objectif', '    signal = COMMUN.lire_vente_sur_signal(tp) if ">" in str(tp) else None\n    sans_objectif'),
    "X23 DECLINER ne lit plus la vente": (DE, "        return COMMUN.lire_vente_sur_signal(t), str(COMMUN.lire_vente_sur_signal(t))\n", "        return None\n"),
}

CODE = r'''
import contextlib, csv, datetime, io, json, random, sys
from fractions import Fraction
sys.path.insert(0, "programmes")
import COMMUN, MODULE_POSITIONS as P, JUGE_DES_STRATEGIES as B, MODULE_CONTROLE_2_DU_HASARD as C2, MODULE_JUGEMENT as MJ
import CONTRATS_DES_FICHIERS as K, JOUER_LES_VERSIONS as JV, FAIRE_LA_FICHE_COMPLETE as FC, MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PR, DECLINER_LES_STRATEGIES as DE
S, A, V = COMMUN.STOP_AUCUN, COMMUN.HORIZON_AUCUNE, COMMUN.lire_vente_sur_signal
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
def b(d, o, c=None, h=None, l=None):
    """Une séance de janvier 2026, inventée. [rend: 1] [sort: non]"""
    c = o if c is None else c
    return {"date": "2026-01-%02d" % d, "open": float(o), "high": float(h or max(o, c)), "low": float(l or min(o, c)), "close": float(c), "volume": 1000}
def vente(s, j, t, sl=S, h=A, fin="vendre", **k):
    """(motif, date, prix) d'une vente. [rend: 1] [sort: non]"""
    r = P.vendre(s, j, {"tp": V(t), "sl": sl, "horizon": h}, fin, **k)
    return r and (r["motif"], r["date_sortie"], r["px"])
h_ = random.Random(28122026)
# des dates d'après 2023 : le juge refuse, à raison, de jouer sans reçu des dates de la fenêtre du regard unique (R-505 ③)
jours = [str(datetime.date(2024, 1, 1) + datetime.timedelta(days=k)) for k in range(840) if (datetime.date(2024, 1, 1) + datetime.timedelta(days=k)).weekday() < 5]
FICTIFS = {}
for v in ("BOUYGUES", "SAFRAN"):
    x, FICTIFS[v] = 100.0, []
    for d in jours:
        o = round(x * (1 + h_.gauss(0, .006)), 2); x = round(o * (1.0003 + h_.gauss(0, .013)), 2)
        FICTIFS[v].append({"date": d, "open": o, "high": round(max(o, x) * 1.004, 2), "low": round(min(o, x) * .996, 2), "close": x, "volume": 1000})
MN = {"EN": "BOUYGUES", "SAF": "SAFRAN"}
FICHE = dict(K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES)["RETOUR-MOYENNE-200"], id="EPREUVE-SOUS-MOYENNE", tp="clôture < MM200", sl="sans stop", horizon="aucune")

@cas("W01 le mot : lu exactement, écrit pareil, jamais deviné ; distinct de « clôture > MM »")
def _():
    lus = [str(V(x)) for x in ("clôture < MM200", " Cloture<mm200 ", "clôture < MM 5", "clôture < MM999")]
    non = [V(x) for x in ("clôture <= MM200", "clôture < MM1", "clôture < MM0", "clôture < 200", "MM200", "clôture < MM5,5", "clôture << MM5", "clôture < MM1000")]
    w = V("clôture < MM5")
    ok = lus == ["clôture < MM200"] * 2 + ["clôture < MM5", "clôture < MM999"] and non == [None] * 8 and w != V("clôture > MM5") and len({w, V("clôture > MM5"), V("Clôture < mm5")}) == 2
    leves = 0
    for f in (lambda: float(w), lambda: 1 + w, lambda: w > 0):
        with contextlib.suppress(TypeError):
            f(); leves += 1
    return ok and not leves and not hasattr(w, "periode") and V("clôture > MM5").periode == 5 and w.en_francais() == "première clôture sous la moyenne des 5 dernières" \
        and set(P.SIGNAUX_DE_VENTE) == set(COMMUN.FAMILLES_DE_VENTE_SUR_SIGNAL), (lus, non, leves, w.en_francais())

@cas("W02 à la main, moyenne 3 : 10, 12, 11 pile dessus, puis 10 dessous : vendu le lendemain matin")
def _():
    # rang 2 : (10 + 12 + 11) / 3 = 11, clôture 11, pile. rang 3 : (12 + 11 + 10) / 3 = 11, clôture 10, dessous. Vendu au rang 4, 9,5.
    s = [b(1, 10), b(2, 12), b(3, 11), b(4, 11, 10), b(5, 9.5, 14)]
    dit = [P._signal_de_vente(s, k, V("clôture < MM3")) for k in range(5)]
    return dit == [False, False, False, True, False] and vente(s, 1, "clôture < MM3") == ("SIGNAL", "2026-01-05", 9.5), (dit, vente(s, 1, "clôture < MM3"))

@cas("W03 tous les achats possibles de cours inventés, trois moyennes : mêmes ventes qu'un second calcul en fractions exactes")
def _():
    n, faux, motifs = 0, [], {}
    for v, s in FICTIFS.items():
        ex = [Fraction(str(x["close"])) for x in s]
        for q in (5, 20, 200):
            cumul = [Fraction(0)]
            for x in ex:
                cumul.append(cumul[-1] + x)
            oui = [k + 1 >= q and ex[k] < (cumul[k + 1] - cumul[k + 1 - q]) / q for k in range(len(s))]
            suivant, attendu = None, [None] * len(s)
            for k in range(len(s) - 1, -1, -1):
                suivant = k if oui[k] else suivant
                attendu[k] = suivant
            for j in range(0, len(s) - 1, 1 if q < 200 else 3):
                k = attendu[j]
                a = ("FIN_DES_DONNEES", s[-1]["date"], s[-1]["close"]) if k is None or k + 1 == len(s) else ("SIGNAL", s[k + 1]["date"], s[k + 1]["open"])
                n += 1
                motifs[a[0]] = motifs.get(a[0], 0) + 1
                if vente(s, j, "clôture < MM%d" % q) != a:
                    faux.append((v, q, s[j]["date"]))
    return n > 2500 and motifs["SIGNAL"] > 2400 and not faux, "%d achats, %s, %d faux %s" % (n, motifs, len(faux), faux[:3])

@cas("W04 les bords : cours immobile, historique trop court, signal du dernier jour, creux de séance")
def _():
    plat = [vente([b(i, c) for i in range(1, 10)], 4, "clôture < MM5")[0] for c in (100, 0.1, 13.37, 1e4 / 3)]
    # quatre clôtures en baisse : aucune vente tant que la cinquième n'est pas là
    court = vente([b(i, 100 - i) for i in range(1, 8)], 0, "clôture < MM5")
    s = [b(i, 100) for i in range(1, 6)] + [b(6, 100, 90)]
    dernier = [vente(s, 4, "clôture < MM5", h=h, sl=.5, fin=f) for h in (A, 9) for f in ("vendre", "garder")]
    creux = vente([b(i, 100) for i in range(1, 6)] + [b(6, 100, 101, l=50), b(7, 101, 102), b(8, 102, 103)], 4, "clôture < MM5")
    # 10, 10,06 puis 10,03 : la moyenne est 10,03 pile, mais l'addition des nombres à virgule la met un cheveu au-dessus
    pile = P._signal_de_vente([b(1, 10), b(2, 10.06), b(3, 10.03)], 2, V("clôture < MM3"))
    ok = not pile and plat == ["FIN_DES_DONNEES"] * 4 and court == ("SIGNAL", "2026-01-06", 94.0) and dernier == [("FIN_DES_DONNEES", "2026-01-06", 90.0), None] * 2 and creux[0] == "FIN_DES_DONNEES"
    return ok and MJ.est_non_terminee({"motif": dernier[2][0], "date_sortie": dernier[2][1]}), (plat, court, dernier, creux)

@cas("W05 l'ordre : la séance d'achat compte ; signal de la veille avant le stop d'ouverture ; stop en séance avant le signal du soir ; trou")
def _():
    base = [b(i, 100) for i in range(1, 6)]
    achat = vente(base + [b(6, 100, 90), b(7, 95)], 5, "clôture < MM5")
    veille = vente(base + [b(6, 100, 97), b(7, 80, 82)], 5, "clôture < MM5", sl=.05)
    seance = vente(base + [b(6, 100, 97, l=90), b(7, 99)], 5, "clôture < MM5", sl=.05)
    duree = vente(base + [b(6, 100, 101), b(7, 101, 90), b(8, 88)], 5, "clôture < MM5", h=1)
    trou = vente(base + [b(6, 100, 97), b(12, 91, 92)], 5, "clôture < MM5", seances=["2026-01-%02d" % d for d in range(1, 13)])
    r = (achat, veille, seance, duree, trou)
    return r == (("SIGNAL", "2026-01-07", 95.0), ("SIGNAL", "2026-01-07", 80.0), ("SL", "2026-01-06", 95.0), ("HORIZON", "2026-01-07", 90.0), ("SIGNAL", "2026-01-12", 91.0)), r

@cas("W06 dividende : cours bruts, le détachement peut déclencher la vente ; il est compté")
def _():
    s = [b(i, 100) for i in range(1, 6)] + [b(6, 100, 101), b(7, 96, 96.5), b(8, 97)]
    r = P.vendre(s, 5, {"tp": V("clôture < MM5"), "sl": S, "horizon": A}, "vendre", dividendes=[{"date": "2026-01-07", "rendement": 0.05}])
    corrige = 96.5 * 5 > sum(x - 5.05 for x in (100, 100, 100, 101)) + 96.5       # cours corrigés : pas de signal
    return corrige and (r["motif"], r["date_sortie"], r["px"], round(r["dividende"], 4)) == ("SIGNAL", "2026-01-08", 97.0, 5.05), (corrige, r)

@cas("W07 une vraie ligne, Vinci : sous la moyenne 200 le 07-05-2010, pas le 13-04 ; le signal seul, sans achat ni gain")
def _():
    s = []
    with open("temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv", encoding="utf-8-sig", newline="") as fh:
        for l in csv.DictReader(fh):
            if l["valeur"] == "VINCI" and "2009-06-01" <= l["date"] <= "2010-12-31":
                s.append({"date": l["date"], "close": float(l["close"])})
    d = [x["date"] for x in s]
    k, q = d.index("2010-05-07"), d.index("2010-04-13")
    m = [float(sum(Fraction(str(x["close"])) for x in s[i - 199:i + 1]) / 200) for i in (k, q)]
    dit = [P._signal_de_vente(s, i, V("clôture < MM200")) for i in (k, q)]
    return dit == [True, False] and [s[k]["close"], round(m[0], 3), s[q]["close"], round(m[1], 3)] == [36.565, 39.397, 43.93, 38.514], (dit, s[k], s[q], m)

@cas("W08 le jour au hasard : la même règle, sa mémoire à elle")
def _():
    mem, dates, faux, differents = {}, P.calendrier_des_seances(FICTIFS), 0, 0
    e = {t: C2.mecanique_du_tirage(B, FICTIFS, V(t), .10, A, P, None, None, None, mem, seances=dates)[0] for t in ("clôture < MM20", "clôture > MM20", "clôture < MM5")}
    for j in range(210, 560, 7):
        o = {t: e[t]("SAFRAN", j) for t in e}
        for t in e:
            seul = B.jouer_une_entree("SAFRAN", FICTIFS["SAFRAN"], j, V(t), .10, A, P, None, seances=dates)
            faux += (seul["date_sortie"], seul["px"]) != (o[t]["date_sortie"], o[t]["px"])
        differents += o["clôture < MM20"]["date_sortie"] != o["clôture > MM20"]["date_sortie"]
    return not faux and differents > 20, (faux, differents)

@cas("W09 le laboratoire la lit : contrat, porte 0, empreinte ; le soir et la fiche suivie la refusent")
def _():
    lire = B.lire_module_du_jour(".")
    e = [B.empreinte_des_reglages(dict(FICHE, tp=t), lire) for t in ("clôture < MM200", "Cloture<mm200", "clôture > MM200", "clôture < MM20")]
    manques = [K.manques_du_contrat(dict(FICHE, sl=sl), ".") for sl in ("sans stop", "-10%")]
    f, motifs = dict(FICHE, sl="-10%", horizon="20", univers="SAF", etat_vie="QA"), []
    try:
        B.lecture_du_soir(".", f); motifs.append("acceptée")
    except ValueError as x:
        motifs.append(str(x))
    motifs += [str(B.fiche_suivie(".", f, {"SAF": "SAFRAN"})[2]), " ; ".join(K.manques_du_contrat(f, "."))]
    return all(x[1] for x in e) and e[0] == e[1] and len({x[0] for x in e}) == 3 and manques == [[], []] and B.seuil_de_la_fiche_ou_aucun(FICHE, "tp") == V("clôture < MM200") \
        and all("le soir ne sait pas suivre une position vendue sur signal" in m for m in motifs), (e, manques, motifs)

@cas("W10 la moulinette : la vente de la fiche, puis une liste où les deux sens se côtoient, relue sans écart")
def _():
    vois = {r["parametre"]: r for r in csv.DictReader(open("donnees/combinatoires/VOISINAGE.csv", encoding="utf-8"))}
    liste = "clôture < MM200;clôture < MM100;clôture > MM5"
    out = []
    for vv in (vois, dict(vois, vente_sur_signal={"parametre": "vente_sur_signal", "liste": liste, "unite": "", "raison": "épreuve"})):
        lignes, manques = PR.preparer(FICHE, vv, "E01", "2026-12-28 00h30 Paris", set())
        lignes = [dict(l, valide_par="Jean-Luc le 28-12-2026" if l["jouable"] == "OUI" else "") for l in lignes]
        motifs, versions = DE.verifier(lignes, FICHE, set()), DE.decliner(lignes)[1]
        ecarts = [x for x in versions if JV.controler_fusion(B, JV.fusionner(FICHE, x), x)]
        out.append((manques, motifs, sorted({x["tp"] for x in versions}), len(versions), len(ecarts)))
    faux = JV.controler_fusion(B, dict(JV.fusionner(FICHE, versions[0]), tp="clôture > MM200"), dict(versions[0], tp="clôture < MM200"))
    return [x[:3] + x[4:] for x in out] == [([], [], ["clôture < MM200"], 0), ([], [], sorted(liste.split(";")), 0)] and out[1][3] == 3 * out[0][3] and len(faux) == 1, (out, faux)

@cas("W11 la fiche complète et le témoin le disent et le font dans le bon sens")
def _():
    t = " ".join(FC.reglage({"tp": "clôture < MM200", "sl": "sans stop", "horizon": "aucune", "quand_jouer": "toujours"}))
    # témoin : acheté à 12 le 3 ; première clôture sous la moyenne 3 : le 5, (12 + 13 + 10) / 3 = 11,67 contre 10
    c = [10, 11, 12, 13, 10, 9]
    jeu = MT.jouer_a_la_cloture(["2026-01-0%d" % (i + 1) for i in range(6)], c, lambda s: [{"i": 2}], V("clôture < MM3"))
    return "Il vend le matin qui suit la première clôture sous la moyenne des 200 dernières." in t and "bjectif" not in t and jeu == [("2026-01-03", 12.0, "2026-01-05", 10.0, True)], (t, jeu)

@cas("W12 jouée par le juge sur cours inventés : chaque vente sur signal suit une clôture sous sa moyenne, aucune avant")
def _():
    f = dict(FICHE, tp="clôture < MM20", univers="EN,SAF", periode="2024-01-01 -> 2026-04-18", donnees_demandees="cours")
    signal = B.SignalNomme(lambda s: [{"i": i} for i in range(25, len(s) - 1, 17)], {}, "un achat toutes les 17 séances", racine=".")
    ops = B.jouer(f, FICTIFS, MN, signal, P)[0]
    faux = []
    for o in ops:
        s = FICTIFS[o["valeur"]]; d = [x["date"] for x in s]; j, z = d.index(o["date_entree"]), d.index(o["date_sortie"])
        sous = lambda k: s[k]["close"] * 20 < sum(x["close"] for x in s[k - 19:k + 1]) - 1e-6
        if o["motif"] == "SIGNAL" and (not sous(z - 1) or any(sous(k) for k in range(j, z - 1))):
            faux.append(o["date_entree"])
    return len(ops) > 20 and sum(o["motif"] == "SIGNAL" for o in ops) > 18 and not faux, (len(ops), faux[:3])
@cas("W13 jusqu'au jugement, cours inventés : ni objectif chiffré ni point mort, la raison est écrite ; la fiche courte le dit")
def _():
    courts = {v: s[:260] for v, s in FICTIFS.items()}
    f = dict(FICHE, tp="clôture < MM20", sl="-10%", univers="EN,SAF", periode="2024-01-02 -> 2026-06-01", donnees_demandees="cours")
    signal = B.SignalNomme(lambda s: [{"i": i} for i in range(25, len(s) - 1, 9)], {}, "un achat toutes les 9 séances", racine=".")
    ops = B.jouer(f, courts, MN, signal, P)[0]
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        B.juger(f, ops, courts, set(jours[:260]), MJ, B.charger_module(B.trouver(".", "MODULE_STATISTIQUES"), "sta"), P, mnemo=MN, mod_pos_sig=(signal,), racine=".")
    t = s.getvalue()
    # des mesures inventées : tout à 1, sauf ce qui choisit les phrases
    m = type("M", (dict,), {"__missing__": lambda self, cle: 1})(point_mort_constate_pct=None, positions_jamais_vendues=0, sorties_autres_pct=87)
    c = " ".join(FC.bloc_court(m, "clôture < MM200"))
    ok = len(ops) > 20 and "POINT MORT           NON DEFINI — vente sur signal" in t and "tp : vente sur signal" in t and "TP clôture < MM20 . SL -9.00%" in t
    return ok and "Vendu sur le signal 87 fois sur 100." in c and "bjectif" not in c, (len(ops), [x.strip() for x in t.splitlines() if "MORT" in x or "tp :" in x], c[:120])
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def main(argv):
    """La ligne de commande : le programme de la vente sur signal, avec les cas et les sabotages d'ici. [rend: 1] ①–⑪ : voir
    l'en-tête. [sort: non]"""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py")
    spec = importlib.util.spec_from_file_location("epreuves_de_la_vente_sur_signal", chemin)
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    base.CODE, base.SABOTAGES, base.__doc__ = CODE, SABOTAGES, __doc__
    return base.main(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
