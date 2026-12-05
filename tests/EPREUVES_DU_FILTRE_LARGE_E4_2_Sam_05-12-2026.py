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
  ligne de seuil, la liste des fichiers du juge, le banc (« aucun », forte dérive) et le programme de la règle.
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
  (long : GitHub, RG et lots). ② E8 joue deux idées réduites du banc (monde de 600 séances) : il éprouve la colonne
  « aucun » et la forte dérive sur un petit monde, pas la valeur de la dérive retenue.
⑩ EFFET — Écrit et efface des dossiers temporaires.
⑪ TERMINAISON — Rend la main ; chaque sous-processus est borné à 300 s.
  [sort: oui]
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ECHECS = []
TEMOIN_E1 = os.path.join("tests", "temoins", "TEMOIN_CONTROLE_2_AVANT_LA_SCISSION_E4_2.json")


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
    ops = [{"valeur": "A", "date_signal": dates[i], "net": 1000.0} for i in (2, 3, 4, 5)] + \
          [{"valeur": "B", "date_signal": dates[i], "net": -1000.0} for i in (12, 13)]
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
        json.dump({"role": "sorties de MODULE_CONTROLE_2_DU_HASARD.controle_2 AVANT la scission d'E4-2, sur le jeu "
                           "figé de cas_du_controle_2 (tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py)",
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
    diff = [a[0] for a, b in zip(cas, tem) if a != b]
    ok("E1a controle_2 : sorties identiques au témoin d'avant la scission", len(cas) == len(tem) and not diff,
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
    ok("E2b p_hasard_70 et 199 tirages écrits", r[CT.COLONNE_P_HASARD_70] != "" and
       r[CT.COLONNE_TIRAGES_HASARD_70] == C.TIRAGES_DU_FILTRE_LARGE, "%r" % (r,))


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
            src = open(os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), encoding="utf-8").read()
            src = src.replace('hasard_filtre_large_70,"EN ATTENTE DU BANC (A-1301)"', 'hasard_filtre_large_70,"%s"' % seuils)
            open(os.path.join(tmp, CT.SEUILS_EN_ATTENTE_DU_REGISTRE), "w", encoding="utf-8").write(src)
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
    ok("E6b PBO lisible (0,30), largeur refusée tant qu'elle attend",
       J.seuil_de_la_loi(t, "surapprentissage_maximum")[0] == 0.3 and C.largeur_du_filtre_large(racine)[0] is None)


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


EPREUVES = {"E1": e1, "E2": e2, "E3": e3, "E4": e4, "E5": e5, "E6": e6, "E7": e7, "E8": e8, "E9": e9, "E10": e10}

# LES SABOTAGES (superviseur §5) : (épreuve, fichier, texte exact, remplacement, nom). Chacun doit faire rougir
# son épreuve, sur une copie.
SABOTAGES = [
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", 'return ("PASSE" if p < seuil else "BLOQUE"), ""',
     'return ("PASSE" if p <= seuil else "BLOQUE"), ""', "< devient <= dans juger_la_barre"),
    ("E1", "programmes/MODULE_CONTROLE_2_DU_HASARD.py", '    if rendu["operations_sans_achat_termine"]:\n        return fin(',
     '    if False:\n        return fin(', "garde A-1128 ôtée de mesurer_le_hasard"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '    ops70 = c.get("operations_70") or []\n    net_resume',
     '    ops70 = list(jugees)\n    net_resume', "toutes les opérations au lieu des 70 %"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", '    jugees = mod_jug.operations_au_gain_juge(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70',
     '    jugees = list(ops)\n    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,\n                              rendre_les_operations=True)\n    ops70', "gain sans glissement"),
    ("E2", "programmes/JOUER_LES_VERSIONS.py", "probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / n_versions)",
     "probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / 16)", "seuil 1/16 au lieu de 1/N"),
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
