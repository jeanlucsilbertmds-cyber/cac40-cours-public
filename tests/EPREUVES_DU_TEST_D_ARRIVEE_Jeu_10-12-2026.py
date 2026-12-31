#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DU_TEST_D_ARRIVEE_Jeu_10-12-2026.py — Jeu 10-12-2026 (Paris). EN ESSAI · épreuve. Simulation uniquement :
aucun ordre réel, jamais.

LE SENS EN TÊTE. Décision de Jean-Luc du Jeu 10-12-2026 à 09h32 (BACKLOG A-1372, « Oui » à « voulez-vous que je fasse
écrire et tourner ce test d'arrivée maintenant, avant toute autre estimation ? ») : UN SEUL test automatique définit
« fini » — une stratégie FACTICE NEUVE, déclarée par SA SEULE FICHE conforme au contrat de stratégie (A-923,
programmes/CONTRATS_DES_FICHIERS.py, CONTRAT_DE_STRATEGIE), avec un module de signal factice posé dans une copie
jetable, va de l'entrée au verdict du juge puis au circuit du soir SANS AUCUNE LIGNE DE CODE AJOUTÉE POUR ELLE dans les
programmes du circuit. Sa sortie est LA liste complète et mesurée de ce qui manque ; tout délai se calcule sur elle.
Ce que l'épreuve NE fait PAS, par construction (A-1372, consigne du Chat du 10-12-2026) : elle ne simule pas une grille
branchée, n'injecte aucun étalon, ne pose aucune variable réservée aux dépôts fabriqués (CONTRATS.VARIABLE_D_ETALONNAGE,
« ETALONNAGE_DU_DEPOT ») — elle la RETIRE de l'environnement de chaque programme. Chaque maillon qui refuse ou plante est
un MANQUE ; elle continue au maillon suivant quand c'est techniquement possible, pour rendre la liste COMPLÈTE.
Différence avec l'épreuve par propriétés (tests/EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py, « --bout-en-bout »)
et la répétition générale (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py) : elles jouent sur un
dépôt FABRIQUÉ de 2024-2025, avec un étalon désigné, une grille simulée ou un signal posé à la main ; celle-ci joue sur
une COPIE DE MAIN TELLE QUELLE (les 20 ans, la vraie grille, les vrais étalons) : c'est le chemin qu'une vraie stratégie
neuve prendrait demain.

LES MAILLONS, DANS L'ORDRE (noms de la sortie entre crochets) :
  ① [entrée] le contrat (`CONTRATS.manques_du_contrat`), la déclaration datée (LA saisie des fiches factices,
    tests/outils/PREPARER_UNE_CHAINE_D_EPREUVE.py `declarer_une_fiche_factice`, R-708), puis
    `programmes/DECLARER_UNE_STRATEGIE.py <racine> --controler`, en ligne de commande ;
  ② [moulinette] programmes/ENCHAINER_LA_MOULINETTE.py, étapes preparer · decliner · jouer 0 1 · assembler · trier, sur
    une copie SANS .git (A-861), cours par défaut (les 20 ans, A-1076) : JOUER_LES_VERSIONS, la partie de réglage
    (70 %) et le tri des variantes ;
  ③ [juge] la sonde du garde-fou de la grille (`JUGER_UNE_FICHE._refus_de_la_grille`, A-1067 : il ne dépend pas de la
    fiche, il se mesure même si ② tombe) · l'étape « juger » de l'enchaîneur (JUGE_DES_STRATEGIES) · la livraison
    J1PREP (`PREPARER_J1PREP.preparer`) commitée sur main du dépôt jetable · LA porte R-505
    (`JUGER_UNE_FICHE.juger_un_envoi`, en processus neuf) : elle doit RENDRE un verdict, pas un refus ;
  ④ [soir] la fiche passée en QA par une ligne neuve du registre (la décision que l'étage 6 de la loi rendra à
    Jean-Luc : phase 2 d'A-1372, hors du test), puis, dans l'ordre du circuit du soir que fabrique
    programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py : TENIR_L_HISTORIQUE, CONTROLER_LES_VALEURS, DETECTER_LES_SIGNAUX_GITHUB,
    TENIR_LES_POSITIONS, PUBLIER_LE_SITE (cockpit, sans phrase ni jeton), MESURER_LA_PERFORMANCE, claude_FABRIQUER_LE
    _PILOTE, CONFRONTER_AUX_CONTRATS, audit_ecosysteme. Le même soir est joué une fois SANS la fiche (le témoin) : un
    programme qui tombe aussi sans elle est un MANQUE DU CIRCUIT (préexistant), nommé comme tel ; un programme qui ne
    tombe qu'avec elle est un MANQUE pour la stratégie neuve.

① RÔLE — Dresser la liste COMPLÈTE de ce qui manque pour qu'une stratégie neuve, conforme au contrat, traverse le
  circuit sans code ajouté pour elle ; et rendre « ARRIVÉ » le jour où la liste est vide.
② CONTEXTE D'APPEL — À la main ou sur GitHub (épreuve longue) :
    python3 -B tests/EPREUVES_DU_TEST_D_ARRIVEE_Jeu_10-12-2026.py <racine>
    python3 -B tests/EPREUVES_DU_TEST_D_ARRIVEE_Jeu_10-12-2026.py <racine> --sabotage=<NOM>   (calibrage, R-731)
    python3 -B tests/EPREUVES_DU_TEST_D_ARRIVEE_Jeu_10-12-2026.py <racine> --maillons=entree,juge,soir
    python3 -B tests/EPREUVES_DU_TEST_D_ARRIVEE_Jeu_10-12-2026.py <racine> --sans-derriere | --seulement-derriere
    python3 -B tests/EPREUVES_DU_TEST_D_ARRIVEE_Jeu_10-12-2026.py <racine> --cas-hors-perimetre [--sabotage=fixe-comptee]
      (cas court, quelques secondes, sans copie ni circuit : le tri « compté / hors périmètre » sur les vraies lignes
      du passage 48910915769)
  <racine> : un clone de main (programmes, données, tests) ; JAMAIS modifié — tout se joue sous un dossier temporaire.
③ ENTRÉE — La ligne de commande. `--sabotage=` : un nom de SABOTAGES (gestes posés dans le dépôt jetable AVANT la
  déclaration, jamais au dépôt) ; `--maillons=` : sous-ensemble de entree, moulinette, juge, soir (l'entrée est toujours
  jouée : les autres en dépendent) ; `--garder` : ne pas effacer le dossier temporaire (il est nommé à la fin).
④ CONDITIONS D'ENTRÉE — git ; environ 2 Go libres sous le dossier temporaire (deux copies de main et un dépôt nu) ;
  pour MANQUE/ARRIVÉ, aucune variable « ETALONNAGE_DU_DEPOT » ne passe aux programmes (retirée).
⑤ SORTIE — UNE valeur, le code : 0 « VERDICT : ARRIVÉ » (aucun manque) · 1 « VERDICT : PAS ARRIVÉ — n manque(s) » ·
  2 « NON JUGÉ » : le test lui-même n'a pas pu tourner (R-734 ; usage faux, copie impossible, exception du test), ou
  aucun manque mais une preuve absente (maillon trop long, maillons partiels, aucun verdict, refus d'A-1376 non vu).
  Affiche une ligne par manque, « MANQUE <maillon> : <ce qui refuse, mot pour mot> — <fichier:fonction ou ligne> »,
  puis, pour une fiche à liste de noms (A-1468), « <fiche> : HORS PÉRIMÈTRE — liste de noms, … » et ses manques non comptés
  « HORS PÉRIMÈTRE (non compté) : MANQUE … », puis les maillons NON ATTEINTS (une dépendance est tombée) et NON
  JOUÉS (réseau, décision), puis le verdict.
  Sous --sabotage, le verdict est suivi de « SABOTAGE <nom> : MORD » ou « NE MORD PAS » (et le code est 0 si le
  sabotage mord, 1 sinon). [rend: 1]
⑥ TRAITEMENT — `main` : ① copie de main (git archive) dans un dépôt jetable D, avec un dépôt nu local pour « origin »
  · ② le sabotage, s'il y en a un · ③ module et fiche posés · ④ les maillons ① à ④ · ⑤ le relevé affiché.
⑦ UNITÉ — Secondes (délais) ; séances ; euros pour 100 000 € par opération (lus, jamais calculés ici).
⑧ POURQUOI — A-1372 (la liste complète d'abord, jamais plus de trous découverts en route) ; A-923 et A-1013 (toute
  stratégie, jamais une par une) ; A-880 (l'objectif d'abord, la phase 2 ensuite) ; R-731 (des sabotages qui mordent) ;
  R-734 (ce qui n'a pas tourné rend un code non nul) ; R-708 (aucune formule recopiée : chaque contrôle est demandé au
  programme du circuit qui le porte).
  LA FICHE À LISTE DE NOMS EST ATTENDUE REFUSÉE (A-1376, règle R-516, recalé le 11-12-2026). Décision de Jean-Luc du
  Jeu 10-12-2026 à 13h42, ses mots : « Pas compris , pas le temps d'approfondir, mais je suis ta reco , note tout en
  autoportant partout ou necessaire », en réponse à la question du Chat de 13h39 (« 1. Refuser à l'examen les listes de
  noms fixées aujourd'hui, et accepter les listes écrites comme des règles (recommandé) · 2. Examiner quand même les
  listes de noms, avec un avertissement · 3. Attends ») ; décision prise sur recommandation, rouvrable à sa demande.
  CE QU'ELLE DIT : à l'examen final (la porte R-505, regard unique sur les 30 % jamais vus), un univers « liste de
  noms » fixée aujourd'hui (ex. « AI,DG,MC,OR,SU », la fiche ARRIVEE-FACTICE-FIXE) est REFUSÉ PAR RÈGLE, avec un
  message clair, AVANT TOUT REGARD, sans aucune ligne de code par stratégie pour le lever ; la stratégie garde sa liste
  pour le soir. POURQUOI : le biais du survivant — une liste choisie aujourd'hui retient des sociétés dont on sait déjà
  qu'elles ont bien marché ; jouée sur le passé, elle « connaît les gagnants » et son test paraît meilleur que la
  réalité ; le test honnête choisit, à chaque date, parmi les actions réellement dans le CAC 40 ce jour-là (A-780,
  « COMPOSITION DU JOUR »). Ce test a été écrit AVANT cette décision et attendait que FIXE « arrive » : impossible
  désormais. CE QUE LE TEST EXIGE : à la porte, chaque version de FIXE rend un refus dont la raison
  « preparation_du_jeu » est exactement `JUGER_UNE_FICHE.REFUS_UNIVERS_LISTE_DE_NOMS` (lu dans la porte, R-708) ; un
  verdict, ou un refus pour une AUTRE raison, est un MANQUE ; un refus jamais vu (porte non atteinte) interdit ARRIVÉ
  (NON JUGÉ). Sabotage qui doit mordre : « liste-de-noms-acceptee » (la copie de la porte accepte la liste de noms).
  LA FICHE À LISTE DE NOMS EST HORS PÉRIMÈTRE DU CIRCUIT, POUR LE MOMENT (A-1468, décision de Jean-Luc du Sam
  12-12-2026 à 18h58, puis « 1 » à 18h59). Ses mots : « En fait, c'est un cas particulier. Qui est en train de prendre
  l'ensemble de l'énergie qui représente peut-être 0,1% de l'ensemble et qui prend 100% des ressources. Donc ce que tu
  vas faire, c'est que ce cas particulier, on le traitera dans un second temps, car ce n'est pas du tout le cas
  passant. Donc tu le mets en backlog, tu le mets en auto-portant total, qu'on puisse comprendre les tenants, les
  aboutissants, et du coup, cela veut dire que aujourd'hui, le circuit ne sera pas prêt […] le circuit aujourd'hui ne
  sera pas pour le moment traité ce type de liste d'actions ». CE QUI ÉTAIT EN CAUSE : le refus de FIXE à la
  MOULINETTE (garde M du juge, `JUGE_DES_STRATEGIES.garde_composition`, appelée au calibrage de JOUER : « REFUSEE
  (garde M, regard unique) : 53516 seance(s) x societe(s) sortie(s) invisibles a l'univers… », passage GitHub
  48910915769) ne vient PAS de la règle d'A-1376 (qui porte sur l'examen final) mais de la garde M du superviseur R-759
  du 14-11-2026 ② : les 37 sociétés sorties du CAC 40 entre 2000-01-03 et 2018-09-13 qu'une liste de 5 noms ne voit
  jamais (biais du survivant). CE QUE LE TEST EN FAIT : un manque d'une fiche à liste de noms (maillon « <x> · <fiche> »)
  est affiché « HORS PÉRIMÈTRE (non compté) » et sort du compte — dans la passe 1 (garde M) comme dans la passe
  DERRIÈRE (« REFUS ④ : le juge a échoué ») ; la fiche est la même PROPRIÉTÉ que `listes_de_noms`, jamais un nom écrit.
  RESTENT COMPTÉS : les manques sans fiche (grille du juge : P-BANC, E5-K ; programmes du soir), ceux des fiches
  « composition du jour », et le contrôle de la règle d'A-1376 à la porte (un juge qui ACCEPTERAIT la liste de noms
  serait un défaut du circuit, pas de la fiche : sabotage « liste-de-noms-acceptee »). Sabotage qui doit mordre :
  « fixe-comptee » (la fiche à liste de noms est comptée à nouveau). Cas court : --cas-hors-perimetre.
⑨ CE QUI CLOCHE — ① La validation des réglages de ⓪ (« Jean-Luc le JJ-MM-AAAA ») et la promotion en QA sont ÉCRITES
  PAR L'ÉPREUVE dans le dépôt jetable : ce sont les deux gestes de décision que le circuit attend de Jean-Luc ; ils ne
  valent décision de rien. ② La collecte ABC, la publication au dépôt public et la météo (réseau) ne sont pas jouées :
  le soir tourne sur les cours de main tels quels. ③ Le détail de chaque manque est la DERNIÈRE ligne parlante de la
  sortie du programme (300 signes) : un programme qui dit sa cause ailleurs est cité incomplètement ; la sortie entière
  reste sous le dossier temporaire avec --garder. ④ Le lieu (« fichier:fonction ») est relu dans la sortie quand le
  programme le nomme, sinon c'est le programme lancé. ⑤ Une seule fiche, un seul jeu de réglages : la couverture des
  formes de fiches est celle de l'épreuve par propriétés, pas celle-ci. ⑥ Étage 6 et surveillance en direct : hors du
  test (phase 2, A-1372) ; leurs lignes de grille ne retiennent aucun verdict.
⑩ EFFET — Écrit sous un dossier temporaire (sous /dev/shm s'il existe), effacé à la fin sauf --garder ; affiche.
⑪ TERMINAISON — Chaque programme lancé est borné (DELAIS) ; un délai dépassé est un MANQUE « délai dépassé ». Le test
  rend la main. [sort: oui — code]
"""
import csv
import datetime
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
ICI = os.path.abspath(__file__)
sys.path.insert(0, os.path.join(os.path.dirname(ICI), "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL  # noqa: E402 — LA saisie des fiches factices (R-708)
# LE CHEMIN DU REGISTRE DES STRATÉGIES SE LIT AU CONTRAT, jamais recopié ici (R-708 : deux écritures d'une même chose
# divergent toujours ; garde-fou G1 de tests/EPREUVES_DU_REGISTRE_DES_STRATEGIES_Jeu_05-11-2026.py, réparé le
# 21-12-2026). Le contrat du dépôt de cette épreuve est chargé sous un nom propre, sans toucher sys.path ni
# sys.modules : un `import CONTRATS_DES_FICHIERS` fait plus loin depuis une copie reste celui de la copie.
import importlib.util as _iu_du_registre  # noqa: E402
_spec_du_registre = _iu_du_registre.spec_from_file_location("_contrat_du_registre", os.path.join(
    os.path.dirname(os.path.dirname(ICI)), "programmes", "CONTRATS_DES_FICHIERS.py"))
_contrat_du_registre = _iu_du_registre.module_from_spec(_spec_du_registre)
_spec_du_registre.loader.exec_module(_contrat_du_registre)
REGISTRE_DES_STRATEGIES = _contrat_du_registre.REGISTRE_DES_STRATEGIES     # « donnees/<nom du registre> »

PARIS = zoneinfo.ZoneInfo("Europe/Paris")
# LES STRATÉGIES NEUVES — deux fiches, jamais au registre de main, qui ne diffèrent QUE par l'univers : les deux formes
# que le contrat admet (CONTRAT_DE_STRATEGIE, case « univers ») — le mot « COMPOSITION DU JOUR » (A-780) et une liste
# fixe de mnémoniques. Une seule fiche cachait des manques : mesuré le 10-12-2026 à 09h43, la fiche « COMPOSITION DU
# JOUR » était refusée par la garde du soir AVANT le calibrage du détecteur, qui n'était donc jamais éprouvé.
FICHES = {"ARRIVEE-FACTICE-COMPO": "COMPOSITION DU JOUR", "ARRIVEE-FACTICE-FIXE": "AI,DG,MC,OR,SU",
          # LE TÉMOIN POSITIF (avis d'expert du 18-12-2026 §1, décision de Jean-Luc du 18-12-2026 à 13h14 : « 1 ») :
          # COMPO reste le témoin NÉGATIF (son tri vide est un arrêt motivé) ; le témoin « fort », retenu par MESURE
          # (passage GitHub 50293968664, tranche TemoinT1 : le tri retient au moins une version, aucun « NON ATTEINT »),
          # prouve que la porte du juge REND un verdict. Son signal lit l'avenir : jamais hors de ce test.
          # LE TÉMOIN PRESQUE PARFAIT remplace « fort » (décision de Jean-Luc du 19-12-2026 à 10h54, « 1 », sur l'avis
          # de l'expert : « remplacer la stratégie témoin par une presque parfaite, avec quelques pertes ») : au passage
          # GitHub 50399002899, « fort » avait 2 890 gagnantes et 0 perdante, la porte rendait « MESURE MANQUANTE kelly »
          # (« Kelly incalculable : 2890 gagnante(s), 0 perdante(s) ») — un témoin sans perte ne peut prouver aucun verdict.
          "ARRIVEE-TEMOIN-PRESQUE": "COMPOSITION DU JOUR"}
# LA MARQUE D'UNE FICHE À LISTE DE NOMS (A-1468, décision de Jean-Luc du 12-12-2026 à 18h58-18h59 : « ce cas
# particulier, on le traitera dans un second temps ») : ses manques sont affichés, jamais comptés (en-tête, ⑧)
HORS_PERIMETRE = "HORS PÉRIMÈTRE — liste de noms, décision de Jean-Luc du 12-12-2026, A-1468"
ESSAI = "E01"
# LES CANDIDATS TÉMOINS POSITIFS (avis d'expert du 18-12-2026 §1.6, décision de Jean-Luc du 18-12-2026 à 13h14 : « 1 ») :
# une fiche « composition du jour » dont le signal lit l'avenir. Joués sur GitHub par --temoin=<nom>, avec
# --maillons=entree,moulinette --sans-derriere, pour MESURER lequel le tri retient ; le retenu devient la fiche témoin.
# Le 3e élément est la PROPRIÉTÉ du signal : « lit l'avenir ». Une fiche dont le signal lit l'avenir n'est pas jouée au
# soir (option 1 de Jean-Luc du 18-12-2026 à 14h05 : « Oui, option 1 ») : le soir recalibre chaque module sur une série
# coupée au jour du repère, et un signal qui lit le lendemain ne signale jamais la dernière séance (superviseur R-759 du
# 18-12-2026, D1 : 0 repère retrouvé sur 20). Le témoin prouve le VERDICT ; le soir est prouvé par les autres fiches.
TEMOINS = {
    "objectif": ("signaux_oracle_objectif", {"hausse": 0.04, "baisse": 0.025, "horizon": 20}, "lit l\'avenir"),   # TP/SL/horizon du modèle
    "fort": ("signaux_oracle_objectif", {"hausse": 0.08, "baisse": 0.01, "horizon": 10}, "lit l\'avenir"),
    "large": ("signaux_oracle_objectif", {"hausse": 0.06, "baisse": 0.04, "horizon": 20}, "lit l\'avenir"),
    "court": ("signaux_oracle_objectif", {"hausse": 0.04, "baisse": 0.025, "horizon": 5}, "lit l\'avenir"),
    "tresfort": ("signaux_oracle_objectif", {"hausse": 0.12, "baisse": 0.01, "horizon": 20}, "lit l\'avenir"),
    "doux": ("signaux_oracle_objectif", {"hausse": 0.03, "baisse": 0.03, "horizon": 20}, "lit l\'avenir"),
    # LE RETENU (décision de Jean-Luc du 19-12-2026 à 10h54, « 1 ») : les gagnantes de « fort », plus AU PLUS une
    # perdante sûre pour neuf gagnantes (`erreur` = 10), choisie par une règle fixe, sans hasard. Mesure locale du
    # 19-12-2026 (figé des 20 ans, années d'examen, quatre versions tp 4 · sl 2,5 / sans stop · horizon 20 / aucune) :
    # 3 260 gagnantes, 426 perdantes, Kelly de 0,26 à 0,81 — calculable dans les quatre versions.
    "presque": ("signaux_oracle_presque_parfait", {"hausse": 0.08, "baisse": 0.01, "horizon": 10, "erreur": 10},
                "lit l\'avenir"),
}
MODELE = "IND-001-RETEST"                 # la VRAIE ligne du registre qui sert de modèle à la fiche (R-732)
MODULE = "programmes/MODULE_SIGNAL_FACTICE_DU_TEST_D_ARRIVEE.py"
FONCTION = "signaux_baisse_de_la_veille"
REGLAGES = {"baisse": 0.04}
# Période, conception et examen : ceux d'IND-001-RETEST (sa fiche et sa déclaration au 06-12-2026), la seule vraie
# stratégie déclarée — JOUER refuse une fiche qui ne couvre pas les 20 ans (mesuré le 10-12-2026 à 09h42 avec une fiche
# finie au 2023-12-29 : « FICHE QUI NE COUVRE PAS LES 20 ANS », JOUER_LES_VERSIONS.fiche_couvre_le_fichier).
CONCEPTION = "2000-01-03..2018-10-14"
EXAMEN = "2018-10-15..2023-12-29"
ENCH = "programmes/ENCHAINER_LA_MOULINETTE.py"
DELAIS = {"court": 600, "moulinette": 1800, "jouer": 3600, "juge": 1800, "soir": 900}
MAILLONS = ("entree", "moulinette", "juge", "soir")
# L'EXCEPTION DITE (A-835) : hors de GitHub, l'étape « jouer » de l'enchaîneur exige une raison écrite. Le NOM de la
# variable est lu dans l'enchaîneur (`VARIABLE_D_EXCEPTION`), jamais recopié (R-708). Ce n'est pas une variable de
# dépôt fabriqué : c'est la règle des calculs locaux, la même pour toute stratégie.
# Depuis A-1696 (30-12-2026), c'est un accord au BACKLOG officiel ; l'épreuve en fabrique un, factice, pour ses fiches factices.
ACCORD_HORS_GITHUB = []

TEXTE_DU_MODULE = '''"""MODULE_SIGNAL_FACTICE_DU_TEST_D_ARRIVEE.py — écrit par le test d'arrivée (A-1372), dans une copie jetable seulement.
EN ESSAI · module de signal · Rôle : un signal factice neuf, « acheter le lendemain d'une baisse de la veille ».
Quand l'appeler : jamais directement ; la fiche ARRIVEE-FACTICE le nomme, le juge et le soir le jouent.
SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.
① RÔLE — Un signal neuf, jamais joué, pour éprouver le circuit. ② CONTEXTE D'APPEL — `signal_de_la_fiche` du juge.
③ ENTRÉE — Voir la fonction. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — deux fonctions. [rend: 2]
⑥ TRAITEMENT — Voir la fonction. ⑦ UNITÉ — fraction. ⑧ POURQUOI — A-1372. ⑨ CE QUI CLOCHE — signal sans talent voulu.
⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
"""


def signaux_baisse_de_la_veille(ohlcv, baisse):
    """Rend les séances dont la clôture a baissé d'au moins `baisse` sur la veille, pour UNE valeur.
    ① RÔLE — le signal. ② CONTEXTE D'APPEL — le juge, le soir. ③ ENTRÉE — ohlcv (séances triées, `close`), baisse
    (fraction > 0). ④ CONDITIONS D'ENTRÉE — baisse dans ]0, 1[. ⑤ SORTIE — UNE valeur : [{"i": rang}]. [rend: 1]
    ⑥ TRAITEMENT — comparer chaque clôture à la précédente. ⑦ UNITÉ — fraction. ⑧ POURQUOI — A-1372.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — boucle bornée. [sort: non]"""
    if isinstance(baisse, bool) or not isinstance(baisse, (int, float)) or not 0 < baisse < 1:
        raise ValueError("signaux_baisse_de_la_veille : baisse dans ]0, 1[ (lu %r)" % (baisse,))
    out = []
    for i in range(1, len(ohlcv)):
        a, b = float(ohlcv[i - 1]["close"]), float(ohlcv[i]["close"])
        if a > 0 and b <= a * (1 - baisse):
            out.append({"i": i})
    return out


def memoire_signaux_baisse_de_la_veille(baisse):
    """Rend la mémoire du signal : deux séances (la veille et le jour). ① RÔLE — la mémoire déclarée. ② CONTEXTE
    D'APPEL — l'épreuve d'arrivée des signaux. ③ ENTRÉE — baisse. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 2.
    [rend: 1] ⑥ TRAITEMENT — —. ⑦ UNITÉ — séances. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    return 2


def signaux_oracle_objectif(ohlcv, hausse, baisse, horizon):
    """TÉMOIN POSITIF (avis d'expert du 18-12-2026, décision de Jean-Luc du 18-12-2026 à 13h14 : « 1 ») : signal QUI
    LIT L'AVENIR, pour forcer le chemin heureux jusqu'à la porte du juge. Rend les séances i où, en entrant à
    l'ouverture de i+1, le plus haut atteint +`hausse` avant que le plus bas touche -`baisse`, dans `horizon` séances.
    ① RÔLE — le témoin positif du test d'arrivée. ② CONTEXTE D'APPEL — le juge, la moulinette. ③ ENTRÉE — ohlcv
    (séances triées : open, high, low), hausse, baisse (fractions), horizon (séances). ④ CONDITIONS D'ENTRÉE — hausse
    et baisse dans ]0, 1[, horizon entier ≥ 1. ⑤ SORTIE — UNE valeur : [{"i": rang}]. [rend: 1] ⑥ TRAITEMENT — pour
    chaque séance, parcours des séances suivantes ; une séance qui touche les deux bornes compte comme une perte
    (convention pessimiste). ⑦ UNITÉ — fraction, séances. ⑧ POURQUOI — sans fiche qui passe le tri, le test ne peut
    jamais prouver que la porte rend un verdict (avis d'expert, §1). ⑨ CE QUI CLOCHE — triche voulue : ne jamais
    l'employer hors du test. ⑩ EFFET — Aucun. ⑪ TERMINAISON — boucles bornées. [sort: non]"""
    for nom, x in (("hausse", hausse), ("baisse", baisse)):
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not 0 < x < 1:
            raise ValueError("signaux_oracle_objectif : %s dans ]0, 1[ (lu %r)" % (nom, x))
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1:
        raise ValueError("signaux_oracle_objectif : horizon entier ≥ 1 (lu %r)" % (horizon,))
    out = []
    for i in range(len(ohlcv) - 1):
        o = float(ohlcv[i + 1]["open"])
        if o <= 0:
            continue
        for j in range(i + 1, min(len(ohlcv), i + 1 + horizon)):
            if float(ohlcv[j]["low"]) <= o * (1 - baisse):
                break
            if float(ohlcv[j]["high"]) >= o * (1 + hausse):
                out.append({"i": i})
                break
    return out


def signaux_oracle_presque_parfait(ohlcv, hausse, baisse, horizon, erreur):
    """TÉMOIN POSITIF PRESQUE PARFAIT (décision de Jean-Luc du 19-12-2026 à 10h54, « 1 », en réponse à : « Installer
    maintenant, puis remplacer la stratégie témoin par une presque parfaite, avec quelques pertes, dans une petite
    livraison suivante (avis de l'expert) ») : signal QUI LIT L'AVENIR, avec des pertes voulues.
    ① RÔLE — le témoin positif du test d'arrivée : très gagnant, mais pas sans perte. ② CONTEXTE D'APPEL — le juge, la
    moulinette ; jamais le soir (option 1 de Jean-Luc du 18-12-2026 à 14h05). ③ ENTRÉE — ohlcv (séances triées : open,
    high, low), hausse, baisse (fractions), horizon (séances), erreur (entier : une perdante pour `erreur` - 1
    gagnantes au plus). ④ CONDITIONS D'ENTRÉE — hausse et baisse dans ]0, 1[, horizon entier ≥ 1, erreur entier ≥ 2.
    ⑤ SORTIE — UNE valeur : [{"i": rang}]. [rend: 1]
    ⑥ TRAITEMENT — en parcourant les séances dans l'ordre : ① GAGNANTE (la règle de `signaux_oracle_objectif`, la
    même) : en entrant à l'ouverture o de i+1, le plus haut atteint o × (1 + hausse) avant que le plus bas touche
    o × (1 - baisse), dans `horizon` séances → toujours rendue. ② PERDANTE SÛRE : le plus haut de i+1 reste sous
    o × (1 + baisse), et AUCUNE séance après i+1, jusqu'à la fin de la série reçue, ne dépasse o → rendue seulement
    si le nombre de perdantes déjà rendues est inférieur à (gagnantes déjà rendues) ÷ (erreur - 1), division
    entière. Exemple : erreur = 10, après 9 gagnantes, la première perdante sûre suivante est rendue, puis aucune
    autre avant la 18e gagnante. Aucun hasard : la même série rend toujours les mêmes séances.
    ⑦ UNITÉ — fraction, séances. ⑧ POURQUOI — au passage GitHub 50399002899, le témoin « fort » (gagnantes seules)
    avait 2 890 gagnantes et 0 perdante : Kelly ne se calcule pas sans perte (`JUGER_UNE_FICHE._kelly`), la porte
    rendait « MESURE MANQUANTE kelly », et le test ne pouvait pas prouver qu'elle rend un verdict. Une perdante
    « sûre » perd dans TOUTE version : l'objectif ne peut pas être touché le jour d'entrée si baisse < objectif de
    la version, puis le cours ne repasse jamais au-dessus de l'entrée — une sortie au stop, à l'horizon ou au dernier
    cours (position non terminée, A-1154) rend un gain brut ≤ 0, donc un gain net < 0 une fois les frais payés. Sans
    cela, une version « sans stop, sans horizon » n'aurait encore aucune perte.
    ⑨ CE QUI CLOCHE — triche voulue : ne jamais l'employer hors du test. La part des perdantes est un PLAFOND, pas une
    cible : une valeur qui ne baisse jamais pour de bon n'en a aucune (mesuré : 426 sur 3 686 signaux des années
    d'examen, 11,6 %, le plafond étant compté depuis le début de la série). « Perdante sûre » suppose que la version
    a un objectif au-dessus de `baisse` (vrai pour le modèle : 4 % contre 1 %).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — boucles bornées. [sort: non]"""
    for nom, x in (("hausse", hausse), ("baisse", baisse)):
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not 0 < x < 1:
            raise ValueError("signaux_oracle_presque_parfait : %s dans ]0, 1[ (lu %r)" % (nom, x))
    for nom, x, bas in (("horizon", horizon, 1), ("erreur", erreur, 2)):
        if isinstance(x, bool) or not isinstance(x, int) or x < bas:
            raise ValueError("signaux_oracle_presque_parfait : %s entier ≥ %d (lu %r)" % (nom, bas, x))
    n = len(ohlcv)
    hauts = [float(s["high"]) for s in ohlcv]
    plus_haut_apres = [0.0] * (n + 1)              # plus_haut_apres[j] : le plus haut des séances j..n-1
    for j in range(n - 1, -1, -1):
        plus_haut_apres[j] = max(hauts[j], plus_haut_apres[j + 1])
    out, gagnantes, perdantes = [], 0, 0
    for i in range(n - 1):
        o = float(ohlcv[i + 1]["open"])
        if o <= 0:
            continue
        gagne = False
        for j in range(i + 1, min(n, i + 1 + horizon)):
            if float(ohlcv[j]["low"]) <= o * (1 - baisse):
                break
            if hauts[j] >= o * (1 + hausse):
                gagne = True
                break
        if gagne:
            out.append({"i": i})
            gagnantes += 1
        elif hauts[i + 1] < o * (1 + baisse) and plus_haut_apres[i + 2] < o and perdantes < gagnantes // (erreur - 1):
            out.append({"i": i})
            perdantes += 1
    return out


def memoire_signaux_oracle_presque_parfait(hausse, baisse, horizon, erreur):
    """Rend la mémoire du signal : une séance (il ne regarde pas le passé). ① RÔLE — la mémoire déclarée.
    ② CONTEXTE D'APPEL — l'épreuve d'arrivée des signaux. ③ ENTRÉE — les réglages. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — —. ⑦ UNITÉ — séances. ⑧ POURQUOI — décision de Jean-Luc du
    19-12-2026 à 10h54. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return 1


def memoire_signaux_oracle_objectif(hausse, baisse, horizon):
    """Rend la mémoire du signal : une séance (il ne regarde pas le passé). ① RÔLE — la mémoire déclarée.
    ② CONTEXTE D'APPEL — l'épreuve d'arrivée des signaux. ③ ENTRÉE — les réglages. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — —. ⑦ UNITÉ — séances. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return 1
'''

# LES SABOTAGES DU CALIBRAGE (R-731) — posés dans le dépôt jetable AVANT la déclaration (sinon l'empreinte du code jugé
# changerait après elle), jamais au dépôt. « attendu » : la ligne de manque qui doit APPARAÎTRE (direct) ou DISPARAÎTRE
# (inverse : le manque connu levé sur la copie, le test doit cesser de le compter). Un motif, pas un compte.
SABOTAGES = {
    # DIRECT (avis d'expert du 18-12-2026 §2.2) : le calibrage joué dans la copie est posé ROUGE → E5-K doit APPARAÎTRE
    "calibrage-rouge": {"sens": "apparait", "motif": r"^MANQUE juge.*E5-K-CALIBRAGE-VERT"},
    # DIRECT : le calibrage n'est pas rejoué après le commit J1PREP (il reste sur la pointe voisine) → E5-K doit APPARAÎTRE
    "pointe-voisine": {"sens": "apparait", "motif": r"^MANQUE juge · \S+ : porte R-505.*E5-K-CALIBRAGE-VERT"},
    # DIRECT : la fiche perd son objectif → le contrat la refuse à l'entrée ; le test doit le dire (MANQUE entrée)
    "fiche-sans-objectif": {"sens": "apparait", "motif": r"^MANQUE entrée · \S+ : contrat"},
    # DIRECT : le module ne se déclare plus module de signal → refus nommé à l'entrée
    "module-non-declare": {"sens": "apparait", "motif": r"^MANQUE entrée · \S+ : contrat.*module de signal"},
    # INVERSE : le garde-fou de la grille ne retient plus P-BANC ni E5-K-CALIBRAGE-VERT → ces deux manques disparaissent
    "inverse-grille-sans-pbanc-e5k": {"sens": "disparait", "geste": "grille", "maillon": "juge", "motif": r"^MANQUE juge : .*(P-BANC|E5-K-CALIBRAGE-VERT)"},
    # INVERSE : chaque fiche factice inscrite aux tables de décision de la garde M → le refus de JOUER disparaît
    "inverse-garde-m": {"sens": "disparait", "geste": "garde-m", "maillon": "moulinette",
                        "motif": r"^MANQUE moulinette · \S+ : jouer, code 1 : ARRÊT : le juge des stratégies ne se calibre"},
    # INVERSE : un étalon du module factice est écrit dans DETECTER_LES_SIGNAUX_GITHUB.ETALONS de la copie → le manque
    # « CALIBRAGE IMPOSSIBLE » du soir disparaît
    "inverse-etalon-du-soir": {"sens": "disparait", "geste": "etalon", "maillon": "soir", "motif": r"^MANQUE soir · \S+ : .*CALIBRAGE IMPOSSIBLE"},
    # DIRECT (A-1376, R-516) : la porte de la copie ACCEPTE la liste de noms (le refus par règle est retiré de
    # `JUGER_UNE_FICHE._preparer_le_jeu`) ; le geste « garde-m » lève le refus de la moulinette (le n° 2, autre règle)
    # pour que la fiche à liste de noms ATTEIGNE la porte ; seules les fiches à liste de noms sont jouées (la fiche
    # « composition du jour » n'apprend rien ici et coûte ≈ 1 300 s de JOUER). Le test doit compter un MANQUE : la
    # fiche n'est plus refusée par la règle d'A-1376.
    "liste-de-noms-acceptee": {"sens": "apparait", "gestes": ("garde-m", "liste-acceptee"), "listes_seules": True,
                               "motif": r"^MANQUE juge · \S+ : porte R-505, \S+ : ATTENDUE REFUSÉE PAR LA RÈGLE D'A-1376"},
    # DIRECT (A-1468) : la fiche à liste de noms n'est plus mise hors périmètre (`fiches_hors_perimetre` rend vide) →
    # son refus à la moulinette (garde M) redevient un MANQUE compté ; le test doit le voir. Aucun geste sur le code :
    # le sabotage porte sur le TRI du test lui-même. Le contrôle de la porte (« porte R-505 ») est exclu du motif : il
    # est compté dans tous les cas. Joué aussi en cas court : --cas-hors-perimetre --sabotage=fixe-comptee.
    "fixe-comptee": {"sens": "apparait", "compter_les_listes": True, "listes_seules": True,
                     "motif": r"^MANQUE \S+ · ARRIVEE-FACTICE-FIXE : (?!porte R-505)"},
}


class NonJuge(Exception):
    """Le test lui-même ne peut pas tourner (R-734) : code 2. ① RÔLE — distinguer une panne du test d'un manque du
    circuit. ② CONTEXTE D'APPEL — levée par les gestes du test. ③ ENTRÉE — le motif. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — —. ⑥ TRAITEMENT — —. ⑦ UNITÉ — —. ⑧ POURQUOI — R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —.
    ⑪ TERMINAISON — —. [sort: non]"""


class Releve:
    """Le relevé du test : manques, maillons non atteints, non joués, trop longs ici (à jouer sur GitHub), notes.
    ① RÔLE — l'unique endroit où un maillon se range. ② CONTEXTE D'APPEL — chaque maillon. ③ ENTRÉE — —.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — —. ⑥ TRAITEMENT — listes. ⑦ UNITÉ — —. ⑧ POURQUOI — une ligne par manque,
    dans l'ordre où le circuit les rencontre. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — —. [sort: non]"""

    def __init__(self):
        """Initialise les cinq listes. ① RÔLE — —. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — —. ④ CONDITIONS
        D'ENTRÉE — —. ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — —. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —.
        ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
        self.manques, self.non_atteints, self.non_joues, self.notes, self.trop_longs = [], [], [], [], []
        self.verdicts = []          # les versions qui ont reçu un VERDICT de la porte R-505
        self.maillons = list(MAILLONS)
        # A-1376 (R-516) : les fiches à liste de noms, dont le refus par règle à la porte est ATTENDU (`un_passage`),
        # et celles dont ce refus a été VU avec le bon message (`maillon_juge`) ; `afficher` exige le second pour
        # chacune des premières avant de dire ARRIVÉ
        self.attendues_refusees, self.refus_a1376_vus = set(), set()
        # A-1468 : les fiches HORS PÉRIMÈTRE (listes de noms, `fiches_hors_perimetre`) et leurs manques NON COMPTÉS
        self.hors_perimetre, self.manques_hors_perimetre = set(), []

    def manque(self, maillon, quoi, ou, regle=False):
        """Ajoute un manque, compté — ou non compté si sa fiche est hors périmètre (A-1468).
        ① RÔLE — la ligne « MANQUE ». ② CONTEXTE D'APPEL — les maillons. ③ ENTRÉE — le maillon
        (entrée, moulinette, juge, soir, éventuellement suivi de « · <fiche> »), ce qui refuse (mot pour mot), le lieu ;
        `regle` vrai pour le contrôle d'une règle du circuit (la porte d'A-1376), compté même pour une fiche hors
        périmètre. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — blancs réduits, 300 signes
        au plus ; la fiche lue après « · » dans le maillon ; si elle est dans `hors_perimetre` et que `regle` est faux,
        la ligne va dans `manques_hors_perimetre`, sinon dans `manques`. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1372 ; A-1468 :
        décision de Jean-Luc du 12-12-2026 à 18h58-18h59, la liste de noms est traitée « dans un second temps ».
        ⑨ CE QUI CLOCHE — un texte plus long est coupé (⑨ ③ de l'en-tête) ; un manque SANS fiche dans son maillon
        (grille, programme du soir) reste compté même s'il ne tombe qu'à cause d'une liste de noms. ⑩ EFFET — ajoute.
        ⑪ TERMINAISON — rend la main. [sort: non]"""
        quoi = re.sub(r"\s+", " ", str(quoi)).strip()[:300]
        ligne = "MANQUE %s : %s — %s" % (maillon, quoi, ou)
        fiche = maillon.split(" · ", 1)[1].strip() if " · " in maillon else ""
        liste = self.manques_hors_perimetre if (fiche in self.hors_perimetre and not regle) else self.manques
        if ligne not in liste:
            liste.append(ligne)


def maintenant():
    """Rend l'heure de Paris, « HHhMM:SS ». ① RÔLE — horodater l'avancement. ② CONTEXTE D'APPEL — `dire`.
    ③ ENTRÉE — —. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — horloge. ⑦ UNITÉ — heure.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return datetime.datetime.now(PARIS).strftime("%Hh%M:%S")


def dire(texte):
    """Affiche une ligne d'avancement, horodatée, sur la sortie d'erreur. ① RÔLE — montrer que le test avance.
    ② CONTEXTE D'APPEL — partout. ③ ENTRÉE — le texte. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune. [rend: 0]
    ⑥ TRAITEMENT — print. ⑦ UNITÉ — —. ⑧ POURQUOI — la sortie standard ne porte que le relevé. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — écrit sur stderr. ⑪ TERMINAISON — rend la main. [sort: non]"""
    print("[%s] %s" % (maintenant(), texte), file=sys.stderr, flush=True)


def environnement(racine):
    """Rend l'environnement des programmes lancés : sans GITHUB_*, DEPOT_*, sans la variable d'étalonnage, avec
    l'exception dite hors GitHub.
    ① RÔLE — garantir qu'aucun étalon désigné ni aucun jeton ne passe. ② CONTEXTE D'APPEL — `lancer`.
    ③ ENTRÉE — la racine jetable (pour lire les deux noms de variable dans SES programmes). ④ CONDITIONS D'ENTRÉE —
    programmes/CONTRATS_DES_FICHIERS.py et ENCHAINER_LA_MOULINETTE.py lisibles. ⑤ SORTIE — UNE valeur : dict.
    [rend: 1] ⑥ TRAITEMENT — lire `VARIABLE_D_ETALONNAGE` (contrat) et `VARIABLE_D_EXCEPTION` (enchaîneur) par motif ;
    filtrer. ⑦ UNITÉ — —. ⑧ POURQUOI — A-1372 : aucune variable réservée aux dépôts fabriqués ; A-835 pour l'exception.
    ⑨ CE QUI CLOCHE — un nom introuvable lève NonJuge (R-734). ⑩ EFFET — —. ⑪ TERMINAISON — rend la main ou lève.
    [sort: non]"""
    def lire(rel, nom):
        """Lit `NOM = "VALEUR"` dans un programme. ① RÔLE — R-708. ② CONTEXTE D'APPEL — `environnement`. ③ ENTRÉE —
        chemin relatif, nom. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — motif.
        ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — lève NonJuge. [sort: non]"""
        m = re.search(r'^%s = "([A-Z_]+)"' % nom, open(os.path.join(racine, rel), encoding="utf-8").read(), re.M)
        if not m:
            raise NonJuge("%s introuvable dans %s" % (nom, rel))
        return m.group(1)
    etal = lire("programmes/CONTRATS_DES_FICHIERS.py", "VARIABLE_D_ETALONNAGE")
    exc = lire(ENCH, "VARIABLE_D_EXCEPTION")
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GITHUB_", "DEPOT_", "GIT_")) and k not in (etal, "GH_TOKEN", "PHRASE", "PYTHONPATH")}
    if not ACCORD_HORS_GITHUB:
        ACCORD_HORS_GITHUB.append(OUTIL.accord_hors_github([(i, ESSAI) for i in FICHES]))
    env[exc] = ACCORD_HORS_GITHUB[0]
    return env


def lancer(racine, sorties, nom, args, delai):
    """Lance `python3 -B <args>` dans `racine` ; rend (code, texte) et garde la sortie dans `sorties/<nom>.txt`.
    ① RÔLE — le seul chemin par lequel le test lance un programme du circuit. ② CONTEXTE D'APPEL — les maillons.
    ③ ENTRÉE — racine, dossier des sorties, nom du geste, arguments, délai (s). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — DEUX valeurs : le code (124 au délai), le texte. [rend: 2] ⑥ TRAITEMENT — subprocess. ⑦ UNITÉ — s.
    ⑧ POURQUOI — chaque programme en processus neuf, comme au circuit. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du
    programme ; écrit la sortie. ⑪ TERMINAISON — dans le délai. [sort: non]"""
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, "-B"] + list(args), cwd=racine, capture_output=True, text=True,
                           timeout=delai, env=environnement(racine))
        code, texte = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired as e:
        code, texte = 124, "DÉLAI DÉPASSÉ (%d s) : %s" % (delai, str(e)[-300:])
    os.makedirs(sorties, exist_ok=True)
    with open(os.path.join(sorties, re.sub(r"[^\w.-]+", "_", nom) + ".txt"), "w", encoding="utf-8") as f:
        f.write("code %d en %.0f s\n%s" % (code, time.time() - t0, texte))
    dire("%s : code %d (%.0f s)" % (nom, code, time.time() - t0))
    return code, texte


def git(d, *a):
    """Lance git dans `d` sous une identité passée en option ; rend (code, texte). ① RÔLE — un geste git.
    ② CONTEXTE D'APPEL — partout. ③ ENTRÉE — dossier, arguments. ④ CONDITIONS D'ENTRÉE — git. ⑤ SORTIE — DEUX valeurs.
    [rend: 2] ⑥ TRAITEMENT — subprocess, 600 s. ⑦ UNITÉ — —. ⑧ POURQUOI — aucune configuration écrite hors du dépôt
    jetable. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de git. ⑪ TERMINAISON — borné. [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "GIT_"))}
    p = subprocess.run(["git", "-c", "user.name=test-d-arrivee", "-c", "user.email=test@invalid", "-c",
                        "commit.gpgsign=false", "-C", d] + list(a), capture_output=True, text=True, timeout=600, env=env)
    return p.returncode, (p.stdout + p.stderr).strip()


def pousser(D, message):
    """Commite tout et pousse sur main du dépôt jetable ; lève NonJuge sur un échec. ① RÔLE — main propre et poussé
    (la porte R-505 l'exige). ② CONTEXTE D'APPEL — les maillons. ③ ENTRÉE — dépôt, message. ④ CONDITIONS D'ENTRÉE —
    origin local. ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — add, commit, push, fetch. ⑦ UNITÉ — —. ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — un commit. ⑪ TERMINAISON — rend la main ou lève. [sort: non]"""
    for a in (("add", "-A"), ("commit", "-q", "--allow-empty", "-m", message), ("push", "-q", "origin", "main"),
              ("fetch", "-q", "origin")):
        code, dit = git(D, *a)
        if code:
            raise NonJuge("git %s : %s" % (a[0], dit[-300:]))


def derniere_ligne_parlante(texte):
    """Rend la ligne qui dit la cause : la dernière portant un mot de refus, sinon la dernière non vide.
    ① RÔLE — citer « mot pour mot ». ② CONTEXTE D'APPEL — `ranger`. ③ ENTRÉE — la sortie d'un programme.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : texte. [rend: 1] ⑥ TRAITEMENT — chercher, de la fin, une ligne
    portant ARRÊT, refus (toutes casses), CODE n, IMPOSSIBLE, ÉCHEC, Error, MANQUE, ⛔, ::error:: ou NON JUGEABLE ;
    sinon la dernière non vide.
    ⑦ UNITÉ — —. ⑧ POURQUOI — la cause est presque toujours dite ainsi par les programmes du circuit. ⑨ CE QUI
    CLOCHE — ⑨ ③ de l'en-tête. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    lignes = [l.strip() for l in texte.splitlines() if l.strip()]
    for l in reversed(lignes):
        if re.search(r"ARRÊT|REFUS|Refus|refus|CODE \d|IMPOSSIBLE|ÉCHEC|ECHEC|Error|MANQUE|⛔|::error::|NON JUGEABLE", l):
            return l
    return lignes[-1] if lignes else "(aucune sortie)"


def lieu(texte, programme):
    """Rend « fichier:ligne » du dernier cadre d'une trace Python sous programmes/, sinon le programme lancé.
    ① RÔLE — nommer où ça refuse. ② CONTEXTE D'APPEL — `ranger`. ③ ENTRÉE — sortie, programme. ④ CONDITIONS
    D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — motif « File ".../programmes/X.py", line N, in f ».
    ⑦ UNITÉ — —. ⑧ POURQUOI — ⑨ ④ de l'en-tête. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    cadres = re.findall(r'File "[^"]*?/((?:programmes|tests)/[^"]+\.py)", line (\d+), in (\w+)', texte)
    if cadres:
        f, n, fn = cadres[-1]
        return "%s:%s (%s)" % (f, fn, n)
    return programme


def fabriquer_le_depot(source, base, gestes):
    """Copie main dans un dépôt jetable D avec un « origin » nu local ; pose le sabotage ; rend D.
    ① RÔLE — un dépôt qui EST main, jamais le vrai. ② CONTEXTE D'APPEL — `un_passage`. ③ ENTRÉE — la racine
    source, le dossier temporaire, l'ensemble des gestes sur le code (`poser_les_gestes_du_code`, vide sans). ④ CONDITIONS D'ENTRÉE — la source est un dépôt git (worktree
    admis), ou une copie sans .git (GitHub, A-1378). ⑤ SORTIE — UNE valeur : le chemin de D. [rend: 1] ⑥ TRAITEMENT — `git archive HEAD` → D,
    ou, si la source n'a pas de .git, sa copie entière sans .git ; les gestes ;
    git init, un commit, un clone nu « origin ». ⑦ UNITÉ — —. ⑧ POURQUOI — la porte R-505 lit
    origin/main et le dernier commit ; la moulinette refuse un dépôt (A-861) : elle tournera sur une copie sans .git.
    ⑨ CE QUI CLOCHE — HEAD de la source, pas son arbre de travail : un changement non commité n'est pas éprouvé ;
    sans .git, c'est au contraire l'arbre tel quel (fichiers non suivis compris) qui est copié.
    ⑩ EFFET — écrit sous `base`. ⑪ TERMINAISON — rend la main ou lève NonJuge. [sort: non]"""
    D = os.path.join(base, "depot")
    os.makedirs(D)
    # LA SOURCE SANS .git (A-1378, 10-12-2026) : sur GitHub, le circuit des épreuves longues joue une COPIE SANS .git
    # (le pas « Copie jouee, sans .git » de programmes/FABRIQUER_LE_CIRCUIT_PUBLIC.py, SERIES_COPIE) ; « git archive » y
    # tombait et le test rendait NON JUGÉ à chaque passage — même cause que les rouges D2 et K1-K3 de SoirSansLigne au
    # passage 48555721947. La propriété, pas le lieu : une source qui n'est pas un dépôt git est copiée telle quelle,
    # sans son éventuel .git ; une source git l'est par « git archive HEAD », comme avant.
    if os.path.exists(os.path.join(source, ".git")):
        a = subprocess.run("git -C %s archive HEAD | tar -x -C %s" % (shlex(source), shlex(D)), shell=True,
                           capture_output=True, text=True, timeout=900)
        erreur = a.stderr[-300:] if a.returncode else ""
    else:
        try:
            shutil.copytree(source, D, dirs_exist_ok=True, symlinks=True,
                            ignore=lambda d, noms: [".git"] if os.path.samefile(d, source) else [])
            erreur = ""
        except (OSError, shutil.Error) as e:
            erreur = str(e)[-300:]
    if erreur or not os.path.isfile(os.path.join(D, "programmes", "CONTRATS_DES_FICHIERS.py")):
        raise NonJuge("copie de main impossible : %s" % erreur)
    poser_les_gestes_du_code(D, gestes)
    # LE DÉPÔT COMMUN DE LA COPIE est son dépôt nu local (donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv, clé
    # « depot_des_regards ») : sans lui, la porte R-505 rend NON JUGEABLE toute version d'une copie (« une copie n'inscrit
    # ni ne lit les regards », mesuré le 10-12-2026 à 10h19) — c'est la protection du vrai registre des regards, pas un
    # manque : un regard ne s'inscrit JAMAIS au vrai dépôt depuis une épreuve (R-505 ③, le regard unique). Même geste
    # que l'épreuve J, appelé et non recopié (R-708).
    import importlib.util
    sp = importlib.util.spec_from_file_location("epreuve_j_du_test_d_arrivee", os.path.join(
        os.path.dirname(ICI), "EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py"))
    J = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(J)
    J.poser_le_depot_commun(D, os.path.join(base, "origin.git"))
    for a in (("init", "-q", "-b", "main"),):
        code, dit = git(D, *a)
        if code:
            raise NonJuge("git init : %s" % dit)
    code, dit = git(D, "add", "-A")
    code2, dit2 = git(D, "commit", "-q", "-m", "copie de main pour le test d'arrivée")
    if code or code2:
        raise NonJuge("premier commit : %s %s" % (dit[-200:], dit2[-200:]))
    nu = os.path.join(base, "origin.git")
    p = subprocess.run(["git", "clone", "-q", "--bare", D, nu], capture_output=True, text=True, timeout=900)
    if p.returncode:
        raise NonJuge("dépôt nu : %s" % p.stderr[-300:])
    for a in (("remote", "add", "origin", nu), ("fetch", "-q", "origin"),
              ("branch", "-q", "--set-upstream-to=origin/main", "main")):
        code, dit = git(D, *a)
        if code:
            raise NonJuge("git %s : %s" % (a[0], dit))
    return D


def shlex(x):
    """Rend `x` cité pour un shell. ① RÔLE — le tube git archive | tar. ② CONTEXTE D'APPEL — `fabriquer_le_depot`.
    ③ ENTRÉE — chemin. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — shlex.quote.
    ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import shlex as _s
    return _s.quote(x)


# LES GESTES SUR LE CODE DE LA COPIE — chacun LÈVE un manque connu, pour voir ce qu'il cache (passe « DERRIÈRE ») ou
# pour calibrer le test (sabotages inverses, R-731). Jamais au dépôt ; jamais comptés verts : un manque levé reste
# compté à la première passe. Le NOM d'un geste est celui du manque qu'il lève.
GESTES_DERRIERE = ("garde-m", "grille", "etalon")


def poser_les_gestes_du_code(D, gestes):
    """Pose, dans le CODE du dépôt jetable, les gestes qui lèvent des manques connus ; rien sans geste.
    ① RÔLE — voir derrière un manque (passe 2) et calibrer « passerait vert si ce manque disparaissait » (A-1372,
    consigne 3). ② CONTEXTE D'APPEL — `fabriquer_le_depot`, avant le premier commit (donc avant les déclarations et
    leur empreinte du code jugé). ③ ENTRÉE — D, l'ensemble des gestes. ④ CONDITIONS D'ENTRÉE — chaque texte visé existe
    UNE fois, sinon NonJuge. ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — « grille » : `_refus_de_la_grille` de la copie
    filtre les raisons (de la grille et, depuis le 10-12-2026, des portes du premier verdict) qui nomment P-BANC et
    E5-K-CALIBRAGE-VERT ; « etalon » : l'étalon du module factice est
    ajouté à `ETALONS` de la copie du détecteur — la valeur et la date sont MESURÉES sur les cours de la copie par le
    module lui-même (premier signal de VINCI en 2025, réglages des fiches) ; « garde-m » : chaque fiche factice est
    inscrite à la table de décision de la garde M du contrat de la copie pour l'univers borné (celle de la
    composition du jour est supprimée, A-1387 : le manque figé commun s'applique) ; « liste-acceptee » (sabotage
    direct « liste-de-noms-acceptee » seulement, jamais une passe DERRIÈRE) : le refus par règle d'une liste de noms
    (A-1376, R-516) est retiré de `_preparer_le_jeu` de la copie. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 : un contrôle qui
    reste rouge quand on retire ce qu'il dénonce ne
    prouve rien ; A-1372 : la liste complète, donc ce qu'un manque cache. ⑨ CE QUI CLOCHE — l'étalon mesuré par le
    module lui-même ne prouve que le branchement, pas la justesse du module (c'est un geste du TEST) ; « garde-m »
    écrit une « décision » factice : elle n'en est pas une. ⑩ EFFET — écrit la copie. ⑪ TERMINAISON — rend la main ou
    lève NonJuge. [sort: non]"""
    if "garde-m" in gestes:
        f = os.path.join(D, "programmes", "CONTRATS_DES_FICHIERS.py")
        t = open(f, encoding="utf-8").read()
        for avant, ajout in (("UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE = {}",
                              "UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE = {%s}" % ", ".join(
                                  "%r: 'GESTE DU TEST D ARRIVEE, passe DERRIERE : aucune decision'" % s for s in FICHES)),):
            # (10-12-2026, A-1387) la table des dérogations de la COMPOSITION DU JOUR est supprimée : une fiche
            # « composition du jour » passe par le manque figé commun (A-1382), sans geste
            if t.count(avant) != 1:
                raise NonJuge("geste garde-m non applicable : %r" % avant)
            t = t.replace(avant, ajout, 1)
        open(f, "w", encoding="utf-8").write(t)
    if "grille" in gestes:
        f = os.path.join(D, "programmes", "JUGER_UNE_FICHE.py")
        t = open(f, encoding="utf-8").read()
        # 10-12-2026 (A-1371 ①) : les deux lignes sont BRANCHÉES sur programmes/PORTES_DU_PREMIER_VERDICT.py, que la
        # porte appelle après la grille ; le geste filtre désormais les raisons de la grille ET des portes qui les nomment.
        # 11-12-2026 : la ligne visée a changé avec la neutralisation CENTRALE du séparateur des raisons du juge
        # (`_refus_de_la_grille` assemble « motifs += … », puis remplace le séparateur sur toute la liste) ; le filtre
        # reste avant ce remplacement, qui s'applique donc aussi aux raisons restantes
        avant = "        motifs += list(PV.motifs_des_portes_du_premier_verdict(racine))\n"
        if t.count(avant) != 1:
            raise NonJuge("geste grille non applicable")
        t = t.replace(avant, "        motifs = [_r for _r in motifs + list(PV.motifs_des_portes_du_premier_verdict(racine)) "
                              "if 'P-BANC' not in _r and 'E5-K-CALIBRAGE-VERT' not in _r]\n", 1)
        open(f, "w", encoding="utf-8").write(t)
    if "etalon" in gestes:
        ns = {}
        exec(compile(TEXTE_DU_MODULE, MODULE, "exec"), ns)          # le module factice, tel qu'il sera posé
        serie = []
        with open(os.path.join(D, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
            for l in csv.DictReader(f):
                if l.get("valeur") == "VINCI":
                    serie.append(l)
        serie.sort(key=lambda l: l["date"])
        f = os.path.join(D, "programmes", "DETECTER_LES_SIGNAUX_GITHUB.py")
        t = open(f, encoding="utf-8").read()
        avant = "ETALONS = {\n"
        if t.count(avant) != 1:
            raise NonJuge("geste etalon non applicable")
        faites = set()
        for sid in FICHES:                       # un étalon par fonction de signal jouée au soir
            if lit_l_avenir(sid):
                continue
            fonction, reglages = fonction_de_la_fiche(sid)
            if fonction in faites:
                continue
            faites.add(fonction)
            sig = [x for x in ns[fonction](serie, **reglages) if serie[x["i"]]["date"] >= "2025"]
            if not sig:
                raise NonJuge("geste etalon : aucun signal de %s sur VINCI en 2025" % fonction)
            date = serie[sig[0]["i"]]["date"]
            t = t.replace(avant, avant + '    %r:\n        {"nom": "ARRIVEE-FACTICE", "valeur": "VINCI", "date": %r, '
                                         '"reglages": %r},\n' % ("%s · %s" % (MODULE, fonction), date, reglages), 1)
        open(f, "w", encoding="utf-8").write(t)
    if "liste-acceptee" in gestes:
        # SABOTAGE SEULEMENT (« liste-de-noms-acceptee ») : la porte de la copie ne refuse plus la liste de noms — le
        # refus par règle d'A-1376 (R-516) est retiré de `_preparer_le_jeu` ; le test doit le voir (MANQUE)
        f = os.path.join(D, "programmes", "JUGER_UNE_FICHE.py")
        t = open(f, encoding="utf-8").read()
        avant = "    if not composition:\n        return None, REFUS_UNIVERS_LISTE_DE_NOMS"
        if t.count(avant) != 1:
            raise NonJuge("geste liste-acceptee non applicable")
        t = t.replace(avant, "    if False:\n        return None, REFUS_UNIVERS_LISTE_DE_NOMS", 1)
        open(f, "w", encoding="utf-8").write(t)


def fonction_de_la_fiche(sid):
    """Rend (fonction, réglages) du signal d'une fiche : le candidat de TEMOINS pour une fiche « ARRIVEE-TEMOIN-<nom> »,
    sinon FONCTION et REGLAGES. ① RÔLE — un signal par fiche. ② CONTEXTE D'APPEL — `poser_les_fiches`, le geste
    « etalon ». ③ ENTRÉE — l'identifiant. ④ CONDITIONS D'ENTRÉE — un témoin nommé existe dans TEMOINS. ⑤ SORTIE — UNE
    valeur : le couple. [rend: 1] ⑥ TRAITEMENT — préfixe. ⑦ UNITÉ — —. ⑧ POURQUOI — avis d'expert du 18-12-2026.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if sid.startswith("ARRIVEE-TEMOIN-"):
        f, r = TEMOINS[sid[len("ARRIVEE-TEMOIN-"):].lower()][:2]
        return f, dict(r)
    return FONCTION, dict(REGLAGES)


def lit_l_avenir(sid):
    """Rend vrai si le signal de la fiche est déclaré « lit l'avenir » dans TEMOINS. ① RÔLE — la propriété qui écarte
    une fiche du soir. ② CONTEXTE D'APPEL — `un_passage`, le geste « etalon ». ③ ENTRÉE — l'identifiant.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un booléen. [rend: 1] ⑥ TRAITEMENT — la fonction de la fiche
    cherchée parmi les signaux déclarés « lit l'avenir ». ⑦ UNITÉ — —. ⑧ POURQUOI — option 1 de Jean-Luc du 18-12-2026
    à 14h05. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    f = fonction_de_la_fiche(sid)[0]
    return any(t[0] == f and len(t) > 2 and t[2] == "lit l'avenir" for t in TEMOINS.values())


def poser_les_fiches(D, sabotage):
    """Écrit le module factice et ajoute les fiches au registre du dépôt jetable ; rend {identifiant : fiche}.
    ① RÔLE — la stratégie neuve, déclarée par SA SEULE FICHE. ② CONTEXTE D'APPEL — `main`, après la copie.
    ③ ENTRÉE — D, le sabotage. ④ CONDITIONS D'ENTRÉE — la ligne MODELE au registre. ⑤ SORTIE — UNE valeur : le
    dictionnaire des fiches, dans l'ordre de FICHES. [rend: 1] ⑥ TRAITEMENT — module écrit ; pour chaque fiche, la
    dernière ligne de MODELE recopiée (R-732), puis id, nom, indicateurs, note, statut, chemin du signal, réglages,
    univers (FICHES), état LABO remplacés, `bloque_par` vidée — la période reste celle du modèle ; ajoutée en fin de registre.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-923 : une fiche conforme au contrat, et rien d'autre. ⑨ CE QUI CLOCHE — les deux
    fiches partagent le module (une famille) : le soir les range dans UN groupe de signal. ⑩ EFFET — écrit le module
    et le registre de D.
    ⑪ TERMINAISON — rend la main ou lève NonJuge. [sort: non]"""
    texte = TEXTE_DU_MODULE
    if sabotage == "module-non-declare":
        texte = texte.replace("EN ESSAI · module de signal · Rôle", "EN ESSAI · module · Rôle", 1)
    open(os.path.join(D, MODULE), "w", encoding="utf-8").write(texte)
    reg = os.path.join(D, *REGISTRE_DES_STRATEGIES.split("/"))
    with open(reg, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete, lignes = lecteur.fieldnames, list(lecteur)
    modele = [l for l in lignes if l["id"] == MODELE]
    if not modele:
        raise NonJuge("ligne modèle %s absente du registre" % MODELE)
    fiches = {}
    for sid, univers in FICHES.items():
        fiches[sid] = dict(modele[-1], id=sid, nom="FACTICE — test d'arrivée (A-1372) : achat le lendemain d'une baisse",
                           indicateurs="baisse de la veille ≥ 4 %", note="FACTICE — test d'arrivée A-1372, copie jetable",
                           statut="🔍 EN COURS DE TEST", etat_vie="LABO", univers=univers, module_signal=MODULE,
                           fonction_signal=fonction_de_la_fiche(sid)[0],
                           reglages_signal=json.dumps(fonction_de_la_fiche(sid)[1]), origine="", version="",
                           bloque_par="")     # le modèle est à « EXAMEN FERMÉ » depuis le 30-12-2026 (A-1668)
        if sabotage == "fiche-sans-objectif":
            fiches[sid]["tp"] = ""
    with open(reg, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n")
        for fiche in fiches.values():
            w.writerow(fiche)
    return fiches


def mot_aucune(D):
    """Rend le mot « aucune » de la durée, lu dans COMMUN de la copie (R-708). ① RÔLE — la sœur sans délai. ② CONTEXTE
    D'APPEL — `tableau`. ③ ENTRÉE — D. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT —
    motif. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — lève NonJuge. [sort: non]"""
    m = re.search(r'^MOT_DE_L_HORIZON_AUCUNE = "([^"]+)"', open(os.path.join(D, "programmes", "COMMUN.py"),
                                                              encoding="utf-8").read(), re.M)
    if not m:
        raise NonJuge("MOT_DE_L_HORIZON_AUCUNE introuvable dans COMMUN.py")
    return m.group(1)


def listes_de_noms(D):
    """Rend les identifiants des fiches de FICHES dont l'univers est une LISTE DE NOMS (tout sauf le mot de la
    composition du jour) : celles que la porte doit refuser par la règle d'A-1376.
    ① RÔLE — dire, avant de jouer, quelles fiches sont ATTENDUES refusées à l'examen final. ② CONTEXTE D'APPEL —
    `un_passage`. ③ ENTRÉE — D. ④ CONDITIONS D'ENTRÉE — `UNIVERS_COMPOSITION_DU_JOUR = "…"` écrit une fois dans le
    contrat de la copie. ⑤ SORTIE — UNE valeur : un ensemble d'identifiants. [rend: 1] ⑥ TRAITEMENT — le mot lu par
    motif (R-708 : jamais recopié) ; comparaison sans casse ni blancs de bord, comme la case est lue par le juge
    (`JUGE_DES_STRATEGIES.est_la_composition_du_jour`). ⑦ UNITÉ — —. ⑧ POURQUOI — A-1376 (décision de Jean-Luc du
    Jeu 10-12-2026 à 13h42, « Pas compris , pas le temps d'approfondir, mais je suis ta reco , note tout en autoportant
    partout ou necessaire ») : une liste de noms fixée aujourd'hui est REFUSÉE PAR RÈGLE à l'examen final, avant tout
    regard, sans ligne de code par stratégie — le biais du survivant (une liste choisie aujourd'hui « connaît les
    gagnants » ; seule la composition réelle du CAC 40 à chaque date est honnête, A-780). Le test d'arrivée, écrit
    avant cette décision, attendait que la fiche à liste de noms « arrive », ce qui n'est plus possible. L'attente se
    tire de la FICHE du test, pas du code jugé : un juge saboté qui lirait mal le mot ne changerait pas l'attente.
    ⑨ CE QUI CLOCHE — la comparaison du mot est recopiée de la lecture du juge (une ligne) : un mot écrit avec
    d'autres morceaux (« COMPOSITION DU JOUR,UG ») serait rangé « liste de noms » ici, refusé autrement par le juge ;
    aucune fiche du test n'a cette forme. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main ou lève NonJuge. [sort: non]"""
    m = re.search(r'^UNIVERS_COMPOSITION_DU_JOUR = "([^"]+)"', open(os.path.join(
        D, "programmes", "CONTRATS_DES_FICHIERS.py"), encoding="utf-8").read(), re.M)
    if not m:
        raise NonJuge("UNIVERS_COMPOSITION_DU_JOUR introuvable dans CONTRATS_DES_FICHIERS.py")
    return {sid for sid, u in FICHES.items() if u.strip().casefold() != m.group(1).strip().casefold()}


def fiches_hors_perimetre(listes, sabotage):
    """Rend les fiches dont les manques ne sont PAS comptés : les fiches à liste de noms (A-1468).
    ① RÔLE — le seul endroit qui décide ce qui sort du compte. ② CONTEXTE D'APPEL — `un_passage` et
    `cas_du_hors_perimetre`. ③ ENTRÉE — l'ensemble des fiches à liste de noms (`listes_de_noms`), le sabotage ("" sans).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un ensemble d'identifiants. [rend: 1] ⑥ TRAITEMENT — une
    copie de `listes` ; vide sous un sabotage marqué « compter_les_listes » (« fixe-comptee »). ⑦ UNITÉ — —.
    ⑧ POURQUOI — décision de Jean-Luc du Sam 12-12-2026 à 18h58, puis « 1 » à 18h59 (A-1468), ses mots : « ce cas
    particulier, on le traitera dans un second temps, car ce n'est pas du tout le cas passant […] le circuit aujourd'hui
    ne sera pas pour le moment traité ce type de liste d'actions ». Une liste de noms (ex. « AI,DG,MC,OR,SU ») ne voit
    pas les 37 sociétés sorties du CAC 40 : la garde M du juge la refuse à la moulinette (53 516 séances × sociétés
    invisibles, 2000-01-03 → 2018-09-13), et rien n'a encore été décidé pour ce cas. Une PROPRIÉTÉ (l'univers n'est pas
    la composition du jour), jamais un nom de fiche. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    if sabotage and SABOTAGES[sabotage].get("compter_les_listes"):
        return set()
    return set(listes)


def tableau(D, fiche):
    """Rend le tableau des réglages VALIDÉS de la fiche (une valeur par réglage, plus les sœurs exigées).
    ① RÔLE — ce que ⓪ recopie et ① décline. ② CONTEXTE D'APPEL — `maillon_moulinette` et la déclaration. ③ ENTRÉE —
    D, la fiche. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : liste de dict aux colonnes de PREPARER.
    [rend: 1] ⑥ TRAITEMENT — tp, sl, horizon de la fiche (texte sans signe), univers ; sœurs ajoutées par l'outil
    commun (`listes_avec_les_soeurs`, R-708). ⑦ UNITÉ — pourcents, séances. ⑧ POURQUOI — le geste de validation de
    Jean-Luc (⑨ ① de l'en-tête). ⑨ CE QUI CLOCHE — « Jean-Luc le … » est FACTICE. ⑩ EFFET — —. ⑪ TERMINAISON — rend
    la main. [sort: non]"""
    quand = datetime.datetime.now(PARIS)
    vp, pl = quand.strftime("Jean-Luc le %d-%m-%Y"), quand.strftime("%Y-%m-%d %Hh%M Paris")
    raison = "FACTICE — test d'arrivée (A-1372), copie jetable : aucune validation réelle"
    tp = (fiche.get("tp") or "").replace("+", "").replace("%", "").strip()
    sl = (fiche.get("sl") or "").replace("-", "").replace("%", "").strip()
    listes = OUTIL.listes_avec_les_soeurs({"sl": sl, "horizon": fiche["horizon"]}, D)
    return [dict(strategie=fiche["id"], essai=ESSAI, parametre=p, valeur_fiche=vf, valeurs_a_essayer=va, unite=u,
                 jouable="OUI", raison=raison, valide_par=vp, prepare_le=pl)
            for p, vf, va, u in (("tp", tp, tp, "pourcents"), ("sl", sl, listes["sl"], "pourcents"),
                                 ("horizon", fiche["horizon"], listes["horizon"], "seances"),
                                 ("univers", fiche["univers"], fiche["univers"], "mnemoniques"))]


def maillon_entree(D, fiche, R, sorties):
    """① [entrée] : contrat, déclaration datée, contrôle des déclarations ; rend vrai si la fiche est entrée.
    ① RÔLE — le contrôle d'entrée, tel que le circuit le porte. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — D, la fiche,
    le relevé, le dossier des sorties. ④ CONDITIONS D'ENTRÉE — module et fiche posés. ⑤ SORTIE — UNE valeur : vrai si
    le contrat ne refuse rien et la déclaration est écrite. [rend: 1] ⑥ TRAITEMENT — ① `manques_du_contrat` (processus
    neuf) · ② `declarer_une_fiche_factice` (grille du tableau, figé du contrat nommé dans le contrat de la copie) ·
    ③ DECLARER_UNE_STRATEGIE --controler · ④ commit et poussée. ⑦ UNITÉ — —. ⑧ POURQUOI — A-923. ⑨ CE QUI CLOCHE —
    la case `epoques` reprend le figé que nomme le contrat (`chemins_du_fige_du_contrat`), celui de la vraie stratégie.
    ⑩ EFFET — écrit les déclarations de D et commite. ⑪ TERMINAISON — rend la main. [sort: non]"""
    code, dit = lancer(D, sorties, "entree_contrat_" + fiche["id"], ["-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "f = C.fiches_du_registre(C.REGISTRE_DES_STRATEGIES)[%r]\n"
        "print('MANQUES ' + json.dumps(C.manques_du_contrat(f, '.'), ensure_ascii=False))") % fiche["id"]],
        DELAIS["court"])
    sid, M = fiche["id"], "entrée · %s" % fiche["id"]
    m = [l for l in dit.splitlines() if l.startswith("MANQUES ")]
    if code or not m:
        R.manque(M, "contrat : " + derniere_ligne_parlante(dit),
                 lieu(dit, "programmes/CONTRATS_DES_FICHIERS.py:manques_du_contrat"))
        return False
    manques = json.loads(m[-1][len("MANQUES "):])
    for x in manques:
        R.manque(M, "contrat : %s" % x, "programmes/CONTRATS_DES_FICHIERS.py:manques_du_contrat")
    if manques:
        return False
    lignes = tableau(D, fiche)
    # LA CASE « epoques » : le figé des types de marché que nomme le contrat de la copie, TEL QU'IL L'ÉCRIT (marque,
    # chemin, empreinte), lu dans un processus neuf (R-708 : jamais recopié)
    code, dit = lancer(D, sorties, "entree_fige_du_contrat_" + sid, ["-c", (
        "import sys; sys.path.insert(0, 'programmes'); import CONTRATS_DES_FICHIERS as C\n"
        "print('CASE ' + C.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE)")], DELAIS["court"])
    case_fige = next((l[len("CASE "):] for l in dit.splitlines() if l.startswith("CASE ")), "")
    if code or not case_fige:
        R.manque(M, "figé des types de marché du contrat illisible : " + derniere_ligne_parlante(dit),
                 "programmes/CONTRATS_DES_FICHIERS.py:TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE")
    try:
        OUTIL.declarer_une_fiche_factice(D, sid, "FACTICE — test d'arrivée (A-1372)", OUTIL.grille_du_tableau(lignes),
                                         case_fige or "", CONCEPTION, EXAMEN)
    except Exception as e:  # noqa: BLE001 — un refus de l'écrivain des déclarations est un manque nommé
        R.manque(M, "déclaration datée refusée : %s : %s" % (type(e).__name__, e),
                 "programmes/DECLARER_UNE_STRATEGIE.py:preparer_une_declaration")
        return False
    code, dit = lancer(D, sorties, "entree_declarer_controler_" + sid, ["programmes/DECLARER_UNE_STRATEGIE.py", D,
                                                                 "--controler"], DELAIS["court"])
    if code:
        R.manque(M, "DECLARER_UNE_STRATEGIE --controler code %d : %s" % (code, derniere_ligne_parlante(dit)),
                 lieu(dit, "programmes/DECLARER_UNE_STRATEGIE.py:main"))
    pousser(D, "test d'arrivée : fiche %s, module et déclaration" % sid)
    return True


def cause_dite_par_le_juge(W, sid, dit, sorties):
    """Relance le juge comme JOUER l'appelle pour son calibrage, et rend la ligne où il refuse la fiche ("" sinon).
    ① RÔLE — citer la cause mot pour mot quand JOUER ne dit que « le juge des stratégies ne se calibre pas » (mesuré
    le 10-12-2026 à 09h47 : la vraie cause, un refus de la garde M, n'apparaît que dans la sortie du juge, que JOUER
    ne recopie pas). ② CONTEXTE D'APPEL — `maillon_moulinette`, après un échec de « jouer ». ③ ENTRÉE — W, la fiche,
    la sortie de JOUER, les sorties. ④ CONDITIONS D'ENTRÉE — la sortie de JOUER porte « COURS LUS : <fichier> », « FIN
    CALCULÉE : <date> » et « jouées jusqu'au <date> » (sinon "" : rien n'est deviné). ⑤ SORTIE — UNE valeur : texte.
    [rend: 1] ⑥ TRAITEMENT — la commande de `JOUER_LES_VERSIONS.calibrer_par_le_juge` (juge, fiche, --cours=,
    option de la partie de réglage lue au contrat), puis la première ligne « REFUSEE », « ÉCHEC » ou « IMPOSSIBLE »
    de la section « === <fiche> » de sa sortie.
    ⑦ UNITÉ — dates. ⑧ POURQUOI — A-1372 : « ce qui refuse, mot pour mot ». ⑨ CE QUI CLOCHE — la commande est
    RECOPIÉE de `calibrer_par_le_juge` (pas d'appel possible sans rejouer JOUER) : si JOUER change son appel, la cause
    citée peut différer (le manque, lui, reste compté). ⑩ EFFET — celui du juge (il n'écrit rien).
    ⑪ TERMINAISON — bornée. [sort: non]"""
    c = re.search(r"COURS LUS : (\S+)", dit)
    fin = re.search(r"FIN CALCULÉE : (\d{4}-\d\d-\d\d)", dit)
    der = re.search(r"jouées jusqu'au (\d{4}-\d\d-\d\d)", dit)
    opt = re.search(r'^OPTION_DE_LA_PARTIE_DE_REGLAGE = "([^"]+)"', open(os.path.join(
        W, "programmes", "CONTRATS_DES_FICHIERS.py"), encoding="utf-8").read(), re.M)
    if not (c and fin and der and opt):
        return ""
    code, sortie = lancer(W, sorties, "moulinette_cause_du_juge_" + sid, [
        "programmes/JUGE_DES_STRATEGIES.py", W, sid, "--cours=" + c.group(1),
        "%s%s,%s" % (opt.group(1), der.group(1), fin.group(1))], DELAIS["juge"])
    partie = sortie.split("=== %s " % sid, 1)        # la section de la fiche seule (les autres fiches y sont aussi)
    lignes = [l.strip() for l in (partie[1] if len(partie) == 2 else "").splitlines()
              if re.search(r"REFUSEE|ÉCHEC|ECHEC|IMPOSSIBLE", l)]
    return lignes[0] if lignes else ""


def maillon_moulinette(D, W, fiche, R, sorties):
    """② [moulinette] : l'enchaîneur, étape par étape, sur une copie sans .git ; rend les versions retenues ([]).
    ① RÔLE — la moulinette réelle (cours des 20 ans, partie de réglage, tri). ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — D, W (dossier à créer), la fiche, le relevé, les sorties. ④ CONDITIONS D'ENTRÉE — l'entrée a tenu.
    ⑤ SORTIE — UNE valeur : la liste des id_version retenues par le tri. [rend: 1] ⑥ TRAITEMENT — copie D → W sans
    .git ; tableau validé écrit ; preparer, decliner, jouer 0 1, assembler, trier ; la première étape qui ne rend pas 0
    est un MANQUE et arrête la moulinette (l'enchaîneur refuse une étape sans le témoin des précédentes, A-919) ; le code
    4 de JOUER (« aucune opération ») est un MANQUE aussi : la stratégie n'atteindrait pas le juge. ⑦ UNITÉ — —.
    ⑧ POURQUOI — A-541, A-919, A-1076. ⑨ CE QUI CLOCHE — une seule tranche (« jouer 0 1 ») : le découpage sur GitHub
    n'est pas joué ici. ⑩ EFFET — écrit W. ⑪ TERMINAISON — chaque étape bornée. [sort: non]"""
    if not os.path.isdir(W):
        shutil.copytree(D, W, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        OUTIL.monde_d_epreuve(W)   # la liste commune y est plus courte (A-1696)
    sid, M = fiche["id"], "moulinette · %s" % fiche["id"]
    lignes = tableau(W, fiche)
    ch = os.path.join(W, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (sid, ESSAI))
    os.makedirs(os.path.dirname(ch), exist_ok=True)
    with open(ch, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    for etape in (["preparer"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"]):
        code, dit = lancer(W, sorties, "moulinette_%s_%s" % (etape[0], sid), [ENCH, W, sid, ESSAI] + etape,
                           DELAIS["jouer"] if etape[0] == "jouer" else DELAIS["moulinette"])
        if code == 124 or (code == 2 and re.search(r"délai de \d+ s dépassé", dit)):
            # TROP LONG ICI (A-1372, consigne 4 : « si un maillon est trop long, nomme-le pour GitHub ») : ni un
            # manque ni un vert ; le verdict ARRIVÉ devient impossible (NON JUGÉ, code 2, s'il n'y a aucun manque)
            R.trop_longs.append("%s : « %s » — %s" % (sid, etape[0], derniere_ligne_parlante(dit)))
            R.non_atteints.append("%s : moulinette après « %s » (trop long sur cette machine)" % (sid, etape[0]))
            return []
        if code:
            cause = cause_dite_par_le_juge(W, sid, dit, sorties) if etape[0] == "jouer" else ""
            R.manque(M, "%s, code %d : %s%s" % (etape[0], code, derniere_ligne_parlante(dit),
                                                 (" — CAUSE DITE PAR LE JUGE : " + cause) if cause else ""),
                     lieu(dit, "%s %s" % (ENCH, etape[0])))
            R.non_atteints.append("%s : moulinette après « %s » (l'enchaîneur exige le témoin de chaque étape, "
                                  "A-919)" % (sid, etape[0]))
            return []
    tri = os.path.join(W, "CHAINE_%s_%s" % (sid, ESSAI), "e3", "TRI_%s_%s.csv" % (sid, ESSAI))
    with open(tri, encoding="utf-8") as f:
        retenues = [l["id_version"] for l in csv.DictReader(f)]
    if not retenues:
        # UN TRI VIDE EST UN RÉSULTAT (TRIER_LES_VARIANTES ⑤ : « même vide de versions retenues : c'est un résultat ») :
        # le signal factice n'a pas de talent sur cet univers. Ni manque ni vert : la fiche n'atteint pas le juge, et
        # si AUCUNE fiche ne l'atteint, le test ne peut pas dire ARRIVÉ (`afficher`, NON JUGÉ).
        barres = [l.strip() for l in dit.splitlines() if "ÉCARTÉES PAR BARRE" in l or "RETENUES : 0" in l]
        R.notes.append("ARRÊT MOTIVÉ %s : tri vide (un résultat, pas une panne) — %s" % (sid, " | ".join(barres)[:300]))
        R.non_atteints.append("%s : juge — le tri ne retient aucune version (arrêt motivé)" % sid)
    return retenues


JUGER_ENVOI = """import sys, json; sys.path.insert(0, %r + "/programmes"); import JUGER_UNE_FICHE as P
print("REGLE_A1376 " + json.dumps(P.REFUS_UNIVERS_LISTE_DE_NOMS, ensure_ascii=False))
rs = P.juger_un_envoi(%r, %r, %r, "2")
for v, r in rs.items():
    print("RENDU " + json.dumps({"version": v, "verdict": r.get("verdict"), "motif": r.get("motif"),
          "premier_controle_bloquant": r.get("premier_controle_bloquant"),
          "raisons": (r.get("lu") or {}).get("raisons")}, ensure_ascii=False, default=str))
"""
SONDE_DE_LA_GRILLE = """import sys, json; sys.path.insert(0, "programmes"); import JUGER_UNE_FICHE as P
print("RAISONS " + json.dumps(P._refus_de_la_grille("."), ensure_ascii=False))
"""


def verdict_rendu(C_mots, C_motifs, r):
    """Dit si un rendu de la porte est un VERDICT (vrai) ou un refus (faux). ① RÔLE — « rendre un verdict, pas un
    refus » (A-1372). ② CONTEXTE D'APPEL — `maillon_juge`. ③ ENTRÉE — CONTRATS.MOTS_DU_VERDICT,
    CONTRATS.MOTIFS_DE_NON_TRANCHEE, le rendu réduit. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑥ TRAITEMENT — Validée ou RÉFUTÉE : verdict ; NON TRANCHÉE : verdict seulement si son motif est l'un des motifs
    de NON TRANCHÉE du contrat (TROP PETIT, NE BAT PAS ZÉRO…), « MESURE MANQUANTE » excepté ; tout le reste
    (NON JUGEABLE, « MESURE MANQUANTE … ») : refus. ⑦ UNITÉ — —. ⑧ POURQUOI — les mots viennent du contrat (R-708). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    v, m = r.get("verdict"), str(r.get("motif") or "")
    if v in (C_mots[0], C_mots[1]):
        return True
    # « MESURE MANQUANTE … » est rangé par le contrat parmi les motifs de NON TRANCHÉE, mais il dit qu'une mesure n'a
    # pas pu se faire (la grille, un mesureur sans auteur) : c'est un refus, jamais un verdict (A-1067, A-1372)
    return v == C_mots[2] and any(m.startswith(x) for x in C_motifs if not x.startswith("MESURE MANQUANTE"))


CALIBRAGE_FILTRE = {}  # {dépôt : vrai} quand le geste « grille » retire E5-K (passe DERRIÈRE)
SABOTAGE_EN_COURS = [""]
CALIBRES = {}          # {dépôt jetable : dernière pointe calibrée} — un calibrage par CODE distinct (avis d'expert §2.2)
PASSAGE_FICTIF = [90000000000]   # numéros de passage du calibrage joué DANS la copie, hors de la plage de GitHub


def assurer_le_calibrage(D, base, R, sorties, sabotage=""):
    """Joue le calibrage EssaisRessemblance sur le code exact de la copie, et pose son résultat comme GitHub le pose.
    ① RÔLE — Que la porte E5-K-CALIBRAGE-VERT (`PORTES_DU_PREMIER_VERDICT.refus_du_calibrage`) juge la copie sur un
      calibrage RÉELLEMENT joué sur son code, comme le vrai circuit (avis d'expert du 18-12-2026 §2, décision de
      Jean-Luc du 18-12-2026 à 13h14 : « 1 »). Sans lui, le manque E5-K revenait à chaque passage, où qu'on lance le
      test : la copie est un code neuf qu'aucun passage GitHub n'a joué (A-1523).
    ② CONTEXTE D'APPEL — `un_passage`, avant `sonde_de_la_grille` ; `maillon_juge`, après le commit J1PREP et avant
      la porte. ③ ENTRÉE — D, le dossier temporaire `base` (hors de D), le relevé, les sorties, le sabotage.
    ④ CONDITIONS D'ENTRÉE — D est un dépôt git non superficiel, avec un « origin » nu (`fabriquer_le_depot`).
    ⑤ SORTIE — Aucune. [rend: 0]
    ⑥ TRAITEMENT — HEAD lu ; si la dernière pointe calibrée de D porte le même code (`INSTALLER.meme_code`, la règle
      d'installation, PLUS STRICTE que celle de la porte, `PORTES_DU_PREMIER_VERDICT.meme_code_du_calibrage`, A-1535 :
      au pire un recalibrage de trop, jamais un calibrage gardé à tort ; c'est la porte qui juge ensuite), rien. Sinon : l'écrivain réel tests/outils/jouer_une_epreuve_longue.py joue le code
      CODE_DU_CALIBRAGE_DE_K sur D, avec POINTE_JOUEE = HEAD, et écrit SORTIE.txt et RESULTAT.json HORS de D ; un
      commit sans parent qui ne porte que ces deux fichiers, sous rapports/epreuves_longues/<n>/<code>/, est fabriqué
      par la plomberie git (aucune écriture dans l'arbre de D : un fichier non suivi y ferait refuser la porte,
      expérience F de l'expert) ; poussé vers origin en refs/heads/epreuves-longues/<n>/<code>, puis récupéré.
    ⑦ UNITÉ — Secondes. ⑧ POURQUOI — Le vrai circuit joue EssaisRessemblance sur la pointe livrée avant
      l'installation ; le test le rejoue sur son code, sans affaiblir la règle du juge.
    ⑨ CE QUI CLOCHE — Ce geste de procédure n'existe dans AUCUN programme du circuit pour un vrai verdict sur main
      (R4 de l'expert : les commits du soir périmaient le calibrage ; depuis A-1535, le 19-12-2026, les fichiers
      déclarés écrits par les robots ne le périment plus à la porte, mais tout changement de code le périme encore). Environ 5 min par calibrage.
    ⑩ EFFET — Lance le calibrage ; écrit sous `base` ; pousse une branche dans l'origin nu de D.
    ⑪ TERMINAISON — Rend la main ; le calibrage est borné par le délai de l'écrivain ; une panne du geste lève
      NonJuge (R-734). [sort: non]"""
    code, head = git(D, "rev-parse", "HEAD")
    head = head.strip()
    if code or len(head) != 40:
        raise NonJuge("calibrage : HEAD illisible dans la copie")
    import importlib
    sys.path.insert(0, os.path.join(D, "programmes"))
    try:
        INS = importlib.import_module("INSTALLER")
        C = importlib.import_module("CONTRATS_DES_FICHIERS")
    finally:
        sys.path.pop(0)
    deja = CALIBRES.get(D)
    if deja and (sabotage == "pointe-voisine" or INS.meme_code(D, deja, head)):
        return
    _c, avant_st = git(D, "status", "--porcelain")
    if avant_st.strip():
        # L'ARBRE EST DÉJÀ SALE (une fiche refusée à l'entrée laisse le registre modifié, sans commit) : la porte le
        # refusera elle-même (« arbre de travail non propre »), comme au vrai circuit ; calibrer n'a pas de sens ici.
        # Mesuré au passage GitHub 50296443036, tranches T4 et T5 (sabotages d'entrée) : NON JUGÉ à tort sans ce test.
        R.notes.append("calibrage non joué : arbre de la copie déjà modifié (%s)" % avant_st.strip()[:120])
        return
    PASSAGE_FICTIF[0] += 1
    n, nom = PASSAGE_FICTIF[0], C.CODE_DU_CALIBRAGE_DE_K
    dossier = os.path.join(base, "calibrage_%d" % n)
    env = dict(os.environ, POINTE_JOUEE=head)
    t = time.time()
    p = subprocess.run([sys.executable, "-B", os.path.join(D, "tests", "outils", "jouer_une_epreuve_longue.py"), D, nom,
                        "--sortie=" + dossier], cwd=D, capture_output=True, text=True, timeout=DELAIS["juge"], env=env)
    res = os.path.join(dossier, "RESULTAT.json")
    if not os.path.isfile(res):
        raise NonJuge("calibrage %s non écrit (code %d) : %s" % (nom, p.returncode, (p.stdout + p.stderr)[-300:]))
    if sabotage == "calibrage-rouge":           # SABOTAGE : le calibrage posé est rouge → E5-K doit APPARAÎTRE
        r = json.load(open(res, encoding="utf-8"))
        r["code_de_sortie"] = 1
        json.dump(r, open(res, "w", encoding="utf-8"))
    code_lu = json.load(open(res, encoding="utf-8")).get("code_de_sortie")
    R.notes.append("calibrage %s joué dans la copie sur %s : code %s, %.0f s" % (nom, head[:12], code_lu, time.time() - t))
    dire("calibrage %s sur %s : code %s (%.0f s)" % (nom, head[:12], code_lu, time.time() - t))
    _code, st = git(D, "status", "--porcelain")
    if st.strip():
        raise NonJuge("calibrage : l'arbre de la copie n'est plus propre : %s" % st[:200])
    index = os.path.join(base, "index_calibrage_%d" % n)
    envg = dict(os.environ, GIT_INDEX_FILE=index)
    for f in ("RESULTAT.json", "SORTIE.txt"):
        src = os.path.join(dossier, f)
        if not os.path.isfile(src):
            continue
        h = subprocess.run(["git", "-C", D, "hash-object", "-w", src], capture_output=True, text=True)
        u = subprocess.run(["git", "-C", D, "update-index", "--add", "--cacheinfo", "100644,%s,rapports/epreuves_longues/"
                            "%d/%s/%s" % (h.stdout.strip(), n, nom, f)], capture_output=True, text=True, env=envg)
        if h.returncode or u.returncode:
            raise NonJuge("calibrage : écriture git impossible : %s %s" % (h.stderr[-200:], u.stderr[-200:]))
    w = subprocess.run(["git", "-C", D, "write-tree"], capture_output=True, text=True, env=envg)
    c = subprocess.run(["git", "-C", D, "-c", "user.name=test-d-arrivee", "-c", "user.email=t@t", "commit-tree",
                        w.stdout.strip(), "-m", "calibrage %s sur %s (test d'arrivée)" % (nom, head[:12])],
                       capture_output=True, text=True)
    if w.returncode or c.returncode:
        raise NonJuge("calibrage : commit impossible : %s %s" % (w.stderr[-200:], c.stderr[-200:]))
    for a in (("push", "-q", "origin", "%s:refs/heads/epreuves-longues/%d/%s" % (c.stdout.strip(), n, nom)),
              ("fetch", "-q", "origin", "+refs/heads/epreuves-longues/*:refs/remotes/origin/epreuves-longues/*")):
        code, dit = git(D, *a)
        if code:
            raise NonJuge("calibrage : git %s : %s" % (a[0], dit[-200:]))
    CALIBRES[D] = head


def sonde_de_la_grille(D, R, sorties):
    """③ [juge], première partie : le garde-fou de la grille, mesuré une fois pour toutes les fiches ; rend None.
    ① RÔLE — dire ce qui fait refuser TOUT verdict, quelle que soit la fiche. ② CONTEXTE D'APPEL — `main`, toujours
    (même si la moulinette tombe). ③ ENTRÉE — D, le relevé, les sorties. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune.
    [rend: 0] ⑥ TRAITEMENT — `_refus_de_la_grille(D)` en processus neuf ; chaque raison est un MANQUE. ⑦ UNITÉ — —.
    ⑧ POURQUOI — A-1067 : « le juge REFUSE de rendre un verdict tant qu'un critère décidé n'est pas branché ».
    ⑨ CE QUI CLOCHE — la porte appelle la même fonction (R-708) ; si la porte la lisait autrement, son rendu (relevé
    par `maillon_juge`) fait foi. ⑩ EFFET — —. ⑪ TERMINAISON — bornée. [sort: non]"""
    code, dit = lancer(D, sorties, "juge_sonde_grille", ["-c", SONDE_DE_LA_GRILLE], DELAIS["court"])
    m = [l for l in dit.splitlines() if l.startswith("RAISONS ")]
    if code or not m:
        R.manque("juge", "garde-fou de la grille non mesurable : " + derniere_ligne_parlante(dit),
                 lieu(dit, "programmes/JUGER_UNE_FICHE.py:_refus_de_la_grille"))
        return
    for x in json.loads(m[-1][len("RAISONS "):]):
        R.manque("juge", "refus de tout verdict (A-1067) : %s" % x,
                 "programmes/JUGER_UNE_FICHE.py:_refus_de_la_grille → programmes/CONTROLER_LA_GRILLE.py")


def maillon_juge(D, W, sid, versions, R, sorties):
    """③ [juge], par fiche : juge de la chaîne, J1PREP, porte R-505 ; rend None.
    ① RÔLE — le verdict du juge, ou ce qui l'en empêche, pour UNE fiche. ② CONTEXTE D'APPEL — `main`, par fiche.
    ③ ENTRÉE — D, W, l'identifiant, ses versions retenues (peut être vide), le relevé, les sorties.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — ① sans version : NON ATTEINT · ② « juger »
    de l'enchaîneur sur chaque version retenue (W) · ③ J1PREP (`PREPARER_J1PREP.preparer(W, D, …)`), commit, poussée ·
    ④ la porte d'un envoi en processus neuf ; chaque version qui ne rend pas un verdict est un MANQUE, son motif et ses
    raisons cités (`verdict_rendu`). ⑦ UNITÉ — —. ⑧ POURQUOI — A-1372 : le juge doit RENDRE un verdict.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — commite J1PREP dans D ; la porte peut inscrire un regard au dépôt nu local.
    ⑪ TERMINAISON — chaque appel borné. [sort: non]"""
    M = "juge · %s" % sid
    if not versions:
        R.non_atteints.append("%s : juge de la chaîne, J1PREP et porte R-505 — aucune version retenue n'arrive de la "
                              "moulinette" % sid)
        return
    for v in versions:
        code, dit = lancer(W, sorties, "juge_chaine_" + v, [ENCH, W, sid, ESSAI, "juger", v], DELAIS["juge"])
        if code:
            R.manque(M, "juger %s (enchaîneur → JUGE_DES_STRATEGIES), code %d : %s"
                     % (v, code, derniere_ligne_parlante(dit)), lieu(dit, "programmes/JUGE_DES_STRATEGIES.py"))
    code, dit = lancer(D, sorties, "juge_j1prep_" + sid, ["-c", (
        "import sys, json; sys.path.insert(0, 'programmes'); import PREPARER_J1PREP as PJ\n"
        "p = PJ.preparer(%r, %r, %r, %r)\nprint('POSE ' + json.dumps(p['versions']))") % (W, D, sid, ESSAI)],
        DELAIS["juge"])
    m = [l for l in dit.splitlines() if l.startswith("POSE ")]
    if code or not m:
        R.manque(M, "J1PREP, code %d : %s" % (code, derniere_ligne_parlante(dit)),
                 lieu(dit, "programmes/PREPARER_J1PREP.py:preparer"))
        R.non_atteints.append("%s : porte R-505 (JUGER_UNE_FICHE.juger_un_envoi) — J1PREP n'a pas tenu" % sid)
        return
    envoi = json.loads(m[-1][len("POSE "):])
    pousser(D, "J1PREP (A-1200) du test d'arrivée, %s" % sid)
    if not CALIBRAGE_FILTRE.get(D):     # le commit J1PREP change le code : calibrage rejoué (avis d'expert §2.2)
        assurer_le_calibrage(D, os.path.dirname(D), R, sorties, SABOTAGE_EN_COURS[0])
    time.sleep(1.1)                     # le regard suit la livraison d'au moins une seconde, comme au circuit
    code, dit = lancer(D, sorties, "juge_porte_envoi_" + sid, ["-c", JUGER_ENVOI % (D, D, (sid, ESSAI), envoi)],
                       DELAIS["juge"])
    rendus = [json.loads(l[len("RENDU "):]) for l in dit.splitlines() if l.startswith("RENDU ")]
    if code or len(rendus) != len(envoi):
        R.manque(M, "porte R-505, code %d, %d rendu(s) sur %d : %s" % (code, len(rendus), len(envoi),
                                                                     derniere_ligne_parlante(dit)),
                 lieu(dit, "programmes/JUGER_UNE_FICHE.py:juger_un_envoi"))
    if os.path.join(D, "programmes") not in sys.path:
        sys.path.insert(0, os.path.join(D, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    # A-1376 (R-516) : une fiche à liste de noms est ATTENDUE refusée par la règle, avec LE message de la porte
    # (`JUGER_UNE_FICHE.REFUS_UNIVERS_LISTE_DE_NOMS`, lu dans le processus de la porte, R-708 ; « %s » reçoit la case
    # univers telle qu'écrite, blancs de bord ôtés, comme la porte le fait), rangé par la porte sous la raison
    # « preparation_du_jeu ». Un verdict, ou un refus pour une AUTRE raison, est un MANQUE.
    modele = next((json.loads(l[len("REGLE_A1376 "):]) for l in dit.splitlines() if l.startswith("REGLE_A1376 ")), None)
    message = (modele % FICHES[sid].strip()) if (sid in R.attendues_refusees and modele) else None
    vus = []
    for r in rendus:
        if sid in R.attendues_refusees:
            raisons = r.get("raisons") or {}
            if (message and not verdict_rendu(C.MOTS_DU_VERDICT, C.MOTIFS_DE_NON_TRANCHEE, r)
                    and raisons.get("preparation_du_jeu") == message):
                vus.append(r["version"])
                continue
            R.manque(M, "porte R-505, %s : ATTENDUE REFUSÉE PAR LA RÈGLE D'A-1376 (univers « %s » : liste de noms, R-516), "
                     "rendu « %s », motif « %s »%s" % (
                         r["version"], FICHES[sid], r["verdict"], r["motif"],
                         (" ; raisons : " + json.dumps(raisons, ensure_ascii=False, default=str)) if raisons else
                         (" ; message de la règle illisible dans la porte" if not modele else "")),
                     "programmes/JUGER_UNE_FICHE.py:_preparer_le_jeu", regle=True)
            continue
        if verdict_rendu(C.MOTS_DU_VERDICT, C.MOTIFS_DE_NON_TRANCHEE, r):
            R.verdicts.append(r["version"])
            R.notes.append("verdict de %s : %s (%s)" % (r["version"], r["verdict"], r["motif"]))
            continue
        raisons = r.get("raisons") or {}
        R.manque(M, "porte R-505, %s : « %s », motif « %s »%s" % (
            r["version"], r["verdict"], r["motif"],
            (" ; raisons : " + json.dumps(raisons, ensure_ascii=False, default=str)) if raisons else ""),
            "programmes/JUGER_UNE_FICHE.py:juger_un_envoi")
    if vus and len(vus) == len(rendus) == len(envoi) and not code:
        # TOUTES les versions de l'envoi refusées par la règle, avec le bon message : le refus attendu est VU
        R.refus_a1376_vus.add(sid)
        R.notes.append("%s : refusée par la règle d'A-1376 (R-516), comme attendu — %d version(s), « %s »"
                       % (sid, len(vus), message[:160]))


SOIR = (  # (nom, arguments après la racine, codes attendus, ligne exigée pour un code) — l'ordre du circuit du soir
    ("versement TENIR_L_HISTORIQUE", ["programmes/TENIR_L_HISTORIQUE.py"], (0, 3), {}),
    ("valeurs CONTROLER_LES_VALEURS", ["programmes/CONTROLER_LES_VALEURS_Lun_17-08-2026_18h20.py"], (0,), {}),
    ("signaux DETECTER_LES_SIGNAUX_GITHUB", ["programmes/DETECTER_LES_SIGNAUX_GITHUB.py"], (0,), {}),
    ("positions TENIR_LES_POSITIONS", ["programmes/TENIR_LES_POSITIONS.py"], (0,), {}),
    ("cockpit PUBLIER_LE_SITE", ["programmes/PUBLIER_LE_SITE.py"], (1,),
     {1: "CODE 1 — PHRASE absente : refus de publier le cockpit en clair"}),
    ("mesure MESURER_LA_PERFORMANCE", ["programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py", "@R"], (0,), {}),
    ("pilote claude_FABRIQUER_LE_PILOTE", ["programmes/claude_FABRIQUER_LE_PILOTE.py", "@R/gouvernance/PILOTE.md"],
     (0,), {}),
    ("contrats CONFRONTER_AUX_CONTRATS", ["programmes/CONFRONTER_AUX_CONTRATS.py"], (0,), {}),
    ("radar audit_ecosysteme", ["programmes/audit_ecosysteme.py"], (0,), {}),
)
NON_JOUES_DU_SOIR = ("collecte COLLECTER_ABC_GITHUB (réseau ABC)", "publication PUBLIER_AU_DEPOT_PUBLIC (réseau, jeton)",
                     "météo METEO_DU_MARCHE (réseau)")


def jouer_le_soir(D, sorties, prefixe):
    """Joue le soir dans D, programme par programme ; rend {nom: (code, texte, tenu)}.
    ① RÔLE — un passage du soir. ② CONTEXTE D'APPEL — `maillon_soir`, deux fois (témoin, puis avec la fiche).
    ③ ENTRÉE — D, les sorties, le préfixe des noms de sortie. ④ CONDITIONS D'ENTRÉE — D est un dépôt git. ⑤ SORTIE —
    UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT — chaque programme de SOIR, dans l'ordre, sans s'arrêter ;
    « tenu » = code attendu ET, s'il est exigé, la ligne exacte ; jamais de Traceback. ⑦ UNITÉ — —. ⑧ POURQUOI — le
    circuit continue après un pas non bloquant (continue-on-error) : le test aussi. ⑨ CE QUI CLOCHE — —. ⑩ EFFET —
    celui des programmes, dans D. ⑪ TERMINAISON — chaque programme borné. [sort: non]"""
    rendu = {}
    for nom, args, attendus, exige in SOIR:
        a = [x.replace("@R", D) for x in args]
        a = a[:1] + [D] + a[1:]
        code, dit = lancer(D, sorties, prefixe + nom.split(" ")[0], a, DELAIS["soir"])
        tenu = code in attendus and "Traceback (most recent call last)" not in dit and (
            code not in exige or exige[code] in dit)
        rendu[nom] = (code, dit, tenu)
    return rendu


def maillon_soir(D, base, fiches, R, sorties):
    """④ [soir] : témoin sans les fiches, puis les fiches en QA ; rend None.
    ① RÔLE — dire si le soir suit les stratégies neuves. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — D, base, les fiches
    entrées ({id : fiche}), le relevé, les sorties. ④ CONDITIONS D'ENTRÉE — D commité. ⑤ SORTIE — Aucune. [rend: 0]
    ⑥ TRAITEMENT — ① copie T de D (avec .git), soir joué SANS fiche passée en QA : le témoin · ② dans D, une ligne
    neuve de chaque fiche en QA (décision simulée, ⑨ ① de l'en-tête), commit · ③ soir joué · ④ par programme : tombe
    avec ET sans → MANQUE DU CIRCUIT (préexistant) ; tombe avec seulement → MANQUE ; ⑤ chaque fiche lue dans les
    sorties : signaux_du_jour.json (`fiches_mises_a_part`, garde du soir), sortie du teneur (refus nommé).
    ⑦ UNITÉ — —. ⑧ POURQUOI — séparer ce qui manque aux stratégies neuves de ce qui manque déjà au circuit.
    ⑨ CE QUI CLOCHE — la séance du soir est celle de main (aucune collecte) : une fiche n'a un signal que si son module
    en donne un sur cette séance-là ; l'absence de signal n'est donc pas un manque, seule la mise à part l'est.
    ⑩ EFFET — écrit D et T. ⑪ TERMINAISON — bornée. [sort: non]"""
    T = os.path.join(base, "temoin_du_soir")
    shutil.copytree(D, T, symlinks=True)
    dire("soir TÉMOIN (sans fiche en QA)")
    temoin = jouer_le_soir(T, sorties, "soir_temoin_")
    shutil.rmtree(T, ignore_errors=True)
    reg = os.path.join(D, *REGISTRE_DES_STRATEGIES.split("/"))
    with open(reg, encoding="utf-8", newline="") as f:
        entete = csv.DictReader(f).fieldnames
    with open(reg, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n")
        for fiche in fiches.values():
            w.writerow(dict(fiche, etat_vie="QA", statut="⭐ VIVANTE", date_entree_etat=datetime.date.today().isoformat(),
                            note="FACTICE — test d'arrivée A-1372 : passée en QA par le test (décision simulée)"))
    pousser(D, "test d'arrivée : %s passées en QA (décision simulée)" % ", ".join(fiches))
    dire("soir AVEC les fiches en QA")
    avec = jouer_le_soir(D, sorties, "soir_avec_")
    for nom, args, _a, _e in SOIR:
        code, dit, tenu = avec[nom]
        code_t, dit_t, tenu_t = temoin[nom]
        if tenu:
            continue
        cause = derniere_ligne_parlante(dit)
        if not tenu_t:
            R.manque("soir", "%s, code %d (AUSSI SANS LES FICHES : manque du circuit, préexistant) : %s"
                     % (nom, code, cause), lieu(dit, args[0]))
        else:
            R.manque("soir", "%s, code %d (tient sans les fiches, tombe avec elles) : %s" % (nom, code, cause),
                     lieu(dit, args[0]))
    sig = os.path.join(D, "donnees", "signaux_du_jour.json")
    try:
        js = json.load(open(sig, encoding="utf-8"))
    except (OSError, ValueError) as e:
        R.manque("soir", "donnees/signaux_du_jour.json illisible après le détecteur : %s" % e,
                 "programmes/DETECTER_LES_SIGNAUX_GITHUB.py:main")
        js = {}
    ten = avec["positions TENIR_LES_POSITIONS"][1]
    for sid in fiches:
        M = "soir · %s" % sid
        for x in js.get("fiches_mises_a_part") or []:
            if x.get("fiche") == sid:
                R.manque(M, "détecteur, fiche mise à part : %s" % x.get("motif"),
                         "programmes/DETECTER_LES_SIGNAUX_GITHUB.py:fiches_du_soir / calibrer_le_groupe")
        garde = js.get("garde_du_soir")
        if garde and sid in json.dumps(garde, ensure_ascii=False):
            R.manque(M, "garde du soir : %s" % json.dumps(garde, ensure_ascii=False)[:250],
                     "programmes/JUGE_DES_STRATEGIES.py:fiche_suivie")
        for l in ten.splitlines():
            if sid in l and re.search(r"mise? à part|MISE À PART|⛔|REFUS", l):
                R.manque(M, "teneur : " + l.strip(), "programmes/TENIR_LES_POSITIONS.py")
        servie = [s for s in (js.get("signaux") or []) if sid in (s.get("fiches") or [])]
        R.notes.append("soir · %s : séance %s, %d signal(aux) attribué(s)" % (sid, js.get("seance"), len(servie)))
    R.notes.append("soir : calibrages %s" % json.dumps(js.get("calibrages"), ensure_ascii=False)[:300])
    for x in NON_JOUES_DU_SOIR:
        R.non_joues.append(x)


def afficher(R, sabotage, derriere=None):
    """Affiche le relevé et rend le code. ① RÔLE — la sortie décidée (A-1372, consigne 3). ② CONTEXTE D'APPEL —
    `main`. ③ ENTRÉE — le relevé de la passe 1, le sabotage, le relevé de la passe « DERRIÈRE » (ou None).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le code (0, 1 ou 2). [rend: 1] ⑥ TRAITEMENT — manques de la
    passe 1 ; puis ceux de la passe DERRIÈRE qui n'y sont pas, marqués « (derrière : <gestes>) » et COMPTÉS ; les
    fiches HORS PÉRIMÈTRE et leurs manques des deux passes, affichés NON COMPTÉS (A-1468) ; non
    atteints, non joués, notes, maillons trop longs ici ; verdict (un maillon trop long sans aucun manque : NON JUGÉ,
    code 2 — jamais ARRIVÉ) ; sous sabotage, la morsure jugée sur le motif de SABOTAGES (passe 1 seule ; un motif
    qui doit disparaître est cherché aussi parmi les manques hors périmètre).
    ⑦ UNITÉ — —. ⑧ POURQUOI — un manque caché derrière un autre est un manque : le compter évite qu'il soit
    « découvert en route » (A-1372). ⑨ CE QUI CLOCHE — deux passes, deux dépôts : un manque dont le TEXTE change
    entre les passes (un nombre, une heure) est compté deux fois. ⑩ EFFET — écrit sur la sortie.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    lignes = list(R.manques)
    if derriere is not None:
        marque = "(derrière : %s) " % ", ".join(GESTES_DERRIERE)
        for l in derriere.manques:
            if l not in R.manques:
                lignes.append(l.replace(" : ", " %s: " % marque, 1))
    for l in lignes:
        print(l)
    # A-1468 : les fiches à liste de noms, HORS PÉRIMÈTRE — dites, et leurs manques affichés SANS être comptés
    for sid in sorted(R.hors_perimetre | (set() if derriere is None else derriere.hors_perimetre)):
        print("%s : %s" % (sid, HORS_PERIMETRE))
    hors = list(R.manques_hors_perimetre)
    if derriere is not None:
        hors += [l.replace(" : ", " %s: " % marque, 1) for l in derriere.manques_hors_perimetre
                 if l not in R.manques_hors_perimetre]
    for l in hors:
        print("HORS PÉRIMÈTRE (non compté) : " + l)
    for l in R.non_atteints:
        print("NON ATTEINT : " + l)
    if derriere is not None:
        for l in derriere.non_atteints:
            print("NON ATTEINT (derrière) : " + l)
    for l in R.non_joues:
        print("NON JOUÉ : " + l)
    for l in R.notes:
        print("NOTE : " + l)
    if derriere is not None:
        for l in derriere.notes:
            print("NOTE (derrière) : " + l)
    longs = R.trop_longs + ([] if derriere is None else ["(derrière) " + x for x in derriere.trop_longs])
    for l in longs:
        print("À JOUER SUR GITHUB (trop long sur cette machine) : " + l)
    autres = [] if derriere is None else [derriere]
    non_vus = set(R.attendues_refusees).union(*[x.attendues_refusees for x in autres]) - set(
        R.refus_a1376_vus).union(*[x.refus_a1376_vus for x in autres])
    n = len(lignes)
    if n:
        print("VERDICT : PAS ARRIVÉ — %d manque(s)" % n)
        code = 1
    elif longs:
        print("NON JUGÉ — aucun manque mesuré, mais %d maillon(s) trop long(s) ici n'ont pas tourné" % len(longs))
        code = 2
    elif set(R.maillons) != set(MAILLONS):
        # mesuré le 10-12-2026 vers 10h30 : « --maillons=entree » rendait « VERDICT : ARRIVÉ » — un test partiel ne
        # dit jamais « fini »
        print("NON JUGÉ — aucun manque mesuré, mais seuls les maillons %s ont été joués" % ",".join(R.maillons))
        code = 2
    elif not (R.verdicts or (derriere is not None and derriere.verdicts)):
        print("NON JUGÉ — aucun manque mesuré, mais aucune fiche n'a reçu de verdict de la porte R-505 (tri vide, ou "
              "moulinette non jouée)")
        code = 2
    elif non_vus:
        # A-1376 (R-516) : un refus ATTENDU qui n'a été vu dans aucune passe (la fiche n'a pas atteint la porte) ne
        # prouve pas que la règle tient : jamais ARRIVÉ sans lui
        print("NON JUGÉ — aucun manque mesuré, mais le refus par la règle d'A-1376 n'a été vu dans aucune passe pour "
              "%s (la porte n'a pas été atteinte)" % ", ".join(sorted(non_vus)))
        code = 2
    else:
        print("VERDICT : ARRIVÉ")
        code = 0
    if sabotage:
        s = SABOTAGES[sabotage]
        # A-1468 : un manque qui doit DISPARAÎTRE est cherché aussi parmi les manques hors périmètre — sinon la seule
        # mise hors périmètre de la fiche à liste de noms le ferait « disparaître » sans que le geste y soit pour rien
        vu = any(re.search(s["motif"], l) for l in R.manques + (
            R.manques_hors_perimetre if s["sens"] == "disparait" else []))
        # un manque « disparu » ne prouve rien si le maillon qui le dit n'a pas tourné : le maillon visé doit être
        # joué, et chaque fiche doit être entrée (sinon l'absence est triviale, et le sabotage NE MORD PAS)
        joue = s["sens"] == "apparait" or (s["maillon"] in R.maillons and not any(
            "n'entre pas" in x for x in R.non_atteints))
        mord = joue and (vu if s["sens"] == "apparait" else not vu)
        print("SABOTAGE %s : %s (le motif « %s » doit %s)" % (sabotage, "MORD" if mord else "NE MORD PAS", s["motif"],
                                                             "apparaître" if s["sens"] == "apparait" else "disparaître"))
        code = 0 if mord else 1
    return code


# LE CAS COURT DU HORS PÉRIMÈTRE (A-1468) — les VRAIES lignes du passage GitHub 48910915769 (R-732 : un cas vient d'une
# vraie ligne ; sortie rapports/epreuves_longues/48910915769/TestDArrivee/SORTIE.txt, branche epreuves-longues du même
# numéro), découpées en (maillon, ce qui refuse, lieu) comme `Releve.manque` les reçoit. Ce passage disait « PAS ARRIVÉ
# — 6 manque(s) » ; deux venaient de la seule fiche à liste de noms.
_CAUSE_GARDE_M = ("jouer, code 1 : ARRÊT : le juge des stratégies ne se calibre pas — CAUSE DITE PAR LE JUGE : REFUSEE "
                  "(garde M, regard unique) : 53516 seance(s) x societe(s) sortie(s) invisibles a l'univers dans la "
                  "fenetre du regard unique, sans decision ecrite de Jean-Luc (CONTRATS.UNIVERS_BORNES_ACCEPTES_SUR_LE_REG")
_GRILLE = "programmes/JUGER_UNE_FICHE.py:_refus_de_la_grille → programmes/CONTROLER_LA_GRILLE.py"
_JUGE_SANS_FICHE = [
    ("juge", "refus de tout verdict (A-1067) : premier verdict refusé : E5-K-CALIBRAGE-VERT — aucun résultat GitHub de "
             "EssaisRessemblance dans l'histoire du code jugé (HEAD f476cffe5a30 · 0 passage(s) de ce code au dépôt, aucun "
             "sur cette histoire) : le calibrage de k n'est pas prouvé vert", _GRILLE)] + [
    ("juge", "refus de tout verdict (A-1067) : premier verdict refusé : P-BANC — condition « %s » NON REMPLIE au constat "
             "CONSTAT_P_BANC_2026-12-10_19h13.json" % c, _GRILLE) for c in ("banc", "experts", "cowork")]
CAS_DU_PASSAGE_48910915769 = {
    "passe_1": [("moulinette · ARRIVEE-FACTICE-FIXE", _CAUSE_GARDE_M, "programmes/ENCHAINER_LA_MOULINETTE.py jouer")]
               + _JUGE_SANS_FICHE,
    "derriere": [("juge · ARRIVEE-FACTICE-FIXE", "juger ARRIVEE-FACTICE-FIXE-E01-0003 (enchaîneur → JUGE_DES_STRATEGIES), "
                  "code 1 : REFUS ④ : le juge a échoué — aucun témoin ④ n'est écrit", "programmes/JUGE_DES_STRATEGIES.py")]
                + _JUGE_SANS_FICHE,
}


def cas_du_hors_perimetre(racine, sabotage):
    """Le cas court d'A-1468 : le tri « compté / hors périmètre » sur les vraies lignes d'un passage ; rend le code.
    ① RÔLE — éprouver en quelques secondes ce que l'épreuve longue ne montre qu'après ≈ 3 000 s sur GitHub.
    ② CONTEXTE D'APPEL — `main`, option --cas-hors-perimetre (seul sabotage admis : « fixe-comptee »).
    ③ ENTRÉE — la racine (son contrat dit le mot de la composition du jour, `listes_de_noms`), le sabotage ("" sans).
    ④ CONDITIONS D'ENTRÉE — programmes/CONTRATS_DES_FICHIERS.py lisible sous la racine (lu, jamais écrit).
    ⑤ SORTIE — UNE valeur : le code — sans sabotage, 0 si chaque attente tient, 1 sinon ; sous « fixe-comptee », 0 si
    le sabotage MORD (une attente au moins tombe), 1 sinon. [rend: 1]
    ⑥ TRAITEMENT — ① les fiches hors périmètre par `fiches_hors_perimetre(listes_de_noms(racine), sabotage)` · ② deux
    relevés remplis par `Releve.manque` avec les lignes de CAS_DU_PASSAGE_48910915769 · ③ `afficher` capturé ·
    ④ attentes : « VERDICT : PAS ARRIVÉ — 4 manque(s) » (6 − 2 : la garde M et le « REFUS ④ » de la liste de noms
    sortent ; E5-K et les trois P-BANC restent), 2 lignes « HORS PÉRIMÈTRE (non compté) », la fiche marquée
    « ARRIVEE-FACTICE-FIXE : HORS PÉRIMÈTRE — liste de noms, … A-1468 » · ⑤ un second relevé : le contrôle de la règle d'A-1376 à la
    porte (`regle=True`) et un manque d'une fiche « composition du jour » RESTENT comptés, un manque du soir de la
    liste de noms sort · ⑥ le sabotage inverse « inverse-garde-m », jugé par `afficher` sur la passe 1 sans son geste,
    doit dire NE MORD PAS : la garde M mise hors périmètre n'a pas « disparu ».
    ⑦ UNITÉ — lignes. ⑧ POURQUOI — R-731 (un sabotage qui mord) ; A-1468. ⑨ CE QUI CLOCHE — le cas éprouve le TRI, pas
    le circuit : que la garde M refuse encore la liste de noms se voit dans l'épreuve longue seule. ⑩ EFFET — écrit
    sur la sortie. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import contextlib
    import io
    hors = fiches_hors_perimetre(listes_de_noms(racine), sabotage)
    passes = {}
    for nom, lignes in CAS_DU_PASSAGE_48910915769.items():
        passes[nom] = Releve()
        passes[nom].hors_perimetre = set(hors)
        for maillon, quoi, ou in lignes:
            passes[nom].manque(maillon, quoi, ou)
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        afficher(passes["passe_1"], "", passes["derriere"])
    sortie = tampon.getvalue()
    print(sortie, end="")
    second = Releve()
    second.hors_perimetre = set(hors)
    second.manque("juge · ARRIVEE-FACTICE-FIXE", "porte R-505, ARRIVEE-FACTICE-FIXE-E01-0001 : ATTENDUE REFUSÉE PAR LA "
                  "RÈGLE D'A-1376 (cas court)", "programmes/JUGER_UNE_FICHE.py:_preparer_le_jeu", regle=True)
    second.manque("moulinette · ARRIVEE-FACTICE-COMPO", "jouer, code 1 : (cas court)", ENCH + " jouer")
    second.manque("soir · ARRIVEE-FACTICE-FIXE", "détecteur, fiche mise à part : (cas court)",
                  "programmes/DETECTER_LES_SIGNAUX_GITHUB.py")
    # ⑥ un sabotage INVERSE (« inverse-garde-m ») ne doit pas croire « disparu » un manque seulement mis hors périmètre
    troisieme = Releve()
    troisieme.hors_perimetre = set(hors)
    for maillon, quoi, ou in CAS_DU_PASSAGE_48910915769["passe_1"]:
        troisieme.manque(maillon, quoi, ou)
    tampon3 = io.StringIO()
    with contextlib.redirect_stdout(tampon3):
        afficher(troisieme, "inverse-garde-m")
    attentes = (
        ("4 manques comptés sur 6", "VERDICT : PAS ARRIVÉ — 4 manque(s)\n" in sortie),
        ("2 manques non comptés", sortie.count("HORS PÉRIMÈTRE (non compté) : MANQUE ") == 2),
        ("la fiche marquée", ("ARRIVEE-FACTICE-FIXE : %s\n" % HORS_PERIMETRE) in sortie),
        ("garde M non comptée", not any("garde M" in l for l in passes["passe_1"].manques)),
        ("règle d'A-1376 comptée, COMPO comptée, soir de la liste non compté",
         len(second.manques) == 2 and len(second.manques_hors_perimetre) == 1),
        ("sabotage inverse non trompé par le hors périmètre",
         "SABOTAGE inverse-garde-m : NE MORD PAS" in tampon3.getvalue()),
    )
    tombees = [n for n, ok in attentes if not ok]
    for n, ok in attentes:
        print("CAS HORS PÉRIMÈTRE · %s : %s" % (n, "TIENT" if ok else "TOMBE"))
    if sabotage:
        print("SABOTAGE %s : %s (une attente au moins doit tomber)" % (sabotage, "MORD" if tombees else "NE MORD PAS"))
        return 0 if tombees else 1
    print("CAS HORS PÉRIMÈTRE : %s" % ("VERT" if not tombees else "ROUGE — " + " · ".join(tombees)))
    return 0 if not tombees else 1


def un_passage(source, base, gestes, sabotage, maillons):
    """Une passe complète dans un dépôt jetable neuf ; rend le relevé.
    ① RÔLE — jouer les maillons ① à ④ une fois. ② CONTEXTE D'APPEL — `main`, une ou deux fois. ③ ENTRÉE — la source,
    un dossier vide, les gestes sur le code, le sabotage, les maillons demandés. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un Releve. [rend: 1] ⑥ TRAITEMENT — dépôt, fiches, entrée de chaque fiche, puis
    moulinette (copie W faite après TOUTES les déclarations), sonde de la grille et juge de chaque fiche, puis le soir
    de toutes les fiches entrées. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit sous `base`.
    ⑪ TERMINAISON — rend la main ; lève NonJuge. [sort: non]"""
    sorties = os.path.join(base, "sorties")
    R = Releve()
    R.maillons = list(maillons)
    dire("passe %s sous %s" % ("DERRIÈRE (%s)" % ", ".join(sorted(gestes)) if gestes and not sabotage else
                               ("sabotage " + sabotage if sabotage else "1"), base))
    D = fabriquer_le_depot(source, base, gestes)
    fiches = poser_les_fiches(D, sabotage)
    R.attendues_refusees = listes_de_noms(D)
    R.hors_perimetre = fiches_hors_perimetre(R.attendues_refusees, sabotage)        # A-1468
    if sabotage and SABOTAGES[sabotage].get("listes_seules"):
        # le sabotage ne vise que la porte des fiches à liste de noms : les autres restent au registre, non jouées
        fiches = {sid: f for sid, f in fiches.items() if sid in R.attendues_refusees}
        R.non_joues.append("fiches « composition du jour » (sabotage %s : listes de noms seules)" % sabotage)
    entrees = {}
    for sid, fiche in fiches.items():
        if maillon_entree(D, fiche, R, sorties):
            entrees[sid] = fiche
        else:
            R.non_atteints.append("%s : moulinette, juge et soir — la fiche n'entre pas (refus à l'entrée)" % sid)
    W = os.path.join(base, "copie_moulinette")        # créée APRÈS toutes les déclarations (elle copie D)
    versions = {}
    if "moulinette" in maillons:
        for sid, fiche in entrees.items():
            versions[sid] = maillon_moulinette(D, W, fiche, R, sorties)
    else:
        R.non_joues.append("moulinette (option --maillons)")
    if "juge" in maillons:
        CALIBRAGE_FILTRE[D] = "grille" in gestes
        SABOTAGE_EN_COURS[0] = sabotage
        if "grille" not in gestes:          # la passe DERRIÈRE filtre déjà E5-K (geste « grille ») : rien à calibrer
            assurer_le_calibrage(D, base, R, sorties, sabotage)
        sonde_de_la_grille(D, R, sorties)
        if "moulinette" in maillons:
            for sid in entrees:
                maillon_juge(D, W, sid, versions.get(sid) or [], R, sorties)
    else:
        R.non_joues.append("juge (option --maillons)")
    au_soir = {sid: f for sid, f in entrees.items() if not lit_l_avenir(sid)}
    for sid in sorted(set(entrees) - set(au_soir)):
        R.non_joues.append("soir de %s : son signal lit l'avenir (témoin du verdict, option 1 de Jean-Luc du "
                           "18-12-2026 à 14h05) ; le soir est prouvé par les autres fiches" % sid)
    if "soir" in maillons and au_soir:
        maillon_soir(D, base, au_soir, R, sorties)
    elif "soir" in maillons:
        # AUCUNE FICHE JOUABLE AU SOIR (superviseur R-759 du 18-12-2026 à 14h20, E1 BLOQUANT) : le soir n'est PAS prouvé
        # → retiré des maillons joués, pour que `afficher` ne puisse jamais dire ARRIVÉ sans soir
        if "soir" in R.maillons:
            R.maillons.remove("soir")
        R.non_joues.append("soir : aucune fiche jouable au soir — le soir n'est pas prouvé par ce passage")
    elif "soir" not in maillons:
        R.non_joues.append("soir (option --maillons)")
    return R


def main(argv):
    """Le test d'arrivée. ① RÔLE — voir l'en-tête. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — argv. ④ CONDITIONS
    D'ENTRÉE — voir l'en-tête. ⑤ SORTIE — UNE valeur : le code (0, 1, 2). [rend: 1] ⑥ TRAITEMENT — usage ; passe 1
    (aucun geste, ou le geste du sabotage) ; sans sabotage et sans --sans-derriere, passe DERRIÈRE (GESTES_DERRIERE) ;
    relevé ; toute exception du test → NON JUGÉ, code 2. ⑦ UNITÉ — —. ⑧ POURQUOI — R-734. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — dossier temporaire, effacé sauf --garder. ⑪ TERMINAISON — rend la main. [sort: non]"""
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    sabotage = next((a.split("=", 1)[1] for a in opts if a.startswith("--sabotage=")), "")
    maillons = next((a.split("=", 1)[1].split(",") for a in opts if a.startswith("--maillons=")), list(MAILLONS))
    temoin = next((a.split("=", 1)[1] for a in opts if a.startswith("--temoin=")), "")
    # LA FAMILLE « Temoin » sur GitHub (tests/LANCEMENT_DES_EPREUVES.json, une entrée à tranches : la table est limitée à
    # EPREUVES_AU_PLUS entrées) : « <racine> --temoin-tranche <k> <n> » joue le k-ième candidat de TEMOINS (k de 0 à n-1)
    # LA FAMILLE « ArriveeTr » : « <racine> --sabotage-tranche <k> <n> » — k=0 passe 1 seule, k=1 passe
    # DERRIÈRE seule, k≥2 le sabotage de rang k-2 de SABOTAGES (n = len(SABOTAGES) + 2)
    if "--sabotage-tranche" in opts and len(pos) == 3 and pos[1].isdigit() and pos[2] == str(len(SABOTAGES) + 2) \
            and int(pos[1]) < len(SABOTAGES) + 2:
        k, pos = int(pos[1]), pos[:1]
        opts = [o for o in opts if o != "--sabotage-tranche"] + (
            ["--sans-derriere"] if k == 0 else ["--seulement-derriere"] if k == 1 else
            ["--sabotage=" + list(SABOTAGES)[k - 2]])
        sabotage = next((a.split("=", 1)[1] for a in opts if a.startswith("--sabotage=")), "")
    if "--temoin-tranche" in opts and len(pos) == 3 and pos[1].isdigit() and pos[2] == str(len(TEMOINS)) \
            and int(pos[1]) < len(TEMOINS) and not temoin:
        temoin, pos = list(TEMOINS)[int(pos[1])], pos[:1]
    connues = {"--garder", "--sans-derriere", "--seulement-derriere", "--cas-hors-perimetre", "--temoin-tranche"} | {
        a for a in opts if a.startswith(("--sabotage=", "--maillons=", "--temoin="))}
    cas = "--cas-hors-perimetre" in opts
    if (len(pos) != 1 or set(opts) - connues or (sabotage and sabotage not in SABOTAGES)
            or (cas and sabotage not in ("", "fixe-comptee"))
            or (temoin and temoin not in TEMOINS)
            or set(maillons) - set(MAILLONS) or not os.path.isdir(os.path.join(pos[0], "programmes"))):
        print("NON JUGÉ — usage : %s <racine> [--sabotage=%s] [--maillons=%s] [--sans-derriere | --seulement-derriere] [--temoin=%s] [--garder]"
              " · ou : %s <racine> --cas-hors-perimetre [--sabotage=fixe-comptee]"
              % (os.path.basename(ICI), "|".join(SABOTAGES), ",".join(MAILLONS), "|".join(TEMOINS), os.path.basename(ICI)))
        return 2
    if temoin:                  # un candidat témoin positif SEUL (avis d'expert du 18-12-2026) : FICHES, FONCTION, REGLAGES
        global FICHES, FONCTION, REGLAGES
        FONCTION, REGLAGES = TEMOINS[temoin][0], dict(TEMOINS[temoin][1])  # (3e élément : la propriété du signal)
        FICHES = {"ARRIVEE-TEMOIN-" + temoin.upper(): "COMPOSITION DU JOUR"}
        dire("CANDIDAT TÉMOIN %s : %s %s" % (temoin, FONCTION, json.dumps(REGLAGES)))
    if cas:                     # A-1468 : le cas court, sans copie ni circuit
        try:
            return cas_du_hors_perimetre(os.path.abspath(pos[0]), sabotage)
        except NonJuge as e:
            print("NON JUGÉ — le cas n'a pas pu tourner : %s" % e)
            return 2
    source = os.path.abspath(pos[0])
    racine_tmp = tempfile.mkdtemp(prefix="test_d_arrivee_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    t0 = time.time()
    try:
        gestes = (set(SABOTAGES[sabotage].get("gestes") or ()) | ({SABOTAGES[sabotage]["geste"]} if SABOTAGES[
            sabotage].get("geste") else set())) if sabotage else set()
        if "--seulement-derriere" in opts and not sabotage:      # la passe 1 sautée : son relevé reste vide, DIT
            R = Releve()
            R.maillons = []          # passe 1 non jouée : jamais ARRIVÉ (`afficher`)
            R.non_joues.append("passe 1 (option --seulement-derriere) : les manques ci-dessous sont ceux de la passe "
                               "DERRIÈRE seule, gestes posés — ils NE disent PAS ce que les gestes lèvent")
        else:
            R = un_passage(source, os.path.join(racine_tmp, "passe_1"), gestes, sabotage, maillons)
        derriere = None
        if not sabotage and "--sans-derriere" not in opts:
            if "--garder" not in opts:
                shutil.rmtree(os.path.join(racine_tmp, "passe_1"), ignore_errors=True)
            derriere = un_passage(source, os.path.join(racine_tmp, "passe_derriere"), set(GESTES_DERRIERE), "",
                                  maillons)
    except NonJuge as e:
        print("NON JUGÉ — le test n'a pas pu tourner : %s" % e)
        return 2
    except Exception as e:  # noqa: BLE001 — R-734 : une panne du test n'est jamais un verdict
        import traceback
        traceback.print_exc()
        print("NON JUGÉ — exception du test : %s : %s" % (type(e).__name__, e))
        return 2
    finally:
        if "--garder" in opts:
            dire("dossier gardé : %s" % racine_tmp)
        else:
            shutil.rmtree(racine_tmp, ignore_errors=True)
    dire("durée totale %.0f s" % (time.time() - t0))
    return afficher(R, sabotage, derriere)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
