#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py — Jeu 10-12-2026 (Paris). EN ESSAI · épreuve. Simulation uniquement :
aucun ordre réel, jamais.

LE SENS EN TÊTE. Décision de Jean-Luc du Jeu 10-12-2026 à 18h44 (BACKLOG A-1380, réponse « 1 » à « Que ferait un
expert ? ») : avant le premier verdict réel, « la TAILLE RÉELLE » (point ②) — le juge n'a jamais tourné à la taille
d'une vraie stratégie (environ 2 450 versions pour IND-001, plus de 30 groupes d'ONC, A-1173) ; « on fait donc une
RÉPÉTITION À BLANC sur les seuls 70 % d'IND-001 (vraies versions, vrai N, aucun regard sur les 30 %) ». Les 30 % ne se
regardent qu'UNE fois : les lire ici serait une faute irréversible.
LA MÉTHODE : un MONDE ARRÊTÉ À LA FRONTIÈRE. Dans une copie jetable, toute entrée (ligne de texte, enregistrement
JSON) qui porte une valeur datée des années d'examen, ou entièrement datée du premier jour d'examen ou après, est
retirée de TOUT fichier non-code, quel que soit son nom, son format ou le nom de sa colonne (PA-2 bis du 11-12-2026,
`date_d_une_valeur`, `a_retirer`) ; un binaire, qu'on ne sait pas juger, est retiré de la copie. Une fiche JUMELLE (« RAB-IND-001-RETEST » : la dernière ligne d'IND-001-RETEST, même signal, même tableau
validé de 3 150 versions) déclare la période 2000-01-03 → veille de la frontière. La VRAIE moulinette la découpe
elle-même en un PSEUDO-APPRENTISSAGE (70 % des 70 %) et un PSEUDO-EXAMEN (le reste), et le juge s'exerce à sa vraie
taille sans qu'aucune séance des 30 % réels existe sur la machine jouée.
LA PREUVE : un crochet d'audit (tests/outils/GARDE_DES_LECTURES_sitecustomize.py) note tout fichier ouvert par chaque
processus Python de la chaîne ; la GARDE DES LECTURES rougit si un fichier lu porte une valeur datée des années
d'examen, si un fichier lu est injugeable, si une donnée est lue hors de la copie, ou si un processus Python est lancé hors d'atteinte du crochet (-I, -E, -S) ; elle rend CONTRÔLE
IMPOSSIBLE si le processus JOUER_LES_VERSIONS n'a rien noté. La GARDE DES PRODUITS rougit si une date des produits
dépasse la frontière, ou si une série dépasse la pseudo-frontière.

USAGE
  python3 -B tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py tranche <copie> <k> <N>
      (GitHub, famille « RepAB » de tests/LANCEMENT_DES_EPREUVES.json) : prépare le monde arrêté dans <copie> (une
      copie SANS .git, modifiée sur place), joue la tranche k/N de la fiche jumelle par
      `DECOUPER_LA_MOULINETTE.py tranche`, imprime le bloc, puis les deux gardes.
  python3 -B tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py mesurer <racine> <N> <SORTIE.txt> […]
      (au centre) : copie neuve de <racine> préparée de même, ⓪ ① par l'enchaîneur, « rassembler » des blocs,
      ② assembler, ③ trier,
      puis LES MESURES DU JUGE À CETTE TAILLE (voir `mesurer`).
  python3 -B tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py mesurer-une-tranche <copie> <k>
      (à la main, la PETITE TRANCHE : sur la copie où « tranche » vient de jouer k) : les mêmes mesures, sous la garde,
      sur les seules versions de la tranche, toutes prises pour envoyées (aucun tri : un ESSAI de l'outillage, pas
      une mesure de la taille réelle).
  python3 -B tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py <racine> [--saboter]
      les épreuves des gardes et de la préparation, avec leurs sabotages (R-731) ; sans « --saboter », la même chose
      (forme de lancement des épreuves de tests/ par la certification : la racine seule).

① RÔLE — Mesurer ce que le juge rendrait à la taille réelle d'IND-001 (N, branche ONC ou repli Bonferroni, nombre de
  groupes, k, barre de chaque contrôle, contrôle 1 INCONNU ou non), sans lire une seule séance des 30 %.
② CONTEXTE D'APPEL — Sur GitHub (épreuve longue « RepAB », une machine par tranche) ; au centre pour « mesurer » ; à la
  main pour « --saboter ».
③ ENTRÉE — La ligne de commande (USAGE).
④ CONDITIONS D'ENTRÉE — <copie> sans .git ; la racine porte la fiche IND-001-RETEST, sa déclaration datée et son
  tableau validé donnees/combinatoires/VARIABLES_DE_DECLINAISON_IND-001-RETEST_E01.csv.
⑤ SORTIE — UNE valeur, le code : 0 tenu (gardes vertes, mesure rendue) · 1 une garde ROUGE, ou un sabotage qui ne mord
  pas · 2 CONTRÔLE IMPOSSIBLE (R-734 : préparation, tranche ou mesure qui n'a pas pu tourner).
  [rend: 1]
⑥ TRAITEMENT — Voir `main`.
⑦ UNITÉ — Dates AAAA-MM-JJ ; secondes ; probabilités en fractions.
⑧ POURQUOI — A-1380 ② (Jean-Luc, 10-12-2026, 18h44, « 1 » à « Que ferait un expert ? », après la revue de quatre
  experts neufs unanimes : « le juge n'est pas encore prêt pour une stratégie réelle ») : le juge n'a été éprouvé
  qu'au banc, à moins de 100 versions par idée ; une vraie stratégie en a environ 2 450 à 3 150 et dépasse le plafond de
  30 groupes d'ONC (A-1173) ; on ne sait pas ce qu'il rend à cette taille ; un banc à cette taille coûterait 60 à 360 h
  de machine (estimation non mesurée) ; d'où la répétition sur les seuls 70 % d'IND-001, « vraies versions, vrai N,
  aucun regard sur les 30 % ». L'ordre d'A-1380 : mesurer (① tricheurs, ② cette taille), réparer ce qui est prouvé faux
  (③ contrôle 2, ④ contrôle 1 INCONNU), puis Jean-Luc décide sur chiffres d'ouvrir ou non les 30 % ; « les 30 % ne se
  regardent qu'UNE fois ; les gâcher coûte plus que d'attendre ». Pour REMETTRE EN CAUSE cette répétition : la coupure
  (frontière lue, reculée par programme), la fiche jumelle et la garde sont les trois choix ; chacun est dans sa
  fonction, avec sa mesure. R-708 : chaque mesure est demandée à la fonction du circuit qui la porte ; R-734 ; R-731.
⑨ CE QUI CLOCHE — ① Les TYPES DE MARCHÉ des 70 % ont été calculés en 2026 sur l'indice entier (sommets et creux
  postérieurs) : la garde prouve qu'aucune LIGNE du 2018-10-15 ou après n'est lue, pas qu'aucune information dérivée
  des 30 % n'est présente dans les lignes antérieures (cela vaut aussi pour le vrai juge). ② Les versions ENVOYÉES sont
  celles retenues au tri (③) ; le juge de la chaîne (④), J1PREP et la porte (regard unique) ne sont pas joués.
  ③ k se compte avec un registre des essais VIDE (aucune autre stratégie jugée : le cas du 10-12-2026). ④ La garde
  des lectures juge le contenu d'un CSV À LA FIN du jeu : un fichier lu puis réécrit est jugé sur sa forme finale.
⑩ EFFET — Modifie <copie> (tranche) ; écrit sous un dossier temporaire (mesurer, --saboter), effacé à la fin.
⑪ TERMINAISON — Chaque programme lancé est borné (DELAIS). Rend la main. [sort: oui — code]
"""
import csv
import datetime
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zoneinfo

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL  # noqa: E402 — LA saisie des fiches factices (R-708)

PARIS = zoneinfo.ZoneInfo("Europe/Paris")
# LA VRAIE STRATÉGIE, son essai, et la fiche JUMELLE de la répétition (jamais au registre de main)
MODELE = "IND-001-RETEST"
ESSAI = "E01"
SID = "RAB-IND-001-RETEST"
CROCHET = os.path.join(ICI, "outils", "GARDE_DES_LECTURES_sitecustomize.py")
VARIABLE_DU_JOURNAL = "GARDE_DES_LECTURES_JOURNAL"
DECOUPER = os.path.join("programmes", "DECOUPER_LA_MOULINETTE.py")
ENCH = os.path.join("programmes", "ENCHAINER_LA_MOULINETTE.py")
# le programme dont le journal DOIT porter la ligne DEBUT : le jeu des versions, celui qui lit les cours
LECTEUR_EXIGE = "JOUER_LES_VERSIONS.py"
# DÉLAIS (secondes) : la tranche est bornée au-dessus du délai de l'enchaîneur (DECOUPER le borne déjà) ; 300 s les
# étapes courtes (préparer, décliner, rassembler, trier, comme l'enchaîneur)
DELAIS = {"tranche": 19000, "court": 900}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# les drapeaux qui empêchent Python d'importer sitecustomize par PYTHONPATH (-I isole, -E ignore l'environnement,
# -S n'importe pas `site`) : un processus lancé ainsi lirait sans être vu
DRAPEAUX_AVEUGLES = ("-I", "-E", "-S")
# la coupure du monde arrêté recule au plus ce nombre de fois (une opération sur titre au facteur non mesurable par
# tour, `operations_sans_facteur`) ; au-delà : CONTRÔLE IMPOSSIBLE plutôt qu'un monde rétréci sans fin
TOURS_DE_LA_COUPURE = 5
# le figé des types de marché du monde arrêté, écrit dans la copie seulement (`refiger_les_types`)
FIGE_DES_TYPES = "donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION_A_BLANC.csv"


class Impossible(Exception):
    """Une étape n'a pas pu tourner (R-734) : la répétition rend 2."""


# ═══════════════════════════════ LE MONDE ARRÊTÉ À LA FRONTIÈRE ═══════════════════════════════

def programmes_de(racine, *noms):
    """Charge des programmes de programmes/ de la racine (et met ce dossier en tête du chemin d'import).

    ① RÔLE — Appeler les VRAIES fonctions du circuit (R-708). ② CONTEXTE D'APPEL — partout. ③ ENTRÉE — la racine, des
    noms de module. ④ CONDITIONS D'ENTRÉE — les modules existent. ⑤ SORTIE — UNE valeur : la liste des modules.
    [rend: 1] ⑥ TRAITEMENT — sys.path ; import. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — un module déjà
    importé d'une autre racine reste celui-là : l'appelant n'emploie qu'une racine par processus. ⑩ EFFET — importe.
    ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    return [__import__(n) for n in noms]


def lire_la_frontiere(racine):
    """Rend (frontière, fin d'examen) d'IND-001-RETEST, lues dans SA déclaration datée.

    ① RÔLE — Ne jamais écrire la frontière à la main (R-728). ② CONTEXTE D'APPEL — `preparer_le_monde`, AVANT toute
    troncature. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — la déclaration porte `annees_d_examen` « début..fin ».
    ⑤ SORTIE — DEUX valeurs : les deux dates AAAA-MM-JJ. Exemple réel : (2018-10-15, 2023-12-29). [rend: 2]
    ⑥ TRAITEMENT — `CONTRATS_DES_FICHIERS.declaration_de_la_fiche(racine, MODELE, maintenant)` ; découpe « .. ».
    ⑦ UNITÉ — dates. ⑧ POURQUOI — la frontière est celle que le vrai regard emploiera. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    C, = programmes_de(racine, "CONTRATS_DES_FICHIERS")
    d = C.declaration_de_la_fiche(racine, MODELE, datetime.datetime.now(PARIS).isoformat(timespec="seconds"))
    ex = ((d or {}).get("annees_d_examen") or "").split("..")
    if len(ex) != 2 or not all(DATE.match(x.strip()) for x in ex):
        raise Impossible("années d'examen de %s illisibles : %r" % (MODELE, (d or {}).get("annees_d_examen")))
    return ex[0].strip(), ex[1].strip()


def colonne_date(entete):
    """Rend le rang de la colonne « date » d'un en-tête CSV, ou None.

    ① RÔLE — Trouver la colonne des séances d'un fichier de SÉRIES produit par la chaîne, et celle du témoin dans les
    épreuves. ② CONTEXTE D'APPEL — `garde_des_produits` (reconnaître un fichier de séries), `epreuves` (S10).
    ③ ENTRÉE — la liste des noms. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : l'entier ou None. [rend: 1]
    ⑥ TRAITEMENT — noms ôtés des blancs et en minuscules. ⑦ UNITÉ — —. ⑧ POURQUOI — le contrat
    SERIE_D_UNE_VERSION_ENVOYEE nomme sa colonne « date ». Depuis PA-2 bis (11-12-2026), ce N'EST PLUS la propriété
    qui désigne un fichier daté : c'est `date_d_une_valeur`, sur toutes les valeurs. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    noms = [(x or "").strip().lstrip("﻿").lower() for x in entete or []]
    return noms.index("date") if "date" in noms else None


# PA-2 bis (11-12-2026) — LA PROPRIÉTÉ « VALEUR DATÉE », écrite UNE fois et lue par la troncature ET par la garde
# (R-708 : deux implémentations d'une même chose divergent toujours).
# une date ISO AAAA-MM-JJ, seule dans la valeur, éventuellement suivie d'une heure (« T » ou un blanc, puis l'heure)
DATE_ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})(?:[T ][0-9:.,+\-Z ]*)?$")
# un mois ISO AAAA-MM, seul dans la valeur ; il compte pour son DERNIER jour (règle la plus stricte : octobre 2018
# contient des séances des années d'examen), écrit « AAAA-MM-31 » — une borne de comparaison, pas un jour du calendrier
MOIS_ISO = re.compile(r"^(\d{4})-(\d{2})$")
# un horodatage : un entier (secondes depuis le 1970-01-01 UTC) entre le 1990-01-01 (631152000) et le 2100-01-01
# (4102444800), ou le même en millisecondes (× 1000) ; c'est la forme des cours bruts de Yahoo (« timestamp » :
# 946886400 = 2000-01-03), vue au dépôt sous etudes/*/yahoo/bruts/ ; les deux plages ne se chevauchent pas
HORODATAGE_S = (631152000, 4102444800)
# un fichier plus gros que ceci n'est pas lu en entier : il est REFUSÉ (rouge à la garde, ImpossibleATronquer à la
# troncature), jamais laissé intact sans le dire (R-734) ; le plus gros fichier daté du dépôt, le témoin des 20 ans,
# pèse 27 571 960 octets (R-770 ①)
TAILLE_LISIBLE = 400 * 2 ** 20


class ContenuInjugeable(Exception):
    """Un fichier dont le contenu ne se lit ni en texte UTF-8 (CSV, prose) ni en JSON, même décompressé (R-734)."""


def date_d_une_valeur(v):
    """Rend la date (AAAA-MM-JJ) que porte UNE valeur, ou None.

    ① RÔLE — LA propriété qui dit qu'une valeur est datée, quel que soit le fichier, le format ou le nom de la colonne.
    ② CONTEXTE D'APPEL — `dates_d_une_ligne`, `entrees_d_un_json` (donc la troncature et la garde), les épreuves.
    ③ ENTRÉE — une valeur : texte (champ CSV, chaîne ou clé JSON) ou entier JSON.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la date en texte AAAA-MM-JJ, ou None. Exemples réels : « 2019-06-04 » →
      « 2019-06-04 » ; « 2026-10-21T08:00:00 » → « 2026-10-21 » ; « 1999-01 » (comext_mensuel.csv) → « 1999-01-31 » ;
      946886400 (cours brut Yahoo de FR.PA) → « 2000-01-03 » ; « 30.479500 » → None ; « 2000-01-03 -> 2018-05-11 »
      → None (une PÉRIODE n'est pas une date). [rend: 1]
    ⑥ TRAITEMENT — ① un booléen n'est pas daté · ② un texte ôté de ses blancs, guillemets et BOM : DATE_ISO (mois 1-12,
      jour 1-31) → ses dix premiers signes ; MOIS_ISO (mois 1-12, année 1900-2100) → « AAAA-MM-31 » ; que des
      chiffres (9, 10, 12 ou 13) → lu comme un entier · ③ un entier dans HORODATAGE_S (secondes) ou dans
      HORODATAGE_S × 1000 (millisecondes) → la date UTC.
    ⑦ UNITÉ — dates.
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026 sur PA-2, défauts 1 et 2 : la propriété était « une colonne nommée
      date », et 586 fichiers non-code du dépôt portaient des dates des années d'examen que la garde rendait « sans
      date », dont donnees/TABLE_DES_DIVIDENDES.csv (247 lignes 2018-10-15 → 2023-12-29, colonne date_detachement ;
      sa colonne cloture_source_veille est un cours de clôture des années d'examen) ; une date en clé JSON ou en
      horodatage numérique n'était pas vue. Décision appliquée (règle la plus stricte, préférence de Jean-Luc ; par le
      Chat le 11-12-2026, à confirmer par lui) : toute valeur qui SE LIT comme une date compte, quel que soit son nom.
      « Si je renomme un fichier ou une colonne, mon contrôle change-t-il d'avis ? » : non.
    ⑨ CE QUI CLOCHE — Une date ÉCRITE DANS UNE PHRASE (« le 2019-03-01, … », Markdown, notes) n'est pas une valeur :
      elle n'est pas vue (un champ CSV ou une chaîne JSON qui la contient entière avec d'autres mots non plus). Une
      date sous une autre forme (« 15/10/2018 », « 15-10-2018 ») n'est pas vue. Un entier de 9 à 13 chiffres qui n'est
      pas un horodatage (un montant en euros de 1 500 000 000, vu dans
      etudes/…/pilote_luxe_Sam_24-10-2026/donnees/comext_mensuel.csv, colonne valeur_eur) est lu comme une date : la
      ligne peut être retirée à tort (sur-détection, le sens strict). Consigné au BACKLOG.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if isinstance(v, bool):
        return None
    if isinstance(v, str):
        s = v.strip().strip('"').lstrip("﻿").strip()
        m = DATE_ISO.match(s)
        if m:
            return s[:10] if 1 <= int(m.group(2)) <= 12 and 1 <= int(m.group(3)) <= 31 else None
        m = MOIS_ISO.match(s)
        if m:
            return "%s-%s-31" % m.groups() if 1 <= int(m.group(2)) <= 12 and 1900 <= int(m.group(1)) <= 2100 else None
        if not (s.isdigit() and len(s) in (9, 10, 12, 13)):
            return None
        v = int(s)
    if not isinstance(v, int):
        return None
    for diviseur in (1, 1000):
        if HORODATAGE_S[0] * diviseur <= v < HORODATAGE_S[1] * diviseur:
            return datetime.datetime.fromtimestamp(v // diviseur, datetime.timezone.utc).date().isoformat()
    return None


def a_retirer(dates, coupure, fin):
    """Dit si une ENTRÉE (ligne de texte, enregistrement ou clé JSON) qui porte ces dates est retirée ENTIÈRE du monde
    arrêté ; l'autre moitié de LA règle est `a_vider`.

    ① RÔLE — LA règle de troncature, UNE pour tous les formats, avec `a_vider`. ② CONTEXTE D'APPEL —
    `tronquer_un_fichier`, `tronquer_le_json`. ③ ENTRÉE — la liste des dates de l'entrée (AAAA-MM-JJ), la coupure, la
    fin des années d'examen (non employée : la règle est « tout ≥ coupure », gardée dans la signature pour que
    l'appelant dise toujours la zone). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1]
    ⑥ TRAITEMENT — retirée si elle porte au moins une date et que TOUTES ses dates sont ≥ coupure. LA RÈGLE ENTIÈRE,
    pour tous les formats : AUCUNE VALEUR DATÉE DES ANNÉES D'EXAMEN NE RESTE DANS LE MONDE ARRÊTÉ, ET RIEN N'Y
    COMMENCE APRÈS LA COUPURE — l'entrée entière part si toutes ses dates sont ≥ coupure (`a_retirer`) ; sinon ses
    seules valeurs datées de [coupure, fin] sont vidées (`a_vider`). Pour une entrée à UNE date
    (une séance, une division, un dividende) : l'entrée part, exactement « tout ≥ coupure ».
    ⑦ UNITÉ — dates.
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026, défaut 4 : deux règles divergeaient (CSV : tout ≥ coupure ; JSON :
    seulement [coupure, fin], une entrée du 2024-06-10 restait). Décision « règle la plus stricte » (appliquée par le
    Chat le 11-12-2026, à confirmer par Jean-Luc) : toute ligne datée des années d'examen est une donnée des 30 %.
    MESURÉ le 11-12-2026 : retirer ENTIÈRE une entrée à cheval (une période ACCOR dans l'indice du 2000-01-03 au
    2020-09-18, donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv, et les périodes de noms d'IDENTITES_DES_SOCIETES.csv)
    a rendu la préparation IMPOSSIBLE (« identités : valeur(s) de l'univers sans aucun passage dans l'indice ['AC',
    'BVI', 'DSY', …] », FIGER_LE_MANQUE_DE_LA_COMPOSITION, code 2) : le monde arrêté perdait aussi la partie ANTÉRIEURE.
    Vider la seule date des années d'examen rend ce que le monde arrêté sait : ACCOR est dans l'indice depuis le 2000-01-03,
    sortie inconnue (« derniere_seance » vide, la forme de la table pour une société encore dans l'indice).
    ⑨ CE QUI CLOCHE — un TEXTE voisin peut encore porter l'information vidée (« preuve_sortie » d'ACCOR nomme le
    fichier 20200910_Communique_revision_annuelle_famille_cac.pdf) : une date dans une phrase ou un nom de fichier
    n'est pas une valeur (`date_d_une_valeur` ⑨). Consigné au BACKLOG.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return bool(dates) and min(dates) >= coupure


def a_vider(date, coupure, fin):
    """Dit si UNE valeur datée d'une entrée GARDÉE est vidée (la seconde moitié de LA règle, voir `a_retirer` ⑥).

    ① RÔLE — Retirer du monde arrêté une date des années d'examen portée par une entrée antérieure. ② CONTEXTE
    D'APPEL — `tronquer_un_fichier`, `tronquer_le_json`. ③ ENTRÉE — la date de la valeur (AAAA-MM-JJ ou None), la
    coupure, la fin des années d'examen. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1]
    ⑥ TRAITEMENT — coupure ≤ date ≤ fin. ⑦ UNITÉ — dates.
    ⑧ POURQUOI — `a_retirer` ⑧. Pourquoi PAS les dates d'APRÈS la fin d'examen : MESURÉ le 11-12-2026, vider aussi
    les dates ≥ coupure postérieures à l'examen vidait la colonne « le » (date de la décision, 2026) de
    donnees/NATURE_DES_TROUS.csv, et la préparation tombait (« nature des trous, ligne 2 : qui a décidé, et quand, n'est
    pas écrit », FIGER_LE_MANQUE_DE_LA_COMPOSITION, code 2) : une date de décision ou de relevé (2026) n'est pas une
    donnée des années d'examen ; la décision du 11-12-2026 vise « toute ligne datée des années d'examen ».
    ⑨ CE QUI CLOCHE — une valeur postérieure à l'examen peut porter une information DÉRIVÉE des 30 % :
    « couverte_jusqu_au » = 2026-10-21 (donnees/TABLE_DES_DIVIDENDES.csv) dit, pour une ligne de 2005, que la source
    couvre les années d'examen ; une période ouverte en 2000 et close en 2025 dit que la société était dans l'indice
    pendant l'examen. La même limite que R-770 (a) (information dérivée) ; consigné au BACKLOG.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return date is not None and coupure <= date <= fin


def lire_le_contenu(chemin):
    """Rend (forme, contenu) d'un fichier, jugé par son CONTENU et jamais par son nom.

    ① RÔLE — Le seul lecteur de fichiers de la troncature et de la garde. ② CONTEXTE D'APPEL — `entrees_du_fichier`,
    `tronquer_un_fichier`. ③ ENTRÉE — un chemin. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un couple (forme, contenu) ; forme parmi « vide », « json », « jsonl », « texte », avec
      « .gz » ajouté si le fichier était compressé ; contenu : l'objet JSON, la liste des objets (jsonl) ou le texte.
      [rend: 1]
    ⑥ TRAITEMENT — ① taille > TAILLE_LISIBLE → ContenuInjugeable · ② octets ; décompressés s'ils commencent par la
      signature gzip (1f 8b) · ③ décodés en UTF-8 (BOM toléré), sinon ContenuInjugeable (un PDF, un classeur, un
      fichier .parquet, un ZIP) · ④ vide (que des blancs) → « vide » · ⑤ premier signe non blanc « { » ou « [ » et
      JSON valide → « json » ; sinon chaque ligne non vide est un JSON → « jsonl » · ⑥ sinon « texte ».
    ⑦ UNITÉ — octets.
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026, défaut 3 : une exception par extension (« seuls les .csv ») laissait
      passer une lecture .parquet ou .txt ; un fichier qu'on ne sait pas juger est REFUSÉ, pas tu (R-734).
    ⑨ CE QUI CLOCHE — un binaire qui se décode par hasard en UTF-8 est lu comme du texte.
    ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève ContenuInjugeable / OSError. [sort: non]"""
    import gzip as _gz
    if os.path.getsize(chemin) > TAILLE_LISIBLE:
        raise ContenuInjugeable("plus de %d octets" % TAILLE_LISIBLE)
    with open(chemin, "rb") as f:
        octets = f.read()
    suffixe = ""
    if octets[:2] == b"\x1f\x8b":
        try:
            octets, suffixe = _gz.decompress(octets), ".gz"
        except (OSError, EOFError) as e:
            raise ContenuInjugeable("gzip illisible : %s" % e)
    try:
        texte = octets.decode("utf-8")
    except UnicodeDecodeError:
        raise ContenuInjugeable("ni UTF-8 ni gzip (binaire)")
    if "\x00" in texte:
        raise ContenuInjugeable("octet nul : binaire")
    tete = texte.lstrip("﻿ \t\r\n")[:1]
    if not tete:
        return "vide" + suffixe, None
    if tete in "{[":
        try:
            return "json" + suffixe, json.loads(texte.lstrip("﻿"))
        except ValueError:
            try:
                return "jsonl" + suffixe, [json.loads(l) for l in texte.splitlines() if l.strip()]
            except ValueError:
                pass
    return "texte" + suffixe, texte


def separateur(texte):
    """Rend le séparateur de champs d'un texte : celui de « , ; tabulation | » le plus fréquent sur sa première ligne.

    ① RÔLE — Lire un CSV, un TSV ou une prose avec la même règle. ② CONTEXTE D'APPEL — `lignes_du_texte`.
    ③ ENTRÉE — le texte. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un signe. [rend: 1] ⑥ TRAITEMENT —
    compte sur la première ligne non vide ; à égalité ou à zéro : la virgule. ⑦ UNITÉ — —. ⑧ POURQUOI — sept
    fichiers .tsv au dépôt (tests/resultats/MESURE_DE_L_ARRIVEE_DES_SIGNAUX_PAR_VALEUR_Ven_06-11-2026_22h53.tsv).
    ⑨ CE QUI CLOCHE — un fichier dont la première ligne n'est pas représentative est découpé à la virgule.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    premiere = next((l for l in texte.splitlines() if l.strip()), "")
    return max((",", ";", "\t", "|"), key=lambda s: (premiere.count(s), s == ","))


# une entrée de texte qui ne porte aucune de ces suites de chiffres ne peut porter aucune valeur datée au sens de
# `date_d_une_valeur` (AAAA-MM, ou au moins neuf chiffres d'un horodatage) : préfiltre de vitesse, même propriété
CANDIDAT = re.compile(r"\d{4}-\d{2}|\d{9}")


def lignes_du_texte(texte):
    """Rend la liste des ENTRÉES d'un texte : (texte brut de l'entrée, ses dates).

    ① RÔLE — Une entrée par enregistrement CSV (une ligne physique, ou plusieurs si un champ entre guillemets passe la
    ligne). ② CONTEXTE D'APPEL — `entrees_du_fichier`, `tronquer_un_fichier`. ③ ENTRÉE — le texte. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de couples (texte brut, liste de dates). [rend: 1]
    ⑥ TRAITEMENT — ① lignes physiques gardées avec leur fin de ligne · ② une ligne au nombre de guillemets impair
    ouvre un enregistrement qui court jusqu'à la ligne qui le referme · ③ champs par csv.reader au `separateur` ;
    une erreur csv → découpe simple au séparateur · ④ les dates : `date_d_une_valeur` de chaque champ. L'en-tête est une
    entrée comme les autres : sans date, il est toujours gardé.
    ⑦ UNITÉ — enregistrements. ⑧ POURQUOI — le même découpage pour la troncature et la garde (R-708) ; les octets
    d'une entrée gardée ne changent pas (R-770 ① : les lignes antérieures gardent leurs octets).
    ⑨ CE QUI CLOCHE — `date_d_une_valeur` ⑨ (une date dans une phrase n'est pas un champ).
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    sep = separateur(texte)
    rendu, en_cours = [], ""
    for physique in texte.splitlines(keepends=True):
        en_cours += physique
        if en_cours.count('"') % 2:
            continue
        if not CANDIDAT.search(en_cours):
            # aucune suite de chiffres qui puisse faire une date ou un horodatage : l'entrée n'est pas datée, inutile
            # de la découper (mesuré le 11-12-2026 : la troncature d'une copie passait de 20 s à 295 s)
            rendu.append((en_cours, [], None))
            en_cours = ""
            continue
        try:
            champs = next(csv.reader([en_cours], delimiter=sep), [])
        except csv.Error:
            champs = en_cours.split(sep)
        rendu.append((en_cours, [d for d in (date_d_une_valeur(c) for c in champs) if d], champs))
        en_cours = ""
    if en_cours:
        champs = en_cours.split(sep)
        rendu.append((en_cours, [d for d in (date_d_une_valeur(c) for c in champs) if d], champs))
    return rendu


def entrees_d_un_json(x, racine=True):
    """Rend la liste des dates de chaque ENTRÉE d'un objet JSON, à toute profondeur (une liste par entrée).

    ① RÔLE — Le découpage d'un JSON en entrées, pour la garde (les mêmes entrées que `tronquer_le_json` retire).
    ② CONTEXTE D'APPEL — `entrees_du_fichier`, récursif. ③ ENTRÉE — une valeur JSON ; `racine` : vrai au premier
    appel. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de listes de dates. [rend: 1]
    ⑥ TRAITEMENT — les définitions de `tronquer_le_json` ⑥, sans rien retirer.
    ⑦ UNITÉ — entrées. ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — profondeur finie.
    [sort: non]"""
    rendu = []
    if isinstance(x, dict):
        directes = [d for d in (date_d_une_valeur(v) for v in x.values() if not isinstance(v, (dict, list))) if d]
        if directes and not racine:
            rendu.append(directes)
        elif directes:
            rendu.extend([d] for d in directes)
        for k, v in x.items():
            dk = date_d_une_valeur(k)
            if dk:
                rendu.append([dk] + ([date_d_une_valeur(v)] if date_d_une_valeur(v) else []))
            if isinstance(v, (dict, list)):
                rendu.extend(entrees_d_un_json(v, False))
    elif isinstance(x, list):
        scalaires = [e for e in x if not isinstance(e, (dict, list))]
        dates = [date_d_une_valeur(e) for e in scalaires]
        if scalaires and all(dates) and (len(scalaires) >= 2 or racine) and len(scalaires) == len(x):
            rendu.extend([d] for d in dates)            # un AXE de dates : chaque élément est une entrée
        elif any(dates) and not racine:
            rendu.append([d for d in dates if d])       # un enregistrement en liste : [date, facteur, …]
        elif any(dates):
            rendu.extend([d] for d in dates if d)
        for e in x:
            if isinstance(e, (dict, list)):
                rendu.extend(entrees_d_un_json(e, False))
    elif racine and date_d_une_valeur(x):
        rendu.append([date_d_une_valeur(x)])
    return rendu


def tronquer_le_json(x, coupure, fin):
    """Rend (valeur JSON tronquée, nombre d'entrées retirées) par `a_retirer`, à toute profondeur.

    ① RÔLE — La troncature d'un JSON, entrée par entrée, par LA règle commune. ② CONTEXTE D'APPEL — `tronquer_un_fichier`.
    ③ ENTRÉE — la valeur JSON, la coupure, la fin des années d'examen. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : la valeur nouvelle, l'entier (entrées retirées ou vidées). [rend: 2]
    ⑥ TRAITEMENT — Les ENTRÉES d'un JSON : ① une liste dont TOUS les éléments sont des valeurs datées (au moins deux) est
      un AXE : chaque élément est une entrée (les séances d'une société dans le manque figé ; « timestamp » des cours
      bruts de Yahoo) · ② un conteneur (dictionnaire ou liste) qui porte DIRECTEMENT des valeurs datées est UN
      enregistrement, ses dates sont celles-là (une division [« 2021-07-07 », 5.0, 1.0] de
      donnees/sources_yahoo/evenements.json ; {« date » : …, « close » : …}) · ③ un élément de dictionnaire dont la CLÉ
      est datée est une entrée ({« 2019-06-04 » : 1.2}) · ④ à la racine, chaque valeur datée directe est sa propre
      entrée (la racine n'est jamais retirée). Une entrée `a_retirer` est ôtée de son parent ; une entrée gardée qui
      porte une valeur datée `a_vider` voit cette valeur remplacée par null (la règle unique, `a_retirer` ⑥). Puis ⑤ les ALIGNÉES : quand un
      axe perd des éléments, toute autre liste NON DATÉE de la même longueur d'origine, n'importe où dans le fichier,
      perd les mêmes rangs (les colonnes close, open, volume, adjclose de Yahoo, parallèles à « timestamp »).
    ⑦ UNITÉ — entrées.
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026, défauts 2 et 4 : une date en clé ou en horodatage n'était pas vue, et
      la règle JSON n'était pas celle du CSV. ⑤ : sans elle, les cours bruts gardaient des prix sans date, décalés.
    ⑨ CE QUI CLOCHE — une liste de deux dates qui forme une PÉRIODE ([« 2017-01-01 », « 2019-06-30 »]) est lue comme
      un axe : elle perd sa fin et devient une demi-période. Une liste non datée qui a par hasard la longueur d'un axe
      tronqué perd les mêmes rangs. Consigné au BACKLOG.
    ⑩ EFFET — aucun (rend une valeur nouvelle). ⑪ TERMINAISON — profondeur finie du JSON. [sort: non]"""
    retires = [0]
    axes = {}                       # longueur d'origine d'un axe tronqué → rangs retirés

    def est_axe(liste):
        """Vrai si la liste est un axe de dates. ① RÔLE — ⑥ ① de la fonction. ② CONTEXTE D'APPEL — `nettoyer`.
        ③ ENTRÉE — une liste. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1] ⑥ TRAITEMENT —
        au moins deux éléments, tous scalaires et datés. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la fonction. ⑨ CE QUI
        CLOCHE — voir la fonction. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
        return len(liste) >= 2 and all(not isinstance(e, (dict, list)) and date_d_une_valeur(e) for e in liste)

    def dates_directes(v):
        """Les dates portées directement par un conteneur. ① RÔLE — ⑥ ② de la fonction. ② CONTEXTE D'APPEL —
        `nettoyer`. ③ ENTRÉE — une valeur JSON. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste.
        [rend: 1] ⑥ TRAITEMENT — valeurs scalaires datées. ⑦ UNITÉ — dates. ⑧ POURQUOI — voir la fonction.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
        vals = v.values() if isinstance(v, dict) else (v if isinstance(v, list) else [v])
        return [d for d in (date_d_une_valeur(e) for e in vals if not isinstance(e, (dict, list))) if d]

    def nettoyer(v, racine):
        """Rend la valeur sans ses entrées retirées. ① RÔLE — ⑥ ① à ④ de la fonction. ② CONTEXTE D'APPEL —
        `tronquer_le_json`, récursif. ③ ENTRÉE — une valeur JSON, vrai à la racine. ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la fonction.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — compte les retraits, note les axes. ⑪ TERMINAISON — profondeur finie. [sort: non]"""
        if isinstance(v, list):
            if est_axe(v):
                rangs = [i for i, e in enumerate(v) if a_retirer([date_d_une_valeur(e)], coupure, fin)]
                if rangs:
                    axes.setdefault(len(v), set()).update(rangs)
                    retires[0] += len(rangs)
                return [e for i, e in enumerate(v) if i not in set(rangs)]
            garde = []
            for e in v:
                if isinstance(e, (dict, list)) and not est_axe(e) and a_retirer(dates_directes(e), coupure, fin):
                    retires[0] += 1
                    continue
                if racine and not isinstance(e, (dict, list)) and a_retirer(dates_directes(e), coupure, fin):
                    retires[0] += 1
                    continue
                garde.append(nettoyer(e, False))
            if not racine and any(a_vider(d, coupure, fin) for d in dates_directes(garde)):
                retires[0] += 1             # un enregistrement en liste gardé : ses dates des années d'examen sont vidées
                garde = [None if not isinstance(e, (dict, list)) and a_vider(date_d_une_valeur(e), coupure, fin) else e
                         for e in garde]
            return garde
        if isinstance(v, dict):
            neuf = {}
            for k, e in v.items():
                dk = date_d_une_valeur(k)
                if dk and a_retirer([dk] + dates_directes(e) * (not isinstance(e, (dict, list))), coupure, fin):
                    retires[0] += 1
                    continue
                if isinstance(e, (dict, list)) and not est_axe(e) and a_retirer(dates_directes(e), coupure, fin):
                    retires[0] += 1
                    continue
                if racine and not isinstance(e, (dict, list)) and a_retirer(dates_directes(e), coupure, fin):
                    retires[0] += 1
                    continue
                if dk and not isinstance(e, (dict, list)) and a_vider(date_d_une_valeur(e), coupure, fin):
                    retires[0] += 1         # une clé antérieure dont la valeur est des années d'examen : la valeur vidée
                    neuf[k] = None
                    continue
                neuf[k] = nettoyer(e, False)
            if not racine and any(a_vider(d, coupure, fin) for d in dates_directes(neuf)):
                retires[0] += 1             # un enregistrement gardé : ses valeurs datées des années d'examen sont vidées
                neuf = {k: (None if not isinstance(e, (dict, list)) and a_vider(date_d_une_valeur(e), coupure, fin) else e)
                        for k, e in neuf.items()}
            return neuf
        return v

    def aligner(v):
        """Retire des listes non datées les rangs de l'axe de même longueur. ① RÔLE — ⑥ ⑤ de la fonction.
        ② CONTEXTE D'APPEL — `tronquer_le_json`, récursif. ③ ENTRÉE — une valeur JSON. ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la
        fonction. ⑨ CE QUI CLOCHE — voir la fonction. ⑩ EFFET — aucun. ⑪ TERMINAISON — profondeur finie. [sort: non]"""
        if isinstance(v, dict):
            return {k: aligner(e) for k, e in v.items()}
        if isinstance(v, list):
            if len(v) in axes and not any(date_d_une_valeur(e) for e in v if not isinstance(e, (dict, list))):
                return [aligner(e) for i, e in enumerate(v) if i not in axes[len(v)]]
            return [aligner(e) for e in v]
        return v

    neuf = nettoyer(x, True)
    return (aligner(neuf) if axes else neuf), retires[0]


def entrees_du_fichier(chemin):
    """Rend (forme, liste des dates de chaque entrée) d'un fichier, quel que soit son format.

    ① RÔLE — Le jugement par le CONTENU, commun à la troncature, à la mesure P2 et à la garde. ② CONTEXTE D'APPEL —
    `dates_au_dela`, `dates_lues`, `tronquer_un_fichier`. ③ ENTRÉE — un chemin. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : (forme, liste de listes de dates). [rend: 1] ⑥ TRAITEMENT — `lire_le_contenu` ; texte →
    `lignes_du_texte` ; json → `entrees_d_un_json` ; jsonl → `entrees_d_un_json` de chaque objet (racine fausse :
    un objet par ligne est un enregistrement) ; vide → aucune entrée. ⑦ UNITÉ — entrées. ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève ContenuInjugeable / OSError. [sort: non]"""
    forme, contenu = lire_le_contenu(chemin)
    if forme.startswith("texte"):
        return forme, [d for _brut, d, _champs in lignes_du_texte(contenu)]
    if forme.startswith("jsonl"):
        return forme, [e for o in contenu for e in entrees_d_un_json(o, False)]
    if forme.startswith("json"):
        return forme, entrees_d_un_json(contenu)
    return forme, []


def dates_au_dela(chemin, debut, fin="9999-12-31"):
    """Rend (entrées datées dans [début, fin], plus grande date) d'un fichier de données, ou None.

    ① RÔLE — LA mesure de la troncature, de la mesure P2 et des figés. ② CONTEXTE D'APPEL — `redeclarer_les_figes`,
    `poser_la_fiche_jumelle`, les épreuves (P2, S9, S11). ③ ENTRÉE — un chemin, le début et la fin de la zone comptée
    (par défaut sans fin). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : None (aucune valeur datée) ou un couple
    (entier, texte). [rend: 1] ⑥ TRAITEMENT — `entrees_du_fichier` ; une entrée compte si une de ses dates est dans la
    zone. ⑦ UNITÉ — entrées, dates. ⑧ POURQUOI — une date dans [frontière, fin d'examen] est une donnée des 30 %
    (décision du 11-12-2026, règle la plus stricte) ; depuis PA-2 bis, la propriété est `date_d_une_valeur`, et non
    plus une colonne nommée « date ». ⑨ CE QUI CLOCHE — un fichier injugeable lève ContenuInjugeable : à l'appelant de
    le refuser. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    _forme, entrees = entrees_du_fichier(chemin)
    toutes = [d for e in entrees for d in e]
    if not toutes:
        return None
    return sum(1 for e in entrees if any(debut <= d <= fin for d in e)), max(toutes)


class ImpossibleATronquer(Exception):
    """Un fichier de la copie qui touche peut-être les années d'examen et qu'on ne sait pas juger (R-734)."""


def colonnes_datees(entrees):
    """Rend l'ensemble des rangs de colonne qui portent une valeur datée dans au moins une entrée d'un texte.

    ① RÔLE — Reconnaître, par le contenu, les colonnes de dates d'un tableau (pour `debut_ouvert`). ② CONTEXTE D'APPEL
    — `tronquer_un_fichier`. ③ ENTRÉE — les entrées de `lignes_du_texte`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE
    valeur : un ensemble d'entiers. [rend: 1] ⑥ TRAITEMENT — rang i retenu si un champ i d'une entrée est daté
    (`date_d_une_valeur`). ⑦ UNITÉ — rangs. ⑧ POURQUOI — voir `debut_ouvert`. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    return {i for _b, ds, champs in entrees if ds for i, c in enumerate(champs or []) if date_d_une_valeur(c)}


def debut_ouvert(champs, datees):
    """Dit si une entrée d'un tableau commence « depuis toujours » : une case VIDE d'une colonne de dates précède sa
    première case datée.

    ① RÔLE — Ne pas retirer entière une période ouverte au début qui finit dans les années d'examen. ② CONTEXTE
    D'APPEL — `tronquer_un_fichier`, avant `a_retirer`. ③ ENTRÉE — les champs de l'entrée, les rangs des colonnes de
    dates (`colonnes_datees`). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1]
    ⑥ TRAITEMENT — premier rang daté de l'entrée j ; vrai si un rang i < j des colonnes de dates a un champ vide.
    ⑦ UNITÉ — —. ⑧ POURQUOI — MESURÉ le 11-12-2026 : la ligne de Dassault Systèmes dans
    donnees/sources_indice/IDENTITES_DES_SOCIETES.csv (« 12,Dassault Systèmes,,2021-07-06,…,DSY,FR0000130650 » : début
    vide = depuis toujours, fin le 2021-07-06) n'a qu'une date, ≥ coupure : `a_retirer` la retirait entière, la société
    perdait son identité d'avant la coupure, et le lecteur des cours refusait « DSY sans aucun passage dans l'indice »
    alors que son passage du 2000-12-21 au 2002-08-05 est bien antérieur. Une période s'écrit début puis fin : une case
    de dates vide AVANT la première date est un début ouvert ; l'entrée est alors traitée comme à cheval (gardée, ses
    dates des années d'examen vidées). Une case vide APRÈS (une société encore dans l'indice, « 2024-03-18, (vide) »)
    n'ouvre rien : l'entrée reste entièrement postérieure et part.
    ⑨ CE QUI CLOCHE — un tableau dont la colonne de fin précéderait celle de début serait mal lu ; le JSON n'a pas de
    colonnes et n'en profite pas. Consigné au BACKLOG (A-1398).
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    rangs = [i for i, c in enumerate(champs or []) if date_d_une_valeur(c)]
    if not rangs:
        return False
    return any(i < rangs[0] and i < len(champs) and not champs[i].strip() for i in datees)


def tronquer_un_fichier(chemin, coupure, fin):
    """Retire d'un fichier de la copie, s'il a au moins une entrée datée dans [coupure, fin], toute entrée `a_retirer`,
    et vide toute valeur `a_vider` des entrées gardées ;
    rend le nombre d'entrées retirées ou vidées (0 : ne touche pas la zone, ou sans date — laissé intact, octet pour
    octet).

    ① RÔLE — Arrêter le monde, fichier par fichier, quel que soit le format (PA-2 bis).
    ② CONTEXTE D'APPEL — `tronquer_le_monde`, les épreuves.
    ③ ENTRÉE — le chemin, la coupure (au plus la frontière), la fin des années d'examen.
    ④ CONDITIONS D'ENTRÉE — fichier DANS LA COPIE (il est réécrit).
    ⑤ SORTIE — UNE valeur : un entier. [rend: 1]
    ⑥ TRAITEMENT — ① `lire_le_contenu` ; injugeable → ImpossibleATronquer · ② texte : les entrées de
      `lignes_du_texte` ; si une entrée a une date dans [coupure, fin], les entrées `a_retirer` sont ôtées, celles qui
      portent une valeur `a_vider` sont réécrites avec cette valeur vide (même séparateur, même fin de ligne), les
      autres gardent leurs OCTETS · ③ json / jsonl : `tronquer_le_json` (jsonl : chaque objet est une entrée) ; réécrit
      seulement si une entrée a été retirée · ④ compressé : recompressé en gzip.
    ⑦ UNITÉ — entrées retirées ou vidées (lignes pour un texte).
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026 (« RUSTINE, À REPRENDRE ») : la troncature ne voyait qu'une colonne
      nommée « date » et que les CSV et JSON ; TABLE_DES_DIVIDENDES.csv (247 lignes des années d'examen, lue par
      MODULE_POSITIONS à chaque opération), PASSAGES_DANS_LE_CAC40.csv (19), IDENTITES_DES_SOCIETES.csv (22),
      CAUSES_DES_SEANCES_SANS_COURS.csv (3), DETACHEMENTS_OFFICIELS.csv (2) restaient entiers. Un fichier qui NE TOUCHE
      PAS la zone reste intact : mesuré le 10-12-2026, tronquer le calendrier Euronext (lignes de 2026 seulement) le
      rendait illisible (« bornes de couverture invalides »).
    ⑨ CE QUI CLOCHE — `a_retirer` ⑨ (périodes à cheval retirées entières) ; `tronquer_le_json` ⑨ ; un JSON réécrit
      perd sa mise en forme (copie jetable). Un fichier injugeable fait tomber la préparation : un PDF ou un classeur
      ne peut pas être « arrêté » ; `tronquer_le_monde` le retire alors de la copie (voir sa fonction).
    ⑩ EFFET — réécrit le fichier de la copie.
    ⑪ TERMINAISON — rend la main, ou lève ImpossibleATronquer. [sort: non]"""
    import gzip as _gz
    try:
        forme, contenu = lire_le_contenu(chemin)
    except ContenuInjugeable as e:
        raise ImpossibleATronquer("%s : %s" % (chemin, e))
    if forme.startswith("vide"):
        return 0
    if forme.startswith("texte"):
        entrees = lignes_du_texte(contenu)
        if not any(coupure <= d <= fin for _b, ds, _c in entrees for d in ds):
            return 0
        sep, gardees, retirees = separateur(contenu), [], 0
        datees = colonnes_datees(entrees)
        for brut, ds, champs in entrees:
            if a_retirer(ds, coupure, fin) and not debut_ouvert(champs, datees):
                retirees += 1
            elif any(a_vider(d, coupure, fin) for d in ds):
                # une entrée antérieure qui porte une date des années d'examen : ces valeurs seules sont vidées, la ligne est
                # réécrite au même séparateur et à la même fin de ligne ; les autres lignes gardent leurs octets
                retirees += 1
                fin_de_ligne = brut[len(brut.rstrip("\r\n")):]
                tampon = io.StringIO()
                csv.writer(tampon, delimiter=sep, lineterminator=fin_de_ligne).writerow(
                    ["" if a_vider(date_d_une_valeur(c), coupure, fin) else c for c in champs])
                gardees.append(tampon.getvalue())
            else:
                gardees.append(brut)
        neuf = "".join(gardees)
    else:
        objets = contenu if forme.startswith("jsonl") else [contenu]
        if not any(coupure <= d <= fin for o in objets for e in entrees_d_un_json(o, not forme.startswith("jsonl"))
                   for d in e):
            return 0
        if forme.startswith("jsonl"):
            gardes = [o for o in objets if not a_retirer([d for e in entrees_d_un_json(o, False) for d in e],
                                                         coupure, fin)]
            gardes = [tronquer_le_json(o, coupure, fin)[0] for o in gardes]
            retirees = len(objets) - len(gardes) + sum(tronquer_le_json(o, coupure, fin)[1] for o in gardes)
            neuf = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in gardes)
        else:
            nouveau, retirees = tronquer_le_json(contenu, coupure, fin)
            neuf = json.dumps(nouveau, ensure_ascii=False)
    if not retirees:
        return 0
    octets = neuf.encode("utf-8")
    with open(chemin, "wb") as f:
        f.write(_gz.compress(octets) if forme.endswith(".gz") else octets)
    return retirees


def tronquer_le_monde(copie, coupure, fin, epargner=()):
    """Tronque à la coupure tout fichier de données de la copie qui touche [coupure, fin] ; rend {chemin relatif :
    entrées retirées}.

    ① RÔLE — Le monde arrêté (sens en tête). ② CONTEXTE D'APPEL — `preparer_le_monde` (une ou plusieurs fois : la
    coupure peut reculer), les épreuves. ③ ENTRÉE — la copie, la coupure, la fin des années d'examen, `epargner` :
    chemins relatifs à NE PAS tronquer (SEULEMENT pour les sabotages). ④ CONDITIONS D'ENTRÉE — la copie sans .git.
    ⑤ SORTIE — UNE valeur : le dictionnaire des fichiers réécrits ; un fichier INJUGEABLE (binaire : PDF, classeur,
    ZIP, image…) est RETIRÉ de la copie et noté avec la valeur « retiré (injugeable : <raison>) ». [rend: 1]
    ⑥ TRAITEMENT — parcours de toute la copie, sauf les dossiers de chaîne CHAINE_* ; le code Python (`est_du_code`) et
    les liens sont laissés ; tout autre fichier passe par `tronquer_un_fichier`, QUEL QUE SOIT son nom.
    ⑦ UNITÉ — entrées. ⑧ POURQUOI — une propriété, jamais une liste de fichiers ni d'extensions (superviseur R-759 du
    11-12-2026, défauts 1 et 3). Un binaire ne se juge pas ; le laisser dans la copie, c'est laisser peut-être une
    donnée des 30 % (32 PDF du dépôt portent une date des années d'examen) : le retirer est la règle la plus stricte,
    et un programme qui en aurait besoin tombera en le disant (R-734), jamais en silence.
    ⑨ CE QUI CLOCHE — un binaire nécessaire à la chaîne la ferait tomber : aucun n'est lu par la petite tranche
    (journal du crochet du 11-12-2026). ⑩ EFFET — réécrit ou retire des fichiers de la copie.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    faits = {}
    for d, sous, fichiers in os.walk(copie):
        sous[:] = [x for x in sous if not x.startswith("CHAINE_") and x != ".git"]
        for f in fichiers:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, copie).replace(os.sep, "/")
            if rel in epargner or os.path.islink(p) or est_du_code(p):
                continue
            try:
                n = tronquer_un_fichier(p, coupure, fin)
            except ImpossibleATronquer as e:
                os.remove(p)
                faits[rel] = "retiré (injugeable : %s)" % str(e).split(" : ", 1)[-1]
                continue
            if n:
                faits[rel] = n
    return faits


def operations_sans_facteur(copie, avant):
    """Rend les opérations sur titre datées avant `avant` dont le facteur ne se mesure pas dans le monde de la copie.

    ① RÔLE — Trouver la coupure où le monde arrêté se lit sans « facteur inconnu ». ② CONTEXTE D'APPEL —
    `preparer_le_monde`. ③ ENTRÉE — la copie (déjà tronquée), une date. ④ CONDITIONS D'ENTRÉE — celles de
    `RECONSTRUIRE_L_HISTORIQUE_LONG.lire_les_entrees`. ⑤ SORTIE — UNE valeur : liste triée de [valeur, date].
    [rend: 1] ⑥ TRAITEMENT — dans un processus neuf, à la racine de la copie : `R.operations_completes(
    R.lire_les_entrees())["ops"]` (LA liste des opérations que lit la courbe des calculs, R-708) ; facteur None et date
    < `avant`. ⑦ UNITÉ — dates. ⑧ POURQUOI — MESURÉ le 10-12-2026 sur le monde arrêté au 2018-10-15 : JOUER refuse
    (« 9498 barre(s) au facteur inconnu (RECONSTRUIRE), dont KER 2000-01-03… : rien n'est jugé ») — l'ajustement caché
    de Yahoo du 2018-05-14 sur KERING n'a, dans ce monde, aucune ligne de cours brut après lui (bnains s'arrête au
    2017-02-28 pour KERING) : son facteur se mesure, dans le vrai dépôt, avec des données que le monde arrêté n'a pas.
    ⑨ CE QUI CLOCHE — la cause exacte dans le vrai dépôt n'a PAS été vérifiée : la lire aurait demandé de lire des
    séances des 30 % (refusé à l'agent le 10-12-2026). ⑩ EFFET — lit. ⑪ TERMINAISON — bornée (DELAIS « court »), ou
    lève Impossible. [sort: non]"""
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import RECONSTRUIRE_L_HISTORIQUE_LONG as R\n"
        "ops = R.operations_completes(R.lire_les_entrees())['ops']\n"
        "print(json.dumps(sorted([v, o[0]] for v, l in ops.items() for o in l if o[1] is None and o[0] < %r)))")
        % avant], cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    if lu.returncode:
        raise Impossible("opérations sur titre illisibles dans la copie : %s" % lu.stderr[-400:])
    return json.loads(lu.stdout.strip().splitlines()[-1])


def societes_absentes_du_monde_arrete(copie):
    """Rend {mnémonique : écritures} des valeurs de l'univers qui n'ont AUCUN passage dans l'indice dans le monde arrêté.

    ① RÔLE — Trouver, PAR LA PROPRIÉTÉ du lecteur unique des cours, les sociétés que le monde arrêté ne connaît pas
    dans l'indice. ② CONTEXTE D'APPEL — `retirer_les_societes_absentes`, après la troncature. ③ ENTRÉE — la copie
    tronquée. ④ CONDITIONS D'ENTRÉE — celles de `LIRE_LES_COURS.table_des_ecritures` et `lire_les_passages`.
    ⑤ SORTIE — UNE valeur : dictionnaire {mnémonique : liste triée de ses écritures (mnémonique, nom_usuel,
    onglet_google et ISIN du référentiel ; ISIN, nom coté et société des lignes d'IDENTITES_DES_SOCIETES qui portent ce
    mnémonique)}. [rend: 1] ⑥ TRAITEMENT — dans un processus neuf, à la racine de la copie : la condition exacte de
    `LIRE_LES_COURS.lire` (« valeur(s) de l'univers sans aucun passage dans l'indice » : motif hors univers vide et
    aucun passage rendu par `lire_les_passages`, R-708), puis les écritures. ⑦ UNITÉ — sociétés. ⑧ POURQUOI — décision
    du Chat du 11-12-2026 vers 14h20, APPLICATION de R-770 (Jean-Luc, 10-12-2026, 18h44, A-1380 ② : « une répétition à
    blanc du juge ne lit jamais une séance des 30 % : elle joue un monde arrêté avant la frontière »), à confirmer par
    Jean-Luc (A-1398, option (a)) : savoir qu'une société ENTRERA dans l'indice après la coupure est une information des
    années d'examen ; une liste de mnémoniques écrite à la main oublierait la suivante. ⑨ CE QUI CLOCHE — une société
    qui ÉTAIT dans l'indice avant la coupure sous un AUTRE mnémonique (renommée après la coupure : sa ligne d'identité
    d'aujourd'hui commence après) n'a pas de passage sous le mnémonique de l'univers d'aujourd'hui et est retirée comme
    les autres ; mesuré et nommé au verdict, consigné au BACKLOG (A-1398). ⑩ EFFET — lit. ⑪ TERMINAISON — bornée
    (DELAIS « court »), ou lève Impossible. [sort: non]"""
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json, csv; sys.path.insert(0, 'programmes'); import LIRE_LES_COURS as L\n"
        "t, h = L.table_des_ecritures('.'); p = L.lire_les_passages('.', [])\n"
        "sans = sorted(m for m, motif in h.items() if not motif and not p.get(m))\n"
        "ecr = {m: {m} for m in sans}\n"
        "import os, glob\n"
        "ref = max(glob.glob('donnees/REFERENTIEL_VALEURS*.csv'))\n"
        "for r in csv.DictReader(open(ref, encoding='utf-8-sig')):\n"
        "    m = r['mnemonique'].strip()\n"
        "    if m in ecr: ecr[m] |= {r.get(c, '').strip() for c in ('nom_usuel', 'onglet_google', 'isin')}\n"
        "for r in csv.DictReader(open('donnees/sources_indice/IDENTITES_DES_SOCIETES.csv', encoding='utf-8-sig')):\n"
        "    m = r['mnemonique'].strip()\n"
        "    if m in ecr: ecr[m] |= {r.get(c, '').strip() for c in ('isin', 'nom_cote', 'societe')}\n"
        "print(json.dumps({m: sorted(x for x in v if x) for m, v in ecr.items()}, ensure_ascii=False))")],
        cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    if lu.returncode:
        raise Impossible("sociétés de l'univers sans passage illisibles dans la copie : %s" % lu.stderr[-400:])
    return json.loads(lu.stdout.strip().splitlines()[-1])


def retirer_les_societes_absentes(copie, epargner=()):
    """Retire du monde arrêté toute donnée des sociétés de l'univers sans passage dans l'indice avant la coupure ; rend
    (sociétés retirées, {chemin relatif : entrées retirées ou « fichier retiré »}).

    ① RÔLE — L'option (a) d'A-1398 : la société sort de l'univers de la jumelle ET de toutes les données de la copie.
    ② CONTEXTE D'APPEL — `preparer_le_monde`, après la troncature, avant les figés. ③ ENTRÉE — la copie, `epargner`
    (sabotages seulement). ④ CONDITIONS D'ENTRÉE — copie tronquée. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — ① `societes_absentes_du_monde_arrete` · ② dans tout fichier non-code de la copie (sauf CHAINE_*),
    texte : une entrée dont un CHAMP, ôté de ses blancs, est égal à une écriture d'une société retirée est ôtée ;
    JSON : une clé égale à une écriture, ou un enregistrement (dictionnaire, liste) dont une valeur directe est égale à
    une écriture, est ôté · ③ un fichier dont le NOM, découpé aux signes non alphanumériques, contient une écriture
    d'une seule pièce, égale à un MNÉMONIQUE retiré (« EL.PA.json » → EL), est retiré. ⑦ UNITÉ — entrées. ⑧ POURQUOI — voir
    `societes_absentes_du_monde_arrete` ⑧ ; le lecteur unique des cours (LIRE_LES_COURS.py, R-111) refuse une valeur de
    l'univers sans passage : on ajuste la jumelle, pas le lecteur (consigne du Chat du 11-12-2026). ⑨ CE QUI CLOCHE —
    une écriture courte (« EL », « ML ») égale par hasard au champ d'une autre donnée la fait retirer (sur-détection, le
    sens strict) ; une société citée seulement dans une phrase reste. ⑩ EFFET — réécrit ou retire des fichiers de la
    copie. ⑪ TERMINAISON — rend la main. [sort: non]"""
    absentes = societes_absentes_du_monde_arrete(copie)
    ecritures = {e for v in absentes.values() for e in v}
    faits = {}
    if not ecritures:
        return absentes, faits

    def touche(v):
        """Vrai si une valeur scalaire est une écriture retirée. ① RÔLE — la propriété. ② CONTEXTE D'APPEL — la
        fonction. ③ ENTRÉE — une valeur. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1]
        ⑥ TRAITEMENT — texte ôté de ses blancs. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la fonction. ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
        return isinstance(v, str) and v.strip() in ecritures

    def nettoyer(x):
        """Ôte du JSON les entrées d'une société retirée ; rend (valeur, nombre). ① RÔLE — ⑥ ② JSON. ② CONTEXTE
        D'APPEL — la fonction, récursif. ③ ENTRÉE — une valeur JSON. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs.
        [rend: 2] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — entrées. ⑧ POURQUOI — voir la fonction. ⑨ CE QUI
        CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — profondeur finie. [sort: non]"""
        n = 0
        if isinstance(x, dict):
            neuf = {}
            for k, v in x.items():
                directes = v.values() if isinstance(v, dict) else (v if isinstance(v, list) else [])
                if touche(k) or (isinstance(v, (dict, list)) and any(touche(e) for e in directes)):
                    n += 1
                    continue
                neuf[k], m = nettoyer(v)
                n += m
            return neuf, n
        if isinstance(x, list):
            neuf = []
            for e in x:
                directes = e.values() if isinstance(e, dict) else (e if isinstance(e, list) else [])
                if isinstance(e, (dict, list)) and any(touche(v) for v in directes):
                    n += 1
                    continue
                v, m = nettoyer(e)
                neuf.append(v)
                n += m
            return neuf, n
        return x, 0

    for d, sous, fichiers in os.walk(copie):
        sous[:] = [x for x in sous if not x.startswith("CHAINE_") and x != ".git"]
        for f in fichiers:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, copie).replace(os.sep, "/")
            if rel in epargner or os.path.islink(p) or est_du_code(p):
                continue
            # le NOM d'un fichier n'est comparé qu'aux MNÉMONIQUES (« EL.PA.json ») : MESURÉ le 11-12-2026 sur GitHub
            # (passage 48791703348), comparé aussi aux noms, il retirait donnees/CALENDRIER_EURONEXT.csv (le nom usuel
            # de la société Euronext est « EURONEXT ») et la préparation tombait
            if set(re.split(r"[^0-9A-Za-z]+", f)) & set(absentes):
                os.remove(p)
                faits[rel] = "fichier retiré"
                continue
            try:
                forme, contenu = lire_le_contenu(p)
            except (ContenuInjugeable, OSError):
                continue
            if forme.startswith("texte"):
                if not any(e in contenu for e in ecritures):
                    continue
                entrees = lignes_du_texte(contenu)
                sep = separateur(contenu)
                gardees, n = [], 0
                for brut, _ds, champs in entrees:
                    if champs is None:
                        try:
                            champs = next(csv.reader([brut], delimiter=sep), [])
                        except csv.Error:
                            champs = brut.split(sep)
                    if any(touche(c) for c in champs):
                        n += 1
                    else:
                        gardees.append(brut)
                neuf = "".join(gardees)
            elif forme.startswith("json"):
                objets = contenu if forme.startswith("jsonl") else None
                if objets is not None:
                    gardes = [o for o in objets if not (isinstance(o, dict) and any(touche(v) for v in o.values()))]
                    n = len(objets) - len(gardes)
                    neuf = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in gardes)
                else:
                    nouveau, n = nettoyer(contenu)
                    neuf = json.dumps(nouveau, ensure_ascii=False)
            else:
                continue
            if n:
                import gzip as _gz
                octets = neuf.encode("utf-8")
                open(p, "wb").write(_gz.compress(octets) if forme.endswith(".gz") else octets)
                faits[rel] = n
    return absentes, faits


def sha256(chemin):
    """Rend l'empreinte SHA-256 (hexadécimale) d'un fichier.

    ① RÔLE — Redéclarer un figé. ② CONTEXTE D'APPEL — `redeclarer_les_figes`. ③ ENTRÉE — un chemin. ④ CONDITIONS
    D'ENTRÉE — lisible. ⑤ SORTIE — UNE valeur : 64 signes. [rend: 1] ⑥ TRAITEMENT — hashlib. ⑦ UNITÉ — —.
    ⑧ POURQUOI — la même empreinte que le contrat. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    with open(chemin, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def redeclarer_les_figes(copie, faits):
    """Réécrit, dans le CONTRAT DE LA COPIE, l'empreinte et la fin des fichiers de cours figés tronqués ; rend la liste
    des redéclarations.

    ① RÔLE — Qu'un figé tronqué soit lu comme figé (sinon : « FICHIER FIGÉ MODIFIÉ », ou des trous jusqu'au 2026).
    ② CONTEXTE D'APPEL — `preparer_le_monde`. ③ ENTRÉE — la copie, le rendu de `tronquer_le_monde`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de textes. [rend: 1] ⑥ TRAITEMENT — le contrat lu
    dans un processus neuf ; chaque chemin de FICHIERS_DE_COURS_FIGES tronqué : le bloc exact « "fin": …, "sha256": … »
    remplacé, une seule occurrence exigée.
    ⑦ UNITÉ — —. ⑧ POURQUOI — la copie seule change ; main n'est jamais touché. ⑨ CE QUI CLOCHE — une redéclaration
    est un geste de l'épreuve, pas une décision : il ne vaut que dans la copie jetable. ⑩ EFFET — écrit le contrat de
    la copie. ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    f = os.path.join(copie, "programmes", "CONTRATS_DES_FICHIERS.py")
    texte = open(f, encoding="utf-8").read()
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "print(json.dumps({'figes': C.FICHIERS_DE_COURS_FIGES, 'types': C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE}))")],
        cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    if lu.returncode:
        raise Impossible("contrat de la copie illisible : %s" % lu.stderr[-300:])
    contrat = json.loads(lu.stdout.strip().splitlines()[-1])
    faites = []
    for chemin, d in contrat["figes"].items():
        if chemin not in faits:
            continue
        p = os.path.join(copie, chemin)
        m = dates_au_dela(p, "9999-12-31")
        ancien = '"fin": "%s",\n        "sha256": "%s"}' % (d["fin"], d["sha256"])
        neuf = '"fin": "%s",\n        "sha256": "%s"}' % (m[1], sha256(p))
        if texte.count(ancien) != 1:
            raise Impossible("figé %s : bloc « fin, sha256 » trouvé %d fois au contrat" % (chemin, texte.count(ancien)))
        texte = texte.replace(ancien, neuf)
        faites.append("%s : fin %s → %s" % (chemin, d["fin"], m[1]))
    open(f, "w", encoding="utf-8").write(texte)
    return faites


def refiger_les_types(copie, coupure):
    """Fige les types de marché du monde arrêté, par le programme du dépôt, et les nomme au contrat de la copie ; rend
    la case « epoques ».

    ① RÔLE — Donner au monde arrêté des types de marché calculés SUR SON SEUL INDICE. ② CONTEXTE D'APPEL —
    `preparer_le_monde`, après la troncature. ③ ENTRÉE — la copie, la coupure. ④ CONDITIONS D'ENTRÉE — celles de
    `PREPARER_UNE_CHAINE_D_EPREUVE.figer_les_types_de_l_indice`. ⑤ SORTIE — UNE valeur : la case. [rend: 1]
    ⑥ TRAITEMENT — les séances de l'indice tronqué par `DATER_LES_TYPES_DE_MARCHE.lire_l_indice` (processus neuf) ;
    `OUTIL.figer_les_types_de_l_indice` (DATER_LES_TYPES_DE_MARCHE.py figer, R-708) sous FIGE_DES_TYPES ;
    `OUTIL.nommer_le_fige_au_contrat`. ⑦ UNITÉ — séances. ⑧ POURQUOI — MESURÉ le 10-12-2026 : le figé du contrat,
    tronqué, est refusé (« empreinte 497324be436cfc7e au lieu de 72db4ed891d193ef : modifié », DATER.lire_le_fige
    confronte sa fiche) ; et surtout ses lignes antérieures à la frontière portaient des phases datées avec les
    sommets et creux d'APRÈS (2019-12-31, 2020-03-31…, fiche « .fige.json ») : refiger sur l'indice arrêté retire cette
    information des 30 %. ⑨ CE QUI CLOCHE — les types de la répétition DIFFÈRENT donc de ceux du vrai juge sur les
    mêmes séances (phases non terminées en fin de période) : la répétition mesure la TAILLE, pas les verdicts du vrai
    figé. ⑩ EFFET — écrit le figé, sa fiche, le contrat de la copie. ⑪ TERMINAISON — bornée, ou lève Impossible.
    [sort: non]"""
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import DATER_LES_TYPES_DE_MARCHE as D\n"
        "print(json.dumps(D.lire_l_indice('.', %r)[0]))") % coupure], cwd=copie, capture_output=True, text=True,
        timeout=DELAIS["court"])
    if lu.returncode:
        raise Impossible("séances de l'indice arrêté illisibles : %s" % lu.stderr[-400:])
    dates = [d for d in json.loads(lu.stdout.strip().splitlines()[-1]) if d < coupure]

    def lancer(programme, *args):
        """Lance un programme de la copie. ① RÔLE — le `lancer` attendu par l'outil. ② CONTEXTE D'APPEL —
        `figer_les_types_de_l_indice`. ③ ENTRÉE — programme, arguments. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX
        valeurs : code, sortie. [rend: 2] ⑥ TRAITEMENT — subprocess. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708. ⑨ CE QUI
        CLOCHE — —. ⑩ EFFET — celui du programme. ⑪ TERMINAISON — bornée. [sort: non]"""
        p = subprocess.run([sys.executable, "-B", programme] + list(args), cwd=copie, capture_output=True, text=True,
                           timeout=DELAIS["court"])
        return p.returncode, p.stdout + p.stderr

    try:
        case, _fiche = OUTIL.figer_les_types_de_l_indice(copie, dates, FIGE_DES_TYPES, lancer)
        OUTIL.nommer_le_fige_au_contrat(copie, case)
    except (RuntimeError, OSError, KeyError, ValueError) as e:
        raise Impossible("types de marché du monde arrêté non figés : %s" % e)
    return case


# LE MANQUE FIGÉ DU MONDE ARRÊTÉ, écrit dans la copie seulement (`refiger_le_manque`)
FIGE_DU_MANQUE = "temoins/MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR_REPETITION_A_BLANC.json"


def refiger_le_manque(copie):
    """Refait, PAR LE PROGRAMME DU DÉPÔT, le manque figé de la composition du jour sur le témoin TRONQUÉ de la copie, et
    le déclare au contrat de la copie ; rend le texte de la redéclaration.

    ① RÔLE — Que la jumelle passe la garde M par la SEULE règle d'A-1382, comme toute fiche, dans le monde arrêté.
    ② CONTEXTE D'APPEL — `preparer_le_monde`, après `redeclarer_les_figes` (le témoin tronqué doit déjà être déclaré
    figé au contrat de la copie, sinon le programme refuse). ③ ENTRÉE — la copie.
    ④ CONDITIONS D'ENTRÉE — CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR de la copie déclare un figé lisible, dont le
    champ « temoin » nomme le témoin des 20 ans ; FIGE_DU_MANQUE n'existe pas encore dans la copie.
    ⑤ SORTIE — UNE valeur : texte « manque figé : <ancien> → <nouveau> … ». [rend: 1]
    ⑥ TRAITEMENT — ① la déclaration lue dans un processus neuf ; le témoin lu dans l'ancien figé (jamais recopié ici,
    R-708) · ② `programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py <copie> <témoin> --sortie FIGE_DU_MANQUE`, code 0
    exigé — le programme refuse lui-même un figé qui ne serait pas INCLUS dans l'ancien (code 1) · ③ dans le contrat de
    la copie, le bloc exact « "chemin": …,\n    "sha256": …} » remplacé par le nouveau chemin et l'empreinte des
    octets écrits, une seule occurrence exigée.
    ⑦ UNITÉ — séances × sociétés.
    ⑧ POURQUOI — A-1387 (décision de Jean-Luc du 10-12-2026 à 23h21, « 1 » à « On supprime l'exception, pour
    qu'IND-001 suive la même règle que les autres ? ») a SUPPRIMÉ la table COMPOSITIONS_DU_JOUR_ACCEPTEES_SUR_LE_REGARD_
    UNIQUE, que cette épreuve recopiait pour la jumelle (ancienne `reprendre_l_acceptation_de_la_garde_m`) : 20 tranches
    sur 20 jouées rendaient « CONTRÔLE IMPOSSIBLE (R-734) : acceptation de la garde M de IND-001-RETEST illisible au
    contrat de la copie » (passage 48695727904, RepABT0 à T9 et T18 à T27). La règle commune d'A-1382 (Jean-Luc,
    10-12-2026 à 19h07) accepte un manque INCLUS dans le figé, s'il vaut pour LE TÉMOIN LU (`JUGE_DES_STRATEGIES.
    confronter_au_manque_fige`, empreinte « sha256_du_temoin ») ; la copie tronque ce témoin, donc le figé réel, qui vaut
    pour le témoin entier, y serait refusé « TEMOIN DIFFERENT », et il porte des séances des 30 % (jusqu'au
    2026-11-11). Même geste que `redeclarer_les_figes` (les cours) et `refiger_les_types` (les types de marché) : le
    monde arrêté reçoit SES figés, refaits par le programme du dépôt sur SES seules séances.
    ⑨ CE QUI CLOCHE — Le nouveau figé n'a jamais vu les 30 % : il est un sous-ensemble du réel (le programme le vérifie)
    ; une société dont le seul manque tombe dans les 30 % n'y figure pas, ce qui est exact pour le monde arrêté. C'est
    un geste de l'épreuve dans la copie jetable : il ne vaut décision de rien.
    ⑩ EFFET — écrit FIGE_DU_MANQUE et le contrat de la copie ; lance un processus Python.
    ⑪ TERMINAISON — bornée par DELAIS["court"] ; rend la main, ou lève Impossible. [sort: non]"""
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "print(json.dumps(getattr(C, 'MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR', None)))")],
        cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    decl = json.loads(lu.stdout.strip().splitlines()[-1]) if lu.returncode == 0 and lu.stdout.strip() else None
    if not (isinstance(decl, dict) and decl.get("chemin") and decl.get("sha256")):
        raise Impossible("manque figé non déclaré au contrat de la copie : %s" % (lu.stderr[-300:] or decl))
    try:
        temoin = json.load(open(os.path.join(copie, decl["chemin"]), encoding="utf-8"))["temoin"]
    except (OSError, ValueError, KeyError) as e:
        raise Impossible("manque figé %s illisible : %s" % (decl["chemin"], e))
    r = subprocess.run([sys.executable, "-B", os.path.join("programmes", "FIGER_LE_MANQUE_DE_LA_COMPOSITION.py"),
                        copie, temoin, "--sortie", FIGE_DU_MANQUE],
                       cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    if r.returncode != 0:
        raise Impossible("manque figé du monde arrêté non refait (code %d) : %s"
                         % (r.returncode, (r.stdout + r.stderr)[-400:]))
    f = os.path.join(copie, "programmes", "CONTRATS_DES_FICHIERS.py")
    texte = open(f, encoding="utf-8").read()
    ancien = '"chemin": "%s",\n    "sha256": "%s"}' % (decl["chemin"], decl["sha256"])
    if texte.count(ancien) != 1:
        raise Impossible("manque figé : bloc « chemin, sha256 » trouvé %d fois au contrat" % texte.count(ancien))
    nouveau_sha = sha256(os.path.join(copie, FIGE_DU_MANQUE))
    open(f, "w", encoding="utf-8").write(texte.replace(
        ancien, '"chemin": "%s",\n    "sha256": "%s"}' % (FIGE_DU_MANQUE, nouveau_sha)))
    return "manque figé : %s → %s (sha256 %s)" % (decl["chemin"], FIGE_DU_MANQUE, nouveau_sha[:16])


def defauts_du_manque_fige(copie, chemin_du_fige, frontiere):
    """Rend les défauts d'un manque figé pour le monde arrêté de la copie (liste vide : il convient).

    ① RÔLE — La propriété P5 des épreuves, écrite une fois. ② CONTEXTE D'APPEL — `epreuves` (P5 et son sabotage S12).
    ③ ENTRÉE — la copie préparée, le chemin absolu d'un figé, la frontière AAAA-MM-JJ. ④ CONDITIONS D'ENTRÉE — le
    figé est un JSON au contrat CHAMPS_DU_MANQUE_FIGE. ⑤ SORTIE — UNE valeur : liste de textes. [rend: 1]
    ⑥ TRAITEMENT — ① « sha256_du_temoin » égal à l'empreinte du témoin de la copie qu'il nomme · ② aucune séance ≥
    frontière. ⑦ UNITÉ — —. ⑧ POURQUOI — les deux conditions de `confronter_au_manque_fige` et du monde arrêté : un
    figé qui ne vaut pas pour le témoin lu fait refuser la jumelle (TEMOIN DIFFERENT), un figé qui porte une séance des
    30 % en fait entrer une information dans la copie. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit deux fichiers.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    fige = json.load(open(chemin_du_fige, encoding="utf-8"))
    defauts = []
    if fige["sha256_du_temoin"] != sha256(os.path.join(copie, fige["temoin"])):
        defauts.append("témoin différent : %s" % fige["sha256_du_temoin"][:16])
    apres = sorted(d for s in fige["societes"] for d in s["seances"] if d >= frontiere)
    if apres:
        defauts.append("%d séance(s) ≥ %s, dont %s" % (len(apres), frontiere, apres[0]))
    return defauts


def poser_la_fiche_jumelle(copie, frontiere):
    """Ajoute au registre de la copie la fiche jumelle et son tableau validé ; rend (fiche, lignes du tableau).

    ① RÔLE — La vraie stratégie, sous un autre nom, sur le monde arrêté. ② CONTEXTE D'APPEL — `preparer_le_monde`.
    ③ ENTRÉE — la copie, la frontière. ④ CONDITIONS D'ENTRÉE — la ligne MODELE au registre ; son tableau validé.
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — la DERNIÈRE ligne de MODELE recopiée (R-732), id → SID, période →
    « 2000-01-03 -> <dernière séance des cours avant la frontière> », note et nom de répétition ; le tableau de MODELE
    recopié, colonne strategie → SID. ⑦ UNITÉ — —. ⑧ POURQUOI — mêmes réglages, mêmes versions : la vraie taille.
    ⑨ CE QUI CLOCHE — la mention « valide_par » est celle du vrai tableau (Jean-Luc le 04-12-2026), recopiée : elle
    ne vaut validation de rien pour la jumelle. ⑩ EFFET — écrit le registre et le tableau de la copie.
    ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    P, = programmes_de(copie, "PREPARER_LA_MOULINETTE_D_ESSAI")
    derniere = dates_au_dela(os.path.join(copie, P.COURS_DES_VINGT_ANS), "9999-12-31")[1]
    if not derniere or derniere >= frontiere:
        raise Impossible("cours des 20 ans de la copie non tronqués (dernière séance %s)" % derniere)
    reg = os.path.join(copie, "donnees", "cac40_strategies.csv")
    with open(reg, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete, lignes = lecteur.fieldnames, list(lecteur)
    modele = [l for l in lignes if l["id"] == MODELE]
    if not modele:
        raise Impossible("fiche %s absente du registre" % MODELE)
    debut = modele[-1]["periode"].split("->")[0].strip()
    fiche = dict(modele[-1], id=SID, periode="%s -> %s" % (debut, derniere),
                 nom="RÉPÉTITION À BLANC (A-1380 ②) de " + MODELE,
                 note="RÉPÉTITION À BLANC A-1380 ② : monde arrêté au %s, copie jetable ; jamais au registre de main"
                      % frontiere)
    with open(reg, "a", encoding="utf-8", newline="") as f:
        csv.DictWriter(f, fieldnames=entete, lineterminator="\n").writerow(fiche)
    src = os.path.join(copie, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (MODELE, ESSAI))
    with open(src, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        cols, tab = lecteur.fieldnames, [dict(l, strategie=SID) for l in lecteur]
    dst = os.path.join(copie, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI))
    with open(dst, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(tab)
    return fiche, tab


def declarer_la_jumelle(copie, fiche, tableau):
    """Écrit la déclaration datée de la jumelle (grille du tableau, figé des types du contrat de la copie, période de
    conception et pseudo-examen de la VRAIE frontière de JOUER) ; rend la pseudo-frontière.

    ① RÔLE — Que JOUER trouve une combinatoire déclarée et la case des types. ② CONTEXTE D'APPEL — `preparer_le_monde`.
    ③ ENTRÉE — la copie, la fiche, le tableau. ④ CONDITIONS D'ENTRÉE — celles de
    `OUTIL.declarer_une_fiche_factice`. ⑤ SORTIE — UNE valeur : la pseudo-frontière (AAAA-MM-JJ). [rend: 1]
    ⑥ TRAITEMENT — séances du témoin des 20 ans tronqué ; `MODULE_JUGEMENT.frontiere_de_la_fiche(fiche, séances,
    bornes)` (LA frontière de JOUER, R-708) ; la case du figé lue au contrat de la copie dans un processus neuf ;
    `OUTIL.declarer_une_fiche_factice`. ⑦ UNITÉ — dates. ⑧ POURQUOI — l'outil commun des fiches factices (R-708).
    ⑨ CE QUI CLOCHE — la ligne de déclaration de la jumelle n'a de sens que dans la copie. ⑩ EFFET — écrit les
    déclarations de la copie. ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    P, = programmes_de(copie, "PREPARER_LA_MOULINETTE_D_ESSAI")
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json, csv; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C, "
        "MODULE_JUGEMENT as J\n"
        "f = [l for l in csv.DictReader(open('donnees/cac40_strategies.csv', encoding='utf-8')) if l['id'] == %r][-1]\n"
        "s = sorted({l['date'] for l in csv.DictReader(open(%r, encoding='utf-8'))})\n"
        "b = tuple(x.strip() for x in f['periode'].split('->'))\n"
        "print(json.dumps({'case': C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE, 'pf': J.frontiere_de_la_fiche(f, s, b),"
        " 'b': b, 'av': [d for d in s if d < J.frontiere_de_la_fiche(f, s, b)][-1]}))") % (SID, P.COURS_DES_VINGT_ANS)],
        cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    if lu.returncode:
        raise Impossible("frontière de la jumelle non calculée : %s" % lu.stderr[-400:])
    x = json.loads(lu.stdout.strip().splitlines()[-1])
    try:
        OUTIL.declarer_une_fiche_factice(copie, SID, "RÉPÉTITION À BLANC A-1380 ② (copie jetable, monde arrêté)",
                                         OUTIL.grille_du_tableau(tableau), x["case"], "%s..%s" % (x["b"][0], x["av"]),
                                         "%s..%s" % (x["pf"], x["b"][1]))
    except Exception as e:  # noqa: BLE001 — un refus de l'écrivain des déclarations est une impossibilité nommée
        raise Impossible("déclaration de la jumelle refusée : %s: %s" % (type(e).__name__, e))
    return x["pf"]


def preparer_le_monde(copie, epargner=()):
    """Prépare la copie : frontière lue, monde tronqué, figés redéclarés, jumelle posée et déclarée ; rend un résumé.

    ① RÔLE — Tout ce qui précède le jeu. ② CONTEXTE D'APPEL — `tranche`, `mesurer`, les épreuves. ③ ENTRÉE — la
    copie, `epargner` (sabotages seulement). ④ CONDITIONS D'ENTRÉE — copie SANS .git. ⑤ SORTIE — UNE valeur :
    {frontiere, fin_examen, pseudo_frontiere, tronques, figes}. [rend: 1] ⑥ TRAITEMENT — dans l'ordre :
    `lire_la_frontiere` · `tronquer_le_monde` · `redeclarer_les_figes` · `refiger_les_types` · `refiger_le_manque`
    · `poser_la_fiche_jumelle` · `declarer_la_jumelle` · le résumé écrit dans <copie>/REPETITION_A_BLANC.json (relu par une préparation suivante :
    une copie déjà préparée ne l'est pas deux fois). ⑦ UNITÉ — —. ⑧ POURQUOI — sens en tête. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — modifie la copie. ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    if os.path.lexists(os.path.join(copie, ".git")):
        raise Impossible("%s porte .git : la répétition ne prépare qu'une copie jetable" % copie)
    marque = os.path.join(copie, "REPETITION_A_BLANC.json")
    if os.path.isfile(marque):
        return json.load(open(marque, encoding="utf-8"))
    frontiere, fin = lire_la_frontiere(copie)
    coupure, tronques, reculs = frontiere, {}, []
    for _tour in range(TOURS_DE_LA_COUPURE):
        for rel, n in tronquer_le_monde(copie, coupure, fin, epargner).items():
            # un fichier injugeable retiré de la copie porte un texte (`tronquer_le_monde` ⑤), jamais additionné
            avant = tronques.get(rel, 0)
            tronques[rel] = n if isinstance(n, str) or isinstance(avant, str) else avant + n
        sans = operations_sans_facteur(copie, coupure)
        if not sans:
            break
        reculs.append("coupure %s → %s : facteur non mesurable dans le monde arrêté pour %s"
                      % (coupure, min(d for _v, d in sans), ", ".join("%s %s" % tuple(x) for x in sans[:5])))
        coupure = min(d for _v, d in sans)
    else:
        raise Impossible("la coupure recule encore après %d tours : %s" % (TOURS_DE_LA_COUPURE, reculs[-1:]))
    # A-1398 option (a) (décision du Chat du 11-12-2026, application de R-770, à confirmer par Jean-Luc) : les sociétés
    # de l'univers que le monde arrêté ne connaît pas dans l'indice sortent de l'univers et de toutes les données
    absentes, retraits = retirer_les_societes_absentes(copie, epargner)
    for rel, n in retraits.items():
        avant = tronques.get(rel, 0)
        tronques[rel] = n if isinstance(n, str) or isinstance(avant, str) else avant + n
    figes = redeclarer_les_figes(copie, tronques)
    case = refiger_les_types(copie, coupure)
    figes.append(refiger_le_manque(copie))
    fiche, tab = poser_la_fiche_jumelle(copie, coupure)
    pf = declarer_la_jumelle(copie, fiche, tab)
    r = {"frontiere": frontiere, "fin_examen": fin, "coupure": coupure, "reculs_de_la_coupure": reculs,
         "societes_retirees": sorted(absentes), "fichiers_touches_par_le_retrait": len(retraits),
         "pseudo_frontiere": pf, "periode": fiche["periode"], "tronques": tronques, "figes": figes,
         "types_de_marche": case}
    json.dump(r, open(marque, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return r


# ═══════════════════════════════ LES GARDES ═══════════════════════════════

def environnement_garde(journal):
    """Rend l'environnement d'un lancement gardé : le crochet en tête de PYTHONPATH, le journal nommé.

    ① RÔLE — Poser le crochet sous le nom « sitecustomize ». ② CONTEXTE D'APPEL — `lancer_garde`. ③ ENTRÉE — le
    chemin du journal. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT —
    un dossier temporaire à côté du journal, le crochet y est copié sous « sitecustomize.py ». ⑦ UNITÉ — —.
    ⑧ POURQUOI — `site` importe le premier sitecustomize de sys.path. ⑨ CE QUI CLOCHE — en-tête du crochet ⑨.
    ⑩ EFFET — écrit un dossier. ⑪ TERMINAISON — rend la main. [sort: non]"""
    d = os.path.join(os.path.dirname(journal), "crochet")
    os.makedirs(d, exist_ok=True)
    shutil.copyfile(CROCHET, os.path.join(d, "sitecustomize.py"))
    env = dict(os.environ)
    env["PYTHONPATH"] = d + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    env[VARIABLE_DU_JOURNAL] = journal
    return env


def lire_le_journal(journal):
    """Rend la liste des entrées du journal du crochet.

    ① RÔLE — Lire ce que le crochet a noté. ② CONTEXTE D'APPEL — `garde_des_lectures`. ③ ENTRÉE — le chemin.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de dictionnaires ([] si absent). [rend: 1]
    ⑥ TRAITEMENT — une ligne JSON par entrée ; une ligne illisible devient {"e": "ILLISIBLE"}. ⑦ UNITÉ — —.
    ⑧ POURQUOI — une ligne coupée ne doit pas faire tomber la garde, mais se voir. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    if not os.path.isfile(journal):
        return []
    rendu = []
    for l in open(journal, encoding="ascii", errors="replace"):
        try:
            rendu.append(json.loads(l))
        except ValueError:
            rendu.append({"e": "ILLISIBLE", "l": l[:200]})
    return rendu


CODE_PYTHON = (".py", ".pyc", ".pyo", ".so", ".pth")


def est_du_code(chemin):
    """Dit si un chemin ouvert est du code Python (programme, module compilé, bibliothèque), jamais une donnée.

    ① RÔLE — Écarter le code de la garde des lectures. ② CONTEXTE D'APPEL — `garde_des_lectures`. ③ ENTRÉE — un
    chemin. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1] ⑥ TRAITEMENT — extension de code
    (CODE_PYTHON), ou chemin sous un dossier « site-packages » / « dist-packages » / « __pycache__ ». ⑦ UNITÉ — —.
    ⑧ POURQUOI — PA-2 (11-12-2026) : la garde juge désormais toute donnée lue, quel que soit son format ; le code ne
    porte pas de séance. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    c = chemin.lower()
    return c.endswith(CODE_PYTHON) or any(x in c for x in ("site-packages", "dist-packages", "__pycache__"))


def est_du_systeme(chemin):
    """Dit si un chemin ouvert HORS de la copie appartient à l'installation de Python ou au système, jamais au dépôt.

    ① RÔLE — Distinguer, parmi les lectures hors de la copie, celles de l'interpréteur (fuseaux horaires, bibliothèque)
    de celles d'une donnée. ② CONTEXTE D'APPEL — `garde_des_lectures`. ③ ENTRÉE — un chemin absolu.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1] ⑥ TRAITEMENT — le chemin réel est sous
    sys.prefix, sys.base_prefix, sys.exec_prefix, un dossier de zoneinfo.TZPATH (la base des fuseaux que lit
    ZoneInfo), /proc ou /sys, ou est os.devnull. ⑦ UNITÉ — —. ⑧ POURQUOI — PA-2 bis (superviseur R-759 du 11-12-2026, défaut 3) :
    toute lecture hors de la copie est désormais jugée, quel que soit son nom ; MESURÉ le 11-12-2026 (journal du crochet
    de la petite tranche 0/315), la seule lecture hors copie qui n'est pas du code est /usr/share/zoneinfo/Europe/Paris,
    un binaire de la base des fuseaux. Ce sont des PROPRIÉTÉS de l'interpréteur (où il est installé, où il cherche les
    fuseaux), pas une liste de fichiers. ⑨ CE QUI CLOCHE — un fichier de données déposé exprès sous le préfixe de Python
    passerait : la chaîne n'y écrit rien. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import zoneinfo as _zi
    reel = os.path.realpath(chemin)
    racines = {os.path.realpath(x) for x in (sys.prefix, sys.base_prefix, sys.exec_prefix) + tuple(_zi.TZPATH)}
    racines |= {"/proc", "/sys"}
    # /dev entier n'en est PAS : /dev/shm, mémoire partagée où les épreuves et le centre posent leurs copies, est un
    # dossier de données comme un autre ; seul le périphérique nul (os.devnull) est du système
    return reel == os.devnull or any(reel == r or reel.startswith(r.rstrip(os.sep) + os.sep) for r in racines)


def dates_lues(chemin, debut, fin):
    """Rend (entrées datées dans [début, fin], plus grande date, forme) d'un fichier de données, QUEL QUE SOIT son
    format, ou None (aucune valeur datée).

    ① RÔLE — Le jugement par le CONTENU d'un fichier lu par la chaîne (PA-2, PA-2 bis).
    ② CONTEXTE D'APPEL — `garde_des_lectures` ; les épreuves.
    ③ ENTRÉE — un chemin, le début et la fin de la zone comptée (AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : None, ou un triplet (entier, texte, forme parmi « texte », « json », « jsonl », avec
      « .gz » si compressé). [rend: 1]
    ⑥ TRAITEMENT — `entrees_du_fichier` (LE découpage de la troncature, R-708) ; une entrée compte si une de ses
      dates (`date_d_une_valeur` : date ISO, mois ISO, horodatage, en valeur ou en clé) est dans [début, fin].
    ⑦ UNITÉ — entrées.
    ⑧ POURQUOI — PA-2 (11-12-2026) : juger par le contenu, pas par l'extension. PA-2 bis (superviseur R-759 du
      11-12-2026, défauts 1 et 2) : la garde ne voyait qu'une colonne nommée « date » et qu'une date en VALEUR JSON ;
      elle voit maintenant ce que la troncature retire, avec les mêmes fonctions.
    ⑨ CE QUI CLOCHE — `date_d_une_valeur` ⑨ : une date écrite dans une phrase n'est pas une valeur ; un fichier lu
      puis réécrit est jugé sur sa forme finale (en-tête ⑨ ④).
    ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève ContenuInjugeable / OSError (l'appelant rougit). [sort: non]"""
    forme, entrees = entrees_du_fichier(chemin)
    toutes = [d for e in entrees for d in e]
    if not toutes:
        return None
    return sum(1 for e in entrees if any(debut <= d <= fin for d in e)), max(toutes), forme


def garde_des_lectures(entrees, copie, frontiere, fin, exige=LECTEUR_EXIGE):
    """Juge le journal : rend (état, lignes), état ∈ {"VERT", "ROUGE", "IMPOSSIBLE"}.

    ① RÔLE — LA preuve qu'aucune séance des années d'examen n'a été lue. ② CONTEXTE D'APPEL — `tranche`, `mesurer`,
    les épreuves. ③ ENTRÉE — les entrées du journal, la copie, la frontière, la fin des années d'examen, `exige` : le
    programme dont une ligne DEBUT est exigée (LECTEUR_EXIGE par défaut ; les mesures exigent ce programme-ci).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : l'état et les lignes d'explication. [rend: 2]
    ⑥ TRAITEMENT — ① aucune ligne DEBUT d'un processus dont la commande nomme LECTEUR_EXIGE → IMPOSSIBLE (le crochet
    n'a pas tourné là où les cours se lisent) · ② une ligne LANCE d'un Python avec un drapeau de DRAPEAUX_AVEUGLES →
    ROUGE · ③ chaque chemin OUVRE distinct en lecture qui n'est pas du code (`est_du_code`), QUEL QUE SOIT son nom :
    hors de la copie et hors de l'installation de Python ou du système (`est_du_systeme`) → ROUGE ; dans la copie,
    injugeable (`ContenuInjugeable` : binaire, trop gros) → ROUGE ; une entrée datée dans [frontière, fin]
    (`dates_lues`, la propriété de la troncature) → ROUGE · ④ sinon VERT, avec les comptes (PA-2 bis, 11-12-2026).
    ⑦ UNITÉ — fichiers. ⑧ POURQUOI — sens en tête. ⑨ CE QUI CLOCHE — en-tête ⑨ ④ ; un CSV ouvert puis effacé n'est
    plus jugeable : il est compté ROUGE (« disparu »). ⑩ EFFET — lit les CSV notés. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    copie = os.path.realpath(copie)
    debuts = [e for e in entrees if e.get("e") == "DEBUT"]
    if not any(exige in " ".join(e.get("argv") or []) for e in debuts):
        return "IMPOSSIBLE", ["aucune ligne DEBUT du processus %s : le crochet n'a pas tourné où les cours se lisent "
                              "(%d processus notés)" % (exige, len(debuts))]
    rouges = []
    for e in entrees:
        if e.get("e") == "LANCE" and "python" in os.path.basename(str(e.get("x") or (e.get("a") or [""])[0])):
            aveugles = [a for a in (e.get("a") or [])[1:] if a in DRAPEAUX_AVEUGLES or
                        (re.match(r"^-[A-Za-z]+$", a) and any(c in a[1:] for c in "IES"))]
            if aveugles:
                rouges.append("processus Python lancé hors d'atteinte du crochet %s : %s" % (aveugles, e.get("a")[:6]))
    # PA-2 (11-12-2026) : TOUT fichier de données ouvert est jugé PAR SON CONTENU (`dates_lues`), jamais par son
    # extension ; seul le code (programmes Python, bibliothèques) est laissé
    # une ouverture en ÉCRITURE seule (mode sans « r » ni « + », par exemple un fichier « .en_cours » renommé ensuite)
    # n'est pas une lecture ; le mode est noté par le crochet (« m »)
    vus = sorted({e["p"] for e in entrees if e.get("e") == "OUVRE" and not est_du_code(str(e.get("p", "")))
                  and not (isinstance(e.get("m"), str) and "r" not in e["m"] and "+" not in e["m"])})
    dates, sans, formes, systeme = 0, 0, {}, 0
    for p in vus:
        reel = os.path.realpath(p)
        dedans = reel == copie or reel.startswith(copie + os.sep)
        # PA-2 bis (11-12-2026, défaut 3) : hors de la copie, TOUTE lecture qui n'est ni du code ni de l'installation
        # de Python ou du système (`est_du_systeme`) est ROUGE, quel que soit son nom (« .csv », « .parquet »,
        # « .txt »…) : une donnée lue hors de la copie n'a pas été arrêtée à la frontière
        if not dedans:
            if est_du_systeme(reel):
                systeme += 1
            else:
                rouges.append("donnée lue HORS de la copie : %s" % p)
            continue
        if not os.path.isfile(reel):
            rouges.append("fichier lu puis disparu (non jugeable) : %s" % os.path.relpath(reel, copie))
            continue
        try:
            m = dates_lues(reel, frontiere, fin)
        except (ContenuInjugeable, OSError) as e:
            # R-734 : un fichier lu qu'on ne sait pas juger (binaire, trop gros) est REFUSÉ, jamais compté « sans date »
            rouges.append("fichier lu INJUGEABLE (%s) : %s" % (e, os.path.relpath(reel, copie)))
            continue
        if m is None:
            sans += 1
            continue
        dates += 1
        formes[m[2]] = formes.get(m[2], 0) + 1
        if m[0]:
            rouges.append("fichier lu (%s) avec %d entrée(s) datée(s) dans les années d'examen %s..%s : %s"
                          % (m[2], m[0], frontiere, fin, os.path.relpath(reel, copie)))
    lignes = ["%d processus Python notés · %d fichiers non-code distincts lus (%d datés %s, %d sans date, %d de "
              "l'installation de Python ou du système) · années d'examen %s..%s"
              % (len(debuts), len(vus), dates, formes, sans, systeme, frontiere, fin)]
    return ("ROUGE" if rouges else "VERT"), lignes + rouges


def garde_des_produits(dossier, frontiere, fin, pseudo_frontiere):
    """Juge les produits CSV d'une chaîne : rend (état, lignes), état ∈ {"VERT", "ROUGE", "IMPOSSIBLE"}.

    ① RÔLE — Seconde preuve, sur ce qui sort : rien au-delà de la frontière, et les séries d'apprentissage sous la
    pseudo-frontière. ② CONTEXTE D'APPEL — `tranche`, `mesurer`, les épreuves. ③ ENTRÉE — le dossier de la chaîne, la
    frontière, la fin des années d'examen, la pseudo-frontière. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — chaque CSV du
    dossier : tout champ entier de forme AAAA-MM-JJ dans [frontière, fin] → ROUGE ; un fichier de SÉRIES (en-tête du contrat
    SERIE_D_UNE_VERSION_ENVOYEE : colonne « date ») avec une date ≥ pseudo-frontière → ROUGE ; aucun fichier de séries
    → IMPOSSIBLE. ⑦ UNITÉ — dates. ⑧ POURQUOI — JOUER refuse déjà une série qui atteint SA frontière
    (`series_des_versions`, ③) : la garde le vérifie au lieu de le supposer. ⑨ CE QUI CLOCHE — un champ daté sous une
    autre forme (« 15/10/2018 ») n'est pas vu. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
    rouges, series, n = [], 0, 0
    for d, _s, fichiers in os.walk(dossier):
        for f in fichiers:
            if not f.lower().endswith(".csv"):
                continue
            p = os.path.join(d, f)
            n += 1
            with open(p, encoding="utf-8", newline="", errors="replace") as h:
                r = list(csv.reader(h))
            if not r:
                continue
            i = colonne_date(r[0])
            est_serie = i is not None and "id_version" in [x.strip() for x in r[0]]
            series += est_serie
            for ligne in r[1:]:
                for x in ligne:
                    if DATE.match(x) and frontiere <= x <= fin:
                        rouges.append("%s : date %s ≥ frontière %s" % (os.path.relpath(p, dossier), x, frontiere))
                        break
                if est_serie and len(ligne) > i and DATE.match(ligne[i]) and ligne[i] >= pseudo_frontiere:
                    rouges.append("%s : série au %s ≥ pseudo-frontière %s" % (os.path.relpath(p, dossier), ligne[i],
                                                                             pseudo_frontiere))
                if len(rouges) > 20:
                    break
    if not series:
        return "IMPOSSIBLE", ["aucun fichier de séries dans %s (%d CSV) : rien à juger" % (dossier, n)]
    return ("ROUGE" if rouges else "VERT"), ["%d CSV de produits, dont %d de séries" % (n, series)] + rouges[:20]


def lancer_garde(copie, journal, args, delai):
    """Lance un programme Python sous la garde ; rend (code, sortie).

    ① RÔLE — Le seul lancement gardé. ② CONTEXTE D'APPEL — `tranche`, `mesurer`. ③ ENTRÉE — la copie (dossier de
    lancement), le journal, les arguments après « python3 -B », le délai. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : le code (124 au délai) et la sortie entière. [rend: 2] ⑥ TRAITEMENT — subprocess.run
    avec `environnement_garde`. ⑦ UNITÉ — secondes. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du
    programme. ⑪ TERMINAISON — bornée. [sort: non]"""
    try:
        p = subprocess.run([sys.executable, "-B"] + list(args), cwd=copie, capture_output=True, text=True,
                           timeout=delai, env=environnement_garde(journal))
    except subprocess.TimeoutExpired as e:
        return 124, "%s%s\nDÉLAI DE %d s DÉPASSÉ" % (e.stdout or "", e.stderr or "", delai)
    return p.returncode, p.stdout + p.stderr


# ═══════════════════════════════ LES DEUX BOUTS ═══════════════════════════════

def tranche(copie, k, n):
    """Le bout GitHub : prépare le monde, joue la tranche k/N de la jumelle sous la garde, imprime bloc et gardes ;
    rend le code.

    ① RÔLE — USAGE « tranche ». ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la copie, k, N. ④ CONDITIONS D'ENTRÉE —
    copie sans .git. ⑤ SORTIE — UNE valeur : 0 tranche jouée et gardes vertes · 1 une garde rouge · 2 impossible
    (préparation, tranche en échec, garde IMPOSSIBLE). [rend: 1] ⑥ TRAITEMENT — `preparer_le_monde` ;
    « DECOUPER_LA_MOULINETTE.py tranche <copie> SID E01 k N » par `lancer_garde` ; la sortie imprimée telle quelle
    (le bloc y est, `rassembler` le lira) ; `garde_des_lectures` ; `garde_des_produits` sur la chaîne. ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708 : la tranche est celle de MoulIND001, sur la jumelle. ⑨ CE QUI CLOCHE — une tranche sans
    opération rend le code 4 de JOUER : reporté IMPOSSIBLE. ⑩ EFFET — écrit dans la copie. ⑪ TERMINAISON — bornée.
    [sort: non]"""
    copie = os.path.abspath(copie)
    t0 = time.time()
    r = preparer_le_monde(copie)
    print("SOCIÉTÉS RETIRÉES DU MONDE ARRÊTÉ (A-1398 (a), aucun passage dans l'indice avant la coupure) : %d — %s"
          % (len(r.get("societes_retirees", [])), ", ".join(r.get("societes_retirees", [])) or "aucune"), flush=True)
    print("MONDE ARRÊTÉ : frontière %s · pseudo-frontière %s · période de la jumelle %s · %d fichier(s) tronqué(s), "
          "%d ligne(s) retirée(s) · figés redéclarés : %s" % (r["frontiere"], r["pseudo_frontiere"], r["periode"],
                                                              len(r["tronques"]), sum(v for v in r["tronques"].values() if isinstance(v, int)),
                                                              " | ".join(r["figes"]) or "aucun"), flush=True)
    journal = os.path.join(tempfile.mkdtemp(prefix="garde_rab_"), "journal.jsonl")
    code, sortie = lancer_garde(copie, journal, [DECOUPER, "tranche", copie, SID, ESSAI, str(k), str(n)],
                                DELAIS["tranche"])
    print(sortie, flush=True)
    print("TRANCHE %d/%d : code %d en %.0f s" % (k, n, code, time.time() - t0))
    e1, l1 = garde_des_lectures(lire_le_journal(journal), copie, r["frontiere"], r["fin_examen"])
    print("GARDE DES LECTURES : %s — " % e1 + " · ".join(l1[:1]))
    for x in l1[1:]:
        print("  " + x)
    e2, l2 = garde_des_produits(os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI)), r["frontiere"],
                                r["fin_examen"], r["pseudo_frontiere"])
    print("GARDE DES PRODUITS : %s — " % e2 + " · ".join(l2[:1]))
    for x in l2[1:]:
        print("  " + x)
    if "ROUGE" in (e1, e2):
        return 1
    return 0 if code == 0 and e1 == e2 == "VERT" else 2


def resultats_assembles(copie):
    """Rend le chemin du résultat ASSEMBLÉ de la chaîne de la jumelle (e2), ou lève Impossible.

    ① RÔLE — Trouver le fichier que l'étape « assembler » (ou « rassembler ») a écrit. ② CONTEXTE D'APPEL — `main`,
    mode « mesures ». ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — l'assemblage a eu lieu. ⑤ SORTIE — UNE valeur : le
    chemin. [rend: 1] ⑥ TRAITEMENT — dans CHAINE_<SID>_<ESSAI>/e2 : les CSV qui ne sont ni une tranche (« tranche_ »)
    ni un fichier de séries (« SERIES ») ; exactement un. ⑦ UNITÉ — —. ⑧ POURQUOI — le nom n'est écrit qu'à un endroit
    (JOUER_LES_VERSIONS.assembler) : on le cherche par propriété. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit le dossier.
    ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    e2 = os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI), "e2")
    c = sorted(f for f in os.listdir(e2) if f.endswith(".csv") and not f.startswith("tranche_") and "SERIES" not in f)
    if len(c) != 1:
        raise Impossible("résultat assemblé introuvable ou multiple dans %s : %s" % (e2, c))
    return os.path.join(e2, c[0])


def mesures_du_juge(copie, resultats, envoyees, pf, frontiere):
    """Les mesures du juge à cette taille, par ses vraies fonctions ; rend le dictionnaire des chiffres.

    ① RÔLE — Ce que rend le juge : N, méthode, groupes, k, barres, contrôle 1. ② CONTEXTE D'APPEL — `main`, modes
    internes « mesures » (lancé par `mesurer`, sous la garde : le résultat assemblé, les envoyées du tri) et
    « mesures-tranche » (la petite tranche locale : le fichier d'UNE tranche, ses versions toutes prises pour
    envoyées). ③ ENTRÉE — la copie, le fichier de résultats, les versions envoyées, la pseudo-frontière, la frontière.
    ④ CONDITIONS D'ENTRÉE — les séries sont à côté du fichier de résultats (CONTRATS.chemin_des_series_a_cote). ⑤ SORTIE — UNE
    valeur : dictionnaire. [rend: 1] ⑥ TRAITEMENT — ① séries des 70 % lues par `KR.lire_les_series_par_version(…,
    pseudo-frontière)` · ② versions JOUÉES = les lignes du résultat assemblé · ③ complétion des versions sans série par
    `JUGER_UNE_FICHE.series_de_toutes_les_versions_jouees` · ④ alignement `KR.aligner_sur_le_calendrier` ·
    ⑤ `KR.regrouper_en_disant_la_methode` → groupes, méthode, raison · ⑥ k : `KR.compter_les_essais(séries des
    envoyées, …, entrees_du_registre=[])` · ⑦ barres : chaque clé de `J.table_de_la_loi_et_des_seuils_en_attente`
    par `J.seuil_de_la_loi(table, clé, k)` · ⑧ contrôle 1 : sa part structurelle (`controle_1`). ⑦ UNITÉ — voir chaque
    clé. ⑧ POURQUOI — R-708 : `_donnees_du_sharpe_de_l_envoi` et `_sharpe_degonfle` exigent un dépôt jugé (J1PREP, regard) ;
    on appelle les fonctions qu'elles appellent, dans le même ordre. ⑨ CE QUI CLOCHE — en-tête ⑨ ② ③ ; le pseudo-examen
    n'est pas joué (⑧ de `controle_1`). ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main ; ONC borné (A-1173). [sort: non]"""
    C, KR, J, JF = programmes_de(copie, "CONTRATS_DES_FICHIERS", "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE",
                                 "MODULE_JUGEMENT", "JUGER_UNE_FICHE")
    jouees = [l["id_version"] for l in csv.DictReader(open(resultats, encoding="utf-8"))]
    par_version, r = KR.lire_les_series_par_version(C.chemin_des_series_a_cote(resultats), pf)
    if par_version is None:
        raise Impossible("séries des 70 %% illisibles : %s" % r)
    par_version, plates, r_c = JF.series_de_toutes_les_versions_jouees(par_version, jouees)
    if par_version is None:
        raise Impossible("complétion des séries : %s" % r_c)
    cal = sorted({d for v in jouees for d in par_version[v]})
    if cal and cal[-1] >= pf:
        raise Impossible("série au %s ≥ pseudo-frontière %s" % (cal[-1], pf))
    gains = {v: KR.aligner_sur_le_calendrier(par_version[v], cal) for v in jouees}
    t0 = time.time()
    groupes, methode, r_m = KR.regrouper_en_disant_la_methode(list(jouees), gains, None)
    m = {"versions_jouees": len(jouees), "versions_plates": plates, "seances_des_series": len(cal),
         "premiere_seance": cal[0] if cal else None, "derniere_seance": cal[-1] if cal else None,
         "N_groupes": len(groupes), "methode": methode, "raison_de_la_methode": r_m,
         "duree_du_regroupement_s": round(time.time() - t0, 1), "versions_envoyees": len(envoyees),
         "taille_des_groupes": sorted((len(g) for g in groupes), reverse=True)[:10]}
    touches = [g for g in groupes if any(v in set(envoyees) for v in g)]
    m["groupes_avec_une_envoyee"] = len(touches)
    if envoyees:
        d = KR.compter_les_essais([gains[v] for v in envoyees], copie,
                                  datetime.datetime.now(PARIS).isoformat(timespec="seconds"), entrees_du_registre=[])
        m["k"], m["k_des_versions"] = d["k"], d["k_des_versions"]
    else:
        m["k"] = None
    table = J.table_de_la_loi_et_des_seuils_en_attente(copie)
    m["barres"] = {}
    for cle in sorted(table or {}):
        v, raison = J.seuil_de_la_loi(table, cle, m["k"])
        m["barres"][cle] = v if v is not None else "— " + raison[:120]
    m["controle_1"] = controle_1(envoyees, groupes, {v: not any(gains[v]) for v in jouees})
    return m


def controle_1(envoyees, groupes, plates_par_version):
    """Dit, AVANT tout jeu des séances d'examen, si le contrôle 1 rendra INCONNU à coup sûr ; rend un dictionnaire.

    ① RÔLE — A-1380 ④ à la taille réelle : le contrôle 1 (Sharpe dégonflé par groupes) rend-il INCONNU ?
    ② CONTEXTE D'APPEL — `mesures_du_juge`. ③ ENTRÉE — les versions envoyées, les groupes (sur les versions jouées),
    {version : vrai si sa série d'apprentissage est plate}. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur :
    {N, groupes_avec_une_envoyee, verdict, raison}. [rend: 1] ⑥ TRAITEMENT — la règle de
    `MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes` (lue, pas recopiée en calcul) : N = 1 → jamais INCONNU pour
    cette raison ; N ≥ 2 et moins de DEUX groupes contenant une version envoyée → V n'existe pas : « INCONNU CERTAIN » ;
    sinon « DÉPEND DES SÉANCES D'EXAMEN » (INCONNU seulement si moins de deux de ces groupes ont un Sharpe défini, ce
    qui ne se sait qu'après le jeu). ⑦ UNITÉ — groupes. ⑧ POURQUOI — A-1380 ④ (décision de Jean-Luc du 10-12-2026 à
    18h44) : « le CONTRÔLE 1 rend INCONNU quand une seule famille de versions est envoyée au juge » — V se calcule sur
    les seules versions envoyées, N sur toutes les versions jouées. MESURÉ le 10-12-2026 : rejouer les envoyées sur le
    pseudo-examen est REFUSÉ par le juge lui-même (JUGE_DES_STRATEGIES._garde_du_regard_unique : « séances jouées de
    2012-11-02 à 2018-05-11 … dans les 30 % de la fiche … sans reçu d'inscription au registre des essais (R-505 ③) ») ;
    la répétition ne fabrique pas de reçu (contourner la garde du regard unique n'est pas à l'agent de le décider) :
    elle mesure la part STRUCTURELLE du contrôle 1, celle qui ne dépend pas des séances d'examen. ⑨ CE QUI CLOCHE — la
    part « dépend des séances d'examen » reste non mesurée : la mesurer demande soit la vraie porte sur un dépôt
    jetable (J1PREP, branche des regards jetable), soit une décision de Jean-Luc sur un jeton de répétition.
    ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    env = set(envoyees)
    touches = [g for g in groupes if env & set(g)]
    if len(groupes) <= 1:
        verdict, raison = "PAS INCONNU PAR LES GROUPES", "N = %d : le calcul se passe de V" % len(groupes)
    elif len(touches) < 2:
        verdict, raison = "INCONNU CERTAIN", ("N = %d groupes, mais %d seul(s) contien(nen)t une version envoyée : V "
                                              "n'existe pas (A-1380 ④)" % (len(groupes), len(touches)))
    else:
        verdict, raison = "DÉPEND DES SÉANCES D'EXAMEN", ("%d groupes contiennent une version envoyée sur N = %d"
                                                           % (len(touches), len(groupes)))
    return {"N": len(groupes), "groupes_avec_une_envoyee": len(touches), "verdict": verdict, "raison": raison,
            "envoyees_a_serie_plate": sum(1 for v in envoyees if plates_par_version.get(v))}


def mesurer_une_tranche(copie, k):
    """Les mesures du juge sur UNE tranche jouée, sous la garde ; rend le code.

    ① RÔLE — USAGE « mesurer-une-tranche » : éprouver l'outillage des mesures à petite taille. ② CONTEXTE D'APPEL —
    `main`. ③ ENTRÉE — la copie où la tranche k a été jouée, k. ④ CONDITIONS D'ENTRÉE — REPETITION_A_BLANC.json et
    e2/tranche_<k>.csv dans la copie. ⑤ SORTIE — UNE valeur : 0, 1 (garde rouge), 2 (impossible). [rend: 1]
    ⑥ TRAITEMENT — ce programme en mode interne « mesures-tranche » par `lancer_garde` ; les deux gardes, la garde des
    lectures exigeant la ligne DEBUT de ce programme-ci (les mesures ne lancent pas JOUER). ⑦ UNITÉ — —. ⑧ POURQUOI —
    la machine locale n'a que 2 processeurs (consigne du 10-12-2026) : la taille réelle se mesure sur GitHub.
    ⑨ CE QUI CLOCHE — les envoyées sont TOUTES les versions de la tranche (aucun tri). ⑩ EFFET — écrit un journal
    temporaire. ⑪ TERMINAISON — bornée. [sort: non]"""
    copie = os.path.abspath(copie)
    r = json.load(open(os.path.join(copie, "REPETITION_A_BLANC.json"), encoding="utf-8"))
    journal = os.path.join(tempfile.mkdtemp(prefix="garde_rab_m_"), "journal.jsonl")
    code, dit = lancer_garde(copie, journal, [os.path.abspath(__file__), "mesures-tranche", copie, str(k)],
                             DELAIS["tranche"])
    print(dit[-8000:], flush=True)
    e1, l1 = garde_des_lectures(lire_le_journal(journal), copie, r["frontiere"], r["fin_examen"],
                                exige=os.path.basename(__file__))
    e2, l2 = garde_des_produits(os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI)), r["frontiere"], r["fin_examen"],
                                r["pseudo_frontiere"])
    for nom, e, l in (("LECTURES", e1, l1), ("PRODUITS", e2, l2)):
        print("GARDE DES %s : %s — %s" % (nom, e, " · ".join(l[:1])))
        for x in l[1:]:
            print("  " + x)
    if "ROUGE" in (e1, e2):
        return 1
    return 0 if code == 0 and e1 == e2 == "VERT" else 2


def mesurer(racine, n, sorties):
    """Le bout centre : copie neuve, monde arrêté, ⓪ ①, rassembler, trier, puis les mesures sous la garde ; rend le
    code.

    ① RÔLE — USAGE « mesurer ». ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine (jamais écrite), N, les sorties des
    tranches. ④ CONDITIONS D'ENTRÉE — environ 0,5 Go libre sous le dossier temporaire. ⑤ SORTIE — UNE valeur : 0, 1
    (garde rouge), 2 (impossible, dont une tranche manquante). [rend: 1] ⑥ TRAITEMENT — copie (sans .git, etudes/ ni
    __pycache__) ; `preparer_le_monde` ; sous la garde : enchaîneur « preparer », « decliner », DECOUPER « rassembler »,
    enchaîneur « assembler » puis « trier » (« assembler » oublié dans la première écriture, trouvé à la relecture du
    10-12-2026 : « trier » exige le témoin 2-assembler, ENCHAINER_LA_MOULINETTE.EXIGEES), puis ce programme en mode interne « mesures » (les fonctions du juge dans un processus
    gardé) ; les deux gardes ; le JSON des mesures imprimé. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 (l'assemblage et le tri de
    la chaîne). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous un dossier temporaire, effacé. ⑪ TERMINAISON — bornée.
    [sort: non]"""
    base = tempfile.mkdtemp(prefix="rab_mesure_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    try:
        copie = os.path.join(base, "copie")
        shutil.copytree(racine, copie, ignore=shutil.ignore_patterns(".git", "etudes", "__pycache__"))
        r = preparer_le_monde(copie)
        journal = os.path.join(base, "journal.jsonl")
        etapes = [[ENCH, copie, SID, ESSAI, "preparer"], [ENCH, copie, SID, ESSAI, "decliner"],
                  [DECOUPER, "rassembler", copie, SID, ESSAI, str(n)] + [os.path.abspath(s) for s in sorties],
                  [ENCH, copie, SID, ESSAI, "assembler"], [ENCH, copie, SID, ESSAI, "trier"]]
        for a in etapes:
            code, dit = lancer_garde(copie, journal, a, DELAIS["court"])
            print("%s → code %d · %s" % (" ".join(os.path.basename(x) for x in a[:5]), code,
                                         (dit.strip().splitlines() or [""])[-1][:300]), flush=True)
            if code:
                print(dit[-3000:])
                return 2
        tri = os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI), "e3", "TRI_%s_%s.csv" % (SID, ESSAI))
        envoyees = [l["id_version"] for l in csv.DictReader(open(tri, encoding="utf-8"))]
        code, dit = lancer_garde(copie, journal, [os.path.abspath(__file__), "mesures", copie, json.dumps(envoyees)],
                                 DELAIS["tranche"])
        print(dit[-6000:], flush=True)
        e1, l1 = garde_des_lectures(lire_le_journal(journal), copie, r["frontiere"], r["fin_examen"])
        e2, l2 = garde_des_produits(os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI)), r["frontiere"],
                                    r["fin_examen"], r["pseudo_frontiere"])
        for nom, e, l in (("LECTURES", e1, l1), ("PRODUITS", e2, l2)):
            print("GARDE DES %s : %s — %s" % (nom, e, " · ".join(l[:1])))
            for x in l[1:]:
                print("  " + x)
        if "ROUGE" in (e1, e2):
            return 1
        return 0 if code == 0 and e1 == e2 == "VERT" else 2
    finally:
        shutil.rmtree(base, ignore_errors=True)


# ═══════════════════════════════ LES ÉPREUVES ET LEURS SABOTAGES ═══════════════════════════════

def epreuves(racine):
    """Éprouve la préparation et les gardes sur de vrais fichiers, avec des sabotages qui doivent mordre ; rend le code.

    ① RÔLE — R-731 : chaque garde rougit quand on retire ce qu'elle garde. ② CONTEXTE D'APPEL — `main`, « --saboter ».
    ③ ENTRÉE — la racine (jamais écrite). ④ CONDITIONS D'ENTRÉE — environ 0,5 Go libre. ⑤ SORTIE — UNE valeur : 0
    tout tient et tout sabotage mord · 1 sinon · 2 impossible. [rend: 1] ⑥ TRAITEMENT — une copie préparée
    (`preparer_le_monde`) ; P1 frontière lue, coupure ≤ frontière, pseudo-frontière avant la coupure ; P2 aucun CSV daté
    de la copie n'a de ligne dans les années d'examen (MESURÉ sur toute la copie, pas supposé) ; P3 le témoin des 20 ans
    de la copie est un PRÉFIXE EXACT, à l'octet, de celui de la racine ; P4 plus aucune opération au facteur non
    mesurable avant la coupure (`operations_sans_facteur`) ; G1 un processus gardé lit le témoin tronqué et les
    déclarations : VERT ; puis les SABOTAGES, chacun doit changer le verdict : S1 le témoin NON tronqué de la racine lu
    → ROUGE (hors de la copie) · S2 le fichier de l'indice tel qu'au dépôt, posé dans la copie et lu → ROUGE · S3 une
    table d'ÉVÉNEMENTS non tronquée (ajustements de Yahoo) lue → ROUGE · S4 crochet absent → IMPOSSIBLE · S5 un
    enfant lancé « python3 -I » → ROUGE · G2 produits sous la pseudo-frontière : VERT · S6 une ligne de série à la
    pseudo-frontière → ROUGE · S7 une date d'examen dans un produit → ROUGE · S8 aucun fichier de séries → IMPOSSIBLE
    · S9 troncature neutralisée (coupure lointaine) sur le vrai fichier de l'indice → la mesure de P2 y voit des dates
    d'examen · S10 une ligne injectée à la frontière EXACTE dans une copie du témoin tronqué, lue → ROUGE (témoin S10t :
    la même ligne à la dernière séance avant la frontière → VERT) · S11 un fichier ÉPARGNÉ par `tronquer_le_monde`
    (paramètre `epargner`) sur un petit monde de deux vrais fichiers → la mesure de P2 le trouve, lui seul (témoin
    S11t : rien d'épargné, rien trouvé) · P5 le manque figé déclaré dans la copie vaut pour son témoin tronqué et ne
    porte aucune séance des 30 % (`defauts_du_manque_fige`) · S12 le figé réel de main, non refait → P5 le refuse. PA-2 bis (11-12-2026) : P2 mesure TOUT fichier
    non-code ; S16 colonne renommée sans « date » (vraie ligne de TABLE_DES_DIVIDENDES.csv) → ROUGE et retirée, témoin
    S16t → VERT · S17 date en clé JSON · S18 horodatage numérique (S18t témoin, S18a prix alignés) · S19 lectures
    .parquet et .txt hors de la copie → ROUGE, S19c binaire dans la copie → ROUGE · S20 la même règle en CSV et en JSON
    (vraies lignes de PASSAGES_DANS_LE_CAC40.csv), S20b entrée JSON du 2024-06-10 retirée, S20c ligne antérieure des
    dividendes gardée.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 : un jeu d'épreuves se sabote contre sa propre correction. ⑨ CE QUI
    CLOCHE — le lecteur gardé de G1 et S1-S5 est un petit programme qui porte le NOM de LECTEUR_EXIGE (sinon la garde
    rend IMPOSSIBLE) ; JOUER lui-même est gardé dans « tranche ». ⑩ EFFET — dossier temporaire effacé.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    base = tempfile.mkdtemp(prefix="rab_epreuves_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    echecs = []

    def attendre(nom, obtenu, attendu, detail=""):
        """Note un cas. ① RÔLE — comparer. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — nom, obtenu, attendu, détail.
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — affiche ; écart → `echecs`.
        ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — affiche. ⑪ TERMINAISON — rend la main.
        [sort: non]"""
        ok = obtenu == attendu
        print("%s %s : obtenu %s, attendu %s%s" % ("OK " if ok else "ÉCHEC", nom, obtenu, attendu,
                                                   (" — " + detail) if detail else ""), flush=True)
        if not ok:
            echecs.append(nom)

    try:
        copie = os.path.join(base, "copie")
        shutil.copytree(racine, copie, ignore=shutil.ignore_patterns(".git", "etudes", "__pycache__"))
        P, = programmes_de(racine, "PREPARER_LA_MOULINETTE_D_ESSAI")
        # PA-2 bis (11-12-2026) : les épreuves de la PROPRIÉTÉ (S16 à S20) passent AVANT la préparation, sur la copie
        # brute, à la frontière lue (cp = frontière) : elles ne dépendent pas du monde arrêté, et leur verdict reste
        # visible même quand la préparation rend CONTRÔLE IMPOSSIBLE
        f, fin = lire_la_frontiere(racine)
        cp = f
        lecteur = os.path.join(base, LECTEUR_EXIGE)
        open(lecteur, "w").write("import sys, subprocess\nfor p in sys.argv[1:]:\n"
                                 "    if p.startswith('-'): subprocess.run([sys.executable] + p.split(',') + "
                                 "['-c', 'open(%r).read()' % sys.argv[1]])\n"
                                 "    else: open(p, encoding='utf-8').read()\n")

        def juger(fichiers, env=True, drapeaux=()):
            """Lance le lecteur gardé et juge. ① RÔLE — un jeu court gardé. ② CONTEXTE D'APPEL — `epreuves`.
            ③ ENTRÉE — fichiers lus, garde posée ou non, drapeaux d'un enfant. ④ CONDITIONS D'ENTRÉE — —.
            ⑤ SORTIE — UNE valeur : l'état. [rend: 1] ⑥ TRAITEMENT — `lancer_garde` ou lancement nu ;
            `garde_des_lectures`. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lance.
            ⑪ TERMINAISON — bornée. [sort: non]"""
            j = os.path.join(tempfile.mkdtemp(dir=base), "journal.jsonl")
            args = [lecteur] + list(fichiers) + [",".join(drapeaux)] * bool(drapeaux)
            if env:
                lancer_garde(copie, j, args, DELAIS["court"])
            else:
                subprocess.run([sys.executable, "-B"] + args, cwd=copie, capture_output=True, timeout=60)
            return garde_des_lectures(lire_le_journal(j), copie, f, fin)[0]

        # ═══ PA-2 bis (superviseur R-759 du 11-12-2026, « RUSTINE, À REPRENDRE ») : les cinq sabotages demandés ═══
        # Chaque cas porte sur la PROPRIÉTÉ « valeur datée » (`date_d_une_valeur`) et la règle unique (`a_retirer`) ;
        # R-732 : S16 et S20 prennent de VRAIES lignes de donnees/TABLE_DES_DIVIDENDES.csv et de
        # donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv.
        def vraies_lignes(rel, colonne):
            """Rend (en-tête, première ligne datée des années d'examen, première ligne antérieure à la coupure) d'un
            vrai fichier, la date lue dans `colonne`. ① RÔLE — R-732. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — chemin
            relatif à la racine, nom de colonne. ④ CONDITIONS D'ENTRÉE — le fichier a les deux sortes de lignes.
            ⑤ SORTIE — TROIS valeurs. [rend: 3] ⑥ TRAITEMENT — csv. ⑦ UNITÉ — —. ⑧ POURQUOI — R-732. ⑨ CE QUI
            CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
            with open(os.path.join(racine, rel), encoding="utf-8", newline="") as h:
                lignes = list(csv.reader(h))
            i = lignes[0].index(colonne)
            dans = next((l for l in lignes[1:] if f <= l[i][:10] <= fin), None)
            avant = next((l for l in lignes[1:] if l[i][:10] and l[i][:10] < cp), None)
            if not (dans and avant):
                raise Impossible("vraies lignes introuvables dans %s" % rel)
            return lignes[0], dans, avant

        def ecrire_csv(chemin, entete, lignes):
            """Écrit un CSV. ① RÔLE — poser un cas. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — chemin, en-tête,
            lignes. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — csv.writer.
            ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit. ⑪ TERMINAISON — rend la main.
            [sort: non]"""
            with open(chemin, "w", encoding="utf-8", newline="") as h:
                csv.writer(h, lineterminator="\n").writerows([entete] + lignes)

        def cas_sur_fichier(nom, nom_f, poser, garde_attendue, retirees_attendues):
            """Pose un fichier DANS la copie, le fait lire sous la garde, puis le tronque. ① RÔLE — un sabotage complet
            (garde ET troncature). ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — nom, nom du fichier, fonction qui
            l'écrit, verdict de garde attendu, entrées retirées attendues. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune
            valeur. [rend: 0] ⑥ TRAITEMENT — `juger` puis `tronquer_un_fichier` à la coupure, puis `dates_au_dela`
            (plus rien dans la zone). ⑦ UNITÉ — entrées. ⑧ POURQUOI — la garde et la troncature lisent la même
            propriété (R-708) : les deux doivent mordre. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit puis efface un fichier de
            la copie. ⑪ TERMINAISON — bornée. [sort: non]"""
            pose = os.path.join(copie, "donnees", nom_f)
            poser(pose)
            attendre(nom + " — garde", juger([pose]), garde_attendue)
            n = tronquer_un_fichier(pose, cp, fin)
            reste = (dates_au_dela(pose, f, fin) or (0,))[0]
            attendre(nom + " — troncature", (n, reste), (retirees_attendues, 0))
            os.remove(pose)

        e_div, l_div_exam, l_div_avant = vraies_lignes("donnees/TABLE_DES_DIVIDENDES.csv", "date_detachement")
        renomme = ["colonne_%d" % k for k in range(len(e_div))]     # aucun nom ne contient « date »
        cas_sur_fichier("S16 colonne renommée sans « date » (vraie ligne des dividendes des années d'examen)",
                        "SABOTAGE_DIVIDENDES_RENOMMES.csv",
                        lambda c: ecrire_csv(c, renomme, [l_div_avant, l_div_exam]), "ROUGE", 1)
        cas_sur_fichier("S16t témoin : la même table renommée, la seule ligne antérieure",
                        "SABOTAGE_DIVIDENDES_RENOMMES.csv",
                        lambda c: ecrire_csv(c, renomme, [l_div_avant]), "VERT", 0)
        cas_sur_fichier("S17 date en CLÉ JSON (la frontière exacte)", "SABOTAGE_CLE.json",
                        lambda c: open(c, "w").write(json.dumps({"ALO": {"2000-01-03": 1.0, f: 2.0}})), "ROUGE", 1)
        horo = int(datetime.datetime.strptime(f, "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc).timestamp())
        cas_sur_fichier("S18 horodatage numérique (la frontière en secondes, axe et prix alignés)", "SABOTAGE_HORO.json",
                        lambda c: open(c, "w").write(json.dumps({"timestamp": [946886400, horo],
                                                                 "close": [1.0, 2.0]})), "ROUGE", 1)
        cas_sur_fichier("S18t témoin : le même horodatage la veille de la coupure", "SABOTAGE_HORO.json",
                        lambda c: open(c, "w").write(json.dumps({"timestamp": [946886400, horo - 86400 * 200],
                                                                 "close": [1.0, 2.0]})), "VERT", 0)
        # S18 suite : l'alignement — les prix parallèles perdent le même rang que l'axe
        pose = os.path.join(base, "s18.json")
        open(pose, "w").write(json.dumps({"timestamp": [946886400, horo], "close": [1.0, 2.0]}))
        tronquer_un_fichier(pose, cp, fin)
        attendre("S18a les prix parallèles à l'axe perdent le même rang", json.load(open(pose)),
                 {"timestamp": [946886400], "close": [1.0]})
        # S19 : des lectures HORS de la copie qui ne sont pas des CSV — un .parquet (binaire) et un .txt sans date
        dehors = tempfile.mkdtemp(prefix="rab_dehors_")
        try:
            for nom, nom_f, octets in (("S19 lecture d'un .parquet hors de la copie", "x.parquet", b"PAR1\x00\x01\xff"),
                                       ("S19b lecture d'un .txt sans date hors de la copie", "x.txt", b"bonjour\n")):
                q = os.path.join(dehors, nom_f)
                open(q, "wb").write(octets)
                attendre(nom, juger([q]), "ROUGE")
        finally:
            shutil.rmtree(dehors, ignore_errors=True)
        pose = os.path.join(copie, "donnees", "SABOTAGE_BINAIRE.parquet")
        open(pose, "wb").write(b"PAR1\x00\x01\xff")
        attendre("S19c un binaire lu DANS la copie (injugeable)", juger([pose]), "ROUGE")
        os.remove(pose)
        # S20 : la MÊME règle pour le CSV et le JSON — de vraies lignes de PASSAGES_DANS_LE_CAC40.csv (une période
        # antérieure, une à cheval sur l'examen, une postérieure) et un dividende antérieur couvert jusqu'au 2026 :
        # les dates gardées doivent être les mêmes dans les deux formats, et rien ≥ coupure sauf une date d'APRÈS
        # l'examen portée par une entrée antérieure
        e_pas, l_pas_exam, l_pas_avant = vraies_lignes("donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv",
                                                       "derniere_seance")
        with open(os.path.join(racine, "donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv"), encoding="utf-8") as h:
            l_pas_apres = next(l for l in csv.reader(h) if l and l[2][:4].isdigit() and l[2] >= "2024-01-01")
        lignes = [l_pas_avant, l_pas_exam, l_pas_apres]
        q_csv, q_json = os.path.join(base, "s20.csv"), os.path.join(base, "s20.json")
        ecrire_csv(q_csv, e_pas, lignes)
        open(q_json, "w").write(json.dumps([dict(zip(e_pas, l)) for l in lignes]))
        n_csv, n_json = tronquer_un_fichier(q_csv, cp, fin), tronquer_un_fichier(q_json, cp, fin)
        g_csv = sorted(d for e in entrees_du_fichier(q_csv)[1] for d in e)
        g_json = sorted(d for e in entrees_du_fichier(q_json)[1] for d in e)
        attendre("S20 règle unique : CSV et JSON gardent les mêmes dates, retirent le même nombre d'entrées",
                 (g_csv == g_json, n_csv, n_json), (True, 2, 2), "gardées %s" % g_csv)
        open(q_json, "w").write(json.dumps({"x": [["2017-01-02", 1], ["2024-06-10", 1], [f, 1]]}))
        tronquer_un_fichier(q_json, cp, fin)
        attendre("S20b une entrée JSON du 2024-06-10 (après l'examen) est retirée, comme en CSV",
                 json.load(open(q_json)), {"x": [["2017-01-02", 1]]})
        ecrire_csv(q_csv, e_div, [l_div_avant, l_div_exam])
        n = tronquer_un_fichier(q_csv, cp, fin)
        with open(q_csv, encoding="utf-8", newline="") as h:
            restees = list(csv.reader(h))
        attendre("S20c dividendes : la ligne des 30 % retirée, l'antérieure (« couverte_jusqu_au » 2026) GARDÉE intacte",
                 (n, restees), (1, [e_div, l_div_avant]))
        # S20d : une PÉRIODE à cheval (vraie ligne de PASSAGES_DANS_LE_CAC40.csv, sortie dans les années d'examen) :
        # gardée, sa seule date ≥ coupure vidée — le monde arrêté la sait dans l'indice, sortie inconnue
        ecrire_csv(q_csv, e_pas, [l_pas_exam])
        tronquer_un_fichier(q_csv, cp, fin)
        with open(q_csv, encoding="utf-8", newline="") as h:
            restees = list(csv.reader(h))
        attendre("S20d période à cheval (vraie ligne des passages) : gardée, date de sortie vidée",
                 restees[1], [("" if cp <= (date_d_une_valeur(x) or "0") <= fin else x) for x in l_pas_exam],
                 "%s → %s" % (l_pas_exam[:4], restees[1][:4]))
        r = preparer_le_monde(copie)
        f, fin, cp, pf = r["frontiere"], r["fin_examen"], r["coupure"], r["pseudo_frontiere"]
        attendre("P1 frontière lue, coupure ≤ frontière, pseudo-frontière avant la coupure",
                 bool(DATE.match(f) and pf < cp <= f), True, "%s / %s / %s ; reculs : %s"
                 % (f, cp, pf, " | ".join(r["reculs_de_la_coupure"]) or "aucun"))
        # P2 (PA-2 bis, 11-12-2026) : TOUT fichier non-code de la copie, quel que soit son nom ou son format, est
        # mesuré par `dates_au_dela` (la propriété « valeur datée ») ; un fichier injugeable qui reste est un reste
        restes = []
        for d, sous, fs in os.walk(copie):
            sous[:] = [x for x in sous if not x.startswith("CHAINE_")]
            for x in fs:
                q = os.path.join(d, x)
                if est_du_code(q) or os.path.islink(q):
                    continue
                try:
                    m = dates_au_dela(q, f, fin)
                except ContenuInjugeable as e:
                    m = (1, "injugeable : %s" % e)
                if m and m[0]:
                    restes.append(os.path.relpath(q, copie))
        attendre("P2 aucun fichier non-code de la copie n'a d'entrée datée dans les années d'examen", restes[:10], [],
                 "%d fichiers tronqués ou retirés" % len(r["tronques"]))
        a = open(os.path.join(racine, P.COURS_DES_VINGT_ANS), "rb").read()
        b = open(os.path.join(copie, P.COURS_DES_VINGT_ANS), "rb").read()
        attendre("P3 témoin tronqué = préfixe exact du vrai", a.startswith(b) and len(b) < len(a), True,
                 "%d → %d octets" % (len(a), len(b)))
        attendre("P4 plus aucune opération au facteur non mesurable avant la coupure",
                 operations_sans_facteur(copie, cp), [])
        P5_args = (os.path.join(copie, FIGE_DU_MANQUE), f)
        attendre("P5 le manque figé déclaré dans la copie vaut pour son témoin tronqué, aucune séance des 30 %",
                 defauts_du_manque_fige(copie, *P5_args), [], " | ".join(x for x in r["figes"] if "manque" in x))
        CF, = programmes_de(racine, "CONTRATS_DES_FICHIERS")     # le figé RÉEL, tel que main le déclare
        reel = os.path.join(racine, CF.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR["chemin"])
        attendre("S12 le figé RÉEL (non refait) déclaré dans le monde arrêté : P5 le refuse",
                 bool(defauts_du_manque_fige(copie, reel, f)), True, os.path.basename(reel))
        t_copie = os.path.join(copie, P.COURS_DES_VINGT_ANS)
        decl = os.path.join(copie, "donnees", "DECLARATIONS_DATEES.csv")
        attendre("G1 lecture gardée du témoin tronqué et des déclarations", juger([t_copie, decl]), "VERT")
        attendre("S1 lecture du vrai témoin (hors de la copie)", juger([os.path.join(racine, P.COURS_DES_VINGT_ANS)]),
                 "ROUGE")
        for nom, rel in (("S2 indice tel qu'au dépôt, posé dans la copie et lu", "donnees/sources_indice/INDICE_CAC40.csv"),
                         ("S3 table d'événements non tronquée, lue", "donnees/sources_yahoo/AJUSTEMENTS_DE_YAHOO.csv")):
            pose = os.path.join(copie, os.path.dirname(rel), "SABOTAGE_" + os.path.basename(rel))
            shutil.copyfile(os.path.join(racine, rel), pose)
            attendre(nom, juger([t_copie, pose]), "ROUGE")
            os.remove(pose)
        attendre("S4 crochet absent", juger([t_copie], env=False), "IMPOSSIBLE")
        attendre("S5 enfant lancé avec -I", juger([t_copie], drapeaux=("-I",)), "ROUGE")
        prod = os.path.join(base, "produits")
        os.makedirs(prod)
        serie = os.path.join(prod, "series.csv")
        open(serie, "w").write("id_version,date,gain\nV1,2005-01-03,1.0\n")
        attendre("G2 produits sous la pseudo-frontière", garde_des_produits(prod, f, fin, pf)[0], "VERT")
        open(serie, "a").write("V1,%s,1.0\n" % pf)
        attendre("S6 série à la pseudo-frontière", garde_des_produits(prod, f, fin, pf)[0], "ROUGE")
        open(serie, "w").write("id_version,date,gain\nV1,2005-01-03,1.0\n")
        open(os.path.join(prod, "autre.csv"), "w").write("a,b\nx,%s\n" % f)
        attendre("S7 date d'examen dans un produit", garde_des_produits(prod, f, fin, pf)[0], "ROUGE")
        vide = os.path.join(base, "vide")
        os.makedirs(vide)
        attendre("S8 aucun fichier de séries", garde_des_produits(vide, f, fin, pf)[0], "IMPOSSIBLE")
        s9 = os.path.join(base, "s9.csv")
        shutil.copyfile(os.path.join(racine, "donnees", "sources_indice", "INDICE_CAC40.csv"), s9)
        tronquer_un_fichier(s9, "9999-12-31", "9999-12-31")
        attendre("S9 troncature neutralisée : la mesure de P2 voit l'examen", bool(dates_au_dela(s9, f, fin)[0]), True)
        # S10 : UNE ligne injectée à la frontière exacte dans un fichier de séances de la copie, lu sous la garde →
        # ROUGE ; témoin de la même ligne datée de la dernière séance AVANT la frontière (dans les 70 %) → VERT : la
        # borne est fermée à gauche, au jour près, ni plus ni moins.
        with open(t_copie, encoding="utf-8", newline="") as h:
            rr = csv.reader(h)
            entete = next(rr)
            derniere = None
            for derniere in rr:
                pass
        i_date = colonne_date(entete)
        for nom, jour, attendu in (("S10 une ligne injectée à la frontière exacte, lue", f, "ROUGE"),
                                   ("S10t témoin : la même ligne à la dernière séance avant la frontière",
                                    derniere[i_date][:10], "VERT")):
            pose = os.path.join(os.path.dirname(t_copie), "SABOTAGE_LIGNE_A_LA_FRONTIERE.csv")
            shutil.copyfile(t_copie, pose)
            ligne = list(derniere)
            ligne[i_date] = jour + ligne[i_date][10:]
            with open(pose, "a", encoding="utf-8", newline="") as h:
                csv.writer(h, lineterminator="\n").writerow(ligne)
            attendre(nom, juger([pose]), attendu, "ligne datée %s" % jour)
            os.remove(pose)
        # S13, S14 (PA-2, 11-12-2026) : la même ligne datée de la frontière exacte, lue en JSON puis en CSV
        # COMPRESSÉ sous un nom sans extension parlante → ROUGE ; témoin S13t : un JSON daté de la veille → VERT
        import gzip as _gz
        for nom, nom_f, octets, attendu in (
                ("S13 une séance de la frontière lue en JSON", "SABOTAGE_COURS.json",
                 json.dumps({"ALO": [{"date": f, "close": 1.0}]}).encode(), "ROUGE"),
                ("S13t témoin : la même en JSON, à la dernière séance avant la frontière", "SABOTAGE_COURS.json",
                 json.dumps({"ALO": [{"date": derniere[i_date][:10], "close": 1.0}]}).encode(), "VERT"),
                ("S14 une séance de la frontière lue en CSV compressé (nom sans extension)", "SABOTAGE_COURS.donnees",
                 _gz.compress(("date,close\n%s,1.0\n" % f).encode()), "ROUGE")):
            pose = os.path.join(os.path.dirname(t_copie), nom_f)
            open(pose, "wb").write(octets)
            attendre(nom, juger([pose]), attendu)
            os.remove(pose)
        # S11 : un fichier NON TRONQUÉ par la préparation (paramètre `epargner` de `tronquer_le_monde`, réservé aux
        # sabotages) sur un petit monde de deux vrais fichiers datés : la mesure de P2 doit le trouver, et lui seul ;
        # témoin sans `epargner` : elle ne trouve rien.
        for nom, epargne, attendu in (("S11 un fichier épargné par la troncature : P2 le trouve",
                                       ("donnees/sources_indice/INDICE_CAC40.csv",),
                                       ["donnees/sources_indice/INDICE_CAC40.csv"]),
                                      ("S11t témoin : rien d'épargné, P2 ne trouve rien", (), [])):
            mini = tempfile.mkdtemp(dir=base)
            for rel in ("donnees/sources_indice/INDICE_CAC40.csv", "donnees/sources_yahoo/AJUSTEMENTS_DE_YAHOO.csv"):
                os.makedirs(os.path.join(mini, os.path.dirname(rel)), exist_ok=True)
                shutil.copyfile(os.path.join(racine, rel), os.path.join(mini, rel))
            tronquer_le_monde(mini, cp, fin, epargne)
            trouves = sorted(os.path.relpath(os.path.join(d, x), mini).replace(os.sep, "/")
                             for d, _s, fs in os.walk(mini) for x in fs
                             if (dates_au_dela(os.path.join(d, x), f, fin) or (0,))[0])
            attendre(nom, trouves, attendu)
            shutil.rmtree(mini, ignore_errors=True)
        # S15 (PA-2, 11-12-2026) : le VRAI donnees/sources_yahoo/evenements.json (divisions datées, dont 5 dans les
        # années d'examen, vues par la garde sur la tranche 0/315) — tronqué par `tronquer_le_monde`, plus aucune date
        # de la zone ; épargné (sabotage), ses dates restent ; R-732 : une vraie donnée
        for nom, epargne, attendu in (("S15t le vrai evenements.json tronqué : plus aucune date des années d'examen", (), 0),
                                      ("S15 evenements.json épargné : ses dates des années d'examen restent",
                                       ("donnees/sources_yahoo/evenements.json",), "plus de 0")):
            mini = tempfile.mkdtemp(dir=base)
            rel = "donnees/sources_yahoo/evenements.json"
            os.makedirs(os.path.join(mini, os.path.dirname(rel)), exist_ok=True)
            shutil.copyfile(os.path.join(racine, rel), os.path.join(mini, rel))
            tronquer_le_monde(mini, cp, fin, epargne)
            m = dates_lues(os.path.join(mini, rel), f, fin)
            n = m[0] if m else 0
            attendre(nom, n if attendu == 0 else ("plus de 0" if n > 0 else 0), attendu, "%d date(s) dans %s..%s" % (n, f, fin))
            shutil.rmtree(mini, ignore_errors=True)
    except Impossible as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s" % e)
        return 2
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print("ÉPREUVES : %s" % ("TOUT TIENT, TOUT SABOTAGE MORD" if not echecs else "ÉCHECS : " + ", ".join(echecs)))
    return 1 if echecs else 0


def main(argv):
    """Rend le code de sortie.

    ① RÔLE — Aiguiller. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — argv (USAGE ; « mesures <copie> <json> » est le
    mode INTERNE de `mesurer`). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le code (en-tête ⑤). [rend: 1]
    ⑥ TRAITEMENT — le mode ; Impossible et les erreurs d'entrée/sortie → 2 (R-734). ⑦ UNITÉ — —. ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du mode. ⑪ TERMINAISON — rend la main. [sort: non]"""
    a = argv[1:]
    try:
        if len(a) == 4 and a[0] == "tranche":
            return tranche(a[1], int(a[2]), int(a[3]))
        if len(a) >= 4 and a[0] == "mesurer":
            return mesurer(os.path.abspath(a[1]), int(a[2]), a[3:])
        if len(a) == 3 and a[0] == "mesures":
            r = json.load(open(os.path.join(a[1], "REPETITION_A_BLANC.json"), encoding="utf-8"))
            m = mesures_du_juge(os.path.abspath(a[1]), resultats_assembles(os.path.abspath(a[1])), json.loads(a[2]),
                                r["pseudo_frontiere"], r["frontiere"])
            print("MESURES " + json.dumps(m, ensure_ascii=False, default=str))
            return 0
        if len(a) == 3 and a[0] == "mesures-tranche":
            r = json.load(open(os.path.join(a[1], "REPETITION_A_BLANC.json"), encoding="utf-8"))
            f = os.path.join(os.path.abspath(a[1]), "CHAINE_%s_%s" % (SID, ESSAI), "e2", "tranche_%d.csv" % int(a[2]))
            env = [l["id_version"] for l in csv.DictReader(open(f, encoding="utf-8"))]
            m = mesures_du_juge(os.path.abspath(a[1]), f, env, r["pseudo_frontiere"], r["frontiere"])
            print("MESURES " + json.dumps(m, ensure_ascii=False, default=str))
            return 0
        if len(a) == 3 and a[0] == "mesurer-une-tranche":
            return mesurer_une_tranche(a[1], int(a[2]))
        if (len(a) == 2 and a[1] == "--saboter") or (len(a) == 1 and os.path.isdir(a[0])):
            return epreuves(os.path.abspath(a[0]))
        print(__doc__.split("① RÔLE")[0])
        return 2
    except (Impossible, OSError, ValueError, KeyError) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
