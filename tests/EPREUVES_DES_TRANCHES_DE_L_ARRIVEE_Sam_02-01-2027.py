#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DES TRANCHES DE L'ARRIVÉE DES SIGNAUX — Sam 02-01-2027 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. L'épreuve « un signal ne voit pas l'avenir » (tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py) porte 56 signaux le
02-01-2027 : plus de 3 heures d'un seul tenant sur GitHub, pour un délai de 5 500 s (DR-2 du superviseur de la réunion). Elle est donc une
FAMILLE de tranches : la 0, générale, joue les modules d'épreuve ; les autres se partagent les signaux du dépôt selon leur durée. Ce programme
prouve qu'aucun signal n'est oublié, qu'un signal nouveau est rangé d'office, qu'aucune tranche n'est prévue au-delà de 50 minutes, et qu'une
tranche coupée garde ce qu'elle a déjà dit. Ce que le lanceur exige de ces tranches est éprouvé ailleurs : cas C26 du séquenceur.

① RÔLE — Éprouver le découpage. ② CONTEXTE D'APPEL — La nuit ; à la main, dès qu'un signal s'ajoute :
    python3 -B tests/EPREUVES_DES_TRANCHES_DE_L_ARRIVEE_Sam_02-01-2027.py <racine> [--saboter]
③ ENTRÉE — La racine d'un dépôt. ④ CONDITIONS D'ENTRÉE — programmes/, tests/ et donnees/ y sont.
⑤ SORTIE — Une ligne par cas ; le code : 0 tout est vert (et chaque sabotage mord) · 1 sinon · 2 l'épreuve n'a pas pu tourner.
⑥ TRAITEMENT — Chaque cas lit la table et l'épreuve de la racine ; les copies sont faites de liens et de vrais programmes, jetées ensuite.
⑦ UNITÉ — Des secondes, des tranches. ⑧ POURQUOI — R-731, R-734 : un signal sans épreuve se dit, il ne se devine pas.
⑨ CE QUI CLOCHE — Les durées sont PRÉVUES, jamais mesurées ici. Aucun vrai signal n'est joué : la boucle qui les joue est la même que celle des cas.
⑩ EFFET — Dossiers temporaires, effacés. ⑪ TERMINAISON — Sort seul ; chaque sous-processus est borné. [sort: oui]
"""
import contextlib
import csv
import importlib.util
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import traceback

ARRIVEE = "tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py"
OUTIL = "tests/outils/FABRIQUER_LA_MESURE_DE_L_ARRIVEE.py"
DECOUPE = "programmes/DECOUPER_EN_TRANCHES.py"
TABLE = "tests/LANCEMENT_DES_EPREUVES.json"
FAMILLE = "ArriveeSignaux"
NOUVEAU = "programmes/MODULE_SIGNAL_TOUT_NEUF_DE_L_EPREUVE.py"
TEXTE_NOUVEAU = ('"""EN ESSAI · module de signal · Rôle : signal neuf de l\'épreuve des tranches.\nfonction_signal = signaux_neufs\n'
                 'reglages_signal = {"x": 1}\n"""\n\n\ndef signaux_neufs(ohlcv, x):\n    return []\n')


def charger(racine, chemin, nom):
    """Charge un programme de la racine. ①–⑪ : importlib, par son chemin. [rend: 1] [sort: non]"""
    s = importlib.util.spec_from_file_location(nom, os.path.join(racine, chemin))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def exiger(vrai, detail):
    """Lève AssertionError avec le détail si ce n'est pas vrai. [rend: rien] ①–⑪ : outil. [sort: non]"""
    if not vrai:
        raise AssertionError(str(detail)[:900])


def copier(racine, d):
    """Fait dans `d` une copie légère : programmes/ et tests/ en vrais fichiers, le reste en liens. [rend: rien] ①–⑪ : outil ; ne touche pas à la
    racine. [sort: non]"""
    for nom in os.listdir(racine):
        if nom not in (".git", "programmes", "tests"):
            os.symlink(os.path.join(racine, nom), os.path.join(d, nom))
    for dossier in ("programmes", "tests", "tests/outils"):
        os.makedirs(os.path.join(d, dossier))
        for f in os.listdir(os.path.join(racine, dossier)):
            p = os.path.join(racine, dossier, f)
            if f.endswith((".py", ".json")) and os.path.isfile(p):
                shutil.copy(p, os.path.join(d, dossier, f))
    os.symlink(os.path.join(racine, "tests", "resultats"), os.path.join(d, "tests", "resultats"))


def demander(racine, *arguments):
    """Lance l'épreuve d'arrivée de la racine ; rend (code, sortie). [rend: 2] ①–⑪ : au-delà de 60 s, tout le groupe est arrêté et le code est 124 :
    aucune demande de ces cas ne joue de signal. [sort: non]"""
    p = subprocess.Popen([sys.executable, "-B", os.path.join(racine, ARRIVEE), racine] + list(arguments), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, start_new_session=True)
    try:
        sortie = p.communicate(timeout=60)[0]
        return p.returncode, sortie
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        return 124, "pas fini en 60 s"


def famille(racine):
    """Rend les tranches de la famille, telles que le circuit les déplie : [(k, n, arguments)]. [rend: 1] ①–⑪ : lecture du fabricant (R-708). [sort: non]"""
    F = charger(racine, "programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py", "fabricant_des_tranches")
    return [(k, n, arguments) for _c, chemin, arguments, f, k, n in F.tranches_du_circuit(racine) if f == FAMILLE and chemin == ARRIVEE]


def signaux_relus(racine):
    """Relit, SANS l'épreuve d'arrivée, ce qu'elle doit couvrir. [rend: 2]

    ① RÔLE — Le témoin indépendant. ② CONTEXTE D'APPEL — t1. ③ ENTRÉE — `racine`. ④ CONDITIONS D'ENTRÉE — Le registre se lit.
    ⑤ SORTIE — DEUX valeurs : {(module, fonction, réglages)} des fiches ; {(module, fonction)} des modules déclarés. ⑥ TRAITEMENT — La dernière ligne
    de chaque identifiant du registre ; la ligne « fonction_signal = » de chaque module. ⑦ UNITÉ — — ⑧ POURQUOI — Deux lectures qui s'accordent.
    ⑨ CE QUI CLOCHE — Une fiche au signal mal déclaré ferait tomber ce cas : le juge la refuse aussi. ⑩ EFFET — — ⑪ TERMINAISON — Rend. [sort: non]
    """
    with open(os.path.join(racine, "donnees", "cac40_strategies.csv"), encoding="utf-8-sig", newline="") as fh:
        fiches = {l["id"]: l for l in csv.DictReader(fh)}
    des_fiches = {(l["module_signal"].strip(), l["fonction_signal"].strip(), json.dumps(json.loads(l["reglages_signal"] or "{}"), sort_keys=True))
                  for l in fiches.values() if (l["module_signal"] or "").strip().endswith(".py")}
    declares = set()
    for f in os.listdir(os.path.join(racine, "programmes")):
        if f.endswith(".py"):
            with open(os.path.join(racine, "programmes", f), encoding="utf-8") as fh:
                texte = fh.read()
            m = re.search(r"^[ \t]*fonction_signal[ \t]*=[ \t]*(\w+)[ \t]*$", texte, re.M)
            if m and "def %s(" % m.group(1) in texte:
                declares.add(("programmes/" + f, m.group(1)))
    return des_fiches, declares


def t1(racine):
    """La réunion des tranches de la table = tous les signaux du dépôt, chacun une fois, relus sans l'épreuve. [rend: 1] ①–⑪ : cas. [sort: non]"""
    A, parts = charger(racine, ARRIVEE, "arrivee_t1"), famille(racine)
    exiger(parts and [p[0] for p in parts] == list(range(parts[0][1])), parts)
    vus = []
    for k, n, arguments in parts:
        exiger(arguments == ["{copie}", "--tranche", str(k), str(n)], arguments)
        les_siens = A.repartir_les_signaux(racine, A.signaux_a_eprouver(racine)[0], n)[0][k]     # comme le fait la machine de cette tranche
        exiger(bool(les_siens) == (k > 0), (k, les_siens))
        vus += [(sg["module"], sg["fonction"], sg["reglages"]) for sg in les_siens]
    des_fiches, declares = signaux_relus(racine)
    exiger(len(des_fiches) > 20 and len(declares) > 20, (len(des_fiches), len(declares)))
    exiger(len(vus) == len(set(vus)), [x for x in vus if vus.count(x) > 1])
    exiger(not des_fiches - set(vus), sorted(des_fiches - set(vus)))
    exiger(not declares - {x[:2] for x in vus}, sorted(declares - {x[:2] for x in vus}))
    return "%d signaux en %d tranches, la générale en plus" % (len(vus), len(parts) - 1)


def t2(racine):
    """Aucune tranche de la table n'est prévue au-delà de 50 minutes sur GitHub. [rend: 1] ①–⑪ : cas. [sort: non]"""
    A, parts = charger(racine, ARRIVEE, "arrivee_t2"), famille(racine)
    _t, charges = A.repartir_les_signaux(racine, A.signaux_a_eprouver(racine)[0], parts[0][1])
    exiger(A.TRANCHE_AU_PLUS == 3000 and max(charges) <= A.TRANCHE_AU_PLUS, "%s : augmenter « tranches » de %s dans %s" % (charges, FAMILLE, TABLE))
    return "la plus longue : %d s prévues" % max(charges)


def t3(racine):
    """Un module de signal déposé, sans rien d'autre, tombe dans une tranche, et pèse la durée la plus longue permise. [rend: 1] ①–⑪ : cas, sur une
    copie. [sort: non]"""
    n = str(famille(racine)[0][1])
    with tempfile.TemporaryDirectory(prefix="tranches_arrivee_") as d:
        copier(racine, d)
        code, avant = demander(d, "--repartition", n)
        exiger(code == 0 and NOUVEAU not in avant, avant[-600:])
        with open(os.path.join(d, NOUVEAU), "w", encoding="utf-8") as fh:
            fh.write(TEXTE_NOUVEAU)
        code, apres = demander(d, "--repartition", n)
    lignes = [l for l in apres.splitlines() if NOUVEAU in l]
    exiger(code == 0 and len(lignes) == 1 and lignes[0].endswith("durée inconnue"), (code, lignes, apres[-300:]))
    somme = lambda s: sum(int(x) for x in re.findall(r"^TRANCHE \d+/\d+ : .*, (\d+) s prévues", s, re.M))
    exiger(1499 <= somme(apres) - somme(avant) <= 1501 + int(n), (somme(avant), somme(apres)))
    return "rangé, compté 1 500 s"


def t4(racine):
    """Le contrôle de la tranche générale nomme un signal oublié, en double, inconnu, une tranche vide, la vraie fiche perdue. [rend: 1] ①–⑪ : cas. [sort: non]"""
    A = charger(racine, ARRIVEE, "arrivee_t4")
    signaux = A.signaux_a_eprouver(racine)[0]
    bonnes = A.repartir_les_signaux(racine, signaux, 4)[0]
    exiger(A.defauts_de_la_repartition(signaux, bonnes) == [], "faux défaut")
    perdu = bonnes[1][0]
    dire = lambda tranches, tous=signaux: " ; ".join(A.defauts_de_la_repartition(tous, tranches))
    exiger("SIGNAL OUBLIÉ : " + A.cle_du_signal(perdu) in dire([[], bonnes[1][1:]] + bonnes[2:]), "oublié")
    exiger("SIGNAL DANS 2 TRANCHES : " + A.cle_du_signal(perdu) in dire(bonnes[:3] + [bonnes[3] + [perdu]]), "double")
    exiger("SIGNAL INCONNU" in dire(bonnes, [s for s in signaux if s is not perdu]), "inconnu")
    exiger("LA TRANCHE GÉNÉRALE PORTE" in dire([[perdu], bonnes[1][1:]] + bonnes[2:]), "générale")
    exiger("TRANCHE VIDE : 4" in dire(bonnes + [[]]), "vide")
    qa = [s for s in signaux if "fiche " + A.VRAIE_FICHE in s["sources"]]
    exiger(len(qa) == 1 and "LA VRAIE FICHE" in dire([[s for s in t if s not in qa] for t in bonnes]), "vraie fiche")
    jumeau = dict(perdu, fonction="une_autre")
    exiger("DEUX SIGNAUX SOUS LE MÊME NOM" in dire(bonnes + [[jumeau]], signaux + [jumeau]), "même nom")
    return "sept défauts, sept noms"


def t5(racine):
    """Une tranche joue tous ses signaux malgré un refus, rend 1, et 2 s'il manque un verdict ; sa ligne de fin se relit. [rend: 1] ①–⑪ : cas ; `lancer`
    remplacé en mémoire : aucun vrai signal. [sort: non]"""
    A, D = charger(racine, ARRIVEE, "arrivee_t5"), charger(racine, DECOUPE, "decoupe_t5")
    def tour(*rendus):
        """Joue une tranche de signaux inventés ; rend (code, lignes). [rend: 2] ①–⑪ : outil. [sort: non]"""
        file, tampon = list(rendus), io.StringIO()
        A.lancer = lambda *a, **k: file.pop(0)
        signaux = [{"module": "programmes/M%d.py" % i, "fonction": "f", "reglages": "{}", "sources": ["fiche F%d" % i]} for i in range(len(rendus))]
        with contextlib.redirect_stdout(tampon):
            code = A.jouer_une_tranche_de_signaux("/rien", 3, 7, signaux, 10)
        return code, tampon.getvalue().splitlines()
    passe, refuse, rien = (0, "PASSE · bien"), (1, "REFUSÉ · lit demain"), (124, "VALEUR · x\ndélai de 10 s dépassé")
    code, lignes = tour(passe, passe)
    exiger(code == 0 and D.allee_au_bout(lignes, 3) and not D.allee_au_bout(lignes, 4) and not D.allee_au_bout(lignes[:-1], 3), (code, lignes))
    code, lignes = tour(refuse, passe)
    exiger(code == 1 and D.allee_au_bout(lignes, 3), (code, lignes))
    attendu = ["  signal programmes/M1.py · f · réglages {} · fiche F1 · lancé en 0.0 s", "      -> code 0 · PASSE · bien"]
    exiger(any(lignes[i:i + 2] == attendu for i in range(len(lignes))), lignes)      # la forme que lit le lanceur
    exiger(any("NE PASSE PAS" in l and "M0.py" in l for l in lignes), lignes)
    code, lignes = tour(rien, refuse, passe)
    exiger(code == 2 and D.allee_au_bout(lignes, 3) and sum("-> code" in l for l in lignes) == 3, (code, lignes))
    return "un refus et un délai n'arrêtent pas la tranche"


def t6(racine):
    """Coupé par son délai, un lancement garde ce qu'il avait déjà dit. [rend: 1] ①–⑪ : cas ; un vrai processus arrêté à 3 s. [sort: non]"""
    A = charger(racine, ARRIVEE, "arrivee_t6")
    with tempfile.TemporaryDirectory(prefix="tranches_arrivee_") as d:
        with open(os.path.join(d, "lent.py"), "w", encoding="utf-8") as fh:
            fh.write("import time\nprint('DÉJÀ DIT', flush=True)\ntime.sleep(60)\n")
        code, sortie = A.lancer(d, "lent.py", delai=3)
    exiger(code == 124 and sortie.splitlines() == ["DÉJÀ DIT", "délai de 3 s dépassé"], (code, sortie))
    return "gardé"


def t7(racine):
    """Une demande de tranche mal écrite, hors bornes ou mêlée à autre chose s'arrête en code 2. [rend: 1] ①–⑪ : cas. [sort: non]"""
    for arguments in (("--tranche", "7", "7"), ("--tranche", "1"), ("--tranche", "a", "7"), ("--tranche", "0", "1"), ("--tranche", "1", "7", "--saboter"),
                      ("--tranche=1/7",), ("--repartition", "1"), ("--repartition", "x")):
        code, sortie = demander(racine, *arguments)
        exiger(code == 2 and "ARRÊT" in sortie, (arguments, code, sortie[-300:]))
    return "huit refus"


def t8(racine):
    """Les durées : la plus longue mesure, multipliée par son facteur ; jamais celle d'un signal refusé ni d'un module d'épreuve. [rend: 1] ①–⑪ : cas. [sort: non]"""
    O = charger(racine, OUTIL, "outil_t8")
    ligne = lambda module, r, s, code: "  signal programmes/%s.py · f · réglages %s · fiche F · lancé en %s s\n      -> code %d · x\n" % (module, r, s, code)
    un = ligne("A", '{"x": [1, 2]}', "10.0", 0) + ligne("B", "{}", "99.0", 1) + ligne("EPREUVE_ARRIVEE_Z", "{}", "99.0", 0) + ligne("A", "{}", "3.0", 0)
    deux = ligne("A", '{"x": [1, 2]}', "8.0", 0)
    texte = O.durees([(1, "un", un), (1.5, "deux", deux)], "essai")
    lues = {tuple(l[:3]): l[3] for l in csv.reader((x for x in texte.splitlines()[3:]), delimiter="\t", quoting=csv.QUOTE_NONE)}
    exiger(lues == {("programmes/A.py", "f", '{"x": [1, 2]}'): "12.0", ("programmes/A.py", "f", "{}"): "3.0"}, lues)
    return "deux réglages d'un même module, deux durées"


CAS = (("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4), ("T5", t5), ("T6", t6), ("T7", t7), ("T8", t8))
# nom : (fichier, texte à remplacer, remplaçant, cas qui doit tomber)
SABOTAGES = {
    "X1 un signal oublié par la répartition": (ARRIVEE, "if cle_du_signal(sg) in noms] for noms in choisis]", "if cle_du_signal(sg) in noms][:-1] for noms in choisis]", "T1"),
    "X2 oubli non contrôlé": (ARRIVEE, "               for x in noms if ranges.count(x) != 1]", "               for x in noms if ranges.count(x) > 1]", "T4"),
    "X3 double non contrôlé": (ARRIVEE, "               for x in noms if ranges.count(x) != 1]", "               for x in noms if ranges.count(x) < 1]", "T4"),
    "X4 tranche vide admise": (ARRIVEE, "if k and not t]", "if False]", "T4"),
    "X5 trop peu de tranches": (TABLE, '   "tranches": 8,\n   "pourquoi": "HUIT TRANCHES', '   "tranches": 3,\n   "pourquoi": "HUIT TRANCHES', "T2"),
    "X6 un signal nouveau pèse zéro": (ARRIVEE, "durees_des_signaux(racine), {}, n - 1)", "durees_des_signaux(racine), __import__(\"collections\").defaultdict(int, {cle_du_signal(sg): 0 for sg in signaux}), n - 1)", "T3"),
    "X7 sortie jetée au délai": (ARRIVEE, "        return 124, ecrit + (", "        return 124, \"\" + (", "T6"),
    "X8 la tranche s'arrête au premier refus": (ARRIVEE, "        sorties[(sg[\"module\"], sg[\"reglages\"])] = sortie\n", "        sorties[(sg[\"module\"], sg[\"reglages\"])] = sortie\n        if code:\n            break\n", "T5"),
    "X9 tranche rouge dite verte": (ARRIVEE, "else 1 if any(c for c, _l in verdicts.values()) else 0", "else 0", "T5"),
    "X10 fin d'une autre tranche admise": (DECOUPE, "    return fins == [str(k)]", "    return bool(fins)", "T5"),
    "X11 options mêlées à une tranche": (ARRIVEE, "    if _tranche and len(_reste) != 1:", "    if False:", "T7"),
    "X12 facteur oublié": (OUTIL, "float(en_cours[3]) * facteur", "float(en_cours[3])", "T8"),
    "X13 durée d'un refusé gardée": (OUTIL, 'if c.group(1) == "0":', "if True:", "T8"),
    "X14 vraie fiche non exigée": (ARRIVEE, "if portees == 1 else", "if True else", "T4"),
}


def jouer(racine, seul=None):
    """Joue les cas (ou un seul) ; rend les noms de ceux qui tombent. [rend: 1] ①–⑪ : affiche ; un cas qui plante tombe. [sort: non]"""
    tombes = []
    for nom, f in CAS:
        if seul in (None, nom):
            try:
                print("VERT  %s %s — %s" % (nom, " ".join(f.__doc__.split(" [rend")[0].split()), f(racine)), flush=True)
            except Exception:  # noqa: BLE001 — un cas qui plante est un cas qui tombe
                tombes.append(nom)
                print("ROUGE %s %s" % (nom, traceback.format_exc()[-1200:]), flush=True)
    return tombes


def saboter(racine):
    """Joue chaque sabotage sur une copie ; rend les noms des muets. [rend: 1] ①–⑪ : le seul cas visé, dans un autre processus ; un texte introuvable
    lève. [sort: non]"""
    muets = []
    for nom, (fichier, avant, apres, cas) in SABOTAGES.items():
        with tempfile.TemporaryDirectory(prefix="tranches_sabotage_") as d:
            copier(racine, d)
            p = os.path.join(d, fichier)
            with open(p, encoding="utf-8") as fh:
                texte = fh.read()
            if texte.count(avant) != 1:
                raise ValueError("%s : texte trouvé %d fois" % (nom, texte.count(avant)))
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(texte.replace(avant, apres))
            r = subprocess.run([sys.executable, "-B", os.path.join(d, "tests", os.path.basename(__file__)), d, "--seul=" + cas], capture_output=True, text=True, timeout=600)
        raison = next((l for l in reversed(r.stdout.splitlines()) if "Error" in l), r.stderr[-200:])
        mord = r.returncode == 1 and "ROUGE " + cas in r.stdout and "AssertionError" in raison
        print("%s %s → %s : %s" % ("MORD " if mord else "MUET ", nom, cas, raison[:170]), flush=True)
        muets += [] if mord else [nom]
    return muets


def main(argv):
    """La ligne de commande. ①–⑪ : voir l'en-tête ; « --seul=<cas> » sert aux sabotages. [rend: 1] [sort: non]"""
    options = [a for a in argv[2:] if a != "--saboter" and not (a.startswith("--seul=") and a[7:] in dict(CAS))]
    if len(argv) < 2 or argv[1].startswith("--") or options:
        print("USAGE : <racine> [--saboter]")
        return 2
    racine = os.path.abspath(argv[1])
    manquent = [f for f in (ARRIVEE, OUTIL, DECOUPE, TABLE, "donnees/cac40_strategies.csv") if not os.path.isfile(os.path.join(racine, f))]
    if manquent:
        print("ARRÊT : absents de %s : %s" % (racine, ", ".join(manquent)))
        return 2
    tombes = jouer(racine, next((a[7:] for a in argv[2:] if a.startswith("--seul=")), None))
    muets = saboter(racine) if "--saboter" in argv[2:] else []
    print("VERDICT : %s ; cas tombés : %s ; sabotages muets : %s" % ("ROUGE" if tombes or muets else "VERT", tombes or "aucun", muets or "aucun"))
    return 1 if tombes or muets else 0


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.exit(main(sys.argv))
