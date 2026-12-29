#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_SIGNAL_ABSORPTION — Jeu 24-12-2026 (Paris)
EN ESSAI · Rôle : éprouver `programmes/MODULE_SIGNAL_ABSORPTION.py` (idée C-209, « le gros volume qui n'arrive plus à
faire baisser »), et prouver que l'épreuve a des dents. SIMULATION UNIQUEMENT : aucun ordre réel.
Quand l'appeler : à chaque changement du module, de `VueDuMarche` du juge ou du fichier des cours des 20 ans.

CE QUE CETTE ÉPREUVE NE FAIT JAMAIS (BACKLOG A-1647 ⑦ : aucun test sans l'accord de Jean-Luc) : elle ne calcule aucun
gain, n'appelle jamais `jouer`, et coupe tous les cours au 12-10-2018 dès leur lecture ; les années d'examen commencent
le 15-10-2018. Elle ne compte que des DATES de signal.

USAGE
    python3 tests/EPREUVES_DU_SIGNAL_ABSORPTION_Jeu_24-12-2026.py <racine>             # les épreuves
    python3 tests/EPREUVES_DU_SIGNAL_ABSORPTION_Jeu_24-12-2026.py <racine> --saboter   # + chaque sabotage doit rougir

LES ÉPREUVES
  E1 DEUX VRAIES DATES CALCULÉES À LA MAIN (R-732), chiffres écrits dans HANDMADE plus bas : Orange 05-05-2010 et Dexia
     (clé SORTIE41) 21-04-2005. Dexia ne passe que de justesse : +0,168 % contre une médiane de +0,161 %.
  E2 un marché fabriqué où tout est vrai donne UN signal ; chaque condition, rendue fausse seule, l'éteint ; aux bornes :
     volume double pile → signal ; +0,5 % pile et −0,5 % pile → rien ; clôture égale à celle d'il y a 5 séances → rien ;
     variation égale à la médiane → rien.
  E3 LES 166, PAR DEUX CHEMINS : le module, morceau par morceau comme le juge ; et `seconde_ecriture`, qui parcourt les
     jours et non les valeurs, sans le module ni la vue du juge. Mêmes 167 signaux ; 166 achetables, 71 sans
     chevauchement ; le 167e est Valeo (clé FR) le 07-08-2001, sortie de l'indice le jour de l'achat.
  E4 SUSPENSION : une séance absente, ou un volume nul, dans les 21 dernières → rien, même si 21 lignes sont là. Cas réel :
     Lafarge (clé LG) 22-01-2004, dont une séance récente manque.
  E5 PREMIER JOUR DE COTATION : rien avant la 21e séance ; la 21e peut signaler.
  E6 ÉCHÉANCE ET FÉRIÉ : 3e vendredi → rien ; jeudi 17-04-2014, veille du Vendredi saint → rien, y compris quand les cours
     s'arrêtent ce jeudi soir ; la veille et le lendemain ouvrables → signal. Les 225 échéances de 2000 au 12-10-2018
     égalent celles tirées du calendrier officiel des séances.
  E7 PAS D'AVENIR (R-512, station ②) : sur chaque valeur, les 400 dernières séances avant le 12-10-2018 et 400 réparties
     depuis 2000, coupées au jour décidé, donnent la même décision que la série entière ; la mémoire déclarée est
     vérifiée par décalage. Ce sont les fonctions mêmes de l'épreuve d'arrivée des signaux.
  E8 LES BANQUES : la liste du module est celle de la ligne R-204 du REGISTRE, traduite par le référentiel ; aucune ne
     signale ; sans l'exclusion il y aurait d'autres signaux.
  E9 réglages mal formés, dates en désordre, cours illisible, marché absent → ValueError ; un module sans défaut : chaque
     réglage est obligatoire.
  E10 le juge accepte la fiche préparée (etudes/C209_GROS_VOLUME_Jeu_24-12-2026/), et la refuse sans « cours de toutes
     les valeurs ». Les réglages de TOUTES les épreuves sont lus dans cette fiche.
LES SABOTAGES (--saboter) : voir SABOTAGES ; chacun change une copie en mémoire du module, et l'épreuve NOMMÉE doit rougir.
CODE DE SORTIE : 0 tout est vert (et chaque sabotage a mordu) ; 1 sinon ; 2 si l'épreuve ne peut pas tourner (R-734).
"""
import csv
import datetime
import importlib.util
import json
import os
import sys
import types

sys.dont_write_bytecode = True
MODULE = os.path.join("programmes", "MODULE_SIGNAL_ABSORPTION.py")
ARRIVEE = os.path.join("tests", "EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py")
FICHE = os.path.join("etudes", "C209_GROS_VOLUME_Jeu_24-12-2026", "FICHE_PREPAREE_NON_INSCRITE.csv")
DERNIERE = "2018-10-12"         # dernière séance des années de réglage ; l'examen commence le 15-10-2018

# CALCULÉ À LA MAIN sur les lignes du fichier (volumes additionnés un à un, variations rangées dans l'ordre) :
# valeur, date, clôture il y a 5 séances, clôture de la veille, clôture du jour, somme des 20 volumes d'avant, volume
# du jour, variation du jour, médiane, combien d'actions de l'indice.
HANDMADE = [
    # Orange : 15,855 / 15,89 − 1 = −0,2203 % ; moyenne 193 121 276 / 20 = 9 656 063,8, double 19 312 127,6 < 21 974 824 ;
    # 39 actions, la 20e est SORTIE68 (Suez Environnement) à −1,619 %
    ("ORANGE", "2010-05-05", 16.335, 15.89, 15.855, 193121276, 21974824, -0.002203, -0.01619, 39),
    # Dexia : 17,88 / 17,85 − 1 = +0,1681 % ; moyenne 34 790 514 / 20 = 1 739 525,7, double 3 479 051,4 < 5 740 162 ;
    # 38 actions, entre la 19e (AXA, +0,154 %) et la 20e (Dexia elle-même, +0,168 %) : +0,161 %
    ("SORTIE41", "2005-04-21", 18.79, 17.85, 17.88, 34790514, 5740162, 0.001681, 0.00161, 38),
]

SABOTAGES = {
    "S1_hausse_au_lieu_de_baisse": ("c[i] >= c[i - baisse] * (1 - TOLERANCE)", "c[i] <= c[i - baisse]", "E2"),
    "S2_volume_du_jour_dans_la_moyenne": ("w[i - moyenne_volume:i]", "w[i - moyenne_volume + 1:i + 1]", "E2"),
    "S3_variation_large": ("abs(variation) >= variation_max - TOLERANCE", "abs(variation) > variation_max + TOLERANCE", "E2"),
    "S4_marche_ignore": ("if variation > mediane + TOLERANCE:", "if True:", "E2"),
    "S5_egal_au_marche_admis": ("variation > mediane + TOLERANCE", "variation >= mediane", "E2"),
    "S6_moyenne_au_lieu_de_mediane": ("statistics.median(variations)", "statistics.mean(variations)", "E3"),
    "S7_echeances_ignorees": (" or est_une_echeance_mensuelle(dates[i])", "", "E6"),
    "S8_ferie_ignore": ("if vendredi + datetime.timedelta(2) == _dimanche_de_paques(d.year):", "if False:", "E6"),
    "S9_seance_absente_admise": (" or dates[i - memoire + 1:i + 1] != seances", "", "E4"),
    "S10_volume_nul_admis": ("if not w[i] or not all(avant) or w[i]", "if w[i]", "E4"),
    "S11_banques_admises": ("if marche.valeur in EXCLUES_PAR_R204:", "if False:", "E8"),
    "S12_hors_indice_admise": ("marche.valeur not in membres or ", "", "E3"),
    "S13_lit_demain_chez_les_autres": ("lambda: _marche_du_jour(marche, dates[i], memoire)",
                                       "lambda: _marche_du_jour(marche, dates[min(i + 1, len(dates) - 1)], memoire)", "E7"),
    "S14_lit_demain_chez_elle": ("variation = c[i] / c[i - 1] - 1", "variation = c[min(i + 1, len(c) - 1)] / c[i] - 1", "E7"),
    "S15_memoire_trop_courte": ("return max(baisse, moyenne_volume) + 1", "return max(baisse, moyenne_volume)", "E5"),
    "S16_quatre_seances": ("c[i - baisse] * (1", "c[i - baisse + 1] * (1", "E2"),
    "S17_seuil_ecrit_en_dur": ("abs(variation) >= variation_max", "abs(variation) >= 0.005", "E9"),
    "S18_tolerance_nulle": ("TOLERANCE = 1e-12", "TOLERANCE = 0.0", "E2"),
    "S19_echeance_inconnue_admise": ('if echeances != "mensuelles":', "if False:", "E9"),
}


def charger(chemin, nom):
    """Charge un fichier Python par son chemin. ① RÔLE — le juge, l'épreuve d'arrivée. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `chemin`, `nom`. ④ CONDITIONS D'ENTRÉE — il existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — — ⑧ POURQUOI — son nom porte une date. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — exécute le fichier. ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nom] = mod
    spec.loader.exec_module(mod)
    return mod


def module_depuis(texte):
    """Fabrique le module depuis son texte. ① RÔLE — jouer une copie sabotée sans écrire de fichier. ② CONTEXTE D'APPEL —
    `main`. ③ ENTRÉE — `texte`. ④ CONDITIONS D'ENTRÉE — du Python. ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — compiler, exécuter. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun hors du module.
    ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    m = types.ModuleType("absorption_sous_epreuve")
    exec(compile(texte, "MODULE_SIGNAL_ABSORPTION", "exec"), m.__dict__)
    return m


def leve(f):
    """Dit si un appel lève ValueError. ① RÔLE — les refus en une ligne. ② CONTEXTE D'APPEL — E9, E10. ③ ENTRÉE — `f`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1] ⑥ TRAITEMENT — appeler. ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — toute autre erreur compte comme « pas de refus ». ⑩ EFFET — celui de `f`.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    try:
        f()
    except ValueError:
        return True
    except Exception:
        return False
    return False


def echeances_du_calendrier(cal):
    """Rend les échéances mensuelles d'après les séances qui ont eu lieu.

    ① RÔLE — Une référence indépendante du calcul de Pâques. ② CONTEXTE D'APPEL — E6, `seconde_ecriture`.
    ③ ENTRÉE — `cal` : les séances officielles, triées. ④ CONDITIONS D'ENTRÉE — aucune séance ne manque.
    ⑤ SORTIE — UNE valeur : l'ensemble des dates. [rend: 1]
    ⑥ TRAITEMENT — pour chaque mois, le vendredi du 15 au 21 ; reculer tant que ce n'est pas une séance.
    ⑦ UNITÉ — — ⑧ POURQUOI — Ici on a le droit de regarder en arrière ; le module, lui, doit le savoir le jeudi soir.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    ouvertes, out = set(cal), set()
    for mois in sorted({d[:7] for d in cal}):
        d = next(x for x in (datetime.date.fromisoformat("%s-%02d" % (mois, k)) for k in range(15, 22)) if x.weekday() == 4)
        if d.isoformat() <= cal[-1]:
            while d.isoformat() not in ouvertes:
                d -= datetime.timedelta(1)
            out.add(d.isoformat())
    return out


def seconde_ecriture(cours, cal, dans, exclues, g):
    """Recompte tous les signaux sans le module ni la vue du juge.

    ① RÔLE — Le second chemin d'E3. ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `cours` : valeur → séances · `cal` : les séances officielles · `dans(v, jour)` · `exclues` : les banques ·
      `g` : les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Séances triées. ⑤ SORTIE — UNE valeur : l'ensemble des (date, valeur). [rend: 1]
    ⑥ TRAITEMENT — jour par jour : ranger les variations des membres, prendre le milieu ; garder ceux qui font mieux ;
      puis vérifier chaque condition par des produits au lieu de divisions.
    ⑦ UNITÉ — — ⑧ POURQUOI — Un autre ordre de calcul, le calendrier OFFICIEL au lieu des dates des autres actions.
    ⑨ CE QUI CLOCHE — Même lecteur de cours que le juge : une erreur de lecture serait commune.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    par_jour = {v: {b["date"]: (b["close"], b["volume"]) for b in s} for v, s in cours.items()}
    ech, trouves, n, k = echeances_du_calendrier(cal), set(), g["moyenne_volume"], g["baisse"]
    for t in range(1, len(cal)):
        hier, jour = cal[t - 1], cal[t]
        z = sorted((q[jour][0] / q[hier][0] - 1, v) for v, q in par_jour.items()
                   if jour in q and hier in q and dans(v, jour))
        if not z or jour in ech or t < n:
            continue
        milieu = (z[(len(z) - 1) // 2][0] + z[len(z) // 2][0]) / 2
        for r, v in z:
            if r - milieu <= 1e-12 or v in exclues:
                continue
            q = [par_jour[v].get(d) for d in cal[t - n:t + 1]]
            if any(x is None or not x[1] for x in q):
                continue
            p1, p0 = q[-1][0], q[-2][0]
            if p1 < q[-1 - k][0] and n * q[-1][1] >= g["volume"] * sum(x[1] for x in q[:-1]) \
                    and p0 * g["variation_max"] - abs(p1 - p0) > 1e-9 * p0:
                trouves.add((jour, v))
    return trouves


def sans_chevauchement(rangs, duree):
    """Compte les achats quand on n'en tient qu'un à la fois. ① RÔLE — les 71 de la déclaration. ② CONTEXTE D'APPEL — E3.
    ③ ENTRÉE — `rangs` : séances de signal ; `duree` : 20. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — passer au premier signal plus de `duree` séances après le précédent retenu. ⑦ UNITÉ — séances.
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — suppose que chaque position dure 20 séances. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    compte, libre = 0, -1
    for r in sorted(set(rangs)):
        if r > libre:
            compte, libre = compte + 1, r + duree
    return compte


def jours_ouvres(fin, combien, fermes=()):
    """Rend `combien` jours de semaine finissant à `fin`, sans les fermés. ① RÔLE — un calendrier fabriqué. ② CONTEXTE
    D'APPEL — `epreuves`. ③ ENTRÉE — `fin`, `combien`, `fermes`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — reculer. ⑦ UNITÉ — jours. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    d, out = datetime.date.fromisoformat(fin), []
    while len(out) < combien:
        if d.weekday() < 5 and d.isoformat() not in fermes:
            out.append(d.isoformat())
        d -= datetime.timedelta(1)
    return out[::-1]


def epreuves(M, J, A, reel, g, fiche, racine):
    """Joue E1 à E10 sur un module (vrai ou saboté) et rend leurs verdicts.

    ① RÔLE — Toutes les épreuves. ② CONTEXTE D'APPEL — `main`, une fois par module.
    ③ ENTRÉE — `M` : le module · `J` : le juge · `A` : l'épreuve d'arrivée des signaux · `reel` : les cours coupés, la
      lecture, la seconde écriture et les banques · `g` : les réglages · `fiche` · `racine`.
    ④ CONDITIONS D'ENTRÉE — Aucun cours de `reel` après DERNIERE.
    ⑤ SORTIE — UNE valeur : {nom: (vert, détail)}. [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête ; une exception dans une épreuve la rend rouge. ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    cours, lecture, second, banques = reel["cours"], reel["lecture"], reel["second"], reel["banques"]
    cal, passages = lecture["seances"], lecture["passages"]
    rang = {d: i for i, d in enumerate(cal)}
    vue = J.VueDuMarche(cours, reel["univers"], lecture)
    f = M.signaux_absorption

    def marche_fabrique(jours, clotures=None, volumes=None, sans=(), autres=(-0.01, -0.02, -0.03), dernier=None):
        """Joue un marché fabriqué. ① RÔLE — un cas à la main. ② CONTEXTE D'APPEL — E2, E4, E5, E6. ③ ENTRÉE — `jours` ·
        `clotures`, `volumes` : fin de série de X · `sans` : séances absentes de X · `autres` : variations du dernier jour
        des autres actions · `dernier` : couper là. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : les dates signalées.
        [rend: 1] ⑥ TRAITEMENT — X vaut 100, puis baisse ; volumes 1000. ⑦ UNITÉ — euros. ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
        fin_c, fin_v = clotures or [99.0, 98.0, 97.0, 96.0, 96.1], volumes or [2500.0]
        n = len(jours)
        c = [100.0] * (n - len(fin_c)) + list(fin_c)
        w = [1000.0] * (n - len(fin_v)) + list(fin_v)
        jeu = {"X": [{"date": d, "close": c[k], "volume": w[k]} for k, d in enumerate(jours) if d not in sans]}
        for k, r in enumerate(autres):
            jeu["A%d" % k] = [{"date": d, "close": 50.0 * (1 + r if d == jours[-1] else 1), "volume": 1.0} for d in jours]
        if dernier:
            jeu = {v: [b for b in s if b["date"] <= dernier] for v, s in jeu.items()}
        return [jeu["X"][x["i"]]["date"] for x in f(jeu["X"], J.VueDuMarche(jeu, sorted(jeu), None).pour("X"), **g)]

    def e1():
        """Les deux dates à la main."""
        det, ok = [], True
        for v, d, c5, c1, c0, somme, vol, r, med, combien in HANDMADE:
            s = [b for b in cours[v] if b["date"] <= d][-21:]
            brut = (s[-6]["close"], s[-2]["close"], s[-1]["close"], sum(b["volume"] for b in s[:-1]), s[-1]["volume"])
            x = [y for y in f(s, vue.pour(v), **g) if y["i"] == 20]
            bon = brut == (c5, c1, c0, somme, vol) and len(x) == 1 and abs(x[0]["variation"] - r) < 1e-6 \
                and abs(x[0]["mediane"] - med) < 1e-5 and abs(x[0]["volume_relatif"] - vol / (somme / 20)) < 1e-9 \
                and sum(1 for m in vue.membres(d, 2).values() if len(m) == 2) == combien
            ok, det = ok and bon, det + ["%s %s %s" % (v, d, "%.4f %% contre %.4f %%, volume × %.2f" % (
                100 * x[0]["variation"], 100 * x[0]["mediane"], x[0]["volume_relatif"]) if x else "RIEN")]
        return ok, " · ".join(det)

    mercredi = jours_ouvres("2014-03-12", 30)

    def e2():
        """Chaque condition, seule, éteint le signal ; les bornes."""
        m = lambda **k: len(marche_fabrique(mercredi, **k))
        attendus = [("tout vrai", m(), 1), ("volume double pile", m(volumes=[2000.0]), 1),
                    ("volume un titre sous le double", m(volumes=[1999.0]), 0),
                    ("même clôture qu'il y a 5 séances", m(clotures=[96.1, 98.0, 97.0, 96.0, 96.0, 96.1]), 0),
                    ("plus haut qu'il y a 5 séances", m(clotures=[95.0, 98.0, 97.0, 96.0, 96.0, 96.1]), 0),
                    ("plus bas qu'il y a 5, plus haut qu'il y a 4", m(clotures=[99.0, 95.0, 96.0, 96.0, 96.0, 96.1]), 1),
                    ("+0,5 % pile", m(clotures=[99.0, 98.0, 97.0, 20.0, 20.1]), 0),
                    ("−0,5 % pile", m(clotures=[99.0, 98.0, 97.0, 20.0, 19.9]), 0),
                    # 16,08 / 16 − 1 = 0,5 % exactement ; en virgule flottante, 0,004999999999999893
                    ("+0,5 % pile, arrondi dessous par le calcul", m(clotures=[99.0, 98.0, 97.0, 16.0, 16.08]), 0),
                    ("+0,45 %", m(clotures=[99.0, 98.0, 97.0, 20.0, 20.09]), 1),
                    ("−0,45 %", m(clotures=[99.0, 98.0, 97.0, 20.0, 19.91]), 1),
                    ("moins bien que le marché", m(autres=(0.01, 0.02, 0.03)), 0),
                    ("égal à la médiane", m(clotures=[99.0, 98.0, 97.0, 50.0, 50.1], autres=(0.002, -0.01, 0.01)), 0)]
        faux = [(n, lu, veut) for n, lu, veut in attendus if lu != veut]
        return not faux, "%d cas, écarts : %s" % (len(attendus), faux or "aucun")

    def e3():
        """Les 166, par deux chemins."""
        lus, achetables = set(), set()
        for v in reel["univers"]:
            r = {b["date"]: k for k, b in enumerate(cours[v])}
            for s in J.couper_aux_trous(cours[v], lecture["trous"].get(v, [])):
                lus |= {(s[x["i"]]["date"], v) for x in f(s, vue.pour(v), **g)}
            for d, w in lus:
                if w == v and r[d] + 1 < len(cours[v]) and J.dans_l_indice(passages[v], cours[v][r[d] + 1]["date"]):
                    achetables.add((d, v))
        seuls = sans_chevauchement([rang[d] for d, _v in achetables], int(fiche["horizon"]))
        return (lus == second and len(lus) == 167 and len(achetables) == 166 and seuls == 71
                and lus - achetables == {("2001-08-07", "FR")}), (
            "module %d signaux, seconde écriture %d, %d écart(s) ; achetables %d ; sans chevauchement %d ; non achetable %s"
            % (len(lus), len(second), len(lus ^ second), len(achetables), seuls, sorted(lus - achetables)))

    def e4():
        """La suspension."""
        absent = marche_fabrique(mercredi, sans=(mercredi[-10],))
        loin = marche_fabrique(mercredi, sans=(mercredi[-22],))
        volumes = [2500.0]
        nul = marche_fabrique(mercredi, volumes=[0.0] + [1000.0] * 8 + volumes)
        soir = marche_fabrique(mercredi, sans=(mercredi[-1],))
        lg = [b for b in cours["LG"] if b["date"] <= "2004-01-22"]
        manque = [d for d in cal[rang["2004-01-22"] - 20:rang["2004-01-22"] + 1] if d not in {b["date"] for b in lg}]
        vrai = [x for x in f(lg[-40:], vue.pour("LG"), **g) if x["i"] == 39]
        return (absent == nul == soir == [] and len(loin) == 1 and len(manque) >= 1 and not vrai), (
            "absente dans les 21 : %s ; absente avant : %s ; volume nul : %s ; pas de cours le soir : %s ; Lafarge "
            "22-01-2004, séance(s) manquante(s) %s : %s" % (absent, loin, nul, soir, manque, vrai or "rien"))

    def e5():
        """Le premier jour de cotation."""
        def neuve(k):
            """X cotée depuis `k` séances. ① RÔLE — E5. ⑤ SORTIE — UNE valeur : le nombre de signaux. [rend: 1] [sort: non]"""
            return len(marche_fabrique(mercredi, sans=tuple(mercredi[:-k])))
        vus = {k: neuve(k) for k in (1, 6, 20, 21)}
        return vus == {1: 0, 6: 0, 20: 0, 21: 1}, "signaux selon les séances de cotation : %s" % vus

    def e6():
        """Les échéances."""
        saint = ("2014-04-18", "2014-04-21")
        cas = {d: len(marche_fabrique(jours_ouvres(d, 30, saint))) for d in
               ("2014-04-16", "2014-04-17", "2014-04-22", "2014-03-20", "2014-03-21", "2014-03-14")}
        jeudi = len(marche_fabrique(jours_ouvres("2014-04-17", 30, saint), dernier="2014-04-17"))
        calc, vu = {d for d in cal if M.est_une_echeance_mensuelle(d)}, echeances_du_calendrier(cal)
        return (cas == {"2014-04-16": 1, "2014-04-17": 0, "2014-04-22": 1, "2014-03-20": 1, "2014-03-21": 0,
                        "2014-03-14": 1} and jeudi == 0 and calc == vu and len(vu) == 225), (
            "%s ; %d échéances calculées, %d au calendrier, %d écart(s)" % (cas, len(calc), len(vu), len(calc ^ vu)))

    def e7():
        """Pas d'avenir."""
        dates = signales = rangs = 0
        memoire = M.memoire_signaux_absorption(**g)
        for v in reel["univers"]:
            neuf = lambda: A.SignalDansLeMarche(J.SignalNomme(f, g, "épreuve C-209"),
                                                J.VueDuMarche(cours, reel["univers"], lecture), v)
            motif, n, s, _h = A.comparer(neuf(), cours[v], lambda d: J.dans_l_indice(passages[v], d), memoire, neuf)
            if motif is None:
                motif, k = A.verifier_la_memoire(neuf(), cours[v], memoire)
                rangs += k
            if motif:
                return False, "%s : %s" % (v, motif[:200])
            dates, signales = dates + n, signales + s
        return dates > 10000 and signales > 20 and rangs > 10000, (
            "%d valeurs, %d dates coupées dont %d signalées, mémoire %d vérifiée sur %d rangs"
            % (len(reel["univers"]), dates, signales, memoire, rangs))

    def e8():
        """Les banques."""
        bruts = {v: len(f(cours[v], vue.pour(v), **g)) for v in banques if v in cours}
        return (M.EXCLUES_PAR_R204 == banques and len(bruts) == 4 and not any(bruts.values())), (
            "R-204 : %s ; signaux rendus %s" % (sorted(banques), sum(bruts.values())))

    def e9():
        """Les refus."""
        s = [{"date": d, "close": 10.0, "volume": 5.0} for d in mercredi]
        X = J.VueDuMarche({"X": s}, ["X"], None).pour("X")
        change = [dict(g, **k) for k in ({"baisse": 0}, {"baisse": "5"}, {"baisse": True}, {"volume": 0}, {"volume": "2"},
                                         {"moyenne_volume": 0}, {"moyenne_volume": 20.0}, {"variation_max": 0},
                                         {"variation_max": 1}, {"variation_max": float("nan")}, {"echeances": "aucune"},
                                         {"echeances": ""})]
        series = [s[::-1], s + s[-1:], [dict(s[0], date="12/03/2014")], [dict(s[0], close=float("nan"))],
                  [dict(s[0], close=-1)], [dict(s[0], volume="")], [{"date": s[0]["date"], "close": 1}]]
        admis = [k for k in change if not leve(lambda: f(s, X, **k)) or not leve(lambda: M.memoire_signaux_absorption(**k))]
        admis += [k for k in series if not leve(lambda: f(k, X, **g))]
        admis += [] if leve(lambda: f(s, None, **g)) else ["marché absent"]
        import inspect
        defauts = [p.name for p in inspect.signature(f).parameters.values() if p.default is not p.empty]
        ancien = dict(g)
        g["variation_max"] = 0.02                      # le réglage commande : avec 2 %, +1 % devient admis
        try:
            large = len(marche_fabrique(mercredi, clotures=[99.0, 98.0, 97.0, 20.0, 20.2]))
        finally:
            g.update(ancien)
        etroit = len(marche_fabrique(mercredi, clotures=[99.0, 98.0, 97.0, 20.0, 20.2]))
        return not admis and not defauts and (large, etroit) == (1, 0), (
            "admis à tort : %s ; réglages par défaut : %s ; +1 %% admis à 2 %% : %d, à 0,5 %% : %d"
            % (admis or "aucun", defauts or "aucun", large, etroit))

    def e10():
        """Le juge et la fiche préparée."""
        oui = not leve(lambda: J.signal_de_la_fiche(racine, fiche))
        non = leve(lambda: J.signal_de_la_fiche(racine, dict(fiche, donnees_demandees="cours")))
        return oui and non and J.manques_du_jeu(fiche) == [], "acceptée %s ; refusée sans les autres cours %s" % (oui, non)

    r = {}
    for nom, epreuve in (("E1", e1), ("E2", e2), ("E3", e3), ("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7), ("E8", e8),
                         ("E9", e9), ("E10", e10)):
        try:
            r[nom] = epreuve()
        except Exception as e:
            r[nom] = (False, "%s : %s" % (type(e).__name__, str(e)[:200]))
    return r


def main(argv):
    """Joue les épreuves, puis les sabotages sur demande.

    ① RÔLE — Le point d'entrée. ② CONTEXTE D'APPEL — La ligne de commande. ③ ENTRÉE — `argv` : la racine, `--saboter`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code de sortie. [rend: 1]
    ⑥ TRAITEMENT — ① lire la fiche préparée, la loi, les cours, et les couper à DERNIERE · ② les épreuves · ③ chaque
      sabotage : le texte du module changé en mémoire ; l'épreuve nommée doit rougir.
    ⑦ UNITÉ — — ⑧ POURQUOI — Saboter en mémoire : aucune copie du dépôt, les cours ne sont lus qu'une fois.
    ⑨ CE QUI CLOCHE — Le lecteur charge le fichier entier avant la coupe : les cours d'après existent en mémoire un
      instant, aucun n'est employé ni affiché.
    ⑩ EFFET — Change le dossier courant ; lit des fichiers. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or not os.path.isfile(os.path.join(args[0], MODULE)):
        print("USAGE : <racine du dépôt> [--saboter]")
        return 2
    racine = os.path.abspath(args[0])
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    J = charger(os.path.join(racine, "programmes", "JUGE_DES_STRATEGIES.py"), "juge_absorption")
    A = charger(os.path.join(racine, ARRIVEE), "arrivee_absorption")
    import CONTRATS_DES_FICHIERS as C
    with open(FICHE, encoding="utf-8", newline="") as h:
        fiches = list(csv.DictReader(h))
    fiche = fiches[0]
    g = json.loads(fiche["reglages_signal"])
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    # LE TÉMOIN DES 20 ANS EN SERVICE : le dernier du contrat qui vit hors des archives
    temoin = [x for x in C.FICHIERS_DE_COURS_AU_COURS_BRUT if x.startswith("temoins/")][-1]
    cours, lecture = J.lire_par_le_lecteur(racine, temoin, mnemo)
    cours = {v: [b for b in s if b["date"] <= DERNIERE] for v, s in cours.items()}
    cours = {v: s for v, s in cours.items() if s}
    lecture = dict(lecture, seances=[d for d in lecture["seances"] if d <= DERNIERE])
    if max(s[-1]["date"] for s in cours.values()) != DERNIERE:
        print("ARRÊT : les cours ne s'arrêtent pas au %s" % DERNIERE)
        return 2
    with open(os.path.join("gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as h:
        loi = next(x for x in h if x.startswith("- **R-204**"))
    noms = loi.split(":", 1)[1].split(".")[0].split(",")
    banques = {J.cle_valeur(n.strip()) for n in noms}
    if not banques <= set(mnemo.values()):
        print("ARRÊT : R-204 nomme une valeur que le référentiel ne connaît pas : %s" % sorted(banques))
        return 2
    univers, _ = J.valeurs_jouees(fiche, cours, mnemo, lecture)
    dans = lambda v, j: v in univers and J.dans_l_indice(lecture["passages"][v], j)
    reel = {"cours": cours, "lecture": lecture, "univers": univers, "banques": banques,
            "second": seconde_ecriture(cours, lecture["seances"], dans, banques, g)}
    with open(MODULE, encoding="utf-8") as h:
        texte = h.read()
    r = epreuves(module_depuis(texte), J, A, reel, g, fiche, racine)
    for n, (ok, d) in r.items():
        print("  %s %s — %s" % ("VERT  " if ok else "ROUGE ", n, d), flush=True)
    rouges, muets = [n for n, (ok, _d) in r.items() if not ok], []
    print("== Z0 : %d épreuves, %d rouge(s) ; cours lus : %s, coupés au %s" % (len(r), len(rouges), temoin, DERNIERE))
    if "--saboter" in argv and not rouges:
        for nom, (avant, apres, vise) in SABOTAGES.items():
            if texte.count(avant) != 1:
                print("== %s : ANCRE TROUVÉE %d FOIS — l'épreuve ne peut pas tourner" % (nom, texte.count(avant)))
                return 2
            s = epreuves(module_depuis(texte.replace(avant, apres)), J, A, reel, g, fiche, racine)
            vus = [n for n, (ok, _d) in s.items() if not ok]
            print("== %s : rouges %s (visé %s) → %s" % (nom, vus, vise, "MORD" if vise in vus else "NE MORD PAS"), flush=True)
            if vise not in vus:
                muets.append(nom)
        print("== %d sabotages, %d muet(s)" % (len(SABOTAGES), len(muets)))
    print("VERDICT : %s" % ("conforme" if not rouges and not muets else "ÉCHEC · rouges %s · muets %s" % (rouges, muets)))
    return 1 if rouges or muets else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
