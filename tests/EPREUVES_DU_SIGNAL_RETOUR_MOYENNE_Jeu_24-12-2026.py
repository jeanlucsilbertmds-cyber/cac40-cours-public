#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun gain calculé.

LE SENS EN TÊTE. Éprouve programmes/MODULE_SIGNAL_RETOUR_MOYENNE.py (idée C-288 du catalogue, le cours qui repasse
au-dessus de sa moyenne de 200 jours) aux réglages de la fiche RETOUR-MOYENNE-200, lus au registre. Les vrais cours sont
ceux du témoin des 20 ans, COUPÉS AU 12-10-2018, dernière séance avant l'examen (R-505) : rien d'après n'est regardé.

USAGE
    python3 -B tests/EPREUVES_DU_SIGNAL_RETOUR_MOYENNE_Jeu_24-12-2026.py <racine> [--saboter]

LES ÉPREUVES
  M1 vrais cours : le module rend les signaux d'un second calcul, écrit ici en nombres entiers exacts, avec sa propre
     lecture du calendrier et de l'indice.
  M2 vrais cours : les achats sont, à l'unité près, les 2 875 comptés le 24-12-2026 AVANT que le module existe
     (BACKLOG A-1659) ; leur liste est figée ici par son empreinte.
  M3 à la main, période 3 : 12, 9, 9, 12 → signal au rang 3 ; la veille pile à sa moyenne suffit ; le jour pile à sa
     moyenne ne suffit pas ; un cours déjà au-dessus la veille ne signale pas ; une descente ne signale pas.
  M4 séances manquantes, période 10, minimum 9 : un cours manquant sur 10 passe, deux non, même si la valeur a des cours
     plus anciens ; la veille manquante, non ; avant 11 séances de bourse, rien.
  M5 pas d'avenir et mémoire : pour chaque valeur à 60 jours répartis et 60 jours de signal, tous les cours coupés à ce
     jour et la série réduite à la mémoire déclarée donnent la même décision.
  M6 les banques : les clés `exclues` de la fiche sont celles de BNP, GLE, ACA et CS (R-204) au référentiel ; aucune ne
     signale, alors que chacune signalerait sans l'exclusion.
  M7 composition du jour : une valeur hors de l'indice le soir du signal ne signale pas.
  M8 réglages, dates, clôtures, marché mal formés : ValueError ; le juge accepte la fiche et refuse qu'elle ne demande que
     « cours ».
  M9 le découpage : la série entière et la série coupée à ses trous donnent les mêmes signaux.
LES SABOTAGES (--saboter) — chacun change le module en mémoire ; l'épreuve NOMMÉE doit rougir.

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, ou par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée, avec son témoin des 20 ans, son référentiel et son registre des stratégies.
④ CONDITIONS D'ENTRÉE — La fiche est au registre.
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage.
⑥ TRAITEMENT — les épreuves ; puis, par sabotage, le module changé en mémoire et les mêmes épreuves.
⑦ UNITÉ — Euros ; des séances.
⑧ POURQUOI — R-731, R-732. Le fichier maître (2024 et après) n'est pas lu : il est après la date d'examen.
⑨ CE QUI CLOCHE — Le second calcul est du même auteur que le module ; l'empreinte de M2 vient d'un troisième programme,
  écrit avant le module par un autre, et recompté par un quatrième.
⑩ EFFET — Lit seulement.
⑪ TERMINAISON — Boucles bornées par le nombre de séances. [sort: oui — code]
"""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
FICHE, MODULE = "RETOUR-MOYENNE-200", "programmes/MODULE_SIGNAL_RETOUR_MOYENNE.py"
FIN = "2018-10-12"
ACHATS, EMPREINTE = 2875, "9e04996e216f9bae3a6ed18a4a333a3fd6b8f05934858c3f56b810f5b977321c"
# nom : (texte du module, remplaçant, épreuve qui doit rougir)
SABOTAGES = {
    "S1 le jour pile à la moyenne admis": ("du_jour[-1] > moyenne and", "du_jour[-1] >= moyenne and", "M3"),
    "S2 la veille pile à la moyenne refusée": ("d_hier[-1] <= moyenne_hier", "d_hier[-1] < moyenne_hier", "M3"),
    "S3 état au lieu du passage": (" and d_hier[-1] <= moyenne_hier", "", "M1"),
    "S4 sens inverse": ("du_jour[-1] > moyenne and d_hier[-1] <= moyenne_hier",
                        "du_jour[-1] < moyenne and d_hier[-1] >= moyenne_hier", "M3"),
    "S5 fenêtre du jour d'une séance trop longue": ("bisect_left(dates, seances[1])", "bisect_left(dates, seances[0])", "M1"),
    "S6 fenêtre de la veille d'une séance trop courte": ("bisect_left(dates, seances[0])", "bisect_left(dates, seances[1])", "M1"),
    "S7 veille comparée à la moyenne du jour": ("d_hier[-1] <= moyenne_hier", "d_hier[-1] <= moyenne", "M1"),
    "S8 veille manquante admise": (" or dates[k - 1] != seances[-2]", "", "M4"),
    "S9 un cours de moins admis": ("len(d_hier)) < minimum:", "len(d_hier)) < minimum - 1:", "M4"),
    "S10 début des données non attendu": ("if len(seances) < periode + 1 or", "if", "M4"),
    "S11 banques non exclues": ("    if marche.valeur in exclues:\n        return []\n", "", "M6"),
    "S12 indice ignoré le soir du signal": (" or marche.valeur not in membres_le(jour):", ":", "M7"),
    "S13 cours d'avant le morceau oubliés": ("            avant = avant[:max(0, len(avant) - i - 1)]\n", "            avant = []\n", "M1"),
    "S14 calendrier lu jusqu'à la fin de la série": ("seances_du_marche(marche, jour, periode + 1)\n        if",
                                                     "seances_du_marche(marche, dates[-1], periode + 1)\n        if", "M1"),
    "S15 lit la séance suivante": ("du_jour[-1] > moyenne and", "clotures[min(k + 1, len(clotures) - 1)] > moyenne and", "M5"),
    "S16 tri rapide trop dur": ("range(minimum, min(periode, k) + 1)", "range(minimum, minimum + 1)", "M1"),
    "S17 clôture nulle admise": (" or c <= 0", "", "M8"),
    "S18 dates non contrôlées": ("if dates and not d > dates[-1]:", "if False:", "M8"),
}


def lire_les_cours(racine):
    """Rend le juge, les cours du témoin des 20 ans coupés à FIN, sa lecture et les valeurs de la composition du jour.

    ① RÔLE — La seule lecture des vrais cours de cette épreuve et de celle des actions peu liquides.
    ② CONTEXTE D'APPEL — `main` des deux épreuves. ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — QUATRE valeurs : le module du juge ; {valeur : séances} ; la lecture ; la table des mnémoniques. [rend: 4]
    ⑥ TRAITEMENT — le lecteur du juge sur le témoin (cours et volumes corrigés des divisions), puis la coupe, puis les
      valeurs que le juge jouerait pour l'univers « COMPOSITION DU JOUR ».
    ⑦ UNITÉ — — ⑧ POURQUOI — Le chemin du juge, pour que l'épreuve voie ce que le signal recevra.
    ⑨ CE QUI CLOCHE — Le lecteur lit tout le fichier ; ce qui suit FIN est jeté avant tout calcul de signal.
    ⑩ EFFET — Lit des fichiers. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import JUGE_DES_STRATEGIES as J
    temoins = [f for f in C.FICHIERS_DE_COURS_AU_COURS_BRUT if "VINGT_ANS" in f and f.startswith("temoins/")]
    if len(temoins) != 1:
        raise ValueError("témoin des 20 ans : attendu un seul fichier, lu %r" % (temoins,))
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, lecture = J.lire_par_le_lecteur(racine, temoins[0], mnemo)
    joues, _ = J.valeurs_jouees({"id": FICHE, "univers": "COMPOSITION DU JOUR"}, cours, mnemo, lecture)
    cours = {v: [b for b in cours[v] if b["date"] <= FIN] for v in joues}
    return J, {v: s for v, s in cours.items() if s}, lecture, mnemo


def second_calcul(cours, dans, seances, periode, minimum, exclues):
    """Recalcule les signaux en entiers exacts, sans le module ni la vue du juge.

    ① RÔLE — Une référence indépendante. ② CONTEXTE D'APPEL — `eprouver`, M1.
    ③ ENTRÉE — `cours` · `dans(v, jour)` : vrai si dans l'indice · `seances` : le calendrier · les trois réglages.
    ④ CONDITIONS D'ENTRÉE — Clôtures positives. ⑤ SORTIE — UNE valeur : l'ensemble des (jour, valeur). [rend: 1]
    ⑥ TRAITEMENT — chaque clôture devient un entier exact (× 2 puissance 80) ; une case par séance de la bourse, vide sans
      cours ; sommes et comptes glissants ; « au-dessus de la moyenne » s'écrit clôture × nombre > somme.
    ⑦ UNITÉ — — ⑧ POURQUOI — Aucun arrondi : une égalité est une vraie égalité.
    ⑨ CE QUI CLOCHE — Voir ⑨ de l'en-tête. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    rang, trouves = {d: k for k, d in enumerate(seances)}, set()
    for v, s in cours.items():
        if v in exclues:
            continue
        cases = [None] * len(seances)
        for b in s:
            n, d = float(b["close"]).as_integer_ratio()
            cases[rang[b["date"]]] = n * (2 ** 80 // d)
        somme, nombre, avant = 0, 0, None
        for k, c in enumerate(cases):
            if c is not None:
                somme, nombre = somme + c, nombre + 1
            if k >= periode and cases[k - periode] is not None:
                somme, nombre = somme - cases[k - periode], nombre - 1
            etat = None if c is None or nombre < minimum or k < periode - 1 else c * nombre > somme
            if etat and avant is False and dans(v, seances[k]):
                trouves.add((seances[k], v))
            avant = etat
    return trouves


def leve(f):
    """Dit si un appel lève ValueError. ① RÔLE — un refus en une ligne. ② CONTEXTE D'APPEL — les deux épreuves.
    ③ ENTRÉE — `f`, sans argument. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1]
    ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — une autre erreur compte comme « pas de refus ».
    ⑩ EFFET — celui de `f`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    try:
        f()
    except ValueError:
        return True
    except Exception:
        return False
    return False


def jours_a_couper(seances, signaux):
    """Choisit 60 jours répartis et 60 jours de signal. ① RÔLE — M5. ② CONTEXTE D'APPEL — les deux épreuves.
    ③ ENTRÉE — `seances` ; `signaux` : {(jour, valeur)}. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste triée.
    [rend: 1] ⑥ TRAITEMENT — un pas fixe dans chaque liste. ⑦ UNITÉ — — ⑧ POURQUOI — des jours au hasard, presque jamais
    un signal ; il faut les deux. ⑨ CE QUI CLOCHE — un échantillon ; l'épreuve d'arrivée des signaux en couvre plus.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    marques = sorted({j for j, _v in signaux})
    return sorted({l[k * len(l) // 60] for l in (seances, marques) if l for k in range(60)})


def eprouver(code, J, cours, lecture, mnemo, fiche, racine):
    """Joue M1 à M9 sur un texte de module.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `main`, une fois par texte (vrai ou saboté).
    ③ ENTRÉE — `code` : le texte du module · `J`, `cours`, `lecture`, `mnemo` : voir `lire_les_cours` · `fiche` · `racine`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : {nom : (vrai si tenu, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le texte. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    m = {"__file__": os.path.join(racine, MODULE)}
    exec(compile(code, MODULE, "exec"), m)
    f, reglages, r = m["signaux_retour_moyenne"], json.loads(fiche["reglages_signal"]), {}
    regles = [reglages[c] for c in ("periode", "minimum", "exclues")]
    dans = lambda v, j: J.dans_l_indice(lecture["passages"].get(v, []), j)
    seances = [d for d in lecture["seances"] if d <= FIN]
    vue = J.VueDuMarche(cours, sorted(cours), lecture)
    lus, entiers = set(), set()
    for v, s in cours.items():
        for morceau in J.couper_aux_trous(s, lecture["trous"].get(v, [])):
            lus |= {(morceau[x["i"]]["date"], v) for x in f(morceau, vue.pour(v), *regles)}
        entiers |= {(s[x["i"]]["date"], v) for x in f(s, vue.pour(v), *regles)}
    attendus = second_calcul(cours, dans, seances, *regles)
    r["M1 vrais cours : les signaux du second calcul"] = (
        lus == attendus, "%d signaux du module, %d du second calcul, %d écart(s)" % (len(lus), len(attendus), len(lus ^ attendus)))
    suivante = dict(zip(seances, seances[1:]))
    achats = sorted("%s %s" % (j, v) for j, v in lus if j in suivante and dans(v, suivante[j]))
    e = hashlib.sha256("\n".join(achats).encode("utf-8")).hexdigest()
    r["M2 vrais cours : les achats comptés avant le module"] = (
        (len(achats), e) == (ACHATS, EMPREINTE), "%d achats, empreinte %s" % (len(achats), e[:16]))
    jours = ["2001-%02d-%02d" % (1 + k // 28, 1 + k % 28) for k in range(40)]

    def cas(clotures, periode, minimum, passages=None, exclues=()):
        """Les rangs signalés sur la valeur A, à côté d'une valeur Z qui a tous ses cours ; None = pas de cours.
        ① RÔLE — un cas à la main. ② CONTEXTE D'APPEL — M3, M4, M7. ③ ENTRÉE — voir la première ligne ; `passages` de A.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : les rangs, comptés en séances de bourse. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — euros. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
        [sort: non]
        """
        j = jours[:len(clotures)]
        a = [{"date": d, "close": c} for d, c in zip(j, clotures) if c is not None]
        jeu = {"A": a, "Z": [{"date": d, "close": 1.0} for d in j]}
        lu = None if passages is None else {"passages": {"A": passages, "Z": [(j[0], None)]}}
        rendu = f(a, J.VueDuMarche(jeu, ["A", "Z"], lu).pour("A"), periode, minimum, list(exclues))
        return [j.index(a[x["i"]]["date"]) for x in rendu]
    x = [cas([12, 9, 9, 12], 3, 3), cas([9, 9, 9, 12], 3, 3), cas([12, 9, 9, 9], 3, 3), cas([9, 10, 11, 12], 3, 3),
         cas([9, 12, 12, 9], 3, 3), cas([], 3, 3), cas([5], 3, 3)]
    r["M3 à la main"] = (x == [[3], [3], [], [], [], [], []], x)
    bas, trou = [9.0] * 10, lambda *k: [None if i in k else c for i, c in enumerate([9.0] * 10 + [12.0])]
    x = [cas(trou(4), 10, 9), cas(trou(4, 5), 10, 9), cas(trou(9), 10, 9), cas(trou(), 10, 10), cas(trou(4), 10, 10),
         cas(bas[:9] + [12.0], 10, 9), cas(bas + [12.0, 13.0], 10, 9), cas([9.0] * 3 + [12.0], 3, 1),
         cas([9.0] * 2 + [12.0], 3, 1)]
    # des cours plus anciens que la période existent : seul le compte des séances de bourse peut refuser
    ancien = lambda *k: [None if i in k else c for i, c in enumerate([9.0] * 20 + [12.0])]
    x += [cas(ancien(14), 10, 9), cas(ancien(14, 15), 10, 9), cas(ancien(10, 15), 10, 9)]
    r["M4 séances manquantes et début des données"] = (x == [[10], [], [], [10], [], [], [10], [3], [], [20], [], []], x)
    memoire, faux, vus = m["memoire_signaux_retour_moyenne"](*regles), [], 0
    for j in jours_a_couper(seances, attendus):
        coupe = {v: [b for b in s if b["date"] <= j] for v, s in cours.items()}
        coupe = {v: s for v, s in coupe.items() if s}
        vc = J.VueDuMarche(coupe, sorted(coupe), lecture)
        for v, s in coupe.items():
            if s[-1]["date"] == j:
                court = s[-memoire:]
                vus += 1
                if any(x["i"] == len(court) - 1 for x in f(court, vc.pour(v), *regles)) != ((j, v) in lus):
                    faux.append((j, v))
    r["M5 pas d'avenir, mémoire déclarée"] = (memoire == 1 and vus > 3000 and not faux,
                                              "%d décisions coupées, %d écart(s) %s" % (vus, len(faux), faux[:2]))
    banques = sorted(mnemo[c] for c in ("BNP", "GLE", "ACA", "CS"))
    sans = {v: len(f(cours[v], vue.pour(v), regles[0], regles[1], [])) for v in banques}
    avec = [v for v in banques if f(cours[v], vue.pour(v), *regles)]
    r["M6 banques exclues"] = (sorted(regles[2]) == banques and not avec and all(sans.values()),
                               "%s ; sans l'exclusion %s ; avec %s" % (regles[2], sans, avec))
    p = [[(jours[0], None)], [(jours[0], jours[2])], [(jours[3], None)]]
    x = [cas([12, 9, 9, 12], 3, 3, q) for q in p] + [cas([9, 9, 9, 9, 9, 12], 3, 3, [(jours[0], jours[4])])]
    r["M7 composition du jour"] = (x == [[3], [], [3], []], x)
    a = [{"date": d, "close": 9.0} for d in jours[:5]]
    va = J.VueDuMarche({"A": a}, ["A"], None).pour("A")
    mal = lambda c: [dict(b, close=c) if k == 1 else b for k, b in enumerate(a)]
    refus = {"période 0": lambda: f(a, va, 0, 1, []), "période en texte": lambda: f(a, va, "3", 1, []),
             "période vraie": lambda: f(a, va, True, 1, []), "minimum au-dessus": lambda: f(a, va, 3, 4, []),
             "minimum 0": lambda: f(a, va, 3, 0, []), "exclues en texte": lambda: f(a, va, 3, 3, "AXA"),
             "exclues en double": lambda: f(a, va, 3, 3, ["B", "B"]), "marché absent": lambda: f(a, None, 3, 3, []),
             "ordre inverse": lambda: f(a[::-1], va, 3, 3, []), "date en double": lambda: f(a + a[-1:], va, 3, 3, []),
             "date vide": lambda: f([{"date": "", "close": 1}], va, 3, 3, []), "clôture nulle": lambda: f(mal(0), va, 3, 3, []),
             "clôture NaN": lambda: f(mal(float("nan")), va, 3, 3, []), "clôture vide": lambda: f(mal(""), va, 3, 3, []),
             "mémoire": lambda: m["memoire_signaux_retour_moyenne"](3, 4, []),
             "fiche sans les autres valeurs": lambda: J.signal_de_la_fiche(racine, dict(fiche, donnees_demandees="cours"))}
    admis = [n for n, g in refus.items() if not leve(g)]
    r["M8 refus"] = (not admis and not leve(lambda: J.signal_de_la_fiche(racine, fiche)) and J.manques_du_jeu(fiche) == [],
                     "%d refus attendus, admis à tort : %s" % (len(refus), admis or "aucun"))
    r["M9 série entière ou coupée à ses trous"] = (lus == entiers, "%d et %d signaux" % (len(lus), len(entiers)))
    return r


def derouler(argv, doc, nom_fiche, module, sabotages, eprouver_, lire):
    """Joue une épreuve de signal et ses sabotages ; commun aux deux épreuves de la file.

    ① RÔLE — La ligne de commande. ② CONTEXTE D'APPEL — `main` des deux épreuves.
    ③ ENTRÉE — `argv` · `doc` : le texte d'usage · `nom_fiche` · `module` : chemin relatif · `sabotages` · `eprouver_` : la
      fonction des épreuves · `lire` : `lire_les_cours`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code de sortie. [rend: 1]
    ⑥ TRAITEMENT — ① les épreuves · ② avec --saboter, chaque sabotage : le texte visé doit s'y trouver UNE fois, et
      l'épreuve nommée doit rougir (une erreur du module saboté ne compte pas comme une dent).
    ⑦ UNITÉ — — ⑧ POURQUOI — Un sabotage vu ailleurs que prévu ne prouve pas l'épreuve qu'il vise.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Imprime. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1:
        print(doc)
        return 2
    racine = os.path.abspath(pos[0])
    J, cours, lecture, mnemo = lire(racine)
    import CONTRATS_DES_FICHIERS as C
    fiche = C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))[nom_fiche]
    if fiche["module_signal"] != module:
        raise ValueError("la fiche %s nomme %r" % (nom_fiche, fiche["module_signal"]))
    with open(os.path.join(racine, module), encoding="utf-8") as fh:
        code = fh.read()
    print("fiche %s : %s %s ; %d valeurs, dernière séance lue %s"
          % (nom_fiche, fiche["fonction_signal"], fiche["reglages_signal"], len(cours), max(s[-1]["date"] for s in cours.values())))
    res = eprouver_(code, J, cours, lecture, mnemo, fiche, racine)
    for nom, (tenu, detail) in res.items():
        print("  %s %s — %s" % ("VERT " if tenu else "ROUGE", nom, detail), flush=True)
    mauvais = [n for n, (tenu, _d) in res.items() if not tenu]
    for nom, (avant, apres, vise) in sabotages.items() if "--saboter" in argv else ():
        if code.count(avant) != 1:
            raise ValueError("%s : texte trouvé %d fois" % (nom, code.count(avant)))
        try:
            rouges = [n.split()[0] for n, (tenu, _d) in
                      eprouver_(code.replace(avant, apres), J, cours, lecture, mnemo, fiche, racine).items() if not tenu]
        except Exception as e:
            rouges = ["PLANTAGE %s : %s" % (type(e).__name__, e)]
        print("  %s %s — visé %s, rouges %s" % ("MORD       " if vise in rouges else "NE MORD PAS", nom, vise, " · ".join(rouges)), flush=True)
        mauvais += [] if vise in rouges else [nom]
    print("VERDICT : %s" % ("conforme" if not mauvais else "NON CONFORME %s" % mauvais))
    return 1 if mauvais else 0


def main(argv):
    """La ligne de commande. ① RÔLE — voir `derouler`. ② CONTEXTE D'APPEL — le lancement. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — imprime. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    return derouler(argv, __doc__, FICHE, MODULE, SABOTAGES, eprouver, lire_les_cours)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
