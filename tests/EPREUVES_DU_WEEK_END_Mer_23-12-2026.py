#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_WEEK_END — Mer 23-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

① RÔLE — Prouver que les épreuves longues sorties de la nuit (R) sont choisies sans regarder aucun résultat, absentes de la
  nuit, demandées une seule fois par week-end, et que le radar crie quand leur passage manque ou échoue.
② CONTEXTE D'APPEL — Chaque nuit par programmes/CERTIFIER_LA_VERSION.py ; à la main :
  python3 tests/EPREUVES_DU_WEEK_END_Mer_23-12-2026.py <racine> [--saboter]
③ ENTRÉE — La racine du dépôt.
④ CONDITIONS D'ENTRÉE — git, bash et PyYAML présents.
⑤ SORTIE — Une ligne par cas, puis un code : 0 tout est juste (avec --saboter : chaque sabotage fait rougir le cas qu'il vise),
  1 sinon, 2 si un sabotage ne s'applique plus ou si un outil manque.
  [rend: 1]
⑥ TRAITEMENT — R1 la règle de R sur une petite table · R2 R ne change pas quand on ajoute ou retire un résultat · R3 une VRAIE
  ligne de journal et la VRAIE table (R-732) · N1 la
  tranche puis la réunion de la nuit jouent tout sauf R et le disent · N2 la réunion nomme les épreuves longues restées la nuit · D1 deux envois la même semaine n'en font qu'un · D4 une
  poussée refusée rougit · D5 le sort de la demande décide · D6 un code inconnu du relais n'est pas demandé · D2 le
  relais fabriqué lit cette demande et passe son nom au circuit · D3 le circuit range le nom avec le résultat · J1 à J12 le
  jugement du passage · M1 le maillon 21 du radar.
⑦ UNITÉ — Des secondes (durées), des semaines ISO.
⑧ POURQUOI — Décision de Jean-Luc du 23-12-2026 à 14h09 (« je suis OK pour A1 ») et superviseur R-759 du même jour
  (« ARRÊTER ET SIMPLIFIER ») : une liste, un passage nommé, un radar qui ne lit que lui.
⑨ CE QUI CLOCHE — GitHub n'est pas joué : le relais et le pas du circuit le sont par bash, avec un faux gh et un faux unshare.
  Le radar entier n'est pas lancé : son maillon 21 est tiré du fichier et exécuté seul. Le déclenchement du samedi dans
  ALIMENTER_GITHUB.main est éprouvé par tests/EPREUVES_D_ALIMENTER_GITHUB_Sam_28-11-2026.py (E24).
⑩ EFFET — Écrit dans un dossier jetable, effacé.
⑪ TERMINAISON — Sort par sys.exit ; chaque sous-processus est borné.
  [sort: oui]
"""
import argparse
import ast
import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date

try:
    import yaml
except ImportError:
    print("ARRÊT : PyYAML manquant")
    sys.exit(2)
if not shutil.which("git"):
    print("ARRÊT : git manquant")
    sys.exit(2)

GIT_ENV = dict(os.environ, GIT_AUTHOR_NAME="banc", GIT_AUTHOR_EMAIL="banc@invalid", GIT_COMMITTER_NAME="banc",
               GIT_COMMITTER_EMAIL="banc@invalid", LC_ALL="C.UTF-8")
CERTIF, FAB, ALIM, JUGE, RADAR = ("CERTIFIER_LA_VERSION.py", "FABRIQUER_LE_CIRCUIT_PUBLIC.py", "ALIMENTER_GITHUB.py",
                                  "JUGER_LE_WEEK_END.py", "audit_ecosysteme.py")
LUNDI, NOM = date(2026, 12, 28), "R2026S52"         # le lundi qui suit le premier week-end prévu, et son nom
ARRIVEE = "2026-12-24T12:00:00+0100"               # le programme arrive sur main le jeudi : premier dimanche le 27-12
DIMANCHE = "2026-12-27T12:00:00+0100"
VERTS = {"VingtAns": 0, "LivrerSabotsT0": 0, "LivrerSabotsT1": 0}
# recopiée telle quelle du journal du passage 51212669335 (nuit du 22 au 23-12-2026)
VRAIE_LIGNE = "  ROUGE tests/EPREUVES_D_VERITE_CONNUE_DU_JUGE_Mar_10-11-2026.py --saboter · code 124 · 5400 s\n"
FAUX_GH = '#!/bin/bash\nif [ "$1 $2" = "workflow run" ]; then printf "%s\\n" "$@" > "$FAUX_GH_JOURNAL"; fi\n'

# nom : (fichier, texte d'origine, texte saboté, cas visé)
SABOTAGES = {
    "S1_seuil_strict": (CERTIF, ", 0) >= SEUIL_DU_WEEK_END}", ", 0) > SEUIL_DU_WEEK_END}", "R1"),
    "S2_duree_inconnue_au_week_end": (CERTIF, "durees.get(cle_de(l[0], l[2]), 0) >= SEUIL_DU", "durees.get(cle_de(l[0], l[2]), 9999) >= SEUIL_DU", "R1"),
    "S3_famille_oubliee": (CERTIF, '                arguments = arguments[:-3]\n        codes.setdefault', '                pass\n        codes.setdefault', "R1"),
    "S3b_un_sabotage_long_reste_la_nuit": (CERTIF, "            if (l[0], tuple(l[2])) in codes and durees", "            if (l[0], tuple(l[2])) in codes and l[2][-1] != \"--saboter\" and durees", "R3"),
    "S4_un_resultat_entre_dans_la_regle": (JUGE, "    return CV.codes_du_week_end(", "    return {} if I.L.git(racine, 'for-each-ref', I.RL.BRANCHES_DES_RESULTATS).stdout else CV.codes_du_week_end(", "R2"),
    "S5_la_tranche_joue_r": (CERTIF, "        lancements = [l for l in lancements if cle_de(l[0], l[2]) not in week_end]\n", "", "N1"),
    "S6_la_reunion_exige_r": (CERTIF, "empreinte, [l for l in lancements if cle_de(l[0], l[2]) not in week_end])", "empreinte, lancements)", "N1"),
    "S7_la_nuit_ne_le_dit_pas": (CERTIF, "        if week_end:\n", "        if False:\n", "N1"),
    "S8_deuxieme_envoi": (ALIM, "    if deja and time.time()", "    if False and time.time()", "D1"),
    "S8b_passage_vivant_non_vu": (ALIM, 'if p["status"] != "completed" or ', "if ", "D1"),
    "S8c_poussee_refusee_tue": (ALIM, "bool(deja) or action == P.ECHEC)", "False)", "D4"),
    "S8d_code_inconnu_demande": (ALIM, "    if inconnus:", "    if False:", "D6"),
    "S8e_annule_redemande": (ALIM, 'p.get("conclusion") == "cancelled" or ', "", "D5"),
    "S8f_depot_vaut_passage": (ALIM, 'if p["status"] != "completed" or ', "if True or ", "D5"),
    "S8h_branche_vaut_resultat": (ALIM, "any(rendu[0] == 0 and not json.loads(rendu[1]).get(\"refus\")", "any(rendu[0] >= 0", "D5"),
    "S8i_refus_vaut_resultat": (ALIM, " and not json.loads(rendu[1]).get(\"refus\")", "", "D5"),
    "S7c_reculs_de_r_pardonnes": (CERTIF, "reculs_mesure and not non_jouees and", "reculs_mesure and", "N1"),
    "S15f_clone_superficiel_admis": (JUGE, 'if coupe != "false":', "if False:", "J12"),
    "S8g_redemande_tue": (ALIM, "bool(deja) or action == P.ECHEC)", "action == P.ECHEC)", "D5"),
    "S9_a_blanc_envoie": (ALIM, "    if not codes or a.a_blanc:", "    if not codes:", "D1"),
    "S10_demande_sans_nom": (FAB, '(f"nom={nom}\\n" if nom else "")', '""', "D1"),
    "S11_relais_perd_le_nom": (FAB, ' ${NOM:+-f "nom=$NOM"}', "", "D2"),
    "S12_nom_admis_hors_de_main": (FAB, '{2}$ ]] && [ "$BRANCHE" = "main" ] || {', '{2}$ ]] || {', "D2"),
    "S12b_forme_du_nom_libre": (FAB, '[[ "$valeur" =~ ^R[0-9]{4}S[0-9]{2}$ ]] && ', "", "D2"),
    "S12c_titre_sans_nom": (FAB, "${{ inputs.nom && format(' {0}', inputs.nom) || '' }}", "", "D2"),
    "S7d_longues_de_la_nuit_tues": (CERTIF, "        if longues_la_nuit:\n", "        if False:\n", "N2"),
    "S7e_seuil_strict_des_longues": (CERTIF, "if durees.get(c, 0) >= SEUIL_DU_WEEK_END)", "if durees.get(c, 0) > SEUIL_DU_WEEK_END)", "N2"),
    "S7b_titre_faux": (CERTIF, "        if non_jouees:\n", "        if False:\n", "N1"),
    "S13_nom_non_range": (FAB, '          [ -z "$NOM" ] || printf', '          true || printf', "D3"),
    "S14_jamais_du": (JUGE, "    if dimanche < premier:", "    if True:", "J1"),
    "S15_du_trop_tot": (JUGE, "    if dimanche < premier:", "    if False:", "J1"),
    "S15b_date_d_ecriture_lue": (JUGE, '"--first-parent", "-m", ', "", "J1"),
    "S15c_avant_samedi_lu": (JUGE, " and int(quand) >= samedi:", ":", "J2b"),
    "S15d_annee_civile": (JUGE, "    annee, semaine, _ = jour.isocalendar()", "    annee, semaine = jour.year, jour.isocalendar()[1]", "J9"),
    "S19b_tranches_sans_tolerance": (JUGE, "entrees = dict(I.entrees_des_tranches(", "entrees = dict({} and I.entrees_des_tranches(", "J6b"),
    "S22b_r_vide_vert": (JUGE, "    if not codes:\n", "    if False:\n", "J10"),
    "S15e_copie_sans_git": (JUGE, '    if not os.path.exists(os.path.join(racine, ".git")):', "    if False:", "J11"),
    "S16_passage_absent_tu": (JUGE, '        return False, f"ÉPREUVES DU WEEK-END NON', '        return True, f"ÉPREUVES DU WEEK-END NON', "J2"),
    "S17_code_absent_tu": (JUGE, '            defauts.append(f"{code} (absent, annulé ou sans résultat)")\n', "", "J3"),
    "S18_rouge_tu": (JUGE, '            defauts.append(f"{code} (code {sortie})")\n', "            pass\n", "J5"),
    "S19_tolerance_oubliee": (JUGE, " and not I.code_1_tolere(racine, entrees.get(code), code, passage, res):", ":", "J6"),
    "S20_tout_code_1_tolere": (JUGE, "not I.code_1_tolere(racine, entrees.get(code), code, passage, res)", "sortie != 1", "J6"),
    "S21_premier_passage_fait_foi": (JUGE, "sorted(passages, reverse=True)", "sorted(passages)", "J7"),
    "S22_autre_nom_lu": (JUGE, '(lire(p, c, "NOM.txt") or "").strip() == nom', "True", "J8"),
    "S23_radar_sans_maillon": (RADAR, "\n_maillon_du_week_end()\n", "\n", "M1"),
    "S24_radar_jamais_critique": (RADAR, "texte, texte, critique=bon is False)", "texte, texte)", "M1"),
    "S25_radar_muet_si_illisible": (RADAR, '        bon, texte = False, "CONTRÔLE IMPOSSIBLE (R-734) — épreuves du', '        bon, texte = True, "CONTRÔLE IMPOSSIBLE (R-734) — épreuves du', "M1"),
}


def git(dossier, *arguments, entree=None, quand=None):
    """Lance git et rend sa sortie ; lève sur un échec. ① RÔLE — Le montage. ② CONTEXTE D'APPEL — Ce fichier. ③ ENTRÉE —
    dossier, arguments, texte d'entrée, date du commit. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — subprocess, check. ⑦ UNITÉ — — ⑧ POURQUOI — Un montage faux tombe (R-734). ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — git. ⑪ TERMINAISON — Borné à 120 s. [sort: non]"""
    env = dict(GIT_ENV, GIT_AUTHOR_DATE=quand, GIT_COMMITTER_DATE=quand) if quand else GIT_ENV
    return subprocess.run(["git", "-C", dossier, *arguments], input=entree, capture_output=True, text=True, check=True,
                          timeout=120, env=env).stdout


def charger(dossier, fichier):
    """Charge un programme de la copie. ① RÔLE — Appeler ses fonctions. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — dossier, fichier.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Exécute le module. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    sp = importlib.util.spec_from_file_location("banc_" + fichier[:-3], os.path.join(dossier, fichier))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def monter(racine):
    """Écrit le petit dépôt d'essai. ① RÔLE — Une table, six épreuves, leurs durées. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE —
    `racine` : un dossier neuf. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — A : 2400 s, un code ;
    B : une famille de 2 tranches, 3000 s ; C : 2399 s, un code ; D : jamais jouée, un code ; E : 9000 s, un code aux autres
    arguments ; F : 2400 s, aucun code. Les codes sont de vrais noms de la table : le relais fabriqué n'en admet pas d'autres. ⑦ UNITÉ — Des secondes.
    ⑧ POURQUOI — Chaque frontière de la règle. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit et commite. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    def longue(lettre, *arguments, **autres):
        """Rend une entrée de la table. ① RÔLE — Raccourci. ② CONTEXTE D'APPEL — `monter`. ③ ENTRÉE — lettre, arguments, clés.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]"""
        return dict(chemin=f"tests/EPREUVES_{lettre}.py", arguments=["{copie}", *arguments], pourquoi="banc", **autres)
    table = {"epreuves": {}, "epreuves_longues": {
        "VingtAns": longue("A", code_1_tolere_si_la_sortie_porte="^BILAN : 0 refus$", code_1_tolere_ligne_jugee="BILAN"),
        "LivrerSabots": longue("B", "--tranche", "{k}", "{n}", tranches=2, code_1_tolere_si_la_sortie_porte="^BILAN : 0 refus$",
                               code_1_tolere_ligne_jugee="BILAN"),
        "Bloc5A": longue("C"), "JeuRadar": longue("D"), "BaremeFrais": longue("E", "--saboter")}}
    os.makedirs(os.path.join(racine, "tests"))
    os.makedirs(os.path.join(racine, "rapports", "journal_du_circuit"))
    os.makedirs(os.path.join(racine, "programmes"))
    os.makedirs(os.path.join(racine, "gouvernance"))
    open(os.path.join(racine, "gouvernance", "CERTIFICAT_REFERENCE.json"), "w").write("{}")
    for lettre in "ABCDEF":
        open(os.path.join(racine, "tests", f"EPREUVES_{lettre}.py"), "w").write("x = 1\n")
    json.dump(table, open(os.path.join(racine, "tests", "LANCEMENT_DES_EPREUVES.json"), "w"))
    with open(os.path.join(racine, "rapports", "journal_du_circuit", "circuit_111_1_certifier.log"), "w") as f:
        for lettre, s in (("A", 2400), ("B", 3000), ("C", 2399), ("E", 9000), ("F", 2400)):
            f.write(f"  vert  tests/EPREUVES_{lettre}.py · code 0 · {s} s\n")
    git(racine, "init", "-q", "-b", "main")
    git(racine, "add", "-A")
    git(racine, "commit", "-q", "-m", "banc", quand="2026-12-01T12:00:00+0100")
    git(racine, "checkout", "-q", "-b", "travail")
    open(os.path.join(racine, "programmes", JUGE), "w").write("x = 1\n")
    git(racine, "add", "-A")
    git(racine, "commit", "-q", "-m", "ecrit", quand="2026-12-10T12:00:00+0100")
    git(racine, "checkout", "-q", "main")
    git(racine, "merge", "-q", "--no-ff", "-m", "installe", "travail", quand=ARRIVEE)


def deposer(racine, passage, codes, nom=NOM, sortie="", quand=DIMANCHE):
    """Pose les branches de résultat d'un passage, comme le circuit. ① RÔLE — Imiter GitHub. ② CONTEXTE D'APPEL — `tour`.
    ③ ENTRÉE — racine, numéro, {code : code de sortie, « refus », ou None sans RESULTAT.json}, nom du passage (None : aucun), sortie,
    date. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — un commit par code, par un index à part.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit des références. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    for code, rendu in codes.items():
        fichiers = {"DEMANDE.json": "[]", "SORTIE.txt": sortie}
        if nom:
            fichiers["NOM.txt"] = nom + "\n"
        if rendu is not None:
            fichiers["RESULTAT.json"] = json.dumps({"code_de_sortie": 2, "pointe_jouee": "a" * 40, "refus": "épreuve inconnue"}
                                                   if rendu == "refus" else {"code_de_sortie": rendu, "pointe_jouee": "a" * 40})
        arbre = "".join("100644 blob %s\t%s\n" % (git(racine, "hash-object", "-w", "--stdin", entree=t).strip(), f)
                        for f, t in sorted(fichiers.items()))
        numero = git(racine, "mktree", entree=arbre).strip()
        for d in (code, str(passage), "epreuves_longues", "rapports"):
            numero = git(racine, "mktree", entree=f"040000 tree {numero}\t{d}\n").strip()
        c = git(racine, "commit-tree", numero, "-m", "resultat", quand=quand).strip()
        git(racine, "update-ref", f"refs/remotes/origin/epreuves-longues/{passage}/{code}", c)


def retirer(racine):
    """Retire toutes les branches de résultat du banc. ① RÔLE — Repartir de zéro. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — racine.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — update-ref -d. ⑦ UNITÉ — — ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — git, dans le banc. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    for ref in git(racine, "for-each-ref", "--format=%(refname)", "refs/remotes/origin/epreuves-longues").split():
        git(racine, "update-ref", "-d", ref)


def pas(gabarit, ident):
    """Rend le script d'un pas d'un circuit fabriqué. ① RÔLE — Jouer le vrai texte. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE —
    texte YAML, identifiant. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — yaml. ⑦ UNITÉ — —
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main, ou lève (StopIteration). [sort: non]"""
    return next(p["run"] for j in yaml.safe_load(gabarit)["jobs"].values() for p in j["steps"] if p.get("id") == ident)


def la_nuit(C, racine):
    """Joue `main` du certificateur en tranche 1/1 puis en réunion, sans rien lancer. ① RÔLE — Le cas N1. ② CONTEXTE D'APPEL —
    `tour`. ③ ENTRÉE — le certificateur, la racine. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : les fichiers joués ; les
    remarques, les résultats, le verdict et les reculs du certificat (ou ce qui a été dit). [rend: 2] ⑥ TRAITEMENT — `jouer`, la mesure
    et l'écriture du certificat remplacés par des témoins ; le certificat partiel est le vrai. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE —
    La mesure de couverture n'est pas jouée. ⑩ EFFET — Écrit le partiel dans le banc. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    joues, recu, argv = [], [], sys.argv
    C.copier = lambda r, d: r
    C.armer_la_mesure = lambda d: ("py", None, None)
    C.calibrer_la_mesure = lambda d, py: (True, "")
    C.mesure_brute = lambda *a: {}
    C.empreinte_du_code = lambda r: "E"
    C.tableau_de = lambda *a: {}
    C.comparer = lambda *a: (["recul de couverture"], [])
    ref = os.path.join(racine, C.REFERENCE)
    open(ref, "w").write('{"empreinte_du_code": "E"}')
    C.jouer = lambda copie, py, reg, man, chemin, *a, **k: joues.append(chemin) or (0, 1, [])
    C.programmes_de = lambda ou: {}
    C.programmes_illisibles = lambda ou: []
    C.ecrire_le_rapport = lambda *a: recu.append((a[8], a[2], a[5], a[4]))
    os.environ["GITHUB_RUN_ID"] = "999"
    try:
        for options in (["--tranche", "1/1"], ["--reunir", "1"]):
            sys.argv = [CERTIF, racine] + options
            with contextlib.redirect_stdout(io.StringIO()) as dit:
                C.main()
    finally:
        sys.argv = argv
        os.environ.pop("GITHUB_RUN_ID", None)
    return sorted(joues), recu[0] if recu else dit.getvalue()


def maillon(programmes, bon):
    """Exécute le maillon 21 tiré du radar, avec un juge imposé. ① RÔLE — Le cas M1. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — le
    dossier, et le verdict imposé (« leve » : le juge tombe). ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : les appels de
    `check` (vrai ou faux, critique). [rend: 1] ⑥ TRAITEMENT — la fonction ET son appel sont pris dans le fichier par l'arbre
    syntaxique. ⑦ UNITÉ — — ⑧ POURQUOI — Le radar entier dure des minutes. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit un faux juge.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    texte = open(os.path.join(programmes, RADAR), encoding="utf-8").read()
    noeuds = [n for n in ast.parse(texte).body if getattr(n, "name", "") == "_maillon_du_week_end"
              or (isinstance(n, ast.Expr) and ast.unparse(n) == "_maillon_du_week_end()")]
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write("def juger(racine, jour):\n    " + ("raise ValueError('x')" if bon == "leve" else f"return {bon}, 'phrase'") + "\n")
    vus = []
    from datetime import datetime
    from zoneinfo import ZoneInfo
    try:
        exec(compile(ast.Module(noeuds, []), RADAR, "exec"),
             {"PROJ": ".", "chemin_du_code": lambda n: f.name, "datetime": datetime, "ZoneInfo": ZoneInfo,
              "check": lambda nom, ok, si, sinon, critique=False: vus.append((ok, critique))})
    finally:
        os.remove(f.name)
    return vus


def tour(programmes, d):
    """Joue tous les cas sur les programmes donnés. ① RÔLE — L'épreuve. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `programmes` : le
    dossier éprouvé · `d` : un dossier jetable. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste (cas, juste, détail).
    [rend: 1] ⑥ TRAITEMENT — Voir la fiche en tête. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — Un cas qui lève arrête le tour :
    `main` le dit rouge. ⑩ EFFET — Écrit dans `d`. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
    sys.path.insert(0, programmes)
    vus, racine = [], os.path.join(d, "prive")
    dire = lambda cas, juste, detail="": vus.append((cas, bool(juste), str(detail)[:300]))  # noqa: E731
    monter(racine)
    W = charger(programmes, JUGE)
    attendu = {"tests/EPREUVES_A.py": ["VingtAns"], "tests/EPREUVES_B.py": ["LivrerSabotsT0", "LivrerSabotsT1"]}
    r0 = W.codes_de_r(racine)
    dire("R1 2400 s et son code → au week-end ; 2399 s, durée inconnue, autres arguments → la nuit", r0 == attendu, r0)
    deposer(racine, 50, {"VingtAns": 1, "LivrerSabotsT0": 124, "Bloc5A": 0, "JeuRadar": 0})
    r1 = W.codes_de_r(racine)
    retirer(racine)
    dire("R2 un résultat ajouté puis retiré : R ne change pas", r1 == r0 == W.codes_de_r(racine), r1)
    C = charger(programmes, CERTIF)
    reel = os.path.join(d, "reel")
    os.makedirs(os.path.join(reel, C.JOURNAUX))
    open(os.path.join(reel, C.JOURNAUX, "circuit_51212669335_1_certifier.log"), "w", encoding="utf-8").write(VRAIE_LIGNE)
    vrai = "tests/EPREUVES_D_VERITE_CONNUE_DU_JUGE_Mar_10-11-2026.py"
    r3 = C.codes_du_week_end([[vrai, ".", ["{copie}"]], [vrai, ".", ["{copie}", "--saboter"]]], C.durees_relevees(reel),
                             json.load(open(os.path.join(programmes, "..", "tests", "LANCEMENT_DES_EPREUVES.json"), encoding="utf-8")))
    dire("R3 vraie ligne de journal, vraie table : VeriteJuge, et lui seul", r3 == {vrai + " --saboter": ["VeriteJuge"]}, r3)
    joues, recu = la_nuit(C, racine)
    dire("N1 la nuit joue tout sauf R, la réunion l'accepte et nomme R",
         joues == [f"tests/EPREUVES_{x}.py" for x in "CDEF"] and isinstance(recu, tuple) and len(recu[1]) == 4
         and any("NON JOUÉE(S) LA NUIT" in n and "EPREUVES_A" in n and "EPREUVES_B" in n for n in recu[0])
         and "toutes" not in recu[2] and "2 épreuve(s) du week-end NON JOUÉE(S)" in recu[2]
         and "paraît dans les reculs" in recu[2] and recu[3] == ["recul de couverture"], (joues, recu))
    longues = [n.split(" : ")[1] for n in recu[0] if "RESTÉE(S) LA NUIT" in n] if isinstance(recu, tuple) else recu
    dire("N2 la réunion nomme, avec sa durée, chaque épreuve d'au moins 2400 s restée la nuit sans code (2400 pile comprise), et elles seules ; aucun recul de plus",
         longues == ["tests/EPREUVES_E.py (9000 s), tests/EPREUVES_F.py (2400 s)"] and recu[3] == ["recul de couverture"], (longues, recu))

    A, F = charger(programmes, ALIM), charger(programmes, FAB)
    nu, base, depose = os.path.join(d, "public.git"), os.path.join(d, "base"), os.path.join(d, "depose")
    git(d, "init", "-q", "--bare", "-b", "main", nu)
    git(d, "clone", "-q", nu, depose)
    git(depose, "checkout", "-q", "-b", "main")
    git(depose, "commit", "-q", "--allow-empty", "-m", "public")
    git(depose, "push", "-q", "origin", "main")
    avant = git(depose, "rev-parse", "HEAD").strip()
    git(d, "clone", "-q", nu, base)
    gh, dit = os.path.join(d, "gh_des_passages"), os.path.join(d, "passages.json")
    open(gh, "w").write(f"#!/bin/bash\ncat {dit}\n")
    os.chmod(gh, 0o755)

    def passages(*lignes):
        """Écrit ce que le faux gh dira des passages. ① RÔLE — Le sort de la demande. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE —
        (numéro, statut, conclusion). ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — JSON. ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        json.dump([{"databaseId": n, "status": s, "conclusion": c, "displayTitle": f"Epreuves longues d'un tenant {NOM} places 1+3"}
                   for n, s, c in lignes], open(dit, "w"))
    passages()
    a = argparse.Namespace(prive=racine, travail=d, a_blanc=True, gh=gh, public="x/y", fabricant_main=os.path.join(programmes, FAB))
    journal = A.P.Journal(os.path.join(d, "journal.log"))
    blanc = A.demander_le_week_end(a, base, F, date(2026, 12, 26), journal)
    parti = git(nu, "rev-parse", "main").strip() != avant
    a.a_blanc = False
    un = A.demander_le_week_end(a, base, F, date(2026, 12, 26), journal)
    git(depose, "pull", "-q", "origin", "main")
    demande = git(depose, "ls-files", "demandes").strip()
    texte, apres = open(os.path.join(depose, demande)).read(), git(depose, "rev-parse", "HEAD").strip()
    # une publication retire la demande de l'arbre : l'histoire la garde, et le nom de la minute redevient libre
    git(depose, "rm", "-q", demande)
    git(depose, "commit", "-q", "-m", "publication")
    git(depose, "push", "-q", "origin", "main")
    git(base, "fetch", "-q", "origin")
    dimanche = lambda: A.demander_le_week_end(a, base, F, date(2026, 12, 27), journal)  # noqa: E731
    deux = dimanche()
    passages((70, "in_progress", ""))
    trois = dimanche()
    codes = "LivrerSabotsT0,LivrerSabotsT1,VingtAns"
    dire("D1 samedi puis dimanche : une seule demande, tous les codes de R, le nom, la pointe de main ; à blanc, rien",
         not parti and blanc[1] == 0 and un[1:] == (3, False) and deux[1:] == trois[1:] == (0, False)
         and "attendu" in deux[0] and "déjà demandé, passage 70" in trois[0]
         and texte == f"circuit=epreuve\nepreuves={codes}\nnom={NOM}\n", (blanc, un, deux, trois, texte))
    A.ATTENTE_DU_RELAIS_S = 0        # la demande a plus d'une heure
    crochet = os.path.join(nu, "hooks", "pre-receive")
    open(crochet, "w").write("#!/bin/bash\nexit 1\n")
    os.chmod(crochet, 0o755)
    passages()
    refusee = dimanche()
    os.remove(crochet)
    dire("D4 poussée refusée → rien n'est compté envoyé, et c'est rouge", refusee[1:] == (0, True) and "ÉCHEC" in refusee[0], refusee)
    vrai_relais, A.P.tranches_du_relais = A.P.tranches_du_relais, lambda *a: []
    inconnu = dimanche()
    A.P.tranches_du_relais = vrai_relais
    dire("D6 un code que le relais public ne connaît pas → rien n'est demandé, rouge, nommé",
         inconnu[1:] == (0, True) and "NON DEMANDÉ" in inconnu[0] and "LivrerSabotsT0" in inconnu[0], inconnu)
    deposer(racine, 71, {"VingtAns": 1})
    deposer(racine, 74, dict.fromkeys(VERTS))     # la forme du passage réel 50675046019 : des branches, aucun RESULTAT.json
    deposer(racine, 75, dict.fromkeys(VERTS, "refus"))     # refusées avant lancement : le fichier existe, rien n'est joué
    sorts = []
    for p in ((71, "completed", "failure"), (72, "completed", "cancelled"), (73, "completed", "failure"), (74, "completed", "failure"), (75, "completed", "failure")):
        passages(p)
        sorts.append(dimanche())
        if sorts[-1][1]:      # libère le nom de la minute, comme une publication
            for geste in (["pull", "-q", "origin", "main"], ["rm", "-q", "-r", "demandes"], ["commit", "-q", "-m", "publication"],
                          ["push", "-q", "origin", "main"]):
                git(depose, *geste)
            git(base, "fetch", "-q", "origin")
    retirer(racine)
    dire("D5 passage qui a rendu un résultat, ou annulé → rien ; tombé sans rien jouer → redemandé, en rouge",
         [x[1:] for x in sorts] == [(0, False), (0, False), (3, True), (3, True), (3, True)]
         and all("aucun passage visible" in x[0] for x in sorts[2:]), sorts)

    outils = os.path.join(d, "outils")
    os.makedirs(outils)
    for nom, t in (("gh", FAUX_GH), ("unshare", "#!/bin/bash\nexit 0\n")):
        open(os.path.join(outils, nom), "w").write(t)
        os.chmod(os.path.join(outils, nom), 0o755)

    def relayer(branche, suite=""):
        """Joue le relais fabriqué sur la demande de D1. ① RÔLE — D2. ② CONTEXTE D'APPEL — `tour`. ③ ENTRÉE — la branche, un suffixe.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : le code, les arguments du lancement. [rend: 2] ⑥ TRAITEMENT — bash,
        faux gh. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Borné. [sort: non]"""
        lance = os.path.join(d, "lance_" + branche + suite)
        r = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", pas(F.RELAIS, "relayer")], cwd=depose, capture_output=True,
                           text=True, timeout=120, env=dict(GIT_ENV, PATH=outils + ":" + os.environ["PATH"], AVANT=avant,
                                                            APRES=apres, BRANCHE=branche, GH_REPO="x/y", GH_TOKEN="faux",
                                                            FAUX_GH_JOURNAL=lance))
        return r.returncode, open(lance).read().split("\n") if os.path.exists(lance) else r.stdout[-200:]
    c, lu = relayer("main")
    c2, lu2 = relayer("travail-x")
    titre = yaml.safe_load(F.EPREUVES)["run-name"]
    git(depose, "checkout", "-q", "--detach", avant)
    os.makedirs(os.path.join(depose, "demandes"), exist_ok=True)
    open(os.path.join(depose, "demandes", "DEMANDE_2026-12-26_10h00.txt"), "w").write(texte.replace(NOM, "Semaine52"))
    git(depose, "add", "-A")
    git(depose, "commit", "-q", "-m", "nom faux")
    apres = git(depose, "rev-parse", "HEAD").strip()
    c3, lu3 = relayer("main", "_faux")
    dire("D2 le relais lance le circuit des épreuves avec ce nom ; hors de main ou mal formé, il refuse le nom ; le titre le porte",
         c == 0 and lu[2] == os.path.basename(F.CIRCUIT_EPREUVES) and "nom=" + NOM in lu and "epreuves=" + codes in lu
         and "pointe=" in lu and c2 == 1 and "nom de la forme" in lu2
         and c3 == 1 and "nom de la forme" in lu3 and "inputs.nom)" in titre, (c, lu, c2, lu2, c3, lu3, titre))
    ranges = []
    for k, nom in enumerate((NOM, "")):
        subprocess.run(["bash", "-e", "-o", "pipefail", "-c", pas(F.EPREUVES, "jouer_l_epreuve")], timeout=60, check=True,
                       env=dict(GIT_ENV, PATH=outils + ":" + os.environ["PATH"], CODE="VingtAns", NOM=nom, MATRICE="[]",
                                GITHUB_WORKSPACE=d, GITHUB_RUN_ID=str(k), RUNNER_TEMP=d))
        f = os.path.join(d, "rapports", "epreuves_longues", str(k), "VingtAns", "NOM.txt")
        ranges.append(open(f).read() if os.path.exists(f) else None)
    dire("D3 le circuit range NOM.txt à côté du résultat ; sans nom, rien", ranges == [NOM + "\n", None], ranges)

    juger = lambda jour=LUNDI: W.juger(racine, jour)  # noqa: E731
    deposer(racine, 60, VERTS, nom=None)
    j = [juger(date(2026, 12, 26)), juger(date(2026, 12, 27)), juger()]
    dire("J1 pas encore dû jusqu'au dimanche 27-12 compris, dû le lundi", [x[0] for x in j] == [None, None, False], j)
    noms = [W.nom_de_la_semaine(date(2027, 1, x)) for x in (2, 3, 4)]
    dire("J9 la semaine ISO à cheval sur l'année : 2 et 3 janvier 2027 → R2026S53, le 4 → R2027S01",
         noms == ["R2026S53", "R2026S53", "R2027S01"], noms)
    deposer(racine, 60, VERTS, quand="2026-12-25T12:00:00+0100")
    avant_samedi = juger()
    deposer(racine, 60, VERTS, nom=None)
    dire("J2b un passage de ce nom joué avant le samedi n'est pas celui du week-end", avant_samedi[0] is False
         and "aucun passage" in avant_samedi[1], avant_samedi)
    dire("J2 aucun passage de ce nom → alerte qui le nomme", j[2][0] is False and NOM in j[2][1], j[2])
    deposer(racine, 61, {c: v for c, v in VERTS.items() if c != "LivrerSabotsT1"})
    b, t = juger()
    dire("J3 un code absent → alerte avec son nom", b is False and "1 défaut" in t and "LivrerSabotsT1 (absent" in t, t)
    deposer(racine, 62, dict(VERTS, VingtAns=None))
    b, t = juger()
    dire("J4 un code annulé, sans RESULTAT.json → alerte avec son nom", b is False and "VingtAns (absent, annulé" in t, t)
    deposer(racine, 63, dict(VERTS, LivrerSabotsT0=124))
    b, t = juger()
    dire("J5 un code rouge → alerte avec son nom et son code", b is False and "LivrerSabotsT0 (code 124)" in t, t)
    deposer(racine, 64, dict(VERTS, VingtAns=1), sortie="BILAN : 0 refus\n")
    b, t = juger()
    deposer(racine, 65, dict(VERTS, VingtAns=1), sortie="BILAN : 3 refus\n")
    b2, t2 = juger()
    dire("J6 code 1 admis si la sortie déclarée le prouve, refusé sinon", b is True and b2 is False and "VingtAns (code 1)" in t2, (t, t2))
    deposer(racine, 65, dict(VERTS, LivrerSabotsT1=1), sortie="BILAN : 0 refus\n")
    b, t = juger()
    dire("J6b code 1 admis aussi pour une tranche dont la famille le déclare", b is True, t)
    deposer(racine, 66, VERTS)
    b, t = juger()
    dire("J7 la relance du même nom fait foi : verte après une rouge", b is True and "66" in t, t)
    deposer(racine, 67, dict(VERTS, VingtAns=2), nom="R2026S51")
    deposer(racine, 68, dict(VERTS, VingtAns=2), nom=None)
    b, t = juger()
    dire("J8 un passage plus récent d'un autre nom, ou sans nom, n'est pas lu", b is True and "66" in t, t)
    os.rename(os.path.join(racine, "rapports"), os.path.join(racine, "rapports_"))
    vide = juger()
    os.rename(os.path.join(racine, "rapports_"), os.path.join(racine, "rapports"))
    dire("J10 R vide avec un passage nommé → alerte, jamais vert", vide[0] is False and "R est vide" in vide[1], vide)
    try:
        sans = W.juger(d, LUNDI)
    except ValueError as e:
        sans = (False, str(e))
    coupe = os.path.join(d, "coupe")
    git(d, "clone", "-q", "--depth", "1", "file://" + racine, coupe)
    try:
        superficiel = W.juger(coupe, date(2026, 12, 25))
    except ValueError as e:
        superficiel = str(e)
    dire("J12 un clone superficiel est refusé, jamais « pas encore dû »", "superficiel" in superficiel, superficiel)
    dire("J11 une copie sans historique git → « NON VÉRIFIABLE », ni vert ni rouge", sans[0] is None and "NON VÉRIFIABLE" in sans[1], sans)
    m = [maillon(programmes, x) for x in (True, False, None, "leve")]
    dire("M1 le radar : vert, ❌ critique, « pas encore dû » sans ❌ critique, ❌ critique si le juge tombe",
         m == [[(True, False)], [(False, True)], [(False, False)], [(False, True)]], m)
    return vus


def main():
    """Joue le tour, ou chaque sabotage dans un sous-processus. ① RÔLE — Le programme. ② CONTEXTE D'APPEL — La ligne de
    commande. ③ ENTRÉE — Voir la fiche en tête ; `--programmes=<dossier>` : réservé aux sabotages. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Le code. [rend: 1] ⑥ TRAITEMENT — un sabotage : des liens vers tous les programmes, une vraie copie du seul
    saboté ; il mord si le cas visé rougit. ⑦ UNITÉ — — ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Dossiers jetables.
    ⑪ TERMINAISON — Rend la main ; chaque sabotage est borné à 300 s. [sort: non]"""
    libres = [x for x in sys.argv[1:] if not x.startswith("--")]
    racine = os.path.abspath(libres[0] if libres else ".")
    donne = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--programmes=")), None)
    d = tempfile.mkdtemp(prefix="week_end_")
    try:
        if "--saboter" not in sys.argv:
            try:
                vus = tour(donne or os.path.join(racine, "programmes"), d)
            except Exception as e:   # noqa: BLE001 — un cas qui lève est rouge
                vus = [("TOMBÉ", False, f"{type(e).__name__} : {e}")]
            for cas, juste, detail in vus:
                print(("VERT  " if juste else "ROUGE ") + cas + ("" if juste else " — " + detail))
            return 0 if all(v[1] for v in vus) else 1
        code = 0
        for nom, (fichier, avant, apres, vise) in SABOTAGES.items():
            s = os.path.join(d, nom)
            os.makedirs(os.path.join(s, "programmes"))
            os.symlink(os.path.join(racine, "tests"), os.path.join(s, "tests"))
            for f in os.listdir(os.path.join(racine, "programmes")):
                if f.endswith(".py") and f != fichier:
                    os.symlink(os.path.join(racine, "programmes", f), os.path.join(s, "programmes", f))
            texte = open(os.path.join(racine, "programmes", fichier), encoding="utf-8").read()
            if texte.count(avant) != 1:
                print(f"{nom} NE S'APPLIQUE PLUS : texte trouvé {texte.count(avant)} fois")
                code = 2
                continue
            open(os.path.join(s, "programmes", fichier), "w", encoding="utf-8").write(texte.replace(avant, apres))
            r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), racine, "--programmes=" + os.path.join(s, "programmes")],
                               capture_output=True, text=True, timeout=300)
            rouges = [l[6:].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("ROUGE ")]
            print(f"{nom} " + ("mord" if vise in rouges else "NE MORD PAS") + f" : visé {vise}, rouges {rouges}", flush=True)
            code = max(code, 0 if vise in rouges else 1)
        return code
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
