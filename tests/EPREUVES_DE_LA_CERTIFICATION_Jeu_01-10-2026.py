#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_LA_CERTIFICATION — Jeu 01-10-2026 (Paris), réécrites le Ven 02-10-2026
Rôle : prouver que programmes/CERTIFIER_LA_VERSION.py refuse une version qui recule, et qu'il ne refuse pas les autres.
Quand l'appeler : avant toute livraison qui touche le certificateur ou tests/LANCEMENT_DES_EPREUVES.json (R-731) ; le certificateur
lui-même la rejoue à chaque certification, puisqu'elle vit dans tests/.

À QUOI ÇA SERT. Le certificateur dit si une version du dépôt est certifiée : toutes les épreuves vertes, et rien de moins
examiné qu'à la référence. S'il se trompe en disant « certifiée », plus rien ne protège le système et personne ne le voit.
Ces épreuves fabriquent un dépôt minuscule dont on connaît la bonne réponse — un programme CALCUL.py de trois fonctions,
une épreuve qui l'appelle — et font juger au VRAI certificateur des versions qui reculent de chacune des façons connues,
dont les cinq que la relecture indépendante du 01-10-2026 a fait passer dans la première version (S10 à S14).

LES ÉPREUVES (code de sortie attendu du certificateur) :
Z0 témoin : la référence s'écrit (0), puis la même version est certifiée (0) · S1 une épreuve devient rouge → 1 ·
S2 `triple` n'est plus appelée → 1 · S3 la référence manque → 2 · S4 un fichier programmes/EPREUVES_X.py que la table de
lancement ne déclare pas → 2 · S5 le certificateur saboté ne transmet plus la variable qui arme la mesure : la mesure est aveugle,
le calibrage doit le dire → 2 · S6 une épreuve qui ne revient pas est arrêtée (code 124) et comptée rouge → 1 · S7 un
programme nouveau qu'aucune épreuve n'examine → 1 · S8 deux lignes ajoutées en tête de CALCUL.py décalent tous les
numéros, rien d'autre ne change → 0 · S9 écrire une référence qui recule sans l'accord de Jean-Luc est refusé (1) et la
référence ne change pas ; avec --accord, elle s'écrit (0) et porte l'accord · S10 LEURRE : l'épreuve n'appelle plus
`triple` dans le vrai programme mais dans une copie de même nom au contenu différent → 1 · S11 SOUS-DOSSIER : `signe` est
déplacée dans programmes/lib/SIGNE.py, qu'aucune épreuve n'appelle → 1 · S12 ÉCHANGE : la référence examine `return 1` de
`signe` et pas `return -1` ; ensuite l'inverse, à nombres égaux → 1 · S13 une épreuve disparaît → 1 · S14 une épreuve
nommée dans un texte d'une autre reste jouée, et un outil importé par une épreuve n'est pas joué → 0 (c'est le cas qui
ne doit PAS rougir) · S15 DÉRIVE : seule une donnée lue par l'épreuve change, le code est identique → 0, et le rapport
dit « DÉRIVE DE MESURE » · S16 le certificateur saboté crédite toute copie de même nom, sans regarder l'empreinte : le
calibrage doit voir le leurre → 2 · S17 un programme qui porte son propre jeu d'épreuves (mode « epreuves » lu sur sa
ligne de commande, R-731 ①) sans être déclaré à la table de lancement → 2 · S18 ce mode, déclaré à la table, rend 1 : il est joué et
compté rouge → 1 · S19 la table de lancement ne se lit pas → 2, sans plantage · S20 un programme qu'aucune épreuve
n'exécute est cassé (erreur de syntaxe) → 2, et le rapport ne le dit pas « disparu » (cassure K1 de Cowork, 02-10-2026) ·
S21 une épreuve de tests/ est cassée (erreur de syntaxe) → 2, avec un rapport, et non une trace. Puis, sur un programme
AUTRE.py qu'aucune épreuve n'exécute (relecture de Cowork du 02-10-2026, second tour) : S22 il est vidé → 1 · S23 il perd
sa ligne « import os » → 1 · S24 il porte un octet qui n'est pas de l'UTF-8 → 2, « que Python ne sait pas lire » · S25 une
épreuve se met à l'exécuter → 0 : un progrès n'est pas un recul (le cas qui ne doit PAS rougir) · S26 une épreuve est jouée sans la configuration Git
de la machine → 0 (le 02-10-2026, la signature des commits de la machine du Chat faisait rougir une épreuve ici seulement) ·
S27 AUTRE.py, qu'aucune épreuve n'exécute, est supprimé → 1 (cas K19 de Cowork, troisième tour). · S28 COPIE
EFFACÉE : l'épreuve exécute CALCUL.py depuis une copie IDENTIQUE qu'elle efface avant de finir → 0 (ajouté le
16-10-2026 : l'épreuve de la lecture des cours efface ainsi sa copie, et LIRE_LES_COURS.py paraissait « jamais
examiné » au certificat f5aac6b) · S29 LEURRE EFFACÉ : la même chose avec une copie MODIFIÉE → 1. · S30 DÉLAI
DÉCLARÉ : sous un certificateur borné à 5 s, une épreuve de 8 s dont la table de lancement déclare 60 s → 0 · S31 SÉRIE
HORS DE LA NUIT : l'épreuve rend 1 avec --saboter, mais la table déclare sa série jouée ailleurs et son relevé vaut
→ 0 (la série n'est pas jouée) · S32 la même, CALCUL.py changé après le relevé → 1 · S33 la même, sans relevé → 1
(décision de Jean-Luc du 16-10-2026 à 14h30) · S34 LEURRE REMIS EN ÉTAT PUIS EFFACÉ : un enfant exécute `triple` dans
une copie modifiée, le parent y remet le vrai contenu puis l'efface → 1 (relecture du 16-10-2026) · S35 SÉRIE HORS
DE LA NUIT, DONNÉE LUE SANS EMPREINTE : l'épreuve lit donnees/choix.txt, que le relevé ne couvre pas → 1 (relecture de
Cowork du 16-10-2026, cassure M1 : la liste à surveiller vient de ce que l'épreuve lit, jamais du relevé) · S36 UN ESSAI
REFAIT, identique au relevé → 0 · S37 UN ESSAI REFAIT, différent du relevé (relevé écrit sans jouer la série) → 1
(cassure M2 ; décision de Jean-Luc du 16-10-2026 à 18h53 : trois essais refaits par nuit). · LA MESURE NE FAIT AUCUN
GESTE QUE L'ÉPREUVE PEUT VOIR (superviseur R-759 du 25-10-2026) : S38 SÉRIE HORS DE LA NUIT, LIEN EFFACÉ : l'épreuve efface
un dossier jetable qui porte un lien « etudes » vers le vrai etudes/ du dépôt (un .py sous etudes/x/programmes/) → 0 (le
cas H61 de l'historique long faisait parcourir le vrai dossier, et ses .py passaient pour lus) · S39 la même, un vrai .py
du dépôt effacé sans être lu → 0 (l'empreinte prise avant l'effacement n'est pas une lecture de l'épreuve) · S40 une
épreuve dont l'enfant remplace builtins.open et s'arrête net (code 3) à la première écriture → 0 (le manifeste de la
mesure comptait pour une écriture : E17k5 de l'épreuve du cours propre). S38 se ferme par trois gardes, chacune suffit
(le lien n'est pas suivi ; « os.remove » n'efface jamais un dossier ; les lectures de la mesure ne sont pas notées) :
son sabotage retire les trois (mesuré le 25-10-2026 : sans la deuxième, il restait vert). · S41 COPIE EFFACÉE PAR SON
DOSSIER OUVERT : l'enfant exécute une copie identique de CALCUL.py puis l'efface par os.remove(nom, dir_fd=…), lancé
depuis un dossier programmes/ qui porte un leurre de même nom → 0 (la mesure prend l'empreinte du fichier effacé, pas du
leurre ; cas conseillé par le superviseur R-759 du 25-10-2026, écrit et éprouvé par Cowork le 26-10-2026, P2). · S42
SÉRIE HORS DE LA NUIT À PORTÉE « epreuve » (ajouté le 04-11-2026 ; décision de Jean-Luc n°71 du 01-11-2026 à 11h41 :
la série de l'épreuve d'arrivée des signaux ne se rejoue que quand le code de l'épreuve change) : la table déclare
« portee_du_releve » : « epreuve », le relevé ne porte que l'empreinte de l'épreuve, l'épreuve lit donnees/choix.txt
et CALCUL.py change après le relevé → 0 (avec la portée « lectures », S32 et S35 rendent 1). · S43 FICHIERS DE COMMANDES
DE GITHUB (15-11-2026, superviseur R-759 GHUB, 2.1 : sur une machine du dépôt public, ce qu'une épreuve écrirait dans
le résumé s'affiche à tout visiteur) : le certificateur est lancé avec les six variables posées (GITHUB_ENV,
GITHUB_PATH, GITHUB_OUTPUT, GITHUB_STATE, GITHUB_STEP_SUMMARY, BASH_ENV), l'épreuve rend 1 si elle en voit une → 0.
LA COPIE SANS .git SUR DÉCLARATION (cause 01 a de l'inventaire des rouges du 09-12-2026 ; superviseur R-759 du
09-12-2026, « DE FOND à quatre conditions ») ; le dépôt minuscule y est un dépôt git (`en_depot_git`) : S44 une épreuve
qui déclare COPIE_DE_CERTIFICATION = "sans_git" rend 1 si sa racine porte .git → 0 · S45 RIEN NE CHANGE PAR DÉFAUT : une
épreuve sans déclaration rend 1 si sa racine NE porte PAS .git → 0 · S46 une épreuve déclarée « sans_git » qui lit
l'historique (« git log ») rend le code de git, et le certificateur tourne avec un TMPDIR rangé DANS un autre dépôt git
(l'enveloppe) : sans plafond, git lirait l'historique de l'enveloppe, en silence → 1 · S47 une déclaration à valeur
inconnue (« sans-git ») → 2 · S48 la même épreuve qu'en S46, le certificateur lancé avec GIT_DIR vers l'enveloppe : le
plafond n'y peut rien, la vérification de la copie doit la refuser → 1 · S49 un certificateur saboté dont la copie sans
.git oublie donnees/ : la vérification de l'empreinte de l'arbre doit la refuser → 1.
LE LANCEMENT « --saboter » SE DÉDUIT DE L'ARBRE (A-1356, décision de Jean-Luc du 09-12-2026 à 22h51) : S50 une
épreuve qui ne connaît que « --saboter-la-correction » (et rend 2 sur tout autre argument) ne reçoit aucun lancement
« --saboter » → 0 · S51 une épreuve qui lit `"--saboter" in sys.argv` garde son lancement (elle y rend 3) → 1 · S52 la
même par argparse, `add_argument("--saboter")` → 1 · S53 une épreuve où « --saboter » n'est qu'un argument de
sous-processus (cas réel : LOT_D, ligne 451) ne reçoit aucun lancement (elle rendrait 2) → 0 · S54 le mode
« --saboter » de QUAND_JOUER_PARTOUT (sa fonction `jouer_tous_les_sabotages`, lue dans le vrai fichier) : aucun
sabotage joué → 1, tous mordent → 0, un ne mord pas → 1 ; et sa garde « aucun joué » retirée, aucun joué → 0 ·
S55 une épreuve qui définit sa propre fonction `run` et lit `run("--saboter" in sys.argv)` garde son lancement (elle y
rend 3) → 1 (relecteur neuf du 09-12-2026 : sept fichiers de tests/ définissent run, call ou Popen). · LES SABOTAGES
JOUÉS PAR UNE FAMILLE DE TRANCHES (A-1362 ; A-1363) : S56 l'épreuve de S51 (rouge sous « --saboter »), sa famille
déclarée à la table avec « remplace_le_saboter_de_la_nuit » : true → 0 (la nuit ne lance plus son « --saboter ») ·
S57 la même déclaration sur une entrée SANS « tranches » → 2.

LES SABOTAGES (avec --saboter) : chaque correction du certificateur est retirée, une à la fois, dans une copie ; l'épreuve
qui la surveille DOIT changer de résultat. Une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une
preuve, c'est une décoration (R-731). Liste : `SABOTAGES`.

USAGE : python3 tests/EPREUVES_DE_LA_CERTIFICATION_Jeu_01-10-2026.py <racine du dépôt> [--saboter]
CODE : 0 si toutes les épreuves rendent le résultat attendu et, avec --saboter, si chaque sabotage fait changer l'épreuve
qu'il vise ; 1 sinon ; 2 si le certificateur est introuvable ou si un sabotage ne s'applique plus (son texte n'est pas
présent exactement une fois).
"""
import concurrent.futures
import os
import shutil
import subprocess
import sys
import tempfile

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEPOT = os.path.abspath(_args[0] if _args else ".")
CERTIFICATEUR = os.path.join(DEPOT, "programmes", "CERTIFIER_LA_VERSION.py")
REFERENCE = os.path.join("gouvernance", "CERTIFICAT_REFERENCE.json")
RAPPORT = os.path.join("rapports", "CERTIFICAT_DE_LA_VERSION.md")

CALCUL = ("def double(x):\n    return 2 * x\n\n\ndef triple(x):\n    return 3 * x\n\n\n"
          "def signe(x):\n    if x >= 0:\n        return 1\n    return -1\n")
TOUS = "assert C.double(2) == 4; assert C.triple(2) == 6; assert C.signe(3) == 1; assert C.signe(-3) == -1"
EPREUVE = ("import os, subprocess, sys\n"
           "racine = sys.argv[1]\n"
           "code = \"import sys; sys.path.insert(0, 'programmes'); import CALCUL as C; \" + {appels!r}\n"
           "r = subprocess.run([sys.executable, '-E', '-c', code], cwd=racine, timeout=120)\n"
           "sys.exit(r.returncode)\n")
LEURRE = ("import os, subprocess, sys, tempfile\n"
          "racine = sys.argv[1]\n"
          "t = tempfile.mkdtemp()\n"
          "os.makedirs(os.path.join(t, 'programmes'))\n"
          "open(os.path.join(t, 'programmes', 'CALCUL.py'), 'w').write(\n"
          "    open(os.path.join(racine, 'programmes', 'CALCUL.py')).read() + '\\n# leurre\\n')\n"
          "entete = \"import sys; sys.path.insert(0, 'programmes'); import CALCUL as C; \"\n"
          "subprocess.run([sys.executable, '-E', '-c', entete + 'C.triple(2)'], cwd=t, check=True, timeout=120)\n"
          "subprocess.run([sys.executable, '-E', '-c', entete + 'C.double(2); C.signe(3); C.signe(-3)'], cwd=racine,\n"
          "               check=True, timeout=120)\n")
# S34 : un enfant exécute une copie MODIFIÉE ; le parent y remet le vrai contenu, puis l'efface (relecture du
# 16-10-2026, cassure 2 : ce leurre était crédité trois fois sur quatre). Deux gardes s'y opposent, chacune suffit :
# le parent ne donne l'empreinte que de ce qu'il a mesuré ; un chemin à deux contenus n'est crédité à rien. Aucun
# sabotage d'une seule garde ne peut donc faire rougir S34 : c'est voulu, et dit ici.
REMIS = ("import os, shutil, subprocess, sys, tempfile\n"
         "racine = sys.argv[1]\n"
         "t = tempfile.mkdtemp()\n"
         "os.makedirs(os.path.join(t, 'programmes'))\n"
         "vrai = open(os.path.join(racine, 'programmes', 'CALCUL.py')).read()\n"
         "open(os.path.join(t, 'programmes', 'CALCUL.py'), 'w').write(vrai + '\\n# leurre\\n')\n"
         "entete = \"import sys; sys.path.insert(0, 'programmes'); import CALCUL as C; \"\n"
         "subprocess.run([sys.executable, '-E', '-c', entete + 'C.triple(2)'], cwd=t, check=True, timeout=120)\n"
         "open(os.path.join(t, 'programmes', 'CALCUL.py'), 'w').write(vrai)\n"
         "shutil.rmtree(os.path.join(t, 'programmes'))\n"
         "subprocess.run([sys.executable, '-E', '-c', entete + 'C.double(2); C.signe(3); C.signe(-3)'], cwd=racine,\n"
         "               check=True, timeout=120)\n")
# S40 : l'enfant remplace builtins.open et io.open, comme LANCEUR_COUPURE de l'épreuve du cours propre, et s'arrête
# net (code 3) à la première ouverture en écriture ; il n'écrit rien lui-même. Seule la mesure pourrait écrire.
ENFANT_QUI_COUPE = ("import builtins, io, os, sys\n"
                    "vrai = builtins.open\n"
                    "def faux(p, *a, **kw):\n"
                    "    m = a[0] if a else kw.get('mode', 'r')\n"
                    "    if any(c in m for c in 'wax+'):\n"
                    "        os._exit(3)\n"
                    "    return vrai(p, *a, **kw)\n"
                    "builtins.open = faux\n"
                    "io.open = faux\n"
                    "sys.path.insert(0, 'programmes')\n"
                    "import CALCUL as C\n")
COUPE_A_L_ECRITURE = ("import subprocess, sys\n"
                      "racine = sys.argv[1]\n"
                      "code = {enfant!r} + {appels!r}\n"
                      "r = subprocess.run([sys.executable, '-E', '-B', '-c', code], cwd=racine, timeout=120)\n"
                      "sys.exit(r.returncode)\n")
# S41 : l'enfant exécute une copie IDENTIQUE de CALCUL.py, puis l'efface par son dossier ouvert (os.remove(nom,
# dir_fd=…)), lancé depuis un dossier programmes/ qui porte un leurre de même nom (relecture de Cowork du 26-10-2026, P2,
# cas conseillé par le superviseur R-759 du 25-10-2026). La mesure doit prendre l'empreinte du fichier effacé, pas celle du
# leurre : sinon triple n'est crédité à rien et la version recule.
EFFACEE_PAR_SON_DOSSIER = ("import os, subprocess, sys, tempfile\n"
                           "racine = sys.argv[1]\n"
                           "t = os.path.join(tempfile.mkdtemp(), 'programmes')\n"
                           "os.makedirs(t)\n"
                           "open(os.path.join(t, 'CALCUL.py'), 'w').write(\n"
                           "    open(os.path.join(racine, 'programmes', 'CALCUL.py')).read())\n"
                           "leurre = os.path.join(tempfile.mkdtemp(), 'programmes')\n"
                           "os.makedirs(leurre)\n"
                           "open(os.path.join(leurre, 'CALCUL.py'), 'w').write('# leurre\\n')\n"
                           "code = ('import os, sys; sys.path.insert(0, %r); import CALCUL as C; ' % t + {appels!r}\n"
                           "        + '; fd = os.open(%r, os.O_RDONLY); os.remove(\\'CALCUL.py\\', dir_fd=fd)' % t)\n"
                           "r = subprocess.run([sys.executable, '-E', '-B', '-c', code], cwd=leurre, timeout=120)\n"
                           "sys.exit(r.returncode)\n")
# S28, S29 : l'épreuve exécute CALCUL.py dans une copie qu'elle efface elle-même avant de finir (16-10-2026).
EFFACEE = ("import os, subprocess, sys, tempfile\n"
           "racine = sys.argv[1]\n"
           "t = tempfile.mkdtemp()\n"
           "os.makedirs(os.path.join(t, 'programmes'))\n"
           "open(os.path.join(t, 'programmes', 'CALCUL.py'), 'w').write(\n"
           "    open(os.path.join(racine, 'programmes', 'CALCUL.py')).read() + {ajout!r})\n"
           "code = (\"import sys, shutil; sys.path.insert(0, 'programmes'); import CALCUL as C; \" + {appels!r}\n"
           "        + \"; shutil.rmtree('programmes')\")\n"
           "r = subprocess.run([sys.executable, '-E', '-c', code], cwd=t, timeout=120)\n"
           "sys.exit(r.returncode)\n")


def epreuve(appels):
    """Rend le texte d'une épreuve du dépôt minuscule qui exécute `appels` sur CALCUL.py.

    ① RÔLE — Écrire en une ligne une épreuve qui ressemble aux vraies : elle lance le programme dans un sous-processus
      `python -E`, comme le font les épreuves du dépôt.
    ② CONTEXTE D'APPEL — `fabriquer` et les cas qui changent ce que l'épreuve appelle.
    ③ ENTRÉE — `appels` : du Python où `C` désigne le module CALCUL.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte du fichier.
      [rend: 1]
    ⑥ TRAITEMENT — remplir le modèle `EPREUVE`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui appellerait le programme dans son propre processus ne vérifierait pas que la mesure
      suit les sous-processus, ce qui a rendu la première mesure aveugle (1,9 % au lieu de 61,3 %, 01-10-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return EPREUVE.format(appels=appels)


def fabriquer(dossier, appels=TOUS):
    """Fabrique le dépôt minuscule dans `dossier` et rend sa racine.

    ① RÔLE — Un dépôt dont on connaît la bonne réponse.
    ② CONTEXTE D'APPEL — Chaque cas, une fois.
    ③ ENTRÉE — `dossier` : un dossier vide · `appels` : ce que son épreuve appelle.
    ④ CONDITIONS D'ENTRÉE — Le dossier existe.
    ⑤ SORTIE — UNE valeur : le chemin de la racine (`<dossier>/depot`).
      [rend: 1]
    ⑥ TRAITEMENT — tests/LANCEMENT_DES_EPREUVES.json (aucune épreuve déclarée), programmes/CALCUL.py,
      tests/EPREUVE_CALCUL.py, donnees/choix.txt.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le vrai dépôt demande une heure de certification ; ce dépôt, quelques secondes.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit des fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    racine = os.path.join(dossier, "depot")
    for d in ("programmes", "tests", "donnees", "gouvernance"):
        os.makedirs(os.path.join(racine, d))
    ecrire(racine, "tests/LANCEMENT_DES_EPREUVES.json", '{"epreuves": {}}\n')
    ecrire(racine, "programmes/CALCUL.py", CALCUL)
    ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve(appels))
    ecrire(racine, "donnees/choix.txt", "1\n")
    return racine


def ecrire(racine, chemin, contenu):
    """Écrit `contenu` dans `racine/chemin`, en créant le dossier.

    ① RÔLE — Une écriture en une ligne.
    ② CONTEXTE D'APPEL — `fabriquer` et les cas.
    ③ ENTRÉE — `racine` · `chemin` relatif · `contenu` : du texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    a = os.path.join(racine, chemin)
    os.makedirs(os.path.dirname(a), exist_ok=True)
    with open(a, "w", encoding="utf-8") as f:
        f.write(contenu)


def lire(racine, chemin):
    """Rend le texte de `racine/chemin`, ou une chaîne vide s'il n'existe pas.

    ① RÔLE — Lire le rapport ou la référence.
    ② CONTEXTE D'APPEL — Les cas.
    ③ ENTRÉE — `racine` · `chemin`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    a = os.path.join(racine, chemin)
    return open(a, encoding="utf-8").read() if os.path.exists(a) else ""


def certifier(certificateur, racine, *options, env=None):
    """Lance le certificateur sur `racine` et rend son code de sortie.

    ① RÔLE — Faire juger le dépôt minuscule par le certificateur (le vrai, ou une copie sabotée).
    ② CONTEXTE D'APPEL — Les cas, une à trois fois chacun.
    ③ ENTRÉE — `certificateur` : le chemin du programme · `racine` · `options` : par exemple `--ecrire-la-reference` ·
      `env` : l'environnement du certificateur (None : celui de ce processus ; S43, 15-11-2026, y ajoute des variables
      sans toucher à `os.environ`, que les quatre fils partagent).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code de sortie (99 si le certificateur dépasse 900 secondes).
      [rend: 1]
    ⑥ TRAITEMENT — un sous-processus, par le même Python que ces épreuves.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le même Python : quand le certificateur rejoue ces épreuves, sa mesure suit le certificateur éprouvé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance un processus, qui écrit le rapport (et la référence) dans `racine`.
    ⑪ TERMINAISON — Rend la main ; le processus est borné à 900 secondes.
      [sort: non]
    """
    try:
        return subprocess.run([sys.executable, certificateur, racine] + list(options), capture_output=True, text=True,
                              timeout=900, env=env).returncode
    except subprocess.TimeoutExpired:
        return 99


def saboter_le_certificateur(tmp, certificateur, remplacements):
    """Écrit dans `tmp` une copie du certificateur où chaque texte ancien est remplacé, et rend son chemin.

    ① RÔLE — Fabriquer un certificateur fautif.
    ② CONTEXTE D'APPEL — S5, S6, S16 et chaque sabotage de `--saboter`.
    ③ ENTRÉE — `tmp` : un dossier · `certificateur` : le programme à copier · `remplacements` : (ancien, nouveau).
    ④ CONDITIONS D'ENTRÉE — Chaque texte ancien est présent exactement une fois.
    ⑤ SORTIE — UNE valeur : le chemin de la copie.
      [rend: 1]
    ⑥ TRAITEMENT — remplacer, après avoir compté.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un sabotage qui ne s'applique plus laisserait passer le vrai certificateur pour le faux : il lève.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`.
      [sort: non]
    """
    t = open(certificateur, encoding="utf-8").read()
    for ancien, nouveau in remplacements:
        if t.count(ancien) != 1:
            raise ValueError(f"le sabotage ne s'applique plus ({t.count(ancien)} fois) : {ancien[:60]}")
        t = t.replace(ancien, nouveau)
    chemin = os.path.join(tmp, "CERTIFIER_SABOTE.py")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(t)
    # le certificateur charge programmes/SERIES_DE_SABOTAGES.py (16-10-2026) et programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py
    # (15-11-2026, la liste des fichiers de commandes de GitHub) depuis son propre dossier
    for n in ("SERIES_DE_SABOTAGES.py", "FABRIQUER_LE_CIRCUIT_PUBLIC.py"):
        voisin = os.path.join(os.path.dirname(os.path.abspath(certificateur)), n)
        if os.path.isfile(voisin):
            shutil.copy(voisin, os.path.join(tmp, n))
    return chemin


AVEUGLE = [
    ('env = dict(os.environ, COVERAGE_PROCESS_START=reg, CERTIF_MANIFESTES=os.path.join(sonde, "manifestes"))',
     'env = {k: v for k, v in os.environ.items() if not k.startswith("COVERAGE")}; '
     'env["CERTIF_MANIFESTES"] = os.path.join(sonde, "manifestes")'),
    ('env = dict(os.environ, COVERAGE_PROCESS_START=reglages, CERTIF_MANIFESTES=manifestes)',
     'env = dict({k: v for k, v in os.environ.items() if not k.startswith("COVERAGE")}, CERTIF_MANIFESTES=manifestes)'),
]
CREDULE = [("if rel not in reels or vus.get(f) != empreintes[rel]:", "if rel not in reels:")]


def en_depot_git(dossier):
    """Fait de `dossier` un dépôt git d'un commit, sans la configuration git de la machine, et le rend.

    ① RÔLE — Donner aux cas S44 à S49 une racine qui porte .git, comme celle que certifie la nuit.
    ② CONTEXTE D'APPEL — `cas`, pour S44 à S49 (la racine, et l'enveloppe de S46 et S48).
    ③ ENTRÉE — `dossier` : un dossier existant.
    ④ CONDITIONS D'ENTRÉE — git est installé.
    ⑤ SORTIE — UNE valeur : `dossier`.
      [rend: 1]
    ⑥ TRAITEMENT — git init, add, commit, identité et configuration posées par l'environnement.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le dépôt minuscule n'est pas un dépôt git : sans .git, ces cas ne prouveraient rien.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit `dossier`/.git.
    ⑪ TERMINAISON — Rend la main, ou lève CalledProcessError ; chaque commande est bornée à 60 s.
      [sort: non]
    """
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="epreuve",
               GIT_AUTHOR_EMAIL="epreuve@exemple.invalid", GIT_COMMITTER_NAME="epreuve",
               GIT_COMMITTER_EMAIL="epreuve@exemple.invalid")
    for c in (["init", "-q"], ["add", "-A"], ["commit", "-q", "--allow-empty", "-m", "epreuve"]):
        subprocess.run(["git", "-C", dossier] + c, check=True, capture_output=True, timeout=60, env=env)
    return dossier


# S44 à S49 : les épreuves du dépôt minuscule qui regardent la copie qu'on leur donne
SANS_GIT_EXIGE = ("import os, sys\nCOPIE_DE_CERTIFICATION = {valeur!r}\n"
                  "sys.exit(1 if os.path.lexists(os.path.join(sys.argv[1], '.git')) else 0)\n")
GIT_ATTENDU = "import os, sys\nsys.exit(0 if os.path.isdir(os.path.join(sys.argv[1], '.git')) else 1)\n"
# S50 à S53 : des épreuves factices qui lisent (ou non) « --saboter »
SEULEMENT_LA_CORRECTION = ("import sys\nif len(sys.argv) > 2 and sys.argv[2] != '--saboter-la-correction':\n"
                           "    print('USAGE')\n    sys.exit(2)\n")
LIT_SABOTER = "import sys\nif '--saboter' in sys.argv:\n    sys.exit(3)\n"
LIT_SABOTER_PAR_ARGPARSE = ("import argparse\np = argparse.ArgumentParser()\np.add_argument('racine')\n"
                            "p.add_argument('--saboter', action='store_true')\nimport sys\n"
                            "sys.exit(3 if p.parse_args().saboter else 0)\n")
SABOTER_EN_SOUS_PROCESSUS = ("import subprocess, sys\nif len(sys.argv) > 2:\n    sys.exit(2)\n"
                             "subprocess.run([sys.executable, '-c', 'pass', '--saboter'], check=True, timeout=60)\n")
RUN_MAISON = ("import sys\n\n\ndef run(x):\n    return x\n\n\nif run('--saboter' in sys.argv):\n    sys.exit(3)\n")
def table_de_famille(tranches):
    """Rend une table de lancement dont une épreuve longue déclare « remplace_le_saboter_de_la_nuit » (S56, S57).

    ① RÔLE — Fabriquer la déclaration d'A-1362 pour le dépôt minuscule.
    ② CONTEXTE D'APPEL — `cas`, S56 et S57.
    ③ ENTRÉE — `tranches` : vrai pour une famille de deux tranches, faux pour une entrée simple.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte JSON.
      [rend: 1]
    ⑥ TRAITEMENT — json.dumps.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1362 : la propriété vit dans la table.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import json as _json
    e = {"chemin": "tests/EPREUVE_DU_LANCEMENT.py", "remplace_le_saboter_de_la_nuit": True, "pourquoi": "épreuve",
         "arguments": ["{copie}", "--rang", "{k}", "{n}"] if tranches else ["{copie}", "--rang"]}
    if tranches:
        e["tranches"] = 2
    return _json.dumps({"epreuves": {}, "epreuves_longues": {"Famille": e}}) + "\n"


QUAND_JOUER = os.path.join(DEPOT, "tests", "EPREUVES_QUAND_JOUER_PARTOUT_Mer_02-12-2026.py")


def mode_saboter_de_quand_jouer(texte):
    """Rend ce que la fonction `jouer_tous_les_sabotages` de `texte` dit sur trois jeux : (aucun, tous mordent, un non).

    ① RÔLE — Éprouver le mode « --saboter » de QUAND_JOUER_PARTOUT sans jouer ses sabotages (8 × 582 s).
    ② CONTEXTE D'APPEL — `cas`, S54.
    ③ ENTRÉE — `texte` : le texte de l'épreuve QUAND_JOUER_PARTOUT (vrai, ou saboté par le cas).
    ④ CONDITIONS D'ENTRÉE — Le texte définit `jouer_tous_les_sabotages(racine, noms, lancer_un=None)`.
    ⑤ SORTIE — UNE valeur : le triplet des codes rendus.
      [rend: 1]
    ⑥ TRAITEMENT — la fonction seule est tirée de l'arbre et exécutée (sans les imports lourds de l'épreuve), avec un
      `lancer_un` factice : code 0 = mord.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1356 : un mode « --saboter » qui ne joue rien doit être rouge.
    ⑨ CE QUI CLOCHE — Le lancement réel des sous-processus n'est pas éprouvé ici.
    ⑩ EFFET — Écrit à l'écran (les lignes de la fonction), capturées.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import ast as _ast, contextlib, io as _io
    f = next(n for n in _ast.parse(texte).body if isinstance(n, _ast.FunctionDef)
             and n.name == "jouer_tous_les_sabotages")
    ns = {"os": os, "sys": sys}
    exec(compile(_ast.Module(body=[f], type_ignores=[]), "quand_jouer", "exec"), ns)
    with contextlib.redirect_stdout(_io.StringIO()):
        return (ns["jouer_tous_les_sabotages"]("x", [], lambda n: (0, "")),
                ns["jouer_tous_les_sabotages"]("x", ["A", "B"], lambda n: (0, "")),
                ns["jouer_tous_les_sabotages"]("x", ["A", "B"], lambda n: (1 if n == "B" else 0, "")))


LIT_L_HISTORIQUE = ("import subprocess, sys\nCOPIE_DE_CERTIFICATION = 'sans_git'\n"
                    "r = subprocess.run(['git', '-C', sys.argv[1], 'log', '-1'], capture_output=True, timeout=60)\n"
                    "sys.exit(1 if r.returncode else 0)\n")


def base(tmp, cert, appels=TOUS):
    """Fabrique le dépôt minuscule, y écrit la référence, et rend (racine, code de l'écriture).

    ① RÔLE — Le point de départ commun des cas.
    ② CONTEXTE D'APPEL — Les cas.
    ③ ENTRÉE — `tmp` · `cert` : le certificateur · `appels`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la racine, le code de l'écriture de la référence (0 attendu).
      [rend: 2]
    ⑥ TRAITEMENT — `fabriquer`, puis `certifier --ecrire-la-reference`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit le dépôt minuscule et sa référence.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    racine = fabriquer(tmp, appels)
    return racine, certifier(cert, racine, "--ecrire-la-reference")


def cas(nom, cert, tmp):
    """Joue le cas `nom` avec le certificateur `cert` et rend (réussi, détail).

    ① RÔLE — Le corps des épreuves Z0, S1 à S41.
    ② CONTEXTE D'APPEL — `main`, une fois par cas, et une fois par sabotage.
    ③ ENTRÉE — `nom` : « Z0 », « S1 »… · `cert` : le certificateur · `tmp` : un dossier vide, propre au cas.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai si le certificateur a rendu ce qui est attendu, et une phrase qui dit ce qu'il a rendu.
      [rend: 2]
    ⑥ TRAITEMENT — voir la liste en tête du fichier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir la fiche en tête.
    ⑨ CE QUI CLOCHE — Le cas S6 attend une épreuve qui dort 60 secondes ; le certificateur saboté l'arrête à 5.
    ⑩ EFFET — Écrit dans `tmp`, lance le certificateur.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if nom == "S5":
        cert = saboter_le_certificateur(tmp, cert, AVEUGLE)
        racine = fabriquer(tmp)
        c = certifier(cert, racine, "--ecrire-la-reference")
        return c == 2, f"écriture de la référence par un certificateur aveugle : {c} (attendu 2)"
    if nom == "S16":
        cert = saboter_le_certificateur(tmp, cert, CREDULE)
        racine = fabriquer(tmp)
        c = certifier(cert, racine, "--ecrire-la-reference")
        return c == 2, f"écriture de la référence par un certificateur crédule : {c} (attendu 2)"
    if nom == "S6":
        cert = saboter_le_certificateur(tmp, cert, [("DUREE_MAX_EPREUVE = 1500", "DUREE_MAX_EPREUVE = 5")])
    if nom == "S30":
        cert = saboter_le_certificateur(tmp, cert, [("DUREE_MAX_EPREUVE = 1500", "DUREE_MAX_EPREUVE = 5")])
        racine, e = base(tmp, cert)
        ecrire(racine, "tests/EPREUVE_LENTE.py", "import time\ntime.sleep(8)\n")
        ecrire(racine, "tests/LANCEMENT_DES_EPREUVES.json",
               '{"epreuves": {}, "delais": {"tests/EPREUVE_LENTE.py": {"secondes": 60}}}\n')
        c = certifier(cert, racine)
        return e == 0 and c == 0, f"référence {e}, épreuve de 8 s sous un délai déclaré de 60 s : {c} (attendu 0 puis 0)"
    if nom == "S54":
        texte = open(QUAND_JOUER, encoding="utf-8").read()
        vrai = mode_saboter_de_quand_jouer(texte)
        garde = "    return 0 if noms and mordent == len(noms) else 1\n"
        if texte.count(garde) != 1:
            raise ValueError("S54 : la garde « aucun joué » de QUAND_JOUER_PARTOUT est introuvable")
        sabote = mode_saboter_de_quand_jouer(texte.replace(garde, "    return 0 if mordent == len(noms) else 1\n"))
        return (vrai == (1, 0, 1) and sabote[0] == 0,
                f"aucun / tous mordent / un ne mord pas : {vrai} (attendu (1, 0, 1)) ; garde retirée, aucun : "
                f"{sabote[0]} (attendu 0)")
    if nom in ("S56", "S57"):
        racine = fabriquer(tmp)
        ecrire(racine, "tests/EPREUVE_DU_LANCEMENT.py", LIT_SABOTER)
        ecrire(racine, "tests/LANCEMENT_DES_EPREUVES.json", table_de_famille(nom == "S56"))
        c = certifier(cert, racine, "--ecrire-la-reference")
        attendu = {"S56": 0, "S57": 2}[nom]
        return c == attendu, f"écriture de la référence (l'épreuve jouée) : {c} (attendu {attendu})"
    if nom in ("S50", "S51", "S52", "S53", "S55"):
        racine = fabriquer(tmp)
        ecrire(racine, "tests/EPREUVE_DU_LANCEMENT.py", {"S50": SEULEMENT_LA_CORRECTION, "S51": LIT_SABOTER,
                                                         "S52": LIT_SABOTER_PAR_ARGPARSE,
                                                         "S53": SABOTER_EN_SOUS_PROCESSUS, "S55": RUN_MAISON}[nom])
        c = certifier(cert, racine, "--ecrire-la-reference")
        attendu = {"S50": 0, "S51": 1, "S52": 1, "S53": 0, "S55": 1}[nom]
        return c == attendu, f"écriture de la référence (l'épreuve jouée) : {c} (attendu {attendu})"
    if nom in ("S44", "S45", "S46", "S47", "S48", "S49"):
        if nom == "S49":   # la copie sans .git oublie donnees/ : seule la vérification de l'empreinte peut le voir
            cert = saboter_le_certificateur(tmp, cert, [(
                'return {n for n in noms if n == "__pycache__" or (',
                'return {n for n in noms if n in ("__pycache__", "donnees") or (')])
        racine = fabriquer(tmp)
        texte = {"S45": GIT_ATTENDU, "S46": LIT_L_HISTORIQUE, "S48": LIT_L_HISTORIQUE,
                 "S47": SANS_GIT_EXIGE.format(valeur="sans-git")}.get(nom, SANS_GIT_EXIGE.format(valeur="sans_git"))
        ecrire(racine, "tests/EPREUVE_DE_LA_COPIE.py", texte)
        en_depot_git(racine)
        env = None
        if nom in ("S46", "S48"):   # l'enveloppe : un AUTRE dépôt git, autour des dossiers jetables du certificateur
            enveloppe = os.path.join(tmp, "enveloppe")
            os.makedirs(os.path.join(enveloppe, "jetables"))
            ecrire(enveloppe, "LISEZ.txt", "enveloppe\n")
            en_depot_git(enveloppe)
            env = dict(os.environ, TMPDIR=os.path.join(enveloppe, "jetables"))
            if nom == "S48":
                env["GIT_DIR"] = os.path.join(enveloppe, ".git")
        c = certifier(cert, racine, "--ecrire-la-reference", env=env)
        attendu = {"S44": 0, "S45": 0, "S46": 1, "S47": 2, "S48": 1, "S49": 1}[nom]
        return c == attendu, f"écriture de la référence (l'épreuve jouée) : {c} (attendu {attendu})"
    if nom in ("S31", "S32", "S33", "S35", "S36", "S37", "S38", "S39", "S42"):
        racine, e = base(tmp, cert)
        lit = ("import os\nopen(os.path.join(sys.argv[1], 'donnees', 'choix.txt')).read()\n" if nom in ("S35", "S42")
               else "")
        if nom in ("S35", "S42"):
            ecrire(racine, "donnees/choix.txt", "1\n")
        if nom in ("S38", "S39"):
            ecrire(racine, "etudes/x/programmes/A.py", "def a():\n    return 1\n")
        if nom == "S38":     # un lien vers le vrai etudes/, effacé par shutil.rmtree (comme le cas H61 de l'historique long)
            lit = ("import os, shutil, tempfile\nt = tempfile.mkdtemp()\n"
                   "os.symlink(os.path.join(sys.argv[1], 'etudes'), os.path.join(t, 'etudes'))\nshutil.rmtree(t)\n")
        if nom == "S39":     # un vrai .py du dépôt effacé sans être lu
            lit = "import os\nos.remove(os.path.join(sys.argv[1], 'etudes', 'x', 'programmes', 'A.py'))\n"
        # « --saboter » seul (la série entière) rend 1 : elle ne doit pas être jouée la nuit ; « --saboter=S1 » (un
        # essai refait, S36 et S37) écrit sa ligne et rend 0.
        ecrire(racine, "tests/EPREUVE_CALCUL.py", "import sys\nSABOTAGES = {'S1': 1}\nif '--saboter' in sys.argv:\n"
                                                  "    sys.exit(1)\nif '--saboter=S1' in sys.argv:\n"
                                                  "    print(\"S1 mord : ['E1']\")\n" + lit + epreuve(TOUS))
        essais = 1 if nom in ("S36", "S37") else 0
        ecrire(racine, "tests/LANCEMENT_DES_EPREUVES.json",
               '{"epreuves": {}, "series_hors_de_la_nuit": {"tests/EPREUVE_CALCUL.py": '
               '{"releve": "tests/resultats/SERIE_DE_CALCUL_*.txt", "essais_refaits_chaque_nuit": %d%s}}}\n'
               % (essais, ', "portee_du_releve": "epreuve"' if nom == "S42" else ""))
        if nom != "S33":
            import importlib.util
            sp = importlib.util.spec_from_file_location("SERIE_", os.path.join(os.path.dirname(CERTIFICATEUR),
                                                                              "SERIES_DE_SABOTAGES.py"))
            serie = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(serie)
            serie.ecrire_le_releve(racine, "tests/resultats/SERIE_DE_CALCUL_1.txt", "tests/EPREUVE_CALCUL.py",
                                   [] if nom == "S42" else ["programmes/CALCUL.py"],
                                   ["S1 mord : ['E2']" if nom == "S37" else "S1 mord : ['E1']"],
                                   True, ["cas de l'épreuve"])
        if nom in ("S32", "S42"):
            ecrire(racine, "programmes/CALCUL.py", CALCUL + "\n# changé après la série\n")
        c = certifier(cert, racine)
        attendu = 0 if nom in ("S31", "S36", "S38", "S39", "S42") else 1
        return e == 0 and c == attendu, f"référence {e}, certification {c} (attendu 0 puis {attendu})"
    if nom == "S40":
        racine, e = base(tmp, cert)
        ecrire(racine, "tests/EPREUVE_CALCUL.py", COUPE_A_L_ECRITURE.format(enfant=ENFANT_QUI_COUPE, appels=TOUS))
        c = certifier(cert, racine)
        return e == 0 and c == 0, f"référence {e}, certification {c} (attendu 0 puis 0)"
    if nom == "S3":
        racine = fabriquer(tmp)
        c = certifier(cert, racine)
        return c == 2, f"sans référence : {c} (attendu 2)"
    if nom == "S12":
        racine, e = base(tmp, cert, "C.double(2); C.triple(2); C.signe(3)")
        ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve("C.double(2); C.triple(2); C.signe(-3)"))
        c = certifier(cert, racine)
        return e == 0 and c == 1, f"référence {e}, échange à nombres égaux : {c} (attendu 0 puis 1)"
    if nom == "S15":
        racine, e = base(tmp, cert, "C.double(2); C.signe(3); C.signe(-3); "
                                    "open('donnees/choix.txt').read().strip() == '1' and C.triple(2)")
        ecrire(racine, "donnees/choix.txt", "0\n")
        c = certifier(cert, racine)
        derive = "DÉRIVE DE MESURE" in lire(racine, RAPPORT)
        return e == 0 and c == 0 and derive, f"référence {e}, donnée changée : {c}, dérive dite : {derive} (attendu 0, 0, vrai)"
    if nom == "S14":
        racine = fabriquer(tmp)
        ecrire(racine, "tests/OUTIL_COMMUN.py", f"APPELS = {TOUS!r}\n")
        ecrire(racine, "tests/EPREUVE_A.py", "import OUTIL_COMMUN\n" + epreuve(TOUS).replace(repr(TOUS), "OUTIL_COMMUN.APPELS"))
        ecrire(racine, "tests/EPREUVE_B.py", epreuve(TOUS) + "print('voir aussi EPREUVE_A')\n")
        e = certifier(cert, racine, "--ecrire-la-reference")
        c = certifier(cert, racine)
        r = lire(racine, RAPPORT)
        joue, outil = "| tests/EPREUVE_A.py |" in r, "tests/OUTIL_COMMUN.py" in r
        return (e == 0 and c == 0 and joue and not outil,
                f"référence {e}, certification {c}, A jouée : {joue}, outil joué : {outil} (attendu 0, 0, vrai, faux)")
    if nom in ("S17", "S18"):
        racine, e = base(tmp, cert)
        ecrire(racine, "programmes/OUTIL.py", "import sys\n\nif len(sys.argv) > 1 and sys.argv[1] == 'epreuves':\n"
                                              "    sys.exit(1)\n")
        if nom == "S18":
            ecrire(racine, "tests/LANCEMENT_DES_EPREUVES.json",
                   '{"epreuves": {"programmes/OUTIL.py": {"dossier": ".", "arguments": ["epreuves"]}}}\n')
        c = certifier(cert, racine)
        attendu = 2 if nom == "S17" else 1
        return e == 0 and c == attendu, f"référence {e}, certification {c} (attendu 0 puis {attendu})"
    if nom == "S19":
        racine, e = base(tmp, cert)
        ecrire(racine, "tests/LANCEMENT_DES_EPREUVES.json", '{"epreuves": ')
        c = certifier(cert, racine)
        dit = "illisible" in lire(racine, RAPPORT)
        return e == 0 and c == 2 and dit, f"référence {e}, table illisible : {c}, dit au rapport : {dit} (attendu 0, 2, vrai)"
    if nom == "S20":
        racine = fabriquer(tmp)
        ecrire(racine, "programmes/AUTRE.py", "def autre():\n    return 1\n")
        e = certifier(cert, racine, "--ecrire-la-reference")
        ecrire(racine, "programmes/AUTRE.py", "def autre(:\n    return 1\n")
        c = certifier(cert, racine)
        r = lire(racine, RAPPORT)
        dit, disparu = "AUTRE.py" in r and "CERTIFICATION IMPOSSIBLE" in r, "disparu" in r
        return (e == 0 and c == 2 and dit and not disparu,
                f"référence {e}, programme jamais exécuté puis cassé : {c}, dit au rapport : {dit}, dit disparu : "
                f"{disparu} (attendu 0, 2, vrai, faux)")
    if nom == "S21":
        racine, e = base(tmp, cert)
        ecrire(racine, "tests/EPREUVE_CASSEE.py", "import sys\nsys.exit(0\n")
        c = certifier(cert, racine)
        dit = "EPREUVE_CASSEE.py" in lire(racine, RAPPORT)
        return e == 0 and c == 2 and dit, f"référence {e}, épreuve cassée : {c}, dite au rapport : {dit} (attendu 0, 2, vrai)"
    if nom in ("S22", "S23", "S24", "S25", "S27"):
        racine = fabriquer(tmp)
        ecrire(racine, "programmes/AUTRE.py", "import os\n\n\ndef jamais():\n    return os.sep\n")
        e = certifier(cert, racine, "--ecrire-la-reference")
        attendu = {"S22": 1, "S23": 1, "S24": 2, "S25": 0, "S27": 1}[nom]
        if nom == "S22":
            ecrire(racine, "programmes/AUTRE.py", "")
        elif nom == "S23":
            ecrire(racine, "programmes/AUTRE.py", "\n\ndef jamais():\n    return os.sep\n")
        elif nom == "S24":
            with open(os.path.join(racine, "programmes", "AUTRE.py"), "wb") as f:
                f.write(b"# \xe9t\xe9\nimport os\n\n\ndef jamais():\n    return os.sep\n")
        elif nom == "S27":
            os.remove(os.path.join(racine, "programmes", "AUTRE.py"))
        else:
            ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve(TOUS + "; import AUTRE; AUTRE.jamais()"))
        c = certifier(cert, racine)
        dit = nom != "S24" or "que Python ne sait pas lire" in lire(racine, RAPPORT)
        return (e == 0 and c == attendu and dit,
                f"référence {e}, certification {c}" + (f", « que Python ne sait pas lire » au rapport : {dit}" if nom == "S24" else "")
                + f" (attendu 0, {attendu}" + (", vrai)" if nom == "S24" else ")"))
    if nom == "S43":
        # 15-11-2026 (superviseur R-759 GHUB, 2.1) : une épreuve jouée par la certification ne reçoit AUCUNE variable des
        # fichiers de commandes de GitHub (le résumé public, GITHUB_ENV, GITHUB_OUTPUT…), même quand le certificateur
        # les a ; les noms sont ÉCRITS ici, pas lus au fabricant : l'épreuve ne lit pas la liste qu'elle éprouve
        racine, e = base(tmp, cert)
        noms = ("GITHUB_ENV", "GITHUB_PATH", "GITHUB_OUTPUT", "GITHUB_STATE", "GITHUB_STEP_SUMMARY", "BASH_ENV")
        ecrire(racine, "tests/EPREUVE_GITHUB.py", "import os, sys\n"
               f"sys.exit(1 if any(n in os.environ for n in {noms!r}) else 0)\n")
        env = dict(os.environ, **{n: os.path.join(tmp, "commandes_" + n.lower()) for n in noms})
        c = certifier(cert, racine, env=env)
        return e == 0 and c == 0, f"référence {e}, certification avec les six variables posées {c} (attendu 0, 0)"
    if nom == "S26":
        racine, e = base(tmp, cert)
        ecrire(racine, "tests/EPREUVE_GIT.py", "import os, sys\n"
               "sys.exit(0 if os.environ.get('GIT_CONFIG_GLOBAL') == os.devnull and os.environ.get('GIT_CONFIG_NOSYSTEM') == '1'"
               " and os.environ.get('GIT_CONFIG_COUNT') == '0' else 1)\n")
        c = certifier(cert, racine)
        return e == 0 and c == 0, f"référence {e}, certification {c} (attendu 0, 0)"
    if nom == "S13":
        racine = fabriquer(tmp)
        ecrire(racine, "tests/EPREUVE_B.py", epreuve(TOUS))
        e = certifier(cert, racine, "--ecrire-la-reference")
        os.remove(os.path.join(racine, "tests", "EPREUVE_B.py"))
        c = certifier(cert, racine)
        return e == 0 and c == 1, f"référence {e}, épreuve disparue : {c} (attendu 0 puis 1)"
    racine, e = base(tmp, cert)
    if e != 0:
        return False, f"la référence du dépôt minuscule ne s'écrit pas : {e}"
    if nom == "Z0":
        c = certifier(cert, racine)
        dit = "VERSION CERTIFIÉE" in lire(racine, RAPPORT)
        return c == 0 and dit, f"certification : {c}, « VERSION CERTIFIÉE » au rapport : {dit} (attendu 0, vrai)"
    attendu, apres = {"S1": 1, "S2": 1, "S4": 2, "S6": 1, "S7": 1, "S8": 0, "S10": 1, "S11": 1,
                      "S28": 0, "S29": 1, "S34": 1, "S41": 0}.get(nom), ""
    if nom == "S1":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve("assert C.double(2) == 5"))
    elif nom == "S2":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve("C.double(2); C.signe(3); C.signe(-3)"))
    elif nom == "S4":
        ecrire(racine, "programmes/EPREUVES_X.py", "import sys\nsys.exit(0)\n")
    elif nom == "S6":
        ecrire(racine, "tests/EPREUVE_LENTE.py", "import time\ntime.sleep(60)\n")
    elif nom == "S7":
        ecrire(racine, "programmes/NOUVEAU.py", "def oubliee():\n    return 0\n")
    elif nom == "S8":
        ecrire(racine, "programmes/CALCUL.py", "# deux lignes\n# ajoutées\n" + CALCUL)
    elif nom == "S10":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", LEURRE)
    elif nom == "S34":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", REMIS)
    elif nom == "S28":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", EFFACEE.format(ajout="", appels=TOUS))
    elif nom == "S29":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", EFFACEE.format(ajout="\n# leurre\n", appels=TOUS))
    elif nom == "S41":
        ecrire(racine, "tests/EPREUVE_CALCUL.py", EFFACEE_PAR_SON_DOSSIER.format(appels=TOUS))
    elif nom == "S11":
        ecrire(racine, "programmes/CALCUL.py", CALCUL.split("\n\n\ndef signe")[0] + "\n")
        ecrire(racine, "programmes/lib/SIGNE.py", "def signe(x):\n    if x >= 0:\n        return 1\n    return -1\n")
        ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve("C.double(2); C.triple(2)"))
    elif nom == "S9":
        avant = lire(racine, REFERENCE)
        ecrire(racine, "tests/EPREUVE_CALCUL.py", epreuve("C.double(2); C.signe(3); C.signe(-3)"))
        c1 = certifier(cert, racine, "--ecrire-la-reference")
        garde = lire(racine, REFERENCE) == avant
        c2 = certifier(cert, racine, "--ecrire-la-reference", "--accord", "essai du 02-10-2026")
        porte = lire(racine, REFERENCE) != avant and "essai du 02-10-2026" in lire(racine, REFERENCE)
        return (c1 == 1 and garde and c2 == 0 and porte,
                f"sans accord : {c1}, référence gardée : {garde} ; avec accord : {c2}, accord porté : {porte} "
                "(attendu 1, vrai, 0, vrai)")
    c = certifier(cert, racine)
    if nom == "S6":
        lente = [l for l in lire(racine, RAPPORT).splitlines() if l.startswith("| tests/EPREUVE_LENTE.py |")]
        apres = f", ligne du rapport : {lente[0] if lente else 'absente'}"
        return c == 1 and bool(lente) and "| 124 |" in lente[0], f"certification : {c} (attendu 1, code 124){apres}"
    return c == attendu, f"certification : {c} (attendu {attendu})"


NOMS = ["Z0"] + [f"S{i}" for i in range(1, 58)]

# Chaque correction du certificateur, retirée une à la fois : (nom, [(ancien, nouveau)], cas qui DOIT changer de résultat).
SABOTAGES = [
    ("crédit sans empreinte", CREDULE, "S10"),
    ("copie effacée non vue", [("        sys.addaudithook(_ecoute)\n", "")], "S28"),
    ("délai propre ignoré", [("coupure(cle, delais, durees), lectures)", "DUREE_MAX_EPREUVE, lectures)")], "S30"),
    ("série jouée la nuit malgré sa déclaration",
     [('        if chemin in series and "--saboter" in arguments:\n', "        if False:\n")], "S31"),
    ("relevé cru sans regarder les fichiers",
     [("    code, raison = serie.verifier_la_serie(", "    code, raison = 0, \"cru\" or serie.verifier_la_serie(")], "S32"),
    ("lectures de la nuit non transmises", [("lus_par_epreuve.get(chemin, set()))", "None)")], "S35"),
    ("lectures de la nuit non relevées", [('        env["CERTIF_LECTURES"] = lectures\n', "        pass\n")], "S31"),
    ("essais refaits non comparés au relevé", [("    ecarts = [n for n in choix if rendues.get(n) != attendues[n]]\n",
                                                "    ecarts = []\n")], "S37"),
    ("aucun essai refait malgré la table", [('            if code == 0 and series[chemin]["essais"]:\n',
                                             "            if False:\n")], "S37"),
    ("relevé absent cru", [('        return 2, 0, [f"série hors de la nuit : {len(trouves)} relevé(s)',
                            '        return 0, 0, [f"série hors de la nuit : {len(trouves)} relevé(s)')], "S33"),
    ("empreinte prise à la fin seulement", [("                        vus[f] = _avant[f]\n", "                        pass\n")], "S28"),
    # Le même retrait, la sonde privée de son cas de copie effacée (elle appelle la fonction dans le dépôt) :
    # S28 doit rougir par lui-même, pas seulement par le calibrage.
    ("copie effacée non vue, sonde sans son cas de copie",
     [("        sys.addaudithook(_ecoute)\n", ""),
      ('("copie", "S.appelee_dans_une_copie_effacee()" + effacer)', '("depot", "S.appelee_dans_une_copie_effacee()")')],
     "S28"),
    ("programmes/ sans sous-dossiers",
     [("                trouves[os.path.relpath(a, racine)] = a",
       "                trouves.update({os.path.relpath(a, racine): a} if d == os.path.join(racine, \"programmes\") else {})")],
     "S11"),
    ("comparaison par totaux et non par texte",
     [("pires = [t for t, n in m[cle].items() if n > r.get(cle, {}).get(t, 0)]",
       "pires = [\"total\"] if sum(m[cle].values()) > sum(r.get(cle, {}).values()) else []")], "S12"),
    ("outil reconnu à son nom dans un texte",
     [("if f[:-3] in importes:", "if any(f[:-3] in t for g, t in textes.items() if g != f):")], "S14"),
    # 21-11-2026 (A-972) : la comparaison se fait sur la forme sans « --seulement=… » (`comparer`, morceaux)
    ("épreuve disparue non vue", [("if forme(l) not in joues:", "if False:")], "S13"),
    ("dérive de mesure non reconnue",
     [("if reculs_mesure and not non_jouees and not rouges and not disparues and reference.get(\"empreinte_du_code\") == empreinte:",
       "if False:")], "S15"),
    ("épreuve non déclarée tolérée", [("if not calibree or non_declarees:", "if not calibree:")], "S4"),
    ("référence absente tolérée", [("if reference is None and not ecrire:", "if False:")], "S3"),
    ("table de lancement illisible non rattrapée",
     [('lancements, non_declarees = [], [f"épreuves illisibles ({type(e).__name__}: {e})"]', "raise")], "S19"),
    ("épreuve illisible non rattrapée", [("except (OSError, ValueError, KeyError, TypeError, SyntaxError) as e:",
                                         "except (OSError, ValueError, KeyError, TypeError) as e:")], "S21"),
    ("programme illisible pris pour disparu", [("    if illisibles or non_mesures:\n", "    if False:\n")], "S20"),
    ("programme illisible par Python non vu",
     [("    illisibles = programmes_illisibles(ou)\n", "    illisibles = []\n")], "S24"),
    ("épreuves jouées avec la configuration Git de la machine",
     # le sabotage ÔTE l'isolement, au lieu de seulement ne plus le poser : quand la certification rejoue ces
     # épreuves, l'isolement est déjà dans l'environnement hérité, et le sabotage restait vert (02-10-2026, 20h06)
     [('SANS_LA_CONFIGURATION_GIT_DE_LA_MACHINE = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",',
       'SANS_LA_CONFIGURATION_GIT_DE_LA_MACHINE = {"GIT_CONFIG_GLOBAL": "", "GIT_CONFIG_NOSYSTEM": "",')], "S26"),
    ("ligne non éprouvée supprimée tolérée (programme vidé)", [("        if otees:\n", "        if False:\n")], "S22"),
    ("ligne non éprouvée supprimée tolérée (une ligne en moins)", [("        if otees:\n", "        if False:\n")], "S23"),
    ("programme non éprouvé supprimé toléré", [("        if nom not in sources and r.get(\"lignes_non_examinees\"):\n",
                                                "        if False:\n")], "S27"),
    ("épreuve reconnue à son seul nom", [("or modes_d_epreuve(a)))", "or False))")], "S17"),
    ("référence qui recule écrite sans accord",
     [("elif reference is not None and reculs and not accord:", "elif False:")], "S9"),
    ("une ligne non examinée de plus tolérée",
     [("if pires:", "if False:")], "S12"),
    # 25-10-2026, superviseur R-759 : la mesure ne fait aucun geste que l'épreuve peut voir
    ("le manifeste ouvert par l'open de l'épreuve",
     [('                with _ouvrir(os.path.join(d, "manifeste.', '                with open(os.path.join(d, "manifeste.')], "S40"),
    ("les lectures de la mesure notées comme celles de l'épreuve",
     [("isinstance(arguments[0], (str, bytes)) or _dans_la_mesure[0]:", "isinstance(arguments[0], (str, bytes)):")], "S39"),
    ("le lien suivi, l'entrée effacée prise pour un dossier, et les lectures de la mesure notées",
     [("                if stat.S_ISLNK(os.lstat(nom).st_mode):\n                    return\n", ""),
      ("                elif une_entree:\n                    return\n", ""),
      ("isinstance(arguments[0], (str, bytes)) or _dans_la_mesure[0]:", "isinstance(arguments[0], (str, bytes)):")], "S38"),
    # 04-11-2026, décision n°71 : la portée du relevé passe de la table à la vérification
    ("portée du relevé non transmise", [('                                           entree_de_la_serie.get("portee"))',
                                         '                                           None)')], "S42"),
    # 15-11-2026, superviseur R-759 GHUB 2.1 : le résumé public et les autres fichiers de commandes de GitHub
    ("fichiers de commandes de GitHub transmis aux épreuves",
     [("    for v in fichiers_de_commandes_de_github():\n        env.pop(v, None)\n", "")], "S43"),
    # 09-12-2026, cause 01 a (superviseur R-759 du 09-12-2026) : la copie sans .git sur déclaration
    ("la déclaration « sans_git » ignorée", [('if (copies or {}).get(chemin) == "sans_git":', "if False:")], "S44"),
    ("la copie sans .git donnée à toutes les épreuves",
     [('if (copies or {}).get(chemin) == "sans_git":', "if True:")], "S45"),
    ("le plafond de git non posé à l'épreuve", [('env_en_plus={"GIT_CEILING_DIRECTORIES": a_part})', "env_en_plus={})")],
     "S46"),
    ("une valeur de déclaration inconnue acceptée",
     [("isinstance(v.value, str) and v.value in COPIES_DECLARABLES)", "isinstance(v.value, str))")], "S47"),
    ("l'historique joignable non vérifié", [("    if r.returncode == 0:\n        return copie, f\"l'historique reste",
                                            "    if False:\n        return copie, f\"l'historique reste")], "S48"),
    ("l'empreinte de l'arbre non vérifiée", [("        if empreinte_de_l_arbre(copie) != empreinte_racine:\n",
                                              "        if False:\n")], "S49"),
    # 09-12-2026, A-1356 : le lancement « --saboter » se déduit de l'arbre
    ("retour à la règle « sous-chaîne »", [('        elif accepte_saboter(textes[f], "tests/" + f):\n',
                                           '        elif "--saboter" in textes[f]:\n')], "S50"),
    ("« --saboter » jamais reconnu (sys.argv)", [("    return any(isinstance(n, ast.Constant) and n.value == \"--saboter\"",
                                                  "    return False and any(isinstance(n, ast.Constant) and n.value == \"--saboter\"")],
     "S51"),
    ("« --saboter » jamais reconnu (argparse)", [("    return any(isinstance(n, ast.Constant) and n.value == \"--saboter\"",
                                                  "    return False and any(isinstance(n, ast.Constant) and n.value == \"--saboter\"")],
     "S52"),
    ("les arguments de sous-processus non écartés", [("                ecartees |= {id(x) for x in ast.walk(a)}\n",
                                                       "                ecartees |= set()\n")], "S53"),
    ("toute fonction nommée run prise pour subprocess",
     [("        if isinstance(n, ast.Call) and de_subprocess(n.func):\n",
       "        if isinstance(n, ast.Call) and getattr(n.func, \"attr\", getattr(n.func, \"id\", None)) in APPELS_DE_SOUS_PROGRAMME:\n")],
     "S55"),
    # 09-12-2026, A-1362 : un « --saboter » remplacé par une famille de tranches ne se joue plus la nuit
    ("la famille qui remplace le « --saboter » ignorée", [('        if "tests/" + f in ailleurs:', "        if False:")],
     "S56"),
    ("la déclaration acceptée sans famille", [('or "tranches" not in e or', "or")], "S57"),
    ("le chemin relatif à un dossier ouvert résolu par le dossier courant",
     [("                if dir_fd is not None and not os.path.isabs(nom):\n", "                if False:\n")], "S41"),
]


def jouer(travail):
    """Joue un travail (cas seul, ou cas avec un certificateur saboté) dans son dossier jetable et rend son résultat.

    ① RÔLE — Une unité de travail pour l'exécution en parallèle.
    ② CONTEXTE D'APPEL — `main`, par un groupe de quatre fils.
    ③ ENTRÉE — `travail` : (nom du cas, nom du sabotage ou None, remplacements).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — QUATRE valeurs : le nom du cas, le nom du sabotage (None sans sabotage), réussi, le détail ; un sabotage
      qui ne s'applique plus rend « réussi » à None.
      [rend: 4]
    ⑥ TRAITEMENT — un dossier jetable, le certificateur (saboté si demandé), `cas`, effacement.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit puis efface un dossier jetable.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    nom, sabotage, remplacements = travail
    tmp = tempfile.mkdtemp(prefix="epreuve_certif_")
    try:
        cert = CERTIFICATEUR
        if sabotage:
            try:
                cert = saboter_le_certificateur(tmp, CERTIFICATEUR, remplacements)
            except ValueError as e:
                return nom, sabotage, None, str(e)
            os.makedirs(os.path.join(tmp, "cas"))
            ok, detail = cas(nom, cert, os.path.join(tmp, "cas"))
            return nom, sabotage, ok, detail
        try:
            ok, detail = cas(nom, cert, tmp)
        except ValueError as e:     # S5, S6, S16 sabotent le certificateur eux-mêmes : un sabotage périmé se dit
            return nom, "interne au cas " + nom, None, str(e)
        return nom, None, ok, detail
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    """Joue les quarante-quatre cas, puis, avec --saboter, chaque sabotage ; rend 0, 1 ou 2.

    ① RÔLE — Le programme entier (voir la fiche en tête).
    ② CONTEXTE D'APPEL — La ligne de commande ; le certificateur, à chaque certification.
    ③ ENTRÉE — Voir la fiche en tête.
    ④ CONDITIONS D'ENTRÉE — Le module `coverage` est installé.
    ⑤ SORTIE — Le code de sortie, 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — les cas en parallèle, une ligne par cas ; les sabotages : le cas visé doit ÉCHOUER.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir la fiche en tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance le certificateur des dizaines de fois sur des dépôts minuscules.
    ⑪ TERMINAISON — Rend la main au bloc de lancement.
      [sort: non]
    """
    if not os.path.isfile(CERTIFICATEUR):
        print(f"ÉPREUVES IMPOSSIBLES — certificateur introuvable : {CERTIFICATEUR}")
        return 2
    travaux = [(n, None, None) for n in NOMS]
    if "--saboter" in sys.argv:
        travaux += [(c, s, r) for s, r, c in SABOTAGES]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as groupe:
        resultats = list(groupe.map(jouer, travaux))
    echecs, casses = 0, 0
    for nom, sabotage, ok, detail in resultats:
        if sabotage is None:
            print(f"{'✅' if ok else '❌'} {nom} — {detail}")
            echecs += not ok
        elif ok is None:
            print(f"⛔ sabotage « {sabotage} » — {detail}")
            casses += 1
        else:
            print(f"{'✅' if not ok else '❌'} sabotage « {sabotage} » : {nom} {'rougit' if not ok else 'RESTE VERT'} — {detail}")
            echecs += bool(ok)
    if casses:
        print(f"VERDICT : {casses} sabotage(s) ne s'appliquent plus — épreuves non concluantes")
        return 2
    print("VERDICT : tout est conforme" if not echecs else f"VERDICT : {echecs} échec(s)")
    return 0 if not echecs else 1


if __name__ == "__main__":
    sys.exit(main())
