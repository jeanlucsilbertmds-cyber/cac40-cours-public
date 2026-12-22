#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py — Jeu 10-12-2026 (Paris). EN ESSAI · épreuve. Simulation uniquement :
aucun ordre réel, jamais.

LE SENS EN TÊTE. Décision de Jean-Luc du Jeu 10-12-2026 à 18h44 (BACKLOG A-1380, réponse « 1 » à « Que ferait un
expert ? ») : avant le premier verdict réel, « la TAILLE RÉELLE » (point ②) — le juge n'a jamais tourné à la taille
d'une vraie stratégie (environ 2 450 versions pour IND-001, plus de 30 groupes d'ONC, A-1173) ; « on fait donc une
RÉPÉTITION À BLANC sur les seuls 70 % d'IND-001 (vraies versions, vrai N, aucun regard sur les 30 %) ». Les 30 % ne se
regardent qu'UNE fois : les lire ici serait une faute irréversible.
LA MÉTHODE : un MONDE ARRÊTÉ À LA FRONTIÈRE. Dans une copie jetable, deux classes d'entrées (A-1414, décision de
Jean-Luc du 11-12-2026 à 20h43) : une entrée à UNE date (une séance, un dividende, une opération, une division) est
retirée de TOUT fichier non-code qui touche les années d'examen, quel que soit son nom, son format ou le nom de sa
colonne, si sa première date est de la coupure ou après, ou si elle porte une date des années d'examen
(`date_d_une_valeur`, `a_retirer`, `retraits_d_un_fichier`) ; une entrée à INTERVALLE (un tableau qui a une colonne de
début ET une colonne de fin : identités, passages dans le CAC, causes de trous, droits, `rangs_des_bornes`) reste
INTACTE — le monde arrêté connaît la composition et les noms futurs, pas un cours, un dividende ni une opération des
années d'examen. Aucune valeur n'est jamais vidée. Un binaire, qu'on ne sait pas juger, est retiré de la copie. Une fiche JUMELLE (« RAB-IND-001-RETEST » : la dernière ligne d'IND-001-RETEST, même signal, même tableau
validé de 3 150 versions) déclare la période 2000-01-03 → veille de la frontière. La VRAIE moulinette la découpe
elle-même en un PSEUDO-APPRENTISSAGE (70 % des 70 %) et un PSEUDO-EXAMEN (le reste), et le juge s'exerce à sa vraie
taille sans qu'aucune séance des 30 % réels existe sur la machine jouée.
L'ÉTALONNAGE DU CALIBRAGE (A-1472, décision de Jean-Luc du 13-12-2026 à 13h22, « 1 » après « Que ferait un expert ? ») :
le juge se calibre en rejouant C5-ETENDU-10 sur le jeu du golden (2024-2026). Le passage GitHub RepABT0 de 03h50 le
13-12-2026 a échoué là (« CALIBRAGE PAR LE JUGE SEUL : ÉCHEC ») : le monde arrêté avait perdu les listes 2024 de
VALEURS_TTF.csv et les dividendes 2024-2026 (mesuré : FraisNonChiffrables 2024, puis 97/100 sorties). Avant toute
troncature, les fichiers que lit le calibrage (CONTRATS.FICHIERS_DE_L_ETALONNAGE_DU_JUGE) sont copiés ENTIERS dans un
dossier À CÔTÉ de la copie ; seul le juge lancé par `calibrer_par_le_juge` reçoit sa désignation, et la garde rougit si
un autre processus le lit.
LA PREUVE : un crochet d'audit (tests/outils/GARDE_DES_LECTURES_sitecustomize.py) note tout fichier ouvert par chaque
processus Python de la chaîne ; la GARDE DES LECTURES rougit si un fichier lu porte une entrée à une date que la
troncature aurait retirée (même fonction), si un fichier lu est injugeable, si une donnée est lue hors de la copie, ou si un processus Python est lancé hors d'atteinte du crochet (-I, -E, -S) ; elle rend CONTRÔLE
IMPOSSIBLE si le processus JOUER_LES_VERSIONS n'a rien noté ; elle DÉCLARE, fichier par fichier, les intervalles
tolérés dont une borne tombe à la frontière ou après. La GARDE DES PRODUITS rougit si une date des produits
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
  ⑤ LE MONDE ARRÊTÉ CONNAÎT LES INTERVALLES (A-1414, limite écrite dans R-770) : qu'une société entrera dans le CAC
  après la coupure, ou changera de nom, reste lisible ; elle ne peut ni acheter ni vendre dans les années d'examen,
  aucun cours n'y existant. Chaque sortie le dit (`avertissement_a_1399`).
⑩ EFFET — Modifie <copie> (tranche) ; écrit sous un dossier temporaire (mesurer, --saboter), effacé à la fin.
⑪ TERMINAISON — Chaque programme lancé est borné (DELAIS). Rend la main. [sort: oui — code]
"""
import csv
import datetime
import hashlib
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
# A-1486 (passe 3 des experts du 16-12-2026) : le programme dont la garde des lectures exige la ligne DEBUT quand elle
# garde LES MESURES (`mesurer`, `mesurer_une_tranche`) : ce programme-ci, lancé en mode interne « mesures » ou
# « mesures-tranche » ; les mesures ne lancent pas le jeu des versions en mode tranche. Écrit UNE fois (R-708).
EXIGE_PAR_LES_MESURES = os.path.basename(__file__)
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
# le résumé de la préparation, écrit dans la copie APRÈS la troncature (`preparer_le_monde`) : il porte la frontière et
# la coupure, c'est le produit de la répétition elle-même ; aucun programme de la chaîne ne le lit (la garde le dirait)
MARQUE_DE_LA_PREPARATION = "REPETITION_A_BLANC.json"
# le figé des types de marché du monde arrêté, écrit dans la copie seulement (`refiger_les_types`)
FIGE_DES_TYPES = "donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION_A_BLANC.csv"


class Impossible(Exception):
    """Une étape n'a pas pu tourner (R-734) : la répétition rend 2."""


# ═══════════════════════════════ LE MONDE ARRÊTÉ À LA FRONTIÈRE ═══════════════════════════════

# T-4 du relu préparatoire 4 de Cowork (11-12-2026) : le défaut connu d'A-1399 se dit DANS LA SORTIE, à chaque mode
# qui rend un verdict ou des chiffres, et plus seulement au BACKLOG — sinon quiconque lit « TOUT TIENT » le croit.
# Depuis la réparation A-1414 (décision de Jean-Luc du 11-12-2026 à 20h43), ce texte n'est plus figé : il est tiré
# de l'état RÉEL de la garde des lectures par `avertissement_a_1399` (plus bas). Le texte figé de main annonçait
# « garde verte à tort, 276 dividendes » : vrai avant A-1414, faux après — il est remplacé, pas supprimé d'intention.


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


def sans_accents(texte):
    """Rend le texte sans ses accents, en minuscules.

    ① RÔLE — Comparer un nom de colonne aux mots des bornes (« première » et « premiere »). ② CONTEXTE D'APPEL —
    `sorte_de_borne`. ③ ENTRÉE — un texte. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : texte. [rend: 1]
    ⑥ TRAITEMENT — décomposition NFKD, signes combinants ôtés. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", str(texte)) if not unicodedata.combining(c)).lower()


# A-1414 (décision de Jean-Luc du 11-12-2026 à 20h43, « 1 ») — LES DEUX CLASSES D'ENTRÉES. Une entrée à INTERVALLE
# porte un début et une fin (une identité, un passage dans le CAC, une cause de trou, un droit) : elle reste INTACTE.
# Le code la reconnaît par son TABLEAU, jamais par le nom du fichier : un en-tête (CSV) ou un dictionnaire (JSON) qui a
# AU MOINS UNE colonne de DÉBUT et AU MOINS UNE colonne de FIN, au sens de `sorte_de_borne`. Les valeurs datées de ces
# colonnes sont des BORNES ; toute autre valeur datée de l'entrée est PONCTUELLE et suit la règle des entrées à une date.
MOTS_DE_DEBUT = ("debut", "premiere")
MOTS_DE_FIN = ("fin", "derniere")


def sorte_de_borne(nom):
    """Rend « debut », « fin » ou None pour un nom de colonne (ou une clé JSON).

    ① RÔLE — Reconnaître une colonne de borne d'intervalle. ② CONTEXTE D'APPEL — `rangs_des_bornes`. ③ ENTRÉE — un
    nom. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — le nom sans accents, en
    minuscules, coupé en mots sur tout signe qui n'est ni lettre ni chiffre ; un mot de MOTS_DE_DEBUT → « debut » ; un
    mot de MOTS_DE_FIN → « fin ». Exemples réels : « debut », « fin » (IDENTITES_DES_SOCIETES.csv, CAUSES_DES_SEANCES_
    SANS_COURS.csv), « premiere_seance », « derniere_seance » (PASSAGES_DANS_LE_CAC40.csv, DROITS_BNAINS.csv) ;
    « date_detachement », « couverte_jusqu_au » (TABLE_DES_DIVIDENDES.csv), « le » (NATURE_DES_TROUS.csv) → None.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1414 : la classe d'une entrée est une propriété de son tableau ; « si je renomme le
    FICHIER, mon contrôle change-t-il d'avis ? » : non. Le mot entier est exigé : « financier » ne contient pas le mot
    « fin ». ⑨ CE QUI CLOCHE — renommer une COLONNE change la classe : un tableau ponctuel dont deux colonnes porteraient
    « debut » et « fin » serait toléré entier (limite déclarée à la garde, fichier par fichier). Consigné au BACKLOG
    (A-1414). ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    mots = re.split(r"[^a-z0-9]+", sans_accents(nom))
    if any(m in MOTS_DE_DEBUT for m in mots):
        return "debut"
    if any(m in MOTS_DE_FIN for m in mots):
        return "fin"
    return None


def rangs_des_bornes(noms):
    """Rend l'ensemble des rangs des colonnes de BORNES d'un tableau, vide s'il n'est pas un tableau d'intervalles.

    ① RÔLE — LA reconnaissance d'une entrée à intervalle (A-1414). ② CONTEXTE D'APPEL — `lignes_du_texte` (en-tête
    CSV), `dates_directes` (clés d'un dictionnaire JSON). ③ ENTRÉE — la liste des noms. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un ensemble d'entiers. [rend: 1] ⑥ TRAITEMENT — `sorte_de_borne` de chaque nom ; s'il y a
    au moins un « debut » ET au moins un « fin », les rangs des deux sortes ; sinon l'ensemble vide. ⑦ UNITÉ — rangs.
    ⑧ POURQUOI — une colonne seule de fin (« couverte_jusqu_au ») ou de début ne fait pas un intervalle : il faut les
    deux bornes. ⑨ CE QUI CLOCHE — `sorte_de_borne` ⑨. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    sortes = [sorte_de_borne(n) if isinstance(n, str) else None for n in noms or []]
    if "debut" in sortes and "fin" in sortes:
        return {i for i, s in enumerate(sortes) if s}
    return set()


def a_retirer(ponctuelles, coupure, fin):
    """Dit si une ENTRÉE (ligne de texte, enregistrement ou clé JSON) est retirée ENTIÈRE du monde arrêté, d'après ses
    seules dates PONCTUELLES (ses bornes d'intervalle n'y entrent jamais).

    ① RÔLE — LA règle des entrées à une date (A-1414), UNE pour tous les formats, pour la troncature ET la garde.
    ② CONTEXTE D'APPEL — `retraits_d_un_fichier`, `tronquer_le_json`. ③ ENTRÉE — la liste des dates ponctuelles
    (AAAA-MM-JJ), la coupure, la fin des années d'examen. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen.
    [rend: 1] ⑥ TRAITEMENT — retirée si elle a au moins une date ponctuelle ET (sa PREMIÈRE date est ≥ coupure, OU une
    de ses dates tombe dans [coupure, fin]). Exemples réels : un dividende détaché le 2019-06-04 et « couverte_jusqu_au »
    2026-10-21 → retiré ; le même détaché le 2005-05-20 → gardé, ses octets intacts ; une ligne de NATURE_DES_TROUS.csv
    d'une séance de 2000 décidée « le » 2026-12-10 → gardée. Une entrée à INTERVALLE sans autre date n'a aucune date
    ponctuelle : elle n'est jamais retirée.
    ⑦ UNITÉ — dates.
    ⑧ POURQUOI — Décision de Jean-Luc du 11-12-2026 à 20h43 (« 1 » après l'avis d'expert, A-1414) : « retirer du monde
    arrêté les cours, dividendes et opérations des années d'examen, en laissant les tables de composition du CAC
    (intervalles) intactes ». La première date est celle de l'ÉVÉNEMENT (le détachement, la séance) ; une date plus
    tardive de la même ligne est celle d'un relevé ou d'une décision (2026). La seconde condition est la plus stricte :
    une entrée antérieure qui porte une valeur ponctuelle des années d'examen est une donnée des 30 % ; elle part
    entière (aucune valeur n'est jamais vidée : vider une fin de période la rendait OUVERTE, trois échecs le
    11-12-2026).
    ⑨ CE QUI CLOCHE — `date_d_une_valeur` ⑨ (une date dans une phrase n'est pas vue). ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    return bool(ponctuelles) and (min(ponctuelles) >= coupure or any(coupure <= d <= fin for d in ponctuelles))


def retraits_d_un_fichier(entrees, coupure, fin):
    """Rend, pour chaque entrée d'un fichier, vrai si elle part du monde arrêté.

    ① RÔLE — LA décision par fichier, commune à la troncature, à la mesure P2 et à la garde (R-708 : deux
    implémentations d'une même chose divergent toujours). ② CONTEXTE D'APPEL — `tronquer_un_fichier`, `dates_au_dela`,
    `dates_lues`. ③ ENTRÉE — les entrées (couples dates ponctuelles, bornes), la coupure, la fin des années d'examen.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : une liste de booléens, une par entrée. [rend: 1]
    ⑥ TRAITEMENT — si AUCUNE date ponctuelle du fichier ne tombe dans [coupure, fin], rien ne part ; sinon chaque
    entrée `a_retirer`. ⑦ UNITÉ — entrées.
    ⑧ POURQUOI — MESURÉ le 10-12-2026 : tronquer le calendrier Euronext (lignes de 2026 seulement, aucune des années
    d'examen) le rendait illisible (« bornes de couverture invalides ») ; un fichier qui ne touche pas les années
    d'examen ne porte aucune donnée des 30 %. Un fichier qui les touche perd aussi ses entrées POSTÉRIEURES
    (TABLE_DES_DIVIDENDES.csv perd ses dividendes de 2024 à 2026).
    ⑨ CE QUI CLOCHE — un fichier de dates toutes postérieures à l'examen (2024-2026) reste entier : ce n'est pas une
    donnée des années d'examen, mais une information d'après la coupure (limite de R-770, comme les intervalles).
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if not any(coupure <= d <= fin for p, _q in entrees for d in p):
        return [False] * len(entrees)
    return [a_retirer(p, coupure, fin) for p, _q in entrees]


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
    """Rend la liste des ENTRÉES d'un texte : (texte brut, dates ponctuelles, champs, bornes).

    ① RÔLE — Une entrée par enregistrement CSV (une ligne physique, ou plusieurs si un champ entre guillemets passe la
    ligne). ② CONTEXTE D'APPEL — `entrees_du_fichier`, `tronquer_un_fichier`. ③ ENTRÉE — le texte. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de quadruplets (texte brut, liste des dates ponctuelles, champs ou None,
    liste des dates des bornes). [rend: 1]
    ⑥ TRAITEMENT — ① lignes physiques gardées avec leur fin de ligne · ② une ligne au nombre de guillemets impair
    ouvre un enregistrement qui court jusqu'à la ligne qui le referme · ③ champs par csv.reader au `separateur` ;
    une erreur csv → découpe simple au séparateur · ④ la PREMIÈRE entrée est l'en-tête : ses champs donnent
    `rangs_des_bornes` (A-1414) · ⑤ chaque champ daté (`date_d_une_valeur`) d'un rang de borne est une BORNE, tout
    autre est PONCTUEL. L'en-tête est une entrée comme les autres : sans date, il est toujours gardé.
    ⑦ UNITÉ — enregistrements. ⑧ POURQUOI — le même découpage pour la troncature et la garde (R-708) ; les octets
    d'une entrée gardée ne changent pas (R-770 ①).
    ⑨ CE QUI CLOCHE — `date_d_une_valeur` ⑨ (une date dans une phrase n'est pas un champ) ; un texte dont la première
    ligne n'est pas un en-tête n'a pas de bornes : tout y est ponctuel (le sens strict).
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    sep = separateur(texte)
    rendu, en_cours, bornes, sortes = [], "", None, []

    def ranger(brut, champs):
        """Range une entrée. ① RÔLE — ⑥ ④ ⑤ de la fonction. ② CONTEXTE D'APPEL — `lignes_du_texte`. ③ ENTRÉE — le
        texte brut, les champs. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur. [rend: 0] ⑥ TRAITEMENT — voir la
        fonction. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la fonction. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — ajoute à `rendu`.
        ⑪ TERMINAISON — rend la main. [sort: non]"""
        p, q, r = [], [], []
        for i, c in enumerate(champs):
            sorte = sortes[i] if i < len(sortes) else None
            d = date_d_un_champ(sorte, c)
            if d:
                (q if i in (bornes or ()) else r if sorte == "releve" else p).append(d)
        rendu.append((brut, dates_du_fait(p, r), champs, q))

    for physique in texte.splitlines(keepends=True):
        en_cours += physique
        if en_cours.count('"') % 2:
            continue
        if bornes is None and en_cours.strip() and not en_cours.lstrip().lstrip("\ufeff").startswith("#"):
            # A-1470 : une ligne de commentaire « # … » avant l'en-tête n'est pas l'en-tête (VALEURS_TTF.csv,
            # BAREME_FRAIS.csv commencent par « # DÉCIDÉ · Rôle : … ») ; elle est rangée comme une entrée ordinaire
            # l'en-tête : toujours découpé, il dit quelles colonnes sont des bornes d'intervalle
            try:
                champs = next(csv.reader([en_cours], delimiter=sep), [])
            except csv.Error:
                champs = en_cours.split(sep)
            bornes = rangs_des_bornes([c.strip().lstrip("﻿") for c in champs])
            # A-1470 : la sorte de date de chaque colonne (relevé, année), lue sur le même en-tête
            sortes = [sorte_de_date(c.strip().lstrip("﻿")) for c in champs]
            ranger(en_cours, champs)
            en_cours = ""
            continue
        if "annee" not in sortes and not CANDIDAT.search(en_cours):   # une année seule n'est pas un CANDIDAT (A-1470)
            # aucune suite de chiffres qui puisse faire une date ou un horodatage : l'entrée n'est pas datée, inutile
            # de la découper (mesuré le 11-12-2026 : la troncature d'une copie passait de 20 s à 295 s)
            rendu.append((en_cours, [], None, []))
            en_cours = ""
            continue
        try:
            champs = next(csv.reader([en_cours], delimiter=sep), [])
        except csv.Error:
            champs = en_cours.split(sep)
        ranger(en_cours, champs)
        en_cours = ""
    if en_cours:
        bornes = bornes if bornes is not None else set()
        ranger(en_cours, en_cours.split(sep))
    return rendu


# A-1470 (13-12-2026, constat de RepAB : « achats dont les frais ne se chiffrent pas … ACCOR en 2012 ») — LA DATE DU
# FAIT ET LA DATE DU RELEVÉ, écrites UNE fois (R-708 : deux implémentations d'une même chose divergent toujours). Une
# colonne de RELEVÉ dit quand la ligne a été ÉCRITE (donnees/VALEURS_TTF.csv : « releve_le » 2026-10-08 sur les 58
# lignes de 2012) : elle ne date pas le fait. Une colonne d'ANNÉE porte le fait (« annee » 2012) : une année seule y
# compte pour son 1er janvier.
MOTS_DE_RELEVE = ("releve",)
MOTS_D_ANNEE = ("annee",)
ANNEE_SEULE = re.compile(r"^(\d{4})$")


def sorte_de_date(nom):
    """Rend « releve », « annee » ou None pour un nom de colonne (ou une clé JSON).

    ① RÔLE — Reconnaître une colonne de RELEVÉ (moment d'écriture de la ligne) ou d'ANNÉE (fait daté par l'année).
    ② CONTEXTE D'APPEL — `lignes_du_texte` (en-tête CSV), `dates_directes` (clés JSON). ③ ENTRÉE — un nom.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — comme `sorte_de_borne` : nom sans
    accents, en minuscules, coupé en mots ; un mot de MOTS_DE_RELEVE → « releve » ; un mot de MOTS_D_ANNEE → « annee ».
    Exemples réels : « releve_le » (VALEURS_TTF.csv, BAREME_FRAIS.csv), « releve_paris » (temoins/TEMOIN_consensus_*)
    → « releve » ; « annee » (VALEURS_TTF.csv) → « annee » ; « annees_d_examen », « n_relevements » → None (mot entier).
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1470 : la classe d'une date est une propriété de son tableau, jamais du nom du fichier.
    ⑨ CE QUI CLOCHE — renommer une COLONNE change la classe (même limite que `sorte_de_borne`, A-1414) ; une colonne
    de FAIT nommée « releve… » serait lue comme un relevé. Consigné au BACKLOG (A-1470). ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    mots = re.split(r"[^a-z0-9]+", sans_accents(nom))
    if any(m in MOTS_DE_RELEVE for m in mots):
        return "releve"
    if any(m in MOTS_D_ANNEE for m in mots):
        return "annee"
    return None


def date_d_un_champ(sorte, v):
    """Rend la date d'une valeur selon la sorte de sa colonne : `date_d_une_valeur`, ou, dans une colonne d'ANNÉE, une
    année seule AAAA (1900-2100) → « AAAA-01-01 ».

    ① RÔLE — Lire le fait d'une colonne d'année. ② CONTEXTE D'APPEL — `lignes_du_texte`, `dates_directes`.
    ③ ENTRÉE — la sorte (`sorte_de_date`), la valeur. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : date ou None.
    [rend: 1] ⑥ TRAITEMENT — voir le rôle. Exemple réel : (« annee », « 2012 ») → « 2012-01-01 ». ⑦ UNITÉ — dates.
    ⑧ POURQUOI — sans elle, une ligne de VALEURS_TTF.csv n'a pas de date de fait : ignorer son relevé la laisserait
    SANS date, et les lignes 2019-2023 (des années d'examen) passeraient le monde arrêté (mandat inversé, A-1470).
    Le 1er janvier : la liste des valeurs taxées de l'année N est publiée en décembre N-1 (liste_reference
    BOI-ANNX-000467-20231220 pour 2024) ; la ligne 2018 sert aux achats de 2018 avant la coupure (2018-05-14).
    ⑨ CE QUI CLOCHE — pour une mesure ANNUELLE (un cumul de l'année), le 1er janvier sous-détecte l'année de la
    coupure : choix à confirmer par Jean-Luc (BACKLOG A-1470). ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    if sorte == "annee" and isinstance(v, (str, int)) and not isinstance(v, bool):
        m = ANNEE_SEULE.match(str(v).strip().strip('"'))
        if m and 1900 <= int(m.group(1)) <= 2100:
            return "%s-01-01" % m.group(1)
    return date_d_une_valeur(v)


def dates_du_fait(faits, releves):
    """Rend les dates PONCTUELLES d'une entrée, que juge `a_retirer` : ses faits, plus ceux de ses relevés qui ne
    précèdent pas son premier fait ; ses relevés seuls si elle n'a aucun fait.

    ① RÔLE — LA règle « un relevé ne date pas le fait » (A-1470), UNE pour la troncature ET la garde (R-708).
    ② CONTEXTE D'APPEL — `lignes_du_texte`, `dates_directes`. ③ ENTRÉE — deux listes de dates AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : une liste de dates. [rend: 1]
    ⑥ TRAITEMENT — aucun fait → les relevés (le sens strict d'avant A-1470) ; sinon les faits et les relevés ≥ le
    premier fait. Ainsi la PREMIÈRE date d'`a_retirer` est toujours un fait, et un relevé dans [coupure, fin] compte
    toujours (il ne précède pas un fait antérieur à la coupure). Exemples réels : VALEURS_TTF.csv 2012 → [2012-01-01,
    2026-10-08] : gardée ; 2019 → [2019-01-01, 2026-10-08] : retirée.
    ⑦ UNITÉ — dates. ⑧ POURQUOI — RepAB du 13-12-2026 (passage 49046569490) : les 58 lignes 2012 de VALEURS_TTF.csv
    partaient toutes, leur relevé du 2026-10-08 étant pris pour la première date ; la composition du jour tombait.
    Mandat inversé : un relevé ANCIEN ne cache pas un fait des années d'examen (le fait reste et la retire).
    ⑨ CE QUI CLOCHE — `sorte_de_date` ⑨. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if not faits:
        return list(releves)
    premier = min(faits)
    return list(faits) + [r for r in releves if r >= premier]


def dates_directes(v):
    """Rend (dates ponctuelles, dates des bornes) des valeurs SCALAIRES portées directement par une valeur JSON.

    ① RÔLE — Les dates d'un enregistrement JSON, rangées dans les deux classes d'A-1414. ② CONTEXTE D'APPEL —
    `entrees_d_un_json`, `tronquer_le_json`. ③ ENTRÉE — une valeur JSON. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX
    valeurs : deux listes de dates. [rend: 2] ⑥ TRAITEMENT — dictionnaire : `rangs_des_bornes` de ses clés, une valeur
    datée d'une clé de borne est une borne, toute autre est ponctuelle ; liste : tout est ponctuel ; scalaire : lui-même,
    ponctuel. Les conteneurs imbriqués ne comptent pas ici. ⑦ UNITÉ — dates. ⑧ POURQUOI — la même reconnaissance que
    l'en-tête d'un CSV (R-708) : {« premiere_seance » : …, « derniere_seance » : …} est un intervalle. ⑨ CE QUI CLOCHE —
    `sorte_de_borne` ⑨. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if isinstance(v, dict):
        cles = list(v.keys())
        b = rangs_des_bornes(cles)
        paires = [(i in b, sorte_de_date(k) if isinstance(k, str) else None, v[k]) for i, k in enumerate(cles)]
    elif isinstance(v, list):
        paires = [(False, None, e) for e in v]
    else:
        paires = [(False, None, v)]
    p, q, r = [], [], []
    for borne, sorte, e in paires:
        if isinstance(e, (dict, list)):
            continue
        d = date_d_un_champ(sorte, e)
        if d:
            (q if borne else r if sorte == "releve" else p).append(d)
    return dates_du_fait(p, r), q


def entrees_d_un_json(x, racine=True):
    """Rend la liste des ENTRÉES d'un objet JSON, à toute profondeur : (dates ponctuelles, dates des bornes) par entrée.

    ① RÔLE — Le découpage d'un JSON en entrées, pour la garde (les mêmes entrées que `tronquer_le_json` retire).
    ② CONTEXTE D'APPEL — `entrees_du_fichier`, `tronquer_un_fichier`, récursif. ③ ENTRÉE — une valeur JSON ;
    `racine` : vrai au premier appel. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de couples de listes
    de dates. [rend: 1] ⑥ TRAITEMENT — les définitions de `tronquer_le_json` ⑥, sans rien retirer ; les dates d'un
    enregistrement par `dates_directes`. ⑦ UNITÉ — entrées. ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — profondeur finie. [sort: non]"""
    rendu = []
    if isinstance(x, dict):
        p, q = dates_directes(x)
        if (p or q) and not racine:
            rendu.append((p, q))
        else:
            rendu.extend(([d], []) for d in p)
            rendu.extend(([], [d]) for d in q)
        for k, v in x.items():
            dk = date_d_une_valeur(k)
            if dk:
                dv = None if isinstance(v, (dict, list)) else date_d_une_valeur(v)
                rendu.append(([dk] + ([dv] if dv else []), []))
            if isinstance(v, (dict, list)):
                rendu.extend(entrees_d_un_json(v, False))
    elif isinstance(x, list):
        scalaires = [e for e in x if not isinstance(e, (dict, list))]
        dates = [date_d_une_valeur(e) for e in scalaires]
        if scalaires and all(dates) and (len(scalaires) >= 2 or racine) and len(scalaires) == len(x):
            rendu.extend(([d], []) for d in dates)         # un AXE de dates : chaque élément est une entrée
        elif any(dates) and not racine:
            rendu.append(([d for d in dates if d], []))    # un enregistrement en liste : [date, facteur, …]
        elif any(dates):
            rendu.extend(([d], []) for d in dates if d)
        for e in x:
            if isinstance(e, (dict, list)):
                rendu.extend(entrees_d_un_json(e, False))
    elif racine and date_d_une_valeur(x):
        rendu.append(([date_d_une_valeur(x)], []))
    return rendu


def tronquer_le_json(x, coupure, fin, racine=True, retirer_les_mesures_apres=True):
    """Rend (valeur JSON tronquée, nombre d'entrées retirées) par `a_retirer`, à toute profondeur.

    ① RÔLE — La troncature d'un JSON, entrée par entrée, par LA règle commune. ② CONTEXTE D'APPEL — `tronquer_un_fichier`.
    ③ ENTRÉE — la valeur JSON, la coupure, la fin des années d'examen, `racine` (faux pour un objet d'un JSONL : il
    est UN enregistrement). ④ CONDITIONS D'ENTRÉE — l'appelant a vérifié
    que le fichier touche [coupure, fin] (`retraits_d_un_fichier`). ⑤ SORTIE — DEUX valeurs : la valeur nouvelle,
    l'entier (entrées retirées). [rend: 2]
    ⑥ TRAITEMENT — Les ENTRÉES d'un JSON : ① une liste dont TOUS les éléments sont des valeurs datées (au moins deux) est
      un AXE : chaque élément est une entrée (les séances d'une société dans le manque figé ; « timestamp » des cours
      bruts de Yahoo) · ② un conteneur (dictionnaire ou liste) qui porte DIRECTEMENT des valeurs datées est UN
      enregistrement, ses dates sont celles-là, rangées par `dates_directes` (une division [« 2021-07-07 », 5.0, 1.0] de
      donnees/sources_yahoo/evenements.json ; {« date » : …, « close » : …}) · ③ un élément de dictionnaire dont la CLÉ
      est datée est une entrée ({« 2019-06-04 » : 1.2}) · ④ à la racine, chaque valeur datée directe est sa propre
      entrée (la racine n'est jamais retirée ; une valeur d'une clé de borne n'est jamais retirée). Une entrée
      `a_retirer` (sur ses dates PONCTUELLES) est ôtée de son parent ; aucune valeur n'est jamais vidée. Puis ⑤ les
      ALIGNÉES : quand un axe perd des éléments, toute autre liste NON DATÉE de la même longueur d'origine, n'importe
      où dans le fichier, perd les mêmes rangs (les colonnes close, open, volume, adjclose de Yahoo, parallèles à
      « timestamp »).
    ⑦ UNITÉ — entrées.
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026, défauts 2 et 4 : une date en clé ou en horodatage n'était pas vue, et
      la règle JSON n'était pas celle du CSV. ⑤ : sans elle, les cours bruts gardaient des prix sans date, décalés.
      A-1414 : un enregistrement à intervalle reste intact, comme une ligne d'un CSV d'intervalles.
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

    def part(e):
        """Vrai si le conteneur `e` est un enregistrement à retirer. ① RÔLE — ⑥ ② de la fonction. ② CONTEXTE
        D'APPEL — `nettoyer`. ③ ENTRÉE — une valeur JSON. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen.
        [rend: 1] ⑥ TRAITEMENT — conteneur, pas un axe, `a_retirer` de ses dates ponctuelles directes. ⑦ UNITÉ — —.
        ⑧ POURQUOI — voir la fonction. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main.
        [sort: non]"""
        if (retirer_les_mesures_apres and isinstance(e, dict)    # A-1473 (1) : mesure qui commence après la coupure
                and commence_apres_la_coupure(list(e.keys()), list(e.values()), coupure)):
            return True
        return isinstance(e, (dict, list)) and not est_axe(e) and a_retirer(dates_directes(e)[0], coupure, fin)

    def nettoyer(v, racine):
        """Rend la valeur sans ses entrées retirées. ① RÔLE — ⑥ ① à ④ de la fonction. ② CONTEXTE D'APPEL —
        `tronquer_le_json`, récursif. ③ ENTRÉE — une valeur JSON, vrai à la racine. ④ CONDITIONS D'ENTRÉE — —.
        ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la fonction.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — compte les retraits, note les axes. ⑪ TERMINAISON — profondeur finie. [sort: non]"""
        if isinstance(v, list):
            if est_axe(v):
                rangs = {i for i, e in enumerate(v) if a_retirer([date_d_une_valeur(e)], coupure, fin)}
                if rangs:
                    axes.setdefault(len(v), set()).update(rangs)
                    retires[0] += len(rangs)
                return [e for i, e in enumerate(v) if i not in rangs]
            garde = []
            for e in v:
                if part(e) or (racine and not isinstance(e, (dict, list))
                               and a_retirer(dates_directes(e)[0], coupure, fin)):
                    retires[0] += 1
                    continue
                garde.append(nettoyer(e, False))
            return garde
        if isinstance(v, dict):
            neuf, bornes = {}, rangs_des_bornes(list(v.keys()))
            for i, (k, e) in enumerate(v.items()):
                dk = date_d_une_valeur(k)
                scalaire = not isinstance(e, (dict, list))
                if dk and a_retirer([dk] + (dates_directes(e)[0] if scalaire else []), coupure, fin):
                    retires[0] += 1
                    continue
                if part(e) or (racine and scalaire and i not in bornes
                               and a_retirer(dates_directes(e)[0], coupure, fin)):
                    retires[0] += 1
                    continue
                neuf[k] = nettoyer(e, False)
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

    neuf = nettoyer(x, racine)
    return (aligner(neuf) if axes else neuf), retires[0]


def entrees_du_fichier(chemin):
    """Rend (forme, liste des entrées) d'un fichier, quel que soit son format ; une entrée est un couple (dates
    ponctuelles, dates des bornes).

    ① RÔLE — Le jugement par le CONTENU, commun à la troncature, à la mesure P2 et à la garde. ② CONTEXTE D'APPEL —
    `dates_au_dela`, `dates_lues`, les épreuves. ③ ENTRÉE — un chemin. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : (forme, liste de couples de listes de dates). [rend: 1] ⑥ TRAITEMENT — `lire_le_contenu` ;
    texte → `lignes_du_texte` ; json → `entrees_d_un_json` ; jsonl → `entrees_d_un_json` de chaque objet (racine
    fausse : un objet par ligne est un enregistrement) ; vide → aucune entrée. ⑦ UNITÉ — entrées. ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève ContenuInjugeable / OSError. [sort: non]"""
    forme, contenu = lire_le_contenu(chemin)
    if forme.startswith("texte"):
        return forme, [(p, q) for _brut, p, _champs, q in lignes_du_texte(contenu)]
    if forme.startswith("jsonl"):
        return forme, [e for o in contenu for e in entrees_d_un_json(o, False)]
    if forme.startswith("json"):
        return forme, entrees_d_un_json(contenu)
    return forme, []


def dates_au_dela(chemin, debut, fin="9999-12-31"):
    """Rend (entrées qui partiraient du monde arrêté à `debut`, plus grande date PONCTUELLE, entrées à intervalle dont
    une borne est ≥ `debut`) d'un fichier de données, ou None (aucune valeur datée).

    ① RÔLE — LA mesure de la troncature, de la mesure P2 et des figés. ② CONTEXTE D'APPEL — `redeclarer_les_figes`,
    `poser_la_fiche_jumelle`, les épreuves (P2, S9, S11). ③ ENTRÉE — un chemin, le début et la fin de la zone
    (par défaut sans fin ; « 9999-12-31 » pour ne demander que la plus grande date). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : None ou un triplet (entier, texte ou None, entier). [rend: 1] ⑥ TRAITEMENT —
    `entrees_du_fichier` ; `retraits_d_un_fichier` (LA décision de la troncature) ; les intervalles comptés à part.
    ⑦ UNITÉ — entrées, dates. ⑧ POURQUOI — A-1414 : les entrées à une date des années d'examen sont des données des
    30 % ; les intervalles sont tolérés et DÉCLARÉS. ⑨ CE QUI CLOCHE — un fichier injugeable lève ContenuInjugeable : à
    l'appelant de le refuser. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    _forme, entrees = entrees_du_fichier(chemin)
    ponct = [d for p, _q in entrees for d in p]
    if not ponct and not any(q for _p, q in entrees):
        return None
    return (sum(retraits_d_un_fichier(entrees, debut, fin)), max(ponct) if ponct else None,
            sum(1 for _p, q in entrees if q and max(q) >= debut))


# PA2-1 (RELU de Cowork du 11-12-2026) — décision de Jean-Luc du 13-12-2026 à 01h18, « 1 » : la garde NOMME chaque
# tableau toléré par la règle des intervalles qu'elle a vu lire, et ROUGIT si l'un d'eux n'est pas une table de
# composition. LA définition d'une MESURE, écrite une fois (R-708) : un nombre à décimales.
MESURE = re.compile(r"^\s*[-+]?\d+[.,]\d+\s*$")


def est_une_mesure(v):
    """Dit si une valeur scalaire est une MESURE (un nombre à décimales : un prix, un gain, un taux, un seuil).

    ① RÔLE — LA propriété qui distingue une table de composition d'un tableau de résultats. ② CONTEXTE D'APPEL —
    `intervalles_mesures`. ③ ENTRÉE — une valeur (texte d'un champ CSV ou scalaire JSON). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : booléen. [rend: 1] ⑥ TRAITEMENT — un flottant JSON est une mesure ; un texte l'est s'il
    s'écrit chiffres, point ou virgule, chiffres, et n'est pas une date (`date_d_une_valeur`) ; un entier (numéro,
    nombre de séances) ne l'est pas. Exemples réels : « 0.02 », « 43.692308 », « -138375.20 »
    (RESULTATS_IND-001-RETEST_E01.csv) → oui ; « 2018-10-15 », « 9800 », « ACCOR » → non. ⑦ UNITÉ — —.
    ⑧ POURQUOI — une table de composition dit QUI et QUAND, jamais COMBIEN. MESURÉ le 13-12-2026 sur tout le dépôt :
    les 37 tableaux CSV à intervalles (hors .git) dont une borne est ≥ 2018-10-15 se partagent sans exception — tables de passages,
    d'identités, de causes de trous, manifestes : 0 entrée tolérée avec une mesure ; tableaux de résultats et sorties
    d'études : TOUTES leurs entrées tolérées en portent (9 800 sur 9 800 pour RESULTATS_IND-001-RETEST_E01.csv).
    ⑨ CE QUI CLOCHE — une table de composition qui porterait un prix (DROITS_BNAINS.csv a une colonne
    « cloture_premiere_seance ») serait ROUGE si l'une de ses bornes tombait après la frontière : c'est le sens strict
    voulu, un prix n'est pas une composition. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if isinstance(v, bool):
        return False
    if isinstance(v, float):
        return True
    return isinstance(v, str) and bool(MESURE.match(v)) and not date_d_une_valeur(v)


def intervalles_mesures(chemin, debut):
    """Rend (entrées à intervalle dont une borne est ≥ `debut`, celles d'entre elles qui portent une MESURE).

    ① RÔLE — Juger la NATURE d'un tableau toléré (PA2-1). ② CONTEXTE D'APPEL — `garde_des_lectures`, les épreuves.
    ③ ENTRÉE — un chemin, la frontière (AAAA-MM-JJ). ④ CONDITIONS D'ENTRÉE — le fichier est jugeable. ⑤ SORTIE — DEUX
    valeurs : deux entiers. [rend: 2] ⑥ TRAITEMENT — texte : `lignes_du_texte` (le même découpage que la troncature,
    R-708), une entrée à borne ≥ début compte, et compte comme mesurée si un de ses champs `est_une_mesure` ; json et
    jsonl : chaque dictionnaire à bornes (`rangs_des_bornes` de ses clés, comme `dates_directes`) dont une borne est
    ≥ début, mesuré si une de ses valeurs scalaires `est_une_mesure`. ⑦ UNITÉ — entrées. ⑧ POURQUOI — décision de
    Jean-Luc du 13-12-2026 à 01h18 : sans ce jugement, 9 800 lignes de résultats d'IND-001 sur 2000-2026 passaient pour
    des intervalles tolérés, et un passage vert ne prouvait rien. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit.
    ⑪ TERMINAISON — profondeur JSON finie ; lève ContenuInjugeable / OSError. [sort: non]"""
    forme, contenu = lire_le_contenu(chemin)
    t = n = 0
    if forme.startswith("texte"):
        for _brut, _p, champs, q in lignes_du_texte(contenu):
            if q and max(q) >= debut:
                t += 1
                n += any(est_une_mesure(c) for c in champs or [])
        return t, n
    pile = list(contenu) if forme.startswith("jsonl") else [contenu]
    while pile:
        x = pile.pop()
        if isinstance(x, dict):
            _p, q = dates_directes(x)
            if q and max(q) >= debut:
                t += 1
                n += any(est_une_mesure(v) for v in x.values() if not isinstance(v, (dict, list)))
            pile.extend(v for v in x.values() if isinstance(v, (dict, list)))
        elif isinstance(x, list):
            pile.extend(v for v in x if isinstance(v, (dict, list)))
    return t, n


def est_une_table_de_composition(chemin, debut):
    """Dit si un tableau toléré par la règle des intervalles est une TABLE DE COMPOSITION (passages dans l'indice,
    identités, causes de trous, droits) : aucune de ses entrées tolérées ne porte de mesure.

    ① RÔLE — LE critère, écrit une fois (R-708). ② CONTEXTE D'APPEL — `garde_des_lectures`. ③ ENTRÉE — chemin,
    frontière. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1] ⑥ TRAITEMENT —
    `intervalles_mesures`, second compte nul. ⑦ UNITÉ — —. ⑧ POURQUOI — `est_une_mesure` ⑧ ; propriété du CONTENU :
    renommer le fichier ne change pas l'avis. ⑨ CE QUI CLOCHE — `est_une_mesure` ⑨. ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    return intervalles_mesures(chemin, debut)[1] == 0


# A-1473 (décision de Jean-Luc du 13-12-2026 à 13h56, « 1 ») : un mot entier de ce tuple dans un nom de colonne (ou une
# clé JSON) fait de cette colonne la SOURCE d'une donnée relevée ; reconnu comme `sorte_de_borne` et `sorte_de_date`.
MOTS_DE_SOURCE = ("source", "sources")


def est_releve_a_une_source(noms):
    """Dit si un tableau est une DONNÉE RELEVÉE À UNE SOURCE : son en-tête a une colonne de source ET une de relevé.

    ① RÔLE — La propriété (2a) de la décision de 13h56 : distinguer une donnée de marché relevée (un tarif, une taxe)
      d'un RÉSULTAT calculé par le système. ② CONTEXTE D'APPEL — `mesures_tolerees`. ③ ENTRÉE — les noms de colonnes
      (ou de clés JSON). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen. [rend: 1]
    ⑥ TRAITEMENT — un nom dont un mot entier (nom sans accents, en minuscules, coupé sur tout signe qui n'est ni lettre
      ni chiffre) est dans MOTS_DE_SOURCE, ET un nom que `sorte_de_date` dit « releve » (LA reconnaissance d'A-1470,
      R-708). Exemple réel : donnees/BAREME_FRAIS.csv (« source », « releve_le ») → oui ;
      RESULTATS_IND-001-RETEST_E01.csv (id_version … periode_debut, periode_fin, gain_net_euros, bareme) → non.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 13h56 (« 1 », recommandation (1) + (2) du Chat) : une entrée à
      intervalle avec mesure n'est permise que si son tableau est relevé à une source. MESURÉ le 13-12-2026 sur tout le
      dépôt (hors .git) : 376 tableaux à intervalles ; 19 portent la propriété ; un seul a des entrées à intervalle avec
      mesure, donnees/BAREME_FRAIS.csv ; AUCUN tableau de résultats ne la porte (TEMOIN_RESULTATS_*, RESULTATS_IND-001-
      RETEST_E01.csv : ni source ni relevé) — /tmp/pa2v2_mesures/mesure_2a_releve_a_une_source.txt.
    ⑨ CE QUI CLOCHE — une propriété d'EN-TÊTE : un tableau de résultats qui recevrait un jour une colonne « source » et
      une colonne « releve… » passerait ; renommer une colonne change l'avis (même limite que `sorte_de_borne`,
      consignée au BACKLOG A-1473).
    ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    noms = [n for n in noms or [] if isinstance(n, str)]
    source = any(m in MOTS_DE_SOURCE for n in noms for m in re.split(r"[^a-z0-9]+", sans_accents(n)))
    return source and any(sorte_de_date(n) == "releve" for n in noms)


def debut_d_un_intervalle_mesure(noms, valeurs):
    """Dit si une entrée est à INTERVALLE et porte une MESURE, et rend le début de son intervalle.

    ① RÔLE — LA reconnaissance, écrite une fois (R-708), d'une entrée à intervalle avec mesure et de son DÉBUT, pour la
      troncature (règle (1) d'A-1473) et pour la garde (règle (2)). ② CONTEXTE D'APPEL — `commence_apres_la_coupure`,
      `mesures_tolerees`. ③ ENTRÉE — les noms (en-tête CSV ou clés d'un dictionnaire JSON) et les valeurs de l'entrée,
      dans le même ordre. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : vrai si l'entrée est à intervalle avec mesure ; le début (AAAA-MM-JJ) ou None (colonne de
      début vide : intervalle ouvert depuis toujours). [rend: 2]
    ⑥ TRAITEMENT — ① des colonnes de bornes (`rangs_des_bornes`), sinon (faux, None) · ② une valeur scalaire qui
      `est_une_mesure` (LA définition d'A-1469), sinon (faux, None) · ③ au moins une borne datée (`date_d_une_valeur`),
      sinon (faux, None) · ④ le début : la plus petite date des colonnes que `sorte_de_borne` dit « debut ».
      Exemples réels (donnees/BAREME_FRAIS.csv) : taxe 0,003, debut 2017-01-01, fin 2025-03-31 → (vrai, 2017-01-01) ;
      taxe 0,004, debut 2025-04-01, fin vide → (vrai, 2025-04-01) ; courtage 0,0015 sans debut ni fin → (faux, None).
    ⑦ UNITÉ — dates. ⑧ POURQUOI — décisions de Jean-Luc du 13-12-2026 à 13h52 et 13h56 (A-1473) : le DÉBUT de
      l'intervalle dit si la valeur était connue à une date. ⑨ CE QUI CLOCHE — `sorte_de_borne` ⑨. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    noms, valeurs = list(noms or []), list(valeurs or [])
    if not rangs_des_bornes(noms):
        return False, None
    paires = [(n, v) for n, v in zip(noms, valeurs) if not isinstance(v, (dict, list))]
    if not any(est_une_mesure(v) for _n, v in paires):
        return False, None
    sortes = [(sorte_de_borne(n) if isinstance(n, str) else None, date_d_une_valeur(v)) for n, v in paires]
    if not any(s and d for s, d in sortes):
        return False, None
    debuts = [d for s, d in sortes if s == "debut" and d]
    return True, (min(debuts) if debuts else None)


def commence_apres_la_coupure(noms, valeurs, coupure):
    """Dit si une entrée est à intervalle avec mesure et COMMENCE à la coupure ou après : elle part du monde arrêté.

    ① RÔLE — La règle (1) d'A-1473 pour la troncature. ② CONTEXTE D'APPEL — `tronquer_un_fichier`, `tronquer_le_json`.
    ③ ENTRÉE — noms, valeurs, la coupure (AAAA-MM-JJ). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : booléen.
    [rend: 1] ⑥ TRAITEMENT — `debut_d_un_intervalle_mesure` ; vrai si l'entrée l'est et que son début est ≥ coupure ; un
    début vide (ouvert depuis toujours) n'est pas « après ». ⑦ UNITÉ — dates.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 13h56 (« 1 ») : « le monde arrêté retire toute entrée à
      intervalle avec mesure qui COMMENCE après la coupure — le monde de 2018 ne la connaissait pas ». Cas réel MESURÉ le
      13-12-2026 : la taxe à 0,4 % « à partir du 2025-04-01 » de donnees/BAREME_FRAIS.csv restait dans le monde arrêté,
      car aucune date du fichier ne tombe dans les années d'examen (`retraits_d_un_fichier` le laissait entier), et la
      garde rougissait dessus. La taxe à 0,3 % du 2017-01-01 au 2025-03-31 RESTE : elle commence avant.
    ⑨ CE QUI CLOCHE — une entrée qui commence avant la coupure garde sa fin postérieure (2025-03-31) : le monde arrêté
      sait jusqu'où le tarif a duré (même limite que les intervalles de composition, A-1414). ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    oui, debut = debut_d_un_intervalle_mesure(noms, valeurs)
    return oui and debut is not None and debut >= coupure


def noms_de_l_entete(entrees):
    """Rend les noms de colonnes de l'en-tête d'un texte découpé par `lignes_du_texte`, et son rang, ou ([], -1).

    ① RÔLE — Retrouver l'en-tête comme `lignes_du_texte` le choisit. ② CONTEXTE D'APPEL — `tronquer_un_fichier`,
    `mesures_tolerees`. ③ ENTRÉE — les entrées de `lignes_du_texte`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs :
    la liste des noms, le rang de l'entrée d'en-tête. [rend: 2] ⑥ TRAITEMENT — la première entrée non vide qui ne commence
    pas par « # » (la règle d'A-1470 de `lignes_du_texte`), ses champs nettoyés. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 : le
    même en-tête que la troncature. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    for i, (brut, _p, champs, _q) in enumerate(entrees):
        if brut.strip() and not brut.lstrip().lstrip("\ufeff").startswith("#"):
            return [c.strip().lstrip("\ufeff") for c in champs or []], i
    return [], -1


def mesures_tolerees(chemin, frontiere, exiger_une_source=True):
    """Rend (entrées PERMISES, entrées INTERDITES) parmi les entrées à intervalle avec mesure d'un fichier lu dont une
    borne est ≥ la frontière (celles que la garde tolère comme intervalles).

    ① RÔLE — La règle (2) d'A-1473 pour la garde des lectures.
    ② CONTEXTE D'APPEL — `garde_des_lectures`, pour un tableau toléré qui n'est pas une table de composition.
    ③ ENTRÉE — le chemin, la frontière (2018-10-15 pour IND-001), `exiger_une_source` : vrai toujours, faux SEULEMENT
      pour le sabotage S25s (condition « relevé à une source » retirée).
    ④ CONDITIONS D'ENTRÉE — fichier jugeable.
    ⑤ SORTIE — DEUX valeurs : deux listes de textes « début <date ou aucun> : <extrait> ». [rend: 2]
    ⑥ TRAITEMENT — texte : `lignes_du_texte`, en-tête par `noms_de_l_entete` ; json/jsonl : chaque dictionnaire, ses
      clés pour noms ; pour chaque entrée à borne ≥ frontière, `debut_d_un_intervalle_mesure` ; PERMISE si le tableau
      `est_releve_a_une_source` (ou `exiger_une_source` faux) ET si le début est < frontière ; sinon INTERDITE (début à
      la frontière ou après, début vide, ou tableau sans source ni relevé).
    ⑦ UNITÉ — entrées ; dates.
    ⑧ POURQUOI — Décisions de Jean-Luc du 13-12-2026 : à 13h52 (« 1 avec explication autoportante totale partout où
      nécessaire ») une entrée à intervalle avec mesure qui commence avant la frontière est permise, sa valeur étant alors
      connue, car la règle stricte de 01h18 (A-1469, PA2-1) visait la lecture de RÉSULTATS d'IND-001 couvrant l'examen,
      et sans barème aucun gain ne se calcule ; à 13h56 (« 1 »), sur la mesure du Chat que le début seul ne suffit pas —
      les résultats d'IND-001 (RESULTATS_IND-001-RETEST_E01.csv) ont des intervalles 2000-01-03 → 2026-10-05, qui
      commencent aussi avant —, la permission exige EN PLUS un tableau relevé à une source. Cas réel : la garde du
      passage RepABT0 de 03h50 le 13-12-2026, et l'épreuve E2, rougissaient sur donnees/BAREME_FRAIS.csv ; ses deux
      entrées : 0,3 % du 2017-01-01 au 2025-03-31 (permise) et 0,4 % dès le 2025-04-01 (retirée du monde arrêté par la
      règle (1), `commence_apres_la_coupure`).
    ⑨ CE QUI CLOCHE — `est_releve_a_une_source` ⑨ ; un début vide est INTERDIT (la règle la plus stricte).
    ⑩ EFFET — lit. ⑪ TERMINAISON — profondeur JSON finie ; rend la main, ou lève ContenuInjugeable / OSError.
    [sort: non]"""
    forme, contenu = lire_le_contenu(chemin)
    permises, interdites = [], []

    def ranger(noms, valeurs, q, source, extrait):
        """Range une entrée. ① RÔLE — ⑥ de la fonction. ② CONTEXTE D'APPEL — `mesures_tolerees`. ③ ENTRÉE — noms,
        valeurs, bornes datées, propriété de source, extrait. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune valeur.
        [rend: 0] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —. ⑧ POURQUOI — voir la fonction. ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — ajoute à une liste. ⑪ TERMINAISON — rend la main. [sort: non]"""
        if not (q and max(q) >= frontiere):
            return
        oui, debut = debut_d_un_intervalle_mesure(noms, valeurs)
        if oui:
            ok = (source or not exiger_une_source) and debut is not None and debut < frontiere
            (permises if ok else interdites).append("début %s : %s" % (debut or "aucun", extrait.strip()[:60]))

    if forme.startswith("texte"):
        entrees = lignes_du_texte(contenu)
        noms, rang = noms_de_l_entete(entrees)
        source = est_releve_a_une_source(noms)
        for i, (brut, _p, champs, q) in enumerate(entrees):
            if i > rang and champs:
                ranger(noms, champs, q, source, brut)
        return permises, interdites
    pile = list(contenu) if forme.startswith("jsonl") else [contenu]
    while pile:
        x = pile.pop()
        if isinstance(x, dict):
            _p, q = dates_directes(x)
            ranger(list(x.keys()), list(x.values()), q, est_releve_a_une_source(list(x.keys())),
                   json.dumps(x, ensure_ascii=False))
            pile.extend(v for v in x.values() if isinstance(v, (dict, list)))
        elif isinstance(x, list):
            pile.extend(v for v in x if isinstance(v, (dict, list)))
    return permises, interdites


class ImpossibleATronquer(Exception):
    """Un fichier de la copie qui touche peut-être les années d'examen et qu'on ne sait pas juger (R-734)."""


def dictionnaires_de(objets):
    """Rend tous les dictionnaires d'une liste d'objets JSON, à toute profondeur.

    ① RÔLE — Parcourir un JSON pour la règle (1) d'A-1473. ② CONTEXTE D'APPEL — `tronquer_un_fichier`. ③ ENTRÉE — une
    liste de valeurs JSON. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : une liste de dictionnaires. [rend: 1]
    ⑥ TRAITEMENT — une pile. ⑦ UNITÉ — —. ⑧ POURQUOI — décision de Jean-Luc du 13-12-2026 à 13h56 (A-1473) : la
    règle vaut pour tout format, jamais pour le seul CSV. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun.
    ⑪ TERMINAISON — profondeur finie. [sort: non]"""
    rendu, pile = [], list(objets)
    while pile:
        x = pile.pop()
        if isinstance(x, dict):
            rendu.append(x)
            pile.extend(x.values())
        elif isinstance(x, list):
            pile.extend(x)
    return rendu


def tronquer_un_fichier(chemin, coupure, fin, retirer_les_mesures_apres=True):
    """Retire d'un fichier de la copie toute entrée que `retraits_d_un_fichier` désigne ; rend le nombre d'entrées
    retirées (0 : le fichier ne touche pas les années d'examen, ou sans date — laissé intact, octet pour octet).

    ① RÔLE — Arrêter le monde, fichier par fichier, quel que soit le format (PA-2 bis, A-1414).
    ② CONTEXTE D'APPEL — `tronquer_le_monde`, les épreuves.
    ③ ENTRÉE — le chemin, la coupure (au plus la frontière), la fin des années d'examen, `retirer_les_mesures_apres` :
      vrai toujours, faux SEULEMENT pour le sabotage S25e (règle (1) d'A-1473 neutralisée).
    ④ CONDITIONS D'ENTRÉE — fichier DANS LA COPIE (il est réécrit).
    ⑤ SORTIE — UNE valeur : un entier. [rend: 1]
    ⑥ TRAITEMENT — ① `lire_le_contenu` ; injugeable → ImpossibleATronquer · ② texte : les entrées de
      `lignes_du_texte` ; celles que `retraits_d_un_fichier` désigne sont ôtées, toutes les autres gardent leurs OCTETS
      (une entrée à intervalle n'est jamais touchée) · ③ json / jsonl : même décision ; `tronquer_le_json` (jsonl :
      chaque objet est une entrée) · ④ compressé : recompressé en gzip · ⑤ (A-1473, règle (1), décision de Jean-Luc du
      13-12-2026 à 13h56) part AUSSI toute entrée à intervalle avec mesure qui commence à la coupure ou après
      (`commence_apres_la_coupure`), MÊME si le fichier ne touche pas les années d'examen — cas réel : la taxe à 0,4 %
      « à partir du 2025-04-01 » de donnees/BAREME_FRAIS.csv ; le monde de 2018 ne la connaissait pas.
    ⑦ UNITÉ — entrées retirées (lignes pour un texte).
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026 (« RUSTINE, À REPRENDRE ») : la troncature ne voyait qu'une colonne
      nommée « date » et que les CSV et JSON ; TABLE_DES_DIVIDENDES.csv (247 lignes des années d'examen, lue par
      MODULE_POSITIONS à chaque opération) restait entière. Décision de Jean-Luc du 11-12-2026 à 20h43 (A-1414) : les
      tables d'intervalles (composition du CAC, identités, causes de trous, droits) restent intactes.
    ⑨ CE QUI CLOCHE — `tronquer_le_json` ⑨ ; un JSON réécrit perd sa mise en forme (copie jetable). Un fichier
      injugeable fait tomber la préparation : `tronquer_le_monde` le retire alors de la copie (voir sa fonction).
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
        partent = retraits_d_un_fichier([(p, q) for _b, p, _c, q in entrees], coupure, fin)
        if retirer_les_mesures_apres:   # A-1473 (1)
            noms, rang = noms_de_l_entete(entrees)
            partent = [x or (i > rang and bool(c) and commence_apres_la_coupure(noms, c, coupure))
                       for i, (x, (_b, _p, c, _q)) in enumerate(zip(partent, entrees))]
        retirees = sum(partent)
        neuf = "".join(brut for (brut, _p, _c, _q), x in zip(entrees, partent) if not x)
    else:
        objets = contenu if forme.startswith("jsonl") else [contenu]
        entrees = [e for o in objets for e in entrees_d_un_json(o, not forme.startswith("jsonl"))]
        # A-1473 (1) : une entrée à intervalle avec mesure qui commence après la coupure fait aussi tronquer le fichier
        apres = retirer_les_mesures_apres and any(
            commence_apres_la_coupure(list(d.keys()), list(d.values()), coupure) for d in dictionnaires_de(objets))
        if not any(retraits_d_un_fichier(entrees, coupure, fin)) and not apres:
            return 0
        if forme.startswith("jsonl"):
            gardes = [o for o in objets if not a_retirer(dates_directes(o)[0], coupure, fin)
                      and not (retirer_les_mesures_apres and isinstance(o, dict)
                               and commence_apres_la_coupure(list(o.keys()), list(o.values()), coupure))]
            retirees = len(objets) - len(gardes)
            tronques = [tronquer_le_json(o, coupure, fin, False, retirer_les_mesures_apres) for o in gardes]
            retirees += sum(n for _o, n in tronques)
            neuf = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o, _n in tronques)
        else:
            nouveau, retirees = tronquer_le_json(contenu, coupure, fin, True, retirer_les_mesures_apres)
            neuf = json.dumps(nouveau, ensure_ascii=False)
    if not retirees:
        return 0
    octets = neuf.encode("utf-8")
    with open(chemin, "wb") as f:
        f.write(_gz.compress(octets) if forme.endswith(".gz") else octets)
    return retirees


def tronquer_le_monde(copie, coupure, fin, epargner=(), retirer_les_mesures_apres=True):
    """Tronque à la coupure tout fichier de données de la copie qui touche [coupure, fin] ; rend {chemin relatif :
    entrées retirées}.

    ① RÔLE — Le monde arrêté (sens en tête). ② CONTEXTE D'APPEL — `preparer_le_monde` (une ou plusieurs fois : la
    coupure peut reculer), les épreuves. ③ ENTRÉE — la copie, la coupure, la fin des années d'examen, `epargner` :
    chemins relatifs à NE PAS tronquer (SEULEMENT pour les sabotages), `retirer_les_mesures_apres` (A-1473, vrai
    toujours, faux SEULEMENT pour le sabotage S25e). ④ CONDITIONS D'ENTRÉE — la copie sans .git.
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
                n = tronquer_un_fichier(p, coupure, fin, retirer_les_mesures_apres)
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


def manque_declare(copie):
    """Rend la déclaration du manque figé au contrat de la copie : {chemin, sha256, …}, ou lève Impossible.

    ① RÔLE — Lire UNE fois où vit le manque figé déclaré. ② CONTEXTE D'APPEL — `preparer_le_monde` (avant la
    troncature), `refiger_le_manque`. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un
    dictionnaire. [rend: 1] ⑥ TRAITEMENT — CONTRATS_DES_FICHIERS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR lu dans un
    processus neuf. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 : le chemin vient du contrat, jamais d'une liste de fichiers.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lance un processus Python. ⑪ TERMINAISON — bornée par DELAIS["court"].
    [sort: non]"""
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "print(json.dumps(getattr(C, 'MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR', None)))")],
        cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    decl = json.loads(lu.stdout.strip().splitlines()[-1]) if lu.returncode == 0 and lu.stdout.strip() else None
    if not (isinstance(decl, dict) and decl.get("chemin") and decl.get("sha256")):
        raise Impossible("manque figé non déclaré au contrat de la copie : %s" % (lu.stderr[-300:] or decl))
    return decl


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
    decl = manque_declare(copie)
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
    return "manque figé : %s → %s (sha256 %s ; sans horodatage %s)" % (
        decl["chemin"], FIGE_DU_MANQUE, nouveau_sha[:16], empreinte_sans_horodatage(os.path.join(copie, FIGE_DU_MANQUE))[:16])


def empreinte_sans_horodatage(chemin):
    """Rend l'empreinte SHA-256 d'un manque figé PRIVÉ de son champ « horodatage ».

    ① RÔLE — Comparer deux manques figés fabriqués à des minutes différentes. ② CONTEXTE D'APPEL — `refiger_le_manque`,
    `epreuves` (P6). ③ ENTRÉE — le chemin d'un figé JSON. ④ CONDITIONS D'ENTRÉE — un objet JSON. ⑤ SORTIE — UNE
    valeur : 64 signes hexadécimaux. [rend: 1] ⑥ TRAITEMENT — l'objet lu, la clé « horodatage » ôtée, réécrit par
    json.dumps (clés triées, sans échappement), empreinte des octets UTF-8. ⑦ UNITÉ — —. ⑧ POURQUOI — l'empreinte du
    manque figé de la copie n'était pas reproductible (relevé du 11-12-2026) ; cause : programmes/FIGER_LE_MANQUE_DE_LA_
    COMPOSITION.py écrit l'heure de fabrication (« fige["horodatage"] = maintenant… », ligne 244, `maintenant` lu à la
    ligne 211). Le champ ne dit rien du manque : sans lui, deux fabrications du même témoin doivent être identiques.
    ⑨ CE QUI CLOCHE — l'empreinte DÉCLARÉE au contrat de la copie reste celle des octets (avec l'heure) : c'est la
    forme que le juge vérifie. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève OSError / ValueError. [sort: non]"""
    o = json.load(open(chemin, encoding="utf-8"))
    o.pop("horodatage", None)
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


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
    P, C = programmes_de(copie, "PREPARER_LA_MOULINETTE_D_ESSAI", "CONTRATS_DES_FICHIERS")
    derniere = dates_au_dela(os.path.join(copie, P.COURS_DES_VINGT_ANS), "9999-12-31")[1]
    if not derniere or derniere >= frontiere:
        raise Impossible("cours des 20 ans de la copie non tronqués (dernière séance %s)" % derniere)
    reg = os.path.join(copie, *C.REGISTRE_DES_STRATEGIES.split("/"))     # le contrat de la copie (R-708)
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
        "f = [l for l in csv.DictReader(open(C.REGISTRE_DES_STRATEGIES, encoding='utf-8')) if l['id'] == %r][-1]\n"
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
    `lire_la_frontiere` · `poser_l_etalonnage` (A-1472 : le dossier d'étalonnage du calibrage, copié de la copie
    ENTIÈRE, avant toute troncature) · `tronquer_le_monde` (l'ancien manque figé déclaré épargné : il est la borne du nouveau) ·
    `redeclarer_les_figes` · `refiger_les_types` · `refiger_le_manque`, puis l'ancien manque figé RETIRÉ de la copie
    · `poser_la_fiche_jumelle` · `declarer_la_jumelle` · le résumé écrit dans <copie>/REPETITION_A_BLANC.json (relu par une préparation suivante :
    une copie déjà préparée ne l'est pas deux fois). ⑦ UNITÉ — —. ⑧ POURQUOI — sens en tête ; l'étalonnage :
    `poser_l_etalonnage` ⑧ (décision de Jean-Luc du 13-12-2026 à 13h22, A-1472). ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — modifie la copie ; écrit le dossier d'étalonnage À CÔTÉ d'elle (`dossier_de_l_etalonnage`). ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    if os.path.lexists(os.path.join(copie, ".git")):
        raise Impossible("%s porte .git : la répétition ne prépare qu'une copie jetable" % copie)
    marque = os.path.join(copie, MARQUE_DE_LA_PREPARATION)
    if os.path.isfile(marque):
        return json.load(open(marque, encoding="utf-8"))
    frontiere, fin = lire_la_frontiere(copie)
    # A-1472 : AVANT toute troncature, les fichiers que lit le calibrage du juge, copiés ENTIERS à côté de la copie
    etalonnage = poser_l_etalonnage(copie)
    # l'ANCIEN manque figé déclaré est la borne du nouveau (A-1382 ② : le programme refuse un ancien dont l'empreinte a
    # changé) : il n'est pas tronqué, il est RETIRÉ de la copie dès que le nouveau est fait (il porte des séances des
    # 30 % ; mesuré le 11-12-2026 : tronqué, il faisait refuser « ancien figé … modifié », CONTRÔLE IMPOSSIBLE)
    ancien_manque = manque_declare(copie)["chemin"]
    coupure, tronques, reculs = frontiere, {}, []
    for _tour in range(TOURS_DE_LA_COUPURE):
        for rel, n in tronquer_le_monde(copie, coupure, fin, tuple(epargner) + (ancien_manque,)).items():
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
    figes = redeclarer_les_figes(copie, tronques)
    case = refiger_les_types(copie, coupure)
    figes.append(refiger_le_manque(copie))
    if os.path.isfile(os.path.join(copie, ancien_manque)) and ancien_manque != FIGE_DU_MANQUE:
        os.remove(os.path.join(copie, ancien_manque))
        tronques[ancien_manque] = "retiré (ancien manque figé, borne du nouveau, porte des séances des 30 %)"
    fiche, tab = poser_la_fiche_jumelle(copie, coupure)
    pf = declarer_la_jumelle(copie, fiche, tab)
    r = {"frontiere": frontiere, "fin_examen": fin, "coupure": coupure, "reculs_de_la_coupure": reculs,
         "pseudo_frontiere": pf, "periode": fiche["periode"], "tronques": tronques, "figes": figes,
         "types_de_marche": case,
         "etalonnage_du_calibrage": {"dossier": dossier_de_l_etalonnage(copie), "fichiers": etalonnage}}
    json.dump(r, open(marque, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return r


# ═══════════════════════════════ L'ÉTALONNAGE DU CALIBRAGE (A-1472) ═══════════════════════════════

# Le dossier d'étalonnage réservé au calibrage du juge est posé À CÔTÉ de la copie (jamais dedans : la troncature, la
# mesure P2 et le `trouver` du juge parcourent la copie entière, et un second exemplaire d'un fichier y serait « un nom
# qui répond deux fois ») ; son chemin est celui de la copie suivi de ce suffixe, écrit une fois.
SUFFIXE_DE_L_ETALONNAGE = ".ETALONNAGE_DU_CALIBRAGE"


def dossier_de_l_etalonnage(copie):
    """Rend le chemin absolu du dossier d'étalonnage du calibrage d'une copie.

    ① RÔLE — Une seule définition de l'endroit (R-708 : deux implémentations d'une même chose divergent toujours) : la
      préparation l'écrit, le lancement gardé le désigne, la garde des lectures le reconnaît.
    ② CONTEXTE D'APPEL — `poser_l_etalonnage`, `lancer_garde`, `garde_des_lectures`, les épreuves.
    ③ ENTRÉE — la copie (chemin).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin réel de la copie suivi de SUFFIXE_DE_L_ETALONNAGE (exemple :
      /dev/shm/rab_epreuves_x/copie.ETALONNAGE_DU_CALIBRAGE). [rend: 1]
    ⑥ TRAITEMENT — `os.path.realpath` puis le suffixe.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 13h22 (« 1 » après « Que ferait un expert ? », A-1472) : un
      DOSSIER D'ÉTALONNAGE non tronqué, réservé au seul calibrage du juge. À côté de la copie et non dedans : voir le
      commentaire de SUFFIXE_DE_L_ETALONNAGE.
    ⑨ CE QUI CLOCHE — le dossier parent de la copie doit être inscriptible (vrai pour /tmp, /dev/shm et l'espace de
      travail de GitHub ; non mesuré ailleurs).
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    return os.path.realpath(copie) + SUFFIXE_DE_L_ETALONNAGE


def poser_l_etalonnage(copie):
    """Copie, AVANT la troncature, les fichiers que lit le calibrage du juge dans le dossier d'étalonnage ; rend la liste
    de leurs chemins relatifs.

    ① RÔLE — Que le calibrage du juge lise, dans le monde arrêté, les fichiers ENTIERS qui l'ont fait juste (golden, son
      témoin, tableau des 100 trades, référentiel, barème des frais, valeurs taxées, dividendes), sans les remettre dans
      la copie que lit toute la chaîne.
    ② CONTEXTE D'APPEL — `preparer_le_monde`, une fois, avant `tronquer_le_monde` ; les épreuves (E1, E4).
    ③ ENTRÉE — la copie, encore entière.
    ④ CONDITIONS D'ENTRÉE — la copie n'est pas encore tronquée (sinon on copierait le monde arrêté) ; chaque motif de
      CONTRATS_DES_FICHIERS.FICHIERS_DE_L_ETALONNAGE_DU_JUGE (lu DANS LA COPIE) y répond par un fichier et un seul.
    ⑤ SORTIE — UNE valeur : la liste des chemins relatifs copiés (sept au 13-12-2026). [rend: 1]
    ⑥ TRAITEMENT — ① charger le contrat de la copie dans un processus neuf · ② effacer un dossier d'étalonnage ancien ·
      ③ pour chaque motif : `glob` dans la copie ; zéro ou plusieurs fichiers → Impossible ; sinon copie à l'octet sous
      le même chemin relatif dans `dossier_de_l_etalonnage(copie)`.
    ⑦ UNITÉ — fichiers.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 13h22 (A-1472), « avec explication autoportante totale ». Cas
      fondateur : passage GitHub RepABT0 de 03h50 le 13-12-2026 (travail-pa2-v2, pointe 996f13862) — les 47 tranches
      s'arrêtent sur « CALIBRAGE PAR LE JUGE SEUL : ÉCHEC ». Mesuré le même jour dans une copie arrêtée au 2018-05-14 :
      le témoin du golden y est ENTIER (empreinte e472c09da5679ec3) ; ce sont donnees/VALEURS_TTF.csv (« FraisNonChiffrables
      … aucune liste pour 2024 ») puis donnees/TABLE_DES_DIVIDENDES.csv (97/100 sorties) qui, tronqués avec leurs
      années 2024-2026, empêchent le calibrage ; ces deux fichiers d'origine rendus : « OK, l'instrument est calibre ».
      La liste vient du CONTRAT (une définition, R-708), établie par le journal du crochet d'audit. Ces séances et ces
      lignes servent à vérifier que l'instrument calcule juste sur le jeu du golden (2024-2026) ; sauter le calibrage
      rendrait la répétition sans valeur (instrument non vérifié).
    ⑨ CE QUI CLOCHE — Le dossier porte, NON TRONQUÉES, les lignes des années d'examen de VALEURS_TTF.csv et de
      TABLE_DES_DIVIDENDES.csv (c'est la décision : un dossier non tronqué). Ce qui protège les 30 % : seul le processus
      du calibrage les lit (`garde_des_lectures`, ROUGE sinon), et le calibrage ne joue que C5-ETENDU-10 sur le jeu du
      golden ; le jugement de la fiche, dans le même processus, lit le monde arrêté (instance à part du module des
      positions, `JUGE_DES_STRATEGIES.module_des_positions_du_calibrage`).
    ⑩ EFFET — écrit le dossier d'étalonnage (à côté de la copie).
    ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
    import glob as _glob
    lu = subprocess.run([sys.executable, "-B", "-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "print(json.dumps(list(C.FICHIERS_DE_L_ETALONNAGE_DU_JUGE)))")],
        cwd=copie, capture_output=True, text=True, timeout=DELAIS["court"])
    if lu.returncode:
        raise Impossible("contrat de la copie illisible (FICHIERS_DE_L_ETALONNAGE_DU_JUGE) : %s" % lu.stderr[-300:])
    motifs = json.loads(lu.stdout.strip().splitlines()[-1])
    d = dossier_de_l_etalonnage(copie)
    shutil.rmtree(d, ignore_errors=True)
    copies = []
    for motif in motifs:
        trouves = sorted(_glob.glob(os.path.join(copie, motif)))
        if len(trouves) != 1:
            raise Impossible("étalonnage du calibrage : le motif %s répond %d fois dans la copie (un seul attendu)"
                             % (motif, len(trouves)))
        rel = os.path.relpath(trouves[0], copie).replace(os.sep, "/")
        os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
        shutil.copyfile(trouves[0], os.path.join(d, rel))
        copies.append(rel)
    return copies


def processus_du_calibrage(entrees, exige=LECTEUR_EXIGE):
    """Rend l'ensemble des pid des processus lancés par le jeu des versions, c'est-à-dire du juge de son calibrage.

    ① RÔLE — Reconnaître, dans le journal du crochet, le SEUL processus autorisé à lire le dossier d'étalonnage.
    ② CONTEXTE D'APPEL — `garde_des_lectures`.
    ③ ENTRÉE — les entrées du journal (`lire_le_journal`), `exige` : le programme du jeu des versions (LECTEUR_EXIGE).
    ④ CONDITIONS D'ENTRÉE — le crochet a noté DEBUT (pid, argv, orig) et LANCE (pid du lanceur, arguments).
    ⑤ SORTIE — UNE valeur : un ensemble d'entiers (vide si aucun). [rend: 1]
    ⑥ TRAITEMENT — ① les pid des processus dont la commande nomme `exige` · ② les commandes qu'ils ont LANCÉES
      (lignes LANCE de ces pid) · ③ les processus dont la ligne DEBUT porte l'une de ces commandes (« orig », la ligne
      de commande réelle de Python, comparée sans son premier élément, l'exécutable).
    ⑦ UNITÉ — pid.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 13h22 (A-1472) : le dossier est réservé au SEUL calibrage. La
      PROPRIÉTÉ de l'appel, et non un nom de fichier : JOUER_LES_VERSIONS ne lance qu'UN processus, le juge de
      `calibrer_par_le_juge` (un seul `subprocess.run` dans programmes/JOUER_LES_VERSIONS.py, relevé le 13-12-2026) ;
      c'est aussi le seul à qui il transmet la variable d'étalonnage (CONTRATS.VARIABLE_D_ETALONNAGE_DU_CALIBRAGE).
    ⑨ CE QUI CLOCHE — ① Si JOUER lance un jour un second processus, il serait reconnu lui aussi comme calibrage :
      limite consignée au BACKLOG (A-1472). ② Un petit-enfant du juge n'est pas reconnu (il serait ROUGE
      s'il lisait le dossier : la règle la plus stricte).
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    jeu = {e.get("pid") for e in entrees if e.get("e") == "DEBUT" and exige in " ".join(e.get("argv") or [])}
    lancees = [tuple(e.get("a") or [])[1:] for e in entrees if e.get("e") == "LANCE" and e.get("pid") in jeu]
    return {e.get("pid") for e in entrees if e.get("e") == "DEBUT" and e.get("pid") not in jeu
            and tuple(e.get("orig") or [])[1:] in lancees and tuple(e.get("orig") or [])[1:]}


# ═══════════════════════════════ LES GARDES ═══════════════════════════════

def environnement_garde(journal, etalonnage=None, variables=None):
    """Rend l'environnement d'un lancement gardé : le crochet en tête de PYTHONPATH, le journal nommé, et le dossier
    d'étalonnage du calibrage désigné s'il est donné.

    ① RÔLE — Poser le crochet sous le nom « sitecustomize » ; désigner l'étalon du calibrage (A-1472).
    ② CONTEXTE D'APPEL — `lancer_garde`. ③ ENTRÉE — le chemin du journal ; `etalonnage` : le dossier d'étalonnage du
    calibrage, ou None ; `variables` : le couple (VARIABLE_D_ETALONNAGE, VARIABLE_D_ETALONNAGE_DU_CALIBRAGE) lu dans le
    contrat de la copie (`variables_d_etalonnage`), exigé avec `etalonnage`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT —
    un dossier temporaire à côté du journal, le crochet y est copié sous « sitecustomize.py » ; avec `etalonnage`, la
    variable CONTRATS.VARIABLE_D_ETALONNAGE_DU_CALIBRAGE (« ETALONNAGE_DU_CALIBRAGE_PAR_LE_JUGE ») le désigne, et
    CONTRATS.VARIABLE_D_ETALONNAGE (« ETALONNAGE_DU_DEPOT ») est ÔTÉE de l'environnement. ⑦ UNITÉ — —.
    ⑧ POURQUOI — `site` importe le premier sitecustomize de sys.path. L'étalon : décision de Jean-Luc du 13-12-2026 à
    13h22 (A-1472) — un dossier réservé au SEUL calibrage ; la variable posée ici n'est lue que par
    `JOUER_LES_VERSIONS.calibrer_par_le_juge`, qui la transmet sous le nom ETALONNAGE_DU_DEPOT au seul juge qu'il lance
    (poser ETALONNAGE_DU_DEPOT pour toute la chaîne l'aurait donnée à tout programme qui la lit). ⑨ CE QUI CLOCHE — en-tête du crochet ⑨.
    ⑩ EFFET — écrit un dossier. ⑪ TERMINAISON — rend la main. [sort: non]"""
    d = os.path.join(os.path.dirname(journal), "crochet")
    os.makedirs(d, exist_ok=True)
    shutil.copyfile(CROCHET, os.path.join(d, "sitecustomize.py"))
    env = dict(os.environ)
    env["PYTHONPATH"] = d + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    env[VARIABLE_DU_JOURNAL] = journal
    if etalonnage is not None:
        var_depot, var_calibrage = variables
        env.pop(var_depot, None)
        env[var_calibrage] = etalonnage
    return env


def variables_d_etalonnage(copie):
    """Rend (VARIABLE_D_ETALONNAGE, VARIABLE_D_ETALONNAGE_DU_CALIBRAGE) lus dans le contrat de la copie.

    ① RÔLE — Les noms des deux variables d'environnement de l'étalonnage, jamais recopiés (R-708 : deux écritures
      d'une même chose divergent toujours). ② CONTEXTE D'APPEL — `lancer_garde`, quand la copie a un dossier
      d'étalonnage. ③ ENTRÉE — la copie. ④ CONDITIONS D'ENTRÉE — programmes/CONTRATS_DES_FICHIERS.py de la copie se
      charge. ⑤ SORTIE — DEUX valeurs : deux textes (« ETALONNAGE_DU_DEPOT », « ETALONNAGE_DU_CALIBRAGE_PAR_LE_JUGE »
      au 13-12-2026). [rend: 2] ⑥ TRAITEMENT — chargement du fichier par son chemin, sous un nom à part (aucun conflit
      avec un contrat d'une autre racine déjà importé). ⑦ UNITÉ — —. ⑧ POURQUOI — décision de Jean-Luc du 13-12-2026 à
      13h22 (A-1472) : `environnement_garde` ⑧. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le contrat (des définitions).
    ⑪ TERMINAISON — rend la main, ou lève ce que le chargement lève. [sort: non]"""
    import importlib.util as _iu
    sp = _iu.spec_from_file_location("_contrat_de_l_etalonnage",
                                     os.path.join(copie, "programmes", "CONTRATS_DES_FICHIERS.py"))
    m = _iu.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.VARIABLE_D_ETALONNAGE, m.VARIABLE_D_ETALONNAGE_DU_CALIBRAGE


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
    """Rend (entrées qui partiraient du monde arrêté, plus grande date ponctuelle, forme, entrées à intervalle dont une
    borne est ≥ début) d'un fichier de données, QUEL QUE SOIT son format, ou None (aucune valeur datée).

    ① RÔLE — Le jugement par le CONTENU d'un fichier lu par la chaîne (PA-2, PA-2 bis, A-1414).
    ② CONTEXTE D'APPEL — `garde_des_lectures` ; les épreuves.
    ③ ENTRÉE — un chemin, le début (la frontière) et la fin des années d'examen (AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : None, ou un quadruplet (entier, texte ou None, forme parmi « texte », « json », « jsonl »,
      avec « .gz » si compressé, entier). [rend: 1]
    ⑥ TRAITEMENT — `dates_au_dela` (LA décision de la troncature, `retraits_d_un_fichier`, R-708) et la forme.
    ⑦ UNITÉ — entrées.
    ⑧ POURQUOI — PA-2 (11-12-2026) : juger par le contenu, pas par l'extension. A-1414 (Jean-Luc, 11-12-2026, 20h43) :
      une entrée à une date des années d'examen est rouge ; une entrée à intervalle est tolérée et déclarée.
    ⑨ CE QUI CLOCHE — `date_d_une_valeur` ⑨ : une date écrite dans une phrase n'est pas une valeur ; un fichier lu
      puis réécrit est jugé sur sa forme finale (en-tête ⑨ ④).
    ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main, ou lève ContenuInjugeable / OSError (l'appelant rougit). [sort: non]"""
    m = dates_au_dela(chemin, debut, fin)
    if m is None:
        return None
    return m[0], m[1], lire_le_contenu(chemin)[0], m[2]


def garde_des_lectures(entrees, copie, frontiere, fin, exige=LECTEUR_EXIGE, reserver_l_etalonnage=True,
                       exiger_une_source=True):
    """Juge le journal : rend (état, lignes), état ∈ {"VERT", "ROUGE", "IMPOSSIBLE"}.

    ① RÔLE — LA preuve qu'aucune séance des années d'examen n'a été lue. ② CONTEXTE D'APPEL — `tranche`, `mesurer`,
    les épreuves. ③ ENTRÉE — les entrées du journal, la copie, la frontière, la fin des années d'examen, `exige` : le
    programme dont une ligne DEBUT est exigée (LECTEUR_EXIGE par défaut ; les mesures exigent ce programme-ci),
    `reserver_l_etalonnage` : vrai toujours, faux SEULEMENT pour le sabotage E3s (la restriction au calibrage retirée),
    `exiger_une_source` : vrai toujours, faux SEULEMENT pour le sabotage S25s (A-1473).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : l'état et les lignes d'explication. [rend: 2]
    ⑥ TRAITEMENT — ① aucune ligne DEBUT d'un processus dont la commande nomme LECTEUR_EXIGE → IMPOSSIBLE (le crochet
    n'a pas tourné là où les cours se lisent) · ② une ligne LANCE d'un Python avec un drapeau de DRAPEAUX_AVEUGLES →
    ROUGE · ③ chaque chemin OUVRE distinct en lecture qui n'est pas du code (`est_du_code`), QUEL QUE SOIT son nom :
    hors de la copie et hors de l'installation de Python ou du système (`est_du_systeme`) → ROUGE ; dans la copie,
    injugeable (`ContenuInjugeable` : binaire, trop gros) → ROUGE ; une entrée datée dans [frontière, fin]
    (`dates_lues`, la propriété de la troncature : une entrée à une date ≥ frontière) → ROUGE ; les entrées à
    INTERVALLE dont une borne est ≥ frontière sont tolérées et DÉCLARÉES, fichier par fichier, sur une ligne qui
    commence par « INTERVALLES TOLÉRÉS » (A-1414), avec leur nature ; un tableau toléré qui n'est pas une table de
    composition (`est_une_table_de_composition`) → ROUGE (PA2-1, Jean-Luc, 13-12-2026, 01h18), SAUF ses entrées
    mesurées PERMISES par `mesures_tolerees` (A-1473 : tableau relevé à une source ET entrée qui commence avant la
    frontière), NOMMÉES sur une ligne « MESURES RELEVÉES À UNE SOURCE, CONNUES AVANT LA FRONTIÈRE » ; une seule entrée
    INTERDITE suffit à rougir · ③bis (A-1472) un fichier
    lu sous le DOSSIER D'ÉTALONNAGE du calibrage (`dossier_de_l_etalonnage`) : lu par un processus du calibrage
    (`processus_du_calibrage`) → toléré et NOMMÉ sur une ligne qui commence par « ÉTALONNAGE DU CALIBRAGE » ; lu par
    tout autre processus → ROUGE ; il n'est pas jugé par ses dates (il est, par décision, non tronqué) · ④ sinon VERT,
    avec les comptes (PA-2 bis, 11-12-2026).
    ⑦ UNITÉ — fichiers. ⑧ POURQUOI — sens en tête. Le ③bis : décision de Jean-Luc du 13-12-2026 à 13h22 (« 1 » après
    « Que ferait un expert ? », A-1472) — un dossier d'étalonnage non tronqué, RÉSERVÉ au seul calibrage du juge ;
    « lecture de ce dossier par un autre processus que le calibrage → ROUGE ; lecture par le calibrage → nommée ». Cas
    fondateur : passage GitHub RepABT0 de 03h50 le 13-12-2026, calibrage en échec (VALEURS_TTF.csv et
    TABLE_DES_DIVIDENDES.csv tronqués de leurs années 2024-2026). La permission du ③ : décisions de Jean-Luc du
    13-12-2026 à 13h52 et 13h56 (A-1473) — `mesures_tolerees` ⑧ ; cas réel : la garde rougissait sur
    donnees/BAREME_FRAIS.csv (taxe 0,3 % du 2017-01-01 au 2025-03-31), sans laquelle aucun gain ne se calcule. ⑨ CE QUI CLOCHE — en-tête ⑨ ④ ; un CSV ouvert puis
    effacé n'est plus jugeable : il est compté ROUGE (« disparu ») ; `processus_du_calibrage` ⑨. ⑩ EFFET — lit les CSV notés. ⑪ TERMINAISON — rend la main.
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
    lecteurs = {}
    for e in entrees:
        if (e.get("e") == "OUVRE" and not est_du_code(str(e.get("p", "")))
                and not (isinstance(e.get("m"), str) and "r" not in e["m"] and "+" not in e["m"])):
            lecteurs.setdefault(e["p"], set()).add(e.get("pid"))
    vus = sorted(lecteurs)
    dates, sans, formes, systeme, tolere = 0, 0, {}, 0, {}
    # A-1472 (décision de Jean-Luc du 13-12-2026 à 13h22) : le dossier d'étalonnage du calibrage, réservé au juge que
    # lance le jeu des versions ; lu par lui : nommé ; lu par un autre : ROUGE
    etal = dossier_de_l_etalonnage(copie)
    calibrage = processus_du_calibrage(entrees, exige)
    lus_par_le_calibrage, connues = [], []
    for p in vus:
        reel = os.path.realpath(p)
        if reel.startswith(etal + os.sep):
            autres = lecteurs[p] - calibrage
            if autres and reserver_l_etalonnage:
                argv = {a for e in entrees if e.get("e") == "DEBUT" and e.get("pid") in autres
                        for a in [" ".join((e.get("argv") or [])[:2])]}
                rouges.append("dossier d'étalonnage du calibrage lu par un AUTRE processus que le calibrage (A-1472) : "
                              "%s, par %s" % (os.path.relpath(reel, etal), " | ".join(sorted(argv)) or autres))
            else:
                lus_par_le_calibrage.append(os.path.relpath(reel, etal))
            continue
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
        if m[3]:
            # PA2-1 (décision de Jean-Luc du 13-12-2026 à 01h18, « 1 ») : le tableau toléré est NOMMÉ avec sa nature,
            # et ROUGE s'il n'est pas une table de composition
            rel = os.path.relpath(reel, copie)
            compo = est_une_table_de_composition(reel, frontiere)
            # A-1473 (décisions de Jean-Luc du 13-12-2026 à 13h52 et 13h56) : une entrée mesurée est PERMISE si son
            # tableau est relevé à une source ET si elle commence avant la frontière ; toute autre reste ROUGE
            permises, interdites = ([], []) if compo else mesures_tolerees(reel, frontiere, exiger_une_source)
            nature = ("table de composition" if compo else "relevé à une source, connu avant la frontière"
                      if not interdites else "PAS une table de composition")
            tolere[rel] = "%d (%s)" % (m[3], nature)
            if permises:
                connues.append("%s : %s" % (rel, " | ".join(permises)))
            if interdites:
                rouges.append("tableau à intervalles lu qui n'est PAS une table de composition (%d entrée(s) tolérée(s) "
                              "portent une mesure sans être relevées à une source et connues avant la frontière ; "
                              "décisions de Jean-Luc du 13-12-2026, PA2-1 et A-1473) : %s — %s"
                              % (len(interdites), rel, " | ".join(interdites[:3])))
        if m[0]:
            rouges.append("fichier lu (%s) avec %d %s %s..%s : %s"
                          % (m[2], m[0], FUITE, frontiere, fin, os.path.relpath(reel, copie)))
    lignes_t = ["INTERVALLES TOLÉRÉS (A-1414, R-770 : composition et noms futurs connus du monde arrêté) — tableaux "
                "réellement lus : %s" % (" · ".join("%s %s" % x for x in sorted(tolere.items())) or "aucun")]
    lignes_t.append("MESURES RELEVÉES À UNE SOURCE, CONNUES AVANT LA FRONTIÈRE (A-1473) — entrées permises : %s"
                    % (" · ".join(connues) or "aucune"))
    lignes_t.append("ÉTALONNAGE DU CALIBRAGE (A-1472) — fichiers du dossier réservé lus par le calibrage seul : %s"
                    % (" · ".join(sorted(lus_par_le_calibrage)) or "aucun"))
    lignes = ["%d processus Python notés · %d fichiers non-code distincts lus (%d datés %s, %d sans date, %d de "
              "l'installation de Python ou du système) · années d'examen %s..%s"
              % (len(debuts), len(vus), dates, formes, sans, systeme, frontiere, fin)]
    return ("ROUGE" if rouges else "VERT"), lignes + lignes_t + rouges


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
    avec `environnement_garde` ; le dossier d'étalonnage de la copie (`dossier_de_l_etalonnage`) y est désigné s'il
    existe (A-1472). ⑦ UNITÉ — secondes. ⑧ POURQUOI — l'étalon : `environnement_garde` ⑧ (décision de Jean-Luc du
    13-12-2026 à 13h22). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du programme. ⑪ TERMINAISON — bornée. [sort: non]"""
    etal = dossier_de_l_etalonnage(copie) if os.path.isdir(dossier_de_l_etalonnage(copie)) else None
    try:
        p = subprocess.run([sys.executable, "-B"] + list(args), cwd=copie, capture_output=True, text=True,
                           timeout=delai, env=environnement_garde(journal, etal, etal and variables_d_etalonnage(copie)))
    except subprocess.TimeoutExpired as e:
        return 124, "%s%s\nDÉLAI DE %d s DÉPASSÉ" % (e.stdout or "", e.stderr or "", delai)
    return p.returncode, p.stdout + p.stderr


# la marque d'une FUITE dans les lignes de `garde_des_lectures` : écrite une fois, lue par `avertissement_a_1399`
FUITE = "entrée(s) à une date des années d'examen"


def avertissement_a_1399(etat, lignes):
    """Rend l'avertissement A-1399 à imprimer avec un verdict, d'après l'état RÉEL de la garde des lectures.

    ① RÔLE — Que quiconque lit « TOUT TIENT » sache ce que la garde a vu (T-4 du relu préparatoire 4 de Cowork,
    11-12-2026 : le défaut connu d'A-1399 se dit DANS LA SORTIE, à chaque mode qui rend un verdict ou des chiffres).
    ② CONTEXTE D'APPEL — `tranche`, `mesurer_une_tranche`, `mesurer`, `epreuves`. ③ ENTRÉE — l'état et les lignes de
    `garde_des_lectures` (ou, pour les épreuves, celles qu'elles composent de P2). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un texte. [rend: 1] ⑥ TRAITEMENT — état IMPOSSIBLE → « rien n'est prouvé » ; une ligne qui
    porte FUITE → la fuite, nombre de fichiers ; sinon la seule limite déclarée des intervalles, avec la ligne
    « INTERVALLES TOLÉRÉS ». ⑦ UNITÉ — fichiers. ⑧ POURQUOI — A-1399 : la répétition est installée avec une condition
    bloquante ; A-1414 (décision de Jean-Luc du 11-12-2026 à 20h43) : un texte figé qui annonce une fuite réparée serait
    faux, un texte qui la tait aussi. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if etat == "IMPOSSIBLE":
        return ("AVERTISSEMENT (A-1399) : la garde des lectures n'a pas pu juger ; rien n'est prouvé, ces chiffres ne "
                "servent pas à décider d'ouvrir les 30 %.")
    fuites = [x for x in lignes if FUITE in x]
    if fuites:
        return ("AVERTISSEMENT (A-1399) : FUITE — %d fichier(s) lu(s) portent une entrée à une date des années "
                "d'examen (lignes ci-dessus) ; ces chiffres ne servent pas à décider d'ouvrir les 30 %%." % len(fuites))
    tol = next((x for x in lignes if x.startswith("INTERVALLES TOLÉRÉS")), "INTERVALLES TOLÉRÉS : non relevés")
    return ("AVERTISSEMENT (A-1399, limite déclarée de R-770) : aucune entrée à une date des années d'examen n'est lue ; "
            "le monde arrêté connaît la composition du CAC et les noms futurs (%s). A-1399 reste ouverte jusqu'à la "
            "relecture de la réparation A-1414." % tol)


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
    print(avertissement_a_1399(e1, l1))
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


SANS_ENVOYEE = "sans objet : 0 version envoyée"


def mesures_du_juge(copie, resultats, envoyees, pf, frontiere):
    """Les mesures du juge à cette taille, par ses vraies fonctions ; rend le dictionnaire des chiffres.

    ① RÔLE — Ce que rend le juge : N, méthode, groupes, k, barres, contrôle 1, et la PBO (B3, 16-12-2026). ② CONTEXTE D'APPEL — `main`, modes
    internes « mesures » (lancé par `mesurer`, sous la garde : le résultat assemblé, les envoyées du tri) et
    « mesures-tranche » (la petite tranche locale : le fichier d'UNE tranche, ses versions toutes prises pour
    envoyées). ③ ENTRÉE — la copie, le fichier de résultats, les versions envoyées, la pseudo-frontière, la frontière.
    ④ CONDITIONS D'ENTRÉE — les séries sont à côté du fichier de résultats (CONTRATS.chemin_des_series_a_cote). ⑤ SORTIE — UNE
    valeur : dictionnaire. [rend: 1] ⑥ TRAITEMENT — ① séries des 70 % lues par `KR.lire_les_series_par_version(…,
    pseudo-frontière)` · ② versions JOUÉES = les lignes du résultat assemblé · ③ complétion des versions sans série par
    `JUGER_UNE_FICHE.series_de_toutes_les_versions_jouees` · ④ alignement `KR.aligner_sur_le_calendrier` ·
    ⑤ `KR.regrouper_en_disant_la_methode` → groupes, méthode, raison · ⑥ k : `KR.compter_les_essais(séries des
    envoyées, …, entrees_du_registre=[])` · ⑦ barres : chaque clé de `J.table_de_la_loi_et_des_seuils_en_attente`
    par `J.seuil_de_la_loi(table, clé, k)` ; sans envoyée (A-1486, AFFICHAGE seulement) : « k_affiche » et les barres
    qui dépendent de k disent SANS_ENVOYEE, « k_du_registre » dit la case « k » de R-505 (nombre, ou pourquoi elle n'en
    est pas un) · ⑧ contrôle 1 : sa part structurelle (`controle_1`) · ⑨ (A-1518) « tri_possible » : `mesurables_au_tri` sur les
    lignes du fichier de résultats, largeur lue par `MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large`. ⑦ UNITÉ — voir chaque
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
    # A-1486 (AFFICHAGE SEULEMENT, aucun calcul changé) : sans version envoyée, k n'a pas d'objet — on le dit, au lieu
    # de « k inconnu (None) » ; et on montre ce que porte la case « k » du registre (R-505), nombre ou non
    if not envoyees:
        m["k_affiche"] = SANS_ENVOYEE
    k_reg, r_reg = J.seuil_de_la_loi(table, "k", None) if table else (None, "table de R-505 illisible")
    m["k_du_registre"] = k_reg if k_reg is not None else "pas un nombre — " + r_reg[:160]
    m["barres"] = {}
    for cle in sorted(table or {}):
        v, raison = J.seuil_de_la_loi(table, cle, m["k"])
        if v is None and not envoyees and raison.startswith("k inconnu"):
            raison = "%s (%s)" % (SANS_ENVOYEE, raison[raison.find("«"):] if "«" in raison else raison)
        m["barres"][cle] = v if v is not None else "— " + raison[:120]
    m["controle_1"] = controle_1(envoyees, groupes, {v: not any(gains[v]) for v in jouees})
    # B3 (expert neuf « surapprentissage », 16-12-2026) : la PBO, le seul contrôle calculé ENTIÈREMENT sur les 70 %,
    # mesurée à cette taille par la fonction du juge (`MODULE_SURAPPRENTISSAGE.mesurer_le_surapprentissage`, appelée
    # comme `JUGER_UNE_FICHE._surapprentissage` : toutes les versions jouées, gain ÷ la mise d'un jeton par séance).
    SU, POS = programmes_de(copie, "MODULE_SURAPPRENTISSAGE", "MODULE_POSITIONS")
    mise = float(POS.CAPITAL)
    if len(jouees) >= 2 and cal:
        matrice = [[gains[v][i] / mise for v in sorted(jouees)] for i in range(len(cal))]
        mp, rp = SU.mesurer_le_surapprentissage(matrice)
        m["pbo"] = (None if mp is None else mp.get("pbo"))
        m["pbo_raison"] = rp if mp is None else ""
        m["pbo_detail"] = {} if mp is None else {c: mp.get(c) for c in ("n_combinaisons", "n_blocs", "n_versions",
                                                                         "lignes_utilisees", "logit_median")}
    else:
        m["pbo"], m["pbo_raison"], m["pbo_detail"] = None, "moins de deux versions jouées ou aucune séance", {}
    # A-1486, exigence (c)3 du statisticien (passe 3, 16-12-2026) : sans version envoyée, une PSEUDO-ENVOYÉE passe les
    # mêmes fonctions du juge — jamais écrite au registre, à une fiche ni à aucun fichier
    if not envoyees and jouees:
        lignes = {l["id_version"]: l for l in csv.DictReader(open(resultats, encoding="utf-8"))}
        m["pseudo_envoyee"] = juger_la_pseudo_envoyee(copie, jouees, gains, groupes, cal, lignes, table)
    # A-1518 (condition 6 du praticien, passe 5 du 17-12-2026) : le compte du tri de la ligne POSSIBLE / EXCLU D'AVANCE
    C2m, = programmes_de(copie, "MODULE_CONTROLE_2_DU_HASARD")
    larg, _ = C2m.largeur_du_filtre_large(copie)
    m["tri_possible"] = mesurables_au_tri(copie, list(csv.DictReader(open(resultats, encoding="utf-8"))),
                                          float(larg) if larg is not None else None)
    return m


# ─── LA LIGNE « POSSIBLE / EXCLU D'AVANCE » (condition 6 du praticien, passe 5 des experts du 17-12-2026 ; A-1518) ───
# Les deux seuils du praticien, écrits à l'avance (PASSE2_PRATICIEN.md, 16-12-2026, points 6 et 7) : « il faut nombre de
# tirages + 1 ≥ k ÷ 0,05 × 2 » et « Le Sharpe dégonflé exigé doit être affiché, en unité annuelle […], et valoir ≤ 1,5 ».
# Ils vivent ICI, une fois (R-708) ; /tmp/confronter_seuils.py (hors dépôt) portait la même définition (seuils 23, 32, 33).
MARQUE_POSSIBLE = "POSSIBLE / EXCLU D'AVANCE"
FACTEUR_DES_TIRAGES_PRATICIEN = 2          # « tirages + 1 ≥ k ÷ 0,05 × 2 » (point 6)
BARRE_DU_POINT_6 = 0.05                    # le 0,05 de « k ÷ 0,05 »
SHARPE_EXIGE_MAXIMUM_PAR_AN = 1.5          # « ≤ 1,5 » (point 7), Sharpe dégonflé exigé annualisé
POSSIBLE, EXCLU, INCONNU_PE = "POSSIBLE", "EXCLU D'AVANCE", "INCONNU"


def mesurables_au_tri(racine, lignes, largeur):
    """Compte, au niveau du TRI, les versions mesurables aux deux critères d'E4-2 et la plus petite p70 atteignable.

    ① RÔLE — La moitié « tri » de la ligne POSSIBLE / EXCLU D'AVANCE. ② CONTEXTE D'APPEL — `mesures_du_juge` (les
    versions jouées) ; echanges/preuves_constat_2026-12-17/PRODUIRE_LA_LIGNE_POSSIBLE_EXCLU.py (les 3 150 versions des
    blocs de tranche d'une mesure déjà faite) ; l'épreuve X de `epreuves`. ③ ENTRÉE — la racine (ses programmes), les
    lignes de résultats (dictionnaires du contrat), la largeur du filtre large (probabilité dans ]0, 1[, ou None).
    ④ CONDITIONS D'ENTRÉE — au moins une ligne. ⑤ SORTIE — UNE valeur : dictionnaire {« N », « mesurables_aux_deux »,
    « tirages_p70 », « p70_min_atteignable », « barre_1_sur_N », « raison »}. [rend: 1] ⑥ TRAITEMENT — N = nombre de
    lignes ; une ligne est mesurable aux deux critères si le VRAI `TRIER_LES_VARIANTES.passe_le_critere` (R-708), appelé
    avec le critère du tri VIDÉ et la case des types perdants mise à « 0 » (ces barres-là ne sont pas des critères d'E4-2),
    ne la déclare pas non mesurable ; la plus petite p70 atteignable est 1 ÷ (M + 1), M = le nombre de tirages que
    `MODULE_JUGEMENT.probabilite_que_le_gain_soit_du_hasard` tire au seuil 1 ÷ N (le plus grand de TIRAGES_MINIMUM et
    de l'arrondi supérieur de DEPASSEMENTS_POUR_CONCLURE × N) ; M > TIRAGES_MAXIMUM → None (le juge refuse).
    ⑦ UNITÉ — versions ; probabilités ; tirages. ⑧ POURQUOI — Praticien, passe 4 (17-12-2026) : la ligne doit être
    calculée « au niveau du TRI comme au niveau du juge » — « Une ligne qui ne regarderait que les points 6 et 7 dirait
    « possible » à tort ». ⑨ CE QUI CLOCHE — ① la formule de M est RECOPIÉE de MODULE_JUGEMENT l. 2751 (comme
    CALIBRER_LE_HASARD_DES_GAINS le fait déjà) : ses constantes sont lues, pas la formule — dette R-708 consignée à
    A-1518 ; ② N = lignes reçues, doublons non retirés (le tri, lui, compte les versions uniques ; à la mesure
    50092219395 les deux font 3 150) ; ③ largeur None → aucune ligne n'est mesurable (le tri s'arrêterait).
    ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import math as _m
    T, MJ = programmes_de(racine, "TRIER_LES_VARIANTES", "MODULE_JUGEMENT")
    import CONTRATS_DES_FICHIERS as _CT
    n = len(lignes)
    d = {"N": n, "mesurables_aux_deux": 0, "tirages_p70": None, "p70_min_atteignable": None,
         "barre_1_sur_N": (1.0 / n) if n else None, "raison": ""}
    if not n:
        d["raison"] = "aucune version"
        return d
    if not isinstance(largeur, float) or not 0.0 < largeur < 1.0:
        d["raison"] = "largeur du filtre large illisible (%r) : aucune version mesurable" % (largeur,)
    else:
        b = {"N": n, "largeur": largeur}
        for l in lignes:
            _, nm, _ = T.passe_le_critere(dict(l, **{_CT.COLONNE_DES_TYPES_PERDANTS_70: "0"}), [], b)
            d["mesurables_aux_deux"] += not nm
    tirages = max(MJ.TIRAGES_MINIMUM, _m.ceil(MJ.DEPASSEMENTS_POUR_CONCLURE * n))
    d["tirages_p70"] = tirages
    if tirages <= MJ.TIRAGES_MAXIMUM:
        d["p70_min_atteignable"] = 1.0 / (tirages + 1)
    else:
        d["raison"] = (d["raison"] + " ; " if d["raison"] else "") + "M %d > TIRAGES_MAXIMUM : p70 refusée" % tirages
    return d


def ligne_possible_ou_exclu(m):
    """Rend (état, texte) de la ligne « POSSIBLE / EXCLU D'AVANCE » à partir du dictionnaire MESURES.

    ① RÔLE — Dire, avant de regarder une seule p, si les barres laissaient une chance à une version (praticien, passe 3,
    point 2 : « une ligne « possible / exclu d'avance » pour le seuil 8 »). ② CONTEXTE D'APPEL — `main`, mode
    « mesures », juste après la ligne MESURES ; le programme de preuve du constat (mesure 50092219395) ; l'épreuve X.
    ③ ENTRÉE — `m` : le dictionnaire MESURES (`mesures_du_juge`), avec ou sans « tri_possible ». ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : l'état d'ensemble (POSSIBLE, EXCLU D'AVANCE, INCONNU) et la ligne.
    [rend: 2] ⑥ TRAITEMENT — TRI : POSSIBLE si au moins une version est mesurable aux deux critères ET la plus petite p70
    atteignable est strictement sous 1/N ; EXCLU si l'un des deux manque ; INCONNU sans « tri_possible ». JUGE : k = celui
    des envoyées s'il est un nombre, sinon celui de la pseudo-envoyée (comme /tmp/confronter_seuils.py) ; point 6 :
    tirages exigés du contrôle 2 + 1 ≥ k ÷ 0,05 × 2 ; point 7 : Sharpe exigé annualisé ≤ 1,5 ; POSSIBLE si les deux
    tiennent, EXCLU si l'un ne tient pas, INCONNU si une grandeur manque. ENSEMBLE : POSSIBLE seulement si TRI et JUGE le
    sont ; EXCLU si l'un est EXCLU ; sinon INCONNU. ⑦ UNITÉ — probabilités ; tirages ; Sharpe par an. ⑧ POURQUOI —
    Praticien, passe 5 : « La mesure imprime la ligne « possible / exclu d'avance », au niveau du tri (versions mesurables
    aux deux critères, plus petite p70 atteignable comparée à 1/N) et au niveau du juge (points 6 et 7) ». Un INCONNU
    n'est jamais POSSIBLE (R-734). ⑨ CE QUI CLOCHE — ① le juge n'a de chiffres qu'avec une envoyée ou une pseudo-envoyée ;
    ② le Sharpe exigé est la barre SANS marge de confiance (remarque ① du praticien, passe 5). ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    def nombre(x):
        return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) != float("inf")
    tp = m.get("tri_possible") if isinstance(m.get("tri_possible"), dict) else None
    if tp is None:
        e_t, t_t = INCONNU_PE, "compte du tri absent des mesures"
    else:
        pmin, barre, n_m = tp.get("p70_min_atteignable"), tp.get("barre_1_sur_N"), tp.get("mesurables_aux_deux")
        ok_p = nombre(pmin) and nombre(barre) and pmin < barre
        e_t = POSSIBLE if (nombre(n_m) and n_m >= 1 and ok_p) else EXCLU
        t_t = "%s version(s) sur %s mesurables aux deux critères (p70 et jour au hasard des 70 %%) · plus petite p70 " \
              "atteignable %s%s1/N = %s" % (n_m, tp.get("N"), "%.3g" % pmin if nombre(pmin) else "aucune",
                                            (" < " if ok_p else " ≥ ") if nombre(pmin) else " — ",
                                             "%.6g" % barre if nombre(barre) else "?")
        if tp.get("raison"):
            t_t += " (%s)" % tp["raison"]
    p = m.get("pseudo_envoyee") if isinstance(m.get("pseudo_envoyee"), dict) else {}
    k = m.get("k") if nombre(m.get("k")) else p.get("k")
    c2 = p.get("controle_2") if isinstance(p.get("controle_2"), dict) else {}
    s = p.get("sharpe_exige") if isinstance(p.get("sharpe_exige"), dict) else {}
    te, sa = c2.get("tirages_exiges"), s.get("annualise")
    if not (nombre(k) and nombre(te) and nombre(sa)):
        e_j, t_j = INCONNU_PE, "k %r, tirages exigés %r, Sharpe exigé annualisé %r : grandeur absente" % (k, te, sa)
    else:
        exige = k / BARRE_DU_POINT_6 * FACTEUR_DES_TIRAGES_PRATICIEN
        p6, p7 = te + 1 >= exige, sa <= SHARPE_EXIGE_MAXIMUM_PAR_AN
        e_j = POSSIBLE if (p6 and p7) else EXCLU
        t_j = "point 6 : tirages exigés + 1 = %s %s k ÷ 0,05 × 2 = %.1f (k %s) · point 7 : Sharpe exigé %.3f / an %s %s" % (
            te + 1, "≥" if p6 else "<", exige, k, sa, "≤" if p7 else ">", SHARPE_EXIGE_MAXIMUM_PAR_AN)
    if POSSIBLE == e_t == e_j:
        e = POSSIBLE
    elif EXCLU in (e_t, e_j):
        e = EXCLU
    else:
        e = INCONNU_PE
    return e, "%s : %s — TRI : %s — %s · JUGE : %s — %s" % (MARQUE_POSSIBLE, e, e_t, t_t, e_j, t_j)


MARQUE_PSEUDO = "PSEUDO-ENVOYÉE (répétition à blanc, A-1486)"


def controle_2_mesurable(ligne, barre, C, C2):
    """Dit si le contrôle 2 d'une version est MESURABLE à une barre, par les fonctions du juge ; rend (oui/non, raison).

    ① RÔLE — Le critère du choix de la pseudo-envoyée (A-1508). ② CONTEXTE D'APPEL — `choisir_la_pseudo_envoyee` ;
    l'épreuve PE5. ③ ENTRÉE — la ligne du résultat assemblé (dictionnaire), la barre (probabilité, 0,05 ÷ k), les
    modules CONTRATS_DES_FICHIERS et MODULE_CONTROLE_2_DU_HASARD de la copie. Exemple réel (tranche 0 du passage
    49114178805, RepABT0.txt) : RAB-IND-001-RETEST-E01-0003, p 0.955, 199 tirages, placements 10^2.5575 → oui à 0,05.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : booléen, texte. [rend: 2] ⑥ TRAITEMENT — p, tirages,
    placements lus aux colonnes du contrat ; `C2.juger_la_barre(p, tirages, barre)` ne rend pas INCONNU (p mesurée,
    1 ÷ tirages sous la barre, DÉL-D38) ; les placements sont chiffrés et `C2.juger_les_placements(placements, barre)`
    ne rend pas INCONNU (assez de placements distincts pour que p PUISSE passer sous la barre). ⑦ UNITÉ — probabilité,
    tirages, log10 des placements. ⑧ POURQUOI — R-708 : la mesurabilité est celle que le juge appliquera, rien n'est
    recopié. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    def nombre(x):
        try:
            return float(x) if str(x).strip() != "" else None
        except ValueError:
            return None
    p2, t2, pl2 = (nombre(ligne.get(C.COLONNE_P_HASARD_70)), nombre(ligne.get(C.COLONNE_TIRAGES_HASARD_70)),
                   nombre(ligne.get(C.COLONNE_PLACEMENTS_HASARD_70)))
    t2 = int(t2) if t2 is not None and t2 == int(t2) else t2
    etat, r = C2.juger_la_barre(p2, t2, barre)
    if etat == "INCONNU":
        return False, r
    if pl2 is None:
        return False, "placements non chiffrés"
    e_pl = C2.juger_les_placements(pl2, barre)
    if e_pl and e_pl[0] == "INCONNU":
        return False, e_pl[1]
    return True, ""


def choisir_la_pseudo_envoyee(jouees, lignes, barre_de, C, C2):
    """Choisit la pseudo-envoyée : la PREMIÈRE version, dans l'ordre du tri, dont le contrôle 2 est mesurable.

    ① RÔLE — A-1508 : que le contrôle 2 de la pseudo-envoyée soit CHIFFRÉ, pas INCONNU par construction.
    ② CONTEXTE D'APPEL — `juger_la_pseudo_envoyee` ; l'épreuve PE5. ③ ENTRÉE — les versions jouées DANS L'ORDRE du
    résultat assemblé (l'ordre de lecture du tri), leurs lignes {id_version : ligne}, `barre_de` : fonction version →
    (k, barre) par les fonctions du juge, les modules du contrat et du contrôle 2. ④ CONDITIONS D'ENTRÉE — au moins une
    version jouée. ⑤ SORTIE — UNE valeur : dictionnaire {version, rang (1 = la première de l'ordre), candidates
    (versions dont p, tirages et placements sont chiffrés), examinees, mesurable, raison}. [rend: 1] ⑥ TRAITEMENT —
    ① les CANDIDATES : les versions, dans l'ordre, dont la ligne porte p, tirages et placements chiffrés (aucune barre
    n'est nécessaire pour le savoir) ; ② dans cet ordre, la première dont `controle_2_mesurable(ligne, barre)` est vrai,
    barre = celle de SA k (`barre_de`) ; ③ aucune → la première version de l'ordre, « mesurable » faux et la raison
    dite (le contrôle 2 rendra INCONNU, et cela s'affiche). ⑦ UNITÉ — versions. ⑧ POURQUOI — A-1508 (décision par délégation de Jean-Luc du 16-12-2026 à 07h22 : « Tu as délégation pour terminer tout les traitements selon les avis de l'expert… Il faut terminer tres vite maintenant », rappelée le 17-12-2026 à 07h22 : « Tu avais délégation pour faire ce que préconise l'expert, pourquoi tu as bloqué ? ») :
    au passage 49920226543 la première version de l'ordre (RAB-IND-001-RETEST-E01-0001) tombait dans le cas A-1128 non
    mesurable, et le contrôle 2 de la pseudo-envoyée rendait INCONNU — le seuil des experts n'était pas jugeable.
    Mesuré le 17-12-2026 sur les 47 sorties de tranches du passage 49114178805 : 290 versions sur 3150 ont p, plus de
    20 tirages et au moins 20 placements. ⑨ CE QUI CLOCHE — la pseudo-envoyée n'est plus « la première » mais « la
    première mesurable » : un choix d'INSTRUMENT, pas une sélection par la performance (p n'entre pas dans le choix,
    seule sa présence). ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main ; au plus une évaluation de k par candidate
    examinée. [sort: non]"""
    candidates = []
    for v in jouees:
        l_ = lignes.get(v) or {}
        if all(str(l_.get(c, "")).strip() != "" for c in (C.COLONNE_P_HASARD_70, C.COLONNE_TIRAGES_HASARD_70,
                                                          C.COLONNE_PLACEMENTS_HASARD_70)):
            candidates.append(v)
    raisons = []
    for i, v in enumerate(candidates):
        _k, barre = barre_de(v)
        if barre is None:
            raisons.append("%s : barre non chiffrée" % v)
            continue
        ok, r = controle_2_mesurable(lignes[v], barre, C, C2)
        if ok:
            return {"version": v, "rang": jouees.index(v) + 1, "candidates": len(candidates), "examinees": i + 1,
                    "mesurable": True,
                    "raison": ("première version, dans l'ordre de lecture du tri, dont le contrôle 2 est mesurable à "
                               "sa barre %.6g (rang %d sur %d jouées ; %d candidate(s) à p, tirages et placements "
                               "chiffrés ; %d examinée(s)) — A-1508" % (barre, jouees.index(v) + 1, len(jouees),
                                                                       len(candidates), i + 1))}
        raisons.append("%s : %s" % (v, r))
    return {"version": jouees[0], "rang": 1, "candidates": len(candidates), "examinees": len(candidates),
            "mesurable": False,
            "raison": ("AUCUNE version au contrôle 2 mesurable (%d candidate(s) sur %d jouées) : la première de "
                       "l'ordre, contrôle 2 INCONNU attendu — %s" % (len(candidates), len(jouees),
                                                                    " | ".join(raisons[:3]) or "aucune candidate"))}


def juger_la_pseudo_envoyee(copie, jouees, gains, groupes, cal, lignes, table):
    """Fait passer à UNE version non envoyée les fonctions du juge d'une vraie envoyée ; rend le dictionnaire des chiffres.

    ① RÔLE — Exigence (c)3 du statisticien (passe 3 des experts du 16-12-2026, reprise par le praticien ; décidée par
    le Chat sous la délégation de Jean-Luc du 16-12-2026 à 07h22 et son accord « 1 » de 22h53) : la répétition à
    taille réelle s'est arrêtée au tri (0 envoyée, passage 49881915644) ; k, la barre 0,05 ÷ k, les contrôles 1 et 2
    n'avaient jamais tourné à cette taille. ② CONTEXTE D'APPEL — `mesures_du_juge`, quand 0 version est envoyée ;
    l'épreuve PE2 de `epreuves`. ③ ENTRÉE — la copie, les versions jouées DANS L'ORDRE du résultat assemblé, leurs
    gains alignés (euros par séance des 70 %), les groupes déjà calculés, le calendrier, les lignes du résultat
    assemblé {id_version : ligne} (A-1508), la table de R-505. ④ CONDITIONS D'ENTRÉE — au moins une version jouée. ⑤ SORTIE — UNE
    valeur : dictionnaire {marque, identifiant, choix, k, k_des_versions, barre_0_05_sur_k, controle_1, controle_2,
    sharpe_exige, refus} ; « refus » liste chaque fonction qui a refusé, avec sa raison telle quelle. [rend: 1]
    ⑥ TRAITEMENT — ① le CHOIX : TRIER_LES_VARIANTES ne CLASSE PAS (il filtre et écrit les retenues dans l'ordre de
    lecture du résultat assemblé, la première de chaque empreinte de réglages) : la pseudo-envoyée est la PREMIÈRE
    version de cet ordre DONT LE CONTRÔLE 2 EST MESURABLE à sa barre (`choisir_la_pseudo_envoyee`, A-1508 ; avant :
    la première tout court, tombée au passage 49920226543 dans le cas A-1128 non mesurable) — jamais « la meilleure » ;
    la raison du choix et le nombre de candidates sont rendus (« choix », « candidates », « rang ») ; ② k :
    `KR.compter_les_essais([sa série], …, entrees_du_registre=[])`, l'appel de `mesures_du_juge` pour une vraie envoyée ;
    ③ barre : `J.seuil_de_la_loi(table, "seuil_du_hasard", k)` ; ④ contrôle 1 : `J.mesurer_le_sharpe_degonfle_par_groupes`
    (sa série en fraction de la mise, les groupes déjà calculés, versions couvertes = toutes les jouées), puis le
    verdict par `J.grille_de_validation(table, "2", k, mesures_externes=…)`, case « sharpe_degonfle » ; ⑤ contrôle 2 :
    sur SES tirages des 70 % (colonnes du contrat), placements par `C2.juger_les_placements(…, barre)`, puis
    `C2.juger_la_barre(p, tirages, barre)` ; tirages exigés `C2.compter_les_tirages_avec_marge(barre)` (A-1509 : la
    marge ×2 du Praticien, A-1504 ; avant : `nombre_de_tirages`), plafond
    `C2.plafond_des_tirages(table)` ; ⑥ Sharpe exigé à N groupes : `SD.sharpe_attendu_du_meilleur_hasard(N,
    SD.variance_des_sharpe_du_hasard(T))`, par séance, puis annualisé par √(séances par an MESURÉES sur le calendrier).
    ⑦ UNITÉ — k : essais ; barre, p : probabilités ; Sharpe : par séance et par an. ⑧ POURQUOI — R-708 : chaque calcul
    est la fonction du juge, rien n'est recopié. ⑨ CE QUI CLOCHE — les séances d'examen (30 %) ne sont PAS jouées (la
    garde du regard unique le refuse, ⑧ de `controle_1`) : le contrôle 1 tourne sur la série des 70 % de la
    pseudo-envoyée, et le contrôle 2 sur ses tirages des 70 %, jugés à la barre des 30 % (0,05 ÷ k) ; T est donc le
    nombre de séances des 70 %. Ce sont des chiffres de L'INSTRUMENT à taille réelle, pas une preuve sur l'examen.
    ⑩ EFFET — aucun : rien n'est écrit. ⑪ TERMINAISON — rend la main. [sort: non]"""
    C, KR, J, C2, SD, POS = programmes_de(copie, "CONTRATS_DES_FICHIERS", "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE",
                                          "MODULE_JUGEMENT", "MODULE_CONTROLE_2_DU_HASARD", "MODULE_SHARPE_DEGONFLE",
                                          "MODULE_POSITIONS")
    maintenant = datetime.datetime.now(PARIS).isoformat(timespec="seconds")

    def barre_de(x):
        """La barre 0,05 ÷ k d'une version. ① RÔLE — k puis la barre, par les fonctions du juge. ② CONTEXTE D'APPEL —
        `choisir_la_pseudo_envoyee`. ③ ENTRÉE — une version jouée. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX
        valeurs : k (ou None), barre (ou None). [rend: 2] ⑥ TRAITEMENT — `KR.compter_les_essais([sa série], …,
        entrees_du_registre=[])`, `J.seuil_de_la_loi(table, "seuil_du_hasard", k)`. ⑦ UNITÉ — essais, probabilité.
        ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
        try:
            k_ = KR.compter_les_essais([gains[x]], copie, maintenant, entrees_du_registre=[])["k"]
        except (ValueError, ArithmeticError, KeyError):
            return None, None
        if not table or not isinstance(k_, int):
            return k_, None
        return k_, J.seuil_de_la_loi(table, "seuil_du_hasard", k_)[0]
    choix = choisir_la_pseudo_envoyee(jouees, lignes, barre_de, C, C2)
    v = choix["version"]
    ligne = lignes.get(v) or {}
    p = {"marque": MARQUE_PSEUDO, "identifiant": v, "refus": [], "choix": choix["raison"],
         "candidates": choix["candidates"], "rang": choix["rang"], "controle_2_mesurable": choix["mesurable"]}

    def refus(nom, raison):
        p["refus"].append("%s : %s" % (nom, raison))
        return "REFUS — " + str(raison)[:300]
    try:
        d = KR.compter_les_essais([gains[v]], copie, datetime.datetime.now(PARIS).isoformat(timespec="seconds"),
                                  entrees_du_registre=[])
        p["k"], p["k_des_versions"] = d["k"], d["k_des_versions"]
    except (ValueError, ArithmeticError, KeyError) as e:
        p["k"] = refus("compter_les_essais", "%s: %s" % (type(e).__name__, e))
    k = p["k"] if isinstance(p["k"], int) else None
    barre, r_b = J.seuil_de_la_loi(table, "seuil_du_hasard", k) if table else (None, "table de R-505 illisible")
    p["barre_0_05_sur_k"] = barre if barre is not None else refus("seuil_de_la_loi seuil_du_hasard", r_b)
    # CONTRÔLE 1
    mise = float(POS.CAPITAL)
    frac = {x: [g / mise for g in gains[x]] for x in jouees}
    mesure, r1 = J.mesurer_le_sharpe_degonfle_par_groupes(frac[v], [[frac[x] for x in g] for g in groupes],
                                                          versions_envoyees=len(jouees))
    c1 = {"N_groupes": len(groupes), "T_seances": len(cal), "rendements": "série des 70 % (30 % non joués)"}
    if mesure is None:
        c1.update(verdict="INCONNU", inconnu=True, raison=refus("mesurer_le_sharpe_degonfle_par_groupes", r1))
    else:
        rendu = J.grille_de_validation(table, "2", k, mesures_externes={"sharpe_degonfle": mesure})
        case = (rendu.get("controles") or {}).get("sharpe_degonfle") or {}
        c1.update(verdict=case.get("etat"), inconnu=case.get("etat") == "INCONNU", sharpe_degonfle=mesure["probabilite"],
                  risque_1_moins_dsr=1.0 - mesure["probabilite"], seuil=case.get("seuil"),
                  versions_couvertes=mesure.get("versions_couvertes"), raison=case.get("raison", ""))
        if not case:
            c1["raison"] = refus("grille_de_validation", "case « sharpe_degonfle » absente du rendu : %s"
                                 % sorted(rendu)[:10])
    p["controle_1"] = c1
    # CONTRÔLE 2 (ses tirages des 70 %, jugés à la barre des 30 %)
    def nombre(x):
        try:
            return float(x) if str(x).strip() != "" else None
        except ValueError:
            return None
    p2, t2, pl2 = (nombre(ligne.get(C.COLONNE_P_HASARD_70)), nombre(ligne.get(C.COLONNE_TIRAGES_HASARD_70)),
                   nombre(ligne.get(C.COLONNE_PLACEMENTS_HASARD_70)))
    t2 = int(t2) if t2 is not None and t2 == int(t2) else t2
    c2 = {"p": p2, "tirages": t2, "placements_log10": pl2, "source": "tirages des 70 % (30 % non joués)"}
    try:
        # A-1509 : la marge ×2 du Praticien (A-1504), la seule formule du juge
        c2["tirages_exiges"] = C2.compter_les_tirages_avec_marge(barre) if barre is not None else None
    except ValueError as e:
        c2["tirages_exiges"] = refus("compter_les_tirages_avec_marge", e)
    c2["plafond"], r_pf = C2.plafond_des_tirages(table)
    if c2["plafond"] is None:
        refus("plafond_des_tirages", r_pf)
    e_pl = C2.juger_les_placements(pl2, barre) if barre is not None else None
    c2["placements"] = e_pl
    etat, r2 = C2.juger_la_barre(p2, t2, barre)
    if isinstance(e_pl, (tuple, list)) and e_pl and e_pl[0] == "INCONNU":
        etat, r2 = e_pl[0], e_pl[1] if len(e_pl) > 1 else ""
    c2.update(verdict=etat, inconnu=etat == "INCONNU", raison=r2,
              assez_de_tirages=(isinstance(t2, int) and barre is not None and 1.0 / t2 < barre))
    p["controle_2"] = c2
    # SHARPE EXIGÉ À N GROUPES
    try:
        n, t = len(groupes), len(cal)
        sr0 = SD.sharpe_attendu_du_meilleur_hasard(n, SD.variance_des_sharpe_du_hasard(t) if n >= 2 else None)
        ans = (datetime.date.fromisoformat(cal[-1]) - datetime.date.fromisoformat(cal[0])).days / 365.25
        q = t / ans if ans > 0 else None
        p["sharpe_exige"] = {"N": n, "T": t, "par_seance": sr0, "seances_par_an_mesurees": q,
                             "annualise": sr0 * q ** 0.5 if q else None}
    except (ValueError, ArithmeticError, TypeError) as e:
        p["sharpe_exige"] = refus("sharpe_attendu_du_meilleur_hasard", "%s: %s" % (type(e).__name__, e))
    return p


def controle_1(envoyees, groupes, plates_par_version):
    """Dit, AVANT tout jeu des séances d'examen, si le contrôle 1 rendra INCONNU à coup sûr ; rend un dictionnaire.

    ① RÔLE — A-1380 ④ à la taille réelle : le contrôle 1 (Sharpe dégonflé par groupes) rend-il INCONNU ?
    ② CONTEXTE D'APPEL — `mesures_du_juge`. ③ ENTRÉE — les versions envoyées, les groupes (sur les versions jouées),
    {version : vrai si sa série d'apprentissage est plate}. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur :
    {N, groupes_avec_une_envoyee, verdict, raison}. [rend: 1] ⑥ TRAITEMENT — la règle de
    `MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes` (lue, pas recopiée en calcul) : N = 1 → jamais INCONNU pour
    cette raison ; depuis A-1385 (V = 1/(T − 1), indépendante des groupes), N ≥ 2 ne rend plus INCONNU non plus :
    « PAS INCONNU PAR LES GROUPES » dans tous les cas (défaut B1 relevé le 16-12-2026 : l'ancienne règle rendait
    « INCONNU CERTAIN » quand moins de deux groupes contenaient une version envoyée). ⑦ UNITÉ — groupes. ⑧ POURQUOI — A-1380 ④ (décision de Jean-Luc du 10-12-2026 à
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
    # B1 (expert neuf « surapprentissage », 16-12-2026) : depuis A-1385 (Jean-Luc, 10-12-2026 à 20h32), V vaut
    # 1/(T − 1) et ne dépend d'AUCUN groupe (`MODULE_SHARPE_DEGONFLE.variance_des_sharpe_du_hasard`) : le cas
    # « moins de deux groupes avec une version envoyée » ne rend plus le contrôle 1 INCONNU. L'ancienne règle
    # (« INCONNU CERTAIN ») rendait ici une case fausse.
    if len(groupes) <= 1:
        verdict, raison = "PAS INCONNU PAR LES GROUPES", "N = %d : le calcul se passe de V" % len(groupes)
    else:
        verdict, raison = "PAS INCONNU PAR LES GROUPES", ("N = %d groupes, %d avec une version envoyée ; V = 1/(T − 1) "
                                                          "(A-1385) ne dépend d'aucun groupe" % (len(groupes), len(touches)))
    return {"N": len(groupes), "groupes_avec_une_envoyee": len(touches), "verdict": verdict, "raison": raison,
            "envoyees_a_serie_plate": sum(1 for v in envoyees if plates_par_version.get(v))}


def garde_des_lectures_des_mesures(entrees, copie, frontiere, fin):
    """La garde des lectures telle que l'appellent LES MESURES ; rend (état, lignes).

    ① RÔLE — Un seul appel de la garde pour `mesurer` et `mesurer_une_tranche` (A-1486). ② CONTEXTE D'APPEL —
    `mesurer`, `mesurer_une_tranche`, l'épreuve M1 de `epreuves`. ③ ENTRÉE — comme `garde_des_lectures`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : l'état et les lignes. [rend: 2] ⑥ TRAITEMENT —
    `garde_des_lectures(…, exige=EXIGE_PAR_LES_MESURES)`. ⑦ UNITÉ — —. ⑧ POURQUOI — passe 3 des experts du
    16-12-2026 (surapprentissage, confirmé par le praticien) : `mesurer` appelait la garde SANS `exige=`, donc exigeait
    JOUER_LES_VERSIONS.py, qui ne tourne pas en mode tranche au centre → « GARDE DES LECTURES : IMPOSSIBLE », code 2
    (passage public 49881915644) ; `mesurer_une_tranche` passait déjà ce programme-ci. Deux appels écrits deux fois
    divergent (R-708) : ils passent par ici. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de `garde_des_lectures` (lit).
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    return garde_des_lectures(entrees, copie, frontiere, fin, exige=EXIGE_PAR_LES_MESURES)


def processus_notes(entrees):
    """Rend les lignes qui nomment les processus notés par le crochet (ligne DEBUT), avec leur argv.

    ① RÔLE — AFFICHAGE (A-1486, passe 3 de l'économètre, 16-12-2026, (5)) : dire QUELS processus la garde a vus.
    ② CONTEXTE D'APPEL — `mesurer`, `mesurer_une_tranche`. ③ ENTRÉE — les entrées du journal. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de textes. [rend: 1] ⑥ TRAITEMENT — une ligne par DEBUT : pid et
    argv (chaque chemin réduit à son nom de fichier ; 300 caractères au plus). ⑦ UNITÉ — —. ⑧ POURQUOI — le passage
    49881915644 disait « 8 processus notés » sans les nommer : savoir si JOUER --assembler a laissé une ligne DEBUT.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return ["  processus noté pid %s : %s" % (e.get("pid"), " ".join(os.path.basename(str(x)) if os.sep in str(x)
                                                                    else str(x) for x in (e.get("argv") or []))[:300])
            for e in entrees if e.get("e") == "DEBUT"]


def lignes_utiles_de_la_chaine(copie, mesurees):
    """Rend les lignes de la chaîne que la mesure du centre doit montrer : le bilan du tri et le calibrage du juge.

    ① RÔLE — AFFICHAGE (A-1486, passe 3 de l'économètre, 16-12-2026, (3) et (4)). ② CONTEXTE D'APPEL — `mesurer`.
    ③ ENTRÉE — la copie, les sorties des tranches reçues. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de
    textes. [rend: 1] ⑥ TRAITEMENT — ① la sortie entière de TRIER_LES_VARIANTES (e3/sortie.txt, écrite par
    l'enchaîneur) : critère, conditions de loi, ÉCARTÉES PAR BARRE (la première barre qui écarte, compte par barre) ;
    ② les lignes « CALIBRAGE PAR LE JUGE SEUL » des sorties des tranches (le calibrage se fait dans les tranches, pas
    dans JOUER --assembler) et de e2/sortie_assembler.txt, comptées par texte, la première de chaque texte affichée ;
    aucune → dit. ⑦ UNITÉ — —. ⑧ POURQUOI — savoir si « 0 envoyée » vient d'un vrai rejet ou d'une barre non chiffrée,
    et si l'instrument était calibré. ⑨ CE QUI CLOCHE — lecture du code au 16-12-2026, NON MESURÉE : le tri ne lit de la
    table de R-505 que « hasard_filtre_large_70 » et « tirages_du_hasard_maximum », deux nombres ; les cases non
    chiffrées n'y entrent pas. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
    ch = os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI))
    rendu = []
    tri = os.path.join(ch, "e3", "sortie.txt")
    rendu.append("SORTIE DU TRI (%s) :" % ("e3/sortie.txt" if os.path.isfile(tri) else "e3/sortie.txt ABSENTE"))
    if os.path.isfile(tri):
        rendu += ["  " + l.rstrip() for l in open(tri, encoding="utf-8", errors="replace") if l.strip()][:40]
    vues = {}
    for f in list(mesurees) + [os.path.join(ch, "e2", "sortie_assembler.txt")]:
        if os.path.isfile(f):
            for l in open(f, encoding="utf-8", errors="replace"):
                if "CALIBRAGE PAR LE JUGE" in l or "instrument est calibre" in l:
                    vues.setdefault(l.strip(), []).append(os.path.basename(f))
    if not vues:
        rendu.append("CALIBRAGE DU JUGE : aucune ligne de calibrage dans les %d sorties lues" % (len(mesurees) + 1))
    for l, fs in sorted(vues.items()):
        rendu.append("CALIBRAGE DU JUGE : « %s » — %d sortie(s), dont %s" % (l[:200], len(fs), fs[0]))
    return rendu


def mesurer_une_tranche(copie, k):
    """Les mesures du juge sur UNE tranche jouée, sous la garde ; rend le code.

    ① RÔLE — USAGE « mesurer-une-tranche » : éprouver l'outillage des mesures à petite taille. ② CONTEXTE D'APPEL —
    `main`. ③ ENTRÉE — la copie où la tranche k a été jouée, k. ④ CONDITIONS D'ENTRÉE — REPETITION_A_BLANC.json et
    e2/tranche_<k>.csv dans la copie. ⑤ SORTIE — UNE valeur : 0, 1 (garde rouge), 2 (impossible). [rend: 1]
    ⑥ TRAITEMENT — ce programme en mode interne « mesures-tranche » par `lancer_garde` ; les deux gardes, la garde des
    lectures exigeant la ligne DEBUT de ce programme-ci (`garde_des_lectures_des_mesures`, A-1486 ; les mesures ne
    lancent pas JOUER) ; les argv des processus notés (`processus_notes`). ⑦ UNITÉ — —. ⑧ POURQUOI —
    la machine locale n'a que 2 processeurs (consigne du 10-12-2026) : la taille réelle se mesure sur GitHub.
    ⑨ CE QUI CLOCHE — les envoyées sont TOUTES les versions de la tranche (aucun tri). ⑩ EFFET — écrit un journal
    temporaire. ⑪ TERMINAISON — bornée. [sort: non]"""
    copie = os.path.abspath(copie)
    r = json.load(open(os.path.join(copie, MARQUE_DE_LA_PREPARATION), encoding="utf-8"))
    journal = os.path.join(tempfile.mkdtemp(prefix="garde_rab_m_"), "journal.jsonl")
    code, dit = lancer_garde(copie, journal, [os.path.abspath(__file__), "mesures-tranche", copie, str(k),
                                              r["pseudo_frontiere"], r["frontiere"]], DELAIS["tranche"])
    print(dit, flush=True)   # A-1510 : en entier
    notes = lire_le_journal(journal)
    e1, l1 = garde_des_lectures_des_mesures(notes, copie, r["frontiere"], r["fin_examen"])
    e2, l2 = garde_des_produits(os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI)), r["frontiere"], r["fin_examen"],
                                r["pseudo_frontiere"])
    for nom, e, l in (("LECTURES", e1, l1), ("PRODUITS", e2, l2)):
        print("GARDE DES %s : %s — %s" % (nom, e, " · ".join(l[:1])))
        for x in l[1:]:
            print("  " + x)
    print(avertissement_a_1399(e1, l1))
    print("\n".join(processus_notes(notes)))
    if "ROUGE" in (e1, e2):
        return 1
    return 0 if code == 0 and e1 == e2 == "VERT" else 2


def sorties_dans_la_copie(copie, sorties):
    """Pose chaque sortie de tranche DANS la copie (sous son nom de fichier) et rend les chemins dans la copie.

    ① RÔLE — Que DECOUPER « rassembler », lancé sous la garde, lise les sorties des tranches dans la copie, jamais
    hors d'elle. ② CONTEXTE D'APPEL — `mesurer`, avant les étapes gardées ; l'épreuve M3 de `epreuves`. ③ ENTRÉE — la
    copie (chemin absolu), les sorties telles que reçues sur la ligne de commande (relatives au dossier de lancement ou
    absolues). Exemple réel : « RepABT0.txt » … « RepABT46.txt » (RESULTAT.json du passage 49920226543).
    ④ CONDITIONS D'ENTRÉE — chaque sortie existe ; deux sorties n'ont pas le même nom de fichier.
    ⑤ SORTIE — UNE valeur : la liste des chemins absolus dans la copie, dans l'ordre reçu. [rend: 1]
    ⑥ TRAITEMENT — pour chaque sortie : cible = <copie>/<nom du fichier> ; absente → copiée ; présente (la copie de la
    racine l'a déjà, cas de la branche de mesure qui les pose à la racine) → ses octets doivent être ceux de la sortie,
    sinon Impossible ; deux noms égaux → Impossible. ⑦ UNITÉ — octets. ⑧ POURQUOI — A-1507 ① (décision par délégation de Jean-Luc du 16-12-2026 à 07h22 : « Tu as délégation pour terminer tout les traitements selon les avis de l'expert… Il faut terminer tres vite maintenant », rappelée le 17-12-2026 à 07h22 : « Tu avais délégation pour faire ce que préconise l'expert, pourquoi tu as bloqué ? ») : la
    mesure du passage 49920226543 passait les chemins de la RACINE (os.path.abspath), et la garde des lectures
    rougissait 47 fois « donnée lue HORS de la copie » : faux positif de l'outillage, pas une fuite (les sorties ne
    portent aucune entrée datée des années d'examen : `dates_lues` rend None sur les 47, mesuré le 17-12-2026).
    ⑨ CE QUI CLOCHE — la garde juge ensuite ces fichiers par leur contenu, comme tout fichier lu dans la copie : une
    sortie qui porterait une entrée datée des années d'examen rougirait, et ce serait juste. ⑩ EFFET — écrit dans la
    copie. ⑪ TERMINAISON — rend la main, ou lève Impossible / OSError. [sort: non]"""
    rendu, vus = [], set()
    for s in sorties:
        nom = os.path.basename(s)
        if nom in vus:
            raise Impossible("deux sorties de tranche portent le même nom : %s" % nom)
        vus.add(nom)
        cible = os.path.join(copie, nom)
        octets = open(s, "rb").read()
        if not os.path.exists(cible):
            with open(cible, "wb") as fh:
                fh.write(octets)
        elif open(cible, "rb").read() != octets:
            raise Impossible("%s existe déjà dans la copie avec d'autres octets que la sortie reçue %s" % (nom, s))
        rendu.append(cible)
    return rendu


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
    la chaîne). A-1486 (passe 3 des experts du 16-12-2026) : la garde des lectures exige CE programme-ci
    (`garde_des_lectures_des_mesures`, la même que `mesurer_une_tranche`) ; avant, elle exigeait JOUER_LES_VERSIONS.py
    et rendait IMPOSSIBLE (passage 49881915644) ; AFFICHAGES ajoutés, aucun calcul changé : la sortie du tri (compte
    par barre), les lignes du calibrage (`lignes_utiles_de_la_chaine`), les argv des processus notés
    (`processus_notes`). A-1507 (décision par délégation de Jean-Luc du 16-12-2026 à 07h22 : « Tu as délégation pour terminer tout les traitements selon les avis de l'expert… Il faut terminer tres vite maintenant », rappelée le 17-12-2026 à 07h22 : « Tu avais délégation pour faire ce que préconise l'expert, pourquoi tu as bloqué ? ») : les sorties des tranches lues DANS la copie
    (`sorties_dans_la_copie`) ; la pseudo-frontière et la frontière passées en arguments au mode « mesures ».
    A-1510 (même délégation) : la sortie du mode « mesures » imprimée en entier. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit sous un dossier temporaire, effacé.
    ⑪ TERMINAISON — bornée. [sort: non]"""
    base = tempfile.mkdtemp(prefix="rab_mesure_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    try:
        copie = os.path.join(base, "copie")
        shutil.copytree(racine, copie, ignore=shutil.ignore_patterns(".git", "etudes", "__pycache__"))
        r = preparer_le_monde(copie)
        # A-1507 ① : les sorties des tranches sont lues DANS la copie (la garde rougissait « donnée lue HORS de la
        # copie » sur chacune, passage 49920226543)
        dedans = sorties_dans_la_copie(copie, sorties)
        journal = os.path.join(base, "journal.jsonl")
        etapes = [[ENCH, copie, SID, ESSAI, "preparer"], [ENCH, copie, SID, ESSAI, "decliner"],
                  [DECOUPER, "rassembler", copie, SID, ESSAI, str(n)] + dedans,
                  [ENCH, copie, SID, ESSAI, "assembler"], [ENCH, copie, SID, ESSAI, "trier"]]
        for a in etapes:
            code, dit = lancer_garde(copie, journal, a, DELAIS["court"])
            print("%s → code %d · %s" % (" ".join(os.path.basename(x) for x in a[:5]), code,
                                         (dit.strip().splitlines() or [""])[-1][:300]), flush=True)
            if code:
                print(dit)   # A-1510 : en entier
                return 2
        tri = os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI), "e3", "TRI_%s_%s.csv" % (SID, ESSAI))
        envoyees = [l["id_version"] for l in csv.DictReader(open(tri, encoding="utf-8"))]
        print("\n".join(lignes_utiles_de_la_chaine(copie, dedans)), flush=True)
        # A-1507 ② : la pseudo-frontière et la frontière passent en ARGUMENTS ; le mode « mesures » ne relit plus le
        # repère REPETITION_A_BLANC.json sous la garde (il porte la frontière et la fin d'examen : lu, il rougissait)
        code, dit = lancer_garde(copie, journal, [os.path.abspath(__file__), "mesures", copie, json.dumps(envoyees),
                                                  r["pseudo_frontiere"], r["frontiere"]], DELAIS["tranche"])
        # A-1510 : la sortie du mode « mesures » imprimée EN ENTIER (la ligne MESURES n'est plus coupée)
        print(dit, flush=True)
        notes = lire_le_journal(journal)
        e1, l1 = garde_des_lectures_des_mesures(notes, copie, r["frontiere"], r["fin_examen"])
        e2, l2 = garde_des_produits(os.path.join(copie, "CHAINE_%s_%s" % (SID, ESSAI)), r["frontiere"],
                                    r["fin_examen"], r["pseudo_frontiere"])
        for nom, e, l in (("LECTURES", e1, l1), ("PRODUITS", e2, l2)):
            print("GARDE DES %s : %s — %s" % (nom, e, " · ".join(l[:1])))
            for x in l[1:]:
                print("  " + x)
        print(avertissement_a_1399(e1, l1))
        print("\n".join(processus_notes(notes)))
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
    tout tient et tout sabotage mord · 1 sinon · 2 impossible. [rend: 1] ⑥ TRAITEMENT — X1 à X4 (A-1518, la ligne
    POSSIBLE / EXCLU D'AVANCE : la vraie pseudo-envoyée de 50092219395, cinq témoins par les données, `mesurables_au_tri`,
    trois sabotages du code), avant la copie ; une copie préparée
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
    .parquet et .txt hors de la copie → ROUGE, S19c binaire dans la copie → ROUGE. A-1414 (11-12-2026) : S20 les
    intervalles (vraies lignes de PASSAGES_DANS_LE_CAC40.csv : antérieure, à cheval, postérieure) intacts en CSV et en
    JSON, S20s sabotage : colonnes de bornes renommées → deux lignes partent, S20b entrée JSON du 2024-06-10 retirée,
    S20c ligne antérieure des dividendes gardée, S20d un intervalle qui porte aussi une date ponctuelle de la frontière
    part, S20e une entrée antérieure qui porte une date des années d'examen part · S21 garde VERTE sur le vrai fichier des passages, intervalles déclarés, S21s ROUGE avec une date ponctuelle
    · S23 (PA2-1, Jean-Luc, 13-12-2026, 01h18) table de composition lue nommée et VERTE, S23r tableau de résultats à
    intervalles lu (vraies lignes d'IND-001) ROUGE, S23s règle de nature retirée → VERT (S23r mord)
    · S22 l'avertissement A-1399 suit l'état de la garde · P6 le manque figé refait a la même empreinte sans
    « horodatage », P6s une séance retirée la change. A-1472 (décision de Jean-Luc du 13-12-2026 à 13h22, l'étalonnage
    réservé au seul calibrage) : E1 le dossier d'étalonnage porte les fichiers du contrat à l'octet, une vraie ligne 2024
    de VALEURS_TTF.csv y est et n'est plus dans la copie · E2 (a) le VRAI `calibrer_par_le_juge` passe dans le monde
    arrêté, aucune lecture de l'étalon rouge, l'étalon NOMMÉ (les autres rouges de la garde affichés) · E3 (b) l'étalon lu par un autre processus → ROUGE, E3s (c) restriction
    retirée → VERT (E3 mord) · E4 (d) étalon tronqué → le calibrage échoue (E2 mord). A-1473 (décisions de Jean-Luc
    du 13-12-2026 à 13h52 et 13h56) : S25a le vrai barème tronqué perd la taxe 2025 et garde celle de 2017-2025, garde
    VERTE, entrée nommée « relevé à une source, connu avant la frontière » · S25c un tarif relevé qui commence en 2019
    est retiré, et lu sans troncature → ROUGE · S25e sabotage : règle (1) neutralisée → ROUGE sur la taxe 2025 (S25a
    mord) · S25b les vraies lignes de résultats d'IND-001 → ROUGE · S25d sabotage : source non exigée → VERT (S25b mord).
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 : un jeu d'épreuves se sabote contre sa propre correction. ⑨ CE QUI
    CLOCHE — le lecteur gardé de G1 et S1-S5 est un petit programme qui porte le NOM de LECTEUR_EXIGE (sinon la garde
    rend IMPOSSIBLE) ; JOUER lui-même est gardé dans « tranche ». ⑩ EFFET — dossier temporaire effacé.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    base = tempfile.mkdtemp(prefix="rab_epreuves_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    echecs, lignes_p2 = [], None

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
        # X (A-1518, condition 6 du praticien, passe 5 du 17-12-2026) : la ligne POSSIBLE / EXCLU D'AVANCE. X1 la
        # pseudo-envoyée RÉELLE de la mesure 50092219395 (k 1, tirages exigés 39, Sharpe exigé 0,595 / an, recopiés de
        # /tmp/mesure3/SORTIE.txt) et le compte du tri de cette mesure (2 470 mesurables sur 3 150) → POSSIBLE ;
        # X2 témoins par les données : Sharpe 1,6 → EXCLU · tirages exigés 38 → EXCLU · 0 mesurable → EXCLU · compte du
        # tri absent → INCONNU, jamais POSSIBLE ; X3 `mesurables_au_tri` sur deux lignes fabriquées (l'une p70 vide) → 1 ;
        # X4 SABOTAGES DU CODE (copie de ce fichier, une comparaison inversée, chargée à part) : chacun doit changer X1.
        vraie = {"k": None, "pseudo_envoyee": {"k": 1, "controle_2": {"tirages_exiges": 39},
                                               "sharpe_exige": {"annualise": 0.5954514555290888}},
                 "tri_possible": {"N": 3150, "mesurables_aux_deux": 2470, "tirages_p70": 126000,
                                  "p70_min_atteignable": 1.0 / 126001, "barre_1_sur_N": 1.0 / 3150, "raison": ""}}
        attendre("X1 pseudo-envoyée réelle de 50092219395 → POSSIBLE", ligne_possible_ou_exclu(vraie)[0], POSSIBLE)
        import copy as _copy

        def variante(chemin, valeur):
            """①une variante ②X2 ③chemin de clés, valeur ④— ⑤dictionnaire ⑥copie profonde ⑦— ⑧— ⑨— ⑩— ⑪rend.
            [rend: 1] [sort: non]"""
            v = _copy.deepcopy(vraie)
            d = v
            for c in chemin[:-1]:
                d = d[c]
            if valeur is KeyError:
                del d[chemin[-1]]
            else:
                d[chemin[-1]] = valeur
            return v
        for nom, ch, val, att in (("X2a Sharpe exigé 1,6 / an", ("pseudo_envoyee", "sharpe_exige", "annualise"), 1.6, EXCLU),
                                  ("X2b tirages exigés 38", ("pseudo_envoyee", "controle_2", "tirages_exiges"), 38, EXCLU),
                                  ("X2c 0 version mesurable au tri", ("tri_possible", "mesurables_aux_deux"), 0, EXCLU),
                                  ("X2d p70 atteignable = 1/N", ("tri_possible", "p70_min_atteignable"), 1.0 / 3150, EXCLU),
                                  ("X2e compte du tri absent", ("tri_possible",), KeyError, INCONNU_PE)):
            attendre(nom, ligne_possible_ou_exclu(variante(ch, val))[0], att)
        T_x, CT_x = programmes_de(racine, "TRIER_LES_VARIANTES", "CONTRATS_DES_FICHIERS")
        l_x = {c: "" for c in CT_x.RESULTATS_DES_VERSIONS}
        l_x.update({"horizon": "10", "operations_70": "40", "gain_net_euros_70": "500.00", CT_x.COLONNE_P70: "0.5",
                    CT_x.COLONNE_P_HASARD_70: "0.1", CT_x.COLONNE_TIRAGES_HASARD_70: "199"})
        d_x = mesurables_au_tri(racine, [l_x, dict(l_x, **{CT_x.COLONNE_P70: ""})], 0.5)
        attendre("X3 deux lignes, l'une à p70 vide → 1 mesurable, M 1 999", (d_x["mesurables_aux_deux"], d_x["tirages_p70"]),
                 (1, 1999))
        import importlib.util as _iux
        src_x = open(os.path.abspath(__file__), encoding="utf-8").read()
        for nom, avant, apres in (
                ("X4a point 6 inversé", "p6, p7 = te + 1 >= exige,", "p6, p7 = te + 1 < exige,"),
                ("X4b point 7 inversé", "sa <= SHARPE_EXIGE_MAXIMUM_PAR_AN\n", "sa > SHARPE_EXIGE_MAXIMUM_PAR_AN\n"),
                ("X4c tri sans le compte des mesurables", "(nombre(n_m) and n_m >= 1 and ok_p)", "(nombre(n_m) and n_m < 1 and ok_p)")):
            # le texte vit DANS `ligne_possible_ou_exclu` (avant `epreuves`, qui le recopie dans ce tuple) : la première
            # occurrence est la sienne, et elle doit précéder `def epreuves(`
            i_x = src_x.find(avant)
            if not 0 <= i_x < src_x.find("\ndef epreuves("):
                attendre(nom + " (sabotage posé dans la fonction)", i_x >= 0, True)
                continue
            f_x = os.path.join(base, "sabotage_x.py")
            open(f_x, "w", encoding="utf-8").write(src_x.replace(avant, apres, 1))
            sp = _iux.spec_from_file_location("sabotage_x", f_x)
            mx = _iux.module_from_spec(sp)
            sp.loader.exec_module(mx)
            attendre(nom + " → X1 change", mx.ligne_possible_ou_exclu(vraie)[0] != POSSIBLE, True)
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
        # M1, M2 (A-1486, passe 3 des experts du 16-12-2026) : la garde des MESURES exige CE programme-ci. M1 : un
        # journal dont le seul processus noté est ce programme en mode « mesures » (le cas réel du centre, passage
        # 49881915644 : JOUER n'y tourne pas en mode tranche) → pas IMPOSSIBLE. M1s (sabotage) : le même code SANS
        # « exige= » (copie de ce fichier sous le même nom, l'argument retiré) → IMPOSSIBLE. M2 : `mesurer` et
        # `mesurer_une_tranche` appellent la garde par `garde_des_lectures_des_mesures`, jamais directement ; M2s : la
        # copie où `mesurer` appelle de nouveau `garde_des_lectures` en direct → M2 le voit.
        import ast as _ast
        import importlib.util as _iu2
        notes_m = [{"e": "DEBUT", "pid": 1, "argv": [sys.executable, os.path.abspath(__file__), "mesures", copie, "[]"]}]

        def garde_m(module):
            """M1. ① RÔLE — l'état de la garde des mesures d'un module. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — un
            module. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : l'état. [rend: 1] ⑥ TRAITEMENT — sur `notes_m`.
            ⑦ UNITÉ — —. ⑧ POURQUOI — A-1486. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main.
            [sort: non]"""
            return module.garde_des_lectures_des_mesures(notes_m, copie, f, fin)[0]

        def appels_directs(source):
            """M2. ① RÔLE — les fonctions de mesure qui appellent `garde_des_lectures` en direct. ② CONTEXTE D'APPEL —
            `epreuves`. ③ ENTRÉE — un texte source. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la liste triée
            des fonctions fautives, plus celles qui n'appellent pas la garde partagée. [rend: 1] ⑥ TRAITEMENT — arbre
            syntaxique. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1486. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la
            main. [sort: non]"""
            fautes = []
            for n in _ast.parse(source).body:
                if isinstance(n, _ast.FunctionDef) and n.name in ("mesurer", "mesurer_une_tranche"):
                    noms = [c.func.id for c in _ast.walk(n) if isinstance(c, _ast.Call) and isinstance(c.func, _ast.Name)]
                    if "garde_des_lectures" in noms or "garde_des_lectures_des_mesures" not in noms:
                        fautes.append(n.name)
            return sorted(fautes)

        source_m = open(os.path.abspath(__file__), encoding="utf-8").read()
        attendre("M1 la garde des mesures exige ce programme-ci (seul processus noté : « mesures »)",
                 garde_m(sys.modules[__name__]), "VERT")
        sabot = source_m.replace(", exige=EXIGE_PAR_LES_MESURES)", ")")
        dos_s = tempfile.mkdtemp(dir=base)
        f_s = os.path.join(dos_s, os.path.basename(__file__))
        open(f_s, "w", encoding="utf-8").write(sabot)
        sp_s = _iu2.spec_from_file_location("_rab_sabot_m1", f_s)
        mod_s = _iu2.module_from_spec(sp_s)
        sp_s.loader.exec_module(mod_s)
        attendre("M1s sabotage : « exige= » retiré de la garde des mesures", (sabot != source_m, garde_m(mod_s)),
                 (True, "IMPOSSIBLE"))
        attendre("M2 `mesurer` et `mesurer_une_tranche` passent par la garde partagée", appels_directs(source_m), [])
        i_m = source_m.index("\ndef mesurer(racine")
        sabot2 = source_m[:i_m] + source_m[i_m:].replace("garde_des_lectures_des_mesures(notes,",
                                                         "garde_des_lectures(notes,", 1)
        attendre("M2s sabotage : `mesurer` rappelle la garde en direct", appels_directs(sabot2), ["mesurer"])
        # PE1, PE2, PE3 (A-1486, exigence (c)3 du statisticien, passe 3 du 16-12-2026) : 0 envoyée → une PSEUDO-ENVOYÉE
        # passe les fonctions du juge. PE1 : `mesures_du_juge` l'appelle sous « 0 envoyée » ; PE1s : la copie sans cet
        # appel → PE1 rougit. PE2 : sur un petit monde (4 versions, 2 groupes, 80 séances), ses champs sont présents et
        # chiffrés. PE3 : rien n'est écrit dans la copie (inventaire avant/après) ; PE3s : un fichier posé → vu.

        def appel_de_la_pseudo(source):
            """PE1. ① RÔLE — `mesures_du_juge` appelle-t-elle `juger_la_pseudo_envoyee` sous « not envoyees » ?
            ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — un texte source. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE
            valeur : booléen. [rend: 1] ⑥ TRAITEMENT — arbre syntaxique : un `if` dont le test contient « not
            envoyees » et le corps l'appel. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1486. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —.
            ⑪ TERMINAISON — rend la main. [sort: non]"""
            for n in _ast.parse(source).body:
                if isinstance(n, _ast.FunctionDef) and n.name == "mesures_du_juge":
                    for i in _ast.walk(n):
                        if isinstance(i, _ast.If) and "not envoyees" in _ast.unparse(i.test) and any(
                                isinstance(c, _ast.Call) and isinstance(c.func, _ast.Name)
                                and c.func.id == "juger_la_pseudo_envoyee" for b in i.body for c in _ast.walk(b)):
                            return True
            return False
        attendre("PE1 0 envoyée → `mesures_du_juge` fait juger une pseudo-envoyée", appel_de_la_pseudo(source_m), True)
        sabot3 = source_m.replace('        m["pseudo_envoyee"] = juger_la_pseudo_envoyee(', '        (', 1)
        attendre("PE1s sabotage : la pseudo-envoyée supprimée de `mesures_du_juge`",
                 (sabot3 != source_m, appel_de_la_pseudo(sabot3)), (True, False))

        def inventaire(dossier):
            """PE3. ① RÔLE — l'inventaire (chemin, taille, date de modification) d'un dossier. ② CONTEXTE D'APPEL —
            `epreuves`. ③ ENTRÉE — un dossier. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : dictionnaire.
            [rend: 1] ⑥ TRAITEMENT — os.walk. ⑦ UNITÉ — octets, nanosecondes. ⑧ POURQUOI — A-1486 : la pseudo-envoyée
            n'est écrite nulle part. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
            vu = {}
            for r_, _d, fs in os.walk(dossier):
                for x in fs:
                    st = os.stat(os.path.join(r_, x))
                    vu[os.path.join(r_, x)] = (st.st_size, st.st_mtime_ns)
            return vu
        ids_p = ["PSEUDO_EPREUVE_A1486_%d" % i for i in range(4)]
        cal_p = ["2013-%02d-%02d" % (1 + i // 20, 1 + i % 20) for i in range(80)]
        gains_p = {x: [float(((i * (3 + j)) % 11 - 4.5) * 90.0) for i in range(80)] for j, x in enumerate(ids_p)}
        ligne_p = {"id_version": ids_p[0], "p_hasard_70": "0.0004", "tirages_hasard_70": "20000",
                   "placements_log10_hasard_70": "6"}
        _jp = programmes_de(copie, "MODULE_JUGEMENT")[0]
        avant_p = inventaire(copie)
        table_p = _jp.table_de_la_loi_et_des_seuils_en_attente(copie)
        pe = juger_la_pseudo_envoyee(copie, ids_p, gains_p, [ids_p[:2], ids_p[2:]], cal_p, {ids_p[0]: ligne_p},
                                     table_p)
        print("    pseudo-envoyée du petit monde : " + json.dumps(pe, ensure_ascii=False, default=str)[:1500])
        c1p, c2p, sp = pe.get("controle_1") or {}, pe.get("controle_2") or {}, pe.get("sharpe_exige") or {}
        attendre("PE2 la pseudo-envoyée est jugée, ses champs présents et chiffrés",
                 (pe.get("marque"), pe.get("identifiant"), isinstance(pe.get("k"), int),
                  isinstance(pe.get("barre_0_05_sur_k"), float), c1p.get("verdict") in ("PASSE", "BLOQUE", "INCONNU"),
                  isinstance(c1p.get("inconnu"), bool), c1p.get("N_groupes"), c2p.get("tirages"),
                  c2p.get("verdict") in ("PASSE", "BLOQUE", "INCONNU"), isinstance(sp.get("annualise"), float),
                  pe.get("refus")),
                 (MARQUE_PSEUDO, ids_p[0], True, True, True, True, 2, 20000, True, True, []))
        attendre("PE3 la pseudo-envoyée n'est écrite nulle part dans la copie", inventaire(copie) == avant_p, True)
        open(os.path.join(copie, "PE3s_%s.txt" % ids_p[0]), "w").write(ids_p[0])
        attendre("PE3s sabotage : un fichier posé dans la copie → P3 le voit", inventaire(copie) == avant_p, False)
        os.remove(os.path.join(copie, "PE3s_%s.txt" % ids_p[0]))
        # ── LOT DE LA MESURE FINALE (A-1506 à A-1510, 17-12-2026 ; décision par délégation de Jean-Luc du 16-12-2026
        # à 07h22 : « Tu as délégation pour terminer tout les traitements selon les avis de l'expert… Il faut terminer
        # tres vite maintenant », rappelée le 17-12-2026 à 07h22 : « Tu avais délégation pour faire ce que préconise
        # l'expert, pourquoi tu as bloqué ? »). Chaque cas a son sabotage, qui doit le faire rougir.
        _C, _C2 = programmes_de(copie, "CONTRATS_DES_FICHIERS", "MODULE_CONTROLE_2_DU_HASARD")

        def module_sabote(nom, avant, apres):
            """Charge une copie SABOTÉE de ce programme. ① RÔLE — sabotages PE4s, PE5s, M4s. ② CONTEXTE D'APPEL —
            `epreuves`. ③ ENTRÉE — un nom de module, le texte à remplacer, son remplaçant. ④ CONDITIONS D'ENTRÉE — le
            texte est présent une fois (écrit en deux morceaux dans les épreuves : seul le code le porte en entier).
            ⑤ SORTIE — DEUX valeurs : le module, le chemin du fichier saboté. [rend: 2]
            ⑥ TRAITEMENT — remplace, écrit sous `base`, importe. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — —.
            ⑩ EFFET — écrit sous `base`. ⑪ TERMINAISON — rend la main, ou lève Impossible. [sort: non]"""
            if source_m.count(avant) != 1:
                raise Impossible("sabotage %s : le texte visé est présent %d fois" % (nom, source_m.count(avant)))
            d_ = tempfile.mkdtemp(dir=base)
            os.symlink(os.path.join(ICI, "outils"), os.path.join(d_, "outils"))   # le crochet et les outils voisins
            f_ = os.path.join(d_, os.path.basename(__file__))
            open(f_, "w", encoding="utf-8").write(source_m.replace(avant, apres, 1))
            sp_ = _iu2.spec_from_file_location(nom, f_)
            mod_ = _iu2.module_from_spec(sp_)
            sp_.loader.exec_module(mod_)
            return mod_, f_
        # PE4 (A-1509) : les tirages exigés de la pseudo-envoyée sont ceux de la marge ×2 du Praticien (A-1504) ;
        # l'épreuve discrimine (à la barre 0,05, la marge et l'ancien compte diffèrent). PE4s : l'ancien appel remis.
        b_p = pe.get("barre_0_05_sur_k")
        exige_p = (pe.get("controle_2") or {}).get("tirages_exiges")
        attendre("PE4 tirages exigés = `compter_les_tirages_avec_marge` (A-1504), différent de l'ancien compte",
                 (exige_p == _C2.compter_les_tirages_avec_marge(b_p), exige_p != _C2.nombre_de_tirages(b_p)),
                 (True, True), "barre %s : marge %s, sans marge %s" % (b_p, _C2.compter_les_tirages_avec_marge(b_p),
                                                                        _C2.nombre_de_tirages(b_p)))
        mod_pe4, _ = module_sabote("_rab_sabot_pe4", "C2.compter_les_tirages_avec_marge" + "(barre) if barre",
                                   "C2.nombre_de_tirages(barre) if barre")
        pe_s = mod_pe4.juger_la_pseudo_envoyee(copie, ids_p, gains_p, [ids_p[:2], ids_p[2:]], cal_p,
                                               {ids_p[0]: ligne_p}, table_p)
        attendre("PE4s sabotage : l'ancien `nombre_de_tirages` remis → PE4 rougit",
                 (pe_s.get("controle_2") or {}).get("tirages_exiges") == _C2.compter_les_tirages_avec_marge(b_p), False)
        # PE5 (A-1508) : VRAIES lignes du résultat d'une tranche (RepABT0.txt et RepABT5.txt du passage 49114178805,
        # colonnes du contrôle 2 recopiées telles quelles) : 0001 et 0002 sans mesure (cas A-1128), 0398 chiffrée mais
        # 10^1,2788 ≈ 19 placements < 20 = 1 ÷ 0,05, 0003 mesurable → la pseudo-envoyée est 0003, au rang 4 de l'ordre
        # donné, 2 candidates. PE5s : le critère de mesurabilité retiré → la première version (0001) est reprise.
        vraies = [("RAB-IND-001-RETEST-E01-0001", "", "", ""), ("RAB-IND-001-RETEST-E01-0002", "", "", ""),
                  ("RAB-IND-001-RETEST-E01-0398", "0.895", "199", "1.2787536009528289"),
                  ("RAB-IND-001-RETEST-E01-0003", "0.955", "199", "2.5575072019056577")]
        lignes_v = {v_: {"id_version": v_, _C.COLONNE_P_HASARD_70: a_, _C.COLONNE_TIRAGES_HASARD_70: b_,
                         _C.COLONNE_PLACEMENTS_HASARD_70: c_} for v_, a_, b_, c_ in vraies}
        ordre_v = [x[0] for x in vraies]
        ch5 = choisir_la_pseudo_envoyee(ordre_v, lignes_v, lambda x: (1, 0.05), _C, _C2)
        print("    choix de la pseudo-envoyée (vraies lignes) : " + json.dumps(ch5, ensure_ascii=False))
        attendre("PE5 la pseudo-envoyée est la première au contrôle 2 mesurable (vraies lignes)",
                 (ch5["version"], ch5["rang"], ch5["candidates"], ch5["mesurable"], "A-1508" in ch5["raison"]),
                 ("RAB-IND-001-RETEST-E01-0003", 4, 2, True, True))
        ch5b = choisir_la_pseudo_envoyee(ordre_v[:3], lignes_v, lambda x: (1, 0.05), _C, _C2)
        attendre("PE5b aucune mesurable → la première de l'ordre, « mesurable » faux, la raison dite",
                 (ch5b["version"], ch5b["mesurable"], ch5b["raison"].startswith("AUCUNE")),
                 ("RAB-IND-001-RETEST-E01-0001", False, True))
        mod_pe5, _ = module_sabote("_rab_sabot_pe5", "        ok, r = controle_2_mesurable" + "(lignes[v], barre, C, C2)",
                                   "        ok, r = True, ''")
        ch5s = mod_pe5.choisir_la_pseudo_envoyee(ordre_v, lignes_v, lambda x: (1, 0.05), _C, _C2)
        attendre("PE5s sabotage : critère de mesurabilité retiré → une version non mesurable est prise (PE5 mord)",
                 ch5s["version"] != "RAB-IND-001-RETEST-E01-0003", True, ch5s["version"])
        # M3 (A-1507 ①) : les sorties des tranches sont posées et lues DANS la copie. Une VRAIE sortie (RepABT0.txt à
        # la racine ou sous tests/ si la branche de mesure l'y a posée ; sinon la vraie sortie de JOUER
        # d'IND-001-RETEST sous etudes/, 48 lignes) : chemins dans la copie, octets égaux, garde VERTE sur leur
        # lecture ; M3s : les chemins de la racine (l'ancien appel) → « donnée lue HORS de la copie », ROUGE.
        vraies_s = [x for x in (os.path.join(racine, "RepABT0.txt"), os.path.join(racine, "tests", "RepABT0.txt"),
                                os.path.join(racine, "etudes", "IND-001-RETEST", "moulinette_a_blanc_2024-2026",
                                             "SORTIE_DE_JOUER_LES_VERSIONS.txt")) if os.path.isfile(x)][:1]
        if not vraies_s:
            raise Impossible("M3 : aucune vraie sortie de tranche ni de JOUER à la racine")
        dedans_m3 = sorties_dans_la_copie(copie, vraies_s)
        notes_m3 = notes_m + [{"e": "OUVRE", "pid": 1, "p": x, "m": "r"} for x in dedans_m3]
        e_m3, l_m3 = garde_des_lectures_des_mesures(notes_m3, copie, f, fin)
        attendre("M3 sorties des tranches DANS la copie : chemins, octets, garde",
                 (all(x.startswith(copie + os.sep) for x in dedans_m3),
                  open(dedans_m3[0], "rb").read() == open(vraies_s[0], "rb").read(), e_m3), (True, True, "VERT"),
                 os.path.relpath(vraies_s[0], racine))
        notes_m3s = notes_m + [{"e": "OUVRE", "pid": 1, "p": os.path.abspath(x), "m": "r"} for x in vraies_s]
        e_m3s, l_m3s = garde_des_lectures_des_mesures(notes_m3s, copie, f, fin)
        attendre("M3s sabotage : les chemins de la racine (l'ancien appel) → ROUGE « HORS de la copie »",
                 (e_m3s, any("HORS de la copie" in x for x in l_m3s)), ("ROUGE", True))
        attendre("M3b `mesurer` passe les chemins de `sorties_dans_la_copie` au rassemblement",
                 ("dedans = sorties_dans_la_copie" + "(copie, sorties)" in source_m[source_m.index("\ndef mesurer(racine"):],
                  "[os.path.abspath(s) " + "for s in sorties]" in source_m), (True, False))
        for x in dedans_m3:
            os.remove(x)
        # M4 (A-1507 ②) : le mode « mesures », lancé SOUS LA GARDE avec ses deux dates en arguments, n'ouvre pas le
        # repère REPETITION_A_BLANC.json (posé ici avec les champs réels du passage 49920226543 : frontière
        # 2018-10-15, fin d'examen 2023-12-29) ; M4s : le même mode qui relit le repère → la garde le nomme, ROUGE.
        rep_m4 = os.path.join(copie, MARQUE_DE_LA_PREPARATION)
        json.dump({"frontiere": f, "fin_examen": fin, "pseudo_frontiere": "2012-11-02"}, open(rep_m4, "w"))

        def repere_lu(programme):
            """M4. ① RÔLE — lance le mode « mesures » d'un programme sous la garde ; dit si le repère a été ouvert et
            si la garde le nomme. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — le chemin du programme. ④ CONDITIONS
            D'ENTRÉE — le repère est posé dans la copie. ⑤ SORTIE — DEUX valeurs : ouvert (booléen), nommé rouge
            (booléen). [rend: 2] ⑥ TRAITEMENT — `lancer_garde` ; le journal ; `garde_des_lectures_des_mesures`.
            ⑦ UNITÉ — —. ⑧ POURQUOI — A-1507 ②. ⑨ CE QUI CLOCHE — le mode rend 2 ici (pas de résultat assemblé dans
            cette copie) : seule la LECTURE du repère est jugée. ⑩ EFFET — un journal sous `base`. ⑪ TERMINAISON —
            bornée. [sort: non]"""
            j_ = os.path.join(tempfile.mkdtemp(dir=base), "journal.jsonl")
            lancer_garde(copie, j_, [programme, "mesures", copie, "[]", "2012-11-02", f], DELAIS["court"])
            n_ = lire_le_journal(j_)
            ouvert = any(e.get("e") == "OUVRE" and os.path.basename(str(e.get("p"))) == MARQUE_DE_LA_PREPARATION
                         for e in n_)
            _e, l_ = garde_des_lectures(n_, copie, f, fin, exige=os.path.basename(__file__))
            return ouvert, any(MARQUE_DE_LA_PREPARATION in x and FUITE in x for x in l_)
        attendre("M4 le mode « mesures » n'ouvre pas le repère (dates en arguments)",
                 repere_lu(os.path.abspath(__file__)), (False, False))
        _mod_m4, f_m4 = module_sabote(
            "_rab_sabot_m4", "        if len(a) == 5 and a[0] == \"mesures\":\n",
            "        if len(a) == 5 and a[0] == \"mesures\":\n            json.load(open(os.path.join(a[1], "
            "MARQUE_DE_LA_PREPARATION), encoding=\"utf-8\"))\n")
        attendre("M4s sabotage : le mode « mesures » relit le repère → ouvert et nommé ROUGE (M4 mord)",
                 repere_lu(f_m4), (True, True))
        os.remove(rep_m4)
        # M5 (A-1510) : la sortie du mode « mesures » est imprimée EN ENTIER par `mesurer` et `mesurer_une_tranche`
        # (aucune tranche « dit[...] » imprimée) ; M5s : la coupe d'avant remise → M5 la voit.

        def sorties_coupees(source):
            """M5. ① RÔLE — les fonctions de mesure qui impriment une TRANCHE de `dit`. ② CONTEXTE D'APPEL —
            `epreuves`. ③ ENTRÉE — un texte source. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste triée.
            [rend: 1] ⑥ TRAITEMENT — arbre syntaxique : un `print` dont un argument est `dit[...]`. ⑦ UNITÉ — —.
            ⑧ POURQUOI — A-1510. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
            fautes = []
            for n in _ast.parse(source).body:
                if isinstance(n, _ast.FunctionDef) and n.name in ("mesurer", "mesurer_une_tranche"):
                    for c in _ast.walk(n):
                        if (isinstance(c, _ast.Call) and isinstance(c.func, _ast.Name) and c.func.id == "print"
                                and any(isinstance(x, _ast.Subscript) and isinstance(x.value, _ast.Name)
                                        and x.value.id == "dit" for x in c.args)):
                            fautes.append(n.name)
            return sorted(set(fautes))
        attendre("M5 la sortie des mesures imprimée en entier", sorties_coupees(source_m), [])
        i_m5 = source_m.index("\ndef mesurer(racine")
        attendre("M5s sabotage : « dit[-6000:] » remis dans `mesurer` → M5 le voit",
                 sorties_coupees(source_m[:i_m5] + source_m[i_m5:].replace("print(dit, flush=True)",
                                                                           "print(dit[-6000:], flush=True)", 1)),
                 ["mesurer"])
        # EN1 (A-1506) : l'enchaîneur montre la ligne de calibrage où qu'elle soit. VRAIE sortie de JOUER
        # d'IND-001-RETEST (48 lignes, « CALIBRAGE PAR LE JUGE SEUL : OK » en ligne 1 — que les 6 dernières lignes
        # perdaient). EN1s : la propriété retirée (DEBUT_DES_LIGNES_TOUJOURS_MONTREES rendu introuvable) → perdue.
        jouer_reel = os.path.join(racine, "etudes", "IND-001-RETEST", "moulinette_a_blanc_2024-2026",
                                  "SORTIE_DE_JOUER_LES_VERSIONS.txt")
        if not os.path.isfile(jouer_reel):
            raise Impossible("EN1 : vraie sortie de JOUER absente : %s" % jouer_reel)
        texte_j = open(jouer_reel, encoding="utf-8").read()
        EN, = programmes_de(copie, "ENCHAINER_LA_MOULINETTE")
        vues_en = EN.lignes_a_montrer(texte_j)
        attendre("EN1 l'enchaîneur montre « CALIBRAGE PAR LE JUGE SEUL » et les 6 dernières lignes",
                 (any(x.startswith("CALIBRAGE PAR LE JUGE SEUL") for x in vues_en),
                  vues_en[-6:] == texte_j.splitlines()[-6:], len(texte_j.splitlines()) > 7),
                 (True, True, True), "%d ligne(s) montrée(s) sur %d" % (len(vues_en), len(texte_j.splitlines())))
        garde_en = EN.DEBUT_DES_LIGNES_TOUJOURS_MONTREES
        try:
            EN.DEBUT_DES_LIGNES_TOUJOURS_MONTREES = "\x00introuvable"
            vues_en_s = EN.lignes_a_montrer(texte_j)
        finally:
            EN.DEBUT_DES_LIGNES_TOUJOURS_MONTREES = garde_en
        attendre("EN1s sabotage : la propriété retirée → la ligne de calibrage est perdue (EN1 mord)",
                 any(x.startswith("CALIBRAGE PAR LE JUGE SEUL") for x in vues_en_s), False)

        def juger(fichiers, env=True, drapeaux=(), tout=False, **garde):
            """Lance le lecteur gardé et juge. ① RÔLE — un jeu court gardé. ② CONTEXTE D'APPEL — `epreuves`.
            ③ ENTRÉE — fichiers lus, garde posée ou non, drapeaux d'un enfant, `tout` : rendre aussi les lignes.
            ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : l'état, ou le couple (état, lignes) si `tout`. [rend: 1] ⑥ TRAITEMENT — `lancer_garde` ou lancement nu ;
            `garde_des_lectures`. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lance.
            ⑪ TERMINAISON — bornée. [sort: non]"""
            j = os.path.join(tempfile.mkdtemp(dir=base), "journal.jsonl")
            args = [lecteur] + list(fichiers) + [",".join(drapeaux)] * bool(drapeaux)
            if env:
                lancer_garde(copie, j, args, DELAIS["court"])
            else:
                subprocess.run([sys.executable, "-B"] + args, cwd=copie, capture_output=True, timeout=60)
            g = garde_des_lectures(lire_le_journal(j), copie, f, fin, **garde)
            return g if tout else g[0]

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
        # S20 (A-1414, décision de Jean-Luc du 11-12-2026 à 20h43) : LES DEUX CLASSES. De vraies lignes de
        # PASSAGES_DANS_LE_CAC40.csv (une période antérieure, une à cheval sur l'examen, une qui commence après) sont
        # des INTERVALLES : intactes, en CSV comme en JSON. Le sabotage S20s retire la reconnaissance des bornes (les
        # colonnes renommées sans « premiere » ni « derniere ») : les mêmes lignes deviennent ponctuelles et deux
        # partent — l'épreuve mord.
        e_pas, l_pas_exam, l_pas_avant = vraies_lignes("donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv",
                                                       "derniere_seance")
        with open(os.path.join(racine, "donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv"), encoding="utf-8") as h:
            l_pas_apres = next(l for l in csv.reader(h) if l and l[2][:4].isdigit() and l[2] >= "2024-01-01")
        lignes = [l_pas_avant, l_pas_exam, l_pas_apres]
        q_csv, q_json = os.path.join(base, "s20.csv"), os.path.join(base, "s20.json")
        ecrire_csv(q_csv, e_pas, lignes)
        avant_csv = open(q_csv, "rb").read()
        open(q_json, "w").write(json.dumps([dict(zip(e_pas, l)) for l in lignes]))
        avant_json = json.load(open(q_json))
        n_csv, n_json = tronquer_un_fichier(q_csv, cp, fin), tronquer_un_fichier(q_json, cp, fin)
        attendre("S20 intervalles (vraies lignes des passages) : intacts en CSV (octets) et en JSON",
                 (n_csv, n_json, open(q_csv, "rb").read() == avant_csv, json.load(open(q_json)) == avant_json),
                 (0, 0, True, True), "%s / %s / %s" % (l_pas_avant[1:4], l_pas_exam[1:4], l_pas_apres[1:4]))
        ecrire_csv(q_csv, ["colonne_%d" % k for k in range(len(e_pas))], lignes)
        attendre("S20s sabotage : bornes non reconnues (colonnes renommées) → les mêmes lignes deviennent ponctuelles",
                 tronquer_un_fichier(q_csv, cp, fin), 2)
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
        # S20d : une entrée d'un tableau d'intervalles qui porte AUSSI une date ponctuelle des années d'examen (une
        # colonne « cloture_le » ajoutée à une vraie ligne antérieure des passages) : la date ponctuelle la fait partir
        # — les bornes ne protègent qu'elles-mêmes
        ecrire_csv(q_csv, e_pas + ["cloture_le"], [l_pas_avant + [f], l_pas_avant + ["2001-01-02"]])
        attendre("S20d intervalle portant une date PONCTUELLE de la frontière : retiré, le témoin antérieur gardé",
                 tronquer_un_fichier(q_csv, cp, fin), 1)
        # S20e : la SECONDE condition d'`a_retirer` — une entrée dont la première date est antérieure mais qui porte une
        # date des années d'examen part ; la même avec une date d'APRÈS l'examen (un relevé de 2026) reste
        ecrire_csv(q_csv, ["evenement", "releve"], [["2001-01-02", f], ["2001-01-02", "2026-10-21"]])
        attendre("S20e entrée antérieure portant une date des années d'examen : retirée ; avec un relevé de 2026 : gardée",
                 tronquer_un_fichier(q_csv, cp, fin), 1)
        # S21 : la GARDE sur le VRAI fichier des passages (intervalles des années d'examen et d'après) : VERTE, et les
        # intervalles DÉCLARÉS ; S21s : la même table avec une date ponctuelle de la frontière → ROUGE
        vrai_pas = os.path.join(copie, "donnees", "sources_indice", "PASSAGES_DANS_LE_CAC40.csv")
        e21, l21 = juger([vrai_pas], tout=True)
        decl21 = next((x for x in l21 if x.startswith("INTERVALLES TOLÉRÉS")), "")
        attendre("S21 garde sur le vrai fichier des passages : VERTE, intervalles déclarés",
                 (e21, "PASSAGES_DANS_LE_CAC40.csv" in decl21), ("VERT", True), decl21[:200])
        pose = os.path.join(copie, "donnees", "SABOTAGE_PASSAGES.csv")
        ecrire_csv(pose, e_pas + ["cloture_le"], [l_pas_avant + [f]])
        e21s, l21s = juger([pose], tout=True)
        attendre("S21s la même table avec une date ponctuelle de la frontière : ROUGE", e21s, "ROUGE")
        os.remove(pose)
        # S22 : l'avertissement A-1399 suit l'état RÉEL de la garde — FUITE sur la garde rouge de S21s, limite des
        # intervalles sur la garde verte de S21
        attendre("S22 avertissement A-1399 : FUITE sur la garde rouge, limite seule sur la garde verte",
                 ("FUITE" in avertissement_a_1399(e21s, l21s), "FUITE" in avertissement_a_1399(e21, l21),
                  "limite déclarée" in avertissement_a_1399(e21, l21)), (True, False, True))
        # S23 (PA2-1, décision de Jean-Luc du 13-12-2026 à 01h18, « 1 ») : la garde NOMME chaque tableau toléré lu avec
        # sa nature, et ROUGIT sur un tableau de résultats à intervalles. R-732 : de VRAIES lignes de
        # etudes/IND-001-RETEST/moulinette_a_blanc_2024-2026/RESULTATS_IND-001-RETEST_E01.csv (lu à la racine : la
        # copie n'a pas etudes/), bornes 2000-01-03..2026-10-05, aucune date ponctuelle
        attendre("S23 table de composition lue (vrai fichier des passages) : VERTE, NOMMÉE comme table de composition",
                 (e21, "PASSAGES_DANS_LE_CAC40.csv 20 (table de composition)" in decl21), ("VERT", True))
        with open(os.path.join(racine, "etudes", "IND-001-RETEST", "moulinette_a_blanc_2024-2026",
                               "RESULTATS_IND-001-RETEST_E01.csv"), encoding="utf-8", newline="") as h:
            vrais_res = [l for _i, l in zip(range(4), csv.reader(h))]
        pose = os.path.join(copie, "donnees", "SABOTAGE_RESULTATS_A_INTERVALLES.csv")
        ecrire_csv(pose, vrais_res[0], vrais_res[1:])
        e23r, l23r = juger([pose], tout=True)
        attendre("S23r tableau de RÉSULTATS à intervalles lu (vraies lignes d'IND-001) : ROUGE, nommé « PAS une table "
                 "de composition »", (e23r, any("PAS une table de composition" in x and
                                              "SABOTAGE_RESULTATS_A_INTERVALLES.csv" in x for x in l23r)),
                 ("ROUGE", True))
        # S23s : la règle RETIRÉE (tout tableau toléré déclaré table de composition) → le cas rouge de S23r redevient
        # VERT : l'épreuve S23r MORDRAIT
        regle = globals()["est_une_table_de_composition"]
        globals()["est_une_table_de_composition"] = lambda *_a: True
        try:
            e23s = juger([pose])
        finally:
            globals()["est_une_table_de_composition"] = regle
        attendre("S23s sabotage : règle de nature retirée → le tableau de résultats passe VERT (S23r mord)",
                 e23s, "VERT")
        os.remove(pose)
        # S25 (A-1473, décisions de Jean-Luc du 13-12-2026 à 13h52 et 13h56) : une mesure à intervalle n'est permise
        # que relevée à une source ET connue avant la frontière ; celle qui commence après la coupure part du monde.
        # R-732 : le VRAI donnees/BAREME_FRAIS.csv (taxe 0,3 % du 2017-01-01 au 2025-03-31, 0,4 % dès le 2025-04-01)
        # et les vraies lignes de résultats d'IND-001 de S23r (2000-01-03 → 2026-10-05, ni source ni relevé)
        bareme = open(os.path.join(racine, "donnees", "BAREME_FRAIS.csv"), encoding="utf-8").read()
        l_2017 = next(l for l in bareme.splitlines(True) if ",2017-01-01,2025-03-31," in l)
        l_2025 = next(l for l in bareme.splitlines(True) if ",2025-04-01,," in l)

        def bareme_tronque(texte, retirer=True):
            """Pose un barème dans un petit monde, le tronque, le recopie DANS la copie ; rend (chemin, retirées).
            ① RÔLE — S25. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — le texte du barème, `retirer` (faux : S25e).
            ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — `tronquer_le_monde` à la
            coupure `cp`, puis copie sous donnees/SABOTAGE_BAREME.csv de la copie (seuls les fichiers de la copie sont
            jugés par la garde). ⑦ UNITÉ — entrées. ⑧ POURQUOI — A-1473. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit.
            ⑪ TERMINAISON — rend la main. [sort: non]"""
            mini = tempfile.mkdtemp(dir=base)
            os.makedirs(os.path.join(mini, "donnees"))
            q = os.path.join(mini, "donnees", "BAREME_FRAIS.csv")
            open(q, "w", encoding="utf-8").write(texte)
            n = tronquer_le_monde(mini, cp, fin, (), retirer).get("donnees/BAREME_FRAIS.csv", 0)
            dest = os.path.join(copie, "donnees", "SABOTAGE_BAREME.csv")
            shutil.copyfile(q, dest)
            shutil.rmtree(mini, ignore_errors=True)
            return dest, n

        q25, n25 = bareme_tronque(bareme)
        lu25 = open(q25, encoding="utf-8").read()
        e25, l25 = juger([q25], tout=True)
        nommees = next((x for x in l25 if x.startswith("MESURES RELEVÉES")), "")
        attendre("S25a vrai barème : taxe 2025 retirée, taxe 2017-2025 gardée, garde VERTE, nommé « relevé à une source, "
                 "connu avant la frontière »",
                 (n25, l_2025 in lu25, l_2017 in lu25, e25, "relevé à une source, connu avant la frontière" in l25[1],
                  "SABOTAGE_BAREME.csv" in nommees and "début 2017-01-01" in nommees),
                 (1, False, True, "VERT", True, True), nommees[:300])
        # S25c : un tarif relevé qui commence en 2019 (la vraie ligne 2025 recopiée, début mis au 2019-01-01) : retiré ;
        # lu sans troncature → ROUGE
        l_2019 = l_2025.replace(",2025-04-01,,", ",2019-01-01,,")
        q25c, n25c = bareme_tronque(bareme.replace(l_2025, l_2019))
        attendre("S25c tarif relevé qui commence en 2019 : retiré par la troncature", (n25c, l_2019 in open(q25c).read()),
                 (1, False))
        open(q25c, "w", encoding="utf-8").write(bareme.replace(l_2025, "").replace(l_2017, l_2017 + l_2019))
        attendre("S25c le même tarif 2019 lu sans troncature : ROUGE", juger([q25c]), "ROUGE")
        # S25e (sabotage) : la règle (1) neutralisée → la taxe 2025 reste et la garde ROUGIT dessus (S25a mord)
        q25e, n25e = bareme_tronque(bareme, retirer=False)
        e25e, l25e = juger([q25e], tout=True)
        attendre("S25e sabotage : entrées après la coupure non retirées → garde ROUGE sur la taxe 2025 (S25a mord)",
                 (n25e, e25e, any("début 2025-04-01" in x for x in l25e)), (0, "ROUGE", True))
        os.remove(q25e)
        # S25b et S25d : les vraies lignes de résultats d'IND-001 (S23r) restent ROUGES ; sabotage : la condition
        # « relevé à une source » retirée → elles passent VERT (S25b mord : elles commencent avant la frontière)
        ecrire_csv(pose, vrais_res[0], vrais_res[1:])
        attendre("S25b résultats d'IND-001 (ni source ni relevé, début 2000-01-03) : ROUGE", juger([pose]), "ROUGE")
        attendre("S25d sabotage : condition « relevé à une source » retirée → les résultats passent VERT (S25b mord)",
                 juger([pose], exiger_une_source=False), "VERT")
        os.remove(pose)
        # S24 (A-1470, 13-12-2026) : un RELEVÉ ne date pas le fait. R-732 : le VRAI donnees/VALEURS_TTF.csv (lignes
        # « annee » 2012-2026, toutes « releve_le » 2026-10-08) ; RepAB du 13-12-2026 tombait sur « ACCOR en 2012 »
        # parce que ses 58 lignes 2012 partaient. Attendu : 2012 et 2018 gardées (58 chacune), 2019 retirées.
        def ttf_par_annee(chemin):
            """Compte les lignes d'un CSV des valeurs taxées par année. ① RÔLE — mesurer S24. ② CONTEXTE D'APPEL —
            `epreuves`. ③ ENTRÉE — chemin. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — TROIS valeurs : 2012, 2018, 2019.
            [rend: 3] ⑥ TRAITEMENT — première colonne. ⑦ UNITÉ — lignes. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
            ⑩ EFFET — lit. ⑪ TERMINAISON — rend la main. [sort: non]"""
            with open(chemin, encoding="utf-8") as h:
                annees = [l.split(",", 1)[0] for l in h]
            return annees.count("2012"), annees.count("2018"), annees.count("2019")

        vrai_ttf = os.path.join(racine, "donnees", "VALEURS_TTF.csv")
        q24 = os.path.join(base, "s24.csv")
        shutil.copyfile(vrai_ttf, q24)
        n24 = tronquer_un_fichier(q24, cp, fin)
        attendre("S24 VALEURS_TTF.csv réel : lignes 2012 et 2018 GARDÉES malgré leur relevé de 2026, 2019 retirées",
                 ttf_par_annee(q24), (58, 58, 0), "%d ligne(s) retirée(s) ; avant : %s" % (n24, ttf_par_annee(vrai_ttf)))
        # S24g : la GARDE lit la table tronquée (relevés 2026-10-08 compris) : VERTE
        pose = os.path.join(copie, "donnees", "SABOTAGE_TTF_TRONQUEE.csv")
        shutil.copyfile(q24, pose)
        attendre("S24g garde sur la table TTF tronquée : VERTE", juger([pose]), "VERT")
        # S24r (mandat inversé) : une vraie ligne 2012 dont le FAIT est porté en 2019 (années d'examen) et le relevé
        # reculé au 2001-01-02 : un relevé ancien ne la sauve pas — retirée, et la garde qui la lit ROUGIT
        with open(vrai_ttf, encoding="utf-8", newline="") as h:
            l_ttf = [l for l in csv.reader(h) if l and not l[0].startswith("#")]
        e_ttf, l12 = l_ttf[0], next(l for l in l_ttf if l[0] == "2012")
        i_rel = e_ttf.index("releve_le")
        faux = list(l12)
        faux[0], faux[i_rel] = "2019", "2001-01-02"
        ecrire_csv(q24, e_ttf, [l12, faux])
        attendre("S24r fait de 2019 avec un relevé ANCIEN (2001-01-02) : retiré, la ligne 2012 gardée",
                 tronquer_un_fichier(q24, cp, fin), 1)
        ecrire_csv(pose, e_ttf, [faux])
        attendre("S24r garde : la même ligne lue → ROUGE", juger([pose]), "ROUGE")
        os.remove(pose)
        # S24t : un fait d'APRÈS l'examen (2024) sous un relevé ANCIEN (2001-01-02) : retiré — le relevé ne recule pas
        # la première date (`dates_du_fait`) ; sans cette règle, la première date serait 2001 et la ligne resterait
        faux24 = list(l12)
        faux24[0], faux24[i_rel] = "2024", "2001-01-02"
        # (la vraie ligne 2019 est jointe : un fichier qui ne touche pas [coupure, fin] reste intact, `retraits_d_un_fichier`)
        l19 = next(l for l in l_ttf if l[0] == "2019")
        ecrire_csv(q24, e_ttf, [l12, l19, faux24])
        attendre("S24t fait de 2024 avec un relevé ANCIEN : retiré avec la vraie ligne 2019, la ligne 2012 gardée",
                 tronquer_un_fichier(q24, cp, fin), 2)
        # S24s : les deux moitiés de la réparation RETIRÉES, chacune à son tour → le cas qu'elle tient change d'avis.
        # ① l'année non lue (une colonne « annee » n'a plus de date, l'état d'avant A-1470) : le relevé de 2026 redevient
        # la seule date, les lignes 2012 et 2018 repartent (S24 MORDRAIT) ; ② le relevé compté comme un fait : le faux
        # relevé ancien de S24t redevient la première date, la ligne de 2024 reste (S24t MORDRAIT)
        regle = globals()["date_d_un_champ"]
        globals()["date_d_un_champ"] = lambda _sorte, v: date_d_une_valeur(v)
        try:
            shutil.copyfile(vrai_ttf, q24)
            tronquer_un_fichier(q24, cp, fin)
            s24s = ttf_par_annee(q24)
        finally:
            globals()["date_d_un_champ"] = regle
        attendre("S24s① sabotage : année non lue → les lignes 2012 et 2018 partent (S24 mord)", s24s, (0, 0, 0))
        regle = globals()["dates_du_fait"]
        globals()["dates_du_fait"] = lambda faits, releves: list(faits) + list(releves)
        try:
            ecrire_csv(q24, e_ttf, [l12, l19, faux24])
            s24s2 = tronquer_un_fichier(q24, cp, fin)
        finally:
            globals()["dates_du_fait"] = regle
        attendre("S24s② sabotage : relevé compté comme un fait → la ligne de 2024 sous relevé ancien RESTE (S24t mord)",
                 s24s2, 1)
        r = preparer_le_monde(copie)
        f, fin, cp, pf = r["frontiere"], r["fin_examen"], r["coupure"], r["pseudo_frontiere"]
        attendre("P1 frontière lue, coupure ≤ frontière, pseudo-frontière avant la coupure",
                 bool(DATE.match(f) and pf < cp <= f), True, "%s / %s / %s ; reculs : %s"
                 % (f, cp, pf, " | ".join(r["reculs_de_la_coupure"]) or "aucun"))
        # P2 (PA-2 bis, 11-12-2026) : TOUT fichier non-code de la copie, quel que soit son nom ou son format, est
        # mesuré par `dates_au_dela` (la propriété « valeur datée ») ; un fichier injugeable qui reste est un reste
        restes, tol_p2 = [], {}
        for d, sous, fs in os.walk(copie):
            sous[:] = [x for x in sous if not x.startswith("CHAINE_")]
            for x in fs:
                q = os.path.join(d, x)
                if est_du_code(q) or os.path.islink(q) or os.path.relpath(q, copie) == MARQUE_DE_LA_PREPARATION:
                    continue
                try:
                    m = dates_au_dela(q, f, fin)
                except ContenuInjugeable as e:
                    m = (1, "injugeable : %s" % e)
                if m and m[0]:
                    restes.append(os.path.relpath(q, copie))
                if m and len(m) > 2 and m[2]:
                    tol_p2[os.path.relpath(q, copie)] = m[2]
        attendre("P2 aucun fichier non-code de la copie n'a d'entrée à une date des années d'examen", restes[:10], [],
                 "%d fichiers tronqués ou retirés" % len(r["tronques"]))
        print("P2 entrées retirées par fichier : %s" % " · ".join("%s %s" % x for x in sorted(r["tronques"].items())))
        lignes_p2 = (["%s %s" % (x, FUITE) for x in restes]
                     + ["INTERVALLES TOLÉRÉS (A-1414, R-770 : composition et noms futurs connus du monde arrêté) : %s"
                        % (" · ".join("%s %d" % x for x in sorted(tol_p2.items())) or "aucun")])
        print(lignes_p2[-1])
        a = open(os.path.join(racine, P.COURS_DES_VINGT_ANS), "rb").read()
        b = open(os.path.join(copie, P.COURS_DES_VINGT_ANS), "rb").read()
        attendre("P3 témoin tronqué = préfixe exact du vrai", a.startswith(b) and len(b) < len(a), True,
                 "%d → %d octets" % (len(a), len(b)))
        attendre("P4 plus aucune opération au facteur non mesurable avant la coupure",
                 operations_sans_facteur(copie, cp), [])
        P5_args = (os.path.join(copie, FIGE_DU_MANQUE), f)
        attendre("P5 le manque figé déclaré dans la copie vaut pour son témoin tronqué, aucune séance des 30 %",
                 defauts_du_manque_fige(copie, *P5_args), [], " | ".join(x for x in r["figes"] if "manque" in x))
        # P6 : le manque figé est REPRODUCTIBLE hors de son heure — refait une seconde fois dans la copie par le même
        # programme, son empreinte sans « horodatage » est celle du premier ; P6s : un manque altéré d'une séance
        # change cette empreinte (la comparaison mord)
        second = "temoins/MANQUE_FIGE_P6_SECOND.json"
        temoin_m = json.load(open(os.path.join(copie, FIGE_DU_MANQUE), encoding="utf-8"))["temoin"]
        rf = subprocess.run([sys.executable, "-B", os.path.join("programmes", "FIGER_LE_MANQUE_DE_LA_COMPOSITION.py"),
                             copie, temoin_m, "--sortie", second], cwd=copie, capture_output=True, text=True,
                            timeout=DELAIS["court"])
        if rf.returncode != 0:
            raise Impossible("P6 : second manque figé non refait (code %d) : %s" % (rf.returncode, (rf.stdout + rf.stderr)[-300:]))
        e1_m, e2_m = (empreinte_sans_horodatage(os.path.join(copie, x)) for x in (FIGE_DU_MANQUE, second))
        attendre("P6 manque figé refait : même empreinte sans « horodatage »", e1_m == e2_m, True,
                 "%s / %s ; octets %s" % (e1_m[:16], e2_m[:16], "égaux" if sha256(os.path.join(copie, FIGE_DU_MANQUE))
                                          == sha256(os.path.join(copie, second)) else "différents (l'heure)"))
        o = json.load(open(os.path.join(copie, second), encoding="utf-8"))
        s0 = next(s for s in o["societes"] if s["seances"])
        s0["seances"] = s0["seances"][1:]
        json.dump(o, open(os.path.join(copie, second), "w", encoding="utf-8"), ensure_ascii=False)
        attendre("P6s un manque privé d'une séance : l'empreinte change",
                 empreinte_sans_horodatage(os.path.join(copie, second)) == e1_m, False)
        os.remove(os.path.join(copie, second))
        CF, = programmes_de(racine, "CONTRATS_DES_FICHIERS")     # le figé RÉEL, tel que main le déclare
        reel = os.path.join(racine, CF.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR["chemin"])
        attendre("S12 le figé RÉEL (non refait) déclaré dans le monde arrêté : P5 le refuse",
                 bool(defauts_du_manque_fige(copie, reel, f)), True, os.path.basename(reel))
        t_copie = os.path.join(copie, P.COURS_DES_VINGT_ANS)
        decl = os.path.join(copie, "donnees", "DECLARATIONS_DATEES.csv")
        attendre("G1 lecture gardée du témoin tronqué et des déclarations", juger([t_copie, decl]), "VERT")
        # ═══ A-1472 (décision de Jean-Luc du 13-12-2026 à 13h22) : L'ÉTALONNAGE RÉSERVÉ AU SEUL CALIBRAGE ═══
        # E1 le dossier porte les fichiers du contrat, ENTIERS : R-732, une vraie ligne 2024 de donnees/VALEURS_TTF.csv
        # y est, et n'est plus dans la copie arrêtée (c'est la cause de l'échec du passage de 03h50)
        etal = dossier_de_l_etalonnage(copie)
        ttf = "donnees/VALEURS_TTF.csv"
        l_2024 = next(l for l in open(os.path.join(racine, ttf), encoding="utf-8") if l.startswith("2024,"))
        attendre("E1 étalonnage : fichiers du contrat copiés entiers, vraie ligne TTF 2024 dans l'étalon et hors de la copie",
                 (all(open(os.path.join(etal, x), "rb").read() == open(os.path.join(racine, x), "rb").read()
                      for x in r["etalonnage_du_calibrage"]["fichiers"]),
                  l_2024 in open(os.path.join(etal, ttf), encoding="utf-8").read(),
                  l_2024 in open(os.path.join(copie, ttf), encoding="utf-8").read()),
                 (True, True, False), " · ".join(r["etalonnage_du_calibrage"]["fichiers"]))
        # E2 (a) le VRAI calibrage (JOUER_LES_VERSIONS.calibrer_par_le_juge, le vrai juge) passe dans le monde arrêté,
        # sous la garde, l'étalon désigné par `lancer_garde` ; garde VERTE et l'étalon NOMMÉ ; le lanceur porte le nom
        # du jeu des versions (LECTEUR_EXIGE) pour que la garde reconnaisse son enfant comme le calibrage
        d_cal = tempfile.mkdtemp(dir=base)
        pilote = os.path.join(d_cal, LECTEUR_EXIGE)
        open(pilote, "w").write(
            "import importlib.util, os, sys\n"
            "sys.path.insert(0, os.path.join(os.getcwd(), 'programmes'))\n"
            "sp = importlib.util.spec_from_file_location('J_reel', os.path.join('programmes', %r))\n"
            "J = importlib.util.module_from_spec(sp); sp.loader.exec_module(J)\n"
            "_run = J.subprocess.run\n"
            "def _tee(*a, **k):\n"
            "    p = _run(*a, **k)\n"
            "    print('\\n'.join(l for l in (p.stdout + p.stderr).splitlines() if 'calibr' in l or 'ARRET' in l "
            "or 'Error' in l or 'REFUS' in l))\n"
            "    return p\n"
            "J.subprocess.run = _tee\n"
            "ok, ligne = J.calibrer_par_le_juge(os.getcwd(), sys.argv[1], sys.argv[2], partie=(sys.argv[3], sys.argv[3]))\n"
            "print('CALIBRAGE PAR LE JUGE SEUL :', 'OK' if ok else 'ECHEC', ligne)\n" % LECTEUR_EXIGE)

        def calibrer_sous_garde():
            """Lance le vrai calibrage de JOUER sous la garde ; rend (calibré ?, état de la garde, lignes, sortie).
            ① RÔLE — E2 et E4. ② CONTEXTE D'APPEL — `epreuves`. ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — copie préparée.
            ⑤ SORTIE — QUATRE valeurs. [rend: 4] ⑥ TRAITEMENT — `lancer_garde` du pilote (fiche jumelle, témoin des
            vingt ans de la copie, partie de réglage close à la pseudo-frontière), `garde_des_lectures`. ⑦ UNITÉ — —.
            ⑧ POURQUOI — A-1472 : prouver sur le VRAI juge que l'étalon rend le calibrage, et que la garde le voit.
            ⑨ CE QUI CLOCHE — la partie de réglage est choisie par l'épreuve, pas calculée par JOUER : le 31 décembre
            de la deuxième année avant la pseudo-frontière (2010-12-31 pour 2012-11-02), sous la bande que le juge
            refuse (MESURÉ le 13-12-2026 : « 2012-11-02,2012-11-02 » → « PARTIE DE RÉGLAGE REFUSÉE … s'arrête au
            2012-10-03 », code 1 ; « 2010-12-31,2010-12-31 » → code 0) ; le calibrage n'en dépend pas (il rejoue
            C5-ETENDU-10 sur le jeu du golden). Le pilote affiche les lignes du juge qui parlent du calibrage.
            ⑩ EFFET — lance le juge (qui n'écrit rien). ⑪ TERMINAISON — bornée (DELAIS « court »). [sort: non]"""
            j = os.path.join(tempfile.mkdtemp(dir=base), "journal.jsonl")
            code, dit = lancer_garde(copie, j, [pilote, SID, P.COURS_DES_VINGT_ANS, "%d-12-31" % (int(pf[:4]) - 2)],
                                     DELAIS["court"])
            e, l = garde_des_lectures(lire_le_journal(j), copie, f, fin)
            return "CALIBRAGE PAR LE JUGE SEUL : OK" in dit, e, l, dit

        ok_cal, e_cal, l_cal, dit_cal = calibrer_sous_garde()
        nomme = next((x for x in l_cal if x.startswith("ÉTALONNAGE DU CALIBRAGE")), "")
        # les lignes ROUGES de la garde (après le compte et les deux lignes de déclaration) ; celles qui touchent le
        # dossier d'étalonnage doivent être ZÉRO, et la garde entière VERTE depuis A-1473 (avant, MESURÉ le 13-12-2026 :
        # donnees/BAREME_FRAIS.csv du monde arrêté, lu par le jugement de la fiche, rougissait « PAS une table de
        # composition », comme au passage RepABT0 de 03h50) ; toute autre cause rouge est AFFICHÉE, jamais cachée
        rouges_cal = [x for x in l_cal[1:] if not x.startswith(("INTERVALLES TOLÉRÉS", "MESURES RELEVÉES",
                                                                  "ÉTALONNAGE DU CALIBRAGE"))]
        attendre("E2 (a) le vrai calibrage passe dans le monde arrêté ; aucune lecture de l'étalon ROUGE ; VALEURS_TTF "
                 "et dividendes de l'étalon NOMMÉS",
                 (ok_cal, [x for x in rouges_cal if "étalonnage" in x],
                  "VALEURS_TTF.csv" in nomme and "TABLE_DES_DIVIDENDES.csv" in nomme, e_cal),
                 (True, [], True, "VERT"), "garde %s ; autres rouges : %s | %s | JUGE : %s"
                 % (e_cal, " ; ".join(rouges_cal) or "aucun", nomme,
                    " / ".join(x.strip() for x in dit_cal.splitlines() if x.strip())[-500:]))
        # E3 (b) un AUTRE processus (le jeu des versions lui-même, pas son enfant) lit le dossier → ROUGE ;
        # E3s (c) sabotage : la restriction au calibrage retirée → la même lecture passe VERTE (E3 mord)
        lu_ailleurs = os.path.join(etal, ttf)
        attendre("E3 (b) le dossier d'étalonnage lu par un autre processus que le calibrage : ROUGE",
                 juger([lu_ailleurs]), "ROUGE")
        attendre("E3s (c) sabotage : restriction au calibrage retirée → la même lecture passe VERTE (E3 mord)",
                 juger([lu_ailleurs], reserver_l_etalonnage=False), "VERT")
        # E4 (d) sabotage : l'étalon TRONQUÉ comme le monde arrêté → le calibrage échoue (E2 mord) ; l'étalon est remis
        sauve = etal + ".SAUVE"
        shutil.copytree(etal, sauve)
        try:
            tronquer_le_monde(etal, cp, fin)
            ok_s, _e, _l, dit_s = calibrer_sous_garde()
        finally:
            shutil.rmtree(etal, ignore_errors=True)
            os.rename(sauve, etal)
        attendre("E4 (d) sabotage : étalon tronqué → le calibrage échoue (E2 mord)", ok_s, False,
                 " / ".join(x.strip() for x in dit_s.splitlines() if x.strip())[-500:])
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
    print(avertissement_a_1399("ROUGE" if lignes_p2 is None else "VERT", lignes_p2 or [FUITE + " : P2 non mesuré"]))
    return 1 if echecs else 0


def main(argv):
    """Rend le code de sortie.

    ① RÔLE — Aiguiller. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — argv (USAGE ; « mesures <copie> <json>
    <pseudo-frontière> <frontière> » est le mode INTERNE de `mesurer`, « mesures-tranche <copie> <k> <pseudo-frontière>
    <frontière> » celui de `mesurer_une_tranche` — A-1507 ② : les dates en arguments, le repère jamais relu sous la
    garde). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le code (en-tête ⑤). [rend: 1]
    ⑥ TRAITEMENT — le mode ; Impossible et les erreurs d'entrée/sortie → 2 (R-734). ⑦ UNITÉ — —. ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du mode. ⑪ TERMINAISON — rend la main. [sort: non]"""
    a = argv[1:]
    try:
        if len(a) == 4 and a[0] == "tranche":
            return tranche(a[1], int(a[2]), int(a[3]))
        if len(a) >= 4 and a[0] == "mesurer":
            return mesurer(os.path.abspath(a[1]), int(a[2]), a[3:])
        # A-1507 ② : « mesures <copie> <envoyées> <pseudo-frontière> <frontière> » — les deux dates en arguments, le
        # repère REPETITION_A_BLANC.json n'est pas lu sous la garde
        if len(a) == 5 and a[0] == "mesures":
            m = mesures_du_juge(os.path.abspath(a[1]), resultats_assembles(os.path.abspath(a[1])), json.loads(a[2]),
                                a[3], a[4])
            print("MESURES " + json.dumps(m, ensure_ascii=False, default=str))
            print(ligne_possible_ou_exclu(m)[1])      # A-1518 : condition 6 du praticien
            # A-1486 (R-734) : une fonction du juge qui a refusé sur la pseudo-envoyée rend le code non nul
            refus = (m.get("pseudo_envoyee") or {}).get("refus") or []
            for x in refus:
                print("%s — FONCTION DU JUGE EN REFUS : %s" % (MARQUE_PSEUDO, x))
            return 2 if refus else 0
        if len(a) == 5 and a[0] == "mesures-tranche":
            f = os.path.join(os.path.abspath(a[1]), "CHAINE_%s_%s" % (SID, ESSAI), "e2", "tranche_%d.csv" % int(a[2]))
            env = [l["id_version"] for l in csv.DictReader(open(f, encoding="utf-8"))]
            m = mesures_du_juge(os.path.abspath(a[1]), f, env, a[3], a[4])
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
