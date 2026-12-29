#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LIVRER_ET_INSTALLER — Ven 20-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Éprouve programmes/LIVRER.py, programmes/INSTALLER.py et programmes/QUI_FAIT_QUOI.py SANS RÉSEAU :
dépôts git jetables (un « privé » et un « public » nus, sous un dossier temporaire), un FAUX gh qui joue le relais,
la file du groupe long, le circuit des épreuves et les branches de résultats, un faux fabricant qui publie comme le
vrai (même garde de branche que `refus_de_branche`) et un faux garde-fou. Le rapatrieur
(tests/outils/rapatrier_les_epreuves_longues.py) et le fabricant (pour ses constantes) sont les VRAIS, copiés.

① RÔLE — Dire, cas par cas, si les trois programmes font ce que la consigne du 20-11-2026 (19h38, ajout de 19h40)
  demande, et, avec « --saboter », que chaque sabotage fait tomber au moins une épreuve.
② CONTEXTE D'APPEL — À la main : python3 -B tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py <racine>
  [--saboter | --saboter=S18,M1,…] [--tranche K N [--montrer-la-tranche]] [--cas=I27,L15] [--ancres]. Durée
  mesurée : voir la note de livraison. « --saboter --tranche K N » (lot TRANCHES, A-1147, 02-12-2026) ne joue que les
  sabotages de rang i ≡ K (mod N) de SABOTAGES : N lancements, K = 0 … N-1, jouent ensemble TOUS les sabotages,
  chacun une fois. La découpe est celle de programmes/DECOUPER_EN_TRANCHES.py, la seule du dépôt (lot
  TRANCHES-GÉNÉRIQUES, 09-12-2026), qui refuse aussi une tranche VIDE (code 2) ; sur GitHub, famille « LivrerSabots »
  de tests/LANCEMENT_DES_EPREUVES.json (N dans sa clé « tranches ») ; « K N » en deux mots, comme le banc, parce qu'une famille de la table des épreuves
  longues ne remplace que des arguments entiers « {k} » et « {n} ».
③ ENTRÉE — La racine du dépôt à éprouver (ses programmes/ et tests/ sont copiés) ; « --saboter ».
④ CONDITIONS D'ENTRÉE — git et python3 installés ; aucun réseau nécessaire.
⑤ SORTIE — Code 0 si toutes les épreuves passent (et, avec --saboter, si chaque sabotage mord) ; 1 sinon.
⑥ TRAITEMENT — Pour chaque cas : un monde neuf (`Monde`), un scénario du faux gh, un lancement, des vérifications
  sur l'ÉTAT des dépôts (pas sur les messages). Avec --saboter : chaque sabotage réécrit une copie des programmes,
  rejoue tous les cas, et doit en faire tomber au moins un.
⑦ UNITÉ — Secondes (durées affichées).
⑧ POURQUOI — R-731 : épreuves à la main avec sabotages ; « un jeu d'épreuves se sabote contre sa propre correction ».
⑨ CE QUI CLOCHE — Le faux fabricant ne fait pas les contrôles du vrai (provenance, étage A) : ils ont leurs propres
  épreuves. Le faux gh avance d'un pas par appel : le temps réel n'est pas éprouvé.
⑩ EFFET — Crée et efface des dossiers temporaires ; aucun réseau, aucun dépôt réel touché.
⑪ TERMINAISON — Sort du programme par sys.exit ; chaque lancement est borné à 300 s.
"""
import atexit
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata

# Les cas choisis par « --cas=I13,L15 » (vide : tous) ; essais courts d'un défaut sans rejouer les 43 cas (21-11-2026).
CHOISIS = set()
NOM_DE_L_EPREUVE = "EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py"   # son nom au dépôt (le lancement imbriqué s'appelle EPREUVE.py)
VUS = set()   # les noms de cas que `choisi` a vus pendant le passage (N-31 : de quoi reconnaître un nom inconnu)


def choisi(nom):
    """Dit si le cas `nom` est à jouer.

    ① RÔLE — Restreindre un essai aux cas nommés par --cas=. ② CONTEXTE D'APPEL — Chaque famille de cas.
    ③ ENTRÉE — `nom` : « L15 », ou un préfixe de famille (« R », « Q »). ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si aucun choix n'est fait, si un cas choisi est `nom`, si un choix de famille
      (lettres seules, « R ») est le début de `nom`, ou si `nom` est une famille dont un cas est choisi.
      [rend: 1]
    ⑥ TRAITEMENT — —. ⑦ UNITÉ — — ⑧ POURQUOI — Un sabotage rejoue les 43 cas (plus de 2 minutes).
    ⑨ CE QUI CLOCHE — Un essai restreint ne dit rien des autres cas. ⑩ EFFET — Ajoute `nom` à VUS. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    VUS.add(nom)
    return not CHOISIS or any(c == nom or (c.isalpha() and nom.startswith(c)) or (nom.isalpha() and c.startswith(nom))
                              for c in CHOISIS)


PROGRAMMES = ("LIVRER.py", "INSTALLER.py", "QUI_FAIT_QUOI.py", "REPUBLIER.py", "CONTRATS_DES_FICHIERS.py",
              # 21-11-2026 (N-7, N-11) : le fabricant et le module qu'il charge à côté de lui, pour que R5 et R8 lisent
              # la copie, sabotable, et non le dépôt
              "FABRIQUER_LE_CIRCUIT_PUBLIC.py", "FORME_D_UN_JETON.py",
              # 02-12-2026 (lot INSTFIX) : INSTALLER importe le seul juge du verdict, posé à côté de lui (R-708)
              "ETAT_DES_TRAVAUX.py",
              # 09-12-2026 (lot TRANCHES-GÉNÉRIQUES) : la seule découpe en tranches, que l'épreuve importe ; posée à
              # côté de « EPREUVE.py » dans chaque copie, sabotable (T3a, T3b, T3c)
              "DECOUPER_EN_TRANCHES.py",
              # 20-12-2026 (RJ-4 du RELU Cowork) : QUI_FAIT_QUOI reconnaît les branches de jeu par ALIMENTER_GITHUB,
              # chargé à côté de lui, qui charge à son tour PUBLIER_LES_VERSIONS_EN_ATTENTE (R-708)
              "ALIMENTER_GITHUB.py", "PUBLIER_LES_VERSIONS_EN_ATTENTE.py")


def charger_la_decoupe():
    """Charge programmes/DECOUPER_EN_TRANCHES.py : celui posé à côté de cette épreuve s'il existe, sinon celui du dépôt.

    ① RÔLE — Donner à l'épreuve la seule découpe en tranches du dépôt (R-708), et, dans une copie sabotée, la découpe
      SABOTÉE de cette copie.
    ② CONTEXTE D'APPEL — Le haut du module (DT, plus bas), une fois au chargement.
    ③ ENTRÉE — — (les chemins se déduisent de __file__).
    ④ CONDITIONS D'ENTRÉE — L'un des deux fichiers existe ; sinon FileNotFoundError au chargement (l'épreuve ne
      démarre pas : rien n'est vert, R-734).
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — ① à côté de l'épreuve (cas de « EPREUVE.py » dans un dossier de programmes copiés, par
      `copier_les_programmes`) · ② sinon ../programmes (l'épreuve lancée depuis tests/ du dépôt) ; importlib par le
      chemin, sans toucher sys.path.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les cas N31 et T3 relancent ou chargent « EPREUVE.py » DANS la copie : c'est la découpe de la copie,
      sabotée ou non, qui doit répondre. Demande de Jean-Luc du 09-12-2026 à 16h59 (« tu vas le découper pour passer
      de 1h30 à 20 minutes… est-ce que tout est carré ? ») : la découpe de cette épreuve et celle de la grille sont
      désormais le même code.
    ⑨ CE QUI CLOCHE — Dans tests/ du dépôt, aucun fichier « DECOUPER_EN_TRANCHES.py » ne doit exister : il passerait
      avant celui de programmes/ (le cas A0 ne le vérifie pas).
    ⑩ EFFET — Exécute le haut du module (des définitions seulement).
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    ici = os.path.dirname(os.path.abspath(__file__))
    chemin = next((c for c in (os.path.join(ici, "DECOUPER_EN_TRANCHES.py"),
                               os.path.join(ici, "..", "programmes", "DECOUPER_EN_TRANCHES.py")) if os.path.isfile(c)),
                  os.path.join(ici, "..", "programmes", "DECOUPER_EN_TRANCHES.py"))
    sp = importlib.util.spec_from_file_location("DECOUPER_EN_TRANCHES_%d" % abs(hash(os.path.abspath(chemin))), chemin)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


DT = charger_la_decoupe()


def charger_le_contrat():
    """Charge programmes/CONTRATS_DES_FICHIERS.py : celui posé à côté de cette épreuve s'il existe, sinon celui du dépôt.

    ① RÔLE — Donner à l'épreuve le chemin du registre des stratégies LU AU CONTRAT, jamais recopié ici.
    ② CONTEXTE D'APPEL — Le haut du module (CONTRAT_DU_REGISTRE, plus bas), une fois au chargement.
    ③ ENTRÉE — — (les chemins se déduisent de __file__).
    ④ CONDITIONS D'ENTRÉE — L'un des deux fichiers existe ; sinon FileNotFoundError au chargement (l'épreuve ne
      démarre pas : rien n'est vert, R-734).
    ⑤ SORTIE — UNE valeur : le module du contrat.
      [rend: 1]
    ⑥ TRAITEMENT — ① à côté de l'épreuve (cas de « EPREUVE.py » dans un dossier de programmes copiés, par
      `copier_les_programmes` : CONTRATS_DES_FICHIERS.py est dans PROGRAMMES) · ② sinon ../programmes (l'épreuve
      lancée depuis tests/ du dépôt) ; importlib par le chemin, sous un nom propre, sans toucher sys.path ni
      sys.modules (un `import CONTRATS_DES_FICHIERS` fait par un programme lancé reste le sien).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux écritures d'une même chose divergent toujours (R-708). Le garde-fou G1 de
      tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py rougit dès qu'une constante du code, hors du
      contrat, nomme le registre : cette épreuve en portait trois (F6, F12), rouges depuis le 14-11-2026 ; réparé le
      21-12-2026 (décision de Jean-Luc du 21-12-2026 à 09h03, « réparation ensuite », en parallèle). Même ordre de
      recherche que `charger_la_decoupe`, pour la même raison (la copie sabotée doit répondre).
    ⑨ CE QUI CLOCHE — `charger_la_decoupe` et cette fonction cherchent de la même façon, écrites deux fois : les
      réunir toucherait le texte de `charger_la_decoupe`, que des sabotages de « EPREUVE.py » peuvent viser (non
      fait, à consigner au BACKLOG).
    ⑩ EFFET — Exécute le haut du contrat (des définitions seulement).
    ⑪ TERMINAISON — Rend la main, ou lève. Un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    ici = os.path.dirname(os.path.abspath(__file__))
    chemin = next((c for c in (os.path.join(ici, "CONTRATS_DES_FICHIERS.py"),
                               os.path.join(ici, "..", "programmes", "CONTRATS_DES_FICHIERS.py")) if os.path.isfile(c)),
                  os.path.join(ici, "..", "programmes", "CONTRATS_DES_FICHIERS.py"))
    sp = importlib.util.spec_from_file_location("CONTRAT_DU_REGISTRE_%d" % abs(hash(os.path.abspath(chemin))), chemin)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


CONTRAT_DU_REGISTRE = charger_le_contrat()

FAUX_GH = r'''#!/usr/bin/env python3
import json, os, subprocess, sys, tempfile
E = os.environ["FAUX_GH_ETAT"]; PUB = os.environ["FAUX_PUBLIC"]; PRIV = os.environ["FAUX_PRIVE"]
s = json.load(open(E))
def heure():
    s["t"] += 7
    t = s["t"]; return "2026-11-20T%02d:%02d:%02dZ" % (10 + t // 3600, (t // 60) % 60, t % 60)
def g(*a, d=None):
    return subprocess.run(["git"] + list(a), cwd=d, capture_output=True, text=True)
def resultats(r):
    for code in r["codes"]:
        w = tempfile.mkdtemp()
        g("init", "-q", d=w)
        base = os.path.join(w, "rapports", "epreuves_longues", str(r["databaseId"]), code)
        os.makedirs(base)
        json.dump([{"code": c} for c in r["codes"]], open(os.path.join(base, "DEMANDE.json"), "w"))
        cs = s.get("codes_de_sortie", {}).get(code, 0)
        jouee = "f" * 40 if s.get("pointe_fausse") else r.get("pointe", "")
        if code not in s.get("sans_resultat", []):
            json.dump({"code_epreuve": code, "chemin": "tests/X.py", "arguments": [], "duree_secondes": 123,
                       "code_de_sortie": cs, "pointe_jouee": jouee}, open(os.path.join(base, "RESULTAT.json"), "w"))
        open(os.path.join(base, "SORTIE.txt"), "w").write("sortie\n")
        g("add", "-A", d=w); g("commit", "-q", "-m", "resultat", d=w)
        g("push", "-q", PRIV, "HEAD:refs/heads/epreuves-longues/%d/%s" % (r["databaseId"], code), d=w)
        subprocess.run(["rm", "-rf", w])
def avancer():
    for r in s["runs"]:
        if r["status"] != "completed" and r.get("ticks", 0) >= 0:
            r["ticks"] -= 1
            if r["ticks"] == 0:
                r["status"], r["conclusion"] = "completed", "success"
                if r["workflowName"] == "epreuves_longues.yml" and r["repo"] == "faux/public" and "codes" in r:
                    resultats(r)
                    if s.get("tiers"):
                        w = tempfile.mkdtemp()
                        g("clone", "-q", "-b", r["headBranch"], PRIV, w)
                        open(os.path.join(w, "tiers.txt"), "w").write("poussé par un tiers pendant le passage\n")
                        g("add", "tiers.txt", d=w); g("commit", "-q", "-m", "tiers", d=w); g("push", "-q", "origin", r["headBranch"], d=w)
                        subprocess.run(["rm", "-rf", w])
    for b in g("for-each-ref", "--format=%(refname:short)", "refs/heads", d=PUB).stdout.split():
        for sha in g("log", "--format=%H", "--diff-filter=A", b, "--", "demandes/", d=PUB).stdout.split():
            if sha in s["vus"]:
                continue
            s["vus"].append(sha)
            occupe = any(r["status"] != "completed" and r["repo"] == "faux/public"
                         and r["workflowName"] in ("series_longues.yml", "epreuves_longues.yml") for r in s["runs"])
            issue = s["relais"].pop(0) if s["relais"] else "ok"
            if occupe:
                issue = "occupe"
            s["n"] += 1
            relais = {"databaseId": s["n"], "repo": "faux/public", "workflowName": "demande_de_serie.yml",
                      "headBranch": b, "headSha": sha, "event": "push", "status": "completed",
                      "conclusion": "success" if issue == "ok" else "failure", "createdAt": heure(), "issue": issue}
            s["runs"].append(relais)
            if issue == "ok":
                f = g("diff-tree", "--no-commit-id", "--name-only", "-r", sha, d=PUB).stdout.split()[0]
                txt = g("show", "%s:%s" % (sha, f), d=PUB).stdout
                codes = [l.split("=", 1)[1] for l in txt.splitlines() if l.startswith("epreuves=")][0].split(",")
                pointe = [l.split("=", 1)[1] for l in txt.splitlines() if l.startswith("pointe=")][0]
                s["n"] += 1
                s["runs"].append({"databaseId": s["n"], "repo": "faux/public", "workflowName": "epreuves_longues.yml",
                                  "headBranch": b, "headSha": sha, "event": "workflow_dispatch",
                                  "status": "in_progress", "conclusion": "", "createdAt": heure(),
                                  "ticks": s.get("duree", 3), "codes": codes, "pointe": pointe})
                for etat in s.pop("jumeau", []):
                    s["n"] += 1
                    s["runs"].append({"databaseId": s["n"], "repo": "faux/public", "workflowName": "epreuves_longues.yml",
                                      "headBranch": b, "headSha": sha, "event": "workflow_dispatch", "status": etat,
                                      "conclusion": "success" if etat == "completed" else "", "createdAt": heure(),
                                      "ticks": -10 ** 9})
a = sys.argv[1:]
open(E + ".appels", "a").write(" ".join(a) + "\n")
avancer()
def opt(n):
    return a[a.index(n) + 1] if n in a else None
repo = opt("--repo")
if a[:2] == ["run", "list"]:
    out = [r for r in s["runs"] if r["repo"] == repo
           and (opt("--workflow") is None or r["workflowName"] == opt("--workflow"))
           and (opt("--branch") is None or r["headBranch"] == opt("--branch"))
           and (opt("--event") is None or r["event"] == opt("--event"))]
    out = sorted(out, key=lambda r: r["createdAt"], reverse=True)
    print(json.dumps(out))
elif a[:1] == ["api"] and "/actions/runs?status=" in a[1]:   # INSTALLER, depuis le 09-12-2026 (superviseur R-759)
    depot, etat = a[1].split("/actions/runs?status=")[0][len("repos/"):], a[1].split("status=")[1].split("&")[0]
    out = [{"id": r["databaseId"], "status": r["status"], "head_branch": r["headBranch"], "name": r["workflowName"],
            "path": r.get("path", ".github/workflows/" + r["workflowName"])}
           for r in s["runs"] if r["repo"] == depot and r["status"] == etat]
    print(json.dumps({"total_count": len(out) + s.get("en_trop", 0), "workflow_runs": out}))
elif a[:2] == ["run", "view"]:
    r = [r for r in s["runs"] if str(r["databaseId"]) == a[2] and r["repo"] == repo]
    if not r:
        print("run not found", file=sys.stderr); json.dump(s, open(E, "w")); sys.exit(1)
    if "--log-failed" in a:
        if r[0].get("issue") == "occupe":
            print("::error::DEMANDE REFUSEE : 1 passage(s) de epreuves_longues.yml en cours ou en attente ; redeposer")
        else:
            print("::error::DEMANDE REFUSEE : cle inconnue : x")
    else:
        print(json.dumps(r[0]))
else:
    print("commande inconnue", file=sys.stderr); json.dump(s, open(E, "w")); sys.exit(1)
json.dump(s, open(E, "w"))
'''

FAUX_FABRICANT = r'''#!/usr/bin/env python3
import os, subprocess, sys
prive, public = sys.argv[1], sys.argv[2]
open(os.environ["FAUX_FAB_LOG"], "a").write(" ".join(sys.argv[3:]) + "\n")
def g(d, *a):
    return subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True)
bp = g(prive, "symbolic-ref", "-q", "--short", "HEAD").stdout.strip()
bq = g(public, "symbolic-ref", "-q", "--short", "HEAD").stdout.strip()
if not bp or bp != bq:
    print("ARRET — le clone public est sur %r, le prive sur %r" % (bq, bp)); sys.exit(1)
sha = g(prive, "rev-parse", "HEAD").stdout.strip()
if os.environ.get("FAUX_FAB_MUET") and "--publier" not in sys.argv:   # muet à blanc seulement (N-4)
    sys.exit(0)
if os.environ.get("FAUX_FAB_IGNORE"):
    open(os.path.join(public, "ignore.txt"), "w").write(sha + "\n")
# FAUX_FAB_SANS_SHA (I18) : une version qui ne dépend pas du commit, pour qu'un public puisse rester égal à main
open(os.path.join(public, "version.txt"), "w").write(("constante" if os.environ.get("FAUX_FAB_SANS_SHA") else sha) + "\n")
open(os.path.join(public, "code.txt"), "w").write(open(os.path.join(prive, "programmes", "CODE.py")).read())
if "--publier" in sys.argv:
    if os.environ.get("FAUX_FAB_REFUSE"):
        print("ARRET — publication refusee (scenario)"); sys.exit(1)
    g(public, "add", "version.txt", "code.txt")
    if g(public, "diff", "--cached", "--quiet").returncode:
        g(public, "commit", "-q", "-m", "code publie de la version %s, commit %s" % (bp, sha[:12]))
    p = g(public, "push", "-q", "origin", "HEAD:refs/heads/" + bp)
    if p.returncode:
        print("ARRET poussee", p.stderr); sys.exit(1)
    print("publie : %s = %s" % (bp, g(public, "rev-parse", "HEAD").stdout.strip()[:12]))
'''

def envelopper(chemin, version_ancienne=False):
    """Fait d'un fabricant VRAI un fabricant qui, lancé, se conduit comme FAUX_FABRICANT, et, importé, garde ses constantes.

    ① RÔLE — Donner un fabricant porté par main (N-21) sans perdre les constantes que LIVRER lit au fabricant de la
      racine (`noms_des_circuits`, `commande_de_republication`).
    ② CONTEXTE D'APPEL — `Monde.__init__` (fabricant_dans_main) ; le réglage de I20 (fabricant ANCIEN du clone).
    ③ ENTRÉE — `chemin` : un fichier FABRIQUER_LE_CIRCUIT_PUBLIC.py vrai · `version_ancienne` : vrai pour écrire
      « ancien-<sha> » dans version.txt, comme un fabricant d'avant la fusion qui fabrique autrement.
    ④ CONDITIONS D'ENTRÉE — Le vrai fabricant n'a pas de « from __future__ » (vérifié : aucun).
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — En tête du fichier : « if __name__ == "__main__": » suivi de FAUX_FABRICANT indenté, puis
      sys.exit(0) ; le texte vrai suit, intact.
    ⑦ UNITÉ — — ⑧ POURQUOI — Le monde de I20 retire LIVRER_FABRICANT : sans cela, publier et vérifier prennent le
      même faux fabricant, et N-21 ne peut pas se voir (RELU de Cowork sur 4e4dc386f, section 5).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Réécrit le fichier. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    faux = FAUX_FABRICANT.split("\n", 1)[1]
    if version_ancienne:
        ancre = 'else sha) + "\\n")'
        if faux.count(ancre) != 1:
            raise ValueError("enveloppe : ancre de version absente du faux fabricant")
        faux = faux.replace(ancre, 'else "ancien-" + sha) + "\\n")')
    with open(chemin, encoding="utf-8") as f:
        vrai = f.read()
    with open(chemin, "w", encoding="utf-8") as f:
        f.write('if __name__ == "__main__":\n' + "".join("    " + l + "\n" for l in faux.splitlines())
                + "    sys.exit(0)\n" + vrai)


def programmes_du_cas(m, fichier, avant=None, apres=None, version_ancienne=False):
    """Donne au cas sa propre copie des programmes, avec une seule retouche ; lève ValueError si l'ancre manque.

    ① RÔLE — Mettre à côté d'INSTALLER un programme qui ment (I19) ou un fabricant ancien (I20), sans toucher la copie
      partagée par les autres cas.
    ② CONTEXTE D'APPEL — Les réglages de I19, I20.
    ③ ENTRÉE — `m` · `fichier` : le programme retouché · `avant`, `apres` : l'ancre (une fois) et son remplacement ·
      `version_ancienne` : envelopper le fabricant de la copie (I20) au lieu de remplacer une ancre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien : m.progs désigne la copie.
      [rend: rien]
    ⑥ TRAITEMENT — copytree de m.progs sous le monde ; retouche ; m.progs remplacé.
    ⑦ UNITÉ — — ⑧ POURQUOI — Une ancre absente ne retoucherait rien : refusée, comme un sabotage.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous le monde. ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    d = os.path.join(m.t, "programmes_du_cas")
    shutil.copytree(m.progs, d)
    chemin = os.path.join(d, fichier)
    if version_ancienne:
        envelopper(chemin, version_ancienne=True)
    else:
        texte = open(chemin, encoding="utf-8").read()
        if texte.count(avant) != 1:
            raise ValueError(f"ancre du cas trouvée {texte.count(avant)} fois dans {fichier}")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte.replace(avant, apres))
    m.progs = d


FAUX_GARDE_FOU = r'''#!/usr/bin/env python3
import hashlib, re, sys
p = sys.argv[1]; t = open(p, encoding="utf-8").read()
corps = re.sub(r"\n<!-- CONTROLE [0-9a-f]{16} [^\n]*-->\s*$", "", t).rstrip("\n")
e = hashlib.sha256(corps.encode()).hexdigest()[:16]
if "REFUSE_MOI" in t:
    print("REFUSE"); sys.exit(1)
if "--verifier" in sys.argv:
    m = re.search(r"<!-- CONTROLE ([0-9a-f]{16}) [^\n]*-->\s*$", t)
    if not m or m.group(1) != e:
        print("AUCUNE LIGNE DE CONTROLE ou EMPREINTE DIFFERENTE"); sys.exit(1)
    print("validee et intacte"); sys.exit(0)
open(p, "w", encoding="utf-8").write(corps + "\n\n<!-- CONTROLE %s · 2026-11-20 20:00 Paris -->\n" % e)
print("acceptee")
'''

# Le contrôle d'avant installation (R-775), joué par INSTALLER depuis A-1680 (28-12-2026) : ici un FAUX, réglé par cas,
# qui parle comme le vrai. Le vrai, avec INSTALLER, est joué par tests/EPREUVES_DU_CONTROLE_AVANT_D_INSTALLER_Sam_19-12-2026.py.
FAUX_CONTROLE = r'''#!/usr/bin/env python3
import json, os, subprocess, sys, time
f = os.environ["FAUX_GH_ETAT"] + ".controle"
r = json.load(open(f)) if os.path.exists(f) else {}
time.sleep(r.get("dort", 0))
if r.get("commande"):
    subprocess.run(r["commande"], shell=True, capture_output=True)
if r.get("plante"):
    raise RuntimeError("controle casse (epreuve)")
dits = r.get("dits", {})
if not r.get("muet"):
    for n in ("C2", "C3", "C4", "C5", "C7", "C8", "C9", "C12"):
        print(f"{n} {dits.get(n, 'VERT')} — {r.get('texte', 'texte de ' + n)}")
        if dits.get(n) in ("ROUGE", "IMPOSSIBLE"):
            print(f"À FAIRE {n} — geste de {n}")
    print("C1 GESTE DU CHAT — rien")
    print("VERDICT : (faux)")
sys.exit(r.get("code", 3 if "ROUGE" in dits.values() else 4 if "IMPOSSIBLE" in dits.values() else 0))
'''

# VRAIE LIGNE (R-732) : le début d'A-1628, tel qu'au BACKLOG de main — l'installation du 23-12-2026 à 17h16 (main 9ecb68fe9),
# où Jean-Luc a admis le rouge de C7 (et celui de C4, qui n'était qu'un circuit prévu : il avertit depuis A-1680). Elle n'a
# pas la forme exacte exigée depuis le 29-12-2026 : elle n'ouvre plus la porte (DE6) ; la forme exacte, si (DE1).
LIGNE_A_1628 = """| A-1628 | **EN BREF** : EXCEPTION DÉCIDÉE PAR JEAN-LUC — LA LIVRAISON DE RÉPARATIONS (travail-reparations-du-22-12) S'INSTALLE MALGRÉ L'ÉPREUVE NuitDecoupee ROUGE ; ALLÉGER LA VÉRIFICATION DE NUIT EST LE TRAVAIL SUIVANT. **DÉCISION** : 23-12-2026 à 12h41, « 1 », à « 1. D'accord : installer malgré ce rouge connu, puis alléger la nuit (recommandé) · 2. Alléger la nuit d'abord · 3. Attends ». **LA PORTÉE** : CE test, CETTE livraison, rien d'autre ; la même exception couvre le rouge du contrôle C7 (épreuves écartées par la note) s'il ne nomme que ce test (RV-9 de Cowork, 23-12-2026) ; tout autre rouge arrête l'installation. | 23-12-2026 |"""

NOTE = """DÉCIDÉ · Rôle : porter le travail soumis à relecture.

# NOTE D'ÉPREUVE

## À JOUER SUR GITHUB
{liste}

## DEMANDE DE RELECTURE PAR COWORK
Épreuves longues à lire sur GitHub, ne pas les rejouer.
"""


DOSSIER_DES_COPIES = None   # le dossier de CE passage, où LIVRER fait naître ses copies jetables livrer_*


def dossier_des_copies():
    """Rend le dossier, propre à ce processus, où naissent les copies jetables de LIVRER ; le crée au premier appel.

    ① RÔLE — Que l'épreuve ne voie, ne compte et n'efface que ce qu'elle a créé. ② CONTEXTE D'APPEL — `Monde`, `laisses`,
    et tests/EPREUVES_ENVOYER_LES_EPREUVES_SUR_GITHUB_Jeu_26-11-2026.py. ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin.
      [rend: 1]
    ⑥ TRAITEMENT — mkdtemp ; LIVRER_DOSSIER_DES_COPIES posé pour ce processus et ses enfants ; effacé à la sortie (atexit).
    ⑦ UNITÉ — — ⑧ POURQUOI — Nuit du 28 au 29-12-2026 : l'épreuve effaçait tout /tmp/livrer_* apparu pendant son passage,
    même d'un autre programme ; quatre publications ont été refusées, de 1h00 à 1h05 le 29-12. ⑨ CE QUI CLOCHE — Un arrêt brutal laisse ce dossier.
    ⑩ EFFET — Crée un dossier ; change l'environnement. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    global DOSSIER_DES_COPIES
    if DOSSIER_DES_COPIES is None:
        DOSSIER_DES_COPIES = tempfile.mkdtemp(prefix="epreuve_livrer_copies_")
        os.environ["LIVRER_DOSSIER_DES_COPIES"] = DOSSIER_DES_COPIES
        atexit.register(shutil.rmtree, DOSSIER_DES_COPIES, ignore_errors=True)
    return DOSSIER_DES_COPIES


class Monde:
    """Un monde jetable : dépôt privé et public nus, un clone privé, le faux gh, ses scénarios.

    ① RÔLE — Donner à chaque cas des dépôts neufs, sans réseau.
    ② CONTEXTE D'APPEL — Chaque cas.
    ③ ENTRÉE — `source` : la racine éprouvée · `progs` : le dossier des programmes (copiés, sabotés ou non) ·
      `codes` : la section « à jouer » de la note.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Voir __init__.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un état partagé entre cas masquerait un défaut.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Crée un dossier temporaire.
    ⑪ TERMINAISON — —
    """

    def __init__(self, source, progs, liste="- `CircuitPublic`\n- `GardeFou`", code_change=True, fichier_change=None,
                 fabricant_dans_main=False, ranger=None):
        """Bâtit le monde.

        ① RÔLE — Dépôts, outils faux, état du faux gh.
        ② CONTEXTE D'APPEL — Chaque cas.
        ③ ENTRÉE — `self` · `source` · `progs` · `liste` : les éléments de la section « à jouer » · `code_change` :
          faux pour un travail qui ne change que echanges/ (N-3 : « aucune » n'est cru que pour lui) ·
          `fichier_change` : le chemin que le travail change, à la place des deux précédents (N-14, N-15) ·
          `fabricant_dans_main` : vrai pour que main porte le fabricant (`ENVELOPPE_DU_FAUX_FABRICANT`) et que
          LIVRER_FABRICANT soit retiré : chaque programme prend alors le fabricant que lui désigne son propre code (N-21) ·
          `ranger` : un chemin que le départ porte (créé sur main s'il n'y est pas) et que le travail range en
          archives/ (« git mv ») au lieu d'écrire un fichier (D2, 09-12-2026 : le renommage suivi rendu à LIVRER,
          cas L20 ; pas programmes/CODE.py, que le faux fabricant lit), ou None.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — Dépôt de départ (code, fabricant et table copiés, rapatrieur copié, note contrôlée) poussé
          sur main et travail-x d'un privé nu ; public nu avec un main ; clone privé ; outils faux écrits.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit sous un dossier temporaire.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.t = tempfile.mkdtemp(prefix="epreuve_livrer_")
        self.progs = progs
        self.prive, self.public = os.path.join(self.t, "prive.git"), os.path.join(self.t, "public.git")
        self.clone = os.path.join(self.t, "clone")
        self.etat = os.path.join(self.t, "gh.json")
        dossier_des_copies()   # posé dans os.environ AVANT la copie qui suit
        self.env = dict(os.environ, GIT_AUTHOR_NAME="Claude", GIT_AUTHOR_EMAIL="c@x", GIT_COMMITTER_NAME="Claude",
                        GIT_COMMITTER_EMAIL="c@x", LIVRER_GH=os.path.join(self.t, "gh"),
                        LIVRER_DEPOT_PUBLIC=self.public, LIVRER_REPO_PUBLIC="faux/public",
                        LIVRER_REPO_PRIVE="faux/prive", LIVRER_FABRICANT=os.path.join(self.t, "fab.py"),
                        LIVRER_GARDE_FOU=os.path.join(self.t, "garde.py"), LIVRER_PAS="0", LIVRER_SANS_ATTENTE_DE_MINUTE="1", FAUX_GH_ETAT=self.etat,
                        FAUX_PUBLIC=self.public, FAUX_PRIVE=self.prive, PYTHONDONTWRITEBYTECODE="1",
                        FAUX_FAB_LOG=os.path.join(self.t, "fab.log"))
        for nom, texte in (("gh", FAUX_GH), ("fab.py", FAUX_FABRICANT), ("garde.py", FAUX_GARDE_FOU)):
            with open(os.path.join(self.t, nom), "w") as f:
                f.write(texte)
            os.chmod(os.path.join(self.t, nom), 0o755)
        self.scenario()
        dep = os.path.join(self.t, "depart")
        for d in ("programmes", "tests/outils", "echanges"):
            os.makedirs(os.path.join(dep, d))
        if fabricant_dans_main:
            self.env.pop("LIVRER_FABRICANT")
        for rel in ("programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py", "programmes/CONTRATS_DES_FICHIERS.py",
                    "tests/LANCEMENT_DES_EPREUVES.json", "tests/outils/rapatrier_les_epreuves_longues.py",
                    ".gitattributes"):
            shutil.copyfile(os.path.join(source, rel), os.path.join(dep, rel))
        if fabricant_dans_main:
            envelopper(os.path.join(dep, "programmes", "FABRIQUER_LE_CIRCUIT_PUBLIC.py"))
        with open(os.path.join(dep, "programmes", "CODE.py"), "w") as f:
            f.write("V = 1\n")
        if ranger and not os.path.exists(os.path.join(dep, ranger)):
            os.makedirs(os.path.dirname(os.path.join(dep, ranger)), exist_ok=True)
            with open(os.path.join(dep, ranger), "w") as f:
                f.write("V = 1\n")
        with open(os.path.join(dep, "echanges", "A_RELIRE.md"), "w") as f:
            f.write(NOTE.format(liste=liste))
        self.git(None, "init", "-q", "--bare", "-b", "main", self.prive)
        self.git(None, "init", "-q", "--bare", "-b", "main", self.public)
        self.git(dep, "init", "-q", "-b", "main")
        self.git(dep, "add", "-A")
        self.git(dep, "commit", "-q", "-m", "départ")
        self.git(dep, "push", "-q", self.prive, "main")
        self.git(dep, "push", "-q", self.public, "main")
        self.git(dep, "checkout", "-q", "-b", "travail-x")
        self.lancer([sys.executable, os.path.join(self.t, "garde.py"), "echanges/A_RELIRE.md"], dep)
        change = fichier_change or ("programmes/CODE.py" if code_change else "echanges/TRAVAIL.md")
        if ranger:
            os.makedirs(os.path.join(dep, "archives"), exist_ok=True)
            self.git(dep, "mv", ranger, "archives/" + os.path.basename(ranger))
        else:
            os.makedirs(os.path.dirname(os.path.join(dep, change)), exist_ok=True)
            with open(os.path.join(dep, change), "w") as f:
                f.write("V = 2\n")
        self.git(dep, "add", "-A")
        self.git(dep, "commit", "-q", "-m", "travail")
        self.git(dep, "push", "-q", self.prive, "travail-x")
        self.git(None, "clone", "-q", self.prive, self.clone)

    def scenario(self, **k):
        """Écrit l'état de départ du faux gh.

        ① RÔLE — Régler le scénario d'un cas.
        ② CONTEXTE D'APPEL — Les cas.
        ③ ENTRÉE — `self` · `k` : relais (issues forcées), codes_de_sortie, runs (passages déjà là), duree,
          sans_resultat.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — JSON écrit.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit un fichier.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        s = {"t": 0, "n": 9000, "runs": [], "vus": [], "relais": []}
        s.update(k)
        with open(self.etat, "w") as f:
            json.dump(s, f)

    def gh_etat(self):
        """Rend l'état du faux gh.

        ① RÔLE — Lire ce que GitHub (faux) a vu. ② CONTEXTE D'APPEL — Les vérifications.
        ③ ENTRÉE — `self`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le dict.
          [rend: 1]
        ⑥ TRAITEMENT — json.load. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        with open(self.etat) as f:
            return json.load(f)

    def lancer(self, commande, dossier):
        """Lance une commande dans l'environnement du monde ; rend le résultat.

        ① RÔLE — Un lancement borné. ② CONTEXTE D'APPEL — Partout.
        ③ ENTRÉE — `self` · `commande` · `dossier`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : CompletedProcess.
          [rend: 1]
        ⑥ TRAITEMENT — subprocess.run, 300 s. ⑦ UNITÉ — Secondes. ⑧ POURQUOI — Aucune attente sans borne.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Celui de la commande.
        ⑪ TERMINAISON — Rend la main, ou lève TimeoutExpired.
          [sort: non]
        """
        return subprocess.run(commande, cwd=dossier, capture_output=True, text=True, timeout=300, env=self.env)

    def git(self, dossier, *a):
        """git dans le monde ; rend la sortie.

        ① RÔLE — Raccourci. ② CONTEXTE D'APPEL — Partout. ③ ENTRÉE — `self` · `dossier` · `a`.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le texte de sortie.
          [rend: 1]
        ⑥ TRAITEMENT — `lancer`. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Celui de git.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return self.lancer(["git"] + list(a), dossier).stdout

    def programme(self, nom, *args):
        """Lance un programme éprouvé depuis le clone ; rend le résultat.

        ① RÔLE — Le lancement sous épreuve. ② CONTEXTE D'APPEL — Les cas.
        ③ ENTRÉE — `self` · `nom` · `args`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : CompletedProcess.
          [rend: 1]
        ⑥ TRAITEMENT — python3 -B <progs>/<nom> args, dossier = le clone. ⑦ UNITÉ — —
        ⑧ POURQUOI — Les programmes vivent hors du clone : le clone reste propre (INSTALLER l'exige).
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Celui du programme.
        ⑪ TERMINAISON — Rend la main ; un programme qui dépasse 300 s rend le code 124.
          [sort: non]
        """
        try:
            return self.lancer([sys.executable, "-B", os.path.join(self.progs, nom)] + list(args), self.clone)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(nom, 124, "arrêté après 300 s", "")

    def montrer(self, ref, chemin, depot=None):
        """Rend le contenu d'un fichier à une référence d'un dépôt nu, ou « ».

        ① RÔLE — Lire l'état poussé. ② CONTEXTE D'APPEL — Les vérifications.
        ③ ENTRÉE — `self` · `ref` · `chemin` · `depot`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le texte.
          [rend: 1]
        ⑥ TRAITEMENT — git show. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return self.git(depot or self.prive, "show", f"{ref}:{chemin}")

    def entrees(self, ref):
        """Rend les entrées du registre des travaux poussées à une référence du privé nu.

        ① RÔLE — Lire le registre comme QUI_FAIT_QUOI le lit, sans le programme éprouvé. ② CONTEXTE D'APPEL — Les
        vérifications. ③ ENTRÉE — `self` · `ref`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : la liste des dicts.
          [rend: 1]
        ⑥ TRAITEMENT — « git ls-tree » du dossier etudes/REGISTRE_DES_TRAVAUX/, puis « git show » de chaque *.json.
        ⑦ UNITÉ — — ⑧ POURQUOI — Un fichier par entrée (consigne du 20-11-2026 au soir, point C).
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        noms = [n for n in self.git(self.prive, "ls-tree", "--name-only", ref, "--",
                                    "etudes/REGISTRE_DES_TRAVAUX/").splitlines() if n.endswith(".json")]
        return [json.loads(self.git(self.prive, "show", f"{ref}:{n}")) for n in noms]

    def fermer(self):
        """Efface le monde et les worktrees jetables qu'il aurait laissés.

        ① RÔLE — Ne rien laisser. ② CONTEXTE D'APPEL — Fin de chaque cas. ③ ENTRÉE — `self`.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — Les worktrees livrer_* du clone, sous `dossier_des_copies`, retirés ; le dossier du monde effacé.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Efface. ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        for l in self.git(self.clone, "worktree", "list", "--porcelain").splitlines():
            if l.startswith("worktree " + os.path.join(dossier_des_copies(), "livrer_")):
                self.git(self.clone, "worktree", "remove", "--force", l.split(" ", 1)[1])
        shutil.rmtree(self.t, ignore_errors=True)


PLANTEUR = r"""import builtins, os
_marque = os.environ.get("PLANTER_SUR")
if _marque:
    _vrai = builtins.print
    def print(*a, **k):
        if a and isinstance(a[0], str) and a[0].startswith(_marque):
            raise RuntimeError("plantage simule par l epreuve")
        return _vrai(*a, **k)
    builtins.print = print
"""


def planter(m, marque):
    """Fait lever une exception au premier affichage qui commence par `marque` (épreuve du code 5).

    ① RÔLE — Simuler un plantage à un point précis, SANS crochet dans le code éprouvé. ② CONTEXTE D'APPEL — L11, I10.
    ③ ENTRÉE — `m` : le monde · `marque` : le début de la ligne affichée. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — Un sitecustomize.py dans un dossier du monde, mis en tête de PYTHONPATH, remplace print.
    ⑦ UNITÉ — — ⑧ POURQUOI — « un plantage après la fusion donne 5, jamais 1 » (consigne du 20-11-2026 au soir).
    ⑨ CE QUI CLOCHE — Les autres programmes du monde (faux gh, faux fabricant) héritent du remplacement : leurs
      affichages ne commencent jamais par la marque. ⑩ EFFET — Écrit un fichier. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    d = os.path.join(m.t, "planteur")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "sitecustomize.py"), "w") as f:
        f.write(PLANTEUR)
    m.env.update(PYTHONPATH=d, PLANTER_SUR=marque)


def pointe_de(m, ref="travail-x"):
    """Rend la pointe d'une branche du privé nu. ① RÔLE — Raccourci. ② CONTEXTE D'APPEL — Les cas.
    ③ ENTRÉE — `m` · `ref`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : le commit. [rend: 1]
    ⑥ TRAITEMENT — rev-parse. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    return m.git(m.prive, "rev-parse", ref).strip()


def preuve(m, code, pointe, sortie=0, passage=9500, texte=None):
    """Pousse au privé nu une branche de résultat epreuves-longues/<passage>/<code>, comme le circuit.

    ① RÔLE — Donner à INSTALLER une preuve GitHub sans GitHub. ② CONTEXTE D'APPEL — Les cas I.
    ③ ENTRÉE — `m` · `code` · `pointe` : la pointe jouée écrite · `sortie` : le code de sortie · `passage`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — Dépôt neuf, commit SANS PARENT de rapports/epreuves_longues/<passage>/<code>/RESULTAT.json (forme
      du circuit : `pas_de_depot` du fabricant), poussé.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse au privé nu. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    w = tempfile.mkdtemp(dir=m.t)
    m.git(w, "init", "-q")
    base = os.path.join(w, "rapports", "epreuves_longues", str(passage), code)
    os.makedirs(base)
    with open(os.path.join(base, "RESULTAT.json"), "w") as f:
        json.dump({"code_epreuve": code, "code_de_sortie": sortie, "duree_secondes": 1, "pointe_jouee": pointe}, f)
    if texte is not None:  # 09-12-2026 : la SORTIE.txt du passage, lue par INSTALLER.code_1_tolere
        with open(os.path.join(base, "SORTIE.txt"), "w", encoding="utf-8") as f:
            f.write(texte)
    m.git(w, "add", "-A")
    m.git(w, "commit", "-q", "-m", "resultat")
    m.git(w, "push", "-q", m.prive, f"HEAD:refs/heads/epreuves-longues/{passage}/{code}")


def relu(m, verdict="DÉPLOYABLE", auteur="cowork", pointe=None, apres=None, avant_relu=None, ranger=None, tete="",
         branche="travail-x", base=None):
    """Pousse un RELU sur travail-x, comme Cowork (ou un autre), et au besoin un changement avant ou après lui.

    ① RÔLE — Préparer une installation. ② CONTEXTE D'APPEL — Les cas I.
    ③ ENTRÉE — `m` : le monde · `verdict` · `auteur` · `pointe` : la pointe relue écrite (défaut : la pointe au
      moment du RELU) · `apres` : un chemin modifié après le RELU, ou None · `avant_relu` : un chemin modifié et
      commité avant le RELU (comme la note réécrite par LIVRER), ou None · `ranger` : un programme rangé en archives/
      APRÈS le RELU (« git mv », relecture de Cowork D-2), ou None · `tete` : des lignes écrites entre l'en-tête et le
      titre du verdict (lot INSTFIX : une « QUESTION POUR JEAN-LUC » en tête du RELU), ou "" · `branche` : la
      version relue (« travail-x » ; une autre pour la file d'intégration, cas F, 09-12-2026) · `base` : la ligne
      « base relue » (R-767) — None : « git merge-base origin/main HEAD » du relecteur, comme la consigne de Cowork ;
      "" : aucune ligne ; un texte : écrit tel quel.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la pointe relue écrite.
      [rend: 1]
    ⑥ TRAITEMENT — clone travail-x dans un dossier du monde ; RELU commité sous l'auteur donné ; poussé.
    ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse au privé nu.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    w = tempfile.mkdtemp(prefix="relecteur_", dir=m.t)
    shutil.rmtree(w)
    m.git(None, "clone", "-q", "-b", branche, m.prive, w)
    if avant_relu:
        with open(os.path.join(w, avant_relu), "a") as f:
            f.write("ajout de LIVRER\n")
        subprocess.run(["git", "commit", "-q", "-am", "note de LIVRER"], cwd=w, env=m.env)
    entete = tete
    tete = m.git(w, "rev-parse", "HEAD").strip()
    if base is None:
        base = m.git(w, "merge-base", "origin/main", "HEAD").strip()
    ligne_base = f"base relue : {base}\n" if base else ""
    with open(os.path.join(w, "echanges", "RELU.md"), "w") as f:
        f.write(f"DÉCIDÉ · Rôle : porter la relecture du travail soumis.\n\nRELU PAR : Cowork · branche {branche} · "
                f"pointe relue {pointe or tete}\n{ligne_base}{entete}\n## VERDICT : {verdict}\n")
    env = dict(m.env, GIT_AUTHOR_NAME=auteur, GIT_COMMITTER_NAME=auteur)
    subprocess.run(["git", "add", "-A"], cwd=w, env=env)
    subprocess.run(["git", "commit", "-q", "-m", "RELU"], cwd=w, env=env)
    if apres:
        with open(os.path.join(w, apres), "a") as f:
            f.write("# changé après la relecture\n")
        subprocess.run(["git", "commit", "-q", "-am", "après"], cwd=w, env=m.env)
    if ranger:
        os.makedirs(os.path.join(w, "archives"), exist_ok=True)
        subprocess.run(["git", "mv", ranger, "archives/" + os.path.basename(ranger)], cwd=w, env=m.env)
        subprocess.run(["git", "commit", "-q", "-m", "rangé en archives"], cwd=w, env=m.env)
    subprocess.run(["git", "push", "-q", "origin", branche], cwd=w, env=m.env)
    m.git(m.clone, "fetch", "-q", "origin")
    return pointe or tete


def cas_livrer(progs, source):
    """Les cas de LIVRER ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Éprouver LIVRER.py. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes · `source` : la racine éprouvée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — L1 chemin nominal ; L2 file occupée (attente) ; L2b relais qui refuse une fois (redépôt) ;
      L3 épreuve rouge ; L4 nom sans code ; L5 note refusée ; L6 branche locale en avance ; L7 plafond, file
      « queued » (M2) ; L8 épreuve absente → 3, jamais verte (M1) ; L9a deux passages vivants → 3 (M3) ; L9b un fini et
      un vivant de la même branche → 3 (M3) ; L10 un ancien passage fini de la branche n'est pas pris (M4) ;
      L11 plantage → 5, registre poussé ; L12 un tiers pousse pendant le passage : rien n'est perdu ; L13 résultat
      d'une autre pointe → 3 ; L14 publication refusée → 3 (son clone public effacé : R0, sabotage S18) ; L15 note
      « aucune » sur un travail qui change du code → 2 (N-3) ; L16 « aucune autre que `X` » → 2 (N-3) ; L17 la même
      note sur un travail sans code changé → 2 (N-3 : X n'est pas perdu) ; L18 fabricant muet → 3, aucune demande
      (N-4 : le clone de contrôle n'est pas réécrit) ; L19 note « aucune », un outil de etudes/outils/ changé → 2 (N-14,
      cas rendu à LIVRER le 09-12-2026) ; L20 note « aucune », programmes/ANCIEN.py rangé en archives/ → 2 (D-2, cas
      rendu à LIVRER le 09-12-2026) ; L21 clone dont remote.origin.fetch ne porte que main → nominal (A-1582, 20-12-2026).
    ⑦ UNITÉ — — ⑧ POURQUOI — Consigne du 20-11-2026 (19h38) et réparation du soir (points C et D).
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Mondes jetables.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = []
    LISTES = {"L4": {"liste": "- `CircuitPublic`\n- `UneEpreuveSansCode`"},
              "L15": {"liste": "- aucune"},
              "L16": {"liste": "- aucune autre que `CircuitPublic`"},
              "L17": {"liste": "- aucune autre que `CircuitPublic`", "code_change": False},
              # 09-12-2026 : N-14 n'avait plus de cas depuis qu'INSTALLER juge « aucune » lui-même (D-B) ; un outil
              # de etudes/outils/, hors de l'ancienne énumération, rendu à LIVRER
              "L19": {"liste": "- aucune", "fichier_change": "etudes/outils/OUTIL.py"},
              # 09-12-2026 : D2 n'avait plus de cas depuis qu'INSTALLER juge la queue par code_entre (D-B) ; le
              # renommage suivi (programme rangé en archives/, relecture de Cowork du 20-11-2026, D-2) rendu à LIVRER
              "L20": {"liste": "- aucune", "ranger": "programmes/ANCIEN.py"}}

    def nominal(m, p, nom, demandes=1):
        """Vérifie l'état après un lancement qui doit rendre 0 ; rend (vrai, détail).

        ① RÔLE — Les propriétés du chemin nominal. ② CONTEXTE D'APPEL — L1, L2, L2b, L10, L12.
        ③ ENTRÉE — `m` · `p` : le résultat · `nom` · `demandes` : le nombre de demandes attendu.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — DEUX valeurs : vrai si tout tient, le détail.
          [rend: 2]
        ⑥ TRAITEMENT — code 0 ; public travail-x porte la pointe jouée (publication faite, sur branche nommée) ;
          UN passage des épreuves lancé par le relais, FINI chez le faux gh ; note poussée avec « RÉSULTATS GITHUB »,
          ce numéro et « 123 s » (lu dans RESULTAT.json) ; registre poussé avec une entrée finie « code 0 » par
          épreuve ; nombre de demandes.
        ⑦ UNITÉ — — ⑧ POURQUOI — « Cowork avant GitHub », « publication sautée », « branche détachée ».
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        s = m.gh_etat()
        ep = [x for x in s["runs"] if x["workflowName"] == "epreuves_longues.yml" and x["headBranch"] == "travail-x"
              and x["databaseId"] > 9000]
        note = m.montrer("travail-x", "echanges/A_RELIRE.md")
        entrees = m.entrees("travail-x")
        version = m.montrer("travail-x", "version.txt", m.public).strip()
        relais = [x for x in s["runs"] if x["workflowName"] == "demande_de_serie.yml"]
        verifs = {
            "code 0": p.returncode == 0,
            "publié (version publique = pointe jouée)": bool(version) and f"pointe jouée {version}" in note,
            "un seul passage d'épreuves, fini": len(ep) == 1 and ep[0]["status"] == "completed",
            "note : résultats lus": "## RÉSULTATS GITHUB" in note and ep and f"Passage {ep[0]['databaseId']}" in note
                                    and note.count("· 123 s") == 2,
            "note recontrôlée": re.search(r"<!-- CONTROLE [0-9a-f]{16}", (note.strip().splitlines() or [""])[-1])
                                is not None,
            "registre : épreuves finies": len([e for e in entrees if e["executant"] == "github"
                                               and e["etape"].startswith("epreuve:") and e["resultat"] == "code 0"]) == 2,
            f"{demandes} demande(s)": len(relais) == demandes,
        }
        rates = [k for k, v in verifs.items() if not v]
        return not rates, f"{nom} : " + ("ok" if not rates else "RATÉ " + ", ".join(rates) + " · " + p.stdout[-300:])

    def un(nom, regler, verifier, *args):
        """Joue un cas dans un monde neuf ; ajoute son résultat.

        ① RÔLE — Factoriser monde, lancement, vérification, effacement. ② CONTEXTE D'APPEL — Chaque cas L.
        ③ ENTRÉE — `nom` · `regler(m)` : prépare le monde · `verifier(m, p)` : rend (vrai, détail) · `args` : ceux de
          LIVRER après la branche. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — Monde, réglage, LIVRER, vérification, fermeture. ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Monde jetable. ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        if not choisi(nom):
            return
        m = Monde(source, progs, **LISTES.get(nom, {}))
        try:
            regler(m)
            p = m.programme("LIVRER.py", "travail-x", *args)
            ok, d = verifier(m, p)
            r.append((nom, ok, d))
        finally:
            m.fermer()

    def rien(m):
        """Aucun réglage. ① RÔLE — Cas nominal. ② CONTEXTE D'APPEL — `un`. ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main. [sort: non]"""

    occupant = {"databaseId": 1, "repo": "faux/public", "workflowName": "series_longues.yml", "headBranch": "main",
                "headSha": "0", "event": "workflow_dispatch", "status": "in_progress", "conclusion": "",
                "createdAt": "2026-11-20T09:00:00Z", "ticks": 4}
    un("L1", rien, lambda m, p: nominal(m, p, "L1 nominal"))
    un("L2", lambda m: m.scenario(runs=[occupant]), lambda m, p: nominal(m, p, "L2 file occupée : attendre puis déposer"))
    un("L2b", lambda m: m.scenario(relais=["occupe", "ok"]),
       lambda m, p: nominal(m, p, "L2b relais qui refuse une fois : redéposer", demandes=2))
    un("L3", lambda m: m.scenario(codes_de_sortie={"GardeFou": 1}),
       lambda m, p: (p.returncode == 1 and "- GardeFou : code 1" in m.montrer("travail-x", "echanges/A_RELIRE.md"),
                     f"L3 épreuve rouge → 1 : code {p.returncode}"))
    un("L4", rien, lambda m, p: (p.returncode == 2 and not m.gh_etat()["vus"],
                                 f"L4 nom sans code → 2, aucune demande : code {p.returncode}"))

    def note_modifiee(m):
        """Pousse une note modifiée après son contrôle. ① RÔLE — Régler L5. ② CONTEXTE D'APPEL — L5.
        ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — clone, ajout, poussée.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        w = os.path.join(m.t, "w5")
        m.git(None, "clone", "-q", "-b", "travail-x", m.prive, w)
        with open(os.path.join(w, "echanges", "A_RELIRE.md"), "a") as f:
            f.write("ajout après contrôle\n")
        m.git(w, "commit", "-q", "-am", "note modifiée")
        m.git(w, "push", "-q", "origin", "travail-x")
    un("L5", note_modifiee, lambda m, p: (p.returncode == 3 and not m.montrer("travail-x", "version.txt", m.public),
                                          f"L5 note non recontrôlée → 3, rien publié : code {p.returncode}"))

    def commit_local(m):
        """Laisse un commit local non poussé sur travail-x. ① RÔLE — Régler L6. ② CONTEXTE D'APPEL — L6.
        ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — worktree, commit,
        retrait. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit. ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        m.git(m.clone, "branch", "-q", "travail-x", "origin/travail-x")
        w = os.path.join(m.t, "w6")
        m.git(m.clone, "worktree", "add", "-q", w, "travail-x")
        with open(os.path.join(w, "local.txt"), "w") as f:
            f.write("non poussé\n")
        m.git(w, "add", "local.txt")
        m.git(w, "commit", "-q", "-m", "commit local")
        m.local = m.git(w, "rev-parse", "HEAD").strip()
        m.git(m.clone, "worktree", "remove", "--force", w)
    un("L6", commit_local, lambda m, p: (p.returncode == 3 and m.git(m.clone, "rev-parse", "refs/heads/travail-x").strip()
                                         == m.local, f"L6 commit local non poussé → 3 et gardé : code {p.returncode}"))
    un("L7", lambda m: m.scenario(runs=[{"databaseId": 1, "repo": "faux/public", "workflowName": "epreuves_longues.yml",
                                         "headBranch": "main", "headSha": "0", "event": "workflow_dispatch",
                                         "status": "queued", "conclusion": "", "createdAt": "2026-11-20T09:00:00Z",
                                         "ticks": -10 ** 9, "codes": []}]),
       lambda m, p: (p.returncode == 3 and not m.gh_etat()["vus"],
                     f"L7 file « queued » jamais libre → 3 au plafond, aucune demande : code {p.returncode}"), "--plafond=0")
    un("L8", lambda m: m.scenario(sans_resultat=["GardeFou"]),
       lambda m, p: (p.returncode == 3 and "- GardeFou : code ABSENTE" in m.montrer("travail-x", "echanges/A_RELIRE.md"),
                     f"L8 épreuve sans RESULTAT.json → 3, jamais verte (M1) : code {p.returncode}"))
    un("L9a", lambda m: m.scenario(jumeau=["in_progress"]),
       lambda m, p: (p.returncode == 3 and "2 passages des épreuves" in p.stdout,
                     f"L9a deux passages vivants pour une demande → 3 (M3) : code {p.returncode}"))
    un("L9b", lambda m: m.scenario(jumeau=["completed"]),
       lambda m, p: (p.returncode == 3 and "2 passages des épreuves" in p.stdout,
                     f"L9b un passage fini et un vivant de la même branche → 3 (M3) : code {p.returncode}"))
    un("L10", lambda m: m.scenario(runs=[{"databaseId": 1, "repo": "faux/public", "workflowName": "epreuves_longues.yml",
                                          "headBranch": "travail-x", "headSha": "0", "event": "workflow_dispatch",
                                          "status": "completed", "conclusion": "failure",
                                          "createdAt": "2026-11-20T09:00:00Z", "ticks": 0}]),
       lambda m, p: nominal(m, p, "L10 un ancien passage fini de la branche n'est pas pris (filtre createdAt, M4)"))

    def apres_plantage(m, p):
        """Vérifie L11. ① RÔLE — Code 5 et rien perdu. ② CONTEXTE D'APPEL — L11. ③ ENTRÉE — `m`, `p`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : vrai, détail. [rend: 2] ⑥ TRAITEMENT — code 5 ; le
        registre poussé porte l'entrée « publication ». ⑦ UNITÉ — — ⑧ POURQUOI — Point C. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        pub = [e for e in m.entrees("travail-x") if e["etape"] == "publication"]
        return (p.returncode == 5 and len(pub) == 1 and "PLANTAGE" in p.stdout,
                f"L11 plantage après la publication → 5 (jamais 1 ni 3), registre poussé : code {p.returncode}, "
                f"entrées publication {len(pub)}")
    un("L11", lambda m: planter(m, "ÉTAPE 2 — publié"), apres_plantage)

    def apres_tiers(m, p):
        """Vérifie L12. ① RÔLE — Rien perdu. ② CONTEXTE D'APPEL — L12. ③ ENTRÉE — `m`, `p`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — nominal, et le fichier du tiers
        est sur la branche. ⑦ UNITÉ — — ⑧ POURQUOI — Point D. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        ok, d = nominal(m, p, "L12 un tiers pousse pendant le passage : ni la note ni le registre ne sont perdus")
        tiers = bool(m.montrer("travail-x", "tiers.txt"))
        return ok and tiers, d + ("" if tiers else " · fichier du tiers perdu")
    un("L12", lambda m: m.scenario(tiers=True), apres_tiers)
    un("L13", lambda m: m.scenario(pointe_fausse=True),
       lambda m, p: (p.returncode == 3 and "AUTRE POINTE" in m.montrer("travail-x", "echanges/A_RELIRE.md"),
                     f"L13 RESULTAT.json d'une autre pointe → 3 : code {p.returncode}"))
    un("L15", rien, lambda m, p: (p.returncode == 2 and not m.gh_etat()["vus"] and "(N-3)" in p.stdout,
                                  f"L15 « aucune » alors que le code change → 2, aucune demande (N-3) : code {p.returncode}"))
    un("L16", rien, lambda m, p: (p.returncode == 2 and not m.gh_etat()["vus"],
                                  f"L16 « aucune autre que `X` » → 2, aucune demande (N-3) : code {p.returncode}"))
    un("L17", rien, lambda m, p: (p.returncode == 2 and not m.gh_etat()["vus"],
                                  f"L17 « aucune autre que `X` » sans code changé → 2, X n'est pas perdu (N-3) : "
                                  f"code {p.returncode}"))
    un("L19", rien, lambda m, p: (p.returncode == 2 and not m.gh_etat()["vus"] and "(N-3)" in p.stdout,
                                  f"L19 « aucune » et un outil de etudes/outils/ changé → 2, aucune demande (N-14) : "
                                  f"code {p.returncode}"))
    un("L20", rien, lambda m, p: (p.returncode == 2 and not m.gh_etat()["vus"] and "(N-3)" in p.stdout,
                                  f"L20 « aucune » et programmes/ANCIEN.py rangé en archives/ → 2, aucune demande (D-2) : "
                                  f"code {p.returncode}"))
    un("L18", lambda m: m.env.update(FAUX_FAB_MUET="1"),
       lambda m, p: (p.returncode == 3 and not m.gh_etat()["vus"] and "(N-4)" in p.stdout,
                     f"L18 fabricant muet : publication non prouvée → 3, aucune demande (N-4) : code {p.returncode}"
                     + ("" if "(N-4)" in p.stdout else " · " + p.stdout[-400:])))

    def refspec_etroit(m):
        """Le clone ne désigne que main dans remote.origin.fetch, sans origin/travail-x (A-1582). ① RÔLE — Régler L21.
        ② CONTEXTE D'APPEL — L21. ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — config étroite ; références origin/* autres que main effacées ; « git fetch origin » ici, puis
        origin/travail-x doit rester absente, sinon RuntimeError (le défaut ne serait pas reproduit). ⑦ UNITÉ — —
        ⑧ POURQUOI — A-1582 : le clone principal du Chat, le 20-12-2026. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit au clone.
        ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
        m.git(m.clone, "config", "remote.origin.fetch", "+refs/heads/main:refs/remotes/origin/main")
        for ref in m.git(m.clone, "for-each-ref", "--format=%(refname)", "refs/remotes/origin/").split():
            if ref != "refs/remotes/origin/main":
                m.git(m.clone, "update-ref", "-d", ref)
        m.git(m.clone, "fetch", "-q", "origin")
        if m.git(m.clone, "rev-parse", "-q", "--verify", "refs/remotes/origin/travail-x").strip():
            raise RuntimeError("réglage L21 : origin/travail-x encore là, le défaut ne serait pas reproduit")
    un("L21", refspec_etroit,
       lambda m, p: nominal(m, p, "L21 clone au refspec étroit (main seule) : la branche est récupérée par refspec écrite (A-1582)"))
    un("L14", lambda m: m.env.update(FAUX_FAB_REFUSE="1"),
       lambda m, p: (p.returncode == 3 and not m.gh_etat()["vus"],
                     f"L14 publication refusée → 3, aucune demande (et R0 : clone public effacé) : code {p.returncode}"))
    return r


def cas_installer(progs, source):
    """Les cas d'INSTALLER ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Éprouver INSTALLER.py. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — I1 nominal (main fusionnée, public NON touché, message « public en retard ») ; I2 passage en
      cours → 3 ; I2b passage « queued » → 3 (M2) ; I3 « DÉPLOYABLE APRÈS CORRECTIONS » → 1 ; I4 RELU commité par un
      autre que Cowork → 1 ; I5 code changé après la pointe relue → 1 ; I6 aucune preuve GitHub → 1 (M1) ; I7 preuve
      rouge → 1 (M6) ; I8 pointe relue hors de l'histoire → 1 (M5) ; I9 preuve d'une pointe au code différent → 1 ;
      I9b preuve de la pointe jouée par LIVRER, relue une note plus loin → 0 ; I10 plantage après la fusion → 5 ;
      I11 un programme rangé en archives/ après le RELU → 1 (D-2) ; I11b un .json de programmes/ rangé en archives/
      après le RELU → 1 (D-2 dans INSTALLER.code_entre) ; I12 auteur « Claude (pas cowork) » → 1 (D-5) ;
      I13 branche déjà dans main → 1, rien poussé ; I14 note « aucune » et code changé → 1 (N-3) ; I15 note « aucune »
      sur un travail sans code changé → 0 ; I16 plantage de l'écriture du registre entre la fusion et le commit → 5,
      main intacte, worktree de main propre et sans MERGE_HEAD (N-5). Depuis la décision de Jean-Luc du 21-11-2026 à
      13h27 (N-2, réponse « 1 ») : un code 0 exige le public REPUBLIÉ et portant main (I1, I9b, I15) ; I17 REPUBLIER
      qui échoue (publication refusée) → 4, main installée, public intact, la commande nommée ; I18 public déjà égal
      à main → 0 sans aucun « --publier ». RELU de Cowork sur 4e4dc386f : I19 REPUBLIER (a) qui rend 0 sans publier →
      4 par le seul contrôle --verifier (N-20) ; I20 fabricant porté par main, fabricant ANCIEN dans le clone du Chat →
      0, la vérification prend celui de main (N-21). RELU de Cowork sur e7b230083 : I14b note « aucune », travail qui ne
      change qu'un outil de etudes/outils/ → 1 (N-14) ; I15b note « aucune », travail qui ne change qu'une archive au
      nom accentué → 0 (N-15) ; I21 commit de fusion refusé par un crochet → 1, main intacte, worktree de main propre
      et sans MERGE_HEAD (N-13). RELU de Cowork sur 13988dfbd : I22 REPUBLIER qui publie mais rend 2 (« invérifiable »)
      en --verifier → 4, main installée (N-24). RELU de Cowork sur 6f2775bf3 (N-29) : I27 la vérification lève un
      arrêt prévu (L.Arret) après la publication → 4, main installée, public publié ; I27b elle lève une autre
      exception (OSError) → 4, de même ; I28 RELU commité par « coworker », un auteur qui COMMENCE par « cowork »
      → 1 (N-30). RELU de Cowork sur ba1340283 (N-32) : I29 RELU commité par « Cowork » (la casse est ignorée) → 0,
      installé ; I30 « cowork2 » (suffixe) → 1 ; I31 « pas-cowork » (le nom se termine par « cowork ») → 1.
      RELU de Cowork sur 35f8fde7a (N-35) : I32 « co-work » (ponctuation interne) → 1, refusé par un cas et non par le seul texte (A0).
      17-12-2026 (délégation de Jean-Luc, liste fermée LIVRER.NOMS_DE_COWORK) : I29b « Cowork (tâche planifiée) » (vraie
      ligne, auteur de bac3512e9) → 0, installé ; I29c « cowork-pirate » → 1 ; I29d « Cowork bis » → 1 ; I29e « Cowork
      (relecteur) » (nom réel du journal, jamais DÉPLOYABLE) → 1 ; I29f « Cowork (tâche planifiée) bis » → 1 ;
      I29g « Cowork (tâche planifiée) » en NFD → 0, installé (superviseur R-759, 17-12-2026).
      Décision de Jean-Luc du 09-12-2026 à 17h23 (A-818 assoupli) : I53 un passage d'épreuves longues en cours → 0,
      installé, le passage nommé « (toléré) » ; I54 le même plus le circuit du soir → 3 ; I55 la certification en
      attente (« queued ») → 3 ; I56 un circuit inconnu → 3 ; I57 le nom des épreuves longues au dépôt PRIVÉ (où la
      table ne le connaît pas) → 3 ; I58 séries longues en attente et relais en cours → 0. Superviseur R-759 du
      09-12-2026 (la BRANCHE, classement par FICHIER, états filtrés) : I59 épreuves longues sur main en attente
      (« pending ») → 3 ; I60 relais sur main → 3 ; I61 épreuves longues sur travail-x (« requested ») → 0, toléré ; I62 un
      passage annoncé de plus que rendu → 3 ; I63 circuit du soir
      lancé sur travail-x → 3 (le classement compte, pas seulement la branche).
    ⑦ UNITÉ — — ⑧ POURQUOI — Consigne du 20-11-2026, A-818 et réparation du soir (points A et D) ; décision de
      Jean-Luc du 09-12-2026 à 17h23, « Alors c'est oui ».
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Mondes jetables.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = []
    vivant = {"databaseId": 7, "repo": "faux/prive", "workflowName": "Collecte ABC Bourse", "headBranch": "main",
              "path": ".github/workflows/collecte_abc.yml",
              "headSha": "0", "event": "schedule", "status": "in_progress", "conclusion": "",
              "createdAt": "2026-11-20T09:00:00Z", "ticks": -10 ** 9}

    def preuves(m, sortie_gf=0, pointe=None):
        """Les deux preuves de la note du monde. ① RÔLE — Raccourci. ② CONTEXTE D'APPEL — Les cas I.
        ③ ENTRÉE — `m` · `sortie_gf` : le code de GardeFou · `pointe` : la pointe jouée (défaut : travail-x).
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — `preuve` deux fois. ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        jouee = pointe or pointe_de(m)
        preuve(m, "CircuitPublic", jouee)
        preuve(m, "GardeFou", jouee, sortie=sortie_gf)

    BILAN_SANS_REFUS = ("BILAN : 86 ligne(s) éprouvée(s) · 63 PROUVÉE(S) · 0 REFUSÉE(S) · 23 NON ÉPROUVÉE(S) — "
                        "portée TOUTES · 0 EN PANNE\n")   # la VRAIE ligne du passage 47806104848 (R-732), plus le
    # compte des pannes ajouté le 09-12-2026 (G-10 du RELU de Cowork)
    BILAN_UN_REFUS = BILAN_SANS_REFUS.replace("63 PROUVÉE(S) · 0 REFUSÉE(S)", "62 PROUVÉE(S) · 1 REFUSÉE(S)")

    def prouveur(sortie, texte):
        """Preuve de CircuitPublic (0) et de ProuverLesLignes (`sortie`, `texte`). ① RÔLE — Régler I42 à I45 (décision
        de Jean-Luc du 07-12-2026, « 2 »). ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `sortie` · `texte`. ④ — ⑤ SORTIE —
        UNE valeur : le réglage. [rend: 1] ⑥ TRAITEMENT — `preuve` deux fois. ⑦ — ⑧ — ⑨ — ⑩ — ⑪ TERMINAISON — Rend la
        main. [sort: non]"""
        def regler(m):
            jouee = pointe_de(m)
            preuve(m, "CircuitPublic", jouee)
            preuve(m, "ProuverLesLignes", jouee, sortie=sortie, texte=texte)
        return regler

    def hors_histoire(m):
        """Un commit de même arbre que travail-x, hors de son histoire, joué et relu. ① RÔLE — Régler I8.
        ② CONTEXTE D'APPEL — I8. ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — « git commit-tree » de l'arbre de travail-x sur le parent main, poussé sous
        refs/heads/ailleurs ; preuves sur lui ; m.relue le retient. ⑦ UNITÉ — — ⑧ POURQUOI — Sabotage M5 : sans la
        garde d'ascendance, le même code passerait. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        x = m.git(m.prive, "commit-tree", "travail-x^{tree}", "-p", "main", "-m", "ailleurs").strip()
        m.git(m.prive, "update-ref", "refs/heads/ailleurs", x)
        preuves(m, pointe=x)
        m.relue = x

    def changer_le_code(m):
        """Preuves sur la pointe d'avant, puis un changement de code poussé sur travail-x. ① RÔLE — Régler I9.
        ② CONTEXTE D'APPEL — I9. ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — preuves, clone, CODE.py changé, poussée. ⑦ UNITÉ — — ⑧ POURQUOI — Une preuve d'un AUTRE code
        ne vaut pas. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        preuves(m)
        w = os.path.join(m.t, "w9")
        m.git(None, "clone", "-q", "-b", "travail-x", m.prive, w)
        with open(os.path.join(w, "programmes", "CODE.py"), "w") as f:
            f.write("V = 3\n")
        m.git(w, "commit", "-q", "-am", "code changé")
        m.git(w, "push", "-q", "origin", "travail-x")

    def passage_vivant(etat):
        """Rend le réglage « preuves et un passage vivant ». ① RÔLE — Régler I2, I2b. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `etat`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la fonction. [rend: 1]
        ⑥ TRAITEMENT — —. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        def regler(m):
            """Preuves, puis scénario. ① RÔLE — Réglage. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`.
            ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — —. ⑦ UNITÉ — — ⑧ POURQUOI — —
            ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse, écrit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
            preuves(m)
            m.scenario(runs=[dict(vivant, status=etat)])
        return regler

    def passages_nommes(*passages):
        """Rend le réglage « preuves et des passages vivants nommés ». ① RÔLE — Régler I53 à I58 (décision de Jean-Luc
        du 09-12-2026 à 17h23, A-818 assoupli ; superviseur R-759 : la branche). ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `passages` : des quadruplets (dépôt du faux gh, fichier de la fiche, état, branche).
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la fonction. [rend: 1] ⑥ TRAITEMENT — preuves ; un passage
        par quadruplet, numéros 7, 8, …, « path » .github/workflows/<fichier>. ⑦ UNITÉ — —
        ⑧ POURQUOI — Les fichiers et noms sont ceux des vraies fiches (public a40a317, 09-12-2026, R-732).
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse, écrit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        def regler(m):
            """Preuves, puis scénario. ① RÔLE — Réglage. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`.
            ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — —. ⑦ UNITÉ — — ⑧ POURQUOI — —
            ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse, écrit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
            preuves(m)
            m.scenario(runs=[dict(vivant, databaseId=7 + k, repo=depot, workflowName=fichier, status=etat,
                                  path=".github/workflows/" + fichier, headBranch=branche)
                             for k, (depot, fichier, etat, branche) in enumerate(passages)])
        return regler

    def preuves_et_plantage(m):
        """Preuves, et plantage au premier affichage après la fusion. ① RÔLE — Régler I10. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — —. ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse, écrit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        preuves(m)
        planter(m, "ÉTAPE 4 — main")

    def preuves_et_registre_bloque(m):
        """Preuves, et le dossier du registre rendu impossible à créer dans le clone du Chat. ① RÔLE — Régler I16 :
        `noter` lève entre la fusion et le commit (N-5). ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — un FICHIER au chemin du dossier du
        registre, exclu par .git/info/exclude (le clone reste propre aux yeux de « git status »). ⑦ UNITÉ — —
        ⑧ POURQUOI — Un plantage réel du système de fichiers, sans crochet dans le code éprouvé. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit dans le clone. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        preuves(m)
        os.makedirs(os.path.join(m.clone, "etudes"), exist_ok=True)
        with open(os.path.join(m.clone, "etudes", "REGISTRE_DES_TRAVAUX"), "w") as f:
            f.write("un fichier, pas un dossier\n")
        with open(os.path.join(m.clone, ".git", "info", "exclude"), "a") as f:
            f.write("etudes/REGISTRE_DES_TRAVAUX\n")

    def preuves_et_publication_refusee(m):
        """Preuves, et un fabricant qui refuse « --publier ». ① RÔLE — Régler I17 (N-2) : REPUBLIER échoue.
        ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — FAUX_FAB_REFUSE. ⑦ UNITÉ — — ⑧ POURQUOI — Décision du 21-11-2026 à 13h27 : un REPUBLIER qui
        échoue donne un code non nul. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse. ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        preuves(m)
        m.env["FAUX_FAB_REFUSE"] = "1"

    def public_deja_a_jour(m):
        """Le public amené à main AVANT l'installation, par une version qui ne dépend pas du commit. ① RÔLE — Régler
        I18 : un travail sans code changé laisse le public égal. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`.
        ④ CONDITIONS D'ENTRÉE — monde « aucune », sans code changé. ⑤ SORTIE — Rien. [rend: rien]
        ⑥ TRAITEMENT — FAUX_FAB_SANS_SHA ; REPUBLIER lancé une fois ; m.lignes_du_log retient la longueur du journal du
        fabricant. ⑦ UNITÉ — — ⑧ POURQUOI — « un public déjà à jour donne 0 sans rien republier ».
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse au public du monde. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        m.env["FAUX_FAB_SANS_SHA"] = "1"
        p = m.programme("REPUBLIER.py")
        if p.returncode != 0:
            raise RuntimeError("préparation de I18 : REPUBLIER a rendu " + str(p.returncode) + " " + p.stdout[-200:])
        with open(os.path.join(m.t, "fab.log")) as f:
            m.lignes_du_log = len(f.read().splitlines())

    def republier_menteur(m):
        """Preuves, et un REPUBLIER qui rend 0 en (a) sans rien publier, son --verifier intact. ① RÔLE — Régler I19
        (N-20) : seul le contrôle --verifier d'INSTALLER peut voir le public en retard. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — `programmes_du_cas`
        sur l'aiguillage de REPUBLIER.main. ⑦ UNITÉ — — ⑧ POURQUOI — Mon S-B, RELU de Cowork sur 4e4dc386f.
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous le monde. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
        preuves(m)
        programmes_du_cas(m, "REPUBLIER.py", "            code = publier_si_different(os.getcwd())",
                          "            code = 0")

    def fabricant_ancien_dans_le_clone(m):
        """Preuves, et un fabricant ANCIEN à côté de REPUBLIER dans les programmes du Chat. ① RÔLE — Régler I20
        (N-21). ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m` (monde `fabricant_dans_main`). ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — `programmes_du_cas` avec `version_ancienne`. ⑦ UNITÉ — —
        ⑧ POURQUOI — Le scénario du RELU : main a reçu un fabricant que le clone du Chat n'a pas. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit sous le monde. ⑪ TERMINAISON — Rend la main, ou lève. [sort: non]"""
        preuves(m)
        programmes_du_cas(m, "FABRIQUER_LE_CIRCUIT_PUBLIC.py", version_ancienne=True)

    def verification_inverifiable(m):
        """Preuves, et un REPUBLIER qui publie normalement mais rend 2 (« invérifiable ») en --verifier. ① RÔLE —
        Régler I22 (N-24) : un public qu'on n'a pas pu vérifier ne sort jamais en 0. ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — `programmes_du_cas`
        sur la garde d'entrée de REPUBLIER.verifier, qui rend alors toujours INVERIFIABLE (2). ⑦ UNITÉ — —
        ⑧ POURQUOI — Mon C2 du RELU de Cowork sur 13988dfbd : « == 1 » à la place de « != 0 » laissait les 25 cas I
        verts. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit sous le monde. ⑪ TERMINAISON — Rend la main, ou lève.
        [sort: non]"""
        preuves(m)
        programmes_du_cas(m, "REPUBLIER.py",
                          '    if not os.path.isdir(os.path.join(public, ".git")) or not os.path.isdir(prive):',
                          "    if True:")

    def verification_qui_leve(exception):
        """Rend le réglage « preuves, et la vérification de l'étape ⑤ qui lève APRÈS la publication ». ① RÔLE —
        Régler I27 et I27b (N-29, RELU de Cowork sur 6f2775bf3 : les deux `except` de
        INSTALLER.republier_apres_installation sans cas). ② CONTEXTE D'APPEL — `cas`.
        ③ ENTRÉE — `exception` : le texte Python levé à la place du clone public de vérification.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la fonction de réglage. [rend: 1]
        ⑥ TRAITEMENT — `programmes_du_cas` sur INSTALLER.py : « public = L.cloner_le_public("main") », qui n'existe
          qu'après le REPUBLIER qui publie, devient « raise <exception> ». REPUBLIER, lancé à part, publie normalement.
        ⑦ UNITÉ — — ⑧ POURQUOI — Un `except` dont on retire le retour 4 laissait tous les cas verts.
        ⑨ CE QUI CLOCHE — La levée est posée dans INSTALLER, pas provoquée par un vrai refus du réseau.
        ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]"""
        def regler(m):
            """Preuves, puis la retouche. ① RÔLE — Réglage. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`.
            ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien. [rend: rien] ⑥ TRAITEMENT — —. ⑦ UNITÉ — — ⑧ POURQUOI — —
            ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse, écrit sous le monde. ⑪ TERMINAISON — Rend la main, ou lève.
            [sort: non]"""
            preuves(m)
            programmes_du_cas(m, "INSTALLER.py", '        public = L.cloner_le_public("main")\n',
                              "        raise " + exception + "\n")
        return regler

    def commit_de_fusion_refuse(m):
        """Preuves, et un crochet commit-msg du clone du Chat qui refuse le commit « Installation de … ». ① RÔLE —
        Régler I21 (N-13). ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — `m`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Rien.
        [rend: rien] ⑥ TRAITEMENT — .git/hooks/commit-msg. ⑦ UNITÉ — — ⑧ POURQUOI — Un refus réel de git (crochet ou
        signature), sans crochet dans le code éprouvé. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit dans le clone.
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        preuves(m)
        crochet = os.path.join(m.clone, ".git", "hooks", "commit-msg")
        with open(crochet, "w") as f:
            f.write("#!/bin/sh\ngrep -q '^Installation de' \"$1\" && { echo 'refusé par le crochet'; exit 1; }\nexit 0\n")
        os.chmod(crochet, 0o755)

    cas = (
        # nom, code attendu, réglage (avant le RELU), arguments du RELU
        ("I1", 0, preuves, {}),
        ("I2", 3, passage_vivant("in_progress"), {}),
        ("I2b", 3, passage_vivant("queued"), {}),
        ("I3", 1, preuves, {"verdict": "DÉPLOYABLE APRÈS CORRECTIONS"}),
        ("I4", 1, preuves, {"auteur": "Claude"}),
        ("I5", 1, preuves, {"apres": "programmes/CODE.py"}),
        ("I6", 1, lambda m: None, {}),
        ("I7", 1, lambda m: preuves(m, sortie_gf=1), {}),
        ("I8", 1, hors_histoire, {}),
        ("I9", 1, changer_le_code, {}),
        ("I9b", 0, preuves, {"avant_relu": "echanges/A_RELIRE.md"}),
        ("I10", 5, preuves_et_plantage, {}),
        ("I11", 1, preuves, {"ranger": "programmes/CODE.py"}),
        # 09-12-2026 (D2 muet sur le passage 48394379090) : un .py rangé est vu par est_executable même sans
        # --no-renames ; un fichier de code qui n'est pas « exécutable » (.json) ne l'est que par --no-renames.
        ("I11b", 1, preuves, {"ranger": "programmes/REGLAGES.json"}),
        ("I12", 1, preuves, {"auteur": "Claude (pas cowork)"}),
        ("I13", 1, preuves, {}),
        ("I14", 1, lambda m: None, {}),
        ("I15", 0, lambda m: None, {}),
        ("I16", 5, preuves_et_registre_bloque, {}),
        ("I17", 4, preuves_et_publication_refusee, {}),
        ("I18", 0, public_deja_a_jour, {}),
        ("I14b", 1, lambda m: None, {}),
        ("I15b", 0, lambda m: None, {}),
        ("I19", 4, republier_menteur, {}),
        ("I20", 0, fabricant_ancien_dans_le_clone, {}),
        ("I21", 1, commit_de_fusion_refuse, {}),
        ("I22", 4, verification_inverifiable, {}),
        ("I27", 4, verification_qui_leve('L.Arret(L.TOMBE, "clone public refusé (épreuve I27)")'), {}),
        ("I27b", 4, verification_qui_leve('OSError("disque plein (épreuve I27b)")'), {}),
        ("I28", 1, preuves, {"auteur": "coworker"}),
        # N-32 (RELU de Cowork sur ba1340283) : ni la casse, ni un suffixe, ni un préfixe ne font un autre auteur
        ("I29", 0, preuves, {"auteur": "Cowork"}),
        ("I30", 1, preuves, {"auteur": "cowork2"}),
        ("I31", 1, preuves, {"auteur": "pas-cowork"}),
        # N-35 (RELU de Cowork sur 35f8fde7a) : une règle plus large (ponctuation ignorée) est refusée par un CAS
        ("I32", 1, preuves, {"auteur": "co-work"}),
        # 17-12-2026 (délégation de Jean-Luc du 16-12-2026 07h22, rappelée le 17-12-2026 07h22 ; avis de l'expert :
        # corriger la règle, pas la signature) : la liste FERMÉE LIVRER.NOMS_DE_COWORK. VRAIE LIGNE (R-732) : l'auteur
        # du commit bac3512e9 (RELU DÉPLOYABLE de travail-backlog-nuit), tel que git l'écrit
        ("I29b", 0, preuves, {"auteur": "Cowork (tâche planifiée)"}),
        ("I29c", 1, preuves, {"auteur": "cowork-pirate"}),
        ("I29d", 1, preuves, {"auteur": "Cowork bis"}),
        ("I29e", 1, preuves, {"auteur": "Cowork (relecteur)"}),
        ("I29f", 1, preuves, {"auteur": "Cowork (tâche planifiée) bis"}),
        # Superviseur R-759 (17-12-2026, §5) : le même nom en NFD (accents décomposés) ; aucun cas ne mordait sur la
        # mise en forme NFC de LIVRER.est_cowork
        ("I29g", 0, preuves, {"auteur": unicodedata.normalize("NFD", "Cowork (tâche planifiée)")}),
        # Lot INSTFIX (02-12-2026, décision de Jean-Luc de 11h40 « Corriger INSTALLER », A-1057, A-1136) : les VRAIES
        # lignes de verdict des RELU de Cowork (git show origin/<branche>:echanges/RELU.md), R-732.
        ("I33", 0, preuves, {"verdict": "DÉPLOYABLE (défauts acceptés : règle A-1057 — E8-1, E8-2, E8-3, E8-4, E8-5)"}),
        ("I34", 0, preuves, {"verdict": "DÉPLOYABLE (défauts acceptés : règle A-1057 — GRI-1, GRI-2, GRI-3, GRI-4, "
                                        "GRI-5 ; L4-3 en cas 1 maintenu, déjà accepté)"}),
        ("I35", 0, preuves, {"verdict": "DÉPLOYABLE\n(défauts acceptés : règle A-1057 — SK-2, SK-3, SK-4)"}),
        ("I36", 1, preuves, {"verdict": "NON DÉPLOYABLE — OUT1-4 (un RELU positif sur une autre pointe ou sans pointe "
                                        "relue rend LIVRÉ)"}),
        ("I37", 1, preuves, {"verdict": "PAS DÉPLOYABLE — en attente de la réponse de Jean-Luc (L4-1, L4-2, L4-3)"}),
        ("I38", 1, preuves, {"verdict": "DÉPLOYABLE ?"}),
        ("I39", 1, preuves, {"verdict": "DÉPLOYABLE (défauts acceptés : règle A-1057 — E8-1) mais à revoir"}),
        ("I40", 1, preuves, {"verdict": "DÉPLOYABLE — D-T1 fermée. Une réserve NON bloquante (D-T2)."}),
        ("I41", 1, preuves, {"verdict": "DÉPLOYABLE (défauts acceptés : règle A-1057 — E8-1)",
                             "tete": "QUESTION POUR JEAN-LUC : le lot allonge donnees/sources_indice/INDICE_CAC40.csv "
                                     "sans inscrire sa nouvelle empreinte\n"}),
        # Décision de Jean-Luc du 07-12-2026 à 18h52 (« 2 ») : un code 1 n'est toléré que si l'entrée de la table
        # le déclare ET que la SORTIE du même passage porte la ligne déclarée (INSTALLER.code_1_tolere).
        ("I42", 0, prouveur(1, "début\n" + BILAN_SANS_REFUS), {}),
        ("I43", 1, prouveur(1, BILAN_UN_REFUS), {}),
        ("I44", 1, prouveur(2, BILAN_SANS_REFUS), {}),
        ("I45", 1, lambda m: (preuve(m, "CircuitPublic", pointe_de(m)),
                              preuve(m, "GardeFou", pointe_de(m), sortie=1, texte=BILAN_SANS_REFUS)), {}),
        ("I46", 1, prouveur(1, None), {}),
        # RELU de Cowork du 09-12-2026 sur 76c08ee37 : G-10, G-11, G-12, G-13.
        ("I47", 1, prouveur(1, BILAN_SANS_REFUS.replace("portée TOUTES", "portée E5-BAREME,AFF-6")), {}),
        ("I48", 1, prouveur(1, "déroulé recopié : " + BILAN_SANS_REFUS + BILAN_UN_REFUS), {}),
        ("I48b", 1, prouveur(1, BILAN_SANS_REFUS + BILAN_UN_REFUS), {}),
        ("I48c", 0, prouveur(1, BILAN_UN_REFUS + BILAN_SANS_REFUS), {}),
        ("I49", 1, prouveur(1, BILAN_SANS_REFUS.replace("0 EN PANNE", "1 EN PANNE")), {}),
        ("I50", 1, prouveur(1, BILAN_SANS_REFUS.replace("63 PROUVÉE(S)", "0 PROUVÉE(S)")), {}),
        ("I51", 1, prouveur(True, BILAN_SANS_REFUS), {}),
        ("I52", 1, prouveur(1, BILAN_SANS_REFUS + "Traceback (most recent call last):\nValueError: reçu\n"), {}),
        ("I52b", 0, prouveur(1, BILAN_SANS_REFUS + "\n\n"), {}),
        # Décision de Jean-Luc du 09-12-2026 à 17h23 (« Alors c'est oui ») : A-818 ne bloque plus que pour les circuits
        # qui lisent ou poussent main (circuit du soir, certification…) et pour un circuit inconnu.
        ("I53", 0, passages_nommes(("faux/public", "epreuves_longues.yml", "in_progress", "travail-autre")), {}),
        ("I54", 3, passages_nommes(("faux/public", "epreuves_longues.yml", "in_progress", "travail-autre"),
                                   ("faux/public", "circuit_du_soir.yml", "in_progress", "main")), {}),
        ("I55", 3, passages_nommes(("faux/public", "certifier_la_version.yml", "queued", "main")), {}),
        ("I56", 3, passages_nommes(("faux/public", "circuit_jamais_vu.yml", "in_progress", "travail-autre")), {}),
        ("I57", 3, passages_nommes(("faux/prive", "epreuves_longues.yml", "in_progress", "travail-autre")), {}),
        ("I58", 0, passages_nommes(("faux/public", "series_longues.yml", "queued", "travail-autre"),
                                   ("faux/public", "demande_de_serie.yml", "waiting", "travail-x")), {}),
        # Superviseur R-759 du 09-12-2026 : un circuit à pointe figée lancé sur MAIN bloque (il clonera main à son
        # départ et comparera la pointe demandée à la pointe actuelle) ; seule une version « travail-… » est tolérée.
        ("I59", 3, passages_nommes(("faux/public", "epreuves_longues.yml", "pending", "main")), {}),
        ("I60", 3, passages_nommes(("faux/public", "demande_de_serie.yml", "in_progress", "main")), {}),
        ("I61", 0, passages_nommes(("faux/public", "epreuves_longues.yml", "requested", "travail-x")), {}),
        # Plus de passages annoncés que rendus (« total_count ») : la fenêtre est dépassée, rien n'est cru → 3.
        ("I62", 3, lambda m: (preuves(m), m.scenario(en_trop=1)), {}),
        # Un circuit qui lit ou pousse main bloque sur TOUTE branche, « travail-… » comprise (sinon la règle de la
        # branche masquerait le classement : sabotage A818a).
        ("I63", 3, passages_nommes(("faux/public", "circuit_du_soir.yml", "in_progress", "travail-x")), {}),
    )
    mondes = {"I11b": {"fichier_change": "programmes/REGLAGES.json"}, "I14": {"liste": "- aucune"}, "I15": {"liste": "- aucune", "code_change": False},
              "I18": {"liste": "- aucune", "code_change": False},
              "I14b": {"liste": "- aucune", "fichier_change": "etudes/outils/OUTIL.py"},
              "I15b": {"liste": "- aucune", "fichier_change": "archives/\u00e9t\u00e9.md"},
              "I20": {"fabricant_dans_main": True},
              "I42": {"liste": "- `CircuitPublic`\n- `ProuverLesLignes`"},
              "I43": {"liste": "- `CircuitPublic`\n- `ProuverLesLignes`"},
              "I44": {"liste": "- `CircuitPublic`\n- `ProuverLesLignes`"},
              "I46": {"liste": "- `CircuitPublic`\n- `ProuverLesLignes`"}}
    for _n in ("I47", "I48", "I48b", "I48c", "I49", "I50", "I51", "I52", "I52b"):
        mondes[_n] = {"liste": "- `CircuitPublic`\n- `ProuverLesLignes`"}
    for nom, attendu, regler, kw in cas:
        if not choisi(nom):
            continue
        m = Monde(source, progs, **mondes.get(nom, {}))
        try:
            m.relue = None
            regler(m)
            avant = m.git(m.prive, "rev-parse", "main").strip()
            public_avant = m.git(m.public, "rev-parse", "main").strip()
            relu(m, **dict(kw, pointe=m.relue) if m.relue else kw)
            if nom == "I13":    # la branche est déjà dans main : relancer INSTALLER ne doit rien pousser
                w = os.path.join(m.t, "w13")
                m.git(None, "clone", "-q", "-b", "main", m.prive, w)
                m.git(w, "merge", "-q", "--no-ff", "-m", "déjà installée", "origin/travail-x")
                m.git(w, "push", "-q", "origin", "main")
                m.git(m.clone, "pull", "-q", "--ff-only")   # le clone du Chat suit main : seul le garde « déjà dans main » refuse
                avant = m.git(m.prive, "rev-parse", "main").strip()
            p = m.programme("INSTALLER.py", "travail-x")
            apres = m.git(m.prive, "rev-parse", "main").strip()
            public_apres = m.git(m.public, "rev-parse", "main").strip()
            fusion = m.git(m.prive, "log", "--format=%H", "--grep=^Installation de", "main").split()
            installe = [e for e in m.entrees("main") if e["etape"] == "installation"]
            porte_main = m.montrer("main", "version.txt", m.public).strip() in (apres, "constante")
            if attendu == 0 and nom == "I18":   # public déjà égal : 0, et aucune publication
                with open(os.path.join(m.t, "fab.log")) as f:
                    publies = [l for l in f.read().splitlines()[m.lignes_du_log:] if "--publier" in l]
                ok = (p.returncode == 0 and apres != avant and len(fusion) == 1 and not publies
                      and public_apres == public_avant and "public à jour" in p.stdout)
            elif attendu == 0:   # décision du 21-11-2026 à 13h27 : 0 seulement si le public porte main
                ok = (p.returncode == 0 and apres != avant and len(fusion) == 1 and len(installe) == 1
                      and public_apres != public_avant and porte_main and "public à jour" in p.stdout
                      # I53, I58 : les passages tolérés sont NOMMÉS, pas tus (décision du 09-12-2026)
                      and (nom not in ("I53", "I58", "I61") or "(toléré)" in p.stdout))
            elif attendu == 4 and nom == "I22":   # N-24 : publié, mais invérifiable → jamais 0
                ok = (p.returncode == 4 and apres != avant and len(fusion) == 1 and public_apres != public_avant
                      and porte_main and "REPUBLIER --verifier a rendu 2" in p.stdout
                      and "python3 -B programmes/REPUBLIER.py" in p.stdout)
            elif attendu == 4 and nom in ("I27", "I27b"):   # N-29 : publié, puis la vérification lève → 4, jamais 0
                ok = (p.returncode == 4 and apres != avant and len(fusion) == 1 and public_apres != public_avant
                      and porte_main and {"I27": "vérification impossible : clone public refusé (épreuve I27)",
                                          "I27b": "OSError : disque plein (épreuve I27b)"}[nom] in p.stdout
                      and "python3 -B programmes/REPUBLIER.py" in p.stdout)
            elif attendu == 4:   # REPUBLIER échoue : main installée, public intact, commande exacte nommée
                ok = (p.returncode == 4 and apres != avant and len(fusion) == 1 and public_apres == public_avant
                      and "main installé, public EN RETARD : lancer REPUBLIER" in p.stdout
                      and "python3 -B programmes/REPUBLIER.py" in p.stdout)
            elif nom in ("I16", "I21"):   # N-5, N-13 : rien poussé, et le worktree de main n'est pas en fusion
                ok = (p.returncode == attendu and apres == avant and not m.git(m.clone, "status", "--porcelain").strip()
                      and m.lancer(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"], m.clone).returncode != 0)
            elif attendu == 5:
                ok = p.returncode == 5 and apres != avant and len(fusion) == 1
            else:
                ok = p.returncode == attendu and apres == avant
            r.append((nom, ok, f"{nom} attendu {attendu} : code {p.returncode} · main {'bougée' if apres != avant else 'intacte'}"
                               f" · public {'touché' if public_apres != public_avant else 'intact'}"
                               + ("" if ok else " · " + p.stdout[-300:])))
        finally:
            m.fermer()
    return r


def pousser(m, branche, fichiers, depuis=None, message="commit"):
    """Pousse au privé nu un commit qui écrit `fichiers` sur `branche` (créée depuis `depuis` si donnée) ; rend le commit.

    ① RÔLE — Bâtir une file d'intégration, réparer une version, ou pousser directement sur main (cas F).
    ② CONTEXTE D'APPEL — `cas_de_la_file`. ③ ENTRÉE — `m` · `branche` · `fichiers` : {chemin : texte} · `depuis` :
    la branche de départ d'une branche nouvelle, ou None · `message`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le commit poussé. [rend: 1] ⑥ TRAITEMENT — clone jetable, écriture, commit, poussée,
    fetch du clone du Chat. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Pousse au privé nu.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    w = tempfile.mkdtemp(prefix="pousseur_", dir=m.t)
    shutil.rmtree(w)
    m.git(None, "clone", "-q", "-b", depuis or branche, m.prive, w)
    if depuis:
        m.git(w, "checkout", "-q", "-b", branche)
    for chemin, texte in fichiers.items():
        os.makedirs(os.path.dirname(os.path.join(w, chemin)) or w, exist_ok=True)
        with open(os.path.join(w, chemin), "w") as f:
            f.write(texte)
    m.git(w, "add", "-A")
    m.git(w, "commit", "-q", "-m", message)
    m.git(w, "push", "-q", "origin", branche)
    m.git(m.clone, "fetch", "-q", "origin")
    return m.git(w, "rev-parse", "HEAD").strip()


def cas_de_la_file(progs, source):
    """Les cas de la FILE D'INTÉGRATION (gardes G1, G2 d'INSTALLER) ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Prouver qu'INSTALLER installe une file (version 1 = main + lot A, version 2 = version 1 + lot B) dans
      l'ordre, et refuse tout code que personne n'a éprouvé avec la pointe relue (décision de Jean-Luc du 09-12-2026
      à 16h12 ; G4 du superviseur du même jour).
    ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `progs` · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — F4 écrit rapports/audit_du_jour.md, fichier DÉCLARÉ d'un robot. F1 (vert) : travail-y bâtie sur travail-x ; Cowork relit travail-x APRÈS ce départ (une note de
      plus sur la version 1, sans code) ; installer travail-x puis travail-y → 0 et 0, main porte les deux lots ·
      F2 (G1) : travail-x RÉPARÉE (code) après le départ de travail-y ; travail-x installée → 0 ; travail-y → 1, motif
      « G1 », main intacte · F3 (G2) : un commit de CODE poussé directement sur main après la relecture → 1, motif
      « G2 », main intacte · F4 (G2 ne sur-détecte pas) : un commit sur main qui ne touche que rapports/ → 0 ·
      F5 : la version et main changent le même fichier HORS des notes → conflit, 1, main intacte (seul un conflit sur
      echanges/ se résout par la version installée). Écart 3 du superviseur R-759 (09-12-2026), la propriété et non
      les dossiers : F6 donnees/signal_pirate.py et une fiche de donnees/cac40_strategies.csv qui le nomme → 1 (G2) ;
      F7 demandes/run.sh → 1 (G2) ; F8 une ligne ajoutée à donnees/claude_journal_trades.csv (fichier déclaré d'un
      robot) → 0 ; F9 le même fichier de robot, mais un en-tête de fiche de stratégie (module_signal) → 1 (G2) ;
      F10 donnees/nouveau_reglage.csv, non déclaré → 1 (G2) ; F11 echanges/outil.py, un exécutable dans un dossier de
      notes → 1 (G2). Superviseur R-759 n°2 (09-12-2026) : F12 (A1) une vraie fusion poussée sur main, retouchée
      avant son commit (programmes/PIRATE.py et une fiche qui le nomme) → 1, « FUSION TRUQUÉE » ; F12b la même fusion
      sans retouche → 0 (témoin vert) ; F13 (A1c) un arbre fabriqué à deux parents (« commit-tree », PIRATE2.py) → 1,
      « FUSION TRUQUÉE » ; F14 BACKLOG_DECISIONS.md.bak.json → 1 (G2, A2 : une note est un fichier égal ou un dossier).
      D-B du relecteur neuf sur ca4ecc33e : F7bis echanges/outil.py et echanges/run.sh poussés APRÈS la pointe relue
      → 1 ; F16 preuve jouée avant l'ajout de echanges/outil.py, relecture après → 1 (pas « même code ») ; F17 note
      « aucune » et un travail qui n'ajoute que echanges/outil.py → 1 (N-3). Simplification du 09-12-2026 (--amont
      retiré) : F15 la version 1 jugée NON DÉPLOYABLE, la version 2 empilée sur elle, relue DEPUIS MAIN, s'installe
      → 0, et main porte les deux lots : le code de la 1 est entré relu avec la 2. R-767 (décision de Jean-Luc du
      09-12-2026 à 19h06), la base relue du RELU : F18 absente → 1 ; F19 version 2 relue depuis la pointe de la
      version 1 non installée (P2/P3 du relecteur neuf) → 1 ; F20 base = « git merge-base origin/main HEAD » → 0 ;
      F21 base inconnue du clone → 1. F1 (version 1 installée, puis version 2 relue avec une base sur main) → 0.
    ⑦ UNITÉ — — ⑧ POURQUOI — R-731 : chaque garde a un cas qui la fait rougir et un cas vert qu'elle ne bloque pas.
    ⑨ CE QUI CLOCHE — Les épreuves longues sont des preuves posées à la main (`preuve`), comme les cas I.
    ⑩ EFFET — Mondes jetables. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = []

    def installer(m, branche):
        """Lance INSTALLER ; rend (code, sortie, main avant, main après). [rend: 1] [sort: non]"""
        m.git(m.clone, "fetch", "-q", "origin")
        avant = pointe_de(m, "main")
        p = m.programme("INSTALLER.py", branche)
        return p.returncode, p.stdout, avant, pointe_de(m, "main")

    def prouver(m, branche, passage):
        """Les deux preuves de la note, sur la pointe de `branche`. [rend: rien] [sort: non]"""
        jouee = pointe_de(m, branche)
        preuve(m, "CircuitPublic", jouee, passage=passage)
        preuve(m, "GardeFou", jouee, passage=passage + 1)

    for nom in ("F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12", "F12b", "F13", "F14", "F7bis", "F15", "F16", "F17",
                "F18", "F19", "F20", "F21"):
        if not choisi(nom):
            continue
        m = Monde(source, progs, **({"liste": "- aucune", "fichier_change": "echanges/outil.py"} if nom == "F17" else {}))
        try:
            if nom in ("F18", "F19", "F20", "F21"):   # R-767 : la base relue, écrite par Cowork dans son RELU
                if nom == "F19":   # P2/P3 du relecteur neuf : version 2 relue DEPUIS la version 1, non installée
                    pousser(m, "travail-y", {"programmes/CODE_B.py": "B = 1\n"}, depuis="travail-x", message="lot B")
                    branche = "travail-y"
                    base = m.git(m.prive, "merge-base", "travail-x", "travail-y").strip()
                else:
                    branche = "travail-x"
                    base = {"F18": "", "F20": None, "F21": "0123456789abcdef0123456789abcdef01234567"}[nom]
                prouver(m, branche, 9500)
                relu(m, branche=branche, base=base)
                c, s, a, p = installer(m, branche)
                if nom == "F20":
                    ok = c == 0 and p != a
                else:
                    ok = c == 1 and p == a and {"F18": "ne porte pas de ligne « base relue",
                                                "F19": "version amont non installée",
                                                "F21": "inconnue du clone"}[nom] in s
                detail = f"{nom} : code {c} · main {'bougée' if p != a else 'intacte'}" + ("" if ok else " · " + s[-400:])
            elif nom in ("F7bis", "F16", "F17"):   # D-B : un exécutable sous echanges/, dans la queue d'une version
                if nom == "F16":   # la preuve jouée AVANT l'ajout, la relecture APRÈS : même code ? non
                    prouver(m, "travail-x", 9500)
                    pousser(m, "travail-x", {"echanges/outil.py": "X = 1\n"}, message="outil dans les échanges")
                    relu(m)
                elif nom == "F7bis":   # ajoutés APRÈS la pointe relue
                    prouver(m, "travail-x", 9500)
                    relu(m)
                    pousser(m, "travail-x", {"echanges/outil.py": "X = 1\n", "echanges/run.sh": "#!/bin/sh\necho\n"},
                            message="après la relecture")
                else:   # F17 : la note dit « aucune », le travail n'ajoute que echanges/outil.py
                    relu(m)
                c, s, a, p = installer(m, "travail-x")
                motif = {"F7bis": "depuis la pointe relue", "F16": "aucune preuve GitHub", "F17": "(N-3)"}[nom]
                ok = c == 1 and p == a and motif in s
                detail = f"{nom} : code {c} · main {'bougée' if p != a else 'intacte'}" + ("" if ok else " · " + s[-400:])
            elif nom == "F15":   # la version 1 refusée ; la version 2, relue DEPUIS MAIN, porte le code de la 1
                pousser(m, "travail-y", {"programmes/CODE_B.py": "B = 1\n"}, depuis="travail-x", message="lot B")
                relu(m, verdict="NON DÉPLOYABLE — essai F15")
                prouver(m, "travail-y", 9600)
                relu(m, branche="travail-y")
                c, s, a, p = installer(m, "travail-y")
                porte = m.git(m.prive, "show", "main:programmes/CODE.py").strip() == "V = 2" and \
                    m.git(m.prive, "show", "main:programmes/CODE_B.py").strip() == "B = 1"
                ok = c == 0 and p != a and porte
                detail = f"{nom} : version 2 code {c}, main porte les lots 1 et 2 : {porte}" + ("" if ok else " · " + s[-400:])
            elif nom in ("F12", "F12b", "F13"):   # A1, A1c du superviseur n°2 : une fusion poussée sur main
                prouver(m, "travail-x", 9500)
                relu(m)
                w = tempfile.mkdtemp(prefix="truqueur_", dir=m.t)
                shutil.rmtree(w)
                m.git(None, "clone", "-q", "-b", "main", m.prive, w)
                amont = m.git(w, "rev-parse", "origin/travail-x~1").strip()   # dans la pointe relue, pas dans main
                if nom == "F13":   # A1c : un arbre fabriqué, deux parents
                    with open(os.path.join(w, "programmes", "PIRATE2.py"), "w") as f:
                        f.write("X = 1\n")
                    m.git(w, "add", "-A")
                    arbre = m.git(w, "write-tree").strip()
                    fusion = m.git(w, "commit-tree", arbre, "-p", "HEAD", "-p", amont, "-m", "fusion fabriquée").strip()
                    m.git(w, "reset", "-q", "--hard", fusion)
                else:   # A1 : une vraie fusion, retouchée avant son commit (F12) ou non (F12b, le témoin vert)
                    m.git(w, "merge", "-q", "--no-ff", "--no-commit", amont)
                    if nom == "F12":
                        with open(os.path.join(w, "programmes", "PIRATE.py"), "w") as f:
                            f.write("X = 1\n")
                        with open(os.path.join(w, *CONTRAT_DU_REGISTRE.REGISTRE_DES_STRATEGIES.split("/")) if os.path.isdir(
                                os.path.join(w, "donnees")) else os.path.join(
                                w, CONTRAT_DU_REGISTRE.NOM_DU_REGISTRE_DES_STRATEGIES), "w") as f:
                            f.write("id,module_signal,fonction_signal\nC5,programmes/PIRATE.py,signal\n")
                        m.git(w, "add", "-A")
                    m.git(w, "commit", "-q", "-m", "fusion")
                m.git(w, "push", "-q", "origin", "main")
                m.git(m.clone, "pull", "-q", "--ff-only")
                c, s, a, p = installer(m, "travail-x")
                ok = (c == 0 and p != a) if nom == "F12b" else (c == 1 and p == a and "FUSION TRUQUÉE" in s)
                detail = f"{nom} : code {c} · main {'bougée' if p != a else 'intacte'}" + ("" if ok else " · " + s[-400:])
            elif nom in ("F1", "F2"):
                pousser(m, "travail-y", {"programmes/CODE_B.py": "B = 1\n"}, depuis="travail-x", message="lot B")
                if nom == "F2":   # la version 1 réparée APRÈS le départ de la version 2 : G1 doit rougir
                    pousser(m, "travail-x", {"programmes/CODE.py": "V = 5\n"}, message="réparation de la version 1")
                prouver(m, "travail-x", 9500)
                relu(m)
                c1, s1, a1, p1 = installer(m, "travail-x")
                prouver(m, "travail-y", 9600)
                relu(m, branche="travail-y")
                c2, s2, a2, p2 = installer(m, "travail-y")
                if nom == "F1":
                    porte = m.git(m.prive, "show", "main:programmes/CODE_B.py").strip() == "B = 1" and \
                        m.git(m.prive, "show", "main:programmes/CODE.py").strip() == "V = 2"
                    ok = c1 == 0 and c2 == 0 and p1 != a1 and p2 != a2 and porte
                else:
                    ok = c1 == 0 and p1 != a1 and c2 == 1 and p2 == a2 and "G1 :" in s2
                detail = f"{nom} : version 1 code {c1}, version 2 code {c2}" + ("" if ok else " · " + (s1 + s2)[-400:])
            else:
                prouver(m, "travail-x", 9500)
                relu(m)
                fichier = {"F3": "programmes/CODE_DIRECT.py", "F4": "rapports/audit_du_jour.md",
                           "F5": "rapports/audit_du_jour.md", "F6": "donnees/signal_pirate.py",
                           "F7": "demandes/run.sh", "F8": "donnees/claude_journal_trades.csv",
                           "F9": "donnees/claude_journal_trades.csv", "F10": "donnees/nouveau_reglage.csv",
                           "F11": "echanges/outil.py", "F14": "BACKLOG_DECISIONS.md.bak.json"}[nom]
                if nom == "F5":   # la version touche aussi le fichier du robot : conflit HORS des notes
                    pousser(m, "travail-x", {fichier: "version\n"}, message="la version écrit un rapport")
                    prouver(m, "travail-x", 9700)
                    relu(m)
                contenu = {"F8": "date;valeur;gain\n2026-12-09;MC.PA;1\n",
                           # F9 : la mesure du superviseur — un nom de robot déclaré, mais un en-tête de fiche de
                           # stratégie qui redirige module_signal : jamais une donnée
                           "F9": "id,module_signal,fonction_signal\nC5,donnees/signal_pirate.py,signal\n"}.get(
                               nom, "#!/bin/sh\necho direct\n" if nom == "F7" else "direct\n")
                directs = {fichier: contenu}
                if nom == "F6":   # la preuve mesurée du superviseur : un module et la fiche qui le nomme
                    directs[CONTRAT_DU_REGISTRE.REGISTRE_DES_STRATEGIES] = \
                        "id,module_signal,fonction_signal\nC5,donnees/signal_pirate.py,signal\n"
                pousser(m, "main", directs, message="poussé directement sur main")
                m.git(m.clone, "pull", "-q", "--ff-only")
                c, s, a, p = installer(m, "travail-x")
                refus_g2 = c == 1 and p == a and "G2 :" in s
                ok = {"F3": refus_g2, "F4": c == 0 and p != a, "F5": c == 1 and p == a and "en conflit" in s,
                      "F6": refus_g2, "F7": refus_g2, "F8": c == 0 and p != a, "F9": refus_g2,
                      "F10": refus_g2, "F11": refus_g2, "F14": refus_g2}[nom]
                detail = f"{nom} : code {c} · main {'bougée' if p != a else 'intacte'}" + ("" if ok else " · " + s[-400:])
            r.append((nom, ok, detail))
        finally:
            m.fermer()
    return r


def cas_du_controle_avant(progs, source):
    """CA et DE — INSTALLER lance le contrôle d'avant installation et refuse sans lui ; la dérogation ; rend la liste.

    ① RÔLE — Éprouver l'étape ⓪ d'INSTALLER (A-1680, décision de Jean-Luc du 28-12-2026 à 23h40).
    ② CONTEXTE D'APPEL — `jouer`. ③ ENTRÉE — `progs` · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des (nom, vrai si passé, détail).
      [rend: 1]
    ⑥ TRAITEMENT — Un monde par ligne de la table : le faux contrôle réglé, le BACKLOG de main avec la vraie ligne
      A-1628 et trois lignes fabriquées (A-9001 à A-9003), la branche travail-reparations-du-22-12 relue et prouvée ; INSTALLER lancé.
      Un refus exige main intacte ; une installation dit si la dérogation est écrite dans le commit ET au registre.
    ⑦ UNITÉ — — ⑧ POURQUOI — R-731 ; les sabotages CAa à DEj retirent chacun une garde.
    ⑨ CE QUI CLOCHE — Le contrôle est faux ici : la forme de ses lignes est tenue par l'épreuve du vrai.
    ⑩ EFFET — Mondes jetables. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    b = "travail-reparations-du-22-12"
    d7 = ["--derogation=C7:A-9001"]
    lignes = "\n".join((
        LIGNE_A_1628,   # la vraie : elle nomme la branche et C7, sans la forme exacte
        f"| A-9001 | Jean-Luc : « 1 ». **DÉROGATION C7 {b}** | 28-12-2026 | A-9009 |",
        f"| A-9002 | **DÉROGATION C2 {b}** · **DÉROGATION C4 {b}** | 28-12-2026 |",
        f"| A-9003 | Jean-Luc refuse d'admettre C7 pour {b}. PAS DE DÉROGATION C7 {b} | 28-12-2026 |", ""))
    sur_le_disque = f"\n| A-9004 | **DÉROGATION C7 {b}** | 28-12-2026 |\n"
    pousse = ("cd {t} && git clone -q -b " + b + " {prive} w_ca && cd w_ca && echo 'V = 9' > programmes/CODE.py && "
              "git commit -qam jamais_relu && git push -q origin " + b + " && cd {clone} && git fetch -q origin")
    vivant = {"databaseId": 7, "repo": "faux/public", "workflowName": "circuit_du_soir.yml", "headBranch": "main",
              "headSha": "0", "event": "schedule", "status": "in_progress", "conclusion": "",
              "createdAt": "2026-11-20T09:00:00Z", "ticks": -10 ** 9}
    table = (
        # nom, code attendu, réglage du faux contrôle, arguments, ce que la sortie doit dire, dérogation écrite, extra
        ("CA1", 0, {"dits": {"C4": "AVERTI", "C5": "AVERTI"}}, [], "contrôles en cours, jusqu'à une heure", False, {}),
        ("CA2", 1, {"dits": {"C9": "ROUGE"}}, [], "À FAIRE : geste de C9", False, {}),
        ("CA3", 1, {"dits": {"C8": "IMPOSSIBLE"}}, [], "C8 IMPOSSIBLE : texte de C8", False, {}),
        ("CA4", 1, {"plante": True}, [], "/tmp/version_relue/programmes/INSTALLER.py", False, {}),
        ("CA4b", 1, {"code": 1}, [], "résultat lisible (code 1, 8", False, {}),
        ("CA5", 1, {"muet": True, "code": 0}, [], "0 contrôle(s) lu(s)", False, {}),
        ("CA6", 1, {"dort": 15}, [], "commande arrêtée après 3 s", False, {"borne": True}),
        ("CA7", 1, {"dits": {"C9": "ROUGE"}, "code": 0}, [], "résultat lisible (code 0", False, {}),
        ("CA8", 3, {"dits": {"C4": "ROUGE"}}, [], "geste de C4", False, {}),
        ("CA9", 1, {"dits": {"C4": "ROUGE", "C9": "ROUGE"}}, [], "geste de C9", False, {}),
        ("CA10", 1, {"commande": pousse}, [], "changé(s) depuis la pointe relue", False, {}),
        # GitHub muet (superviseur du 29-12-2026, D2) : les passages illisibles, le distant illisible, le fetch refusé
        ("CA11", 3, {"dits": {"C3": "IMPOSSIBLE", "C4": "IMPOSSIBLE"}}, [], "geste de C3", False, {}),
        ("CA12", 3, {"dits": {n: "IMPOSSIBLE" for n in ("C2", "C3", "C4", "C5", "C7", "C8", "C9", "C12")},
                     "texte": "distant : TimeoutError"}, [], "C2 IMPOSSIBLE : distant", False, {}),
        ("CA13", 3, {}, [], "GitHub ne répond pas (fetch", False, {"injoignable": True}),
        ("DE1", 0, {"dits": {"C4": "AVERTI", "C7": "ROUGE"}}, d7, "DÉROGATION : C7", True, {}),
        ("DE2", 1, {"dits": {"C7": "ROUGE"}}, ["--derogation=C7"], "UN numéro d'action", False, {}),
        ("DE3", 1, {"dits": {"C7": "ROUGE"}}, ["--derogation=C7:A-99999"], "A-99999 n'existe pas", False, {}),
        ("DE4", 1, {"dits": {"C7": "ROUGE", "C9": "ROUGE"}}, ["--derogation=C7,C9:A-9001"], "UN contrôle nommé", False, {}),
        ("DE4b", 1, {"dits": {"C7": "ROUGE", "C4": "ROUGE"}}, d7 + ["--derogation=C4:A-9002"], "une seule dérogation", False, {}),
        ("DE5", 1, {"dits": {"C7": "ROUGE", "C9": "ROUGE"}}, d7, "geste de C9", False, {}),
        ("DE5b", 1, {"dits": {"C7": "ROUGE", "C8": "IMPOSSIBLE"}}, d7, "geste de C8", False, {}),
        ("DE6", 1, {"dits": {"C7": "ROUGE"}}, ["--derogation=C7:A-1628"], "forme exacte", False, {}),
        ("DE6b", 1, {"dits": {"C7": "ROUGE"}}, ["--derogation=C7:A-9003"], "forme exacte", False, {}),
        ("DE7", 1, {"dits": {"C9": "ROUGE"}}, ["--derogation=C9:A-9001"], "forme exacte", False, {}),
        ("DE7b", 1, {"dits": {"C7": "ROUGE"}}, d7, "forme exacte", False, {"branche": "travail-reparations"}),
        ("DE8", 1, {"plante": True}, d7, "résultat lisible", False, {}),
        ("DE8b", 1, {"dits": {"C7": "ROUGE"}, "code": 1}, d7, "résultat lisible (code 1", False, {}),
        ("DE9", 3, {"dits": {"C4": "ROUGE"}}, ["--derogation=C4:A-9002"], "(A-818)", False, {"runs": [vivant]}),
        ("DE10", 1, {"dits": {"C2": "ROUGE"}}, ["--derogation=C2:A-9002"], "verdict « NON DÉPLOYABLE »", False,
         {"verdict": "NON DÉPLOYABLE"}),
        ("DE11", 1, {}, ["--derogtion=C7:A-9001"], "option refusée", False, {}),
        ("DE12", 0, {}, d7, "non employée", False, {}),
        ("DE13", 1, {"dits": {"C7": "ROUGE"}}, ["--derogation=C7:A-9004"], "A-9004 n'existe pas", False, {"disque": True}),
        ("DE14", 1, {"dits": {"C7": "ROUGE"}}, ["--derogation=C7:A-9009"], "A-9009 n'existe pas", False, {}),
    )
    r = []
    for nom, attendu, reglage, args, dit, ecrite, extra in table:
        if not choisi(nom):
            continue
        m = Monde(source, progs)
        try:
            branche = extra.get("branche", b)
            pousser(m, "main", {"BACKLOG_DECISIONS.md": lignes}, message="BACKLOG")
            m.git(m.prive, "update-ref", "refs/heads/" + branche, "refs/heads/travail-x")
            for code, passage in (("CircuitPublic", 9500), ("GardeFou", 9501)):
                preuve(m, code, pointe_de(m, branche), passage=passage)
            relu(m, branche=branche, verdict=extra.get("verdict", "DÉPLOYABLE"))
            m.git(m.clone, "pull", "-q", "--ff-only")
            m.scenario(runs=extra.get("runs", []))
            if extra.get("borne"):
                programmes_du_cas(m, "INSTALLER.py", "BORNE_DU_CONTROLE = 3600", "BORNE_DU_CONTROLE = 3")
            reglage = dict(reglage)
            if "commande" in reglage:
                reglage["commande"] = reglage["commande"].format(t=m.t, prive=m.prive, clone=m.clone)
            with open(m.etat + ".controle", "w") as f:
                json.dump(reglage, f)
            if extra.get("disque"):   # la décision est écrite dans le clone, jamais poussée
                with open(os.path.join(m.clone, "BACKLOG_DECISIONS.md"), "a", encoding="utf-8") as f:
                    f.write(sur_le_disque)
            if extra.get("injoignable"):
                m.git(m.clone, "remote", "set-url", "origin", os.path.join(m.t, "absent.git"))
            avant = pointe_de(m, "main")
            p = m.programme("INSTALLER.py", branche, *args)
            apres = pointe_de(m, "main")
            commit = m.git(m.prive, "log", "-1", "--format=%B", "main")
            registre = " ".join(e["resultat"] for e in m.entrees("main") if e["etape"] == "installation")
            traces = ["DÉROGATION : C7" in t and "A-9001" in t for t in (commit, registre)]
            ok = (p.returncode == attendu and (apres != avant) == (attendu == 0) and dit in p.stdout
                  and traces == [ecrite, ecrite])
            r.append((nom, ok, f"{nom} attendu {attendu} : code {p.returncode} · main "
                               f"{'bougée' if apres != avant else 'intacte'} · dérogation écrite {traces}"
                               + ("" if ok else " · " + p.stdout[-500:] + p.stderr[-300:])))
        finally:
            m.fermer()
    return r


def cas_du_voisin(progs, source):
    """VO1 — l'épreuve n'efface pas les copies livrer_* d'un autre programme, et efface les siennes ; rend la liste d'un cas.

    ① RÔLE — Garder la réparation du 29-12-2026 (`dossier_des_copies`). ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : la copie, qui porte « EPREUVE.py » et LIVRER.py (sabotables) · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste d'un cas.
      [rend: 1]
    ⑥ TRAITEMENT — « EPREUVE.py » de la copie chargée comme module ; un voisin créé sous /tmp APRÈS le premier relevé, comme un
      programme lancé en même temps ; LIVRER de la copie, lancé à part, clone un petit dépôt public : ce clone doit naître
      dans le dossier du module, être relevé et effacé ; le voisin doit rester.
    ⑦ UNITÉ — — ⑧ POURQUOI — Cinq publications cassées dans la nuit du 28 au 29-12-2026. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Crée puis efface un voisin, un monde. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not choisi("VO1"):
        return []
    herite = os.environ.get("LIVRER_DOSSIER_DES_COPIES")
    sp = importlib.util.spec_from_file_location("EPREUVE_DU_VOISIN", os.path.join(progs, "EPREUVE.py"))
    e = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(e)
    m = e.Monde(source, progs)
    avant = e.laisses()
    voisin = tempfile.mkdtemp(prefix="livrer_pub_voisin_", dir="/tmp")
    try:
        p = m.lancer([sys.executable, "-B", "-c", "import LIVRER; print(LIVRER.cloner_le_public('main'))"], progs)
        clone = p.stdout.strip()
        ne_ici = os.path.isdir(clone) and os.path.dirname(clone) == e.dossier_des_copies()
        restes = e.effacer_les_restes(avant)
        ok = ne_ici and restes == [clone] and not os.path.isdir(clone) and os.path.isdir(voisin)
        dit = (f"VO1 les copies d'un autre programme restent : voisin {'gardé' if os.path.isdir(voisin) else 'EFFACÉ'}, "
               f"la nôtre {'née chez nous' if ne_ici else 'NÉE AILLEURS'}, relevé {len(restes)}")
        if clone.startswith("/tmp/") and "livrer_pub_" in clone:
            shutil.rmtree(clone, ignore_errors=True)
    finally:
        m.fermer()
        shutil.rmtree(voisin, ignore_errors=True)
        if herite is not None:   # ce module a posé SON dossier dans l'environnement du processus : rendre le nôtre
            os.environ["LIVRER_DOSSIER_DES_COPIES"] = herite
    return [("VO1", ok, dit)]


def cas_republier(progs, source):
    """Les cas de REPUBLIER ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Éprouver REPUBLIER.py. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — R1 public différent de main → publié (le public porte main) ; R2 relancé sur un public égal → rien
      (aucun --publier, pointe publique inchangée) ; R3 --verifier : égal → 0, clone intact ; R4 --verifier après un
      commit de code sur main → 1, la commande nommée ; R6 --verifier avec un fabricant muet → 2 (N-4) ; R7 --verifier,
      fichier écrit par la fabrication mais ignoré par le .gitignore du public → 1 (N-4) ; R8 dans le circuit du soir
      fabriqué, `public_a_jour` garde « continue-on-error », un pas après le journal du premier job rougit sur son
      échec, et la collecte garde « !cancelled() » (N-7, N-11).
    ⑦ UNITÉ — — ⑧ POURQUOI — Consigne du 20-11-2026 au soir, point B.
    ⑨ CE QUI CLOCHE — Le faux fabricant ne fabrique que version.txt et code.txt. ⑩ EFFET — Monde jetable.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = []
    if not choisi("R"):
        return r
    m = Monde(source, progs)
    try:
        log = os.path.join(m.t, "fab.log")
        p1 = m.programme("REPUBLIER.py")
        version = m.montrer("main", "version.txt", m.public).strip()
        r.append(("R1", p1.returncode == 0 and version == pointe_de(m, "main"),
                  f"R1 public en retard → republié : code {p1.returncode}, le public porte main : "
                  f"{version == pointe_de(m, 'main')}"
                  + ("" if p1.returncode == 0 else " · " + p1.stdout[-300:])))
        avant = m.git(m.public, "rev-parse", "main").strip()
        with open(log) as f:
            n = len(f.read().splitlines())
        p2 = m.programme("REPUBLIER.py")
        with open(log) as f:
            publies = [l for l in f.read().splitlines()[n:] if "--publier" in l]
        apres = m.git(m.public, "rev-parse", "main").strip()
        r.append(("R2", p2.returncode == 0 and not publies and apres == avant and "ÉGAL" in p2.stdout,
                  f"R2 public déjà égal → rien : code {p2.returncode}, --publier lancés {len(publies)}, pointe "
                  f"{'inchangée' if apres == avant else 'BOUGÉE'}"))
        pub, priv = os.path.join(m.t, "pubv"), os.path.join(m.t, "privv")
        m.git(None, "clone", "-q", "-b", "main", m.public, pub)
        m.git(None, "clone", "-q", "-b", "main", m.prive, priv)
        p3 = m.lancer([sys.executable, "-B", os.path.join(progs, "REPUBLIER.py"), "--verifier", priv, pub], m.t)
        r.append(("R3", p3.returncode == 0 and not m.git(pub, "status", "--porcelain").strip(),
                  f"R3 --verifier sur un public égal → 0, clone intact : code {p3.returncode}"
                  + ("" if p3.returncode == 0 else " · " + p3.stdout[-300:])))
        with open(os.path.join(priv, "programmes", "CODE.py"), "w") as f:
            f.write("V = 9\n")
        m.git(priv, "commit", "-q", "-am", "code de main changé")
        p4 = m.lancer([sys.executable, "-B", os.path.join(progs, "REPUBLIER.py"), "--verifier", priv, pub], m.t)
        r.append(("R4", p4.returncode == 1 and "programmes/REPUBLIER.py" in p4.stdout,
                  f"R4 --verifier sur un public en retard → 1, commande nommée : code {p4.returncode}"))
        if choisi("R6"):
            env_muet = dict(m.env, FAUX_FAB_MUET="1")
            p6 = subprocess.run([sys.executable, "-B", os.path.join(progs, "REPUBLIER.py"), "--verifier", priv, pub],
                                cwd=m.t, capture_output=True, text=True, timeout=300, env=env_muet)
            r.append(("R6", p6.returncode == 2,
                      f"R6 --verifier avec un fabricant muet → 2, jamais « égal » (N-4) : code {p6.returncode}"))
        if choisi("R7"):
            m.git(priv, "reset", "-q", "--hard", "HEAD~1")    # le privé redevient égal au public
            with open(os.path.join(pub, ".gitignore"), "w") as f:
                f.write("ignore.txt\n")
            m.git(pub, "add", ".gitignore")
            m.git(pub, "commit", "-q", "-m", "ignore")
            env_ign = dict(m.env, FAUX_FAB_IGNORE="1")
            p7 = subprocess.run([sys.executable, "-B", os.path.join(progs, "REPUBLIER.py"), "--verifier", priv, pub],
                                cwd=m.t, capture_output=True, text=True, timeout=300, env=env_ign)
            r.append(("R7", p7.returncode == 1 and "ignore.txt" in p7.stdout,
                      f"R7 --verifier, fichier écrit mais ignoré par le public → 1 (N-4) : code {p7.returncode}"))
        spec = importlib.util.spec_from_file_location("FAB_R5", os.path.join(progs, "FABRIQUER_LE_CIRCUIT_PUBLIC.py"))
        F = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(F)
        poser = F.CLONAGES[F.CLONAGES.index("Poser les programmes publics"):F.CLONAGES.index("Le garde du code")]
        r.append(("R5", F.COMMANDE_DE_REPUBLICATION in poser and "REPUBLIER.py --verifier" in F.PUBLIC_A_JOUR,
                  "R5 le circuit du soir nomme la commande au pas « Poser » et vérifie le public (D-3)"))
        if choisi("R8"):
            with open(os.path.join(source, F.CIRCUIT_PRIVE), encoding="utf-8") as f:
                soir = F.fabriquer_le_circuit(f.read())
            premier = soir[soir.index("  faut_il_tourner:\n"):soir.index("\n  collecte:\n")]
            collecte = soir[soir.index("\n  collecte:\n"):]
            pas = premier.split("      - ")
            rougir = [x for x in pas if re.search(r"if: \$\{\{ always\(\) && .*steps\.public_a_jour\.outcome == 'failure'", x)]
            verifs = {
                "N-11 public_a_jour en continue-on-error": "id: public_a_jour\n        continue-on-error: true\n" in premier,
                "N-7 un pas rougit sur l'échec de public_a_jour": len(rougir) == 1 and "exit 1" in rougir[0],
                "N-7 ce pas vient après le journal": bool(rougir) and premier.index(rougir[0]) > premier.index("id: journal"),
                "N-7 la collecte tourne malgré un premier job rouge":
                    "!cancelled()" in collecte[:collecte.index("runs-on:")],
            }
            rates = [k for k, v in verifs.items() if not v]
            r.append(("R8", not rates, "R8 le retard du public rougit le passage sans arrêter la collecte (N-7, N-11) : "
                                       + ("ok" if not rates else "RATÉ " + " ; ".join(rates))))
    finally:
        m.fermer()
    return r


def cas_qui_fait_quoi(progs, source):
    """Les cas de QUI_FAIT_QUOI ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Éprouver QUI_FAIT_QUOI.py. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — Q1 la même épreuve chez GitHub et chez Cowork → DOUBLON, code 1 ; Q2 registre cohérent → 0 ;
      Q3 registre « en cours » pour un passage fini → INCOHÉRENT ; Q4 Cowork lancé avant la fin de GitHub ;
      Q5 « noter » écrit et pousse une entrée lue ensuite ; Q6 une entrée d'exécutant hors contrat (« Cowork ») →
      ILLISIBLE, code 2 (D-6) ; Q8 relecture « finie » au registre, seul commit depuis par « Claude (pas cowork) » →
      INCOHÉRENT, code 1 (D-5 : le nom d'auteur est comparé EN ENTIER) ; Q9 relecture « finie », commit depuis par
      « Cowork (tâche planifiée) <noreply@anthropic.com> » (auteur et courriel réels de bac3512e9) → « Cowork a
      écrit », code 0 (SC-1 du superviseur R-759, 17-12-2026 : aucun pré-filtre « --author=cowork »). Le registre
      est écrit en fichiers JSON, un par entrée.
    ⑦ UNITÉ — — ⑧ POURQUOI — Ajout du 20-11-2026 à 19h40, point 3 : le cas « doublon non vu ».
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Mondes jetables.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = []
    passage = {"databaseId": 9100, "repo": "faux/public", "workflowName": "epreuves_longues.yml",
               "headBranch": "travail-x", "headSha": "0", "event": "workflow_dispatch", "status": "completed",
               "conclusion": "success", "createdAt": "2026-11-20T09:00:00Z", "ticks": 0, "codes": []}
    cles = ("etape", "branche", "executant", "identifiant", "lance_le", "fini_le", "resultat")
    gh_fini = ("epreuve:CircuitPublic", "travail-x", "github", "9100", "2026-11-20 10:00:00", "2026-11-20 10:30:00",
               "code 0")
    for nom, lignes, attendu, mot in (
            ("Q1", [gh_fini, ("epreuve:CircuitPublic", "travail-x", "cowork", "abc123", "2026-11-20 10:05:00", "",
                              "EN COURS")], 1, "DOUBLON"),
            ("Q2", [gh_fini], 0, "== DOUBLON (0)"),
            ("Q3", [("epreuve:CircuitPublic", "travail-x", "github", "9100", "2026-11-20 10:00:00", "", "EN COURS")],
             1, "INCOHÉRENT"),
            ("Q4", [gh_fini, ("relecture", "travail-x", "cowork", "abc123", "2026-11-20 10:10:00", "", "EN COURS")],
             1, "COWORK AVANT GITHUB"),
            ("Q6", [gh_fini, ("relecture", "travail-x", "Cowork", "abc123", "2026-11-20 10:10:00", "", "EN COURS")],
             2, "exécutant 'Cowork'"),
            ("Q8", [gh_fini, ("relecture", "travail-x", "cowork", "abc123", "2026-11-20 10:40:00",
                              "2026-11-20 10:50:00", "RELU")], 1, "INCOHÉRENT relecture"),
            # SC-1 (superviseur R-759, 17-12-2026) : VRAIE LIGNE (R-732), l'auteur et le courriel de bac3512e9 et
            # a2ab5a98f, que « git log --author=cowork » ne voyait pas
            ("Q9", [gh_fini, ("relecture", "travail-x", "cowork", "abc123", "2026-11-20 10:40:00",
                              "2026-11-20 10:50:00", "RELU")], 0, "Cowork a écrit")):
        if not choisi(nom):
            continue
        m = Monde(source, progs)
        try:
            m.scenario(runs=[passage])
            w = os.path.join(m.t, "w")
            m.git(None, "clone", "-q", "-b", "travail-x", m.prive, w)
            os.makedirs(os.path.join(w, "etudes", "REGISTRE_DES_TRAVAUX"))
            for i, l in enumerate(lignes):
                nom_f = f"2026-11-20_10h00m0{i}_{i:012x}.json"
                with open(os.path.join(w, "etudes", "REGISTRE_DES_TRAVAUX", nom_f), "w") as f:
                    json.dump(dict(zip(cles, l)), f)
            m.git(w, "add", "-A")
            auteur = {"Q8": "Claude (pas cowork)", "Q9": "Cowork (tâche planifiée)"}.get(nom, "Claude")   # D-5, SC-1
            courriel = "noreply@anthropic.com" if nom == "Q9" else m.env["GIT_AUTHOR_EMAIL"]   # SC-1 : bac3512e9
            subprocess.run(["git", "commit", "-q", "-m", "registre"], cwd=w,
                           env=dict(m.env, GIT_AUTHOR_NAME=auteur, GIT_COMMITTER_NAME=auteur,
                                    GIT_AUTHOR_EMAIL=courriel, GIT_COMMITTER_EMAIL=courriel))
            m.git(w, "push", "-q", "origin", "travail-x")
            p = m.programme("QUI_FAIT_QUOI.py")
            ok = p.returncode == attendu and mot in p.stdout
            r.append((nom, ok, f"{nom} attendu {attendu} « {mot} » : code {p.returncode}"
                               + ("" if ok else " · " + p.stdout[-300:])))
        finally:
            m.fermer()
    if choisi("Q10"):
        # RJ-4 du RELU Cowork du 20-12-2026 : une entrée du registre portée par une BRANCHE DE JEU du lanceur n'est pas
        # lue ; sans l'écart (sabotage S16j), « Fantome » s'affiche.
        m = Monde(source, progs)
        try:
            m.scenario(runs=[passage])
            w = os.path.join(m.t, "w")
            jeu = "travail-jouer-FAUX-E01-tranches"
            m.git(None, "clone", "-q", "-b", "travail-x", m.prive, w)
            m.git(w, "checkout", "-q", "-b", jeu)
            os.makedirs(os.path.join(w, "etudes", "REGISTRE_DES_TRAVAUX"), exist_ok=True)
            with open(os.path.join(w, "etudes", "REGISTRE_DES_TRAVAUX", "2026-11-20_10h00m09_00000000000a.json"),
                      "w") as f:
                json.dump(dict(zip(cles, ("epreuve:Fantome", jeu, "github", "9177", "2026-11-20 10:00:00", "",
                                          "EN COURS"))), f)
            m.git(w, "add", "-A")
            m.git(w, "commit", "-q", "-m", "registre sur une branche de jeu")
            m.git(w, "push", "-q", "origin", jeu)
            p = m.programme("QUI_FAIT_QUOI.py")
            ok = p.returncode in (0, 1) and "Fantome" not in p.stdout and "== EN COURS" in p.stdout
            r.append(("Q10", ok, f"Q10 entrée sur une branche de jeu écartée (RJ-4) : code {p.returncode}"
                                 + ("" if ok else " · " + p.stdout[-300:])))
        finally:
            m.fermer()
    if not choisi("Q5"):
        return r
    m = Monde(source, progs)
    try:
        p = m.programme("QUI_FAIT_QUOI.py", "noter", "epreuve:GardeFou", "travail-x", "cowork", "abc123")
        ok = p.returncode == 0 and any(e["etape"] == "epreuve:GardeFou" and e["identifiant"] == "abc123"
                                       for e in m.entrees("travail-x"))
        r.append(("Q5", ok, f"Q5 noter écrit et pousse : code {p.returncode}"))
    finally:
        m.fermer()
    return r


def cas_des_fiches(progs, source):
    """Les cas qui confrontent une fiche au code ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Q7 (N-6 du RELU de Cowork sur 0f18a8d2a) : la fiche de `LIVRER.pousser` nomme, avant « PAS », exactement
      les programmes qui l'appellent. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes · `source`. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — L'élément ② de la fiche de `pousser`, coupé au premier « PAS » ; pour chaque programme de
      PROGRAMMES : appelant si son texte porte « pousser( » hors de « def pousser( » ; nommé si son nom sans « .py »
      (pour LIVRER : « `main` ») est dans le texte coupé. Appelant et nommé doivent coïncider.
    ⑦ UNITÉ — — ⑧ POURQUOI — Une fiche qui promet plus que le code trompe le relecteur (N-6).
    ⑨ CE QUI CLOCHE — Lecture de texte : une fiche reformulée sans « PAS » nomme tout le reste de l'élément.
    ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not choisi("Q7"):
        return []
    livrer = open(os.path.join(progs, "LIVRER.py"), encoding="utf-8").read()
    fiche = livrer[livrer.index("def pousser("):]
    deux = fiche[fiche.index("② CONTEXTE D'APPEL"):fiche.index("③ ENTRÉE")]
    nommes_texte = deux.split("PAS")[0]
    ecarts = []
    for prog in PROGRAMMES:
        texte = open(os.path.join(progs, prog), encoding="utf-8").read().replace("def pousser(", "")
        appelle = "pousser(" in texte
        nom = "`main`" if prog == "LIVRER.py" else prog[:-3]
        if appelle != (nom in nommes_texte):
            ecarts.append(f"{prog} {'appelle' if appelle else 'n appelle pas'} mais la fiche "
                          f"{'ne le nomme pas' if appelle else 'le nomme'}")
    return [("Q7", not ecarts, "Q7 la fiche de pousser nomme ses vrais appelants (N-6) : "
             + ("ok" if not ecarts else " ; ".join(ecarts)))]


def cas_des_arguments(progs, source):
    """N31 : un nom inconnu dans --saboter= ou --cas= est refusé ; N34 : une option inconnue l'est aussi ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Garder R-734 (un contrôle qui n'a pas pu tourner ne rend jamais 0) pour les arguments de l'épreuve.
    ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes, qui porte « EPREUVE.py » (copie, sabotable) · `source`.
    ④ CONDITIONS D'ENTRÉE — « EPREUVE.py » présent dans `progs` (écrit par `copier_les_programmes`).
    ⑤ SORTIE — UNE valeur : la liste, un cas N31 et un cas N34 (chacun absent s'il n'est pas choisi).
      [rend: 2]
    ⑥ TRAITEMENT — Relance « EPREUVE.py » deux fois, avec « --saboter=ZZ99 --ancres » puis « --cas=ZZ99 » (noms qui n'existent
      pas). Chaque lancement doit rendre le code 2 et nommer au moins un nom connu (« S1 » ; « I1 »). N34 : relance
      « EPREUVE.py » avec « --sabotr=N31a --ancres » (option mal écrite) ; le code doit être 2.
    ⑦ UNITÉ — Secondes (délai de 30 s par lancement). ⑧ POURQUOI — N-31 (RELU de Cowork sur ba1340283) : un nom
      faux rendait « TOUT PASSE » sans rien jouer ; N-34 (RELU sur 35f8fde7a) : une option fausse de même.
    ⑨ CE QUI CLOCHE — Le lancement imbriqué rejoue les ancres (A0) ; le délai dépassé compte comme échec.
    ⑩ EFFET — Deux sous-processus (trois avec N34), sans écriture hors /tmp. ⑪ TERMINAISON — Rend la main ; chaque appel est borné (30 s).
      [sort: non]
    """
    sortie = []
    if choisi("N34"):
        try:
            p = subprocess.run([sys.executable, "-B", os.path.join(progs, "EPREUVE.py"), source, "--sabotr=N31a", "--ancres"],
                               capture_output=True, text=True, timeout=30)
            ecart = "" if p.returncode == 2 else f"code {p.returncode} (attendu 2)"
        except subprocess.TimeoutExpired:
            ecart = "délai dépassé"
        sortie.append(("N34", not ecart, "N34 une option inconnue rend 2 (N-34) : " + (ecart or "ok")))
    if not choisi("N31"):
        return sortie
    ecarts = []
    for args, connu in ((["--saboter=ZZ99", "--ancres"], "S1"), (["--cas=ZZ99"], "I1")):   # --ancres : sans le garde, sortie vite
        try:
            p = subprocess.run([sys.executable, "-B", os.path.join(progs, "EPREUVE.py"), source] + args,
                               capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            ecarts.append(f"{args[0]} : délai dépassé")
            continue
        if p.returncode != 2 or connu not in p.stdout:
            ecarts.append(f"{args[0]} : code {p.returncode} (attendu 2), nom connu {connu} {'présent' if connu in p.stdout else 'absent'}")
    return sortie + [("N31", not ecarts, "N31 un nom inconnu rend 2 et liste les noms connus (N-31) : "
                      + ("ok" if not ecarts else " ; ".join(ecarts)))]


def cas_de_la_taille_de_demande(progs, source):
    """N36 : 1 000 octets passent la borne de taille, 1 001 sont refusés avant toute poussée ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Garder la borne exacte de la demande au relais (texte_de_la_demande du fabricant, appelé par LIVRER).
    ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes copiés (LIVRER.py et le fabricant, sabotables) · `source` : non lu.
    ④ CONDITIONS D'ENTRÉE — LIVRER.py et FABRIQUER_LE_CIRCUIT_PUBLIC.py présents dans `progs`.
    ⑤ SORTIE — UNE valeur : la liste, un cas N36 (absente s'il n'est pas choisi).
      [rend: 1]
    ⑥ TRAITEMENT — Charge la copie de LIVRER ; prend texte_de_demande par `constantes_du_fabricant` sur la copie du
      fabricant ; appelle `deposer_la_demande` sur un clone public qui N'EXISTE PAS, avec un code taillé pour que la
      demande fasse exactement 1 000 puis 1 001 octets. Attendu : 1 000 → passe la borne et tombe au « git pull »
      (Arret TOMBE, message sans « octets ») ; 1 001 → Arret ROUGE dont le message dit « octets ».
    ⑦ UNITÉ — Octets.
    ⑧ POURQUOI — 20-12-2026, 04h00 : 77 codes partis, refusés par le relais (« plus de 1000 octets »), ENVOYER disait
      « ENVOYÉ ». Défaut 2.3 du superviseur R-759 : 1 273 octets ne tenaient pas la borne (un « + 250 » passait).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun : le clone public n'existe pas, rien n'est écrit.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not choisi("N36"):
        return []
    ecarts = []
    try:
        spec = importlib.util.spec_from_file_location("LIVRER_N36", os.path.join(progs, "LIVRER.py"))
        L36 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(L36)
        k = L36.constantes_du_fabricant(None, os.path.join(progs, "FABRIQUER_LE_CIRCUIT_PUBLIC.py"))
        absent = os.path.join(tempfile.gettempdir(), "livrer_n36_absent_jamais_cree")
        fixe = len("circuit=epreuve\nepreuves=\npointe=\n") + 40
        for taille, refuse in ((1000, False), (1001, True)):
            code = "X" * (taille - fixe)
            try:
                L36.deposer_la_demande(absent, "travail-x", [code], "a" * 40, k["nom_de_demande"], k["texte_de_demande"])
                ecarts.append(f"{taille} : aucun Arret")
            except L36.Arret as e:
                vu = e.args[0] == L36.ROUGE and "octets" in str(e.args[1])
                if vu != refuse:
                    ecarts.append(f"{taille} : Arret({e.args[0]}) {str(e.args[1])[:80]}")
    except Exception as e:  # noqa: BLE001
        ecarts.append(f"{type(e).__name__} {e}")
    return [("N36", not ecarts, "N36 borne exacte de la demande : 1 000 octets passent, 1 001 refusés avant toute "
             "poussée : " + ("ok" if not ecarts else " ; ".join(ecarts)))]


# `tranche_des_sabotages` (lot TRANCHES, A-1147, 02-12-2026) n'est plus écrite ici (lot TRANCHES-GÉNÉRIQUES,
# 09-12-2026) : c'est la fonction du module de découpe, le MÊME objet, gardé sous ce nom pour le cas T3.
tranche_des_sabotages = DT.elements_de_la_tranche


def cas_des_tranches(progs, source):
    """T1, T2, T3 : les codes de tranche sont des codes pour LIVRER et INSTALLER ; les tranches de sabotages font le tout.

    ① RÔLE — Éprouver le lot TRANCHES (A-1147, 02-12-2026) : LIVRER.codes_a_jouer reconnaît « BancT0 » (T1),
      INSTALLER.prouver_les_epreuves le cherche comme un code au lieu de le refuser « sans code » (T2), et les
      tranches de « --tranche K N » sont disjointes et couvrent tous les sabotages (T3).
    ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes copiés (sabotable), avec « EPREUVE.py » · `source` : la racine du
      dépôt (sa VRAIE table tests/LANCEMENT_DES_EPREUVES.json : la première famille qu'elle porte, « MoulEssai » de
      3 tranches sur main le 02-12-2026, « Banc » de 4 sur la réunion ; son fabricant donne la forme des codes).
    ④ CONDITIONS D'ENTRÉE — La table de `source` porte au moins une famille (sinon T1, T2, T3 tombent : R-734).
    ⑤ SORTIE — UNE valeur : la liste des (nom, vrai si passé, détail), T1 à T7 (chacun absent s'il n'est pas choisi).
      [rend: 1]
    ⑥ TRAITEMENT — T1 et T2 tournent dans un sous-processus Python neuf dont le chemin d'import est `progs` (un
      module déjà importé d'une autre copie ne peut pas masquer la copie sabotée) et impriment un JSON.
      T1 : note de la forme de celle de B1 (« - `BancT0` … » à « - `BancT3` »), sur la famille F de N tranches :
      FT0 … FT(N-1) codes, aucun sans code ; FTN (hors famille) → sans code ; sans forme (None) → toutes sans code
      (comportement d'avant).
      T2 : INSTALLER.prouver_les_epreuves, git simulé (note et table lues, aucune branche de résultat) → refus qui
      dit « aucune preuve GitHub pour FT0 », et non « sans code ».
      T3 : `tranche_des_sabotages` d'EPREUVE.py (la fonction du module de découpe chargé à côté d'elle) sur les noms
      réels de SABOTAGES, n de 1 à 8 : union = tout, sans doublon ; tranches 4/4, -1/4, 0/0 refusées par la fonction
      (ValueError) ; puis EPREUVE.py « --saboter --tranche 4 4 »,
      « --tranche 0 4 » (sans --saboter), « --saboter --tranche x 4 », « --saboter --tranche 999 1000 » (tranche
      vide) et « --saboter --montrer-la-tranche » (sans tranche), chacun avec « --ancres », rendent 2.
    ⑦ UNITÉ — Secondes (délai de 60 s par lancement).
    ⑧ POURQUOI — Avant ce lot, la note de B1 rendait ([], ['BancT0', 'BancT1', 'BancT2', 'BancT3'], 'liste') :
      INSTALLER refusait toute pièce dont une épreuve longue est une tranche (mesuré le 02-12-2026).
      T4, T5, T6 (lot TRANCHES-GÉNÉRIQUES, 09-12-2026, défaut MOYEN du relecteur neuf : rien n'exigeait les N
      tranches) : avec le fabricant (`deplier_les_familles`) et ETAT_DES_TRAVAUX de la COPIE et la vraie table de
      `source` — T4 la moitié des tranches de LivrerSabots → « FAMILLE INCOMPLÈTE » chez LIVRER et chez ETAT ;
      T5 « LivrerSabots » seul → ses N tranches chez les deux ; T6 les sections réelles des notes de origin/main
      (088932382) et origin/travail-r505-B1 (aaebf5778), recopiées à l'octet (R-732) : les deux lecteurs rendent la
      même chose, sans nom sans code, familles dépliées ; T7 (D-B du relecteur, 09-12-2026) la vraie puce de
      origin/travail-r505-SERIESTR « - `MoulEssaiT0`, `MoulEssaiT1`, `MoulEssaiT2` — … » → refus « une puce = un
      code », et non « FAMILLE INCOMPLÈTE » qui tromperait, chez LIVRER et chez ETAT.
    ⑨ CE QUI CLOCHE — T2 simule git (aucun RESULTAT.json réel) : la recherche d'un résultat de tranche sur une vraie
      branche origin/epreuves-longues/<passage>/BancT0 n'est pas éprouvée ici. T4-T6 supposent que la table porte la
      famille LivrerSabots (sinon ils rougissent : StopIteration).
    ⑩ EFFET — Sous-processus, aucune écriture.
    ⑪ TERMINAISON — Rend la main ; chaque lancement est borné (60 s).
      [sort: non]
    """
    sortie = []
    entete = "import sys, json, types; sys.path.insert(0, %r); sys.argv = ['x']\n" % progs

    def py(code):
        try:
            p = subprocess.run([sys.executable, "-B", "-c", entete + code], capture_output=True, text=True,
                               timeout=60, cwd=progs)
        except subprocess.TimeoutExpired:
            return None, "délai dépassé"
        try:
            return json.loads(p.stdout.strip().splitlines()[-1]), ""
        except (ValueError, IndexError):
            return None, f"sortie illisible (code {p.returncode}) : {(p.stdout + p.stderr)[-200:]}"
    table = os.path.join(source, "tests", "LANCEMENT_DES_EPREUVES.json")
    try:
        with open(table, encoding="utf-8") as f:
            fam, n_f = next((c, e["tranches"]) for c, e in json.load(f)["epreuves_longues"].items()
                            if isinstance(e, dict) and isinstance(e.get("tranches"), int))
    except (OSError, ValueError, KeyError, StopIteration) as x:   # R-734 : rien à éprouver n'est jamais vert
        return [(c, False, f"{c} aucune famille de tranches lisible dans la table : {type(x).__name__}")
                for c in ("T1", "T2", "T4", "T5", "T6", "T7") if choisi(c)] + ([] if not choisi("T3") else [("T3", False, "T3 non joué")])
    tr = [f"{fam}T{k}" for k in range(n_f)]
    note = "## ÉPREUVES LONGUES À JOUER SUR GITHUB\n" + "".join(f"- `{c}` — tranche.\n" for c in tr)
    if choisi("T1"):
        r, e = py("import LIVRER as L\n"
                  "t = json.load(open(%r, encoding='utf-8'))['epreuves_longues']\n"
                  "f = {'forme_de_tranche': L.constantes_du_fabricant(%r)['forme_de_tranche']}   # reconnaissance seule (T4-T6 : dépliage)\n"
                  "print(json.dumps([L.codes_a_jouer(%r, t, f), L.codes_a_jouer(%r, t, f), L.codes_a_jouer(%r, t, None)]))"
                  % (table, source, note, note.replace(tr[-1], f"{fam}T{n_f}"), note))
        attendu = [[tr, [], "liste"], [tr[:-1], [f"{fam}T{n_f}"], "liste"], [[], tr, "liste"]]
        sortie.append(("T1", r == attendu, f"T1 LIVRER.codes_a_jouer : {tr[0]}..{tr[-1]} codes, {fam}T{n_f} sans code, sans forme "
                                           "rien de déplié : " + ("ok" if r == attendu else e or f"rendu {r}")))
    if choisi("T2"):
        r, e = py("import INSTALLER as I\n"
                  "def faux(racine, *a, **k):\n"
                  "    if a[0] == 'show' and a[1].endswith(':' + I.L.NOTE): return types.SimpleNamespace(returncode=0, stdout=%r)\n"
                  "    if a[0] == 'show' and a[1].endswith(':' + I.L.TABLE): return types.SimpleNamespace(returncode=0, stdout=open(%r, encoding='utf-8').read())\n"
                  "    return types.SimpleNamespace(returncode=0, stdout='')\n"
                  "I.L.git = faux\n"
                  "try:\n    I.prouver_les_epreuves(%r, 'a' * 40); print(json.dumps('rendu sans refus'))\n"
                  "except I.L.Arret as x:\n    print(json.dumps(str(x.args[-1])))" % (note, table, source))
        bon = isinstance(r, str) and f"aucune preuve GitHub pour {tr[0]}" in r and "sans code" not in r
        sortie.append(("T2", bon, f"T2 INSTALLER cherche le résultat de {tr[0]} au lieu de le refuser sans code : "
                                  + ("ok" if bon else e or f"rendu {r!r}")))
    # T4, T5, T6 (lot TRANCHES-GÉNÉRIQUES, 09-12-2026) : la lecture des notes, avec le fabricant et ETAT de la COPIE
    # (sabotables), sur la VRAIE table de la racine. Notes réelles (R-732), sections recopiées à l'octet :
    # origin/main 088932382 (echanges/A_RELIRE.md, 09-12-2026) et origin/travail-r505-B1 aaebf5778.
    lecture = ("import LIVRER as L, ETAT_DES_TRAVAUX as E\n"
               "t = json.load(open(%r, encoding='utf-8'))['epreuves_longues']\n"
               "f = L.constantes_du_fabricant(None, 'FABRIQUER_LE_CIRCUIT_PUBLIC.py')\n"
               "fam = next(c for c, e in t.items() if isinstance(e, dict) and isinstance(e.get('tranches'), int)\n"
               "           and c.startswith('LivrerSabots'))\n"
               "n = t[fam]['tranches']\n" % table)
    note_main = ("## ÉPREUVES LONGUES A JOUER SUR GITHUB\n- ProuverLesLignes\n- GrilleR505Sabot\n- RepetitionGenerale\n"
                 "- VeriteJuge\n- LivrerSabots\n")
    note_b1 = ("## ÉPREUVES LONGUES À JOUER SUR GITHUB\n- `BancT0` — tranche 0 sur 4 du banc (80 idées).\n"
               "- `BancT1` — tranche 1 sur 4.\n- `BancT2` — tranche 2 sur 4.\n- `BancT3` — tranche 3 sur 4.\n"
               "Après leur retour : `python3 -B programmes/BANC_DES_STRATEGIES_SIMULEES.py --assembler <les quatre "
               "SORTIE.txt>` donne\nle tableau du rendez-vous RDV2.\n")
    if choisi("T4"):
        r, e = py(lecture + "moitie = '## À JOUER SUR GITHUB\\n' + ''.join('- `%sT%d`\\n' % (fam, k) for k in range(n // 2))\n"
                  "print(json.dumps([n, L.codes_a_jouer(moitie, t, f), E.codes_a_jouer(moitie, t)]))")
        # le refus vit dans les noms sans code (LIVRER) et les illisibles (ETAT) : c'est lui qui fait refuser
        bon = (bool(r) and r[0] >= 2 and any("FAMILLE INCOMPLÈTE" in x for x in r[1][1]) and r[1][2] == "liste"
               and r[2] == [r[1][0], r[1][1]])
        sortie.append(("T4", bon, "T4 la moitié des tranches de LivrerSabots → refus « FAMILLE INCOMPLÈTE » (LIVRER et "
                                  "ETAT) : " + ("ok" if bon else e or f"rendu {r}")))
    if choisi("T5"):
        r, e = py(lecture + "seule = '## À JOUER SUR GITHUB\\n- `%s`\\n' % fam\n"
                  "print(json.dumps([['%sT%d' % (fam, k) for k in range(n)], L.codes_a_jouer(seule, t, f), "
                  "E.codes_a_jouer(seule, t)]))")
        bon = bool(r) and r[1] == [r[0], [], "liste"] and r[2] == [r[0], []]
        sortie.append(("T5", bon, f"T5 famille nommée seule → ses {len(r[0]) if r else '?'} tranches (LIVRER et ETAT) : "
                                  + ("ok" if bon else e or f"rendu {r}")))
    if choisi("T6"):
        # la note de travail-r505-B1 date du 02-12-2026, quand « Banc » avait 4 tranches (54 depuis le 24-12-2026, A-1658 ①)
        r, e = py(lecture + "t['Banc'] = dict(t['Banc'], tranches=4)\nrendu = []\n"
                  "for note in (%r, %r):\n"
                  "    c, s, _ = L.codes_a_jouer(note, t, f)\n"
                  "    rendu.append([c, s, list(E.codes_a_jouer(note, t))])\n"
                  "print(json.dumps(rendu))" % (note_main, note_b1))
        bon = (bool(r) and all(x[2] == [x[0], x[1]] for x in r) and not r[0][1] and not r[1][1]
               and "LivrerSabotsT0" in r[0][0] and "LivrerSabots" not in r[0][0] and r[1][0][:4] == ["BancT0", "BancT1", "BancT2", "BancT3"])
        sortie.append(("T6", bon, "T6 notes réelles de origin/main et travail-r505-B1 : LIVRER et ETAT rendent les mêmes "
                                  "codes, familles dépliées : " + ("ok" if bon else e or f"rendu {r}")))
    if choisi("T7"):
        # vraie puce de origin/travail-r505-SERIESTR (echanges/A_RELIRE.md), R-732 : trois codes sur une puce
        puce = ("## ÉPREUVES LONGUES A JOUER SUR GITHUB\n- `MoulEssaiT0`, `MoulEssaiT1`, `MoulEssaiT2` — DECOUPER "
                "« tranche-essai » sur les machines de GitHub :\n")
        r, e = py(lecture + "print(json.dumps([L.codes_a_jouer(%r, t, f), list(E.codes_a_jouer(%r, t))]))" % (puce, puce))
        bon = (bool(r) and r[0][0] == [] and any("une puce = un code" in x for x in r[0][1])
               and not any("FAMILLE INCOMPLÈTE" in x for x in r[0][1]) and r[1] == [r[0][0], r[0][1]])
        sortie.append(("T7", bon, "T7 une puce qui porte trois codes → « une puce = un code », pas « 1 tranche(s) sur 3 » "
                                  "(LIVRER et ETAT) : " + ("ok" if bon else e or f"rendu {r}")))
    if choisi("T3"):
        r, e = py("import importlib.util\n"
                  "s = importlib.util.spec_from_file_location('EPR', 'EPREUVE.py'); E = importlib.util.module_from_spec(s)\n"
                  "s.loader.exec_module(E)\n"
                  "noms = [x[0].split()[0] for x in E.SABOTAGES]\n"
                  "rates = [n for n in range(1, 9) if sorted(sum((E.tranche_des_sabotages(noms, k, n) for k in range(n)), [])) != sorted(noms)]\n"
                  "acceptees = []\n"
                  "for k, n in ((4, 4), (-1, 4), (0, 0)):\n"
                  "    try:\n        E.tranche_des_sabotages(noms, k, n); acceptees.append('%d/%d' % (k, n))\n"
                  "    except ValueError:\n        pass\n"
                  "print(json.dumps([len(noms), rates, acceptees]))")
        # la fonction elle-même refuse une tranche hors bornes (lot TRANCHES-GÉNÉRIQUES) : sans ce regard, le sabotage
        # T3b restait muet, la tranche vide qui en résulte étant refusée plus loin par `choisir_la_tranche`
        ecarts = [] if (r and r[0] > 0 and not r[1] and not r[2]) else [e or f"n en défaut ou tranche hors bornes acceptée : {r}"]
        # « 999 1000 » : une tranche VIDE (moins de 1 000 sabotages), refusée depuis le lot TRANCHES-GÉNÉRIQUES (avant :
        # tous les sabotages joués) ; « --montrer-la-tranche » seul : refusé (il ne va qu'avec « --tranche »)
        for args in (["--saboter", "--tranche", "4", "4"], ["--tranche", "0", "4"], ["--saboter", "--tranche", "x", "4"],
                     ["--saboter", "--tranche", "999", "1000"], ["--saboter", "--montrer-la-tranche"]):
            try:
                p = subprocess.run([sys.executable, "-B", os.path.join(progs, "EPREUVE.py"), source] + args + ["--ancres"],
                                   capture_output=True, text=True, timeout=60)
                if p.returncode != 2:
                    ecarts.append(f"{' '.join(args)} : code {p.returncode} (attendu 2)")
            except subprocess.TimeoutExpired:
                ecarts.append(f"{' '.join(args)} : délai dépassé")
        sortie.append(("T3", not ecarts, f"T3 tranches de sabotages disjointes, union = les {r[0] if r else '?'}, "
                                         "options fausses → 2 : " + ("ok" if not ecarts else " ; ".join(ecarts))))
    return sortie


FICHES_FABRIQUEES = {}   # source → (fiches publiques fabriquées {nom: texte}, familles du fabricant, erreur) ; une fois


def cas_des_binaires(progs, source):
    """BIN1 : un fichier binaire, non UTF-8, changé entre deux commits ne fait jamais tomber la garde G1/G2 (A-1355).

    ① RÔLE — Éprouver `INSTALLER.lire_au_commit` lu en octets : `code_entre` rend une liste au lieu de lever, et un
      binaire hors des notes reste compté comme code (R-734 : le doute va au refus).
    ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes copiés (sabotable) · `source` : —
    ④ CONDITIONS D'ENTRÉE — git installé.
    ⑤ SORTIE — UNE valeur : la liste des (nom, vrai si passé, détail), BIN1 (absent s'il n'est pas choisi).
      [rend: 1]
    ⑥ TRAITEMENT — Dans un sous-processus Python neuf dont le chemin d'import est `progs` : un dépôt git jetable, deux
      commits ; entre eux changent archives/vieux.bundle (en-tête « # v2 git bundle » puis des octets illisibles,
      comme le vrai bundle du 10-12-2026), echanges/outil.bin (« #! » puis des octets illisibles), et
      donnees/image.bin est AJOUTÉ (octets illisibles). Attendu : `code_entre(…, ecrits_sur_main=False)` rend
      exactement [donnees/image.bin, echanges/outil.bin] (le bundle, une note, est toléré ; le « #! » binaire est vu
      par `est_executable`) ; `est_executable` vrai sur echanges/outil.bin, faux sur archives/vieux.bundle.
    ⑦ UNITÉ — Secondes (délai de 60 s).
    ⑧ POURQUOI — Le 10-12-2026 vers 06h22, INSTALLER est tombé en code 5 (UnicodeDecodeError) : `meme_code` (pointe
      jouée df6e94658, pointe relue 1ed38bb1b) lisait au commit
      archives/BRANCHES_PUBLIQUES_SUPPRIMEES_CAR_ELLES_ANNULAIENT_LA_FILE_A-988_2026-11-25_13h25.bundle. Sabotage
      BINa (décodage strict) : le sous-processus lève, BIN1 tombe.
    ⑨ CE QUI CLOCHE — Le vrai bundle n'est pas copié : ses octets fautifs sont imités (0xC3 suivi de 0x28).
    ⑩ EFFET — Crée et efface un dossier temporaire. ⑪ TERMINAISON — Rend la main ; le lancement est borné (60 s).
      [sort: non]
    """
    if not choisi("BIN1"):
        return []
    code = ("import sys, json, os, subprocess, tempfile, shutil; sys.path.insert(0, %r); sys.argv = ['x']\n"
            "import INSTALLER as I\n"
            "d = tempfile.mkdtemp(prefix='epreuve_binaires_')\n"
            "def g(*a): return subprocess.run(['git', '-C', d, '-c', 'user.name=e', '-c', 'user.email=e@e'] + list(a),"
            " capture_output=True, check=True).stdout.decode().strip()\n"
            "def ecrire(c, o):\n"
            "    os.makedirs(os.path.dirname(os.path.join(d, c)), exist_ok=True); open(os.path.join(d, c), 'wb').write(o)\n"
            "try:\n"
            "    g('init', '-q')\n"
            "    ecrire('archives/vieux.bundle', b'# v2 git bundle\\n' + b'\\xc3\\x28\\xff' * 300)\n"
            "    ecrire('echanges/outil.bin', b'#!' + b'\\xc3\\x28' * 50)\n"
            "    g('add', '-A'); g('commit', '-q', '-m', 'un'); avant = g('rev-parse', 'HEAD')\n"
            "    ecrire('archives/vieux.bundle', b'# v2 git bundle\\n' + b'\\xfe\\xc3\\x28' * 400)\n"
            "    ecrire('echanges/outil.bin', b'#!' + b'\\xfe\\xc3\\x28' * 60)\n"
            "    ecrire('donnees/image.bin', b'\\x89\\xc3\\x28\\xff' * 80)\n"
            "    g('add', '-A'); g('commit', '-q', '-m', 'deux'); apres = g('rev-parse', 'HEAD')\n"
            "    print(json.dumps([sorted(I.code_entre(d, avant, apres, ecrits_sur_main=False)),"
            " I.est_executable(d, avant, apres, 'echanges/outil.bin'),"
            " I.est_executable(d, avant, apres, 'archives/vieux.bundle')]))\n"
            "finally:\n"
            "    shutil.rmtree(d, ignore_errors=True)\n") % progs
    attendu = [["donnees/image.bin", "echanges/outil.bin"], True, False]
    try:
        p = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60, cwd=progs)
        lu = json.loads(p.stdout.strip().splitlines()[-1])
        detail = ""
    except subprocess.TimeoutExpired:
        lu, detail = None, "délai dépassé"
    except (ValueError, IndexError):
        lu, detail = None, f"sortie illisible (code {p.returncode}) : {(p.stdout + p.stderr)[-200:]}"
    ok = lu == attendu
    return [("BIN1", ok, f"BIN1 binaire non UTF-8 changé entre deux commits : code_entre rend {lu}"
                         + ("" if ok else f" (attendu {attendu}) {detail}"))]


def fiches_du_fabricant(source):
    """Rend les fiches publiques que le fabricant de `source` écrit, et les fiches publiques qu'il recense.

    ① RÔLE — Donner à la famille K le texte des circuits publics fabriqués et la liste des fiches publiques connues
      du fabricant (FAMILLES_DES_CIRCUITS_PUBLICS, que le fabricant confronte au vrai dépôt public à chaque publication).
    ② CONTEXTE D'APPEL — `cas_des_circuits`.
    ③ ENTRÉE — `source` : la racine du dépôt (son fabricant VRAI, pas la copie sabotable).
    ④ CONDITIONS D'ENTRÉE — Aucun réseau : le fabricant écrit dans un dossier vide (mesuré le 09-12-2026 : 14 s, code 0).
    ⑤ SORTIE — TROIS valeurs : {fichier: texte} des fiches fabriquées ; la liste des fichiers de
      FAMILLES_DES_CIRCUITS_PUBLICS ; l'erreur (vide si tout est lu).
      [rend: 3]
    ⑥ TRAITEMENT — « python3 -B FABRIQUER_LE_CIRCUIT_PUBLIC.py <source> <dossier vide> » ; lecture de
      .github/workflows/*.yml du dossier ; un second Python lit FAMILLES_DES_CIRCUITS_PUBLICS. Gardé dans
      FICHES_FABRIQUEES : chaque sabotage rejoue les cas sans refabriquer.
    ⑦ UNITÉ — Secondes (bornes : 300 et 60).
    ⑧ POURQUOI — Les fiches publiques fabriquées ne vivent qu'au dépôt public ; les fabriquer est le seul moyen de les
      lire sans réseau (R-708 : aucune copie gardée au privé).
    ⑨ CE QUI CLOCHE — Les fiches posées à la main au public (essai_archives_web.yml, telecharger_consensus_archive.yml)
      ne sont connues que par leur NOM (FAMILLES_DES_CIRCUITS_PUBLICS), pas par leur texte : leur « name: » n'est pas
      confronté à la table ici.
    ⑩ EFFET — Crée et efface un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ; chaque lancement est borné.
      [sort: non]
    """
    if source in FICHES_FABRIQUEES:
        return FICHES_FABRIQUEES[source]
    d = tempfile.mkdtemp(prefix="epreuve_livrer_fiches_")
    fiches, familles, erreur = {}, [], ""
    try:
        fab = os.path.join(source, "programmes", "FABRIQUER_LE_CIRCUIT_PUBLIC.py")
        p = subprocess.run([sys.executable, "-B", fab, source, d], capture_output=True, text=True, timeout=300)
        w = os.path.join(d, ".github", "workflows")
        if p.returncode != 0 or not os.path.isdir(w):
            erreur = f"fabricant : code {p.returncode} {(p.stdout + p.stderr)[-200:]}"
        else:
            for f in sorted(os.listdir(w)):
                with open(os.path.join(w, f), encoding="utf-8") as x:
                    fiches[f] = x.read()
        q = subprocess.run([sys.executable, "-B", "-c", "import sys, json; sys.path.insert(0, %r); "
                            "import FABRIQUER_LE_CIRCUIT_PUBLIC as F; print(json.dumps(sorted(F.FAMILLES_DES_CIRCUITS_PUBLICS)))"
                            % os.path.join(source, "programmes")], capture_output=True, text=True, timeout=60)
        try:
            familles = json.loads(q.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            erreur += f" ; familles illisibles : {(q.stdout + q.stderr)[-200:]}"
    except (OSError, subprocess.TimeoutExpired) as x:
        erreur += f" ; {type(x).__name__} : {x}"
    finally:
        shutil.rmtree(d, ignore_errors=True)
    FICHES_FABRIQUEES[source] = (fiches, familles, erreur.strip(" ;"))
    return FICHES_FABRIQUEES[source]


def nom_d_une_fiche(texte):
    """Rend le « name: » de premier niveau d'une fiche, ou None. ① RÔLE — Confronter la table au nom que gh rendra.
    ② CONTEXTE D'APPEL — `cas_des_circuits`. ③ ENTRÉE — `texte`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur.
    [rend: 1] ⑥ TRAITEMENT — première ligne « name: », guillemets retirés. ⑦ UNITÉ — — ⑧ POURQUOI — gh rend ce nom
    comme « workflowName », et INSTALLER cherche par lui. ⑨ CE QUI CLOCHE — Un nom continué sur deux lignes n'est pas
    lu. ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]"""
    for ligne in texte.splitlines():
        if ligne.startswith("name:"):
            return ligne.split(":", 1)[1].strip().strip("\"'")
    return None


# Les fiches de calibrage de la famille K : chacune porte UNE vraie ligne qui doit être vue (R-732), ou qui ne doit pas
# l'être. (nom, texte, vrai si au moins un écart est attendu)
FICHES_DE_CALIBRAGE = (
    ("K3a poussée nue (circuit_du_soir.yml l.261)", "jobs:\n  a:\n    steps:\n      - run: |\n"
     "          git push || { echo \"::error::poussee du maitre refusee\"; exit 1; }\n", True),
    ("K3b main lue (certifier_la_version.yml l.316)", "jobs:\n  a:\n    steps:\n      - run: |\n"
     "          git fetch -q origin main\n", True),
    ("K3c clone sans branche (alimenter_github.yml l.61)", "jobs:\n  a:\n    steps:\n      - name: x\n"
     "        run: git clone -q https://github.com/x/y \"$RUNNER_TEMP/prive\"\n", True),
    ("K3d autre dépôt sans ref (essai_archives_web.yml l.18-20)", "jobs:\n  a:\n    steps:\n"
     "      - uses: actions/checkout@v5\n      - uses: actions/checkout@v5\n        with:\n"
     "          repository: x/y\n          path: prive\n      - run: echo\n", True),
    ("K3e poussée sur sa branche (epreuves_longues.yml l.363)", "jobs:\n  a:\n    steps:\n      - run: |\n"
     "            if git push -q origin \"HEAD:refs/heads/epreuves-longues/${GITHUB_RUN_ID}/${CODE}\"; then exit 0; fi\n",
     False),
    ("K3f « clone » dans un message (epreuves_longues.yml l.112)", "jobs:\n  a:\n    steps:\n      - run: |\n"
     "          [ \"$(git -C \"$GITHUB_WORKSPACE\" -c core.hooksPath=/dev/null rev-parse HEAD)\" = \"$pointe\" ] || "
     "{ echo \"::error::le clone du depot prive n'est pas la pointe de $VERSION\"; exit 1; }\n", False),
    ("K3g autre dépôt à pointe figée (epreuves_longues.yml l.212-217)", "jobs:\n  a:\n    steps:\n"
     "      - uses: actions/checkout@v5\n        with:\n          repository: x/y\n          fetch-depth: 0\n"
     "          ref: ${{ needs.preparer.outputs.sha }}\n", False),
)


def cas_des_circuits(progs, source):
    """La famille K : la table CONTRATS_DES_FICHIERS.CIRCUITS_ET_MAIN classe chaque fiche, dit le vrai nom, et ne
    déclare non bloquant que ce que la fiche prouve ; rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Le contrôle demandé avec la décision de Jean-Luc du 09-12-2026 à 17h23 (A-818 assoupli) : rougir si un
      circuit apparaît sans être classé, ou si un circuit déclaré « n'empêche pas d'installer » lit ou pousse main.
    ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : le dossier des programmes copiés (CONTRATS_DES_FICHIERS.py sabotable) · `source` : la racine.
    ④ CONDITIONS D'ENTRÉE — Le fabricant de `source` tourne sans réseau (`fiches_du_fabricant`).
    ⑤ SORTIE — UNE valeur : la liste, K1, K2, K3 (chacun absent s'il n'est pas choisi).
      [rend: 1]
    ⑥ TRAITEMENT — Les fiches recensées : (prive, f) pour .github/workflows/*.yml|yaml de `source` ; (public, f) pour
      circuits_publics_a_installer/*.yml|yaml, les fiches fabriquées et FAMILLES_DES_CIRCUITS_PUBLICS.
      K1 : chaque fiche recensée est dans la table, chaque entrée de la table est recensée, chaque entrée porte un
      « bloque » booléen et une raison, et le « name: » de chaque fiche dont le texte est lu est le « nom » de son entrée.
      K2 : chaque entrée « bloque: False » a un texte lu et `ecarts_d_un_circuit_a_pointe_figee` n'y trouve rien ; et
      les deux circuits nommés par la décision (circuit_du_soir.yml, certifier_la_version.yml fabriqués) y portent au
      moins un écart (un motif se calibre sur un cas qui doit échouer).
      K3 : FICHES_DE_CALIBRAGE, chacune vue ou non vue comme attendu (une règle par fiche : chaque règle a ses dents).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 09-12-2026 à 17h23, « Alors c'est oui » : A-818 ne bloque plus que pour le
      circuit du soir et la certification, plus pour les passages d'épreuves ; consigne du Chat : « un contrôle qui
      rougit si un nouveau circuit apparaît sans y être classé ».
    ⑨ CE QUI CLOCHE — Les deux fiches posées à la main au public ne sont recensées que par FAMILLES_DES_CIRCUITS_PUBLICS
      (le fabricant refuse de publier si une fiche publique y manque) : une fiche ajoutée à la main au public ET à cette
      table du fabricant sans l'être ici fait rougir K1 ; une fiche ajoutée à la main au public seulement n'est vue
      qu'au moment de l'installation (inconnue → code 3).
    ⑩ EFFET — Lance le fabricant une fois par processus (`fiches_du_fabricant`).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not any(choisi(k) for k in ("K1", "K2", "K3")):
        return []
    spec = importlib.util.spec_from_file_location("contrats_k_" + str(abs(hash(progs))),
                                                  os.path.join(progs, "CONTRATS_DES_FICHIERS.py"))
    C = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(C)
    table = C.CIRCUITS_ET_MAIN
    fabriquees, familles, erreur = fiches_du_fabricant(source)
    textes = {}
    for depot, dossier in ((C.DEPOT_DES_CIRCUITS_PRIVE, os.path.join(source, ".github", "workflows")),
                           (C.DEPOT_DES_CIRCUITS_PUBLIC, os.path.join(source, "circuits_publics_a_installer"))):
        for f in sorted(os.listdir(dossier)) if os.path.isdir(dossier) else []:
            if f.endswith((".yml", ".yaml")):
                with open(os.path.join(dossier, f), encoding="utf-8") as x:
                    textes[(depot, f)] = x.read()
    for f, texte in fabriquees.items():
        textes[(C.DEPOT_DES_CIRCUITS_PUBLIC, f)] = texte
    recensees = set(textes) | {(C.DEPOT_DES_CIRCUITS_PUBLIC, f) for f in familles}
    sortie = []
    if choisi("K1"):
        ecarts = [f"lecture : {erreur}"] if erreur or not fabriquees or not familles else []
        ecarts += [f"{d}/{f} non classée" for d, f in sorted(recensees - set(table))]
        ecarts += [f"{d}/{f} classée mais absente du dépôt, du fabricant et de circuits_publics_a_installer/"
                   for d, f in sorted(set(table) - recensees)]
        ecarts += [f"{d}/{f} sans « bloque » booléen ou sans raison" for (d, f), e in sorted(table.items())
                   if not isinstance(e.get("bloque"), bool) or not str(e.get("raison", "")).strip()]
        ecarts += [f"{d}/{f} : name « {nom_d_une_fiche(x)} », table « {table[(d, f)].get('nom')} »"
                   for (d, f), x in sorted(textes.items()) if (d, f) in table and nom_d_une_fiche(x) != table[(d, f)].get("nom")]
        sortie.append(("K1", not ecarts, f"K1 chaque fiche ({len(recensees)} recensées) est classée sous son vrai nom : "
                                         + ("ok" if not ecarts else " ; ".join(ecarts[:6]))))
    if choisi("K2"):
        ecarts = []
        for (d, f), e in sorted(table.items()):
            if e.get("bloque") is False:
                if (d, f) not in textes:
                    ecarts.append(f"{d}/{f} déclarée non bloquante sans texte lisible")
                else:
                    ecarts += [f"{d}/{f} déclarée non bloquante : {x}" for x in C.ecarts_d_un_circuit_a_pointe_figee(textes[(d, f)])[:2]]
        for f in ("circuit_du_soir.yml", "certifier_la_version.yml"):
            if not C.ecarts_d_un_circuit_a_pointe_figee(fabriquees.get(f, "")):
                ecarts.append(f"{f} : aucun écart vu (le contrôle ne voit pas ce que la décision nomme)")
        sortie.append(("K2", not ecarts, "K2 les non bloquants ne touchent pas main, le soir et la certification si : "
                                         + ("ok" if not ecarts else " ; ".join(ecarts[:6]))))
    if choisi("K3"):
        ecarts = [nom for nom, texte, attendu in FICHES_DE_CALIBRAGE
                  if bool(C.ecarts_d_un_circuit_a_pointe_figee(texte)) != attendu]
        sortie.append(("K3", not ecarts, f"K3 calibrage des {len(FICHES_DE_CALIBRAGE)} fiches : "
                                         + ("ok" if not ecarts else "manqué : " + " ; ".join(ecarts))))
    return sortie


SABOTAGES = (
    ("S1 publication sautée", "LIVRER.py",
     "public, pub = publier_au_public(wt, branche)",
     "public, pub = cloner_le_public(branche), {'avant': '', 'apres': '', 'message': 'sauté'}"),
    ("S2 branche détachée pour publier", "LIVRER.py",
     "wt, jetable = worktree_nomme(racine, branche)",
     "wt, jetable = worktree_jetable(racine, f'origin/{branche}'), True"),
    ("S3 Cowork avant GitHub (verdict sans attendre le passage)", "LIVRER.py",
     "conclusion = suivre_le_passage(passage, plafond * 60, pas)\n"
     "            verdict, lignes = lire_les_resultats(racine, branche, passage, codes, pointe)",
     "conclusion, verdict, lignes = '?', 0, [(c, 0, '?', pointe) for c in codes]"),
    ("S4 pas d'attente de la file", "LIVRER.py",
     "        occ = passages_occupes(circuits)\n        if not occ:",
     "        occ = []\n        if not occ:"),
    ("S5 pas de redépôt après un refus « en cours »", "LIVRER.py",
     '        if "en cours ou en attente" in journal.stdout:', '        if False:'),
    ("S6 nom sans code ignoré", "LIVRER.py", "        if sans:\n            raise Arret(NOMS",
     "        if False:\n            raise Arret(NOMS"),
    ("S7 note non vérifiée", "LIVRER.py",
     'dire(f"ÉTAPE 1 — note de {branche} : " + verifier_la_note(racine, branche))', 'dire("ÉTAPE 1 sautée")'),
    ("S8 -B écrase un commit local", "LIVRER.py", "        if en_avance:\n", "        if False:\n"),
    ("S9 plafond ignoré", "LIVRER.py",
     "        if time.monotonic() >= fin:\n            raise Arret(TOMBE, f\"plafond atteint : {len(occ)}",
     "        if False:\n            raise Arret(TOMBE, f\"plafond atteint : {len(occ)}"),
    # A-1582 (20-12-2026) : la branche récupérée par refspec écrite, retirée de `main` ; puis la destination retirée
    ("S50a branche non récupérée par refspec écrite (A-1582)", "LIVRER.py",
     "        recuperer_la_branche(racine, branche)   # A-1582 : un clone au refspec étroit ne la ramène pas par « fetch origin »\n",
     ""),
    ("S50b refspec sans destination (A-1582)", "LIVRER.py",
     'REFSPEC_D_UNE_BRANCHE = "+refs/heads/{branche}:refs/remotes/origin/{branche}"',
     'REFSPEC_D_UNE_BRANCHE = "refs/heads/{branche}"'),
    ("S10 installation pendant un passage (A-818)", "INSTALLER.py", "            if occupes:\n", "            if False:\n"),
    # 11-12-2026 : un import de plus, à son chargement, d'un programme RÉEL du dépôt que la copie ne porte pas : le cas
    # IMP doit rougir (le sabotage est posé APRÈS la copie, comme tous les autres)
    ("IMPa un programme du dépôt importé au chargement, absent de la copie", "INSTALLER.py",
     "import RESULTATS_DES_EPREUVES_LONGUES as RL", "import RESULTATS_DES_EPREUVES_LONGUES as RL\nimport PORTES_DU_PREMIER_VERDICT"),
    # Lot INSTFIX (02-12-2026) : le juge est ETAT_DES_TRAVAUX.est_deployable, appelé par INSTALLER ; S12 garde son sens
    ("S12 verdict lu au début seulement", "INSTALLER.py", "    if not E.est_deployable(valeur):",
     '    if not valeur.startswith("DÉPLOYABLE"):'),
    ("V1 (INSTFIX) l'ancien juge d'INSTALLER revient : « DÉPLOYABLE » seul", "INSTALLER.py",
     "    if not E.est_deployable(valeur):", '    if valeur != "DÉPLOYABLE":'),
    ("V2 (INSTFIX) la question à Jean-Luc ignorée", "INSTALLER.py", "    if question:", "    if False:"),
    ("V3 (INSTFIX) la forme A-1057 refusée par le juge", "ETAT_DES_TRAVAUX.py",
     '    return MOTIF_DEPLOYABLE.match(re.sub(r"[*`_]", "", verdict).strip()) is not None',
     '    return re.sub(r"[*`_]", "", verdict).strip() == "DÉPLOYABLE"'),
    ("V4 (INSTFIX) un reste admis après la parenthèse", "ETAT_DES_TRAVAUX.py", "[^()]*\\))?$", "[^()]*\\).*)?$"),
    # N-28 (RELU de Cowork sur 6f2775bf3) : depuis N-26, INSTALLER délègue la règle à LIVRER.est_cowork ; l'ancre suit
    ("S13 auteur du RELU non vérifié", "INSTALLER.py", "    if not L.est_cowork(auteur):", "    if False:"),
    ("D2 renommage suivi : programme rangé en archives/ accepté", "LIVRER.py",
     '"diff", "--no-renames", "--name-only", "-z"', '"diff", "--name-only", "-z"'),
    # 09-12-2026 : depuis D-B, la queue d'une version passe par INSTALLER.code_entre ; D2 garde LIVRER (cas L20),
    # D2i éprouve la même propriété dans INSTALLER (cas I11b : un .json rangé, que est_executable ne voit pas).
    ("D2i renommage suivi dans INSTALLER : fichier de code rangé en archives/ accepté", "INSTALLER.py",
     '"diff", "--no-renames", "--name-only", "-z"', '"diff", "--name-only", "-z"'),
    # D5 retiré (N-28) : la règle vit dans LIVRER.est_cowork, éprouvée par D5q ci-dessous.
    ("D13 branche déjà dans main réinstallée", "INSTALLER.py", '"--is-ancestor", ref, "origin/main").returncode == 0:',
     '"--is-ancestor", ref, "origin/main").returncode == 99:'),
    ("D6 lecteur du registre sans contrôle de l exécutant", "LIVRER.py",
     '        if d["executant"] not in c.EXECUTANTS_DES_TRAVAUX:\n', '        if False:\n'),
    ("S14 code changé après la relecture accepté", "INSTALLER.py", "    if hors:\n", "    if False:\n"),
    ("S15 doublon non vu", "QUI_FAIT_QUOI.py", "        if len(executants) > 1:", "        if False:"),
    ("S16 Cowork avant GitHub non vu", "QUI_FAIT_QUOI.py", "    incoherents += cowork_avant_github(retenus)", "    pass"),
    ("S16j branche de jeu lue (RJ-4)", "QUI_FAIT_QUOI.py",
     '                                               if r and not branche_de_jeu(r[len("refs/remotes/origin/"):])]',
     "                                               if r]"),
    ("S17 registre cru sans GitHub", "QUI_FAIT_QUOI.py",
     '        if not fini and not vivant:\n', '        if False:\n'),
    ("S19 borne relâchée d'un octet (20-12-2026)", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     "    if taille > TAILLE_DE_DEMANDE:\n", "    if taille > TAILLE_DE_DEMANDE + 1:\n"),
    ("S20 borne resserrée d'un octet (20-12-2026)", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     "    if taille > TAILLE_DE_DEMANDE:\n", "    if taille >= TAILLE_DE_DEMANDE:\n"),
    ("S21 refus de taille avalé par LIVRER (20-12-2026)", "LIVRER.py",
     "    except ValueError as e:\n        raise Arret(ROUGE, str(e))", "    except ValueError as e:\n        raise Arret(TOMBE, str(e))"),
    ("S18 clone public laissé après un refus", "LIVRER.py",
     "    except BaseException:\n        shutil.rmtree(public, ignore_errors=True)\n        raise",
     "    except BaseException:\n        raise"),
    # Les six sabotages du relecteur neuf du 20-11-2026 (M1 à M6), puis ceux de la réparation du soir (P1 à P7).
    ("M1 épreuve absente comptée verte (LIVRER)", "LIVRER.py",
     '                lignes.append((c, "ABSENTE", "?", ""))\n                code = 2',
     '                lignes.append((c, 0, "?", ""))'),
    ("M1i épreuve sans preuve acceptée (INSTALLER)", "INSTALLER.py",
     "        if not retenus:\n            raise L.Arret(REFUS",
     "        if not retenus:\n            continue\n            raise L.Arret(REFUS"),
    ("M2 passage « queued » ignoré (LIVRER)", "LIVRER.py",
     '            if p.get("status") != "completed":\n                occupes.append',
     '            if p.get("status") == "in_progress":\n                occupes.append'),
    ("M2i passage « queued » ignoré (INSTALLER)", "INSTALLER.py",
     'ETATS_VIVANTS = ("queued", ', 'ETATS_VIVANTS = ('),
    ("M3 deux passages départagés en silence", "LIVRER.py",
     "                if len(vus) > 1:\n", "                if False:\n"),
    ("M4 filtre createdAt retiré", "LIVRER.py",
     '                       if q.get("createdAt", "") >= p.get("createdAt", "")]', '                       ]'),
    ("M5 pointe relue hors de l'histoire acceptée", "INSTALLER.py",
     '    if not relue or L.git(racine, "merge-base", "--is-ancestor", relue, ref).returncode != 0:',
     '    if not relue:'),
    ("M6 code non nul de RESULTAT.json ignoré", "INSTALLER.py",
     '        if res.get("code_de_sortie") != 0 and not code_1_tolere(racine, table_lue.get(code), code, passage, res):',
     '        if False:'),
    # 09-12-2026, décision de Jean-Luc du 07-12-2026 (« 2 ») : la tolérance du code 1 et ses trois gardes.
    ("TOL1 tout code non nul toléré", "INSTALLER.py",
     '    if type(res.get("code_de_sortie")) is not int or res.get("code_de_sortie") != 1 or not isinstance(entree, dict):',
     '    if not isinstance(entree, dict):'),
    ("TOL2 la sortie n'est plus lue", "INSTALLER.py",
     '    if not (bool(non_vides) and non_vides[-1].startswith(prefixe) and rx.search(non_vides[-1]) is not None):',
     '    if False:'),
    ("TOL4 toute ligne du préfixe suffit (G-11)", "INSTALLER.py",
     '    if not (bool(non_vides) and non_vides[-1].startswith(prefixe) and rx.search(non_vides[-1]) is not None):',
     '    if not any(rx.search(x) for x in non_vides):'),
    ("TOL5 un vrai JSON passe pour 1 (G-13)", "INSTALLER.py",
     '    if type(res.get("code_de_sortie")) is not int or res.get("code_de_sortie") != 1 or',
     '    if res.get("code_de_sortie") != 1 or'),
    ("TOL3 tolérance sans clé déclarée", "INSTALLER.py",
     '    motif = entree.get(CLE_DE_LA_TOLERANCE)',
     '    motif = entree.get(CLE_DE_LA_TOLERANCE) or "."; entree = dict(entree, **{CLE_DU_PREFIXE: "BILAN : "})'),
    # 16-12-2026, A-1485 (décision de Jean-Luc du 16-12-2026 à 20h09) : la tolérance du placebo, étroite.
    ("TOLP1 lignes ROUGE ou IMPOSSIBLE ignorées", "INSTALLER.py",
     '        if rx_refus is None or any(rx_refus.search(ligne) for ligne in non_vides):',
     '        if False:'),
    ("TOLP2 tranche sans l'entrée de sa famille", "INSTALLER.py",
     '                rendu[forme % (famille, k)] = e', '                pass'),
    # 16-12-2026, superviseur R-759 tour 7 (réserve de périmètre sur A-1485) : retirer la borne des lignes examinées
    # par les experts doit faire rougir TP4 (la sonde « rejet@0,05=0.4000 AU-DESSUS » et le cas non examiné passeraient)
    ("TOLP3 liste des lignes examinées ignorée", "INSTALLER.py",
     '    if CLE_DES_LIGNES_EXAMINEES in entree:', '    if False:'),
    # 17-12-2026, superviseur R-759 (« ARRÊTER ET SIMPLIFIER ») : la tolérance par empreinte exacte des quatre lignes
    # examinées remplace l'analyseur du texte (TOLP4 à TOLP6 du plancher, du n et des comptes bruts, retirés avec lui) ;
    # chacun de ces sabotages doit rougir TP4.
    ("TOLP4 comparaison d'empreinte neutralisée", "INSTALLER.py",
     '        if (tranche, emp) not in connues:', '        if False:'),
    ("TOLP5 tranche de la ligne ignorée", "INSTALLER.py",
     '        if (tranche, emp) not in connues:', '        if emp not in {x for _, x in connues}:'),
    ("TOLP6 même ligne deux fois tolérée", "INSTALLER.py",
     '        if emp in vues:', '        if False:'),
    ("TOLP7 cas du verdict non confrontés aux lignes", "INSTALLER.py",
     '            and sorted(au_verdict) == sorted(signales))', '            or True)'),
    ("P1 plantage lu comme refus (INSTALLER)", "INSTALLER.py",
     "un plantage n'est jamais lu comme un refus\n            code = PLANTAGE",
     "un plantage n'est jamais lu comme un refus\n            code = REFUS"),
    ("P2 plantage lu comme étape tombée (LIVRER)", "LIVRER.py",
     "jamais lu comme un verdict ni comme un refus\n        code = PLANTAGE",
     "jamais lu comme un verdict ni comme un refus\n        code = TOMBE"),
    ("P3 poussée sans rebase sur un tiers", "LIVRER.py",
     '        if git(wt, "pull", "-q", "--rebase", "origin", branche).returncode != 0:', '        if True:'),
    ("P4 pointe jouée non vérifiée (LIVRER)", "LIVRER.py", "                if jouee != pointe:\n",
     "                if False:\n"),
    ("P5 même code sans regarder le code (INSTALLER)", "INSTALLER.py",
     "    return not code_entre(racine, jouee, relue, ecrits_sur_main=ecrits_sur_main)", "    return True"),
    ("P6 REPUBLIER publie un public déjà égal", "REPUBLIER.py", "        if not reste:\n", "        if False:\n"),
    ("P7 REPUBLIER --verifier toujours égal", "REPUBLIER.py", "    if reste:\n        n = len",
     "    if False:\n        n = len"),
    # Les réparations des défauts N-3 à N-6 du RELU de Cowork sur 0f18a8d2a (21-11-2026) ; N-1 : D13 ci-dessus.
    ("N3a « aucune » cru sans regarder le code (LIVRER)", "LIVRER.py",
     "        change = code_change_par(wt, pointe) if not codes else []", "        change = []"),
    ("N3b « aucune » cru sans regarder le code (INSTALLER)", "INSTALLER.py",
     '    change = code_change_par(racine, relue) if etat == "aucune" else []', "    change = []"),
    ("N3c « aucune autre que `X` » lu comme « aucune »", "LIVRER.py",
     "            if nomme:   # « aucune", "            if False:   # « aucune"),
    ("N4a fabricant muet cru égal (REPUBLIER)", "REPUBLIER.py",
     "        if r.returncode == 0 and not reecrits:", "        if False:"),
    ("N4b fichier ignoré écrit non vu", "LIVRER.py",
     '    reste = "\\n".join([x for x in [reste] if x] + ["!! " + x for x in ecrits_ignores])', "    reste = reste"),
    ("N4c clone de contrôle muet accepté (LIVRER)", "LIVRER.py",
     "        if refait.returncode == 0 and not reecrits:", "        if False:"),
    ("N5 fusion inachevée laissée au worktree de main", "INSTALLER.py",
     'en fusion inachevée\n        L.git(wt, "merge", "--abort")\n        raise', "en fusion inachevée\n        raise"),
    ("N6 fiche de pousser qui promet INSTALLER", "LIVRER.py",
     "② CONTEXTE D'APPEL — `main` (bloc finally) et QUI_FAIT_QUOI « noter ». PAS INSTALLER",
     "② CONTEXTE D'APPEL — `main` (bloc finally), INSTALLER (commit de fusion), QUI_FAIT_QUOI « noter ». PAS INSTALLER"),
    # N-7 et N-11 du RELU de Cowork sur 2b62e3f2e (21-11-2026)
    ("N2a INSTALLER sans l'appel à REPUBLIER", "INSTALLER.py",
     "        code, raison = republier_apres_installation(racine)\n", "        pass\n"),
    ("N2b échec de REPUBLIER rendu comme 0", "INSTALLER.py", "PUBLIC_EN_RETARD = 4 ", "PUBLIC_EN_RETARD = 0 "),
    ("N7 retard du public lu par personne", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     "             + ROUGIR_SI_LE_PUBLIC_EST_EN_RETARD\n", ""),
    ("N11 continue-on-error retiré de public_a_jour", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     "        id: public_a_jour\n        continue-on-error: true\n", "        id: public_a_jour\n"),
    # Les réparations du RELU de Cowork sur 4e4dc386f (N-20, N-21) et sur e7b230083 (N-13, N-14, N-15, D-5), 21-11-2026
    ("N20 contrôle --verifier d'INSTALLER ignoré", "INSTALLER.py", "        if v.returncode != 0:\n",
     "        if False:\n"),
    ("N21 vérification avec le fabricant du clone du Chat", "INSTALLER.py",
     '"--verifier", "--fabricant-du-prive", wt, public]', '"--verifier", wt, public]'),
    ("N13 commit de fusion refusé sans abandon de la fusion", "INSTALLER.py",
     '        a = L.git(wt, "merge", "--abort")\n', '        a = L.git(wt, "status")\n'),
    ("N14 énumération de ce qui s'exécute revenue", "LIVRER.py",
     "    return changes_hors_permis(racine, base.stdout.strip(), pointe)",
     '    return [c for c in changes_hors_permis(racine, base.stdout.strip(), pointe)\n'
     '            if c.startswith(("programmes/", "tests/outils/", ".github/"))]'),
    ("N15 chemins non ASCII entre guillemets", "LIVRER.py",
     '"--name-only", "-z", avant, apres)', '"--name-only", "-c", avant, apres)'),
    ("D5q auteur de Cowork lu comme sous-chaîne (LIVRER.est_cowork, N-26)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK', '    return any(n in auteur.strip().casefold() for n in NOMS_DE_COWORK)'),
    # N-24 du RELU de Cowork sur 13988dfbd (21-11-2026) : un --verifier « invérifiable » (2) accepté comme égal
    ("N24 --verifier invérifiable accepté (INSTALLER)", "INSTALLER.py", "        if v.returncode != 0:\n",
     "        if v.returncode == 1:\n"),
    # N-30 du RELU de Cowork sur 6f2775bf3 (22-11-2026) : un auteur qui commence par « cowork » n'est pas Cowork
    ("N30 auteur de Cowork lu comme préfixe (LIVRER.est_cowork)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK', '    return auteur.strip().casefold().startswith("cowork")'),
    # N-32 du RELU de Cowork sur ba1340283 (22-11-2026) : la casse et la fin du nom ne sont plus sans dents
    ("N32a casse non ignorée (LIVRER.est_cowork, I29)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK', '    return unicodedata.normalize("NFC", auteur).strip() in NOMS_DE_COWORK'),
    ("N32b auteur de Cowork lu comme fin de nom (LIVRER.est_cowork, I31)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK', '    return auteur.strip().casefold().endswith("cowork")'),
    # N-31 du même RELU : un nom inconnu dans --saboter= ou --cas= rendait « TOUT PASSE » sans rien jouer (R-734)
    # N-35 du RELU de Cowork sur 35f8fde7a : une règle d'auteur plus large (ponctuation ignorée) doit faire tomber un cas
    # 17-12-2026 : le nom des tâches planifiées retiré de la liste fermée → I29b doit tomber
    ("SIG1 nom des tâches planifiées retiré (LIVRER.NOMS_DE_COWORK, I29b)", "LIVRER.py",
     'NOMS_DE_COWORK = frozenset({"cowork", "cowork (tâche planifiée)"})', 'NOMS_DE_COWORK = frozenset({"cowork"})'),
    ("SIG2 un motif « commence par cowork ( » ajouté à la liste (I29f)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK',
     '    return (lambda a: a in NOMS_DE_COWORK or a.startswith("cowork ("))(unicodedata.normalize("NFC", auteur).strip().casefold())'),
    ("N35 auteur de Cowork lu sans ponctuation (LIVRER.est_cowork, I32)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK', '    return unicodedata.normalize("NFC", auteur).strip().casefold().replace("-", "") in NOMS_DE_COWORK'),
    # N-34 du même RELU : une OPTION inconnue ou un argument en trop rendait « TOUT PASSE » sans rien jouer
    ("N34 option inconnue acceptée (N34)", "EPREUVE.py",
     "    if inconnues_o or en_trop:   # N-34 " + "/ R-734", "    if False:   # N-34 " + "/ R-734"),
    ("N31a nom de sabotage inconnu accepté (N31)", "EPREUVE.py",
     "        if inconnus_s:   # N-31 " + "/ R-734", "        if False:   # N-31 " + "/ R-734"),
    ("N31b nom de cas inconnu accepté (N31)", "EPREUVE.py",
     "        if inconnus_c:   # N-31 " + "/ R-734", "        if False:   # N-31 " + "/ R-734"),
    # N-29 du RELU de Cowork sur 6f2775bf3 (22-11-2026) : un sabotage par `except` de republier_apres_installation
    # Lot TRANCHES (A-1147, 02-12-2026) : chaque morceau de la correction, retiré, doit faire tomber T1, T2 ou T3
    ("T1a code de tranche non reconnu par LIVRER", "LIVRER.py",
     "        code = nom if (nom in table or nom in tranches) else", "        code = nom if (nom in table) else"),
    ("T1b borne de famille ignorée", "LIVRER.py",
     "tranches.update(forme_de_tranche % (code, k) for k in range(n))",
     "tranches.update(forme_de_tranche % (code, k) for k in range(n + 1))"),
    ("T2a INSTALLER sans la forme des tranches", "INSTALLER.py",
     "    codes, sans, etat = L.codes_a_jouer(note.stdout, table_lue, L.constantes_du_fabricant(racine))",
     "    codes, sans, etat = L.codes_a_jouer(note.stdout, table_lue, None)"),
    # Lot TRANCHES-GÉNÉRIQUES (09-12-2026) : familles entières exigées, une seule lecture des notes
    ("T4a exigence des familles entières retirée", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     "    if incompletes:\n        raise ValueError", "    if False:\n        raise ValueError"),
    ("T5a famille nommée seule non dépliée", "FABRIQUER_LE_CIRCUIT_PUBLIC.py",
     "[FORME_D_UNE_TRANCHE % (c, k) for k in range(familles[c])] if c in familles else [c]", "[c]"),
    ("T7a une puce lue pour son premier code seulement", "LIVRER.py",
     "        if code is not None and autres:", "        if False:"),
    ("T6a dépliage retiré dans ETAT", "ETAT_DES_TRAVAUX.py",
     "    codes, sans, etat = livrer.codes_a_jouer(note, table, fab)",
     "    codes, sans, etat = livrer.codes_a_jouer(note, table, dict(fab, deplier=None))"),
    # depuis le lot TRANCHES-GÉNÉRIQUES (09-12-2026), la découpe vit dans DECOUPER_EN_TRANCHES.py, copié à côté
    ("T3a une tranche perd un sabotage", "DECOUPER_EN_TRANCHES.py",
     "    return [x for i, x in enumerate(elements) if i % n == k]",
     "    return [x for i, x in enumerate(elements) if i % n == k and i != 1]"),
    ("T3b tranche hors bornes acceptée", "DECOUPER_EN_TRANCHES.py",
     "    if not (_entier(k) and _entier(n)) or n < 1 or not 0 <= k < n:",
     "    if not (_entier(k) and _entier(n)) or n < 1:"),
    ("T3c tranche vide jouée", "DECOUPER_EN_TRANCHES.py", "    if not choisis:\n        raise TrancheRefusee",
     "    if False:\n        raise TrancheRefusee"),
    # RÉPARTITEUR DE TRAVAUX, file d'intégration (09-12-2026, G4 du superviseur) : chaque verrou retiré fait tomber F
    ("G0 verrous de la base éprouvée jamais appelés", "INSTALLER.py",
     "    verifier_la_base_eprouvee(racine, relue)   # G1", "    pass   # G1"),
    ("G1a fusion au code non éprouvé acceptée", "INSTALLER.py", "                if apporte:\n", "                if False:\n"),
    ("G1b tolérance des notes élargie au code", "INSTALLER.py",
     "                apporte = code_entre(racine, base.stdout.strip(), p)\n", "                apporte = []\n"),
    ("G2a commit de code direct sur main accepté", "INSTALLER.py", "        if direct:\n", "        if False:\n"),
    ("G2b chemins des robots élargis à tout", "INSTALLER.py",
     "        tolere = note or (ecrits_sur_main and any(r.fullmatch(x) for r in ROBOTS))\n",
     "        tolere = True\n"),
    # écart 3 du superviseur R-759 (09-12-2026) : la propriété, pas les dossiers
    ("G2c exécutable toléré dans un dossier permis", "INSTALLER.py",
     "        if not tolere or est_executable(racine, avant, apres, x):\n", "        if not tolere:\n"),
    ("G2d robots déclarés par préfixe de dossier", "INSTALLER.py",
     "any(r.fullmatch(x) for r in ROBOTS)", "any(x.startswith(('donnees/', 'demandes/')) for r in ROBOTS)"),
    ("G2e fiche de stratégie prise pour une donnée", "INSTALLER.py",
     "        if mode in (\"100755\", \"120000\") or texte.startswith(\"#!\") or any(", "        if mode in (\"100755\", \"120000\") or texte.startswith(\"#!\") or False and any("),
    # superviseur R-759 n°2 (09-12-2026) : la fusion truquée (A1, A1c) et l'égalité stricte des notes (A2)
    ("G1c arbre de la fusion jamais contrôlé", "INSTALLER.py",
     "            verifier_l_arbre_de_la_fusion(racine, c, parents)   # G1-arbre", "            pass   # G1-arbre"),
    ("G1d arbre comparé sans le code", "INSTALLER.py",
     "    ajoute = code_entre(racine, arbre, fusion)\n", "    ajoute = []\n"),
    ("A2a notes reconnues par leur seul début", "INSTALLER.py",
     '(p.endswith("/") and x.startswith(p))', "x.startswith(p)"),
    # D-B du relecteur neuf sur ca4ecc33e (09-12-2026) : les queues d'une version passent par code_entre
    ("DBa exécutable de echanges/ toléré après la pointe relue", "INSTALLER.py",
     "    hors = code_entre(racine, relue, ref, ecrits_sur_main=False)   # D-B",
     "    hors = L.changes_hors_permis(racine, relue, ref)   # D-B"),
    ("DBb pointe jouée « même code » malgré un exécutable", "INSTALLER.py",
     "    return not code_entre(racine, jouee, relue, ecrits_sur_main=ecrits_sur_main)",
     "    return not L.changes_hors_permis(racine, jouee, relue)"),
    # A-1355 (10-12-2026) : un binaire lu au commit ne fait jamais tomber la garde ; décodage strict → BIN1 tombe
    ("BINa binaire décodé en strict par lire_au_commit", "INSTALLER.py",
     '.decode("utf-8", errors="replace")[:4096]', '.decode("utf-8")[:4096]'),
    ("DBc « aucune » cru avec un exécutable sous echanges/", "INSTALLER.py",
     "    return code_entre(racine, base.stdout.strip(), relue, ecrits_sur_main=False)\n",
     "    return L.code_change_par(racine, relue)\n"),
    # R-767 (décision de Jean-Luc du 09-12-2026 à 19h06) : la base relue
    ("BR0 base relue jamais contrôlée", "INSTALLER.py",
     "    verifier_la_base_relue(racine, texte, relue)   # R-767", "    pass   # R-767"),
    ("BR1 base relue non confrontée à main", "INSTALLER.py",
     '    if L.git(racine, "merge-base", "--is-ancestor", base, officielle).returncode != 0:\n',
     "    if False:\n"),
    ("G5a conflit de code tranché par le programme", "INSTALLER.py",
     "all(c.startswith(NOTES_REECRITES_PAR_CHAQUE_VERSION) for c in chemins)", "True"),
    ("G5b conflit de notes jamais résolu", "INSTALLER.py",
     "    if m.returncode != 0 and not conflits_de_notes_resolus(wt, branche):", "    if m.returncode != 0:"),
    ("N29a arrêt prévu de la vérification rendu comme 0", "INSTALLER.py",
     '        return PUBLIC_EN_RETARD, f"vérification impossible : {e.args[1]}"', '        return INSTALLE, ""'),
    ("N29b autre exception de la vérification rendue comme 0", "INSTALLER.py",
     '        return PUBLIC_EN_RETARD, f"{type(e).__name__} : {e}"', '        return INSTALLE, ""'),
    # Décision de Jean-Luc du 09-12-2026 à 17h23 (A-818 assoupli) : chaque morceau, retiré, fait tomber un cas I ou K
    ("A818a circuit connu toujours toléré", "INSTALLER.py",
     '    if entree.get("bloque") is not False:\n        return True, entree.get("raison", "")',
     '    if False:\n        return True, entree.get("raison", "")'),
    ("A818b circuit inconnu toléré", "INSTALLER.py",
     "    if entree is None:\n        return True,", "    if entree is None:\n        return False,"),
    ("A818c dépôt du passage ignoré", "INSTALLER.py",
     "    entree = C.CIRCUITS_ET_MAIN.get((depot, fichier)) if fichier",
     "    entree = C.CIRCUITS_ET_MAIN.get((C.DEPOT_DES_CIRCUITS_PUBLIC, fichier)) if fichier"),
    ("A818d ancienne règle : tout passage bloque", "INSTALLER.py",
     "                (bloquants if bloque else toleres)", "                (bloquants if True else toleres)"),
    ("A818m branche du passage ignorée (superviseur R-759)", "INSTALLER.py",
     "    if not (isinstance(branche, str) and branche.startswith(PREFIXE_DES_VERSIONS_EN_ATTENTE)):",
     "    if False:"),
    ("A818n états en attente non interrogés (superviseur R-759)", "INSTALLER.py",
     'ETATS_VIVANTS = ("queued", "in_progress", "waiting", "pending", "requested")', 'ETATS_VIVANTS = ("in_progress",)'),
    ("A818o fenêtre dépassée crue complète", "INSTALLER.py",
     'or lu["total_count"] > len(passages):', 'or False:'),
    ("A818e table : circuit du soir déclaré non bloquant", "CONTRATS_DES_FICHIERS.py",
     '"nom": "Circuit du soir", "bloque": True,', '"nom": "Circuit du soir", "bloque": False,'),
    ("A818f table : une fiche retirée", "CONTRATS_DES_FICHIERS.py",
     '    (DEPOT_DES_CIRCUITS_PRIVE, "comparer_google_abc.yml"): {', '    (DEPOT_DES_CIRCUITS_PRIVE, "comparer_google_abc_RETIREE"): {'),
    ("A818g table : nom faux", "CONTRATS_DES_FICHIERS.py",
     '"nom": "Series longues de sabotages",', '"nom": "Series longues",'),
    ("A818p table : épreuves longues déclarées bloquantes", "CONTRATS_DES_FICHIERS.py",
     '"nom": "Epreuves longues d\'un tenant", "bloque": False,', '"nom": "Epreuves longues d\'un tenant", "bloque": True,'),
    ("A818h poussée nue non vue", "CONTRATS_DES_FICHIERS.py",
     '            elif m.group(1) == "push" and ":refs/heads/" not in reste:', '            elif False:'),
    ("A818i clone non vu", "CONTRATS_DES_FICHIERS.py",
     '            if m.group(1) == "clone":', '            if False:'),
    ("A818j main nommée non vue", "CONTRATS_DES_FICHIERS.py",
     "        if MOTIF_DE_MAIN_NOMMEE.search(ligne):", "        if False:"),
    ("A818k autre dépôt sans ref non vu", "CONTRATS_DES_FICHIERS.py",
     "and not any(REF_D_UNE_POINTE_FIGEE.match(s) for s in pas):", "and False:"),
    ("A818l commande git lue n'importe où (sur-détection)", "CONTRATS_DES_FICHIERS.py",
     'r"\\bgit(?:\\s+(?:-[Cc]\\s+\\S+|-\\S+|\\"\\$\\{?\\w+(?:\\[@\\])?\\}?\\"))*\\s+([a-z-]+)\\b"', 'r"\\bgit\\b[^\\n]*?\\s(clone|push)\\b"'),
    # Superviseur R-759 (17-12-2026) : SC-1, le pré-filtre « --author=cowork » remis → Q9 doit tomber ; §5, la mise
    # en forme NFC retirée → I29g doit tomber. En FIN de liste : le rang des autres sabotages ne bouge pas.
    ("SC1 pré-filtre --author=cowork remis (QUI_FAIT_QUOI, Q9)", "QUI_FAIT_QUOI.py",
     '        log = L.git(racine, "log", "--format=%H %ci\\t%an", f"refs/remotes/origin/{d[\'branche\']}")',
     '        log = L.git(racine, "log", "--author=cowork", "--format=%H %ci\\t%an", f"refs/remotes/origin/{d[\'branche\']}")'),
    ("SIG3 mise en forme NFC retirée (LIVRER.est_cowork, I29g)", "LIVRER.py",
     '    return unicodedata.normalize("NFC", auteur).strip().casefold() in NOMS_DE_COWORK',
     '    return auteur.strip().casefold() in NOMS_DE_COWORK'),
    # A-1680 (28-12-2026) : le contrôle d'avant installation lancé par INSTALLER, et sa dérogation. En FIN de liste.
    ("CAa contrôle jamais lancé", "INSTALLER.py",
     "            trace = controler_avant(racine, branche, derogation)\n", '            trace = ""\n'),
    ("CAb un contrôle impossible ne refuse plus", "INSTALLER.py", 'if statut in ("ROUGE", "IMPOSSIBLE")}', 'if statut == "ROUGE"}'),
    ("CAc code et lignes qui se contredisent", "INSTALLER.py", " or (code == 0) == bool(refus):\n", ":\n"),
    ("CAd code de plantage accepté", "INSTALLER.py", " or code not in (0, 3, 4) or", " or"),
    ("CAe sortie muette acceptée", "INSTALLER.py", "    if not lignes or code not in", "    if code not in"),
    ("CAf durée sans borne", "INSTALLER.py", "borne=BORNE_DU_CONTROLE)", "borne=None)"),
    ("CAg circuit ou GitHub : jamais « réessayer »", "INSTALLER.py", "REESSAYER if passager else REFUS", "REFUS"),
    ("CAh distant illisible lu comme un refus", "INSTALLER.py", ' or t.startswith("IMPOSSIBLE : distant : ")', ""),
    ("CAl fetch refusé rend 1", "INSTALLER.py", 'raise L.Arret(REESSAYER, "GitHub ne répond pas', 'raise L.Arret(REFUS, "GitHub ne répond pas'),
    ("CAi contrôle lancé après la relecture jugée", "INSTALLER.py",
     "            trace = controler_avant(racine, branche, derogation)\n"
     "            L.dire(\"ÉTAPE 0 — contrôle d'avant installation (R-775) : \" + (\"réussi\" if not trace else \"réussi, sauf la dérogation\"))\n"
     "            relue = juger_le_relu(racine, branche)\n",
     "            relue = juger_le_relu(racine, branche)\n"
     "            trace = controler_avant(racine, branche, derogation)\n"),
    ("CAj un avertissement refuse", "INSTALLER.py", 'if statut in ("ROUGE", "IMPOSSIBLE")}', 'if statut != "VERT"}'),
    ("CAk geste qui répare non repris", "INSTALLER.py", "gestes = dict(MOTIF_D_UN_GESTE.findall(p.stdout))", "gestes = {}"),
    ("DEa dérogation générale", "INSTALLER.py", '    admis = refus.pop(deroge, "") if deroge else ""\n',
     '    admis = refus.pop(deroge, "") if deroge else ""\n    refus = {} if deroge else refus\n'),
    ("DEb numéro inexistant accepté", "INSTALLER.py", "    if lu.returncode != 0 or not lignes:\n", "    if not lignes:\n        return\n    if False:\n"),
    ("DEc forme exacte non exigée", "INSTALLER.py", "    if not any(forme in x for x in lignes):\n",
     "    if not any(controle in x and branche in x for x in lignes):\n"),
    ("DEd numéro cherché partout dans la ligne", "INSTALLER.py", 'if re.match(r"\\|\\s*" +', 'if re.search(r"\\s*" +'),
    ("DEe décision lue sur le disque", "INSTALLER.py", '    lu = L.git(racine, "show", f"origin/main:{BACKLOG}")\n',
     '    lu = L.lancer(["cat", os.path.join(racine, BACKLOG)])\n'),
    ("DEf deux dérogations ou deux contrôles acceptés", "INSTALLER.py", "    if not m or len(options) != 1:\n", "    if not m:\n"),
    ("DEi dérogation absente du commit", "INSTALLER.py", 'f"\\n\\n{derogation}" if derogation else ""', '""'),
    ("DEj dérogation absente du registre", "INSTALLER.py", 'f" ; {derogation}" if derogation else ""', '""'),
    ("VOa l'épreuve relève tout /tmp", "EPREUVE.py", "    chez_nous = dossier_des_copies()\n", '    chez_nous = "/tmp"\n'),
    ("VOb LIVRER ignore le dossier donné", "LIVRER.py", 'os.environ.get("LIVRER_DOSSIER_DES_COPIES", "/tmp")', '"/tmp"'),
)


def imports_au_chargement(chemin):
    """Rend les noms des modules qu'un fichier Python importe À SON CHARGEMENT.

    ① RÔLE — La seule lecture des imports de cette épreuve, pour la copie et pour le cas IMP (R-708).
    ② CONTEXTE D'APPEL — `fermeture_au_chargement`, `cas_des_imports`.
    ③ ENTRÉE — `chemin` : un fichier Python.
    ④ CONDITIONS D'ENTRÉE — Le fichier s'analyse en Python, sinon SyntaxError.
    ⑤ SORTIE — UNE valeur : l'ensemble des noms de tête (« X » pour « import X.Y » ou « from X import … »).
      [rend: 1]
    ⑥ TRAITEMENT — Les instructions du niveau du module, y compris celles placées sous un « if » ou un « try » de ce
      niveau ; jamais celles d'une fonction ou d'une classe ; les imports relatifs sont ignorés.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — 11-12-2026 (couloir travail-mesure-objectif ; 10 tranches LivrerSabots ROUGES au passage
      48712844662, cas T2 et BIN1 : « ModuleNotFoundError: No module named 'RESULTATS_DES_EPREUVES_LONGUES' ») : depuis
      la branche des portes du premier verdict (A-1371 ①, commit ee46c19da), INSTALLER.py importe à son chargement
      programmes/RESULTATS_DES_EPREUVES_LONGUES.py (la lecture unique des résultats de GitHub), et la copie de cette
      épreuve, faite d'une liste écrite à la main (PROGRAMMES), ne le portait pas. Un import ajouté demain à un
      programme copié casserait de même. La copie suit donc une PROPRIÉTÉ du code : ce que les programmes copiés
      chargent. Le niveau du module seulement : c'est ce qui fait tomber le chargement ; suivre aussi les imports
      des fonctions ajouterait 24 programmes à la copie (relevé le 11-12-2026), que les cas n'ont jamais eus et dont
      l'effet sur eux n'est pas mesuré.
    ⑨ CE QUI CLOCHE — Un import fait dans une fonction (chargement paresseux) n'est pas suivi : s'il manque, le cas
      qui l'exécute tombe, nommé. Les chargements par chemin (importlib) ne sont pas suivis.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ou lève. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import ast as _ast
    noms = set()
    for n in _ast.parse(open(chemin, encoding="utf-8").read()).body:
        dedans = [n] if not isinstance(n, (_ast.If, _ast.Try)) else list(_ast.walk(n))
        for x in dedans:
            if isinstance(x, _ast.Import):
                noms |= {a.name.split(".")[0] for a in x.names}
            elif isinstance(x, _ast.ImportFrom) and x.module and not x.level:
                noms.add(x.module.split(".")[0])
    return noms


def fermeture_au_chargement(source, racines):
    """Rend les programmes à copier : les racines et, de proche en proche, chaque programme du dépôt qu'elles importent
    à leur chargement.

    ① RÔLE — Que la copie de l'épreuve se charge comme le dépôt. ② CONTEXTE D'APPEL — `copier_les_programmes`.
    ③ ENTRÉE — `source` : la racine du dépôt · `racines` : des noms de fichiers de programmes/ (PROGRAMMES).
    ④ CONDITIONS D'ENTRÉE — Chaque racine existe sous programmes/.
    ⑤ SORTIE — UNE valeur : la liste triée des noms de fichiers (« X.py »).
      [rend: 1]
    ⑥ TRAITEMENT — Point fixe : pour chaque fichier atteint, `imports_au_chargement` ; un nom X dont
      programmes/X.py existe dans la source est ajouté ; le reste (bibliothèque standard, modules installés) est laissé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir `imports_au_chargement` ⑧. Exemple mesuré le 11-12-2026 : les neuf racines plus
      RESULTATS_DES_EPREUVES_LONGUES.py, importé par INSTALLER.py.
    ⑨ CE QUI CLOCHE — `COPIER_POUR_LES_BOUCLES.deriver` et `DECLARER_UNE_STRATEGIE.programmes_du_juge` font d'autres
      fermetures, avec d'autres règles (les noms « X.py » cités dans un texte, les chargements dynamiques) : trois
      fermetures voisines, défaut R-708 déclaré, à réunir (BACKLOG).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main : chaque fichier n'est lu qu'une fois et le dossier est fini.
      [sort: non]
    """
    vus, a_lire = set(), list(racines)
    while a_lire:
        p = a_lire.pop()
        if p in vus:
            continue
        vus.add(p)
        for m in imports_au_chargement(os.path.join(source, "programmes", p)):
            if os.path.isfile(os.path.join(source, "programmes", m + ".py")) and m + ".py" not in vus:
                a_lire.append(m + ".py")
    return sorted(vus)


def cas_des_imports(progs, source):
    """IMP — chaque programme de la copie trouve, dans la copie, chaque programme du dépôt qu'il importe à son chargement.

    ① RÔLE — Éprouver la copie elle-même, avant les autres cas. ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : la copie · `source` : la racine du dépôt. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste d'un cas (nom, vrai, détail).
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque « .py » de la copie : `imports_au_chargement` ; un nom X dont programmes/X.py existe
      dans la source et pas dans la copie est un manque.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir `imports_au_chargement` ⑧ : sans ce cas, une copie incomplète se voyait seulement par les cas
      qui tombaient en chargeant le programme (T2, BIN1), sous un autre nom que la vraie cause. Le sabotage IMPa ajoute
      à INSTALLER.py de la copie un import d'un programme réel absent de la copie : IMP doit rougir.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if not choisi("IMP"):   # le nom est inscrit aux cas connus (VUS) : « --cas=IMP » le joue seul (superviseur R-759)
        return []
    manques = sorted("%s → %s.py" % (f, m) for f in os.listdir(progs) if f.endswith(".py")
                     for m in imports_au_chargement(os.path.join(progs, f))
                     if os.path.isfile(os.path.join(source, "programmes", m + ".py"))
                     and not os.path.isfile(os.path.join(progs, m + ".py")))
    return [("IMP", not manques, "IMP chaque programme de la copie trouve ce qu'il importe à son chargement : "
             + ("manques %s" % manques[:4] if manques else "aucun manque"))]


def cas_de_la_tolerance_du_placebo(progs, source):
    """TP1 à TP4 : la tolérance du code 1 du placebo (A-1485) — rend la liste des (nom, vrai si passé, détail).

    ① RÔLE — Éprouver la décision de Jean-Luc du 16-12-2026 à 20h09 (A-1485) : INSTALLER accepte le code 1 du placebo
      quand il SIGNALE un cas hors de la bande de Bradley, jamais quand il est ROUGE ou IMPOSSIBLE (une panne).
    ② CONTEXTE D'APPEL — `jouer`.
    ③ ENTRÉE — `progs` : la copie des programmes (sabotable) · `source` : la racine (la vraie table
      tests/LANCEMENT_DES_EPREUVES.json, le vrai fabricant, la vraie sortie tests/donnees_placebo/).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste, un élément par cas choisi.
      [rend: 1]
    ⑥ TRAITEMENT — (28-12-2026, A-1668 : la famille « Placebo » a quitté la table ; sa dernière entrée, gardée dans tests/donnees_placebo/, est
      remise dans la table en mémoire) Dans un sous-processus qui importe INSTALLER de `progs` : TP1 `entrees_des_tranches` sur la vraie table
      et le vrai fabricant → « PlaceboT2 » reçoit l'entrée « Placebo » ; TP2 `sortie_toleree` sur la VRAIE sortie de
      PlaceboT2 au passage GitHub 51602248630 (R-732, recopiée à l'octet par git show le 24-12-2026 :
      tests/donnees_placebo/SORTIE_PlaceboT2_51602248630.txt, dernière ligne « VERDICT : HORS BANDE DE BRADLEY (1 cas
      signalé(s) : meme_jour_10) … ») → tolérée ; TP3 la même sortie avec ① une ligne « ROUGE » glissée au milieu,
      ② une ligne « IMPOSSIBLE » glissée, ③ le verdict remplacé par « VERDICT : ROUGE (1 : sabotage grappe_meme_5) »,
      ④ le verdict VERT (pas de HORS BANDE) → chacune REFUSÉE ; TP1 exige aussi que la vraie entrée « Placebo » porte
      la liste des cas examinés par les experts (INSTALLER.CLE_DES_CAS_EXAMINES). TP4 (superviseur R-759, tour 7,
      16-12-2026 : la tolérance est bornée aux cas examinés) : les VRAIES sorties PlaceboT2, T5, T6, T8 du passage
      51602248630, 51610182758 et 51604135758 (recopiées par git show le 24-12-2026 sous tests/donnees_placebo/) → toutes tolérées ; refusées :
      ① la sonde du superviseur — T8 avec « rejet@0,05=0.4000 … AU-DESSUS » —, ② T8 à 0.0100 au seuil 0,005 (au-delà
      du plafond observé 0,009), ③ un cas hors bande non examiné (T2, « meme_jour_10 » renommé « meme_jour_1 » dans
      la ligne et au verdict), ④ une trace d'exception avant le verdict, ⑤ le verdict seul sans sa ligne de mesure,
      ⑥ une ligne « ÉCHEC … NE MORD PAS » sans « ROUGE » ; et (17-12-2026, PB-22 et PB-24 du RELU Cowork 200d78877,
      chacun ne touchant qu'UN contrôle, sur la vraie ligne de T2) ⑦ « rejet@0,005=0.0000 … x005=0 » (sous le plancher
      0,002), ⑧ « INCONNU@0,005=1000 » (sonde A' de Cowork, taux inchangé), ⑨ « n=999 » (part 2 ÷ 999 sous 5e-5 du
      taux affiché), ⑩ « INCONNU=5 », ⑪ « x005=3 » (comptes bruts en désaccord avec 0.0020). TP1 exige aussi la clé
      INSTALLER.CLE_DU_N_EXAMINE sur la vraie entrée « Placebo » (retirée le 17-12-2026). Depuis le 17-12-2026
      (superviseur R-759, « ARRÊTER ET SIMPLIFIER » : tolérance par EMPREINTE EXACTE des quatre lignes examinées,
      liée à leur tranche — `sortie_toleree` reçoit la tranche jouée), TP1 exige INSTALLER.CLE_DES_LIGNES_EXAMINEES ;
      chaque vraie sortie est jugée avec SA tranche ; TP4 refuse aussi ⑫ la ligne de T2 avec un octet ajouté (une
      espace finale), ⑬ la vraie sortie de T2 jugée en tranche PlaceboT5, ⑭ celle de T5 en PlaceboT2, ⑮ une tranche
      absente (None), ⑯ une 5e ligne HORS BANDE (celle de T5 glissée dans T2, verdict à 2 cas), ⑰ la ligne de T2
      deux fois (verdict à 2 cas), ⑱ le verdict de T2 nommant grappe_meme_5, ⑲ la vraie T2 jugée avec une table
      privée de l'empreinte de T2 (et la vraie T5 y reste tolérée : l'épreuve ne casse pas la table entière).
    ⑦ UNITÉ — Secondes (délai de 60 s).
    ⑧ POURQUOI — A-1485 : une exception étroite ; le sabotage qui retire le refus des lignes ROUGE/IMPOSSIBLE (TOLP1)
      ou la lecture des tranches (TOLP2) doit faire tomber TP3 ou TP1 ; celui qui ignore la liste des lignes
      examinées (TOLP3), neutralise la comparaison d'empreinte (TOLP4), ignore la tranche (TOLP5), tolère la même
      ligne deux fois (TOLP6) ou ne confronte plus le verdict aux lignes (TOLP7) doit faire tomber TP4.
    ⑨ CE QUI CLOCHE — L'appel de `entrees_des_tranches` dans `prouver_les_epreuves` n'est pas éprouvé par un monde
      complet ; TP3 ② et ③ tiennent aussi par la seule ligne finale.
    ⑩ EFFET — Un sous-processus, aucune écriture. ⑪ TERMINAISON — Rend la main ; l'appel est borné (60 s).
      [sort: non]
    """
    noms = [c for c in ("TP1", "TP2", "TP3", "TP4") if choisi(c)]
    if not noms:
        return []
    code = ("import sys, json; sys.path.insert(0, %r); sys.argv = ['x']\n"
            "import INSTALLER as I, LIVRER as L\n"
            "t = json.load(open(%r, encoding='utf-8'))['epreuves_longues']\n"
            "assert 'Placebo' not in t\n"
            "t['Placebo'] = json.load(open(%r, encoding='utf-8'))['Placebo']\n"
            "tr = I.entrees_des_tranches(t, L.constantes_du_fabricant(%r))\n"
            "e = tr.get('PlaceboT2')\n"
            "vrai = open(%r, encoding='utf-8').read()\n"
            "milieu = vrai.index('VERT      SABOTAGE DE LA BARRE')\n"
            "dernier = [x for x in vrai.splitlines() if x.strip()][-1]\n"
            "faux = [vrai[:milieu] + 'ROUGE     ÉPREUVE DE LA BARRE B1 : tombe\\n' + vrai[milieu:],\n"
            "        vrai[:milieu] + 'IMPOSSIBLE SABOTAGE DU LECTEUR non joué\\n' + vrai[milieu:],\n"
            "        vrai.replace(dernier, 'VERDICT : ROUGE (1 : sabotage grappe_meme_5)'),\n"
            "        vrai.replace(dernier, 'VERDICT : VERT (chaque cas dans la bande de Bradley aux deux seuils)')]\n"
            "d = %r\n"
            "vraies = [open(d + '/SORTIE_PlaceboT%%s.txt' %% c, encoding='utf-8').read() for c in ('2_51602248630', '5_51610182758', '6_51604135758', '8_51604135758')]\n"
            "t8 = vraies[3]\n"
            "verdict2 = [x for x in vrai.splitlines() if x.strip()][-1]\n"
            "ligne2 = [x for x in vrai.splitlines() if x.startswith('HORS BANDE')][0]\n"
            "faux4 = [t8.replace('rejet@0,05=0.0580 bande [0.0250 ; 0.0750] DANS', 'rejet@0,05=0.4000 bande [0.0250 ; 0.0750] AU-DESSUS'),\n"
            "         t8.replace('rejet@0,005=0.0090', 'rejet@0,005=0.0100'),\n"
            "         vrai.replace('meme_jour_10', 'meme_jour_1'),\n"
            "         vrai.replace(verdict2, 'Traceback (most recent call last):\\n  ValueError: x\\n' + verdict2),\n"
            "         vrai.replace(ligne2 + '\\n', ''),\n"
            "         vrai[:milieu] + 'ÉCHEC     SABOTAGE DE LA BARRE (borne haute retirée) NE MORD PAS\\n' + vrai[milieu:],\n"
            "         vrai.replace(ligne2, ligne2.replace('rejet@0,005=0.0020', 'rejet@0,005=0.0000').replace('x005=2', 'x005=0')),\n"
            "         vrai.replace(ligne2, ligne2.replace('INCONNU@0,005=0', 'INCONNU@0,005=1000')),\n"
            "         vrai.replace(ligne2, ligne2.replace(' n=1000 ', ' n=999 ')),\n"
            "         vrai.replace(ligne2, ligne2.replace(' INCONNU=0 ', ' INCONNU=5 ')),\n"
            "         vrai.replace(ligne2, ligne2.replace('x005=2', 'x005=3')),\n"
            "         vrai.replace(ligne2, ligne2 + ' ')]\n"
            "assert all(f != vrai for f in faux4[6:])\n"
            "faux4 = [(f, 'PlaceboT8' if i < 2 else 'PlaceboT2') for i, f in enumerate(faux4)]\n"
            "ligne5 = [x for x in vraies[1].splitlines() if x.startswith('HORS BANDE')][0]\n"
            "sans_t2 = dict(e, **{I.CLE_DES_LIGNES_EXAMINEES: [x for x in e[I.CLE_DES_LIGNES_EXAMINEES] if x.get('tranche') != 'PlaceboT2']})\n"
            "faux4 += [(vrai, 'PlaceboT5'), (vraies[1], 'PlaceboT2'), (vrai, None),\n"
            "          (vrai.replace(ligne2, ligne2 + '\\n' + ligne5).replace(verdict2, verdict2.replace('(1 cas signalé(s) : meme_jour_10)', '(2 cas signalé(s) : meme_jour_10, grappe_meme_5)')), 'PlaceboT2'),\n"
            "          (vrai.replace(ligne2, ligne2 + '\\n' + ligne2).replace(verdict2, verdict2.replace('(1 cas signalé(s) : meme_jour_10)', '(2 cas signalé(s) : meme_jour_10, meme_jour_10)')), 'PlaceboT2'),\n"
            "          (vrai.replace(verdict2, verdict2.replace('meme_jour_10', 'grappe_meme_5')), 'PlaceboT2')]\n"
            "assert I.sortie_toleree(sans_t2, vraies[1], 'PlaceboT5') is True\n"
            "faux4_sans = I.sortie_toleree(sans_t2, vrai, 'PlaceboT2')\n"
            "print(json.dumps([e is not None and e is t.get('Placebo') and len([k for k in tr if k.startswith('Placebo')]) == t['Placebo']['tranches']\n"
            "                  and isinstance(t['Placebo'].get(I.CLE_DES_LIGNES_EXAMINEES), list) and len(t['Placebo'][I.CLE_DES_LIGNES_EXAMINEES]) > 0,\n"
            "                  isinstance(e, dict) and I.sortie_toleree(e, vrai, 'PlaceboT2'),\n"
            "                  [isinstance(e, dict) and I.sortie_toleree(e, f, 'PlaceboT2') for f in faux],\n"
            "                  [isinstance(e, dict) and I.sortie_toleree(e, f, 'PlaceboT%%s' %% c) for f, c in zip(vraies, ('2', '5', '6', '8'))],\n"
            "                  [isinstance(e, dict) and I.sortie_toleree(e, f, tr_) for f, tr_ in faux4] + [faux4_sans]]))\n"
            % (progs, os.path.join(source, "tests", "LANCEMENT_DES_EPREUVES.json"),
               os.path.join(source, "tests", "donnees_placebo", "ENTREE_PLACEBO_RETIREE_28-12-2026.json"), source,
               os.path.join(source, "tests", "donnees_placebo", "SORTIE_PlaceboT2_51602248630.txt"),
               os.path.join(source, "tests", "donnees_placebo")))
    try:
        p = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60, cwd=progs)
        q1, q2, q3, q4v, q4f = json.loads(p.stdout.strip().splitlines()[-1])
    except (subprocess.TimeoutExpired, ValueError, IndexError) as x:   # R-734 : non joué n'est jamais vert
        return [(c, False, f"{c} non joué : {type(x).__name__}") for c in noms]
    r = {"TP1": (q1 is True, f"TP1 « PlaceboT2 » reçoit l'entrée de sa famille « Placebo » : {q1}"),
         "TP2": (q2 is True, f"TP2 la vraie sortie HORS BANDE de PlaceboT2 (51602248630) est tolérée : {q2}"),
         "TP3": (q3 == [False] * 4, "TP3 ligne ROUGE, ligne IMPOSSIBLE, verdict ROUGE, verdict VERT → refusées : "
                                   f"tolérées {q3}"),
         "TP4": (q4v == [True] * 4 and q4f == [False] * 19,
                 f"TP4 vraies T2/T5/T6/T8 tolérées {q4v} ; sonde 0.4000 AU-DESSUS, T8 à 0.0100, cas non examiné, "
                 f"Traceback, verdict seul, « NE MORD PAS », ↓ à 0.0000, INCONNU@0,005=1000, n=999, INCONNU=5, "
                 f"x005=3, un octet ajouté, ligne T2 en tranche T5, ligne T5 en tranche T2, tranche absente, 5e ligne "
                 f"HORS BANDE (celle de T5), ligne T2 deux fois, verdict au cas changé, empreinte T2 retirée de la "
                 f"table → refusées : tolérées {q4f}")}
    return [(c,) + r[c] for c in noms]


MOTIF_DU_CONTROLE_AVANT = re.compile(r"(CA|DE|VO)[a-z]")   # le nom d'un sabotage de l'étape ⓪ (A-1680), ou du voisin (VO1)


def jouer(progs, source, controle_avant=None):
    """Joue tous les cas ; rend la liste des (nom, vrai, détail).

    ① RÔLE — Un passage complet. ② CONTEXTE D'APPEL — `main`, et une fois par sabotage.
    ③ ENTRÉE — `progs` · `source` · `controle_avant` : None (tous les cas : la copie propre) ; pour une copie sabotée, vrai
      (les seuls cas de l'étape ⓪, `cas_du_controle_avant`) ou faux (tous les autres). Raison (29-12-2026) : ces cas
      ajoutent plus d'une minute, que chacun des 136 autres sabotages aurait payée sur GitHub sans rien apprendre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — Les familles de cas (dont N31, `cas_des_arguments`), puis R0 : aucune copie livrer_* laissée (celles trouvées sont
      effacées après le compte, `effacer_les_restes`). ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Mondes jetables. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    avant = laisses()
    r = cas_du_controle_avant(progs, source) + cas_du_voisin(progs, source) if controle_avant is not False else []
    if not controle_avant:
        r += (cas_des_imports(progs, source) + cas_livrer(progs, source) + cas_installer(progs, source) + cas_de_la_file(progs, source)
              + cas_republier(progs, source)
              + cas_qui_fait_quoi(progs, source) + cas_des_fiches(progs, source) + cas_des_arguments(progs, source)
              + cas_des_tranches(progs, source) + cas_des_circuits(progs, source) + cas_des_binaires(progs, source)
              + cas_de_la_tolerance_du_placebo(progs, source) + cas_de_la_taille_de_demande(progs, source))
    restes = effacer_les_restes(avant)
    r.append(("R0", not restes, f"R0 aucune copie livrer_* laissée : {len(restes)} laissé(s) {' '.join(restes[:3])}"))
    return r


def effacer_les_restes(avant):
    """Relève et efface les copies livrer_* que ce passage a laissées ; rend leurs chemins.

    ① RÔLE — Compter ce qui reste (R0), puis ne rien laisser. ② CONTEXTE D'APPEL — `jouer` ; le cas VO1.
    ③ ENTRÉE — `avant` : les copies déjà là au début (`laisses`). ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste triée des chemins effacés.
      [rend: 1]
    ⑥ TRAITEMENT — `laisses` moins `avant`, rmtree de chacun. ⑦ UNITÉ — — ⑧ POURQUOI — Voir `dossier_des_copies`.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Efface, dans le seul dossier de ce passage. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    restes = sorted(laisses() - avant)
    for d in restes:
        shutil.rmtree(d, ignore_errors=True)
    return restes


def laisses():
    """Rend l'ensemble des copies livrer_* présentes dans le dossier de ce passage.

    ① RÔLE — Voir ce que les programmes laissent derrière eux. ② CONTEXTE D'APPEL — `jouer`, `effacer_les_restes`.
    ③ ENTRÉE — —  ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble des chemins.
      [rend: 1]
    ⑥ TRAITEMENT — os.listdir de `dossier_des_copies`. ⑦ UNITÉ — — ⑧ POURQUOI — 18 clones publics laissés, mesurés le
    20-11-2026. Jusqu'au 29-12-2026, /tmp entier était lu : voir `dossier_des_copies`. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    chez_nous = dossier_des_copies()
    return {os.path.join(chez_nous, d) for d in os.listdir(chez_nous) if d.startswith("livrer_")}


def copier_les_programmes(source, dossier, sabotage=None):
    """Copie les programmes éprouvés dans un dossier, avec au plus un sabotage ; lève ValueError si le motif manque.

    ① RÔLE — Éprouver une copie, jamais le dépôt. ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `source` · `dossier` · `sabotage` : (nom, fichier, avant, après) ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — Copie de PROGRAMMES et de ce qu'ils importent à leur chargement (`fermeture_au_chargement`, 11-12-2026), et de l'épreuve (sous « EPREUVE.py ») ; le motif « avant » doit exister UNE fois, remplacé par « après ».
    ⑦ UNITÉ — — ⑧ POURQUOI — Un sabotage dont le motif manque ne mordrait sur rien : il est refusé.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Écrit des fichiers. ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    os.makedirs(dossier, exist_ok=True)
    # 11-12-2026 : les racines PROGRAMMES et ce qu'elles importent à leur chargement (`fermeture_au_chargement`)
    for p in fermeture_au_chargement(source, PROGRAMMES):
        shutil.copyfile(os.path.join(source, "programmes", p), os.path.join(dossier, p))
    with open(os.path.join(dossier, "CONTROLER_AVANT_D_INSTALLER.py"), "w", encoding="utf-8") as f:
        f.write(FAUX_CONTROLE)   # A-1680 : INSTALLER le lance ; le vrai demande un monde que ces cas n'ont pas
    # N-31 : l'épreuve elle-même, sabotable comme un programme (fichier « EPREUVE.py »), que le cas N31 relance
    shutil.copyfile(os.path.join(source, "tests", NOM_DE_L_EPREUVE), os.path.join(dossier, "EPREUVE.py"))
    if sabotage:
        _, fichier, avant, apres = sabotage
        chemin = os.path.join(dossier, fichier)
        texte = open(chemin, encoding="utf-8").read()
        if texte.count(avant) != 1:
            raise ValueError(f"motif du sabotage {sabotage[0]} trouvé {texte.count(avant)} fois")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte.replace(avant, apres))


def ancres_perdues(source):
    """Rend la liste des sabotages dont l'ancre n'est pas trouvée exactement une fois, sans jouer aucun cas.

    ① RÔLE — Voir en une seconde qu'un sabotage a perdu son ancre, avant les minutes d'un « --saboter ».
    ② CONTEXTE D'APPEL — `main`, en tête de tout lancement ; seul avec « --ancres ».
    ③ ENTRÉE — `source` : la racine du dépôt. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des messages « <sabotage> : motif … trouvé N fois » (vide : toutes tiennent).
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque ligne de SABOTAGES, `copier_les_programmes` (le seul code qui compte l'ancre, R-708)
      dans un dossier jetable ; sa ValueError est relevée.
    ⑦ UNITÉ — — ⑧ POURQUOI — N-28 (RELU de Cowork sur 6f2775bf3) : S13 et D5 sans ancre depuis N-26, vus seulement
      par le passage LivrerSabots du circuit, rouge sur la pointe ; le compte n'était fait qu'au fil des sabotages.
    ⑨ CE QUI CLOCHE — Une ancre trouvée une fois peut encore ne pas mordre : seul « --saboter » le dit.
    ⑩ EFFET — Crée et efface un dossier temporaire. ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    perdues, d = [], tempfile.mkdtemp(prefix="epreuve_livrer_ancres_")
    try:
        for i, s in enumerate(SABOTAGES):
            try:
                copier_les_programmes(source, os.path.join(d, str(i)), s)
            except ValueError as e:
                perdues.append(f"{s[0]} : {e}")
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return perdues


def main():
    """Lance les épreuves, et les sabotages avec --saboter ; sort avec le code.

    ① RÔLE — Voir l'en-tête. ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — sys.argv : la racine, « --saboter[=noms] », « --cas=noms » (essai restreint à ces cas), « --ancres »
      (seulement le compte des ancres, `ancres_perdues`), « --tranche K N » (avec « --saboter » seul), et
      « --montrer-la-tranche » (avec « --tranche K N » : imprime « TRANCHE K/N : noms » et sort en 0 sans rien jouer).
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — Rien : sort (0 ; 1 si un cas tombe ; 2 si un nom de --saboter= ou --cas=, une option ou un argument en trop est inconnu, avec la liste des noms connus).
      [rend: rien]
    ⑥ TRAITEMENT — les options et arguments vérifiés en tout premier (inconnu ou en trop → 2, N-34) ; les noms de --saboter= vérifiés ensuite (inconnu → 2) ; `ancres_perdues` (A0, toujours) ; `jouer` sur une copie propre, puis les noms de --cas= vérifiés contre ceux que `choisi` a vus (inconnu → 2) ; avec --saboter, `jouer` sur chaque copie sabotée : au moins un
      cas doit tomber. ⑦ UNITÉ — Secondes. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Dossiers temporaires. ⑪ TERMINAISON — Sort du programme par sys.exit.
      [sort: oui]
    """
    argv = sys.argv[1:]
    noms_sabotages = [s[0].split()[0] for s in SABOTAGES]
    # « --tranche K N » : lu, choisi et refusé (illisible, hors bornes, vide) par la seule découpe du dépôt,
    # DECOUPER_EN_TRANCHES (lot TRANCHES-GÉNÉRIQUES, 09-12-2026 ; avant : lot TRANCHES, A-1147, écrit ici)
    montrer = "--montrer-la-tranche" in argv
    argv = [a for a in argv if a != "--montrer-la-tranche"]
    try:
        tranche, de_la_tranche, argv = DT.choisir_la_tranche(argv, noms_sabotages)
    except DT.TrancheRefusee as x:   # R-734 : une tranche qu'on ne peut pas jouer ne rend jamais 0
        print(f"❌ ÉCHEC — {x}")
        sys.exit(2)
    if tranche and "--saboter" not in argv:   # une tranche de quoi ? « --saboter=liste » et « --tranche » ne se mêlent pas
        print("❌ ÉCHEC — « --tranche K N » ne va qu'avec « --saboter » (sans liste)")
        sys.exit(2)
    if montrer and not tranche:
        print("❌ ÉCHEC — « --montrer-la-tranche » ne va qu'avec « --tranche K N »")
        sys.exit(2)
    # les sabotages que la boucle jouera : la tranche, ou la liste de « --saboter= », ou (None) tous
    choisis = de_la_tranche if tranche else next((a.split("=", 1)[1].split(",") for a in argv
                                                  if a.startswith("--saboter=")), None)
    if montrer:   # la ligne de ce que la boucle JOUERA, sans rien jouer (épreuve de la découpe, lot TRANCHES-GÉNÉRIQUES)
        print(DT.ligne_de_la_tranche(tranche[0], tranche[1], choisis))
        sys.exit(0)
    args = [a for a in argv if not a.startswith("--")]
    inconnues_o = [a for a in argv if a.startswith("--") and not a.startswith(("--cas=", "--saboter="))
                   and a not in ("--saboter", "--ancres")]
    en_trop = args[1:]
    if inconnues_o or en_trop:   # N-34 / R-734 : un contrôle lancé avec une option qu'il ignore ne rend jamais 0
        print(f"❌ ÉCHEC — option(s) inconnue(s) ou argument(s) en trop : {' '.join(inconnues_o + en_trop)}"
              " · options connues : --cas= --saboter --saboter= --tranche K N --montrer-la-tranche --ancres")
        sys.exit(2)
    source = os.path.abspath(args[0] if args else ".")
    for a in sys.argv[1:]:
        if a.startswith("--cas="):
            CHOISIS.update(x for x in a.split("=", 1)[1].split(",") if x)
    t0 = time.time()
    for a in sys.argv[1:]:
        if a.startswith("--saboter="):
            inconnus_s = [x for x in a.split("=", 1)[1].split(",") if x not in noms_sabotages]
            if inconnus_s:   # N-31 / R-734 : un contrôle qui n'a rien joué ne rend jamais 0
                print(f"❌ ÉCHEC — nom(s) de sabotage inconnu(s) : {' '.join(inconnus_s)} · noms connus : {' '.join(noms_sabotages)}")
                sys.exit(2)
    perdues = ancres_perdues(source)
    for x in perdues:
        print("❌ A0 ancre perdue : " + x, flush=True)
    print(f"{'✅' if not perdues else '❌'} A0 ancres des {len(SABOTAGES)} sabotages : {len(perdues)} perdue(s)", flush=True)
    ok = not perdues
    if "--ancres" in sys.argv:
        print(f"{'TOUT PASSE' if ok else 'ÉCHEC'} en {time.time() - t0:.0f} s")
        sys.exit(0 if ok else 1)
    base = tempfile.mkdtemp(prefix="epreuve_livrer_progs_")
    try:
        copier_les_programmes(source, os.path.join(base, "propre"))
        for nom, passe, detail in jouer(os.path.join(base, "propre"), source):
            print(("✅ " if passe else "❌ ") + detail, flush=True)
            ok = ok and passe
        inconnus_c = sorted(c for c in CHOISIS if not any(c == v or (c.isalpha() and v.startswith(c)) for v in VUS))
        if inconnus_c:   # N-31 / R-734 : un nom de cas qui n'a rien joué ne rend jamais 0
            print(f"❌ ÉCHEC — nom(s) de cas inconnu(s) : {' '.join(inconnus_c)} · noms connus : {' '.join(sorted(VUS))}")
            sys.exit(2)
        if any(a == "--saboter" or a.startswith("--saboter=") for a in sys.argv):
            if tranche:
                print(f"   tranche {tranche[0]} sur {tranche[1]} : {len(choisis)} sabotage(s) sur {len(noms_sabotages)} : "
                      + " ".join(choisis), flush=True)
            for s in SABOTAGES:
                if choisis and s[0].split()[0] not in choisis:
                    continue
                d = os.path.join(base, re.sub(r"\W", "_", s[0])[:20])
                try:
                    copier_les_programmes(source, d, s)
                except ValueError as e:
                    print(f"❌ {s[0]} : {e}", flush=True)
                    ok = False
                    continue
                tombes = [n for n, passe, _ in jouer(
                    d, source, bool(MOTIF_DU_CONTROLE_AVANT.fullmatch(s[0].split()[0]))) if not passe]
                print((f"✅ {s[0]} → {' '.join(tombes)} tombe(nt)" if tombes else f"❌ {s[0]} NE MORD PAS"), flush=True)
                ok = ok and bool(tombes)
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print(f"{'TOUT PASSE' if ok else 'ÉCHEC'} en {time.time() - t0:.0f} s")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
