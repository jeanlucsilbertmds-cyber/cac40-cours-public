#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LANCER_UNE_STRATEGIE.py — Mer 25-11-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. DEPUIS A-1375 (décision de Jean-Luc du Jeu 10-12-2026 à 13h01 : « 1 et explication partout ou
necessaire en autoportant total ») : une stratégie passe l'ENTRAÎNEMENT (la moulinette ⓪ à ④, sur les 70 % les plus
anciens, où l'on choisit des réglages sans rien juger), puis l'EXAMEN FINAL (⑤ « verdict » : la porte du juge R-505,
programmes/JUGER_UNE_FICHE.py, sur les 30 % jamais vus, UNE fois, mêmes cours) — un seul chemin, toujours le même.
Le LANCEUR UNIQUE (A-965, décision de Jean-Luc du 21-11-2026 à 14h43, plan V8, rail ③) : UNE commande
prend une fiche de stratégie et un essai, et enchaîne les étapes de la moulinette (A-541) — ⓪ PREPARER · ① DECLINER ·
② JOUER (par tranches, puis assemblées, sur la partie de réglage, les 70 %) · ③ TRIER · ④ le JUGE, sur la PARTIE
DE RÉGLAGE jouée à ② : rien des 30 % n'y est lu (depuis le 18-12-2026 : ENCHAINER_LA_MOULINETTE.py, ⑨ ②) — en appelant, étape après étape, l'enchaîneur
programmes/ENCHAINER_LA_MOULINETTE.py, qui garde l'ordre (A-919) et écrit le témoin de chaque étape. Le lanceur ne
calcule rien et ne lance aucun programme de la moulinette lui-même (R-708 : deux implémentations d'une même chose
divergent toujours) ; il ajoute quatre choses : ① il reprend où la chaîne s'est arrêtée (une étape témoignée n'est pas
relancée) ; ② il S'ARRÊTE PROPREMENT sur la seule décision qui revient à Jean-Luc en cours de route : la validation
des réglages ⓪ (mention « Jean-Luc le JJ-MM-AAAA » de la colonne valide_par) ; ③ AVANT ⓪, il REFUSE une famille déjà
jouée sur 2000-2023, sauf déclaration explicite, qu'il écrit alors au journal de la chaîne par l'enchaîneur (étape
« declarer ») ; LA GARDE ELLE-MÊME VIT À LA PORTE DE ④ (VERIFIER_LA_CHAINE.garde_de_famille, appelée par `motifs` pour
l'enchaîneur ET pour la porte du juge) : le lanceur ne fait que la lire plus tôt, pour ne pas calculer ② pour rien ;
④ il écrit son avancement, après chaque étape, dans un fichier d'état lisible par un autre programme.
LA FICHE DE L'IDÉE (décision de Jean-Luc du 26-12-2026 à 18h05) : avant tout, il REFUSE (code 1) une stratégie nouvelle dont
l'idée du catalogue n'a pas sa fiche complète, et dit quoi faire ; celles du registre à cette date passent
(programmes/TENIR_LES_FICHES_DES_IDEES.py, `motif_sans_fiche`).
LES DÉCISIONS QUI LE FONDENT. A-777 (Jean-Luc, Sam 14-11-2026 à 15h55, « 3 » à : « D'abord une autre famille de
stratégies, jamais jouée sur 2000-2023, par exemple IND-001-RETEST. Preuve propre tout de suite, et C5 attend. »).
C12 TRANCHÉ (Jean-Luc, Mer 25-11-2026 à 12h40, rapporté par le Chat coordinateur, PAS ENCORE CONSIGNÉ AU BACKLOG au
moment de l'écriture) : « la première vraie traversée se fait avec une famille de stratégies jamais jouée sur
2000-2023, et C5 reste jugée en direct » ; les années de jugement sont celles de la méthode 70/30 pour une famille
neuve. Versions jugées : TOUTES celles que ③ retient (méthode de Jean-Luc du 14-11-2026 14h39, consignée en
substance à A-775 : « rejouer TOUTES les sélectionnées sur les 30 % ») ; les seuils de ③ restent ceux de TRIER_LES_VARIANTES (A-775, critères EN COURS).
② SUR GITHUB (A-1559, décision de Jean-Luc du Sam 19-12-2026 à 22h22 : lancer une vraie stratégie d'une seule commande,
« jouer » sur GitHub compris). Avec « --sur-github=<clone privé entier, droit de pousser> », et si la table des épreuves
de la copie porte la famille générique « MoulGen » (64 tranches au plus, chacune lit la stratégie dans
donnees/combinatoires/STRATEGIE_A_JOUER.json) : après ⓪ ① faits ici, le lanceur calcule N par la CAPACITÉ de la
famille lue dans la table (⌈versions ÷ ⌈versions ÷ capacité⌉⌉, aucune tranche vide ; R-728 : jamais tapé ; superviseur
R-759 du 20-12-2026, B1-bis), refuse (code 2) une stratégie trop grande pour un envoi, écrit le fichier de la stratégie à jouer dans la copie, pose une branche de jeu
« travail-jouer-<S>-<E>-tranches » (origin/main + les fichiers de la copie qui en diffèrent, octets comparés avant la
poussée), puis TRANSPORTER_LA_MOULINETTE envoie, attend, reçoit ; la chaîne reprend à l'assemblage par les témoins
« 2-tranche-k » du journal. SANS clone : ② ne se joue ici que si l'enchaîneur le permet (machine de GitHub, ou exception
hors GitHub accordée par Jean-Luc au BACKLOG officiel, A-835 et A-1696 — sa garde refuse sinon l'étape « jouer », ENCHAINER `motif_hors_github`) ;
sinon, arrêt code 2 qui dit ce qui manque. Le « local » sans exception dite n'est donc PAS un repli : l'enchaîneur le
refuserait.

USAGE
    python3 -B programmes/LANCER_UNE_STRATEGIE.py <racine> <STRATÉGIE> <ESSAI> [--tranches=N]
        [--famille-deja-jouee-declaree=<qui, quand, mots de la décision>] [--cours-du-maitre] [--depot=<dépôt jugé>]
        [--sur-github=<clone privé>] [--carnet=<clone privé>] [--rejeu-voulu=<raison>]
    LE CARNET DES RÉSULTATS (A-768 ③, décision de Jean-Luc du 14-11-2026, confirmée le 23-12-2026 à 14h53 : « il se
    resservira systématiquement » ; programmes/TENIR_LE_CARNET_DES_RESULTATS.py) : avant la première tranche, le lanceur
    cherche au carnet le même calcul (réglages, cours, code, données) et REFUSE de le rejouer en montrant où est le
    résultat ; « --rejeu-voulu=<raison> » rejoue quand même, et la raison est écrite au carnet. Après ③, les résultats y
    sont rangés, avant ④ ; s'ils ne peuvent pas l'être, le lancement est en échec. Le carnet se lit et s'écrit par le
    clone de « --sur-github= », ou par celui de « --carnet= » pour un jeu fait ici.
    LA FICHE COMPLÈTE (A-787, demande de Jean-Luc du 23-12-2026 à 19h10 ; programmes/FAIRE_LA_FICHE_COMPLETE.py) : à
    chaque verdict, version retenue ou non, le lanceur fait faire la fiche de la stratégie (réussite, jours pour atteindre
    l'objectif, gains, creux… sur les années de réglage seulement), l'ajoute au carnet et l'imprime APRÈS le verdict. Elle
    se fait après le rangement des résultats : si elle échoue, rien n'est perdu, le verdict est rendu, le code est 2, et la
    même commande relancée ne réessaie qu'elle (sans effet si le code ou les données ont changé depuis le jeu).
    L'EXAMEN FINAL (A-1375, 10-12-2026) : avec « --depot=<dépôt jugé> » (le dépôt git où J1PREP a posé la chaîne,
    A-1200), le lanceur enchaîne, juste après ④, J1PREP AUTOMATIQUE (A-1377 ③ : programmes/POSER_J1PREP_SUR_MAIN.py
    pose la chaîne sur la branche principale de ce dépôt, sous ses contrôles, la commite et la pousse ; déjà posée → rien
    n'est refait), puis ⑤ « verdict » — la porte du juge R-505 sur les 30 %, UNE fois ; sans elle, il s'arrête après
    ④ et le dit (« ⑤ EXAMEN FINAL EN ATTENTE »).
    LES COURS (A-1076, 27-11-2026) : par défaut LES 20 ANS, que l'enchaîneur fixe à ⓪ et passe à ②, à l'assemblage et
    à ④ ; « --cours-du-maitre » : le fichier maître (épreuves sur 2024 et après, A-952), transmis à ⓪ seulement ; après
    ⓪, le journal de la chaîne fait foi et une option qui le contredit est refusée.
    exemple : python3 -B programmes/LANCER_UNE_STRATEGIE.py /dev/shm/x/depot IND-001-RETEST E01 --tranches=5
    ② SUR GITHUB (A-1559) : python3 -B programmes/LANCER_UNE_STRATEGIE.py <copie> <S> <E> --sur-github=<clone privé>
        — « --tranches » est alors refusé (N se calcule, R-728, par la capacité de MoulGen dans la table : 3 150
        versions → 63 tranches de 50) ; une stratégie de plus de capacité × ⌊(DELAI_DE_JOUER / MARGE_DU_DELAI) ÷
        COUT_DE_REFERENCE_D_UNE_VERSION⌋ versions (64 × 64 = 4 096 au 20-12-2026 ; 64 × 50 = 3 200 depuis le
        21-12-2026, A-1609 — valeurs de l'enchaîneur, lues) est
        refusée, code 2. En reprise (STRATEGIE_A_JOUER.json de la copie porte déjà <S> <E>), un N différent est REFUSÉ
        (code 1), jamais ignoré. La branche de jeu ne porte QUE STRATEGIE_A_JOUER.json et le tableau validé de <S> <E> :
        toute autre différence de la copie avec origin/main est refusée avant la poussée (B3-bis).
        exemple : … /dev/shm/x/copie IND-001-RETEST E01 --sur-github=/dev/shm/x/depot

① RÔLE — Enchaîner l'ENTRAÎNEMENT ⓪ → ① → ② → ③ → ④ d'une stratégie sans intervention, puis l'EXAMEN FINAL ⑤
  (A-1375) quand le dépôt jugé est donné, et s'arrêter sur les décisions de Jean-Luc.
② CONTEXTE D'APPEL — À la main (le Chat, à la demande de Jean-Luc), autant de fois qu'il faut : chaque appel reprend
  où la chaîne s'est arrêtée. Aucune tâche automatique ne l'appelle. Éprouvé par
  tests/EPREUVES_LANCER_UNE_STRATEGIE_Mer_25-11-2026.py.
③ ENTRÉE — `<racine>` : une COPIE du dépôt, sans .git (A-861 : la moulinette ne tourne que sur une copie) ;
  `<STRATÉGIE>` `<ESSAI>` : exemple réel C5E10-OBS-V1 E01 ; `--tranches=N` (1 à 99) : en combien de tranches ② est
  découpé ; par défaut la largeur du réservoir des places de GitHub (FABRIQUER_LE_CIRCUIT_PUBLIC.
  LARGEUR_DES_CIRCUITS_LONGS, 18, A-888), lue et non recopiée, pour que le même découpage serve le jour où ② partira
  sur GitHub ; `--famille-deja-jouee-declaree=<texte non vide>` : la déclaration explicite qui lève le refus d'une famille
  déjà jouée sur 2000-2023 (écrite au journal de la chaîne par l'enchaîneur, et recopiée dans l'état ; le lanceur ne
  la vérifie pas ; inutile et non écrite pour une famille neuve) ; `--cours-du-maitre` (voir l'usage) ;
  `--depot=<dépôt jugé>` (A-1375) : le dépôt git, sur sa branche principale, où J1PREP a posé la chaîne (A-1200). Lu : <racine>/donnees/combinatoires/VARIABLES_DE_DECLINAISON_<STRATÉGIE>_<ESSAI>.csv (les réglages
  validés), le journal de la chaîne (VERIFIER_LA_CHAINE), le fichier d'état d'un appel précédent.
  `--sur-github=<clone>` (A-1559) : voir l'usage ; le clone est un clone ENTIER du dépôt privé,
  sans arbre sale, avec le droit de pousser (ENVOYER part de lui).
④ CONDITIONS D'ENTRÉE — La racine existe et ne porte pas .git. Un appel qui reprend une chaîne garde le découpage
  des tranches déjà jouées, quel qu'en soit l'auteur (sinon des tranches de deux découpages se mêleraient : refus,
  lu dans le JOURNAL par `V.decoupage_mele`, jamais dans le fichier d'état — L-3 du RELU Cowork du 25-11-2026).
⑤ SORTIE — UNE valeur, le code : 0 la chaîne est faite jusqu'à ④ (chaque version retenue jugée), et, sous
  --depot=, jusqu'à ⑤ (le verdict de l'examen final rendu, témoin « 5-verdict ») · 1 une étape a
  échoué, ou refus (dont la famille déjà jouée sans déclaration ; sous --sur-github=, une branche de jeu qui diffère de
  la copie, une copie qui diffère d'origin/main hors des fichiers de ce lancement, un N fixé autre que celui de la
  capacité, « À REJOUER » après un renvoi) · 2 un contrôle n'a pas pu tourner, usage faux, racine avec .git, ② ne
  pouvant se jouer ni sur GitHub ni ici, trop de versions pour un envoi, fiche complète non faite (R-734) · 3 « ATTEND JEAN-LUC : validation des réglages (⓪) ». Fichiers : sous
  <racine>/CHAINE_<STRATÉGIE>_<ESSAI>/ (ceux de l'enchaîneur), plus ETAT_DU_LANCEUR.json et lanceur/<étape>.txt ;
  sous --sur-github= : <racine>/donnees/combinatoires/STRATEGIE_A_JOUER.json, et la branche de jeu poussée au dépôt
  privé (nommée dans l'état, clé branche_de_jeu ; jamais supprimée ici).
⑥ TRAITEMENT — ① arguments, .git refusé · ② les tranches déjà témoignées comparées au découpage en N
  (`V.decoupage_mele`) · ③ la famille (`V.famille_deja_jouee`, sauf déclaration déjà au journal) : déjà jouée sans
  déclaration → refus AVANT ⓪ ; avec déclaration → l'enchaîneur « declarer » · ④ avant ⓪ (si ⓪ n'est pas témoigné) :
  les réglages validés, sinon arrêt code 3 · ⑤ pour chaque étape non témoignée, dans l'ordre : l'enchaîneur, puis son
  code, puis son témoin, l'état écrit après chacune · ⑥ après ⓪ : la validation relue sur la copie figée que DECLINER
  lira · ⑦ avant ② : où jouer (`ou_jouer` : GitHub si le clone est donné et la table de la copie porte MoulGen ;
  local si l'enchaîneur le permet ; sinon arrêt code 2) ; sur GitHub, N calculé après ① (`nombre_de_tranches`), le
  fichier de la stratégie à jouer fixé (`fixer_la_strategie_a_jouer`), puis `jouer_sur_github` (branche de jeu,
  envoi, attente, réception, un seul renvoi des manquantes) ; tous les témoins de tranche déjà au journal → rien
  n'est envoyé · ⑧ après ③ : ④ pour chaque version
  retenue par ③, dans l'ordre du tri (l'enchaîneur refait la garde de famille à sa porte) · ⑧bis (A-1375) après ④ :
  sous --depot=, l'enchaîneur « verdict <dépôt> » (l'examen final, une fois ; déjà rendu → rien n'est relancé) ; sans
  lui, la ligne EN_ATTENTE_DE_L_EXAMEN, écrite à l'écran et dans l'état · ⑨ LES COURS : avant ⓪,
  `--cours-du-maitre` est passé à l'enchaîneur « preparer » ; après ⓪, les cours lus au journal
  (`E.options_de_cours`) sont affichés et une option `--cours-du-maitre` qui les contredit est refusée (code 1),
  dans les DEUX sens depuis le 27-11-2026 (V1-3) : sans l'option, une chaîne commencée sur le maître est refusée
  · ⑩ LE CARNET (A-768 ③) : avant la première tranche, `consulter_le_carnet` ; après ③, `ranger_au_carnet` · ⑪ LA FICHE
  (A-787) : `faire_la_fiche` après le carnet, `rendre_la_fiche` après le verdict ou après « aucune opération ».
⑦ UNITÉ — secondes (délais, durées) ; heure de Paris (horodatages).
⑧ POURQUOI — A-1076 (⛔, 27-11-2026) : le 26-11-2026, le lanceur a joué IND-001-RETEST sur le fichier maître (2024-2026)
  au lieu des 20 ans, sans alerte ; les cours sont désormais fixés par l'enchaîneur (`--cours=` à toutes les étapes).
  A-965 (Jean-Luc, 21-11-2026 14h43) : une commande au lieu de cinq étapes tapées à la main ; A-1375 (Jean-Luc,
  10-12-2026 à 13h01, « 1 » : « dès que la moulinette a fini, le juge est lancé automatiquement, sur les mêmes cours.
  Toute stratégie suit ce chemin, toujours le même ») : ⑤ suit ④ ; A-919 :
  l'ordre est gardé par l'enchaîneur et le juge, jamais sauté ; A-777 et C12 (ci-dessus) : ④ seulement sur une
  famille jamais jouée sur 2000-2023, sauf déclaration.
⑨ CE QUI CLOCHE — ① Deux choses sont recopiées de l'enchaîneur faute de constante qui les porte : le chemin du
  tableau validé (« donnees/combinatoires/VARIABLES_DE_DECLINAISON_<S>_<E>.csv ») et la règle « jouable OUI et paramètre obligatoire et validation_valable » (aussi dans
  VERIFIER_LA_CHAINE.motifs). Si l'un change là-bas, le lanceur se trompe : il refusera à tort (validation) ou relancera
  une tranche que l'enchaîneur refusera (code 1, visible) — jamais en silence vers un vert. ② ② SUR GITHUB (A-1559)
  repose sur trois fonctions écrites par d'autres lots le même soir, appelées par leur nom (DECOUPER.
  lire_la_strategie_a_jouer, TRANSPORTER.attendre, et la lecture de N dans le fichier par TRANSPORTER.recevoir) :
  absentes, l'appel lève et le lanceur rend 2. Le nom de la famille « MoulGen » et la forme du nom de la branche de
  jeu sont recopiés (aucune constante ne les porte encore ; ALIMENTER_GITHUB et BOUCLE_DE_CHECK reconnaissent la
  branche par ALIMENTER_GITHUB.branche_de_jeu). N vient de la capacité de la famille (`nombre_de_tranches`), pas
  d'une mesure : aucun outil ne mesure encore une tranche de la stratégie lancée ; le coût de référence est celui
  d'IND-001-RETEST (A-1498) ; une tranche plus lourde est coupée par son délai (code 2 de la machine, tranche À
  REJOUER, jamais un vert). La branche de jeu ne porte que les deux fichiers de ce lancement
  (`fichiers_de_ce_lancement`) : une stratégie dont la ligne du registre, le module ou toute autre donnée n'est pas
  sur origin/main ne se lance pas sur GitHub. Jamais joué sur GitHub à l'écriture (19-12-2026). ③ L'avancement n'est pas publié
  (aucune écriture au dépôt public ici). ④ « Le soir » (le circuit du soir après ⑤) n'est pas enchaîné. ④bis ⑤ n'est
  automatique que si le dépôt jugé est donné ; depuis A-1377 ③ (Jean-Luc, 10-12-2026 à 17h33), J1PREP est enchaîné
  juste avant ⑤ par programmes/POSER_J1PREP_SUR_MAIN.py, qui le contrôle, le commite et le pousse sur la branche
  principale du dépôt jugé — le dépôt doit donc être un clone avec le droit de pousser. Ni le lanceur ni le poseur ne
  tournent encore sur GitHub (⑨ ① du poseur). ⑤ La mention de validation ne prouve qu'une ligne écrite (⑨ ① de
  VERIFIER_LA_CHAINE). ⑥ LA FAMILLE est lue comme « même CODE de module de signal » (empreinte du code sans ses
  textes, `V.famille_deja_jouee`, comparée à l'ensemble FIGÉ de CONTRATS.CODE_DES_FAMILLES_DEJA_JOUEES — décision de
  Jean-Luc du 25-11-2026 à 15h09) qu'une fiche de CONTRATS.FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE : définition de
  l'écrivain, NON décidée par Jean-Luc (question dans la note, L-5) ; une copie du code C5 changée d'une instruction,
  ou un module qui charge C5 par son chemin, passe ; elle ne voit pas une famille jouée sur 2000-2023 qui n'y est pas
  inscrite, ni le registre des essais (lu au dépôt distant, injoignable d'une copie sans .git) : le juge garde de toute
  façon sa propre porte du regard unique.
  ⑦ Le format du témoin « 4-juger-<version> » est recopié de l'enchaîneur. ⑧ La déclaration n'est qu'un texte.
⑩ EFFET — Pousse la branche du carnet des résultats (A-768 ③). Sous --sur-github= : pousse une branche au dépôt privé et dépose des demandes au dépôt public (par
  TRANSPORTER). Écrit sous le dossier de la chaîne de la racine (par l'enchaîneur, et ici l'état et les sorties) ; à ④,
  l'enchaîneur ajoute la fiche de chaque version jugée au registre de la racine, et le juge écrit ce qu'il écrit. Aucun cours n'est lu ici.
⑪ TERMINAISON — Chaque appel à l'enchaîneur est borné (`DELAI`) ; l'enchaîneur borne lui-même chaque programme.
  [sort: oui — code]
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
sys.path.insert(0, ICI)
import VERIFIER_LA_CHAINE as V  # noqa: E402  journal, témoins, dossier de la chaîne (R-708)
import ENCHAINER_LA_MOULINETTE as E  # noqa: E402  `lancer` et les noms des témoins (FAITE) vivent là (R-708)
import DECLINER_LES_STRATEGIES as DECLINER  # noqa: E402  la règle de validation vit là (R-708)
import DECOUPER_EN_TRANCHES as TRANCHES  # noqa: E402  la ligne de fin d'une tranche vit là (R-708)
import DECOUPER_LA_MOULINETTE as D  # noqa: E402  le plan des tranches et la lecture du fichier à jouer (R-708)
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PREPARER  # noqa: E402  le préfixe d'un réglage du signal (R-708)
import CONTRATS_DES_FICHIERS as C  # noqa: E402  le chemin du fichier à jouer (R-708, réunion des lots A-1559)
import TENIR_LES_FICHES_DES_IDEES as FICHES  # noqa: E402  la fiche exigée d'une stratégie nouvelle (R-708)
import TRANSPORTER_LA_MOULINETTE as T  # noqa: E402  envoyer, attendre, recevoir : une fois, là (R-708)

ENCHAINEUR = os.path.join(ICI, "ENCHAINER_LA_MOULINETTE.py")
ETAT = "ETAT_DU_LANCEUR.json"
# Clé de l'état : le main (sha de 40 caractères) sur lequel les tranches d'une chaîne se jouent sur GitHub, inscrite par
# `poser_la_branche_de_jeu` et écrite par `jouer_sur_github` avant le premier envoi (B1 du superviseur R-759 du
# 20-12-2026).
BASE_DES_TRANCHES = "base_des_tranches"
# secondes : au-dessus du délai que l'enchaîneur laisse à JOUER (E.DELAI_DE_JOUER, LU et non recopié, R-708), pour que
# l'enchaîneur coupe d'abord ; la marge, 40 s, est celle de l'ancien couple (620 s ici pour 580 s à JOUER, jusqu'au
# 04-12-2026 au soir, où JOUER a été relevé : voir le calcul à côté de DELAI_DE_JOUER).
DELAI = E.DELAI_DE_JOUER + 40
PARIS = ZoneInfo("Europe/Paris")
FIN = "TERMINÉ : ⓪ ① ② ③ ④ faits"
ARRET_REGLAGES = "ATTEND JEAN-LUC : validation des réglages (⓪)"
CODE_REGLAGES = 3
DECLARER = "--famille-deja-jouee-declaree="
# L'EXAMEN FINAL (A-1375, décision de Jean-Luc du 10-12-2026 à 13h01) : l'option qui donne au lanceur le DÉPÔT JUGÉ,
# où J1PREP (A-1200) a posé la chaîne ; avec elle, le lanceur enchaîne ⑤ « verdict » juste après ④.
DEPOT = "--depot="
# LE CARNET DES RÉSULTATS (A-768 ③) : le clone par lequel il se lit et s'écrit quand --sur-github= n'est pas donné, et la
# raison écrite d'un rejeu voulu. Ce que le lanceur en sait est gardé dans l'état, sous la clé « carnet ».
OPTION_DU_CARNET = "--carnet="
REJEU = "--rejeu-voulu="
# LE CARNET S'IMPORTE DANS LES DEUX FONCTIONS QUI S'EN SERVENT, jamais en tête : juger (④) et examiner (⑤) n'en ont pas
# besoin, et une copie qui ne fait que cela n'a pas ses dépendances (emp.py). Mesuré le 23-12-2026 : importé en tête, il
# faisait tomber les épreuves de l'examen final (E9) et de J1PREP automatique (J12), « No module named 'emp' ».
# LA FICHE COMPLÈTE (A-787) : lancée depuis la racine, comme les programmes de la moulinette. Six rejeux au plus (l'origine et
# C.FICHE_PRESELECTION réglages) : 452 s mesurées le 23-12-2026, machine chargée ; secondes : quatre fois plus.
FICHE = "programmes/FAIRE_LA_FICHE_COMPLETE.py"
DELAI_DE_LA_FICHE = 1800
# secondes : au-dessus du délai que l'enchaîneur laisse à la porte (E.DELAI_DU_VERDICT, LU et non recopié, R-708), avec
# la même marge de 40 s que `DELAI` : c'est l'enchaîneur qui doit couper d'abord.
DELAI_DU_VERDICT = E.DELAI_DU_VERDICT + 40
EN_ATTENTE_DE_L_EXAMEN = ("⑤ EXAMEN FINAL EN ATTENTE : aucun dépôt jugé donné (--depot=<dépôt>) — l'examen final se "
                          "lance sur le dépôt où J1PREP a posé la chaîne (A-1200), puis : relancer avec --depot=")
MAITRE = E.OPTION_DU_MAITRE   # l'option vit dans l'enchaîneur, qui seul la lit (R-708)
# J1PREP AUTOMATIQUE (A-1377 ③, décision de Jean-Luc du Jeu 10-12-2026 à 17h33 : « la préparation de l'examen (J1PREP)
# devient AUTOMATIQUE : un programme la fait […] avec ses propres contrôles, Cowork relit ce programme UNE fois et non
# chaque préparation ») : le poseur, lancé juste avant ⑤ quand le dépôt jugé est donné.
POSEUR = os.path.join(ICI, "POSER_J1PREP_SUR_MAIN.py")
# secondes : NON MESURÉ. J1PREP recopie la chaîne (environ 195 Mo de morceaux de séries pour IND-001-RETEST E01,
# mesure du superviseur R-759 du 05-12-2026), en calcule les empreintes, puis pousse ; une demi-heure, choisie large :
# une coupure avant la poussée ne laisse rien de poussé, et le poseur se relance (il refuse alors un arbre sale : le
# dépôt est à remettre propre à la main — dit dans son refus).
DELAI_DE_J1PREP = 1800
# ② SUR GITHUB (A-1559, décision de Jean-Luc du 19-12-2026 à 22h22). Les deux options ; la famille générique de la table
# des épreuves (tests/LANCEMENT_DES_EPREUVES.json, entrée posée par un autre lot du même soir) ; le fichier qu'elle lit
# dans la branche jouée (lu au contrat, C.STRATEGIE_A_JOUER) ; la forme du nom de la branche de jeu. Le nom de la
# famille et la forme de la branche sont RECOPIÉS (⑨ ② de l'en-tête) ; la commande que la famille doit jouer est lue
# (D.COMMANDE_GENERIQUE, `ou_jouer`), et le fichier est relu par DECOUPER.lire_la_strategie_a_jouer après écriture.
SUR_GITHUB = "--sur-github="
FAMILLE_GENERIQUE = "MoulGen"
EPREUVE_D_ARRIVEE = "ArriveeSignaux"   # le code, dans tests/LANCEMENT_DES_EPREUVES.json, de l'épreuve « ne voit pas l'avenir »
# Depuis le 02-01-2027 (DR-2), ce code est une FAMILLE de tranches : la 0 est générale (l'épreuve a des dents, aucun signal
# n'est oublié), chaque autre joue une part des signaux du dépôt. Une preuve d'avant, d'un seul tenant, garde ce code nu.
TRANCHE_GENERALE = 0
# Le programme où vit la comparaison de cette épreuve : avec elle, il fait le verdict (`code_de_l_epreuve`).
COMPARAISON_D_ARRIVEE = "programmes/COMPARER_L_ARRIVEE_DES_SIGNAUX.py"
FICHIER_A_JOUER = C.STRATEGIE_A_JOUER   # lu au contrat (R-708), plus recopié
# Le tableau validé de <S> <E> : écrit UNE fois ici, lu par `executer` (validation avant ⓪) et par
# `fichiers_de_ce_lancement` (B3-bis). Recopié de l'enchaîneur (étape « preparer ») faute de constante qui le porte
# là-bas (⑨ ① de l'en-tête).
TABLEAU_VALIDE = "donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_%s.csv"
# Le suffixe « -tranches » : la relève Cowork permanente ignore les branches de mesure seule qui le portent (texte de
# sa tâche relu le 19-12-2026), et ALIMENTER_GITHUB écarte « travail-jouer-…-tranches » (sinon il ferait jouer sur la
# branche de jeu les codes de la note héritée de main).
BRANCHE_DE_JEU = "travail-jouer-%s-%s-tranches"
# LES BRANCHES DE JEU SUPPLÉMENTAIRES (A-1584, 20-12-2026) : la branche de jeu « …-tranches » devient « …-b<i>-tranches »
# (i = 2, 3…), AU MÊME COMMIT, une par paquet d'envoi de plus. Le suffixe « -tranches » reste, pour que
# CONTRATS_DES_FICHIERS.branche_de_jeu les reconnaisse (motif ^travail-jouer-[A-Za-z0-9._-]+-tranches$), donc que la
# relève et ALIMENTER_GITHUB les écartent comme la branche de jeu. Exemple : « travail-jouer-IND-001-RETEST-E01-tranches »
# → « travail-jouer-IND-001-RETEST-E01-b2-tranches ».
SUFFIXE_DE_JEU = "-tranches"
BRANCHE_SUPPLEMENTAIRE = "%s-b%d" + SUFFIXE_DE_JEU
# secondes : l'attente d'une VAGUE de tranches sur GitHub = le délai d'une étape sur la machine (D.DELAI_D_UNE_ETAPE,
# lu) + 600 s de démarrage, clone et dépôt du résultat (conception du 19-12-2026, §3.2 — NON MESURÉ) ; plus une marge
# d'une demi-heure pour la file de GitHub (NON MESURÉE). Le relevé toutes les 5 minutes : choisi, non mesuré.
SURCOUT_D_UNE_VAGUE = 600
MARGE_D_ATTENTE = 1800
PAS_D_ATTENTE = 300
A_REJOUER = "À REJOUER"
MOTS_D_UN_REFUS = re.compile("NON FAIT|REFUS|NON JUGEABLE|ÉCHEC|IMPOSSIBLE|[A-Za-z]+Error")   # les lignes qui expliquent un refus (`motif_du_refus`, `ce_qui_a_ete_dit`)
# CE QUE DIT L'ÉTAT QUAND TOUT EST PARTI et que le lanceur ne fait plus qu'attendre GitHub : ces deux textes entrent dans
# les messages écrits à chaque relevé, et programmes/ENCHAINER_LES_STRATEGIES.py (A-1494) les lit ici pour savoir quand
# l'arrêter sans rien couper (R-708 : écrits une fois).
PHRASES_D_ATTENTE = ("attente des tranches", "attente de la fin des passages vivants")
DELAI_GIT = 600   # secondes : borne de chaque commande git (une poussée d'un gros fichier sur une ligne lente)


class Refus(Exception):
    """Un refus du geste ② sur GitHub, dit en une phrase ; `executer` le rend en code 1.

    ① RÔLE — Porter un refus du geste ② sur GitHub jusqu'à `executer`, qui l'écrit dans l'état (ÉCHEC) et rend 1.
    ② CONTEXTE D'APPEL — Levée par `poser_la_branche_de_jeu`, `nombre_de_tranches`, `fixer_la_strategie_a_jouer`,
      `tranches_de_la_copie` ; attrapée par `executer`.
    ③ ENTRÉE — Une phrase. Exemple : « la branche de jeu … existe déjà et diffère de la copie … ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Distinguer un REFUS dit (code 1) d'un contrôle qui n'a pas pu tourner (V.Impossible, code 2, R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    [sort: non]
    """


def maintenant():
    """Rend l'heure de Paris, « AAAA-MM-JJ HHhMM:SS ».

    ① RÔLE — Horodater l'état.
    ② CONTEXTE D'APPEL — `ecrire_l_etat`, `executer`.
    ③ ENTRÉE — aucune.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
    [rend: 1]
    ⑥ TRAITEMENT — l'horloge, fuseau Europe/Paris.
    ⑦ UNITÉ — heure de Paris.
    ⑧ POURQUOI — horodatage Europe/Paris exigé par les instructions du projet.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    return datetime.now(PARIS).strftime("%Y-%m-%d %Hh%M:%S")


def ecrire_l_etat(ch, etat, statut, message):
    """Écrit l'état du lanceur, en entier, d'un seul geste (fichier temporaire puis remplacement).

    ① RÔLE — Publier l'avancement dans un fichier lisible par un programme.
    ② CONTEXTE D'APPEL — `executer`, après chaque étape et à chaque arrêt.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `etat` : le dictionnaire (strategie, essai, tranches, etapes…) ;
      `statut` : « EN COURS », « ÉCHEC », « ATTEND JEAN-LUC », « CONTRÔLE IMPOSSIBLE » ; `message` : une ligne.
      Exemple de message : ARRET_REGLAGES.
    ④ CONDITIONS D'ENTRÉE — `ch` existe.
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — statut, message et heure posés dans `etat` ; JSON écrit dans `<ch>/ETAT_DU_LANCEUR.json.tmp`, puis
      `os.replace` sur `<ch>/ETAT_DU_LANCEUR.json`.
    ⑦ UNITÉ — heure de Paris.
    ⑧ POURQUOI — A-965 : « il publie l'avancement » ; un remplacement d'un seul geste évite qu'un lecteur voie un
      fichier à moitié écrit.
    ⑨ CE QUI CLOCHE — l'état n'est pas publié ailleurs que dans la racine (⑨ ③ de l'en-tête).
    ⑩ EFFET — écrit le fichier d'état.
    ⑪ TERMINAISON — rend la main ; une erreur d'écriture lève OSError (`main` la convertit en code 2).
    [sort: non]
    """
    etat.update(statut=statut, message=message, mis_a_jour=maintenant())
    tmp = os.path.join(ch, ETAT + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(etat, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    os.replace(tmp, os.path.join(ch, ETAT))


def reglages_non_valides(chemin, sid, essai):
    """Rend la liste des réglages obligatoires non validés par Jean-Luc dans un tableau de réglages (vide : valide).

    ① RÔLE — Dire si ⓪ peut céder la place à ①.
    ② CONTEXTE D'APPEL — `executer`, avant ⓪ (tableau de donnees/combinatoires) et après ⓪ (copie figée valide/).
    ③ ENTRÉE — `chemin` : un tableau VARIABLES_DE_DECLINAISON (colonnes parametre, jouable, valide_par, prepare_le) ; `sid`, `essai` : la chaîne.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE liste de textes ; ["tableau absent : <chemin>"] si le fichier n'existe pas.
    [rend: 1]
    ⑥ TRAITEMENT — `V.lire` ; une ligne compte si jouable = OUI et parametre dans DECLINER.OBLIGATOIRES ; elle est non
      validée si `DECLINER.validation_valable` la refuse ; aucune ligne obligatoire du tout est aussi un motif ; d'abord, le tableau
      est-il celui de cette chaîne (ENCHAINER_LA_MOULINETTE.tableau_d_une_autre_chaine, A-1703 ②).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-965 : le lanceur s'arrête sur la validation des réglages. Vérifier AVANT ⓪ évite de figer un
      tableau non validé : l'enchaîneur refuserait ensuite de refaire ⓪ (« un essai ne se refait pas »).
    ⑨ CE QUI CLOCHE — la règle est recopiée de VERIFIER_LA_CHAINE.motifs (⑨ ① de l'en-tête).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main, ou lève V.Impossible (fichier illisible).
    [sort: non]
    """
    if not os.path.exists(chemin):
        return ["tableau absent : %s" % chemin]
    lues = V.lire(chemin, ["parametre", "jouable", "valide_par"])
    autre = E.tableau_d_une_autre_chaine(lues, sid, essai)
    if autre:
        return autre
    lignes = [l for l in lues if l.get("jouable") == "OUI" and l.get("parametre") in DECLINER.OBLIGATOIRES]
    if not lignes:
        return ["aucun réglage obligatoire (%s) jouable dans %s" % (", ".join(DECLINER.OBLIGATOIRES), chemin)]
    return ["réglage %s : valide_par = %r (attendu « Jean-Luc le JJ-MM-AAAA »)" % (l["parametre"], l["valide_par"])
            for l in lignes if not DECLINER.validation_valable(l)]


def code_sans_textes(texte):
    """Rend le code d'un programme sans ses textes explicatifs ni ses commentaires.

    ① RÔLE — Qu'un module CITÉ dans une explication ne passe pas pour un module chargé.
    ② CONTEXTE D'APPEL — `code_du_signal`.
    ③ ENTRÉE — `texte` : un programme ; « » permis.
    ④ CONDITIONS D'ENTRÉE — Du Python lisible.
    ⑤ SORTIE — UNE valeur : le code, réécrit.
    [rend: 1]
    ⑥ TRAITEMENT — L'arbre syntaxique, chaque texte posé seul sur une ligne retiré, puis réécrit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une chaîne employée par le code (« MODULE_POSITIONS.py » dans un chemin) doit rester : les modules de signal chargent ainsi.
    ⑨ CE QUI CLOCHE — Un nom fabriqué par morceaux n'est pas vu.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève SyntaxError.
    [sort: non]
    """
    arbre = ast.parse(texte)
    for noeud in ast.walk(arbre):
        if isinstance(getattr(noeud, "body", None), list):
            noeud.body = [x for x in noeud.body if not (isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant))] or [ast.Pass()]
    return ast.unparse(arbre)


def code_du_signal(lire, module, aides=False):
    """Rend {module de signal : empreinte de son code}, ceux qu'il nomme compris.

    ① RÔLE — Dire ce qui fait un signal à une version : LA définition, pour le rejeu et pour la preuve d'arrivée (R-708).
    ② CONTEXTE D'APPEL — `arrivee_non_prouvee` ; ENCHAINER_LES_STRATEGIES.autoriser (`definition`).
    ③ ENTRÉE — `lire` : une fonction qui rend le texte d'un chemin à cette version, « » s'il n'y est pas ; `module` : son chemin ;
      `aides` : vrai pour suivre aussi les modules d'aide.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire.
    [rend: 1]
    ⑥ TRAITEMENT — Le module, puis ceux de signal qu'il nomme, de proche en proche ; avec `aides`, aussi tout MODULE_… nommé dans son
      CODE (`code_sans_textes`). L'empreinte ignore toujours les textes explicatifs.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1494 : un signal changé fait une stratégie nouvelle ; il faut aussi l'éprouver de nouveau.
      `aides` ne vaut que pour la preuve d'arrivée : MODULE_SIGNAL_PLUS_BAS et MODULE_SIGNAL_FIN_DE_MOIS décident avec une fonction de
      MODULE_POSITIONS (superviseur R-759 du 01-01-2027, § 5) ; l'étendre au rejeu ferait passer de simples rejeux pour des nouvelles.
    ⑨ CE QUI CLOCHE — Un programme d'un autre nom que MODULE_… (COMMUN, le juge, le contrat) n'est pas suivi.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main : chaque module est lu une fois.
    [sort: non]
    """
    import LIRE_LE_CODE
    modules, a_lire = {}, [module]
    while a_lire:
        m = a_lire.pop()
        if m not in modules:
            texte = lire(m)
            modules[m] = LIRE_LE_CODE.empreinte_du_code(texte)
            a_lire += ["programmes/%s.py" % n for n in re.findall(r"\bMODULE_SIGNAL_\w+", texte)]
            a_lire += ["programmes/%s.py" % n for n in re.findall(r"\bMODULE_[\w-]+", code_sans_textes(texte))] if aides else []
    return modules


def code_de_l_epreuve(ici, lire):
    """Rend {programme de l'épreuve « ne voit pas l'avenir » : empreinte de son code}, à une version.

    ① RÔLE — Dire quelle épreuve a donné une preuve. ② CONTEXTE D'APPEL — `arrivee_non_prouvee`.
    ③ ENTRÉE — `ici` : lit un fichier à la version qui partira ; c'est elle qui dit le chemin de l'épreuve · `lire` : lit un fichier à la version jouée.
    ④ CONDITIONS D'ENTRÉE — L'épreuve est dans la table et au dépôt à la version `ici`. ⑤ SORTIE — UNE valeur : le dictionnaire. [rend: 1]
    ⑥ TRAITEMENT — L'épreuve (son chemin : la table des épreuves longues) et COMPARAISON_D_ARRIVEE ; l'empreinte ignore les textes explicatifs.
    ⑦ UNITÉ — — ⑧ POURQUOI — Relecteur du 02-01-2027 (G3) : une stratégie partait sur une preuve d'avant un contrôle ajouté.
    ⑨ CE QUI CLOCHE — Un sabotage ajouté à l'épreuve change son empreinte : toutes les preuves sont alors à refaire, c'est le prix. Le juge, le lecteur
      des cours et la découpe ne sont pas comparés. ⑩ EFFET — — ⑪ TERMINAISON — Rend, ou lève V.Impossible (épreuve introuvable). [sort: non]
    """
    import LIRE_LE_CODE
    table = ici("tests/LANCEMENT_DES_EPREUVES.json")
    chemin = (json.loads(table or "{}").get("epreuves_longues", {}).get(EPREUVE_D_ARRIVEE) or {}).get("chemin", "")
    manquent = [f for f in (chemin, COMPARAISON_D_ARRIVEE) if not f or not ici(f)]
    if manquent:
        raise V.Impossible("l'épreuve %s ne se trouve pas à cette version : %r" % (EPREUVE_D_ARRIVEE, manquent))
    return {f: LIRE_LE_CODE.empreinte_du_code(lire(f)) for f in (chemin, COMPARAISON_D_ARRIVEE)}


def version_connue(clone, pointe):
    """Dit si le clone a une version, après l'avoir demandée au dépôt s'il ne l'a pas.

    ① RÔLE — Ne dire « introuvable » qu'après avoir cherché. ② CONTEXTE D'APPEL — `arrivee_non_prouvee`. ③ ENTRÉE — `clone` · `pointe` : un commit.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1] ⑥ TRAITEMENT — cat-file ; sinon fetch de ce seul commit, et cat-file.
    ⑦ UNITÉ — — ⑧ POURQUOI — Relecteur du 02-01-2027 : un brouillon refusé sur une branche vivante, absente du clone, passait pour une version
      disparue et bloquait la stratégie saine de main. ⑨ CE QUI CLOCHE — Une panne du réseau se lit comme une version introuvable : plus sévère, jamais
      plus permissif. ⑩ EFFET — Peut rapporter un commit. ⑪ TERMINAISON — Rend la main ; git borné. [sort: non]
    """
    if not re.fullmatch("[0-9a-f]{40}", pointe):
        return False
    la = lambda: T.LIVRER.git(clone, "cat-file", "-e", pointe + "^{commit}").returncode == 0
    if la():
        return True
    T.LIVRER.git(clone, "fetch", "-q", "--no-tags", "origin", pointe)
    return la()


def arrivee_non_prouvee(clone, commit, sid, essai):
    """Dit pourquoi une stratégie ne peut pas partir : son signal n'a pas d'épreuve « ne voit pas l'avenir » verte ; « » s'il l'a.

    ① RÔLE — Aucun calcul sur un signal qui pourrait lire le lendemain.
    ② CONTEXTE D'APPEL — ENCHAINER_LES_STRATEGIES.autoriser (un refus, la file continue) ; `jouer_sur_github`, avant le premier envoi,
      pour un lancement à la main.
    ③ ENTRÉE — `clone` : le clone privé ; `commit` : la version que GitHub joue ou jouera (la file : main au départ ; `jouer_sur_github` :
      la pointe de la branche de jeu, seule à porter le tableau vraiment joué) ; `sid`, `essai`.
    ④ CONDITIONS D'ENTRÉE — `clone` connaît `commit` ; « origin » joignable ; la fiche est au registre à ce commit.
    ⑤ SORTIE — UNE valeur : le motif, ou « ».
    [rend: 1]
    ⑥ TRAITEMENT — ① la fiche et son signal (module, fonction, réglages) à `commit` ; mal déclaré → motif · ② un réglage du signal que le tableau fait varier →
      motif : l'épreuve ne joue que les réglages de la fiche · ③ rapporter les résultats de l'épreuve EPREUVE_D_ARRIVEE, d'un seul
      tenant et en tranches · ④ du plus
      récent au plus ancien, garder le premier qui PARLE de ce signal : même code du signal à sa pointe jouée (modules d'aide compris), et une ligne pour ces
      réglages. REFUSÉ → motif, qui dit ce qui est prouvé et ce qui ne l'est pas ; de même sur une version introuvable
      (`version_connue` l'a demandée au dépôt). Un délai dépassé ou une panne n'est pas un refus : le précédent est regardé. Passé, mais par une
      épreuve dont le code a changé depuis (`code_de_l_epreuve`) → ne prouve rien. Passé d'un seul tenant, et l'épreuve entière verte → « ». Passé dans une tranche ALLÉE AU BOUT, et la
      tranche générale verte sur LA MÊME version jouée (son passage le plus récent) → « », même si cette tranche est rouge pour un
      AUTRE signal. Passé autrement → ne prouve rien, le précédent est regardé · ⑤ aucun → motif, avec ce qu'il faut envoyer ; une épreuve verte pour ces réglages, mais jouée sur une
      version effacée depuis, est dite : son code ne peut plus être comparé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge le disait lui-même (JUGE_DES_STRATEGIES, `SignalNomme.__call__` ⑨ ①) : un module ajouté puis joué avant la
      prochaine vérification n'avait pas été éprouvé ; le 31-12-2026, l'épreuve des règles du livre a fini vert APRÈS leur calcul.
      Les tranches (02-01-2027, DR-2) : 56 signaux d'un seul tenant dépassent le délai, et un seul signal en échec bloquait toutes
      les stratégies. Chaque signal tourne dans un processus à lui : l'échec d'un voisin ne dit rien de lui.
      Le refus sur une version effacée (superviseur R-759, 02-01-2027, § 3 ①) était ignoré en silence, et une preuve verte plus ancienne
      suffisait : rien ne dit que le code refusé n'est pas celui d'aujourd'hui.
    ⑨ CE QUI CLOCHE — ① Le juge, le lecteur des cours et les cours eux-mêmes peuvent avoir changé depuis l'épreuve : seul le code du signal est
      comparé. ② La certification de nuit joue la même épreuve, mais son résultat n'est pas lu ici. ③ Les limites de l'épreuve elle-même
      (son en-tête, ⑨) restent. ④ Une stratégie jouée sur la machine (exception écrite, A-1696) ne passe pas par ici.
      ⑤ Une générale rouge bloque toutes les stratégies éprouvées sur la même version : voulu, l'épreuve n'y a pas ses dents.
    ⑩ EFFET — ls-remote, puis fetch des branches de résultat de cette épreuve.
    ⑪ TERMINAISON — Rend, ou lève V.Impossible (relevé impossible, fiche absente) ; git borné.
    [sort: non]
    """
    import JUGE_DES_STRATEGIES as JS   # ici seulement : la lecture du signal d'une fiche vit là (R-708)

    def lecteur(version):
        """Rend la fonction qui lit un fichier à une version. ① RÔLE — Lire au commit, jamais au disque. ② CONTEXTE D'APPEL —
        `arrivee_non_prouvee`. ③ ENTRÉE — `version`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur. [rend: 1] ⑥ TRAITEMENT — git show.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — Une erreur de git se lit comme une absence. ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main. [sort: non]"""
        def lire(chemin):
            """Rend le texte, « » s'il n'y est pas. ① RÔLE à ⑪ TERMINAISON — voir `lecteur`. [rend: 1] [sort: non]"""
            r = T.LIVRER.git(clone, "show", "%s:%s" % (version, chemin))
            return r.stdout if r.returncode == 0 else ""
        return lire
    ici = lecteur(commit)
    fiches = [l for l in csv.DictReader(io.StringIO(ici(C.REGISTRE_DES_STRATEGIES))) if l["id"] == sid]
    if not fiches:
        raise V.Impossible("%s absente du registre à %s" % (sid, commit[:9]))
    module, fonction, texte = JS.declaration_du_signal(fiches[-1])
    manques = JS.manques_du_signal(fiches[-1])
    if manques:
        return "« ne voit pas l'avenir » non prouvé : signal mal déclaré dans la fiche (%s)" % " ; ".join(manques)
    reglages = json.dumps({} if texte.lower() in JS.VIDE else json.loads(texte), sort_keys=True)
    varies = [l["parametre"] for l in csv.DictReader(io.StringIO(ici(TABLEAU_VALIDE % (sid, essai)).lstrip("\ufeff")))
              if l["parametre"].startswith(PREPARER.PREFIXE_DU_SIGNAL) and l["jouable"] == "OUI"
              and len([v for v in l["valeurs_a_essayer"].split(";") if v.strip()]) > 1]
    if varies:
        return "« ne voit pas l'avenir » non prouvé : %s varie(nt), et l'épreuve ne joue que les réglages de la fiche" % ", ".join(varies)
    forme = T.forme_d_une_tranche()
    distantes = [l.split()[1] for l in git(clone, "ls-remote", "origin", "refs/heads/epreuves-longues/*/%s*" % EPREUVE_D_ARRIVEE).decode().splitlines()]
    tranche = {forme % (EPREUVE_D_ARRIVEE, k): k for k in range(T.CODES_D_UN_PAQUET)}   # code → k ; CODES_D_UN_PAQUET : le plus de tranches permis
    voulues = [r for r in distantes if r.count("/") == 4 and (r.rsplit("/", 1)[1] in tranche or r.rsplit("/", 1)[1] == EPREUVE_D_ARRIVEE)]
    if voulues:
        git(clone, "fetch", "-q", "--no-tags", "origin", *["+%s:%s" % (r, r.replace("refs/heads/", "refs/remotes/origin/", 1)) for r in voulues])
    rendus = sorted(((passage, code, rendu or {}) for code in {r.rsplit("/", 1)[1] for r in voulues}
                     for passage, rendu in T.RES.resultats_d_une_epreuve(clone, code, T.LIVRER.git)), key=lambda x: x[:2])
    generale = forme % (EPREUVE_D_ARRIVEE, TRANCHE_GENERALE)
    dents = {str(rendu.get("pointe_jouee")): rendu.get("code_de_sortie") for _p, code, rendu in rendus if code == generale}   # la plus récente l'emporte
    effacees, sans_dents, anciennes, sans_verdict = [], [], [], []
    attendu, debut = code_du_signal(ici, module, aides=True), "signal %s · %s · réglages %s · " % (module, fonction, reglages)
    epreuve = code_de_l_epreuve(ici, ici)
    for passage, code, rendu in reversed(rendus):
        if code == generale:
            continue
        sortie = [l.strip() for l in lecteur("refs/remotes/origin/epreuves-longues/%d/%s" % (passage, code))(
            "%s/%d/%s/SORTIE.txt" % (T.RES.DOSSIER_DES_RESULTATS, passage, code)).splitlines()]
        dits = [suite for l, suite in zip(sortie, sortie[1:]) if l.startswith(debut)]
        if not dits:
            continue
        pointe = str(rendu.get("pointe_jouee"))
        connue = version_connue(clone, pointe)
        if connue and code_du_signal(lecteur(pointe), module, aides=True) != attendu:
            continue
        refus = [d for d in dits if d.startswith("-> code 1 · REFUSÉ")]
        if refus:
            return ("« ne voit pas l'avenir » ROUGE pour ce signal (passage %d). PROUVÉ : l'épreuve a refusé ce signal, à ces réglages, %s. NON PROUVÉ : %s. "
                    "Une preuve verte plus ancienne ne suffit pas ; une preuve neuve, par l'épreuve %s (ses tranches), le débloque. Le refus : %s" % (
                        passage, "dans son code d'aujourd'hui" if connue else "sur la version %s, introuvable même après l'avoir demandée au dépôt" % pointe[:9],
                        ("qu'il lise l'avenir, si le refus ci-après ne le dit pas" if code_de_l_epreuve(ici, lecteur(pointe)) == epreuve else
                         "que l'épreuve d'aujourd'hui le refuse aussi : elle a changé depuis") if connue else "que ce code refusé soit celui d'aujourd'hui",
                        EPREUVE_D_ARRIVEE, refus[-1][:400]))
        if any(not d.startswith("-> code 0 · PASSE") for d in dits):
            sans_verdict.append((passage, dits[-1][:120]))     # un délai, une panne, un signal non jouable : ni refus ni preuve, le précédent est regardé
            continue
        if not connue:
            effacees += [passage] if rendu.get("code_de_sortie") == 0 else []
            continue
        if code_de_l_epreuve(ici, lecteur(pointe)) != epreuve:
            anciennes.append(passage)
            continue
        if code == EPREUVE_D_ARRIVEE:
            if rendu.get("code_de_sortie") == 0:
                return ""
        elif TRANCHES.allee_au_bout(sortie, tranche[code]):
            if dents.get(pointe) == 0:
                return ""
            sans_dents.append((passage, code, pointe))
    return ("« ne voit pas l'avenir » : aucune épreuve verte pour ce signal (%s, %s, %s), dans son code d'aujourd'hui ; envoyer l'épreuve %s "
            "(ses tranches), puis remettre la stratégie en file" % (module, fonction, reglages, EPREUVE_D_ARRIVEE)
            + (" — ce signal a passé (passage %d, %s), mais la tranche générale %s n'est pas verte sur la même version %s"
               % (sans_dents[0][0], sans_dents[0][1], generale, sans_dents[0][2][:9]) if sans_dents else "")
            + (" — une épreuve verte existe (passage %d), mais la version éprouvée n'existe plus : son code ne peut pas être comparé"
               % effacees[0] if effacees else "")
            + (" — une épreuve verte existe (passage %d), mais l'épreuve elle-même a changé depuis : elle ne contrôlait pas tout ce qu'elle contrôle "
               "aujourd'hui" % anciennes[0] if anciennes else "")
            + (" — l'essai du passage %d n'a pas rendu de verdict (%s) : %s" % (
                sans_verdict[0][0], "le juge ne peut pas jouer ce signal" if "NON JOUABLE" in sans_verdict[0][1] else "délai ou panne", sans_verdict[0][1])
               if sans_verdict else ""))


def ou_jouer(racine, clone=None, sid=None, essai=None):
    """Rend (où, raison) : « github », « local » ou « manque », et la raison en une ligne.

    ① RÔLE — Décider où ② se joue, d'après ce que la copie et l'enchaîneur permettent, jamais d'après une liste écrite
      ici.
    ② CONTEXTE D'APPEL — `executer`, une fois, avant la première tranche à jouer.
    ③ ENTRÉE — `racine` : la copie ; `clone` : le clone privé donné par --sur-github= (absolu), ou None. Lu : la
      famille FAMILLE_GENERIQUE dans la table de la COPIE (T.famille, qui charge le fabricant de la copie) ; la garde
      de l'enchaîneur (E.motif_hors_github sur os.environ) ; `sid`, `essai` : ce que l'accord hors GitHub doit nommer (A-1696).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : « github », « local » ou « manque » ; la raison en une ligne. Exemple réel de raison
      « manque » sans clone : « ② NE SE JOUE PAS ICI : … l'enchaîneur refuserait l'étape jouer … ».
    [rend: 2]
    ⑥ TRAITEMENT — ① clone donné : la famille lue dans la table de la copie ; lue ET son premier argument est
      D.COMMANDE_GENERIQUE → « github » ; absente, fabricant illisible (ValueError, OSError) ou autre commande →
      « manque », qui nomme la famille et ce qu'elle joue (N3 du superviseur R-759 du 20-12-2026 : une entrée MoulGen
      qui jouerait une autre commande ne lirait pas STRATEGIE_A_JOUER.json) · ② sans clone : la garde de
      l'enchaîneur ne refuse pas « jouer » (machine de GitHub, ou accord hors GitHub au BACKLOG officiel, A-1696) →
      « local » ; sinon « manque », qui dit les deux façons d'avancer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1559 (Jean-Luc, 19-12-2026 à 22h22) : ② sur GitHub d'une seule commande. L'ancien message
      « le circuit moulinette est à créer » était FAUX depuis le transport des tranches (A-1120) ; l'ancien repli
      « local » était refusé par l'enchaîneur (garde E3-SUR-GITHUB du lot P, 03-12-2026) sauf exception dite.
    ⑨ CE QUI CLOCHE — ① La garde est lue par l'environnement de CE processus ; l'enchaîneur lancé hérite du même
      environnement (E.lancer), donc la décision est la même — non éprouvé contre un environnement modifié entre les
      deux. ② Le chargement du fabricant de la copie exécute son code de tête (⑨ de T.fabricant).
    ⑩ EFFET — Charge le fabricant de la copie ; la garde affiche la ligne de l'exception dite, s'il y en a une.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    if clone:
        try:
            n_table, arguments, _codes = T.famille(racine, FAMILLE_GENERIQUE)
        except (ValueError, OSError) as e:
            return "manque", ("② NE SE JOUE PAS SUR GITHUB : la table des épreuves de la copie ne porte pas la famille "
                              "%s (%s) — la copie doit venir d'un main qui la porte" % (FAMILLE_GENERIQUE, e))
        if not arguments or arguments[0] != D.COMMANDE_GENERIQUE:
            return "manque", ("② NE SE JOUE PAS SUR GITHUB : la famille %s de la table de la copie joue %r, pas la "
                              "commande générique « %s » — elle ne lirait pas le fichier de la stratégie à jouer"
                              % (FAMILLE_GENERIQUE, (arguments or [None])[0], D.COMMANDE_GENERIQUE))
        return "github", ("② SUR GITHUB : famille %s de la table de la copie (%d tranches au plus), clone %s"
                          % (FAMILLE_GENERIQUE, n_table, clone))
    hors = E.motif_hors_github(E.ETAPE_DE_CALCUL, os.environ, sid, essai)
    if not hors:
        return "local", ("② EN LOCAL, tranche après tranche : l'enchaîneur le permet ici (machine de GitHub, ou "
                         "accord hors GitHub de Jean-Luc, A-835, A-1696)")
    return "manque", ("② NE SE JOUE PAS ICI : aucun clone donné (%s<clone privé entier>, pour la famille %s) et "
                      "l'enchaîneur refuserait l'étape jouer hors GitHub — %s" % (SUR_GITHUB, FAMILLE_GENERIQUE,
                                                                                  " ".join(hors)))


def git(clone, *args, entree=None, env=None):
    """Lance une commande git dans le clone ; rend sa sortie (octets) ; lève V.Impossible si le code n'est pas 0.

    ① RÔLE — Un seul geste git, borné, dont l'échec n'est jamais lu comme un succès.
    ② CONTEXTE D'APPEL — `differences`, `ecrire_un_blob`, `poser_la_branche_de_jeu`, `clone_propre`.
    ③ ENTRÉE — `clone` : le clone privé ; `args` : la commande sans « git » ; `entree` : des octets pour l'entrée
      standard, ou None ; `env` : des variables ajoutées, ou None. Exemple : git(clone, "ls-remote", "origin", "x").
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la sortie standard, en octets.
    [rend: 1]
    ⑥ TRAITEMENT — subprocess.run(["git", "-C", clone, …]) borné par DELAI_GIT ; code ≠ 0 → V.Impossible avec la
      commande et les 300 premiers caractères de l'erreur.
    ⑦ UNITÉ — secondes (DELAI_GIT).
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0.
    ⑨ CE QUI CLOCHE — L'erreur de git est recopiée telle quelle dans le message (un jeton dans une adresse distante
      y paraîtrait : les adresses du clone sont celles de git, jamais posées ici).
    ⑩ EFFET — Celui de la commande.
    ⑪ TERMINAISON — Rend la main, ou lève (subprocess.TimeoutExpired au délai : `main` ne la convertit pas — elle
      sort en trace, code non nul).
    [sort: non]
    """
    p = subprocess.run(["git", "-C", clone] + list(args), input=entree, capture_output=True, timeout=DELAI_GIT,
                       env=dict(os.environ, **(env or {})))
    if p.returncode != 0:
        raise V.Impossible("git %s : code %d — %s" % (" ".join(args[:3]), p.returncode,
                                                       p.stderr.decode("utf-8", "replace")[:300]))
    return p.stdout


def blob_de(octets):
    """Rend l'identifiant git (sha1 hexadécimal) d'un fichier de ces octets, calculé sans git.

    ① RÔLE — Comparer un fichier de la copie à un fichier d'une version du dépôt sans écrire dans le dépôt.
    ② CONTEXTE D'APPEL — `differences`, `poser_la_branche_de_jeu`.
    ③ ENTRÉE — `octets`. Exemple : b"" → « e69de29bb2d1d6434b8b29ae775ad8c2e48c5391 ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 40 caractères hexadécimaux.
    [rend: 1]
    ⑥ TRAITEMENT — sha1 de « blob <taille>\\0 » suivi des octets : la définition de git.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `git hash-object` par fichier coûterait un processus par fichier sur une copie de 800 Mo.
    ⑨ CE QUI CLOCHE — Dépôt en sha1 supposé (le dépôt privé l'est) ; un dépôt sha256 donnerait des différences
      partout : la branche porterait alors toute la copie — visible dans la liste des fichiers posés de l'état.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    return hashlib.sha1(b"blob %d\0" % len(octets) + octets).hexdigest()


def differences(clone, copie, ref):
    """Rend {chemin : (mode, blob, sha256)} des fichiers de la copie qui diffèrent de la version `ref` du clone.

    ① RÔLE — Trouver les fichiers d'entrée que la branche de jeu doit porter : ceux que la copie a et que la version
      de départ n'a pas, ou n'a pas à l'octet près.
    ② CONTEXTE D'APPEL — `poser_la_branche_de_jeu` (contre origin/main, puis contre une branche de jeu existante).
    ③ ENTRÉE — `clone` ; `copie` : sans .git ; `ref` : une référence du clone. Exemple :
      « refs/remotes/origin/main ».
    ④ CONDITIONS D'ENTRÉE — `ref` existe dans le clone.
    ⑤ SORTIE — UN dictionnaire, chemins relatifs à « / » ; mode « 100644 » ou « 100755 » (celui de `ref` si le
      fichier y est) ; blob : `blob_de` ; sha256 : des mêmes octets.
    [rend: 1]
    ⑥ TRAITEMENT — ① `git ls-tree -r -z ref` · ② parcours de la copie : un dossier qui porte le journal d'une chaîne
      (V.JOURNAL) est écarté EN ENTIER (sorties de ⓪ ① ②, refaites par chaque machine), les liens symboliques et les
      fichiers non réguliers aussi · ③ un fichier absent de `ref` ou d'un autre blob est gardé · ④ parmi les gardés
      absents de `ref`, ceux que le dépôt ignore (`git check-ignore`, règles du clone) sont écartés.
    ⑦ UNITÉ — octets.
    ⑧ POURQUOI — Une propriété, jamais une liste de fichiers (« réparer par une propriété ») : TOUTE différence est
      rendue ; `poser_la_branche_de_jeu` refuse celles qui ne sont pas de ce lancement (B3-bis, 20-12-2026).
    ⑨ CE QUI CLOCHE — ① Un fichier de `ref` ABSENT de la copie n'est pas retiré de la branche : la machine l'aura, le
      centre non. ② Les règles d'ignorance sont celles de l'arbre du clone, pas de `ref`. ③ Toute la copie est lue
      (environ 800 Mo pour une vraie copie, REPRISE).
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible (git) ou OSError.
    [sort: non]
    """
    connus = {}
    for ligne in git(clone, "ls-tree", "-r", "-z", ref).split(b"\0"):
        if ligne:
            tete, chemin = ligne.split(b"\t", 1)
            mode, _type, blob = tete.decode().split(" ")
            connus[chemin.decode("utf-8")] = (mode, blob)
    gardes = {}
    for dossier, sous, fichiers in os.walk(copie):
        sous[:] = sorted(d for d in sous if not os.path.isfile(os.path.join(dossier, d, V.JOURNAL))
                         and not os.path.islink(os.path.join(dossier, d)))
        for f in sorted(fichiers):
            plein = os.path.join(dossier, f)
            if os.path.islink(plein) or not os.path.isfile(plein):
                continue
            rel = os.path.relpath(plein, copie).replace(os.sep, "/")
            with open(plein, "rb") as fh:
                octets = fh.read()
            blob = blob_de(octets)
            if rel in connus and connus[rel][1] == blob:
                continue
            mode = connus[rel][0] if rel in connus else ("100755" if os.access(plein, os.X_OK) else "100644")
            gardes[rel] = (mode, blob, hashlib.sha256(octets).hexdigest())
    neufs = [c for c in gardes if c not in connus]
    if neufs:
        p = subprocess.run(["git", "-C", clone, "check-ignore", "--stdin", "-z", "--no-index"],
                           input="\0".join(neufs).encode("utf-8") + b"\0", capture_output=True, timeout=DELAI_GIT)
        if p.returncode not in (0, 1):   # 1 : aucun chemin ignoré (git check-ignore)
            raise V.Impossible("git check-ignore : code %d" % p.returncode)
        for c in p.stdout.decode("utf-8").split("\0"):
            gardes.pop(c, None)
    return gardes


def ecrire_un_blob(clone, octets):
    """Écrit les octets comme objet du clone ; rend l'identifiant que git leur donne.

    ① RÔLE — Mettre un fichier de la copie dans le dépôt, tel quel.
    ② CONTEXTE D'APPEL — `poser_la_branche_de_jeu`.
    ③ ENTRÉE — `clone` ; `octets`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'identifiant (40 caractères).
    [rend: 1]
    ⑥ TRAITEMENT — `git hash-object -w --stdin --no-filters` (aucune conversion de fin de ligne).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une fonction à part : l'épreuve G7 la remplace par une écriture qui change un octet, et le lanceur
      doit refuser AVANT la poussée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ajoute un objet au clone (sans référence tant que rien ne le commite).
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible.
    [sort: non]
    """
    return git(clone, "hash-object", "-w", "--stdin", "--no-filters", entree=octets).decode().strip()


def clone_propre(clone):
    """Rend [] si le clone est un dépôt git sans arbre sale, sinon [une phrase].

    ① RÔLE — Le geste 1 de la conception (A-1559) : partir d'un clone entier et propre.
    ② CONTEXTE D'APPEL — `main`, sous --sur-github=.
    ③ ENTRÉE — `clone` (absolu).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE liste.
    [rend: 1]
    ⑥ TRAITEMENT — pas de .git → motif ; `git status --porcelain` non vide → motif ; une remote « origin » exigée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — ENVOYER part d'un clone entier (son ④) ; A-861 : la moulinette ne tourne jamais dans le dépôt.
    ⑨ CE QUI CLOCHE — « entier » (non superficiel) n'est pas contrôlé ici : ENVOYER le contrôle.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible (git).
    [sort: non]
    """
    if not os.path.lexists(os.path.join(clone, ".git")):
        return ["%s n'est pas un clone git" % clone]
    m = []
    if git(clone, "status", "--porcelain").strip():
        m.append("le clone %s a un arbre sale (git status) — à remettre propre avant d'envoyer" % clone)
    if b"origin" not in git(clone, "remote").split():
        m.append("le clone %s n'a pas de dépôt distant « origin »" % clone)
    return m


def fichiers_de_ce_lancement(sid, essai):
    """Rend l'ensemble des chemins (relatifs, « / ») que la branche de jeu de <sid> <essai> a le droit de porter.

    ① RÔLE — Dire, par une propriété, ce que ce lancement écrit ou lit comme données propres : le fichier de la
      stratégie à jouer et le tableau validé (superviseur R-759 du 20-12-2026, B3-bis).
    ② CONTEXTE D'APPEL — `poser_la_branche_de_jeu` (branche neuve et reprise).
    ③ ENTRÉE — `sid`, `essai`. Exemple : IND-001-RETEST E01 → {« donnees/combinatoires/STRATEGIE_A_JOUER.json »,
      « donnees/combinatoires/VARIABLES_DE_DECLINAISON_IND-001-RETEST_E01.csv »}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de deux chemins.
    [rend: 1]
    ⑥ TRAITEMENT — FICHIER_A_JOUER (lu au contrat, C.STRATEGIE_A_JOUER) et TABLEAU_VALIDE % (sid, essai).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — B3-bis : tests/LANCEMENT_DES_EPREUVES.json, une DONNÉE, porte la commande que chaque machine lance ;
      elle passait la garde « rien qui s'exécute ». Ne laisser voyager que les fichiers de CE lancement ferme toute
      donnée lue comme une suite d'ordres, sans liste de fichiers dangereux à tenir. Si l'on renomme un de ces deux
      fichiers, le contrôle suit : il lit les mêmes noms que ceux que le lanceur écrit et lit.
    ⑨ CE QUI CLOCHE — Le chemin du tableau validé est recopié de l'enchaîneur (⑨ ① de l'en-tête).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    return {FICHIER_A_JOUER, TABLEAU_VALIDE % (sid, essai)}


def ce_qui_s_execute(clone, avant, apres):
    """Rend les chemins qui s'exécutent parmi ceux qui changent de `avant` à `apres` (vide : seules des données).

    ① RÔLE — Que la branche de jeu ne porte QUE des données : le code joué par les machines et le centre est celui
      d'origin/main, relu et fusionné (superviseur R-759 du 20-12-2026, B3).
    ② CONTEXTE D'APPEL — `poser_la_branche_de_jeu` : avant le commit d'une branche neuve (origin/main → l'arbre),
      et avant la reprise d'une branche existante (sa base commune avec origin/main → sa pointe).
    ③ ENTRÉE — `clone` ; `avant`, `apres` : deux commits ou arbres du clone. Exemple : (origin/main, l'arbre de la
      branche de jeu).
    ④ CONDITIONS D'ENTRÉE — Les deux sont connus du clone.
    ⑤ SORTIE — UNE valeur : la liste des chemins.
    [rend: 1]
    ⑥ TRAITEMENT — Les deux fonctions d'INSTALLER, jamais recopiées (R-708) : ① INSTALLER.code_entre(clone, avant,
      apres, ecrits_sur_main=False) rend les chemins changés qui ne sont pas des notes tolérées (echanges/, archives/,
      registre des travaux) — c'est-à-dire, pour une branche de jeu, TOUT fichier de données aussi ; ② parmi eux, seuls
      ceux qu'INSTALLER.est_executable dit être du code (la propriété (b) que code_entre applique aussi aux notes) :
      extension exécutable, registre des stratégies (cac40_strategies.csv : le juge exécute le module qu'une fiche
      nomme), fiche de stratégie, bit exécutable ou lien, « #! » en tête, ou illisible aux deux bouts. Une différence
      illisible (INSTALLER lève Arret) → Refus. Exemple réel (épreuve G7x) : programmes/x.py ajouté → rendu ;
      donnees/combinatoires/VARIABLES_DE_DECLINAISON_<S>_<E>.csv et STRATEGIE_A_JOUER.json → non rendus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — B3 : `differences` gardait programmes/x.py modifié dans la copie, poussé puis joué sans relecture
      R-731 ; `meme_pointe` et `rassembler` ne comparent jamais le fait que le code a été relu. code_entre SEUL
      refuserait toute donnée (mesuré le 20-12-2026 : les cas G7, G8b, G9 tombaient sur VARIABLES_…csv et
      STRATEGIE_A_JOUER.json) : la branche de jeu n'existe que pour porter des données.
    ⑨ CE QUI CLOCHE — ① Le registre des stratégies compte comme CODE : une stratégie dont la ligne n'est pas sur
      origin/main ne se lance pas sur GitHub ; sa ligne doit y être fusionnée d'abord (conséquence de B3, à dire à
      Jean-Luc). ② Les limites d'`INSTALLER.est_executable` valent ici (extensions énumérées : un .json n'est pas
      compté comme code). ③ Les tolérances d'INSTALLER (notes sous echanges/) voyagent avec lui.
    ⑩ EFFET — Lance git en lecture (par INSTALLER) ; charge INSTALLER à la demande.
    ⑪ TERMINAISON — Rend la main, ou lève Refus. Un de mes appels peut-il ne pas revenir ? Non : chaque git est borné
      (600 s, LIVRER.git).
    [sort: non]
    """
    import INSTALLER as I   # chargé à la demande, comme TRANSPORTER.meme_pointe
    try:
        return [c for c in I.code_entre(clone, avant, apres, ecrits_sur_main=False)
                if I.est_executable(clone, avant, apres, c)]
    except I.L.Arret as e:
        raise Refus("ce qui s'exécute sur la branche de jeu n'a pas pu être lu (%s) — rien n'est poussé" % e)


def poser_la_branche_de_jeu(clone, copie, sid, essai, etat):
    """Pose et pousse la branche de jeu ; rend (branche, pointe, [fichiers posés], reprise).

    ① RÔLE — Le geste 5 de la conception (A-1559) : que GitHub reçoive EXACTEMENT les fichiers d'entrée de la copie.
    ② CONTEXTE D'APPEL — `jouer_sur_github`, avant tout envoi.
    ③ ENTRÉE — `clone` : le clone privé ; `copie` : la copie sans .git, ⓪ ① faits, STRATEGIE_A_JOUER.json écrit ;
      `sid`, `essai` ; `etat` : le dictionnaire d'état du lanceur (relu de ETAT_DU_LANCEUR.json à la relance), dont
      la clé BASE_DES_TRANCHES dit, s'il y en a une, le main (sha de 40 caractères) sur lequel les tranches de cette
      chaîne se jouent. Exemple réel : IND-001-RETEST E01 → branche « travail-jouer-IND-001-RETEST-E01-tranches ».
    ④ CONDITIONS D'ENTRÉE — `clone_propre(clone)` est vide. L'appelant écrit `etat` (`ecrire_l_etat`) AVANT le premier
      envoi : sinon la base inscrite ici ne survit pas à une relance.
    ⑤ SORTIE — QUATRE valeurs : le nom de la branche (celui de BRANCHE_DE_JEU, ou, si main a avancé depuis elle, le
      nom neuf « travail-jouer-<S>-<E>-<9 premiers caractères du main courant>-tranches ») ; sa pointe relue au dépôt
      distant ; la liste des fichiers posés (vide en reprise) ; vrai si la branche existait déjà et a été reprise
      telle quelle.
    [rend: 4]
    ⑥ TRAITEMENT — ① nom de branche, refusé s'il ne répond pas au motif des versions du fabricant
      (F.MOTIF_DE_VERSION) · ② `git fetch -q origin` ; `base` = origin/main · ②bis LA BASE DES TRANCHES (B1 du
      superviseur R-759 du 20-12-2026, réparé par la propriété) : si le journal de la chaîne de la copie (`V.dossier`,
      lu par `V.temoins`) porte au moins un témoin de tranche (forme D.TEMOIN_DE_TRANCHE, « 2-tranche-k ») ET que
      `etat[BASE_DES_TRANCHES]` est absente ou n'est pas `base` → Refus « mêlerait deux codes », rien n'est poussé, le
      message dit de repartir d'une chaîne neuve — QUE L'ANCIENNE BRANCHE DE JEU EXISTE OU NON au dépôt distant ;
      base inscrite = `base` → la suite, reprise permise · ③ la branche existe au dépôt distant
      et sa base commune avec origin/main n'est PAS `base` (main a avancé depuis, RJ-3 du RELU Cowork du
      20-12-2026) : elle est laissée telle quelle ; une ligne « MAIN A AVANCÉ … » l'affiche, et le jeu passe sur le
      nom neuf du ⑤ ; celui-ci existe aussi et n'est pas sur `base` → Refus · ④ la branche retenue existe : depuis `base`,
      elle ne doit porter QUE des fichiers de `fichiers_de_ce_lancement` (`git diff --name-only`, liste affichée) puis
      rien qui s'exécute (`ce_qui_s_execute`, second filet) → sinon Refus ; puis UNE lecture de la copie contre elle
      (`differences`) : un fichier de ce lancement différent → Refus « ses fichiers de ce lancement diffèrent » ; un
      autre fichier différent (la copie n'est plus celle d'origin/main) → Refus « refaire la copie depuis
      origin/main » ; aucun → reprise, rien n'est poussé (rien ne se supprime sans validation) · ⑤ sinon : `differences` contre origin/main ; un fichier hors de
      `fichiers_de_ce_lancement` → liste affichée, Refus, rien n'est poussé (B3-bis du superviseur R-759 du
      20-12-2026) ; chaque fichier écrit par
      `ecrire_un_blob` ; un index temporaire (origin/main + ces fichiers), un arbre ; `ce_qui_s_execute(origin/main,
      arbre)` non vide → Refus, rien n'est poussé (B3, second filet) ; puis, AVANT le commit,
      pour chaque fichier posé : le
      blob de l'arbre, les octets relus dans le dépôt (sha256) et les octets relus dans la copie (sha256) doivent tous
      être ceux de la lecture → sinon Refus, rien n'est poussé (UN seul contrôle, à un seul endroit : un contrôle
      doublé ne se sabote pas, l'épreuve G7 ne pourrait pas montrer qu'il mord) ·
      ⑥ commit (parent origin/main) ; la liste des fichiers posés AFFICHÉE ; `git push` SANS force, pointe relue par
      `git ls-remote` : différente → Impossible · ⑦ sur les deux sorties sans refus (reprise du ④, poussée du ⑥) :
      `etat[BASE_DES_TRANCHES]` = `base` (sha de 40 caractères), écrit dans le dictionnaire seulement.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — GitHub ne reçoit que la pointe de la branche (conception §1) ; une machine qui jouerait d'autres
      octets que le centre produirait des tranches refusées au rassemblement (témoins comparés), au mieux, ou un
      verdict faux. La comparaison est faite AVANT la poussée : après, la branche ne se retire plus sans Jean-Luc.
    ⑨ CE QUI CLOCHE — ⑨ de `differences`. Les objets écrits avant un refus restent dans le clone, sans référence
      (git les efface à son nettoyage). La branche de jeu n'est jamais supprimée ici (directive ⑩) : chaque avancée
      de main entre deux relances laisse une branche de jeu de plus au dépôt privé ; leur ménage revient à Jean-Luc.
      La base inscrite vaut pour TOUTE la chaîne, pas tranche par tranche : elle suppose que chaque témoin de tranche
      présent vient d'un envoi fait après l'inscription. Une chaîne dont les tranches ont été jouées EN LOCAL, ou
      lancée sur GitHub avant que cette inscription existe (20-12-2026), n'a pas de base inscrite : avec un témoin de
      tranche, elle est REFUSÉE au passage par GitHub, même si main n'a pas bougé (échec fermé ; une chaîne neuve
      la rejoue entière). Si `etat` est perdu (fichier d'état effacé à la main) avec des témoins présents : refus,
      pour la même raison. La présence du témoin seule est lue, pas son fichier (⑨ de `tranches_manquantes`).
      `D.TEMOIN_DE_TRANCHE.split("%d")` suppose un seul « %d » dans la forme : sinon ValueError non rattrapée. Le nom neuf prend 9 caractères du main : une
      collision de préfixe ferait refuser (③), jamais jouer sur un autre main.
    ⑩ EFFET — Écrit des objets dans le clone ; affiche la liste posée ; pousse une branche au dépôt privé.
    ⑪ TERMINAISON — Rend la main, ou lève Refus, V.Impossible (aussi sur un journal de chaîne illisible, par
      V.temoins), ValueError (forme du témoin sans un seul « %d ») ; chaque git est borné.
    [sort: non]
    """
    import FABRIQUER_LE_CIRCUIT_PUBLIC as F
    branche = BRANCHE_DE_JEU % (sid, essai)
    if not re.match(F.MOTIF_DE_VERSION, branche):
        raise Refus("nom de branche de jeu %r hors du motif des versions %s" % (branche, F.MOTIF_DE_VERSION))
    git(clone, "fetch", "-q", "origin")
    base = git(clone, "rev-parse", "refs/remotes/origin/main").decode().strip()
    # DEUX CODES DANS UNE CHAÎNE, REFUSÉ (B1 du superviseur R-759 du 20-12-2026, réparé par la PROPRIÉTÉ et non par
    # le chemin) : un témoin de tranche au journal a été joué sur la base inscrite dans l'état ; si elle manque ou
    # n'est pas le main courant, la reprise ne rejouerait que les tranches SANS témoin (`tranches_manquantes`) et le
    # rassemblement réunirait deux codes. Que l'ancienne branche de jeu existe encore au distant ne change rien.
    # La forme du témoin vient de DECOUPER (R-708).
    avant, apres = D.TEMOIN_DE_TRANCHE.split("%d")
    deja = sorted(t for t in V.temoins(V.dossier(copie, sid, essai)) if t.startswith(avant) and
                  t.endswith(apres) and t[len(avant):len(t) - len(apres)].isdigit())
    inscrite = etat.get(BASE_DES_TRANCHES)
    if deja and inscrite != base:
        raise Refus("la chaîne %s porte déjà %d témoin(s) de tranche (%s), joués sur %s, et le main courant est %s : "
                    "les rejoindre aux tranches du main courant mêlerait deux codes — rien n'est poussé ni envoyé. "
                    "À faire : repartir d'une chaîne neuve (nouvelle copie depuis origin/main, sans ce dossier de "
                    "chaîne) ; rien n'est effacé sans Jean-Luc, ni la chaîne ni la branche"
                    % (os.path.basename(V.dossier(copie, sid, essai)), len(deja), ", ".join(deja[:5]),
                       ("la base %s" % inscrite[:9]) if inscrite else
                       "une base non inscrite (tranches locales, ou jouées avant l'inscription de la base)",
                       base[:9]))
    distante = git(clone, "ls-remote", "origin", "refs/heads/" + branche).split()
    if distante:
        depart = git(clone, "merge-base", "refs/remotes/origin/main", "refs/remotes/origin/" + branche).decode().strip()
        if depart != base:
            # MAIN A AVANCÉ depuis la branche de jeu (RJ-3 du RELU Cowork du 20-12-2026) : ses machines joueraient
            # l'ANCIEN code. Elle reste telle quelle (rien ne se supprime ni ne se déplace sans Jean-Luc) ; le jeu passe
            # sur une branche NEUVE, nommée par le main courant, posée sur lui. Le nom garde le préfixe et le suffixe
            # du motif des branches de jeu (ALIMENTER_GITHUB.branche_de_jeu les écarte toujours).
            ancienne = branche
            branche = BRANCHE_DE_JEU % (sid, "%s-%s" % (essai, base[:9]))
            print("MAIN A AVANCÉ depuis la branche de jeu %s (base %s, main %s) : elle reste telle quelle (rien ne se "
                  "supprime sans Jean-Luc) ; le jeu passe sur %s, posée sur le main courant"
                  % (ancienne, depart[:9], base[:9], branche), flush=True)
            distante = git(clone, "ls-remote", "origin", "refs/heads/" + branche).split()
            if distante:
                depart = git(clone, "merge-base", "refs/remotes/origin/main",
                             "refs/remotes/origin/" + branche).decode().strip()
                if depart != base:
                    raise Refus("la branche de jeu %s n'est pas posée sur le main courant %s (base %s) — rien n'est "
                                "poussé ; elle ne se supprime pas sans Jean-Luc" % (branche, base[:9], depart[:9]))
    if distante:
        portes = [c.decode("utf-8") for c in git(clone, "diff", "--name-only", "-z", "--no-renames", depart,
                                                    "refs/remotes/origin/" + branche).split(b"\0") if c]
        hors = sorted(set(portes) - fichiers_de_ce_lancement(sid, essai))
        if hors:
            print("BRANCHE DE JEU %s EXISTANTE : fichier(s) hors de ce lancement : %s" % (branche, " · ".join(hors)))
            raise Refus("la branche de jeu %s existante porte, depuis origin/main, %d fichier(s) qui ne sont pas ceux de "
                        "ce lancement (%s) — seuls %s voyagent (B3-bis) ; rien n'est envoyé ; elle ne se supprime pas "
                        "sans Jean-Luc" % (branche, len(hors), ", ".join(hors),
                                           " et ".join(sorted(fichiers_de_ce_lancement(sid, essai)))))
        code = ce_qui_s_execute(clone, depart, "refs/remotes/origin/" + branche)
        if code:
            raise Refus("la branche de jeu %s existante porte du code qui s'exécute (%s) — seules des données "
                        "voyagent ; rien n'est envoyé" % (branche, ", ".join(sorted(code)[:5])))
        # LA COMPARAISON DE LA REPRISE (RJ-3) : la branche est sur le main courant et ne porte que les fichiers de ce
        # lancement ; une seule lecture de la copie contre elle, partagée en deux motifs distincts.
        ecarts = differences(clone, copie, "refs/remotes/origin/" + branche)
        a_moi = sorted(c for c in ecarts if c in fichiers_de_ce_lancement(sid, essai))
        if a_moi:
            raise Refus("la branche de jeu %s existe déjà et ses fichiers de ce lancement diffèrent de la copie (%s) — "
                        "rien n'est poussé ; elle ne se supprime pas sans Jean-Luc" % (branche, ", ".join(a_moi)))
        sale = sorted(set(ecarts) - fichiers_de_ce_lancement(sid, essai))
        if sale:
            raise Refus("la copie diffère d'origin/main %s par %d fichier(s) qui ne sont pas ceux de ce lancement (%s) "
                        "— rien n'est envoyé sur la branche de jeu %s ; refaire la copie depuis origin/main"
                        % (base[:9], len(sale), ", ".join(sale[:5]), branche))
        print("BRANCHE DE JEU REPRISE : %s, pointe %s — rien n'est posé" % (branche, distante[0].decode()[:9]))
        etat[BASE_DES_TRANCHES] = base
        return branche, distante[0].decode(), [], True
    poses = differences(clone, copie, base)
    # SEULS LES FICHIERS DE CE LANCEMENT (B3-bis du superviseur R-759 du 20-12-2026) : toute autre différence de la copie
    # avec origin/main — code, table des épreuves, registre, n'importe quelle donnée — est refusée avant la poussée.
    hors = sorted(set(poses) - fichiers_de_ce_lancement(sid, essai))
    if hors:
        print("COPIE ≠ origin/main HORS DE CE LANCEMENT (%d) : %s" % (len(hors), " · ".join(hors)), flush=True)
        raise Refus("la copie diffère d'origin/main par %d fichier(s) qui ne sont pas ceux de ce lancement (%s) — seuls "
                    "%s voyagent sur la branche de jeu (B3-bis) ; rien n'est poussé ; refaire la copie depuis "
                    "origin/main" % (len(hors), ", ".join(hors), " et ".join(sorted(fichiers_de_ce_lancement(sid, essai)))))
    index = tempfile.mktemp(prefix="index_de_jeu_", dir=os.path.join(clone, ".git"))
    env = {"GIT_INDEX_FILE": index}
    try:
        git(clone, "read-tree", base, env=env)
        lignes = []
        for chemin, (mode, blob, _s) in sorted(poses.items()):
            with open(os.path.join(copie, chemin), "rb") as fh:
                ecrit = ecrire_un_blob(clone, fh.read())
            lignes.append("%s %s\t%s" % (mode, ecrit, chemin))
        git(clone, "update-index", "--add", "--index-info", entree=("\n".join(lignes) + "\n").encode("utf-8"),
            env=env)
        arbre = git(clone, "write-tree", env=env).decode().strip()
    finally:
        if os.path.exists(index):
            os.remove(index)
    # SECOND FILET (B3) : même parmi les fichiers de ce lancement, rien qui s'exécute au sens d'INSTALLER
    code = ce_qui_s_execute(clone, base, arbre)
    if code:
        raise Refus("fichier(s) qui s'exécute(nt) dans la copie, différent(s) d'origin/main : %s — seules des données "
                    "voyagent sur la branche de jeu (le code joué est celui d'origin/main, relu) ; rien n'est poussé"
                    % ", ".join(sorted(code)))
    # LES EMPREINTES, AVANT LE COMMIT : l'arbre, le dépôt et la copie disent les mêmes octets que la lecture
    for chemin, (_mode, blob, empreinte) in sorted(poses.items()):
        dans_l_arbre = git(clone, "rev-parse", "%s:%s" % (arbre, chemin)).decode().strip()
        octets_depot = git(clone, "cat-file", "blob", dans_l_arbre)
        with open(os.path.join(copie, chemin), "rb") as fh:
            octets_copie = fh.read()
        if dans_l_arbre != blob or hashlib.sha256(octets_depot).hexdigest() != empreinte or \
                hashlib.sha256(octets_copie).hexdigest() != empreinte:
            raise Refus("%s : empreintes différentes entre la copie et la branche de jeu — rien n'est poussé" % chemin)
    message = ("Branche de jeu %s %s : %d fichier(s) d'entrée de la copie posés sur origin/main %s (A-1559). "
               "Simulation uniquement." % (sid, essai, len(poses), base[:9]))
    pointe = git(clone, "commit-tree", arbre, "-p", base, "-m", message).decode().strip()
    print("FICHIERS POSÉS SUR %s (%d, données seulement), AVANT LA POUSSÉE : %s"
          % (branche, len(poses), " · ".join(sorted(poses)) or "aucun"), flush=True)
    git(clone, "push", "-q", "origin", "%s:refs/heads/%s" % (pointe, branche))
    relue = git(clone, "ls-remote", "origin", "refs/heads/" + branche).split()
    if not relue or relue[0].decode() != pointe:
        raise V.Impossible("pointe de %s relue %r au lieu de %s" % (branche, relue[:1], pointe[:12]))
    etat[BASE_DES_TRANCHES] = base
    return branche, pointe, sorted(poses), False


def compter_les_versions(ch):
    """Rend le nombre de versions de la combinatoire ① de la chaîne.

    ① RÔLE — Le nombre de versions que les tranches se partagent.
    ② CONTEXTE D'APPEL — `nombre_de_tranches`.
    ③ ENTRÉE — `ch` : le dossier de la chaîne, témoin « 1-decliner » au journal.
    ④ CONDITIONS D'ENTRÉE — ① fait.
    ⑤ SORTIE — UNE valeur : un entier.
    [rend: 1]
    ⑥ TRAITEMENT — les lignes de csv.DictReader du fichier du témoin, lu en « utf-8-sig » : la lecture de
      JOUER_LES_VERSIONS.main (« versions = list(csv.DictReader(open(f_comb, encoding="utf-8-sig"))) »).
    ⑦ UNITÉ — versions.
    ⑧ POURQUOI — Le découpage de JOUER (`tranche`) coupe CETTE liste.
    ⑨ CE QUI CLOCHE — La lecture est recopiée de JOUER (une ligne) : aucune fonction ne la porte là-bas.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève OSError, KeyError (témoin absent).
    [sort: non]
    """
    with open(os.path.join(ch, V.temoins(ch)[E.FAITE["decliner"]][0]), encoding="utf-8-sig") as fh:
        return len(list(csv.DictReader(fh)))


class TropDeVersions(Exception):
    """La stratégie ne tient pas dans la famille MoulGen sous le budget d'une tranche ; `executer` rend 2.

    ① RÔLE — Porter le refus « trop de versions » de `nombre_de_tranches` jusqu'à `executer` (code 2, demandé par le
      superviseur R-759 du 20-12-2026, B1-bis).
    ② CONTEXTE D'APPEL — Levée par `nombre_de_tranches` ; attrapée par `executer`.
    ③ ENTRÉE — Une phrase. Exemple : « 5 000 versions : au plus 3 200 (64 tranches × 50 versions) … » (4 096, 64 × 64, avant le 21-12-2026).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Distinguer ce refus, qui ne se lève qu'en changeant la table, le délai ou la stratégie, d'un Refus
      ordinaire (code 1).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    [sort: non]
    """


def nombre_de_tranches(ch, n_table):
    """Rend (N, plan) : le nombre de tranches de ② sur GitHub, tiré de la CAPACITÉ de la famille ; lève TropDeVersions.

    ① RÔLE — Le geste 3 de la conception (A-1559) : N jamais tapé (R-728), et jamais plus petit que ce que la famille
      permet (superviseur R-759 du 20-12-2026, B1-bis : un N calculé sur la mesure de la fiche d'essai donnait 8
      tranches d'environ 14 700 s pour une vraie fiche, toutes coupées par le délai de JOUER de ce jour-là, 6 000 s ;
      sous le délai de 15 000 s en vigueur depuis le 21-12-2026 (A-1609 : décision de Jean-Luc du 21-12-2026 à 20h14,
      sa règle d'A-1478 « 2,5 × la plus longue tranche tenue » appliquée telle quelle), des tranches d'environ 14 700 s
      passeraient à environ 300 s de la coupure, sans aucune des marges de 2,5 de la règle : le défaut reste).
    ② CONTEXTE D'APPEL — `executer`, après ①, sous --sur-github= : pour calculer N, et pour le confronter au N déjà
      fixé par STRATEGIE_A_JOUER.json en reprise.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `n_table` : le nombre de tranches de la famille MoulGen lu dans la
      table des épreuves de la copie (T.famille, 64 au 20-12-2026 — lu, jamais tapé). Exemple réel : IND-001-RETEST
      E01, 3 150 versions, n_table 64 → 50 versions par tranche, N = 63.
    ④ CONDITIONS D'ENTRÉE — ① fait (témoin « 1-decliner ») ; n_table ≥ 1.
    ⑤ SORTIE — DEUX valeurs : N (entier) ; le plan, un dictionnaire écrit dans l'état (versions, capacite,
      versions_par_tranche, tranches, budget_s, cout_de_reference_s_par_version, duree_planifiee_s, plafond_versions,
      origine).
    [rend: 2]
    ⑥ TRAITEMENT — ① versions = `compter_les_versions` ; ② budget = E.DELAI_DE_JOUER / E.MARGE_DU_DELAI (15 000 /
      2,5 = 6 000 s depuis le 21-12-2026, A-1609) ; coût = E.COUT_DE_REFERENCE_D_UNE_VERSION (5 966 / 50 ≈ 119,32 s,
      MoulGenT58, la plus longue tranche tenue de C-53, relevé versé echanges/RELEVE_DES_TRANCHES_DE_C53_2026-12-21_
      19h13.md ; lu) ; ③ plafond = n_table × ⌊budget / coût⌋ (64 × ⌊6 000 / 119,32⌋ = 64 × 50 = 3 200) ;
      versions > plafond → TropDeVersions ; ④ taille = ⌈versions / n_table⌉,
      N = ⌈versions / taille⌉ — le découpage de JOUER_LES_VERSIONS.tranche (parts contiguës de ⌈len / N⌉) avec N
      tranches, dont aucune n'est vide (3 150 en 64 donnerait une tranche 63 vide : 63 × 50 = 3 150).
    ⑦ UNITÉ — tranches ; versions ; secondes dans le plan.
    ⑧ POURQUOI — Aucun outil ne mesure aujourd'hui une tranche de LA stratégie lancée (le mode « chronometrer » ne joue
      que la fiche d'essai) : la plus petite tranche que la famille permet est la plus sûre contre la coupure de JOUER,
      et ne dépend d'aucune mesure recopiée. La garde garde la marge de 2,5 de la règle du délai (A-1478, A-1498).
    ⑨ CE QUI CLOCHE — ① Le coût de référence est celui d'IND-003-RETEST depuis le 21-12-2026 (borne haute,
      préparation comprise ; celui d'IND-001-RETEST avant) : une
      stratégie plus lourde par version peut encore être coupée (code 2 de la machine, À REJOUER, jamais un vert).
      ② Le découpage ⌈len / N⌉ de JOUER est recopié en une ligne (aucune fonction ne rend la taille seule). ③ Une
      tranche vide sur machine n'est pas éprouvée : N est choisi pour qu'il n'y en ait pas. ④ À consigner au BACKLOG :
      un mode qui mesurerait une tranche de LA stratégie permettrait un N plus juste (moins de tranches).
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève TropDeVersions, OSError, KeyError. Un de mes appels peut-il ne pas revenir ?
      Non.
    [sort: non]
    """
    versions = compter_les_versions(ch)
    budget = E.DELAI_DE_JOUER / E.MARGE_DU_DELAI
    cout = E.COUT_DE_REFERENCE_D_UNE_VERSION
    par_tranche_au_plus = int(budget // cout)
    plafond = n_table * par_tranche_au_plus
    if versions > plafond:
        raise TropDeVersions(
            "%d versions : au plus %d se jouent d'un seul envoi (%d tranches de la famille %s × %d versions par tranche, "
            "⌊%.0f s ÷ %.1f s⌋ : budget DELAI_DE_JOUER / MARGE_DU_DELAI ÷ coût de référence d'une version, A-1498) — "
            "rien n'est envoyé ; réduire les réglages de la stratégie, ou décider d'une table ou d'un délai plus grands"
            % (versions, plafond, n_table, FAMILLE_GENERIQUE, par_tranche_au_plus, budget, cout))
    taille = max(1, -(-versions // n_table))
    n = max(1, -(-versions // taille))
    plan = {"versions": versions, "capacite": n_table, "versions_par_tranche": taille, "tranches": n,
            "budget_s": budget, "cout_de_reference_s_par_version": round(cout, 3),
            "duree_planifiee_s": round(taille * cout, 1), "plafond_versions": plafond,
            "origine": "capacité de %s lue dans la table de la copie ; coût de référence "
                       "ENCHAINER_LA_MOULINETTE.COUT_DE_REFERENCE_D_UNE_VERSION (A-1498)" % FAMILLE_GENERIQUE}
    return n, plan


def fixer_la_strategie_a_jouer(racine, sid, essai, n, maitre):
    """Écrit (ou retrouve) le fichier de la stratégie à jouer dans la copie ; lève Refus en cas de désaccord.

    ① RÔLE — Dire à chaque machine (par la branche de jeu) et au centre (par la copie) quelle chaîne, combien de
      tranches et quels cours.
    ② CONTEXTE D'APPEL — `executer`, sous --sur-github=, après le calcul de N.
    ③ ENTRÉE — `racine` : la copie ; `sid`, `essai`, `n` ; `maitre` : vrai si la chaîne est sur le fichier maître.
      Exemple réel de contenu : {"strategie": "IND-001-RETEST", "essai": "E01", "tranches": 47,
      "cours_du_maitre": false}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — absent → écrit (JSON, une clé par ligne) ; présent et différent → Refus (la copie sert une autre
      chaîne ou un autre découpage) ; puis D.lire_la_strategie_a_jouer(racine) doit rendre le même dictionnaire.
    ⑦ UNITÉ — tranches.
    ⑧ POURQUOI — Conception §2.2 ; R-708 : le lecteur des machines (DECOUPER) relit ce qui est écrit ici, et un
      désaccord est un refus, jamais une traduction.
    ⑨ CE QUI CLOCHE — Le chemin et les quatre clés sont recopiés (⑨ ② de l'en-tête) : seule la relecture les relie.
    ⑩ EFFET — Écrit un fichier dans la copie.
    ⑪ TERMINAISON — Rend la main, ou lève Refus, OSError, ou ce que lève le lecteur.
    [sort: non]
    """
    attendu = {"strategie": sid, "essai": essai, "tranches": n, "cours_du_maitre": bool(maitre)}
    chemin = os.path.join(racine, *FICHIER_A_JOUER.split("/"))
    if os.path.exists(chemin):
        with open(chemin, encoding="utf-8") as fh:
            present = json.load(fh)
        if present != attendu:
            raise Refus("%s porte %s, la chaîne demande %s — rien n'est envoyé" % (FICHIER_A_JOUER, present, attendu))
    else:
        with open(chemin, "w", encoding="utf-8") as fh:
            json.dump(attendu, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    relu = D.lire_la_strategie_a_jouer(racine)
    if relu != attendu:
        raise Refus("%s relu par DECOUPER : %s, au lieu de %s" % (FICHIER_A_JOUER, relu, attendu))


class Releveur:
    """L'horloge passée à T.attendre : celle de `time`, plus l'état du lanceur écrit avant chaque pause.

    ① RÔLE — Écrire l'état à chaque relevé de l'attente, sans toucher au code de TRANSPORTER.
    ② CONTEXTE D'APPEL — `jouer_sur_github`.
    ③ ENTRÉE — `horloge` : le module time (ou une horloge d'épreuve) ; `ecrire` : une fonction d'une phrase.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — `sleep(s)` : compte le relevé, écrit l'état, puis dort ; tout autre attribut vient de `horloge`.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — Mandat du lot C : « état écrit à chaque relevé dans le fichier d'état existant du lanceur ».
    ⑨ CE QUI CLOCHE — Suppose que T.attendre dort par `horloge.sleep` entre deux relevés (lu dans son code par le
      superviseur R-759 du 20-12-2026, N3) ; s'il cessait de le faire, l'état ne serait écrit qu'avant et après.
    ⑩ EFFET — Écrit l'état.
    ⑪ TERMINAISON — —
    [rend: rien] [sort: non]
    """

    def __init__(self, horloge, ecrire):
        """Range l'horloge, la fonction d'écriture et le compte des relevés.

        ① RÔLE — Construire le Releveur d'une attente.
        ② CONTEXTE D'APPEL — `jouer_sur_github`, une fois par tour.
        ③ ENTRÉE — `self` : le Releveur en construction ; `horloge` : le module time ou une horloge d'épreuve
          (time(), sleep(s)) ; `ecrire` : une fonction d'un entier (le numéro du relevé).
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — —
        [rend: rien]
        ⑥ TRAITEMENT — trois attributs ; releves = 0.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
        [sort: non]
        """
        self.horloge, self.ecrire, self.releves = horloge, ecrire, 0

    def sleep(self, secondes):
        """Écrit l'état, puis dort.

        ① RÔLE — Écrire l'état du lanceur entre deux relevés de T.attendre.
        ② CONTEXTE D'APPEL — T.attendre, entre deux relevés (« horloge.sleep(min(pas_s, delai_s - ecoule)) »).
        ③ ENTRÉE — `self` : le Releveur ; `secondes` : la durée du sommeil.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — —
        [rend: rien]
        ⑥ TRAITEMENT — compte le relevé ; `ecrire(releves)` ; `horloge.sleep(secondes)`.
        ⑦ UNITÉ — secondes.
        ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — Une erreur d'écriture de l'état (OSError) interrompt l'attente : `jouer_sur_github` l'attrape
          comme un échec de l'attente.
        ⑩ EFFET — Écrit l'état ; dort.
        ⑪ TERMINAISON — Rend la main après le sommeil. Un de mes appels peut-il ne pas revenir ? Le sommeil est borné
          par `secondes`, que T.attendre borne par le reste de son délai.
        [sort: non]
        """
        self.releves += 1
        self.ecrire(self.releves)
        self.horloge.sleep(secondes)

    def __getattr__(self, nom):
        """Rend l'attribut `nom` de l'horloge (monotonic, time…).

        ① RÔLE — Que le Releveur soit une horloge complète pour T.attendre (qui appelle `time()`).
        ② CONTEXTE D'APPEL — Python, pour tout attribut que la classe ne porte pas.
        ③ ENTRÉE — `self` : le Releveur ; `nom` : le nom de l'attribut demandé, exemple « time ».
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : l'attribut de l'horloge.
        [rend: 1]
        ⑥ TRAITEMENT — getattr sur l'horloge.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Ne pas recopier la liste des attributs d'une horloge.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main, ou lève AttributeError.
        [sort: non]
        """
        return getattr(self.horloge, nom)


def tranches_manquantes(ch, n):
    """Rend les k de 0 à n-1 dont le témoin « 2-tranche-k » manque au journal.

    ① RÔLE — Dire quelles tranches restent à jouer : la reprise (geste 4 de la conception, A-1559).
    ② CONTEXTE D'APPEL — `jouer_sur_github`, avant l'envoi et après chaque réception.
    ③ ENTRÉE — `ch` : le dossier de la chaîne, où vit le journal ; `n` : le nombre de tranches de ce lancement.
    ④ CONDITIONS D'ENTRÉE — un journal absent vaut « aucun témoin » (V.temoins rend alors un dictionnaire vide).
    ⑤ SORTIE — UNE valeur : la liste des k manquants, dans l'ordre croissant, vide si toutes sont témoignées.
    [rend: 1]
    ⑥ TRAITEMENT — lire les témoins par V.temoins ; garder chaque k de 0 à n-1 dont l'étape D.TEMOIN_DE_TRANCHE % k
      n'y figure pas.
    ⑦ UNITÉ — numéros de tranches.
    ⑧ POURQUOI — A-919 : une étape n'existe que par son témoin au journal ; la forme du nom vient de DECOUPER (R-708).
    ⑨ CE QUI CLOCHE — seule la présence du témoin compte : son fichier et son empreinte ne sont pas relus ici.
    ⑩ EFFET — lit le journal.
    ⑪ TERMINAISON — rend la main, ou lève Impossible (V.temoins) sur un journal illisible.
    [sort: non]
    """
    t = V.temoins(ch)
    return [k for k in range(n) if D.TEMOIN_DE_TRANCHE % k not in t]


def nom_supplementaire(branche, i):
    """Rend le nom de la i-ème branche de jeu d'un lancement (i ≥ 2) ; lève Refus si le nom n'est pas une branche de jeu.

    ① RÔLE — Nommer, en un seul endroit, les branches de jeu supplémentaires d'un même commit (A-1584).
    ② CONTEXTE D'APPEL — `poser_les_branches_supplementaires`, `branches_supplementaires_existantes`.
    ③ ENTRÉE — `branche` : la branche de jeu posée par `poser_la_branche_de_jeu` (exemple :
      « travail-jouer-IND-001-RETEST-E01-tranches ») ; `i` : 2, 3…
    ④ CONDITIONS D'ENTRÉE — `branche` finit par SUFFIXE_DE_JEU ; i ≥ 2.
    ⑤ SORTIE — UNE valeur : le nom (exemple : « travail-jouer-IND-001-RETEST-E01-b2-tranches »).
    [rend: 1]
    ⑥ TRAITEMENT — BRANCHE_SUPPLEMENTAIRE % (branche sans SUFFIXE_DE_JEU, i) ; le nom doit passer
      C.branche_de_jeu, sinon Refus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une branche supplémentaire que C.branche_de_jeu ne reconnaîtrait pas serait prise pour une version
      en attente (relève Cowork, ALIMENTER_GITHUB) : refus plutôt qu'un nom qui trompe.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève Refus.
    [sort: non]
    """
    if not branche.endswith(SUFFIXE_DE_JEU) or i < 2:
        raise Refus("branche de jeu %r : pas de branche supplémentaire n°%d" % (branche, i))
    nom = BRANCHE_SUPPLEMENTAIRE % (branche[:-len(SUFFIXE_DE_JEU)], i)
    if not C.branche_de_jeu(nom):
        raise Refus("le nom %s n'est pas reconnu comme branche de jeu (CONTRATS_DES_FICHIERS.branche_de_jeu)" % nom)
    return nom


def branches_supplementaires_existantes(clone, branche, pointe, sid, essai):
    """Rend les AUTRES branches de jeu de <S> <E> présentes au dépôt distant AU MÊME COMMIT que `branche`, triées.

    ① RÔLE — Savoir quelles branches de jeu jumelles existent : pour regarder leurs passages vivants en reprise, et pour
      les lister dans l'état (leur ménage revient à Jean-Luc, A-1585).
    ② CONTEXTE D'APPEL — `jouer_sur_github` (reprise), `lister_les_branches_en_trop`.
    ③ ENTRÉE — `clone` : le clone privé ; `branche` : la branche de jeu ; `pointe` : son commit (40 caractères) ;
      `sid`, `essai` : la stratégie et l'essai (exemple réel : « IND-001-RETEST », « E01 »).
    ④ CONDITIONS D'ENTRÉE — « origin » joignable.
    ⑤ SORTIE — UNE valeur : la liste des noms courts (sans `branche`), « -b<i>- » d'abord par i croissant, puis les
      autres par ordre alphabétique.
    [rend: 1]
    ⑥ TRAITEMENT — Le préfixe : BRANCHE_DE_JEU % (sid, essai) privée de SUFFIXE_DE_JEU, plus « - » (exemple :
      « travail-jouer-IND-001-RETEST-E01- ») ; « git ls-remote origin refs/heads/<préfixe>* » ; gardée toute branche
      autre que `branche` dont le nom commence par le préfixe, que C.branche_de_jeu reconnaît, et dont la pointe
      distante est `pointe`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — D4 du superviseur R-759 du 20-12-2026 sur ces corrections : la première écriture n'acceptait que
      « -b<chiffres>- » (un nom épelé) ; une jumelle posée sous un autre nom reconnu — cas réel du 20-12-2026 à 20h46,
      « travail-jouer-IND-001-RETEST-E01-bis-tranches », au même commit (A-1585) — n'était ni surveillée en reprise ni
      listée en trop. Une PROPRIÉTÉ (même lancement, branche de jeu, même commit) et non une énumération : renommer une
      jumelle ne change pas l'avis.
    ⑨ CE QUI CLOCHE — Une jumelle d'un AUTRE commit (ancien main) n'est pas rendue : ses passages vivants jouent un
      autre code, sans effet sur les résultats de cette pointe ; elle n'est pas listée en trop non plus. Le préfixe
      d'une stratégie dont l'identifiant prolonge celui d'une autre (« X » et « X-E01 ») peut rendre les deux : la
      pointe commune l'empêche en pratique (fichiers de lancement différents). Toute branche reconnue au même commit
      est prise, y compris un nom comme « -b2x- » ou « -E01-X-E02- » (superviseur R-759 du 20-12-2026, résidu R2) : une
      branche prise à tort n'allonge que l'attente et la liste « en trop », jamais un envoi. Cette liste ne sert donc
      JAMAIS à supprimer une branche sans revérifier sa pointe et son préfixe (résidu R3, A-1585).
    ⑩ EFFET — Lit le dépôt distant.
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible (git en échec, `git`).
    [sort: non]
    """
    prefixe = (BRANCHE_DE_JEU % (sid, essai))[:-len(SUFFIXE_DE_JEU)] + "-"
    trouvees = []
    for ligne in git(clone, "ls-remote", "origin", "refs/heads/%s*" % prefixe).decode().splitlines():
        sha, _, ref = ligne.partition("\t")
        nom = ref.strip()[len("refs/heads/"):]
        if nom != branche and nom.startswith(prefixe) and C.branche_de_jeu(nom) and sha.strip() == pointe:
            trouvees.append(nom)
    rang = {}
    for i in range(2, len(trouvees) + 2):
        try:
            rang[nom_supplementaire(branche, i)] = i
        except Refus:
            break
    return sorted(trouvees, key=lambda x: (0, rang[x], "") if x in rang else (1, 0, x))


def poser_les_branches_supplementaires(clone, branche, pointe, nombre):
    """Pose au dépôt privé les branches de jeu 2 à `nombre`, AU MÊME COMMIT que `branche` ; rend la liste des branches.

    ① RÔLE — Donner à TRANSPORTER.envoyer autant de branches que de paquets, pour que les passages tournent ensemble
      (A-1584).
    ② CONTEXTE D'APPEL — `jouer_sur_github`, à chaque tour, juste avant l'envoi.
    ③ ENTRÉE — `clone` : le clone privé ; `branche` : la branche de jeu ; `pointe` : son commit (40 caractères, relu
      au distant par `poser_la_branche_de_jeu`) ; `nombre` : le nombre de branches voulues (≥ 1 ; exemple : 63
      tranches en une seule demande → 1, depuis A-1619, 22-12-2026 ; en paquets de 18 → 4 avant).
    ④ CONDITIONS D'ENTRÉE — `branche` est au distant à `pointe`.
    ⑤ SORTIE — UNE valeur : [branche, …-b2-tranches, …, …-b<nombre>-tranches].
    [rend: 1]
    ⑥ TRAITEMENT — Pour i de 2 à `nombre` : `nom_supplementaire` ; « git ls-remote » ; absente → « git push origin
      <pointe>:refs/heads/<nom> » (SANS force) puis relue : différente → V.Impossible ; présente à `pointe` → gardée
      telle quelle ; présente à une AUTRE pointe → Refus (rien n'est envoyé ; elle ne se supprime pas sans Jean-Luc).
      Les branches posées sont affichées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1584 (BACKLOG, 20-12-2026) et règle 16 du §13.1quater de MODE_EMPLOI_DEPOT.md : le contournement
      fait à la main le 20-12-2026 à 20h46 (seconde branche de jeu au même commit 58d602902) devient un geste du
      programme (R-754 : ce qu'un programme peut faire, un programme le fait). AU MÊME COMMIT : les résultats se
      comptent par la pointe jouée (T.resultats_de_la_pointe) ; deux codes mêlés fausseraient le verdict.
    ⑨ CE QUI CLOCHE — Les branches posées restent au dépôt privé (et au public, où ENVOYER les publie) : rien ne se
      supprime sans Jean-Luc ; `jouer_sur_github` les liste dans l'état (« branches_de_jeu_en_trop »).
    ⑩ EFFET — Pousse des branches au dépôt privé.
    ⑪ TERMINAISON — Rend la main, ou lève Refus ou V.Impossible ; chaque git est borné (DELAI_GIT).
    [sort: non]
    """
    rendu = [branche]
    for i in range(2, nombre + 1):
        nom = nom_supplementaire(branche, i)
        distante = git(clone, "ls-remote", "origin", "refs/heads/" + nom).split()
        if distante and distante[0].decode() != pointe:
            raise Refus("la branche de jeu supplémentaire %s existe à une autre pointe (%s, et non %s) — rien n'est "
                        "envoyé ; elle ne se supprime pas sans Jean-Luc" % (nom, distante[0].decode()[:9], pointe[:9]))
        if not distante:
            git(clone, "push", "-q", "origin", "%s:refs/heads/%s" % (pointe, nom))
            relue = git(clone, "ls-remote", "origin", "refs/heads/" + nom).split()
            if not relue or relue[0].decode() != pointe:
                raise V.Impossible("pointe de %s relue %r au lieu de %s" % (nom, relue[:1], pointe[:12]))
            print("BRANCHE DE JEU SUPPLÉMENTAIRE POSÉE : %s, au même commit %s" % (nom, pointe[:9]), flush=True)
        rendu.append(nom)
    return rendu


def recevoir_ce_qui_est_deja_joue(clone, racine, n, ch, etat, branches, pointe, codes, horloge=time):
    """En reprise : attend la fin des passages vivants, puis REÇOIT les tranches déjà vertes sur la pointe ; rend (manquants, code ou None).

    ① RÔLE — Ne jamais renvoyer une tranche qui a déjà un résultat vert sur la pointe, ni une tranche peut-être encore
      en vol (A-1583).
    ② CONTEXTE D'APPEL — `jouer_sur_github`, une fois, AVANT le premier envoi, quand la branche de jeu a été REPRISE
      (`poser_la_branche_de_jeu` a rendu reprise = vrai).
    ③ ENTRÉE — `clone` : le clone privé ; `racine` : la copie du centre ; `n` : le nombre de tranches ; `ch` : le
      dossier de la chaîne ; `etat` : le dictionnaire d'état ; `branches` : les branches de jeu de ce lancement, noms
      courts, la première étant celle qui porte la pointe (exemple réel : ["travail-jouer-IND-001-RETEST-E01-tranches"]) ;
      `pointe` : la pointe de la branche de jeu (40 caractères) ; `codes` : les codes de tranche de la famille, k
      croissant (exemple : ["MoulGenT0", …]) ; `horloge` : le module time (une horloge simulée dans les épreuves).
    ④ CONDITIONS D'ENTRÉE — Celles de `jouer_sur_github`.
    ⑤ SORTIE — DEUX valeurs : la liste des k encore sans témoin au journal (`tranches_manquantes`, après réception) ;
      None si la suite peut envoyer ces k, sinon le code que `jouer_sur_github` rend tel quel — 1 (attente des
      passages vivants dépassée, ou réception refusée) ou 2 (relevé impossible, ou réception qui n'a pas pu tourner).
    [rend: 2]
    ⑥ TRAITEMENT — ① les k manquants ; aucun → ([], None) · ①bis (23-12-2026) toutes déjà VERTES sur la pointe → le ② est
      sauté : rien ne sera envoyé, un passage encore vivant ne porte que des doublons (ce jour-là, des morceaux renvoyés sur
      « -b2- » et « -b3- » pendant que les originaux tournaient) · ② T.attendre_les_vivants(clone, branches, délai,
      PAS_D_ATTENTE, Releveur) — délai : ⌈k / T.PLACES_DE_LA_MOULINETTE⌉ vagues × (D.DELAI_D_UNE_ETAPE +
      SURCOUT_D_UNE_VAGUE) + MARGE_D_ATTENTE, comme l'attente des tranches ; ReleveImpossible → état ÉCHEC « CONTRÔLE
      IMPOSSIBLE … rien n'est envoyé », code 2 ; AttenteDepassee → état ÉCHEC, code 1 · ③ T.resultats_de_la_pointe
      (clone, FAMILLE_GENERIQUE, codes des k manquants, pointe) SANS `deja` (tous les passages, anciens compris) ;
      échec → code 2, rien n'est envoyé · ④ les passages qui portent au moins un code de sortie 0 (VERTS) ; aucun →
      (manquants, None) · ⑤ T.recevoir(clone, racine, FAMILLE_GENERIQUE, ces passages, branches[0]) ; l'étape est
      inscrite dans l'état (« recevoir », ou « github », marque « deja_joues ») et les passages sous
      « passages_deja_joues » ; code 0 ou 3 → (`tranches_manquantes`, None) ; 2 → code 2 ; autre → code 1 ; une
      exception non prévue : état « ÉCHEC » écrit (`echec_imprevu`), puis l'exception remonte.
    ⑦ UNITÉ — secondes ; tranches.
    ⑧ POURQUOI — A-1583 (BACKLOG, 20-12-2026) : le lanceur d'IND-001-RETEST, relancé en reprise à 19h54, a renvoyé
      les 63 tranches (56 déjà en file ou jouées, 7 passages en double annulés à la main à 20h05) ; à 21h19, alors que
      les 63 avaient TOUTES un résultat vert sur la pointe (TRANSPORTER.passages_de_la_pointe : 63, aucune
      manquante), la reprise les a encore renvoyées (annulées à la main à 21h28). Cause : `tranches_manquantes` lit
      les témoins de la COPIE, et les résultats présents sur la pointe n'étaient relevés que pour être écartés
      (`deja`). Ce relevé `deja` reste, et garde son sens : un résultat d'avant l'envoi n'est jamais compté comme
      NOUVEAU par l'attente. Mais un résultat VERT présent sur la même pointe est désormais REÇU ici, avant tout
      envoi ; un résultat ROUGE (tombé) présent n'est pas reçu (`recevoir` ne garde que les sorties de code 0) : sa
      tranche reste manquante et la suite la RENVOIE. L'attente des passages vivants vient d'abord : un passage en
      file ne dit pas ses tranches (⑧ de T.passages_vivants) ; relever les résultats après sa fin ne renvoie que ce
      qui manque vraiment.
    ⑨ CE QUI CLOCHE — ① Seulement en reprise : une branche de jeu neuve n'a ni passage ni résultat à elle — mais un
      résultat d'une AUTRE pointe « au même code près » (T.meme_pointe) ne serait reçu qu'en reprise. ② Si les
      passages verts portent des pointes différentes au même code près, `recevoir` refuse de les mêler (N-T1, code
      2) : la reprise s'arrête au lieu de renvoyer. ③ Pendant l'attente des vivants, une tranche jamais envoyée
      attend avec les autres (⑨ de T.attendre_les_vivants). ④ gh est exigé en reprise (T.passages_vivants) : sans
      lui, code 2. ⑤ Le lanceur reste un processus qui dure tant que GitHub joue ; s'il est arrêté, la reprise que ce
      geste rend sûre est le seul remède (A-1583, seconde moitié, non traitée ici).
    ⑩ EFFET — Lit GitHub (gh) et le dépôt privé ; rapatrie et rassemble au centre ; écrit l'état.
    ⑪ TERMINAISON — Rend la main ; l'attente des vivants est bornée par son délai ; chaque git et gh est borné.
    [sort: non]
    """
    manquants = tranches_manquantes(ch, n)
    if not manquants:
        return [], None
    texte = ",".join(str(k) for k in manquants)
    vagues = -(-len(manquants) // T.PLACES_DE_LA_MOULINETTE)
    delai = vagues * (D.DELAI_D_UNE_ETAPE + SURCOUT_D_UNE_VAGUE) + MARGE_D_ATTENTE

    def ecrire(i, delai=delai):
        """Écrit l'état au relevé `i` de l'attente des passages vivants.

        ① RÔLE — Écrire l'état du lanceur à chaque relevé de l'attente des passages vivants.
        ② CONTEXTE D'APPEL — Releveur.sleep, entre deux relevés de T.attendre_les_vivants.
        ③ ENTRÉE — `i` : le numéro du relevé ; `delai` : le délai de l'attente en secondes, figé à la définition.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — aucune.
        [rend: rien]
        ⑥ TRAITEMENT — `ecrire_l_etat` avec le statut « EN COURS » et une phrase qui nomme les branches, le relevé et
          le délai.
        ⑦ UNITÉ — secondes (le délai).
        ⑧ POURQUOI — mandat du lot C : « état écrit à chaque relevé dans le fichier d'état existant du lanceur ».
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — écrit le fichier d'état.
        ⑪ TERMINAISON — rend la main ; une erreur d'écriture lève OSError.
        [sort: non]
        """
        ecrire_l_etat(ch, etat, "EN COURS", ("② sur GitHub, reprise : " + PHRASES_D_ATTENTE[1] + " sur %s, "
                      "relevé %d (délai %d s)") % (", ".join(branches), i, delai))
    try:
        presents = T.resultats_de_la_pointe(clone, FAMILLE_GENERIQUE, [codes[k] for k in manquants], pointe)
        if {codes[k] for k in manquants} - {c for _p, c, cs in presents if cs == 0}:   # sinon rien ne sera envoyé
            T.attendre_les_vivants(clone, branches, delai, PAS_D_ATTENTE, horloge=Releveur(horloge, ecrire))
            presents = T.resultats_de_la_pointe(clone, FAMILLE_GENERIQUE, [codes[k] for k in manquants], pointe)
    except T.AttenteDepassee as e:
        m = "② sur GitHub, reprise : passages encore vivants sur %s (%s) — rien n'est envoyé" % (", ".join(branches), e)
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
        print("ÉCHEC — " + m)
        return manquants, 1
    except Exception as e:   # noqa: BLE001 — sans ces relevés, une tranche en vol ou déjà verte serait renvoyée
        m = ("CONTRÔLE IMPOSSIBLE — ② sur GitHub, reprise : relevé des passages vivants ou des résultats présents "
             "pour les tranches %s impossible (%s: %s) — rien n'est envoyé" % (texte, type(e).__name__, e))
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
        print(m)
        return manquants, 2
    verts = sorted({str(p) for p, _c, cs in presents if cs == 0}, key=int)
    if not verts:
        return manquants, None
    ecrire_l_etat(ch, etat, "EN COURS", "② sur GitHub, reprise : réception des tranches déjà vertes sur la pointe %s "
                  "(passages %s)" % (pointe[:9], " ".join(verts)))
    try:
        code = T.recevoir(clone, racine, FAMILLE_GENERIQUE, verts, branches[0])
    except BaseException as e:   # noqa: BLE001 — l'état ne reste jamais « EN COURS » figé ; l'erreur remonte
        echec_imprevu(ch, etat, "la réception des passages déjà joués %s" % " ".join(verts), e)
        raise
    etat["etapes"].append({"etape": "recevoir", "arguments": list(verts), "code": code, "ou": "github",
                           "debut": maintenant(), "secondes": 0, "deja_joues": True})
    etat["passages_deja_joues"] = list(verts)
    if code not in (0, 3):
        m = "② sur GitHub, reprise : la réception des passages déjà joués %s a rendu le code %d" % (" ".join(verts),
                                                                                                  code)
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
        print("ÉCHEC — " + m)
        return manquants, (2 if code == 2 else 1)
    reste = tranches_manquantes(ch, n)
    print("② SUR GITHUB, REPRISE : %d tranche(s) reçue(s) des passages déjà joués %s ; %d reste(nt) à envoyer"
          % (len(manquants) - len(reste), " ".join(verts), len(reste)))
    return reste, None


def lister_les_branches_en_trop(clone, branche, pointe, sid, essai, etat):
    """Inscrit dans l'état, et affiche, les branches de jeu supplémentaires restées au dépôt une fois toutes les tranches reçues.

    ① RÔLE — Dire à Jean-Luc ce qui reste à ranger, sans rien supprimer (A-1584 ; leur suppression est A-1585).
    ② CONTEXTE D'APPEL — `jouer_sur_github`, quand toutes les tranches sont reçues (juste avant de rendre 0).
    ③ ENTRÉE — `clone` ; `branche` : la branche de jeu ; `pointe` : son commit ; `sid`, `essai` ; `etat` : le
      dictionnaire d'état.
    ④ CONDITIONS D'ENTRÉE — « origin » joignable.
    ⑤ SORTIE — Rien.
    [rend: rien]
    ⑥ TRAITEMENT — `branches_supplementaires_existantes` → etat["branches_de_jeu_en_trop"] ; une ligne affichée si
      la liste n'est pas vide.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du 20-12-2026 (mandat de ce travail) : « le ménage des branches en trop […] rien ne
      s'efface sans Jean-Luc : liste-les dans l'état du lanceur ».
    ⑨ CE QUI CLOCHE — La branche de jeu elle-même n'y figure pas (son ménage n'a jamais été prévu ici).
    ⑩ EFFET — Lit le dépôt distant ; écrit dans `etat` (le fichier est écrit par l'appel suivant d'`ecrire_l_etat`).
    ⑪ TERMINAISON — Rend la main, ou lève V.Impossible.
    [sort: non]
    """
    en_trop = branches_supplementaires_existantes(clone, branche, pointe, sid, essai)
    etat["branches_de_jeu_en_trop"] = en_trop
    if en_trop:
        print("BRANCHES DE JEU EN TROP, laissées au dépôt (leur ménage revient à Jean-Luc, A-1585) : %s"
              % " · ".join(en_trop))


def jouer_sur_github(clone, racine, sid, essai, n, ch, etat, horloge=time):
    """② sur GitHub : branche de jeu, envoi, attente, réception, un seul renvoi ; rend le code.

    ① RÔLE — Les gestes 5 à 8 de la conception (A-1559).
    ② CONTEXTE D'APPEL — `executer`, quand une tranche reste à jouer et que `ou_jouer` a dit « github ».
    ③ ENTRÉE — `clone` ; `racine` : la copie du centre ; `sid`, `essai`, `n` ; `ch` ; `etat` : le dictionnaire
      d'état ; `horloge` : le module time (une horloge simulée dans les épreuves).
    ④ CONDITIONS D'ENTRÉE — ⓪ ① faits dans la copie ; STRATEGIE_A_JOUER.json écrit (`fixer_la_strategie_a_jouer`).
    ⑤ SORTIE — UNE valeur : 0 toutes les tranches témoignées au journal · 1 échec, refus, ou « À REJOUER » après un
      renvoi · 2 un contrôle n'a pas pu tourner (code 2 de recevoir).
    [rend: 1]
    ⑥ TRAITEMENT — ① les k manquants (`tranches_manquantes`) ; aucun → 0, rien n'est envoyé ni posé · ② la branche
      (`poser_la_branche_de_jeu`, qui refuse une chaîne dont les témoins de tranche ne sont pas sur le main courant
      et inscrit ce main dans `etat`), nommée dans l'état ; l'état est écrit AVANT tout envoi (premier geste du
      tour 1), la base inscrite survit donc à une relance · ②bis branche REPRISE (A-1583) :
      `recevoir_ce_qui_est_deja_joue` — fin des passages vivants attendue, tranches déjà VERTES sur la pointe reçues ;
      son code (1 ou 2) est rendu tel quel ; plus rien ne manque → 0, AUCUN envoi ; sinon les k qui restent
      (sans résultat, ou au résultat rouge) passent au ③ · ②ter `arrivee_non_prouvee`, lue à la pointe de la branche de jeu, celle que GitHub joue, et non à main : sans épreuve « ne voit pas l'avenir » verte →
      Refus, rien n'est envoyé · ③ deux tours au plus : T.envoyer(clone, branches,
      FAMILLE_GENERIQUE, « k,k,… »), précédé du relevé `deja` = les passages présents sur la pointe pour ces k
      (T.passages_de_la_pointe ; relevé impossible → code 2, rien n'est envoyé) (code ≠ 0 → ÉCHEC) ;
      T.attendre(clone, famille, codes des k, pointe, délai, pas, horloge = Releveur, deja = ce relevé : seuls des
      passages NOUVEAUX comptent, au renvoi comme au premier tour d'une reprise — N1, N2 du superviseur R-759 du
      20-12-2026) (exception ou liste vide → ÉCHEC « attente ») ; AVANT l'envoi, `poser_les_branches_supplementaires`
      (A-1584 : autant de branches de jeu au même commit que de paquets de T.paquets, la liste inscrite sous
      etat["branche_de_jeu"]["branches"] ; Refus → ÉCHEC, code 1, rien n'est envoyé), et T.envoyer reçoit la liste ; T.recevoir(clone, racine, famille, TOUS les
      passages, branche) : 0 → les témoins relus, tous présents → 0 ; 3 → les k encore manquants, second tour ;
      autre → ÉCHEC ; toutes reçues → `lister_les_branches_en_trop` · ④ après le second tour, s'il en manque : état « À REJOUER », code 1 · une exception non prévue
      d'envoyer ou de recevoir : état « ÉCHEC » écrit (`echec_imprevu`), puis l'exception remonte.
      Délai : ⌈k / T.PLACES_DE_LA_MOULINETTE⌉ vagues × (D.DELAI_D_UNE_ETAPE + SURCOUT_D_UNE_VAGUE) + MARGE_D_ATTENTE.
    ⑦ UNITÉ — secondes ; tranches.
    ⑧ POURQUOI — Conception §4.1 ; une seule commande (A-1559) ; un seul renvoi, puis arrêt dit (mandat du lot C) :
      rejouer sans fin cacherait une tranche qui tombe toujours. Plus aucune poussée sur la branche après l'envoi
      (REPRISE, piège du 18-12 : « pointe demandée … n'est pas la pointe actuelle »).
    ⑨ CE QUI CLOCHE — ① T.attendre et la lecture de N par T.recevoir sont d'un autre lot (⑨ ② de l'en-tête). ② Le
      délai et le pas sont NON MESURÉS (commentaire des constantes). ③ Un envoi refusé par le relais ne se voit qu'à
      l'attente dépassée (ENVOYER ⑨). ④ Un passage ancien arrivé entre le relevé et l'envoi serait compté comme
      nouveau (⑨ de T.passages_de_la_pointe). ⑤ Le ②bis n'a lieu qu'en reprise (⑨ ① de
      `recevoir_ce_qui_est_deja_joue`).
    ⑩ EFFET — Pousse la branche de jeu, dépose des demandes au dépôt public (ENVOYER), rapatrie et rassemble au
      centre ; écrit l'état à chaque relevé.
    ⑪ TERMINAISON — Rend la main ; l'attente est bornée par son délai (dans T.attendre) ; chaque git est borné.
    [sort: non]
    """
    manquants = tranches_manquantes(ch, n)
    if not manquants:
        return 0
    branche, pointe, poses, reprise = poser_la_branche_de_jeu(clone, racine, sid, essai, etat)
    etat["branche_de_jeu"] = {"branche": branche, "pointe": pointe, "fichiers_poses": poses, "reprise": reprise}
    _n_table, _arguments, codes = T.famille(racine, FAMILLE_GENERIQUE)
    if reprise:   # A-1583 : ce qui vit encore ou est déjà vert sur la pointe n'est jamais renvoyé
        ecrire_l_etat(ch, etat, "EN COURS", "② sur GitHub, reprise de la branche %s : relevé avant tout envoi" % branche)
        jumelles = branches_supplementaires_existantes(clone, branche, pointe, sid, essai)   # D4 : par propriété
        manquants, code = recevoir_ce_qui_est_deja_joue(clone, racine, n, ch, etat, [branche] + jumelles, pointe, codes,
                                                        horloge)
        if code is not None:
            return code
        if not manquants:
            lister_les_branches_en_trop(clone, branche, pointe, sid, essai, etat)
            ecrire_l_etat(ch, etat, "EN COURS", "② sur GitHub : %d tranches reçues au centre" % n)
            print("② SUR GITHUB : %d tranches reçues (passages déjà joués %s), aucun envoi"
                  % (n, " ".join(etat.get("passages_deja_joues", []))))
            return 0
    # « NE VOIT PAS L'AVENIR » (01-01-2027) : avant le premier envoi, mais APRÈS la réception : un calcul fini reste jugeable même si la
    # preuve a disparu depuis
    sans_preuve = arrivee_non_prouvee(clone, pointe, sid, essai)
    if sans_preuve:
        raise Refus(sans_preuve)
    passages = []
    for tour in (1, 2):
        texte = ",".join(str(k) for k in manquants)
        ecrire_l_etat(ch, etat, "EN COURS", "② sur GitHub, tour %d : envoi des tranches %s (branche %s, pointe %s)"
                      % (tour, texte, branche, pointe[:9]))
        # LES PASSAGES PRÉSENTS AVANT L'ENVOI (N1, N2 du superviseur R-759 du 20-12-2026) : au renvoi comme au premier
        # tour d'une reprise, les tranches manquantes ont peut-être déjà un résultat (tombé) sur cette pointe ; seuls
        # les passages absents de ce relevé comptent, sans rien supposer de l'ordre des numéros
        try:
            deja = sorted({p for p, _c in T.passages_de_la_pointe(clone, FAMILLE_GENERIQUE,
                                                                   [codes[k] for k in manquants], pointe)}, key=int)
        except Exception as e:   # noqa: BLE001 — sans ce relevé, un passage ancien serait lu comme nouveau
            m = ("CONTRÔLE IMPOSSIBLE — ② sur GitHub : relevé des passages présents avant l'envoi des tranches %s "
                 "impossible (%s: %s) — rien n'est envoyé" % (texte, type(e).__name__, e))
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print(m)
            return 2
        # A-1584 : une branche de jeu par paquet, au même commit, pour que les passages tournent ensemble
        try:
            branches = poser_les_branches_supplementaires(clone, branche, pointe,
                                                          len(T.paquets([codes[k] for k in manquants])))
        except Refus as e:
            m = "② sur GitHub : %s" % e
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print("ÉCHEC — " + m)
            return 1
        etat["branche_de_jeu"]["branches"] = list(branches)
        try:
            code = T.envoyer(clone, branches, FAMILLE_GENERIQUE, texte)
        except BaseException as e:   # noqa: BLE001 — l'état ne reste jamais « EN COURS » figé ; l'erreur remonte
            echec_imprevu(ch, etat, "l'envoi des tranches %s" % texte, e)
            raise
        etat["etapes"].append({"etape": "envoyer", "arguments": [" ".join(branches), texte], "code": code,
                               "ou": "github", "debut": maintenant(), "secondes": 0})
        if code != 0:
            m = "② sur GitHub : l'envoi des tranches %s a rendu le code %d" % (texte, code)
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print("ÉCHEC — " + m)
            return 1
        vagues = -(-len(manquants) // T.PLACES_DE_LA_MOULINETTE)
        delai = vagues * (D.DELAI_D_UNE_ETAPE + SURCOUT_D_UNE_VAGUE) + MARGE_D_ATTENTE

        def ecrire(i, tour=tour, texte=texte, delai=delai):
            """Écrit l'état au relevé `i` de l'attente.

            ① RÔLE — Écrire l'état du lanceur à chaque relevé de l'attente.
            ② CONTEXTE D'APPEL — Releveur.sleep, entre deux relevés de T.attendre.
            ③ ENTRÉE — `i` : le numéro du relevé ; `tour`, `texte`, `delai` : figés à la définition (tour 1 ou 2, les
              k envoyés, le délai de l'attente en secondes), pour que chaque tour écrive ses propres valeurs.
            ④ CONDITIONS D'ENTRÉE — —
            ⑤ SORTIE — aucune.
            [rend: rien]
            ⑥ TRAITEMENT — `ecrire_l_etat` avec le statut « EN COURS » et une phrase qui nomme le tour, les tranches,
              le relevé et le délai.
            ⑦ UNITÉ — secondes (le délai).
            ⑧ POURQUOI — mandat du lot C : « état écrit à chaque relevé dans le fichier d'état existant du lanceur ».
            ⑨ CE QUI CLOCHE — —
            ⑩ EFFET — écrit le fichier d'état.
            ⑪ TERMINAISON — rend la main ; une erreur d'écriture lève OSError (voir Releveur.sleep ⑨).
            [sort: non]
            """
            ecrire_l_etat(ch, etat, "EN COURS", ("② sur GitHub, tour %d : " + PHRASES_D_ATTENTE[0] + " %s, relevé %d (délai %d s)")
                          % (tour, texte, i, delai))
        try:
            nouveaux = T.attendre(clone, FAMILLE_GENERIQUE, [codes[k] for k in manquants], pointe, delai,
                                  PAS_D_ATTENTE, horloge=Releveur(horloge, ecrire), deja=deja)
        except Exception as e:   # noqa: BLE001 — une attente qui plante ou dépasse n'est jamais lue comme reçue
            nouveaux, raison = None, "%s: %s" % (type(e).__name__, e)
        else:
            raison = "aucun passage rendu"
        if not nouveaux or not isinstance(nouveaux, (list, tuple)):
            m = "② sur GitHub : attente des tranches %s en ÉCHEC (%s)" % (texte, raison)
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print("ÉCHEC — " + m)
            return 1
        passages += [str(p) for p in nouveaux if str(p) not in passages]
        etat["passages_github"] = passages
        try:
            code = T.recevoir(clone, racine, FAMILLE_GENERIQUE, passages, branche)
        except BaseException as e:   # noqa: BLE001 — l'état ne reste jamais « EN COURS » figé ; l'erreur remonte
            echec_imprevu(ch, etat, "la réception des passages %s" % " ".join(passages), e)
            raise
        etat["etapes"].append({"etape": "recevoir", "arguments": list(passages), "code": code, "ou": "github",
                               "debut": maintenant(), "secondes": 0})
        manquants = tranches_manquantes(ch, n)
        if code == 0 and not manquants:
            lister_les_branches_en_trop(clone, branche, pointe, sid, essai, etat)
            ecrire_l_etat(ch, etat, "EN COURS", "② sur GitHub : %d tranches reçues au centre" % n)
            print("② SUR GITHUB : %d tranches reçues (passages %s)" % (n, " ".join(passages)))
            return 0
        if code not in (0, 3):
            m = "② sur GitHub : la réception a rendu le code %d" % code
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print("ÉCHEC — " + m)
            return 2 if code == 2 else 1
    m = ("%s : tranches %s toujours absentes après un renvoi (branche %s, pointe %s) — rien n'est renvoyé une "
         "troisième fois" % (A_REJOUER, ",".join(str(k) for k in manquants), branche, pointe[:9]))
    ecrire_l_etat(ch, etat, A_REJOUER, m)
    print(m)
    return 1


def echec_imprevu(ch, etat, quoi, e):
    """Écrit l'état « ÉCHEC » pour une exception non prévue d'un geste de ② sur GitHub ; ne rend rien.

    ① RÔLE — Qu'une exception imprévue de T.envoyer ou T.recevoir ne laisse jamais l'état « EN COURS » figé.
    ② CONTEXTE D'APPEL — `jouer_sur_github`, dans le bloc qui attrape l'exception, juste avant de la relever.
    ③ ENTRÉE — `ch`, `etat` ; `quoi` : le geste, en mots (exemple : « l'envoi des tranches 0,1,2 ») ; `e` : l'exception.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    [rend: rien]
    ⑥ TRAITEMENT — `ecrire_l_etat(… « ÉCHEC », « ② sur GitHub : exception non prévue pendant <quoi> : <type>: <e> »)` ;
      une erreur de cette écriture même (OSError) est avalée : l'exception d'origine doit remonter.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — N3 du superviseur R-759 du 20-12-2026 : une exception autre que celles que `main` attrape sortait en
      trace, code 1, et laissait l'état « EN COURS ».
    ⑨ CE QUI CLOCHE — Si l'écriture de l'état échoue aussi, l'état reste « EN COURS » ; la trace le dit.
    ⑩ EFFET — Écrit l'état ; affiche une ligne.
    ⑪ TERMINAISON — Rend la main. Un de mes appels peut-il ne pas revenir ? Non.
    [sort: non]
    """
    m = "② sur GitHub : exception non prévue pendant %s : %s: %s" % (quoi, type(e).__name__, e)
    try:
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
    except OSError:
        pass
    print("ÉCHEC — " + m)


def etapes_restantes(t, n):
    """Rend la liste ordonnée des étapes non témoignées : (étape, arguments, témoin attendu).

    ① RÔLE — Reprendre où la chaîne s'est arrêtée.
    ② CONTEXTE D'APPEL — `executer`, une fois.
    ③ ENTRÉE — `t` : les témoins (`V.temoins`) ; `n` : le nombre de tranches. Exemple : t vide, n = 3 → preparer,
      decliner, jouer 0 3, jouer 1 3, jouer 2 3, assembler, trier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE liste de triplets.
    [rend: 1]
    ⑥ TRAITEMENT — l'ordre de l'enchaîneur (A-919) ; les témoins viennent de E.FAITE, et D.TEMOIN_DE_TRANCHE
      (« 2-tranche-<k> ») pour une tranche ; une étape est gardée si son témoin manque.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — l'enchaîneur refuse une étape déjà faite : la relancer ferait échouer une reprise.
    ⑨ CE QUI CLOCHE — la forme du témoin de tranche est lue chez DECOUPER (R-708), qui la confronte au texte de
      l'enchaîneur en tête de son `main` : ce contrôle ne tourne pas quand le lanceur tourne seul.
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    tout = [("preparer", (), E.FAITE["preparer"]), ("decliner", (), E.FAITE["decliner"])]
    tout += [("jouer", (str(k), str(n)), D.TEMOIN_DE_TRANCHE % k) for k in range(n)]
    tout += [("assembler", (), E.FAITE["assembler"]), ("trier", (), E.FAITE["trier"])]
    return [x for x in tout if x[2] not in t]


def consulter_le_carnet(racine, sid, ch, etat, carnet, rejeu):
    """Cherche au carnet le calcul qui va être joué ; rend None si le jeu peut partir, sinon le code de sortie.

    ① RÔLE — Ne pas dépenser des heures de calcul pour un résultat que l'on a déjà (A-768 ③).
    ② CONTEXTE D'APPEL — `executer`, une fois, juste avant la première tranche à jouer, ici ou sur GitHub.
    ③ ENTRÉE — `racine`, `sid`, `ch`, `etat` ; `carnet` : le clone par lequel le lire, ou None ; `rejeu` : la raison de
      --rejeu-voulu=, ou None.
    ④ CONDITIONS D'ENTRÉE — Les étapes preparer et decliner sont faites.
    ⑤ SORTIE — UNE valeur : None · 1 refus (même calcul déjà au carnet, ou code changé en cours de chaîne) · 2 carnet
      injoignable ou illisible.
      [rend: 1]
    ⑥ TRAITEMENT — ① les empreintes du calcul, relevées maintenant · ② des tranches déjà jouées dans cette chaîne : les
      empreintes doivent être celles inscrites à leur départ ; aucune d'inscrite (chaîne commencée avant le carnet) → code
      et données INCONNUS · ③ `CARNET.chercher` : un même calcul sans raison de rejeu, donnée ici ou à un appel
      précédent → refus qui nomme l'identifiant, la date et la commande pour lire le résultat ; un calcul qui n'en diffère
      que par le code ou les données → affiché avec les fichiers changés, le jeu part · ④ empreintes et raison écrites
      dans l'état.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une REPRISE passe : un lancement interrompu n'est pas au carnet, qui ne porte que des résultats finis ; et
      la raison d'un rejeu vit dans l'état, elle n'est pas redemandée.
    ⑨ CE QUI CLOCHE — Une chaîne interrompue dont une AUTRE copie a fini le même calcul entre-temps est refusée : le
      résultat existe.
    ⑩ EFFET — Écrit l'état ; affiche ; lit le dépôt distant.
    ⑪ TERMINAISON — Rend la main ; chaque appel de git au réseau est borné par le carnet.
      [sort: non]
    """
    note = etat.setdefault("carnet", {})
    try:
        import TENIR_LE_CARNET_DES_RESULTATS as CARNET
        if carnet is None:
            raise V.Impossible("aucun clone pour lire le carnet des résultats : ajouter %s<clone privé>" % OPTION_DU_CARNET)
        vues = CARNET.empreintes_du_lancement(racine, sid, ch)
        if any(e.startswith("2-tranche-") for e in V.temoins(ch)):
            avant = note.get("empreintes")
            if avant is None:
                print("CARNET : chaîne commencée avant le carnet, le code de ses premières tranches est %s" % CARNET.INCONNU)
                vues.update(empreinte_du_code=CARNET.INCONNU, empreinte_des_donnees=CARNET.INCONNU, detail=[])
            elif avant["empreinte_du_code"] == CARNET.INCONNU:
                vues = avant
            elif any(avant[k] != vues[k] for k in CARNET.EMPREINTES_DU_MEME_CALCUL):
                m = "REFUS : %s changé(s) depuis les tranches déjà jouées de cette chaîne ; repartir d'une chaîne neuve" % (
                    ", ".join(k for k in CARNET.EMPREINTES_DU_MEME_CALCUL if avant[k] != vues[k]))
                ecrire_l_etat(ch, etat, "ÉCHEC", m)
                print(m)
                return 1
        memes, proches = CARNET.chercher(carnet, vues)
    except ImportError as e:
        m = "CARNET DES RÉSULTATS IMPOSSIBLE À CONSULTER (R-734), rien n'est joué : programme absent (%s)" % e
        ecrire_l_etat(ch, etat, "CONTRÔLE IMPOSSIBLE", m)
        print(m)
        return 2
    except (V.Impossible, OSError, RuntimeError) as e:
        m = CARNET.masquer("CARNET DES RÉSULTATS IMPOSSIBLE À CONSULTER (R-734), rien n'est joué : %s" % e)
        ecrire_l_etat(ch, etat, "CONTRÔLE IMPOSSIBLE", m)
        print(m)
        return 2
    for l, changes in proches:
        print("CARNET : mêmes réglages et mêmes cours déjà joués le %s, avec un autre code ou d'autres données (%s) — %s"
              % (l["joue_le"], ", ".join(changes), CARNET.ou_lire(l)))
    raison = rejeu or note.get("raison_du_rejeu")
    if memes and not raison:
        m = ("REFUS : TRANCHES DÉJÀ JOUÉES, mêmes réglages, cours, code de calcul et données — %s ; pour rejouer quand "
             "même : %s<raison>" % (" · ".join("%s (%s versions, joué le %s ; la règle du tri %s) : %s" % (
                 l["id_lancement"], l["versions"], l["joue_le"],
                 "n'a pas changé depuis" if l["empreinte_de_la_regle_du_tri"] == vues["empreinte_de_la_regle_du_tri"] else
                 "A CHANGÉ depuis ou est inconnue : seul le tri serait à refaire", CARNET.ou_lire(l)) for l in memes), REJEU))
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
        print(m)
        return 1
    note["empreintes"] = vues
    if memes:
        note["raison_du_rejeu"] = raison
        print("CARNET : REJEU VOULU de %s — %s" % (" ".join(l["id_lancement"] for l in memes), raison))
    else:
        note.pop("raison_du_rejeu", None)   # la raison d'un jeu précédent de cette chaîne ne vaut pas pour celui-ci
        print("CARNET : calcul jamais joué, le jeu peut partir")
    ecrire_l_etat(ch, etat, "EN COURS", "carnet des résultats consulté")
    return None


def ranger_au_carnet(ch, etat, carnet, vide=False):
    """Range au carnet les résultats et le tri de la chaîne ; rend None s'ils y sont, sinon le code de sortie.

    ① RÔLE — Qu'aucun résultat joué ne se perde (A-768 ③).
    ② CONTEXTE D'APPEL — `executer`, après le tri et avant le juge, à chaque appel : une chaîne déjà rangée ne l'est pas deux fois.
    ③ ENTRÉE — `ch`, `etat` ; `carnet` : le clone par lequel l'écrire, ou None ; `vide` : vrai quand l'enchaîneur
      vient de rendre le code « aucune opération », et seulement alors ; ce fait ne s'écrit PAS dans l'état.
    ④ CONDITIONS D'ENTRÉE — Les étapes assembler et trier ont leur témoin au journal.
    ⑤ SORTIE — UNE valeur : None, ou 2 (rien n'a pu être rangé).
      [rend: 1]
    ⑥ TRAITEMENT — les empreintes des résultats et du tri déjà notées « rangées » dans l'état : rien à faire, sans
      réseau ; sinon `CARNET.ranger` avec les empreintes et la raison gardées dans l'état, puis l'identifiant et ces
      empreintes notés dans l'état.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Avant le juge : son échec ne doit pas empêcher de garder les résultats. `vide` est un argument : écrit
      dans l'état, il survivait à une reprise qui jouait vraiment, et le vrai résultat était rangé vide (B1 de la
      relecture du 23-12-2026). Le raccourci « déjà rangé » ne sert pas à un résultat vide, qui n'a pas d'empreinte.
    ⑨ CE QUI CLOCHE — L'examen final n'écrit rien au carnet : son verdict vit sur la branche des regards.
    ⑩ EFFET — Pousse la branche du carnet ; écrit l'état ; affiche.
    ⑪ TERMINAISON — Rend la main ; chaque appel de git au réseau est borné par le carnet.
      [sort: non]
    """
    note = etat.setdefault("carnet", {})
    t = V.temoins(ch)
    a_ranger = [t.get(e, ("", ""))[1] for e in (E.FAITE["assembler"], E.FAITE["trier"])]
    if not vide and note.get("range") == a_ranger:   # relancée pour ④ ou ⑤, dépôt joignable ou non : le résultat y est déjà
        print("CARNET : %s déjà rangé" % note["id_lancement"])
        return None
    ecrire_l_etat(ch, etat, "EN COURS", "rangement au carnet des résultats")
    try:
        import TENIR_LE_CARNET_DES_RESULTATS as CARNET
        if carnet is None:
            raise V.Impossible("aucun clone pour écrire le carnet : ajouter %s<clone privé>" % OPTION_DU_CARNET)
        ligne, neuve = CARNET.ranger(carnet, ch, note.get("empreintes"), note.get("raison_du_rejeu", ""),
                                      vide=vide)
    except ImportError as e:
        m = "RÉSULTATS NON RANGÉS AU CARNET, le lancement est en échec : programme absent (%s)" % e
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
        print("ÉCHEC — " + m)
        return 2
    except (V.Impossible, OSError, ValueError, KeyError, RuntimeError) as e:
        m = CARNET.masquer("RÉSULTATS NON RANGÉS AU CARNET, le lancement est en échec (relancer la même commande pour "
                           "réessayer) : %s" % e)
        ecrire_l_etat(ch, etat, "ÉCHEC", m)
        print("ÉCHEC — " + m)
        return 2
    note.update(id_lancement=ligne["id_lancement"], range=a_ranger)
    print("CARNET : %s %s (%s versions)" % (ligne["id_lancement"], "rangé" if neuve else "déjà rangé", ligne["versions"]))
    return None


def faire_la_fiche(racine, sid, essai, ch, etat, carnet, vide=False):
    """Fait faire la fiche complète de la stratégie et l'ajoute au carnet ; note dans l'état ce qui l'en empêche.

    ① RÔLE — Que la fiche existe pour TOUTE stratégie jouée, version retenue ou non (A-787).
    ② CONTEXTE D'APPEL — `executer`, après `ranger_au_carnet`, avant le juge.
    ③ ENTRÉE — `racine`, `sid`, `essai`, `ch`, `etat` ; `carnet` : le clone par lequel l'écrire ; `vide` : vrai si la
      stratégie n'a produit aucune opération.
    ④ CONDITIONS D'ENTRÉE — Le lancement est au carnet, son identifiant dans l'état.
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — ① fiche déjà rangée pour ce lancement, son texte encore là → rien (effacé : refaite) · ② le programme FICHE, lancé par `E.lancer` ·
      ③ `CARNET.completer` · ④ l'état porte « fiche » : le lancement, et soit le nom du texte, soit la raison de l'échec.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un échec n'arrête pas le verdict : il se dit après lui (`rendre_la_fiche`). Avant le juge, parce que le
      juge ajoute des lignes au registre que le rejeu relit.
    ⑨ CE QUI CLOCHE — Relancer ne répare qu'un empêchement passager (réseau, délai). Un code ou une donnée changés depuis
      le jeu font échouer la fiche à chaque fois, et une fiche refaite autrement est refusée par le carnet, qui garde la
      première.
    ⑩ EFFET — Écrit la fiche dans la chaîne, pousse la branche du carnet, écrit l'état.
    ⑪ TERMINAISON — Rend la main ; bornée par DELAI_DE_LA_FICHE et par les délais du carnet.
      [sort: non]
    """
    ident = etat["carnet"].get("id_lancement") or ""
    if etat.get("fiche", {}).get("id_lancement") == ident and os.path.isfile(
            os.path.join(ch, etat["fiche"].get("texte") or "ABSENT")):
        return
    etat["fiche"] = {"id_lancement": ident}
    ecrire_l_etat(ch, etat, "EN COURS", "fiche complète de la stratégie")
    try:
        import TENIR_LE_CARNET_DES_RESULTATS as CARNET
        code = E.lancer(racine, ch, "lanceur/fiche", FICHE, ".", ch, *(["--aucune-operation"] if vide else []),
                        delai=DELAI_DE_LA_FICHE)
        if code != 0:
            with open(os.path.join(ch, "lanceur", "fiche.txt"), encoding="utf-8") as fh:
                dit = [l.strip() for l in fh if l.startswith(("FICHE REFUSÉE", "FICHE IMPOSSIBLE"))]
            raise V.Impossible("%s (code %d, sortie : lanceur/fiche.txt)" % (dit[-1] if dit else FICHE, code))
        fichiers = CARNET.fiche_de_la_chaine(ch, neuve=not vide)
        CARNET.completer(carnet, ident, fichiers)
        etat["fiche"]["texte"] = next(f for f in fichiers if f.startswith(C.PREFIXE_DE_LA_FICHE) and f.endswith(".txt") and C.SUFFIXE_DU_DETAIL not in f)
    except (ImportError, V.Impossible, OSError, ValueError, KeyError, RuntimeError) as e:
        import ENVOYER_LES_EPREUVES_SUR_GITHUB as ENVOI
        etat["fiche"]["echec"] = ENVOI.masquer("%s: %s" % (type(e).__name__, e))[:400]
    ecrire_l_etat(ch, etat, "EN COURS", "fiche complète : %s" % (etat["fiche"].get("echec") or "faite, au carnet"))


def rendre_la_fiche(ch, etat, code):
    """Imprime la fiche après le verdict, ou dit pourquoi elle manque ; rend le code de sortie du lancement.

    ① RÔLE — Que Jean-Luc reçoive la fiche AVEC le verdict.
    ② CONTEXTE D'APPEL — `executer`, en dernier.
    ③ ENTRÉE — `ch`, `etat` ; `code` : celui du verdict.
    ④ CONDITIONS D'ENTRÉE — `faire_la_fiche` a été appelée.
    ⑤ SORTIE — UNE valeur : `code`, ou 2 quand il valait 0 et que la fiche manque.
      [rend: 1]
    ⑥ TRAITEMENT — lire le texte et l'imprimer ; sinon dire l'échec, à l'écran et dans l'état.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : une fiche manquante ne passe jamais pour un lancement complet. Un code déjà mauvais est gardé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche ; écrit l'état si la fiche manque.
    ⑪ TERMINAISON — Rend la main ou lève OSError.
      [sort: non]
    """
    if "texte" in etat["fiche"]:
        with open(os.path.join(ch, etat["fiche"]["texte"]), encoding="utf-8") as fh:
            print("\n" + fh.read())
        return code
    m = ("FICHE COMPLÈTE NON FAITE (le verdict et les résultats sont gardés). Relancer la même commande la réessaie ; si le code ou les données "
         "ont changé depuis le jeu, cela ne suffit pas : rejouer la stratégie, ou déclarer la fiche impossible au carnet "
         "(--fiche-impossible) ; si elle l'est déjà, rien à faire : %s" % etat["fiche"]["echec"])
    print("❌ " + m)
    ecrire_l_etat(ch, etat, "CONTRÔLE IMPOSSIBLE" if code == 0 else etat["statut"], "%s ; %s" % (etat["message"], m))
    return code or 2


def executer(racine, sid, essai, n, declaration=None, maitre=False, depot=None, clone=None, carnet=None, rejeu=None):
    """Enchaîne les étapes restantes ; rend le code de sortie.

    ① RÔLE — Le cœur du lanceur.
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `racine` (absolu, sans .git), `sid`, `essai`, `n` (tranches ; None sous --sur-github= : calculé après
      ①) ; `declaration` : le texte de --famille-deja-jouee-declaree, ou None ; `maitre` : vrai sous
      `--cours-du-maitre` ; `depot` : le dépôt jugé (absolu) donné par --depot=, ou None ; `clone` : le clone privé de
      --sur-github= (absolu), ou None ; `carnet` : le clone par lequel lire et écrire le carnet des résultats, ou None ;
      `rejeu` : la raison de --rejeu-voulu=, ou None.
    ④ CONDITIONS D'ENTRÉE — `main` a vérifié les arguments et l'absence de .git.
    ⑤ SORTIE — UNE valeur : 0, 1, 2 ou 3 (voir ⑤ de l'en-tête).
    [rend: 1]
    ⑥ TRAITEMENT — voir ⑥ ② à ⑧ de l'en-tête ; chaque étape : `faire_une_etape`. Sous --sur-github= (n None) :
      les étapes d'avant « jouer » d'abord, puis N par `nombre_de_tranches` (capacité de MoulGen ; TropDeVersions →
      ÉCHEC, code 2) ; un N déjà fixé par `tranches_de_la_copie` qui en diffère → REFUS dit, jamais ignoré ; le plan
      écrit dans l'état ; le découpage comparé au journal, le fichier de la stratégie à jouer fixé ; dans la
      boucle, une étape dont le témoin est déjà au journal (reçue de GitHub) est sautée ; la première « jouer » : `ou_jouer`
      → « github » : `jouer_sur_github`, son code s'il n'est pas 0 ; « manque » : CONTRÔLE IMPOSSIBLE, code 2 ; une
      « jouer » restante sous « github » sans témoin → ÉCHEC (jamais jouée ici). Un Refus → ÉCHEC, code 1. Le carnet
      des résultats (A-768 ③) : `consulter_le_carnet` avant la première « jouer », `ranger_au_carnet` après la boucle ;
      leur code, s'ils en rendent un, arrête tout. La fiche complète (A-787) : `faire_la_fiche` après le carnet,
      `rendre_la_fiche` après le verdict. Une fiche sans aucune opération (code 4 de l'enchaîneur) arrête la
      chaîne comme avant (ÉCHEC, code 1), et ce résultat est rangé.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — A-965, A-919, A-777 et C12.
    ⑨ CE QUI CLOCHE — voir ⑨ de l'en-tête.
    ⑩ EFFET — l'enchaîneur écrit sous la chaîne ; ici l'état et les sorties.
    ⑪ TERMINAISON — rend la main, ou lève V.Impossible (délai, fichier illisible, famille inconnue), ValueError (état
      illisible).
    [sort: non]
    """
    ch = V.dossier(racine, sid, essai)
    os.makedirs(os.path.join(ch, "lanceur"), exist_ok=True)
    chemin_etat = os.path.join(ch, ETAT)
    if os.path.exists(chemin_etat):
        with open(chemin_etat, encoding="utf-8") as fh:
            etat = json.load(fh)
    else:
        etat = {"strategie": sid, "essai": essai, "etapes": []}
    etat["tranches"] = n
    # UNE RACINE D'ÉPREUVE NE LANCE RIEN (A-1696) : l'enchaîneur y permet un tableau raccourci ; rien ne doit en sortir vers le carnet
    import BANC_DES_STRATEGIES_SIMULEES as BANC
    if BANC.racine_jetable(racine)[0] is True:
        message = "REFUS, rien n'est lancé : %s est déclarée racine d'épreuve (jetable) ; une stratégie se teste dans le circuit" % racine
        ecrire_l_etat(ch, etat, "ÉCHEC", message)
        print(message)
        return 1
    # LA FICHE DE L'IDÉE (Jean-Luc, 26-12-2026 à 18h05) : le premier contrôle, il ne coûte rien.
    sans_fiche = FICHES.motif_sans_fiche(racine, sid)
    if sans_fiche:
        message = "REFUS, rien n'est lancé : " + sans_fiche
        ecrire_l_etat(ch, etat, "ÉCHEC", message)
        print(message)
        return 1
    # LE DÉCOUPAGE, LU DANS LE JOURNAL (L-3) : les tranches déjà témoignées doivent être celles du découpage en n.
    mele = V.decoupage_mele(ch, n) if n is not None else []
    if mele:
        message = "REFUS : --tranches=%d mêlerait deux découpages — %s" % (n, " · ".join(mele))
        ecrire_l_etat(ch, etat, "ÉCHEC", message)
        print(message)
        return 1
    # LA FAMILLE, AVANT ⓪ (L-4) : la garde de ④ (V.garde_de_famille) refuserait de toute façon ; la lire ici évite
    # de calculer ② pour rien.
    t = V.temoins(ch)
    if V.TEMOIN_DE_FAMILLE not in t:
        deja = V.famille_deja_jouee(racine, sid)
        if deja and not declaration:
            message = ("REFUS ④ avant ⓪ : la famille de %s est déjà jouée sur 2000-2023 (%s) — décision %s ; rien n'est "
                       "lancé ; pour juger quand même : --famille-deja-jouee-declaree=<qui, quand, mots>"
                       % (sid, " · ".join(deja), V.DECISION_FAMILLE))
            ecrire_l_etat(ch, etat, "ÉCHEC", message)
            print(message)
            return 1
        if deja:
            code = E.lancer(racine, ch, "lanceur/declarer", ENCHAINEUR, racine, sid, essai, "declarer", declaration,
                            delai=DELAI)
            if code != 0 or V.TEMOIN_DE_FAMILLE not in V.temoins(ch):
                ecrire_l_etat(ch, etat, "ÉCHEC", "déclaration de famille : l'enchaîneur a rendu le code %d" % code)
                print("ÉCHEC — déclaration de famille : code %d" % code)
                return 1
            etat["famille_deja_jouee_declaree"] = {"motifs": deja, "declaration": declaration}
            print("④ permis malgré une famille déjà jouée sur 2000-2023, sur déclaration : %s" % declaration)
        elif declaration:
            print("famille neuve : la déclaration n'est pas écrite (rien à lever)")
        t = V.temoins(ch)
    if E.FAITE["preparer"] not in t:
        m = reglages_non_valides(os.path.join(racine, *(TABLEAU_VALIDE % (sid, essai)).split("/")), sid, essai)
        if m:
            ecrire_l_etat(ch, etat, "ATTEND JEAN-LUC", ARRET_REGLAGES + " — " + " · ".join(m))
            print("%s — rien n'est lancé :\n  %s\n  proposition des réglages : python3 -B programmes/PREPARER_LES_"
                  "VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py %s %s donnees/combinatoires/"
                  "VOISINAGE.csv %s donnees/combinatoires" % (ARRET_REGLAGES, "\n  ".join(m),
                                                               C.REGISTRE_DES_STRATEGIES, sid, essai))
            return CODE_REGLAGES
    # LES COURS DE LA CHAÎNE (A-1076) : après ⓪, le journal fait foi ; une option qui le contredit est refusée.
    if E.FAITE["preparer"] in t:
        lus = E.options_de_cours(ch)
        print("COURS DE LA CHAÎNE (fixés à ⓪, journal) : %s" % (" ".join(lus) or E.MOT_DU_MAITRE))
        if maitre and lus:
            message = ("REFUS : %s demandé, mais la chaîne a été commencée sur %s — les cours ne changent pas en cours "
                       "de chaîne (A-1076)" % (MAITRE, " ".join(lus)))
            ecrire_l_etat(ch, etat, "ÉCHEC", message)
            print(message)
            return 1
        # LE SENS INVERSE (V1-3 de la relecture neuve du lot L1, 27-11-2026) : sans l'option, la chaîne est demandée
        # sur les 20 ans (le défaut) ; une chaîne commencée sur le maître (A-952, « 2024 et après ») est refusée aussi,
        # sinon sa reprise par la commande normale était jouée et jugée sur le maître sans un mot.
        if not maitre and not lus:
            message = ("REFUS : chaîne demandée sur les 20 ans (sans %s), mais commencée sur %s — les cours ne changent "
                       "pas en cours de chaîne (A-1076) ; relancer avec %s" % (MAITRE, E.MOT_DU_MAITRE, MAITRE))
            ecrire_l_etat(ch, etat, "ÉCHEC", message)
            print(message)
            return 1
    etat["cours_du_maitre_demande"] = bool(maitre)
    if clone:
        etat["sur_github"] = clone
    try:
        if n is None:   # ② SUR GITHUB (A-1559) : N se calcule sur ①, donc ⓪ ① d'abord
            # SEULES ⓪ ET ① : avec un découpage provisoire en 1, une tranche 0 déjà reçue rendrait « assembler »
            # restante (trouvé par G8b le 19-12-2026 : l'assemblage partait sans la tranche 2)
            for etape, args, temoin in etapes_restantes(t, 1):
                if etape not in ("preparer", "decliner"):
                    break
                code = faire_une_etape(racine, sid, essai, ch, etat, etape, args, temoin, maitre, None)
                if code is not None:
                    return code
            t = V.temoins(ch)
            fixe = tranches_de_la_copie(racine, sid, essai)
            # N PAR LA CAPACITÉ DE LA FAMILLE (B1-bis du superviseur R-759 du 20-12-2026) : jamais d'une mesure d'une
            # autre fiche ; en reprise, le N déjà fixé doit être celui-là — le découpage ne change pas en cours de chaîne
            try:
                n, plan = nombre_de_tranches(ch, T.famille(racine, FAMILLE_GENERIQUE)[0])
            except TropDeVersions as e:
                message = "TROP DE VERSIONS POUR UN ENVOI : %s" % e
                ecrire_l_etat(ch, etat, "ÉCHEC", message)
                print(message)
                return 2
            if fixe is not None and fixe != n:
                raise Refus("%s de la copie fixe %d tranches, la capacité de %s en donne %d (plan %s) — le découpage "
                            "ne change pas en cours de chaîne ; rien n'est envoyé" % (FICHIER_A_JOUER, fixe,
                                                                                    FAMILLE_GENERIQUE, n, plan))
            etat["plan_des_tranches"] = plan
            print("N %s (R-728) : %d tranches de %d versions au plus — %s" % (
                "CALCULÉ" if fixe is None else "RETROUVÉ", n, plan["versions_par_tranche"], plan))
            etat["tranches"] = n
            mele = V.decoupage_mele(ch, n)
            if mele:
                message = "REFUS : %d tranches calculées mêleraient deux découpages — %s" % (n, " · ".join(mele))
                ecrire_l_etat(ch, etat, "ÉCHEC", message)
                print(message)
                return 1
            fixer_la_strategie_a_jouer(racine, sid, essai, n, maitre)
        ou = None
        for etape, args, temoin in etapes_restantes(t, n):
            if etape == "jouer" and ou == "github" and temoin in V.temoins(ch):   # reçue par `jouer_sur_github`
                continue
            if etape == "jouer" and ou is None:
                code = consulter_le_carnet(racine, sid, ch, etat, carnet, rejeu)
                if code is not None:
                    return code
                ou, raison = ou_jouer(racine, clone, sid, essai)
                print(raison)
                etat["ou_jouer"] = {"ou": ou, "raison": raison}
                if ou == "manque":
                    ecrire_l_etat(ch, etat, "CONTRÔLE IMPOSSIBLE", raison)
                    return 2
                if ou == "github":
                    code = jouer_sur_github(clone, racine, sid, essai, n, ch, etat)
                    if code != 0:
                        return code
                    continue
            if etape == "jouer" and ou == "github":
                m = "étape jouer %s : témoin absent après la réception de GitHub — jamais jouée ici" % " ".join(args)
                ecrire_l_etat(ch, etat, "ÉCHEC", m)
                print("ÉCHEC — " + m)
                return 1
            code = faire_une_etape(racine, sid, essai, ch, etat, etape, args, temoin, maitre, ou)
            if code is not None:
                if etat["etapes"][-1]["code"] == C.CODE_RESULTAT_AUCUNE_OPERATION:   # un résultat : il va au carnet
                    message = etat["message"]
                    code = ranger_au_carnet(ch, etat, carnet, vide=True) or code
                    if code == 1:
                        faire_la_fiche(racine, sid, essai, ch, etat, carnet, vide=True)
                        ecrire_l_etat(ch, etat, "ÉCHEC", message + " — " + C.RESULTAT_AUCUNE_OPERATION)
                        rendre_la_fiche(ch, etat, code)
                return code
    except Refus as e:
        ecrire_l_etat(ch, etat, "ÉCHEC", "REFUS : %s" % e)
        print("REFUS — %s" % e)
        return 1
    code = ranger_au_carnet(ch, etat, carnet)
    if code is not None:
        return code
    faire_la_fiche(racine, sid, essai, ch, etat, carnet)
    return rendre_la_fiche(ch, etat, juger_les_retenues(racine, sid, essai, ch, etat, depot))


def tranches_de_la_copie(racine, sid, essai):
    """Rend N lu dans le fichier de la stratégie à jouer de la copie s'il porte cette chaîne, sinon None.

    ① RÔLE — La reprise sous --sur-github= : le N d'un appel précédent fait foi (le découpage ne change pas).
    ② CONTEXTE D'APPEL — `executer`.
    ③ ENTRÉE — `racine`, `sid`, `essai`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un entier, ou None (fichier absent).
    [rend: 1]
    ⑥ TRAITEMENT — fichier absent → None ; sinon D.lire_la_strategie_a_jouer(racine) ; autre stratégie ou autre essai
      → Refus.
    ⑦ UNITÉ — tranches.
    ⑧ POURQUOI — R-708 : la lecture est celle des machines.
    ⑨ CE QUI CLOCHE — ⑨ ② de l'en-tête (chemin recopié).
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève Refus ou ce que lève le lecteur.
    [sort: non]
    """
    if not os.path.exists(os.path.join(racine, *FICHIER_A_JOUER.split("/"))):
        return None
    lu = D.lire_la_strategie_a_jouer(racine)
    if (lu.get("strategie"), lu.get("essai")) != (sid, essai):
        raise Refus("%s de la copie porte %s %s, pas %s %s — une copie par chaîne" % (
            FICHIER_A_JOUER, lu.get("strategie"), lu.get("essai"), sid, essai))
    return int(lu["tranches"])


def faire_une_etape(racine, sid, essai, ch, etat, etape, args, temoin, maitre, ou):
    """Lance UNE étape par l'enchaîneur et la contrôle ; rend None si elle est faite, sinon le code de sortie.

    ① RÔLE — Le geste commun à chaque étape de la boucle d'`executer` (sorti de la boucle le 19-12-2026 pour servir
      aussi aux étapes d'avant le calcul de N sous --sur-github=).
    ② CONTEXTE D'APPEL — `executer`.
    ③ ENTRÉE — `racine`, `sid`, `essai`, `ch`, `etat` ; `etape`, `args`, `temoin` : un triplet d'`etapes_restantes` ;
      `maitre` ; `ou` : « local » ou None (écrit dans l'état).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None, ou 1 (échec, témoin absent) ou CODE_REGLAGES.
    [rend: 1]
    ⑥ TRAITEMENT — état « EN COURS » ; `E.lancer` de l'enchaîneur (sortie dans `<ch>/lanceur/<étape>.txt`) ; code ≠ 0
      → ÉCHEC, avec la fin de cette sortie dans le message (`ce_qui_a_ete_dit`) ; témoin absent → ÉCHEC ; après preparer, la validation relue sur la copie figée.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — A-965, A-919.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de l'enchaîneur ; écrit l'état.
    ⑪ TERMINAISON — Rend la main ; l'appel est borné (`DELAI`).
    [sort: non]
    """
    ecrire_l_etat(ch, etat, "EN COURS", "étape %s %s lancée" % (etape, " ".join(args)))
    debut, t0 = maintenant(), time.monotonic()
    options = [MAITRE] if etape == "preparer" and maitre else []
    nom = "lanceur/%s%s" % (etape, "_" + args[0] if etape == "jouer" else "")
    code = E.lancer(racine, ch, nom, ENCHAINEUR, racine, sid, essai, etape, *args, *options, delai=DELAI)
    etat["etapes"].append({"etape": etape, "arguments": list(args), "code": code, "ou": ou or "local",
                           "debut": debut, "secondes": round(time.monotonic() - t0, 1)})
    if code != 0:
        ecrire_l_etat(ch, etat, "ÉCHEC", "étape %s %s : l'enchaîneur a rendu le code %d"
                      % (etape, " ".join(args), code) + ce_qui_a_ete_dit(ch, nom))
        print("ÉCHEC — étape %s %s : l'enchaîneur a rendu le code %d" % (etape, " ".join(args), code))
        return 1
    if temoin not in V.temoins(ch):
        ecrire_l_etat(ch, etat, "ÉCHEC", "étape %s %s : code 0 mais sans témoin %s au journal"
                      % (etape, " ".join(args), temoin))
        print("ÉCHEC — étape %s : code 0 sans témoin %s" % (etape, temoin))
        return 1
    if etape == "preparer":
        m = reglages_non_valides(os.path.join(ch, V.temoins(ch)["0-variables-validees"][0]), sid, essai)
        if m:
            ecrire_l_etat(ch, etat, "ATTEND JEAN-LUC", ARRET_REGLAGES + " — copie figée : " + " · ".join(m))
            print("%s — copie figée non validée :\n  %s" % (ARRET_REGLAGES, "\n  ".join(m)))
            return CODE_REGLAGES
    return None


def ce_qui_a_ete_dit(ch, *noms):
    """Rend la fin de la première de ces sorties qui existe, pour le message d'une panne ; « » s'il n'y en a aucune.

    ① RÔLE — Garder dans l'état ce qu'un programme a écrit avant d'échouer : le séquenceur efface le dossier de la chaîne.
    ② CONTEXTE D'APPEL — `faire_une_etape`, quand l'enchaîneur ne rend pas 0 ; `juger_les_retenues`, pour une panne du jugement.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `noms` : des sorties, relatives à `ch`, sans « .txt », la plus parlante d'abord.
      Exemple : « e4/juge_<version> », puis « lanceur/juger_<version> ».
    ④ CONDITIONS D'ENTRÉE — Les sorties sont celles de CET essai (`juger_les_retenues` efface les anciennes ; E.lancer réécrit la sienne).
    ⑤ SORTIE — UNE valeur : « — il a dit : … », ou « ».
    [rend: 1]
    ⑥ TRAITEMENT — La première qui existe : ses trois dernières lignes et ses deux dernières qui disent un refus (MOTS_D_UN_REFUS), dans
      l'ordre du fichier, sans doublon, 110 caractères chacune. Vide : « », la suivante n'est pas lue.
    ⑦ UNITÉ — Caractères.
    ⑧ POURQUOI — Superviseur R-759 du 01-01-2027, troisième passage, D3 : le message renvoyait à « sortie : lanceur/ », un dossier effacé ;
      et un refus de l'enchaîneur AVANT le juge n'a pas de sortie du juge.
    ⑨ CE QUI CLOCHE — Recopie ce qui est écrit, chiffres compris. J1PREP et l'examen final ne l'emploient pas, exprès : une erreur de git y
      porterait une adresse avec jeton.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main, ou lève OSError.
    [sort: non]
    """
    for nom in noms:
        if os.path.exists(os.path.join(ch, nom + ".txt")):
            with open(os.path.join(ch, nom + ".txt"), encoding="utf-8", errors="replace") as fh:
                lignes = [" ".join(l.split()) for l in fh if l.strip()]
            garder = set(range(len(lignes))[-3:]) | set([i for i, l in enumerate(lignes) if MOTS_D_UN_REFUS.search(l)][-2:])
            return " — il a dit : " + " | ".join(lignes[i][:110] for i in sorted(garder)) if garder else ""
    return ""


def sortie_du_juge(ch, ident):
    """Rend le chemin de la sortie du juge pour une version (écrite par l'enchaîneur, étape « juger »).

    ① RÔLE — Un seul endroit pour ce chemin.
    ② CONTEXTE D'APPEL — `juger_les_retenues` (l'effacer), `motif_du_refus` (la lire).
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `ident` : la version.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin.
    [rend: 1]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — Le nom est recopié de l'enchaîneur.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    return os.path.join(ch, "e4", "juge_%s.txt" % ident)


def motif_du_refus(ch, ident):
    """Rend, en une ligne, pourquoi le juge a REFUSÉ une version ; « » s'il ne l'a pas refusée : il est tombé, ou n'a pas tourné.

    ① RÔLE — Distinguer un refus d'une panne, et garder le motif : le séquenceur efface le dossier de la chaîne.
    ② CONTEXTE D'APPEL — `juger_les_retenues`, pour une version dont le jugement a rendu 1.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `ident` : la version.
    ④ CONDITIONS D'ENTRÉE — La sortie d'un jugement précédent a été effacée.
    ⑤ SORTIE — UNE valeur : le motif, ou « ».
    [rend: 1]
    ⑥ TRAITEMENT — La sortie du juge ; si JOUER_LES_VERSIONS.seul_empechement_sans_stop n'y reconnaît pas LE refus connu (fiche « sans
      stop », cours disparu) : « » ; sinon ses deux dernières lignes qui disent un refus (MOTS_D_UN_REFUS), 260 caractères chacune.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — L'enchaîneur rend 1 quel que soit l'échec du juge : code 2, mémoire, plantage (superviseur R-759 du 01-01-2027, § 4).
      Exemple réel d'un refus (31-12-2026, CONNORS-DOUBLE-7-LIVRE) : « TEST EN SUPPOSANT LE PIRE (A-1388) : NON FAIT — fiche « sans
      stop » : 37 position(s) detenue(s) quand le cours disparait ». On reconnaît le refus, pas les pannes : une liste de pannes en
      oublierait toujours une (même superviseur, troisième passage, D2).
    ⑨ CE QUI CLOCHE — Un refus d'une autre forme, ou une phrase du juge changée, se lit comme une panne : arrêt à la première version, motif gardé.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    if not os.path.exists(sortie_du_juge(ch, ident)):
        return ""
    with open(sortie_du_juge(ch, ident), encoding="utf-8", errors="replace") as fh:
        sortie = fh.read()
    import JOUER_LES_VERSIONS as JV   # la lecture du seul refus connu vit là (R-708)
    if not JV.seul_empechement_sans_stop(sortie, ident):   # dans le doute : une panne
        return ""
    lignes = [" ".join(l.split()) for l in sortie.splitlines() if l.strip()]
    return " | ".join(l[:260] for l in [l for l in lignes if MOTS_D_UN_REFUS.search(l)][-2:])


def juger_les_retenues(racine, sid, essai, ch, etat, depot=None):
    """Le juge, par l'enchaîneur, pour chaque version retenue par le tri et non encore jugée ; rend le code.

    ① RÔLE — Faire ④ sans choisir à la place de Jean-Luc : TOUTES les versions retenues ; puis ⑤, l'examen final.
    ② CONTEXTE D'APPEL — `executer`, quand le tri est témoigné.
    ③ ENTRÉE — `racine` ; `sid` ; `essai` ; `ch` : le dossier de la chaîne ; `etat` : le dictionnaire d'état ;
      `depot` : le dépôt jugé (absolu), ou None.
    ④ CONDITIONS D'ENTRÉE — le témoin « 3-trier » est au journal ; la famille a été lue avant ⓪ par `executer`.
    ⑤ SORTIE — UNE valeur : 0 toutes jugées à ④ (et, sous `depot`, l'examen final rendu) · 1 refus (dont celui de la
      garde de famille de l'enchaîneur, et ceux de l'étape verdict) ou juge en échec.
    [rend: 1]
    ⑥ TRAITEMENT — ① les versions du tri (`V.lire`), dans l'ordre · ② pour chacune sans témoin « 4-juger-<version> » :
      l'enchaîneur « juger » (sa garde, `V.motifs`, refait la garde de famille) ; code 1 ET le refus connu du juge : REFUSÉE,
      son motif gardé (`motif_du_refus`, clé `versions_refusees`), et la suivante est jugée (A-1701 ①) ; toute autre panne, ou témoin
      absent → ÉCHEC aussitôt, avec ce qui a été dit (`ce_qui_a_ete_dit` : le juge, sinon l'enchaîneur) ; les deux anciennes sorties sont
      effacées avant chaque jugement ; après la dernière, une seule refusée → ÉCHEC, code 1 : l'examen n'est ni lancé ni mis en attente, comme avant ·
      ③ sans `depot`, ou examen fermé par la fiche mère du dépôt jugé (`JUGER_UNE_FICHE._examen_ferme`, A-1647, avant
      J1PREP) : état TERMINÉ avec EN_ATTENTE_DE_L_EXAMEN ou la raison du verrou (clé `examen_final`), affiché · ④ avec `depot` : si
      le témoin E.TEMOIN_DU_VERDICT manque, D'ABORD J1PREP AUTOMATIQUE (POSEUR, borné par DELAI_DE_J1PREP ; code ≠ 0
      → ÉCHEC, l'examen n'est pas lancé ; A-1377 ③), PUIS l'enchaîneur « verdict <depot> » (borné par
      DELAI_DU_VERDICT), code ≠ 0 ou témoin absent → ÉCHEC ; puis état TERMINÉ, `examen_final` = « RENDU : <fichier> ».
    ⑦ UNITÉ — un nombre de versions.
    ⑧ POURQUOI — A-775 (méthode de Jean-Luc, en substance : « rejouer TOUTES les sélectionnées sur les 30 % ») ; A-777 et C12 ;
      A-1375 (Jean-Luc, 10-12-2026 à 13h01) : l'examen final suit l'entraînement, par un seul chemin ; A-1377 ③
      (Jean-Luc, 10-12-2026 à 17h33, « 1 ») : J1PREP devient automatique — sans lui, ⑤ ne suivait ④ qu'après un
      commit, une relecture de Cowork et une installation faits à la main.
    ⑨ CE QUI CLOCHE — ⑨ ⑥ à ⑧ de l'en-tête.
    ⑩ EFFET — l'enchaîneur ajoute une fiche par version au registre de la racine ; à ⑤, la porte inscrit le regard et
      le verdict sur la branche des regards du dépôt jugé ; écrit l'état ; affiche.
    ⑪ TERMINAISON — rend la main, ou lève V.Impossible ; chaque appel est borné par `E.lancer`.
    [sort: non]
    """
    retenues = [r["id_version"] for r in V.lire(os.path.join(ch, V.temoins(ch)[E.FAITE["trier"]][0]), ["id_version"])]
    refusees = etat["versions_refusees"] = {}
    for ident in retenues:
        temoin = "4-juger-%s" % ident
        if temoin in V.temoins(ch):
            continue
        ecrire_l_etat(ch, etat, "EN COURS", "étape juger %s lancée" % ident)
        # un vieux motif ne doit pas expliquer une panne neuve
        for vieille in (sortie_du_juge(ch, ident), os.path.join(ch, "lanceur", "juger_%s.txt" % ident)):
            if os.path.exists(vieille):
                os.remove(vieille)
        debut, t0 = maintenant(), time.monotonic()
        code = E.lancer(racine, ch, "lanceur/juger_%s" % ident, ENCHAINEUR, racine, sid, essai, "juger", ident,
                        delai=DELAI)
        etat["etapes"].append({"etape": "juger", "arguments": [ident], "code": code, "ou": "local", "debut": debut,
                               "secondes": round(time.monotonic() - t0, 1)})
        motif = motif_du_refus(ch, ident) if code == 1 else ""
        if motif:   # A-1701 ① : un refus n'empêche pas de juger les autres ; une panne, si
            refusees[ident] = motif
            continue
        if code != 0 or temoin not in V.temoins(ch):
            message = "étape juger %s : l'enchaîneur a rendu le code %d%s" % (
                ident, code, "" if code else " sans témoin %s" % temoin) + ce_qui_a_ete_dit(ch, "e4/juge_%s" % ident, "lanceur/juger_%s" % ident)
            ecrire_l_etat(ch, etat, "ÉCHEC", message)
            print("ÉCHEC — " + message)
            return 1
    if refusees:
        message = "étape juger : %d version(s) refusée(s) sur %d retenue(s)%s ; l'examen reste fermé — %s" % (
            len(refusees), len(retenues), ", les autres sont jugées" if len(refusees) < len(retenues) else "", " ; ".join("%s : %s" % x for x in refusees.items()))
        ecrire_l_etat(ch, etat, "ÉCHEC", message)
        print("ÉCHEC — " + message)
        return 1
    message = "%s — %d version(s) retenue(s) par ③, toutes jugées" % (FIN, len(retenues))
    # ⑤ L'EXAMEN FINAL (A-1375) : juste après ④, sur le dépôt jugé ; sans dépôt, l'arrêt est DIT, jamais tu
    # L'EXAMEN FERMÉ (A-1647) : la mère, lue au dépôt jugé AVANT J1PREP, qui pousserait la chaîne pour rien ; la porte relit
    attente = EN_ATTENTE_DE_L_EXAMEN if depot is None else ""
    if depot is not None and E.TEMOIN_DU_VERDICT not in V.temoins(ch):
        import JUGER_UNE_FICHE as P     # chargé ici seulement : le verrou vit là (R-708)
        fiches = C.lire_les_fiches(depot)
        attente = P._examen_ferme(depot, fiches, fiches.get(sid) or {})
    if attente:
        etat["examen_final"] = attente
        ecrire_l_etat(ch, etat, "TERMINÉ", message + " ; " + attente)
        print(message)
        print(attente)
        return 0
    if E.TEMOIN_DU_VERDICT not in V.temoins(ch):
        # J1PREP AUTOMATIQUE (A-1377 ③, décision de Jean-Luc du 10-12-2026 à 17h33) : la chaîne, les fiches marquées,
        # les relevés des séries et les déclarations posés sur la branche principale du dépôt jugé, sous les contrôles
        # du poseur, juste avant ⑤ ; déjà posés → le poseur ne refait rien et le dit
        ecrire_l_etat(ch, etat, "EN COURS", "J1PREP automatique lancé (dépôt %s)" % depot)
        debut, t0 = maintenant(), time.monotonic()
        code = E.lancer(racine, ch, "lanceur/j1prep", POSEUR, racine, depot, sid, essai, delai=DELAI_DE_J1PREP)
        etat["etapes"].append({"etape": "j1prep", "arguments": [depot], "code": code, "ou": "local", "debut": debut,
                               "secondes": round(time.monotonic() - t0, 1)})
        if code != 0:
            m = "J1PREP automatique (A-1377 ③) : le poseur a rendu le code %d (sortie : lanceur/j1prep.txt) — " \
                "l'examen final n'est pas lancé" % code
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print("ÉCHEC — " + m)
            return 1
        ecrire_l_etat(ch, etat, "EN COURS", "étape verdict lancée (examen final, dépôt %s)" % depot)
        debut, t0 = maintenant(), time.monotonic()
        code = E.lancer(racine, ch, "lanceur/verdict", ENCHAINEUR, racine, sid, essai, "verdict", depot,
                        delai=DELAI_DU_VERDICT)
        etat["etapes"].append({"etape": "verdict", "arguments": [depot], "code": code, "ou": "local", "debut": debut,
                               "secondes": round(time.monotonic() - t0, 1)})
        if code != 0 or E.TEMOIN_DU_VERDICT not in V.temoins(ch):
            m = "étape verdict (⑤, examen final) : l'enchaîneur a rendu le code %d%s (sortie : lanceur/verdict.txt)" % (
                code, "" if code else " sans témoin %s" % E.TEMOIN_DU_VERDICT)
            ecrire_l_etat(ch, etat, "ÉCHEC", m)
            print("ÉCHEC — " + m)
            return 1
    etat["examen_final"] = "RENDU : %s" % V.temoins(ch)[E.TEMOIN_DU_VERDICT][0]
    message += " ; ⑤ examen final rendu (%s)" % V.temoins(ch)[E.TEMOIN_DU_VERDICT][0]
    ecrire_l_etat(ch, etat, "TERMINÉ", message)
    print(message)
    return 0


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, refuser un dépôt, convertir les erreurs en code 2.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : exemple `[…, "/dev/shm/x/depot", "C5E10-OBS-V1", "E01", "--tranches=5"]`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1, 2 ou 3.
    [rend: 1]
    ⑥ TRAITEMENT — ① 3 arguments, au plus une fois « --tranches=N » (N de 1 à 99), au plus une fois
      « --famille-deja-jouee-declaree=<texte non vide> », au plus une fois « --cours-du-maitre » et au plus une fois
      « --depot=<chemin non vide> », au plus une fois « --sur-github=<chemin non vide> », « --tranches » jamais
      avec « --sur-github » (R-728 : N se calcule), au plus une fois « --carnet=<chemin non vide> » (jamais avec
      « --sur-github », dont le clone sert au carnet) et « --rejeu-voulu=<raison non vide> », aucune autre option, sinon usage et 2 · ② racine absente ou portant .git → 2 ; sous --sur-github= :
      `clone_propre` non vide → 2 · ③ `executer` (n None sous --sur-github=) · ④ V.Impossible, OSError, ValueError,
      KeyError, IndexError → 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner ne rend jamais 0 ; A-861 : jamais dans un dépôt.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — voir l'en-tête.
    ⑪ TERMINAISON — rend la main ; `__main__` passe le code à `sys.exit`.
    [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    tr = [a[len("--tranches="):] for a in argv[1:] if a.startswith("--tranches=")]
    dec = [a[len(DECLARER):].strip() for a in argv[1:] if a.startswith(DECLARER)]
    maitre = argv[1:].count(MAITRE)
    dep = [a[len(DEPOT):].strip() for a in argv[1:] if a.startswith(DEPOT)]
    gh = [a[len(SUR_GITHUB):].strip() for a in argv[1:] if a.startswith(SUR_GITHUB)]
    car = [a[len(OPTION_DU_CARNET):].strip() for a in argv[1:] if a.startswith(OPTION_DU_CARNET)]
    rej = [a[len(REJEU):].strip() for a in argv[1:] if a.startswith(REJEU)]
    autres = [a for a in argv[1:] if a.startswith("--") and not a.startswith((
        "--tranches=", DECLARER, DEPOT, SUR_GITHUB, OPTION_DU_CARNET, REJEU)) and a != MAITRE]
    n = int(tr[0]) if len(tr) == 1 and tr[0].isdigit() else None
    if len(pos) != 3 or autres or len(tr) > 1 or len(dec) > 1 or (tr and not (n and 1 <= n <= 99)) or \
            (dec and not dec[0]) or maitre > 1 or len(dep) > 1 or (dep and not dep[0]) or len(gh) > 1 or \
            (gh and not gh[0]) or (gh and tr) or len(car) > 1 or (car and not car[0]) or (car and gh) or \
            len(rej) > 1 or (rej and not rej[0]):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine, sid, essai = os.path.abspath(pos[0]), pos[1], pos[2]
    if not os.path.isdir(racine) or os.path.lexists(os.path.join(racine, ".git")):
        print("ARRÊT : %s absent ou porteur de .git — la moulinette ne tourne que sur une copie (A-861)" % racine)
        return 2
    try:
        clone = os.path.abspath(gh[0]) if gh else None
        if clone:
            m = clone_propre(clone)
            if m:
                print("ARRÊT (--sur-github) : " + " · ".join(m))
                return 2
        elif n is None:
            import FABRIQUER_LE_CIRCUIT_PUBLIC as F
            n = F.LARGEUR_DES_CIRCUITS_LONGS
        return executer(racine, sid, essai, n, dec[0] if dec else None, maitre=bool(maitre),
                        depot=os.path.abspath(dep[0]) if dep else None, clone=clone,
                        carnet=os.path.abspath(car[0]) if car else clone, rejeu=rej[0] if rej else None)
    except (V.Impossible, OSError, ValueError, KeyError, IndexError) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
