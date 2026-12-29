#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DES SÉRIES QUOTIDIENNES ÉCRITES PAR LA MOULINETTE (lot SERIESK du plan R505, A-1082) — Mer 02-12-2026.
Simulation uniquement : des versions réelles de C5E10-OBS-V1 E01 sur sa PARTIE DE RÉGLAGE 2024-2025 (ses années de
réglage) ; aucune stratégie n'est jouée sur 2000-2023 ni sur les 30 %, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — k, le nombre d'essais qui divise la barre de 5 %, se mesure sur la ressemblance des GAINS QUOTIDIENS des
versions envoyées au juge (A-1082, Jean-Luc 27-11-2026 à 16h46 ; méthode de l'expert du 14-11-2026 : « gain quotidien en
euros, valorisé chaque soir à la clôture, frais le jour de la sortie », calendrier du début de la période à la DERNIÈRE
SORTIE, versions sans opération exclues). Depuis le lot SERIESK, la moulinette (programmes/JOUER_LES_VERSIONS.py,
`series_des_versions` et `ecrire_les_series`) écrit ces séries par la courbe du compte, et le juge les lit
(programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py, `lire_les_series_par_version`, `lire_les_series_des_versions_envoyees`,
`compter_les_essais`). Ces épreuves prouvent, sur de VRAIES versions (R-732), que la série écrite est celle de l'expert
JOUR PAR JOUR (confrontée à une seconde construction indépendante, `_serie_valorisee_chaque_soir`, calibrée contre
l'expert par le lot W2c), qu'elle ne contient aucune séance des 30 %, qu'elle se relit au bit près, et que k mesuré sur
les séries RELUES du fichier retrouve la référence calculée à part par REFK (A-1127) pour les 245 versions « TTE seule ».
Une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration (R-731) : `--saboter` casse le programme
de chaque façon de la table SABOTAGES, et chacune doit faire rougir au moins un cas.

USAGE : python3 -B tests/EPREUVES_DES_SERIES_QUOTIDIENNES_Mer_02-12-2026.py <racine> [--saboter | <sabotage>]
CODE : 0 si Z0 est vert et si chaque sabotage joué fait rougir au moins un cas ; 1 sinon ; 2 si une cible de sabotage
est introuvable, si le nom est inconnu, ou si une donnée manque (R-734).

① RÔLE — Prouver que le lot SERIESK fait ce que dit sa note, et que chaque épreuve a des dents.
② CONTEXTE D'APPEL — À la main ; par la certification, qui lance chaque fichier de tests/ avec la racine, puis avec
  « --saboter ». Ce programme se relance lui-même en « --cas <dossier des programmes> <racine> <matériau> ».
③ ENTRÉE — La racine du dépôt ; « --saboter » ou un nom de sabotage, facultatif.
④ CONDITIONS D'ENTRÉE — Sous la racine : programmes/ (JOUER_LES_VERSIONS.py, COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py,
  CONTRATS_DES_FICHIERS.py, MODULE_COURBE_DU_COMPTE.py, MODULE_JUGEMENT.py, JUGE_DES_STRATEGIES.py…) ;
  donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv et son témoin ; donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv ;
  le fichier des références de REFK ; numpy installé.
⑤ SORTIE — Le code de sortie dit en « CODE » ; une ligne par cas et par sabotage.
  [rend: 1]
⑥ TRAITEMENT — ① UNE FOIS : rejouer par le jeu du calibrage (`_preparer_c5`, `_jouer_une`, R-708) les 245 versions
  « TTE seule », cinq versions nommées et une version FGR sans opération, sur la période et au barème du témoin ;
  établir la frontière 70/30 et la dernière séance lue comme `JOUER_LES_VERSIONS.main` (MODULE_JUGEMENT) ; ranger le tout
  dans un fichier temporaire (le « matériau ») · ② pour Z0 puis chaque sabotage : copier programmes/ dans un dossier
  temporaire, appliquer le sabotage (un texte présent UNE fois), relancer ce fichier en « --cas » · ③ Z0 doit être vert ;
  un sabotage doit faire rougir au moins un cas.
⑦ UNITÉ — Gains en euros par séance ; k en essais.
⑧ POURQUOI — R-731 (épreuves et sabotages) ; R-732 (cas tirés de vraies lignes : les 245 versions TTE de
  COMBINATOIRE_C5E10-OBS-V1_E01.csv, les versions 0144, 0529, 2454, 0924, 0915 et une version FGR) ; R-734.
⑨ CE QUI CLOCHE — ① L'assemblage des tranches (`assembler`) et la pose des séries par l'enchaîneur (étape juger) ne sont
  PAS éprouvés ici : ils demandent la chaîne entière (épreuves longues Enchainer, ProprietesBout). ② Le calibrage complet
  des 2 450 versions avec opérations (k plein 127,01 ± 5 % de REFK) est l'épreuve longue EssaisRessemblance. ③ Le
  calendrier du matériau va jusqu'à la dernière sortie des versions JOUÉES ICI, pas des 2 695 : les « 407 séances » de
  REFK se vérifient dans EssaisRessemblance.
⑩ EFFET — Écrit et efface des dossiers et fichiers temporaires ; n'écrit rien sous la racine.
⑪ TERMINAISON — Chaque relance « --cas » est bornée à 300 secondes ; un dépassement compte comme rouge.
  [sort: oui — code de sortie]
"""

import csv
import json
import os
import pickle
import shutil
import subprocess
import sys
import tempfile

JV_ = "JOUER_LES_VERSIONS.py"
KR_ = "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py"
VERSIONS_NOMMEES = ("C5E10-OBS-V1-E01-0144", "C5E10-OBS-V1-E01-0529", "C5E10-OBS-V1-E01-2454",
                    "C5E10-OBS-V1-E01-0924", "C5E10-OBS-V1-E01-0915")
REFERENCES_REFK = "etudes/R505_V2/preuves/REFK/REFERENCES_DU_CALIBRAGE_REFK.json"

# LES SABOTAGES : {nom : [(fichier, texte présent une fois, remplaçant)]}. Chacun retire ou fausse UNE propriété.
SABOTAGES = {
    "S01_frontiere_non_refusee": [(JV_, "if not seances or seances[-1] >= frontiere or seances[-1] > derniere:",
                                   "if not seances:")],
    "S02_somme_non_confrontee_au_juge": [(JV_, "        if ecart > 0.005 + 1e-6:\n", "        if False:\n")],
    "S03_sans_lignes_a_zero": [(JV_, "            lignes.append([premiere_avec_serie, d, 0.0])\n",
                                "            pass\n")],
    "S04_gain_arrondi_au_centime": [(JV_, "w.writerow([vid, d, repr(float(g))])", 'w.writerow([vid, d, "%.2f" % g])')],
    "S05_calendrier_jusqu_a_la_derniere_seance_lue": [(JV_, 'if debut <= b["date"] <= fin})',
                                                       'if debut <= b["date"] <= derniere})')],
    "S06_rendement_au_lieu_du_gain": [(JV_, 'zip(c["dates"], c["gains_eur"], c["positions_ouvertes"])',
                                       'zip(c["dates"], c["rendements"], c["positions_ouvertes"])')],
    "S07_version_sans_operation_comptee": [(JV_, "        if not terminees[vid]:\n",
                                            "        if not terminees[vid] and False:\n")],
    "S08_lecteur_sans_frontiere": [(KR_, 'if frontiere is not None and ligne["date"] >= frontiere:', "if False:")],
    "S09_lecteur_accepte_les_doublons": [(KR_, '            if ligne["date"] in d:\n                return None, "date en double',
                                          '            if False:\n                return None, "date en double')],
    # (S09 recalé le 05-12-2026, A-1294 : la boucle vit dans `_lire_les_lignes`, un niveau moins profond)
    "S10_lecteur_sans_controle_d_en_tete": [(KR_, "if list(r.fieldnames or []) != list(CT.SERIE_D_UNE_VERSION_ENVOYEE):",
                                             "if False:")],
    # le dividende versé la veille de la vente au lieu du jour : la somme ne bouge pas, seul T2a peut le voir (28-12-2026)
    "S12_dividende_un_jour_trop_tot": [("MODULE_COURBE_DU_COMPTE.py",
                                        "                    valeur = mise * c / pe\n",
                                        "                    valeur = mise * c / pe + (o.get(\"dividende\", 0.0) if j == i1 - 1 else 0.0)\n")],
    "S11_sortie_au_lendemain_dans_la_courbe": [("MODULE_COURBE_DU_COMPTE.py", "            if j == i1:\n",
                                                "            if j == i1 + 1:\n")],
}


def fabriquer_le_materiau(racine, chemin):
    """Rejoue les versions des cas réels et range opérations, résumés, cours coupés et bornes dans un fichier.

    ① RÔLE — Le matériau des cas tirés de vraies lignes (R-732), fabriqué une fois. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` ; `chemin` : le fichier à écrire. ④ CONDITIONS D'ENTRÉE — voir l'en-tête.
    ⑤ SORTIE — DEUX valeurs : le nombre d'écarts au témoin, et une ligne de description. [rend: 2]
    ⑥ TRAITEMENT — ① `_preparer_c5` et `_jouer_une` (le jeu du calibrage, confronté au témoin) sur les 245 versions
      « TTE », les versions nommées et la première version FGR · ② `J.resumer` de chaque version (le gain net du juge) ·
      ③ frontière 70/30 et dernière séance lue par MODULE_JUGEMENT, comme `JOUER_LES_VERSIONS.main` (bande de l'horizon
      chiffré le plus long de la combinatoire) ; cours coupés à cette séance · ④ clés des valeurs des univers joués.
    ⑦ UNITÉ — euros ; dates AAAA-MM-JJ. ⑧ POURQUOI — les mêmes fonctions que la moulinette et le calibrage (R-708).
    ⑨ CE QUI CLOCHE — les opérations viennent du jeu du calibrage, pas de `main` de la moulinette : l'égalité des deux
      jeux est prouvée par leur comparaison commune au témoin (0 écart exigé). ⑩ EFFET — écrit `chemin`.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as K
    import COMMUN
    K._initialiser(racine)
    p = K._ETAT["p"]
    J, JV = p["J"], p["JV"]
    versions = p["versions"]
    tte = [v for v in versions if v["univers"] == "TTE"]
    # une version nommée peut être aussi « TTE seule » (0915) : la moulinette ne joue jamais deux fois une version
    nommees = [v for v in versions if v["id_version"] in VERSIONS_NOMMEES and v["univers"] != "TTE"]
    fgr = [v for v in versions if v["univers"] == "FGR"][:1]
    jouees = tte + nommees + fgr
    res = [K._jouer_une(v) for v in jouees]
    ops = {vid: o for vid, o, _ in res}
    mod_jug = J.charger_module(J.trouver(racine, "MODULE_JUGEMENT.py"), "jug")
    ok0, motif, bornes = J.porte_0(dict(p["fiche"]))
    assert ok0, motif
    seances_lues = {b["date"] for s_ in p["cours"].values() for b in s_}
    chiffrees = [int(v["horizon"]) for v in versions if COMMUN.lire_horizon_ou_aucune(v["horizon"]) is not None]
    h_bande = max(chiffrees) if chiffrees else COMMUN.HORIZON_AUCUNE
    frontiere = mod_jug.frontiere_de_la_fiche(p["fiche"], seances_lues, bornes)
    seances_fiche = {d for d in seances_lues if bornes[0] <= d <= bornes[1]}
    derniere, _largeur = mod_jug.fin_de_la_partie_de_reglage(seances_fiche, h_bande, frontiere)
    cours_du_jeu = {v: [b for b in s_ if b["date"] <= derniere] for v, s_ in p["cours"].items()}
    cles = sorted({p["mnemo"].get(m, J.cle_valeur(m)) for v in jouees for m in JV.codes(v["univers"])})
    t0 = p["temoin"][versions[0]["id_version"]]
    with open(chemin, "wb") as f:
        pickle.dump({"jouees": jouees, "ops": {vid: (ops[vid], J.resumer(ops[vid])) for vid in ops},
                     "tte": [v["id_version"] for v in tte], "fgr": [v["id_version"] for v in fgr],
                     "cours_du_jeu": {c: cours_du_jeu[c] for c in cles if c in cours_du_jeu}, "cles": cles,
                     "debut": t0["periode_debut"], "derniere": derniere, "frontiere": frontiere}, f)
    return (sum(not ok for _, _, ok in res),
            "%d versions (TTE %d, nommées %d, FGR %d) · période %s · dernière séance lue %s · frontière %s"
            % (len(jouees), len(tte), len(nommees), len(fgr), t0["periode_debut"], derniere, frontiere))


def lancer(racine, sabotage, materiau):
    """Copie programmes/, applique un sabotage, relance ce fichier en « --cas » et rend (code, sortie).

    ① RÔLE — Un passage d'épreuves sur une copie, intacte (Z0) ou sabotée. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` ; `sabotage` : un nom de SABOTAGES ou None ; `materiau`. ④ CONDITIONS D'ENTRÉE — programmes/
    existe. ⑤ SORTIE — DEUX valeurs : le code de la relance (2 si une cible est introuvable) et sa sortie. [rend: 2]
    ⑥ TRAITEMENT — copier les .py de programmes/, remplacer (texte présent une fois exactement), relancer (300 s).
    ⑦ UNITÉ — — ⑧ POURQUOI — R-731 : le sabotage porte sur une COPIE, jamais sur le dépôt.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — un dossier temporaire, effacé. ⑪ TERMINAISON — bornée à 300 s. [sort: non]"""
    tmp = tempfile.mkdtemp(prefix="SERIESK_epreuve_")
    try:
        prog = os.path.join(tmp, "programmes")
        os.makedirs(prog)
        src = os.path.join(racine, "programmes")
        for n in os.listdir(src):
            if n.endswith(".py"):
                shutil.copy(os.path.join(src, n), prog)
        for fichier, avant, apres in (SABOTAGES[sabotage] if sabotage else []):
            chemin = os.path.join(prog, fichier)
            s = open(chemin, encoding="utf-8").read()
            if s.count(avant) != 1:
                return 2, "CIBLE INTROUVABLE (%d fois) dans %s : %r" % (s.count(avant), fichier, avant[:70])
            open(chemin, "w", encoding="utf-8").write(s.replace(avant, apres))
        try:
            r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--cas", prog, racine, materiau],
                               capture_output=True, text=True, timeout=300)
            return r.returncode, r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            return 1, "DÉLAI DÉPASSÉ"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def cas(prog, racine, materiau):
    """Joue les cas T1 à T6 sur les programmes du dossier `prog` et rend le nombre de rouges.

    ① RÔLE — Les épreuves elles-mêmes. ② CONTEXTE D'APPEL — `main`, en « --cas ». ③ ENTRÉE — `prog` : le dossier des
    programmes (copie) ; `racine` : les données ; `materiau`. ④ CONDITIONS D'ENTRÉE — voir l'en-tête. ⑤ SORTIE — UNE
    valeur : le nombre de cas rouges (une exception compte comme un rouge). [rend: 1] ⑥ TRAITEMENT — voir chaque cas.
    ⑦ UNITÉ — voir l'en-tête. ⑧ POURQUOI — une épreuve par propriété. ⑨ CE QUI CLOCHE — voir l'en-tête.
    ⑩ EFFET — écrit des dossiers temporaires (T3, T6). ⑪ TERMINAISON — rend la main. [sort: non]"""
    sys.path.insert(0, prog)
    import numpy as np
    import CONTRATS_DES_FICHIERS as CT
    import MODULE_JUGEMENT as MJ
    import MODULE_COURBE_DU_COMPTE as MCC
    import JOUER_LES_VERSIONS as JV
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as K
    for m in (CT, MJ, MCC, JV, K):
        assert os.path.dirname(os.path.abspath(m.__file__)) == os.path.abspath(prog), m.__file__
    with open(materiau, "rb") as f:
        mat = pickle.load(f)
    rouges = []

    def ok(nom, vrai, detail=""):
        """Affiche un cas. ① RÔLE — une ligne VERT/ROUGE. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — nom, booléen,
        détail. ④ — ⑤ SORTIE — aucune. [rend: 0] ⑥ — ⑦ — ⑧ — ⑨ — ⑩ EFFET — affiche. ⑪ Rend la main. [sort: non]"""
        print("  %s %s%s" % ("VERT " if vrai else "ROUGE", nom, ("  — " + str(detail)) if detail else ""))
        if not vrai:
            rouges.append(nom)

    def essai(nom, f):
        """Joue un groupe de cas ; une exception est un rouge. ① RÔLE — isoler les groupes. ② `cas`. ③ nom, fonction.
        ④ — ⑤ aucune. [rend: 0] ⑥ appeler. ⑦ — ⑧ R-734. ⑨ — ⑩ affiche. ⑪ rend. [sort: non]"""
        try:
            f()
        except Exception as e:  # noqa: BLE001 — toute chute d'un groupe est un rouge, nommé
            ok(nom + " (le groupe a levé)", False, "%s: %s" % (type(e).__name__, e))

    def series(ops_par_version=None, frontiere=None, derniere=None):
        """Appelle `series_des_versions` sur le matériau. ① RÔLE — raccourci. ② `cas`. ③ remplacements facultatifs.
        ④ — ⑤ DEUX valeurs : lignes, résumé. [rend: 2] ⑥ appeler. ⑦ euros. ⑧ — ⑨ — ⑩ — ⑪ rend ou lève. [sort: non]"""
        return JV.series_des_versions(mat["jouees"], ops_par_version or mat["ops"], mat["cours_du_jeu"], mat["cles"],
                                      mat["debut"], derniere or mat["derniere"], frontiere or mat["frontiere"], MJ, MCC)

    lignes, resume = series()
    par_v = {}
    for vid, d, g in lignes:
        par_v.setdefault(vid, {})[d] = par_v.get(vid, {}).get(d, 0.0) + g
    # A-1154 (Jean-Luc, 02-12-2026 à 16h04, remplace A-1108) : les positions non terminées sont dans la série, au dernier
    # cours ; l'oracle prend donc TOUTES les opérations (le nom de la variable est gardé)
    terminees = {vid: list(o_r[0]) for vid, o_r in mat["ops"].items()}
    fin_attendue = max(o["date_sortie"] for os_ in terminees.values() for o in os_)
    cal = sorted({b["date"] for c in mat["cles"] for b in mat["cours_du_jeu"].get(c, [])
                  if mat["debut"] <= b["date"] <= fin_attendue})

    # T1 — LA FORME : calendrier de l'expert (début → dernière sortie), chaque séance présente au moins une fois, une
    # version sans opération (FGR) n'a aucune ligne, aucune séance des 30 %, résumé fidèle
    def t1():
        dates = sorted({d for _, d, _ in lignes})
        ok("T1a calendrier = séances du %s à la DERNIÈRE SORTIE (%s), chacune présente (expert l. 63 ; lignes à 0)"
           % (mat["debut"], fin_attendue), dates == cal, (len(dates), dates[:1], dates[-1:], len(cal)))
        ok("T1b la version FGR sans opération n'a AUCUNE ligne (expert l. 64 : exclue de la corrélation)",
           all(v not in par_v for v in mat["fgr"]) and resume["versions_sans_operation"] == len(mat["fgr"]),
           (resume["versions_sans_operation"], [v for v in mat["fgr"] if v in par_v]))
        ok("T1c aucune séance à la frontière 70/30 (%s) ni après" % mat["frontiere"],
           bool(dates) and dates[-1] < mat["frontiere"], dates[-1:])
        ok("T1d résumé : versions avec série = versions avec opérations terminées ; séances = calendrier",
           resume["versions_avec_serie"] == sum(1 for v in terminees.values() if v) and resume["seances"] == len(cal),
           resume)
    essai("T1", t1)

    # T2 — LE FOND, JOUR PAR JOUR, CONTRE UNE CONSTRUCTION INDÉPENDANTE : `_serie_valorisee_chaque_soir` (W2c, calibrée
    # sur l'expert : q = 100 000 ÷ prix d'entrée, clôture du soir, prix de sortie le jour de la vente, frais ce jour-là)
    def t2():
        rang = {d: i for i, d in enumerate(cal)}
        valeurs = sorted({o["valeur"] for os_ in terminees.values() for o in os_})
        close = {m: {b["date"]: b["close"] for b in mat["cours_du_jeu"][m]} for m in valeurs}
        dates_m = {m: [d for d in sorted(close[m]) if d in rang] for m in valeurs}
        # LE DIVIDENDE (28-12-2026) : depuis A-656 (« dividende ajouté brut au gain », R-113), le gain du juge le comprend et
        # la courbe le verse le jour de la vente, comme les frais ; la construction de l'expert ne le connaît pas. Il est
        # donc ajouté ici ce jour-là, RECALCULÉ de la table des dividendes sans rien lire de l'opération jugée que ses
        # dates, sa valeur et son prix d'achat : rendement × dernière clôture d'avant le détachement × quantité, pour qui
        # détenait l'action la veille (date_entree < détachement ≤ date_sortie). T2c confronte ce calcul à l'opération.
        with open(os.path.join(racine, "donnees", "TABLE_DES_DIVIDENDES.csv"), encoding="utf-8") as f_div:
            table = [(l["valeur"], l["mnemonique"], l["date_detachement"], float(l["rendement"]))
                     for l in csv.DictReader(f_div) if l["rendement"].strip()]

        def lettres(nom_v):
            """« BUREAU_VERITAS » et « BUREAU VERITAS » : le même nom, lettres et chiffres seuls."""
            return "".join(c for c in nom_v.upper() if c.isalnum())

        def dividende(o):
            """Le dividende versé à l'opération, en euros, d'après la table seule (rend: 1 ; sort: non)."""
            total = 0.0
            for nom_v, mnemo, jour, rendement in table:
                if lettres(o["valeur"]) in (lettres(nom_v), lettres(mnemo)) and o["date_entree"] < jour <= o["date_sortie"]:
                    veille = max(d for d in close[o["valeur"]] if d < jour)
                    total += rendement * close[o["valeur"]][veille] * 100000.0 / o["pe"]
            return total
        avec, ecart_div = 0, 0.0
        pire, pire_v, somme = 0.0, None, 0.0
        for vid, os_ in terminees.items():
            if not os_:
                continue
            ref = K._serie_valorisee_chaque_soir(os_, close, dates_m, rang)
            for o in os_:
                verse = dividende(o)
                avec += verse > 0
                ecart_div = max(ecart_div, abs(verse - o["dividende"]))
                ref[rang[o["date_sortie"]]] += verse
            ecrit = np.array(K.aligner_sur_le_calendrier(par_v.get(vid, {}), cal))
            e = float(np.abs(ecrit - ref).max())
            somme = max(somme, abs(ecrit.sum() - mat["ops"][vid][1].get("net", 0.0)))
            if e > pire:
                pire, pire_v = e, vid
        ok("T2a chaque séance de chaque version = la construction indépendante de l'expert, à 1e-6 € près",
           pire < 1e-6, (pire, pire_v))
        ok("T2c le dividende de chaque opération = celui recalculé de la table des dividendes, à 1e-6 € près (%d opérations "
           "en portent un)" % avec, avec > 0 and ecart_div < 1e-6, ecart_div)
        ok("T2b somme de chaque série = gain net du juge au demi-centime (REFK : 0,000000 €)",
           somme <= 0.005 + 1e-6 and resume["ecart_max_au_gain_net"] <= 0.005 + 1e-6, (somme, resume["ecart_max_au_gain_net"]))
    essai("T2", t2)

    # T3 — ÉCRIRE PUIS RELIRE PAR LE LECTEUR UNIQUE : au bit près, frontière contrôlée
    tmp = tempfile.mkdtemp(prefix="SERIESK_T3_")
    try:
        f_res = os.path.join(tmp, "RESULTATS_X.csv")
        f_s = CT.chemin_des_series_a_cote(f_res)

        def t3():
            ok("T3a le fichier des séries est À CÔTÉ des résultats", f_s == os.path.join(tmp, "RESULTATS_X" +
                                                                                       CT.SUFFIXE_DES_SERIES_A_COTE), f_s)
            prov = JV.ecrire_les_series(f_s, lignes, CT)
            os.replace(prov, f_s)
            lues, raison = K.lire_les_series_par_version(f_s, mat["frontiere"])
            ok("T3b relu par le lecteur unique avec la frontière, sans refus", lues is not None, raison)
            ok("T3c chaque gain relu = le flottant écrit, au bit près (repr)", lues == par_v,
               [(v, d) for v in par_v for d in par_v[v] if (lues or {}).get(v, {}).get(d) != par_v[v][d]][:2])
            refus, r = K.lire_les_series_par_version(f_s, cal[-1])
            ok("T3d le lecteur REFUSE une séance à la frontière (cas qui doit échouer)", refus is None and "frontière" in r,
               r[:80])
            with open(f_s, "a", encoding="utf-8") as f:
                l0 = lignes[0]
                f.write("%s,%s,%r\n" % (l0[0], l0[1], 1.0))
            refus, r = K.lire_les_series_par_version(f_s, mat["frontiere"])
            ok("T3e le lecteur REFUSE une date en double pour une version", refus is None and "double" in r, r[:80])
            with open(f_s, "w", encoding="utf-8") as f:
                f.write("version,date,gain\nV1,2024-01-02,1.0\n")
            refus, r = K.lire_les_series_par_version(f_s, mat["frontiere"])
            ok("T3f le lecteur REFUSE un en-tête hors contrat", refus is None and "en-tête" in r, r[:80])
        essai("T3", t3)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # T4 — LES REFUS DE L'ÉCRIVAIN : séance des 30 % ; série qui ne redonne pas le gain net du juge
    def t4():
        try:
            series(frontiere=fin_attendue)
            leve = False
        except ValueError as e:
            leve = "frontière" in str(e)
        ok("T4a une frontière au %s (dans le calendrier) : l'écrivain REFUSE" % fin_attendue, leve)
        vid = mat["tte"][0]
        faux = dict(mat["ops"])
        r = dict(faux[vid][1])
        r["net"] = r.get("net", 0.0) + 1.0
        faux[vid] = (faux[vid][0], r)
        try:
            series(ops_par_version=faux)
            leve = False
        except ValueError as e:
            leve = "gain net" in str(e)
        ok("T4b un gain net du juge faussé d'1 € : l'écrivain REFUSE", leve)
    essai("T4", t4)

    # T5 — LA COURBE EST LA SEULE FABRICATION (R-708) : `series_des_versions` appelle `courbe_du_compte`, et ni JOUER ni
    # COMPTER n'ont de seconde formule de valorisation appelée par la moulinette
    def t5():
        import ast
        src = open(os.path.join(prog, "JOUER_LES_VERSIONS.py"), encoding="utf-8").read()
        f = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "series_des_versions"][0]
        appels = {ast.unparse(n.func) for n in ast.walk(f) if isinstance(n, ast.Call)}
        ok("T5 la série vient de mod_courbe.courbe_du_compte (une seule fabrication)",
           "mod_courbe.courbe_du_compte" in appels and not any("valorisee" in a for a in appels), sorted(appels)[:6])
    essai("T5", t5)

    # T6 — k BRANCHÉ SUR CES SÉRIES : le fichier posé au chemin du juge, relu par `lire_les_series_des_versions_envoyees`,
    # donne à `compter_les_essais` une série par version avec opérations ; k des 245 versions TTE à ±5 % de REFK
    # (A-1127 ; 200 000 tirages, générateur neuf de la graine de l'expert, comme l'épreuve E1b de la ressemblance)
    def t6():
        refs = json.load(open(os.path.join(racine, REFERENCES_REFK), encoding="utf-8"))["references"]
        tmp6 = tempfile.mkdtemp(prefix="SERIESK_T6_")
        try:
            os.makedirs(os.path.join(tmp6, "programmes"))
            for n in os.listdir(prog):
                if n.endswith(".py"):
                    shutil.copy(os.path.join(prog, n), os.path.join(tmp6, "programmes", n))
            os.makedirs(os.path.join(tmp6, "donnees"))
            shutil.copy(os.path.join(racine, "donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv"),
                        os.path.join(tmp6, "donnees"))
            # A-1294 (05-12-2026) : le juge lit un RELEVÉ de morceaux ; la chaîne d'épreuve et son morceau sont posés
            # par l'outil unique (tests/outils/POSER_DES_SERIES_EN_MORCEAUX.py), qui appelle l'écrivain officiel
            import importlib.util
            import VERIFIER_LA_CHAINE as VC
            spec = importlib.util.spec_from_file_location(
                "poser_t6", os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils",
                                         "POSER_DES_SERIES_EN_MORCEAUX.py"))
            outil = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(outil)
            tte = set(mat["tte"])
            outil.poser(tmp6, VC.dossier(tmp6, "FICTIVE", "SERIESK"),
                        [[l for l in lignes if l[0] in tte] + [[mat["tte"][0], d, 0.0] for d in cal
                                                               if d not in par_v[mat["tte"][0]]
                                                               and not any(d in par_v[v] for v in tte)]],
                        ["FICTIVE-SERIESK"], K, VC, CT)
            X, raison = K.lire_les_series_des_versions_envoyees(tmp6, "FICTIVE-SERIESK")
            ok("T6a le juge relit une série par version TTE avec opérations", X is not None and len(X) == len(tte),
               (raison, None if X is None else len(X)))
            X = np.array(X)
            k = K.k_de_la_barre(K._barre_du_maximum(K._racine_de_la_correlation(X), np.random.default_rng(K.GRAINE),
                                                    refs["tirages_des_sous_familles"], 0.05), 0.05)
            ref_tte = refs["sous_familles"]["TTE"]
            tol = refs["tolerance_relative_du_k_simule"]
            ok("T6b k des 245 versions TTE, sur les séries RELUES du fichier de la moulinette, à ±%.0f %% de %.2f (REFK)"
               % (100 * tol, ref_tte), abs(k - ref_tte) <= tol * ref_tte, round(k, 3))
            d = K.compter_les_essais(list(X), tmp6, "2026-12-02T02:00:00+01:00", table=K.lire_les_seuils(racine),
                                 entrees_du_registre={})
            ok("T6c compter_les_essais sur ces séries : k = ⌈k prudent⌉ borné à 245, sans autre stratégie jugée",
               d["k"] == d["k_des_versions"] == min(int(np.ceil(d["mesure"]["k_prudent"] - 1e-9)), len(tte))
               and d["autres_strategies_jugees"] == 0 and d["k"] >= 1, (d["k"], round(d["mesure"]["k_prudent"], 2)))
        finally:
            shutil.rmtree(tmp6, ignore_errors=True)
    essai("T6", t6)

    print("ROUGES : %d %s" % (len(rouges), rouges))
    return len(rouges)


def main(argv):
    """La ligne de commande. ① RÔLE — fabriquer le matériau, jouer Z0 puis les sabotages, rendre le code.
    ② CONTEXTE D'APPEL — à la main, la certification. ③ ENTRÉE — `argv`. ④ CONDITIONS D'ENTRÉE — voir l'en-tête.
    ⑤ SORTIE — UNE valeur : le code de sortie. [rend: 1] ⑥ TRAITEMENT — voir l'en-tête ⑥. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731, R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche ; fichiers temporaires. ⑪ TERMINAISON — rend la
    main. [sort: non]"""
    if len(argv) >= 5 and argv[1] == "--cas":
        try:
            return 1 if cas(argv[2], argv[3], argv[4]) else 0
        except Exception as e:  # noqa: BLE001 — R-734
            print("CAS IMPOSSIBLE : %s: %s" % (type(e).__name__, e))
            return 2
    if len(argv) < 2:
        print(__doc__.split("USAGE")[1].split("①")[0])
        return 2
    racine = os.path.abspath(argv[1])
    manque = [p for p in [os.path.join("programmes", n) for n in (JV_, KR_, "CONTRATS_DES_FICHIERS.py",
                                                                  "MODULE_COURBE_DU_COMPTE.py", "MODULE_JUGEMENT.py",
                                                                  "JUGE_DES_STRATEGIES.py")]
              + ["donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv",
                 "donnees/combinatoires/TEMOIN_RESULTATS_C5E10-OBS-V1_E01.csv",
                 "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv", REFERENCES_REFK]
              if not os.path.isfile(os.path.join(racine, p))]
    if manque:
        print("DONNÉE MANQUANTE : %s" % ", ".join(manque))
        return 2
    demande = argv[2] if len(argv) > 2 else None
    if demande and demande != "--saboter" and demande not in SABOTAGES:
        print("SABOTAGE INCONNU : %s" % demande)
        return 2
    fd, materiau = tempfile.mkstemp(prefix="SERIESK_materiau_", suffix=".pkl")
    os.close(fd)
    try:
        try:
            ecarts, description = fabriquer_le_materiau(racine, materiau)
        except Exception as e:  # noqa: BLE001 — R-734
            print("MATÉRIAU IMPOSSIBLE : %s: %s" % (type(e).__name__, e))
            return 2
        print("== matériau : %s · écarts au témoin : %d" % (description, ecarts))
        if ecarts:
            print("VERDICT : NON CONFORME (le jeu ne redonne pas le témoin)")
            return 1
        code, sortie = lancer(racine, None, materiau)
        print("== Z0 (code %d)\n%s" % (code, sortie))
        if code != 0:
            print("VERDICT : NON CONFORME (Z0 n'est pas vert)")
            return 2 if code == 2 else 1
        if not demande:
            print("VERDICT : conforme")
            return 0
        noms = list(SABOTAGES) if demande == "--saboter" else [demande]
        muets, introuvables = [], []
        for nom in noms:
            c, s = lancer(racine, nom, materiau)
            rouges = [l.strip() for l in s.splitlines() if l.strip().startswith("ROUGE ") or "a levé" in l]
            if c == 2 and "CIBLE INTROUVABLE" in s:
                introuvables.append(nom)
                print("  INTROUVABLE %s : %s" % (nom, s.strip()))
            elif c == 0:
                muets.append(nom)
                print("  MUET   %s : aucun cas ne rougit" % nom)
            else:
                print("  MORD   %s : %s" % (nom, rouges[0] if rouges else s.strip().splitlines()[-1]))
        print("SABOTAGES : %d joués · %d mordent · %d muets %s · %d introuvables %s"
              % (len(noms), len(noms) - len(muets) - len(introuvables), len(muets), muets, len(introuvables),
                 introuvables))
        if introuvables:
            return 2
        if muets:
            print("VERDICT : NON CONFORME (sabotage muet)")
            return 1
        print("VERDICT : conforme")
        return 0
    finally:
        os.remove(materiau)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
