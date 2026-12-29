#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UN PROGRAMME RETIRÉ DU DÉPÔT PRIVÉ SE PUBLIE — Mar 29-12-2026. Simulation uniquement : aucun ordre réel, jamais.

LE SENS : quand un programme .py est retiré du privé, `LIVRER.publier_au_public` doit le retirer du public. Défaut réel du 29-12-2026,
en publiant e979d0c3c : l'essai à blanc effaçait les fichiers du clone, la publication ne les voyait plus et refusait (« 3 fichier(s)
du clone public hors de ce que le fabricant a écrit ou retiré »).

① RÔLE — Éprouver la remise à neuf du clone public entre l'essai à blanc et la publication, et la saboter.
② CONTEXTE D'APPEL — À la main : python3 -B <ce fichier> <racine> ; une dizaine de secondes.
③ ENTRÉE — La racine du dépôt : ses vrais LIVRER.py et FABRIQUER_LE_CIRCUIT_PUBLIC.py.
④ CONDITIONS D'ENTRÉE — git installé ; aucun réseau.
⑤ SORTIE — 0 vert · 1 rouge · 2 usage.
  [rend: 1]
⑥ TRAITEMENT — Deux dépôts jetables. Un petit fabricant écrit et retire comme le vrai, puis appelle le VRAI `publier`, dont le refus est
  le défaut. P1 : le programme retiré du privé disparaît du public · P2 : un fichier laissé par l'essai à blanc ne part pas au public ·
  P3 : le refus d'un fichier égaré à la publication tient toujours · P4 : si git ne peut pas remettre le clone à neuf, la publication
  s'arrête et le dit · S1, S2 : sans l'un des deux gestes, P1 ou P2 rougit ; S3 : l'échec de git ignoré, P4 rougit.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire la réparation ne prouve rien.
⑨ CE QUI CLOCHE — Le petit fabricant ne fait pas les contrôles d'avant publication du vrai ; ils ont leurs épreuves.
⑩ EFFET — Crée et efface un dossier temporaire ; aucun dépôt réel n'est touché.
⑪ TERMINAISON — Bornée : chaque appel git et chaque lancement l'est.
  [sort: non]
"""
import os
import shutil
import subprocess
import sys
import tempfile

FABRICANT = r'''
import os, subprocess, sys
sys.path.insert(0, os.environ["PROGRAMMES_VRAIS"])
import FABRIQUER_LE_CIRCUIT_PUBLIC as F
prive, public, publie = sys.argv[1], sys.argv[2], "--publier" in sys.argv
la, ici = (sorted(f for f in os.listdir(os.path.join(d, "programmes")) if f.endswith(".py")) for d in (prive, public))
ecrits = []
for f in la:
    with open(os.path.join(prive, "programmes", f)) as e, open(os.path.join(public, "programmes", f), "w") as s:
        s.write(e.read())
    ecrits.append("programmes/" + f)
for f in ici:
    if f not in la:
        os.remove(os.path.join(public, "programmes", f))
        ecrits.append("programmes/" + f)
egare = os.environ.get("EGARE")
if egare == ("publier" if publie else "blanc"):
    open(os.path.join(public, "egare.txt"), "w").write("x")
if egare == "verrou" and not publie:      # git refuse tout « reset » tant que ce fichier existe
    open(os.path.join(public, ".git", "index.lock"), "w").write("")
if publie:
    code, message = F.publier(prive, public, ecrits)
    print(message)
    sys.exit(code)
'''
REINITIALISER = '("reset", "-q", "--hard", "HEAD"), '
NETTOYER = '("clean", "-q", "-ffdx")'


def git(dossier, *args):
    """Lance git et exige son succès ; rend sa sortie. [rend: 1] [sort: non]"""
    return subprocess.run(["git", "-C", dossier, "-c", "user.name=e", "-c", "user.email=e@e"] + list(args), check=True, capture_output=True,
                          text=True, timeout=60).stdout.strip()


def publier(racine, t, livrer, egare=""):
    """Fabrique les deux dépôts, publie, rend (code, fichiers du public, sortie). [rend: 3] [sort: non]"""
    d = tempfile.mkdtemp(dir=t)
    prive, public = os.path.join(d, "prive"), os.path.join(d, "public.git")
    os.makedirs(os.path.join(prive, "programmes"))
    for nom in ("GARDE.py", "RETIRE.py"):
        with open(os.path.join(prive, "programmes", nom), "w") as f:
            f.write("V = 1\n")
    git(prive, "init", "-q", "-b", "travail-x")
    git(prive, "add", "-A")
    git(prive, "commit", "-q", "-m", "avant")
    subprocess.run(["git", "clone", "-q", "--bare", prive, public], check=True, timeout=60)      # le public porte encore les deux
    git(prive, "rm", "-q", "programmes/RETIRE.py")
    git(prive, "commit", "-q", "-m", "un programme retiré")
    fabricant = os.path.join(d, "fabricant.py")
    with open(fabricant, "w") as f:
        f.write(FABRICANT)
    lancement = ("import sys; sys.path.insert(0, %r); import LIVRER\ntry:\n    LIVRER.publier_au_public(%r, 'travail-x')\n"
                 "except LIVRER.Arret as e:\n    print(e); sys.exit(3)\n" % (os.path.dirname(livrer), prive))
    p = subprocess.run([sys.executable, "-B", "-c", lancement], capture_output=True, text=True, timeout=120, env=dict(
        os.environ, LIVRER_FABRICANT=fabricant, LIVRER_DEPOT_PUBLIC=public, PROGRAMMES_VRAIS=os.path.join(racine, "programmes"), EGARE=egare,
        GIT_AUTHOR_NAME="e", GIT_AUTHOR_EMAIL="e@e", GIT_COMMITTER_NAME="e", GIT_COMMITTER_EMAIL="e@e"))
    return p.returncode, git(public, "ls-tree", "-r", "--name-only", "travail-x").split(), p.stdout + p.stderr


def cas(racine, t, livrer):
    """Joue P1 à P4 ; rend [(nom, vrai si vert, détail)]. [rend: 1] [sort: non]"""
    r = []
    c, f, s = publier(racine, t, livrer)
    r.append(("P1 programme retiré du privé → retiré du public", (c, f) == (0, ["programmes/GARDE.py"]), "code %d, %s %s" % (c, f, s[-160:].strip())))
    c, f, s = publier(racine, t, livrer, "blanc")
    r.append(("P2 fichier laissé par l'essai à blanc → ni refus, ni publié", c == 3 and f == ["programmes/GARDE.py"] and "exactement" in s,
              "code %d, %s %s" % (c, f, s[-160:].strip())))
    c, f, s = publier(racine, t, livrer, "publier")
    r.append(("P3 fichier égaré à la publication → refusé, rien de publié", c == 3 and "RIEN n'est commité" in s and len(f) == 2,
              "code %d, %s" % (c, s[-160:].strip())))
    c, f, s = publier(racine, t, livrer, "verrou")
    r.append(("P4 remise à neuf refusée par git → arrêt dit, rien de publié", c == 3 and "non remis à neuf" in s and len(f) == 2,
              "code %d, %s" % (c, s[-160:].strip())))
    return r


def principal(argv):
    """Joue les cas, puis les trois sabotages ; rend le code. [rend: 1] [sort: non]"""
    if len(argv) != 1:
        print(__doc__)
        return 2
    racine, rouge = os.path.abspath(argv[0]), 0
    t = tempfile.mkdtemp(prefix="programme_retire_")
    try:
        livrer = os.path.join(racine, "programmes", "LIVRER.py")
        for nom, ok, detail in cas(racine, t, livrer):
            print(("VERT  " if ok else "ROUGE ") + nom + ("" if ok else " : " + detail))
            rouge += not ok
        with open(livrer, encoding="utf-8") as f:
            texte = f.read()
        for nom, ancre, vise in (("S1 sans git reset", REINITIALISER, "P1"), ("S2 sans git clean", ", " + NETTOYER, "P2"),
                                 ("S3 échec de git ignoré", "if neuf.returncode != 0:", "P4")):
            d = tempfile.mkdtemp(dir=t)
            shutil.copytree(os.path.join(racine, "programmes"), d, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
            with open(os.path.join(d, "LIVRER.py"), "w", encoding="utf-8") as f:
                f.write(texte.replace(ancre, {"P1": "", "P2": ",", "P4": "if False:"}[vise]))
            tombes = [n[:2] for n, ok, _ in cas(racine, t, os.path.join(d, "LIVRER.py")) if not ok]
            ok = texte.count(ancre) == 1 and vise in tombes
            print(("VERT  " if ok else "ROUGE ") + "SABOTAGE %s → fait tomber %s" % (nom, tombes))
            rouge += not ok
    finally:
        shutil.rmtree(t, ignore_errors=True)
    return 1 if rouge else 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
