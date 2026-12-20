#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_MESSAGE_D_AVANCEMENT_Sam_19-12-2026.py — Sam 19-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. « Ces épreuves jouent le MESSAGE D'AVANCEMENT de programmes/ADAPTATEUR_PILOTAGE_CAC40.py (A-1555)
sur un dépôt FABRIQUÉ, un faux lecteur d'API GitHub et un faux contrôleur : pour chaque section, un cas VERT, un cas
ROUGE, et un SABOTAGE (la vérification retirée) qui doit faire échouer l'épreuve — preuve qu'elle mord. »

① RÔLE — Éprouver : épreuves dites une à une sans regrouper deux états (cas réel du 19-12-2026 : 2 en cours, 1 en
  attente) ; verdict du RELU et « même code » ; restes du contrôle d'avant installation (vraie ligne C2 du 19-12-2026,
  R-732) ; incohérence code/lignes ; lecture impossible → code 4 ; ligne NON LISIBLE ; ligne de commande (code 2).
② CONTEXTE D'APPEL — À la main : python3 -B tests/EPREUVES_DU_MESSAGE_D_AVANCEMENT_Sam_19-12-2026.py
③ ENTRÉE — —
④ CONDITIONS D'ENTRÉE — git ; programmes/ et tests/outils/ à côté.
⑤ SORTIE — Une ligne « OK|ÉCHEC <nom> » par épreuve, puis « BILAN : n OK, m ÉCHEC ». UNE valeur : le code, 0 si
  tout est OK, 1 sinon.
⑥ TRAITEMENT — `monde` fabrique un distant nu (main, travail-x avec un RELU) et un clone ; `charger` charge
  l'adaptateur et l'outil du passage, tels quels ou SABOTÉS par remplacement de texte ; chaque épreuve appelle
  `lire_l_avancement` avec `passage` imposé, un faux `lecteur` et un faux `controleur` (gh n'est pas appelé).
⑦ UNITÉ — —
⑧ POURQUOI — R-731 ; décision de Jean-Luc du 19-12-2026 à 14h32 (A-1555).
⑨ CE QUI CLOCHE — Le faux lecteur rend la forme de l'API relevée le 19-12-2026 (runs/<n> et runs/<n>/jobs), pas
  éprouvée ici contre GitHub ; la recherche automatique des passages (gh run list --branch) n'est pas éprouvée ici,
  seulement sur les vraies données le 19-12-2026 à 14h37.
⑩ EFFET — Écrit puis efface des dossiers temporaires sous /tmp.
⑪ TERMINAISON — git borné par ETAT_DES_TRAVAUX.DELAI_S ; revient toujours.
"""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import types

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADAPT = os.path.join(RACINE, "programmes", "ADAPTATEUR_PILOTAGE_CAC40.py")
OUTIL = os.path.join(RACINE, "tests", "outils", "DIRE_L_ETAT_D_UN_PASSAGE.py")
sys.path.insert(0, os.path.join(RACINE, "programmes"))
BILAN = {"OK": 0, "ÉCHEC": 0}
VRAIE_C2 = ("C2 ROUGE — TestDArrivee : aucune série sur la pointe exacte b8114d82a ; RepetitionGenerale : aucune série "
            "sur la pointe exacte b8114d82a")  # sortie réelle du 19-12-2026 à 14h34 (R-732)
PASSAGE_REEL = {"status": "pending", "conclusion": None}  # passage 50483213705, 19-12-2026 à 14h34
JOBS_REELS = [{"name": "preparer", "status": "completed", "conclusion": "success"},
              {"name": "jouer TestDArrivee", "status": "in_progress", "conclusion": None},
              {"name": "jouer PorteEntree", "status": "in_progress", "conclusion": None},
              {"name": "jouer LivrerSabotsT11", "status": "pending", "conclusion": None}]


def g(dossier, *a):
    """① RÔLE — git dans un dossier. ② CONTEXTE D'APPEL — `monde`. ③ ENTRÉE — dossier, arguments. ④ CONDITIONS
    D'ENTRÉE — git. ⑤ SORTIE — UNE valeur : la sortie. [rend: 1] ⑥ TRAITEMENT — subprocess. ⑦ UNITÉ — —.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lance git. ⑪ TERMINAISON — 60 s au plus. [sort: non]"""
    return subprocess.run(["git", "-C", dossier] + list(a), capture_output=True, text=True, check=True,
                          timeout=60).stdout.strip()


def monde(code_change):
    """① RÔLE — Fabriquer un distant et un clone : main, puis travail-x avec un programme, puis un RELU qui cite la
    pointe relue, puis (si `code_change`) un programme modifié APRÈS le RELU. ② CONTEXTE D'APPEL — épreuves.
    ③ ENTRÉE — `code_change` booléen. ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — UNE valeur : (dossier racine, clone).
    [rend: 1] ⑥ TRAITEMENT — init, commits, push. ⑦ UNITÉ — —. ⑧ POURQUOI — le RELU est TOUJOURS commité après la
    pointe qu'il relit (payé le 19-12-2026 à 14h38). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous /tmp.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    d = tempfile.mkdtemp(prefix="epreuve_avancement_")
    nu, c = os.path.join(d, "nu.git"), os.path.join(d, "clone")
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", nu], check=True)
    subprocess.run(["git", "clone", "-q", nu, c], check=True, capture_output=True)
    for k, v in (("user.email", "e@e"), ("user.name", "e")):
        g(c, "config", k, v)
    os.makedirs(os.path.join(c, "programmes")); os.makedirs(os.path.join(c, "echanges"))
    open(os.path.join(c, "programmes", "P.py"), "w").write("x = 1\n")
    g(c, "add", "-A"); g(c, "commit", "-qm", "base"); g(c, "push", "-q", "origin", "main")
    g(c, "checkout", "-qb", "travail-x")
    open(os.path.join(c, "programmes", "P.py"), "w").write("x = 2\n")
    g(c, "add", "-A"); g(c, "commit", "-qm", "code")
    relue = g(c, "rev-parse", "HEAD")
    open(os.path.join(c, "echanges", "RELU.md"), "w").write("# RELU\npointe relue %s\n\n## VERDICT : DÉPLOYABLE\n" % relue[:9])
    g(c, "add", "-A"); g(c, "commit", "-qm", "relu")
    if code_change:
        open(os.path.join(c, "programmes", "P.py"), "w").write("x = 3\n")
        g(c, "add", "-A"); g(c, "commit", "-qm", "code après relu")
    g(c, "push", "-q", "origin", "travail-x")
    return d, c


def charger(chemin, nom, remplacements=()):
    """① RÔLE — Charger un module tel quel ou SABOTÉ. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — chemin, nom,
    (ancien, nouveau). ④ CONDITIONS D'ENTRÉE — chaque ancien figure UNE fois (assert : un sabotage qui ne s'applique
    pas serait une décoration). ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT — exec du texte modifié.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun à l'import. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    src = open(chemin, encoding="utf-8").read()
    for a, n in remplacements:
        assert src.count(a) == 1, "sabotage introuvable ou ambigu : " + a[:60]
        src = src.replace(a, n)
    m = types.ModuleType(nom)
    m.__file__ = chemin
    exec(compile(src, chemin, "exec"), m.__dict__)
    return m


def lecteur(passage=PASSAGE_REEL, jobs=JOBS_REELS, panne=False):
    """① RÔLE — Faux lecteur d'API. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — réponses. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la fonction chemin → JSON. [rend: 1] ⑥ TRAITEMENT — selon le suffixe. ⑦ UNITÉ — —.
    ⑧ POURQUOI — pas de réseau dans une épreuve. ⑨ CE QUI CLOCHE — en-tête ⑨. ⑩ EFFET — —.
    ⑪ TERMINAISON — immédiate. [sort: non]"""
    def lire(chemin):
        if panne:
            raise RuntimeError("HTTP 401 (faux)")
        return {"jobs": jobs} if "/jobs" in chemin else passage
    return lire


def jouer(adapt, outil_mod, code_change=False, ctl=(3, VRAIE_C2 + "\nC3 VERT — x\nVERDICT : NE PAS INSTALLER"),
          panne=False):
    """① RÔLE — Un passage du message sur un monde neuf. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — modules,
    options. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : (code, texte). [rend: 1] ⑥ TRAITEMENT — monde,
    outil injecté, `lire_l_avancement`. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — /tmp, effacé.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    d, c = monde(code_change)
    try:
        adapt.charger_l_outil_du_passage = lambda chemin=None: outil_mod
        return adapt.lire_l_avancement(c, "travail-x", passage="1", lecteur=lecteur(panne=panne),
                                       controleur=lambda b: ctl)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def verifier(nom, condition, detail=""):
    """① RÔLE — Compter une épreuve. ② CONTEXTE D'APPEL — épreuves. ③ ENTRÉE — nom, booléen, détail.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — —. ⑥ TRAITEMENT — imprime, compte. ⑦ UNITÉ — —. ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — imprime. ⑪ TERMINAISON — immédiate. [sort: non]"""
    etat = "OK" if condition else "ÉCHEC"
    BILAN[etat] += 1
    print("%s %s%s" % (etat, nom, "" if condition else " — " + detail[:300]))


def epreuves_etats_un_a_un(A, O):
    """État des épreuves sans regrouper : vert (2 en cours + 1 en attente, jamais « 3 en cours ») ; sabotage : la
    table traduit « pending » en « en cours ». Format des onze éléments : voir l'en-tête du fichier. [rend: 0]"""
    code, t = jouer(A, O)
    verifier("V1 vert : 2 en cours et 1 en attente, dits séparément",
             code == 0 and "2 en cours" in t and "1 en attente (pas encore commencée)" in t and "3 en cours" not in t
             and "- LivrerSabotsT11 : en attente (pas encore commencée)" in t, t)
    O2 = charger(OUTIL, "outil_sabote", [('("pending", None): "en attente (pas encore commencée)"',
                                          '("pending", None): "en cours"')])
    code, t = jouer(A, O2)
    verifier("V1 sabotage mord : « pending » traduit « en cours » → « 3 en cours » apparaît", "3 en cours" in t, t)


def epreuves_relu(A, O):
    """RELU : vert (même code) ; rouge (code changé après le RELU) ; sabotage : meme_code forcé à vrai. [rend: 0]"""
    code, t = jouer(A, O)
    verifier("R1 vert : RELU DÉPLOYABLE, même code", "« DÉPLOYABLE »" in t and "MÊME CODE" in t, t)
    code, t = jouer(A, O, code_change=True)
    verifier("R2 rouge : code changé après le RELU est dit", "CODE CHANGÉ DEPUIS LA RELECTURE" in t, t)
    A2 = charger(ADAPT, "adapt_sabote_relu", [('"meme_code": bool(pr) and E.meme_code(depot, pr, pointes["branche"])',
                                               '"meme_code": True')])
    code, t = jouer(A2, O, code_change=True)
    verifier("R3 sabotage mord : meme_code forcé → le cas rouge n'est plus vu", "CODE CHANGÉ" not in t, t)


def epreuves_controle(A, O):
    """Contrôle d'avant installation : vraie ligne C2 listée ; incohérence → code 4 ; sabotage : ancien filtre sur
    6 signes (défaut réel du 19-12-2026 à 14h37). [rend: 0]"""
    code, t = jouer(A, O)
    verifier("C1 vert : la vraie ligne C2 ROUGE est listée, C3 VERT ne l'est pas, verdict recopié",
             "- C2 ROUGE — TestDArrivee" in t and "C3 VERT" not in t and "code 3 — VERDICT : NE PAS INSTALLER" in t
             and code == 0, t)
    code, t = jouer(A, O, ctl=(3, "C3 VERT — x\nVERDICT : NE PAS INSTALLER"))
    verifier("C2 rouge : code 3 sans ligne ROUGE → INCOHÉRENT et code 4", code == 4 and "INCOHÉRENT" in t, t)
    code, t = jouer(A, O, ctl=(0, "C3 VERT — x"))
    verifier("C3 rouge : aucune ligne VERDICT → code 4", code == 4 and "AUCUNE LIGNE VERDICT" in t, t)
    A2 = charger(ADAPT, "adapt_sabote_ctl", [("restes = [l for l in lignes if MOTIF_CONTROLE_NON_VERT.match(l)]",
                                              'restes = [l for l in lignes if " ROUGE" in l[:6]]')])
    code, t = jouer(A2, O)
    verifier("C4 sabotage mord : filtre sur 6 signes → la ligne C2 disparaît", "- C2 ROUGE" not in t, t)


def epreuves_divers(A, O):
    """Lecture impossible → code 4 ; ligne NON LISIBLE présente ; ligne de commande mal formée → 2 ; sabotage : la
    lecture impossible ne compte plus. [rend: 0]"""
    code, t = jouer(A, O, panne=True)
    verifier("D1 rouge : API illisible → LECTURE IMPOSSIBLE et code 4", code == 4 and "LECTURE IMPOSSIBLE" in t, t)
    O2 = charger(OUTIL, "outil_sabote2", [("return 4, [\"LECTURE IMPOSSIBLE", "return 0, [\"LECTURE IMPOSSIBLE")])
    code, t = jouer(A, O2, panne=True)
    verifier("D2 sabotage mord : panne rendue 0 → le code 4 disparaît", code == 0, "code %s" % code)
    code, t = jouer(A, O)
    verifier("D3 vert : ligne NON LISIBLE (relève Cowork, réveil du Chat) présente, aucun « je reviens »",
             "NON LISIBLE PAR UN PROGRAMME DU DÉPÔT" in t and "je reviens" not in t.lower(), t)
    r = subprocess.run([sys.executable, "-B", ADAPT, "--message-d-avancement", "pas-une-branche"], capture_output=True,
                       text=True, timeout=60)
    verifier("D4 rouge : branche hors « travail- » → ARRÊT code 2", r.returncode == 2 and "ARRÊT" in r.stdout,
             r.stdout + r.stderr)


def main():
    """① RÔLE — Jouer toutes les épreuves. ② CONTEXTE D'APPEL — ligne de commande. ③ ENTRÉE — —. ④ CONDITIONS
    D'ENTRÉE — en-tête ④. ⑤ SORTIE — UNE valeur : le code. [rend: 1] ⑥ TRAITEMENT — quatre familles, bilan.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — en-tête ⑨. ⑩ EFFET — imprime. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    A = charger(ADAPT, "adapt")
    O = charger(OUTIL, "outil")
    for f in (epreuves_etats_un_a_un, epreuves_relu, epreuves_controle, epreuves_divers):
        f(charger(ADAPT, "adapt_" + f.__name__), O)
    print("BILAN : %d OK, %d ÉCHEC" % (BILAN["OK"], BILAN["ÉCHEC"]))
    return 0 if BILAN["ÉCHEC"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
