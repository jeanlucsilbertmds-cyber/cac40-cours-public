#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DÉCLARER UNE STRATÉGIE — écrire, en ajout seul, la déclaration datée d'une stratégie AVANT qu'on regarde ses années
d'examen, et dire quelle déclaration était ENGAGÉE au dépôt avant un regard. Simulation uniquement.

LE SENS EN TÊTE — R-505 ① : « Exiger la déclaration datée, écrite avant le regard, sinon rendre NON JUGEABLE en nommant
le champ qui manque ». Un seuil, un découpage ou un univers choisi après avoir vu le résultat ne protège de rien :
regarder chaque soir et s'arrêter dès que c'est bon fait passer une stratégie sans valeur environ 27 fois sur 100
(grille, Q2). La déclaration vit dans `donnees/DECLARATIONS_DATEES.csv` (contrat DECLARATION_DATEE de
`programmes/CONTRATS_DES_FICHIERS.py`, gelé). Ce programme en est l'écrivain : il n'ajoute qu'une ligne complète, sans
jamais toucher aux lignes déjà écrites, et il dit si une déclaration avait été COMMITÉE avant le regard — la date
qu'une ligne déclare ne suffit pas, puisqu'on peut l'écrire après coup.

① RÔLE — `ajouter_une_declaration` : ajouter une ligne au fichier, refusée si elle est incomplète, mal datée ou si
  le fichier a été réécrit ; `empreintes_du_code` : calculer les deux empreintes « sans textes » que la déclaration
  fixe ; `programmes_du_juge` : LA liste des fichiers que l'empreinte du juge couvre, la fermeture des imports des
  trois programmes du juge (A-1257, 04-12-2026) ; `declaration_engagee` : la déclaration qui fait foi pour le regard, celle que portait la branche
  principale au commit que le premier regard a vu en naissant (jamais par les dates).
  Mission B3 du plan V7 (11-11-2026, découpe du lot B par le superviseur R-759 de 22h19, point 5) :
  `preparer_une_declaration` calcule la date et les empreintes (R-728) ; `lire_la_declaration` est LA lecture
  contrôlée que le juge appelle, qui rend la liste des champs en défaut CALCULÉE, jamais reçue de l'appelant ;
  `defauts_par_champ` est la seule définition d'un champ en défaut, partagée par l'écriture et la lecture.
② CONTEXTE D'APPEL — Au 11-11-2026 : les épreuves `tests/EPREUVES_B_DU_BLOC_5A_Mer_11-11-2026.py` et
  `tests/EPREUVES_B3_DECLARATION_Mer_11-11-2026.py`. Destiné au Chat, qui prépare une déclaration, Jean-Luc la
  confirmant (DÉL-D21), et à la porte du juge (agent J), qui appelle `lire_la_declaration`.
③ ENTRÉE — Ligne de commande : `python3 programmes/DECLARER_UNE_STRATEGIE.py <racine> --controler` contrôle le fichier.
④ CONDITIONS D'ENTRÉE — `programmes/CONTRATS_DES_FICHIERS.py` voisin ; `emp.py` à la racine du dépôt ; git pour la
  déclaration engagée.
⑤ SORTIE — Ligne de commande : code 0 si le fichier tient son contrat et que chaque ligne est complète, 1 sinon, 2 si
  l'usage est faux.
⑥ TRAITEMENT — Définir les fonctions ; en ligne de commande, `main`.
⑦ UNITÉ — Des lignes du fichier ; des instants en heure de Paris avec leur décalage.
⑧ POURQUOI — `CONTRATS_DES_FICHIERS.declaration_de_la_fiche` lit la date que la ligne DÉCLARE et dit lui-même (⑨ ①)
  que rien ne la confronte à la date du commit qui l'a ajoutée. `declaration_engagee` comble ce manque, sans
  dupliquer la lecture : elle appelle cette fonction sur le fichier tel que la branche principale le portait au
  commit inscrit par le premier regard (décision de Jean-Luc du 12-11-2026 à 09h04, « Reparer » ; superviseur
  ANCRAGE du 12-11-2026). LIMITE J1 : l'erreur d'un agent, pas un faussaire (décision de Jean-Luc du 12-11-2026 à
  08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708).
⑨ CE QUI CLOCHE — ① Le sens d'une case remplie n'est pas jugé (une hypothèse d'un mot passe) : c'est le travail du
  relecteur des déclarations ; seule la forme l'est (`defauts_par_champ`). ④ `reglages`, `bareme` et `temoins` se
  saisissent encore et ne sont confrontés à rien de calculé (questions de la note B3). ③ `ajouter_une_declaration` réécrit le fichier entier (« wb ») avant de le relire :
  un ajout en mode « ab » serait plus sûr (BACKLOG, point 7 du relecteur). ② Le fichier ne porte aucune ligne au 11-11-2026 : la déclaration de C5 attend la
  confirmation de Jean-Luc (DÉL-D21), ce programme ne l'écrit pas.
⑩ EFFET — `ajouter_une_declaration` AJOUTE une ligne au fichier ; le reste lit, ou lance git en lecture.
⑪ TERMINAISON — En ligne de commande, sort avec 0, 1 ou 2. Un appel à git peut ne pas revenir.
⑫ DÉFINITIONS
  la déclaration datée : le texte, écrit et daté avant de regarder, qui fixe tout ce qui sera jugé (R-505, LES MOTS)
  le regard : le moment où les années d'examen d'une stratégie sont jouées pour la juger (R-505 ③)
  engagée : présente sur la branche principale au commit que le premier regard a vu
  la racine : le dossier du dépôt, ou d'une copie qui en garde l'arborescence
"""

import csv
import io
import json
import os
import re
import shutil
import sys
from datetime import datetime

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import TENIR_LE_REGISTRE_DES_ESSAIS as T  # noqa: E402


class ImportIntrouvable(ValueError):
    """Un import ou un chargement du juge qu'on ne sait pas résoudre : l'empreinte du juge n'est pas calculée (R-734).

    ① RÔLE — Nommer, au lieu de l'oublier, ce que `programmes_du_juge` ne sait pas rattacher à un fichier. ② CONTEXTE
    D'APPEL — levée par `programmes_du_juge` ; attrapée comme ValueError par `lire_la_declaration` (« non
    recalculable »). ③ ENTRÉE — le message, qui nomme le fichier, la ligne et le nom. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — —. ⑥ TRAITEMENT — —. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1257 (« jamais par une liste écrite à la main ») et
    R-734 (un contrôle qui n'a pas pu se faire ne rend jamais « tout va bien ») : un module oublié en silence
    laisserait passer un juge modifié. ValueError : le lecteur de la déclaration l'attrape déjà. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —. ⑪ TERMINAISON — —. [sort: non]
    """


def _chemin_du_module(racine, nom):
    """Rend le fichier du dépôt qu'un `import nom` charge depuis un programme, ou None.

    ① RÔLE — Rattacher un nom de module à un fichier du dépôt.
    ② CONTEXTE D'APPEL — `programmes_du_juge`.
    ③ ENTRÉE — `racine` ; `nom` : le premier mot du module (« A » pour « A.B »).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : « programmes/NOM.py » ou « NOM.py » (relatif à la racine), ou None.
    [rend: 1]
    ⑥ TRAITEMENT — le dossier programmes/ d'abord, puis la racine du dépôt.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Ce sont les deux dossiers où l'import d'un programme du juge trouve un fichier du dépôt : le sien,
      que Python place en tête de `sys.path`, et la racine, que LIRE_LE_CODE y ajoute pour importer emp.py (même
      ordre que `COPIER_POUR_LES_BOUCLES.dependances`).
    ⑨ CE QUI CLOCHE — Un paquet (dossier à `__init__.py`) n'est
      pas suivi : il lève ImportIntrouvable plutôt que d'être oublié.
    ⑩ EFFET — Lit le disque.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    for dossier in ("programmes", ""):
        rel = os.path.join(dossier, nom + ".py") if dossier else nom + ".py"
        if os.path.isfile(os.path.join(racine, rel)):
            return rel.replace(os.sep, "/")
        if os.path.isdir(os.path.join(racine, dossier, nom)) and os.path.isfile(
                os.path.join(racine, dossier, nom, "__init__.py")):
            raise ImportIntrouvable("le module %r est un paquet du dépôt (%s/) : non suivi par l'empreinte du juge"
                                    % (nom, os.path.join(dossier, nom)))
    return None


_HORS_DU_DEPOT = {}


def _hors_du_depot(nom):
    """Dit si un module est de la bibliothèque standard ou installé hors du dépôt (numpy).

    ① RÔLE — Écarter de l'empreinte ce qui n'est pas du code du dépôt, sans rien écarter d'introuvable.
    ② CONTEXTE D'APPEL — `programmes_du_juge`, pour un nom que `_chemin_du_module` n'a pas trouvé.
    ③ ENTRÉE — `nom` : le premier mot du module.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : « standard », « installé », ou None (introuvable : à lever).
    [rend: 1]
    ⑥ TRAITEMENT — `sys.stdlib_module_names`, puis `importlib.util.find_spec`, dont l'origine doit être sous un
      dossier d'installation de Python (`sysconfig`, `site`).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Un module trouvé AILLEURS (un autre clone sur `sys.path`) n'est pas « installé » : il est introuvable
      dans la racine jugée, donc nommé (R-734).
    ⑨ CE QUI CLOCHE — ① Le résultat dépend de la machine : sans numpy
      installé, un import de numpy lève ImportIntrouvable (fail-loud, pas un oubli). ② `find_spec` d'un nom de
      premier niveau ne l'exécute pas.
    ⑩ EFFET — Lit le disque.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    import importlib.util
    import site
    import sysconfig
    if nom in sys.stdlib_module_names:
        return "standard"
    if nom in _HORS_DU_DEPOT:
        return _HORS_DU_DEPOT[nom]
    _HORS_DU_DEPOT[nom] = _hors_du_depot_mesure(nom, importlib.util, site, sysconfig)
    return _HORS_DU_DEPOT[nom]


def _hors_du_depot_mesure(nom, iu, site, sysconfig):
    """La mesure de `_hors_du_depot`, sans la mémoire.
    ① RÔLE — chercher un module installé hors du dépôt.
    ② CONTEXTE D'APPEL — `_hors_du_depot`, une fois par nom et par processus.
    ③ ENTRÉE — `nom` : le nom, et les modules
    `iu` : `importlib.util`, `site`, `sysconfig`.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : « standard »,
    « installé » ou None.
    [rend: 1]
    ⑥ TRAITEMENT — voir `_hors_du_depot`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — `find_spec`
    parcourt le disque : une fois par nom suffit (l'installation ne change pas pendant un processus).
    ⑨ CE QUI CLOCHE — un module installé PENDANT le processus n'est pas vu.
    ⑩ EFFET — Lit le disque.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    importlib_util = iu
    try:
        spec = importlib_util.find_spec(nom)
    except (ImportError, ValueError):
        return None
    origine = getattr(spec, "origin", None) or ""
    lieux = {sysconfig.get_paths()[k] for k in ("purelib", "platlib", "stdlib", "platstdlib")}
    try:
        lieux |= set(site.getsitepackages()) | {site.getusersitepackages()}
    except AttributeError:
        pass
    if spec is not None and origine in ("built-in", "frozen"):
        return "standard"
    if spec is not None and any(origine.startswith(os.path.join(l, "")) for l in lieux if l):
        return "installé"
    return None


_RE_FICHIER = re.compile(r"[A-Za-z0-9_\-]+\.py")
_RE_NOM = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_CHARGEURS = {"import_module": 0, "__import__": 0, "spec_from_file_location": 1, "SourceFileLoader": 1,
              "run_path": 0, "load_source": 1, "run_module": 0}


def programmes_du_juge(racine, detail=None):
    """Rend, triés, TOUS les fichiers Python du dépôt que le juge utilise : la fermeture de ses imports.

    ① RÔLE — LA liste des programmes dont l'empreinte forme `empreinte_code_juge` (décision de Jean-Luc du
      04-12-2026 à 20h20, A-1257 : « l'empreinte couvre TOUS les programmes que le juge utilise, relevés
      AUTOMATIQUEMENT … jamais par une liste écrite à la main »). Écrite ICI une fois (R-708 : deux implémentations
      d'une même chose divergent toujours) ; `empreintes_du_code` la lit, pour l'écrivain ET le lecteur.
    ② CONTEXTE D'APPEL — `empreintes_du_code` ; les épreuves M1JUGE (E3 à E8), B3 et B du bloc 5A, qui copient ces
      fichiers dans un dépôt fabriqué.
    ③ ENTRÉE — `racine` : le dossier du dépôt (ou d'une copie qui en garde l'arborescence) · `detail` : None, ou un
      dictionnaire que la fonction remplit (clés « hors_du_depot » : {nom : « standard »/« installé »},
      « dynamiques » : [(fichier, ligne, résolu en)], « hors_empreinte » : [(clé, raison)]) — pour l'affichage.
    ④ CONDITIONS D'ENTRÉE — Les racines `CONTRATS_DES_FICHIERS.PROGRAMMES_DU_JUGE` existent sous `racine` et
      s'analysent en Python ; `programmes/CONTRATS_DES_FICHIERS.py` de la racine porte
      CHARGEMENTS_DYNAMIQUES_DU_JUGE (lu par analyse, jamais exécuté).
    ⑤ SORTIE — UNE valeur : la liste triée des chemins relatifs à la racine (« emp.py », « programmes/X.py »), les
      trois racines comprises. Exemple mesuré le 04-12-2026 sur travail-r505-M1 (pointe 4cb4088c4) : 37 fichiers, dont
      programmes/MODULE_SHARPE_DEGONFLE.py, programmes/MODULE_SURAPPRENTISSAGE.py, programmes/MODULE_COURBE_DU_COMPTE.py ;
      sur essai-empreinte2 (reprise du superviseur R-759) : 39, les deux de plus étant TENIR_LES_POSITIONS et
      MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30, que AFFICHER_LE_VERDICT exécute au jugement (trouvés par la
      contre-vérification sur l'épreuve J).
      [rend: 1]
    ⑥ TRAITEMENT — Point fixe, partant des trois racines : pour chaque fichier atteint, analyse statique (ast) de
      TOUT son arbre, fonctions comprises : ① `import X` et `from X import …` — X du dépôt (programmes/ puis racine)
      → ajouté ; X standard ou installé hors du dépôt → écarté, noté dans `detail` ; sinon → ImportIntrouvable ;
      un import relatif → ImportIntrouvable · ② chaque appel à un chargeur (`import_module`, `__import__`,
      `spec_from_file_location`, `SourceFileLoader`, `run_path`, `load_source`, `run_module`) : son argument cible est
      résolu par `_resoudre` (texte écrit en clair, variable affectée dans la fonction, ou paramètre suivi jusqu'aux
      appels de la fonction dans TOUS les fichiers atteints, ou `trouver(racine, "MOTIF")` résolu par
      `JUGE_DES_STRATEGIES.trouver` elle-même) ; un site qui ne se résout pas est cherché dans
      CHARGEMENTS_DYNAMIQUES_DU_JUGE sous la clé de SON SITE, « fichier::fonction::appel » (texte exact de l'appel,
      `ast.unparse`) — absent → ImportIntrouvable ; une clé qui répond à deux sites → ImportIntrouvable · ③ une entrée
      de CHARGEMENTS_DYNAMIQUES_DU_JUGE qui n'a servi à aucun site → ImportIntrouvable (déclaration périmée) ·
      ④ recommencer tant que l'ensemble grandit (un fichier nouveau peut appeler un chargeur d'un autre).
    ⑦ UNITÉ — Des chemins sous la racine.
    ⑧ POURQUOI — Une PROPRIÉTÉ du code, pas une énumération : un import ajouté au juge entre dans l'empreinte sans
      que personne l'écrive ; un module modifié après la déclaration change l'empreinte. Le trou que cela bouche :
      R4-3 du RELU de Cowork du 04-12-2026 (01h00, 08h18) — MODULE_SHARPE_DEGONFLE, MODULE_SURAPPRENTISSAGE et
      MODULE_COURBE_DU_COMPTE, appelés par le juge, n'étaient pas dans l'empreinte. Rien d'introuvable n'est oublié
      en silence (R-734). Les fichiers de la racine (emp.py, la définition de l'empreinte) sont gardés : A-1257 dit
      « les modules du dépôt ».
    ⑨ CE QUI CLOCHE — ① Statique : un import placé dans une branche jamais exécutée compte quand même (l'empreinte
      s'élargit plutôt que de se taire) ; un nom composé à l'exécution hors des formes suivies par `_resoudre` lève.
      ② Les DONNÉES que le juge lit (CSV, réglages) ne sont pas du code : hors de cette liste. ③ Le module de signal
      est écarté par déclaration (« hors_empreinte ») : il a sa propre empreinte, `empreinte_code_signal`.
      ④ `COPIER_POUR_LES_BOUCLES.deriver` fait une autre fermeture des imports, avec d'autres règles (elle lit aussi
      les « X.py » écrits dans les messages et se tait sur un nom introuvable) : deux implémentations voisines
      (BACKLOG). ⑤ `RELEVER_LES_CONSEQUENCES_DU_REGARD.fichiers_de_la_methode` lit cette liste (depuis le
      04-12-2026, R-723). ⑥ `_hors_du_depot` dépend de la machine (numpy). ⑦ L'analyse ne voit pas un chargeur
      appelé sous un alias, rangé dans une variable, ni un processus enfant : la contre-vérification au jugement
      (`fenetre_des_chargements`, `chargements_hors_empreinte`) relève ce qui s'exécute réellement.
    ⑩ EFFET — Lit des fichiers ; n'exécute aucun d'eux.
    ⑪ TERMINAISON — Rend la main ou lève ImportIntrouvable / SyntaxError / OSError. Un de mes appels peut-il ne pas
      revenir ? Non : chaque fichier n'est analysé qu'une fois par tour, l'ensemble est borné par le dépôt et ne fait
      que grandir, et `_resoudre` est borné en profondeur.
      [sort: non]
    """
    import ast
    declares = _chargements_declares(racine)
    sites = {}          # clé déclarée → {(fichier, ligne, colonne)} des sites qu'elle a couverts, à ce tour
    arbres = {}
    detail = detail if detail is not None else {}
    detail.update(hors_du_depot={}, dynamiques=[], hors_empreinte=[])

    def arbre(rel, avec_fonctions=False):
        """Lit et garde l'arbre d'un fichier.
        ① RÔLE — n'analyser chaque fichier qu'une fois.
        ② CONTEXTE D'APPEL — la
        boucle ci-dessous, `_resoudre`.
        ③ ENTRÉE — `rel` ; `avec_fonctions` : False (l'arbre), True (les nœuds utiles
        avec leur fonction : imports et appels) ou « importes » ({(module, nom)} des `from … import`).
        ④ CONDITIONS D'ENTRÉE — le fichier existe.
        ⑤ SORTIE — UNE valeur.
        [rend: 1]
        ⑥ TRAITEMENT — ast.parse, une fois.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — le temps (mesuré le 04-12-2026 : 4,4 s sans cette mémoire, 0,8 s avec).
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — lit un fichier.
        ⑪ TERMINAISON — Rend la main ou lève OSError/SyntaxError.
        [sort: non]"""
        if rel not in arbres:
            with open(os.path.join(racine, rel), encoding="utf-8-sig") as f:
                t = ast.parse(f.read(), filename=rel)
            noeuds = _noeuds_avec_fonction(t)
            importes = {(i.module, a.name) for _f, i in noeuds if isinstance(i, ast.ImportFrom) for a in i.names}
            utiles = [(f, n) for f, n in noeuds if isinstance(n, (ast.Import, ast.ImportFrom))
                      or (isinstance(n, ast.Call) and _nom_appele(n) is not None)]
            arbres[rel] = {False: t, True: utiles, "importes": importes}
        return arbres[rel][avec_fonctions]

    arbre.memoire_de_trouver = {}       # `trouver` une fois par motif et par calcul (`_par_trouver`, ③)

    def module_ou_lever(nom, ou):
        """Rend le fichier du dépôt d'un module, ou None s'il est hors du dépôt, ou lève.
        ① RÔLE — LA règle d'un
        import (R-734).
        ② CONTEXTE D'APPEL — la boucle ci-dessous.
        ③ ENTRÉE — `nom` : le premier mot du module ;
        `ou` : « fichier:ligne » pour le message.
        ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur.
        [rend: 1]
        ⑥ TRAITEMENT — `_chemin_du_module`, puis `_hors_du_depot` (noté dans `detail`), sinon ImportIntrouvable.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — un oubli silencieux laisserait passer un juge modifié.
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — écrit dans `detail`.
        ⑪ TERMINAISON — Rend la main ou lève.
        [sort: non]"""
        rel = _chemin_du_module(racine, nom)
        if rel is not None:
            return rel
        genre = _hors_du_depot(nom)
        if genre is None:
            raise ImportIntrouvable("import introuvable dans %s : le module %r n'est ni dans le dépôt (programmes/, "
                                    "racine), ni standard, ni installé — l'empreinte du juge n'est pas calculée"
                                    % (ou, nom))
        detail["hors_du_depot"][nom] = genre
        return None

    ensemble = set(C.PROGRAMMES_DU_JUGE)
    for r in ensemble:
        if not os.path.isfile(os.path.join(racine, r)):
            raise ImportIntrouvable("racine du juge absente : %s (CONTRATS_DES_FICHIERS.PROGRAMMES_DU_JUGE)" % r)
    while True:
        avant = set(ensemble)
        detail["dynamiques"], detail["hors_empreinte"] = [], []
        sites.clear()
        for rel in sorted(avant):
            for fonction, n in arbre(rel, True):
                ou = "%s:%d" % (rel, getattr(n, "lineno", 0))
                if isinstance(n, ast.Import):
                    for a in n.names:
                        m = module_ou_lever(a.name.split(".")[0], ou)
                        if m:
                            ensemble.add(m)
                elif isinstance(n, ast.ImportFrom):
                    if n.level or not n.module:
                        raise ImportIntrouvable("import relatif dans %s : non suivi par l'empreinte du juge" % ou)
                    m = module_ou_lever(n.module.split(".")[0], ou)
                    if m:
                        ensemble.add(m)
                elif isinstance(n, ast.Call) and _nom_appele(n) in _CHARGEURS:
                    cible = _argument(n, _CHARGEURS[_nom_appele(n)],
                                      "location" if _CHARGEURS[_nom_appele(n)] == 1 else "name")
                    if cible is None:
                        continue      # `spec_from_file_location(nom)` sans chemin : rien n'est chargé par chemin
                    trouves, echecs = _resoudre(racine, rel, fonction, cible, avant, arbre, 0, (rel, fonction, n))
                    for cle, position in sorted(echecs):
                        if cle not in declares:
                            raise ImportIntrouvable(
                                "chargement dynamique non résolu au site %s (%s:%d, chargeur %s appelé en %s) : ni un "
                                "nom écrit en clair, ni `trouver`, ni une déclaration de CE site dans "
                                "CHARGEMENTS_DYNAMIQUES_DU_JUGE — l'empreinte du juge n'est pas calculée"
                                % (cle, position[0], position[1], _nom_appele(n), ou))
                        sites.setdefault(cle, set()).add(position)
                        if len(sites[cle]) > 1:
                            raise ImportIntrouvable(
                                "la déclaration %s de CHARGEMENTS_DYNAMIQUES_DU_JUGE répond à %d sites (%s) : une "
                                "déclaration couvre UN site — l'empreinte du juge n'est pas calculée"
                                % (cle, len(sites[cle]), ", ".join("%s:%d" % s[:2] for s in sorted(sites[cle]))))
                        sorte, valeur = declares[cle]
                        if sorte == "hors_empreinte":
                            detail["hors_empreinte"].append((cle, valeur))
                        elif sorte == "noms_du_contrat":
                            for nom in _valeurs_du_contrat(racine, valeur):
                                m = module_ou_lever(str(nom).rpartition(".")[0].split(".")[0] or str(nom), cle)
                                if m:
                                    trouves.add(m)
                    for p in trouves:
                        if p.endswith(".py"):
                            ensemble.add(p)
                        else:
                            m = module_ou_lever(p, ou)
                            if m:
                                ensemble.add(m)
                    detail["dynamiques"].append((rel, getattr(n, "lineno", 0), sorted(trouves)))
        if ensemble == avant:
            break
    perimees = sorted(set(declares) - set(sites))
    if perimees:
        raise ImportIntrouvable("CHARGEMENTS_DYNAMIQUES_DU_JUGE déclare des sites qui n'existent plus : %s"
                                % ", ".join(perimees))
    return sorted(ensemble)


def _noeuds_avec_fonction(t):
    """Rend chaque nœud de l'arbre avec la fonction qui le contient (nom, nœud), ou (None, nœud) au niveau du module.

    ① RÔLE — Savoir dans quelle fonction un import ou un chargeur est écrit.
    ② CONTEXTE D'APPEL — `programmes_du_juge`,
    `_resoudre`.
    ③ ENTRÉE — `t` : un arbre ast.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : une liste de couples
    (nœud de fonction ou None, nœud).
    [rend: 1]
    ⑥ TRAITEMENT — parcours en profondeur ; la fonction la plus proche
    l'emporte.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — `ast.walk` ne dit pas le parent.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main (arbre fini).
    [sort: non]
    """
    import ast
    sortie, pile = [], [(None, t)]
    while pile:
        f, n = pile.pop()
        sortie.append((f, n))
        g = n if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) else f
        pile.extend((g, e) for e in ast.iter_child_nodes(n))
    return sortie


def _nom_appele(appel):
    """Rend le nom d'une fonction appelée (`a.b.c(...)` → « c », `f(...)` → « f »), ou None.
    ① RÔLE — reconnaître
    un chargeur ou un appel de fonction.
    ② CONTEXTE D'APPEL — `programmes_du_juge`, `_resoudre`.
    ③ ENTRÉE — `appel` : un nœud
    ast.Call.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — Attribute → attr,
    Name → id.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — les chargeurs s'écrivent `importlib.util.X` ou `_ilu.X`.
    ⑨ CE QUI CLOCHE — deux fonctions de même nom dans deux modules se confondent (l'empreinte s'élargit).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    import ast
    f = appel.func
    return f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else None)


def _argument(appel, position, mot):
    """Rend l'expression passée à un appel à la `position` donnée ou sous le mot-clé `mot`, ou None.
    ① RÔLE — lire
    l'argument qui désigne ce qui est chargé.
    ② CONTEXTE D'APPEL — `programmes_du_juge`, `_resoudre`.
    ③ ENTRÉE — `appel` : un
    ast.Call, `position` : un rang, `mot` : un mot-clé.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT —
    positionnel d'abord.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — un `*args` n'est pas suivi (None : le site
    n'est pas résolu, donc nommé).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    import ast
    if len(appel.args) > position and not isinstance(appel.args[position], ast.Starred):
        return appel.args[position]
    for k in appel.keywords:
        if k.arg == mot:
            return k.value
    return None


def _cle_du_site(site):
    """Rend la clé d'un site de chargement et sa position : (« fichier::fonction::appel », (fichier, ligne, colonne)).

    ① RÔLE — Nommer UN site, et non une fonction (superviseur R-759 du 04-12-2026, point ① (a)).
    ② CONTEXTE D'APPEL —
    `_resoudre`.
    ③ ENTRÉE — `site` : (fichier relatif, nœud de fonction ou None, nœud ast.Call de l'appel qui charge).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : la clé et la position.
    [rend: 2]
    ⑥ TRAITEMENT — la clé
    joint le fichier, le nom de la fonction (« <module> » hors fonction) et `ast.unparse` de l'appel ; la position
    est (fichier, ligne, colonne).
    ⑦ UNITÉ — lignes et colonnes du fichier.
    ⑧ POURQUOI — une clé « fichier::fonction »
    absorbait tout chargement ajouté plus tard dans la même fonction (mesuré : MODULE_ESPION). Le texte de l'appel,
    et non sa ligne : une retouche au-dessus du site ne périme pas la déclaration, une retouche DU site, si. Deux
    appels écrits pareil dans la même fonction ont la même clé : `programmes_du_juge` le refuse par la position.
    ⑨ CE QUI CLOCHE — `ast.unparse` normalise espaces et guillemets : deux écritures du même appel ont la même clé
    (voulu).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    import ast
    rel, fonction, appel = site
    cle = "%s::%s::%s" % (rel, fonction.name if fonction is not None else "<module>", ast.unparse(appel))
    return cle, (rel, getattr(appel, "lineno", 0), getattr(appel, "col_offset", 0))


_RECHERCHES_DU_JUGE = ("trouver", "trouver_tous")      # les deux recherches par motif de JUGE_DES_STRATEGIES


def _motifs_ecrits(appel, fonction):
    """Rend les jeux de motifs qu'un appel `trouver(base, …)` / `trouver_tous(base, …)` peut recevoir, ou None.

    ① RÔLE — Lire, sans exécuter, les motifs passés à une recherche du juge.
    ② CONTEXTE D'APPEL — `_par_la_recherche_
    du_juge`.
    ③ ENTRÉE — `appel` : le nœud ast.Call ; `fonction` : le nœud de la fonction qui le contient (ou None).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : une liste de listes de motifs (une par jeu possible), ou None
    si un motif n'est ni un texte en clair ni un nom lié par une boucle `for` sur une valeur littérale.
    [rend: 1]
    ⑥ TRAITEMENT — ① tous les motifs en clair → un seul jeu · ② un seul motif, un nom lié dans la fonction par
    `for … in <littéral>` (boucle ou compréhension), à la même place du `for` → un jeu par valeur du littéral ·
    ③ sinon None. Un mot-clé, ou rien après la base → None.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — `MESURER_LES_INDICATEURS.charger_les_briques` cherche ses briques par
    `trouver_tous(prog, debut)` dans `for sigle, debut in (("MJ", "MODULE_JUGEMENT.py"), …)` : les motifs sont écrits
    UNE fois, dans le code ; les lire là évite de les recopier (R-708). Mesuré le 04-12-2026 : sans cette lecture,
    l'analyse rattachait ce site à JUGE_DES_STRATEGIES (le nom `JS` de l'expression) et laissait TENIR_LES_POSITIONS
    et MESURER_LA_PERFORMANCE, exécutés au jugement par AFFICHER_LE_VERDICT, HORS de l'empreinte, en silence — vu par la
    contre-vérification (`fenetre_des_chargements`) sur l'épreuve J.
    ⑨ CE QUI CLOCHE — Un nom lié deux fois (deux boucles) mêle leurs valeurs (l'empreinte s'élargit).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    import ast
    motifs = appel.args[1:]
    if not motifs or appel.keywords:
        return None
    if all(isinstance(m, ast.Constant) and isinstance(m.value, str) for m in motifs):
        return [[m.value for m in motifs]]
    if len(motifs) != 1 or not isinstance(motifs[0], ast.Name) or fonction is None:
        return None
    nom, jeux = motifs[0].id, []
    for n in ast.walk(fonction):
        boucles = [n] if isinstance(n, ast.For) else (list(n.generators) if isinstance(
            n, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)) else [])
        for bcl in boucles:
            cible = bcl.target
            if isinstance(cible, ast.Name) and cible.id == nom:
                rang = None
            elif isinstance(cible, ast.Tuple) and any(isinstance(e, ast.Name) and e.id == nom for e in cible.elts):
                rang = [i for i, e in enumerate(cible.elts) if isinstance(e, ast.Name) and e.id == nom][0]
            else:
                continue
            try:
                valeurs = ast.literal_eval(bcl.iter)
            except ValueError:
                return None                 # lié par une boucle sur une valeur calculée : non suivi, donc nommé
            for v in valeurs:
                v = v if rang is None else v[rang]
                if not isinstance(v, str):
                    return None
                jeux.append([v])
    return jeux or None


def _par_la_recherche_du_juge(racine, appel, fonction, site, memoire=None):
    """Rend les fichiers qu'une recherche du juge (`trouver`, `trouver_tous`) désigne, par la fonction même du juge.

    ① RÔLE — Rattacher `trouver(base, "MODULE_STATISTIQUES")` et `trouver_tous(prog, debut)` aux fichiers que le juge
      chargera, sans recopier la règle de recherche (R-708 : deux implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `_resoudre`, sur un appel dont le nom est « trouver » ou « trouver_tous ».
    ③ ENTRÉE — `racine` ; `appel` : le nœud ast.Call ; `fonction` : la fonction qui le contient (motifs liés par une
      boucle) ; `site` : le site du chargement, pour les messages ; `memoire` : None, ou un dictionnaire propre à UN
      calcul de la fermeture (mesuré le 04-12-2026 : 56 appels à `trouver`, 2 s sur 4,4, chacun parcourant tout le
      dépôt).
    ④ CONDITIONS D'ENTRÉE — `JUGE_DES_STRATEGIES.py` voisin de ce programme.
    ⑤ SORTIE — UNE valeur : l'ensemble des chemins relatifs à la racine (« programmes/X.py »), ou None si les motifs
      ne se lisent pas (`_motifs_ecrits`) — le site n'est alors pas résolu, donc nommé plus haut.
    [rend: 1]
    ⑥ TRAITEMENT — Pour chaque jeu de motifs : `trouver` → `JUGE_DES_STRATEGIES.trouver(racine, *motifs)`, LA
      fonction que le juge appelle (la racine d'abord, puis tous les dossiers, archives/ comprise, dans l'ordre du
      disque) ; rien → ImportIntrouvable ; un fichier hors de la racine ou qui n'est pas un source « .py » (un compilé
      du cache) → ImportIntrouvable · `trouver_tous` → `JUGE_DES_STRATEGIES.trouver_tous(racine, *motifs)`, ses
      sources « .py » TOUS gardés (aucun source → ImportIntrouvable).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Superviseur R-759 du 04-12-2026 (point ①, H2) : l'analyse rattachait un nom par
      `_chemin_du_module` (programmes/ puis la racine) alors que le juge cherche par `trouver` ; un homonyme dans
      archives/ ou à la racine était chargé par le juge et absent de l'empreinte, en silence. La base passée par le
      code (premier argument) n'est pas lue : la recherche part de la RACINE, qui contient toute base plus étroite
      (`prog` = racine/programmes) — pour `trouver_tous` l'ensemble rendu est donc un SUR-ensemble (côté strict) ;
      pour `trouver`, la base est la racine dans tous les sites relevés le 04-12-2026, et la contre-vérification au
      jugement (`chargements_hors_empreinte`) attrape un écart.
    ⑨ CE QUI CLOCHE — ① Le résultat dépend de l'ordre du disque, comme celui du juge (`trouver`, ⑨ ②) : c'est le même
      calcul, sur la même racine ; un fichier ajouté ENTRE l'empreinte et le chargement n'est vu que par la
      contre-vérification. ② Le module JUGE_DES_STRATEGIES voisin est importé (le code de la racine est lu, jamais
      exécuté). ③ `trouver_tous` ne garde que les « .py » : un autre fichier ne se charge pas comme du code.
    ⑩ EFFET — Lit les noms des fichiers de la racine.
    ⑪ TERMINAISON — Rend la main ou lève.
    [sort: non]"""
    import JUGE_DES_STRATEGIES as JS          # LA règle de recherche du juge, appelée (R-708)
    jeux = _motifs_ecrits(appel, fonction)
    if jeux is None:
        return None
    if memoire is None:
        memoire = {}
    cle = _cle_du_site(site)[0]
    quoi = _nom_appele(appel)
    sortie = set()
    for motifs in jeux:
        if (quoi, tuple(motifs)) not in memoire:
            memoire[(quoi, tuple(motifs))] = (JS.trouver(racine, *motifs) if quoi == "trouver"
                                              else JS.trouver_tous(racine, *motifs))
        trouves = memoire[(quoi, tuple(motifs))]
        if quoi == "trouver":
            trouves = [] if trouves is None else [trouves]
        rels = [os.path.relpath(os.path.abspath(p), os.path.abspath(racine)).replace(os.sep, "/") for p in trouves]
        if quoi == "trouver_tous":
            rels = [r for r in rels if r.endswith(".py")]
        if not rels:
            raise ImportIntrouvable("%s(racine, %s) ne rend aucun source Python à la racine %s (site %s) : l'empreinte du "
                                    "juge n'est pas calculée" % (quoi, ", ".join(map(repr, motifs)), racine, cle))
        for rel in rels:
            if rel.startswith("../") or not rel.endswith(".py") or "/__pycache__/" in "/" + rel:
                raise ImportIntrouvable("%s(racine, %s) rend %s (site %s) : ni un source Python ni sous la racine — "
                                        "l'empreinte du juge n'est pas calculée" % (quoi, ", ".join(map(repr, motifs)),
                                                                                    rel, cle))
            sortie.add(rel)
    return sortie


def _resoudre(racine, rel, fonction, expr, connus, arbre, profondeur, site):
    """Rattache l'argument d'un chargeur aux fichiers ou modules qu'il désigne.

    ① RÔLE — Dire ce qu'un chargement dynamique charge, sans exécuter le code.
    ② CONTEXTE D'APPEL —
    `programmes_du_juge`, et elle-même (paramètre suivi jusqu'aux appels).
    ③ ENTRÉE — `racine` · `rel` : le fichier · `fonction` : le nœud de la fonction qui contient `expr` (ou None) · `expr` :
    l'expression · `connus` : les fichiers atteints (où chercher les appels) · `arbre` : la lecture des arbres ·
    `profondeur` : le nombre de renvois déjà suivis · `site` : (fichier, fonction, nœud de l'appel) — l'appel dont
    `expr` est l'argument, celui qu'un échec nomme.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : l'ensemble trouvé (chemins « …py » du dépôt, ou noms de modules) et l'ensemble des
    échecs, chacun (clé « fichier::fonction::appel », (fichier, ligne, colonne)) — le SITE où rien n'a pu être
    trouvé.
    [rend: 1 ou 2] (le garde-fou lit 1 dans `return (…) if … else (…)` : deux valeurs en vrai)
    ⑥ TRAITEMENT — ⓪ `expr` est un appel `trouver(base, "MOTIF"…)` ou `trouver_tous(…)`, ou une compréhension qui
    itère sur l'un d'eux → les fichiers que rend la fonction du juge (`_par_la_recherche_du_juge`) ; une recherche
    cachée ailleurs dans `expr` → échec · ① les textes écrits en clair dans `expr` :
    « X.py » (le dernier morceau d'un chemin) ou un nom « X » → X.py s'il existe au dépôt · ①bis `expr` appelle une
    fonction du dépôt (`trouver_module(base)`) → ses `return`, suivis dans sa portée · ② si rien : chaque nom de
    variable de `expr` — affecté dans la fonction (ou au niveau du module), ou lié par `for nom in X` (X littéral : ses
    textes ; X un nom : suivi) → ses valeurs, suivies une fois, même site ; paramètre de la fonction, paramètre étoilé
    compris (`*noms` : tous les positionnels qui suivent) → l'argument correspondant de CHAQUE appel de cette fonction
    dans les fichiers connus, chaque appel devenant le site · ③ si toujours rien : le site est un échec.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Les chargeurs du juge passent par une fonction (`charger_module(chemin, nom)`,
    `_module(nom)`) : suivre le paramètre jusqu'à ses appels rattache chaque appel à son fichier, sans liste écrite.
    L'échec nomme un SITE, pas une fonction : une déclaration ne peut couvrir qu'un appel (superviseur R-759 du
    04-12-2026, point ① (a)).
    ⑨ CE QUI CLOCHE — ① Profondeur bornée à 3 renvois : au-delà, échec nommé. ② Un texte en clair trouvé dispense de
    suivre les variables de la même expression (`os.path.join(base, "programmes", "X.py")`) ; de même une variable
    affectée qui donne un fichier dispense de suivre les paramètres voisins. Un texte en clair se rattache par
    `_chemin_du_module` (programmes/ puis la racine), pas par le chemin que l'expression construit. ③ Un appel `X.f(...)`
    de même nom dans un autre module compte (élargit) ; un appel `f(...)` d'un autre module ne compte que s'il importe
    `f` de ce fichier ; un alias (`import … as`, `f = JS.charger_module`) n'est PAS suivi — la contre-vérification
    au jugement l'attrape. ④ Un paramètre dont la fonction n'est appelée nulle part dans les fichiers atteints est un
    échec nommé (rappel, `getattr`), jamais « rien n'est chargé ».
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main (profondeur bornée).
    [sort: non]
    """
    import ast
    trouves, echecs = set(), set()
    ici = _cle_du_site(site)
    recherche = expr if isinstance(expr, ast.Call) and _nom_appele(expr) in _RECHERCHES_DU_JUGE else None
    if isinstance(expr, (ast.ListComp, ast.SetComp, ast.GeneratorExp)):
        # `[p for p in trouver_tous(base, motif) if …]` : la recherche est l'itérable de la compréhension
        iters = [g.iter for g in expr.generators if isinstance(g.iter, ast.Call)
                 and _nom_appele(g.iter) in _RECHERCHES_DU_JUGE]
        recherche = iters[0] if len(iters) == 1 and len(expr.generators) == 1 else None
    if recherche is not None:
        p = _par_la_recherche_du_juge(racine, recherche, fonction, site, getattr(arbre, "memoire_de_trouver", None))
        return (p, echecs) if p is not None else (trouves, {ici})
    if any(isinstance(n, ast.Call) and _nom_appele(n) in _RECHERCHES_DU_JUGE for n in ast.walk(expr)):
        return trouves, {ici}           # une recherche dans une forme non suivie : nommée, jamais devinée par ses textes
    for n in ast.walk(expr):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            b = n.value.replace("\\", "/").rsplit("/", 1)[-1]
            if _RE_FICHIER.fullmatch(b) and _chemin_du_module(racine, b[:-3]):
                trouves.add(_chemin_du_module(racine, b[:-3]))
            elif _RE_NOM.fullmatch(b) and _chemin_du_module(racine, b):
                trouves.add(_chemin_du_module(racine, b))
            elif _RE_NOM.fullmatch(b) and isinstance(expr, ast.Constant) and _hors_du_depot(b):
                trouves.add(b)
    if trouves:
        return trouves, echecs
    if profondeur >= 3:
        return trouves, {ici}
    if isinstance(expr, ast.Call) and _nom_appele(expr) is not None:
        # UN APPEL À UNE FONCTION DU DÉPÔT QUI REND LE CHEMIN (`charger_module_positions(trouver_module(base))`) : ses
        # `return` sont suivis, dans sa portée ; une fonction homonyme de chaque fichier atteint compte (élargit)
        for autre in sorted(connus):
            for f2 in arbre(autre).body:
                if not (isinstance(f2, ast.FunctionDef) and f2.name == _nom_appele(expr)):
                    continue
                if isinstance(expr.func, ast.Name) and autre != rel and \
                        (autre.rsplit("/", 1)[-1][:-3], f2.name) not in arbre(rel, "importes"):
                    continue          # un homonyme d'un autre module, que ce fichier n'importe pas
                for r in _retours(f2):
                    t, _e = _resoudre(racine, autre, f2, r, connus, arbre, profondeur + 1, site)
                    trouves |= t
        if trouves:
            return trouves, echecs
    noms = sorted({n.id for n in ast.walk(expr) if isinstance(n, ast.Name)})
    suivi_par_les_appels = False
    portee = fonction if fonction is not None else arbre(rel)
    parametres = []
    if fonction is not None:
        a = fonction.args
        parametres = [x.arg for x in a.posonlyargs + a.args] + [x.arg for x in a.kwonlyargs] + (
            [a.vararg.arg] if a.vararg is not None else [])
    for nom in noms:
        valeurs = []
        for lieu in ([portee] + ([arbre(rel)] if fonction is not None else [])):
            corps = ast.walk(lieu) if lieu is portee else (x for x in lieu.body)
            for s in corps:
                if isinstance(s, ast.Assign) and any(nom in {t.id for t in ast.walk(c) if isinstance(t, ast.Name)}
                                                     for c in s.targets):
                    valeurs.append(s.value)
                elif isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name) and s.target.id == nom \
                        and s.value is not None:
                    valeurs.append(s.value)
                elif lieu is portee and isinstance(s, (ast.For, ast.comprehension)) and nom in {
                        x.id for x in ast.walk(s.target) if isinstance(x, ast.Name)}:
                    # un nom lié par `for nom in X` : X littéral → ses textes ; X un nom → suivi comme une valeur
                    # (`for _n in noms`, `noms` paramètre étoilé : ses appels) ; sinon muet
                    try:
                        valeurs.extend(ast.Constant(value=v) for v in _textes_d_un_litteral(ast.literal_eval(s.iter)))
                    except ValueError:
                        if isinstance(s.iter, ast.Name):
                            valeurs.append(s.iter)
        for v in valeurs:
            t, _e = _resoudre(racine, rel, fonction, v, connus, arbre, profondeur + 1, site)
            trouves |= t          # une valeur affectée muette n'est pas un échec : le site entier l'est, plus bas
    if trouves:
        return trouves, echecs        # une variable affectée a donné le fichier : les paramètres voisins (un dossier) ne
                                      # sont pas suivis (`os.path.join(racine, CONTRAT)`)
    for nom in noms:
        if nom in parametres and fonction is not None:
            positionnels = [x.arg for x in fonction.args.posonlyargs + fonction.args.args]
            rang = positionnels.index(nom) if nom in positionnels else 10 ** 6
            etoile = fonction.args.vararg is not None and nom == fonction.args.vararg.arg
            module_de_rel = rel.rsplit("/", 1)[-1][:-3]
            appels = 0
            for autre in sorted(connus):
                importe_le_nom = (module_de_rel, fonction.name) in arbre(autre, "importes")
                for f2, n2 in arbre(autre, True):
                    if not (isinstance(n2, ast.Call) and _nom_appele(n2) == fonction.name):
                        continue
                    if isinstance(n2.func, ast.Name) and autre != rel and not importe_le_nom:
                        continue      # un homonyme d'un autre module, qui n'importe pas cette fonction
                    appels += 1
                    la = (autre, f2, n2)
                    # un paramètre étoilé (`*noms`) reçoit tous les positionnels qui suivent les nommés ; un `*x` passé
                    # à l'appel n'est pas suivi (échec nommé)
                    args = ([x for x in n2.args[len(positionnels):]] if etoile else [_argument(n2, rang, nom)])
                    if not args or any(x is None or isinstance(x, ast.Starred) for x in args):
                        echecs.add(_cle_du_site(la))
                        continue
                    for arg in args:
                        t, e = _resoudre(racine, autre, f2, arg, connus, arbre, profondeur + 1, la)
                        trouves |= t
                        echecs |= e
                        if not t and not e:
                            echecs.add(_cle_du_site(la))
            suivi_par_les_appels = True
            if not appels:
                echecs.add(ici)       # aucun appel vu (fonction passée en rappel, appelée par getattr…) : nommé
    if not trouves and not suivi_par_les_appels:
        echecs.add(ici)
    return trouves, echecs


def _retours(fonction):
    """Rend les expressions des `return` d'une fonction, hors fonctions imbriquées.
    ① RÔLE — suivre ce qu'une fonction
    du dépôt rend.
    ② CONTEXTE D'APPEL — `_resoudre`.
    ③ ENTRÉE — `fonction` : un nœud de fonction.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste des expressions.
    [rend: 1]
    ⑥ TRAITEMENT — parcours qui ne descend pas dans une
    autre fonction ni une lambda.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — `TENIR_LES_POSITIONS.trouver_module` rend le chemin du
    module des positions par `return p` (mesuré le 04-12-2026).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main (arbre fini).
    [sort: non]"""
    import ast
    sortie, pile = [], list(ast.iter_child_nodes(fonction))
    while pile:
        n = pile.pop()
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            continue
        if isinstance(n, ast.Return) and n.value is not None:
            sortie.append(n.value)
        pile.extend(ast.iter_child_nodes(n))
    return sortie


def _textes_d_un_litteral(valeur):
    """Rend tous les textes d'une valeur littérale (tuple, liste, imbriqués).
    ① RÔLE — les valeurs d'un `for x in
    (…)` écrit en clair.
    ② CONTEXTE D'APPEL — `_resoudre`.
    ③ ENTRÉE — `valeur` : une valeur de `ast.literal_eval`.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste des textes, à plat.
    [rend: 1]
    ⑥ TRAITEMENT — parcours.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — une boucle sur des couples (`for sigle, debut in ((…), …)`) lie chaque nom à une place :
    tous les textes sont gardés (l'empreinte s'élargit plutôt que de se taire).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main (valeur finie).
    [sort: non]"""
    if isinstance(valeur, str):
        return [valeur]
    if isinstance(valeur, (tuple, list, set, frozenset)):
        return [x for v in valeur for x in _textes_d_un_litteral(v)]
    return []


def _chargements_declares(racine):
    """Rend CHARGEMENTS_DYNAMIQUES_DU_JUGE tel que la racine l'écrit, lu par analyse et jamais exécuté.

    ① RÔLE — Lire les seuls chargements que l'analyse ne sait pas rattacher, déclarés au contrat.
    ② CONTEXTE D'APPEL —
    `programmes_du_juge`.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — programmes/CONTRATS_DES_FICHIERS.py existe.
    ⑤ SORTIE — UNE valeur : {clé « fichier::fonction » : (sorte, valeur)}.
    [rend: 1]
    ⑥ TRAITEMENT — `_valeurs_du_contrat`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Lire la racine jugée, pas le programme qui tourne : c'est son code qu'on photographie.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève ImportIntrouvable.
    [sort: non]"""
    brut = _valeurs_du_contrat(racine, "CHARGEMENTS_DYNAMIQUES_DU_JUGE", dictionnaire=True)
    sortie = {}
    for cle, (sorte, valeur) in brut.items():
        if sorte not in ("hors_empreinte", "noms_du_contrat"):    # « modules » (un nom écrit à la main) n'existe plus
            raise ImportIntrouvable("CHARGEMENTS_DYNAMIQUES_DU_JUGE[%r] : sorte inconnue %r" % (cle, sorte))
        sortie[cle] = (sorte, valeur)
    return sortie


def _valeurs_du_contrat(racine, nom, dictionnaire=False):
    """Rend la valeur littérale d'un nom du contrat de la racine (les valeurs d'un dictionnaire, ou le dictionnaire).

    ① RÔLE — Lire une constante de programmes/CONTRATS_DES_FICHIERS.py de la racine sans l'exécuter.
    ② CONTEXTE D'APPEL — `_chargements_declares` ; `programmes_du_juge` (sorte « noms_du_contrat », MESUREURS_DU_JUGE).
    ③ ENTRÉE — `racine`, `nom`, `dictionnaire` (rendre le dictionnaire entier).
    ④ CONDITIONS D'ENTRÉE — le nom est
    affecté au niveau du module par une valeur littérale.
    ⑤ SORTIE — UNE valeur : le dictionnaire, ou la liste de ses
    valeurs non None (d'une liste ou d'un tuple : ses éléments).
    [rend: 1]
    ⑥ TRAITEMENT — ast + literal_eval ; la
    dernière affectation fait foi.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — voir `_chargements_declares`.
    ⑨ CE QUI CLOCHE — une
    valeur calculée (non littérale) lève.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ou lève
    ImportIntrouvable.
    [sort: non]"""
    import ast
    chemin = os.path.join(racine, "programmes", "CONTRATS_DES_FICHIERS.py")
    if not os.path.isfile(chemin):
        raise ImportIntrouvable("programmes/CONTRATS_DES_FICHIERS.py absent de la racine %s : %s n'est pas lisible, "
                                "l'empreinte du juge n'est pas calculée" % (racine, nom))
    with open(chemin, encoding="utf-8-sig") as f:
        t = ast.parse(f.read())
    valeur, vu = None, False
    for s in t.body:
        if isinstance(s, ast.Assign) and any(isinstance(c, ast.Name) and c.id == nom for c in s.targets):
            try:
                valeur, vu = ast.literal_eval(s.value), True
            except ValueError:
                raise ImportIntrouvable("%s du contrat n'est pas une valeur littérale" % nom)
    if not vu:
        raise ImportIntrouvable("%s absent de programmes/CONTRATS_DES_FICHIERS.py de la racine %s" % (nom, racine))
    if dictionnaire:
        return dict(valeur)
    vals = valeur.values() if isinstance(valeur, dict) else valeur
    return [v for v in vals if v is not None]


def empreintes_du_code(racine, chemin_signal):
    """Rend l'empreinte, sans ses textes, du code de TOUS les programmes du juge et celle du module de signal d'une fiche.

    ① RÔLE — Remplir `empreinte_code_juge` et `empreinte_code_signal` (contrat : « la règle figée : l'empreinte du code
      du juge… et celle du code du signal (sans ses textes) »). L'empreinte du juge couvre TOUS les fichiers que rend
      `programmes_du_juge` : la fermeture des imports des trois racines `CONTRATS_DES_FICHIERS.PROGRAMMES_DU_JUGE`
      (A-1198, complétée par A-1257).
    ② CONTEXTE D'APPEL — `preparer_une_declaration` (l'écrivain) et `lire_la_declaration` (le lecteur, qui la
      recalcule au moment du regard) ; `JUGER_UNE_FICHE` (affichage du verdict) ; les épreuves B3, B du bloc 5A, J,
      M1JUGE et EMPREINTE_DU_JUGE.
    ③ ENTRÉE — `racine` · `chemin_signal` : la case `module_signal` de la fiche, relative à la racine.
    ④ CONDITIONS D'ENTRÉE — `<racine>/emp.py`, chaque fichier de `programmes_du_juge(racine)` et le signal existent.
    ⑤ SORTIE — DEUX valeurs : l'empreinte du juge et celle du signal, 16 caractères hexadécimaux chacune.
      [rend: 2]
    ⑥ TRAITEMENT — ① charger `emp.py` de la racine · ② `programmes_du_juge(racine)` : la liste triée · ③ pour chaque
      fichier, dans cet ordre : « chemin=empreinte » (`emp.empreinte`, code sans textes) · ④ l'empreinte du juge = les
      seize premiers caractères du sha256 de ces lignes jointes par un saut de ligne, précédées de l'étiquette
      « juge-v3 » · ⑤ l'empreinte du signal = `emp.empreinte` du module de signal.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 03-12-2026 à 08h27 (A-1198) : sans les programmes du juge, « on pourrait
      modifier le calcul du verdict après la déclaration » sans que cela se voie. Décision de Jean-Luc du 04-12-2026 à
      20h20 (A-1257, « 1 » à « La photo couvre automatiquement tous les programmes que le juge utilise ») : le trou R4-3
      du RELU de Cowork du 04-12-2026 — MODULE_SHARPE_DEGONFLE, MODULE_SURAPPRENTISSAGE, MODULE_COURBE_DU_COMPTE, que
      le juge appelle, n'étaient pas photographiés. La liste vient d'une seule source, `programmes_du_juge` (R-708).
      `emp.py` est la seule définition de l'empreinte d'un fichier (R-708). Sans les textes : une fiche explicative
      corrigée ne change pas la règle. L'étiquette « juge-v3 » est dans le texte haché : une empreinte d'une forme
      ancienne (« juge-v2 », trois programmes ; ou JUGE_DES_STRATEGIES seul) ne peut pas être prise pour la nouvelle.
    ⑨ CE QUI CLOCHE — ① Toute déclaration écrite avant ce changement porte l'empreinte d'une forme ancienne : à la
      lecture, `lire_la_declaration` la rend NON JUGEABLE, champ `empreinte_code_juge` (« le code a changé depuis la
      déclaration ») — attendu : la dernière D1BIS d'IND-001-RETEST est à refaire, une fois, après l'intégration des
      autres branches. ② Plus de fichiers couverts = plus de changements qui rendent une déclaration NON JUGEABLE :
      toucher à n'importe lequel des fichiers de la fermeture entre déclaration et verdict l'invalide (voulu). ③ Les
      limites de la fermeture sont celles de `programmes_du_juge` (⑨). ④ Environ une seconde par appel (deux
      analyses de chaque fichier), mesuré le 04-12-2026.
    ⑩ EFFET — Lit les fichiers de la fermeture, `emp.py` et le module de signal.
    ⑪ TERMINAISON — Rend la main ; lève FileNotFoundError si un fichier manque, ImportIntrouvable (une ValueError) si
      la fermeture ne se calcule pas. Aucun appel ne boucle.
      [sort: non]
    """
    import hashlib
    import importlib.util
    spec = importlib.util.spec_from_file_location("emp_de_la_racine", os.path.join(racine, "emp.py"))
    emp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(emp)
    lignes = []
    for chemin in programmes_du_juge(racine):
        with open(os.path.join(racine, chemin), encoding="utf-8") as f:
            lignes.append("%s=%s" % (chemin, emp.empreinte(f.read())))
    juge = hashlib.sha256(("juge-v3\n" + "\n".join(lignes)).encode("utf-8")).hexdigest()[:16]
    with open(os.path.join(racine, chemin_signal), encoding="utf-8") as f:
        signal = emp.empreinte(f.read())
    return juge, signal


_FENETRES = []          # les relevés ouverts par `fenetre_des_chargements` (une pile : les fenêtres s'emboîtent)
_CROCHET = {"pose": False, "dedans": False}
_RE_PYTHON = re.compile(r"python[0-9.]*(\.exe)?$", re.IGNORECASE)


def _crochet_des_chargements(evenement, args):
    """Le crochet d'audit de Python (`sys.addaudithook`) : relève, pendant une fenêtre ouverte, ce qui s'exécute.

    ① RÔLE — Voir les fichiers RÉELLEMENT chargés au jugement, quelle que soit la façon de les charger (point ① (c) du
      superviseur R-759 du 04-12-2026).
    ② CONTEXTE D'APPEL — Python lui-même, à chaque événement d'audit du processus,
      après `fenetre_des_chargements` (posé une fois).
    ③ ENTRÉE — `evenement`, `args` : ceux de l'audit de Python.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — aucune valeur.
    [rend: rien]
    ⑥ TRAITEMENT — Rien si aucune fenêtre n'est ouverte. Sinon : « exec » → le fichier du code exécuté
      (`co_filename`) ; « open » d'un « .pyc » → le source dont il est le cache (`source_from_cache`), ou le « .pyc »
      lui-même si ce source n'existe pas ; « subprocess.Popen » d'un exécutable Python → noté comme processus enfant.
      Chaque chemin est ramené, s'il est sous une des racines de la fenêtre, à un chemin relatif ; le reste (la
      bibliothèque standard, numpy) est ignoré.
    ⑦ UNITÉ — Des chemins relatifs à la racine.
    ⑧ POURQUOI — L'événement « exec » est levé par CHAQUE exécution d'un
      module (import ordinaire, `exec_module` de `charger_module`, `runpy.run_path`), sous n'importe quel nom ou
      alias : c'est la seule source qui ne dépend pas de la façon d'écrire le chargement (mesuré le 04-12-2026 sous
      Python 3.13 : import, `spec_from_file_location`, `run_path` lèvent « exec » ; un module déjà en cache, non).
    ⑨ CE QUI CLOCHE — ① Un crochet d'audit ne se retire pas : il reste posé, muet hors fenêtre. ② Une erreur dans le
      crochet est GARDÉE dans le relevé (« erreurs ») et rend la contre-vérification négative — jamais avalée.
    ⑩ EFFET — Écrit dans les relevés ouverts.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    if not _FENETRES or _CROCHET["dedans"] or evenement not in ("exec", "open", "subprocess.Popen"):
        return
    _CROCHET["dedans"] = True
    try:
        if evenement == "subprocess.Popen":
            programme = os.path.basename(str(args[0] or (list(args[1])[:1] or [""])[0]))
            if _RE_PYTHON.search(programme) or os.path.realpath(str(args[0] or "")) == os.path.realpath(sys.executable):
                for releve in _FENETRES:
                    releve["enfants"].append(" ".join(map(str, list(args[1]))))
            return
        if evenement == "exec":
            chemin = getattr(args[0], "co_filename", None)
        else:
            chemin = args[0] if isinstance(args[0], str) else None
            if not chemin or not chemin.endswith(".pyc"):
                return
            import importlib.util
            try:
                source = importlib.util.source_from_cache(chemin)
                chemin = source if os.path.isfile(source) else chemin
            except ValueError:
                pass                    # un « .pyc » hors de __pycache__ : relevé tel quel
        if not chemin or chemin.startswith("<"):
            return                      # code écrit en texte (`exec("…")`) : sans fichier, hors de portée (⑨ de la fenêtre)
        reel = os.path.realpath(os.path.abspath(chemin))
        for releve in _FENETRES:
            for racine in releve["racines"]:
                if reel.startswith(racine + os.sep):
                    releve["executes"].add(os.path.relpath(reel, racine).replace(os.sep, "/"))
                    break
    except Exception as e:  # noqa: BLE001 — gardée, jamais avalée (⑨ ②)
        for releve in _FENETRES:
            releve["erreurs"].append("%s: %s" % (type(e).__name__, e))
    finally:
        _CROCHET["dedans"] = False


class fenetre_des_chargements:
    """Ouvre, le temps d'un `with`, le relevé des fichiers réellement chargés par le processus.

    ① RÔLE — La contre-vérification au moment du jugement (point ① (c) du superviseur R-759 du 04-12-2026) : la
      porte du juge (`JUGER_UNE_FICHE.juger_une_fiche`, `juger_un_envoi`) juge DANS cette fenêtre, puis confronte le
      relevé à l'empreinte par `chargements_hors_empreinte`.
    ② CONTEXTE D'APPEL — `with D.fenetre_des_chargements(racine) as releve:` ; l'épreuve EMPREINTE_DU_JUGE (E8).
    ③ ENTRÉE — `racine` : la racine jugée. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — `__enter__` rend UNE valeur, le relevé : {« racines » : (la racine jugée, le dépôt du code qui tourne),
      « executes » : {chemins relatifs}, « enfants » : [lignes de commande de processus Python lancés],
      « erreurs » : [erreurs du crochet]}. [rend: 1]
    ⑥ TRAITEMENT — poser une fois le crochet `_crochet_des_chargements` ; empiler le relevé ; le dépiler à la sortie,
      exception ou non.
    ⑦ UNITÉ — —. ⑧ POURQUOI — L'analyse statique (`programmes_du_juge`) ne voit pas un chargement écrit sous un alias
      (`from JUGE_DES_STRATEGIES import charger_module as _cm`), un chargeur rangé dans une variable
      (`f = JS.charger_module`), un `trouver` sur une autre base, ni un homonyme apparu entre l'empreinte et le
      chargement : le relevé de ce qui s'exécute les voit tous (mesuré, épreuve E8). Les DEUX racines sont relevées :
      celle qu'on juge et celle du code qui tourne (`ICI/..`), qui ne sont pas toujours la même (une épreuve joue un
      dépôt fabriqué).
    ⑨ CE QUI CLOCHE — CE QUE LA FENÊTRE NE VOIT PAS : ① un module du dépôt DÉJÀ chargé dans le processus avant la
      fenêtre et repris du cache (`sys.modules`) par un chargement dynamique — aucun événement « exec » ; ② du code
      écrit en texte puis exécuté (`exec(open(f).read())`) : « exec » sans fichier ; ③ ce que charge un processus
      ENFANT : il n'est que NOTÉ (« enfants »), et `chargements_hors_empreinte` le compte hors empreinte — le côté
      strict ; ④ un fil d'exécution (thread) d'un autre travail du même processus pendant la fenêtre serait relevé
      avec le jugement (le côté strict).
    ⑩ EFFET — Pose un crochet d'audit au processus (une fois, irréversible, muet hors fenêtre).
    ⑪ TERMINAISON — Rend la main. [sort: non]"""

    def __init__(self, racine):
        """Garde la racine.
        ① RÔLE — préparer la fenêtre.
        ② CONTEXTE D'APPEL — `with`.
        ③ ENTRÉE — `self` · `racine`.
        ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — aucune valeur.
        [rend: rien]
        ⑥ TRAITEMENT — les deux racines, en chemins
        réels.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        racines = [os.path.realpath(os.path.abspath(racine)), os.path.realpath(os.path.dirname(ICI))]
        self.releve = {"racines": tuple(dict.fromkeys(racines)), "executes": set(), "enfants": [], "erreurs": []}

    def __enter__(self):
        """Ouvre la fenêtre.
        ① RÔLE — commencer le relevé.
        ② CONTEXTE D'APPEL — `with`.
        ③ ENTRÉE — `self` (la fenêtre), rien d'autre.
        ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur : le relevé.
        [rend: 1]
        ⑥ TRAITEMENT — poser le crochet
        une fois, empiler.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — le crochet.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        if not _CROCHET["pose"]:
            sys.addaudithook(_crochet_des_chargements)
            _CROCHET["pose"] = True
        _FENETRES.append(self.releve)
        return self.releve

    def __exit__(self, *_exc):
        """Ferme la fenêtre.
        ① RÔLE — finir le relevé.
        ② CONTEXTE D'APPEL — `with`.
        ③ ENTRÉE — `self` · `*_exc` : l'exception éventuelle.
        ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur : False (l'exception continue).
        [rend: 1]
        ⑥ TRAITEMENT —
        dépiler.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — —.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        if self.releve in _FENETRES:
            _FENETRES.remove(self.releve)
        return False


def chargements_hors_empreinte(racine, releve, modules_signal=()):
    """Rend ce qui a été chargé au jugement HORS de l'empreinte du juge : la liste vide si tout y est.

    ① RÔLE — Comparer les fichiers RÉELLEMENT chargés (relevé de `fenetre_des_chargements`) à la liste de l'empreinte
      (`programmes_du_juge`) : un fichier qui en sort rend le jugement NON JUGEABLE (point ① (c) du superviseur R-759
      du 04-12-2026 : « la seule propriété qui ferme d'un coup H1, H2 et le ③ »).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._contre_verifier_les_chargements`, après la grille, dans la fenêtre ;
      l'épreuve EMPREINTE_DU_JUGE (E8).
    ③ ENTRÉE — `racine` · `releve` : le relevé · `modules_signal` : les cases `module_signal` des fiches jugées
      (relatives à la racine), couvertes par `empreinte_code_signal`.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste triée des écarts, en phrases (« programmes/X.py », « processus Python enfant :
      … », « fermeture non calculable : … », « crochet : … »). Vide = rien n'est sorti de l'empreinte.
    [rend: 1]
    ⑥ TRAITEMENT — ① la fermeture (`programmes_du_juge`) plus les modules de signal ; une fermeture qui ne se calcule
      pas est un écart · ② chaque fichier exécuté hors de cet ensemble · ③ chaque processus Python enfant · ④ chaque
      erreur du crochet.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu se faire ne rend jamais « tout va bien » ; d'où le
      compte des enfants et des erreurs comme écarts.
    ⑨ CE QUI CLOCHE — ① Ce que la fenêtre ne voit pas (⑨ de `fenetre_des_chargements`) ne sort pas ici. ② Les imports
      du MODULE DE SIGNAL qui ne sont pas dans la fermeture du juge sortent (le côté strict : l'empreinte du signal ne
      couvre que son fichier). ③ La fermeture est recalculée ici, après le jeu : un fichier ajouté au dépôt PENDANT le
      jugement est confronté à la fermeture d'après.
    ⑩ EFFET — Lit les fichiers de la fermeture.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    ecarts = []
    try:
        liste = set(programmes_du_juge(racine))
    except (ValueError, OSError, SyntaxError) as e:
        return ["fermeture non calculable : %s: %s" % (type(e).__name__, e)]
    liste |= {m.strip().replace(os.sep, "/") for m in modules_signal if m and m.strip()}
    ecarts += sorted(f for f in releve["executes"] if f not in liste)
    ecarts += ["processus Python enfant (ses chargements ne sont pas vus) : %s" % c for c in releve["enfants"]]
    ecarts += ["crochet : %s" % e for e in releve["erreurs"]]
    return ecarts


def defauts_par_champ(ligne):
    """Nomme, champ par champ, ce qui empêche une ligne d'être une déclaration datée complète et bien formée.

    ① RÔLE — LA définition, en un seul endroit, d'un champ « en défaut » : l'écrivain (`defauts_d_une_declaration`,
      donc `ajouter_une_declaration` et `preparer_une_declaration`) et le lecteur (`lire_la_declaration`) l'appellent
      tous deux, pour qu'une ligne refusée à l'écriture le soit aussi à la lecture, et inversement (R-708 : deux
      implémentations d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `defauts_d_une_declaration` ; `lire_la_declaration`. Mission B3 du plan V7, 11-11-2026.
    ③ ENTRÉE — `ligne` : un dictionnaire {champ : texte}, ou None (aucune déclaration).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un dictionnaire {champ de DECLARATION_DATEE : raison}, dans l'ordre du contrat ; vide si
      la ligne est complète et bien formée. None rend chaque champ exigé avec la raison « aucune déclaration ».
      Exemple : une ligne dont `lignee` est vide et `parametres_libres` vaut « deux » rend {"lignee": "vide",
      "parametres_libres": "« deux » n'est pas un entier ≥ 0"}.
      [rend: 1]
    ⑥ TRAITEMENT — ① les champs manquants, par `CONTRATS_DES_FICHIERS.champs_de_la_declaration_manquants` (la seule
      définition de « manquant » ; `cas` hors de CAS_DE_LA_LOI y compte) · ② `date_declaration` lisible AVEC son
      décalage · ③ `reglages` objet JSON · ④ `parametres_libres` entier ≥ 0, en chiffres · ⑤ `date_regle_univers`
      AAAA-MM-JJ, et pas postérieure au jour de `date_declaration` · ⑥ aucune case ne contient de saut de ligne.
      Un champ manquant garde la raison « vide » et n'est pas contrôlé plus loin.
    ⑦ UNITÉ — Des noms de champs et des phrases.
    ⑧ POURQUOI — R-505 ① : « Exiger la déclaration datée, écrite avant le regard, sinon rendre NON JUGEABLE en
      nommant le champ qui manque ». Une case remplie de travers (« deux » réglages libres, une règle d'univers datée
      après la déclaration qui la fixe) n'est pas plus une déclaration qu'une case vide : la lecture la plus stricte
      la traite comme un champ en défaut (lecture de la mission B3, à confirmer par Jean-Luc ; la règle la plus
      stricte prime). Un saut de ligne casserait le compte par lignes du fichier.
    ⑨ CE QUI CLOCHE — ① Le SENS d'une case remplie n'est pas jugé (une hypothèse d'un mot passe) : c'est le travail
      du relecteur des déclarations. ② `annees_d_examen` et `epoques` ne sont pas lues ici : `MODULE_JUGEMENT.
      lire_les_epoques` les lit et rend « NON JUGEABLE — annees_d_examen / epoques » ; les relire ici en ferait une
      seconde lecture (R-708). ③ `temoins` n'est pas contrôlé : `JUGE_DES_STRATEGIES.k_a_la_date` n'admet que
      « aucun » ou un entier, le contrat dit « les témoins déclarés » — question laissée au Chat (note B3).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import re
    from datetime import date
    if ligne is None:
        return {c: "aucune déclaration" for c in C.champs_de_la_declaration_manquants(None)}
    defauts = {}
    for c in C.champs_de_la_declaration_manquants(ligne):
        defauts[c] = "vide" if not (ligne.get(c) or "").strip() else "%r hors de %s" % (ligne.get(c), C.CAS_DE_LA_LOI)
    jour = None
    if "date_declaration" not in defauts:
        try:
            d = datetime.fromisoformat(ligne["date_declaration"].strip())
            if d.tzinfo is None:
                defauts["date_declaration"] = "sans décalage horaire"
            else:
                jour = d.date()
        except ValueError:
            defauts["date_declaration"] = "illisible : %r" % ligne["date_declaration"]
    if "reglages" not in defauts:
        try:
            if not isinstance(json.loads(ligne["reglages"]), dict):
                defauts["reglages"] = "pas un objet JSON"
        except ValueError:
            defauts["reglages"] = "JSON illisible"
    if "parametres_libres" not in defauts and not re.fullmatch(r"[0-9]+", ligne["parametres_libres"].strip()):
        defauts["parametres_libres"] = "%r n'est pas un entier ≥ 0" % ligne["parametres_libres"]
    if "date_regle_univers" not in defauts:
        try:
            du = date.fromisoformat(ligne["date_regle_univers"].strip())
            if jour is not None and du > jour:
                defauts["date_regle_univers"] = ("%s, postérieure à la déclaration du %s : la règle d'univers n'était "
                                                 "pas écrite quand la déclaration l'a fixée" % (du, jour))
        except ValueError:
            defauts["date_regle_univers"] = "illisible : %r (attendu AAAA-MM-JJ)" % ligne["date_regle_univers"]
    for c in C.DECLARATION_DATEE:
        v = ligne.get(c)
        if c not in defauts and v is not None and ("\n" in str(v) or "\r" in str(v)):
            defauts[c] = "saut de ligne dans la case"
    return {c: defauts[c] for c in C.DECLARATION_DATEE if c in defauts}


def defauts_d_une_declaration(ligne):
    """Nomme tout ce qui empêche une ligne d'entrer au fichier des déclarations.

    ① RÔLE — Le contrôle d'une ligne AVANT de l'écrire.
    ② CONTEXTE D'APPEL — `ajouter_une_declaration`, `preparer_une_declaration`, `main`.
    ③ ENTRÉE — `ligne` : un dictionnaire {champ : texte}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des défauts (phrases), vide si la ligne entre.
      [rend: 1]
    ⑥ TRAITEMENT — ① champs hors contrat · ② les champs manquants, en une phrase « champ(s) manquant(s) : … » ·
      ③ chaque autre défaut de `defauts_par_champ`, « champ : raison ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une ligne incomplète rendrait la fiche NON JUGEABLE au moment du regard, trop tard pour la réparer
      sans la dater après lui. La définition du défaut vit dans `defauts_par_champ`, partagée avec la lecture.
    ⑨ CE QUI CLOCHE — Ceux de `defauts_par_champ`.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    defauts = []
    hors = [c for c in ligne if c not in C.DECLARATION_DATEE]
    if hors:
        defauts.append("champ(s) hors contrat DECLARATION_DATEE : " + ", ".join(hors))
    par_champ = defauts_par_champ(ligne)
    vides = [c for c, r in par_champ.items() if r == "vide" or c in C.champs_de_la_declaration_manquants(ligne)]
    if vides:
        defauts.append("champ(s) manquant(s) : " + ", ".join(vides))
    defauts += ["%s : %s" % (c, r) for c, r in par_champ.items() if c not in vides]
    return defauts


def ligne_csv_de_la_declaration(ligne):
    """Rend les octets de la ligne CSV d'une déclaration, telle que le fichier la porte.

    ① RÔLE — UNE façon d'écrire une déclaration en CSV : l'écriture (`ajouter_une_declaration`) et l'empreinte de la
      déclaration (`lire_la_declaration`, clé « empreinte » de VERDICT.declaration) l'emploient toutes deux.
    ② CONTEXTE D'APPEL — `ajouter_une_declaration`, `lire_la_declaration`.
    ③ ENTRÉE — `ligne` : un dictionnaire {champ : texte} ; un champ absent s'écrit vide.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : des octets UTF-8 finis par « \\n ».
      [rend: 1]
    ⑥ TRAITEMENT — `csv.DictWriter` aux champs de DECLARATION_DATEE, fin de ligne « \\n » ; une ligne SANS repère du
      soir (case absente ou vide) s'écrit sur les champs d'AVANT le repère (DECLARATION_DATEE_AVANT_LE_REPERE), sans la
      case (10-12-2026).
    ⑦ UNITÉ — Des octets.
    ⑧ POURQUOI — R-708 : une empreinte calculée sur une autre écriture que celle du fichier divergerait. L'ANCIENNE
      ÉCRITURE POUR UNE LIGNE SANS REPÈRE (superviseur R-759 du 10-12-2026 sur 3be37c850 ; R-727, ce qui est décidé ne
      s'écrase jamais) : la case `repere_du_soir` ajoutée au contrat (décision de Jean-Luc A-1374, 10-12-2026 12h55)
      changeait l'empreinte des 7 déclarations déjà écrites (mesuré : 770d988554b4c681 devenu 4eecfda9f2bbaa90 pour la
      première), alors que leur contenu n'a pas changé ; écrites sans la case, elles gardent leur empreinte d'origine.
    ⑨ CE QUI CLOCHE — Une ligne écrite à la main avec d'autres guillemets a une autre empreinte que sa réécriture ici :
      l'empreinte est celle du CONTENU des cases, pas des octets du fichier.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    champs = C.DECLARATION_DATEE if (ligne.get("repere_du_soir") or "").strip() else C.DECLARATION_DATEE_AVANT_LE_REPERE
    tampon = io.StringIO()
    csv.DictWriter(tampon, fieldnames=champs, lineterminator="\n").writerow(
        {c: ligne.get(c, "") for c in champs})
    return tampon.getvalue().encode("utf-8")


def ajouter_une_declaration(racine, ligne):
    """Ajoute une déclaration complète au fichier, sans jamais toucher aux lignes déjà écrites.

    ① RÔLE — La seule écriture de `donnees/DECLARATIONS_DATEES.csv`.
    ② CONTEXTE D'APPEL — Le Chat, une fois la déclaration préparée ; `DECLARER_LES_VERSIONS` (copie de la ligne de
      la mère) ; l'épreuve de B ; l'épreuve de la déclaration à la seconde.
    ③ ENTRÉE — `racine` · `ligne` : un dictionnaire aux champs de DECLARATION_DATEE.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe et son en-tête est le contrat.
    ⑤ SORTIE — UNE valeur : le numéro de la ligne écrite dans le fichier (l'en-tête est la ligne 1).
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser une ligne qui a un défaut · ①bis refuser une date qui n'est pas À LA SECONDE
      (AAAA-MM-JJTHH:MM:SS±HH:MM : ni à la minute, ni à la microseconde), SAUF si elle est ÉGALE à la date de la
      dernière déclaration de la mère de la fiche (fiche portant la marque de moulinette, `VERIFIER_LA_CHAINE.marque_de` ;
      la mère lue par `C.declaration_de_la_fiche`, sans limite) · ② lire les octets du fichier et vérifier son en-tête ·
      ③ fabriquer la ligne CSV · ④ réécrire le fichier = anciens octets + la ligne (en ajoutant d'abord une fin de ligne
      si le fichier n'en finit pas) · ⑤ relire : les anciens octets sont un préfixe exact, et la ligne relue est égale
      à celle donnée.
    ⑦ UNITÉ — Des octets, puis des lignes.
    ⑧ POURQUOI — « On n'efface ni ne modifie jamais une ligne : une déclaration corrigée est une ligne de plus »
      (contrat DECLARATION_DATEE). La relecture : un fichier peut être écrit ailleurs ou tronqué (lot L4). ①bis :
      décision de Jean-Luc A-1293 (05-12-2026 vers 00h30, « Oui, refuser (Recommandé) ») — une ligne préparée à la main
      et datée à la minute rouvrait le trou de la minute (un jeu lancé à 00:20:30 retenait une ligne « 00:20 » écrite
      peut-être à 00:20:59, donc après lui) ; l'exception : DECLARER_LES_VERSIONS recopie la date de la mère, et les
      anciennes mères sont à la minute (n° 7 : 2026-12-04T21:44+01:00). L'exception se PROUVE (date égale à celle de la
      mère, lue au fichier), elle ne se déclare pas.
    ⑨ CE QUI CLOCHE — ① Aucun verrou : deux écrivains simultanés perdraient une ligne ; la relecture le verrait chez
      le second. ② L'exception de ①bis accepte toute ligne d'une version dont la date égale celle de la mère, même
      écrite à la main : elle ne rouvre pas de trou NOUVEAU, la date étant celle d'une ligne déjà écrite.
    ⑩ EFFET — Réécrit le fichier, avec une ligne de plus.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (défaut, date qui n'est pas à la seconde ni recopiée de la mère,
      en-tête, relecture) et ce que lèvent `marque_de` (marque mal formée) et `declaration_de_la_fiche`.
      [sort: non]
    """
    defauts = defauts_d_une_declaration(ligne)
    if defauts:
        raise ValueError("déclaration refusée : " + " ; ".join(defauts))
    date = ligne.get("date_declaration") or ""
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d", date):   # A-1293
        import VERIFIER_LA_CHAINE as V         # importé ici seulement : la seule lecture de la marque (A-921)
        fiches = C.lire_les_fiches(racine)
        canon = C.identite_de_la_fiche(racine, ligne.get("fiche_id"), fiches)[0]
        quoi = V.marque_de(fiches[canon]) if canon in fiches else None
        mere = C.declaration_de_la_fiche(racine, quoi[0], "9999-12-31T23:59:59+00:00") if quoi else None
        date_de_la_mere = None if mere is None else mere.get("date_declaration")
        if date != date_de_la_mere:
            raise ValueError("déclaration refusée : date_declaration %r n'est pas à la seconde (AAAA-MM-JJTHH:MM:SS"
                             "±HH:MM) et n'est pas la date recopiée de la déclaration mère (%r) — A-1293"
                             % (date, date_de_la_mere))
    chemin = os.path.join(racine, C.DECLARATIONS_DATEES)
    with open(chemin, "rb") as f:
        avant = f.read()
    entete = next(csv.reader(io.StringIO(avant.decode("utf-8-sig"))), None)
    if entete != C.DECLARATION_DATEE:
        raise ValueError("en-tête hors contrat DECLARATION_DATEE : %s" % entete)
    nouveau = avant + (b"" if avant.endswith(b"\n") else b"\n") + ligne_csv_de_la_declaration(ligne)
    with open(chemin, "wb") as f:
        f.write(nouveau)
    with open(chemin, "rb") as f:
        relu = f.read()
    if not relu.startswith(avant.rstrip(b"\n")):
        raise ValueError("relecture : les lignes déjà écrites ne sont plus un préfixe exact")
    lignes = list(csv.DictReader(io.StringIO(relu.decode("utf-8-sig"))))
    # `or ""` : une ligne sans repère est écrite sans sa case, que csv relit None (10-12-2026)
    if {c: lignes[-1][c] or "" for c in C.DECLARATION_DATEE} != {c: ligne.get(c, "") or "" for c in C.DECLARATION_DATEE}:
        raise ValueError("relecture : la dernière ligne relue diffère de la ligne donnée")
    return len(lignes) + 1


def declaration_engagee(racine, fiche_id, annees_d_examen):
    """Rend la déclaration qui fait foi pour le regard sur les années d'examen : celle que portait la branche
    principale AU COMMIT QUE LE PREMIER REGARD A VU (son `sommet_principal`), ou à son sommet s'il n'y a pas de regard.

    ① RÔLE — R-505 ① : « Exiger la déclaration datée, écrite avant le regard ». Une déclaration est antérieure si elle
      était sur la branche principale au commit que le premier regard a inscrit en naissant.
    ② CONTEXTE D'APPEL — `lire_la_declaration` (la porte du juge) ; les épreuves de B, B3 et du regard unique.
    ③ ENTRÉE — `racine` : un dépôt git complet · `fiche_id` · `annees_d_examen` : « début..fin ».
    ④ CONDITIONS D'ENTRÉE — Celles de `declaration_de_la_fiche` ; le dépôt commun joignable (`premier_regard`).
    ⑤ SORTIE — DEUX valeurs : la ligne retenue (dictionnaire) ou None, et la raison ; quand une ligne est rendue, la
      raison nomme l'ancre (« sommet <12 car.>, vu par le premier regard » ou « …, aucun regard inscrit »).
      [rend: 2]
    ⑥ TRAITEMENT — ① sommet lisible de `C.BRANCHE_PRINCIPALE` (`TENIR_LE_REGISTRE_DES_ESSAIS.histoire_lisible`) ·
      ② le premier regard (`premier_regard`, sur la branche des regards) ; inconnu → None · ③ l'ancre : son
      `sommet_principal` (« INCONNU » ou absent → None : ancre inconnue) ; sans regard, le sommet de la branche ·
      ④ l'ancre doit être un ANCÊTRE de la branche principale (`git merge-base --is-ancestor`), sinon lever ValueError
      (la lecture devient ILLISIBLE, donc INCONNU) · ⑤ le fichier des déclarations à l'ancre, lu par
      `declaration_de_la_fiche` (la seule lecture du fichier, R-708), sans limite de date.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 12-11-2026 à 09h04, « Reparer » : l'ancrage par l'historique git est GARDÉ et
      RÉPARÉ. L'ancien chemin marchait l'histoire du fichier des déclarations ; une fusion ordinaire (un essai annulé
      sur une branche de travail) rendait TOUTE fiche NON JUGEABLE (relecteur REGARD tour 2, T2-D1), et le premier
      regard était cherché sur la branche principale, où plus aucun regard ne s'inscrit (ancrage INERTE, superviseur
      ANCRAGE, §1). L'instantané inscrit par le regard rend la déclaration d'avant lui, insensible aux fusions, aux
      retours arrière et aux déclarations postérieures (superviseur ANCRAGE, §2, mesuré).
    ⑨ CE QUI CLOCHE — ① Une ligne écrite mais pas encore sur la branche ne compte pas : c'est voulu. ② L'instantané
      est celui du poste qui inscrit : une déclaration poussée mais pas encore récupérée manque (côté strict). ③ LIMITE
      J1 (décision de Jean-Luc du 12-11-2026 à 08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708) :
      protège de l'ERREUR d'agent, pas d'un agent qui tricherait — une réécriture forcée de la branche principale est
      vue par le contrôle d'ascendance, au mieux, sans garantie.
    ⑩ EFFET — Lance git ; écrit puis efface une copie temporaire.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (ancre qui n'est pas un ancêtre ; et ce que lève
      `declaration_de_la_fiche` : en-tête, dates).
      [sort: non]
    """
    import tempfile
    sommet, raison = T.histoire_lisible(racine, C.BRANCHE_PRINCIPALE)
    if sommet is None:
        return None, raison
    regard, raison = T.premier_regard(racine, annees_d_examen, fiche_id)
    if regard is None:
        return None, "premier regard inconnu : " + raison
    ancre = sommet
    if regard:
        ancre = (T.lire_le_registre(racine)[0].get(regard) or {}).get("sommet_principal") or ""
        if len(ancre) != 40:
            return None, "ancre inconnue : le premier regard %s n'a pas inscrit le sommet qu'il voyait (%r)" % (
                regard, ancre)
        code, _s, _e = T.lancer_git(racine, ["merge-base", "--is-ancestor", ancre, C.BRANCHE_PRINCIPALE])
        if code != 0:
            raise ValueError("ancre %s du premier regard %s : pas un ancêtre de %s (code %d)"
                             % (ancre[:12], regard, C.BRANCHE_PRINCIPALE, code))
    git = T.git_de(racine)
    code, octets = git("show", "%s:%s" % (ancre, C.DECLARATIONS_DATEES))
    if code != 0:
        return None, "fichier des déclarations absent au commit %s" % ancre[:13]
    with tempfile.TemporaryDirectory() as copie:
        os.makedirs(os.path.join(copie, os.path.dirname(C.DECLARATIONS_DATEES)))
        with open(os.path.join(copie, C.DECLARATIONS_DATEES), "wb") as f:
            f.write(octets)
        # `declaration_de_la_fiche` lit le registre des stratégies SOUS LA RACINE QU'ON LUI DONNE (forme canonique,
        # B2 tour 2) : le registre du disque est recopié dans la copie (fusion J + B2, mission REGARD).
        registre = C.chemin_du_registre(racine)
        if os.path.isfile(registre):
            os.makedirs(os.path.join(copie, os.path.dirname(C.REGISTRE_DES_STRATEGIES)), exist_ok=True)
            shutil.copyfile(registre, os.path.join(copie, C.REGISTRE_DES_STRATEGIES))
        ligne = C.declaration_de_la_fiche(copie, fiche_id, "9999-12-31T23:59:59+00:00")
    if ligne is None:
        return None, "aucune déclaration de %s au commit %s (%s)" % (
            fiche_id, ancre[:12], "vu par le premier regard" if regard else "sommet, aucun regard")
    return ligne, "sommet %s, %s" % (ancre[:12], "vu par le premier regard" if regard else "aucun regard inscrit")


# LE REPÈRE DU SOIR (A-1374, décision de Jean-Luc du 10-12-2026 à 12h55) : son mot quand il ne se calcule pas. Une case
# vide n'est pas « aucun » (contrat) : la raison s'écrit après ce mot.
MOT_DU_REPERE_ABSENT = "AUCUN"


def repere_du_soir(racine, fiche):
    """Calcule LE REPÈRE DU SOIR d'une fiche, une seule fois, à sa déclaration datée : le texte de la case `repere_du_soir`.

    ① RÔLE — Donner au calibrage du circuit du soir un signal CONNU du module de la fiche (une valeur, une date, les
      réglages), calculé au moment où la déclaration fige le code, pour que le soir le LISE tel quel et exige que le
      module le retrouve (règle R-768 du registre ; décision de Jean-Luc A-1374).
    ② CONTEXTE D'APPEL — `preparer_une_declaration`, une fois par déclaration, juste après les empreintes ; les épreuves
      (tests/EPREUVES_DU_SOIR_SANS_LIGNE_PAR_STRATEGIE_Jeu_10-12-2026.py, pour mesurer qu'un repère recalculé glisserait).
    ③ ENTRÉE — `racine` : la racine du dépôt · `fiche` : la ligne du registre des stratégies (dernière ligne).
    ④ CONDITIONS D'ENTRÉE — Aucune : tout ce qui manque (témoin, cours, module, signal) rend « AUCUN — <raison> ».
    ⑤ SORTIE — UNE valeur : un texte. Soit le JSON {"date", "reglages", "valeur"} (clés triées), soit
      « AUCUN — <raison> ». Exemple mesuré le 10-12-2026 : fiche au module RSI2 de Connors (2, 10, 200), univers
      AI,DG,MC,OR,SU → {"date": "2026-07-09", "reglages": {"periode": 2, "seuil": 10, "tendance": 200}, "valeur":
      "AIR_LIQUIDE"}.
      [rend: 1]
    ⑥ TRAITEMENT — ① le signal de la fiche (`signal_de_la_fiche` du juge, ses réglages compris) · ② l'univers, par LA
      lecture de la moulinette (`valeurs_jouees` du juge, sur le cours maître lu par `lire_par_le_lecteur` ; « COMPOSITION
      DU JOUR » comprise) · ③ le témoin du golden (`trouver`, `charger_cours`) · ④ pour chaque valeur de l'univers, dans
      l'ordre alphabétique, les signaux du module sur sa série du témoin · ⑤ le repère est le signal LE PLUS RÉCENT ; à
      date égale, la première valeur ; aucun → « AUCUN — … ».
    ⑦ UNITÉ — Une date AAAA-MM-JJ ; les réglages dans leurs unités.
    ⑧ POURQUOI — Décision de Jean-Luc du 10-12-2026 à 12h55 (A-1374, « 1 » à « où ranger ce repère figé : 1. Dans la
      déclaration datée de la stratégie (recommandé) ») : le repère est calculé UNE SEULE FOIS, à la déclaration datée,
      sur le témoin du golden, et RANGÉ DANS CETTE DÉCLARATION ; chaque soir il est LU tel quel. Ses mots : « 1 Pour toutes ces décisions, n'oublie pas de les renseigner partout. Il faut les renseigner de façon
      autoportante et complète. » Raison mesurée par le
      superviseur R-759 du 10-12-2026 (verdict « RUSTINE, À REPRENDRE » sur travail-arrivee-soir 76fe5c5c2) : un repère
      recalculé chaque soir glisse en silence — un module qui charge MODULE_SIGNAL_RSI2_CONNORS.py par chemin, seuil
      modifié, repère passé du 2026-07-09 au 2026-07-08, calibrage resté vert. Le témoin (2024 et après, A-945) et le
      code (empreinte de la même déclaration) sont figés : le repère l'est aussi.
    ⑨ CE QUI CLOCHE — ① « Le plus récent » est le choix de ce programme, pas de Jean-Luc. ② Une exception du module ou
      de la lecture devient « AUCUN — … » : la déclaration s'écrit quand même, et le soir met la stratégie à part. ③ Le
      témoin finit au 2026-07-10. ④ L'univers se lit sur le cours maître du jour de la déclaration. ⑤ Une VERSION
      déclinée d'une mère n'est pas déclarée ici : `DECLARER_LES_VERSIONS` recopie la ligne de la mère, repère compris ;
      le soir rejoue donc le module avec les réglages de la mère — le calibrage PAR MODULE, avec les réglages de
      l'étalon (A-925, comme C5 et RSI-REBOND) : il éprouve le code et la lecture des cours, pas les réglages propres
      de la version (gardé sur avis du superviseur R-759 du 10-12-2026).
    ⑩ EFFET — Lit le référentiel, le cours maître, le témoin ; charge et exécute le module de signal.
    ⑪ TERMINAISON — Rend la main ; un appel du module peut ne pas revenir (code de module, non borné).
      [sort: non]
    """
    try:
        import JUGE_DES_STRATEGIES as JS
        s = JS.signal_de_la_fiche(racine, fiche)
        mnemo = JS.table_mnemoniques(JS.trouver(racine, "REFERENTIEL_VALEURS"))
        cours, lecture = JS.lire_par_le_lecteur(racine, os.path.relpath(JS.fichiers_de_cours(racine)[0], racine),
                                                mnemo)
        univers = JS.valeurs_jouees(fiche, cours, mnemo, lecture)[0]
        temoin = JS.trouver(racine, "TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN")
        if not temoin:
            return "%s — témoin du golden introuvable" % MOT_DU_REPERE_ABSENT
        series = JS.charger_cours(temoin)
        meilleur = None
        for v in sorted(univers):
            serie = series.get(JS.cle_valeur(v), [])
            for x in (s(serie) if serie else []):
                jour = serie[x["i"]]["date"]
                if meilleur is None or jour > meilleur[1]:
                    meilleur = (v, jour)
    except Exception as e:  # noqa: BLE001 — tout échec du calcul s'écrit dans la case, jamais en silence
        return "%s — repère incalculable : %s : %s" % (MOT_DU_REPERE_ABSENT, type(e).__name__, str(e)[:200])
    if meilleur is None:
        return "%s — le module ne rend aucun signal sur le témoin du golden" % MOT_DU_REPERE_ABSENT
    return json.dumps({"valeur": meilleur[0], "date": meilleur[1], "reglages": dict(s.reglages)}, sort_keys=True,
                      ensure_ascii=False)


def preparer_une_declaration(racine, saisie):
    """Rend la ligne complète d'une déclaration datée, ses champs calculés remplis par programme, prête pour
    `ajouter_une_declaration`.

    ① RÔLE — Faire que la date et les deux empreintes de la règle figée ne soient JAMAIS saisies à la main (R-728 :
      « ce qui se calcule ne s'écrit jamais à la main ») : l'appelant donne ce qui se DÉCIDE (hypothèse, lignée,
      années, univers…), ce programme calcule le reste.
    ② CONTEXTE D'APPEL — Le Chat, quand Jean-Luc a confirmé le texte d'une déclaration (DÉL-D21) ; l'épreuve B3
      (`tests/EPREUVES_B3_DECLARATION_Mer_11-11-2026.py`). Mission B3 du plan V7, 11-11-2026.
    ③ ENTRÉE — `racine` : la racine du dépôt · `saisie` : un dictionnaire {champ de DECLARATION_DATEE : texte} SANS
      les champs de CHAMPS_CALCULES_DE_LA_DECLARATION (absents, ou vides).
    ④ CONDITIONS D'ENTRÉE — `<racine>/emp.py`, `programmes/JUGE_DES_STRATEGIES.py`, le registre des stratégies, et le
      module de signal que la fiche y nomme (`module_signal`) existent.
    ⑤ SORTIE — UNE valeur : la ligne, un dictionnaire {champ : texte} aux champs de DECLARATION_DATEE. Exemple :
      pour la fiche C5E10-QA-V1, `empreinte_code_signal` est l'empreinte sans textes de son `module_signal`, et
      `date_declaration` l'instant de l'appel, À LA SECONDE, « 2026-12-04T23:52:37+01:00 » (A-1288 ; les lignes
      écrites avant le 04-12-2026 sont à la minute, « 2026-12-04T21:44+01:00 », et se lisent HH:MM:00).
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser une saisie qui remplit un champ calculé · ② trouver la fiche au registre
      (`CONTRATS_DES_FICHIERS.lire_les_fiches`, dernière ligne, n°83) et son `module_signal` · ③ calculer les deux
      empreintes (`empreintes_du_code`) et, depuis le 10-12-2026, le repère du soir (`repere_du_soir`, A-1374) · ④ dater à l'horloge, heure de Paris, À LA SECONDE, avec le décalage, APRÈS
      les empreintes · ⑤ refuser la ligne si `defauts_d_une_declaration` y trouve un défaut · ⑥ ATTENDRE LA FIN DE
      LA SECONDE de la date, plus 0,01 s, calculée sur l'axe UTC, au plus 1,01 s, puis REFUSER si l'horloge ne l'a
      pas atteinte, avant de rendre la ligne (A-1289 : l'attente vit ici, dans le déclarant).
    ⑦ UNITÉ — Un instant en heure de Paris (Europe/Paris) avec son décalage, à la seconde ; l'attente en secondes.
    ⑧ POURQUOI — Une empreinte recopiée à la main peut être celle d'un autre état du code ; une date tapée peut
      précéder un regard qu'elle suit. Calculées ici, et recalculées à la lecture (`lire_la_declaration`), elles
      lient la déclaration au code réellement jugé (R-505 ① : la déclaration fixe « la règle figée (empreinte du code
      du juge et du signal, réglages) »). LE REPÈRE DU SOIR (décision de Jean-Luc du 10-12-2026 à 12h55, A-1374 ; R-768)
      se calcule ICI, une seule fois, au même moment que l'empreinte du module : recalculé chaque soir, il glissait en
      silence (superviseur R-759 du 10-12-2026 : repère passé du 2026-07-09 au 2026-07-08 par un fichier chargé par
      chemin, calibrage resté vert).
    ⑨ CE QUI CLOCHE — ① `reglages` reste saisi : aucun texte ne dit quelles colonnes de la fiche forment « les
      réglages » (question laissée au Chat, note B3) ; rien ne le confronte donc à la fiche. ② `bareme` se saisit
      aussi : le contrat le dit « les lignes de donnees/BAREME_FRAIS.csv et l'année de donnees/VALEURS_TTF.csv
      employées », sans forme calculable fixée. ③ La date est celle de l'appel, pas celle du commit qui portera la
      ligne : l'antériorité au regard se prouve à la lecture, par l'histoire (`declaration_engagee`). ④ POURQUOI LA
      SECONDE ET L'ATTENTE (décision de Jean-Luc, A-1288 et A-1289, sur le superviseur R-759 du 04-12-2026 à 23h49) :
      JOUER et le juge tronquent leur instant à la seconde et retiennent une déclaration datée STRICTEMENT avant lui.
      À la minute, une déclaration écrite à 23:52:37 était datée 23:52 et un jeu lancé à 23:52:10, 27 s AVANT elle,
      la retenait (mesuré par le superviseur) ; à la seconde, ce trou se ferme. Reste la seconde même de la date : un
      jeu lancé dedans relirait EN SILENCE la déclaration précédente. L'attente ⑥ la ferme pour tout jeu lancé APRÈS le
      retour de cette fonction ; un jeu lancé en parallèle, PENDANT l'écriture, la relit encore (aucun chemin réel ne
      le fait : limite consignée, non réparée). L'attente se calcule en UTC (en heure murale, la bascule d'hiver
      demandait 3600 s : D1, 05-12-2026) ; si l'horloge recule, la ligne est REFUSÉE plutôt que rendue dans sa propre
      seconde. Coût : 0,5 s en moyenne, au plus 1,01 s par déclaration.
    ⑩ EFFET — Lit le registre, `emp.py` et deux programmes ; calcule le repère du soir (lit les cours et le témoin,
      exécute le module de signal) ; lit l'horloge ; DORT au plus 1,01 s (⑥ ⑥).
    ⑪ TERMINAISON — Rend la main ; lève ValueError (champ calculé saisi, fiche absente ou sans module, défaut,
      horloge qui a reculé pendant l'attente) et FileNotFoundError (fichier manquant). Un de mes appels peut-il ne pas
      revenir ? L'attente est bornée à 1,01 s ; le module de signal, exécuté par `repere_du_soir`, n'est pas borné.
      [sort: non]
    """
    from zoneinfo import ZoneInfo
    saisis = [c for c in C.CHAMPS_CALCULES_DE_LA_DECLARATION if str(saisie.get(c) or "").strip()]
    if saisis:
        raise ValueError("déclaration refusée : %s se calcule(nt), ne se saisit(ssent) pas (R-728)" % ", ".join(saisis))
    fiche = C.lire_les_fiches(racine).get(saisie.get("fiche_id"))
    if fiche is None:
        raise ValueError("déclaration refusée : fiche %r absente du registre des stratégies" % saisie.get("fiche_id"))
    import JUGE_DES_STRATEGIES as JS              # LA lecture des colonnes du signal (A-542 ; relecteur REGARD, T2-D2)
    module = JS.declaration_du_signal(fiche)[0]
    if not module:
        raise ValueError("déclaration refusée : la fiche %r ne nomme aucun module de signal" % saisie.get("fiche_id"))
    juge, signal = empreintes_du_code(racine, module)
    # LE REPÈRE DU SOIR, CALCULÉ UNE SEULE FOIS, ICI (A-1374, R-768) : le soir le lit, il ne le recalcule jamais.
    repere = repere_du_soir(racine, fiche)
    ligne = dict(saisie)
    instant = datetime.now(ZoneInfo("Europe/Paris"))
    ligne.update(date_declaration=instant.isoformat(timespec="seconds"),
                 empreinte_code_juge=juge, empreinte_code_signal=signal)
    ligne["repere_du_soir"] = repere
    defauts = defauts_d_une_declaration(ligne)
    if defauts:
        raise ValueError("préparation refusée : " + " ; ".join(defauts))
    # LA LIGNE N'EST RENDUE QU'UNE FOIS SA SECONDE FINIE (A-1288, A-1289 ; superviseur R-759 du 04-12-2026, 23h49) :
    # un jeu lancé après le retour a une heure, tronquée à la seconde, STRICTEMENT postérieure à la date de la ligne,
    # et la lecture stricte (« date < limite », CONTRATS.declaration_de_la_fiche) la retient.
    # Calcul sur l'axe UTC (superviseur R-759 du 05-12-2026, D1 : en heure murale, 3600 s à la bascule d'hiver).
    import math
    import time
    fin = math.floor(instant.timestamp()) + 1     # sur l'axe UTC : timestamp() tient compte de fold (D1, hiver)
    reste = fin - time.time()                     # ancre = instant, LA VALEUR ÉCRITE, jamais une autre lecture
    time.sleep(min(max(0.0, reste), 1.0) + 0.01)  # au plus 1,01 s, même si l'horloge a reculé
    if time.time() < fin:
        raise ValueError("préparation refusée : l'horloge a reculé pendant l'attente (date %s) ; relancer"
                         % ligne["date_declaration"])
    return ligne


def lire_la_declaration(racine, fiche_id, instant_du_regard):
    """LA LECTURE CONTRÔLÉE DE LA DÉCLARATION DATÉE : rend, calculé en lisant le dépôt, ce que la grille du juge doit
    recevoir pour le contrôle ① de R-505 — jamais une liste fournie par l'appelant.

    ① RÔLE — R-505 ① : « Exiger la déclaration datée, écrite avant le regard, sinon rendre NON JUGEABLE en nommant le
      champ qui manque ». Le superviseur R-759 du 11-11-2026 (22h19, point 2) a relevé que la grille passait ce
      contrôle sur `declaration_manquants == []` venu de l'appelant (MODULE_JUGEMENT, l. 3458-3464 de agentB) : « une
      liste vide ne distingue pas « j'ai lu et il n'y a rien » de « je n'ai pas lu » ». Cette fonction est la lecture
      qui produit cette liste : elle lit le fichier, prouve l'antériorité par l'histoire, recalcule les empreintes.
    ② CONTEXTE D'APPEL — La porte du juge écrite par l'agent J du plan V7 (`juger_une_fiche`, superviseur, point 3
      ②), une fois par fiche jugée, AVANT la grille ; l'épreuve B3. Mission B3, 11-11-2026.
    ③ ENTRÉE — `racine` : un dépôt git complet (non superficiel) · `fiche_id` : l'identifiant au registre des
      stratégies (« C5E10-QA-V1 ») · `instant_du_regard` : l'instant du regard, ISO AVEC décalage
      (« 2026-11-20T20:00:00+01:00 »). La branche principale n'est plus un paramètre : c'est `C.BRANCHE_PRINCIPALE`,
      lue dedans (relecteur B3, D1 ; superviseur ANCRAGE, §3.2 ; mission REGARD, tour 3).
    ④ CONDITIONS D'ENTRÉE — Aucune : ce qui ne se lit pas rend ILLISIBLE ou un champ en défaut, jamais COMPLETE.
    ⑤ SORTIE — UNE valeur : un dictionnaire aux clés de LECTURE_DE_LA_DECLARATION (contrat). `etat` : COMPLETE,
      NON_JUGEABLE ou ILLISIBLE ; `champs_en_defaut` : [] si COMPLETE, liste NON VIDE si NON_JUGEABLE, None si
      ILLISIBLE — à passer TEL QUEL en `declaration_manquants` à `MODULE_JUGEMENT.grille_de_validation`. Exemple réel
      au 11-11-2026 : `donnees/DECLARATIONS_DATEES.csv` n'a que son en-tête, donc toute fiche rend NON_JUGEABLE, chaque
      champ exigé « aucune déclaration ».
      [rend: 1]
    ⑥ TRAITEMENT — ① lire `instant_du_regard` (illisible ou sans décalage → ILLISIBLE) · ② la dernière ligne de la
      fiche écrite avant l'instant (`CONTRATS_DES_FICHIERS.declaration_de_la_fiche`, la seule lecture du fichier ;
      fichier absent, en-tête hors contrat, date illisible → ILLISIBLE ; de même à l'ancre, et une ancre qui n'est pas
      un ancêtre de la branche) · ③ si une ligne existe : la remplacer par la déclaration ENGAGÉE
      (`declaration_engagee` : au commit que le premier regard a vu) ; pas de ligne engagée, ligne engagée datée à
      l'instant du regard ou après, ou dernière ligne écrite DIFFÉRENTE de la ligne engagée (une déclaration écrite
      après le premier regard) → défaut `date_declaration` · ④ les défauts de forme,
      par `defauts_par_champ` (la même définition qu'à l'écriture) · ⑤ recalculer les deux empreintes
      (`empreintes_du_code`, sur le `module_signal` de la fiche au registre) : non recalculable, ou différente de la
      valeur déclarée → défaut du champ · ⑥ assembler, dans l'ordre du contrat ; empreinte de la déclaration =
      sha256 de `ligne_csv_de_la_declaration`, 16 premiers caractères.
    ⑦ UNITÉ — Des champs ; des instants comparés avec leur décalage.
    ⑧ POURQUOI — « Écrite avant le regard » ne se prouve pas par la date que la ligne déclare (`declaration_de_la_
      fiche`, ⑨ ①) mais par l'ordre de l'histoire (superviseur R-759, défaut 5) : sans branche, l'antériorité n'est
      pas prouvée, et la règle la plus stricte prime. Une empreinte qui a changé veut dire que le code jugé n'est plus
      la règle figée déclarée (R-505 ①) : juger quand même jugerait autre chose que ce qui a été déclaré (lecture de
      B3, à confirmer par Jean-Luc). ILLISIBLE ne devient jamais NON_JUGEABLE : un fichier qu'on n'a pas pu lire
      n'est pas une déclaration absente (R-734), et la grille, recevant None, rend son contrôle ① INCONNU — jamais
      PASSE.
    ⑨ CE QUI CLOCHE — ① Le premier regard est compté PAR FICHE (`TENIR_LE_REGISTRE_DES_ESSAIS.premier_regard`), ce
      que le superviseur du 11-11-2026 a jugé RUSTINE (point 4 : il faut compter par LIGNÉE) ; cette fonction en
      hérite tant que B2 ne l'a pas repris. ② Le module de signal est celui que la fiche nomme AUJOURD'HUI au
      registre : si la fiche a changé de module, l'empreinte diffère et la fiche est NON JUGEABLE, ce qui est voulu.
      ③ Le juge importe d'autres modules (jugement, positions) : leur changement ne change pas l'empreinte du juge
      (⑨ de `empreintes_du_code`). ④ `reglages`, `bareme`, `temoins` ne sont confrontés à rien de calculé (voir
      `preparer_une_declaration`, ⑨). ⑤ k n'est pas rendu ici : il se compte par `JUGE_DES_STRATEGIES.k_a_la_date`
      sur `date_declaration` et `temoins` de la ligne rendue (note B3, pour J).
    ⑩ EFFET — Lit le fichier des déclarations, le registre des stratégies, deux programmes et `emp.py` ; lance git en
      lecture ; écrit puis efface des copies temporaires (par `declaration_engagee`).
    ⑪ TERMINAISON — Rend la main ; un appel à git peut ne pas revenir (aucun délai posé, `TENIR_LE_REGISTRE_DES_
      ESSAIS.git_de`).
      [sort: non]
    """
    import hashlib
    lecture = {c: None for c in C.LECTURE_DE_LA_DECLARATION}
    branche = C.BRANCHE_PRINCIPALE
    lecture.update(fiche_id=fiche_id, instant_du_regard=instant_du_regard, branche=branche, raisons=[],
                   empreintes_calculees={c: None for c in C.CHAMPS_CALCULES_DE_LA_DECLARATION
                                         if c.startswith("empreinte_")})
    complete, non_jugeable, illisible = C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION
    try:
        limite = datetime.fromisoformat(instant_du_regard)
        if limite.tzinfo is None:
            raise ValueError("sans décalage horaire")
        ligne = C.declaration_de_la_fiche(racine, fiche_id, instant_du_regard)
    except (TypeError, ValueError, OSError) as e:
        lecture.update(etat=illisible, champs_en_defaut=None,
                       raisons=["fichier : lecture impossible (%s) — instant %r" % (e, instant_du_regard)])
        return lecture
    defauts = {}

    def defaut(champ, raison):
        """Ajoute une raison à un champ en défaut.
        ① RÔLE — un pas de l'assemblage des défauts.
        ② CONTEXTE D'APPEL — `lire_la_declaration`, à chaque défaut trouvé.
        ③ ENTRÉE — `champ` : un champ de DECLARATION_DATEE · `raison` : une phrase.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — créer l'entrée, ou joindre la raison à la précédente par « ; ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — un champ peut avoir plusieurs défauts (non engagé ET mal daté) : aucun ne doit en cacher un autre.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — modifie `defauts`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        defauts[champ] = (defauts[champ] + " ; " + raison) if champ in defauts else raison

    if ligne is not None:
        examen = ligne.get("annees_d_examen") or ""
        try:
            engagee, raison = declaration_engagee(racine, fiche_id, examen)
        except (ValueError, OSError) as e:                 # ancre non ancêtre, ou fichier illisible à l'ancre
            lecture.update(etat=illisible, champs_en_defaut=None,
                           raisons=["fichier : lecture impossible à l'ancre de %s (%s)" % (branche, e)])
            return lecture
        if engagee is None:
            lecture["engagee"] = False
            defaut("date_declaration", "non engagée sur %s avant le premier regard : %s" % (branche, raison))
        else:
            lecture["engagee"] = True
            if ligne_csv_de_la_declaration(engagee) != ligne_csv_de_la_declaration(ligne):
                # LE FAIT MESURÉ, PAS UNE CAUSE (superviseur POSTE EN RETARD du 12-11-2026) : la différence peut venir
                # d'une ligne écrite après le regard OU d'un poste en retard au moment du regard
                defaut("date_declaration", "la dernière déclaration écrite diffère de celle que portait %s (%s)"
                       % (branche, raison))
            ligne = engagee
            try:
                if datetime.fromisoformat(ligne.get("date_declaration") or "") >= limite:
                    defaut("date_declaration", "la déclaration engagée est datée à l'instant du regard ou après")
            except (TypeError, ValueError):
                pass                                    # le défaut de forme le dira (defauts_par_champ)
    for champ, raison in defauts_par_champ(ligne).items():
        defaut(champ, raison)
    # P-ANNEES-JAMAIS-VUES (lot R3A, 03-12-2026 ; A-1063, A-1231, lecture la plus stricte, DÉLÉGUÉ — À REVOIR PAR
    # JEAN-LUC) : des résultats de N'IMPORTE QUELLE stratégie regardés sur les années d'examen le jour de la règle de
    # l'univers ou avant → la règle a pu en profiter : NON JUGEABLE (champ date_regle_univers), AVANT tout regard. Une
    # fiche en COMPOSITION DU JOUR (A-780) ne choisit pas ses actions : non concernée (tri du 03-12-2026, Q4).
    if ligne is not None and (ligne.get("date_regle_univers") or "").strip():
        _fiche_u = (C.lire_les_fiches(racine).get(fiche_id) or {}).get("univers") or ""
        if not _fiche_u.strip().upper().startswith(C.UNIVERS_COMPOSITION_DU_JOUR.upper()):
            _avant, _r_av = T.regards_avant_la_regle_de_l_univers(racine, ligne.get("annees_d_examen"),
                                                                  ligne.get("date_regle_univers"))
            if _avant is None:
                defaut("date_regle_univers", "regards antérieurs à la règle de l'univers non mesurables : %s" % _r_av)
            elif _avant:
                defaut("date_regle_univers", "des résultats sur les années d'examen ont été regardés le %s ou avant, "
                       "jour de la règle de l'univers (%d regard(s), dont %s) : la règle a pu en profiter (A-1063)"
                       % (ligne.get("date_regle_univers"), len(_avant), ", ".join(_avant[:3])))
    if ligne is not None:
        calculees, raison = {}, ""
        try:
            import JUGE_DES_STRATEGIES as JS      # LA lecture des colonnes du signal (A-542 ; T2-D2)
            fiche = C.lire_les_fiches(racine).get(fiche_id)
            module = JS.declaration_du_signal(fiche or {})[0]
            if not module.strip():
                raison = "la fiche %r ne nomme aucun module de signal au registre" % fiche_id
            else:
                juge, signal = empreintes_du_code(racine, module.strip())
                calculees = {"empreinte_code_juge": juge, "empreinte_code_signal": signal}
        except (OSError, ValueError, SyntaxError) as e:
            raison = "%s : %s" % (type(e).__name__, e)
        lecture["empreintes_calculees"].update(calculees)
        for champ in lecture["empreintes_calculees"]:
            if champ in defauts:
                continue
            if champ not in calculees:
                defaut(champ, "non recalculable : " + raison)
            elif calculees[champ] != (ligne.get(champ) or "").strip():
                defaut(champ, "déclarée %r, recalculée %r : le code a changé depuis la déclaration, ce n'est plus la "
                              "règle figée" % (ligne.get(champ), calculees[champ]))
        lecture["empreinte_de_la_declaration"] = hashlib.sha256(ligne_csv_de_la_declaration(ligne)).hexdigest()[:16]
    champs = [c for c in C.DECLARATION_DATEE if c in defauts]
    lecture.update(declaration=ligne, etat=non_jugeable if champs else complete, champs_en_defaut=champs,
                   raisons=["%s : %s" % (c, defauts[c]) for c in champs])
    return lecture


def main(argv):
    """Contrôle le fichier des déclarations d'une racine.
    ① RÔLE — Le contrôle à la main.
    ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — `argv` : la racine et
    « --controler ».
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir l'en-tête).
      [rend: 1]
    ⑥ TRAITEMENT — lire l'en-tête, contrôler chaque ligne par `defauts_d_une_declaration`, afficher.
    ⑦ UNITÉ — lignes.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — affiche, lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    if len(argv) != 2 or argv[1] != "--controler":
        print("usage : DECLARER_UNE_STRATEGIE.py <racine> --controler")
        return 2
    with open(os.path.join(argv[0], C.DECLARATIONS_DATEES), encoding="utf-8-sig", newline="") as f:
        lecteur = csv.DictReader(f)
        lignes = list(lecteur)
    if lecteur.fieldnames != C.DECLARATION_DATEE:
        print("DÉFAUT : en-tête hors contrat DECLARATION_DATEE")
        return 1
    n = 0
    for i, l in enumerate(lignes, 2):
        for d in defauts_d_une_declaration(l):
            print("DÉFAUT ligne %d (%s) : %s" % (i, l.get("fiche_id"), d))
            n += 1
    print("déclarations : %d ligne(s) · défauts : %d" % (len(lignes), n))
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
