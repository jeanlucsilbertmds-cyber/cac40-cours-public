#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_FORCE_RELATIVE — Mar 22-12-2026 (Paris)
EN ESSAI · Rôle : éprouver `programmes/MODULE_SIGNAL_FORCE_RELATIVE.py` (idée C-35, la force relative) et ce que le juge
lui donne à lire, `VueDuMarche` de `programmes/JUGE_DES_STRATEGIES.py` ; et prouver que l'épreuve a des dents.
SIMULATION UNIQUEMENT : aucun ordre réel. Quand l'appeler : à chaque changement du module ou de la vue.

USAGE
    python3 tests/EPREUVES_DU_SIGNAL_FORCE_RELATIVE_Mar_22-12-2026.py <racine>             # les épreuves
    python3 tests/EPREUVES_DU_SIGNAL_FORCE_RELATIVE_Mar_22-12-2026.py <racine> --saboter   # + chaque sabotage doit rougir

LES ÉPREUVES
  E1 à la main, période 2, saut 1, trois valeurs : A 100, 110, 118, 50 → +18 % (le dernier jour ne compte pas) ;
     B 100, 100, 104, 999 → +4 % ; C 100, 95, 91, 91 → −9 % : classement A, B, C.
  E1b à égalité, l'ordre alphabétique ; une valeur qui n'a pas assez de séances n'est pas classée.
  E2 à la main, le jeu entier : signal à la première séance du mois seulement, pour les `nombre` premières ; la première
     séance de la série n'en est jamais un.
  E3 VRAIES LIGNES du fichier maître (R-732) : tous les signaux du module, sur chaque valeur, égalent ceux d'une seconde
     écriture indépendante, faite sur les lignes du fichier.
  E4 PAS D'AVENIR : pour chaque date de signal possible, les cours de TOUTES les valeurs coupés à ce jour donnent la même
     décision que les cours entiers.
  E5 réglages mal formés, date illisible, dates en désordre, clôture nulle, absente ou NaN, marché absent : ValueError.
  E6 le juge accepte la fiche qui demande « cours de toutes les valeurs » ; il refuse la même fiche sans cette demande,
     et une fiche qui la demande pour un signal qui n'attend pas le marché.
  E7 LA VUE : une valeur hors de l'indice ce jour-là, ou sans cours ce jour-là, n'est pas rendue ; aucune séance
     postérieure au jour demandé ; `seances` 0 ou vrai refusé.
  E7b UN LONG TROU : une valeur sans cours pendant 21 séances, puis revenue, ne rend que ses séances d'après le trou ; un
     trou de 20 séances ne coupe pas. Cas réel : EDEN, sans cours de 2017 à 2023, passait en tête avec +256 %.
  E8 `jouer` du juge, de bout en bout sur le maître : chaque opération vient d'un signal du module, et une fiche qui ne
     demande que « cours » joue comme avant (le signal n'a pas reçu de marché).
LES SABOTAGES (--saboter) — chacun modifie une copie ; au moins une épreuve doit rougir : voir SABOTAGES.
CODE DE SORTIE : 0 tout est vert (et chaque sabotage a rougi) ; 1 sinon ; 2 si l'épreuve ne peut pas tourner (R-734).
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
MODULE = os.path.join("programmes", "MODULE_SIGNAL_FORCE_RELATIVE.py")
JUGE = os.path.join("programmes", "JUGE_DES_STRATEGIES.py")
ARRIVEE = os.path.join("tests", "EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py")
MAITRE = "donnees/cours_maitre.csv"
REGLAGES = {"periode": 252, "saut": 21, "nombre": 8}
# fiche d'épreuve : les cases que le juge exige pour jouer, sur la composition du jour
FICHE = {"id": "EPREUVE-FR", "module_signal": MODULE.replace(os.sep, "/"), "fonction_signal": "signaux_force_relative",
         "reglages_signal": json.dumps(REGLAGES), "donnees_demandees": "cours + cours de toutes les valeurs",
         "entree": "Open J+1", "tp": "+8%", "sl": "-5%", "horizon": "20", "univers": "COMPOSITION DU JOUR"}

SABOTAGES = {
    "S1_saut_ignore": (MODULE, "_cloture(s[-1 - saut], v)", "_cloture(s[-1], v)", "E1"),
    "S2_classe_a_l_envers": (MODULE, "key=lambda x: (-x[1], x[0])", "key=lambda x: (x[1], x[0])", "E1"),
    "S3_egalite_non_tranchee": (MODULE, "key=lambda x: (-x[1], x[0])", "key=lambda x: -x[1]", "E1b"),
    "S4_serie_trop_courte_classee": (MODULE, "        if len(s) < periode + saut + 1:\n            continue\n",
                                     "        s = [s[0]] * max(0, periode + saut + 1 - len(s)) + s\n", "E1b"),
    "S5_chaque_jour": (MODULE, "        if jour[:7] == dates[i - 1][:7]:\n            continue\n", "", "E2"),
    "S6_une_action_de_trop": (MODULE, "place[0] <= nombre", "place[0] <= nombre + 1", "E2"),
    "S7_premiere_seance_signalee": (MODULE, "for i in range(1, len(dates)):", "for i in range(0, len(dates)):", "E2"),
    "S8_dates_non_controlees": (MODULE, "if dates and not d > dates[-1]:", "if False:", "E5"),
    "S9_cloture_nulle_admise": (MODULE, "or c <= 0", "", "E5"),
    "S10_periode_fausse": (MODULE, "s[-1 - saut - periode]", "s[-saut - periode]", "E1"),
    "M1_lit_la_seance_suivante": (MODULE, "marche.membres(jour, periode + saut + 1)",
                                  "marche.membres(dates[min(i + 1, len(dates) - 1)], periode + saut + 1)", "E4"),
    "V1_indice_ignore": (JUGE, "            if self._passages is not None and not dans_l_indice(self._passages.get(v, []), jour):\n"
                               "                continue\n", "", "E7"),
    "V2_vue_non_bornee": (JUGE, "            k = bisect.bisect_right(d, jour)\n            if k and d[k - 1] == jour:",
                          "            k = len(d)\n            if k:", "E4"),
    "V4_trou_enjambe": (JUGE, "max(self._debut[v][k - 1], k - seances)", "max(0, k - seances)", "E7b"),
    "V3_sans_cours_ce_jour_admise": (JUGE, "if k and d[k - 1] == jour:", "if k:", "E7"),
    "J1_demande_non_exigee": (JUGE, 'bind(None, **_plus, **reglages)', 'bind_partial(None, **_plus, **reglages)', "E6"),
    "J2_marche_donne_a_tous": (JUGE, "if demande_les_autres(fiche) else None\n", "if True else None\n", "E8"),
}


def charger(chemin, nom):
    """Charge un fichier Python par son chemin et rend le module.

    ① RÔLE — Charger le vrai fichier ou sa copie sabotée. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `chemin` · `nom`.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — `spec_from_file_location`, puis exécution. ⑦ UNITÉ — — ⑧ POURQUOI — Une copie sabotée vit ailleurs.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Exécute le fichier. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def seconde_ecriture(cours, dans, p, saut, nombre):
    """Recalcule tous les signaux sans le module ni la vue du juge.

    ① RÔLE — Une référence indépendante. ② CONTEXTE D'APPEL — `epreuves`, E3.
    ③ ENTRÉE — `cours` : valeur → séances · `dans(v, jour)` : vrai si la valeur est dans l'indice · `p`, `saut`, `nombre`.
    ④ CONDITIONS D'ENTRÉE — Séances triées. ⑤ SORTIE — UNE valeur : l'ensemble des (valeur, date) signalées. [rend: 1]
    ⑥ TRAITEMENT — Pour chaque valeur et chaque séance dont le mois change : les prix des membres à cette date, trouvés
      par le rang de la date dans un index ; compter combien de membres ont fait mieux.
    ⑦ UNITÉ — — ⑧ POURQUOI — Compter ceux qui font mieux n'est pas trier : une faute de tri du module se verrait.
    ⑨ CE QUI CLOCHE — Même définition de la hausse que le module ; E1 l'ancre sur des chiffres écrits à la main.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    rang = {v: {b["date"]: k for k, b in enumerate(s)} for v, s in cours.items()}
    trouves, hausse = set(), {}
    for v, s in cours.items():
        for a, b in zip(s, s[1:]):
            j = b["date"]
            if a["date"][5:7] == j[5:7] and a["date"][:4] == j[:4]:
                continue
            if j not in hausse:
                h = {}
                for w, t in cours.items():
                    k = rang[w].get(j)
                    if k is not None and k >= p + saut and dans(w, j):
                        h[w] = float(t[k - saut]["close"]) / float(t[k - saut - p]["close"]) - 1
                hausse[j] = h
            h = hausse[j]
            if v in h and sum(1 for w in h if h[w] > h[v] or (h[w] == h[v] and w < v)) < nombre:
                trouves.add((v, j))
    return trouves


def leve(f):
    """Dit si un appel lève ValueError.

    ① RÔLE — Les cas de refus en une ligne. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — `f` : sans argument.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1]
    ⑥ TRAITEMENT — appeler. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — Une autre erreur (division par zéro) compte
      comme « pas de refus » : ce n'en est pas un, c'est un plantage.
    ⑩ EFFET — Celui de `f`. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    try:
        f()
    except ValueError:
        return True
    except Exception:
        return False
    return False


def epreuves(racine):
    """Joue E1 à E8 sur une racine (vraie ou sabotée) et rend leurs verdicts.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `main`, une fois par racine, dans un processus à part pour un
      sabotage. ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Le module, le juge, le maître et le référentiel y sont.
    ⑤ SORTIE — UNE valeur : {nom: (vert, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — Lit le seul fichier maître (2024 et
      après) : rien sur 2000-2023, voulu (R-505, regard unique).
    ⑩ EFFET — Lit des fichiers ; change le dossier courant. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]
    """
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    J = charger(os.path.join(racine, JUGE), "juge_force_relative")
    M = charger(os.path.join(racine, MODULE), "module_force_relative")
    r = {}

    def serie(clotures, dates):
        """Fabrique une série. ① RÔLE — un cas à la main. ② CONTEXTE D'APPEL — E1 à E7. ③ ENTRÉE — `clotures`, `dates`.
        ④ CONDITIONS D'ENTRÉE — même longueur. ⑤ SORTIE — UNE valeur : la liste des séances. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — euros. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
        [sort: non]
        """
        return [{"date": d, "close": c} for c, d in zip(clotures, dates)]
    D = ["2024-01-29", "2024-01-30", "2024-01-31", "2024-02-01"]
    m = {"C": serie([100, 95, 91, 91], D), "B": serie([100, 100, 104, 999], D), "A": serie([100, 110, 118, 50], D)}
    c = [(v, round(h, 6)) for v, h in M.classement(m, 2, 1)]
    r["E1"] = (c == [("A", 0.18), ("B", 0.04), ("C", -0.09)], str(c))
    m2 = {"Z": serie([100, 100, 104, 1], D), "B": serie([50, 50, 52, 1], D), "K": serie([10, 90, 1], D[1:])}
    c2 = M.classement(m2, 2, 1)
    r["E1b"] = ([v for v, _h in c2] == ["B", "Z"], str(c2))
    vue = J.VueDuMarche(m, sorted(m), None)
    sig = {n: {v: [x["i"] for x in M.signaux_force_relative(m[v], vue.pour(v), 2, 1, n)] for v in m} for n in (1, 2)}
    long = {v: serie([100 + k * p for k in range(8)], D + ["2024-02-02", "2024-02-05", "2024-02-06", "2024-03-01"])
            for v, p in (("A", 3), ("B", 1))}
    vl = J.VueDuMarche(long, sorted(long), None)
    sl = {v: [x["i"] for x in M.signaux_force_relative(long[v], vl.pour(v), 2, 0, 1)] for v in long}
    debut = {"A": serie([1, 2], ["2024-02-01", "2024-02-02"])}
    d0 = M.signaux_force_relative(debut["A"], J.VueDuMarche(debut, ["A"], None).pour("A"), 1, 0, 1)
    try:
        # une série qui commence en janvier et finit en février : le rang 0 se comparerait à la dernière séance
        d1 = M.signaux_force_relative(m["A"][:1] * 1, J.VueDuMarche({"A": m["A"]}, ["A"], None).pour("A"), 1, 0, 1)
        court = {"A": serie([1, 2, 3], ["2024-01-30", "2024-01-31", "2024-02-01"])}
        d2 = M.signaux_force_relative(court["A"][1:], J.VueDuMarche(court, ["A"], None).pour("A"), 1, 0, 1)
    except ValueError as e:
        d1, d2 = [str(e)], []
    r["E2"] = (sig == {1: {"A": [3], "B": [], "C": []}, 2: {"A": [3], "B": [3], "C": []}} and sl == {"A": [3, 7], "B": []}
               and d0 == [] and d1 == [] and [x["i"] for x in d2] == [1], "%s · %s · %s %s %s" % (sig, sl, d0, d1, d2))
    # LE FICHIER MAÎTRE, par le lecteur unique du juge
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, lecture = J.lire_par_le_lecteur(racine, MAITRE, mnemo)
    dans = lambda v, j: any(a <= j and (b is None or j <= b) for a, b in lecture["passages"].get(v, []))
    vm = J.VueDuMarche(cours, sorted(cours), lecture)
    lu = {(v, cours[v][x["i"]]["date"]) for v in cours for x in M.signaux_force_relative(cours[v], vm.pour(v), **REGLAGES)}
    attendu = seconde_ecriture(cours, dans, REGLAGES["periode"], REGLAGES["saut"], REGLAGES["nombre"])
    r["E3"] = (lu == attendu and len(lu) > 50, "%d signaux du module, %d de la seconde écriture, %d écart(s)"
               % (len(lu), len(attendu), len(lu ^ attendu)))
    faux, vus = [], 0
    try:
        for j in sorted({d for _v, d in attendu}):
            coupe = {v: [b for b in s if b["date"] <= j] for v, s in cours.items()}
            vc = J.VueDuMarche(coupe, sorted(coupe), lecture)
            for v, s in coupe.items():
                if len(s) > 1 and s[-1]["date"] == j:
                    dit = any(x["i"] == 1 for x in M.signaux_force_relative(s[-2:], vc.pour(v), **REGLAGES))
                    vus += 1
                    if dit != ((v, j) in lu):
                        faux.append((v, j))
        det = "%d décisions coupées, %d écart(s)" % (vus, len(faux))
    except ValueError as e:
        faux, det = ["erreur"], str(e)[:200]
    r["E4"] = (not faux and vus > 500, det)
    A, va = m["A"], vue.pour("A")
    f = M.signaux_force_relative
    mauvais = lambda c: {v: serie(c if v == "A" else [100, 100, 104, 9], D) for v in ("A", "B")}
    jeu = lambda c: f(mauvais(c)["A"], J.VueDuMarche(mauvais(c), ["A", "B"], None).pour("A"), 2, 1, 1)
    refus = [("période 0", lambda: f(A, va, 0, 1, 1)), ("période en texte", lambda: f(A, va, "2", 1, 1)),
             ("saut −1", lambda: f(A, va, 2, -1, 1)), ("nombre 0", lambda: f(A, va, 2, 1, 0)),
             ("nombre vrai", lambda: f(A, va, 2, 1, True)), ("marché absent", lambda: f(A, None, 2, 1, 1)),
             ("ordre inverse", lambda: f(A[::-1], va, 2, 1, 1)), ("date en double", lambda: f(A + A[-1:], va, 2, 1, 1)),
             ("date vide", lambda: f([{"date": "", "close": 1}], va, 2, 1, 1)),
             ("clôture nulle", lambda: jeu([0, 1, 2, 3])), ("clôture NaN", lambda: jeu([100, 1, float("nan"), 3])),
             ("clôture vide", lambda: jeu([100, 1, "", 3])), ("mémoire, réglage faux", lambda: M.memoire_signaux_force_relative(2, 1, 0))]
    admis = [n for n, g in refus if not leve(g)]
    r["E5"] = (not admis and M.memoire_signaux_force_relative(**REGLAGES) == 2, "admis à tort : %s" % (admis or "aucun"))
    ok6 = not leve(lambda: J.signal_de_la_fiche(racine, FICHE))
    sans = leve(lambda: J.signal_de_la_fiche(racine, dict(FICHE, donnees_demandees="cours")))
    rsi = dict(FICHE, module_signal="programmes/MODULE_SIGNAL_RSI_REBOND.py", fonction_signal="signaux_rsi_rebond",
               reglages_signal='{"periode": 14, "seuil": 30, "chauffe": 100}')
    trop, rsi_seul = leve(lambda: J.signal_de_la_fiche(racine, rsi)), leve(
        lambda: J.signal_de_la_fiche(racine, dict(rsi, donnees_demandees="cours")))
    r["E6"] = (ok6 and sans and trop and not rsi_seul and J.manques_du_jeu(FICHE) == [],
               "acceptée %s · sans la demande refusée %s · demandée pour rien refusée %s · RSI seul refusé %s"
               % (ok6, sans, trop, rsi_seul))
    pas = {"passages": {"A": [("2024-01-01", None)], "B": [("2024-01-01", "2024-01-31")], "C": [("2024-01-01", None)]}}
    trou = dict(m, C=m["C"][:3])
    v7 = J.VueDuMarche(trou, sorted(trou), pas)
    a7, b7 = v7.membres("2024-02-01", 2), v7.membres("2024-01-31", 9)
    r["E7"] = (sorted(a7) == ["A"] and [b["date"] for b in a7["A"]] == D[2:] and sorted(b7) == ["A", "B", "C"]
               and all([b["date"] for b in s] == D[:3] for s in b7.values()) and leve(lambda: v7.membres(D[0], 0))
               and leve(lambda: v7.membres(D[0], True)), "%s · %s" % (sorted(a7), {v: len(s) for v, s in b7.items()}))
    J7 = ["2024-%02d-%02d" % (1 + k // 28, 1 + k % 28) for k in range(60)]
    def troue(n):
        """Une valeur complète et une valeur à qui manquent `n` séances. ① RÔLE — E7b. ② CONTEXTE D'APPEL — E7b.
        ③ ENTRÉE — `n`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le nombre de séances rendues. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — séances. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
        [sort: non]
        """
        jeu = {"A": serie([1] * 60, J7), "T": serie([1] * (60 - n), J7[:10] + J7[10 + n:])}
        return len(J.VueDuMarche(jeu, ["A", "T"], None).membres(J7[40], 99)["T"])
    r["E7b"] = (troue(21) == 10 and troue(20) == 21, "trou de 21 : %d séances rendues ; trou de 20 : %d" % (troue(21), troue(20)))
    pos = charger(os.path.join(racine, "programmes", "MODULE_POSITIONS.py"), "positions_force_relative")
    bornes = ("2024-01-02", "2026-11-30")
    jouees, _ = J.jouer(FICHE, cours, mnemo, J.signal_de_la_fiche(racine, FICHE), pos, periode=bornes, lecture=lecture)
    venues = {(o["valeur"], o["date_signal"]) for o in jouees}
    recu = []

    def espion(serie, **reste):
        """Un signal muet qui note ce qu'il reçoit. ① RÔLE — voir si le marché est passé. ② CONTEXTE D'APPEL — `jouer`.
        ③ ENTRÉE — `serie` · `reste`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : []. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — note. ⑪ TERMINAISON — rend. [sort: non]
        """
        recu.append(sorted(reste))
        return []
    J.jouer(dict(FICHE, donnees_demandees="cours"), cours, mnemo, J.SignalNomme(espion, {}, "espion"), pos,
            periode=bornes, lecture=lecture)
    r["E8"] = (len(venues) > 50 and venues <= lu and recu and not any(recu),
               "%d opérations, %d hors des signaux du module ; « cours » seul : %d appels, %d avec le marché"
               % (len(jouees), len(venues - lu), len(recu), sum(1 for x in recu if x)))
    return r


def main(argv):
    """Joue les épreuves, puis les sabotages sur demande.

    ① RÔLE — Le point d'entrée. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — `argv` : la racine, `--saboter`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code de sortie. [rend: 1]
    ⑥ TRAITEMENT — ① Z0 sur la racine · ② pour chaque sabotage : une copie de programmes/, tests/ (le seul fichier de
      l'arrivée des signaux), le reste par liens ; ce même programme relancé dessus ; l'épreuve NOMMÉE doit rougir ·
      ③ M1 est aussi soumis à l'épreuve d'arrivée des signaux, qui doit le refuser.
    ⑦ UNITÉ — — ⑧ POURQUOI — Un sabotage qui rougit ailleurs que prévu ne prouve pas l'épreuve qu'il vise.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit et efface des dossiers temporaires. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or not os.path.isfile(os.path.join(args[0], MODULE)):
        print("USAGE : <racine du dépôt> [--saboter]")
        return 2
    racine = os.path.abspath(args[0])
    r = epreuves(racine)
    for n, (ok, d) in r.items():
        print("  %s %s — %s" % ("VERT  " if ok else "ROUGE ", n, d))
    rouges = [n for n, (ok, _d) in r.items() if not ok]
    if "--json" in argv:
        print("JSON " + json.dumps(rouges))
        return 1 if rouges else 0
    print("== Z0 : %d cas, %d rouge(s)" % (len(r), len(rouges)))
    muets = []
    if "--saboter" in argv and not rouges:
        ici = os.path.abspath(__file__)
        for nom, (fichier, avant, apres, vise) in SABOTAGES.items():
            d = tempfile.mkdtemp(prefix="force_relative_")
            try:
                for x in os.listdir(racine):
                    if x not in ("programmes", "tests", ".git"):
                        os.symlink(os.path.join(racine, x), os.path.join(d, x))
                shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                                ignore=shutil.ignore_patterns("__pycache__"))
                os.makedirs(os.path.join(d, "tests"))
                shutil.copy(os.path.join(racine, ARRIVEE), os.path.join(d, ARRIVEE))
                p = os.path.join(d, fichier)
                t = open(p, encoding="utf-8").read()
                if t.count(avant) != 1:
                    print("== %s : ANCRE TROUVÉE %d FOIS — l'épreuve ne peut pas tourner" % (nom, t.count(avant)))
                    return 2
                with open(p, "w", encoding="utf-8") as h:
                    h.write(t.replace(avant, apres))
                s = subprocess.run([sys.executable, "-B", ici, d, "--json"], capture_output=True, text=True, timeout=1200)
                ligne = [x for x in s.stdout.splitlines() if x.startswith("JSON ")]
                vus = json.loads(ligne[0][5:]) if ligne else ["PLANTAGE : " + (s.stderr.strip().splitlines() or ["?"])[-1][:160]]
                mord = vise in vus
                if nom.startswith("M1") and mord:
                    a = subprocess.run([sys.executable, "-B", os.path.join(d, ARRIVEE), "--signal", d, FICHE["module_signal"],
                                        FICHE["fonction_signal"], FICHE["reglages_signal"]], capture_output=True, text=True,
                                       timeout=1200)
                    mord = "REFUSÉ" in a.stdout
                    print("     arrivée des signaux : %s" % (a.stdout.strip().splitlines() or ["(rien)"])[-1][:220])
            finally:
                shutil.rmtree(d, ignore_errors=True)
            print("== %s : rouges %s (visé %s) → %s" % (nom, vus, vise, "MORD" if mord else "NE MORD PAS"))
            if not mord:
                muets.append(nom)
    print("VERDICT : %s" % ("conforme" if not rouges and not muets else "ÉCHEC · rouges %s · muets %s" % (rouges, muets)))
    return 1 if rouges or muets else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
