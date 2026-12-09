#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_L_EXECUTANT.py — épreuves de programmes/EXECUTER_UN_PLANNING.py, du verdict de preuve du pilote et de
programmes/ADAPTATEUR_EXECUTION_CAC40.py. Ven 27-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

① RÔLE — Prouver, sur un planning FACTICE sans rapport avec le CAC 40 (préparer un repas), que : une preuve « NON
  LIVRÉ » ou sans verdict n'est pas comptée faite ; une action qui échoue rend ÉCHEC et jamais « lancée » ; une étape
  n'est jamais lancée deux fois ; un redémarrage au milieu ne relance rien ; une étape sans action déclarée est rendue
  À LANCER PAR, jamais lancée ; un détecteur qui voit la fin écrit la preuve et la suite part au même passage ; et que
  des copies abîmées exprès font rougir au moins une épreuve (--mutations) ; et (A-1146) qu'un plan d'essai fictif
  va au bout joué par l'exécutant seul, et que chaque sabotage (étape tuée, épreuve rouge, relecteur muet) le fait
  rougir ou ENQUÊTER (épreuves B1-B8).
② CONTEXTE D'APPEL — python3 -I tests/EPREUVES_DE_L_EXECUTANT.py [--mutations]. --programmes=DOSSIER est réservé au
  lanceur de mutations.
③ ENTRÉE — options ci-dessus.
④ CONDITIONS D'ENTRÉE — programmes/PILOTER_UN_PLANNING.py, EXECUTER_UN_PLANNING.py, ADAPTATEUR_EXECUTION_CAC40.py,
  ETAT_DES_TRAVAUX.py ; git (épreuve du détecteur relu).
⑤ SORTIE — une ligne par épreuve ; UNE valeur : 0 tout passe (et chaque mutation est tuée), 1 sinon, 2 une mutation
  ne trouve pas son texte (R-734).
⑥ TRAITEMENT — plannings fabriqués dans des dossiers temporaires, heures imposées ; mutations : copie des programmes
  avec un texte remplacé, suite rejouée dans un sous-processus borné.
⑦ UNITÉ — heures de Paris imposées ; secondes (délais).
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle teste est une décoration.
⑨ CE QUI CLOCHE — le lanceur github n’est pas rejoué ; le détecteur github l’est sur un dépôt nu fabriqué (OUT2, G1-G7), sans les
  résultats rapatriés) ; la coupure de machine est simulée par la fin brutale du processus (os._exit), pas par une
  coupure de courant (le fsync n'est donc pas éprouvé).
⑩ EFFET — des dossiers temporaires, effacés.
⑪ TERMINAISON — chaque sous-processus est borné (300 s par mutation ; dépassement → code 2).
"""
import datetime
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROGRAMMES = os.path.join(RACINE, "programmes")
for a in sys.argv[1:]:
    if a.startswith("--programmes="):
        PROGRAMMES = a.split("=", 1)[1]
ECHECS = []
# Vraies premières lignes de preuves du plan R505 (R-732), relevées le 27-11-2026 à 22h45 :
LIGNE_REELLE_NON_LIVRE = "# W2e — NON LIVRÉ : FUSION L1 → L2 EN CONFLIT — Ven 27-11-2026 vers 21h12 (Paris, horloge lue 21h09)"
LIGNE_REELLE_LIVRE_SANS_VERDICT = "# L1 — LIVRÉ — Ven 27-11-2026 ~20h50 (Paris)"
# Vraie ligne de /home/claude/PLAN_R505/preuves/REFK_LIVRE.md, relevée le 02-12-2026 vers 02h35 (début) :
LIGNE_REELLE_DECISION = ("DÉCISION POUR JEAN-LUC : la comparaison de l'outil à la référence se fait-elle au chiffre "
                         "près (127, exigeant la même graine 20261114 et le même ordre de tirage que l'expert)")


def charger(nom):
    """① RÔLE — Charger un programme depuis PROGRAMMES (copie mutée ou vraie). ② CONTEXTE D'APPEL — les épreuves.
    ③ ENTRÉE — nom du fichier sans .py. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — — ⑧ POURQUOI — les mutations chargent la copie. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — exécute le module. ⑪ TERMINAISON — revient. [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, os.path.join(PROGRAMMES, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def voir(nom, condition, detail=""):
    """① RÔLE — Noter une épreuve. ② CONTEXTE D'APPEL — partout. ③ ENTRÉE — nom, booléen, détail.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: 0] ⑥ TRAITEMENT — afficher OK/ÉCHEC. ⑦ UNITÉ — —
    ⑧ POURQUOI — une ligne par propriété. ⑨ CE QUI CLOCHE — — ⑩ EFFET — affiche, remplit ECHECS. ⑪ TERMINAISON — revient.
    """
    print(("OK    " if condition else "ÉCHEC ") + nom + ("" if condition else f" — {detail}"))
    if not condition:
        ECHECS.append(nom)


def h(hhmm):
    """① RÔLE — Heure imposée du 01-12-2026. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — « HH:MM ».
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : datetime de Paris. [rend: 1] ⑥ TRAITEMENT — —
    ⑦ UNITÉ — heure de Paris. ⑧ POURQUOI — passages reproductibles. ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
    ⑪ TERMINAISON — revient.
    """
    return datetime.datetime(2026, 12, 1, int(hhmm[:2]), int(hhmm[3:]), tzinfo=PARIS)


ADAPTATEUR_FACTICE = '''import os
def lancer_coupure(argument, ctx):
    with open(os.path.join(ctx["racine"], "compteur_" + ctx["etape"]), "a") as f:
        f.write("x")
    os._exit(9)
def detecter_fichier(argument, ctx):
    c = os.path.join(ctx["racine"], argument)
    s = open(c).read().strip() if os.path.exists(c) else ""
    return {"signature": s, "verdict": "LIVRÉ" if s == "servi" else "", "detail": "signal : " + (s or "aucun")}
LANCEURS = {"coupure": lancer_coupure}
DETECTEURS = {"fichier": detecter_fichier}
'''


def fabriquer(etapes, actions=(), reveils=(), adaptateur=True):
    """① RÔLE — Fabriquer un planning factice (un repas) dans un dossier temporaire.
    ② CONTEXTE D'APPEL — chaque épreuve. ③ ENTRÉE — lignes d'étapes « id;libelle;deps;executant;ressource;preuve »,
    lignes d'actions et de réveils. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : dossier du planning, dossier
    d'état. [rend: 2] ⑥ TRAITEMENT — écrire les CSV. ⑦ UNITÉ — — ⑧ POURQUOI — A-1017 : un planning sans rapport avec
    le CAC 40. ⑨ CE QUI CLOCHE — — ⑩ EFFET — crée des fichiers. ⑪ TERMINAISON — revient.
    """
    d = tempfile.mkdtemp(prefix="repas_")
    etat = tempfile.mkdtemp(prefix="etat_repas_")
    with open(os.path.join(d, "planning.csv"), "w", encoding="utf-8") as f:
        f.write("cle;valeur\nnom;REPAS\ndelai_de_confirmation_min;30\ndelai_d_action_s;20\n"
                + ("adaptateur_d_execution;adaptateur_factice.py\n" if adaptateur else ""))
    with open(os.path.join(d, "ressources.csv"), "w", encoding="utf-8") as f:
        f.write("ressource;capacite;palier_initial;pas;source;mesure\ncuisine;4;4;1;factice;\n")
    with open(os.path.join(d, "etapes.csv"), "w", encoding="utf-8") as f:
        f.write("etape;libelle;depend_de;executant;ressource;duree_h;preuve;etat\n")
        for l in etapes:
            e, lib, deps, ex, preuve = l
            f.write(f"{e};{lib};{deps};{ex};cuisine;1;{preuve};\n")
    with open(os.path.join(d, "actions.csv"), "w", encoding="utf-8") as f:
        f.write("etape;lanceur;argument\n" + "".join(a + "\n" for a in actions))
    with open(os.path.join(d, "reveils.csv"), "w", encoding="utf-8") as f:
        f.write("etape;detecteur;argument\n" + "".join(a + "\n" for a in reveils))
    with open(os.path.join(d, "adaptateur_factice.py"), "w", encoding="utf-8") as f:
        f.write(ADAPTATEUR_FACTICE)
    return d, etat


def ecrire(chemin, texte):
    """① RÔLE — Écrire un fichier. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — chemin, texte. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — — [rend: 0] ⑥ TRAITEMENT — —  ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — écrit.
    ⑪ TERMINAISON — revient.
    """
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte)


def compteur(d, e):
    """① RÔLE — Combien de fois l'action de `e` a tourné. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — dossier, étape.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : entier. [rend: 1] ⑥ TRAITEMENT — longueur du fichier compteur.
    ⑦ UNITÉ — exécutions. ⑧ POURQUOI — le double lancement se mesure. ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
    ⑪ TERMINAISON — revient.
    """
    c = os.path.join(d, "compteur_" + e)
    return len(open(c).read()) if os.path.exists(c) else 0


def epreuves_du_verdict(P, X):
    """① RÔLE — Le verdict de preuve du pilote. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — modules pilote, exécutant.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: 0] ⑥ TRAITEMENT — cinq preuves, deux préfixes, puis le passage.
    ⑦ UNITÉ — — ⑧ POURQUOI — 27-11-2026 21h21 : une preuve « NON LIVRÉ » comptée faite. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — revient.
    """
    d, etat = fabriquer([
        ("A", "éplucher", "", "agent", "verdict:p/A.md"),
        ("B", "cuire", "A", "agent", "verdict:p/B.md"),
        ("C", "dresser", "", "agent", "verdict:p/C.md"),
        ("D", "laver", "", "agent", "verdict:p/D.md"),
        ("E", "ranger", "", "agent", "fichier:p/E.md"),
        ("F", "sécher", "", "agent", "fichier:p/F.md"),
        ("G", "servir", "", "agent", "verdict:p/G.md")])
    ecrire(os.path.join(d, "p/A.md"), "VERDICT : NON LIVRÉ\n" + LIGNE_REELLE_LIVRE_SANS_VERDICT + "\n")
    ecrire(os.path.join(d, "p/C.md"), "\n# VERDICT : **LIVRÉ**\nsuite\n")
    ecrire(os.path.join(d, "p/D.md"), LIGNE_REELLE_NON_LIVRE + "\n")
    ecrire(os.path.join(d, "p/E.md"), LIGNE_REELLE_LIVRE_SANS_VERDICT + "\n")
    ecrire(os.path.join(d, "p/F.md"), "VERDICT : NON LIVRÉ\n")
    ecrire(os.path.join(d, "p/G.md"), "VERDICT : LIVRE\n")
    r = P.passage(d, h("10:00"), {}, etat, True)
    E = {e: v["etat"] for e, v in r["etats"].items()}
    voir("V1 verdict: « VERDICT : NON LIVRÉ » → À VÉRIFIER, pas fait", E["A"] == "a_verifier", E["A"])
    voir("V2 la suite d'une preuve NON LIVRÉ n'est pas lancée", "B" not in r["lancer"], r["lancer"])
    voir("V3 verdict: « # VERDICT : **LIVRÉ** » en 1re ligne non vide → fait", E["C"] == "fait", E["C"])
    voir("V4 verdict: vraie ligne W2e « NON LIVRÉ » sans ligne VERDICT → À VÉRIFIER", E["D"] == "a_verifier", E["D"])
    voir("V5 fichier: vraie ligne L1 sans verdict → fait (ancien préfixe gardé)", E["E"] == "fait", E["E"])
    voir("V6 fichier: « VERDICT : NON LIVRÉ » → À VÉRIFIER", E["F"] == "a_verifier", E["F"])
    voir("V7 verdict: « LIVRE » sans accent → À VÉRIFIER (règle stricte)", E["G"] == "a_verifier", E["G"])
    voir("V8 ligne PREUVE À VÉRIFIER écrite", any(l.startswith("PREUVE À VÉRIFIER A ") for l in r["lignes"]))
    voir("V9 verdict PEUT S'ARRÊTER cite les preuves à vérifier", "a_verifier" in r["raison"], r["raison"])
    voir("V10 fichier illisible (non UTF-8) → ILLISIBLE",
         P.verdict_de_la_preuve(_octets(b"\xff\xfeVERDICT : LIVR\xc9\n"))[0] == "ILLISIBLE")
    # Mesure du 02-12-2026 sur les vraies preuves L4_LIVRE.md, V1_RELU.md, I1FIX_LIVRE.md : « É » coupé à l'octet 4 095.
    coupe = "VERDICT : LIVRÉ\n".encode() + b"x" * (4095 - len("VERDICT : LIVRÉ\n".encode())) + "É suite\n".encode()
    voir("V11 un « É » coupé par la borne de 4 096 octets → LIVRÉ, pas ILLISIBLE",
         P.verdict_de_la_preuve(_octets(coupe))[0] == "LIVRÉ", P.verdict_de_la_preuve(_octets(coupe)))
    invalide = "VERDICT : LIVRÉ\n".encode() + b"\xff" + b"x" * 5000
    voir("V12 un octet invalide AVANT la borne → toujours ILLISIBLE",
         P.verdict_de_la_preuve(_octets(invalide))[0] == "ILLISIBLE", P.verdict_de_la_preuve(_octets(invalide)))


def _octets(b):
    """① RÔLE — Écrire des octets dans un fichier temporaire. ② CONTEXTE D'APPEL — V10. ③ ENTRÉE — octets.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le chemin. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — octets.
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — écrit. ⑪ TERMINAISON — revient.
    """
    f = tempfile.NamedTemporaryFile(delete=False)
    f.write(b)
    f.close()
    return f.name


def epreuves_de_l_executant(P, X):
    """① RÔLE — Les propriétés de l'exécutant. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — modules.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: 0] ⑥ TRAITEMENT — passages successifs à heures imposées.
    ⑦ UNITÉ — — ⑧ POURQUOI — mandat OUT1 (27-11-2026). ⑨ CE QUI CLOCHE — — ⑩ EFFET — dossiers temporaires, sous-processus.
    ⑪ TERMINAISON — bornée.
    """
    py = sys.executable
    # Commande qui compte ses passages et écrit sa preuve LIVRÉ ; une qui échoue ; une étape manuelle.
    d, etat = fabriquer([
        ("A", "éplucher", "", "agent", "verdict:p/A.md"),
        ("B", "cuire", "A", "agent", "verdict:p/B.md"),
        ("C", "goûter", "", "Jean-Luc", "verdict:p/C.md"),
        ("K", "casser", "", "agent", "verdict:p/K.md")],
        actions=[f"A;commande;{py} -c \"[open('compteur_A','a').write('x'), __import__('os').makedirs('p',exist_ok=True), "
                 f"open('p/A.md','w').write('VERDICT : LIVRÉ\\n')]\"",
                 f"B;commande;{py} -c \"open('compteur_B','a').write('x')\"",
                 f"K;commande;{py} -c \"[open('compteur_K','a').write('x'), __import__('sys').exit(3)]\""])
    r1 = X.passage_d_execution(d, h("09:00"), {}, etat)
    voir("X1 A lancée une fois et sa preuve écrite", compteur(d, "A") == 1 and os.path.exists(os.path.join(d, "p/A.md")),
         compteur(d, "A"))
    voir("X2 K : action en code 3 → ÉCHEC, jamais LANCÉE",
         any(l.startswith("ÉCHEC K") for l in r1["lignes"]) and not any(l.startswith("LANCÉE K") for l in r1["lignes"]),
         [l for l in r1["lignes"] if " K" in l])
    m = json.load(open(os.path.join(etat, "EXECUTIONS.json")))
    voir("X3 mémoire : K au statut echec", [v["statut"] for v in m["lancements"].values() if v["etape"] == "K"] == ["echec"])
    voir("X4 C sans action : À LANCER PAR Jean-Luc, rien exécuté",
         any(l.startswith("À LANCER PAR Jean-Luc C") for l in r1["lignes"]), [l for l in r1["lignes"] if " C" in l])
    r2 = X.passage_d_execution(d, h("09:10"), {}, etat)
    voir("X5 B lancée au passage suivant (A faite), une fois", compteur(d, "B") == 1, compteur(d, "B"))
    for t in ("09:20", "09:40", "10:30", "11:00"):
        r = X.passage_d_execution(d, h(t), {}, etat)
    voir("X6 double lancement impossible : A 1, B 1, K 1 après six passages",
         (compteur(d, "A"), compteur(d, "B"), compteur(d, "K")) == (1, 1, 1),
         (compteur(d, "A"), compteur(d, "B"), compteur(d, "K")))
    voir("X7 réveil au premier passage (manuel, échec)", bool(r1["reveil"]), r1["reveil"])
    voir("X8 pas de réveil redit pour la même raison", not [x for x in r["reveil"] if x.startswith(("manuel", "echec"))],
         r["reveil"])
    voir("X9 code 4 au passage de l'échec", r1["code"] == 4, r1["code"])
    # Nouvelle tentative de K : seulement après À VÉRIFIER (délai 30 min) et --liberer.
    r = X.passage_d_execution(d, h("11:05"), {}, etat, liberer=["K"])
    voir("X10 après --liberer, K relancée une fois (nouvelle heure du pilote)", compteur(d, "K") == 2, compteur(d, "K"))

    # Redémarrage au milieu : le lanceur tue le processus APRÈS l'inscription (coupure), puis on relance.
    d, etat = fabriquer([("R", "rôtir", "", "agent", "verdict:p/R.md")], actions=["R;coupure;"])
    code = subprocess.run([py, "-I", os.path.join(PROGRAMMES, "EXECUTER_UN_PLANNING.py"), d, f"--etat={etat}",
                           "--maintenant=2026-12-01T12:00"], capture_output=True, timeout=60).returncode
    voir("X11 coupure simulée : le processus est mort (code 9)", code == 9, code)
    if code == 9:
        r = X.passage_d_execution(d, h("12:10"), {}, etat)
        r = X.passage_d_execution(d, h("12:20"), {}, etat)
        voir("X12 après redémarrage : R INCERTAIN, jamais relancée (compteur 1)",
             compteur(d, "R") == 1 and any(l.startswith("INCERTAIN R") for l in r["lignes"]),
             (compteur(d, "R"), [l for l in r["lignes"] if " R" in l]))
    else:
        # Mesure du 29-11-2026 à 20h47 : sans coupure en sous-processus, le passage suivant DANS ce processus lançait
        # le lanceur « coupure » (os._exit(9)) et tuait l'épreuve elle-même : 16 épreuves muettes. Non joué.
        voir("X12 après redémarrage : R INCERTAIN, jamais relancée (compteur 1)", False,
             "non jouée : X11 n'a pas coupé, un passage ici lancerait la coupure dans le processus d'épreuve")
    # Coupure AVANT l'inscription : le pilote a écrit son lancement, l'exécutant rien → lancé au passage suivant, une fois.
    d, etat = fabriquer([("S", "saler", "", "agent", "verdict:p/S.md")],
                        actions=[f"S;commande;{py} -c \"open('compteur_S','a').write('x')\""])
    X.passage_d_execution(d, h("08:00"), {}, etat)   # S lancée à 08h00 ; on efface la mémoire de l'exécutant :
    m = json.load(open(os.path.join(etat, "EXECUTIONS.json")))
    m["lancements"] = {}
    json.dump(m, open(os.path.join(etat, "EXECUTIONS.json"), "w"))
    if os.path.exists(os.path.join(d, "compteur_S")):
        os.remove(os.path.join(d, "compteur_S"))
    X.passage_d_execution(d, h("08:10"), {}, etat)
    X.passage_d_execution(d, h("08:20"), {}, etat)
    voir("X13 coupure avant l'inscription : lancée au passage suivant, une seule fois", compteur(d, "S") == 1,
         compteur(d, "S"))
    # Antérieure : lancement du pilote avant le premier passage de l'exécutant.
    d, etat = fabriquer([("T", "tamiser", "", "agent", "verdict:p/T.md")],
                        actions=[f"T;commande;{py} -c \"open('compteur_T','a').write('x')\""])
    P.passage(d, h("07:00"), {}, etat, True)
    r = X.passage_d_execution(d, h("07:30"), {}, etat)
    voir("X14 lancement antérieur à l'exécutant : ANTÉRIEURE, non lancé", compteur(d, "T") == 0 and
         any(l.startswith("ANTÉRIEURE T") for l in r["lignes"]), compteur(d, "T"))
    # Détecteur : fin observée → preuve écrite → la suite part au même passage.
    d, etat = fabriquer([("U", "attendre le four", "", "Cowork", "verdict:p/U.md"),
                         ("W", "servir", "U", "agent", "verdict:p/W.md")],
                        actions=[f"W;commande;{py} -c \"open('compteur_W','a').write('x')\""],
                        reveils=["U;fichier;signal"])
    ecrire(os.path.join(d, "signal"), "froid")
    r = X.passage_d_execution(d, h("13:00"), {}, etat)
    voir("X15 U sans action : À LANCER PAR Cowork", any(l.startswith("À LANCER PAR Cowork U") for l in r["lignes"]))
    r = X.passage_d_execution(d, h("13:10"), {}, etat)
    voir("X16 signal inchangé : pas TERMINÉ", not r["finies"] and not os.path.exists(os.path.join(d, "p/U.md")))
    ecrire(os.path.join(d, "signal"), "servi")
    r = X.passage_d_execution(d, h("13:20"), {}, etat)
    tete = open(os.path.join(d, "p/U.md")).readline().strip() if os.path.exists(os.path.join(d, "p/U.md")) else ""
    voir("X17 signal changé : TERMINÉ U, preuve « VERDICT : LIVRÉ »", r["finies"] == ["U"] and tete == "VERDICT : LIVRÉ",
         (r["finies"], tete))
    voir("X18 la suite W part au même passage", compteur(d, "W") == 1, compteur(d, "W"))
    voir("X19 TERMINÉ réveille", any(x.startswith("terminee U") for x in r["reveil"]), r["reveil"])
    # Verrou.
    import fcntl
    f = open(os.path.join(etat, "EXECUTANT.lock"), "a")
    fcntl.flock(f, fcntl.LOCK_EX)
    try:
        X.passage_d_execution(d, h("13:30"), {}, etat)
        voir("X20 second exécutant refusé", False, "pas d'Arret")
    except X.Arret:
        voir("X20 second exécutant refusé", True)
    f.close()
    # Déclaration fausse.
    d, etat = fabriquer([("A", "a", "", "agent", "verdict:p/A.md")], actions=["Z;commande;true"])
    try:
        X.passage_d_execution(d, h("14:00"), {}, etat)
        voir("X21 action pour une étape inconnue → ARRET", False)
    except X.Arret:
        voir("X21 action pour une étape inconnue → ARRET", True)
    # Raison persistante (preuve NON LIVRÉ, vraie ligne W2e) : dite au premier passage, jamais redite ensuite.
    d, etat = fabriquer([("N", "nettoyer", "", "agent", "verdict:p/N.md")])
    ecrire(os.path.join(d, "p/N.md"), LIGNE_REELLE_NON_LIVRE + "\n")
    r1 = X.passage_d_execution(d, h("15:00"), {}, etat)
    r2 = X.passage_d_execution(d, h("15:10"), {}, etat)
    voir("X22 raison persistante dite une fois, pas redite au passage suivant",
         "preuve_a_verifier N" in r1["reveil"] and r2["reveil"] == [], (r1["reveil"], r2["reveil"]))
    # R-764 : une ligne « DÉCISION POUR JEAN-LUC : » (vraie ligne de REFK_LIVRE.md) en tête, réveil une fois.
    d, etat = fabriquer([("Q", "goûter", "", "agent", "verdict:p/Q.md"), ("Y", "y", "Q", "agent", "verdict:p/Y.md")])
    ecrire(os.path.join(d, "p/Q.md"), "VERDICT : LIVRÉ\n  DÉCISION POUR JEAN-LUC : citée, pas en début de ligne\n"
           + LIGNE_REELLE_DECISION + "\n")
    r1 = X.passage_d_execution(d, h("16:00"), {}, etat)
    r2 = X.passage_d_execution(d, h("16:10"), {}, etat)
    voir("X23 DÉCISION POUR JEAN-LUC en TÊTE de chaque passage, et elle seule (pas la ligne citée en retrait)",
         all(x["lignes"][0].startswith("DÉCISION POUR JEAN-LUC [Q] : la comparaison") and
             sum(l.startswith("DÉCISION POUR JEAN-LUC") for l in x["lignes"]) == 1 for x in (r1, r2)),
         r1["lignes"][:2])
    voir("X24 une décision réveille une fois, pas deux", any(x.startswith("decision Q") for x in r1["reveil"])
         and not any(x.startswith("decision") for x in r2["reveil"]), (r1["reveil"], r2["reveil"]))


ACTEURS_FICTIFS = {
    # Lance un acteur fictif DÉTACHÉ (il survit à la commande, comme un calcul GitHub ou une relecture Cowork).
    # Il note le numéro du processus dans « pids » : l'épreuve attend sa fin réelle avant le passage suivant.
    "detacher.py": "import os, subprocess, sys\np = subprocess.Popen([sys.executable] + sys.argv[1:], start_new_session=True,\n"
                   "                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n"
                   "open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pids'), 'a').write(f'{p.pid}\\n')\n",
    # Le travail de P1 : écrit sa preuve, sauf sabotage « tuer » (le processus meurt sans rien produire).
    "travailleur.py": "import os, signal, sys, time\nd = os.path.dirname(os.path.abspath(__file__))\ntime.sleep(0.05)\n"
                      "if os.path.exists(os.path.join(d, 'SABOTAGE_tuer')):\n    os.kill(os.getpid(), signal.SIGKILL)\n"
                      "os.makedirs(os.path.join(d, 'p'), exist_ok=True)\n"
                      "open(os.path.join(d, 'p', 'P1.md'), 'w', encoding='utf-8').write('VERDICT : LIVRÉ\\n')\n",
    # L'épreuve de E : verte si P1 a produit, rouge sous sabotage ; écrit sa preuve seulement si verte.
    "epreuve_fictive.py": "import os, sys\nd = os.path.dirname(os.path.abspath(__file__))\n"
                          "ok = os.path.exists(os.path.join(d, 'p', 'P1.md')) and not os.path.exists(os.path.join(d, 'SABOTAGE_rouge'))\n"
                          "print('épreuve fictive :', 'verte' if ok else 'ROUGE')\nif not ok:\n    sys.exit(1)\n"
                          "open(os.path.join(d, 'p', 'E.md'), 'w', encoding='utf-8').write('VERDICT : LIVRÉ\\n')\n",
    # Le relecteur fictif de R : pousse un RELU sur la branche travail-x du dépôt nu, comme Cowork ; « muet » : rien ;
    # « refuse » : un RELU NÉGATIF (OUT1-1, RELU Cowork du 02-12-2026 03h52).
    "relecteur_fictif.py": (
        "import os, subprocess, time\n"
        "d = os.path.dirname(os.path.abspath(__file__))\n"
        "time.sleep(0.05)\n"
        "if not os.path.exists(os.path.join(d, 'SABOTAGE_muet')):\n"
        "    refus = os.path.exists(os.path.join(d, 'SABOTAGE_refuse'))\n"
        "    v = \"NON DÉPLOYABLE EN L'ÉTAT — À REPRENDRE\" if refus else 'DÉPLOYABLE'\n"
        "    c = os.path.join(d, 'clone')\n"
        "    relue = subprocess.run(['git', '-C', c, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()\n"
        "    g = ['git', '-C', c, '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false']\n"
        "    if os.path.exists(os.path.join(d, 'SABOTAGE_perime')):\n"
        "        open(os.path.join(c, 'code.txt'), 'a').write('corrigé pendant la relecture\\n')\n"
        "        subprocess.run(g + ['-c', 'user.name=t', 'commit', '-qam', 'code'], check=True)\n"
        "    signe = 'Claude' if os.path.exists(os.path.join(d, 'SABOTAGE_non_signe')) else 'Cowork'\n"
        "    os.makedirs(os.path.join(c, 'echanges'), exist_ok=True)\n"
        "    with open(os.path.join(c, 'echanges', 'RELU.md'), 'w', encoding='utf-8') as f:\n"
        "        f.write('RELU PAR : ' + signe + ' · branche travail-x · pointe relue ' + relue + ' · début\\n'\n"
        "                'SERT : A-1\\n## VERDICT : ' + v + '\\n')\n"
        "    subprocess.run(g + ['-c', 'user.name=cowork', 'add', '-A'], check=True)\n"
        "    subprocess.run(g + ['-c', 'user.name=cowork', 'commit', '-qm', 'relu'], check=True)\n"
        "    subprocess.run(g + ['push', '-q', 'origin', 'HEAD:travail-x'], check=True, capture_output=True)\n"),
    # L'adaptateur de l'essai : le VRAI détecteur « relu » de l'adaptateur CAC 40, chargé là où vivent les programmes
    # éprouvés (paramètre programmes_reels : la copie mutée pendant les mutations).
    "adaptateur_bout_en_bout.py": (
        "import importlib.util, os\n"
        "def detecter_relu(argument, ctx):\n"
        "    c = os.path.join(ctx['params']['programmes_reels'], 'ADAPTATEUR_EXECUTION_CAC40.py')\n"
        "    s = importlib.util.spec_from_file_location('adaptateur_reel', c)\n"
        "    m = importlib.util.module_from_spec(s)\n"
        "    s.loader.exec_module(m)\n"
        "    return m.detecter_relu(argument, ctx)\n"
        "LANCEURS = {}\n"
        "DETECTEURS = {'relu': detecter_relu}\n"),
}


def depot_de_relecture(d):
    """① RÔLE — Fabriquer, dans le dossier du planning, un dépôt nu et son clone, avec une branche travail-x SANS RELU.
    ② CONTEXTE D'APPEL — `essai_de_bout_en_bout`. ③ ENTRÉE — dossier. ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — UNE valeur : le chemin du clone. [rend: 1] ⑥ TRAITEMENT — init nu, clone, un commit, poussée.
    ⑦ UNITÉ — — ⑧ POURQUOI — la branche doit exister avant la relecture, sinon le détecteur ne peut pas prendre sa
    signature de départ. ⑨ CE QUI CLOCHE — — ⑩ EFFET — crée deux dépôts. ⑪ TERMINAISON — git local borné.
    """
    nu, clone = os.path.join(d, "nu.git"), os.path.join(d, "clone")
    g = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false"]
    subprocess.run(g + ["init", "-q", "--bare", nu], check=True, timeout=60)
    subprocess.run(g + ["clone", "-q", nu, clone], check=True, capture_output=True, timeout=60)
    ecrire(os.path.join(clone, "code.txt"), "travail\n")
    subprocess.run(g + ["-C", clone, "add", "-A"], check=True, timeout=60)
    subprocess.run(g + ["-C", clone, "commit", "-qm", "travail"], check=True, timeout=60)
    subprocess.run(g + ["-C", clone, "push", "-q", "origin", "HEAD:travail-x"], check=True, capture_output=True, timeout=60)
    return clone


def attendre_les_acteurs(d, borne_s=20.0):
    """① RÔLE — Attendre la fin réelle des acteurs détachés notés dans « pids ». ② CONTEXTE D'APPEL — entre deux
    passages de `essai_de_bout_en_bout`. ③ ENTRÉE — dossier du planning ; borne en secondes. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si tous ont fini dans la borne. [rend: 1] ⑥ TRAITEMENT — /proc/<pid>/stat absent ou
    état Z (zombie : fini, pas encore ramassé). ⑦ UNITÉ — secondes réelles. ⑧ POURQUOI — un sommeil fixe rend
    l'épreuve lente et dépendante de la charge de la machine. ⑨ CE QUI CLOCHE — Linux seulement (/proc).
    ⑩ EFFET — — ⑪ TERMINAISON — bornée.
    """
    import time
    fin = time.monotonic() + borne_s
    c = os.path.join(d, "pids")
    pids = [int(x) for x in open(c).read().split()] if os.path.exists(c) else []

    def vivant(p):
        try:
            return open(f"/proc/{p}/stat").read().rsplit(")", 1)[1].split()[0] != "Z"
        except OSError:
            return False
    while any(vivant(p) for p in pids):
        if time.monotonic() > fin:
            return False
        time.sleep(0.02)
    return True


def essai_de_bout_en_bout(sabotage=None):
    """① RÔLE — A-1146 : jouer un plan d'essai FICTIF de bout en bout par l'exécutant SEUL (sa ligne de commande, en
      sous-processus, sans geste de personne), sain ou saboté, et rendre ce qu'il a dit.
    ② CONTEXTE D'APPEL — `epreuves_de_bout_en_bout`.
    ③ ENTRÉE — `sabotage` : None, « tuer » (le travail détaché de P1 meurt sans rien produire), « rouge »
      (l'épreuve de E rend 1), « muet » (le relecteur de R ne répond jamais), « refuse » (le relecteur pousse
      un RELU « NON DÉPLOYABLE EN L'ÉTAT — À REPRENDRE », OUT1-1), « perime » (du code est poussé pendant la
      relecture : le RELU porte sur une pointe dont le code a changé, OUT1-4), « non_signe » (RELU PAR : Claude, OUT1-4),
      « tuer_synchrone » (la commande de P1
      est tuée par SIGKILL).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des (heure, code, sortie) des passages ; le dossier du planning.
      [rend: 2]
    ⑥ TRAITEMENT — plan P1 (agent, travail détaché) → E (agent, épreuve) → R (Cowork, relecteur détaché, fin guettée
      par le VRAI détecteur « relu » de programmes/ADAPTATEUR_EXECUTION_CAC40.py, sur un dépôt nu local) → F (agent) ; durée 1 h chacune ; un passage toutes les 10 minutes simulées de
      10h00 à 11h40 ; entre deux passages, attente de la fin réelle des acteurs détachés (`attendre_les_acteurs`).
    ⑦ UNITÉ — heures de Paris simulées ; secondes réelles.
    ⑧ POURQUOI — A-1146 (Jean-Luc, 29-11-2026 20h40, « 1 ») : « un plan d'essai fictif joué entièrement par OUT1
      seul, sans personne, puis saboté — une étape tuée, une épreuve rouge, un relecteur muet — chaque sabotage
      devant le faire rougir ou sortir « ENQUÊTER » ». Une garantie sur parole n'en est pas une (R-731).
    ⑨ CE QUI CLOCHE — les acteurs sont fictifs : le vrai lanceur GitHub et le vrai relecteur Cowork ne sont pas
      joués (ils demandent le dépôt public et une tâche Cowork) ; le temps est simulé par --maintenant.
    ⑩ EFFET — dossiers temporaires ; processus détachés courts (0,3 s).
    ⑪ TERMINAISON — 11 passages bornés à 60 s chacun.
    """
    py = sys.executable
    tuer_sync = f"P1;commande;{py} -c \"__import__('os').kill(__import__('os').getpid(), 9)\""
    d, etat = fabriquer([
        ("P1", "préparer", "", "agent", "verdict:p/P1.md"),
        ("E", "éprouver", "P1", "agent", "verdict:p/E.md"),
        ("R", "faire relire", "E", "Cowork", "verdict:p/R.md"),
        ("F", "fusionner", "R", "agent", "verdict:p/F.md")],
        actions=[tuer_sync if sabotage == "tuer_synchrone" else
                 f"P1;commande;{py} {{dossier}}/detacher.py {{dossier}}/travailleur.py",
                 f"E;commande;{py} {{dossier}}/epreuve_fictive.py",
                 f"R;commande;{py} {{dossier}}/detacher.py {{dossier}}/relecteur_fictif.py",
                 f"F;commande;{py} -c \"open('p/F.md','w',encoding='utf-8').write('VERDICT : LIVRÉ')\""],
        reveils=["R;relu;travail-x"])
    for nom, texte in ACTEURS_FICTIFS.items():
        ecrire(os.path.join(d, nom), texte)
    clone = depot_de_relecture(d)
    with open(os.path.join(d, "planning.csv"), encoding="utf-8") as f:
        lignes = [x for x in f.read().splitlines() if not x.startswith("adaptateur_d_execution;")]
    lignes += ["adaptateur_d_execution;adaptateur_bout_en_bout.py", f"depot_prive;{clone}",
               f"programmes_reels;{PROGRAMMES}"]
    ecrire(os.path.join(d, "planning.csv"), "\n".join(lignes) + "\n")
    if sabotage and sabotage != "tuer_synchrone":
        ecrire(os.path.join(d, "SABOTAGE_" + sabotage), "")
    passages = []
    for i in range(11):
        t = h(f"{10 + (i * 10) // 60:02d}:{(i * 10) % 60:02d}")
        p = subprocess.run([py, "-I", os.path.join(PROGRAMMES, "EXECUTER_UN_PLANNING.py"), d, f"--etat={etat}",
                            f"--maintenant={t:%Y-%m-%dT%H:%M}"], capture_output=True, text=True, timeout=60)
        passages.append((t, p.returncode, p.stdout + p.stderr))
        if not attendre_les_acteurs(d):
            passages.append((t, 98, "ACTEUR DÉTACHÉ TOUJOURS VIVANT AU-DELÀ DE LA BORNE"))
    return passages, d


def epreuves_de_bout_en_bout():
    """① RÔLE — A-1146 : le plan fictif sain va au bout sans personne ; chaque sabotage fait rougir ou ENQUÊTER.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — — [rend: 0]
    ⑥ TRAITEMENT — huit essais (sain, tuer, tuer_synchrone, rouge, muet, refuse, perime, non_signe), propriétés lues sur les sorties réelles.
    ⑦ UNITÉ — — ⑧ POURQUOI — voir `essai_de_bout_en_bout`. ⑨ CE QUI CLOCHE — voir `essai_de_bout_en_bout`.
    ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — bornée (8 × 11 passages).
    """
    def tout(ps):
        return "\n".join(s for _, _, s in ps)

    def lignes(ps, debut):
        return [x for x in tout(ps).splitlines() if x.startswith(debut)]
    ps, d = essai_de_bout_en_bout()
    faits = all(os.path.exists(os.path.join(d, "p", e + ".md")) for e in ("P1", "E", "R", "F"))
    voir("B1 sain : les quatre étapes faites, par l'exécutant seul (aucune À LANCER PAR, aucun ÉCHEC, codes 0)",
         faits and not lignes(ps, "À LANCER PAR") and not lignes(ps, "ÉCHEC") and all(c == 0 for _, c, _ in ps),
         [(f"{t:%Hh%M}", c) for t, c, _ in ps] + [faits])
    voir("B2 sain : la relecture finie et F lancée au MÊME passage (TERMINÉ R puis LANCÉE F)",
         any("\nTERMINÉ R " in s and "\nLANCÉE F " in s for _, _, s in ps))
    voir("B3 sain : aucune ligne ENQUÊTER", not lignes(ps, "ENQUÊTER"), lignes(ps, "ENQUÊTER"))
    for sab, nom, cond in (
            ("tuer", "B4 étape tuée (travail détaché mort sans rien produire) → ENQUÊTER P1, E jamais lancée",
             lambda ps: any(" P1 " in x for x in lignes(ps, "ENQUÊTER")) and not lignes(ps, "LANCÉE E")),
            ("tuer_synchrone", "B5 étape tuée (commande tuée par SIGKILL) → ÉCHEC P1 et code 4",
             lambda ps: lignes(ps, "ÉCHEC P1") and any(c == 4 for _, c, _ in ps)),
            ("rouge", "B6 épreuve rouge → ÉCHEC E, code 4, R jamais lancée",
             lambda ps: lignes(ps, "ÉCHEC E") and any(c == 4 for _, c, _ in ps) and not lignes(ps, "LANCÉE R")),
            ("muet", "B7 relecteur muet → ENQUÊTER R, F jamais lancée",
             lambda ps: any(" R " in x for x in lignes(ps, "ENQUÊTER")) and not lignes(ps, "LANCÉE F")),
            ("refuse", "B9 relecteur qui REFUSE (RELU NON DÉPLOYABLE) → preuve NON LIVRÉ, réveil, F jamais lancée",
             lambda ps: any("NON LIVRÉ" in x for x in lignes(ps, "TERMINÉ R")) and not lignes(ps, "LANCÉE F")
             and any("preuve_a_verifier R" in s for _, _, s in ps)),
            ("perime", "B10 relecture d'une pointe PÉRIMÉE (code poussé pendant la relecture) → pas TERMINÉ, ENQUÊTER R, F jamais lancée",
             lambda ps: not lignes(ps, "TERMINÉ R") and any(" R " in x for x in lignes(ps, "ENQUÊTER"))
             and not lignes(ps, "LANCÉE F")),
            ("non_signe", "B11 RELU DÉPLOYABLE non signé Cowork → pas TERMINÉ, ENQUÊTER R, F jamais lancée",
             lambda ps: not lignes(ps, "TERMINÉ R") and any(" R " in x for x in lignes(ps, "ENQUÊTER"))
             and not lignes(ps, "LANCÉE F"))):
        ps, d = essai_de_bout_en_bout(sab)
        voir(nom, bool(cond(ps)), lignes(ps, ("ENQUÊTER", "ÉCHEC", "LANCÉE", "TERMINÉ"))[-6:])
        if sab == "muet":
            premier = next((s for _, _, s in ps if "\nENQUÊTER R " in "\n" + s), "")
            voir("B8 relecteur muet : le premier passage ENQUÊTER R réveille celui qui pilote (enqueter R)",
                 "RÉVEILLER CELUI QUI PILOTE : oui" in premier and "enqueter R" in premier,
                 lignes([(0, 0, premier)], "RÉVEILLER"))


def epreuves_de_l_adaptateur():
    """① RÔLE — L'adaptateur CAC 40 : cowork rend « manuel » ; le détecteur relu voit un RELU poussé.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — — [rend: 0]
    ⑥ TRAITEMENT — un dépôt nu fabriqué, un clone, deux poussées de RELU. ⑦ UNITÉ — — ⑧ POURQUOI — A-823.
    ⑨ CE QUI CLOCHE — le détecteur github n'est pas rejoué ici. ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — bornée.
    """
    A = charger("ADAPTATEUR_EXECUTION_CAC40")
    s, t = A.lancer_cowork("relecture", {})
    voir("AD1 cowork : « manuel », jamais « lancee »", s == "manuel", s)
    base = tempfile.mkdtemp(prefix="adapt_")
    nu, clone = os.path.join(base, "nu.git"), os.path.join(base, "clone")
    g0 = ["git", "-c", "user.email=t@t", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false"]
    g = g0 + ["-c", "user.name=t"]
    subprocess.run(g + ["init", "-q", "--bare", nu], check=True)
    subprocess.run(g + ["clone", "-q", nu, clone], check=True, capture_output=True)
    ctx = {"params": {"depot_prive": clone}}

    def code(texte):
        ecrire(os.path.join(clone, "code.py"), texte)
        subprocess.run(g + ["-C", clone, "add", "-A"], check=True)
        subprocess.run(g + ["-C", clone, "commit", "-qm", "code"], check=True)
        subprocess.run(g + ["-C", clone, "push", "-q", "origin", "HEAD:travail-x"], check=True, capture_output=True)
        return subprocess.run(["git", "-C", clone, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()

    def relu(ligne, relue, signe="Cowork", auteur="cowork"):
        # En-tête calqué sur la VRAIE première ligne du RELU de Cowork du 02-12-2026 05h14 (R-732).
        tete = (f"RELU PAR : {signe} · Mer 02-12-2026 05h14 (horloge Europe/Paris) · branche travail-x"
                + (f" · pointe relue {relue} · début" if relue else " · début"))
        ecrire(os.path.join(clone, "echanges/RELU.md"), tete + "\nSERT : A-1057\n\n" + ligne + "\n")
        ga = g0 + ["-c", f"user.name={auteur}"]
        subprocess.run(ga + ["-C", clone, "add", "-A"], check=True)
        subprocess.run(ga + ["-C", clone, "commit", "-qm", "relu"], check=True)
        subprocess.run(ga + ["-C", clone, "push", "-q", "origin", "HEAD:travail-x"], check=True, capture_output=True)
        return A.detecter_relu("travail-x", ctx)

    p1 = code("v = 1\n")
    r1 = relu("## VERDICT : À REPRENDRE", p1)
    r2 = relu("## VERDICT : DÉPLOYABLE", p1)
    voir("AD2 relu : la signature change à la poussée d'un RELU", r1["signature"] != r2["signature"] and r2["signature"])
    voir("AD3 relu : verdict du relecteur porté au détail", "DÉPLOYABLE" in r2["detail"] and r2["verdict"] == "LIVRÉ",
         r2)
    # OUT1-1 : un RELU négatif ne vaut jamais LIVRÉ. Vraies lignes de verdict (R-732) : RELU de Cowork du 02-12-2026
    # 03h52 sur cette branche (a06ec7078) ; RELU « après corrections » (forme relevée dans PLAN_R505/preuves).
    cas = (("## VERDICT : NON DÉPLOYABLE EN L'ÉTAT — une seule question (OUT1-1) ; tout le reste est vert et la preuve "
            "A-1146 est réelle", "NON LIVRÉ"),
           ("## VERDICT : DÉPLOYABLE APRÈS CORRECTIONS — pas DÉPLOYABLE en l'état", "NON LIVRÉ"),
           ("## VERDICT : À REPRENDRE", "NON LIVRÉ"),
           ("## VERDICT : **DÉPLOYABLE**", "LIVRÉ"))
    for n, (ligne, attendu) in enumerate(cas, start=4):
        r = relu(ligne, p1)
        voir(f"AD{n} relu « {ligne[13:50]}… » → {attendu}", r["verdict"] == attendu, r)
    # OUT1-4 (RELU de Cowork du 02-12-2026 05h14) : un RELU « DÉPLOYABLE » ne compte que signé Cowork, par un commit
    # de Cowork, sur le code ACTUEL de la branche. Sinon : ni LIVRÉ ni fin (signature vide), la raison au détail.
    for n, (quoi, f) in enumerate((
            ("non signé (RELU PAR : Claude)", lambda: relu("## VERDICT : DÉPLOYABLE", p1, signe="Claude")),
            ("commit d'un autre que cowork", lambda: relu("## VERDICT : DÉPLOYABLE", p1, auteur="Claude")),
            ("sans pointe relue", lambda: relu("## VERDICT : DÉPLOYABLE", "")),
            ("pointe hors de l'histoire", lambda: relu("## VERDICT : DÉPLOYABLE", "0123456789abcdef0123456789abcdef01234567")),
            ("code changé après la pointe relue", lambda: (code("v = 2\n"), relu("## VERDICT : DÉPLOYABLE", p1))[1])),
            start=8):
        r = f()
        voir(f"AD{n} relu DÉPLOYABLE {quoi} → ne compte pas", r["verdict"] == "" and r["signature"] == ""
             and "NON COMPTÉ" in r["detail"], r)
    p2 = subprocess.run(["git", "-C", clone, "rev-parse", "HEAD~1"], capture_output=True, text=True).stdout.strip()
    r = relu("## VERDICT : DÉPLOYABLE", p2)
    voir("AD13 relu DÉPLOYABLE sur la pointe du code actuel (RELU poussés depuis : echanges/ seul) → LIVRÉ",
         r["verdict"] == "LIVRÉ" and r["signature"], r)
    shutil.rmtree(base, ignore_errors=True)


# Vraie RESULTAT.json d'une épreuve longue (R-732) : origin/epreuves-longues/46904724199/ContratNuit, relevée le
# 02-12-2026 vers 15h55 (passage de la réunion A-1147 sur travail-r505-REUNION 4fa6e45a9) ; seule la pointe est
# remplacée par celle du dépôt fabriqué.
RESULTAT_REEL = {"code_epreuve": "ContratNuit", "delai_secondes": 19139,
                 "pointe_jouee": "4fa6e45a97a4ded6a86a2e962295f9dccaee5476",
                 "chemin": "tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py", "arguments": ["{copie}"],
                 "debut": "2026-12-02 15:39:07", "fin": "2026-12-02 15:47:02", "duree_secondes": 475,
                 "code_de_sortie": 0}
# Vraie ligne de réveil (R-732) : celle que l'exécutant écrit, forme relevée dans preuves/OUT1_LIVRE.md (B8).
REVEIL_REEL = "RÉVEILLER CELUI QUI PILOTE : oui — enqueter R"


def epreuves_d_out2(P, X):
    """① RÔLE — Les trois défauts du lot ACTIONS (02-12-2026 15h43) réparés par OUT2, et la fin ABSOLUE d'une étape
      suivie : (G) le détecteur github lit les résultats du MÊME CODE, pas de la seule tête de branche ; (R) REVEIL.txt
      ne perd jamais un « oui » non lu ; (Q) une étape sans action dit QUI la lance (QUI_LANCE) ; (S) suivre_github
      ne renvoie rien ; (F) une réponse « fini » termine l'étape sans signature de départ.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — modules. ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — — [rend: 0]
    ⑥ TRAITEMENT — dépôt nu fabriqué avec branches de résultats ; plannings factices. ⑦ UNITÉ — heures de Paris.
    ⑧ POURQUOI — décision de Jean-Luc du 02-12-2026 15h49 (« 1 ») : OUT1 autonome sur le VRAI plan.
    ⑨ CE QUI CLOCHE — le fetch d'un vrai dépôt distant n'est pas rejoué (dépôt nu local). ⑩ EFFET — dossiers
    temporaires. ⑪ TERMINAISON — bornée.
    """
    # (R) REVEIL.txt
    rv = os.path.join(tempfile.mkdtemp(prefix="reveil_"), "REVEIL.txt")
    non = "RÉVEILLER CELUI QUI PILOTE : non — rien de neuf qui demande quelqu'un"
    X.ecrire_le_reveil(rv, REVEIL_REEL)
    q = X.ecrire_le_reveil(rv, non)
    voir("R1 un « non » n'efface pas un « oui » non lu", q == "gardé" and REVEIL_REEL in open(rv).read(), open(rv).read())
    X.ecrire_le_reveil(rv, "RÉVEILLER CELUI QUI PILOTE : oui — terminee E")
    lu = open(rv).read()
    voir("R2 deux « oui » non lus : les deux gardés", REVEIL_REEL in lu and "terminee E" in lu, lu)
    os.remove(rv)
    X.ecrire_le_reveil(rv, non)
    voir("R3 après lecture (fichier effacé) : le « non » s'écrit", open(rv).read().strip() == non, open(rv).read())
    # (R4) de bout en bout : un passage qui réveille, puis un passage sans rien de neuf
    py = sys.executable
    d, etat = fabriquer([("C", "goûter", "", "Jean-Luc", "verdict:p/C.md")])
    X.passage_d_execution(d, h("09:00"), {}, etat)
    X.passage_d_execution(d, h("09:10"), {}, etat)
    voir("R4 passage suivant sans rien de neuf : le réveil de 09h00 reste dans REVEIL.txt",
         open(os.path.join(etat, "REVEIL.txt")).read().startswith("RÉVEILLER CELUI QUI PILOTE : oui"),
         open(os.path.join(etat, "REVEIL.txt")).read())
    # (Q) QUI_LANCE
    d, etat = fabriquer([("M", "moulinette", "", "GitHub", "verdict:p/M.md")])
    with open(os.path.join(d, "adaptateur_factice.py"), "a", encoding="utf-8") as f:
        f.write('QUI_LANCE = {"GitHub": "le Chat"}\n')
    r = X.passage_d_execution(d, h("09:00"), {}, etat)
    voir("Q1 étape GitHub sans action : « À LANCER PAR le Chat », jamais « par GitHub »",
         any(l.startswith("À LANCER PAR le Chat M") for l in r["lignes"])
         and not any(l.startswith("À LANCER PAR GitHub") for l in r["lignes"]), [l for l in r["lignes"] if " M" in l])
    # (F) fin absolue
    d, etat = fabriquer([("S", "suivre", "", "GitHub", "verdict:p/S.md"), ("T", "servir", "S", "agent", "verdict:p/T.md")],
                        actions=[f"S;commande;{py} -c pass"], reveils=["S;absolu;signal"])
    with open(os.path.join(d, "adaptateur_factice.py"), "a", encoding="utf-8") as f:
        f.write("def detecter_absolu(argument, ctx):\n    return {'signature': 'x', 'verdict': 'LIVRÉ', 'fini': True, "
                "'detail': 'fini avant le premier passage'}\nDETECTEURS['absolu'] = detecter_absolu\n")
    X.passage_d_execution(d, h("09:00"), {}, etat)
    r = X.passage_d_execution(d, h("09:10"), {}, etat)
    voir("F1 étape suivie déjà finie au lancement : TERMINÉ au passage suivant, preuve LIVRÉ, la suite part",
         any(l.startswith("TERMINÉ S") for l in r["lignes"]) and os.path.exists(os.path.join(d, "p/S.md"))
         and open(os.path.join(d, "p/S.md")).readline().strip() == "VERDICT : LIVRÉ"
         and any(l.startswith("À LANCER PAR agent T") for l in r["lignes"]), r["lignes"])
    # (M) une étape lancée dont la fin est guettée est vue DÉMARRÉE par le pilote (marque), jamais À VÉRIFIER
    d, etat = fabriquer([("W", "attendre", "", "GitHub", "verdict:p/W.md")],
                        actions=[f"W;commande;{py} -c pass"], reveils=["W;fichier;signal_W"])
    r0 = X.passage_d_execution(d, h("09:00"), {}, etat)
    r1 = X.passage_d_execution(d, h("10:00"), {}, etat)
    voir("M1 lancée et guettée : marque posée, jamais « NON CONFIRMÉE » ni À VÉRIFIER au délai de confirmation",
         os.path.exists(os.path.join(d, "p/W.md.en_cours")) and "W" not in r1["pilote"]["a_verifier"]
         and not any("NON CONFIRMÉE W" in l for l in r1["lignes"]), [l for l in r1["lignes"] if " W" in l])
    ecrire(os.path.join(d, "signal_W"), "servi")
    r2 = X.passage_d_execution(d, h("10:10"), {}, etat)
    voir("M2 la marque n'empêche pas la fin : TERMINÉ, preuve LIVRÉ", any(l.startswith("TERMINÉ W") for l in r2["lignes"])
         and open(os.path.join(d, "p/W.md")).readline().strip() == "VERDICT : LIVRÉ", r2["lignes"])
    # (L) OUT2-1 (RELU Cowork du 02-12-2026, 17h05, BLOQUANT ; réparé à la réunion 2) : une étape guettée dont la fin ne
    # vient JAMAIS doit redevenir libérable. Passée son échéance (départ + durée de l'étape, 1 h ici), l'exécutant ne
    # repose plus la marque « .en_cours » et retire celle qu'il a posée ; le pilote la signale alors À VÉRIFIER, et
    # --liberer est accepté (comme sur OUT1, b19cb5f8). Le scénario est celui du RELU : W guettée par un fichier jamais écrit.
    d, etat = fabriquer([("W", "attendre", "", "GitHub", "verdict:p/W.md")],
                        actions=[f"W;commande;{py} -c pass"], reveils=["W;fichier;signal_W"])
    X.passage_d_execution(d, h("09:00"), {}, etat)
    m_avant = os.path.exists(os.path.join(d, "p/W.md.en_cours"))
    X.passage_d_execution(d, h("10:30"), {}, etat)
    r = X.passage_d_execution(d, h("10:40"), {}, etat)
    voir("L1 échéance passée : la marque de l'exécutant est retirée et n'est plus reposée",
         m_avant and not os.path.exists(os.path.join(d, "p/W.md.en_cours")), [l for l in r["lignes"] if " W" in l])
    try:
        r = X.passage_d_execution(d, h("12:40"), {}, etat, liberer=["W"])
        accepte = any(l.startswith("LANCÉE W") for l in r["lignes"])
        detail = [l for l in r["lignes"] if " W" in l]
    except Exception as x:   # Arret du pilote : « n'a pas été signalé À VÉRIFIER »
        accepte, detail = False, f"{type(x).__name__} : {x}"[:300]
    voir("L2 étape guettée jamais finie : --liberer=W accepté après l'échéance, W relancée", accepte, detail)
    r = X.passage_d_execution(d, h("12:50"), {}, etat)
    voir("L3 après la libération, le nouveau lancement est de nouveau marqué (l'ancien ne repose rien)",
         os.path.exists(os.path.join(d, "p/W.md.en_cours")), [l for l in r["lignes"] if " W" in l])
    with open(os.path.join(d, "p/W.md.en_cours"), "a", encoding="utf-8") as f:
        f.write("témoin L4\n")   # une marque retirée puis reposée perdrait cette ligne
    X.passage_d_execution(d, h("13:00"), {}, etat)
    mq = os.path.join(d, "p/W.md.en_cours")
    voir("L4 l'ancien lancement, échu, ne retire pas la marque du nouveau (jamais retirée ni reposée)",
         os.path.exists(mq) and "témoin L4" in open(mq, encoding="utf-8").read())
    # (G) détecteur github et (S) suivre_github sur un dépôt fabriqué
    A, E = charger("ADAPTATEUR_EXECUTION_CAC40"), charger("ETAT_DES_TRAVAUX")
    base = tempfile.mkdtemp(prefix="gh_")
    nu, clone = os.path.join(base, "nu.git"), os.path.join(base, "clone")
    g = ["git", "-c", "user.email=t@t", "-c", "user.name=t", "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false"]
    run = lambda *a: subprocess.run(g + ["-C", clone] + list(a), check=True, capture_output=True, text=True).stdout.strip()
    subprocess.run(g + ["init", "-q", "--bare", nu], check=True)
    subprocess.run(g + ["clone", "-q", nu, clone], check=True, capture_output=True)
    ctx = {"params": {"depot_prive": clone}}

    def commit(chemin, texte, branche, date="2026-12-02T15:00:00+01:00"):
        ecrire(os.path.join(clone, chemin), texte)
        run("add", "-A")
        subprocess.run(g + ["-C", clone, "commit", "-qm", chemin], check=True, capture_output=True,
                       env=dict(os.environ, GIT_COMMITTER_DATE=date, GIT_AUTHOR_DATE=date))
        run("push", "-q", "origin", f"HEAD:{branche}")
        return run("rev-parse", "HEAD")

    commit("socle.py", "s = 0\n", "main")
    run("checkout", "-q", "-b", "travail-x")
    p1 = commit("code.py", "v = 1\n", "travail-x")

    def resultat(passage, code, pointe, sortie, date):
        run("checkout", "-q", "--orphan", f"r{passage}{code}")
        run("rm", "-rqf", "--ignore-unmatch", ".")
        r = dict(RESULTAT_REEL, code_epreuve=code, pointe_jouee=pointe, code_de_sortie=sortie)
        commit(f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json", json.dumps(r), f"epreuves-longues/{passage}/{code}", date)
        run("checkout", "-q", "travail-x")

    arg = "travail-x|ContratNuit,Pilotage"
    s0 = A.detecter_github(arg, ctx)
    resultat("100", "ContratNuit", p1, 0, "2026-12-02T15:40:00+01:00")
    s1 = A.detecter_github(arg, ctx)
    voir("G1 incomplet : signature FIXE, un résultat partiel ne la change pas", s0["signature"] == s1["signature"] == "incomplet"
         and s1["verdict"] == "", (s0, s1))
    commit("echanges/RELU.md", "RELU PAR : Cowork · pointe relue " + p1[:9] + "\n## VERDICT : DÉPLOYABLE\n", "travail-x")
    s2 = A.detecter_github(arg, ctx)
    voir("G2 RELU poussé (tête déplacée, echanges/ seul) : signature inchangée", s2["signature"] == "incomplet", s2)
    resultat("100", "Pilotage", p1, 0, "2026-12-02T15:45:00+01:00")
    s3 = A.detecter_github(arg, ctx)
    voir("G3 résultats joués sur la pointe RELUE, tête = RELU : complet, LIVRÉ (défaut 1 du lot ACTIONS)",
         s3["verdict"] == "LIVRÉ" and s3["signature"] != "incomplet" and s3["fini"] is False, s3)
    s4 = A.detecter_github(arg + "|apres=2026-12-02T15:42", ctx)
    voir("G4 apres=15h42 : le résultat de 15h40 écarté (envoi plus ancien) → incomplet", s4["signature"] == "incomplet"
         and "ContratNuit" in s4["detail"], s4)
    s5 = A.detecter_github(arg + "|apres=2026-12-02T15:30", ctx)
    voir("G5 apres=15h30, tout revenu : fini, LIVRÉ", s5["fini"] is True and s5["verdict"] == "LIVRÉ", s5)
    resultat("101", "Pilotage", p1, 1, "2026-12-02T15:50:00+01:00")
    s6 = A.detecter_github("travail-x|ContratNuit,Pilotage,Bloc5A|apres=2026-12-02T15:30", ctx)
    voir("G6 un code ROUGE revenu après l'envoi, un autre attendu : fini, NON LIVRÉ sans attendre", s6["fini"] is True
         and s6["verdict"] == "NON LIVRÉ" and "Bloc5A" in s6["detail"], s6)
    commit("code.py", "v = 2\n", "travail-x")
    s7 = A.detecter_github(arg, ctx)
    voir("G7 code changé après les épreuves : leurs résultats ne comptent plus → incomplet", s7["signature"] == "incomplet", s7)
    st, tx = A.suivre_github(arg, ctx)
    voir("S1 suivre sans « apres= » : ÉCHEC (un ancien résultat ferait foi)", st == "echec", (st, tx))
    st, tx = A.suivre_github("travail-absente|Pilotage|apres=2026-12-02T15:30", ctx)
    voir("S2 suivre une branche absente : ÉCHEC", st == "echec", (st, tx))
    st, tx = A.suivre_github(arg + "|apres=2026-12-02T15:30", ctx)
    voir("S3 suivre : « lancee » et RIEN N'EST ENVOYÉ", st == "lancee" and "RIEN N'EST ENVOYÉ" in tx, (st, tx))
    shutil.rmtree(base, ignore_errors=True)


MUTATIONS = [
    ("EXECUTER_UN_PLANNING", "    if lancement is not None and maintenant is not None and echeance_du_lancement_passee(",
     "    if False and echeance_du_lancement_passee(", "RÉUNION 2 L : marque reposée au-delà de l'échéance (OUT2-1)"),
    ("EXECUTER_UN_PLANNING", 'if v["statut"] == "lancee" and str(v.get("heure_du_pilote", "")) == dernier.get(e):',
     'if v["statut"] == "lancee":', "RÉUNION 2 L : un ancien lancement échu touche la marque du nouveau (OUT2-1)"),
    ("PILOTER_UN_PLANNING", "            if age > prevue:",
     "            if age > prevue * 10:",
     "RÉUNION 2 L : échéance comptée dix fois trop tard DANS LA RÈGLE DU PILOTE — l'exécutant l'appelle (OUT2-1, R-708 tour 2)"),
    ("EXECUTER_UN_PLANNING", '{e: {"heure": depart, "ressource": l.get("ressource"), "demarre": True}}',
     '{e: {"heure": maintenant, "ressource": l.get("ressource"), "demarre": True}}',
     "RÉUNION 2 L : lancement présenté au pilote avec l'heure du passage (jamais échu)"),
    ("ADAPTATEUR_EXECUTION_CAC40", 'res = {c: r for c, r in faits["resultats"].items() if seuil is None or r["heure"] >= seuil}',
     'res = {c: r for c, r in par_pointe.get(faits["pointe"], {}).items() if seuil is None or r["heure"] >= seuil}',
     "OUT2 G : résultats de la seule tête de branche (défaut 1)"),
    ("ADAPTATEUR_EXECUTION_CAC40", '        return {"signature": "incomplet", "verdict": "", "fini": False,',
     '        return {"signature": "incomplet " + faits["pointe"], "verdict": "", "fini": False,',
     "OUT2 G : signature d'attente liée à la tête"),
    ("ADAPTATEUR_EXECUTION_CAC40", 'if seuil is None or r["heure"] >= seuil}', 'if True}', "OUT2 G : « apres » ignoré"),
    ("ADAPTATEUR_EXECUTION_CAC40", '    if manque and rouges and apres is not None:', '    if False:', "OUT2 G : rouge attendu jusqu'au bout"),
    ("ADAPTATEUR_EXECUTION_CAC40", '    if apres is None:\n        return "echec"', '    if False:\n        return "echec"',
     "OUT2 S : suivre sans heure d'envoi"),
    ("EXECUTER_UN_PLANNING", '        fini = r.get("fini") is True', '        fini = False', "OUT2 F : fin absolue ignorée"),
    ("EXECUTER_UN_PLANNING", '        if non_lus:\n            return "gardé"', '        if False:\n            return "gardé"',
     "OUT2 R : un « non » efface un réveil non lu (défaut 2)"),
    ("EXECUTER_UN_PLANNING", '    ecrire_durablement(chemin, "\\n".join(non_lus + [reveil]) + "\\n")',
     '    ecrire_durablement(chemin, reveil + "\\n")', "OUT2 R : un « oui » écrase un « oui » non lu"),
    ("EXECUTER_UN_PLANNING", '    if not c or os.path.exists(c):\n        return ""',
     '    if True:\n        return ""', "OUT2 M : étape suivie jamais marquée en cours"),
    ("EXECUTER_UN_PLANNING", '        qui = fonctions.get("qui_lance", {}).get(executant, executant)', '        qui = executant',
     "OUT2 Q : À LANCER PAR GitHub (défaut 4)"),
    ("PILOTER_UN_PLANNING", "    if mot == VERDICT_FAIT:\n        return VERDICT_FAIT, valeur",
     "    if True:\n        return VERDICT_FAIT, valeur", "verdict toujours LIVRÉ"),
    ("PILOTER_UN_PLANNING", 'or (prefixe == "fichier:" and mot == "SANS VERDICT")', 'or mot == "SANS VERDICT"',
     "verdict: sans verdict compté fait"),
    ("EXECUTER_UN_PLANNING", '    if r.returncode != 0:\n        return "echec"',
     '    if False:\n        return "echec"', "code non nul pris pour lancée"),
    ("EXECUTER_UN_PLANNING", '            if connu["statut"] == "en_lancement":', '            if False:',
     "coupure prise pour connue sans INCERTAIN"),
    ("EXECUTER_UN_PLANNING", "                faits.append((e, \"incertain\"))\n            continue",
     "                faits.append((e, \"incertain\"))\n            continue\n", "témoin neutre (ne doit pas compter)"),
    ("EXECUTER_UN_PLANNING", '        ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\\n")   # AVANT d\'agir',
     "        pass", "inscription avant d'agir retirée"),
    ("EXECUTER_UN_PLANNING", "        if connu is not None:", "        if connu is not None and False:",
     "clé connue relancée"),
    ("EXECUTER_UN_PLANNING", "        if e not in actions:", "        if e not in actions and False:",
     "étape sans action lancée"),
    ("EXECUTER_UN_PLANNING", '        if not fini and r["signature"] == v["signature_de_depart"]:\n            continue',
     '        if False:\n            continue', "fin sans comparer à la signature de départ"),
    ("EXECUTER_UN_PLANNING", "        if v[\"heure\"] < depuis:", "        if False:", "antérieure lancée"),
    ("EXECUTER_UN_PLANNING", "    neuves = [c for c in candidates if c not in deja]", "    neuves = candidates",
     "réveil redit"),
    ("EXECUTER_UN_PLANNING", "    finies, impossible = detecter_les_fins(memoire, reveils, fonctions, planning, racine, dossier, maintenant, "
     "L_exec)\n", "    finies, impossible = [], False\n", "détecteurs jamais appelés"),
    ("EXECUTER_UN_PLANNING", "    for e, v in sorted(lancements_du_pilote(r, dossier_etat, maintenant).items()):",
     "    for e, v in sorted(r[\"vivants\"].items()):", "lancements de CE passage ignorés (défaut du 29-11-2026)"),
    ("EXECUTER_UN_PLANNING", '    candidates += [f"enqueter {e}" for e in r["enqueter"]]', "    pass",
     "ENQUÊTER ne réveille pas"),
    ("EXECUTER_UN_PLANNING", "x.startswith(MARQUEUR_DE_DECISION)]", "MARQUEUR_DE_DECISION in x]",
     "décision citée en retrait prise pour une décision"),
    ("EXECUTER_UN_PLANNING", '    decisions = decisions_pour_jean_luc(planning, racine)', '    decisions = []',
     "décisions jamais relevées"),
    ("PILOTER_UN_PLANNING", 'codecs.getincrementaldecoder("utf-8")().decode(brut, final=False)', 'brut.decode("utf-8")',
     "caractère coupé par la borne rendu ILLISIBLE"),
    ("ADAPTATEUR_EXECUTION_CAC40", '    if not E.meme_code(depot, relue, pointe):', '    if False:',
     "RELU d'une pointe dont le code a changé compté (OUT1-4)"),
    ("ADAPTATEUR_EXECUTION_CAC40", '    if not I.MOTIF_RELU_PAR_COWORK.search(relu):', '    if False:',
     "RELU non signé Cowork compté (OUT1-4)"),
    ("ADAPTATEUR_EXECUTION_CAC40", '    pourquoi = ne_compte_pas(E, I, depot, ref, sig, relu)', '    pourquoi = ""',
     "validité du RELU jamais vérifiée (OUT1-4)"),
    ("ADAPTATEUR_EXECUTION_CAC40", 'favorable = E.est_deployable(v) or v.strip("* ").upper() == "LIVRÉ"',
     "favorable = True", "RELU négatif rendu LIVRÉ (OUT1-1)"),
    ("PILOTER_UN_PLANNING", "    L[1:1] = [t for _, t in enqueter]", "    pass", "ENQUÊTER jamais affiché"),
    ("PILOTER_UN_PLANNING", 'r"^[#*\\s]*VERDICT\\s*:[*\\s]*(.*?)[*\\s]*$"', 'r"^[#*\\s]*VERDICT\\s*:\\s*(.*?)[*\\s]*$"',
     "astérisques après le deux-points gardés (V3)"),
]


def lancer_les_mutations():
    """① RÔLE — Chaque mutation doit faire rougir la suite. ② CONTEXTE D'APPEL — `main` avec --mutations.
    ③ ENTRÉE — MUTATIONS. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : 0, 1 (une survit), 2 (texte absent).
    [rend: 1] ⑥ TRAITEMENT — copie des programmes, remplacement, sous-processus borné ; la mutation « témoin neutre »
    doit SURVIVRE (elle ne change rien : preuve que le lanceur ne tue pas tout). ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — — ⑩ EFFET — dossiers temporaires. ⑪ TERMINAISON — 300 s par mutation
    (dépassement → 2, jamais « TUÉE »).
    """
    pire = 0
    for fichier, avant, apres, nom in MUTATIONS:
        copie = tempfile.mkdtemp(prefix="mut_")
        # Tout le dossier des programmes : l'adaptateur charge INSTALLER, qui charge LIVRER (OUT1-4, 02-12-2026) ;
        # une liste de noms se périme dès qu'un programme en importe un autre.
        for f in [x for x in os.listdir(PROGRAMMES) if x.endswith('.py')]:
            shutil.copy(os.path.join(PROGRAMMES, f), copie)
        c = os.path.join(copie, fichier + ".py")
        texte = open(c, encoding="utf-8").read()
        if texte.count(avant) != 1:
            print(f"TEXTE ABSENT [{fichier}] {nom}")
            pire = 2
            continue
        open(c, "w", encoding="utf-8").write(texte.replace(avant, apres))
        try:
            code = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), f"--programmes={copie}"],
                                  capture_output=True, timeout=300).returncode
        except subprocess.TimeoutExpired:
            # R-734 : une mutation qui n'a pas pu tourner jusqu'au bout n'est ni tuée ni survivante (avant le
            # 02-12-2026, le dépassement comptait « TUÉE » : un faux vert).
            print(f"DÉPASSEMENT DE 300 s [{fichier}] {nom} — mutation non jugée")
            pire = 2
            shutil.rmtree(copie, ignore_errors=True)
            continue
        neutre = nom.startswith("témoin neutre")
        tuee = code != 0
        ok = (not tuee) if neutre else tuee
        print(f"{'TUÉE   ' if tuee else 'SURVIT '}  [{fichier}] {nom}{'' if ok else '   <<< ATTENDU AUTREMENT'}")
        if not ok:
            pire = max(pire, 1)
        shutil.rmtree(copie, ignore_errors=True)
    return pire


def main():
    """① RÔLE — Lancer les épreuves, puis les mutations si demandé. ② CONTEXTE D'APPEL — ligne de commande.
    ③ ENTRÉE — options. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — —
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — affiche. ⑪ TERMINAISON — revient.
    """
    P, X = charger("PILOTER_UN_PLANNING"), charger("EXECUTER_UN_PLANNING")
    for section in (lambda: epreuves_du_verdict(P, X), lambda: epreuves_de_l_executant(P, X),
                    epreuves_de_l_adaptateur, epreuves_de_bout_en_bout, lambda: epreuves_d_out2(P, X)):
        try:   # une section qui lève n'empêche pas les suivantes de jouer (mesure du 29-11-2026 : 16 muettes)
            section()
        except Exception as e:
            voir("exception imprévue", False, f"{type(e).__name__} {e}")
    print(f"BILAN : {len(ECHECS)} échec(s)")
    code = 1 if ECHECS else 0
    if "--mutations" in sys.argv and not ECHECS:
        code = lancer_les_mutations()
    return code


if __name__ == "__main__":
    sys.exit(main())
