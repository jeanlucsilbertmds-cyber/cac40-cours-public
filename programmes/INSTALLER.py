#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""INSTALLER.py — Ven 20-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Demande de Jean-Luc du 20-11-2026 à 19h38 (voir programmes/LIVRER.py) : installer une branche relue
sur main par un PROGRAMME, jamais de mémoire. Règle A-818 (Jean-Luc, 15-11-2026 à 15h42 et 15h48) : « juste avant
d'installer, on regarde si un traitement tourne ou attend son tour […] : s'il n'y en a aucun, on installe tout de
suite ; s'il y en a un, on attend qu'il finisse, puis on revérifie ». Assouplie par la décision de Jean-Luc du
09-12-2026 à 17h23, « Alors c'est oui » : A-818 ne bloque plus que pour le CIRCUIT DU SOIR et la CERTIFICATION (et
tout circuit qui lit ou pousse main, ou inconnu), plus pour les passages d'épreuves — sur une version en attente
« travail-… » seulement : un passage sur main bloque toujours (superviseur R-759 du 09-12-2026 ; `classer_un_passage`,
table CONTRATS_DES_FICHIERS.CIRCUITS_ET_MAIN, classement par FICHIER de circuit).
Réparation du 20-11-2026 au soir (relecteur neuf : « NON DÉPLOYABLE », parce qu'une exception levée APRÈS la poussée
de main sortait en « refusé, rien installé » alors que main avait bougé ; superviseur R-759 : « RUSTINE, À REPRENDRE,
AVEC SIMPLIFICATION ») : INSTALLER S'ARRÊTE À LA FUSION POUSSÉE. Il ne publie plus rien : programmes/REPUBLIER.py
amène le public à main (lancé à la main, et vérifié en tête du circuit du soir). Avant de fusionner, il exige la
PREUVE des épreuves longues lue dans les RESULTAT.json de GitHub, jamais dans la note du Chat.
Décision de Jean-Luc du 21-11-2026 à 13h27 (réponse « 1 » à la question N-2 du Chat de 13h25, critère : « le circuit
du soir ne doit jamais tomber à cause d'une installation » ; choix « 1. INSTALLER enchaîne lui-même la republication
(recommandé) ») : APRÈS la fusion poussée, INSTALLER lance lui-même programmes/REPUBLIER.py (le programme existant,
par sous-processus : R-708, aucune ligne recopiée), puis « REPUBLIER.py --verifier » sur main et un clone public neuf.
Il ne rend 0 que si ce contrôle passe ; sinon il rend 4 et dit « main installé, public EN RETARD : lancer REPUBLIER »
avec la commande exacte. Le pas « Le public porte-t-il le code de main ? » du circuit du soir reste la seconde ligne
de défense.

① RÔLE — Installer sur main une branche travail-… jugée DÉPLOYABLE par Cowork, dont les épreuves longues ont été
  jouées par GitHub sur le code relu et rendent toutes 0.
② CONTEXTE D'APPEL — À la main par le Chat, depuis la racine de son clone privé :
  python3 -B programmes/INSTALLER.py <branche travail-…>
  (la republication est enchaînée par INSTALLER ; sur le code 4 seulement : python3 -B programmes/REPUBLIER.py)
③ ENTRÉE — La branche. Les variables LIVRER_* de programmes/LIVRER.py valent ici aussi.
④ CONDITIONS D'ENTRÉE — Celles de LIVRER.py ; ETAT_DES_TRAVAUX.py posé à côté de ce programme (il juge le verdict) ; main n'est extraite dans aucun worktree, ou dans un worktree propre à
  la pointe d'origin/main.
⑤ SORTIE — Le code de sortie : 0 INSTALLÉ ET PUBLIC À JOUR (main poussée, REPUBLIER puis REPUBLIER --verifier
  rendent 0) · 4 INSTALLÉ, PUBLIC EN RETARD (main poussée, mais la republication ou son contrôle a échoué : la
  commande à lancer est affichée) · 1 REFUSÉ, rien installé (RELU absent, pas de Cowork, verdict non déployable au sens
  d'ETAT_DES_TRAVAUX.est_deployable, question pour Jean-Luc dans le RELU, pointe
  relue hors de l'histoire ou dépassée par du code, base relue absente ou hors de main (R-767), main entrée depuis la pointe relue par du code non éprouvé avec
  elle (G1, G2 de `verifier_la_base_eprouvee`), preuve des épreuves absente, d'une autre pointe ou rouge, fusion
  en conflit, poussée de main refusée) · 3 RÉESSAYER (un passage d'un circuit qui lit ou pousse main, ou d'un circuit
  inconnu, tourne ou attend, A-818 assouplie le 09-12-2026 ; rien n'est écrit) ·
  5 PLANTAGE (exception imprévue : l'état de main est à relire, le programme ne sait pas s'il a poussé).
⑥ TRAITEMENT — ① RELU de la branche lu et jugé · ② preuve des épreuves longues (`prouver_les_epreuves`) · ③ aucun
  passage en cours ni en attente au public ni au privé dont le circuit lit ou pousse main, ou est inconnu
  (`passages_en_cours`, `classer_un_passage` ; décision de Jean-Luc du 09-12-2026 à 17h23 : un passage d'épreuves
  sur une version « travail-… » n'empêche plus d'installer ; sur main, si) · ④ fusion --no-ff dans le worktree de main, entrée
  « installation » au registre dans le commit de fusion, poussée sans force · ⑤ republication enchaînée
  (`republier_apres_installation`) : REPUBLIER, puis REPUBLIER --verifier → code 0, ou 4.
⑦ UNITÉ — Heures de Paris (registre).
⑧ POURQUOI — Voir le sens en tête ; pour l'étape ③, décision de Jean-Luc du 09-12-2026 à 17h23, mot pour mot :
  « Alors c'est oui » (A-818 ne bloque plus que pour le circuit du soir et la certification, plus pour les passages
  d'épreuves ; texte complet au ⑧ de `classer_un_passage`). Installer et publier restent deux PROGRAMMES (chacun simple, chaque code juste),
  mais INSTALLER enchaîne le second (décision du 21-11-2026 à 13h27) : sans cela, le circuit du soir tombait au pas
  « Poser les programmes publics » jusqu'à ce que quelqu'un pense à lancer REPUBLIER (N-2 du RELU de Cowork).
⑨ CE QUI CLOCHE — Entre le regard ③ et la poussée, un passage peut démarrer (quelques secondes). Sur le code 4, le
  public reste en retard tant que REPUBLIER n'a pas tourné : le circuit du soir le signale en tête (pas « Le public
  porte-t-il le code de main ? ») et nomme la commande. Le REPUBLIER lancé est celui posé à côté de ce programme (le
  clone du Chat), pas celui de main : un REPUBLIER changé par la branche installée ne sert qu'au passage suivant ; mais
  publication ET vérification prennent le FABRICANT de main (`LIVRER.fabricant_de`, N-21 du RELU de Cowork sur
  4e4dc386f). Une branche dont la note déclare « aucune » épreuve longue ne s'installe sans preuve que si elle ne
  change rien hors de echanges/, archives/ et du registre, et aucun exécutable même là (`code_change_par` ; N-3, puis
  N-14 du RELU de Cowork sur e7b230083, puis D-B du relecteur neuf sur ca4ecc33e, 09-12-2026). Le regard ③ précède la fusion ; l'étape ⑤ peut ensuite publier jusqu'à 7 200 s : une
  installation lancée peu avant 20h peut pousser au public pendant le circuit du soir, qui garde son pas de défense
  (N-23 du RELU de Cowork sur 4e4dc386f ; éviter l'heure qui précède 20h est une question posée à Jean-Luc, pas une
  décision).
⑩ EFFET — Pousse sur main au privé, jamais en force. Au public, seulement par REPUBLIER (son fabricant, sans force).
⑪ TERMINAISON — Sort du programme par sys.exit.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import LIVRER as L
# Le seul juge de la valeur d'un verdict et de la question à Jean-Luc (R-708 ; lot INSTFIX du 02-12-2026, A-1136).
import ETAT_DES_TRAVAUX as E
# La table des circuits qui bloquent une installation (A-818 assoupli le 09-12-2026), déclarée une fois (R-708).
import CONTRATS_DES_FICHIERS as C

RELU = "echanges/RELU.md"
INSTALLE, REFUS, REESSAYER, PLANTAGE = 0, 1, 3, L.PLANTAGE
PUBLIC_EN_RETARD = 4   # main installée, public non prouvé à jour (décision de Jean-Luc du 21-11-2026 à 13h27)
REPUBLIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "REPUBLIER.py")
# Le lecteur des résultats d'UNE épreuve longue, sorti d'ici le 10-12-2026 pour que la porte du premier verdict lise la
# même chose (R-708, lot travail-portes-du-premier-verdict) ; ses deux constantes y sont écrites une fois.
import RESULTATS_DES_EPREUVES_LONGUES as RL
BRANCHES_DES_RESULTATS = RL.BRANCHES_DES_RESULTATS   # le préfixe EPREUVES_BRANCHES du fabricant, au privé
DOSSIER_DES_RESULTATS = RL.DOSSIER_DES_RESULTATS     # où le circuit dépose RESULTAT.json sur ces branches


# « Même code » : depuis le 09-12-2026 (relecteur neuf sur ca4ecc33e, D-B : LIVRER.changes_hors_permis tolère tout
# echanges/ et archives/, et donc echanges/outil.py), INSTALLER ne l'appelle plus : `juger_le_relu`, `meme_code` et
# la preuve de « aucune » passent par `code_entre(…, ecrits_sur_main=False)`, la même propriété que G1 et G2.
# La ligne de signature d'un RELU de Cowork : un seul motif, lu ici par `juger_le_relu` et par le détecteur « relu »
# de programmes/ADAPTATEUR_EXECUTION_CAC40.py (R-708 ; OUT1-4 du RELU de Cowork du 02-12-2026, 05h14).
MOTIF_RELU_PAR_COWORK = re.compile(r"(?im)^\s*RELU PAR\s*:\s*\**\s*Cowork\b")


def juger_le_relu(racine, branche):
    """Étape ① : le dernier RELU de la branche permet-il l'installation ? Rend la pointe relue, ou lève Arret(1).

    ① RÔLE — N'installer que ce que Cowork a jugé DÉPLOYABLE, à la pointe qui sera installée.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : le clone privé · `branche`.
    ④ CONDITIONS D'ENTRÉE — origin/<branche> lu.
    ⑤ SORTIE — UNE valeur : le commit relu (40 caractères).
      [rend: 1]
    ⑥ TRAITEMENT — echanges/RELU.md à origin/<branche> : une ligne « RELU PAR : Cowork » ; le dernier commit qui
      touche ce fichier a pour auteur exactement « cowork » (casse ignorée) ; UN seul titre « VERDICT : … », dont la valeur
      est jugée par ETAT_DES_TRAVAUX.est_deployable, le seul juge (R-708) : « DÉPLOYABLE » seul ou « DÉPLOYABLE (défauts
      acceptés : règle A-1057 — <liste>) » (A-1057, décision de Jean-Luc du 02-12-2026 à 11h40, A-1136), tout le reste
      refusé (« DÉPLOYABLE APRÈS CORRECTIONS », « NON DÉPLOYABLE », « DÉPLOYABLE ? »…) ; aucune ligne « QUESTION POUR
      JEAN-LUC » hors des blocs de code (ETAT_DES_TRAVAUX.question_pour_jean_luc) ; « pointe relue <sha> » se résout, est un
      ancêtre de la pointe (sabotage M5 du relecteur : une pointe hors de l'histoire), et seuls echanges/, archives/
      et le registre des travaux ont changé depuis ; la « base relue » du RELU est sur main et sous la pointe relue
      (`verifier_la_base_relue`, R-767, 09-12-2026) ; enfin `verifier_la_base_eprouvee` (G1, G2 de la file
      d'intégration, 09-12-2026) : rien n'est entré sur main depuis la pointe relue qui n'ait été éprouvé avec elle.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du 20-11-2026, étape ① ; l'auteur du commit est une PROPRIÉTÉ que le texte seul ne donne
      pas (un RELU écrit par un relecteur neuf du Chat porte aussi « RELU PAR »).
    ⑨ CE QUI CLOCHE — L'auteur git se déclare : n'importe qui peut écrire « cowork » ; c'est un filet contre l'oubli,
      pas une preuve (relecture de Cowork, D-5). Le nom est comparé EN ENTIER (« Claude (pas cowork) » refusé).
      Le format exigé est écrit au mode d'emploi des échanges, section « CE QUE LES PROGRAMMES LISENT » (D-4).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    ref = f"origin/{branche}"
    lu = L.git(racine, "show", f"{ref}:{RELU}")
    if lu.returncode != 0:
        raise L.Arret(REFUS, f"{RELU} absent de {ref}")
    texte = lu.stdout
    if not MOTIF_RELU_PAR_COWORK.search(texte):
        raise L.Arret(REFUS, "le RELU ne porte pas « RELU PAR : Cowork »")
    auteur = L.git(racine, "log", "-1", "--format=%an", ref, "--", RELU).stdout.strip()
    if not L.est_cowork(auteur):
        raise L.Arret(REFUS, f"le dernier commit du RELU n'est pas de Cowork (auteur : {auteur or 'aucun'})")
    verdicts = re.findall(r"(?m)^#+\s*VERDICT\s*:\s*(.+?)\s*$", texte)
    if len(verdicts) != 1:
        raise L.Arret(REFUS, f"le RELU porte {len(verdicts)} titre(s) « VERDICT : » (un seul attendu)")
    valeur = re.sub(r"[*`_]", "", verdicts[0]).strip()
    if not E.est_deployable(valeur):
        raise L.Arret(REFUS, f"verdict « {valeur} » : seuls « DÉPLOYABLE » et « DÉPLOYABLE (défauts acceptés : règle "
                             f"A-1057 — <liste>) » s'installent")
    question = E.question_pour_jean_luc(texte)
    if question:
        raise L.Arret(REFUS, f"le RELU pose une question à Jean-Luc, rien ne s'installe avant sa réponse : « {question[:120]} »")
    m = re.search(r"(?i)pointe relue\s*:?\s*`?([0-9a-f]{7,40})", texte)
    if not m:
        raise L.Arret(REFUS, "le RELU ne dit pas sa « pointe relue »")
    relue = L.git(racine, "rev-parse", "--verify", "-q", m.group(1) + "^{commit}").stdout.strip()
    if not relue or L.git(racine, "merge-base", "--is-ancestor", relue, ref).returncode != 0:
        raise L.Arret(REFUS, f"pointe relue {m.group(1)} inconnue ou hors de l'histoire de {ref}")
    if L.git(racine, "merge-base", "--is-ancestor", ref, "origin/main").returncode == 0:
        raise L.Arret(REFUS, f"{ref} est déjà dans origin/main : rien à installer")
    verifier_la_base_relue(racine, texte, relue)   # R-767 : la relecture partait-elle de main ?
    hors = code_entre(racine, relue, ref, ecrits_sur_main=False)   # D-B : jamais un exécutable, même sous echanges/
    if hors:
        raise L.Arret(REFUS, f"{len(hors)} fichier(s) changé(s) depuis la pointe relue {relue[:12]} : {', '.join(hors[:5])}")
    verifier_la_base_eprouvee(racine, relue)   # G1 et G2 de la file d'intégration (09-12-2026)
    return relue


# G1 et G2 du RÉPARTITEUR DE TRAVAUX (répartir sur GitHub, sur Cowork et sur le Chat ; décision de Jean-Luc du
# 09-12-2026 à 16h12, gardes du superviseur du même jour). Ce qui peut entrer sur main SANS avoir été éprouvé avec la
# pointe relue est une PROPRIÉTÉ, jamais un dossier (superviseur R-759 du 09-12-2026, écart 3 « ARRÊTER ET
# SIMPLIFIER » : avec des préfixes larges, un commit direct ajoutant donnees/signal_pirate.py et redirigeant
# module_signal d'une fiche de donnees/cac40_strategies.csv vers lui passait G2). Critère : renommer un dossier ne
# change pas l'avis. Toléré seulement : (a) un fichier DÉCLARÉ écrit par un robot
# (CONTRATS_DES_FICHIERS.ECRITS_SUR_MAIN_PAR_LES_ROBOTS), ou une NOTE (les préfixes « même code » de LIVRER —
# echanges/, archives/ —, le registre des travaux, NOTES_ECRITES_SUR_MAIN) ; ET (b) jamais un exécutable (`est_executable`).
NOTES_ECRITES_SUR_MAIN = ("BACKLOG_DECISIONS.md",)   # le Chat y écrit directement (39 commits du 20-11 au 09-12-2026)
C = L.charger(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CONTRATS_DES_FICHIERS.py"),
              "CONTRATS_D_INSTALLER")
ROBOTS = [re.compile(motif) for motif, _ in C.ECRITS_SUR_MAIN_PAR_LES_ROBOTS]


def lire_au_commit(racine, commit, chemin):
    """Rend (mode, début du texte) d'un chemin à un commit, ou None s'il n'y est pas.

    ① RÔLE — Donner à `est_executable` le bit exécutable et le début du fichier, lus dans git, jamais sur le disque.
    ② CONTEXTE D'APPEL — `est_executable`.
    ③ ENTRÉE — `racine` · `commit` · `chemin`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None si le chemin n'est pas au commit ; sinon un couple (le mode git en texte, au plus
      les 4 096 premiers caractères), que l'appelant reçoit comme une valeur.
      [rend: 1 ou 2]
    ⑥ TRAITEMENT — « git ls-tree » pour le mode (par LIVRER.git) ; « git show <commit>:<chemin> » lu en OCTETS, ici
      même, puis décodé en UTF-8 avec les octets illisibles remplacés (« \ufffd ») : le début d'un binaire se lit, « #! »
      en tête reste vu. Git absent ou trop long (600 s) : texte vide, comme un « git show » en échec.
    ⑦ UNITÉ — Caractères.
    ⑧ POURQUOI — Un chemin supprimé n'est lisible qu'à l'autre bout : l'appelant essaie les deux. Lecture en octets :
      le 10-12-2026 vers 06h22, « INSTALLER.py travail-rouges-faciles » est tombé en code 5 sur un UnicodeDecodeError —
      `meme_code` (pointe jouée df6e94658, pointe relue 1ed38bb1b) lisait au commit
      archives/BRANCHES_PUBLIQUES_SUPPRIMEES_CAR_ELLES_ANNULAIENT_LA_FILE_A-988_2026-11-25_13h25.bundle, un bundle git
      binaire ; LIVRER.lancer décode en texte strict, et d'autres programmes en dépendent : il ne change pas (A-1355).
    ⑨ CE QUI CLOCHE — Un fichier énorme est lu en entier par git avant d'être coupé. L'appel à git est écrit ici une
      seconde fois, hors de LIVRER.git (qui ne rend que du texte strict).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main ; chaque appel à git est borné (600 s).
      [sort: non]
    """
    ls = L.git(racine, "ls-tree", "-z", commit, "--", chemin)
    if ls.returncode != 0 or not ls.stdout.strip("\0"):
        return None
    mode = ls.stdout.split(" ", 1)[0]
    try:   # en octets : un binaire ne fait jamais tomber la garde (A-1355)
        lu = subprocess.run(["git", "-C", racine, "show", f"{commit}:{chemin}"], capture_output=True, timeout=600)
        octets = lu.stdout if lu.returncode == 0 else b""
    except (OSError, subprocess.TimeoutExpired):
        octets = b""
    return mode, octets[:4 * 4096].decode("utf-8", errors="replace")[:4096]


def est_executable(racine, avant, apres, chemin):
    """Dit si un chemin est du CODE par sa nature, quel que soit son dossier (propriété (b) de G1 et G2).

    ① RÔLE — Qu'aucun exécutable, ni aucune configuration qui fait exécuter, ne passe pour une note ou une donnée.
    ② CONTEXTE D'APPEL — `code_entre`, pour chaque chemin changé.
    ③ ENTRÉE — `racine` · `avant`, `apres` : les deux commits de la différence · `chemin`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si l'un des faits suivants tient, à `apres` ou à `avant` : extension de
      CONTRATS_DES_FICHIERS.EXTENSIONS_EXECUTABLES (casse ignorée) · nom de fichier égal au registre des stratégies
      (NOM_DU_REGISTRE_DES_STRATEGIES) · bit exécutable ou lien (mode 100755, 120000) · « #! » en tête · première ligne
      qui porte une case de GROUPE_DU_SIGNAL (une fiche de stratégie : le juge exécute le module qu'elle nomme) ;
      vrai aussi si le chemin n'est lisible à aucun des deux bouts (R-734 : rien de prouvé, donc du code).
      [rend: 1]
    ⑥ TRAITEMENT — Le nom d'abord, puis `lire_au_commit` aux deux bouts.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Écart 3 du superviseur du 09-12-2026 : « jamais un exécutable (.py, .sh, ou tout fichier lu comme
      configuration exécutable : cac40_strategies.csv et toute fiche de stratégie compte comme CODE), quel que soit
      le dossier ».
    ⑨ CE QUI CLOCHE — Limites déclarées pour le BACKLOG (superviseur R-759 n°2 du 09-12-2026) : (1) les extensions
      sont une ÉNUMÉRATION, donc fragile : .pth, .pyc, .so, .json, .ts ou un Makefile sous echanges/ passent pour des
      notes (aucun programme ne les y lit au 09-12-2026) ; (2) un sous-module (gitlink, mode 160000) n'est pas
      reconnu ; (3) une fiche de stratégie dont l'en-tête n'est pas en PREMIÈRE ligne (CSV précédé d'un commentaire)
      n'est pas reconnue ; (4) le CONTENU des fichiers de robots n'est pas jugé : une ligne ajoutée à
      donnees/cours_maitre.csv passe. Un fichier de données lu comme une suite d'ordres sous une autre forme n'est
      toléré que s'il est l'un des 18 motifs déclarés ou une note.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    nom = chemin.rsplit("/", 1)[-1]
    if nom.lower().endswith(tuple(C.EXTENSIONS_EXECUTABLES)) or nom == C.NOM_DU_REGISTRE_DES_STRATEGIES:
        return True
    lus = [x for x in (lire_au_commit(racine, apres, chemin), lire_au_commit(racine, avant, chemin)) if x]
    if not lus:
        return True
    for mode, texte in lus:
        tete = texte.split("\n", 1)[0]
        if mode in ("100755", "120000") or texte.startswith("#!") or any(
                case in re.split(r"[,;\t]", tete) for case in C.GROUPE_DU_SIGNAL):
            return True
    return False


def code_entre(racine, avant, apres, ecrits_sur_main=True):
    """Rend les chemins changés de `avant` à `apres` qui sont du CODE. Lève Arret(1) si la différence ne se lit pas.

    ① RÔLE — La seule écriture, dans INSTALLER, de « ce qui n'a pas pu être éprouvé » (R-708) : pour G1 et G2 sur
      main, et pour les queues d'une version (pointe relue → pointe installée, pointe jouée → pointe relue, base →
      pointe relue quand la note dit « aucune »).
    ② CONTEXTE D'APPEL — `verifier_la_base_eprouvee`, `verifier_l_arbre_de_la_fusion` (ecrits_sur_main vrai) ;
      `juger_le_relu`, `meme_code`, `prouver_les_epreuves` (ecrits_sur_main faux).
    ③ ENTRÉE — `racine` · `avant`, `apres` : deux commits ou arbres · `ecrits_sur_main` : vrai pour un changement
      sur main (les fichiers déclarés des robots et NOTES_ECRITES_SUR_MAIN sont alors tolérés), faux pour la queue
      d'une version (seuls echanges/, archives/ et le registre des travaux le sont, comme avant D-B).
    ④ CONDITIONS D'ENTRÉE — Les deux commits sont connus du clone.
    ⑤ SORTIE — UNE valeur : la liste des chemins (vide : rien qui s'exécute n'a changé).
      [rend: 1]
    ⑥ TRAITEMENT — « git diff --no-renames --name-only -z » (la forme de LIVRER.changes_hors_permis, pour les mêmes
      raisons : un renommage compte aux deux chemins, un nom accentué reste lisible). Un chemin est TOLÉRÉ si et
      seulement si (a) il est une note — égal à une entrée de LIVRER.CHANGEMENTS_SANS_CODE, du registre des travaux
      (LIVRER.REGISTRE) ou, sur main seulement, de NOTES_ECRITES_SUR_MAIN, ou sous l'une d'elles quand elle finit
      par « / » (un DOSSIER ; A2 du superviseur n°2 : « BACKLOG_DECISIONS.md.bak.json » n'est pas une note) — ou,
      sur main seulement, correspond EN ENTIER à un motif de CONTRATS_DES_FICHIERS.ECRITS_SUR_MAIN_PAR_LES_ROBOTS,
      ET (b) `est_executable` est faux. Tout autre chemin est rendu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Écart 3 du superviseur du 09-12-2026, voir le commentaire au-dessus de NOTES_ECRITES_SUR_MAIN.
      Mesures : donnees/x.py et une fiche redirigée rougissent (cas F6), demandes/run.sh rougit (F7), une ligne
      ajoutée à donnees/claude_journal_trades.csv passe (F8). D-B du relecteur neuf sur ca4ecc33e (09-12-2026) :
      echanges/outil.py et echanges/run.sh poussés après la pointe relue s'installaient (F7bis), et une preuve
      jouée sur une pointe dont la suite ajoute echanges/outil.py valait pour la pointe relue (I53).
    ⑨ CE QUI CLOCHE — Le Chat écrit aussi directement sur main sous etudes/IDEES_VIDEOS_INSTAGRAM/ et demandes/ : ce
      n'est plus toléré, une installation passe donc par une version qui porte ces fichiers ou attend qu'on les
      déclare. Le contenu d'un fichier de robot n'est pas jugé (une ligne fausse dans un journal passe : ce n'est pas
      du code).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    d = L.git(racine, "diff", "--no-renames", "--name-only", "-z", avant, apres)
    if d.returncode != 0:
        raise L.Arret(REFUS, f"G1/G2 : différence de {avant[:12]} à {apres[:12]} illisible, rien ne s'installe")
    notes = tuple(L.CHANGEMENTS_SANS_CODE) + (L.REGISTRE,) + (NOTES_ECRITES_SUR_MAIN if ecrits_sur_main else ())
    code = []
    for x in (c for c in d.stdout.split("\0") if c):
        note = any(x == p or (p.endswith("/") and x.startswith(p)) for p in notes)
        tolere = note or (ecrits_sur_main and any(r.fullmatch(x) for r in ROBOTS))
        if not tolere or est_executable(racine, avant, apres, x):
            code.append(x)
    return code


def verifier_l_arbre_de_la_fusion(racine, fusion, parents):
    """G1-arbre : l'arbre d'une fusion est-il celui que git aurait fabriqué seul, au code près ? Lève Arret(1) sinon.

    ① RÔLE — Fermer la FUSION TRUQUÉE : un commit à deux parents dont l'arbre porte un code qu'aucun des deux parents
      n'apporte. G1 ne regardait que les parents : une fusion dont le second parent est dans la pointe relue passait
      sans que son arbre soit lu.
    ② CONTEXTE D'APPEL — `verifier_la_base_eprouvee`, pour chaque fusion de la ligne principale de main depuis la
      pointe relue, avant le jugement de ses parents.
    ③ ENTRÉE — `racine` · `fusion` : le commit de fusion · `parents` : ses parents, le premier d'abord.
    ④ CONDITIONS D'ENTRÉE — git 2.38 ou plus (« merge-tree --write-tree » ; 2.43 sur la machine du Chat le 09-12-2026).
    ⑤ SORTIE — Rien ; lève Arret(REFUS).
      [rend: rien]
    ⑥ TRAITEMENT — Plus de deux parents → refus (une fusion « pieuvre » ne se refait pas ici). T = « git merge-tree
      --write-tree --name-only <p1> <p2> » : la fusion automatique. Code 0 : T sans conflit. Code 1 : des conflits ;
      ils ne sont admis que s'ils portent tous sous NOTES_REECRITES_PAR_CHAQUE_VERSION (echanges/ — la seule
      résolution qu'INSTALLER fait lui-même, `conflits_de_notes_resolus`) : T porte alors des marques de conflit
      dans ces notes, et la comparaison qui suit les tolère comme notes — ce qui revient à comparer APRÈS la même
      résolution, au contenu des notes près. Tout autre code, ou une sortie illisible → refus. Puis
      `code_entre(T, fusion)` doit être vide : la fusion n'a ajouté, au-delà de la fusion automatique, que des notes
      (le registre des travaux qu'INSTALLER y écrit) ou des fichiers déclarés de robots, et jamais un exécutable.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 n°2 du 09-12-2026 sur b5f329923, BLOQUANT : essai A1 (« git merge --no-ff
      --no-commit » puis programmes/PIRATE.py et une fiche de cac40_strategies.csv redirigée) et essai A1c (« git
      commit-tree $T -p origin/main -p origin/main~5 » avec programmes/PIRATE2.py) rendaient « PASSE ». Cas F12 et
      F13 de tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py.
    ⑨ CE QUI CLOCHE — Une fusion faite à la main qui a résolu un vrai conflit de CODE est refusée, même juste : elle
      doit passer par une version relue. Le contenu des notes en conflit n'est pas comparé.
    ⑩ EFFET — Lance git ; « merge-tree --write-tree » écrit des objets dans la base d'objets du clone (sans toucher
      ni l'index ni le worktree).
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    if len(parents) != 2:
        raise L.Arret(REFUS, f"G1 : la fusion {fusion[:12]} sur main a {len(parents)} parents : arbre non vérifiable")
    mt = L.git(racine, "merge-tree", "--write-tree", "--name-only", parents[0], parents[1])
    lignes = mt.stdout.split("\n")
    arbre = lignes[0].strip() if lignes else ""
    if mt.returncode not in (0, 1) or not re.fullmatch(r"[0-9a-f]{40,64}", arbre):
        raise L.Arret(REFUS, f"G1 : fusion automatique des parents de {fusion[:12]} impossible à refaire, rien ne "
                             f"s'installe")
    if mt.returncode == 1:   # la liste des chemins en conflit, puis une ligne vide et les messages
        conflits = []
        for x in lignes[1:]:
            if not x.strip():
                break
            conflits.append(x.strip())
        if not conflits or not all(x.startswith(NOTES_REECRITES_PAR_CHAQUE_VERSION) for x in conflits):
            raise L.Arret(REFUS, f"G1 : les parents de la fusion {fusion[:12]} sont en conflit hors des notes "
                                 f"({', '.join(conflits[:3]) or 'liste illisible'}) : arbre jamais éprouvé")
    ajoute = code_entre(racine, arbre, fusion)
    if ajoute:
        raise L.Arret(REFUS, f"G1 : FUSION TRUQUÉE — la fusion {fusion[:12]} sur main porte {len(ajoute)} fichier(s) "
                             f"qui comptent comme du code et que la fusion automatique de ses parents n'a pas "
                             f"({', '.join(ajoute[:3])}) : jamais éprouvé")


def verifier_la_base_relue(racine, texte, relue, officielle="origin/main"):
    """R-767 — la relecture de Cowork partait-elle d'un commit DÉJÀ sur main ? Lève Arret(1) sinon.

    ① RÔLE — Rendre vérifiable par programme que la pointe relue a été relue DEPUIS main : la différence relue
      (« git diff <base relue>..<pointe relue> ») contient alors tout ce que la version ajoute à main, code des
      versions amont compris.
    ② CONTEXTE D'APPEL — `juger_le_relu`, après la pointe relue, avant les gardes G1 et G2.
    ③ ENTRÉE — `racine` : le clone privé (fetch fait) · `texte` : le RELU lu à la pointe de la branche · `relue` : la
      pointe relue (40 caractères) · `officielle` : la référence de main (« origin/main »).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; lève Arret(REFUS) dans chacun des cas de ⑥.
      [rend: rien]
    ⑥ TRAITEMENT — Les lignes « base relue : <sha de 40 caractères> » du RELU (ETAT_DES_TRAVAUX.MOTIF_BASE_RELUE, le
      seul motif) : aucune → refus ; plusieurs valeurs différentes → refus ; inconnue du clone → refus ; pas
      ancêtre de `officielle` AU MOMENT D'INSTALLER → refus « version amont non installée ou relecture partielle » ;
      pas ancêtre de la pointe relue → refus (la différence relue ne serait pas celle de la version).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC du 09-12-2026 à 19h06, ses mots : « Oui si l'expert le recommande, et que tu
      inscrives cette règle au bon endroit en autoportant », sur la proposition du superviseur n°4 : le défaut D-A
      (une version 2 empilée sur une version 1 refusée, relue depuis la version 1, faisait entrer sur main le code
      de la version 1 jamais relu) n'était fermé que par une consigne, rien ne garantissait que Cowork relise depuis
      main ; son RELU du 09-12-2026 à 15h54 citait « git diff b8d7e0d6..pointe ». Une base relue qui est un ancêtre
      de main et de la pointe relue prouve, par l'histoire, que la différence relue couvre tout ce que la version
      ajoute à main. Cas F18 à F21 de tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py.
    ⑨ CE QUI CLOCHE — La ligne est DÉCLARÉE par Cowork : le programme vérifie qu'elle est cohérente avec l'histoire,
      pas que Cowork a vraiment lu cette différence (filet, comme l'auteur « cowork » du commit). Une base plus
      ancienne que nécessaire passe (la différence relue est alors plus large, jamais plus étroite).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    bases = sorted(set(E.MOTIF_BASE_RELUE.findall(texte)))
    if not bases:
        raise L.Arret(REFUS, "R-767 : le RELU ne porte pas de ligne « base relue : <sha de 40 caractères> » — la "
                             "relecture ne dit pas depuis quel commit elle a lu")
    if len(bases) > 1:
        raise L.Arret(REFUS, f"R-767 : le RELU porte {len(bases)} bases relues différentes : {', '.join(b[:12] for b in bases)}")
    base = bases[0]
    if L.git(racine, "cat-file", "-e", base + "^{commit}").returncode != 0:
        raise L.Arret(REFUS, f"R-767 : base relue {base[:12]} inconnue du clone")
    if L.git(racine, "merge-base", "--is-ancestor", base, officielle).returncode != 0:
        raise L.Arret(REFUS, f"R-767 : base relue {base[:12]} absente de {officielle} — version amont non installée "
                             f"ou relecture partielle : relire depuis « git merge-base origin/main origin/<branche> »")
    if L.git(racine, "merge-base", "--is-ancestor", base, relue).returncode != 0:
        raise L.Arret(REFUS, f"R-767 : base relue {base[:12]} hors de l'histoire de la pointe relue {relue[:12]}")


def verifier_la_base_eprouvee(racine, relue, officielle="origin/main"):
    """VERIFIER_LA_BASE_EPROUVEE — gardes G1 et G2 : tout ce que main a reçu depuis la pointe relue a-t-il été éprouvé
    avec elle ? Lève Arret(1). C'est le verrou de l'installeur du RÉPARTITEUR DE TRAVAUX (répartir sur GitHub, sur
    Cowork et sur le Chat ; nom choisi par Jean-Luc le 09-12-2026 à 16h19) : sa description d'ensemble est en tête de
    `empiler_les_versions`, dans programmes/PILOTER_UN_PLANNING.py.

    ① RÔLE — Garantir qu'une installation ne fait entrer sur main AUCUN code que personne n'a éprouvé AVEC le code
      relu. Sans ces gardes, la file d'intégration (version 1 = main + lot A ; version 2 = version 1 + lot B ; …)
      laisserait INSTALLER fusionner une version 2 bâtie sur une version 1 réparée après coup, ou par-dessus un code
      poussé directement sur main : le résultat sur main ne serait alors celui d'aucune épreuve.
    ② CONTEXTE D'APPEL — `juger_le_relu`, en dernier, quand la pointe relue est connue et jugée.
    ③ ENTRÉE — `racine` : le clone privé (fetch fait) · `relue` : la pointe relue (40 caractères) · `officielle` :
      la référence de main (« origin/main » ; un autre nom pour l'étalonnage sur une installation passée).
    ④ CONDITIONS D'ENTRÉE — `relue` et `officielle` connus du clone.
    ⑤ SORTIE — Rien ; lève Arret(REFUS) au premier commit qui ne passe pas.
      [rend: rien]
    ⑥ TRAITEMENT — Les commits de « relue..officielle » sur la LIGNE PRINCIPALE de main (« git rev-list
      --first-parent --parents ») : ① G1, pour chaque FUSION : chacun de ses parents autres que le premier (la
      branche installée) est un ancêtre de la pointe relue ; sinon, ce qu'il apporte au-delà de leur base commune ne
      touche aucun code (`code_entre` : seulement des notes — dont celles que LIVRER et Cowork écrivent sur la
      version 1 APRÈS que la version 2 s'en est détachée — ou des fichiers déclarés écrits par les robots, et jamais
      un exécutable) ·
      ② G2, pour chaque commit ORDINAIRE : `code_entre` de son premier parent à lui est vide ; un commit sans parent
      est refusé.
      Liste ou différence illisible → refus (R-734 : un contrôle qui n'a pas pu tourner ne dit jamais « vert »).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 09-12-2026 à 16h12 (« je ne veux absolument aucun risque sur la qualité
      délivrable ») : la file d'intégration remplace A-448 (une seule version en attente) SEULEMENT avec ces gardes
      (avis du superviseur du même jour, G1 et G2). G1 : sabotage « version 1 réparée après coup » — la version 2,
      éprouvée sur l'ancienne version 1, doit être REFUSÉE et rebâtie. G2 : sabotage « commit de code direct sur main
      entre deux installations ». Étalonnage sur l'histoire réelle (R-732), après l'écart 3 du superviseur : 13 des
      17 installations du 21-11 au 09-12-2026 passent ; travail-r505-M1 (pointe relue 82e290d1) est refusée par G1, à
      raison : main avait reçu entre-temps la fusion manuelle bb7a5b52f (« Fusion de boucle-archives dans main », qui
      change programmes/BOUCLE_DE_CHECK.py), absente du code relu ; travail-r505-OUT1, travail-pilotage et
      travail-carte-2 sont refusées par G2, parce que le Chat avait écrit directement sur main sous
      etudes/IDEES_VIDEOS_INSTAGRAM/ (ni note, ni fichier de robot déclaré) : refus du bon côté, voulu.
    ⑨ CE QUI CLOCHE — G1 tolère « M^2 ancêtre de la pointe relue » OU « ce que M^2 apporte en plus n'est que notes ou
      fichiers de robots, sans exécutable » (jugé DE FOND par le superviseur le 09-12-2026) ; à la lettre, toute
      version 2 serait refusée dès que Cowork écrit son RELU sur la version 1. · La fusion « truquée » (un arbre qui
      porte un code absent de la fusion automatique de ses parents) est fermée par `verifier_l_arbre_de_la_fusion`
      (superviseur R-759 n°2 du 09-12-2026) ; une fusion à la main qui a résolu un vrai conflit de code est refusée
      même juste. · CONTRATS_DES_FICHIERS.ECRITS_SUR_MAIN_PAR_LES_ROBOTS est une
      déclaration : un nouveau circuit qui écrit ailleurs sur main fera refuser les installations jusqu'à ce qu'on l'y
      ajoute (refus du bon côté) ; le CONTENU d'un fichier de robot n'est pas jugé.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    liste = L.git(racine, "rev-list", "--first-parent", "--parents", f"{relue}..{officielle}")
    if liste.returncode != 0:
        raise L.Arret(REFUS, f"G1/G2 : commits de {relue[:12]}..{officielle} illisibles, rien ne s'installe")
    for ligne in liste.stdout.split("\n"):
        commits = ligne.split()
        if not commits:
            continue
        c, parents = commits[0], commits[1:]
        if len(parents) >= 2:   # G1 : une fusion sur main depuis la pointe relue
            verifier_l_arbre_de_la_fusion(racine, c, parents)   # G1-arbre : pas de fusion truquée
            for p in parents[1:]:
                if L.git(racine, "merge-base", "--is-ancestor", p, relue).returncode == 0:
                    continue
                base = L.git(racine, "merge-base", p, relue)
                if base.returncode != 0:
                    raise L.Arret(REFUS, f"G1 : la fusion {c[:12]} sur main apporte {p[:12]}, sans base commune avec "
                                         f"la pointe relue {relue[:12]} : code jamais éprouvé avec elle")
                apporte = code_entre(racine, base.stdout.strip(), p)
                if apporte:
                    raise L.Arret(REFUS, f"G1 : la fusion {c[:12]} sur main apporte {p[:12]}, qui n'est pas dans la "
                                         f"pointe relue {relue[:12]} et change {len(apporte)} fichier(s) qui comptent comme du code "
                                         f"({', '.join(apporte[:3])}) : version bâtie sur une version amont réparée "
                                         f"après coup, ou code installé sans elle — à rebâtir et rééprouver")
            continue
        if not parents:
            raise L.Arret(REFUS, f"G2 : commit sans parent {c[:12]} sur main depuis la pointe relue")
        direct = code_entre(racine, parents[0], c)
        if direct:
            raise L.Arret(REFUS, f"G2 : le commit {c[:12]} poussé directement sur main depuis la pointe relue "
                                 f"{relue[:12]} change {len(direct)} fichier(s) qui comptent comme du code — ni note, ni fichier "
                                 f"déclaré d'un robot (CONTRATS_DES_FICHIERS.ECRITS_SUR_MAIN_PAR_LES_ROBOTS), ou "
                                 f"exécutable — ({', '.join(direct[:3])}) : jamais éprouvé avec elle")


def code_change_par(racine, relue):
    """Rend les chemins de code changés par la version depuis sa base avec origin/main (preuve de « aucune », N-3).

    ① RÔLE — Ne croire « aucune » épreuve longue que pour un travail qui ne change aucun code, exécutables des
      dossiers de notes compris (D-B du 09-12-2026).
    ② CONTEXTE D'APPEL — `prouver_les_epreuves`, quand la note relue déclare « aucune ».
    ③ ENTRÉE — `racine` (fetch fait) · `relue` : la pointe relue.
    ④ CONDITIONS D'ENTRÉE — origin/main connue.
    ⑤ SORTIE — UNE valeur : la liste des chemins (vide : aucun code changé).
      [rend: 1]
    ⑥ TRAITEMENT — « git merge-base origin/main <relue> », puis `code_entre(base, relue, ecrits_sur_main=False)`.
      Base introuvable → Arret(REFUS).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — LIVRER.code_change_par s'appuie sur LIVRER.changes_hors_permis, qui tolère echanges/outil.py ;
      INSTALLER, qui décide, prend la propriété plus stricte.
    ⑨ CE QUI CLOCHE — LIVRER.code_change_par (LIVRER.py, appelée par LIVRER pour décider s'il dépose une demande)
      reste l'ancienne propriété : un travail « aucune » qui n'ajoute que echanges/outil.py passe LIVRER sans
      épreuve, puis INSTALLER le refuse (à reporter dans LIVRER : BACKLOG).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    base = L.git(racine, "merge-base", "origin/main", relue)
    if base.returncode != 0:
        raise L.Arret(REFUS, f"base commune de {relue[:12]} et origin/main introuvable")
    return code_entre(racine, base.stdout.strip(), relue, ecrits_sur_main=False)


def meme_code(racine, jouee, relue):
    """Rend vrai si la pointe jouée par GitHub porte le même code que la pointe relue par Cowork.

    ① RÔLE — Relier la preuve des épreuves au code relu.
    ② CONTEXTE D'APPEL — `prouver_les_epreuves`.
    ③ ENTRÉE — `racine` · `jouee` : la pointe lue dans RESULTAT.json · `relue` : la pointe relue (40 caractères).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — Égalité exacte ; ou bien `jouee` est un ancêtre de `relue` et seuls echanges/, archives/ et le
      registre ont changé entre les deux, sans aucun exécutable (`code_entre`, ecrits_sur_main faux ; D-B du
      09-12-2026 : echanges/outil.py ajouté après la pointe jouée la rendait « même code »).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du 20-11-2026 au soir : « la POINTE JOUÉE est égale à la pointe relue par Cowork ». LIVRER
      joue la pointe T, puis pousse la note et le registre (pointe T+1) que Cowork relit : l'égalité stricte refuserait
      chaque installation où Cowork nomme la pointe qu'il a lue. L'égalité est donc prise AU CODE PRÈS, avec la même
      propriété que `juger_le_relu` applique entre la pointe relue et la pointe installée (choix du sous-agent, à
      valider par Jean-Luc ; le sabotage « égalité retirée » le fait mordre).
    ⑨ CE QUI CLOCHE — Une pointe jouée inconnue du clone (non récupérée) rend faux.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not re.fullmatch(r"[0-9a-f]{40}", jouee or ""):
        return False
    if jouee == relue:
        return True
    if L.git(racine, "merge-base", "--is-ancestor", jouee, relue).returncode != 0:
        return False
    return not code_entre(racine, jouee, relue, ecrits_sur_main=False)


def prouver_les_epreuves(racine, relue):
    """Étape ② : les épreuves longues déclarées à la pointe relue ont-elles été jouées par GitHub sur ce code, et
    rendent-elles 0 ? Rend la liste des (code, passage) prouvés, ou lève Arret(1).

    ① RÔLE — N'installer que ce que GitHub a éprouvé, lu à la source (RESULTAT.json), jamais dans la note du Chat.
    ② CONTEXTE D'APPEL — `main`, après `juger_le_relu`.
    ③ ENTRÉE — `racine` : le clone privé (fetch fait : les branches origin/epreuves-longues/… sont lues) · `relue`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des (code, numéro de passage) ; vide si la note relue déclare « aucune » ET que
      le travail ne change aucun code qui s'exécute (`LIVRER.code_change_par`, N-3) ; sinon refus.
      [rend: 1]
    ⑥ TRAITEMENT — La note et la table à la pointe relue donnent les codes (`LIVRER.codes_a_jouer`, R-708, avec la
      forme des codes de tranche et le dépliage des familles lus dans le fabricant de `racine` — lot TRANCHES 02-12-2026 :
      « BancT0 » est un code ; lot TRANCHES-GÉNÉRIQUES 09-12-2026 : une famille nommée seule exige ses N tranches, une
      famille incomplète est refusée ; section absente, vide ou nom sans code → refus). Pour chaque code : chaque branche
      origin/epreuves-longues/<passage>/<CODE> ; son RESULTAT.json (lus par `RESULTATS_DES_EPREUVES_LONGUES.resultats_d_une_
      epreuve`, la lecture unique depuis le 10-12-2026) ; on garde ceux dont « pointe_jouee » porte le même
      code que la pointe relue (`meme_code`) ; le passage le plus récent (numéro le plus grand) fait foi ; son
      « code_de_sortie » doit valoir 0 (sabotage M6 du relecteur), ou 1 quand `code_1_tolere` le prouve (décision de
      Jean-Luc du 07-12-2026). Aucun résultat retenu → refus (M1 : une épreuve absente n'est jamais verte).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du 20-11-2026 au soir, point A : « La note écrite par le Chat ne fait JAMAIS foi ».
    ⑨ CE QUI CLOCHE — La LISTE des épreuves vient de la note à la pointe relue (relue par Cowork) ; seuls les
      RÉSULTATS viennent de GitHub. Un passage plus ancien vert ne rattrape pas un plus récent rouge.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    note = L.git(racine, "show", f"{relue}:{L.NOTE}")
    table = L.git(racine, "show", f"{relue}:{L.TABLE}")
    if note.returncode != 0 or table.returncode != 0:
        raise L.Arret(REFUS, f"note ou table des épreuves illisible à la pointe relue {relue[:12]}")
    table_lue = json.loads(table.stdout).get("epreuves_longues", {})
    codes, sans, etat = L.codes_a_jouer(note.stdout, table_lue, L.constantes_du_fabricant(racine))
    # A-1485 (décision de Jean-Luc du 16-12-2026 à 20h09) : le code d'une TRANCHE (« PlaceboT2 ») lit l'entrée de SA
    # famille (« Placebo ») dans la table, pour que la tolérance déclarée par la famille vaille pour ses tranches.
    table_lue = dict(entrees_des_tranches(table_lue, L.constantes_du_fabricant(racine)), **table_lue)
    if etat in ("absente", "vide") or sans:
        raise L.Arret(REFUS, f"la note relue ne dit pas quoi jouer (section {etat}, sans code : {', '.join(sans) or '—'})")
    change = code_change_par(racine, relue) if etat == "aucune" else []
    if change:
        raise L.Arret(REFUS, "la note relue déclare « aucune » épreuve longue, mais ce travail change du code qui "
                             "s'exécute : " + ", ".join(change[:5]) + " (N-3)")
    prouves = []
    for code in codes:
        # la lecture vit dans RESULTATS_DES_EPREUVES_LONGUES (R-708) ; `L.git` est lu à l'appel, comme avant
        retenus = [(passage, res) for passage, res in RL.resultats_d_une_epreuve(racine, code, L.git)
                   if isinstance(res, dict) and meme_code(racine, res.get("pointe_jouee", ""), relue)]
        if not retenus:
            raise L.Arret(REFUS, f"aucune preuve GitHub pour {code} sur le code relu {relue[:12]} "
                                 f"(RESULTAT.json absent, ou d'une autre pointe)")
        passage, res = max(retenus, key=lambda x: x[0])
        if res.get("code_de_sortie") != 0 and not code_1_tolere(racine, table_lue.get(code), code, passage, res):
            raise L.Arret(REFUS, f"{code} : code {res.get('code_de_sortie')} au passage {passage} (RESULTAT.json)")
        prouves.append((code, passage))
    return prouves


CLE_DE_LA_TOLERANCE = "code_1_tolere_si_la_sortie_porte"   # clé d'une entrée de tests/LANCEMENT_DES_EPREUVES.json
CLE_DU_PREFIXE = "code_1_tolere_ligne_jugee"   # le début de la ligne jugée ; seule la DERNIÈRE qui commence ainsi compte
# A-1485 (16-12-2026) : un motif FACULTATIF ; si l'entrée le déclare, UNE SEULE ligne de la sortie qui y correspond
# (n'importe où) fait refuser la tolérance — pour le placebo, toute ligne « ROUGE » ou « IMPOSSIBLE ».
CLE_DU_REFUS = "code_1_refuse_si_une_ligne_porte"
# A-1485 borné (16-12-2026, superviseur R-759 tour 7, réserve de périmètre) : la liste FACULTATIVE des cas hors bande
# déjà examinés par les experts ; si l'entrée la déclare, chaque cas signalé hors bande dans la sortie doit y figurer
# avec le même sens et le même seuil (et sous le plafond, s'il est déclaré) — tout autre cas revient aux experts.
CLE_DES_CAS_EXAMINES = "code_1_tolere_cas_examines_par_les_experts"
# PB-24 (RELU Cowork 200d78877, 17-12-2026) : le nombre de stratégies mesurées avec lequel les experts ont examiné les cas
# (1 000) ; OBLIGATOIRE dès que l'entrée déclare CLE_DES_CAS_EXAMINES — une ligne HORS BANDE d'un autre n est refusée.
CLE_DU_N_EXAMINE = "code_1_tolere_n_examine_par_les_experts"


def entrees_des_tranches(table, fabricant):
    """Rend, pour chaque code de TRANCHE d'une famille de la table, l'entrée de sa famille.

    ① RÔLE — Faire valoir pour « PlaceboT0 » … « PlaceboT9 » ce que déclare l'entrée « Placebo » de
      tests/LANCEMENT_DES_EPREUVES.json, en particulier la tolérance du code 1 (A-1485).
    ② CONTEXTE D'APPEL — `prouver_les_epreuves`, avant de juger les codes de sortie ; l'épreuve d'INSTALLER (TP1 à TP3).
    ③ ENTRÉE — `table` : les entrées des épreuves longues (code → dict) · `fabricant` : le dict de
      `LIVRER.constantes_du_fabricant` (sa clé « forme_de_tranche », par exemple « %sT%d »), ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un dict code de tranche → entrée de la famille ; vide si le fabricant n'a pas de forme de
      tranche. Exemple : {"Placebo": {…, "tranches": 10}} avec « %sT%d » → {"PlaceboT0": {…}, …, "PlaceboT9": {…}}.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque entrée dict dont « tranches » est un entier ≥ 1 : forme % (famille, k), k de 0 à n − 1.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Avant le 16-12-2026, `table_lue.get("PlaceboT2")` rendait None : aucune tolérance ne pouvait valoir
      pour une tranche. La forme des codes de tranche est lue au fabricant, jamais réécrite ici (R-708 : « deux
      implémentations d'une même chose divergent toujours »), comme le fait `LIVRER.codes_a_jouer`.
    ⑨ CE QUI CLOCHE — L'appel dans `prouver_les_epreuves` n'est pas éprouvé par un monde complet (seule la fonction
      l'est, TP1) ; une entrée réelle de même nom qu'une tranche garde la priorité (l'appelant la remet par-dessus).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    forme = (fabricant or {}).get("forme_de_tranche")
    if not forme:
        return {}
    rendu = {}
    for famille, e in table.items():
        n = e.get("tranches") if isinstance(e, dict) else None
        if type(n) is int and n >= 1:
            for k in range(n):
                rendu[forme % (famille, k)] = e
    return rendu


def code_1_tolere(racine, entree, code, passage, res):
    """Une épreuve rendant le code 1 est-elle quand même PROUVÉE, parce que SA PROPRE SORTIE dit qu'elle n'a rien refusé ?

    ① RÔLE — Décision de Jean-Luc du 07-12-2026 à 18h52 (« 2 ») : le prouveur des lignes de la grille rend 1 tant
      qu'une ligne reste NON ÉPROUVÉE (A-1348), même quand il n'en REFUSE aucune ; ce 1 normal bloquait toute
      installation. Retirer l'épreuve de la liste a été refusé (affaiblir une vérification) : la règle s'écrit ici.
    ② CONTEXTE D'APPEL — `prouver_les_epreuves`, seulement quand le code de sortie n'est pas 0.
    ③ ENTRÉE — `racine` · `entree` : l'entrée de la table À LA POINTE RELUE (dict ou None) · `code` · `passage` ·
      `res` : le RESULTAT.json lu.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai seulement si (a) le code de sortie vaut EXACTEMENT 1, (b) l'entrée déclare
      CLE_DE_LA_TOLERANCE (un motif) et CLE_DU_PREFIXE (le début de la ligne jugée), (c) dans la SORTIE.txt du MÊME
      passage, lue à la source, la DERNIÈRE ligne NON VIDE commence par ce préfixe et correspond au motif (G-11 : un
      BILAN recopié plus haut ne compte pas ; superviseur du 09-12-2026 : une trace imprimée après le BILAN refuse) ; faux dans tout autre cas (code 2, 3, 4…, aucune clé, motif invalide, sortie illisible).
      [rend: 1]
    ⑥ TRAITEMENT — Lit origin/epreuves-longues/<passage>/<code>:rapports/epreuves_longues/<passage>/<code>/SORTIE.txt ;
      le texte est jugé par `sortie_toleree` (16-12-2026, A-1485 : séparée pour être éprouvée sur de vraies sorties ;
      elle juge la dernière ligne non vide par le motif et le préfixe, et refuse si l'entrée déclare CLE_DU_REFUS et
      qu'une ligne y correspond).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une PROPRIÉTÉ déclarée par l'épreuve elle-même dans la table relue, jamais le nom d'une épreuve
      écrit ici : renommer l'épreuve ne change pas la règle. La note du Chat ne fait toujours pas foi : le motif vient
      de la table à la pointe relue, la sortie vient de GitHub.
    ⑨ CE QUI CLOCHE — Le motif est déclaré par celui qui écrit la table : un motif trop large tolère trop. La table est
      relue par Cowork comme tout le reste.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if type(res.get("code_de_sortie")) is not int or res.get("code_de_sortie") != 1 or not isinstance(entree, dict):
        return False   # G-13 : « true » de JSON vaut 1 en Python, il ne doit pas passer pour un code 1
    lu = L.git(racine, "show", f"{BRANCHES_DES_RESULTATS}{passage}/{code}:{DOSSIER_DES_RESULTATS}/{passage}/{code}/SORTIE.txt")
    if lu.returncode != 0:
        return False
    return sortie_toleree(entree, lu.stdout)


def sortie_toleree(entree, texte):
    """Dit si la SORTIE d'une épreuve qui a rendu le code 1 prouve que ce code 1 n'est pas une panne.

    ① RÔLE — Le jugement du texte de `code_1_tolere`, séparé de la lecture git pour être éprouvé sur de vraies
      sorties (A-1485, 16-12-2026).
    ② CONTEXTE D'APPEL — `code_1_tolere`, une fois la SORTIE.txt lue ; l'épreuve d'INSTALLER (TP2, TP3).
    ③ ENTRÉE — `entree` : l'entrée de la table (dict) · `texte` : la sortie complète de l'épreuve.
    ④ CONDITIONS D'ENTRÉE — `entree` est un dict (vérifié par l'appelant).
    ⑤ SORTIE — UNE valeur : vrai seulement si l'entrée déclare CLE_DE_LA_TOLERANCE (motif valide) et CLE_DU_PREFIXE,
      que la DERNIÈRE ligne non vide commence par le préfixe et correspond au motif, et — si l'entrée déclare
      CLE_DU_REFUS — qu'AUCUNE ligne ne correspond à ce motif de refus (un motif de refus invalide refuse).
      [rend: 1]
    ⑥ TRAITEMENT — re.compile des motifs ; lignes non vides ; jugement ci-dessus. Exemple réel (PlaceboT2, passage
      GitHub 49846880691) : dernière ligne « VERDICT : HORS BANDE DE BRADLEY (1 cas signalé(s) : meme_jour_10) —
      conclusion aux experts, puis à Jean-Luc (A-1482) », aucune ligne « ROUGE » ni « IMPOSSIBLE » → vrai.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 07-12-2026 (A-1353) pour la ligne jugée ; A-1485 (décision de Jean-Luc du
      16-12-2026 à 20h09 : « Que ferais un expert? Il ferait cette exception? Si c'est le cas, fais-la ») pour le
      motif de refus : le placebo rend 1 quand un cas sort de la bande de Bradley — un SIGNAL pour les experts, pas une
      panne — mais aussi quand il est ROUGE (un sabotage ne mord pas : panne) ; la tolérance doit voir la différence
      même si la ligne finale était un jour trompeuse.
      BORNÉ AUX CAS EXAMINÉS (16-12-2026, superviseur R-759 tour 7 : « DE FOND pour le mécanisme, réserve de
      périmètre » — la tolérance acceptait aussi « HORS BANDE ↑ … rejet@0,05=0.4000 … AU-DESSUS », un contrôle 2 qui
      rejetterait à tort 40 %, alors que les experts n'ont examiné que QUATRE cas, et A-1482 ④ exige « conclusion aux
      experts puis à Jean-Luc ») : si l'entrée déclare CLE_DES_CAS_EXAMINES, `_cas_hors_bande_examines` doit rendre
      vrai — l'installeur n'accepte que les cas déjà jugés par les experts ; tout nouveau cas hors bande, ou un cas
      connu plus loin que le plafond observé, revient aux experts puis à Jean-Luc.
    ⑨ CE QUI CLOCHE — Le motif et la liste des cas examinés sont déclarés par celui qui écrit la table : un motif trop
      large tolère trop, et RETIRER la liste de la table retire la borne (la table est relue par Cowork ; l'épreuve
      TP1 exige que la vraie entrée « Placebo » la porte).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    import re
    motif = entree.get(CLE_DE_LA_TOLERANCE)
    if not isinstance(motif, str) or not motif:
        return False
    try:
        rx = re.compile(motif)
    except re.error:
        return False
    prefixe = entree.get(CLE_DU_PREFIXE)
    if not isinstance(prefixe, str) or not prefixe:
        return False
    non_vides = [ligne for ligne in texte.splitlines() if ligne.strip()]
    refus = entree.get(CLE_DU_REFUS)
    if refus is not None:
        try:
            rx_refus = re.compile(refus) if isinstance(refus, str) and refus else None
        except re.error:
            rx_refus = None
        if rx_refus is None or any(rx_refus.search(ligne) for ligne in non_vides):
            return False
    # G-11 et superviseur du 09-12-2026 : seule la DERNIÈRE ligne non vide de la sortie est jugée ; elle doit commencer
    # par le préfixe et correspondre au motif — une trace d'exception imprimée APRÈS un bon BILAN fait refuser.
    if not (bool(non_vides) and non_vides[-1].startswith(prefixe) and rx.search(non_vides[-1]) is not None):
        return False
    if CLE_DES_CAS_EXAMINES in entree:
        return _cas_hors_bande_examines(entree.get(CLE_DES_CAS_EXAMINES), non_vides, entree.get(CLE_DU_N_EXAMINE))
    return True


def _cas_hors_bande_examines(examines, non_vides, n_examine=None):
    """Dit si CHAQUE cas signalé hors bande dans une sortie du placebo figure parmi les cas examinés par les experts.

    ① RÔLE — Borner la tolérance d'A-1485 aux cas déjà jugés par les experts (superviseur R-759, tour 7, 16-12-2026).
    ② CONTEXTE D'APPEL — `sortie_toleree`, quand l'entrée déclare CLE_DES_CAS_EXAMINES ; l'épreuve d'INSTALLER (TP4).
    ③ ENTRÉE — `examines` : la liste lue à la table, des dicts {"cas", "sens" (« ↑ » ou « ↓ »), "seuil" (« 0,05 » ou
      « 0,005 », tel qu'écrit dans la sortie), "plafond" (nombre, OBLIGATOIRE pour « ↑ »), "plancher" (nombre,
      OBLIGATOIRE pour « ↓ », PB-22)} · `non_vides` : les lignes non vides de la sortie, la dernière étant le verdict ·
      `n_examine` : CLE_DU_N_EXAMINE lu à la table, le nombre de stratégies mesurées des cas examinés (entier ≥ 1,
      OBLIGATOIRE, PB-24 ; None ou autre → faux).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai seulement si ① la liste est bien formée (sinon faux, R-734) ; ② chaque ligne qui
      commence par « HORS BANDE » se lit « HORS BANDE <↑|↓><cas> … rejet@<seuil>=<taux> bande […] <DANS|AU-DESSUS|
      AU-DESSOUS> … » et porte au moins une part hors de sa bande ; ③ chaque part hors bande (AU-DESSUS → « ↑ »,
      AU-DESSOUS → « ↓ ») a une entrée de même cas, même sens, même seuil, et une part ≤ plafond (↑) ou ≥ plancher (↓),
      la part étant recalculée sur les comptes bruts (« brut x05=… x005=… ») ÷ n et devant concorder avec le taux
      affiché à 5e-5 près ; ②bis la ligne porte « n=<n_examine> », « INCONNU=0 » et « INCONNU@0,005=0 » (PB-24 : les
      experts n'ont examiné que ces lignes-là) ;
      ④ la flèche de la ligne est « ↑ » si et seulement si une part est AU-DESSUS ; ⑤ les cas nommés au verdict
      (« (N cas signalé(s) : a, b) ») sont EXACTEMENT les cas des lignes HORS BANDE, au nombre de N. Faux sinon.
      [rend: 1]
    ⑥ TRAITEMENT — Expressions régulières sur les lignes. Exemples réels (passage GitHub 49846880691) : PlaceboT8,
      « HORS BANDE ↑concentre_200_meme_jour_1 … rejet@0,05=0.0570 … DANS … | rejet@0,005=0.0090 bande [0.0025 ;
      0.0075] AU-DESSUS … » avec l'entrée {"cas": "concentre_200_meme_jour_1", "sens": "↑", "seuil": "0,005",
      "plafond": 0.009} → vrai ; la sonde du superviseur « rejet@0,05=0.4000 … AU-DESSUS » → faux (seuil 0,05 non
      examiné) ; PlaceboT2, « HORS BANDE ↓meme_jour_10 … rejet@0,005=0.0020 … AU-DESSOUS … n=1000 · INCONNU=0 ·
      INCONNU@0,005=0 · brut x05=55 x005=2 » avec {"plancher": 0.002} et n_examine=1000 → vrai ; la sonde A' de Cowork
      (INCONNU@0,005=1000, rejet@0,005=0.0000) → faux (INCONNU non nul, et sous le plancher).
    ⑦ UNITÉ — Taux : fraction de stratégies sans talent rejetées à tort (0,009 = 0,9 %).
    ⑧ POURQUOI — A-1482 ④ (décision de Jean-Luc du 16-12-2026 à 14h08) : un cas hors bande va aux experts PUIS à
      Jean-Luc ; A-1485 (décision de Jean-Luc du 16-12-2026 à 20h09) a toléré le code 1 parce que les experts avaient
      examiné les quatre cas hors bande du 16-12-2026 vers 16h00. Tolérer un cas qu'ils n'ont pas vu contournerait
      A-1482 ④. Le plafond du cas ↑ (0,009 au seuil 0,005, la valeur observée) : un taux supérieur n'a pas été jugé.
      Le plancher du sens ↓ (PB-22, délégation de Jean-Luc du 16-12-2026 à 07h22, rappelée le 17-12-2026 à 07h22 :
      option 2 du RELU 200d78877) : un contrôle trop prudent ne valide pas à tort, mais une part à 0 peut être une
      régression qui rend tout INCONNU ou ne rejette plus rien ; les experts n'ont jugé que 0,002, 0,001 et 0,001
      (« des comptes de 1 ou 2 : bruit de Monte-Carlo », PASSE2_ECONOMETRE) — plus bas n'a pas été jugé. Les valeurs
      vivent à la table, une fois (R-708 : « deux implémentations d'une même chose divergent toujours »).
    ⑨ CE QUI CLOCHE — ① Un même cas, même sens et même seuil, mais pour une autre stratégie de calcul (autre passage,
      autre tirage) passe sous le plafond : la liste dit QUELS cas ont été jugés, pas sur quel passage. ② Le cas
      n'est pas lié à sa tranche (PB-27) ; les contrôles du sens de la flèche et de la concordance des cas au verdict
      n'ont pas de sabotage (PB-26) — tous deux acceptés d'office par Cowork. ③ La forme des lignes est celle du placebo du 16-12-2026 : si le placebo change son
      affichage, une sortie saine sera refusée (refus sûr, R-734).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    import re
    if not isinstance(examines, list) or not examines:
        return False
    connus = {}
    for e in examines:
        if not isinstance(e, dict):
            return False
        cas, sens, seuil, plafond = e.get("cas"), e.get("sens"), e.get("seuil"), e.get("plafond")
        if not (isinstance(cas, str) and cas and sens in ("↑", "↓") and isinstance(seuil, str) and seuil):
            return False
        if plafond is not None and (type(plafond) not in (int, float) or not 0 <= plafond <= 1):
            return False
        plancher = e.get("plancher")
        if plancher is not None and (type(plancher) not in (int, float) or not 0 <= plancher <= 1):
            return False
        if sens == "↑" and plafond is None:
            return False                         # un cas ↑ sans plafond tolérerait n'importe quel taux
        if sens == "↓" and plancher is None:
            return False                         # PB-22 : un cas ↓ sans plancher tolérerait une part à 0
        connus[(cas, sens, seuil)] = (plafond, plancher)
    if type(n_examine) is not int or n_examine < 1:
        return False                             # PB-24 : sans le n examiné, rien ne dit que la ligne a été jugée
    rx_ligne = re.compile(r"^HORS BANDE ([↑↓])(\S+)\s")
    rx_part = re.compile(r"rejet@([0-9][0-9,]*)=([0-9]+(?:\.[0-9]+)?) bande \[[^\]]*\] (DANS|AU-DESSUS|AU-DESSOUS)\b")
    # PB-24 : la forme écrite par `_juger_un_cas` du placebo (« · n=1000 · INCONNU=0 · INCONNU@0,005=0 · brut x05=55
    # x005=2 ») ; « INCONNU=0 » est suivi de « · » (un INCONNU non nul ajoute son détail entre les deux)
    rx_comptes = re.compile(r" · n=(\d+) · INCONNU=(\d+)\b.* · INCONNU@0,005=(\d+) · brut x05=(\d+) x005=(\d+)\b")
    signales = []
    for ligne in non_vides[:-1]:
        if not ligne.startswith("HORS BANDE"):
            continue
        m = rx_ligne.match(ligne)
        if m is None:
            return False
        fleche, cas = m.group(1), m.group(2)
        c = rx_comptes.search(ligne)
        if c is None:
            return False                         # PB-24 : comptes illisibles → non jugé (R-734)
        n, inconnu, inconnu_005, x05, x005 = (int(v) for v in c.groups())
        if n != n_examine or inconnu != 0 or inconnu_005 != 0:
            return False                         # PB-24 : les experts n'ont examiné que n=1000 sans INCONNU
        bruts = {"0,05": x05, "0,005": x005}
        hors = [(seuil, float(taux), "↑" if pos == "AU-DESSUS" else "↓")
                for seuil, taux, pos in rx_part.findall(ligne) if pos != "DANS"]
        if not hors or (fleche == "↑") != any(s == "↑" for _, _, s in hors):
            return False
        for seuil, taux, sens in hors:
            if (cas, sens, seuil) not in connus or seuil not in bruts:
                return False                     # cas, sens ou seuil jamais examinés par les experts
            part = bruts[seuil] / n              # la part exacte, pas le taux arrondi à 4 décimales (PB-24)
            if abs(part - taux) > 5e-5:
                return False                     # taux affiché et comptes bruts en désaccord
            plafond, plancher = connus[(cas, sens, seuil)]
            if plafond is not None and part > plafond + 1e-12:
                return False
            if plancher is not None and part < plancher - 1e-12:
                return False                     # PB-22 : plus bas que la part examinée → aux experts
        signales.append(cas)
    m = re.search(r"\((\d+) cas signalé\(s\) : ([^()]+)\)", non_vides[-1])
    if m is None:
        return False
    au_verdict = [c.strip() for c in m.group(2).split(",")]
    return (bool(signales) and int(m.group(1)) == len(au_verdict) == len(signales)
            and sorted(au_verdict) == sorted(signales))


# Les états d'un passage qui tourne ou attend son tour, tels que l'API de GitHub les filtre (« status= » de
# /actions/runs) : interrogés un par un, pour qu'un passage ancien ne sorte jamais d'une fenêtre (superviseur R-759 du
# 09-12-2026 : « --limit 100 » sans filtre laissait échapper un bloquant plus vieux que les 100 derniers passages).
ETATS_VIVANTS = ("queued", "in_progress", "waiting", "pending", "requested")
PREFIXE_DES_FICHES = ".github/workflows/"   # le « path » d'un passage rendu par l'API, devant le nom du fichier
PREFIXE_DES_VERSIONS_EN_ATTENTE = "travail-"   # la seule forme de branche où un circuit à pointe figée est toléré


def classer_un_passage(depot, chemin, branche):
    """Dit si un passage vivant empêche l'installation ; rend (bloque, raison).

    ① RÔLE — Appliquer la décision de Jean-Luc du 09-12-2026 à 17h23 : seuls les circuits qui lisent ou poussent main
      empêchent une installation ; un circuit inconnu l'empêche aussi ; un passage sur main l'empêche toujours.
    ② CONTEXTE D'APPEL — `passages_en_cours`, une fois par passage vivant.
    ③ ENTRÉE — `depot` : C.DEPOT_DES_CIRCUITS_PUBLIC ou C.DEPOT_DES_CIRCUITS_PRIVE · `chemin` : le « path » du passage
      rendu par l'API (« .github/workflows/epreuves_longues.yml ») · `branche` : son « head_branch ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai si le passage bloque ; la raison.
      [rend: 2]
    ⑥ TRAITEMENT — Le FICHIER est ce qui suit PREFIXE_DES_FICHES (autre forme, par exemple un circuit « dynamic/… » de
      GitHub → inconnu). Entrée (depot, fichier) de C.CIRCUITS_ET_MAIN absente → (True, « circuit inconnu »). Entrée
      dont « bloque » n'est pas exactement False → (True, raison de la table). Entrée tolérée mais branche qui ne
      commence pas par PREFIXE_DES_VERSIONS_EN_ATTENTE (main comprise) → (True, « branche … »). Sinon (False, raison).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 09-12-2026 à 17h23, mot pour mot : « Alors c'est oui » — à la proposition du
      Chat : la règle A-818 (INSTALLER n'installe que si aucun passage GitHub ne tourne ni n'attend — décision du
      15-11-2026 à 15h42) ne bloque plus que pour le CIRCUIT DU SOIR et la CERTIFICATION, plus pour les passages
      d'épreuves. Raison : à 17h06, l'installation de travail-tranches-grille (DÉPLOYABLE) a été refusée « ARRÊT
      (code 3) — 3 passage(s) en cours » alors que ce n'étaient que des « Epreuves longues d'un tenant ». LA BRANCHE
      (superviseur R-759 du 09-12-2026, « RUSTINE, À REPRENDRE ») : une épreuve ou une série sur la version main encore
      en attente clone main à son départ (epreuves_longues.yml l.85, series_longues.yml l.158) et compare la pointe
      demandée à la pointe actuelle (l.111) et le code public au privé (l.142) : une installation pendant l'attente la
      fait tomber. Le relais accepte main (demande_de_serie.yml l.281, 290). Seule une version en attente « travail-… »
      est donc tolérée. PAR FICHIER et non par nom : le nom d'un passage peut porter un titre ajouté (« Epreuves
      longues d'un tenant places 8+3 », relevé le 09-12-2026), le fichier non. Un circuit inconnu bloque : un contrôle
      qui ne sait pas ne rend jamais « rien ne tourne » (R-734).
    ⑨ CE QUI CLOCHE — Le classement repose sur la table, vérifiée par l'épreuve K, pas sur la fiche lue au moment de
      l'installation. Une branche « travail-… » d'un circuit toléré est crue pointe figée : c'est la fiche qui l'exige
      (« pointe » obligatoire hors de main, epreuves_longues.yml l.105-106).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    fichier = chemin[len(PREFIXE_DES_FICHES):] if isinstance(chemin, str) and chemin.startswith(PREFIXE_DES_FICHES) else None
    entree = C.CIRCUITS_ET_MAIN.get((depot, fichier)) if fichier and "/" not in fichier else None
    if entree is None:
        return True, f"circuit inconnu de CONTRATS_DES_FICHIERS.CIRCUITS_ET_MAIN ({chemin}), bloquant par prudence (R-734)"
    if entree.get("bloque") is not False:
        return True, entree.get("raison", "")
    if not (isinstance(branche, str) and branche.startswith(PREFIXE_DES_VERSIONS_EN_ATTENTE)):
        return True, f"circuit à pointe figée, mais sur la branche « {branche} » : seule une version « travail-… » est tolérée"
    return False, entree.get("raison", "")


def passages_en_cours(racine):
    """Étape ③ (A-818, assouplie le 09-12-2026) : rend les passages vivants qui empêchent l'installation, et ceux qui
    ne l'empêchent pas, au public et au privé.

    ① RÔLE — Voir si un traitement qui lit ou pousse main tourne ou attend son tour, circuit du soir compris.
    ② CONTEXTE D'APPEL — `main`, juste avant la fusion.
    ③ ENTRÉE — `racine` : le clone privé (pour nommer le dépôt privé).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des « dépôt fichier@branche numéro état » qui bloquent ; celle des passages
      tolérés, au même format suivi de « (toléré) ».
      [rend: 2]
    ⑥ TRAITEMENT — Pour chaque dépôt et chaque état de ETATS_VIVANTS : « gh api repos/<d>/actions/runs?status=<état>
      &per_page=100 » ; plus de passages annoncés (« total_count ») que rendus → Arret (fenêtre dépassée, rien n'est
      cru) ; réponse sans « workflow_runs » en liste → Arret ; chaque passage classé par `classer_un_passage` (dépôt,
      « path », « head_branch »).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-818 : plus aucune heure interdite fixe, un regard juste avant chaque installation ; décision de
      Jean-Luc du 09-12-2026 à 17h23 (voir `classer_un_passage`). Filtrer par état : superviseur R-759 du 09-12-2026.
    ⑨ CE QUI CLOCHE — Dix appels à gh (cinq états, deux dépôts). Une réponse de gh illisible lève Arret
      (LIVRER.gh_json), que `main` rend en code 3.
    ⑩ EFFET — Lit GitHub.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    bloquants, toleres = [], []
    for role, depot in ((C.DEPOT_DES_CIRCUITS_PUBLIC, L.repo_public()), (C.DEPOT_DES_CIRCUITS_PRIVE, L.repo_prive(racine))):
        for etat in ETATS_VIVANTS:
            lu = L.gh_json("api", f"repos/{depot}/actions/runs?status={etat}&per_page=100")
            passages = lu.get("workflow_runs") if isinstance(lu, dict) else None
            if not isinstance(passages, list):
                raise L.Arret(REESSAYER, f"{depot} : passages « {etat} » illisibles")
            if not isinstance(lu.get("total_count"), int) or lu["total_count"] > len(passages):
                raise L.Arret(REESSAYER, f"{depot} : {lu.get('total_count')} passage(s) « {etat} » annoncé(s), "
                                         f"{len(passages)} lu(s) : fenêtre dépassée, rien n'est cru")
            for p in passages:
                p = p if isinstance(p, dict) else {}
                vu = f"{depot} {p.get('path')}@{p.get('head_branch')} {p.get('id')} {etat}"
                bloque, _ = classer_un_passage(role, p.get("path"), p.get("head_branch"))
                (bloquants if bloque else toleres).append(vu if bloque else vu + " (toléré)")
    return bloquants, toleres


def worktree_de_main(racine):
    """Rend le worktree de main (pris tel quel s'il existe, propre et à jour) et s'il a été créé ici.

    ① RÔLE — Un dépôt privé sur la branche NOMMÉE main, pour fusionner puis publier.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : le clone privé.
    ④ CONDITIONS D'ENTRÉE — fetch fait.
    ⑤ SORTIE — DEUX valeurs : le chemin, vrai s'il est jetable.
      [rend: 2]
    ⑥ TRAITEMENT — `LIVRER.worktree_nomme(racine, "main")`, avec le code REFUS au lieu de 3.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 ; main est souvent extraite dans la racine du Chat.
    ⑨ CE QUI CLOCHE — Le worktree pris tel quel est celui du Chat : la fusion y est faite.
    ⑩ EFFET — Peut créer un worktree.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    try:
        chemin, jetable = L.worktree_nomme(racine, "main")
    except L.Arret as e:
        raise L.Arret(REFUS, e.args[1])
    return chemin, jetable


# File d'intégration (09-12-2026) : les fichiers d'ÉCHANGE que chaque version en attente réécrit à son tour (note du
# producteur, relecture de Cowork, journal de la boucle). Une version 2 bâtie sur une version 1 porte SA note et SA
# relecture, la version 1 installée avant elle a laissé les siennes sur main : la fusion de la version 2 entre en
# conflit sur ces seuls fichiers (constaté sur le cas F1 de tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py :
# « CONFLICT (add/add): Merge conflict in echanges/RELU.md »). Ces fichiers ne s'exécutent pas, et leur version juste
# après l'installation est celle de la version installée : le conflit s'y résout en prenant la sienne, et nulle part
# ailleurs.
NOTES_REECRITES_PAR_CHAQUE_VERSION = ("echanges/",)


def conflits_de_notes_resolus(wt, branche):
    """Après une fusion en conflit, résout les conflits SI ET SEULEMENT SI tous portent sur des notes ; rend vrai alors.

    ① RÔLE — Qu'une version empilée de la file d'intégration s'installe malgré les notes réécrites par chaque version.
    ② CONTEXTE D'APPEL — `fusionner`, seulement quand « git merge --no-commit » a rendu un code non nul.
    ③ ENTRÉE — `wt` : le worktree de main, en fusion inachevée · `branche` : la version installée.
    ④ CONDITIONS D'ENTRÉE — Une fusion en cours dans `wt` (MERGE_HEAD).
    ⑤ SORTIE — UNE valeur : vrai si chaque chemin en conflit commence par un préfixe de
      NOTES_REECRITES_PAR_CHAQUE_VERSION et a été pris dans la version installée, puis ajouté ; faux sinon (aucun
      conflit lisible, un seul chemin hors des notes, ou une commande refusée) — `fusionner` abandonne alors la fusion.
      [rend: 1]
    ⑥ TRAITEMENT — « git diff --name-only --diff-filter=U -z » ; tous dans les notes → « git checkout --theirs » puis
      « git add » de chacun (un chemin supprimé du côté de la version : « git rm »).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sans cela, la file ne marche pas (F1) ; avec un périmètre plus large, un conflit de CODE serait
      tranché par un programme sans que personne n'éprouve le résultat : jamais.
    ⑨ CE QUI CLOCHE — La note de la version 1 sur main est remplacée par celle de la version 2 : elle reste dans
      l'histoire (le commit de fusion de la version 1), pas dans l'arbre.
    ⑩ EFFET — Écrit dans le worktree de main et son index.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    u = L.git(wt, "diff", "--name-only", "--diff-filter=U", "-z")
    chemins = [c for c in u.stdout.split("\0") if c] if u.returncode == 0 else []
    if not chemins or not all(c.startswith(NOTES_REECRITES_PAR_CHAQUE_VERSION) for c in chemins):
        return False
    for c in chemins:
        if L.git(wt, "cat-file", "-e", f"MERGE_HEAD:{c}").returncode == 0:
            pris = L.git(wt, "checkout", "--theirs", "--", c).returncode == 0 and \
                L.git(wt, "add", "--", c).returncode == 0
        else:
            pris = L.git(wt, "rm", "-q", "--", c).returncode == 0
        if not pris:
            return False
    L.dire(f"  conflit sur {len(chemins)} note(s) résolu par la version installée ({branche}) : " + ", ".join(chemins[:3]))
    return True


def fusionner(wt, branche, relue):
    """Étape ④ : fusion --no-ff de origin/<branche> dans main, registre noté dans le commit, poussée sans force.

    ① RÔLE — Installer, et rien d'autre.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `wt` : le worktree de main · `branche` · `relue` : la pointe relue.
    ④ CONDITIONS D'ENTRÉE — `wt` propre, à origin/main.
    ⑤ SORTIE — UNE valeur : le commit de fusion poussé.
      [rend: 1]
    ⑥ TRAITEMENT — « git merge --no-ff --no-commit origin/<branche> » ; conflit sur les seules notes → résolu par la
      version installée (`conflits_de_notes_resolus`, file d'intégration) ; tout autre conflit → « git merge --abort »
      et refus ;
      entrée « installation » au registre ; commit — si l'un des deux lève, « git merge --abort » puis l'exception
      remonte (N-5 : le worktree de main, souvent celui du Chat, ne reste pas en fusion inachevée) ;
      « git push origin HEAD:refs/heads/main » (une seule fois : main
      ne se rebase pas) ; refusée → main locale remise à son commit d'avant (« git reset --keep ») et refus. Un
      COMMIT refusé (crochet, signature) ne lève rien : « git merge --abort » d'abord, sinon « reset --keep » est
      refusé au milieu d'une fusion et le worktree de main reste en fusion inachevée (N-13 du RELU de Cowork sur
      e7b230083). Le code de l'abandon et du retour est lu : s'il échoue, le refus le DIT au lieu de « remise en
      l'état ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du 20-11-2026, étape ③. Pas de « pull --rebase » sur main : une fusion rebasée perdrait sa
      forme, et un tiers qui a poussé sur main doit faire refaire le regard A-818.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Commit et poussée sur main.
    ⑪ TERMINAISON — Rend la main, ou lève Arret.
      [sort: non]
    """
    avant = L.git(wt, "rev-parse", "HEAD").stdout.strip()
    debut = L.maintenant()
    m = L.git(wt, "merge", "--no-ff", "--no-commit", f"origin/{branche}")
    if m.returncode != 0 and not conflits_de_notes_resolus(wt, branche):
        L.git(wt, "merge", "--abort")
        raise L.Arret(REFUS, f"fusion de {branche} en conflit : " + (m.stdout + m.stderr).strip()[-200:])
    try:
        L.noter(wt, "installation", branche, "chat", relue, debut, L.maintenant(), "fusionnée dans main")
        L.git(wt, "add", "--", L.REGISTRE)
        c = L.git(wt, "commit", "-q", "-m", f"Installation de {branche} (pointe relue {relue[:12]}, DÉPLOYABLE par Cowork)")
    except BaseException:   # N-5 : un plantage entre la fusion et le commit ne laisse pas main en fusion inachevée
        L.git(wt, "merge", "--abort")
        raise
    if c.returncode != 0:   # N-13 : un commit refusé laisse la fusion en cours ; seul « merge --abort » la défait
        a = L.git(wt, "merge", "--abort")
        etat = "fusion abandonnée, main locale intacte" if a.returncode == 0 else \
            "ABANDON DE LA FUSION REFUSÉ, worktree de main en fusion inachevée : " + (a.stderr or a.stdout).strip()[:120]
        raise L.Arret(REFUS, f"commit de fusion refusé ({etat}) : " + (c.stderr or c.stdout).strip()[:200])
    p = L.git(wt, "push", "-q", "origin", "HEAD:refs/heads/main")
    if p.returncode != 0:
        k = L.git(wt, "reset", "-q", "--keep", avant)
        etat = "main locale remise en l'état" if k.returncode == 0 else \
            "MAIN LOCALE NON REMISE EN L'ÉTAT : " + (k.stderr or k.stdout).strip()[:120]
        raise L.Arret(REFUS, f"poussée de main refusée, {etat} : " + (p.stderr or p.stdout).strip()[:200])
    return L.git(wt, "rev-parse", "HEAD").stdout.strip()


def republier_apres_installation(racine):
    """Étape ⑤ : lance REPUBLIER, puis REPUBLIER --verifier sur main et un clone public neuf ; rend (code, raison).

    ① RÔLE — Ne rendre 0 que si le public porte le code de main après l'installation (décision de Jean-Luc du
      21-11-2026 à 13h27, réponse « 1 » à N-2).
    ② CONTEXTE D'APPEL — `main`, seulement après une fusion poussée (code INSTALLE).
    ③ ENTRÉE — `racine` : le clone privé.
    ④ CONDITIONS D'ENTRÉE — main poussée ; le worktree jetable de main déjà retiré.
    ⑤ SORTIE — DEUX valeurs : INSTALLE (0) ou PUBLIC_EN_RETARD (4) ; la raison d'un 4 (vide sur 0).
      [rend: 2]
    ⑥ TRAITEMENT — « python3 -B REPUBLIER.py » dans `racine` (publie si et seulement si le public diffère) ; code
      non nul → 4. Puis fetch, worktree NOMMÉ de main (`LIVRER.worktree_nomme`), clone public neuf
      (`LIVRER.cloner_le_public`), « REPUBLIER.py --verifier --fabricant-du-prive <main> <public> » : le fabricant
      DU WORKTREE DE MAIN (`LIVRER.fabricant_de`), celui qui a publié (N-21) ; code non nul → 4. Toute exception
      → 4 : main est déjà poussée, un 1 ou un 5 dirait le faux.
    ⑦ UNITÉ — Secondes (bornes : 7 200 pour publier, 3 600 pour vérifier).
    ⑧ POURQUOI — R-708 : REPUBLIER est le seul code qui publie et qui compare ; INSTALLER le lance, il ne le recopie
      pas. Le --verifier séparé prouve le résultat par la même propriété que le circuit du soir.
    ⑨ CE QUI CLOCHE — Le circuit du soir vérifie avec le fabricant PUBLIÉ ; ici, celui de main : les deux sont le même
      code après une publication prouvée.
    ⑩ EFFET — Peut pousser au public (par REPUBLIER) ; crée puis retire un worktree et un clone sous /tmp.
    ⑪ TERMINAISON — Rend la main ; chaque lancement est borné (LIVRER.lancer).
      [sort: non]
    """
    wt, jetable, public = None, False, None
    try:
        r = L.lancer([sys.executable, "-B", REPUBLIER], dossier=racine, borne=7200)
        for ligne in (r.stdout + r.stderr).strip().splitlines()[-8:]:
            L.dire("  REPUBLIER │ " + ligne)
        if r.returncode != 0:
            return PUBLIC_EN_RETARD, f"REPUBLIER a rendu {r.returncode}"
        if L.git(racine, "fetch", "-q", "origin").returncode != 0:
            return PUBLIC_EN_RETARD, "fetch du dépôt privé refusé avant la vérification"
        wt, jetable = L.worktree_nomme(racine, "main")
        public = L.cloner_le_public("main")
        v = L.lancer([sys.executable, "-B", REPUBLIER, "--verifier", "--fabricant-du-prive", wt, public],
                     dossier=racine, borne=3600)
        for ligne in (v.stdout + v.stderr).strip().splitlines()[-4:]:
            L.dire("  REPUBLIER --verifier │ " + ligne)
        if v.returncode != 0:
            return PUBLIC_EN_RETARD, f"REPUBLIER --verifier a rendu {v.returncode}"
        return INSTALLE, ""
    except L.Arret as e:
        return PUBLIC_EN_RETARD, f"vérification impossible : {e.args[1]}"
    except Exception as e:   # noqa: BLE001 — main est poussée : jamais 1 ni 5 ici
        return PUBLIC_EN_RETARD, f"{type(e).__name__} : {e}"
    finally:
        if wt and jetable:
            L.retirer_worktree(racine, wt)
        if public:
            shutil.rmtree(public, ignore_errors=True)


def main():
    """Enchaîne les étapes de l'installation ; sort avec son code.

    ① RÔLE — Voir l'en-tête.
    ② CONTEXTE D'APPEL — La ligne de commande.
    ③ ENTRÉE — sys.argv : la branche.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — Rien : sort (0, 1, 3, 4 ou 5).
      [rend: rien]
    ⑥ TRAITEMENT — Voir l'en-tête. Toute exception autre qu'un arrêt prévu sort en 5 (PLANTAGE), jamais en 1 : après
      la poussée de main, un 1 dirait « rien installé » à tort (défaut bloquant du relecteur du 20-11-2026).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Voir l'en-tête.
    ⑪ TERMINAISON — Sort du programme par sys.exit.
      [sort: oui]
    """
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or not re.match(r"^travail-[A-Za-z0-9._-]+$", args[0]):
        L.dire("usage : INSTALLER.py <branche travail-…>")
        sys.exit(REFUS)
    branche, racine = args[0], os.getcwd()
    wt, jetable, code = None, False, REFUS
    try:
        try:
            if L.git(racine, "fetch", "-q", "origin").returncode != 0:
                raise L.Arret(REFUS, "fetch du dépôt privé refusé")
            relue = juger_le_relu(racine, branche)
            L.dire(f"ÉTAPE 1 — RELU de Cowork : DÉPLOYABLE, pointe relue {relue[:12]}")
            prouves = prouver_les_epreuves(racine, relue)
            L.dire("ÉTAPE 2 — preuve GitHub : " + (" · ".join(f"{c} passage {n} code 0" for c, n in prouves)
                                                   or "aucune épreuve longue déclarée à la pointe relue"))
            try:
                occupes, toleres = passages_en_cours(racine)
            except L.Arret as e:
                raise L.Arret(REESSAYER, "passages illisibles, rien n'est installé : " + e.args[1])
            if occupes:
                raise L.Arret(REESSAYER, f"{len(occupes)} passage(s) en cours ou en attente (A-818) : "
                                         + " ; ".join(occupes[:3]))
            L.dire("ÉTAPE 3 — aucun passage qui lit ou pousse main en cours ni en attente (A-818, assouplie le "
                   "09-12-2026)" + ("" if not toleres else " ; tolérés : " + " ; ".join(toleres[:3])))
            wt, jetable = worktree_de_main(racine)
            fusion = fusionner(wt, branche, relue)
            code = INSTALLE
            L.dire(f"ÉTAPE 4 — main = {fusion[:12]}, poussée")
        except L.Arret as e:
            code = e.args[0]
            L.dire(f"ARRÊT (code {code}) — {e.args[1]}")
        except Exception as e:   # noqa: BLE001 — un plantage n'est jamais lu comme un refus
            code = PLANTAGE
            L.dire(f"PLANTAGE (code {PLANTAGE}) — {type(e).__name__} : {e}")
            L.dire(traceback.format_exc().rstrip())
        finally:
            if wt and jetable:
                L.retirer_worktree(racine, wt)
    except Exception as e:   # noqa: BLE001 — même règle pendant le rangement
        code = PLANTAGE
        L.dire(f"PLANTAGE (code {PLANTAGE}) pendant le rangement — {type(e).__name__} : {e}")
    raison = ""
    if code == INSTALLE:
        L.dire("ÉTAPE 5 — republication enchaînée (décision de Jean-Luc du 21-11-2026 à 13h27)")
        code, raison = republier_apres_installation(racine)
    L.dire({INSTALLE: "INSTALLÉ (code 0) — main installé, public à jour (REPUBLIER --verifier : égal)",
            PUBLIC_EN_RETARD: f"main installé, public EN RETARD : lancer REPUBLIER (code {PUBLIC_EN_RETARD}, {raison}) "
                              f"— commande exacte : cd {racine} && {L.commande_de_republication(racine)}",
            REFUS: "REFUSÉ (code 1) : rien n'est installé",
            REESSAYER: "RÉESSAYER (code 3) : rien n'est installé",
            PLANTAGE: "PLANTAGE (code 5) : ni verdict ni refus — relire origin/main ET « git status » du worktree de "
                      "main avant tout autre geste"}[code])
    sys.exit(code)


if __name__ == "__main__":
    main()
