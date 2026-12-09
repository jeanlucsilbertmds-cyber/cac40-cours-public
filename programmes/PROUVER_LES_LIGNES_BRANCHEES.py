#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PROUVER_LES_LIGNES_BRANCHEES — chaque ligne BRANCHÉE de la grille R-505 v2 se PROUVE par un sabotage qui mord.
Écrit le Jeu 03-12-2026 (Paris), lot M1FUS12. Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. La grille `donnees/GRILLE_R505_V2.csv` dit, pour chaque critère de la loi R-505 v2 (la règle qui dit si
l'on peut se fier à une stratégie), quelle fonction du code l'applique et quel cas d'épreuve le prouve ; l'état BRANCHÉ
ouvre la porte du juge (`CONTROLER_LA_GRILLE.motifs_de_refus_du_verdict`). Jusqu'au 03-12-2026, BRANCHÉ se vérifiait par
la FORME (la fonction existe, le fichier d'épreuve l'appelle quelque part) et par une empreinte que la faute affichait
elle-même : le superviseur R-759 de fusion11 a ouvert la porte en passant 48 lignes BRANCHÉ et en recopiant cette
empreinte (attaque A2), et a fait admettre un cas qui n'appelle rien parce qu'un cas VOISIN du même fichier appelait la
fonction (A1, A1bis). Son exigence 1, décidée par le Chat par délégation (A-1160) : « une ligne BRANCHÉE se PROUVE PAR
PROGRAMME, et non par une empreinte recopiable ». Ce programme fait cette preuve, et écrit un REÇU que la porte lit.

① RÔLE — Pour chaque ligne BRANCHÉE (ou celles que nomme --lignes) : sur une COPIE JETABLE du dépôt, ① lire chaque cas
  nommé dans la case épreuve (« FICHIER.py:CAS ») ; ② jouer ce cas SEUL avec les fonctions de la ligne seulement TRACÉES
  (il doit être VERT) ; ③ (lot M1FUS13) neutraliser CHAQUE fonction de la ligne atteinte au jeu tracé, SEULE, et rejouer
  le cas seul : la fonction « mord seule » si le cas sort rouge ET qu'elle est dans la trace. Le cas mord si une
  fonction au moins mord seule. Tous les cas mordent → PROUVÉE ; un cas ne mord pas → REFUSÉE ; un cas ne peut pas se
  jouer seul, ou une fonction ne se neutralise pas → NON_ÉPROUVÉE. (A-1230, 03-12-2026 : le seuil de carrefour du lot
  M1FUS13 est RETIRÉ ; le prouveur est une ALARME — la porte refuse ses REFUSÉES, il ne suffit jamais seul à ouvrir ;
  PROUVÉE dit « le cas dépend de la fonction », pas « la ligne est juste » : c'est la relecture de Cowork.) ④ Contrôler l'état du dépôt (`git status`, ou l'inventaire des fichiers hors
  d'un dépôt git) AVANT et APRÈS le passage : une différence rend le code 4 et aucun reçu n'est écrit. ⑤ Écrire le reçu
  (CONTRATS.RECU_DES_LIGNES_BRANCHEES, forme v2, lié LIGNE PAR LIGNE), et AFFICHER, sans rougir, les fonctions nommées
  que rien n'atteint et, pour chaque cas, celles qui mordent seules.
② CONTEXTE D'APPEL — Sur GitHub, par le circuit des épreuves longues existant (A-1120 : pas de nouveau circuit) : code
  CONTRATS.CODE_DU_PROUVEUR_AU_CIRCUIT de la table `epreuves_longues` (tests/LANCEMENT_DES_EPREUVES.json), commande
  figée `PROUVER_LES_LIGNES_BRANCHEES.py --racine {copie} --imprimer-le-recu` ; le reçu revient au dépôt privé DANS la
  sortie capturée (SORTIE.txt de la branche epreuves-longues/<passage>/<code>, rangée par
  tests/outils/rapatrier_les_epreuves_longues.py) ; `--extraire-le-recu <SORTIE.txt>` le réécrit à sa place.
  À la main sur un sous-ensemble : `--lignes E5-BAREME,E3-S6`. Par l'épreuve
  tests/EPREUVES_DU_PROUVEUR_DES_LIGNES_Jeu_03-12-2026.py, sur des dépôts fictifs.
③ ENTRÉE — `--racine D` (défaut : le dossier parent de programmes/) · `--grille F` (défaut CONTRATS.GRILLE_R505 sous la
  racine) · `--recu F` (défaut CONTRATS.RECU_DES_LIGNES_BRANCHEES sous la racine) · `--lignes A,B` (défaut : toutes les
  BRANCHÉES) · `--delai S` (secondes par jeu d'un cas, défaut 900) · `--paralleles K` (jeux menés en même temps,
  défaut 2) · `--imprimer-le-recu` (le reçu imprimé entre CONTRATS.MARQUES_DU_RECU_IMPRIME) · `--extraire-le-recu F`
  (seul : lire le reçu imprimé dans F, vérifier son sceau, l'écrire au chemin du reçu ; rien n'est éprouvé).
④ CONDITIONS D'ENTRÉE — La grille se lit et porte l'en-tête du contrat ; programmes/ et tests/ existent sous la racine.
  Sinon code 3 (R-734 : un contrôle qui n'a pas pu tourner ne rend pas 0).
⑤ SORTIE — Le reçu (un fichier JSON), et UN code de sortie : 0 = toutes les lignes éprouvées sont PROUVÉES ; 1 = au
  moins une REFUSÉE ou NON_ÉPROUVÉE ; 3 = le prouveur n'a pas pu tourner ; 4 = le dépôt a changé pendant le passage
  (aucun reçu écrit).
⑥ TRAITEMENT — Voir `prouver` (le tout), `neutraliser` (la réécriture), `jouer_un_cas` (un jeu), `etat_du_depot`.
⑦ UNITÉ — Des lignes de grille, des cas ; secondes pour les délais.
⑧ POURQUOI — LA MÉTHODE DE NEUTRALISATION : réécrire le TEXTE de la fonction dans la COPIE de son programme (arbre
  syntaxique, puis lignes), et non la remplacer à l'exécution. Raisons : ① un remplacement à l'exécution ne voit ni
  `from M import f` fait avant lui, ni une table qui garde la fonction, ni les PROCESSUS NEUFS que lancent certaines
  épreuves (la répétition juge dans un processus neuf) ; le texte réécrit, lui, est celui que tout processus charge ;
  ② LEVER une exception plutôt que rendre un faux résultat : une valeur fausse « du bon type » demande de deviner le type
  et peut tomber juste par hasard (un booléen faux qui est aussi la bonne réponse) ; une exception ne passe jamais pour
  une réponse, et son nom (CONTRATS.EXCEPTION_DU_PROUVEUR) la rend reconnaissable ; ③ la fonction neutralisée ÉCRIT sa
  référence dans une trace (CONTRATS.VARIABLE_DE_LA_TRACE), héritée par les processus neufs : « rouge POUR CETTE RAISON »
  se lit dans la trace — le cas a rougi ET il a atteint une fonction neutralisée — et non dans un message, qu'une épreuve
  peut avaler ou reformuler. Le jeu VERT de référence se fait sur une copie où les mêmes fonctions sont seulement
  TRACÉES (même réécriture, sans lever) : seule différence entre les deux jeux, la levée.
  UNE FONCTION À LA FOIS (lot M1FUS13, N9 du superviseur R-759 de fusion12) : neutralisées ENSEMBLE, la première
  fonction atteinte levait et cachait les autres ; le reçu ne disait pas laquelle portait le rouge, et un cas qui ne
  rougissait que par la fonction commune à tout le verdict (grille_de_validation) « prouvait » n'importe quelle ligne
  qui la nommait — VERDICT-2, ligne fausse, par L0, le cas de référence (attaque A4). Une seule à la fois dit laquelle
  mord : le reçu le donne à Cowork, qui juge si cette fonction porte la phrase de la loi (une règle sur les NOMS de la
  grille, le seuil de carrefour, a été essayée puis retirée : A-1229, A-1230).
  UN CAS SEUL : chaque fichier d'épreuve déclare CONTRATS.OPTION_D_UN_CAS (« --un-cas CAS RACINE ») ; un fichier qui ne
  le déclare pas n'est jamais lancé (il jouerait tout, ou autre chose) : ses lignes sont NON_ÉPROUVÉES. C'est une
  PROPRIÉTÉ du fichier, lue dans son arbre syntaxique, jamais une liste de fichiers : renommer un fichier ne change rien.
  LE DÉPÔT AVANT ET APRÈS (superviseur R-759 de fusion12, §4 et E4) : la copie LIE les fichiers hors de programmes/ et
  tests/ ; une épreuve qui écrirait dans un fichier lié écrirait dans le dépôt, et le pas du circuit pousserait cette
  écriture avec le reçu.
⑨ CE QUI CLOCHE — (1) Le prouveur prouve qu'un cas DÉPEND d'une fonction de sa ligne, pas que la fonction applique
  EXACTEMENT la phrase de la loi, ni que le cas en est la bonne preuve. L'attaque A2 (toutes les lignes sur une
  fonction) et l'attaque A4 (VERDICT-2 « prouvée » par L0, le cas de référence) passent PROUVÉES (LIMITES affichées
  par l'épreuve, P3 et P9). Ce qui les retient est hors de ce programme : la relecture du sens par Cowork, obligatoire
  avant toute installation (A-1230) ; les verrous ① et ② (CONTRATS.VERROUS_DE_LA_PORTE) restent ÉTEINTS.
  (2) L'empreinte d'une fonction couvre le texte de SA définition, pas celui des fonctions qu'elle appelle.
  (3) Le reçu est scellé, pas signé : un programme qui recalculerait le sceau le contrefait. (4) Une fonction définie
  sur la ligne de son `def` (« def f(): return 1 ») ne se neutralise pas : NON_ÉPROUVÉE (sens prudent). (5) Le contrôle
  du dépôt par `git status` ne voit pas un fichier ignoré par .gitignore ; hors d'un dépôt git, l'inventaire compare
  taille et date de chaque fichier, pas leurs octets. (6) Une préparation commune hors du cas (au niveau du module) qui
  appelle la fonction fait sortir le jeu sous sabotage avec un code autre que 1 : la fonction ne mord pas seule (sens
  prudent). (7) Le rouge sous sabotage est celui de l'EXCEPTION levée (les fichiers d'épreuve rendent toute exception en
  rouge) : « mord seule » veut dire « le cas APPELLE cette fonction et ne rattrape pas sa panne », pas « le cas vérifie
  son résultat » ; un mutant permissif (corps remplacé par une valeur de complaisance) le dirait, il n'est pas joué ici.
⑩ EFFET — Écrit le reçu ; crée et efface des copies jetables (programmes/ et tests/ copiés, le reste lié) ; lance des
  processus ; lance `git status` sur la racine (lecture seule).
⑪ TERMINAISON — `main` sort du programme. Chaque jeu est borné par --delai ; un délai dépassé rend le cas NON_ÉPROUVÉ ;
  `git status` est borné à 300 s. Un de mes appels peut-il ne pas revenir ? Non : chaque processus est borné.
"""
import ast
import datetime as dt
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
# Ce qui n'est jamais lié dans la copie jetable : le dépôt git (une épreuve refuse de tourner à côté d'un .git) et les
# deux dossiers copiés pour de vrai (le prouveur les réécrit).
COPIES = ("programmes", "tests")
JAMAIS_LIES = (".git",) + COPIES


def _charger(nom, chemin):
    """Charge un programme par son chemin.
    ① RÔLE — lire le contrat et le contrôleur à côté de ce programme (R-708 : un seul endroit).
    ② CONTEXTE D'APPEL — `contrat`, `controleur`.
    ③ ENTRÉE — `nom` : un nom de module, `chemin` : un chemin.
    ④ CONDITIONS D'ENTRÉE — le fichier existe.
    ⑤ SORTIE — UNE valeur : le module.
    [rend: 1]
    ⑥ TRAITEMENT — importlib.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ne pas dépendre de sys.path.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — exécute le module (des déclarations seulement).
    ⑪ TERMINAISON — rend la main ou lève.
    [sort: non]"""
    sp = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def contrat():
    """Rend CONTRATS_DES_FICHIERS, chargé à côté de ce programme.
    ① RÔLE — les noms du reçu et du protocole.
    ② CONTEXTE D'APPEL — partout ici.
    ③ ENTRÉE — —.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — `_charger`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return _charger("CONTRATS_DES_FICHIERS_prouveur", os.path.join(ICI, "CONTRATS_DES_FICHIERS.py"))


def controleur():
    """Rend CONTROLER_LA_GRILLE, chargé à côté de ce programme.
    ① RÔLE — calculer les empreintes et le sceau AU MÊME endroit que la porte qui les vérifie (R-708).
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — —.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — `_charger`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — deux calculs d'une même empreinte divergent toujours.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return _charger("CONTROLER_LA_GRILLE_prouveur", os.path.join(ICI, "CONTROLER_LA_GRILLE.py"))


def parle_le_protocole(texte, option):
    """Dit si un fichier d'épreuve déclare le protocole d'un cas.
    ① RÔLE — ne jamais lancer un fichier qui jouerait tout.
    ② CONTEXTE D'APPEL — `prouver`, une fois par fichier.
    ③ ENTRÉE — `texte` : le texte du fichier, `option` : l'option (CONTRATS.OPTION_D_UN_CAS).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : vrai si l'option est une CHAÎNE de l'arbre syntaxique (pas un commentaire).
    [rend: 1]
    ⑥ TRAITEMENT — ast.walk.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — une propriété du fichier, pas une liste.
    ⑨ CE QUI CLOCHE — déclarer l'option sans la traiter : le jeu sort alors avec un code autre que 0 et la ligne est
      NON_ÉPROUVÉE (le jeu de référence doit être VERT).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    try:
        arbre = ast.parse(texte)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.Constant) and n.value == option for n in ast.walk(arbre))


def trouver_la_definition(arbre, ref):
    """Rend le nœud `def` de « MODULE:fonction » ou « MODULE:Classe.methode », au premier niveau, ou None.
    ① RÔLE — la même recherche que `CONTROLER_LA_GRILLE.fonction_existe`.
    ② CONTEXTE D'APPEL — `neutraliser`.
    ③ ENTRÉE — `arbre` : l'arbre du programme, `ref` : la référence.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — premier niveau, puis méthode d'une classe.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — viser la fonction que la grille nomme, pas une homonyme imbriquée.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    nom = ref.split(":", 1)[1]
    classe, _, methode = nom.rpartition(".")
    for n in arbre.body:
        if not classe and isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == methode:
            return n
        if classe and isinstance(n, ast.ClassDef) and n.name == classe:
            for x in n.body:
                if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef)) and x.name == methode:
                    return x
    return None


def neutraliser(texte, refs, lever, C):
    """Réécrit le texte d'un programme : chaque fonction de `refs` trace son appel, et, si `lever`, lève ensuite.
    ① RÔLE — Le sabotage nommé de la ligne (lever=True) et son jeu de référence (lever=False, trace seule).
    ② CONTEXTE D'APPEL — `copie_neutralisee`, une fois par programme touché.
    ③ ENTRÉE — `texte` : le texte, `refs` : les références « MODULE:fonction » de CE programme, `lever`, `C` : le
      contrat.
    ④ CONDITIONS D'ENTRÉE — le texte se lit (ast).
    ⑤ SORTIE — DEUX valeurs : le texte réécrit (ou None), et la raison d'un refus ("" sinon).
    [rend: 2]
    ⑥ TRAITEMENT — Pour chaque `def`, de la fin du fichier vers le début (les numéros de lignes restent vrais) : la
      première instruction du corps qui n'est pas la docstring ; y insérer la ligne de trace ; si `lever`, remplacer le
      reste du corps par la levée de CONTRATS.EXCEPTION_DU_PROUVEUR. La docstring est gardée (des programmes lisent les
      docstrings). Le texte rendu doit se relire (ast) et la fonction doit y être encore définie.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — (4) du programme.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    try:
        arbre = ast.parse(texte)
    except SyntaxError as ex:
        return None, "programme illisible (%s)" % ex
    lignes = texte.splitlines(True)
    cibles = []
    for ref in refs:
        n = trouver_la_definition(arbre, ref)
        if n is None:
            return None, "%s introuvable au premier niveau" % ref
        corps = list(n.body)
        doc = corps and isinstance(corps[0], ast.Expr) and isinstance(getattr(corps[0], "value", None), ast.Constant) \
            and isinstance(corps[0].value.value, str)
        premiere = corps[0]
        if premiere.lineno == n.lineno or (doc and corps[0].end_lineno == n.lineno):
            return None, "%s est écrite sur la ligne de son def : non neutralisable" % ref
        col = premiere.col_offset
        debut = (corps[0].end_lineno + 1) if doc else premiere.lineno      # numéro (1 = première ligne)
        fin = n.end_lineno
        cibles.append((debut, fin, col, ref))
    for debut, fin, col, ref in sorted(cibles, reverse=True):
        i = " " * col
        trace = ('%s__import__("builtins").open(__import__("os").environ.get("%s", __import__("os").devnull), "a")'
                 '.write("%s\\n")  # PROUVEUR : trace\n' % (i, C.VARIABLE_DE_LA_TRACE, ref))
        if lever:
            neuf = [trace, '%sraise type("%s", (Exception,), {})("SABOTAGE DU PROUVEUR : %s neutralisée")\n'
                    % (i, C.EXCEPTION_DU_PROUVEUR, ref)]
            lignes[debut - 1:fin] = neuf
        else:
            lignes[debut - 1:debut - 1] = [trace]
    neuf = "".join(lignes)
    try:
        a2 = ast.parse(neuf)
    except SyntaxError as ex:
        return None, "réécriture illisible (%s)" % ex
    if any(trouver_la_definition(a2, r) is None for r in refs):
        return None, "une fonction a disparu à la réécriture"
    return neuf, ""


def copie_neutralisee(racine, fonctions, lever, C):
    """Fabrique une copie jetable du dépôt où les fonctions nommées sont neutralisées (ou seulement tracées).
    ① RÔLE — Le terrain d'un jeu.
    ② CONTEXTE D'APPEL — `prouver`, deux fois par ligne.
    ③ ENTRÉE — `racine` : la racine, `fonctions` : les références « MODULE:fonction », `lever`, `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — programmes/ et tests/ existent.
    ⑤ SORTIE — DEUX valeurs : le dossier de la copie (ou None), et la raison d'un refus.
    [rend: 2]
    ⑥ TRAITEMENT — /dev/shm s'il est sur le MÊME système de fichiers que la racine, sinon à côté de la racine ;
      programmes/ et tests/ COPIÉS (sans __pycache__) ; pour chaque autre entrée de la racine, sauf .git : un fichier
      est LIÉ EN DUR (`lier`), un dossier est RECRÉÉ et chacun de ses fichiers LIÉ EN DUR (os.walk ne descend pas dans
      un dossier lié) ; puis `neutraliser` sur chaque programme visé. Réunion 6 (04-12-2026) : un lien SYMBOLIQUE se
      résout dans le dépôt, et le juge refuse tout fichier dont le chemin RÉEL sort de la racine (MODULE_JUGEMENT,
      « chemin … hors de la racine » du figé des types de marché, lu par JOUER depuis le lot M 3adcc692b) : G4 et G9 du
      lot G rougissaient SANS sabotage dans la copie du prouveur (passage 47264611005), verts sur un vrai dépôt.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-752 : on relance sur une copie, jamais sur le dépôt ; les données (centaines de Mo) ne se
      recopient pas.
    ⑨ CE QUI CLOCHE — (5) du programme.
    ⑩ EFFET — écrit un dossier temporaire (l'appelant l'efface).
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    source = os.path.abspath(racine)
    base = "/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm", os.W_OK) and \
        os.stat("/dev/shm").st_dev == os.stat(source).st_dev else os.path.dirname(source)
    d = tempfile.mkdtemp(prefix="prouveur_", dir=base)

    def lier(src, dst):
        """Lie `dst` à `src` EN DUR (le chemin réel reste dans la copie) ; un lien symbolique du dépôt est recopié tel
        quel ; copie si le lien dur est impossible.
        ① RÔLE — un fichier de la copie sans sortir de sa racine.
        ② CONTEXTE D'APPEL — la boucle ci-dessous.
        ③ ENTRÉE — deux chemins : `src`, `dst`.
        ④ CONDITIONS D'ENTRÉE — `dst` absent.
        ⑤ SORTIE — Aucune.
        [rend: rien]
        ⑥ TRAITEMENT — os.link sans suivre ; OSError → shutil.copy2.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — ⑥ de la fonction.
        ⑨ CE QUI CLOCHE — un programme qui RÉÉCRIRAIT un fichier en place écrirait le dépôt, comme avec le lien
          symbolique d'avant : `etat_du_depot` le voit.
        ⑩ EFFET — crée `dst`.
        ⑪ TERMINAISON — rend la main.
        [sort: non]"""
        if os.path.islink(src):
            os.symlink(os.readlink(src), dst)
            return
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
    for x in COPIES:
        shutil.copytree(os.path.join(racine, x), os.path.join(d, x), symlinks=True,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    # Les DOSSIERS sont recréés pour de vrai et seuls les FICHIERS sont liés : des programmes cherchent leurs fichiers
    # par os.walk, qui ne descend pas dans un dossier lié (mesuré le 03-12-2026 : JUGE_DES_STRATEGIES.trouver_tous ne
    # trouvait plus le registre des stratégies, G4 et G7 du lot G rougissaient SANS sabotage).
    for x in os.listdir(source):
        if x in JAMAIS_LIES:
            continue
        if os.path.islink(os.path.join(source, x)):
            os.symlink(os.path.join(source, x), os.path.join(d, x))
            continue
        if not os.path.isdir(os.path.join(source, x)):
            lier(os.path.join(source, x), os.path.join(d, x))
            continue
        for haut, dossiers, fichiers in os.walk(os.path.join(source, x)):
            rel = os.path.relpath(haut, source)
            os.makedirs(os.path.join(d, rel), exist_ok=True)
            for f in fichiers:
                lier(os.path.join(haut, f), os.path.join(d, rel, f))
    par_module = {}
    for ref in fonctions:
        par_module.setdefault(ref.split(":", 1)[0], []).append(ref)
    for module, refs in sorted(par_module.items()):
        f = os.path.join(d, "programmes", module + ".py")
        if not os.path.isfile(f):
            shutil.rmtree(d, ignore_errors=True)
            return None, "programmes/%s.py absent" % module
        neuf, pourquoi = neutraliser(open(f, encoding="utf-8").read(), refs, lever, C)
        if neuf is None:
            shutil.rmtree(d, ignore_errors=True)
            return None, pourquoi
        os.remove(f)
        with open(f, "w", encoding="utf-8") as g:
            g.write(neuf)
    return d, ""


def jouer_un_cas(copie, epreuve, delai, C):
    """Joue UN cas seul dans une copie et rend son code et les fonctions tracées.
    ① RÔLE — Un jeu.
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — `copie` : la copie, `epreuve` : « FICHIER.py:CAS », `delai` : le délai (secondes), `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — le fichier parle le protocole (vérifié avant).
    ⑤ SORTIE — TROIS valeurs : le code de sortie (None si le délai est dépassé), l'ensemble des références tracées, la
      fin de la sortie (400 caractères).
      [rend: 3]
    ⑥ TRAITEMENT — `python3 -B tests/F.py --un-cas CAS COPIE`, dossier courant = la copie, trace dans un fichier neuf.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lance un processus.
    ⑪ TERMINAISON — bornée par `delai`.
    [sort: non]"""
    fichier, cas = epreuve.split(":", 1)
    fichier = fichier[len("tests/"):] if fichier.startswith("tests/") else fichier
    trace = os.path.join(copie, ".trace_du_prouveur")
    if os.path.exists(trace):
        os.remove(trace)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    env[C.VARIABLE_DE_LA_TRACE] = trace
    try:
        p = subprocess.run([sys.executable, "-B", os.path.join(copie, "tests", fichier), C.OPTION_D_UN_CAS, cas, copie],
                           cwd=copie, env=env, capture_output=True, text=True, timeout=delai)
        code, sortie = p.returncode, (p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        code, sortie = None, "DÉLAI DÉPASSÉ (%d s)" % delai
    vues = set()
    if os.path.exists(trace):
        vues = {l.strip() for l in open(trace, encoding="utf-8") if l.strip()}
    return code, vues, sortie[-400:]


def lire_la_grille(chemin, C):
    """Rend les lignes de la grille.
    ① RÔLE — la lecture du prouveur.
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — `chemin` : le chemin, `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste de dictionnaires.
    [rend: 1]
    ⑥ TRAITEMENT — csv « ; », en-tête égal au contrat sinon ValueError.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ou lève.
    [sort: non]"""
    import csv
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        if list(lecteur.fieldnames or []) != list(C.GRILLE_R505_V2):
            raise ValueError("en-tête de la grille différent du contrat")
        return list(lecteur)


class DepotSaliParLePassage(Exception):
    """Le dépôt a changé pendant le passage du prouveur (code 4) : aucun reçu n'est écrit."""


def etat_du_depot(racine):
    """Rend l'état du dépôt, pour le comparer avant et après le passage.
    ① RÔLE — Voir qu'un jeu a écrit dans le dépôt à travers un fichier LIÉ de la copie (superviseur R-759 de fusion12,
      §4 et E4).
    ② CONTEXTE D'APPEL — `prouver`, avant le premier jeu et après le dernier.
    ③ ENTRÉE — `racine` : la racine.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : le nom du contrôle (« git status » ou « inventaire »), et son empreinte sha256 (64
      caractères).
      [rend: 2]
    ⑥ TRAITEMENT — Si la racine porte un .git et que `git status --porcelain=v1 --untracked-files=all` répond (code 0) :
      sa sortie, et, pour chaque chemin qu'elle nomme et qui est un fichier, le sha256 de ses octets (un fichier déjà
      modifié puis modifié de nouveau garde la même ligne de `git status`). Sinon : l'inventaire de chaque fichier sous
      la racine (hors .git) — chemin, taille, date de modification en nanosecondes. sha256 du tout.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734 : le contrôle tourne toujours (l'inventaire quand git manque : dépôts fictifs des épreuves,
      copie du circuit si elle n'est pas un clone).
    ⑨ CE QUI CLOCHE — (5) du programme.
    ⑩ EFFET — Lance git (lecture seule), lit des fichiers.
    ⑪ TERMINAISON — git borné à 300 s ; rend la main.
    [sort: non]"""
    if os.path.exists(os.path.join(racine, ".git")):
        try:
            p = subprocess.run(["git", "-C", racine, "status", "--porcelain=v1", "--untracked-files=all"],
                               capture_output=True, text=True, timeout=300)
            if p.returncode == 0:
                h = hashlib.sha256(p.stdout.encode("utf-8"))
                for ligne in p.stdout.splitlines():
                    chemin = os.path.join(racine, ligne[3:].split(" -> ")[-1].strip('"'))
                    if os.path.isfile(chemin):
                        with open(chemin, "rb") as f:
                            h.update(("\n%s=%s" % (chemin, hashlib.sha256(f.read()).hexdigest())).encode("utf-8"))
                return "git status", h.hexdigest()
        except (OSError, subprocess.TimeoutExpired):
            pass
    h = hashlib.sha256()
    for haut, dossiers, fichiers in os.walk(racine):
        dossiers[:] = sorted(d for d in dossiers if d != ".git")
        for f in sorted(fichiers):
            c = os.path.join(haut, f)
            try:
                st = os.lstat(c)
            except OSError:
                continue
            h.update(("%s;%d;%d\n" % (os.path.relpath(c, racine), st.st_size, st.st_mtime_ns)).encode("utf-8"))
    return "inventaire", h.hexdigest()


def _origine():
    """Rend {passage, pointe} lus dans l'environnement du circuit (vides ailleurs).
    ① RÔLE — Dire au reçu d'où il vient (verrou ①).
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — l'environnement : GITHUB_RUN_ID, POINTE_JOUEE (posée par le pas « Jouer l epreuve » du circuit).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — garder une valeur seulement si elle a la forme attendue (chiffres ; 40 caractères hexadécimaux).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — CONTROLER_LA_GRILLE.motif_de_l_origine.
    ⑨ CE QUI CLOCHE — une variable posée à la main contrefait l'origine (le verrou ① exige en plus la sortie
      rapatriée).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    run, pointe = os.environ.get("GITHUB_RUN_ID", ""), os.environ.get("POINTE_JOUEE", "")
    return {"passage": run if run.isdigit() else "",
            "pointe": pointe if len(pointe) == 40 and all(c in "0123456789abcdef" for c in pointe) else ""}


def _jeu(racine, fonctions, epreuve, lever, delai, C):
    """Un jeu d'un cas seul sur une copie où `fonctions` sont tracées (lever=False) ou neutralisées (lever=True).
    ① RÔLE — Le geste élémentaire.
    ② CONTEXTE D'APPEL — `prouver`, par les fils de ThreadPoolExecutor.
    ③ ENTRÉE — `racine` : la racine, `fonctions` : les références, `epreuve` : « FICHIER.py:CAS », `lever`, `delai` :
      le délai, `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — le fichier existe et parle le protocole (vérifié avant).
    ⑤ SORTIE — UNE valeur : {code, vues (triées), sortie, impossible} ; `impossible` est la raison d'une
      neutralisation impossible ("" sinon).
    [rend: 1]
    ⑥ TRAITEMENT — `copie_neutralisee`, `jouer_un_cas`, copie effacée.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — copie jetable, processus.
    ⑪ TERMINAISON — bornée par `delai`.
    [sort: non]"""
    d, pourquoi = copie_neutralisee(racine, list(fonctions), lever, C)
    if d is None:
        return {"code": None, "vues": [], "sortie": "", "impossible": pourquoi}
    try:
        code, vues, sortie = jouer_un_cas(d, epreuve, delai, C)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return {"code": code, "vues": sorted(vues), "sortie": sortie, "impossible": ""}


def _protocole(racine, epreuve, C):
    """Rend "" si le cas peut se jouer seul, sinon la raison.
    ① RÔLE — ne jamais lancer un fichier qui jouerait tout.
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — `racine` : la racine, `epreuve` : « FICHIER.py:CAS », `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — forme, fichier présent, `parle_le_protocole`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ⑧ du programme (UN CAS SEUL).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    if ":" not in epreuve:
        return "forme fausse (attendu FICHIER.py:CAS)"
    fichier = epreuve.split(":", 1)[0]
    fichier = fichier[len("tests/"):] if fichier.startswith("tests/") else fichier
    chemin = os.path.join(racine, "tests", fichier)
    if not os.path.isfile(chemin):
        return "tests/%s absent" % fichier
    if not parle_le_protocole(open(chemin, encoding="utf-8").read(), C.OPTION_D_UN_CAS):
        return "tests/%s ne sait pas jouer un cas seul (protocole « %s » absent)" % (fichier, C.OPTION_D_UN_CAS)
    return ""


def juger_un_cas(epreuve, fonctions, refus, trace, seules):
    """Rend le jugement d'un cas à partir de ses jeux.
    ① RÔLE — La règle de la preuve, à UN endroit.
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — `epreuve` : le cas ; `fonctions` : les fonctions de la ligne ; `refus` (raison de protocole, "" sinon) ;
      `trace` : le jeu tracé (`_jeu`) ; `seules` : {fonction : jeu neutralisé de CETTE fonction seule} pour les
      fonctions atteintes au jeu tracé.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : {epreuve, code_sans, atteintes_sans, seules : {fonction : {code, atteinte}},
      mordent_seules, mord (vrai, faux, None = non éprouvé), pourquoi}.
      [rend: 1]
    ⑥ TRAITEMENT — ① refus → None · ② jeu tracé : code 1 → faux « rouge SANS sabotage » ; autre que 0 → None · ③ une
      fonction mord seule si son jeu sort 1 ET qu'elle est dans sa trace · ④ aucune ne mord : faux, « ne mord pas »
      (tous verts), « rouge sans avoir atteint » (un 1 sans trace), « n'a pas pu se jouer » (autre code), ou None si
      une neutralisation était impossible · ⑤ sinon vrai.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — (6), (7) du programme.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    r = {"epreuve": epreuve, "code_sans": None, "atteintes_sans": [], "seules": {}, "mordent_seules": [],
         "mord": None, "pourquoi": ""}
    if refus:
        r["pourquoi"] = refus
        return r
    if trace["impossible"]:
        r["pourquoi"] = "neutralisation impossible : %s" % trace["impossible"]
        return r
    r["code_sans"] = trace["code"]
    r["atteintes_sans"] = sorted(set(trace["vues"]) & set(fonctions))
    if trace["code"] != 0:
        r["mord"] = False if trace["code"] == 1 else None
        r["pourquoi"] = ("rouge SANS sabotage" if trace["code"] == 1 else
                         "le cas n'a pas pu se jouer seul (code %s) : %s" % (trace["code"], trace["sortie"][-160:].strip()))
        return r
    impossibles = []
    for f in r["atteintes_sans"]:
        j = seules[f]
        if j["impossible"]:
            impossibles.append("%s : %s" % (f, j["impossible"]))
            continue
        r["seules"][f] = {"code": j["code"], "atteinte": f in j["vues"]}
        if j["code"] == 1 and f in j["vues"]:
            r["mordent_seules"].append(f)
    if not r["mordent_seules"]:
        codes = [v["code"] for v in r["seules"].values()]
        r["mord"] = None if impossibles else False
        r["pourquoi"] = ("neutralisation impossible : " + " · ".join(impossibles) if impossibles else
                         "le sabotage ne mord pas (aucune fonction de la ligne atteinte)" if not r["atteintes_sans"] else
                         "le sabotage ne mord pas (le cas reste vert sans ses fonctions)" if all(c == 0 for c in codes)
                         else "rouge sans avoir atteint une fonction de la ligne" if 1 in codes else
                         "sous sabotage le cas n'a pas pu se jouer (codes %s) : la fonction est appelée hors du cas"
                         % sorted(set(map(str, codes))))
        return r
    r["mord"], r["pourquoi"] = True, "mord seule : %s" % ", ".join(r["mordent_seules"])
    return r


def prouver(racine, chemin_grille=None, chemin_recu=None, lignes_voulues=None, delai=900, dire=print, paralleles=2):
    """Éprouve les lignes BRANCHÉES et écrit le reçu.
    ① RÔLE — Le tout (① du programme).
    ② CONTEXTE D'APPEL — `main` ; l'épreuve du prouveur ; l'épreuve de la grille.
    ③ ENTRÉE — `racine` ; `chemin_grille`, `chemin_recu` (défauts du contrat sous la racine) ; `lignes_voulues` :
      None (toutes les BRANCHÉES) ou une liste d'identifiants ; `delai` (secondes) ; `dire` : où écrire le déroulé ;
      `paralleles` : jeux menés en même temps.
    ④ CONDITIONS D'ENTRÉE — ④ du programme.
    ⑤ SORTIE — UNE valeur : le reçu (dictionnaire), déjà écrit.
    [rend: 1]
    ⑥ TRAITEMENT — ① état du dépôt AVANT · ② les jeux TRACÉS, un par couple
      (fonctions de la ligne, cas) distinct · ③ les jeux NEUTRALISÉS, un par couple (fonction atteinte, cas) distinct —
      partagés entre les lignes : même code, même sabotage, même cas, même résultat · ④ le jugement de chaque cas
      (`juger_un_cas`), le verdict de chaque ligne (une REFUSÉE l'emporte sur une NON_ÉPROUVÉE) · ⑤ état du dépôt APRÈS :
      différent → DepotSaliParLePassage, aucun reçu · ⑥ empreintes (calculées par le contrôleur), sceau, écriture.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — ⑨ du programme.
    ⑩ EFFET — ⑩ du programme.
    ⑪ TERMINAISON — rend la main ; lève si la grille ne se lit pas ou si le dépôt a changé.
    [sort: non]"""
    C, G = contrat(), controleur()
    racine = os.path.abspath(racine)
    chemin_grille = chemin_grille or os.path.join(racine, C.GRILLE_R505)
    chemin_recu = chemin_recu or os.path.join(racine, C.RECU_DES_LIGNES_BRANCHEES)
    controle, avant = etat_du_depot(racine)
    lignes = lire_la_grille(chemin_grille, C)
    branchees = [l for l in lignes if l["etat"] == "BRANCHÉ"]
    if lignes_voulues is not None:
        inconnues = sorted(set(lignes_voulues) - {l["identifiant"] for l in branchees})
        if inconnues:
            raise ValueError("lignes voulues absentes ou non BRANCHÉES : %s" % ", ".join(inconnues))
        branchees = [l for l in branchees if l["identifiant"] in set(lignes_voulues)]
    refus, traces = {}, {}
    for l in branchees:
        fonctions = tuple(sorted(G._liste(l["fonction"])))
        for e in G._liste(l["epreuve"]):
            refus.setdefault(e, _protocole(racine, e, C))
            if not refus[e]:
                traces[(fonctions, e)] = None
    with ThreadPoolExecutor(max_workers=max(1, int(paralleles))) as ex:
        cles = sorted(traces)
        for cle, jeu in zip(cles, ex.map(lambda k: _jeu(racine, k[0], k[1], False, delai, C), cles)):
            traces[cle] = jeu
        solos = sorted({(f, e) for (fs, e), j in traces.items() if not j["impossible"] and j["code"] == 0
                        for f in fs if f in j["vues"]})
        seules = dict(zip(solos, ex.map(lambda k: _jeu(racine, (k[0],), k[1], True, delai, C), solos)))
    entrees = {}
    for l in branchees:
        ident = l["identifiant"]
        fonctions, epreuves = tuple(sorted(G._liste(l["fonction"]))), G._liste(l["epreuve"])
        cas, verdict, raisons = [], "PROUVÉE", []
        if not fonctions or not epreuves:
            verdict, raisons = "NON_ÉPROUVÉE", ["ligne sans fonction ou sans épreuve"]
        for e in epreuves:
            t = traces.get((fonctions, e)) or {"code": None, "vues": [], "sortie": "", "impossible": ""}
            r = juger_un_cas(e, fonctions, refus[e], t, {f: seules[(f, e)] for f in fonctions if (f, e) in seules})
            cas.append(r)
            if r["mord"] is not True:
                raisons.append("%s : %s" % (e, r["pourquoi"]))
                if r["mord"] is None and verdict == "PROUVÉE":
                    verdict = "NON_ÉPROUVÉE"
                elif r["mord"] is False:
                    verdict = "REFUSÉE"
        atteintes = set().union(*[set(c["atteintes_sans"]) for c in cas]) if cas else set()
        jamais = [f for f in fonctions if f not in atteintes]
        entrees[ident] = {
            "etat": l["etat"], "fonction": l["fonction"], "epreuve": l["epreuve"],
            "empreintes_des_fonctions": {f: G.empreinte_d_une_fonction(racine, f) for f in fonctions},
            "empreintes_des_epreuves": {G.fichier_de_l_epreuve(e): G.empreinte_d_un_fichier(
                os.path.join(racine, G.fichier_de_l_epreuve(e))) for e in epreuves},
            "empreinte_de_la_ligne": G.empreinte_de_la_ligne(racine, l),
            "cas": cas, "verdict": verdict,
            "raison": " · ".join(raisons) if raisons else "chaque cas, joué seul, passe de vert à rouge par une "
                                                          "fonction de la ligne neutralisée SEULE",
            "jamais_atteintes": jamais}
        dire("%-14s %s%s" % (verdict, ident, (" — " + " · ".join(raisons))[:400] if raisons else ""))
        for c in cas:
            if c["mordent_seules"]:
                dire("    %s : mord(ent) seule(s) : %s" % (c["epreuve"], ", ".join(c["mordent_seules"])))
        if jamais:
            dire("    (affiché, ne rougit pas) fonction(s) nommée(s) qu'aucun cas n'atteint : %s" % ", ".join(jamais))
    controle2, apres = etat_du_depot(racine)
    if (controle2, apres) != (controle, avant):
        raise DepotSaliParLePassage("%s : %s avant, %s après — un jeu a écrit dans le dépôt" % (controle, avant[:12],
                                                                                               apres[:12]))
    recu = {"forme": C.FORME_DU_RECU,
            "fabrique_le": dt.datetime.now(_paris()).strftime("%Y-%m-%d_%Hh%M"),
            "portee": "TOUTES" if lignes_voulues is None else sorted(lignes_voulues),
            "prouveur": G.empreinte_d_un_fichier(os.path.abspath(__file__)),
            "depot": {"controle": controle, "avant": avant, "apres": apres},
            "origine": _origine(),
            "lignes": entrees}
    recu["sceau"] = G.sceau_du_recu(recu)
    ecrire_le_recu(recu, chemin_recu)
    return recu


def ecrire_le_recu(recu, chemin_recu):
    """Écrit le reçu (JSON, clés triées).
    ① RÔLE — une seule écriture.
    ② CONTEXTE D'APPEL — `prouver`, `extraire_le_recu`.
    ③ ENTRÉE — `recu` : le reçu, `chemin_recu` : le chemin.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — json.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit un fichier.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    os.makedirs(os.path.dirname(os.path.abspath(chemin_recu)), exist_ok=True)
    with open(chemin_recu, "w", encoding="utf-8") as f:
        json.dump(recu, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def extraire_le_recu(chemin_sortie, chemin_recu):
    """Lit le reçu imprimé dans une sortie capturée (SORTIE.txt rapatriée), vérifie son sceau, l'écrit au chemin du reçu.
    ① RÔLE — Le retour du reçu du circuit des épreuves longues au dépôt privé, par ce qui existe (A-1120).
    ② CONTEXTE D'APPEL — `main --extraire-le-recu`, par le Chat, après `rapatrier_les_epreuves_longues.py`.
    ③ ENTRÉE — `chemin_sortie` : le chemin de SORTIE.txt, `chemin_recu` : le chemin du reçu.
    ④ CONDITIONS D'ENTRÉE — les deux marques (CONTRATS.MARQUES_DU_RECU_IMPRIME) présentes une fois chacune.
    ⑤ SORTIE — UNE valeur : le reçu.
    [rend: 1]
    ⑥ TRAITEMENT — couper entre les marques ; json ; sceau recalculé égal.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Le joueur du circuit ne pousse que sa sortie et RESULTAT.json : le reçu voyage dans la sortie.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit le reçu.
    ⑪ TERMINAISON — rend la main ou lève (ValueError).
    [sort: non]"""
    C, G = contrat(), controleur()
    texte = open(chemin_sortie, encoding="utf-8", errors="replace").read()
    debut, fin = C.MARQUES_DU_RECU_IMPRIME
    if texte.count(debut) != 1 or texte.count(fin) != 1:
        raise ValueError("marques du reçu absentes ou répétées dans %s" % chemin_sortie)
    recu = json.loads(texte.split(debut, 1)[1].split(fin, 1)[0])
    if recu.get("sceau") != G.sceau_du_recu(recu):
        raise ValueError("sceau faux : le reçu imprimé a été altéré")
    ecrire_le_recu(recu, chemin_recu)
    return recu


def _paris():
    """Le fuseau de Paris.
    ① RÔLE — l'horodatage du reçu.
    ② CONTEXTE D'APPEL — `prouver`.
    ③ ENTRÉE — —.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un tzinfo.
    [rend: 1]
    ⑥ TRAITEMENT — ZoneInfo, sinon UTC.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — instructions : horodatage Europe/Paris.
    ⑨ CE QUI CLOCHE — sans base de fuseaux, l'heure est en UTC (écrite telle).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("Europe/Paris")
    except Exception:
        return dt.timezone.utc


def lignes_en_panne(racine, recu, C):
    """Les lignes NON ÉPROUVÉES parce qu'un de leurs cas n'a PAS PU se jouer — et non faute de protocole.

    ① RÔLE — Défaut G-10 du RELU de Cowork du 09-12-2026 (03h52) : « NON ÉPROUVÉE » mêle deux choses, un cas qui ne
      sait pas encore se jouer seul (protocole absent, état prévu, A-1348) et un cas qui ne PEUT PLUS se jouer (délai,
      code autre que 0 et 1, neutralisation impossible). Le second cache une régression ; le bilan le compte à part.
    ② CONTEXTE D'APPEL — `main`, pour la ligne BILAN, que lit INSTALLER.code_1_tolere (A-1353).
    ③ ENTRÉE — `racine` · `recu` : le reçu rendu par `prouver` · `C` : le contrat.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des identifiants en panne.
      [rend: 1]
    ⑥ TRAITEMENT — une ligne NON_ÉPROUVÉE, avec fonction et épreuve, dont un cas a « mord » None pour une raison qui
      n'est PAS celle que `_protocole` rend pour son épreuve (recalculée ici : elle ne dépend que des fichiers).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une propriété (la raison n'est pas un refus de protocole), pas une liste de messages de panne : une
      panne d'une forme nouvelle est comptée d'office.
    ⑨ CE QUI CLOCHE — Une ligne sans fonction ou sans épreuve n'est pas une panne (elle n'a jamais tourné).
    ⑩ EFFET — Lit des fichiers d'épreuves.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    G = controleur()
    pannes = []
    for ident, e in recu["lignes"].items():
        if e["verdict"] != "NON_ÉPROUVÉE" or not G._liste(e["fonction"]) or not G._liste(e["epreuve"]):
            continue
        if any(c["mord"] is None and c["pourquoi"] != _protocole(racine, c["epreuve"], C) for c in e["cas"]):
            pannes.append(ident)
    return pannes


def main():
    """La ligne de commande.
    ① RÔLE — ② du programme.
    ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — sys.argv (③ du programme).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — le code (⑤ du programme).
    [rend: rien]
    ⑥ TRAITEMENT — options, `prouver` (ou `extraire_le_recu`), bilan, reçu imprimé sur demande.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — une option inconnue : code 3.
    ⑩ EFFET — écrit le reçu, affiche.
    ⑪ TERMINAISON — sort, toujours.
    [sort: oui]"""
    args, opts = sys.argv[1:], {}
    while args:
        a = args.pop(0)
        if a in ("--racine", "--grille", "--recu", "--lignes", "--delai", "--paralleles", "--extraire-le-recu") and args:
            opts[a[2:]] = args.pop(0)
        elif a == "--imprimer-le-recu":
            opts["imprimer"] = True
        else:
            print("PROUVER_LES_LIGNES_BRANCHEES : option inconnue ou sans valeur « %s »" % a)
            sys.exit(3)
    racine = os.path.abspath(opts.get("racine") or os.path.dirname(ICI))
    C = contrat()
    if "extraire-le-recu" in opts:
        try:
            r = extraire_le_recu(opts["extraire-le-recu"], opts.get("recu") or os.path.join(racine,
                                                                                            C.RECU_DES_LIGNES_BRANCHEES))
        except Exception as ex:
            print("PROUVER_LES_LIGNES_BRANCHEES : REÇU NON EXTRAIT (%s) : %s" % (type(ex).__name__, ex))
            sys.exit(3)
        print("REÇU EXTRAIT : %d ligne(s), passage %s" % (len(r["lignes"]), r.get("origine", {}).get("passage") or "—"))
        sys.exit(0)
    voulues = [x.strip() for x in opts["lignes"].split(",") if x.strip()] if "lignes" in opts else None
    try:
        recu = prouver(racine, opts.get("grille"), opts.get("recu"), voulues, int(opts.get("delai", 900)),
                       paralleles=int(opts.get("paralleles", 2)))
    except DepotSaliParLePassage as ex:
        print("PROUVER_LES_LIGNES_BRANCHEES : LE DÉPÔT A CHANGÉ PENDANT LE PASSAGE — aucun reçu écrit : %s" % ex)
        sys.exit(4)
    except Exception as ex:
        print("PROUVER_LES_LIGNES_BRANCHEES : LE PROUVEUR N'A PAS PU TOURNER (%s) : %s" % (type(ex).__name__, ex))
        sys.exit(3)
    v = [e["verdict"] for e in recu["lignes"].values()]
    pannes = lignes_en_panne(racine, recu, C)
    print("DÉPÔT : %s identique avant et après le passage" % recu["depot"]["controle"])
    if pannes:
        print("EN PANNE : %s" % ", ".join(sorted(pannes)))
    if opts.get("imprimer"):
        print(C.MARQUES_DU_RECU_IMPRIME[0])
        print(json.dumps(recu, ensure_ascii=False, indent=1, sort_keys=True))
        print(C.MARQUES_DU_RECU_IMPRIME[1])
    # Le BILAN est la DERNIÈRE ligne imprimée (superviseur du 09-12-2026) : une exception survenue après lui (reçu
    # imprimé, marques) ne peut plus laisser un bon BILAN suivi d'une trace ; INSTALLER exige qu'il soit la dernière
    # ligne non vide de la sortie.
    print("BILAN : %d ligne(s) éprouvée(s) · %d PROUVÉE(S) · %d REFUSÉE(S) · %d NON ÉPROUVÉE(S) — portée %s · "
          "%d EN PANNE" % (len(v), v.count("PROUVÉE"), v.count("REFUSÉE"), v.count("NON_ÉPROUVÉE"),
                           recu["portee"] if recu["portee"] == "TOUTES" else ",".join(recu["portee"]), len(pannes)),
          flush=True)
    sys.exit(0 if v and all(x == "PROUVÉE" for x in v) else 1)


if __name__ == "__main__":
    main()
