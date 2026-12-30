#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TENIR_LE_CARNET_DES_RESULTATS.py — Mer 23-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. LE CARNET garde le résultat de CHAQUE version jouée par la moulinette, gagnante ou perdante, et il se
relit avant chaque lancement pour ne pas rejouer ce qui l'a déjà été. Décision A-768 ③ de Jean-Luc (14-11-2026 à 11h48,
« Oui, ok. Je suis d'accord » : « un CARNET de résultats datés, en ajout seul, écrit seulement par les programmes »),
confirmée le 23-12-2026 à 14h53 : « le carnet serait bien intégré proprement au circuit selon toutes les règles […] Et il
se resservira systématiquement ». Avant lui, les résultats d'une moulinette (plusieurs heures de calcul) ne vivaient que
sur le disque de la machine qui les avait assemblés.
OÙ IL VIT : sur sa propre branche du dépôt privé (CONTRATS_DES_FICHIERS.BRANCHE_DU_CARNET), comme le registre des essais
vit sur la branche des regards. Un lancement y pousse sans toucher main ; aucun fichier du disque de travail n'est écrit.

USAGE
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --index
        affiche l'index, une ligne par lancement
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --controler [<dossier de chaîne> ...]
        contrôle le carnet et signale tout résultat joué qui n'y est pas
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --importer <dossier de chaîne> [--mention=<texte>]
        range une chaîne jouée avant le carnet, et la POUSSE ; un essai se fait sur un dépôt jetable
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --abandonner <pointe> --mention=<raison>
        déclare, et POUSSE, qu'un lancement envoyé sur GitHub ne sera jamais assemblé ; <pointe> : le commit (40
        caractères) de sa branche de jeu
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --fiche-impossible <id_lancement> --mention=<raison>
        déclare, et POUSSE, qu'un ancien lancement n'aura jamais sa fiche (code changé depuis) : le radar ne la réclame plus
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --ajouter-la-fiche <dossier de chaîne>
        ajoute, et POUSSE, la fiche complète (A-787 ; programmes/FAIRE_LA_FICHE_COMPLETE.py) au lancement déjà rangé dont
        elle vient : pour les chaînes jouées avant le 23-12-2026, ou dont la fiche a échoué
    python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --temoin <fichier.csv> [--mention=<texte>]
        range, et POUSSE, une mesure faite à côté du circuit (programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py), marquée
        « TÉMOIN, JAMAIS RETENU » : zéro version, aucun tri, aucune fiche réclamée
    --premier-import (avec --importer ou --abandonner) : à l'INSTALLATION seulement, tant que le réglage
        « premier_commit_du_carnet » n'est pas écrit. Ordre : ranger tout avec cette option ; lire le premier commit
        (git rev-list --max-parents=0 origin/carnet/resultats-des-strategies) ; l'écrire dans
        donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv. Ensuite, l'option est refusée.

① RÔLE — Porter à UN seul endroit la lecture, l'écriture et le contrôle du carnet (R-708 : deux implémentations d'une
  même chose divergent toujours).
② CONTEXTE D'APPEL — programmes/LANCER_UNE_STRATEGIE.py : `empreintes_du_lancement` et `chercher` avant la première
  tranche, `ranger` après le tri, `completer` après la fiche. À la main : les usages ci-dessus. Éprouvé par
  tests/EPREUVES_DU_CARNET_DES_RESULTATS_Mer_23-12-2026.py.
③ ENTRÉE — `<dépôt>` : un clone du dépôt privé ; `<dossier de chaîne>` : le dossier CHAINE_<S>_<E> d'un lancement, lu
  seulement. Exemple réel : /home/claude/c35run/CHAINE_FORCE-REL-252_E01.
④ CONDITIONS D'ENTRÉE — Le dépôt distant du clone est le dépôt commun, nommé dans
  donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv, et il répond ; ce fichier porte le premier commit du carnet.
⑤ SORTIE — UNE valeur, le code : 0 fait, ou contrôle sans défaut · 1 le contrôle signale un défaut ou un résultat absent ·
  2 rien n'a pu être lu, rangé ou contrôlé (R-734).
⑥ TRAITEMENT — lire les arguments, puis `ranger`, `controler` ou l'affichage de l'index.
⑦ UNITÉ — des versions ; des lancements ; heure de Paris.
⑧ POURQUOI — A-768 ③. Le carnet se lit et s'écrit au dépôt distant seul : un résultat gardé sur une seule machine est
  un résultat perdu. Quatre empreintes disent « le même calcul » : les réglages, les cours, le code, et les fichiers de
  DONNÉES que ce code nomme. La quatrième est née du 22-12-2026 (A-1624) : dix divisions d'actions ajoutées dans
  donnees/sources_officielles/DIVISIONS_DES_SOCIETES_SORTIES.csv changent les résultats sans changer le fichier de cours.
⑨ CE QUI CLOCHE — ① L'empreinte du code suit les programmes que le code nomme (`empreintes_du_calcul`) : un nom composé à
  l'exécution lui échappe, pour un programme comme pour une donnée. L'épreuve N20 relève les fichiers vraiment ouverts,
  sur les seuls chemins qu'elle joue. ② Elle est large : un programme changé sans effet sur le calcul fait dire « code différent », donc laisse rejouer ; le lancement affiche alors le résultat existant et
  les fichiers qui diffèrent. ③ L'ajout seul est une propriété CONTRÔLÉE (`controler`), pas imposée par le serveur, comme
  pour la branche des regards. ④ Deux lancements identiques partis en même temps ne se voient pas : le carnet ne connaît
  que des résultats finis. ⑤ RETRIER DEPUIS LE CARNET RESTE À FAIRE : quand la règle du tri change, les résultats rangés
  suffiraient, sans rejouer ; aucun programme ne le fait encore, le refus dit seulement que la règle a changé. La règle du
  tri lira un jour son critère au REGISTRE : il faudra alors en prendre la valeur ici ; la largeur du filtre large, que le
  tri lit aussi, est dans l'empreinte des DONNÉES (le fichier des seuils en attente). ⑥ Une fiche sans aucune opération
  n'est rangée que si elle est jouée ici : sur GitHub, le transport rend ses tranches comme absentes, le lanceur les renvoie
  une fois puis finit « À REJOUER », comme pour une panne, et rien n'entre au carnet. ⑦ Un fichier de même nom dans
  archives/ ou etudes/, que JUGE_DES_STRATEGIES.trouver pourrait prendre, n'est pas dans l'empreinte. ⑧ L'empreinte du code
  a changé 7 fois sur 15 installations (relecture du 23-12-2026) : après environ une installation sur deux, le carnet ne
  refuse plus, il montre l'ancien résultat et laisse rejouer. ⑨ Une poussée FORCÉE qui n'enlève que les dernières lignes,
  en gardant le premier commit, reste invisible à un clone neuf ; un clone qui les avait déjà lues la voit (son fetch
  échoue). ⑩ Des tranches jouées par l'enchaîneur seul ne consultent pas le carnet ; reprises ensuite par le lanceur, elles
  y entrent avec un code INCONNU, donc ne feront jamais refuser un rejeu.
⑩ EFFET — `ranger`, `abandonner` et `completer` écrivent des objets git et poussent la branche du carnet ; le reste lit, et rapporte la branche (fetch).
⑪ TERMINAISON — Sort avec 0, 1 ou 2. Chaque appel de git au réseau est coupé à DELAI_DU_RESEAU ; les autres sont locaux.
  [sort: oui — code]
⑫ DÉFINITIONS
  une chaîne : le dossier CHAINE_<stratégie>_<essai> où un lancement range ses étapes et leur journal
  une version : une stratégie avec un jeu de réglages (objectif, perte acceptée, durée…) ; une fiche en a jusqu'à 3 200
  le tri : la liste des versions retenues après le jeu, souvent vide
  une tranche : un morceau des versions, joué par une machine de GitHub
  un témoin : la ligne du journal d'une chaîne qui porte l'empreinte du fichier d'une étape réussie
"""
import ast
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from zoneinfo import ZoneInfo

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import COPIER_POUR_LES_BOUCLES as COPIE  # noqa: E402  `dependances` : ce qu'un programme nomme (R-708)
import LIRE_LE_CODE  # noqa: E402  l'empreinte d'un code sans ses textes (R-708)
import TENIR_LE_REGISTRE_DES_ESSAIS as REGISTRE  # noqa: E402  `lancer_git`, le dépôt commun, ses réglages (R-708)
import VERIFIER_LA_CHAINE as V  # noqa: E402  le journal et les témoins d'une chaîne (R-708)

PARIS = ZoneInfo("Europe/Paris")
INCONNU = C.CARNET_INCONNU
DETAIL = "EMPREINTES_DU_CALCUL.csv"
# Où commence le calcul d'une version, et les deux programmes qu'on ne suit pas, parce qu'ils entourent le calcul sans le
# faire : l'enchaîneur le LANCE (le suivre ferait entrer l'installeur et la certification dans l'empreinte), le registre
# des essais l'INSCRIT (le suivre ferait entrer les catalogues du contrat, changés à chaque fichier nouveau).
DEPART_DU_CALCUL = "programmes/JOUER_LES_VERSIONS.py"
NON_SUIVIS = {"programmes/ENCHAINER_LA_MOULINETTE.py", "programmes/TENIR_LE_REGISTRE_DES_ESSAIS.py"}
# Le lecteur des avis des banques : le juge le nomme, mais ne l'appelle que pour une fiche qui demande les avis
# (`JUGE_DES_STRATEGIES.demande_les_avis`). Compté pour toutes, un seul avis corrigé ferait tout rejouer (superviseur R-759
# du 24-12-2026, M1).
LECTEUR_DES_AVIS = "programmes/LIRE_LES_AVIS_DES_BANQUES.py"
CONTRAT = "programmes/CONTRATS_DES_FICHIERS.py"
REGLE_DU_TRI = ("programmes/TRIER_LES_VARIANTES.py", "donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv")
# Un nom écrit en entier (« VALEURS_TTF.csv »), ou un début de nom, tel que JUGE_DES_STRATEGIES.trouver les cherche
# (« REFERENTIEL_VALEURS », « golden_tests_ ») : au moins huit caractères et un souligné, pour ne pas prendre un mot.
NOM_ENTIER = re.compile(r"[\w\-]+\.(?:csv|json|txt|md)\b")
DEBUT_DE_NOM = re.compile(r"(?=.*_)[A-Za-z0-9][\w \-]{7,}")
# secondes : l'attente avant la deuxième, puis avant la troisième tentative de poussée (un autre écrivain vient de passer).
ATTENTE_ENTRE_POUSSEES = 2
# secondes : un appel de git au réseau (ls-remote, fetch, push). Choisi, non mesuré : une ligne du carnet pèse moins de 3 Mo.
DELAI_DU_RESEAU = 60
# Les quatre empreintes qui, ensemble, disent « le même calcul ».
EMPREINTES_DU_MEME_CALCUL = ("empreinte_des_reglages", "empreinte_des_cours", "empreinte_du_code", "empreinte_des_donnees")
# Les colonnes de la combinatoire qui sont des NOMS, pas des réglages : une stratégie renommée reste le même calcul.
NOMS_DE_LA_COMBINATOIRE = ("id_version", "strategie", "essai")


class CarnetAbime(V.Impossible):
    """Le carnet a disparu, ou n'est plus celui qui a été créé : un DÉFAUT certain, pas un contrôle qui n'a pas tourné.

    ① RÔLE — Rougir le radar, là où un réseau muet n'est qu'un avertissement.
    ② CONTEXTE D'APPEL — Levée par `sommet` ; attrapée par `controler` ; ailleurs, refus comme tout V.Impossible (code 2).
    ③ ENTRÉE — Une phrase.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — I1 de la relecture du 23-12-2026 : carnet supprimé, un clone neuf disait vert.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
      [sort: non]
    """


def court(objet):
    """Rend l'empreinte courte d'un objet écrit en JSON.

    ① RÔLE — Une seule forme pour les empreintes calculées ici.
    ② CONTEXTE D'APPEL — `empreintes_du_calcul`, `empreinte_de_tout_le_lancement`.
    ③ ENTRÉE — `objet` : listes, dictionnaires et textes.
    ④ CONDITIONS D'ENTRÉE — L'objet s'écrit en JSON.
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux.
      [rend: 1]
    ⑥ TRAITEMENT — JSON trié, sha256, seize premiers caractères.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Seize caractères, comme les autres empreintes courtes du dépôt.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève TypeError.
      [sort: non]
    """
    return hashlib.sha256(json.dumps(objet, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


def sha256_du_fichier(chemin):
    """Rend le sha256 d'un fichier, lu par morceaux.

    ① RÔLE — Donner l'empreinte des séries quotidiennes sans les charger en mémoire.
    ② CONTEXTE D'APPEL — `composer`, `empreintes_du_calcul`.
    ③ ENTRÉE — `chemin` : un fichier ; exemple réel, 342 799 378 octets pour les séries d'IND-003-RETEST E01.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe.
    ⑤ SORTIE — UNE valeur : 64 caractères hexadécimaux.
      [rend: 1]
    ⑥ TRAITEMENT — lecture par morceaux de 1 Mo.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `VERIFIER_LA_CHAINE.sha` lit le fichier entier d'un coup.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève OSError.
      [sort: non]
    """
    h = hashlib.sha256()
    with open(chemin, "rb") as fh:
        for morceau in iter(lambda: fh.read(1 << 20), b""):
            h.update(morceau)
    return h.hexdigest()


def noms_poses(instruction):
    """Rend les noms qu'une instruction du premier niveau d'un module définit.

    ① RÔLE — Savoir quelle instruction du contrat porte un nom lu ailleurs.
    ② CONTEXTE D'APPEL — `contrat_lu`.
    ③ ENTRÉE — `instruction` : un nœud du premier niveau de l'arbre syntaxique.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de noms. Exemple : « FICHIERS_A_VENIR[X] = … » rend {FICHIERS_A_VENIR}.
      [rend: 1]
    ⑥ TRAITEMENT — le nom d'une fonction ou d'une classe ; rien pour le bloc « if __name__ == "__main__" », qui ne
      s'exécute pas à l'import ; sinon les noms affectés hors des compréhensions, et le nom de
      base d'une affectation par clé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La variable d'une compréhension (« for e in … ») n'est pas un nom du module : la compter faisait entrer
      tout le contrat, dont les fichiers du soir, dans l'empreinte ; de même le bloc de la ligne de commande (mesuré le
      23-12-2026 sur la variable « e »).
    ⑨ CE QUI CLOCHE — Un nom posé par `globals()` ou par `exec` n'est pas vu.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if isinstance(instruction, (ast.FunctionDef, ast.ClassDef)):
        return {instruction.name}
    if isinstance(instruction, ast.If) and any(isinstance(n, ast.Name) and n.id == "__name__"
                                               for n in ast.walk(instruction.test)):
        return set()
    noms, a_voir = set(), [instruction]
    while a_voir:
        n = a_voir.pop()
        if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp, ast.Lambda)):
            continue
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            noms.add(n.id)
        elif isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Store) and isinstance(n.value, ast.Name):
            noms.add(n.value.id)
        elif isinstance(n, ast.Import):
            noms |= {(a.asname or a.name).split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            noms |= {a.asname or a.name for a in n.names}
        a_voir.extend(ast.iter_child_nodes(n))
    return noms


def contrat_lu(arbre, autres):
    """Rend les instructions du contrat des fichiers que les programmes du calcul emploient, directement ou non.

    ① RÔLE — Ne prendre du contrat (près de 6 000 lignes, changées à presque chaque installation) que ce que le calcul lit.
    ② CONTEXTE D'APPEL — `empreintes_du_calcul`.
    ③ ENTRÉE — `arbre` : l'arbre syntaxique du contrat ; `autres` : ceux des autres programmes du calcul.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des instructions, dans l'ordre du fichier.
      [rend: 1]
    ⑥ TRAITEMENT — ① les noms du premier niveau (`noms_poses`) · ② ceux que les autres programmes citent : attribut
      (« C.NOM »), import direct, ou texte égal au nom (« getattr(contrat, "NOM") ») · ③ la fermeture : les noms que ces
      instructions emploient à leur tour.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Avec le contrat entier, chaque installation ferait dire « code différent », et le carnet ne reconnaîtrait
      plus aucun lancement.
    ⑨ CE QUI CLOCHE — Un attribut de même nom sur un autre objet compte comme une lecture : l'empreinte s'élargit à tort.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main : chaque nom n'est suivi qu'une fois.
      [sort: non]
    """
    ou = {}
    for i, instruction in enumerate(arbre.body):
        for nom in noms_poses(instruction):
            ou.setdefault(nom, set()).add(i)
    lus = set()
    for a in autres:
        for n in ast.walk(a):
            if isinstance(n, ast.Attribute):
                lus.add(n.attr)
            elif isinstance(n, ast.ImportFrom) and n.module == "CONTRATS_DES_FICHIERS":
                lus |= {x.name for x in n.names}
            elif isinstance(n, ast.Constant) and isinstance(n.value, str):
                lus.add(n.value)
    a_voir, gardes = [x for x in lus if x in ou], set()
    vus = set(a_voir)
    while a_voir:
        for i in ou[a_voir.pop()] - gardes:
            gardes.add(i)
            for n in ast.walk(arbre.body[i]):
                if isinstance(n, ast.Name) and n.id in ou and n.id not in vus:
                    vus.add(n.id)
                    a_voir.append(n.id)
    return [arbre.body[i] for i in sorted(gardes)]


def noms_cites(arbre):
    """Rend les noms de fichiers qu'un programme écrit dans son code, en entier ou par leur début.

    ① RÔLE — Trouver ce que lit le calcul sans en tenir la liste à la main.
    ② CONTEXTE D'APPEL — `empreintes_du_calcul`, une fois par programme.
    ③ ENTRÉE — `arbre` : un arbre syntaxique.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de textes, espaces changés en soulignés. Exemple : {« BAREME_FRAIS.csv »,
      « REFERENTIEL_VALEURS »}.
      [rend: 1]
    ⑥ TRAITEMENT — chaque texte du code, les textes explicatifs exclus : les NOM_ENTIER qu'il contient, et lui-même s'il
      est un DEBUT_DE_NOM.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge cherche « REFERENTIEL_VALEURS » par son début : ne suivre que les noms entiers laissait le
      référentiel hors de l'empreinte (relecture du 23-12-2026, I2).
    ⑨ CE QUI CLOCHE — Un texte qui ressemble à un début de nom élargit l'empreinte à tort.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    seuls = {id(n.value) for n in ast.walk(arbre) if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)}
    noms = set()
    for n in ast.walk(arbre):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in seuls:
            noms |= set(NOM_ENTIER.findall(n.value))
            if DEBUT_DE_NOM.fullmatch(n.value):
                noms.add(n.value.replace(" ", "_"))
    return noms


def fichiers_qui_commencent(racine, dossiers, noms):
    """Rend les fichiers de quelques dossiers dont le nom est, ou commence par, un des noms donnés.

    ① RÔLE — Passer des noms cités aux fichiers.
    ② CONTEXTE D'APPEL — `empreintes_du_calcul` : les données, puis les programmes cherchés par leur début.
    ③ ENTRÉE — `racine` ; `dossiers` : exemple (« donnees », « temoins », « gouvernance ») ; `noms` : `noms_cites`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de chemins relatifs à la racine.
      [rend: 1]
    ⑥ TRAITEMENT — parcourir ; espaces et soulignés se valent (R-719) ; les caches de Python sont ignorés.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Commence par » couvre aussi le sceau d'un fichier figé : « X.csv » nommé, « X.csv.fige.json » lu.
    ⑨ CE QUI CLOCHE — Deux fichiers de même début comptent tous les deux.
    ⑩ EFFET — Parcourt les dossiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    debuts, trouves = tuple(noms), set()
    for dossier in dossiers:
        for d, sous, fichiers in os.walk(os.path.join(racine, dossier)):
            sous[:] = [s for s in sous if s != "__pycache__"]
            trouves |= {os.path.relpath(os.path.join(d, f), racine).replace(os.sep, "/") for f in fichiers
                        if f.replace(" ", "_").startswith(debuts)}
    return trouves


def valeur_lue(racine, sid, lecture):
    """Rend la valeur que le jeu tire d'un registre partagé, en appelant la fonction du jeu.

    ① RÔLE — Remplacer l'empreinte d'un fichier qui change chaque soir par celle de ce que le calcul en lit.
    ② CONTEXTE D'APPEL — `empreintes_du_calcul`, une fois par registre de C.CARNET_LU_AUTREMENT que le calcul nomme.
    ③ ENTRÉE — `racine` ; `sid` : la fiche jouée ; `lecture` : « MODULE.fonction », tel qu'écrit au contrat.
    ④ CONDITIONS D'ENTRÉE — La fonction est une des quatre connues ici.
    ⑤ SORTIE — UNE valeur : un objet qui s'écrit en JSON.
      [rend: 1]
    ⑥ TRAITEMENT — appeler la fonction avec ses arguments ; pour les opérations sur titre, l'ensemble des noms est trié.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : lire le REGISTRE autrement que le jeu donnerait un jour une autre valeur.
    ⑨ CE QUI CLOCHE — Les fonctions sont celles du dépôt de ce programme, appliquées aux fichiers de `racine`. La
      déclaration lue est la dernière à cet instant ; le motif d'une absence, qui porte l'heure, est remplacé par un mot.
    ⑩ EFFET — Celui de la fonction : elle lit.
    ⑪ TERMINAISON — Rend la main, ou lève ce que lève la fonction ; KeyError si la lecture est inconnue.
      [sort: non]
    """
    import COURBE_DES_CALCULS
    import JOUER_LES_VERSIONS as JOUER
    import JUGE_DES_STRATEGIES as J
    import MODULE_JUGEMENT

    def operations():
        """Les opérations sur titre que la courbe des calculs applique aux cours.

        ① RÔLE — La valeur lue à la place du fichier maître.
        ② CONTEXTE D'APPEL — `valeur_lue`.
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : [les noms triés, {nom : opérations}].
          [rend: 1]
        ⑥ TRAITEMENT — `COURBE_DES_CALCULS.lire_les_operations`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main ou lève.
          [sort: non]
        """
        noms, ops = COURBE_DES_CALCULS.lire_les_operations(racine)
        return [sorted(noms), ops]

    return {
        "COURBE_DES_CALCULS.lire_les_operations": operations,
        "JUGE_DES_STRATEGIES.empreinte_des_reglages":
            lambda: J.empreinte_des_reglages(V.fiche_du_registre(racine, sid), J.lire_module_du_jour(racine))[0],
        "JOUER_LES_VERSIONS.case_des_types_de_la_declaration":
            lambda: JOUER.case_des_types_de_la_declaration(racine, sid, C, datetime.now(PARIS).isoformat(
                timespec="seconds"))[0] or "AUCUN DÉCOUPAGE NOMMÉ",
        "JOUER_LES_VERSIONS.seuil_du_type_perdant": lambda: JOUER.seuil_du_type_perdant(racine, MODULE_JUGEMENT),
    }[lecture]()


def empreintes_du_calcul(racine, module_signal, sid):
    """Rend le détail, fichier par fichier, du code de calcul et des données qu'il nomme.

    ① RÔLE — Dire avec quel code et quelles données une version est calculée.
    ② CONTEXTE D'APPEL — `empreintes_du_lancement` ; l'épreuve N20.
    ③ ENTRÉE — `racine` : la copie du dépôt qui joue ; `module_signal` : le programme du signal, tel qu'écrit au
      registre ; `sid` : la fiche jouée.
    ④ CONDITIONS D'ENTRÉE — programmes/JOUER_LES_VERSIONS.py existe sous la racine.
    ⑤ SORTIE — UNE valeur : la liste triée des triplets (nature, fichier, empreinte), au contrat EMPREINTES_DU_CALCUL.
      [rend: 1]
    ⑥ TRAITEMENT — ① les programmes : partir de DEPART_DU_CALCUL et du signal, suivre `COPIE.dependances` et les
      programmes cherchés par leur début, sans entrer dans NON_SUIVIS, ni dans LECTEUR_DES_AVIS si la fiche ne demande
      pas les avis (une fiche absente du registre est comptée comme les demandant) ; du contrat, qui les nomme tous, les seules
      instructions lues par ces programmes (`contrat_lu`) · ② l'empreinte de chacun, sans ses textes explicatifs · ③ les données
      que ces programmes et le contrat nomment, sha256 abrégé · ④ pour celles de C.CARNET_LU_AUTREMENT, la valeur lue à
      la place, ou rien si le jeu ne les ouvre jamais.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le détail se garde au carnet : il permet de nommer ce qui a changé entre deux lancements.
    ⑨ CE QUI CLOCHE — ⑨ ① et ② de l'en-tête.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; lève V.Impossible si un programme ou une donnée ne se lit pas.
      [sort: non]
    """
    import JUGE_DES_STRATEGIES as J
    fiche = V.fiche_du_registre(racine, sid, absente_permise=True)
    non_suivis = NON_SUIVIS | (set() if fiche is None or J.demande_les_avis(fiche) else {LECTEUR_DES_AVIS})
    try:
        a_lire = [DEPART_DU_CALCUL] + ([os.path.normpath(module_signal).replace(os.sep, "/")] if module_signal else [])
        textes, noms = {}, set()
        while a_lire:
            p = a_lire.pop()
            if p in textes:
                continue
            with open(os.path.join(racine, p), encoding="utf-8") as fh:
                textes[p] = fh.read()
            if p != CONTRAT:
                cites = noms_cites(ast.parse(textes[p]))
                noms |= cites
                a_lire.extend((COPIE.dependances(racine, p) | {f for f in fichiers_qui_commencent(
                    racine, ("programmes",), {n for n in cites if "." not in n}) if f.endswith(".py")})
                    - non_suivis)
        contrat = textes.pop(CONTRAT, None)
        if contrat is not None:
            lues = contrat_lu(ast.parse(contrat), [ast.parse(t) for t in textes.values()])
            noms |= noms_cites(ast.Module(body=lues, type_ignores=[]))
            textes[CONTRAT] = "\n".join(ast.get_source_segment(contrat, i) for i in lues)
        lignes = [("code", p, LIRE_LE_CODE.empreinte_du_code(t)) for p, t in textes.items()]
        for f in fichiers_qui_commencent(racine, ("donnees", "temoins", "gouvernance"), noms):
            if f not in C.CARNET_LU_AUTREMENT:
                lignes.append(("donnees", f, sha256_du_fichier(os.path.join(racine, f))[:16]))
            elif C.CARNET_LU_AUTREMENT[f][0]:
                lignes.append(("lecture", f, court(valeur_lue(racine, sid, C.CARNET_LU_AUTREMENT[f][0]))))
    except (OSError, SyntaxError, ValueError, KeyError, AttributeError) as e:
        raise V.Impossible("carnet : code ou données du calcul illisibles sous %s (%s: %s)" % (racine, type(e).__name__, e))
    return sorted(lignes)


def empreinte_de_la_regle_du_tri(racine):
    """Rend l'empreinte de ce qui trie les résultats : le programme du tri et son seuil provisoire.

    ① RÔLE — Distinguer « rejouer » et « retrier » : la règle du tri ne change aucun résultat joué.
    ② CONTEXTE D'APPEL — `empreintes_du_lancement`.
    ③ ENTRÉE — `racine` : la copie du dépôt.
    ④ CONDITIONS D'ENTRÉE — Le programme du tri existe.
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux.
      [rend: 1]
    ⑥ TRAITEMENT — l'empreinte du code du premier fichier de REGLE_DU_TRI, le sha256 du second (« ABSENT » s'il manque).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecture du 23-12-2026, I3 : dire « même code » quand le tri avait changé était faux.
    ⑨ CE QUI CLOCHE — Le jour où le critère du tri vivra au REGISTRE, il faudra en lire la valeur ici, par
      TRIER_LES_VARIANTES.lire_le_critere.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    code, seuil = (os.path.join(racine, f) for f in REGLE_DU_TRI)
    try:
        with open(code, encoding="utf-8") as fh:
            return court([LIRE_LE_CODE.empreinte_du_code(fh.read()),
                          sha256_du_fichier(seuil) if os.path.exists(seuil) else "ABSENT"])
    except (OSError, SyntaxError, ValueError) as e:
        raise V.Impossible("carnet : règle du tri illisible sous %s (%s: %s)" % (racine, type(e).__name__, e))


def empreinte_de_tout_le_lancement(empreinte_de_la_fiche, combinatoire):
    """Rend l'empreinte des réglages de tout un lancement.

    ① RÔLE — Reconnaître deux lancements aux mêmes réglages, même sous deux noms.
    ② CONTEXTE D'APPEL — `empreintes_du_lancement`, `composer`.
    ③ ENTRÉE — `empreinte_de_la_fiche` : seize caractères ; `combinatoire` : les lignes du tableau des versions.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : seize caractères, ou INCONNU si l'empreinte de la fiche l'est.
      [rend: 1]
    ⑥ TRAITEMENT — chaque version réduite à ses réglages (NOMS_DE_LA_COMBINATOIRE retirés), triées, avec la fiche.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — TOUTES les versions ensemble : la probabilité p70 d'une version dépend du nombre de versions, et la fin
      de la période jouée de la plus longue durée ; une partie des versions rejouée seule n'est pas le même calcul.
    ⑨ CE QUI CLOCHE — Une fiche de base différente aux versions identiques donne une autre empreinte : on rejoue.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if empreinte_de_la_fiche == INCONNU:
        return INCONNU
    return court([empreinte_de_la_fiche, sorted(
        sorted((k, v or "") for k, v in l.items() if k not in NOMS_DE_LA_COMBINATOIRE) for l in combinatoire)])


def empreintes_du_lancement(racine, sid, ch):
    """Rend les empreintes du calcul qu'un lancement va faire, AVANT de le faire.

    ① RÔLE — Donner de quoi interroger le carnet.
    ② CONTEXTE D'APPEL — `LANCER_UNE_STRATEGIE.consulter_le_carnet` ; `empreintes_au_commit`, pour l'import.
    ③ ENTRÉE — `racine` : la copie du dépôt ; `sid` : l'identifiant de la fiche ; `ch` : le dossier de la chaîne.
    ④ CONDITIONS D'ENTRÉE — Les étapes ⓪ et ① de la chaîne sont faites (cours fixés, combinatoire écrite).
    ⑤ SORTIE — UNE valeur : un dictionnaire — les quatre EMPREINTES_DU_MEME_CALCUL, `empreinte_de_la_fiche`,
      `empreinte_de_la_regle_du_tri`, `cours_joues` et `detail` (la liste d'`empreintes_du_calcul`).
      [rend: 1]
    ⑥ TRAITEMENT — ① la fiche au registre et son empreinte par le juge · ② la combinatoire · ③ les cours fixés à ⓪, leur
      empreinte jusqu'à la fin écrite dans la fiche, par la fonction de JOUER ; une fiche sans période lisible : le
      fichier entier · ④ `empreintes_du_calcul`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les fonctions sont celles qui écrivent les colonnes des résultats (R-708) : `composer` les confronte.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible.
      [sort: non]
    """
    import ENCHAINER_LA_MOULINETTE as E
    import JOUER_LES_VERSIONS as JOUER
    import JUGE_DES_STRATEGIES as J
    t = V.temoins(ch)
    if "1-decliner" not in t:
        raise V.Impossible("carnet : la combinatoire de %s n'est pas faite (étape ①)" % ch)
    try:
        fiche = V.fiche_du_registre(racine, sid)
        de_la_fiche = J.empreinte_des_reglages(fiche, J.lire_module_du_jour(racine))[0]
        options = E.options_de_cours(ch)
        cours = options[0].split("=", 1)[1] if options else os.path.relpath(J.fichiers_de_cours(racine)[0], racine)
        jouable, _manques, bornes = J.porte_0(dict(fiche))
        fin = bornes[1] if jouable else "9999-12-31"
        des_cours = JOUER.empreinte_des_cours_jusqu_a(os.path.join(racine, cours), fin)
    except (OSError, ValueError, ImportError, FileNotFoundError) as e:
        raise V.Impossible("carnet : fiche ou cours de %s illisibles (%s: %s)" % (sid, type(e).__name__, e))
    detail = empreintes_du_calcul(racine, J.declaration_du_signal(fiche)[0], sid)
    return {"empreinte_de_la_fiche": de_la_fiche, "cours_joues": cours, "empreinte_des_cours": des_cours,
            "empreinte_des_reglages": empreinte_de_tout_le_lancement(
                de_la_fiche, V.lire(os.path.join(ch, t["1-decliner"][0]))),
            "empreinte_du_code": court([l for l in detail if l[0] == "code"]),
            "empreinte_des_donnees": court([l for l in detail if l[0] != "code"]),
            "empreinte_de_la_regle_du_tri": empreinte_de_la_regle_du_tri(racine),
            "detail": [list(l) for l in detail]}


def masquer(texte):
    """Rend un message sans aucun jeton de connexion.

    ① RÔLE — Un jeton porté par l'adresse d'un dépôt ne sort ni à l'écran ni dans l'état d'un lancement.
    ② CONTEXTE D'APPEL — `git`, `sommet`, `ranger`, `main` ; LANCER_UNE_STRATEGIE, avant d'écrire l'état.
    ③ ENTRÉE — `texte` : un message, une erreur de git.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte masqué.
      [rend: 1]
    ⑥ TRAITEMENT — `ENVOYER_LES_EPREUVES_SUR_GITHUB.masquer`, le seul masque du dépôt.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708. Relecture du 23-12-2026, I6.
    ⑨ CE QUI CLOCHE — Celui du masque.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import ENVOYER_LES_EPREUVES_SUR_GITHUB
    return ENVOYER_LES_EPREUVES_SUR_GITHUB.masquer(texte)


def git(depot, *args, entree=None, delai=None):
    """Lance git dans le dépôt et rend sa sortie, ou lève.

    ① RÔLE — Une seule façon d'échouer pour tous les appels git du carnet.
    ② CONTEXTE D'APPEL — Toutes les fonctions qui lisent ou écrivent la branche.
    ③ ENTRÉE — `depot` ; `args` : la commande ; `entree` : des octets pour l'entrée standard, ou None ; `delai` : en
      secondes pour un appel au réseau, None pour un appel local.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les octets de la sortie standard.
      [rend: 1]
    ⑥ TRAITEMENT — `REGISTRE.lancer_git` ; un code non nul lève.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : une lecture ratée ne passe jamais pour un carnet vide.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de la commande.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    code, sortie, err = REGISTRE.lancer_git(depot, list(args), entree, delai)
    if code != 0:
        raise V.Impossible("carnet : git %s a rendu %d : %s" % (args[0], code, masquer(err.strip())[:200]))
    return sortie


def refuser_une_histoire_coupee(depot, haut):
    """Lève si l'histoire du carnet est coupée dans ce clone.

    ① RÔLE — Ne pas prendre un clone superficiel pour un carnet abîmé, ni pour un carnet sain.
    ② CONTEXTE D'APPEL — `sommet`, quand le premier commit manque ; `controler`, avant de lire l'ajout seul.
    ③ ENTRÉE — `depot` ; `haut` : le sommet du carnet.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — les commits où git a coupé l'histoire (fichier « shallow »), confrontés à ceux du carnet.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un clone coupé AILLEURS que dans l'histoire du carnet reste contrôlable (cas réel du 23-12-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    coupures = os.path.join(depot, git(depot, "rev-parse", "--git-path", "shallow").decode().strip())
    if os.path.exists(coupures):
        with open(coupures, encoding="utf-8") as fh:
            if set(fh.read().split()) & set(git(depot, "rev-list", haut).decode().split()):
                raise V.Impossible("carnet : histoire coupée (clone superficiel), l'ajout seul ne peut pas être contrôlé")


def premier_commit(depot):
    """Rend le premier commit du carnet, tel que le fichier des réglages le porte, ou « » s'il n'est pas encore écrit.

    ① RÔLE — L'ancre qui prouve à un clone neuf que le carnet existe, et que c'est le même.
    ② CONTEXTE D'APPEL — `sommet`.
    ③ ENTRÉE — `depot` : un clone du dépôt privé, dont le disque porte donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 40 caractères hexadécimaux, ou « ».
      [rend: 1]
    ⑥ TRAITEMENT — la ligne C.CLE_DU_PREMIER_COMMIT_DU_CARNET, par la lecture unique des réglages (`REGISTRE._reglage`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — I1 de la relecture du 23-12-2026.
    ⑨ CE QUI CLOCHE — Une clé écrite deux fois se lit « pas encore écrite » : le contrôle est alors impossible, pas vert.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible si la valeur n'est pas un commit.
      [sort: non]
    """
    ligne, _raison = REGISTRE._reglage(depot, C.CLE_DU_PREMIER_COMMIT_DU_CARNET, REGISTRE.ADRESSE)
    if ligne is None:
        return ""
    if not re.fullmatch(r"[0-9a-f]{40}", ligne["valeur"]):
        raise V.Impossible("carnet : %s = %r n'est pas un commit de 40 caractères" % (
            C.CLE_DU_PREMIER_COMMIT_DU_CARNET, ligne["valeur"]))
    return ligne["valeur"]


def sommet(depot, premier_import=False):
    """Rend le commit au sommet du carnet, lu au dépôt distant.

    ① RÔLE — Voir l'état réel du carnet, le même pour tout clone.
    ② CONTEXTE D'APPEL — `lire_l_index`, `detail_du_lancement`, `inscrire`, `controler`.
    ③ ENTRÉE — `depot` : un clone du dépôt privé ; `premier_import` : vrai à l'installation seulement, avant que le
      premier commit du carnet soit écrit aux réglages.
    ④ CONDITIONS D'ENTRÉE — Son dépôt distant est le dépôt commun (`REGISTRE._depot_commun`).
    ⑤ SORTIE — UNE valeur : un commit de 40 caractères ; « » sous `premier_import` seulement, si la branche n'existe pas.
      [rend: 1]
    ⑥ TRAITEMENT — ① le dépôt commun, sinon refus · ② le premier commit (`premier_commit`) : pas écrit et pas
      `premier_import` → V.Impossible, jamais « carnet vide » ; écrit et `premier_import` → V.Impossible · ③ `ls-remote` ;
      branche absente → CarnetAbime (« » sous `premier_import`) · ④ `fetch` sans forçage (une réécriture le fait
      échouer) · ⑤ le premier commit doit être dans l'histoire du sommet, sinon CarnetAbime.
    ⑦ UNITÉ — secondes (DELAI_DU_RESEAU par appel).
    ⑧ POURQUOI — Une branche locale du même nom n'est jamais lue : deux sources du carnet divergeraient.
    ⑨ CE QUI CLOCHE — ⑨ ⑨ de l'en-tête.
    ⑩ EFFET — Met à jour la référence de suivi du carnet.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible (dont CarnetAbime).
      [sort: non]
    """
    commun, raison = REGISTRE._depot_commun(depot)
    if not commun:
        raise V.Impossible("carnet : " + masquer(raison))
    ancre = premier_commit(depot)
    if bool(ancre) == bool(premier_import):
        raise V.Impossible("carnet : --premier-import est refusé, %s est déjà écrit" % C.CLE_DU_PREMIER_COMMIT_DU_CARNET
                           if ancre else "carnet : %s n'est pas écrit dans %s, rien ne prouve que le carnet est entier" % (
                               C.CLE_DU_PREMIER_COMMIT_DU_CARNET, REGISTRE.REGLAGES))
    distant = C.BRANCHE_PRINCIPALE.split("/", 1)[0]
    ref, suivi = "refs/heads/" + C.BRANCHE_DU_CARNET, "refs/remotes/%s/%s" % (distant, C.BRANCHE_DU_CARNET)
    code, _s, err = REGISTRE.lancer_git(depot, ["ls-remote", "--exit-code", distant, ref], delai=DELAI_DU_RESEAU)
    if code == 2:
        if premier_import:
            return ""
        raise CarnetAbime("carnet : la branche %s a DISPARU du dépôt distant" % C.BRANCHE_DU_CARNET)
    if code != 0:
        raise V.Impossible("carnet : dépôt distant illisible (ls-remote, code %d) : %s" % (code, masquer(err.strip())[:200]))
    git(depot, "fetch", "--quiet", "--no-tags", distant, "%s:%s" % (ref, suivi), delai=DELAI_DU_RESEAU)
    haut = git(depot, "rev-parse", "--verify", suivi + "^{commit}").decode().strip()
    if ancre and REGISTRE.lancer_git(depot, ["merge-base", "--is-ancestor", ancre, haut])[0] != 0:
        refuser_une_histoire_coupee(depot, haut)
        raise CarnetAbime("carnet : la branche %s ne contient plus son premier commit %s : elle a été REMPLACÉE" % (
            C.BRANCHE_DU_CARNET, ancre[:9]))
    return haut


def lire_table(octets, champs, quoi):
    """Rend les lignes d'une table du carnet, son en-tête confronté au contrat.

    ① RÔLE — Refuser une table qui n'est pas celle du contrat.
    ② CONTEXTE D'APPEL — `index_au_commit`, `detail_du_lancement`.
    ③ ENTRÉE — `octets` ; `champs` : l'en-tête attendu ; `quoi` : le nom de la table, pour le message.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes, des dictionnaires.
      [rend: 1]
    ⑥ TRAITEMENT — csv ; un en-tête différent, une case en trop ou manquante lèvent.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Chaque bout se confronte au contrat » (instructions du projet, §7).
    ⑨ CE QUI CLOCHE — Une colonne ajoutée au contrat rendra illisibles les tables écrites avant : prévoir la lecture des
      deux en-têtes ce jour-là.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    lecteur = csv.DictReader(io.StringIO(octets.decode("utf-8"), newline=""))
    lignes = list(lecteur)
    if lecteur.fieldnames != list(champs) or any(None in l or None in l.values() for l in lignes):
        raise V.Impossible("carnet : %s ne suit pas son contrat (en-tête lu : %s)" % (quoi, lecteur.fieldnames))
    return lignes


def ecrire_table(lignes, champs, entete=True):
    """Rend les octets d'une table du carnet.

    ① RÔLE — L'écriture, au même contrat que la lecture.
    ② CONTEXTE D'APPEL — `ranger`, `composer`.
    ③ ENTRÉE — `lignes` : des dictionnaires ; `champs` ; `entete` : écrire l'en-tête ou non (ajout à une table existante).
    ④ CONDITIONS D'ENTRÉE — Chaque ligne porte exactement les champs, sinon ValueError ou KeyError.
    ⑤ SORTIE — UNE valeur : des octets UTF-8.
      [rend: 1]
    ⑥ TRAITEMENT — csv, fins de ligne « \\n ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    s = io.StringIO(newline="")
    w = csv.writer(s, lineterminator="\n")
    if entete:
        w.writerow(champs)
    for l in lignes:
        if set(l) != set(champs):
            raise ValueError("carnet : colonnes %s hors du contrat" % sorted(set(l) ^ set(champs)))
        w.writerow([l[c] for c in champs])
    return s.getvalue().encode("utf-8")


def index_au_commit(depot, commit):
    """Rend l'index du carnet à un commit.

    ① RÔLE — La liste des lancements rangés.
    ② CONTEXTE D'APPEL — `lire_l_index`, `ranger`, `controler`.
    ③ ENTRÉE — `depot` ; `commit` : le sommet du carnet, ou « ».
    ④ CONDITIONS D'ENTRÉE — Le commit est dans le clone.
    ⑤ SORTIE — UNE valeur : la liste des lignes, vide si le carnet n'existe pas.
      [rend: 1]
    ⑥ TRAITEMENT — `git show`, puis `lire_table`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    if not commit:
        return []
    return lire_table(git(depot, "show", "%s:%s" % (commit, C.INDEX_DU_CARNET)), C.CARNET_DES_RESULTATS, C.INDEX_DU_CARNET)


def lire_l_index(depot):
    """Rend l'index du carnet tel que le dépôt distant et ce clone le portent.

    ① RÔLE — La lecture du carnet, pour qui n'écrit pas.
    ② CONTEXTE D'APPEL — `chercher`, `main`.
    ③ ENTRÉE — `depot`.
    ④ CONDITIONS D'ENTRÉE — Celles de `sommet`.
    ⑤ SORTIE — UNE valeur : la liste des lignes de l'index.
      [rend: 1]
    ⑥ TRAITEMENT — `sommet`, puis `index_au_commit`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `sommet`.
    ⑪ TERMINAISON — Celle de `sommet`.
      [sort: non]
    """
    return index_au_commit(depot, sommet(depot))


def ou_lire(ligne):
    """Rend la commande qui affiche les résultats d'une ligne de l'index.

    ① RÔLE — Montrer OÙ est le résultat déjà obtenu.
    ② CONTEXTE D'APPEL — `chercher`, l'usage --index.
    ③ ENTRÉE — `ligne` : une ligne de l'index.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la commande, à lancer dans un clone du dépôt privé.
      [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if ligne["resultat"] == C.CARNET_TEMOIN:
        return "git show %s/%s:%s/%s_%s.csv" % (C.BRANCHE_PRINCIPALE.split("/", 1)[0], C.BRANCHE_DU_CARNET, ligne["id_lancement"],
                                                C.ESSAI_D_UN_TEMOIN, ligne["strategie"])
    if ligne["resultat"] != C.CARNET_VERSIONS_JOUEES:
        return "aucun fichier de résultats : %s" % ligne["resultat"]
    return "git show %s/%s:%s/RESULTATS_%s_%s.csv" % (C.BRANCHE_PRINCIPALE.split("/", 1)[0], C.BRANCHE_DU_CARNET,
                                                      ligne["id_lancement"], ligne["strategie"], ligne["essai"])


def detail_du_lancement(depot, ligne):
    """Rend le détail des empreintes de code et de données d'un lancement rangé.

    ① RÔLE — Nommer ce qui a changé depuis.
    ② CONTEXTE D'APPEL — `chercher`.
    ③ ENTRÉE — `depot` ; `ligne` : une ligne de l'index.
    ④ CONDITIONS D'ENTRÉE — `lire_l_index` vient d'être appelé sur ce dépôt.
    ⑤ SORTIE — UNE valeur : {(nature, fichier) : empreinte}, vide si le détail est INCONNU.
      [rend: 1]
    ⑥ TRAITEMENT — `git show` au sommet, `lire_table`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `sommet`.
    ⑪ TERMINAISON — Celle de `sommet`.
      [sort: non]
    """
    octets = git(depot, "show", "%s:%s/%s" % (sommet(depot), ligne["id_lancement"], DETAIL))
    return {(l["nature"], l["fichier"]): l["empreinte"] for l in lire_table(octets, C.EMPREINTES_DU_CALCUL, DETAIL)}


def chercher(depot, empreintes):
    """Rend les lancements du carnet qui sont le même calcul, et ceux qui n'en diffèrent que par le code ou les données.

    ① RÔLE — Répondre à « a-t-on déjà joué cela ? » avant de dépenser des heures de calcul.
    ② CONTEXTE D'APPEL — `LANCER_UNE_STRATEGIE.consulter_le_carnet`.
    ③ ENTRÉE — `depot` ; `empreintes` : le dictionnaire d'`empreintes_du_lancement`.
    ④ CONDITIONS D'ENTRÉE — Celles de `sommet`.
    ⑤ SORTIE — DEUX valeurs : la liste des lignes identiques sur les quatre EMPREINTES_DU_MEME_CALCUL ; la liste des
      couples (ligne, fichiers changés) aux mêmes réglages et aux mêmes cours seulement.
      [rend: 2]
    ⑥ TRAITEMENT — les lancements ABANDONNÉS sont ignorés ; comparer ligne à ligne ; INCONNU n'est égal à rien, pas même à INCONNU ; pour les proches, la liste des
      fichiers dont l'empreinte diffère, ou INCONNU.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les proches se MONTRENT sans bloquer : le code ou une donnée a changé, rejouer peut avoir un sens, et
      Jean-Luc voit ce qui a changé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `sommet`.
    ⑪ TERMINAISON — Celle de `sommet`.
      [sort: non]
    """
    memes, proches = [], []
    for l in lire_l_index(depot):
        if l["resultat"] == C.CARNET_ABANDONNE:
            continue
        egales = [k for k in EMPREINTES_DU_MEME_CALCUL if INCONNU not in (l[k], empreintes[k]) and l[k] == empreintes[k]]
        if len(egales) == len(EMPREINTES_DU_MEME_CALCUL):
            memes.append(l)
        elif EMPREINTES_DU_MEME_CALCUL[0] in egales and EMPREINTES_DU_MEME_CALCUL[1] in egales:
            avant = detail_du_lancement(depot, l)
            mien = {(n, f): e for n, f, e in empreintes["detail"]}
            proches.append((l, sorted(f for (n, f) in set(avant) | set(mien) if avant.get((n, f)) != mien.get((n, f)))
                            if avant else [INCONNU]))
    return memes, proches


def composer(ch, empreintes, raison, mention, origine, vide=False):
    """Prépare la ligne d'index et les fichiers d'une chaîne jouée, après les avoir contrôlés.

    ① RÔLE — Ne laisser entrer au carnet que ce que le journal de la chaîne atteste.
    ② CONTEXTE D'APPEL — `ranger`.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `empreintes` : celles relevées AVANT le jeu, ou None (chaîne jouée avant
      le carnet) ; `raison` : celle d'un rejeu voulu, ou « » ; `mention` ; `origine` : LANCEUR ou IMPORT ;
      `vide` : vrai, la fiche n'a produit aucune opération (seul le lanceur, qui vient de recevoir ce code, le sait).
    ④ CONDITIONS D'ENTRÉE — Les étapes « 2-assembler » et « 3-trier » ont leur témoin.
    ⑤ SORTIE — DEUX valeurs : la ligne (CARNET_DES_RESULTATS) et {nom de fichier : octets}.
      [rend: 2]
    ⑥ TRAITEMENT — ⓪ `vide` : ni résultats ni tri à ranger, zéro version, datée de maintenant ; mais une chaîne dont les
      résultats sont assemblés n'est pas vide : on lève · ① chaque fichier rangé relu et comparé à son témoin · ② une
      ligne de résultat par version de la combinatoire · ③ les colonnes d'empreinte des résultats confrontées à celles relevées avant le jeu : un écart lève ;
      sans relevé, elles servent telles quelles, et le code et les données sont INCONNUS · ④ passages, branche, pointe et
      commit lus dans l'état du lanceur ; absents → INCONNU.
    ⑦ UNITÉ — heure de Paris.
    ⑧ POURQUOI — Un résultat rangé sous de mauvaises empreintes ferait refuser à tort, ou accepter à tort, un lancement
      des mois plus tard, quand personne ne pourrait plus le voir.
    ⑨ CE QUI CLOCHE — Des résultats sans colonnes d'empreinte (épreuves) ne sont pas confrontés.
    ⑩ EFFET — Lit la chaîne ; n'y écrit rien.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    t = {l["etape"]: l for l in V.lire(os.path.join(ch, V.JOURNAL), V.CHAMPS)}
    etat = {}
    if os.path.exists(os.path.join(ch, "ETAT_DU_LANCEUR.json")):
        with open(os.path.join(ch, "ETAT_DU_LANCEUR.json"), encoding="utf-8") as fh:
            etat = json.load(fh)
    if vide and "2-assembler" in t:
        raise V.Impossible("carnet : %s a des résultats assemblés, elle ne se range pas « aucune opération »" % ch)
    fichiers = {}
    for etape in ("0-variables-validees", "1-decliner") + (() if vide else ("2-assembler", "3-trier")):
        if etape not in t:
            raise V.Impossible("carnet : étape %s absente du journal de %s, rien n'est rangé" % (etape, ch))
        chemin = os.path.join(ch, t[etape]["fichier"])
        try:
            with open(chemin, "rb") as fh:
                octets = fh.read()
        except OSError as e:
            raise V.Impossible("carnet : %s illisible (%s)" % (chemin, e))
        if hashlib.sha256(octets).hexdigest() != t[etape]["sha256"]:
            raise V.Impossible("carnet : %s a changé depuis son témoin, rien n'est rangé" % chemin)
        fichiers[os.path.basename(chemin)] = octets
    with open(os.path.join(ch, V.JOURNAL), "rb") as fh:
        fichiers[V.JOURNAL] = fh.read()
    combinatoire = V.lire(os.path.join(ch, t["1-decliner"]["fichier"]))
    f_resultats = None if vide else os.path.join(ch, t["2-assembler"]["fichier"])
    resultats = [] if vide else V.lire(f_resultats, ["id_version"])
    if not vide and [l["id_version"] for l in resultats] != [l["id_version"] for l in combinatoire]:
        raise V.Impossible("carnet : %s ne porte pas une ligne par version de la combinatoire" % f_resultats)
    connues = dict(empreintes) if empreintes else {k: INCONNU for k in EMPREINTES_DU_MEME_CALCUL + (
        "empreinte_de_la_fiche", "cours_joues", "empreinte_de_la_regle_du_tri")}
    for col in ("empreinte_de_la_fiche", "empreinte_des_cours", "cours_joues"):
        lues = {l[col] for l in resultats if l.get(col)}
        if len(lues) > 1 or (lues and connues[col] not in (INCONNU, *lues)):
            raise V.Impossible("carnet : %s vaut %s dans les résultats, %s relevé avant le jeu ; rien n'est rangé"
                               % (col, sorted(lues), connues[col]))
        if lues:
            connues[col] = lues.pop()
    reglages = empreinte_de_tout_le_lancement(connues["empreinte_de_la_fiche"], combinatoire)
    if connues["empreinte_des_reglages"] not in (INCONNU, reglages):
        raise V.Impossible("carnet : la combinatoire a changé depuis le relevé fait avant le jeu ; rien n'est rangé")
    passages = {str(p) for cle in ("passages_github", "passages_deja_joues") for p in etat.get(cle, [])}
    passages |= {str(p) for e in etat.get("etapes", []) if e.get("etape") == "recevoir" for p in e.get("arguments", [])}
    au_local = (etat.get("ou_jouer") or {}).get("ou") == "local"
    jeu = etat.get("branche_de_jeu") or {}
    sans = C.CARNET_SANS_PASSAGE if au_local else INCONNU
    f_series = "" if vide else C.chemin_des_series_a_cote(f_resultats)
    sid, essai = os.path.basename(t["1-decliner"]["fichier"])[len("COMBINATOIRE_"):-len(".csv")].rsplit("_", 1)
    joue_le = datetime.now(PARIS).strftime("%Y-%m-%d %Hh%M:%S") if vide else t["2-assembler"]["ecrit_le"]
    quand = joue_le.replace(" ", "_").replace(":", "m")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_\d{2}h\d{2}m\d{2}", quand):
        raise V.Impossible("carnet : date de l'assemblage illisible : %r" % joue_le)
    fichiers[DETAIL] = ecrire_table([dict(zip(C.EMPREINTES_DU_CALCUL, l)) for l in connues.get("detail", [])],
                                    C.EMPREINTES_DU_CALCUL)
    if vide:   # deux résultats vides de la même seconde n'ont aucun octet pour les distinguer : leur calcul et leur raison
        quand += "_vide-" + court([[connues[k] for k in EMPREINTES_DU_MEME_CALCUL], raison])[:8]
    ligne = {"id_lancement": "%s_%s_%s" % (sid, essai, quand), "strategie": sid, "essai": essai, "joue_le": joue_le,
             "versions": str(len(resultats)),
             "retenues_par_le_tri": "0" if vide else str(len(V.lire(os.path.join(ch, t["3-trier"]["fichier"]),
                                                                    ["id_version"]))),
             "resultat": C.RESULTAT_AUCUNE_OPERATION if vide else C.CARNET_VERSIONS_JOUEES,
             "empreinte_des_reglages": reglages, "empreinte_de_la_fiche": connues["empreinte_de_la_fiche"],
             "cours_joues": connues["cours_joues"], "empreinte_des_cours": connues["empreinte_des_cours"],
             "empreinte_du_code": connues["empreinte_du_code"], "empreinte_des_donnees": connues["empreinte_des_donnees"],
             "empreinte_de_la_regle_du_tri": connues["empreinte_de_la_regle_du_tri"],
             "commit_du_code": etat.get("base_des_tranches") or INCONNU,
             "passages_github": " ".join(sorted(passages, key=int)) or sans,
             "branche_des_tranches": jeu.get("branche") or sans, "pointe_des_tranches": jeu.get("pointe") or sans,
             "empreinte_des_series": sha256_du_fichier(f_series) if os.path.isfile(f_series) else INCONNU,
             "empreinte_des_resultats": "" if vide else t["2-assembler"]["sha256"],
             "empreinte_du_tri": "" if vide else t["3-trier"]["sha256"],
             "raison_du_rejeu": raison, "mention": mention, "origine": origine,
             "range_le": datetime.now(PARIS).strftime("%Y-%m-%d %Hh%M:%S")}
    return ligne, fichiers


def ranger(depot, ch, empreintes=None, raison="", mention="", origine="LANCEUR", vide=False, premier_import=False):
    """Range une chaîne jouée au carnet, en ajout seul, et rend sa ligne d'index.

    ① RÔLE — L'entrée d'un résultat.
    ② CONTEXTE D'APPEL — `LANCER_UNE_STRATEGIE.ranger_au_carnet`, après le tri ; l'usage --importer.
    ③ ENTRÉE — `depot` : un clone du dépôt privé ; `ch`, `empreintes`, `raison`, `mention`, `origine`, `vide` : voir
      `composer` ; `premier_import` : voir `sommet`.
    ④ CONDITIONS D'ENTRÉE — Celles de `composer` et de `sommet`.
    ⑤ SORTIE — DEUX valeurs : la ligne d'index, et vrai si elle vient d'être ajoutée (faux : elle y était déjà).
      [rend: 2]
    ⑥ TRAITEMENT — `composer`, puis `inscrire`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui d'`inscrire`.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    return inscrire(depot, *composer(ch, empreintes, raison, mention, origine, vide), premier_import)


def abandonner(depot, pointe, raison, premier_import=False):
    """Déclare au carnet qu'un lancement envoyé sur GitHub ne sera jamais assemblé, et rend sa ligne d'index.

    ① RÔLE — Que « à vérifier » veuille dire quelque chose : un abandon connu ne se signale plus chaque soir.
    ② CONTEXTE D'APPEL — L'usage --abandonner.
    ③ ENTRÉE — `depot` ; `pointe` : le commit de la branche de jeu ; `raison` : pourquoi, en une phrase ;
      `premier_import` : voir `sommet`. Exemple réel : 1e2ac391e8c3…, IND-003-RETEST E01, série du 21-12-2026 remplacée
      par celle du 22-12-2026.
    ④ CONDITIONS D'ENTRÉE — Le commit est dans le clone et porte C.STRATEGIE_A_JOUER.
    ⑤ SORTIE — DEUX valeurs : celles d'`inscrire`.
      [rend: 2]
    ⑥ TRAITEMENT — ① la stratégie et l'essai LUS dans le commit, jamais donnés à la main · ② refus si la pointe est déjà
      celle d'un résultat rangé · ③ une ligne de zéro version, datée du commit, toutes empreintes INCONNUES, la pointe et
      la raison dans la mention ; le dossier garde C.STRATEGIE_A_JOUER.
    ⑦ UNITÉ — heure de Paris.
    ⑧ POURQUOI — I2 de la relecture du 23-12-2026.
    ⑨ CE QUI CLOCHE — L'abandon est une déclaration : rien ne prouve que le lancement n'aurait pas pu finir.
    ⑩ EFFET — Celui d'`inscrire`.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible ou ValueError (JSON illisible).
      [sort: non]
    """
    if not re.fullmatch(r"[0-9a-f]{40}", pointe):
        raise V.Impossible("carnet : %r n'est pas un commit de 40 caractères" % pointe)
    octets = git(depot, "show", "%s:%s" % (pointe, C.STRATEGIE_A_JOUER))
    jeu = json.loads(octets)
    if any(l["pointe_des_tranches"] == pointe and l["resultat"] != C.CARNET_ABANDONNE
           for l in index_au_commit(depot, sommet(depot, premier_import))):
        raise V.Impossible("carnet : %s est la pointe d'un résultat rangé, pas un abandon" % pointe[:9])
    joue_le = datetime.fromtimestamp(int(git(depot, "show", "-s", "--format=%ct", pointe)), PARIS)
    ligne = dict.fromkeys(C.CARNET_DES_RESULTATS, INCONNU)
    ligne.update(id_lancement="%s_%s_%s" % (jeu["strategie"], jeu["essai"], joue_le.strftime("%Y-%m-%d_%Hh%Mm%S")),
                 strategie=jeu["strategie"], essai=jeu["essai"], joue_le=joue_le.strftime("%Y-%m-%d %Hh%M:%S"),
                 versions="0", retenues_par_le_tri="0", resultat=C.CARNET_ABANDONNE, pointe_des_tranches=pointe,
                 empreinte_des_resultats="", empreinte_du_tri="", raison_du_rejeu="",
                 mention="ABANDONNÉ, pointe %s : %s" % (pointe, raison), origine="DÉCLARATION",
                 range_le=datetime.now(PARIS).strftime("%Y-%m-%d %Hh%M:%S"))
    return inscrire(depot, ligne, {os.path.basename(C.STRATEGIE_A_JOUER): octets}, premier_import)


def ranger_un_temoin(depot, chemin, mention=""):
    """Range une mesure témoin au carnet, marquée comme jamais retenue, et rend sa ligne d'index.

    ① RÔLE — Garder au dépôt une mesure qui aide à lire un résultat, sans qu'elle en soit un.
    ② CONTEXTE D'APPEL — L'usage --temoin.
    ③ ENTRÉE — `depot` ; `chemin` : un fichier au contrat C.TEMOIN_COMME_LE_LIVRE ; `mention` : une phrase de plus.
    ④ CONDITIONS D'ENTRÉE — Chaque ligne porte C.CARNET_TEMOIN dans sa case « nature ».
    ⑤ SORTIE — DEUX valeurs : celles d'`inscrire`.
      [rend: 2]
    ⑥ TRAITEMENT — lire et confronter au contrat ; une ligne de zéro version et zéro retenue, essai C.ESSAI_D_UN_TEMOIN,
      toutes empreintes INCONNUES sauf celle du fichier ; déjà rangé aux mêmes octets → rien.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Plan de Jean-Luc du 25-12-2026 à 14h47 (A-1656) : « jamais retenue ». INCONNU n'est égal à rien : `chercher`
      n'en fait jamais un résultat déjà joué ; l'essai n'est pas E01 : le séquenceur n'y voit pas un rejeu.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui d'`inscrire`.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible, OSError, ValueError.
      [sort: non]
    """
    with open(chemin, "rb") as fh:
        octets = fh.read()
    table = lire_table(octets, C.TEMOIN_COMME_LE_LIVRE, chemin)
    if not table or {l["nature"] for l in table} != {C.CARNET_TEMOIN} or len({l["strategie"] for l in table}) != 1:
        raise V.Impossible("carnet : %s n'est pas un fichier de témoins, tous marqués « %s », d'une seule stratégie" % (chemin, C.CARNET_TEMOIN))
    sid, empreinte = table[0]["strategie"], hashlib.sha256(octets).hexdigest()
    for l in index_au_commit(depot, sommet(depot)):
        if (l["resultat"], l["empreinte_des_resultats"]) == (C.CARNET_TEMOIN, empreinte):
            return l, False
    maintenant = datetime.now(PARIS)
    ligne = dict.fromkeys(C.CARNET_DES_RESULTATS, INCONNU)
    ligne.update(id_lancement="%s_%s_%s" % (sid, C.ESSAI_D_UN_TEMOIN, maintenant.strftime("%Y-%m-%d_%Hh%Mm%S")), strategie=sid,
                 essai=C.ESSAI_D_UN_TEMOIN, joue_le=maintenant.strftime("%Y-%m-%d %Hh%M:%S"), versions="0",
                 retenues_par_le_tri="0", resultat=C.CARNET_TEMOIN, empreinte_des_resultats=empreinte, empreinte_du_tri="",
                 raison_du_rejeu="", mention=" · ".join([C.CARNET_TEMOIN, *dict.fromkeys(l["temoin"] for l in table), mention][:None if mention else -1]),
                 origine="DÉCLARATION", range_le=maintenant.strftime("%Y-%m-%d %Hh%M:%S"))
    return inscrire(depot, ligne, {"%s_%s.csv" % (C.ESSAI_D_UN_TEMOIN, sid): octets})


def fiche_de_la_chaine(ch, neuve=False):
    """Rend les fichiers de la fiche complète d'une chaîne.

    ① RÔLE — Dire à un seul endroit quels fichiers font la fiche.
    ② CONTEXTE D'APPEL — L'usage --ajouter-la-fiche ; `LANCER_UNE_STRATEGIE.faire_la_fiche`.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `neuve` : vrai si la fiche vient d'être faite et que la stratégie a acheté.
    ④ CONDITIONS D'ENTRÉE — programmes/FAIRE_LA_FICHE_COMPLETE.py y a écrit sa fiche.
    ⑤ SORTIE — UNE valeur : {nom : octets} : le message court « .txt », le tableau « .csv », le texte détaillé et la fourchette
      selon le jour de départ, ces deux derniers absents si la stratégie n'a rien acheté ;
      et ce que le tri a écrit, si la chaîne le porte.
      [rend: 1]
    ⑥ TRAITEMENT — les fichiers C.PREFIXE_DE_LA_FICHE, C.PREFIXE_DE_LA_FOURCHETTE et C.PREFIXE_DE_LA_SORTIE_DU_TRI à la racine du dossier ; `completer` lit le tableau.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Chaque bout se confronte au contrat » (instructions du projet, §7).
    ⑨ CE QUI CLOCHE — Sans `neuve`, une fourchette absente est dite, non refusée : une chaîne dont la fiche date d'avant le 27-12-2026
      n'en a pas.
    ⑩ EFFET — Lit ; affiche.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    fichiers = {}
    for f in sorted(os.listdir(ch)):
        if f.startswith((C.PREFIXE_DE_LA_FICHE, C.PREFIXE_DE_LA_FOURCHETTE, C.PREFIXE_DE_LA_SORTIE_DU_TRI)) and f.endswith((".txt", ".csv")):
            with open(os.path.join(ch, f), "rb") as fh:
                fichiers[f] = fh.read()
    if sorted(f[-4:] for f in fichiers if C.SUFFIXE_DU_DETAIL not in f and f.startswith(C.PREFIXE_DE_LA_FICHE)) != [".csv", ".txt"]:
        raise V.Impossible("carnet : %s ne porte pas une fiche complète (%s)" % (ch, sorted(fichiers)))
    if not any(f.startswith(C.PREFIXE_DE_LA_FOURCHETTE) for f in fichiers):
        if neuve:
            raise V.Impossible("carnet : fiche neuve SANS sa fourchette selon le jour de départ dans %s, rien n'est rangé" % ch)
        print("⚠️ FOURCHETTE ABSENTE de %s : ancienne fiche, ou stratégie qui n'a rien acheté" % ch)
    return fichiers


def completer(depot, id_lancement, fichiers):
    """Ajoute des fichiers au dossier d'un lancement déjà rangé, sans toucher à rien d'autre.

    ① RÔLE — Garder la fiche complète à côté des résultats dont elle vient (A-787 c).
    ② CONTEXTE D'APPEL — `LANCER_UNE_STRATEGIE.faire_la_fiche` ; l'usage --ajouter-la-fiche.
    ③ ENTRÉE — `depot` ; `id_lancement` : celui de l'index ; `fichiers` : {nom : octets}.
    ④ CONDITIONS D'ENTRÉE — Le lancement est à l'index. Si un tableau de fiche nomme les résultats dont il vient, ce sont
      ceux de ce lancement. Un tableau sans ligne (« aucune
      opération ») n'entre jamais dans un lancement qui a des résultats : la vraie fiche, de même nom, serait refusée ensuite.
    ⑤ SORTIE — UNE valeur : vrai si quelque chose vient d'être ajouté, faux si tout y était déjà, aux mêmes octets.
      [rend: 1]
    ⑥ TRAITEMENT — la ligne de l'index ; l'empreinte des résultats du tableau confrontée à la sienne ; `inscrire` en mode
      `complement`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les résultats se rangent AVANT que la fiche soit faite : une fiche qui échoue ne doit pas faire perdre des
      heures de calcul. Un ajout de fichier reste de l'ajout seul : `controler` ne signale que ce qui change ou disparaît.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui d'`inscrire`.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    lignes = [l for l in lire_l_index(depot) if l["id_lancement"] == id_lancement]
    if len(lignes) != 1:
        raise V.Impossible("carnet : %s est %d fois à l'index, rien n'est ajouté" % (id_lancement, len(lignes)))
    for nom, octets in fichiers.items():
        champs = C.FOURCHETTE_SELON_LE_DEPART if nom.startswith(C.PREFIXE_DE_LA_FOURCHETTE) else C.FICHE_COMPLETE
        table = lire_table(octets, champs, nom) if nom.endswith(".csv") else []
        if any("DEMANDÉE" in l.get("roles", "") for l in table):
            raise V.Impossible("carnet : %s montre des versions demandées à la main, pas celles de la règle ; rien n'est ajouté"
                               % nom)
        if nom.endswith(".csv") and not table and lignes[0]["resultat"] == C.CARNET_VERSIONS_JOUEES:
            raise V.Impossible("carnet : %s dit « aucune opération », mais %s a des résultats ; rien n'est ajouté" % (
                nom, id_lancement))
        if {l["empreinte_des_resultats"] for l in table} - {lignes[0]["empreinte_des_resultats"]}:
            raise V.Impossible("carnet : %s vient d'autres résultats que ceux de %s, rien n'est ajouté" % (nom, id_lancement))
    return inscrire(depot, lignes[0], fichiers, complement=True)[1]


def inscrire(depot, ligne, fichiers, premier_import=False, complement=False):
    """Pousse au carnet une ligne d'index et son dossier, en ajout seul.

    ① RÔLE — La SEULE écriture du carnet.
    ② CONTEXTE D'APPEL — `ranger`, `abandonner`, `completer`.
    ③ ENTRÉE — `depot` ; `ligne` : au contrat CARNET_DES_RESULTATS ; `fichiers` : {nom : octets} ; `premier_import` : voir
      `sommet` ; `complement` : vrai, la ligne est déjà à l'index et seuls des fichiers s'ajoutent à son dossier.
    ④ CONDITIONS D'ENTRÉE — Celles de `sommet`.
    ⑤ SORTIE — DEUX valeurs : la ligne d'index, et vrai si elle vient d'être ajoutée (faux : elle y était déjà).
      [rend: 2]
    ⑥ TRAITEMENT — jusqu'à `poussees_des_regards` fois (réglage du registre des essais) : le sommet ; déjà rangé aux mêmes
      octets → rien à faire ; même identifiant et autre contenu → on lève ; sinon un arbre fait de celui du sommet, d'un
      dossier neuf et de l'index allongé d'une ligne (`complement` : du même dossier plus les fichiers qui lui manquent, et
      de l'index tel quel ; un fichier déjà là avec d'autres octets → on lève) ; un commit ; la poussée SANS forçage, puis le sommet RELU au dépôt
      distant (une poussée acceptée mais absente fait échouer cette lecture) ; refusée, ou coupée au délai → attendre un
      peu plus à chaque fois, puis recommencer par la lecture du sommet : une poussée coupée a pu réussir.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un rejeu s'ajoute à côté de l'ancien résultat : son identifiant porte sa date. Un lancement relancé après
      une coupure ne range pas deux fois. Rien n'est écrit sur le disque de travail, comme pour le registre des essais.
    ⑨ CE QUI CLOCHE — ③ de l'en-tête.
    ⑩ EFFET — Écrit des objets git, puis pousse la branche du carnet.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    reglage, motif = REGISTRE._reglage(depot, "poussees_des_regards", REGISTRE.ENTIER_POSITIF)
    if reglage is None:
        raise V.Impossible("carnet : " + motif)
    distant, ref = C.BRANCHE_PRINCIPALE.split("/", 1)[0], "refs/heads/" + C.BRANCHE_DU_CARNET
    refus = []
    for tentative in range(int(reglage["valeur"])):
        time.sleep(ATTENTE_ENTRE_POUSSEES * tentative)
        parent = sommet(depot, premier_import)
        deja = [l for l in index_au_commit(depot, parent) if l["id_lancement"] == ligne["id_lancement"]]
        if deja and (deja[0]["empreinte_des_resultats"], deja[0]["empreinte_du_tri"]) != (
                ligne["empreinte_des_resultats"], ligne["empreinte_du_tri"]):
            raise V.Impossible("carnet : %s y est déjà avec un autre contenu ; rien n'est écrasé" % ligne["id_lancement"])
        garde = {}
        if complement:
            garde = {l.partition("\t")[2]: l for l in git(depot, "ls-tree", "%s:%s" % (
                parent, ligne["id_lancement"])).decode().splitlines()}
            for n in set(fichiers) & set(garde):
                if git(depot, "show", "%s:%s/%s" % (parent, ligne["id_lancement"], n)) != fichiers[n]:
                    raise V.Impossible("carnet : %s/%s y est déjà avec un autre contenu ; rien n'est écrasé" % (
                        ligne["id_lancement"], n))
        if deja and not set(fichiers) - set(garde) or deja and not complement:
            return deja[0], False
        racine, index = [], ecrire_table([], C.CARNET_DES_RESULTATS)
        if parent:
            racine = [l for l in git(depot, "ls-tree", parent).decode().splitlines()
                      if l.partition("\t")[2] != C.INDEX_DU_CARNET]
            index = git(depot, "show", "%s:%s" % (parent, C.INDEX_DU_CARNET))
        if complement:
            racine = [l for l in racine if l.partition("\t")[2] != ligne["id_lancement"]]
        else:
            index += ecrire_table([ligne], C.CARNET_DES_RESULTATS, entete=False)

        def objet(octets):
            """Écrit un objet git et rend son nom.

            ① RÔLE — Poser un fichier dans le dépôt sans passer par le disque de travail.
            ② CONTEXTE D'APPEL — `ranger`.
            ③ ENTRÉE — `octets`.
            ④ CONDITIONS D'ENTRÉE — —
            ⑤ SORTIE — UNE valeur : le nom de l'objet, 40 caractères.
              [rend: 1]
            ⑥ TRAITEMENT — `git hash-object -w --stdin`.
            ⑦ UNITÉ — —
            ⑧ POURQUOI — —
            ⑨ CE QUI CLOCHE — —
            ⑩ EFFET — Écrit un objet git.
            ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
              [sort: non]
            """
            return git(depot, "hash-object", "-w", "--stdin", entree=octets).decode().strip()

        dossier = git(depot, "mktree", entree="".join([l + "\n" for l in garde.values()] + [
            "100644 blob %s\t%s\n" % (objet(o), n) for n, o in sorted(fichiers.items()) if n not in garde]).encode()
                      ).decode().strip()
        racine += ["100644 blob %s\t%s" % (objet(index), C.INDEX_DU_CARNET),
                   "040000 tree %s\t%s" % (dossier, ligne["id_lancement"])]
        arbre = git(depot, "mktree", entree="".join(l + "\n" for l in racine).encode()).decode().strip()
        commit = git(depot, "-c", "user.name=carnet des résultats", "-c", "user.email=carnet@simulation", "commit-tree",
                     arbre, *(["-p", parent] if parent else []), "-m",
                     "Carnet des résultats : %s (%s)" % (ligne["id_lancement"], "fichiers ajoutés" if complement else
                                                         "%s versions" % ligne["versions"])
                     ).decode().strip()
        if len(commit) != 40:
            raise V.Impossible("carnet : commit illisible %r" % commit)   # « push :branche » SUPPRIMERAIT la branche
        code, _s, err = REGISTRE.lancer_git(depot, ["push", "--quiet", distant, "%s:%s" % (commit, ref)],
                                            delai=DELAI_DU_RESEAU)
        if code == 0:
            sommet(depot, premier_import)
            return ligne, True
        refus.append("code %d : %s" % (code, masquer(err.strip())[:200]))
    raise V.Impossible("carnet : %s non rangé, poussée refusée %d fois : %s"
                       % (ligne["id_lancement"], len(refus), " | ".join(refus)))


def controler(depot, chaines=()):
    """Contrôle le carnet et cherche les résultats joués qui n'y sont pas.

    ① RÔLE — Qu'un résultat perdu se voie.
    ② CONTEXTE D'APPEL — L'usage --controler ; le radar, chaque soir (`_maillon_du_carnet` de
      programmes/audit_ecosysteme.py).
    ③ ENTRÉE — `depot` : un clone du dépôt privé ; `chaines` : des dossiers de chaîne à contrôler en plus de ceux que porte
      la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Celles de `sommet`. L'histoire du carnet est entière dans le clone ; celle des autres branches peut être coupée.
    ⑤ SORTIE — DEUX valeurs : `defauts`, la liste des fautes CERTAINES (carnet abîmé, ou résultat assemblé absent) ;
      `a_verifier`, la liste des lancements envoyés sur GitHub sans ligne au carnet (en cours, perdus, ou abandonnés sans le
      dire), précédée de ceux qui y sont sans leur fiche complète.
      [rend: 2]
    ⑥ TRAITEMENT — ⓪ un carnet disparu ou remplacé (CarnetAbime) → ce seul défaut · ① chaque ligne : ses fichiers présents, l'empreinte des résultats et du tri refaite, sa fiche au registre
      (A-768 ⑤) · ② un dossier sans ligne, un identifiant en double · ③ l'ajout seul : aucun fichier modifié ou effacé dans
      l'histoire, aucune ligne de l'index retirée · ④ chaque chaîne au témoin « 2-assembler » : l'empreinte de ses résultats
      à l'index · ⑤ chaque branche de jeu du dépôt distant (`C.branche_de_jeu`) : sa pointe à l'index ·
      ⑥ chaque lancement joué : une fiche complète dans son dossier (A-787).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une branche de jeu ne dit pas si le lancement a fini : la dire « absente » serait affirmer sans savoir.
    ⑨ CE QUI CLOCHE — « Aucun défaut » ne veut pas dire « aucun résultat ne manque » : un résultat dont ni la chaîne ni la branche de jeu n'existent plus ne laisse aucune trace ici.
    ⑩ EFFET — Celui de `sommet`.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    try:
        defauts, haut = [], sommet(depot)
    except CarnetAbime as e:
        return [str(e)], []
    index = index_au_commit(depot, haut)
    fiches = C.fiches_du_registre(os.path.join(depot, *C.REGISTRE_DES_STRATEGIES.split("/")))
    dossiers = set()
    if haut:
        refuser_une_histoire_coupee(depot, haut)
        dossiers = set(git(depot, "ls-tree", "-z", "--name-only", haut).decode().split("\0")) - {"", C.INDEX_DU_CARNET}
        touches = git(depot, "-c", "core.quotePath=false", "log", "-m", "--no-renames", "--diff-filter=a", "--name-only",
                      "--format=", haut).decode().split("\n")
        defauts += ["fichier rangé modifié ou effacé après coup : %s" % f
                    for f in sorted(set(touches) - {"", C.INDEX_DU_CARNET})]
        retirees = [l for l in git(depot, "log", "-m", "--no-renames", "--numstat", "--format=", haut, "--",
                                   C.INDEX_DU_CARNET).decode().splitlines() if l and l.split("\t")[1] != "0"]
        if retirees:
            defauts.append("l'index a perdu ou changé des lignes dans %d commit(s) : il est en ajout seul" % len(retirees))
    ids = [l["id_lancement"] for l in index]
    defauts += ["identifiant écrit deux fois à l'index : %s" % i for i in sorted({i for i in ids if ids.count(i) > 1})]
    defauts += ["dossier sans ligne à l'index : %s" % d for d in sorted(dossiers - set(ids))]
    for l in index:
        for nom, col in (("RESULTATS", "empreinte_des_resultats"), ("TRI", "empreinte_du_tri")) if (
                l["resultat"] == C.CARNET_VERSIONS_JOUEES) else ():
            f = "%s/%s_%s_%s.csv" % (l["id_lancement"], nom, l["strategie"], l["essai"])
            code, octets, _e = REGISTRE.lancer_git(depot, ["show", "%s:%s" % (haut, f)])
            if code != 0 or hashlib.sha256(octets).hexdigest() != l[col]:
                defauts.append("%s absent, ou différent de l'empreinte écrite à l'index" % f)
        if l["strategie"] not in fiches:
            defauts.append("%s : la fiche %s n'existe pas au registre" % (l["id_lancement"], l["strategie"]))
    connus = {l["empreinte_des_resultats"] for l in index}
    a_la_racine = [os.path.join(depot, d) for d in sorted(os.listdir(depot)) if d.startswith("CHAINE_")]
    for ch in a_la_racine + [os.path.abspath(c) for c in chaines]:
        if not os.path.isfile(os.path.join(ch, V.JOURNAL)):
            if ch not in a_la_racine:
                raise V.Impossible("carnet : %s n'est pas un dossier de chaîne (aucun journal)" % ch)
            continue
        t = V.temoins(ch)
        if "2-assembler" in t and t["2-assembler"][1] not in connus:
            defauts.append("RÉSULTAT JOUÉ, ABSENT DU CARNET : %s" % ch)
    pointes = {}
    for l in git(depot, "ls-remote", "--heads", C.BRANCHE_PRINCIPALE.split("/", 1)[0],
                 delai=DELAI_DU_RESEAU).decode().splitlines():
        sha, _t, nom = l.partition("\t")
        nom = nom.removeprefix("refs/heads/")
        if C.branche_de_jeu(nom):
            pointes.setdefault(sha, []).append(nom)
    rangees = {l["pointe_des_tranches"] for l in index}
    a_verifier = ["envoyé sur GitHub, sans ligne au carnet (en cours, abandonné ou perdu ; un abandon se déclare par --abandonner) : %s @ %s" % (min(n, key=len), s[:9])
                  for s, n in sorted(pointes.items(), key=lambda x: min(x[1])) if s not in rangees]
    ranges = git(depot, "ls-tree", "-r", "--name-only", haut).decode().splitlines()
    joues = [l for l in index if l["resultat"] != C.CARNET_TEMOIN]   # un témoin n'a ni version ni fiche (A-1656)
    a_verifier[:0] = ["joué, sans fiche complète au carnet (A-787 ; --ajouter-la-fiche, ou --fiche-impossible) : %s" % l["id_lancement"] for l in joues
                   if l["resultat"] != C.CARNET_ABANDONNE and not any(
                       f.startswith("%s/%s" % (l["id_lancement"], C.PREFIXE_DE_LA_FICHE)) for f in ranges)]
    return defauts, a_verifier


def empreintes_au_commit(depot, ch):
    """Rend les empreintes d'une chaîne jouée avant le carnet, recalculées au commit où elle a été jouée.

    ① RÔLE — Retrouver, sans rien inventer, le code et les données d'un ancien lancement.
    ② CONTEXTE D'APPEL — L'usage --importer.
    ③ ENTRÉE — `depot` : un clone qui a l'histoire du dépôt ; `ch` : la chaîne, dont l'état porte `base_des_tranches`, le
      commit de main où les tranches ont été jouées.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le dictionnaire d'`empreintes_du_lancement` ou None, et la raison si None.
      [rend: 2]
    ⑥ TRAITEMENT — ① le commit lu dans l'état ; absent de l'état ou du clone → None · ② programmes/, donnees/, temoins/,
      gouvernance/ et emp.py extraits de ce commit dans un dossier temporaire · ③ `empreintes_du_lancement` sur ce dossier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le lanceur refuse toute copie qui diffère de main hors de ses deux fichiers (B3-bis du 20-12-2026) : le code
      joué est donc celui de ce commit. `composer` confronte ensuite la fiche et les cours aux colonnes des résultats.
    ⑨ CE QUI CLOCHE — Les fonctions qui calculent sont celles d'aujourd'hui, appliquées aux fichiers d'alors.
    ⑩ EFFET — Écrit, puis efface, environ 330 Mo dans un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ou lève V.Impossible.
      [sort: non]
    """
    f = os.path.join(ch, "ETAT_DU_LANCEUR.json")
    etat = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
    commit = etat.get("base_des_tranches") or ""
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        return None, "l'état de la chaîne ne nomme pas le commit joué"
    if REGISTRE.lancer_git(depot, ["cat-file", "-e", commit + "^{commit}"])[0] != 0:
        return None, "le commit joué %s n'est pas dans ce clone" % commit
    with tempfile.TemporaryDirectory(prefix="carnet_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None) as d:
        archive = git(depot, "archive", "--format=tar", commit, "programmes", "donnees", "temoins", "gouvernance",
                      "emp.py")
        p = subprocess.run(["tar", "-x", "-C", d], input=archive, capture_output=True)
        if p.returncode != 0:
            raise V.Impossible("carnet : extraction de %s impossible : %s" % (commit, p.stderr.decode()[:200]))
        return empreintes_du_lancement(d, etat.get("strategie") or "", ch), ""


def refuser_une_racine_d_epreuve(ch):
    """Lève `Impossible` si le dossier de chaîne vient d'une racine déclarée jetable, ou si on ne sait pas le dire.

    ① RÔLE — Rien de ce qu'une épreuve a joué n'entre au carnet des vraies stratégies (A-1696, superviseur Z du 30-12-2026).
    ② CONTEXTE D'APPEL — `main`, pour --importer et --ajouter-la-fiche.
    ③ ENTRÉE — `ch` : le dossier de la chaîne, `<racine>/CHAINE_<stratégie>_<essai>`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — la racine est le dossier qui contient la chaîne ; `BANC.racine_jetable` la juge (R-708 : une seule définition).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Dans une racine d'épreuve, l'enchaîneur admet un tableau raccourci ; le lanceur la refuse déjà, mais ces deux
      usages se lancent sans lui.
    ⑨ CE QUI CLOCHE — Une chaîne copiée hors de sa racine d'épreuve n'est plus reconnue (geste délibéré, limite de `racine_jetable`).
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main ou lève `Impossible`.
      [sort: non]
    """
    import BANC_DES_STRATEGIES_SIMULEES as BANC
    jetable, dit = BANC.racine_jetable(os.path.dirname(os.path.abspath(ch)))
    if jetable is not False:
        raise V.Impossible("carnet : %s vient d'une racine d'épreuve, ou on ne sait pas le dire (%s) ; rien n'est rangé" % (ch, dit))


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments et convertir un empêchement en code 2.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv`. Exemple : […, "/home/claude/depot", "--controler"].
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (⑤ de l'en-tête).
      [rend: 1]
    ⑥ TRAITEMENT — exactement un usage ; un argument inconnu → usage et 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de l'usage ; affiche.
    ⑪ TERMINAISON — Rend la main ; `__main__` passe le code à `sys.exit`.
      [sort: non]
    """
    usages = ("--index", "--controler", "--importer", "--abandonner", "--ajouter-la-fiche", "--fiche-impossible", "--temoin")
    options = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    choisi = [a for a in options if a in usages]
    mentions = [a[len("--mention="):].strip() for a in options if a.startswith("--mention=")]
    ecrit = choisi in (["--importer"], ["--abandonner"])
    premier = "--premier-import" in options
    restes = [a for a in options if a not in usages and not (ecrit and (a.startswith("--mention=") or
                                                                       a == "--premier-import")) and not (
        choisi in (["--fiche-impossible"], ["--temoin"]) and a.startswith("--mention="))]
    if (choisi in (["--abandonner"], ["--fiche-impossible"]) and not "".join(mentions)) or len(choisi) != 1 or restes or len(mentions) > 1 or not pos or (ecrit and len(pos) != 2) or (
            choisi in (["--ajouter-la-fiche"], ["--fiche-impossible"], ["--temoin"]) and len(pos) != 2) or (choisi == ["--index"] and len(pos) != 1):
        print(__doc__.split("① RÔLE")[0])
        return 2
    depot = os.path.abspath(pos[0])
    try:
        if choisi == ["--index"]:
            index = lire_l_index(depot)
            for l in index:
                print("%s · %s · %s versions · %s retenue(s) · passages %s%s%s\n    %s" % (
                    l["id_lancement"], l["resultat"], l["versions"], l["retenues_par_le_tri"], l["passages_github"],
                    " · REJEU : " + l["raison_du_rejeu"] if l["raison_du_rejeu"] else "",
                    " · " + l["mention"] if l["mention"] else "", ou_lire(l)))
            print("CARNET : %d lancement(s), %d version(s)" % (len(index), sum(int(l["versions"]) for l in index)))
            return 0
        if choisi == ["--temoin"]:
            ligne, neuve = ranger_un_temoin(depot, os.path.abspath(pos[1]), mentions[0] if mentions else "")
            print("%s : %s · %s" % ("TÉMOIN RANGÉ ET POUSSÉ" if neuve else "DÉJÀ AU CARNET, rien n'est ajouté",
                                    ligne["id_lancement"], ligne["mention"]))
            return 0
        if choisi == ["--fiche-impossible"]:
            nom = C.FICHE_DECLAREE_IMPOSSIBLE
            haut = sommet(depot)
            if any(f.startswith("%s/%s" % (pos[1], C.PREFIXE_DE_LA_FICHE)) and not f.endswith(nom) for f in git(
                    depot, "ls-tree", "-r", "--name-only", haut).decode().splitlines()):
                raise V.Impossible("carnet : %s a déjà sa fiche" % pos[1])
            neuve = completer(depot, pos[1], {nom: ("FICHE IMPOSSIBLE : %s\n" % mentions[0]).encode("utf-8")})
            print("%s : %s" % ("FICHE DÉCLARÉE IMPOSSIBLE ET POUSSÉE" if neuve else "DÉJÀ DÉCLARÉE", pos[1]))
            return 0
        if choisi == ["--ajouter-la-fiche"]:
            ch = os.path.abspath(pos[1])
            refuser_une_racine_d_epreuve(ch)
            t = V.temoins(ch)
            ids = [l["id_lancement"] for l in lire_l_index(depot) if l["empreinte_des_resultats"] and (
                l["empreinte_des_resultats"], l["empreinte_du_tri"]) == tuple(t.get(e, ("", ""))[1] for e in (
                    "2-assembler", "3-trier"))]
            if not ids:
                raise V.Impossible("carnet : les résultats de %s n'y sont pas, sa fiche ne se range nulle part" % ch)
            print("%s : %s" % ("FICHE AJOUTÉE ET POUSSÉE" if completer(depot, ids[-1], fiche_de_la_chaine(ch)) else
                               "FICHE DÉJÀ AU CARNET, rien n'est ajouté", ids[-1]))
            return 0
        if ecrit:
            if choisi == ["--abandonner"]:
                ligne, neuve = abandonner(depot, pos[1], mentions[0], premier)
                print("%s : %s · %s" % ("ABANDON RANGÉ ET POUSSÉ" if neuve else "DÉJÀ AU CARNET, rien n'est ajouté",
                                        ligne["id_lancement"], ligne["mention"]))
                return 0
            ch = os.path.abspath(pos[1])
            refuser_une_racine_d_epreuve(ch)
            empreintes, motif = empreintes_au_commit(depot, ch)
            if motif:
                print("CODE ET DONNÉES %s : %s" % (INCONNU, motif))
            ligne, neuve = ranger(depot, ch, empreintes, mention=mentions[0] if mentions else "", origine="IMPORT",
                                  premier_import=premier)
            print("%s : %s · %s versions" % ("RANGÉ ET POUSSÉ" if neuve else "DÉJÀ AU CARNET, rien n'est ajouté",
                                             ligne["id_lancement"], ligne["versions"]))
            return 0
        defauts, a_verifier = controler(depot, pos[1:])
        for d in defauts:
            print("❌ " + d)
        for a in a_verifier:
            print("⚠️ " + a)
        print("CARNET : %d défaut(s), %d lancement(s) à vérifier" % (len(defauts), len(a_verifier)))
        return 1 if defauts else 0
    except (V.Impossible, OSError, ValueError, KeyError, RuntimeError) as e:
        print("IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, masquer(str(e))))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
