#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_P_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver, par un cas qui NOMME sa fonction et par un sabotage qui le fait rougir, que trois
lignes de la grille R-505 v2 du lot P (plan /home/claude/PLAN_R505/preuves/PLAN_DES_57_CRITERES.md) sont branchées.
Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_P_Jeu_03-12-2026.py <copie_sans_.git> [--sans-sabotages]
    Rien n'est écrit dans la copie : chaque sabotage vit dans une racine de liens durs, sous un dossier temporaire
    effacé à la fin.

LE SENS EN TÊTE — Les cas, chacun pour une ligne de la grille (donnees/GRILLE_R505_V2.csv) :
  P1  P-CONSEQUENCES-DU-REGARD  `RELEVER_LES_CONSEQUENCES_DU_REGARD.consequences_du_regard` et `main`, sur un dépôt git
                          FABRIQUÉ aux dates choisies (regard le 10-11-2026 à 12h00, Paris) : un commit d'AVANT qui change
                          le registre ne compte pas ; après le regard, une ligne du registre qui nomme la fiche (« fiche »)
                          et le REGISTRE des règles (« règles de la méthode ») comptent, un rapport qui nomme la fiche ne
                          compte pas ; au BACKLOG, une entrée d'avant ne compte pas, une entrée à AJOUT postérieur compte,
                          une entrée postérieure qui ne nomme pas la fiche ne compte pas. Le programme rend 1 ; avec un
                          regard après tout, 0 (AUCUNE) ; moment sans décalage → 2 ; dossier sans git → 2 (R-734).
  P1R P-CONSEQUENCES-DU-REGARD  `entrees_posterieures_du_backlog` sur la VRAIE ligne A-655 du BACKLOG de la copie
                          (R-732) : elle nomme C5E10-OBS-V1 et porte la date 31-10-2026 — relevée pour un regard du
                          30-10-2026, pas pour un regard du 01-11-2026.
  P2  E3-SUR-GITHUB       `ENCHAINER_LA_MOULINETTE.motif_hors_github` : « jouer » hors GitHub sans accord → refus ; avec
                          GITHUB_ACTIONS=true → admis ; phrase, ou accord d'un autre essai → refus ; accord écrit → admis (A-1696) ;
                          « assembler » → admis (étape non gardée, ⑨ ② de la fonction). Puis l'ENCHAÎNEUR en processus :
                          « jouer 0 2 » sans GITHUB_ACTIONS → code 1, « le calcul passe sur GitHub », AUCUN dossier de
                          chaîne écrit ; avec GITHUB_ACTIONS=true → pas ce refus. Qui dépend : le joueur des épreuves
                          longues ne retire pas GITHUB_ACTIONS (FABRIQUER_LE_CIRCUIT_PUBLIC.FICHIERS_DE_COMMANDES_DE_GITHUB)
                          et DECOUPER_LA_MOULINETTE.enchainer ne remplace pas l'environnement.
  P3  E3-S3               `audit_ecosysteme.delai_de_la_c5_en_service`, par le RADAR lancé sur une copie : VRAIES fiches
                          C5E10-QA-V1 et C5E10-OBS-V1 (R-732) → ✅ « 10ter-Délai C5 » ; horizon de C5E10-OBS-V1 mis à 25
                          → ❌ ; R-201 écrit « 30 séances » → ❌ ; aucune C5 en service → ❌ CONTRÔLE IMPOSSIBLE.

① RÔLE — Jouer P1, P1R, P2, P3 sur la copie, puis chaque SABOTAGE (un programme faussé dans une racine de liens durs)
  sur les cas qu'il vise : chacun doit faire tomber au moins un cas.
② CONTEXTE D'APPEL — À la main (l'auteur, son relecteur, Cowork) ; épreuve courte (moins de 2 minutes en local).
③ ENTRÉE — La copie (sans .git) ; `--sans-sabotages` ; `--interne <racine> <travail> <cas,…>` est l'appel de soi-même.
④ CONDITIONS D'ENTRÉE — La copie porte programmes/, donnees/cac40_strategies.csv, gouvernance/REGISTRE_REGLES.md et
  BACKLOG_DECISIONS.md ; git est installé (P1 fabrique un dépôt).
⑤ SORTIE — Le code de sortie : 0 si tous les cas tiennent ET si chaque sabotage fait tomber un cas qu'il vise ; 1 sinon ;
  2 si l'épreuve n'a pas pu tourner (copie avec .git, fichier manquant, ancre de sabotage introuvable ou non unique —
  R-734).
⑥ TRAITEMENT — ① les cas, dans un processus neuf (`--interne`) · ② pour chaque sabotage : une racine de liens durs, le
  programme visé recopié faussé, les cas visés rejoués dans un processus neuf · ③ verdict.
⑦ UNITÉ — Dates, séances.
⑧ POURQUOI — CONTROLER_LA_GRILLE n'accepte BRANCHÉ qu'avec une fonction et une épreuve qui existent et qui se nomment ;
  « une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve, c'est une décoration »
  (instructions du projet, §7).
⑨ CE QUI CLOCHE — ① P1 joue un dépôt fabriqué : le vrai dépôt (60 commits relevés pour un regard du 25-11-2026 sur
  C5E10-OBS-V1, mesuré le 03-12-2026) n'est pas rejoué ici, sa taille change chaque jour. ② P2 ne prouve pas qu'un
  passage sur GitHub joue « jouer » : il prouve que la garde admet GITHUB_ACTIONS=true et que les deux relais connus la
  transmettent ; le vrai passage est celui des épreuves longues (A-1120). ③ P3 lance le radar entier (environ 1 s) et
  lit sa ligne ; les autres lignes du radar sur une copie partielle sont rouges et ne comptent pas ici.
⑩ EFFET — Écrit et efface un dossier temporaire (sous /dev/shm s'il existe) ; lance des sous-processus.
⑪ TERMINAISON — Sort lui-même ; chaque sous-processus est borné (300 s les cas, 120 s le radar et git).
  Un de mes appels peut-il ne pas revenir ? Non.
"""
import csv
import importlib
import inspect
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
# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
REGISTRE_DES_STRATEGIES = _contrat_du_registre.REGISTRE_DES_STRATEGIES     # « donnees/<nom du registre> »
RC, EN, AU = "RELEVER_LES_CONSEQUENCES_DU_REGARD.py", "ENCHAINER_LA_MOULINETTE.py", "audit_ecosysteme.py"
FICHIERS_REQUIS = ("programmes/" + RC, "programmes/" + EN, "programmes/" + AU, REGISTRE_DES_STRATEGIES,
                   "gouvernance/REGISTRE_REGLES.md", "BACKLOG_DECISIONS.md")
FICTIVE = "FICTIVE-P1"

# LES SABOTAGES : (nom, ce qu'il retire, programme visé, texte d'origine, texte saboté, cas visés)
SABOTAGES = [
    ("SP1", "les fichiers de la méthode ne comptent plus", RC,
     "            if f in FICHIERS_DE_LA_METHODE or f.startswith(DOSSIER_DE_LA_LOI):", "            if False:", ("P1",)),
    ("SP1e", "le dossier de la loi redevient « / » (défaut du 01-01-2027)", RC,
     'DOSSIER_DE_LA_LOI = "etudes/R505_V2/"', 'DOSSIER_DE_LA_LOI = "/"', ("P1",)),
    ("SP1b", "la date des entrées du BACKLOG n'est plus lue", RC,
     "        if dates and max(dates) < jour:", "        if False:", ("P1", "P1R")),
    ("SP1c", "les lignes changées qui nomment la fiche ne comptent plus", RC,
     '        if h in commits:\n            commits[h]["quoi"].add("fiche")',
     '        if False:\n            commits[h]["quoi"].add("fiche")', ("P1",)),
    ("SP1d", "les commits d'avant le regard comptent", RC,
     '    since = "--since=" + moment.isoformat()', '    since = "--since=2000-01-01T00:00+01:00"', ("P1",)),
    ("SP1e", "un moment sans décalage passe (R-734)", RC,
     "    if m.tzinfo is None:", "    if False:", ("P1",)),
    ("SP2", "la garde n'arrête plus rien", EN,
     "    if etape != ETAPE_DE_CALCUL or environ.get(VARIABLE_DE_GITHUB) == VALEUR_SUR_GITHUB:", "    if True:", ("P2",)),
    ("SP2b", "une action du BACKLOG sans accord pour cette stratégie passe pour un accord (A-1696)", EN,
     '    return "", ("%s ne porte pas', '    return "accord", ("%s ne porte pas', ("P2",)),
    ("SP2c", "main n'appelle plus la garde", EN,
     "    hors_github = motif_hors_github(etape, os.environ, sid, essai)", "    hors_github = []", ("P2",)),
    ("SP2d", "le joueur des épreuves longues retire GITHUB_ACTIONS", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     'FICHIERS_DE_COMMANDES_DE_GITHUB = ("GITHUB_ENV",', 'FICHIERS_DE_COMMANDES_DE_GITHUB = ("GITHUB_ACTIONS", "GITHUB_ENV",',
     ("P2",)),
    ("SP2e", "le découpeur lance l'enchaîneur dans un environnement vide", "DECOUPER_LA_MOULINETTE.py",
     "copie, sid, essai] + list(args), cwd=copie, capture_output=True, text=True, timeout=DELAI_D_UNE_ETAPE)",
     "copie, sid, essai] + list(args), cwd=copie, capture_output=True, text=True, timeout=DELAI_D_UNE_ETAPE, env={})",
     ("P2",)),
    ("SP3", "l'horizon de la C5 n'est plus comparé", AU,
     '              if (s.get("horizon") or "").strip() != str(delai)]', "              if False]", ("P3",)),
    ("SP3b", "aucune C5 en service passe en vert", AU,
     "    if not c5:\n        return delai, [], [],", "    if False:\n        return delai, [], [],", ("P3",)),
    ("SP3c", "le délai écrit dans le code au lieu de R-201 (R-708)", AU,
     "    delai = int(trouves[0])", "    delai = 20", ("P3",)),
    ("SP3d", "le maillon n'est plus appelé par le radar", AU,
     "\n\n_maillon_du_delai_de_la_c5()\n", "\n\n", ("P3",)),
]


def _git(depot, *args, date=None):
    """Lance git dans le dépôt fabriqué, sans la configuration de la machine ; rend la sortie.

    ① RÔLE — Fabriquer le dépôt de P1. ② CONTEXTE D'APPEL — `p1`. ③ ENTRÉE — `depot`, `args`, `date` (ISO, posée comme
    date d'auteur ET de committeur). ④ CONDITIONS D'ENTRÉE — git installé. ⑤ SORTIE — UNE valeur : le texte. [rend: 1]
    ⑥ TRAITEMENT — environnement sans GIT_CONFIG global ni système ; code non nul → RuntimeError. ⑦ UNITÉ — secondes
    (délai 120). ⑧ POURQUOI — une configuration de machine (signature, crochets) ne doit pas changer l'épreuve.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit dans le dépôt fabriqué. ⑪ TERMINAISON — bornée. [sort: non]
    """
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="epreuve",
               GIT_AUTHOR_EMAIL="epreuve@exemple.invalid", GIT_COMMITTER_NAME="epreuve",
               GIT_COMMITTER_EMAIL="epreuve@exemple.invalid")
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    p = subprocess.run(["git", "-C", depot] + list(args), capture_output=True, text=True, timeout=120, env=env)
    if p.returncode:
        raise RuntimeError("git %s : %s" % (" ".join(args), p.stderr.strip()[:200]))
    return p.stdout


def _ecrire(depot, rel, texte):
    """Écrit un fichier texte du dépôt fabriqué (dossiers créés). ① RÔLE — fabriquer. ② CONTEXTE D'APPEL — `p1`.
    ③ ENTRÉE — `depot`, `rel`, `texte`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT —
    écriture UTF-8. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    f = os.path.join(depot, rel)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(texte)


def p1(racine, travail):
    """P-CONSEQUENCES-DU-REGARD : RELEVER_LES_CONSEQUENCES_DU_REGARD.consequences_du_regard et main, dépôt fabriqué.

    ① RÔLE — Voir l'en-tête (P1). ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — `racine` (la copie), `travail`.
    ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — DEUX valeurs : vrai/faux, détail. [rend: 2] ⑥ TRAITEMENT — fabriquer
    cinq commits datés et un BACKLOG ; appeler la fonction ; lancer le programme quatre fois. ⑦ UNITÉ — dates.
    ⑧ POURQUOI — attendus écrits à la main, depuis les dates choisies. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous
    `travail`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    R = importlib.import_module("RELEVER_LES_CONSEQUENCES_DU_REGARD")
    depot = os.path.join(travail, "depot")
    os.makedirs(depot)
    _git(depot, "init", "-q")
    with open(os.path.join(racine, REGISTRE_DES_STRATEGIES), encoding="utf-8-sig") as fh:
        entete = fh.readline().rstrip("\r\n")
    n = len(entete.split(","))
    ligne = lambda tp: ",".join([FICTIVE, "fictive", "", "", tp] + [""] * (n - 5))
    backlog = ("| ID | Action |\n|---|---|\n"
               "| A-1 | décision sur %s du 05-11-2026 | DÉCIDÉ |\n"
               "| A-2 | ouverte le 01-11-2026 pour %s — AJOUT 12-11-2026 : réglage revu | DÉCIDÉ |\n"
               "| A-3 | autre fiche, 12-11-2026 | DÉCIDÉ |\n") % (FICTIVE, FICTIVE)
    _ecrire(depot, REGISTRE_DES_STRATEGIES, entete + "\n" + ligne("+4.0%") + "\n")
    _ecrire(depot, "gouvernance/REGISTRE_REGLES.md", "- **R-1** règle\n")
    _ecrire(depot, "BACKLOG_DECISIONS.md", backlog)
    # LES PROGRAMMES DU JUGE VIENNENT DU DÉPÔT LU (A-1257 ; superviseur R-759 du 04-12-2026, point ⑦) : les « règles de
    # la méthode » sont calculées par `programmes_du_juge(depot)`, qui exige programmes/ et emp.py — copiés tels quels
    # au commit de fondation, avant le regard, donc sans effet sur les attendus
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(depot, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(os.path.join(racine, "emp.py"), os.path.join(depot, "emp.py"))
    _git(depot, "add", "-A")
    _git(depot, "commit", "-q", "-m", "c0 fondation", date="2026-11-01T10:00:00+01:00")
    _ecrire(depot, REGISTRE_DES_STRATEGIES, entete + "\n" + ligne("+4.5%") + "\n")
    _git(depot, "commit", "-qam", "c_avant registre", date="2026-11-05T10:00:00+01:00")
    _ecrire(depot, REGISTRE_DES_STRATEGIES, entete + "\n" + ligne("+5.0%") + "\n")
    _git(depot, "commit", "-qam", "c1 registre", date="2026-11-12T10:00:00+01:00")
    _ecrire(depot, "gouvernance/REGISTRE_REGLES.md", "- **R-1** règle changée\n")
    _git(depot, "commit", "-qam", "c2 methode", date="2026-11-13T10:00:00+01:00")
    _ecrire(depot, "etudes/R505_V2/texte.md", "la loi avant le REGISTRE\n")      # A-1679 : le dossier où la loi a vécu
    _git(depot, "add", "-A")
    _git(depot, "commit", "-qm", "c2bis dossier de la loi", date="2026-11-13T11:00:00+01:00")
    _ecrire(depot, "rapports/r.md", "rapport sur %s\n" % FICTIVE)
    _git(depot, "add", "-A")
    _git(depot, "commit", "-qm", "c3 rapport", date="2026-11-14T10:00:00+01:00")
    sujets = dict(l.split("\t", 1) for l in _git(depot, "log", "--format=%H\t%s").splitlines())
    moment = R.lire_le_moment("2026-11-10T12:00+01:00")
    r = R.consequences_du_regard(depot, [FICTIVE], moment)
    vus = {sujets[c["commit"]]: c["quoi"] for c in r["commits"]}
    attendu = {"c1 registre": ["fiche"], "c2 methode": ["règles de la méthode"],
               "c2bis dossier de la loi": ["règles de la méthode"]}
    if vus != attendu:
        return False, "commits relevés %r, attendus %r" % (vus, attendu)
    entrees = [b["entree"] for b in r["backlog"]]
    if entrees != ["A-2"]:
        return False, "BACKLOG relevé %r, attendu ['A-2']" % entrees
    prog = os.path.join(racine, "programmes", RC)
    codes = {}
    for nom, args, cwd in (("relevé", [depot, "--fiche=" + FICTIVE, "--moment=2026-11-10T12:00+01:00"], depot),
                           ("aucune", [depot, "--fiche=" + FICTIVE, "--moment=2026-11-20T12:00+01:00"], depot),
                           ("sans décalage", [depot, "--fiche=" + FICTIVE, "--moment=2026-11-10T12:00"], depot),
                           ("sans git", [racine, "--fiche=" + FICTIVE, "--moment=2026-11-10T12:00+01:00"], racine)):
        p = subprocess.run([sys.executable, "-B", prog] + args, capture_output=True, text=True, timeout=120, cwd=cwd)
        codes[nom] = (p.returncode, (p.stdout + p.stderr).strip().splitlines()[-1:] or [""])
    attendus = {"relevé": 1, "aucune": 0, "sans décalage": 2, "sans git": 2}
    faux = {k: codes[k] for k in attendus if codes[k][0] != attendus[k]}
    if faux:
        return False, "codes du programme faux : %r" % faux
    if "AUCUNE CONSÉQUENCE POSSIBLE" not in codes["aucune"][1][0]:
        return False, "regard sans conséquence : %r" % codes["aucune"][1]
    return True, "c1 « fiche », c2 « méthode », avant et rapport écartés ; BACKLOG A-2 seul ; codes 1/0/2/2"


def p1r(racine, travail):
    """P-CONSEQUENCES-DU-REGARD, VRAIE ligne A-655 du BACKLOG : entrees_posterieures_du_backlog (R-732).

    ① RÔLE — Voir l'en-tête (P1R). ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — `racine`, `travail` (inutilisé).
    ④ CONDITIONS D'ENTRÉE — BACKLOG_DECISIONS.md porte une ligne « | A-655 | ». ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — la ligne lue telle quelle ; deux regards. ⑦ UNITÉ — jour. ⑧ POURQUOI — R-732. ⑨ CE QUI CLOCHE — si
    A-655 reçoit un ajout daté plus tard, le second attendu change : le cas le dira. ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    R = importlib.import_module("RELEVER_LES_CONSEQUENCES_DU_REGARD")
    with open(os.path.join(racine, "BACKLOG_DECISIONS.md"), encoding="utf-8") as fh:
        lignes = [l for l in fh if l.startswith("| A-655 |")]
    if len(lignes) != 1:
        return False, "%d ligne(s) A-655 au BACKLOG de la copie" % len(lignes)
    avant = R.entrees_posterieures_du_backlog(lignes[0], R.lire_le_moment("2026-10-30T12:00+01:00"), ["C5E10-OBS-V1"])
    apres = R.entrees_posterieures_du_backlog(lignes[0], R.lire_le_moment("2026-11-01T12:00+01:00"), ["C5E10-OBS-V1"])
    if [b["entree"] for b in avant] != ["A-655"] or avant[0]["date"] != "2026-10-31" or apres:
        return False, "regard du 30-10 : %r ; du 01-11 : %r" % (avant, apres)
    return True, "A-655 (31-10-2026) relevée pour un regard du 30-10, pas du 01-11"


def p2(racine, travail):
    """E3-SUR-GITHUB : ENCHAINER_LA_MOULINETTE.motif_hors_github, puis l'enchaîneur en processus.

    ① RÔLE — Voir l'en-tête (P2). ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — `racine`, `travail`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — cinq appels de la fonction ; deux
    lancements de l'enchaîneur sur une racine vide sans .git ; deux lectures de dépendances. ⑦ UNITÉ — —.
    ⑧ POURQUOI — la garde doit mordre en local et laisser passer GitHub. ⑨ CE QUI CLOCHE — ⑨ ② de l'en-tête.
    ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    E = importlib.import_module("ENCHAINER_LA_MOULINETTE")
    # A-1696 (30-12-2026) : une phrase ne suffit plus ; il faut l'accord écrit au BACKLOG officiel pour cette stratégie et cet essai
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils"))
    import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL
    avant = os.environ.get(E.VARIABLE_D_EXCEPTION)
    accorde, autre = OUTIL.accord_hors_github([("FICHE-P2", "E01")]), OUTIL.accord_hors_github([("FICHE-P2", "E02"), ("AUTRE", "E01")], seuls=True)
    os.environ.pop(E.VARIABLE_D_EXCEPTION)
    if avant is not None:
        os.environ[E.VARIABLE_D_EXCEPTION] = avant
    essais = [("jouer", {}, False), ("jouer", {E.VARIABLE_DE_GITHUB: E.VALEUR_SUR_GITHUB}, True),
              ("jouer", {E.VARIABLE_D_EXCEPTION: "   "}, False),
              ("jouer", {E.VARIABLE_D_EXCEPTION: "épreuve courte de relecture, fiche factice"}, False),
              ("jouer", {E.VARIABLE_D_EXCEPTION: accorde}, True), ("jouer", {E.VARIABLE_D_EXCEPTION: autre}, False),
              ("assembler", {}, True)]
    for etape, env, admis in essais:
        if (E.motif_hors_github(etape, env, "FICHE-P2", "E01") == []) != admis:
            return False, "motif_hors_github(%r, %r) : %s attendu" % (etape, env, "admis" if admis else "refus")
    vide = os.path.join(travail, "racine_vide")
    os.makedirs(vide)
    base = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_")) and k != E.VARIABLE_D_EXCEPTION}
    sorties = {}
    for nom, env in (("local", base), ("github", dict(base, **{E.VARIABLE_DE_GITHUB: E.VALEUR_SUR_GITHUB}))):
        p = subprocess.run([sys.executable, "-B", os.path.join(racine, "programmes", EN), vide, "FICHE-P2", "E01",
                            "jouer", "0", "2"], capture_output=True, text=True, timeout=120, env=env)
        sorties[nom] = (p.returncode, p.stdout + p.stderr, sorted(os.listdir(vide)))
        shutil.rmtree(vide)
        os.makedirs(vide)
    code, texte, ecrits = sorties["local"]
    if code != 1 or "le calcul passe sur GitHub" not in texte or ecrits:
        return False, "local : code %d, refus %s, écrits %r" % (code, "le calcul passe sur GitHub" in texte, ecrits)
    if "le calcul passe sur GitHub" in sorties["github"][1]:
        return False, "sur GitHub, l'enchaîneur refuse encore : %s" % sorties["github"][1][-200:]
    F = importlib.import_module("FABRIQUER_LE_CIRCUIT_PUBLIC")
    if E.VARIABLE_DE_GITHUB in F.FICHIERS_DE_COMMANDES_DE_GITHUB:
        return False, "le joueur des épreuves longues retire %s" % E.VARIABLE_DE_GITHUB
    D = importlib.import_module("DECOUPER_LA_MOULINETTE")
    if "env=" in inspect.getsource(D.enchainer):
        return False, "DECOUPER_LA_MOULINETTE.enchainer remplace l'environnement de l'enchaîneur"
    return True, "refus local sans accord, ou accord d'un autre essai ; admis sur GitHub et sur l'accord écrit ; enchaîneur : code 1, rien écrit"


def _fonction_du_radar(racine, nom):
    """Charge UNE fonction d'audit_ecosysteme.py sans exécuter le radar, avec les constantes du module qu'elle lit.

    ① RÔLE — Permettre l'appel direct de p3 (réunion 2). ② CONTEXTE D'APPEL — `p3`. ③ ENTRÉE — `racine`, `nom`.
    ④ CONDITIONS D'ENTRÉE — la fonction existe au premier niveau du programme. ⑤ SORTIE — UNE valeur : la fonction.
    [rend: 1] ⑥ TRAITEMENT — arbre syntaxique du programme ; les imports, les affectations de constantes en capitales
    et la définition demandée sont exécutés dans un espace neuf. ⑦ UNITÉ — —. ⑧ POURQUOI — le radar s'exécute à
    l'import (⑧ de `_radar`). ⑨ CE QUI CLOCHE — une constante calculée par une fonction du module ne serait pas
    chargée (la fonction lèverait NameError : un rouge, jamais un vert). ⑩ EFFET — —. ⑪ TERMINAISON — rend la main
    ou lève KeyError (fonction absente). [sort: non]
    """
    import ast
    with open(os.path.join(racine, "programmes", "audit_ecosysteme.py"), encoding="utf-8") as fh:
        arbre = ast.parse(fh.read())
    garde = [n for n in arbre.body if isinstance(n, (ast.Import, ast.ImportFrom))
             or (isinstance(n, ast.Assign) and all(isinstance(c, ast.Name) and c.id.isupper() for c in n.targets)
                 and isinstance(n.value, ast.Constant))
             or (isinstance(n, ast.FunctionDef) and n.name == nom)]
    espace = {}
    # la fonction charge le juge « à côté de ce fichier » (lecture unique du signal, 28-12-2026) : elle doit savoir où il est
    espace["__file__"] = os.path.join(os.path.abspath(racine), "programmes", "audit_ecosysteme.py")
    exec(compile(ast.Module(body=garde, type_ignores=[]), "audit_ecosysteme.py", "exec"), espace)  # noqa: S102
    return espace[nom]


def _radar(racine, travail, nom, registre=None, regles=None):
    """Lance le radar sur une copie (liens durs) dont on peut remplacer le registre ou le REGISTRE ; rend sa ligne 10ter.

    ① RÔLE — Le chemin réel : le radar entier, sa ligne lue. ② CONTEXTE D'APPEL — `p3`. ③ ENTRÉE — `racine`, `travail`,
    `nom`, `registre` (lignes CSV, ou None = inchangé), `regles` (texte, ou None). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la ligne « [10ter-Délai C5] » de la sortie, ou "" si absente. [rend: 1] ⑥ TRAITEMENT —
    copie de programmes/ (liens durs) et des deux fichiers ; radar sans variables DEPOT_* ni GITHUB_*. ⑦ UNITÉ —
    secondes (120). ⑧ POURQUOI — le radar s'exécute à l'import : on ne peut que le lancer. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — bornée. [sort: non]
    """
    c = os.path.join(travail, nom)
    def lier(a, b):
        try:
            os.link(a, b)
        except OSError:
            shutil.copy2(a, b)
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(c, "programmes"), copy_function=lier)
    for rel, neuf in ((REGISTRE_DES_STRATEGIES, registre), ("gouvernance/REGISTRE_REGLES.md", regles)):
        os.makedirs(os.path.dirname(os.path.join(c, rel)), exist_ok=True)
        if neuf is None:
            shutil.copyfile(os.path.join(racine, rel), os.path.join(c, rel))
        else:
            with open(os.path.join(c, rel), "w", encoding="utf-8", newline="") as fh:
                fh.write(neuf)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_"))}
    p = subprocess.run([sys.executable, "-B", "programmes/audit_ecosysteme.py", "."], cwd=c, capture_output=True,
                       text=True, timeout=120, env=env)
    return next((l for l in p.stdout.splitlines() if "[10ter-Délai C5]" in l), "")


def p3(racine, travail):
    """E3-S3 : audit_ecosysteme.delai_de_la_c5_en_service, par le radar, sur les vraies fiches puis trois variantes.

    ① RÔLE — Voir l'en-tête (P3). ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — `racine`, `travail`.
    ④ CONDITIONS D'ENTRÉE — le registre de la copie porte C5E10-OBS-V1 en service. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — quatre lancements du radar. ⑦ UNITÉ — séances. ⑧ POURQUOI — R-732 : vraies fiches ; les variantes
    disent que le contrôle mord sur les données. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`.
    ⑪ TERMINAISON — rend la main. [sort: non]
    """
    with open(os.path.join(racine, REGISTRE_DES_STRATEGIES), encoding="utf-8-sig", newline="") as fh:
        lignes = list(csv.reader(fh))
    ent = lignes[0]
    with open(os.path.join(racine, "gouvernance/REGISTRE_REGLES.md"), encoding="utf-8") as fh:
        regles = fh.read()

    def registre(modifier):
        out = [list(l) for l in lignes]
        for l in out[1:]:
            if l:
                modifier(l)
        import io
        s = io.StringIO()
        csv.writer(s, lineterminator="\n").writerows(out)
        return s.getvalue()

    vrai = _radar(racine, travail, "vrai")
    if not vrai.startswith("✅") or "C5E10-OBS-V1" not in vrai or "20 séances" not in vrai:
        return False, "vraies fiches : %r" % vrai
    # APPEL DIRECT (réunion 2, 03-12-2026) : le contrôle B3 de CONTROLER_LA_GRILLE ne voit pas un appel fait dans le
    # processus du radar (son ⑨ ③) ; la fonction est donc AUSSI appelée ici, sur les vraies fiches, chargée du texte du
    # programme de la copie sans exécuter le radar (il s'exécute à l'import).
    with open(os.path.join(racine, REGISTRE_DES_STRATEGIES), encoding="utf-8-sig", newline="") as fh:
        fiches = list(csv.DictReader(fh))
    delai_de_la_c5_en_service = _fonction_du_radar(racine, "delai_de_la_c5_en_service")
    d_direct, c5_direct, e_direct, i_direct = delai_de_la_c5_en_service(fiches, regles)
    if d_direct != 20 or "C5E10-OBS-V1" not in c5_direct or e_direct or i_direct:
        return False, "appel direct : %r" % ((d_direct, c5_direct, e_direct, i_direct),)

    def h25(l):
        if l[ent.index("id")] == "C5E10-OBS-V1":
            l[ent.index("horizon")] = "25"

    def hors_service(l):
        if l[ent.index("etat_vie")].strip().upper() in ("QA", "PRODUCTION"):
            l[ent.index("etat_vie")] = "LABO"
    r201 = [l for l in regles.splitlines() if l.startswith("- **R-201**")]
    if len(r201) != 1 or r201[0].count("· 20 séances ·") != 1:
        return False, "la ligne R-201 de la copie n'a pas exactement un « · 20 séances · »"
    variantes = (("horizon 25", registre(h25), None, "C5E10-OBS-V1 : horizon '25' au lieu de 20"),
                 ("R-201 à 30", None, regles.replace(r201[0], r201[0].replace("· 20 séances ·", "· 30 séances ·")),
                  "au lieu de 30"),
                 ("aucune C5", registre(hors_service), None, "CONTRÔLE IMPOSSIBLE"))
    for nom, reg, reg_regles, attendu in variantes:
        l = _radar(racine, travail, nom.replace(" ", "_"), reg, reg_regles)
        if not l.startswith("❌") or attendu not in l:
            return False, "%s : %r" % (nom, l)
    return True, "vraies fiches ✅ (C5E10-QA-V1, C5E10-OBS-V1, 20 séances) ; horizon 25, R-201 à 30, aucune C5 → ❌"


CAS = (("P1", p1), ("P1R", p1r), ("P2", p2), ("P3", p3))


def interne(racine, travail, noms):
    """Joue les cas nommés dans ce processus et les écrit en JSON sur la sortie.

    ① RÔLE — Isoler une racine (vraie ou saboteuse) dans un processus neuf. ② CONTEXTE D'APPEL — `main`, par
    sous-processus. ③ ENTRÉE — `racine`, `travail`, `noms`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur ; une
    ligne « @@RESULTATS@@ ». [rend: rien] ⑥ TRAITEMENT — programmes/ de la racine en tête de sys.path, chaque cas sous
    try (une exception rend le cas faux, nommée). ⑦ UNITÉ — —. ⑧ POURQUOI — les modules d'une racine saboteuse ne se
    mêlent jamais à ceux de la vraie. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — rend la
    main. [sort: non]
    """
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    r = []
    for nom, f in CAS:
        if nom not in noms:
            continue
        t = os.path.join(travail, nom)
        os.makedirs(t, exist_ok=True)
        try:
            ok, detail = f(racine, t)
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
    ⑥ TRAITEMENT — ⓪ fichiers requis et ancres uniques, sinon 2 · ① cas · ② si tous verts et sans --sans-sabotages :
    chaque sabotage, sur une racine de liens durs dont seul le programme visé est un vrai fichier faussé, rejoue ses cas
    visés ; au moins un doit tomber. ⑦ UNITÉ — —. ⑧ POURQUOI — instructions §7. ⑨ CE QUI CLOCHE — un sabotage ne
    rejoue que ses cas visés (durée). ⑩ EFFET — dossier temporaire, effacé. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    if argv[1:2] == ["--interne"]:
        interne(argv[2], argv[3], argv[4].split(","))
        return 0
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    if os.path.lexists(os.path.join(source, ".git")):
        print("❌ IMPOSSIBLE — %s porte .git : l'épreuve ne tourne que sur une copie" % source)
        return 2
    manque = [f for f in FICHIERS_REQUIS if not os.path.isfile(os.path.join(source, f))]
    if manque:
        print("❌ IMPOSSIBLE — fichiers absents de la copie : %s" % ", ".join(manque))
        return 2
    for nom, quoi, cible, avant, apres, vises in SABOTAGES:
        n = open(os.path.join(source, "programmes", cible), encoding="utf-8").read().count(avant)
        if n != 1:
            print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, cible))
            return 2
    base = "/dev/shm" if os.path.isdir("/dev/shm") else None
    travail = tempfile.mkdtemp(prefix="lot_p_", dir=base)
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
