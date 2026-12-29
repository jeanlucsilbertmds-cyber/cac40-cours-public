#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_ECART_ATTENDU_Lun_28-12-2026.py — Lun 28-12-2026 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_ECART_ATTENDU.py (idée C-203 du catalogue, l'action en retard sur les
autres) aux réglages de la fiche ECART-ATTENDU-60, lus au registre. Les vrais cours sont ceux du témoin des 20 ans, COUPÉS AU
12-10-2018, dernière séance avant l'examen (R-505) : rien d'après n'est regardé.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_ECART_ATTENDU_Lun_28-12-2026.py <racine> [--saboter]

LES ÉPREUVES
  Q1 vrais cours : le module rend, au signal près, ceux du CALCUL LENT, qui refait tout le marché chaque soir comme le compte du
     24-12-2026 (etudes/FILE_DES_STRATEGIES_2026-12-24/compter1.py).
  Q2 vrais cours : les 2 117 achats relevés le 27-12-2026, AVANT que le module existe, par le calcul rapide d'essai
     (etudes/C203_ECART_AU_PRIX_ATTENDU_2026-12-27/) ; leur liste est figée ici par son empreinte.
  Q3 à la main : l'action fait +0,1, −0,1, −3 %, les autres +1, −1, 0 % → pente 0,1, écart −1 % ; et le jugement : de tailles
     1 à 10, −9,5 ne dépasse pas PLUS de 90 % ; −11, oui ; +11, non ; une taille manquante, on ne sait pas.
  Q4 une vraie ligne : Vinci, le jeudi 13-05-2010 ; l'écart refait mot à mot sur la règle, en fractions exactes.
  Q5 marché inventé (8 actions, 260 séances, cours manquants, entrées et sorties de l'indice, une séance où une action seule
     manque) : mêmes signaux que le calcul lent, série entière et série commencée en route.
  Q6 pas d'avenir et mémoire, marché inventé : chaque soir, tous les cours coupés à ce soir et la série réduite à la mémoire
     déclarée donnent la même décision. Et sur les vrais cours, à 20 soirs répartis et 20 soirs de signal.
  Q7 les banques : les clés `exclues` de la fiche sont celles de BNP, GLE, ACA et CS (R-204) au référentiel ; aucune ne
     signale ; sans l'exclusion, chacune signalerait.
  Q8 réglages, dates, clôtures, marché mal formés : ValueError ; un marché immobile ne signale pas et ne plante pas ; le juge
     accepte la fiche et refuse qu'elle ne demande que « cours ».
  Q9 marchés inventés À LONGS TROUS (plus de 20 séances, et juste 20) : le calcul lent, le calcul entier dans l'ordre des
     noms, à l'envers et mêlé, puis chaque soir seul, donnent les mêmes signaux ; et un trou ne fait rien lever.
LES SABOTAGES (--saboter) — chacun change le module en mémoire ; l'épreuve NOMMÉE doit rougir ; seule celle-là est jouée.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée, avec son témoin des 20 ans, son référentiel et son registre des stratégies.
④ CONDITIONS D'ENTRÉE — La fiche est au registre ; tests/EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py est à côté
  de ce fichier : la lecture des cours et la ligne de commande y sont écrites une fois (R-708).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage.
⑥ TRAITEMENT — les épreuves ; puis, par sabotage, le module changé en mémoire et l'épreuve visée.
⑦ UNITÉ — Fractions ; des séances.
⑧ POURQUOI — R-731, R-732. Le fichier maître (2024 et après) n'est pas lu : il est après la date d'examen.
⑨ CE QUI CLOCHE — ① Le calcul lent suit le premier compte, du même assistant. ② Un sabotage n'est joué que contre l'épreuve
  qu'il vise : qu'il soit vu ailleurs n'est pas dit.
⑩ EFFET — Lit seulement.
⑪ TERMINAISON — Boucles bornées par le nombre de séances. [sort: oui — code]
"""
import bisect
import hashlib
import importlib.util
import json
import os
import random
import sys
from fractions import Fraction

import numpy as np

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("epreuve_retour_moyenne", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py"))
commun = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(commun)

FICHE, MODULE, FIN = "ECART-ATTENDU-60", "programmes/MODULE_SIGNAL_ECART_ATTENDU.py", commun.FIN
NOMS = ("periode", "minimum", "passe", "passe_minimum", "part", "exclues")
ACHATS, EMPREINTE = 2117, "646da9d1aea72923e822f22d11a4f2f7ae0236a2e6bad6031209d19b12ef9705"
PETITS = (10, 9, 30, 27, .8, ["H"])       # les réglages du marché inventé
# ceux de Q9 : une fenêtre plus longue que le trou, sinon il ne s'y voit pas ; le second a un passé qui enjambe le trou
MOYENS = ((30, 27, 40, 36, .8, ["H"]), (24, 21, 70, 55, .8, ["H"]))
# nom : (texte du module, remplaçant, épreuve qui doit rougir)
SABOTAGES = {
    "S1 en avance au lieu d'en retard": ("return ecart < 0 and", "return ecart > 0 and", "Q3"),
    "S2 part atteinte au lieu de dépassée": ("/ len(ranges) > part", "/ len(ranges) >= part", "Q3"),
    "S3 écart manquant lu comme un non": ("        return None\n    return ecart < 0", "        return False\n    return ecart < 0", "Q3"),
    "S4 signe de l'écart": ("e = -((fin[1] + 1)", "e = ((fin[1] + 1)", "Q3"),
    "S5 pente oubliée": ("pente = (xy - x * y / n) / (xx - x * x / n)", "pente = 0.0", "Q4"),
    "S6 origine oubliée": ("origine = y / n - pente * x / n", "origine = 0.0", "Q3"),
    "S7 l'action comptée parmi les autres": ("x, n = (t[0] - y) / (t[1] - 1), n + 1", "x, n = t[0] / t[1], n + 1", "Q4"),
    "S8 chaque soir au lieu du premier": ("if ce_soir and avant is False:", "if ce_soir:", "Q5"),
    "S9 veille inconnue admise": ("if ce_soir and avant is False:", "if ce_soir and not avant:", "Q5"),
    "S10 une séance de trop dans la fenêtre": ("debut = suite[-1 - self.periode]", "debut = suite[max(0, len(suite) - 2 - self.periode)]", "Q5"),
    "S11 une variation de moins admise": ("if n >= self.minimum and", "if n >= self.minimum - 1 and", "Q5"),
    "S12 un écart passé de moins admis": ("len(ranges) < passe_minimum", "len(ranges) < passe_minimum - 1", "Q3"),
    "S13 variation à travers une séance absente": ("_variation(a, b, w) if a[\"date\"] == self.cal[self.rang[d] - 1] else None", "_variation(a, b, w)", "Q5"),
    "S14 composition du premier jour gardée": ("e, (qui, m) = None, self.composition(k)", "e, (qui, m) = None, self.composition(min(k, self.periode))", "Q5"),
    "S15 séances sans cours de la valeur oubliées": ("            saut = True\n            for d in sorted(", "            for d in () and sorted(", "Q5"),
    "S16 écarts trop vieux gardés": ("        if vieux is not None:", "        if False:", "Q5"),
    "S17 regarde le cours du lendemain": ("if ce_soir and avant is False:",
                                          "if ce_soir and avant is False and (i + 1 >= len(dates) or ohlcv[i + 1][\"close\"] > ohlcv[i][\"close\"]):", "Q6"),
    "S18 soir isolé : arrêt trop tôt": ("if aussi_grands > (1 - part) * passe + 1:", "if aussi_grands > 0:", "Q6"),
    "S19 passé trop court": ("self.long = periode + passe + 2", "self.long = periode + passe", "Q6"),
    "S20 banques non exclues": ("    if marche.valeur in exclues or not dates:", "    if not dates:", "Q7"),
    "S21 clôture nulle admise": ("if not (0 < a < math.inf and 0 < b < math.inf):", "if False:", "Q8"),
    "S22 marché immobile non prévu": (" and xx - x * x / n > 1e-12 * xx:", ":", "Q8"),
    "S24 cours d'avant un long trou comptés chez les autres": ("for w, retour in m.items() if d > retour)", "for w, retour in m.items())", "Q9"),
    "S25 retour oublié dans la clé des sommes": ("setdefault(frozenset(retours.items()),", "setdefault(frozenset(retours),", "Q9"),
    "S26 morceaux de passé réunis malgré le vide entre eux": ("if a <= jour and de <= b else (de, jour)", "if True else (de, jour)", "Q9"),
    "S27 passé d'avant un long trou cru connu": ("de = max(debut, s[0][\"date\"])", "de = debut", "Q9"),
    "S23 part de 1 admise": ("not 0 <= part < 1", "not 0 <= part <= 1", "Q8"),
}


def calcul_lent(cours, dans, seances, periode, minimum, passe, passe_minimum, part, exclues):
    """Recalcule les signaux en refaisant tout le marché chaque soir, sans le module ni la vue du juge.

    ① RÔLE — La référence. ② CONTEXTE D'APPEL — `eprouver`, Q1 et Q5.
    ③ ENTRÉE — `cours` · `dans(v, jour)` : vrai si dans l'indice · `seances` : le calendrier · les six réglages.
    ④ CONDITIONS D'ENTRÉE — Clôtures positives. ⑤ SORTIE — UNE valeur : l'ensemble des (jour, valeur). [rend: 1]
    ⑥ TRAITEMENT — un tableau valeurs × séances ; chaque soir, pour chaque membre qui a un cours : la droite par les écarts à la
      moyenne, les restes, leurs cumuls (`cumsum`), leur moyenne changée de signe ; puis, soir par soir, la part des écarts
      passés plus petits, comptée un par un. Après plus de 20 séances absentes, les cours d'avant ne comptent plus.
    ⑦ UNITÉ — Fractions. ⑧ POURQUOI — Aucune somme gardée d'un soir à l'autre : c'est la règle, mot à mot.
    ⑨ CE QUI CLOCHE — Voir ⑨ de l'en-tête. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    noms, rang, n = sorted(cours), {d: k for k, d in enumerate(seances)}, len(seances)
    c = np.full((len(noms), n), np.nan)
    for a, v in enumerate(noms):
        for b in cours[v]:
            c[a, rang[b["date"]]] = b["close"]
    la = np.array([[dans(v, d) for d in seances] for v in noms]) & ~np.isnan(c)
    var, ecarts = np.full_like(c, np.nan), np.full_like(c, np.nan)
    var[:, 1:] = c[:, 1:] / c[:, :-1] - 1
    retour = np.zeros(c.shape, int)        # rang du premier cours depuis le dernier long trou
    for a in range(len(noms)):
        ks = np.where(~np.isnan(c[a]))[0]
        for avant, k in zip(ks, ks[1:]):
            retour[a, k] = k if k - avant - 1 > 20 else retour[a, avant]
    for i in range(periode, n):
        m = np.where(la[:, i])[0]
        r = var[m, i - periode + 1:i + 1]
        connu = ~np.isnan(r) & (np.arange(i - periode + 1, i + 1) > retour[m, i][:, None])
        z = np.where(connu, r, 0)
        somme, nombre = z.sum(0), connu.sum(0)
        for q, a in enumerate(m):
            autres = nombre - connu[q]
            g = connu[q] & (autres > 0)
            if g.sum() < minimum:
                continue
            y, x = z[q][g], (somme - z[q])[g] / autres[g]
            dx, dy = x - x.mean(), y - y.mean()
            ecarts[a, i] = -np.cumsum(dy - (dx * dy).sum() / (dx ** 2).sum() * dx).mean()
    trouves = set()
    for a, v in enumerate(noms):
        avant = None
        for i in range(periode + passe - 1, n):
            p = np.abs(ecarts[a, max(0, i - passe):i])
            p = p[~np.isnan(p)]
            e = ecarts[a, i]
            soir = None if np.isnan(e) or len(p) < passe_minimum else bool(e < 0 and (p < abs(e)).sum() / len(p) > part)
            if soir and avant is False and i > periode + passe - 1 and v not in exclues:
                trouves.add((seances[i], v))
            avant = soir
    return trouves


def marche_invente():
    """Fabrique le marché de Q5 et Q6.

    ① RÔLE — Un petit marché où tout ce qui gêne arrive. ② CONTEXTE D'APPEL — `eprouver`.
    ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — TROIS valeurs : {valeur : séances} ; les dates ; {valeur : passages}. [rend: 3]
    ⑥ TRAITEMENT — tirage figé : un mouvement commun, un propre à chacune, des décrochages ; 2 % de cours manquants ; C entre
      dans l'indice à la séance 60 ; D en sort à la 150.
    ⑦ UNITÉ — euros. ⑧ POURQUOI — le calcul lent y prend une seconde, contre vingt sur les vrais cours : chaque sabotage peut y
      être jugé. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    h = random.Random(203)
    jours = ["%d-%02d-%02d" % (2001 + k // 240, k // 20 % 12 + 1, k % 20 + 1) for k in range(260)]
    prix, series = {v: 100.0 for v in "ABCDEFGH"}, {v: [] for v in "ABCDEFGH"}
    for d in jours:
        tous = h.gauss(0, .01)
        for v in series:
            prix[v] *= 1 + tous * (.5 + .1 * ord(v) % 1) + h.gauss(0, .008) - (.05 if h.random() < .02 else 0)
            if h.random() > .02:
                series[v].append({"date": d, "close": round(prix[v], 2)})
    entrees = {v: [(jours[0], None)] for v in series}
    entrees.update(C=[(jours[60], None)], D=[(jours[0], jours[150])])
    return series, jours, entrees


def marche_a_trous(graine):
    """Fabrique un marché de Q9 : celui de Q5 par la forme, avec de longs trous.

    ① RÔLE — Le cas que Q5 et Q6 n'ont pas. ② CONTEXTE D'APPEL — `eprouver`. ③ ENTRÉE — `graine` : le tirage.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — TROIS valeurs, comme `marche_invente`. [rend: 3]
    ⑥ TRAITEMENT — huit actions, 260 séances ; A, C, E et G perdent chacune 20, 21, 35 ou 60 séances d'affilée, deux fois ; B entre
      dans l'indice à la séance 70 ; D et F en sortent, puis y reviennent. ⑦ UNITÉ — euros. ⑧ POURQUOI — les trous sont dans l'indice : l'action revenue compte tout de
      suite parmi les autres. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    h = random.Random(graine)
    series, jours, _entrees = marche_invente()
    absents = {v: {k for debut in (h.randrange(25, 110), h.randrange(140, 195)) for k in range(debut, debut + h.choice((20, 21, 35, 60)))}
               for v in "ACEG"}
    prix, series = {v: 100.0 for v in series}, {v: [] for v in series}
    for k, d in enumerate(jours):
        tous = h.gauss(0, .01)
        for v in series:
            prix[v] *= 1 + tous * (.5 + .1 * ord(v) % 1) + h.gauss(0, .008) - (.05 if h.random() < .02 else 0)
            if k not in absents.get(v, ()):
                series[v].append({"date": d, "close": round(prix[v], 2)})
    entrees = {v: [(jours[70] if v == "B" else jours[0], None)] for v in series}
    for v in "DF":
        sortie = h.randrange(40, 120)
        entrees[v] = [(jours[0], jours[sortie]), (jours[sortie + h.randrange(60, 120)], None)]
    return series, jours, entrees


def eprouver(code, J, cours, lecture, mnemo, fiche, racine):
    """Joue Q1 à Q9 sur un texte de module, ou la seule épreuve que vise le sabotage reconnu dans ce texte.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `derouler`, une fois par texte (vrai ou saboté).
    ③ ENTRÉE — `code` : le texte du module · `J`, `cours`, `lecture`, `mnemo` : voir `lire_les_cours` · `fiche` · `racine`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom : (vrai si tenu, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le texte. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    with open(os.path.join(racine, MODULE), encoding="utf-8") as fh:
        vrai = fh.read()
    visees = {q for a, b, q in SABOTAGES.values() if code != vrai and vrai.replace(a, b) == code}
    joue = lambda q: not visees or q in visees
    m = {"__file__": os.path.join(racine, MODULE)}
    exec(compile(code, MODULE, "exec"), m)
    f, reglages, r = m["signaux_ecart_attendu"], json.loads(fiche["reglages_signal"]), {}
    regles = [reglages[c] for c in NOMS]
    dans = lambda v, j: J.dans_l_indice(lecture["passages"].get(v, []), j)
    seances = [d for d in lecture["seances"] if d <= FIN]
    lus = {}
    if joue("Q1") or joue("Q2"):
        vue = J.VueDuMarche(cours, sorted(cours), lecture)
        lus = {(x[g["i"]]["date"], v): g["ecart"] for v, s in cours.items() for x in J.couper_aux_trous(s, lecture["trous"].get(v, []))
               for g in f(x, vue.pour(v), *regles)}
        attendus = calcul_lent(cours, dans, seances, *regles)
        r["Q1 vrais cours : les signaux du calcul lent"] = (
            set(lus) == attendus, "%d signaux du module, %d du calcul lent, %d écart(s)" % (len(lus), len(attendus), len(set(lus) ^ attendus)))
        suivante = dict(zip(seances, seances[1:]))
        achats = sorted("%s %s" % (j, v) for j, v in lus if j in suivante and dans(v, suivante[j]))
        e = hashlib.sha256("\n".join(achats).encode("utf-8")).hexdigest()
        r["Q2 vrais cours : les achats relevés avant le module"] = (
            (len(achats), e) == (ACHATS, EMPREINTE), "%d achats, empreinte %s" % (len(achats), e[:16]))
    if joue("Q3"):
        D = ["2001-01-0%d" % k for k in range(1, 5)]
        suite = lambda *v: [{"date": d, "close": c} for d, c in zip(D, [100.0] + [100 * v[0], 100 * v[0] * v[1], 100 * v[0] * v[1] * v[2]])]
        petit = {"A": suite(1.001, .999, .97), "B": suite(1.01, .99, 1), "C": suite(1.01, .99, 1)}
        E = m["_Ecarts"](J.VueDuMarche(petit, ["A", "B", "C"], None).pour("A"), 3, 3, 1, D[-1])
        e, juger = E.ecart(3), m["_en_retard"]
        # moyennes : y −1 %, x 0 ; pente (0,1 + 0,1) ÷ 2 = 0,1 ; restes 1, 1, −2 % ; cumuls 1, 2, 0 % ; écart −1 %
        x = [juger(list(range(1, 11)), v, 10, .9) for v in (-9.5, -11, 11, None)] + [juger([1, 2], -3, 3, .9)]
        r["Q3 à la main"] = (abs(e + .01) < 1e-12 and x == [False, True, False, None, None], (e, x))
    if joue("Q4"):
        # LA VRAIE LIGNE (R-732) : clôtures de Vinci au témoin, 12-05 puis 13-05-2010 ; la composition est celle du 13
        jour, k = "2010-05-13", seances.index("2010-05-13")
        index = {v: {b["date"]: Fraction(b["close"]) for b in s} for v, s in cours.items() if dans(v, jour)}
        index = {v: t for v, t in index.items() if jour in t}
        x, y = [], []
        for q in range(k - 59, k + 1):
            va = {v: t[seances[q]] / t[seances[q - 1]] - 1 for v, t in index.items() if seances[q] in t and seances[q - 1] in t}
            if "VINCI" in va and len(va) > 1:
                y.append(va.pop("VINCI"))
                x.append(Fraction(float(sum(va.values()) / len(va))))
        mx, my = sum(x) / len(x), sum(y) / len(y)
        pente = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
        cumul, cumuls = Fraction(0), []
        for a, b in zip(x, y):
            cumul += b - my - pente * (a - mx)
            cumuls.append(cumul)
        exact = float(-sum(cumuls) / len(cumuls))
        serie = [b for b in cours["VINCI"] if b["date"] == jour]
        g = f(serie, J.VueDuMarche(cours, sorted(cours), lecture).pour("VINCI"), *regles)
        r["Q4 la vraie ligne de Vinci, 13-05-2010"] = (
            len(g) == 1 and abs(g[0]["ecart"] - exact) < 1e-12 and round(exact, 5) == -.02606 and abs(cumul) < 1e-15,
            "clôture %s ; %d séances ; écart exact %.8f, module %s" % (serie[0]["close"], len(y), exact, g))
    if joue("Q5") or joue("Q6"):
        series, jours, entrees = marche_invente()
        ici, lu = (lambda v, j: J.dans_l_indice(entrees[v], j)), {"passages": entrees}
        vue = J.VueDuMarche(series, sorted(series), lu)
        entier = {(s[g["i"]]["date"], v) for v, s in series.items() for g in f(s, vue.pour(v), *PETITS)}
        lent = calcul_lent(series, ici, jours, *PETITS)
        tard = {(s[g["i"] + 120]["date"], v) for v, s in series.items()
                for g in f(s[120:], J.VueDuMarche(series, sorted(series), lu).pour(v), *PETITS)}
        voulu = {(j, v) for j, v in lent if j >= series[v][120]["date"]}
        r["Q5 marché inventé : les signaux du calcul lent"] = (
            entier == lent and tard == voulu and len(lent) > 20,
            "%d signaux du calcul lent, %d écart(s) ; série commencée en route : %d, %d écart(s)" % (
                len(lent), len(entier ^ lent), len(voulu), len(tard ^ voulu)))
    if joue("Q6"):
        memoire, faux, vus, oui = m["memoire_signaux_ecart_attendu"](*regles), [], 0, 0
        for c, lec, regle, signaux, soirs in ((series, lu, PETITS, entier, jours[35:]),) + ((
                (cours, lecture, regles, set(lus), sorted({l[q * len(l) // 20] for l in (seances, sorted({j for j, _v in lus}))
                                                          for q in range(20)})),) if lus else ()):
            for j in soirs:
                coupe = {v: s[:bisect.bisect_right([b["date"] for b in s], j)] for v, s in c.items()}
                coupe = {v: s for v, s in coupe.items() if s}
                vc = J.VueDuMarche(coupe, sorted(coupe), lec)
                for v, s in coupe.items():
                    if s[-1]["date"] == j:
                        vus, oui = vus + 1, oui + ((j, v) in signaux)
                        if any(g["i"] == memoire - 1 for g in f(s[-memoire:], vc.pour(v), *regle)) != ((j, v) in signaux):
                            faux.append((j, v))
        r["Q6 pas d'avenir, mémoire déclarée"] = (memoire == 1 and vus > 1500 and oui > 20 and not faux,
                                                  "%d décisions coupées dont %d signaux, %d écart(s) %s" % (vus, oui, len(faux), faux[:2]))
    if joue("Q7"):
        banques, vue = sorted(mnemo[c] for c in ("BNP", "GLE", "ACA", "CS")), J.VueDuMarche(cours, sorted(cours), lecture)
        sans = {v: len(f(cours[v], vue.pour(v), *regles[:5], [])) for v in banques}
        avec = [v for v in banques if f(cours[v], vue.pour(v), *regles)]
        r["Q7 banques exclues"] = (sorted(regles[5]) == banques and not avec and all(sans.values()),
                                   "%s ; sans l'exclusion %s ; avec %s" % (regles[5], sans, avec))
    if joue("Q8"):
        j4 = ["2001-01-%02d" % k for k in range(1, 13)]
        s = [{"date": d, "close": 100.0 + k % 3} for k, d in enumerate(j4)]
        plat = [{"date": d, "close": 50.0} for d in j4]
        vue = lambda a, b=plat: J.VueDuMarche({"A": a, "B": b}, ["A", "B"], None).pour("A")
        avec = lambda i, x: [x if k == i else v for k, v in enumerate((3, 3, 4, 3, .5, []))]
        mal = lambda x: (lambda: f(s, vue([dict(b, close=x) if k == 8 else b for k, b in enumerate(s)]), *avec(9, 0)))
        refus = {"période 2": lambda: f(s, vue(s), *avec(0, 2)), "période en texte": lambda: f(s, vue(s), *avec(0, "3")),
                 "minimum au-dessus": lambda: f(s, vue(s), *avec(1, 4)), "passé 0": lambda: f(s, vue(s), *avec(2, 0)),
                 "passé vrai": lambda: f(s, vue(s), *avec(3, True)), "passé minimum au-dessus": lambda: f(s, vue(s), *avec(3, 5)),
                 "part 1": lambda: f(s, vue(s), *avec(4, 1)), "part négative": lambda: f(s, vue(s), *avec(4, -.1)),
                 "part en texte": lambda: f(s, vue(s), *avec(4, "0,9")), "part NaN": lambda: f(s, vue(s), *avec(4, float("nan"))),
                 "exclues en texte": lambda: f(s, vue(s), *avec(5, "AXA")), "marché absent": lambda: f(s, None, *avec(9, 0)),
                 "ordre inverse": lambda: f(s[::-1], vue(s), *avec(9, 0)),
                 "clôture nulle": mal(0), "clôture négative": mal(-1), "clôture NaN": mal(float("nan")), "clôture vide": mal(""),
                 "clôture infinie": mal(float("inf")), "mémoire": lambda: m["memoire_signaux_ecart_attendu"](*avec(0, 2)),
                 "fiche sans les autres valeurs": lambda: J.signal_de_la_fiche(racine, dict(fiche, donnees_demandees="cours"))}
        admis = [n for n, g in refus.items() if not commun.leve(g)]
        immobile = []
        for a, b in ((s, plat), (plat, plat), ([], plat)):
            try:
                immobile.append(f(a, vue(a or s, b), *avec(9, 0)))
            except ZeroDivisionError as e:
                immobile.append("division par zéro : %s" % e)
        r["Q8 refus, marché immobile"] = (
            not admis and immobile == [[], [], []] and not commun.leve(lambda: J.signal_de_la_fiche(racine, fiche)) and J.manques_du_jeu(fiche) == [],
            "%d refus attendus, admis à tort : %s ; immobile %s" % (len(refus), admis or "aucun", immobile))
    if joue("Q9"):
        total, soirs_vus, faux = 0, 0, []
        for graine, regle in [(g, x) for g in range(9) for x in MOYENS]:
            debut = regle[0] + regle[2]
            series, jours, entrees = marche_a_trous(graine)
            lu, rang = {"passages": entrees}, {d: k for k, d in enumerate(jours)}
            # le soir de rang `debut` n'est pas jugé : il manque au module un écart de passé, que le calcul lent accepte
            lent = {x for x in calcul_lent(series, lambda v, j: J.dans_l_indice(entrees[v], j), jours, *regle) if x[0] > jours[debut]}
            total, morceaux = total + len(lent), []
            for v, s in sorted(series.items()):
                bords = [0] + [k for k in range(1, len(s)) if rang[s[k]["date"]] - rang[s[k - 1]["date"]] - 1 > 20] + [len(s)]
                morceaux += [(v, s[a:z]) for a, z in zip(bords, bords[1:])]
            for ordre, L in (("noms", morceaux), ("envers", morceaux[::-1]), ("mêlé", random.Random(graine).sample(morceaux, len(morceaux)))):
                vue = J.VueDuMarche(series, sorted(series), lu)
                e = {(s[g["i"]]["date"], v) for v, s in L for g in f(s, vue.pour(v), *regle)} ^ lent
                faux += [(graine, ordre) + x for x in sorted(e)]
            for j in jours[debut + 1:]:
                coupe = {v: [b for b in s if b["date"] <= j] for v, s in series.items()}
                coupe = {v: s for v, s in coupe.items() if s}
                vue = J.VueDuMarche(coupe, sorted(coupe), lu)
                for v, s in coupe.items():
                    if s[-1]["date"] == j:
                        soirs_vus += 1
                        if bool(f(s[-1:], vue.pour(v), *regle)) != ((j, v) in lent):
                            faux.append((graine, "soir seul", j, v))
        r["Q9 longs trous : le même résultat dans tous les ordres"] = (
            total > 100 and not faux, "%d signaux, %d soirs seuls, %d écart(s) %s" % (total, soirs_vus, len(faux), faux[:3]))
    return r


def main(argv):
    """La ligne de commande. ① RÔLE — voir `derouler`. ② CONTEXTE D'APPEL — le lancement. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — imprime. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    return commun.derouler(argv, __doc__, FICHE, MODULE, SABOTAGES, eprouver, commun.lire_les_cours)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
