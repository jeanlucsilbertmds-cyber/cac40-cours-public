#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_RECALAGE_DE_LA_LOI — le recalage de « loi= » et l'ajout d'une ligne par VERSER, puis leurs sabotages.
Écrit le Mer 09-12-2026 (Paris), correction du lot A-1349 (relecture neuve « À CORRIGER », défauts D1 et EMPREINTE).
Simulation uniquement : aucun ordre réel, jamais. N'écrit que dans des dossiers temporaires ; ne joue aucune stratégie.

USAGE
    python3 -B tests/EPREUVES_DU_RECALAGE_DE_LA_LOI_Mer_09-12-2026.py <racine> [--saboter]
    python3 -B tests/EPREUVES_DU_RECALAGE_DE_LA_LOI_Mer_09-12-2026.py --un-cas <CAS> <racine>   (protocole du prouveur)

LE SENS EN TÊTE. La grille R-505 v2 (donnees/GRILLE_R505_V2.csv) porte, dans le constat de sa ligne LOI-EMPREINTE,
l'empreinte « loi= » de la loi lue par le juge ; le contrôleur (programmes/CONTROLER_LA_GRILLE.py, fiche ⑧) rougit
quand la loi change, « jusqu'à ce qu'un relecteur ait relu chaque ligne contre la loi nouvelle et recopié les deux
empreintes ». Le 09-12-2026, « loi= » se recopiait par un script hors du dépôt ; et la condition d'A-1349
(« EssaisRessemblance verte avant le premier verdict réel ») n'avait pas de ligne, donc la porte du verdict ne la
voyait pas. VERSER_LES_FRAGMENTS_DE_LA_GRILLE fait désormais les deux gestes ; cette épreuve les éprouve.
V1 : « loi= » ne se recale qu'avec une relecture NOMMÉE (colonne `relecture_de_la_loi`), et il vaut alors exactement
`CONTROLER_LA_GRILLE.controler(...)['empreintes']['loi']` ; sans la colonne, jamais. V2 : une ligne nouvelle se
DÉCLARE (`nouvelle` = « oui »), complète, et jamais sur un identifiant existant. V3 : sur la VRAIE grille et la VRAIE
copie de la loi (R-732), la ligne E5-K-CALIBRAGE-VERT est étape 5, sans faute ; BRANCHÉE depuis le 10-12-2026
(PORTES_DU_PREMIER_VERDICT), elle n'est plus dans les lignes non branchées ; remise DÉCIDÉ_NON_BRANCHÉ sur une copie de
la grille, la porte du verdict la nomme. V4 (relecture neuve du 09-12-2026, défaut (1)) : une relecture qui porte « loi=… » est refusée,
et le contrôleur rejoué rapporte un « loi= » faux.
① RÔLE — Éprouver ces trois propriétés ; puis chaque sabotage doit faire rougir SON cas (R-731).
② CONTEXTE D'APPEL — À la main, avant toute livraison qui touche VERSER, la grille ou la copie de la loi ; le prouveur.
③ ENTRÉE — la racine d'un dépôt (copie ou arbre de travail ; rien n'y est écrit).
④ CONDITIONS D'ENTRÉE — programmes/, donnees/GRILLE_R505_V2.csv, et les deux copies que nomment
  CONTRATS.LOI_R505_V2_EN_ATTENTE_D_I1 et CONTRATS.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1, sous la racine.
⑤ SORTIE — Un code : 0 tout vert (et, avec --saboter, chaque sabotage mord) ; 1 sinon ; 2 usage.
⑥ TRAITEMENT — chaque cas dans un processus neuf ; V1 et V2 dans un dossier jetable qui porte les trois programmes,
  la vraie grille et les deux vraies copies ; un sabotage : une copie en vrais fichiers de programmes/, donnees/,
  gouvernance/ et du dossier des copies de la loi, le texte remplacé (une occurrence exactement ;
  plusieurs textes pour un sabotage CONJOINT), le cas rejoué.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 (un sabotage qui ne mord pas : l'épreuve est une décoration), R-732 (V3 sur la vraie ligne),
  R-734 (un cas qui ne peut pas tourner est rouge).
⑨ CE QUI CLOCHE — V1 change la loi en ajoutant une phrase à la ligne du titre de l'étape 5 : si ce titre disparaît, V1
  rougit (dit). V3 dit que la porte NOMME la ligne ; il ne prouve pas que le juge l'appelle (le juge appelle
  `motifs_de_refus_du_verdict` par `JUGER_UNE_FICHE._refus_de_la_grille` : mesuré à la main le 09-12-2026, 2 manques).
  La relecture nommée n'est pas prouvée (fiche ⑨ (2) de VERSER).
⑩ EFFET — Écrit et efface des dossiers temporaires ; affiche.
⑪ TERMINAISON — Rend la main ; chaque processus fils est borné à 600 s.
"""
import csv
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
NOUVELLE_LIGNE = "E5-K-CALIBRAGE-VERT"
RELECTURE = "relecture de l'épreuve V1, faite par l'épreuve"
COLONNES_DU_FRAGMENT = ["identifiant", "nouvelle", "libelle", "role", "etape", "decisions", "phrase_de_la_loi",
                        "seuils_de_la_loi", "fonction", "epreuve", "etat", "constat", "relecture_de_la_loi"]


def _module(dossier, nom):
    """Charge un programme d'un dossier programmes/, sous un nom propre au dossier. ①charger ②les cas ③dossier, nom
    ④— ⑤le module ⑥importlib ⑦— ⑧deux dossiers ne se mélangent pas ⑨— ⑩exécute le module ⑪rend. [rend: 1] [sort: non]"""
    p = os.path.join(dossier, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    spec = importlib.util.spec_from_file_location(nom, os.path.join(p, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def _jetable(racine):
    """Dossier jetable : les trois programmes, la vraie grille, les deux vraies copies (R-732). ①préparer ②V1, V2
    ③racine ④④ du programme ⑤DEUX valeurs : le dossier, le module des contrats ⑥copies ⑦— ⑧rien n'est écrit dans la
    racine ⑨— ⑩écrit un dossier temporaire ⑪rend. [rend: 2] [sort: non]"""
    C = _module(racine, "CONTRATS_DES_FICHIERS")
    t = tempfile.mkdtemp(prefix="recalage_loi_")
    for f in ("CONTRATS_DES_FICHIERS.py", "CONTROLER_LA_GRILLE.py", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py"):
        os.makedirs(os.path.join(t, "programmes"), exist_ok=True)
        shutil.copyfile(os.path.join(racine, "programmes", f), os.path.join(t, "programmes", f))
    for rel in (C.GRILLE_R505, C.LOI_R505_V2_EN_ATTENTE_D_I1, C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1):
        os.makedirs(os.path.dirname(os.path.join(t, rel)), exist_ok=True)
        shutil.copyfile(os.path.join(racine, rel), os.path.join(t, rel))
    return t, C


def _fragment(t, nom, lignes):
    """Écrit un fragment « ; ». ①écrire ②V1, V2 ③dossier, nom, lignes (dictionnaires) ④— ⑤le chemin ⑥csv ⑦— ⑧—
    ⑨— ⑩écrit ⑪rend. [rend: 1] [sort: non]"""
    f = os.path.join(t, nom)
    with open(f, "w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=COLONNES_DU_FRAGMENT, delimiter=";", lineterminator="\n")
        w.writeheader()
        for ligne in lignes:
            w.writerow({c: ligne.get(c, "") for c in COLONNES_DU_FRAGMENT})
    return f


def _grille(t, C):
    """Rend les lignes de la grille du dossier, par identifiant, dans l'ordre. [rend: 1] [sort: non]"""
    with open(os.path.join(t, C.GRILLE_R505), encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h, delimiter=";"))


def v1(racine):
    """V1 — « loi= » : la loi de la copie jetable reçoit une phrase ; le contrôleur dit « la loi a changé » ; une
    relecture VIDE arrête (message de la boucle : colonne nommée) ; une relecture sur une autre ligne arrête ; une
    relecture sans loi nommée arrête ; un versement SANS la colonne laisse « loi= » intact ; une relecture nommée, la
    loi nommée → code 0, « loi= » égal à `controler()['empreintes']['loi']`, la faute disparaît, le constat dit
    « relecture déclarée » et l'ancienne valeur ; `recaler_la_loi` refuse une relecture vide. [rend: 2] [sort: non]"""
    t, C = _jetable(racine)
    try:
        V = _module(t, "VERSER_LES_FRAGMENTS_DE_LA_GRILLE")
        G = _module(t, "CONTROLER_LA_GRILLE")
        # chemins ABSOLUS dans le jetable : `lire_une_source` lit d'abord un chemin relatif depuis le dossier courant
        loi, bkl = (os.path.join(t, x) for x in (C.LOI_R505_V2_EN_ATTENTE_D_I1,
                                                 C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1))
        chemin_loi = loi
        texte = open(chemin_loi, encoding="utf-8").read().split("\n")
        rang = [i for i, x in enumerate(texte) if "**ÉTAPE 5 —" in x]
        if len(rang) != 1:
            return False, "titre de l'étape 5 trouvé %d fois dans la loi (⑨ du programme)" % len(rang)
        texte[rang[0]] += " Phrase ajoutée par l'épreuve V1."
        open(chemin_loi, "w", encoding="utf-8").write("\n".join(texte))
        a_change = lambda: any("la loi a changé" in f for f in G.controler(t, None, loi, bkl)["fautes"])
        grille = lambda: open(os.path.join(t, C.GRILLE_R505), "rb").read()
        porte = lambda: [l for l in _grille(t, C) if l["identifiant"] == G.LIGNE_D_EMPREINTE][0]["constat"]
        avant_tout, ancienne = a_change(), V.MOTIF_LOI.findall(porte())
        g0 = grille()
        d = {k: [] for k in "bcdfe"}
        cb = V.verser(t, [_fragment(t, "VIDE.csv", [{"identifiant": G.LIGNE_D_EMPREINTE}])], dire=d["b"].append,
                      source_loi=loi, source_backlog=bkl)
        cc = V.verser(t, [_fragment(t, "AILLEURS.csv", [{"identifiant": "E5-K", "relecture_de_la_loi": RELECTURE,
                                                         "constat": "BRANCHÉ — V1"}])], dire=d["c"].append,
                      source_loi=loi, source_backlog=bkl)
        cd = V.verser(t, [_fragment(t, "SANS_LOI.csv", [{"identifiant": G.LIGNE_D_EMPREINTE,
                                                         "relecture_de_la_loi": RELECTURE}])], dire=d["d"].append)
        inchange = grille() == g0
        sans = os.path.join(t, "SANS_COLONNE.csv")
        open(sans, "w", encoding="utf-8").write("identifiant;constat\nE5-K;BRANCHÉ — versement sans relecture (V1)\n")
        cf = V.verser(t, [sans], dire=d["f"].append, source_loi=loi, source_backlog=bkl)
        intact = V.MOTIF_LOI.findall(porte()) == ancienne and a_change()
        # défaut (2) de la relecture neuve du 09-12-2026 : pas de passage en silence
        trace = any(x.startswith("loi= non recalé : aucune relecture nommée") for x in d["f"])
        ce = V.verser(t, [_fragment(t, "RELU.csv", [{"identifiant": G.LIGNE_D_EMPREINTE,
                                                     "relecture_de_la_loi": RELECTURE}])], dire=d["e"].append,
                      source_loi=loi, source_backlog=bkl)
        attendue = G.controler(t, None, loi, bkl)["empreintes"]["loi"]
        portee, apres = V.MOTIF_LOI.findall(porte()), a_change()
        dit = ("relecture déclarée : " + RELECTURE) in porte() and ("avant : " + ancienne[0]) in porte()
        try:
            V.recaler_la_loi(porte(), attendue, "  ")
            leve = False
        except ValueError:
            leve = True
        ok = (avant_tout and len(ancienne) == 1 and cb == 2 and any("relecture_de_la_loi vide" in x for x in d["b"])
              and cc == 2 and any("hors de la ligne" in x for x in d["c"]) and cd == 2 and inchange
              and cf == 0 and intact and trace and ce == 0 and portee == [attendue] and not apres and dit and leve)
        return ok, ("loi changée vue %s · vide : %s · ailleurs : %s · sans loi : %s · grille inchangée %s · sans colonne :"
                    " code %s, loi= intacte %s, dit %s · relu : code %s, loi= = controler %s, faute partie %s, constat dit %s ·"
                    " recaler_la_loi refuse le vide %s" % (avant_tout, cb, cc, cd, inchange, cf, intact, trace, ce,
                                                            portee == [attendue], not apres, dit, leve))
    finally:
        shutil.rmtree(t, ignore_errors=True)


def v2(racine):
    """V2 — ligne nouvelle : un identifiant inconnu SANS `nouvelle` arrête ; complet avec « oui » → code 0, ajoutée à la
    FIN, dite (« LIGNE AJOUTÉE »), et l'empreinte des lignes recalée (le contrôleur ne dit pas « les lignes de la grille
    ont changé ») ; incomplète → arrêt ; « oui » sur une ligne existante, même recopiée à l'identique → arrêt.
    [rend: 2] [sort: non]"""
    t, C = _jetable(racine)
    try:
        V = _module(t, "VERSER_LES_FRAGMENTS_DE_LA_GRILLE")
        G = _module(t, "CONTROLER_LA_GRILLE")
        loi, bkl = (os.path.join(t, x) for x in (C.LOI_R505_V2_EN_ATTENTE_D_I1,
                                                 C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1))
        lignes = _grille(t, C)
        e5k = [l for l in lignes if l["identifiant"] == "E5-K"][0]
        neuve = dict(e5k, identifiant="E5-K-EPREUVE-V2", fonction="", epreuve="", etat="DÉCIDÉ_NON_BRANCHÉ",
                     constat="NON BRANCHÉE — ligne de l'épreuve V2")
        g0 = open(os.path.join(t, C.GRILLE_R505), "rb").read()
        d = {k: [] for k in "abcd"}
        ca = V.verser(t, [_fragment(t, "SANS_OUI.csv", [neuve])], ecrire=False, dire=d["a"].append)
        cc = V.verser(t, [_fragment(t, "INCOMPLETE.csv", [dict(neuve, nouvelle="oui", phrase_de_la_loi="")])],
                      ecrire=False, dire=d["c"].append)
        cd = V.verser(t, [_fragment(t, "EXISTE.csv", [dict(e5k, nouvelle="oui")])], ecrire=False, dire=d["d"].append)
        inchange = open(os.path.join(t, C.GRILLE_R505), "rb").read() == g0
        cb = V.verser(t, [_fragment(t, "OUI.csv", [dict(neuve, nouvelle="oui")])], dire=d["b"].append)
        apres = _grille(t, C)
        fautes = G.controler(t, None, loi, bkl)["fautes"]
        ok = (ca == 2 and any("inconnu de la grille" in x for x in d["a"]) and cc == 2
              and any("incomplète" in x and "phrase_de_la_loi" in x for x in d["c"]) and cd == 2
              and any("déclarée nouvelle" in x for x in d["d"]) and inchange and cb == 0
              and len(apres) == len(lignes) + 1 and apres[-1]["identifiant"] == "E5-K-EPREUVE-V2"
              and apres[-1]["etat"] == "DÉCIDÉ_NON_BRANCHÉ" and any(x.startswith("LIGNE AJOUTÉE") for x in d["b"])
              and not any("les lignes de la grille ont changé" in f for f in fautes)
              and not any("E5-K-EPREUVE-V2" in f for f in fautes))
        return ok, ("sans oui : %s · incomplète : %s · existante : %s · grille inchangée %s · ajoutée : code %s, %d → %d"
                    " lignes, dernière %s · fautes qui la nomment ou disent les lignes changées : %d" % (
                        ca, cc, cd, inchange, cb, len(lignes), len(apres), apres[-1]["identifiant"],
                        sum("E5-K-EPREUVE-V2" in f or "les lignes de la grille ont changé" in f for f in fautes)))
    finally:
        shutil.rmtree(t, ignore_errors=True)


def v4(racine):
    """V4 — défaut (1) de la relecture neuve du 09-12-2026 : (a) le cas mesuré par le relecteur, une relecture
    « relu ; voir loi=000…0 », ARRÊTE (code 2) par le refus du texte (message « porte « loi= » »), grille inchangée ;
    (b) `fautes_d_empreinte` rejoue le contrôleur et RAPPORTE la faute « la loi a changé » sur une grille dont « loi= »
    est faux, et aucune après un recalage juste. [rend: 2] [sort: non]"""
    t, C = _jetable(racine)
    try:
        V = _module(t, "VERSER_LES_FRAGMENTS_DE_LA_GRILLE")
        G = _module(t, "CONTROLER_LA_GRILLE")
        loi, bkl = (os.path.join(t, x) for x in (C.LOI_R505_V2_EN_ATTENTE_D_I1,
                                                 C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1))
        texte = open(loi, encoding="utf-8").read().split("\n")
        rang = [i for i, x in enumerate(texte) if "**ÉTAPE 5 —" in x]
        if len(rang) != 1:
            return False, "titre de l'étape 5 trouvé %d fois dans la loi" % len(rang)
        texte[rang[0]] += " Phrase ajoutée par l'épreuve V4."
        open(loi, "w", encoding="utf-8").write("\n".join(texte))
        grille = os.path.join(t, C.GRILLE_R505)
        g0 = open(grille, "rb").read()
        d = []
        ca = V.verser(t, [_fragment(t, "PIEGE.csv", [{"identifiant": G.LIGNE_D_EMPREINTE,
                                                      "relecture_de_la_loi": "relu ; voir loi=" + "0" * 64}])],
                      dire=d.append, source_loi=loi, source_backlog=bkl)
        inchange = open(grille, "rb").read() == g0
        refus_du_texte = any("porte « loi= » ou « lignes= »" in x for x in d)
        f_faux = V.fautes_d_empreinte(t, grille, loi, bkl)[0]
        cb = V.verser(t, [_fragment(t, "RELU.csv", [{"identifiant": G.LIGNE_D_EMPREINTE,
                                                     "relecture_de_la_loi": RELECTURE}])],
                      dire=lambda x: None, source_loi=loi, source_backlog=bkl)
        f_juste = V.fautes_d_empreinte(t, grille, loi, bkl)
        ok = ca == 2 and inchange and refus_du_texte and bool(f_faux) and cb == 0 and f_juste == ("", "")
        return ok, ("piège : code %s, grille inchangée %s, refus du texte %s · faute rapportée sur loi= faux %s · "
                    "recalage juste : code %s, aucune faute %s" % (ca, inchange, refus_du_texte, bool(f_faux), cb,
                                                                   f_juste == ("", "")))
    finally:
        shutil.rmtree(t, ignore_errors=True)


def v3(racine):
    """V3 — VRAIE ligne (R-732) : E5-K-CALIBRAGE-VERT est dans la grille, étape 5, DÉCIDE, sans faute qui la nomme.
    Depuis le 10-12-2026 (A-1371 ①, branche travail-portes-du-premier-verdict) elle est BRANCHÉE sur
    `PORTES_DU_PREMIER_VERDICT.refus_du_calibrage` : sur la vraie grille, elle n'est plus dans `non_branchees_du_verdict`
    (c'est la porte du premier verdict qui refuse, par ce qu'elle lit). La propriété d'avant reste éprouvée sur une
    COPIE de la grille où cette seule ligne est remise DÉCIDÉ_NON_BRANCHÉ (fonction et épreuve vidées) : le contrôleur
    la range dans `non_branchees_du_verdict` et `motifs_de_refus_du_verdict` la nomme — sinon une ligne non branchée
    ne retiendrait plus le verdict (sabotage SV3). [rend: 2] [sort: non]"""
    C = _module(racine, "CONTRATS_DES_FICHIERS")
    G = _module(racine, "CONTROLER_LA_GRILLE")
    loi, bkl = (os.path.join(racine, x) for x in (C.LOI_R505_V2_EN_ATTENTE_D_I1,
                                                  C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1))
    toutes = _grille(racine, C)
    ligne = [l for l in toutes if l["identifiant"] == NOUVELLE_LIGNE]
    if len(ligne) != 1:
        return False, "%s : %d ligne(s) dans la grille" % (NOUVELLE_LIGNE, len(ligne))
    ligne = ligne[0]
    r = G.controler(racine, None, loi, bkl)
    fautes = [f for f in r["fautes"] if NOUVELLE_LIGNE in f]
    if ligne["etat"] == "BRANCHÉ":
        reel = ligne["fonction"].strip() != "" and NOUVELLE_LIGNE not in r["non_branchees_du_verdict"]
    else:
        reel = (ligne["etat"] == "DÉCIDÉ_NON_BRANCHÉ" and NOUVELLE_LIGNE in r["non_branchees_du_verdict"])
    t = tempfile.mkdtemp(prefix="recalage_v3_")
    try:
        g = os.path.join(t, "grille_v3.csv")
        with open(os.path.join(racine, C.GRILLE_R505), encoding="utf-8", newline="") as h:
            entete = next(csv.reader(h, delimiter=";"))
        with open(g, "w", encoding="utf-8", newline="") as h:
            w = csv.DictWriter(h, fieldnames=entete, delimiter=";", lineterminator="\n")
            w.writeheader()
            for l in toutes:
                w.writerow(dict(l, etat="DÉCIDÉ_NON_BRANCHÉ", fonction="", epreuve="")
                           if l["identifiant"] == NOUVELLE_LIGNE else l)
        r2 = G.controler(racine, g, loi, bkl)
        motifs = G.motifs_de_refus_du_verdict(racine, g, loi, bkl)
    finally:
        shutil.rmtree(t, ignore_errors=True)
    nommee = [m for m in motifs if NOUVELLE_LIGNE in m and "non branché" in m]
    ok = (ligne["etape"] == "5" and ligne["role"] == "DÉCIDE" and not fautes and reel
          and NOUVELLE_LIGNE in r2["non_branchees_du_verdict"] and len(nommee) == 1)
    return ok, ("vraie grille : état %s, étape %s, rôle %s, fonction %r · fautes qui la nomment : %d · dans le verdict : "
                "%s · copie remise non branchée : dans le verdict %s, motif de la porte : %s") % (
        ligne["etat"], ligne["etape"], ligne["role"], ligne["fonction"], len(fautes),
        NOUVELLE_LIGNE in r["non_branchees_du_verdict"], NOUVELLE_LIGNE in r2["non_branchees_du_verdict"], nommee[:1])


CAS = (("V1", v1), ("V2", v2), ("V3", v3), ("V4", v4))
# (nom, programme, texte exact, remplacement, cas visé) — chacun doit faire rougir SON cas
SABOTAGES = (
    ("SV1_relecture_vide_admise", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "                    if not texte:\n", "                    if False:\n", "V1"),
    ("SV1b_recaler_sans_relecture", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '        raise ValueError("relecture de la loi vide")\n', "        pass\n", "V1"),
    ("SV1c_recopie_fausse", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '    nouveau = MOTIF_LOI.sub("loi=" + neuve, constat, count=1)\n', "    nouveau = constat\n", "V1"),
    ("SV1d_recalage_a_chaque_versement", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "    nouvelles, relecture = [], None ", '    nouvelles, relecture = [], ("SABOT", "relecture supposée") ', "V1"),
    ("SV2_ligne_inconnue_admise", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '                if nouv != "oui":\n', "                if False:\n", "V2"),
    ("SV2b_ligne_incomplete_admise", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "                if not ident.strip() or vides:\n", "                if not ident.strip():\n", "V2"),
    ("SV2c_nouvelle_sur_existante", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '            if nouv == "oui" and ident in par_id and', '            if False and', "V2"),
    # relecture neuve du 09-12-2026 : (3) SV1 seul mord par le message ; les DEUX gardes retirées ensemble
    ("SV1_SV1b_conjoint", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     [("                    if not texte:\n", "                    if False:\n"),
      ('        raise ValueError("relecture de la loi vide")\n', "        pass\n")], None, "V1"),
    # (2) : le passage en silence
    ("SV5_passage_silencieux", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '        dire("loi= non recalé : aucune relecture nommée")\n', "        pass\n", "V1"),
    # (1) : le texte de relecture qui porte une empreinte ; le contrôleur non rejoué ; les deux ensemble
    ("SV4_relecture_porte_une_empreinte", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     "                    if EMPREINTE_ECRITE.search(texte):", "                    if False:", "V4"),
    ("SV4b_controleur_non_rejoue", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     '    return (next((f for f in fautes if FAUTE_LOI in f), ""), next((f for f in fautes if FAUTE_LIGNES in f), ""))',
     '    return ("", "")', "V4"),
    ("SV4c_les_deux_ensemble", "VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py",
     [("                    if EMPREINTE_ECRITE.search(texte):", "                    if False:"),
      ('    return (next((f for f in fautes if FAUTE_LOI in f), ""), next((f for f in fautes if FAUTE_LIGNES in f), ""))',
       '    return ("", "")')], None, "V4"),
    ("SV3_porte_aveugle", "CONTROLER_LA_GRILLE.py", "                du_verdict.append(ident)\n",
     "                pass\n", "V3"),
)


def un_cas(nom, racine):
    """Joue un cas, rend (vert, détail). [rend: 2] [sort: non]"""
    try:
        return dict(CAS)[nom](racine)
    except Exception as e:  # noqa: BLE001 — une exception est un rouge (R-734)
        return False, "EXCEPTION %s: %s" % (type(e).__name__, e)


def main(argv):
    """Verdict. ① RÔLE — cas, puis sabotages. ⑤ SORTIE — 0, 1 ou 2. [rend: 1] [sort: non]"""
    if argv[1:2] == ["--un-cas"]:
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        ok, d = un_cas(argv[2], os.path.abspath(argv[3]))
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", argv[2], d[:700]))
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
                           capture_output=True, text=True, timeout=600)
        rouge |= p.returncode != 0
        print((p.stdout + p.stderr).strip()[-800:])
    if rouge or "--saboter" not in opts:
        print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert"))
        return 1 if rouge else 0
    C = _module(racine, "CONTRATS_DES_FICHIERS")
    travail = tempfile.mkdtemp(prefix="recalage_loi_sab_")
    try:
        for nom, prog, avant, apres, vise in SABOTAGES:
            sab = os.path.join(travail, nom)
            shutil.copytree(os.path.join(racine, "programmes"), os.path.join(sab, "programmes"),
                            ignore=shutil.ignore_patterns("__pycache__"))
            for d in ("donnees", "gouvernance"):
                shutil.copytree(os.path.join(racine, d), os.path.join(sab, d),
                                ignore=shutil.ignore_patterns("cours_maitre.csv", "sources_indice", "historique*",
                                                              "types_de_marche", "combinatoires"))
            for rel in (C.LOI_R505_V2_EN_ATTENTE_D_I1, C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1):   # A-1679 : la loi est au REGISTRE
                os.makedirs(os.path.dirname(os.path.join(sab, rel)), exist_ok=True)
                shutil.copyfile(os.path.join(racine, rel), os.path.join(sab, rel))
            f = os.path.join(sab, "programmes", prog)
            texte = open(f, encoding="utf-8").read()
            paires = avant if isinstance(avant, list) else [(avant, apres)]    # un sabotage conjoint : plusieurs
            manque = [a for a, _b in paires if texte.count(a) != 1]
            if manque:
                print("NON APPLICABLE %s (%d remplacement(s) sans occurrence unique)" % (nom, len(manque)))
                rouge = True
                continue
            for a, b in paires:
                texte = texte.replace(a, b)
            open(f, "w", encoding="utf-8").write(texte)
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un-cas", vise, sab],
                               capture_output=True, text=True, timeout=600)
            mord = p.returncode == 1
            rouge |= not mord
            print("%s %-34s vise %s · %s" % ("MORD       " if mord else "NE MORD PAS", nom, vise,
                                             (p.stdout + p.stderr).strip()[-260:]))
            shutil.rmtree(sab, ignore_errors=True)
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print("VERDICT : %s" % ("ÉCHEC" if rouge else "tout est vert, chaque sabotage mord"))
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
