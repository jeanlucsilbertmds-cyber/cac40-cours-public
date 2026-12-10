#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VERSER_LES_FRAGMENTS_DE_LA_GRILLE — verse dans la grille R-505 v2 les fragments écrits par les lots, sans main.
Écrit le Jeu 03-12-2026 (Paris), réunion M1 (A-1230). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Les lots du plan R505 (D, T, A, J…) ne touchent pas la grille donnees/GRILLE_R505_V2.csv sur leur
branche : chacun écrit un FRAGMENT hors du dépôt (/home/claude/PLAN_R505/preuves/GRILLE_<lot>.csv) qui dit, pour ses
lignes, l'état, la fonction, l'épreuve et le constat. La réunion les verse. Ce programme fait ce versement, pour qu'il
soit refait à l'identique (R-754 : ce qu'un programme peut faire, un programme le fait) et qu'un désaccord entre deux
lots ARRÊTE tout au lieu d'être tranché en silence par l'ordre de versement.

① RÔLE — Lire la grille et les fragments ; pour chaque ligne d'un fragment, remplacer dans la grille les cases que le
  fragment remplit, ou AJOUTER la ligne si le fragment la déclare nouvelle ; recaler l'empreinte des lignes portée par le
  constat de LOI-EMPREINTE ; recaler l'empreinte de la loi (« loi= ») si, et seulement si, le fragment nomme la
  relecture faite ; écrire la grille.
② CONTEXTE D'APPEL — À la main, par le Chat, à la réunion des lots :
  `python3 -B programmes/VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py --racine R F1.csv F2.csv …` (`--essai` : rien n'est
  écrit, le bilan seul ; `--loi-en-attente`, ou `--loi SOURCE --backlog SOURCE` : la loi et le BACKLOG relus, exigés
  pour recaler « loi= » — `--loi-en-attente` prend les deux copies que le juge lit,
  CONTRATS.LOI_R505_V2_EN_ATTENTE_D_I1 et CONTRATS.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1, sous la racine ; un
  chemin relatif donné par --loi ou --backlog est lu d'abord depuis le dossier courant, puis sous la racine, comme le
  fait `CONTROLER_LA_GRILLE.lire_une_source`). Exemple réel
  (09-12-2026, A-1349) : les décisions de Jean-Luc du 05-12-2026 écrites dans la copie de la loi lue par le juge, la
  ligne E5-K-CALIBRAGE-VERT ajoutée et « loi= » recalé en un seul versement.
③ ENTRÉE — la racine du dépôt ; les chemins des fragments (csv « ; », colonne `identifiant` obligatoire ; les autres
  colonnes qui sont aussi des colonnes de la grille sont versées ; `etat` peut manquer, voir ⑥ ; trois colonnes qui ne
  sont pas de la grille : `retraits` (⑥ ④bis), `nouvelle` (⑥ ⓝ), `relecture_de_la_loi` (⑥ ⓡ)) ; la loi et le BACKLOG
  relus (② : options), exigés seulement par ⓡ.
④ CONDITIONS D'ENTRÉE — La grille se lit et porte l'en-tête du contrat (CONTRATS.GRILLE_R505_V2). Sinon code 3.
⑤ SORTIE — La grille réécrite (même en-tête, même ordre des lignes, les lignes AJOUTÉES à la fin) et UN code : 0 =
  versé ; 2 = arrêté (une même case diffère entre deux fragments, un identifiant inconnu de la grille et non déclaré
  nouveau, une ligne nouvelle incomplète, un état illisible, une relecture de la loi vide ou sans loi nommée…) — rien
  n'est écrit ; 3 = le programme n'a pas pu tourner (la loi ou le BACKLOG relus ne se lisent pas, compris).
⑥ TRAITEMENT — ① lire chaque fragment ; ② pour chaque (identifiant, colonne) remplie par deux fragments avec deux
  valeurs différentes : ARRÊT ; ③ l'état d'un fragment sans colonne `etat` se lit dans son constat : la PREMIÈRE
  mention en capitales de « NON BRANCHÉ(E) » ou de « BRANCHÉ(E) » (« PROPOSÉ BRANCHÉ » compris) ; aucune → ARRÊT ;
  UN ÉTAT NE CHANGE JAMAIS EN SILENCE (réunion 3, 03-12-2026, défaut ⑨ (1) signalé par le lot R3A ; DÉLÉGUÉ — À REVOIR
  PAR JEAN-LUC) : l'état ainsi LU qui diffère de celui de la grille → ARRÊT (« changement d'état NON DÉCLARÉ ») ; seul
  un fragment AVEC la colonne `etat` change un état, et chaque changement est affiché (« ÉTAT CHANGÉ … ») ;
  ④ une case VIDE d'un fragment ne remplace rien (« rien touché ») ; ④bis RIEN NE DISPARAÎT D'UNE LIGNE EN SILENCE
  (N24 du superviseur R-759 de la réunion 3, 03-12-2026 ; R-751 ⑩ ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : pour TOUTE case
  versée sauf les deux qui ont leur propre règle (CASES_A_REGLE_PROPRE : `constat` s'allonge, `etat` a sa colonne),
  chaque élément (texte entre « , », « · » ou « ; ») présent dans la grille et absent de la case versée est un
  RETRAIT ; il doit être nommé dans la colonne `retraits` du fragment, sinon ARRÊT ; un nom déclaré qui n'est retiré
  de rien ARRÊTE aussi ; chaque retrait déclaré s'affiche (« RETRAIT DÉCLARÉ … ») ; ⑤ l'empreinte « lignes=<64 hex> » du constat de
  la ligne CONTRATS…LIGNE_D_EMPREINTE est recalculée par `CONTROLER_LA_GRILLE.empreintes` et `cle_d_empreinte` (le
  calcul du contrôleur, R-708), puis affichée ; ⑥ écrire. LE CONSTAT NE SE REMPLACE PAS, IL S'ALLONGE (lot R3A,
  03-12-2026, Q-R2-4 de la réunion 2 ; R-751 ⑩ « rien ne se supprime sans accord » ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) :
  `constat_garde` met l'ancien en tête, puis « · », puis celui du fragment — comme le faisait le lot P à la main.
  Avant ce lot, le constat était REMPLACÉ : les réunions M1 et 2 ont perdu des constats d'origine (restaurés depuis
  l'histoire git par le lot R3A).
  ⓝ UNE LIGNE NOUVELLE SE DÉCLARE (09-12-2026, défaut D1 de la relecture neuve du lot A-1349 : la condition d'A-1349
  ne vivait que dans le constat d'E5-K, aucune ligne ne la portait, la porte du verdict ne la voyait pas ; R-754 :
  ce que la grille doit retenir s'écrit par le programme qui la verse) : un identifiant inconnu de la grille ARRÊTE,
  sauf si sa colonne `nouvelle` vaut « oui » ; la ligne doit alors porter `etat` et chaque case de
  CASES_D_UNE_LIGNE_NOUVELLE non vide, sinon ARRÊT ; « oui » sur un identifiant qui existe déjà ARRÊTE ; la ligne est
  ajoutée à la fin et se DIT (« LIGNE AJOUTÉE »). Le contrôleur la juge ensuite comme toute autre ligne.
  ⓡ « loi= » SE RECALE AVEC LA RELECTURE NOMMÉE (09-12-2026, A-1349 : « le recalage de LOI-EMPREINTE par
  VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py » ; il se faisait jusque-là par un script hors du dépôt) : la condition est
  celle que le contrôleur écrit dans sa fiche ⑧ (« jusqu'à ce qu'un relecteur ait relu chaque ligne contre la loi
  nouvelle et recopié les deux empreintes que la faute affiche ») ; la ligne LOI-EMPREINTE d'un fragment porte donc la
  colonne `relecture_de_la_loi`, non vide, qui dit quelle relecture a été faite, par qui, quand ; alors seulement
  « loi=<64 hex> » est remplacé par `CONTROLER_LA_GRILLE.controler(...)['empreintes']['loi']` sur la loi et le
  BACKLOG nommés (②), et le constat s'allonge de « recalage loi= … (avant : …) ; relecture déclarée : … ». Sans
  la colonne, « loi= » n'est jamais touché, et le programme le DIT (« loi= non recalé : aucune relecture nommée »).
  La colonne vide, sur une autre ligne, sans loi nommée, qui porte elle-même « loi= » ou « lignes= », ou un constat qui
  ne porte pas exactement un « loi=<64 hex> » : ARRÊT. Quand la loi et le BACKLOG sont nommés, la grille est d'abord
  écrite à côté (copie provisoire) et le contrôleur y est REJOUÉ (`fautes_d_empreinte`) : s'il dit encore « les lignes
  de la grille ont changé », ou « la loi a changé » après un recalage, ARRÊT et rien n'est écrit (relecture neuve du
  09-12-2026, défauts (1) et (2) : un recalage annoncé réussi pouvait être faux, un recalage absent passait en silence).
⑦ UNITÉ — Des lignes et des cases de la grille.
⑧ POURQUOI — Une copie à la main d'environ trente cases longues se trompe sans bruit ; et deux lots qui disent deux
  choses d'une même ligne posent une question à Jean-Luc, pas un choix à l'ordre du versement.
⑨ CE QUI CLOCHE — (1) L'état lu dans le constat est une lecture de MOTS : un constat qui commencerait par « la ligne
  n'est pas NON BRANCHÉE » serait mal lu ; depuis la réunion 3 une mauvaise lecture ARRÊTE au lieu de changer l'état
  (incident du lot R3A : un fragment de restauration sans `etat` a passé 11 lignes de BRANCHÉ à non branché). (2) Le
  recalage de l'empreinte des lignes est le geste que la faute du contrôle demande (attaque N1 du superviseur R-759) :
  il atteste un versement, pas une relecture. Le recalage de « loi= » (⑥ ⓡ) exige qu'une relecture soit NOMMÉE ; il
  ne prouve pas qu'elle a été faite : le texte de la colonne repose sur la parole de celui qui l'écrit, et c'est au
  relecteur suivant d'en répondre. (3) Les colonnes d'un fragment qui ne sont pas dans la grille (sabotage,
  sortie_du_prouveur) sont ignorées et nommées au bilan.
⑩ EFFET — Écrit donnees/GRILLE_R505_V2.csv (sauf --essai, sauf arrêt), par une copie provisoire à côté
  (« .verser_provisoire »), effacée dans tous les cas.
⑪ TERMINAISON — Sort du programme. Un de mes appels peut-il ne pas revenir ? Non : lectures de fichiers, et, pour ⓡ,
  `CONTROLER_LA_GRILLE.controler`, dont le seul appel externe (`git show`) est borné à 60 secondes.
"""
import csv
import importlib.util
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
MOTIF_ETAT = re.compile(r"NON BRANCHÉE?|BRANCHÉE?")
# LES CASES QUI ONT LEUR PROPRE RÈGLE DE CHANGEMENT : `constat` ne fait que s'allonger (`constat_garde`) ; `etat` ne
# change que par la colonne etat du fragment, et le dit (« ÉTAT CHANGÉ »). Toute AUTRE case suit la règle des retraits.
CASES_A_REGLE_PROPRE = ("constat", "etat")
# N24 du superviseur de la réunion 3 : la colonne d'un fragment qui DÉCLARE les éléments retirés d'une ligne ; elle n'est
# pas une colonne de la grille (rien n'y est versé). SEPARATEURS : ceux des listes de la grille (« , » des cases
# fonction et epreuve, « · » des décisions, « ; ») — un élément est ce qui se trouve entre deux d'entre eux.
COLONNE_DES_RETRAITS = "retraits"
# ⓝ (09-12-2026, D1 de la relecture du lot A-1349) : la colonne d'un fragment qui DÉCLARE une ligne nouvelle (« oui ») ;
# les cases qu'une ligne nouvelle doit remplir (fonction, épreuve, seuils peuvent être vides : une ligne DÉCIDÉ_NON_BRANCHÉ
# n'en a pas encore).
COLONNE_NOUVELLE = "nouvelle"
CASES_D_UNE_LIGNE_NOUVELLE = ("libelle", "role", "etape", "decisions", "phrase_de_la_loi", "etat", "constat")
# ⓡ (09-12-2026, A-1349) : la colonne d'un fragment qui NOMME la relecture faite de la loi ; elle seule permet de recaler
# « loi= » dans le constat de LOI-EMPREINTE.
COLONNE_DE_LA_RELECTURE = "relecture_de_la_loi"
COLONNES_DU_FRAGMENT_SEUL = (COLONNE_DES_RETRAITS, COLONNE_NOUVELLE, COLONNE_DE_LA_RELECTURE)
MOTIF_LOI = re.compile(r"\bloi=([0-9a-f]{64})\b")
# défaut (1) de la relecture neuve du 09-12-2026 : un texte de relecture qui porte « loi=… » ou « lignes=… » est refusé
EMPREINTE_ECRITE = re.compile(r"\b(loi|lignes)=")
FAUTE_LOI, FAUTE_LIGNES = "la loi a changé", "les lignes de la grille ont changé"
SEPARATEURS = re.compile(r"\s*[,;·]\s*")


def _charger(nom):
    """Charge un programme voisin.
    ① RÔLE — lire le contrat et le contrôleur.
    ② CONTEXTE D'APPEL — `verser`.
    ③ ENTRÉE — `nom` : le nom du programme.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le module.
    [rend: 1]
    ⑥ TRAITEMENT — importlib.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708 : les colonnes et l'empreinte vivent là.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — exécute le module chargé.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def etat_lu_dans_le_constat(constat):
    """Rend l'état d'une ligne lu dans son constat, ou "" s'il ne se lit pas.
    ① RÔLE — ③ du programme.
    ② CONTEXTE D'APPEL — `verser`, pour un fragment sans colonne `etat`.
    ③ ENTRÉE — `constat` : le constat (texte).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : « BRANCHÉ », « DÉCIDÉ_NON_BRANCHÉ » ou "".
    [rend: 1]
    ⑥ TRAITEMENT — la première mention en capitales.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — les fragments des lots A et J n'ont pas de colonne `etat` ; leur constat l'écrit en tête.
    ⑨ CE QUI CLOCHE — ⑨ (1) du programme.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    m = MOTIF_ETAT.search(constat or "")
    if not m:
        return ""
    return "DÉCIDÉ_NON_BRANCHÉ" if m.group(0).startswith("NON") else "BRANCHÉ"


def elements(case):
    """Rend l'ensemble des éléments d'une case de la grille.
    ① RÔLE — N24 du superviseur de la réunion 3 : voir ce qui DISPARAÎT d'une case.
    ② CONTEXTE D'APPEL — `retraits`.
    ③ ENTRÉE — `case` : le texte de la case.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un ensemble de textes non vides.
    [rend: 1]
    ⑥ TRAITEMENT — découpe sur SEPARATEURS, bouts ôtés de leurs espaces.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — les cases fonction et epreuve sont des listes « a, b, c » ; une case de texte (libellé) est un ou
      plusieurs éléments.
    ⑨ CE QUI CLOCHE — un texte qui porte une virgule se découpe aussi : changer un libellé est un retrait à déclarer.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return {x for x in SEPARATEURS.split((case or "").strip()) if x}


def retraits(ancien, nouveau):
    """Rend les éléments de `ancien` absents de `nouveau`, triés.
    ① RÔLE — N24 : la propriété « aucun élément d'une case ne disparaît sans être déclaré ».
    ② CONTEXTE D'APPEL — `verser`, pour CHAQUE case versée hors CASES_A_REGLE_PROPRE ; l'épreuve de la réunion 3 bis
      (tests/EPREUVES_DE_LA_REUNION_3_Jeu_03-12-2026.py, U10).
    ③ ENTRÉE — deux textes de case : `ancien`, `nouveau`.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : une liste.
    [rend: 1]
    ⑥ TRAITEMENT — différence d'ensembles.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — VERSER remplaçait les cases fonction et epreuve EN BLOC : une ligne BRANCHÉE passait de 7 épreuves à 1
      avec le code 0 (E3-GLISSEMENT, mesure du superviseur).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return sorted(elements(ancien) - elements(nouveau))


def constat_garde(ancien, nouveau):
    """Rend le constat d'une ligne après versement : l'ancien en tête, puis le nouveau — jamais l'un à la place de l'autre.
    ① RÔLE — Q-R2-4 (réunion 2, lot R3A) : rien ne se supprime (R-751 ⑩).
    ② CONTEXTE D'APPEL — `verser`, pour la case `constat` d'une ligne qu'un fragment remplit ; l'épreuve du lot R3A
      (cas R2).
    ③ ENTRÉE — `ancien` : le constat de la grille · `nouveau` : celui du fragment.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le texte.
    [rend: 1]
    ⑥ TRAITEMENT — ① ancien vide → le nouveau · ② l'ancien déjà CONTENU dans le nouveau (le fragment l'a recopié,
      comme le lot P ; ou une restauration) → le nouveau · ③ le nouveau déjà contenu dans l'ancien (versement
      refait) → l'ancien · ④ sinon « <ancien> · <nouveau> ».
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Les réunions M1 et 2 ont remplacé des constats d'origine (exemple réel : E2-1, constat de la grille
      d'avant le lot M, perdu au versement 1c2c7e626).
    ⑨ CE QUI CLOCHE — Le texte ne fait que grandir ; « contenu » est une comparaison de texte exacte, bouts ôtés de
      leurs espaces.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    a, n = (ancien or "").strip(), (nouveau or "").strip()
    if not a or a in n:
        return nouveau
    if n in a:
        return ancien
    return "%s · %s" % (a, n)


def recaler_la_loi(constat, neuve, relecture):
    """Rend le constat de LOI-EMPREINTE avec « loi= » recopié, et l'ancienne valeur ; ou lève ValueError.
    ① RÔLE — ⑥ ⓡ du programme : le seul endroit où « loi= » change.
    ② CONTEXTE D'APPEL — `verser`, quand la ligne LOI-EMPREINTE d'un fragment porte `relecture_de_la_loi` ; l'épreuve
      tests/EPREUVES_DU_RECALAGE_DE_LA_LOI_Mer_09-12-2026.py (V1).
    ③ ENTRÉE — `constat` : le constat de LOI-EMPREINTE · `neuve` : l'empreinte rendue par
      `CONTROLER_LA_GRILLE.controler(...)['empreintes']['loi']` · `relecture` : le texte de la colonne.
    ④ CONDITIONS D'ENTRÉE — `constat` porte EXACTEMENT un « loi=<64 hex> » ; `neuve` a 64 caractères hexadécimaux ;
      `relecture` non vide. Sinon ValueError (le versement s'arrête, rien n'est écrit).
    ⑤ SORTIE — DEUX valeurs : le constat (inchangé si l'empreinte est la même) et l'ancienne empreinte.
    [rend: 2]
    ⑥ TRAITEMENT — remplacer l'unique occurrence ; si elle change, allonger le constat de « recalage loi= par
      VERSER_LES_FRAGMENTS_DE_LA_GRILLE (avant : …) ; relecture déclarée : … ».
    ⑦ UNITÉ — empreintes sha256, en hexadécimal.
    ⑧ POURQUOI — R-728 (ce qui se calcule ne s'écrit pas à la main) et la condition de la fiche ⑧ du contrôleur
      (relire, puis recopier) ; le 09-12-2026 le recalage se faisait par un script hors du dépôt.
    ⑨ CE QUI CLOCHE — la relecture est NOMMÉE, pas prouvée (⑨ (2) du programme).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    if not (relecture or "").strip():
        raise ValueError("relecture de la loi vide")
    if not re.fullmatch(r"[0-9a-f]{64}", neuve or ""):
        raise ValueError("empreinte de la loi illisible : %r" % (neuve,))
    portees = MOTIF_LOI.findall(constat or "")
    if len(portees) != 1:
        raise ValueError("le constat de LOI-EMPREINTE porte %d « loi=<64 hex> » (il en faut exactement un)" % len(portees))
    avant = portees[0]
    if avant == neuve:
        return constat, avant
    nouveau = MOTIF_LOI.sub("loi=" + neuve, constat, count=1)
    nouveau = "%s · Recalage loi= par VERSER_LES_FRAGMENTS_DE_LA_GRILLE (avant : %s) ; relecture déclarée : %s" % (
        nouveau.rstrip(), avant, relecture.strip())
    return nouveau, avant


def fautes_d_empreinte(racine, chemin_grille, source_loi, source_backlog):
    """Rend les fautes d'empreinte que le contrôleur écrit sur une grille : (faute « loi= », faute « lignes= »).
    ① RÔLE — Rejouer le contrôleur sur la grille ÉCRITE, avant qu'elle remplace la grille du dépôt (défaut (1) de la
      relecture neuve du 09-12-2026 : VERSER annonçait un recalage réussi, le contrôleur disait ensuite « la loi a changé »).
    ② CONTEXTE D'APPEL — `verser`, quand la loi et le BACKLOG relus sont nommés ; l'épreuve V4.
    ③ ENTRÉE — `racine` ; `chemin_grille` : la grille à contrôler (la copie provisoire) ; `source_loi`, `source_backlog`.
    ④ CONDITIONS D'ENTRÉE — celles de `CONTROLER_LA_GRILLE.controler` (sinon il lève : code 3 du programme).
    ⑤ SORTIE — DEUX valeurs : la faute « la loi a changé » ou "", la faute « les lignes … ont changé » ou "".
    [rend: 2]
    ⑥ TRAITEMENT — `controler`, puis la première faute qui porte chacun des deux textes.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — le contrôleur lit la DERNIÈRE valeur « loi= » (dict(re.findall(...))) : seul lui dit si le recalage tient.
    ⑨ CE QUI CLOCHE — reconnaît les fautes par leur texte (FAUTE_LOI, FAUTE_LIGNES) : un texte changé dans le contrôleur
      les ferait passer pour absentes ; l'épreuve V4 le verrait (elle exige la faute sur une grille fausse).
    ⑩ EFFET — lit des fichiers.
    ⑪ TERMINAISON — rend la main ; `git show` du contrôleur borné à 60 s.
    [sort: non]"""
    G = _charger("CONTROLER_LA_GRILLE")
    fautes = G.controler(racine, chemin_grille, source_loi, source_backlog)["fautes"]
    return (next((f for f in fautes if FAUTE_LOI in f), ""), next((f for f in fautes if FAUTE_LIGNES in f), ""))


def verser(racine, fragments, ecrire=True, dire=print, source_loi=None, source_backlog=None):
    """Verse les fragments ; rend le code de sortie.
    ① RÔLE — ① du programme.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : la racine · `fragments` : la liste des fragments · `ecrire`, `dire` · `source_loi`,
      `source_backlog` : la loi et le BACKLOG relus (chemins sous la racine, ou None), exigés par ⓡ seulement.
    ④ CONDITIONS D'ENTRÉE — ④ du programme.
    ⑤ SORTIE — UNE valeur : 0 ou 2.
    [rend: 1]
    ⑥ TRAITEMENT — ⑥ du programme.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — ⑨ du programme.
    ⑩ EFFET — écrit la grille (si `ecrire` et rien d'arrêté) ; une copie provisoire, toujours effacée.
    ⑪ TERMINAISON — rend la main ; lève si la grille, ou pour ⓡ la loi ou le BACKLOG, ne se lisent pas.
    [sort: non]"""
    C, G = _charger("CONTRATS_DES_FICHIERS"), _charger("CONTROLER_LA_GRILLE")
    chemin = os.path.join(racine, C.GRILLE_R505)
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        col = list(lecteur.fieldnames or [])
        lignes = list(lecteur)
    if col != list(C.GRILLE_R505_V2):
        raise ValueError("en-tête de la grille hors du contrat")
    par_id = {l["identifiant"]: l for l in lignes}
    voulu, source, arrets, ignorees, declares = {}, {}, [], set(), {}
    nouvelles, relecture = [], None                    # ⓝ les lignes ajoutées ; ⓡ (fragment, texte) de la relecture
    for frag in fragments:
        nom = os.path.basename(frag)
        with open(frag, encoding="utf-8", newline="") as f:
            lec = csv.DictReader(f, delimiter=";")
            cols = list(lec.fieldnames or [])
            rangs = list(lec)
        ignorees |= {"%s:%s" % (nom, c) for c in cols if c not in col and c not in COLONNES_DU_FRAGMENT_SEUL}
        for r in rangs:
            ident = r.get("identifiant", "")
            nouv = (r.get(COLONNE_NOUVELLE) or "").strip()
            if nouv not in ("", "oui"):
                arrets.append("%s : %s — colonne %s : %r (seul « oui » se lit)" % (nom, ident, COLONNE_NOUVELLE, nouv))
                continue
            if COLONNE_DE_LA_RELECTURE in cols:            # ⓡ : la relecture de la loi n'est lue que sur LOI-EMPREINTE
                texte = (r.get(COLONNE_DE_LA_RELECTURE) or "").strip()
                if ident == G.LIGNE_D_EMPREINTE:
                    if not texte:
                        arrets.append("%s : %s — colonne %s vide : « loi= » ne se recale qu'avec la relecture "
                                      "NOMMÉE (fiche ⑧ du contrôleur)" % (nom, ident, COLONNE_DE_LA_RELECTURE))
                        continue
                    if EMPREINTE_ECRITE.search(texte):     # relecture neuve du 09-12-2026, défaut (1)
                        arrets.append("%s : %s — la colonne %s porte « loi= » ou « lignes= » : le contrôleur lit la "
                                      "DERNIÈRE valeur du constat, une empreinte écrite là le tromperait" % (
                                          nom, ident, COLONNE_DE_LA_RELECTURE))
                        continue
                    if relecture is not None and relecture[1] != texte:
                        arrets.append("%s : %s — la relecture de la loi diffère de %s" % (nom, ident, relecture[0]))
                    relecture = (nom, texte)
                elif texte:
                    arrets.append("%s : %s — colonne %s hors de la ligne %s" % (nom, ident, COLONNE_DE_LA_RELECTURE,
                                                                                G.LIGNE_D_EMPREINTE))
                    continue
            if nouv == "oui" and ident in par_id and ident not in {l["identifiant"] for l in nouvelles}:
                arrets.append("%s : %s — déclarée nouvelle, mais la grille la porte déjà" % (nom, ident))
                continue
            if ident not in par_id:
                if nouv != "oui":
                    arrets.append("%s : identifiant %r inconnu de la grille (une ligne nouvelle se déclare par la "
                                  "colonne %s = « oui »)" % (nom, ident, COLONNE_NOUVELLE))
                    continue
                vides = [c for c in CASES_D_UNE_LIGNE_NOUVELLE if c not in cols or not (r.get(c) or "").strip()]
                if not ident.strip() or vides:
                    arrets.append("%s : ligne nouvelle %r incomplète — cases vides ou absentes : %s" % (
                        nom, ident, ", ".join(vides) or "identifiant"))
                    continue
                par_id[ident] = dict({c: "" for c in col}, identifiant=ident)   # ⓝ : vide, remplie ci-dessous
                nouvelles.append(par_id[ident])
            cases = {c: r[c] for c in cols if c in col and c != "identifiant" and (r.get(c) or "").strip()}
            # N24 : les éléments retirés se DÉCLARENT, un par un, dans la colonne `retraits` du fragment
            declares.setdefault(ident, set()).update(elements(r.get(COLONNE_DES_RETRAITS)))
            if "etat" not in cols and not (cases == {} and relecture is not None and ident == G.LIGNE_D_EMPREINTE):
                # (ⓡ : une ligne LOI-EMPREINTE qui ne porte QUE la relecture ne verse aucune case : rien à lire)
                e = etat_lu_dans_le_constat(r.get("constat"))
                if not e:
                    arrets.append("%s : %s — état illisible dans le constat" % (nom, ident))
                    continue
                if e != par_id[ident]["etat"]:                # réunion 3 : un état ne change JAMAIS en silence
                    arrets.append("%s : %s — changement d'état NON DÉCLARÉ (grille %s, lu %s dans le constat) : "
                                  "un changement d'état se déclare par la colonne etat" % (
                                      nom, ident, par_id[ident]["etat"], e))
                    continue
                cases["etat"] = e
            if cases.get("etat") and cases["etat"] not in C.ETATS_DE_LA_GRILLE:
                arrets.append("%s : %s — état %r hors du contrat" % (nom, ident, cases["etat"]))
                continue
            for c, v in cases.items():
                cle = (ident, c)
                if cle in voulu and voulu[cle] != v:
                    arrets.append("%s : %s — la case %s diffère de %s" % (nom, ident, c, source[cle]))
                voulu[cle], source[cle] = v, nom
    # N24 du superviseur de la réunion 3 — RIEN NE DISPARAÎT D'UNE LIGNE EN SILENCE (R-751 ⑩) : pour chaque case versée
    # (sauf CASES_A_REGLE_PROPRE : `constat` ne fait que s'allonger, `etat` a sa colonne), chaque élément de la grille
    # absent de la case versée est un RETRAIT ; un retrait non nommé dans la colonne `retraits` du fragment ARRÊTE ; un nom déclaré qui n'est
    # retiré d'aucune case de la ligne ARRÊTE aussi (une déclaration fausse ne passe pas).
    dits = []
    for ident in sorted({i for i, _c in voulu}):
        retires = {x for (i, c), v in voulu.items() if i == ident and c not in CASES_A_REGLE_PROPRE
                   for x in retraits(par_id[ident][c], v)}
        for (i, c), v in sorted(voulu.items()):
            if i != ident or c in CASES_A_REGLE_PROPRE:
                continue
            for x in retraits(par_id[ident][c], v):
                if x in declares.get(ident, set()):
                    dits.append("RETRAIT DÉCLARÉ %-26s %s : %s (%s)" % (ident, c, x, source[(i, c)]))
                else:
                    arrets.append("%s : %s — RETRAIT NON DÉCLARÉ dans la case %s : %r (ligne %s) ; un retrait se "
                                  "déclare par la colonne %s du fragment" % (source[(i, c)], ident, c, x,
                                                                             par_id[ident]["etat"], COLONNE_DES_RETRAITS))
        for x in sorted(declares.get(ident, set()) - retires):
            arrets.append("%s — retrait DÉCLARÉ mais absent : %r n'est retiré d'aucune case" % (ident, x))
    for ident in sorted(set(declares) - {i for i, _c in voulu}):
        if declares[ident]:
            arrets.append("%s — retraits déclarés sur une ligne dont aucune case n'est versée : %s" % (
                ident, sorted(declares[ident])))
    neuve = None
    if relecture is not None:                             # ⓡ : la loi relue doit être nommée ; l'empreinte se CALCULE
        if not (source_loi and source_backlog):
            arrets.append("%s : %s — relecture de la loi nommée, mais ni la loi ni le BACKLOG relus ne le sont "
                          "(--loi-en-attente, ou --loi et --backlog)" % (relecture[0], G.LIGNE_D_EMPREINTE))
        else:
            neuve = G.controler(racine, chemin, source_loi, source_backlog)["empreintes"]["loi"]
    if arrets:
        for a in arrets:
            dire("ARRÊT : " + a)
        return 2
    for d in dits:
        dire(d)
    changees = {}
    for (ident, c), v in voulu.items():
        if c == "constat":                                   # lot R3A, Q-R2-4 : l'ancien reste en tête
            v = constat_garde(par_id[ident][c], v)
        if c == "etat" and par_id[ident][c] != v and not any(par_id[ident] is l for l in nouvelles):   # se DIT
            dire("ÉTAT CHANGÉ %-26s %s → %s (déclaré par la colonne etat de %s)" % (
                ident, par_id[ident][c], v, source[(ident, c)]))
        if par_id[ident][c] != v:
            changees.setdefault(ident, []).append(c)
            par_id[ident][c] = v
    for l in nouvelles:                                   # ⓝ : ajoutées à la fin, et dites
        lignes.append(l)
        dire("LIGNE AJOUTÉE %-26s %s (déclarée nouvelle par %s)" % (l["identifiant"], l["etat"],
                                                                    source[(l["identifiant"], "etat")]))
    for ident in sorted(changees):
        dire("VERSÉ %-26s %-20s cases : %s (%s)" % (ident, par_id[ident]["etat"], ", ".join(sorted(changees[ident])),
                                                    source[(ident, sorted(changees[ident])[0])]))
    for x in sorted(ignorees):
        dire("COLONNE IGNORÉE (absente de la grille) : " + x)
    e = G.empreintes("", [l["identifiant"] for l in lignes], {l["identifiant"]: G.cle_d_empreinte(l) for l in lignes})[1]
    le = par_id.get(G.LIGNE_D_EMPREINTE)
    if le is not None and re.search(r"lignes=[0-9a-f]{64}", le["constat"]):
        avant = re.search(r"lignes=([0-9a-f]{64})", le["constat"]).group(1)
        le["constat"] = re.sub(r"lignes=[0-9a-f]{64}", "lignes=" + e, le["constat"])
        dire("EMPREINTE DES LIGNES (%s) : %s → %s" % (G.LIGNE_D_EMPREINTE, avant[:12], e[:12]))
    if neuve is not None:                                 # ⓡ : après le versement, sur le constat final
        try:
            le["constat"], avant = recaler_la_loi(le["constat"] if le else "", neuve, relecture[1])
        except ValueError as ex:
            dire("ARRÊT : %s — %s" % (G.LIGNE_D_EMPREINTE, ex))
            return 2
        dire("EMPREINTE DE LA LOI (%s) : %s → %s (relecture déclarée par %s)" % (
            G.LIGNE_D_EMPREINTE, avant[:12], neuve[:12], relecture[0]) if avant != neuve else
             "EMPREINTE DE LA LOI (%s) : inchangée, %s — rien recopié" % (G.LIGNE_D_EMPREINTE, neuve[:12]))
    else:                                                 # défaut (2) : jamais de passage en silence
        dire("loi= non recalé : aucune relecture nommée")
    provisoire = chemin + ".verser_provisoire"
    with open(provisoire, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=col, delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    try:
        if source_loi and source_backlog:                 # défaut (1) : le contrôleur rejoué sur la grille écrite
            f_loi, f_lignes = fautes_d_empreinte(racine, provisoire, source_loi, source_backlog)
            if f_lignes or (neuve is not None and f_loi):
                dire("ARRÊT : après écriture, le contrôleur dit encore : %s — rien n'est écrit" % " · ".join(
                    x for x in (f_loi if neuve is not None else "", f_lignes) if x))
                return 2
            if f_loi:
                dire("loi= non recalé : la loi lue a changé depuis le dernier recalage ; le contrôleur rougira jusqu'à "
                     "une relecture nommée")
        dire("BILAN : %d ligne(s) changée(s) dont %d ajoutée(s) ; %d BRANCHÉE(S) dans la grille" % (
            len(changees), len(nouvelles), sum(l["etat"] == "BRANCHÉ" for l in lignes)))
        if ecrire:
            os.replace(provisoire, chemin)
    finally:
        if os.path.exists(provisoire):
            os.remove(provisoire)
    return 0


def main():
    """La ligne de commande.
    ① RÔLE — ② du programme.
    ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — argv.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — le code (⑤ du programme).
    [rend: rien]
    ⑥ TRAITEMENT — options (② du programme), `verser`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — celui de `verser`.
    ⑪ TERMINAISON — sort.
    [sort: oui]"""
    a, racine, essai, frags = sys.argv[1:], os.path.dirname(ICI), False, []
    loi = backlog = None
    en_attente = False
    while a:
        x = a.pop(0)
        if x == "--racine" and a:
            racine = a.pop(0)
        elif x == "--essai":
            essai = True
        elif x == "--loi-en-attente":
            en_attente = True
        elif x == "--loi" and a:
            loi = a.pop(0)
        elif x == "--backlog" and a:
            backlog = a.pop(0)
        elif x.startswith("--"):
            print("option inconnue : %s" % x)
            sys.exit(3)
        else:
            frags.append(x)
    if not frags or (en_attente and (loi or backlog)):
        print("usage : [--racine R] [--essai] [--loi-en-attente | --loi SOURCE --backlog SOURCE] FRAGMENT.csv …")
        sys.exit(3)
    if en_attente:                 # chemins SOUS LA RACINE : `lire_une_source` essaie d'abord le chemin tel quel, depuis
        C = _charger("CONTRATS_DES_FICHIERS")             # le dossier courant (mesuré le 09-12-2026 par l'épreuve V1)
        loi, backlog = (os.path.join(os.path.abspath(racine), x) for x in (
            C.LOI_R505_V2_EN_ATTENTE_D_I1, C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1))
    try:
        code = verser(os.path.abspath(racine), frags, ecrire=not essai, source_loi=loi, source_backlog=backlog)
    except Exception as ex:
        print("VERSER_LES_FRAGMENTS_DE_LA_GRILLE : N'A PAS PU TOURNER (%s) : %s" % (type(ex).__name__, ex))
        sys.exit(3)
    sys.exit(code)


if __name__ == "__main__":
    main()
