#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LA RÉPÉTITION GÉNÉRALE — UNE STRATÉGIE TÉMOIN FACTICE PARCOURT TOUT LE CHEMIN, DE SA DÉCLARATION AU VERDICT DU JUGE
SUR MAIN. Jeudi 03-12-2026. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE — Jean-Luc a demandé le 27-11-2026 à 16h09 (BACKLOG A-1077) « une ÉPREUVE DE BOUT EN BOUT avec une
stratégie témoin dont on connaît d'avance le résultat […] pour chaque étape, ce qu'elle doit lire (fichier, période,
nombre de séances), ce qu'elle doit écrire, et un contrôle par programme qui rougit à la moindre différence », et
A-923 (19-11-2026) l'épreuve par propriétés de toute la chaîne ; A-1144 et A-1168 : le circuit d'abord, IND-001
ensuite. L'épreuve E1 (tests/EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py) fait passer ses fiches au juge EN
MÉMOIRE, sans déclaration, sans regard, k « INCONNU » (son ⑨ de `juge_une_fiche`) : le chemin réel
déclaration → moulinette → tri → J1PREP → juge sur main n'avait JAMAIS été joué (A-1201, 03-12-2026 08h40). Les trous
T1 (aucune déclaration sous l'identifiant de la version) et T2 (la chaîne hors de main) n'ont été vus qu'en
préparant IND-001. Cette épreuve joue CE chemin-là, avec les programmes du dépôt, sans en remplacer aucun.

LA STRATÉGIE TÉMOIN ET SON RÉSULTAT CONNU D'AVANCE — reprise de l'épreuve J de la porte
(tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py, `fabriquer`, réutilisée telle quelle) : trois valeurs (AIRBUS,
TOTALENERGIES, VINCI) aux séances réelles du calendrier 2024-01-02 → 2025-12-31, cours FABRIQUÉS (jamais 2000-2023) :
environ toutes les cinq séances, sur une valeur, une baisse de 3,5 % suivie 17 fois sur 20 de trois hausses de 2 % ; la
stratégie « acheter le lendemain d'une baisse de 3 % » (SIGNAL_J_BON) voit exactement l'événement. La mère RG-MERE est
déclarée en cas 2 (réglée par la moulinette), années de réglage = les 70 % anciens, années d'examen = les 30 %
récents ; la moulinette en décline deux versions (objectif +4 % et +5 %, stop −2,5 %, horizon 20, « toujours »).
DEUX ENVOIS TÉMOINS, DEUX VERDICTS FIXÉS D'AVANCE (VERDICTS_ATTENDUS, fixés à la main le 03-12-2026 vers 09h40, AVANT
le lancement, lot M1FUS3 ; A-1074 : quatre verdicts, Validée, RÉFUTÉE, NON TRANCHÉE, NON JUGEABLE) :
① « BONNE » — les cours de l'épreuve J tels quels (17 événements réussis sur 20, partout) : la version gagne sur les 70 %
  ET sur les 30 %. Elle DEVRAIT être « Validée » ; elle ne peut pas l'être tant que le Sharpe dégonflé (contrôle 1 de
  l'étape 5) n'a pas d'auteur à la porte (arrêt du lot M1FUS3 sur une question à Jean-Luc, CONTRATS.MESUREURS_DU_JUGE).
  Attendu : « NON TRANCHÉE », « MESURE MANQUANTE sharpe_degonfle », premier bloquant « sharpe_degonfle » — ET
  « Validée à une mesure près » : tout contrôle qui DÉCIDE est PASSE sauf `sharpe_degonfle` (la PBO comprise : les
  deux versions diffèrent par l'objectif seul, +5 % gagne plus que +4 % à chaque événement réussi et perd autant à
  chaque échec ; la meilleure sur une moitié des blocs reste la meilleure sur l'autre — PBO proche de 0, sous 0,30).
② « REFUSÉE » — mêmes cours jusqu'à la frontière 70/30, puis TOUS les événements des 30 % échouent (−3,5 % puis
  trois baisses de 1,5 %) : les versions gagnent sur les 70 % (le tri les envoie au juge, comme ①) et perdent à chaque
  opération des 30 % (stop de −2,5 % touché le surlendemain de l'achat, plus les frais). Attendu : « RÉFUTÉE », premier
  bloquant « gain_bat_zero » (la seule voie RÉFUTÉE de la grille : la borne haute du gain sous zéro, DÉL-D40, A-1074).
Tout autre rendu est un défaut du chemin. LE DÉPÔT JETABLE porte SA frontière décidée (CONTRATS.FRONTIERE_70_30_DECIDEE = la séance de rang
int(0,70 × 511) des cours fabriqués, 2025-05-28) et SES quatre types de marché, figés par DATER_LES_TYPES_DE_MARCHE.py
sur un indice FABRIQUÉ (jamais l'indice réel) ; le juge est celui du dépôt, inchangé.

① RÔLE — Jouer le chemin E0 → E6 et confronter chaque étape à ce qu'elle doit lire et écrire ; puis chaque sabotage.
② CONTEXTE D'APPEL — Sur GitHub, épreuve longue « RepetitionGenerale » (tests/LANCEMENT_DES_EPREUVES.json) ; à la main :
  `python3 -B tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py <racine> [--saboter | --sabotage=<nom>]`,
  ou `… <racine> --comparer-a-la-base[=<commit>]` (épreuve EQ-RG d'A-1294, voir `comparer_a_la_base`).
  FORME A-1294 (05-12-2026 ; superviseur R-759, PLAN_R505/preuves/SUPERVISEUR_SERIES.md) : les séries vont au juge EN
  MORCEAUX posés une fois dans la chaîne, le chemin de chaque version porte un RELEVÉ ; N1 et N4 changent les MORCEAUX et
  refont le relevé par l'écrivain officiel ; E5quater ampute les MORCEAUX (refus au ④bis, « tronqué »), puis refait les
  relevés (refus au ⑤, « CHANGÉES ») ; X8 recalé ; S30 retire le ④bis. EQ-RG compare les verdicts d'E6 au code de la
  base (8f7aeda01). Limite (R-740 ④) : la RG n'a qu'une tranche, l'ordre des morceaux n'y est pas éprouvé (EQ le couvre).
③ ENTRÉE — La racine d'un clone du dépôt (programmes et fichiers de l'indice copiés depuis elle).
④ CONDITIONS D'ENTRÉE — git ; environ 50 Mo dans le dossier temporaire.
⑤ SORTIE — Code 0 : le chemin vert, le verdict égal à l'attendu et, avec --saboter, chaque sabotage a rougi l'étape
  qu'il vise · 1 : une étape rouge, un sabotage resté vert, ou un sabotage « NON ÉPROUVÉ » (son passage vert est
  rouge, essai-rg2) · 2 : usage faux, ou un contrôle n'a pas pu tourner (R-734). (Le code 3 « ATTEND M1P-4 » a disparu le 03-12-2026 : M1P-4 est réuni dans la branche.)
⑥ TRAITEMENT — Voir `chemin` et `SABOTAGES`.
⑦ UNITÉ — Des étapes ; des séances.
⑧ POURQUOI — A-1077, A-923, A-1201 ; R-731 (un sabotage par étape) ; R-732 (la fiche témoin est faite sur la vraie
  ligne C5E10-QA-V1 du registre, par la fabrication de l'épreuve J) ; R-734.
⑨ CE QUI CLOCHE — ⓪sexies TROIS PASSAGES DÉCALÉS ET LA GARDE DU CODE JUGÉ (essai-rg2, 05-12-2026 ; diagnostic
  PLAN_R505/preuves/RG_E7G.md, conception jugée DE FOND par le superviseur R-759 du 05-12-2026, SUPERVISEUR_RG2.md,
  corrections C1 à C3). Au passage GitHub 47443679640, E7 (passage simulé) et E7G (passage réel) rougissaient au motif
  « empreinte_code_juge » : `poser_la_frontiere`, appelée APRÈS les déclarations, réécrivait
  programmes/CONTRATS_DES_FICHIERS.py, l'un des 39 fichiers de l'empreinte du juge ; la porte sortait à la lecture de
  la déclaration et ne confrontait jamais la frontière. S10 et S33 « mordaient » sur ce même rouge sans rien éprouver.
  C'est la cause de ⓪quinquies, sur un autre fichier : un dépôt jetable ne porte qu'UN état du code jugé, celui que
  la déclaration d'E1 a couvert ; ce qui doit différer se pose AVANT E1, dans un passage à soi. D'où : ① TROIS
  PASSAGES DÉCALÉS de l'envoi « BONNE » (`decalage` de `chemin`, jetons de PASSAGES), la constante décalée posée dès
  E0ter, E0 à E5 puis UNE porte et arrêt (`passage_decale_apres_e5`) : @FRONTIERE_DECALEE (frontière +1 séance) → E7,
  S10 ; @FIN_DECALEE (fin −1 séance) → E7bis, S30 ; @FIN_DECALEE_GRILLE_REELLE (fin −1, vraie grille) → E7G, S33. Le
  passage simulé ne joue plus E7, E7bis ni leurs remises ; le passage réel ne joue plus que E5G. Frontière et fin ne
  partagent pas un passage : `frontiere_refusee` compare d'abord la frontière. ② LA GARDE DU CODE JUGÉ : photo des
  OCTETS des 39 fichiers et du signal à E1 (`photographier_le_code`, C1), ancrée à l'empreinte de la déclaration de la
  mère ; vérifiée en tête de chaque porte (`verifier_le_code_declare`) ; un écart rougit sous l'étape « GARDE_CODE »
  (C3 : sous l'étape de la porte, elle referait un faux MORD), en nommant les fichiers ; S7 reprend la photo après son
  changement voulu (C2) ; le sabotage S36 l'éprouve (la fin réécrite après les déclarations, juste avant E6).
  ③ « NON ÉPROUVÉ » : un sabotage dont le passage vert est rouge n'est ni MORD ni NE MORD PAS, il n'est pas joué, et
  le code vaut 1 (`main`). Limites : les gestes d'EPREUVES_J et d'EPREUVES_DU_REGARD_UNIQUE ne sont pas couverts par la
  garde (superviseur §3) ; E2 à E5 sous constante décalée ne sont vérifiés que par lecture des lecteurs des deux
  constantes et par la sonde du superviseur jusqu'à E2 — à confirmer au lot GitHub.
  ⓪quinquies DEUX PASSAGES POUR L'ENVOI « BONNE » (essai-rg, 04-12-2026 ; REU9 §2, voie (i) jugée DE
  FOND par le superviseur R-759 du 04-12-2026 à 23h41, compléments C1 à C3). Depuis A-1257, l'empreinte du juge prise
  par chaque déclaration couvre la fermeture des imports du juge, 39 fichiers, CONTROLER_LA_GRILLE.py compris : le code
  de la grille est du CODE JUGÉ. Une déclaration prise sous la grille simulée rend donc NON JUGEABLE
  (« empreinte_code_juge ») toute porte appelée après qu'on a remis la vraie grille — c'est ce qui rougissait E5G au
  passage GitHub 47423978668 (« manquantes ['E3-GLISSEMENT', 'E3-QUAND-JOUER'] »). Deux états du code exigent deux
  familles de déclarations, donc deux dépôts jetables : ① LE PASSAGE SIMULÉ (`grille="simulee"`, le chemin de toujours)
  garde la grille simulée de bout en bout et ne joue NI E5G NI E7G ; ② LE PASSAGE RÉEL (`grille="reelle"`, envoi
  « BONNE » seulement) pose la VRAIE grille juste après `fabriquer`, AVANT toute déclaration (déclarations et porte sur
  le même code, comme en production), joue E0 à E5, puis E5G (et E7G jusqu'à essai-rg2, ⓪sexies), et s'arrête. E5bis et E5ter restent au passage
  simulé (C2 : sous grille réelle, leurs versions refusées par la grille restent NON TRANCHÉE au lieu du NON JUGEABLE
  qu'elles exigent — mesuré par le superviseur, SUPERVISEUR_RG_outils/porte_E5bis.json et porte_E5ter.json). E5G ne
  repose ni ne commite la grille (C3 : rien à commiter, `pousser` rougirait). Les sabotages dont l'étape n'existe qu'au
  passage réel (S12 et S31 → E5G ; C1) y sont joués, par la PROPRIÉTÉ `passage_d_un_sabotage` (l'étape visée est
  une clé de PASSAGE_D_UNE_ETAPE depuis essai-rg2), jamais par une liste de noms.
  ⓪quater LOT M1FUS8 (03-12-2026, RELU Cowork de fusion6, R4-1 et R4-2) : LE GARDE-FOU DE LA GRILLE
  (A-1067) EST BRANCHÉ dans la porte ; le dépôt jetable du passage simulé porte une grille entièrement branchée dès sa
  fabrication (`poser_la_grille`, appelée par `fabriquer` de l'épreuve J), sinon rien ne passerait le regard ; l'étape
  E5G, au passage réel (⓪quinquies), exige NON TRANCHÉE, « MESURE MANQUANTE grille », aucun regard et EXACTEMENT les
  lignes que la porte doit refuser — depuis A-1230 (03-12-2026), CALCULÉES par `lignes_que_la_porte_doit_refuser` :
  les lignes non branchées de sa portée et les BRANCHÉES que le reçu du prouveur dit REFUSÉES. TOUT VERDICT DU PASSAGE
  SIMULÉ EST RENDU SOUS GRILLE SIMULÉE : « BONNE » Validée dit ce que la porte rendra quand ces lignes seront branchées.
  E7bis : la fin des années d'examen du dépôt déplacée → NON JUGEABLE avant le regard (R4-2 ; depuis essai-rg2, fin
  décalée dès E0ter, passage @FIN_DECALEE, ⓪sexies). Sabotages S30 (fin non confrontée → E7bis) et S31 (garde-fou
  neutralisé → E5G, passage réel).
  ⓪ter LOT M1FUS7 (03-12-2026, superviseur R-759 de fusion6) : envoi « A6 », AVANT A6b, T9 (déclarations
  de la mère et des versions retouchées après J1PREP → envoi refusé avant le regard) et T8 (dernière version
  démarquée au registre, commitée → la version seule et l'envoi [0001] refusés avant le regard) ; après le regard
  solitaire, T5 (la mère le voit, sonde en lecture) et T8u (une version démarquée au disque : chaque version le voit
  encore) ; envoi « BONNE », E5quater : T7 (la garde B3 seule, en clone superficiel, refuse) ; sabotages S24 à S29.
  ⓪bis LOT M1FUS6 (03-12-2026, superviseur R-759 de fusion4) : la porte d'une fiche refuse toute
  version marquée (B1 b) — E5bis, E6bis, E7 et E8 passent donc par la porte d'un ENVOI ; envoi d'attaque « A6 » (une
  version seule refusée, puis un regard solitaire SIMULÉ sur 0001 : l'envoi entier BLOQUE, k compte la sœur, autres 1) ;
  E5quater (attaque A4 à demeure : séries changées après la déclaration → refus avant le regard) ; A1 (sonde à demeure :
  une version ajoutée après le reçu voit les regards de ses sœurs) ; N1 à N6 (fonctions de la porte sur des cas
  qu'aucun chemin vert ne joue) ; sabotages X1 à X8 du superviseur, S14 reciblé, S21 à S23 ; S17 mord par un reçu
  d'envoi porté par une autre fiche (E6bis ④) ; S18 vise E5bis. ⓪ DEPUIS LE LOT M1FUS4 (03-12-2026) : E6 juge l'envoi par `JUGER_UNE_FICHE.juger_un_envoi` (un
  appel, un reçu, un verdict par version) ; le Sharpe dégonflé est branché et « BONNE » est VALIDÉE (VERDICTS_ATTENDUS,
  calcul fixé avant le lancement) ; E5ter (une version sans déclaration → l'envoi entier NON JUGEABLE, aucun regard),
  E6bis (second regard refusé : la garde sur le reçu clos, la porte d'une version après l'envoi), E6ter (la garde sur
  un reçu d'envoi ouvert) et l'envoi « PLAFOND » (A-1173, effondrement d'ONC SIMULÉ) sont neufs ; S14 est devenu
  inerte (SABOTAGES_INERTES). Le ① ci-dessus (« ne peut pas l'être ») date du lot M1FUS3. Le garde-fou de la grille
  (A-1067) n'est toujours pas appelé par la porte (note M1FUS3) — aucun sabotage ne le vise. ① La moulinette tourne sur le fichier maître FABRIQUÉ (« --cours-du-maitre », A-952), jamais sur
  les 20 ans : le contrôle « les 20 ans ont bien été lus » de l'étape 3 de R-505 v2 n'est pas éprouvé ici. ② Le dépôt
  « origin » est un dépôt nu local : la poussée réelle vers GitHub et INSTALLER (relecture Cowork) ne sont pas jouées ;
  le commit J1PREP est posé DIRECTEMENT sur main du dépôt jetable. ③ Deux versions seulement, une tranche : le
  découpage en tranches de GitHub (DECOUPER_LA_MOULINETTE) n'est pas joué. ④ L'épreuve ne simule aucune mesure.
  ⑤ k ne dépend plus de l'ordre des jugements (lot M1FUS3) : E6 exige le même k pour toutes les versions de l'envoi,
  sans « autre stratégie jugée » (sabotage S14). ⑥ Les types
  des 30 % ne sont que deux (HAUSSE_CALME, HAUSSE_AGITEE) : les types en baisse passent « aucune opération ».
⑩ EFFET — Crée puis efface un dossier temporaire ; lance git et python.
⑪ TERMINAISON — Chaque programme lancé est borné (900 s) ; git local peut bloquer.
"""

# LA GARDE DE « JOUER » (lot P, ligne E3-SUR-GITHUB ; posée à la réunion 2 du 03-12-2026) : l'enchaîneur refuse l'étape
# « jouer » hors de GitHub sans exception DITE AVEC SA RAISON (A-835 : « chaque exception se dit avec sa raison »). Cette
# épreuve la pose pour tout son processus et ses enfants, ici ET sur GitHub (elle retire, ou peut retirer, GITHUB_* de
# l'environnement de l'enchaîneur). Le NOM de la variable est lu dans l'enchaîneur, jamais recopié (R-708) ; introuvable,
# l'épreuve s'arrête au chargement (R-734).
import os as _os_garde, re as _re_garde  # noqa: E402
_os_garde.environ[_re_garde.search(r'^VARIABLE_D_EXCEPTION = "([A-Z_]+)"', open(_os_garde.path.join(
    _os_garde.path.dirname(_os_garde.path.abspath(__file__)), "..", "programmes", "ENCHAINER_LA_MOULINETTE.py"),
    encoding="utf-8").read(), _re_garde.M).group(1)] = "répétition générale : stratégie témoin FACTICE, cours fabriqués 2024-2025, dépôt jetable (lot P, réunion 2)"
import csv
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "outils"))
import PREPARER_UNE_CHAINE_D_EPREUVE as OUTIL  # noqa: E402 — A-1258 : le figé et la saisie des fiches factices, une fois
SID, ESSAI = "RG-MERE", "E01"
ENCH = "programmes/ENCHAINER_LA_MOULINETTE.py"
EPREUVE_J = "EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py"
EPREUVE_E1 = "EPREUVES_PAR_PROPRIETES_DE_LA_CHAINE_Ven_20-11-2026.py"
TP_A_ESSAYER = ("4", "5")


def _mot_aucune(racine):
    """Le mot de la durée « sans délai », lu dans COMMUN de la copie (R-708). ⑤ SORTIE — UNE valeur. [rend: 1]
    ⑪ TERMINAISON — rend la main ou lève AttributeError (R-734). [sort: non]"""
    import importlib.util as _u
    sp = _u.spec_from_file_location("commun_rg_mot", os.path.join(racine, "programmes", "COMMUN.py"))
    m = _u.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.MOT_DE_L_HORIZON_AUCUNE
# FICHIERS DE LA MOULINETTE que la fabrication de l'épreuve J ne copie pas : réglages et étalons LUS par PREPARER,
# DECLINER, JOUER (calibrage de l'instrument sur le golden de C5, 2024-2026) et TRIER. Aucun ne porte de cours d'avant
# 2024 (le témoin du golden couvre 2024-01-02 → 2026-07-10, mesuré le 20-11-2026, E1 `fabriquer_l_etalonnage`).
FICHIERS_DE_LA_MOULINETTE = ("donnees/combinatoires/VOISINAGE.csv", "donnees/combinatoires/RECUL_MAXIMUM_DE_LA_FIN.csv",
                             "donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv")


def charger(chemin, nom):
    """Charge un module par son chemin.
    ① RÔLE — prendre le programme d'un dossier précis. ② CONTEXTE D'APPEL — partout ici. ③ ENTRÉE — chemin, nom.
    ④ CONDITIONS D'ENTRÉE — le fichier existe. ⑤ SORTIE — UNE valeur : le module. [rend: 1] ⑥ TRAITEMENT —
    spec_from_file_location, rangé dans sys.modules. ⑦ UNITÉ — —. ⑧ POURQUOI — lire la copie, jamais le dépôt.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le module. ⑪ TERMINAISON — Rend la main ; lève. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def git(d, *a):
    """Lance git dans `d` ; rend (code, sortie).
    ① RÔLE — un geste git. ② CONTEXTE D'APPEL — `chemin`. ③ ENTRÉE — dossier, arguments. ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — DEUX valeurs : le code, la sortie (texte). [rend: 2] ⑥ TRAITEMENT — subprocess, 120 s. ⑦ UNITÉ — —.
    ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de git. ⑪ TERMINAISON — Rend la main ; lève au délai.
    [sort: non]"""
    p = subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True, timeout=120)
    return p.returncode, (p.stdout + p.stderr).strip()


def lancer(racine, *args, delai=900):
    """Lance un programme python dans `racine` ; rend (code, sortie).
    ① RÔLE — une étape de la chaîne, en processus neuf. ② CONTEXTE D'APPEL — `chemin`. ③ ENTRÉE — racine, programme
    et arguments. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : code, sortie. [rend: 2] ⑥ TRAITEMENT — variables
    GITHUB_* et DEPOT_* retirées (comme l'enchaîneur) ; `python3 -B`. ⑦ UNITÉ — secondes. ⑧ POURQUOI — un module
    saboté ne survit pas à l'étape. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du programme. ⑪ TERMINAISON — borné.
    [sort: non]"""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_"))}
    p = subprocess.run([sys.executable, "-B"] + list(args), cwd=racine, capture_output=True, text=True,
                       timeout=delai, env=env)
    return p.returncode, p.stdout + p.stderr

# L'APPEL DE LA PORTE, en processus neuf, dans le dépôt : la seule ligne qui juge (aucune ligne de commande du juge
# n'existe : « un jugement est un REGARD, il ne se lance pas par mégarde », JUGER_UNE_FICHE)
JUGER = """import sys, json; sys.path.insert(0, %r + "/programmes"); import JUGER_UNE_FICHE as P
r = P.juger_une_fiche(%r, %r, "2")
print("RENDU " + json.dumps({"verdict": r.get("verdict"), "motif": r.get("motif"),
      "premier_controle_bloquant": r.get("premier_controle_bloquant"),
      "etats": {k: v.get("etat") for k, v in (r.get("controles") or {}).items()},
      "roles": {k: v.get("role") for k, v in (r.get("controles") or {}).items()},
      "pbo": ((r.get("controles") or {}).get("surapprentissage") or {}).get("valeur"),
      "k_autres": ((r.get("lu") or {}).get("k") or {}).get("autres_strategies_jugees")
      if isinstance((r.get("lu") or {}).get("k"), dict) else None,
      "raisons": (r.get("lu") or {}).get("raisons"), "regard": (r.get("lu") or {}).get("regard"), "k": ((r.get("lu") or {}).get("k") or {}).get("k")
      if isinstance((r.get("lu") or {}).get("k"), dict) else (r.get("lu") or {}).get("k")}, ensure_ascii=False, default=str))
"""

# L'APPEL DE LA PORTE D'UN ENVOI (lot M1FUS4, 03-12-2026) : toutes les versions de la marque en UN appel, UN regard
JUGER_ENVOI = """import sys, json; sys.path.insert(0, %r + "/programmes"); import JUGER_UNE_FICHE as P
rs = P.juger_un_envoi(%r, %r, %r, "2")
for v, r in rs.items():
    print("RENDU " + json.dumps({"version": v, "verdict": r.get("verdict"), "motif": r.get("motif"),
      "premier_controle_bloquant": r.get("premier_controle_bloquant"),
      "etats": {k: x.get("etat") for k, x in (r.get("controles") or {}).items()},
      "roles": {k: x.get("role") for k, x in (r.get("controles") or {}).items()},
      "pbo": ((r.get("controles") or {}).get("surapprentissage") or {}).get("valeur"),
      "dsr": ((r.get("controles") or {}).get("sharpe_degonfle") or {}).get("valeur"),
      "groupes": (((r.get("controles") or {}).get("sharpe_degonfle") or {}).get("detail") or {}).get("nombre_d_essais"),
      "methode_du_nombre_d_essais": (((r.get("controles") or {}).get("sharpe_degonfle") or {}).get("detail") or {}).get(
          "methode_du_nombre_d_essais"),
      "raison_de_la_methode": (((r.get("controles") or {}).get("sharpe_degonfle") or {}).get("detail") or {}).get(
          "raison_de_la_methode"),
      "k_autres": ((r.get("lu") or {}).get("k") or {}).get("autres_strategies_jugees")
      if isinstance((r.get("lu") or {}).get("k"), dict) else None,
      "raisons": (r.get("lu") or {}).get("raisons"), "regard": (r.get("lu") or {}).get("regard"),
      "envoi": (r.get("lu") or {}).get("envoi"), "k": ((r.get("lu") or {}).get("k") or {}).get("k")
      if isinstance((r.get("lu") or {}).get("k"), dict) else (r.get("lu") or {}).get("k")}, ensure_ascii=False, default=str))
"""
# LA GARDE DU REGARD UNIQUE, appelée seule sur le reçu d'un envoi CLOS (lot M1FUS4) : elle doit refuser
GARDE_SUR_RECU_CLOS = """import sys; sys.path.insert(0, %r + "/programmes"); import JUGE_DES_STRATEGIES as JS
try:
    JS._garde_du_regard_unique(%r, %r, %r, (%r, %r), (%r, %r), trente=(%r, %r))
    print("GARDE PASSE")
except JS.RegardNonInscrit as e:
    print("GARDE REFUSE " + str(e))
"""

# LA GARDE SUR UN REÇU D'ENVOI OUVERT (lot M1FUS4) : un reçu d'envoi préenregistré (comme la porte l'écrit), puis la
# garde pour chaque fiche nommée ; rend une ligne « GARDE <fiche> PASSE|REFUSE »
GARDE_SUR_RECU_OUVERT = """import sys; sys.path.insert(0, %r + "/programmes")
import JUGE_DES_STRATEGIES as JS, TENIR_LE_REGISTRE_DES_ESSAIS as TR, CONTRATS_DES_FICHIERS as C
D, mere, versions, b0, b1, qui = %r, %r, %r, %r, %r, %r
nom = TR.preenregistrer(D, mere, {"empreinte_des_reglages": "0" * 16, "periode": b0 + ".." + b1, "bareme": "REEL"},
                        famille=C.FAMILLE_D_UN_ENVOI, octets={C.LIBELLE_D_UNE_VERSION_DE_L_ENVOI + v: ["x", "y"]
                                                               for v in versions})
for f in qui:
    try:
        JS._garde_du_regard_unique(f, b0, b1, (b0, b1), (D, nom), trente=(b0, b1))
        print("GARDE %%s PASSE" %% f)
    except JS.RegardNonInscrit as e:
        print("GARDE %%s REFUSE %%s" %% (f, str(e)[-120:]))
"""


# LES ÉPREUVES DE FONCTIONS DANS LE DÉPÔT JETABLE (lot M1FUS6, non bloquants N1 à N6 du superviseur R-759 du
# 03-12-2026) : chacune confronte UNE fonction de la porte à un cas qu'aucun chemin vert ne joue, et rend une ligne
# « CAS <nom> <OK|ECHEC> <détail> ». Les fichiers touchés sur le disque sont remis à l'octet (rien n'est commité).
FONCTIONS_DE_LA_PORTE = """import sys, os, json, hashlib; sys.path.insert(0, %r + "/programmes")
import JUGER_UNE_FICHE as P, CONTRATS_DES_FICHIERS as C, MODULE_JUGEMENT as J, DECLARER_LES_VERSIONS as DLV
D, versions, marque, frontiere, derniere = %r, %r, %r, %r, %r
fiches = C.lire_les_fiches(D)
def dire(nom, ok, detail):
    print("CAS %%s %%s %%s" %% (nom, "OK" if ok else "ECHEC", str(detail)[:200].replace(chr(10), " ")))
def etats():
    return {v: {"fiche": fiches[v], "decl": C.declaration_de_la_fiche(D, v, "9999-12-31T23:59:59+00:00")} for v in versions}
# N2a, N2b — l'envoi refusé quand les années d'examen, ou la date de déclaration, diffèrent entre versions (X2)
for cle, autre in (("annees_d_examen", frontiere + ".." + frontiere), ("date_declaration", "2026-01-01T00:00+01:00")):
    e = etats(); e[versions[-1]]["decl"] = dict(e[versions[-1]]["decl"], **{cle: autre})
    r, s = P._refus_de_l_envoi(D, marque, versions, e)
    dire("N2_" + cle, ("mêmes " + cle) in r and s == {}, r)
# N2c — l'envoi refusé quand les séries d'une version diffèrent de celles des autres (X3) ; le fichier est remis
f = os.path.join(D, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=versions[-1])); avant = open(f, "rb").read()
try:
    open(f, "ab").write(avant.splitlines(True)[-1])
    r, s = P._refus_de_l_envoi(D, marque, versions, etats())
finally:
    open(f, "wb").write(avant)
dire("N2_series", "diffèrent" in r and s == {}, r)
dire("N2_temoin", P._refus_de_l_envoi(D, marque, versions, etats()) [0] == "", "l'envoi intact doit passer")
# N1 — une séance des 30 %% dans les séries : la PBO refuse (elle ne voit jamais les 30 %%) (X8). FORME A-1294
# (05-12-2026) : la séance s'ajoute au DERNIER MORCEAU de la chaîne, et le relevé de la version est refait par
# l'écrivain officiel : le refus doit être celui de la FRONTIÈRE, pas celui d'une empreinte (morceau et relevé remis)
ch = P.VC.dossier(D, *marque); mo = P.KR.morceaux_temoignes(ch)[0]
f = os.path.join(D, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=versions[0])); avant = open(f, "rb").read()
f_m = os.path.join(ch, mo[-1][1]); avant_m = open(f_m, "rb").read()
m0, r0 = P._surapprentissage(D, fiches[versions[0]], None)
try:
    der = avant_m.decode().splitlines()[-1].split(",")
    open(f_m, "ab").write((",".join([der[0], derniere] + der[2:]) + chr(10)).encode())
    P.KR.ecrire_le_releve_des_morceaux(D, ch, [versions[0]])
    m1, r1 = P._surapprentissage(D, fiches[versions[0]], None)
finally:
    open(f_m, "wb").write(avant_m)
    open(f, "wb").write(avant)
dire("N1_pbo_30", m0 is not None and m1 is None and "frontière" in r1, "sans : %%s · avec une séance du %%s : %%s %%s" %% (
     m0 and m0.get("pbo"), derniere, m1 and m1.get("pbo"), r1))
# N3 — la tête du journal d'un envoi : la MOINS favorable des versions jugées (X4)
M = C.MOTS_DU_VERDICT
cas3 = {"a": {"verdict": M[0]}, "b": {"verdict": M[2]}, "c": {"verdict": M[3]}}
cas3b = {"a": {"verdict": M[3]}, "b": {"verdict": M[3]}}
dire("N3_tete", P._verdict_de_tete(["a", "b", "c"], cas3) == "b" and P._verdict_de_tete(["a", "b"], cas3b) == "a",
     (P._verdict_de_tete(["a", "b", "c"], cas3), P._verdict_de_tete(["a", "b"], cas3b)))
# N4 — MESURES : le Sharpe dégonflé d'un envoi d'UNE version, un seul groupe (N = 1 : la barre est 0, la PSR) ; la PBO
# d'une seule version (refusée : « il en faut au moins deux »)
import random
g = random.Random(4); r30 = [g.gauss(0.004, 0.014) for _ in range(152)]
m4, r4 = J.mesurer_le_sharpe_degonfle_par_groupes(r30, [[r30]], versions_envoyees=1)
dire("N4_un_groupe", m4 is not None and m4["nombre_d_essais"] == 1 and m4["sharpe_du_meilleur_hasard"] == 0.0,
     "p %%s, barre %%s, N %%s" %% (m4 and round(m4["probabilite"], 6), m4 and m4["sharpe_du_meilleur_hasard"],
                                 m4 and m4["nombre_d_essais"]))
# FORME A-1294 : chaque MORCEAU ne garde que les lignes de la version, le relevé est refait par l'écrivain officiel
f = os.path.join(D, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=versions[0])); avant = open(f, "rb").read()
avants = {x: open(os.path.join(ch, x), "rb").read() for _k, x in mo}
try:
    for x, b in avants.items():
        lignes = b.decode().splitlines(True)
        open(os.path.join(ch, x), "w", encoding="utf-8").write(
            "".join(lignes[:1] + [l for l in lignes[1:] if l.startswith(versions[0] + ",")]))
    P.KR.ecrire_le_releve_des_morceaux(D, ch, [versions[0]])
    # lot R3A : depuis E3-PBO-TOUTES (lot M2), une fiche MARQUÉE de moulinette voit TOUTES les versions jouées de son
    # envoi (les autres entrent en séries plates) ; le cas « une seule version » n'existe donc que pour une fiche NON
    # marquée — la même fiche, sa marque ôtée (avant ce lot, N4 n'était jamais atteint : « E2 jouer » rougissait)
    m5, r5 = P._surapprentissage(D, dict(fiches[versions[0]], **{C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: ""}), None)
    m5m, r5m = P._surapprentissage(D, fiches[versions[0]], None)
finally:
    for x, b in avants.items():
        open(os.path.join(ch, x), "wb").write(b)
    open(f, "wb").write(avant)
dire("N4_pbo_une_version", m5 is None and "au moins deux" in r5 and m5m is not None,
     "%%s · marquée : %%s" %% (r5, m5m and m5m.get("nombre_d_essais")))
# N6 — garde 5b : la date identique, UN AUTRE champ différent → la version est refusée (X6)
base6 = DLV.ligne_de_la_version(D, versions[0])
autre = [c for c in C.DECLARATION_DATEE if c not in ("fiche_id", "date_declaration")][-1]
e6, r6 = P._declaration_de_version_refusee(D, fiches[versions[0]], dict(base6, **{autre: str(base6.get(autre)) + " (changé)"}))
e6t, _r = P._declaration_de_version_refusee(D, fiches[versions[0]], dict(base6))
dire("N6_5b_" + autre, autre in (e6 or []) and not e6t, "écarts %%s · témoin %%s" %% (e6, e6t))
"""

# LA SONDE A1 DU SUPERVISEUR (lot M1FUS6) : une version de la même marque ajoutée au registre APRÈS le reçu d'envoi
# voit les mêmes regards que ses sœurs (l'unité du regard) ; rend « REGARDS <json> »
# UN REÇU D'ENVOI COMPTE POUR CHACUNE DE SES VERSIONS, MÊME QUAND SA FICHE N'EST PAS LEUR MÈRE (lot M1FUS6) : depuis
# l'unité du regard, la mère est toujours du périmètre d'une version, et le reçu se voyait par elle ; ce reçu-ci porte
# une AUTRE fiche (BONNE-A) : seule la règle « une de ses versions » de `_regards_dans` le voit (sabotage S17)
RECU_D_UNE_AUTRE_FICHE = """import sys, json; sys.path.insert(0, %r + "/programmes")
import TENIR_LE_REGISTRE_DES_ESSAIS as TR, CONTRATS_DES_FICHIERS as C
D, autre, v, annees = %r, %r, %r, %r
nom = TR.preenregistrer(D, autre, {"empreinte_des_reglages": "17" * 8, "periode": annees, "bareme": "REEL"},
                        famille=C.FAMILLE_D_UN_ENVOI, octets={C.LIBELLE_D_UNE_VERSION_DE_L_ENVOI + v: ["x", "y"]})
print("RECU " + json.dumps([nom, TR.regards_sur_les_annees(D, annees, v)]))
"""

SONDE_A1 = """import sys, json; sys.path.insert(0, %r + "/programmes"); import TENIR_LE_REGISTRE_DES_ESSAIS as T
D, annees, qui = %r, %r, %r
print("REGARDS " + json.dumps({f: T.regards_sur_les_annees(D, annees, f) for f in qui}))
"""

# UN REGARD SOLITAIRE SUR UNE VERSION, INSCRIT PAR UN AUTRE CHEMIN QUE LA PORTE (attaque A6 du superviseur, lot
# M1FUS6) : depuis la réparation B1 (b), `juger_une_fiche` refuse une fiche marquée ; un regard d'avant la réparation,
# ou d'un autre programme, peut pourtant exister au registre des essais — il est SIMULÉ ici, préenregistré et fermé
# par un résultat « NON TRANCHÉE » comme la porte l'aurait écrit
REGARD_SOLITAIRE = """import sys; sys.path.insert(0, %r + "/programmes")
import TENIR_LE_REGISTRE_DES_ESSAIS as TR, CONTRATS_DES_FICHIERS as C
D, v = %r, %r
decl = C.declaration_de_la_fiche(D, v, "9999-12-31T23:59:59+00:00")
nom = TR.preenregistrer(D, v, {"empreinte_des_reglages": "a6" * 8, "periode": decl["annees_d_examen"],
                               "bareme": decl["bareme"]}, declaration=decl)
TR.inscrire_le_resultat(D, nom, resultat={"verdict": C.MOTS_DU_VERDICT[2], "motif": "DONNÉES DE CHOIX",
                                          "premier_controle_bloquant": "regard_unique"})
print("SOLITAIRE " + nom)
"""

# LA GARDE B3 SEULE, DANS UN CLONE SUPERFICIEL (lot M1FUS7, non bloquant T7 du superviseur R-759) : en clone de
# profondeur 1, le commit racine « ajoute » tout fichier ; la garde doit le voir ELLE-MÊME, sans dépendre de la garde
# de la déclaration engagée ; rend « B3 <raison> »
B3_SEULE = """import sys, hashlib; sys.path.insert(0, %r + "/programmes")
import JUGER_UNE_FICHE as P, CONTRATS_DES_FICHIERS as C
D, v = %r, %r
rel = C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v)
e = hashlib.sha256(open(D + "/" + rel, "rb").read()).hexdigest()[:16]
print("B3 " + repr(P._series_fixees_au_commit_j1prep(D, v, rel, e)))
"""


def demarquer(f_reg, version):
    """Réécrit le registre des stratégies par DictWriter, la colonne de la marque de `version` remplacée (attaque T8).
    ① RÔLE — le démarquage du superviseur R-759 (T8), tel qu'un agent le ferait sans le vouloir. ② CONTEXTE D'APPEL —
    `chemin`, envoi « A6 », étapes T8 et T8u. ③ ENTRÉE — le chemin du registre, la version. ④ CONDITIONS D'ENTRÉE — la
    version au registre. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — DictReader, la colonne « origine » de la version
    mise à « copie manuelle », DictWriter (en-tête et ordre gardés). ⑦ UNITÉ — —. ⑧ POURQUOI — T8 mesurée sur
    aba082222 : la marque se lisait sur cette colonne, au disque. ⑨ CE QUI CLOCHE — le nom de la colonne est écrit ici
    (celui de CONTRATS.COLONNE_DE_LA_MARQUE_DE_MOULINETTE, confronté par l'appelant). ⑩ EFFET — réécrit le fichier.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    with open(f_reg, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete_r, rows = lecteur.fieldnames, list(lecteur)
    for r in rows:
        if r["id"] == version:
            r["origine"] = "copie manuelle"
    with open(f_reg, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete_r, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def cas_lus(dit):
    """Lit les lignes « CAS <nom> <OK|ECHEC> <détail> » d'une épreuve de fonctions ; rend {nom : (état, détail)}.
    ① RÔLE — relire FONCTIONS_DE_LA_PORTE. ② CONTEXTE D'APPEL — `chemin`, étapes N1 à N6. ③ ENTRÉE — la sortie.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT — découper.
    ⑦ UNITÉ — —. ⑧ POURQUOI — une ligne par cas. ⑨ CE QUI CLOCHE — un cas absent n'est pas une ligne : l'appelant
    exige chaque nom. ⑩ EFFET — aucun. ⑪ TERMINAISON — rend la main. [sort: non]"""
    lus = {}
    for l in dit.splitlines():
        if l.startswith("CAS "):
            m = l.split(" ", 3)
            lus[m[1]] = (m[2], m[3] if len(m) > 3 else "")
    return lus


class Rouge(Exception):
    """Une étape du chemin n'a pas fait ce qu'elle devait : son nom et ce qui a été lu.
    ① RÔLE — porter l'écart d'une étape. ② CONTEXTE D'APPEL — levée par `exiger` et `chemin`, rangée par `un_passage`.
    ③ ENTRÉE — un texte « E<n> : … ». ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — — [rend: —] ⑥ TRAITEMENT — —. ⑦ UNITÉ — —.
    ⑧ POURQUOI — distinguer un écart (rouge) d'un contrôle qui n'a pas tourné (R-734). ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —. ⑪ TERMINAISON — —. [sort: —]"""


def exiger(etape, vrai, detail):
    """Lève Rouge si `vrai` est faux.
    ① RÔLE — le contrôle par programme de chaque étape (A-1077 : « un contrôle par programme qui rougit à la moindre
    différence »). ② CONTEXTE D'APPEL — `chemin`. ③ ENTRÉE — l'étape (« E3 »), le booléen, ce qui a été lu.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur. [rend: 0] ⑥ TRAITEMENT — lever. ⑦ UNITÉ — —.
    ⑧ POURQUOI — le premier écart arrête le chemin : la suite lirait un état faux. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — aucun. ⑪ TERMINAISON — Rend la main ou lève Rouge. [sort: non]"""
    if not vrai:
        raise Rouge("%s : %s" % (etape, str(detail)[:600]))


def ecrire_csv(chemin, entete, lignes):
    """Écrit un CSV (fin de ligne « \\n »). ① RÔLE — un fichier de l'épreuve. ② CONTEXTE D'APPEL — `chemin`.
    ③ ENTRÉE — chemin, en-tête, dictionnaires. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: 0]
    ⑥ TRAITEMENT — DictWriter. ⑦ UNITÉ — —. ⑧ POURQUOI — —. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit.
    ⑪ TERMINAISON — Rend la main. [sort: non]"""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=entete, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def chemin(source, base, sabotage="", envoi="BONNE", grille="simulee", jusqu_a_e6=False, decalage=None):
    """Joue le chemin E0 → E8 dans `base` ; rend le relevé des étapes et le verdict de chaque version.

    ① RÔLE — Le parcours entier, chaque étape confrontée à ce qu'elle doit lire et écrire.
    ② CONTEXTE D'APPEL — `main`, une fois par passage vert, puis une fois par sabotage (processus neuf), toujours par
      `un_passage`, qui traduit le jeton du passage (PASSAGES) en `envoi`, `grille` et `decalage`.
    ③ ENTRÉE — `source` : la racine du clone (programmes copiés depuis elle) · `base` : un dossier vide · `sabotage` :
      un nom de SABOTAGES, ou "" · `envoi` : « BONNE », « REFUSEE », « PLAFOND » ou « A6 » (« BONNE » et « REFUSEE » :
      les cours de l'épreuve J tels quels, ou ceux de `cours_du_temoin_refuse`) · `grille` : « simulee » (le passage
      simulé, E5G sauté) ou « reelle » (la vraie grille posée juste après `fabriquer` ; envoi « BONNE » seulement) —
      en-tête, ⓪quinquies · `jusqu_a_e6` : vrai pour s'arrêter après E6 (EQ-RG, A-1294) · `decalage` : None, ou une
      constante du dépôt jetable décalée DÈS E0ter, avant toute déclaration (essai-rg2, ⓪sexies de l'en-tête) :
      « frontiere+1 » (FRONTIERE_70_30_DECIDEE à la séance d'après : E7) ou « fin-1 » (FIN_DES_ANNEES_D_EXAMEN_DECIDEE
      à la séance d'avant : E7bis sous grille simulée, E7G sous grille réelle) ; la fiche et sa déclaration gardent
      la frontière `dates[rang]` et la fin `dates[-1]`.
    ④ CONDITIONS D'ENTRÉE — git ; `grille` est « simulee » ou « reelle », et « reelle » va avec l'envoi « BONNE » ;
      un `decalage` n'existe qu'avec l'envoi « BONNE », « frontiere+1 » seulement sous grille simulée, « fin-1 » sous
      les deux (sinon ValueError, avant tout geste : un contrôle qui ne peut pas tourner, R-734). Exemple refusé :
      `decalage="frontiere+1"` avec `grille="reelle"` — aucune étape ne l'attend.
    ⑤ SORTIE — UNE valeur : {etapes : [(étape, ce qui a été lu)], verdicts : {version : (verdict, motif, états)}}.
      [rend: 1]
    ⑥ TRAITEMENT — E0 dépôt fabriqué (épreuve J) avec son dépôt nu « origin » · E1 la mère au registre et SA
      déclaration (`DECLARER_UNE_STRATEGIE.preparer_une_declaration` puis `ajouter_une_declaration`), commitées et
      poussées sur main · E2 la moulinette par l'enchaîneur, sur une copie SANS .git (preparer --cours-du-maitre,
      decliner, jouer 0 1, assembler, trier) · E3 le tri relu : frontière 70/30 = celle déclarée, cours joués = le
      maître fabriqué, versions retenues · E4 T1+J1PREP (`PREPARER_J1PREP.preparer`) dans le dépôt, commit « J1PREP »,
      poussé sur main · E5 la déclaration de chaque version relue par LA lecture de la porte (`lire_la_declaration`) :
      COMPLETE · E6 `JUGER_UNE_FICHE.juger_une_fiche(depot, version, "2")`, en processus neuf, pour chaque version,
      confronté à VERDICT_ATTENDU · E8 un type du figé changé après la déclaration → NON JUGEABLE (epoques) SANS
      regard (exigence E1 du superviseur R-759). E0 fabrique aussi l'indice, pose la frontière et la fin du dépôt
      jetable et fige les types. Lot M1FUS3 : E5bis une version re-déclarée à une autre date que sa mère → la porte
      rend NON JUGEABLE (date_declaration) SANS regard, puis la ligne est retirée (git revert) ; E6 confronte chaque
      version au verdict de SON envoi et exige le même k, sans « autre stratégie jugée », pour toutes ; E8 ne se joue
      que sur l'envoi « BONNE ». Passage réel (essai-rg, ⓪quinquies de l'en-tête) : la vraie grille posée juste après
      `fabriquer` ; E0 à E5 ; E5G ; arrêt. PASSAGES DÉCALÉS (essai-rg2, ⓪sexies) : E0 à E5 avec la constante décalée
      dès E0ter, puis UNE porte (E7, E7bis ou E7G, `passage_decale_apres_e5`), arrêt. LA GARDE DU CODE JUGÉ
      (essai-rg2) : à E1, juste après les gestes git, la photo des octets des 39 fichiers et du signal
      (`photographier_le_code`), ancrée à l'empreinte de la déclaration de la mère ; avant chaque porte,
      `verifier_le_code_declare` (étape « GARDE_CODE »).
    ⑦ UNITÉ — Des séances ; des euros.
    ⑧ POURQUOI — A-1077.
    ⑨ CE QUI CLOCHE — voir l'en-tête.
    ⑩ EFFET — Écrit sous `base`.
    ⑪ TERMINAISON — Rend la main ; lève Rouge (une étape a dévié) ou une exception (un contrôle n'a pas pu tourner).
      [sort: non]
    """
    if grille not in ("simulee", "reelle") or (grille == "reelle" and envoi != "BONNE"):
        raise ValueError("passage impossible : grille %r, envoi %r (le passage réel ne joue que l'envoi BONNE)"
                         % (grille, envoi))
    if decalage not in (None, "frontiere+1", "fin-1") or (decalage and envoi != "BONNE") or (
            decalage == "frontiere+1" and grille != "simulee"):
        raise ValueError("passage impossible : décalage %r, envoi %r, grille %r (un décalage ne va qu'avec l'envoi "
                         "BONNE ; « frontiere+1 » seulement sous grille simulée)" % (decalage, envoi, grille))
    rel = []
    J = charger(os.path.join(ICI, EPREUVE_J), "epreuve_j_pour_rg")
    D, W = os.path.join(base, "depot"), os.path.join(base, "copie_moulinette")
    os.makedirs(D)
    # ── E0 · LE DÉPÔT FABRIQUÉ, son « origin » nu local ─────────────────────────────────────────────────────────────
    cours_de_l_indice = None                      # l'indice se fabrique sur les cours du dépôt…
    if envoi == "REFUSEE":                        # les 30 % fabriqués pour échouer, avant l'écriture des cours
        cours_de_l_indice = J.cours_fabriques(J.seances(source))[0]   # … sauf ici : le marché reste celui de « BONNE »
        J.cours_fabriques = lambda dates, *, _o=J.cours_fabriques: cours_du_temoin_refuse(dates, _o)
    J.fabriquer(source, D)
    # E0 · LE PASSAGE RÉEL (essai-rg, voie (i) du superviseur R-759 du 04-12-2026 ; ⓪quinquies de l'en-tête) : la VRAIE
    # grille remplace la simulée posée par `fabriquer`, ICI, avant les sabotages du code et avant toute déclaration
    # (E1, J1PREP) — les déclarations prennent l'empreinte du juge sur le code que la porte jugera, comme en production.
    # La remettre plus tard rend NON JUGEABLE « empreinte_code_juge » (REU9 §2) : CONTROLER_LA_GRILLE.py est l'un des
    # 39 fichiers de l'empreinte depuis A-1257. Le commit d'E1 (« add -A ») l'engage avec la mère.
    if grille == "reelle":
        poser_la_grille(D, source, simulee=False)
    # E0 · B1 (lot M1FUS10, superviseur R-759) : la table synthétique du dépôt jetable perd toute clé que porte le
    # fichier des seuils en attente — comme la vraie porte, le juge les lit dans CE fichier (copié de la source) ; ainsi
    # « REFUSEE » n'est RÉFUTÉE que si le vrai fichier porte refutation_borne_haute (avant : la table synthétique la
    # portait, et la répétition atteignait RÉFUTÉE quand la porte réelle ne le pouvait pas)
    # A-1679 : sauf sous la grille réelle, où le REGISTRE du dépôt jetable est alors le VRAI (la loi y vit) : lui retirer des
    # lignes casserait la loi que la porte lit
    if grille != "reelle":
        retirer_de_la_table_les_seuils_en_attente(D, source)
    # E0 · LA LARGEUR D'ESSAI (lot essai-largeur, 05-12-2026 ; superviseur R-759 du 05-12-2026 à 03h58, condition ⑤) :
    # la vraie ligne vaut « EN ATTENTE DU BANC (A-1301) » et TRIER rend 1 sur elle (passage GitHub 47461819801 : les 8
    # chemins rouges à « E2 trier », les 45 sabotages NON ÉPROUVÉS). Le SEUL écrivain d'essai (le banc de la source)
    # la pose dans le dépôt JETABLE, ICI : avant S32 et avant E1, dont le commit « add -A » l'engage avec la mère dans
    # ce dépôt, poussé à son nu LOCAL seulement. Il refuse le vrai dépôt (liens, dépôt commun, ligne déjà chiffrée).
    # LOT C9a (05-12-2026 ; C9-20 et SC-1, superviseur R-759 SUPERVISEUR_C9.md) : D est déclaré JETABLE par son
    # fabricant (`fabriquer` de l'épreuve J, juste après `git init`, avant tout commit) ; la RG le redemande (accepté
    # tel quel : déjà jetable), puis prend la largeur par `largeur_pour_une_epreuve` — la VRAIE si la ligne est chiffrée,
    # la largeur d'essai sinon.
    _banc_rg = charger(os.path.join(source, "programmes", "BANC_DES_STRATEGIES_SIMULEES.py"), "banc_largeur_rg")
    _banc_rg.declarer_une_racine_jetable(D)
    _banc_rg.largeur_pour_une_epreuve(D)
    if sabotage == "S32_refutation_illisible_au_fichier":   # la ligne du fichier rendue illisible : RÉFUTÉE perdue
        f_s = os.path.join(D, "donnees", "SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv")
        texte_s = open(f_s, encoding="utf-8").read()
        # lot V (03-12-2026) : la valeur n'est plus épelée (0,05 devenu 0,025, A-1074 au sens bilatéral) — toute valeur
        import re as _re
        if len(_re.findall(r'^refutation_borne_haute,"[^"]*",', texte_s, _re.M)) != 1:
            raise RuntimeError("sabotage S32 non applicable")
        open(f_s, "w", encoding="utf-8").write(_re.sub(r'^refutation_borne_haute,"[^"]*",',
                                                       'refutation_borne_haute,"—",', texte_s, flags=_re.M))
    for f in FICHIERS_DE_LA_MOULINETTE:
        os.makedirs(os.path.dirname(os.path.join(D, f)), exist_ok=True)
        shutil.copyfile(os.path.join(source, f), os.path.join(D, f))
    dates = J.seances(source)
    if sabotage == "S0_cours_d_avant_2024":       # une séance de 2023 glissée dans les cours fabriqués (A-945)
        with open(os.path.join(D, "donnees", "cours_maitre.csv"), "a", encoding="utf-8") as f:
            f.write("AIRBUS,2023-12-29,100.0,100.4,99.6,100.0,100000,google\n")
    with open(os.path.join(D, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
        lues = sorted({l["date"] for l in csv.DictReader(f)})
    exiger("E0", lues == dates and lues[0] == J.DEBUT and lues[-1] <= J.FIN and not any(d < "2024" for d in lues),
           "cours fabriqués : %d séances %s → %s" % (len(lues), lues[:1], lues[-1:]))
    rel.append(("E0 dépôt fabriqué", "cours_maitre.csv fabriqué : %d séances, %s → %s ; origin = dépôt nu local"
                % (len(lues), lues[0], lues[-1])))
    rang = int(0.70 * len(dates))                 # R-505 v2, LES MOTS : la séance de rang int(0,70 × nombre)
    frontiere = dates[rang]
    # E0bis · L'INDICE DU DÉPÔT JETABLE EST FABRIQUÉ (jamais l'indice réel) : la moyenne des trois clôtures fabriquées,
    # aux séances fabriquées ; il REMPLACE la copie de l'indice réel posée par `fabriquer` (épreuve J), avant tout usage
    indice_fabrique(D, cours_de_l_indice)
    # E0ter · LA FRONTIÈRE DÉCIDÉE DU DÉPÔT JETABLE : CONTRATS.FRONTIERE_70_30_DECIDEE vit dans le dépôt ; la copie jetable
    # porte SA valeur, celle de ses cours fabriqués (le juge, inchangé, refuse toute autre frontière que celle du dépôt).
    # PASSAGES DÉCALÉS (essai-rg2, ⓪sexies) : la constante décalée est posée ICI, avant toute déclaration — le seul
    # moment où changer l'un des 39 fichiers du juge reste couvert par l'empreinte des déclarations (RG_E7G §2 : posée
    # après E1, la porte sort sur « empreinte_code_juge » et ne confronte jamais la frontière). La variable `frontiere`
    # reste `dates[rang]` : c'est la frontière de la FICHE, celle que la déclaration et le tri portent.
    poser_la_frontiere(D, dates[rang + 1] if decalage == "frontiere+1" else frontiere,
                       dates[-2] if decalage == "fin-1" else dates[-1])
    # (la grille SIMULÉE branchée est posée par `fabriquer` de l'épreuve J, avant tout : lot M1FUS8 ; au passage réel,
    # la vraie la remplace juste après `fabriquer`, plus haut)
    # E0quater · LES QUATRE TYPES FIGÉS, tirés de l'indice FABRIQUÉ par le programme du dépôt (option `figer`) — par
    # l'outil commun (A-1258, R-708), qui exige un figé couvrant exactement les séances fabriquées.
    # SOUS S1 SEULEMENT, la COPIE du contrat nomme ce figé, comme elle porte SA frontière (A-1258 ③, NR-3) : la mère
    # sans déclaration lit le figé du contrat, et au dépôt réel ce figé EXISTE (celui de l'indice réel) — S1 doit donc
    # tomber là où la vraie chaîne tomberait, à J1PREP (E4), et non sur un figé absent (E2, réunion 6). PARTOUT AILLEURS
    # le contrat du dépôt jetable garde le figé réel, ABSENT ici : c'est ce qui fait mordre S34 (l'option de la
    # déclaration retirée → JOUER lit le figé du contrat → « E2 jouer ») ; nommé partout, S34 restait vert (mesuré le
    # 04-12-2026, essai-nr1). DÉLÉGUÉ — À REVOIR PAR JEAN-LUC (A-1160).
    try:
        case_du_fige, fige = OUTIL.figer_les_types_de_l_indice(D, dates, FIGE, lambda *a: lancer(D, *a))
        if sabotage == "S1_mere_non_declaree":
            OUTIL.nommer_le_fige_au_contrat(D, case_du_fige)
    except RuntimeError as e:
        exiger("E0", False, str(e))
    with open(os.path.join(D, FIGE), encoding="utf-8") as f:
        par_type = __import__("collections").Counter(l["type"] for l in csv.DictReader(f) if l["date"] >= frontiere)
    rel.append(("E0 indice, frontière, types", "indice FABRIQUÉ %d séances · frontière de la fiche %s · décalage du "
                "dépôt jetable %s · figé %s @ %s · types des 30 %% : %s" % (
                    len(dates), frontiere, decalage or "aucun", FIGE, fige["empreinte_sortie"], dict(par_type))))
    # RECALÉ LE 28-12-2026 (A-1668) ① LE PLANCHER D'ACHATS du dépôt jetable : ce monde ne dure que deux ans, et la première année n'a pas de
    # météo ; 12 achats seulement sont comparables. Le plancher de 20 descend à 5 ICI, avant toute déclaration, comme la frontière ; le vrai
    # plancher s'éprouve dans EPREUVES_DE_LA_METEO_EGALE (COMPTE). ② LES DIVIDENDES ET LES TAXES qu'exige l'étalon de C5 sont posés dans le dépôt
    # AVANT la déclaration, et non plus dans la seule copie de la moulinette : le juge rejoue le réglage et refuse un gain différent.
    f_p = os.path.join(D, "programmes", "MODULE_JUGEMENT.py")
    texte_p = open(f_p, encoding="utf-8").read()
    if texte_p.count("ACHATS_MINIMUM_A_METEO_EGALE = 20 ") != 1:
        raise RuntimeError("plancher d'achats introuvable dans MODULE_JUGEMENT.py")
    open(f_p, "w", encoding="utf-8").write(texte_p.replace("ACHATS_MINIMUM_A_METEO_EGALE = 20 ", "ACHATS_MINIMUM_A_METEO_EGALE = 5 "))
    E1 = charger(os.path.join(ICI, EPREUVE_E1), "epreuve_e1_pour_rg")
    E1.completer_r_pour_l_etalon(source, D)
    for nom_s, gestes in SABOTAGES_DU_CODE.items():
        if sabotage != nom_s and not (envoi == "PLAFOND" and nom_s == "@PLAFOND"):
            continue
        for fichier_s, avant, apres in (gestes if isinstance(gestes, list) else [gestes]):
            f_s = os.path.join(D, "programmes", fichier_s)
            texte = open(f_s, encoding="utf-8").read()
            if texte.count(avant) != 1:
                raise RuntimeError("sabotage %s non applicable (%d occurrences)" % (nom_s, texte.count(avant)))
            open(f_s, "w", encoding="utf-8").write(texte.replace(avant, apres))
    sys.path.insert(0, os.path.join(D, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    import DECLARER_UNE_STRATEGIE as DS
    # ── E1 · LA MÈRE ET SA DÉCLARATION, sur main ──────────────────────────────────────────────────────────────────
    reg = os.path.join(D, C.REGISTRE_DES_STRATEGIES)
    with open(reg, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f)
        entete, lignes = lecteur.fieldnames, list(lecteur)
    # LA MÈRE N'EST PAS UNE VERSION (10-12-2026, superviseur R-759 sur 4b7de7e17) : depuis A-1375, les fiches de
    # l'épreuve J portent la MARQUE de moulinette de leur chaîne d'épreuve (« MOULINETTE (A-919) BONNE-A J ») ; recopiée
    # telle quelle, elle faisait prendre RG-MERE pour une version de la chaîne CHAINE_BONNE-A_J, et la porte A-919 du
    # juge la refusait (« chaîne pas faite ») : le calibrage de JOUER tombait à « E2 jouer ». La case de la marque est
    # vidée ; tout le reste de BONNE-A est gardé (univers compris : la composition du jour, A-1376).
    mere = dict([l for l in lignes if l["id"] == "BONNE-A"][-1], id=SID, nom="répétition générale " + SID,
                note="répétition générale A-1077 — FACTICE", **{C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: ""})
    with open(reg, "a", encoding="utf-8", newline="") as f:
        csv.DictWriter(f, fieldnames=entete, lineterminator="\n").writerow(mere)
    # LA SAISIE DES FICHES FACTICES (A-1258, R-708) : l'outil commun pose cas 2, part regardée « aucune », règle
    # d'univers du 2026-11-01, lignée « aucune », un paramètre libre, aucun témoin — les cases de la répétition
    saisie = OUTIL.saisie_d_une_fiche_factice(
                  D, SID, "répétition générale A-1077", periode_conception="%s..%s" % (dates[0], dates[rang - 1]),
                  annees_d_examen="%s..%s" % (frontiere, dates[-1]),
                  # LA GRILLE DÉCLARÉE (lot M2, E1-VERSIONS-DECLAREES, A-1199, A-541 ; réunion 2) : JOUER refuse une
                  # version absente de la grille de la déclaration datée — celle du tableau des variables ci-dessous
                  reglages=json.dumps({"tp": list(TP_A_ESSAYER), "grille": {
                      "tp": list(TP_A_ESSAYER), "sl": ["2.5"], "horizon": ["20", _mot_aucune(D)],
                      "quand_jouer": ["toujours"], "univers": [mere["univers"]]}}),
                  epoques=case_du_fige)
    if sabotage == "S35_case_epoques_libre":      # lot R3A : une case qui ne NOMME pas de figé (A-1197)
        saisie["epoques"] = "les quatre types de marché, datés une fois pour toutes (texte libre, sans chemin)"
    if sabotage != "S1_mere_non_declaree":
        DS.ajouter_une_declaration(D, DS.preparer_une_declaration(D, saisie))
    for a in (("add", "-A"), ("commit", "-q", "-m", "mère et sa déclaration"), ("push", "-q", "origin", "main"),
              ("fetch", "-q", "origin")):
        code, dit = git(D, *a)
        exiger("E1", code == 0, "git %s : %s" % (a[0], dit))
    decl_mere = C.declaration_de_la_fiche(D, SID, "9999-12-31T23:59:59+00:00")
    # LA PHOTO DU CODE DÉCLARÉ (essai-rg2, C1 du superviseur R-759 du 05-12-2026) : prise ICI, à E1, et non après
    # J1PREP — `empreinte_code_juge` fait partie de la déclaration datée, et E5 exige que celle des versions égale
    # celle de la mère : la référence est donc l'état du code au moment de la déclaration de la mère. L'ANCRAGE
    # vérifie que la photo est bien celle du code déclaré (un seul appel à `empreintes_du_code`, environ 1 s) ; sous
    # S1 (aucune déclaration), rien à ancrer, la photo garde l'état d'E1.
    _PHOTO_DU_CODE_DECLARE[D] = photographier_le_code(D, DS, SID)
    if decl_mere:
        import JUGE_DES_STRATEGIES as JS_photo
        juge_e1 = DS.empreintes_du_code(D, JS_photo.declaration_du_signal(
            C.lire_les_fiches(D).get(SID) or {})[0].strip())[0]
        exiger("GARDE_CODE", juge_e1 == decl_mere["empreinte_code_juge"],
               "à E1 : la photo n'est pas celle du code déclaré (empreinte du juge %s, déclarée %s)"
               % (juge_e1, decl_mere["empreinte_code_juge"]))
    rel.append(("E1 mère déclarée", "déclaration de %s : %s, cas %s, examen %s"
                % (SID, decl_mere and decl_mere["date_declaration"], decl_mere and decl_mere["cas"],
                   decl_mere and decl_mere["annees_d_examen"])))
    # ── E2 · LA MOULINETTE, sur une copie sans .git ───────────────────────────────────────────────────────────────
    shutil.copytree(D, W, ignore=shutil.ignore_patterns(".git", ".depot_nu", "__pycache__"))
    if sabotage == "S2b_cours_coupes":            # la copie ne porte que 2024 : la période déclarée n'est pas couverte
        f_c = os.path.join(W, "donnees", "cours_maitre.csv")
        lignes_c = open(f_c, encoding="utf-8").read().splitlines(True)
        open(f_c, "w", encoding="utf-8").write("".join(lignes_c[:1] + [l for l in lignes_c[1:] if ",2024-" in l]))
    # L'ÉTALON DE L'INSTRUMENT (A-952) : JOUER calibre le juge sur le golden de C5 (2024-2026) ; posé À CÔTÉ de la
    # copie par les fonctions mêmes d'E1 (`fabriquer_l_etalonnage`, `completer_r_pour_l_etalon`), qui refusent toute
    # ligne d'avant 2024, puis désigné par la variable du contrat (CONTRATS.VARIABLE_D_ETALONNAGE)
    etalon = os.path.join(base, "etalonnage_rg")
    E1.fabriquer_l_etalonnage(source, etalon)
    os.environ[C.VARIABLE_D_ETALONNAGE] = etalon
    quand = __import__("datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Europe/Paris"))
    raison = "FACTICE — répétition générale (A-1077), copie jetable : aucune validation réelle"
    vp, pl = quand.strftime("Jean-Luc le %d-%m-%Y"), quand.strftime("%Y-%m-%d %Hh%M Paris")
    tableau = [dict(strategie=SID, essai=ESSAI, parametre=p, valeur_fiche=vf, valeurs_a_essayer=va, unite=u,
                    jouable="OUI", raison=raison, valide_par=vp, prepare_le=pl)
               for p, vf, va, u in (("tp", "4", ";".join(TP_A_ESSAYER), "pourcents"), ("sl", "2.5", "2.5", "pourcents"),
                                    # la sœur SANS DÉLAI est TOUJOURS dans la liste (lot M, E3-S2, A-1099, A-1220 ① ;
                                    # réunion 2) : le mot vient de COMMUN, jamais recopié (R-708)
                                    ("horizon", "20", "20;" + _mot_aucune(W), "seances"),
                                    ("univers", mere["univers"], mere["univers"],
                                                                         "mnemoniques"))]
    ecrire_csv(os.path.join(W, "donnees", "combinatoires", "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (SID, ESSAI)),
               list(tableau[0]), tableau)
    for etape in (["preparer", "--cours-du-maitre"], ["decliner"], ["jouer", "0", "1"], ["assembler"], ["trier"]):
        code, dit = lancer(W, ENCH, W, SID, ESSAI, *etape)
        exiger("E2 " + etape[0], code == 0, "code %d : %s" % (code, dit[-500:]))
        rel.append(("E2 " + etape[0], " ".join(l.strip() for l in dit.splitlines() if "COURS" in l)[:200] or "code 0"))
    # E2 · LES BARRES D'E4-2, AFFICHÉES (lot essai-largeur ; superviseur R-759 du 05-12-2026, condition ⑦ ②) : p70,
    # p_hasard_70 et 1/N de chaque version jouée, et les versions qui passent, RECALCULÉES ICI (p70 < 1/N, p_hasard_70 <
    # largeur à météo égale (A-1668), strictement ; case vide → écartée). Aucune → ROUGE nommé : c'est le TÉMOIN FACTICE
    # qui est trop faible (renforcer son talent) — JAMAIS élargir la barre ni la largeur ; la décision remonte au Chat.
    V2 = charger(os.path.join(W, "programmes", "VERIFIER_LA_CHAINE.py"), "verifier_rg_e42")
    ch2 = V2.dossier(W, SID, ESSAI)
    with open(os.path.join(ch2, V2.temoins(ch2)["2-assembler"][0]), encoding="utf-8") as f:
        jouees = list(csv.DictReader(f))
    larg = charger(os.path.join(D, "programmes", "MODULE_CONTROLE_2_DU_HASARD.py"),
                   "c2_largeur_rg").largeur_du_filtre_large(W)[0]
    n_e42 = len(jouees)

    def passe_e42(r):
        """①barres E4-2 ②E2 ③une ligne ④— ⑤vrai/faux ⑥comparaisons strictes, case vide → faux ⑦probabilités
        ⑧condition ⑦ ② ⑨— ⑩— ⑪rend. [rend: 1] [sort: non]"""
        try:
            p70, ph, mot = float(r["p70"]), float(r["p_hasard_70"]), r["tirages_hasard_70"]
        except (KeyError, TypeError, ValueError):
            return False
        return larg is not None and mot == C.SANS_TIRAGE_A_METEO_EGALE and p70 < 1.0 / n_e42 and ph < larg
    rel.append(("E2 barres E4-2", "largeur lue %r (copie W) · 1/N = 1/%d = %.4f · %s" % (
        larg, n_e42, 1.0 / max(1, n_e42), " ; ".join("%s p70 %s p_hasard_70 %s (%s tirages) %s" % (
            r["id_version"][-4:], r.get("p70"), r.get("p_hasard_70"), r.get("tirages_hasard_70"),
            "PASSE" if passe_e42(r) else "écartée") for r in jouees))))
    exiger("E2 barres E4-2", any(passe_e42(r) for r in jouees),
           "tri vide sous E4-2 (aucune version sous p70 < 1/N et p_hasard_70 < largeur) : le témoin factice est trop "
           "faible — renforcer son talent, JAMAIS élargir la barre ni la largeur (décision au Chat) : %s" % rel[-1][1])
    if sabotage == "S2_tri_vide":                 # le tri ne retient plus rien : J1PREP doit refuser
        V = charger(os.path.join(W, "programmes", "VERIFIER_LA_CHAINE.py"), "verifier_rg")
        f_tri = os.path.join(V.dossier(W, SID, ESSAI), V.temoins(V.dossier(W, SID, ESSAI))["3-trier"][0])
        open(f_tri, "w", encoding="utf-8").write(open(f_tri, encoding="utf-8").read().split("\n", 1)[0] + "\n")
    # ── E3 · CE QUE LA MOULINETTE A LU ET ÉCRIT ───────────────────────────────────────────────────────────────────
    with open(os.path.join(W, "CHAINE_%s_%s" % (SID, ESSAI), "e3", "TRI_%s_%s.csv" % (SID, ESSAI)), encoding="utf-8") as f:
        tri = list(csv.DictReader(f))
    # lot R3A (03-12-2026) : la combinatoire porte DEUX horizons depuis la réunion 2 (« 20 » et la sœur sans délai,
    # E3-S2) : len(TP_A_ESSAYER) × 2 versions ; le tri les retient toutes, dans l'ordre de la combinatoire (avant ce
    # lot, l'étape E3 n'était jamais atteinte : le chemin rougissait à « E2 jouer »)
    with open(os.path.join(W, "CHAINE_%s_%s" % (SID, ESSAI), "e1", "COMBINATOIRE_%s_%s.csv" % (SID, ESSAI)),
              encoding="utf-8") as f:
        ids_comb = [l["id_version"] for l in csv.DictReader(f)]
    exiger("E3", (
        [r["id_version"] for r in tri] == ids_comb == ["%s-%s-%04d" % (SID, ESSAI, k + 1)
                                                        for k in range(len(TP_A_ESSAYER) * 2)]
        and all(r["cours_joues"] == "donnees/cours_maitre.csv" and r["frontiere_70_30"] == frontiere
                and r["periode_debut"] == dates[0] and r["periode_fin"] < frontiere and int(r["operations_70"]) > 0
                and int(r["operations"]) == int(r["operations_70"]) for r in tri)),
        "tri : %s" % [(r["id_version"], r["cours_joues"], r["frontiere_70_30"], r["periode_debut"], r["periode_fin"],
                       r["operations"], r["operations_70"]) for r in tri])
    rel.append(("E3 tri relu", "%d version(s) retenue(s), cours %s, frontière %s (déclarée %s), jouées %s → %s, "
                "%s opérations sur les 70 %%" % (len(tri), tri and tri[0]["cours_joues"], tri and tri[0]["frontiere_70_30"],
                                                  frontiere, tri and tri[0]["periode_debut"], tri and tri[0]["periode_fin"],
                                                  [r["operations_70"] for r in tri])))
    # ── E4 · T1 + J1PREP DANS LE DÉPÔT, commit « J1PREP » poussé sur main ─────────────────────────────────────────
    PJ = charger(os.path.join(D, "programmes", "PREPARER_J1PREP.py"), "preparer_j1prep_rg")
    if sabotage == "S3_t1_absent":                # T1 retiré : la version n'a plus de déclaration
        PJ.DLV.declarer_les_versions = lambda racine, ids: []
    if sabotage == "S9_date_de_fabrication":      # l'autre choix de date (T1) : l'heure de fabrication, pas celle de la mère
        _ligne = PJ.DLV.ligne_de_la_version
        PJ.DLV.ligne_de_la_version = lambda r, i, f=None: dict(_ligne(r, i, f), date_declaration=__import__(
            "datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Europe/Paris")).isoformat(timespec="seconds"))
    try:
        pose = PJ.preparer(W, D, SID, ESSAI)
    except ValueError as e:
        raise Rouge("E4 J1PREP refusé : %s" % e)
    if sabotage == "S4_chaine_absente":           # la chaîne n'arrive pas sur main : « quand jouer » illisible
        shutil.rmtree(os.path.join(D, pose["chaine"]))
    if sabotage == "S5_series_absentes":          # les séries n'arrivent pas sur main : k incalculable
        for x in pose["series"]:
            os.remove(os.path.join(D, x))
    versions = pose["versions"]
    exiger("E4", versions == [r["id_version"] for r in tri] and len(pose["series"]) == len(versions),
           "posé : %s" % pose)
    if sabotage != "S6_j1prep_non_commite":
        for a in (("add", "-A"), ("commit", "-q", "-m", "J1PREP (A-1200) : chaîne, fiches marquées, séries, "
                                                         "déclarations des versions"),
                  ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            code, dit = git(D, *a)
            exiger("E4", code == 0, "git %s : %s" % (a[0], dit))
    rel.append(("E4 J1PREP sur main", "chaîne %s · versions %s · déclarations %s" % (pose["chaine"], versions,
                                                                                      pose["declarations"])))
    # ── E5 · LA DÉCLARATION DE CHAQUE VERSION, relue par LA lecture de la porte ───────────────────────────────────
    # l'instant du regard tel que la porte le prend : l'horloge, maintenant (`JUGER_UNE_FICHE._maintenant`) ; une
    # seconde d'écart au moins avec J1PREP, comme au vrai circuit où le regard suit la livraison (sans elle, S9 tombait
    # sur « aucune déclaration » par la seule égalité des secondes, et non sur la date changée)
    __import__("time").sleep(1.1)
    instant = __import__("datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Europe/Paris")).isoformat(
        timespec="seconds")
    for v in versions:
        lu = DS.lire_la_declaration(D, v, instant)
        if True:
            exiger("E5", lu["etat"] == C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION[0] and
                   {c: lu["declaration"][c] for c in C.DECLARATION_DATEE if c != "fiche_id"} ==
                   {c: decl_mere[c] for c in C.DECLARATION_DATEE if c != "fiche_id"},
                   "%s : %s %s · champs différents de la mère : %s" % (v, lu["etat"], lu["raisons"][:2], [
                       c for c in C.DECLARATION_DATEE if c != "fiche_id" and (lu["declaration"] or {}).get(c) !=
                       (decl_mere or {}).get(c)]))
        rel.append(("E5 déclaration de %s" % v, "%s · date %s (celle de la mère : %s)" % (
            lu["etat"], (lu["declaration"] or {}).get("date_declaration"),
            (lu["declaration"] or {}).get("date_declaration") == (decl_mere or {}).get("date_declaration"))))
    if decalage:                                 # essai-rg2 (⓪sexies) : une seule porte, puis arrêt
        return passage_decale_apres_e5(D, versions, dates, C, rel,
                                       "E7" if decalage == "frontiere+1" else ("E7G" if grille == "reelle" else "E7bis"))
    if grille == "reelle":
        return passage_reel_apres_e5(D, versions, C, rel)
    # ── E5bis · UNE VERSION DÉCLARÉE À UNE AUTRE DATE QUE SA MÈRE EST REFUSÉE PAR LA PORTE, AVANT TOUT REGARD (5b) ────
    # (lot M1FUS3, A-1199) : une ligne de plus pour la première version, la ligne de sa mère à la date d'aujourd'hui (le
    # choix « date de fabrication » que T1 a écarté), engagée sur main ; la porte doit rendre NON JUGEABLE, motif
    # « date_declaration », sans inscrire de regard ; puis la ligne est retirée par git revert (main revient à J1PREP)
    import DECLARER_LES_VERSIONS as DLV
    ligne_5b = dict(DLV.ligne_de_la_version(D, versions[0]), date_declaration=__import__("datetime").datetime.now(
        __import__("zoneinfo").ZoneInfo("Europe/Paris")).isoformat(timespec="seconds"))
    DS.ajouter_une_declaration(D, ligne_5b)
    pousser(D, "E5bis", "E5bis : la première version re-déclarée à la date du jour")
    __import__("time").sleep(1.1)
    # (lot M1FUS6) par la porte d'un ENVOI : la porte d'une fiche refuse toute version seule (B1 (b)), ce qui
    # masquerait la garde 5b (mesuré : S15 ne mordait plus que par le motif)
    r5e = porte_envoi(D, versions, "E5bis")
    r5 = r5e[versions[0]]
    exiger("E5bis", r5["verdict"] == C.MOTS_DU_VERDICT[3] and r5["motif"] == "date_declaration"
           and "declaration_de_la_version" in (r5["raisons"] or {}) and r5["regard"] is None
           and all(r5e[v]["regard"] is None and r5e[v]["verdict"] == C.MOTS_DU_VERDICT[3] for v in versions),
           "version re-déclarée : %s" % r5e)
    rel.append(("E5bis date de version refusée", "%s · %s · regard %s" % (r5["verdict"], (r5["raisons"] or {}).get(
        "declaration_de_la_version", "")[:110], r5["regard"])))
    for a in (("revert", "--no-edit", "HEAD"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
        code, dit = git(D, *a)
        exiger("E5bis", code == 0, "git %s : %s" % (a[0], dit))
    # ── E5ter · UNE VERSION DE L'ENVOI SANS DÉCLARATION : L'ENVOI ENTIER EST NON JUGEABLE, AUCUN REGARD (lot M1FUS4) ──
    # la ligne de la DERNIÈRE version est retirée du fichier des déclarations (commit poussé) ; la porte d'envoi doit
    # rendre NON JUGEABLE pour TOUTES les versions, sans inscrire de regard ; puis git revert (main revient à J1PREP)
    if envoi == "BONNE":
        f_d = os.path.join(D, C.DECLARATIONS_DATEES)
        lignes_d = open(f_d, encoding="utf-8").read().splitlines(True)
        gardees = [l for l in lignes_d if not l.startswith(versions[-1] + ",")]
        exiger("E5ter", len(gardees) < len(lignes_d), "aucune ligne de %s dans les déclarations" % versions[-1])
        open(f_d, "w", encoding="utf-8").write("".join(gardees))
        pousser(D, "E5ter", "E5ter : la déclaration de la dernière version retirée")
        __import__("time").sleep(1.1)
        r5t = porte_envoi(D, versions, "E5ter")
        exiger("E5ter", all(r5t[v]["verdict"] == C.MOTS_DU_VERDICT[3] and r5t[v]["regard"] is None
                            and "envoi" in (r5t[v]["raisons"] or {}) for v in versions),
               "envoi avec une version sans déclaration : %s" % {v: (r5t[v]["verdict"], r5t[v]["motif"],
                                                                     r5t[v]["regard"]) for v in versions})
        rel.append(("E5ter version sans déclaration", "envoi entier %s · motifs %s · regards %s" % (
            sorted({r5t[v]["verdict"] for v in versions}), [r5t[v]["motif"] for v in versions],
            [r5t[v]["regard"] for v in versions])))
        for a in (("revert", "--no-edit", "HEAD"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            code, dit = git(D, *a)
            exiger("E5ter", code == 0, "git %s : %s" % (a[0], dit))
    # ── A6 · L'ATTAQUE A6 DU SUPERVISEUR, À DEMEURE (lot M1FUS6, bloquant B1) — envoi « A6 » ─────────────────────────
    # (b) la porte d'une fiche refuse une version seule, AVANT tout regard ; (a) un regard solitaire sur la première
    # version (simulé : un autre chemin, ou d'avant la réparation) BLOQUE toutes les versions de la marque ; (c) k compte
    # ce jugement de la sœur (autres = 1), pour chaque version
    if envoi == "A6":
        # ── T9 · DÉCLARATIONS RETOUCHÉES APRÈS J1PREP (lot M1FUS7, exigence E-T9 du superviseur R-759) : une ligne de
        # plus pour la mère et pour chaque version, même date, champ « temoins » changé, commitée ; mesuré sur
        # aba082222 : les deux versions « Validée ». L'envoi doit être refusé AVANT tout regard ; puis git revert
        decl_m = C.declaration_de_la_fiche(D, SID, "9999-12-31T23:59:59+00:00")
        DS.ajouter_une_declaration(D, dict(decl_m, temoins="retouche T9"))
        for v in versions:
            DS.ajouter_une_declaration(D, dict(DLV.ligne_de_la_version(D, v), temoins="retouche T9"))
        pousser(D, "T9", "T9 : déclarations de la mère et des versions retouchées après J1PREP")
        __import__("time").sleep(1.1)
        r_t9 = porte_envoi(D, versions, "T9")
        exiger("T9", all(r_t9[v]["verdict"] == C.MOTS_DU_VERDICT[3] and r_t9[v]["regard"] is None
                         and "RETOUCHÉES" in str((r_t9[v]["raisons"] or {}).get("envoi")) for v in versions),
               "déclarations retouchées après J1PREP : %s" % {v: (r_t9[v]["verdict"], r_t9[v]["regard"], str(
                   (r_t9[v]["raisons"] or {}).get("envoi"))[:160]) for v in versions})
        rel.append(("T9 déclarations retouchées refusées", "%s · regards %s · %s" % (
            sorted({r_t9[v]["verdict"] for v in versions}), [r_t9[v]["regard"] for v in versions],
            str((r_t9[versions[0]]["raisons"] or {}).get("envoi"))[:110])))
        for a in (("revert", "--no-edit", "HEAD"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            code, dit = git(D, *a)
            exiger("T9", code == 0, "git %s : %s" % (a[0], dit))
        # ── T8 · DÉMARQUAGE AU REGISTRE APRÈS J1PREP (lot M1FUS7, exigence E-T8) : la colonne de la marque de la
        # DERNIÈRE version réécrite (DictWriter), commitée ; mesuré sur aba082222 : la version seule acceptée (regard
        # inscrit, regard_unique PASSE), puis l'envoi [0001] aussi. Ⓐ la version démarquée seule, Ⓑ l'envoi des
        # versions encore marquées : tous deux refusés AVANT tout regard ; puis git revert
        exiger("T8", C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE == "origine",
               "colonne de la marque : %r" % C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE)
        f_reg = os.path.join(D, C.REGISTRE_DES_STRATEGIES)
        demarquer(f_reg, versions[-1])
        pousser(D, "T8", "T8 : la dernière version démarquée au registre après J1PREP")
        r_t8a = porte(D, versions[-1], "T8a")
        # DEPUIS A-1375 (10-12-2026, « un seul chemin ») : une version DÉMARQUÉE est une fiche hors chaîne ; la porte
        # d'une fiche la refuse AVANT tout regard dès la préparation du jeu (JUGER_UNE_FICHE.REFUS_HORS_CHAINE), avant
        # même la lecture de la marque figée au commit J1PREP (`_se_juge_par_envoi`, qui reste une seconde barrière).
        # Avant : NON JUGEABLE motif « envoi », raison « J1PREP » (mesuré au superviseur R-759 du 10-12-2026 : rouge).
        exiger("T8a", r_t8a["verdict"] != C.MOTS_DU_VERDICT[0] and r_t8a["regard"] is None
               and (r_t8a["raisons"] or {}).get("preparation_du_jeu") == __import__("JUGER_UNE_FICHE").REFUS_HORS_CHAINE,
               "version démarquée jugée seule : %s" % {c: r_t8a.get(c) for c in ("verdict", "motif", "regard", "raisons")})
        r_t8b = porte_envoi(D, versions[:-1], "T8b")
        exiger("T8b", all(r_t8b[v]["verdict"] == C.MOTS_DU_VERDICT[3] and r_t8b[v]["regard"] is None
                          and "J1PREP" in str((r_t8b[v]["raisons"] or {}).get("envoi")) for v in versions[:-1]),
               "envoi des versions encore marquées : %s" % {v: (r_t8b[v]["verdict"], r_t8b[v]["regard"], str(
                   (r_t8b[v]["raisons"] or {}).get("envoi"))[:160]) for v in versions[:-1]})
        rel.append(("T8 démarquage refusé", "seule : %s · %s · regard %s ; envoi %s : %s · regards %s" % (
            r_t8a["verdict"], r_t8a["motif"], r_t8a["regard"], versions[:-1],
            sorted({r_t8b[v]["verdict"] for v in versions[:-1]}), [r_t8b[v]["regard"] for v in versions[:-1]])))
        for a in (("revert", "--no-edit", "HEAD"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            code, dit = git(D, *a)
            exiger("T8", code == 0, "git %s : %s" % (a[0], dit))
        r_b = porte(D, versions[0], "A6b")
        exiger("A6b", r_b["verdict"] == C.MOTS_DU_VERDICT[3] and r_b["motif"] == "envoi" and r_b["regard"] is None
               and "se juge par envoi" in str((r_b["raisons"] or {}).get("envoi")),
               "fiche marquée jugée seule : %s" % {c: r_b.get(c) for c in ("verdict", "motif", "regard")})
        code, dit = lancer(D, "-c", REGARD_SOLITAIRE % (D, D, versions[0]))
        exiger("A6", code == 0 and "SOLITAIRE " in dit, "regard solitaire : %s" % dit[-300:])
        solitaire = dit.split("SOLITAIRE ")[-1].split()[0]
        # ── T5 · LA MÈRE VOIT LE REGARD SOLITAIRE DE SA VERSION (lot M1FUS7, non bloquant T5 : l'unité est symétrique) ;
        # mesuré sur aba082222 : la mère jugée seule, regard_unique PASSE. Sonde en LECTURE (aucun regard inscrit : un
        # jugement de la mère changerait k de l'envoi A6), avant l'envoi A6 (son reçu porte l'identifiant de la mère)
        annees = decl_mere["annees_d_examen"]
        code, dit_t5 = lancer(D, "-c", SONDE_A1 % (D, D, annees, [SID]))
        lu_t5 = json.loads(dit_t5.split("REGARDS ")[-1].splitlines()[0]) if code == 0 and "REGARDS " in dit_t5 else {}
        exiger("T5", lu_t5 and lu_t5[SID][0] is not None and solitaire in lu_t5[SID][0],
               "regards de la mère après le regard solitaire %s de %s : %s · %s" % (solitaire, versions[0], lu_t5,
                                                                                    dit_t5[-300:]))
        # ── T8u · L'UNITÉ SE LIT AU REGISTRE FIGÉ (lot M1FUS7, E-T8) : la version porteuse du regard solitaire démarquée
        # au DISQUE (non commité) ; chaque version voit encore ce regard ; le registre est remis à l'octet
        avant_reg = open(f_reg, "rb").read()
        try:
            demarquer(f_reg, versions[0])
            code, dit_u = lancer(D, "-c", SONDE_A1 % (D, D, annees, list(versions)))
        finally:
            open(f_reg, "wb").write(avant_reg)
        lu_u = json.loads(dit_u.split("REGARDS ")[-1].splitlines()[0]) if code == 0 and "REGARDS " in dit_u else {}
        exiger("T8u", lu_u and all(lu_u[v][0] is not None and solitaire in lu_u[v][0] for v in versions),
               "regards après démarquage de %s au disque : %s · %s" % (versions[0], lu_u, dit_u[-300:]))
        rel.append(("T5 T8u unité figée et symétrique", "la mère voit %s ; %s démarquée au disque : %s" % (
            solitaire, versions[0], {v: len(lu_u[v][0]) for v in versions})))
        r_a6 = porte_envoi(D, versions, "A6")
        exiger("A6", all(r_a6[v]["etats"].get("regard_unique") == "BLOQUE" and r_a6[v]["verdict"] != C.MOTS_DU_VERDICT[0]
                         and r_a6[v].get("k_autres") == 1 for v in versions),
               "envoi après un regard solitaire sur %s : %s" % (versions[0], {v: (
                   r_a6[v]["verdict"], r_a6[v]["etats"].get("regard_unique"), r_a6[v]["k"], r_a6[v].get("k_autres"))
                   for v in versions}))
        rel.append(("A6b version seule refusée", "%s · %s · regard %s" % (r_b["verdict"], r_b["motif"], r_b["regard"])))
        rel.append(("A6 envoi après un regard solitaire", "%s" % {v: (r_a6[v]["verdict"], r_a6[v]["etats"].get(
            "regard_unique"), "k %s autres %s" % (r_a6[v]["k"], r_a6[v].get("k_autres"))) for v in versions}))
        return {"etapes": rel, "verdicts": {}}
    # (essai-rg) E5G n'est plus joué ici : sous grille simulée, il n'a rien à éprouver ; il vit au passage réel
    # (`passage_reel_apres_e5`, ⓪quinquies de l'en-tête)
    # (lot M1FUS8) S7 est posé ICI, juste avant E6 qu'il vise : posé plus tôt, la première porte appelée ensuite sur
    # l'envoi « BONNE » rougissait pour l'empreinte du juge (mesuré au lot M1FUS8, alors à E5G). Depuis essai-rg, E5G
    # n'est plus dans ce passage (passage réel, ⓪quinquies) : la porte qui suit est E6. Depuis essai-rg2, la garde du
    # code jugé verrait ce changement avant E6 : S7 reprend la photo (C2, ci-dessous).
    if sabotage == "S7_juge_change":              # le code du juge change APRÈS la déclaration : règle plus figée
        f_j = os.path.join(D, "programmes", "JUGE_DES_STRATEGIES.py")
        open(f_j, "a", encoding="utf-8").write("\n_SABOTAGE_RG = 1\n")
        for a in (("commit", "-q", "-am", "sabotage S7"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            git(D, *a)
        # changement VOULU, attesté ici (essai-rg2, C2 du superviseur R-759) : S7 éprouve la PORTE face à un code
        # changé après la déclaration ; sans cette nouvelle photo, la garde du code jugé rougirait avant E6 et S7
        # « ne mordrait pas ». Ce n'est pas une exemption : c'est le geste voulu qui reprend la photo.
        _PHOTO_DU_CODE_DECLARE[D] = photographier_le_code(D, DS, SID)
    # S36 (essai-rg2) : le défaut d'E7/E7G du passage 47443679640, à l'identique — une constante du contrat réécrite
    # APRÈS les déclarations, commitée, poussée ; aucune photo reprise : la garde doit rougir avant E6, en nommant
    # programmes/CONTRATS_DES_FICHIERS.py
    if sabotage == "S36_code_touche_apres_declaration":
        poser_la_frontiere(D, frontiere, dates[-2])
        pousser(D, "S36", "S36 : fin des années d'examen déplacée APRÈS les déclarations")
    # ── E6 · LE JUGE, PAR LA PORTE D'UN ENVOI, SUR MAIN PROPRE (lot M1FUS4 : un appel, un regard, un verdict par version)
    verdicts = {}
    attendu = VERDICTS_ATTENDUS.get(envoi)
    sans_auteur = sorted(c for c, n in C.MESUREURS_DU_JUGE.items() if n is None)
    exiger("E6", "surapprentissage" not in sans_auteur, "la PBO n'a plus d'auteur à la porte : %s" % sans_auteur)
    rendus_envoi = porte_envoi(D, versions, "E6")
    if sabotage == "S8_regard_deja_fait":         # l'envoi rejugé : un second regard sur l'envoi entier
        rendus_envoi = porte_envoi(D, versions, "E6")
    regards = {r["regard"] for r in rendus_envoi.values()}
    exiger("E6", len(regards) == 1 and None not in regards, "un seul reçu pour l'envoi : %s" % regards)
    for v in versions:
        r = rendus_envoi[v]
        etat, detail = verdict_attendu(r, C.MOTS_DU_VERDICT, attendu)
        verdicts[v] = dict(r, attendu=etat)
        rel.append(("E6 juge %s" % v, "%s · %s · bloquant %s · k %s (autres %s) · PBO %s (%s) · Sharpe dégonflé %s "
                    "(%s, groupes %s) · époques %s · regard %s → %s" % (
            r["verdict"], r["motif"], r["premier_controle_bloquant"], r["k"], r.get("k_autres"),
            r["etats"].get("surapprentissage"), r.get("pbo"), r["etats"].get("sharpe_degonfle"), r.get("dsr"),
            r.get("groupes"), r["etats"].get("epoques"), r["regard"], etat)))
        exiger("E6", etat == "VERT", "%s : %s" % (v, detail))
    # LE MÊME ENVOI, LE MÊME k (5a, lot M1FUS3) : R-505 v2, étape 5, « le juge les regarde UNE SEULE FOIS » — aucune
    # version de l'envoi ne compte comme « autre stratégie jugée » pour une autre
    ks = {v: (verdicts[v]["k"], verdicts[v].get("k_autres")) for v in versions}
    exiger("E6", len(set(ks.values())) == 1 and all(a == 0 for _k, a in ks.values()),
           "k selon l'ordre des jugements : %s" % ks)
    if envoi != "BONNE" or jusqu_a_e6:     # jusqu_a_e6 : la comparaison à la base (EQ-RG, A-1294) s'arrête ici
        return {"etapes": rel, "verdicts": verdicts}
    # ── E6bis · UN SECOND REGARD APRÈS LE REÇU D'ENVOI EST REFUSÉ (lot M1FUS4) ────────────────────────────────────
    # ① la garde, appelée seule sur le reçu d'envoi CLOS par son résultat, refuse de jouer les 30 % d'une version ;
    # ② la porte d'une fiche, sur la première version de l'envoi : le reçu d'envoi est un regard antérieur → le
    # contrôle regard_unique BLOQUE, jamais « Validée »
    nom_envoi = next(iter(regards))
    b30 = decl_mere["annees_d_examen"].split("..")
    code, dit = lancer(D, "-c", GARDE_SUR_RECU_CLOS % (D, versions[0], b30[0], b30[1], b30[0], b30[1], D, nom_envoi,
                                                    b30[0], b30[1]))
    exiger("E6bis", code == 0 and "GARDE REFUSE" in dit and "déjà clos" in dit, "garde sur le reçu clos : %s" % dit[-400:])
    # ② (lot M1FUS6, B1 (b)) la porte d'une fiche refuse une version seule, AVANT tout regard ; ③ le second regard
    # passe donc par un second ENVOI : chaque version y est BLOQUÉE par le reçu du premier
    r6s = porte(D, versions[0], "E6bis")
    exiger("E6bis", r6s["verdict"] == C.MOTS_DU_VERDICT[3] and r6s["motif"] == "envoi" and r6s["regard"] is None,
           "version seule après l'envoi : %s" % {c: r6s.get(c) for c in ("verdict", "motif", "regard")})
    r6e = porte_envoi(D, versions, "E6bis")
    r6b = r6e[versions[0]]
    exiger("E6bis", all(r6e[v]["etats"].get("regard_unique") == "BLOQUE" and r6e[v]["verdict"] != C.MOTS_DU_VERDICT[0]
                        and r6e[v]["regard"] not in (None, nom_envoi) for v in versions),
           "second envoi : %s" % {v: (r6e[v]["verdict"], r6e[v]["etats"].get("regard_unique"), r6e[v]["regard"])
                                  for v in versions})
    # ④ (lot M1FUS6) un reçu d'envoi porté par une AUTRE fiche que la mère compte pour sa version (sabotage S17)
    code, dit_17 = lancer(D, "-c", RECU_D_UNE_AUTRE_FICHE % (D, D, "BONNE-A", versions[0], decl_mere["annees_d_examen"]))
    lu_17 = json.loads([l for l in dit_17.splitlines() if l.startswith("RECU ")][-1][5:]) if "RECU " in dit_17 else None
    exiger("E6bis", code == 0 and lu_17 and lu_17[1][0] is not None and lu_17[0] in lu_17[1][0],
           "reçu d'envoi d'une autre fiche, non vu par sa version : %s · %s" % (lu_17, dit_17[-300:]))
    # E6ter · LA GARDE SUR UN REÇU D'ENVOI OUVERT : elle couvre ses versions, jamais sa mère ni une autre fiche
    code, dit_t = lancer(D, "-c", GARDE_SUR_RECU_OUVERT % (D, D, SID, versions[:1], b30[0], b30[1],
                                                           [versions[0], versions[1], SID, "BONNE-A"]))
    garde = {l.split()[1]: l.split()[2] for l in dit_t.splitlines() if l.startswith("GARDE ")}
    exiger("E6ter", code == 0 and garde == {versions[0]: "PASSE", versions[1]: "REFUSE", SID: "REFUSE",
                                            "BONNE-A": "REFUSE"}, "garde sur un reçu d'envoi ouvert : %s · %s"
           % (garde, dit_t[-300:]))
    rel.append(("E6ter garde sur un reçu d'envoi ouvert", "reçu couvrant %s seulement : %s" % (versions[:1], garde)))
    # N5 (lot M1FUS6) · UN REÇU D'ENVOI SANS AUCUNE CLÉ DE VERSION ne couvre RIEN, ni sa mère (sabotage X1)
    code, dit_5 = lancer(D, "-c", GARDE_SUR_RECU_OUVERT % (D, D, SID, [], b30[0], b30[1], [SID, versions[0]]))
    garde5 = {l.split()[1]: l.split()[2] for l in dit_5.splitlines() if l.startswith("GARDE ")}
    exiger("N5", code == 0 and garde5 == {SID: "REFUSE", versions[0]: "REFUSE"},
           "reçu d'envoi sans version : %s · %s" % (garde5, dit_5[-300:]))
    rel.append(("N5 reçu d'envoi vide", "couvre : %s" % garde5))
    # N1, N2, N3, N4, N6 (lot M1FUS6) · LES FONCTIONS DE LA PORTE SUR DES CAS QU'AUCUN CHEMIN VERT NE JOUE
    code, dit_n = lancer(D, "-c", FONCTIONS_DE_LA_PORTE % (D, D, versions, (SID, ESSAI), frontiere, dates[-1]))
    lus_n = cas_lus(dit_n)
    exiger("N0", code == 0 and lus_n, "épreuves de fonctions : code %d : %s" % (code, dit_n[-500:]))
    for nom_n in ("N2_annees_d_examen", "N2_date_declaration", "N2_series", "N2_temoin", "N1_pbo_30", "N3_tete",
                  "N4_un_groupe", "N4_pbo_une_version"):
        exiger(nom_n.split("_")[0], lus_n.get(nom_n, ("ABSENT",))[0] == "OK", "%s : %s" % (nom_n, lus_n.get(nom_n)))
    n6 = [n for n in lus_n if n.startswith("N6_")]
    exiger("N6", len(n6) == 1 and lus_n[n6[0]][0] == "OK", "garde 5b, un autre champ que la date : %s" % (
        {n: lus_n[n] for n in n6},))
    rel.append(("N1 N2 N3 N4 N6 fonctions de la porte", " · ".join("%s %s" % (n, lus_n[n][0]) for n in sorted(lus_n))))
    rel.append(("N4 mesures", "%s · %s" % (lus_n["N4_un_groupe"][1], lus_n["N4_pbo_une_version"][1][:80])))
    # A1 (lot M1FUS6) · LA SONDE A1 DU SUPERVISEUR, À DEMEURE : une version de la même marque ajoutée au registre APRÈS
    # le reçu d'envoi (copie de la ligne de la dernière version, identifiant changé) voit les MÊMES regards que ses
    # sœurs, le reçu compris ; le registre est remis à l'octet
    v3 = "%s-%s-%04d" % (SID, ESSAI, len(versions) + 1)
    f_reg = os.path.join(D, C.REGISTRE_DES_STRATEGIES)
    avant_reg = open(f_reg, "rb").read()
    try:
        src = [l for l in avant_reg.decode("utf-8").splitlines(True) if l.startswith(versions[-1] + ",")]
        exiger("A1", len(src) == 1, "ligne de %s au registre : %d" % (versions[-1], len(src)))
        open(f_reg, "ab").write(src[0].replace(versions[-1], v3, 1).encode("utf-8"))
        code, dit_a1 = lancer(D, "-c", SONDE_A1 % (D, D, decl_mere["annees_d_examen"], [v3] + list(versions)))
    finally:
        open(f_reg, "wb").write(avant_reg)
    lu_a1 = json.loads([l for l in dit_a1.splitlines() if l.startswith("REGARDS ")][-1][len("REGARDS "):]) \
        if code == 0 and "REGARDS " in dit_a1 else {}
    exiger("A1", lu_a1 and all(lu_a1[f] == lu_a1[v3] for f in versions) and lu_a1[v3][0]
           and nom_envoi in lu_a1[v3][0], "regards : %s · %s" % (lu_a1, dit_a1[-300:]))
    rel.append(("A1 version ajoutée après le reçu", "regards de %s : %d, dont le reçu %s · égaux à ceux de %s" % (
        v3, len(lu_a1[v3][0]), nom_envoi, versions)))
    rel.append(("E6bis second regard refusé", "garde : %s · porte : %s · %s · regard_unique %s" % (
        dit.strip().splitlines()[-1][:90], r6b["verdict"], r6b["motif"], r6b["etats"].get("regard_unique"))))
    # ── E5quater · L'ATTAQUE A4 DU SUPERVISEUR, À DEMEURE (lot M1FUS6, bloquant B3) : une ligne sur deux des séries
    # retirée APRÈS la déclaration, puis commitée ; l'envoi doit être refusé AVANT tout regard (les séries se fixent au
    # commit J1PREP), puis git revert (main revient à J1PREP). Jouée APRÈS E6 : le refus vient avant le préenregistrement,
    # le reçu d'E6 n'y est pour rien, et les sabotages qui visent E6 y rougissent d'abord
    # FORME A-1294 (05-12-2026 ; superviseur R-759, §2 point 4) : l'attaque vise les MORCEAUX de la chaîne posée par
    # J1PREP, puis le relevé. ① morceaux amputés, relevé laissé : la porte refuse au ④bis (taille, « tronqué ») ;
    # ② relevés refaits par l'écrivain sur les morceaux amputés : la porte refuse au ⑤ (B3, « CHANGÉES ») ; puis
    # git revert des deux commits (main revient à J1PREP)
    if envoi == "BONNE":
        ch_a4 = os.path.join(D, pose["chaine"])
        morceaux_a4, r_mo = PJ.KR.morceaux_temoignes(ch_a4)
        exiger("E5quater", morceaux_a4, "morceaux de la chaîne : %s" % r_mo)
        for _k, x in morceaux_a4:
            l_a4 = open(os.path.join(ch_a4, x), encoding="utf-8").read().splitlines(True)
            open(os.path.join(ch_a4, x), "w", encoding="utf-8").write(l_a4[0] + "".join(l_a4[1::2]))
        pousser(D, "E5quater", "E5quater : morceaux des séries amputés après la déclaration (attaque A4, A-1294)")
        r_a4m = porte_envoi(D, versions, "E5quater")
        exiger("E5quater", all(r_a4m[v]["verdict"] == C.MOTS_DU_VERDICT[3] and r_a4m[v]["regard"] is None
                               and "tronqué" in str((r_a4m[v]["raisons"] or {}).get("envoi")) for v in versions),
               "morceaux amputés, relevé laissé : %s" % {v: (r_a4m[v]["verdict"], r_a4m[v]["regard"], str(
                   (r_a4m[v]["raisons"] or {}).get("envoi"))[:160]) for v in versions})
        rel.append(("E5quater A4 morceaux amputés refusés (④bis)", str((r_a4m[versions[0]]["raisons"] or {}).get(
            "envoi"))[:110]))
        PJ.KR.ecrire_le_releve_des_morceaux(D, ch_a4, versions)
        pousser(D, "E5quater", "E5quater : relevés refaits sur les morceaux amputés (attaque A4 complète, A-1294)")
        # T7 (lot M1FUS7, non bloquant du superviseur R-759) : la garde B3 SEULE, dans un clone de profondeur 1 du
        # dépôt jetable, refuse d'elle-même (histoire absente) ; le clone est effacé aussitôt (une copie à la fois)
        nu = git(D, "remote", "get-url", "origin")[1].strip()
        nu = nu if os.path.isabs(nu) else os.path.normpath(os.path.join(D, nu))
        D2 = os.path.join(base, "superficiel")
        try:
            code, dit = git(base, "clone", "-q", "--depth", "1", "--branch", "main", "--no-local", "file://" + nu, D2)
            exiger("T7", code == 0 and git(D2, "rev-parse", "--is-shallow-repository")[1].strip() == "true",
                   "clone superficiel : %s" % dit[-300:])
            code, dit_7 = lancer(D2, "-c", B3_SEULE % (D2, D2, versions[0]))
        finally:
            shutil.rmtree(D2, ignore_errors=True)
        b3 = dit_7.split("B3 ")[-1].strip() if code == 0 and "B3 " in dit_7 else ""
        exiger("T7", "superficiel" in b3, "garde B3 seule en clone superficiel : %r · %s" % (b3, dit_7[-300:]))
        rel.append(("T7 B3 seule en clone superficiel", b3[:120]))
        r_a4 = porte_envoi(D, versions, "E5quater")
        exiger("E5quater", all(r_a4[v]["verdict"] == C.MOTS_DU_VERDICT[3] and r_a4[v]["regard"] is None
                               and "CHANGÉES" in str((r_a4[v]["raisons"] or {}).get("envoi")) for v in versions),
               "séries changées après la déclaration : %s" % {v: (r_a4[v]["verdict"], r_a4[v]["regard"], str(
                   (r_a4[v]["raisons"] or {}).get("envoi"))[:160]) for v in versions})
        rel.append(("E5quater A4 séries changées refusées", "%s · regards %s · %s" % (
            sorted({r_a4[v]["verdict"] for v in versions}), [r_a4[v]["regard"] for v in versions],
            str((r_a4[versions[0]]["raisons"] or {}).get("envoi"))[:110])))
        for a in (("revert", "--no-edit", "HEAD~2..HEAD"), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
            code, dit = git(D, *a)
            exiger("E5quater", code == 0, "git %s : %s" % (a[0], dit))
    # (essai-rg2) E7 et E7bis ne sont plus joués ici, ni leurs remises : changer la frontière ou la fin du dépôt
    # APRÈS les déclarations change l'un des 39 fichiers du juge, et la porte sortait sur « empreinte_code_juge »
    # sans jamais confronter la frontière (RG_E7G, passage 47443679640). Ils vivent dans leurs passages décalés
    # (`passage_decale_apres_e5`, ⓪sexies de l'en-tête) ; E8 suit directement E5quater.
    # ── E8 · UN FIGÉ MODIFIÉ APRÈS LA DÉCLARATION EST REFUSÉ AVANT TOUT REGARD (M1P-4, exigence E1 du superviseur) ──────
    f_fige = os.path.join(D, FIGE)
    lignes_f = open(f_fige, encoding="utf-8").read().splitlines(True)
    i_m = next(i for i, l in enumerate(lignes_f) if l.startswith(frontiere + ","))
    champs_m = lignes_f[i_m].rstrip("\n").split(",")
    champs_m[-1] = "BAISSE_AGITEE" if champs_m[-1] != "BAISSE_AGITEE" else "HAUSSE_CALME"
    lignes_f[i_m] = ",".join(champs_m) + "\n"
    open(f_fige, "w", encoding="utf-8").write("".join(lignes_f))
    pousser(D, "E8", "E8 : un type du figé changé après la déclaration")
    r8e = porte_envoi(D, versions, "E8")       # par la porte d'un ENVOI (lot M1FUS6), comme E7
    r8 = r8e[versions[0]]
    exiger("E8", all(r8e[v]["verdict"] == C.MOTS_DU_VERDICT[3] and "epoques" in (r8e[v]["raisons"] or {})
                     and r8e[v]["regard"] is None for v in versions), "figé changé : %s" % r8e)
    rel.append(("E8 figé changé refusé", "%s · %s · regard %s" % (r8["verdict"], (r8["raisons"] or {}).get(
        "epoques", "")[:90], r8["regard"])))
    return {"etapes": rel, "verdicts": verdicts}


def passage_reel_apres_e5(D, versions, C, rel):
    """Joue E5G sur le dépôt jetable du PASSAGE RÉEL, puis arrête le chemin ; rend son relevé.

    ① RÔLE — Éprouver le garde-fou de la grille (A-1067) sur le vrai code de la grille, déclarations comprises : E5G
      (l'envoi « BONNE » refusé AVANT tout regard, exactement sur les lignes que la porte doit refuser).
    ② CONTEXTE D'APPEL — `chemin`, passage réel sans décalage (jeton PASSAGE_REEL, `grille="reelle"`, envoi « BONNE »),
      juste après E5 ; ses sabotages sont ceux que `passage_d_un_sabotage` y envoie (S12, S31 → E5G). E7G, qui vivait
      ici, a son passage à lui depuis essai-rg2 (`passage_decale_apres_e5`, ⓪sexies de l'en-tête).
    ③ ENTRÉE — `D` : le dépôt jetable, la vraie grille posée juste après `fabriquer` · `versions` : les identifiants de
      l'envoi (J1PREP) · `C` : le module CONTRATS_DES_FICHIERS du dépôt jetable · `rel` : le relevé des étapes d'E0 à
      E5, complété ici.
    ④ CONDITIONS D'ENTRÉE — main propre et poussé (commit J1PREP) ; la vraie grille, son reçu et sa loi dans D depuis
      la fabrication (`poser_la_grille(D, source, False)`, `chemin`, E0) ; aucune porte encore appelée (aucun regard) ;
      la photo du code déclaré prise à E1 (`photographier_le_code`), sinon la porte lève RuntimeError (R-734).
    ⑤ SORTIE — UNE valeur : {etapes : rel, verdicts : {}} (aucun verdict « juge » n'est rendu ici). [rend: 1]
    ⑥ TRAITEMENT — E5G : SANS reposer ni commiter la grille (C3 du superviseur R-759 du 04-12-2026 : elle est déjà là,
      « git commit : nothing to commit » rougirait), la porte d'un envoi (la garde du code jugé passe d'abord) ; chaque
      version doit être NON TRANCHÉE, motif et premier bloquant de GRILLE_ATTENDUE, sans regard, ses lignes « critère
      décidé non branché » et « ligne BRANCHÉE non prouvée » ÉGALES à celles de `lignes_que_la_porte_doit_refuser`,
      aucune autre faute ; le garde-fou appelé dans ce processus rend la même liste que la porte (NB4). Puis arrêt.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — REU9 §2 et le superviseur R-759 du 04-12-2026 (voie (i), DE FOND sous C1 à C3) : depuis A-1257,
      CONTROLER_LA_GRILLE.py est dans l'empreinte du juge (39 fichiers) ; une porte ne juge que le code sur lequel la
      déclaration a été prise. Remettre la vraie grille après des déclarations prises sous la simulée rendait NON
      JUGEABLE « empreinte_code_juge » : E5G rougissait (passage 47423978668). Ici déclarations et porte voient le même
      code, comme en production.
    ⑨ CE QUI CLOCHE — ① E5bis et E5ter ne sont pas joués ici (C2) : sous grille réelle, les versions refusées par la
      grille restent NON TRANCHÉE (raison « envoi ») là où elles exigent NON JUGEABLE ; le ⑥③ de la porte d'un envoi
      (JUGER_UNE_FICHE, « chaque autre est NON JUGEABLE au motif envoi ») ne dit pas ce cas — un des 39 fichiers, à
      consigner au BACKLOG, non réparé ici. ② Ce passage n'éprouve aucun regard : rien de ce qui suit le regard ne se
      joue sous grille réelle tant que des lignes restent non branchées. ③ Plus lent que le passage simulé (la vraie
      grille se contrôle à chaque porte) : non mesuré en local (règle A-1268).
    ⑩ EFFET — Un appel de la porte (aucun regard attendu).
    ⑪ TERMINAISON — Rend la main ; lève Rouge (une étape a dévié, ou la garde du code jugé) ; la porte est bornée
      (900 s, `lancer`). Un de mes appels peut-il ne pas revenir ? Non : `lancer` est borné. [sort: non]
    """
    # ── E5G · LE GARDE-FOU DE LA GRILLE, RÉEL (lot M1FUS8, défaut R4-1 du RELU Cowork ; A-1067, A-1109) ─────────────
    # La vraie grille (avec sa copie datée de la loi, celle du BACKLOG, le prouveur, son reçu et tests/) est dans le
    # dépôt jetable depuis sa fabrication, engagée au commit d'E1 : rien à reposer ni à commiter (C3). L'envoi « BONNE »
    # doit être refusé AVANT tout regard, NON TRANCHÉE, motif et bloquant FIXÉS D'AVANCE (GRILLE_ATTENDUE), lignes
    # CALCULÉES (A-1230).
    rg = porte_envoi(D, versions, "E5G")
    att = dict(GRILLE_ATTENDUE)
    # A-1230 (03-12-2026, superviseur R-759 de fusion13, N16) : PLUS DE LISTE FIGÉE. Les lignes attendues se
    # CALCULENT, par une lecture indépendante du contrôleur (csv et json lus ici), sur la grille et le reçu posés
    # dans le dépôt jetable : la porte refuse EXACTEMENT les lignes non branchées de sa portée (étapes hors 6 et
    # DIRECT, A-1109), dans l'ordre de la grille, et les lignes BRANCHÉES que le reçu du prouveur dit REFUSÉES.
    att["lignes"], att["non_prouvees"] = lignes_que_la_porte_doit_refuser(D)
    # 10-12-2026 (A-1371 ①) : les deux portes du premier verdict (programmes/PORTES_DU_PREMIER_VERDICT.py) refusent par
    # ce qu'elles LISENT ; dans le dépôt jetable (aucun résultat GitHub du calibrage, aucun constat du banc) elles
    # refusent toujours. Leurs raisons portent CONTRATS.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT ; attendues : celles que
    # rend la fonction elle-même, appelée ici sur le même dépôt (comme `directs` plus bas).
    # 11-12-2026 (superviseur R-759, « RUSTINE, À REPRENDRE » sur aa443b42e) : le juge neutralise le séparateur de ses
    # raisons UNE fois, sur toute la liste (`JUGER_UNE_FICHE.raison_sans_le_separateur`) ; l'attendu passe par LA même
    # fonction (R-708), jamais par une recopie du remplacement.
    import CONTRATS_DES_FICHIERS as C_P
    import PORTES_DU_PREMIER_VERDICT as PV_D
    import JUGER_UNE_FICHE as JF_P
    att["portes"] = [JF_P.raison_sans_le_separateur(x) for x in PV_D.motifs_des_portes_du_premier_verdict(D)]
    exiger("E5G", bool(att["lignes"] or att["non_prouvees"] or att["portes"]),
           "la grille réelle et les portes du premier verdict ne retiennent plus rien : le verdict attendu "
           "(NON TRANCHÉE) est à revoir")
    for v in versions:
        r = rg[v]
        dits = [x for x in str((r["raisons"] or {}).get("grille", "")).split(C_P.SEPARATEUR_DES_RAISONS_DU_JUGE) if x]
        lignes = [x.split(" : ", 1)[1] for x in dits if x.startswith("critère décidé non branché : ")]
        # lot M1FUS12, A-1230 : les lignes BRANCHÉES refusées par le reçu, comparées à la propriété
        non_prouvees = sorted(x.split(" : ", 1)[1].split(" — ")[0] for x in dits
                              if x.startswith("ligne BRANCHÉE non prouvée : "))
        exiger("E5G", non_prouvees == sorted(att["non_prouvees"]),
               "%s : refusées par le reçu en trop %s · manquantes %s · verdict %s · motif %s · raisons %s" % (
                   v, sorted(set(non_prouvees) - set(att["non_prouvees"])),
                   sorted(set(att["non_prouvees"]) - set(non_prouvees)), r["verdict"], r["motif"],
                   sorted(r["raisons"] or {})))
        dits = [x for x in dits if not x.startswith("ligne BRANCHÉE non prouvée : ")]
        portes = [x for x in dits if x.startswith(C_P.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT)]
        exiger("E5G", portes == att["portes"], "%s : raisons des portes du premier verdict %s, attendu %s" % (
            v, portes, att["portes"]))
        dits = [x for x in dits if not x.startswith(C_P.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT)]
        exiger("E5G", r["verdict"] == C.MOTS_DU_VERDICT[att["verdict"]] and r["motif"] == att["motif"]
               and r["premier_controle_bloquant"] == att["bloquant"] and r["regard"] is None
               and lignes == list(att["lignes"]) and len(dits) == len(lignes) + len(att["fautes"]),
               "%s : %s · %s · %s · regard %s · lignes en trop %s · manquantes %s · autres motifs %s" % (
                   v, r["verdict"], r["motif"], r["premier_controle_bloquant"], r["regard"],
                   sorted(set(lignes) - set(att["lignes"])), sorted(set(att["lignes"]) - set(lignes)),
                   [x for x in dits if not x.startswith("critère décidé non branché : ")][:5]))
        autres = [x for x in dits if not x.startswith("critère décidé non branché : ")]
        exiger("E5G", len(autres) == len(att["fautes"])
               and all(a.startswith(p) for a, p in zip(sorted(autres), sorted(att["fautes"]))),
               "%s : fautes de grille %s, attendu %s" % (v, autres, att["fautes"]))
    # NB4 (lot M1FUS10) : le garde-fou de la porte, appelé ICI dans le processus sur le même dépôt, rend la même
    # liste que la porte réelle (la porte juge en processus neuf : aucun arbre syntaxique ne voyait l'appel)
    import JUGER_UNE_FICHE as JF_D
    directs = JF_D._refus_de_la_grille(D)
    dits0 = [x for x in str((rg[versions[0]]["raisons"] or {}).get("grille", "")).split(
        C_P.SEPARATEUR_DES_RAISONS_DU_JUGE) if x]
    exiger("E5G", directs == dits0, "garde-fou dans le processus : %d motif(s), porte : %d" % (len(directs),
                                                                                                len(dits0)))
    rel.append(("E5G garde-fou de la grille", "%s · %s · bloquant %s · %d lignes (b), égales à l'attendu · "
                "regard %s" % (rg[versions[0]]["verdict"], rg[versions[0]]["motif"],
                               rg[versions[0]]["premier_controle_bloquant"], len(att["lignes"]),
                               rg[versions[0]]["regard"])))
    return {"etapes": rel, "verdicts": {}}


# LES PASSAGES DÉCALÉS (essai-rg2, ⓪sexies de l'en-tête) : les refus d'E7, E7bis (passage simulé d'avant essai-rg2) et
# E7G (passage réel d'essai-rg) sont repris MOT POUR MOT ; seul l'état du dépôt change, posé dès E0ter
def passage_decale_apres_e5(D, versions, dates, C, rel, etape):
    """Joue UNE porte d'envoi sur un dépôt jetable dont une constante est décalée depuis E0ter, puis arrête le chemin.

    ① RÔLE — Éprouver que la porte refuse AVANT tout regard une déclaration dont la frontière 70/30 (E7, JQ-4) ou la
      fin des années d'examen (E7bis, R4-2 ; E7G sous grille réelle, NB1) diffère de la constante du dépôt, le code
      étant INCHANGÉ depuis la déclaration — le seul cas que garde `frontiere_refusee` (MODULE_JUGEMENT) depuis A-1257.
    ② CONTEXTE D'APPEL — `chemin`, juste après E5, quand `decalage` est donné : jeton « @FRONTIERE_DECALEE » → E7,
      « @FIN_DECALEE » → E7bis, « @FIN_DECALEE_GRILLE_REELLE » → E7G (PASSAGES) ; leurs sabotages (S10 → E7, S30 → E7bis,
      S33 → E7G) y sont envoyés par `passage_d_un_sabotage`.
    ③ ENTRÉE — `D` : le dépôt jetable · `versions` : les identifiants de l'envoi (J1PREP) · `dates` : ses séances ·
      `C` : le module CONTRATS_DES_FICHIERS du dépôt jetable · `rel` : le relevé d'E0 à E5, complété ici · `etape` :
      « E7 », « E7bis » ou « E7G ».
    ④ CONDITIONS D'ENTRÉE — main propre et poussé depuis J1PREP (aucun commit à faire : rien n'est posé ici) ; la
      constante décalée dans CONTRATS depuis E0ter ; la photo du code déclaré prise à E1. Une autre `etape` lève
      ValueError (R-734).
    ⑤ SORTIE — UNE valeur : {etapes : rel, verdicts : {}}. [rend: 1]
    ⑥ TRAITEMENT — ① la porte d'un envoi (la garde du code jugé passe d'abord) ; ② chaque version doit être NON
      JUGEABLE, sans regard, avec : E7 — la raison « frontiere_70_30 » ; E7bis — la raison « frontiere_70_30 » qui dit
      « finissent le <dates[-1]> » (la fin de la déclaration, comparée à la fin décidée plus courte) ; E7G — la raison
      « frontiere_70_30 » et AUCUNE raison « grille » (le refus NON JUGEABLE passe avant le garde-fou de la grille) ;
      ③ une ligne au relevé ; arrêt. Exemple mesuré par le superviseur (sonde, 05-12-2026) sur fin −1 :
      « … les années d'examen déclarées finissent le 2025-12-31, la fin décidée est le 2025-12-30 … ».
    ⑦ UNITÉ — Des séances (dates AAAA-MM-JJ).
    ⑧ POURQUOI — RG_E7G et superviseur R-759 du 05-12-2026 (SUPERVISEUR_RG2.md, DE FOND) : un dépôt jetable ne porte
      qu'UN état du code jugé, celui que la déclaration d'E1 a photographié ; ce qui doit différer se pose AVANT E1,
      dans un passage à soi. Joués après la déclaration, E7, E7bis et E7G sortaient sur « empreinte_code_juge », et S10
      et S33 « mordaient » sur ce faux rouge sans rien éprouver.
    ⑨ CE QUI CLOCHE — ① Trois passages E0 → E5 de plus (≈ 3 × 52 s estimés, non mesurés en local, A-1268). ② Frontière
      et fin ne partagent pas un passage : `frontiere_refusee` compare d'abord la frontière, la fin ne serait jamais
      confrontée. ③ Une étape qui serait jouée APRÈS celle-ci sur ce dépôt lirait une constante décalée : d'où l'arrêt.
    ⑩ EFFET — Un appel de la porte (aucun regard attendu).
    ⑪ TERMINAISON — Rend la main ; lève Rouge (une étape a dévié, ou la garde du code jugé) ou ValueError ; la porte
      est bornée (900 s, `lancer`). Un de mes appels peut-il ne pas revenir ? Non : `lancer` est borné. [sort: non]
    """
    if etape not in ("E7", "E7bis", "E7G"):
        raise ValueError("passage décalé : étape %r inconnue" % etape)
    r7e = porte_envoi(D, versions, etape)
    r7 = r7e[versions[0]]
    if etape == "E7":
        exiger("E7", all(r7e[v]["verdict"] == C.MOTS_DU_VERDICT[3] and "frontiere_70_30" in (r7e[v]["raisons"] or {})
                         and r7e[v]["regard"] is None for v in versions), "frontière autre : %s" % r7e)
        rel.append(("E7 frontière autre refusée", "%s · %s · regard %s" % (r7["verdict"], (r7["raisons"] or {}).get(
            "frontiere_70_30", "")[:90], r7["regard"])))
    elif etape == "E7bis":
        exiger("E7bis", all(r7e[v]["verdict"] == C.MOTS_DU_VERDICT[3]
                            and "finissent le %s" % dates[-1] in str((r7e[v]["raisons"] or {}).get("frontiere_70_30"))
                            and r7e[v]["regard"] is None for v in versions), "fin autre : %s" % r7e)
        rel.append(("E7bis fin d'examen autre refusée", "%s · %s · regard %s" % (
            r7["verdict"], str((r7["raisons"] or {}).get("frontiere_70_30"))[:110], r7["regard"])))
    else:
        exiger("E7G", all(r7e[v]["verdict"] == C.MOTS_DU_VERDICT[3] and "frontiere_70_30" in (r7e[v]["raisons"] or {})
                          and "grille" not in (r7e[v]["raisons"] or {}) and r7e[v]["regard"] is None for v in versions),
               "grille réelle, fin autre : %s" % {v: (r7e[v]["verdict"], r7e[v]["motif"], sorted(r7e[v]["raisons"] or {}))
                                                    for v in versions})
        rel.append(("E7G refus avant le garde-fou", "%s · %s · regard %s" % (
            r7["verdict"], sorted(r7["raisons"] or {}), r7["regard"])))
    return {"etapes": rel, "verdicts": {}}


def verdict_attendu(r, mots, attendu_fixe):
    """Confronte le rendu de la porte au verdict FIXÉ D'AVANCE de son envoi ; rend (« VERT » | « ROUGE », détail).

    ① RÔLE — Le contrôle final de la répétition générale. ② CONTEXTE D'APPEL — `chemin`, E6, pour chaque version.
    ③ ENTRÉE — `r` : le rendu réduit de la porte (verdict, motif, premier_controle_bloquant, etats, roles, raisons, k,
      k_autres, regard) · `mots` : CONTRATS.MOTS_DU_VERDICT · `attendu_fixe` : une valeur de VERDICTS_ATTENDUS.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — DEUX valeurs : l'état, le détail. [rend: 2]
    ⑥ TRAITEMENT — ① k est un entier · ② chaque contrôle de « passe » est PASSE · ③ verdict, motif et premier contrôle
      bloquant égaux, mot pour mot, à l'attendu · ③bis (lot ONC-REPLI) si l'attendu donne « methode » : la méthode du
      nombre d'essais lue au détail du contrôle 1 est celle-là, et sa raison contient le mot donné (ou est vide si le
      mot est vide) · ④ si l'attendu donne « seul_manque » : parmi les contrôles qui
      DÉCIDENT (rôle « CONDITION » de CONTRATS.ROLES_D_UN_CONTROLE), le seul qui n'est ni PASSE ni SANS_OBJET est celui-là (« Validée à une mesure
      près »). Tout écart → ROUGE.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1077 : « une stratégie témoin dont on connaît d'avance le résultat » ; A-1074 : le
      verdict attendu est un des quatre verdicts (consigne du Chat du 03-12-2026, lot M1FUS3). ⑨ CE QUI CLOCHE — La
      voie « Validée » n'est pas jouée : le Sharpe dégonflé n'a pas d'auteur ; ④ montre qu'il est le seul manque.
      ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    e = r.get("etats") or {}
    if not isinstance(r.get("k"), int):
        return "ROUGE", "k non lu : %r (raisons %s)" % (r.get("k"), r.get("raisons"))
    pas_passe = [c for c in attendu_fixe["passe"] if e.get(c) != "PASSE"]
    if pas_passe:
        return "ROUGE", "contrôles qui devaient PASSER : %s · %s · %s" % (
            {c: e.get(c) for c in pas_passe}, r.get("motif"), r.get("raisons"))
    pas_bloque = [c for c in attendu_fixe.get("bloque", ()) if e.get(c) != "BLOQUE"]
    if pas_bloque:
        return "ROUGE", "contrôles qui devaient BLOQUER : %s · %s" % ({c: e.get(c) for c in pas_bloque}, r.get("raisons"))
    if attendu_fixe.get("methode"):
        # lot ONC-REPLI : la méthode du nombre d'essais, au détail du contrôle 1, et un mot de sa raison ("" : vide)
        m_att, mot_m = attendu_fixe["methode"]
        r_m = r.get("raison_de_la_methode")
        if r.get("methode_du_nombre_d_essais") != m_att or not isinstance(r_m, str) or (
                mot_m not in r_m if mot_m else r_m != ""):
            return "ROUGE", "méthode du nombre d'essais %r (raison %r), attendu %r avec « %s »" % (
                r.get("methode_du_nombre_d_essais"), r_m, m_att, mot_m)
    if attendu_fixe.get("raison_contient"):
        cle_r, mot_r = attendu_fixe["raison_contient"]
        if mot_r not in str((r.get("raisons") or {}).get(cle_r, "")):
            return "ROUGE", "raison de %s sans « %s » : %r" % (cle_r, mot_r, (r.get("raisons") or {}).get(cle_r))
    obtenu = (r.get("verdict"), r.get("motif"), r.get("premier_controle_bloquant"))
    attendu = (mots[attendu_fixe["verdict"]], attendu_fixe["motif"], attendu_fixe["bloquant"])
    if obtenu != attendu:
        return "ROUGE", "verdict obtenu %r, attendu %r · états %s" % (obtenu, attendu, e)
    if attendu_fixe.get("seul_manque"):
        roles = r.get("roles") or {}
        manques = sorted(c for c, x in e.items() if roles.get(c) == "CONDITION" and x not in ("PASSE", "SANS_OBJET"))
        if manques != [attendu_fixe["seul_manque"]]:
            return "ROUGE", "« Validée à une mesure près » faux : contrôles qui décident et manquent %s · états %s · " \
                            "rôles %s" % (manques, e, roles)
    return "VERT", "verdict égal à l'attendu : %r" % (attendu,)


# LA PHOTO DU CODE DÉCLARÉ, par dépôt jetable (essai-rg2) : {D : {chemin relatif : sha256 des octets[:16]}} ; posée à
# E1 par `chemin`, reprise par S7 seulement (changement voulu, attesté là) ; lue par `verifier_le_code_declare`
_PHOTO_DU_CODE_DECLARE = {}


def _octets_haches(D, fichiers):
    """Rend {chemin relatif : sha256 des octets[:16], ou None si le fichier n'existe plus}.
    ① RÔLE — le hachage commun de la photo et de la vérification (R-708). ② CONTEXTE D'APPEL — `photographier_le_code`,
    `verifier_le_code_declare`. ③ ENTRÉE — le dépôt jetable, les chemins relatifs. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1] ⑥ TRAITEMENT — lire les octets, sha256, 16 caractères ; un
    fichier absent vaut None (« retiré »). ⑦ UNITÉ — —. ⑧ POURQUOI — quelques millisecondes pour 40 fichiers.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit. ⑪ TERMINAISON — Rend la main ; lève OSError autre qu'un fichier absent.
    Un de mes appels peut-il ne pas revenir ? Non. [sort: non]"""
    import hashlib
    rendu = {}
    for rel_f in fichiers:
        try:
            with open(os.path.join(D, rel_f), "rb") as fl:
                rendu[rel_f] = hashlib.sha256(fl.read()).hexdigest()[:16]
        except FileNotFoundError:
            rendu[rel_f] = None
    return rendu


def photographier_le_code(D, DS, fiche_id):
    """Rend la photo des octets du code jugé du dépôt jetable : les 39 fichiers du juge et le module de signal de la fiche.

    ① RÔLE — Fixer l'état exact du code que la déclaration a couvert, pour que la garde du code jugé
      (`verifier_le_code_declare`) dise, avant chaque porte, quel fichier a changé depuis.
    ② CONTEXTE D'APPEL — `chemin`, à E1 juste après les gestes git (C1 du superviseur R-759 du 05-12-2026), et après
      le commit de S7 (C2 : le changement voulu reprend la photo).
    ③ ENTRÉE — `D` : le dépôt jetable · `DS` : le module DECLARER_UNE_STRATEGIE du dépôt jetable · `fiche_id` : la
      fiche dont le module de signal entre dans la photo (la mère RG-MERE ; ses versions portent le même, E5 le vérifie).
    ④ CONDITIONS D'ENTRÉE — la fiche au registre du dépôt jetable ; chaque fichier de `DS.programmes_du_juge(D)` existe
      (sinon OSError, que `un_passage` range en contrôle impossible, R-734).
    ⑤ SORTIE — UNE valeur : {chemin relatif à D : 16 premiers caractères hexadécimaux du sha256 de ses OCTETS}.
      Exemple de clés : « emp.py », « programmes/CONTRATS_DES_FICHIERS.py », « programmes/JUGER_UNE_FICHE.py ».
      [rend: 1]
    ⑥ TRAITEMENT — ① la liste : `DS.programmes_du_juge(D)` (la même fermeture des imports que l'empreinte du juge,
      R-708 ; environ 0,9 s mesuré le 05-12-2026, d'où une seule fois par photo) ; ② plus le module de signal, lu par
      `JUGE_DES_STRATEGIES.declaration_du_signal(fiche)[0]` — la lecture même de `lire_la_declaration`
      (DECLARER_UNE_STRATEGIE, qui recalcule `empreinte_code_signal` au regard) ; une case vide n'ajoute rien ;
      ③ hacher les octets de chacun (`_octets_haches`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les OCTETS et non `empreintes_du_code` (superviseur R-759, §2 et §5 geste 1) : quelques millisecondes
      par porte au lieu d'environ 1 s, et plus strict qu'`emp.empreinte` (qui ignore les textes explicatifs) ; la
      répétition ne retouche aucun texte après E1, la sévérité de plus ne coûte donc aucun faux rouge.
    ⑨ CE QUI CLOCHE — ① Plus stricte que la porte : un texte explicatif changé après E1 rougirait ici, pas à la porte
      (aucun geste de la RG ne le fait ; sens prudent). ② La liste est prise à la photo : un fichier que le juge se
      mettrait à importer n'y est pas — mais il ne peut l'importer que si l'un des fichiers photographiés change, et
      celui-là, la vérification le voit.
    ⑩ EFFET — Lit des fichiers ; aucun écrit.
    ⑪ TERMINAISON — Rend la main ; lève OSError ou l'exception de `programmes_du_juge` (ImportIntrouvable). Un de mes
      appels peut-il ne pas revenir ? Non : lectures de fichiers locaux. [sort: non]
    """
    import JUGE_DES_STRATEGIES as JS
    import CONTRATS_DES_FICHIERS as CF
    fichiers = list(DS.programmes_du_juge(D))
    module = JS.declaration_du_signal(CF.lire_les_fiches(D).get(fiche_id) or {})[0].strip()
    if module and module not in fichiers:
        fichiers.append(module)
    photo = _octets_haches(D, fichiers)
    absents = sorted(f for f, e in photo.items() if e is None)
    if absents:
        raise OSError("photo du code : fichiers du juge absents %s" % absents)
    return photo


def verifier_le_code_declare(D, etape):
    """La GARDE DU CODE JUGÉ : lève Rouge « GARDE_CODE » si l'un des fichiers du juge a changé depuis la photo.

    ① RÔLE — Qu'aucun geste de la répétition ne réécrive, entre la déclaration et une porte, l'un des fichiers que
      l'empreinte du juge couvre, sans que la répétition le dise elle-même, en nommant le fichier.
    ② CONTEXTE D'APPEL — en tête de `porte` et de `porte_envoi`, pour qu'aucun appel de la porte ne puisse l'oublier
      (superviseur R-759 du 05-12-2026, §5 geste 3).
    ③ ENTRÉE — `D` : le dépôt jetable · `etape` : l'étape de la porte qui suit (« E6 », « E7G »…), pour le message.
    ④ CONDITIONS D'ENTRÉE — la photo de `D` posée à E1 (`_PHOTO_DU_CODE_DECLARE`). Sans photo : RuntimeError — le
      contrôle n'a pas pu tourner (R-734), ce n'est ni vert ni rouge.
    ⑤ SORTIE — aucune valeur. [rend: 0]
    ⑥ TRAITEMENT — ① la photo de référence ; ② les octets des MÊMES fichiers, hachés de nouveau (`_octets_haches` ;
      la liste n'est pas recalculée : environ 0,9 s de moins par porte, voir ⑨② de `photographier_le_code`) ; ③ les
      fichiers changés ou retirés, triés ; ④ un écart → `exiger("GARDE_CODE", False, "avant <étape> : code
      jugé changé depuis la déclaration (E1) : [<fichiers>]")`. Exemple : le défaut du passage 47443679640 (E7, fin
      décalée après E1) donnerait « GARDE_CODE : avant E7 : … : ['programmes/CONTRATS_DES_FICHIERS.py'] ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — RG_E7G : le même défaut (un des 39 réécrit après la déclaration) a coûté deux passages GitHub (E5G,
      puis E7/E7G) et s'est déguisé en « MORD » pour S10 et S33. Une PROPRIÉTÉ (le code a-t-il changé ?), jamais une
      liste de gestes : la garde voit aussi un geste nouveau. Son étape à elle (C3) : levée sous l'étape de la porte,
      elle referait un faux MORD pour le sabotage qui vise cette étape ; « GARDE_CODE » ne commence par aucune étape
      visée.
    ⑨ CE QUI CLOCHE — ① Ne voit pas un changement fait puis défait entre deux portes (sans effet sur la porte : sans
      objet). ② Les gestes des épreuves EPREUVES_J et EPREUVES_DU_REGARD_UNIQUE ne sont pas couverts (superviseur §3,
      non examinés). ③ Le sabotage S36 l'éprouve ; neutralisée, S36 tombe à E6 sur « empreinte_code_juge ».
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; lève Rouge ou RuntimeError. Un de mes appels peut-il ne pas revenir ? Non. [sort: non]
    """
    if D not in _PHOTO_DU_CODE_DECLARE:
        raise RuntimeError("garde du code jugé : aucune photo pour %s avant %s (contrôle impossible, R-734)" % (D, etape))
    avant = _PHOTO_DU_CODE_DECLARE[D]
    apres = _octets_haches(D, list(avant))
    ecarts = sorted(f for f in avant if avant[f] != apres[f])
    exiger("GARDE_CODE", not ecarts, "avant %s : code jugé changé depuis la déclaration (E1) : %s" % (etape, ecarts))


def porte(D, version, etape):
    """Appelle LA porte du juge sur `version`, en processus neuf ; rend son rendu réduit.
    ① RÔLE — un jugement réel, par `JUGER_UNE_FICHE.juger_une_fiche(depot, version, "2")`. ② CONTEXTE D'APPEL —
    `chemin`, T8a, A6b, E6bis. ③ ENTRÉE — le dépôt jetable, la version, l'étape (pour le rouge). ④ CONDITIONS
    D'ENTRÉE — main propre et poussé ; la photo du code déclaré prise à E1. ⑤ SORTIE — UNE valeur : {verdict, motif,
    premier_controle_bloquant, etats, raisons, k, regard}. [rend: 1] ⑥ TRAITEMENT — ① la garde du code jugé
    (`verifier_le_code_declare`, essai-rg2) ; ② `lancer` le texte JUGER, lire la dernière ligne « RENDU ». ⑦ UNITÉ — —.
    ⑧ POURQUOI — un seul appel, partout ; la garde en tête, pour qu'aucun appel ne l'oublie. ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — celui de la porte (un regard poussé, s'il est inscrit). ⑪ TERMINAISON — bornée (900 s) ; lève Rouge
    (garde, ou sans rendu) ou RuntimeError (aucune photo). [sort: non]"""
    verifier_le_code_declare(D, etape)
    code, dit = lancer(D, "-c", JUGER % (D, D, version))
    ligne = [l for l in dit.splitlines() if l.startswith("RENDU ")]
    exiger(etape, code == 0 and ligne, "%s : code %d : %s" % (version, code, dit[-600:]))
    return json.loads(ligne[-1][len("RENDU "):])


def porte_envoi(D, versions, etape):
    """Appelle LA porte d'un ENVOI sur toutes ses versions, en processus neuf ; rend {version : rendu réduit}.
    ① RÔLE — le jugement réel d'un envoi, par `JUGER_UNE_FICHE.juger_un_envoi(depot, (SID, ESSAI), versions, "2")`
    (lot M1FUS4). ② CONTEXTE D'APPEL — `chemin` (E5bis, E5ter, T9, T8b, A6, E6 et S8, E6bis, E5quater, E8),
    `passage_reel_apres_e5` (E5G), `passage_decale_apres_e5` (E7, E7bis, E7G). ③ ENTRÉE — le dépôt jetable, les
    versions, l'étape. ④ CONDITIONS D'ENTRÉE — main propre et poussé ; la photo du code déclaré prise à E1.
    ⑤ SORTIE — UNE valeur : {version : rendu réduit}. [rend: 1] ⑥ TRAITEMENT — ① la garde du code jugé
    (`verifier_le_code_declare`, essai-rg2) ; ② `lancer` le texte JUGER_ENVOI, lire les lignes « RENDU ».
    ⑦ UNITÉ — —. ⑧ POURQUOI — la décision du Chat du 03-12-2026 à 09h50 (un appel par envoi) ; la garde en tête,
    pour qu'aucun appel ne l'oublie. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de la porte (un regard poussé pour
    l'envoi, s'il est jugeable). ⑪ TERMINAISON — bornée (900 s) ; lève Rouge (garde, ou sans rendu) ou RuntimeError
    (aucune photo). [sort: non]"""
    verifier_le_code_declare(D, etape)
    code, dit = lancer(D, "-c", JUGER_ENVOI % (D, D, (SID, ESSAI), list(versions)))
    lignes = [json.loads(l[len("RENDU "):]) for l in dit.splitlines() if l.startswith("RENDU ")]
    exiger(etape, code == 0 and len(lignes) == len(versions), "envoi %s : code %d : %s" % (versions, code, dit[-600:]))
    return {r["version"]: r for r in lignes}


def pousser(D, etape, message):
    """Commite tout et pousse sur main du dépôt jetable. ① RÔLE — garder main propre et poussé (la porte l'exige).
    ② CONTEXTE D'APPEL — `chemin`, E7, E8. ③ ENTRÉE — dépôt, étape, message. ④ CONDITIONS D'ENTRÉE — git.
    ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — add, commit, push, fetch. ⑦ UNITÉ — —. ⑧ POURQUOI — —.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — un commit. ⑪ TERMINAISON — Rend la main ou lève Rouge. [sort: non]"""
    for a in (("add", "-A"), ("commit", "-q", "-m", message), ("push", "-q", "origin", "main"), ("fetch", "-q", "origin")):
        code, dit = git(D, *a)
        exiger(etape, code == 0, "git %s : %s" % (a[0], dit))


def indice_fabrique(D, lignes=None):
    """Remplace l'indice du dépôt jetable par un indice FABRIQUÉ à partir des cours fabriqués.
    ① RÔLE — Donner aux types de marché et au calendrier du dépôt jetable un indice qui ne doit rien à l'indice réel.
    ② CONTEXTE D'APPEL — `chemin`, E0, avant tout usage de l'indice. ③ ENTRÉE — le dépôt jetable · `lignes` : None
      (les cours du dépôt), ou les lignes de cours d'où tirer l'indice — l'envoi « REFUSEE » passe celles de l'envoi
      « BONNE » : ses 30 % s'effondrent (−57 % mesurés sur la moyenne des trois clôtures) et l'indice tiré d'eux n'a
      plus qu'un retournement (« découpage impossible », mesuré le 03-12-2026) ; le marché reste celui de « BONNE ».
    ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv fabriqué (épreuve J). ⑤ SORTIE — aucune. [rend: 0]
    ⑥ TRAITEMENT — par séance : 100 × exp(tendance fabriquée) × moyenne des trois clôtures fabriquées ÷ leur moyenne
      de la première séance, dans les colonnes `bnains` et `yahoo` (contrat INDICE_CAC40) ; seules les séances
      fabriquées (2024-01-02 → 2025-12-31). La tendance (un sommet fin septembre 2024, un creux fin mars 2025) donne à la
      datation de Pagan et Sossounov les retournements qu'un indice plat n'a pas (mesuré le 03-12-2026 sans elle :
      « 1 point(s) de retournement : découpage impossible »).
    ⑦ UNITÉ — points d'indice. ⑧ POURQUOI — consigne du 03-12-2026 : « N'utilise jamais l'indice réel » ; `fabriquer`
      copie le vrai fichier (il sert de calendrier à l'épreuve J) : la répétition l'écrase AVANT de le lire.
    ⑨ CE QUI CLOCHE — Le calendrier du dépôt jetable s'arrête au 2025-12-31 (puis la liste d'Euronext).
    ⑩ EFFET — Écrit donnees/sources_indice/INDICE_CAC40.csv du dépôt jetable. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    par_date = {}
    if lignes is not None:
        for l in lignes:
            par_date.setdefault(l[1], []).append(float(l[5]))
    else:
        with open(os.path.join(D, "donnees", "cours_maitre.csv"), encoding="utf-8") as f:
            for l in csv.DictReader(f):
                par_date.setdefault(l["date"], []).append(float(l["close"]))
    jours = sorted(par_date)
    base = sum(par_date[jours[0]]) / len(par_date[jours[0]])
    import bisect
    import math
    # la TENDANCE FABRIQUÉE (logarithme), linéaire entre ces points : un sommet fin septembre 2024 et un creux fin mars 2025,
    # à huit mois au moins des bords (fenêtre des sommets de Pagan et Sossounov, réglages du dépôt), mouvements > 0,20
    points = [("2024-01-01", 0.0), ("2024-09-30", 0.35), ("2025-03-31", -0.05), ("2025-12-31", 0.25)]
    xs = [x for x, _ in points]

    def tendance(d):
        """Rend le logarithme de la tendance fabriquée au jour `d`.
        ① RÔLE — la forme de l'indice fabriqué. ② CONTEXTE D'APPEL — `indice_fabrique`, une fois par séance.
        ③ ENTRÉE — `d` : AAAA-MM-JJ. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : un nombre. [rend: 1]
        ⑥ TRAITEMENT — interpolation linéaire en jours civils entre les deux points qui encadrent `d` (les bords
        prolongent le premier ou le dernier segment). ⑦ UNITÉ — logarithme népérien. ⑧ POURQUOI — voir `indice_fabrique`.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]"""
        from datetime import date as _d
        k = min(max(bisect.bisect_right(xs, d), 1), len(points) - 1)
        (x0, y0), (x1, y1) = points[k - 1], points[k]
        t0, t1, tt = (_d.fromisoformat(x).toordinal() for x in (x0, x1, d))
        return y0 + (y1 - y0) * (tt - t0) / (t1 - t0)
    with open(os.path.join(D, "donnees", "sources_indice", "INDICE_CAC40.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "bnains", "yahoo"])
        for d in jours:
            v = "%.4f" % (100.0 * math.exp(tendance(d)) * sum(par_date[d]) / len(par_date[d]) / base)
            w.writerow([d, v, v])


def poser_la_frontiere(D, date, fin):
    """Écrit la frontière décidée ET la fin des années d'examen décidée DU DÉPÔT JETABLE dans sa copie de CONTRATS.
    ① RÔLE — Donner au dépôt jetable SA frontière et SA fin (celles de ses cours fabriqués), le juge restant inchangé.
    ② CONTEXTE D'APPEL — `chemin`, E0ter seulement (avant toute déclaration), décalée dès E0 dans les passages
      @FRONTIERE_DECALEE, @FIN_DECALEE et @FIN_DECALEE_GRILLE_REELLE (essai-rg2, ⓪sexies de l'en-tête) ; le sabotage
      S36, qui l'appelle APRÈS les déclarations exprès ; l'épreuve J (`figer_les_types_du_depot`). ③ ENTRÉE — le dépôt jetable, la date de la frontière, la date de fin (AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — chaque constante écrite une fois (F5 et F9 de l'épreuve M1JUGE). ⑤ SORTIE — aucune.
    [rend: 0] ⑥ TRAITEMENT — remplacer la seule ligne « FRONTIERE_70_30_DECIDEE = "<date>" », puis la seule ligne
    « FIN_DES_ANNEES_D_EXAMEN_DECIDEE = "<date>" ». ⑦ UNITÉ — des dates de séance.
    ⑧ POURQUOI — Les cours fabriqués (2024-2025) ne peuvent ni couper au 2018-10-15 ni finir au 2023-12-29 ; les deux
      constantes vivent dans le dépôt (A-1155, JQ-4 ; R4-2 du RELU Cowork du 03-12-2026 pour la fin, lot M1FUS8).
      Appelée seulement avant E1 : CONTRATS_DES_FICHIERS.py est l'un des 39 fichiers de l'empreinte du juge (A-1257),
      et la valeur d'une constante est hachée ; appelée après une déclaration, la porte sort sur « empreinte_code_juge »
      (RG_E7G, passage 47443679640) — la garde du code jugé le dit alors (S36).
    ⑨ CE QUI CLOCHE — ① Réécrit l'un des 39 fichiers du juge : tout appel après E1 rend les déclarations fausses ; seul
      S36 le fait, exprès. ⑩ EFFET — Écrit la copie jetable, jamais le dépôt source.
    ⑪ TERMINAISON — Rend la main ; lève RuntimeError si une ligne n'est pas unique. [sort: non]"""
    import re
    f_c = os.path.join(D, "programmes", "CONTRATS_DES_FICHIERS.py")
    texte = open(f_c, encoding="utf-8").read()
    for nom, valeur in (("FRONTIERE_70_30_DECIDEE", date), ("FIN_DES_ANNEES_D_EXAMEN_DECIDEE", fin)):
        texte, n = re.subn(r'(?m)^%s = "\d{4}-\d{2}-\d{2}"$' % nom, '%s = "%s"' % (nom, valeur), texte)
        if n != 1:
            raise RuntimeError("%s écrite %d fois dans la copie" % (nom, n))
    open(f_c, "w", encoding="utf-8").write(texte)


# LE TEXTE QUE LA SIMULATION REMPLACE dans la copie jetable de CONTROLER_LA_GRILLE.py : le corps entier de
# `motifs_de_refus_du_verdict` à partir de son premier geste (le dépôt jetable ne porte ni la grille ni la loi : le
# contrôle tomberait en panne, et la panne refuse). Celui de la mise en direct, au message différent, n'est pas touché.
LIGNE_DU_REFUS_DE_LA_GRILLE = ('    try:\n        r = controler(racine, chemin_grille, source_loi, source_backlog)\n'
                               '    except Exception as ex:  # fermé par défaut : toute panne refuse\n'
                               '        return ["grille non contrôlée (%s) : %s" % (type(ex).__name__, ex)]\n')
SIMULATION_DE_LA_GRILLE = ("    return []   # SIMULATION DU DÉPÔT JETABLE (répétition générale, lot M1FUS8) : grille "
                           "entièrement branchée\n")
# LES PORTES DU PREMIER VERDICT (10-12-2026, A-1371 ① : E5-K-CALIBRAGE-VERT et P-BANC, BRANCHÉES sur
# programmes/PORTES_DU_PREMIER_VERDICT.py, que `JUGER_UNE_FICHE._refus_de_la_grille` appelle après la grille) : une grille
# SIMULÉE « entièrement branchée » doit aussi les ouvrir, sinon aucune fiche fabriquée ne passerait le regard (le dépôt
# jetable n'a ni résultat GitHub du calibrage ni constat du banc). Le TEXTE que la simulation remplace dans leur copie :
LIGNE_DES_PORTES_DU_PREMIER_VERDICT = "        motifs = refus_du_calibrage(racine) + refus_du_banc(racine)\n"
SIMULATION_DES_PORTES = ("        motifs = []   # SIMULATION DU DÉPÔT JETABLE (répétition générale) : portes du premier "
                         "verdict ouvertes\n")


def retirer_de_la_table_les_seuils_en_attente(D, source):
    """Retire de la table synthétique du REGISTRE jetable chaque clé que porte le fichier des seuils en attente.
    ① RÔLE — Que le juge du dépôt jetable lise ces seuils là où la vraie porte les lit : dans le fichier (exigence B1 du
      superviseur R-759 du 03-12-2026 : la répétition atteignait RÉFUTÉE par sa table synthétique, la porte réelle non).
    ② CONTEXTE D'APPEL — `chemin`, E0, juste après `fabriquer`. ③ ENTRÉE — le dépôt jetable, la racine source.
    ④ CONDITIONS D'ENTRÉE — gouvernance/REGISTRE_REGLES.md écrit par `fabriquer` (TABLE_SYNTHETIQUE de l'épreuve B).
    ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT — les clés : CONTRATS.CLES_DES_SEUILS_EN_ATTENTE de la source (lu, pas
      recopié, R-708) ; chaque ligne « | <clé> | » de la table est retirée. ⑦ UNITÉ — —. ⑧ POURQUOI — B1.
    ⑨ CE QUI CLOCHE — Les épreuves qui gardent la table synthétique entière (J, REGARD_UNIQUE) lisent encore ces clés
      deux fois ; le fichier recouvre la table, la valeur est la même au 03-12-2026 (0,30 et 0,05).
    ⑩ EFFET — Réécrit le REGISTRE jetable. ⑪ TERMINAISON — Rend la main ; lève RuntimeError si une clé n'est pas
      retirée exactement une fois. [sort: non]"""
    cs = charger(os.path.join(source, "programmes", "CONTRATS_DES_FICHIERS.py"), "contrat_des_seuils_en_attente")
    f_r = os.path.join(D, "gouvernance", "REGISTRE_REGLES.md")
    lignes = open(f_r, encoding="utf-8").read().splitlines(True)
    gardees = [l for l in lignes if not any(l.strip().startswith("| %s |" % c) for c in cs.CLES_DES_SEUILS_EN_ATTENTE)]
    retirees = len(lignes) - len(gardees)
    presentes = [c for c in cs.CLES_DES_SEUILS_EN_ATTENTE if any(l.strip().startswith("| %s |" % c) for l in lignes)]
    if retirees != len(presentes):
        raise RuntimeError("table synthétique : %d ligne(s) retirée(s) pour %d clé(s)" % (retirees, len(presentes)))
    open(f_r, "w", encoding="utf-8").write("".join(gardees))


def lignes_que_la_porte_doit_refuser(D):
    """Rend ce que la porte du verdict DOIT refuser, lu directement dans la grille et le reçu du dépôt jetable.
    ① RÔLE — La PROPRIÉTÉ qui remplace les listes figées d'E5G (A-1230 ; N16 du superviseur R-759 de fusion13 : « réparer
      par une propriété plutôt que par l'énumération »). ② CONTEXTE D'APPEL — E5G, `passage_reel_apres_e5`.
    ③ ENTRÉE — D : le dépôt jetable, où `poser_la_grille(simulee=False)` a recopié la grille et le reçu.
    ④ CONDITIONS D'ENTRÉE — la grille se lit (sinon l'exception rougit E5G par `exiger`, plus haut).
    ⑤ SORTIE — DEUX valeurs : les identifiants DÉCIDÉ_NON_BRANCHÉ des étapes autres que 6 et DIRECT, dans l'ordre de la
      grille ; les identifiants BRANCHÉ de ces mêmes étapes que le reçu dit REFUSÉE, triés. [rend: 2]
    ⑥ TRAITEMENT — csv « ; » ; json du reçu (absent → aucune REFUSÉE : la porte n'en refuse alors aucune, A-1230).
    ⑦ UNITÉ — —. ⑧ POURQUOI — Une liste recopiée change à chaque lot, et le geste attendu devient « recopier la nouvelle
      liste » (N1, N16) ; une lecture indépendante du contrôleur dit ce que la porte doit faire sans dépendre de lui.
    ⑨ CE QUI CLOCHE — Le reçu est lu sans vérifier son sceau ni sa forme : un reçu faux ferait refuser TOUTES les lignes
      par la porte, et E5G rougirait (refusées en trop) — sens prudent. ⑩ EFFET — Lit. ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    import CONTRATS_DES_FICHIERS as CS
    with open(os.path.join(D, CS.GRILLE_R505), encoding="utf-8", newline="") as f:
        grille = list(csv.DictReader(f, delimiter=";"))
    portee = [l for l in grille if l.get("etape") not in ("6", "DIRECT")]
    try:
        with open(os.path.join(D, CS.RECU_DES_LIGNES_BRANCHEES), encoding="utf-8") as f:
            verdicts = {i: e.get("verdict") for i, e in (json.load(f).get("lignes") or {}).items()}
    except FileNotFoundError:
        verdicts = {}
    return ([l["identifiant"] for l in portee if l.get("etat") == "DÉCIDÉ_NON_BRANCHÉ"],
            sorted(l["identifiant"] for l in portee if l.get("etat") == "BRANCHÉ"
                   and verdicts.get(l["identifiant"]) == "REFUSÉE"))


def poser_la_grille(D, source, simulee):
    """Donne au dépôt jetable soit une grille SIMULÉE entièrement branchée, soit le contrôle RÉEL de la grille.
    ① RÔLE — Permettre d'éprouver ce qui suit le regard alors que le garde-fou A-1067 refuse aujourd'hui tout verdict, et
      d'éprouver le garde-fou lui-même sur des passages dédiés (E5G au passage réel ; E7G au passage
      @FIN_DECALEE_GRILLE_REELLE, essai-rg2). ② CONTEXTE D'APPEL — `fabriquer` de l'épreuve J
      (simulee=True, avant le premier commit : la répétition, l'épreuve J et celle du regard unique en héritent) ;
      `chemin`, passage réel seulement, juste après `fabriquer` et avant toute déclaration (False, une fois ; jamais
      remise ensuite — essai-rg, ⓪quinquies de l'en-tête). ③ ENTRÉE — le dépôt jetable, la racine source, simulee
      (booléen).
    ④ CONDITIONS D'ENTRÉE — programmes/ copié dans D. ⑤ SORTIE — aucune. [rend: 0]
    ⑥ TRAITEMENT — simulee : dans la copie de programmes/CONTROLER_LA_GRILLE.py, remplacer le SEUL texte
      LIGNE_DU_REFUS_DE_LA_GRILLE (le premier geste de `motifs_de_refus_du_verdict`) par SIMULATION_DE_LA_GRILLE : la
      fonction rend [] d'emblée ; et (10-12-2026) dans la copie de programmes/PORTES_DU_PREMIER_VERDICT.py, le SEUL texte
      LIGNE_DES_PORTES_DU_PREMIER_VERDICT par SIMULATION_DES_PORTES : les deux portes du premier verdict s'ouvrent. Sinon
      (grille réelle), PORTES_DU_PREMIER_VERDICT.py est recopié de la source avec le contrôleur. Sinon : recopier depuis la source CONTROLER_LA_GRILLE.py, la grille (CONTRATS.GRILLE_R505), les deux
      copies datées de la loi et du BACKLOG (CONTRATS.LOI_R505_V2_EN_ATTENTE_D_I1, BACKLOG_DE_LA_LOI_…) et chaque
      fichier de tests/ absent de D (la grille vérifie que ses épreuves existent).
    ⑦ UNITÉ — —. ⑧ POURQUOI — Même démarche que la frontière (`poser_la_frontiere`) et l'effondrement d'ONC (@PLAFOND) :
      le dépôt jetable porte SA valeur, posée AVANT toute déclaration. Depuis A-1257, l'empreinte du juge que prend
      chaque déclaration couvre la fermeture des imports du juge (`DECLARER_UNE_STRATEGIE.programmes_du_juge`,
      39 fichiers mesurés par le superviseur R-759 le 04-12-2026), CONTROLER_LA_GRILLE.py compris : la grille, simulée
      ou réelle, fait partie du code jugé, et le reste du juge est celui de la source.
    ⑨ CE QUI CLOCHE — ① Hors des passages sous grille réelle (E5G, E7G), tout verdict de ces épreuves est rendu SOUS GRILLE SIMULÉE : il
      dit ce que la porte rendrait le jour où la grille sera branchée, pas ce qu'elle rend aujourd'hui (E5G le dit).
      ② La simulation RÉÉCRIT un des 39 fichiers de l'empreinte du juge : elle change l'empreinte de toute déclaration
      prise après elle. Changer l'un des 39 fichiers APRÈS une déclaration (la grille, mais aussi les constantes du
      contrat, RG_E7G) rend donc la porte NON JUGEABLE
      (« empreinte_code_juge », REU9 §2, passage GitHub 47423978668) : un dépôt jetable ne connaît qu'UNE grille, posée
      avant sa première déclaration — d'où deux passages (⓪quinquies de l'en-tête). Avant A-1257 (empreinte de trois
      programmes), ce ② disait l'inverse, et E5G échangeait la grille entre déclaration et porte. ③ Les déclarations
      que `fabriquer` de l'épreuve J écrit (BONNE-A et les autres) sont prises sous la grille simulée ; au passage réel,
      elles restent fausses de ce point de vue, et aucune porte du passage réel ne les juge.
    ⑩ EFFET — Écrit la copie jetable, jamais le dépôt source. ⑪ TERMINAISON — Rend la main ; lève RuntimeError si la
      ligne à remplacer n'est pas unique. [sort: non]"""
    f_g = os.path.join(D, "programmes", "CONTROLER_LA_GRILLE.py")
    if simulee:
        texte = open(f_g, encoding="utf-8").read()
        if texte.count(LIGNE_DU_REFUS_DE_LA_GRILLE) != 1:
            raise RuntimeError("simulation de la grille : la ligne du refus est écrite %d fois"
                               % texte.count(LIGNE_DU_REFUS_DE_LA_GRILLE))
        open(f_g, "w", encoding="utf-8").write(texte.replace(LIGNE_DU_REFUS_DE_LA_GRILLE, SIMULATION_DE_LA_GRILLE))
        f_p = os.path.join(D, "programmes", "PORTES_DU_PREMIER_VERDICT.py")
        texte = open(f_p, encoding="utf-8").read()
        if texte.count(LIGNE_DES_PORTES_DU_PREMIER_VERDICT) != 1:
            raise RuntimeError("simulation des portes du premier verdict : la ligne est écrite %d fois"
                               % texte.count(LIGNE_DES_PORTES_DU_PREMIER_VERDICT))
        open(f_p, "w", encoding="utf-8").write(texte.replace(LIGNE_DES_PORTES_DU_PREMIER_VERDICT, SIMULATION_DES_PORTES))
        return
    sys.path.insert(0, os.path.join(source, "programmes"))
    import CONTRATS_DES_FICHIERS as CS
    # lot M1FUS12 : le prouveur et son reçu voyagent avec la grille (la porte lit le reçu, lié au prouveur placé à côté
    # du contrôleur)
    # 10-12-2026 : les portes du premier verdict reprennent aussi leur texte réel (la fabrication les a simulées)
    for rel_f in ("programmes/CONTROLER_LA_GRILLE.py", "programmes/PROUVER_LES_LIGNES_BRANCHEES.py",
                  "programmes/PORTES_DU_PREMIER_VERDICT.py", CS.GRILLE_R505,
                  CS.LOI_R505_V2_EN_ATTENTE_D_I1, CS.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1,
                  CS.RECU_DES_LIGNES_BRANCHEES):
        os.makedirs(os.path.dirname(os.path.join(D, rel_f)), exist_ok=True)
        shutil.copy(os.path.join(source, rel_f), os.path.join(D, rel_f))
    os.makedirs(os.path.join(D, "tests"), exist_ok=True)
    for nom in os.listdir(os.path.join(source, "tests")):
        if nom.endswith(".py") and not os.path.exists(os.path.join(D, "tests", nom)):
            shutil.copy(os.path.join(source, "tests", nom), os.path.join(D, "tests", nom))


# CHAQUE SABOTAGE ET L'ÉTAPE QU'IL DOIT FAIRE ROUGIR (R-731 : un sabotage par étape, qui mord)
SABOTAGES = {
    "S0_cours_d_avant_2024": "E0",     # une séance de 2023 dans les cours fabriqués : jamais 2000-2023
    "S1_mere_non_declaree": "E4",      # aucune déclaration de la mère : T1 n'a rien à fabriquer, J1PREP refuse
    "S2b_cours_coupes": "E2",          # la moulinette ne lit que 2024 : JOUER refuse de jouer (A-1076)
    "S2_tri_vide": "E3",               # le tri ne retient plus rien : la relecture du tri le voit
    "S3_t1_absent": "E5",              # T1 retiré : la version n'a aucune déclaration (le trou T1)
    "S6_j1prep_non_commite": "E5",     # J1PREP posé mais pas sur main : la déclaration n'est pas engagée (le trou T2)
    "S9_date_de_fabrication": "E5",    # la version datée à sa fabrication : ce n'est plus le texte daté de la mère
    "S7_juge_change": "E6",            # le code du juge change après la déclaration : NON JUGEABLE
    "S4_chaine_absente": "E5bis",      # la chaîne n'est pas sur main : « quand jouer » inconnu, INCONNU — vu dès le
                                       # premier appel de la porte, E5bis depuis le lot M1FUS3 (E6 avant)
    "S5_series_absentes": "E6",        # les séries ne sont pas sur main : k INCONNU
    "S8_regard_deja_fait": "E6",       # une version jugée deux fois : le regard unique la refuse (DONNÉES DE CHOIX)
    "S12_frontiere_lue_par_la_garde": "E5G",  # la porte relit la frontière par la garde des 20 ans : « coupe au None »
                                       # (lot M1FUS8 : E5G est désormais la PREMIÈRE porte de l'envoi « BONNE » qui doit
                                       # franchir toutes les gardes d'avant le regard ; mesuré : S12 y rougit, motif
                                       # « annees_d_examen » — avant ce lot, E6 ; essai-rg : E5G vit au passage réel,
                                       # où il reste la première porte — S12 y est joué, `passage_d_un_sabotage`)
    "S10_jq4_debranche": "E7",         # `cas_retenu == "2"` → "9" : la frontière n'est plus confrontée (JQ-4) ;
                                       # passage @FRONTIERE_DECALEE (essai-rg2, PASSAGE_D_UNE_ETAPE)
    "S11_motif_des_types_ignore": "E8",  # la porte note le motif des types puis continue : regard dépensé (E1)
    # LOT M1FUS3 (03-12-2026) — un sabotage par contrôle branché
    "S13_pbo_neutralisee": "E6",       # le mesureur de la PBO remis à None au contrat : « MESURE MANQUANTE surapprentissage »
    "S15_garde_5b_retiree": "E5bis",   # la porte ne confronte plus la déclaration d'une version à celle de sa mère
    # LOT M1FUS4 (03-12-2026) — le jugement d'un envoi
    "S16_sharpe_neutralise": "E6",     # le mesureur du Sharpe dégonflé remis à None : « MESURE MANQUANTE sharpe_degonfle »
    "S17_regard_d_envoi_ignore": "E6bis",  # le reçu d'envoi n'est plus compté pour ses versions : second regard admis
    "S18_envoi_partiel": "E5bis",      # (lot M1FUS6 : E5bis passe par la porte d'un envoi, c'est désormais le premier envoi
                                       # dont une version est refusée — avant, E5ter ; mesuré : S18 y rougit d'abord)
    "S19_garde_couvre_la_mere": "E6ter",  # la garde accepte aussi la mère (fiche_id) d'un reçu d'envoi
    # LOT M1FUS6 (03-12-2026) : les sabotages X1 à X8 du superviseur R-759 (recalés sur le code réparé quand leur texte
    # a changé : X4, X7), S14 reciblé sur la restriction de 5a, et un sabotage par réparation (S21 à S23)
    "X1_garde_envoi_vide": "N5",       # un reçu d'envoi sans version couvre sa mère
    "X2_annees_non_confrontees": "N2",  # l'envoi ne confronte plus années d'examen ni date de déclaration
    "X3_series_non_confrontees": "N2",  # l'envoi ne confronte plus les séries des versions entre elles
    "X4_tete_la_plus_favorable": "N3",  # le journal reprend en tête le verdict le PLUS favorable
    "X5_N_un": "E6",                    # le Sharpe dégonflé croit qu'une seule version a été envoyée
    "X6_5b_date_seule": "N6",           # la garde 5b ne confronte plus que la date
    "X7_k_exclut_tout": "A6",           # k n'écarte plus seulement le reçu en cours : il écarte tout jugement
    "X8_pbo_voit_les_30": "N1",         # la PBO lit les séries sans frontière
    "S14_k_recompte": "A6",             # la restriction de 5a levée : un jugement d'une fiche marquée ne compte plus
    "S21_unite_du_regard_retiree": "A1",  # le périmètre d'une fiche marquée redevient celui de la fiche seule
    "S22_fiche_marquee_jugee_seule": "E6bis",  # la porte d'une fiche accepte une fiche marquée
    "S23_series_non_fixees": "E5quater",  # les séries ne sont plus confrontées au commit J1PREP
    # LOT M1FUS7 (03-12-2026) : un sabotage par réparation (E-T8, E-T9, T5, T7 du superviseur R-759)
    # S24 RECIBLÉ le 10-12-2026 (A-1375) : la version démarquée est refusée HORS CHAÎNE avant la lecture de la marque
    # figée ; le sabotage admet une fiche hors chaîne (le maître) — sans le refus, T8a rougit (raison « J1PREP » à la
    # place). L'ancien geste (marque figée ignorée) ne pouvait plus mordre : le refus hors chaîne passe avant.
    "S24_marque_figee_ignoree": "T8a",
    "S25_toutes_les_versions_au_disque": "T8b",  # l'envoi ne confronte plus les versions marquées à J1PREP
    "S26_declarations_non_fixees": "T9",  # les déclarations ne sont plus confrontées au commit J1PREP
    "S27_unite_asymetrique": "T5",      # la mère ne voit plus ses versions
    "S28_b3_sans_histoire": "T7",       # la garde B3 ne vérifie plus elle-même l'histoire entière
    "S29_unite_lue_au_disque": "T8u",
    "S30_morceaux_hors_porte": "E5quater",  # A-1294 : le ④bis retiré, des morceaux amputés passent jusqu'au regard   # l'unité ne lit plus le registre figé : une version démarquée en sort
    # LOT M1FUS8 (03-12-2026) : R4-2 et R4-1 du RELU Cowork
    "S30_fin_d_examen_non_confrontee": "E7bis",  # la fin des années d'examen n'est plus comparée à la décision ;
                                       # passage @FIN_DECALEE (essai-rg2)
    # LOT M1FUS10 (03-12-2026) : B1 et NB1 du superviseur R-759
    "S32_refutation_illisible_au_fichier": "E6",  # la ligne refutation_borne_haute du fichier illisible : RÉFUTÉE perdue
    "S33_garde_fou_avant_les_refus": "E7G",  # le garde-fou placé AVANT les refus NON JUGEABLE (attaque Z1) ; passage
                                       # @FIN_DECALEE_GRILLE_REELLE (essai-rg2 ; avant : passage réel, essai-rg C1)
    # lot R3A (03-12-2026, A-1197, E2-5) : l'enchaîneur ne passe plus l'option qui fait lire le figé de la déclaration
    # de la mère — JOUER relit le figé du CONTRAT, absent du dépôt fabriqué : « E2 jouer » doit rougir
    "S34_fige_du_contrat": "E2",
    # lot R3A : la case `epoques` de la mère en texte libre (comme la déclaration réelle d'IND-001-RETEST du 02-12) :
    # la moulinette lancée par l'enchaîneur refuse en disant pourquoi — « E2 jouer » doit rougir
    "S35_case_epoques_libre": "E2",
    "S31_garde_fou_de_la_grille_neutralise": "E5G",  # la porte n'appelle plus le garde-fou A-1067 : BONNE passe le regard
                                       # (passage réel, essai-rg)
    # essai-rg2 (superviseur R-759 du 05-12-2026, §5 geste 10) : la garde du code jugé éprouvée elle-même — la fin du
    # dépôt réécrite APRÈS les déclarations, juste avant E6 (le défaut d'E7/E7G du passage 47443679640, à l'identique) ;
    # mord si le rouge vient de la garde ET nomme le contrat (MOTS_DU_ROUGE_D_UN_SABOTAGE)
    "S36_code_touche_apres_declaration": "GARDE_CODE",
    # (lot M1FUS12) commentaire ORPHELIN, collé ici depuis M1FUS4 (2731fb2e1, alors sur S19) ; son sabotage n'est pas
    # retrouvé ; gardé (R-751 ⑩) : « l'envoi juge les versions qui passent, sans la version refusée : regard dépensé »
}
# LES SABOTAGES DEVENUS INERTES (lot M1FUS4, 03-12-2026) — sortis de SABOTAGES, gardés ici (R-751 ⑩ : rien ne se
# supprime sans accord ; à trancher par le Chat) : « S14_k_recompte » (vise E6) ne mord plus. Raison mesurée : la porte
# d'un envoi n'inscrit le résultat qu'APRÈS avoir jugé toutes les versions ; aucune version de l'envoi n'est donc un
# « jugement antérieur » d'une autre, avec ou sans l'exclusion du même envoi (5a) — k = 2 pour les deux, rendu par
# le passage S14 « resté vert ». L'exclusion 5a reste dans le code (une fiche marquée jugée seule) ; aucun chemin de la
# répétition ne l'exerce plus.
SABOTAGES_INERTES = {}       # lot M1FUS6 : S14, reciblé sur la restriction de 5a, est revenu dans SABOTAGES
# LES SABOTAGES QUI SE JOUENT SUR UN AUTRE ENVOI QUE « BONNE » (lot M1FUS6) : leur étape n'existe que là
ENVOI_D_UN_SABOTAGE = {"S32_refutation_illisible_au_fichier": "REFUSEE", "X7_k_exclut_tout": "A6", "S14_k_recompte": "A6", "S24_marque_figee_ignoree": "A6",
                       "S25_toutes_les_versions_au_disque": "A6", "S26_declarations_non_fixees": "A6",
                       "S27_unite_asymetrique": "A6", "S29_unite_lue_au_disque": "A6"}
# CE QUE LE ROUGE D'UN SABOTAGE DOIT NOMMER, en plus de son étape (essai-rg2) : S36 ne mord que si la garde nomme le
# fichier qu'il a réécrit — sinon un autre écart du code passerait pour lui
MOTS_DU_ROUGE_D_UN_SABOTAGE = {"S36_code_touche_apres_declaration": "programmes/CONTRATS_DES_FICHIERS.py"}
# LES ÉTAPES QUI N'EXISTENT QUE DANS UN PASSAGE À ELLES (essai-rg ⓪quinquies, essai-rg2 ⓪sexies de l'en-tête), et le
# jeton de ce passage : un sabotage qui vise l'une d'elles se joue sur ce passage — par la PROPRIÉTÉ (l'étape visée,
# `passage_d_un_sabotage`), jamais par une liste de noms de sabotages. Remplace ETAPES_SOUS_GRILLE_REELLE (essai-rg).
PASSAGE_D_UNE_ETAPE = {"E5G": "@GRILLE_REELLE", "E7": "@FRONTIERE_DECALEE", "E7bis": "@FIN_DECALEE",
                       "E7G": "@FIN_DECALEE_GRILLE_REELLE"}
# chaque jeton de passage de l'envoi « BONNE » hors du passage simulé : (grille, décalage) — lu par `un_passage`
PASSAGES = {"@GRILLE_REELLE": ("reelle", None), "@FRONTIERE_DECALEE": ("simulee", "frontiere+1"),
            "@FIN_DECALEE": ("simulee", "fin-1"), "@FIN_DECALEE_GRILLE_REELLE": ("reelle", "fin-1")}
# le passage vert sous grille réelle sans décalage (E5G), nommé comme un envoi d'attaque (« @ ») pour `un_passage`
PASSAGE_REEL = "@GRILLE_REELLE"


def passage_d_un_sabotage(sabotage):
    """Rend le jeton du passage où se joue `sabotage` : celui de son étape, ou celui de son envoi.
    ① RÔLE — Router chaque sabotage vers le seul passage où son étape existe (C1 du superviseur R-759 du 04-12-2026 ;
      §5 geste 8 de celui du 05-12-2026 : S10 → @FRONTIERE_DECALEE, S30 → @FIN_DECALEE, S33 →
      @FIN_DECALEE_GRILLE_REELLE ; S12 et S31 → @GRILLE_REELLE). ② CONTEXTE D'APPEL — `un_passage` (quel passage
      jouer) et `main` (quel passage vert doit être vert pour que le sabotage soit éprouvé, règle NON ÉPROUVÉ).
    ③ ENTRÉE — un nom de SABOTAGES. ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le jeton — PASSAGE_D_UNE_ETAPE[étape visée] s'il existe, sinon « @<envoi> » pour un
      sabotage d'ENVOI_D_UN_SABOTAGE, sinon "" (le passage simulé de l'envoi « BONNE »). [rend: 1]
    ⑥ TRAITEMENT — lire les deux tables ; un sabotage dont l'étape a un passage à elle ET qui vise un autre envoi que
      « BONNE » lève ValueError (ces passages ne jouent que « BONNE »). ⑦ UNITÉ — —.
    ⑧ POURQUOI — Un sabotage joué sur un passage où son étape n'est jamais atteinte reste vert sans rien prouver ; la
      propriété (l'étape visée) suit un sabotage nouveau sans qu'on pense à l'inscrire. ⑨ CE QUI CLOCHE — Une étape
      nouvelle d'un passage à elle doit entrer dans PASSAGE_D_UNE_ETAPE : sinon son sabotage part au passage simulé,
      reste vert, et `main` le dit « NE MORD PAS » (sens prudent). ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError. [sort: non]"""
    envoi = ENVOI_D_UN_SABOTAGE.get(sabotage, "BONNE")
    jeton = PASSAGE_D_UNE_ETAPE.get(SABOTAGES.get(sabotage))
    if jeton and envoi != "BONNE":
        raise ValueError("sabotage %s : étape %s du passage %s, envoi %s" % (sabotage, SABOTAGES[sabotage], jeton, envoi))
    return jeton or ("" if envoi == "BONNE" else "@" + envoi)
# LES SABOTAGES DU CODE DE LA PORTE (posés dans la copie jetable AVANT la déclaration : l'empreinte du juge les couvre)
SABOTAGES_DU_CODE = {   # nom : (fichier sous programmes/, texte exact, remplacement)
    "S10_jq4_debranche": ("JUGER_UNE_FICHE.py", '    if cas_retenu == "2":\n        _trente',
                          '    if cas_retenu == "9":\n        _trente'),
    "S11_motif_des_types_ignore": ("JUGER_UNE_FICHE.py",
                                   '            raisons["epoques"] = motif_tm\n            return rendre(cas=None, k="INCONNU", '
                                   'declaration_manquants=["epoques"])\n',
                                   '            raisons["epoques"] = motif_tm\n'),
    "S12_frontiere_lue_par_la_garde": ("JUGER_UNE_FICHE.py", "_trente = JS.frontiere_au_calendrier(fiche, racine)",
                                       "_trente = JS.trente_pour_cent_de_la_fiche(fiche, racine)"),
    "S13_pbo_neutralisee": ("CONTRATS_DES_FICHIERS.py", '"surapprentissage": "JUGER_UNE_FICHE._surapprentissage",',
                            '"surapprentissage": None,'),
    # S14 RECIBLÉ (lot M1FUS6, N7 du superviseur) : la restriction de 5a levée — tout jugement d'une fiche MARQUÉE est
    # écarté de k, comme avant la restriction (et au-delà : toute marque) ; mord à l'envoi « A6 » (autres 0 au lieu de 1)
    "S14_k_recompte": ("COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                       '            if meme_envoi is not None and e.get("preenregistrement") == meme_envoi:',
                       '            if meme_envoi is not None and (e.get("preenregistrement") == meme_envoi or __import__('
                       '"VERIFIER_LA_CHAINE").marque_de(CT.lire_les_fiches(racine).get(fiche) or {}) is not None):'),
    "X1_garde_envoi_vide": ("JUGE_DES_STRATEGIES.py", 'couvertes = [e["fiche_id"]] if _envoi is None else _envoi',
                            'couvertes = [e["fiche_id"]] if not _envoi else _envoi'),
    "X2_annees_non_confrontees": ("JUGER_UNE_FICHE.py", '    for cle in ("annees_d_examen", "date_declaration"):',
                                  '    for cle in ():'),
    "X3_series_non_confrontees": ("JUGER_UNE_FICHE.py", '    if len(empreintes) != 1:', '    if False:'),
    "X4_tete_la_plus_favorable": ("JUGER_UNE_FICHE.py", '    return sorted(juges, key=lambda v: (-rang(v), v))[0]',
                                  '    return sorted(juges, key=lambda v: (rang(v), v))[0]'),
    # ancre recalée (réunion 6, 04-12-2026) : depuis R3B (d769f6afe, A-1239) N est le nombre de versions JOUÉES de
    # l'envoi, `len(jouees)` ; « 0 occurrences » sur GitHub, passage 47264611005. Même sabotage : N vaut un.
    "X5_N_un": ("JUGER_UNE_FICHE.py", 'versions_envoyees=len(jouees),', 'versions_envoyees=1,'),
    "X6_5b_date_seule": ("JUGER_UNE_FICHE.py", 'ecarts = [c for c in C.DECLARATION_DATEE if c != "fiche_id" and',
                         'ecarts = [c for c in C.DECLARATION_DATEE if c == "date_declaration" and'),
    "X7_k_exclut_tout": ("COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py",
                         '            if meme_envoi is not None and e.get("preenregistrement") == meme_envoi:',
                         '            if True:'),
    # ancre recalée (A-1294, 05-12-2026) : la PBO lit les séries en morceaux par `lire_les_series_d_un_envoi`
    "X8_pbo_voit_les_30": ("JUGER_UNE_FICHE.py",
                           'par_version, r = KR.lire_les_series_d_un_envoi(racine, chemin, frontiere=trente[0])',
                           'par_version, r = KR.lire_les_series_d_un_envoi(racine, chemin, frontiere=None)'),
    # A-1294 (05-12-2026) : la porte ne confronte plus le relevé des morceaux à la chaîne de la marque (④bis)
    "S30_morceaux_hors_porte": ("JUGER_UNE_FICHE.py",
                                "    r_m = _morceaux_de_l_envoi(racine, marque, series[versions[0]][0])\n    if r_m:\n",
                                "    r_m = _morceaux_de_l_envoi(racine, marque, series[versions[0]][0])\n    if False:\n"),
    "S21_unite_du_regard_retiree": ("TENIR_LE_REGISTRE_DES_ESSAIS.py",
                                    "    unite, raison = _unite_du_regard(racine, fiche_id)\n",
                                    "    unite, raison = [fiche_id], \"\"\n"),
    "S22_fiche_marquee_jugee_seule": ("JUGER_UNE_FICHE.py", "    if r_envoi:\n        raisons[\"envoi\"] = r_envoi",
                                      "    if False:\n        raisons[\"envoi\"] = r_envoi"),
    "S23_series_non_fixees": ("JUGER_UNE_FICHE.py", "        if r_s:\n            return r_s, {}",
                              "        if False:\n            return r_s, {}"),
    "S15_garde_5b_retiree": ("JUGER_UNE_FICHE.py", "    if ecarts_v:\n        raisons[", "    if False:\n        raisons["),
    # LOT M1FUS7 — E-T8, E-T9, T5, T7
    "S24_marque_figee_ignoree": ("JUGER_UNE_FICHE.py",
                                 "            return None, REFUS_HORS_CHAINE\n",
                                 "            return os.path.relpath(JS.fichiers_de_cours(racine)[0], racine), \"\"\n"),
    "S25_toutes_les_versions_au_disque": ("JUGER_UNE_FICHE.py", "    if sorted(marquees_figees) != sorted(versions):",
                                          "    if False:"),
    "S26_declarations_non_fixees": ("JUGER_UNE_FICHE.py", "        if r_d:\n            return r_d, {}",
                                    "        if False:\n            return r_d, {}"),
    "S27_unite_asymetrique": ("TENIR_LE_REGISTRE_DES_ESSAIS.py",
                              "            if m is not None and C.cle_d_identite(m[0]) == C.cle_d_identite(fiche_id):",
                              "            if False:"),
    "S28_b3_sans_histoire": ("JUGER_UNE_FICHE.py", '    sommet, r_h = TR.histoire_lisible(racine, "HEAD")\n',
                             '    sommet, r_h = "sabote", ""\n'),
    "S29_unite_lue_au_disque": ("TENIR_LE_REGISTRE_DES_ESSAIS.py", "    for source in (fiches, figees):",
                                "    for source in (fiches,):"),
    # LOT M1FUS8 — R4-2 (fin des années d'examen) et R4-1 (garde-fou de la grille)
    "S30_fin_d_examen_non_confrontee": ("MODULE_JUGEMENT.py", "    if fin_d_examen != fin_decidee:\n",
                                        "    if False:\n"),
    "S33_garde_fou_avant_les_refus": ("JUGER_UNE_FICHE.py", "    # ⑤bis LA FRONTIÈRE DÉCIDÉE (JQ-4",
                                      "    motifs_z = _refus_de_la_grille(racine)\n    if motifs_z:\n"
                                      "        raisons[\"grille\"] = \" ; \".join(motifs_z)\n"
                                      "        etat[\"grille\"] = list(motifs_z)\n"
                                      "        return rendre(cas=None, k=\"INCONNU\", declaration_manquants=None)\n"
                                      "    # ⑤bis LA FRONTIÈRE DÉCIDÉE (JQ-4"),
    "S31_garde_fou_de_la_grille_neutralise": ("JUGER_UNE_FICHE.py", "    motifs_g = _refus_de_la_grille(racine)\n",
                                              "    motifs_g = []\n"),
    # ancre recalée (04-12-2026 au soir) : le délai de JOUER est désormais la constante DELAI_DE_JOUER de l'enchaîneur
    "S34_fige_du_contrat": ("ENCHAINER_LA_MOULINETTE.py", "C.OPTION_TYPES_DE_LA_DECLARATION, delai=DELAI_DE_JOUER)",
                            "delai=DELAI_DE_JOUER)"),
    "S16_sharpe_neutralise": ("CONTRATS_DES_FICHIERS.py", '"sharpe_degonfle": "JUGER_UNE_FICHE._sharpe_degonfle",',
                              '"sharpe_degonfle": None,'),
    "S17_regard_d_envoi_ignore": ("TENIR_LE_REGISTRE_DES_ESSAIS.py",
                                  "                and not set(versions_d_un_recu_d_envoi(e) or ()) & set(perimetre):",
                                  "                and True:"),
    "S19_garde_couvre_la_mere": ("JUGE_DES_STRATEGIES.py",
                                 'couvertes = [e["fiche_id"]] if _envoi is None else _envoi',
                                 'couvertes = [e["fiche_id"]] + list(_envoi or [])'),
    # DEUX remplacements : la version refusée est retirée de l'envoi ET la règle « toutes les versions de la marque »
    # est coupée — chacune seule suffit à refuser l'envoi partiel (deux défenses : mesuré au lot M1FUS4)
    "S18_envoi_partiel": [("JUGER_UNE_FICHE.py", "    if anticipees:\n        premiere",
                           "    canons = [v for v in canons if v not in anticipees]\n"
                           "    versions = [v for v in versions if v in canons]\n    if False:\n        premiere"),
                          ("JUGER_UNE_FICHE.py", "    if sorted(marquees) != sorted(versions):",
                           "    if False:")],
}
# L'ENVOI « PLAFOND » (A-1173, lot M1FUS4 ; REPRIS au lot ONC-REPLI, 09-12-2026) : avec deux versions, ONC ne peut pas
# atteindre le plafond ; son ÉCHEC est donc SIMULÉ dans la copie jetable — l'appel d'ONC du regroupement lève. Avant le
# lot ONC-REPLI, la porte rendait le contrôle 1 INCONNU (contrôle des deux plafonds, « plafond d'ONC insuffisant ») ;
# depuis, la règle du repli s'applique (décision prise sous la délégation de Jean-Luc du 06-12-2026, avis d'expert du
# 09-12-2026) : chaque version seule (Bonferroni), JAMAIS d'erreur, et la méthode « REPLI_BONFERRONI » avec sa raison
# au détail du contrôle 1. Ce qui est éprouvé : la RÉACTION de la porte, pas la détection d'ONC (ses propres épreuves).
SABOTAGES_DU_CODE["@PLAFOND"] = [
    ("COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py", "            trouves = _onc(R, plafond, rng)\n",
     "            raise FloatingPointError(\"échec d'ONC simulé (répétition générale, envoi PLAFOND)\")\n")]
# LES VERDICTS FIXÉS D'AVANCE, UN PAR ENVOI (pour chacune de ses versions) — établis À LA MAIN le 03-12-2026 vers 09h40,
# AVANT le premier lancement du lot M1FUS3, depuis les cours fabriqués (épreuve J, `cours_fabriques`) :
# « BONNE » — un événement toutes les cinq séances, 17 sur 20 réussis (−3,5 % puis +3 × 2 %), partout : la version gagne
#   dans chaque type de marché où elle achète (types PASSE), bat le jour au hasard (PASSE). PBO : les deux versions ne
#   diffèrent que par l'objectif ; à chaque réussite, +5 % rapporte plus que +4 %, à chaque échec le même stop (−2,5 %)
#   coûte autant : la meilleure sur une moitié des blocs est la meilleure sur l'autre → PBO ≈ 0, sous 0,30 (PASSE). Dans
#   l'ordre de CONTRATS.CONTROLES_DU_VERDICT, le premier contrôle qui n'est pas PASSE en cas 2 est `sharpe_degonfle`
#   (sans auteur) → NON TRANCHÉE, « MESURE MANQUANTE sharpe_degonfle » ; c'est le SEUL contrôle qui décide et manque
#   (Kelly : 17 gains de 4 à 5 % pour 3 pertes de 2,5 %, très au-dessus de 0,05).
# « REFUSEE » — les mêmes cours jusqu'à la frontière, puis chaque événement des 30 % échoue : chaque opération des 30 %
#   perd (stop −2,5 % le surlendemain, plus les frais) ; la borne haute du gain est sous zéro → RÉFUTÉE (la seule voie
#   RÉFUTÉE de la grille, premier bloquant `gain_bat_zero`, motif vide). La déclaration, les années et le regard PASSENT.
# LOT M1FUS4 (03-12-2026, fixé À LA MAIN AVANT le premier lancement, entre 09h46 et 10h07 — heure lue par outil) — LE SHARPE DÉGONFLÉ EST BRANCHÉ :
# « BONNE » doit être VALIDÉE. Calcul : sur les 30 % (frontière 2025-05-28 → 2025-12-31, 153 séances), un événement
#   toutes les cinq séances (≈ 30), 17 sur 20 réussis. Réussite : achat à l'ouverture après −3,5 %, puis +2 % par
#   séance : +4 % atteint en 2 séances (1,02² = 1,0404), +5 % en 3 (1,02³ = 1,0612) ; échec : −1,5 % par séance, stop
#   −2,5 % touché à la 2e (0,985² = 0,970). Rendement d'une séance tenue (÷ capital engagé) ≈ +2 % (réussite) ou −1,5 %
#   (échec) ; ≈ 2,5 séances tenues sur 5. Moyenne par séance ≈ (0,85 × 4 % − 0,15 × 2,8 %) ÷ 5 ≈ 0,6 % ; écart-type
#   ≈ √(0,5 × 0,02²) ≈ 1,4 % ; Sharpe par séance ≈ 0,4 ; z ≈ 0,4 × √152 ≈ 5. Deux versions presque identiques : ONC
#   rend deux groupes d'une version (N = 2 ; ⑨ ① de `grouper_les_versions_semblables`) ; leurs Sharpe diffèrent de
#   quelques centièmes → V ≈ (0,05)² ÷ 2 ≈ 0,0013, barre dégonflée ≈ √V × 0,5772 × Φ⁻¹(1 − 1/(2e)) ≈ 0,036 × 0,58 × 0,90
#   ≈ 0,02 ≪ 0,4 : probabilité ≈ 1, 1 − p ≈ 0 < 0,05 → PASSE. Les autres contrôles qui décident étaient déjà PASSE
#   (M1FUS3 : « Validée à une mesure près », la mesure manquante étant celle-ci) → VALIDÉE, motif vide, aucun bloquant.
# « REFUSEE » : la grille rend RÉFUTÉE par la voie gain_bat_zero AVANT l'ordre des contrôles : verdict inchangé.
#   CORRIGÉ APRÈS LE PREMIER LANCEMENT DE CET ENVOI (03-12-2026, avant 10h07), ET DIT : j'avais fixé « Sharpe dégonflé BLOQUE »
#   (Sharpe < 0). Obtenu : INCONNU, « variance des Sharpe des essais = 0.0 ». Juste, et je ne l'avais pas vu : sur les
#   30 % de cet envoi, CHAQUE opération touche le stop (−2,5 %) avant tout objectif ; les deux versions ne diffèrent
#   que par l'objectif (+4 %, +5 %), jamais atteint : leurs courbes sont identiques, V = 0, et le calcul existant
#   (MODULE_SHARPE_DEGONFLE, R-708, non réécrit) refuse. Le verdict fixé (RÉFUTÉE) ne dépend pas de ce contrôle.
#   REFIXÉ À A-1385 (10-12-2026, à la main AVANT le premier lancement, 20h52 Paris lue par outil) : V = 1/(T − 1) ne
#   dépend plus des courbes ; le contrôle 1 est mesuré et BLOQUE (« bloque » ci-dessous). Pour « BONNE », la barre
#   devient √(1/(T − 1)) × E[max de N] : T ≈ 152, N = 4 groupes d'une version → ≈ 0,081 × 1,05 ≈ 0,085 ≪ Sharpe ≈ 0,4 :
#   toujours PASSE (calcul à la main, à confirmer par le lancement).
# « PLAFOND » (A-1173) : l'envoi « BONNE », l'effondrement d'ONC simulé (SABOTAGES_DU_CODE["@PLAFOND"]) : les groupes ne
#   se forment pas → contrôle 1 INCONNU → NON TRANCHÉE, « MESURE MANQUANTE sharpe_degonfle », et c'est le SEUL manque.
#   REFIXÉ AU LOT ONC-REPLI (09-12-2026, À LA MAIN AVANT le premier lancement) : ONC lève → repli, chaque version seule.
#   CORRIGÉ APRÈS LE PREMIER LANCEMENT (09-12-2026), ET DIT : j'avais écrit « deux versions, les mêmes groupes ». Obtenu :
#   l'envoi porte QUATRE versions jouées ; ONC en fait 2 groupes (« BONNE », mesuré), le repli 4. Le contrôle 1 reste
#   PASSE (probabilité 0,99999999 pour deux versions, mesurée), le verdict VALIDÉE ; la méthode « REPLI_BONFERRONI »
#   porte une raison qui nomme l'exception (FloatingPointError) ; « BONNE » porte « ONC » et une raison vide.
#   REFIXÉ AU LOT ONC-ECLATE (09-12-2026, À LA MAIN AVANT le premier lancement, entre 20h20 et 20h44 — bornes lues par outil) : « BONNE » porte « ONC_ECLATE »
#   et une raison qui contient « ONC rend 2 groupes » (les groupes d'ONC éclatés par les liens de Spearman ; N ≥ 2, le
#   contrôle 1 reste PASSE : avec 4 groupes d'une version, la barre dégonflée reste très sous le Sharpe ≈ 0,4).
# LOT M1FUS8 (03-12-2026, fixé À LA MAIN AVANT le premier lancement de ce lot, vers 11h50, heure de Paris lue par outil)
# — LE GARDE-FOU DE LA GRILLE EST BRANCHÉ (A-1067, R4-1) : « BONNE » NE PEUT PLUS ÊTRE VALIDÉE tant qu'il reste des
# lignes de l'état (b) de l'inventaire (/home/claude/PLAN_R505/preuves/M1FUS8_INVENTAIRE_GRILLE.md) : verdict NON
# TRANCHÉE, motif « MESURE MANQUANTE grille » (mot PROVISOIRE, CONTRATS.MOTIF_DU_REFUS_DE_LA_GRILLE), premier bloquant
# « grille », AUCUN regard, et EXACTEMENT ces 57 lignes, dans l'ordre de la grille, sans autre motif (aucune faute de
# grille). Ce qui suit (VERDICTS_ATTENDUS) est rendu SOUS GRILLE SIMULÉE BRANCHÉE (`poser_la_grille`) : « BONNE »
# Validée y dit ce que la porte rendra quand ces 57 lignes seront branchées.
# LOT G (03-12-2026, branche essai-lot-G) : 9 de ces lignes passent BRANCHÉ, preuve par cas et sabotages dans
# tests/EPREUVES_DU_LOT_G_Jeu_03-12-2026.py (E1-ACTIONS-PRESENTES, E1-REGISTRE-ESSAIS, E2-AUCUNE-EPOQUE-PERDANTE,
# E3-VERSIONS-SUR-70, E3-MEMES-CALCULS, E3-S5, E3-S6, E3-PURGE-SANS-DELAI, E5-BAREME) : il en reste 48, ci-dessous.
GRILLE_ATTENDUE = {
    "verdict": 2, "motif": "MESURE MANQUANTE grille", "bloquant": "grille",
    # A-1230 (03-12-2026) : « lignes » et « non_prouvees » ne sont plus FIGÉES ici ; E5G les calcule
    # (`lignes_que_la_porte_doit_refuser`). Les listes retirées vivent dans l'historique git de ce fichier.
    # LOT M1FUS10 (03-12-2026, 13h00 puis 13h25, heure de Paris lue par outil) : le contrôle exige que l'épreuve d'une
    # ligne BRANCHÉE APPELLE une de ses fonctions (B3). Premier lancement : une faute, AFF-EPOQUES-GAGNANTES (son épreuve
    # L5 n'atteint pas controle_des_epoques, que la grille n'appelle plus) ; la case `fonction` de la ligne reçoit la
    # vraie fonction (controle_des_types_de_marche) : AUCUNE faute attendue. La clé reste pour la prochaine faute admise.
    "fautes": (),
}
VERDICTS_ATTENDUS = {
    "BONNE": {"verdict": 0, "motif": "", "bloquant": "",
              "passe": ("declaration", "annees_d_examen", "regard_unique", "bat_le_hasard", "epoques",
                        "surapprentissage", "sharpe_degonfle", "kelly"),
              # lot ONC-ECLATE (09-12-2026, fixé À LA MAIN AVANT le premier lancement, entre 20h20 et 20h44 Paris) : sans plafond, le
              # juge éclate les groupes d'ONC ; ONC en fait 2 (mesuré au lot ONC-REPLI), la raison le dit ; ancien
              # attendu : ("ONC", "")
              "methode": ("ONC_ECLATE", "ONC rend 2 groupes")},
    "REFUSEE": {"verdict": 1, "motif": "", "bloquant": "gain_bat_zero",
                "passe": ("declaration", "annees_d_examen", "regard_unique"),
                # A-1385 (10-12-2026, fixé À LA MAIN AVANT le premier lancement, à 20h52 Paris lue par outil) :
                # V = 1/(T − 1) ne dépend plus des courbes des versions ; « variance des Sharpe des essais = 0.0 » (deux courbes
                # identiques) ne peut plus survenir : le contrôle 1 est MESURÉ et BLOQUE (Sharpe < 0, chaque opération
                # touche le stop). Ancien attendu : "raison_contient": ("sharpe_degonfle", "variance des Sharpe des
                # essais = 0.0"). Le verdict (RÉFUTÉE, voie gain_bat_zero) ne change pas.
                "bloque": ("sharpe_degonfle",)},
    # lot ONC-REPLI (09-12-2026) : l'échec d'ONC ne rend plus le contrôle 1 INCONNU (ancien attendu : verdict 2,
    # « MESURE MANQUANTE sharpe_degonfle », raison « plafond ») ; il passe au repli Bonferroni, DIT au détail
    "PLAFOND": {"verdict": 0, "motif": "", "bloquant": "",
                "passe": ("declaration", "annees_d_examen", "regard_unique", "bat_le_hasard", "epoques",
                          "surapprentissage", "sharpe_degonfle", "kelly"),
                "methode": ("REPLI_BONFERRONI", "FloatingPointError")},
}


def cours_du_temoin_refuse(dates, origine):
    """Rend les cours de l'envoi « REFUSEE » : ceux de l'épreuve J, sauf que chaque événement des 30 % échoue.

    ① RÔLE — Fabriquer une stratégie qui gagne sur les 70 % (le tri l'envoie) et perd sur les 30 %.
    ② CONTEXTE D'APPEL — `chemin`, envoi « REFUSEE », à la place de `cours_fabriques` dans `fabriquer` (épreuve J).
    ③ ENTRÉE — `dates` : les séances · `origine` : `cours_fabriques` de l'épreuve J.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs, comme `cours_fabriques` : les lignes, les événements (rang, valeur, réussi).
      [rend: 2]
    ⑥ TRAITEMENT — La boucle de `cours_fabriques`, mot pour mot, la réussite d'un événement forcée à faux à partir du
      rang de la frontière (int(0,70 × séances)) ; puis CONFRONTATION : chaque ligne d'avant la frontière doit être
      égale, octet pour octet, à celle de `origine` — sinon RuntimeError (la copie a divergé, R-708).
    ⑦ UNITÉ — euros, séances.
    ⑧ POURQUOI — Les tirages du bruit ne dépendent pas de la réussite des événements : avant la frontière, les cours
      sont ceux de l'épreuve J, à l'octet (vérifié, ⑥).
    ⑨ CE QUI CLOCHE — La boucle est recopiée de l'épreuve J (la fonction ne prend pas la réussite en paramètre) ; la
      confrontation ⑥ attrape une divergence d'avant la frontière, pas d'après.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève RuntimeError.
      [sort: non]
    """
    import random
    lignes_o, _ev_o = origine(dates)
    rang = int(0.70 * len(dates))
    alea = random.Random(20261111)
    evenements = {}
    for e, t in enumerate(range(10, len(dates) - 6, 5)):
        evenements[(t, e % 3)] = (e * 7) % 20 >= 3 and t < rang
    lignes = []
    for v, (nom, _m) in enumerate(origine.__globals__["VALEURS"]):
        c, suite = 100.0, {}
        for t, d in enumerate(dates):
            ouverture = c * (1 + alea.uniform(-0.001, 0.001))
            if (t, v) in evenements:
                r = -0.035
                for u in (1, 2, 3):
                    suite[t + u] = evenements[(t, v)]
            elif t in suite:
                r = 0.02 if suite[t] else -0.015
                ouverture = c * (1.002 if suite[t] else 0.998)
            else:
                r = alea.uniform(-0.01, 0.01) - 0.0007
            cloture = c * (1 + r)
            haut, bas = max(ouverture, cloture) * 1.004, min(ouverture, cloture) * 0.996
            lignes.append([nom, d, "%.4f" % ouverture, "%.4f" % haut, "%.4f" % bas, "%.4f" % cloture, "100000", "google"])
            c = cloture
    avant_o = [l for l in lignes_o if l[1] < dates[rang]]
    avant = [l for l in lignes if l[1] < dates[rang]]
    if avant != avant_o or len(lignes) != len(lignes_o):
        raise RuntimeError("cours du témoin refusé : avant la frontière, ils ne sont plus ceux de l'épreuve J")
    return lignes, sorted(evenements.items())
FIGE = "donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION.csv"
def un_passage(source, sabotage, jusqu_a_e6=False):
    """Joue le chemin dans un dossier neuf et affiche son relevé en JSON (dernière ligne).
    ① RÔLE — un passage isolé. ② CONTEXTE D'APPEL — `main`, en processus neuf (« --un <sabotage> »). ③ ENTRÉE — la
    racine, le sabotage ou le jeton : "" pour le chemin vert de l'envoi « BONNE » au passage simulé ; un jeton de
    PASSAGES (« @GRILLE_REELLE », « @FRONTIERE_DECALEE », « @FIN_DECALEE », « @FIN_DECALEE_GRILLE_REELLE ») pour un
    passage de l'envoi « BONNE » avec sa grille et son décalage ; « @<envoi> » (« @REFUSEE », « @PLAFOND », « @A6 »)
    pour un autre envoi ; un nom de SABOTAGES se joue sur le passage dont `passage_d_un_sabotage` rend le jeton.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune valeur ; un JSON {rouge : « E<n> : … » ou None, etapes, verdicts,
    impossible}. [rend: 0] ⑥ TRAITEMENT — ① le jeton (celui du sabotage, ou le sabotage lui-même s'il est un jeton) ;
    ② PASSAGES est lu AVANT la règle « @<envoi> » (un jeton de PASSAGES commence aussi par « @ ») ; ③ dossier
    temporaire, `chemin`, Rouge rangé, toute autre exception = contrôle impossible ; dossier effacé. ⑦ UNITÉ — —.
    ⑧ POURQUOI — les modules du dépôt fabriqué sont chargés dans le processus : un passage par processus. ⑨ CE QUI
    CLOCHE — —. ⑩ EFFET — écrit puis efface. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    base = tempfile.mkdtemp(prefix="repetition_generale_")
    rendu = {"rouge": None, "etapes": [], "impossible": None}
    try:
        jeton = passage_d_un_sabotage(sabotage) if sabotage in SABOTAGES else sabotage
        nom_s = sabotage if sabotage in SABOTAGES else ""
        if jeton in PASSAGES:
            grille_s, decalage_s = PASSAGES[jeton]
            r = chemin(source, base, nom_s, envoi="BONNE", grille=grille_s, jusqu_a_e6=jusqu_a_e6, decalage=decalage_s)
        elif jeton.startswith("@"):
            r = chemin(source, base, nom_s, envoi=jeton[1:], jusqu_a_e6=jusqu_a_e6)
        elif jeton == "":
            r = chemin(source, base, nom_s, envoi="BONNE", jusqu_a_e6=jusqu_a_e6)
        else:
            raise ValueError("passage inconnu : %r (ni sabotage, ni jeton)" % sabotage)
        rendu.update(etapes=r["etapes"], verdicts=r.get("verdicts"))
    except Rouge as e:
        rendu["rouge"] = str(e)
    except Exception as e:  # noqa: BLE001 — R-734 : un contrôle qui n'a pas tourné n'est ni vert ni rouge
        import traceback
        rendu["impossible"] = "%s: %s · %s" % (type(e).__name__, e, traceback.format_exc()[-600:])
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print(json.dumps(rendu, ensure_ascii=False, default=str))


# ÉPREUVE EQ-RG (A-1294 ; superviseur R-759 du 05-12-2026, §2 point 4) : le verdict d'E6 sur le code de la BASE (avant
# la réparation des séries en morceaux) et sur le code éprouvé doit être LE MÊME, sauf une liste FERMÉE de champs
BASE_DE_LA_COMPARAISON = "8f7aeda0151618c2d7d5d32ca1aae47dc1b23819"   # pointe d'origin/essai-seconde
CHAMPS_HORS_DE_LA_COMPARAISON = ("regard", "envoi.regard",   # le nom du reçu porte son horodatage
                                 # lot ONC-REPLI (09-12-2026) : champs NEUFS du rendu réduit, absents du code de base
                                 # par construction (la base ne dit pas la méthode) ; éprouvés par VERDICTS_ATTENDUS
                                 "methode_du_nombre_d_essais", "raison_de_la_methode")
import re as _re_eq  # noqa: E402
_HORODATAGE = _re_eq.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}[:h]\d{2}(:\d{2})?([.]\d+)?([+-]\d{2}:?\d{2}|Z)?|\d{2}h\d{2}")


def _sans_ce_qui_change(x, chemin=""):
    """Rend une valeur sans les champs de la liste fermée, ses horodatages remplacés par « <h> ».
    ① RÔLE — la part comparable d'un verdict. ② `comparer_a_la_base`. ③ une valeur, son chemin de clés. ④ —.
    ⑤ UNE valeur. [rend: 1] ⑥ dictionnaires sans les clés de CHAMPS_HORS_DE_LA_COMPARAISON, textes sans horodatage.
    ⑦ —. ⑧ superviseur : « l'empreinte des séries épinglée au reçu […] et les horodatages » ; l'empreinte n'est pas dans
    le rendu réduit (seul le nom du reçu l'est). ⑨ un horodatage écrit autrement que le motif passerait pour un écart :
    côté strict. ⑩ —. ⑪ Rend la main. [sort: non]"""
    if isinstance(x, dict):
        return {k: _sans_ce_qui_change(v, chemin + k + ".") for k, v in x.items()
                if (chemin + k) not in CHAMPS_HORS_DE_LA_COMPARAISON}
    if isinstance(x, list):
        return [_sans_ce_qui_change(v, chemin) for v in x]
    if isinstance(x, str):
        return _HORODATAGE.sub("<h>", x)
    return x


def comparer_a_la_base(source, commit):
    """Joue le chemin jusqu'à E6 sur le code de la base puis sur le code éprouvé ; rend 0 (égaux), 1 (écart), 2.

    ① RÔLE — L'épreuve EQ-RG du superviseur : la réparation A-1294 ne change aucun verdict sur le chemin entier.
    ② CONTEXTE D'APPEL — `main`, option « --comparer-a-la-base[=<commit>] » ; destinée à GitHub (durée de deux chemins).
    ③ ENTRÉE — `source` : la racine éprouvée, un dépôt git qui contient `commit` · `commit` : la base.
    ④ CONDITIONS D'ENTRÉE — git ; l'histoire contient `commit` (sinon code 2, R-734).
    ⑤ SORTIE — UNE valeur : le code. [rend: 1]
    ⑥ TRAITEMENT — ① l'arbre ENTIER de la base (`git archive`) dans un dossier temporaire, ce fichier-ci posé à la
      place de la RG de la base (le chemin jusqu'à E6 n'y a pas changé ; l'épreuve J et les outils restent ceux de la
      base, qui posent les séries à l'ancienne) · ② « --un - <racine> --jusqu-a-e6 » sur la base, puis sur la source ·
      ③ chaque côté vert jusqu'à E6, sinon 2 (base) ou 1 (source) · ④ pour chaque version : le rendu réduit (verdict,
      motif, premier contrôle bloquant, états des contrôles dont le contrôle 2, rôles, PBO, Sharpe dégonflé, groupes,
      k, autres stratégies, raisons, envoi) égal, hors CHAMPS_HORS_DE_LA_COMPARAISON et horodatages.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 05-12-2026, §2 point 4 : « Égalité exigée, sauf une liste FERMÉE de champs ».
    ⑨ CE QUI CLOCHE — ① La copie des épreuves longues de GitHub n'a pas de .git (tests/outils/jouer_une_epreuve_longue.py,
      ⑨) : il faut une copie avec l'histoire, sinon code 2. ② La RG n'a qu'une tranche : l'ordre des morceaux n'y est
      pas éprouvé (l'épreuve EQ le couvre). ③ THÉORIQUE tant qu'elle n'a pas tourné.
    ⑩ EFFET — Deux dossiers temporaires (l'arbre de base, environ 700 Mo ; les dépôts jetables), effacés.
    ⑪ TERMINAISON — Rend la main ; chaque côté borné à 900 s.
      [sort: non]
    """
    import io
    import tarfile
    tmp = tempfile.mkdtemp(prefix="rg_base_")
    try:
        p = subprocess.run(["git", "-C", source, "archive", "--format=tar", commit], capture_output=True)
        if p.returncode != 0:
            print("CONTRÔLE IMPOSSIBLE (R-734) : commit de base %s absent : %s" % (commit[:12], p.stderr.decode()[:300]))
            return 2
        with tarfile.open(fileobj=io.BytesIO(p.stdout)) as t:
            t.extractall(tmp)
        rg_base = os.path.join(tmp, "tests", os.path.basename(__file__))
        shutil.copyfile(os.path.abspath(__file__), rg_base)
        cotes = {}
        for nom, fichier, racine in (("BASE " + commit[:12], rg_base, tmp), ("ÉPROUVÉ", os.path.abspath(__file__), source)):
            q = subprocess.run([sys.executable, "-B", fichier, "--un", "-", racine, "--jusqu-a-e6"], capture_output=True,
                               text=True, timeout=900)
            try:
                cotes[nom] = json.loads(q.stdout.strip().splitlines()[-1])
            except (IndexError, ValueError):
                cotes[nom] = {"impossible": "aucun JSON (code %d) : %s" % (q.returncode, (q.stdout + q.stderr)[-600:])}
        (n_a, a), (n_b, b) = cotes.items()
        for n, c in ((n_a, a), (n_b, b)):
            print("═══ %s : %s" % (n, c.get("rouge") or c.get("impossible") or "vert jusqu'à E6"))
        if a.get("rouge") or a.get("impossible") or not a.get("verdicts"):
            return 2
        if b.get("rouge") or b.get("impossible") or not b.get("verdicts"):
            return 1
        ecarts = []
        for v in sorted(set(a["verdicts"]) | set(b["verdicts"])):
            va, vb = _sans_ce_qui_change(a["verdicts"].get(v)), _sans_ce_qui_change(b["verdicts"].get(v))
            for cle in sorted(set(va or {}) | set(vb or {})):
                if (va or {}).get(cle) != (vb or {}).get(cle):
                    ecarts.append("%s · %s : base %r · éprouvé %r" % (v, cle, (va or {}).get(cle), (vb or {}).get(cle)))
            print("  %s %s : verdict %s · k %s · PBO %s · groupes %s" % ("✔" if va == vb else "✘", v, (vb or {}).get(
                "verdict"), (vb or {}).get("k"), (vb or {}).get("etats", {}).get("surapprentissage"),
                (vb or {}).get("groupes")))
        for e in ecarts:
            print("  ÉCART %s" % e[:400])
        print("VERDICT EQ-RG : %s (hors %s et horodatages)" % ("ÉGAUX" if not ecarts else "%d ÉCART(S)" % len(ecarts),
                                                              list(CHAMPS_HORS_DE_LA_COMPARAISON)))
        return 1 if ecarts else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    """Rend le code de sortie.
    ① RÔLE — Le chemin vert, puis les sabotages demandés. ② CONTEXTE D'APPEL — `__main__`. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : 0, 1 ou 2 (voir l'en-tête). [rend: 1] ⑥ TRAITEMENT — ① le
    chemin vert de CHAQUE envoi de VERDICTS_ATTENDUS (« BONNE », « REFUSEE », « PLAFOND »), « BONNE » joué cinq fois :
    passage simulé, passage réel (@GRILLE_REELLE : E5G — essai-rg), puis ses trois passages décalés
    (@FRONTIERE_DECALEE : E7 ; @FIN_DECALEE : E7bis ; @FIN_DECALEE_GRILLE_REELLE : E7G — essai-rg2), puis l'envoi
    d'attaque « A6 » (lot M1FUS6) ; l'état de chaque passage vert est retenu par son jeton ; ② chaque sabotage, sur le
    passage dont `passage_d_un_sabotage` rend le jeton : si CE passage vert n'est pas vert (rouge, impossible ou non
    joué), le sabotage est « NON ÉPROUVÉ (chemin vert rouge) » — ni MORD ni NE MORD PAS — et le code vaut 1 (règle du
    superviseur R-759 du 05-12-2026, §4) ; sinon il « mord » si son passage rougit À L'ÉTAPE QU'IL VISE (une autre
    étape = il ne mord pas ce qu'il prétend) et, s'il en a dans MOTS_DU_ROUGE_D_UN_SABOTAGE, si le rouge les nomme ;
    chaque passage en processus neuf (`un_passage`), borné à 900 s. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731 ; la règle NON
    ÉPROUVÉ : au passage 47443679640, S10 et S33 « mordaient » sur le rouge même du chemin vert (RG_E7G §1.4) — un
    rouge de chemin se déguisait en morsure. Par propriété (l'état du passage vert), et non par comparaison des
    messages : ceux-ci portent des empreintes qui changent d'un passage à l'autre (superviseur §4). ⑨ CE QUI CLOCHE —
    ① Un passage vert impossible arrête tout (code 2) avant les sabotages : la règle NON ÉPROUVÉ ne voit donc, en
    pratique, que des passages verts rouges. ② Un nom de sabotage dont le passage ne se résout pas (ValueError de
    `passage_d_un_sabotage`) est refusé avant tout passage, code 2. ⑩ EFFET — affiche. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    if len(argv) >= 3 and argv[1] == "--un":
        un_passage(argv[3] if len(argv) > 3 else os.path.dirname(ICI), argv[2] if argv[2] != "-" else "",
                   jusqu_a_e6="--jusqu-a-e6" in argv[4:])
        return 0
    if len(argv) == 3 and argv[2].split("=")[0] == "--comparer-a-la-base" and os.path.isdir(argv[1]):
        return comparer_a_la_base(os.path.abspath(argv[1]), argv[2].split("=", 1)[1] if "=" in argv[2]
                                  else BASE_DE_LA_COMPARAISON)
    if len(argv) < 2 or not os.path.isdir(argv[1]):
        print(__doc__.split("① RÔLE")[0])
        return 2
    source = os.path.abspath(argv[1])
    demandes = []
    for a in argv[2:]:
        if a == "--saboter":
            demandes += list(SABOTAGES)
        elif a.startswith("--sabotage=") and a[len("--sabotage="):] in SABOTAGES:
            demandes.append(a[len("--sabotage="):])
        else:
            print("usage : option inconnue %r" % a)
            return 2

    def passer(sab):
        """Joue un passage en processus neuf ; rend son JSON, ou {impossible}.
        ① RÔLE — isoler un passage. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — le sabotage ("" : chemin vert).
        ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dictionnaire du passage. [rend: 1] ⑥ TRAITEMENT —
        ce programme relancé en « --un », dernière ligne lue en JSON. ⑦ UNITÉ — secondes. ⑧ POURQUOI — voir `un_passage`.
        ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui du passage. ⑪ TERMINAISON — bornée à 900 s (lève au-delà). [sort: non]"""
        p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--un", sab or "-", source],
                           capture_output=True, text=True, timeout=900)
        try:
            return json.loads(p.stdout.strip().splitlines()[-1])
        except (IndexError, ValueError):
            return {"impossible": "aucun JSON (code %d) : %s" % (p.returncode, (p.stdout + p.stderr)[-600:])}
    try:                                          # chaque sabotage demandé a un passage (avant tout passage, R-734)
        jetons = {sab: passage_d_un_sabotage(sab) for sab in demandes}
    except ValueError as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s" % e)
        return 2
    code = 0
    # les envois témoins : « BONNE » sur son passage simulé, son passage réel (essai-rg) et ses trois passages décalés
    # (essai-rg2, ⓪sexies) ; puis les autres envois et l'envoi d'attaque « A6 » (lot M1FUS6)
    passages_verts = [("BONNE", "")]
    passages_verts += [("BONNE, GRILLE RÉELLE (E5G)", PASSAGE_REEL),
                       ("BONNE, FRONTIÈRE DU DÉPÔT +1 (E7)", "@FRONTIERE_DECALEE"),
                       ("BONNE, FIN DU DÉPÔT −1 (E7bis)", "@FIN_DECALEE"),
                       ("BONNE, FIN DU DÉPÔT −1, GRILLE RÉELLE (E7G)", "@FIN_DECALEE_GRILLE_REELLE")]
    passages_verts += [(e, "@" + e) for e in VERDICTS_ATTENDUS if e != "BONNE"] + [("A6", "@A6")]
    etat_vert = {}                                # jeton → « vert » | « rouge » (règle NON ÉPROUVÉ)
    for envoi, jeton in passages_verts:
        vert = passer(jeton)
        print("═══ LE CHEMIN, SANS SABOTAGE — ENVOI %s ═══" % envoi)
        for e, dit in vert.get("etapes", []):
            print("  ✔ %-38s %s" % (e, dit))
        if vert.get("impossible"):
            print("  CONTRÔLE IMPOSSIBLE (R-734) : %s" % vert["impossible"])
            return 2
        etat_vert[jeton] = "rouge" if vert.get("rouge") else "vert"
        if vert.get("rouge"):
            print("  ✘ ROUGE — %s" % vert["rouge"])
            code = 1
    for sab in demandes:
        vise = SABOTAGES[sab]
        if etat_vert.get(jetons[sab]) != "vert":
            # NON ÉPROUVÉ (superviseur R-759 du 05-12-2026, §4) : le passage vert de ce sabotage est rouge, ou n'a pas été
            # joué ; un rouge du sabotage ne prouverait rien (S10, S33 au passage 47443679640). Il n'est pas joué.
            print("  NON ÉPROUVÉ (chemin vert rouge) %-24s vise %s · passage %r : %s" % (
                sab, vise, jetons[sab] or "BONNE", etat_vert.get(jetons[sab], "non joué")))
            code = 1
            continue
        r = passer(sab)
        rouge = r.get("rouge") or ""
        # (« » est dans tout texte : un sabotage sans mots exigés ne dépend que de son étape)
        mord = rouge.startswith((vise + " ", vise + ":")) and MOTS_DU_ROUGE_D_UN_SABOTAGE.get(sab, "") in rouge
        print("  %s %-24s vise %s · %s" % ("MORD " if mord else "NE MORD PAS", sab, vise,
                                          (r.get("rouge") or r.get("impossible") or "resté vert")[:300]))
        if not mord:
            code = 1
    print("VERDICT : %s" % ("tout est conforme" if code == 0 else "ÉCHEC"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
