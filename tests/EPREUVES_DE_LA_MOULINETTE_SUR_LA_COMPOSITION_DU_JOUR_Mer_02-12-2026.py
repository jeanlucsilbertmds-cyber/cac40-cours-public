#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Épreuves de la moulinette sur l'univers « composition du jour » (lot UNIVERS2, plan R505, 02-12-2026).

LE SENS EN TÊTE. Jean-Luc a décidé le 14-11-2026 à 16h29 (A-780, « 1 » à « Les actions réellement dans le CAC 40 à
chaque date ») qu'IND-001-RETEST serait réglée puis jugée sur la composition réelle du CAC 40 de chaque séance. Le juge
connaissait le mot « COMPOSITION DU JOUR » (lot UNIVERS) ; la moulinette le refusait, ce qui bloquait le passage M1.
Cette épreuve prouve, sur les VRAIES données (le témoin des 20 ans re-figé le 02-12-2026 à 18h50) et une fiche FICTIVE
au signal tiré au hasard, que la moulinette joue désormais cet univers de bout en bout, et qu'une action hors de
l'indice un jour donné n'est jamais achetée ce jour-là. Simulation uniquement : aucun ordre réel.

① RÔLE — Prouver : C1 le contrat d'entrée accepte le mot seul et le refuse mêlé à des codes, et la vraie fiche
  d'IND-001-RETEST du registre porte le mot et passe le contrat (contrôle de cases, AUCUN jeu) · C2 PREPARER propose le
  mot seul et DECLINER le garde tel quel · C3 la chaîne entière (preparer → decliner → jouer → assembler → trier, par
  programmes/ENCHAINER_LA_MOULINETTE.py, sur les 20 ans) rend 0 à chaque étape pour la fiche fictive, avec des opérations
  · C4 aucune opération n'entre un jour où sa valeur est hors de l'indice, prouvé sur la VRAIE ligne de la table des
  passages « FR0000121501,Peugeot S.A.,2000-01-03,2012-09-21 » (Peugeot ressort de l'indice du 2012-09-24 au
  2015-03-20 et cote pendant ce temps : le signal y tire des achats, aucun n'est joué) · C5 la boucle des frais du
  contrat (`frais_non_chiffrables`) rend le manque réel de VALEURS_TTF (Teleperformance en 2024) et accepte une société
  par l'un de ses codes (Engie : GSZ non, ENGI oui, en 2016) · C6 JOUER arrête une composition dont un achat ne se
  chiffre pas, AVANT tout jeu (une ligne réelle de VALEURS_TTF retirée dans la copie). Puis chaque SABOTAGE remet un
  refus ou retire une garde, et doit faire rougir au moins un cas.
② CONTEXTE D'APPEL — À la main, ou par le relecteur : `python3 -I -B tests/EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_
  DU_JOUR_Mer_02-12-2026.py <racine> [--saboter[=S1,S2,...]]`. Sans --saboter : Z0 seul (les six cas). Avec : Z0, puis
  chaque sabotage, dans une racine de travail et un processus neufs, sur les seuls cas qu'il vise (colonne « cibles »).
③ ENTRÉE — `<racine>` : la racine d'un dépôt (un clone) qui porte programmes/, donnees/, temoins/, etudes/, gouvernance/
  et emp.py.
④ CONDITIONS D'ENTRÉE — La racine porte la fiche d'IND-001-RETEST (dernière ligne, univers « COMPOSITION DU JOUR »), le
  témoin des 20 ans nommé par PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS, la table des passages, VALEURS_TTF,
  le voisinage de la moulinette. Rien n'est écrit dans la racine : programmes/ est copié, le reste relié entrée par
  entrée ; un fichier à changer (registre, voisinage, VALEURS_TTF, contrat) est remplacé dans la copie par une copie.
⑤ SORTIE — Un code de sortie : 0 si Z0 est vert et que chaque sabotage demandé rougit au moins un cas ; 1 sinon ; 2 si
  l'épreuve n'a pas pu tourner (racine incomplète, cible de sabotage absente ou double, fils sans verdict) — R-734.
  [rend: rien]
⑥ TRAITEMENT — ① préparer la racine de travail (fiche fictive ajoutée au registre de la copie, voisinage réduit à deux
  versions, la fiche fictive acceptée sur le regard unique dans le contrat DE LA COPIE au même M figé que la décision
  d'IND-001-RETEST, lu au contrat) ; ② appliquer le sabotage ; ③ jouer les cas dans un processus neuf (`--cas`) ;
  ④ relever les rouges.
⑦ UNITÉ — Des codes de sortie, des comptes d'opérations et de séances.
⑧ POURQUOI — R-731 (épreuves avec sabotages, clone neuf, vraies données) ; R-732 : C4 part d'une VRAIE ligne de la
  table des passages, C5 et C6 de vraies lignes de VALEURS_TTF ; mission UNIVERS2 du 02-12-2026 : « la moulinette joue de
  bout en bout sur 2000-2023 et rend 0 ; un sabotage qui remet le refus doit rougir ; prouve qu'une action hors du
  CAC 40 un jour donné n'est jamais achetée ce jour-là ».
⑨ CE QUI CLOCHE — ① RÈGLE DU REGARD UNIQUE : IND-001 n'est JAMAIS jouée — sa fiche ne passe que le contrat (C1) ; la
  fiche fictive a un signal au hasard ; rien n'affiche un gain : les sorties des programmes sont capturées et seuls des
  codes et des comptes d'opérations sont imprimés. ② La fiche fictive est acceptée sur le regard unique par une entrée
  posée dans le contrat de la COPIE (sans elle, la garde M du juge la refuse : c'est voulu, une décision est par fiche) ;
  la VALIDATION de ses réglages (« Jean-Luc le <date du jour> ») est écrite par l'épreuve dans la copie : c'est une
  fiche d'épreuve, pas une décision. ③ Sous sabotage, seuls les cas visés sont rejoués (gain de temps : C3 dure environ
  une minute) ; Z0 joue les six. ④ C3 ne contrôle pas le CONTENU des opérations (C4 le fait, par le juge, avec la même
  coupe des cours que JOUER) ; C4 refait la coupe 70/30 par les fonctions de MODULE_JUGEMENT, comme JOUER (pas de
  recopie de calcul).
⑩ EFFET — Écrit dans un dossier temporaire, effacé à la fin. Lit la racine.
⑪ TERMINAISON — Sort par sys.exit. Chaque processus fils a un délai de 1 500 s ; au-delà : code 2.
  [sort: oui]
"""

# LA GARDE DE « JOUER » (lot P, ligne E3-SUR-GITHUB ; posée à la réunion 2 du 03-12-2026) : l'enchaîneur refuse l'étape
# « jouer » hors de GitHub sans exception DITE AVEC SA RAISON (A-835 : « chaque exception se dit avec sa raison »). Cette
# épreuve la pose pour tout son processus et ses enfants, ici ET sur GitHub (elle retire, ou peut retirer, GITHUB_* de
# l'environnement de l'enchaîneur). Le NOM de la variable est lu dans l'enchaîneur, jamais recopié (R-708) ; introuvable,
# l'épreuve s'arrête au chargement (R-734).
import os as _os_garde, re as _re_garde  # noqa: E402
_os_garde.environ[_re_garde.search(r'^VARIABLE_D_EXCEPTION = "([A-Z_]+)"', open(_os_garde.path.join(
    _os_garde.path.dirname(_os_garde.path.abspath(__file__)), "..", "programmes", "ENCHAINER_LA_MOULINETTE.py"),
    encoding="utf-8").read(), _re_garde.M).group(1)] = "épreuve de la moulinette sur la composition du jour : fiche FICTIVE, copie jetable (lot P, réunion 2)"
import csv
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from zoneinfo import ZoneInfo

# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)

FICTIVE = "ESSAI-COMPO-HASARD"
ESSAI = "E01"
REGISTRE = _contrat_du_registre.REGISTRE_DES_STRATEGIES      # « donnees/<nom du registre> », lu au contrat
VOISINAGE = "donnees/combinatoires/VOISINAGE.csv"
TTF = "donnees/VALEURS_TTF.csv"
PASSAGES = "donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv"
CONTRAT = "programmes/CONTRATS_DES_FICHIERS.py"
# la VRAIE ligne de la table des passages (R-732) : Peugeot S.A. sort de l'indice le 2012-09-21, y rentre le 2015-03-23
LIGNE_PEUGEOT = "FR0000121501,Peugeot S.A.,2000-01-03,2012-09-21,"
# la VRAIE ligne de VALEURS_TTF retirée dans la copie pour C6 (Accor, taxée en 2013)
LIGNE_TTF_RETIREE = "2013,AC,ACCOR,"
# le voisinage réduit : deux versions (tp 4 % et 5 %), le reste à la valeur de la fiche
LISTES = {"tp": "4;5", "sl": "2.5", "horizon": "20", "quand_jouer": "toujours"}
# RÉUNION 3 (03-12-2026) : l'outil commun des épreuves de l'enchaîneur ajoute les SŒURS exigées depuis le lot M (« sans
# stop », « aucune », « toujours » : A-1225, A-1099, A-1220 ①) et pose le figé du contrat en vrais fichiers (E2-1).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL  # noqa: E402

# Délai du fils « --cas » de Z0, en secondes. CALCUL (R-728) : 2 × 1531 s, la plus longue durée mesurée de
# l'épreuve ENTIÈRE sur GitHub (passage 47592016899, code 0) ; les passages 47581314695 (06-12) et 48825861624
# (11-12) sont tombés sur l'ancien délai de 1500 s (« délai dépassé », code 2) alors que l'épreuve passe en
# 966 à 1531 s : le délai coupait au bord de la durée normale (rapport du 11-12-2026, 21h35).
DELAI_DU_CAS_S = 2 * 1531

NOMS_DES_CAS = ("C1", "C2", "C3", "C4", "C5", "C6")
# C3 joue la moulinette en quatre tranches (deux versions chacune, comme la table d'avant les sœurs) : réunion 6.
TRANCHES_DE_C3 = 4
SABOTAGES = {
    # nom : (fichier, texte visé, remplacement, ce que le sabotage retire, cas visés)
    "S1": (CONTRAT, 'codes = J.mnemoniques_de_l_univers(fiche.get("univers") or "") if compo is False else []',
           'codes = J.mnemoniques_de_l_univers(fiche.get("univers") or "")',
           "le contrat d'entrée remet le refus du mot (« absent du référentiel »)", ("C1", "C3")),
    "S2": ("programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", "    elif compo:\n",
           "    elif False:\n", "PREPARER remet le refus du mot", ("C2", "C3")),
    "S3": ("programmes/DECLINER_LES_STRATEGIES.py",
           "        if compo:\n            return (CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,), CONTRAT.UNIVERS_COMPOSITION_DU_JOUR",
           "        if False:\n            return (CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,), CONTRAT.UNIVERS_COMPOSITION_DU_JOUR",
           "DECLINER remet le refus du mot (valeur illisible)", ("C2", "C3")),
    "S4": ("programmes/JOUER_LES_VERSIONS.py",
           "    if J.est_la_composition_du_jour(texte):\n        return {v: v for v in J.valeurs_jouees(",
           "    if False:\n        return {v: v for v in J.valeurs_jouees(",
           "JOUER traduit de nouveau le mot en une clé inexistante", ("C3",)),
    "S5": ("programmes/JOUER_LES_VERSIONS.py", "if not compo_du_jour or (ds[-1] == derniere",
           "if True or (ds[-1] == derniere",
           "JOUER calcule la fin sur toutes les valeurs de la composition (choix D-U5 défait)", ("C3",)),
    "S6": ("programmes/JUGE_DES_STRATEGIES.py",
           '    if lecture is None or not lecture.get("composition"):\n        return True\n'
           '    return dans_l_indice(lecture["passages"].get(v, []), serie[j]["date"])',
           '    return True',
           "le juge achète hors de l'indice (`achat_admis` toujours vrai)", ("C4",)),
    "S7": (CONTRAT, "            else:   # aucune clé ne se chiffre ce jour-là\n                manquent.append(d[:4])",
           "            else:   # aucune clé ne se chiffre ce jour-là\n                pass",
           "la boucle des frais ne relève plus aucun manque", ("C5", "C6")),
    "S8": ("programmes/JOUER_LES_VERSIONS.py", "        if manque_f:\n", "        if False:\n",
           "JOUER ne s'arrête plus sur un achat non chiffrable de la composition", ("C6",)),
}


def materialiser(dossier, rel):
    """Remplace, dans la racine de travail, les liens qui mènent à `rel` par des copies, pour l'écrire sans toucher la racine.

    ① RÔLE — Permettre d'écrire un fichier de la copie sans écrire dans le dépôt éprouvé.
    ② CONTEXTE D'APPEL — `preparer`, pour le registre, le voisinage, le contrat et les sabotages ; `cas_c6`, pour
      VALEURS_TTF.
    ③ ENTRÉE — `dossier` : la racine de travail · `rel` : le chemin relatif du fichier.
    ④ CONDITIONS D'ENTRÉE — Chaque morceau de `rel` existe sous `dossier` (lien ou vrai fichier).
    ⑤ SORTIE — UNE valeur : le chemin absolu du fichier, désormais une vraie copie. [rend: 1]
    ⑥ TRAITEMENT — Pour chaque dossier du chemin : s'il est un lien, le remplacer par un vrai dossier dont chaque entrée
      est un lien vers l'original ; enfin, le fichier lui-même : lien remplacé par une copie.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Écrire à travers un lien écrirait le dépôt. Même geste que l'épreuve de l'univers des vingt ans
      (tests/EPREUVES_DE_L_UNIVERS_DES_VINGT_ANS_Mer_02-12-2026.py), qui n'expose pas de module importable.
    ⑨ CE QUI CLOCHE — Seconde écriture du même geste (voir ⑧).
    ⑩ EFFET — Écrit sous `dossier`.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    courant = dossier
    morceaux = rel.split("/")
    for m in morceaux[:-1]:
        courant = os.path.join(courant, m)
        if os.path.islink(courant):
            cible = os.path.realpath(courant)
            os.unlink(courant)
            os.makedirs(courant)
            for e in os.listdir(cible):
                os.symlink(os.path.join(cible, e), os.path.join(courant, e))
    f = os.path.join(courant, morceaux[-1])
    if os.path.islink(f):
        cible = os.path.realpath(f)
        os.unlink(f)
        shutil.copyfile(cible, f)
    return f


def remplacer_une_fois(chemin, a, b):
    """Remplace dans un fichier un texte qui doit y figurer exactement une fois ; rend le motif d'échec ou None.

    ① RÔLE — Écrire un sabotage, ou l'entrée de la fiche fictive au contrat de la copie, sans jamais le rendre muet.
    ② CONTEXTE D'APPEL — `preparer`.
    ③ ENTRÉE — `chemin` : un fichier de la copie (vraie copie) · `a` : le texte visé · `b` : le remplacement.
    ④ CONDITIONS D'ENTRÉE — `chemin` est une vraie copie (`materialiser`).
    ⑤ SORTIE — UNE valeur : None si fait, sinon le motif (texte trouvé 0 ou plusieurs fois). [rend: 1]
    ⑥ TRAITEMENT — lire, compter, remplacer, écrire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un sabotage dont la cible manque ou est double ne prouverait rien (code 2).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit `chemin`.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    t = open(chemin, encoding="utf-8", newline="").read()
    if t.count(a) != 1:
        return "texte visé trouvé %d fois (une attendue) dans %s : %r" % (t.count(a), chemin, a[:80])
    open(chemin, "w", encoding="utf-8", newline="").write(t.replace(a, b))
    return None


def preparer(racine, dossier, sabotage):
    """Fabrique la racine de travail d'un passage : copie, fiche fictive, voisinage réduit, sabotage.

    ① RÔLE — Isoler chaque passage du dépôt éprouvé et y poser la fiche fictive.
    ② CONTEXTE D'APPEL — `passage`, une fois par passage.
    ③ ENTRÉE — `racine` : le dépôt · `dossier` : un dossier vide · `sabotage` : un nom de SABOTAGES, ou None.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête (④).
    ⑤ SORTIE — UNE valeur : None, ou le motif d'échec (texte). [rend: 1]
    ⑥ TRAITEMENT — ① copier programmes/ et emp.py ; relier chaque entrée de donnees/, temoins/, etudes/, gouvernance/ ·
      ② registre : la DERNIÈRE ligne d'IND-001-RETEST recopiée sous l'identifiant FICTIVE, signal au hasard (graine 7,
      proportion 0,02), ajoutée à la fin · ③ voisinage : la colonne « liste » de chaque ligne réduite à LISTES ·
      ④ contrat de la copie : la fiche fictive ajoutée aux compositions acceptées sur le regard unique, au M figé de la
      décision d'IND-001-RETEST (lu au contrat, jamais recopié) · ⑤ le sabotage.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731 : rien n'écrit le dépôt ; une fiche fictive n'est jamais une stratégie de Jean-Luc.
    ⑨ CE QUI CLOCHE — La fiche fictive porte les cases d'IND-001-RETEST hors signal (tp, sl, horizon, période,
      univers) : c'est voulu, elle éprouve le même chemin.
    ⑩ EFFET — Écrit sous `dossier`.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(dossier, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copyfile(os.path.join(racine, "emp.py"), os.path.join(dossier, "emp.py"))
    for d in ("donnees", "temoins", "etudes", "gouvernance"):
        os.makedirs(os.path.join(dossier, d))
        for e in os.listdir(os.path.join(racine, d)):
            os.symlink(os.path.join(racine, d, e), os.path.join(dossier, d, e))
    # ② la fiche fictive
    f_reg = materialiser(dossier, REGISTRE)
    lignes = list(csv.DictReader(open(f_reg, encoding="utf-8-sig")))
    ind = [r for r in lignes if r["id"] == "IND-001-RETEST"]
    if not ind:
        return "IND-001-RETEST absente du registre"
    fic = dict(ind[-1], id=FICTIVE, nom="FICTIVE — épreuve, signal au hasard, composition du jour",
               note="fiche FICTIVE d'épreuve (lot UNIVERS2), copie jetable", indicateurs="hasard",
               module_signal="programmes/MODULE_SIGNAL_AU_HASARD.py", fonction_signal="signaux_au_hasard",
               reglages_signal='{"graine": 7, "proportion": 0.02}')
    with open(f_reg, "a", encoding="utf-8", newline="") as s:
        csv.DictWriter(s, fieldnames=list(lignes[0])).writerow(fic)
    # ③ le voisinage réduit
    f_v = materialiser(dossier, VOISINAGE)
    v = list(csv.DictReader(open(f_v, encoding="utf-8")))
    listes = OUTIL.listes_avec_les_soeurs(LISTES, racine)
    for r in v:
        if r["parametre"] not in listes:
            return "ligne de voisinage inattendue : %s" % r["parametre"]
        r["liste"] = listes[r["parametre"]]
    OUTIL.fige_du_contrat_en_vrai(dossier, racine)     # réunion 3 : E2-1, la lecture du juge refuse un lien hors racine
    with open(f_v, "w", encoding="utf-8", newline="") as s:
        w = csv.DictWriter(s, fieldnames=list(v[0]))
        w.writeheader()
        w.writerows(v)
    # ④ (supprimé le 10-12-2026, A-1387) : la fiche fictive était inscrite, DANS LA COPIE, à la table des dérogations
    # par fiche au M figé d'IND-001-RETEST. La table n'existe plus : la fiche fictive « composition du jour » passe par
    # la règle commune d'A-1382 (son manque, sur le témoin en vigueur, est inclus dans le manque figé commun).
    if sabotage:
        rel, a, b = SABOTAGES[sabotage][:3]
        return remplacer_une_fois(materialiser(dossier, rel), a, b)
    return None


def un(nom, fonction):
    """Joue un cas protégé et imprime « VERT|ROUGE <nom> — <détail> ».

    ① RÔLE — Une exception rougit le cas sans arrêter les autres.
    ② CONTEXTE D'APPEL — `cas`, une fois par cas.
    ③ ENTRÉE — `nom` : le nom du cas · `fonction` : sans argument, rend (vrai/faux, détail).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien ; imprime une ligne. [rend: rien]
    ⑥ TRAITEMENT — appeler ; une exception devient ROUGE avec son type et son texte.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un cas qui lève n'est jamais vert.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        ok, detail = fonction()
    except Exception as e:  # noqa: BLE001 — tout échec du cas est un rouge, nommé
        ok, detail = False, "EXCEPTION %s: %s" % (type(e).__name__, str(e)[:300])
    print("%s %s — %s" % ("VERT " if ok else "ROUGE", nom, detail), flush=True)


def lancer(dossier, etape, *args):
    """Lance une étape de l'enchaîneur dans la copie ; rend (code, sortie capturée).

    ① RÔLE — Faire tourner la vraie chaîne sans rien afficher de ses chiffres.
    ② CONTEXTE D'APPEL — `cas_c3`.
    ③ ENTRÉE — `dossier` : la copie · `etape` : preparer, decliner, jouer, assembler, trier · `args` : ses arguments.
    ④ CONDITIONS D'ENTRÉE — La copie est préparée.
    ⑤ SORTIE — DEUX valeurs : le code de sortie ; le texte capturé (jamais imprimé). [rend: 2]
    ⑥ TRAITEMENT — `python3 -B programmes/ENCHAINER_LA_MOULINETTE.py <copie> FICTIVE E01 <étape> [args]`.
    ⑦ UNITÉ — Secondes (délai).
    ⑧ POURQUOI — Règle du regard unique : la sortie des programmes porte des gains ; elle reste capturée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Les programmes écrivent sous la copie.
    ⑪ TERMINAISON — Délai 900 s ; au-delà, TimeoutExpired remonte (le cas rougit).
      [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.join(dossier, "programmes", "ENCHAINER_LA_MOULINETTE.py"),
                        dossier, FICTIVE, ESSAI, etape] + list(args), capture_output=True, text=True, timeout=900,
                       cwd=dossier)
    return p.returncode, p.stdout + p.stderr


def cas(dossier, voulus):
    """Joue les cas demandés dans ce processus ; imprime une ligne par cas.

    ① RÔLE — Le corps des épreuves.
    ② CONTEXTE D'APPEL — `main`, dans un processus fils (`--cas`).
    ③ ENTRÉE — `dossier` : la racine de travail · `voulus` : les noms des cas à jouer.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — Rien ; imprime « VERT |ROUGE <cas> — <détail> ». [rend: rien]
    ⑥ TRAITEMENT — Charger le juge, le contrat, PREPARER, DECLINER et le module de positions de `dossier` ; jouer chaque
      cas voulu, protégé par `un`.
    ⑦ UNITÉ — Des comptes.
    ⑧ POURQUOI — Un processus neuf par passage : les modules ne se mélangent pas entre sabotages.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit des fichiers ; C3 et C6 font écrire les programmes de la moulinette sous `dossier`.
    ⑪ TERMINAISON — Rend la main ; un programme lancé est borné (`lancer`, 900 s).
      [sort: non]
    """
    sys.path.insert(0, os.path.join(dossier, "programmes"))
    os.chdir(dossier)
    import CONTRATS_DES_FICHIERS as C
    import JUGE_DES_STRATEGIES as J
    import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PV
    import DECLINER_LES_STRATEGIES as DE
    import PREPARER_LA_MOULINETTE_D_ESSAI as PM
    fiches = C.fiches_du_registre(os.path.join(dossier, REGISTRE))
    fic = fiches[FICTIVE]
    mot = C.UNIVERS_COMPOSITION_DU_JOUR

    def cas_c1():
        """C1 — le contrat d'entrée : le mot seul passe, mêlé refusé ; la vraie fiche d'IND-001-RETEST le porte.

        ① RÔLE — Prouver que `manques_du_contrat` connaît le mot. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Le registre de la copie. ⑤ SORTIE — DEUX valeurs : vert ou non, détail. [rend: 2]
        ⑥ TRAITEMENT — contrat sur la fiche fictive, sur elle avec « ,UG » ajouté, sur la vraie fiche d'IND-001-RETEST.
        ⑦ UNITÉ — — ⑧ POURQUOI — A-923 : le contrat est la porte d'entrée de ⓪ et de JOUER. ⑨ CE QUI CLOCHE — Pour
        IND-001-RETEST, seul le contrat est appelé (charge son module de signal), jamais `jouer`. ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        ind = fiches["IND-001-RETEST"]
        r_fic = C.manques_du_contrat(fic, dossier, J=J)
        r_mele = C.manques_du_contrat(dict(fic, univers=mot + ",UG"), dossier, J=J)
        r_ind = C.manques_du_contrat(ind, dossier, J=J)
        ok = (r_fic == [] and r_ind == [] and ind["univers"] == mot
              and any(r.startswith("univers : ") and "SEUL" in r for r in r_mele))
        return ok, "fictive %s · mêlé %d refus univers · IND-001-RETEST univers %r, refus %s" % (
            r_fic or "aucun refus", sum(1 for r in r_mele if r.startswith("univers")), ind["univers"], r_ind or "aucun")

    def cas_c2():
        """C2 — PREPARER propose le mot seul ; DECLINER le lit, le garde et refuse le mot mêlé.

        ① RÔLE — Prouver ⓪ et ① sans la chaîne. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Le voisinage de la copie. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — `PV.preparer` sur la fiche fictive ; `DE.normaliser` et `DE.valeur_au_registre` sur le mot, et sur
        le mot mêlé ; `DE.verifier` sur les lignes préparées (validées pour l'épreuve) avec un code ajouté à l'univers.
        ⑦ UNITÉ — — ⑧ POURQUOI — Les deux programmes refusaient le mot avant le lot UNIVERS2. ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        vois = {r["parametre"]: r for r in csv.DictReader(open(os.path.join(dossier, VOISINAGE), encoding="utf-8"))}
        connus = {"AC", "UG"}
        lignes, manques = PV.preparer(fic, vois, ESSAI, "2026-12-02 19h00 Paris", connus)
        u = [l for l in lignes if l["parametre"] == "univers"]
        ok_p = not manques and len(u) == 1 and u[0]["valeurs_a_essayer"] == mot and u[0]["valeur_fiche"] == mot
        ok_n = (DE.normaliser("univers", "Composition du jour") == ((mot,), mot)
                and DE.normaliser("univers", mot + ",UG") is None and DE.valeur_au_registre("univers", fic) == (mot,))
        jour = datetime.now(ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y")
        valides = [dict(l, valide_par="Jean-Luc le " + jour) if l["jouable"] == "OUI" else l for l in lignes]
        motifs_bons = DE.verifier(valides, fic, connus)
        avec_code = [dict(l, valeurs_a_essayer=mot + ";AC") if l["parametre"] == "univers" else l for l in valides]
        motifs_code = DE.verifier(avec_code, fic, connus)
        ok_v = motifs_bons == [] and any("composition du jour" in m for m in motifs_code)
        return ok_p and ok_n and ok_v, "PREPARER %s, manques %d · normaliser %s · verifier %d motif(s), avec « AC » %d" % (
            [x["valeurs_a_essayer"] for x in u], len(manques), ok_n, len(motifs_bons), len(motifs_code))

    def cas_c3():
        """C3 — la chaîne entière sur les 20 ans, fiche fictive : chaque étape rend 0, avec des opérations.

        ① RÔLE — La preuve de bout en bout de la mission. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — Copie préparée ; témoin des 20 ans présent. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — ① PREPARER dans un dossier à part, puis le tableau validé pour l'épreuve posé où l'enchaîneur le
        prend (donnees/combinatoires de la copie) · ② preparer, decliner, jouer k TRANCHES_DE_C3 pour chaque k, assembler, trier · ③ lire au fichier
        assemblé le nombre d'opérations de chaque version ; exiger les lignes « COMPOSITION DU JOUR : » et « FRAIS DE LA
        COMPOSITION DU JOUR » dans la sortie de JOUER (e2/sortie_0.txt de la chaîne). ⑦ UNITÉ — Codes, opérations. ⑧ POURQUOI — Mission UNIVERS2 ③.
        ⑨ CE QUI CLOCHE — Les gains restent dans les fichiers de la copie, jamais imprimés. ⑩ EFFET — Écrit sous la
        copie. ⑪ TERMINAISON — Chaque étape bornée à 900 s. [sort: non]
        """
        e0 = os.path.join(dossier, "_e0_epreuve")
        p = subprocess.run([sys.executable, "-B", os.path.join(dossier, "programmes", PV.__name__ + ".py"), REGISTRE,
                            FICTIVE, VOISINAGE, ESSAI, e0], capture_output=True, text=True, timeout=300, cwd=dossier)
        if p.returncode:
            return False, "PREPARER direct : code %d — %s" % (p.returncode, (p.stdout + p.stderr)[-300:])
        nom = "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (FICTIVE, ESSAI)
        lignes = list(csv.DictReader(open(os.path.join(e0, nom), encoding="utf-8")))
        jour = datetime.now(ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y")
        for l in lignes:
            if l["jouable"] == "OUI":
                l["valide_par"] = "Jean-Luc le " + jour   # VALIDATION D'ÉPREUVE, copie jetable (⑨ ② de l'en-tête)
        if os.path.islink(os.path.join(dossier, "donnees")) or os.path.islink(os.path.join(dossier, "donnees",
                                                                                           "combinatoires")):
            return False, "donnees/combinatoires de la copie est un lien : écrire y écrirait le dépôt"
        f_val = materialiser(dossier, "donnees/combinatoires/" + nom) if os.path.lexists(
            os.path.join(dossier, "donnees/combinatoires", nom)) else os.path.join(dossier, "donnees/combinatoires", nom)
        with open(f_val, "w", encoding="utf-8", newline="") as s:
            w = csv.DictWriter(s, fieldnames=list(lignes[0]))
            w.writeheader()
            w.writerows(lignes)
        codes, sorties = [], {}
        # JOUER EN TRANCHES_DE_C3 tranches (réunion 6, 04-12-2026) : depuis la réunion 3 la table porte les sœurs (× 4,
        # huit versions) et chaque version mesure ses types de marché sur tous ses trades (A-1241) ; d'un tenant, JOUER
        # dépassait les 580 s que l'enchaîneur lui donne (passage 47264611005 : « jouer 2 »). Mêmes versions, mêmes
        # contrôles ; l'assemblage réunit les tranches, comme pour une vraie moulinette.
        etapes = [("preparer", ()), ("decliner", ())] + [("jouer", (str(k), str(TRANCHES_DE_C3)))
                                                          for k in range(TRANCHES_DE_C3)] + [("assembler", ()),
                                                                                              ("trier", ())]
        for etape, args in etapes:
            c, sorties[etape] = lancer(dossier, etape, *args)
            codes.append("%s %d" % (etape, c))
            if c:
                return False, " · ".join(codes) + " — " + " ".join(
                    l.strip() for l in sorties[etape].splitlines() if "ARRÊT" in l or "REFUS" in l)[:400]
        f_res = os.path.join(dossier, "CHAINE_%s_%s" % (FICTIVE, ESSAI), "e2", "RESULTATS_%s_%s.csv" % (FICTIVE, ESSAI))
        res = list(csv.DictReader(open(f_res, encoding="utf-8")))
        ops = [int(r["operations"]) for r in res]
        # la sortie complète de JOUER est gardée par l'enchaîneur dans e2/sortie_0.txt (il n'en affiche qu'une part)
        sortie_j = open(os.path.join(dossier, "CHAINE_%s_%s" % (FICTIVE, ESSAI), "e2", "sortie_0.txt"),
                        encoding="utf-8").read().splitlines()
        lu = [l.strip() for l in sortie_j if "COMPOSITION DU JOUR : " in l][:1]
        frais = any("FRAIS DE LA COMPOSITION DU JOUR" in l for l in sortie_j)
        # réunion 3 : autant de versions que le produit des listes AVEC leurs sœurs (×4 : « sans stop », « aucune »)
        attendu = 1
        for x in OUTIL.listes_avec_les_soeurs(LISTES, dossier).values():
            attendu *= len([y for y in x.split(";") if y.strip()])
        ok = len(res) == attendu and all(o > 0 for o in ops) and bool(lu) and frais and all(r["univers"] == mot for r in res)
        return ok, "%s · %d versions, opérations %s · %s" % (" · ".join(codes), len(res), ops, (lu or ["—"])[0][:170])

    def cas_c4():
        """C4 — aucune opération n'entre un jour où sa valeur est hors de l'indice ; cas réel de Peugeot S.A.

        ① RÔLE — Prouver la règle d'achat de la composition du jour sur ce que la moulinette joue.
        ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — La vraie ligne LIGNE_PEUGEOT dans la table des passages de la copie, son retour au
          2015-03-23. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — ① lire les 20 ans par le lecteur unique ; ② couper comme JOUER (frontière 70/30, fin de la partie
          de réglage, par MODULE_JUGEMENT) ; ③ jeton de réglage du juge ; ④ `J.jouer` sur la fiche fictive ; ⑤ compter
          les opérations entrées hors de l'indice (toutes valeurs) ; ⑥ pour Peugeot (clé de UG) : les achats que le
          signal DEMANDE pendant sa sortie (séance après un tirage retenu, par le module de signal lui-même), et les
          opérations entrées pendant cette sortie.
        ⑦ UNITÉ — Des opérations, des séances. ⑧ POURQUOI — Mission UNIVERS2 ③ ; R-732.
        ⑨ CE QUI CLOCHE — Seuls des comptes sont imprimés (regard unique). ⑩ EFFET — Lit.
        ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        reelle = [l for l in open(os.path.join(dossier, PASSAGES), encoding="utf-8") if l.startswith(LIGNE_PEUGEOT)]
        if len(reelle) != 1:
            return False, "ligne réelle de Peugeot trouvée %d fois" % len(reelle)
        mnemo = J.table_mnemoniques(J.trouver(dossier, "REFERENTIEL_VALEURS"))
        cours, lecture = J.lire_par_le_lecteur(dossier, PM.COURS_DES_VINGT_ANS, mnemo)
        cle = mnemo.get("UG", J.cle_valeur("UG"))
        mod_jug = J.charger_module(J.trouver(dossier, "MODULE_JUGEMENT.py"), "jug")
        mod_pos = J.charger_module(J.trouver(dossier, "MODULE_POSITIONS.py"), "pos")
        ok0, _m, bornes = J.porte_0(dict(fic))
        seances = {b["date"] for s_ in cours.values() for b in s_}
        h = J.lire_horizon(fic["horizon"])
        frontiere = mod_jug.frontiere_de_la_fiche(fic, seances, bornes)
        derniere, _l = mod_jug.fin_de_la_partie_de_reglage({d for d in seances if bornes[0] <= d <= bornes[1]}, h,
                                                           frontiere)
        recu, motif = J.jeton_de_reglage(dossier, fic, seances, bornes, h, derniere, mod_jug)
        if recu is None:
            return False, "jeton de réglage refusé : %s" % motif
        coupe = {v: [b for b in s_ if b["date"] <= derniere] for v, s_ in cours.items()}
        sig = J.signal_de_la_fiche(dossier, fic)
        ops, _inc = J.jouer(fic, coupe, mnemo, sig, mod_pos, periode=(bornes[0], derniere), lecture=lecture, recu=recu)
        hors = [o for o in ops if not J.dans_l_indice(lecture["passages"].get(o["valeur"], []), str(o["date_entree"]))]
        sortie = ("2012-09-22", "2015-03-22")   # entre la sortie du 2012-09-21 et le retour du 2015-03-23 (ligne réelle)
        serie = coupe.get(cle, [])
        import MODULE_SIGNAL_AU_HASARD as MH
        demandes = [serie[x["i"] + 1]["date"] for x in MH.signaux_au_hasard(serie, 7, 0.02) if x["i"] + 1 < len(serie)]
        demandes_hors = [d for d in demandes if sortie[0] <= str(d) <= sortie[1]]
        ug = [o for o in ops if o["valeur"] == cle]
        ug_hors = [o for o in ug if sortie[0] <= str(o["date_entree"]) <= sortie[1]]
        cours_hors = sum(1 for b in serie if sortie[0] <= str(b["date"]) <= sortie[1])
        ok = (ok0 and not hors and not ug_hors and demandes_hors and ug and cours_hors
              and lecture["passages"].get(cle) and not J.dans_l_indice(lecture["passages"][cle], "2013-06-03"))
        return bool(ok), ("%d opérations, %d entrées hors de l'indice · Peugeot (%s) : %d séances cotées pendant sa sortie "
                          "2012-09-24 → 2015-03-20, %d achats demandés par le signal pendant la sortie, %d joués ; %d "
                          "opérations dans l'indice" % (len(ops), len(hors), cle, cours_hors, len(demandes_hors),
                                                        len(ug_hors), len(ug)))

    def cas_c5():
        """C5 — la boucle des frais du contrat, sur de vraies lignes de VALEURS_TTF.

        ① RÔLE — Donner des dents à `frais_non_chiffrables`. ② CONTEXTE D'APPEL — `cas`. ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — VALEURS_TTF avec TEP en 2024 (relevé BOFiP du 17-12-2026, A-550 ; absente au 02-12-2026),
          la première année sans liste se lit au fichier (A-635 ①), avec ENGI et sans GSZ en 2016.
        ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — Cinq appels : TEP le 4 janvier de la première année sans liste (manque cette année) ; TEP le 2023-06-01 (rien) ; Engie par GSZ puis
          ENGI le 2016-03-01 (rien) ; GSZ seul (manque 2016) ; TEP le 2024-01-02 (rien depuis le 17-12-2026). ⑦ UNITÉ — Années. ⑧ POURQUOI — R-732.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main. [sort: non]
        """
        mod_pos = J.charger_module(J.trouver(dossier, "MODULE_POSITIONS.py"), "pos_c5")
        bar = J.bareme_des_verdicts(None, mod_pos)
        sans = str(max(int(l["annee"]) for l in mod_pos._lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF")) + 1)
        r = [C.frais_non_chiffrables(mod_pos, bar, [("TEP", ["TEP"], [sans + "-01-04"])]),
             C.frais_non_chiffrables(mod_pos, bar, [("TEP", ["TEP"], ["2023-06-01"])]),
             C.frais_non_chiffrables(mod_pos, bar, [("Engie", ["GSZ", "ENGI"], ["2016-03-01"])]),
             C.frais_non_chiffrables(mod_pos, bar, [("GSZ", ["GSZ"], ["2016-03-01"])]),
             C.frais_non_chiffrables(mod_pos, bar, [("TEP", ["TEP"], ["2024-01-02"])])]
        ok = r == [[("TEP", [sans])], [], [], [("GSZ", ["2016"])], []]
        return ok, "rendus %s" % r

    def cas_c6():
        """C6 — JOUER arrête une composition dont un achat ne se chiffre pas, avant tout jeu.

        ① RÔLE — Donner des dents au contrôle des frais de JOUER (choix D-U3). ② CONTEXTE D'APPEL — `cas`, après C3 s'il
          a tourné (sinon il décline lui-même). ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — La vraie ligne LIGNE_TTF_RETIREE dans VALEURS_TTF. ⑤ SORTIE — DEUX valeurs. [rend: 2]
        ⑥ TRAITEMENT — ① retirer de la COPIE la ligne réelle « 2013,AC,ACCOR » (Accor, dans l'indice toute l'année 2013) ;
          ② fabriquer la combinatoire par DECLINER si C3 ne l'a pas laissée ; ③ lancer JOUER (sans tranche) sur les 20
          ans ; ④ exiger le code 1, le motif « frais ne se chiffrent pas » nommant ACCOR et 2013, et AUCUN calibrage
          (le juge n'a pas été lancé). ⑤ remettre la ligne. ⑦ UNITÉ — Codes. ⑧ POURQUOI — R-732 (vraie ligne).
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Écrit sous la copie. ⑪ TERMINAISON — JOUER borné à 600 s. [sort: non]
        """
        f_ttf = materialiser(dossier, TTF)
        avant = open(f_ttf, encoding="utf-8", newline="").read()
        garde = [l for l in avant.splitlines(True) if not l.startswith(LIGNE_TTF_RETIREE)]
        if len(garde) != len(avant.splitlines(True)) - 1:
            return False, "ligne réelle %r trouvée %d fois" % (LIGNE_TTF_RETIREE,
                                                                len(avant.splitlines(True)) - len(garde))
        comb = os.path.join(dossier, "_c6", "COMBINATOIRE_%s_%s.csv" % (FICTIVE, ESSAI))
        if not os.path.exists(comb):
            jour = datetime.now(ZoneInfo("Europe/Paris")).strftime("%d-%m-%Y")
            vois = {r["parametre"]: r for r in csv.DictReader(open(os.path.join(dossier, VOISINAGE), encoding="utf-8"))}
            lignes, _m = PV.preparer(fic, vois, ESSAI, "2026-12-02 19h00 Paris", {"AC"})
            valides = [dict(l, valide_par="Jean-Luc le " + jour) if l["jouable"] == "OUI" else l for l in lignes]
            colonnes, versions = DE.decliner(valides)
            os.makedirs(os.path.dirname(comb), exist_ok=True)
            with open(comb, "w", encoding="utf-8", newline="") as s:
                w = csv.DictWriter(s, fieldnames=colonnes)
                w.writeheader()
                w.writerows(versions)
        open(f_ttf, "w", encoding="utf-8", newline="").write("".join(garde))
        try:
            p = subprocess.run([sys.executable, "-B", os.path.join(dossier, "programmes", "JOUER_LES_VERSIONS.py"), ".",
                                comb, os.path.join(dossier, "_c6", "RESULTATS.csv"), "--cours=" + PM.COURS_DES_VINGT_ANS],
                               capture_output=True, text=True, timeout=600, cwd=dossier)
        finally:
            open(f_ttf, "w", encoding="utf-8", newline="").write(avant)
        out = p.stdout + p.stderr
        arret = [l.strip() for l in out.splitlines() if l.startswith("ARRÊT")]
        ok = (p.returncode == 1 and len(arret) == 1 and "frais ne se chiffrent pas" in arret[0]
              and "ACCOR en 2013" in arret[0] and "CALIBRAGE" not in out)
        return ok, "code %d · %s" % (p.returncode, (arret or ["aucun arrêt"])[0][:200])

    table = {"C1": cas_c1, "C2": cas_c2, "C3": cas_c3, "C4": cas_c4, "C5": cas_c5, "C6": cas_c6}
    for n in NOMS_DES_CAS:
        if n in voulus:
            un(n, table[n])


def passage(racine, sabotage):
    """Un passage : racine de travail, sabotage, cas dans un processus neuf ; rend les rouges.

    ① RÔLE — Isoler chaque passage.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` · `sabotage` : nom ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des cas rouges, ou None si le passage n'a pas pu tourner ; le texte du fils.
      [rend: 2]
    ⑥ TRAITEMENT — `preparer`, puis le fils `--cas`, délai 1 500 s ; il doit imprimer une ligne par cas voulu (tous
      pour Z0, les cibles du sabotage sinon).
    ⑦ UNITÉ — Des secondes (délai).
    ⑧ POURQUOI — R-734 : un passage qui n'a pas tourné ne passe jamais pour vert.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit puis efface un dossier temporaire.
    ⑪ TERMINAISON — Rend la main ; le fils peut être arrêté au délai (rendu None).
      [sort: non]
    """
    voulus = NOMS_DES_CAS if sabotage is None else SABOTAGES[sabotage][4]
    d = tempfile.mkdtemp(prefix="moulinette_compo_")
    try:
        motif = preparer(racine, d, sabotage)
        if motif:
            return None, motif
        try:
            p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--cas", d, ",".join(voulus)],
                               capture_output=True, text=True, timeout=DELAI_DU_CAS_S)
        except subprocess.TimeoutExpired:
            return None, "délai dépassé"
        sortie = [l for l in p.stdout.splitlines() if l.startswith(("VERT ", "ROUGE"))]
        if len(sortie) != len(voulus):
            return None, p.stdout + p.stderr
        return [l for l in sortie if l.startswith("ROUGE")], p.stdout
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv):
    """Lit la ligne de commande, joue Z0 et les sabotages, rend le code.

    ① RÔLE — Le chef d'orchestre.
    ② CONTEXTE D'APPEL — Le shell.
    ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — Une racine qui porte programmes/ et emp.py.
    ⑤ SORTIE — UNE valeur : le code 0, 1 ou 2. [rend: 1]
    ⑥ TRAITEMENT — Z0 ; puis chaque sabotage demandé ; un sabotage sans rouge est un défaut de l'épreuve.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve qui reste verte quand on retire ce qu'elle teste n'est pas une preuve.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if len(argv) >= 4 and argv[1] == "--cas":
        cas(argv[2], argv[3].split(","))
        return 0
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(os.path.join(args[0], "programmes")) or \
            not os.path.isfile(os.path.join(args[0], "emp.py")):
        print("usage : EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_DU_JOUR <racine> [--saboter[=S1,...]] — racine sans "
              "programmes/ ou sans emp.py")
        return 2
    racine = os.path.abspath(args[0])
    voulus = []
    for o in opts:
        if o == "--saboter":
            voulus = sorted(SABOTAGES)
        elif o.startswith("--saboter="):
            voulus = [x for x in o.split("=", 1)[1].split(",") if x]
            if any(x not in SABOTAGES for x in voulus):
                print("sabotage inconnu : %s" % voulus)
                return 2
        else:
            print("option inconnue : %s" % o)
            return 2
    rouges, texte = passage(racine, None)
    if rouges is None:
        print("Z0 N'A PAS PU TOURNER :\n" + texte[-3000:])
        return 2
    print("== Z0 programme tel quel : %d cas rouge(s)" % len(rouges))
    print("\n".join("   " + l for l in texte.splitlines() if l.startswith(("VERT ", "ROUGE"))), flush=True)
    code = 1 if rouges else 0
    sans_effet = []
    for s in voulus:
        r, texte = passage(racine, s)
        if r is None:
            print("== %s N'A PAS PU TOURNER : %s" % (s, texte[-800:]))
            return 2
        print("== %s %s : %d cas rouge(s) %s" % (s, SABOTAGES[s][3], len(r), [x.split(" — ")[0][6:] for x in r]),
              flush=True)
        if not r:
            sans_effet.append(s)
    if voulus:
        print("sabotages sans effet : %s" % sans_effet)
    code = 1 if (code or sans_effet) else 0
    print("VERDICT : %s" % ("tout est conforme" if code == 0 else "NON CONFORME"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
