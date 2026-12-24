#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_PEU_LIQUIDES_Jeu_24-12-2026.py — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_PEU_LIQUIDES.py (idée C-282 du catalogue, les actions les moins faciles à
revendre) aux réglages de la fiche PEU-LIQUIDES-60, lus au registre. Les vrais cours sont ceux du témoin des 20 ans, COUPÉS
AU 12-10-2018, dernière séance avant l'examen (R-505) : rien d'après n'est regardé.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_PEU_LIQUIDES_Jeu_24-12-2026.py <racine> [--saboter]

LES ÉPREUVES
  P1 vrais cours : le module rend les signaux d'un second calcul, écrit ici en fractions à 60 décimales, qui compte combien
     d'actions font mieux au lieu de trier.
  P2 vrais cours : les achats sont, à l'unité près, les 892 comptés le 24-12-2026 AVANT que le module existe (BACKLOG
     A-1659) ; leur liste est figée ici par son empreinte.
  P3 le classement à la main : clôtures 100, 110, 99, volumes 1, 10, 10 → (0,1 ÷ 1 100 + 0,1 ÷ 990) ÷ 2 ; le plus élevé
     d'abord ; à égalité, l'ordre alphabétique ; une exclue écartée avant le classement.
  P4 séances manquantes et volumes vides : la variation à travers une séance absente n'est pas comptée ; un volume nul ou
     vide non plus ; sous le minimum, la valeur n'est pas classée.
  P5 le jour : la première séance de bourse du mois seulement ; une valeur sans cours ce jour-là n'est pas achetée le
     lendemain ; rien avant `periode` + 1 séances ; la première séance d'un morceau peut signaler.
  P6 pas d'avenir et mémoire : à 60 jours répartis et 60 jours de signal, tous les cours coupés à ce jour et la série
     réduite à la mémoire déclarée donnent la même décision.
  P7 les banques : les clés `exclues` de la fiche sont celles de BNP, GLE, ACA et CS (R-204) au référentiel ; aucune ne
     signale ; sans l'exclusion, un `nombre` de 40 les ferait toutes signaler.
  P8 composition du jour : une valeur hors de l'indice ce soir-là ne signale pas et ne prend pas de place.
  P9 réglages, dates, clôtures, volumes, marché mal formés : ValueError ; le juge accepte la fiche et refuse qu'elle ne
     demande que « cours ».
LES SABOTAGES (--saboter) — chacun change le module en mémoire ; l'épreuve NOMMÉE doit rougir.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée, avec son témoin des 20 ans, son référentiel et son registre des stratégies.
④ CONDITIONS D'ENTRÉE — La fiche est au registre ; tests/EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py est à côté
  de ce fichier : la lecture des cours et la ligne de commande y sont écrites une fois (R-708).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage.
⑥ TRAITEMENT — les épreuves ; puis, par sabotage, le module changé en mémoire et les mêmes épreuves.
⑦ UNITÉ — Fraction par euro échangé ; des séances.
⑧ POURQUOI — R-731, R-732. Le fichier maître (2024 et après) n'est pas lu : il est après la date d'examen.
⑨ CE QUI CLOCHE — Le second calcul est du même auteur que le module ; l'empreinte de P2 vient d'un troisième programme,
  écrit avant le module par un autre, et recompté par un quatrième.
⑩ EFFET — Lit seulement.
⑪ TERMINAISON — Boucles bornées par le nombre de séances. [sort: oui — code]
"""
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

FICHE, MODULE, FIN = "PEU-LIQUIDES-60", "programmes/MODULE_SIGNAL_PEU_LIQUIDES.py", commun.FIN
ACHATS, EMPREINTE = 892, "b6e0da1a8835adc177ed0a384bfea6ee34c3b4fc19a2b98cc406c1bd6245a702"
# nom : (texte du module, remplaçant, épreuve qui doit rougir)
SABOTAGES = {
    "S1 les plus faciles à revendre": ("key=lambda x: (-x[1], x[0])", "key=lambda x: (x[1], x[0])", "P3"),
    "S2 égalité non tranchée": ("key=lambda x: (-x[1], x[0])", "key=lambda x: -x[1]", "P3"),
    "S3 une action de trop": ("place[0] <= nombre", "place[0] <= nombre + 1", "P1"),
    "S4 variation avec son signe": ("abs(y / x - 1)", "(y / x - 1)", "P3"),
    "S5 nombre d'actions au lieu de l'argent": ("/ (y * z)", "/ z", "P3"),
    "S6 argent échangé de la veille": ("/ (y * z)", "/ (x * (w[k - 1] or 1.0))", "P3"),
    "S7 variation à travers une séance absente": (" and k not in sautes", "", "P4"),
    "S8 volume nul admis": ("abs(y / x - 1) / (y * z) for k, (x, y, z) in enumerate(zip(c, c[1:], w[1:]), 1)\n                   if z > 0 and",
                            "abs(y / x - 1) / (y * (z or 1.0)) for k, (x, y, z) in enumerate(zip(c, c[1:], w[1:]), 1)\n                   if", "P4"),
    "S9 une mesure de moins admise": ("len(mesures) >= minimum", "len(mesures) >= minimum - 1", "P4"),
    "S10 fenêtre d'une séance trop courte": ("classement(marche.membres(jour, periode + 1)", "classement(marche.membres(jour, periode)", "P1"),
    "S11 fenêtre d'une séance trop longue": ("_COMMUN.seances_du_marche(marche, jour, periode + 1)",
                                             "_COMMUN.seances_du_marche(marche, jour, periode + 2)", "P1"),
    "S12 premier cours du mois au lieu de la première séance": (" or seances[-2][:7] == jour[:7]", "", "P5"),
    "S13 début des données non attendu": ("len(seances) < periode + 1 or", "len(seances) < 2 or", "P5"),
    "S14 première séance d'un morceau ignorée": ("if i and jour[:7]", "if not i or jour[:7]", "P5"),
    "S15 banques classées": ("        if v in exclues:\n            continue\n", "", "P3"),
    "S16 banque achetée": ("    if marche.valeur in exclues:\n        return []\n", "    exclues = []\n", "P7"),
    "S17 lit la fin de la série": ("classement(marche.membres(jour, periode + 1)", "classement(marche.membres(dates[-1], periode + 1)", "P6"),
    "S18 dernière séance du mois": ("if i and jour[:7] == dates[i - 1][:7]:", "if i + 1 < len(dates) and jour[:7] == dates[i + 1][:7]:", "P5"),
    "S19 clôture nulle admise": (" or (champ == \"close\" and 0 in lus)", "", "P9"),
    "S20 volume négatif admis": (" or min(lus) < 0 or", " or", "P9"),
    "S21 somme au lieu de moyenne": ("math.fsum(mesures) / len(mesures)", "math.fsum(mesures)", "P3"),
}


def second_calcul(cours, dans, seances, periode, minimum, nombre, exclues):
    """Recalcule les signaux en fractions à 60 décimales, sans le module ni la vue du juge.

    ① RÔLE — Une référence indépendante. ② CONTEXTE D'APPEL — `eprouver`, P1.
    ③ ENTRÉE — `cours` · `dans(v, jour)` : vrai si dans l'indice · `seances` : le calendrier · les quatre réglages.
    ④ CONDITIONS D'ENTRÉE — Clôtures positives. ⑤ SORTIE — UNE valeur : l'ensemble des (jour, valeur). [rend: 1]
    ⑥ TRAITEMENT — pour chaque séance qui ouvre un mois : la moyenne des membres non exclus, lue séance par séance
      dans un index par date ; une valeur signale si moins de `nombre` font mieux (à égalité, le nom d'avant fait mieux).
    ⑦ UNITÉ — — ⑧ POURQUOI — Compter ceux qui font mieux n'est pas trier. ⑨ CE QUI CLOCHE — Voir ⑨ de l'en-tête.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    index, trouves = {v: {b["date"]: b for b in s} for v, s in cours.items() if v not in exclues}, set()
    for k in range(periode, len(seances)):
        if seances[k][5:7] == seances[k - 1][5:7]:
            continue
        note = {}
        for v, t in index.items():
            if seances[k] not in t or not dans(v, seances[k]):
                continue
            somme, n = Fraction(0), 0
            for q in range(k - periode + 1, k + 1):
                b, a = t.get(seances[q]), t.get(seances[q - 1])
                if a and b and b["volume"]:
                    c, d = Fraction(b["close"]), Fraction(a["close"])
                    somme, n = somme + abs(c - d) / (d * c * Fraction(b["volume"])), n + 1
                    somme = somme.limit_denominator(10 ** 60)     # exacte, elle grossirait sans fin
            if n >= minimum:
                note[v] = somme / n
        trouves |= {(seances[k], v) for v in note
                    if sum((note[w], v) > (note[v], w) for w in note if w != v) < nombre}
    return trouves


def eprouver(code, J, cours, lecture, mnemo, fiche, racine):
    """Joue P1 à P9 sur un texte de module.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `derouler`, une fois par texte (vrai ou saboté).
    ③ ENTRÉE — `code` : le texte du module · `J`, `cours`, `lecture`, `mnemo` : voir `lire_les_cours` · `fiche` · `racine`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom : (vrai si tenu, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le texte. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    m = {"__file__": os.path.join(racine, MODULE)}
    exec(compile(code, MODULE, "exec"), m)
    f, reglages, r = m["signaux_peu_liquides"], json.loads(fiche["reglages_signal"]), {}
    regles = [reglages[c] for c in ("periode", "minimum", "nombre", "exclues")]
    dans = lambda v, j: J.dans_l_indice(lecture["passages"].get(v, []), j)
    seances = [d for d in lecture["seances"] if d <= FIN]
    vue = J.VueDuMarche(cours, sorted(cours), lecture)
    lus = {(x_[g["i"]]["date"], v) for v, s in cours.items() for x_ in J.couper_aux_trous(s, lecture["trous"].get(v, []))
           for g in f(x_, vue.pour(v), *regles)}
    if not hasattr(commun, "_attendus"):            # le second calcul ne dépend pas du module : une fois suffit
        commun._attendus = second_calcul(cours, dans, seances, *regles)
    attendus = commun._attendus
    r["P1 vrais cours : les signaux du second calcul"] = (
        lus == attendus, "%d signaux du module, %d du second calcul, %d écart(s)" % (len(lus), len(attendus), len(lus ^ attendus)))
    suivante = dict(zip(seances, seances[1:]))
    achats = sorted("%s %s" % (j, v) for j, v in lus if j in suivante and dans(v, suivante[j]))
    e = hashlib.sha256("\n".join(achats).encode("utf-8")).hexdigest()
    r["P2 vrais cours : les achats comptés avant le module"] = (
        (len(achats), e) == (ACHATS, EMPREINTE), "%d achats, empreinte %s" % (len(achats), e[:16]))

    def serie(clotures, volumes, jours):
        """Fabrique une série ; None = pas de cours. ① RÔLE — un cas à la main. ② CONTEXTE D'APPEL — P3 à P9.
        ③ ENTRÉE — trois listes. ④ CONDITIONS D'ENTRÉE — même longueur. ⑤ SORTIE — UNE valeur : les séances. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — euros, actions. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main. [sort: non]
        """
        return [{"date": d, "close": c, "volume": w} for c, w, d in zip(clotures, volumes, jours) if c is not None]
    D = ["2001-01-30", "2001-01-31", "2001-02-01"]
    a, z = serie([100, 110, 99], [1, 10, 10], D), serie([100, 110, 99], [1, 1000, 1000], D)
    x = m["classement"]({"Z": z, "C": a, "B": a, "N": a}, D, 2, ["N"])
    juste = (0.1 / 1100 + 0.1 / 990) / 2
    r["P3 classement à la main"] = ([v for v, _q in x] == ["B", "C", "Z"] and abs(x[0][1] / juste - 1) < 1e-12
                                    and abs(x[2][1] * 100 / juste - 1) < 1e-12, x)
    D4 = ["2001-01-29"] + D
    note = lambda c, w, mini: [round(q * 1000, 9) for _v, q in m["classement"]({"A": serie(c, w, D4)}, D4, mini, [])]
    x = [note([100, 110, 110, 121], [1, 1, 1, 1], 3), note([100, None, 110, 121], [1, 1, 1, 1], 1),
         note([100, None, 110, 121], [1, 1, 1, 1], 2), note([100, 110, 121, 121], [1, 0, 1, 1], 2),
         note([100, 110, 121, 121], [1, "", 1, 1], 2), note([100, 110, 121, 121], [1, 0, 1, 1], 3)]
    b1, b2 = round((0.1 / 110 + 0.1 / 121) / 3 * 1000, 9), round(0.1 / 121 * 1000, 9)
    r["P4 séances manquantes, volumes vides"] = (x == [[b1], [b2], [], [round(b2 / 2, 9)], [round(b2 / 2, 9)], []], x)
    J5 = ["2001-01-30", "2001-01-31", "2001-02-01", "2001-02-02", "2001-02-28", "2001-03-01", "2001-03-02"]
    plein, bouge = [1] * 7, [100, 110, 100, 110, 100, 110, 100]
    def jeu(clotures, periode, mini, coupe=0, passages=None):
        """Les jours signalés de A, à côté de Z, plus facile à revendre. ① RÔLE — P5, P8. ② CONTEXTE D'APPEL — P5, P8.
        ③ ENTRÉE — les clôtures de A · `periode` · `mini` · `coupe` : séances retirées au début de la série passée ·
        `passages` de A. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : (jours de A, jours de Z), un achat par mois.
        [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main. [sort: non]
        """
        c = {"A": serie(clotures, plein, J5), "Z": serie(bouge, [100] * 7, J5)}
        lu = None if passages is None else {"passages": {"A": passages, "Z": [(J5[0], None)]}}
        w = J.VueDuMarche(c, ["A", "Z"], lu)
        return tuple([s[g["i"]]["date"][5:] for g in f(s, w.pour(v), periode, mini, 1, [])]
                     for v, s in (("A", c["A"][coupe:]), ("Z", c["Z"])))
    x = [jeu(bouge, 2, 2), jeu(bouge, 3, 2), jeu([100, 110, None, 110, 100, 110, 100], 2, 1), jeu(bouge, 2, 2, 5),
         jeu(bouge, 5, 1), jeu(bouge, 6, 1), jeu([100, 110, None, 110, 100, 110, 100], 3, 1)]
    r["P5 la première séance de bourse du mois"] = (
        x == [(["02-01", "03-01"], []), (["03-01"], []), (["03-01"], ["02-01"]), (["03-01"], []), (["03-01"], []), ([], []), (["03-01"], [])], x)
    memoire, faux, vus = m["memoire_signaux_peu_liquides"](*regles), [], 0
    for j in commun.jours_a_couper(seances, attendus):
        coupe = {v: [b for b in s if b["date"] <= j] for v, s in cours.items()}
        coupe = {v: s for v, s in coupe.items() if s}
        vc = J.VueDuMarche(coupe, sorted(coupe), lecture)
        for v, s in coupe.items():
            if s[-1]["date"] == j:
                court = s[-memoire:]
                vus += 1
                if any(g["i"] == len(court) - 1 for g in f(court, vc.pour(v), *regles)) != ((j, v) in lus):
                    faux.append((j, v))
    r["P6 pas d'avenir, mémoire déclarée"] = (memoire == 1 and vus > 3000 and not faux,
                                              "%d décisions coupées, %d écart(s) %s" % (vus, len(faux), faux[:2]))
    banques = sorted(mnemo[c] for c in ("BNP", "GLE", "ACA", "CS"))
    sans = {v: len(f(cours[v], vue.pour(v), regles[0], regles[1], 40, [])) for v in banques}
    avec = [v for v in banques if f(cours[v], vue.pour(v), regles[0], regles[1], 40, regles[3])]
    r["P7 banques exclues"] = (sorted(regles[3]) == banques and not avec and all(sans.values()),
                               "%s ; sans l'exclusion %s ; avec %s" % (regles[3], sans, avec))
    x = [jeu(bouge, 2, 2, 0, [(J5[0], None)]), jeu(bouge, 2, 2, 0, [(J5[0], J5[1])]), jeu(bouge, 2, 2, 0, [(J5[4], None)])]
    r["P8 composition du jour"] = (x == [(["02-01", "03-01"], []), ([], ["02-01", "03-01"]), (["03-01"], ["02-01"])], x)
    va = J.VueDuMarche({"A": a}, ["A"], None).pour("A")

    def mal(champ, lu):
        """Le signal sur une série où un nombre est faux. ① RÔLE — P9. ② CONTEXTE D'APPEL — P9. ③ ENTRÉE — `champ`, `lu`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une fonction sans argument. [rend: 1] ⑥ TRAITEMENT — —
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]
        """
        s = [dict(b, **{champ: lu}) if k == 1 else b for k, b in enumerate(a)]
        return lambda: f(s, J.VueDuMarche({"A": s}, ["A"], None).pour("A"), 2, 1, 1, [])
    refus = {"période 0": lambda: f(a, va, 0, 1, 1, []), "période en texte": lambda: f(a, va, "2", 1, 1, []),
             "minimum au-dessus": lambda: f(a, va, 2, 3, 1, []), "nombre 0": lambda: f(a, va, 2, 1, 0, []),
             "nombre vrai": lambda: f(a, va, 2, 1, True, []), "exclues en texte": lambda: f(a, va, 2, 1, 1, "AXA"),
             "marché absent": lambda: f(a, None, 2, 1, 1, []), "ordre inverse": lambda: f(a[::-1], va, 2, 1, 1, []),
             "date vide": lambda: f([{"date": "", "close": 1, "volume": 1}], va, 2, 1, 1, []),
             "clôture nulle": mal("close", 0), "clôture NaN": mal("close", float("nan")), "clôture vide": mal("close", ""),
             "volume négatif": mal("volume", -1), "volume NaN": mal("volume", float("nan")), "volume en mots": mal("volume", "x"),
             "mémoire": lambda: m["memoire_signaux_peu_liquides"](2, 3, 1, []),
             "fiche sans les autres valeurs": lambda: J.signal_de_la_fiche(racine, dict(fiche, donnees_demandees="cours"))}
    admis = [n for n, g in refus.items() if not commun.leve(g)]
    r["P9 refus"] = (not admis and not commun.leve(lambda: J.signal_de_la_fiche(racine, fiche)) and J.manques_du_jeu(fiche) == [],
                     "%d refus attendus, admis à tort : %s" % (len(refus), admis or "aucun"))
    return r


def main(argv):
    """La ligne de commande. ① RÔLE — voir `derouler`. ② CONTEXTE D'APPEL — le lancement. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — imprime. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    return commun.derouler(argv, __doc__, FICHE, MODULE, SABOTAGES, eprouver, commun.lire_les_cours)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
