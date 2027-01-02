#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_SANS_LES_BANQUES_Ven_01-01-2027.py — Ven 01-01-2027 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_SANS_LES_BANQUES.py (idées C-35, C-298 et C-86 du catalogue) aux réglages
des fiches FORCE-REL-60, FORCE-REL-21 et RSI14-SOUS-25, lus au registre. Les vrais cours sont ceux du témoin des 20 ans,
COUPÉS AU 12-10-2018, dernière séance avant l'examen (R-505) : rien d'après n'est regardé.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_SANS_LES_BANQUES_Ven_01-01-2027.py <racine> [--saboter]

LES ÉPREUVES
  B1 vrais cours, force relative (60 et 21 séances) : les signaux d'un second calcul, en fractions exactes, qui compte
     combien d'actions ont fait mieux au lieu de trier.
  B2 vrais cours, RSI : les signaux d'un second calcul, en décimales à 50 chiffres, qui compare hausses et baisses sans
     passer par le RSI.
  B3 une vraie ligne de cours par signal, calculée à la main (R-732) : voir `LIGNES_VRAIES`.
  B4 à la main : l'exclue sort AVANT le classement et sa place va à la suivante ; deux listes d'exclues sur une même vue ne
     se donnent pas leur classement ; une exclue ne donne aucun signal de RSI.
  B5 pas d'avenir et mémoire : à 60 jours répartis et 60 jours de signal, tous les cours coupés à ce jour et la série réduite
     à la mémoire déclarée donnent la même décision.
  B6 les banques : les clés `exclues` des trois fiches sont celles de BNP, GLE, ACA et CS (R-204) au référentiel ; aucune ne
     signale ; sans l'exclusion, toutes signalent.
  B7 sans exclue, les signaux sont exactement ceux des modules d'origine.
  B8 les achats comptés le 01-01-2027, à l'unité près, liste figée par son empreinte.
  B9 réglages mal formés, marché absent, dates en désordre : ValueError ; le juge accepte les trois fiches et refuse
     qu'elles ne demandent que « cours » ; la mémoire est celle des modules d'origine, ou l'attente + 1 si elle est plus longue.
  B10 l'attente de 100 séances du RSI : la vraie ligne SORTIE41 du 26-01-2000, 18e séance de sa série, signale sans attente et
     ne signale pas aux réglages de la fiche ; aucun signal de la fiche avant le rang 100, et il y en a sans attente ; à la
     main, un signal de rang 3 passe avec une attente de 3 et tombe avec 4.
LES SABOTAGES (--saboter) — chacun change le module en mémoire ; l'épreuve NOMMÉE doit rougir.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée, avec son témoin des 20 ans, son référentiel et son registre des stratégies.
④ CONDITIONS D'ENTRÉE — Les trois fiches sont au registre ; tests/EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py est à
  côté de ce fichier : la lecture des cours et la ligne de commande y sont écrites une fois (R-708).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage.
⑥ TRAITEMENT — les épreuves ; puis, par sabotage, le module changé en mémoire et les mêmes épreuves.
⑦ UNITÉ — Des séances ; une hausse est une fraction.
⑧ POURQUOI — R-731, R-732. Le fichier maître (2024 et après) n'est pas lu : il est après la date d'examen.
⑨ CE QUI CLOCHE — Les seconds calculs sont du même auteur que le module. L'empreinte de B8 a été prise avec ce module : elle
  dit qu'il n'a pas changé, pas qu'il est juste ; ce sont B1 et B2 qui le disent.
⑩ EFFET — Lit seulement.
⑪ TERMINAISON — Boucles bornées par le nombre de séances. [sort: oui — code]
"""
import bisect
import decimal
import hashlib
import importlib.util
import json
import os
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("epreuve_retour_moyenne", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py"))
commun = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(commun)

MODULE, FIN = "programmes/MODULE_SIGNAL_SANS_LES_BANQUES.py", commun.FIN
F60, F21, RSI = "FORCE-REL-60", "FORCE-REL-21", "RSI14-SOUS-25"
ACHATS = {F60: (1776, "90978c8ae4b72610"), F21: (898, "f04ddbc387ea475d"), RSI: (693, "4f240d99372a0828")}
# VRAIES LIGNES DU TÉMOIN, calculées à la main d'après les cours, pas d'après le module : (fiche, valeur, jour, case, attendu).
# Publicis, 02-01-2006 : 26,54 € soixante séances avant (07-10-2005), 29,40 € ce soir ; 7e hausse de l'indice, derrière AXA et
#   Crédit Agricole, donc 5e sans les banques. EDF, 01-02-2006 : 32,36 € le 03-01-2006, 36,60 € ce soir ; 3e hausse.
# SORTIE41, 26-01-2000, RSI : du 03 au 21-01, 1,12 € de hausses et 2,73 € de baisses ; puis −0,31, −0,14 et −0,12 € ; le RSI passe
#   de 25,8 à 24,9. C'est la 18e séance de la série : B3 la calcule avec une attente nulle, B10 vérifie que la fiche l'écarte.
_HAUT = 1.12 * (13 / 14) ** 3
_BAS = ((2.73 * 13 / 14 + 0.31) * 13 / 14 + 0.14) * 13 / 14 + 0.12
LIGNES_VRAIES = [(F60, "PUBLICIS_GROUPE", "2006-01-02", "hausse", 29.40 / 26.54 - 1), (F60, "PUBLICIS_GROUPE", "2006-01-02", "rang", 5),
                 (F21, "EDF", "2006-02-01", "hausse", 36.60 / 32.36 - 1), (F21, "EDF", "2006-02-01", "rang", 3),
                 (RSI, "SORTIE41", "2000-01-26", "rsi", 100 * _HAUT / (_HAUT + _BAS))]
# nom : (texte du module, remplaçant, épreuve qui doit rougir)
SABOTAGES = {
    "S1 banques classées": (" if v not in self._exclues}", "}", "B4"),
    "S2 banque achetée au RSI": ("return [] if marche.valeur in exclues else signaux", "return signaux", "B6"),
    "S3 classement partagé entre deux listes d'exclues": (
        'self._marche.une_fois(("sans_exclues", tuple(sorted(self._exclues))) + cle, calcul)', "self._marche.une_fois(cle, calcul)", "B4"),
    "S4 une action de trop": ("periode, saut, nombre)\n\n\ndef memoire_signaux_force", "periode, saut, nombre + 1)\n\n\ndef memoire_signaux_force", "B1"),
    "S5 dernière séance non comptée": ("exclues), periode, saut, nombre)", "exclues), periode, saut + 1, nombre)", "B3"),
    "S6 seuil du RSI décalé": ("x in _RSI.signaux_rsi2(ohlcv, periode, seuil, tendance, achat)", "x in _RSI.signaux_rsi2(ohlcv, periode, seuil + 1, tendance, achat)", "B2"),
    "S7 achète chaque soir sous le seuil": ("_RSI.signaux_rsi2(ohlcv, periode, seuil, tendance, achat)", '_RSI.signaux_rsi2(ohlcv, periode, seuil, tendance, "etat")', "B2"),
    "S8 lit la séance suivante": ("signaux = [x for x in _RSI.signaux_rsi2(ohlcv, periode, seuil, tendance, achat)",
                                  'signaux = [dict(x, i=x["i"] - 1) for x in _RSI.signaux_rsi2(ohlcv, periode, seuil, tendance, achat)', "B5"),
    "S9 classement lu à la dernière séance connue": (
        "self._marche.membres(jour, seances).items()",
        "self._marche.membres(max(b[-1]['date'] for b in self._marche._vue._series.values()), seances).items()", "B5"),
    "S10 exclues non contrôlées": ("    _COMMUN.controler_exclues(qui, exclues)\n", "", "B9"),
    "S11 marché absent admis": ("    if marche is None:", "    if False:", "B9"),
    "S12 dates non contrôlées": ('    _COMMUN.dates_controlees("signaux_rsi_sans_exclues", ohlcv)\n', "", "B9"),
    "S13 mémoire fausse": ("return max(_RSI.memoire_signaux_rsi2(periode, seuil, tendance, achat), chauffe + 1)", "return 101", "B9"),
    "S14 attente du RSI retirée": (' if x["i"] >= chauffe]', "]", "B10"),
    "S15 attente décalée d'une séance": ('x["i"] >= chauffe', 'x["i"] > chauffe', "B10"),
    "S16 attente non contrôlée": ('    _controler_chauffe("signaux_rsi_sans_exclues", chauffe)\n', "", "B9"),
    "S17 mémoire sans l'attente": ("return max(_RSI.memoire_signaux_rsi2(periode, seuil, tendance, achat), chauffe + 1)",
                                   "return _RSI.memoire_signaux_rsi2(periode, seuil, tendance, achat)", "B9"),
}


def second_force(morceaux, entieres, seances, dans, periode, saut, nombre, exclues):
    """Recalcule les signaux de force relative en fractions exactes, sans module ni vue.

    ① RÔLE — Une référence indépendante. ② CONTEXTE D'APPEL — `eprouver`, B1.
    ③ ENTRÉE — `morceaux` : [(valeur, séances sans trou)], ce que joue le juge · `entieres` : {valeur : toutes ses séances} ·
      `seances` : le calendrier · `dans(v, jour)` · les quatre réglages.
    ④ CONDITIONS D'ENTRÉE — Clôtures positives. ⑤ SORTIE — UNE valeur : l'ensemble des (jour, valeur). [rend: 1]
    ⑥ TRAITEMENT — la hausse de chaque membre non exclu, à chaque jour qui ouvre un mois pour au moins une valeur ;
      une hausse ne traverse jamais 21 séances sans cours ; une valeur signale ce jour-là si le mois change pour elle et si moins de `nombre` ont fait mieux (à égalité, le nom d'avant).
    ⑦ UNITÉ — Fraction. ⑧ POURQUOI — Compter ceux qui font mieux n'est pas trier. ⑨ CE QUI CLOCHE — Voir ⑨ de l'en-tête.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    ouvre = {(s[k]["date"], v) for v, s in morceaux for k in range(1, len(s)) if s[k]["date"][5:7] != s[k - 1]["date"][5:7]}
    jours, notes = {j for j, _v in ouvre}, {}
    rang = {d: k for k, d in enumerate(seances)}
    for v, s in entieres.items():
        suite = 0                                          # séances de suite depuis le dernier long trou
        for k in range(len(s)):
            j = s[k]["date"]
            suite = suite + 1 if k and rang[j] - rang[s[k - 1]["date"]] <= 21 else 1
            if suite > periode + saut and j in jours and v not in exclues and dans(v, j):
                notes.setdefault(j, {})[v] = Fraction(s[k - saut]["close"]) / Fraction(s[k - saut - periode]["close"])
    return {(j, v) for j, v in ouvre if v in notes.get(j, {})
            and sum(h > notes[j][v] or (h == notes[j][v] and w < v) for w, h in notes[j].items()) < nombre}


def second_rsi(morceaux, periode, seuil, chauffe, exclues):
    """Recalcule les passages sous le seuil sans former de RSI.

    ① RÔLE — Une référence indépendante. ② CONTEXTE D'APPEL — `eprouver`, B2.
    ③ ENTRÉE — `morceaux` : [(valeur, séances)] · les réglages. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble des (jour, valeur). [rend: 1]
    ⑥ TRAITEMENT — sommes lissées S ← S − S ÷ période + variation ; « RSI < seuil » s'écrit
      hausses × (100 − seuil) < seuil × baisses, sans division ; les `chauffe` premières séances d'un morceau ne comptent pas.
    ⑦ UNITÉ — Euros. ⑧ POURQUOI — Une autre écriture du même lissage de Wilder, à 50 chiffres.
    ⑨ CE QUI CLOCHE — Voir ⑨ de l'en-tête. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    trouves, D = set(), decimal.Decimal
    with decimal.localcontext() as c:
        c.prec = 50
        for v, s in morceaux:
            if v in exclues:
                continue
            haut = bas = D(0)
            avant = None
            for k in range(1, len(s)):
                x = D(s[k]["close"]) - D(s[k - 1]["close"])
                if k > periode:
                    haut, bas = haut - haut / periode, bas - bas / periode
                haut, bas = haut + max(x, D(0)), bas + max(-x, D(0))
                sous = None if k < periode or haut == bas == 0 else haut * (100 - seuil) < seuil * bas
                if sous and avant is False and k >= chauffe:
                    trouves.add((s[k]["date"], v))
                avant = sous
    return trouves


def eprouver(code, J, cours, lecture, mnemo, _fiche, racine):
    """Joue B1 à B10 sur un texte de module.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `commun.derouler`, une fois par texte (vrai ou saboté).
    ③ ENTRÉE — `code` : le texte du module · `J`, `cours`, `lecture`, `mnemo` : voir `lire_les_cours` · `racine`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom : (vrai si tenu, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le texte. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    import CONTRATS_DES_FICHIERS as C
    m = {"__file__": os.path.join(racine, MODULE), "__name__": "module_eprouve"}
    exec(compile(code, MODULE, "exec"), m)
    registre, r = C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES)), {}
    fiches = {i: registre[i] for i in (F60, F21, RSI)}
    regles = {i: json.loads(f["reglages_signal"]) for i, f in fiches.items()}
    signal = {i: m[f["fonction_signal"]] for i, f in fiches.items()}
    dans = lambda v, j: J.dans_l_indice(lecture["passages"].get(v, []), j)
    seances = [d for d in lecture["seances"] if d <= FIN]
    morceaux = [(v, s) for v in sorted(cours) for s in J.couper_aux_trous(cours[v], lecture["trous"].get(v, []))]
    vue = J.VueDuMarche(cours, sorted(cours), lecture)
    lus = {i: {(s[x["i"]]["date"], v) for v, s in morceaux for x in signal[i](s, vue.pour(v), **regles[i])} for i in fiches}
    if not hasattr(commun, "_attendus_sans_banques"):      # les seconds calculs ne dépendent pas du module : une fois suffit
        commun._attendus_sans_banques = {i: second_force(morceaux, cours, seances, dans, **regles[i]) for i in (F60, F21)}
        q = regles[RSI]
        commun._attendus_sans_banques[RSI] = second_rsi(morceaux, q["periode"], q["seuil"], q["chauffe"], q["exclues"])
    attendus = commun._attendus_sans_banques
    dit = lambda i: "%s : %d signaux, %d au second calcul, %d écart(s)" % (i, len(lus[i]), len(attendus[i]), len(lus[i] ^ attendus[i]))
    r["B1 vrais cours, force relative : le second calcul"] = (
        all(lus[i] == attendus[i] and lus[i] for i in (F60, F21)), " ; ".join(map(dit, (F60, F21))))
    r["B2 vrais cours, RSI : le second calcul"] = (lus[RSI] == attendus[RSI] and bool(lus[RSI]), dit(RSI))

    x = []
    for i, v, jour, cle, attendu in LIGNES_VRAIES:
        reglages = dict(regles[i], chauffe=0) if i == RSI else regles[i]
        rendu = [g[cle] for w, s in morceaux if w == v for g in signal[i](s, vue.pour(v), **reglages) if s[g["i"]]["date"] == jour]
        x.append((i, v, jour, rendu, len(rendu) == 1 and abs(rendu[0] - attendu) < 1e-9))
    r["B3 vraies lignes à la main"] = (all(q[-1] for q in x), x)

    jours = ["2001-01-29", "2001-01-30", "2001-01-31", "2001-02-01"]
    jeu = {n: [{"date": d, "close": c} for d, c in zip(jours, l)] for n, l in
           {"A": [100, 100, 110, 110], "N": [100, 100, 150, 150], "Z": [100, 100, 105, 105]}.items()}
    petite = J.VueDuMarche(jeu, sorted(jeu), None)
    fr, rsi = m["signaux_force_relative_sans_exclues"], m["signaux_rsi_sans_exclues"]
    x = [[v for v in sorted(jeu) if fr(jeu[v], petite.pour(v), 2, 0, 1, e)] for e in (["N"], [], ["N", "A"], ["N"])]
    x.append([[g["i"] for g in rsi(s, J.VueDuMarche({"A": s}, ["A"], None).pour("A"), 2, 30, 0, "passage", 0, e)]
              for s in [[{"date": d, "close": c} for d, c in zip(jours, (10, 11, 10, 9))]] for e in ([], ["A"])])
    r["B4 l'exclue sort avant le classement"] = (x == [["A"], ["N"], ["Z"], ["A"], [[3], []]], x)

    faux, vus, dates = [], 0, {v: [b["date"] for b in s] for v, s in cours.items()}
    memoire = {i: m["memoire_" + fiches[i]["fonction_signal"]](**regles[i]) for i in fiches}
    tous = set().union(*lus.values())
    for j in commun.jours_a_couper(seances, tous):
        coupe = {v: s[:bisect.bisect_right(dates[v], j)] for v, s in cours.items()}
        coupe = {v: s for v, s in coupe.items() if s}
        vc = J.VueDuMarche(coupe, sorted(coupe), lecture)
        for v, s in coupe.items():
            if s[-1]["date"] != j:
                continue
            s = J.couper_aux_trous(s, lecture["trous"].get(v, []))[-1]
            for i in fiches:
                vus, court = vus + 1, s[-memoire[i]:]
                if any(g["i"] == len(court) - 1 for g in signal[i](court, vc.pour(v), **regles[i])) != ((j, v) in lus[i]):
                    faux.append((i, j, v))
    r["B5 pas d'avenir"] = (vus > 9000 and not faux, "%d décisions coupées, %d écart(s) %s" % (vus, len(faux), faux[:2]))

    banques, x = sorted(mnemo[c] for c in ("BNP", "GLE", "ACA", "CS")), {}
    for i in fiches:
        large = dict(regles[i], nombre=40) if i != RSI else regles[i]
        compte = lambda e: {v: sum(len(signal[i](s, vue.pour(v), **dict(large, exclues=e))) for w, s in morceaux if w == v) for v in banques}
        x[i] = (sorted(regles[i]["exclues"]) == banques, compte(regles[i]["exclues"]), compte([]))
    r["B6 banques exclues"] = (all(a and not any(b.values()) and all(c.values()) for a, b, c in x.values()), x)

    force = lambda s, v, q: m["_FORCE"].signaux_force_relative(s, vue.pour(v), q["periode"], q["saut"], q["nombre"])
    ecarts = [(i, v) for i in fiches for v, s in morceaux if signal[i](s, vue.pour(v), **dict(regles[i], exclues=[])) != (
        force(s, v, regles[i]) if i != RSI else [g for g in m["_RSI"].signaux_rsi2(s, 14, 25, 0) if g["i"] >= 100])]
    r["B7 sans exclue, les signaux d'origine"] = (not ecarts, "%d écart(s) sur %d séries" % (len(ecarts), 3 * len(morceaux)))

    suivante, x = dict(zip(seances, seances[1:])), {}
    for i in fiches:
        achats = []
        for jour, v in lus[i]:
            s, n = cours[v], suivante.get(jour)
            k = bisect.bisect_left([b["date"] for b in s], n) if n else len(s)
            if n and dans(v, n) and k < len(s) and s[k]["date"] == n and s[k].get("open") and J.achat_admis(v, s, k, lecture):
                achats.append("%s %s" % (jour, v))
        x[i] = (len(achats), hashlib.sha256("\n".join(sorted(achats)).encode("utf-8")).hexdigest()[:16])
    r["B8 achats comptés le 01-01-2027"] = (x == ACHATS, x)

    rangs = lambda c: [(s[g["i"]]["date"], v, g["i"]) for v, s in morceaux for g in rsi(s, vue.pour(v), **dict(regles[RSI], chauffe=c))]
    libres, tenus, ligne = rangs(0), rangs(regles[RSI]["chauffe"]), ("2000-01-26", "SORTIE41", 17)
    quatre = [{"date": d, "close": c} for d, c in zip(jours, (10, 11, 10, 9))]
    bord = [[g["i"] for g in rsi(quatre, petite.pour("A"), 2, 30, 0, "passage", c, [])] for c in (3, 4)]
    tot = [len([x for x in l if x[2] < 100]) for l in (libres, tenus)]
    r["B10 l'attente de 100 séances du RSI"] = (
        regles[RSI]["chauffe"] == 100 and ligne in libres and ligne not in tenus and tot[0] > 0 and tot[1] == 0 and bord == [[3], []],
        "signaux avant le rang 100 : %d sans attente, %d avec ; à la main : %s" % (tot[0], tot[1], bord))

    a, va = jeu["A"], petite.pour("A")
    refus = {"exclues en texte": lambda: fr(a, va, 2, 0, 1, "AXA"), "exclues en double": lambda: fr(a, va, 2, 0, 1, ["B", "B"]),
             "marché absent": lambda: fr(a, None, 2, 0, 1, []), "période 0": lambda: fr(a, va, 0, 0, 1, []),
             "ordre inverse": lambda: fr(a[::-1], va, 2, 0, 1, []), "RSI, exclues en texte": lambda: rsi(a, va, 2, 30, 0, "passage", 0, "AXA"),
             "RSI, marché absent": lambda: rsi(a, None, 2, 30, 0, "passage", 0, []), "RSI, seuil 0": lambda: rsi(a, va, 2, 0, 0, "passage", 0, []),
             "RSI, seuil 0 sur une exclue": lambda: rsi(a, va, 2, 0, 0, "passage", 0, ["A"]),
             "RSI, ordre inverse": lambda: rsi(a[::-1], va, 2, 30, 0, "passage", 0, []),
             "RSI, attente négative": lambda: rsi(a, va, 2, 30, 0, "passage", -1, []), "RSI, attente en texte": lambda: rsi(a, va, 2, 30, 0, "passage", "100", []),
             "RSI, attente vraie": lambda: rsi(a, va, 2, 30, 0, "passage", True, [])}
    refus.update({"%s sans les autres valeurs" % i: (lambda f: lambda: J.signal_de_la_fiche(racine, dict(f, donnees_demandees="cours")))(f)
                  for i, f in fiches.items()})
    admis = [n for n, g in refus.items() if not commun.leve(g)]
    joues = [i for i, f in fiches.items() if commun.leve(lambda: J.signal_de_la_fiche(racine, f)) or J.manques_du_jeu(f)]
    memoires = [memoire[i] for i in fiches]
    longue = m["memoire_" + fiches[RSI]["fonction_signal"]](**dict(regles[RSI], chauffe=700))   # attente plus longue que l'oubli
    r["B9 refus et mémoire"] = (not admis and not joues and memoires == [2, 2, 615] and longue == 701,
                                "%d refus attendus, admis à tort : %s ; fiches refusées : %s ; mémoires %s" % (len(refus), admis or "aucun", joues or "aucune", memoires))
    return r


def main(argv):
    """La ligne de commande. ① RÔLE — voir `commun.derouler`. ② CONTEXTE D'APPEL — le lancement. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — `derouler` n'affiche que la première des trois fiches. ⑩ EFFET — imprime.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    return commun.derouler(argv, __doc__, F60, MODULE, SABOTAGES, eprouver, commun.lire_les_cours)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
