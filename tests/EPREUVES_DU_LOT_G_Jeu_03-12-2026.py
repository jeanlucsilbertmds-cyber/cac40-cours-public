#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_G_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver, par un cas qui NOMME sa fonction et par un sabotage qui le fait rougir, que des
lignes de la grille R-505 v2 marquées « décidé, non branché » sont en réalité branchées (lot G du plan
/home/claude/PLAN_R505/preuves/PLAN_DES_57_CRITERES.md). Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_G_Jeu_03-12-2026.py <copie_sans_.git> [--sans-sabotages]
    Rien n'est écrit dans la copie : chaque sabotage vit dans une racine de liens durs, sous un dossier temporaire
    effacé à la fin.

LE SENS EN TÊTE — Les cas, chacun pour une ligne de la grille (donnees/GRILLE_R505_V2.csv) :
  G1  E3-S6               `MODULE_JUGEMENT.coupure_70_30` : bande = le plus grand de 21 et de l'horizon, en séances du
                          calendrier ; un signal dans la bande ne compte d'aucun côté (attendus écrits à la main).
  G2  E3-PURGE-SANS-DELAI `coupure_70_30` et `purgee_sans_delai`, horizon « aucune » : toute opération encore ouverte
                          à la bande est RETIRÉE des 70 %, quelle que soit sa durée, puis 21 séances d'embargo.
  G3  E3-S5               `JOUER_LES_VERSIONS.recul_maximum` (délai chiffré le plus long + 1), `fin_utilisable` (les
                          achats s'arrêtent délai + 1 séances avant la fin), `MODULE_POSITIONS.vendre` et
                          `MODULE_JUGEMENT.est_non_terminee` (une position « sans délai » ouverte à la fin est marquée
                          FIN_DES_DONNEES, donc NON TERMINÉE).
  G4  E3-VERSIONS-SUR-70  le VRAI JOUER_LES_VERSIONS, en processus, sur trois VRAIES versions de C5E10-OBS-V1 (dont une
                          « aucune » et une d'horizon 30) et le fichier maître 2024-2026 : `partie_de_reglage`, cours
                          coupés à la fin des 70 % moins la bande — ce sont les cas A0 à B2 de
                          tests/EPREUVES_DE_LA_PARTIE_DE_REGLAGE_Ven_27-11-2026.py (`cas_a_et_b`, importé, jamais
                          recopié, R-708), SANS son cas C (qui lit la fiche d'IND-001-RETEST : interdit à ce lot).
  G5  E5-BAREME           `MODULE_POSITIONS.frais_ordre` : achat de 100 000 € de Bouygues le 30-04-2026 = 150 € de
                          courtage + 400 € de taxe (ligne du barème réel) ; puis l'épreuve du barème
                          tests/EPREUVES_DU_BAREME_DES_FRAIS_Jeu_29-10-2026.py rejouée en Z0 (E10 : chaque chemin qui
                          chiffre un trade suit un barème PIÈGE ; un taux écrit dans le code ne le suit pas).
  G6  E2-AUCUNE-EPOQUE-PERDANTE  `MODULE_JUGEMENT.controle_des_types_de_marche` : 30 pertes dans HAUSSE_CALME → BLOQUE ;
                          les mêmes opérations, une sur deux gagnante de 150 €, → PASSE.
  G7  E1-ACTIONS-PRESENTES `JUGE_DES_STRATEGIES.achat_admis` et `dans_l_indice` : VRAIES lignes du fichier maître —
                          Bureau Veritas entre au CAC 40 le 2024-12-23, Eiffage le 2025-12-22, Euronext le 2025-09-22 :
                          achat refusé la séance d'avant, admis le jour d'entrée ; `jouer_une_entree` ne joue rien la
                          veille ; la lecture unique demande toujours la composition (`lire_par_le_lecteur`).
  G8  E1-REGISTRE-ESSAIS  `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees` sur un registre FABRIQUÉ : un
                          jugement réel compte, NON JUGEABLE et un jugement postérieur ne comptent pas ; le jugement
                          d'une sœur sous LE MÊME reçu d'envoi ne compte pas, quel que soit l'ordre (défaut « 5a, k
                          dépend de l'ordre » d'A-1203, réparé par fusion3 et restreint par fusion6).
  G9  E3-MEMES-CALCULS    `JOUER_LES_VERSIONS.calibrer_par_le_juge` : le VRAI JOUER sur les mêmes trois versions, mais
                          un calcul DIVERGENT injecté dans ce processus (le résumé du juge vu par JOUER gagne 1 €) ; le
                          juge seul, lancé par `calibrer_par_le_juge` dans un autre processus, ne le voit pas : JOUER
                          doit refuser (« ne rendent pas la même chose pour la fiche ») et ne rien écrire.

① RÔLE — Jouer G1 à G9 sur la copie, puis chaque SABOTAGE (un programme faussé dans une racine de liens durs) sur les
  cas qu'il vise : chacun doit faire tomber au moins un cas.
② CONTEXTE D'APPEL — À la main (l'auteur, son relecteur, Cowork) ; épreuve courte du lot G (moins de 2 minutes en local
  sur la machine du Chat le 03-12-2026, mesurée à la livraison).
③ ENTRÉE — La copie (sans .git) ; `--sans-sabotages` ; `--interne <racine> <travail> <cas,…>` est l'appel de soi-même.
④ CONDITIONS D'ENTRÉE — La copie porte programmes/, tests/ (les deux épreuves importées), donnees/ (cours_maitre.csv,
  cac40_strategies.csv, la combinatoire de C5E10-OBS-V1, BAREME_FRAIS.csv, VALEURS_TTF.csv), gouvernance/ et temoins/
  (golden et son témoin, pour le calibrage du juge).
⑤ SORTIE — Le code de sortie : 0 si tous les cas tiennent ET si chaque sabotage fait tomber un cas qu'il vise ; 1 sinon ;
  2 si l'épreuve n'a pas pu tourner (copie avec .git, ancre de sabotage introuvable ou non unique — R-734).
⑥ TRAITEMENT — ① les cas, dans un processus neuf (`--interne`) · ② pour chaque sabotage : une racine de liens durs, le
  programme visé recopié faussé, les cas visés rejoués dans un processus neuf · ③ verdict.
⑦ UNITÉ — Séances, dates AAAA-MM-JJ, euros.
⑧ POURQUOI — CONTROLER_LA_GRILLE n'accepte BRANCHÉ qu'avec une fonction et une épreuve qui existent et qui se nomment ;
  il ne prouve pas que l'épreuve rougit sans la fonction (son ⑨ (1)). « Une épreuve qui reste verte quand on retire ce
  qu'elle teste n'est pas une preuve, c'est une décoration » (instructions du projet, §7).
⑨ CE QUI CLOCHE — ① G4, G5 et G9 jouent de vrais programmes sur le fichier maître (2024 et après) : il grandit chaque
  soir ; les cas n'exigent aucun compte qui en dépende, sauf les dates d'entrée de G7 (fixes). ② G5 relance une autre
  épreuve (environ 30 s) : son verdict est celui de cette épreuve. ③ G6 éprouve la fonction seule ; son appel par la
  porte (`grille_de_validation` → `_epoques_calculees` → `controle_des_types_de_marche`) est lu dans le code et rejoué
  par la répétition générale (E6 « époques PASSE »), pas ici. ④ G8 éprouve la LECTURE du registre ; l'inscription
  d'un jugement par la porte est éprouvée par la répétition générale (A6), pas ici ; que les versions ÉCARTÉES par le
  tri entrent au registre est la ligne E3-VERSION-EST-UN-ESSAI (lot M), non prouvée ici. ⑤ G9 prouve le garde-fou du
  calibrage sur la FICHE ; les autres versions sont gardées par le témoin de résultats (⑨ de `calibrer_par_le_juge`) :
  des frais doublés sur une seule version passeraient ce cas.
⑩ EFFET — Écrit et efface un dossier temporaire (sous /dev/shm s'il existe) ; lance des sous-processus.
⑪ TERMINAISON — Sort lui-même ; chaque sous-processus est borné à 300 s. Un de mes appels peut-il ne pas revenir ? Non.
"""
import contextlib
import csv
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

# LA COPIE DE CERTIFICATION (cause 01 a, superviseur R-759 du 09-12-2026) : cette épreuve ne tourne que sur une copie
# SANS .git ; elle le DÉCLARE ici, et programmes/CERTIFIER_LA_VERSION.py (`copie_declaree`) la joue sur une copie
# sans .git, vérifiée. Sans cette ligne, elle recevait la copie commune et s'arrêtait (« porte .git »).
COPIE_DE_CERTIFICATION = "sans_git"

sys.dont_write_bytecode = True
PARTIE = "EPREUVES_DE_LA_PARTIE_DE_REGLAGE_Ven_27-11-2026.py"
BAREME = "EPREUVES_DU_BAREME_DES_FRAIS_Jeu_29-10-2026.py"
MJ, JV_, JS, MP_, CE = ("MODULE_JUGEMENT.py", "JOUER_LES_VERSIONS.py", "JUGE_DES_STRATEGIES.py", "MODULE_POSITIONS.py",
                        "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py")

# LES SABOTAGES : (nom, ce qu'il retire, programme visé, texte d'origine, texte saboté, cas visés)
SABOTAGES = [
    ("SG1", "bande de 21 seule, sans l'horizon", MJ,
     "        embargo_seances = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))",
     "        embargo_seances = EMBARGO_PUBLIE_SEANCES", ("G1", "G4")),
    ("SG1b", "un signal de la bande compté dans les 70 %", MJ,
     "        if r < i_frontiere - embargo_seances:", "        if r < i_frontiere:", ("G1",)),
    ("SG2", "purge « sans délai » retirée de la coupure", MJ,
     "        purgees = [o for o in avant if purgee_sans_delai(o, debut_bande)]", "        purgees = []", ("G2", "G4")),
    ("SG2b", "purge réduite aux opérations sans date de sortie", MJ,
     '    return not o.get("date_sortie") or not o["date_sortie"] < debut_bande',
     '    return not o.get("date_sortie")', ("G2",)),
    ("SG3", "recul fixe 26", JV_, "    return horizon_max + 1\n", "    return 26\n", ("G3",)),
    ("SG3b", "fin des achats sans la séance d'achat", JV_, "    besoin = horizon_max + 1", "    besoin = horizon_max",
     ("G3",)),
    ("SG3c", "le motif FIN_DES_DONNEES ne marque plus NON TERMINÉE", MJ,
     '    return o.get("motif") == _commun().MOTIF_FIN_DES_DONNEES or not o.get("date_sortie")',
     '    return not o.get("date_sortie")', ("G3",)),
    ("SG4", "cours non coupés à la partie de réglage", JV_,
     '    cours_du_jeu = cours_coupes_a(cours, derniere)',   # 18-12-2026 : la coupure sortie en fonction (R-708)
     "    cours_du_jeu = cours", ("G4",)),
    ("SG4b", "garde-fou des opérations hors des 70 % retiré", JV_,
     '    if c.get("n_30") or c.get("n_ecartes"):', "    if False:", ("G4",)),
    ("SG5", "courtage écrit en dur dans le juge (0,15 %, sans la taxe)", JS,
     'f_tot = _far(q, pe, px, v, serie[j]["date"], d_sortie, bareme)["total"]',
     "f_tot = 0.0015 * q * (pe + px)", ("G5",)),
    ("SG6", "un type perdant à coup sûr ne bloque plus", MJ,
     # réunion 3 : ancre MORTE depuis le lot J (le jugement d'un type a quitté la boucle) — recalée sur la fonction
     '    if proba["p_perdante"] < seuil_epoque:\n        return "PERDANT"',
     '    if False:\n        return "PERDANT"', ("G6",)),
    ("SG7", "`dans_l_indice` répond toujours oui", JS,
     "    return any(a <= jour and (b is None or jour <= b) for a, b in passages)", "    return True", ("G7",)),
    ("SG7b", "`achat_admis` ne consulte plus la composition", JS,
     '    if lecture is None or not lecture.get("composition"):', "    if True:", ("G7",)),
    ("SG7c", "la lecture unique ne demande plus la composition", JS,
     '"composition": True, "seances": seances,', '"composition": False, "seances": seances,', ("G7",)),
    ("SG8", "le jugement d'une sœur du même reçu compte (5a remis)", CE,
     '            if meme_envoi is not None and e.get("preenregistrement") == meme_envoi:', "            if False:",
     ("G8",)),
    ("SG8b", "un NON JUGEABLE compte", CE,
     '        if d <= limite and res["verdict"] != "NON JUGEABLE":', "        if d <= limite:", ("G8",)),
    ("SG9", "le calibrage par le juge seul n'arrête plus", JV_,
     "    if texte_ref != ligne_juge:", "    if False:", ("G9",)),
]


def _charger(chemin, nom):
    """Charge un fichier Python comme module, sous un nom donné.

    ① RÔLE — Importer une épreuve voisine (R-708 : la réutiliser, jamais la recopier).
    ② CONTEXTE D'APPEL — G4, G9.
    ③ ENTRÉE — `chemin` : le fichier · `nom` : le nom du module.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe.
    ⑤ SORTIE — UNE valeur : le module chargé.
      [rend: 1]
    ⑥ TRAITEMENT — `importlib`, sys.argv neutralisé le temps du chargement (certaines épreuves lisent sys.argv en tête).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les épreuves importées sont des fichiers de tests/, hors de sys.path.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le haut du fichier chargé.
    ⑪ TERMINAISON — Rend la main, ou lève ce que lève le fichier.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, sys.argv[:1]
    try:
        spec.loader.exec_module(m)
    finally:
        sys.argv = argv
    return m


def calendrier(n, debut="2030-01-01"):
    """Rend n dates de séance fictives, une par jour civil.

    ① RÔLE — Un calendrier où les rangs se comptent à la main. ② CONTEXTE D'APPEL — G1, G2. ③ ENTRÉE — `n` ; `debut`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE liste de dates AAAA-MM-JJ. [rend: 1] ⑥ TRAITEMENT — jours successifs.
    ⑦ UNITÉ — Dates. ⑧ POURQUOI — Aucun cours réel n'est nécessaire à la coupure, qui range par rang. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    import datetime
    d0 = datetime.date.fromisoformat(debut)
    return [(d0 + datetime.timedelta(days=i)).isoformat() for i in range(n)]


def g1(racine, travail):
    """G1 — E3-S6 : la bande de `coupure_70_30` vaut le plus grand de 21 et de l'horizon ; un signal de la bande ne compte
    d'aucun côté.

    ① RÔLE — Prouver la largeur de la bande (A-305 ②, R-505 v2 étape 3 ⑥) et son effet, attendus écrits à la main.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — programmes/ sur sys.path.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — Calendrier de 200 séances, frontière au rang 140 : ① horizons 5, 21, 30, 45 → bandes 21, 21, 30, 45
      (`coupure_70_30` et `fin_de_la_partie_de_reglage`, qui la DEMANDE à la coupure) ; ② dernière séance des 70 % à
      l'horizon 30 : rang 140 − 30 − 1 = 109 ; à l'horizon 5 : 140 − 21 − 1 = 118 ; ③ un signal au rang 110, horizon 30 :
      dans la bande (ni 70 %, ni 30 %) ; le même à l'horizon 5 : dans les 70 %.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Le plan (E3-S6) laissait NON VÉRIFIÉ que la bande vaut max(21, horizon) et non 21 seul.
    ⑨ CE QUI CLOCHE — Calendrier fictif sans trou : la vente d'une séance sans cours est le sujet d'une autre épreuve
      (EPREUVES_DE_LA_COUPURE_A_LA_FRONTIERE, E2).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_JUGEMENT as J
    cal = calendrier(200)
    fr = cal[140]
    bandes = {h: J.coupure_70_30([], cal, horizon=h, frontiere=fr)["embargo_seances"] for h in (5, 21, 30, 45)}
    fins = {h: J.fin_de_la_partie_de_reglage(cal, h, fr) for h in (5, 30)}
    o = {"date_signal": cal[110], "date_entree": cal[111], "date_sortie": cal[112], "net": 1.0, "motif": "TP"}
    c30 = J.coupure_70_30([o], cal, horizon=30, frontiere=fr)
    c5 = J.coupure_70_30([o], cal, horizon=5, frontiere=fr)
    ok = (bandes == {5: 21, 21: 21, 30: 30, 45: 45} and fins == {5: (cal[118], 21), 30: (cal[109], 30)}
          and (c30["n_70"], c30["n_30"], c30["n_ecartes"]) == (0, 0, 1)
          and (c5["n_70"], c5["n_30"], c5["n_ecartes"]) == (1, 0, 0))
    return ok, "bandes %s · fins %s · signal rang 110 : h30 (70, 30, bande) = %s · h5 = %s" % (
        bandes, fins, (c30["n_70"], c30["n_30"], c30["n_ecartes"]), (c5["n_70"], c5["n_30"], c5["n_ecartes"]))


def g2(racine, travail):
    """G2 — E3-PURGE-SANS-DELAI : version « sans délai », purge des opérations encore ouvertes à la bande, puis 21
    séances d'embargo (`coupure_70_30`, `purgee_sans_delai`).

    ① RÔLE — Prouver A-1106 (application d'A-305 ②) sur un cas écrit à la main.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — programmes/ sur sys.path.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — Calendrier de 200 séances, frontière au rang 140, bande de 21 : début de bande au rang 119. Cinq
      opérations : a refermée au rang 118 (gardée) · b vendue au rang 119, le jour où la bande commence (purgée) · c
      ouverte du rang 12 au rang 160, 148 séances (purgée : quelle que soit sa durée) · d sans date de sortie, motif
      FIN_DES_DONNEES (purgée) · e signal au rang 150 (dans les 30 %). Attendu : 70 % = 1, purgées = 3, 30 % = 1,
      embargo 21 ; `purgee_sans_delai` : rang 119 → oui, rang 118 → non, sans sortie → oui.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — R-505 v2, étape 3 ⑥ : « on RETIRE des 70 % toute opération encore ouverte à la frontière, quelle que
      soit sa durée, puis on laisse vide une bande de 21 séances ».
    ⑨ CE QUI CLOCHE — Le code purge dès le début de la bande, pas seulement à la frontière (⑨ ① de `purgee_sans_delai`) :
      c'est le côté strict, et b le fixe.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_JUGEMENT as J
    import COMMUN
    cal = calendrier(200)
    fr, aucune = cal[140], COMMUN.HORIZON_AUCUNE
    ops = [{"date_signal": cal[10], "date_sortie": cal[118], "net": 1.0, "motif": "TP"},
           {"date_signal": cal[11], "date_sortie": cal[119], "net": 1.0, "motif": "TP"},
           {"date_signal": cal[12], "date_sortie": cal[160], "net": 1.0, "motif": "TP"},
           {"date_signal": cal[13], "net": 1.0, "motif": COMMUN.MOTIF_FIN_DES_DONNEES},
           {"date_signal": cal[150], "date_sortie": cal[155], "net": 1.0, "motif": "TP"}]
    c = J.coupure_70_30(ops, cal, horizon=aucune, frontiere=fr)
    p = (J.purgee_sans_delai({"date_sortie": cal[119]}, cal[119]), J.purgee_sans_delai({"date_sortie": cal[118]}, cal[119]),
         J.purgee_sans_delai({}, cal[119]))
    vu = (c.get("n_70"), c.get("n_purgees"), c.get("n_30"), c.get("embargo_seances"))
    return vu == (1, 3, 1, 21) and p == (True, False, True), "(70 %%, purgées, 30 %%, embargo) = %s · purgee_sans_delai " \
        "(119, 118, sans sortie) = %s" % (vu, p)


def g3(racine, travail):
    """G3 — E3-S5 : recul calculé = délai chiffré le plus long + 1 ; positions « sans délai » ouvertes à la fin marquées
    NON TERMINÉES (`recul_maximum`, `fin_utilisable`, `MODULE_POSITIONS.vendre`, `est_non_terminee`).

    ① RÔLE — Prouver A-1100 par des attendus écrits à la main.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — programmes/ sur sys.path.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — ① `recul_maximum` : 25 → 26, 20 → 21, 3 → 4, 0 → 1 · ② `fin_utilisable` sur dix séances d'une valeur
      (du 01 au 10) : délai 3 → fin le 06 (quatre séances après elle : achat + 3) ; délai 0 → fin le 09 · ③ une série
      plate de 28 séances, achat au rang 3, objectif et stop à 3 % jamais touchés : horizon « aucune » → motif
      FIN_DES_DONNEES, et `est_non_terminee` dit oui ; horizon 5 → motif HORIZON, et elle dit non.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Le constat de la grille (« le recul CALCULÉ n'est programmé par aucun lot ») est périmé depuis le
      27-11-2026 (plan, E3-S5) : cette épreuve le prouve.
    ⑨ CE QUI CLOCHE — `main` de JOUER emploie bien `recul_maximum(h_max)` et `fin_utilisable(…, h_max)` (lu dans le
      code) ; l'appel par `main` est rejoué par G4 (A4 de l'épreuve de la partie de réglage : « délai chiffré le plus
      long 30 + 1 »), le sabotage SG3 ne vise que G3.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import JOUER_LES_VERSIONS as JV
    import MODULE_POSITIONS as MP
    import MODULE_JUGEMENT as J
    import COMMUN
    reculs = [JV.recul_maximum(h) for h in (25, 20, 3, 0)]
    ds = ["2030-01-%02d" % i for i in range(1, 11)]
    fins = (JV.fin_utilisable({"A": ds}, ds[0], ds[9], 3)[0], JV.fin_utilisable({"A": ds}, ds[0], ds[9], 0)[0])
    cal = ["2030-02-%02d" % i for i in range(1, 29)]
    serie = [{"date": d, "open": 100.0, "high": 100.0, "low": 100.0, "close": 100.0, "volume": 0} for d in cal]
    va = MP.vendre(serie, 3, {"tp": 0.03, "sl": 0.03, "horizon": COMMUN.HORIZON_AUCUNE}, "vendre", seances=cal)
    vh = MP.vendre(serie, 3, {"tp": 0.03, "sl": 0.03, "horizon": 5}, "vendre", seances=cal)
    nt = (J.est_non_terminee(va), J.est_non_terminee(vh))
    ok = reculs == [26, 21, 4, 1] and fins == ("2030-01-06", "2030-01-09") and va["motif"] == \
        COMMUN.MOTIF_FIN_DES_DONNEES and nt == (True, False)
    return ok, "reculs %s · fins %s · motifs (%s, %s) · non terminées %s" % (reculs, fins, va["motif"], vh["motif"], nt)


def g4(racine, travail):
    """G4 — E3-VERSIONS-SUR-70 : le vrai JOUER joue toutes les versions sur les 70 % moins la bande (`partie_de_reglage`).

    ① RÔLE — Rejouer les cas A0 à B2 de l'épreuve de la partie de réglage, sans son cas C.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` : la copie ou la racine saboteuse · `travail` : un dossier vide.
    ④ CONDITIONS D'ENTRÉE — Celles de `cas_a_et_b` (en-tête de l'épreuve importée).
    ⑤ SORTIE — DEUX valeurs : vrai si tous les cas A et B tiennent, le détail (les cas tombés, ou leur nombre).
      [rend: 2]
    ⑥ TRAITEMENT — Charger l'épreuve de tests/ (R-708) ; appeler `cas_a_et_b(racine, travail)`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le cas C de cette épreuve lit la fiche d'IND-001-RETEST au registre : interdit au lot G. A1 (code 0
      sur trois versions), A2 (rien lu après la limite), A3 et A5 (chaque version a sa ligne, fin ≤ limite), A7
      (`partie_de_reglage` refuse une opération des 30 %) : « toutes les versions déclarées, sur les 70 % ».
    ⑨ CE QUI CLOCHE — Trois versions de la combinatoire réelle, pas les 2 695 ; le maître (2024-2026), pas les 20 ans
      (K13 de l'épreuve des cours de la moulinette le fait sur la fiche d'essai ; non rejoué ici).
    ⑩ EFFET — Écrit sous `travail` ; modifie sys.path et, le temps des cas, le module du juge.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    m = _charger(os.path.join(racine, "tests", PARTIE), "epreuve_partie_de_reglage")
    os.makedirs(travail, exist_ok=True)
    r = m.cas_a_et_b(racine, travail)
    tombes = [n.split(" ")[0] for n, ok, _ in r if not ok]
    return bool(r) and not tombes, ("tombés : %s" % tombes) if tombes else "%d cas A/B verts" % len(r)


def g5(racine, travail):
    """G5 — E5-BAREME : courtage et taxe lus dans le barème (`MODULE_POSITIONS.frais_ordre`), jamais écrits dans le code.

    ① RÔLE — Une vraie ligne chiffrée à la main, puis la propriété du barème piège (E10, E15) de l'épreuve du barème.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — tests/EPREUVES_DU_BAREME_DES_FRAIS_Jeu_29-10-2026.py et pyflakes (son E12) présents.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — ① `frais_ordre(1000, 100.0, "BOUYGUES", "2026-04-30", "achat")` = 100 000 × 0,0015 + 100 000 × 0,004
      = 150 + 400 = 550 € (lignes REEL du barème : courtage au-delà de 3 000 €, taxe 0,4 % depuis le 01-04-2025) · ②
      l'épreuve du barème en Z0, dans un processus neuf : code 0 et « 0 rouges ».
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Le plan demandait « un contrôle par programme (pas un grep à la main) qui rougit si un taux du barème
      est écrit en dur dans le code du juge » : c'est E10 de l'épreuve du barème (chaque chemin qui chiffre un trade doit
      suivre un barème PIÈGE ; un taux en dur ne le suit pas) — SG5 le montre.
    ⑨ CE QUI CLOCHE — ① 550 € recopie deux taux du barème dans l'épreuve : si le barème change, ce cas rougit (voulu :
      un oracle à la main). ② Le verdict du ② est celui de l'autre épreuve.
    ⑩ EFFET — Lance un processus.
    ⑪ TERMINAISON — Rend la main ; le processus est borné à 300 s.
      [sort: non]
    """
    import MODULE_POSITIONS as MP
    f = MP.frais_ordre(1000, 100.0, "BOUYGUES", "2026-04-30", "achat")
    p = subprocess.run([sys.executable, "-B", os.path.join(racine, "tests", BAREME), racine], capture_output=True,
                       text=True, timeout=300, cwd=racine)
    z0 = [l for l in p.stdout.splitlines() if l.startswith("== Z0")]
    ok = abs(f - 550.0) < 1e-9 and p.returncode == 0 and z0 and " 0 rouges" in z0[0]
    return ok, "frais_ordre Bouygues = %s · épreuve du barème : code %d · %s" % (
        f, p.returncode, z0[0] if z0 else (p.stdout + p.stderr)[-300:])


def g6(racine, travail):
    """G6 — E2-AUCUNE-EPOQUE-PERDANTE : `controle_des_types_de_marche` bloque un type perdant à coup sûr.

    ① RÔLE — Prouver A-1096 sur les quatre types regroupés.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — programmes/ sur sys.path.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — 400 séances fictives : les 200 premières HAUSSE_CALME, les autres BAISSE_AGITEE ; 30 opérations sans
      chevauchement (achat tous les 6 jours, sortie 3 jours après), toutes dans HAUSSE_CALME : ① pertes de 100 à 140 €
      → BLOQUE (« perdant à coup sûr ») · ② une sur deux gagne 150 € → PASSE · seuil 0,05.
    ⑦ UNITÉ — Euros ; probabilité.
    ⑧ POURQUOI — Le constat de la grille attendait « la livraison de M1P-4 » : la fonction est sur la branche, appelée
      par `_epoques_calculees`, elle-même appelée par `grille_de_validation` (lu dans MODULE_JUGEMENT).
    ⑨ CE QUI CLOCHE — Voir ⑨ ③ de l'en-tête (l'appel par la porte n'est pas rejoué ici).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_JUGEMENT as J
    cal = calendrier(400)
    types = {d: ("HAUSSE_CALME" if i < 200 else "BAISSE_AGITEE") for i, d in enumerate(cal)}
    ops = [{"date_signal": cal[i * 6], "date_entree": cal[i * 6 + 1], "date_sortie": cal[i * 6 + 4],
            "net": -100.0 - (i % 5) * 10, "valeur": "X"} for i in range(30)]
    perd = J.controle_des_types_de_marche(ops, types, 0.05)
    mixte = J.controle_des_types_de_marche([dict(o, net=150.0 if k % 2 else -100.0) for k, o in enumerate(ops)],
                                           types, 0.05)
    ok = perd["etat"] == "BLOQUE" and "HAUSSE_CALME perdant à coup sûr" in perd["raison"] and mixte["etat"] == "PASSE"
    return ok, "pertes : %s (%s) · mixte : %s" % (perd["etat"], perd["raison"][:80], mixte["etat"])


def g7(racine, travail):
    """G7 — E1-ACTIONS-PRESENTES : un achat n'a lieu que si la valeur est dans le CAC 40 le jour de l'achat
    (`achat_admis`, `dans_l_indice`), sur de VRAIES lignes (R-732).

    ① RÔLE — Prouver I-8 (version 1 ①) par les entrées réelles de trois valeurs dans l'indice.
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv et le référentiel des valeurs.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire le maître par la lecture unique du juge (`lire_par_le_lecteur`) : elle demande la composition ·
      ② pour BUREAU_VERITAS (entrée 2024-12-23), EIFFAGE (2025-12-22), EURONEXT (2025-09-22) — dates écrites à la main,
      relevées le 03-12-2026 sur le maître — : la séance d'avant l'entrée est refusée, le jour d'entrée admis ·
      ③ `jouer_une_entree` rend None la veille et une opération le jour d'entrée (objectif +4 %, stop −2,5 %, 20).
    ⑦ UNITÉ — Dates.
    ⑧ POURQUOI — La fonction proposée par le plan (`garde_composition`) garde la DÉCISION d'univers ; la règle « seules
      les valeurs présentes ce jour-là » vit dans `achat_admis` (« la seule règle qui dit si un achat est permis »),
      appelée par `jouer_une_entree` à chaque entrée et par l'étalon de hasard.
    ⑨ CE QUI CLOCHE — Le maître ne porte que 2024 et après : aucune SORTIE de l'indice n'y figure ; la sortie est la même
      règle (`dans_l_indice`, borne de fin), éprouvée ici par le cas fabriqué de SG7 seulement.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import JUGE_DES_STRATEGIES as J
    import MODULE_POSITIONS as MP
    mn = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, lec = J.lire_par_le_lecteur(racine, "donnees/cours_maitre.csv", mn)
    vus, ok = [], lec.get("composition") is True
    for v, entree in (("BUREAU_VERITAS", "2024-12-23"), ("EIFFAGE", "2025-12-22"), ("EURONEXT", "2025-09-22")):
        s = cours[v]
        j = next(i for i, b in enumerate(s) if b["date"] == entree)
        a_veille, a_jour = J.achat_admis(v, s, j - 1, lec), J.achat_admis(v, s, j, lec)
        o_veille = J.jouer_une_entree(v, s, j - 1, 0.04, 0.025, 20, MP, lec)
        o_jour = J.jouer_une_entree(v, s, j, 0.04, 0.025, 20, MP, lec)
        ok = ok and not a_veille and a_jour and o_veille is None and o_jour is not None
        vus.append("%s %s/%s : %s/%s · op %s/%s" % (v, s[j - 1]["date"], entree, a_veille, a_jour,
                                                    o_veille is not None, o_jour is not None))
    hors = J.dans_l_indice([("2020-01-02", "2020-06-30")], "2020-07-01")
    ok = ok and not hors and J.dans_l_indice([("2020-01-02", "2020-06-30")], "2020-06-30")
    return ok, "composition %s · %s · sortie 2020-06-30, achat le 07-01 : %s" % (lec.get("composition"), " · ".join(vus),
                                                                                 hors)


def g8(racine, travail):
    """G8 — E1-REGISTRE-ESSAIS : les essais jugés se comptent au registre des essais, et pas selon l'ordre des versions
    d'un même envoi (`strategies_deja_jugees`).

    ① RÔLE — Prouver la lecture du registre par k (A-226, A-1082) et la réparation de « 5a » (A-1203, A-1204).
    ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — `racine` ; `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — programmes/ sur sys.path.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — Un registre FABRIQUÉ (entrées passées à `entrees=`, aucun git) : P1/R1 un jugement RÉFUTÉE d'une
      autre stratégie, le 01-12 · P2/R2 le jugement d'une SŒUR sous le reçu en cours P2, le 02-12 · P3/R3 un NON JUGEABLE
      · P4/R4 un jugement postérieur à l'instant du jugement. Instant : 2026-12-03T12:00+01:00. Attendu : sous le reçu
      P2, 1 (R1 seul) ; sans reçu, 2 (R1, R2) ; le registre lu dans l'ordre inverse donne les mêmes comptes.
    ⑦ UNITÉ — Des jugements.
    ⑧ POURQUOI — Avant fusion3, la version jugée en premier devenait une « autre stratégie » pour la suivante : k = 2
      puis 3 pour le même envoi (A-1203, « 5a, k dépend de l'ordre »).
    ⑨ CE QUI CLOCHE — Voir ⑨ ④ de l'en-tête.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as K

    def res(verdict):
        return {"verdict": verdict, "motif": "", "premier_controle_bloquant": ""}
    e = {"P1": {"nature": "PREENREGISTREMENT", "fiche_id": "AUTRE-STRATEGIE"},
         "R1": {"nature": "RESULTAT", "preenregistrement": "P1", "horodatage_paris": "2026-12-01T10:00:00+01:00",
                "resultat": res("RÉFUTÉE")},
         "P2": {"nature": "PREENREGISTREMENT", "fiche_id": "MERE-E01-0001"},
         "R2": {"nature": "RESULTAT", "preenregistrement": "P2", "horodatage_paris": "2026-12-02T10:00:00+01:00",
                "resultat": res("NON TRANCHÉE")},
         "P3": {"nature": "PREENREGISTREMENT", "fiche_id": "TROISIEME"},
         "R3": {"nature": "RESULTAT", "preenregistrement": "P3", "horodatage_paris": "2026-12-02T11:00:00+01:00",
                "resultat": res("NON JUGEABLE")},
         "P4": {"nature": "PREENREGISTREMENT", "fiche_id": "PLUS-TARD"},
         "R4": {"nature": "RESULTAT", "preenregistrement": "P4", "horodatage_paris": "2026-12-04T10:00:00+01:00",
                "resultat": res("RÉFUTÉE")}}
    inverse = dict(reversed(list(e.items())))
    avant = "2026-12-03T12:00:00+01:00"
    vu = (K.strategies_deja_jugees(racine, avant, e, meme_envoi="P2")[0],
          K.strategies_deja_jugees(racine, avant, inverse, meme_envoi="P2")[0],
          K.strategies_deja_jugees(racine, avant, e)[0], K.strategies_deja_jugees(racine, avant, inverse)[0])
    return vu == (1, 1, 2, 2), "(même reçu, même reçu ordre inverse, sans reçu, sans reçu ordre inverse) = %s" % (vu,)


def g9(racine, travail):
    """G9 — E3-MEMES-CALCULS : la moulinette calcule comme le juge ; un écart avec le juge seul l'arrête
    (`calibrer_par_le_juge`).

    ① RÔLE — Prouver le garde-fou R-708 de JOUER : sa ligne de la fiche doit être celle du juge seul.
    ② CONTEXTE D'APPEL — `interne`, APRÈS G4 (qui prouve l'accord dans le cas honnête : A1 code 0).
    ③ ENTRÉE — `racine` ; `travail` : un dossier vide.
    ④ CONDITIONS D'ENTRÉE — Celles de G4.
    ⑤ SORTIE — DEUX valeurs : vrai/faux, le détail.
      [rend: 2]
    ⑥ TRAITEMENT — ① la combinatoire de trois versions de G4 (fabriquée de la même façon, sur les mêmes vraies lignes) ·
      ② `resumer` du juge, VU PAR JOUER dans ce processus, remplacé par un résumé qui ajoute 1 € au gain (le juge seul,
      lancé en sous-processus par `calibrer_par_le_juge`, reste honnête) · ③ JOUER `main` · ④ exiger : code 1, « ne
      rendent pas la même chose pour la fiche », aucun fichier de résultats · ⑤ tout rétablir.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — R-505 v2, étape 3 : « avec les MÊMES calculs que le juge (R-708) ». JOUER joue chaque version par
      `jouer` et `resumer` du juge (lu dans le code, `jouer_une`) ; ce cas prouve que la divergence est ARRÊTÉE.
    ⑨ CE QUI CLOCHE — Voir ⑨ ⑤ de l'en-tête.
    ⑩ EFFET — Écrit sous `travail` ; modifie sys.argv et `resumer` du module du juge le temps du cas.
    ⑪ TERMINAISON — Rend la main ; JOUER lance le juge seul (sans délai propre ; le processus parent est borné).
      [sort: non]
    """
    import JUGE_DES_STRATEGIES as J
    m = _charger(os.path.join(racine, "tests", PARTIE), "epreuve_partie_de_reglage_g9")
    os.makedirs(travail, exist_ok=True)
    col, toutes = m.lire(os.path.join(racine, m.COMBINATOIRE))
    lignes = [dict(l) for l in toutes if l["id_version"] in m.TROIS]
    for l in lignes:
        l["versions_dans_l_essai"] = "3"
        l["version_de_la_fiche"] = "OUI" if l["id_version"] == m.TROIS[0] else ""
    comb = os.path.join(travail, "COMBINATOIRE_%s_%s.csv" % (m.SID, m.ESSAI))
    with open(comb, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=col)
        w.writeheader()
        w.writerows(lignes)
    out = os.path.join(travail, "RESULTATS_G9.csv")
    JV = _charger(os.path.join(racine, "programmes", JV_), "jouer_g9")
    vrai_resumer, argv = J.resumer, sys.argv
    J.resumer = lambda ops, *a, **k: dict(vrai_resumer(ops, *a, **k), net=vrai_resumer(ops, *a, **k)["net"] + 1.0)
    sys.argv, tampon, code = [JV_, racine, comb, out], io.StringIO(), None
    try:
        with contextlib.redirect_stdout(tampon):
            code = JV.main()
    except Exception as ex:
        tampon.write("\nEXCEPTION %s: %s" % (type(ex).__name__, ex))
    finally:
        J.resumer, sys.argv = vrai_resumer, argv
    s = tampon.getvalue()
    ecrit = os.path.exists(out) or os.path.exists(out + ".en_cours")
    ok = code == 1 and "ne rendent pas la même chose pour la fiche" in s and not ecrit
    return ok, "code %s · arrêt vu %s · fichier écrit %s · %s" % (
        code, "ne rendent pas la même chose" in s, ecrit, [l for l in s.splitlines() if "ARR" in l][:1])


CAS = (("G1", g1), ("G2", g2), ("G3", g3), ("G4", g4), ("G5", g5), ("G6", g6), ("G7", g7), ("G8", g8), ("G9", g9))


def interne(racine, travail, noms):
    """Joue les cas nommés dans ce processus et les écrit en JSON sur la sortie.

    ① RÔLE — Isoler une racine (vraie ou saboteuse) dans un processus neuf. ② CONTEXTE D'APPEL — `main`, par
    sous-processus. ③ ENTRÉE — `racine`, `travail`, `noms` (liste de cas). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune
    valeur ; une ligne « @@RESULTATS@@ » sur la sortie. [rend: rien] ⑥ TRAITEMENT — programmes/ de la racine en tête de
    sys.path, chaque cas sous try (une exception rend le cas faux, nommée). ⑦ UNITÉ — —. ⑧ POURQUOI — les modules d'une
    racine saboteuse ne se mêlent jamais à ceux de la vraie. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    r = []
    for nom, f in CAS:
        if nom not in noms:
            continue
        try:
            ok, detail = f(racine, os.path.join(travail, nom))
        except Exception as e:
            ok, detail = False, "EXCEPTION %s: %s" % (type(e).__name__, e)
        r.append((nom, bool(ok), str(detail)))
    print("@@RESULTATS@@" + json.dumps(r, ensure_ascii=False))


def jouer_les_cas(racine, travail, noms):
    """Lance `interne` dans un processus neuf ; rend la liste (nom, vrai/faux, détail).

    ① RÔLE — Un processus par racine. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine`, `travail`, `noms`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE liste. [rend: 1] ⑥ TRAITEMENT — sous-processus borné ; une sortie
    illisible rend un cas faux. ⑦ UNITÉ — secondes (délai). ⑧ POURQUOI — voir `interne`. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lance un processus. ⑪ TERMINAISON — rend la main (délai 300 s). [sort: non]
    """
    os.makedirs(travail, exist_ok=True)
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--interne", racine, travail, ",".join(noms)],
                       capture_output=True, text=True, timeout=300)
    for l in p.stdout.splitlines():
        if l.startswith("@@RESULTATS@@"):
            return [tuple(x) for x in json.loads(l[len("@@RESULTATS@@"):])]
    return [("sortie illisible", False, (p.stdout + p.stderr)[-400:])]


def main(argv):
    """Verdict.

    ① RÔLE — Cas vrais, puis sabotages. ② CONTEXTE D'APPEL — le bas du fichier. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — une copie sans .git. ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (⑤ de l'en-tête). [rend: 1]
    ⑥ TRAITEMENT — ① cas G1 à G9 · ② si tous verts et sans --sans-sabotages : chaque sabotage, sur une racine de liens
    durs dont seul le programme visé est un vrai fichier faussé, rejoue ses cas visés ; au moins un doit tomber.
    ⑦ UNITÉ — —. ⑧ POURQUOI — instructions §7. ⑨ CE QUI CLOCHE — un sabotage ne rejoue que ses cas visés (durée).
    ⑩ EFFET — dossier temporaire, effacé. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    if argv[1:2] == ["--interne"]:
        interne(argv[2], argv[3], argv[4].split(","))
        return 0
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS ; lot M1FUS12, A-1160) : le prouveur des lignes BRANCHÉES joue CE CAS
        # SEUL, dans ce processus, sur la racine donnée : 0 vert · 1 rouge (une exception du cas est un rouge) · 2 le
        # cas n'a pas pu se jouer (cas inconnu, arguments).
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        travail = tempfile.mkdtemp(prefix="lot_g_un_cas_")
        try:
            os.chdir(argv[3])
            sys.path.insert(0, os.path.join(argv[3], "programmes"))
            try:
                ok, detail = dict(CAS)[argv[2]](argv[3], os.path.join(travail, argv[2]))
            except Exception as e:
                ok, detail = False, "EXCEPTION %s: %s" % (type(e).__name__, e)
            print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], str(detail)[:300]))
            return 0 if ok else 1
        finally:
            shutil.rmtree(travail, ignore_errors=True)
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    if os.path.lexists(os.path.join(source, ".git")):
        print("❌ IMPOSSIBLE — %s porte .git : l'épreuve ne tourne que sur une copie" % source)
        return 2
    for nom, quoi, cible, avant, apres, vises in SABOTAGES:
        n = open(os.path.join(source, "programmes", cible), encoding="utf-8").read().count(avant)
        if n != 1:
            print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, cible))
            return 2
    base = "/dev/shm" if os.path.isdir("/dev/shm") else None
    travail = tempfile.mkdtemp(prefix="lot_g_", dir=base)
    rouge = False
    try:
        for nom, ok, detail in jouer_les_cas(source, os.path.join(travail, "vrai"), [c for c, _ in CAS]):
            rouge |= not ok
            print("%s %s : %s" % ("✅" if ok else "❌", nom, detail[:300]))
        if rouge or "--sans-sabotages" in opts:
            return 1 if rouge else 0
        for nom, quoi, cible, avant, apres, vises in SABOTAGES:
            sab = os.path.join(travail, "racine_" + nom)

            def lier(a, b):
                try:
                    os.link(a, b)
                except OSError:
                    shutil.copy2(a, b)
            shutil.copytree(source, sab, symlinks=True, copy_function=lier)
            f = os.path.join(sab, "programmes", cible)
            texte = open(f, encoding="utf-8").read()
            os.remove(f)
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            vus = jouer_les_cas(sab, os.path.join(travail, nom), list(vises))
            tombes = [n for n, ok, _ in vus if not ok]
            rouge |= not tombes
            print("%s %s %s (%s) → %s" % ("✅" if tombes else "❌", nom, quoi, cible,
                                          "tombe(nt) : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
            for n, ok, d in vus:               # ce qui a fait tomber le cas : le relecteur juge si c'est la bonne raison
                if not ok:
                    print("      %s : %s" % (n, d[:220]))
            shutil.rmtree(sab, ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
