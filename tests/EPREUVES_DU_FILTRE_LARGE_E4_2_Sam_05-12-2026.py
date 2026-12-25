#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU FILTRE LARGE D'E4-2 — Sam 05-12-2026 (Paris), lot E4-2 (essai-e42). SIMULATION UNIQUEMENT.

LE SENS EN TÊTE — La ligne E4-2 de la grille R-505 v2 (« gain net et pas de justesse : p70 < 1/N, et meilleur que le
jour au hasard avec un filtre LARGE ») se branche AU TRI : JOUER_LES_VERSIONS écrit deux PROBABILITÉS par version
(p70 et p_hasard_70), TRIER_LES_VARIANTES les compare à 1/N et à la largeur lue aux seuils en attente (A-1301,
décision de Jean-Luc du 05-12-2026 vers 01h05 ; A-1305, sept conditions du superviseur R-759). Ces épreuves vérifient
les dix propriétés exigées par le superviseur (E1 à E10, /home/claude/PLAN_R505/preuves/SUPERVISEUR_E4_2.md, §5) ;
chaque propriété est SABOTÉE sur une copie (le programme fausse une copie du code et exige que l'épreuve rougisse) :
une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.

USAGE : python3 -B tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py <racine> [--sans-sabotage]
        python3 -B tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py <racine> --ecrire-le-temoin <fichier.json>
  --ecrire-le-temoin : écrit les sorties de `controle_2` sur le jeu figé (E1) ; s'emploie UNE fois, sur le code
  d'AVANT la scission (681c0ba42), pour figer le témoin que E1 confronte.
CODE : 0 si tout est vert et chaque sabotage rougit ; 1 sinon ; 2 si l'épreuve n'a pas pu tourner (R-734).

① RÔLE — Éprouver la scission de `controle_2`, la mécanique unique du tirage, le branchement dans JOUER et TRIER, la
  ligne de seuil, la liste des fichiers du juge, le banc (« aucun », forte dérive) et le programme de la règle ; et
  (P1 à P6, lot essai-largeur du 05-12-2026, superviseur R-759 du 05-12-2026 à 03h58, §3) l'écrivain de la largeur
  d'ESSAI `poser_une_largeur_d_essai` (refus par liens, dépôt commun, ligne ; valeur hors des candidates), le contrôle
  `largeur_d_essai_presente` et l'absence de tout appel de l'écrivain dans programmes/ (analyse ast) ; et (lot C9a, 05-12-2026 ;
  RELU de Cowork 949295b93, superviseur R-759 SUPERVISEUR_C9.md) : E2d-E2f le nombre de tirages (C9-22), E3c-E3d la borne
  frontière/embargo de la période des tirages (C9-24), M1 la règle d'achat de la mécanique du tirage avec une lecture de
  composition (C9-23, mécanique aussi employée par le juge pour les 30 %), P7 les cas A, C, D, H de l'attaque de Cowork
  et la déclaration jetable (C9-20), P8 la garde de TRIER (largeur d'essai hors racine jetable), P9
  `largeur_pour_une_epreuve` (SC-1), E11 un essai qui ne rejoue pas les versions d'un autre essai de l'idée (C9-21,
  option 2 d'A-1309). Toutes ces épreuves partent de l'état « EN ATTENTE » qu'elles ÉCRIVENT dans leur copie
  (`_poser_la_valeur`) : elles restent justes après `--fixer-la-largeur` (SC-1).
② CONTEXTE D'APPEL — À la main (local, < 2 min) ; sur GitHub par tests/LANCEMENT_DES_EPREUVES.json.
③ ENTRÉE — La racine d'un dépôt ou d'une copie ; les options.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/, donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv,
  tests/temoins/TEMOIN_CONTROLE_2_AVANT_LA_SCISSION_E4_2.json ; numpy (banc).
⑤ SORTIE — Le code ; à l'écran une ligne par épreuve et par sabotage, un verdict.
  [rend: 1]
⑥ TRAITEMENT — ① les épreuves E1 à E10 sur des jeux fabriqués · ② chaque sabotage sur une copie temporaire de
  programmes/ (et des seuils), dans un sous-processus, qui doit rougir.
⑦ UNITÉ — Gains en EUROS ; p et barres des probabilités.
⑧ POURQUOI — R-731 (boucle d'épreuves), R-732 (un cas réel : E4 rejoue le refus RÉEL du regard unique mesuré par le
  superviseur, M0), R-734 (un contrôle qui n'a pas pu tourner ne rend jamais 0).
⑨ CE QUI CLOCHE — ① E2 et E3 éprouvent `condition_e4_2_70` sur un monde fabriqué, pas JOUER entier sur les 20 ans
  (long : GitHub, RG et lots). ①bis M1 éprouve la mécanique du tirage avec UNE lecture fabriquée (« composition »,
  « passages ») : la lecture réelle du lecteur unique porte d'autres clés, non lues par `achat_admis`. ② E8 joue deux idées réduites du banc (monde de 600 séances) : il éprouve la colonne
  « aucun » et la forte dérive sur un petit monde, pas la valeur de la dérive retenue.
⑩ EFFET — Écrit et efface des dossiers temporaires.
⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné à 300 s.
  [sort: oui]
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

ECHECS = []
# Le témoin d'E1 a été REFIGÉ le 13-12-2026 (A-1471) : le motif décalé change le tirage, donc les sorties de
# `controle_2` (voulu : ⑨ de `cas_du_controle_2`, « si l'étalon changeait, le témoin le dirait aussi »). L'ancien témoin
# (figé avant la scission E4-2 du 05-12-2026) est gardé dans archives/ sous un nom qui dit pourquoi il est tombé.
TEMOIN_E1 = os.path.join("tests", "temoins", "TEMOIN_CONTROLE_2_MOTIF_DECALE_A1471_13-12-2026.json")


def ok(nom, cond, detail=""):
    """Note une épreuve. ①affiche ②épreuves ③nom, condition, détail ④— ⑤aucune ⑥ajoute aux échecs si faux ⑦—
    ⑧trace ⑨— ⑩écrit à l'écran ⑪rend la main. [rend: 0] [sort: non]"""
    print(("VERT  " if cond else "ROUGE ") + nom + ((" — " + str(detail)) if detail else ""))
    if not cond:
        ECHECS.append(nom)


def _modules(racine):
    """Importe les modules de la racine. ①importer ②épreuves ③racine ④programmes/ ⑤un dictionnaire ⑥sys.path
    ⑦— ⑧les sabotages travaillent sur une copie ⑨— ⑩modifie sys.path ⑪rend. [rend: 1] [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    import MODULE_CONTROLE_2_DU_HASARD as C
    return {"J": J, "QJ": QJ, "C": C}


def jeu_fabrique(QJ):
    """Deux valeurs, 60 séances ; types par blocs de 10 ; gain d'un achat = +1000 en HAUSSE_CALME, −1000 ailleurs ; la
    dernière séance de chaque valeur ne se termine pas (None, A-1128). ①fabriquer ②cas_du_controle_2, E10 ③QJ ④— ⑤cinq
    valeurs ⑥— ⑦euros ⑧vérité connue ⑨— ⑩— ⑪rend. [rend: 5] [sort: non]"""
    import datetime
    d0 = datetime.date(2024, 1, 1)
    dates = [(d0 + datetime.timedelta(days=i)).isoformat() for i in range(60)]
    ordre = ["HAUSSE_CALME", "BAISSE_AGITEE", "BAISSE_CALME", "HAUSSE_AGITEE", "HAUSSE_CALME", "BAISSE_CALME"]
    types = {d: ordre[i // 10] for i, d in enumerate(dates)}
    types[dates[25]] = "INCONNU"
    cours = {v: [{"date": d, "open": 10.0, "high": 10.0, "low": 10.0, "close": 10.0} for d in dates] for v in "AB"}

    def entree(v, j):
        """①achat fictif ②étalon ③v, j ④— ⑤opération ou None ⑥selon le type ⑦euros ⑧vérité connue ⑨— ⑩— ⑪rend.
        [rend: 1] [sort: non]"""
        if j >= len(cours[v]) - 1:
            return None
        d_sig = cours[v][j - 1]["date"]
        base = 1000.0 if types[d_sig] == "HAUSSE_CALME" else -1000.0
        return {"net": base + 7.0 * (j % 5) + (3.0 if v == "B" else 0.0), "motif": "OBJECTIF",
                "date_sortie": cours[v][j]["date"]}

    dec = QJ.Decoupage("jour_meme_fabrique", types, jour_meme=True)
    return cours, dates, entree, dec, types


def cas_du_controle_2(M, racine):
    """Rend le jeu figé d'E1 : une liste (nom, sortie de `controle_2` rendue sérialisable).

    ① RÔLE — Couvrir chaque sortie de `controle_2` (chaque garde, chaque barre) pour comparer avant et après la
      scission en `mesurer_le_hasard` + `juger_la_barre` (condition ① du superviseur R-759 du 05-12-2026).
    ② CONTEXTE D'APPEL — `--ecrire-le-temoin` (une fois, sur le code d'avant) ; l'épreuve E1.
    ③ ENTRÉE — `M` : les modules de `_modules` · `racine`.
    ④ CONDITIONS D'ENTRÉE — Les seuils en attente de la racine portent `tirages_du_hasard_maximum`.
    ⑤ SORTIE — UNE valeur : la liste des couples (nom du cas, dictionnaire de sortie).
      [rend: 1]
    ⑥ TRAITEMENT — jeu fabriqué ; rendus tirés à 20, 50 et 201 tirages ; rendus altérés (clés ôtées, mode faux,
      jour absent, achat non terminé) ; les deux parts, plusieurs barres, k et tables.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une scission « sorties identiques » ne se prouve que sur un jeu qui passe par chaque branche.
    ⑨ CE QUI CLOCHE — Les rendus sont tirés par l'étalon du code éprouvé : si l'étalon changeait, le témoin le dirait
      aussi (c'est voulu : E1 vaut aussi pour la mécanique).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    J, QJ, C = M["J"], M["QJ"], M["C"]
    cours, dates, entree, dec, types = jeu_fabrique(QJ)
    admis = lambda v, j: True  # noqa: E731
    # RECALÉ LE 13-12-2026 (A-1471, motif décalé ; règle des placements de Jean-Luc à 14h24) : chaque opération porte
    # sa sortie RÉELLE (la séance qui suit) et est ISOLÉE (dates 0, 2, 4, 6 et 12, 14 ; avant : 2 à 5 et 12, 13, sans
    # sortie). Sans sortie, le motif lit l'opération ouverte jusqu'à la fin, soude tout en une grappe d'un seul départ,
    # et 83 des 263 cas tombaient sur « trop peu de placements » : le témoin ne couvrait plus les autres gardes
    # (DÉL-D38 en particulier). Isolées, les opérations gardent leurs types et leur gain, et chaque garde est couverte.
    ops = [{"valeur": "A", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": 1000.0} for i in (0, 2, 4, 6)] \
        + [{"valeur": "B", "date_signal": dates[i], "date_sortie": dates[i + 1], "net": -1000.0} for i in (12, 14)]
    gagnant = [dict(o, net=5000.0) for o in ops]
    moyen = [dict(o, net=o["net"] + 9.0) for o in ops]
    plaf = {c: v for c, v in J.table_des_seuils_en_attente(racine).items() if c == "tirages_du_hasard_maximum"}
    table = dict({"seuil_du_hasard": {"valeur": "0,05 ÷ k"}}, **plaf)
    table_petit_plafond = dict(table, tirages_du_hasard_maximum={"valeur": "50"})
    table_sans_plafond = {"seuil_du_hasard": {"valeur": "0,05 ÷ k"}}
    r20 = C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, 20)
    r50 = C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, 50)
    r201 = C.tirer_le_jour_au_hasard(ops, cours, ["A", "B"], entree, admis, None, dec, 201)
    ops_inc = ops + [{"valeur": "A", "date_signal": dates[25], "net": 400.0}]
    r_inc = C.tirer_le_jour_au_hasard(ops_inc, cours, ["A", "B"], entree, admis, None, dec, 50)
    ops_fin = ops + [{"valeur": "A", "date_signal": dates[57], "net": 50.0}]
    r_fin = C.tirer_le_jour_au_hasard(ops_fin, cours, ["A", "B"], entree, admis, None, dec, 50)
    rendus = {"r20": r20, "r50": r50, "r201": r201}
    cas = []

    def ajouter(nom, o, r, part, **kw):
        """①ajouter un cas ②cas_du_controle_2 ③nom, opérations, rendu, part, arguments ④— ⑤aucune ⑥appel ⑦— ⑧—
        ⑨— ⑩remplit `cas` ⑪rend. [rend: 0] [sort: non]"""
        cas.append((nom, _serialisable(C.controle_2(o, r, part, **kw))))

    for nr, r in sorted(rendus.items()):
        for nom_o, o in (("ops", ops), ("gagnant", gagnant), ("moyen", moyen)):
            for k in (1, 3, 10, None):
                ajouter("30 %s %s k=%s" % (nr, nom_o, k), o, r, "30", k=k, table=table)
            ajouter("30 %s %s petit plafond" % (nr, nom_o), o, r, "30", k=10, table=table_petit_plafond)
            ajouter("30 %s %s sans plafond" % (nr, nom_o), o, r, "30", k=10, table=table_sans_plafond)
            ajouter("30 %s %s table None" % (nr, nom_o), o, r, "30", k=10, table=None)
            for L in (None, 0.005, 0.01, 0.05, 0.10, 0.20, 0.30, 0.50, 1.0):
                ajouter("70 %s %s L=%s" % (nr, nom_o, L), o, r, "70", largeur=L, raison_largeur="raison fournie")
                ajouter("70 %s %s L=%s table" % (nr, nom_o, L), o, r, "70", largeur=L, table=table)
            ajouter("70 %s %s L None sans raison" % (nr, nom_o), o, r, "70")
    for nom, r in (("sans type", r_inc), ("fin des données", r_fin)):
        o = ops_inc if nom == "sans type" else ops_fin
        ajouter("30 %s" % nom, o, r, "30", k=3, table=table)
        ajouter("70 %s" % nom, o, r, "70", largeur=0.5)
    for cle in ("signaux_sans_type", "signaux_absents_du_decoupage", "operations_sans_achat_termine"):
        r = {c: v for c, v in r50.items() if c != cle}
        ajouter("30 sans clé %s" % cle, ops, r, "30", k=3, table=table)
        ajouter("70 sans clé %s" % cle, ops, r, "70", largeur=0.5)
    for nom, r in (("absent du découpage", dict(r50, signaux_absents_du_decoupage=[dates[2]])),
                   ("sans achat terminé", dict(r50, operations_sans_achat_termine=2)),
                   ("sans achat tirable", dict(r50, operations_sans_achat_tirable=1)),
                   ("mode valeur", dict(r50, mode="valeur")), ("rendu None", None), ("rendu vide", {}),
                   ("tous sans type", dict(r50, signaux_sans_type=sorted({o["date_signal"] for o in ops}))),
                   ("aucun tirage", {"n_tirages": 0, "motif": "aucun tirage exploitable", "mode": "meme_type",
                                     "signaux_sans_type": [], "signaux_absents_du_decoupage": [],
                                     "operations_sans_achat_termine": 0})):
        ajouter("30 %s" % nom, ops, r, "30", k=3, table=table)
        ajouter("70 %s" % nom, ops, r, "70", largeur=0.5)
    ajouter("30 aucune opération", [], r50, "30", k=3, table=table)
    ajouter("70 aucune opération", [], r50, "70", largeur=0.5)
    try:
        C.controle_2(ops, r50, "50")
        cas.append(("part 50", "aucune erreur"))
    except ValueError as e:
        cas.append(("part 50", "ValueError: %s" % e))
    return cas


def _serialisable(x):
    """①rendre comparable en JSON ②cas_du_controle_2 ③une valeur ④— ⑤une valeur JSON ⑥récursif ; flottants en
    repr ⑦— ⑧un témoin JSON sans perte ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    if isinstance(x, dict):
        return {str(k): _serialisable(v) for k, v in sorted(x.items(), key=lambda kv: str(kv[0]))}
    if isinstance(x, (list, tuple)):
        return [_serialisable(v) for v in x]
    if isinstance(x, float):
        return "f:" + repr(x)
    return x


def ecrire_le_temoin(racine, chemin):
    """①figer le témoin d'E1 ②main --ecrire-le-temoin ③racine, chemin ④le chemin n'existe pas ⑤aucune ⑥calculer,
    écrire ⑦— ⑧les sorties d'AVANT la scission ⑨— ⑩écrit un fichier ⑪rend ou lève FileExistsError.
    [rend: 0] [sort: non]"""
    cas = cas_du_controle_2(_modules(racine), racine)
    with open(chemin, "x", encoding="utf-8") as f:
        json.dump({"role": "sorties de MODULE_CONTROLE_2_DU_HASARD.controle_2 sur le jeu figé de cas_du_controle_2 "
                           "(tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py), figées sur le code du MOTIF "
                           "DÉCALÉ et de la règle des placements (A-1471, décisions de Jean-Luc du 13-12-2026 à 12h51 "
                           "et 14h24) ; le témoin d'avant (avant la scission E4-2) est dans archives/",
                   "cas": cas}, f, ensure_ascii=False, indent=0, sort_keys=True)
    print("TÉMOIN ÉCRIT : %s · %d cas" % (chemin, len(cas)))


def _monde(M, racine, derive=0.06, debut=None, talent=0.3):
    """Un petit monde fictif du banc et une version jouée. ①fabriquer ②E2, E3, E4, E10 ③modules, racine, dérive, début
    ④— ⑤un dictionnaire ⑥monde réduit (900 séances, 6 valeurs), signaux θ = 0,3, frontière, découpage du jour même
    ⑦— ⑧des opérations RÉELLES du juge (`jouer_une_entree`, toutes les cases) sur des cours fictifs ⑨— ⑩modifie
    temporairement les réglages du banc ⑪rend. [rend: 1] [sort: non]"""
    B = M["B"]
    av = (B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR, B.DEBUT_FICTIF)
    B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR = 900, 6, 40
    if debut is not None:
        B.DEBUT_FICTIF = debut
    try:
        monde = B.fabriquer_le_monde(7, derive)
        sig = B.fabriquer_les_signaux(monde, 8, talent)
    finally:
        B.N_SEANCES, B.N_VALEURS, B.SIGNAUX_PAR_VALEUR, B.DEBUT_FICTIF = av
    MB = M["MB"]
    reg = MB["D"].lire_les_reglages(racine)
    dec = M["QJ"].decoupage_du_jour_meme(monde["indice"], reg["fenetre_de_volatilite"], reg["centile_d_agitation"])
    dates = monde["dates"]
    fr = M["J"].frontiere_de_la_fiche({}, dates, None)
    return {"monde": monde, "sig": sig, "dec": dec, "dates": dates, "fr": fr, "MP": MB["MP"], "JS": MB["JS"]}


def _ops_brutes(w, tp, sl, h):
    """Les opérations BRUTES (gain frais et taxe, comme `jouer` les rend) d'une version. ①jouer ②E2, E3 ③monde,
    réglages ④— ⑤liste ⑥`jouer_une_entree` par signal admis ⑦euros ⑧le cas de JOUER ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    JS, cours, dates = w["JS"], w["monde"]["cours"], w["dates"]
    ops = []
    for (v, j) in w["sig"]["A"]:
        if JS.achat_admis(v, cours[v], j, None):
            o = JS.jouer_une_entree(v, cours[v], j, tp, sl, h, w["MP"], None, None, seances=dates)
            if o is not None:
                ops.append(dict(o, valeur=v, date_signal=dates[j - 1]))
    return ops


def e1(M, racine):
    """E1 — scission de `controle_2` : sorties identiques au témoin figé AVANT ; `juger_la_barre` stricte.
    ①éprouver ②main ③modules, racine ④témoin présent ⑤aucune ⑥comparer 263 cas ; p = barre ne passe pas ⑦— ⑧condition ①
    ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    C = M["C"]
    cas = json.loads(json.dumps(cas_du_controle_2(M, racine)))
    tem = json.load(open(os.path.join(racine, TEMOIN_E1), encoding="utf-8"))["cas"]
    # (17-12-2026, superviseur R-759 A2) la case des grappes non placées faute d'actions permises est NOUVELLE dans
    # les sorties de `controle_2` : le témoin figé ne la porte pas. Elle est retirée avant la comparaison (le témoin
    # n'est pas refait) et vérifiée à part : 0 ou absente partout (tout est permis dans ce jeu), sinon ROUGE.
    import CONTRATS_DES_FICHIERS as _CT
    nouvelles = []

    def _sans_la_case(x):
        if isinstance(x, dict):
            if _CT.CASE_SANS_ACTIONS_PERMISES in x:
                nouvelles.append(x[_CT.CASE_SANS_ACTIONS_PERMISES])
            return {c: _sans_la_case(v) for c, v in x.items() if c != _CT.CASE_SANS_ACTIONS_PERMISES}
        if isinstance(x, list):
            return [_sans_la_case(v) for v in x]
        return x
    cas = _sans_la_case(cas)
    ok("E1a-bis la case nouvelle (%s) vaut 0 ou rien dans les %d cas" % (_CT.CASE_SANS_ACTIONS_PERMISES, len(cas)),
       nouvelles and all(v in (0, None) for v in nouvelles), "%d valeurs : %r" % (len(nouvelles), sorted(
           set(map(repr, nouvelles)))))
    diff = [a[0] for a, b in zip(cas, tem) if a != b]
    ok("E1a controle_2 : sorties identiques au témoin figé (motif décalé, A-1471)", len(cas) == len(tem) and not diff,
       "%d cas, %d différence(s) %s" % (len(cas), len(diff), diff[:3]))
    ok("E1b juger_la_barre : p égale à la barre → BLOQUE ; juste dessous → PASSE ; barre absente → INCONNU",
       C.juger_la_barre(0.05, None, 0.05)[0] == "BLOQUE" and C.juger_la_barre(0.0499, None, 0.05)[0] == "PASSE"
       and C.juger_la_barre(0.01, None, None)[0] == "INCONNU" and C.juger_la_barre(0.0, 20, 0.05)[0] == "INCONNU")


def e2(M, racine):
    """E2 — p70 écrit par JOUER = appel direct sur les opérations des 70 % au gain jugé, au seuil 1/N.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥`condition_e4_2_70` contre `probabilite_que_le_gain_soit_du_hasard` sur le
    partage du banc ⑦— ⑧A-781, A-1068 (c) ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    J, C, JV, CT = M["J"], M["C"], M["JV"], M["CT"]
    w = _monde(M, racine, talent=0.9)     # un fort talent : p70 petit, où le seuil change le nombre de tirages
    tp, sl, h, N = 0.04, 0.03, 10, 1000
    ops = _ops_brutes(w, tp, sl, h)
    cours = w["monde"]["cours"]
    e, a = C.mecanique_du_tirage(w["JS"], cours, tp, sl, h, w["MP"], None, None, None, {}, seances=w["dates"])
    per = (w["dates"][0], w["dates"][-1])
    r = JV.condition_e4_2_70(J, C, ops, set(w["dates"]), h, w["fr"], per, N, cours, sorted(cours), e, a, w["dec"], CT)
    rang = {d: i for i, d in enumerate(w["dates"])}
    o70 = M["B"].partager_70_30(J, J.operations_au_gain_juge(ops), w["dates"], rang, w["fr"], h)[0]
    attendu = "%.6g" % J.probabilite_que_le_gain_soit_du_hasard(o70, 1.0 / N)
    a16 = "%.6g" % J.probabilite_que_le_gain_soit_du_hasard(o70, 1.0 / 16)
    ok("E2c l'épreuve discrimine : au seuil 1/16, p70 serait autre", a16 != attendu, "%s contre %s" % (a16, attendu))
    ok("E2 p70 = appel direct sur les 70 % au gain jugé, seuil 1/N", r[CT.COLONNE_P70] == attendu,
       "écrit %r, attendu %r ; %d opérations des 70 %%" % (r[CT.COLONNE_P70], attendu, len(o70)))
    ok("E2b p_hasard_70 écrit et une case de tirages entière", r[CT.COLONNE_P_HASARD_70] != "" and
       isinstance(r[CT.COLONNE_TIRAGES_HASARD_70], int), "%r" % (r,))
    # C9-22 (lot C9a, 05-12-2026 ; RELU de Cowork 949295b93) : l'ancien E2b comparait la case à la constante ELLE-MÊME
    # (199 → 19 ne mordait pas, N3 ; la constante écrite au lieu du compte non plus, N5). Trois propriétés à la place :
    # (d) la résolution 1/(1+T) est STRICTEMENT sous la plus petite largeur candidate du banc (1/20 = 0,05 n'est pas
    # < 0,05 : 19 rougit ; 1/200 = 0,005 passe) ; (e) la valeur décidée, 199 (A-1305 ⑥ : « les 199 tirages et p70 < 1/N
    # à un seul endroit »), confrontée à UN littéral de l'épreuve ; (f) la case écrite est le nombre de tirages
    # EXPLOITÉS que rend `mesurer_le_hasard` (JOUER, `m["tirages"]`), jamais la constante.
    T_, Lmin = C.TIRAGES_DU_FILTRE_LARGE, min(M["B"].LARGEURS_DU_FILTRE_LARGE)
    ok("E2d résolution 1/(1+tirages) strictement sous la plus petite largeur candidate", 1.0 / (1 + T_) < Lmin,
       "1/(1+%r) = %.6g contre %r" % (T_, 1.0 / (1 + T_), Lmin))
    ok("E2e nombre de tirages = 199, la valeur décidée (A-1305 ⑥)", T_ == 199, "%r" % (T_,))
    import types as _types
    vu = {}

    def _mesurer_150(o, rendu):
        """①mesure injectée ②E2f ③opérations, rendu ④— ⑤un dictionnaire ⑥p = 0,1 sur 150 tirages exploités ⑦—
        ⑧un compte différent de la constante ; depuis M-2 (décision de Jean-Luc du 13-12-2026 à 18h05), la case
        `placements_log10` que rend toujours la vraie mesure (sans elle, JOUER n'écrit plus le hasard) ⑨— ⑩relève
        l'appel ⑪rend. [rend: 1] [sort: non]"""
        vu["appel"] = True
        return {"raison": "", "valeur": 0.1, "tirages": 150, "cases": {"placements_log10": L120}}
    L120 = math.log10(120)     # M-6 (RELU Cowork 643f7175d) : une valeur connue, non ronde, relue à l'identique
    C150 = _types.SimpleNamespace(TIRAGES_DU_FILTRE_LARGE=C.TIRAGES_DU_FILTRE_LARGE,
                                  tirer_le_jour_au_hasard=C.tirer_le_jour_au_hasard, mesurer_le_hasard=_mesurer_150)
    r150 = JV.condition_e4_2_70(J, C150, ops, set(w["dates"]), h, w["fr"], per, N, cours, sorted(cours), e, a, w["dec"],
                                CT)
    ok("E2f tirages écrits = tirages EXPLOITÉS rendus par la mesure (150 injectés), jamais la constante",
       vu.get("appel") is True and r150[CT.COLONNE_TIRAGES_HASARD_70] == 150, "%r" % (r150,))
    # M-6 (défaut relevé par Cowork, RELU 643f7175d du 14-12-2026) : la garde de l'écrivain et la case lue étaient sans
    # épreuve. E2g : la colonne des placements vaut « %.17g » de la case `placements_log10` rendue par la mesure, relue à
    # l'identique (JOUER qui lirait une autre case → vide, rouge). E2h : une mesure SANS cette case → les trois cases du
    # hasard restent VIDES et la raison le dit (JOUER qui écrirait le hasard sans placements → rouge).
    ok("E2g placements écrits = « %.17g » de la case rendue, relus à l'identique",
       r150[CT.COLONNE_PLACEMENTS_HASARD_70] == "%.17g" % L120
       and float(r150[CT.COLONNE_PLACEMENTS_HASARD_70]) == L120, "%r" % (r150,))

    def _mesurer_sans_placements(o, rendu):
        """①mesure injectée ②E2h ③opérations, rendu ④— ⑤un dictionnaire ⑥p = 0,1 sur 150 tirages, SANS la case
        `placements_log10` ⑦— ⑧M-6 : éprouver la garde de JOUER ⑨— ⑩aucun ⑪rend. [rend: 1] [sort: non]"""
        return {"raison": "", "valeur": 0.1, "tirages": 150, "cases": {}}
    CSP = _types.SimpleNamespace(TIRAGES_DU_FILTRE_LARGE=C.TIRAGES_DU_FILTRE_LARGE,
                                 tirer_le_jour_au_hasard=C.tirer_le_jour_au_hasard,
                                 mesurer_le_hasard=_mesurer_sans_placements)
    rsp = JV.condition_e4_2_70(J, CSP, ops, set(w["dates"]), h, w["fr"], per, N, cours, sorted(cours), e, a, w["dec"],
                               CT)
    ok("E2h mesure sans placements → p_hasard_70, tirages et placements VIDES, raison dite",
       rsp[CT.COLONNE_P_HASARD_70] == "" and rsp[CT.COLONNE_TIRAGES_HASARD_70] == ""
       and rsp[CT.COLONNE_PLACEMENTS_HASARD_70] == "" and "placements" in rsp[CT.COLONNE_RAISON_E4_2_70], "%r" % (rsp,))


def e3(M, racine):
    """E3 — le hasard de JOUER lit les cours COUPÉS et tire dans la période des signaux des 70 %.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥① statique : dans `main` de JOUER, `mecanique_du_tirage` reçoit
    `cours_du_jeu` ; ② dynamique : chaque achat tiré a son signal dans la période, et chaque opération des 70 % aussi
    ⑦— ⑧A-1078, condition ④ ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    import ast
    J, C, JV, CT = M["J"], M["C"], M["JV"], M["CT"]
    src = open(os.path.join(racine, "programmes", "JOUER_LES_VERSIONS.py"), encoding="utf-8").read()
    appels = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
              and n.func.attr == "mecanique_du_tirage"]
    ok("E3a JOUER passe les cours coupés (cours_du_jeu) à la mécanique du tirage",
       len(appels) == 1 and isinstance(appels[0].args[1], ast.Name) and appels[0].args[1].id == "cours_du_jeu",
       "%d appel(s) ; 2e argument %s" % (len(appels), ast.unparse(appels[0].args[1]) if appels else "-"))
    w = _monde(M, racine)
    tp, sl, h = 0.04, 0.03, 20
    ops = _ops_brutes(w, tp, sl, h)
    dates, cours = w["dates"], w["monde"]["cours"]
    i_f = dates.index(w["fr"])
    derniere = dates[i_f - 30]
    coupes = {v: [b for b in s_ if b["date"] <= derniere] for v, s_ in cours.items()}
    per = (dates[0], dates[i_f - 60])
    hors = []
    e0, a = C.mecanique_du_tirage(w["JS"], coupes, tp, sl, h, w["MP"], None, None, None, None, seances=dates)

    def e(v, j):
        """①achat instrumenté ②étalon ③v, j ④— ⑤opération ⑥relève un signal hors période ⑦— ⑧E3 ⑨— ⑩relève ⑪rend.
        [rend: 1] [sort: non]"""
        if not per[0] <= coupes[v][j - 1]["date"] <= per[1]:
            hors.append(coupes[v][j - 1]["date"])
        return e0(v, j)
    r = JV.condition_e4_2_70(J, C, [o for o in ops if o["date_sortie"] <= derniere], set(dates), h, w["fr"], per, 16,
                             coupes, sorted(cours), e, a, w["dec"], CT)
    p = JV.periode_des_signaux_70(set(dates), w["fr"], max(21, h), per)
    ok("E3b achats tirés : signal dans la période, aucune séance après la dernière lue", not hors and p is not None
       and p[1] <= per[1], "hors %s ; période %r ; %r" % (hors[:3], p, r.get(CT.COLONNE_RAISON_E4_2_70)))
    # C9-24 (lot C9a, 05-12-2026 ; RELU de Cowork 949295b93) : E3b place la fin jouée 60 séances AVANT la frontière, la
    # borne frontière/embargo ne joue donc jamais (N1 « non bornée par la frontière » et N2 « embargo ignoré » ne
    # mordaient pas). (c) appel DIRECT avec une période jouée qui DÉPASSE la frontière et un embargo de 3 : la fin
    # attendue est la séance de rang i_f − 3 − 1, CALCULÉE ICI (i_f = première séance qui ne précède pas la frontière) ;
    # (d) E3 refait sur les cours NON coupés, période jouée = toutes les séances : aucun signal tiré à un rang ≥ i_f − bande.
    i_f2 = next(i for i, d in enumerate(dates) if d >= w["fr"])
    pc = JV.periode_des_signaux_70(set(dates), w["fr"], 3, (dates[0], dates[-1]))
    ok("E3c période des signaux : fin = séance de rang frontière − 3 − 1 quand la période jouée dépasse la frontière",
       pc == (dates[0], dates[i_f2 - 3 - 1]), "rendu %r ; attendu %r" % (pc, (dates[0], dates[i_f2 - 3 - 1])))
    bande = J.coupure_70_30(J.operations_au_gain_juge(ops), set(dates), horizon=h, frontiere=w["fr"],
                            rendre_les_operations=True)["embargo_seances"]
    rang = {d: i for i, d in enumerate(dates)}
    tires = []
    e_entier, a_entier = C.mecanique_du_tirage(w["JS"], cours, tp, sl, h, w["MP"], None, None, None, None, seances=dates)

    def e_d(v, j):
        """①achat instrumenté ②E3d ③v, j ④— ⑤opération ⑥relève le rang du signal ⑦— ⑧C9-24 ⑨— ⑩relève ⑪rend.
        [rend: 1] [sort: non]"""
        tires.append(rang[cours[v][j - 1]["date"]])
        return e_entier(v, j)
    rd = JV.condition_e4_2_70(J, C, ops, set(dates), h, w["fr"], (dates[0], dates[-1]), 16, cours, sorted(cours), e_d,
                              a_entier, w["dec"], CT)
    ok("E3d cours NON coupés, période jouée entière : aucun signal tiré à un rang ≥ frontière − bande (%s séances)" % bande,
       tires and max(tires) < i_f2 - int(bande), "%d tirés ; rang max %s ; borne %d ; %r" % (
           len(tires), max(tires) if tires else None, i_f2 - int(bande), rd.get(CT.COLONNE_RAISON_E4_2_70)))


def e4(M, racine):
    """E4 — la mécanique transmet le reçu ; sans reçu, le regard unique refuse (cas réel M0 du superviseur, R-732).
    ①éprouver ②main ③modules ④— ⑤aucune ⑥① un faux juge relève le reçu reçu ; ② un monde fictif daté de 2009 : sans
    reçu, `jouer_une_entree` lève RegardNonInscrit ⑦— ⑧condition ④ ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    C = M["C"]
    vu = []

    class Faux:
        """①faux juge ②E4 ③— ④— ⑤— ⑥relève ⑦— ⑧— ⑨— ⑩— ⑪—. [rend: 0] [sort: non]"""
        @staticmethod
        def jouer_une_entree(v, s_, j, tp, sl, h, mp, lecture, bareme, recu, **k):
            """①relever ②E4 ③les arguments de jouer_une_entree ④— ⑤une opération ⑥— ⑦— ⑧— ⑨— ⑩relève ⑪rend.
            [rend: 1] [sort: non]"""
            vu.append(recu)
            return {"net": 1.0, "net_glissement_paye": 0.5}

        @staticmethod
        def achat_admis(v, s_, j, lecture):
            """①admettre ②E4 ③— ④— ⑤vrai ⑥— ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
            return True
    recu = {"reçu": "jeton de réglage fictif"}
    e, _ = C.mecanique_du_tirage(Faux, {"A": [{}, {}]}, 0.04, 0.03, 10, None, None, recu)
    o = e("A", 1)
    ok("E4a le reçu du jeu arrive à jouer_une_entree, et le gain est le gain jugé", vu == [recu] and o["net"] == 0.5,
       "%r %r" % (vu, o))
    w = _monde(M, racine, debut=(2009, 3, 16))
    v = sorted(w["monde"]["cours"])[0]
    e, _ = C.mecanique_du_tirage(w["JS"], w["monde"]["cours"], 0.04, 0.03, 10, w["MP"], None, None, None, None,
                                 seances=w["dates"])
    try:
        e(v, 5)
        ok("E4b sans reçu, dans la fenêtre du regard unique : RegardNonInscrit", False, "aucun refus")
    except Exception as x:   # noqa: BLE001 — le type est vérifié par son nom
        ok("E4b sans reçu, dans la fenêtre du regard unique : RegardNonInscrit", type(x).__name__ == "RegardNonInscrit",
           "%s: %s" % (type(x).__name__, str(x)[:90]))


def _ligne_tri(CT, **k):
    """①une ligne de résultats ②E5 ③cases ④— ⑤un dictionnaire ⑥toutes les colonnes du contrat, vides sauf ⑦— ⑧—
    ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    l = {c: "" for c in CT.RESULTATS_DES_VERSIONS}
    l.update({"horizon": "10", "operations_70": "40", "gain_net_euros_70": "500.00", CT.COLONNE_DES_TYPES_PERDANTS_70: "0",
              CT.COLONNE_P70: "0.001", CT.COLONNE_P_HASARD_70: "0.1", CT.COLONNE_TIRAGES_HASARD_70: "199",
              "versions_dans_l_essai": "100", "strategie": "S", "essai": "E1", "frontiere_70_30": "2019-01-02"})
    l.update(k)
    return l


def e5(M, racine):
    """E5 — le tri : bornes strictes, cases vides nommées, arrêt (code 1, rien d'écrit) tant que la largeur est en attente
    ou si N dépasse les versions de l'essai. ①éprouver ②main ③modules, racine ④— ⑤aucune ⑥`passe_le_critere` sur des
    lignes fabriquées ; `main` avec ses lectures remplacées ⑦— ⑧§3.2 du superviseur ⑨— ⑩écrit, efface ⑪rend.
    [rend: 0] [sort: non]"""
    T, CT = M["T"], M["CT"]
    cond = [("gain_net_euros_70", ">", 0.0)]
    b = {"N": 100, "largeur": 0.2}
    pc = lambda **k: T.passe_le_critere(_ligne_tri(CT, **k), cond, b)  # noqa: E731
    ok("E5a p70 = 1/N exactement → ne passe pas ; juste dessous → passe", pc(p70="0.01")[0] is False
       and pc(p70="0.0099")[0] is True, "%r %r" % (pc(p70="0.01"), pc(p70="0.0099")))
    ok("E5b p_hasard = largeur → ne passe pas ; juste dessous → passe", pc(p_hasard_70="0.2")[0] is False
       and pc(p_hasard_70="0.19")[0] is True)
    ok("E5c cases vides → non mesurables, raisons propres", pc(p70="")[1:] == (True, T.RAISON_P70)
       and pc(p_hasard_70="")[1:] == (True, T.RAISON_HASARD_70) and pc(tirages_hasard_70="3")[1:] == (True, T.RAISON_HASARD_70),
       "%r %r" % (pc(p70=""), pc(tirages_hasard_70="3")))
    ok("E5d les noms d'E4-2 du tri sont ceux du contrat", all(c in T.CHIFFRES_D_UNE_VERSION for c in (
        CT.COLONNE_P70, CT.COLONNE_P_HASARD_70, CT.COLONNE_TIRAGES_HASARD_70)))

    def lancer(seuils, lignes):
        """①lancer main ②E5 ③texte de la ligne de largeur, lignes ④— ⑤(code, fichier écrit ?) ⑥copie des seuils,
        lectures remplacées ⑦— ⑧— ⑨— ⑩écrit, efface ⑪rend. [rend: 2] [sort: non]"""
        tmp = tempfile.mkdtemp(prefix="e42_tri_")
        try:
            os.makedirs(os.path.join(tmp, "donnees"))
            shutil.copy(os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE),
                        os.path.join(tmp, CT.SEUILS_EN_ATTENTE_DU_REGISTRE))
            _poser_la_valeur(os.path.join(tmp, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), seuils)
            f_out = os.path.join(tmp, "TRI.csv")
            av = (T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv)
            T.lire_le_critere = lambda r: (cond, T.STATUT_PROVISOIRE, "épreuve")
            T.lire_les_resultats = lambda f, c: lignes
            T.frontiere_attendue = lambda r, l: "2019-01-02"
            sys.argv = ["TRIER", tmp, f_out, os.path.join(tmp, "R.csv")]
            try:
                code = T.main()
            finally:
                T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv = av
            return code, os.path.exists(f_out)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="3")
              for i in range(3)]
    ok("E5e largeur « EN ATTENTE » → code 1, rien d'écrit", lancer("EN ATTENTE DU BANC (A-1301)", lignes) == (1, False))
    ok("E5f largeur chiffrée → code 0, fichier écrit", lancer("0,50", lignes) == (0, True), str(lancer("0,50", lignes)))
    trop = [dict(l, versions_dans_l_essai="2") for l in lignes]
    ok("E5g N (3) > versions de l'essai (2) → code 1, rien d'écrit", lancer("0,50", trop) == (1, False))


def e6(M, racine):
    """E6 — la clé et sa ligne : aucune clé ILLISIBLE ; la largeur « EN ATTENTE » est refusée, seule.
    ①éprouver ②main ③modules, racine ④— ⑤aucune ⑥lire la table ⑦— ⑧condition ⑦ ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    J, C = M["J"], M["C"]
    t = J.table_des_seuils_en_attente(racine)
    ill = [c for c, v in t.items() if v.get("valeur") == "ILLISIBLE"]
    ok("E6a aucune clé ILLISIBLE, la clé du filtre présente", not ill and "hasard_filtre_large_70" in t, str(ill))
    # SC-1 (lot C9a) : la vraie ligne attend (largeur refusée) OU porte une candidate écrite par --fixer-la-largeur
    lu_v, _r = C.largeur_du_filtre_large(racine)
    vraie = t.get("hasard_filtre_large_70", {}).get("valeur", "")
    ok("E6b PBO lisible (0,30) ; largeur refusée tant qu'elle attend, sinon une candidate du banc",
       J.seuil_de_la_loi(t, "surapprentissage_maximum")[0] == 0.3
       and ((vraie.startswith("EN ATTENTE") and lu_v is None)
            or (lu_v is not None and any(abs(lu_v - L) < 1e-12 for L in M["B"].LARGEURS_DU_FILTRE_LARGE))),
       "%r %r" % (vraie[:40], lu_v))


def e7(M, racine):
    """E7 — la liste des fichiers du juge reste à 39, MODULE_CONTROLE_2 et JOUER compris. ①éprouver ②main ③modules,
    racine ④— ⑤aucune ⑥`DECLARER_UNE_STRATEGIE.programmes_du_juge` ⑦— ⑧§6 du superviseur ⑨— ⑩écrit ⑪rend.
    [rend: 0] [sort: non]"""
    import DECLARER_UNE_STRATEGIE as D
    l = D.programmes_du_juge(racine)
    ok("E7 fichiers du juge : 39", len(l) == 39 and "programmes/MODULE_CONTROLE_2_DU_HASARD.py" in l
       and "programmes/JOUER_LES_VERSIONS.py" in l and "programmes/TRIER_LES_VARIANTES.py" not in l, "%d" % len(l))


def e8(M, racine):
    """E8 — banc : « aucun » laisse passer p = 1 et INCONNU (L = 0,50 non) ; la forte dérive fait passer p70 < 1/16 à
    au moins une version sans talent. ①éprouver ②main ③modules ④— ⑤aucune ⑥`envoyees_de_la_colonne` sur des états
    fabriqués ; `p70_des_versions_sans_talent` à DERIVE_FORTE sur les graines de la mesure ⑦— ⑧condition ②, §3.4 ③
    ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    B, C = M["B"], M["C"]
    e4s = [{"hasard70": {"0.5": "BLOQUE", "aucun": "NON APPLIQUÉ"}, "p_hasard70": 1.0, "tirages_hasard70": 199},
           {"hasard70": {"0.5": "INCONNU", "aucun": "NON APPLIQUÉ"}, "p_hasard70": None, "tirages_hasard70": None},
           {"hasard70": {"0.5": "PASSE", "aucun": "NON APPLIQUÉ"}, "p_hasard70": 0.1, "tirages_hasard70": 199}]
    ok("E8a « aucun » envoie p = 1 et INCONNU ; 0,50 non", B.envoyees_de_la_colonne([0, 1, 2], e4s, B.SANS_FILTRE)
       == [0, 1, 2] and B.envoyees_de_la_colonne([0, 1, 2], e4s, "0.5") == [2])
    MB = M["MB"]
    trouve = None
    for q in range(4):
        r = B.p70_des_versions_sans_talent(racine, MB, B.GRAINE_E4_2 + 900000 + 1000 * q, B.DERIVE_FORTE)
        if any(etat == "PASSE" for _, etat in r):
            trouve = q
            break
    ok("E8b forte dérive %r : une version sans talent passe p70 < 1/16" % B.DERIVE_FORTE, trouve is not None,
       "idée q=%s" % trouve)


def _idee(B, talent, case, valide, p70_passe=False, derive=0.0):
    """①une idée fabriquée ②E9 ③module, talent, case, colonnes où une version est validée ④— ⑤un dictionnaire ⑥—
    ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
    ok_j = {"dsr_a1239": "PASSE", "hasard30": "PASSE", "types30": "PASSE", "kelly": "PASSE"}
    pl = {c: {"envoyees": [0], "k": 1, "groupes": [[0]],
              "juge": {"0": ok_j if c in valide else dict(ok_j, dsr_a1239="BLOQUE")}} for c in B.COLONNES_DU_FILTRE_LARGE}
    return {"talent": talent, "derive": derive, "case": case, "pbo": 0.1, "controle_1": B.MARQUE_A1239, "par_largeur": pl,
            "versions": [{"e4": {"p70_etat": "PASSE" if p70_passe else "BLOQUE",
                                 "hasard70": {c: "PASSE" for c in B.COLONNES_DU_FILTRE_LARGE}}}]}


def e9(M, racine):
    """E9 — la règle de la largeur sur des jeux d'idées fabriqués, et son écriture. ①éprouver ②main ③modules, racine ④—
    ⑤aucune ⑥`regle_de_la_largeur` ; `appliquer_la_regle_de_la_largeur` sur une copie des seuils ⑦— ⑧§3.5 ⑨— ⑩écrit,
    efface ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    tous = set(B.COLONNES_DU_FILTRE_LARGE)
    socle = [_idee(B, 0.0, "forte_derive", set(), True, 0.12), _idee(B, 0.0, "groupes", set())]
    regle = lambda idees: B.regle_de_la_largeur(socle + idees, 0.3)  # noqa: E731
    r = regle([_idee(B, 0.2, "base", {"0.2", "0.1"}), _idee(B, 0.2, "base", {"0.2", "aucun"})])
    ok("E9a gagnant net : 0,2", r["largeur"] == "0.2", str(r.get("refus") or r.get("largeur")))
    r = regle([_idee(B, 0.2, "base", tous)])
    ok("E9b égalité exacte → la plus large (0,5)", r["largeur"] == "0.5", str(r.get("refus") or r.get("largeur")))
    r = regle([_idee(B, 0.2, "base", {"aucun"})])
    ok("E9c « aucun » strictement meilleur → refus", r["largeur"] is None and any("aucun" in x for x in r["refus"]))
    r = regle([_idee(B, 0.0, "base", {"aucun", "0.05", "0.1", "0.2", "0.3"}), _idee(B, 0.0, "groupes", {"0.5"}),
               _idee(B, 0.2, "base", {"0.5"})])
    ok("E9d lecture au total ≠ case par case → refus", r["largeur"] is None and any("divergent" in x for x in r["refus"]),
       str(r["refus"]))
    r = regle([_idee(B, 0.0, "base", set(B.COLONNES_DU_FILTRE_LARGE) - {"aucun"}), _idee(B, 0.2, "base", tous)])
    ok("E9e aucune largeur admise → refus", r["largeur"] is None and any("aucune largeur" in x for x in r["refus"]))
    r = B.regle_de_la_largeur([_idee(B, 0.0, "forte_derive", set(), False, 0.12), socle[1], _idee(B, 0.2, "base", tous)],
                              0.3)
    ok("E9f forte dérive non éprouvée → refus", r["largeur"] is None and any("forte" in x for x in r["refus"]))
    # l'écriture, sur une copie : EN ATTENTE → 0,50 ; puis valeur chiffrée → refus, fichier inchangé
    tmp = tempfile.mkdtemp(prefix="e42_regle_")
    try:
        shutil.copytree(os.path.join(racine, "programmes"), os.path.join(tmp, "programmes"))
        shutil.copytree(os.path.join(racine, "donnees"), os.path.join(tmp, "donnees"))
        _poser_la_valeur(os.path.join(tmp, SEUILS_REL), VALEUR_EN_ATTENTE_REELLE)    # SC-1 : l'état écrit, lot C9a
        sortie = os.path.join(tmp, "SORTIE.txt")
        with open(sortie, "w", encoding="utf-8") as f:
            for n, d in enumerate(socle + [_idee(B, 0.2, "base", tous)]):
                f.write("IDEE " + json.dumps(dict(d, graine=n), ensure_ascii=False) + "\n")
        c1 = B.appliquer_la_regle_de_la_largeur(tmp, [sortie], "épreuve")
        f_s = os.path.join(tmp, "donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
        apres = open(f_s, "rb").read()
        lu = M["C"].largeur_du_filtre_large(tmp)[0]
        c2 = B.appliquer_la_regle_de_la_largeur(tmp, [sortie], "épreuve")
        ok("E9g écrit 0,50 sur « EN ATTENTE », puis refuse d'écrire par-dessus une valeur chiffrée",
           c1 == 0 and lu == 0.5 and c2 == 1 and open(f_s, "rb").read() == apres, "codes %r %r, lu %r" % (c1, c2, lu))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def m1(M, racine):
    """M1 — LA MÉCANIQUE DU TIRAGE avec une lecture de COMPOSITION (C9-23, lot C9a, 05-12-2026 ; RELU de Cowork
    949295b93 : toutes les épreuves jouaient `lecture=None`, où `achat_admis` rend toujours vrai — N4, la règle d'achat
    neutralisée, ne mordait pas). La même mécanique sert au juge pour les 30 % (JUGER_UNE_FICHE) : c'est sa section.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥une lecture fabriquée sort trois valeurs de l'indice entre les rangs 300 et
    599 ; (a) `admis` faux dehors, vrai dedans ; (b) aucun achat TIRÉ hors indice, et (d) sans la règle on en tirerait ;
    (c) E10 refait avec cette lecture : mêmes tirages par la mécanique et par la règle du juge appelée directement
    ⑦— ⑧R-708 : une seule règle d'achat ⑨la lecture est fabriquée (⑨ ①bis de l'en-tête) ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    J, C = M["J"], M["C"]
    w = _monde(M, racine)
    JS, MP, dates, cours = w["JS"], w["MP"], w["dates"], w["monde"]["cours"]
    vals = sorted(cours)
    sortis = vals[:3]
    passages = {v: ([(dates[0], dates[299]), (dates[600], None)] if v in sortis else [(dates[0], None)]) for v in vals}
    lecture = {"composition": True, "passages": passages}
    rang = {d: i for i, d in enumerate(dates)}
    _e, adm = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, 10, MP, lecture, None, None, None, seances=dates)
    v0 = sortis[0]
    j_hors = next(j for j, b in enumerate(cours[v0]) if 300 <= rang[b["date"]] <= 599)
    j_dans = next(j for j, b in enumerate(cours[v0]) if rang[b["date"]] < 300 and j > 0)
    ok("M1a admis : faux pour une valeur hors de l'indice ce jour-là, vrai dedans",
       adm(v0, j_hors) is False and adm(v0, j_dans) is True and adm(vals[-1], j_hors) is True,
       "%r %r %r" % (adm(v0, j_hors), adm(v0, j_dans), adm(vals[-1], j_hors)))
    ops = [dict(J.operation_au_gain_juge(o)) for o in _ops_brutes(w, 0.04, 0.03, 10)][:60]
    e0, _a0 = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, 10, MP, None, None, None, None, seances=dates)

    def tirage(regle):
        """①tirer en relevant les achats ②M1 ③la règle d'achat ④— ⑤(rendu, achats hors indice) ⑥achat instrumenté
        ⑦— ⑧C9-23 ⑨— ⑩— ⑪rend. [rend: 2] [sort: non]"""
        hors = []

        def e_i(v, j):
            """①achat relevé ②tirage ③v, j ④— ⑤opération ⑥relève un achat hors indice ⑦— ⑧— ⑨— ⑩relève ⑪rend.
            [rend: 1] [sort: non]"""
            if not JS.dans_l_indice(passages[v], cours[v][j]["date"]):
                hors.append((v, cours[v][j]["date"]))
            return e0(v, j)
        return C.tirer_le_jour_au_hasard(ops, cours, vals, e_i, regle, None, w["dec"], 40), hors
    r_m, hors_m = tirage(adm)
    _r_s, hors_s = tirage(lambda v, j: True)
    ok("M1b aucun achat tiré hors de l'indice par la mécanique du tirage", r_m and not hors_m,
       "%d hors indice %s" % (len(hors_m), hors_m[:3]))
    ok("M1d l'épreuve discrimine : sans la règle d'achat, des achats hors indice seraient tirés", len(hors_s) > 0,
       "%d" % len(hors_s))
    r_d, _h = tirage(lambda v, j: JS.achat_admis(v, cours[v], j, lecture))
    ok("M1c E10 avec lecture : mêmes tirages par la mécanique et par la règle du juge appelée directement", r_m == r_d,
       "%d opérations" % len(ops))


def e10(M, racine):
    """E10 — la mémoire partagée ne change aucun tirage, et la mécanique unique rejoue l'ancienne écriture du juge.
    ①éprouver ②main ③modules ④— ⑤aucune ⑥deux versions d'horizons différents partagent une mémoire ; rendus comparés
    sans mémoire et aux lambdas d'avant le lot (JUGER_UNE_FICHE._hasard) ⑦— ⑧condition ⑤ ⑨— ⑩écrit ⑪rend.
    [rend: 0] [sort: non]"""
    J, C = M["J"], M["C"]
    w = _monde(M, racine)
    JS, MP, dates, cours = w["JS"], w["MP"], w["dates"], w["monde"]["cours"]
    mem, egaux, n_ops = {}, True, 0
    for h in (10, 20):
        ops = [dict(J.operation_au_gain_juge(o)) for o in _ops_brutes(w, 0.04, 0.03, h)][:40]
        n_ops += len(ops)
        ea, aa = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, h, MP, None, None, None, mem, seances=dates)
        eb, ab = C.mecanique_du_tirage(JS, cours, 0.04, 0.03, h, MP, None, None, None, None, seances=dates)
        ec = lambda v, j, h=h: J.operation_au_gain_juge(  # noqa: E731 — l'écriture d'avant le lot (le juge)
            JS.jouer_une_entree(v, cours[v], j, 0.04, 0.03, h, MP, None, None, None, seances=dates))
        ac = lambda v, j: JS.achat_admis(v, cours[v], j, None)  # noqa: E731
        rs = [C.tirer_le_jour_au_hasard(ops, cours, sorted(cours), e_, a_, None, w["dec"], 40)
              for e_, a_ in ((ea, aa), (eb, ab), (ec, ac))]
        egaux &= rs[0] == rs[1] == rs[2]
    ok("E10 mêmes tirages avec mémoire partagée, sans mémoire, et par l'ancienne écriture du juge", egaux and n_ops > 0,
       "%d opérations" % n_ops)


# ═══ P1 à P6 — L'ÉCRIVAIN DE LA LARGEUR D'ESSAI (lot essai-largeur, 05-12-2026 ; superviseur R-759 du 05-12-2026 à
# 03h58, SUPERVISEUR_LARGEUR_ESSAI.md, §3). `poser_une_largeur_d_essai` écrit une largeur dans une copie JETABLE pour que
# les épreuves de la chaîne jouent TRIER ; elle refuse par PROPRIÉTÉS (liens, dépôt commun, ligne). Chaque propriété a
# son cas et son sabotage (table SABOTAGES, plus bas). ═══
SEUILS_REL = os.path.join("donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
REGLAGES_REL = os.path.join("donnees", "REGLAGES_DU_REGISTRE_DES_ESSAIS.csv")


VALEUR_EN_ATTENTE_REELLE = "EN ATTENTE DU BANC (A-1301)"


def _poser_la_valeur(chemin, valeur):
    """Écrit `valeur` dans la case « valeur » de la ligne de la largeur d'un fichier des seuils (source gardée).
    ①fabriquer un état ②_copie_jetable, E5, E9, P6, P8, P9 ③chemin, valeur ④une ligne exactement ⑤aucune ⑥lecture csv,
    réécriture de la seule ligne ⑦— ⑧SC-1 (lot C9a) : les épreuves partent d'un état ÉCRIT par elles (« EN ATTENTE » ou un
    nombre), jamais du vrai fichier tel qu'il est — qui sera chiffré après `--fixer-la-largeur` ⑨— ⑩écrit le fichier
    ⑪rend ou lève AssertionError. [rend: 0] [sort: non]"""
    import csv
    import io
    lignes = open(chemin, encoding="utf-8", newline="").read().split("\n")
    rangs = [i for i, l in enumerate(lignes) if l.startswith("hasard_filtre_large_70,")]
    assert len(rangs) == 1, rangs
    champs = next(csv.reader([lignes[rangs[0]]]))
    champs[1] = valeur
    f = io.StringIO()
    csv.writer(f, lineterminator="").writerow(champs)
    lignes[rangs[0]] = f.getvalue()
    open(chemin, "w", encoding="utf-8", newline="").write("\n".join(lignes))


def _copie_jetable(racine, avec_reglages=False, declarer=True):
    """Fabrique une racine jetable portant le VRAI fichier des seuils (copié, pas lié), ligne de la largeur remise à
    « EN ATTENTE DU BANC (A-1301) », et DÉCLARÉE jetable. ①fabriquer ②P1-P9 ③racine, avec_reglages, declarer ④le vrai
    fichier existe ⑤le chemin ⑥mkdtemp, copier, `_poser_la_valeur`, `declarer_une_racine_jetable` (lot C9a) ⑦— ⑧R-732 :
    le vrai fichier ; SC-1 : l'état « EN ATTENTE » écrit, pas supposé ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 1] [sort: non]"""
    d = tempfile.mkdtemp(prefix="largeur_essai_")
    os.makedirs(os.path.join(d, "donnees"))
    shutil.copy(os.path.join(racine, SEUILS_REL), os.path.join(d, SEUILS_REL))
    _poser_la_valeur(os.path.join(d, SEUILS_REL), VALEUR_EN_ATTENTE_REELLE)
    if avec_reglages:
        shutil.copy(os.path.join(racine, REGLAGES_REL), os.path.join(d, REGLAGES_REL))
    if declarer:
        import BANC_DES_STRATEGIES_SIMULEES as B_
        B_.declarer_une_racine_jetable(d)
    return d


def _sha(chemin):
    """①empreinte ②P2-P4 ③chemin ④— ⑤le sha256 ⑥lire ⑦octets ⑧« cible intacte » se mesure ⑨— ⑩lit ⑪rend.
    [rend: 1] [sort: non]"""
    import hashlib
    return hashlib.sha256(open(chemin, "rb").read()).hexdigest()


def _refuse(B, d, **kw):
    """Appelle l'écrivain d'essai et rend le texte du refus, ou None s'il a écrit. ①appeler ②P2-P4 ③banc, racine
    ④— ⑤le texte du refus ou None ⑥rattrape LargeurDEssaiRefusee SEULEMENT (une autre erreur remonte : R-734)
    ⑦— ⑧un refus se reconnaît à son type ⑨— ⑩peut écrire si l'écrivain accepte ⑪rend. [rend: 1] [sort: non]"""
    try:
        B.poser_une_largeur_d_essai(d, **kw)
        return None
    except B.LargeurDEssaiRefusee as ex:
        return str(ex)


def p1(M, racine):
    """P1 — copie neuve sans .git : la pose écrit 0,45, la marque en tête de la source, l'ancienne source au bout ;
    `largeur_d_essai_presente` vrai ; P1b : la MARQUE seule suffit à la reconnaître (valeur candidate 0,50 + marque).
    ①éprouver ②main ③M, racine ④le vrai fichier des seuils ⑤aucune ⑥poser, relire ⑦probabilité ⑧conditions ① ②
    ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B, C2, J = M["B"], M["C"], M["J"]
    d = _copie_jetable(racine)
    try:
        avant = J.table_des_seuils_en_attente(d)["hasard_filtre_large_70"]["source"]
        lu = B.poser_une_largeur_d_essai(d)
        ligne = J.table_des_seuils_en_attente(d)["hasard_filtre_large_70"]
        ok("P1 copie neuve sans .git : largeur relue = LARGEUR_D_ESSAI (%r), source « MARQUE — avant : <ancienne> »"
           % B.LARGEUR_D_ESSAI,
           lu == B.LARGEUR_D_ESSAI and C2.largeur_du_filtre_large(d) == (B.LARGEUR_D_ESSAI, "")
           and ligne["source"].startswith(B.MARQUE_DE_LA_LARGEUR_D_ESSAI) and ligne["source"].endswith(avant)
           and B.largeur_d_essai_presente(d)[0] is True, (lu, ligne["valeur"], ligne["source"][:120]))
        # P1b : la marque seule — une valeur CANDIDATE (0,50) mais la source marquée → reconnue
        t = open(os.path.join(d, SEUILS_REL), encoding="utf-8").read()
        open(os.path.join(d, SEUILS_REL), "w", encoding="utf-8").write(t.replace('hasard_filtre_large_70,"0,45"',
                                                                                 'hasard_filtre_large_70,"0,50"', 1))
        ok("P1b valeur candidate 0,50 sous la MARQUE : largeur_d_essai_presente vrai (la marque suffit)",
           B.largeur_d_essai_presente(d)[0] is True and C2.largeur_du_filtre_large(d)[0] == 0.5,
           B.largeur_d_essai_presente(d))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def p2(M, racine):
    """P2 — fichier des seuils LIEN SYMBOLIQUE → refus, cible intacte ; P2b lien DUR → refus, cible intacte ; P2c
    dossier donnees/ lié → refus (chemin réel hors racine). ①éprouver ②main ③M, racine ④— ⑤aucune ⑥fabriquer les
    liens vers une CIBLE jetable (jamais le vrai fichier), poser ⑦— ⑧condition ①-1 : Tri (liens symboliques), E1
    (liens durs) ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    cible = _copie_jetable(racine)
    d = tempfile.mkdtemp(prefix="largeur_essai_lien_")
    try:
        f_cible = os.path.join(cible, SEUILS_REL)
        h0 = _sha(f_cible)
        os.makedirs(os.path.join(d, "s", "donnees"))
        os.symlink(f_cible, os.path.join(d, "s", SEUILS_REL))
        B.declarer_une_racine_jetable(os.path.join(d, "s"))
        r = _refuse(B, os.path.join(d, "s"))
        ok("P2 fichier des seuils LIEN SYMBOLIQUE : refus, cible intacte", r is not None and "LIEN SYMBOLIQUE" in r
           and _sha(f_cible) == h0, r)
        os.makedirs(os.path.join(d, "h", "donnees"))
        os.link(f_cible, os.path.join(d, "h", SEUILS_REL))
        B.declarer_une_racine_jetable(os.path.join(d, "h"))
        r = _refuse(B, os.path.join(d, "h"))
        ok("P2b fichier des seuils LIEN DUR : refus, cible intacte", r is not None and "LIEN DUR" in r
           and _sha(f_cible) == h0, r)
        # P2c sur une cible NEUVE : celle de P2b porte désormais deux noms (le lien dur), qui répondrait avant
        cible2 = _copie_jetable(racine)
        f_cible2 = os.path.join(cible2, SEUILS_REL)
        os.makedirs(os.path.join(d, "dl"))
        os.symlink(os.path.join(cible2, "donnees"), os.path.join(d, "dl", "donnees"))
        B.declarer_une_racine_jetable(os.path.join(d, "dl"))
        r = _refuse(B, os.path.join(d, "dl"))
        ok("P2c dossier donnees/ LIÉ : refus (chemin réel hors de la racine), cible intacte", r is not None
           and "sort de la racine" in r and _sha(f_cible2) == h0, r)
        shutil.rmtree(cible2, ignore_errors=True)
    finally:
        shutil.rmtree(d, ignore_errors=True)
        shutil.rmtree(cible, ignore_errors=True)


def _git(d, *args):
    """①git jetable ②P3 ③dossier, arguments ④— ⑤le code ⑥subprocess, environnement sans GIT_DIR ⑦— ⑧un dépôt
    FABRIQUÉ, jamais le vrai ⑨— ⑩écrit dans le dépôt jetable ⑪rend ; 60 s au plus. [rend: 1] [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run(["git", "-C", d] + list(args), capture_output=True, text=True, timeout=60, env=env).returncode


def p3(M, racine):
    """P3 — racine dans un dépôt git JETABLE dont l'origine est l'adresse du dépôt commun (lue au fichier des
    réglages) → refus ; une racine SANS .git posée DANS ce dépôt → refus (rev-parse remonte) ; le même dépôt avec une
    origine LOCALE → accepté. ①éprouver ②main ③M, racine ④git installé ⑤aucune ⑥git init, remote add, poser
    ⑦— ⑧condition ①-2 : /tmp/prive_complet et la copie de CERTIFIER (.git copié) sont refusés ; D de la RG (origine
    = nu local) accepté ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    _C2, _J, TR = B._modules_de_l_ecrivain_d_essai()
    adresse = TR._reglage(racine, "depot_des_regards", TR.ADRESSE)[0]["valeur"]
    distant = TR.C.BRANCHE_PRINCIPALE.split("/", 1)[0]
    d = _copie_jetable(racine, avec_reglages=True)
    try:
        f = os.path.join(d, SEUILS_REL)
        h0 = _sha(f)
        os.makedirs(os.path.join(d, "sous", "donnees"))
        shutil.copy(f, os.path.join(d, "sous", SEUILS_REL))
        ok("P3 dépôt fabriqué, déclaré jetable APRÈS git init (lot C9a)", _git(d, "init", "-q") == 0
           and _git(d, "remote", "add", distant, adresse) == 0 and TR._depot_commun(d)[0] is True
           and bool(B.declarer_une_racine_jetable(d)) and B.racine_jetable(d)[0] is True, TR._depot_commun(d))
        r = _refuse(B, d)
        ok("P3a origine = le dépôt commun : refus, fichier intact", r is not None and "dépôt commun" in r
           and _sha(f) == h0, r)
        r = _refuse(B, os.path.join(d, "sous"))
        ok("P3b racine SANS .git posée DANS ce dépôt : refus (rev-parse remonte : SOUS-DOSSIER, non jetable)",
           r is not None and "SOUS-DOSSIER" in r, r)
        nu = tempfile.mkdtemp(prefix="largeur_essai_nu_")
        try:
            _git(d, "remote", "set-url", distant, nu)
            r = _refuse(B, d)
            ok("P3c même dépôt, origine LOCALE (comme D de la RG) : accepté", r is None
               and B.largeur_d_essai_presente(d)[0] is True, r)
        finally:
            shutil.rmtree(nu, ignore_errors=True)
        # P3e : le dépôt de la RG (épreuve J, `poser_le_depot_commun`) : ses réglages nomment SON nu local comme dépôt
        # commun, et son origine est ce nu → `_depot_commun` rend vrai, mais ce n'est pas LE dépôt commun → accepté
        d3 = _copie_jetable(racine, avec_reglages=True)
        nu3 = tempfile.mkdtemp(prefix="largeur_essai_nu_")
        try:
            lignes = [l for l in open(os.path.join(d3, REGLAGES_REL), encoding="utf-8").read().splitlines(True)
                      if not l.startswith("depot_des_regards,")]
            open(os.path.join(d3, REGLAGES_REL), "w", encoding="utf-8").write(
                "".join(lignes).rstrip("\n") + "\ndepot_des_regards,%s,épreuve,épreuve\n" % nu3)
            _git(d3, "init", "-q")
            _git(d3, "remote", "add", distant, nu3)
            B.declarer_une_racine_jetable(d3)
            r = _refuse(B, d3)
            ok("P3e dépôt fabriqué comme la RG (réglages = son nu local, origine = ce nu ; _depot_commun %s) : accepté"
               % TR._depot_commun(d3)[0], r is None and TR._depot_commun(d3)[0] is True, r)
        finally:
            shutil.rmtree(d3, ignore_errors=True)
            shutil.rmtree(nu3, ignore_errors=True)
        # P3d : un dépôt git dont le fichier des réglages ne se lit pas → refus (on ne sait pas, R-734)
        d2 = _copie_jetable(racine)
        try:
            _git(d2, "init", "-q")
            B.declarer_une_racine_jetable(d2)
            r = _refuse(B, d2)
            ok("P3d dépôt git SANS fichier des réglages lisible : refus (on ne sait pas)", r is not None
               and "ne se lit pas" in r, r)
        finally:
            shutil.rmtree(d2, ignore_errors=True)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def p4(M, racine):
    """P4 — deux poses successives : la seconde refuse ; P4b ligne absente / doublée → refus ; P4c une valeur
    CANDIDATE (0,50) ou hors de ]0, 1[ → refus. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥poser deux fois ; réécrire
    la ligne ⑦— ⑧condition ①-3 et ② ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    d = _copie_jetable(racine)
    try:
        B.poser_une_largeur_d_essai(d)
        h1 = _sha(os.path.join(d, SEUILS_REL))
        r = _refuse(B, d)
        ok("P4 seconde pose : refus (la valeur n'est plus « EN ATTENTE »), fichier intact", r is not None
           and "EN ATTENTE" in r and _sha(os.path.join(d, SEUILS_REL)) == h1, r)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    vrai = open(os.path.join(racine, SEUILS_REL), encoding="utf-8").read()
    lignes = vrai.split("\n")
    la = [l for l in lignes if l.startswith("hasard_filtre_large_70,")]
    for nom, texte in (("absente", "\n".join(l for l in lignes if l not in la)),
                       ("doublée", "\n".join(lignes + la))):
        d = _copie_jetable(racine)
        try:
            open(os.path.join(d, SEUILS_REL), "w", encoding="utf-8").write(texte)
            h = _sha(os.path.join(d, SEUILS_REL))
            r = _refuse(B, d)
            ok("P4b ligne %s : refus, fichier intact" % nom, r is not None and "ligne(s)" in r
               and _sha(os.path.join(d, SEUILS_REL)) == h, r)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    for v in (max(B.LARGEURS_DU_FILTRE_LARGE), 1.0, 0.0):
        d = _copie_jetable(racine)
        try:
            r = _refuse(B, d, valeur=v)
            ok("P4c valeur %r (candidate, ou hors de ]0, 1[) : refus" % v, r is not None and "candidates" in r, r)
        finally:
            shutil.rmtree(d, ignore_errors=True)


NOM_DE_L_ECRIVAIN_D_ESSAI = "poser_une_largeur_d_essai"
# LES ENTRÉES D'ÉPREUVE (lot C9a, 05-12-2026) : l'écrivain d'essai, la fonction de SC-1 qui l'appelle, et la déclaration
# jetable. Aucune n'est appelée par un programme de programmes/ ; dans le banc, elles ne s'appellent qu'entre elles.
ENTREES_D_EPREUVE = (NOM_DE_L_ECRIVAIN_D_ESSAI, "largeur_pour_une_epreuve", "declarer_une_racine_jetable")
FICHIER_DU_BANC = "BANC_DES_STRATEGIES_SIMULEES.py"


def appels_de_l_ecrivain_d_essai(dossier_programmes):
    """Rend chaque appel (ou référence) à une entrée d'épreuve dans les programmes, hors des définitions de ces entrées.
    ①relever ②P5 ③le dossier programmes/ ④— ⑤la liste [(fichier, ligne, nom)] ⑥ast de chaque *.py : un nom, un
    attribut, un texte ou un alias EXACTEMENT égal à l'un des `ENTREES_D_EPREUVE` (getattr compris) ; dans le banc, une
    référence située DANS le corps d'une de ces entrées est permise (`largeur_pour_une_epreuve` appelle l'écrivain) ⑦—
    ⑧condition ③ du superviseur du 05-12-2026 à 03h58 : c'est la seule voie d'une largeur d'essai vers une racine de
    production SANS .git (la moulinette, A-861) ; lot C9a : la déclaration jetable non plus ne sert qu'aux épreuves
    ⑨un appel construit (texte assemblé) n'est pas vu ⑩lit ⑪rend. [rend: 1] [sort: non]"""
    import ast
    trouves = []
    for nom in sorted(os.listdir(dossier_programmes)):
        if not nom.endswith(".py"):
            continue
        arbre = ast.parse(open(os.path.join(dossier_programmes, nom), encoding="utf-8").read(), filename=nom)
        permis = [(n.lineno, n.end_lineno) for n in ast.walk(arbre) if nom == FICHIER_DU_BANC
                  and isinstance(n, ast.FunctionDef) and n.name in ENTREES_D_EPREUVE]
        for n in ast.walk(arbre):
            for cle in ENTREES_D_EPREUVE:
                if (isinstance(n, ast.Name) and n.id == cle) \
                        or (isinstance(n, ast.Attribute) and n.attr == cle) \
                        or (isinstance(n, ast.Constant) and n.value == cle) \
                        or (isinstance(n, ast.alias) and n.name == cle):
                    ligne = getattr(n, "lineno", 0)
                    if not any(a <= ligne <= b for a, b in permis):
                        trouves.append((nom, ligne, cle))
    return trouves


def p5(M, racine):
    """P5 — aucun programme de programmes/ n'appelle l'écrivain d'essai hors de sa définition (analyse ast) ; la
    définition existe une fois, dans le banc. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥`appels_de_l_ecrivain_d_essai`
    ⑦— ⑧condition ③ ⑨— ⑩lit ⑪rend. [rend: 0] [sort: non]"""
    import ast
    prog = os.path.join(racine, "programmes")
    defs = []
    for nom in sorted(os.listdir(prog)):
        if nom.endswith(".py"):
            arbre = ast.parse(open(os.path.join(prog, nom), encoding="utf-8").read())
            defs += [(nom, n.name) for n in ast.walk(arbre)
                     if isinstance(n, ast.FunctionDef) and n.name in ENTREES_D_EPREUVE]
    appels = appels_de_l_ecrivain_d_essai(prog)
    ok("P5 aucun appel de %s dans programmes/ hors du banc (ast) ; une seule définition de chacune, dans le banc"
       % (ENTREES_D_EPREUVE,), not appels and sorted(defs) == sorted((FICHIER_DU_BANC, e) for e in ENTREES_D_EPREUVE),
       "appels %s · définitions %s" % (appels, defs))


def p6(M, racine):
    """P6 — `largeur_d_essai_presente` : le vrai fichier → faux ; « 0,50 » sans marque → faux ; « 0,45 » sans marque →
    vrai (valeur hors des candidates). ①éprouver ②main ③M, racine ④— ⑤aucune ⑥réécrire la valeur dans une copie
    ⑦probabilité ⑧condition ④ : la fuite se voit deux fois ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    r0 = B.largeur_d_essai_presente(racine)
    ok("P6 le vrai fichier des seuils (« EN ATTENTE », ou chiffré par --fixer-la-largeur) : pas une largeur d'essai",
       r0[0] is False, r0)
    texte_essai = ("%.2f" % B.LARGEUR_D_ESSAI).replace(".", ",")
    for v, attendu in (("0,50", False), (texte_essai, True)):
        d = _copie_jetable(racine)
        try:
            _poser_la_valeur(os.path.join(d, SEUILS_REL), v)
            r = B.largeur_d_essai_presente(d)
            ok("P6 « %s » SANS marque : largeur d'essai = %s" % (v, attendu), r[0] is attendu
               and M["C"].largeur_du_filtre_large(d)[0] is not None, r)
        finally:
            shutil.rmtree(d, ignore_errors=True)


# ═══ P7 à P9, E11 — LOT C9a (05-12-2026 ; RELU de Cowork 949295b93, défauts C9-20, C9-21, SC-1 ; superviseur R-759
# SUPERVISEUR_C9.md ; A-1309). ═══
IDENTITE_GIT = ("-c", "user.name=epreuve-e42", "-c", "user.email=epreuve@invalid", "-c", "commit.gpgsign=false")


def _sortie_git(d, *args):
    """①git jetable, sortie ②P7 ③dossier, arguments ④— ⑤(code, sortie) ⑥comme `_git` ⑦— ⑧lire `status` ⑨— ⑩lance git
    ⑪rend ; 60 s au plus. [rend: 2] [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    r = subprocess.run(["git", "-C", d] + list(args), capture_output=True, text=True, timeout=60, env=env)
    return r.returncode, r.stdout


def _vrai_depot_fabrique(racine, ou, fichiers_en_plus=None):
    """Fabrique un dépôt git qui JOUE le vrai dépôt : les vrais seuils (ligne « EN ATTENTE »), les vrais réglages (qui
    nomment l'adresse GitHub du dépôt commun), un commit. ①fabriquer ②P7 ③racine, dossier, {nom : texte} à engager en
    plus ④git ⑤le chemin ⑥copier sans déclarer, init, add, commit ⑦— ⑧R-732 : les vrais fichiers ; un VRAI clone porte
    toujours un commit ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 1] [sort: non]"""
    os.makedirs(os.path.join(ou, "donnees"))
    shutil.copy(os.path.join(racine, SEUILS_REL), os.path.join(ou, SEUILS_REL))
    _poser_la_valeur(os.path.join(ou, SEUILS_REL), VALEUR_EN_ATTENTE_REELLE)
    shutil.copy(os.path.join(racine, REGLAGES_REL), os.path.join(ou, REGLAGES_REL))
    for nom, texte in (fichiers_en_plus or {}).items():
        open(os.path.join(ou, nom), "w", encoding="utf-8").write(texte)
    _git(ou, "init", "-q")
    _git(ou, "add", "-A")
    _git(ou, *(IDENTITE_GIT + ("commit", "-q", "-m", "vrai dépôt joué")))
    return ou


def p7(M, racine):
    """P7 — C9-20 : les cas A, C, D, H de l'attaque de Cowork (attaques_s8/attaque_fuite.py, RELU 949295b93 : tous
    ÉCRITS avant le lot C9a) sont REFUSÉS, fichier et arbre intacts ; P7b la déclaration refuse un vrai clone (il porte un
    commit) et une copie posée dans un clone ; P7c une marque ENGAGÉE à la racine d'un dépôt (même au bon chemin) ne
    vaut rien ; P7d une copie (cp -r) d'une racine jetable ne l'est pas ; P7e déclarer un sous-dossier ne marque pas le
    dépôt. ①éprouver ②main ③M, racine ④git, les vrais réglages nomment une adresse « ://github.com/ » ⑤aucune ⑥fabriquer
    le dépôt joué X, le cloner (origine locale ; « upstream » = l'adresse ; www.github.com), poser ⑦— ⑧C9-20 : « une
    adresse ne dit pas jetable » ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    B = M["B"]
    _C2, _J, TR = B._modules_de_l_ecrivain_d_essai()
    adresse = TR._reglage(racine, "depot_des_regards", TR.ADRESSE)[0]["valeur"]
    w = tempfile.mkdtemp(prefix="largeur_essai_fuite_")
    try:
        X = _vrai_depot_fabrique(racine, os.path.join(w, "X"))
        A, Cc, D = os.path.join(w, "A"), os.path.join(w, "C"), os.path.join(w, "D")
        www = adresse.replace("://github.com/", "://www.github.com/", 1)
        ok("P7 fabrication : clones A (origine locale), C (« upstream » = l'adresse du dépôt commun), D (www.github.com)",
           _git(w, "clone", "-q", X, A) == 0 and _git(w, "clone", "-q", "-o", "upstream", X, Cc) == 0
           and _git(Cc, "remote", "set-url", "upstream", adresse) == 0 and _git(w, "clone", "-q", X, D) == 0
           and _git(D, "remote", "set-url", "origin", www) == 0 and www != adresse, www != adresse)
        H = os.path.join(A, "sous")
        os.makedirs(os.path.join(H, "donnees"))
        shutil.copy(os.path.join(A, SEUILS_REL), os.path.join(H, SEUILS_REL))
        shutil.copy(os.path.join(A, REGLAGES_REL), os.path.join(H, REGLAGES_REL))
        for nom, d in (("A clone, origine = chemin local", A), ("C clone, adresse GitHub sous « upstream »", Cc),
                       ("D clone, origine www.github.com", D), ("H copie sans .git posée DANS le clone A", H)):
            h0 = _sha(os.path.join(d, SEUILS_REL))
            r = _refuse(B, d)
            st = _sortie_git(d, "status", "--porcelain")[1]
            ok("P7 cas %s : refus (non déclarée jetable), fichier intact, rien de modifié au clone" % nom,
               r is not None and "NON DÉCLARÉE JETABLE" in r and _sha(os.path.join(d, SEUILS_REL)) == h0
               and "M " not in st and " M" not in st, (r or "ÉCRIT")[:160] + " | status " + st[:80])
        r = None
        try:
            B.declarer_une_racine_jetable(A)
        except B.LargeurDEssaiRefusee as ex:
            r = str(ex)
        ok("P7b déclarer jetable un VRAI clone (il porte un commit) : refus, aucune marque", r is not None
           and "porte déjà un commit" in r and B.racine_jetable(A)[0] is False, r)
        r = None
        try:
            B.declarer_une_racine_jetable(H)
        except B.LargeurDEssaiRefusee as ex:
            r = str(ex)
        ok("P7b déclarer jetable une copie posée DANS un clone : refus (sous-dossier)", r is not None
           and "SOUS-DOSSIER" in r and B.racine_jetable(H)[0] is False, r)
        # P7c : la marque ENGAGÉE à la racine d'un dépôt, au chemin même du clone : ignorée dans un dépôt git
        K = os.path.join(w, "K")
        X2 = _vrai_depot_fabrique(racine, os.path.join(w, "X2"),
                                  {B.NOM_DE_LA_MARQUE_JETABLE: os.path.realpath(w) + os.sep + "K\n"})
        _git(w, "clone", "-q", X2, K)
        r = _refuse(B, K)
        ok("P7c clone dont la marque est ENGAGÉE à sa racine, au bon chemin : non jetable, refus",
           os.path.isfile(os.path.join(K, B.NOM_DE_LA_MARQUE_JETABLE)) and B.racine_jetable(K)[0] is False
           and r is not None and "NON DÉCLARÉE JETABLE" in r, (B.racine_jetable(K), r))
        # P7d : cp -r d'une racine jetable sans git → la marque nomme l'ancienne racine
        J0 = _copie_jetable(racine)
        J1 = os.path.join(w, "J1")
        try:
            shutil.copytree(J0, J1)
            r = _refuse(B, J1)
            ok("P7d copie (cp -r) d'une racine jetable : la marque nomme l'ancienne, refus", B.racine_jetable(J0)[0] is True
               and B.racine_jetable(J1)[0] is False and r is not None and "NON DÉCLARÉE JETABLE" in r,
               (B.racine_jetable(J1), r))
        finally:
            shutil.rmtree(J0, ignore_errors=True)
        # P7e : un dépôt NEUF non déclaré ; déclarer son sous-dossier → refus, et le dépôt reste non jetable
        G = os.path.join(w, "G")
        os.makedirs(os.path.join(G, "sous"))
        _git(G, "init", "-q")
        r = None
        try:
            B.declarer_une_racine_jetable(os.path.join(G, "sous"))
        except B.LargeurDEssaiRefusee as ex:
            r = str(ex)
        ok("P7e déclarer le sous-dossier d'un dépôt neuf : refus, le dépôt n'est PAS marqué", r is not None
           and B.racine_jetable(G)[0] is False, (r, B.racine_jetable(G)))
    finally:
        shutil.rmtree(w, ignore_errors=True)


def _trier(M, d, lignes, cond=(("gain_net_euros_70", ">", 0.0),)):
    """Lance `main` de TRIER sur la racine `d` (seuils et tableaux déjà écrits), lectures du critère, des résultats et
    de la frontière remplacées comme en E5. ①lancer ②P8, P9, E11 ③modules, racine, lignes, critère ④`d` porte les seuils
    ⑤(code, fichier écrit ?, sortie, lignes écrites) ⑥sys.argv, sortie capturée ⑦— ⑧le vrai `main`, ses gardes comprises
    ⑨— ⑩écrit TRI.csv sous `d` ⑪rend. [rend: 4] [sort: non]"""
    import contextlib
    import csv
    import io
    T = M["T"]
    f_out = os.path.join(d, "TRI.csv")
    if os.path.exists(f_out):
        os.remove(f_out)
    av = (T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv)
    T.lire_le_critere = lambda r: (list(cond), T.STATUT_PROVISOIRE, "épreuve")
    T.lire_les_resultats = lambda f, c: lignes
    T.frontiere_attendue = lambda r, l: "2019-01-02"
    sys.argv = ["TRIER", d, f_out, os.path.join(d, "R.csv")]
    tampon = io.StringIO()
    try:
        with contextlib.redirect_stdout(tampon):
            code = T.main()
    finally:
        T.lire_le_critere, T.lire_les_resultats, T.frontiere_attendue, sys.argv = av
    ecrites = list(csv.DictReader(open(f_out, encoding="utf-8"))) if os.path.exists(f_out) else []
    return code, os.path.exists(f_out), tampon.getvalue(), ecrites


def p8(M, racine):
    """P8 — la garde de TRIER (lot C9a ; C9-20, résiduel « tri le même jour qu'une fuite ») : une largeur d'ESSAI dans une
    racine NON déclarée jetable → ARRÊT, rien d'écrit ; la même, posée dans une racine déclarée → tri ; une COPIE (cp -r)
    de cette racine → ARRÊT ; une vraie largeur chiffrée sans marque, racine non déclarée → tri (la production).
    ①éprouver ②main ③M, racine ④— ⑤aucune ⑥`_trier` ⑦— ⑧la marque dit à TRIER s'il tourne dans une copie ⑨— ⑩écrit sous
    /tmp ⑪rend. [rend: 0] [sort: non]"""
    B, CT = M["B"], M["CT"]
    lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="3")
              for i in range(3)]
    texte_essai = ("%.2f" % B.LARGEUR_D_ESSAI).replace(".", ",")
    for nom, poser, declarer, attendu in (
            ("largeur d'essai SANS marque, racine NON déclarée", texte_essai, False, (1, False)),
            ("vraie largeur 0,50 sans marque, racine NON déclarée (la production)", "0,50", False, (0, True))):
        d = _copie_jetable(racine, declarer=declarer)
        try:
            _poser_la_valeur(os.path.join(d, SEUILS_REL), poser)
            code, ecrit, sortie, _l = _trier(M, d, lignes)
            ok("P8 %s : code %d, %s" % (nom, attendu[0], "écrit" if attendu[1] else "rien d'écrit"),
               (code, ecrit) == attendu and (code == 0 or "NON déclarée jetable" in sortie),
               "%r %s" % ((code, ecrit), sortie.strip().splitlines()[-1:] if sortie.strip() else ""))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    d = _copie_jetable(racine)
    w = tempfile.mkdtemp(prefix="largeur_essai_copie_")
    try:
        B.poser_une_largeur_d_essai(d)
        code, ecrit, sortie, _l = _trier(M, d, lignes)
        ok("P8 largeur d'essai POSÉE dans une racine déclarée : tri, code 0", (code, ecrit) == (0, True),
           sortie.strip().splitlines()[-1:])
        cp = os.path.join(w, "copie")
        shutil.copytree(d, cp)
        code, ecrit, sortie, _l = _trier(M, cp, lignes)
        ok("P8 copie (cp -r) de cette racine : la marque nomme l'autre, ARRÊT, rien d'écrit",
           (code, ecrit) == (1, False) and "NON déclarée jetable" in sortie, sortie.strip().splitlines()[-1:])
    finally:
        shutil.rmtree(d, ignore_errors=True)
        shutil.rmtree(w, ignore_errors=True)


def p9(M, racine):
    """P9 — SC-1 : `largeur_pour_une_epreuve` rend la VRAIE largeur sans rien poser quand la ligne est chiffrée (après
    `--fixer-la-largeur`), pose la largeur d'essai quand elle attend (et TRIER trie), refuse une seconde pose et une
    racine non déclarée. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥copies « 0,50 » (source sans marque) et « EN ATTENTE »
    ⑦probabilité ⑧SC-1 du superviseur : les cinq appelants passent par elle ⑨— ⑩écrit sous /tmp ⑪rend.
    [rend: 0] [sort: non]"""
    B, CT = M["B"], M["CT"]

    def appel(d):
        """①appeler ②P9 ③racine ④— ⑤(valeur, refus) ⑥rattrape tout (une exception est un résultat ici) ⑦— ⑧— ⑨— ⑩peut
        écrire ⑪rend. [rend: 2] [sort: non]"""
        try:
            return B.largeur_pour_une_epreuve(d), None
        except Exception as ex:  # noqa: BLE001 — le refus attendu ET toute autre erreur sont des résultats
            return None, "%s: %s" % (type(ex).__name__, ex)
    d = _copie_jetable(racine)
    try:
        _poser_la_valeur(os.path.join(d, SEUILS_REL), "0,50")
        h0 = _sha(os.path.join(d, SEUILS_REL))
        v, r = appel(d)
        ok("P9 ligne CHIFFRÉE (0,50, source sans marque) : rend 0,5, rien n'est posé", v == 0.5 and r is None
           and _sha(os.path.join(d, SEUILS_REL)) == h0 and B.largeur_d_essai_presente(d)[0] is False, (v, r))
    finally:
        shutil.rmtree(d, ignore_errors=True)
    d = _copie_jetable(racine)
    try:
        v, r = appel(d)
        lignes = [_ligne_tri(CT, id_version="V%d" % i, empreinte_des_reglages="e%d" % i, versions_dans_l_essai="3")
                  for i in range(3)]
        code, ecrit, sortie, _l = _trier(M, d, lignes)
        ok("P9 ligne « EN ATTENTE », racine déclarée : pose la largeur d'essai, TRIER trie", v == B.LARGEUR_D_ESSAI
           and r is None and B.largeur_d_essai_presente(d)[0] is True and (code, ecrit) == (0, True),
           (v, r, code, sortie.strip().splitlines()[-1:]))
        v2, r2 = appel(d)
        ok("P9 seconde demande sur la même copie : refus (double pose)", v2 is None and r2 is not None
           and "DÉJÀ une largeur d'essai" in r2, r2)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    d = _copie_jetable(racine, declarer=False)
    try:
        v, r = appel(d)
        ok("P9 ligne « EN ATTENTE », racine NON déclarée : refus", v is None and r is not None
           and "NON DÉCLARÉE JETABLE" in r, r)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _tableau(chemin, strategie, essai, tp, rangs=None):
    """Écrit un tableau des variables de déclinaison (format de DECLINER) : objectif variable, stop, durée, univers fixes
    d'une valeur. ①fabriquer ②E11 ③chemin, stratégie, essai, valeurs de tp (texte « 2;3;4 ») ④— ⑤aucune ⑥csv ⑦pourcents
    ⑧les versions d'un essai = le produit des valeurs ⑨— ⑩écrit ⑪rend. [rend: 0] [sort: non]"""
    import csv
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w_ = csv.writer(f, lineterminator="\n")
        w_.writerow(["strategie", "essai", "parametre", "valeur_fiche", "valeurs_a_essayer", "unite", "jouable", "raison",
                     "valide_par", "prepare_le"])
        for p, vf, va in (("tp", tp.split(";")[0], tp), ("sl", "2", "2"), ("horizon", "5", "5"),
                          ("univers", "TTE", "TTE")):
            w_.writerow([strategie, essai, p, vf, va, "", "OUI", "épreuve", "Jean-Luc le 05-12-2026", "2026-12-05 05h00"])


def e11(M, racine):
    """E11 — C9-21, option 2 d'A-1309 (lot C9a) : un essai trié doit rejouer TOUTES les versions des autres essais
    déclarés de la même stratégie, sinon TRIER s'arrête. Cas du RELU de Cowork : un 2e essai de 3 versions DIFFÉRENTES
    d'une idée qui en a déjà 3 ; sa version à p70 = 0,20 passerait la barre 1/3 = 0,333 de son essai, elle échouerait
    à 1/6 = 0,1667 → ARRÊT. ①éprouver ②main ③M, racine ④— ⑤aucune ⑥tableaux fabriqués au dossier des déclinaisons ;
    `_trier` ; (g) le VRAI tableau d'IND-001-RETEST E01 (R-732) recopié sous E02, entier puis amputé ⑦versions ⑧A-781 :
    N = versions ESSAYÉES de l'idée ⑨— ⑩écrit sous /tmp ⑪rend. [rend: 0] [sort: non]"""
    T, CT = M["T"], M["CT"]
    dos = lambda d: os.path.join(d, T.DOSSIER_DES_DECLINAISONS)  # noqa: E731
    nom = lambda e: T.PREFIXE_DES_DECLINAISONS + "S_%s.csv" % e  # noqa: E731

    def lignes_de(essai, n, p70s=None):
        """①lignes de résultats ②E11 ③essai, nombre, p70 ④— ⑤liste ⑥_ligne_tri ⑦— ⑧— ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
        return [_ligne_tri(CT, id_version="S-%s-%04d" % (essai, i), essai=essai, empreinte_des_reglages="%s%d" % (essai, i),
                           versions_dans_l_essai=str(n), p70=(p70s or {}).get(i, "0.001")) for i in range(n)]
    cas = (("a", {"E01": "2;3;4", "E02": "2;3;4;5"}, "E02", 4, None, 0, "E02 rejoue les 3 versions d'E01 et en ajoute une : tri"),
           ("b", {"E01": "2;3;4", "E02": "5;6;7"}, "E02", 3, {0: "0.20"}, 1,
            "E02 de 3 versions DIFFÉRENTES (dont p70 = 0,20) d'une idée qui en a déjà 3 : ARRÊT, rien d'écrit"),
           ("c", {"E01": "2;3;4", "E02": "2;3;4;5"}, "E01", 3, None, 1, "trier E01 seul quand E02 l'englobe : ARRÊT"),
           ("d", {"E01": "2;3;4"}, "E03", 3, None, 1, "un essai trié SANS tableau, quand E01 est déclaré : ARRÊT"),
           ("f", {"E01": "2;3;4"}, "E01", 3, None, 0, "un seul essai déclaré, le trié (IND-001-RETEST aujourd'hui) : tri"))
    for code_cas, tableaux, trie, n, p70s, attendu, libelle in cas:
        d = _copie_jetable(racine)
        try:
            _poser_la_valeur(os.path.join(d, SEUILS_REL), "0,50")
            for e, tp in tableaux.items():
                _tableau(os.path.join(dos(d), nom(e)), "S", e, tp)
            code, ecrit, sortie, ecrites = _trier(M, d, lignes_de(trie, n, p70s))
            ok("E11%s %s" % (code_cas, libelle), code == attendu and ecrit == (attendu == 0)
               and (attendu == 0 or "ARRÊT (E4-2, A-781)" in sortie),
               "code %d ; %s ; retenues %s" % (code, " | ".join(l for l in sortie.splitlines() if "ARRÊT" in l)[:220],
                                              [l["id_version"] for l in ecrites]))
        finally:
            shutil.rmtree(d, ignore_errors=True)
    # (g) le VRAI tableau d'IND-001-RETEST (sans stop, « aucune », quand jouer : la normalisation réelle)
    vrai = os.path.join(racine, T.DOSSIER_DES_DECLINAISONS, T.PREFIXE_DES_DECLINAISONS + "IND-001-RETEST_E01.csv")
    d = tempfile.mkdtemp(prefix="e42_e11_")
    try:
        import DECLINER_LES_STRATEGIES as DL
        os.makedirs(dos(d))
        brut = open(vrai, encoding="utf-8").read()
        shutil.copy(vrai, os.path.join(dos(d), os.path.basename(vrai)))
        n_vrai = len(DL.decliner(DL.lire_tableau(vrai))[1])
        e02 = os.path.join(dos(d), T.PREFIXE_DES_DECLINAISONS + "IND-001-RETEST_E02.csv")
        open(e02, "w", encoding="utf-8").write(brut.replace("IND-001-RETEST,E01,", "IND-001-RETEST,E02,"))
        m_entier = T.essais_de_l_idee_non_rejoues(d, "IND-001-RETEST", ["E02"], n_vrai)
        import csv as _csv
        lig = list(_csv.DictReader(open(e02, encoding="utf-8")))
        tp = next(l for l in lig if l["parametre"] == "tp")
        tp["valeurs_a_essayer"] = ";".join(tp["valeurs_a_essayer"].split(";")[1:])
        with open(e02, "w", encoding="utf-8", newline="") as f:
            w_ = _csv.DictWriter(f, fieldnames=list(lig[0]), lineterminator="\n")
            w_.writeheader()
            w_.writerows(lig)
        n_ampute = len(DL.decliner(DL.lire_tableau(e02))[1])
        m_ampute = T.essais_de_l_idee_non_rejoues(d, "IND-001-RETEST", ["E02"], n_ampute)
        ok("E11g VRAI tableau d'IND-001-RETEST E01 (%d versions) recopié sous E02 : rien n'arrête ; E02 sans son premier "
           "objectif (%d versions) : ARRÊT" % (n_vrai, n_ampute), m_entier == [] and len(m_ampute) == 1
           and "n'est pas rejoué" in m_ampute[0] and n_ampute < n_vrai, (m_entier, m_ampute[:1]))
    finally:
        shutil.rmtree(d, ignore_errors=True)


# LA VRAIE LIGNE D'E12 (R-732) : la version RAB-IND-001-RETEST-E01-0897, recopiée TELLE QUELLE du bloc de tranche de
# RepABT13 (passage GitHub 50079280237, tranches de la mesure 50092219395 ; lue le 17-12-2026 par un programme hors
# dépôt qui décode les blocs « BLOC DE TRANCHE ») : l'une des 21 versions à p70 VIDE, gain des 70 % positif et zéro type
# de marché perdant que l'économètre (passe 5 des experts, 17-12-2026) a trouvées rangées sous « p70 < 1/N ».
LIGNE_REELLE_E12 = json.loads('{"aplatissement_70": "7.9131777706153503", "asymetrie_70": "0.058456862019471811", "bareme": "REEL", "cours_joues": "temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv", "embargo_seances": "21", "empreinte_de_la_fiche": "1d6982a91b76ed86", "empreinte_des_cours": "5aba94e9f07739dc", "empreinte_des_reglages": "30a31d63700b8b1b", "empreinte_du_bareme": "bde438d9b95e6d8d", "essai": "E01", "fin_ecrite_dans_la_fiche": "2018-05-11", "frontiere_70_30": "2012-11-02", "gain_net_euros": "352846.63", "gain_net_euros_70": "287574.59", "gain_net_euros_70_apres_coup_BAISSE_AGITEE": "0.00", "gain_net_euros_70_apres_coup_BAISSE_CALME": "-174839.14", "gain_net_euros_70_apres_coup_HAUSSE_AGITEE": "3654.46", "gain_net_euros_70_apres_coup_HAUSSE_CALME": "458759.28", "gain_net_euros_70_apres_coup_INCONNU": "0.00", "gain_net_euros_70_jour_meme_BAISSE_AGITEE": "0.00", "gain_net_euros_70_jour_meme_BAISSE_CALME": "0.00", "gain_net_euros_70_jour_meme_HAUSSE_AGITEE": "0.00", "gain_net_euros_70_jour_meme_HAUSSE_CALME": "287574.59", "gain_net_euros_70_jour_meme_INCONNU": "0.00", "gain_net_euros_a_part_fin_des_donnees": "-372326.46", "horizon": "aucune", "id_version": "RAB-IND-001-RETEST-E01-0897", "operations": "268", "operations_70": "268", "operations_70_apres_coup_BAISSE_AGITEE": "0", "operations_70_apres_coup_BAISSE_CALME": "24", "operations_70_apres_coup_HAUSSE_AGITEE": "1", "operations_70_apres_coup_HAUSSE_CALME": "243", "operations_70_apres_coup_INCONNU": "0", "operations_70_au_dela_de_l_alerte": "77", "operations_70_jour_meme_BAISSE_AGITEE": "0", "operations_70_jour_meme_BAISSE_CALME": "0", "operations_70_jour_meme_HAUSSE_AGITEE": "0", "operations_70_jour_meme_HAUSSE_CALME": "268", "operations_70_jour_meme_INCONNU": "0", "operations_70_retirees_par_la_purge": "0", "operations_a_part_fin_des_donnees": "9", "p70": "", "p_action_au_hasard_70": "0.385", "p_hasard_70": "", "p_revente_au_hasard_70": "0.075", "periode_debut": "2000-01-03", "periode_fin": "2012-08-22", "placements_log10_hasard_70": "", "raison_e4_2_70": "p70 : période de 3230 jours pour des blocs de 2991 jours : moins de 5 blocs, le calcul n\'a pas de sens ; hasard : 49949 opération(s) dans une grappe non placée faute d\'actions permises : en 1000 essais, aucun tirage d\'actions toutes permises (dans l\'indice) aux jours de leu", "raison_effet_70": "", "raison_origine_du_gain_70": "", "reussite_pourcents_exacte": "96.641791", "reussite_pourcents_exacte_70": "96.641791", "seances_de_la_courbe_70": "3260", "sharpe_par_seance_70": "0.0019322639720382464", "sl": "sans stop", "strategie": "RAB-IND-001-RETEST", "tirages_action_au_hasard_70": "199", "tirages_hasard_70": "", "tirages_revente_au_hasard_70": "199", "tp": "0.03", "types_de_marche_figes": "TYPES DE MARCHÉ FIGÉS : donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION_A_BLANC.csv @ e4ca113b81d1d973", "types_perdants_70": "0", "univers": "COMPOSITION DU JOUR", "versions_dans_l_essai": "3150"}')


def e12(M, racine):
    """E12 — CONDITION 4 DE L'ÉCONOMÈTRE (passe 5 des experts, 17-12-2026 ; A-1518) : une moitié d'E4-2 NON MESURÉE se
    compte sous la barre « non mesurable », jamais sous la barre chiffrée qu'elle n'a pas affrontée.
    ① RÔLE — Éprouver la barre notée par `TRIER_LES_VARIANTES.passe_le_critere`. ② CONTEXTE D'APPEL — `main`
    (« --seule=E12 » pour un sabotage). ③ ENTRÉE — M (modules), racine. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune
    valeur. [rend: 0] ⑥ TRAITEMENT — E12a la VRAIE ligne (LIGNE_REELLE_E12, p70 vide, gain > 0, 0 type perdant) sous
    N = 3 150 et la largeur 0,5 de la mesure → ne passe pas, non mesurable, barre « non mesurable » · E12b témoin : la
    même ligne, p70 0,03 (mesurée, ≥ 1/N) → barre « p70 < 1/N » · E12c p70 sous 1/N, jour au hasard vide → barre
    « filtre large », INCHANGÉE · E12d témoin : jour au hasard mesuré 0,6 ≥ largeur → « filtre large » ·
    E12e gain négatif ET p70 vide → « gain (critère du tri) » : la première barre qui écarte reste.
    ⑦ UNITÉ — probabilités, euros. ⑧ POURQUOI — Économètre, passe 5 : « 21 p70 vide […] rangées sous une barre chiffrée
    qu'elles n'ont jamais affrontée » ; « épreuve sabotée qui rougit au retour en arrière » (sabotages E12 de SABOTAGES).
    ⑨ CE QUI CLOCHE — Les non-mesurables des barres E4-3, gain et filtre large restent comptées sous ces barres (ordre
    du jugement, « cela se défend » selon le même expert pour E4-3 et le gain ; pour le filtre large, S-BEB27 des
    propriétés de la chaîne attend « toutes écartées au filtre large » sous DÉL-D38 : à trancher à part, A-1518). ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    T, CT = M["T"], M["CT"]
    cond = [("gain_net_euros_70", ">", 0.0)]
    b = {"N": 3150, "largeur": 0.5}

    def barre_de(ligne):
        """①la barre notée ②E12 ③ligne ④— ⑤(passe, non mesurable, barre) ⑥passe_le_critere ⑦— ⑧— ⑨— ⑩— ⑪rend.
        [rend: 1] [sort: non]"""
        barre = []
        passe, nm, _ = T.passe_le_critere(ligne, cond, b, barre)
        return passe, nm, barre
    reel = dict(LIGNE_REELLE_E12)
    obtenu = barre_de(reel)
    ok("E12a vraie ligne RAB-IND-001-RETEST-E01-0897 (p70 vide) → barre « non mesurable »",
       obtenu == (False, True, [T.BARRE_NON_MESURABLE]), repr(obtenu))
    obtenu = barre_de(dict(reel, p70="0.03"))
    ok("E12b témoin : la même ligne, p70 0,03 mesurée → barre « p70 < 1/N »",
       obtenu == (False, True, [T.BARRE_P70]), repr(obtenu))
    obtenu = barre_de(_ligne_tri(CT, p70="0.0001", p_hasard_70="", tirages_hasard_70="", versions_dans_l_essai="3150"))
    ok("E12c p70 sous 1/N, jour au hasard vide → barre « filtre large », INCHANGÉE (S-BEB27 l'attend ; ⑨)",
       obtenu == (False, True, [T.BARRE_FILTRE_LARGE]), repr(obtenu))
    obtenu = barre_de(_ligne_tri(CT, p70="0.0001", p_hasard_70="0.6", versions_dans_l_essai="3150"))
    ok("E12d témoin : jour au hasard mesuré 0,6 ≥ largeur → barre « filtre large »",
       obtenu == (False, False, [T.BARRE_FILTRE_LARGE]), repr(obtenu))
    obtenu = barre_de(dict(reel, gain_net_euros_70="-10.00"))
    ok("E12e gain négatif et p70 vide → la première barre, « gain (critère du tri) », reste",
       obtenu == (False, True, [T.BARRE_GAIN]), repr(obtenu))


EPREUVES = {"E1": e1, "E2": e2, "E3": e3, "E4": e4, "E5": e5, "E6": e6, "E7": e7, "E8": e8, "E9": e9, "E10": e10,
            "M1": m1, "E11": e11, "P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5, "P6": p6, "P7": p7, "P8": p8, "P9": p9,
            "E12": e12}

# LES SABOTAGES (superviseur §5) : (épreuve, fichier, texte exact, remplacement, nom). Chacun doit faire rougir
# son épreuve, sur une copie.
SABOTAGES = [
    # CONDITION 4 DE L'ÉCONOMÈTRE (A-1518) : le retour en arrière, moitié par moitié, doit faire rougir E12
    ("E12", "programmes/TRIER_LES_VARIANTES.py",
     "        _premiere_barre(barre, BARRE_NON_MESURABLE)\n    elif _C2.juger_la_barre(p70",
     "    elif _C2.juger_la_barre(p70", "p70 vide de nouveau rangée sous « p70 < 1/N »"),
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", 'return ("PASSE" if p < seuil else "BLOQUE"), ""',
     'return ("PASSE" if p <= seuil else "BLOQUE"), ""', "< devient <= dans juger_la_barre"),
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", '    if rendu["operations_sans_achat_termine"]:\n        return fin(',
     '    if False:\n        return fin(', "garde A-1128 ôtée de mesurer_le_hasard"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '    ops70 = c.get("operations_70") or []\n    net_resume',
     '    ops70 = list(jugees)\n    net_resume', "toutes les opérations au lieu des 70 %"),
    # lot des manques du juge (05-12-2026) : origine_du_gain_70 et effet_des_70 portent les mêmes trois lignes ; l'ancre
    # s'allonge jusqu'à « net_resume », propre à `condition_e4_2_70` (même sens)
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '    jugees = mod_jug.operations_au_gain_juge(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70 = c.get("operations_70") or []\n    net_resume',
     '    jugees = list(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70 = c.get("operations_70") or []\n    net_resume', "gain sans glissement"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", "probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / n_versions if",   # recalé le 25-12-2026 (A-1656)
     "probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / 16 if", "seuil 1/16 au lieu de 1/N"),
    ("E3", "programmes/JOUER_LES_VERSIONS.py", "_C2.mecanique_du_tirage(J, cours_du_jeu,", "_C2.mecanique_du_tirage(J, cours,",
     "cours entiers au lieu des cours coupés"),
    ("E4", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "mod_pos, lecture, bareme, recu,", "mod_pos, lecture, bareme, None,",
     "reçu perdu par la mécanique"),
    ("E5", "programmes/TRIER_LES_VARIANTES.py", "    if largeur is None:\n        print(\"ARRÊT (E4-2)",
     "    if largeur is None and False:\n        print(\"ARRÊT (E4-2)", "largeur en attente non arrêtée"),
    ("E6", "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv", "\nhasard_filtre_large_70,", "\nX_hasard_filtre_large_70,",
     "ligne de seuil retirée (clé inconnue)"),
    ("E6", "programmes/CONTRATS_DES_FICHIERS.py", '"refutation_borne_haute",\n                              "hasard_filtre_large_70")',
     '"refutation_borne_haute")', "clé retirée du contrat"),
    ("E7", "programmes/JOUER_LES_VERSIONS.py", "    import MODULE_CONTROLE_2_DU_HASARD as _C2\n",
     "    import MODULE_CONTROLE_2_DU_HASARD as _C2\n    import TRIER_LES_VARIANTES as _T_SABOTAGE  # noqa\n",
     "un import de plus dans JOUER"),
    ("E8", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if colonne == SANS_FILTRE:\n        return list(candidats)\n",
     "    if colonne == SANS_FILTRE:\n        return [i for i in candidats if C2_SABOTAGE.juger_la_barre(e4_par_version[i]"
     "['p_hasard70'], e4_par_version[i]['tirages_hasard70'], 1.0)[0] == 'PASSE']\n",
     "« aucun » codé L = 1"),
    ("E9", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "key=lambda L: (comptes[L][\"V\"], float(L)))",
     "key=lambda L: (comptes[L][\"V\"], -float(L)))", "égalité → la plus étroite"),
    ("E10", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "memoire.setdefault((tp, sl, h, bareme), {})",
     "memoire.setdefault((tp, sl, bareme), {})", "clé de mémoire sans l'horizon"),
    # L'ÉCRIVAIN DE LA LARGEUR D'ESSAI (lot essai-largeur, 05-12-2026 ; superviseur R-759 du 05-12-2026, §3)
    ("P2", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if os.path.islink(chemin):\n        raise LargeurDEssaiRefusee(",
     "    if False:\n        raise LargeurDEssaiRefusee(", "garde du lien symbolique ôtée (①-1)"),
    ("P2", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if os.stat(chemin).st_nlink > 1:",
     "    if False:", "garde du lien dur ôtée (①-1)"),
    ("P2", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if os.path.commonpath([reel_r, reel_f]) != reel_r:",
     "    if False:", "garde du chemin réel ôtée (①-1)"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if commun and du_sommet["valeur"] == du_banc["valeur"]:\n            raise LargeurDEssaiRefusee(',
     '        if False:\n            raise LargeurDEssaiRefusee(', "garde du dépôt commun ôtée (①-2)"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if commun and du_sommet["valeur"] == du_banc["valeur"]:\n            raise LargeurDEssaiRefusee(',
     '        if commun:\n            raise LargeurDEssaiRefusee(', "adresse du banc ignorée (la RG serait refusée)"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     'code, sortie, err = TR.lancer_git(racine, ["rev-parse", "--show-toplevel"])',
     'code, sortie, err = 1, b"", "not a git repository"', "rev-parse ignoré (le dépôt n'est jamais vu)"),
    ("P4", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "startswith(VALEUR_EN_ATTENTE):\n        raise LargeurDEssaiRefusee(",
     "startswith(VALEUR_EN_ATTENTE) and False:\n        raise LargeurDEssaiRefusee(", "pose par-dessus un nombre (①-3)"),
    ("P4", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if len(rangs) != 1:\n        raise LargeurDEssaiRefusee(",
     "    if not rangs:\n        raise LargeurDEssaiRefusee(", "ligne doublée acceptée (①-3)"),
    ("P4", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "            or any(abs(float(valeur) - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE):",
     "            or False:", "valeur candidate acceptée (②)"),
    ("P1", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "LARGEUR_D_ESSAI = 0.45\n", "LARGEUR_D_ESSAI = 0.5\n",
     "largeur d'essai = la candidate 0,50 (garde-fou au chargement)"),
    ("P1", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "    if source.startswith(MARQUE_DE_LA_LARGEUR_D_ESSAI):\n        return True, texte",
     "    if False:\n        return True, texte", "marque ignorée par largeur_d_essai_presente"),
    ("P6", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "    if valeur is not None and not any(abs(valeur - L) < 1e-12 for L in LARGEURS_DU_FILTRE_LARGE):",
     "    if False:", "valeur hors des candidates ignorée par largeur_d_essai_presente"),
    ("P5", "programmes/ENCHAINER_LA_MOULINETTE.py", '\nif __name__ == "__main__":',
     '\ndef _sabotage_p5(r):\n    import BANC_DES_STRATEGIES_SIMULEES as B_\n    B_.poser_une_largeur_d_essai(r)\n\n\n'
     'if __name__ == "__main__":', "un appel de l'écrivain d'essai ajouté dans ENCHAINER"),
    # LOT C9a (05-12-2026 ; RELU de Cowork 949295b93 ; superviseur R-759 SUPERVISEUR_C9.md) — chacun doit mordre
    ("E2", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "TIRAGES_DU_FILTRE_LARGE = 199\n",
     "TIRAGES_DU_FILTRE_LARGE = 19\n", "N3 (C9-22) 199 tirages → 19, résolution 1/20 = 0,05"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '            cases[contrat.COLONNE_TIRAGES_HASARD_70] = int(m["tirages"])',
     '            cases[contrat.COLONNE_TIRAGES_HASARD_70] = int(mod_c2.TIRAGES_DU_FILTRE_LARGE)',
     "N5 (C9-22) tirages écrits = la constante, pas le compte exploité"),
    ("E3", "programmes/JOUER_LES_VERSIONS.py", "    fin = min(cal[i_der], periode_jouee[1])", "    fin = periode_jouee[1]",
     "N1 (C9-24) période des signaux non bornée par la frontière 70/30"),
    ("E3", "programmes/JOUER_LES_VERSIONS.py", "    i_der = i_f - int(embargo or 0) - 1", "    i_der = i_f - 1",
     "N2 (C9-24) embargo ignoré dans la période des signaux"),
    ("M1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", "        return juge.achat_admis(v, cours[v], j, lecture)",
     "        return True", "N4 (C9-23) règle d'achat neutralisée dans la mécanique du tirage"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '    if jetable is not True:\n        raise LargeurDEssaiRefusee("racine %s NON DÉCLARÉE JETABLE',
     '    if False:\n        raise LargeurDEssaiRefusee("racine %s NON DÉCLARÉE JETABLE',
     "(C9-20) déclaration ignorée par l'écrivain : cas A, C, D, H écrits"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "        if code_h == 0:", "        if False:",
     "(C9-20) un dépôt qui porte déjà un commit (vrai clone) se déclare jetable"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "        marque, attendu = os.path.join(dossier_git, NOM_DE_LA_MARQUE_JETABLE), sommet",
     "        marque, attendu = os.path.join(racine, NOM_DE_LA_MARQUE_JETABLE), sommet",
     "(C9-20) marque lue à la racine d'un dépôt git (engagée, elle voyagerait par clone)"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py", "    if lu != attendu:", "    if False:",
     "(C9-20) chemin porté par la marque non confronté (une copie cp -r hériterait)"),
    ("P7", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if os.path.realpath(racine) != sommet:\n            raise LargeurDEssaiRefusee("%s est un SOUS-DOSSIER',
     '        if False:\n            raise LargeurDEssaiRefusee("%s est un SOUS-DOSSIER',
     "(C9-20) déclarer un sous-dossier marque le dépôt entier"),
    ("P3", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     '        if os.path.realpath(racine) != sommet:\n            return False, "%s est un SOUS-DOSSIER',
     '        if False:\n            return False, "%s est un SOUS-DOSSIER',
     "(C9-20) un sous-dossier d'un dépôt déclaré passe pour jetable"),
    ("P8", "programmes/TRIER_LES_VARIANTES.py", "        if essai_l is None or jetable is not True:", "        if False:",
     "(C9-20) garde de TRIER ôtée : largeur d'essai triée hors racine jetable"),
    ("P9", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "    if lu is not None:\n        return lu\n    return poser_une_largeur_d_essai(racine)\n",
     "    return poser_une_largeur_d_essai(racine)\n", "(SC-1) la fonction pose toujours, même sur une ligne chiffrée"),
    ("P9", "programmes/BANC_DES_STRATEGIES_SIMULEES.py",
     "        return lu\n    return poser_une_largeur_d_essai(racine)\n", "        return lu\n    return lu\n",
     "(SC-1) la fonction ne pose jamais : TRIER s'arrête sur « EN ATTENTE »"),
    ("E11", "programmes/TRIER_LES_VARIANTES.py", "    if non_rejoues:\n", "    if False:\n",
     "(C9-21, option 2) garde « un essai rejoue les versions déjà essayées » ôtée : p70 = 0,20 retenue sous 1/3"),
    ("P5", "programmes/ENCHAINER_LA_MOULINETTE.py", '\nif __name__ == "__main__":',
     '\ndef _sabotage_p5b(r):\n    import BANC_DES_STRATEGIES_SIMULEES as B_\n    B_.declarer_une_racine_jetable(r)\n\n\n'
     'if __name__ == "__main__":', "(C9a) une déclaration jetable ajoutée dans ENCHAINER"),
]


def _tous_les_modules(racine):
    """①importer ②main ③racine ④— ⑤dictionnaire ⑥modules de la racine, banc chargé ⑦— ⑧les sabotages ⑨— ⑩sys.path
    ⑪rend. [rend: 1] [sort: non]"""
    M = _modules(racine)
    import BANC_DES_STRATEGIES_SIMULEES as B
    import JOUER_LES_VERSIONS as JV
    import TRIER_LES_VARIANTES as T
    import CONTRATS_DES_FICHIERS as CT
    if "C2_SABOTAGE" not in vars(B):
        B.C2_SABOTAGE = M["C"]
    M.update(B=B, JV=JV, T=T, CT=CT, MB=B._charger(racine))
    return M


def saboter(racine):
    """Chaque sabotage sur une copie, dans un sous-processus : son épreuve doit rougir. ①saboter ②main ③racine ④—
    ⑤aucune ⑥copier programmes/, donnees/ (fichiers lus), tests/temoins ; remplacer UNE fois ; lancer --seule=E
    ⑦— ⑧R-731 ⑨— ⑩écrit, efface ⑪rend ; chaque sous-processus borné à 300 s. [rend: 0] [sort: non]"""
    for (ep, fichier, avant, apres, nom) in SABOTAGES:
        tmp = tempfile.mkdtemp(prefix="e42_sab_")
        try:
            for d in ("programmes", "donnees", "gouvernance", os.path.join("tests", "temoins")):
                if os.path.isdir(os.path.join(racine, d)):
                    shutil.copytree(os.path.join(racine, d), os.path.join(tmp, d))
            for f in ("emp.py",):
                if os.path.exists(os.path.join(racine, f)):
                    shutil.copy(os.path.join(racine, f), tmp)
            ch = os.path.join(tmp, fichier)
            t = open(ch, encoding="utf-8").read()
            if t.count(avant) != 1:
                ok("SABOTAGE %s (%s) posé" % (ep, nom), False, "texte trouvé %d fois" % t.count(avant))
                continue
            open(ch, "w", encoding="utf-8").write(t.replace(avant, apres))
            q = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), tmp, "--sans-sabotage", "--seule=" + ep],
                               capture_output=True, text=True, timeout=300)
            rouges = [l for l in q.stdout.splitlines() if l.startswith("ROUGE")]
            ok("SABOTAGE %s « %s » → l'épreuve rougit" % (ep, nom), q.returncode != 0 and bool(rouges),
               "code %d ; %s" % (q.returncode, rouges[0][6:80] if rouges else q.stdout[-120:]))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    """①lancer ②main ③argv ④racine ⑤code ⑥épreuves (toutes, ou --seule=E…), sabotages ⑦— ⑧R-734 ⑨— ⑩écrit ⑪sort.
    [rend: 1] [sort: oui]"""
    if len(argv) < 2 or not os.path.isdir(os.path.join(argv[1], "programmes")):
        print("usage : <racine> [--sans-sabotage] [--seule=E1] | <racine> --ecrire-le-temoin <fichier>")
        return 2
    racine = os.path.abspath(argv[1])
    if argv[2:3] == ["--ecrire-le-temoin"]:
        ecrire_le_temoin(racine, argv[3])
        return 0
    seules = [a.split("=", 1)[1] for a in argv[2:] if a.startswith("--seule=")]
    import time
    t0 = time.time()
    try:
        M = _tous_les_modules(racine)
        for nom, f in EPREUVES.items():
            if not seules or nom in seules:
                f(M, racine)
    except Exception as ex:  # R-734 : une épreuve qui n'a pas pu tourner n'est pas verte
        import traceback
        traceback.print_exc()
        print("ROUGE épreuve interrompue : %s: %s" % (type(ex).__name__, ex))
        return 1 if "--sans-sabotage" in argv else 2
    print("ÉPREUVES : %.1f s" % (time.time() - t0))
    if "--sans-sabotage" not in argv:
        saboter(racine)
    print("VERDICT : %s (%d rouge(s))" % ("VERT" if not ECHECS else "ROUGE", len(ECHECS)))
    return 0 if not ECHECS else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
