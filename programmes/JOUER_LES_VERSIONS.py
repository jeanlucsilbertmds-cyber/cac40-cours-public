#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JOUER_LES_VERSIONS.py — Jeu 08-10-2026 (Paris)
EN ESSAI · outil · Rôle : rejouer chaque version d'une combinatoire avec le vrai juge des stratégies.
Quand l'appeler : à la main, après DECLINER_LES_STRATEGIES.

USAGE
    python3 JOUER_LES_VERSIONS.py <racine_du_depot> <combinatoire> <fichier_resultats> [--cours=<fichier>]
    exemple :
    python3 programmes/JOUER_LES_VERSIONS.py . \
        donnees/combinatoires/COMBINATOIRE_C5E10-OBS-V1_E01.csv \
        donnees/combinatoires/RESULTATS_C5E10-OBS-V1_E01.csv
    --cours=<fichier, relatif à la racine> : jouer sur un autre fichier de cours que le
    fichier maître, par exemple l'historique des 20 ans (plan V7, bloc 5l ⑤) ; la même
    option que le juge des stratégies, lue et refusée de la même façon, et passée au
    juge pour son calibrage. Sans l'option, le fichier maître, comme avant.
    --essai-sans-regard : un ESSAI DÉCLARÉ (A-863, décision de Jean-Luc du 16-11-2026 à
    20h46), sans regard unique consommé ni inscription : refusé en 2 si la racine porte
    .git, si la combinatoire porte plus d'une version, si la fiche n'est identique à aucune
    fiche de CONTRATS.FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE (`jeton_d_essai` du juge),
    si la version jouée n'a pas l'empreinte des réglages de la fiche (avant tout jeu), ou
    si elle ne retrouve pas la fiche (mineur M5 du relecteur neuf du 16-11-2026) ;
    chaque ligne écrite commence par « ESSAI — NI RÉSULTAT NI SÉLECTION », et le fichier
    de résultats porte la colonne `statut_d_essai`, que le tri refuse.

    --types-figes=<case> (lot M, 03-12-2026, E2-1, E2-5) : le découpage figé des types de marché à lire, écrit comme la
    case `epoques` d'une déclaration (« TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> ») ; sans l'option, celui du
    contrat (CONTRATS.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE, le figé du lot T, A-1222).

    --types-de-la-declaration (lot R3A, 03-12-2026, A-1197 ; passée TOUJOURS par l'enchaîneur) : le figé est celui que
    NOMME la case `epoques` de la déclaration datée de la stratégie (la mère), la case que lit la porte du juge ; une
    déclaration absente, ou une case qui ne nomme pas de figé, arrête le jeu en disant pourquoi. Avec --types-figes= :
    refusé (deux sources pour un même figé).

    --dire-la-partie-de-reglage (31-12-2026 ; passée par l'enchaîneur à l'étape ④) : tous les contrôles et le calcul des
    bornes de la partie de réglage, la ligne CONTRATS.LIGNE_DE_LA_PARTIE_JOUEE écrite, puis arrêt en 0 AVANT le calibrage :
    rien n'est joué, aucun fichier de résultats n'est écrit. Avec --tranche= ou --essai-sans-regard : refusé.

    --tranche=<k>/<N> (A-919, 19-11-2026) : ne jouer que la tranche k (0 … N-1) de la combinatoire,
    coupée en N parts contiguës dans l'ordre du fichier (la dernière peut être plus courte) ; la combinatoire
    reste ENTIÈRE et contrôlée entière, chaque ligne écrite porte `versions_dans_l_essai` = la combinatoire
    entière, et le témoin de résultats n'est comparé que sur les versions jouées ; l'assemblage le compare ENTIER
    (relecteur du 19-11-2026, I2). Un fichier de tranche ne se
    trie pas seul (le tri exige autant de lignes que `versions_dans_l_essai`) : il s'assemble.
    python3 JOUER_LES_VERSIONS.py --assembler <combinatoire> <fichier_resultats> <tranche> [<tranche> ...]
        [--cours=<fichier>] :
    réunit les fichiers de tranche en UN fichier de résultats, dans l'ordre de la combinatoire ; refuse (1)
    si une version manque ou est en double, si une colonne n'est pas celle du contrat, si une colonne
    commune au tri porte plus d'une valeur, si l'ensemble diffère du témoin de résultats entier, et, avec --cours=, si une tranche a été jouée sur
    un autre fichier de cours (A-1076, 27-11-2026). Raison : une moulinette entière dépasse les 10 minutes par appel
    (consigne du 19-11-2026) ; le découpage vit ICI, une seule fois (superviseur R-759 du 19-11-2026, R-708).

CE QUE CE PROGRAMME EST DANS LA CHAÎNE (action A-541 du BACKLOG)
    ⓪ PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES propose les réglages ;
    Jean-Luc valide · ① DECLINER_LES_STRATEGIES fabrique les versions ·
    ② CE PROGRAMME les rejoue en appelant `jouer` du juge des stratégies, sans rien
    recalculer lui-même · ③ TRIER_LES_VARIANTES (écrit le 11-11-2026, lit le fichier
    de résultats de ce programme) · ④ `juger`.

① RÔLE — Donner, pour chaque version figée d'une stratégie, le résultat qu'elle
  aurait eu sur la période de sa fiche : nombre d'opérations, réussite, gain net.
  C'est la matière que le tri et le jugement examineront.
② CONTEXTE D'APPEL — À la main, par le Chat. Aucune tâche automatique ne l'appelle.
③ ENTRÉE — La ligne de commande, trois arguments : la racine d'un dépôt (registre
  des stratégies, fichier maître des cours, référentiel, modules de signal et de
  positions, témoin du golden) ; une combinatoire écrite par DECLINER ; le chemin
  du fichier de résultats, qui ne doit pas exister. Une option facultative,
  `--cours=<fichier>` : le fichier de cours à jouer, relatif à la racine ; et
  `--essai-sans-regard` (voir l'usage) ; toute autre option, ou celle-ci mal écrite,
  arrête tout (comme le juge, 27-10-2026).
④ CONDITIONS D'ENTRÉE — ① la combinatoire n'est pas vide, toutes ses lignes
  portent la même stratégie et le même essai, ses identifiants sont uniques, et
  son nombre de lignes égale la colonne `versions_dans_l_essai`, aucun univers
  n'écrit deux fois la même valeur · ② une seule
  version y est marquée identique à la fiche · ③ la fiche existe au registre (sa
  DERNIÈRE ligne fait foi, n°83) ; elle et CHAQUE version fusionnée suivent le
  contrat de stratégie (A-923 ; les versions depuis le 20-11-2026) · ④ le juge des stratégies, lancé seul sur cette fiche, se calibre sur
  le témoin du golden et rend le même résultat que ce programme · ⑤ chaque
  version, une fois fusionnée, est lue par le juge avec ses propres réglages ·
  ⑥ les cours de CHAQUE valeur vont assez loin après le début de la période pour
  laisser, après la FIN CALCULÉE (voir ⑥ du traitement), l'horizon CHIFFRÉ le plus long
  plus la séance d'achat (une durée « aucune » n'a pas d'échéance : aucune marge ne la
  couvre, elle est dite à l'écran ; ses positions encore ouvertes à la fin des cours sont
  mises à part, hors du total, depuis la décision de Jean-Luc du 12-11-2026 à 09h18, et
  comptées dans les deux colonnes « à part » des résultats) · ⑦ si un témoin de résultats
  existe, chaque version le retrouve · ⑧ le fichier nommé par `--cours=` existe ·
  ⑨ LA COUVERTURE (A-1076 ②, depuis le 27-11-2026) : la première séance des cours lus
  n'est pas plus d'un mois de calendrier après le début déclaré par la fiche, ni la
  dernière plus d'un mois avant sa fin (`couverture_des_cours`) ; la période et le
  nombre de séances réellement lus sont affichés à chaque lancement (ligne « COURS LUS »).
  Le moindre manquement arrête tout, avant ou pendant le jeu.
⑤ SORTIE — UNE valeur : le code de sortie, 0 quand toutes les versions sont
  jouées et écrites, 1 sinon (dont une fiche relue, depuis le 19-11-2026, ou une
  version fusionnée, depuis le 20-11-2026, qui ne suit pas le contrat de stratégie) ;
  2 quand le contrat n'a pas pu être contrôlé (R-734) — référentiel, MODULE_POSITIONS.py,
  barème des frais ou donnees/VALEURS_TTF.csv absents ou illisibles : depuis le
  20-11-2026, ce contrôle vient AVANT le calibrage, qui ne peut donc plus masquer
  ce 2 par un 1 ; 2 aussi pour un essai déclaré refusé (A-863).
  [rend: 1]
⑥ TRAITEMENT — ① lire la ligne de commande et contrôler la combinatoire ·
  ①bis (depuis le 20-11-2026, AVANT le calibrage) importer le juge du dépôt, lire la
  fiche par `fiches_du_registre` du contrat (sa DERNIÈRE ligne, n°83, depuis le
  05-11-2026), charger le module de positions, passer la fiche PUIS CHAQUE VERSION
  fusionnée au contrat de stratégie (`manques_du_contrat`, A-923 ;
  `refus_des_versions`) · ①ter (depuis le 27-11-2026, AVANT le calibrage) lire les cours par
  le lecteur unique du juge, afficher la période et le nombre de séances lus, et refuser une
  couverture insuffisante (`couverture_des_cours`, A-1076) ; sur le fichier des 20 ans, refuser aussi une fiche qui ne
  les déclare pas (`fiche_couvre_le_fichier`, V1-1, 27-11-2026) · ①quater (27-11-2026, lot L1-CORR, A-1078 :
  R-505 v2, étape 3, « la moulinette joue toutes les versions déclarées sur les 70 % ») LA PARTIE DE RÉGLAGE : la
  frontière 70/30 sur les cours lus EN ENTIER (`frontiere_de_la_fiche`), la dernière séance gardée avant la bande pour
  l'horizon chiffré le plus long, ou celle du « sans délai » s'il n'y en a aucun (`MODULE_JUGEMENT.fin_de_la_partie_de_reglage`), les cours COUPÉS à cette séance
  avant tout jeu, la fin des achats calculée dans ce qui reste ; dans la fenêtre du regard unique, un jeton de réglage
  (`JUGE_DES_STRATEGIES.jeton_de_reglage`) ; depuis le 28-11-2026 (A-1106), une version « sans délai » est JOUÉE et
  coupée par la purge de `coupure_70_30` (opérations encore ouvertes avant la bande retirées des 70 %, puis 21 séances
  d'embargo) · ② lancer
  le juge des stratégies seul sur la fiche (avec le même `--cours=`, et depuis le 27-11-2026 l'option
  CONTRATS.OPTION_DE_LA_PARTIE_DE_REGLAGE : il ne lit que la partie de réglage et NE JUGE PAS) et exiger son
  calibrage · ③ charger les modules
  par les fonctions du juge · ④ jouer la fiche telle quelle et exiger le résultat
  que le juge vient d'afficher · ⑤ jouer la version identique et exiger le même
  résultat · ⑥ CALCULER LA FIN DE PÉRIODE UTILISABLE (`fin_utilisable`, plan V7,
  bloc 5g) : la plus tardive des dates, au plus la fin écrite dans la fiche, qui
  laisse à CHAQUE valeur jouée au moins « horizon le plus long + 1 » séances
  après elle ; puis recompter cette marge valeur par valeur ; si la fin calculée
  diffère de celle de la fiche, rejouer la fiche sur la période calculée ; refuser
  un recul de plus de séances que `recul_maximum` n'en permet (CALCULÉ depuis le 27-11-2026 : le délai chiffré le
  plus long des versions + 1, A-1100 ; il était lu dans un fichier provisoire de 26 séances) ;
  demander la frontière 70/30 à `frontiere_de_la_fiche` du module de jugement ·
  ⑦ pour chaque version : fusionner, contrôler la fusion, jouer sur la période
  calculée, la couper par la même coupure (`partie_de_reglage`), écrire une ligne
  dans un fichier provisoire — chiffres de la période JOUÉE (depuis le 27-11-2026 : la partie de réglage, plus jamais
  la période entière) ET, colonnes « _70 », les mêmes par la coupure, les seules que le tri lit ; la version identique
  doit retrouver la fiche rejouée · ⑧ comparer au témoin de résultats s'il
  existe · ⑨ renommer le fichier provisoire en fichier final · ⑩ (lot SERIESK,
  28-11-2026) hors essai déclaré : la série quotidienne de chaque version (gain du compte
  valorisé chaque soir à la clôture, par `MODULE_COURBE_DU_COMPTE.courbe_du_compte`), sur
  la seule partie de réglage, écrite à côté des résultats (`series_des_versions`) ; le
  compte des essais par ressemblance (k, A-1082) la lit · ⑪ (lot M, 03-12-2026) AVANT le calibrage, les TYPES DE
  MARCHÉ de la partie de réglage : le découpage figé nommé (`lire_les_types_de_marche`, par la lecture du juge
  `MODULE_JUGEMENT.lire_la_case_des_types_de_marche`) et le découpage du jour même (`MODULE_QUAND_JOUER.
  decoupage_par_defaut`) ; illisibles → arrêt ; puis, pour chaque version, ses opérations et son gain des 70 % PAR TYPE
  dans les deux découpages (`mesures_par_type`, E3-MESURES-PAR-TYPE, A-1220 ②) et le nombre d'opérations des 70 %
  tenues plus de 20 séances (`operations_au_dela_de_l_alerte`, E3-S1 : une alerte, jamais une vente), écrits sur sa
  ligne ; la case du figé est écrite sur chaque ligne (`types_de_marche_figes`, colonne commune du tri) · ⑫ (lot
  E4-2, 05-12-2026 ; A-1301, décision de Jean-Luc du 05-12-2026 vers 01h05) pour chaque version, les DEUX PROBABILITÉS
  de la ligne E4-2 de la grille, sur les opérations des 70 % au gain jugé (`condition_e4_2_70`) : p70 au seuil 1 ÷ N
  (N = versions de la combinatoire) et p_hasard_70, la comparaison à météo égale, sans tirage (A-1668), sur les cours COUPÉS ; aucune barre n'est appliquée ici : le tri les compare (`TRIER_LES_VARIANTES`) · ⑬ (lot
  des manques du juge, 05-12-2026 ; A-1347) pour chaque version, DEUX AFFICHAGES nés sur les 70 %, que le tri ne lit
  jamais : l'action et la revente au hasard du tableau « D'OÙ VIENT LE GAIN » (`origine_du_gain_70`, A-1081 : joués
  des deux côtés de la coupure ; le jour est p_hasard_70) et la taille d'effet de l'analyse de puissance
  (`effet_des_70`, A-1103 : mesurée sur la courbe du compte des 70 %), relus par la porte du juge.
  OÙ VIT LA FIN CALCULÉE : dans la colonne `periode_fin` de chaque ligne du
  fichier de résultats (la fin réellement jouée) ; la fin écrite dans la fiche
  est recopiée à côté, colonne `fin_ecrite_dans_la_fiche`, et le fichier de
  cours joué dans `cours_joues`, avec son empreinte. LA FICHE N'EST JAMAIS MODIFIÉE.
⑦ UNITÉ — Gains en EUROS pour 100 000 € engagés par opération ; réussite en
  POURCENTS ; tp et sl en FRACTIONS du prix d'entrée ; horizon en SÉANCES ; depuis
  le 11-11-2026, sl peut valoir le mot « sans stop » et horizon le mot « aucune ».
⑧ POURQUOI — TOUT LE CALCUL RESTE DANS LE JUGE : deux implémentations d'une même
  chose divergent toujours (R-708). Le calibrage passe par le juge lancé seul,
  parce qu'un calibrage maison comparant deux appels du même code resterait vert
  si le code ou les données changeaient (relecture du 08-10-2026, défaut A1).
  La fusion est contrôlée version par version, parce que la version identique
  à la fiche ne peut pas révéler une case oubliée (défaut A2).
⑨ CE QUI CLOCHE — ① le calibrage du juge compare le nombre d'opérations et les
  sorties, pas les frais : des frais doublés passeraient (relecture du
  08-10-2026) ; seul le témoin de résultats les attrape, et sans témoin rien ne
  les attrape · ② le DÉBUT de la période jouée est celui de la fiche, pas la
  première séance du fichier de cours : sur un fichier qui commence plus tard
  (le fichier maître commence le 02-01-2024), `periode_debut` dit une date sans
  cours — c'est arrivé le 11-11-2026, résultats « 2000-01-03 » joués sur 2024-2026 ;
  la colonne `cours_joues` le rend visible, elle ne le corrige pas · ③ la fin
  calculée dépend de l'horizon le plus long DE CETTE COMBINATOIRE et des valeurs
  de SES univers : deux stratégies d'une même campagne peuvent donc avoir des
  fins différentes, alors que le bloc 5g ① veut une fin commune (question posée
  à Jean-Luc dans echanges/A_RELIRE_TRI.md) ; une valeur dont les cours
  s'arrêtent tôt (sortie de la cote) ramène la fin de TOUTES les versions — au
  plus de `recul_maximum` séances (délai chiffré le plus long + 1), au-delà le programme refuse en la nommant ;
  SAUF pour l'univers « COMPOSITION DU JOUR » (lot UNIVERS2, 02-12-2026, choix D-U5 délégué, A-1160) : seules les
  valeurs achetables à la dernière séance lue (dans l'indice et cotées ce jour-là) fixent la fin ; les positions
  d'une valeur dont les cours s'arrêtent avant son horizon sont mises à part « fin des données » par le juge ·
  ③bis COMPOSITION DU JOUR : les valeurs jouées sont celles du juge (`valeurs_de_l_univers`, qui appelle
  `valeurs_jouees`) ; leurs frais sont contrôlés sur leurs séances dans l'indice de la période jouée (une par mois),
  avant tout jeu (`CONTRATS.frais_non_chiffrables`, choix D-U3) ; le contrat d'entrée ne le fait pas pour elles ·
  ④bis le juge, lui, ne lit pas la fin calculée (relecteur neuf, D10, question
  posée) : la partie de réglage est coupée sur les bornes de la FICHE, comme le
  juge les coupe, donc la frontière 70/30 est la même des deux côtés ; seuls les
  30 % diffèrent ·
  ④ un horizon « aucune » (COMMUN.lire_horizon_ou_aucune) n'a pas de marge : il
  ne compte pas dans la fin des achats, et sa coupure est la purge (A-1106) · ⑤ le signal est celui
  que la fiche nomme (`module_signal`, `fonction_signal`, `reglages_signal`),
  lu par `signal_de_la_fiche` du juge — depuis le 30-10-2026 (A-542), il n'est
  plus forcé à `signaux_c5etendu10` ; une version ne fait pas varier le signal ·
  ⑥ la version à zéro
  opération porte un gain de 0, que le tri devra traiter à part · ⑦ (27-11-2026) le témoin de résultats de
  C5E10-OBS-V1 (08-10-2026) porte la période entière : il n'est plus comparable (« TÉMOIN NON COMPARABLE », arrêt) tant
  que Jean-Luc ne l'a pas fait refaire sur la partie de réglage ; jusque-là, les frais des versions de cette
  combinatoire ne sont plus protégés par lui · ⑧ (27-11-2026) le calibrage sur le golden (C5-ETENDU-10 sur le témoin du
  golden, 2024-2026, chiffres figés) n'est pas coupé : il éprouve l'instrument, pas la fiche · ⑨ (27-11-2026) la bande
  est celle de l'horizon chiffré le plus long : une version plus courte perd les séances entre sa propre bande et
  celle-là (prudence, aucune séance des 30 % lue) · ⑩ (V1-2) le fichier des 20 ans s'arrête au 2026-11-11.
⑩ EFFET — Crée le fichier de résultats, via un fichier provisoire `.en_cours`
  effacé en cas d'échec s'il a été créé par ce lancement ; depuis le 28-11-2026 (lot
  SERIESK, A-1082), hors essai déclaré, À CÔTÉ de lui le fichier des SÉRIES QUOTIDIENNES
  de chaque version (`CONTRATS.chemin_des_series_a_cote`, colonnes
  SERIE_D_UNE_VERSION_ENVOYEE ; `series_des_versions`), par le même geste provisoire,
  renommé APRÈS les résultats. Rien d'autre n'est écrit : le juge est lancé avec `-B`.
⑪ TERMINAISON — Sort du programme avec le code 0, 1 ou 2 (voir ⑤). Le juge est lancé dans un
  processus séparé, sans limite de temps : s'il ne revenait pas, ce programme
  non plus.
  [sort: oui]
⑫ DÉFINITIONS
  le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui
    rejoue une stratégie sur l'historique des cours et rend ses opérations.
  une fiche : la ligne qui décrit une stratégie dans `donnees/cac40_strategies.csv`.
  une version : une ligne de la combinatoire, où chaque réglage n'a qu'une valeur.
  la combinatoire : le fichier `COMBINATOIRE_<STRATÉGIE>_<ESSAI>.csv` écrit par
    DECLINER_LES_STRATEGIES, une version par ligne.
  le témoin du golden : la copie conservée des cours qui ont produit les chiffres
    de référence ; le juge s'y calibre.
  la porte 0 : la fonction `porte_0` du juge, qui refuse une fiche incomplète.
"""
import csv
import math
import os
import subprocess
import sys

sys.dont_write_bytecode = True

REGLAGES = ("tp", "sl", "horizon", "univers")
# LE RÉGLAGE « QUAND JOUER » DEVIENT UNE VARIABLE DE LA MOULINETTE (A-1079 ; lot W2e-FIX du 27-11-2026) : FACULTATIF,
# une combinatoire d'avant le 27-11-2026 ne porte pas sa colonne, et sa version garde alors celui de la fiche
# (« toujours » quand la fiche n'en dit rien) — ses résultats ne changent pas. Le nom vient de DECLINER, qui l'écrit.
# `reglages_signal` (25-12-2026, A-542) : même règle ; la case entière de la fiche, réécrite par DECLINER.
# `entree` (27-12-2026, A-1666) : un achat à prix fixé, dont le pourcentage varie ; absente pour un achat à l'ouverture.
REGLAGES_FACULTATIFS = ("quand_jouer", "reglages_signal", "entree")
OPTION_COURS = "--cours="
# L'option de l'essai déclaré (A-863) ; son texte vit au contrat (CONTRATS.OPTION_D_ESSAI_SANS_REGARD), et `main` les
# confronte dès que l'option est lue : sans elle, ce programme n'importe rien de plus qu'avant.
OPTION_ESSAI = "--essai-sans-regard"
OPTION_TRANCHE = "--tranche="
# LOT M (03-12-2026, E2-1, E2-5) : un autre découpage figé que celui du contrat (CONTRATS.TYPES_DE_MARCHE_FIGES_DE_LA_
# MOULINETTE), écrit comme une case `epoques` : « --types-figes=TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> ».
# Sert aux épreuves (un figé fabriqué) ; écrit deux fois ou vide, il arrête tout.
OPTION_TYPES_FIGES = "--types-figes="
# LOT R3A (03-12-2026, A-1197, E2-5 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③) : l'option sans valeur que l'enchaîneur
# passe toujours ; le figé lu est alors celui que NOMME la case `epoques` de la déclaration datée de la mère
# (`case_des_types_de_la_declaration`). Son texte vit au contrat (CONTRATS.OPTION_TYPES_DE_LA_DECLARATION) ; il est
# recopié ici pour être ôté de la ligne AVANT l'import du contrat, puis CONFRONTÉ au contrat dès l'import (comme
# OPTION_ESSAI) : deux textes différents arrêtent tout.
OPTION_TYPES_DE_LA_DECLARATION = "--types-de-la-declaration"
# DIRE LES BORNES SANS JOUER (31-12-2026) : son texte vit au contrat (CONTRATS.OPTION_DIRE_LA_PARTIE), confronté dans `main`.
OPTION_DIRE_LA_PARTIE = "--dire-la-partie-de-reglage"
# LES COLONNES QUI PORTENT UN CHIFFRE JOUÉ (noms du contrat RESULTATS_DES_VERSIONS). Du 27 au 28-11-2026, elles étaient
# vides sur la ligne d'une version « sans délai », non jouée ; depuis A-1106 cette version est jouée : aucun programme
# n'écrit plus de ligne vide, la liste reste pour les épreuves qui le vérifient.
COLONNES_CHIFFREES = ("operations", "reussite_pourcents_exacte", "gain_net_euros", "embargo_seances",
                      "operations_70", "reussite_pourcents_exacte_70", "gain_net_euros_70",
                      "operations_a_part_fin_des_donnees", "gain_net_euros_a_part_fin_des_donnees")


def lire_la_tranche(arguments):
    """Rend (k, N) de `--tranche=k/N`, (None, None) sans l'option, ou lève ValueError.

    ① RÔLE — Lire l'option de tranche (A-919).
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `arguments` : `sys.argv[1:]` ; exemple réel `[…, "--tranche=2/5"]`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs.
    [rend: 2]
    ⑥ TRAITEMENT — une seule option, deux entiers, 0 ≤ k < N.
    ⑦ UNITÉ — des tranches.
    ⑧ POURQUOI — une tranche mal écrite ne doit pas jouer tout ou rien en silence (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — rend la main ou lève.
    [sort: non]
    """
    t = [a[len(OPTION_TRANCHE):] for a in arguments if a.startswith(OPTION_TRANCHE)]
    if not t:
        return None, None
    try:
        k, n = (int(x) for x in t[0].split("/"))
    except ValueError:
        raise ValueError("option %s mal écrite : %r (attendu k/N, deux entiers)" % (OPTION_TRANCHE, t[0]))
    if len(t) > 1 or not 0 <= k < n:
        raise ValueError("option %s : une seule fois, et 0 ≤ k < N (lu %s)" % (OPTION_TRANCHE, t))
    return k, n


def tranche(versions, k, n):
    """Rend la tranche k sur n de la liste, parts contiguës de taille ⌈len/n⌉.

    ① RÔLE — LE découpage, une fois (R-708).
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `versions` : la liste des versions de la combinatoire ; `k` : le rang de la tranche ; `n` : le nombre
      de tranches (exemple réel : 2695 versions, k = 2, n = 5).
    ④ CONDITIONS D'ENTRÉE — 0 ≤ k < n.
    ⑤ SORTIE — UNE liste.
    [rend: 1]
    ⑥ TRAITEMENT — tranche de liste.
    ⑦ UNITÉ — versions.
    ⑧ POURQUOI — parts disjointes dont la réunion est la combinatoire.
    ⑨ CE QUI CLOCHE — une tranche peut être vide si n dépasse le nombre de versions.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    taille = -(-len(versions) // n)
    return versions[k * taille:(k + 1) * taille]


def assembler(arguments):
    """Réunit des fichiers de tranche en un fichier de résultats ; rend le code de sortie.

    ① RÔLE — Refaire UN fichier de résultats, celui que le tri lit, à partir des tranches (A-919).
    ② CONTEXTE D'APPEL — `main`, sous `--assembler`.
    ③ ENTRÉE — `arguments` : la combinatoire, le fichier de sortie, puis les fichiers de tranche ; et, n'importe où,
      au plus une option `--cours=<fichier, relatif à la racine>` : le fichier de cours que les tranches DEVAIENT jouer
      (l'enchaîneur la passe depuis le 27-11-2026, lot L1, A-1076). Exemple réel :
      `--cours=temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv` (témoin vivant depuis le
      10-12-2026, A-1377 ① ; celui du 02-12 est en archives/).
    ④ CONDITIONS D'ENTRÉE — la sortie n'existe pas.
    ⑤ SORTIE — UNE valeur : 0 écrit, 1 refus.
    [rend: 1]
    ⑥ TRAITEMENT — ⓪ avec `--cours=` : exiger que la colonne `cours_joues` de CHAQUE ligne de chaque tranche nomme ce
    fichier (une tranche jouée sur d'autres cours est refusée, en nommant le fichier lu) ; sans l'option, rien de plus
    qu'avant (les tranches doivent seulement s'accorder entre elles, ④) ·
    ① exiger les champs du contrat dans chaque tranche · ② refuser une version en double ou hors de
    la combinatoire · ③ refuser une version de la combinatoire sans résultat (une tranche perdue rougit ICI) ·
    ④ exiger `versions_dans_l_essai` = la combinatoire entière et une seule valeur par colonne commune au tri ·
    ⑤ comparer l'ensemble au témoin de résultats ENTIER, sans filtre d'identifiants (`comparer_au_temoin` ; sous un
    autre barème que le témoin, les identifiants seuls) · ⑥ écrire dans l'ordre de la combinatoire, par un fichier
    provisoire renommé · ⑦ (lot SERIESK, 28-11-2026) les SÉRIES QUOTIDIENNES de chaque tranche, à côté d'elle, lues par
    `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.lire_les_series_par_version` avec la frontière commune : refus d'une tranche
    sans séries, d'une série d'une version hors de sa tranche, d'une séance à la frontière ou après, et de calendriers
    qui ne sont pas les débuts d'une même liste de séances ; réunies à côté du fichier assemblé — refus d'un fichier
    de séries déjà présent, APRÈS tous les refus de contenu (S4m d'Enchainer, 02-12-2026).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — le tri exige un fichier par essai.
    ⑨ CE QUI CLOCHE — les chiffres ne sont pas rejoués : l'assemblage recopie. `--cours=` compare des NOMS de
    fichier (chemins normalisés), pas les octets : l'empreinte des cours est gardée par la porte du juge
    (VERIFIER_LA_CHAINE.motifs, `empreinte_des_cours_jusqu_a`).
    ⑩ EFFET — Écrit la sortie et, à côté, ses séries quotidiennes.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import CONTRATS_DES_FICHIERS as C
    # LE FICHIER DE COURS ATTENDU (A-1076, lot L1) : lu et refusé comme dans `main` (`lire_la_ligne_de_commande`).
    attendu = [a[len(OPTION_COURS):] for a in arguments if a.startswith(OPTION_COURS)]
    arguments = [a for a in arguments if not a.startswith(OPTION_COURS)]
    if len(attendu) > 1 or (attendu and not attendu[0]) or any(a.startswith("--") for a in arguments):
        return arreter("--assembler : au plus une option « --cours=<fichier> », aucune autre option (lu %s)"
                       % (attendu + [a for a in arguments if a.startswith("--")]))
    if len(arguments) < 3:
        return arreter("--assembler <combinatoire> <fichier_resultats> <tranche> [<tranche> ...]")
    f_comb, f_out, tranches = arguments[0], arguments[1], arguments[2:]
    if os.path.exists(f_out):
        return arreter("le fichier de résultats existe déjà : %s" % f_out)
    f_series = C.chemin_des_series_a_cote(f_out)
    ids = [v["id_version"] for v in csv.DictReader(open(f_comb, encoding="utf-8-sig"))]
    vus, par_tranche = {}, {}
    for f in tranches:
        par_tranche[f] = set()
        lecteur = csv.DictReader(open(f, encoding="utf-8"))
        if lecteur.fieldnames != list(C.RESULTATS_DES_VERSIONS):
            return arreter("%s : colonnes différentes du contrat RESULTATS_DES_VERSIONS" % f)
        for r in lecteur:
            if r["id_version"] in vus:
                return arreter("%s en double (%s)" % (r["id_version"], f))
            if attendu and os.path.normpath(r["cours_joues"]) != os.path.normpath(attendu[0]):
                return arreter("%s : la version %s a été jouée sur %s, pas sur %s (--cours=) — une tranche jouée sur "
                               "d'autres cours ne s'assemble pas (A-1076)" % (f, r["id_version"], r["cours_joues"],
                                                                            attendu[0]))
            vus[r["id_version"]] = r
            par_tranche[f].add(r["id_version"])
    hors, manque = sorted(set(vus) - set(ids)), [i for i in ids if i not in vus]
    if hors or manque:
        return arreter("%d versions hors de la combinatoire (%s) · %d versions de la combinatoire sans résultat (%s)"
                       " : une tranche manque ou est de trop" % (len(hors), hors[:3], len(manque), manque[:3]))
    communes = {c: {r[c] for r in vus.values()} for c in C.COLONNES_COMMUNES_A_UN_TRI + ("versions_dans_l_essai",)}
    if any(len(v) != 1 for v in communes.values()) or communes["versions_dans_l_essai"] != {str(len(ids))}:
        return arreter("conditions de jeu différentes d'une tranche à l'autre : %s"
                       % {c: sorted(v) for c, v in communes.items() if len(v) != 1})
    # LE TÉMOIN ENTIER, UNE FOIS, SUR L'ENSEMBLE (relecteur du 19-11-2026, I2 ; superviseur R-759, ④) : sous --tranche,
    # chaque tranche ne s'est comparée qu'à ses versions — une version du témoin hors de la combinatoire n'y était plus
    # jamais signalée. Ici, aucun filtre d'identifiants. Sous le barème du témoin, les chiffres se comparent aussi ; sous
    # un autre barème, seuls les identifiants (les chiffres ont été comparés tranche par tranche, sous le bon barème).
    paire = {(r["strategie"], r["essai"]) for r in vus.values()}
    if len(paire) != 1:
        return arreter("stratégie ou essai différents d'une tranche à l'autre : %s" % sorted(paire))
    sid, essai = paire.pop()
    try:
        b_tem = bareme_du_temoin(f_comb, sid, essai)
    except ValueError as e:
        return arreter(str(e))
    if b_tem is None or b_tem == communes["bareme"].copy().pop():
        ecarts = comparer_au_temoin(f_comb, sid, essai, vus)
    else:
        ecarts = comparer_au_temoin(f_comb, sid, essai, vus, chiffres=False)
    if ecarts:
        return arreter("l'ensemble assemblé diffère du témoin de résultats entier (%d écarts) : %s"
                       % (len(ecarts), " · ".join(ecarts[:5])))
    # LES SÉRIES QUOTIDIENNES DES TRANCHES (lot SERIESK, 28-11-2026) : réunies, jamais recalculées ; lues par LE lecteur
    # du contrat (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.lire_les_series_par_version`, R-708), avec la frontière commune.
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR
    frontiere = communes["frontiere_70_30"].copy().pop()   # colonne commune au tri : une seule valeur (vérifié plus haut)
    lignes_s, cal_par_tranche = [], {}
    for f in tranches:
        lues, raison = KR.lire_les_series_par_version(C.chemin_des_series_a_cote(f), frontiere)
        if lues is None:
            return arreter("%s : séries de la tranche refusées : %s" % (f, raison))
        etrangeres = sorted(set(lues) - par_tranche[f])
        if etrangeres:
            return arreter("%s : séries de versions qui ne sont pas dans la tranche : %s" % (f, etrangeres[:3]))
        cal_par_tranche[f] = sorted({d for g in lues.values() for d in g})
        lignes_s.extend([vid, d, g] for vid, gains in lues.items() for d, g in gains.items())
    # UN MÊME CALENDRIER : chaque tranche s'arrête à SA dernière sortie ; ses séances sont donc le DÉBUT de la réunion
    # (mêmes séances jusqu'à sa dernière), sinon une tranche a lu d'autres cours et l'ensemble ne s'assemble pas.
    union = sorted({d for c in cal_par_tranche.values() for d in c})
    for f, c in cal_par_tranche.items():
        if c and c != [d for d in union if d <= c[-1]]:
            return arreter("%s : les séances de ses séries ne sont pas le début de celles des autres tranches" % f)
    rang = {i: n for n, i in enumerate(ids)}
    lignes_s.sort(key=lambda l: (rang[l[0]], l[1]))
    # LE REFUS D'ÉCRASER LES SÉRIES VIENT APRÈS LES REFUS DE CONTENU (épreuve longue Enchainer, S4m, passage 46792601045,
    # 02-12-2026) : un assemblage retiré laisse ses séries à côté ; refuser d'abord sur elles masquait le vrai motif
    # (« versions de la combinatoire sans résultat »). Le refus demeure : rien n'est jamais écrasé.
    if os.path.exists(f_series) or os.path.exists(f_series + ".en_cours"):
        return arreter("le fichier des séries existe déjà : %s" % f_series)
    prov_s = ecrire_les_series(f_series, lignes_s, C)
    with open(f_out + ".en_cours", "x", encoding="utf-8", newline="") as s:
        w = csv.DictWriter(s, fieldnames=list(C.RESULTATS_DES_VERSIONS))
        w.writeheader()
        w.writerows(vus[i] for i in ids)
    os.replace(f_out + ".en_cours", f_out)
    os.replace(prov_s, f_series)
    print("ASSEMBLÉ : %s · %d versions de %d tranches · séries : %s (%d séances)" % (f_out, len(ids), len(tranches),
                                                                                     f_series, len(union)))
    return 0
# D'OÙ VIENT LE RECUL MAXIMUM (A-1100) : il était lu, jusqu'au 27-11-2026, dans
# donnees/combinatoires/RECUL_MAXIMUM_DE_LA_FIN.csv (26 séances, « PROVISOIRE, À DÉCIDER PAR JEAN-LUC », posé par
# l'agent TRI le 11-11-2026) ; il est désormais CALCULÉ (`recul_maximum`). Le fichier n'est plus lu ; il n'est ni effacé
# ni déplacé ici (rien ne se supprime sans validation).
DECISION_DU_RECUL = ("A-1100, Jean-Luc, 27-11-2026 à 19h29, « 1 » : le recul est calculé = le délai le plus long de la "
                     "liste des versions + 1 (la séance d'achat)")


def recul_maximum(horizon_max):
    """Rend de combien de séances, au plus, la fin calculée peut reculer : le délai chiffré le plus long + 1.

    ① RÔLE — Borner le recul de la fin calculée par un chiffre CALCULÉ sur la liste des versions, jamais écrit à la
      main (A-1100).
    ② CONTEXTE D'APPEL — `main`, une fois, juste après le calcul de la fin ; les épreuves, par import.
    ③ ENTRÉE — `horizon_max` : le délai (durée) CHIFFRÉ le plus long des versions de la combinatoire, en séances,
      tel que `main` le calcule (`h_max`) : les versions « sans délai » (horizon AUCUNE, A-645) n'y comptent pas ;
      0 quand aucune version n'a de délai chiffré. Exemple réel : la combinatoire d'IND-001-RETEST E01 (délais de 3 à
      25 séances, décision du 08-10-2026) → 25.
    ④ CONDITIONS D'ENTRÉE — `horizon_max` est un entier positif ou nul.
    ⑤ SORTIE — UNE valeur : le recul maximum, en séances (exemple réel : 25 → 26, la valeur que le fichier provisoire
      portait).
      [rend: 1]
    ⑥ TRAITEMENT — `horizon_max + 1`.
    ⑦ UNITÉ — Des séances (dates de cours distinctes des valeurs jouées, comme `recul_en_seances`).
    ⑧ POURQUOI — Décision de Jean-Luc du 27-11-2026 à 19h29 (A-1100, « 1 ») : « un chiffre qui se calcule ne s'écrit
      pas à la main » (R-728) ; 26 = 25 (délai le plus long, décision du 08-10-2026) + 1 (la séance d'achat). La fin
      calculée recule normalement d'au plus ce nombre de séances quand le fichier de cours s'arrête à la fin de la
      fiche ; au-delà, c'est qu'une valeur s'arrête tôt (sortie de la cote, trou) : `main` refuse en la nommant
      (relecteur neuf du 11-11-2026, D6).
    ⑨ CE QUI CLOCHE — ① La protection « un horizon absurde (250 au lieu de 25) fait refuser » que donnait le chiffre
      fixe DISPARAÎT : le recul permis grandit avec le délai le plus long ; un délai faux ne se voit plus qu'au contrôle
      des réglages validés par Jean-Luc (⓪). ② « + 1 » est aussi le besoin de `fin_utilisable` (`besoin = horizon_max
      + 1`) : deux écritures de la même séance d'achat, non reliées (la ligne de `fin_utilisable` est l'ancre d'un
      sabotage de tests/EPREUVES_DU_TRI_ET_DE_LA_FIN_CALCULEE_Mer_11-11-2026.py, J6). ③ Les positions des versions
      « sans délai » encore ouvertes à la fin des données ne sont pas traitées ici (lot L2 du plan R505).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return horizon_max + 1


def delai_le_plus_long(durees):
    """Rend le délai CHIFFRÉ le plus long d'une liste de versions, en séances ; 0 si aucune n'a de délai chiffré.

    ① RÔLE — Écrire à UN SEUL endroit le `h_max` d'A-1100 (« le délai le plus long de la liste des versions »), pour
      que la moulinette et la porte du juge reculent la fin des achats du MÊME nombre de séances (R-708).
    ② CONTEXTE D'APPEL — `main`, une fois, sur les délais de toute la combinatoire ; programmes/JUGER_UNE_FICHE.py,
      `_juger_un_envoi_dans_la_fenetre` (sur les délais des versions de l'envoi) et `fin_des_achats_reculee` (sur le
      délai reçu) ; l'épreuve P19 de tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py.
    ③ ENTRÉE — `durees` : un itérable de délais tels que `COMMUN.lire_horizon_ou_aucune` les rend — un entier de
      séances, COMMUN.HORIZON_AUCUNE (version « sans délai », A-645) ou None (illisible).
    ④ CONDITIONS D'ENTRÉE — Les délais chiffrés sont des entiers positifs ou nuls.
    ⑤ SORTIE — UNE valeur : le plus grand délai chiffré, en séances ; 0 si la liste n'en a aucun. Exemple réel (les
      4 versions d'ARRIVEE-TEMOIN-FORT-E01, test d'arrivée du 18-12-2026) : [20, aucune, 20, aucune] → 20 ;
      [aucune] → 0.
      [rend: 1]
    ⑥ TRAITEMENT — ① garder les délais qui ne sont ni HORIZON_AUCUNE ni None · ② leur maximum, ou 0.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — A-1100 (Jean-Luc, 27-11-2026 à 19h29, « 1 ») : « le recul est calculé = le délai le plus long de la
      liste des versions + 1 (la séance d'achat) » ; la décision de Jean-Luc du 18-12-2026 à 16h30 (« 1 ») applique
      la même règle à la porte. Le calcul vivait en ligne dans `main` : sorti tel quel le 18-12-2026 pour que la porte
      l'APPELLE au lieu de le recopier (R-708 : deux implémentations d'une même chose divergent toujours).
    ⑨ CE QUI CLOCHE — ① Une version « sans délai » ne compte pas : seule dans sa liste, le délai rendu est 0 et la fin
      des achats ne recule que d'une séance ; ses positions encore ouvertes au-delà ne sont pas traitées ici (la porte
      les vend à la clôture de la dernière séance d'examen, décision de Jean-Luc du 18-12-2026 à 19h07 ; la moulinette
      les purge des 70 %, A-1106). ② Un délai illisible (None) est ignoré en silence ici, CONSIGNÉ et non corrigé (N1
      du superviseur R-759 du 18-12-2026 : l'ancien `int(h)` de la porte levait) : lever ici ferait tomber l'appelant
      `_juger_un_envoi_dans_la_fenetre`, qui passe exprès None pour une version absente du registre afin que
      `_avant_le_regard` la refuse ensuite avec sa raison ; c'est la lecture des réglages de chaque version qui refuse
      le délai illisible, et `fin_des_achats_reculee` lève elle-même sur None (l'erreur de l'ancien `int(h)`).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import COMMUN
    chiffrees = [d for d in durees if d is not COMMUN.HORIZON_AUCUNE and d is not None]
    return max(chiffrees) if chiffrees else 0


def cours_coupes_a(cours, derniere):
    """Rend les cours COUPÉS à une séance : chaque série privée de ses barres d'après `derniere`.

    ① RÔLE — Faire que tout jeu sur ces cours s'arrête à `derniere` : une position encore ouverte ce jour-là est
      vendue à la clôture de `derniere` par la seule décision de vente du dépôt (`MODULE_POSITIONS.vendre`, mode
      « vendre » du juge : fin des données → dernière clôture connue, frais des deux ordres payés).
    ② CONTEXTE D'APPEL — `main`, une fois (fin de la partie de réglage) ; programmes/JUGER_UNE_FICHE.py,
      `_preparer_le_jeu`, une fois par version (fin des années d'examen) ; l'épreuve P20 de
      tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py.
    ③ ENTRÉE — `cours` : {valeur : [barres {date, …}]}, dates en texte AAAA-MM-JJ · `derniere` : AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Chaque barre porte `date` au format AAAA-MM-JJ (la comparaison est celle du texte).
    ⑤ SORTIE — UNE valeur : un NOUVEAU dictionnaire, mêmes clés (une valeur sans barre avant `derniere` garde une
      liste vide), barres d'origine (non copiées), ordre gardé. Exemple réel (18-12-2026, témoin des 20 ans, années
      d'examen d'IND-001-RETEST 2018-10-15 → 2023-12-29) : chaque série s'arrête au plus tard le 2023-12-29.
      [rend: 1]
    ⑥ TRAITEMENT — Garder, pour chaque valeur, les barres dont la date est ≤ `derniere`.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — La coupure vivait en ligne dans `main` (cours coupés à la dernière séance de la partie de réglage) ;
      sortie telle quelle le 18-12-2026 pour que la porte l'APPELLE (R-708 : deux implémentations d'une même chose
      divergent toujours). Décision de Jean-Luc du 18-12-2026 à 19h07, mot pour mot : « Ok, fais le 1, mais tu mets
      tout les explications en autoportant partout où c'est nécessaire. » — le « 1 » répondait à : « La stratégie
      détient encore une action quand la période de test se termine. 1. Vendre au dernier cours de la période, frais
      compris, et l'écrire dans le verdict. » Couper les cours à la fin des années d'examen fait exactement ce
      geste, par le chemin qui existait déjà (A-1154 : une position encore ouverte au dernier jour des données est
      vendue au dernier cours connu, frais de vente compris).
    ⑨ CE QUI CLOCHE — ① Une valeur sans cours le jour `derniere` (trou, suspension) s'arrête à sa dernière barre
      d'avant : une position y est vendue à ce cours-là, plus ancien. ② Le calendrier (`lecture["seances"]`) n'est
      pas coupé : les appelants le passent tel quel, comme `main` le faisait déjà.
    ⑩ EFFET — Aucun : `cours` n'est pas modifié.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return {v: [b for b in s_ if b["date"] <= derniere] for v, s_ in cours.items()}


def decaler_d_un_mois(date, sens):
    """Rend la date décalée d'un mois de calendrier, vers l'avant (sens = +1) ou vers l'arrière (sens = -1).

    ① RÔLE — Donner la tolérance « un mois » du contrôle de couverture (`couverture_des_cours`).
    ② CONTEXTE D'APPEL — `couverture_des_cours`, deux fois ; les épreuves, par import.
    ③ ENTRÉE — `date` : AAAA-MM-JJ ; `sens` : +1 ou -1. Exemple réel : (« 2000-01-03 », +1) → « 2000-02-03 ».
    ④ CONDITIONS D'ENTRÉE — `date` est une date valide ; `sens` vaut +1 ou -1.
    ⑤ SORTIE — UNE valeur : la date AAAA-MM-JJ ; le jour est ramené au dernier jour du mois quand il n'y existe pas
      (« 2026-03-31 », -1 → « 2026-02-28 »).
      [rend: 1]
    ⑥ TRAITEMENT — mois ± 1, l'année suivant ; jour borné par `calendar.monthrange`.
    ⑦ UNITÉ — Des dates de calendrier.
    ⑧ POURQUOI — A-1076 ② : « écart d'un mois au plus » ; un mois de calendrier, pas un nombre de jours écrit ici.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur une date illisible ou un sens autre que ±1.
      [sort: non]
    """
    import calendar
    if sens not in (1, -1):
        raise ValueError("sens %r : +1 ou -1 seulement" % (sens,))
    a, m, j = (int(x) for x in date.split("-"))
    m += sens
    a, m = (a + 1, 1) if m == 13 else (a - 1, 12) if m == 0 else (a, m)
    return "%04d-%02d-%02d" % (a, m, min(j, calendar.monthrange(a, m)[1]))


def couverture_des_cours(seances, bornes):
    """Compare la période déclarée par la fiche à la période réellement couverte par les cours lus.

    ① RÔLE — LE CONTRÔLE DE COUVERTURE (A-1076 ②) : refuser de jouer quand le fichier de cours lu ne couvre pas la
      période que la fiche déclare.
    ② CONTEXTE D'APPEL — `main`, une fois, juste après la lecture des cours et AVANT le calibrage par le juge (pour que
      le juge ne joue même pas la fiche sur des cours qui ne la couvrent pas) ; les épreuves, par import.
    ③ ENTRÉE — `seances` : l'ensemble des dates de séance des cours lus, toutes valeurs réunies (le calendrier que
      `frontiere_de_la_fiche` reçoit) · `bornes` : (periode_debut, periode_fin) de la fiche, rendues par la porte 0 du
      juge. Exemple réel : la fiche IND-001-RETEST déclare (« 2000-01-03 », « 2026-10-30 ») ; donnees/cours_maitre.csv
      couvre du 2024-01-02 au 2026-11-26.
    ④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ.
    ⑤ SORTIE — QUATRE valeurs : la première séance lue, la dernière (None, None si aucune), le nombre de séances lues
      comprises dans les bornes, et le motif du refus (None si la couverture tient).
      [rend: 4]
    ⑥ TRAITEMENT — ① aucune séance → motif · ② première séance plus tard qu'un mois après periode_debut → motif ·
      ③ dernière séance plus tôt qu'un mois avant periode_fin → motif · ④ compter les séances dans les bornes.
    ⑦ UNITÉ — Des dates ; des séances.
    ⑧ POURQUOI — A-1076 (découvert le 27-11-2026) : le 26-11-2026, IND-001-RETEST, qui déclarait 2000-01-03 →
      2026-10-30, a été joué sur donnees/cours_maitre.csv (742 séances, 2024-01-02 → 2026-11-25) SANS ALERTE ; ses
      « 70 % » allaient de janvier 2024 à décembre 2025. La loi R-505 version 2, étape 3, « CONTRÔLE AJOUTÉ » : « à
      chaque lancement, elle vérifie qu'elle a bien lu les 20 ans (période et nombre de séances réellement lus) ;
      sinon elle refuse de jouer ».
    ⑨ CE QUI CLOCHE — ① Seuls les DEUX BOUTS sont contrôlés : un trou de plusieurs années au milieu du fichier passe ·
      ② le calendrier réunit toutes les valeurs : une valeur de l'univers dont les cours commencent tard n'est pas
      refusée ici (c'est voulu : une valeur entrée tard dans l'indice, I-8) · ③ le mois de tolérance vient d'A-1076 ;
      l'interpréter comme un mois de calendrier est un choix de l'écrivain (lot L1 du 27-11-2026).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur une borne illisible (`decaler_d_un_mois`).
      [sort: non]
    """
    if not seances:
        return None, None, 0, "aucune séance dans le fichier de cours lu"
    premiere, derniere = min(seances), max(seances)
    dedans = sum(1 for d in seances if bornes[0] <= d <= bornes[1])
    motifs = []
    if premiere > decaler_d_un_mois(bornes[0], 1):
        motifs.append("la fiche commence le %s, les cours lus le %s" % (bornes[0], premiere))
    if derniere < decaler_d_un_mois(bornes[1], -1):
        motifs.append("la fiche finit le %s, les cours lus le %s" % (bornes[1], derniere))
    return premiere, derniere, dedans, (" ; ".join(motifs) + " — écart de plus d'un mois (A-1076)") if motifs else None


def seances_du_temoin_fige(base, rel, figes):
    """Rend l'ensemble des dates de séance du témoin figé des 20 ans, après avoir vérifié son empreinte.

    ① RÔLE — Donner au contrôle du nombre de séances (`seances_qui_different_du_temoin`) la RÉFÉRENCE figée : les
      séances du témoin des 20 ans tel qu'il a été gelé.
    ② CONTEXTE D'APPEL — `main`, une fois, juste après le contrôle de couverture ; les épreuves du lot M2 (M2-T).
    ③ ENTRÉE — `base` : la racine · `rel` : le chemin du témoin, relatif à la racine (PREPARER_LA_MOULINETTE_D_ESSAI.
      COURS_DES_VINGT_ANS, lu et non recopié, R-708) · `figes` : CONTRATS.FICHIERS_DE_COURS_FIGES.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe et porte une colonne `date`.
    ⑤ SORTIE — UNE valeur : l'ensemble des dates AAAA-MM-JJ du fichier. Exemple réel (03-12-2026) : le témoin du
      02-12-2026 porte 6 872 dates, du 2000-01-03 au 2026-11-11.
      [rend: 1]
    ⑥ TRAITEMENT — ① le chemin doit être déclaré au contrat des fichiers figés, sinon ValueError · ② sha256 des octets
      comparé à l'empreinte déclarée ; différent → ValueError · ③ lecture de la colonne `date` par csv.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Un témoin dont l'empreinte a changé n'est plus le témoin figé : il ne peut pas servir de référence.
      On lit les dates brutes et non par le lecteur unique : 0,3 s au lieu de 8 s (mesuré le 03-12-2026), et le
      lecteur, lui, est déjà passé sur le fichier joué.
    ⑨ CE QUI CLOCHE — ① Les dates sont celles des LIGNES du fichier, avant toute mise à l'écart de ligne par décision
      (CONTRATS.LIGNES_ECARTEES_SUR_DECISION) : le témoin du 02-12-2026 n'en a aucune ; un témoin qui en aurait une
      ferait refuser la date qu'elle seule porte (sens prudent).
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève ValueError, OSError.
      [sort: non]
    """
    import hashlib
    declare = figes.get(rel)
    if not declare or not declare.get("sha256"):
        raise ValueError("le témoin %s n'est pas déclaré figé au contrat (FICHIERS_DE_COURS_FIGES)" % rel)
    chemin = os.path.join(base, rel)
    h = hashlib.sha256()
    with open(chemin, "rb") as fh:
        for bloc in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloc)
    if h.hexdigest() != declare["sha256"]:
        raise ValueError("le témoin %s n'a plus l'empreinte de son gel (%s… au lieu de %s…)"
                         % (rel, h.hexdigest()[:16], declare["sha256"][:16]))
    with open(chemin, encoding="utf-8", newline="") as fh:
        return {ligne["date"] for ligne in csv.DictReader(fh)}


def seances_qui_different_du_temoin(seances_lues, seances_du_temoin):
    """Confronte le NOMBRE et la LISTE des séances lues au témoin figé des 20 ans, sur la période lue.

    ① RÔLE — Le contrôle manquant d'E3-CONTROLE-20-ANS (A-1211 : « le nombre de séances est affiché mais jamais
      confronté au témoin figé ») : refuser de jouer quand les cours lus n'ont pas, entre leur première et leur dernière
      séance, exactement les séances du témoin.
    ② CONTEXTE D'APPEL — `main`, une fois, après `couverture_des_cours` (qui contrôle les deux BOUTS de la période) ;
      les épreuves du lot M2 (M2-T).
    ③ ENTRÉE — `seances_lues` : l'ensemble des dates des cours lus, toutes valeurs réunies · `seances_du_temoin` :
      l'ensemble rendu par `seances_du_temoin_fige`.
    ④ CONDITIONS D'ENTRÉE — Dates AAAA-MM-JJ.
    ⑤ SORTIE — TROIS valeurs : le motif du refus (None si tout concorde, ou si les deux périodes ne se recouvrent pas),
      le nombre de séances lues dans l'empan comparé, le nombre de séances du témoin dans ce même empan.
      Exemple : un fichier lu de 2000 à 2026 auquel manquent les années 2010-2012 → motif « 754 séance(s) du témoin
      absentes des cours lus, première 2010-01-04 ».
      [rend: 3]
    ⑥ TRAITEMENT — ① l'empan : du plus tard des deux débuts au plus tôt des deux fins (le maître va au-delà du
      2026-11-11 ; un fichier de 2024 commence après 2000) ; vide → (None, 0, 0) · ② séances du témoin absentes des
      cours lus, et séances lues absentes du témoin, dans l'empan · ③ l'une ou l'autre non vide → motif qui donne les
      deux nombres et la première date de chaque écart.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Loi R-505 v2, étape 3, « CONTRÔLE AJOUTÉ » : « à chaque lancement, elle vérifie qu'elle a bien lu
      les 20 ans (période et nombre de séances réellement lus) ; sinon elle refuse de jouer » (leçon d'A-1076). La
      période est déjà contrôlée (`couverture_des_cours`) ; le nombre ne l'était pas : un trou de plusieurs années au
      milieu du fichier passait (⑨ ① de `couverture_des_cours`). Comparer la LISTE et pas seulement le compte : un
      jour en trop et un jour en moins se compenseraient dans un compte.
    ⑨ CE QUI CLOCHE — ① Hors de l'empan du témoin (avant 2000-01-03, après 2026-11-11), rien n'est confronté : le
      maître, plus long, n'a pas de référence figée au-delà. ② Les séances sont réunies sur toutes les valeurs : une
      valeur seule qui perd des années n'est pas vue ici (c'est la marge de cours du juge qui la voit).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not seances_lues or not seances_du_temoin:
        return None, 0, 0
    debut = max(min(seances_lues), min(seances_du_temoin))
    fin = min(max(seances_lues), max(seances_du_temoin))
    if debut > fin:
        return None, 0, 0
    lues = {d for d in seances_lues if debut <= d <= fin}
    temoin = {d for d in seances_du_temoin if debut <= d <= fin}
    manquent, en_trop = sorted(temoin - lues), sorted(lues - temoin)
    motifs = []
    if manquent:
        motifs.append("%d séance(s) du témoin absentes des cours lus, première %s" % (len(manquent), manquent[0]))
    if en_trop:
        motifs.append("%d séance(s) lues absentes du témoin, première %s" % (len(en_trop), en_trop[0]))
    motif = None
    if motifs:
        motif = "%d séances lues contre %d au témoin figé entre %s et %s : %s" % (
            len(lues), len(temoin), debut, fin, " ; ".join(motifs))
    return motif, len(lues), len(temoin)


def versions_non_declarees(base, sid, versions, contrat, declinaison, instant):
    """Rend les versions de la combinatoire qui ne figurent pas dans la combinatoire DÉCLARÉE, datée avant le jeu.

    ① RÔLE — E1-VERSIONS-DECLAREES : le circuit refuse de jouer une version qui ne figure pas dans la combinatoire
      datée et figée avant le jeu. La combinatoire déclarée est la GRILLE de la déclaration datée de la stratégie
      (donnees/DECLARATIONS_DATEES.csv, case `reglages`, clé `grille`), la dernière écrite strictement avant `instant`.
    ② CONTEXTE D'APPEL — `main`, une fois, après le contrat de stratégie et AVANT la lecture des cours ; les épreuves
      du lot M2 (M2-D).
    ③ ENTRÉE — `base` : la racine · `sid` : la stratégie de la combinatoire (exemple réel : IND-001-RETEST) ·
      `versions` : les lignes de la combinatoire · `contrat` : CONTRATS_DES_FICHIERS · `declinaison` :
      DECLINER_LES_STRATEGIES (sa normalisation, R-708) · `instant` : l'heure du jeu, ISO avec décalage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des refus « identifiant — motif » (vide si tout est déclaré), ou None quand la
      stratégie n'a AUCUNE déclaration datée avant le jeu ; et un texte qui dit ce qui a été lu.
      [rend: 2]
    ⑥ TRAITEMENT — ① `contrat.declaration_de_la_fiche(base, sid, instant)` (LA lecture, R-708) ; fichier absent ou
      aucune ligne → (None, motif) · ② `reglages` lu en JSON, `grille` exigée (sinon une liste qui refuse TOUTES les
      versions) · ③ `declinaison.versions_hors_de_la_declaration(versions, grille, fiche)`, la fiche lue au registre si une version
      porte un prix d'achat (A-1666).
    ⑦ UNITÉ — Des versions.
    ⑧ POURQUOI — A-1199 (Jean-Luc, 03-12-2026 08h30) : « chaque version déclinée par la moulinette est une stratégie à
      part entière et reçoit SA PROPRE ligne de déclaration datée » ; A-541 : la combinatoire est « une ligne par
      variante », chacune « entièrement figée » ; tri des questions du 03-12-2026, ligne 14 : datée et figée avant le
      jeu, elle sert de déclaration aux versions non envoyées. La grille de la déclaration datée est la seule
      combinatoire DATÉE : le tableau des variables et le fichier de la combinatoire peuvent être réécrits après.
    ⑨ CE QUI CLOCHE — ① Une stratégie SANS déclaration n'est pas refusée ici : la calibration, le témoin de C5 et la
      fiche d'essai (A-863) se jouent sans déclaration, et la porte du juge refuse de toute façon une fiche sans
      déclaration. Mais rien n'empêche de jouer sans déclarer, regarder, puis déclarer : QUESTION AU SUPERVISEUR.
      ② L'univers déclaré en TEXTE libre (celui d'IND-001-RETEST) ne reconnaît que la composition du jour
      (`versions_hors_de_la_declaration`, ⑨).
    ⑩ EFFET — Lit le fichier des déclarations et le registre des stratégies.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (fichier des déclarations hors contrat).
      [sort: non]
    """
    import json
    try:
        decl = contrat.declaration_de_la_fiche(base, sid, instant)
    except FileNotFoundError:
        return None, "fichier des déclarations datées absent"
    if decl is None:
        return None, "aucune déclaration datée de %s avant %s" % (sid, instant)
    try:
        grille = json.loads(decl.get("reglages") or "").get("grille")
    except (ValueError, AttributeError):
        grille = None
    if not isinstance(grille, dict):
        return (["%s — la déclaration du %s ne porte pas de grille lisible (case reglages, clé grille)"
                 % (v["id_version"], decl.get("date_declaration")) for v in versions],
                "déclaration du %s sans grille" % decl.get("date_declaration"))
    # le prix d'achat fixé se compare à la fiche DU REGISTRE (A-1666, relecture du 27-12-2026, D2) ; sans cette colonne, rien n'est lu de plus
    fiche = contrat.fiches_du_registre(os.path.join(base, *contrat.REGISTRE_DES_STRATEGIES.split("/"))).get(sid) if any(
        declinaison.ACHAT in v for v in versions) else None
    return (declinaison.versions_hors_de_la_declaration(versions, grille, fiche),
            "déclaration datée du %s" % decl.get("date_declaration"))


def fiche_couvre_le_fichier(seances, bornes):
    """Dit si la période déclarée par la fiche couvre tout le fichier de cours lu (« les 20 ans »), à un mois près.

    ① RÔLE — Le sens inverse de `couverture_des_cours` : en chaîne « 20 ans », une fiche qui ne déclare pas les 20 ans
      est refusée (V1-1 de la relecture neuve du lot L1, 27-11-2026 ; R-505 v2, étape 3, « CONTRÔLE AJOUTÉ » : « elle
      vérifie qu'elle a bien lu les 20 ans […] sinon elle refuse de jouer »).
    ② CONTEXTE D'APPEL — `main`, une fois, quand le fichier lu est celui des 20 ans (`COURS_DES_VINGT_ANS` de
      PREPARER_LA_MOULINETTE_D_ESSAI, la seule écriture du nom) ; les épreuves, par import.
    ③ ENTRÉE — `seances` : les dates de séance des cours lus · `bornes` : (periode_debut, periode_fin) de la fiche.
    ④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ.
    ⑤ SORTIE — UNE valeur : le motif du refus, ou None si la fiche couvre le fichier.
      [rend: 1]
    ⑥ TRAITEMENT — ① aucune séance → motif · ② début de la fiche plus tard qu'un mois après la première séance lue →
      motif · ③ fin de la fiche plus tôt qu'un mois avant la dernière séance lue → motif.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Mesure du relecteur (V1-1) : une fiche déclarée 2024-01-02 → 2026-10-30, lancée par la chaîne « 20 ans »,
      était jouée sur 739 séances sans refus — A-1076 déplacé du « mauvais fichier » à la « mauvaise fiche ». Seule
      exception : le mode « 2024 et après » (A-952, le fichier maître), qui ne sert jamais à un jugement ; il ne lit pas
      ce fichier et n'entre pas ici.
    ⑨ CE QUI CLOCHE — ① Le témoin des 20 ans s'arrête au 2026-11-11 (V1-2) : une fiche qui finit plus d'un mois
      avant n'est pas concernée, mais une fiche qui finit après le 2026-12-11 est refusée par `couverture_des_cours`.
      ② Le mois de tolérance reprend celui d'A-1076 (choix de l'écrivain du lot L1, mois de calendrier).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur une borne illisible (`decaler_d_un_mois`).
      [sort: non]
    """
    if not seances:
        return "aucune séance dans le fichier de cours lu"
    premiere, derniere = min(seances), max(seances)
    motifs = []
    if bornes[0] > decaler_d_un_mois(premiere, 1):
        motifs.append("la fiche commence le %s, les 20 ans le %s" % (bornes[0], premiere))
    if bornes[1] < decaler_d_un_mois(derniere, -1):
        motifs.append("la fiche finit le %s, les 20 ans le %s" % (bornes[1], derniere))
    return (" ; ".join(motifs) + " — la fiche ne déclare pas les 20 ans (R-505 v2, étape 3)") if motifs else None


def recul_en_seances(dates_par_valeur, fin, fin_de_la_fiche):
    """Compte de combien de séances la fin calculée recule par rapport à celle de la fiche.

    ① RÔLE — Mesurer le recul que `recul_maximum` borne (A-1100).
    ② CONTEXTE D'APPEL — `main`, une fois ; les épreuves, par import.
    ③ ENTRÉE — `dates_par_valeur` : {valeur : dates triées} des valeurs jouées · `fin` : la fin calculée ·
      `fin_de_la_fiche` : la fin écrite dans la fiche.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le nombre de dates de séance distinctes, toutes valeurs jouées réunies, après `fin` et au
      plus tard à `fin_de_la_fiche`.
      [rend: 1]
    ⑥ TRAITEMENT — Réunir les dates, garder celles de l'intervalle, compter.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Ce sont ces séances-là que la période jouée perd.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return len({d for ds in dates_par_valeur.values() for d in ds if fin < d <= fin_de_la_fiche})


def empreinte_des_cours_jusqu_a(chemin, fin):
    """Rend l'empreinte des seules séances d'un fichier de cours datées au plus tard de la fin de la fiche.

    ① RÔLE — Identifier les cours qui ont servi au choix, sans dépendre des séances ajoutées ensuite.
    ② CONTEXTE D'APPEL — `main` (écrit l'empreinte dans les résultats) ; `frontiere_attendue` de
      `programmes/TRIER_LES_VARIANTES.py` (la recalcule), par import : une seule écriture (R-708).
    ③ ENTRÉE — `chemin` : un fichier de cours au format du fichier maître (colonne `date`) · `fin` : la fin écrite
      dans la fiche, AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Le fichier a une colonne `date`.
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux (SHA-256 de l'en-tête et des lignes retenues, dans
      l'ordre du fichier).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire l'en-tête et repérer `date` · ② garder chaque ligne dont la date est ≤ `fin`, telle
      qu'écrite · ③ hacher.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur de la mission TRI, tour 3, M2 : le fichier maître grandit chaque soir ; une empreinte
      du fichier ENTIER rendait intriable le lendemain un fichier de résultats dont la fiche finit avant les
      séances ajoutées. Ce que le tri garantit (frontière et colonnes « _70 ») ne dépend que des séances jusqu'à la
      fin de la fiche : c'est la propriété qui compte. Une séance passée révisée change l'empreinte, et c'est voulu.
    ⑨ CE QUI CLOCHE — ① Les colonnes de la période ENTIÈRE dépendent aussi des séances après la fin (sorties des
      dernières positions) : l'empreinte ne les protège pas ; le tri ne les lit pas. ② Une ligne déplacée dans le
      fichier sans changer de contenu change l'empreinte (ordre gardé).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sans colonne `date`.
      [sort: non]
    """
    import hashlib
    h = hashlib.sha256()
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        lecteur = csv.reader(f)
        entete = next(lecteur)
        if "date" not in entete:
            raise ValueError("%s : pas de colonne « date »" % chemin)
        i = entete.index("date")
        h.update(("\x1f".join(entete) + "\n").encode("utf-8"))
        for ligne in lecteur:
            if len(ligne) > i and ligne[i] <= fin:
                h.update(("\x1f".join(ligne) + "\n").encode("utf-8"))
    return h.hexdigest()[:16]


def empreinte_du_bareme(mod_pos, nom):
    """Rend l'empreinte du CONTENU d'un barème des frais, tel que le module de positions le lit.

    ① RÔLE — LA définition de « le barème réellement utilisé » (contrat : colonne `empreinte_du_bareme` de
      RESULTATS_DES_VERSIONS), une fois (R-708 : deux définitions d'une même chose divergent toujours).
    ② CONTEXTE D'APPEL — `main` (écrite dans le fichier de résultats) ; `VERIFIER_LA_CHAINE.porte_du_juge` (recalculée
      sur le barème que le juge utiliserait), par import.
    ③ ENTRÉE — `mod_pos` : le module de positions chargé (celui qui chiffre) ; `nom` : le nom du barème, exemple
      réel « REEL ».
    ④ CONDITIONS D'ENTRÉE — le module porte `_lire_un_tableau`, sa lecture de donnees/BAREME_FRAIS.csv.
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux.
    [rend: 1]
    ⑥ TRAITEMENT — ① les lignes du barème lues par le module (`_lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS")`,
      la lecture même de `cout_d_un_ordre`) · ② celles dont `nom_bareme` vaut `nom`, dans l'ordre du fichier · ③ chaque
      ligne en JSON à clés triées · ④ sha256 de l'ensemble, seize premiers caractères.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 19-11-2026, tour 3, I2 : le tarif peut changer entre ② et ④ sous le même nom ;
      mesuré : courtage REEL 0.0015 → 0.015, la porte comparait le seul nom, la fiche était jouée (−247 262,12 €).
    ⑨ CE QUI CLOCHE — ① La liste des valeurs taxées (donnees/VALEURS_TTF.csv) n'y entre pas : la taxe dépend aussi
      d'elle. ② Les colonnes de source et de remarque y entrent : une remarque corrigée change l'empreinte.
    ⑩ EFFET — lit le barème (par le module, qui le garde en mémoire).
    ⑪ TERMINAISON — rend la main ; lève ValueError si aucune ligne ne porte ce nom.
    [sort: non]
    """
    import hashlib
    import json
    lignes = [l for l in mod_pos._lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS") if l.get("nom_bareme") == nom]
    if not lignes:
        raise ValueError("barème inconnu : %r (donnees/BAREME_FRAIS.csv)" % nom)
    texte = "\n".join(json.dumps(l, sort_keys=True, ensure_ascii=False) for l in lignes)
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()[:16]


def partie_de_reglage(mod_jug, ops, seances_de_la_fiche, horizon, frontiere):
    """Rend la partie de réglage (les 70 % les plus anciens) d'une version, coupée PAR LE MODULE DE JUGEMENT.

    ① RÔLE — Donner au tri des chiffres qui ne contiennent RIEN des 30 % gardés pour le jugement.
    ② CONTEXTE D'APPEL — `main`, une fois par version.
    ③ ENTRÉE — `mod_jug` : `programmes/MODULE_JUGEMENT.py` chargé · `ops` : les opérations jouées ·
      `seances_de_la_fiche` : les dates de séance des cours lus comprises dans les bornes de la FICHE · `horizon` :
      l'horizon de la version, en séances · `frontiere` : la date rendue par `frontiere_de_la_fiche` du module de
      jugement, la seule fonction qui l'établit (12-11-2026).
    ④ CONDITIONS D'ENTRÉE — Les dates sont celles du fichier de cours joué.
    ⑤ SORTIE — DEUX valeurs : l'embargo en séances (ou None sans opération), le résumé des opérations de la partie
      de réglage (`{"n": 0}` sans opération).
      [rend: 2]
    ⑥ TRAITEMENT — ① appeler `coupure_70_30` du module de jugement, avec l'horizon de la version et la frontière
      reçue · ② refuser une coupure qui ne reconnaît aucune date · ③ refuser une coupure qui a coupé à une AUTRE
      séance que la frontière reçue, celle que `main` écrit dans le fichier (relecteur, tour 3, M1) · ③bis refuser
      toute opération rangée dans les 30 % ou dans la bande (depuis le 27-11-2026, A-1078 : la moulinette ne lit que
      les 70 % moins la bande ; une telle opération prouverait une séance interdite lue) · ④ rendre son
      embargo et son résumé « res_70 », calculé sur le GAIN JUGÉ, glissement compris
      (`operations_au_gain_juge` du module de jugement, lot V du 03-12-2026, A-1068 (c)).
    ⑦ UNITÉ — Dates ; séances ; euros et pourcents dans le résumé.
    ⑧ POURQUOI — Relecteur neuf du 11-11-2026, D1 MAJEUR : le tri choisissait sur la période entière, 30 % réservés
      compris ; la version retenue n'était plus jugée hors échantillon. La coupure est celle du juge (`juger`, ligne
      `c = J.coupure_70_30(ops, _sea, horizon=_h_emb, frontiere=J.frontiere_de_la_fiche(fiche, seances, _bornes))`,
      avec `_sea` réduit aux bornes de la fiche) : importée, jamais recopiée (R-708). Le contrôle ③ compare la coupe
      RÉELLE à la valeur écrite : sans lui, une frontière DÉCLARÉE perdue en route (`frontiere=None`, ou une autre
      date) faisait couper ailleurs que la frontière écrite, et entrer des séances des 30 % dans les colonnes « _70 »
      sans bruit (sonde X4 du relecteur du 12-11-2026 : 40 opérations devenues 50). Le calendrier est construit comme dans `main` du juge (`seances = {b["date"] for s in
      cours.values() for b in s}`), une ligne recopiée faute de fonction exposée.
    ⑨ CE QUI CLOCHE — ① La frontière dépend des bornes de la FICHE, pas de la fin calculée : c'est ce que fera le
      juge, et c'est voulu (la fin ne touche que les 30 %). ② Depuis la réunion I1 (28-11-2026), `coupure_70_30` rend
      la largeur de la bande même sans opération : la case n'est plus vide.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si aucune date de signal n'est reconnue au calendrier, si la
      coupe réelle n'est pas la frontière reçue, ou si une opération tombe dans la bande ou dans les 30 %.
      [sort: non]
    """
    # LE TRI SE FAIT SUR LE GAIN JUGÉ, GLISSEMENT COMPRIS (lot V, 03-12-2026 ; A-1068 (c) ; R-505 v2, étape 4,
    # condition 1 : « gain positif, frais et glissement payés ») : la seule définition, celle du module de jugement.
    # Les colonnes de la période entière (comparées au témoin) restent frais et taxe seuls.
    c = mod_jug.coupure_70_30(mod_jug.operations_au_gain_juge(ops), seances_de_la_fiche, horizon=horizon,
                              frontiere=frontiere)
    if "motif" in c:
        raise ValueError("coupure 70/30 impossible : %s" % c["motif"])
    if ops and c.get("frontiere") != frontiere:
        raise ValueError("la coupure a coupé au %s, la frontière écrite est le %s : rien n'est écrit"
                         % (c.get("frontiere"), frontiere))
    # LE GARDE-FOU DE LA PARTIE DE RÉGLAGE (27-11-2026, lot L1-CORR ; A-1078) : `main` ne donne au jeu que les cours des
    # 70 % moins la bande ; une opération que la coupure range dans la bande ou dans les 30 % prouve qu'une séance
    # interdite a été lue. Rien n'est écrit.
    if c.get("n_30") or c.get("n_ecartes"):
        raise ValueError("%d opération(s) dans les 30 %% et %d dans la bande retirée : la moulinette ne joue que les 70 %% "
                         "moins la bande (R-505 v2, étape 3 ; A-1078) — rien n'est écrit"
                         % (c.get("n_30", 0), c.get("n_ecartes", 0)))
    return c.get("embargo_seances"), c.get("res_70", {"n": 0})


def lire_l_option_des_types_figes(arguments, defaut):
    """Rend la case du découpage figé à lire : celle de l'option `--types-figes=`, sinon celle du contrat.

    ① RÔLE — Dire QUEL découpage figé la moulinette lit (lot M, E2-1, E2-5 ; A-1222).
    ② CONTEXTE D'APPEL — `main`, une fois, avant la lecture habituelle de la ligne (l'option en est ôtée).
    ③ ENTRÉE — `arguments` : `sys.argv[1:]` · `defaut` : CONTRATS.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la case (texte) ou None, et le motif d'un refus (None si bien écrit).
      [rend: 2]
    ⑥ TRAITEMENT — ① aucune option : `defaut` · ② une option non vide : son texte · ③ vide ou écrite deux fois : refus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le figé est NOMMÉ, jamais deviné (R-505 v2 étape 2 ⑤ : figé avant tout résultat) ; une option écrite
      deux fois est une ligne de commande à reprendre, comme `--cours=` (`lire_la_ligne_de_commande`).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    opts = [a for a in arguments if a.startswith(OPTION_TYPES_FIGES)]
    if not opts:
        return defaut, None
    if len(opts) > 1 or not opts[0][len(OPTION_TYPES_FIGES):].strip():
        return None, "option %s vide ou écrite %d fois" % (OPTION_TYPES_FIGES, len(opts))
    return opts[0][len(OPTION_TYPES_FIGES):].strip(), None


def case_des_types_de_la_declaration(base, sid, contrat, instant):
    """Rend la case `epoques` de la déclaration datée de la stratégie, si elle nomme un découpage figé.

    ① RÔLE — Lot R3A (Q-R2-1 = J-b du lot M ; A-1197, E2-5) : la moulinette lancée par l'enchaîneur lit le figé que
      NOMME la déclaration de la mère, et non celui du contrat ; sans case, elle refuse en disant pourquoi.
    ② CONTEXTE D'APPEL — `main`, une fois, quand l'option OPTION_TYPES_DE_LA_DECLARATION est lue, après le contrôle E1
      (même `instant`) ; l'épreuve tests/EPREUVES_DU_LOT_R3A_Jeu_03-12-2026.py (cas R1).
    ③ ENTRÉE — `base` : la racine · `sid` : la stratégie de la combinatoire (la mère ; exemple réel : IND-001-RETEST)
      · `contrat` : CONTRATS_DES_FICHIERS · `instant` : l'heure du jeu, ISO avec décalage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la case (texte, « TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> ») ou None, et le motif
      du refus (None si la case est rendue).
      [rend: 2]
    ⑥ TRAITEMENT — ① `contrat.declaration_de_la_fiche(base, sid, instant)` (LA lecture, R-708) ; fichier absent ou
      aucune ligne avant `instant` → refus · ② la case `epoques` doit commencer par CONTRATS.MARQUE_DES_TYPES_DE_
      MARCHE_FIGES, sinon refus (exemple réel : la déclaration d'IND-001-RETEST du 2026-12-02T19:45+01:00 porte un
      texte libre, « les quatre types de marché de R-505 v2 étape 2, datés une fois pour toutes par … » : refusée,
      comme la porte du juge la refuse). La case elle-même (chemin, empreinte, figé inchangé) est contrôlée ENSUITE par
      `lire_les_types_de_marche`, c'est-à-dire par la lecture du juge (`MODULE_JUGEMENT.lire_la_case_des_types_de_
      marche`, R-708) : rien n'est relu ici à sa façon.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1197 (Jean-Luc, 03-12-2026 08h25) : la déclaration porte « TYPES DE MARCHÉ FIGÉS : <chemin> @
      <empreinte> » ; R-505 v2 étape 2 ⑤, A-1063, A-1064 : le même découpage figé sert des deux côtés de la coupure.
      La moulinette (70 %) et le juge (30 %) lisent donc la MÊME case. Avant ce lot, la moulinette lisait le chemin
      écrit au contrat : un dépôt dont la déclaration nomme un autre figé (la répétition générale, sur indice
      fabriqué) jouait sur un figé et était jugé sur un autre — ou rougissait (« E2 jouer », réunion 2).
    ⑨ CE QUI CLOCHE — ① La déclaration lue est la dernière AVANT `instant` (celle d'E1) : une mère redéclarée APRÈS le
      jeu et avant le regard ferait juger sur un autre figé : la porte du juge ne confronte pas encore la colonne
      `types_de_marche_figes` du tri à la case qu'elle lit (JUGER_UNE_FICHE, hors de ce lot : à brancher). ② Sans l'option (jeu à la main,
      calibrage, épreuves), le figé reste celui du contrat ou de --types-figes=.
    ⑩ EFFET — Lit le fichier des déclarations et le registre des stratégies.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (fichier des déclarations hors contrat), comme
      `declaration_de_la_fiche`.
      [sort: non]
    """
    try:
        decl = contrat.declaration_de_la_fiche(base, sid, instant)
    except FileNotFoundError:
        decl = None
    tete = ("la moulinette lancée par l'enchaîneur lit le découpage figé que nomme la case `epoques` de la déclaration "
            "datée de %s (A-1197, R-505 v2 étape 2 ⑤) : " % sid)
    if decl is None:
        return None, tete + "aucune déclaration datée de %s avant %s" % (sid, instant)
    case = (decl.get("epoques") or "").strip()
    if not case.startswith(contrat.MARQUE_DES_TYPES_DE_MARCHE_FIGES):
        return None, tete + ("la déclaration du %s ne nomme pas de découpage figé (case %r ; attendu « %s <chemin> @ "
                             "<empreinte> »)" % (decl.get("date_declaration"), case[:120],
                                                 contrat.MARQUE_DES_TYPES_DE_MARCHE_FIGES))
    return case, None


def fige_du_jeu(case, refus, sans_declaration):
    """Rend le figé d'un jeu lancé par l'enchaîneur : celui de la déclaration, celui du contrat (jeu sans déclaration), ou
    l'arrêt.

    ① RÔLE — Réunion 3 (03-12-2026), question 1 du lot R3A : « JOUER sans déclaration ». CHOIX DÉLÉGUÉ — À REVOIR PAR
      JEAN-LUC (A-1160) : pour un JUGEMENT, refus strict ; pour un jeu qui n'en est pas un (témoin de C5, calibrage,
      épreuves), le figé du contrat, et le jeu est dit « DÉCLARATION : AUCUNE » : aucun verdict n'est possible.
    ② CONTEXTE D'APPEL — `main`, une fois, quand l'option OPTION_TYPES_DE_LA_DECLARATION est lue, juste après
      `case_des_types_de_la_declaration` ; l'épreuve tests/EPREUVES_DE_LA_REUNION_3_Jeu_03-12-2026.py (cas U2).
    ③ ENTRÉE — `case`, `refus` : le rendu de `case_des_types_de_la_declaration` · `sans_declaration` : vrai quand E1
      (`versions_non_declarees`, MÊME instant) n'a trouvé AUCUNE déclaration datée de la stratégie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : la case à lire (None = celle du contrat, CONTRATS.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE,
      appliquée plus bas par `main`) · le texte à dire (avec un « %s » pour la stratégie) ou le motif de l'arrêt ·
      vrai s'il faut arrêter.
      [rend: 3]
    ⑥ TRAITEMENT — ① une case rendue → elle ; ② aucune déclaration → None, « DÉCLARATION : AUCUNE … » ; ③ sinon (une
      déclaration EXISTE mais ne nomme pas de figé — elle vise un jugement) → arrêt avec le motif.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une stratégie DÉCLARÉE va vers la porte du juge : elle doit être jouée sur le figé qu'elle nomme, sinon
      la moulinette (70 %) et le juge (30 %) liraient deux découpages (A-1197, R-505 v2 étape 2 ⑤). Une stratégie SANS
      déclaration ne peut, elle, jamais être jugée : la porte du juge la refuse (JUGER_UNE_FICHE ②, NON JUGEABLE par
      `DECLARER_UNE_STRATEGIE.lire_la_declaration`) ; la refuser aussi ici casserait le témoin de C5, le calibrage et
      les épreuves, sans rien protéger.
    ⑨ CE QUI CLOCHE — ① « sans déclaration » vient d'E1 : un fichier des déclarations ABSENT se lit aussi « aucune »
      (le jeu passe alors sur le figé du contrat, sans verdict possible). ② Le jeu n'écrit rien qui l'empêche d'être
      relu plus tard comme s'il avait été déclaré : c'est la porte qui exige la déclaration, au moment du regard.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    if case is not None:
        return case, "le figé que nomme la déclaration de %s (A-1197)", False
    if sans_declaration:
        return None, ("DÉCLARATION : AUCUNE — %s n'a aucune déclaration datée : le figé est celui du contrat ; ce jeu "
                      "n'est pas un jugement, aucun verdict n'est possible (la porte du juge exige la déclaration)"), False
    return None, refus, True


def lire_les_types_de_marche(base, mod_jug, case, seances_de_reglage):
    """Rend les deux découpages des mesures par type, sur les séances de la partie de réglage.

    ① RÔLE — E2-1 et E2-5 (lot M, A-1222) : la moulinette LIT le découpage figé de l'étape 2 (« après coup », Pagan et
      Sossounov) et le découpage du JOUR MÊME (A-1105), pour garder le résultat de chaque version par type de marché
      (E3-MESURES-PAR-TYPE, A-1220 ②).
    ② CONTEXTE D'APPEL — `main`, une fois, après la frontière et avant le calibrage ; l'épreuve EPREUVES_DU_LOT_M.
    ③ ENTRÉE — `base` : la racine · `mod_jug` : MODULE_JUGEMENT chargé · `case` : « TYPES DE MARCHÉ FIGÉS : <chemin> @
      <empreinte> » · `seances_de_reglage` : les séances lues de la partie de réglage (textes AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — La racine porte le figé nommé, sa fiche, l'indice et les réglages des types de marché.
    ⑤ SORTIE — UNE valeur : {nom du découpage (clé de CONTRATS.DECOUPAGES_MESURES_PAR_TYPE) : {séance : type}}.
      [rend: 1]
    ⑥ TRAITEMENT — ① « apres_coup » : `MODULE_JUGEMENT.lire_la_case_des_types_de_marche` (la lecture du JUGE, R-708 :
      empreinte du figé, séances de l'indice inchangées) ; un motif → ValueError · ② « jour_meme » :
      `MODULE_QUAND_JOUER.decoupage_par_defaut(base)` (le découpage qui dit où une version joue, A-1105), ses types
      restreints aux mêmes séances ; il doit se dire « du jour même », sinon ValueError.
    ⑦ UNITÉ — Dates ; types.
    ⑧ POURQUOI — Loi R-505 v2, étape 3 : la moulinette « mesure pour chacune le gain, les opérations, le résultat par
      époque et par type de marché » ; A-1220 : le résultat d'une version hors des types où elle achète se garde pour
      d'autres analyses ; étape 2 ⑤ : le découpage est FIGÉ et le même des deux côtés de la coupure.
    ⑨ CE QUI CLOCHE — ① Le figé « après coup » est daté sur toute la période, 30 % compris (A-1064 le permet) : ses
      colonnes ne sont JAMAIS des critères du tri (CONTRATS.COLONNES_DU_TRI ne les porte pas). ② Une séance que le
      figé ne porte pas reste INCONNU (jamais rangée d'office) ; ses opérations vont dans la colonne INCONNU.
    ⑩ EFFET — Lit le figé, sa fiche, l'indice et les réglages des types de marché.
    ⑪ TERMINAISON — Rend la main ou lève ValueError. Aucun appel ne boucle.
      [sort: non]
    """
    import MODULE_QUAND_JOUER as _Q
    types_figes, motif = mod_jug.lire_la_case_des_types_de_marche(case, base, sorted(seances_de_reglage))
    if types_figes is None:
        raise ValueError(motif)
    jm = _Q.decoupage_par_defaut(base)
    if not getattr(jm, "jour_meme", False):
        raise ValueError("le découpage par défaut ne se dit pas du jour même (%r)" % getattr(jm, "nom", "?"))
    return {"apres_coup": types_figes,
            "jour_meme": {d: jm.types.get(d, _Q.INCONNU) for d in seances_de_reglage}}


def mesures_par_type(mod_jug, ops, seances_de_la_fiche, horizon, frontiere, decoupages, res_70, contrat):
    """Rend, pour une version, le nombre d'opérations et le gain net des 70 % dans chaque type de marché.

    ① RÔLE — E3-MESURES-PAR-TYPE (lot M) : les colonnes `<mesure>_70_<découpage>_<type>` de RESULTATS_DES_VERSIONS.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée ; l'épreuve EPREUVES_DU_LOT_M (M2).
    ③ ENTRÉE — `mod_jug` : MODULE_JUGEMENT chargé · `ops` : TOUTES les opérations jouées de la version ·
      `seances_de_la_fiche`, `horizon`, `frontiere` : ceux que `partie_de_reglage` reçoit · `decoupages` : rendu de
      `lire_les_types_de_marche` · `res_70` : le résumé des 70 % rendu par `partie_de_reglage` · `contrat` :
      CONTRATS_DES_FICHIERS.
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `net`, `net_glissement_paye` (sinon ValueError de
      `operations_au_gain_juge`) et les dates de CONTRATS.DECOUPAGES_MESURES_PAR_TYPE.
    ⑤ SORTIE — UNE valeur : {nom de colonne : valeur écrite}, opérations en entier, gains (glissement compris, comme
      les colonnes « _70 » de `partie_de_reglage`) en « %.2f ».
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque découpage et chaque type (INCONNU compris, une date absente y va) : les opérations du
      type passent par `coupure_70_30` du juge, la SEULE coupe (R-708) — la coupe d'une opération ne dépend que de ses
      propres dates, donc la partie des 70 % d'un sous-ensemble est le sous-ensemble de la partie des 70 % ; puis,
      GARDE-FOU, la somme des cinq types doit redonner `res_70` (opérations exactes, gain à 0,03 € : six arrondis au
      centime) ; sinon
      ValueError.
    ⑦ UNITÉ — Opérations ; euros pour 100 000 € engagés par opération.
    ⑧ POURQUOI — Loi R-505 v2, étape 3, et A-1220 ② (Jean-Luc, 03-12-2026 14h23). La date qui range : celle que lit le
      contrôle du juge de ce découpage (CONTRATS.DECOUPAGES_MESURES_PAR_TYPE).
    ⑨ CE QUI CLOCHE — Une coupe par type et par découpage : dix appels de `coupure_70_30` par version (chacun trie le
      calendrier) ; mesuré dans l'épreuve, à confirmer sur une grande combinatoire (GitHub).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    import math
    rendu = {}
    # LE GAIN PAR TYPE EST LE GAIN JUGÉ, glissement compris (réunion 2, lot M × lot V, A-1068 (c)) : `res_70` vient de
    # `partie_de_reglage`, qui coupe les opérations au gain jugé ; sans la MÊME conversion ici (la seule définition,
    # `operations_au_gain_juge`, R-708), le garde-fou des sommes ci-dessous lèverait pour toute version jouée.
    ops = mod_jug.operations_au_gain_juge(ops)
    n_total, net_total = res_70.get("n", 0), res_70.get("net", 0.0) if res_70.get("n") else 0.0
    for nom, cle_date in contrat.DECOUPAGES_MESURES_PAR_TYPE.items():
        types = decoupages[nom]
        n_somme, nets = 0, []
        for type_ in contrat.TYPES_DE_MARCHE_ADMIS:
            sous = [o for o in ops if (types.get(o.get(cle_date)) or "INCONNU") == type_]
            n, net = 0, 0.0
            if sous:
                c = mod_jug.coupure_70_30(sous, seances_de_la_fiche, horizon=horizon, frontiere=frontiere)
                r = c.get("res_70") or {"n": 0}
                n, net = r.get("n", 0), (r.get("net", 0.0) if r.get("n") else 0.0)
            n_somme += n
            nets.append(net)
            rendu[contrat.colonne_par_type("operations", nom, type_)] = n
            rendu[contrat.colonne_par_type("gain_net_euros", nom, type_)] = "%.2f" % net
        # chaque somme est ARRONDIE au centime par `_resume` du module de jugement : cinq types et le total font six
        # arrondis, au plus 0,005 € chacun, d'où la tolérance de 0,03 €
        if n_somme != n_total or abs(math.fsum(nets) - net_total) > 0.03:
            raise ValueError("mesures par type (%s) : %d opérations et %.2f € par type, %d et %.2f € aux 70 %% — rien "
                             "n'est écrit" % (nom, n_somme, math.fsum(nets), n_total, net_total))
    return rendu


def seuil_du_type_perdant(base, mod_jug):
    """Rend le seuil « perte à coup sûr » d'un type de marché, lu dans la loi comme la porte du juge le lit.

    ① RÔLE — Donner à la condition 3 du tri (E4-3) le MÊME seuil que le contrôle 3 de l'étape 5.
    ② CONTEXTE D'APPEL — `main`, une fois par passage, avant tout jeu ; l'épreuve de la réunion 2 (E43).
    ③ ENTRÉE — `base` : la racine du dépôt · `mod_jug` : MODULE_JUGEMENT chargé.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le seuil (probabilité dans ]0, 1[).
      [rend: 1]
    ⑥ TRAITEMENT — `table_de_la_loi_et_des_seuils_en_attente`, puis `seuil_de_la_loi(table, "epoque_perdante")` — la
      clé que la porte passe à `controle_ou_la_version_joue` (grille_de_validation) ; illisible → ValueError.
    ⑦ UNITÉ — Une probabilité.
    ⑧ POURQUOI — Loi R-505 v2, table : `type_de_marche_perdant`, « perte à coup sûr au seuil de 5 % », la même valeur
      que `epoque_perdante` (n°58) au REGISTRE ; R-708.
    ⑨ CE QUI CLOCHE — La clé lue est celle de la v1 (`epoque_perdante`), comme à la porte (⑨ ② de
      `controle_ou_la_version_joue`) : quand la table v2 sera au REGISTRE, les deux lectures changeront ensemble.
    ⑩ EFFET — Lit deux fichiers.
    ⑪ TERMINAISON — Rend la main ou lève ValueError, OSError.
      [sort: non]
    """
    seuil, raison = mod_jug.seuil_de_la_loi(mod_jug.table_de_la_loi_et_des_seuils_en_attente(base), "epoque_perdante")
    if seuil is None or not 0 < seuil < 1:
        raise ValueError("seuil « epoque_perdante » de la loi illisible : %s" % (raison or seuil))
    return seuil


def types_perdants_70(mod_jug, ops, seances_de_la_fiche, horizon, frontiere, decoupages, quand_jouer, seuil, contrat):
    """Rend la condition 3 du tri pour une version : le nombre de types de marché OÙ ELLE JOUE perdants à coup sûr.

    ① RÔLE — Ligne E4-3 de la grille R-505 v2 : « pas de perte à coup sûr dans un type de marché OÙ LA VERSION JOUE »,
      sur les 70 %.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée ; l'épreuve de la réunion 2 (E43).
    ③ ENTRÉE — comme `mesures_par_type` (`mod_jug`, `ops`, `seances_de_la_fiche`, `horizon`, `frontiere`,
      `decoupages`) · `quand_jouer` : le réglage de la version (texte ; « toujours » si elle n'en
      porte pas) · `seuil` : `seuil_du_type_perdant` · `contrat` : CONTRATS_DES_FICHIERS.
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `net_glissement_paye` (sinon ValueError d'`operations_au_gain_juge`).
    ⑤ SORTIE — UNE valeur : {COLONNE_DES_TYPES_PERDANTS_70 : le nombre (entier), ou "" si le contrôle est INCONNU}.
      [rend: 1]
    ⑥ TRAITEMENT — ① les opérations au gain jugé (glissement compris, A-1068 (c)) · ② la coupe (`coupure_70_30`, la
      seule, opérations des 70 % rendues) · ③ `controle_ou_la_version_joue` sur ces opérations, avec le découpage DU
      JOUR MÊME de la partie de réglage — le contrôle 3 de l'étape 5, qui appelle `perte_a_coup_sur_d_un_type` (lot J,
      R-708) · ④ INCONNU → case vide ; sinon sa `valeur`.
    ⑦ UNITÉ — Des types de marché.
    ⑧ POURQUOI — A-1079 (n°58) ; A-1220 (Jean-Luc, 03-12-2026 à 14h23) : « on la juge seulement là où elle achète » ;
      A-1105 : le jour même. Même jugement qu'à l'étape 5, sur la partie de réglage au lieu des 30 %.
    ⑨ CE QUI CLOCHE — ① Une version sans opération dans les 70 % rend INCONNU (case vide) : le tri l'écarte déjà par
      « zéro opération ». ② Quatre tests à 5 % sans correction, comme à l'étape 5.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève ValueError.
      [sort: non]
    """
    jugees = mod_jug.operations_au_gain_juge(ops)
    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,
                              rendre_les_operations=True)
    r = mod_jug.controle_ou_la_version_joue(c.get("operations_70") or [],
                                            {"quand_jouer": quand_jouer, "types_du_jour_meme": decoupages["jour_meme"],
                                             "jour_meme": True}, seuil)
    return {contrat.COLONNE_DES_TYPES_PERDANTS_70: "" if r["etat"] == "INCONNU" else int(r["valeur"])}


def periode_des_signaux_70(seances_de_la_fiche, frontiere, embargo, periode_jouee):
    """Rend les bornes des SIGNAUX que la coupe range dans les 70 % : là où le jour au hasard a le droit de tirer.

    ① RÔLE — Donner au tirage du filtre large (E4-2) la période des signaux des opérations comparées (superviseur R-759 du
      05-12-2026, condition ④ : « la période des signaux = celle des opérations des 70 % »).
    ② CONTEXTE D'APPEL — `condition_e4_2_70`, une fois par version ; l'épreuve E3 du lot E4-2.
    ③ ENTRÉE — `seances_de_la_fiche` : les séances lues dans les bornes de la fiche (textes AAAA-MM-JJ) · `frontiere` :
      la frontière 70/30 (`frontiere_de_la_fiche`) · `embargo` : la largeur de la bande de la version (séances, rendue
      par `coupure_70_30`) · `periode_jouee` : (début, fin des achats) de `main`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : (début, fin) en textes, ou None si aucune séance ne reste avant la bande.
      [rend: 1 ou 2] (le garde-fou compte None pour 1 et le couple (début, fin) pour 2)
    ⑥ TRAITEMENT — rang de la frontière = celui de la première séance qui ne la précède pas (la règle de `coupure_70_30`,
      MODULE_JUGEMENT, « i_frontiere ») ; un signal est des 70 % si son rang est < rang de la frontière − bande ; la
      dernière séance permise est donc celle de rang (frontière − bande − 1) ; la fin est la plus petite de celle-ci et
      de la fin des achats jouée.
    ⑦ UNITÉ — Dates.
    ⑧ POURQUOI — Un achat tiré dont le signal tomberait dans la bande ou les 30 % comparerait la version à des jours
      qu'elle n'avait pas le droit de jouer (A-1078).
    ⑨ CE QUI CLOCHE — La règle « rang < frontière − bande » est RELUE de `coupure_70_30`, pas appelée (la coupure ne rend
      pas cette borne) : deux écritures ; l'épreuve E3 confronte chaque signal des opérations des 70 % rendues par la
      coupure à cette période (une opération hors période rougit).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cal = sorted(seances_de_la_fiche)
    i_f = next((i for i, d in enumerate(cal) if d >= frontiere), len(cal))
    i_der = i_f - int(embargo or 0) - 1
    if i_der < 0:
        return None
    fin = min(cal[i_der], periode_jouee[1])
    if fin < periode_jouee[0]:
        return None
    return (periode_jouee[0], fin)


def condition_e4_2_70(mod_jug, mod_c2, ops, seances_de_la_fiche, horizon, frontiere, periode_jouee, n_versions,
                      cours_du_jeu, univers, entree, admis, decoupage, contrat):
    """Rend les quatre cases d'E4-2 d'une version : p70, p_hasard_70, tirages_hasard_70, raison_e4_2_70.

    ① RÔLE — Ligne E4-2 de la grille R-505 v2 (« gain net et pas de justesse : p70 < 1/N, et meilleur que le jour au
      hasard avec un filtre LARGE ») : MESURER, sur les 70 %, les deux probabilités que le tri compare (A-1301, décision
      de Jean-Luc du 05-12-2026 vers 01h05 : « au tri (étape 4 de la loi), comme E4-3 : JOUER écrit p70 et
      p_hasard_70, TRIER compare à 1/N et à la largeur lue au fichier des seuils »). AUCUNE comparaison à une barre ici.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée, après `types_perdants_70` ; les épreuves E2 et E3 du lot
      E4-2.
    ③ ENTRÉE — `mod_jug` : MODULE_JUGEMENT chargé · `mod_c2` : MODULE_CONTROLE_2_DU_HASARD · `ops` : les opérations
      jouées de la version (rendues par `jouer`, gain frais et taxe) · `seances_de_la_fiche`, `horizon`, `frontiere` :
      comme `types_perdants_70` · `periode_jouee` : (début, fin des achats) · `n_versions` : N, le nombre de versions
      de la combinatoire (`versions_dans_l_essai`) · `cours_du_jeu` : les cours COUPÉS à la dernière séance de la partie
      de réglage · `univers` : les clés jouées de la version (`JUGE_DES_STRATEGIES.valeurs_jouees`) · `entree`, `admis` :
      la mécanique de `mod_c2.mecanique_du_tirage` (cours du jeu, reçu du jeu) · `decoupage` : le découpage du jour
      même (`MODULE_QUAND_JOUER.decoupage_par_defaut`) · `contrat` : CONTRATS_DES_FICHIERS.
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `net_glissement_paye` (sinon ValueError d'`operations_au_gain_juge`) ;
      n_versions ≥ 1.
    ⑤ SORTIE — UNE valeur : un dictionnaire de cinq cases (noms au contrat : COLONNE_P70, COLONNE_P_HASARD_70,
      COLONNE_TIRAGES_HASARD_70, COLONNE_PLACEMENTS_HASARD_70, COLONNE_RAISON_E4_2_70) ; p en texte « %.6g » ; la case des tirages
      porte le mot SANS_TIRAGE_A_METEO_EGALE, celle des placements reste vide (A-1668) ; une case vide = non mesurée, et la raison le dit.
      [rend: 1]
    ⑥ TRAITEMENT — ① les opérations au GAIN JUGÉ (glissement payé, A-1068 (c)) coupées par `coupure_70_30`
      (`rendre_les_operations`) : EXACTEMENT celles de `types_perdants_70` et de `gain_net_euros_70` — la somme de
      leurs gains est confrontée au résumé de la même coupe (écart > 0,01 € → ValueError) · ② p70 =
      `probabilite_que_le_gain_soit_du_hasard(ops70, 1 ÷ N)`, ou CONTRATS.REPERE_DE_LA_CHANCE quand N = 1 — le seuil fixe le nombre de tirages, jamais la
      comparaison (ValueError : moins de 2 opérations, de 5 blocs, incertitude nulle → case vide et raison) ·
      ③ période des signaux des 70 % (`periode_des_signaux_70`) · ④ `tirer_le_jour_au_hasard(ops70, cours_du_jeu,
      univers, entree, admis, période, decoupage, TIRAGES_DU_FILTRE_LARGE)` puis `mesurer_le_hasard` : p_hasard_70
      à météo égale (A-1668), ou la raison — dont « ce contrôle ne prouve rien » pour un achat à prix fixé.
    ⑦ UNITÉ — Probabilités ; tirages ; gains en EUROS.
    ⑧ POURQUOI — A-781 (Jean-Luc, 14-11-2026 à 16h52) : p70 < 1/N, N = nombre de versions essayées ; A-1081 (Jean-Luc,
      27-11-2026 à 16h40) : le filtre large sur les 70 % ; A-1301 : la largeur se fixe APRÈS la moulinette sans la
      rejouer, d'où des probabilités écrites plutôt qu'un verdict. Superviseur R-759 du 05-12-2026, conditions ④ ⑤ ⑥ :
      cours coupés et reçu du jeu, mécanique unique. Depuis le 28-12-2026 (A-1668), p_hasard_70 se calcule sans tirage.
    ⑨ CE QUI CLOCHE — ① `n_tirages` est encore passé, et n'est plus lu (A-1668). ② p70 est
      calculé au seuil 1/N de CET essai : des essais réunis au tri (N plus grand) le rendent trop grossier — le tri
      s'arrête alors (`TRIER_LES_VARIANTES.passe_le_critere`).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ou lève ValueError, RegardNonInscrit (sans reçu dans la fenêtre du regard unique).
      [sort: non]
    """
    jugees = mod_jug.operations_au_gain_juge(ops)
    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,
                              rendre_les_operations=True)
    ops70 = c.get("operations_70") or []
    net_resume = (c.get("res_70") or {}).get("net", 0.0) if ops70 else 0.0
    if abs(sum(o["net"] for o in ops70) - net_resume) > 0.01:
        raise ValueError("E4-2 : les opérations des 70 %% (%.2f €) ne sont pas celles du gain des 70 %% (%.2f €) : rien "
                         "n'est écrit" % (sum(o["net"] for o in ops70), net_resume))
    raisons = []
    cases = {contrat.COLONNE_P70: "", contrat.COLONNE_P_HASARD_70: "", contrat.COLONNE_TIRAGES_HASARD_70: "",
             contrat.COLONNE_PLACEMENTS_HASARD_70: "", contrat.COLONNE_RAISON_E4_2_70: ""}
    try:
        # UNE SEULE VERSION (25-12-2026, A-1656) : 1 ÷ N vaut 1, seuil refusé par la mesure ; p70 restait VIDE et la version
        # était « non mesurable » au tri, quel que soit son gain. Le repère ne règle que le nombre de tirages.
        p70 = mod_jug.probabilite_que_le_gain_soit_du_hasard(ops70, 1.0 / n_versions if n_versions > 1
                                                             else contrat.REPERE_DE_LA_CHANCE)
        cases[contrat.COLONNE_P70] = "%.6g" % p70
    except ValueError as e:
        raisons.append("p70 : %s" % str(e)[:160])
    periode = periode_des_signaux_70(seances_de_la_fiche, frontiere, c.get("embargo_seances"), periode_jouee)
    if not ops70:
        raisons.append("hasard : aucune opération sur les 70 %")
    elif periode is None:
        raisons.append("hasard : aucune séance de signal avant la bande")
    else:
        rendu = mod_c2.tirer_le_jour_au_hasard(ops70, cours_du_jeu, univers, entree, admis, periode, decoupage,
                                               mod_c2.TIRAGES_DU_FILTRE_LARGE)
        m = mod_c2.mesurer_le_hasard(ops70, rendu)
        if m["raison"]:
            raisons.append("hasard : %s" % m["raison"][:160])
        else:
            # A-1668 : p mesurée sans tirage ; le mot au lieu du nombre
            cases[contrat.COLONNE_P_HASARD_70] = "%.6g" % m["valeur"]
            cases[contrat.COLONNE_TIRAGES_HASARD_70] = contrat.SANS_TIRAGE_A_METEO_EGALE
    cases[contrat.COLONNE_RAISON_E4_2_70] = " ; ".join(raisons)
    return cases


def origine_du_gain_70(mod_jug, mod_c2, juge, ops, seances_de_la_fiche, horizon, frontiere, periode_jouee, cours_du_jeu,
                       univers, reglages, mod_pos, entree, admis, lecture, recu, contrat, memoire_des_reventes=None):
    """Rend les cinq cases du côté 70 % du tableau « D'OÙ VIENT LE GAIN » : l'action et la revente au hasard.

    ① RÔLE — Ligne AFF-ORIGINE-DU-GAIN de la grille R-505 v2 : « le jour, l'action et la revente au hasard (A-1081),
      joués DES DEUX CÔTÉS de la coupure » (décision de Jean-Luc du 27-11-2026 à 16h40, « c'est le 1 »). Le côté 30 %
      est joué par la porte du juge ; le JOUR au hasard des 70 % est déjà mesuré par `condition_e4_2_70`
      (p_hasard_70) ; cette fonction mesure les DEUX autres sur les mêmes opérations des 70 %. AFFICHÉ, ne décide rien :
      le tri ne lit pas ces cases.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée, après `condition_e4_2_70` ; l'épreuve
      tests/EPREUVES_DES_MANQUES_DU_JUGE_Sam_05-12-2026.py (M4).
    ③ ENTRÉE — comme `condition_e4_2_70` (`mod_jug`, `mod_c2`, `ops`, `seances_de_la_fiche`, `horizon`, `frontiere`,
      `periode_jouee`, `cours_du_jeu` COUPÉS, `univers`, `entree`, `admis`, `contrat`) · `juge` : JUGE_DES_STRATEGIES
      (sa `jouer_une_entree`, pour la revente) · `reglages` : (tp, sl) de la version, en FRACTIONS, passés à l'étalon
      comme le fait la porte · `mod_pos` : le module des positions (la revente le joue) · `lecture` : la lecture du
      lecteur unique (son calendrier `seances` compte les durées observées) · `recu` : le reçu du jeu ·
      `memoire_des_reventes` : le dictionnaire partagé par les versions d'un passage, ou None.
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `net_glissement_paye` (sinon ValueError d'`operations_au_gain_juge`).
    ⑤ SORTIE — UNE valeur : le dictionnaire de `CONTRATS.cases_de_l_origine_du_gain_70` (cinq cases).
      [rend: 1]
    ⑥ TRAITEMENT — ① les opérations au GAIN JUGÉ coupées par `coupure_70_30` (`rendre_les_operations`), comme
      `condition_e4_2_70` · ② aucune opération, ou aucune séance de signal avant la bande (`periode_des_signaux_70`) →
      cases vides et la raison · ③ pour « valeur » puis « revente » : `mod_jug.etalon_hasard(ops70, cours_du_jeu,
      univers, tp, sl, horizon, mod_pos, mode, TIRAGES_DU_FILTRE_LARGE, entree, admis, période des signaux ; revente :
      `mod_c2.mecanique_de_la_revente` et le calendrier de la lecture)` puis `mod_jug.p_du_hasard(gain des 70 %, rendu)`
      — la MÊME mécanique et la MÊME part des tirages battus que la porte (`JUGER_UNE_FICHE._hasard`,
      `AFFICHER_LE_VERDICT._p_du_mode`), R-708.
    ⑦ UNITÉ — p sans unité ; tirages ; gains en EUROS.
    ⑧ POURQUOI — Le nombre de tirages est `MODULE_CONTROLE_2_DU_HASARD.TIRAGES_DU_FILTRE_LARGE` (199) ; la part « jour », elle, se calcule sans tirage (A-1668) ;
      CHOIX TECHNIQUE du lot, la loi ne fixe pas de nombre pour un affichage (la porte, elle, tire selon 0,05 ÷ k).
    ⑨ CE QUI CLOCHE — ① Le coût : deux étalons de plus par version (≈ opérations des 70 % × 199 achats ou reventes,
      mémoire de `entree` partagée pour « valeur », cache par (v, j, d) pour « revente ») ; NON MESURÉ sur les vraies
      données ni sur une combinatoire entière — seulement à la main, le 05-12-2026, sur une version du monde fictif de
      l'épreuve M4 (0,17 s pour les deux étalons). ② Un étalon qui ne tire rien (univers trop petit, aucune
      durée observée) rend un p vide et sa raison. ③ Le jour au hasard des 70 % est lu par `mesurer_le_hasard` (gardes
      d'A-1117, A-1118, A-1128), celui des 30 % par `p_du_hasard` seul : voir ⑨ de
      `CONTRATS.origine_du_gain_70_de_la_ligne`.
    ⑩ EFFET — Exécute le module des positions (achats et reventes imaginaires).
    ⑪ TERMINAISON — Rend la main, ou lève ValueError, RegardNonInscrit (sans reçu dans la fenêtre du regard unique).
      [sort: non]
    """
    jugees = mod_jug.operations_au_gain_juge(ops)
    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,
                              rendre_les_operations=True)
    ops70 = c.get("operations_70") or []
    if not ops70:
        return contrat.cases_de_l_origine_du_gain_70(None, None, None, None, "aucune opération sur les 70 %")
    periode = periode_des_signaux_70(seances_de_la_fiche, frontiere, c.get("embargo_seances"), periode_jouee)
    if periode is None:
        return contrat.cases_de_l_origine_du_gain_70(None, None, None, None, "aucune séance de signal avant la bande")
    net70 = math.fsum(o["net"] for o in ops70)
    tp, sl = reglages
    rendus = {}
    for mode in ("valeur", "revente"):
        sup = {} if mode == "valeur" else {
            "revendre": mod_c2.mecanique_de_la_revente(juge, cours_du_jeu, mod_pos, lecture, recu,
                                                              achat=getattr(entree, "achat_a_prix_fixe", None),
                                                              memoire=memoire_des_reventes),
            "seances": (lecture or {}).get("seances")}
        rendus[mode] = mod_jug.etalon_hasard(ops70, cours_du_jeu, univers, tp, sl, horizon, mod_pos, mode=mode,
                                             n_tirages=mod_c2.TIRAGES_DU_FILTRE_LARGE, entree=entree, admis=admis,
                                             periode=periode, **sup)
    (p_a, n_a, r_a), (p_r, n_r, r_r) = (mod_jug.p_du_hasard(net70, rendus[m]) for m in ("valeur", "revente"))
    raisons = ["%s : %s" % (nom, r[:160]) for nom, r in (("action", r_a), ("revente", r_r)) if r]
    return contrat.cases_de_l_origine_du_gain_70(p_a, n_a if p_a is not None else None, p_r,
                                                 n_r if p_r is not None else None, " ; ".join(raisons))


def effet_des_70(mod_jug, mod_courbe, ops, seances_de_la_fiche, horizon, frontiere, debut, derniere, cours_du_jeu,
                 contrat):
    """Rend les cinq cases de la taille d'effet des 70 % : l'entrée de l'analyse de puissance affichée au verdict.

    ① RÔLE — Lignes E4-4 et E5-4 de la grille R-505 v2 (« le nombre de données qu'il faudrait pour être jugée sur les
      30 % (analyse de puissance, A-1071) est AFFICHÉ » ; A-1103, Jean-Luc, 27-11-2026 à 21h38 : « on le fait sur les
      70 % », 22h04 : il ne bloque plus) : mesurer, là où la courbe des 70 % existe, le Sharpe par séance, l'asymétrie
      et l'aplatissement de la courbe du compte au cours de la version. La porte du juge en fait le nombre de séances
      nécessaire (`MODULE_COURBE_DU_COMPTE.assez_de_donnees_de_l_effet`), avec la barre du contrôle 1.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée ; l'épreuve tests/EPREUVES_DES_MANQUES_DU_JUGE_Sam_05-12-2026.py
      (M3).
    ③ ENTRÉE — `mod_jug`, `ops`, `seances_de_la_fiche`, `horizon`, `frontiere` : comme `condition_e4_2_70` ·
      `mod_courbe` : MODULE_COURBE_DU_COMPTE chargé · `debut` : le début de la période jouée · `derniere` : la
      dernière séance de la partie de réglage (celle où les cours du jeu sont coupés) · `cours_du_jeu` : les cours
      COUPÉS · `contrat` : CONTRATS_DES_FICHIERS.
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `net_glissement_paye`, `valeur` et `pe`.
    ⑤ SORTIE — UNE valeur : le dictionnaire de `CONTRATS.cases_de_l_effet_70` (cinq cases).
      [rend: 1]
    ⑥ TRAITEMENT — ① les opérations au GAIN JUGÉ coupées par `coupure_70_30` (les mêmes que `condition_e4_2_70`) ·
      ② le calendrier : les séances de la fiche de `debut` à `derniere` comprises (zéro une séance sans position, comme
      la courbe des 30 % de la porte, faite sur toutes les séances d'examen) · ③ `mod_courbe.courbe_du_compte(ops70,
      calendrier, clôtures des cours du jeu)` · ④ `mod_courbe.effet_de_la_courbe` ; une erreur → cases vides et sa
      raison.
    ⑦ UNITÉ — Rendement : fraction du capital ENGAGÉ par séance ; Sharpe par séance ; séances.
    ⑧ POURQUOI — Les mêmes opérations (gain jugé, glissement payé, A-1068 (c)) et la même fabrication de courbe que le
      contrôle 1 des 30 % (`JUGER_UNE_FICHE._donnees_du_sharpe_de_l_envoi`) : l'effet mesuré sur les 70 % est dans
      l'unité de la barre qui le juge sur les 30 % (R-708).
    ⑨ CE QUI CLOCHE — ① La courbe des 70 % est faite sur les cours COUPÉS : une position encore ouverte à la dernière
      séance de la partie de réglage est valorisée à son dernier cours (A-1154, par `courbe_du_compte`). ② Le point
      « autocorrélation » de l'en-tête de MODULE_COURBE_DU_COMPTE.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si `operations_au_gain_juge` refuse.
      [sort: non]
    """
    jugees = mod_jug.operations_au_gain_juge(ops)
    c = mod_jug.coupure_70_30(jugees, seances_de_la_fiche, horizon=horizon, frontiere=frontiere,
                              rendre_les_operations=True)
    ops70 = c.get("operations_70") or []
    if not ops70:
        return contrat.cases_de_l_effet_70(None, "aucune opération sur les 70 %")
    calendrier = sorted(d for d in seances_de_la_fiche if debut <= d <= derniere)
    try:
        courbe = mod_courbe.courbe_du_compte(ops70, calendrier, mod_courbe.clotures_des_cours(cours_du_jeu))
    except (ValueError, KeyError, TypeError) as e:
        return contrat.cases_de_l_effet_70(None, "courbe du compte des 70 %% impossible : %s" % str(e)[:160])
    effet, raison = mod_courbe.effet_de_la_courbe(courbe)
    return contrat.cases_de_l_effet_70(effet, raison)


def operations_au_dela_de_l_alerte(mod_jug, ops, seances_de_la_fiche, horizon, frontiere, seuil):
    """Compte les opérations des 70 % tenues plus de `seuil` séances : l'ALERTE SANS VENTE.

    ① RÔLE — E3-S1 (lot M) : la colonne `operations_70_au_dela_de_l_alerte`.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée ; l'épreuve EPREUVES_DU_LOT_M (M3).
    ③ ENTRÉE — comme `mesures_par_type` (`mod_jug`, `ops`, `seances_de_la_fiche`, `horizon`, `frontiere`) · `seuil` :
      CONTRATS.SEANCES_DE_L_ALERTE_SANS_VENTE (20).
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `date_entree` et `date_sortie` (AAAA-MM-JJ).
    ⑤ SORTIE — UNE valeur : un entier.
      [rend: 1]
    ⑥ TRAITEMENT — ① la durée tenue = séances du calendrier de la fiche après l'achat jusqu'à la vente comprise (R-112 :
      des séances du calendrier, jamais des lignes de cours) · ② les opérations au-delà du seuil passent par
      `coupure_70_30` (la seule coupe) ; on rend le nombre de celles des 70 %.
    ⑦ UNITÉ — Opérations ; le seuil en séances.
    ⑧ POURQUOI — Principe de Jean-Luc du 23-10-2026, loi R-505 v2 étape 3, « LA SORTIE » ① : « une position ne sort
      qu'à l'objectif ou au stop […] avec une alerte sans vente au-delà de la 20e séance ». Ce n'est PAS une vente :
      les opérations restent dans tous les chiffres ; ce n'est pas une condition du tri.
    ⑨ CE QUI CLOCHE — Une position NON TERMINÉE (fin des données) est comptée jusqu'à sa date de sortie écrite.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import bisect
    cal = sorted(seances_de_la_fiche)
    longues = [o for o in ops
               if bisect.bisect_right(cal, o["date_sortie"]) - bisect.bisect_right(cal, o["date_entree"]) > seuil]
    if not longues:
        return 0
    c = mod_jug.coupure_70_30(longues, seances_de_la_fiche, horizon=horizon, frontiere=frontiere)
    return (c.get("res_70") or {"n": 0}).get("n", 0)


def retirees_par_la_purge_70(mod_jug, ops, seances_de_la_fiche, horizon, frontiere):
    """Compte les opérations des 70 % retirées par la PURGE de la coupure 70/30.

    ① RÔLE — AFF-RETIRES-PAR-LA-PURGE (lot R3B, 03-12-2026) : la colonne
      CONTRATS.COLONNE_DES_RETIREES_PAR_LA_PURGE_70 du fichier RESULTATS_DES_VERSIONS.
    ② CONTEXTE D'APPEL — `main`, une fois par version jouée, à côté de `operations_au_dela_de_l_alerte` ; l'épreuve
      tests/EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py (cas PU1).
    ③ ENTRÉE — comme `partie_de_reglage`, soit `mod_jug` (MODULE_JUGEMENT chargé) · `ops` : les opérations jouées ·
      `seances_de_la_fiche` · `horizon` (séances, ou COMMUN.HORIZON_AUCUNE) · `frontiere` (AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — Celles de `coupure_70_30` (frontière dans le calendrier ; pour « aucune », chaque opération
      porte `date_sortie` et `motif`).
    ⑤ SORTIE — UNE valeur : un entier ≥ 0, `n_purgees` de la coupure.
      [rend: 1]
    ⑥ TRAITEMENT — ① la coupure, SUR LES MÊMES OPÉRATIONS que `partie_de_reglage` (au gain jugé,
      `operations_au_gain_juge` : la purge ne lit que les dates, le nombre est le même ; la même entrée garde la même
      coupe, R-708) · ② rendre `n_purgees` (rendu TOUJOURS depuis le lot A, zéro sans opération).
    ⑦ UNITÉ — Opérations.
    ⑧ POURQUOI — Loi R-505 v2, A-1106 : « Une opération retirée par la purge ne compte d'aucun côté ; leur nombre est
      affiché ». La purge se fait sur les 70 % (la moulinette) ; la porte ne joue que les 30 % : le nombre doit voyager
      dans le fichier de résultats pour arriver au verdict (note du lot A, §7). Une coupure de plus par version, comme
      `operations_au_dela_de_l_alerte` et `mesures_par_type` (la seule coupe, appelée, jamais recopiée).
    ⑨ CE QUI CLOCHE — `partie_de_reglage` a déjà fait cette coupure : sa sortie (deux valeurs, lue par trois épreuves)
      n'est pas élargie, d'où un second appel — un coût, pas un écart.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si la coupure refuse (frontière hors du calendrier).
      [sort: non]
    """
    c = mod_jug.coupure_70_30(mod_jug.operations_au_gain_juge(ops), seances_de_la_fiche, horizon=horizon,
                              frontiere=frontiere)
    if "motif" in c:
        raise ValueError("coupure 70/30 impossible : %s" % c["motif"])
    return int(c["n_purgees"])


def lire_la_ligne_de_commande(arguments):
    """Sépare les arguments de position et l'option `--cours=`, et refuse une option mal écrite.

    ① RÔLE — Lire la ligne de commande comme le juge des stratégies la lit (`main` du juge, lignes
      `_args = ...` et `_mal = ...`, 27-10-2026), pour que `--cours=` veuille dire la même chose ici et là.
    ② CONTEXTE D'APPEL — `main`, une fois, avant tout ; et les épreuves du tri
      (`tests/EPREUVES_DU_TRI_ET_DE_LA_FIN_CALCULEE_Mer_11-11-2026.py`), par import.
    ③ ENTRÉE — `arguments` : la liste des arguments, sans le nom du programme (`sys.argv[1:]`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : la liste des arguments de position ; le fichier de cours nommé par
      `--cours=`, ou None sans l'option ; le motif du refus, ou None si la ligne est bien écrite.
      [rend: 3]
    ⑥ TRAITEMENT — ① séparer ce qui commence par « -- » du reste · ② refuser toute option qui n'est pas
      « --cours=<quelque chose> » · ③ refuser « --cours= » écrit deux fois · ④ rendre le fichier nommé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecture et superviseur du 27-10-2026, sur le juge : « --cours fichier », sans « = »,
      était ignoré, et « fichier » devenait la fiche visée. Ici, il deviendrait le troisième argument de
      position. Le refus de deux `--cours=` est PLUS STRICT que le juge, qui prend le premier en silence :
      deux fichiers de cours pour un lancement, c'est une ligne de commande à reprendre, pas un choix.
    ⑨ CE QUI CLOCHE — C'est une seconde écriture de la lecture du juge (R-708) : le juge ne l'expose pas
      comme fonction. Si le juge accepte un jour une autre option, ce programme la refusera : il rougit,
      il ne se tait pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    positions = [a for a in arguments if not a.startswith("--")]
    options = [a for a in arguments if a.startswith("--")]
    mal = [a for a in options if not (a.startswith(OPTION_COURS) and len(a) > len(OPTION_COURS))]
    if mal:
        return positions, None, ("option inconnue ou mal écrite : %s (seule « --cours=<fichier> » existe)"
                                 % mal)
    if len(options) > 1:
        return positions, None, "option « --cours= » écrite %d fois : %s" % (len(options), options)
    return positions, (options[0][len(OPTION_COURS):] if options else None), None


def fin_utilisable(dates_par_valeur, debut, fin_de_la_fiche, horizon_max):
    """Calcule la fin de période la plus tardive qui laisse assez de séances après elle à chaque valeur.

    ① RÔLE — Donner, PAR PROGRAMME, la fin de la période jouée (plan V7, bloc 5g, complément du
      11-11-2026 à 20h17 : « LA FIN DE LA PÉRIODE SE CALCULE PAR PROGRAMME, ELLE NE S'ÉCRIT PAS À LA MAIN »).
    ② CONTEXTE D'APPEL — `main`, une fois, après le calibrage et la version identique ; les épreuves du tri,
      par import, sur de vraies séries de cours.
    ③ ENTRÉE — `dates_par_valeur` : pour chaque valeur jouée (son mnémonique), la liste TRIÉE des dates
      de ses séances, AAAA-MM-JJ, telle que le lecteur unique les rend · `debut` et `fin_de_la_fiche` : les
      bornes rendues par la porte 0 · `horizon_max` : l'horizon le plus long de la combinatoire, en séances.
    ④ CONDITIONS D'ENTRÉE — Au moins une valeur ; `horizon_max` est un entier ≥ 0, 0 = toutes les versions sont
      « aucune » (relecteur neuf E1F phase 2, m-2 : `main` lui passe alors 0 ; le besoin vaut 1 séance).
    ⑤ SORTIE — DEUX valeurs : la fin calculée (AAAA-MM-JJ), ou None si aucune fin ne laisse assez de
      séances ; la valeur qui la limite (celle dont les cours s'arrêtent le plus tôt ; None si c'est la
      fiche qui limite), ou la première valeur fautive si la fin est None.
      [rend: 2]
    ⑥ TRAITEMENT — ① le besoin est `horizon_max + 1` séances après la fin : la séance d'achat (l'Open du
      lendemain du signal, R-601) puis `horizon_max` séances de détention · ② pour chaque valeur, la
      séance qui doit rester après la fin est `dates[-besoin]` ; une valeur qui n'a pas `besoin + 1`
      séances ne laisse aucune fin · ③ la borne est la plus précoce de ces séances · ④ si la borne tombe
      après la fin écrite dans la fiche, la fin de la fiche est gardée telle quelle · ⑤ sinon la fin est la
      DERNIÈRE séance, parmi celles des valeurs jouées, qui tombe avant la borne ; elle n'est donc pas
      forcément une séance de la valeur qui limite (une valeur en trou n'empêche pas les autres de jouer
      jusqu'à la veille de sa séance) · ⑥ aucune séance entre le début de la fiche et la borne vaut
      « aucune fin ».
    ⑦ UNITÉ — Des dates AAAA-MM-JJ ; des séances.
    ⑧ POURQUOI — Une position achetée le dernier jour doit avoir une fin connue, sinon elle est fermée à
      la fin des données, avant son horizon, sans alerte (relecture du 08-10-2026, défaut N3). Exemple
      réel du 11-11-2026 à 19h53 : la fiche IND-001-RETEST portait une fin au 30-10-2026 écrite à la
      main, Accor n'avait que 7 séances après, pour une durée essayée de 25 ; le Chat a dû ramener la fin
      à la main au 05-10-2026, la 26e séance d'Accor avant sa dernière. La même condition, `marge <
      h_max + 1`, existait déjà ici en REFUS : elle devient un CALCUL, et le refus reste comme garde-fou.
      La fin de la fiche n'est jamais dépassée : la fiche dit jusqu'où on a le droit de regarder.
    ⑨ CE QUI CLOCHE — ① Les séances comptées sont celles du fichier de cours, trous exclus ; une valeur
      suspendue longtemps à la fin compterait moins de jours de calendrier. ② Cette fonction ne borne pas le recul :
      `main` le borne ensuite par `recul_maximum` (calculé, A-1100 ; relecteur neuf du
      11-11-2026, D6) et refuse au-delà en nommant la valeur qui limite.
      ③ La fin dépend des valeurs jouées : une valeur sortie de la cote tôt ramène la fin de tous.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    besoin = horizon_max + 1
    borne, limite = None, None
    for m in sorted(dates_par_valeur):
        dates = dates_par_valeur[m]
        if len(dates) < besoin + 1:
            return None, m
        if borne is None or dates[-besoin] < borne:
            borne, limite = dates[-besoin], m
    if borne > fin_de_la_fiche:
        return fin_de_la_fiche, None          # la fiche laisse déjà assez de séances : sa fin est gardée telle quelle
    candidates = [d for ds in dates_par_valeur.values() for d in ds if debut <= d < borne]
    if not candidates:
        return None, limite
    return max(candidates), limite


def arreter(message):
    """Affiche un motif d'arrêt et rend le code d'échec.

    ① RÔLE — Donner une seule forme à tous les arrêts.
    ② CONTEXTE D'APPEL — `main`, à chaque condition manquée.
    ③ ENTRÉE — `message` : le motif, en français.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'entier 1.
      [rend: 1]
    ⑥ TRAITEMENT — ① afficher « ARRÊT : » et le motif · ② rendre 1.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un arrêt doit se lire sans ambiguïté sur un téléphone.
    ⑨ CE QUI CLOCHE — Rien vu.
    ⑩ EFFET — Une ligne affichée.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    print("ARRÊT : %s" % message)
    return 1


def codes(texte):
    """Découpe un univers comme le juge le découpe.

    ① RÔLE — Comparer deux univers sans dépendre de l'ordre ni des espaces.
    ② CONTEXTE D'APPEL — `controler_fusion`, deux fois par version.
    ③ ENTRÉE — `texte` : un univers écrit « TTE,ENGI,... ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste TRIÉE des codes en majuscules, doublons gardés.
      [rend: 1]
    ⑥ TRAITEMENT — ① couper sur la virgule · ② retirer les espaces · ③ mettre en
      majuscules · ④ écarter le vide.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `jouer` découpe exactement ainsi (ligne `demandes = ...`). Une
      liste et non un ensemble : un ensemble effaçait un doublon « TTE,TTE », que
      `jouer` joue deux fois (relecture du 08-10-2026, défaut N4).
    ⑨ CE QUI CLOCHE — C'est une seconde écriture de ce découpage : si le juge
      change le sien, celui-ci ne suivra pas. Le juge n'expose pas de fonction
      à appeler.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return sorted(x.strip().upper() for x in (texte or "").split(",") if x.strip())


def valeurs_de_l_univers(J, texte, cours, mnemo, lecture):
    """Rend les valeurs qu'un univers fait jouer : {nom dit à l'écran : clé de la série de cours}.

    ① RÔLE — Traduire la case univers d'une version en clés de cours, pour la fin calculée, le contrôle des frais et les
      séries quotidiennes de ce programme — y compris le mot « composition du jour », sans le redéfinir.
    ② CONTEXTE D'APPEL — `main`, pour chaque version (fin calculée, frais, séries quotidiennes).
    ③ ENTRÉE — `J` : le juge chargé (celui du dépôt joué) · `texte` : la case univers · `cours` : clé → séances, lues
      EN ENTIER par le lecteur unique · `mnemo` : la table des mnémoniques · `lecture` : le second rendu de
      `J.lire_par_le_lecteur`.
    ④ CONDITIONS D'ENTRÉE — Pour le mot : une lecture qui dit la composition (sinon ValueError du juge, avant tout jeu).
    ⑤ SORTIE — UNE valeur : le dictionnaire {nom : clé}. Univers écrit : {mnémonique : clé traduite}, comme avant le
      02-12-2026, présente ou non dans les cours. Composition du jour : {clé : clé} des valeurs que `J.valeurs_jouees`
      rend. Exemple mesuré le 02-12-2026 sur le témoin des 20 ans : 76 clés, dont SORTIE54 (Lagardère), sans MT.
      [rend: 1]
    ⑥ TRAITEMENT — ① `J.est_la_composition_du_jour` · ② oui : `J.valeurs_jouees` (la traduction du juge) · ③ non :
      chaque code de `codes`, traduit par `mnemo`, repli `J.cle_valeur` (le geste d'avant, inchangé).
    ⑦ UNITÉ — Des clés de valeurs.
    ⑧ POURQUOI — R-708 : la composition du jour se lit dans la table des PASSAGES par le juge (`valeurs_jouees`) ; la
      recopier ici aurait divergé. Avant le 02-12-2026 (lot UNIVERS2), le mot se traduisait en une clé inexistante
      (« COMPOSITION_DU_JOUR ») et ce programme s'arrêtait : « aucune valeur de l'univers n'a de séance dans les 70 % ».
    ⑨ CE QUI CLOCHE — Le geste de l'univers écrit (③) reste une seconde écriture de la traduction du juge (`codes`, ⑨).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (mot mêlé à des codes, lecture sans composition). Aucun de mes appels
      ne peut ne pas revenir.
      [sort: non]
    """
    if J.est_la_composition_du_jour(texte):
        return {v: v for v in J.valeurs_jouees({"univers": texte}, cours, mnemo, lecture)[0]}
    return {m: mnemo.get(m, J.cle_valeur(m)) for m in codes(texte)}


def fusionner(fiche, version):
    """Rend une copie de la fiche portant les réglages de la version.

    ① RÔLE — Fabriquer la fiche jouable d'une version.
    ② CONTEXTE D'APPEL — `main`, une fois par version.
    ③ ENTRÉE — `fiche` : la ligne du registre · `version` : la ligne de la
      combinatoire.
    ④ CONDITIONS D'ENTRÉE — Les deux portent tp, sl, horizon et univers.
    ⑤ SORTIE — UNE valeur : la fiche fusionnée, un nouveau dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — ① copier la fiche, avec le signal qu'elle nomme · ② y remplacer
      tp, sl, horizon, univers, et `quand_jouer`, `reglages_signal` et `entree` si la version les porte (REGLAGES_FACULTATIFS).
    ⑦ UNITÉ — tp et sl en fractions ; horizon en séances. Un seuil de 1 ou plus (100 % et plus) est écrit dans la
      fiche en pourcents marqués « % » (`COMMUN.seuil_de_version_pour_la_fiche`, 02-12-2026).
    ⑧ POURQUOI — DECLINER le prescrit dans son en-tête : la version ne porte que
      ce qui varie, le reste vient de la fiche.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun : la fiche d'origine n'est pas modifiée.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import COMMUN
    f = dict(fiche)
    for k in REGLAGES:
        # UN SEUIL DE 100 % OU PLUS GARDE SA VALEUR (02-12-2026, A-1150) : « 1.5 » sans « % » serait relu +1,5 %.
        f[k] = COMMUN.seuil_de_version_pour_la_fiche(version[k]) if k in ("tp", "sl") else version[k]
    for k in REGLAGES_FACULTATIFS:   # présent dans la version : il remplace celui de la fiche (lot W2e-FIX)
        if k in version:
            f[k] = version[k]
    return f


def empreinte_de_la_version(J, fiche, version, lire_module):
    """Rend l'empreinte des réglages d'une version de la moulinette : celle de la fiche fusionnée qu'on joue.

    ① RÔLE — Donner à une version la MÊME empreinte que la fiche du registre qui porterait ses réglages (superviseur
      R-759 du 14-11-2026, CARNET partie 1, §4.2 : « une version de moulinette EST une fiche fusionnée »).
    ② CONTEXTE D'APPEL — `main`, une fois par version, pour la colonne `empreinte_des_reglages` du fichier de
      résultats ; les épreuves (fiche et version aux mêmes réglages).
    ③ ENTRÉE — `J` : le module du juge · `fiche` : la dernière ligne de la fiche au registre · `version` : une ligne de
      la combinatoire · `lire_module` : la fonction de `J.lire_module_du_jour`.
    ④ CONDITIONS D'ENTRÉE — Celles de `fusionner`.
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux. Exemple réel : C5E10-OBS-V1-E01-0914 (tp 0,04, sl 0,025,
      20 séances, les 10 valeurs de la fiche) rend l'empreinte de la fiche C5E10-OBS-V1 elle-même.
      [rend: 1]
    ⑥ TRAITEMENT — `fusionner`, puis `J.empreinte_des_reglages`, premier élément.
    ⑦ UNITÉ — Une empreinte, comparable par égalité seulement.
    ⑧ POURQUOI — Une seule définition de l'empreinte (R-708) : l'ancienne empreinte du tri ne hachait que quatre
      réglages et ne voyait pas le signal (relecteur neuf du 14-11-2026, D2). Écrite AU MOMENT DU JEU, elle ne relit
      pas la fiche du jour au moment du tri (⑨ de l'ancienne fonction du tri).
    ⑨ CE QUI CLOCHE — Le module est lu au jour du jeu (voir ⑨ ① d'`empreinte_des_reglages`).
    ⑩ EFFET — Celui de `lire_module`.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève le juge.
      [sort: non]
    """
    return J.empreinte_des_reglages(fusionner(fiche, version), lire_module)[0]


def controler_fusion(J, fusion, version):
    """Vérifie que le juge lira bien les réglages de la version.

    ① RÔLE — Empêcher qu'une case oubliée à la fusion produise un résultat faux
      sans alerte.
    ② CONTEXTE D'APPEL — `main`, une fois par version, avant de la jouer.
    ③ ENTRÉE — `J` : le module du juge · `fusion` : la fiche fusionnée ·
      `version` : la ligne de la combinatoire.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des écarts, vide si tout concorde.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire tp et sl par `pourcent` du juge et les comparer à la
      version ; « sans stop » et « sans objectif » (A-1666) se comparent comme des mots (`COMMUN.est_le_mot_du_stop_aucun`,
      `COMMUN.est_le_mot_de_l_objectif_aucun`), une vente sur signal comme
      une vente (`COMMUN.lire_vente_sur_signal`, A-645) ·
      ② lire l'horizon par `lire_horizon` ; « aucune » se compare comme un mot
      (`COMMUN.lire_horizon_ou_aucune`) · ③ comparer les univers.
    ⑦ UNITÉ — Fractions ; séances.
    ⑧ POURQUOI — Relecture du 08-10-2026 (défaut A2) : une fusion qui oubliait
      l'horizon écrivait 125 842,31 € pour une version à 5 séances, au lieu de
      73 093,64 €, sans aucune alerte.
    ⑨ CE QUI CLOCHE — Rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; `pourcent` et `lire_horizon` peuvent lever sur
      une case illisible.
      [sort: non]
    """
    import COMMUN   # déjà chargé par le juge : le même module, donc les mêmes sentinelles (lecture des mots, R-708)
    ecarts = []
    for k in ("tp", "sl"):
        # LA VENTE SUR SIGNAL (A-645, 25-12-2026) : comparée comme une vente ; ne passe jamais par `pourcent`.
        ventes = [COMMUN.lire_vente_sur_signal(x) if k == "tp" else None for x in (fusion[k], version[k])]
        if ventes != [None, None]:
            if ventes[0] != ventes[1]:
                ecarts.append("%s lu %r, version %r" % (k, fusion[k], version[k]))
            continue
        # « SANS STOP » (A-541, 19-10-2026 ; mission VENTE du 11-11-2026) : un mot, comparé comme un mot ; il ne passe
        # jamais par `pourcent`, qui le lirait illisible.
        # « SANS OBJECTIF » (A-1666, 27-12-2026) : de même, pour l'objectif.
        est_le_mot = COMMUN.est_le_mot_du_stop_aucun if k == "sl" else COMMUN.est_le_mot_de_l_objectif_aucun
        mots = [est_le_mot(x) for x in (fusion[k], version[k])]
        if any(mots):
            ecart = not all(mots)
        else:
            ecart = abs(J.pourcent(fusion[k]) - float(version[k])) > 1e-12
        if ecart:
            ecarts.append("%s lu %r, version %r" % (k, fusion[k], version[k]))
    # LA DURÉE « AUCUNE » (A-645, mission VENTE) : reconnue par la lecture commune ; un nombre reste lu par le juge.
    aucunes = [COMMUN.lire_horizon_ou_aucune(x) is COMMUN.HORIZON_AUCUNE for x in (fusion["horizon"], version["horizon"])]
    if any(aucunes):
        if not all(aucunes):
            ecarts.append("horizon lu %r, version %r" % (fusion["horizon"], version["horizon"]))
    elif J.lire_horizon(fusion["horizon"]) != int(version["horizon"]):
        ecarts.append("horizon lu %r, version %r" % (fusion["horizon"], version["horizon"]))
    if codes(fusion["univers"]) != codes(version["univers"]):
        ecarts.append("univers lu %r, version %r" % (fusion["univers"], version["univers"]))
    # « QUAND JOUER » (lot W2e-FIX) : comparé comme l'ENSEMBLE des types de marché que lit le juge (MODULE_QUAND_JOUER,
    # R-708), seulement si la version le porte.
    if "quand_jouer" in version:
        import MODULE_QUAND_JOUER as _Q
        if _Q.lire_quand_jouer(fusion.get("quand_jouer") or _Q.TOUJOURS) != _Q.lire_quand_jouer(version["quand_jouer"]):
            ecarts.append("quand_jouer lu %r, version %r" % (fusion.get("quand_jouer"), version["quand_jouer"]))
    # L'ACHAT À PRIX FIXÉ (A-1666, 27-12-2026) : comparé comme le juge le lit ; illisible, c'est un écart
    if "entree" in version and (COMMUN.lire_achat_a_prix_fixe(version["entree"]) is None or COMMUN.lire_achat_a_prix_fixe(
            fusion.get("entree")) != COMMUN.lire_achat_a_prix_fixe(version["entree"])):
        ecarts.append("entree lu %r, version %r" % (fusion.get("entree"), version["entree"]))
    # LES RÉGLAGES DU SIGNAL (A-542, 25-12-2026) : comparés comme le juge les lit (`reglages_du_texte`, R-708)
    if "reglages_signal" in version and J.reglages_du_texte(J.declaration_du_signal(fusion)[2]) != J.reglages_du_texte(
            J.declaration_du_signal(version)[2]):
        ecarts.append("reglages_signal lu %r, version %r" % (J.declaration_du_signal(fusion)[2], J.declaration_du_signal(version)[2]))
    return ecarts


def refus_des_versions(contrat, J, mod_pos, base, fiche, versions):
    """Rend les refus du contrat de stratégie pour chaque version de la combinatoire, fusionnée avec la fiche.

    ① RÔLE — Passer CHAQUE version au contrat de stratégie (A-923), pas seulement la fiche du registre (M5 du RELU
      e77edfacf, 20-11-2026).
    ② CONTEXTE D'APPEL — `main`, une fois, avant le calibrage, après que la fiche elle-même a passé le contrat.
    ③ ENTRÉE — `contrat` : le module CONTRATS_DES_FICHIERS chargé · `J` : le juge · `mod_pos` : le module de positions
      (None : le contrat le charge, ou lève s'il manque) · `base` : la racine · `fiche` : la dernière ligne de la fiche
      au registre · `versions` : les lignes de la combinatoire. Exemple réel : COMBINATOIRE_C5E10-OBS-V1_E01, 2 695
      versions.
    ④ CONDITIONS D'ENTRÉE — Chaque version porte les cases de REGLAGES (celles de `fusionner`).
    ⑤ SORTIE — UNE valeur : la liste des refus, VIDE si toutes les versions suivent le contrat ; chaque refus est
      « <id_version> — <case> : <motif> » (le texte rendu par `manques_du_contrat`, case nommée en tête). Exemple mesuré
      (20-11-2026) : version 0001 réécrite « TTE,ZZZ » → « C5E10-OBS-V1-E01-0001 — univers : mnémonique(s) absent(s) du
      référentiel : ZZZ ».
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque version : `fusionner` (la fiche jouée), son `etat_vie` mis à
      `contrat.ETAT_D_UNE_VERSION_DE_MOULINETTE` (« LABO » : une version se joue au laboratoire, jamais au soir), puis
      `contrat.manques_du_contrat` sur elle ; chaque refus préfixé de l'identifiant de la version.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La combinatoire fait varier univers, tp, sl et horizon par version ; la fiche seule au contrat
      laissait jouer une version « TTE,ZZZ », arrêtée plus loin par la marge de cours sans nommer la case (RELU
      e77edfacf, M5). Le contrôle vit au contrat, il est APPELÉ ici (R-708 : deux écritures d'une même chose divergent).
      L'état « LABO » : sans lui, les contrôles du SOIR s'appliquaient aux versions d'une fiche suivie par le soir
      (mesuré le 20-11-2026 : 245 refus faux sur 3 675 versions de C5E10-QA-V1, toutes à « sans stop », réglage que
      PREPARER ⓪ propose et que ce programme joue).
    ⑨ CE QUI CLOCHE — ① Durée : un appel du contrat par version (mesuré le 20-11-2026 après la mémoire du chemin du
      référentiel : voir la note echanges/A_RELIRE.md) ; sous --tranche, TOUTE la combinatoire est contrôlée à chaque
      tranche, comme ses autres contrôles. ② Les avis du contrat (`avis_du_contrat`) ne sont pas rendus ici. ③ La fiche
      elle-même reste contrôlée sous SON état (contrôles du soir compris) : une fiche QA à « sans stop » est refusée —
      éprouvé par JOUER lui-même depuis le 20-11-2026 (E24 de tests/EPREUVES_DU_CONTRAT_DE_STRATEGIE_Jeu_19-11-2026.py,
      sabotage S18 ; M1 du RELU 33ee384ae).
    ⑩ EFFET — Celui de `manques_du_contrat` (lit, charge le module de signal de la fiche au premier appel).
    ⑪ TERMINAISON — Rend la main ; laisse passer ContratImpossible (le contrôle n'a pas tourné), que `main` rend en 2.
      [sort: non]
    """
    refus = []
    for v in versions:
        version_au_labo = dict(fusionner(fiche, v), etat_vie=contrat.ETAT_D_UNE_VERSION_DE_MOULINETTE)
        for r in contrat.manques_du_contrat(version_au_labo, base, J=J, mod_pos=mod_pos):
            refus.append("%s — %s" % (v["id_version"], r))
    return refus


def seul_empechement_sans_stop(sortie, ident):
    """Dit si le juge a rendu 1 pour cette seule raison : la fiche est « sans stop », le test du pire ne peut pas se faire.

    ① RÔLE — Ne pas prendre un manque de la FICHE pour un défaut de l'INSTRUMENT.
    ② CONTEXTE D'APPEL — `calibrer_par_le_juge`, quand le juge rend 1.
    ③ ENTRÉE — `sortie` : le texte du juge · `ident` : la fiche visée.
    ④ CONDITIONS D'ENTRÉE — Le juge a été lancé sur cette seule fiche.
    ⑤ SORTIE — UNE valeur : vrai ou faux. Dans le doute, faux.
      [rend: 1]
    ⑥ TRAITEMENT — ① une seule fiche en échec, et c'est elle · ② la phrase CONTRATS.PIRE_NON_FAIT_SANS_STOP, une fois ·
      ③ aucune autre panne écrite.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Mesuré le 25-12-2026 sur un monde fabriqué aux vrais trous de cotation : une grille dont la fiche
      d'origine est « sans stop » (la règle du livre de Connors, A-1656) s'arrêtait ici, sans aucun chiffre, pour 7
      positions détenues quand un cours manque. Les fiches d'avant avaient toutes un stop. RIEN N'EST ASSOUPLI : le juge
      rend toujours 1 à l'étape ④, et l'examen final rend NON TRANCHÉE (A-1388, A-1394).
    ⑨ CE QUI CLOCHE — Lit le texte du juge : une phrase changée rend faux, donc l'arrêt d'avant.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    lignes = [l.strip() for l in sortie.splitlines()]
    return ([l.split(" — ")[0] for l in lignes if l.startswith("FICHES EN ÉCHEC")] == ["FICHES EN ÉCHEC (1) : %s" % ident]
            and sum(": " + _C.PIRE_NON_FAIT_SANS_STOP in l for l in lignes) == 1
            and not any("EN ÉCHEC (ce n'est pas un refus)" in l or ": EN ÉCHEC — " in l for l in lignes))


def calibrer_par_le_juge(base, ident, cours=None, essai=False, partie=None):
    """Lance le juge seul sur la fiche et lit son verdict.

    ① RÔLE — Prouver que l'instrument retrouve les chiffres de référence avant de
      jouer quoi que ce soit.
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `base` : la racine du dépôt · `ident` : l'identifiant de la fiche · `cours` : le
      fichier de cours de `--cours=`, relatif à la racine, ou None pour le fichier maître · `essai` : vrai sous
      l'option « --essai-sans-regard » (A-863), qui est alors passée au juge ; ses lignes, toutes marquées, sont
      lues privées de la marque · `partie` : (dernière séance lue, fin des achats) de la partie de réglage, passées au
      juge par CONTRATS.OPTION_DE_LA_PARTIE_DE_REGLAGE (27-11-2026, A-1078) : le juge coupe les cours, joue la fiche
      jusqu'à la fin donnée et NE JUGE PAS ; None : l'appel d'avant (plus aucun appelant de ce fichier).
      L'environnement : la variable CONTRATS.VARIABLE_D_ETALONNAGE_DU_CALIBRAGE (« ETALONNAGE_DU_CALIBRAGE_PAR_LE_JUGE »,
      A-1472), si elle est posée, désigne un dossier d'étalonnage réservé au calibrage.
    ④ CONDITIONS D'ENTRÉE — Le juge est dans `programmes/` sous la racine.
    ⑤ SORTIE — DEUX valeurs : vrai si le juge est calibré et rend 0 (ou 1 pour la seule raison de
      `seul_empechement_sans_stop`, alors affichée) ; la ligne de
      résultat qu'il affiche pour la fiche, ou None.
      [rend: 2]
    ⑥ TRAITEMENT — ① lancer le juge avec l'identifiant, et `--cours=` s'il est donné, pour que
      la ligne qu'il affiche soit jouée sur les mêmes cours que ce programme · ② exiger le code 0, la
      phrase « calibrage sur le TEMOIN du golden » et la phrase « OK, l'instrument
      est calibre » · ③ relever la ligne
      « N operations . X % de reussite . G EUR ». L'environnement du juge : celui de ce programme, sauf que
      VARIABLE_D_ETALONNAGE_DU_CALIBRAGE, si elle est posée, y devient CONTRATS.VARIABLE_D_ETALONNAGE
      (« ETALONNAGE_DU_DEPOT », A-952), que le juge lit pour son seul calibrage ; absente, l'environnement est
      transmis tel quel, à l'octet comme avant le 13-12-2026.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le calibrage du juge compare au tableau des 100 opérations de
      référence, sur le témoin du golden. Le refaire ici serait une seconde
      écriture (R-708). Le témoin est exigé : sans lui, le juge ne compare plus
      que le nombre d'opérations et se dit quand même calibré (défaut N2). La transmission de l'étalonnage :
      décision de Jean-Luc du 13-12-2026 à 13h22 (« 1 » après « Que ferait un expert ? », A-1472) — un DOSSIER
      D'ÉTALONNAGE non tronqué, réservé au seul calibrage du juge. Cas mesuré : passage GitHub RepABT0 de 03h50 le
      13-12-2026 (pointe 996f13862) : les 47 tranches de la répétition à blanc s'arrêtent sur « CALIBRAGE PAR LE
      JUGE SEUL : ÉCHEC », car le monde arrêté au 2018-05-14 a perdu les listes 2024 de VALEURS_TTF.csv
      (« FraisNonChiffrables ») et les dividendes 2024-2026 (97/100 sorties). Poser ETALONNAGE_DU_DEPOT pour toute la
      chaîne l'aurait donné à tout programme qui la lit ; ici, seul ce processus-là la reçoit.
    ⑨ CE QUI CLOCHE — Ce calibrage ne porte que sur les réglages de la fiche ; les
      autres réglages sont protégés par le témoin de résultats (voir `main`).
      Dépend du texte affiché par le juge : s'il change sa phrase,
      ce contrôle s'arrête (il rougit, il ne se tait pas).
    ⑩ EFFET — Lance un processus avec `-B`, pour que Python n'écrive pas de
      fichiers compilés ; le juge lui-même n'écrit aucun fichier.
    ⑪ TERMINAISON — Rend la main ; le processus lancé n'a pas de limite de temps.
      [sort: non]
    """
    commande = [sys.executable, "-B", os.path.join(base, "programmes", "JUGE_DES_STRATEGIES.py"), base, ident]
    if cours:
        commande.append(OPTION_COURS + cours)
    if essai:
        import CONTRATS_DES_FICHIERS as _CE
        commande.append(_CE.OPTION_D_ESSAI_SANS_REGARD)
    if partie is not None:   # la partie de réglage seule (A-1078) : rien de la bande ni des 30 % n'est lu ni affiché
        import CONTRATS_DES_FICHIERS as _CP
        commande.append("%s%s,%s" % (_CP.OPTION_DE_LA_PARTIE_DE_REGLAGE, partie[0], partie[1]))
    import CONTRATS_DES_FICHIERS as _CEt
    env = None   # sans la variable du calibrage : l'environnement transmis tel quel, le comportement d'avant
    if _CEt.VARIABLE_D_ETALONNAGE_DU_CALIBRAGE in os.environ:   # A-1472 : l'étalon réservé au seul calibrage
        env = dict(os.environ)
        env[_CEt.VARIABLE_D_ETALONNAGE] = env.pop(_CEt.VARIABLE_D_ETALONNAGE_DU_CALIBRAGE)
    p = subprocess.run(commande, capture_output=True, text=True, env=env)
    sortie = p.stdout + p.stderr
    if essai:   # la marque de chaque ligne du juge (A-863) ôtée pour lire sa ligne de résultat comme d'habitude
        sortie = "".join(l[len(_CE.STATUT_D_ESSAI + " · "):] if l.startswith(_CE.STATUT_D_ESSAI + " · ") else l
                         for l in sortie.splitlines(True))
    sans_stop = p.returncode == 1 and seul_empechement_sans_stop(sortie, ident)
    if sans_stop:
        print("  LE JUGE REND 1 POUR LA FICHE, PAS POUR L'INSTRUMENT : test en supposant le pire impossible sans stop (A-1388) ; "
              "les chiffres se calculent, mais aucune version sans stop ne sera validée tant que ce test manque (A-1394)")
    ok = ((p.returncode == 0 or sans_stop) and "OK, l'instrument est calibre" in sortie
          and "calibrage sur le TEMOIN du golden" in sortie)
    ligne = next((l.strip() for l in sortie.splitlines()
                  if "operations ." in l and "de reussite" in l and "EUR" in l), None)
    return ok, ligne


def bareme_du_temoin(f_comb, sid, essai):
    """Dit sous quel barème des frais le témoin de résultats a été fait, ou None sans témoin.

    ① RÔLE — Lire l'étiquette de barème du témoin (A-550, superviseur R-759, C15, 29-10-2026).
    ② CONTEXTE D'APPEL — `main`, une fois, avant de jouer les versions.
    ③ ENTRÉE — `f_comb` : la combinatoire · `sid`, `essai` : la stratégie et l'essai.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le nom du barème (une ligne de `donnees/BAREME_FRAIS.csv`), ou None s'il
      n'y a pas de témoin.
      [rend: 1]
    ⑥ TRAITEMENT — ① chercher le témoin à côté de la combinatoire · ② lire sa colonne `bareme` ·
      ③ exiger UNE seule valeur, non vide, sur toutes les lignes.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un montant ne se vérifie qu'avec le barème qui l'a produit (ÉTUDE 18, A1bis). Le
      témoin de C5E10-OBS-V1 E01 a été fait au courtage seul, avant la taxe : sans son étiquette, la
      moulinette, passée au barème réel, ne le retrouvait plus (mesuré le 29-10-2026 : version 0914,
      gain 71 855,72 € au lieu de 97 155,72 €) et s'arrêtait. Le superviseur a refusé de REMPLACER le
      témoin (une référence de calibrage ne se réécrit pas) : il est GARDÉ et ÉTIQUETÉ.
    ⑨ CE QUI CLOCHE — Un témoin sans colonne `bareme` arrête la moulinette (ValueError) : c'est voulu,
      un témoin sans barème ne prouve rien.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si l'étiquette manque ou varie.
      [sort: non]
    """
    f_tem = os.path.join(os.path.dirname(f_comb), "TEMOIN_RESULTATS_%s_%s.csv" % (sid, essai))
    if not os.path.exists(f_tem):
        return None
    vals = {(r.get("bareme") or "").strip() for r in csv.DictReader(open(f_tem, encoding="utf-8-sig"))}
    if len(vals) != 1 or "" in vals:
        raise ValueError("le témoin %s ne dit pas sous quel barème des frais il a été fait (colonne "
                         "« bareme », une seule valeur) : %r" % (os.path.basename(f_tem), sorted(vals)))
    return vals.pop()


def comparer_au_temoin(f_comb, sid, essai, f_resultats, ids=None, chiffres=True, periode=None):
    """Compare les résultats d'un lancement au témoin de résultats, s'il existe.

    ① RÔLE — Protéger les réglages que le calibrage du juge ne touche pas : il ne
      rejoue que les réglages de la fiche.
    ② CONTEXTE D'APPEL — `main`, une fois, après avoir joué toutes les versions.
    ③ ENTRÉE — `f_comb` : la combinatoire · `sid`, `essai` : la stratégie et
      l'essai · `f_resultats` : le fichier provisoire qui vient d'être écrit, ou
      (depuis le 29-10-2026, C15) un dictionnaire id_version -> ligne, quand les
      versions ont été rejouées sous le barème du témoin · `ids` : sous --tranche, les
      versions jouées (le témoin est filtré sur elles), None sinon · `chiffres` : faux
      pour ne comparer que les identifiants (`assembler`, sous un autre barème que le
      témoin, A-919) · `periode` : (début, fin) jouée, pour les lignes qui ne la portent pas (le dictionnaire du barème
      du témoin), None sinon (27-11-2026).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des écarts, vide si tout concorde ou s'il
      n'y a pas de témoin.
      [rend: 1]
    ⑥ TRAITEMENT — ① chercher `TEMOIN_RESULTATS_<STRATÉGIE>_<ESSAI>.csv` à côté
      de la combinatoire · ② absent : l'annoncer et rendre une liste vide ·
      ②bis présent mais fait sur une autre période (`periode_debut`, `periode_fin`) que celle jouée : un seul écart
      « TÉMOIN NON COMPARABLE », et aucun chiffre comparé (27-11-2026, A-1078 : le témoin de C5E10-OBS-V1 porte la
      période entière, la moulinette ne joue plus que les 70 % moins la bande) ·
      ③ présent : comparer, version par version, opérations, réussite exacte et
      gain net, et signaler toute version manquante ou en trop.
    ⑦ UNITÉ — Euros ; pourcents.
    ⑧ POURQUOI — Relecture du 08-10-2026, défaut N1 : l'ordre des tests de sortie
      inversé dans le module de positions laissait le juge calibré, la fiche
      inchangée, et faisait passer la version tp 2 % / sl 1,5 % de 25 495,70 € à
      28 990,45 € sans alerte.
    ⑨ CE QUI CLOCHE — Un témoin absent ne protège rien : c'est annoncé à l'écran,
      pas refusé. Un témoin se fige sur décision de Jean-Luc ; une révision des
      cours passés par ABC fera aussi rougir la comparaison, ce qui est voulu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    ⑫ DÉFINITIONS
      le témoin de résultats : une copie figée des résultats d'un lancement jugé
        bon, rangée à côté de la combinatoire, qui sert de référence aux suivants.
    """
    f_tem = os.path.join(os.path.dirname(f_comb), "TEMOIN_RESULTATS_%s_%s.csv" % (sid, essai))
    if not os.path.exists(f_tem):
        print("AUCUN TÉMOIN DE RÉSULTATS (%s) : seuls les réglages de la fiche sont"
              " protégés par le calibrage." % os.path.basename(f_tem))
        return []
    champs = ("operations", "reussite_pourcents_exacte", "gain_net_euros")
    tem = {r["id_version"]: r for r in csv.DictReader(open(f_tem, encoding="utf-8-sig"))
           if ids is None or r["id_version"] in ids}   # sous --tranche, les seules versions jouées (A-919)
    # `f_resultats` : un fichier de résultats, OU un dictionnaire id_version -> ligne, quand la comparaison se fait
    # sous le barème du témoin et non sous celui des résultats écrits (C15, 29-10-2026).
    res = f_resultats if isinstance(f_resultats, dict) else \
        {r["id_version"]: r for r in csv.DictReader(open(f_resultats, encoding="utf-8"))}
    ecarts = ["%s absente du témoin" % k for k in sorted(set(res) - set(tem))]
    ecarts += ["%s absente des résultats" % k for k in sorted(set(tem) - set(res))]
    # LA PÉRIODE D'ABORD (27-11-2026, lot L1-CORR ; A-1078) : un témoin fait sur une autre période que celle jouée n'est
    # pas comparable — celui de C5E10-OBS-V1 (08-10-2026) porte la période ENTIÈRE de la fiche, la moulinette ne joue plus
    # que les 70 % moins la bande. Comparer ses chiffres aux nouveaux ferait croire à des milliers d'écarts de calcul :
    # l'écart dit la vraie raison, et rien n'est écrit (le témoin est à refaire sur la partie de réglage).
    non_comparables = []
    for k in sorted(set(res) & set(tem)):
        p_res = (res[k].get("periode_debut"), res[k].get("periode_fin")) if res[k].get("periode_fin") else periode
        p_tem = (tem[k].get("periode_debut"), tem[k].get("periode_fin"))
        if p_tem[1] and p_res and tuple(p_res) != p_tem:
            non_comparables.append((k, p_tem, tuple(p_res)))
    if non_comparables:
        k, p_tem, p_res = non_comparables[0]
        ecarts.append("TÉMOIN NON COMPARABLE : %d version(s) du témoin jouées sur une autre période (ex. %s : témoin %s -> "
                      "%s, jouée %s -> %s) — la moulinette ne joue que les 70 %% moins la bande (A-1078) : témoin à "
                      "refaire sur la partie de réglage" % (len(non_comparables), k, p_tem[0], p_tem[1], p_res[0],
                                                            p_res[1]))
        chiffres = False
    for k in sorted(set(res) & set(tem)) if chiffres else ():    # chiffres=False : les identifiants seuls (A-919)
        for c in champs:
            if res[k].get(c) != tem[k].get(c):
                ecarts.append("%s %s : %s au lieu de %s" % (k, c, res[k].get(c), tem[k].get(c)))
    print("TÉMOIN DE RÉSULTATS : %d versions comparées, %d écarts" % (len(tem), len(ecarts)))
    return ecarts


def series_des_versions(jouees, ops_par_version, cours_du_jeu, cles, debut, derniere, frontiere, mod_jug, mod_courbe):
    """Rend les lignes du fichier des séries quotidiennes de chaque version jouée, sur la partie de réglage seule.

    ① RÔLE — Écrire, UNE fois et dans la moulinette, la série que le compte des essais par ressemblance lit (k, A-1082 ;
      lot SERIESK du 28-11-2026) : avant ce lot, aucun programme du circuit ne l'écrivait, k restait INCONNU et
      COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE refaisait la série lui-même dans son calibrage (une seconde fabrication, R-708).
    ② CONTEXTE D'APPEL — `main`, après le jeu de toutes les versions et la comparaison au témoin, hors essai déclaré.
    ③ ENTRÉE — `jouees` : les lignes de la combinatoire jouées (ordre du fichier) · `ops_par_version` : {id : (opérations
      jouées, résumé du juge)} · `cours_du_jeu` : les cours COUPÉS à la dernière séance de la partie de réglage (clé de
      valeur → séances) · `cles` : les clés des valeurs des univers de la combinatoire · `debut` : le début de la période
      jouée · `derniere` : la dernière séance lue · `frontiere` : la frontière 70/30 · `mod_jug` : MODULE_JUGEMENT
      chargé · `mod_courbe` : MODULE_COURBE_DU_COMPTE chargé.
    ④ CONDITIONS D'ENTRÉE — Dates AAAA-MM-JJ ; chaque opération terminée entre et sort sur une séance des cours du jeu.
    ⑤ SORTIE — DEUX valeurs : la liste des lignes [id_version, date, gain en euros (flottant)] dans l'ordre des
      versions puis des dates, et un résumé {versions_avec_serie, versions_sans_operation, seances, premiere, derniere,
      ecart_max_au_gain_net}.
      [rend: 2]
    ⑥ TRAITEMENT — ① TOUTES les opérations, non terminées comprises au dernier cours (A-1154 ; avant, A-1108 : les
      seules terminées), par `mod_jug.mettre_a_part_les_non_terminees` · ② calendrier = les séances des
      cours du jeu des valeurs de la combinatoire, du début de la période à la DERNIÈRE SORTIE des versions jouées (expert
      du 14-11-2026, ligne 63) · ③ refus si ce calendrier atteint la frontière ou dépasse la dernière séance lue · ④ pour
      chaque version qui a des opérations terminées : `mod_courbe.courbe_du_compte(ops, calendrier, clôtures)`, champ
      `gains_eur` ; refus si sa somme s'écarte de plus d'un demi-centime du gain net du juge (`resumer`, arrondi au
      centime) · ⑤ une ligne par séance où la version tient une position ; refus d'un gain non nul hors position ·
      ⑥ chaque séance du calendrier sans aucune ligne : une ligne à 0 de la première version qui a une série.
    ⑦ UNITÉ — Euros par séance ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — LA FABRICATION EST CELLE DE LA COURBE DU COMPTE (lot W2b, A-1071), pas une nouvelle : son `gains_eur`
      est le gain du compte valorisé chaque soir à la clôture, frais le jour de la vente, 100 000 € par opération —
      exactement la série de l'expert du 14-11-2026 (« gain quotidien en euros, valorisé chaque soir à la clôture »,
      EXPERT_ESSAIS_SEMBLABLES l.55-56) ; R-708. Les cours du jeu sont déjà coupés avant la bande : la série ne peut
      contenir que les 70 % ; le refus ③ le vérifie au lieu de le supposer.
    ⑨ CE QUI CLOCHE — ① Sous --tranche, le calendrier d'une tranche s'arrête à SA dernière sortie : l'assemblage
      réunit les calendriers (préfixes d'une même liste de séances) et le vérifie. ② Depuis A-1154 (02-12-2026) les positions non
      terminées sont DANS la série, au dernier cours, comme dans la courbe. ③ La mise est
      MODULE_POSITIONS.CAPITAL, lue par la courbe ; un autre montant par trade changerait les euros, pas les corrélations.
    ⑩ EFFET — Aucun (rend des lignes ; `main` les écrit).
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur un refus.
      [sort: non]
    """
    # A-1154 (02-12-2026, remplace A-1108) : les positions NON TERMINÉES entrent dans la série, au dernier cours, par la
    # règle unique (`mettre_a_part_les_non_terminees` rend toutes les opérations)
    terminees = {v["id_version"]: mod_jug.mettre_a_part_les_non_terminees(ops_par_version[v["id_version"]][0])[0]
                 for v in jouees}
    sorties = [o["date_sortie"] for ops in terminees.values() for o in ops]
    resume = {"versions_avec_serie": 0, "versions_sans_operation": 0, "seances": 0, "premiere": None, "derniere": None,
              "ecart_max_au_gain_net": 0.0}
    if not sorties:
        resume["versions_sans_operation"] = len(jouees)
        return [], resume
    fin = max(sorties)
    seances = sorted({b["date"] for c in cles for b in cours_du_jeu.get(c, []) if debut <= b["date"] <= fin})
    if not seances or seances[-1] >= frontiere or seances[-1] > derniere:
        raise ValueError("séries : le calendrier va jusqu'au %s, la frontière 70/30 est le %s et la dernière séance lue "
                         "le %s — aucune séance des 30 %% ne s'écrit (R-505 v2, étape 3)"
                         % (seances[-1] if seances else None, frontiere, derniere))
    clotures = mod_courbe.clotures_des_cours(cours_du_jeu)
    lignes, couvertes, premiere_avec_serie = [], set(), None
    for v in jouees:
        vid = v["id_version"]
        if not terminees[vid]:
            resume["versions_sans_operation"] += 1
            continue
        c = mod_courbe.courbe_du_compte(terminees[vid], seances, clotures)
        net = ops_par_version[vid][1].get("net", 0.0)
        ecart = abs(sum(c["gains_eur"]) - net)
        resume["ecart_max_au_gain_net"] = max(resume["ecart_max_au_gain_net"], ecart)
        if ecart > 0.005 + 1e-6:
            raise ValueError("séries : la série de %s somme %.6f €, le juge rend %.2f € de gain net" % (
                vid, sum(c["gains_eur"]), net))
        for d, g, k in zip(c["dates"], c["gains_eur"], c["positions_ouvertes"]):
            if k:
                lignes.append([vid, d, g])
                couvertes.add(d)
            elif g != 0.0:
                raise ValueError("séries : %s gagne %r € le %s sans position ouverte" % (vid, g, d))
        premiere_avec_serie = premiere_avec_serie or vid
        resume["versions_avec_serie"] += 1
    for d in seances:
        if d not in couvertes:
            lignes.append([premiere_avec_serie, d, 0.0])
    ordre = {v["id_version"]: i for i, v in enumerate(jouees)}
    lignes.sort(key=lambda l: (ordre[l[0]], l[1]))
    resume.update({"seances": len(seances), "premiere": seances[0], "derniere": seances[-1]})
    return lignes, resume


def ecrire_les_series(chemin, lignes, contrat):
    """Écrit le fichier des séries quotidiennes au format du contrat, par un fichier provisoire.

    ① RÔLE — L'écriture du fichier SERIE_D_UNE_VERSION_ENVOYEE (lot SERIESK), à un seul endroit.
    ② CONTEXTE D'APPEL — `main` et `assembler`.
    ③ ENTRÉE — `chemin` : le fichier final · `lignes` : [id_version, date, gain] · `contrat` : CONTRATS_DES_FICHIERS.
    ④ CONDITIONS D'ENTRÉE — `chemin` et `chemin + ".en_cours"` n'existent pas.
    ⑤ SORTIE — UNE valeur : le chemin du fichier PROVISOIRE écrit (l'appelant le renomme quand tout a tenu).
      [rend: 1]
    ⑥ TRAITEMENT — en-tête du contrat ; chaque gain par repr() (le flottant exact).
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — repr() relit le même flottant : la somme relue égale la somme écrite, au bit près.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit `chemin + ".en_cours"`.
    ⑪ TERMINAISON — Rend la main ; lève FileExistsError si le provisoire existe.
      [sort: non]
    """
    provisoire = chemin + ".en_cours"
    with open(provisoire, "x", encoding="utf-8", newline="") as s:
        w = csv.writer(s, lineterminator="\n")
        w.writerow(list(contrat.SERIE_D_UNE_VERSION_ENVOYEE))
        for vid, d, g in lignes:
            w.writerow([vid, d, repr(float(g))])
    return provisoire


def main():
    """Contrôle, calibre, puis joue toutes les versions.

    ① RÔLE — Point d'entrée du programme.
    ② CONTEXTE D'APPEL — Le lancement, et lui seul.
    ③ ENTRÉE — La ligne de commande (voir l'en-tête).
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête, ④.
    ⑤ SORTIE — UNE valeur : 0 ou 1, passée à la sortie du processus ; 2 quand un essai déclaré est refusé (A-863)
      ou quand le contrat de stratégie n'a pas pu être contrôlé (R-734, depuis le 19-11-2026 ; AVANT le calibrage
      depuis le 20-11-2026, pour que le juge qui tombe faute de référentiel ne masque plus ce 2 par un 1) ;
      CONTRATS.CODE_RESULTAT_AUCUNE_OPERATION (4) depuis le 02-12-2026 (E1-D5) : la fiche ne produit aucune opération
      dans la partie de réglage — un résultat nommé, rien n'est joué ni écrit hors la mise à part. Sous
      OPTION_DIRE_LA_PARTIE (31-12-2026) : 0 dès que les bornes sont écrites, sans rien jouer.
      [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête, ⑥.
    ⑦ UNITÉ — Voir l'en-tête, ⑦.
    ⑧ POURQUOI — Voir l'en-tête, ⑧.
    ⑨ CE QUI CLOCHE — Voir l'en-tête, ⑨.
    ⑩ EFFET — Crée le fichier de résultats ; depuis le 02-12-2026 (A-1148), ajoute à rapports/FICHES_MISES_A_PART.csv
      sous la racine une ligne par refus du contrat (fiche ou version) et pour le résultat « aucune opération ».
    ⑪ TERMINAISON — Rend la main ; une exception imprévue efface le fichier
      provisoire puis remonte.
      [sort: non]
    """
    # L'ESSAI DÉCLARÉ (A-863, décision de Jean-Luc du 16-11-2026 à 20h46) : l'option est ôtée de la ligne AVANT sa
    # lecture habituelle, et la sortie marquée AVANT toute écriture, par la fonction du juge de ce dossier (R-708).
    # SANS L'OPTION, RIEN NE CHANGE : aucun import de plus (ce programme se lance aussi seul, copié hors du dépôt, par
    # les épreuves du tri) ; le texte de l'option est confronté au contrat dès qu'elle est lue.
    if sys.argv[1:2] == ["--assembler"]:
        return assembler(sys.argv[2:])
    try:
        k_tranche, n_tranches = lire_la_tranche(sys.argv[1:])
    except ValueError as e:
        return arreter("%s. Rien n'est joué." % e)
    sys.argv = [a for a in sys.argv if not a.startswith(OPTION_TRANCHE)]
    # LOT M (E2-1, E2-5) : le découpage figé nommé ; l'option est ôtée avant la lecture habituelle de la ligne. Le
    # défaut vit au contrat, lu APRÈS l'import du contrat du dépôt (plus bas) quand l'option est absente.
    case_types, refus_types = lire_l_option_des_types_figes(sys.argv[1:], None)
    if refus_types:
        return arreter(refus_types + ". Rien n'est joué.")
    sys.argv = [a for a in sys.argv if not a.startswith(OPTION_TYPES_FIGES)]
    # LOT R3A (A-1197) : lancé par l'enchaîneur, le figé est celui de la déclaration de la mère ; avec --types-figes=,
    # deux sources pour un même figé : arrêt
    types_de_la_declaration = sys.argv[1:].count(OPTION_TYPES_DE_LA_DECLARATION)
    if types_de_la_declaration > 1 or (types_de_la_declaration and case_types is not None):
        return arreter("%s écrite %d fois, ou avec %s : un seul figé, d'une seule source. Rien n'est joué."
                       % (OPTION_TYPES_DE_LA_DECLARATION, types_de_la_declaration, OPTION_TYPES_FIGES))
    sys.argv = [a for a in sys.argv if a != OPTION_TYPES_DE_LA_DECLARATION]
    dire_la_partie = OPTION_DIRE_LA_PARTIE in sys.argv[1:]
    if dire_la_partie and (n_tranches is not None or OPTION_ESSAI in sys.argv[1:]):
        return arreter("%s ne joue rien : ni --tranche= ni %s avec elle" % (OPTION_DIRE_LA_PARTIE, OPTION_ESSAI))
    sys.argv = [a for a in sys.argv if a != OPTION_DIRE_LA_PARTIE]
    essai_declare = OPTION_ESSAI in sys.argv[1:]
    if essai_declare and n_tranches is not None:
        return arreter("--tranche= et %s ensemble : un essai sans regard ne joue qu'une version" % OPTION_ESSAI)
    jeton = None
    if essai_declare:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import CONTRATS_DES_FICHIERS as _CE
        import JUGE_DES_STRATEGIES as _JE
        _JE.marquer_la_sortie()
        if _CE.OPTION_D_ESSAI_SANS_REGARD != OPTION_ESSAI or sys.argv[1:].count(OPTION_ESSAI) > 1:
            print("ARRÊT (essai refusé) : option %s écrite deux fois, ou différente du contrat (%s). Rien n'est joué."
                  % (OPTION_ESSAI, _CE.OPTION_D_ESSAI_SANS_REGARD))
            return 2
    positions, autre_cours, refus = lire_la_ligne_de_commande([a for a in sys.argv[1:] if a != OPTION_ESSAI])
    if refus:
        return arreter(refus + ". Rien n'est joué.")
    if len(positions) != 3:
        print(__doc__.split("①")[0])
        return 1
    base, f_comb, f_out = (os.path.abspath(a) for a in positions)
    if os.path.exists(f_out):
        return arreter("le fichier de résultats existe déjà : %s" % f_out)
    # LE FICHIER DE COURS, RELATIF À LA RACINE COMME POUR LE JUGE (`os.path.join(base, _autre)` dans son `main`) ;
    # son existence est exigée ici, avant le calibrage, pour que l'arrêt dise ce qui manque.
    if autre_cours is not None and not os.path.isfile(os.path.join(base, autre_cours)):
        return arreter("le fichier de cours de --cours= n'existe pas : %s" % os.path.join(base, autre_cours))

    versions = list(csv.DictReader(open(f_comb, encoding="utf-8-sig")))
    if not versions:
        return arreter("la combinatoire est vide")
    strats = {v["strategie"] for v in versions}
    essais = {v["essai"] for v in versions}
    if len(strats) != 1 or len(essais) != 1:
        return arreter("plusieurs stratégies ou essais dans la combinatoire : %s %s"
                       % (sorted(strats), sorted(essais)))
    ids = [v["id_version"] for v in versions]
    if len(set(ids)) != len(ids):
        return arreter("identifiants de version en double")
    annonces = {v["versions_dans_l_essai"] for v in versions}
    if annonces != {str(len(versions))}:
        return arreter("la combinatoire annonce %s versions et en porte %d"
                       % (sorted(annonces), len(versions)))
    vides = [v["id_version"] for v in versions if not codes(v["univers"])]
    if vides:
        # « , » passe la porte 0 et se joue avec zéro opération, sans alerte
        # (relecture du 08-10-2026, défaut N7).
        return arreter("univers vide pour %s" % vides[:5])
    doubles = [v["id_version"] for v in versions if len(set(codes(v["univers"]))) != len(codes(v["univers"]))]
    if doubles:
        # `jouer` joue un code autant de fois qu'il est écrit : « TTE,TTE » double
        # les opérations (relecture du 08-10-2026, défaut N4).
        return arreter("valeur écrite deux fois dans l'univers de %s" % doubles[:5])
    ident_v = [v for v in versions if (v.get("version_de_la_fiche") or "").strip()]
    if len(ident_v) != 1:
        return arreter("%d versions marquées identiques à la fiche" % len(ident_v))
    sid, essai = strats.pop(), essais.pop()
    if essai_declare:
        # L'IDENTITÉ DE L'ESSAI, AVANT LE CALIBRAGE (A-863) : la règle vit dans `jeton_d_essai` du juge, la seule ;
        # elle refuse en 2 un dépôt, plus d'une version, une fiche qui n'est identique à aucune fiche autorisée.
        if os.path.dirname(os.path.abspath(_JE.__file__)) != os.path.join(base, "programmes"):
            print("ARRÊT (essai refusé) : un essai se joue avec la moulinette de la copie jouée (%s), pas %s"
                  % (os.path.join(base, "programmes"), _JE.__file__))
            return 2
        _fe = _CE.fiches_du_registre(_JE.trouver(base, _CE.NOM_DU_REGISTRE_DES_STRATEGIES)).get(sid)
        if _fe is None:
            print("ARRÊT (essai refusé) : fiche %s absente du registre. Rien n'est joué." % sid)
            return 2
        jeton, motif = _JE.jeton_d_essai(base, _fe, len(versions))
        if jeton is None:
            print("ARRÊT (essai refusé) : %s. Rien n'est joué." % motif)
            return 2
        # LA VERSION JOUÉE A LES RÉGLAGES DE LA FICHE D'ESSAI, AVANT TOUT JEU (mineur M5 du relecteur neuf du
        # 16-11-2026) : le jeton couvre la FICHE ; une version marquée identique mais d'un autre réglage (tp 0,06 au lieu
        # de 0,04) jouerait, avec le jeton, des réglages non autorisés dans la fenêtre du regard unique. Même mesure
        # que la colonne des résultats (`empreinte_de_la_version`, R-708). Refus en 2, comme les autres refus d'essai.
        _lire = _JE.lire_module_du_jour(base)
        _emp_v = empreinte_de_la_version(_JE, _fe, versions[0], _lire)
        _emp_f = _JE.empreinte_des_reglages(_fe, _lire)[0]
        if _emp_v != _emp_f:
            print("ARRÊT (essai refusé) : la version %s n'a pas les réglages de la fiche %s (empreinte %s, fiche %s)."
                  " Rien n'est joué." % (versions[0]["id_version"], sid, _emp_v, _emp_f))
            return 2
        print("ESSAI DÉCLARÉ (A-863) : %s, une version ; rien n'est inscrit ni compté, le fichier écrit porte la colonne"
              " %s et le tri le refuse" % (sid, _CE.COLONNE_DU_STATUT_D_ESSAI))

    # LE CONTRAT DE STRATÉGIE, AVANT LE CALIBRAGE ET AVANT TOUT JEU (20-11-2026, M4 et M5 du RELU e77edfacf) : la fiche
    # relue au registre ET CHAQUE VERSION fusionnée passent le contrat ; un contrôle qui n'a pas pu tourner rend 2
    # (R-734). Avant le 20-11-2026, le contrat venait APRÈS le calibrage : sans référentiel, le juge tombait d'abord et
    # ce programme rendait 1 (« le juge ne se calibre pas »), le 2 annoncé n'était jamais atteint ; et une version
    # « TTE,ZZZ » n'était arrêtée que par la marge de cours, sans nommer la case.
    sys.path.insert(0, os.path.join(base, "programmes"))
    import JUGE_DES_STRATEGIES as J
    if os.path.dirname(os.path.abspath(J.__file__)) != os.path.join(base, "programmes"):
        return arreter("le juge importé n'est pas celui du dépôt : %s" % J.__file__)
    # LA FICHE EST LA DERNIÈRE LIGNE DE SON IDENTIFIANT (décision de Jean-Luc n°83 du 01-11-2026 à 12h33 : « La
    # dernière ligne ajoutée fait foi. Les précédentes restent comme historique. ») : le nom du registre et sa lecture
    # vivent au contrat (programmes/CONTRATS_DES_FICHIERS.py, chargé depuis le même dossier que le juge). Avant le
    # 05-11-2026, une fiche écrite deux fois arrêtait ce programme (« trouvée 2 fois au registre »).
    import CONTRATS_DES_FICHIERS as contrat
    fiche = contrat.fiches_du_registre(J.trouver(base, contrat.NOM_DU_REGISTRE_DES_STRATEGIES)).get(sid)
    if fiche is None:
        return arreter("fiche %s absente du registre" % sid)
    # LE MODULE DE POSITIONS, celui que `jouer` emploie ; absent, le contrat le dit (ContratImpossible, code 2).
    f_pos = J.trouver(base, "MODULE_POSITIONS.py")
    mod_pos = J.charger_module(f_pos, "pos") if f_pos else None
    # LA FICHE RELUE ICI PASSE LE CONTRAT DE STRATÉGIE, PAS SEULEMENT `porte_0` (relecteur neuf du contrat du 19-11-2026,
    # M3) : un registre réécrit entre ⓪ et ② faisait jouer ① ② ③ une fiche hors contrat (mesuré : univers « TTE,ZZZ »,
    # `porte_0` (True, [])). Le contrôle vit au contrat, il est APPELÉ ici (R-708). PUIS CHAQUE VERSION (M5) : la
    # combinatoire fait varier univers, tp, sl et horizon, et un fichier réécrit entre ⓪ et ② vaut pour elle aussi.
    try:
        refus_du_contrat = contrat.manques_du_contrat(fiche, base, J=J, mod_pos=mod_pos)
        if refus_du_contrat:
            # MISE À PART, NOMMÉE (A-1148, 02-12-2026) : une ligne par motif, puis l'arrêt de CETTE fiche seule.
            contrat.mettre_a_part_les_refus(base, sid, refus_du_contrat, "JOUER_LES_VERSIONS ②")
            return arreter("la fiche %s ne suit pas le contrat de stratégie (A-923) : %s"
                           % (sid, " ; ".join(refus_du_contrat)))
        refus_des_v = refus_des_versions(contrat, J, mod_pos, base, fiche, versions)
    except contrat.ContratImpossible as e:
        print("ARRÊT : le contrat de stratégie n'a pas pu être contrôlé (R-734) : %s. Rien n'est joué." % e)
        return 2
    if refus_des_v:
        # CHAQUE VERSION REFUSÉE EST MISE À PART, NOMMÉE (A-1148) ; le jeu des autres versions reste arrêté comme avant :
        # l'assemblage exige un résultat par version de la combinatoire (consigné au BACKLOG par le lot SORTIR).
        for _r in refus_des_v:
            _idv, _motif = _r.split(" — ", 1)
            contrat.mettre_a_part(base, _idv, contrat.critere_d_un_refus(_motif), _motif, "JOUER_LES_VERSIONS ②")
        return arreter("%d version(s) ne suivent pas le contrat de stratégie (A-923) : %s%s. Rien n'est joué."
                       % (len(refus_des_v), " ‖ ".join(refus_des_v[:5]), " ‖ …" if len(refus_des_v) > 5 else ""))
    print("CONTRAT DE STRATÉGIE : la fiche et les %d versions le suivent" % len(versions))
    # E1-VERSIONS-DECLAREES (lot M2, 03-12-2026 ; A-1199, A-541) : une version qui ne figure pas dans la combinatoire
    # DÉCLARÉE et datée avant ce jeu (la grille de la déclaration datée de la stratégie) n'est pas jouée ; rien n'est
    # joué. Sans déclaration, le jeu est dit SANS DÉCLARATION (⑨ ① de `versions_non_declarees`).
    import datetime as _dt_e1
    from zoneinfo import ZoneInfo as _zi_e1
    import DECLINER_LES_STRATEGIES as _DECL
    _instant = _dt_e1.datetime.now(_zi_e1("Europe/Paris")).isoformat(timespec="seconds")
    try:
        _hors, _lu_decl = versions_non_declarees(base, sid, versions, contrat, _DECL, _instant)
    except ValueError as e:
        print("ARRÊT : la déclaration datée n'a pas pu être lue (R-734) : %s. Rien n'est joué." % e)
        return 2
    if _hors is None:
        print("DÉCLARATION (E1) : AUCUNE — %s ; ce jeu ne peut mener à aucun verdict (la porte du juge refuse une fiche"
              " sans déclaration datée)" % _lu_decl)
    elif _hors:
        return arreter("%d version(s) hors de la combinatoire déclarée (E1, A-1199, %s) : %s%s. Rien n'est joué."
                       % (len(_hors), _lu_decl, " ‖ ".join(_hors[:5]), " ‖ …" if len(_hors) > 5 else ""))
    else:
        print("DÉCLARATION (E1) : les %d versions figurent dans la combinatoire déclarée (%s)" % (len(versions), _lu_decl))
    # LOT R3A (A-1197, E2-5 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : lancé par l'enchaîneur, le figé est celui que nomme la
    # déclaration de la mère, lue au même instant qu'E1 ; le texte de l'option est confronté au contrat (R-708)
    if types_de_la_declaration:
        if getattr(contrat, "OPTION_TYPES_DE_LA_DECLARATION", None) != OPTION_TYPES_DE_LA_DECLARATION:
            print("ARRÊT : option %s différente du contrat (%r). Rien n'est joué."
                  % (OPTION_TYPES_DE_LA_DECLARATION, getattr(contrat, "OPTION_TYPES_DE_LA_DECLARATION", None)))
            return 2
        try:
            case_types, _refus_decl = case_des_types_de_la_declaration(base, sid, contrat, _instant)
        except ValueError as e:
            print("ARRÊT : la déclaration datée n'a pas pu être lue (R-734) : %s. Rien n'est joué." % e)
            return 2
        # RÉUNION 3 (03-12-2026, question 1 du lot R3A ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160) : sans AUCUNE
        # déclaration (E1 l'a dit au même instant), le jeu n'est pas un jugement : figé du contrat, aucun verdict.
        case_types, _dire_fige, _arret_fige = fige_du_jeu(case_types, _refus_decl, _hors is None)
        if _arret_fige:
            return arreter("TYPES DE MARCHÉ (E2-1, A-1197) : %s. Rien n'est joué." % _dire_fige)
        print("TYPES DE MARCHÉ : %s" % (_dire_fige % sid))

    mnemo = J.table_mnemoniques(J.trouver(base, "REFERENTIEL_VALEURS"))
    # LES COURS PASSENT PAR LE LECTEUR UNIQUE, COMME DANS `main` DU JUGE (A-577, étape 1, 27-10-2026) : ce
    # programme se compare au juge, il lit donc comme lui — sinon le juge affiche 89 opérations et ce
    # programme 100 sur la même fiche (C5E10-OBS-V1, mesuré le 27-10-2026). Deux lectures divergent (R-708).
    # `--cours=` : le fichier nommé, relatif à la racine, comme le juge (plan V7, bloc 5l ⑤) ; sinon le maître.
    # LUS AVANT LE CALIBRAGE depuis le 27-11-2026 (A-1076, lot L1) : le contrôle de couverture refuse AVANT que le juge
    # ne joue la fiche sur des cours qui ne couvrent pas sa période.
    f_cours_rel = (os.path.relpath(os.path.join(base, autre_cours), base) if autre_cours is not None
                   else os.path.relpath(J.fichiers_de_cours(base)[0], base))
    try:   # le juge refuse lui-même une lecture qui a écarté des lignes (`lire_par_le_lecteur`, 27-10-2026)
        cours, lecture = J.lire_par_le_lecteur(base, f_cours_rel, mnemo)
    except ValueError as e:
        if not str(e).startswith("le lecteur unique"):
            raise
        return arreter(str(e))
    # LE CONTRÔLE DE COUVERTURE (A-1076 ② ; R-505 v2, étape 3, « CONTRÔLE AJOUTÉ ») : la période déclarée par la fiche
    # contre la période réellement lue ; affiché à CHAQUE lancement, refus au-delà d'un mois d'écart.
    seances_lues = {b["date"] for s_ in cours.values() for b in s_}
    ok_c, _manq_c, bornes_c = J.porte_0(dict(fiche))
    if ok_c:   # sinon la porte 0 refuse plus bas, avant tout jeu, en nommant ce qui manque
        prem_c, dern_c, dedans_c, refus_c = couverture_des_cours(seances_lues, bornes_c)
        print("COURS LUS : %s · %s -> %s · %d séance(s) lues, dont %d dans la période de la fiche %s -> %s"
              % (f_cours_rel, prem_c, dern_c, len(seances_lues), dedans_c, bornes_c[0], bornes_c[1]))
        if refus_c:
            return arreter("COUVERTURE DES COURS INSUFFISANTE : %s ; le fichier %s ne couvre pas la période déclarée "
                           "par la fiche %s. Rien n'est joué." % (refus_c, f_cours_rel, sid))
        # LE NOMBRE DE SÉANCES CONFRONTÉ AU TÉMOIN FIGÉ (lot M2, 03-12-2026 ; E3-CONTROLE-20-ANS, A-1211) : la période
        # est contrôlée ci-dessus par ses deux bouts ; ici, entre ces bouts, les séances lues doivent être EXACTEMENT
        # celles du témoin figé des 20 ans (nommé par PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS, R-708).
        import PREPARER_LA_MOULINETTE_D_ESSAI as _PMT
        if not os.path.isfile(os.path.join(base, _PMT.COURS_DES_VINGT_ANS)):
            print("NOMBRE DE SÉANCES : NON CONFRONTÉ — le témoin figé %s est absent de la racine" % _PMT.COURS_DES_VINGT_ANS)
        else:
            try:
                _sem_t = seances_du_temoin_fige(base, _PMT.COURS_DES_VINGT_ANS, contrat.FICHIERS_DE_COURS_FIGES)
            except ValueError as e:
                return arreter("TÉMOIN FIGÉ DES 20 ANS ILLISIBLE : %s. Rien n'est joué." % e)
            _refus_n, _n_lues, _n_t = seances_qui_different_du_temoin(seances_lues, _sem_t)
            print("NOMBRE DE SÉANCES : %d lues, %d au témoin figé sur la même période%s"
                  % (_n_lues, _n_t, "" if _refus_n is None else " — ÉCART"))
            if _refus_n:
                return arreter("NOMBRE DE SÉANCES DIFFÉRENT DU TÉMOIN FIGÉ (E3-CONTROLE-20-ANS) : %s ; fichier %s. "
                               "Rien n'est joué." % (_refus_n, f_cours_rel))
        # EN CHAÎNE « 20 ANS », LA FICHE DOIT DÉCLARER LES 20 ANS (V1-1, 27-11-2026) : le nom du fichier des 20 ans vit
        # dans PREPARER_LA_MOULINETTE_D_ESSAI (`COURS_DES_VINGT_ANS`, lu aussi par l'enchaîneur), jamais recopié ici.
        import PREPARER_LA_MOULINETTE_D_ESSAI as _PM
        if os.path.normpath(f_cours_rel) == os.path.normpath(_PM.COURS_DES_VINGT_ANS):
            refus_v = fiche_couvre_le_fichier(seances_lues, bornes_c)
            if refus_v:
                return arreter("FICHE QUI NE COUVRE PAS LES 20 ANS : %s ; fiche %s. Rien n'est joué." % (refus_v, sid))

    # ═══ LA PARTIE DE RÉGLAGE, AVANT LE CALIBRAGE ET AVANT TOUT JEU (27-11-2026, lot L1-CORR du plan R505) ═══
    # R-505 v2, étape 3, validée par Jean-Luc le 27-11-2026 à 16h24 (« 1 », A-1078) : « la moulinette joue toutes les
    # versions déclarées sur les 70 % les plus anciens » ; n°42 (31-10-2026 à 19h46) : les années d'examen ne se
    # regardent qu'UNE fois ; A-1063 : une stratégie ne se prouve jamais sur les années qui ont servi à la régler.
    # RELU de Cowork sur lot-r505-L1 (défaut L1-2) : ce programme jouait chaque version sur TOUTE la période de la fiche
    # et écrivait son gain des 30 %. Désormais : ① la frontière 70/30 se calcule sur les cours LUS EN ENTIER
    # (`frontiere_de_la_fiche`, la seule fonction qui l'établit) · ② la dernière séance LUE est celle que garde la coupure
    # avant sa bande, pour l'horizon chiffré le plus long de la combinatoire (`fin_de_la_partie_de_reglage`, qui demande
    # à `coupure_70_30` ; la bande d'une version plus courte est plus étroite : lire jusqu'à la plus large ne lit jamais
    # la bande d'aucune) · ③ les cours sont COUPÉS à cette séance avant tout jeu, calibrage du juge compris · ④ la fin des
    # achats recule ensuite de l'horizon le plus long + 1 (A-1100), comme avant, mais depuis cette séance.
    import COMMUN
    _durees = [COMMUN.lire_horizon_ou_aucune(v["horizon"]) for v in versions]
    _aucunes = sum(1 for d in _durees if d is COMMUN.HORIZON_AUCUNE)
    _chiffrees = [d for d in _durees if d is not COMMUN.HORIZON_AUCUNE and d is not None]
    if not ok_c:
        return arreter("la porte 0 refuse : %s" % _manq_c)
    bornes = bornes_c
    # LA VERSION « SANS DÉLAI » EST JOUÉE DEPUIS LE 28-11-2026 (A-1106, application d'A-305 ② validé par Jean-Luc le
    # 28-08-2026 : purge et embargo de Lopez de Prado) : `coupure_70_30` retire des 70 % toute opération encore ouverte
    # avant la bande, puis 21 séances d'embargo avant la frontière. La bande LUE est celle de l'horizon chiffré le plus
    # long s'il y en a un (au moins 21 : plus large que celle d'une version sans délai), sinon celle du « sans délai ».
    h_max = delai_le_plus_long(_durees)     # A-1100, écrit à un seul endroit (R-708 : la porte l'appelle aussi)
    h_bande = max(_chiffrees) if _chiffrees else COMMUN.HORIZON_AUCUNE
    if _aucunes:
        print("DURÉE « AUCUNE » : %d version(s) jouée(s) sur les 70 %% ; leurs opérations encore ouvertes avant la bande "
              "sont PURGÉES des 70 %% (A-1106, Lopez de Prado), puis 21 séances d'embargo" % _aucunes)
    mod_jug = J.charger_module(J.trouver(base, "MODULE_JUGEMENT.py"), "jug")
    # `seances_lues` : le calendrier des cours lus EN ENTIER, établi une fois, juste après la lecture (couverture).
    frontiere = mod_jug.frontiere_de_la_fiche(fiche, seances_lues, bornes)
    if frontiere is None:
        return arreter("aucune séance des cours lus dans les bornes de la fiche : pas de frontière 70/30")
    seances_fiche = {d for d in seances_lues if bornes[0] <= d <= bornes[1]}
    derniere, largeur = mod_jug.fin_de_la_partie_de_reglage(seances_fiche, h_bande, frontiere)
    if derniere is None:
        return arreter("aucune séance des 70 %% ne reste avant la bande retirée (%d séances avant la frontière %s)"
                       % (largeur, frontiere))
    cours_du_jeu = cours_coupes_a(cours, derniere)     # la coupure écrite à un seul endroit (R-708 : la porte l'appelle)
    # LES TYPES DE MARCHÉ, LUS AVANT TOUT JEU (lot M, E2-1, E2-5, A-1222) : le figé nommé (option, sinon le contrat) et
    # le découpage du jour même, sur les seules séances de la partie de réglage. Illisible, changé ou absent : arrêt.
    if case_types is None:
        case_types = contrat.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE
    try:
        decoupages = lire_les_types_de_marche(base, mod_jug, case_types,
                                              [d for d in seances_fiche if d <= derniere])
    except (ValueError, OSError, KeyError) as e:
        return arreter("TYPES DE MARCHÉ ILLISIBLES (E2-1) : %s. Rien n'est joué." % e)
    print("TYPES DE MARCHÉ : %s · découpage du jour même · %d séances de la partie de réglage typées"
          % (case_types, len(decoupages["jour_meme"])))
    # E4-3 (réunion 2) : le seuil de la perte à coup sûr, lu dans la loi comme la porte le lit ; illisible : arrêt
    try:
        seuil_type = seuil_du_type_perdant(base, mod_jug)
    except (ValueError, OSError) as e:
        return arreter("SEUIL DU TYPE PERDANT ILLISIBLE (E4-3) : %s. Rien n'est joué." % e)
    print("PARTIE DE RÉGLAGE : frontière 70/30 %s · bande retirée de %d séances (horizon chiffré le plus long %d) · "
          "cours lus jusqu'au %s, rien après : ni la bande ni les 30 %% ne sont lus (R-505 v2, étape 3 ; A-1078)"
          % (frontiere, largeur, h_max, derniere))

    # LA FIN DES ACHATS SE CALCULE DANS LES 70 % (plan V7, bloc 5g ; A-1100) : la plus tardive qui laisse à chaque valeur
    # l'horizon CHIFFRÉ le plus long plus la séance d'achat AVANT la dernière séance lue. Une valeur sans aucune séance
    # dans les 70 % (entrée en bourse plus tard) ne joue pas et ne ramène pas la fin : elle est dite.
    # UN HORIZON ILLISIBLE (« 0 », « abc ») N'EST PAS ARRÊTÉ ICI : `controler_fusion` l'arrête version par version.
    # LES VALEURS DE L'UNIVERS PAR `valeurs_de_l_univers` (lot UNIVERS2, 02-12-2026) : la composition du jour par le
    # juge ; un univers écrit comme avant (mnémonique → clé).
    noms_cles = {}
    for v in versions:
        noms_cles.update(valeurs_de_l_univers(J, v["univers"], cours, mnemo, lecture))
    compo_du_jour = any(J.est_la_composition_du_jour(v["univers"]) for v in versions)
    dates, sans_seance = {}, []
    for m in sorted(noms_cles):
        cle = noms_cles[m]
        ds = [b["date"] for b in cours_du_jeu.get(cle, [])]
        if ds:
            dates[m] = ds
        elif cle in cours:
            sans_seance.append(m)
    if sans_seance:
        print("VALEURS SANS AUCUNE SÉANCE DANS LES 70 %% : %s (elles ne jouent pas ; elles ne ramènent pas la fin)"
              % ", ".join(sans_seance))
    if not dates:
        return arreter("aucune valeur de l'univers n'a de séance dans les 70 %")
    # LES VALEURS QUI FIXENT LA FIN (lot UNIVERS2, 02-12-2026, choix D-U5 délégué, A-1160) : univers écrit, toutes, comme
    # avant ; composition du jour, celles qu'on peut ACHETER à la dernière séance lue — dans l'indice ce jour-là
    # (`J.dans_l_indice`) ET avec un cours ce jour-là. Sinon une société sortie de l'indice en 2000 (Legrand, cours
    # jusqu'au 2000-05), ou dont les cours manquent (Valeo, dans l'indice jusqu'en 2019, cours au témoin jusqu'en 2016 :
    # mesuré le 02-12-2026, recul de 608 séances), ramènerait la fin de toutes les versions et ce programme s'arrêterait
    # toujours. Une position ouverte sur une société dont les cours s'arrêtent avant son horizon est mise à part « fin
    # des données » par le juge (colonnes « _a_part_fin_des_donnees »), jamais tue.
    dates_fin = {m: ds for m, ds in dates.items()
                 if not compo_du_jour or (ds[-1] == derniere
                                          and J.dans_l_indice(lecture["passages"].get(noms_cles[m], []), derniere))}
    if not dates_fin:
        return arreter("composition du jour : aucune valeur jouée n'est dans l'indice avec un cours le %s, dernière séance "
                       "lue" % derniere)
    if compo_du_jour:
        print("COMPOSITION DU JOUR : %d valeurs jouées (%d avec des séances dans les 70 %%) ; la fin des achats se calcule "
              "sur les %d dans l'indice avec un cours le %s (choix D-U5)" % (len(noms_cles), len(dates), len(dates_fin),
                                                                           derniere))
    fin, limite = fin_utilisable(dates_fin, bornes[0], derniere, h_max)
    if fin is None:
        return arreter("pas assez de cours après la période pour %s et l'horizon %d" % (limite, h_max))
    periode_jouee = (bornes[0], fin)
    recul_max = recul_maximum(h_max)   # CALCULÉ, plus lu dans un fichier (A-1100)
    recul = recul_en_seances(dates_fin, fin, derniere)
    print("RECUL DE LA FIN : %d séance(s) · au plus %d (calculé : délai chiffré le plus long %d + 1 ; %s)"
          % (recul, recul_max, h_max, DECISION_DU_RECUL))
    if recul > recul_max:
        # UNE SEULE VALEUR QUI S'ARRÊTE TÔT NE RAMÈNE PAS EN SILENCE LA FIN DE TOUTES LES VERSIONS (D6, 11-11-2026)
        return arreter("la fin calculée recule de %d séances (au plus %d) : ramenée au %s par %s et l'horizon %d ; "
                       "rien n'est joué" % (recul, recul_max, fin, limite, h_max))
    print("PÉRIODE ÉCRITE DANS LA FICHE : %s -> %s · FIN CALCULÉE : %s (fin des achats, dans les 70 %%, %s ; la fiche "
          "n'est pas modifiée)" % (bornes[0], bornes[1], fin, "ramenée par %s et l'horizon %d" % (limite, h_max)
                                   if limite is not None else "dernière séance lue"))
    # LA MARGE SE COMPTE VALEUR PAR VALEUR, ET SE RECOMPTE APRÈS LE CALCUL (relecture du 08-10-2026, défaut N3) : ce
    # recompte est le garde-fou du calcul ; il ne peut rougir que si `fin_utilisable` se trompe.
    marge = {m: sum(1 for d in ds if d > fin) for m, ds in dates_fin.items()}
    plus_court = min(marge, key=marge.get)
    print("PÉRIODE JOUÉE : %s -> %s · cours : %s · marge la plus courte : %s, %d séances après la fin"
          " · horizon max %d" % (periode_jouee[0], periode_jouee[1], f_cours_rel, plus_court, marge[plus_court],
                                 h_max))
    if marge[plus_court] < h_max + 1:
        return arreter("pas assez de cours après la période pour %s et l'horizon %d"
                       % (plus_court, h_max))

    # LES FRAIS DE LA COMPOSITION DU JOUR, AVANT TOUT JEU (lot UNIVERS2, 02-12-2026, choix D-U3 délégué, A-1160) : le
    # contrat d'entrée ne lit pas les cours et ne peut donc pas savoir quelles valeurs la composition achètera ; ici, on
    # le sait. Chaque valeur jouée, sur ses séances DANS L'INDICE de la période jouée (une par mois), passe la boucle du
    # contrat (`frais_non_chiffrables`, R-708) : un achat dont les frais ne se chiffrent pas arrête tout, en le nommant,
    # au lieu de faire tomber `jouer` en plein calcul. Mesuré le 02-12-2026 : sur 2000-2023, aucune ; Teleperformance
    # en 2024-2025 (hors de la partie de réglage).
    if compo_du_jour:
        a_chiffrer = []
        for m in sorted(noms_cles):
            cle, mois = noms_cles[m], {}
            for b_ in cours_du_jeu.get(cle, []):
                d_ = str(b_["date"])
                if periode_jouee[0] <= d_ <= periode_jouee[1] and J.dans_l_indice(lecture["passages"].get(cle, []), d_):
                    mois.setdefault(d_[:7], d_)
            if mois:
                a_chiffrer.append((m, [cle], sorted(mois.values())))
        try:
            manque_f = contrat.frais_non_chiffrables(mod_pos, J.bareme_des_verdicts(None, mod_pos), a_chiffrer)
        except contrat.ContratImpossible as e:
            print("ARRÊT : les frais de la composition du jour n'ont pas pu être contrôlés (R-734) : %s. Rien n'est joué."
                  % e)
            return 2
        if manque_f:
            return arreter("composition du jour : achats dont les frais ne se chiffrent pas (donnees/VALEURS_TTF.csv, "
                           "A-550) : %s. Rien n'est joué." % " ; ".join("%s en %s" % (c, ", ".join(a_)) for c, a_ in manque_f))
        print("FRAIS DE LA COMPOSITION DU JOUR : %d valeurs, %d séances dans l'indice contrôlées (une par mois), toutes "
              "chiffrables" % (len(a_chiffrer), sum(len(x[2]) for x in a_chiffrer)))

    # LE REÇU DU JEU. Essai déclaré (A-863) : son jeton, comme avant. Sinon, dans la fenêtre du regard unique du contrat
    # (2000-2023, celle du cas 1 de C5) : un JETON DE RÉGLAGE (`jeton_de_reglage` du juge, la seule décision) — la
    # moulinette sur les 70 % n'est pas un regard (point 39 de la file vérifiée du 27-11-2026 ; A-777, A-853, A-1073) ;
    # il refuse une famille déjà jouée sur 2000-2023 et toute lecture qui dépasse la partie de réglage. Hors de la
    # fenêtre : aucun reçu, comme avant.
    _premiere_lue = min(ds[0] for ds in dates.values())
    recu_du_jeu = jeton
    if jeton is None and J.touche_la_fenetre_du_regard_unique(_premiere_lue, derniere):
        try:
            recu_du_jeu, motif_r = J.jeton_de_reglage(base, fiche, seances_lues, bornes, h_max, derniere, mod_jug)
        except Exception as e:   # une famille non reconnue (VERIFIER_LA_CHAINE.Impossible) : rien ne se joue
            return arreter("le jeton de réglage n'a pas pu être établi : %s: %s. Rien n'est joué."
                           % (type(e).__name__, e))
        if recu_du_jeu is None:
            return arreter("jeton de réglage refusé : %s. Rien n'est joué." % motif_r)
        print("JETON DE RÉGLAGE : %s, séances jouées jusqu'au %s au plus, dans la fenêtre du regard unique ; ce n'est pas "
              "un regard (cas 2 de R-505 v2)" % (sid, derniere))

    import CONTRATS_DES_FICHIERS as _CPJ
    print("%s%s,%s" % (_CPJ.LIGNE_DE_LA_PARTIE_JOUEE, derniere, fin))    # relue par l'étape ④ (avis d'expert 18-12)
    if dire_la_partie:   # 31-12-2026 : les bornes seules, par le même chemin que le jeu ; rien n'est joué
        if _CPJ.OPTION_DIRE_LA_PARTIE != OPTION_DIRE_LA_PARTIE:
            return arreter("option %s différente du contrat (%s)" % (OPTION_DIRE_LA_PARTIE, _CPJ.OPTION_DIRE_LA_PARTIE))
        print("BORNES DITES, RIEN N'EST JOUÉ (%s)" % OPTION_DIRE_LA_PARTIE)
        return 0
    ok, ligne_juge = calibrer_par_le_juge(base, sid, autre_cours, essai=jeton is not None, partie=(derniere, fin))
    print("CALIBRAGE PAR LE JUGE SEUL : %s" % ("OK" if ok else "ÉCHEC"))
    if not ok:
        return arreter("le juge des stratégies ne se calibre pas")
    # UN JUGE CALIBRÉ QUI N'AFFICHE AUCUNE LIGNE DE RÉSULTAT N'EST PLUS UN ÉCHEC D'EMBLÉE (E1-D5, 02-12-2026) : si la
    # fiche ne produit aucune opération dans la partie de réglage, c'est un RÉSULTAT, nommé plus bas, une fois que ce
    # programme l'a constaté lui-même ; sinon, l'arrêt dit lequel des deux a joué la fiche.
    print("  le juge affiche : %s" % (ligne_juge or "aucune ligne de résultat"))
    # LE SIGNAL N'EST PLUS CHARGÉ ICI (A-542, 30-10-2026) : chaque fiche jouée le nomme, `jouer_une` le lit par
    # `signal_de_la_fiche` du juge, la seule lecture (R-708). LE MODULE DE POSITIONS, LA FICHE ET LE CONTRAT sont
    # chargés et contrôlés AVANT le calibrage depuis le 20-11-2026 (plus haut).

    def jouer_une(f, bareme=None, ops_rendues=None, periode=None):
        """Fait passer une fiche par la porte 0 puis la joue, sur les seuls cours de la partie de réglage.

        ① RÔLE — Un seul chemin de jeu pour la fiche, la version identique et
          toutes les versions.
        ② CONTEXTE D'APPEL — `main`, une fois par fiche à jouer.
        ③ ENTRÉE — `f` : une fiche, d'origine ou fusionnée · `bareme` : None pour le
          barème des trades vécus, sinon le nom d'un barème (celui du témoin, C15) ·
          `ops_rendues` : une liste où recopier les opérations jouées, ou None · `periode` : les bornes à
          jouer, ou None pour celles de la fiche.
        ④ CONDITIONS D'ENTRÉE — `cours_du_jeu` (les cours coupés à la dernière séance de la partie de réglage), le
          référentiel, les deux modules et `recu_du_jeu` sont établis par `main`.
        ⑤ SORTIE — DEUX valeurs : le résumé rendu par `resumer` du juge ; les bornes
          de la période rendues par la porte 0 (celles de la fiche, même quand `periode`
          en impose d'autres : `main` compare ces bornes d'une version à l'autre).
          [rend: 2]
        ⑥ TRAITEMENT — ① porte 0 · ② lire le signal que la fiche nomme, par
          `signal_de_la_fiche` du juge (A-542) · ③ `jouer` sur `periode`, ou à défaut
          sur la période de la fiche, avec CE signal, sur `cours_du_jeu` et avec `recu_du_jeu` · ④ refuser une
          valeur absente des cours · ⑤ résumer.
        ⑦ UNITÉ — Euros ; pourcents ; dates AAAA-MM-JJ.
        ⑧ POURQUOI — Le même appel que `main` du juge, ligne `ops, inconnus = jouer(...)`. Les cours COUPÉS : aucune
          séance de la bande ni des 30 % ne peut entrer dans un calcul (A-1078, défaut L1-2, 27-11-2026).
        ⑨ CE QUI CLOCHE — Rien vu.
        ⑩ EFFET — Aucun sur la fiche reçue. Charge le module de signal nommé au
          premier appel (le juge le garde ensuite en mémoire).
        ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un refus — porte 0, ou
          signal nommé introuvable ; lève RegardNonInscrit si la garde du regard unique refuse.
          [sort: non]
        ⑫ DÉFINITIONS
          la porte 0 : la fonction `porte_0` du juge, qui refuse une fiche incomplète.
        """
        ok0, manq, bornes_f = J.porte_0(f)
        if not ok0:
            raise ValueError("la porte 0 refuse : %s" % manq)
        mod_sig = J.signal_de_la_fiche(base, f)   # le signal que la fiche nomme, lu à un seul endroit (A-542)
        a_jouer = periode if periode is not None else bornes_f
        # REGARD UNIQUE (R-505 ③) : sans essai ni jeton de réglage, aucun reçu — une version jouée dans la fenêtre du
        # regard unique est REFUSÉE par `jouer` (RegardNonInscrit).
        _recu = {} if recu_du_jeu is None else {"recu": recu_du_jeu}   # sans reçu, l'appel d'avant, à l'identique
        # LE DÉCOUPAGE DU JOUR MÊME pour une version « quand jouer » (A-1105, lot W2e-FIX) ; « toujours » : aucun
        # argument de plus, l'appel d'avant à l'identique.
        _tm = J.decoupage_pour_la_fiche(base, f)
        if _tm is not None:
            _recu = dict(_recu, types_de_marche=_tm)
        if bareme is None:
            ops, inconnus = J.jouer(f, cours_du_jeu, mnemo, mod_sig, mod_pos, periode=a_jouer, lecture=lecture, **_recu)
        else:
            ops, inconnus = J.jouer(f, cours_du_jeu, mnemo, mod_sig, mod_pos, periode=a_jouer, lecture=lecture,
                                    bareme=bareme, **_recu)
        if ops_rendues is not None:
            ops_rendues.extend(ops)
        if inconnus:
            raise ValueError("valeurs absentes des cours : %s" % inconnus)
        return J.resumer(ops), bornes_f

    # LA FICHE, JOUÉE SUR LA PARTIE DE RÉGLAGE SEULE, DOIT RETROUVER LA LIGNE DU JUGE SEUL, joué sur la même coupe.
    ref, _b_ref = jouer_une(dict(fiche), periode=periode_jouee)
    if ref["n"] == 0 and not ligne_juge:
        # LE RÉSULTAT « AUCUNE OPÉRATION » (E1-D5 ; A-208 : un zéro se DIT, il ne se tait pas et ne plante pas) : le juge
        # et ce programme s'accordent — la fiche ne produit aucune opération dans la partie de réglage. Rien à calibrer
        # ni à décliner : la fiche est mise à part sous ce nom, et le code dit un résultat, pas une panne.
        _motif0 = ("la fiche ne produit aucune opération dans la partie de réglage (%s -> %s) : rien à comparer ni à "
                   "décliner" % (periode_jouee[0], periode_jouee[1]))
        print("RÉSULTAT : AUCUNE OPÉRATION — %s. Ce n'est pas une panne (code %d)."
              % (_motif0, contrat.CODE_RESULTAT_AUCUNE_OPERATION))
        contrat.mettre_a_part(base, sid, contrat.RESULTAT_AUCUNE_OPERATION, _motif0, "JOUER_LES_VERSIONS ②")
        return contrat.CODE_RESULTAT_AUCUNE_OPERATION
    if not ligne_juge:
        return arreter("le juge des stratégies n'a affiché aucune ligne de résultat, ce programme trouve %d opération(s)"
                       % ref["n"])
    if ref["n"] == 0:
        return arreter("la fiche elle-même ne produit aucune opération dans la partie de réglage, le juge affiche : %s"
                       % ligne_juge)
    texte_ref = "{} operations . {} % de reussite . {:+,.2f} EUR".format(ref["n"], ref["wr"], ref["net"])
    print("  ce programme : %s" % texte_ref)
    if texte_ref != ligne_juge:
        return arreter("ce programme et le juge seul ne rendent pas la même chose pour la fiche")
    r_id, _ = jouer_une(fusionner(fiche, ident_v[0]), periode=periode_jouee)
    if (r_id["n"], r_id.get("wr_exact"), r_id.get("net")) != (ref["n"], ref["wr_exact"], ref["net"]):
        if jeton is not None:   # sous l'option d'essai, refus en 2 comme les autres refus d'essai (M5)
            print("ARRÊT (essai refusé) : la version %s, identique à la fiche, ne retrouve pas la fiche"
                  % ident_v[0]["id_version"])
            return 2
        return arreter("la version %s, identique à la fiche, ne retrouve pas la fiche"
                       % ident_v[0]["id_version"])
    print("  version identique %s : même résultat" % ident_v[0]["id_version"])
    ref_jouee = ref
    print("PARTIE DE RÉGLAGE : signaux avant la frontière %s moins la bande ; les colonnes de la période jouée et les "
          "colonnes « _70 » portent la MÊME partie de réglage, rien des 30 %%" % frontiere)

    # LES CHAMPS DU FICHIER DE RÉSULTATS VIVENT AU CONTRAT : le tri les lit aussi (programmes/TRIER_LES_VARIANTES.py,
    # 11-11-2026) ; un fichier lu par deux programmes se déclare une fois (instructions du projet, §7).
    champs = list(contrat.RESULTATS_DES_VERSIONS)
    if jeton is not None:   # A-863 : la colonne d'essai, hors contrat ; le tri refuse le fichier qui la porte
        champs.append(contrat.COLONNE_DU_STATUT_D_ESSAI)
    colonne_d_essai = {contrat.COLONNE_DU_STATUT_D_ESSAI: contrat.STATUT_D_ESSAI} if jeton is not None else {}
    # L'EMPREINTE DES SEULES SÉANCES JUSQU'À LA FIN DE LA FICHE (M2, 12-11-2026) : le maître grandit chaque soir.
    empreinte_cours = empreinte_des_cours_jusqu_a(os.path.join(base, f_cours_rel), bornes[1])
    # LE TÉMOIN SE COMPARE SOUS SON PROPRE BARÈME (C15, 29-10-2026) : chaque version est jouée deux fois quand le
    # témoin a été fait sous un autre barème que celui des résultats — sous le barème des verdicts pour les résultats
    # écrits, sous celui du témoin pour la comparaison — et l'écart entre les deux doit être EXACTEMENT la taxe
    # payée à l'achat (mêmes opérations ; un achat revendu le jour même ne paie pas la taxe). L'écart n'est la taxe
    # que si les deux barèmes ne diffèrent QUE par elle (courtage seul contre réel) : sinon, arrêt, et c'est voulu.
    b_tem = bareme_du_temoin(f_comb, sid, essai)
    # Les résultats se chiffrent sous le BARÈME DES VERDICTS (le défaut du juge, `MODULE_POSITIONS.BAREME_DES_VERDICTS`,
    # superviseur R-759 tour 2, D2) ; le témoin n'est rejoué à part que s'il a été fait sous un autre barème.
    b_res = J.bareme_des_verdicts(None, mod_pos)
    empreinte_bareme = empreinte_du_bareme(mod_pos, b_res)   # le CONTENU du barème des résultats (I2, 19-11-2026)
    rejouer = b_tem is not None and b_tem != b_res
    vue_du_temoin, invariant_faux = {}, []
    if b_tem is not None:
        print("TÉMOIN FAIT SOUS LE BARÈME %s%s" % (b_tem, " : chaque version est aussi rejouée sous ce barème"
                                                   if rejouer else ""))
    # L'EMPREINTE DES RÉGLAGES DE CHAQUE VERSION, ÉCRITE AU JEU (superviseur R-759 du 14-11-2026, CARNET, §4.2) : le
    # module de signal est lu au jour du jeu, une fois pour toutes les versions.
    lire_module = J.lire_module_du_jour(base)
    # L'EMPREINTE DE LA FICHE DE BASE (superviseur R-759 du 14-11-2026, tour 3, §1.3) : la même fonction, sur la fiche
    # telle qu'elle est jouée ; écrite sur chaque ligne, elle est une condition commune du tri — deux fichiers joués
    # avec un code de module, un signal ou une période différents ne se mêlent plus en un classement.
    empreinte_fiche = J.empreinte_des_reglages(fiche, lire_module)[0]
    provisoire = f_out + ".en_cours"
    # LES SÉRIES QUOTIDIENNES À CÔTÉ DES RÉSULTATS (lot SERIESK, 28-11-2026 ; A-1082) : le compte des essais par
    # ressemblance les lit ; hors essai déclaré (un essai n'est ni résultat ni sélection, il ne va pas au juge).
    f_series = None if jeton is not None else contrat.chemin_des_series_a_cote(f_out)
    if f_series is not None and (os.path.exists(f_series) or os.path.exists(f_series + ".en_cours")):
        return arreter("le fichier des séries existe déjà : %s" % f_series)
    ops_par_version = {}
    # E4-2 (lot essai-e42, 05-12-2026 ; A-1301, superviseur R-759 du 05-12-2026) : le contrôle du hasard des 70 % lit
    # la météo du jour même (A-1105) ; « action » et « revente » se tirent avec la mécanique unique (`mecanique_du_tirage`) sur les cours COUPÉS et le reçu
    # du jeu ; une mémoire partagée par (objectif, stop, horizon, barème) sert toutes les versions de ce passage
    import MODULE_CONTROLE_2_DU_HASARD as _C2
    import MODULE_QUAND_JOUER as _QJ2
    decoupage_du_tirage = _QJ2.decoupage_par_defaut(base)
    memoire_du_tirage = {}
    memoire_des_reventes = {}   # une revente (action, jour, durée) déjà chiffrée ressert à la version suivante (30-12-2026)
    import MODULE_COURBE_DU_COMPTE as _MCC70   # la taille d'effet des 70 % (lot des manques du juge, 05-12-2026)
    provisoire_series = None
    cree = False  # on n'efface que ce qu'on a créé (relecture du 08-10-2026, N5)
    try:
        with open(provisoire, "x", encoding="utf-8", newline="") as s:
            cree = True
            w = csv.DictWriter(s, fieldnames=champs)
            w.writeheader()
            jouees = versions if n_tranches is None else tranche(versions, k_tranche, n_tranches)
            if n_tranches is not None:
                print("TRANCHE %d/%d : %d versions sur %d" % (k_tranche, n_tranches, len(jouees), len(versions)))
            for i, v in enumerate(jouees, 1):
                fusion = fusionner(fiche, v)
                ecarts = controler_fusion(J, fusion, v)
                if ecarts:
                    raise ValueError("fusion fausse pour %s : %s" % (v["id_version"], ecarts))
                commun = {"id_version": v["id_version"], "strategie": sid, "essai": essai,
                          "versions_dans_l_essai": len(versions), "tp": v["tp"], "sl": v["sl"],
                          "horizon": v["horizon"], "univers": v["univers"],
                          "empreinte_des_reglages": empreinte_de_la_version(J, fiche, v, lire_module),
                          "empreinte_de_la_fiche": empreinte_fiche,
                          "periode_debut": periode_jouee[0], "periode_fin": periode_jouee[1],
                          "bareme": b_res, "empreinte_du_bareme": empreinte_bareme,
                          "fin_ecrite_dans_la_fiche": bornes[1],
                          "cours_joues": f_cours_rel, "empreinte_des_cours": empreinte_cours,
                          "frontiere_70_30": frontiere, "types_de_marche_figes": case_types}
                # UNE VERSION « SANS DÉLAI » EST JOUÉE COMME LES AUTRES (28-11-2026, A-1106) : sa coupure est la purge
                # de `coupure_70_30` (horizon « aucune »), appelée par `partie_de_reglage` comme pour un horizon fixe.
                ops_r = []
                r, b = jouer_une(fusion, None, ops_r, periode_jouee)
                if b != bornes:
                    raise ValueError("période différente pour %s : %s" % (v["id_version"], b))
                emb_v, r70 = partie_de_reglage(mod_jug, ops_r, seances_fiche, COMMUN.lire_horizon_ou_aucune(v["horizon"]),
                                               frontiere)
                ops_par_version[v["id_version"]] = (ops_r, r)   # pour les séries quotidiennes (lot SERIESK)
                # LOT M : par type de marché (E3-MESURES-PAR-TYPE, A-1220 ②) et l'alerte sans vente (E3-S1)
                _h_v = COMMUN.lire_horizon_ou_aucune(v["horizon"])
                par_type = mesures_par_type(mod_jug, ops_r, seances_fiche, _h_v, frontiere, decoupages, r70 or {"n": 0},
                                            contrat)
                par_type["operations_70_au_dela_de_l_alerte"] = operations_au_dela_de_l_alerte(
                    mod_jug, ops_r, seances_fiche, _h_v, frontiere, contrat.SEANCES_DE_L_ALERTE_SANS_VENTE)
                # LOT R3B : le nombre retiré par la purge, AFFICHÉ au verdict (AFF-RETIRES-PAR-LA-PURGE, A-1106)
                par_type[contrat.COLONNE_DES_RETIREES_PAR_LA_PURGE_70] = retirees_par_la_purge_70(
                    mod_jug, ops_r, seances_fiche, _h_v, frontiere)
                # RÉUNION 2 : la condition 3 du tri (E4-3), là où la version joue, jour même, sur les 70 %
                import MODULE_QUAND_JOUER as _QJ
                par_type.update(types_perdants_70(mod_jug, ops_r, seances_fiche, _h_v, frontiere, decoupages,
                                                  fusion.get("quand_jouer") or _QJ.TOUJOURS, seuil_type, contrat))
                # E4-2 (A-1301) : les deux probabilités que le tri compare à 1/N et à la largeur du filtre large
                _entree, _admis = _C2.mecanique_du_tirage(J, cours_du_jeu, J.seuil_de_la_fiche_ou_aucun(fusion, "tp"),
                                                          J.seuil_de_la_fiche_ou_aucun(fusion, "sl"), _h_v, mod_pos, lecture,
                                                          recu_du_jeu, None, memoire_du_tirage,
                                                          achat=J.achat_de_la_fiche(fusion))
                _univers_v = J.valeurs_jouees(fusion, cours_du_jeu, mnemo, lecture)[0]
                par_type.update(condition_e4_2_70(
                    mod_jug, _C2, ops_r, seances_fiche, _h_v, frontiere, periode_jouee, len(versions), cours_du_jeu,
                    _univers_v, _entree, _admis, decoupage_du_tirage, contrat))
                # LOT DES MANQUES DU JUGE (05-12-2026) : deux AFFICHAGES nés sur les 70 %, jamais lus par le tri —
                # l'action et la revente au hasard (AFF-ORIGINE-DU-GAIN, A-1081) et la taille d'effet de l'analyse de
                # puissance (E4-4, E5-4, A-1103)
                par_type.update(origine_du_gain_70(
                    mod_jug, _C2, J, ops_r, seances_fiche, _h_v, frontiere, periode_jouee, cours_du_jeu, _univers_v,
                    (J.seuil_de_la_fiche_ou_aucun(fusion, "tp"), J.seuil_de_la_fiche_ou_aucun(fusion, "sl")), mod_pos, _entree,
                    _admis, lecture, recu_du_jeu, contrat, memoire_des_reventes))
                par_type.update(effet_des_70(mod_jug, _MCC70, ops_r, seances_fiche, _h_v, frontiere, periode_jouee[0],
                                             derniere, cours_du_jeu, contrat))
                if v is ident_v[0] and (r["n"], r.get("wr_exact"), r.get("net")) != (
                        ref_jouee["n"], ref_jouee.get("wr_exact"), ref_jouee.get("net")):
                    raise ValueError("la version %s, identique à la fiche, ne retrouve pas la fiche sur la période"
                                     " jouée" % v["id_version"])
                if rejouer:
                    ops_t = []
                    r_t, _ = jouer_une(fusion, b_tem, ops_t, periode_jouee)
                    vue_du_temoin[v["id_version"]] = {
                        "operations": str(r_t["n"]),
                        "reussite_pourcents_exacte": "%.6f" % r_t["wr_exact"] if r_t["n"] else "",
                        "gain_net_euros": "%.2f" % r_t["net"] if r_t["n"] else "0.00"}
                    cle_op = lambda o: (o["valeur"], o["date_signal"], o["date_sortie"], o["motif"], o["px"])
                    # la taxe payée sous un barème : achats non revendus le jour même (BOFiP, BOI-TCA-FIN-10-10, § 60)
                    taxe_de = lambda bar: sum(
                        mod_pos.cout_d_un_ordre(o["valeur"], o["date_entree"], "achat", 100000.0, bar)["taxe"]
                        for o in ops_r if o["date_entree"] != o["date_sortie"]) + sum(
                        # l'impôt de bourse d'avant 2008 (A-1645) : dû sur l'achat ET sur la vente, même le même jour
                        mod_pos.cout_d_un_ordre(o["valeur"], d, s, m, bar)["impot_de_bourse"]
                        for o in ops_r for d, s, m in (
                            (o["date_entree"], "achat", 100000.0),
                            (o["date_sortie"], "vente", 100000.0 * o["px"] / o["pe"])))
                    # le gain sous le barème du témoin moins le gain sous celui des résultats = ce que les résultats
                    # paient de taxe en plus (négatif si c'est le témoin qui la paie)
                    taxes = taxe_de(b_res) - taxe_de(b_tem)
                    ecart = sum(o["net"] for o in ops_t) - sum(o["net"] for o in ops_r)
                    if [cle_op(o) for o in ops_t] != [cle_op(o) for o in ops_r] or abs(ecart - taxes) > 0.01:
                        invariant_faux.append("%s : écart %.2f € pour %.2f € de taxe" % (v["id_version"], ecart, taxes))
                w.writerow(dict(commun, **dict({
                            "operations": r["n"],
                            "reussite_pourcents_exacte": "%.6f" % r["wr_exact"] if r["n"] else "",
                            "gain_net_euros": "%.2f" % r["net"] if r["n"] else "0.00",
                            "embargo_seances": "" if emb_v is None else emb_v,
                            "operations_70": "" if r70 is None else r70["n"],
                            "reussite_pourcents_exacte_70": "%.6f" % r70["wr_exact"] if r70 and r70["n"] else "",
                            "gain_net_euros_70": "" if r70 is None else ("%.2f" % r70["net"] if r70["n"] else "0.00"),
                            # LES POSITIONS MISES À PART (R1 du superviseur du tour 3, 13-11-2026 ; décision de
                            # Jean-Luc du 12-11-2026 à 09h18) : hors des trois colonnes du total, écrites ici avec
                            # leur nombre et leur gain ou perte du moment. Une version dont toutes les positions
                            # restent ouvertes ne s'écrit plus « 0 opération, 0,00 € » sans trace.
                            "operations_a_part_fin_des_donnees": r.get("fin_des_donnees", {}).get("n", 0),
                            "gain_net_euros_a_part_fin_des_donnees": "%.2f" % r.get("fin_des_donnees", {}).get(
                                "net", 0.0)}, **dict(par_type, **colonne_d_essai))))
                if i % 250 == 0:
                    print("  %d / %d" % (i, len(jouees)), flush=True)
        if invariant_faux:
            print("L'ÉCART ENTRE LES DEUX BARÈMES N'EST PAS LA TAXE (%d) :" % len(invariant_faux))
            for e in invariant_faux[:10]:
                print("  %s" % e)
            os.remove(provisoire)
            return arreter("l'écart au témoin n'est pas expliqué par la taxe : rien n'est écrit")
        ecarts = comparer_au_temoin(f_comb, sid, essai, vue_du_temoin if rejouer else provisoire,
                                    None if n_tranches is None else {v["id_version"] for v in jouees},
                                    periode=periode_jouee)
        if ecarts:
            print("ÉCARTS AVEC LE TÉMOIN DE RÉSULTATS (%d) :" % len(ecarts))
            for e in ecarts[:10]:
                print("  %s" % e)
            os.remove(provisoire)
            return arreter("les résultats ne retrouvent pas le témoin : rien n'est écrit")
        if f_series is not None:
            # LA SÉRIE DE CHAQUE VERSION, PAR LA COURBE DU COMPTE (une seule fabrication, R-708), SUR LA PARTIE DE
            # RÉGLAGE SEULE : `series_des_versions` refuse toute séance à la frontière ou après.
            import MODULE_COURBE_DU_COMPTE as _MCC
            # les clés par `valeurs_de_l_univers` (lot UNIVERS2) : la composition du jour par le juge, l'écrit comme avant
            _cles = sorted({c_ for v in jouees for c_ in valeurs_de_l_univers(J, v["univers"], cours, mnemo,
                                                                              lecture).values()})
            lignes_s, resume_s = series_des_versions(jouees, ops_par_version, cours_du_jeu, _cles, periode_jouee[0],
                                                     derniere, frontiere, mod_jug, _MCC)
            provisoire_series = ecrire_les_series(f_series, lignes_s, contrat)
            print("SÉRIES QUOTIDIENNES (lot SERIESK, A-1082) : %d versions avec série, %d sans opération terminée (aucune "
                  "ligne) · %d séances %s -> %s · écart max de la somme au gain net du juge %.6f € · frontière %s"
                  % (resume_s["versions_avec_serie"], resume_s["versions_sans_operation"], resume_s["seances"],
                     resume_s["premiere"], resume_s["derniere"], resume_s["ecart_max_au_gain_net"], frontiere))
    except BaseException:
        if cree and os.path.exists(provisoire):
            os.remove(provisoire)
        if provisoire_series is not None and os.path.exists(provisoire_series):
            os.remove(provisoire_series)
        raise
    os.replace(provisoire, f_out)
    if provisoire_series is not None:
        os.replace(provisoire_series, f_series)
        print("ÉCRIT : %s" % f_series)
    print("ÉCRIT : %s · %d versions" % (f_out, len(jouees)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
