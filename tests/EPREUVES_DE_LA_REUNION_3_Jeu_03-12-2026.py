#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_REUNION_3 — les gestes de la réunion 3 du plan R505, un cas par geste, puis leurs sabotages.
Écrit le Jeu 03-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais. N'écrit que dans des dossiers
temporaires ; ne joue aucune stratégie ; aucun cours d'avant 2024 n'est lu.

USAGE
    python3 -B tests/EPREUVES_DE_LA_REUNION_3_Jeu_03-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DE_LA_REUNION_3_Jeu_03-12-2026.py --un-cas <CAS> <racine>   (protocole du prouveur)

LE SENS EN TÊTE. La réunion 3 (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160) : U1, VERSER ne change jamais un état en silence
(défaut signalé par le lot R3A) ; U2, JOUER sans déclaration (question 1 du lot R3A : jugement strict, jeu sans
déclaration sur le figé du contrat, dit « AUCUNE ») ; U3, la grille en mode STRICT (exigence 2 du superviseur de la
réunion 2) ; U4, la porte passe à la grille les opérations CONVERTIES (exigence 2) ; U5, l'objet VERDICT composé et
inscrit sur la branche des regards en ajout seul, sans effacer le registre (VERDICT-FICHIER) ; U6, `mesurer` lit
`phase_terminee` par la seule lecture (N17) ; U7, le tri exige un entier ≥ 0 (N19) ; U8, l'horizon 0 : vente le jour
même par `jouer_une_entree`, refus par le jeu (exigence 6) ; U9, une seule composition de la table (exigence 4) ;
U10 (réunion 3 bis, N24 du superviseur R-759 de la réunion 3), VERSER ne retire jamais un élément d'une case en silence.
① RÔLE — Éprouver chaque geste ; puis chaque sabotage doit faire rougir SON cas (R-731).
② CONTEXTE D'APPEL — À la main ; le prouveur des lignes (« --un-cas »).
③ ENTRÉE — la racine d'un dépôt (copie ou arbre de travail ; rien n'y est écrit).
④ CONDITIONS D'ENTRÉE — programmes/, donnees/ et gouvernance/ sous la racine ; git.
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage.
⑥ TRAITEMENT — chaque cas dans un processus neuf ; un sabotage : une copie EN VRAIS FICHIERS de programmes/, le texte
  remplacé (une occurrence exactement), le cas rejoué dans un processus neuf.
⑦ UNITÉ — —
⑧ POURQUOI — R-731, R-732 (U1 sur la VRAIE ligne E2-1 de la grille), R-734.
⑨ CE QUI CLOCHE — U4 éprouve `_apres_le_regard` avec le bilan, k, le jeu et le point mort REMPLACÉS dans le processus :
  il prouve ce que la porte passe à la grille, pas la porte entière (la répétition générale le fait). U5 n'éprouve pas
  l'APPEL de l'écrivain par la porte : il n'est pas branché (ligne VERDICT-FICHIER).
⑩ EFFET — Écrit et efface des dossiers temporaires ; affiche.
⑪ TERMINAISON — Rend la main ; chaque processus fils est borné à 120 s.
"""
import csv
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile


def _passe_e4_2(T, ligne, conditions):
    """Appelle `TRIER_LES_VARIANTES.passe_le_critere` avec les deux barres d'E4-2 (lot essai-e42, 05-12-2026), les cases
    d'E4-2 rendues NEUTRES (p70 = 0, p_hasard_70 = 0 à météo égale, A-1668, sous N = 1 et la largeur 0,5) : cette épreuve
    éprouve d'autres conditions ; E4-2 a ses épreuves (tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py).
    ①appeler ②cette épreuve ③module, ligne, conditions ④— ⑤les trois valeurs de passe_le_critere ⑥copie de la ligne
    ⑦— ⑧la signature a gagné `barres` ⑨— ⑩— ⑪rend. [rend: 3] [sort: non]"""
    return T.passe_le_critere(dict(ligne, p70="0", p_hasard_70="0", tirages_hasard_70="aucun, à météo égale"), conditions,
                              {"N": 1, "largeur": 0.5})


ICI = os.path.dirname(os.path.abspath(__file__))


def _module(racine, nom):
    """Charge un programme de la racine. [rend: 1] [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    return __import__(nom)


def _ops(gains, debut="2030-01-07", pas=3, glissement=True):
    """Des opérations fabriquées, sans chevauchement ; `glissement` : la case `net_glissement_paye` posée (nulle).
    [rend: 1] [sort: non]"""
    d0 = dt.date.fromisoformat(debut)
    r = []
    for i, g in enumerate(gains):
        d = d0 + dt.timedelta(days=i * pas)
        o = {"net": float(g), "date_signal": d.isoformat(), "date_entree": d.isoformat(),
             "date_sortie": (d + dt.timedelta(days=1)).isoformat(), "valeur": "X", "motif": "TP"}
        if glissement:
            o["net_glissement_paye"] = float(g)
        r.append(o)
    return r


def _table(racine):
    J = _module(racine, "MODULE_JUGEMENT")
    return J.table_de_la_loi_et_des_seuils_en_attente(racine)


def u1(racine):
    """U1 — VERSER : un état LU dans le constat qui diffère de la grille ARRÊTE (code 2, rien écrit) ; le même changement
    DÉCLARÉ par la colonne etat passe et se DIT (« ÉTAT CHANGÉ »). Sur la VRAIE ligne E2-1 (R-732), dans une copie.
    [rend: 2] [sort: non]"""
    V, C = _module(racine, "VERSER_LES_FRAGMENTS_DE_LA_GRILLE"), _module(racine, "CONTRATS_DES_FICHIERS")
    t = tempfile.mkdtemp(prefix="reu3_u1_")
    try:
        for d in ("programmes", os.path.dirname(C.GRILLE_R505)):
            os.makedirs(os.path.join(t, d), exist_ok=True)
        for f in ("CONTRATS_DES_FICHIERS.py", "CONTROLER_LA_GRILLE.py", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py"):
            shutil.copyfile(os.path.join(racine, "programmes", f), os.path.join(t, "programmes", f))
        shutil.copyfile(os.path.join(racine, C.GRILLE_R505), os.path.join(t, C.GRILLE_R505))
        lire = lambda: open(os.path.join(t, C.GRILLE_R505), "rb").read()
        avant = lire()
        etat = {l["identifiant"]: l for l in csv.DictReader(open(os.path.join(t, C.GRILLE_R505), encoding="utf-8"),
                                                              delimiter=";")}["E2-1"]["etat"]
        autre = "DÉCIDÉ_NON_BRANCHÉ" if etat == "BRANCHÉ" else "BRANCHÉ"
        mot = "NON BRANCHÉ" if autre == "DÉCIDÉ_NON_BRANCHÉ" else "BRANCHÉ"
        f1 = os.path.join(t, "SANS_ETAT.csv")
        open(f1, "w", encoding="utf-8").write("identifiant;constat\nE2-1;%s — constat de l'épreuve U1\n" % mot)
        dit1 = []
        c1 = V.verser(t, [f1], ecrire=True, dire=dit1.append)
        inchange = lire() == avant
        f2 = os.path.join(t, "AVEC_ETAT.csv")
        open(f2, "w", encoding="utf-8").write("identifiant;etat;constat\nE2-1;%s;constat de l'épreuve U1\n" % autre)
        dit2 = []
        c2 = V.verser(t, [f2], ecrire=False, dire=dit2.append)
        ok = (c1 == 2 and inchange and any("NON DÉCLARÉ" in x for x in dit1)
              and c2 == 0 and any(x.startswith("ÉTAT CHANGÉ") and "E2-1" in x for x in dit2))
        return ok, "sans etat : code %s, grille inchangée %s · avec etat : code %s, dit %s" % (
            c1, inchange, c2, [x for x in dit2 if x.startswith("ÉTAT")][:1])
    finally:
        shutil.rmtree(t, ignore_errors=True)


def u10(racine):
    """U10 — VERSER (N24) : sur la VRAIE ligne E3-GLISSEMENT (R-732), un fragment SANS colonne etat qui réduit la case
    epreuve à sa 5e épreuve (la mesure du superviseur : 7 → 1, code 0) ARRÊTE (code 2, « RETRAIT NON DÉCLARÉ », grille
    inchangée) ; le même retrait DÉCLARÉ par la colonne `retraits` passe et chaque élément se DIT (« RETRAIT
    DÉCLARÉ ») ; une déclaration qui nomme un élément NON retiré ARRÊTE ; un ajout seul passe sans rien déclarer.
    [rend: 2] [sort: non]"""
    V, C = _module(racine, "VERSER_LES_FRAGMENTS_DE_LA_GRILLE"), _module(racine, "CONTRATS_DES_FICHIERS")
    t = tempfile.mkdtemp(prefix="reu3_u10_")
    try:
        for d in ("programmes", os.path.dirname(C.GRILLE_R505)):
            os.makedirs(os.path.join(t, d), exist_ok=True)
        for f in ("CONTRATS_DES_FICHIERS.py", "CONTROLER_LA_GRILLE.py", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py"):
            shutil.copyfile(os.path.join(racine, "programmes", f), os.path.join(t, "programmes", f))
        shutil.copyfile(os.path.join(racine, C.GRILLE_R505), os.path.join(t, C.GRILLE_R505))
        lire = lambda: open(os.path.join(t, C.GRILLE_R505), "rb").read()
        avant = lire()
        ligne = {l["identifiant"]: l for l in csv.DictReader(open(os.path.join(t, C.GRILLE_R505), encoding="utf-8"),
                                                              delimiter=";")}["E3-GLISSEMENT"]
        mot = "NON BRANCHÉ" if ligne["etat"] == "DÉCIDÉ_NON_BRANCHÉ" else "BRANCHÉ"
        epreuves = [x.strip() for x in ligne["epreuve"].split(",") if x.strip()]
        garde, partis = epreuves[4], [x for x in epreuves if x != epreuves[4]]

        def fragment(nom, entete, valeurs):
            """Écrit un fragment d'une ligne. [rend: 1] [sort: non]"""
            f = os.path.join(t, nom)
            open(f, "w", encoding="utf-8").write("%s\n%s\n" % (";".join(entete), ";".join(valeurs)))
            return f
        cst = "%s — constat de l'épreuve U10" % mot
        d1, d2, d3, d4 = [], [], [], []
        c1 = V.verser(t, [fragment("MUET.csv", ("identifiant", "epreuve", "constat"), ("E3-GLISSEMENT", garde, cst))],
                      ecrire=True, dire=d1.append)
        inchange = lire() == avant
        c2 = V.verser(t, [fragment("DIT.csv", ("identifiant", "epreuve", "retraits", "constat"),
                                   ("E3-GLISSEMENT", garde, ", ".join(partis), cst))], ecrire=False, dire=d2.append)
        c3 = V.verser(t, [fragment("FAUX.csv", ("identifiant", "epreuve", "retraits", "constat"),
                                   ("E3-GLISSEMENT", ligne["epreuve"], garde, cst))], ecrire=False, dire=d3.append)
        c4 = V.verser(t, [fragment("AJOUT.csv", ("identifiant", "epreuve", "constat"),
                                   ("E3-GLISSEMENT", ligne["epreuve"] + ", X.py:Z9", cst))], ecrire=False, dire=d4.append)
        dits = [x for x in d2 if x.startswith("RETRAIT DÉCLARÉ")]
        ok = (len(epreuves) >= 5 and c1 == 2 and inchange and sum("RETRAIT NON DÉCLARÉ" in x for x in d1) == len(partis)
              and c2 == 0 and len(dits) == len(partis) and c3 == 2 and any("DÉCLARÉ mais absent" in x for x in d3)
              and c4 == 0 and not any("RETRAIT" in x for x in d4))
        return ok, "%d épreuves · muet : code %s, grille inchangée %s, %d arrêts · déclaré : code %s, %d dits · " \
                   "déclaration fausse : code %s · ajout seul : code %s" % (
                       len(epreuves), c1, inchange, sum("RETRAIT NON DÉCLARÉ" in x for x in d1), c2, len(dits), c3, c4)
    finally:
        shutil.rmtree(t, ignore_errors=True)


def u2(racine):
    """U2 — `JOUER_LES_VERSIONS.fige_du_jeu` : case nommée → elle ; AUCUNE déclaration → figé du contrat, « DÉCLARATION :
    AUCUNE », pas d'arrêt ; déclaration qui ne nomme pas de figé → arrêt. [rend: 2] [sort: non]"""
    JV = _module(racine, "JOUER_LES_VERSIONS")
    c1 = JV.fige_du_jeu("TYPES DE MARCHÉ FIGÉS : x.csv @ 0123456789abcdef", None, False)
    c2 = JV.fige_du_jeu(None, "aucune déclaration datée de S avant T", True)
    c3 = JV.fige_du_jeu(None, "la déclaration du d ne nomme pas de découpage figé", False)
    ok = (c1[0] and not c1[2] and c2[0] is None and not c2[2] and "DÉCLARATION : AUCUNE" in c2[1]
          and "aucun verdict" in c2[1] and c3[0] is None and c3[2] and "ne nomme pas" in c3[1])
    return ok, "nommée %s · sans déclaration %s · case libre arrêt %s" % (bool(c1[0]), (c2[0], c2[2]), c3[2])


def u3(racine):
    """U3 — la grille STRICTE : des opérations sans `net_glissement_paye` rendent INCONNU « mode strict » ; les mêmes
    avec la case ne le disent pas. [rend: 2] [sort: non]"""
    J = _module(racine, "MODULE_JUGEMENT")
    t = _table(racine)
    gains = [900.0] * 20 + [-300.0] * 10
    sans = J.grille_de_validation(t, "1", 1, ops=_ops(gains, glissement=False), point_mort_pct=40.0)
    avec = J.grille_de_validation(t, "1", 1, ops=_ops(gains), point_mort_pct=40.0)
    rs, ra = sans["controles"]["gain_bat_zero"], avec["controles"]["gain_bat_zero"]
    ok = rs["etat"] == "INCONNU" and "mode strict" in rs["raison"] and "mode strict" not in (ra["raison"] or "")
    return ok, "sans la case : %s %r · avec : %s" % (rs["etat"], rs["raison"][:70], ra["etat"])


class _Arret(Exception):
    pass


def u4(racine):
    """U4 — la porte (`JUGER_UNE_FICHE._apres_le_regard`) pose dans les entrées de la grille les opérations CONVERTIES :
    `net` = `net_glissement_paye`, `net_frais_et_taxe` gardé. Bilan, k, jeu, séances hors examen et point mort
    REMPLACÉS dans le processus (⑨ de l'en-tête). [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    brute = {"net": 1000.0, "net_glissement_paye": 900.0, "date_signal": "2030-01-07", "date_entree": "2030-01-07",
             "date_sortie": "2030-01-08", "valeur": "X", "motif": "TP"}
    gardes = (JF.TR.bilan_de_la_fiche, JF.KR.k_du_juge, JF._jouer_les_annees_d_examen, JF._seances_hors_examen,
              JF.J.point_mort_des_operations)
    vu = {}

    def arret(*a, **k):
        raise _Arret()
    try:
        JF.TR.bilan_de_la_fiche = lambda *a, **k: {"raisons": {}, "k": 1, "regards": [], "lignee": None,
                                                  "parts_regardees_declarees": {}}
        JF.KR.k_du_juge = lambda *a, **k: (1, {"k": 1}, "")
        JF._jouer_les_annees_d_examen = lambda *a, **k: ({"ops": [dict(brute)], "tp": 0.04, "sl": 0.025,
                                                          "mod_pos": None}, "")
        JF._seances_hors_examen = lambda *a, **k: (0, "")
        JF.J.point_mort_des_operations = arret
        etat = {"lu": {}, "raisons": {}, "table": {}, "fiche": {"id": "U4"}, "decl": {
            "annees_d_examen": "2030-01-01..2030-12-31", "date_declaration": "2029-12-01T10:00:00+01:00",
            "temoins": "aucun", "part_regardee": "aucune"}, "bornes": None, "seances_d_examen": [], "entrees": {}}
        try:
            JF._apres_le_regard(racine, "U4", "0123456789abcdef", etat)
        except _Arret:
            pass
        vu = (etat["entrees"].get("ops") or [{}])[0]
    finally:
        (JF.TR.bilan_de_la_fiche, JF.KR.k_du_juge, JF._jouer_les_annees_d_examen, JF._seances_hors_examen,
         JF.J.point_mort_des_operations) = gardes
    ok = vu.get("net") == 900.0 and vu.get("net_frais_et_taxe") == 1000.0
    return ok, "opération posée pour la grille : net %s, net_frais_et_taxe %s" % (vu.get("net"),
                                                                                  vu.get("net_frais_et_taxe"))


def _depot_jetable(racine, d):
    """Un dépôt git jetable et SON dépôt distant nu, avec le réglage des regards (comme BLOC_5A). [rend: 0]
    [sort: non]"""
    g = lambda *a: subprocess.run(["git", "-C", d] + list(a), capture_output=True, check=True, text=True)
    os.makedirs(os.path.join(d, "donnees"), exist_ok=True)
    nu = os.path.join(d, ".depot_nu")
    g("init", "-q", "-b", "main")
    subprocess.run(["git", "init", "-q", "--bare", nu], capture_output=True, check=True)
    with open(os.path.join(d, ".git", "info", "exclude"), "a", encoding="utf-8") as f:
        f.write("\n.depot_nu/\n")
    g("remote", "add", "origin", nu)
    with open(os.path.join(d, "donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv"), "w", encoding="utf-8") as f:
        f.write("cle,valeur,statut,source\npoussees_des_regards,3,épreuve,épreuve U5\n"
                "depot_des_regards,%s,épreuve,épreuve U5\n" % nu)


def u5(racine):
    """U5 — VERDICT-FICHIER : ① la grille sur des opérations fabriquées, puis `AFFICHER_LE_VERDICT.composer_le_verdict`
    rend un objet sans écart au contrat VERDICT, k (A-1082) et N du Sharpe dégonflé (A-1239) dans deux champs
    distincts ; ② `inscrire_un_verdict` le pousse dans verdicts/ de la branche des regards ; ③ une entrée du registre
    poussée APRÈS ne l'efface pas ; ④ le même verdict une seconde fois → FileExistsError (ajout seul) ; ⑤ un verdict
    hors contrat → ValueError. [rend: 2] [sort: non]"""
    J, AV, C = (_module(racine, "MODULE_JUGEMENT"), _module(racine, "AFFICHER_LE_VERDICT"),
                _module(racine, "CONTRATS_DES_FICHIERS"))
    T = _module(racine, "TENIR_LE_REGISTRE_DES_ESSAIS")
    rendu = J.grille_de_validation(_table(racine), "1", 7, ops=_ops([900.0] * 20 + [-300.0] * 10),
                                   point_mort_pct=40.0)
    rendu["controles"]["sharpe_degonfle"] = dict(rendu["controles"]["sharpe_degonfle"], etat="PASSE", detail={
        "sharpe_degonfle": 0.97, "nombre_d_essais": 12, "versions_couvertes": 340})
    rendu["affichages"] = AV.afficher_le_verdict(rendu, {})
    v = AV.composer_le_verdict(rendu, {"regle": "R-505 (épreuve U5)", "date_verdict": "2030-02-01T20:00:00+01:00",
                                       "fiche_id": "U5", "cas": "1", "declaration": None, "k": 7,
                                       "empreinte_code_juge": "0123456789abcdef", "preenregistrement": "fedcba98"})
    ecarts = C.ecarts_d_une_entree("U5", v, "VERDICT")
    deux = (v["k"]["valeur"], v["k"]["n_du_sharpe_degonfle"], v["k"]["versions_jouees_couvertes"])
    d = tempfile.mkdtemp(prefix="reu3_u5_")
    try:
        _depot_jetable(racine, d)
        nom = T.inscrire_un_verdict(d, v)
        T._pousser_l_entree(d, "0123456789abcdef", b'{"apres": 1}\n')
        sommet, _r = T._sommet_distant(d)
        arbre = subprocess.run(["git", "-C", d, "ls-tree", "-r", "--name-only", sommet], capture_output=True,
                               text=True).stdout.split()
        garde = (C_dir := T.DOSSIER_DES_VERDICTS) and ("%s%s.json" % (C_dir, nom)) in arbre \
            and ("%s0123456789abcdef.json" % T.DOSSIER) in arbre
        try:
            T.inscrire_un_verdict(d, v)
            deux_fois = "réécrit"
        except FileExistsError:
            deux_fois = "refusé"
        try:
            T.inscrire_un_verdict(d, dict(v, verdict="PEUT-ÊTRE"))
            hors = "écrit"
        except ValueError:
            hors = "refusé"
    finally:
        shutil.rmtree(d, ignore_errors=True)
    ok = (not ecarts and list(v) == list(C.VERDICT) and deux == (7, 12, 340) and garde and deux_fois == "refusé"
          and hors == "refusé")
    return ok, "écarts %s · k %s / N %s / versions %s · registre et verdict gardés %s · deux fois %s · hors contrat %s" % (
        ecarts[:2], deux[0], deux[1], deux[2], garde, deux_fois, hors)


def u6(racine):
    """U6 — N17 : `DATER_LES_TYPES_DE_MARCHE.mesurer` compte pareil des lignes à ENTIERS et à TEXTES (un figé CSV) —
    quatre époques, deux non terminées (la sonde du superviseur de la réunion 2). [rend: 2] [sort: non]"""
    D = _module(racine, "DATER_LES_TYPES_DE_MARCHE")

    def lignes(conv):
        L = []
        for e, (sens, t) in enumerate((("BAISSE", 0), ("HAUSSE", 1), ("BAISSE", 1), ("HAUSSE", 0)), 1):
            for i in range(30):
                L.append({"date": "20%02d-01-%02d" % (e + 10, i + 1), "cloture": 1.0, "sens": sens, "epoque": e,
                          "phase_terminee": conv(t), "volatilite": "", "agitation": "CALME", "type": sens + "_CALME"})
        return L
    a, b = D.mesurer(lignes(int)), D.mesurer(lignes(str))
    ok = (a["phases_non_terminees"], b["phases_non_terminees"]) == (2, 2)
    return ok, "entiers : %d non terminées · textes : %d" % (a["phases_non_terminees"], b["phases_non_terminees"])


def u7(racine):
    """U7 — N19 : `types_perdants_70` « −1 », « −0 », « 0.5 » → non mesurable ; « 0 » passe ; « 1 » ne passe pas.
    [rend: 2] [sort: non]"""
    T = _module(racine, "TRIER_LES_VARIANTES")
    base = {c: "1" for c in T.CASES_DE_LA_PARTIE_DE_REGLAGE}
    base.update(operations_70="12", gain_net_euros_70="500.00")
    r = {v: _passe_e4_2(T, dict(base, types_perdants_70=v), [("gain_net_euros_70", ">", 0.0)])[:2]
         for v in ("0", "1", "-1", "-0", "0.5")}
    ok = (r["0"] == (True, False) and r["1"] == (False, False)
          and all(r[v] == (False, True) for v in ("-1", "-0", "0.5")))
    return ok, "%s" % r


def u8(racine):
    """U8 — exigence 6 : `JUGE_DES_STRATEGIES.jouer_une_entree` avec h = 0 vend LE JOUR MÊME ; `jouer` REFUSE une fiche
    d'horizon « 0 » (ValueError avant tout calcul ; fiche : la VRAIE dernière ligne de C5E10-QA-V1, R-732).
    [rend: 2] [sort: non]"""
    JS, C = _module(racine, "JUGE_DES_STRATEGIES"), _module(racine, "CONTRATS_DES_FICHIERS")
    pos = JS.charger_module(JS.trouver(racine, "MODULE_POSITIONS.py"), "pos_u8")
    # des séances RÉELLES de 2025 (les frais se chiffrent par la liste de la taxe de l'année), prix FABRIQUÉS
    jours = ["2025-03-%02d" % i for i in (3, 4, 5, 6, 7)]
    serie = [{"date": d, "open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0, "volume": 1000} for d in jours]
    try:
        op = JS.jouer_une_entree("BN", serie, 1, 0.04, 0.025, 0, pos, seances=jours)
        vente = (op or {}).get("date_sortie")
    except Exception as e:  # noqa: BLE001
        vente = "EXCEPTION %s: %s" % (type(e).__name__, e)
    fiche = dict(C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))["C5E10-QA-V1"], horizon="0")
    try:
        JS.jouer(fiche, {}, {}, None, pos)
        refus = ""
    except ValueError as e:
        refus = str(e)
    ok = vente == jours[1] and "horizon" in refus
    return ok, "h = 0 : vendue le %s (achat %s) · fiche d'horizon « 0 » : %s" % (vente, jours[1], refus[:90] or "JOUÉE")


def u9(racine):
    """U9 — exigence 4 : la porte compose la table par `MODULE_JUGEMENT.table_de_la_loi_et_des_seuils_en_attente` (une
    seule composition, R-708) : la fonction appelée par la porte est remplacée dans le processus par une table marquée,
    et `juger_une_fiche` jusqu'à la lecture de la fiche doit l'avoir lue. [rend: 2] [sort: non]"""
    JF = _module(racine, "JUGER_UNE_FICHE")
    gardes = (JF.J.table_de_la_loi_et_des_seuils_en_attente, JF._head_est_la_branche, JF.C.lire_les_fiches)
    vu = {}

    def marquee(r):
        vu["appel"] = r
        return {"marque_u9": "1"}

    def arret(*a, **k):
        raise _Arret()
    try:
        JF.J.table_de_la_loi_et_des_seuils_en_attente = marquee
        JF._head_est_la_branche = lambda *a, **k: (True, "")
        JF.C.lire_les_fiches = arret
        try:
            JF.juger_une_fiche(racine, "U9", "1")
        except _Arret:
            pass
        except Exception as e:  # noqa: BLE001
            vu["exception"] = "%s: %s" % (type(e).__name__, str(e)[:80])
    finally:
        JF.J.table_de_la_loi_et_des_seuils_en_attente, JF._head_est_la_branche, JF.C.lire_les_fiches = gardes
    ok = vu.get("appel") == racine and "exception" not in vu
    return ok, "table composée par la fonction unique : %s %s" % ("appel" in vu, vu.get("exception", ""))


CAS = (("U1", u1), ("U2", u2), ("U3", u3), ("U4", u4), ("U5", u5), ("U6", u6), ("U7", u7), ("U8", u8), ("U9", u9),
       ("U10", u10))
# (nom, programme, texte exact, remplacement, cas visé) — chacun doit faire rougir SON cas
SABOTAGES = (
    ("SU1_etat_change_en_silence", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '                if e != par_id[ident]["etat"]:                # réunion 3', "                if False:  #", "U1"),
    ("SU2_sans_declaration_refuse", "JOUER_LES_VERSIONS.py", "    if sans_declaration:\n", "    if False:\n", "U2"),
    ("SU2b_case_libre_acceptee", "JOUER_LES_VERSIONS.py", "    return None, refus, True\n",
     "    return None, refus, False\n", "U2"),
    ("SU3_grille_souple", "MODULE_JUGEMENT.py", "        ops = operations_au_gain_juge(ops, exiger=True)\n",
     "        ops = operations_au_gain_juge(ops, exiger=False)\n", "U3"),
    ("SU4_porte_passe_les_brutes", "JUGER_UNE_FICHE.py", 
     # cible recalée le 28-12-2026 : le « if ops » s'est éloigné ; l'affectation visée est celle qui suit la conversion
     "        # mode souple de la grille portait la charge du chemin réel\n        entrees[\"ops\"] = ops\n",
     "        # mode souple de la grille portait la charge du chemin réel\n", "U4"),
    ("SU5_racine_du_seul_dossier", "TENIR_LE_REGISTRE_DES_ESSAIS.py",
     "        code2, arbre = git(\"mktree\", entree=\"\".join(l + \"\\n\" for l in racine_du_sommet + [",
     "        code2, arbre = git(\"mktree\", entree=\"\".join(l + \"\\n\" for l in [", "U5"),
    ("SU5b_n_et_k_confondus", "AFFICHER_LE_VERDICT.py", "n_du_sharpe_degonfle=det.get(\"nombre_d_essais\")",
     "n_du_sharpe_degonfle=lu_par_la_porte.get(\"k\")", "U5"),
    ("SU6_verite_python", "DATER_LES_TYPES_DE_MARCHE.py",
     "{\"sens\": l[\"sens\"], \"terminee\": not phase_non_terminee(l), \"debut\": k,",
     "{\"sens\": l[\"sens\"], \"terminee\": l[\"phase_terminee\"], \"debut\": k,", "U6"),
    ("SU7_compte_negatif", "TRIER_LES_VARIANTES.py", "    if perdants is None or not texte_p.isdigit():\n",
     "    if perdants is None:\n", "U7"),
    ("SU8_horizon_0_lu", "COMMUN.py", "    return int(h) if h.isdecimal() and int(h) > 0 else None",
     "    return int(h) if h.isdecimal() and int(h) >= 0 else None", "U8"),
    ("SU9_seconde_composition", "JUGER_UNE_FICHE.py",
     "    table.update(J.table_de_la_loi_et_des_seuils_en_attente(racine))\n",
     "    table.update(J.table_de_la_loi(open(chemin_loi, encoding=\"utf-8\").read()))\n"
     "    table.update(J.table_des_seuils_en_attente(racine))\n", "U9"),
    # N24 (réunion 3 bis) : la propriété « rien ne disparaît d'une case en silence »
    ("SU10_retrait_jamais_vu", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "    return sorted(elements(ancien) - elements(nouveau))\n", "    return []\n", "U10"),
    ("SU10b_retrait_tenu_pour_declare", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "                if x in declares.get(ident, set()):\n", "                if True:\n", "U10"),
    ("SU10c_declaration_fausse_admise", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "        for x in sorted(declares.get(ident, set()) - retires):\n", "        for x in []:\n", "U10"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail). [rend: 2] [sort: non]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001 — une exception est un rouge
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, d = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d[:500]))
        return 0 if ok else 1
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--saboter"} or not os.path.isdir(os.path.join(pos[0], "programmes")):
        print(__doc__.split("LE SENS")[0])
        return 2
    racine = os.path.abspath(pos[0])
    rouge = False
    for nom, _f in CAS:
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", nom, racine],
                           capture_output=True, text=True, timeout=120)
        rouge |= p.returncode != 0
        print((p.stdout + p.stderr).strip()[-600:])
    if rouge or "--saboter" not in opts:
        print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert"))
        return 1 if rouge else 0
    travail = tempfile.mkdtemp(prefix="reu3_sab_")
    try:
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            for d in ("donnees", "gouvernance"):
                shutil.copytree(os.path.join(racine, d), os.path.join(sab, d),
                                ignore=shutil.ignore_patterns("cours_maitre.csv", "sources_indice", "historique*",
                                                              "types_de_marche"))
            for f in ("emp.py",):
                if os.path.isfile(os.path.join(racine, f)):
                    shutil.copyfile(os.path.join(racine, f), os.path.join(sab, f))
            f = os.path.join(sab, "programmes", prog)
            texte = open(f, encoding="utf-8").read()
            if texte.count(avant) != 1:
                print("NON APPLICABLE %s (%d occurrences)" % (nom, texte.count(avant)))
                rouge = True
                continue
            open(f, "w", encoding="utf-8").write(texte.replace(avant, apres))
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", vise, sab],
                               capture_output=True, text=True, timeout=120)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %-30s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             (p.stdout + p.stderr).strip()[-220:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
