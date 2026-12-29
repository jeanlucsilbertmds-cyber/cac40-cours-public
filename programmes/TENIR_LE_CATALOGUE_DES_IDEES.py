#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TENIR_LE_CATALOGUE_DES_IDEES — ajouter une idée au catalogue, contrôler le catalogue, sortir la liste de toutes les
stratégies rangée par catégorie, dire combien d'idées sont à chaque station du chemin. Simulation uniquement : aucun
ordre réel, jamais.

LE SENS DE L'ENSEMBLE. Le catalogue des idées est la station ① du chemin des idées (R-512 : ① au catalogue · ①bis non
testable · ② en fiche · ③ jugée ou réfutée · ④ Jean-Luc décide · ⑤ en vie · ⑥ sortie du chemin). Jusqu'au 20-12-2026
il était un TEXTE (etudes/ETUDE_10_LABORATOIRE_ET_CATALOGUE_Dim_23-08-2026_17h26.md, C-01 à C-119) : aucun programme ne
pouvait dire où en est une idée, ni refuser qu'elle saute une station (R-512, « CE QUI N'EST PAS ENCORE VRAI »). Il est
désormais le tableau donnees/CATALOGUE_DES_IDEES.csv, dont les colonnes sont déclarées une fois dans
programmes/CONTRATS_DES_FICHIERS.py (CATALOGUE_DES_IDEES_COLONNES). Ce programme en est le SEUL écrivain et applique la
décision de Jean-Luc n°24 du 31-10-2026 à 15h31 (« 1 ») : les cases d'une ligne et leurs contrôles par programme —
« données disponibles chez nous (sinon « non testable aujourd'hui, donnée absente ») ; moment d'achat jouable (exemple
de Jean-Luc : « acheter au plus haut de la journée » refusé) ; doublon signalé ; ordre des états respecté » — et la
décision de Jean-Luc du 20-12-2026 à 23h09 : chaque idée porte aussi sa phrase simple (case `phrase_simple`, jamais
vide ; « Je ne sais pas … » compte comme remplie).

LA LISTE PAR CATÉGORIE (23-12-2026, BACKLOG A-1644). Jean-Luc, 22h53, veut « avoir la liste de toutes les idées […]
rangée par catégorie » et la « ressortir assez facilement », « sans créer encore une nouvelle table ». Le catalogue est
cette liste : il gagne une seule colonne, `categorie`, et la commande `liste` la sort. LES RÔLES : le catalogue DÉCRIT
une stratégie (nom, phrase simple, catégorie, étape) ; le registre donnees/cac40_strategies.csv porte ses paramètres
techniques et ne change pas. La catégorie dit la raison de gagner, jamais l'indicateur ; les 18 noms vivent au contrat
(CATEGORIES_DU_CATALOGUE), à un seul endroit (R-708).

① RÔLE — Sept commandes : `liste` (toutes les idées par catégorie, deux lignes chacune, l'étape en mots simples) ;
  `controler` (les contrôles de n°24 et le relevé d'une ligne du nombre d'idées par
  station) ; `etats` (la station de chaque idée, une ligne par idée) ; `ajouter` (une idée nouvelle, numérotée par le
  programme à la suite) ; `ajouter-video Ixx` (l'idée d'un film rangée « 1 stratégie » dans
  etudes/IDEES_VIDEOS_INSTAGRAM/idees_videos.csv devient une ligne C-nn) ; `reclasser` ; `relier C-nn STRATÉGIE` (dit de
  quelle idée du catalogue vient une stratégie du registre).
② CONTEXTE D'APPEL — À la main, par le Chat, après chaque film analysé ou chaque idée nouvelle, et quand Jean-Luc
  demande le catalogue ; aucun circuit automatique ne le lance (rien n'est branché au soir).
  USAGE : python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> liste [--categorie "Vendeur pressé"]
                  [--sans-registre-des-essais]   (NOM : une des 18, « logique inconnue », « répétition de » ou « hors
                  sujet » ; accents et majuscules sans importance)
          python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> controler [--sans-registre-des-essais]
          python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> etats [--sans-registre-des-essais]
          python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> ajouter --idee TEXTE --phrase TEXTE
                  --categorie NOM --source TEXTE --reference SORTE:VALEUR [--donnees D] [--moment M] [--type T]
          python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> ajouter-video I83 --phrase TEXTE --categorie NOM
          python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> reclasser C-16 --categorie NOM --raison TEXTE
          python3 programmes/TENIR_LE_CATALOGUE_DES_IDEES.py <racine> relier C-104 IDENTIFIANT-DU-REGISTRE
③ ENTRÉE — La racine d'une copie du dépôt ; sous elle : le catalogue, le registre des stratégies
  (CONTRATS_DES_FICHIERS.REGISTRE_DES_STRATEGIES), gouvernance/REGISTRE_REGLES.md (la table de R-513), le tableau des
  idées des films ; le registre des essais, par TENIR_LE_REGISTRE_DES_ESSAIS.lire_le_registre (dépôt distant).
④ CONDITIONS D'ENTRÉE — Le catalogue existe et porte l'en-tête du contrat ; un ajout exige l'idée, la phrase simple,
  la catégorie, la source et une référence ; une case fermée non donnée s'écrit « VIDE — à traduire en cases … ».
⑤ SORTIE — UNE valeur, le code de sortie : 0 = tout contrôle a tourné et rien n'est faux · 1 = au moins un défaut
  (case hors liste, case vide, numéro ou référence en double, station sautée hors des
  sauts connus, fiche du registre ou vidéo « 1 stratégie » absente du catalogue), chacun nommé · 2 = le catalogue, le
  registre des stratégies, la table de R-513 ou le tableau des films n'a pas pu être lu, ou l'ajout, le reclassement ou
  le lien est refusé · 3 = les contrôles ont tourné sans défaut MAIS les verdicts du registre des essais n'ont pas été lus (option ou dépôt distant illisible) : « jugée »
  et « réfutée » ne sont pas déduites (R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0). Pour `liste`, le
  code 1 ne vient que d'une ligne sans catégorie admise ou d'une étape inconnue (nommées en tête, jamais cachées) ; les
  autres défauts sont l'affaire de `controler`. Code 2 aussi si le NOM demandé n'est pas une catégorie. À l'écran : les
  défauts, les signalements, puis le relevé d'une ligne.
⑥ TRAITEMENT — ① lire le catalogue et le confronter au contrat · ② lire les fiches (dernière ligne de chaque
  identifiant, n°83) et la table de R-513 · ③ lire les verdicts · ④ contrôler chaque ligne, puis l'ensemble ·
  ⑤ déduire la station de chaque idée · ⑥ afficher.
⑦ UNITÉ — Des idées (une par numéro C-nn).
⑧ POURQUOI — Ce qu'un programme peut faire, un programme le fait (R-754) : la numérotation à la main a déjà produit un
  numéro en double (A-630, plan V3 lot L8), et sept fiches inscrites sans passer par le catalogue ont dû être retirées
  le 10-10-2026 (A-594). L'état d'une idée se DÉDUIT (R-728, R-513) : il n'est écrit nulle part dans le catalogue.
⑨ CE QUI CLOCHE — ① Les listes fermées des données et des moments d'achat sont celles du balayage du 31-10-2026, non
  décidées par Jean-Luc (question ouverte du lot L8). ② Le doublon n'est vu que par une propriété exacte (même
  référence, même fiche, même texte normalisé) : deux idées de même sens écrites autrement passent ; juger qu'une idée
  en double une autre reste humain (A-605, question 3). ③ La station d'une idée à plusieurs fiches prend la plus
  avancée selon ORDRE_DES_STATIONS — PROPOSITION du Chat, non décidée. ④ Les verdicts sont relus du registre des essais
  par `verdicts_par_fiche`, une seconde lecture des entrées RESULTAT à côté de
  COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees (R-708 : à réunir). ⑤ Le sens de l'idée, sa phrase simple
  et sa traduction en cases restent humains (n°24 : « traduire l'idée en cases (Chat, validé par Jean-Luc) ») : le
  programme ne contrôle que la présence de la phrase, jamais sa justesse. ⑥ La catégorie est un jugement (un agent, le
  23-12-2026 ; 18 accords sur 20 en reclassant au hasard, par le même lecteur) : le programme contrôle qu'elle est dans
  la liste, pas qu'elle est juste. ⑦ « En attente d'une donnée » veut dire « le juge ne la
  reçoit pas », pas toujours « nous ne l'avons pas » (voir `donnees_absentes`).
⑩ EFFET — `liste`, `controler` et `etats` n'écrivent rien ; `ajouter` et `ajouter-video` ajoutent UNE ligne en fin de
  catalogue ; `reclasser` change la catégorie d'UNE ligne et y garde l'ancienne, sa date et la raison ; `relier` ajoute une
  référence à UNE ligne.
  La lecture du registre des essais lance git en réseau (fetch), sauf avec --sans-registre-des-essais.
⑪ TERMINAISON — Rend la main avec son code de sortie ; un de mes appels peut ne pas revenir : le git réseau de
  `lire_le_registre`.
  [sort: oui]
"""
import argparse
import csv
import importlib.util
import io
import os
import re
import sys
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import JUGE_DES_STRATEGIES as J  # noqa: E402

PARIS = ZoneInfo("Europe/Paris")
SEPARATEUR = ";"
SEPARATEUR_DES_REFERENCES = " | "
SEPARATEUR_DES_DONNEES = " + "
FORME_DU_NUMERO = re.compile(r"^C-(\d{2,})$")
FORME_DE_LA_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Les sortes de références, et la forme de ce qui suit les deux points. FICHE : un identifiant du registre des
# stratégies, contrôlé contre le registre lui-même.
SORTES_DE_REFERENCES = {"ETUDE10": re.compile(r"^\d+$"), "INVENTAIRE": re.compile(r"^\d+$"),
                        "VIDEO": re.compile(r"^I\d+$"), "RELEVE": re.compile(r"^\d+$"),
                        "FICHE": re.compile(r"^\S+$"), "TEXTE": re.compile(r"^\S.*$"),
                        "RECLASSEMENT": re.compile(r"^\d{4}-\d{2}-\d{2} — avant : \S.* — \S.*$"),
                        "ESSAI": re.compile("^(%s) — \\S.*$" % "|".join(map(re.escape, C.ESSAIS_PASSES_DU_CATALOGUE)))}
TABLEAU_DES_FILMS = "etudes/IDEES_VIDEOS_INSTAGRAM/idees_videos.csv"
EPREUVE_R513 = "tests/EPREUVE_UNE_STATION_PAR_FICHE_Mer_04-11-2026.py"
REGISTRE_DES_REGLES = "gouvernance/REGISTRE_REGLES.md"

# LES STATIONS DÉDUITES (mots de R-512 et de n°24). « ④ Jean-Luc décide » n'est pas un état qu'on lit : une fiche jugée
# attend la décision de Jean-Luc à la station « ③ jugée » (R-512 ③).
AU_CATALOGUE = "① au catalogue"
NON_TESTABLE = "①bis non testable"
EN_FICHE = "② en fiche"
JUGEE = "③ jugée"
REFUTEE = "③ réfutée"
EN_VIE = "⑤ en vie"
SORTIE = "⑥ sortie du chemin"
INCONNUE = "station inconnue"
# Mots de la table de R-513 (colonne « station du chemin ») → station déduite.
STATIONS_DE_R513 = {"EN FICHE": EN_FICHE, "EN VIE": EN_VIE, "SORTIE DU CHEMIN": SORTIE}
# PROPOSITION du Chat, NON DÉCIDÉE (question ouverte du lot L8) : la station d'une idée à plusieurs fiches est la plus
# avancée dans cet ordre — une idée reste vivante tant qu'une de ses fiches l'est.
ORDRE_DES_STATIONS = (EN_VIE, JUGEE, EN_FICHE, REFUTEE, SORTIE)
ORDRE_DU_RELEVE = (AU_CATALOGUE, NON_TESTABLE, EN_FICHE, JUGEE, REFUTEE, EN_VIE, SORTIE, INCONNUE)
MOTIF_A_TRADUIRE = "à traduire en cases (n°24 : reste humain — Chat, validé par Jean-Luc)"
CASES_FERMEES = ("donnees", "moment_d_achat", "type")
CASES_DE_TEXTE = ("idee", "phrase_simple", "source")
# L'ÉTAPE MONTRÉE À JEAN-LUC : chaque station du chemin (R-512) dite en mots simples. « Écartée » réunit la réfutée et la
# sortie du chemin : dans les deux cas, on ne la joue plus.
ETAPES_EN_MOTS_SIMPLES = {EN_VIE: "En service", JUGEE: "Jugée", EN_FICHE: "Laboratoire", AU_CATALOGUE: "Idée",
                          NON_TESTABLE: "En attente d'une donnée", REFUTEE: "Écartée", SORTIE: "Écartée",
                          INCONNUE: "Étape inconnue"}
# « À refaire » n'est pas une station : c'est l'affichage d'une idée essayée autrefois, sans fiche (`etape_affichee`).
A_REFAIRE = "À refaire"
ORDRE_DES_ETAPES = ("En service", "Jugée", "Laboratoire", "Idée", A_REFAIRE, "En attente d'une donnée", "Écartée",
                    "Étape inconnue")
# Les références qui peuvent se répéter d'une ligne à l'autre sans dire que deux idées sont la même : une fiche partagée
# est seulement signalée, un reclassement raconte un geste.
REFERENCES_PARTAGEABLES = ("FICHE", "RECLASSEMENT")
# La longueur au-delà de laquelle un nom ou une phrase est coupé DANS LA LISTE (le catalogue garde le texte entier) :
# deux lignes par idée doivent rester lisibles sur un téléphone.
NOM_AFFICHE, PHRASE_AFFICHEE = 70, 170


def chemin_du_catalogue(racine):
    """Rend le chemin du catalogue sous la racine.

    ① RÔLE — Nommer le fichier une fois, depuis le contrat (R-708).
    ② CONTEXTE D'APPEL — `main`, `ajouter_une_idee`, les épreuves.
    ③ ENTRÉE — `racine` : la racine d'une copie du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin du catalogue.
      [rend: 1]
    ⑥ TRAITEMENT — Joindre la racine et CONTRATS_DES_FICHIERS.CATALOGUE_DES_IDEES.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un nom de fichier écrit à deux endroits finit par diverger (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return os.path.join(racine, C.CATALOGUE_DES_IDEES)


def motif_d_une_case_vide(texte):
    """Dit si une case est « VIDE — <motif> », et rend le motif.

    ① RÔLE — Reconnaître la seule forme admise d'une case fermée qu'on n'a pas pu remplir.
    ② CONTEXTE D'APPEL — `fautes_d_une_case`, `ligne_complete`, `donnees_absentes`, `moment_jouable`.
    ③ ENTRÉE — `texte` : le contenu d'une case.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le motif (texte, vide si le motif manque) si la case commence par
      C.PREFIXE_D_UNE_CASE_VIDE ; None sinon. Exemple : « VIDE — non dit dans la source » → « non dit dans la source ».
      [rend: 1]
    ⑥ TRAITEMENT — Comparer le début du texte au préfixe du contrat.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une case vide sans motif ne dit pas si on a oublié ou si la source se tait ; une case devinée est une
      invention.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    t = texte or ""
    if t.startswith(C.PREFIXE_D_UNE_CASE_VIDE):
        return t[len(C.PREFIXE_D_UNE_CASE_VIDE):].strip()
    return None


def elements_des_donnees(texte):
    """Découpe la case `donnees` en ses éléments.

    ① RÔLE — Une idée peut demander plusieurs données, jointes par « + ».
    ② CONTEXTE D'APPEL — `fautes_d_une_case`, `donnees_absentes`.
    ③ ENTRÉE — `texte` : la case, non vide et non « VIDE — ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des éléments, sans blancs de bord. Exemple réel (inventaire du 31-10-2026, ligne
      de C-34) : « autre, absente : VIX / VSTOXX / VCAC + indice CAC 40 » → deux éléments.
      [rend: 1]
    ⑥ TRAITEMENT — Couper sur « + ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le séparateur est celui de l'inventaire du 31-10-2026, d'où viennent les cases.
    ⑨ CE QUI CLOCHE — Un nom d'« autre » donnée qui contiendrait « + » serait coupé.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [e.strip() for e in (texte or "").split(SEPARATEUR_DES_DONNEES.strip()) if e.strip()]


def donnee_de_la_liste(element):
    """Rend le mot de la liste fermée qu'un élément de données emploie, ou None.

    ① RÔLE — Confronter un élément à C.DONNEES_DU_CATALOGUE ; « autre, présente » et « autre, absente » exigent
      « : <nom> ».
    ② CONTEXTE D'APPEL — `fautes_d_une_case`, `donnees_absentes`.
    ③ ENTRÉE — `element` : un élément de la case `donnees`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le mot de la liste, ou None si l'élément n'y est pas. Exemple réel (inventaire, C-113 ⑪) :
      « autre, absente : loyer d'emprunt des actions » → « autre, absente ».
      [rend: 1]
    ⑥ TRAITEMENT — Égalité exacte, sauf pour les deux « autre », qui demandent un nom non vide après « : ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Liste fermée (n°24) : un mot approchant n'est pas reconnu, il est refusé et nommé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for mot in C.DONNEES_DU_CATALOGUE:
        if mot.startswith("autre"):
            if element.startswith(mot + " : ") and element[len(mot) + 3:].strip():
                return mot
        elif element == mot:
            return mot
    return None


def fautes_d_une_case(colonne, texte):
    """Dit ce qui est faux dans une case de liste fermée (`donnees`, `moment_d_achat`, `type`).

    ① RÔLE — Le contrôle « choisi dans une liste fermée » de n°24, case par case.
    ② CONTEXTE D'APPEL — `fautes_d_une_ligne`.
    ③ ENTRÉE — `colonne` : l'une des trois colonnes ; `texte` : la case.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des fautes (vide si la case est admise).
      [rend: 1]
    ⑥ TRAITEMENT — ① « VIDE — motif » admis si le motif n'est pas vide · ② `donnees` : chaque élément dans la liste ·
      ③ `moment_d_achat` et `type` : la case entière dans sa liste.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une case libre se lit de travers ; une case fermée se contrôle par programme (R-754).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    motif = motif_d_une_case_vide(texte)
    if motif is not None:
        return [] if motif else ["%s : « VIDE » sans motif" % colonne]
    if not (texte or "").strip():
        return ["%s : case vide — écrire « %s<motif> »" % (colonne, C.PREFIXE_D_UNE_CASE_VIDE)]
    if colonne == "donnees":
        return ["donnees : « %s » hors de la liste fermée" % e for e in elements_des_donnees(texte)
                if donnee_de_la_liste(e) is None]
    liste = C.MOMENTS_D_ACHAT_DU_CATALOGUE if colonne == "moment_d_achat" else C.TYPES_DU_CATALOGUE
    return [] if texte in liste else ["%s : « %s » hors de la liste fermée" % (colonne, texte)]


def references_de_la_ligne(ligne):
    """Rend les références d'une ligne : une liste de (sorte, valeur).

    ① RÔLE — Lire la colonne `references` (« ETUDE10:357 | INVENTAIRE:2 | FICHE:C5E10-QA-V1 »).
    ② CONTEXTE D'APPEL — `fautes_d_une_ligne`, `fiches_de_l_idee`, `controler_le_catalogue`, `ajouter_une_idee`.
    ③ ENTRÉE — `ligne` : un dictionnaire du catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des (sorte, valeur) ; une référence sans « : » rend (texte entier, "").
      [rend: 1]
    ⑥ TRAITEMENT — Couper sur « | », puis sur le premier « : ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une seule lecture de la colonne pour tous les contrôles (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sortie = []
    for morceau in (ligne.get("references") or "").split(SEPARATEUR_DES_REFERENCES.strip()):
        morceau = morceau.strip()
        if not morceau:
            continue
        sorte, _, valeur = morceau.partition(":")
        sortie.append((sorte.strip(), valeur.strip()))
    return sortie


def categorie_de_la_ligne(ligne):
    """Lit la case `categorie` : le nom de la catégorie, et sa précision.

    ① RÔLE — LA lecture de la case, pour le contrôle comme pour la liste (R-708).
    ② CONTEXTE D'APPEL — `fautes_d_une_ligne`, `fautes_des_repetitions`, `liste_par_categorie`.
    ③ ENTRÉE — `ligne` : un dictionnaire du catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le nom (None si la case est vide ou hors liste) et la précision (le numéro répété, le motif
      du hors sujet, sinon ""). Exemples réels : C-01 → (« Vendeur pressé », "") ; C-15 → (« répétition de », « C-01 »).
      [rend: 2]
    ⑥ TRAITEMENT — Égalité exacte pour les 18 et « logique inconnue » ; « <forme> : <précision non vide> » pour les
      deux autres, la précision d'une répétition étant un numéro C-nn.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Liste fermée : un nom approchant est refusé et nommé, sinon la même catégorie s'écrirait de deux façons.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    texte = (ligne.get("categorie") or "").strip()
    if texte in C.CATEGORIES_DU_CATALOGUE or texte == C.CATEGORIE_INCONNUE:
        return texte, ""
    nom, _, precision = texte.partition(" : ")
    precision = precision.strip()
    if nom == C.CATEGORIE_REPETITION and FORME_DU_NUMERO.match(precision):
        return nom, precision
    if nom == C.CATEGORIE_HORS_SUJET and precision:
        return nom, precision
    return None, ""


def fautes_des_repetitions(lignes):
    """Dit quelles répétitions ne renvoient pas à une vraie idée du catalogue.

    ① RÔLE — Empêcher qu'une idée disparaisse de la liste en renvoyant vers rien.
    ② CONTEXTE D'APPEL — `controler_le_catalogue`, `ajouter_une_idee`.
    ③ ENTRÉE — `lignes` : tout le catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des fautes.
      [rend: 1]
    ⑥ TRAITEMENT — Le numéro visé doit exister et porter une catégorie affichée (ni répétition, ni hors sujet).
    ⑦ UNITÉ — Des idées.
    ⑧ POURQUOI — La liste ne montre pas les répétitions : si l'idée visée n'y est pas non plus, l'idée est perdue. Une
      ligne qui se répète elle-même tombe sous la même règle.
    ⑨ CE QUI CLOCHE — Ne juge pas si les deux idées ont vraiment le même sens.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    noms = {l.get("numero"): categorie_de_la_ligne(l) for l in lignes}
    return ["%s : répétition de %s, qui n'est pas une idée affichée du catalogue" % (num, vise)
            for num, (nom, vise) in noms.items() if nom == C.CATEGORIE_REPETITION
            and noms.get(vise, (None, ""))[0] in (None, C.CATEGORIE_REPETITION, C.CATEGORIE_HORS_SUJET)]


def fautes_d_une_ligne(ligne, ids_des_fiches):
    """Dit ce qui est faux dans une ligne du catalogue, prise seule.

    ① RÔLE — Les contrôles de forme de n°24 (numéro, source, date, trois cases fermées) et de la phrase simple
      (décision de 23h09 : jamais vide), plus les références.
    ② CONTEXTE D'APPEL — `controler_le_catalogue`, une fois par ligne ; `ajouter_une_idee`.
    ③ ENTRÉE — `ligne` : un dictionnaire aux colonnes du contrat ; `ids_des_fiches` : l'ensemble des identifiants du
      registre des stratégies.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des fautes, chacune préfixée du numéro de la ligne.
      [rend: 1]
    ⑥ TRAITEMENT — ① numéro de forme C-nn · ② idée, phrase simple et source non vides (« Je ne sais pas … » est une
      phrase remplie) · ③ date AAAA-MM-JJ réelle, catégorie admise · ④ les trois cases · ⑤ au moins une
      référence ; chaque sorte connue, de forme admise ; une FICHE existe au registre.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — n°24 : « numéro, source, date » ; une référence à une fiche inexistante ferait déduire un état faux.
    ⑨ CE QUI CLOCHE — La date n'est pas confrontée au calendrier (une date future passerait). La phrase simple n'est
      contrôlée que présente, pas juste.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    num = ligne.get("numero") or "?"
    f = []
    if not FORME_DU_NUMERO.match(num):
        f.append("numéro « %s » hors de la forme C-nn" % num)
    for col in CASES_DE_TEXTE:
        if not (ligne.get(col) or "").strip():
            f.append("%s vide" % col)
    d = ligne.get("date") or ""
    try:
        if not FORME_DE_LA_DATE.match(d):
            raise ValueError
        datetime.strptime(d, "%Y-%m-%d")
    except ValueError:
        f.append("date « %s » hors de la forme AAAA-MM-JJ" % d)
    if categorie_de_la_ligne(ligne)[0] is None:
        f.append("categorie : « %s » hors de la liste (les 18 d'A-1644, « %s », « %s : C-nn », « %s : <motif> »)" % (
            ligne.get("categorie") or "", C.CATEGORIE_INCONNUE, C.CATEGORIE_REPETITION, C.CATEGORIE_HORS_SUJET))
    for col in CASES_FERMEES:
        f += fautes_d_une_case(col, ligne.get(col))
    refs = references_de_la_ligne(ligne)
    if not refs:
        f.append("aucune référence : d'où vient l'idée ?")
    for sorte, valeur in refs:
        forme = SORTES_DE_REFERENCES.get(sorte)
        if forme is None or not forme.match(valeur):
            f.append("référence « %s:%s » de sorte ou de forme inconnue" % (sorte, valeur))
        elif sorte == "FICHE" and valeur not in ids_des_fiches:
            f.append("référence FICHE:%s absente du registre des stratégies" % valeur)
    return ["%s : %s" % (num, x) for x in f]


def donnees_absentes(ligne):
    """Rend les données de l'idée que le juge ne fournit pas.

    ① RÔLE — Le contrôle « données disponibles chez nous (sinon « non testable aujourd'hui, donnée absente ») » de
      n°24, lu dans la seule liste du juge, JUGE_DES_STRATEGIES.DONNEES_FOURNIES (A-646).
    ② CONTEXTE D'APPEL — `station_de_l_idee`, `saut_de_station`.
    ③ ENTRÉE — `ligne` : une ligne du catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None si la case `donnees` est VIDE (on ne sait pas) ; sinon la liste des éléments absents,
      vide si tout est fourni. Exemple réel : C-01 (« cours journaliers d'une valeur ») → [].
      [rend: 1]
    ⑥ TRAITEMENT — Traduire chaque élément par C.DONNEES_DU_CATALOGUE_POUR_LE_JUGE ; absent si la traduction manque
      ou n'est pas dans J.DONNEES_FOURNIES.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Par propriété, jamais par énumération : le jour où le juge fournit une donnée de plus, les idées qui
      l'attendaient quittent « non testable » sans toucher ce code.
    ⑨ CE QUI CLOCHE — « Disponible » veut dire « fournie par le juge », pas « présente au dépôt » : l'indice CAC 40 est au
      dépôt (BILAN du 31-10-2026) mais le juge ne le fournit pas ; lecture du Chat, question ouverte du lot L8.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    texte = ligne.get("donnees") or ""
    if motif_d_une_case_vide(texte) is not None or not texte.strip():
        return None
    absentes = []
    for e in elements_des_donnees(texte):
        mot = donnee_de_la_liste(e)
        nom = C.DONNEES_DU_CATALOGUE_POUR_LE_JUGE.get(mot) if mot else None
        if nom is None or nom not in J.DONNEES_FOURNIES:
            absentes.append(e)
    return absentes


def moment_jouable(ligne):
    """Dit si le moment d'achat de l'idée est jouable par le juge.

    ① RÔLE — Le contrôle « moment d'achat jouable » de n°24, lu dans la seule liste du juge,
      JUGE_DES_STRATEGIES.ENTREES_JOUABLES (ses valeurs : « ouverture du lendemain »).
    ② CONTEXTE D'APPEL — `saut_de_station`, `releve`.
    ③ ENTRÉE — `ligne` : une ligne du catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None si la case est VIDE ; sinon vrai ou faux. Exemple : « pendant la séance » → faux ;
      l'exemple de Jean-Luc, « acheter au plus haut de la journée », n'est même pas dans la liste fermée.
      [rend: 1]
    ⑥ TRAITEMENT — Comparer la case aux valeurs de J.ENTREES_JOUABLES, et au prix fixé (COMMUN.MOMENT_DU_PRIX_FIXE, A-1666).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — On ne connaît le plus haut d'une séance qu'à sa clôture ; le juge n'achète qu'à l'ouverture du
      lendemain du signal (R-601), ou à un prix fixé la veille pour cette seule séance (A-1666, 27-12-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    texte = ligne.get("moment_d_achat") or ""
    if motif_d_une_case_vide(texte) is not None or not texte.strip():
        return None
    import COMMUN
    return texte in set(J.ENTREES_JOUABLES.values()) | {COMMUN.MOMENT_DU_PRIX_FIXE}


def ligne_complete(ligne):
    """Dit si aucune des trois cases fermées n'est VIDE.

    ① RÔLE — La condition « ligne complète » du passage ① → ② (R-512, n°24).
    ② CONTEXTE D'APPEL — `saut_de_station`, `releve`.
    ③ ENTRÉE — `ligne`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — Aucune des trois cases n'est vide ni « VIDE — ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-512 : « ① → ② : ligne de catalogue complète, testable, examen de la logique écrit ».
    ⑨ CE QUI CLOCHE — « Examen de la logique écrit » (A-605) n'a pas de case : il n'est pas contrôlé.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for col in CASES_FERMEES:
        t = ligne.get(col) or ""
        if not t.strip() or motif_d_une_case_vide(t) is not None:
            return False
    return True


def lire_le_catalogue(chemin):
    """Lit le catalogue et le confronte à l'en-tête du contrat.

    ① RÔLE — LA lecture du catalogue.
    ② CONTEXTE D'APPEL — `main`, `ajouter_une_idee`, les épreuves, le programme d'absorption.
    ③ ENTRÉE — `chemin` : le fichier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des lignes (dictionnaires) et la liste des défauts de lecture (vide si lu).
      [rend: 2]
    ⑥ TRAITEMENT — ① lire en UTF-8, séparateur « ; » · ② en-tête = C.CATALOGUE_DES_IDEES_COLONNES, exactement · ③ une
      ligne au nombre de cases différent est un défaut.
    ⑦ UNITÉ — Des lignes.
    ⑧ POURQUOI — Ce qui se partage se déclare (CONTRATS_DES_FICHIERS) ; l'écrivain et le lecteur se confrontent au
      même contrat.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not os.path.isfile(chemin):
        return [], ["catalogue introuvable : %s" % chemin]
    with open(chemin, encoding="utf-8", newline="") as fh:
        rangs = list(csv.reader(fh, delimiter=SEPARATEUR))
    if not rangs:
        return [], ["catalogue vide, pas même un en-tête"]
    if rangs[0] != C.CATALOGUE_DES_IDEES_COLONNES:
        return [], ["en-tête %r différent du contrat %r" % (rangs[0], C.CATALOGUE_DES_IDEES_COLONNES)]
    lignes, defauts = [], []
    for n, r in enumerate(rangs[1:], 2):
        if len(r) != len(C.CATALOGUE_DES_IDEES_COLONNES):
            defauts.append("ligne %d : %d cases au lieu de %d" % (n, len(r), len(C.CATALOGUE_DES_IDEES_COLONNES)))
            continue
        lignes.append(dict(zip(C.CATALOGUE_DES_IDEES_COLONNES, r)))
    return lignes, defauts


def texte_d_une_ligne(ligne):
    """Rend une ligne du catalogue telle qu'elle s'écrit dans le fichier.

    ① RÔLE — LA forme écrite d'une ligne, pour la création (absorption) comme pour l'ajout (R-708).
    ② CONTEXTE D'APPEL — `ecrire_un_catalogue_neuf`, `ajouter_une_idee`.
    ③ ENTRÉE — `ligne` : un dictionnaire aux colonnes du contrat.
    ④ CONDITIONS D'ENTRÉE — Toutes les colonnes présentes.
    ⑤ SORTIE — UNE valeur : le texte, fin de ligne comprise.
      [rend: 1]
    ⑥ TRAITEMENT — csv, séparateur « ; », guillemets si besoin, fin de ligne « \\n ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une seule écriture pour ne pas avoir deux formes de lignes.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève KeyError si une colonne manque.
      [sort: non]
    """
    tampon = io.StringIO()
    csv.writer(tampon, delimiter=SEPARATEUR, lineterminator="\n").writerow(
        [ligne[c] for c in C.CATALOGUE_DES_IDEES_COLONNES])
    return tampon.getvalue()


def ecrire_un_catalogue_neuf(chemin, lignes):
    """Crée le catalogue avec son en-tête et ses lignes ; refuse s'il existe déjà.

    ① RÔLE — La seule création du fichier (l'absorption des sources, le 20-12-2026).
    ② CONTEXTE D'APPEL — Le programme d'absorption du lot L8, le versement du 23-12-2026, `reclasser_une_idee` ; les
      épreuves (sur copie).
    ③ ENTRÉE — `chemin` ; `lignes` : les dictionnaires, dans l'ordre des numéros.
    ④ CONDITIONS D'ENTRÉE — Le fichier n'existe pas.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — Écrire l'en-tête du contrat, puis chaque ligne par `texte_d_une_ligne`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une ligne existante ne se réécrit jamais, sauf par `reclasser`, qui passe par ici pour écrire à côté.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève FileExistsError si le fichier existe.
      [sort: non]
    """
    if os.path.exists(chemin):
        raise FileExistsError("le catalogue existe déjà : %s — une ligne ne se réécrit jamais" % chemin)
    tampon = io.StringIO()
    csv.writer(tampon, delimiter=SEPARATEUR, lineterminator="\n").writerow(C.CATALOGUE_DES_IDEES_COLONNES)
    with open(chemin, "w", encoding="utf-8", newline="") as fh:
        fh.write(tampon.getvalue())
        for l in lignes:
            fh.write(texte_d_une_ligne(l))


def table_des_stations_de_r513(racine):
    """Lit au REGISTRE la table de R-513 : {etat_vie : station déduite}.

    ① RÔLE — Donner la station de chaque état de vie, telle que la loi l'écrit (R-513, colonne « station du chemin »).
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `racine`.
    ④ CONDITIONS D'ENTRÉE — L'épreuve de R-513 existe sous la racine (elle porte les motifs de lecture).
    ⑤ SORTIE — UNE valeur : le dictionnaire ; vide si le REGISTRE, la puce de R-513 ou sa table manque. Exemple réel :
      {"LABO": "② en fiche", "QA": "⑤ en vie", …, "VECUE-PUIS-ARCHIVEE": "⑥ sortie du chemin"}.
      [rend: 1]
    ⑥ TRAITEMENT — Charger les motifs de l'épreuve de R-513 (PUCE_R513, LIGNE_DE_TABLE, VALEUR_EN_CODE) ; après la
      puce, lire chaque ligne de la première table : 1re cellule l'état en code, 2e cellule la station.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La table vit au REGISTRE et jamais ici : si la loi change, la déduction suit (« réparer par une
      propriété ») ; les motifs de lecture sont ceux de l'épreuve qui la contrôle déjà (R-708).
    ⑨ CE QUI CLOCHE — Une station écrite dans la table et absente de STATIONS_DE_R513 rend « station inconnue ».
    ⑩ EFFET — Lit deux fichiers.
    ⑪ TERMINAISON — Rend la main ; lève si l'épreuve de R-513 manque.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location("epreuve_r513", os.path.join(racine, EPREUVE_R513))
    ep = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ep)
    chemin = os.path.join(racine, REGISTRE_DES_REGLES)
    if not os.path.isfile(chemin):
        return {}
    texte = open(chemin, encoding="utf-8").read()
    m = ep.PUCE_R513.search(texte)
    if not m:
        return {}
    table, dans_la_table = {}, False
    for l in texte[m.end():].split("\n"):
        lt = ep.LIGNE_DE_TABLE.match(l)
        if not lt:
            if dans_la_table:
                break
            continue
        dans_la_table = True
        cellules = [x.strip() for x in lt.group(1).split("|")]
        etats = ep.VALEUR_EN_CODE.findall(cellules[0]) if cellules else []
        if len(cellules) >= 2 and etats:
            table[etats[0]] = STATIONS_DE_R513.get(cellules[1], INCONNUE)
    return table


def verdicts_par_fiche(entrees):
    """Rend, pour chaque fiche jugée, le mot de son DERNIER verdict inscrit au registre des essais.

    ① RÔLE — Donner de quoi déduire « jugée » et « réfutée » (R-512 ③ : ces deux mots « se déduisent du fichier des
      verdicts »).
    ② CONTEXTE D'APPEL — `main` (entrées lues par TENIR_LE_REGISTRE_DES_ESSAIS.lire_le_registre) ; les épreuves.
    ③ ENTRÉE — `entrees` : {nom : entrée} du registre des essais.
    ④ CONDITIONS D'ENTRÉE — Contrats ENTREE_RESULTAT et ENTREE_PREENREGISTREMENT.
    ⑤ SORTIE — UNE valeur : {fiche_id : mot du verdict}. « NON JUGEABLE » n'y est pas (rien n'a été jugé).
      [rend: 1]
    ⑥ TRAITEMENT — Même lecture que COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees : une entrée RESULTAT
      dont `resultat` porte les clés de C.RESULTAT_D_UN_JUGEMENT est un jugement ; sa fiche se lit au préenregistrement
      qu'elle ferme ; le plus récent par `horodatage_paris` fait foi.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le dossier verdicts/ n'a pas d'écrivain (CONTRATS, « LE VERDICT ») ; le journal des jugements est le
      registre des essais.
    ⑨ CE QUI CLOCHE — Seconde lecture des mêmes entrées à côté de strategies_deja_jugees (R-708, à réunir) ; un verdict
      hors de C.MOTS_DU_VERDICT est ignoré ici, refusé là-bas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur un horodatage illisible.
      [sort: non]
    """
    dernier = {}
    for nom in sorted(entrees):
        e = entrees[nom]
        if e.get("nature") != "RESULTAT":
            continue
        res = e.get("resultat")
        if not isinstance(res, dict) or any(c not in res for c in C.RESULTAT_D_UN_JUGEMENT):
            continue
        if res["verdict"] not in C.MOTS_DU_VERDICT or res["verdict"] == "NON JUGEABLE":
            continue
        fiche = (entrees.get(e.get("preenregistrement")) or {}).get("fiche_id", "")
        quand = datetime.fromisoformat(e["horodatage_paris"])
        if fiche and (fiche not in dernier or quand >= dernier[fiche][0]):
            dernier[fiche] = (quand, res["verdict"])
    return {f: v for f, (_q, v) in dernier.items()}


def station_d_une_fiche(fiche, table_r513, verdicts):
    """Rend la station d'une fiche du registre des stratégies.

    ① RÔLE — Traduire la dernière ligne d'une fiche (n°83) et son verdict en une station de R-512.
    ② CONTEXTE D'APPEL — `station_de_l_idee`.
    ③ ENTRÉE — `fiche` : la dernière ligne de la fiche ; `table_r513` ; `verdicts` : {fiche_id : mot}, ou None si les
      verdicts n'ont pas été lus.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une station. Exemple réel : C5E10-QA-V1 (`etat_vie` QA) → « ⑤ en vie ».
      [rend: 1]
    ⑥ TRAITEMENT — ① station de R-513 lue sur `etat_vie` · ② si « ② en fiche » et un verdict existe : « RÉFUTÉE » →
      réfutée ; tout autre verdict (validée, NON TRANCHÉE) → jugée (R-512 ③ : « le juge a rendu son verdict »).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-513 ① : l'état se lit dans la seule colonne `etat_vie` ; R-512 ③ : jugée/réfutée se déduisent des
      verdicts, ne s'écrivent pas.
    ⑨ CE QUI CLOCHE — Ranger « NON TRANCHÉE » sous « jugée » est une lecture du Chat (question ouverte).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    station = table_r513.get((fiche.get("etat_vie") or "").strip(), INCONNUE)
    if station == EN_FICHE and verdicts:
        mot = verdicts.get(fiche.get("id"))
        if mot == "RÉFUTÉE":
            return REFUTEE
        if mot:
            return JUGEE
    return station


def fiches_de_l_idee(ligne):
    """Rend les identifiants de fiche que la ligne nomme (références FICHE:).

    ① RÔLE — Le lien d'une idée vers ses fiches au registre des stratégies.
    ② CONTEXTE D'APPEL — `station_de_l_idee`, `relier_une_strategie` ; TENIR_LES_FICHES_DES_IDEES.
    ③ ENTRÉE — `ligne`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des identifiants, dans l'ordre écrit.
      [rend: 1]
    ⑥ TRAITEMENT — Filtrer `references_de_la_ligne` sur la sorte FICHE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sans ce lien, aucune station au-delà de ① ne se déduit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [v for s, v in references_de_la_ligne(ligne) if s == "FICHE"]


def station_de_l_idee(ligne, fiches, table_r513, verdicts):
    """Déduit la station d'une idée du catalogue.

    ① RÔLE — L'« état » de n°24, jamais écrit : calculé à chaque lecture (R-728).
    ② CONTEXTE D'APPEL — `controler_le_catalogue`.
    ③ ENTRÉE — `ligne` ; `fiches` : {id : dernière ligne} ; `table_r513` ; `verdicts` (ou None).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la station. Exemples réels : C-01 (fiche C5E10-QA-V1, QA) → « ⑤ en vie » ; C-119 (cours
      intraday) → « ①bis non testable » ; une idée de film aux cases non traduites → « ① au catalogue ».
      [rend: 1]
    ⑥ TRAITEMENT — ① une ou plusieurs fiches : la station la plus avancée selon ORDRE_DES_STATIONS · ② sans fiche :
      une donnée absente → ①bis ; sinon ①.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-512 ① et ①bis ; R-513 pour les stations des fiches.
    ⑨ CE QUI CLOCHE — ORDRE_DES_STATIONS est une PROPOSITION non décidée. Une idée réfutée à l'ancienne (texte de
      l'ÉTUDE 10, sans verdict au registre des essais) reste à ① : A-667 veut qu'elle repasse par les règles nouvelles.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    stations = [station_d_une_fiche(fiches[f], table_r513, verdicts) for f in fiches_de_l_idee(ligne) if f in fiches]
    if stations:
        for s in ORDRE_DES_STATIONS:
            if s in stations:
                return s
        return INCONNUE
    return NON_TESTABLE if donnees_absentes(ligne) else AU_CATALOGUE


def saut_de_station(ligne, station):
    """Dit pourquoi une idée qui a une fiche vivante sur le chemin n'aurait pas dû quitter la station ①.

    ① RÔLE — Le contrôle « ordre des états respecté » de n°24 : on n'arrive à ② que par une ligne complète, testable,
      au moment d'achat jouable (R-512, « ① → ② »).
    ② CONTEXTE D'APPEL — `controler_le_catalogue`, `relier_une_strategie`.
    ③ ENTRÉE — `ligne` ; `station` : sa station déduite.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des raisons (vide si rien n'est sauté). Les idées à « ⑥ sortie du chemin » ne
      sont pas examinées : sorties, elles ne sont plus sur le chemin.
      [rend: 1]
    ⑥ TRAITEMENT — Pour « ② en fiche », « ③ jugée », « ③ réfutée », « ⑤ en vie » : ligne incomplète · donnée absente ·
      moment non jouable.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-594 : « un programme refuse une idée qui en saute une ».
    ⑨ CE QUI CLOCHE — Les fiches écrites avant le chemin (juillet à octobre 2026) sont en défaut ici : le contrôle le
      dit, il ne corrige rien.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if station not in (EN_FICHE, JUGEE, REFUTEE, EN_VIE):
        return []
    r = []
    if not ligne_complete(ligne):
        r.append("ligne incomplète")
    absentes = donnees_absentes(ligne)
    if absentes:
        r.append("donnée absente : " + ", ".join(absentes))
    if moment_jouable(ligne) is False:
        r.append("moment d'achat non jouable : " + ligne.get("moment_d_achat", ""))
    return r


def texte_normalise(texte):
    """Rend un texte sans accents, ponctuation ni casse, pour comparer deux idées.

    ① RÔLE — La clé du doublon par texte.
    ② CONTEXTE D'APPEL — `controler_le_catalogue`.
    ③ ENTRÉE — `texte`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte normalisé.
      [rend: 1]
    ⑥ TRAITEMENT — NFKD, accents retirés, minuscules, tout ce qui n'est ni lettre ni chiffre devient un blanc unique.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux écritures du même texte (casse, guillemets) ne doivent pas passer pour deux idées.
    ⑨ CE QUI CLOCHE — Ne voit pas deux formulations différentes d'une même idée.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    t = unicodedata.normalize("NFKD", texte or "")
    t = "".join(ch for ch in t if not unicodedata.combining(ch)).lower()
    return " ".join(re.sub(r"[^0-9a-z]+", " ", t).split())


def controler_le_catalogue(lignes, fiches, table_r513, verdicts):
    """Passe tous les contrôles de n°24 sur le catalogue et déduit les stations.

    ① RÔLE — Le cœur de la commande `controler`.
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `lignes` ; `fiches` : {id : dernière ligne} du registre des stratégies ; `table_r513` ; `verdicts`
      (ou None si non lus).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : les défauts (liste de textes), les signalements (liste de textes), les stations
      ({numéro : station}).
      [rend: 3]
    ⑥ TRAITEMENT — ① chaque ligne par `fautes_d_une_ligne` · ② numéro en double · ③ même référence (hors FICHE) dans
      deux lignes : défaut ; répétition qui ne renvoie à rien : défaut · ④ station de chaque idée, et saut de
      station : défaut, sauf s'il est dans C.SAUTS_DE_STATION_CONNUS avec les mêmes fiches (signalé) ; saut connu disparu :
      défaut · ⑤ fiche du registre qu'aucune idée ne nomme (station ① sautée) : défaut · ⑥ signalements : même fiche dans
      deux idées, même texte normalisé.
    ⑦ UNITÉ — Des idées.
    ⑧ POURQUOI — n°24 : « doublon signalé ; ordre des états respecté ». Une même ligne de source citée deux fois, c'est
      la même idée écrite deux fois : défaut. Une même fiche sous deux idées peut être voulue (regroupement) : signalée.
      Une fiche sans idée était seulement signalée : FORCE-REL-252, au circuit depuis le 22-12-2026, manquait ainsi à la
      liste sans que le code change (Cowork, 24-12-2026, CA-1).
    ⑨ CE QUI CLOCHE — Voir le ⑨ du programme (doublons par propriété exacte seulement).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    defauts, signaux, stations = [], [], {}
    ids = set(fiches)
    vus_num, vus_ref, vus_fiche, vus_texte, sauts_vus = set(), {}, {}, {}, set()
    for l in lignes:
        num = l.get("numero", "?")
        defauts += fautes_d_une_ligne(l, ids)
        if num in vus_num:
            defauts.append("%s : numéro écrit deux fois" % num)
        vus_num.add(num)
        for sorte, valeur in references_de_la_ligne(l):
            cle = "%s:%s" % (sorte, valeur)
            if sorte == "FICHE":
                vus_fiche.setdefault(valeur, []).append(num)
            elif sorte in REFERENCES_PARTAGEABLES:
                continue
            elif cle in vus_ref:
                defauts.append("%s : référence %s déjà portée par %s — même idée écrite deux fois"
                               % (num, cle, vus_ref[cle]))
            else:
                vus_ref[cle] = num
        vus_texte.setdefault(texte_normalise(l.get("idee")), []).append(num)
        s = station_de_l_idee(l, fiches, table_r513, verdicts)
        stations[num] = s
        for raison in saut_de_station(l, s):
            fiches_connues, pourquoi = C.SAUTS_DE_STATION_CONNUS.get((num, raison), (None, ""))
            if fiches_connues is not None and set(fiches_connues) == set(fiches_de_l_idee(l)):
                signaux.append("SAUT CONNU : %s (%s) — %s ; %s" % (num, s, raison, pourquoi))
                sauts_vus.add((num, raison))
            else:
                defauts.append("%s : SAUT DE STATION (%s) — %s" % (num, s, raison))
    for num, raison in C.SAUTS_DE_STATION_CONNUS:
        if (num, raison) not in sauts_vus:
            defauts.append("%s : SAUT CONNU qui n'existe plus tel quel (%s) — retirer sa ligne de "
                           "SAUTS_DE_STATION_CONNUS" % (num, raison))
    defauts += fautes_des_repetitions(lignes)
    for f, nums in sorted(vus_fiche.items()):
        if len(nums) > 1:
            signaux.append("DOUBLON POSSIBLE : la fiche %s est nommée par %s" % (f, ", ".join(nums)))
    for _t, nums in sorted(vus_texte.items()):
        if len(nums) > 1:
            signaux.append("DOUBLON POSSIBLE : même texte pour %s" % ", ".join(nums))
    for f in sorted(ids - set(vus_fiche)):
        defauts.append("FICHE SANS IDÉE : %s est au registre des stratégies, aucune ligne du catalogue ne la nomme "
                       "(station ① sautée) — `ajouter` son idée avec la référence FICHE:%s" % (f, f))
    return defauts, signaux, stations


def releve(lignes, stations, verdicts_lus):
    """Rend le relevé d'une ligne : le nombre d'idées par station.

    ① RÔLE — La file d'attente du chemin, en une ligne.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `lignes` ; `stations` : {numéro : station} ; `verdicts_lus` : vrai si les verdicts ont été lus.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, une ligne. À ① s'ajoutent deux sous-comptes : lignes incomplètes, moments non
      jouables.
      [rend: 1]
    ⑥ TRAITEMENT — Compter par station, dans l'ordre de ORDRE_DU_RELEVE ; dire si jugée/réfutée sont déduites.
    ⑦ UNITÉ — Des idées.
    ⑧ POURQUOI — Plan V3, lot L8 : « l'affichage de la file d'attente par station (lu dans l'état unique) ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    comptes = {s: 0 for s in ORDRE_DU_RELEVE}
    for s in stations.values():
        comptes[s] = comptes.get(s, 0) + 1
    au1 = [l for l in lignes if stations.get(l.get("numero")) == AU_CATALOGUE]
    incompletes = sum(1 for l in au1 if not ligne_complete(l))
    non_jouables = sum(1 for l in au1 if moment_jouable(l) is False)
    morceaux = []
    for s in ORDRE_DU_RELEVE:
        if s == INCONNUE and not comptes[s]:
            continue
        m = "%s %d" % (s, comptes[s])
        if s == AU_CATALOGUE:
            m += " (dont %d lignes incomplètes, %d moments non jouables)" % (incompletes, non_jouables)
        if s in (JUGEE, REFUTEE) and not verdicts_lus:
            m += " (VERDICTS NON LUS)"
        morceaux.append(m)
    return "CATALOGUE %d idées · %s" % (len(lignes), " · ".join(morceaux))


def court(texte, longueur):
    """Coupe un texte à une longueur, au bord d'un mot, avec « … ».

    ① RÔLE — Tenir une idée en deux lignes sur un téléphone.
    ② CONTEXTE D'APPEL — `deux_lignes_de_l_idee`.
    ③ ENTRÉE — `texte` ; `longueur` : le nombre de caractères permis.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte entier s'il tient, sinon coupé.
      [rend: 1]
    ⑥ TRAITEMENT — Couper au dernier blanc avant la longueur.
    ⑦ UNITÉ — Des caractères.
    ⑧ POURQUOI — « … » dit que la suite existe ; un texte coupé sans signe passerait pour entier.
    ⑨ CE QUI CLOCHE — La règle de vente, souvent en fin de phrase, peut être coupée : elle se lit au catalogue.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    texte = " ".join((texte or "").split())
    if len(texte) <= longueur:
        return texte
    return texte[:longueur].rsplit(" ", 1)[0].rstrip(" ,;:(—«·") + "…"


def etape_affichee(ligne, station):
    """Rend l'étape montrée à Jean-Luc et sa précision.

    ① RÔLE — Traduire la station déduite (R-512) en mots simples, en tenant compte d'un essai passé.
    ② CONTEXTE D'APPEL — `deux_lignes_de_l_idee`, `liste_par_categorie`.
    ③ ENTRÉE — `ligne` : une ligne du catalogue ; `station` : sa station déduite (ou None).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'étape (l'un des mots d'ORDRE_DES_ETAPES) et sa précision, "" sans objet. Exemples réels :
      C-22 → (« Écartée », « essai du passé ») ; C-16 → (« À refaire », "") ; C-53, qui a une fiche → (« Laboratoire »,
      « essai du passé : échec »).
      [rend: 2]
    ⑥ TRAITEMENT — ① l'étape de la station · ② lire la première référence ESSAI · ③ sans fiche (stations ① et ①bis), l'essai
      donne l'étape ; une idée à refaire à qui il manque une donnée le dit · ④ avec une fiche, la fiche garde l'étape et
      l'essai donne la note.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « Idée » doit vouloir dire « jamais essayée ». La preuve est une référence écrite avec sa source, jamais
      un mot du nom : un nom qui dit « réfuté » ne change rien.
    ⑨ CE QUI CLOCHE — Le mot de la référence vient d'un relevé humain daté ; un essai que personne n'a relevé laisse l'idée
      à « Idée ».
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    etape = ETAPES_EN_MOTS_SIMPLES.get(station, ETAPES_EN_MOTS_SIMPLES[INCONNUE])
    mots = [v.split(" — ")[0] for s, v in references_de_la_ligne(ligne) if s == "ESSAI"]
    if not mots or mots[0] not in C.ESSAIS_PASSES_DU_CATALOGUE:
        return etape, ""
    etape_de_l_essai, precision, note = C.ESSAIS_PASSES_DU_CATALOGUE[mots[0]]
    if station not in (AU_CATALOGUE, NON_TESTABLE):
        return etape, note
    if station == NON_TESTABLE and etape_de_l_essai == A_REFAIRE:
        precision = " · ".join(x for x in (precision, "en attente d'une donnée") if x)
    return etape_de_l_essai, precision


def deux_lignes_de_l_idee(ligne, station):
    """Rend une idée en deux lignes : numéro, nom et étape ; phrase simple.

    ① RÔLE — La forme d'une idée dans la liste.
    ② CONTEXTE D'APPEL — `liste_par_categorie`.
    ③ ENTRÉE — `ligne` ; `station` : sa station déduite.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, deux lignes (Markdown : deux blancs en fin de première ligne la gardent séparée).
      [rend: 1]
    ⑥ TRAITEMENT — Nom et phrase par `court` ; étape et précision par `etape_affichee`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Demande de Jean-Luc : une liste qui se lit sur un téléphone.
    ⑨ CE QUI CLOCHE — Les noms de l'ÉTUDE 10 portent parfois un code de fiche : ils sont montrés tels quels.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "**%s** %s — *%s*  \n%s" % (ligne["numero"], court(ligne["idee"], NOM_AFFICHE),
                                      " · ".join(x for x in etape_affichee(ligne, station) if x),
                                      court(ligne["phrase_simple"], PHRASE_AFFICHEE))


def compte_par_etape(lignes, stations):
    """Rend le nombre d'idées à chaque étape affichée, en une ligne de texte.

    ① RÔLE — Le compte en tête de liste, pour tout le catalogue comme pour une catégorie.
    ② CONTEXTE D'APPEL — `liste_par_categorie`.
    ③ ENTRÉE — `lignes` : les idées à compter ; `stations` : {numéro : station}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, "" sans idée. Exemple : « En service 2 · Laboratoire 16 ».
      [rend: 1]
    ⑥ TRAITEMENT — Compter les étapes d'`etape_affichee`, dans l'ordre d'ORDRE_DES_ETAPES ; une étape vide est omise.
    ⑦ UNITÉ — Des idées.
    ⑧ POURQUOI — Un seul compte, pour que le total et les catégories ne puissent pas se contredire (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    noms = [etape_affichee(l, stations.get(l["numero"]))[0] for l in lignes]
    return " · ".join("%s %d" % (e, noms.count(e)) for e in ORDRE_DES_ETAPES if e in noms)


def liste_par_categorie(lignes, stations, verdicts_lus, demandee=None):
    """Rend LA liste de toutes les stratégies connues, rangée par catégorie.

    ① RÔLE — La demande de Jean-Luc du 23-12-2026 à 22h53 : retrouver facilement toutes les idées, par catégorie.
    ② CONTEXTE D'APPEL — `main` (commande `liste`) ; les épreuves.
    ③ ENTRÉE — `lignes` ; `stations` : {numéro : station} ; `verdicts_lus` : vrai si les verdicts ont été lus ;
      `demandee` : le nom d'une catégorie, ou None pour toutes.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le texte (il commence par « REFUS » si le nom demandé n'existe pas) et la liste des numéros
      qu'on n'a pas su ranger (sans catégorie admise) ou situer (étape inconnue).
      [rend: 2]
    ⑥ TRAITEMENT — ① ranger chaque ligne par `categorie_de_la_ligne` · ② en tête : le total, le compte par étape, le compte
      par catégorie avec ses étapes, les lignes non affichées · ③ chaque catégorie, dans l'ordre du contrat, puis
      « logique inconnue » ; avec `demandee`, elle seule (les répétitions et les hors sujet se demandent ainsi).
    ⑦ UNITÉ — Des idées différentes (ni répétition, ni hors sujet).
    ⑧ POURQUOI — Une ligne que la liste ne sait pas ranger est nommée en tête : cachée, elle serait perdue sans bruit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    affichees = list(C.CATEGORIES_DU_CATALOGUE) + [C.CATEGORIE_INCONNUE]
    rangees = {nom: [] for nom in affichees + [C.CATEGORIE_REPETITION, C.CATEGORIE_HORS_SUJET, None]}
    for l in lignes:
        rangees[categorie_de_la_ligne(l)[0]].append(l)

    if demandee is not None:
        noms = {texte_normalise(n): n for n in rangees if n}
        nom = noms.get(texte_normalise(demandee))
        if nom is None:
            return "REFUS : « %s » n'est pas une catégorie. Les noms : %s" % (demandee, " · ".join(noms.values())), []
        choisies = [nom]
    else:
        choisies = affichees
    idees = [l for n in affichees for l in rangees[n]]
    perdues = [l["numero"] for l in rangees[None]] + [l["numero"] for l in idees
                                                      if stations.get(l["numero"], INCONNUE) == INCONNUE]
    t = ["# CATALOGUE DES STRATÉGIES, PAR CATÉGORIE", "",
         "**%d idées différentes connues.** Simulation uniquement. Une idée connue n'est pas une stratégie qui gagne." %
         len(idees), "", "**Par étape** : " + compte_par_etape(idees, stations), ""]
    if perdues:
        t += ["**À RÉPARER, ligne sans catégorie admise ou sans étape** : " + ", ".join(perdues), ""]
    if not verdicts_lus:
        t += ["**VERDICTS DU JUGE NON LUS** : une idée jugée ou réfutée par le juge paraît ici « Laboratoire ».", ""]
    if demandee is None:
        t += ["**Par catégorie**", ""]
        for i, n in enumerate(affichees, 1):
            rang = "%d. " % i if n in C.CATEGORIES_DU_CATALOGUE else ""
            t.append("- %s%s : **%d** (%s)" % (rang, n[0].upper() + n[1:], len(rangees[n]),
                                                 compte_par_etape(rangees[n], stations) or "vide"))
        t += ["", "**Les étapes** : *Idée*, jamais essayée à notre connaissance · *À refaire*, essayée "
              "autrefois, sans résultat valable aujourd'hui · *En attente d'une donnée*, le juge ne "
              "reçoit pas une donnée nécessaire (nous l'avons parfois, mais pas branchée) · *Laboratoire*, une fiche existe, "
              "le juge n'a pas rendu de verdict final · *Jugée* · *En service*, jouée chaque soir en simulation · *Écartée*, "
              "réfutée ou archivée ; « essai du passé » : par une étude d'avant le juge, et pour la seule version essayée.", "",
              "Non affichées : %d répétitions et %d lignes hors sujet (façon de vendre, taille de la mise, méthode)." % (
                  len(rangees[C.CATEGORIE_REPETITION]), len(rangees[C.CATEGORIE_HORS_SUJET])), ""]
    for n in choisies:
        titre = n[0].upper() + n[1:]
        if n in C.CATEGORIES_DU_CATALOGUE:
            titre = "%d. %s" % (affichees.index(n) + 1, titre)
        t += ["## %s (%d)" % (titre, len(rangees[n]))]
        if n in C.CATEGORIES_DU_CATALOGUE:
            t += ["*%s*" % (C.CATEGORIES_DU_CATALOGUE[n][0].upper() + C.CATEGORIES_DU_CATALOGUE[n][1:])]
        t += [""]
        for l in rangees[n]:
            precision = categorie_de_la_ligne(l)[1]
            t += [deux_lignes_de_l_idee(l, stations.get(l["numero"])) + (
                "  \n→ %s : %s" % (n, precision) if precision else ""), ""]
    return "\n".join(t).rstrip(), perdues


def films_hors_du_catalogue(racine, lignes):
    """Nomme les idées de vidéo rangées « 1 stratégie » qu'aucune ligne du catalogue ne cite.

    ① RÔLE — Qu'une vidéo livrée ne puisse plus rester hors du catalogue sans que cela se voie.
    ② CONTEXTE D'APPEL — `main`, sauf pour `liste` ; les épreuves.
    ③ ENTRÉE — `racine` ; `lignes` : le catalogue.
    ④ CONDITIONS D'ENTRÉE — Le tableau des films existe et porte les colonnes `id` et `case`.
    ⑤ SORTIE — UNE valeur : la liste des défauts, un par vidéo. Exemple réel : le 23-12-2026, huit vidéos sur dix-sept,
      dont I94.
      [rend: 1]
    ⑥ TRAITEMENT — Ranger chaque case par FABRIQUER_LA_LISTE_DES_IDEES_PAR_USAGE.classer (la seule lecture de la case,
      R-708) ; garder celles qui portent « 1 » ; chercher leur référence VIDEO.
    ⑦ UNITÉ — Des idées de vidéo.
    ⑧ POURQUOI — Question de Jean-Luc, 23-12-2026 à 23h12 : « les vidéos qui ont été livrées, elles sont déjà dans le
      catalogue des stratégies ? T'as vérifié ? » : la réponse était non pour huit d'entre elles, et rien ne le disait.
    ⑨ CE QUI CLOCHE — Une vidéo rangée ailleurs que « 1 stratégie » n'est pas réclamée, même si elle porte une idée
      d'achat (I14, I52… sont au catalogue par le relevé du 23-12-2026).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève OSError si le tableau manque, ValueError s'il n'a pas ses colonnes.
      [sort: non]
    """
    import FABRIQUER_LA_LISTE_DES_IDEES_PAR_USAGE as F
    cites = {v for l in lignes for s, v in references_de_la_ligne(l) if s == "VIDEO"}
    with open(os.path.join(racine, TABLEAU_DES_FILMS), encoding="utf-8", newline="") as fh:
        films = csv.DictReader(fh, delimiter=";")
        if not {"id", "case"} <= set(films.fieldnames or ()):
            raise ValueError("tableau des films sans colonne id ou case : %s" % TABLEAU_DES_FILMS)
        return ["VIDÉO HORS DU CATALOGUE : %s est rangée « 1 stratégie », aucune ligne ne la cite — `ajouter-video %s`, "
                "avec sa catégorie, ou « %s : C-nn » si l'idée y est déjà" % (r["id"], r["id"], C.CATEGORIE_REPETITION)
                for r in films if "1" in F.classer(r["case"] or "") and (r["id"] or "").strip() not in cites]


def prochain_numero(lignes):
    """Rend le numéro C-nn qui suit le plus grand du catalogue.

    ① RÔLE — Numéroter par programme (une numérotation à la main a donné un A-630 en double, plan V3 lot L8).
    ② CONTEXTE D'APPEL — `ajouter_une_idee` ; le programme d'absorption.
    ③ ENTRÉE — `lignes`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « C-<n+1> » (deux chiffres au moins).
      [rend: 1]
    ⑥ TRAITEMENT — Le plus grand n des numéros de forme C-nn, plus un ; C-01 si aucun.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un numéro n'est jamais réutilisé, même si l'idée est réfutée (R-512 ①).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    nombres = [int(m.group(1)) for m in (FORME_DU_NUMERO.match(l.get("numero", "")) for l in lignes) if m]
    return "C-%02d" % ((max(nombres) if nombres else 0) + 1)


def aujourd_hui():
    """Rend la date du jour à Paris, AAAA-MM-JJ.

    ① RÔLE — La date d'inscription au catalogue.
    ② CONTEXTE D'APPEL — `ajouter_une_idee`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte de la date.
      [rend: 1]
    ⑥ TRAITEMENT — Horloge de la machine, fuseau Europe/Paris.
    ⑦ UNITÉ — Un jour.
    ⑧ POURQUOI — L'heure se lit, elle ne se devine pas (instructions, § 4).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit l'horloge.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return datetime.now(PARIS).strftime("%Y-%m-%d")


def references_deja_cataloguees(lignes):
    """Rend {« SORTE:valeur » : numéro} pour toutes les références des idées déjà au catalogue, hors FICHE.

    ① RÔLE — Le relevé qui permet de refuser une idée déjà cataloguée (n°24 : « doublon signalé »).
    ② CONTEXTE D'APPEL — `ajouter_une_idee`.
    ③ ENTRÉE — `lignes` : les lignes du catalogue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire. Exemple réel : « VIDEO:I37 » → « C-102 ».
      [rend: 1]
    ⑥ TRAITEMENT — Lire chaque ligne par `references_de_la_ligne` ; garder la première idée qui porte la référence.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une même ligne de source, un même film, une même ligne d'inventaire ne font qu'une idée. Les FICHE
      sont exclues : une même fiche sous deux idées est seulement signalée (`controler_le_catalogue`).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    deja = {}
    for l in lignes:
        for s, v in references_de_la_ligne(l):
            if s not in REFERENCES_PARTAGEABLES:
                deja.setdefault("%s:%s" % (s, v), l["numero"])
    return deja


def ajouter_une_idee(racine, idee, phrase, categorie, source, references, donnees=None, moment=None, type_=None,
                     date=None):
    """Ajoute UNE idée en fin de catalogue, numérotée par le programme.

    ① RÔLE — Le geste d'entrée d'une idée nouvelle (station ①), pour toute source.
    ② CONTEXTE D'APPEL — `main` (commandes `ajouter` et `ajouter-video`) ; les épreuves.
    ③ ENTRÉE — `racine` ; `idee`, `phrase` (la phrase simple), `categorie`, `source` : textes ; `references` : liste de
      « SORTE:valeur » ; `donnees`, `moment`, `type_` : la case, ou None → « VIDE — à traduire en cases… » ; `date` :
      None → aujourd'hui à Paris.
    ④ CONDITIONS D'ENTRÉE — Le catalogue existe et se lit.
    ⑤ SORTIE — DEUX valeurs : le numéro donné (None si refusé) et la liste des refus.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire le catalogue et le registre des stratégies · ② former la ligne avec le prochain numéro ·
      ③ `fautes_d_une_ligne`, `fautes_des_repetitions` · ④ refuser une référence déjà portée par une autre idée (doublon) ·
      ⑤ ajouter la ligne en fin de fichier.
    ⑦ UNITÉ — Une idée.
    ⑧ POURQUOI — A-605 (Jean-Luc, 22-10-2026) : « le dépôt des idées, on met toutes les idées qu'on veut » — aucune
      idée n'est refusée pour son fond ; seules une forme fausse et une référence déjà cataloguée le sont.
    ⑨ CE QUI CLOCHE — Le doublon de sens n'est pas vu (voir le ⑨ du programme).
    ⑩ EFFET — Ajoute une ligne au catalogue.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    chemin = chemin_du_catalogue(racine)
    lignes, defauts = lire_le_catalogue(chemin)
    if defauts:
        return None, defauts
    fiches = C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))
    vide = C.PREFIXE_D_UNE_CASE_VIDE + MOTIF_A_TRADUIRE
    ligne = {"numero": prochain_numero(lignes), "idee": " ".join((idee or "").split()),
             "phrase_simple": " ".join((phrase or "").split()), "categorie": " ".join((categorie or "").split()),
             "source": " ".join((source or "").split()), "date": date or aujourd_hui(),
             "donnees": donnees or vide, "moment_d_achat": moment or vide, "type": type_ or vide,
             "references": SEPARATEUR_DES_REFERENCES.join(references)}
    refus = fautes_d_une_ligne(ligne, set(fiches)) + fautes_des_repetitions(lignes + [ligne])
    deja = references_deja_cataloguees(lignes)
    for s, v in references_de_la_ligne(ligne):
        if s != "FICHE" and "%s:%s" % (s, v) in deja:
            refus.append("référence %s:%s déjà cataloguée sous %s — doublon refusé" % (s, v, deja["%s:%s" % (s, v)]))
    if refus:
        return None, refus
    with open(chemin, "a", encoding="utf-8", newline="") as fh:
        fh.write(texte_d_une_ligne(ligne))
    return ligne["numero"], []


def reclasser_une_idee(racine, numero, categorie, raison, date=None):
    """Change la catégorie d'UNE idée et garde l'ancienne dans ses références.

    ① RÔLE — Finir le classement des « logique inconnue » et corriger une catégorie fausse, sans perdre la trace.
    ② CONTEXTE D'APPEL — `main` (commande `reclasser`) ; les épreuves.
    ③ ENTRÉE — `racine` ; `numero` : « C-nn » ; `categorie` : la nouvelle case ; `raison` : pourquoi ; `date` : None →
      aujourd'hui à Paris.
    ④ CONDITIONS D'ENTRÉE — Le catalogue existe et se lit.
    ⑤ SORTIE — DEUX valeurs : l'ancienne catégorie (None si refusé) et la liste des refus.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire · ② refuser : numéro absent, raison vide ou qui porte le séparateur des références, catégorie
      hors liste ou inchangée, répétition qui ne renvoie plus à une idée affichée · ③ remplacer la case, ajouter la
      référence « RECLASSEMENT:<date> — avant : <ancienne> — <raison> » · ④ écrire à côté, puis remplacer le fichier.
    ⑦ UNITÉ — Une idée.
    ⑧ POURQUOI — Le classement est un jugement, donc corrigeable ; sans l'ancienne valeur, sa date et sa raison, on ne
      saurait plus pourquoi une idée a changé de place. L'écriture à côté évite un catalogue à moitié écrit.
    ⑨ CE QUI CLOCHE — Ne juge pas si la nouvelle catégorie est juste.
    ⑩ EFFET — Réécrit le catalogue, une seule ligne changée.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    chemin = chemin_du_catalogue(racine)
    lignes, defauts = lire_le_catalogue(chemin)
    if defauts:
        return None, defauts
    cible = next((l for l in lignes if l["numero"] == numero), None)
    if cible is None:
        return None, ["%s n'est pas au catalogue" % (numero or "numéro manquant")]
    ancienne = cible["categorie"]
    nouvelle, raison = " ".join((categorie or "").split()), " ".join((raison or "").split())
    refus = []
    if not raison or SEPARATEUR_DES_REFERENCES.strip() in raison:
        refus.append("raison vide, ou qui contient « | »")
    if categorie_de_la_ligne({"categorie": nouvelle})[0] is None:
        refus.append("categorie : « %s » hors de la liste" % nouvelle)
    if nouvelle == ancienne:
        refus.append("%s porte déjà « %s »" % (numero, ancienne))
    cible["categorie"] = nouvelle
    cible["references"] += "%sRECLASSEMENT:%s — avant : %s — %s" % (
        SEPARATEUR_DES_REFERENCES, date or aujourd_hui(), ancienne or "vide", raison)
    refus += fautes_des_repetitions(lignes)
    if refus:
        return None, refus
    remplacer_le_catalogue(chemin, lignes)
    return ancienne, []


def remplacer_le_catalogue(chemin, lignes):
    """Écrit le catalogue entier à côté, puis le met à la place de l'ancien.

    ① RÔLE — L'écriture commune à `reclasser_une_idee` et `relier_une_strategie` (R-708).
    ② CONTEXTE D'APPEL — Ces deux fonctions, tous contrôles passés.
    ③ ENTRÉE — `chemin` : le catalogue ; `lignes` : toutes ses lignes.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — Effacer un essai resté là, écrire à côté, remplacer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'écriture à côté évite un catalogue à moitié écrit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Remplace le catalogue.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    provisoire = chemin + ".provisoire"
    if os.path.exists(provisoire):
        os.remove(provisoire)
    ecrire_un_catalogue_neuf(provisoire, lignes)
    os.replace(provisoire, chemin)


def relier_une_strategie(racine, numero, strategie):
    """Écrit au catalogue de quelle idée vient une stratégie du registre : référence « FICHE:<identifiant> ».

    ① RÔLE — Relier une stratégie neuve à une idée DÉJÀ au catalogue.
    ② CONTEXTE D'APPEL — `main` (commande `relier`) ; les épreuves.
    ③ ENTRÉE — `racine` ; `numero` : « C-nn » ; `strategie` : l'identifiant au registre des stratégies.
    ④ CONDITIONS D'ENTRÉE — Le catalogue existe et se lit ; la stratégie est déjà inscrite au registre.
    ⑤ SORTIE — UNE valeur : la liste des refus, vide si c'est écrit.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire · ② refuser : numéro absent, stratégie absente du registre, ou déjà reliée à une idée,
      idée dont une case n'est pas jouable (`saut_de_station`) · ③ ajouter la référence · ④ `remplacer_le_catalogue`.
    ⑦ UNITÉ — Un lien.
    ⑧ POURQUOI — Le lancement d'un test cherche la fiche de l'idée par ce lien (Jean-Luc, 26-12-2026). Jusqu'ici, il ne
      s'écrivait qu'en ajoutant une ligne : l'idée changeait de numéro, et sa fiche se perdait.
    ⑨ CE QUI CLOCHE — Ne juge pas si la stratégie joue vraiment cette idée.
    ⑩ EFFET — Réécrit le catalogue, une seule ligne changée.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    chemin = chemin_du_catalogue(racine)
    lignes, defauts = lire_le_catalogue(chemin)
    if defauts:
        return defauts
    refus = []
    cible = next((l for l in lignes if l["numero"] == numero), None)
    if cible is None:
        refus.append("%s n'est pas au catalogue" % (numero or "numéro manquant"))
    if strategie not in C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES)):
        refus.append("%s n'est pas au registre des stratégies" % (strategie or "stratégie manquante"))
    refus += ["%s est déjà reliée à %s" % (strategie, l["numero"]) for l in lignes if strategie in fiches_de_l_idee(l)]
    if cible is not None:
        refus += ["%s dit une chose que le juge ne joue pas : %s ; corriger d'abord cette case du catalogue" % (numero, x)
                  for x in saut_de_station(cible, EN_FICHE)]
    if refus:
        return refus
    cible["references"] += "%sFICHE:%s" % (SEPARATEUR_DES_REFERENCES, strategie)
    remplacer_le_catalogue(chemin, lignes)
    return []


def idee_d_un_film(racine, ident):
    """Lit au tableau des films l'idée Ixx et la rend prête à ajouter, si sa case est « 1 stratégie ».

    ① RÔLE — Le passage décidé du circuit des films vers le catalogue (etudes/IDEES_VIDEOS_INSTAGRAM/LISEZ_MOI.md,
      § 3 : la case « 1 stratégie » dit quoi acheter) ; le circuit des films n'est pas changé.
    ② CONTEXTE D'APPEL — `main` (commande `ajouter-video`) ; les épreuves.
    ③ ENTRÉE — `racine` ; `ident` : « I83 ».
    ④ CONDITIONS D'ENTRÉE — Le tableau existe (séparateur « ; »).
    ⑤ SORTIE — DEUX valeurs : (idee, source, references) ou None, et le refus éventuel (texte, vide si accepté).
      [rend: 2]
    ⑥ TRAITEMENT — ① trouver la ligne `id` · ② ranger sa case par FABRIQUER_LA_LISTE_DES_IDEES_PAR_USAGE.classer (la
      seule lecture de la case, R-708) ; refuser si « 1 » n'y est pas · ③ idée = `idee_en_clair` ; source = producteur
      et vidéo ; référence VIDEO:Ixx.
    ⑦ UNITÉ — Une idée.
    ⑧ POURQUOI — Les films de Jean-Luc arrivent par ce tableau ; il reste la source unique des films.
    ⑨ CE QUI CLOCHE — Les cases données / moment / type restent « VIDE — à traduire » : la traduction est humaine
      (n°24) ; la phrase simple est donnée par le Chat sur la ligne de commande.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import FABRIQUER_LA_LISTE_DES_IDEES_PAR_USAGE as F
    chemin = os.path.join(racine, TABLEAU_DES_FILMS)
    if not os.path.isfile(chemin):
        return None, "tableau des films introuvable : %s" % chemin
    with open(chemin, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            if (r.get("id") or "").strip() == ident:
                if "1" not in F.classer(r.get("case") or ""):
                    return None, "%s : case « %s » — pas « 1 stratégie », l'idée ne va pas au catalogue" % (
                        ident, r.get("case"))
                source = "film : %s — %s" % (" ".join((r.get("producteur") or "").split()),
                                             " ".join((r.get("video") or "").split()))
                return (r.get("idee_en_clair") or "", source, ["VIDEO:%s" % ident]), ""
    return None, "%s absent du tableau des films" % ident


def main(argv=None):
    """Lance la commande demandée ; voir l'en-tête du programme pour les codes de sortie.

    ① RÔLE — Le point d'entrée.
    ② CONTEXTE D'APPEL — La ligne de commande ; les épreuves.
    ③ ENTRÉE — `argv` : la liste des arguments (None : sys.argv).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code de sortie (0, 1, 2 ou 3).
      [rend: 1]
    ⑥ TRAITEMENT — ① ajouts, reclassement et lien : écrire, puis contrôler tout le catalogue · ② lire catalogue,
      fiches, table de R-513 (code 2 si l'un manque) · ③ verdicts (sauf option ; non lus → code 3 au mieux) · ④ contrôler · ⑤ `liste` :
      afficher la liste et rendre ; sinon afficher les défauts, les signalements, le relevé, et rendre.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran ; ajoute une ligne pour les commandes d'ajout, en change une pour `reclasser` et `relier`.
    ⑪ TERMINAISON — Rend la main ; `lire_le_registre` peut ne pas revenir (réseau).
      [sort: non]
    """
    p = argparse.ArgumentParser(description="Le catalogue des idées de stratégie (R-512 ①, n°24).")
    p.add_argument("racine")
    p.add_argument("commande", choices=("liste", "controler", "etats", "ajouter", "ajouter-video", "reclasser", "relier"))
    p.add_argument("ident", nargs="?", help="ajouter-video : l'identifiant Ixx ; reclasser, relier : le numéro C-nn")
    p.add_argument("strategie", nargs="?", help="relier : l'identifiant de la stratégie au registre")
    p.add_argument("--raison", help="reclasser : pourquoi (obligatoire, gardé au catalogue)")
    p.add_argument("--idee")
    p.add_argument("--phrase", help="l'idée en une phrase simple (obligatoire pour un ajout)")
    p.add_argument("--categorie", help="ajout : la catégorie de l'idée (obligatoire) ; liste : la seule à montrer")
    p.add_argument("--source")
    p.add_argument("--reference", action="append", default=[])
    p.add_argument("--donnees")
    p.add_argument("--moment")
    p.add_argument("--type")
    p.add_argument("--sans-registre-des-essais", action="store_true")
    a = p.parse_args(argv)
    racine = a.racine
    if a.commande == "relier":
        refus = relier_une_strategie(racine, a.ident, a.strategie)
        if refus:
            for r in refus:
                print("  REFUS : " + r)
            return 2
        print("  RELIÉE : %s à %s" % (a.strategie, a.ident))
    if a.commande == "reclasser":
        ancienne, refus = reclasser_une_idee(racine, a.ident, a.categorie, a.raison)
        if refus:
            for r in refus:
                print("  REFUS : " + r)
            return 2
        print("  RECLASSÉE : %s, de « %s » à « %s »" % (a.ident, ancienne, a.categorie))
    if a.commande in ("ajouter", "ajouter-video"):
        if a.commande == "ajouter-video":
            prete, refus = idee_d_un_film(racine, a.ident or "")
            if prete is None:
                print("  REFUS : " + refus)
                return 2
            idee, source, refs = prete
            num, refus = ajouter_une_idee(racine, idee, a.phrase, a.categorie, source, refs)
        else:
            num, refus = ajouter_une_idee(racine, a.idee, a.phrase, a.categorie, a.source, a.reference, a.donnees,
                                          a.moment, a.type)
        if num is None:
            for r in refus:
                print("  REFUS : " + r)
            return 2
        print("  AJOUTÉE : %s" % num)
    lignes, defauts_de_lecture = lire_le_catalogue(chemin_du_catalogue(racine))
    if defauts_de_lecture:
        for d in defauts_de_lecture:
            print("  ILLISIBLE : " + d)
        return 2
    try:
        fiches = C.fiches_du_registre(os.path.join(racine, C.REGISTRE_DES_STRATEGIES))
        table = table_des_stations_de_r513(racine)
    except (OSError, ValueError) as e:
        print("  ILLISIBLE : %s" % e)
        return 2
    if not table:
        print("  ILLISIBLE : table de R-513 introuvable au REGISTRE")
        return 2
    verdicts, raison = None, "option --sans-registre-des-essais"
    if not a.sans_registre_des_essais:
        import TENIR_LE_REGISTRE_DES_ESSAIS as TR
        entrees, defauts_tr = TR.lire_le_registre(racine)
        if defauts_tr:
            raison = defauts_tr[0]
        else:
            verdicts, raison = verdicts_par_fiche(entrees), ""
    defauts, signaux, stations = controler_le_catalogue(lignes, fiches, table, verdicts)
    if a.commande == "liste":
        texte, caches = liste_par_categorie(lignes, stations, verdicts is not None, a.categorie)
        print(texte)
        if texte.startswith("REFUS"):
            return 2
        return 1 if caches else (3 if verdicts is None else 0)
    if a.commande == "etats":
        for l in lignes:
            print("%s\t%s\t%s" % (l["numero"], stations[l["numero"]], l["phrase_simple"][:110]))
    try:
        defauts += films_hors_du_catalogue(racine, lignes)
    except (OSError, ValueError) as e:
        print("  ILLISIBLE : %s" % e)
        return 2
    for d in defauts:
        print("  DÉFAUT : " + d)
    for s in signaux:
        print("  SIGNALÉ : " + s)
    if verdicts is None:
        print("  NON LU : verdicts du registre des essais (%s) — « jugée » et « réfutée » non déduites" % raison)
    print(releve(lignes, stations, verdicts is not None))
    if defauts:
        return 1
    return 3 if verdicts is None else 0


if __name__ == "__main__":
    sys.exit(main())
