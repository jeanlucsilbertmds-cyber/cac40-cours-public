#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py — Mer 07-10-2026 (Paris)
DÉCIDÉ · outil · Rôle : proposer, pour UNE stratégie, les réglages à essayer.
Quand l'appeler : à la main, quand une stratégie entre dans la recherche de sa meilleure version.

USAGE
    python3 PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py <registre> <ID_FICHE> <voisinage> <essai> <dossier_sortie>
    exemple :
    python3 programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py \
        donnees/cac40_strategies.csv C5E10-OBS-V1 donnees/combinatoires/VOISINAGE.csv E01 donnees/combinatoires

CE QUE CE PROGRAMME EST DANS LA CHAÎNE (action A-541 du BACKLOG)
    La chaîne TROUVER_LA_VERSION_OPTIMALE_DES_STRATEGIES compte cinq fonctions :
    ⓪ CE PROGRAMME — propose les réglages à essayer, que Jean-Luc valide ;
    ① DECLINER_LES_STRATEGIES — croise ces réglages en versions figées ;
    ② jouer — rejoue chaque version sur les cours (juge des stratégies) ;
    ③ TRIER_LES_VARIANTES — écarte celles qui restent sous un seuil ;
    ④ juger — examine à fond les versions retenues. Jean-Luc décide.

① RÔLE — Transformer la fiche d'une stratégie en une liste de réglages à
  essayer, réglage par réglage, pour que Jean-Luc la valide AVANT tout calcul.
  Une stratégie est une idée rendue assez précise pour qu'un programme la joue
  (A-541, complément du 07-10-2026) ; essayer seulement le réglage où elle a été
  trouvée ne dit rien de ses voisins. Ce programme ne calcule aucun gain.
② CONTEXTE D'APPEL — À la main, par le Chat, à la demande de Jean-Luc. Aucune
  tâche automatique ne l'appelle : le déclenchement automatique reste à décider
  par Jean-Luc (A-541). `programmes/EPREUVES_DE_LA_DECLINAISON.py` l'appelle
  pour l'éprouver.
③ ENTRÉE — La ligne de commande, cinq arguments obligatoires :
  `<registre>` : le registre des stratégies, `donnees/cac40_strategies.csv` ;
  `<ID_FICHE>` : l'identifiant d'une ligne de ce registre, par exemple
  `C5E10-OBS-V1` ; `<voisinage>` : le fichier qui dit jusqu'où aller autour de
  chaque réglage (colonnes parametre, pas, de_part_et_d_autre, minimum, maximum,
  unite, raison, et depuis le 11-11-2026 `liste` : quand elle est remplie, ses
  valeurs sont essayées telles quelles, « sans stop » et « aucune » compris ; depuis le 25-12-2026, une ligne
  « signal.<nom> » par réglage du signal à faire varier, et une ligne « vente_sur_signal » qui liste les ventes) ; `<essai>` : le numéro d'essai, E01 à E99 ;
  `<dossier_sortie>` : le dossier où écrire le tableau.
④ CONDITIONS D'ENTRÉE — Le registre contient la fiche demandée ; si elle y est écrite plusieurs fois, sa DERNIÈRE
  ligne fait foi (décision n°83, depuis le 05-11-2026 ; avant, une fiche double était refusée).
  DEPUIS LE 03-12-2026 (lot M, A-1225 ; A-541 : « toutes les stratégies reçoivent la même grille », VOISINAGE.csv
  seule source des valeurs) : la grille fabriquée porte TOUJOURS « sans stop », « aucune » (durée) et « toujours »
  (quand jouer) — sinon refus nommé (`mots_toujours_presents`) ; la fiche ajoute sa valeur, ne retire rien.
  DEPUIS LE 30-12-2026 (A-1696) : CHAQUE valeur de la liste commune doit y être (`valeurs_communes_absentes`), pas seulement ces mots.
  La fiche porte un objectif (`tp`), un stop (`sl`), une durée (`horizon`) et un
  univers lisibles : chaque code de l'univers doit exister au référentiel des
  valeurs (`REFERENTIEL_VALEURS*.csv`, un seul, dans le dossier du registre) et
  n'y être pas marqué hors univers (exemple réel : ArcelorMittal, MT, coté à
  Amsterdam, écarté par Jean-Luc le 13-09-2026) — ou bien l'univers est le mot
  « COMPOSITION DU JOUR », SEUL (A-780 ; depuis le 02-12-2026, lot UNIVERS2 :
  reconnu par le juge, proposé seul, sans déclinaison par valeur). Objectif au moins 0,01 %, sans borne
  haute ; stop entre 0,01 et 100 % (A-1150, 02-12-2026 ; avant : 50 % pour les deux). Le pas de voisinage de la durée est un nombre entier. Le
  voisinage porte une ligne pour tp, sl et horizon. L'identifiant ne contient
  que lettres, chiffres, point, tiret ou tiret bas. Le tableau à écrire n'existe
  pas déjà : un numéro d'essai ne sert qu'une fois (A-541, décision de Jean-Luc
  du 07-10-2026 à 17h59). DEPUIS LE 19-11-2026 (A-923, A-925) : la fiche suit le CONTRAT DE STRATÉGIE
  (`CONTRATS_DES_FICHIERS.CONTRAT_DE_STRATEGIE`, contrôlé par `manques_du_contrat`) — signal nommé et chargeable,
  période, moment d'achat, données, univers connu du référentiel et de donnees/VALEURS_TTF.csv ; chaque case
  refusée est nommée. Exemple réel : C5E10-TP5-SL5, qui passait ⓪ le 19-11-2026, est refusé (signal, période).
⑤ SORTIE — Un code de sortie et un fichier. 0 : le tableau
  `VARIABLES_DE_DECLINAISON_<ID_FICHE>_<essai>.csv` est écrit puis relu
  conforme · 1 : une condition d'entrée manque, rien n'est écrit · 2 : arguments
  absents, ce texte est affiché ; ou (depuis le 19-11-2026) le contrat de stratégie n'a pas pu être contrôlé.
⑥ TRAITEMENT — ① vérifier les arguments · ② lire la fiche et le référentiel ·
  ③ lire le voisinage · ④ pour l'objectif, le stop et la durée, entourer la
  valeur de la fiche de ses voisins · ⑤ proposer les ensembles de valeurs :
  l'univers de la fiche, puis chacune de ses valeurs seule s'il en a plusieurs ·
  ⑥ ajouter, marqués NON jouables, les réglages du signal, que `jouer` ne sait
  pas encore faire varier (A-542), puis le moment d'achat et les filtres, avec la
  valeur de la fiche, que le juge ne lit pas encore (A-546 ⑤ ⑥) · ⑦ écrire sans jamais écraser · ⑧ relire et
  vérifier que le fichier dit ce qui a été calculé · ⑨ afficher le nombre de
  versions que DECLINER_LES_STRATEGIES fabriquera.
⑦ UNITÉ — Dans ce tableau, objectif et stop sont en POURCENTS du prix d'entrée,
  toujours positifs (le stop « −2,5 % » s'écrit 2.5) · durée en SÉANCES de
  bourse · univers en MNÉMONIQUES (codes courts : TTE, ENGI…), les codes d'un
  même ensemble séparés par des virgules, les ensembles séparés par des
  points-virgules.
⑧ POURQUOI — Jean-Luc, 07-10-2026 à 18h18 : la fonction qui fabrique la liste
  des réglages à essayer « n'était pas décrite jusqu'à maintenant ». Choisir les
  valeurs à essayer est une DÉCISION : le programme propose, Jean-Luc tranche
  (R-754 : ce qu'un programme peut faire, un programme le fait ; le dialogue sert
  à décider). La règle du voisinage vit dans un fichier, jamais dans le code.
  La durée est lue par `COMMUN.lire_horizon_ou_aucune` (depuis le 11-11-2026 :
  « aucune » est lisible), la lecture commune d'un horizon du dépôt : deux
  implémentations d'une même chose divergent toujours (R-708).
⑨ CE QUI CLOCHE — ① La règle de voisinage n'est pas décidée par Jean-Luc : le
  fichier fourni pour l'essai E01 est une PROPOSITION ; la liste du stop
  (11-11-2026) est la grille choisie par le Chat sur délégation de Jean-Luc du
  19-10-2026 à 20h22 (A-541). ② Les ensembles de
  valeurs se limitent à l'univers de la fiche et à ses valeurs prises une à
  une : les secteurs et les groupes d'A-540 n'existent pas encore en fichier.
  ③ Les réglages du signal ne varient que si la fiche les NOMME dans `reglages_signal`
  et si le voisinage les liste (ligne « signal.<nom> », 25-12-2026, A-542) ; ceux de C5 (durée du CMF, durée et seuil
  du CCI) sont écrits en dur dans son module : listés, toujours pas jouables. ④ La période de
  la fiche n'est pas déclinée. ⑤ L'objectif et le stop sont lus par une
  lecture propre à ce programme, et non par `pourcent` du juge des stratégies,
  parce que `pourcent` lit « −0,6 % » comme 60 % (mesuré le 07-10-2026 :
  `pourcent('-0.6%')` rend 0.6) — défaut du juge, à consigner au BACKLOG.
⑩ EFFET — Écrit UN fichier nouveau dans `<dossier_sortie>`, créé en mode
  exclusif : s'il apparaît entre le contrôle et l'écriture, rien n'est écrasé.
  Si la relecture montre un fichier abîmé, il est effacé et le programme sort en 1.
  Ne modifie ni le registre, ni le voisinage, ni aucun autre fichier.
⑪ TERMINAISON — SORT DU PROGRAMME avec 0, 1 ou 2. Aucun appel réseau, aucun
  appel qui puisse ne pas revenir.
⑫ DÉFINITIONS —
  le registre des stratégies : `donnees/cac40_strategies.csv`, une ligne par stratégie, avec son état de vie.
  une fiche : une ligne de ce registre.
  un essai : une recherche de meilleure version sur une stratégie, numérotée E01, E02… ; un nouvel essai sur la même stratégie prend le numéro suivant.
  le voisinage : le fichier qui dit, pour chaque réglage, de combien on s'écarte de la valeur de la fiche et combien de fois.
  le référentiel des valeurs : `donnees/REFERENTIEL_VALEURS*.csv`, qui donne pour chaque valeur du CAC 40 son code court (mnémonique).
  jouer : la fonction du juge des stratégies (`programmes/JUGE_DES_STRATEGIES.py`) qui rejoue une stratégie sur les cours.
  le CMF : le flux monétaire de Chaikin, qui mesure si l'argent entre ou sort d'une valeur.
  le CCI : l'indice qui mesure de combien le prix s'écarte de sa moyenne récente.
"""
import csv
import glob
import json
import math
import os
import re
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import COMMUN  # noqa: E402  la lecture d'horizon et de tableau vit là (R-708)
import CONTRATS_DES_FICHIERS as CONTRAT  # noqa: E402  la règle « la dernière ligne d'un identifiant fait foi » (n°83)

COLONNES = ["strategie", "essai", "parametre", "valeur_fiche", "valeurs_a_essayer",
            "unite", "jouable", "raison", "valide_par", "prepare_le"]
REGLAGES_DE_SORTIE = (("tp", "pourcents"), ("sl", "pourcents"), ("horizon", "seances"))
# LES RÉGLAGES DU SIGNAL, VARIABLES DEPUIS LE 25-12-2026 (A-542, « temps 2 » d'A-1656) : une ligne « signal.<nom> » au
# voisinage, avec sa liste, fait varier le réglage <nom> que la fiche nomme dans `reglages_signal`. Sans aucune ligne
# « signal.… », le tableau reste mot pour mot celui d'avant, avec les trois lignes NON jouables ci-dessous.
PREFIXE_DU_SIGNAL = "signal."
VENTES_AU_VOISINAGE = "vente_sur_signal"   # la ligne du voisinage qui liste les ventes à essayer à la place de l'objectif
QUAND_JOUER_AU_VOISINAGE = "quand_jouer"
ACHAT_AU_VOISINAGE = "entree"   # la ligne du voisinage qui liste les prix fixés à essayer (A-1666, 27-12-2026)
REGLAGES_DU_SIGNAL = (
    ("duree_cmf", "durée de calcul du CMF"),
    ("duree_cci", "durée de calcul du CCI"),
    ("seuil_cci", "seuil du CCI sous lequel on achète"),
)
# LE MOMENT D'ACHAT ET LES FILTRES FONT PARTIE DE L'IDENTITÉ D'UNE STRATÉGIE, mais le
# juge ne lit pas ces deux colonnes de la fiche : il achète toujours à l'ouverture du
# lendemain et n'applique aucun filtre (constat écrit dans A-546 ⑤ ⑥ le 10-10-2026).
# DEPUIS LE 27-12-2026 (A-1666), un achat à prix fixé (« prix fixé 5 % sous la clôture ») est lu par le juge : sa ligne est
# JOUABLE, et son pourcentage peut varier (`ligne_de_l_achat_a_prix_fixe`). Tout autre moment d'achat reste comme suit.
# Ils figurent au tableau, NON jouables, avec la valeur de la fiche, pour ne pas être
# oubliés (décision de Jean-Luc du 10-10-2026 à 18h29, « Oui »).
REGLAGES_D_ACHAT = (
    ("entree", "moment et prix d'achat après le signal"),
    ("filtres", "conditions à remplir en plus du signal pour acheter"),
)
FORME_ID = re.compile(r"^[A-Za-z0-9_.\-]+$")
FORME_ESSAI = re.compile(r"^E[0-9]{2}$")
FORME_POURCENT = re.compile(r"^[+\-]?[0-9]+([.,][0-9]+)?$")
# LA GRILLE DU VOISINAGE VIT DANS COMMUN.py DEPUIS LE 11-11-2026 (plan V7, bloc 5l ⑥) : `voisins`, `pas_entier` et
# les deux bornes des pourcents y ont été DÉPLACÉS tels quels, pour que le juge des stratégies fabrique ses voisins par
# la même fonction que ce programme (R-708) sans dépendre de lui. Ils restent appelables ici sous leur nom.
from COMMUN import voisins, pas_entier, POURCENT_MINIMUM, POURCENT_MAXIMUM  # noqa: E402,F401


def lire_tableau(chemin):
    """Lit un fichier de tableau par la lecture commune du dépôt, ou lève une erreur claire.

    ① RÔLE — Lire registre, voisinage et référentiel par `COMMUN.lire_csv`, la
      lecture commune (R-708), en transformant une lecture ratée en erreur.
    ② CONTEXTE D'APPEL — `main`, trois fois, puis une fois pour relire le tableau écrit.
    ③ ENTRÉE — `chemin` : un fichier CSV.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des lignes, chacune un dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — ① appeler `COMMUN.lire_csv` · ② si ce n'est pas une liste,
      lever OSError avec la raison.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `COMMUN.lire_csv` distingue « illisible » de « vide » : un
      fichier illisible ne doit jamais passer pour un tableau sans ligne.
    ⑨ CE QUI CLOCHE — Un fichier qui n'a qu'une ligne d'en-tête rend une liste
      vide : le refus vient alors de l'appelant.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève OSError.
      [sort: non]
    """
    lignes = COMMUN.lire_csv(chemin)
    if not isinstance(lignes, list):
        raise OSError("lecture ratée de %s : %s" % (chemin, getattr(lignes, "raison", lignes)))
    return lignes


def pourcents_de(texte):
    """Lit un pourcentage écrit au registre : « +4.0% », « -2.5% », « 4 » → 4.0, 2.5, 4.0.

    ① RÔLE — Rendre la grandeur d'un objectif ou d'un stop, en pourcents, sans signe.
    ② CONTEXTE D'APPEL — `preparer`, deux fois : objectif et stop.
    ③ ENTRÉE — `texte` : le contenu d'une case, par exemple « -2.5% ».
    ④ CONDITIONS D'ENTRÉE — Aucune : toute chaîne est acceptée.
    ⑤ SORTIE — UNE valeur : le nombre positif lu, en pourcents, ou `None` si la
      case n'est pas un nombre simple (« à renseigner », « 4-5 », « nan », vide).
      [rend: 1]
    ⑥ TRAITEMENT — ① retirer les espaces et le « % » final · ② exiger la forme
      « signe facultatif, chiffres, décimales facultatives » · ③ rendre la
      valeur sans signe, ou None.
    ⑦ UNITÉ — Des POURCENTS : 2.5 veut dire 2,5 %.
    ⑧ POURQUOI — Le registre écrit le stop « -2.5% » ; la proposition travaille sur
      sa grandeur. La forme est exigée parce qu'une lecture permissive lisait
      « 4-5 » comme 45 (relevé à la relecture du 07-10-2026).
    ⑨ CE QUI CLOCHE — Le signe est jeté : « -4 » et « +4 » donnent 4.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    t = (texte or "").replace(" ", "").rstrip("%")
    if not FORME_POURCENT.match(t):
        return None
    return abs(float(t.replace(",", ".")))


def ecrire_nombre(v):
    """Écrit un nombre sans zéros inutiles : 4.0 → « 4 », 2.5 → « 2.5 ».

    ① RÔLE — Rendre le tableau lisible par Jean-Luc et par DECLINER_LES_STRATEGIES.
    ② CONTEXTE D'APPEL — `preparer`, pour chaque valeur écrite.
    ③ ENTRÉE — `v` : un nombre positif, déjà arrondi à quatre décimales.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : le texte du nombre.
      [rend: 1]
    ⑥ TRAITEMENT — ① écrire avec quatre décimales · ② retirer les zéros et le
      point final inutiles.
    ⑦ UNITÉ — Celle du nombre.
    ⑧ POURQUOI — « 4.0000 » se lit mal sur un téléphone.
    ⑨ CE QUI CLOCHE — Un nombre plus petit que 0,00005 s'écrit « 0 » : aucun
      réglage du projet n'est aussi petit.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return ("%.4f" % v).rstrip("0").rstrip(".")


def nouvelle_ligne(ident, essai, horodatage, parametre, valeur_fiche, valeurs, unite, jouable, raison):
    """Fabrique une ligne du tableau, case de validation vide.

    ① RÔLE — Donner à chaque ligne la même forme et les mêmes colonnes.
    ② CONTEXTE D'APPEL — `preparer`, une fois par réglage.
    ③ ENTRÉE — `ident` : l'identifiant de la fiche · `essai` : « E01 »… ·
      `horodatage` : l'heure de préparation · `parametre` : le nom du réglage ·
      `valeur_fiche` : sa valeur à la fiche · `valeurs` : ses valeurs à essayer,
      séparées par des points-virgules · `unite` : son unité · `jouable` : « OUI »
      ou « NON » · `raison` : pourquoi ces valeurs.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : un dictionnaire portant les colonnes de `COLONNES`.
      [rend: 1]
    ⑥ TRAITEMENT — assembler le dictionnaire, `valide_par` vide.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La validation appartient à Jean-Luc : le programme laisse la case vide.
    ⑨ CE QUI CLOCHE — rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return {"strategie": ident, "essai": essai, "parametre": parametre,
            "valeur_fiche": valeur_fiche, "valeurs_a_essayer": valeurs, "unite": unite,
            "jouable": jouable, "raison": raison, "valide_par": "", "prepare_le": horodatage}


def valeur_de_sortie(parametre, texte):
    """Lit une valeur de sortie écrite (fiche ou liste) : un nombre, le MOT de « aucune » / « sans stop », ou None.

    ① RÔLE — LA lecture d'une valeur de l'objectif, du stop ou de la durée dans ce programme, mots compris : la case de
      la fiche et chaque élément de la colonne `liste` du voisinage passent par elle.
    ② CONTEXTE D'APPEL — `preparer`, pour la valeur de la fiche ; `valeurs_de_la_liste`, pour chaque élément.
    ③ ENTRÉE — `parametre` : « tp », « sl » ou « horizon » · `texte` : la case, par exemple « -2.5% », « 12 »,
      « sans stop », « 20j », « aucune ».
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : pour « sl », `COMMUN.MOT_DU_STOP_AUCUN` si le texte est « sans stop » (lu par
      `COMMUN.est_le_mot_du_stop_aucun`) ; pour « tp », le mot d'une vente sur signal (« clôture > MM5 », lu par
      `COMMUN.lire_vente_sur_signal`, A-645), ou `COMMUN.MOT_DE_L_OBJECTIF_AUCUN` (« sans objectif », A-1666) ; pour « horizon », `COMMUN.MOT_DE_L_HORIZON_AUCUNE` si le texte est
      « aucune » (lu par `COMMUN.lire_horizon_ou_aucune`) ; sinon le nombre lu (pourcents par `pourcents_de`, entre
      POURCENT_MINIMUM et `COMMUN.pourcent_maximum_du_reglage` — aucune borne haute pour tp, 100 pour sl, A-1150 ; séances entières > 0 par `COMMUN.lire_horizon_ou_aucune`, en nombre à
      virgule) ; None si illisible ou hors des bornes.
      [rend: 1]
    ⑥ TRAITEMENT — ① reconnaître le mot du paramètre · ② sinon lire le nombre par la lecture de son unité · ③ borner.
    ⑦ UNITÉ — Pourcents pour tp et sl (2.5 vaut 2,5 %) ; séances pour l'horizon.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC du 19-10-2026 à 20h22 (A-541) : le stop s'essaie aussi « sans stop » ; la durée
      « aucune » (plan V7, bloc 4 ; A-645) s'écrit par le mot du contrat du lot 0. Les mots se reconnaissent dans
      COMMUN, une fois (R-708) ; un mot n'est jamais un très grand nombre (A-541 ⑤).
    ⑨ CE QUI CLOCHE — « sans stop » n'existe pas pour l'objectif : un tp « sans stop » rend None (refusé).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main ; ses appels aussi.
      [sort: non]
    """
    if parametre == "sl" and COMMUN.est_le_mot_du_stop_aucun(texte):
        return COMMUN.MOT_DU_STOP_AUCUN
    if parametre == "tp" and COMMUN.est_le_mot_de_l_objectif_aucun(texte):   # A-1666, 27-12-2026
        return COMMUN.MOT_DE_L_OBJECTIF_AUCUN
    if parametre == "tp" and COMMUN.lire_vente_sur_signal(texte) is not None:
        return str(COMMUN.lire_vente_sur_signal(texte))
    if parametre == "horizon":
        h = COMMUN.lire_horizon_ou_aucune(texte)
        if h is COMMUN.HORIZON_AUCUNE:
            return COMMUN.MOT_DE_L_HORIZON_AUCUNE
        return None if h is None else float(h)
    v = pourcents_de(texte)
    # LA BORNE HAUTE EST CELLE DU RÉGLAGE (A-1150, 02-12-2026 ; défaut E1-D3) : aucune pour l'objectif, 100 % pour le stop.
    if v is None or not POURCENT_MINIMUM <= v <= COMMUN.pourcent_maximum_du_reglage(parametre):
        return None
    return v


def valeurs_de_la_liste(parametre, liste, valeur_fiche):
    """Rend les valeurs à essayer écrites telles quelles dans la colonne `liste` du voisinage, valeur de la fiche comprise.

    ① RÔLE — Permettre une grille IRRÉGULIÈRE (A-541, complément du 19-10-2026 à 21h46, « modification 1 ») : la
      grille du stop 1,5 · 2 · 2,5 · 3 · 3,5 · 4 · 4,5 · 5 · 6 · 7 · 8 · 10 · 12 · 15 % et « sans stop » change de pas,
      ce que `voisins` (un pas régulier) ne sait pas faire.
    ② CONTEXTE D'APPEL — `preparer`, pour chaque réglage de sortie dont la ligne du voisinage porte une `liste`.
    ③ ENTRÉE — `parametre` : « tp », « sl » ou « horizon » · `liste` : le texte de la colonne, valeurs séparées par
      des points-virgules, par exemple « 1.5;2;2.5;3;3.5;4;4.5;5;6;7;8;10;12;15;sans stop » · `valeur_fiche` : ce que
      `valeur_de_sortie` a lu dans la fiche (un nombre ou un mot).
    ④ CONDITIONS D'ENTRÉE — `valeur_fiche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des valeurs ÉCRITES (textes), sans doublon, nombres croissants d'abord, le mot
      (« sans stop », « aucune ») en dernier ; la valeur de la fiche toujours comprise.
      [rend: 1]
    ⑥ TRAITEMENT — ① couper aux points-virgules, ignorer les vides · ② lire chaque élément par `valeur_de_sortie`,
      refuser le premier illisible · ③ ajouter la valeur de la fiche si elle manque (comme `voisins` le fait) ·
      ④ trier : nombres croissants, puis le mot · ⑤ écrire les nombres par `ecrire_nombre`.
    ⑦ UNITÉ — Celle du réglage (pourcents ou séances).
    ⑧ POURQUOI — Proposition du Chat du 19-10-2026 à 21h46, feu vert de Jean-Luc (« 1 Ok, mais tu le fais en
      autoportant ») : « quand elle est remplie, PREPARER prend ces valeurs telles quelles, pour toute stratégie, au
      lieu de compter des pas autour de la fiche […] la valeur de la fiche est ajoutée si elle manque […] quand la
      colonne est vide, rien ne change ». L'ordre est fixé par le programme et non par l'écriture, pour que deux
      écritures d'une même liste donnent les mêmes numéros de version (DECLINER numérote dans l'ordre du tableau).
    ⑨ CE QUI CLOCHE — Les colonnes `pas`, `de_part_et_d_autre`, `minimum`, `maximum` de la ligne ne servent plus quand
      `liste` est remplie : rien ne le signale à qui les lirait. Une valeur de la fiche absente de la liste s'ajoute
      en silence (affichée dans le tableau, que Jean-Luc valide).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (élément illisible, liste vide).
      [sort: non]
    """
    lues = []
    for brut in liste.split(";"):
        if not brut.strip():
            continue
        x = valeur_de_sortie(parametre, brut)
        if x is None:
            raise ValueError("liste du voisinage de « %s » : élément illisible ou hors des bornes %r" % (parametre, brut.strip()))
        lues.append(x)
    if not lues:
        raise ValueError("liste du voisinage de « %s » vide" % parametre)
    lues.append(valeur_fiche)
    nombres = sorted({round(x, 4) for x in lues if not isinstance(x, str)})
    mots = sorted({x for x in lues if isinstance(x, str)})
    return [ecrire_nombre(x) for x in nombres] + mots


def ligne_quand_jouer(ident, essai, horodatage, fiche, regle):
    """Rend la ligne « quand jouer » du tableau, ou le manque qui l'empêche.

    ① RÔLE — Faire du réglage « quand jouer » une variable de la moulinette (A-1079, décision de Jean-Luc du
      27-11-2026 à 16h30 : « le réglage « quand jouer » est un réglage de la moulinette comme les autres, déclaré
      d'avance »).
    ② CONTEXTE D'APPEL — `preparer`, quand le voisinage porte une ligne « quand_jouer » ; les épreuves du lot W2e-FIX.
    ③ ENTRÉE — `ident`, `essai`, `horodatage` : ceux de `preparer` · `fiche` : la ligne du registre (case
      `quand_jouer`, absente = « toujours ») · `regle` : la ligne du voisinage (colonne `liste`, valeurs séparées par
      « ; », par exemple « toujours;AGITE »).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : une liste d'au plus une ligne, et une liste d'au plus un manque.
      [rend: 2]
    ⑥ TRAITEMENT — ① `liste` vide : un manque (aucun pas ne se compte entre des types de marché) · ② lire chaque
      valeur et celle de la fiche par `MODULE_QUAND_JOUER.lire_quand_jouer` ; illisible : un manque · ③ garder la
      première écriture de chaque ENSEMBLE de types (deux écritures du même ensemble sont une seule version) ·
      ④ ajouter la valeur de la fiche si elle manque, en tête · ⑤ une ligne JOUABLE, unité « — ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une valeur mal écrite ne doit jamais devenir « jamais joué » en silence ; chaque valeur ajoutée est
      un essai de plus (A-1079, limite ②) et se compte au nombre de versions affiché avant validation.
    ⑨ CE QUI CLOCHE — Quelles valeurs essayer n'est pas décidé : le voisinage livré ne porte que « toujours »
      (A-1079 dit « 4 types + « toujours », par exemple » ; question à Jean-Luc, note du lot W2e-FIX).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import MODULE_QUAND_JOUER as Q
    liste = (regle.get("liste") or "").strip()
    if not liste:
        return [], ["la ligne « quand_jouer » du voisinage n'a pas de liste : aucun pas ne se compte entre des types "
                    "de marché"]
    v_fiche = (fiche.get("quand_jouer") or "").strip() or Q.TOUJOURS
    vues, ecrites = set(), []
    for brut in [v_fiche] + [x.strip() for x in liste.split(";")]:
        if not brut:
            continue
        try:
            ens = Q.lire_quand_jouer(brut)
        except ValueError as e:
            return [], ["valeur « quand_jouer » illisible %r : %s" % (brut, e)]
        cle = Q.TOUJOURS if ens is None else tuple(sorted(ens))
        if cle not in vues:
            vues.add(cle)
            ecrites.append(Q.TOUJOURS if ens is None else brut.upper().replace(" ", ""))
    return [nouvelle_ligne(ident, essai, horodatage, "quand_jouer", ecrites[0], ";".join(ecrites), "—", "OUI",
                           regle.get("raison", ""))], []


def lire_valeur_du_signal(texte):
    """Lit UNE valeur d'un réglage du signal, écrite au tableau : rend sa clé de comparaison et la valeur, ou None.

    ① RÔLE — LA lecture d'une valeur de `signal.<nom>`, pour PREPARER et DECLINER (R-708).
    ② CONTEXTE D'APPEL — `lignes_du_signal` ; `normaliser` et `decliner` de DECLINER_LES_STRATEGIES.
    ③ ENTRÉE — `texte` : « 5 », « 2.5 », « etat », « "etat" », « ["AXA"] ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — None, seul, si le texte est illisible ; sinon DEUX valeurs : la clé de comparaison, puis la valeur lue.
      « 5 » et « 5.0 » ont la même clé.
      [rend: 1 ou 2]
    ⑥ TRAITEMENT — du JSON ; à défaut, un mot fait de lettres, de chiffres, « _ » ou « - », commençant par une lettre.
    ⑦ UNITÉ — Celle du réglage.
    ⑧ POURQUOI — `reglages_signal` est du JSON ; le mot sans guillemets évite à Jean-Luc de les écrire. « 5,5 » ou
      « 2.5% » ne sont ni l'un ni l'autre : None, jamais devinés.
    ⑨ CE QUI CLOCHE — Une liste JSON contenant un point-virgule serait coupée avant d'arriver ici, donc refusée. L'égalité
      des nombres ne vaut qu'au premier niveau (pas dans une liste).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    t = (texte or "").strip()
    try:
        v = json.loads(t)
    except ValueError:
        if not re.fullmatch(r"[^\W\d_][\w-]*", t):
            return None
        v = t
    if isinstance(v, float) and not math.isfinite(v):
        return None
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return ("nombre", float(v)), v
    return ("json", json.dumps(v, ensure_ascii=False, sort_keys=True)), v


def reglages_du_signal(fiche):
    """Rend tous les réglages du signal d'une fiche, avec leur valeur, et le signal lui-même.

    ① RÔLE — Dire quels réglages du signal peuvent varier : ceux de la fonction que la fiche nomme.
    ② CONTEXTE D'APPEL — `lignes_du_signal` et `main` ; `valeur_au_registre`, `verifier` et `decliner` de DECLINER.
    ③ ENTRÉE — `fiche` : la ligne du registre.
    ④ CONDITIONS D'ENTRÉE — Le module de signal est dans le dépôt dont ce programme est lancé.
    ⑤ SORTIE — DEUX valeurs : {nom : valeur} dans l'ordre de la fonction, la valeur de la fiche ou, si elle ne la nomme
      pas, celle par défaut ; le `SignalNomme` du juge. CONNORS-RSI2-SOUS5 → periode 2, seuil 5, tendance 200, achat
      « passage » (par défaut).
      [rend: 2]
    ⑥ TRAITEMENT — `signal_de_la_fiche` du juge (la seule lecture des colonnes du signal), puis la signature de la
      fonction, sans son premier argument (les cours) ni `marche`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La fonction fait foi : un nom mal tapé au voisinage est refusé au lieu d'être joué sans effet.
    ⑨ CE QUI CLOCHE — Un réglage écrit en dur dans un module (le CMF et le CCI de C5) n'est pas nommé : il ne peut toujours
      pas varier.
    ⑩ EFFET — Charge le juge et le module de signal.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (signal refusé par le juge).
      [sort: non]
    """
    import inspect
    import JUGE_DES_STRATEGIES as _J
    signal = _J.signal_de_la_fiche(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), fiche)
    noms = list(inspect.signature(signal.fonction).parameters.values())[1:]
    return {p.name: signal.reglages.get(p.name, p.default) for p in noms if p.name != "marche"}, signal


def lignes_du_signal(ident, essai, horodatage, fiche, voisinage):
    """Rend une ligne par réglage du signal : JOUABLE avec ses valeurs si le voisinage les liste, sinon NON.

    ① RÔLE — Faire des réglages du signal des variables de la moulinette (A-542 ; Jean-Luc, 25-12-2026 à 14h47 et 15h24).
    ② CONTEXTE D'APPEL — `preparer`, quand le voisinage porte au moins une ligne « signal.<nom> ».
    ③ ENTRÉE — `ident`, `essai`, `horodatage`, `fiche`, `voisinage` : ceux de `preparer`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : les lignes ; les manques.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire les réglages de la fiche (`reglages_du_signal`) · ② un nom du voisinage que la fonction n'a pas :
      un manque · ③ chaque réglage avec une liste : ses valeurs dans l'ordre écrit, celle de la fiche ajoutée en tête si
      elle manque ; une valeur illisible ou écrite deux fois : un manque · ④ les autres : une ligne NON qui montre la valeur gardée.
    ⑦ UNITÉ — Celle de chaque réglage, écrite au voisinage.
    ⑧ POURQUOI — Montrer aussi ce qui ne varie pas : Jean-Luc valide le tableau entier.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `reglages_du_signal`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        lus, _signal = reglages_du_signal(fiche)
    except ValueError as e:
        return [], [str(e)]
    voulus = [p[len(PREFIXE_DU_SIGNAL):] for p in voisinage if p.startswith(PREFIXE_DU_SIGNAL)]
    manques = ["le signal de la fiche n'a pas de réglage « %s » ; il a : %s" % (n, ", ".join(lus)) for n in voulus if n not in lus]
    lignes, ecrire = [], lambda v: json.dumps(v, ensure_ascii=False)
    for nom, valeur in lus.items():
        p = PREFIXE_DU_SIGNAL + nom
        liste = [x for x in ((voisinage.get(p) or {}).get("liste") or "").split(";") if x.strip()]
        if not liste:
            if p in voisinage:
                manques.append("la ligne « %s » du voisinage n'a pas de liste" % p)
            lignes.append(nouvelle_ligne(ident, essai, horodatage, p, ecrire(valeur), "", "", "NON",
                                         "NON VARIÉ : réglage du signal gardé à la valeur de la fiche"))
            continue
        lues = [lire_valeur_du_signal(x) for x in liste]
        sienne = lire_valeur_du_signal(ecrire(valeur))
        if sienne[0] not in [x[0] for x in lues if x]:
            lues.insert(0, sienne)
        if None in lues or len({c for c, _v in lues}) != len(lues):
            manques.append("liste du voisinage de « %s » : une valeur illisible ou écrite deux fois dans %r" % (p, voisinage[p]["liste"]))
            continue
        lignes.append(nouvelle_ligne(ident, essai, horodatage, p, ecrire(valeur), ";".join(ecrire(v) for _c, v in lues),
                                     voisinage[p].get("unite", ""), "OUI", voisinage[p].get("raison", "")))
    return lignes, manques


def univers_composition_du_jour(texte):
    """Dit si une case `univers` porte le mot « composition du jour », par la fonction du juge.

    ① RÔLE — Reconnaître le mot CONTRATS.UNIVERS_COMPOSITION_DU_JOUR pour la moulinette (⓪ et ①) sans le redéfinir.
    ② CONTEXTE D'APPEL — `preparer` (ce programme), une fois ; `normaliser` et `valeur_au_registre` de
      programmes/DECLINER_LES_STRATEGIES.py, pour la ligne « univers ».
    ③ ENTRÉE — `texte` : la case univers d'une fiche, ou une valeur à essayer de la ligne « univers ».
    ④ CONDITIONS D'ENTRÉE — programmes/JUGE_DES_STRATEGIES.py est dans le dossier de ce programme (sys.path posé en
      tête) ; `texte` est un texte.
    ⑤ SORTIE — DEUX valeurs : vrai si le mot est écrit seul, faux sinon ; le motif du refus quand le mot est mêlé à des
      codes, vide sinon. Exemple : « Composition du jour » → (True, "") ; « AC,AI » → (False, "") ;
      « COMPOSITION DU JOUR,UG » → (False, « univers « COMPOSITION DU JOUR,UG » : « COMPOSITION DU JOUR » s'écrit SEUL
      dans la case univers (A-780) »).
      [rend: 2]
    ⑥ TRAITEMENT — Appeler `est_la_composition_du_jour` du juge ; son ValueError devient le motif.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 (deux écritures d'une même chose divergent toujours) : le juge reconnaît le mot à un seul
      endroit ; la moulinette l'appelle. Avant le 02-12-2026 (lot UNIVERS2), ⓪ refusait le mot (« pas une liste de
      codes du référentiel ») et bloquait le passage M1 d'IND-001-RETEST (A-780, A-1167).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Importe programmes/JUGE_DES_STRATEGIES.py au premier appel (sans effet ensuite).
    ⑪ TERMINAISON — Rend la main ; lève AttributeError si `texte` n'est pas un texte. Aucun de mes appels ne peut ne
      pas revenir.
      [sort: non]
    """
    import JUGE_DES_STRATEGIES as _J   # le juge, dans le dossier de ce programme
    try:
        return _J.est_la_composition_du_jour(texte), ""
    except ValueError as e:
        return False, str(e)


def lignes_du_voisinage_sans_effet(fiche, voisinage):
    """Rend un refus par ligne du voisinage que `preparer` ne lirait pas.

    ① RÔLE — Qu'aucune ligne du voisinage ne soit ignorée en silence : on croirait avoir essayé ses valeurs.
    ② CONTEXTE D'APPEL — `preparer`, en tête.
    ③ ENTRÉE — `fiche`, `voisinage` : ceux de `preparer`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des refus, vide si toute ligne est lue. « signal_seuil », « Signal.seuil », « univers » →
      un refus chacun ; « vente_sur_signal » → un refus si la fiche ne vend pas sur signal.
      [rend: 1]
    ⑥ TRAITEMENT — ① un nom est connu s'il est un réglage de sortie, « quand_jouer », la ligne des ventes, ou s'il commence par
      « signal. » (`lignes_du_signal` vérifie alors la suite) · ② la ligne des ventes demande une fiche vendue sur signal.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur du 26-12-2026, D1. Les noms viennent des constantes que `preparer` lit lui-même (R-708) : un réglage de
      sortie ajouté à REGLAGES_DE_SORTIE est connu ici sans rien changer.
    ⑨ CE QUI CLOCHE — ① La ligne « tp » reste admise pour une fiche vendue sur signal, où elle ne sert pas : la grille commune la
      porte toujours. ② Deux lignes de même nom : `main` en a déjà perdu une avant cet appel, sans le dire.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    connus = [p for p, _unite in REGLAGES_DE_SORTIE] + [QUAND_JOUER_AU_VOISINAGE, VENTES_AU_VOISINAGE]
    if COMMUN.lire_achat_a_prix_fixe(fiche.get("entree")) is not None:   # pour tout autre achat, la ligne serait ignorée (A-1666)
        connus.append(ACHAT_AU_VOISINAGE)
    refus = ["la ligne « %s » du voisinage n'est pas un réglage connu : elle serait ignorée. Connus : %s, %s<nom>" % (
        p, ", ".join(connus), PREFIXE_DU_SIGNAL) for p in voisinage if p not in connus and not str(p).startswith(PREFIXE_DU_SIGNAL)]
    if VENTES_AU_VOISINAGE in voisinage and COMMUN.lire_vente_sur_signal(fiche.get("tp")) is None:
        refus.append("la ligne « %s » du voisinage ne sert qu'à une fiche vendue sur signal ; celle-ci porte tp %r : elle serait "
                     "ignorée" % (VENTES_AU_VOISINAGE, fiche.get("tp")))
    return refus


def ligne_de_l_achat_a_prix_fixe(ident, essai, horodatage, achat, regle):
    """Fabrique la ligne « entree » d'une fiche qui achète à prix fixé : jouable, avec les prix à essayer.

    ① RÔLE — Faire du pourcentage un réglage de la moulinette (Jean-Luc, 27-12-2026 à 19h48, A-1666).
    ② CONTEXTE D'APPEL — `preparer`, une fois, pour une telle fiche.
    ③ ENTRÉE — `ident`, `essai`, `horodatage` : comme `nouvelle_ligne` · `achat` : l'achat de la fiche · `regle` : la ligne « entree » du
      voisinage, ou None ; sa case « liste » contient par exemple « prix fixé 3 % sous la clôture;prix fixé 7 % sous la clôture ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste d'une ligne (vide si refus), la liste des manques.
      [rend: 2]
    ⑥ TRAITEMENT — sans liste : la valeur de la fiche, seule ; sinon les siennes, celle de la fiche ajoutée si elle manque, du plus petit
      pourcentage au plus grand ; une valeur illisible, dont « Open J+1 », est un manque.
    ⑦ UNITÉ — pourcents sous la clôture.
    ⑧ POURQUOI — Mêmes gestes que `valeurs_de_la_liste`, pour un mot qui porte un nombre.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ecrites = [x.strip() for x in ((regle or {}).get("liste") or "").split(";") if x.strip()]
    lues = [COMMUN.lire_achat_a_prix_fixe(x) for x in ecrites]
    if None in lues:
        return [], ["liste du voisinage pour « entree » : valeur illisible %r ; attendu « prix fixé N %% sous la clôture »" % (
            ecrites[lues.index(None)],)]
    if len(set(lues)) != len(lues):
        return [], ["liste du voisinage pour « entree » : une valeur apparaît deux fois"]
    valeurs = sorted(set(lues) | {achat}, key=lambda a: a.pourcent)
    return [nouvelle_ligne(ident, essai, horodatage, "entree", str(achat), ";".join(map(str, valeurs)), "achat", "OUI",
                           (regle or {}).get("raison") or "le prix fixé de la fiche, seul : l'ordre ne vaut que la séance qui suit le "
                           "signal (A-1666, décision de Jean-Luc du 27-12-2026)")], []


def preparer(fiche, voisinage, essai, horodatage, codes_connus):
    """Fabrique les lignes du tableau des réglages à essayer.

    ① RÔLE — Le cœur du programme : une ligne par réglage, avec ses valeurs à
      essayer, la raison, et une case de validation vide.
    ② CONTEXTE D'APPEL — `main`, une fois. Les épreuves l'appellent aussi.
    ③ ENTRÉE — `fiche` : la ligne du registre · `voisinage` : dictionnaire
      parametre → règle · `essai` : « E01 »… · `horodatage` : texte de l'heure ·
      `codes_connus` : l'ensemble des mnémoniques du référentiel.
    ④ CONDITIONS D'ENTRÉE — Celles du programme (④ de l'en-tête).
    ⑤ SORTIE — DEUX valeurs : la liste des lignes, et la liste des manques. Si les
      manques ne sont pas vides, les lignes ne doivent pas être écrites.
      [rend: 2]
    ⑥ TRAITEMENT — d'abord, une ligne du voisinage qui ne serait pas lue est un manque (`lignes_du_voisinage_sans_effet`,
      26-12-2026) ; puis ⓪ si la ligne du voisinage porte une `liste` : prendre ses valeurs telles quelles
      (`valeurs_de_la_liste`, mots « sans stop » et « aucune » compris, depuis le 11-11-2026) ; une vente sur signal à la
      place de l'objectif : elle seule, ou la liste de la ligne « vente_sur_signal » (A-645, 25-12-2026) ; « sans objectif » : lui seul, et « aucune » retirée de la durée si
      la fiche est aussi « sans stop » (A-1666) ; sinon :
      ① objectif et stop : lire en pourcents, entourer de voisins ·
      ② durée : lire par `COMMUN.lire_horizon_ou_aucune`, entourer de voisins entiers ; une fiche « sans stop » ou
      « aucune » sans liste est refusée (aucun voisin ne se compte autour d'un mot) ·
      ③ univers : refuser un code inconnu ou répété ; proposer l'univers entier,
      puis chaque valeur seule s'il y en a plusieurs ; le mot « composition du jour »
      (`univers_composition_du_jour`, depuis le 02-12-2026) : proposé seul, mêlé à
      des codes : refusé · ④ réglages du signal : si le
      voisinage porte une ligne « signal.<nom> », `lignes_du_signal` (25-12-2026, A-542) ; sinon, comme avant, une
      ligne NON jouable chacun pour le CMF et le CCI · ⑤ moment d'achat et filtres : une ligne NON
      jouable chacun, avec la valeur écrite dans la fiche ; un achat à prix fixé : une ligne JOUABLE, et les stops de la liste
      retirés, qu'il interdit (A-1666).
    ⑦ UNITÉ — Voir l'en-tête.
    ⑧ POURQUOI — Séparer le calcul de l'écriture permet de l'éprouver sans fichier.
    ⑨ CE QUI CLOCHE — Sans ligne « signal.<nom> » au voisinage, le tableau dit encore « jouer ne sait pas faire varier le
      signal » : c'est faux depuis le 25-12-2026, mais gardé mot pour mot, pour qu'un ancien tableau se refasse à
      l'octet ; `main` affiche alors les réglages qui pourraient varier. Le moment
      d'achat et les filtres sont recopiés tels quels, en texte libre, tant que
      le contrat des fichiers ne leur donne pas de forme (A-546 ⑤ ⑥).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur une règle de voisinage invalide.
      [sort: non]
    """
    ident = fiche.get("id", "")
    lignes, manques = [], lignes_du_voisinage_sans_effet(fiche, voisinage)
    achat = COMMUN.lire_achat_a_prix_fixe(fiche.get("entree"))   # A-1666, 27-12-2026
    for p, unite in REGLAGES_DE_SORTIE:
        # UNE SEULE LECTURE DE LA VALEUR DE LA FICHE, MOTS COMPRIS (« sans stop », « aucune » : A-541, A-645, mission
        # VENTE du 11-11-2026) : `valeur_de_sortie`. Avant, l'horizon passait par `lire_horizon`, qui refuse « aucune ».
        v = valeur_de_sortie(p, fiche.get(p))
        if v is None:
            manques.append("la fiche ne porte pas de valeur lisible pour « %s » : %r" % (p, fiche.get(p)))
            continue
        if p == "tp" and isinstance(v, str):
            # UNE VENTE SUR SIGNAL N'A PAS D'OBJECTIF (A-645, 25-12-2026) : la grille des objectifs ne la concerne pas, la
            # seule valeur proposée est celle de la fiche, SAUF si le voisinage liste d'autres ventes (temps 2, A-1656).
            if COMMUN.est_le_mot_de_l_objectif_aucun(v):   # A-1666 : proposé seul, comme une vente sur signal
                lignes.append(nouvelle_ligne(ident, essai, horodatage, p, v, v, "vente", "OUI",
                                             "pas d'objectif de gain, seul : la règle vend au bout de sa durée, ou au stop s'il y en "
                                             "a un (A-1666, décision de Jean-Luc du 27-12-2026)"))
                continue
            if VENTES_AU_VOISINAGE in voisinage:
                try:
                    ventes = valeurs_de_la_liste(p, voisinage[VENTES_AU_VOISINAGE].get("liste") or "", v)
                except ValueError as e:
                    manques.append(str(e))
                    continue
                lignes.append(nouvelle_ligne(ident, essai, horodatage, p, v, ";".join(ventes), "vente", "OUI",
                                             voisinage[VENTES_AU_VOISINAGE].get("raison", "")))
                continue
            lignes.append(nouvelle_ligne(ident, essai, horodatage, p, v, v, "vente", "OUI",
                                         "la vente de la fiche, seule : elle remplace l'objectif de gain, dont la grille "
                                         "commune ne s'applique pas (A-645 ; à valider par Jean-Luc)"))
            continue
        if p not in voisinage:
            manques.append("le fichier de voisinage n'a pas de ligne pour « %s »" % p)
            continue
        # LA LISTE ÉCRITE TELLE QUELLE (A-541, modification 1 du 19-10-2026) : quand elle est remplie, elle remplace
        # le pas régulier ; vide ou absente (fichiers d'avant le 11-11-2026), rien ne change.
        liste = (voisinage[p].get("liste") or "").strip()
        if liste:
            try:
                ecrites = valeurs_de_la_liste(p, liste, v)
            except ValueError as e:
                manques.append(str(e))
                continue
            raison = voisinage[p].get("raison", "")
            if p == "horizon" and COMMUN.MOT_DE_L_HORIZON_AUCUNE in ecrites and COMMUN.seule_la_duree_vend(lignes):
                # LA DURÉE EST LA SEULE FAÇON DE VENDRE (A-1666, l'exception de Jean-Luc à A-1225) : « aucune » n'est pas proposée
                ecrites = [x for x in ecrites if x != COMMUN.MOT_DE_L_HORIZON_AUCUNE]
                raison += " ; « aucune » retirée : cette règle ne vend que par sa durée (A-1666)"
            if p == "sl" and achat is not None and len(ecrites) > 1 and v == COMMUN.MOT_DU_STOP_AUCUN:
                # UN ACHAT À PRIX FIXÉ INTERDIT LE STOP (A-1666) : l'enchaîneur propose toujours la grille commune, qui en porte
                ecrites = [v]
                raison += " ; les stops retirés : l'achat se fait pendant la séance, le jour d'achat serait ambigu (A-1666)"
            lignes.append(nouvelle_ligne(ident, essai, horodatage, p, v if isinstance(v, str) else ecrire_nombre(v),
                                         ";".join(ecrites), unite, "OUI", raison))
            continue
        if isinstance(v, str):
            manques.append("la fiche porte « %s » pour « %s » et la ligne du voisinage n'a pas de liste : aucun voisin ne "
                           "se compte autour d'un mot" % (v, p))
            continue
        if p == "horizon" and not pas_entier(voisinage[p].get("pas")):
            manques.append("le pas de voisinage de l'horizon doit être un nombre entier de séances : %r" % voisinage[p].get("pas"))
            continue
        vals = voisins(v, voisinage[p])
        if p == "horizon":
            vals = [x for x in vals if x >= 1]
        else:
            vals = [x for x in vals if POURCENT_MINIMUM <= x <= COMMUN.pourcent_maximum_du_reglage(p)]
        lignes.append(nouvelle_ligne(ident, essai, horodatage, p, ecrire_nombre(v),
                                     ";".join(ecrire_nombre(x) for x in vals),
                                     unite, "OUI", voisinage[p].get("raison", "")))
    # LE RÉGLAGE « QUAND JOUER » (A-1079 ; lot W2e-FIX du 27-11-2026) : une ligne JOUABLE seulement si le voisinage
    # porte une ligne « quand_jouer » ; ses valeurs viennent de sa `liste`, telles qu'écrites, lues par le lecteur du
    # juge (MODULE_QUAND_JOUER, R-708) ; la valeur de la fiche (« toujours » si la fiche n'en dit rien) est toujours
    # comprise. Sans ligne au voisinage : rien ne change (aucune ligne, aucune colonne).
    if QUAND_JOUER_AU_VOISINAGE in voisinage:
        lignes_qj, manque_qj = ligne_quand_jouer(ident, essai, horodatage, fiche, voisinage[QUAND_JOUER_AU_VOISINAGE])
        lignes.extend(lignes_qj)
        manques.extend(manque_qj)
    brut = fiche.get("univers") or ""
    codes = [m.strip().upper() for m in brut.split(",") if m.strip()]
    inconnus = [c for c in codes if c not in codes_connus]   # codes_connus exclut les valeurs hors univers
    compo, motif_compo = univers_composition_du_jour(brut)
    if motif_compo:
        manques.append(motif_compo)
    elif compo:
        # LA COMPOSITION DU JOUR (A-780 ; lot UNIVERS2, 02-12-2026, choix D-U4 délégué, A-1160) : UNE seule valeur à
        # essayer, le mot ; aucune déclinaison par valeur — une valeur seule ne serait plus la composition de l'indice.
        lignes.append(nouvelle_ligne(ident, essai, horodatage, "univers", CONTRAT.UNIVERS_COMPOSITION_DU_JOUR,
                                     CONTRAT.UNIVERS_COMPOSITION_DU_JOUR, "composition", "OUI",
                                     "la composition réelle du CAC 40 de chaque séance (A-780), seule : une valeur prise "
                                     "seule ne serait plus la composition (choix D-U4, délégué, A-1160)"))
    elif not codes or inconnus:
        manques.append("l'univers de la fiche n'est pas une liste de codes du référentiel : %r" % brut)
    elif len(codes) != len(set(codes)):
        manques.append("l'univers de la fiche répète un code : %r" % brut)
    else:
        ensembles = [",".join(codes)] + (codes if len(codes) > 1 else [])
        lignes.append(nouvelle_ligne(ident, essai, horodatage, "univers", ",".join(codes), ";".join(ensembles),
                                     "mnemoniques", "OUI",
                                     "l'univers entier de la fiche, puis chacune de ses valeurs seule ; "
                                     "secteurs et groupes d'A-540 à ajouter quand ils existeront en fichier"))
    varie = any(p.startswith(PREFIXE_DU_SIGNAL) for p in voisinage)   # les réglages du signal (A-542, 25-12-2026)
    if varie:
        lignes_s, manques_s = lignes_du_signal(ident, essai, horodatage, fiche, voisinage)
        lignes.extend(lignes_s)
        manques.extend(manques_s)
    for p, libelle in () if varie else REGLAGES_DU_SIGNAL:
        lignes.append(nouvelle_ligne(ident, essai, horodatage, p, "", "", "", "NON",
                                     "NON JOUABLE aujourd'hui : %s — jouer ne sait pas faire varier le signal (A-542)" % libelle))
    for p, libelle in REGLAGES_D_ACHAT:
        if p == "entree" and achat is not None:   # un achat à prix fixé : jouable, son pourcentage peut varier (A-1666)
            lignes_a, manques_a = ligne_de_l_achat_a_prix_fixe(ident, essai, horodatage, achat, voisinage.get(ACHAT_AU_VOISINAGE))
            lignes.extend(lignes_a)
            manques.extend(manques_a)
            continue
        lignes.append(nouvelle_ligne(ident, essai, horodatage, p, (fiche.get(p) or "").strip(), "", "", "NON",
                                     "NON JOUABLE aujourd'hui : %s — le juge ne lit pas cette colonne de la fiche ;"
                                     " toutes les versions gardent celle de la fiche (A-546 ⑤ ⑥)" % libelle))
    # LA GRILLE COMMUNE GARDE TOUJOURS SES TROIS MOTS (lot M, A-1225) : une propriété du tableau fabriqué
    manques.extend(mots_toujours_presents(lignes))
    sans_vente = COMMUN.combinaison_sans_vente(lignes)   # une combinaison qui ne vendrait jamais (A-1666)
    if sans_vente:
        manques.append("la grille croise une version " + sans_vente)
    if COMMUN.prix_fixe_avec_seuil(lignes):   # objectif ou stop avec un achat à prix fixé (A-1666)
        manques.append(COMMUN.prix_fixe_avec_seuil(lignes))
    return lignes, manques


# LES TROIS VALEURS QUE LA GRILLE D'UNE STRATÉGIE PORTE TOUJOURS (A-1225, décision de Jean-Luc du 03-12-2026 à 15h06 :
# la grille commune, la fiche « peut ajouter des valeurs, jamais en retirer » ; « tous les jours », « sans stop » et
# « aucune durée » garantis). Les MOTS viennent de COMMUN et de MODULE_QUAND_JOUER (R-708), jamais recopiés ici.
def mots_toujours_presents(lignes):
    """Dit si le tableau fabriqué perd l'un des trois mots que la grille commune porte toujours.

    ① RÔLE — A-1225 (lot M) : « toujours » (quand jouer), « sans stop » (stop) et « aucune » (durée) sont TOUJOURS
      parmi les valeurs à essayer d'une stratégie.
    ② CONTEXTE D'APPEL — `preparer`, une fois, à la fin ; l'épreuve tests/EPREUVES_DU_LOT_M_Jeu_03-12-2026.py (M5).
    ③ ENTRÉE — `lignes` : les lignes fabriquées par `preparer` (`parametre`, `valeurs_a_essayer`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des manques (vide si les trois mots sont là).
      [rend: 1]
    ⑥ TRAITEMENT — Pour « sl », « horizon », « quand_jouer » : la ligne existe et une de ses valeurs se lit comme le mot
      (`COMMUN.est_le_mot_du_stop_aucun`, `COMMUN.lire_horizon_ou_aucune`, `MODULE_QUAND_JOUER.lire_quand_jouer` qui
      rend None pour « toujours »). EXCEPTION, « horizon » seulement : une règle qui n'a pas d'autre façon de vendre que sa
      durée (`COMMUN.seule_la_duree_vend`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La source des valeurs est donnees/combinatoires/VOISINAGE.csv, une seule pour toutes les stratégies
      (A-541 : « toutes les stratégies reçoivent la même grille », Jean-Luc, « Du coup tu l'appliques à tous, pourquoi
      pas ») ; un voisinage réécrit sans l'un des mots, ou une ligne sans liste (pas régulier), le perdrait en silence.
      UNE PROPRIÉTÉ, PAS UNE LISTE DE STRATÉGIES : elle vaut pour toute fiche.
      L'EXCEPTION : décision de Jean-Luc du 27-12-2026 à 19h00 (« 1 », A-1666), pour la règle C-102 du livre de Connors, qui vend
      au bout de cinq jours et n'a ni objectif ni stop : « elle fait exception à A-1225 […] : sans objectif, sans limite et sans
      durée, on ne vendrait jamais ». Toute autre règle garde l'obligation.
    ⑨ CE QUI CLOCHE — La ligne « quand_jouer » de VOISINAGE.csv ne porte que « toujours » (03-12-2026) ; le tableau
      d'IND-001-RETEST (E01) porte en plus les quatre types : ces quatre valeurs ne viennent pas du voisinage.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import MODULE_QUAND_JOUER

    def toujours(v):
        """Dit si `v` est le mot « toujours ».
        ① RÔLE — lire.
        ② CONTEXTE D'APPEL — `mots_toujours_presents`.
        ③ ENTRÉE — `v` : un texte.
        ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur : booléen.
        [rend: 1]
        ⑥ TRAITEMENT —
        `lire_quand_jouer` (None = toujours) ; illisible : faux.
        ⑦ UNITÉ — —.
        ⑧ POURQUOI — R-708.
        ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        try:
            return MODULE_QUAND_JOUER.lire_quand_jouer(v) is None
        except ValueError:
            return False

    lecteurs = {
        "sl": (COMMUN.MOT_DU_STOP_AUCUN, COMMUN.est_le_mot_du_stop_aucun),
        "horizon": (COMMUN.MOT_DE_L_HORIZON_AUCUNE, lambda v: COMMUN.lire_horizon_ou_aucune(v) is COMMUN.HORIZON_AUCUNE),
        "quand_jouer": (MODULE_QUAND_JOUER.TOUJOURS, toujours),
    }
    par = {l.get("parametre"): l for l in lignes}
    manques = []
    if COMMUN.seule_la_duree_vend(lignes):   # l'exception d'A-1666 : « aucune » n'y vendrait jamais
        del lecteurs["horizon"]
    for p, (mot, est) in lecteurs.items():
        valeurs = [v.strip() for v in ((par.get(p) or {}).get("valeurs_a_essayer") or "").split(";") if v.strip()]
        if not any(est(v) for v in valeurs):
            manques.append("la grille de « %s » ne porte pas « %s » : la grille commune le porte TOUJOURS (A-1225) — "
                           "ligne absente du voisinage, ou sans liste" % (p, mot))
    return manques


def valeurs_communes_absentes(lignes, fiche, voisinage):
    """Dit, réglage par réglage, quelles valeurs de la liste commune manquent à un tableau.

    ① RÔLE — Le premier verrou d'A-1696 : aucun tableau raccourci ne passe (A-1225 : une fiche ajoute des valeurs, n'en retire aucune).
    ② CONTEXTE D'APPEL — `main`, avant d'écrire ; ENCHAINER_LA_MOULINETTE.liste_commune_incomplete, avant de décliner et avant de jouer.
    ③ ENTRÉE — `lignes` : celles du tableau contrôlé · `fiche` : la ligne du registre · `voisinage` : la LISTE COMMUNE, {parametre : règle},
      celle de donnees/combinatoires/VOISINAGE.csv.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des motifs, vide si rien ne manque. Exemple réel, le tableau du 30-12-2026 à 14h20 pour C-104 :
      « sl » 13 valeurs, « horizon » 4, « quand_jouer » 2.
      [rend: 1]
    ⑥ TRAITEMENT — ① L'ESSAI DU RÉGLAGE DU LIVRE SEUL passe : essai E01, et chaque ligne jouable n'a qu'une valeur, celle de la fiche ·
      ② le tableau ATTENDU est celui que `preparer` fabrique pour cette fiche avec la liste commune ; un manque : un motif · ③ pour chaque
      réglage de la liste commune, chaque valeur attendue doit se trouver dans le tableau, comparée par `normaliser` de DECLINER.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le 30-12-2026, un tableau de 180 réglages au lieu de la liste commune a passé tous les contrôles : ils ne lisaient que
      trois mots (`mots_toujours_presents`). Jean-Luc, 19h44 : « Tu t'es éloigné du circuit ». LES EXCEPTIONS NE SONT PAS RECOPIÉES ICI :
      règle qui ne vend que par sa durée et achat à prix fixé (A-1666), vente sur signal ou « sans objectif » à la place de l'objectif
      (A-645, A-1666) ; `preparer` les applique, le tableau attendu les porte donc déjà (R-708). ① : le temps 1 d'A-1656 (Jean-Luc,
      25-12-2026 à 14h47), « la règle du livre à la lettre, un seul réglage ».
    ⑨ CE QUI CLOCHE — ① L'essai E01 n'est pas confronté au livre : seulement à la fiche. ② L'univers n'est pas dans la liste commune :
      non contrôlé ici. ③ Un tableau qui remplace les ventes de la fiche par d'autres n'est pas jugé ici.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import DECLINER_LES_STRATEGIES as DECLINER   # importé au besoin : DECLINER importe ce programme

    def cles(l):
        """Rend {clé de comparaison : valeur écrite} des valeurs à essayer d'une ligne.

        ① RÔLE — Comparer deux listes de valeurs quelle que soit leur écriture (« 5 » et « 5.0 »).
        ② CONTEXTE D'APPEL — `valeurs_communes_absentes`, pour le tableau reçu et pour la liste commune.
        ③ ENTRÉE — `l` : une ligne de tableau, colonnes `parametre` et `valeurs_a_essayer`.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le dictionnaire ; vide si la ligne n'a pas de valeur.
          [rend: 1]
        ⑥ TRAITEMENT — couper sur « ; », normaliser par DECLINER (R-708), garder les lisibles.
        ⑦ UNITÉ — Celle du paramètre.
        ⑧ POURQUOI — Une seule définition de l'égalité de deux réglages.
        ⑨ CE QUI CLOCHE — Une valeur illisible est laissée de côté sans être dite : `verifier` de DECLINER la refuse.
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        lues = [(DECLINER.normaliser(l["parametre"], v), v.strip()) for v in (l.get("valeurs_a_essayer") or "").split(";") if v.strip()]
        return {x[0]: v for x, v in lues if x is not None}

    jouables = [l for l in lignes if l.get("jouable") == "OUI"]
    if jouables and {l.get("essai") for l in lignes} == {"E01"} and all(
            len(cles(l)) == 1 and (DECLINER.normaliser(l["parametre"], l.get("valeur_fiche")) or (None,))[0] in cles(l) for l in jouables):
        return []
    attendu, manques = preparer(dict(fiche, univers=CONTRAT.UNIVERS_COMPOSITION_DU_JOUR), voisinage, "E01", "", set())
    if manques:
        return ["la liste commune ne se calcule pas pour cette fiche : " + m for m in manques]
    du_tableau = {l.get("parametre"): l for l in lignes}
    motifs = []
    for l in attendu:
        p = l["parametre"]
        if p in voisinage:
            absentes = [v for c, v in cles(l).items() if c not in cles(du_tableau.get(p) or {"parametre": p})]
            if absentes:
                motifs.append("« %s » : %d valeur(s) de la liste commune manquent : %s — une fiche peut en ajouter, jamais en retirer "
                              "(A-1225, A-1696)" % (p, len(absentes), " ; ".join(absentes)))
    return motifs


def nombre_de_versions(lignes):
    """Compte les versions que DECLINER_LES_STRATEGIES fabriquera à partir de ces lignes.

    ① RÔLE — Annoncer à Jean-Luc, avant validation, la taille de ce qu'il valide.
    ② CONTEXTE D'APPEL — `main`, une fois ; les épreuves l'appellent aussi.
    ③ ENTRÉE — `lignes` : les lignes du tableau.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : le produit du nombre de valeurs des lignes jouables.
      [rend: 1]
    ⑥ TRAITEMENT — multiplier, ligne jouable par ligne jouable.
    ⑦ UNITÉ — Un compte de versions.
    ⑧ POURQUOI — Plus on essaie de versions, plus l'une gagne par chance : le
      nombre doit être vu avant de valider.
    ⑨ CE QUI CLOCHE — rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    total = 1
    for l in lignes:
        if l["jouable"] == "OUI":
            total *= len(l["valeurs_a_essayer"].split(";"))
    return total


def main(argv):
    """Enchaîne lecture, proposition, écriture et relecture.

    ① RÔLE — Le point d'entrée du programme.
    ② CONTEXTE D'APPEL — Le lancement en ligne de commande ; les épreuves l'appellent aussi.
    ③ ENTRÉE — `argv` : les cinq arguments, sans le nom du programme.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête.
    ⑤ SORTIE — UNE valeur : le code de sortie 0, 1 ou 2 (2 : arguments absents, ou contrat de stratégie impossible
      à contrôler, R-734).
      [rend: 1]
    ⑥ TRAITEMENT — ① vérifier les arguments et leur forme · ② lire la fiche,
      sa DERNIÈRE ligne par `fiches_des_lignes` du contrat (n°83, depuis le
      05-11-2026 ; avant, une fiche double était refusée), refuser si absente ·
      ③ lire le référentiel, refuser s'il n'y en a
      pas exactement un · ④ lire le voisinage · ④bis (depuis le 19-11-2026, A-923) contrôler la fiche contre le
      CONTRAT DE STRATÉGIE (`CONTRATS_DES_FICHIERS.manques_du_contrat`, racine = le dépôt de ce programme), afficher
      ses avis (`avis_du_contrat`), sortir en 2 si le contrôle est impossible · ⑤ préparer · ⑥ refuser au moindre
      manque, ceux du contrat en tête, chaque case nommée · ⑦ écrire en mode exclusif · ⑧ relire et comparer · ⑨ afficher.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La relecture prouve que le fichier écrit dit ce qui a été calculé.
    ⑨ CE QUI CLOCHE — ① (19-11-2026) Le contrat lit le référentiel de la RACINE du programme, la règle de ce programme
      celui qui est À CÔTÉ DU REGISTRE : deux fichiers différents si le registre est hors du dépôt (épreuves de la
      déclinaison) ; dans la chaîne, c'est le même. ② Le contrat charge (exécute) le module de signal déclaré par la
      fiche : ce programme ne le faisait pas avant le 19-11-2026.
    ⑩ EFFET — Écrit un fichier nouveau ; l'efface si sa relecture échoue ; charge le module de signal de la fiche ;
      sur un refus, ajoute une ligne par motif à rapports/FICHES_MISES_A_PART.csv sous la racine (A-1148, 02-12-2026).
    ⑪ TERMINAISON — Rend la main avec un code ; c'est le bloc final qui sort.
      [sort: non]
    """
    if len(argv) != 5:
        print(__doc__)
        return 2
    registre, ident, f_vois, essai, dossier = argv
    if not FORME_ESSAI.match(essai):
        print("REFUS : le numéro d'essai doit avoir la forme E01 à E99 — reçu %r" % essai)
        return 1
    if not FORME_ID.match(ident):
        print("REFUS : identifiant de fiche de forme inattendue : %r" % ident)
        return 1
    refs = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(registre)), "REFERENTIEL_VALEURS*.csv")))
    if len(refs) != 1:
        print("REFUS : il faut exactement un référentiel des valeurs à côté du registre — trouvé %d" % len(refs))
        return 1
    try:
        # LA DERNIÈRE LIGNE DE L'IDENTIFIANT FAIT FOI (décision de Jean-Luc n°83 du 01-11-2026 à 12h33, « Les
        # précédentes restent comme historique ») : la règle vit au contrat. Avant le 05-11-2026, une fiche écrite deux
        # fois était refusée ici.
        fiche = CONTRAT.fiches_des_lignes(lire_tableau(registre)).get(ident)
        regles = lire_tableau(f_vois)
        codes_connus = {(l.get("mnemonique") or "").strip().upper() for l in lire_tableau(refs[0])
                        if not (l.get("hors_univers") or "").strip()} - {""}
    except OSError as e:
        print("REFUS : %s" % e)
        return 1
    if fiche is None:
        print("REFUS : la fiche %s est absente du registre" % ident)
        return 1
    # LE CONTRAT DE STRATÉGIE, À L'ENTRÉE DE LA CHAÎNE (A-923 ; A-925, décision de Jean-Luc du 19-11-2026 à 19h23) :
    # chaque case refusée est nommée ; les avis (ce que Jean-Luc n'a pas tranché) s'affichent et n'arrêtent rien. La
    # racine est celle du dépôt dont ce programme est lancé (son dossier parent) : c'est là que vivent le module de
    # signal nommé par la fiche, le référentiel que le juge lit et la liste des valeurs taxées.
    racine = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try:
        refus_du_contrat = CONTRAT.manques_du_contrat(fiche, racine)
        avis_du_contrat = CONTRAT.avis_du_contrat(fiche)
    except CONTRAT.ContratImpossible as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) — rien n'est écrit : le contrat de stratégie n'a pas pu être contrôlé : %s" % e)
        return 2
    for a in avis_du_contrat:
        print("AVIS (n'arrête rien) : " + a)
    voisinage = {r["parametre"]: r for r in regles}
    heure = datetime.now(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%d %Hh%M Paris")
    try:
        lignes, manques = preparer(fiche, voisinage, essai, heure, codes_connus)
    except ValueError as e:
        print("REFUS : %s" % e)
        return 1
    # LA LISTE COMMUNE ENTIÈRE (A-1696) : celle qui est rangée à côté du registre, quel que soit le voisinage donné
    f_commune = os.path.join(os.path.dirname(os.path.abspath(registre)), "combinatoires", "VOISINAGE.csv")
    if not manques and os.path.isfile(f_commune):
        manques = valeurs_communes_absentes(lignes, fiche, {r["parametre"]: r for r in lire_tableau(f_commune)})
    elif not manques:
        print("AVIS (n'arrête rien) : pas de liste commune à côté du registre (%s) : ce tableau n'y est pas confronté ici ; "
              "l'enchaîneur le fera avant de décliner et de jouer" % f_commune)
    manques = ["contrat de stratégie (A-923) — " + r for r in refus_du_contrat] + manques
    if manques:
        print("REFUS — rien n'est écrit, hors la mise à part (%s) :" % CONTRAT.FICHES_MISES_A_PART)
        for m in manques:
            print("  · " + m)
        # LA FICHE REFUSÉE EST MISE À PART, NOMMÉE, AVEC SON CRITÈRE (A-1148, 02-12-2026) : une ligne par motif au fichier
        # unique des mises à part, sous la racine du dépôt où ce programme tourne ; la chaîne des autres fiches continue.
        CONTRAT.mettre_a_part_les_refus(racine, ident, manques, "PREPARER ⓪")
        return 1
    sortie = os.path.join(dossier, "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (ident, essai))
    os.makedirs(dossier, exist_ok=True)
    try:
        with open(sortie, "x", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLONNES)
            w.writeheader()
            w.writerows(lignes)
    except FileExistsError:
        print("REFUS : %s existe déjà — un numéro d'essai ne sert qu'une fois" % sortie)
        return 1
    if lire_tableau(sortie) != lignes:
        os.remove(sortie)
        print("ÉCHEC : le fichier relu ne disait pas ce qui a été calculé — il est effacé : %s" % sortie)
        return 1
    print("ÉCRIT : %s" % sortie)
    for l in lignes:
        print("  %-9s fiche=%-28s essayer=%s" % (l["parametre"], " ".join(l["valeur_fiche"].split())[:28],
                                                  l["valeurs_a_essayer"] or (
                                                      "— NON VARIÉ" if l["parametre"].startswith(PREFIXE_DU_SIGNAL) else
                                                      "— NON JOUABLE (%s)" % ("A-546" if l["parametre"] in dict(REGLAGES_D_ACHAT) else "A-542"))))
    nommes = {} if any(p.startswith(PREFIXE_DU_SIGNAL) for p in voisinage) else reglages_du_signal(fiche)[0]
    if nommes:
        print("RÉGLAGES DU SIGNAL GARDÉS, qui peuvent varier (une ligne « %s<nom> » au voisinage) : %s" % (
            PREFIXE_DU_SIGNAL, " · ".join("%s %s" % x for x in nommes.items())))
    print("VERSIONS QUE DECLINER_LES_STRATEGIES FABRIQUERA : %d" % nombre_de_versions(lignes))
    print("À VALIDER PAR JEAN-LUC : remplir la colonne valide_par de chaque ligne jouable.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
