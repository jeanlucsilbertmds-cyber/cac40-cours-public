#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DÉCIDÉ · outil · v1.6 · 30-10-2026 · Rôle : juger une strategie a partir de sa fiche.
UN SEUL NUMERO DE VERSION DANS CE FICHIER : ce cartouche et la constante
VERSION plus bas disent la meme chose. Le rapport imprime celui du code, un
lecteur voit celui-ci — deux numeros differents dans le meme fichier etaient
exactement le defaut que la v1.5 corrigeait.

VERSION 1.6 — 30-10-2026. CHAQUE FICHE NOMME SON SIGNAL (A-542 ① ②). Le juge
    imposait le signal de la famille C5-ETENDU-10 a toute fiche ; il joue
    desormais la fonction que la fiche nomme dans `module_signal`,
    `fonction_signal` et `reglages_signal`, lues par `signal_de_la_fiche`
    seule. Une fiche sans signal nomme est refusee a la porte 0.

VERSION 1.5 — 29-08-2026. Le juge des stratégies lit le REGISTRE DES STRATEGIES et non
    plus le sas, qui est absorbe. Les TROIS FENETRES sont rendues. La
    PERIODE devient le sixieme champ obligatoire de la porte 0, et la
    fiche de calibrage y passe elle aussi. Le numero de version bouge
    quand le fond bouge : deux rapports de contenus differents ne doivent
    jamais porter le meme numero.

VERSION 1.2 — LE JUGEMENT EST BRANCHE. Le juge des stratégies rendait les gains ; il rend
    desormais les mesures qui disent si ces gains veulent dire quelque chose :
    point mort, observations independantes (mesurees depuis le 05-11-2026, n°106 ;
    avant : episodes a 5 seances), coupure sur le TEMPS avec embargo de
    21 seances, gain au pire, pire serie de pertes, pire creux, et l'etalon de
    hasard en deux modes. Toutes ces mesures ont ete produites le 28/08 dans des
    scripts jetables : elles ne vivaient donc NULLE PART. Le juge des stratégies n'en implemente
    aucune, il APPELLE le module de jugement et le module de statistiques (R-708).
    Si le module de jugement manque, le juge des stratégies le DIT au lieu de rendre des gains
    nus en les faisant passer pour un jugement.

VERSION 1.1 — deux defauts releves par relecture adverse le 28/08 :
    · os.walk au lieu de os.listdir. Le juge des stratégies ne voyait pas les sous-dossiers,
      defaut corrige dans le programme du pilote le 26/08 et JAMAIS PORTE ICI.
      Mesure : 76 operations d'un cote, 77 de l'autre, pour le meme juge des stratégies et la
      meme fiche — les cours du jour vivant dans « claude/ », que le disque du
      Chat aplatit a la racine et que l'executant voit reellement.
    · l'absence des cours du jour devient une ALERTE et non une mention noyee
      dans six lignes : elle change le perimetre juge, donc le resultat.
Quand l'appeler : avant toute mise en vie d'une strategie, et pour toute ligne du
registre a l'etat LABO ou QA. Jamais dans une tache automatique : il ne conclut
pas, il rend des chiffres.

LE JUGE DES STRATÉGIES — version generique
Mer 26-08-2026 (Paris)

CE QU'IL FAIT
    Il prend une FICHE de strategie, la joue sur les cours, et rend un rapport
    chiffre. Pas de verdict oui / non : la grille qui le rendra (A-210) n'est pas encore figée.

CE QUI LE REND GENERIQUE, ET C'EST LE POINT CENTRAL
    IL NE COMPREND AUCUN INDICATEUR. Il ne sait pas ce qu'est un CMF ni un CCI.
    La fiche lui dit QUEL MODULE produit les signaux ; il l'appelle.
    Consequence : une strategie fondee sur des indicateurs qui n'existent pas
    encore fonctionnera sans qu'une ligne de ce fichier ne change.
    Le jour ou il faudrait le modifier pour accueillir une idee nouvelle, c'est
    que la conception est fausse.

LE CONTRAT D'UN MODULE DE SIGNAL — la seule chose qu'il doit respecter
    une fonction  f(ohlcv) -> [ {"i": indice_de_la_seance}, ... ]
    ohlcv est la liste des seances d'UNE valeur, triee par date, chaque seance
    etant un dict open/high/low/close/volume/date.
    Tout le reste — periodes, seuils, combinaisons — appartient au module.

LES SORTIES VIENNENT DE MODULE_POSITIONS, JAMAIS D'AILLEURS
    Decouvert le 25-08-2026 (A-289) : deux mecaniques de sortie coexistaient.
    Le module de signal sortait au prix THEORIQUE, MODULE_POSITIONS au prix
    REELLEMENT disponible. Mesure du 26/08 (A-290) : 19 operations sur 100
    sortent sur un gap, ecart de plus 12 501 euros, soit 11,2 % de l'etalon.
    MODULE_POSITIONS fait foi puisque c'est lui qui pilote les positions reelles.

CE QU'IL NE FAIT JAMAIS
    Il ne conclut pas · il n'ecrit dans aucun fichier de gouvernance ·
    il ne modifie aucune strategie · il ne choisit pas ses essais.

CE QU'IL REFUSE, ET C'EST LA OU EST SA VALEUR
    PORTE 0 — une fiche incomplete est refusee AVANT tout calcul, sans consommer
    d'essai. Ce n'est pas un rejet de l'idee : c'est une mise en attente de sa
    fiche (A-212, A-281).
    CALIBRAGE — si l'instrument ne retrouve pas un resultat connu, ARRET TOTAL.

USAGE
    python3 JUGE_DES_STRATEGIES.py <dossier_projet> [ID_FICHE]

① RÔLE — Rejouer une stratégie sur l'historique des cours et rendre un rapport
  chiffré, sans jamais conclure. Il lit le registre des stratégies
  `donnees/cac40_strategies.csv`, écarte les lignes closes, refuse les fiches
  incomplètes, vérifie qu'il retrouve un résultat connu, puis joue chaque fiche
  restante et affiche ce qu'elle aurait donné. Mesuré le 20-09-2026 sur une
  copie du dépôt, `python3 programmes/JUGE_DES_STRATEGIES.py .` : 68 fiches lues,
  31 écartées parce que leur état de vie est clos, 3 passées, jugées, et code
  de sortie 0.
  ET IL CHOISIT LES FICHIERS DE COURS QUE TOUT LE RESTE LIRA — ce que son nom
  ne dit pas. Sa fonction `fichiers_de_cours` désigne le fichier d'historique à
  ouvrir, et trois autres programmes le lui demandent au lieu de le décider
  eux-mêmes. Ce nom trompeur est relevé au BACKLOG sous l'action A-426, ouverte
  le 19-09-2026 : « rien dans le nom ne dit qu'il choisit les fichiers de cours
  et les charge ».
② CONTEXTE D'APPEL — Deux usages, et le second n'a pas besoin de son programme
  principal.
  · À LA MAIN, par Jean-Luc ou par le Chat, avant toute mise en vie d'une
  stratégie. Son propre cartouche écrit : « Jamais dans une tache automatique :
  il ne conclut pas, il rend des chiffres. »
  · COMME BIBLIOTHÈQUE, CHAQUE SOIR, SANS QUE PERSONNE NE LE LANCE.
  `programmes/DETECTER_LES_SIGNAUX_GITHUB.py` ligne 152 fait
  `import JUGE_DES_STRATEGIES as B`, puis appelle `B.fichiers_de_cours` ligne 162,
  `B.charger_cours` ligne 167, `B.charger_module` ligne 153 et `B.cle_valeur`
  lignes 203 et 281. Ce programme-là est lancé par
  `.github/workflows/collecte_abc.yml` ligne 136, dans le passage automatique
  programmé à 18h UTC du lundi au vendredi. `programmes/TENIR_LES_POSITIONS.py`
  l'appelle aussi, lignes 376 et 463, et il est lancé ligne 171 du même
  fichier de circuit. `programmes/JUGER_SUR_8_CRITERES.py` l'appelle lignes
  1180, 1193 et 1202. Relevé le 20-09-2026 en cherchant chaque nom de fonction
  dans les 34 fichiers de `programmes/`.
③ ENTRÉE — La ligne de commande, deux arguments, tous deux facultatifs :
  le dossier racine où chercher les fichiers, `/mnt/project` par défaut, et
  l'identifiant d'une seule fiche à juger, par exemple `C5E10-QA-V1`. Sans ce
  second argument, toutes les fiches recevables sont jouées.
④ CONDITIONS D'ENTRÉE — Python 3.9 ou plus récent, pour `zoneinfo`. Quatre
  fichiers doivent exister sous la racine, sans quoi rien n'est produit : le
  registre des stratégies, les cours, le module de signal et le module de
  positions. Aucun accès réseau n'est nécessaire.
⑤ SORTIE — Un code de sortie, et rien d'autre : 0 quand le rapport est allé au
  bout, ou quand aucune fiche n'était recevable ; 1 quand un fichier
  indispensable manque, et 1 quand le calibrage échoue. Tout le reste est
  affiché à l'écran.
⑥ TRAITEMENT — ① afficher la version et l'heure de Paris · ② relever les sept
  fichiers dont il a besoin et afficher leur nom réel et leur empreinte ·
  ③ signaler tout nom qui répond sous plusieurs graphies · ④ s'arrêter si un
  fichier indispensable manque · ⑤ charger les cours, la table des mnémoniques
  et les quatre modules · ⑥ lire le registre des stratégies et n'y garder que
  les lignes à l'état LABO ou QA · ⑦ passer chaque fiche par la porte 0 ·
  ⑧ rejouer une stratégie de référence et s'arrêter si le nombre d'opérations
  attendu n'est pas retrouvé · ⑨ pour chaque fiche recevable, jouer, résumer,
  puis appeler le module de jugement · ⑩ rappeler que le juge des stratégies ne conclut pas.
⑦ UNITÉ — Les gains sont des EUROS, sur 100 000 € engagés par opération. Les
  objectifs de gain et les pertes acceptées se lisent en POURCENTS dans les
  fiches et se manipulent en FRACTIONS dans le code : 0,040 vaut +4 %. Les
  horizons et les embargos se comptent en SÉANCES de bourse. Les taux de
  réussite et les points morts sont des POURCENTS entre 0 et 100. Les empreintes
  affichées sont des nombres hexadécimaux de 16 caractères.
⑧ POURQUOI — Il ne comprend aucun indicateur, et c'est délibéré : la fiche lui
  dit quel module produit les signaux, et il l'appelle. Une stratégie fondée sur
  des indicateurs qui n'existent pas encore fonctionnera donc sans qu'une ligne
  de ce fichier ne change. Le jour où il faudrait le modifier pour accueillir
  une idée nouvelle, la conception serait fausse.
  ET LES SEUILS D'UNE STRATÉGIE NE SONT PAS ÉCRITS ICI. L'objectif de gain, la
  perte acceptée et l'horizon sont lus dans la ligne du registre des stratégies
  `donnees/cac40_strategies.csv`, jamais dans le code : `jouer` les prend dans
  `fiche["tp"]`, `fiche["sl"]` et `fiche["horizon"]`, et `juger` fait de même.
  Mesuré le 20-09-2026 : la ligne `C5E10-QA-V1` du registre porte `+4.0%`,
  `-2.5%` et `20`, et le rapport affiche « TP +4.0% . SL -2.5% . horizon 20
  seances ». La même exigence est écrite au REGISTRE sous la règle R-201, qui
  décrit la stratégie C5-ETENDU-10 : « TP +4 % · SL −2,5 % · 20 séances ».
  UNE EXCEPTION, ET ELLE EST UN DÉFAUT : la fiche de calibrage construite par
  `calibrer` recopie ces trois chiffres dans le code du juge des stratégies.
⑨ CE QUI CLOCHE —
  ① RÉPARÉ LE 02-12-2026 (lot E1FIX, défaut E1-D1 de l'épreuve E1) — UNE SEULE
  FICHE MAL REMPLIE ARRÊTAIT TOUT LE RAPPORT : `porte_0` rendait DEUX valeurs
  quand la période était mal formée, TROIS dans tous les autres cas, et ses
  appelants en attendent trois. Elle en rend désormais TROIS, toujours (voir sa
  fiche ⑤ ; épreuve tests/EPREUVES_DE_LA_PORTE_0_A_TROIS_VALEURS_Mer_02-12-2026.py).
  Mesuré le 20-09-2026 en ajoutant au
  registre d'une copie une fiche `ZZ-TEST` dont la période vaut « du 2 janvier
  au 10 juillet » : le juge des stratégies affiche les 36 premières fiches, puis s'arrête sur
  « ValueError: not enough values to unpack (expected 3, got 2) », ligne 831,
  code de sortie 1. Aucune des trois fiches recevables n'a été jugée. C'est
  exactement ce que la porte 0 existe pour éviter : refuser une fiche sans
  arrêter le travail.
  ② LE JUGE DES STRATÉGIES N'APPELLE PAS SA PROPRE FONCTION DE CHOIX DES COURS. `main` va
  chercher `donnees/cac40_ohlcv.csv` et `donnees/claude_cours_nouveaux.csv` par
  leur nom, alors que `fichiers_de_cours` désigne `donnees/cours_maitre.csv`.
  Mesuré le 20-09-2026 : le rapport affiche « cours cac40_ohlcv.csv » et
  « cours du jour claude_cours_nouveaux.csv », tandis que
  `fichiers_de_cours` rend `donnees/cours_maitre.csv`, qui existe. Le périmètre
  est le même aujourd'hui — 40 valeurs, 694 dates, du 2024-01-02 au 2026-09-18
  des deux côtés — parce que l'historique figé s'arrête au 2026-07-10 et que le
  fichier du jour reprend au 2026-07-13, sans un jour de recouvrement. Le jour
  où le fichier du jour portera moins de séances que le trou ouvert depuis le
  2026-07-10, le juge des stratégies jugera sur un historique amputé pendant que les
  programmes du soir liront le fichier maître complet, et rien ne le dira.
  ③ LE CALIBRAGE CRIE QUE LES DONNÉES ONT CHANGÉ ALORS QU'ELLES SONT LES BONNES.
  Le golden déclare 25 111 lignes et l'empreinte `e472c09da5679ec3` ; le témoin
  déposé porte cette empreinte exacte, mais le juge des stratégies compte ses lignes en
  comptant l'en-tête, donc 25 112. Mesuré le 20-09-2026, sortie réelle :
  « ATTENTION - LES DONNEES ONT CHANGE depuis le golden : 25112 lignes contre
  25111, empreinte e472c09da5679ec3 contre e472c09da5679ec3. » L'alerte
  s'affiche à chaque passage, sur les données exactes de la référence, et une
  alerte permanente apprend à ne plus regarder.
  ④ L'ABSENCE DU MODULE DE STATISTIQUES N'EST PAS ANNONCÉE, CELLE DU MODULE DE
  JUGEMENT L'EST. `main` affiche « ALERTE - LE MODULE DE JUGEMENT EST
  INTROUVABLE » quand il manque, mais rien du tout pour le module de
  statistiques. Mesuré le 20-09-2026 en appelant `juger` avec ce module à
  `None` : le rapport perd deux mesures sur onze et les remplace par
  « VOISINAGE non mesure : 'NoneType' object has no attribute
  'calculer_stabilite_parametrique' » et « CREUX non mesure : 'NoneType' object
  has no attribute 'calculer_time_underwater' », deux lignes noyées au milieu
  de quinze autres. Un lecteur pressé lit un rapport complet.
  ⑤ UN MODULE EFFACÉ CONTINUE DE TOURNER DEPUIS SON CACHE. `trouver` accepte
  n'importe quel fichier dont le nom commence par le motif, y compris un
  `.pyc` rangé dans `__pycache__`, et `charger_module` le charge sans broncher.
  Mesuré le 20-09-2026 en retirant le module de statistiques d'une copie :
  `trouver` rend
  `programmes/__pycache__/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.cpython-311.pyc`,
  le module se charge, et le rapport affiche le voisinage comme si de rien
  n'était. Dans le même temps, `trouver_tous`, qui est censé alerter sur les
  graphies multiples, ignore explicitement `__pycache__` et rend une liste vide.
  Les deux fonctions ne regardent donc pas le même dépôt : celle qui CHOISIT
  accepte un fichier compilé, celle qui ALERTE ne le voit pas.
  ⑥ LE COMMENTAIRE QUI JUSTIFIE LE TRI DES FICHES COMPTE FAUX. Il annonce, au
  30-08-2026, « 68 lignes dont 30 VECUE-PUIS-ARCHIVEE, 1 JAMAIS_VECUE et
  1 PRODUCTION ». Mesuré le 20-09-2026 sur le fichier réel : 35 LABO,
  30 VECUE-PUIS-ARCHIVEE, 2 QA, 1 JAMAIS_VECUE, et AUCUNE ligne en PRODUCTION.
  Un lecteur qui suit le commentaire pour recompter ne retrouve pas le total.
  ⑦ LA MÊME EMPREINTE EST CALCULÉE À TROIS ENDROITS. La fonction `empreinte`
  existe, et deux autres passages refont le même calcul à la main : `main` pour
  le témoin du golden, `calibrer` pour les cours. Relevé le 20-09-2026 :
  `hexdigest()[:16]` apparaît 3 fois dans le fichier, `empreinte(` 2 fois. Un
  chiffre qui existe ailleurs ne se recopie pas (R-708), et une correction faite
  à l'un des trois endroits ne touchera pas les deux autres.
⑩ EFFET — N'ÉCRIT AUCUN FICHIER et ne touche pas au réseau : recherche de
  `open(` en écriture, de `.write(`, de `makedirs`, de `remove(`, de `requests`,
  de `urllib`, de `socket` et de `subprocess` dans ce fichier le 20-09-2026,
  zéro occurrence, et `git status` reste vide après un passage complet sur une
  copie du dépôt. EXCEPTION depuis la mission REGARD (12-11-2026) : quand une séance jouée tombe dans la fenêtre du
  regard unique, `jouer` lit la branche des regards au dépôt distant (`fetch`, par TENIR_LE_REGISTRE_DES_ESSAIS) pour
  vérifier le reçu ; `k_a_la_date` lance git par le lanceur unique du même programme. Il LIT sept fichiers et EXÉCUTE le code de quatre modules
  Python qu'il charge depuis le disque : ce qu'ils font, il le fait.
⑪ TERMINAISON — SORT DU PROGRAMME avec le code rendu par `main`. Et un de ses
  appels peut ne pas revenir : `main` lève une erreur non rattrapée sur une
  fiche dont la période est mal formée, mesuré le 20-09-2026.
⑫ DÉFINITIONS
  jetons illimités : la seconde comptabilité, où toute position s'ouvre
    sans limite ; elle ne correspond à aucun portefeuille réel.
  l'empreinte : le nombre SHA-256 calculé sur le contenu d'un fichier ;
    deux fichiers de même empreinte ont le même contenu
  l'historique figé : donnees/cac40_ohlcv.csv, le fichier de cours de
    référence qui n'est jamais réécrit
  l'horizon : le nombre de séances pendant lesquelles une position est
    tenue si ni l'objectif de gain ni la perte acceptée ne sont atteints
  l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
    d'acheter, désignées par leur mnémonique
  l'étalon de hasard : le résultat qu'obtiendraient des entrées tirées au
    sort jouées aux mêmes règles, et auquel la stratégie doit être
    comparée
  la borne basse : la valeur en dessous de laquelle ne tombe qu'un tirage
    sur vingt
  la fiche : la ligne d'une stratégie au registre des stratégies
    `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
    acceptée, son horizon et son univers
  la partie jamais vue : la fin de la période, celle sur laquelle la
    stratégie n'a pas été réglée, et donc la seule qui prouve quelque
    chose
  la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
    sans consommer d'essai.
  la racine : le dossier reçu sur la ligne de commande, celui dont on
    classe les fichiers — en général un clone du dépôt.
  le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et
    des actions du projet, où chaque ligne porte un identifiant en `A-`
  le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
    stratégie sur l'historique des cours et rend la liste de ses
    opérations
  le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige
    de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
  le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
  le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet
    n'en étant qu'une copie de lecture
  le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
    chiffres de référence ; tout écart à données identiques est une
    régression.
  le maître : `donnees/cours_maitre.csv`, le fichier unique qui porte tout
    l'historique des cours et n'est jamais réécrit.
  le module de jugement : `programmes/MODULE_JUGEMENT.py`, qui rend les
    mesures disant si un gain veut dire quelque chose.
  le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
    barème des frais et des règles de sortie d'une position.
  le module de signal : le programme qui décide quelles valeurs acheter
  le module de statistiques : le programme qui porte le voisinage des
    réglages et le pire creux,
    `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
  le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
  le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
    les règles numérotées du projet
  le registre des stratégies : le fichier `cac40_strategies.csv`, une
    ligne par stratégie, qui porte leur état civil — identifiant,
    réglages, résultats connus
  le référentiel des valeurs : donnees/REFERENTIEL_VALEURS_*.csv, la liste
    des valeurs à suivre, avec pour chacune son mnémonique et sa place
    de cotation.
  le SL : la perte acceptée qui ferme la position, une fraction du prix
    d'entrée — 0,025 vaut −2,5 %.
  le taux de réussite : la part des opérations qui se sont refermées sur
    un gain, écrite en pourcent
  le TP : l'objectif de gain qui ferme la position, une fraction du prix
    d'entrée — 0,040 vaut +4 %.
  le témoin du golden : la copie conservée des cours qui ont produit
    les chiffres figés,
    `temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv`.
  un jeton : la comptabilité où une seule position peut être ouverte à la
    fois par stratégie ; un signal reçu pendant une position est ignoré.
  un mnémonique : le code court d'une valeur de bourse, `TTE` pour
    TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
  un saut : l'ouverture d'une séance au-delà du seuil de sortie, de sorte
    que la sortie ne se fait pas au prix prévu mais au prix d'ouverture
  une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
  une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
  une séance : une journée de bourse pour une valeur, avec son ouverture,
    son plus haut, son plus bas, sa clôture et son volume.
  C5-ETENDU-10 : le nom de la stratégie vivante ; ses seuils et son horizon sont lus dans `donnees/cac40_strategies.csv`.
  CCI : l'indice du canal des matières premières, qui mesure de combien le cours s'écarte de sa moyenne récente ; sans unité, typiquement entre −200 et +200.
  CMF : le flux monétaire de Chaikin, qui mesure si l'argent entre ou sort d'une valeur ; sans unité, borné à ±1.
  PRODUCTION : l etat d une strategie dont le seuil d operations est atteint et les resultats conformes, donc exploitee.
  QA : l etat d une strategie validee sur l historique mais qui n a pas encore realise assez d operations reelles pour etre jugee.
  la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
  le Chat : la conversation qui rédige la gouvernance du projet et dépose ses versions
  le sas : les fiches de strategie en etat LABO a l'etat civil, celles qui attendent d'etre jugees par le juge des stratégies
  une fiche de strategie : une ligne du registre des strategies, qui porte son identifiant, son etat de vie et son univers
"""

import ast
import csv
import decimal
import hashlib
import importlib.util
import json
import math
import numbers
import os
import re
import sys
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from COMMUN import lire_horizon       # la seule lecture d'un horizon (R-708, défaut 4 de A-491)
# la lecture qui accepte « aucune » (contrat du lot 0, 09-11-2026) : porte_0, lecture_de_jeu, jouer, juger depuis le
# 11-11-2026 (plan V7, bloc 4) — une stratégie sans durée maximale se juge
from COMMUN import lire_horizon_ou_aucune, HORIZON_AUCUNE
# le stop « sans stop » (contrat du 11-11-2026, mission VENTE ; A-541) : porte_0, lecture_de_jeu, jouer l'acceptent par
# `seuil_de_la_fiche_ou_aucun` ; `seuil_de_la_fiche` (donc le soir et le juge à 8 critères) le refuse toujours
from COMMUN import STOP_AUCUN, est_le_mot_du_stop_aucun
from COMMUN import MOT_DU_STOP_AUCUN, MOT_DE_L_HORIZON_AUCUNE   # leur mot, dans l'empreinte des réglages
from COMMUN import OBJECTIF_AUCUN, MOT_DE_L_OBJECTIF_AUCUN, est_le_mot_de_l_objectif_aucun   # « sans objectif » (A-1666, 27-12-2026)
from COMMUN import ne_vendrait_jamais, MOTIF_NE_VENDRAIT_JAMAIS
from COMMUN import lire_achat_a_prix_fixe, AchatAPrixFixe, MOTIF_PRIX_FIXE_AVEC_SEUIL, MOTIF_PRIX_FIXE_SANS_HASARD   # l'achat à prix fixé (A-1666, 27-12-2026)
from COMMUN import lire_vente_sur_signal, VenteSurSignal   # « clôture > MM5 » à la place de l'objectif (A-645, 25-12-2026)
from COMMUN import MOTIF_FIN_DES_DONNEES   # positions encore ouvertes à la fin des données (décision du 12-11-2026, 09h18)
from COMMUN import lire_csv   # le réglage du soir (`soir_accepte_aucune`, 12-11-2026)

VERSION = "generique-1.6"
PARIS = ZoneInfo("Europe/Paris")
JOURS = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]

# LA PERIODE EST UN CHAMP OBLIGATOIRE, au meme titre que les cinq autres.
# Ajoutee le 29-08-2026 sur proposition de la relecture adverse, apres le cas
# fondateur du jour : declarer une periode a fait passer les DEUX strategies
# vivantes de « cas defavorable perdant » a « au-dessus du point mort », sans
# qu'une ligne de leur strategie ne bouge. QA-V1 de 38,7 a 52,4 %, OBS-V1 de
# 37,0 a 45,7 %, pour un point mort de 43,1 %.
# MECANIQUE : la frontiere 70/30 se calcule sur le calendrier de la PERIODE.
# Sans periode declaree, le juge des stratégies prenait tout l'historique disponible — donc un
# perimetre qui BOUGE a chaque seance ajoutee. Les chiffres changeaient alors
# sans que la strategie change, et aucune comparaison dans le temps n'etait
# possible.
# POURQUOI UN REFUS ET NON UNE ALERTE : une alerte apres calcul se tolere, et
# l'on finit par la lire comme du bruit — c'est ce qui est arrive au maillon 14
# du radar pendant des semaines. Un refus AVANT calcul ne se tolere pas.
# La dette se resorbe alors fiche par fiche, au moment ou chacune devient utile,
# au lieu d'un chantier de 33 fiches dont 32 echouent deja pour d'autres champs.
CHAMPS_OBLIGATOIRES = ["indicateurs", "univers", "tp", "sl", "horizon", "periode"]
VIDE = ("", "-", "\u2014", "a renseigner", "\u00e0 renseigner")


def horodatage():
    """Rend la date et l'heure de Paris, prêtes à afficher.

    ① RÔLE — Dater le rapport du juge des stratégies, pour qu'une sortie collée ailleurs dise
      elle-même de quand elle date. Sans cela, deux rapports d'un même jour et
      d'une même stratégie seraient impossibles à distinguer.
    ② CONTEXTE D'APPEL — `main`, une seule fois, pour la première ligne affichée.
      Aucun autre appelant : recherche du nom dans les 34 fichiers de
      `programmes/` le 20-09-2026, un seul appel, celui de `main`.
    ③ ENTRÉE — Aucun paramètre.
    ④ CONDITIONS D'ENTRÉE — Que la base de fuseaux horaires du système connaisse
      `Europe/Paris`. Le fuseau est lu une fois au chargement du programme, dans la
      constante `PARIS`.
    ⑤ SORTIE — UNE valeur : un texte. Exemple réel, mesuré le 20-09-2026 :
      `Dim 20-09-2026 00h15 (Paris)`.
      [rend: 1]
    ⑥ TRAITEMENT — ① demander l'instant présent dans le fuseau de Paris ·
      ② traduire le jour de la semaine par la liste `JOURS`, qui porte les sept
      abréviations françaises · ③ coller ce jour devant la date et l'heure.
    ⑦ UNITÉ — Une DATE et une HEURE, en heure de Paris, à la minute.
    ⑧ POURQUOI — L'heure de Paris, et jamais celle de la machine : le circuit du
      soir tourne sur des machines réglées en temps universel, et une heure lue
      telle quelle y serait décalée de une ou deux heures selon la saison. Le jour
      de la semaine est écrit en toutes lettres parce qu'un rapport daté d'un
      samedi ou d'un dimanche ne peut pas porter de séance de bourse nouvelle, et
      qu'on doit le voir sans compter.
    ⑨ CE QUI CLOCHE — Rien vu.
    ⑩ EFFET — Aucun : elle lit l'horloge, n'écrit rien, n'affiche rien elle-même.
    ⑪ TERMINAISON — Rend toujours la main. Aucun de ses appels ne termine le
      programme.
      [sort: non]
    ⑫ DÉFINITIONS
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    n = datetime.now(PARIS)
    return f"{JOURS[n.weekday()]} {n.strftime('%d-%m-%Y %Hh%M')} (Paris)"


def empreinte(chemin):
    """Rend l'empreinte d'un fichier, pour dire lequel a été lu.

    ① RÔLE — Donner à chaque fichier relevé une carte d'identité courte, pour que
      deux rapports produits à deux moments puissent être comparés fichier par
      fichier. Deux empreintes identiques disent que l'octet n'a pas bougé ; deux
      empreintes différentes disent qu'il a bougé, même si le nom et la date
      n'ont pas changé.
    ② CONTEXTE D'APPEL — `main`, sept fois, une par fichier relevé : le registre
      des stratégies, les cours, les cours du jour, le référentiel des valeurs, le
      module de signal, le module de positions et le golden. Jamais appelée
      ailleurs.
    ③ ENTRÉE — `chemin` : le chemin d'un fichier existant. Un seul appelant,
      `main`, qui passe le résultat de `trouver`, par exemple
      `donnees/cac40_ohlcv.csv`.
    ④ CONDITIONS D'ENTRÉE — Le fichier doit exister et se lire. `main` ne
      l'appelle que sur un chemin non vide, mais ne vérifie pas davantage.
    ⑤ SORTIE — UNE valeur : un texte de 16 caractères hexadécimaux. Exemple réel,
      mesuré le 20-09-2026 sur `donnees/cac40_ohlcv.csv` : `10e71dc94aed4ef2`.
      [rend: 1]
    ⑥ TRAITEMENT — ① ouvrir le fichier en octets · ② le lire EN ENTIER d'un seul
      coup · ③ en calculer l'empreinte SHA-256 · ④ n'en garder que les
      16 premiers caractères.
    ⑦ UNITÉ — Un NOMBRE HEXADÉCIMAL de 16 caractères.
    ⑧ POURQUOI — L'empreinte porte sur les octets et non sur le nom, parce que
      plusieurs fichiers du projet portent le même nom à des endroits différents et
      que le nom ne dit rien de leur contenu. Seize caractères suffisent : la
      comparaison se fait à l'œil, entre deux rapports collés l'un sous l'autre.
    ⑨ CE QUI CLOCHE —
      ① Le même calcul est réécrit ailleurs au lieu d'appeler cette fonction.
      `main` le refait à la main pour le témoin du golden, et `calibrer` le refait
      pour les cours. Relevé le 20-09-2026 : `hexdigest()[:16]` apparaît 3 fois
      dans le fichier, l'appel `empreinte(` seulement 2. Un chiffre qui existe
      ailleurs ne se recopie pas (R-708) : le jour où la longueur retenue changera,
      deux des trois endroits garderont l'ancienne.
      ② Le fichier entier est chargé en mémoire. Sur les cours, c'est 1,4 million
      d'octets mesurés le 20-09-2026, et cela ne gêne pas ; sur un fichier plus
      gros, rien ne borne la lecture.
    ⑩ EFFET — LIT un fichier en entier. N'écrit rien, n'affiche rien, ne touche
      pas au réseau.
    ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER une erreur non
      rattrapée si le fichier n'existe pas ou n'est pas lisible ; `main` ne la
      rattrape pas, et le programme s'arrêterait alors.
      [sort: non]
    ⑫ DÉFINITIONS
      l'empreinte : le nombre SHA-256 calculé sur le contenu d'un fichier ;
        deux fichiers de même empreinte ont le même contenu
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
        chiffres de référence ; tout écart à données identiques est une
        régression.
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le référentiel des valeurs : donnees/REFERENTIEL_VALEURS_*.csv, la liste
        des valeurs à suivre, avec pour chacune son mnémonique et sa place
        de cotation.
      le témoin du golden : la copie conservée des cours qui ont produit
        les chiffres figés,
        `temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv`.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    with open(chemin, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def trouver_tous(base, *motifs):
    """Rend TOUS les chemins qui repondent, pour qu'on VOIE qu'il y en a
    plusieurs au lieu d'en prendre un au hasard.

    POURQUOI : mesure du 29-08-2026. Le registre des candidates existait DEUX
    FOIS au projet — a underscores, a jour, et a espaces, perime du 23/08 ou
    tous les champs valent « a renseigner ». Le juge des stratégies prenait le bon, mais PAR
    COINCIDENCE DE NOMMAGE : trouver() essaie le motif tel qu'il est ecrit
    avant toute autre graphie, et le motif s'ecrit avec des underscores.
    Graphies inversees, il aurait pris le PERIME — CAND-02 aurait ete refusee a
    la porte 0 pour « champs manquants », et RIEN n'aurait dit que ce n'etait
    pas le bon fichier. Plusieurs fichiers du projet portent deja des espaces la
    ou on les nomme avec des underscores.

    ① RÔLE — Faire voir qu'un même nom répond sous plusieurs graphies, pour que le
      choix silencieux d'un fichier parmi deux devienne une alerte imprimée.
      `trouver` en prend UN et se tait ; cette fonction les rend TOUS.
    ② CONTEXTE D'APPEL — `main`, trois fois, juste après le relevé des fichiers
      et avant leur affichage, sur trois motifs : `cac40_strategies.csv`,
      `cours_maitre.csv` et `MODULE_POSITIONS.py` (le motif `MODULE_C5_ETENDU_10`
      en est sorti le 30-10-2026, A-542 : chaque fiche nomme son module par son
      chemin exact). Jamais appelée ailleurs.
    ③ ENTRÉE — `base` : le dossier racine à parcourir · `motifs` : un ou plusieurs
      noms ou débuts de nom, donnés les uns après les autres. Un seul appelant,
      `main`, qui passe la racine reçue sur la ligne de commande et un seul motif
      par appel.
    ④ CONDITIONS D'ENTRÉE — Aucune. Une racine vide rend une liste vide sans
      lever.
    ⑤ SORTIE — UNE valeur : la liste des chemins trouvés, dans l'ordre de
      parcours, sans doublon, et VIDE si rien ne répond. Mesuré le 20-09-2026 sur
      le dépôt : 1 chemin pour `MODULE_C5_ETENDU_10`, 1 pour `golden_tests_`.
      [rend: 1]
    ⑥ TRAITEMENT — ① descendre tous les dossiers sous la racine · ② sauter
      `__pycache__` et tout fichier `.pyc` ou `.pyo` · ③ pour chaque fichier,
      remplacer les espaces par des soulignés et passer en minuscules · ④ garder
      celui dont le nom vaut le motif, ou commence par le motif privé de son
      extension · ⑤ ne garder qu'une fois chaque chemin.
    ⑦ UNITÉ — Un NOMBRE DE FICHIERS.
    ⑧ POURQUOI — Le motif se calibre avant de servir (R-720) : la première version
      exigeait le nom EXACT alors que `trouver` accepte le simple début de nom. Le
      garde-fou ne couvrait donc que les noms fixes et laissait passer les noms
      datés, qui sont la majorité du projet. Mesuré le 29-08-2026 : deux copies du
      module de signal côte à côte, une à espaces et une à soulignés, `trouver_tous`
      rendait ZÉRO chemin et n'alertait pas pendant que `trouver` en prenait un en
      silence. Un motif qui ne trouve rien ne prouve rien.
    ⑨ CE QUI CLOCHE —
      ① ELLE NE REGARDE PAS AU MÊME ENDROIT QUE LA FONCTION QU'ELLE SURVEILLE.
      `trouver` accepte un fichier compilé rangé dans `__pycache__` ; celle-ci les
      écarte explicitement. Mesuré le 20-09-2026 en retirant le module de
      statistiques d'une copie : `trouver` rend
      `programmes/__pycache__/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.cpython-311.pyc`
      et le module se charge, tandis que `trouver_tous` rend une liste vide. La
      fonction qui alerte est donc aveugle à un choix que la fonction qui décide
      vient de faire.
      ② ELLE PARCOURT AUSSI `archives/`. Une version rangée en archive sous un nom
      commençant par le même motif serait comptée comme une graphie concurrente,
      alors que l'archive est justement l'endroit prévu pour les versions tombées.
      Aucune alerte de ce genre ne s'est déclenchée le 20-09-2026 sur le dépôt, les
      quatre motifs surveillés ne répondant qu'une fois chacun.
      ③ Le critère épelle des noms au lieu de porter sur une propriété. La question
      qui tranche tient en une phrase : si je renomme un fichier, mon contrôle
      change-t-il d'avis ? Ici oui.
    ⑩ EFFET — LIT la liste des noms de tous les dossiers sous la racine. N'écrit
      rien, ne touche pas au réseau, n'affiche rien : elle rend une liste que son
      appelant affiche.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas. Aucun de ses appels ne
      termine le programme.
      [sort: non]
    ⑫ DÉFINITIONS
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      la racine : le dossier reçu sur la ligne de commande, celui dont on
        classe les fichiers — en général un clone du dépôt.
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet
        n'en étant qu'une copie de lecture
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le module de statistiques : le programme qui porte le voisinage des
        réglages et le pire creux,
        `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      un motif : un morceau de nom passé à une fonction de recherche, par
        exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du
        fichier.
      une graphie : l'une des façons dont un même nom de fichier est écrit
        selon le canal par lequel on le lit — avec espaces ou tirets bas,
        avec ou sans accents
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    out = []
    if not base:
        return out
    # LE MOTIF SE CALIBRE AVANT DE S'EN SERVIR (R-720). La premiere version
    # exigeait le nom EXACT alors que trouver() accepte le PREFIXE : le garde-fou
    # ne couvrait donc que les noms fixes, et laissait passer les noms DATES qui
    # sont la majorite du projet. Mesure du 29/08 : deux copies du module de
    # signal cote a cote, une a espaces et une a soulignes — trouver_tous rendait
    # ZERO chemin, aucune alerte, pendant que trouver() en prenait un en silence.
    # On accepte donc le prefixe, extension otee, comme trouver().
    for d, _, fs in os.walk(base):
        if "__pycache__" in d:
            continue                      # un fichier compile n'est pas une graphie
        for f in sorted(fs):
            if f.endswith((".pyc", ".pyo")):
                continue
            nf = f.replace(" ", "_").lower()
            for m in motifs:
                racine = re.sub(r"\.(md|py|csv|json)$", "",
                                m.replace(" ", "_").lower())
                if racine and (nf == m.replace(" ", "_").lower()
                               or nf.startswith(racine)):
                    p = os.path.join(d, f)
                    if p not in out:
                        out.append(p)
    return out


def trouver(base, *motifs):
    """Les noms existent sous deux graphies (R-719). On ne suppose jamais.

    ① RÔLE — Retrouver un fichier dont on ne connaît ni l'orthographe exacte ni le
      dossier. Les fichiers du projet portent tantôt des espaces, tantôt des
      soulignés, et leur nom finit souvent par une date qui change : chercher le
      nom exact ne marcherait qu'un jour sur deux.
    ② CONTEXTE D'APPEL — `main`, neuf fois, pour le registre des stratégies, les
      cours, les cours du jour, le référentiel des valeurs, le
      module de positions (le module de signal n'y est plus depuis le 30-10-2026,
      A-542 : chaque fiche le nomme par son chemin exact), le golden, le module de jugement, le module de
      statistiques et le témoin du golden. Jamais appelée ailleurs.
    ③ ENTRÉE — `base` : le dossier racine à fouiller · `motifs` : un ou plusieurs
      noms ou débuts de nom, essayés dans l'ordre donné. Un seul appelant, `main`,
      qui passe la racine reçue sur la ligne de commande ; un seul motif par appel
      sauf pour les cours du jour, où `claude_cours_nouveaux.csv` est essayé avant
      `cours_nouveaux.csv`.
    ④ CONDITIONS D'ENTRÉE — Aucune. Une racine inexistante rend `None`.
    ⑤ SORTIE — UNE valeur : le chemin du premier fichier retenu, ou `None` si
      aucun ne répond. Exemple réel, mesuré le 20-09-2026 : `trouver` sur
      `golden_tests_` rend `gouvernance/golden_tests_Sam_01-08-2026_20h19.json`.
      [rend: 1]
    ⑥ TRAITEMENT — ① essayer chaque motif à la racine, tel quel, puis avec les
      soulignés changés en espaces, puis l'inverse · ② sinon, descendre tous les
      dossiers et prendre le premier fichier dont le nom vaut le motif aux espaces
      près · ③ sinon, descendre à nouveau et prendre le premier dont le nom, mis en
      majuscules, COMMENCE par le motif privé de son extension · ④ sinon `None`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les sous-dossiers comptent. Ce défaut avait été corrigé dans le
      programme du pilote le 26-08-2026 et n'avait pas été porté ici : le disque
      monté du Chat aplatit les sous-dossiers à la racine, celui de l'exécutant
      non. Résultat mesuré le 28-08-2026 : le juge des stratégies rendait 76 opérations d'un côté
      et 77 de l'autre pour la même fiche, sans le dire, les cours du jour vivant
      dans un sous-dossier.
    ⑨ CE QUI CLOCHE —
      ① ELLE ACCEPTE UN FICHIER COMPILÉ DU CACHE PYTHON. La troisième passe ne
      regarde que le début du nom et ne filtre aucune extension. Mesuré le
      20-09-2026 en retirant le module de statistiques d'une copie du dépôt :
      `trouver` rend
      `programmes/__pycache__/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.cpython-311.pyc`,
      `charger_module` le charge sans erreur, et le rapport affiche le voisinage des
      réglages comme si le module vivait toujours. Un fichier effacé du dépôt
      continue donc de faire tourner le système depuis son cache, et le passage de
      `main` qui alerte sur les graphies multiples ne le voit pas.
      ② ELLE PARCOURT `archives/`, OÙ VIVENT LES VERSIONS TOMBÉES. Rien n'écarte ce
      dossier, et le premier fichier trouvé gagne. L'ordre de descente des dossiers
      n'est pas garanti d'un système à l'autre, si bien qu'une version archivée peut
      être retenue à la place de la vivante sans qu'un mot ne soit affiché.
      ③ LE PREMIER TROUVÉ GAGNE, ET IL N'EST PAS ANNONCÉ COMME UN CHOIX. C'est
      `main` qui alerte, et seulement sur quatre motifs sur dix : le module de
      jugement, le module de statistiques, le référentiel, les cours du jour, le
      golden et le témoin du golden ne sont pas surveillés. Relevé le 20-09-2026
      dans la boucle d'alerte de `main`, qui porte sur `cac40_strategies.csv`,
      `cac40_ohlcv.csv`, `MODULE_C5_ETENDU_10` et `MODULE_POSITIONS.py`.
      ④ Le motif vide passerait tout. Un motif réduit à une extension, comme
      `.csv`, donnerait une racine vide après retrait de l'extension, et la
      troisième passe retiendrait alors le premier fichier venu, tout nom
      commençant par la chaîne vide. Aucun appelant ne le fait aujourd'hui.
    ⑩ EFFET — LIT les noms des fichiers de tous les dossiers sous la racine.
      N'ouvre aucun fichier, n'écrit rien, ne touche pas au réseau.
    ⑪ TERMINAISON — Rend toujours la main, avec un chemin ou `None`. Elle ne lève
      pas. Aucun de ses appels ne termine le programme.
      [sort: non]
    ⑫ DÉFINITIONS
      l'exécutant : le service qui lance les programmes du soir sans
        intervention humaine
      la racine : le dossier reçu sur la ligne de commande, celui dont on
        classe les fichiers — en général un clone du dépôt.
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet
        n'en étant qu'une copie de lecture
      le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
        chiffres de référence ; tout écart à données identiques est une
        régression.
      le module de jugement : `programmes/MODULE_JUGEMENT.py`, qui rend les
        mesures disant si un gain veut dire quelque chose.
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le module de statistiques : le programme qui porte le voisinage des
        réglages et le pire creux,
        `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le référentiel des valeurs : donnees/REFERENTIEL_VALEURS_*.csv, la liste
        des valeurs à suivre, avec pour chacune son mnémonique et sa place
        de cotation.
      le témoin du golden : la copie conservée des cours qui ont produit
        les chiffres figés,
        `temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv`.
      un motif : un morceau de nom passé à une fonction de recherche, par
        exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du
        fichier.
      une graphie : l'une des façons dont un même nom de fichier est écrit
        selon le canal par lequel on le lit — avec espaces ou tirets bas,
        avec ou sans accents
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    
      la boucle : la tache planifiee qui lit les signaux et rend compte
"""
    for m in motifs:
        for essai in (m, m.replace("_", " "), m.replace(" ", "_")):
            p = os.path.join(base, essai)
            if os.path.exists(p):
                return p
    # LES SOUS-DOSSIERS COMPTENT. Ce defaut avait ete corrige dans le programme
    # du pilote le 26/08 et n'avait PAS ete porte ici : le disque monte du Chat
    # aplatit les sous-dossiers a la racine, celui de l'executant non. Resultat
    # mesure le 28/08 : le juge des stratégies rendait 76 operations d'un cote et 77 de l'autre,
    # sans le dire — les cours du jour vivant dans « claude/ ».
    for m in motifs:
        for d, _, fs in os.walk(base):
            for f in fs:
                if f == m or f.replace(" ", "_") == m.replace(" ", "_"):
                    return os.path.join(d, f)
    for d, _, fs in os.walk(base):
        for f in sorted(fs):
            norme = f.replace(" ", "_").upper()
            for m in motifs:
                racine = re.sub(r"\.(MD|PY|CSV|JSON)$", "",
                                m.replace(" ", "_").upper())
                if norme.startswith(racine):
                    return os.path.join(d, f)
    return None


def charger_module(chemin, nom):
    """Charge un fichier Python et rend le module, prêt à l'appel.

    ① RÔLE — Permettre au juge des stratégies d'appeler du code qu'il ne connaît pas à l'avance.
      La fiche d'une stratégie dit quel module produit ses signaux ; le juge des stratégies doit
      donc charger un fichier dont il n'apprend le chemin qu'à l'exécution, sans
      qu'aucune ligne de son propre code ne le nomme.
    ② CONTEXTE D'APPEL — Cinq appelants, relevés le 31-10-2026 par recherche de
      « charger_module( » dans programmes/.
      · `main`, trois fois : le module de
      positions sous `pos`, le module de jugement sous `jug` et le module de
      statistiques sous `sta`.
      · `signal_de_la_fiche` (depuis le 30-10-2026, A-542), une fois par chemin de
      module de signal nommé par une fiche, sous un nom tiré de ce chemin.
      · `lire_par_le_lecteur`, pour `programmes/LIRE_LES_COURS.py`.
      · `main` de `programmes/JOUER_LES_VERSIONS.py`, pour le module de positions.
      · `programmes/DETECTER_LES_SIGNAUX_GITHUB.py` ligne 192, qui charge le module
      C5 par son chemin écrit en dur. Ce programme tourne chaque soir, lancé par
      `.github/workflows/collecte_abc.yml`.
    ③ ENTRÉE — `chemin` : le chemin du fichier Python à charger · `nom` : le nom
      court sous lequel le module sera connu dans le processus. Exemple réel,
      mesuré le 20-09-2026 : chemin
      `programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py` et nom `sig`.
    ④ CONDITIONS D'ENTRÉE — Le fichier doit exister et être du code Python valide.
      `main` ne l'appelle que sur un chemin non vide pour le jugement et les
      statistiques, mais l'appelle sans condition pour le signal et les positions,
      dont l'absence a déjà été traitée plus tôt.
    ⑤ SORTIE — UNE valeur : le module chargé, dont on peut ensuite lire les
      fonctions et les constantes.
      [rend: 1]
    ⑥ TRAITEMENT — ① construire une description du module à partir du chemin et du
      nom · ② créer le module vide · ③ EXÉCUTER LE FICHIER, ce qui définit ses
      fonctions et lance tout ce qu'il contient hors fonction · ④ rendre le module.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge des stratégies ne comprend aucun indicateur, et c'est le cœur de sa
      conception : il ne sait pas ce qu'est un CMF ni un CCI. La fiche lui dit quel
      module produit les signaux, et il l'appelle. Une stratégie fondée sur des
      indicateurs qui n'existent pas encore fonctionnera donc sans qu'une ligne du
      juge des stratégies ne change. Cela suppose de charger un fichier par son chemin, ce que
      l'importation ordinaire de Python ne permet pas.
    ⑨ CE QUI CLOCHE —
      ① ELLE EXÉCUTE TOUT CE QUE LE FICHIER CONTIENT, sans aucun filtre. Un module
      qui écrirait un fichier ou appellerait le réseau au moment de son chargement
      le ferait ici, et le juge des stratégies, qui n'écrit rien par lui-même, écrirait par
      procuration. Rien dans la fonction ne le limite. Pour le module de signal
      nommé par une fiche, la porte filtre AVANT : `signal_de_la_fiche` n'appelle
      cette fonction que sur un fichier qui se déclare module de signal, lu sans
      exécution (`declaration_de_signal`, depuis le 31-10-2026).
      ② ELLE ACCEPTE UN FICHIER COMPILÉ. Mesuré le 20-09-2026 : appelée sur
      `programmes/__pycache__/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.cpython-311.pyc`,
      elle rend un module dont `calculer_stabilite_parametrique` répond. Le module
      de statistiques avait pourtant été retiré du dossier `programmes/` de la
      copie. Un module effacé continue donc de tourner depuis son cache, et le
      rapport ne montre aucune différence.
      ③ Le nom court est choisi par l'appelant et n'a pas à être unique. Deux
      chargements sous le même nom se remplaceraient sans qu'un mot ne soit dit.
      Aucun appelant ne le fait aujourd'hui : `main` emploie quatre noms
      différents.
    ⑩ EFFET — LIT un fichier Python et EXÉCUTE SON CONTENU. Tout ce que ce fichier
      fait au chargement — écriture, affichage, accès réseau — est fait ici.
    ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER une erreur non
      rattrapée si le fichier n'existe pas, s'il n'est pas du Python valide, ou si
      son exécution échoue ; ni `main` ni le détecteur de signaux ne la rattrapent
      dans le cas du module de signal, et le programme s'arrêterait alors.
      [sort: non]
    ⑫ DÉFINITIONS
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le CCI : un indicateur de bourse qui mesure de combien le prix s'écarte de
        sa moyenne des quatorze dernières séances.
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      le CMF : un indicateur de bourse qui mesure si l'argent entre ou sort
        d'une valeur sur les quatorze dernières séances.
      le détecteur : programmes/DETECTER_LES_SIGNAUX_GITHUB.py, qui écrit les
        signaux du jour
      le module de jugement : `programmes/MODULE_JUGEMENT.py`, qui rend les
        mesures disant si un gain veut dire quelque chose.
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le module de statistiques : le programme qui porte le voisinage des
        réglages et le pire creux,
        `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a
        lieu à l'ouverture de la séance suivante
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ── LE SIGNAL QUE LA FICHE NOMME (A-542 ① ②, plan du circuit validé par Jean-Luc le 30-10-2026) ─────────────────
# Jusqu'au 30-10-2026, le juge, la moulinette (JOUER_LES_VERSIONS) et le juge à 8 critères imposaient le signal de la
# famille C5-ETENDU-10 à N'IMPORTE QUELLE fiche : le module était cherché par le motif « MODULE_C5_ETENDU_10 » et la
# fonction posée par défaut, `setdefault("_fonction_signal", "signaux_c5etendu10")`, à quatre endroits. Une fiche
# RSI ou MA200 aurait donc été jugée sur le signal C5 sans un mot. Désormais CHAQUE FICHE NOMME SON SIGNAL dans trois
# colonnes du registre des stratégies, et UNE SEULE fonction les lit, `signal_de_la_fiche`, appelée par les trois
# programmes (deux implémentations d'une même chose divergent toujours, R-708). Ajouter une famille = écrire son
# module et sa fiche ; aucun autre fichier ne change.
#   module_signal   : le chemin du module, RELATIF À LA RACINE, exact (ex. programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py)
#   fonction_signal : le nom de la fonction de ce module qui rend les séances d'achat (ex. signaux_c5etendu10)
#   reglages_signal : vide, ou un objet JSON passé à la fonction en arguments nommés (ex. {"periode": 2, "seuil": 10})
COLONNES_DU_SIGNAL = ("module_signal", "fonction_signal", "reglages_signal")

# Les modules de signal déjà chargés, par chemin réel : la moulinette joue des milliers de versions d'une même fiche,
# et recharger le module à chaque version referait tourner tout son code de chargement.
_MODULES_DE_SIGNAL = {}


# Au-delà de ce nombre de séances sans cours, deux morceaux d'une même série ne se comparent plus (un mois de bourse).
# Mesuré le 22-12-2026 sur le témoin des 20 ans : les trous d'un membre sont de quelques séances, ou de plusieurs mois à
# plusieurs années (société sortie puis revenue).
TROU_QUI_COUPE = 20


class VueDuMarche:
    """Les cours de TOUTES les valeurs de l'univers, lisibles seulement jusqu'à un jour donné, pour un signal qui classe.

    ① RÔLE — Donner à un programme de signal de quoi comparer une valeur aux autres, sans qu'il puisse voir l'avenir :
      la seule lecture possible s'arrête au jour demandé.
    ② CONTEXTE D'APPEL — Construite par `jouer`, une fois par fiche qui demande la donnée `DONNEE_DES_AUTRES` ;
      construite aussi par les épreuves qui éprouvent un tel signal (tests/).
    ③ ENTRÉE — `cours` : les séries par valeur · `univers` : les valeurs jouées par la fiche · `lecture` : le second
      rendu de `lire_par_le_lecteur` (« passages »), ou None.
    ④ CONDITIONS D'ENTRÉE — Chaque série est triée par date (AAAA-MM-JJ), comme `jouer` les reçoit.
    ⑤ SORTIE — L'objet ; `pour(valeur)` rend un `MarcheVuParUneValeur` ; `avis_connus` porte les avis des banques, posés
      par `jouer` pour une fiche qui demande `DONNEE_DES_AVIS`, sinon None.
      [rend: 0]
    ⑥ TRAITEMENT — Garder les séries sans les copier, leurs dates à part pour chercher vite, et les passages dans
      l'indice.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — C-35 (la force relative ; Jean-Luc le 22-12-2026 à 22h11 : « tu pourras la lancer là dans le
      circuit ») achète les actions qui ont le plus monté PARMI les autres : un signal ne recevait que les cours de sa
      propre valeur. LE JOUR S'IMPOSE À LA LECTURE (R-754) : rendre les séries entières et compter sur le programme de
      signal pour s'arrêter au bon jour laisserait entrer l'avenir sans qu'aucune erreur ne le dise.
    ⑨ CE QUI CLOCHE — Un programme de signal pourrait demander un jour plus tardif que la séance qu'il décide :
      l'épreuve de chaque signal de cette sorte doit donc vérifier qu'il demande le jour décidé, en coupant les séries.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """

    def __init__(self, cours, univers, lecture):
        """Range les séries, leurs dates et les passages.

        ① RÔLE — construire la vue.
        ② CONTEXTE D'APPEL — `jouer` ; les épreuves.
        ③ ENTRÉE — `self` : la vue ·
        `cours`, `univers`, `lecture` : voir la classe.
        ④ CONDITIONS D'ENTRÉE — celles de la classe.
        ⑤ SORTIE — aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — ① garder les séries non vides de l'univers et la liste de leurs dates · ② pour chaque séance, noter
          où commence le morceau de série qui la porte : un nouveau morceau s'ouvre quand plus de `TROU_QUI_COUPE`
          séances manquent entre deux cours, comptées sur les dates de toutes les valeurs.
        ⑦ UNITÉ — séances
        ⑧ POURQUOI — les dates à part : la recherche du jour se fait par dichotomie, une fois par date et par valeur. LES
          MORCEAUX : dans le témoin des 20 ans, une société revenue dans l'indice n'a parfois aucun cours pendant des
          années (EDEN, du 28-02-2017 au 19-06-2023) ; comptées en séances, « les 252 dernières » enjambaient ce trou, et
          la valeur passait en tête du classement avec +256 % (mesuré le 22-12-2026).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        self._series = {v: cours[v] for v in univers if cours.get(v)}
        self._dates = {v: [b["date"] for b in s] for v, s in self._series.items()}
        rang = {d: k for k, d in enumerate(sorted({d for ds in self._dates.values() for d in ds}))}
        self._debut = {}
        for v, ds in self._dates.items():
            debuts, courant = [], 0
            for k, d in enumerate(ds):
                if k and rang[d] - rang[ds[k - 1]] - 1 > TROU_QUI_COUPE:
                    courant = k
                debuts.append(courant)
            self._debut[v] = debuts
        self._passages = None if lecture is None else lecture["passages"]
        self._faits = {}
        self.avis_connus = None

    def membres(self, jour, seances):
        """Rend, pour chaque valeur de l'indice ce jour-là, ses `seances` dernières séances, jour compris, jamais après.

        ① RÔLE — La seule lecture des cours des autres valeurs.
        ② CONTEXTE D'APPEL — `MarcheVuParUneValeur.membres`.
        ③ ENTRÉE — `self` : la vue · `jour` : AAAA-MM-JJ, la séance décidée · `seances` : combien de séances rendre.
        ④ CONDITIONS D'ENTRÉE — `seances` entier ≥ 1.
        ⑤ SORTIE — UNE valeur : {valeur: liste de séances triées}. Une valeur qui n'a pas de cours ce jour-là même est
          absente ; une valeur qui a moins de `seances` séances depuis le dernier long trou est présente avec ce qu'elle
          a.
          [rend: 1]
        ⑥ TRAITEMENT — pour chaque valeur : dans l'indice ce jour (`dans_l_indice`, la seule règle), un cours daté du
          jour, puis la tranche qui finit à ce jour, sans remonter au-delà d'un long trou.
        ⑦ UNITÉ — Des séances.
        ⑧ POURQUOI — Les membres du JOUR, jamais ceux d'aujourd'hui : sinon ce qui achète la hausse est avantagé,
          puisqu'on entre dans l'indice en montant (biais du survivant).
        ⑨ CE QUI CLOCHE — Un trou de `TROU_QUI_COUPE` séances ou moins n'est pas compté : la période couvre alors
          jusqu'à quelques semaines de plus.
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — Rend la main, ou lève ValueError si `seances` < 1.
          [sort: non]
        """
        import bisect
        if isinstance(seances, bool) or not isinstance(seances, int) or seances < 1:
            raise ValueError("VueDuMarche.membres : seances doit être un entier d'au moins 1 (lu %r)" % (seances,))
        rendu = {}
        for v, d in self._dates.items():
            if self._passages is not None and not dans_l_indice(self._passages.get(v, []), jour):
                continue
            k = bisect.bisect_right(d, jour)
            if k and d[k - 1] == jour:
                rendu[v] = self._series[v][max(self._debut[v][k - 1], k - seances):k]
        return rendu

    def pour(self, valeur):
        """Rend la vue du marché telle que la reçoit le signal d'UNE valeur.

        ① RÔLE — dire au signal quelle valeur il décide.
        ② CONTEXTE D'APPEL — `jouer`, une fois par valeur ; les
        épreuves.
        ③ ENTRÉE — `self` : la vue · `valeur` : sa clé dans les cours.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : un `MarcheVuParUneValeur`.
          [rend: 1]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — —
        ⑧ POURQUOI — une série de cours ne porte pas le nom de sa valeur.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        return MarcheVuParUneValeur(self, valeur)


class MarcheVuParUneValeur:
    """Ce que reçoit, sous le nom `marche`, un signal qui compare sa valeur aux autres.

    ① RÔLE — Porter la valeur décidée et la lecture bornée des autres.
    ② CONTEXTE D'APPEL — Passé par `SignalNomme` à la fonction nommée par la fiche.
    ③ ENTRÉE — `vue` : une `VueDuMarche` · `valeur` : la clé de la valeur décidée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — L'objet.
      [rend: 0]
    ⑥ TRAITEMENT — `membres(jour, seances)` : celle de la vue · `une_fois(cle, calcul)` : un résultat commun à toutes
      les valeurs, calculé une fois par vue · LES AVIS DES BANQUES, pour une fiche qui les demande (A-1647, 24-12-2026),
      au fil des soirs : `for i in marche.soirs():` parcourt les séances de la série dans l'ordre, une seule fois ;
      `marche.avis(depuis)` rend les avis sur cette valeur connus CE SOIR-LÀ ; `marche.signaler(...)` signale CE
      SOIR-LÀ ; la fonction de signal rend `marche.signaux`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le classement d'un jour est le même pour toutes les valeurs : le refaire pour chacune multiplierait le
      calcul par le nombre de valeurs.
      LES AVIS NE PRENNENT PAS DE DATE. Un signal qui choisirait la date lue pourrait demander celle de demain, et rien ne
      le dirait. Ici le juge tient l'horloge : au soir k, on ne lit que ce qui est connu au soir k, et on ne signale que
      le soir k ; `SignalNomme` refuse une sortie qui n'est pas la suite des soirs signalés, notée à part. C'est un garde contre
      l'erreur de bonne foi ; la preuve qu'un signal ne lit pas l'avenir reste la coupe de l'épreuve d'arrivée. Exemple réel : Credit
      Suisse relève Sanofi le vendredi 06-01-2006, sans heure ; l'avis est connu le lundi 9 au soir, l'achat est au 10.
    ⑨ CE QUI CLOCHE — ① `une_fois` fait confiance à la clé : elle doit porter tout ce dont le calcul dépend (jour et
      réglages). ② Ce que l'horloge garde, ce sont les AVIS : la série de cours est toujours passée entière au signal, et
      l'épreuve d'arrivée des signaux reste seule à voir qu'il lit un cours de demain. ③ Un module peut encore contourner
      l'horloge exprès : par les attributs cachés, ou en rangeant un avis dans `une_fois`, commun à toutes les valeurs. La
      coupe est faite pour le voir.
    ⑩ EFFET — `une_fois` garde le résultat dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """

    def __init__(self, vue, valeur):
        """Garde la vue et la valeur.

        ① RÔLE — construire.
        ② CONTEXTE D'APPEL — `VueDuMarche.pour`.
        ③ ENTRÉE — `self` · `vue` · `valeur`.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        self._vue, self.valeur = vue, valeur
        self._dates, self._soir, self._journal, self.signaux = None, None, None, []

    def ouvrir(self, serie):
        """Remet l'horloge avant la première séance de la série que le signal va recevoir.

        ① RÔLE — donner à l'horloge les séances mêmes que le signal reçoit.
        ② CONTEXTE D'APPEL — `SignalNomme.__call__`, avant chaque appel de la fonction de signal.
        ③ ENTRÉE — `self` · `serie` : les séances passées au signal.
        ④ CONDITIONS D'ENTRÉE — séances triées.
        ⑤ SORTIE — UNE valeur : le journal du juge, {"avis_lus" : faux, "rangs" : []}, rempli par `avis` et `signaler`.
          [rend: 1]
        ⑥ TRAITEMENT — garder les dates ; vider les signaux ; ouvrir un journal neuf.
        ⑦ UNITÉ — séances.
        ⑧ POURQUOI — c'est le juge qui donne les séances, jamais le module : il pourrait en ajouter une à venir. S'il rouvre
          l'horloge, le journal change, et `SignalNomme` refuse.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — remet l'objet à neuf.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        self._dates, self._soir, self.signaux = [b["date"] for b in serie], None, []
        self._journal = {"avis_lus": False, "rangs": []}
        return self._journal

    def soirs(self):
        """Parcourt les séances de la série dans l'ordre, une seule fois, et tient l'horloge des avis.

        ① RÔLE — faire décider le signal soir après soir.
        ② CONTEXTE D'APPEL — une fonction de signal qui lit les avis.
        ③ ENTRÉE — `self`.
        ④ CONDITIONS D'ENTRÉE — la série est ouverte (`ouvrir`) et n'a pas encore été parcourue.
        ⑤ SORTIE — un générateur : le rang de chaque séance.
          [rend: générateur]
        ⑥ TRAITEMENT — poser le soir, rendre son rang ; à la fin, fermer l'horloge.
        ⑦ UNITÉ — rangs dans la série.
        ⑧ POURQUOI — un second parcours connaîtrait les avis vus au premier.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — avance l'horloge.
        ⑪ TERMINAISON — rend la main ; lève ValueError hors des conditions.
          [sort: non]
        """
        if self._dates is None or self._soir is not None:
            raise ValueError("marche.soirs : les séances se parcourent une seule fois, dans un signal appelé par le juge")
        for k in range(len(self._dates)):
            self._soir = k
            yield k
        self._soir = len(self._dates)

    def _jour_du_soir(self, geste):
        """Rend la date du soir où en est l'horloge, ou refuse.

        ① RÔLE — la seule lecture de l'horloge.
        ② CONTEXTE D'APPEL — `avis`, `signaler`.
        ③ ENTRÉE — `self` · `geste` : le nom de l'appelant.
        ④ CONDITIONS D'ENTRÉE — on est dans une boucle `soirs`.
        ⑤ SORTIE — UNE valeur : AAAA-MM-JJ.
          [rend: 1]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — —
        ⑧ POURQUOI — avant la première séance ou après la dernière, il n'y a pas de soir où décider.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main, ou lève ValueError.
          [sort: non]
        """
        if self._dates is None or self._soir is None or self._soir >= len(self._dates):
            raise ValueError("marche.%s : hors de la boucle « for i in marche.soirs() », aucun soir n'est décidé" % geste)
        return self._dates[self._soir]

    def avis(self, depuis):
        """Rend les avis des banques sur cette valeur, devenus connus entre `depuis` et le soir où en est l'horloge.

        ① RÔLE — la seule lecture des avis par un signal.
        ② CONTEXTE D'APPEL — une fonction de signal, dans sa boucle `soirs`.
        ③ ENTRÉE — `self` · `depuis` : AAAA-MM-JJ, la première séance de connaissance voulue ; « » pour tout le passé.
        ④ CONDITIONS D'ENTRÉE — la fiche demande `DONNEE_DES_AVIS`.
        ⑤ SORTIE — UNE valeur : la liste des avis (des copies, aux colonnes du contrat AVIS_DES_BANQUES), rangés par
          `seance_connue`. Vide si aucun. Exemple : SANOFI, soir du 09-01-2006, depuis le 09-01-2006 → un avis de Credit
          Suisse publié le 06-01-2006.
          [rend: 1]
        ⑥ TRAITEMENT — deux recherches par dichotomie sur `seance_connue`.
        ⑦ UNITÉ — séances.
        ⑧ POURQUOI — `depuis` peut être n'importe quel jour : la fin, elle, est toujours le soir de l'horloge.
        ⑨ CE QUI CLOCHE — une liste vide ne dit pas qu'aucune banque n'a parlé, mais qu'aucun avis n'a été trouvé.
        ⑩ EFFET — note que le signal a lu des avis : `SignalNomme` contrôle alors ses signaux.
        ⑪ TERMINAISON — rend la main, ou lève ValueError.
          [sort: non]
        """
        import bisect
        if self._vue.avis_connus is None:
            raise ValueError("marche.avis : la fiche ne demande pas « %s » (case donnees_demandees)" % DONNEE_DES_AVIS)
        soir = self._jour_du_soir("avis")
        self._journal["avis_lus"] = True
        dates, lignes = self._vue.avis_connus.get(self.valeur, ([], []))
        return [dict(r) for r in lignes[bisect.bisect_left(dates, depuis):bisect.bisect_right(dates, soir)]]

    def signaler(self, **details):
        """Signale un achat au soir où en est l'horloge.

        ① RÔLE — la seule façon de signaler pour un signal qui lit les avis.
        ② CONTEXTE D'APPEL — une fonction de signal, dans sa boucle `soirs`.
        ③ ENTRÉE — `self` · `details` : ce que le signal veut dire de sa décision, facultatif.
        ④ CONDITIONS D'ENTRÉE — un seul signal par soir : `forme_du_signal` refuse un doublon.
        ⑤ SORTIE — aucune valeur ; `signaux` reçoit {"i": rang du soir, …}.
          [rend: rien]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — rang dans la série.
        ⑧ POURQUOI — on ne choisit pas le soir. Le rang est noté deux fois : dans `signaux`, que le module tient et peut changer,
          et dans le journal du juge, auquel la sortie est comparée.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — complète `signaux` et le journal.
        ⑪ TERMINAISON — rend la main, ou lève ValueError.
          [sort: non]
        """
        self._jour_du_soir("signaler")
        self._journal["rangs"].append(self._soir)
        self.signaux.append(dict(details, i=self._soir))

    def membres(self, jour, seances):
        """Rend les séances des membres de l'indice jusqu'à `jour` : `VueDuMarche.membres`.

        ① RÔLE — transmettre.
        ② CONTEXTE D'APPEL — un signal qui classe.
        ③ ENTRÉE — `self` · `jour` · `seances`.
        ④ CONDITIONS D'ENTRÉE — celles de la vue.
        ⑤ SORTIE — UNE valeur, celle de la vue.
          [rend: 1]
        ⑥ TRAITEMENT — —
        ⑦ UNITÉ — séances.
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — celle de la vue.
          [sort: non]
        """
        return self._vue.membres(jour, seances)

    def une_fois(self, cle, calcul):
        """Rend `calcul()`, fait une seule fois par vue pour cette clé.

        ① RÔLE — ne pas refaire un classement déjà fait.
        ② CONTEXTE D'APPEL — un signal qui classe.
        ③ ENTRÉE — `self` ·
        `cle` : un tuple · `calcul` : une fonction sans argument.
        ④ CONDITIONS D'ENTRÉE — la clé dit tout ce dont le
        calcul dépend.
        ⑤ SORTIE — UNE valeur : le résultat.
          [rend: 1]
        ⑥ TRAITEMENT — lire la mémoire de la vue, sinon calculer et garder.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — voir la classe.
        ⑨ CE QUI CLOCHE — voir la classe.
        ⑩ EFFET — écrit dans la mémoire de la vue.
        ⑪ TERMINAISON — celle du calcul.
          [sort: non]
        """
        if cle not in self._vue._faits:
            self._vue._faits[cle] = calcul()
        return self._vue._faits[cle]


class SignalNomme:
    """Le signal d'une fiche, prêt à jouer : la fonction nommée par la fiche, avec ses réglages.

    ① RÔLE — Porter, en un seul objet, ce que la fiche a nommé : la fonction qui rend les séances d'achat, ses
      réglages, le module d'où elle vient et la déclaration lue. `jouer` n'accepte que cet objet : un module passé à
      sa place, ou une fonction prise ailleurs, est refusé.
    ② CONTEXTE D'APPEL — Construit par `signal_de_la_fiche`, et par les épreuves qui fabriquent un signal (tests/).
      Appelé par `jouer`, une fois par morceau de série de chaque valeur de l'univers.
    ③ ENTRÉE — `fonction` : la fonction de signal · `reglages` : un dictionnaire d'arguments nommés, vide si aucun ·
      `declaration` : le texte qui dit d'où vient le signal, affiché par le juge · `module` : le module chargé, ou None ·
      `chemin` : le chemin du module tel que la fiche l'écrit, relatif à la racine, ou None · `racine` : la racine du
      dépôt d'où vient le signal, ou None ; `jouer` y lit les avis des banques d'une fiche qui les demande.
    ④ CONDITIONS D'ENTRÉE — `fonction` est appelable ; `reglages` est un dictionnaire.
    ⑤ SORTIE — L'appel rend UNE valeur : ce que rend la fonction nommée, la liste des {"i": rang} des séances
      signalées.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `fonction(serie, **reglages)`.
    ⑦ UNITÉ — Le rang `i` est un indice dans la série passée.
    ⑧ POURQUOI — Un objet à part, et non la fonction nue, pour que `jouer` puisse REFUSER ce qui n'est pas passé par
      la lecture de la fiche (A-542 : plus aucun repli silencieux), et pour que le juge puisse AFFICHER quel signal il
      joue.
    ⑨ CE QUI CLOCHE — Une épreuve peut construire cet objet à la main avec n'importe quelle fonction : le refus de
      `jouer` protège les programmes, pas une main qui contournerait exprès la fiche.
    ⑩ EFFET — Ce que fait la fonction nommée ; aucun par lui-même.
    ⑪ TERMINAISON — Rend la main, sauf si la fonction nommée ne revient pas : c'est du code de module, dont rien ne
      borne le temps.
      [sort: non]
    """

    def __init__(self, fonction, reglages, declaration, module=None, chemin=None, racine=None):
        """Range la fonction, ses réglages et leur provenance.

        ① RÔLE — Construire le signal, en refusant ce qui ne pourrait pas jouer.
        ② CONTEXTE D'APPEL — `signal_de_la_fiche` ; les épreuves qui fabriquent un signal.
        ③ ENTRÉE — `self` : l'objet construit · `fonction`, `reglages`, `declaration`, `module`, `chemin`, `racine` : voir ③ de
          la classe.
        ④ CONDITIONS D'ENTRÉE — `fonction` appelable ; `reglages` dictionnaire.
        ⑤ SORTIE — Aucune valeur (constructeur).
          [rend: rien]
        ⑥ TRAITEMENT — ① refuser une fonction non appelable ou des réglages qui ne sont pas un dictionnaire ·
          ② ranger les six attributs, les réglages copiés.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Les réglages sont copiés : la fiche qui les a fournis peut changer ensuite sans changer le signal.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun hors de l'objet.
        ⑪ TERMINAISON — Rend la main, ou lève TypeError.
          [sort: non]
        """
        if not callable(fonction):
            raise TypeError("SignalNomme : la fonction de signal n'est pas appelable (%r)" % (fonction,))
        if not isinstance(reglages, dict):
            raise TypeError("SignalNomme : les reglages doivent etre un dictionnaire (%r)" % (reglages,))
        self.fonction, self.reglages, self.declaration, self.module = fonction, dict(reglages), declaration, module
        self.chemin, self.racine = chemin, racine

    def __call__(self, serie, marche=None):
        """Rend les séances d'achat de la série, après avoir contrôlé la FORME de la sortie.

        ① RÔLE — Appliquer le signal à une série, et refuser — avant que `jouer` ne s'en serve — une sortie mal
          formée (point 8 du plan du juge, 31-10-2026).
        ② CONTEXTE D'APPEL — `jouer`, une fois par morceau de série de chaque valeur (donc pour le juge, son
          calibrage, son voisinage, la moulinette et le juge à 8 critères) ; l'épreuve d'arrivée des signaux
          (`tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py`), sur des séries coupées.
        ③ ENTRÉE — `self` : le signal (fonction et réglages) · `serie` : les séances d'UNE valeur, triées par date ·
          `marche` : un `MarcheVuParUneValeur` pour une fiche qui demande `DONNEE_DES_AUTRES`, sinon None.
        ④ CONDITIONS D'ENTRÉE — Celles de la fonction nommée.
        ⑤ SORTIE — UNE valeur : la liste des {"i": rang} rendue par la fonction nommée, inchangée.
          [rend: 1]
        ⑥ TRAITEMENT — ⓪ avec un marché, remettre son horloge sur cette série (`ouvrir`) · ① appeler la fonction
          (`_appeler`) · ② refuser une sortie mal formée (`forme_du_signal`), et, si le signal a lu des avis, une sortie
          qui n'est pas la suite des soirs signalés, d'après le journal du juge et non `marche.signaux` · ③ rendre la sortie.
        ⑦ UNITÉ — Rangs dans `serie`.
        ⑧ POURQUOI — `jouer` prend `s[i]` sans rien vérifier : un rang négatif achète à une autre date, en silence
          (audit du code, D2). Le contrôle de la forme vit ICI parce que tout signal joué passe par cet objet (A-542) :
          un seul endroit pour les trois programmes, et son coût suit le nombre de signaux.
          LE CONTRÔLE « LE SIGNAL NE VOIT PAS L'AVENIR » N'EST PLUS ICI (décision de Jean-Luc du 31-10-2026 à 21h15,
          ses mots : « Ok, je ne comprends pas très bien, mais je te fais confiance. Donc fais le 1 »). Il tournait à
          chaque jugement : réduit pour rester léger à 5 + 5 dates tirées par série, il ne prouvait presque rien (une
          fuite rare passait, relecteur de la version B) et il faisait passer l'épreuve du juge par le lecteur de
          593 s à 977 s sur une machine seule. Il se fait désormais UNE FOIS par signal, sur TOUTES les dates d'une
          fenêtre fixe, hors du juge : `tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py`.
        ⑨ CE QUI CLOCHE — ① Le juge ne contrôle pas l'avenir : un module ajouté puis jugé avant la prochaine
          vérification de version n'a pas été éprouvé (BACKLOG : un visa par empreinte du module). ② La sortie n'est
          pas recopiée : la fonction pourrait la modifier ensuite (aucune ne le fait).
        ⑩ EFFET — Celui de la fonction nommée ; aucun par lui-même.
        ⑪ TERMINAISON — Rend la main ; lève `SignalRefuse` (motif nommé) ; un appel de la fonction nommée peut ne
          pas revenir : du code de module, non borné.
          [sort: non]
        """
        if marche is not None:
            journal = marche.ouvrir(serie)
        resultat = self._appeler(serie, marche)
        motif = forme_du_signal(resultat, len(serie))
        if not motif and marche is not None and (marche._journal is not journal or (
                journal["avis_lus"] and [x["i"] for x in resultat] != journal["rangs"])):
            motif = "il lit des avis de banques et rend des séances qu'il n'a pas signalées le soir même (marche.signaler)"
        if motif:
            raise SignalRefuse("NON JUGEABLE — la sortie du signal %s est mal formée : %s" % (self.declaration, motif))
        return resultat

    def _appeler(self, serie, marche=None):
        """Appelle la fonction nommée avec les réglages de la fiche, sans contrôle.

        ① RÔLE — Le seul appel de la fonction de signal.
        ② CONTEXTE D'APPEL — `__call__`.
        ③ ENTRÉE — `self` : le signal (fonction et réglages) · `serie` : des séances triées par date · `marche` : voir
          `__call__`.
        ④ CONDITIONS D'ENTRÉE — Celles de la fonction nommée.
        ⑤ SORTIE — UNE valeur : ce que rend la fonction nommée.
          [rend: 1]
        ⑥ TRAITEMENT — `fonction(serie, **reglages)` ; avec un marché, `fonction(serie, marche=marche, **reglages)`.
        ⑦ UNITÉ — Rangs dans `serie`.
        ⑧ POURQUOI — Les réglages de la fiche arrivent à la fonction sans que `jouer` les connaisse.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Celui de la fonction nommée.
        ⑪ TERMINAISON — Celle de la fonction nommée : du code de module, non borné.
          [sort: non]
        """
        if marche is None:
            return self.fonction(serie, **self.reglages)
        return self.fonction(serie, marche=marche, **self.reglages)


def declaration_du_signal(fiche):
    """Rend les trois cases du signal d'une fiche, en texte : LA SEULE lecture des colonnes du signal (A-542, R-708).

    ① RÔLE — Lire, une seule fois pour tout le juge, ce que la fiche déclare de son signal : les cases
      `module_signal`, `fonction_signal` et `reglages_signal`, chacune par SON NOM.
    ② CONTEXTE D'APPEL — `manques_du_signal` (une fois par fiche, depuis `porte_0` et `signal_de_la_fiche`),
      `signal_de_la_fiche` (une fois par fiche jouée), `forme_du_module` et `lecture_de_jeu` (une fois par ligne lue
      pour compter k).
    ③ ENTRÉE — `fiche` : la fiche reçue (ligne du registre des stratégies, fiche construite, ou `_FicheLue`).
    ④ CONDITIONS D'ENTRÉE — `fiche` a une méthode `get`. Une case absente, ou vide, vaut le texte vide.
    ⑤ SORTIE — TROIS valeurs, trois textes sans blancs de bord : le module, la fonction, le texte des réglages, NON
      décodé. Exemple réel : C5-EI-PARAMS, ligne 70 du registre → (« programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py »,
      « signaux_c5etendu10 », « ») ; C5-EI, ligne 6, sans signal → (« », « », « »).
      [rend: 3]
    ⑥ TRAITEMENT — ① lire `fiche.get("module_signal")`, `fiche.get("fonction_signal")`, `fiche.get("reglages_signal")`
      sur la fiche REÇUE · ② une case absente ou vide devient « » · ③ mettre en texte et retirer les blancs de bord ·
      ④ rendre les trois, sans rien juger.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 05-11-2026, 17h33-17h38 (lot S_kk, avant le tour 2) : la « lecture unique » du
      signal comptait déjà DEUX lecteurs (`manques_du_signal` et `signal_de_la_fiche`), et le compte de k en ajoutait
      deux autres (`forme_du_module`, `lecture_de_jeu`) ; deux implémentations d'une même chose divergent toujours
      (R-708). Elle NE DÉCODE PAS le JSON et ne lève pas : `manques_du_signal` doit pouvoir DIRE « réglages
      illisibles » sans exception ; le décodage reste à `reglages_du_texte`. Elle lit la fiche REÇUE, jamais une
      copie : `lecture_de_jeu` passe une `_FicheLue` à `porte_0`, qui retient les cases lues ; une copie ferait perdre
      les cases du signal aux lignes refusées, et deux lignes refusées aux signaux différents compteraient pour une
      seule version. Chaque case est lue par son nom écrit en clair, et non par une boucle sur `COLONNES_DU_SIGNAL` :
      l'épreuve E7 du signal nommé cherche ces noms, et rougit si elle ne les trouve pas ici (sabotage S12).
    ⑨ CE QUI CLOCHE — Elle ne dit rien de la validité : un chemin hors de la racine, une fonction illisible ou un
      JSON faux sont rendus tels quels ; c'est `manques_du_signal` et `signal_de_la_fiche` qui jugent.
    ⑩ EFFET — Aucun, sinon celui du `get` de la fiche reçue (une `_FicheLue` note la case lue).
    ⑪ TERMINAISON — Rend toujours la main ; aucun de ses appels ne peut ne pas revenir.
      [sort: non]
    """
    module = str(fiche.get("module_signal") or "").strip()
    fonction = str(fiche.get("fonction_signal") or "").strip()
    reglages = str(fiche.get("reglages_signal") or "").strip()
    return module, fonction, reglages


def manques_du_signal(fiche):
    """Dit ce qui manque, ou est illisible, dans la déclaration du signal d'une fiche.

    ① RÔLE — La seule écriture de la règle « une fiche nomme son signal » : `porte_0` en tire ses refus, et
      `signal_de_la_fiche` refuse sur la même liste. Une fiche qui ne nomme pas son module et sa fonction est refusée,
      jamais complétée par un défaut.
    ② CONTEXTE D'APPEL — `porte_0`, une fois par fiche ; `signal_de_la_fiche`, à son entrée.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs (ligne du registre des stratégies, ou fiche construite).
    ④ CONDITIONS D'ENTRÉE — Aucune : une colonne absente vaut vide.
    ⑤ SORTIE — UNE valeur : la liste des manques, en texte, VIDE si la déclaration est complète et lisible. Exemple
      réel : une ligne du registre sans signal rend ["module_signal (aucun signal nommé)",
      "fonction_signal (aucun signal nommé)"].
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ lire les trois cases par `declaration_du_signal` (la seule lecture des colonnes du signal,
      superviseur R-759 du 05-11-2026, 17h33-17h38) · ① `module_signal` vide → manque ; sinon il doit être un chemin
      relatif sous la racine, sans « .. », finissant par « .py » · ② `fonction_signal` vide → manque ; sinon un nom
      Python · ③ `reglages_signal` vide, ou un objet JSON dont les clés sont des noms Python.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-542 : le signal C5 était imposé à toute fiche par défaut. Un défaut qui choisit le signal à la
      place de la fiche fait juger une stratégie sur une autre, sans que rien ne le dise. Le chemin est EXACT, et non
      un motif : un motif prend le premier fichier qui répond, y compris un compilé du cache ou une archive (⑨ de
      `trouver`).
    ⑨ CE QUI CLOCHE — Elle ne vérifie pas que le module existe ni que la fonction y est : elle n'a pas la racine.
      C'est `signal_de_la_fiche` qui le fait, et le juge l'appelle dès la porte 0.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    manq = []
    module, fonction, reglages = declaration_du_signal(fiche)
    if module.lower() in VIDE:
        manq.append("module_signal (aucun signal nommé)")
    elif (os.path.isabs(module) or "\\" in module or ".." in module.split("/")
          or not module.endswith(".py")):
        manq.append("module_signal illisible : lu %r, attendu un chemin relatif à la racine finissant par .py" % module)
    if fonction.lower() in VIDE:
        manq.append("fonction_signal (aucun signal nommé)")
    elif not fonction.isidentifier():
        manq.append("fonction_signal illisible : lu %r, attendu un nom de fonction" % fonction)
    if reglages.lower() not in VIDE:
        try:
            r = reglages_du_texte(reglages)
        except ValueError as e:
            manq.append("reglages_signal illisible : lu %r (%s)" % (reglages, e))
        else:
            if not isinstance(r, dict) or not all(isinstance(k, str) and k.isidentifier() for k in r):
                manq.append("reglages_signal illisible : lu %r, attendu un objet JSON {\"nom\": valeur}" % reglages)
    return manq


# LA LIGNE QUI DÉCLARE UN MODULE DE SIGNAL (superviseur R-759 du 31-10-2026, voie D) : une ligne de la docstring du
# module qui S'OUVRE par « <STATUT> · module de signal · », le statut en majuscules (« DÉCIDÉ », « EN ESSAI »). Elle doit
# OUVRIR la ligne : une recherche large rendait 13 rôles dont 11 faux (claude_FABRIQUER_LE_PILOTE.py, vers la ligne 2105).
DECLARATION_DE_SIGNAL = re.compile(r"^[A-ZÀ-Ý][A-ZÀ-Ý ]* · module de signal · ")


def declaration_de_signal(chemin):
    """Lit, SANS L'EXÉCUTER, si un fichier Python se déclare module de signal.

    ① RÔLE — Dire si le fichier qu'une fiche nomme est un module de signal, avant que le juge ne l'exécute.
    ② CONTEXTE D'APPEL — `signal_de_la_fiche`, une fois par chemin et par processus, avant `charger_module`.
    ③ ENTRÉE — `chemin` : le chemin réel du fichier, sous la racine.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe (vérifié par l'appelant).
    ⑤ SORTIE — DEUX valeurs : la ligne qui déclare (ou None) ; le motif du refus (ou None). Exemple réel : le module
      C5 rend (« DÉCIDÉ · module de signal · Rôle : … », None) ; `programmes/audit_ecosysteme.py` rend
      (None, « ne se déclare pas « module de signal » (il n'est pas exécuté) »).
      [rend: 2]
    ⑥ TRAITEMENT — ① lire les octets et construire l'arbre syntaxique (`ast.parse`) ; un fichier illisible comme du
      Python est refusé · ② prendre la docstring du module · ③ chercher une ligne qui S'OUVRE par
      `DECLARATION_DE_SIGNAL` · ④ sinon, refuser.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge exécute le fichier que la fiche nomme. Mesuré par le superviseur R-759 le 31-10-2026 : une fiche
      qui nommait par erreur `programmes/audit_ecosysteme.py` faisait tourner le radar complet DANS le juge (environ
      240 lignes d'audit versées au rapport, 8,8 s de calcul), sans aucune exception, puis code 0 ; rattraper l'erreur
      ne voit rien quand le fichier ne lève pas. Deux programmes du dépôt écrivent un fichier à leur chargement.
      L'arbre syntaxique se lit sans rien exécuter (0,2 à 3,3 ms par module). Une liste blanche a été écartée : c'est
      une énumération, qu'un renommage ferait changer d'avis.
    ⑨ CE QUI CLOCHE — ① C'est une déclaration, pas une preuve : un fichier qui se déclare à tort est exécuté (le filet
      de `signal_de_la_fiche` rattrape alors son erreur ou son `sys.exit`, pas ses effets). ② Seule la docstring du
      MODULE compte, pas un commentaire.
    ⑩ EFFET — LIT le fichier ; ne l'exécute pas.
    ⑪ TERMINAISON — Rend toujours la main ; une erreur de lecture du fichier (droits) lèverait OSError.
      [sort: non]
    """
    try:
        arbre = ast.parse(open(chemin, "rb").read(), chemin)
    except (SyntaxError, ValueError) as _e_syntaxe:      # ValueError : octets nuls dans le source
        return None, "n'est pas du Python lisible : %s : %s" % (type(_e_syntaxe).__name__, _e_syntaxe)
    for ligne in (ast.get_docstring(arbre) or "").splitlines():
        if DECLARATION_DE_SIGNAL.match(ligne.strip()):
            return ligne.strip(), None
    return None, "ne se déclare pas « module de signal » (il n'est pas exécuté)"


def signal_de_la_fiche(base, fiche):
    """Rend le signal que la fiche nomme : la SEULE traduction des colonnes du signal en signal jouable (A-542, R-708).

    ① RÔLE — Traduire la déclaration de la fiche (`module_signal`, `fonction_signal`, `reglages_signal`) en un signal
      prêt à jouer. Les trois cases sont LUES par `declaration_du_signal`, la seule lecture (superviseur R-759 du
      05-11-2026, 17h33-17h38) ; dans le juge, la moulinette et le juge à 8 critères, aucun programme ne les lit
      ailleurs et aucun ne choisit un signal à la place de la fiche. HORS DE CE PÉRIMÈTRE : le programme du soir
      `programmes/DETECTER_LES_SIGNAUX_GITHUB.py` calcule toujours le signal C5 par son chemin écrit en dur, quelle
      que soit la fiche (A-542 ③, à faire).
    ② CONTEXTE D'APPEL — Trois programmes, et eux seuls : `main` et `calibrer` de ce juge ; `jouer_une` dans `main`
      de `programmes/JOUER_LES_VERSIONS.py` (la moulinette), une fois par version ; `_juger_une` de
      `programmes/JUGER_SUR_8_CRITERES.py`, une fois.
    ③ ENTRÉE — `base` : la racine du dépôt · `fiche` : un dictionnaire de champs portant les trois colonnes.
    ④ CONDITIONS D'ENTRÉE — Aucune : tout manque, et tout module qui ne se déclare pas module de signal ou ne se charge
      pas, est refusé par une ValueError qui dit pourquoi.
    ⑤ SORTIE — UNE valeur : un `SignalNomme`. Exemple réel : la fiche C5E10-QA-V1 rend la fonction
      `signaux_c5etendu10` de `programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py`, sans réglages.
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser si `manques_du_signal` trouve un manque ; sinon lire les trois cases par
      `declaration_du_signal` et décoder les réglages par `reglages_du_texte` · ② refuser un chemin qui sort de la racine
      ou qui n'est pas un fichier · ③ au premier appel pour ce chemin, lire SANS L'EXÉCUTER si le fichier se déclare
      module de signal (`declaration_de_signal`) et le refuser sinon ; puis le charger (`charger_module`), toute erreur
      du chargement, `SystemExit` compris, devenant un refus « ne se charge pas » · ④ refuser une
      fonction absente ou non appelable · ⑤ refuser des réglages que la signature de la fonction n'accepte pas, et une
      fonction qui n'attend pas `marche` quand la fiche demande `DONNEE_DES_AUTRES` (ou l'inverse) ·
      ⑥ rendre le signal.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une seule rédaction de cette lecture : le 30-10-2026, le même défaut (le signal C5 imposé) vivait à
      quatre endroits de trois programmes. Les réglages se confrontent à la signature AVANT de jouer, mais
      `inspect.signature(...).bind` ne vérifie que leurs NOMS (un réglage oublié ou en trop est refusé ici) ; une
      mauvaise VALEUR (graine « 7 » en texte, proportion 5) n'est vue qu'au jeu, où la fonction de signal lève : le
      juge met alors la fiche « EN ÉCHEC » et juge les suivantes (superviseur R-759 du 31-10-2026 : un essai à vide
      de la fonction a été écarté, il ne prouve pas qu'un réglage est valide).
      LE MODULE SE DÉCLARE AVANT D'ÊTRE EXÉCUTÉ (superviseur R-759, tour 3, 31-10-2026) : une fiche qui nommait par erreur
      `programmes/audit_ecosysteme.py` faisait tourner le radar complet dans le juge, sans exception, code 0 (voir
      `declaration_de_signal`, ⑧). LE FILET reste derrière, pour un module déclaré mais cassé : relecture du tour 2,
      une erreur de syntaxe, un import absent ou une exception au chargement arrêtaient le juge avant toute fiche, et
      un `sys.exit(0)` le faisait sortir avec 0.
    ⑨ CE QUI CLOCHE — ① Le module est gardé en mémoire par chemin : modifié pendant un même lancement, il ne serait
      pas relu. ② Charger un module DÉCLARÉ exécute son code (⑨ ① de `charger_module`) : ses effets au chargement
      ne sont pas empêchés, seuls son erreur et son `sys.exit` sont rattrapés ; un fichier NON déclaré n'est jamais
      exécuté. ③ Le chemin est exact : renommer un
      module oblige à réécrire ses fiches — voulu, un renommage devient visible au lieu d'être deviné.
    ⑩ EFFET — LIT le module nommé ; l'EXÉCUTE à son premier appel pour ce chemin, s'il se déclare module de signal.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError avec le motif du refus, y compris quand le chargement lève ou
      appelle `sys.exit` (rattrapés). `KeyboardInterrupt` n'est pas rattrapé. Un module dont le chargement ne revient
      pas (boucle) bloque l'appel.
      [sort: non]
    """
    ident = fiche.get("id") or "(sans identifiant)"
    manq = manques_du_signal(fiche)
    if manq:
        raise ValueError("fiche %s : signal refusé — %s" % (ident, " ; ".join(manq)))
    module, fonction, texte = declaration_du_signal(fiche)
    reglages = reglages_du_texte(texte)
    racine = os.path.realpath(base)
    chemin = os.path.realpath(os.path.join(racine, module))
    if os.path.commonpath([racine, chemin]) != racine:
        raise ValueError("fiche %s : signal refusé — module_signal %r sort de la racine" % (ident, module))
    if not os.path.isfile(chemin):
        raise ValueError("fiche %s : signal refusé — module_signal %r introuvable sous la racine" % (ident, module))
    mod = _MODULES_DE_SIGNAL.get(chemin)
    if mod is None:
        # LE FICHIER SE DÉCLARE AVANT D'ÊTRE EXÉCUTÉ, puis LE FILET (superviseur R-759, tour 3, 31-10-2026)
        _ligne, _refus = declaration_de_signal(chemin)
        if _refus:
            raise ValueError("fiche %s : signal refusé — le module %s %s" % (ident, module, _refus))
        try:
            mod = charger_module(chemin, "signal_" + hashlib.sha256(chemin.encode("utf-8")).hexdigest()[:12])
        except (Exception, SystemExit) as _e_charge:
            raise ValueError("fiche %s : signal refusé — le module %s ne se charge pas : %s : %s"
                             % (ident, module, type(_e_charge).__name__, _e_charge))
        _MODULES_DE_SIGNAL[chemin] = mod
    fn = getattr(mod, fonction, None)
    if not callable(fn):
        raise ValueError("fiche %s : signal refusé — le module %s n'expose pas la fonction %r" % (ident, module, fonction))
    import inspect
    try:
        # un signal qui classe reçoit en plus `marche` : la fiche le demande ET la fonction l'attend, ou c'est un refus
        _plus = {"marche": None} if demande_les_autres(fiche) else {}
        inspect.signature(fn).bind(None, **_plus, **reglages)
    except TypeError as e:
        raise ValueError("fiche %s : signal refusé — les réglages %s ne s'appliquent pas à %s : %s"
                         % (ident, texte or "{}", fonction, e))
    return SignalNomme(fn, reglages, "%s · %s · réglages %s" % (module, fonction, texte or "aucun"), mod, module, racine)


class SignalRefuse(ValueError):
    """Le refus nommé d'un signal au moment de le jouer : sortie mal formée (point 8).

    ① RÔLE — Distinguer un REFUS (la fiche n'est pas jugeable, le motif est nommé) d'une PANNE (« EN ÉCHEC »).
    ② CONTEXTE D'APPEL — Levé par `SignalNomme.__call__` ; rattrapé par `main` (fiche « REFUSÉE AU JEU »), et par les
      appelants de `jouer` comme toute ValueError.
    ③ ENTRÉE — Le motif, en texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune (exception). [rend: 0]
    ⑥ TRAITEMENT — Celui de ValueError.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sous-classe de ValueError : la moulinette et le juge à 8 critères, qui rattrapent déjà les erreurs
      de `jouer`, n'ont rien à changer pour ne pas jouer la fiche.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — — [sort: non]
    """


def forme_du_signal(resultat, longueur):
    """Dit si ce que rend une fonction de signal a la forme que `jouer` attend.

    ① RÔLE — Refuser, avant de jouer, une sortie que `jouer` lirait de travers sans rien dire.
    ② CONTEXTE D'APPEL — `SignalNomme.__call__`, à chaque appel : par `jouer` (série entière ou morceau), et par
      l'épreuve d'arrivée des signaux (séries coupées).
    ③ ENTRÉE — `resultat` : ce qu'a rendu la fonction de signal · `longueur` : le nombre de séances de la série passée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None si la forme est bonne, sinon le motif en texte. Exemple : le signal C5 rend une liste
      de {"i": rang, "cci": …, "cmf": …} aux rangs croissants : None.
      [rend: 1]
    ⑥ TRAITEMENT — Exiger ① une liste · ② de dictionnaires portant « i » · ③ un « i » ENTIER au sens de
      `numbers.Integral` (un entier de Python, ou un entier de numpy comme `np.int64`), qui n'est pas un booléen ·
      ④ compris entre 0 et longueur − 1 · ⑤ strictement croissant (ni recul, ni doublon).
    ⑦ UNITÉ — Rangs dans la série passée.
    ⑧ POURQUOI — `jouer` lit `s[i]` : un rang négatif prend une séance comptée depuis la fin (une autre date, en
      silence) ; un booléen vaut 0 ou 1 ; un doublon achète deux fois le même jour. Point 8 du plan du juge.
      Les entiers de numpy sont acceptés depuis le 31-10-2026 (relecteur de la version B, défaut D8) : un module
      honnête qui calcule ses rangs avec numpy était refusé « mal formé », alors que `s[i]` les lit sans erreur. Un
      flottant, même entier (« 1.0 »), reste refusé : `s[1.0]` lève.
    ⑨ CE QUI CLOCHE — ① Les autres clés des dictionnaires (cci, cmf…) ne sont pas regardées : `jouer` ne les lit pas.
      ② Un type d'entier inscrit à la main comme `numbers.Integral` sans savoir servir d'indice serait accepté ici,
      puis ferait lever `jouer` (fiche « EN ÉCHEC »). Aucun module ne le fait.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not isinstance(resultat, list):
        return "rend %s au lieu d'une liste" % type(resultat).__name__
    precedent = -1
    for k, sg in enumerate(resultat):
        if not isinstance(sg, dict) or "i" not in sg:
            return "l'élément %d n'est pas un dictionnaire portant « i » : %r" % (k, sg)
        i = sg["i"]
        if isinstance(i, bool) or not isinstance(i, numbers.Integral):
            return "l'élément %d porte un rang %r qui n'est pas un entier" % (k, i)
        if not 0 <= i < longueur:
            return "l'élément %d porte le rang %d, hors de la série (0 à %d)" % (k, i, longueur - 1)
        if i <= precedent:
            return "l'élément %d porte le rang %d après le rang %d : rangs non croissants ou en double" % (k, i, precedent)
        precedent = i
    return None


# LES DEUX CASES DE LA FICHE QUE LE JUGE SAIT JOUER (points 5 et 9 du plan du juge, 31-10-2026) — listes FERMÉES.
# Le moment d'achat : l'ouverture de la séance qui suit le signal (`jouer_une_entree`) ; ou, depuis le 27-12-2026 (A-1666), « prix
# fixé 5 % sous la clôture », qui porte un nombre et se lit donc par `COMMUN.lire_achat_a_prix_fixe` (`moment_d_achat`). La clé est
# la case écrite en majuscules, sans espace ni souligné ; « DÉFAUT » est le mot que la fiche écrit pour le
# comportement habituel (synthèse du chemin d'une stratégie : « une case vide est refusée »).
ENTREES_JOUABLES = {"OPENJ+1": "ouverture du lendemain", "DÉFAUT": "ouverture du lendemain"}
# Les données fournies au programme de signal : la série des cours de LA valeur (`jouer` lui passe `cours[valeur]`) ; et,
# depuis le 22-12-2026 (C-35), les cours de toutes les valeurs de l'indice, lus par une `VueDuMarche` qui s'arrête au
# jour demandé ; et, depuis le 24-12-2026 (A-1647), les avis des banques, chacun connu à sa vraie séance, lus par la même
# vue. « Avis des banques » n'est PAS le consensus : c'est l'avis daté d'UNE banque, jamais une moyenne d'analystes (R-207).
# Chaque donnée ajoutée (indice, dates de résultats, consensus) sera un lot à part.
DONNEE_DES_AUTRES = "cours de toutes les valeurs"
DONNEE_DES_AVIS = "avis des banques"
DONNEES_FOURNIES = ("cours", DONNEE_DES_AUTRES, DONNEE_DES_AVIS)

# Les avis déjà lus, par (racine, dernière séance, état du fichier) : la moulinette joue des milliers de versions.
_AVIS_LUS = {}


def avis_pour_le_signal(racine, jusqu_a, mnemo):
    """Rend les avis des banques connus à une séance, rangés sous les clés de valeurs du juge.

    ① RÔLE — Le seul passage entre la table des avis et un signal.
    ② CONTEXTE D'APPEL — `jouer`, pour une fiche qui demande `DONNEE_DES_AVIS` ; les épreuves.
    ③ ENTRÉE — `racine` : celle du signal (`SignalNomme.racine`) · `jusqu_a` : la dernière séance des cours joués ·
      `mnemo` : la table des mnémoniques du juge.
    ④ CONDITIONS D'ENTRÉE — Celles de `LIRE_LES_AVIS_DES_BANQUES.lire_les_avis` ; `racine` connue.
    ⑤ SORTIE — UNE valeur : {clé de valeur : (liste des `seance_connue`, liste des avis dans le même ordre)}.
      [rend: 1]
    ⑥ TRAITEMENT — lire par le lecteur unique, borné à `jusqu_a` ; traduire chaque mnémonique comme `valeurs_jouees`.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — La borne est la fin des cours reçus : des cours coupés (années de réglage) coupent aussi les avis. La borne
      fine, soir par soir, est tenue par `MarcheVuParUneValeur.avis`. L'import est ici : une stratégie qui ne demande pas
      d'avis ne charge rien.
    ⑨ CE QUI CLOCHE — La table s'arrête à son dernier relevé (octobre 2026) : des cours plus récents trouvent un silence.
    ⑩ EFFET — Lit la table, le carnet et le calendrier ; garde le résultat en mémoire.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError, OSError ou le refus du carnet.
      [sort: non]
    """
    import LIRE_LES_AVIS_DES_BANQUES as AVIS
    if racine is None:
        raise ValueError("avis des banques : le signal ne dit pas de quel dépôt il vient (SignalNomme sans racine)")
    etat = os.stat(os.path.join(racine, AVIS.TABLE))
    cle = (os.path.realpath(racine), jusqu_a, etat.st_mtime_ns, etat.st_size)
    if cle not in _AVIS_LUS:
        par_mnemo = AVIS.lire_les_avis(racine, jusqu_a)
        _AVIS_LUS[cle] = {m: par_mnemo[m] for m in sorted(par_mnemo)}
    par_valeur = {}
    for m, avis in _AVIS_LUS[cle].items():
        par_valeur.setdefault(mnemo.get(m, cle_valeur(m)), []).extend(avis)
    for avis in par_valeur.values():
        avis.sort(key=lambda r: r["seance_connue"])
    return {v: ([r["seance_connue"] for r in avis], avis) for v, avis in par_valeur.items()}


def demande_les_avis(fiche):
    """Dit si une fiche demande les avis des banques.

    ① RÔLE — La seule lecture de cette question.
    ② CONTEXTE D'APPEL — `manques_du_jeu` et `jouer`.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs.
    ④ CONDITIONS D'ENTRÉE — Aucune : case absente ou vide → faux.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — `DONNEE_DES_AVIS` est dans `donnees_du_texte` de la case `donnees_demandees`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux lecteurs, une règle (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return DONNEE_DES_AVIS in donnees_du_texte(fiche.get("donnees_demandees") or "")


def demande_les_autres(fiche):
    """Dit si une fiche demande les cours de toutes les valeurs.

    ① RÔLE — La seule lecture de cette question.
    ② CONTEXTE D'APPEL — `signal_de_la_fiche` et `jouer`, une fois par fiche.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs.
    ④ CONDITIONS D'ENTRÉE — Aucune : case absente ou vide → faux.
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — `DONNEE_DES_AUTRES` est dans `donnees_du_texte` de la case `donnees_demandees`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux lecteurs, une règle (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return DONNEE_DES_AUTRES in donnees_du_texte(fiche.get("donnees_demandees") or "")


def manques_du_jeu(fiche):
    """Dit pourquoi une fiche n'est pas jouable par le juge : moment d'achat ou données hors de ses listes fermées.

    ① RÔLE — La seule écriture des deux règles « le juge n'achète qu'à l'ouverture du lendemain, ou à un prix fixé pour le
      lendemain (A-1666, sans objectif ni stop) » et « le signal ne
      reçoit que les données de `DONNEES_FOURNIES` ». `porte_0` en tire ses refus ; `jouer` refuse sur la même liste.
    ② CONTEXTE D'APPEL — `porte_0`, une fois par fiche ; `jouer`, à son entrée.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs portant `entree` et `donnees_demandees`.
    ④ CONDITIONS D'ENTRÉE — Aucune : une case absente vaut vide.
    ⑤ SORTIE — UNE valeur : la liste des motifs, VIDE si la fiche est jouable. Exemples réels : C5E10-QA-V1
      (« Open J+1 », « cours ») rend [] ; C1-004 (« CLOSE ») rend le motif « NON JUGEABLE — moment d'achat non
      jouable … » ; C2-001 (« INTRADAY ») aussi. Chaque motif cite le nom de SA case (« entree lu », « donnees_demandees
      lu », depuis le 19-11-2026) : `manques_du_contrat` du contrat des fichiers attribue chaque refus à sa case par ce
      nom (A-923).
      [rend: 1]
    ⑥ TRAITEMENT — ① `entree` vide ou « — » → manque ; sinon, écrite en majuscules sans espace ni souligné, elle doit
      être une clé de `ENTREES_JOUABLES`, ou un achat à prix fixé (`COMMUN.lire_achat_a_prix_fixe`), sinon NON JUGEABLE ; à prix fixé, un objectif
      chiffré ou un stop : NON JUGEABLE, le jour d'achat est ambigu · ② `donnees_demandees` vide → manque ; sinon chaque
      donnée (séparée par « , », « ; » ou « + ») doit être dans `DONNEES_FOURNIES`, sinon NON JUGEABLE, donnée absente ;
      les avis des banques se demandent avec les cours de toutes les valeurs.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge achetait TOUJOURS à l'ouverture du lendemain sans lire la case : 28 fiches du registre
      portent « CLOSE » et 1 « INTRADAY », elles auraient été jouées à l'ouverture sans un mot (audit du code, B4).
      Et une fiche qui demande le consensus (C2-001) ou la tendance de l'indice (MA200-S1) aurait été calculée sans
      cette donnée (audit du code, point 6). Refuser en nommant vaut mieux que jouer une autre stratégie que celle de
      la fiche. Une case VIDE est refusée aussi : pour le comportement habituel, la fiche écrit « DÉFAUT » (synthèse
      du chemin d'une stratégie) ; jouer une case vide à l'ouverture serait la jouer en silence.
    ⑨ CE QUI CLOCHE — ① « DEFAUT » sans accent n'est pas reconnu (liste fermée, épelée). ② La case `donnees_demandees`
      est une DÉCLARATION : un module qui lirait un fichier de son côté n'est pas empêché (le juge ne lui en passe
      aucun). ③ La colonne `filtres` n'est PAS lue ici : décision de Jean-Luc du 31-10-2026 à 17h15 (QJ-17), elle
      reste un texte affiché, jamais joué.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    manq = []
    entree = (fiche.get("entree") or "").strip()
    if entree.lower() in VIDE:
        manq.append("entree (aucun moment d'achat déclaré — écrire DÉFAUT pour l'ouverture du lendemain)")
    elif lire_achat_a_prix_fixe(entree) is not None:
        if not (est_le_mot_du_stop_aucun(fiche.get("sl")) and (est_le_mot_de_l_objectif_aucun(fiche.get("tp"))
                                                               or lire_vente_sur_signal(fiche.get("tp")) is not None)):
            manq.append("NON JUGEABLE — entree lu %r : %s" % (entree, MOTIF_PRIX_FIXE_AVEC_SEUIL))
    elif cle_d_entree(entree) not in ENTREES_JOUABLES:
        manq.append("NON JUGEABLE — moment d'achat non jouable : entree lu %r ; le juge n'achète qu'à l'ouverture du "
                    "lendemain (OPEN_J+1, Open J+1, DÉFAUT)" % entree + (
                        " ; ou à un prix fixé, écrit « prix fixé 5 % sous la clôture »" if "sous" in entree.lower() else ""))
    donnees = (fiche.get("donnees_demandees") or "").strip()
    if donnees.lower() in VIDE:
        manq.append("donnees_demandees (aucune donnée déclarée — écrire « cours »)")
    else:
        absentes = [d for d in donnees_du_texte(donnees) if d not in DONNEES_FOURNIES]
        if absentes:
            manq.append("NON JUGEABLE — donnée absente : %s ; le juge ne fournit au signal que : %s "
                        "(donnees_demandees lu %r)" % (", ".join(absentes), ", ".join(DONNEES_FOURNIES), donnees))
        if demande_les_avis(fiche) and not demande_les_autres(fiche):
            # les avis arrivent par la vue du marché, que seule la demande des autres cours fait construire
            manq.append("donnees_demandees : « %s » se demande avec « %s » (donnees_demandees lu %r)"
                        % (DONNEE_DES_AVIS, DONNEE_DES_AUTRES, donnees))
    return manq


def cle_valeur(nom):
    """Rapproche les graphies. Sans cela, 26 % d'une mesure se perd EN SILENCE
    (A-264, cas Bureau Veritas et Unibail).

    ① RÔLE — Donner à une même entreprise une seule écriture, quelle que soit la
      façon dont le fichier qui la nomme l'a écrite. Sans ce rapprochement, deux
      fichiers qui parlent de la même société semblent parler de deux sociétés
      différentes, et l'une des deux est ignorée sans qu'aucune erreur ne
      s'affiche.
    ② CONTEXTE D'APPEL — Quatre appelants dans le juge des stratégies, et deux au-dehors.
      · `charger_cours`, sur la colonne `valeur` de chaque ligne de cours lue.
      · `table_mnemoniques`, sur le nom usuel de chaque valeur du référentiel.
      · `jouer`, sur chaque valeur de l'univers demandé par la fiche.
      · `juger`, sur l'univers passé à l'étalon de hasard.
      · `programmes/DETECTER_LES_SIGNAUX_GITHUB.py`, lignes 203 et 281, qui tourne
      chaque soir.
      · `programmes/JUGER_SUR_8_CRITERES.py`, ligne 1193.
    ③ ENTRÉE — `nom` : le nom d'une valeur tel qu'un fichier l'a écrit, par
      exemple `Bureau Veritas`, `BUREAU-VERITAS` ou
      `UNIBAIL-RODAMCO-WESTFIELD`.
    ④ CONDITIONS D'ENTRÉE — Aucune. Un texte vide rend un texte vide.
    ⑤ SORTIE — UNE valeur : le nom mis en forme unique. Exemples réels, mesurés le
      20-09-2026 : `Bureau Veritas` devient `BUREAU_VERITAS`, et
      `UNIBAIL-RODAMCO-WESTFIELD` devient `UNIBAIL_RODAMCO`.
      [rend: 1]
    ⑥ TRAITEMENT — ① retirer les espaces de bord et passer en majuscules ·
      ② changer les tirets et les soulignés en espaces · ③ recoller les morceaux
      avec un souligné, ce qui écrase aussi les espaces multiples · ④ remplacer
      `UNIBAIL_RODAMCO_WESTFIELD` par `UNIBAIL_RODAMCO`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une même entreprise est écrite différemment selon le fichier :
      `UNIBAIL-RODAMCO-WESTFIELD` dans l'un, `UNIBAIL_RODAMCO` dans l'autre. Sans
      rapprochement, le programme croit qu'il s'agit de deux sociétés distinctes et
      ignore l'une des deux. Le 23-08-2026, cela a fait disparaître 26 % des lignes
      d'une mesure, sans aucune erreur affichée. L'incident est consigné au BACKLOG
      sous l'action A-264.
    ⑨ CE QUI CLOCHE —
      ① LE RAPPROCHEMENT ÉPELLE UN NOM AU LIEU DE PORTER SUR UNE PROPRIÉTÉ. Un
      seul couple est traité, celui d'Unibail, et il est écrit en clair dans le
      code. Toute autre société dont deux fichiers divergeraient autrement — un
      accent, un « SA » en fin de nom, une abréviation — repartirait en deux clés
      distinctes, et l'une des deux disparaîtrait en silence, exactement comme en
      août 2026. Le critère qui tranche tient en une question : si je renomme une
      valeur dans un fichier, mon contrôle change-t-il d'avis ? Ici oui.
      ② ELLE TRAVAILLE SUR LE NOM, ALORS QUE LA CLÉ DU PROJET EST LE MNÉMONIQUE.
      La règle d'identité des valeurs veut que le mnémonique fasse foi et jamais le
      nom. Cette fonction existe précisément pour rattraper des noms, et
      `table_mnemoniques` s'en sert pour traduire un mnémonique en nom rapproché :
      le nom reste donc la clé effective des séries de cours.
      ③ Le remplacement est écrit après le recollage, donc il ne fonctionne que sur
      la forme déjà normalisée. Un fichier qui écrirait `Unibail Rodamco Westfield`
      est bien rattrapé, mais rien ne le dit dans le code.
    ⑩ EFFET — Aucun : elle ne lit ni n'écrit aucun fichier, ne touche pas au
      réseau, et ne modifie pas le texte qu'on lui donne.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas sur un texte. Aucun de
      ses appels ne termine le programme.
      [sort: non]
    ⑫ DÉFINITIONS
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      l'étalon de hasard : le résultat qu'obtiendraient des entrées tirées au
        sort jouées aux mêmes règles, et auquel la stratégie doit être
        comparée
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et
        des actions du projet, où chaque ligne porte un identifiant en `A-`
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    
      le rapprochement : le fait de reconnaître que deux écritures différentes désignent le même fichier ou la même entreprise
"""
    n = "_".join(nom.strip().upper().replace("-", " ").replace("_", " ").split())
    return n.replace("UNIBAIL_RODAMCO_WESTFIELD", "UNIBAIL_RODAMCO")


def fichiers_de_cours(base):
    """Rend les fichiers de cours à charger — UN SEUL POINT DE DÉCISION.

    POURQUOI, Jean-Luc le 12-09-2026 : « je veux une solution professionnelle,
    simple et totalement fiable ». Dix-huit programmes nommaient `cac40_ohlcv.csv`
    et `claude_cours_nouveaux.csv` chacun de leur côté ; le fichier maître venait
    d'être construit et **personne ne le lisait**.
    LE JOUR OÙ LA SOURCE CHANGE ENCORE, ON MODIFIE CETTE FONCTION, PAS DIX-HUIT
    PROGRAMMES. C'est la règle de Jean-Luc : « ne jamais réécrire ce qui existe
    déjà — deux implémentations d'une même chose divergent toujours ».

    LE MAÎTRE S'IL EXISTE, LES DEUX ANCIENS SINON. Le repli n'est pas une
    politesse : il permet de brancher les programmes un par un, le circuit
    relancé entre chaque, sans qu'une faute dans le dixième casse les neuf
    premiers. Et il rend ce changement réversible d'un `git revert`.

    ① RÔLE — Dire, à un seul endroit pour tout le système, quels fichiers portent
      l'historique des cours. C'est la fonction la plus importante de ce programme
      pour le reste du circuit, et son nom ne figure pas dans celui du fichier :
      le BACKLOG le relève sous l'action A-426, ouverte le 19-09-2026, « rien dans
      le nom ne dit qu'il choisit les fichiers de cours et les charge ».
    ② CONTEXTE D'APPEL — Trois appelants, TOUS AU-DEHORS, et deux tournent chaque
      soir sans intervention humaine.
      · `programmes/DETECTER_LES_SIGNAUX_GITHUB.py` ligne 162, lancé par
      `.github/workflows/collecte_abc.yml` ligne 136.
      · `programmes/TENIR_LES_POSITIONS.py` ligne 376, lancé ligne 171 du même
      fichier de circuit.
      · `programmes/JUGER_SUR_8_CRITERES.py` ligne 1180, lancé à la main.
      AUCUN APPELANT DANS CE PROGRAMME : relevé le 20-09-2026 en cherchant le nom
      dans l'arbre syntaxique du fichier, zéro appel interne.
    ③ ENTRÉE — `base` : le dossier racine du dépôt. Exemple réel, mesuré le
      20-09-2026 : la racine du clone, d'où la fonction rend
      `donnees/cours_maitre.csv`.
    ④ CONDITIONS D'ENTRÉE — Aucune. Une racine qui n'existe pas rend le couple des
      deux anciens chemins, sans lever.
    ⑤ SORTIE — **UNE valeur : un tuple d'UN chemin, `donnees/cours_maitre.csv`.**
      Quand ce fichier manque, ou qu'il est vide — l'en-tête seule, depuis le 24-09-2026 (A-471) —, elle ne rend rien : elle lève (voir ⑪). Jusqu'au
      24-09-2026, elle rendait alors les deux anciens fichiers de cours ; ce repli
      est retiré par décision de Jean-Luc (A-442).
      [rend: 1]
    ⑥ TRAITEMENT — ① composer le chemin du fichier maître · ② s'il existe, le
      rendre seul · ③ sinon, ou s'il ne porte aucune ligne après l'en-tête, lever une erreur qui nomme le fichier attendu.
    ⑦ UNITÉ — Un NOMBRE DE CHEMINS : un ou deux.
    ⑧ POURQUOI — Deux implémentations d'une même chose divergent toujours (R-708).
      Dix-huit programmes nommaient les deux anciens fichiers chacun de leur côté,
      et le fichier maître existait pendant que personne ne le lisait : la décision
      de ne garder qu'un seul point de décision date du 12-09-2026.
    ⑨ CE QUI CLOCHE —
      ① **[RÉGLÉ LE 24-09-2026, A-442 : plus aucun repli ; le maître seul, et son absence arrête.]** SON PROPRE PROGRAMME NE L'APPELLE PAS. `main` va chercher
      `donnees/cac40_ohlcv.csv` et `donnees/claude_cours_nouveaux.csv` par leur nom,
      à travers `trouver`, au lieu de demander à cette fonction. Mesuré le
      20-09-2026 : le rapport affiche « cours cac40_ohlcv.csv » et « cours du jour
      claude_cours_nouveaux.csv », tandis que la fonction rend
      `donnees/cours_maitre.csv`. Le périmètre chargé est le même aujourd'hui —
      40 valeurs et 694 dates, du 2024-01-02 au 2026-09-18 des deux côtés — parce
      que l'historique figé s'arrête au 2026-07-10 et que le fichier du jour
      reprend au 2026-07-13, sans un seul jour de recouvrement. Le jour où le
      fichier du jour portera moins de séances que le trou ouvert depuis le
      2026-07-10, le juge des stratégies jugera sur un historique amputé pendant que les
      programmes du soir liront le maître complet, et rien ne le dira.
      ② **[RÉGLÉ LE 24-09-2026, A-442 : plus aucun repli ; le maître seul, et son absence arrête.]** LE REPLI EST SILENCIEUX. Quand le maître manque, la fonction rend les deux
      anciens chemins sans afficher un mot, et ses appelants ne vérifient que
      l'existence des fichiers rendus. Un système qui a perdu son fichier maître
      continuerait donc de tourner sur une autre source sans que rien ne le
      signale.
      ③ **[RÉGLÉ LE 24-09-2026, A-442 : plus aucun repli ; le maître seul, et son absence arrête.]** Elle ne vérifie pas que les fichiers qu'elle nomme existent : seul le
      maître est testé. Les deux anciens chemins sont rendus qu'ils existent ou
      non, et c'est à l'appelant de le voir.
    ⑩ EFFET — LIT l'existence d'un fichier sur le disque. N'ouvre rien, n'écrit
      rien, ne touche pas au réseau.
    ⑪ TERMINAISON — Rend la main quand le fichier maître existe. **Sinon, elle LÈVE
      `FileNotFoundError`, avec un message qui nomme le fichier attendu** : c'est
      voulu, décision de Jean-Luc du 20-09-2026 (A-442) — *« Si le maître n'est pas
      là, il y a un message d'alerte de toute urgence. »* L'appelant qui ne la
      rattrape pas s'arrête avec un code non nul, et le circuit du soir rougit.
      [sort: non]
    ⑫ DÉFINITIONS
      l'arbre syntaxique : la représentation d'un fichier Python que le
        langage construit avant de l'exécuter, et qui donne accès aux
        fonctions, aux appels et aux nombres écrits, sans jamais lancer le
        programme.
      l'historique figé : donnees/cac40_ohlcv.csv, le fichier de cours de
        référence qui n'est jamais réécrit
      la racine : le dossier reçu sur la ligne de commande, celui dont on
        classe les fichiers — en général un clone du dépôt.
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et
        des actions du projet, où chaque ligne porte un identifiant en `A-`
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet
        n'en étant qu'une copie de lecture
      le détecteur : programmes/DETECTER_LES_SIGNAUX_GITHUB.py, qui écrit les
        signaux du jour
      le maître : `donnees/cours_maitre.csv`, le fichier unique qui porte tout
        l'historique des cours et n'est jamais réécrit.
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    maitre = os.path.join(base, "donnees", "cours_maitre.csv")
    if os.path.isfile(maitre):
        # UN MAITRE VIDE — l en-tete seule — VAUT UN MAITRE ABSENT (A-471, 24-09-2026) :
        # releve par Cowork, lance seul, le juge des stratégies jugeait sur « 0 valeurs » et rendait 0.
        with open(maitre, encoding="utf-8-sig") as _f:
            _f.readline()
            _vide = not _f.readline().strip()
        if not _vide:
            return (maitre,)
    # PLUS DE REPLI — decision de Jean-Luc du 20-09-2026 (A-442) : « Si le maitre
    # n'est pas la, il y a un message d'alerte de toute urgence. »
    raise FileNotFoundError(
        "ARRET : le fichier maitre des cours est absent ou vide : %s. Aucun repli sur les "
        "anciens fichiers de cours (decision de Jean-Luc du 20-09-2026, A-442)." % maitre)


def charger_cours(*chemins):
    """Lit un ou plusieurs fichiers de cours et rend une série par valeur.

    ① RÔLE — Transformer des fichiers de cours en séries utilisables : une liste de
      séances par valeur, triée par date, sans doublon, quel que soit le nombre de
      fichiers d'où elles viennent. Tout le reste du juge des stratégies part de là.
    ② CONTEXTE D'APPEL — Trois appelants, dont deux au-dehors (relevé le 29-10-2026 ; `main`
      lit les cours à juger par `lire_par_le_lecteur` depuis le 26-10-2026, A-577 étape 1).
      · `main`, sur le témoin du golden seul, quand ce témoin est conforme.
      · `charger_cours_du_banc` de `programmes/TENIR_LES_POSITIONS.py`, que la copie des
      boucles Cowork appelle sur la référence Google et que le calibrage de ce programme
      éprouve. Le détecteur et le teneur (son chemin réel) lisent par `lire_par_le_lecteur`
      depuis le 29-10-2026 (A-577, étape 7) ; ce qui lit encore autrement est dit au ⑨ de
      `lire_par_le_lecteur`.
      · `programmes/JUGER_SUR_8_CRITERES.py` ligne 1193 (relevée le 29-10-2026).
    ③ ENTRÉE — `chemins` : un ou plusieurs chemins de fichiers de cours, donnés
      les uns après les autres. Un chemin vide ou `None` est sauté. Exemple réel,
      mesuré le 20-09-2026 : `main` passe `donnees/cac40_ohlcv.csv` puis
      `donnees/claude_cours_nouveaux.csv`.
    ④ CONDITIONS D'ENTRÉE — Chaque fichier doit exister et porter au moins les
      colonnes `valeur`, `date`, `open`, `high`, `low`, `close` et `volume`. Les
      fichiers sont lus dans l'ordre donné, et le DERNIER lu l'emporte pour une
      date déjà vue.
    ⑤ SORTIE — UNE valeur : un dictionnaire qui va du nom rapproché d'une valeur à
      la liste de ses séances, triée par date. Mesuré le 20-09-2026 sur les deux
      fichiers du dépôt : 40 valeurs, 26 690 séances au total, du 2024-01-02 au
      2026-09-18.
      [rend: 1]
    ⑥ TRAITEMENT — ① pour chaque chemin non vide, ouvrir le fichier en texte et le
      lire ligne à ligne · ② rapprocher le nom de la valeur, puis ranger la séance
      sous sa date, ce qui écrase une date déjà lue · ③ SAUTER SANS RIEN DIRE toute
      ligne dont une colonne manque ou dont un nombre est illisible · ④ pour chaque
      valeur, rendre ses séances triées par date.
    ⑦ UNITÉ — Les prix sont des EUROS par titre, le volume un NOMBRE DE TITRES
      échangés, la date une chaîne au format AAAA-MM-JJ.
    ⑧ POURQUOI — Le tri se fait sur la date écrite en AAAA-MM-JJ, sans convertir en
      date véritable : dans cette écriture, l'ordre des textes est déjà l'ordre du
      calendrier, et une conversion de 26 690 lignes serait du travail pour rien.
      Le dernier fichier lu l'emporte parce que le fichier du jour porte la version
      la plus récente d'une séance, l'historique figé la plus ancienne.
    ⑨ CE QUI CLOCHE —
      ① LES LIGNES ILLISIBLES DISPARAISSENT SANS ÊTRE COMPTÉES. Mesuré le
      20-09-2026 sur un fichier d'épreuve de trois lignes dont une porte
      `BANANE` en clôture : la fonction rend deux séances, sans un mot. Sur un
      fichier de cours réel, une colonne abîmée sur mille retirerait mille séances
      et le rapport n'en dirait rien.
      ② UNE COLONNE RENOMMÉE VIDE TOUT, EN SILENCE. Mesuré le 20-09-2026 sur un
      fichier dont la colonne `valeur` a été renommée `nom` : la fonction rend un
      dictionnaire VIDE, sans erreur. Le juge des stratégies afficherait alors « DONNEES :
      0 valeurs » et continuerait son chemin.
      ③ Elle ne dit pas quel fichier a fourni quelle séance. Le fichier maître
      porte une huitième colonne qui nomme la source de chaque ligne ; cette
      fonction ne la lit pas et ne la garde pas. Une séance venue de Google et une
      séance venue d'ABC deviennent indiscernables, alors que leurs volumes
      diffèrent.
      ④ Aucun contrôle de cohérence : une séance dont le plus haut serait inférieur
      au plus bas, ou dont le volume serait nul, est chargée telle quelle.
    ⑩ EFFET — LIT chaque fichier donné, en entier. N'écrit rien, ne touche pas au
      réseau, n'affiche rien.
    ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER une erreur non
      rattrapée si un chemin non vide désigne un fichier absent ou illisible ;
      aucun de ses appelants ne la rattrape.
      [sort: non]
    ⑫ DÉFINITIONS
      l'historique figé : donnees/cac40_ohlcv.csv, le fichier de cours de
        référence qui n'est jamais réécrit
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
        chiffres de référence ; tout écart à données identiques est une
        régression.
      le maître : `donnees/cours_maitre.csv`, le fichier unique qui porte tout
        l'historique des cours et n'est jamais réécrit.
      le témoin du golden : la copie conservée des cours qui ont produit
        les chiffres figés,
        `temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv`.
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    brut = defaultdict(dict)
    for ch in chemins:
        if not ch:
            continue
        with open(ch, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                try:
                    brut[cle_valeur(r["valeur"])][r["date"]] = {
                        "date": r["date"], "open": float(r["open"]),
                        "high": float(r["high"]), "low": float(r["low"]),
                        "close": float(r["close"]), "volume": float(r["volume"])}
                except (KeyError, ValueError):
                    continue
    return {v: [d[k] for k in sorted(d)] for v, d in brut.items()}


def lire_par_le_lecteur(base, fichier, mnemo, jusqu_au=None):
    """Lit les cours par le lecteur unique et rend, en plus des séries, l'appartenance au CAC 40 et les trous.

    ① RÔLE — Donner au juge des stratégies les cours tels que les lit le lecteur unique
      (`programmes/LIRE_LES_COURS.py`), avec ce que ce lecteur sait et que `charger_cours`
      ignore : les périodes où chaque valeur était dans le CAC 40, et les séances où elle
      n'a pas de cours (les trous).
    ② CONTEXTE D'APPEL — Quatre appelants : `main`, pour juger les fiches (A-577, étape 1) ;
      `main` de `programmes/JOUER_LES_VERSIONS.py`, qui se compare au juge et lit donc comme
      lui (27-10-2026) ; et, depuis le 29-10-2026 (A-577, étape 7, décision de Jean-Luc du
      26-10-2026 à 19h43 : « n'oublie pas de le basculer plus tard, sinon on va se casser les
      dents »), les deux pas du circuit du soir : `charger` de
      `programmes/DETECTER_LES_SIGNAUX_GITHUB.py` et `lire_les_cours_du_soir` de
      `programmes/TENIR_LES_POSITIONS.py`.
    ③ ENTRÉE — `base` : la racine du dépôt · `fichier` : le fichier des cours, relatif à la
      racine (`donnees/cours_maitre.csv` ou l'historique long) · `mnemo` : la table de
      `table_mnemoniques`, du mnémonique à la clé de la valeur · `jusqu_au` : la date jusqu'à
      laquelle les séances doivent avoir leurs cours, passée telle quelle au lecteur.
    ④ CONDITIONS D'ENTRÉE — Celles de `LIRE_LES_COURS.lire`. Un mnémonique lu hors de `mnemo` (une
      société sortie de l'indice, que le lecteur reconnaît depuis le 14-11-2026, QE) prend la clé
      `cle_valeur(mnémonique)`, la traduction de repli de `jouer` ; deux mnémoniques qui tombent sur
      la même clé sont refusés (ValueError).
    ⑤ SORTIE — DEUX valeurs : les séries, au format de `charger_cours` (clé de la valeur →
      séances triées, prix en nombres) ; et la lecture, un dictionnaire : « passages »
      (clé → liste des (entrée, sortie ou None), dates AAAA-MM-JJ), « trous » (clé → liste
      triée des séances sans cours, AAAA-MM-JJ), « composition » (vrai : n'acheter qu'une
      valeur dans l'indice le jour de l'achat), « seances » (depuis le 29-10-2026 : la liste
      triée, AAAA-MM-JJ, des séances du calendrier officiel — l'indice publié pour le passé, la
      liste d'Euronext `donnees/CALENDRIER_EURONEXT.csv` pour l'avenir, R-110 — de la première
      à la dernière date du fichier ; vide pour un fichier sans barre), « trous_non_decides »
      (depuis le 14-11-2026, QE2 : clé → les trous dont la nature n'est pas écrite dans
      donnees/NATURE_DES_TROUS.csv, R-111 ⑤ — ni suspension, ni donnée perdue décidée), « hors_univers_par_decision »
      (depuis le 02-12-2026 : la liste triée des clés que le référentiel met hors univers pour un autre motif qu'une
      sortie de l'indice — ArcelorMittal, A-410 ; lue par `valeurs_jouees`), « fichier » et « sha256 » (depuis le
      10-12-2026, A-1382 : le chemin lu, relatif à la racine, et l'empreinte déclarée d'un fichier figé — None pour un
      fichier non figé ; lus par la garde M, `confronter_au_manque_fige`), « natures » (depuis le 10-12-2026, A-1386 ② :
      {(mnémonique en majuscules, AAAA-MM-JJ) : nature} — la table unique donnees/NATURE_DES_TROUS.csv telle que le
      lecteur l'a lue ; lue par `manques_de_la_composition`). Exemple
      mesuré le 29-10-2026 sur le maître : 722 séances, du 2024-01-02 au 2026-10-28.
      [rend: 2]
    ⑥ TRAITEMENT — ① lire par le lecteur unique ; pour un fichier déclaré au cours brut de Paris
      (CONTRATS.FICHIERS_DE_COURS_AU_COURS_BRUT : le témoin des 20 ans), remplacer ses barres par la
      courbe corrigée des opérations sur titre (`programmes/COURBE_DES_CALCULS.py`,
      `courbe_si_le_fichier_est_brut`, depuis le 15-11-2026) ; le maître est rendu tel quel ; tout
      autre fichier passe d'abord la garde de nature de la même porte (déclaré au brut : aucune
      grande opération non vue ; non déclaré : aucune vue), puis est rendu tel quel s'il n'est pas
      déclaré · ② REFUSER la lecture (ValueError) quand le
      lecteur a mis des lignes à part (`LIRE_LES_COURS.lignes_mises_a_part`, une propriété de
      conservation, pas une liste de sortes), quand le fichier est un fichier figé modifié ou
      allongé, ou quand une valeur lue n'a aucun passage dans l'indice · ③ pour chaque
      mnémonique, traduire en clé, convertir chaque barre en nombres, trier · ④ relever ses
      passages dans l'indice et ses trous · ⑤ relever les séances du calendrier officiel entre
      la première et la dernière date du fichier (`CALENDRIER_DE_LA_BOURSE.seances_entre`, que
      le lecteur a chargé : aucune seconde lecture du calendrier).
      La borne de fin est la dernière date LUE, pas la date demandée : le teneur de positions
      tient pour « pas encore publiée » une séance que le fichier ne porte pas encore ; une
      séance du calendrier au-delà des cours la ferait passer pour une séance manquante.
    ⑦ UNITÉ — Des euros par titre, des titres échangés, des dates AAAA-MM-JJ, des séances. Pour un
      fichier au cours brut : à l'échelle des actions d'aujourd'hui (R-108 ② ; MICHELIN 2022-06-15 :
      111,45 € brut, 27,8625 € sur la courbe, division par quatre du 16-06-2022).
    ⑧ POURQUOI — A-577 ① et ② : la pratique reconnue n'ouvre un trade que si la valeur est
      dans l'indice à la date d'entrée (Norgate avec Wealth-Lab), et ne calcule pas un
      indicateur à travers un trou (pandas, min_periods). Mesuré : rejoué sur l'historique
      long, Eiffage avait 86 trades sur 87 datés d'avant son entrée (22-12-2025). Deux lectures
      des mêmes cours divergent toujours (R-708) : le juge lit par le lecteur unique au lieu
      d'en refaire une partie.
    ⑨ CE QUI CLOCHE — Une barre que le lecteur rend mais dont un prix ne se lit pas lève une
      ValueError : `charger_cours` la sautait sans le dire. · Le repli `cle_valeur(mnémonique)` (QE,
      14-11-2026) est celui de `jouer` et de `juger` (`mnemo.get(m, cle_valeur(m))`) : une fiche qui
      demande ALO (Alstom, sortie) le retrouve sous la même clé ; sur le maître, aucune société sortie
      n'a de barre et rien ne change. · `programmes/JUGER_SUR_8_CRITERES.py`
      lit encore autrement (`charger_cours`, relevé le 27-10-2026). · Dans le circuit du soir,
      le détecteur (`programmes/DETECTER_LES_SIGNAUX_GITHUB.py`) et le teneur de positions
      (`programmes/TENIR_LES_POSITIONS.py`, son chemin réel) lisent par ici depuis le 29-10-2026 (A-577,
      étape 7), et le versement (`programmes/TENIR_L_HISTORIQUE.py`) fait relire par le lecteur commun le
      maître complété avant de l'écrire ; NE SONT PAS basculés (relevé du relecteur du 29-10-2026, dans le
      code) : la mesure de la performance (`programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py`,
      son propre lecteur), le cockpit (`programmes/PUBLIER_LE_SITE.py`), le PILOTE
      (`programmes/claude_FABRIQUER_LE_PILOTE.py`) et le calibrage du teneur (`charger_cours_du_banc`,
      volontaire) ; voir BACKLOG A-638. La copie des boucles Cowork appelle `charger_cours_du_banc` sur la
      référence Google.
      · Le calendrier officiel ne couvre que jusqu'au 31-12-2026 (fiche de
      `programmes/CALENDRIER_DE_LA_BOURSE.py`) : une lecture attendue au-delà lève HorsCalendrier —
      mesuré le 29-10-2026 : lire(…, 2026-12-31) rend 0 ligne à part, lire(…, 2027-01-01) lève.
      Le lecteur attend les cours jusqu'à la veille : le circuit du lundi 04-01-2027 s'arrêtera
      (versement, détecteur, teneur) tant que 2027 n'est pas relevé (BACKLOG A-639, bloquant).
    ⑩ EFFET — Lit des fichiers (pour tout fichier autre que le maître, aussi ceux des opérations sur
      titre, par ASSEMBLER_LES_VINGT_ANS et RECONSTRUIRE_L_HISTORIQUE_LONG). N'écrit rien.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (courbe impossible, nature contredite ou
      source des opérations illisible ou absente : message commençant par « la courbe des
      calculs », depuis le tour 3 de LU2 pour TOUS les refus de la courbe ; une source des
      opérations lisible mais d'une forme inattendue laisse passer l'erreur brute, sans ce début —
      AttributeError ou TypeError, mesurés par Cowork le 15-11-2026, E-1 ; voir le ⑪ de
      `COURBE_DES_CALCULS.courbe_si_le_fichier_est_brut` ; AttributeError aussi si le contrat ne
      déclare pas FICHIERS_DE_COURS_AU_COURS_BRUT ; lecture refusée, voir ⑥ ②, message
      commençant par « le lecteur unique ») ou l'erreur du lecteur (OSError, ValueError) ou de la
      traduction (ValueError, « le lecteur unique rend … sous la même clé », pour deux mnémoniques
      d'une même clé). Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    lecteur = charger_module(os.path.join(base, "programmes", "LIRE_LES_COURS.py"), "lecteur_unique")
    c = lecteur.lire(base, fichier) if jusqu_au is None else lecteur.lire(base, fichier, jusqu_au)
    # LA COURBE QUI SERT AUX CALCULS (R-108 ②, plan V7 étape LU ③, 15-11-2026) : pour un fichier déclaré au cours brut,
    # les barres corrigées des opérations postérieures ; sinon `c` tel quel. Avant les refus : elle garde chaque barre.
    c = charger_module(os.path.join(base, "programmes", "COURBE_DES_CALCULS.py"),
                       "courbe_des_calculs").courbe_si_le_fichier_est_brut(base, lecteur, c)
    # LA LECTURE SE REFUSE ICI, UNE FOIS, POUR TOUS LES APPELANTS (superviseur R-759 du 27-10-2026) : le même test,
    # recopié dans `main` et dans `programmes/JOUER_LES_VERSIONS.py`, aurait divergé (R-708). Mesuré le 27-10-2026 :
    # une ligne datée « 26/10/2026 » passait l'ancienne liste de défauts, qui oubliait les dates illisibles.
    a_part = lecteur.lignes_mises_a_part(c)
    if a_part:
        raise ValueError("le lecteur unique a mis %d ligne(s) de cours à part dans %s : rien n'est jugé" % (a_part, fichier))
    if c.get("fige_modifie") or c.get("fige_allonge"):
        raise ValueError("le lecteur unique dit que le fichier figé %s a changé : rien n'est jugé" % fichier)
    sans = sorted(m for m in c["barres"] if not c["dans_l_indice"].get(m))
    if sans:   # un fichier déclaré incrément n'a aucun passage : toute valeur serait refusée sans un mot (relecture, 27-10)
        raise ValueError("le lecteur unique ne connaît aucun passage dans le CAC 40 pour %s : rien n'est jugé"
                         % ", ".join(sans))
    iso = lambda d: d.isoformat() if hasattr(d, "isoformat") else str(d)
    cours, passages, trous, non_decides = {}, {}, {}, {}
    for m, barres in c["barres"].items():
        # QE (A-713 ①, superviseur R-759 du 14-11-2026) : `mnemo[m.upper()]` levait KeyError pour une société sortie,
        # absente du référentiel. Repli de `jouer` (R-708) ; une clé prise deux fois écraserait une série sans un mot.
        v = mnemo.get(m.upper(), cle_valeur(m))
        if v in cours:
            raise ValueError("le lecteur unique rend deux mnémoniques sous la même clé %s (dont %s) : rien n'est jugé"
                             % (v, m))
        cours[v] = [{"date": iso(d), "open": float(r["open"]), "high": float(r["high"]),
                     "low": float(r["low"]), "close": float(r["close"]), "volume": float(r["volume"])}
                    for d, r in sorted(barres.items())]
        passages[v] = [(iso(a), iso(b) if b else None) for a, b in c["dans_l_indice"].get(m, [])]
        trous[v] = sorted(iso(d) for d, _ in lecteur.trous(c, m))
        non_decides[v] = sorted(iso(d) for d, n in lecteur.trous(c, m) if n == lecteur.NON_DECIDEE)
    # LES SÉANCES DU CALENDRIER OFFICIEL (A-577, étape 7, 29-10-2026) : celles que le lecteur a lues, bornées aux
    # dates du fichier ; le teneur de positions les prend au lieu de les tirer des cours (R-708).
    lues = [d for b in c["barres"].values() for d in b]
    seances = [iso(d) for d, _ in lecteur.CAL.seances_entre(min(lues), max(lues), c["seances"])] if lues else []
    # LES VALEURS HORS UNIVERS PAR DÉCISION (02-12-2026, composition du jour) : un motif hors univers du référentiel qui
    # n'est pas celui d'une société sortie (ArcelorMittal, « AMSTERDAM », A-410) ; `valeurs_jouees` les écarte.
    sorties_lues = set(c.get("sorties", ()))
    par_decision = sorted({mnemo.get(m.upper(), cle_valeur(m)) for m, motif in c["hors_univers"].items()
                           if motif and m not in sorties_lues})
    # LE FICHIER LU ET SON EMPREINTE (10-12-2026, A-1382 ①) : la garde M confronte le manque au figé, mesuré sur UN
    # témoin ; elle doit savoir lequel elle juge. L'empreinte n'est rendue que pour un fichier déclaré figé, que le
    # lecteur a vérifié (un figé modifié est refusé plus haut) ; None pour tout autre fichier.
    import CONTRATS_DES_FICHIERS as _CF
    chemin = os.path.relpath(os.path.join(base, fichier), base).replace(os.sep, "/")
    empreinte = _CF.FICHIERS_DE_COURS_FIGES[chemin]["sha256"] if c.get("fige") and chemin in _CF.FICHIERS_DE_COURS_FIGES \
        else None
    return cours, {"passages": passages, "trous": trous, "composition": True, "seances": seances,
                   "trous_non_decides": non_decides, "hors_univers_par_decision": par_decision,
                   "fichier": chemin, "sha256": empreinte,
                   # A-1386 ② (10-12-2026) : la nature décidée de chaque trou, par MNÉMONIQUE en majuscules (la clé de
                   # la table unique donnees/NATURE_DES_TROUS.csv, lue par le lecteur seul) ; lue par la garde M
                   "natures": {(m.upper(), iso(d)): n for (m, d), (n, _) in c["natures"].items()}}


def composition_hors_univers(base, fiche, debut, fin):
    """Mesure M : séances × sociétés sorties de la composition historique, absentes de l'univers de la fiche.

    ① RÔLE — Dire, AVANT de jouer une fiche, quelle part de la composition historique du CAC 40 son univers écrit ne
      peut pas voir : la garde M (superviseur R-759 du 14-11-2026, liste fermée ②).
    ② CONTEXTE D'APPEL — `main`, pour chaque fiche, avant `jouer` (donc avant la garde du regard unique) ; l'épreuve.
    ③ ENTRÉE — `base` : la racine · `fiche` : la fiche (colonne « univers ») · `debut`, `fin` : la période jugée,
      AAAA-MM-JJ (celle de la fiche, bornée au fichier des cours).
    ④ CONDITIONS D'ENTRÉE — Les deux tables de la règle I-3 et le calendrier (programmes/LIRE_LES_COURS.py, ses voisins).
    ⑤ SORTIE — TROIS valeurs : M sur la période ; M dans la fenêtre du regard unique ; le nombre de sociétés comptées.
      [rend: 3]
    ⑥ TRAITEMENT — ⓪ refuser le mot « composition du jour » (ValueError : sa garde est `composition_sans_cours`) ·
      ① société sortie : aucune ligne d'identité sans fin · ② écartée si l'un de ses mnémoniques (toutes
      lignes, « non trouvé » exclu) est écrit dans l'univers · ③ ses séances de présence : les passages de ses codes
      ISIN (table des PASSAGES) × le calendrier des séances, dans [debut, fin], lues par `presence_des_societes`
      (depuis le 02-12-2026, une seule écriture avec la composition du jour ; résultats identiques mesurés sur les 36
      cas du registre) · ④ M : la somme ; la même, réduite à la fenêtre du regard unique.
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — D2 du relecteur QE2 (14-11-2026) : une fiche dont l'univers est la liste des valeurs d'aujourd'hui
      (IND-001-RETEST, 39 mnémoniques) ne voit aucune société sortie ; un signal sur ses mnémoniques ÉCRITS ne pouvait
      rien dire, et le regard unique, consommé une fois, ne se rejoue pas. Mesuré par le superviseur :
      IND-001-RETEST M = 61 284 (dont 60 034 dans la fenêtre), C5-EI-PARAMS M = 950.
    ⑨ CE QUI CLOCHE — M ne compte que les sociétés SORTIES : une valeur d'aujourd'hui absente d'une liste courte n'y est
      pas (pour C5, la sélection fait partie de la stratégie). Un code ISIN de PASSAGES sans identité n'y est pas compté
      (aucun au 02-12-2026) ; la composition du jour le compte (`composition_sans_cours`). L'exactitude de PASSAGES
      n'est pas vérifiée ici (A-583).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève l'erreur de lecture, ou ValueError pour le mot « composition du jour ». Aucun
      de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    if est_la_composition_du_jour(fiche["univers"]):
        # le mot n'est pas un mnémonique : compté ici, il ferait passer TOUTES les sociétés sorties pour invisibles
        raise ValueError("composition_hors_univers : la fiche %s demande la composition du jour ; sa garde M se mesure "
                         "par composition_sans_cours" % (fiche.get("id") or "(sans identifiant)"))
    univers = set(mnemoniques_de_l_univers(fiche["univers"]))
    r_debut, r_fin = _C.fenetre_du_regard_unique()
    m_total, m_regard, n = 0, 0, 0
    for s in presence_des_societes(base, debut, fin).values():
        if s["sortie"] is not True or s["mnemoniques"] & univers:
            continue
        if s["jours"]:
            n += 1
            m_total += len(s["jours"])
            m_regard += sum(1 for d in s["jours"] if r_debut <= d <= r_fin)
    return m_total, m_regard, n


def presence_des_societes(base, debut, fin):
    """Rend, pour chaque société de la composition historique, ses séances de présence dans le CAC 40 entre deux dates.

    ① RÔLE — Écrire une seule fois « quelles sociétés étaient dans l'indice, et quels jours » pour les deux mesures de la
      garde M : `composition_hors_univers` (univers écrit) et `composition_sans_cours` (composition du jour).
    ② CONTEXTE D'APPEL — `composition_hors_univers` et `composition_sans_cours`, une fois par fiche gardée.
    ③ ENTRÉE — `base` : la racine du dépôt · `debut`, `fin` : AAAA-MM-JJ, bornes comprises.
    ④ CONDITIONS D'ENTRÉE — Les deux tables de la règle I-3 (identités, passages) et le calendrier, sous `base`, lisibles
      par `programmes/LIRE_LES_COURS.py` de `base`.
    ⑤ SORTIE — UNE valeur : {clé : {« societe » : le nom, « sortie » : True (aucune ligne d'identité sans fin), False
      (encore dans l'indice) ou None (code ISIN de PASSAGES sans aucune identité), « mnemoniques » : l'ensemble de ses
      mnémoniques en majuscules, toutes lignes, « non trouvé » exclu, « jours » : l'ensemble des séances AAAA-MM-JJ où
      un de ses codes ISIN a un passage}. La clé est le numéro de la société, ou « ISIN:<code> » pour un code sans
      identité. Exemple mesuré le 02-12-2026 sur 2000-01-03 → 2023-12-29 : Dexia (41), sortie, aucun mnémonique,
      2 737 séances ; 245 285 séances × sociétés au total.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire les identités, les passages, les séances du calendrier entre `debut` et `fin` · ② par numéro :
      nom (première ligne), codes ISIN, mnémoniques, sortie si aucune ligne sans `fin` · ③ chaque passage donne ses
      séances (bornes comprises, fin vide = en cours) à toutes les sociétés qui portent son code · ④ un code de
      PASSAGES qu'aucune identité ne porte devient une entrée à part, nommée par le libellé de bnains.
    ⑦ UNITÉ — Des séances du calendrier.
    ⑧ POURQUOI — R-708 (deux implémentations d'une même chose divergent toujours) : la composition du jour (02-12-2026,
      A-780) a besoin de la même présence que la garde M d'un univers écrit ; l'écrire deux fois aurait divergé. B8
      d'A-829 : un code ISIN de PASSAGES sans identité était compté nulle part ; il est rendu ici, à part.
    ⑨ CE QUI CLOCHE — Un code ISIN porté par deux sociétés donne ses séances aux deux (aucun cas mesuré au 02-12-2026).
      L'exactitude de PASSAGES n'est pas vérifiée ici (A-583).
    ⑩ EFFET — Lit trois fichiers et charge `programmes/LIRE_LES_COURS.py` de `base`.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur de lecture (OSError, ValueError). Aucun de mes appels ne peut ne pas
      revenir.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    lec = charger_module(os.path.join(base, "programmes", "LIRE_LES_COURS.py"), "lecteur_garde_m")
    _, ident = lec._lire_csv(os.path.join(base, lec.IDENTITES), [lec.CONTRATS.IDENTITES_DES_SOCIETES], lec.IDENTITES)
    _, passages = lec._lire_csv(os.path.join(base, lec.PASSAGES), [lec.CONTRATS.PASSAGES_DANS_LE_CAC40], lec.PASSAGES)
    sc = lec.CAL.lire_les_seances(base)
    seances = sorted(d.isoformat() for d, _ in lec.CAL.seances_entre(lec.CAL._date_stricte(debut),
                                                                       lec.CAL._date_stricte(fin), sc))
    ouvertes = {r["numero"] for r in ident if not r["fin"]}
    out, porteurs = {}, defaultdict(set)
    for r in ident:
        s = out.setdefault(r["numero"], {"societe": r["societe"], "sortie": r["numero"] not in ouvertes,
                                         "mnemoniques": set(), "jours": set()})
        if r["isin"]:
            porteurs[r["isin"]].add(r["numero"])
        m = r["mnemonique"].strip()
        if m and m != _C.MNEMONIQUE_NON_TROUVE:
            s["mnemoniques"].add(m.upper())
    for p in passages:
        jours = {d for d in seances if p["premiere_seance"] <= d <= (p["derniere_seance"] or "9999")}
        cles = porteurs.get(p["isin_bnains"]) or {"ISIN:" + p["isin_bnains"]}
        for k in cles:
            out.setdefault(k, {"societe": p["libelle_bnains"], "sortie": None, "mnemoniques": set(), "jours": set()})
            out[k]["jours"] |= jours
    return out


def composition_sans_cours(base, cours, lecture, mnemo, debut, fin):
    """Mesure, pour l'univers « composition du jour », les séances × sociétés de l'indice que le juge ne peut pas jouer.

    ① RÔLE — Dire ce qui manque à un verdict « composition du jour » : chaque société présente dans le CAC 40 (table des
      PASSAGES) un jour où le fichier de cours jugé n'a aucune barre d'elle sous une valeur jouée — sans la taire
      (défaut D-1 de Cowork, 19-11-2026) ni l'inventer.
    ② CONTEXTE D'APPEL — `garde_composition`, pour une fiche dont la case univers porte le mot
      CONTRATS.UNIVERS_COMPOSITION_DU_JOUR.
    ③ ENTRÉE — `base` : la racine · `cours` : les séries jouées (clé → séances), rendues par `lire_par_le_lecteur` ·
      `lecture` : son second rendu · `mnemo` : la table des mnémoniques · `debut`, `fin` : la période jugée AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Celles de `presence_des_societes` et de `valeurs_jouees` (lecture qui dit la composition).
    ⑤ SORTIE — SIX valeurs : M sur la période ; M dans la fenêtre du regard unique ; le nombre de sociétés à qui il
      manque au moins une séance ; le total des séances × sociétés de la composition sur la période ; ce total dans la
      fenêtre ; le détail, trié du plus grand manque au plus petit, une ligne (séances manquantes, société, clé, première,
      dernière, motif) par société — motif « aucun mnémonique », « code ISIN sans identité », « hors univers par
      décision » ou « pas de barre ». Exemple mesuré le 02-12-2026, témoin des 20 ans, 2000-01-03 → 2023-12-29 :
      M = 30 396 sur 245 285 (12,39 %), 46 sociétés, dont Dexia 2 737 « aucun mnémonique ».
      [rend: 6]
    ⑥ TRAITEMENT — Depuis le 10-12-2026 (A-1382), en deux appels, sans changement de calcul : ①
      `manques_de_la_composition` (les séances manquantes, société par société) · ② `resumer_les_manques` (les sommes,
      sur la période et dans la fenêtre du regard unique, CONTRATS.fenetre_du_regard_unique, et le détail).
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — A-780 (décision de Jean-Luc du 14-11-2026 à 16h29) : la composition réelle à chaque date, sans biais du
      survivant. Le mot ne supprime pas le manque des données : la garde le mesure sur le fichier JUGÉ, par une propriété
      (« dans l'indice ce jour-là et sans barre »), pas par une liste de sociétés (D-1 : 1 250 séances sans barre au
      maître se taisaient) ; ArcelorMittal, écartée par une décision de 2026, est comptée (D-2 : 4 842 séances).
    ⑨ CE QUI CLOCHE — Une barre présente compte comme jouable, même plate ou fausse : la qualité des barres est l'affaire
      du lecteur. Un mnémonique partagé par deux sociétés donne ses barres aux deux.
    ⑩ EFFET — Lit des fichiers (par `presence_des_societes`).
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (lecture sans composition) ou l'erreur de lecture. Aucun de mes
      appels ne peut ne pas revenir.
      [sort: non]
    """
    return resumer_les_manques(manques_de_la_composition(base, cours, lecture, mnemo, debut, fin))


# A-1386 ② (décision de Jean-Luc du 10-12-2026 à 23h17) : ce que la garde M dit d'une séance manquante dont aucune cause
# n'est écrite dans la table unique donnees/NATURE_DES_TROUS.csv
NON_CLASSE = "non classé"


def manques_de_la_composition(base, cours, lecture, mnemo, debut, fin):
    """Rend, société par société, les séances de présence dans le CAC 40 où le fichier jugé n'a aucune barre jouable.

    ① RÔLE — Écrire UNE fois la mesure du manque de la composition du jour, séance par séance, pour la garde M
      (`composition_sans_cours`, `garde_composition`) et pour le fichier figé du manque
      (`programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py`, A-1382 ①).
    ② CONTEXTE D'APPEL — `composition_sans_cours` et `garde_composition` (une fois par fiche gardée) ;
      `programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py` (une fois par fabrication du figé).
    ③ ENTRÉE — `base` : la racine · `cours` : les séries jouées (clé → séances), rendues par `lire_par_le_lecteur` ·
      `lecture` : son second rendu · `mnemo` : la table des mnémoniques · `debut`, `fin` : AAAA-MM-JJ, bornes comprises.
    ④ CONDITIONS D'ENTRÉE — Celles de `presence_des_societes` et de `valeurs_jouees` (lecture qui dit la composition).
    ⑤ SORTIE — UNE valeur : {clé de la société (numéro, ou « ISIN:<code> ») : {« societe » : le nom, « motif » : « code
      ISIN sans identité », « aucun mnémonique », « hors univers par décision », « pas de barre » ou None (rien ne
      manque), « manque » : la liste triée des séances AAAA-MM-JJ sans barre jouable — VIDE pour une société écartée,
      « jours » : la liste triée des séances de présence, « ecartee » : vrai pour une société hors univers PAR DÉCISION
      (A-1383), « causes » : {séance manquante : sa nature écrite dans donnees/NATURE_DES_TROUS.csv (SUSPENSION,
      DONNEE_PERDUE, INCONNUE), ou NON_CLASSE (« non classé »)} (A-1386 ②)}} ; une société sans aucune séance de
      présence sur la période n'y figure pas. Exemple
      mesuré le 10-12-2026 sur le témoin des 20 ans du 10-12-2026 (17h47), période 2000-01-03 → 2018-09-13 : Suez
      Lyonnaise des Eaux, motif « aucun mnémonique », 2 183 séances manquantes, du 2000-01-03 au 2008-07-21 ;
      ArcelorMittal « ecartee », 3 485 séances de présence, manque vide.
      [rend: 1]
    ⑥ TRAITEMENT — ① les valeurs jouées (`valeurs_jouees`) et leurs dates de barre · ② pour chaque société de
      `presence_des_societes` : ses clés jouées = ses mnémoniques traduits par `mnemo` (repli `cle_valeur`), gardés s'ils
      sont joués · ③ une séance de présence manque si aucune de ses clés jouées n'a de barre ce jour-là · ④ le motif ·
      ⑤ une société dont les mnémoniques sont hors univers par décision et dont aucune clé n'est jouée est ÉCARTÉE :
      son manque est vidé, elle reste dans le rendu (« ecartee » vrai) pour être dite · ⑥ pour chaque séance
      manquante, sa cause : la nature écrite pour l'un des mnémoniques de la société ce jour-là (le premier dans
      l'ordre alphabétique s'il y en a deux), sinon NON_CLASSE.
    ⑦ UNITÉ — Des séances du calendrier.
    ⑧ POURQUOI — R-708 (deux implémentations d'une même chose divergent toujours) : le figé du manque (A-1382 ①,
      décision de Jean-Luc du 10-12-2026 à 19h07, « 1 » à « Que faire pour les suivantes ? ») doit être mesuré « par la
      fonction de la garde » ; sans ce découpage, le programme du figé aurait recopié la boucle de
      `composition_sans_cours`. Le corps est celui de `composition_sans_cours`, déplacé sans changement de calcul.
      A-1383 (décision de Jean-Luc du 10-12-2026 à 19h17, « 1 » à « Que ferait un expert ? » sur ArcelorMittal) : une
      société écartée volontairement par une règle écrite (ArcelorMittal, sortie de l'univers par Jean-Luc le
      13-09-2026, A-410, tant que l'étude Amsterdam/Paris n'est pas faite) n'est pas une donnée absente par accident ;
      la compter comme manquante faussait la mesure du manque (41 % de celui-ci sur 2000-01-03 → 2018-09-13 : 3 485
      sur 8 534) et bloquait une fiche pour une raison déjà tranchée. Mesuré le 10-12-2026 sur le témoin des 20 ans du
      10-12-2026 (17h47) : 8 534 → 5 049 sur la partie de réglage. Une PROPRIÉTÉ (« hors univers par décision et
      aucune clé jouée ») et non un nom : une seconde exclusion décidée suivrait le même chemin.
    ⑨ CE QUI CLOCHE — Ceux de `composition_sans_cours` : une barre présente compte comme jouable, même plate ou fausse ;
      un mnémonique partagé par deux sociétés donne ses barres aux deux. · A-1383, LIMITE : écarter une société du
      passé peut favoriser ou défavoriser un résultat ; le biais n'est pas mesuré — d'où la mention dans chaque
      verdict (`garde_composition`). Les séances de présence d'une société écartée restent dans le TOTAL (la part se
      calcule sur la composition entière, comme les chiffres d'A-1383 : 5 049 sur 190 969 = 2,64 %).
    ⑩ EFFET — Lit des fichiers (par `presence_des_societes`).
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (lecture sans composition) ou l'erreur de lecture. Aucun de mes
      appels ne peut ne pas revenir.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    joues = set(valeurs_jouees({"univers": _C.UNIVERS_COMPOSITION_DU_JOUR}, cours, mnemo, lecture)[0])
    dates = {v: {str(b["date"]) for b in cours.get(v, [])} for v in joues}
    hors_decision = set(lecture.get("hors_univers_par_decision") or ())
    natures = lecture.get("natures") or {}
    out = {}
    for k, s in presence_des_societes(base, debut, fin).items():
        if not s["jours"]:
            continue
        toutes = {mnemo.get(m, cle_valeur(m)) for m in s["mnemoniques"]}
        cles = toutes & joues
        manque = sorted(d for d in s["jours"] if not any(d in dates[v] for v in cles))
        # A-1383 (Jean-Luc, 10-12-2026 à 19h17) : une société hors univers PAR DÉCISION (ArcelorMittal, A-410) n'est
        # pas une donnée manquante ; elle sort du manque et reste DITE (« ecartee »), avec ses séances de présence.
        ecartee = bool(toutes & hors_decision and not cles)
        motif = None
        if manque:
            motif = ("code ISIN sans identité" if s["sortie"] is None else "aucun mnémonique" if not s["mnemoniques"]
                     else "hors univers par décision" if ecartee else "pas de barre")
        # A-1386 ② (Jean-Luc, 10-12-2026 à 23h17) : la CAUSE de chaque séance manquante, lue dans la table unique
        # (lecture["natures"], le lecteur seul lit le fichier, R-708), par un mnémonique de la société ; sinon NON_CLASSE
        causes = {d: next((natures[(m, d)] for m in sorted(s["mnemoniques"]) if (m, d) in natures), NON_CLASSE)
                  for d in ([] if ecartee else manque)}
        out[k] = {"societe": s["societe"], "motif": motif, "manque": [] if ecartee else manque,
                  "jours": sorted(s["jours"]), "ecartee": ecartee, "causes": causes}
    return out


def resumer_les_manques(manques):
    """Rend les six valeurs de `composition_sans_cours` à partir du manque société par société.

    ① RÔLE — Compter, sur la période et dans la fenêtre du regard unique, ce que `manques_de_la_composition` a relevé.
    ② CONTEXTE D'APPEL — `composition_sans_cours` et `garde_composition`.
    ③ ENTRÉE — `manques` : le rendu de `manques_de_la_composition`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — SIX valeurs, celles de `composition_sans_cours` (son ⑤).
      [rend: 6]
    ⑥ TRAITEMENT — Sommer les séances de présence et les séances manquantes, sur tout et dans la fenêtre
      (CONTRATS.fenetre_du_regard_unique) ; une ligne de détail par société à qui il manque au moins une séance, triée
      du plus grand manque au plus petit, puis par nom.
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — R-708 : la garde a besoin des séances (A-1382) ET des six valeurs ; compter deux fois aurait divergé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError si la fenêtre du regard unique a changé sans son empreinte.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    r_debut, r_fin = _C.fenetre_du_regard_unique()
    m_total = m_regard = total = total_regard = 0
    detail = []
    for k, s in manques.items():
        manque = s["manque"]
        total += len(s["jours"])
        total_regard += sum(1 for d in s["jours"] if r_debut <= d <= r_fin)
        if manque:
            m_total += len(manque)
            m_regard += sum(1 for d in manque if r_debut <= d <= r_fin)
            nb = {}
            for c in (s.get("causes") or {}).values():
                nb[c] = nb.get(c, 0) + 1
            detail.append((len(manque), s["societe"], k, manque[0], manque[-1], s["motif"],
                           ", ".join("%s %d" % kv for kv in sorted(nb.items()))))
    detail.sort(key=lambda x: (-x[0], x[1]))
    return m_total, m_regard, len(detail), total, total_regard, detail


def est_la_composition_du_jour(texte):
    """Dit si la case `univers` d'une fiche demande la composition du CAC 40 de chaque séance.

    ① RÔLE — Reconnaître, en un seul endroit, le mot CONTRATS.UNIVERS_COMPOSITION_DU_JOUR dans la case `univers`.
    ② CONTEXTE D'APPEL — `valeurs_jouees`, `composition_hors_univers`, `garde_composition`, `trous_non_expliques`.
    ③ ENTRÉE — `texte` : la case `univers`, telle qu'écrite au registre.
    ④ CONDITIONS D'ENTRÉE — `texte` est un texte. Le mot, s'il est écrit, l'est SEUL.
    ⑤ SORTIE — UNE valeur : vrai si la case porte le mot seul (casse et blancs de bord indifférents), faux sinon.
      Exemple : « Composition du jour » → vrai ; « AC,AI » → faux ; « COMPOSITION DU JOUR,UG » → ValueError.
      [rend: 1]
    ⑥ TRAITEMENT — Découper par `mnemoniques_de_l_univers` (la seule lecture de la case) ; vrai si le mot est l'unique
      morceau ; ValueError s'il figure avec d'autres.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-780 (décision de Jean-Luc du 14-11-2026 à 16h29) ; B3 d'A-802. Le mot mêlé à des codes ne dit pas ce
      qu'il veut (la composition plus une société hors de l'indice ? la composition déjà comprise ?) : refusé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (mot mêlé à d'autres) ou AttributeError (`texte` n'est pas un texte).
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _CU
    morceaux = mnemoniques_de_l_univers(texte)
    if _CU.UNIVERS_COMPOSITION_DU_JOUR not in morceaux:
        return False
    if len(morceaux) != 1:
        raise ValueError("univers « %s » : « %s » s'écrit SEUL dans la case univers (A-780)"
                         % (texte.strip(), _CU.UNIVERS_COMPOSITION_DU_JOUR))
    return True


def valeurs_jouees(fiche, cours, mnemo, lecture):
    """Rend les valeurs que `jouer` joue pour une fiche, et les codes demandés absents des cours : LA traduction.

    ① RÔLE — Traduire la case univers d'une fiche en clés de séries de cours, une seule fois pour `jouer`, `juger` (le
      hasard « valeur ») et la porte `JUGER_UNE_FICHE`.
    ② CONTEXTE D'APPEL — `jouer` (une fois par fiche), `juger`, `composition_sans_cours`, `trous_non_expliques`,
      `programmes/JUGER_UNE_FICHE.py`.
    ③ ENTRÉE — `fiche` (case « univers ») · `cours` : clé → séances (ou tout objet qui répond à `in`) · `mnemo` : la
      table des mnémoniques · `lecture` : le second rendu de `lire_par_le_lecteur`, ou None.
    ④ CONDITIONS D'ENTRÉE — Pour le mot « composition du jour » : une lecture qui dit la composition
      (`lecture["composition"]` vrai) et porte « hors_univers_par_decision » ; sinon ValueError, avant tout calcul.
    ⑤ SORTIE — DEUX valeurs : la liste des clés jouées ; la liste des mnémoniques demandés absents des cours (toujours
      vide pour la composition du jour, dont les absents sont comptés par la garde M). Exemple : univers écrit
      « TTE,ZZZ » → (['TOTALENERGIES'], ['ZZZ']) ; composition du jour sur le témoin des 20 ans → 57 clés triées, sans
      MT (mesuré le 02-12-2026).
      [rend: 2]
    ⑥ TRAITEMENT — Univers écrit : chaque mnémonique traduit par `mnemo` (repli `cle_valeur`), rangé joué s'il est dans
      `cours`, absent sinon (comme avant le 02-12-2026). Composition du jour : les clés de `lecture["passages"]` qui ont
      au moins un passage et sont dans `cours`, moins `lecture["hors_univers_par_decision"]`, triées.
    ⑦ UNITÉ — Des clés de valeurs.
    ⑧ POURQUOI — R-708 : `jouer`, `juger` et `JUGER_UNE_FICHE` traduisaient chacun l'univers. La liste de la composition
      vient de la LECTURE du fichier jugé, jamais des tables d'un autre dépôt (défaut D-5 de Cowork, 19-11-2026 : deux
      racines possibles). Sans la lecture, chaque société serait achetée à chaque séance de ses cours, dans l'indice ou
      non : l'inverse de ce que la fiche demande.
    ⑨ CE QUI CLOCHE — Une société sans barre dans le fichier n'a pas de clé : elle n'est pas jouée et seule la garde M
      la dit. ArcelorMittal (MT) est écartée par une décision de collecte du 13-09-2026 (A-410), y compris sur 2000-2023 :
      la garde M la compte comme manquante ; l'y faire entrer est une décision de Jean-Luc.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (mot mêlé, lecture absente ou incomplète). Aucun de mes appels ne
      peut ne pas revenir.
      [sort: non]
    """
    if est_la_composition_du_jour(fiche["univers"]):
        if not (lecture and lecture.get("composition")) or "hors_univers_par_decision" not in lecture:
            raise ValueError("fiche %s : univers « composition du jour » sans la lecture du lecteur unique qui dit la "
                             "composition de chaque séance et les valeurs hors univers par décision "
                             "(lire_par_le_lecteur) : rien n'est joué" % (fiche.get("id") or "(sans identifiant)"))
        exclues = set(lecture["hors_univers_par_decision"])
        return sorted(v for v, p in lecture["passages"].items() if p and v in cours and v not in exclues), []
    univers, inconnus = [], []
    for m in mnemoniques_de_l_univers(fiche["univers"]):
        v = mnemo.get(m, cle_valeur(m))
        if v in cours:
            univers.append(v)
        else:
            inconnus.append(m)
    return univers, inconnus


def confronter_au_manque_fige(base, lecture, manques, fenetre):
    """Dit si le manque mesuré d'une fiche « composition du jour » est INCLUS dans le manque figé du témoin lu.

    ① RÔLE — La tolérance unique d'A-1382 ② : accepter le manque mesuré s'il est inclus, séance × société, dans le
      fichier figé fabriqué par `programmes/FIGER_LE_MANQUE_DE_LA_COMPOSITION.py` ; refuser, avec un motif nommé,
      dès qu'une société ou une séance manque hors du figé, ou que le figé ne vaut pas pour le fichier lu.
    ② CONTEXTE D'APPEL — `garde_composition`, pour une fiche « composition du jour » dont le manque dans la fenêtre
      du regard unique n'est pas nul.
    ③ ENTRÉE — `base` : la racine · `lecture` : le second rendu de `lire_par_le_lecteur` (« sha256 » : l'empreinte du
      fichier lu) · `manques` : le rendu de `manques_de_la_composition` · `fenetre` : (début, fin) AAAA-MM-JJ, la
      fenêtre où l'inclusion se confronte (celle du regard unique).
    ④ CONDITIONS D'ENTRÉE — CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR déclare le chemin du figé (relatif à
      `base`) et l'empreinte sha256 de ses octets ; ses champs sont ceux de CONTRATS.CHAMPS_DU_MANQUE_FIGE et
      CONTRATS.CHAMPS_D_UNE_SOCIETE_DU_MANQUE_FIGE. Sinon : refus nommé, jamais une exception.
    ⑤ SORTIE — DEUX valeurs : le motif du refus (texte vide si le manque est inclus) ; le texte à ajouter à la ligne
      de la garde quand il est inclus (vide sinon). Exemple : témoin des 20 ans du 10-12-2026, fenêtre de réglage
      2000-01-03 → 2018-09-13, mesuré le 10-12-2026, ArcelorMittal écartée (A-1383) : ("", "INCLUS dans le
      manque figé (A-1382) : 5049 seance(s) x societe(s) … ; test « en supposant le pire » : ligne … du verdict") ; une
      séance de Suez retirée du figé : ("SEANCE HORS DU FIGE : Suez Lyonnaise des Eaux 1 (…)", "").
      [rend: 2]
    ⑥ TRAITEMENT — ① lire la déclaration du contrat · ② lire les octets du figé, comparer leur sha256 à celui déclaré
      · ③ lire le JSON, exiger exactement ses champs · ④ exiger « sha256_du_temoin » = l'empreinte du fichier lu
      (`lecture["sha256"]`, None pour un fichier non figé) · ⑤ pour chaque société qui manque dans `fenetre` :
      absente du figé → SOCIETE HORS DU FIGE ; séances hors de celles du figé → SEANCE HORS DU FIGE · ⑥ tous les
      écarts sont dits (les huit premiers nommés, puis le compte).
    ⑦ UNITÉ — Des séances × sociétés.
    ⑧ POURQUOI — A-1382 ①② (décision de Jean-Luc du 10-12-2026 à 19h07, « 1 » à « Que faire pour les
      suivantes ? ») : le manque est mesuré société par société, figé par programme (R-728 : ce qui se calcule ne
      s'écrit pas à la main), accepté tel quel pour TOUTES les stratégies (A-1376 : plus aucune ligne par stratégie) ;
      s'il grandit, refus. Une inclusion et non un compte : un manque de même taille qui change de société changerait
      de nature sans bruit (raison donnée dans A-1382 contre un plafond en pourcentage). L'empreinte du figé est au
      contrat : un figé élargi à la main passerait sinon (B9 d'A-829 : une exemption doit figer M).
      L'acceptation renvoie au test « en supposant le pire » d'A-1382 ③, défini par A-1388 (Jean-Luc, 10-12-2026 à
      23h26) et fait APRÈS le jeu par `jouer_en_supposant_le_pire` (dans `main`) : la garde précède le jeu.
    ⑨ CE QUI CLOCHE — L'inclusion se confronte par la clé de la société (numéro de la table des identités) : une
      société renumérotée ressortirait HORS DU FIGE (refus, pas silence). · ArcelorMittal (A-410) n'est ni dans le
      manque mesuré ni dans le figé : exclusion décidée (A-1383), dite par la ligne de la garde.
    ⑩ EFFET — Lit le fichier figé.
    ⑪ TERMINAISON — Rend la main ; aucune exception attendue (une lecture impossible devient un motif de refus).
      Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import hashlib as _hl
    import json as _js
    import CONTRATS_DES_FICHIERS as _CF
    decl = getattr(_CF, "MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR", None)
    if not (isinstance(decl, dict) and decl.get("chemin") and decl.get("sha256")):
        return "MANQUE FIGE NON DECLARE (CONTRATS.MANQUE_FIGE_DE_LA_COMPOSITION_DU_JOUR)", ""
    try:
        with open(os.path.join(base, decl["chemin"]), "rb") as f:
            octets = f.read()
    except OSError as e:
        return "MANQUE FIGE ILLISIBLE : %s (%s)" % (decl["chemin"], e.__class__.__name__), ""
    if _hl.sha256(octets).hexdigest() != decl["sha256"]:
        return ("MANQUE FIGE MODIFIE : l'empreinte de %s n'est plus %s (refaire le figé par programme et le "
                "déclarer)" % (decl["chemin"], decl["sha256"][:16])), ""
    try:
        fige = _js.loads(octets.decode("utf-8"))
        champs_ok = (sorted(fige) == sorted(_CF.CHAMPS_DU_MANQUE_FIGE) and all(
            sorted(s) == sorted(_CF.CHAMPS_D_UNE_SOCIETE_DU_MANQUE_FIGE) for s in fige["societes"]))
    except (ValueError, TypeError, KeyError, AttributeError):
        champs_ok = False
    if not champs_ok:
        return "MANQUE FIGE MAL FORME : %s ne porte pas les champs du contrat" % decl["chemin"], ""
    lu = (lecture or {}).get("sha256")
    if not lu or lu != fige["sha256_du_temoin"]:
        return ("TEMOIN DIFFERENT : le figé vaut pour le témoin d'empreinte %s ; le fichier lu (%s) a %s"
                % (fige["sha256_du_temoin"][:16], (lecture or {}).get("fichier"),
                   "l'empreinte " + lu[:16] if lu else "aucune empreinte déclarée (fichier non figé)")), ""
    permis = {s["cle"]: set(s["seances"]) for s in fige["societes"]}
    ecarts = []
    m = 0
    for k, s in sorted(manques.items(), key=lambda x: x[1]["societe"]):
        dans = [d for d in s["manque"] if fenetre[0] <= d <= fenetre[1]]
        m += len(dans)
        if not dans:
            continue
        if k not in permis:
            ecarts.append("SOCIETE HORS DU FIGE : %s %d (%s..%s)" % (s["societe"], len(dans), dans[0], dans[-1]))
            continue
        hors = [d for d in dans if d not in permis[k]]
        if hors:
            ecarts.append("SEANCE HORS DU FIGE : %s %d (%s..%s)" % (s["societe"], len(hors), hors[0], hors[-1]))
    if ecarts:
        return " . ".join(ecarts[:8]) + (" . et %d autre(s)" % (len(ecarts) - 8) if len(ecarts) > 8 else ""), ""
    # A-1382 ③, défini par A-1388 (Jean-Luc, 10-12-2026 à 23h26) : le test « en supposant le pire » se fait APRÈS le
    # jeu (`jouer_en_supposant_le_pire`, dans `main`) ; la garde, qui précède le jeu, le dit
    return "", ("INCLUS dans le manque figé (A-1382) : %d seance(s) x societe(s) de la fenetre, toutes dans %s "
                "(témoin %s) ; test « en supposant le pire » : ligne TEST EN SUPPOSANT LE PIRE du verdict, apres le "
                "jeu (A-1388)" % (m, decl["chemin"], fige["sha256_du_temoin"][:16]))


def garde_composition(base, fiche, periode, jeton=None, cours=None, mnemo=None, lecture=None):
    """La garde M, en un seul endroit : la ligne BORNÉ, et le refus dans la fenêtre du regard unique.

    ① RÔLE — Une seule écriture de la garde M pour `main` et pour `jouer` (R-708 : deux implémentations divergent).
    ② CONTEXTE D'APPEL — `main` (chaque fiche, avant `jouer`) ; `jouer` (quand un reçu est passé : la porte qui
      consomme le regard unique, `JUGER_UNE_FICHE`).
    ③ ENTRÉE — `base` : la racine · `fiche` · `periode` : (début, fin) AAAA-MM-JJ jugés, ou None · `jeton` : le jeton
      d'un essai déclaré (`jeton_d_essai`, A-863), ou n'importe quoi d'autre (un reçu, None), sans effet alors ·
      `cours`, `mnemo`, `lecture` : les séries jouées, la table des mnémoniques et le second rendu de la lecture
      par le lecteur unique (`lire_par_le_lecteur`) — EXIGÉS pour une fiche « composition du jour » (02-12-2026),
      ignorés sinon.
    ④ CONDITIONS D'ENTRÉE — Celles de `composition_hors_univers`, ou de `composition_sans_cours` pour le mot.
    ⑤ SORTIE — DEUX valeurs : la ligne « UNIVERS BORNE … » ou « COMPOSITION DU JOUR (garde M) … » (vide si M = 0 et,
      pour la composition du jour, aucune société écartée par décision ; sinon elle porte « <société> écartée
      (A-410) », A-1383) ; le texte du refus (vide s'il n'y en a pas).
      [rend: 2]
    ⑥ TRAITEMENT — Univers écrit (comme avant) : ① M par `composition_hors_univers` sur la période · ② refus si M dans
      la fenêtre > 0 et que la fiche n'est pas dans CONTRATS.UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE · ③ pas de
      refus pour un essai déclaré dont le jeton vaut pour cette fiche (`_jeton_valable`, A-863) ; la ligne BORNÉ est
      rendue quand même. Composition du jour (02-12-2026) : ① sans `cours`, `mnemo` ou `lecture` : refus, M ne se
      mesure pas · ② M, sa part et le détail par société par `composition_sans_cours` · ③ refus si M dans la fenêtre
      > 0, sauf essai déclaré (jeton valable), sauf manque de la fenêtre INCLUS dans le manque figé du témoin lu
      (`confronter_au_manque_fige`, A-1382, depuis le 10-12-2026 : la ligne dit alors « INCLUS ») ; AUCUNE autre voie
      (A-1387, 10-12-2026 : la dérogation par fiche d'IND-001-RETEST est supprimée). Un refus nomme le motif du figé
      (MANQUE FIGE …, TEMOIN DIFFERENT, SOCIETE HORS DU FIGE, SEANCE HORS DU FIGE).
    ⑦ UNITÉ — Des séances × sociétés ; la part en pour cent de la composition de la période (ou de la fenêtre).
    ⑧ POURQUOI — Superviseur R-759 du 14-11-2026 ② ; Q-1 de Cowork : la garde n'était que dans `main`, où la garde du
      regard refuse de toute façon ; la porte à reçu (`JUGER_UNE_FICHE`) jugeait sans elle. Composition du jour : A-780
      et la mission UNIVERS du 02-12-2026 — « pour une société sans données, la garde doit DIRE ce qui manque, avec la
      part de séances × sociétés manquantes ; elle ne doit ni la taire ni l'inventer ». A-1382 (décision de Jean-Luc
      du 10-12-2026 à 19h07, « 1 » à « Que faire pour les suivantes ? ») : une stratégie neuve était bloquée (test
      d'arrivée, passage 48601158151 : « 9125 seance(s) x societe(s) … sans decision ecrite de Jean-Luc ») ; le manque
      figé vaut pour toutes les fiches, et un manque qui grandit est refusé. A-1383 (décision de Jean-Luc du
      10-12-2026 à 19h17) : ArcelorMittal, sortie de l'univers par décision (A-410), n'est pas une donnée manquante ;
      elle sort du manque, et chaque verdict porte « ArcelorMittal écartée (A-410) » pour que tout lecteur sache que
      le passé a été lu sans elle (biais non mesuré) et puisse remettre la décision en cause.
    ⑨ CE QUI CLOCHE — L'exemption d'un univers écrit est une clé d'identifiant : elle ne fige ni M, ni la période, ni
      l'univers (Q-1 de Cowork ; au BACKLOG, A-829 : B9) ; la composition du jour n'a plus d'exemption par fiche (A-1387). ·
      Le figé ne se confronte que dans la fenêtre du regard unique, où seule la garde refuse (hors de la fenêtre, M
      n'a jamais refusé). · Le test « en supposant le pire » (A-1388) est fait par `main` après le jeu ; la porte à reçu
      (`programmes/JUGER_UNE_FICHE.py`) ne l'appelle pas encore (BACKLOG).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève l'erreur de lecture. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _CM
    if not periode or periode[0] > periode[1]:
        return "", ""
    if est_la_composition_du_jour(fiche["univers"]):
        if cours is None or mnemo is None or lecture is None:
            return "", ("    REFUSEE (garde M, composition du jour) : les cours, la table des mnemoniques et la lecture "
                        "du lecteur unique ne sont pas passes a la garde : le manque ne se mesure pas")
        manques = manques_de_la_composition(base, cours, lecture, mnemo, *periode)
        m_total, m_regard, n, total, total_regard, detail = resumer_les_manques(manques)
        pc = lambda a, b: 100.0 * a / b if b else 0.0
        ligne = ("    COMPOSITION DU JOUR (garde M) : M = %d seances x societes de la composition historique (PASSAGES) "
                 "sans cours jouable sur %d (%.2f %%), %d societe(s), dont %d sur %d (%.2f %%) dans la fenetre du regard "
                 "unique — par societe : %s" % (
                     m_total, total, pc(m_total, total), n, m_regard, total_regard, pc(m_regard, total_regard),
                     " . ".join("%s %d (%s, %s..%s ; causes : %s)" % (x[1], x[0], x[5], x[3], x[4], x[6])
                                for x in detail))) \
            if m_total else ""
        # A-1383 : CHAQUE verdict dit la société écartée par décision, sortie du manque, et ses séances de présence
        ecartees = sorted((s["societe"], len(s["jours"])) for s in manques.values() if s.get("ecartee"))
        if ecartees:
            ligne = (ligne or "    COMPOSITION DU JOUR (garde M) : M = 0") + " · " + " · ".join(
                "%s écartée (A-410) : %d seance(s) de presence hors du calcul du manque (A-1383, biais non mesure)"
                % e for e in ecartees)
        essai_declare = _jeton_valable(jeton, fiche.get("id") or "")[0]   # A-863, comme pour un univers écrit
        if m_regard and essai_declare:
            return ligne, ""
        if not m_regard:
            return ligne, ""
        # A-1382 ② (décision de Jean-Luc du 10-12-2026 à 19h07) : UNE tolérance pour toutes les fiches — le manque
        # mesuré dans la fenêtre doit être INCLUS dans le manque figé du témoin lu ; aucune ligne par fiche.
        hors_fige, dit_fige = confronter_au_manque_fige(base, lecture, manques, _CM.fenetre_du_regard_unique())
        if not hors_fige:
            return ligne + " — " + dit_fige, ""
        # A-1387 (décision de Jean-Luc du 10-12-2026 à 23h21) : PLUS AUCUNE voie d'acceptation par fiche ni par compte ;
        # hors du figé commun, refus — pour IND-001-RETEST comme pour toute autre fiche
        return ligne, ("    REFUSEE (garde M, composition du jour, regard unique) : %d seance(s) x societe(s) de la "
                       "composition sans cours dans la fenetre du regard unique (%.2f %% de %d), HORS DU MANQUE "
                       "FIGE (A-1382, regle commune, sans derogation par fiche : A-1387) : %s" % (
                           m_regard, pc(m_regard, total_regard), total_regard, hors_fige))
    m_total, m_regard, n = composition_hors_univers(base, fiche, *periode)
    ligne = ("    UNIVERS BORNE (garde M) : M = %d seances x societes sorties de la composition historique (PASSAGES) "
             "absentes de l'univers de la fiche, %d societe(s), dont %d dans la fenetre du regard unique — le "
             "verdict ne vaut que pour l'univers ecrit" % (m_total, n, m_regard)) if m_total else ""
    # L'ESSAI DÉCLARÉ (A-863) : un jeton valable pour CETTE fiche lève le refus, jamais la ligne BORNÉ
    if m_regard and _jeton_valable(jeton, fiche.get("id") or "")[0]:
        return ligne, ""
    if m_regard and (fiche.get("id") or "") not in getattr(_CM, "UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE", {}):
        return ligne, ("    REFUSEE (garde M, regard unique) : %d seance(s) x societe(s) sortie(s) invisibles a l'univers "
                       "dans la fenetre du regard unique, sans decision ecrite de Jean-Luc (CONTRATS.UNIVERS_BORNES_"
                       "ACCEPTES_SUR_LE_REGARD_UNIQUE)" % m_regard)
    return ligne, ""


def trous_non_expliques(fiche, lecture, mnemo, bornes):
    """Rend, pour l'univers d'une fiche et sa période, les trous dont la nature n'est pas décidée.

    ① RÔLE — Dire nettement qu'un verdict repose sur des séances sans cours que rien n'explique.
    ② CONTEXTE D'APPEL — `main`, pour chaque fiche jugée.
    ③ ENTRÉE — `fiche` : la fiche (colonne « univers ») · `lecture` : la lecture de `lire_par_le_lecteur` (ou None) ·
      `mnemo` : la table des mnémoniques · `bornes` : (début, fin) de la période de la fiche, AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste triée des (clé, nombre de séances, première, dernière) ; vide sans lecture.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque mnémonique de l'univers, sa clé (pour le mot « composition du jour », les clés de
      `valeurs_jouees`, depuis le 02-12-2026) ; ses « trous_non_decides » compris dans les bornes.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — QE2 (D1 du relecteur QE, 14-11-2026) : le juge disait « OK, calibré » sur des séances manquantes
      tues ; R-111 ② veut chaque trou signalé, ⑤ distingue la nature décidée (suspension, donnée perdue) du reste.
      Le juge SIGNALE, il ne refuse pas : la table des natures est vide, et refuser bloquerait toute fiche — décision
      à Jean-Luc.
    ⑨ CE QUI CLOCHE — Les causes de donnees/CAUSES_DES_SEANCES_SANS_COURS.csv (décision n°48, par NOM, pour
      l'historique long) ne sont pas lues par le lecteur : un trou qui y a sa cause est ici « non expliqué ».
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if not lecture:
        return []
    out = []
    # LA COMPOSITION DU JOUR (02-12-2026) : les valeurs jouées, lues dans la lecture (`valeurs_jouees`, R-708)
    cles = valeurs_jouees(fiche, lecture["passages"], mnemo, lecture)[0] if est_la_composition_du_jour(fiche["univers"]) \
        else [mnemo.get(m, cle_valeur(m)) for m in mnemoniques_de_l_univers(fiche["univers"])]
    for v in cles:
        jours = [d for d in lecture.get("trous_non_decides", {}).get(v, []) if bornes[0] <= d <= bornes[1]]
        if jours:
            out.append((v, len(jours), jours[0], jours[-1]))
    return sorted(out)


def dans_l_indice(passages, jour):
    """Dit si une valeur était dans le CAC 40 un jour donné.

    ① RÔLE — Répondre, pour une date d'achat, oui ou non.
    ② CONTEXTE D'APPEL — `jouer`, à chaque signal, quand la lecture demande la composition.
    ③ ENTRÉE — `passages` : la liste des (entrée, sortie ou None) d'une valeur, rendue par
      `lire_par_le_lecteur` · `jour` : une date AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Les dates sont écrites AAAA-MM-JJ : leur ordre de texte est l'ordre
      du calendrier.
    ⑤ SORTIE — UNE valeur : vrai si le jour tombe dans un passage, bornes comprises.
      [rend: 1]
    ⑥ TRAITEMENT — Parcourir les passages.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Les deux dates d'un passage sont des séances DANS l'indice (fiche de
      `LIRE_LES_COURS.lire_les_passages`).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return any(a <= jour and (b is None or jour <= b) for a, b in passages)


def couper_aux_trous(serie, trous):
    """Coupe une série de séances en morceaux sans trou.

    ① RÔLE — Rendre les morceaux d'une série entre lesquels manque au moins une séance, pour
      qu'aucun indicateur ne se calcule à travers un trou.
    ② CONTEXTE D'APPEL — `jouer`, une fois par valeur, quand une lecture est donnée.
    ③ ENTRÉE — `serie` : les séances triées d'une valeur · `trous` : la liste triée des
      séances sans cours de cette valeur (AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — Les deux listes sont triées par date.
    ⑤ SORTIE — UNE valeur : la liste des morceaux, chacun une liste de séances consécutives ;
      la série entière, en un morceau, quand aucun trou ne tombe entre deux de ses séances.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque paire de séances voisines, chercher un trou strictement entre
      les deux ; s'il y en a un, commencer un nouveau morceau.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — A-577 ② : un indicateur sur N jours exige N vraies observations ; une ligne
      de cours ne compte pas pour une séance quand des séances manquent entre deux lignes.
    ⑨ CE QUI CLOCHE — Un trou avant la première séance ou après la dernière ne coupe rien : il
      n'est entre aucune paire.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import bisect
    morceaux, courant = [], []
    for b in serie:
        if courant:
            k = bisect.bisect_right(trous, courant[-1]["date"])
            if k < len(trous) and trous[k] < b["date"]:
                morceaux.append(courant)
                courant = []
        courant.append(b)
    if courant:
        morceaux.append(courant)
    return morceaux

def table_mnemoniques(chemin):
    """mnemonique -> cle de valeur. La cle est le MNEMONIQUE, jamais le nom
    (chapitre IDENTITE DES VALEURS, regle I-1).

    ① RÔLE — Traduire les codes courts employés par les fiches de stratégies en
      noms rapprochés, qui sont les clés des séries de cours. Une fiche écrit son
      univers en codes courts, `TTE,ENGI,VIE` ; les cours sont rangés sous
      `TOTALENERGIES`, `ENGIE`, `VEOLIA`. Sans cette table, aucune valeur demandée
      ne serait retrouvée.
    ② CONTEXTE D'APPEL — `main`, une seule fois, juste après le chargement des
      cours. Jamais appelée ailleurs : recherche du nom dans les 34 fichiers de
      `programmes/` le 20-09-2026, un seul appel.
    ③ ENTRÉE — `chemin` : le chemin du référentiel des valeurs, ou `None`. Un seul
      appelant, `main`, qui passe le résultat de `trouver` sur le motif
      `REFERENTIEL_VALEURS`, soit
      `donnees/REFERENTIEL_VALEURS_v3_Lun_17-08-2026_10h54.csv` mesuré le
      20-09-2026.
    ④ CONDITIONS D'ENTRÉE — Le fichier, s'il est donné, doit exister et porter les
      colonnes `mnemonique` et `nom_usuel`. Un chemin `None` est une situation prévue.
    ⑤ SORTIE — UNE valeur : un dictionnaire qui va du code court en majuscules au
      nom rapproché. Il est VIDE si aucun chemin n'est donné. Mesuré le 20-09-2026
      sur le référentiel du dépôt : 40 mnémoniques.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre une table vide si aucun chemin n'est donné · ② ouvrir
      le fichier et le lire ligne à ligne · ③ ne garder que les lignes où le code
      court ET le nom usuel sont renseignés · ④ ranger le nom rapproché sous le
      code court mis en majuscules.
    ⑦ UNITÉ — Un NOMBRE DE VALEURS DE BOURSE.
    ⑧ POURQUOI — La clé est le mnémonique, jamais le nom. Un nom s'écrit de
      plusieurs façons selon la source et se traduit ; un code court ne change pas.
      C'est la règle d'identité des valeurs du projet, et elle existe parce qu'une
      valeur attendue qui ne renvoie rien doit être une alerte et non un silence.
    ⑨ CE QUI CLOCHE —
      ① ELLE IGNORE UNE COLONNE QUE SES VOISINS LISENT. `programmes/JUGER_SUR_8_CRITERES.py`
      ligne 1191 construit la même table en prenant `onglet_google` d'abord et
      `nom_usuel` seulement en repli, quand cette fonction ne lit que `nom_usuel`.
      Deux programmes construisent donc la même table par deux chemins différents,
      et rien ne garantit qu'ils rendent la même chose. Deux implémentations d'une
      même chose divergent toujours (R-708).
      ② UN RÉFÉRENTIEL ABSENT REND UNE TABLE VIDE, SANS ALERTE. `main` affiche
      alors « 0 mnemoniques » au milieu d'une ligne de bilan, et chaque valeur
      demandée par une fiche est cherchée sous son code court brut. Le code court
      n'étant pas le nom rapproché, toutes les valeurs deviennent inconnues, et le
      juge des stratégies se contente d'une ligne « ALERTE - valeurs demandees et absentes des
      cours ».
      ③ Une ligne dont le code court est renseigné mais le nom vide est sautée sans
      être comptée : le référentiel peut perdre des valeurs en silence.
    ⑩ EFFET — LIT le référentiel des valeurs en entier. N'écrit rien, ne touche pas
      au réseau, n'affiche rien.
    ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER une erreur non
      rattrapée si le chemin donné désigne un fichier absent ou illisible ; `main`
      ne la rattrape pas.
      [sort: non]
    ⑫ DÉFINITIONS
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le référentiel des valeurs : donnees/REFERENTIEL_VALEURS_*.csv, la liste
        des valeurs à suivre, avec pour chacune son mnémonique et sa place
        de cotation.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    t = {}
    if not chemin:
        return t
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            m = (r.get("mnemonique") or "").strip()
            n = (r.get("nom_usuel") or "").strip()
            if m and n:
                t[m.upper()] = cle_valeur(n)
    return t


def pourcent(txt, defaut=None):
    """Lit un pourcentage écrit à la main et le rend en fraction.

    ① RÔLE — Accepter les pourcentages tels qu'un humain les écrit dans le registre
      des stratégies — `+4.0%`, `-2,5 %`, `4` — et les rendre sous la seule forme
      que les calculs emploient, la fraction. Sans elle, chaque endroit qui lit un
      seuil devrait refaire ce nettoyage à sa façon.
    ② CONTEXTE D'APPEL — Depuis le 31-10-2026 (A-547, A-548, version B) : la SEULE
      lecture des pourcentages des fiches. Appelée par `seuil_de_la_fiche` (qui la
      fait servir à `porte_0`, `jouer` et `juger` de ce programme, à `_seuils` de
      `programmes/JUGER_SUR_8_CRITERES.py` et à `reglages_du_registre` de
      `programmes/TENIR_LES_POSITIONS.py`), et directement par `controler_fusion` de
      `programmes/JOUER_LES_VERSIONS.py` (la moulinette, qui compare une fiche à une
      version écrite en fraction).
    ③ ENTRÉE — `txt` : le texte à lire, venu d'une colonne du registre des
      stratégies, ou un nombre · `defaut` : ce qui est rendu quand le texte est vide ou
      illisible, `None` si l'appelant n'en donne pas. Les appelants ne
      passent que `txt`.
    ④ CONDITIONS D'ENTRÉE — Aucune. `None`, un texte vide ou un texte quelconque
      sont trois cas prévus.
    ⑤ SORTIE — UNE valeur : une fraction positive, ou la valeur de repli. Exemples
      réels : `+4.0%` rend 0,04 · `-2.5%` rend 0,025 · `-0.6%` (stop de la fiche
      C1-004) rend 0,006 depuis le 31-10-2026 (0,6 avant) · `12` rend 0,12 ·
      `0.005` (fraction écrite par la moulinette) rend 0,005 · `abc` rend `None` ·
      `-5.9%` (stop de la fiche tirée PROP-C115) rend 0,059 depuis le 05-12-2026
      (0,059000000000000004 avant).
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre la valeur de repli si le texte est `None` · ② noter si
      le texte porte le signe « % » · ③ remplacer la virgule par un point, retirer
      le signe pourcent et les espaces · ④ rendre la valeur de repli si plus rien ne
      reste · ⑤ lire le nombre EN DÉCIMAL EXACT et en prendre la VALEUR ABSOLUE, ou
      rendre la valeur de repli s'il est illisible ; un nombre non fini (« nan »,
      « inf ») est rendu tel quel en flottant, pour que le contrôle « non fini » de
      `programmes/CONTRATS_DES_FICHIERS.py` le voie encore · ⑥ AVEC « % » : toujours
      diviser par cent en décimal, puis convertir en flottant ; SANS « % » : diviser
      par cent en décimal si le nombre vaut au moins 1, le garder tel quel sinon,
      puis convertir en flottant (la lecture d'avant, gardée : voir ⑨ ①).
    ⑦ UNITÉ — Une FRACTION du prix d'entrée : 0,040 vaut 4 %.
    ⑧ POURQUOI — La valeur absolue est prise parce que la perte acceptée s'écrit
      avec un signe moins dans le registre, `-2.5%`, alors que les calculs la
      veulent positive : le prix de sortie se construit en RETRANCHANT cette
      fraction, et un signe conservé la rajouterait. La division se fait en
      décimal exact (05-12-2026, superviseur R-759 du même jour) pour que la fiche
      et la version écrite en fraction par `programmes/DECLINER_LES_STRATEGIES.py`
      donnent le MÊME flottant : en flottant, « -5.9% » rendait 0,059000000000000004
      et la version « 0.059 » rendait 0,059 ; un plus bas tombé sur la frontière du
      stop faisait alors sortir autrement la fiche et sa version « identique », et
      la chaîne s'arrêtait (E1T7, fiche tirée PROP-C115). La même lecture décimale
      existe dans `seuil_de_version_pour_la_fiche` de `programmes/COMMUN.py` : une
      seule façon de lire un seuil (R-708, deux implémentations d'une même chose
      divergent toujours).
    ⑨ CE QUI CLOCHE —
      ① [RÉPARÉ LE 31-10-2026 POUR LE TEXTE AVEC « % », A-547] Un seuil au-dessous
      de 1 % était lu cent fois trop grand : `pourcent("0.8%")` rendait 0,8 (mesuré
      le 20-09-2026), et les six fiches archivées à stop sous 1 % (C1-004, C4-002,
      C4-001 à « -0.6% » ; C4-BOLL, C4-MFI, C5-TRIPLE à « -0.8% ») ne sortaient
      jamais au stop. RESTE OUVERT : un nombre SANS « % » est encore deviné
      (`4` → 0,04, `0.04` → 0,04, `0.8` → 0,8 soit 80 %). La règle « sans % »
      appartient à la convention d'A-548, que Jean-Luc n'a pas décidée ; elle est
      gardée telle qu'avant parce que la moulinette écrit ses versions en fraction
      (« 0.005 ») et que `programmes/EPREUVES_DE_LA_DECLINAISON.py` l'éprouve.
      Aucune fiche du registre n'écrit un seuil sans « % » (relevé le 31-10-2026 :
      toutes portent « % », ou « — », ou « à renseigner »).
      ② LE SIGNE EST PERDU ICI. Le contrôle du signe est fait par
      `seuil_de_la_fiche`, qui sait quelle colonne il lit ; un appelant qui lirait
      un seuil par `pourcent` directement ne le verrait pas (seule la moulinette le
      fait, sur des versions déjà passées par la porte 0).
      ③ Le texte illisible et le texte vide rendent la même chose. `seuil_de_la_fiche`
      les sépare dans son motif.
      ④ LIMITE (relevée le 05-12-2026, consignée au BACKLOG, non corrigée ici) :
      au-delà de 4 décimales de pourcent, la version que DECLINER dit identique ne
      l'est pas. `normaliser` y accepte 6 décimales mais écrit la fraction à 6
      décimales, soit 4 décimales de pourcent : « -11.27129% » donne la version
      « 0.112713 ». Aucune fiche du registre n'a aujourd'hui plus de 4 décimales.
    ⑩ EFFET — Aucun : elle ne lit ni n'écrit aucun fichier, ne touche pas au
      réseau, n'affiche rien.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas : l'échec de lecture du
      nombre est rattrapé et rendu sous forme de valeur de repli. Aucun de ses
      appels ne termine le programme.
      [sort: non]
    ⑫ DÉFINITIONS
      l'horizon : le nombre de séances pendant lesquelles une position est
        tenue si ni l'objectif de gain ni la perte acceptée ne sont atteints
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le SL : la perte acceptée qui ferme la position, une fraction du prix
        d'entrée — 0,025 vaut −2,5 %.
      le TP : l'objectif de gain qui ferme la position, une fraction du prix
        d'entrée — 0,040 vaut +4 %.
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    if txt is None:
        return defaut
    avec_signe_pourcent = "%" in str(txt)
    s = str(txt).strip().replace(",", ".").replace("%", "").replace(" ", "")
    if not s:
        return defaut
    try:
        d = abs(decimal.Decimal(s))
    except (decimal.InvalidOperation, ValueError):
        return defaut
    if not d.is_finite():          # « nan », « inf » : rendus comme avant, pour que CONTRATS A3 les voie
        return float(d)
    # A-547 (31-10-2026) : un texte qui porte « % » est un POURCENT, quelle que soit sa taille — « -0.6% » vaut 0,006.
    if avec_signe_pourcent:
        return float(d / 100)
    return float(d / 100) if d >= 1 else float(d)


def seuil_de_la_fiche(fiche, champ):
    """Rend l'objectif de gain ou la perte acceptée d'une fiche, en fraction positive : LA lecture unique (A-548).

    ① RÔLE — Lire `tp` ou `sl` d'une fiche du registre des stratégies, refuser ce qui est illisible ou mal signé, et
      rendre la fraction que les calculs emploient. Trois programmes lisaient ces deux cases de trois façons
      différentes ; ils appellent tous celle-ci depuis le 31-10-2026.
    ② CONTEXTE D'APPEL — `porte_0`, `jouer` et `juger` de ce programme ; `_seuils` de
      `programmes/JUGER_SUR_8_CRITERES.py` (le juge à 8 critères) ; `reglages_du_registre` de
      `programmes/TENIR_LES_POSITIONS.py` (le programme du soir, qui ouvre et ferme les positions simulées).
    ③ ENTRÉE — `fiche` : un dictionnaire de champs (ligne du registre, ou fiche construite) · `champ` : « tp » ou « sl ».
    ④ CONDITIONS D'ENTRÉE — `champ` vaut « tp » ou « sl » ; sinon ValueError.
    ⑤ SORTIE — UNE valeur : la fraction positive. Exemples réels : C5E10-QA-V1, `tp` « +4.0% » → 0,04, `sl` « -2.5% »
      → 0,025 ; C1-004, `sl` « -0.6% » → 0,006.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le texte par `pourcent` ; illisible ou vide → refus « <champ> illisible » · ② refuser une
      valeur qui n'est pas un nombre FINI et STRICTEMENT POSITIF (« nan% », « -inf% », « 0% ») · ③ refuser un
      objectif de gain écrit avec un signe moins, et une perte acceptée écrite avec un signe plus · ④ rendre la fraction.
    ⑦ UNITÉ — Elle reçoit un POURCENT écrit à la main (« +4.0% ») ou une fraction (0.04) et rend une FRACTION : 0,04
      vaut 4 %.
    ⑧ POURQUOI — Deux implémentations d'une même chose divergent toujours (R-708) : le 31-10-2026, le juge lisait
      « -0.6% » comme 0,6 (60 %), le juge à 8 critères comme 0,006 en levant sur une case vide, et le programme du
      soir comme 0,006 en gardant le signe de l'objectif. Le signe se contrôle ICI parce que seule cette fonction sait
      quelle case elle lit (A-547 ④ : « le traducteur refuse un objectif négatif et un stop positif »). Un seuil sans
      signe est accepté, comme avant : refuser l'absence de signe serait une convention nouvelle (A-548), non décidée.
      Un seuil infini, indéfini ou nul est refusé depuis le 31-10-2026 (relecteur de la version B, défaut D7) : la
      porte acceptait « nan% » (un stop qui ne se déclenche jamais, toute comparaison avec nan étant fausse) et
      « 0% » (un stop au prix d'achat) ; `float` lit « nan » et « inf » sans erreur, et `pourcent` en prend la valeur
      absolue, d'où « -inf% » rendu +inf.
    ⑨ CE QUI CLOCHE — ① Un nombre sans « % » est encore deviné (⑨ ① de `pourcent`, convention d'A-548 à décider).
      ② Le contrôle du signe ne voit que le PREMIER caractère du texte : « 4 % - » passerait, puis serait illisible.
      ③ Aucune borne haute : « +150% » rend 1,5 (A-548). ④ Quatre lectures de `tp`/`sl` ne passent pas par ici
      (relecteur de la version B, défaut D4, BACKLOG A-548) : elles ne refusent ni « nan% » ni « 0% ».
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError avec le motif (champ, texte lu).
      [sort: non]
    """
    if champ not in ("tp", "sl"):
        raise ValueError("seuil_de_la_fiche : champ %r inconnu, attendu « tp » ou « sl »" % (champ,))
    texte = fiche.get(champ)
    v = pourcent(texte)
    if v is None:
        raise ValueError("%s illisible : lu %r" % (champ, texte))
    if not (math.isfinite(v) and v > 0):
        raise ValueError("%s hors des bornes : lu %r — un seuil est un nombre fini et non nul" % (champ, texte))
    debut = str(texte).strip()[:1]
    if champ == "tp" and debut == "-":
        raise ValueError("tp mal signé : lu %r — un objectif de gain s'écrit sans signe moins (A-547)" % (texte,))
    if champ == "sl" and debut == "+":
        raise ValueError("sl mal signé : lu %r — une perte acceptée s'écrit sans signe plus (A-547)" % (texte,))
    return v


def seuil_de_la_fiche_ou_aucun(fiche, champ):
    """Lit `tp` ou `sl` comme `seuil_de_la_fiche`, en acceptant de plus « sans stop » pour `sl`, « sans objectif » et une vente sur signal pour `tp`.

    ① RÔLE — LA lecture d'un seuil pour les lecteurs du juge qui ACCEPTENT une version sans stop : la porte 0, la
      lecture du jeu et `jouer` (la moulinette joue ses versions par `jouer`).
    ② CONTEXTE D'APPEL — `porte_0`, `lecture_de_jeu`, `jouer` de ce programme ; `controler_fusion` de
      `programmes/JOUER_LES_VERSIONS.py`, et `juger` depuis le 02-12-2026 (lot A645 : il juge une version sans stop,
      sans point mort). Le juge à 8 critères refuse toujours, par MOTIF_SANS_STOP_NON_JUGEABLE.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs · `champ` : « tp » ou « sl ».
    ④ CONDITIONS D'ENTRÉE — Celles de `seuil_de_la_fiche`.
    ⑤ SORTIE — UNE valeur : `COMMUN.STOP_AUCUN` si `champ` vaut « sl » et que la case porte le mot « sans stop »
      (`COMMUN.est_le_mot_du_stop_aucun`) ; une `COMMUN.VenteSurSignal` si `champ` vaut « tp » et que la case la nomme
      (« clôture > MM5 », A-645) ; `COMMUN.OBJECTIF_AUCUN` si elle porte « sans objectif » (A-1666) ; sinon ce que rend `seuil_de_la_fiche`. Exemples : C5E10-QA-V1, `sl`
      « -2.5% » → 0,025 ; une version de la moulinette, `sl` « sans stop » → STOP_AUCUN ; `tp` « sans stop » → refus.
      [rend: 1]
    ⑥ TRAITEMENT — ① « sl » et le mot : rendre la sentinelle · ② « tp » et le mot : sa sentinelle ; « tp » et une vente sur signal : la rendre · ③ sinon
      déléguer à `seuil_de_la_fiche`.
    ⑦ UNITÉ — Une FRACTION du prix d'entrée, ou la valeur sans nombre.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC du 19-10-2026 à 20h22 (A-541) : la moulinette essaie le stop « sans stop ».
      Même forme que `lire_horizon_ou_aucune` pour « aucune » (contrat du lot 0) : la lecture stricte ne change pas,
      un lecteur qui accepte le cas l'appelle explicitement. Le programme du soir lit le registre par
      `seuil_de_la_fiche` : il continue de refuser « sans stop » (A-645, garde-fou : aucune fiche VIVANTE ne reçoit
      une sortie que le soir ne sait pas tenir).
    ⑨ CE QUI CLOCHE — Un champ après l'autre : une fiche sans objectif, sans stop et sans durée est refusée par `porte_0`. Une fiche
      ne porte pas à la fois un objectif et une vente sur signal (choix proposé, à valider par Jean-Luc).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError comme `seuil_de_la_fiche`.
      [sort: non]
    """
    if champ == "sl" and est_le_mot_du_stop_aucun(fiche.get("sl")):
        return STOP_AUCUN
    # « SANS OBJECTIF » (A-1666, décision de Jean-Luc du 27-12-2026 à 19h00) : la règle vend au bout de sa durée.
    if champ == "tp" and est_le_mot_de_l_objectif_aucun(fiche.get("tp")):
        return OBJECTIF_AUCUN
    # LA VENTE SUR SIGNAL (A-645, décision de Jean-Luc du 25-12-2026 à 14h19) : « clôture > MM5 » à la place de l'objectif.
    if champ == "tp" and lire_vente_sur_signal(fiche.get("tp")) is not None:
        return lire_vente_sur_signal(fiche.get("tp"))
    return seuil_de_la_fiche(fiche, champ)


def bornes_de_la_periode(texte):
    """Lit la case `periode` d'une fiche : ses deux bornes, ou le motif qui la refuse. LA lecture de la période.

    ① RÔLE — Lire « AAAA-MM-JJ -> AAAA-MM-JJ » une seule fois pour toute la chaîne : forme, dates du calendrier, ordre.
    ② CONTEXTE D'APPEL — `porte_0` (chaque fiche, période non vide) ; `manques_du_contrat` de
      programmes/CONTRATS_DES_FICHIERS.py (années de la période, contrôle des frais).
    ③ ENTRÉE — `texte` : la case `periode`, telle qu'écrite au registre (None ou vide admis).
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — DEUX valeurs : le couple (début, fin) en textes « AAAA-MM-JJ », ou None ; le motif du refus en texte, ou
      None. Texte vide : (None, None). Période lisible : ((début, fin), None). Exemples réels : C5-EI-PARAMS
      « 2024-04-29 -> 2026-03-11 » → (('2024-04-29', '2026-03-11'), None) ; « banane » → (None, "periode illisible :
      lu 'banane', attendu « AAAA-MM-JJ -> AAAA-MM-JJ »").
      [rend: 2]
    ⑥ TRAITEMENT — ① retirer les blancs ; vide : (None, None) · ② la forme, sinon « periode illisible » · ③ chaque date
      au calendrier, sinon « periode impossible » · ④ début ≤ fin, sinon « periode INVERSEE ».
    ⑦ UNITÉ — Des dates AAAA-MM-JJ.
    ⑧ POURQUOI — Extraite de `porte_0` le 19-11-2026, mot pour mot (mêmes motifs, même ordre) : le contrat de stratégie
      relisait la période par `split("->")` pour choisir les années à contrôler (relecteur neuf du contrat, M2 ②),
      et `porte_0` ne rend ses bornes que si la fiche entière passe. Une seule lecture (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    _p = (texte or "").strip()
    if not _p:
        return None, None
    # une periode presente mais mal formee ne vaut pas mieux qu'absente
    # LE FORMAT SE VERIFIE VRAIMENT, ET LE MESSAGE MONTRE CE QU'IL A LU.
    _m = re.match(r"^(\d{4}-\d{2}-\d{2})\s*->\s*(\d{4}-\d{2}-\d{2})$", _p)
    if not _m:
        return None, ("periode illisible : lu %r, attendu "
                      "« AAAA-MM-JJ -> AAAA-MM-JJ »" % _p)
    # LA FORME NE SUFFIT PAS : LA DATE DOIT EXISTER. « 2024-13-45 » a la
    # bonne forme et n'est pas une date. La comparaison de CHAINES ne
    # broncherait pas : elle rendrait zero operation ou un perimetre
    # absurde, EN SILENCE — le defaut de l'inversion, un cran plus loin.
    from datetime import datetime as _dtv
    for _d in (_m.group(1), _m.group(2)):
        try:
            _dtv.strptime(_d, "%Y-%m-%d")
        except ValueError:
            return None, ("periode impossible : %r n'existe pas dans le "
                          "calendrier (lu %r)" % (_d, _p))
    if _m.group(1) > _m.group(2):
        return None, ("periode INVERSEE : lu %r — le debut est apres la "
                      "fin, aucune operation ne serait trouvee" % _p)
    return (_m.group(1), _m.group(2)), None


def porte_0(fiche):
    """Refuse une fiche incomplete AVANT tout calcul. Ne consomme aucun essai.

    ① RÔLE — Écarter une fiche dont les champs indispensables manquent ou sont
      illisibles, avant qu'un seul calcul ne soit lancé, et rendre à l'appelant les
      bornes de période qu'elle vient de valider. Refuser une fiche n'est pas
      rejeter l'idée : c'est mettre sa fiche en attente, et le compteur d'essais de
      la stratégie n'est pas entamé.
    ② CONTEXTE D'APPEL — Dans ce programme : `main`, une fois par fiche du registre restée après le tri des états
      de vie ; `calibrer`, sur la fiche de calibrage qu'il construit ; `fiche_suivie`, `lecture_de_jeu` et
      `trente_pour_cent_de_la_fiche`. Hors de ce programme (relevé par l'arbre syntaxique le 02-12-2026) :
      JOUER_LES_VERSIONS (`main`, `jouer_une`), TRIER_LES_VARIANTES (`frontiere_attendue`), JUGER_UNE_FICHE,
      CONTRATS_DES_FICHIERS (`manques_du_contrat`), COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE, EPREUVES_DE_LA_DECLINAISON.
    ③ ENTRÉE — `fiche` : un dictionnaire de champs, soit une ligne du registre des
      stratégies lue telle quelle, soit la fiche construite par `calibrer`. Les
      champs regardés sont `periode`, `indicateurs`, `univers`, `tp`, `sl`,
      `horizon` et, depuis le 30-10-2026 (A-542), les trois colonnes du signal
      `module_signal`, `fonction_signal` et `reglages_signal`.
    ④ CONDITIONS D'ENTRÉE — Aucune. Un champ absent est traité comme un champ vide.
    ⑤ SORTIE — TROIS valeurs (3), TOUJOURS, quelle que soit la fiche : un oui-ou-non, la liste des manques (des
      textes ; vide quand la fiche passe), et le couple des bornes de période (deux dates AAAA-MM-JJ) quand la
      fiche passe, `None` sinon. Une période mal formée (illisible, date inexistante, inversée) est un manque
      comme les autres, rangé EN TÊTE de la liste. Avant le 02-12-2026 (E1-D1), ce cas rendait DEUX valeurs.
      [rend: 3]
    ⑥ TRAITEMENT — ① si une période est écrite, vérifier qu'elle a la forme
      `AAAA-MM-JJ -> AAAA-MM-JJ`, que ses deux dates existent au calendrier, et que
      le début précède la fin (`bornes_de_la_periode`, la lecture unique, depuis le
      19-11-2026) · ② relever les champs obligatoires vides · ③ vérifier
      que l'objectif de gain et la perte acceptée sont des nombres lisibles ·
      ④ vérifier que l'horizon est un entier · ⑤ rendre le verdict, la liste des
      manques, et les bornes validées. Entre ② et ③, les manques du signal nommé
      (`manques_du_signal`, A-542) : une fiche qui ne nomme pas son module et sa
      fonction de signal est refusée, avec le motif « aucun signal nommé ».
      Depuis le 31-10-2026 (A-547, A-548), le ③ passe par `seuil_de_la_fiche`, la
      lecture unique, qui refuse aussi un objectif écrit avec un signe moins et une
      perte acceptée écrite avec un signe plus.
    ⑦ UNITÉ — Les bornes rendues sont deux DATES au format AAAA-MM-JJ. Les manques
      se comptent en NOMBRE DE CHAMPS.
    ⑧ POURQUOI — La période est un champ obligatoire depuis le 29-08-2026, au même
      titre que les cinq autres, parce que la frontière qui sépare la partie
      apprise de la partie jamais vue se calcule sur le calendrier de cette période.
      Sans période déclarée, le juge des stratégies prenait tout l'historique disponible, donc un
      périmètre qui bouge à chaque séance ajoutée : les chiffres changeaient sans
      que la stratégie change, et aucune comparaison dans le temps n'était possible.
      Déclarer une période a fait passer les deux stratégies suivies de « cas
      défavorable perdant » à « au-dessus du point mort », sans qu'une ligne de leur
      stratégie ne bouge.
      ET ELLE REFUSE AU LIEU D'ALERTER : une alerte après calcul se tolère, et
      l'on finit par la lire comme du bruit. Refuser avant calcul ne se tolère pas,
      et la dette se résorbe fiche par fiche, au moment où chacune devient utile.
      LA PORTE REND LES BORNES AU LIEU DE LES ÉCRIRE DANS LA FICHE : une fonction
      qui s'appelle « porte » et qui modifie ce qu'elle contrôle surprend qui la
      lit, et une fiche refusée garderait les bornes d'un appel précédent si on la
      repassait.
    ⑨ CE QUI CLOCHE —
      ① RÉPARÉ LE 02-12-2026 (E1-D1, lot E1FIX) — ELLE RENDAIT DEUX VALEURS SUR UNE PÉRIODE MAL FORMÉE ET TROIS
      PARTOUT AILLEURS, ET TOUS SES APPELANTS EN ATTENDENT TROIS. Mesuré le 20-09-2026 (période « banane » →
      « ValueError: not enough values to unpack (expected 3, got 2) », le juge s'arrêtait après 36 fiches) puis le
      02-12-2026 par l'épreuve E1 (une fiche à période illisible au registre : « CALIBRAGE PAR LE JUGE SEUL :
      ÉCHEC » de JOUER_LES_VERSIONS pour toutes les fiches). Depuis, une seule forme de sortie. Épreuve :
      tests/EPREUVES_DE_LA_PORTE_0_A_TROIS_VALEURS_Mer_02-12-2026.py.
      ② RÉPARÉ LE MÊME JOUR, PAR LE MÊME GESTE — le contrôle de période sortait avant le contrôle de présence,
      et les autres manques n'étaient pas affichés. Le motif de période est désormais le premier manque, et
      les autres suivent.
      ③ LA VALEUR `—` EST REFUSÉE, MAIS PAS `à renseigner` ÉCRIT AUTREMENT. La
      liste des textes tenus pour vides porte le tiret, le tiret cadratin et deux
      écritures de « à renseigner ». Mesuré le 20-09-2026 sur le registre réel :
      six fiches sont refusées pour `indicateurs, univers, tp, sl, horizon,
      periode`, ce qui montre que la liste fonctionne ; mais le critère épelle des
      textes au lieu de porter sur une propriété, et une septième écriture
      passerait.
      ④ ELLE NE VÉRIFIE PAS QUE L'HORIZON EST POSITIF. Un horizon de `0` ou de `-5`
      est un entier lisible et passe la porte ; `jouer` prendrait alors une tranche
      de séances vide et ne produirait aucune opération, sans dire pourquoi.
      ⑤ ELLE NE VÉRIFIE PAS QUE L'UNIVERS DÉSIGNE DES VALEURS CONNUES. Le champ est
      seulement testé non vide. Mesuré le 20-09-2026, une fiche du registre porte
      « A TRANCHER — voir etude_ref » en univers : ce texte n'est pas vide, il
      passerait ce contrôle-là.
    ⑩ EFFET — Aucun : elle ne modifie PAS la fiche reçue, ne lit ni n'écrit aucun
      fichier, ne touche pas au réseau, n'affiche rien.
    ⑪ TERMINAISON — Rend toujours la main, avec trois valeurs. Elle ne lève pas elle-même (un seuil illisible
      devient un manque). Aucun de ses appels ne termine le programme.
      [sort: non]
    ⑫ DÉFINITIONS
      l'horizon : le nombre de séances pendant lesquelles une position est
        tenue si ni l'objectif de gain ni la perte acceptée ne sont atteints
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      la partie jamais vue : la fin de la période, celle sur laquelle la
        stratégie n'a pas été réglée, et donc la seule qui prouve quelque
        chose
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige
        de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
      le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le SL : la perte acceptée qui ferme la position, une fraction du prix
        d'entrée — 0,025 vaut −2,5 %.
      le TP : l'objectif de gain qui ferme la position, une fraction du prix
        d'entrée — 0,040 vaut +4 %.
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
    """
    # une periode presente mais mal formee ne vaut pas mieux qu'absente
    # LE FORMAT SE VERIFIE VRAIMENT, ET LE MESSAGE MONTRE CE QU'IL A LU.
    # Premiere version : on cherchait « -> » et rien d'autre. « banane -> 12 »
    # passait la porte, puis la comparaison de dates s'appliquait a du texte
    # quelconque — silencieusement, puisqu'on compare des CHAINES. Et une
    # periode INVERSEE rendait zero operation sans dire pourquoi.
    _p = (fiche.get("periode") or "").strip()
    # LA LECTURE DE LA PÉRIODE VIT DANS `bornes_de_la_periode` (extraite le 19-11-2026, relecteur neuf du contrat, M2 ② :
    # le contrat de stratégie la recopiait — R-708, deux écritures d'une même chose divergent toujours). Mêmes motifs.
    _bornes_lues, _motif_periode = bornes_de_la_periode(_p)
    # UNE PÉRIODE MAL FORMÉE EST UN MANQUE COMME LES AUTRES, PAS UNE SORTIE À PART (E1-D1, lot E1FIX du 02-12-2026).
    # Avant : « return False, [_motif_periode] », DEUX valeurs là où tous les appelants en déballent TROIS ; l'épreuve
    # E1 du 02-12-2026 a mesuré qu'une seule fiche de période « banane » au registre faisait lever `main` (« ValueError:
    # not enough values to unpack (expected 3, got 2) ») et donc échouer le calibrage par le juge seul de
    # JOUER_LES_VERSIONS pour TOUTES les fiches. Le motif est rangé EN TÊTE des manques, puis la porte relève les
    # autres : une seule forme de sortie, et tous les manques d'un coup (défaut ⑨ ② d'avant).
    manq = [] if _motif_periode is None else [_motif_periode]
    manq += [c for c in CHAMPS_OBLIGATOIRES
             if (fiche.get(c) or "").strip().lower() in VIDE]
    # LA FICHE NOMME SON SIGNAL (A-542, 30-10-2026) : sans module ni fonction nommés, elle est refusée ici, jamais
    # complétée par le signal C5 comme avant. La règle s'écrit une fois, dans `manques_du_signal`.
    manq += manques_du_signal(fiche)
    # LE MOMENT D'ACHAT ET LES DONNÉES (points 5 et 9 du plan du juge, 31-10-2026) : hors des listes fermées, la fiche
    # est refusée ici, en le nommant, jamais jouée à l'ouverture en silence. La règle s'écrit une fois, dans
    # `manques_du_jeu`.
    manq += manques_du_jeu(fiche)
    # LES SEUILS SE LISENT PAR LA LECTURE UNIQUE (A-548, 31-10-2026) : illisible ou mal signé, la fiche est refusée ici.
    # « sans stop » est lisible depuis le 11-11-2026 (A-541, mission VENTE) : `seuil_de_la_fiche_ou_aucun`.
    for c in ("tp", "sl"):
        if c not in manq:
            try:
                seuil_de_la_fiche_ou_aucun(fiche, c)
            except ValueError as _e_seuil:
                manq.append(str(_e_seuil))
    # L'HORIZON SE LIT PAR LA MEME FONCTION QUE LE PROGRAMME DU SOIR (defaut 4 de
    # A-491, 28-09-2026) : l'ancienne lecture refusait « 20j » et acceptait « 0 ».
    # DEPUIS LE 11-11-2026 (plan V7, bloc 4), « aucune » (aucune durée maximale) est lisible : la vente unique
    # (`MODULE_POSITIONS.vendre`) et le programme du soir la traitent.
    if "horizon" not in manq and lire_horizon_ou_aucune(fiche.get("horizon")) is None:
        manq.append("horizon illisible")
    # SANS OBJECTIF, SANS STOP ET SANS DURÉE, ON NE VENDRAIT JAMAIS (A-1666, 27-12-2026) : refusée ici, avant tout calcul.
    if not manq and ne_vendrait_jamais(*(seuil_de_la_fiche_ou_aucun(fiche, c) for c in ("tp", "sl")),
                                       lire_horizon_ou_aucune(fiche.get("horizon"))):
        manq.append(MOTIF_NE_VENDRAIT_JAMAIS)
    # LA PORTE REND LES BORNES QU'ELLE VIENT DE VALIDER. Sans cela, main()
    # redecoupait le champ a la main alors que la porte venait de le lire
    # proprement — DEUX lectures du meme champ, sous deux formes. A-308 en germe.
    # ELLE LES RETOURNE, ELLE N'ECRIT PAS DANS LA FICHE.
    # Premiere version : la porte rangeait les bornes dans le dictionnaire
    # recu. Ca marchait, mais une fonction qui s'appelle « porte » et qui ECRIT
    # dans ce qu'elle controle surprend qui la lit — et une fiche refusee
    # gardait les bornes d'un appel precedent si on la repassait.
    _b = _bornes_lues if (not manq and _p) else None
    return (not manq), manq, _b


# ══ LE COMPTE DES ESSAIS (lot S_kk, étape D, 05-11-2026) ═════════════════════════════════════════════════════════════
# Quatre LECTURES extraites, chacune écrite UNE fois et appelée par son ancien appelant ET par `lecture_de_jeu` (R-708 :
# deux implémentations d'une même chose divergent toujours) ; puis la lecture de jeu, le compteur de versions et k à la
# date d'une déclaration. Décision de Jean-Luc du 05-11-2026 à 13h40 (Q-G5, « 1 ») : k compte chaque VERSION QUI CHANGE
# UN CALCUL, en comparant une ligne « à la ligne précédente de la même stratégie ».


def mnemoniques_de_l_univers(texte):
    """Rend les mnémoniques d'un univers écrit, dans l'ordre : LA lecture de la case `univers`.

    ① RÔLE — Découper la case `univers` d'une fiche en mnémoniques, une seule fois pour tout le juge.
    ② CONTEXTE D'APPEL — `jouer` (une fois par fiche jouée), `juger` (une fois, pour le hasard « valeur ») et
      `lecture_de_jeu` (une fois par ligne lue).
    ③ ENTRÉE — `texte` : la case `univers`, telle qu'écrite au registre.
    ④ CONDITIONS D'ENTRÉE — `texte` est un texte (une case absente lève, comme avant l'extraction).
    ⑤ SORTIE — UNE valeur : la liste des mnémoniques, en majuscules, sans blancs ni case vide. Exemple réel :
      C5-EI-PARAMS, « TTE,ENGI,VIE,EN,FGR,AIR,SAF,HO,DSY » → ['TTE', 'ENGI', …, 'DSY'], 9 mnémoniques.
      [rend: 1]
    ⑥ TRAITEMENT — couper aux virgules, retirer les blancs, mettre en majuscules, écarter les morceaux vides.
    ⑦ UNITÉ — Des mnémoniques.
    ⑧ POURQUOI — `jouer` et `juger` écrivaient chacun cette lecture, et le prototype du superviseur la recopiait une
      troisième fois (superviseur R-759 du 05-11-2026, §3.2) : une seule écriture, sinon elles divergent (R-708).
    ⑨ CE QUI CLOCHE — L'ORDRE est gardé : c'est à l'appelant de prendre un ensemble s'il compare (`lecture_de_jeu`
      le fait). Un doublon (« TTE,TTE ») est gardé deux fois.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève AttributeError si `texte` n'est pas un texte.
      [sort: non]
    """
    return [x.strip().upper() for x in texte.split(",") if x.strip()]


# LE RÉGLAGE QUI DIT SI LE SOIR TIENT UNE FICHE SANS DURÉE (« aucune ») — question à Jean-Luc (superviseur R-759 du
# 12-11-2026, §4) : le bloc 4 suffit-il pour dire que « le soir sait lire aucune » (A-645 : « aucune fiche VIVANTE ne
# reçoit AUCUNE avant que le soir sache la lire (A-644) », A-644 À FAIRE) ? Le réglage se LIT dans ce fichier, sous la
# racine ; marqué À DÉCIDER ; tout ce qui n'est pas exactement « accepter » (fichier absent, ligne absente, autre mot)
# vaut REFUSER, la valeur la plus stricte.
FICHIER_DES_REGLAGES_DU_SOIR = os.path.join("donnees", "REGLAGES_DU_SOIR.csv")
REGLAGE_HORIZON_AUCUNE_AU_SOIR = "horizon_aucune_au_soir"
MOTIF_SANS_STOP_AU_SOIR = (
    "sans stop : le soir ne sait pas tenir une position sans stop (garde-fou d'A-645 ; « sans stop » est un réglage "
    "du laboratoire, A-541)")
MOTIF_VENTE_SUR_SIGNAL_AU_SOIR = (
    "vente sur signal : le soir ne sait pas suivre une position vendue sur signal (garde-fou d'A-645 ; c'est un réglage du "
    "laboratoire)")
MOTIF_PRIX_FIXE_AU_SOIR = (
    "achat à prix fixé : le soir achète à l'ouverture, il ne sait pas tenir un ordre à prix fixé (A-1666 ; c'est un réglage du "
    "laboratoire)")
MOTIF_SANS_OBJECTIF_AU_SOIR = (
    "sans objectif : le soir ne sait pas tenir une position sans objectif (A-1666 ; « sans objectif » est un réglage du "
    "laboratoire)")
MOTIF_AUCUNE_AU_SOIR = (
    "horizon « aucune » refusé au soir : réglage « %s » de %s ≠ « accepter » (À DÉCIDER par Jean-Luc : le bloc 4 "
    "suffit-il pour dire que le soir sait lire « aucune », A-644 ?)" % (REGLAGE_HORIZON_AUCUNE_AU_SOIR,
                                                                       FICHIER_DES_REGLAGES_DU_SOIR))


def soir_accepte_aucune(racine):
    """Dit si le soir tient une fiche à l'horizon « aucune » : lit le réglage, refuse par défaut.

    ① RÔLE — Lire, à un seul endroit, le réglage À DÉCIDER qui ouvre ou ferme le soir à l'horizon « aucune ».
    ② CONTEXTE D'APPEL — `lecture_du_soir`, pour une fiche dont l'horizon est « aucune ».
    ③ ENTRÉE — `racine` : la racine du dépôt (ou d'une copie).
    ④ CONDITIONS D'ENTRÉE — Aucune : un fichier absent ou illisible est un cas prévu.
    ⑤ SORTIE — UNE valeur : vrai seulement si `donnees/REGLAGES_DU_SOIR.csv` porte une ligne
      `horizon_aucune_au_soir` dont la `valeur`, sans blancs de bord et en minuscules, vaut « accepter » ; faux sinon.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le fichier par `lire_csv` · ② chercher la ligne du réglage · ③ comparer sa valeur.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Demande du Chat du 12-11-2026 (tour 2 de la mission VENTE), d'après le superviseur R-759 du même
      jour : la décision revient à Jean-Luc ; en attendant, le code la lit dans un fichier (un seuil ou un réglage se
      lit, il ne s'écrit pas dans le code) et prend la valeur la plus stricte.
    ⑨ CE QUI CLOCHE — Le fichier n'est pas déclaré au contrat des fichiers (le programme des contrats) :
      un seul lecteur, celui-ci. Une faute de frappe dans la valeur ferme le soir à « aucune » sans le dire ailleurs
      que dans le motif de refus.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    lignes = lire_csv(os.path.join(racine, FICHIER_DES_REGLAGES_DU_SOIR))
    if not isinstance(lignes, list):
        return False
    return any((l.get("reglage") or "").strip() == REGLAGE_HORIZON_AUCUNE_AU_SOIR
               and (l.get("valeur") or "").strip().lower() == "accepter" for l in lignes)


def lecture_du_soir(racine, fiche):
    """Rend l'objectif, le stop et l'horizon d'une fiche TELS QUE LE SOIR LES EXÉCUTE, ou lève un refus nommé.

    ① RÔLE — LA lecture d'une fiche par le circuit du soir : la porte (`fiche_suivie`) et l'exécution
      (`reglages_du_registre` de `programmes/TENIR_LES_POSITIONS.py`) l'appellent toutes les deux, si bien qu'une fiche
      suivie est une fiche réglée, et réciproquement, par construction.
    ② CONTEXTE D'APPEL — `fiche_suivie` (donc le détecteur des signaux et le teneur des positions) ; `reglages_du_registre`.
    ③ ENTRÉE — `racine` : la racine du dépôt (pour le réglage du soir) · `fiche` : une ligne du registre des stratégies.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — TROIS valeurs : `tp` et `sl` en FRACTIONS (0,04 et 0,025 pour C5E10-QA-V1), l'horizon (entier de
      séances, `COMMUN.HORIZON_AUCUNE` si le réglage du soir l'accepte, ou None s'il est illisible — comme avant le
      12-11-2026 : la porte `porte_0` refuse déjà un horizon illisible, et le teneur garde son garde-fou
      `horizons_illisibles`).
      [rend: 3]
    ⑥ TRAITEMENT — ⓪ achat à prix fixé → refus MOTIF_PRIX_FIXE_AU_SOIR (A-1666) · ① stop « sans stop » → refus MOTIF_SANS_STOP_AU_SOIR ; objectif remplacé par une vente sur signal →
      refus MOTIF_VENTE_SUR_SIGNAL_AU_SOIR (A-645, 25-12-2026) ; « sans objectif » → refus MOTIF_SANS_OBJECTIF_AU_SOIR (A-1666) · ② `seuil_de_la_fiche` (strict) pour tp et sl
      · ③ horizon par `lire_horizon_ou_aucune` : « aucune » → refus MOTIF_AUCUNE_AU_SOIR sauf si `soir_accepte_aucune`.
    ⑦ UNITÉ — Fractions ; séances.
    ⑧ POURQUOI — Défaut D1 du relecteur neuf du 11-11-2026 (23h56) : après l'ajout de « sans stop » au laboratoire,
      `porte_0` (donc `fiche_suivie`) laissait passer une fiche VIVANTE sans stop, que `reglages_du_registre` écartait
      en silence — deux positions EN_ATTENTE le soir de la faute, l'arrêt « seuils inconnus » un soir plus tard. Le
      superviseur R-759 du 12-11-2026 : « UNE fonction, `lecture_du_soir(fiche)` […] appelée par les DEUX lecteurs du
      soir » ; une garde ajoutée dans le seul teneur serait une rustine (le détecteur ne la verrait pas, R-708).
      `porte_0` garde le sens « laboratoire » : `JOUER_LES_VERSIONS` doit laisser passer une version sans stop.
    ⑨ CE QUI CLOCHE — le programme de mesure de la performance du soir (MESURER_LA_PERFORMANCE…, l. 2161) lit encore le stop à sa
      façon : troisième lecteur du soir, proposé au BACKLOG (note de la mission VENTE). Un horizon illisible est rendu
      None et non refusé ici (comportement du soir d'avant, gardé ; le calibrage du teneur lit des registres sans
      colonne horizon) : la propriété « suivie ⇔ réglée » ne vaut donc que pour les fiches qui passent `porte_0`.
    ⑩ EFFET — Lit le réglage du soir (fichier), pour une fiche « aucune » seulement.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError avec le motif.
      [sort: non]
    """
    if lire_achat_a_prix_fixe(fiche.get("entree")) is not None:
        raise ValueError(MOTIF_PRIX_FIXE_AU_SOIR)
    if est_le_mot_du_stop_aucun(fiche.get("sl")):
        raise ValueError(MOTIF_SANS_STOP_AU_SOIR)
    if lire_vente_sur_signal(fiche.get("tp")) is not None:
        raise ValueError(MOTIF_VENTE_SUR_SIGNAL_AU_SOIR)
    if est_le_mot_de_l_objectif_aucun(fiche.get("tp")):
        raise ValueError(MOTIF_SANS_OBJECTIF_AU_SOIR)
    tp, sl = seuil_de_la_fiche(fiche, "tp"), seuil_de_la_fiche(fiche, "sl")
    h = lire_horizon_ou_aucune(fiche.get("horizon", ""))
    if h is HORIZON_AUCUNE and not soir_accepte_aucune(racine):
        raise ValueError(MOTIF_AUCUNE_AU_SOIR)
    return tp, sl, h


def mnemoniques_absents_du_referentiel(codes, mnemo):
    """Rend les mnémoniques d'un univers que le référentiel des valeurs ne connaît pas : LA règle « univers connu ».

    ① RÔLE — Dire, une seule fois pour le soir et pour le contrat de stratégie, quels codes d'un univers manquent au
      référentiel.
    ② CONTEXTE D'APPEL — `fiche_suivie` (garde du soir) ; `manques_du_contrat` de programmes/CONTRATS_DES_FICHIERS.py.
    ③ ENTRÉE — `codes` : la liste lue par `mnemoniques_de_l_univers` · `mnemo` : la table du référentiel
      (`table_mnemoniques`), mnémonique → clé de valeur.
    ④ CONDITIONS D'ENTRÉE — `mnemo` admet l'opérateur « in ».
    ⑤ SORTIE — UNE valeur : la liste des codes absents, dans l'ordre de l'univers (vide si tous sont connus). Exemple
      réel (19-11-2026) : MA200-S1, univers « A TRANCHER — voir etude_ref » → ['A TRANCHER — VOIR ETUDE_REF'].
      [rend: 1]
    ⑥ TRAITEMENT — garder chaque code qui n'est pas dans `mnemo`.
    ⑦ UNITÉ — Des mnémoniques.
    ⑧ POURQUOI — Extraite de `fiche_suivie` le 19-11-2026 : le contrat de stratégie recopiait la même compréhension de
      liste (relecteur neuf du contrat, M2 ①) ; R-708, deux écritures d'une même chose divergent toujours.
    ⑨ CE QUI CLOCHE — PREPARER (programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py, `main`) garde SA
      règle, plus stricte : elle exclut aussi les valeurs « hors univers » du référentiel (MT, A-410) et refuse un code
      répété. Les deux règles divergent ; l'aligner change ce que le soir suit : À DÉCIDER par Jean-Luc, non fait ici.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return [c for c in codes if c not in mnemo]


def fiche_suivie(racine, fiche, mnemo, cours=None, lecture=None):
    """Dit si le soir peut suivre une fiche : le signal et les valeurs qu'elle déclare, ou le motif de son refus.

    ① RÔLE — LE seul critère de la garde du soir (« une fiche que le juge refuse ne reçoit pas de signal »), pour le
      détecteur ET pour le teneur des positions.
    ② CONTEXTE D'APPEL — `programmes/DETECTER_LES_SIGNAUX_GITHUB.py`, `fiches_du_soir` (quelles fiches donnent leur
      signal et leur univers) ; `programmes/TENIR_LES_POSITIONS.py`, `tenir_pour_de_vrai` (quelles fiches reçoivent
      les signaux du jour). Les deux l'appellent pour chaque fiche VIVANTE à univers non vide, avec les cours et la
      lecture du soir depuis le 10-12-2026.
    ③ ENTRÉE — `racine` : la racine du dépôt · `fiche` : la ligne du registre des stratégies (la dernière d'un
      identifiant) · `mnemo` : la table du référentiel des valeurs, mnémonique → clé de valeur (`table_mnemoniques`) ·
      `cours`, `lecture` : les deux rendus de `lire_par_le_lecteur` sur les cours du soir, ou None (depuis le
      10-12-2026 ; ils ne servent qu'à l'univers « composition du jour »).
    ④ CONDITIONS D'ENTRÉE — La fiche porte `univers`.
    ⑤ SORTIE — TROIS valeurs : le signal (`SignalNomme`), la liste des clés de valeurs de l'univers, None — si la
      fiche est suivie ; sinon None, None, et le motif du refus (texte). Exemple mesuré le 10-12-2026 sur le cours
      maître (séance du 2026-12-09) : une fiche à l'univers « COMPOSITION DU JOUR » rend les 39 clés que
      `valeurs_jouees` rend à la moulinette (les 40 du CAC 40 moins ArcelorMittal, hors univers par décision A-410).
      [rend: 3]
    ⑥ TRAITEMENT — ① `porte_0` : refus avec ses motifs · ①bis `lecture_du_soir` (depuis le 12-11-2026) : refus avec
      son motif (« sans stop », « aucune » non accepté au soir) · ② `signal_de_la_fiche` : refus si elle lève ValueError ·
      ②bis (10-12-2026) l'univers « composition du jour » se reconnaît par `est_la_composition_du_jour` et se traduit
      par `valeurs_jouees`, LES DEUX LECTURES DE LA MOULINETTE ET DU JUGE ; sans lecture qui dit la composition, ou
      sans aucune valeur jouée, la fiche est refusée, motif dit · ③ sinon, chaque mnémonique de l'univers doit être au
      référentiel (`mnemoniques_absents_du_referentiel`), sinon la fiche ENTIÈRE est refusée, mnémonique(s)
      nommé(s) — inchangé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le critère était écrit deux fois (détecteur de C, `refus_du_juge` du teneur de A) et divergeait :
      RELU Cowork ab8fc49f du 11-11-2026, LC-1 — avec un univers « TTE,ZZZ », le détecteur disait la fiche « PAS
      suivie » et le teneur lui ouvrait quand même des positions sur TOTALENERGIES (A-706 ④ non tenu). Deux
      implémentations d'une même chose divergent toujours (R-708). Elle vit DANS LE JUGE, pas au contrat : elle
      rejoue la porte et la lecture du signal du juge, et le contrat ne porte que des déclarations de champs.
      LA COMPOSITION DU JOUR (10-12-2026, cause 4 du test d'arrivée, A-1372 ; méthode A-923, décision de Jean-Luc du
      19-11-2026 à 19h09 : aucune ligne de code par stratégie) : le soir refusait « mnémonique(s) absent(s) du
      référentiel : COMPOSITION DU JOUR », alors que la moulinette et le juge connaissent ce mot depuis le lot UNIVERS2
      (02-12-2026). Le soir accepte maintenant tout univers que la moulinette accepte, PAR LE MÊME LECTEUR (R-708 :
      deux écritures d'une même chose divergent toujours) ; la valeur n'est achetée que si elle est dans le CAC 40 le
      jour du signal, ce que le détecteur contrôle déjà (`dans_l_indice`).
    ⑨ CE QUI CLOCHE — Une autre exception que ValueError, levée par le module de signal, n'est pas un refus : elle
      remonte (une vraie panne, pas une fiche mal écrite), et arrête l'appelant. Un appelant qui ne passe pas la
      lecture voit toute fiche « composition du jour » refusée (motif dit) : c'est le sens prudent. La garde M (données
      manquantes de la composition, `garde_composition`) n'est pas rejouée au soir : elle juge une période, le soir
      une séance.
    ⑩ EFFET — `signal_de_la_fiche` charge (exécute) le module de signal de la fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ce que lève le module de signal (hors ValueError).
      [sort: non]
    """
    porte = porte_0(fiche)
    if not porte[0]:
        return None, None, "porte du juge : " + " ; ".join(map(str, porte[1]))
    # LA LECTURE DU SOIR, LA MÊME QUE CELLE DE L'EXÉCUTION (`reglages_du_registre`) : défaut D1 de la mission VENTE,
    # marche du superviseur R-759 du 12-11-2026. `porte_0` est la porte du LABORATOIRE (« sans stop » y passe).
    try:
        lecture_du_soir(racine, fiche)
    except ValueError as e:
        return None, None, "lecture du soir : " + str(e)
    try:
        sig = signal_de_la_fiche(racine, fiche)
    except ValueError as e:
        return None, None, str(e)
    # L'UNIVERS « COMPOSITION DU JOUR » SE LIT COMME À LA MOULINETTE (10-12-2026, A-1372 cause 4 ; R-708) : le mot par
    # `est_la_composition_du_jour`, les valeurs par `valeurs_jouees`. Un univers écrit garde le chemin d'avant.
    try:
        composition = est_la_composition_du_jour(fiche["univers"])
        if composition:
            valeurs = valeurs_jouees(fiche, cours if cours is not None else {}, mnemo, lecture)[0]
    except ValueError as e:
        return None, None, "univers : " + str(e)
    if composition:
        if not valeurs:
            return None, None, ("univers « %s » : aucune valeur jouée dans les cours du soir"
                                % fiche["univers"].strip())
        return sig, valeurs, None
    codes = mnemoniques_de_l_univers(fiche["univers"])
    inconnus = mnemoniques_absents_du_referentiel(codes, mnemo)
    if inconnus:
        return None, None, "mnémonique(s) absent(s) du référentiel : " + ", ".join(inconnus)
    return sig, [mnemo[c] for c in codes], None


def cle_d_entree(texte):
    """Rend la clé sous laquelle le juge cherche un moment d'achat dans `ENTREES_JOUABLES`.

    ① RÔLE — LA lecture de la case `entree` en clé : majuscules, sans espace ni souligné.
    ② CONTEXTE D'APPEL — `manques_du_jeu` (une fois par fiche) et `lecture_de_jeu` (une fois par ligne jouable).
    ③ ENTRÉE — `texte` : la case `entree`, déjà débarrassée de ses blancs de bord par l'appelant.
    ④ CONDITIONS D'ENTRÉE — `texte` est un texte.
    ⑤ SORTIE — UNE valeur : la clé. Exemples réels : « Open J+1 » → « OPENJ+1 » ; « DÉFAUT » → « DÉFAUT ».
      [rend: 1]
    ⑥ TRAITEMENT — majuscules, puis retrait des espaces et des soulignés.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Copiée par le prototype du superviseur depuis `manques_du_jeu` (R-708).
    ⑨ CE QUI CLOCHE — « DEFAUT » sans accent ne donne pas « DÉFAUT » (⑨ ① de `manques_du_jeu`).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return texte.upper().replace(" ", "").replace("_", "")


def moment_d_achat(texte):
    """Rend le moment d'achat qu'une case `entree` nomme, ou None s'il n'est pas jouable.

    ① RÔLE — LA lecture de cette case pour le jeu et l'empreinte ; `manques_du_jeu` lit par les deux mêmes lecteurs (R-708).
    ② CONTEXTE D'APPEL — `achat_de_la_fiche`, `lecture_de_jeu`.
    ③ ENTRÉE — `texte` : la case.
    ④ CONDITIONS D'ENTRÉE — un texte, sans blancs de bord.
    ⑤ SORTIE — UNE valeur : « ouverture du lendemain », un `COMMUN.AchatAPrixFixe`, ou None (« CLOSE », « INTRADAY »).
      [rend: 1]
    ⑥ TRAITEMENT — `COMMUN.lire_achat_a_prix_fixe`, sinon la liste fermée `ENTREES_JOUABLES`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1666 (27-12-2026) : un prix fixé porte un nombre, une liste de clés ne peut pas l'écrire.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return lire_achat_a_prix_fixe(texte) or ENTREES_JOUABLES.get(cle_d_entree(texte))


def achat_de_la_fiche(fiche):
    """Rend l'achat à prix fixé d'une fiche, ou None pour un achat à l'ouverture du lendemain.

    ① RÔLE — Ce que `jouer_une_entree` et `mecanique_du_tirage` attendent dans leur argument `achat`.
    ② CONTEXTE D'APPEL — `jouer`, `juger`, `_reglages_du_jeu` de JUGER_UNE_FICHE, `main` de JOUER_LES_VERSIONS.
    ③ ENTRÉE — `fiche` : une fiche jouable.
    ④ CONDITIONS D'ENTRÉE — elle a passé `manques_du_jeu` : un moment inconnu serait lu comme l'ouverture.
    ⑤ SORTIE — UNE valeur : un `COMMUN.AchatAPrixFixe`, ou None.
      [rend: 1]
    ⑥ TRAITEMENT — `moment_d_achat`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — None garde les appels d'avant à l'identique.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    achat = moment_d_achat((fiche.get("entree") or "").strip())
    return achat if isinstance(achat, AchatAPrixFixe) else None


def reglages_du_texte(texte):
    """Rend les réglages d'un signal lus dans la case `reglages_signal` : LA lecture JSON de cette case.

    ① RÔLE — Traduire la case `reglages_signal` en dictionnaire, une seule fois pour tout le juge.
    ② CONTEXTE D'APPEL — `manques_du_signal` (case non vide), `signal_de_la_fiche` et `lecture_de_jeu`.
    ③ ENTRÉE — `texte` : la case, ou None.
    ④ CONDITIONS D'ENTRÉE — Aucune : None ou vide au sens de `VIDE` rend {}.
    ⑤ SORTIE — UNE valeur : ce que rend `json.loads` (un dictionnaire pour une case valide), {} pour une case vide.
      Exemple réel : C5-EI-PARAMS, case vide → {} ; « {"periode_cci": 20} » → {'periode_cci': 20}.
      [rend: 1]
    ⑥ TRAITEMENT — retirer les blancs de bord ; vide → {} ; sinon `json.loads`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge l'écrivait deux fois (`manques_du_signal`, `signal_de_la_fiche`) et le prototype une
      troisième (R-708).
    ⑨ CE QUI CLOCHE — Elle ne vérifie pas que le résultat est un objet : `manques_du_signal` le fait.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (json) sur un texte illisible.
      [sort: non]
    """
    t = (texte or "").strip()
    return json.loads(t) if t.lower() not in VIDE else {}


def donnees_du_texte(texte):
    """Rend les données demandées par une fiche, lues dans la case `donnees_demandees`.

    ① RÔLE — LA lecture de la case `donnees_demandees` : chaque donnée, séparée par « , », « ; » ou « + ».
    ② CONTEXTE D'APPEL — `manques_du_jeu` (case non vide) et `lecture_de_jeu`.
    ③ ENTRÉE — `texte` : la case, texte.
    ④ CONDITIONS D'ENTRÉE — `texte` est un texte.
    ⑤ SORTIE — UNE valeur : la liste des données, en minuscules, sans morceau vide. Exemple réel : « cours » → ['cours'].
      [rend: 1]
    ⑥ TRAITEMENT — couper aux séparateurs, retirer les blancs, minuscules, écarter le vide.
    ⑦ UNITÉ — Des noms de données.
    ⑧ POURQUOI — Copiée par le prototype depuis `manques_du_jeu` (R-708).
    ⑨ CE QUI CLOCHE — L'ordre et les doublons sont gardés : `lecture_de_jeu` prend un ensemble.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [x.strip().lower() for x in re.split(r"[,;+]", texte) if x.strip()]


class _FicheLue(dict):
    """Une fiche qui retient les cases qu'on y lit, sans la recopier.

    ① RÔLE — Dire quelles cases `porte_0` a examinées sur une ligne refusée.
    ② CONTEXTE D'APPEL — `lecture_de_jeu`, une fois par ligne.
    ③ ENTRÉE — `fiche` : le dictionnaire lu ; il n'est PAS copié, chaque lecture passe par lui.
    ④ CONDITIONS D'ENTRÉE — `fiche` a `get` et `[]`.
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — `get` et `[]` notent la case dans `lues`, puis lisent la fiche reçue.
    ⑦ UNITÉ — Des noms de cases.
    ⑧ POURQUOI — Ne pas recopier : une fiche qui retient elle-même ses lectures (l'épreuve de la trace) les voit ainsi.
    ⑨ CE QUI CLOCHE — Un parcours (`items`, `in`) ne passe pas par la fiche reçue : porte_0 n'en fait pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — —
    """

    def __init__(self, fiche):
        """Garde la fiche reçue.
        ① RÔLE — envelopper.
        ② CONTEXTE D'APPEL — `lecture_de_jeu`.
        ③ ENTRÉE — `self` : l'enveloppe · `fiche` : la fiche reçue.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — —
        [rend: rien]
        ⑥ TRAITEMENT — garder la fiche, liste des lues vide.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — ne pas recopier.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        super().__init__()
        self._fiche = fiche
        self.lues = []

    def get(self, cle, defaut=None):
        """Lit une case et la note.
        ① RÔLE — lire.
        ② CONTEXTE D'APPEL — `porte_0` et ses lecteurs.
        ③ ENTRÉE — `self` : l'enveloppe · `cle` : la case · `defaut` : la valeur si elle manque.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur, celle de la fiche.
        [rend: 1]
        ⑥ TRAITEMENT — noter,
        lire.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — savoir ce que porte_0 examine.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        self.lues.append(cle)
        return self._fiche.get(cle, defaut)

    def __getitem__(self, cle):
        """Lit une case et la note.
        ① RÔLE — lire.
        ② CONTEXTE D'APPEL — les lecteurs du juge.
        ③ ENTRÉE — `self` : l'enveloppe · `cle` : la case.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur, celle de la fiche.
        [rend: 1]
        ⑥ TRAITEMENT — noter, lire.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — savoir ce que porte_0 examine.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main ; lève KeyError si la case manque.
        [sort: non]"""
        self.lues.append(cle)
        return self._fiche[cle]


def forme_du_module(fiche, lire_module):
    """Range la déclaration du module de signal d'une ligne : « sans module », « module déclaré » ou « module
    déclaré, introuvable ».

    ① RÔLE — Dire si une ligne DÉCLARE un module (au sens de `VIDE`), et, si oui, si son octet a été trouvé.
    ② CONTEXTE D'APPEL — `lecture_de_jeu` (une fois par ligne) et l'épreuve du compte des essais (M1 de n°184).
    ③ ENTRÉE — `fiche` : un dictionnaire de champs · `lire_module` : une fonction (chemin) qui rend l'empreinte du
      module ou None.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — DEUX valeurs : la forme (un des trois textes) et l'empreinte (None sans module ou introuvable).
      Exemples réels : C5-EI-PARAMS ligne 70 → « module déclaré » ; C5-EI ligne 6 (case vide) → « sans module ».
      [rend: 2]
    ⑥ TRAITEMENT — ① lire la case `module_signal` par `declaration_du_signal` (la seule lecture des colonnes du
      signal) · ② case vide au sens de `VIDE` → « sans module » ; sinon demander l'empreinte à `lire_module`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecture du lot C, T7 et T8 (n°184, M1) : juger « avec module » par l'EXISTENCE d'un fichier change
      d'avis quand on renomme, et range un module déclaré mais inexistant avec les lignes sans module. La déclaration
      se lit dans la case ; l'octet se demande à l'appelant. La case se lit par `declaration_du_signal` et non ici
      (superviseur R-759 du 05-11-2026, 17h33-17h38 : une seconde lecture des colonnes du signal, R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `lire_module` (lecture de l'octet, chez l'appelant).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    chemin = declaration_du_signal(fiche)[0]
    if chemin.lower() in VIDE:
        return "sans module", None
    emp = lire_module(chemin)
    return ("module déclaré" if emp is not None else "module déclaré, introuvable"), emp


def lecture_de_jeu(fiche, lire_module):
    """Rend ce que le juge tire d'une ligne pour jouer : deux lignes de même lecture sont la même version.

    ① RÔLE — Porter la propriété du superviseur R-759 du lot C (05-11-2026, 14h58-15h05) : « deux lignes d'une même
      fiche sont la même version si et seulement si le juge, en les lisant comme il les lit pour jouer, en tire
      exactement la même chose ».
    ② CONTEXTE D'APPEL — `versions_du_registre`, une fois par ligne ; l'épreuve du compte des essais.
    ③ ENTRÉE — `fiche` : une ligne du registre (un dictionnaire) · `lire_module` : une fonction (chemin) qui rend
      l'empreinte du module nommé, ou None s'il est introuvable ; c'est l'appelant qui fournit l'octet (au jour, ou à
      une date).
    ④ CONDITIONS D'ENTRÉE — Aucune. Elle NE CONNAÎT PAS la règle « entrée vide → DÉFAUT » (règle de D1, n°177) : une
      entrée vide est refusée ici comme par `porte_0`.
    ⑤ SORTIE — UN tuple comparable par `==` d'un bloc : DOUZE valeurs (ligne jouable « toujours »), TREIZE (ligne
      jouable dont le réglage « quand jouer » n'est pas « toujours ») ou DEUX (ligne refusée), ce que la marque compte.
      Ligne jouable : ("JOUABLE", tp, sl, horizon, ensemble des valeurs,
      moment d'achat, forme du module, empreinte, fonction, réglages en JSON trié, bornes de la période, ensemble des
      données[, ("quand_jouer", ensemble des types de marché)]). Ligne refusée : ("REFUSÉE", tuple trié des (case, texte aux blancs normalisés) que `porte_0` a lues).
      Exemple réel : C5-EI-PARAMS ligne 70 → jouable, tp 0,05, sl 0,02, horizon 30, 9 valeurs, « ouverture du
      lendemain ».
      [rend: 2 ou 13] (le garde-fou lit 13 dans `*_fin`, qui ajoute 0 ou 1 valeur : 12 ou 13 en vrai)
    ⑥ TRAITEMENT — ① appeler `porte_0` sur la fiche enveloppée (`_FicheLue`) · ② refusée : rendre les textes lus ·
      ③ jouable : appeler `seuil_de_la_fiche_ou_aucun` (tp, vente sur signal comprise depuis le 25-12-2026 ; sl, « sans
      stop » compris depuis le 11-11-2026), `lire_horizon`, `mnemoniques_de_l_univers`, `cle_d_entree`,
      `declaration_du_signal` (la seule lecture des colonnes du signal : la fonction et le texte des réglages),
      `forme_du_module`, `reglages_du_texte`, `donnees_du_texte` — les lecteurs mêmes du jeu — et prendre les bornes
      rendues par `porte_0`. Elle ne lit elle-même aucune colonne du signal (superviseur R-759 du 05-11-2026,
      17h33-17h38 ; épreuve E7 du signal nommé, sabotage S11).
    ⑦ UNITÉ — Seuils en fraction positive · horizon en séances · bornes en dates AAAA-MM-JJ.
    ⑧ POURQUOI — Une liste de colonnes oubliait `indicateurs` et comparait des textes (« +5.0 % » comptait comme un
      calcul neuf, relecture du lot C). Appeler les lecteurs du jeu, et non les recopier, empêche la lecture et le jeu
      de diverger (R-708). ÉCART VOLONTAIRE au point 6 du superviseur du lot C (« porte_0 et jouer la consomment ») :
      c'est la lecture qui appelle porte_0 et les lecteurs du jeu ; `jouer` ne la consomme pas, pour ne pas changer le
      chemin de calcul de C5 avant la série unique de fin de D. L'unicité tient par les lecteurs partagés et la trace.
    ⑨ CE QUI CLOCHE — ① Les cases lues par `main` seul (`etat_vie`, pour ETATS_JUGEABLES) et par `signal_de_la_fiche`
      au chargement ne sont pas dans la trace de l'épreuve (elle suit `jouer` et `juger`). ② La colonne `indicateurs`
      n'entre dans la lecture que sur une ligne refusée : sur une ligne jouable, le signal est le module.
      ③ L'empreinte est celle que rend `lire_module` : si l'appelant la prend sur le fichier du jour, une ligne
      ancienne est lue avec le module d'aujourd'hui. ④ « quand jouer » est lu comme ENSEMBLE de types : « HAUSSE+BAISSE »
      et « CALME+AGITE » sont la même version (mêmes jours joués) ; `porte_0` ne lit pas la case, un mot inconnu fait
      lever ici (lot W2e-FIX).
    ⑩ EFFET — Celui de `lire_module`.
    ⑪ TERMINAISON — Rend la main ; lève si un lecteur du juge lève (réglages illisibles sur une ligne qui a passé
      `porte_0` : impossible, `manques_du_signal` les refuse ; un réglage « quand jouer » illisible : ValueError).
      [sort: non]
    """
    lue = _FicheLue(fiche)
    rendu = porte_0(lue)
    ok, bornes = rendu[0], (rendu[2] if len(rendu) > 2 else None)
    if not ok:
        return ("REFUSÉE", tuple(sorted({(c, " ".join(str(fiche.get(c) or "").split())) for c in lue.lues})))
    _module, fonction, texte = declaration_du_signal(fiche)
    forme, emp = forme_du_module(fiche, lire_module)
    # LE RÉGLAGE « QUAND JOUER » (A-1079 ; lot W2e-FIX, défaut D1 du lot W2e : la fiche d'essai portant
    # quand_jouer=BAISSE recevait le jeton d'essai) : lu par le lecteur même de `jouer` (`MODULE_QUAND_JOUER`), ajouté
    # À LA FIN, et SEULEMENT s'il n'est pas « toujours » (absent, vide ou « toujours » : la lecture d'avant, donc
    # l'empreinte d'avant — les empreintes figées, celle de la fiche d'essai comprise, ne bougent pas).
    import MODULE_QUAND_JOUER
    _qj = MODULE_QUAND_JOUER.lire_quand_jouer(fiche.get("quand_jouer") or MODULE_QUAND_JOUER.TOUJOURS)
    _fin = () if _qj is None else (("quand_jouer", _qj),)
    return ("JOUABLE",
            seuil_de_la_fiche_ou_aucun(fiche, "tp"), seuil_de_la_fiche_ou_aucun(fiche, "sl"),
            lire_horizon_ou_aucune(fiche["horizon"]),
            frozenset(mnemoniques_de_l_univers(fiche["univers"])),
            moment_d_achat(fiche["entree"].strip()),   # à prix fixé : l'achat lui-même, son pourcentage compris (A-1666)
            forme, emp, fonction,
            json.dumps(reglages_du_texte(texte), sort_keys=True),
            bornes,
            frozenset(donnees_du_texte(fiche["donnees_demandees"])), *_fin)


def empreinte_des_reglages(ligne, lire_module):
    """Rend l'EMPREINTE DES RÉGLAGES d'une ligne du registre des stratégies — seize caractères qui changent si, et
    seulement si, ce que le juge lirait pour calculer change — et si la ligne est jouable. LA SEULE DÉFINITION.

    ① RÔLE — Appliquer la décision de Jean-Luc du 14-11-2026 à 11h48 (« Oui, ok. Je suis d'accord », BACKLOG A-768),
      point ② : « un programme calcule une EMPREINTE DES RÉGLAGES ; contrôle : même id ⇒ même empreinte, sinon rouge ».
      Elle suit la décision du 13-11-2026 à 16h30 (A-754) : « s'il y a un changement de paramètre, une stratégie […]
      c'est une autre stratégie ». L'empreinte est la forme courte de `lecture_de_jeu` — la seule définition de
      « ce qui change un calcul » (R-708 : deux définitions d'une même chose divergent toujours) —, jamais une liste
      de colonnes. C'est la SEULE empreinte des réglages du dépôt (superviseur R-759 du 14-11-2026, CARNET partie 1,
      §4) : une version de la moulinette est une fiche fusionnée (`JOUER_LES_VERSIONS.empreinte_de_la_version`, qui
      appelle celle-ci), et l'hypothèse d'un essai la CONTIENT (`TENIR_LE_REGISTRE_DES_ESSAIS.CASES_DE_L_HYPOTHESE`).
    ② CONTEXTE D'APPEL — `versions_du_registre`, une fois par ligne (donc `k_a_la_date`) ; `JOUER_LES_VERSIONS`
      (une fois par version jouée, écrite dans le fichier de résultats) ; `JUGER_UNE_FICHE` (l'hypothèse du regard) ;
      l'épreuve « un identifiant, une empreinte » (tests/EPREUVES_UN_IDENTIFIANT_UNE_EMPREINTE_Sam_14-11-2026.py).
    ③ ENTRÉE — `ligne` : une ligne du registre (un dictionnaire), ou une fiche fusionnée · `lire_module` : une fonction
      (chemin) qui rend l'empreinte du module de signal nommé, ou None ; c'est l'appelant qui choisit l'octet (celui
      du jour, par la fonction qui suit celle-ci dans ce module, ou celui d'une date, par `k_a_la_date`).
    ④ CONDITIONS D'ENTRÉE — Celles de `lecture_de_jeu`. La ligne n'est pas modifiée (le travail se fait sur une copie).
    ⑤ SORTIE — DEUX valeurs : l'empreinte, seize caractères hexadécimaux (les seize premiers du sha256), et un booléen,
      vrai si la ligne est JOUABLE (elle a passé `porte_0`), faux si elle est REFUSÉE. Exemple réel : les lignes 65
      (entrée vide) et 70 (« DÉFAUT ») de C5-EI-PARAMS rendent la même empreinte, jouables toutes deux ; la ligne 70
      recopiée avec un tp de +9 % en rend une autre ; recopiée « sans stop », une autre encore, sans lever.
      [rend: 2]
    ⑥ TRAITEMENT — ① LA RÈGLE DE D1, ICI SEULEMENT (n°177 ; n°53 du 31-10-2026 à 22h26, « sa case entree vide reçoit
      DÉFAUT, par une LIGNE AJOUTÉE ») : sur une COPIE de la ligne, une `entree` vide au sens de `VIDE` est lue
      « DÉFAUT » · ② lire la copie par `lecture_de_jeu` · ③ l'écrire en UN texte canonique (`canonique`, ci-dessous) :
      un ensemble devient la liste triée de ses éléments écrits ; un tuple, une liste ; les deux valeurs uniques
      « sans stop » et « aucune » de COMMUN, leur MOT (`MOT_DU_STOP_AUCUN`, `MOT_DE_L_HORIZON_AUCUNE`) ; un nombre,
      un décimal en forme unique (4 et 4.0 s'écrivent pareil, −0.0 comme 0.0) ; un booléen et un nombre non fini
      (NaN, infini) sont REFUSÉS ; le tout en JSON · ④ sha256 de ce texte en UTF-8, seize premiers caractères ·
      ⑤ jouable : le premier élément de la lecture vaut « JOUABLE ».
    ⑦ UNITÉ — Une empreinte : 16 caractères hexadécimaux, sans unité de mesure. Deux empreintes ne se comparent que
      par l'égalité : leur ordre ne veut rien dire.
    ⑧ POURQUOI — Comparer des `lecture_de_jeu` ne marche que dans un même programme : un ensemble (`frozenset`) ne
      s'écrit pas deux fois dans le même ordre d'un lancement à l'autre (hachage des textes tiré au hasard par
      Python), et une lecture ne s'écrit pas dans un fichier. L'empreinte, elle, se range, se date et se compare
      d'un jour à l'autre (carnet de résultats datés, point ③ de la décision du 14-11-2026). Les nombres en forme
      unique et les mots des valeurs uniques : relecteur neuf du 14-11-2026, D1 (« sans stop » et « aucune » faisaient
      lever `json.dumps`) et D5 (4 et 4.0, -0.0 et 0.0 séparés, NaN rendue égale à elle-même — `!=` les traitait
      autrement). Placer ici la règle de D1 qui vivait dans `versions_du_registre` : sinon la ligne 65 de C5-EI-PARAMS
      différerait de sa ligne 70, alors que Jean-Luc a dit le 05-11-2026 à 13h40 « ce n'est pas un essai ».
    ⑨ CE QUI CLOCHE — ① L'empreinte contient celle du module que rend `lire_module` : son CODE, sans ses textes
      (`empreinte_d_un_module`, depuis le tour 3 du 14-11-2026) ; un commentaire ne la change plus, un code corrigé
      la change pour chaque fiche qui le nomme quand on lit au jour, non quand on lit à la date de la ligne ; le code
      que le module charge par chemin n'y est pas (N7, BACKLOG).
      Lequel des deux fait « une autre stratégie » est la question ⑤ du superviseur R-759 du 14-11-2026 (k et
      réglages), à Jean-Luc. ② Une ligne REFUSÉE par `porte_0` a pour empreinte celle des textes que `porte_0` a lus :
      compléter une fiche incomplète change son empreinte (question ⑥ du même superviseur, cas d'IND-001-RETEST du
      11-11-2026). ③ Seize caractères : une collision fortuite est possible en principe, d'une chance sur 2**64 par
      paire. ④ Une NaN dans une lecture lève ValueError : aucune n'est possible aujourd'hui (`porte_0` refuse un seuil
      non fini), c'est un garde. ⑤ La case `filtres` n'entre pas dans l'empreinte : `lecture_de_jeu` ne la lit pas
      (épreuve du compte des essais, K6) — un filtre changé n'est donc pas « une autre stratégie » ici.
    ⑩ EFFET — Celui de `lire_module`.
    ⑪ TERMINAISON — Rend la main ; lève si `lecture_de_jeu` lève, ou ValueError sur un booléen ou un nombre non fini.
      [sort: non]
    """
    copie = dict(ligne)
    if (copie.get("entree") or "").strip().lower() in VIDE:
        copie["entree"] = "DÉFAUT"
    lue = lecture_de_jeu(copie, lire_module)

    def canonique(valeur):
        """Écrit une valeur de la lecture sous UNE forme, qui ne dépend ni du lancement ni du type du nombre.
        ① RÔLE — rendre la lecture écrivable à l'identique d'un lancement à l'autre et d'un programme à l'autre.
        ② CONTEXTE D'APPEL — `empreinte_des_reglages`, récursivement.
        ③ ENTRÉE — `valeur` : un élément de la lecture (ensemble, tuple, liste, texte, nombre, None, valeur unique de
          COMMUN).
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur, écrivable en JSON : ensemble → ["ensemble", liste triée] ; tuple ou liste → liste ;
          STOP_AUCUN, OBJECTIF_AUCUN, HORIZON_AUCUNE, une vente sur signal, un achat à prix fixé → ["mot", leur mot] ; nombre → ["nombre", repr du décimal, −0.0 ramené à 0.0] ;
          texte et None tels quels.
        [rend: 1]
        ⑥ TRAITEMENT — selon le type, dans cet ordre : valeur unique (par identité, `is`) · booléen → refus (avant le
          nombre : un booléen EST un entier en Python) · nombre → décimal, refus s'il n'est pas fini · ensemble (trié
          par l'écriture JSON de ses éléments) · tuple ou liste · le reste tel quel.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — voir le ⑧ de la fonction qui l'appelle (D1, D5 du relecteur neuf du 14-11-2026).
        ⑨ CE QUI CLOCHE — Un type inconnu passe tel quel, et `json.dumps` lève : c'est voulu, rien n'est deviné.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main ; lève ValueError sur un booléen ou un nombre non fini.
        [sort: non]"""
        if valeur is STOP_AUCUN:
            return ["mot", MOT_DU_STOP_AUCUN]
        if valeur is OBJECTIF_AUCUN:
            return ["mot", MOT_DE_L_OBJECTIF_AUCUN]
        if isinstance(valeur, (VenteSurSignal, AchatAPrixFixe)):
            return ["mot", str(valeur)]
        if valeur is HORIZON_AUCUNE:
            return ["mot", MOT_DE_L_HORIZON_AUCUNE]
        if isinstance(valeur, bool):
            raise ValueError("empreinte des réglages : un booléen dans la lecture (%r) n'a pas d'écriture unique"
                             % (valeur,))
        if isinstance(valeur, numbers.Real):
            x = float(valeur)
            if not math.isfinite(x):
                raise ValueError("empreinte des réglages : nombre non fini dans la lecture (%r)" % (valeur,))
            return ["nombre", repr(x + 0.0)]
        if isinstance(valeur, (set, frozenset)):
            return ["ensemble", sorted((canonique(v) for v in valeur),
                                       key=lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True))]
        if isinstance(valeur, (tuple, list)):
            return [canonique(v) for v in valeur]
        return valeur

    texte = json.dumps(canonique(lue), ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()[:16], lue[0] == "JOUABLE"


def empreinte_d_un_module(source, chemin):
    """Rend l'empreinte du CODE d'un module de signal : son arbre syntaxique privé de ses textes explicatifs.

    ① RÔLE — Donner aux deux lectures de module (`lire_module_du_jour`, au jour ; `k_a_la_date`, à la date de la
      ligne) UNE mesure, qui ne change que si le code change (superviseur R-759 du 14-11-2026, CARNET tour 3, §1.2).
    ② CONTEXTE D'APPEL — `lire_module_du_jour.lire` ; `k_a_la_date.lire_module`.
    ③ ENTRÉE — `source` : le texte du module (str) ou ses octets (UTF-8) · `chemin` : son chemin, pour le message.
    ④ CONDITIONS D'ENTRÉE — Le module s'analyse ; sinon ValueError.
    ⑤ SORTIE — UNE valeur : seize caractères hexadécimaux (`LIRE_LE_CODE.empreinte_du_code`, qui passe la main à
      `emp.empreinte` à la racine du dépôt).
      [rend: 1]
    ⑥ TRAITEMENT — décoder des octets en UTF-8 · `LIRE_LE_CODE.empreinte_du_code` · une erreur d'analyse ou de
      décodage devient ValueError, qui nomme le module.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur du tour 2 (14-11-2026), N1 : sur l'octet brut, un COMMENTAIRE ajouté au module changeait
      l'empreinte, et le tri mêlait alors deux jeux sous deux empreintes. `empreinte_du_code` existe déjà (contrôle
      de R-752) : la réutiliser, jamais la recopier (R-708). Un module illisible LÈVE au lieu de rendre None : None
      veut dire « introuvable » (`forme_du_module`), ce serait confondre deux cas.
    ⑨ CE QUI CLOCHE — ① Le code que le module CHARGE par chemin n'est pas couvert (MODULE_SIGNAL_RSI_REBOND exécute
      MODULE_SIGNAL_RSI2_CONNORS.py) : le changer change le calcul sans changer l'empreinte (sens non prudent ; au
      BACKLOG, N7). ② Depuis le 17-11-2026 (A-872), `emp.empreinte` a une forme stable entre Python 3.11, 3.12 et
      3.13 (format « emp-v2 ») ; avant, le hachage de `ast.dump` changeait avec la version. Une version FUTURE de
      Python peut encore la changer (`emp.py`, ⑨ ①) ; sens prudent. ③ Un message d'erreur ou une constante changés dans le module changent l'empreinte (c'est du
      code ; sens prudent).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    import LIRE_LE_CODE      # ici et non en tête : le juge reste importable dans une copie sans `emp.py`
    try:
        texte = source.decode("utf-8") if isinstance(source, bytes) else source
        return LIRE_LE_CODE.empreinte_du_code(texte)
    except (SyntaxError, ValueError, UnicodeDecodeError) as e:
        raise ValueError("module de signal %s non analysable : %s — son empreinte n'existe pas" % (chemin, e))


def lire_module_du_jour(racine):
    """Rend la fonction qui donne l'empreinte d'un module de signal tel qu'il est AUJOURD'HUI sous `racine`.

    ① RÔLE — Fournir l'octet du module à `empreinte_des_reglages` quand l'appelant juge AU JOUR (et non à une date,
      cas de `k_a_la_date`), d'une seule façon pour tous.
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS` (empreinte des versions), `JUGER_UNE_FICHE` (hypothèse du regard),
      les épreuves.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une fonction (chemin, rang=None) → 16 caractères hexadécimaux (`empreinte_d_un_module`
      du fichier `racine/chemin` : son CODE, sans ses textes explicatifs), ou None si le fichier n'existe pas ; elle
      lève ValueError si le module ne s'analyse pas. `rang` est accepté et ignoré, pour servir aussi
      `versions_du_registre`.
      [rend: 1]
    ⑥ TRAITEMENT — lire le fichier, `empreinte_d_un_module`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `k_a_la_date` prend la même mesure (`empreinte_d_un_module`) à la date de la ligne : les deux
      lectures ne diffèrent que par la date du code (superviseur R-759, tour 3, §1.2).
    ⑨ CE QUI CLOCHE — Un texte explicatif ou un commentaire changés ne changent plus l'empreinte ; le code que le
      module charge par chemin, si on le change, ne la change pas non plus (⑨ ① d'`empreinte_d_un_module`, N7).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    def lire(chemin, rang=None):
        """L'empreinte du module du jour.
        ① RÔLE — lire un module.
        ② CONTEXTE D'APPEL — `empreinte_des_reglages`, par `lecture_de_jeu`.
        ③ ENTRÉE — `chemin` : relatif à la racine · `rang` : ignoré.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : 16 hexadécimaux ou None ; lève ValueError sur un module non analysable.
          [rend: 1]
        ⑥ TRAITEMENT — `empreinte_d_un_module` du texte.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — voir la fonction englobante.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — lit un fichier.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        p = os.path.join(racine, chemin)
        if not os.path.isfile(p):
            return None
        with open(p, "rb") as f:
            return empreinte_d_un_module(f.read(), chemin)
    return lire


def versions_du_registre(lignes, lire_module, racine=None):
    """Compte les VERSIONS du registre des stratégies : une ligne compte si sa lecture de jeu diffère de celle de la
    ligne précédente de la même fiche.

    ① RÔLE — Appliquer la décision de Jean-Luc du 05-11-2026 à 13h40 (Q-G5, « 1 ») : k compte chaque version qui
      change un calcul ; « une ligne qui ne change aucun calcul ne compte pas » ; la comparaison se fait « avec la
      ligne précédente de la même stratégie ». Et n°175 : un changement de période ou de données compte.
    ② CONTEXTE D'APPEL — `k_a_la_date`, une fois ; l'épreuve du compte des essais.
    ③ ENTRÉE — `lignes` : les lignes du registre, dans l'ordre du fichier (dictionnaires) · `lire_module` : une fonction
      (chemin, rang) qui rend l'empreinte du module nommé par la ligne de rang `rang` (0 = première ligne de données),
      ou None · `racine` : le dossier où vivent les chaînes de la moulinette (`k_a_la_date` passe la sienne), ou None.
    ④ CONDITIONS D'ENTRÉE — Chaque ligne porte `id` ; une ligne MARQUÉE (marque de moulinette, A-921) exige `racine`.
    ⑤ SORTIE — DEUX valeurs : un dictionnaire {fiche : nombre de versions} et le total. Exemple réel : sur le registre
      du 05-11-2026, C5-EI-PARAMS (lignes 65 et 70 du fichier) → 1.
      [rend: 2]
    ⑥ TRAITEMENT — pour chaque ligne, dans l'ordre : ⓪ une ligne MARQUÉE reçoit, sur une copie, le réglage « quand
      jouer » que sa chaîne a joué (`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine` sous `exiger`, la seule lecture,
      A-1163 ① ; lot JQUAND2 du 02-12-2026) ; sans `racine`, ValueError · ① prendre son EMPREINTE DES RÉGLAGES (`empreinte_des_reglages`,
      qui porte depuis le 14-11-2026 la règle de D1 et la lecture par `lecture_de_jeu` qui vivaient ici) · ② la
      compter si sa fiche n'a pas de ligne précédente, ou si l'empreinte diffère de celle de la précédente. Comparer
      les empreintes revient à comparer les lectures : l'empreinte est le sha256 d'un texte qui rend la lecture
      entière (voir `empreinte_des_reglages`, ⑥).
    ⑦ UNITÉ — Des versions.
    ⑧ POURQUOI — Mots de Jean-Luc, 13h40 : « ce n'est pas un essai » (la ligne 70 de C5-EI-PARAMS, mêmes 48
      opérations). La première ligne d'une fiche compte : elle n'a pas de précédente (lecture du lot C, confirmée).
    ⑨ CE QUI CLOCHE — ① Une suite A → B → A compte TROIS versions : on compare à la ligne précédente, pas à toutes
      (côté strict, mots de Jean-Luc). ② Seule `entree` reçoit la règle du vide : une autre case vide est refusée.
      ③ Le réglage d'une ligne marquée est lu dans la chaîne AU JOUR de l'appel, pas à la date de la ligne (⑨ ⑥ de
      `quand_jouer_de_la_chaine`). ④ Avant le lot JQUAND2 (02-12-2026), une ligne marquée était lue SANS son réglage :
      deux versions qui ne diffèrent que par « quand jouer » avaient la même empreinte, et k était compté trop bas
      (P1 de tests/EPREUVES_QUAND_JOUER_PARTOUT_Mer_02-12-2026.py).
    ⑩ EFFET — Celui de `lire_module` ; lit la combinatoire de la chaîne d'une ligne marquée.
    ⑪ TERMINAISON — Rend la main ; lève ValueError (ligne marquée sans `racine`, ou ce que lève `empreinte_des_reglages`)
      et `VERIFIER_LA_CHAINE.Impossible` (réglage d'une ligne marquée inconnu, illisible ou en conflit).
      [sort: non]
    """
    import VERIFIER_LA_CHAINE as _VC
    precedente, par_fiche = {}, {}
    for rang, ligne in enumerate(lignes):
        # A-1163 ① (lot JQUAND2) : une version de moulinette est comptée AVEC le réglage que sa chaîne a joué
        if racine is not None:
            qj = _VC.quand_jouer_de_la_chaine(racine, ligne, exiger=True)
            if qj is not None:
                ligne = dict(ligne, quand_jouer=qj)
        elif _VC.marque_de(ligne) is not None:
            raise ValueError("ligne %r marquée : son réglage « quand jouer » vit dans sa chaîne, et aucune racine "
                             "n'est donnée — k ne se compte pas sans lui" % (ligne.get("id"),))
        empreinte, _jouable = empreinte_des_reglages(ligne, lambda chemin, _r=rang: lire_module(chemin, _r))
        ident = ligne["id"]
        if ident not in precedente or precedente[ident] != empreinte:
            par_fiche[ident] = par_fiche.get(ident, 0) + 1
        precedente[ident] = empreinte
    return par_fiche, sum(par_fiche.values())


def k_a_la_date(racine, date_declaration, temoins):
    """Rend k, le nombre d'essais, tel que le registre des stratégies le donnait À LA DATE d'une déclaration.

    ① RÔLE — Compter les versions du registre tel qu'il était à `date_declaration` (R-505 ⑤ : k se compte à la date
      de la déclaration), plus les témoins déclarés.
    ② CONTEXTE D'APPEL — Aucun programme du circuit aujourd'hui ; l'épreuve du compte des essais.
    ③ ENTRÉE — `racine` : un dépôt git · `date_declaration` : AAAA-MM-JJTHH:MM:SS+01:00, à la seconde
      (contrat DECLARATION_DATEE ; une ligne ancienne, AAAA-MM-JJTHH:MM+01:00, se lit HH:MM:00) ·
      `temoins` : le nombre de témoins déclarés, entier ou texte ; « aucun » vaut 0.
    ④ CONDITIONS D'ENTRÉE — Le dépôt porte la branche principale du contrat (`BRANCHE_PRINCIPALE`, lue à
      `CONTRATS_DES_FICHIERS`) ; sinon INCONNU, avec la raison « branche principale … absente du dépôt » — JAMAIS de
      repli sur HEAD (relecture Cowork du 12-11-2026, E-3 ; superviseur R-759 du 12-11-2026, 13h46). Histoire absente,
      date illisible ou témoins illisibles rendent aussi INCONNU.
    ⑤ SORTIE — DEUX valeurs : un dictionnaire aux clés de `K_DU_VERDICT` (lues au contrat), `compte` =
      `COMPTES_DE_K[0]`, `valeur` = versions + témoins, ou « INCONNU » ; et la raison (vide si k est compté).
      [rend: 2]
    ⑥ TRAITEMENT — ⓪ AVANT TOUT, vérifier que la branche principale existe (`git rev-parse --verify --quiet
      <branche>^{commit}`) : sans elle, la raison d'après (« aucun commit du registre ») mentait sur la cause ·
      ① refuser un dépôt superficiel (`git rev-parse --is-shallow-repository`) · ② prendre le dernier
      commit au plus à la date SUR LA BRANCHE PRINCIPALE du contrat (`git rev-list -1 --before=… origin/main --
      <registre>`, mission REGARD du 12-11-2026 ; c'était HEAD) · ③ lire le registre à ce commit
      (`git show`, puis `lignes_du_registre_pour_compter_k` du contrat) · ④ pour chaque ligne, le commit qui l'a ajoutée
      (`git blame --porcelain`) · ⑤ l'empreinte du module AU COMMIT DE LA LIGNE (`git show <commit>:<module>`) ·
      ⑥ `versions_du_registre`, avec `racine` : une version de moulinette est comptée avec le réglage « quand jouer »
      que sa chaîne a joué (A-1163 ①, lot JQUAND2) ; réglage inconnu, illisible ou en conflit → INCONNU, avec sa
      raison · ⑦ ajouter les témoins.
    ⑦ UNITÉ — Des essais ; la date en heure de Paris avec son décalage.
    ⑧ POURQUOI — Sans histoire, compter le registre du jour donnerait un k qui grandit avec le temps et contredit la
      déclaration (R-734 : ce qui n'a pas pu se mesurer se dit INCONNU, jamais remplacé). L'empreinte du module à la
      date de la ligne : point 8 du superviseur du lot C, sa limite 2.
    ⑨ CE QUI CLOCHE — ① Une réécriture du registre (colonne ajoutée) fait pointer `git blame` sur le commit de
      réécriture : le module est alors pris à cette date-là. ② Un rebase change la date de commit, donc le registre
      retenu. ③ `donnees/DECLARATIONS_DATEES.csv` n'a encore aucune ligne : aucun k réel n'est calculable aujourd'hui.
      ④ Une ligne du registre sur plusieurs lignes du fichier rend INCONNU (le blame ne se rapporte plus aux lignes).
    ⑩ EFFET — Lance `git` en lecture, par le lanceur unique `TENIR_LE_REGISTRE_DES_ESSAIS.git_de` ; le contrat écrit
      puis efface un fichier temporaire (le registre à la date, `lignes_du_registre_pour_compter_k`).
    ⑪ TERMINAISON — Rend la main ; un appel à `git` peut ne pas revenir si git bloque (aucun délai posé).
      [sort: non]
    """
    from CONTRATS_DES_FICHIERS import K_DU_VERDICT, COMPTES_DE_K, REGISTRE_DES_STRATEGIES, lignes_du_registre_pour_compter_k
    from CONTRATS_DES_FICHIERS import BRANCHE_PRINCIPALE
    import TENIR_LE_REGISTRE_DES_ESSAIS as _TR
    k = {c: None for c in K_DU_VERDICT}
    k.update(valeur="INCONNU", date_de_comptage=date_declaration, compte=COMPTES_DE_K[0])
    # LE LANCEUR GIT UNIQUE (superviseur J du 12-11-2026, réponse 3a ; R-708) : environnement purgé des variables de
    # LIEU du dépôt (GIT_DIR…), configuration gardée — il remplace le lanceur qui vivait ici.
    git = _TR.git_de(racine)
    # LA BRANCHE PRINCIPALE D'ABORD (relecture Cowork du 12-11-2026, E-3) : sans elle, rev-list échouait et la raison
    # disait « aucun commit du registre », alors que le registre en avait. Aucun repli sur HEAD : ce serait rouvrir la
    # faille du commit antidaté posé au-dessus de la branche (superviseur J, réponse 3b).
    branche = BRANCHE_PRINCIPALE
    code, _ = git("rev-parse", "--verify", "--quiet", branche + "^{commit}")
    if code != 0:
        return k, "branche principale %s absente du dépôt — k ne se lit que sur elle, jamais sur HEAD" % branche

    try:
        datetime.fromisoformat(date_declaration)
    except (TypeError, ValueError):
        return k, "date de déclaration illisible : %r" % (date_declaration,)
    t = str(temoins).strip().lower()
    if t == "aucun":
        nb_temoins = 0
    elif t.isdigit():
        nb_temoins = int(t)
    else:
        return k, "témoins illisibles : %r" % (temoins,)
    code, sortie = git("rev-parse", "--is-shallow-repository")
    if code != 0 or sortie.strip() != b"false":
        return k, "histoire absente : dépôt superficiel ou illisible — k ne se compte pas sur le registre du jour"
    # k SE LIT SUR LA BRANCHE PRINCIPALE, JAMAIS SUR HEAD (superviseur J, réponse 3b ; relecteur J, D2) : un commit
    # antidaté posé au-dessus d'elle choisissait le registre compté.
    code, sortie = git("rev-list", "-1", "--before=" + date_declaration, branche, "--",
                       REGISTRE_DES_STRATEGIES)
    commit = sortie.decode().strip()
    if code != 0 or not commit:
        return k, "histoire absente : aucun commit du registre au plus à %s" % date_declaration
    code, octets = git("show", "%s:%s" % (commit, REGISTRE_DES_STRATEGIES))
    if code != 0:
        return k, "registre illisible au commit %s" % commit[:12]
    lignes = lignes_du_registre_pour_compter_k(octets)
    texte = octets.decode("utf-8-sig")
    if texte.count("\n") + (0 if texte.endswith("\n") else 1) != len(lignes) + 1:
        return k, "une ligne du registre s'étend sur plusieurs lignes du fichier : le blame ne s'y rapporte plus"
    code, sortie = git("blame", "--porcelain", commit, "--", REGISTRE_DES_STRATEGIES)
    if code != 0:
        return k, "blame impossible au commit %s" % commit[:12]
    auteur_de_la_ligne = {}
    for l in sortie.decode("utf-8", "replace").splitlines():
        m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)", l)
        if m:
            auteur_de_la_ligne[int(m.group(2))] = m.group(1)
    empreintes = {}

    def lire_module(chemin_module, rang):
        """Empreinte du module au commit qui a ajouté la ligne.
        ① RÔLE — fournir l'octet daté à `lecture_de_jeu`.
        ② CONTEXTE D'APPEL — `versions_du_registre`.
        ③ ENTRÉE — `chemin_module` : le chemin du module · `rang` : le rang de la ligne (0 = ligne 2 du fichier).
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : 16 caractères hexadécimaux, ou None si le
        module n'existe pas à ce commit ; lève ValueError s'il ne s'analyse pas.
        [rend: 1]
        ⑥ TRAITEMENT — commit de la ligne par le blame, `git show`, `empreinte_d_un_module` (la mesure de
        `lire_module_du_jour`, superviseur R-759 du 14-11-2026, tour 3).
        ⑦ UNITÉ — —
        ⑧ POURQUOI — limite 2 du point 8 du superviseur du lot C.
        ⑨ CE QUI CLOCHE — ⑨ ① de `k_a_la_date`.
        ⑩ EFFET — lance git.
        ⑪ TERMINAISON — Rend la main.
        [sort: non]"""
        sha = auteur_de_la_ligne.get(rang + 2)
        if (sha, chemin_module) not in empreintes:
            c, o = git("show", "%s:%s" % (sha, chemin_module)) if sha else (1, b"")
            empreintes[(sha, chemin_module)] = empreinte_d_un_module(o, chemin_module) if c == 0 else None
        return empreintes[(sha, chemin_module)]

    import VERIFIER_LA_CHAINE as _VC
    try:
        par_fiche, total = versions_du_registre(lignes, lire_module, racine=racine)
    except _VC.Impossible as e:     # R-734 : le réglage d'une version de moulinette inconnu → k INCONNU, dit
        return k, "réglage « quand jouer » d'une version de moulinette inconnu (A-1163) : %s" % e
    k.update(valeur=total + nb_temoins, lignes_du_registre=len(lignes), fiches_du_registre=len(par_fiche),
             versions_comptees=total, temoins=nb_temoins)
    if set(k) != set(K_DU_VERDICT):
        raise ValueError("k_a_la_date : clés %s, contrat K_DU_VERDICT %s" % (sorted(k), sorted(K_DU_VERDICT)))
    return k, ""


def bareme_des_verdicts(bareme, mod_positions):
    """Rend le barème sous lequel le juge chiffre : celui qu'on lui donne, sinon le barème des verdicts.

    ① RÔLE — Donner au juge UN défaut de barème, lu chez le propriétaire des frais, jamais écrit ici.
    ② CONTEXTE D'APPEL — `jouer`, `jouer_une_entree` et `juger`, à leur entrée.
    ③ ENTRÉE — `bareme` : un nom de barème, ou None · `mod_positions` : le module des positions.
    ④ CONDITIONS D'ENTRÉE — Le module des positions porte `BAREME_DES_VERDICTS`.
    ⑤ SORTIE — UNE valeur : le nom du barème.
      [rend: 1]
    ⑥ TRAITEMENT — `bareme` s'il est donné, sinon `mod_positions.BAREME_DES_VERDICTS`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759, tour 2, D2 (29-10-2026) : les verdicts sont restés sous le régime d'avant la taxe
      jusqu'à la décision de Jean-Luc ; elle a changé une seule valeur, `MODULE_POSITIONS.BAREME_DES_VERDICTS`, passée
      à « REEL » le 29-10-2026 à 19h16 (réponse « 1 » à la question de Cowork).
    ⑨ CE QUI CLOCHE — Rien vu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève RuntimeError si le module ne porte pas `BAREME_DES_VERDICTS` (un défaut
      silencieux au barème réel changerait les verdicts sans décision).
      [sort: non]
    """
    if bareme is not None:
        return bareme
    b = getattr(mod_positions, "BAREME_DES_VERDICTS", None)
    if not b:
        raise RuntimeError("MODULE_POSITIONS ne porte pas BAREME_DES_VERDICTS : le juge ne choisit pas seul le "
                           "barème de ses verdicts")
    return b


class RegardNonInscrit(RuntimeError):
    """Le refus de jouer une séance de la fenêtre du regard unique sans le reçu d'une inscription au registre des essais.

    ① RÔLE — Nommer ce refus : ce n'est pas une panne du juge, c'est R-505 ③ appliqué au moment où l'on JOUE.
    ② CONTEXTE D'APPEL — Levée par `_garde_du_regard_unique` ; `main` la range comme tout échec de fiche.
    ③ ENTRÉE — Le message.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur J du 12-11-2026, réponse 2 : « Sans reçu, `jouer` lève une erreur et ne rend aucune
      opération ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


# Les reçus déjà LUS sur la branche dans CE processus : {(racine, nom) : l'entrée}. `jouer_une_entree` est appelée une
# fois par opération et par tirage du hasard ; sans ce cache, chaque appel referait un `fetch`. Seule la LECTURE est
# gardée (présence, nature, pas de résultat) : la fiche, le module et la période se confrontent à chaque appel. Un reçu
# clos APRÈS sa première lecture reste admis dans ce processus (même processus : limite J1).
class UniversBorneSurLeRegard(RegardNonInscrit):
    """Refus de la garde M dans la fenêtre du regard unique, levé par `jouer` quand un reçu est passé.

    ① RÔLE — Arrêter AVANT toute opération la porte qui consommerait le regard unique sur un univers borné.
    ② CONTEXTE D'APPEL — `jouer`, par `garde_composition`.
    ③ ENTRÉE — Le texte du refus.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Q-1 de Cowork (14-11-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


_RECUS_VERIFIES = {}


def touche_la_fenetre_du_regard_unique(premiere, derniere):
    """Dit si des séances jouées de `premiere` à `derniere` touchent la fenêtre du regard unique.

    ① RÔLE — La seule écriture DANS LE JUGE de « ces séances touchent la fenêtre du regard unique » (R-505 ③), partagée
      par la garde du regard unique et par la garde M de `jouer`. Elle n'est PAS la seule du système : le pré-filtre de
      `MODULE_C5_ETENDU_10.backtest_c5etendu10` (« if _d and min(_d) <= _fin and max(_d) >= _deb », qui décide d'appeler
      la garde du regard pour C5) en est une seconde (N-7 de Cowork, RELU 38b7e4a3 du 15-11-2026).
    ② CONTEXTE D'APPEL — `_garde_du_regard_unique` ; `jouer`, avant la garde M sur la porte qui consomme le regard.
    ③ ENTRÉE — `premiere`, `derniere` : la première et la dernière séance jouées, des dates ou leurs textes AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Les deux au même format (le texte AAAA-MM-JJ se compare dans l'ordre des dates).
    ⑤ SORTIE — UNE valeur : vrai si `premiere` est non vide et si [premiere, derniere] recoupe la fenêtre du contrat.
      [rend: 1]
    ⑥ TRAITEMENT — lire la fenêtre (`CONTRATS_DES_FICHIERS.fenetre_du_regard_unique`), comparer les textes.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — K-9 de Cowork (14-11-2026) : la garde M de `jouer` et la garde du regard unique écrivaient chacune ce
      test ; si l'un changeait (une fenêtre en plusieurs périodes), la garde M pouvait cesser de s'appliquer sans un mot
      (R-708 : deux implémentations d'une même chose divergent toujours).
    ⑨ CE QUI CLOCHE — Une série qui saute la fenêtre (avant 2000 puis après 2023) est prise pour la toucher : côté strict.
      · N-7 de Cowork : le pré-filtre du module C5 écrit le même test une seconde fois ; aujourd'hui équivalent, il
      divergerait si la fenêtre devenait plusieurs périodes et que seule cette fonction était adaptée (R-708). Les réunir
      (la fonction dans `CONTRATS_DES_FICHIERS`, que C5 importe déjà) touche la stratégie de production sous golden et
      la garde du regard : à juger par un superviseur R-759 avant tout geste — au BACKLOG, A-829 (N-7).
    ⑩ EFFET — Lit le contrat.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    debut, fin = _C.fenetre_du_regard_unique()
    return bool(premiere) and not (str(premiere) > fin or str(derniere) < debut)


# LE SCEAU DES JETONS D'ESSAI : un objet propre à ce processus ; seul `jeton_d_essai` le pose. Filet contre l'erreur
# d'agent, pas contre un faussaire (même limite que la garde du regard, A-708).
_SCEAU_D_ESSAI = object()
# L'option de l'essai déclaré (A-863) ; son texte vit au contrat (CONTRATS.OPTION_D_ESSAI_SANS_REGARD), et `main` les
# confronte dès que l'option est lue.
OPTION_ESSAI = "--essai-sans-regard"


class JetonDEssai(object):
    """Le jeton d'un ESSAI DÉCLARÉ (A-863) : il voyage à la place du reçu, de bout en bout, jusqu'aux deux gardes.

    ① RÔLE — Porter, de `main` (ou de la moulinette) jusqu'à la garde M et à la garde du regard unique, la preuve qu'un
      essai a été déclaré par l'option « --essai-sans-regard » et accepté par `jeton_d_essai`.
    ② CONTEXTE D'APPEL — Créé par `jeton_d_essai` seulement ; passé comme `recu` à `jouer`, `jouer_une_entree`,
      `MODULE_C5_ETENDU_10.backtest_c5etendu10`, et comme `jeton` à `juger` et à `garde_composition`.
    ③ ENTRÉE — `racine` : le dossier joué · `fiche_id` : l'identifiant de la fiche d'essai · `module` : le nom de
      fichier du module de signal qu'elle nomme · `sceau` : `_SCEAU_D_ESSAI`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 16-11-2026 (« RUSTINE, À REPRENDRE » sur le préfixe ESSAI-) : un préfixe de nom
      laisse passer une vraie fiche renommée et ne couvre pas les appels où l'identifiant vaut None (JUGE
      `jouer_une_entree`, MODULE_C5_ETENDU_10 `backtest_c5etendu10`) ; le jeton, lui, voyage là où le reçu voyage déjà.
    ⑨ CE QUI CLOCHE — Un programme qui recopie le sceau en fabrique un faux : filet contre l'erreur, pas contre un
      faussaire.
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """
    __slots__ = ("racine", "fiche_id", "module", "sceau")

    def __init__(self, racine, fiche_id, module, sceau):
        """Range les quatre cases du jeton.

        ① RÔLE — Construire le jeton.
        ② CONTEXTE D'APPEL — `jeton_d_essai`, seulement.
        ③ ENTRÉE — `self` : le jeton · `racine`, `fiche_id`, `module`, `sceau` : voir la classe.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Recopier les quatre valeurs.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Voir la classe.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit l'objet.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.racine, self.fiche_id, self.module, self.sceau = racine, fiche_id, module, sceau


def jeton_d_essai(racine, fiche, versions):
    """Accepte ou refuse un essai déclaré par « --essai-sans-regard », et rend son jeton.

    ① RÔLE — LE SEUL ENDROIT où l'exemption du regard unique d'un essai se décide (A-863, décision de Jean-Luc du
      16-11-2026 à 20h46, « 1 » : « Option d'essai déclarée, avec contrôle de l'identité des réglages »).
    ② CONTEXTE D'APPEL — `main` du juge sous l'option ; `JOUER_LES_VERSIONS.main` sous la même option.
    ③ ENTRÉE — `racine` : le dossier joué · `fiche` : la fiche d'essai, une ligne du registre (dictionnaire ; les cases
      dont le nom commence par « _ », posées par `main`, sont ignorées) · `versions` : le nombre de versions jouées.
    ④ CONDITIONS D'ENTRÉE — Le module de signal que la fiche nomme est sous `racine`.
    ⑤ SORTIE — DEUX valeurs : le jeton (`JetonDEssai`) et None ; ou None et le motif du refus, en français.
      [rend: 2]
    ⑥ TRAITEMENT — Refuser, dans cet ordre : ① une racine qui porte « .git » (dossier, fichier ou lien : c'est un
      dépôt, pas une copie jetable) · ② plus d'une version · ③ une fiche d'identifiant vide ou blanc (un essai porte
      son propre identifiant ; mineur M3 du relecteur neuf du 16-11-2026) · ④ une fiche dont l'identifiant EST celui
      d'une fiche autorisée · ④bis une fiche MARQUÉE (A-921) dont le réglage « quand jouer » de la chaîne est en
      conflit ou illisible (`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`, A-1163 ①) ; sinon ce réglage est posé sur
      la fiche avant l'empreinte (lot JQUAND2, 02-12-2026) · ⑤ une fiche que la porte 0 refuse · ⑥ une fiche dont l'EMPREINTE DES RÉGLAGES
      (`empreinte_des_reglages`, module de signal lu sous `racine` par `lire_module_du_jour`) n'est égale à AUCUNE
      valeur figée de CONTRATS.FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE. Sinon rendre le jeton. LA RÉFÉRENCE N'EST JAMAIS
      LUE DANS `racine` : ni registre, ni module de la fiche autorisée.
    ⑦ UNITÉ — Une empreinte : seize caractères hexadécimaux, comparés par l'égalité seule.
    ⑧ POURQUOI — Superviseur R-759 du 16-11-2026, forme recommandée : une vraie stratégie ne doit pas pouvoir passer
      pour un essai. Défaut B1 du relecteur neuf du 16-11-2026 : la référence (fiche C5E10-QA-V1 et son module) était
      lue dans la copie, que l'essai modifie lui-même — IND-001 recopiée sous C5E10-QA-V1 dans la copie passait (code 0).
      Décision de Jean-Luc du 16-11-2026 à 23h03 (A-865, « 1 ») : l'empreinte est FIGÉE au contrat ; superviseur
      R-759 (3e tour) : UNE seule valeur suffit, car `empreinte_des_reglages` contient déjà le code du module (sans ses
      commentaires), l'univers et la période ; pas de sha256 brut du module, qui casserait à chaque commentaire et
      ferait une seconde définition de « même module » (R-708). Exemple réel : ESSAI-C5-2000-2026 (C5E10-QA-V1 de main
      recopiée, période 2000-01-03 -> 2026-10-29) a l'empreinte 813e12bed9ff8410 (format emp-v2, recalculée le
      17-11-2026, A-873 ; identique sous Python 3.11, 3.12 et 3.13) — acceptée ; la même avec tp +4.4 % — refusée.
      Le motif d'un refus pour écart d'empreinte nomme la version de Python qui l'a calculée (superviseur R-759 du
      17-11-2026, point 5) : un écart venu d'une autre machine se lit dans le message.
    ⑨ CE QUI CLOCHE — ① L'OPTION PROTÈGE CONTRE L'ACCIDENT, PAS CONTRE UNE MODIFICATION VOLONTAIRE DE LA COPIE :
      la copie fait tourner son propre juge, et qui la modifie exprès peut aussi modifier cette garde, la valeur figée
      ou le sceau (décision de Jean-Luc du 16-11-2026 à 23h17, A-867, « 1 », pour « J'accepte cette limite : on répare
      et on l'écrit dans le code »). Pour la même raison, une copie posée DANS un sous-dossier d'un dépôt, ou un .git
      ailleurs qu'à la racine, ou GIT_DIR, ne sont pas refusés : seule la racine est regardée (mineur M2, non étendu).
      ② Le code que le module de signal CHARGE par chemin n'est pas dans l'empreinte (N7, BACKLOG ;
      `empreinte_d_un_module`, ⑨ ①) : le changer dans la copie change le calcul sans refus. ③ Deux fiches de même
      lecture (`lecture_de_jeu`) sont la même version : un univers écrit dans un autre ordre, ou un module recopié à
      l'identique sous un autre nom, ont la même empreinte et sont acceptés ; les cases que le juge ne lit pas pour
      jouer (`filtres`, `nom`, `note`…) ne sont pas comparées. ④ Un changement LÉGITIME du code de C5 ou d'un réglage
      de C5E10-QA-V1 refuse l'essai en 2 jusqu'à une nouvelle décision de Jean-Luc (voulu, A-754 et A-865) ; l'épreuve
      E-ancre le signale. ⑤ Depuis le 17-11-2026 (A-872), l'empreinte du code a une forme stable entre Python 3.11,
      3.12 et 3.13 (emp.py, « emp-v2 ») ; une version FUTURE de Python pourrait encore la changer (`emp.py`, ⑨ ①) :
      même effet que ④, et le motif du refus nomme la version. ⑥ LES DONNÉES SONT HORS DE L'EMPREINTE (MIN-3 du
      relecteur du 17-11-2026, E4 du superviseur R-759) : l'empreinte des réglages porte le CODE du module, les
      réglages, l'univers et la période, jamais les fichiers LUS — le barème des frais (donnees/BAREME_FRAIS.csv), les
      cours, le fichier passé par `--cours=`. Les changer dans la copie change le calcul sans refus : mesuré par le
      relecteur, courtage REEL 0.0015 ramené à 0.0000 dans la copie, jeton toujours ACCORDÉ. Même limite que ① (la
      copie se modifie exprès, A-867 accepté par Jean-Luc), sans effet sur les comptes : un essai n'est ni un résultat
      ni une sélection, et le tri refuse son fichier. ⑦ Une fiche marquée dont la chaîne manque passe ici comme
      « toujours » (sans `exiger`) : c'est la porte de la chaîne du juge, appelée ensuite, qui la refuse avec son
      motif. Avant le lot JQUAND2 (02-12-2026), une fiche marquée HAUSSE_CALME par sa chaîne recevait le jeton d'une
      fiche « toujours » : une autre stratégie passait pour C5E10-QA-V1 (P2 de
      tests/EPREUVES_QUAND_JOUER_PARTOUT_Mer_02-12-2026.py).
    ⑩ EFFET — Lit le module de signal que la fiche nomme, et la combinatoire de la chaîne d'une fiche marquée.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève `empreinte_des_reglages` (module non analysable).
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    if os.path.lexists(os.path.join(racine, ".git")):
        return None, "%s porte .git : c'est un dépôt, pas une copie jetable ; un essai ne s'y joue jamais" % racine
    if versions != 1:
        return None, "%d versions : un essai sans regard n'en joue qu'une" % versions
    ident = fiche.get("id") or ""
    if not ident.strip():
        return None, "la fiche d'essai n'a pas d'identifiant : un essai porte son propre identifiant"
    autorisees = getattr(_C, "FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE", {})
    if ident in autorisees:
        return None, "la fiche %s est elle-même une fiche autorisée : un essai porte son propre identifiant" % ident
    lire_module = lire_module_du_jour(racine)
    propre = {k: v for k, v in fiche.items() if not str(k).startswith("_")}
    # A-1163 ① (lot JQUAND2) : une version de moulinette est l'essai AVEC le réglage que sa chaîne a joué
    import VERIFIER_LA_CHAINE as _VC
    try:
        qj = _VC.quand_jouer_de_la_chaine(racine, propre)
    except _VC.Impossible as e:
        return None, "réglage « quand jouer » de la chaîne de %s illisible ou en conflit (A-1163) : %s" % (ident, e)
    if qj is not None:
        propre["quand_jouer"] = qj
    empreinte, jouable = empreinte_des_reglages(propre, lire_module)
    if not jouable:
        return None, "la fiche %s est refusée par la porte 0 : rien à essayer" % ident
    ecarts_par_fiche = []
    for aut in sorted(autorisees):
        valeurs = autorisees[aut]
        if not (isinstance(valeurs, tuple) and len(valeurs) == 2):
            ecarts_par_fiche.append("%s sans empreinte figée au contrat" % aut)
            continue
        reference = valeurs[1]   # LA VALEUR FIGÉE AU CONTRAT (A-865), jamais une lecture de `racine`
        if empreinte == reference:
            return JetonDEssai(racine, ident, os.path.basename(declaration_du_signal(propre)[0]), _SCEAU_D_ESSAI), None
        ecarts_par_fiche.append("%s : empreinte des réglages %s, figée %s" % (aut, empreinte, reference))
    # LA VERSION DE PYTHON DANS LE MOTIF (superviseur R-759 du 17-11-2026, point 5) : un écart d'empreinte venu d'une
    # autre version se reconnaît à la lecture du message.
    return None, "la fiche %s n'est identique à aucune fiche autorisée (%s) — empreinte calculée sous Python %s" % (
        ident, " ; ".join(ecarts_par_fiche) or "aucune fiche autorisée", "%d.%d.%d" % sys.version_info[:3])


def _jeton_valable(jeton, qui, nom_du_module=None):
    """Dit si `jeton` est un jeton d'essai valable pour la fiche `qui` et le module `nom_du_module`.

    ① RÔLE — La seule vérification d'un jeton aux deux gardes (garde M et garde du regard unique), R-708.
    ② CONTEXTE D'APPEL — `garde_composition` ; `_garde_du_regard_unique`.
    ③ ENTRÉE — `jeton` : ce qui a été passé comme reçu ou comme jeton (n'importe quoi) · `qui` : l'identifiant de la
      fiche jouée, ou None quand l'appelant ne la connaît pas (`jouer_une_entree`, `backtest_c5etendu10`) ·
      `nom_du_module` : le nom de fichier du module appelant, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai ou faux ; le motif d'un refus, ou None.
      [rend: 2]
    ⑥ TRAITEMENT — Faux si ce n'est pas un `JetonDEssai` · si son sceau n'est pas `_SCEAU_D_ESSAI` · si sa racine
      porte .git (revu à chaque appel : un .git posé après la déclaration refuse) · si `qui` n'est ni None ni
      l'identifiant du jeton · si `nom_du_module` n'est ni None ni le module du jeton. Sinon vrai.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 16-11-2026 : le jeton doit couvrir aussi les appels où l'identifiant vaut None.
    ⑨ CE QUI CLOCHE — Avec `qui` à None, seule la racine et le module se confrontent (comme le reçu, limite ③ de la
      garde du regard).
    ⑩ EFFET — Un test d'existence de fichier.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    if not isinstance(jeton, JetonDEssai):
        return False, "ce n'est pas un jeton d'essai"
    if jeton.sceau is not _SCEAU_D_ESSAI:
        return False, "jeton d'essai sans sceau : il n'a pas été rendu par jeton_d_essai"
    if os.path.lexists(os.path.join(jeton.racine, ".git")):
        return False, "%s porte .git : un essai ne se joue jamais dans un dépôt" % jeton.racine
    if qui is not None and qui != jeton.fiche_id:
        return False, "jeton d'essai de la fiche %s, pas de %r" % (jeton.fiche_id, qui)
    if nom_du_module is not None and nom_du_module != jeton.module:
        return False, "jeton d'essai du module %s, pas de %s" % (jeton.module, nom_du_module)
    return True, None


# LE SCEAU DES JETONS DE RÉGLAGE : un objet propre à ce processus ; seul `jeton_de_reglage` le pose (même limite que le
# sceau des essais : filet contre l'erreur d'agent, pas contre un faussaire, A-708).
_SCEAU_DE_REGLAGE = object()


class JetonDeReglage(object):
    """Le jeton de la PARTIE DE RÉGLAGE : la moulinette joue les 70 % moins la bande, et rien d'autre (cas 2 de R-505).

    ① RÔLE — Porter jusqu'à la garde du regard unique la preuve que les séances jouées s'arrêtent AVANT la bande retirée
      et les 30 % de la fiche : « la moulinette sur les 70 % n'est pas un regard » (point 39 de la file vérifiée du
      27-11-2026 ; R-505 v2, étape 3, validée par Jean-Luc le 27-11-2026 à 16h24, « 1 », A-1078).
    ② CONTEXTE D'APPEL — Créé par `jeton_de_reglage` seulement ; passé comme `recu` à `jouer` et `jouer_une_entree`, par
      `programmes/JOUER_LES_VERSIONS.py` et par `main` du juge sous l'option de la partie de réglage.
    ③ ENTRÉE — `racine` : le dossier joué · `fiche_id` : l'identifiant de la fiche · `derniere` : la dernière séance
      que le jeu a le droit de lire (AAAA-MM-JJ) · `frontiere` : la première séance des 30 % de la fiche · `sceau`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — A-777 (Jean-Luc, 14-11-2026 à 15h55, « 3 ») : IND-001-RETEST, famille jamais jouée sur 2000-2023, se
      rejoue sur les 20 ans ; A-853 : elle « garde son regard pour son vrai passage » ; A-1073 (27-11-2026 à 13h56) :
      « on ne regarde qu'UNE fois ». La fenêtre 2000-2023 du contrat est celle du cas 1 de C5 ; en cas 2, les années
      d'examen sont les 30 % de la fiche : c'est elles que ce jeton protège, et seulement elles qu'il ne couvre pas.
    ⑨ CE QUI CLOCHE — Un programme qui recopie le sceau en fabrique un faux (limite J1, A-708).
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """
    __slots__ = ("racine", "fiche_id", "derniere", "frontiere", "sceau")

    def __init__(self, racine, fiche_id, derniere, frontiere, sceau):
        """Range les cinq cases du jeton.

        ① RÔLE — Construire le jeton.
        ② CONTEXTE D'APPEL — `jeton_de_reglage`, seulement.
        ③ ENTRÉE — `self` : le jeton · `racine`, `fiche_id`, `derniere`, `frontiere`, `sceau` : voir la classe.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Recopier les cinq valeurs.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Voir la classe.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit l'objet.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.racine, self.fiche_id, self.derniere, self.frontiere, self.sceau = \
            racine, fiche_id, derniere, frontiere, sceau


def jeton_de_reglage(racine, fiche, seances, bornes, horizon, derniere, mod_jug):
    """Accepte ou refuse que des séances de la fenêtre du regard unique soient jouées pour RÉGLER (les 70 % moins la bande).

    ① RÔLE — LE SEUL ENDROIT où se décide qu'un jeu dans la fenêtre du regard unique n'est pas un regard : quand il
      s'arrête avant la bande retirée et les 30 % de la fiche, calculés sur les cours LUS EN ENTIER (cas 2 de R-505 v2).
    ② CONTEXTE D'APPEL — `programmes/JOUER_LES_VERSIONS.py` (`main`, une fois, avec l'horizon chiffré le plus long) ;
      `main` du juge sous l'option de la partie de réglage (avec l'horizon de la fiche).
    ③ ENTRÉE — `racine` : le dossier joué · `fiche` : la ligne du registre · `seances` : TOUTES les dates de séance des
      cours lus (jamais les cours coupés : la frontière se calcule sur les cours lus, R-505 v2 « LES MOTS ») · `bornes` :
      (début, fin) de la fiche, rendues par la porte 0 · `horizon` : l'horizon qui fixe la largeur de la bande, entier
      > 0, ou `COMMUN.HORIZON_AUCUNE` · `derniere` : la dernière séance que l'appelant veut lire · `mod_jug` :
      `programmes/MODULE_JUGEMENT.py` chargé.
    ④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ.
    ⑤ SORTIE — DEUX valeurs : le jeton (`JetonDeReglage`) et None ; ou None et le motif du refus, en français.
      [rend: 2]
    ⑥ TRAITEMENT — Refuser, dans cet ordre : ①②③ ce que refuse `lecture_permise_pour_regler` (horizon « aucune »,
      fiche sans frontière, `derniere` absente ou après la dernière séance gardée des 70 %) · ④ une fiche d'une famille déjà jouée sur 2000-2023 (`VERIFIER_LA_CHAINE.famille_deja_jouee`, la seule définition,
      A-777) : pour elle, 2000-2023 sont des années d'examen du cas 1 ; régler dessus les consommerait. Sinon rendre le
      jeton.
    ⑦ UNITÉ — Des séances ; des dates.
    ⑧ POURQUOI — Voir `JetonDeReglage`. La famille est contrôlée ICI parce que la garde ne voit que des dates : sans ce
      contrôle, une version de C5 jouée sur 2000-2018 passerait pour un réglage.
    ⑨ CE QUI CLOCHE — ① Une famille non reconnue lève (`VERIFIER_LA_CHAINE.Impossible`) : l'appelant s'arrête, jamais il
      ne passe. ② Le jeton ne dit rien des valeurs jouées (univers) : la garde M s'applique toujours (`garde_composition`).
    ⑩ EFFET — Lit le registre et des modules de signal (famille).
    ⑪ TERMINAISON — Rend la main ; lève ce que lève `famille_deja_jouee` ou la coupure. Aucun appel ne boucle.
      [sort: non]
    """
    frontiere, motif = lecture_permise_pour_regler(fiche, seances, bornes, horizon, derniere, mod_jug)
    if motif:
        return None, motif
    import VERIFIER_LA_CHAINE as _VC
    deja = _VC.famille_deja_jouee(racine, fiche.get("id") or "", sys.modules[__name__])
    if deja:
        return None, ("famille déjà jouée sur 2000-2023 (A-777) : %s — ses années d'examen du cas 1 ne servent pas à "
                      "régler" % " ; ".join(deja))
    return JetonDeReglage(racine, fiche.get("id") or "", str(derniere), frontiere, _SCEAU_DE_REGLAGE), None


def lecture_permise_pour_regler(fiche, seances, bornes, horizon, derniere, mod_jug):
    """Dit si une lecture des cours jusqu'à `derniere` reste dans les 70 % moins la bande retirée de la fiche.

    ① RÔLE — La seule mesure, côté juge, de « cette lecture ne touche ni la bande ni les 30 % » : `jeton_de_reglage` et
      `main` du juge sous l'option de la partie de réglage l'appellent (dans et hors de la fenêtre du regard unique).
    ② CONTEXTE D'APPEL — `jeton_de_reglage` ; `main` (option `CONTRATS.OPTION_DE_LA_PARTIE_DE_REGLAGE`).
    ③ ENTRÉE — `fiche` : la ligne du registre · `seances` : TOUTES les dates de séance des cours lus · `bornes` :
      (début, fin) de la fiche · `horizon` : entier > 0 ou `COMMUN.HORIZON_AUCUNE` · `derniere` : la dernière séance que
      l'appelant veut lire · `mod_jug` : `programmes/MODULE_JUGEMENT.py` chargé.
    ④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ ; `seances` sont TOUTES les séances des cours lus.
    ⑤ SORTIE — DEUX valeurs : la frontière 70/30 (ou None) ; le motif d'un refus, ou None si la lecture est permise.
      [rend: 2]
    ⑥ TRAITEMENT — ① horizon absent → refus ; « aucune » admis depuis le 28-11-2026 (A-1106 : bande de 21 séances
      après la purge, par la même fonction que la moulinette) ·
      ② frontière par `MODULE_JUGEMENT.frontiere_de_la_fiche` ; aucune → refus · ③ dernière séance gardée par
      `MODULE_JUGEMENT.fin_de_la_partie_de_reglage` sur les séances des bornes ; `derniere` vide ou après elle → refus.
    ⑦ UNITÉ — Des séances ; des dates.
    ⑧ POURQUOI — Voir `JetonDeReglage` ; la frontière et la bande ne s'établissent qu'au module de jugement (R-708).
    ⑨ CE QUI CLOCHE — `derniere` AVANT la dernière séance permise est accepté : lire moins est toujours permis (la
      moulinette lit jusqu'à la bande de l'horizon le plus long de la combinatoire, plus large que celle de la fiche).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève la coupure (frontière hors du calendrier). Aucun appel ne boucle.
      [sort: non]
    """
    import COMMUN as _CO
    if horizon is None:
        return None, "horizon absent : pas de bande retirée, rien n'est joué"
    frontiere = mod_jug.frontiere_de_la_fiche(fiche, seances, bornes)
    if frontiere is None:
        return None, "aucune séance des cours lus dans les bornes de la fiche : pas de frontière 70/30"
    dedans = [d for d in seances if bornes[0] <= d <= bornes[1]]
    limite, largeur = mod_jug.fin_de_la_partie_de_reglage(
        dedans, horizon if horizon is _CO.HORIZON_AUCUNE else int(horizon), frontiere)
    if limite is None or not derniere or str(derniere) > limite:
        return frontiere, ("la lecture demandée va jusqu'au %s, la partie de réglage s'arrête au %s (bande de %s séances "
                           "avant la frontière %s) : la moulinette ne lit ni la bande ni les 30 %%"
                           % (derniere, limite, largeur, frontiere))
    return frontiere, None


def _reglage_valable(jeton, qui, derniere):
    """Dit si un jeton de réglage couvre des séances jouées jusqu'à `derniere` pour la fiche `qui`.

    ① RÔLE — La seule vérification d'un jeton de réglage à la garde du regard unique (R-708).
    ② CONTEXTE D'APPEL — `_garde_du_regard_unique`.
    ③ ENTRÉE — `jeton` : un `JetonDeReglage` · `qui` : l'identifiant de la fiche jouée, ou None (`jouer_une_entree`)
      · `derniere` : la dernière séance jouée, AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai ou faux ; le motif d'un refus, ou None.
      [rend: 2]
    ⑥ TRAITEMENT — Faux si le sceau n'est pas `_SCEAU_DE_REGLAGE` · si `qui` n'est ni None ni la fiche du jeton · si
      `derniere` est après la dernière séance permise. Sinon vrai.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Une séance de la bande ou des 30 % lue par la moulinette serait un regard sur les années d'examen avant
      le juge (n°42, 31-10-2026 ; A-1063 ; A-1073).
    ⑨ CE QUI CLOCHE — Avec `qui` à None, seule la date se confronte (même limite que le reçu, ③ de la garde).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    if jeton.sceau is not _SCEAU_DE_REGLAGE:
        return False, "jeton de réglage sans sceau : il n'a pas été rendu par jeton_de_reglage"
    if qui is not None and qui != jeton.fiche_id:
        return False, "jeton de réglage de la fiche %s, pas de %r" % (jeton.fiche_id, qui)
    if str(derniere) > jeton.derniere:
        return False, ("le jeu lit jusqu'au %s, après la dernière séance de la partie de réglage (%s) : la bande retirée "
                       "et les 30 %% (à partir du %s) ne se lisent qu'au jugement, UNE fois, après la déclaration datée "
                       "de la stratégie (A-1073)" % (derniere, jeton.derniere, jeton.frontiere))
    return True, None


class _SortieMarquee(object):
    """Un flux de sortie dont chaque ligne commence par la marque d'un essai.

    ① RÔLE — Tenir la règle d'A-863 : toute ligne écrite sous l'option d'essai commence par
      CONTRATS.STATUT_D_ESSAI (« ESSAI — NI RÉSULTAT NI SÉLECTION »).
    ② CONTEXTE D'APPEL — `marquer_la_sortie`, qui remplace `sys.stdout` et `sys.stderr`.
    ③ ENTRÉE — `flux` : le flux d'origine · `marque` : le texte à poser en tête de ligne.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — `write` pose la marque devant le premier caractère de chaque ligne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une ligne recopiée seule (sur un téléphone, dans SORTIE.txt) garde sa nature d'essai.
    ⑨ CE QUI CLOCHE — Ce qu'un sous-processus écrit directement sur le descripteur n'est pas marqué.
    ⑩ EFFET — Écrit sur le flux d'origine.
    ⑪ TERMINAISON — —
    """

    def __init__(self, flux, marque):
        """Range le flux et la marque.

        ① RÔLE — Construire le flux marqué.
        ② CONTEXTE D'APPEL — `marquer_la_sortie`.
        ③ ENTRÉE — `self` : le flux marqué · `flux` : le flux d'origine · `marque` : le texte à poser en tête de ligne.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Recopier ; la prochaine écriture commence une ligne.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Voir la classe.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit l'objet.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.flux, self.marque, self.debut = flux, marque, True

    def write(self, texte):
        """Écrit `texte`, la marque devant chaque début de ligne.

        ① RÔLE — Marquer chaque ligne écrite.
        ② CONTEXTE D'APPEL — `print` et toute écriture sur `sys.stdout` ou `sys.stderr` du processus.
        ③ ENTRÉE — `self` : le flux marqué · `texte` : ce qui est écrit, un morceau de ligne ou plusieurs lignes.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le nombre de caractères reçus.
          [rend: 1]
        ⑥ TRAITEMENT — Couper aux fins de ligne, poser la marque devant chaque début de ligne.
        ⑦ UNITÉ — Des caractères.
        ⑧ POURQUOI — Voir la classe.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Écrit sur le flux d'origine.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        for morceau in str(texte).splitlines(True):
            if self.debut:
                self.flux.write(self.marque + " · ")
            self.flux.write(morceau)
            self.debut = morceau.endswith("\n")
        return len(texte)

    def flush(self):
        """Vide le flux d'origine.

        ① RÔLE — Vider le flux d'origine.
        ② CONTEXTE D'APPEL — `print(..., flush=True)`, la fin du processus.
        ③ ENTRÉE — `self` : le flux marqué.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Aucune valeur.
          [rend: rien]
        ⑥ TRAITEMENT — Déléguer au flux d'origine.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Voir la classe.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Vide le flux.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.flux.flush()


def marquer_la_sortie():
    """Marque toutes les lignes de la sortie standard et de la sortie d'erreur d'un essai.

    ① RÔLE — Poser la marque d'A-863 sur tout ce qu'écrit un processus lancé sous l'option d'essai.
    ② CONTEXTE D'APPEL — `main` du juge et `JOUER_LES_VERSIONS.main`, dès que l'option est lue, avant toute écriture.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — Remplacer `sys.stdout` et `sys.stderr` par des `_SortieMarquee`, une seule fois.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-863 : « sorties marquées ESSAI — NI RÉSULTAT NI SÉLECTION ».
    ⑨ CE QUI CLOCHE — Voir `_SortieMarquee`, ⑨.
    ⑩ EFFET — Change les flux du processus.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    if not isinstance(sys.stdout, _SortieMarquee):
        sys.stdout = _SortieMarquee(sys.stdout, _C.STATUT_D_ESSAI)
    if not isinstance(sys.stderr, _SortieMarquee):
        sys.stderr = _SortieMarquee(sys.stderr, _C.STATUT_D_ESSAI)


_TRENTE_DES_FICHES = {}


def trente_pour_cent_de_la_fiche(fiche, racine=None):
    """Rend la frontière et la fin des 30 % d'une fiche RÉGLÉE SUR LES 20 ANS (cas 2), ou None pour une autre fiche.

    ① RÔLE — Donner à la garde du regard unique la fenêtre des 30 % DE LA FICHE (point 39 de la file vérifiée du
      27-11-2026, « L1-1 TRANCHÉ (A-777, A-853, A-1073) : adapter la garde du regard unique au cas 2 (fenêtre = 30 % de la
      fiche), reçu = déclaration datée d'IND-001 »).
    ② CONTEXTE D'APPEL — `jouer`, une fois par appel, quand il n'a pas de jeton (essai ou réglage) ; les épreuves.
    ③ ENTRÉE — `fiche` : la ligne du registre (dictionnaire) · `racine` : la racine du dépôt, None = celle de ce
      programme (programmes/..).
    ④ CONDITIONS D'ENTRÉE — Le calendrier de la Bourse lisible sous la racine (`CALENDRIER_DE_LA_BOURSE.lire_les_seances`).
    ⑤ SORTIE — UNE valeur : (frontière, fin) en AAAA-MM-JJ, ou None quand la fiche n'est pas réglée sur les 20 ans
      (sa période déclarée ne touche pas la fenêtre du contrat 2000-2023 : cas 1, garde inchangée) ou quand sa période
      est illisible (la porte 0 refusera la fiche ailleurs).
      [rend: 1]
    ⑥ TRAITEMENT — ① bornes par `porte_0` · ② période qui ne touche pas la fenêtre du regard unique → None ·
      ③ à ⑤ délégués à `frontiere_au_calendrier` depuis le 03-12-2026 (même calcul, même mémoire) : ③ séances du CALENDRIER de la Bourse entre les bornes (pas celles des cours lus : joués sur le seul fichier maître
      2024-2026, les cours ne montreraient pas où tombe la frontière des 20 ans) · ④ `MODULE_JUGEMENT.frontiere_de_la_fiche`
      (la seule fonction qui l'établit, R-708) · ⑤ garder le résultat en mémoire par fiche et bornes.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Constat L1-1 du RELU de Cowork (27-11-2026) et D4 de L1-CORR : sans jeton, la garde ne protégeait que
      2000-2023 ; les 30 % d'IND-001-RETEST tombent en grande partie APRÈS 2023 et pouvaient être joués sur le fichier
      maître sans reçu. Le cas 2 est « réglée sur les 20 ans » (CONTRATS_DES_FICHIERS, champ `cas` de la déclaration).
    ⑨ CE QUI CLOCHE — ① Une fiche du cas 2 dont la période ne toucherait pas 2000-2023 (une stratégie passée sur 2024 et
      après seulement, décision du 20-11-2026) n'est pas reconnue ici : ses 30 % restent sans garde (signalé dans la
      note du lot L1CORR2). ② La frontière se calcule sur le calendrier, la moulinette la calcule sur les cours lus :
      elles peuvent différer d'une séance (une séance du calendrier sans cours, ex. 2016-03-28).
    ⑩ EFFET — Lit le calendrier au premier appel pour une fiche.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève la lecture du calendrier.
      [sort: non]
    """
    porte = porte_0(dict(fiche))
    if len(porte) != 3 or not porte[0] or not porte[2]:
        return None
    if not touche_la_fenetre_du_regard_unique(str(porte[2][0]), str(porte[2][1])):
        return None
    return frontiere_au_calendrier(fiche, racine)


def frontiere_au_calendrier(fiche, racine=None):
    """Rend la frontière 70/30 et la fin de la période d'une fiche, établies sur le CALENDRIER de la Bourse, QUELLE QUE
    SOIT sa période ; None si sa période est illisible ou ne porte aucune séance.

    ① RÔLE — Donner la frontière d'une fiche à qui doit la CONNAÎTRE, sans le tri « la fiche touche-t-elle 2000-2023 ? »
      qui n'appartient qu'à la garde du regard unique (`trente_pour_cent_de_la_fiche`).
    ② CONTEXTE D'APPEL — `trente_pour_cent_de_la_fiche` (après son tri) ; `JUGER_UNE_FICHE.juger_une_fiche`, cas 2,
      contrôle de la frontière décidée (JQ-4, A-1155), une fois par jugement.
    ③ ENTRÉE — `fiche` : la ligne du registre (dictionnaire) · `racine` : la racine du dépôt, None = celle de ce
      programme (programmes/..).
    ④ CONDITIONS D'ENTRÉE — Le calendrier de la Bourse lisible sous la racine (`CALENDRIER_DE_LA_BOURSE.lire_les_seances`).
    ⑤ SORTIE — UNE valeur : (frontière, fin) en AAAA-MM-JJ, ou None (période illisible pour `porte_0`, ou aucune séance
      dans les bornes).
      [rend: 1]
    ⑥ TRAITEMENT — ① bornes par `porte_0` · ② séances du calendrier entre les bornes · ③ `MODULE_JUGEMENT.frontiere_de_la_fiche`
      (la seule fonction qui l'établit, R-708) · ④ résultat gardé en mémoire par racine, fiche, bornes et frontière
      déclarée (`_TRENTE_DES_FICHES`, la même mémoire qu'avant la séparation).
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Le 03-12-2026, la répétition générale (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py)
      a rendu « la fiche coupe au None » : la porte lisait la frontière par `trente_pour_cent_de_la_fiche`, qui rend None
      pour toute fiche dont la période ne touche pas 2000-2023 (son ⑨ ①). La frontière d'une fiche réglée sur 2024-2025
      existe pourtant ; « None » mêlait « pas de frontière » et « hors de la fenêtre du regard ». La garde, elle, garde
      son tri, inchangé.
    ⑨ CE QUI CLOCHE — La frontière se calcule sur le calendrier, la moulinette la calcule sur les cours lus : elles
      peuvent différer d'une séance (une séance du calendrier sans cours, ex. 2016-03-28 ; repris de
      `trente_pour_cent_de_la_fiche`).
    ⑩ EFFET — Lit le calendrier au premier appel pour une fiche.
    ⑪ TERMINAISON — Rend la main ; lève ce que lèvent la lecture du calendrier et `frontiere_de_la_fiche` (ValueError).
      [sort: non]
    """
    porte = porte_0(dict(fiche))
    if len(porte) != 3 or not porte[0] or not porte[2]:
        return None
    b0, b1 = str(porte[2][0]), str(porte[2][1])
    racine = racine or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cle = (racine, fiche.get("id") or "", b0, b1, fiche.get("frontiere_70_30") or "")
    if cle not in _TRENTE_DES_FICHES:
        import datetime as _dt
        import CALENDRIER_DE_LA_BOURSE as _CAL
        sc = _CAL.lire_les_seances(racine)
        seances = [d.isoformat() for d, _e in _CAL.seances_entre(_dt.date.fromisoformat(b0), _dt.date.fromisoformat(b1),
                                                                   sc)]
        mj = charger_module(trouver(racine, "MODULE_JUGEMENT.py"), "jug_trente")
        fr = mj.frontiere_de_la_fiche(fiche, seances, (b0, b1))
        _TRENTE_DES_FICHES[cle] = None if fr is None else (fr, b1)
    return _TRENTE_DES_FICHES[cle]


def _garde_du_regard_unique(qui, premiere, derniere, periode, recu, nom_du_module=None, trente=None):
    """Exige le reçu d'une inscription au registre des essais dès que des séances jouées touchent la fenêtre du regard
    unique ; sinon lève, avant toute opération.

    ① RÔLE — LA garde du regard unique (R-505 ③), posée sur chaque calculateur de gain nommé : `jouer`,
      `jouer_une_entree` et `MODULE_C5_ETENDU_10.backtest_c5etendu10` (superviseur GITHUB, M1 ; superviseur J,
      réponse 2 ; relecteur REGARD, R-D4).
    ② CONTEXTE D'APPEL — `jouer` (une fois, avant le premier signal), `jouer_une_entree` (à chaque entrée),
      `backtest_c5etendu10` (une fois). Des sept appelants de `jouer`, seul `JUGER_UNE_FICHE` passe un reçu ; les
      autres REFUSENT dans la fenêtre ; `JUGER_SUR_8_CRITERES` refuse toujours.
    ③ ENTRÉE — `qui` : l'identifiant de la fiche jouée, ou None quand l'appelant ne la connaît pas · `premiere`,
      `derniere` : la première et la dernière séance jouée, textes AAAA-MM-JJ · `periode` : (début, fin) que le reçu
      doit couvrir, ou None · `recu` : (racine, nom d'entrée) rendu par `TENIR_LE_REGISTRE_DES_ESSAIS.preenregistrer`,
      ou None, ou le jeton d'un essai déclaré (`jeton_d_essai`, A-863) · `nom_du_module` : le nom du fichier du module,
      ou None — si donné, la fiche du reçu doit nommer ce module (`backtest_c5etendu10`, qui ne connaît pas sa fiche) ·
      `trente` : (frontière, fin) des 30 % de la fiche, rendu par `trente_pour_cent_de_la_fiche`, ou None (28-11-2026).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur : rend la main si la garde passe.
      [rend: rien]
    ⑥ TRAITEMENT — ① la fenêtre au contrat (`CONTRATS_DES_FICHIERS.fenetre_du_regard_unique`) · ② [premiere,
      derniere] ne touche ni la fenêtre ni les 30 % de la fiche (`trente`, cas 2 : derniere ≥ frontière et premiere ≤
      fin) → rendre la main sans rien lire · ②bis un jeton d'essai → rendre la main s'il
      vaut pour `qui` et `nom_du_module` (`_jeton_valable`), lever sinon (A-863) · ②ter un jeton de réglage (cas 2,
      27-11-2026) → rendre la main s'il couvre `qui` et `derniere` (`_reglage_valable`), lever sinon · ③ pas de reçu → lever · ④ reçu déjà lu
      dans ce processus → son entrée en mémoire, sans relire · ⑤ sinon le registre lu sur la branche des regards (`lire_le_registre`, après
      fetch ; il signale aussi un dépôt distant qui n'est pas le dépôt commun), sans défaut ; l'entrée nommée est un
      PREENREGISTREMENT ; aucun RESULTAT ne la clôt ; si `qui` est donné, il (forme canonique) est la fiche du reçu —
      ou, pour un reçu d'ENVOI (`TENIR_LE_REGISTRE_DES_ESSAIS.versions_d_un_recu_d_envoi`, lot M1FUS4), l'une de ses
      versions, jamais sa mère ; sa
      fiche nomme `nom_du_module` s'il est donné ; sa période couvre `periode` (sans période : refus) — sinon lever.
    ⑦ UNITÉ — Des séances (dates AAAA-MM-JJ comparées en texte).
    ⑧ POURQUOI — Le reçu d'envoi (décision du Chat par délégation, A-1160, A-1184, 03-12-2026 à 09h50 : « un regard
      préenregistré qui couvre l'envoi entier ») : les versions qu'il couvre sont écrites et poussées AVANT le jeu,
      comme la fiche d'un reçu ordinaire ; il se ferme par UN résultat, après quoi il ne vaut plus pour aucune.
      La garde porte sur le moment où l'on JOUE, pas sur celui où l'on lit (superviseur GITHUB, M6). Un
      reçu clos par son RÉSULTAT a déjà servi : le rejeu le plus naturel (relecteur REGARD, R-D5). Un reçu d'une copie
      ou d'un dépôt jetable est refusé par la lecture (R-D3). Première et dernière séance plutôt que chaque barre :
      hors fenêtre, rien n'est parcouru (C5 reste identique au golden).
    ⑨ CE QUI CLOCHE — ① FILET CONTRE L'ERREUR D'AGENT, PAS CONTRE UN FAUSSAIRE (limite J1, décidée par Jean-Luc le
      12-11-2026 à 08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708). ② Une série qui saute la fenêtre (avant 2000 puis après 2023) est prise pour la toucher : côté strict.
      ③ `jouer_une_entree` ne connaît pas sa fiche : le reçu n'y est confronté qu'à la période. ④ Des calculateurs non
      nommés ici (`MODULE_JUGEMENT.etalon_hasard` appelé seul, des frais propres à `JUGER_SUR_8_CRITERES`) ne sont pas
      gardés : relevé par énumération (superviseur REGARD, M6). ⑤ Le cas 2 de R-505 n'est plus bloqué pour la
      moulinette (jeton de réglage, 27-11-2026) ; mais SANS jeton, la fenêtre protégée reste celle du cas 1
      (2000-2023) : les 30 % d'une fiche du cas 2 qui tombent après 2023 (IND-001-RETEST sur le fichier maître
      2024-2026) n'étaient pas gardés ici ; depuis le 28-11-2026 (L1-1 tranché : A-777, A-853, A-1073), `trente` les
      garde quand l'appelant le passe (`jouer` le passe ; `jouer_une_entree` et `backtest_c5etendu10` non : ils ne
      connaissent pas la fiche — limite signalée).
    ⑩ EFFET — Lit la branche des regards (réseau) seulement si la fenêtre est touchée.
    ⑪ TERMINAISON — Rend la main ou lève RegardNonInscrit ; le fetch peut ne pas revenir.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    debut, fin = _C.fenetre_du_regard_unique()
    # LES 30 % DE LA FICHE DU CAS 2 (L1-1 tranché, 28-11-2026) : touchés dès qu'une séance jouée est à la frontière ou
    # après, jusqu'à la fin de la fiche
    dans_les_30 = bool(trente) and bool(premiere) and str(derniere) >= trente[0] and str(premiere) <= trente[1]
    if not touche_la_fenetre_du_regard_unique(premiere, derniere) and not dans_les_30:
        return
    cause = "fiche %s : séances jouées de %s à %s, dans la fenêtre du regard unique %s..%s" % (
        qui or "(non nommée)", premiere, derniere, debut, fin)
    if dans_les_30:
        cause += " ou dans les 30 %% de la fiche (%s..%s)" % trente
    # L'ESSAI DÉCLARÉ (A-863) : un jeton rendu par `jeton_d_essai` tient lieu de reçu, y compris quand `qui` vaut None ;
    # un jeton qui ne vaut pas pour cette fiche, ce module ou ce lieu refuse, sans jamais se rabattre sur un reçu.
    if isinstance(recu, JetonDEssai):
        _ok, _motif = _jeton_valable(recu, qui, nom_du_module)
        if not _ok:
            raise RegardNonInscrit(cause + " : jeton d'essai refusé : " + _motif)
        return
    # LA PARTIE DE RÉGLAGE (cas 2 de R-505 v2, lot L1-CORR du 27-11-2026) : la moulinette sur les 70 % moins la bande
    # n'est pas un regard ; un jeton de réglage qui ne couvre pas la dernière séance jouée REFUSE, sans jamais se
    # rabattre sur un reçu — le jugement des 30 % passe par la déclaration datée (A-1073) et son reçu, jamais par lui.
    if isinstance(recu, JetonDeReglage):
        _ok, _motif = _reglage_valable(recu, qui, derniere)
        if not _ok:
            raise RegardNonInscrit(cause + " : " + _motif)
        return
    if recu is None:
        raise RegardNonInscrit(cause + " sans reçu d'inscription au registre des essais (R-505 ③)")
    import TENIR_LE_REGISTRE_DES_ESSAIS as _TR
    racine, nom = recu
    e = _RECUS_VERIFIES.get(tuple(recu))
    if e is None:
        entrees, defauts = _TR.lire_le_registre(racine)
        if defauts:
            raise RegardNonInscrit(cause + " : registre des essais illisible ou abîmé : " + defauts[0])
        e = entrees.get(nom)
        if not e or e.get("nature") != "PREENREGISTREMENT":
            raise RegardNonInscrit(cause + " : reçu %r absent de la branche des regards" % (nom,))
        if any(x.get("nature") == "RESULTAT" and x.get("preenregistrement") == nom for x in entrees.values()):
            raise RegardNonInscrit(cause + " : le reçu %s est déjà clos par son résultat" % nom)
    if qui is not None:
        canon, raison = _C.identite_de_la_fiche(racine, qui)
        # LE REÇU D'UN ENVOI (lot M1FUS4, 03-12-2026) : il couvre SES VERSIONS, et elles seules — pas sa mère, dont il
        # porte le `fiche_id` ; un reçu ordinaire couvre sa fiche, et elle seule (inchangé)
        _envoi = _TR.versions_d_un_recu_d_envoi(e)
        couvertes = [e["fiche_id"]] if _envoi is None else _envoi
        if canon is None or canon not in couvertes:
            raise RegardNonInscrit(cause + " : le reçu %s inscrit %s, pas celle-ci (%s)" % (
                nom, ("la fiche %s" % e["fiche_id"]) if _envoi is None else ("l'envoi %s" % _envoi),
                raison or canon))
    if nom_du_module is not None:
        f = _C.lire_les_fiches(racine).get(e["fiche_id"]) or {}
        if os.path.basename(declaration_du_signal(f)[0]) != nom_du_module:     # LA lecture du signal (T2-D2)
            raise RegardNonInscrit(cause + " : la fiche %s du reçu ne nomme pas le module %s" % (
                e["fiche_id"], nom_du_module))
    p = _TR._bornes(e["hypothese"].get("periode"))
    if not periode or p is None or not (p[0].isoformat() <= str(periode[0]) and str(periode[1]) <= p[1].isoformat()):
        raise RegardNonInscrit(cause + " : la période inscrite au reçu %s (%r) ne couvre pas la période jouée %r" % (
            nom, e["hypothese"].get("periode"), periode))
    _RECUS_VERIFIES[tuple(recu)] = e


def decoupage_pour_la_fiche(racine, fiche):
    """Rend le découpage du marché qu'une fiche exige pour être jouée : None pour « toujours », sinon le jour même.

    ① RÔLE — Le choix du découpage par défaut, à UN SEUL endroit du juge (A-1105, décision de Jean-Luc du 27-11-2026 à
      22h15 : le découpage du jour même dit où une version joue).
    ② CONTEXTE D'APPEL — `main`, avant `jouer` ; le voisinage de `juger`, avant chaque voisin ; les épreuves du lot
      W2e-FIX.
    ③ ENTRÉE — `racine` : le dossier joué · `fiche` : la fiche (case `quand_jouer`, absente = « toujours »).
    ④ CONDITIONS D'ENTRÉE — Pour une fiche autre que « toujours » : celles de `MODULE_QUAND_JOUER.decoupage_par_defaut`.
    ⑤ SORTIE — UNE valeur : None, ou un `MODULE_QUAND_JOUER.Decoupage` du jour même.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le réglage (`MODULE_QUAND_JOUER.lire_quand_jouer`) · ② « toujours » : None, rien n'est lu ·
      ③ sinon `decoupage_par_defaut(racine)`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une fiche « toujours » ne lit aucun fichier de plus : sa sortie est celle d'avant (golden inchangé).
    ⑨ CE QUI CLOCHE — `racine` None (un appelant de `juger` sans racine) lève pour une fiche « quand jouer ».
    ⑩ EFFET — Lit les fichiers de `decoupage_par_defaut` (une fois par racine).
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    import MODULE_QUAND_JOUER
    if MODULE_QUAND_JOUER.lire_quand_jouer(fiche.get("quand_jouer") or MODULE_QUAND_JOUER.TOUJOURS) is None:
        return None
    if racine is None:
        raise ValueError("fiche %s « quand jouer » sans racine : le découpage du jour même ne peut pas se lire"
                         % fiche.get("id"))
    return MODULE_QUAND_JOUER.decoupage_par_defaut(racine)


def jouer(fiche, cours, mnemo, mod_signal, mod_positions, periode=None, lecture=None, bareme=None,
          recu=None, types_de_marche=None):
    """Comptabilite JETONS ILLIMITES : TOUS les signaux joues. La selection d'un
    signal par jour ne concerne QUE la comptabilite UN JETON, ou il faut bien
    choisir puisqu'on ne detient qu'une position (A-79, 01-08-2026).

    ① RÔLE — Rejouer une stratégie sur l'historique et rendre la liste des
      opérations qu'elle aurait faites, chacune avec son gain net en euros, frais
      payés. C'est le cœur du juge des stratégies : tout ce qui suit — résumé, jugement, étalon de
      hasard — part de cette liste.
    ② CONTEXTE D'APPEL — Sept appels (relevé du superviseur J du 12-11-2026, M1) : les quatre ci-dessous, plus
      `programmes/JOUER_LES_VERSIONS.py` (deux appels) et `programmes/JUGER_UNE_FICHE.py` (la porte, SEUL appelant
      qui passe un reçu) ; les autres refusent dans la fenêtre du regard unique.
      · `main`, une fois par fiche recevable.
      · `calibrer`, une fois, sur la fiche de calibrage.
      · `_rejouer`, à l'intérieur de `juger`, une fois par variante de réglages
      quand le voisinage est mesuré.
      · `programmes/JUGER_SUR_8_CRITERES.py`, dans `_juger_une` (ligne 1216 au 31-10-2026).
    ③ ENTRÉE — `fiche` : la ligne de stratégie, où sont lus `tp`, `sl`, `horizon` et
      `univers` · `cours` : les séries par valeur, rendues par
      `charger_cours` ou par `lire_par_le_lecteur` · `mnemo` : la table qui traduit les codes courts en noms
      rapprochés · `mod_signal` : LE SIGNAL DE LA FICHE, un `SignalNomme` rendu par
      `signal_de_la_fiche` (depuis le 30-10-2026, A-542 ; avant, le module C5 et un nom de fonction lu dans
      `_fonction_signal`) ·
      `mod_positions` : le module qui décide des sorties et des frais · `periode` :
      le couple des bornes rendu par la porte 0, ou `None` pour ne pas borner.
      `main` passe toujours les bornes de la fiche. · `lecture` : le second rendu de
      `lire_par_le_lecteur` (passages dans l'indice, trous, composition), ou `None` pour
      jouer la série entière sans composition, comme avant le 26-10-2026 (A-577, étape 1). · `bareme` : le
      nom d'un barème de frais, None pour le barème réel (A-550, voir `jouer_une_entree`). · `recu` : (racine, nom)
      d'un préenregistrement poussé au registre des essais, ou None — EXIGÉ dès qu'une séance jouée tombe dans la
      fenêtre du regard unique (`_garde_du_regard_unique`, mission REGARD du 12-11-2026) ; ou le jeton d'un essai
      déclaré (`jeton_d_essai`, A-863), qui tient lieu de reçu aux deux gardes ; ou un jeton de réglage
      (`jeton_de_reglage`, 27-11-2026, cas 2 de R-505 v2) : la garde du regard passe tant que les cours reçus s'arrêtent
      à sa dernière séance permise ; il ne lève PAS le refus de la garde M. · `types_de_marche` (lot W2e,
      27-11-2026, A-1079) : le découpage du marché, un `MODULE_QUAND_JOUER.Decoupage`, ou None ; EXIGÉ si la fiche
      porte un réglage `quand_jouer` autre que « toujours » (sinon ValueError avant tout calcul) ; ici, aucun n'est
      choisi en silence : `main` et le voisinage de `juger` passent `decoupage_pour_la_fiche`, le découpage du jour
      même (A-1105, décision de Jean-Luc du 27-11-2026 à 22h15).
    ④ CONDITIONS D'ENTRÉE — La fiche doit avoir passé la porte 0 : l'objectif de
      gain, la perte acceptée et l'horizon doivent être lisibles, faute de quoi la
      fonction lève (un horizon illisible : ValueError depuis le 11-11-2026 ; « aucune »
      est lisible, par `lire_horizon_ou_aucune` ; le stop « sans stop » aussi, par `seuil_de_la_fiche_ou_aucun`,
      depuis le 11-11-2026, A-541). `mod_signal` doit être un `SignalNomme` — un module, ou une
      fonction prise ailleurs, est refusé par TypeError — et le module de positions
      doit exposer `vendre` et `frais_aller_retour` (depuis le 07-11-2026, lot ①a de J1 ; avant : `tester_seance`).
    ⑤ SORTIE — DEUX valeurs : la liste des opérations, et la liste des valeurs
      demandées par la fiche mais absentes des cours. Chaque opération porte la
      valeur, la date du signal, le prix d'entrée, le prix de sortie, le motif de
      sortie (TP, SL, leurs variantes de saut, HORIZON), le gain net en euros, depuis le
      28-09-2026 la date de sortie et, depuis le 29-10-2026, les frais des deux ordres en
      euros (`frais`, A-550) ; depuis le 27-11-2026 (lot W2e, A-1068), `glissement`, `net_glissement_paye` et
      `glissement_estime` (voir `jouer_une_entree`). Un signal d'un jour hors des types du réglage « quand jouer »
      n'est pas joué (A-1079).
      Mesuré le 20-09-2026 sur la fiche
      `C5E10-QA-V1` : 62 opérations, aucune valeur inconnue.
      [rend: 2]
    ⑥ TRAITEMENT — ⓪ refuser (ValueError) une fiche que le juge ne sait pas jouer
      — moment d'achat ou données hors des listes fermées, `manques_du_jeu`, depuis le
      31-10-2026 · ① lire l'objectif de gain, la perte acceptée (par
      `seuil_de_la_fiche`, la lecture unique, depuis le 31-10-2026) et l'horizon dans
      la fiche · ② traduire l'univers demandé, en séparant les valeurs connues des
      inconnues · ②bis avec une lecture, couper chaque série à ses trous
      (`couper_aux_trous`) et demander les signaux morceau par morceau ; l'achat et les
      sorties, eux, se jouent sur la série entière, à travers les trous (décision de Jean-Luc
      du 27-10-2026, 13h30) ; refuser un signal dont la séance d'achat est hors de l'indice
      (`dans_l_indice`) · ③ demander au signal de la fiche les séances qui déclenchent un
      achat · ④ écarter un signal sur la dernière séance, faute de lendemain pour
      entrer · ⑤ écarter un signal hors de la période déclarée · ⑥ entrer à
      l'ouverture du lendemain et poser les deux prix de sortie · ⑦ parcourir les
      séances DEPUIS LA SÉANCE D'ACHAT COMPRISE (R-608, depuis le 28-09-2026), dans
      la limite de l'horizon, et sortir à la première qui touche un seuil · ⑧ sortir
      à la clôture de la h-ième séance APRÈS l'achat si aucun seuil n'a été touché · ⑨ demander au module de positions les frais des DEUX ordres
      et retrancher · ⑩ ranger l'opération. Depuis le 28-10-2026, les gestes de la composition et ⑥ à ⑨ vivent dans
      `achat_admis` et `jouer_une_entree`, que l'étalon de hasard appelle aussi (R-708) ; mesuré : les opérations
      rendues sont identiques à l'octet (18 cas, 4 264 opérations, même empreinte avant et après).
    ⑦ UNITÉ — Les seuils sont des FRACTIONS du prix d'entrée. L'horizon se compte
      en SÉANCES de bourse. La quantité est un NOMBRE DE TITRES, fractionnaire. Les
      prix et les gains sont des EUROS, pour 100 000 € engagés par opération.
    ⑧ POURQUOI — LES SEUILS VIENNENT DE LA FICHE, JAMAIS DU CODE. L'objectif de
      gain, la perte acceptée et l'horizon sont lus dans `fiche["tp"]`,
      `fiche["sl"]` et `fiche["horizon"]`, c'est-à-dire dans la ligne du registre
      des stratégies `donnees/cac40_strategies.csv`. Mesuré le 20-09-2026 : la ligne
      `C5E10-QA-V1` y porte `+4.0%`, `-2.5%` et `20`, et le rapport affiche
      « TP +4.0% . SL -2.5% . horizon 20 seances ». Les mêmes trois chiffres sont
      écrits au REGISTRE sous la règle R-201, qui décrit la stratégie
      C5-ETENDU-10 : « TP +4 % · SL −2,5 % · 20 séances ».
      LES SORTIES VIENNENT DU MODULE DE POSITIONS, JAMAIS D'AILLEURS. Deux
      mécaniques de sortie coexistaient, découvertes le 25-08-2026 : le module de
      signal sortait au prix théorique, le module de positions au prix réellement
      disponible. Mesure du 26-08-2026 : 19 opérations sur 100 sortent sur un saut,
      et l'écart atteint +12 501 €, soit 11,2 % de l'étalon. Le module de positions
      fait foi, puisque c'est lui qui pilote les positions.
      LES FRAIS NE S'ÉCRIVENT PAS EN DUR. Leur propriétaire est le module de
      positions : 0,15 % de la valeur échangée à l'entrée ET à la sortie, soit
      307,50 € sur une sortie à +5 %, et non 300 € fixes. Un nombre recopié qui
      contredit son module est exactement ce que R-708 interdit ; quand le module
      n'expose pas la fonction de frais, cette fonction lève plutôt que de recopier
      un taux.
      TOUS LES SIGNAUX SONT JOUÉS : c'est la comptabilité « jetons illimités ».
      Choisir un signal par jour ne concerne que la comptabilité « un jeton », où
      il faut bien trancher puisqu'on ne détient qu'une position à la fois.
    ⑨ CE QUI CLOCHE —
      ① (RÉPARÉ LE 30-10-2026, A-542) Le nom de la fonction de signal avait un repli,
      `signaux`, écrit ici, et un autre, `signaux_c5etendu10`, écrit dans `main`, dans
      `calibrer` et dans `programmes/JUGER_SUR_8_CRITERES.py`. Il n'y a plus de repli :
      le signal est celui que la fiche nomme, lu par `signal_de_la_fiche` seule.
      ② UN SIGNAL SANS LENDEMAIN DISPARAÎT SANS ÊTRE COMPTÉ. Le signal de la
      dernière séance disponible est sauté, puisqu'il n'y a pas d'ouverture du
      lendemain pour entrer. C'est juste, mais rien ne le dit au rapport : un
      signal du jour, le seul qui intéresse une décision, est invisible.
      ③ LA QUANTITÉ DE TITRES EST FRACTIONNAIRE. Elle vaut 100 000 € divisés par le
      prix d'entrée, sans arrondi : à 47,31 € le titre, cela fait 2 113,72 titres.
      Aucun marché n'échange 0,72 titre, et le gain net s'en trouve légèrement
      surévalué. Le module de positions applique le même calcul, donc les deux sont
      d'accord, mais le chiffre reste une simulation d'un ordre impossible.
      ④ LES VALEURS INCONNUES SONT RENDUES, PAS COMPTÉES. La liste des inconnues
      remonte à l'appelant, qui l'affiche ; mais le rapport ne dit pas combien de
      valeurs de l'univers ont réellement été jouées. Une fiche dont neuf valeurs
      sur dix seraient introuvables produirait un résultat sur une seule valeur,
      avec une ligne d'alerte de même taille que pour une seule absente.
      ⑤ À TRAVERS UN TROU, L'HORIZON SE COMPTE EN SÉANCES QUI ONT UN COURS : une position
      qui traverse un trou de six séances (Bouygues, novembre 2011) est tenue six séances
      de calendrier de plus. Et un signal donné la veille d'un trou achète à la séance
      suivante qui a un cours, après le trou. Mesuré le 27-10-2026 : 41 séances sans cours
      au milieu des séries de l'historique des 20 ans, 32 coupures ; aucune dans le maître.
      ⑥ COMPOSITION DU JOUR (A-780, 02-12-2026) : l'univers vient de `valeurs_jouees` ; sans lecture qui dit la
      composition, ValueError avant tout calcul ; les sociétés sans barre ne sont pas « inconnues », la garde M les dit.
    ⑩ EFFET — Aucun sur le disque : ni lecture ni écriture de fichier, aucun accès
      réseau — SAUF la garde du regard unique, qui lit la branche des regards (fetch) quand la fenêtre est touchée. Elle APPELLE le module de signal et le module de positions, donc tout
      ce que ces modules font, elle le fait. Elle ne modifie pas les cours reçus.
    ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER, non rattrapées ici :
      RegardNonInscrit quand une séance jouée tombe dans la fenêtre du regard unique sans reçu valable (avant toute
      opération) ; ValueError quand la fiche n'est pas jouable (`manques_du_jeu`) ou qu'un seuil
      est illisible ou mal signé (`seuil_de_la_fiche`) ; `SignalRefuse` quand la
      sortie du signal est mal formée (contrôle de `SignalNomme`, 31-10-2026) —
      `main` en fait une fiche « REFUSÉE AU JEU » ;
      TypeError quand `mod_signal` n'est pas un
      `SignalNomme` ; l'erreur du module de positions quand il n'expose pas la
      fonction de frais ; et TOUTE ERREUR DE LA FONCTION DE SIGNAL NOMMÉE, par
      exemple ValueError sur un réglage de mauvaise valeur (graine « 7 » en texte)
      ou une fonction qui n'est pas un signal. `main` les rattrape fiche par fiche
      et met la fiche « EN ÉCHEC » (depuis le 31-10-2026) ; `_rejouer` est enveloppé
      par l'enveloppe de secours du voisinage dans `juger` ; la moulinette et le
      juge à 8 critères, qui jouent une fiche par lancement, s'arrêtent sur une
      trace ou un code non nul. Et un de ses appels peut ne pas
      revenir : la fonction de signal du module chargé est du code tiers, et rien
      ne borne son temps d'exécution.
      [sort: non]
    ⑫ DÉFINITIONS
      jetons illimités : la seconde comptabilité, où toute position s'ouvre
        sans limite ; elle ne correspond à aucun portefeuille réel.
      l'horizon : le nombre de séances pendant lesquelles une position est
        tenue si ni l'objectif de gain ni la perte acceptée ne sont atteints
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a
        lieu à l'ouverture de la séance suivante
      le SL : la perte acceptée qui ferme la position, une fraction du prix
        d'entrée — 0,025 vaut −2,5 %.
      le TP : l'objectif de gain qui ferme la position, une fraction du prix
        d'entrée — 0,040 vaut +4 %.
      un jeton : la comptabilité où une seule position peut être ouverte à la
        fois par stratégie ; un signal reçu pendant une position est ignoré.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      un saut : l'ouverture d'une séance au-delà du seuil de sortie, de sorte
        que la sortie ne se fait pas au prix prévu mais au prix d'ouverture
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
    
      C5-ETENDU-10 : le nom de la stratégie vivante ; ses seuils et son horizon sont lus dans `donnees/cac40_strategies.csv`.
      la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
"""
    bareme = bareme_des_verdicts(bareme, mod_positions)   # le barème des verdicts, sauf barème donné (D2)
    # UNE FICHE QUE LE JUGE NE SAIT PAS JOUER N'EST PAS JOUÉE, même par un appelant qui ne passe pas par la porte 0
    # (le juge à 8 critères) : points 5 et 9 du plan du juge, 31-10-2026.
    _non_jouable = manques_du_jeu(fiche)
    if _non_jouable:
        raise ValueError("fiche %s non jouable : %s" % (fiche.get("id") or "(sans identifiant)", " ; ".join(_non_jouable)))
    tp = seuil_de_la_fiche_ou_aucun(fiche, "tp")   # une fraction, ou une vente sur signal (A-645, 25-12-2026)
    # LE STOP : une fraction, ou « sans stop » (STOP_AUCUN, A-541, mission VENTE du 11-11-2026) : `vendre` le tient.
    sl = seuil_de_la_fiche_ou_aucun(fiche, "sl")
    # L'HORIZON : un entier de séances, ou « aucune » (HORIZON_AUCUNE, plan V7 bloc 4, 11-11-2026). Illisible, la
    # fiche est refusée ici, avec son motif, au lieu de tomber plus loin dans la vente.
    h = lire_horizon_ou_aucune(fiche["horizon"])
    if h is None:
        raise ValueError("fiche %s non jouable : horizon illisible %r" % (fiche.get("id") or "(sans identifiant)",
                                                                       fiche.get("horizon")))

    _achat = achat_de_la_fiche(fiche)   # None : l'ouverture du lendemain ; sinon un prix fixé (A-1666, 27-12-2026)
    # L'UNIVERS TRADUIT EN UN SEUL ENDROIT (`valeurs_jouees`, R-708) ; la composition du jour (A-780, 02-12-2026) y
    # exige la lecture du lecteur unique, avant tout calcul.
    univers, inconnus = valeurs_jouees(fiche, cours, mnemo, lecture)

    # LA GARDE DU REGARD UNIQUE (R-505 ③ ; mission REGARD du 12-11-2026) : une séance jouée dans la fenêtre exige le
    # reçu d'une inscription poussée au registre des essais ; sans lui, AUCUNE opération n'est rendue.
    _debuts = [str(cours[v][0]["date"]) for v in univers if cours[v]]
    _fins = [str(cours[v][-1]["date"]) for v in univers if cours[v]]
    _premiere = max([min(_debuts)] + ([str(periode[0])] if periode else [])) if _debuts else ""
    # LA GARDE M SUR LA PORTE QUI CONSOMME LE REGARD (Q-1 de Cowork, 14-11-2026) : avec un reçu et des séances jouées
    # dans la fenêtre du regard unique, la même fonction que `main`, AVANT la vérification du reçu
    if recu and touche_la_fenetre_du_regard_unique(_premiere, max(_fins, default="")):
        # un jeton de réglage porte sa racine comme un jeton d'essai ; il NE lève PAS le refus de la garde M
        # (`_jeton_valable` ne reconnaît que les jetons d'essai) : la règle la plus stricte, 27-11-2026
        _l_m, _refus_m = garde_composition(recu.racine if isinstance(recu, (JetonDEssai, JetonDeReglage)) else recu[0],
                                           fiche,
                                           (_premiere, max(_fins, default="")), recu, cours, mnemo, lecture)
        if _refus_m:
            raise UniversBorneSurLeRegard(_refus_m.strip())
    # une fiche SANS identifiant n'est jamais la fiche d'un reçu : « » ne se ramène à aucune fiche (T2-D4)
    # LES 30 % DE LA FICHE (L1-1 tranché, 28-11-2026) : calculés seulement sans jeton (un jeton se vérifie lui-même)
    _trente = None if isinstance(recu, (JetonDEssai, JetonDeReglage)) else trente_pour_cent_de_la_fiche(fiche)
    _garde_du_regard_unique(fiche.get("id") or "", _premiere, max(_fins, default=""), periode, recu, trente=_trente)

    # LE SIGNAL EST CELUI QUE LA FICHE NOMME, LU PAR `signal_de_la_fiche` SEULE (A-542, 30-10-2026) : plus aucun
    # repli — un module passé à la place, ou une fonction prise ailleurs, est refusé.
    if not isinstance(mod_signal, SignalNomme):
        raise TypeError("jouer attend le signal de la fiche, rendu par signal_de_la_fiche (A-542) ; recu %r"
                        % type(mod_signal).__name__)
    fn = mod_signal
    # LES COURS DES AUTRES VALEURS (C-35, 22-12-2026) : seulement pour une fiche qui les demande, par une vue bornée au jour
    _vue = VueDuMarche(cours, univers, lecture) if demande_les_autres(fiche) else None
    # LES AVIS DES BANQUES (A-1647, 24-12-2026) : jamais au-delà des cours reçus ; soir par soir, la vue tient l'horloge
    if demande_les_avis(fiche) and _fins:
        _vue.avis_connus = avis_pour_le_signal(fn.racine, max(_fins), mnemo)

    # L'HORIZON SE COMPTE EN SÉANCES DU CALENDRIER (R-112, A-950, lot L2 du 27-11-2026) : le calendrier, une fois par
    # fiche, par la seule définition (`MODULE_POSITIONS.calendrier_des_seances`) ; `vendre` y compte l'échéance.
    _cal = calendrier_pour_la_vente(cours, lecture, mod_positions)
    # LE RÉGLAGE « QUAND JOUER » (A-1079, lot W2e du 27-11-2026) : lu dans la fiche (case `quand_jouer`, absente =
    # « toujours », le comportement d'avant) ; le DÉCOUPAGE du marché est un PARAMÈTRE (`types_de_marche`, un
    # `MODULE_QUAND_JOUER.Decoupage`), jamais choisi ici en silence : les appelants qui connaissent la racine passent
    # `decoupage_pour_la_fiche` (le jour même, A-1105). Un réglage autre que « toujours » sans découpage est refusé
    # AVANT tout calcul.
    import MODULE_QUAND_JOUER
    import MODULE_GLISSEMENT   # la sensibilité du glissement de chaque opération jouée (lot W2e-FIX)
    _qj = (fiche.get("quand_jouer") or MODULE_QUAND_JOUER.TOUJOURS).strip()
    if MODULE_QUAND_JOUER.lire_quand_jouer(_qj) is not None and types_de_marche is None:
        MODULE_QUAND_JOUER.admis(_qj, None, "")   # lève, avec le motif écrit à un seul endroit
    ops = []
    for v in univers:
        # AVEC UNE LECTURE (A-577, étape 1) : les SIGNAUX se calculent morceau par morceau — aucun
        # indicateur ne traverse un trou ; la POSITION, elle, vit sur la série entière : l'achat se fait à
        # la séance suivante qui a un cours, et les sorties se testent sur les séances qui ont un cours,
        # à travers les trous (décision de Jean-Luc du 27-10-2026 à 13h30, « 1 la garder » : une position
        # ouverte avant un trou est gardée ; la vente forcée ne se fait qu'à la fin des données, comme
        # RealTest, « when the data ends before the test does »). Un achat n'a lieu que si la valeur est
        # dans le CAC 40 le jour de l'achat. Sans lecture : la série entière, comme avant.
        serie = cours[v]
        morceaux = [serie] if lecture is None else couper_aux_trous(serie, lecture["trous"].get(v, []))
        rang = {b["date"]: k for k, b in enumerate(serie)}
        for s in morceaux:
            for sg in (fn(s) if _vue is None else fn(s, _vue.pour(v))):
                i = sg["i"]
                d_sig = s[i]["date"]
                j = rang[d_sig] + 1           # la séance d'achat, dans la série entière
                if j >= len(serie):
                    continue                  # un signal sans lendemain : la fin des données
                if periode and not (periode[0] <= d_sig <= periode[1]):
                    continue
                if not MODULE_QUAND_JOUER.admis(_qj, types_de_marche, d_sig):
                    continue                  # hors des types de marché où la version joue (A-1079)
                # L'ACHAT ET LA SORTIE SE JOUENT DANS `jouer_une_entree`, LA SEULE MÉCANIQUE : l'étalon de hasard
                # l'appelle aussi (R-708 ; superviseur R-759 du 28-10-2026 : deux copies avaient déjà divergé
                # deux fois le 28-09-2026, sur les frais et sur la séance d'achat).
                op = jouer_une_entree(v, serie, j, tp, sl, h, mod_positions, lecture, bareme, recu, seances=_cal, achat=_achat)
                if op is None:
                    continue
                ops.append({"valeur": v, "date_signal": d_sig, "pe": op["pe"], "px": op["px"],
                            "motif": op["motif"], "net": op["net"], "date_sortie": op["date_sortie"],
                            "frais": op["frais"], "date_entree": op["date_entree"],
                            "glissement": op["glissement"], "net_glissement_paye": op["net_glissement_paye"],
                            "glissement_estime": op["glissement_estime"],
                            # R-113 (lot D) : le dividende brut déjà compris dans `net`, et ce qui ne l'est pas
                            "dividende": op["dividende"], "dividendes_inconnus": op["dividendes_inconnus"],
                            "dividendes_couverts": op["dividendes_couverts"],
                            "glissement_sensibilite": MODULE_GLISSEMENT.sensibilite_du_glissement(serie, j, op)})
    return ops, inconnus


# LE TEST « EN SUPPOSANT LE PIRE » (A-1382 ③, défini par A-1388) : le motif d'une opération ramenée au stop
MOTIF_DU_PIRE = "PIRE_COURS_MANQUANT"


def regle_du_pire(racine):
    """Lit dans SEUILS la règle du test « en supposant le pire », et refuse toute valeur non décidée.

    ① RÔLE — Donner au juge la règle du pire, lue comme une donnée (clé « pire_cours_manquant » du fichier des seuils
      en attente du REGISTRE), jamais écrite dans le code.
    ② CONTEXTE D'APPEL — `main`, une fois par fiche « composition du jour » jouée ; les épreuves.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — CONTRATS.SEUILS_EN_ATTENTE_DU_REGISTRE lisible (`MODULE_JUGEMENT.table_des_seuils_en_attente`).
    ⑤ SORTIE — DEUX valeurs : la règle (« stop ») ou None ; le motif d'impossibilité (texte vide si la règle est lue).
      [rend: 2]
    ⑥ TRAITEMENT — lire la table ; la valeur doit être dans CONTRATS.PIRE_COURS_MANQUANT_ADMIS.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1388 (décision de Jean-Luc du 10-12-2026 à 23h26, « 1 mais documente en auto portant ») : « le
      paramètre est lu dans SEUILS ». Une valeur inconnue (une faute de frappe, une règle non décidée) ne doit pas
      devenir un test silencieusement différent : elle est dite, et le test n'est pas fait.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main ; aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    import MODULE_JUGEMENT as _MJ
    v = _MJ.table_des_seuils_en_attente(racine).get("pire_cours_manquant", {}).get("valeur", "")
    if v not in _C.PIRE_COURS_MANQUANT_ADMIS:
        return None, ("règle du pire « %s » lue dans %s : non admise (admises : %s, A-1388)"
                      % (v, _C.SEUILS_EN_ATTENTE_DU_REGISTRE, ", ".join(_C.PIRE_COURS_MANQUANT_ADMIS)))
    return v, ""


def absorption_ou_sortie_le_dernier_jour(valeur, date, lecture):
    """Dit si la série d'une valeur s'arrête le jour où la société quitte le CAC 40 — en pratique, une ABSORPTION :
    `date` est la dernière séance d'un de ses passages dans l'indice.

    ① RÔLE — La preuve qu'une série s'arrête le jour même où la société sort de l'indice (absorption, ou sortie de
      l'indice le jour où la série s'arrête), et non parce qu'un cours manque pendant qu'elle y est.
    ② CONTEXTE D'APPEL — `jouer_en_supposant_le_pire` (A-1396) ; l'épreuve tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py.
    ③ ENTRÉE — `valeur` : la clé de lecture · `date` : AAAA-MM-JJ (la dernière barre de sa série) · `lecture` : le second
      rendu de `lire_par_le_lecteur` (« passages » : clé → liste des (entrée, sortie ou None), la composition historique
      d'A-780, lue dans donnees/sources_indice/PASSAGES_DANS_LE_CAC40.csv par le lecteur unique).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai si un passage de la valeur a pour dernière séance `date` (une sortie écrite, pas
      None) ; faux sinon — dont aucune composition connue (dans le doute, le pire).
      [rend: 1]
    ⑥ TRAITEMENT — comparer `date` à la dernière séance de chaque passage.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1396 (Jean-Luc, 11-12-2026 à 13h10 : vendre au dernier vrai cours connu), corrigé par A-1400
      (Jean-Luc, 11-12-2026 à 16h30, option 1). Mesuré par le superviseur R-759 du 11-12-2026 vers 16h25 sur le témoin
      des 20 ans, et remesuré par le Chat le même jour : 38 séries s'arrêtent avant la fin du fichier, 4 seulement le
      dernier jour d'un passage dans l'indice, et ces 4 sont des ABSORPTIONS — SORTIE47 = Vivendi (2000-12-08, Vivendi
      Universal entre le 2000-12-11), SORTIE57 = Aerospatiale Matra (2000-07-07, EADS cotée le 10-07-2000), SORTIE65 =
      Mittal Steel (2007-08-31, ArcelorMittal entre le 2007-09-03), TEC = Technip (2017-01-16, TechnipFMC cotée le
      17-01-2017). Une société simplement sortie de l'indice garde une série qui continue après sa sortie : elle n'est
      donc jamais « coupée ». Avis d'expert retenu par A-1400 : lors d'une absorption, le dernier cours vaut ce que
      l'actionnaire reçoit (des actions du repreneur, ou un prix d'offre) ; il n'a rien perdu ; A-1388 vise les cours
      qui MANQUENT.
    ⑨ CE QUI CLOCHE — La table des passages ne dit pas COMMENT l'actionnaire a été payé : une absorption payée surtout
      en titres d'un repreneur qui chute ensuite, un retrait de la cote à un prix inférieur au dernier cours, ou une
      faillite qui tomberait le dernier jour d'un passage seraient tous vendus au dernier cours ; ce sont les cas
      écrits dans « ce qui devrait faire rouvrir le sujet » d'A-1400.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    return any(s is not None and str(s) == str(date) for _e, s in ((lecture or {}).get("passages") or {}).get(valeur, []))


def _encore_detenue(o, serie, d_s, tp, sl, h, lecture, mod_positions):
    """Dit si la position d'une opération était encore détenue quand la série de sa valeur s'arrête.

    ① RÔLE — La question de ① d'A-1388 (« détenue au moment où ce cours disparaît »), posée à la seule décision de
      vente du dépôt.
    ② CONTEXTE D'APPEL — `jouer_en_supposant_le_pire`, pour une opération vendue à la dernière barre de sa série sans
      seuil touché, quand la séance suivante du calendrier n'a pas de cours ; l'épreuve
      tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py (P5b).
    ③ ENTRÉE — `o` : l'opération · `serie`, `d_s` : la série de sa valeur et ses dates · `tp`, `sl`, `h` : les seuils
      et l'horizon de la fiche (lus comme `jouer`) · `lecture` : le second rendu de `lire_par_le_lecteur` (« seances »,
      le calendrier sur lequel `jouer` compte l'échéance) · `mod_positions` : le module des positions.
    ④ CONDITIONS D'ENTRÉE — La date d'entrée est une séance de la série, sinon ValueError.
    ⑤ SORTIE — UNE valeur : vrai si `MODULE_POSITIONS.vendre`, en mode « garder », rend None (la série s'arrête avant
      que la position ne soit vendue) ; faux sinon (vendue à son échéance ou sur un seuil dans la série).
      [rend: 1]
    ⑥ TRAITEMENT — `vendre(serie, j, {tp, sl, horizon}, "garder", seances=…, dividendes=…)`, les mêmes arguments que
      `jouer_une_entree` (calendrier de la lecture, dividendes de `dividendes_de_la_position`) sauf le mode de fin ;
      l'horizon 0 passe par l'échéance datée du jour d'achat, comme `jouer_une_entree`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — PB-1 du relu préparatoire de Cowork (11-12-2026, BLOQUANT) : le test du pire ne cherchait la séance
      manquante d'après la dernière barre que pour le motif FIN_DES_DONNEES, que `vendre` ne pose que pour une fiche
      SANS horizon ; une fiche à horizon chiffré (C5 : 20 séances) encore détenue quand la série s'arrête est vendue à
      la dernière clôture avec le motif HORIZON, et gardait son gain. Preuve de Cowork, vraies barres d'Alstom (ALO,
      dernière barre le 2023-03-03), achat le 2023-02-28 : « pire : au_stop 0 | sortie 2023-03-03 motif HORIZON | net
      identique au reel : True ». C'est le contraire de la règle d'A-1388 (Jean-Luc, 10-12-2026 à 23h26 : une position
      détenue quand le cours disparaît est vendue au STOP). Le motif ne suffit pas à distinguer « vendue à l'échéance
      ce jour-là » de « série coupée avant l'échéance » ; `vendre` le sait (R-708 : la décision de vente vit à un seul
      endroit).
    ⑨ CE QUI CLOCHE — Une position dont l'échéance tombe exactement sur la dernière barre est vendue à l'échéance : elle
      n'est pas ramenée au stop, même si la séance suivante manque (elle était déjà vendue). · Le calendrier est celui de la lecture
      (`lecture["seances"]`) ; `jouer_une_entree` accepte aussi un calendrier passé à part (`seances=`, celui de `jouer`,
      `_cal`) : s'ils différaient, l'échéance serait comptée autrement ici (écart relevé par le superviseur R-759 du
      11-12-2026, non mesuré ; aujourd'hui `jouer` passe le calendrier de la lecture).
    ⑩ EFFET — Lit la table des dividendes.
    ⑪ TERMINAISON — Rend la main ou lève (date d'entrée absente, erreur de `vendre`). Aucun de mes appels ne peut ne pas
      revenir.
      [sort: non]
    """
    import bisect as _b2
    j = _b2.bisect_left(d_s, o["date_entree"])
    if j >= len(d_s) or d_s[j] != o["date_entree"]:
        raise ValueError("test du pire : la date d'entrée %s de %s n'est pas une séance de sa série"
                         % (o["date_entree"], o["valeur"]))
    duree = {"echeance": serie[j]["date"]} if (type(h) is int and h == 0) else {"horizon": h}
    div = mod_positions.dividendes_de_la_position(o["valeur"], serie[j]["date"])
    v = mod_positions.vendre(serie, j, dict({"tp": tp, "sl": sl}, **duree), "garder",
                             seances=(lecture or {}).get("seances"), dividendes=div["detachements"])
    return v is None


def jouer_en_supposant_le_pire(fiche, ops, cours, lecture, mod_positions, regle, bareme=None,
                               absorptions_au_dernier_cours=True):
    """Rejoue les opérations d'une fiche en supposant le PIRE pour chaque cours manquant (A-1388).

    ① RÔLE — Le test « en supposant le pire » d'A-1382 ③, tel que Jean-Luc l'a défini (A-1388) : ① une position
      DÉTENUE au moment où le cours de son action disparaît est vendue au STOP de la stratégie, dès la première séance
      manquante ; ② un jour où l'action n'a pas de cours, elle ne peut pas être achetée ; ③ aucun cours n'est inventé.
      Le tout sous le CRITÈRE d'A-1388 : le pire ne peut que dégrader le résultat, jamais l'améliorer.
    ② CONTEXTE D'APPEL — `main`, après `jouer`, pour une fiche « composition du jour » ; les épreuves
      (tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py).
    ③ ENTRÉE — `fiche` (son `tp` et son `sl`, lus par `seuil_de_la_fiche_ou_aucun`) · `ops` : les opérations rendues
      par `jouer` (ce test ne rejoue aucun signal, il reprend chaque opération jouée) · `cours` : les séries jouées ·
      `lecture` : le second rendu de `lire_par_le_lecteur` (« seances », le calendrier officiel) · `mod_positions` :
      le module des positions (`vendre`, `dividendes_de_la_position`, et par `chiffrer_la_vente` ses frais) ·
      `regle` : la règle lue par `regle_du_pire` · `bareme` : celui de `jouer` (None : `bareme_des_verdicts`) ·
      `absorptions_au_dernier_cours` (A-1396, A-1400) : True par défaut, une position détenue dont la série s'arrête le
      jour où la société quitte le CAC 40 (absorption) garde sa vente réelle au dernier vrai cours ; False rejoue
      l'ancienne règle (stop), pour la comparaison du verdict.
    ④ CONDITIONS D'ENTRÉE — `regle` vaut « stop » ; chaque opération porte valeur, date_signal, date_entree,
      date_sortie, pe, net, motif ; sa date d'entrée est une séance de la série de sa valeur ; `lecture["seances"]`
      est le calendrier des séances du fichier lu.
    ⑤ SORTIE — DEUX valeurs : la liste des opérations sous l'hypothèse du pire (None si le test n'a pas pu se faire :
      fiche « sans stop » dont une position est DÉTENUE quand le cours disparaît, P-2 du 11-12-2026 ; le dictionnaire
      porte alors « non_fait » vrai) ; un dictionnaire {« retirees » : les opérations GAGNANTES (ou nulles) dont la séance
      d'achat n'avait pas de cours, retirées ; « perdantes_gardees » : les opérations PERDANTES dont la séance d'achat
      n'avait pas de cours, gardées avec leur perte ; « au_stop » : les opérations RÉELLEMENT changées par la vente au
      stop ; « absorptions_ou_sorties_le_dernier_jour » : les opérations détenues dont la série s'arrête le dernier
      jour d'un passage dans l'indice (absorption), gardées à leur vente réelle (A-1396, A-1400) ; « motif » : texte,
      vide si le test est fait}. Aucune valeur si le gain jugé de la vente au stop ou de l'opération reçue n'est pas un
      nombre fini : ValueError (Q6-1, voir ⑨ et ⑪), que `test_du_pire_de_la_fiche` rend « EN ÉCHEC », compté en échec.
      [rend: 2]
    ⑥ TRAITEMENT — Le calendrier est borné à la dernière date des cours REÇUS (une partie de réglage coupe les cours :
      les séances d'après ne sont pas « manquantes »). Pour chaque opération :
      ② la séance qui suit le signal dans le calendrier n'a pas de cours pour la valeur (`jouer` aurait acheté à la
      barre suivante) → l'opération compte pour min(gain jugé, 0) (P5-1 : `gain_juge_de`) : GAGNANTE, elle est retirée (elle ne gagne pas) ;
      PERDANTE, elle est gardée telle quelle (elle garde sa perte) ;
      ① sinon, la première séance du calendrier après l'achat, jusqu'à la vente comprise — et, pour une position
      vendue à la dernière barre de sa série sans seuil touché et que `vendre` dit encore détenue quand la série
      s'arrête (`_encore_detenue`, quel que soit le motif reçu : HORIZON pour une fiche à horizon chiffré,
      FIN_DES_DONNEES sans horizon ; PB-1 de Cowork, 11-12-2026), la séance qui suit sa dernière barre — sans cours
      pour la valeur : la vente au stop ce jour-là. Le STOP EN VIGUEUR vient de `MODULE_POSITIONS.vendre` (la seule
      décision de vente, R-708), appelée sur les seules barres d'AVANT la séance manquante, échéance datée à la
      dernière d'entre elles : elle rend le stop arrondi (n°311), baissé des dividendes détachés (R-113), et le
      dividende par titre ; une vente qu'elle déciderait AVANT la séance manquante (un seuil touché) contredit
      l'opération reçue → ValueError. Le chiffrage passe par `chiffrer_la_vente` (le même que `jouer_une_entree`) :
      frais des deux ordres, dividende, et glissement d'une vente sur stop (motif « SL » pour `MODULE_GLISSEMENT`),
      demi-fourchette estimée sur les seules barres d'avant la séance manquante ; la série passée au chiffrage est
      celle d'avant la séance manquante plus une séance qui ne porte QUE sa date (aucun prix inventé) ; la sensibilité
      du glissement est recalculée de même. L'opération au stop ne remplace la réelle que si son gain JUGÉ est
      PLUS PETIT (P5-1, 12-12-2026) — et seulement entre deux gains jugés FINIS : un NaN ou un infini, d'un côté ou de
      l'autre, lève ValueError (Q6-1, 12-12-2026) ; sinon la réelle reste, inchangée, et n'est pas comptée « ramenée au stop » ;
      ③ sinon l'opération est gardée telle quelle.
      INVARIANT (P5-1, 12-12-2026) : `refus_de_l_invariant_du_pire` sur la liste finale ; total du pire > total réel
      jugé, ou NaN → (None, détail « non_fait » vrai, motif qui donne les deux totaux) → NON TRANCHÉE.
      ABSORPTION, OU SORTIE DE L'INDICE LE JOUR OÙ LA SÉRIE S'ARRÊTE (A-1396, décision de Jean-Luc du Ven 11-12-2026
      à 13h10, « Ok, prenons le vendre dernier cours vrai connu … » ; corrigée par A-1400, 16h30, option 1) : avec
      `absorptions_au_dernier_cours` (vrai par défaut), une position encore détenue quand la série s'arrête le jour
      même où la société quitte l'indice (`absorption_ou_sortie_le_dernier_jour` : sa dernière barre est la dernière
      séance d'un passage dans l'indice ; sur le témoin des 20 ans, ce sont 4 absorptions, voir son ⑧) garde sa vente
      réelle au dernier vrai cours (rendue telle quelle, comptée dans « absorptions_ou_sorties_le_dernier_jour ») ;
      faux : l'ancienne règle, vendue au stop — pour les éléments de comparaison que `test_du_pire_de_la_fiche` écrit
      dans la ligne du verdict. Le jour de sortie compte DANS l'indice (`dans_l_indice`, bornes comprises) : ce qui
      décide n'est pas « dans l'indice à sa dernière barre » mais « sa dernière barre est le DERNIER jour d'un
      passage ». Dans tout autre cas (cause inconnue ; série coupée un autre jour que le dernier d'un passage, par
      exemple Alstom, coupée le 2023-03-03 alors qu'elle reste dans l'indice jusqu'au 2024-03-15), le pire.
    ⑦ UNITÉ — Euros (100 000 € par opération, comme `jouer_une_entree`) ; séances du calendrier ; `sl` en fraction.
    ⑧ POURQUOI — A-1388 (Jean-Luc, 10-12-2026 à 23h26, « 1 mais documente en auto portant », après « Explique »,
      « Je n'ai rien compris. Dans quel cas on serait dans ce cas-là ? », « pourquoi on a besoin d'avoir les cours
      passés ? » et « comment sais-tu qu'il y aura des trous ? ») : on teste sur les sociétés réellement dans le CAC à
      chaque date (A-780, contre le biais du survivant) ; certains cours manquent (7 494 séances × sociétés mesurées
      le 10-12-2026) ; pour vérifier que ces trous n'embellissent pas le résultat, on suppose que chaque fois qu'un
      cours manque, ça s'est mal passé. Exemple donné à Jean-Luc : une stratégie qui détient Peugeot quand son cours
      disparaît de nos fichiers en 2017 est comptée perdante au stop. Le CRITÈRE, proposé par l'agent et repris dans
      A-1388 : « le pire ne peut que dégrader le résultat, jamais l'améliorer, sans inventer de cours ». C'est lui qui
      fixe les deux « plus petit » de ⑥ :
      · la vente au stop ne remonte jamais une position déjà sortie plus bas (saut d'ouverture) ;
      · l'achat impossible compte pour min(gain net, 0). DÉFAUT CHIFFRÉ qui l'a imposé (superviseur R-759 du
        11-12-2026, mesuré sur de vraies barres d'Alstom du témoin des 20 ans) : la première version RETIRAIT toute
        opération qu'on ne pouvait pas acheter ; deux opérations, l'une signalée le 2016-01-19 (séance d'achat du
        2016-01-20 sans cours) perdante de −2 500 €, l'autre gagnante de +300 € : total réel −2 200 €, total « du
        pire » +300 €, et la ligne disait « LE VERDICT CHANGE : perdante → gagnante » — le pire AMÉLIORAIT le
        résultat. Retirer une perte embellit ; garder la perte et retirer le gain ne peut que dégrader. Depuis : −2 200 €
        des deux côtés, « VERDICT INCHANGE (perdante) ». Conséquence : le TOTAL du pire est toujours inférieur ou égal
        au total réel (épreuve P8).
      Le stop passe par `vendre` et le chiffrage par `chiffrer_la_vente` parce que deux implémentations d'une même
      chose divergent toujours (R-708) : la première version recalculait quantité, prix (sans l'arrondi n°311 ni la
      baisse des dividendes) et frais, et laissait faux le glissement, le gain glissement payé et le dividende.
    ⑨ CE QUI CLOCHE — Une fiche « sans stop » n'a pas de perte maximale prévue : la règle ② s'applique, mais une
      position détenue quand le cours disparaît rend le test NON FAIT (None, « non_fait »), compté en échec — décision
      du Chat du 11-12-2026 (P-2), à confirmer par Jean-Luc (A-1394). · Le test ne mesure pas ce que la stratégie aurait gagné ou perdu sur les sociétés qu'elle n'a jamais pu
      voir (limite écrite dans A-1388). · Le remplacement au stop compare le gain `net` (frais payés) : le gain
      glissement payé de l'opération au stop peut, en théorie, dépasser celui de la réelle (glissement réel plus fort) ;
      non mesuré. · Un dividende détaché LE JOUR de la séance manquante n'est pas compté (aucune barre ce jour-là).
      · Q6-1 du relu préparatoire 6 de Cowork (12-12-2026) : un gain jugé NaN de la vente au stop rendait `NaN < x`
      faux, l'opération réelle était gardée sans le dire et l'invariant (qui ne lit que la liste finale) ne le voyait
      pas — sortie de Cowork : « stop chiffre NaN, reel +999 … 0 ramenee(s) au stop … VERDICT INCHANGE (gagnante) ».
      Depuis : ValueError, donc test « EN ÉCHEC », compté en échec, et une VALIDÉE devient NON TRANCHÉE
      (`JUGER_UNE_FICHE._rendre`, « echec_du_pire »). La règle ② (achat impossible) compare encore `gain_juge_de(o) < 0`
      sans garde : un gain réel NaN y est RETIRÉ, mais il reste dans le total réel, que l'invariant refuse (NaN).
    ⑩ EFFET — Lit la table des dividendes (`dividendes_de_la_position`) ; les opérations reçues ne sont pas modifiées
      (copies).
    ⑪ TERMINAISON — Rend la main ; lève ValueError (règle non admise ; date d'entrée absente de la série ; seuil
      touché avant la séance manquante ; gain jugé au stop ou réel qui n'est pas un nombre fini, Q6-1) ou l'erreur de
      `chiffrer_la_vente`. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import bisect as _b
    import MODULE_GLISSEMENT
    if regle != "stop":
        raise ValueError("règle du pire « %s » non admise (A-1388 : « stop » seule)" % regle)
    sl = seuil_de_la_fiche_ou_aucun(fiche, "sl")
    # P-2 du relu préparatoire 4 de Cowork (11-12-2026). DÉCISION DU CHAT (règle la plus stricte, À CONFIRMER PAR
    # JEAN-LUC, BACKLOG A-1394) : une fiche « sans stop » n'échappe plus au test. La règle ② (« jour sans cours, pas
    # d'achat ») n'a pas besoin de stop : elle s'applique. La règle ① (vente au stop) n'a pas de prix : une position
    # sans stop DÉTENUE quand le cours disparaît rend le test « NON FAIT » (None, « non_fait » vrai), que
    # `test_du_pire_de_la_fiche` compte en échec → NON TRANCHÉE ; une RÉFUTÉE reste RÉFUTÉE (décision du Chat du
    # 11-12-2026 à 13h55). Avant : « NON DEFINI », échec False, et la règle ② sautée.
    sans_stop = not isinstance(sl, float)
    sans_stop_detenues = []
    tp = seuil_de_la_fiche_ou_aucun(fiche, "tp")
    h = lire_horizon_ou_aucune(fiche.get("horizon", ""))
    bareme = bareme_des_verdicts(bareme, mod_positions)
    fin_recue = max((str(s_[-1]["date"]) for s_ in cours.values() if s_), default="")
    cal = sorted(d for d in (lecture or {}).get("seances") or () if d <= fin_recue)
    dates = {v: [str(b["date"]) for b in s_] for v, s_ in cours.items()}
    presentes = {v: set(d_) for v, d_ in dates.items()}
    out, retirees, perdantes, au_stop, absorptions = [], [], [], [], []
    for o in ops:
        d_v = presentes.get(o["valeur"], set())
        k = _b.bisect_right(cal, o["date_signal"])
        if k < len(cal) and cal[k] not in d_v:
            # ② un jour sans cours, l'action ne peut pas être achetée : l'opération compte pour min(gain jugé, 0) ;
            # P5-1 du relu préparatoire 5 de Cowork (12-12-2026) : le choix se fait sur le GAIN JUGÉ (`gain_juge_de`),
            # jamais sur le `net` — net +100 et gain jugé −200 était retirée comme gagnante, et le pire AMÉLIORAIT
            if gain_juge_de(o) < 0:
                perdantes.append(o)                 # perdante : elle garde sa perte
                out.append(o)
            else:
                retirees.append(o)                  # gagnante : elle ne gagne pas
            continue
        manque = None
        for d in cal[_b.bisect_right(cal, o["date_entree"]):]:
            if d > o["date_sortie"]:
                break
            if d not in d_v:
                manque = d                          # ① la première séance manquante pendant la détention
                break
        # ① ENCORE DÉTENUE QUAND LA SÉRIE S'ARRÊTE (11-12-2026, PB-1 du relu préparatoire de Cowork) : la vente a lieu à
        # la DERNIÈRE barre de la série, sans seuil touché, et la séance suivante du calendrier n'a pas de cours ; c'est
        # `vendre` lui-même, en mode « garder » (celui du soir), qui dit si la position était encore détenue (None) ou
        # vendue à son échéance ce jour-là — jamais le motif seul : une fiche à horizon chiffré reçoit « HORIZON », pas
        # FIN_DES_DONNEES, quand la série s'arrête avant l'échéance.
        if manque is None and not str(o["motif"]).startswith(("SL", "TP")) and dates.get(o["valeur"]) \
                and o["date_sortie"] == dates[o["valeur"]][-1]:
            k = _b.bisect_right(cal, o["date_sortie"])
            if k < len(cal) and cal[k] not in d_v and _encore_detenue(o, cours[o["valeur"]], dates[o["valeur"]],
                                                                     tp, sl, h, lecture, mod_positions):
                # A-1396 (Jean-Luc, 11-12-2026 à 13h10), corrigé par A-1400 (16h30) : la série s'arrête le jour même où
                # la société quitte le CAC 40 (sa dernière barre est la DERNIÈRE séance d'un passage dans l'indice,
                # `absorption_ou_sortie_le_dernier_jour`) — sur le témoin des 20 ans, 4 ABSORPTIONS, jamais une action
                # qui resterait cotée : ce n'est pas un cours qui manque ; la position garde sa vente réelle au DERNIER
                # VRAI COURS (la clôture de la dernière barre, chiffrée par `jouer`). Tout autre cas — cause inconnue,
                # série coupée un autre jour que le dernier d'un passage — garde le pire.
                if absorptions_au_dernier_cours and absorption_ou_sortie_le_dernier_jour(
                        o["valeur"], o["date_sortie"], lecture):
                    absorptions.append(o)
                    out.append(o)
                    continue
                manque = cal[k]
        if manque is None:
            out.append(o)
            continue
        if sans_stop:                               # P-2 : détenue quand le cours disparaît, aucun stop pour la vendre
            sans_stop_detenues.append(o)
            out.append(o)
            continue
        serie, d_s = cours[o["valeur"]], dates[o["valeur"]]
        j = _b.bisect_left(d_s, o["date_entree"])
        if j >= len(d_s) or d_s[j] != o["date_entree"]:
            raise ValueError("test du pire : la date d'entrée %s de %s n'est pas une séance de sa série"
                             % (o["date_entree"], o["valeur"]))
        avant = serie[:_b.bisect_left(d_s, manque)]           # les seules barres d'avant la séance manquante
        div = mod_positions.dividendes_de_la_position(o["valeur"], o["date_entree"])
        v0 = mod_positions.vendre(avant, j, {"tp": tp, "sl": sl, "echeance": str(avant[-1]["date"])}, "vendre",
                                  dividendes=div["detachements"])
        if v0 is None or v0["motif"] != "HORIZON":
            raise ValueError("test du pire : %s acheté le %s touche un seuil (%s) avant la séance manquante du %s, "
                             "contre l'opération reçue" % (o["valeur"], o["date_entree"],
                                                           v0 and v0["motif"], manque))
        leger = avant + [{"date": manque}]                  # la séance manquante ne porte que sa date
        vente = {"pe": v0["pe"], "px": v0["stop"], "motif": "SL", "date_sortie": manque, "dividende": v0["dividende"]}
        c = chiffrer_la_vente(o["valeur"], leger, j, vente, div, mod_positions, bareme)
        # Q6-1 du relu préparatoire 6 de Cowork (12-12-2026) : un gain jugé illisible (NaN, infini) d'un côté ou de
        # l'autre rendait la comparaison qui suit FAUSSE, et l'opération réelle était gardée SANS LE DIRE ; le NaN de la
        # vente au stop n'entrait pas dans la liste finale, et l'invariant du pire ne le voyait pas. Propriété : la
        # comparaison n'a lieu qu'entre deux nombres finis ; sinon le test du pire est refusé.
        g_stop, g_reel = gain_juge_de(c), gain_juge_de(o)
        if not (math.isfinite(g_stop) and math.isfinite(g_reel)):   # Q6-1
            raise ValueError("test du pire : %s acheté le %s, gain jugé illisible (au stop %r, réel %r) : la vente au "
                             "stop ne peut pas être comparée à l'opération reçue (Q6-1)"
                             % (o["valeur"], o["date_entree"], g_stop, g_reel))
        if gain_juge_de(c) < gain_juge_de(o):       # jamais mieux que le réel (critère d'A-1388), au GAIN JUGÉ (P5-1)
            c.update(motif=MOTIF_DU_PIRE,
                     glissement_sensibilite=MODULE_GLISSEMENT.sensibilite_du_glissement(leger, j, vente))
            n = dict(o, **c)
            au_stop.append(n)
            out.append(n)
        else:
            out.append(o)
    if sans_stop_detenues:
        import CONTRATS_DES_FICHIERS as _CONTRAT   # la phrase que JOUER relit (R-741)
        return None, {"retirees": retirees, "perdantes_gardees": perdantes, "au_stop": [], "non_fait": True,
                      "absorptions_ou_sorties_le_dernier_jour": absorptions,
                      "motif": _CONTRAT.PIRE_NON_FAIT_SANS_STOP + "%d position(s) detenue(s) quand le cours disparait "
                               "(premiere : %s achetee le %s), aucun stop pour la vendre ; verdict NON TRANCHE "
                               "(A-1388 ; decision du Chat du 11-12-2026, a confirmer par Jean-Luc, A-1394)" % (
                                   len(sans_stop_detenues), sans_stop_detenues[0]["valeur"],
                                   sans_stop_detenues[0]["date_entree"])}
    # P5-1 : LE PIRE NE PEUT QUE DÉGRADER (invariant d'A-1388), gardé dans le code et non par un cas : un total du pire
    # supérieur au total réel jugé, ou un total illisible (NaN), rend le test « NON FAIT » → NON TRANCHÉE
    refus = refus_de_l_invariant_du_pire(ops, out)
    if refus:
        return None, {"retirees": retirees, "perdantes_gardees": perdantes, "au_stop": au_stop, "non_fait": True,
                      "absorptions_ou_sorties_le_dernier_jour": absorptions, "motif": refus}
    return out, {"retirees": retirees, "perdantes_gardees": perdantes, "au_stop": au_stop, "motif": "",
                 "absorptions_ou_sorties_le_dernier_jour": absorptions}


def test_du_pire_dans_main(base, fiche, ops, cours, lecture, mod_positions, en_echec):
    """Le geste de `main` pour le test du pire : lire la règle, jouer le test, compter la fiche en échec s'il n'a pas
    tourné ; rend la ligne du verdict.

    ① RÔLE — Que ni la lecture de la règle ni le test n'arrêtent `main`, et qu'un test qui n'a pas tourné fasse sortir
      le juge en code 1 (R-734).
    ② CONTEXTE D'APPEL — `main`, pour une fiche « composition du jour » qui a des opérations ; l'épreuve
      tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py (P13, sabotage X16).
    ③ ENTRÉE — `base` : la racine (la règle se lit dans son fichier des seuils) · `fiche`, `ops`, `cours`, `lecture`,
      `mod_positions` : ceux de `test_du_pire_de_la_fiche` · `en_echec` : la liste des fiches en échec de `main`.
    ④ CONDITIONS D'ENTRÉE — `fiche` porte « id ».
    ⑤ SORTIE — UNE valeur : la ligne du verdict ; `en_echec` reçoit l'identifiant de la fiche si le test n'a pas tourné.
      [rend: 1]
    ⑥ TRAITEMENT — ① `regle_du_pire(base)` DANS un try : une panne de lecture devient « règle illisible » · ②
      `test_du_pire_de_la_fiche` · ③ en échec → l'identifiant ajouté une fois à `en_echec`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 11-12-2026 sur PB-3 du relu préparatoire de Cowork : `regle_du_pire(base)` était
      appelée en argument, HORS de tout try, et une panne de lecture du fichier des seuils arrêtait encore `main`
      entier ; l'ajout à `en_echec` vivait dans `main`, qu'aucune épreuve courte ne joue. Le test du pire est celui
      d'A-1388 (Jean-Luc, 10-12-2026 à 23h26).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le fichier des seuils ; complète `en_echec`.
    ⑪ TERMINAISON — Rend la main ; aucune exception ne sort. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    try:
        regle_lue = regle_du_pire(base)
    except Exception as e:   # noqa: BLE001 — R-734 : la panne se dit, la fiche compte en échec
        regle_lue = (None, "règle du pire illisible (%s : %s)" % (type(e).__name__, e))
    ligne, echec = test_du_pire_de_la_fiche(fiche, ops, cours, lecture, mod_positions, regle_lue)
    if echec and fiche["id"] not in en_echec:   # PB-3 : un test du pire qui n'a pas tourné rend 1 (R-734)
        en_echec.append(fiche["id"])
    return ligne


def ligne_du_pire_pour_main(base, fiche, ops, cours, lecture, mod_positions, en_echec):
    """Rend ce que `main` ajoute à la ligne du signal pour le test du pire : rien, ou un saut de ligne et sa ligne.

    ① RÔLE — Toute la décision de `main` sur le test du pire (quelle fiche, quel geste), dans une fonction JOUÉE par
      l'épreuve, au lieu d'une condition que seule la lecture du code voyait.
    ② CONTEXTE D'APPEL — `main`, une fois par fiche jouée ; l'épreuve tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py
      (P22, sabotages Y7, Y9 à Y12).
    ③ ENTRÉE — `base` : la racine (la règle se lit dans son fichier des seuils) · `fiche` : la fiche jouée · `ops` :
      ses opérations · `cours`, `lecture`, `mod_positions` : ceux de `test_du_pire_de_la_fiche` · `en_echec` : la liste
      des fiches en échec de `main`.
    ④ CONDITIONS D'ENTRÉE — `fiche` porte « univers » et « id ».
    ⑤ SORTIE — UNE valeur : « » si la fiche n'est pas « composition du jour » ou n'a aucune opération ; sinon « \n »
      suivi de la ligne de `test_du_pire_dans_main` ; `en_echec` reçoit l'identifiant si le test n'a pas tourné.
      [rend: 1]
    ⑥ TRAITEMENT — ① `est_la_composition_du_jour(fiche["univers"])` et des opérations, sinon « » · ②
      `test_du_pire_dans_main`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — P5-3/T5-3 du relu préparatoire 5 de Cowork (12-12-2026) : la garde P22 lisait la FORME de `main` ;
      « … and False », « not … », le résultat jeté et `en_echec` remplacé par [] restaient verts. La condition vit
      désormais ici, jouée par l'épreuve ; `main` ne garde qu'une affectation, contrôlée par P22.
    ⑨ CE QUI CLOCHE — `main` lui-même n'est pas joué par une épreuve courte (BACKLOG A-1413).
    ⑩ EFFET — Ceux de `test_du_pire_dans_main`.
    ⑪ TERMINAISON — Rend la main ; aucune exception ne sort. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if est_la_composition_du_jour(fiche["univers"]) and ops:   # A-1388
        return "\n" + test_du_pire_dans_main(base, fiche, ops, cours, lecture, mod_positions, en_echec)
    return ""


def test_du_pire_de_la_fiche(fiche, ops, cours, lecture, mod_positions, regle_lue):
    """Joue le test « en supposant le pire » d'une fiche et rend sa ligne, et s'il n'a pas pu tourner.

    ① RÔLE — Le geste de `main` pour le test du pire, écrit une fois et éprouvable seul.
    ② CONTEXTE D'APPEL — `main`, pour une fiche « composition du jour » qui a des opérations ; l'épreuve
      tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py (P10, P11).
    ③ ENTRÉE — `fiche`, `ops`, `cours`, `lecture`, `mod_positions` : ceux de `jouer_en_supposant_le_pire` ·
      `regle_lue` : le rendu de `regle_du_pire` (la règle, ou None, et son motif).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la ligne du verdict (texte, commençant par quatre espaces) ; vrai si le test n'a pas pu
      tourner (règle non lue, exception, ou fiche « sans stop » dont une position est détenue quand le cours
      disparaît : « NON FAIT », P-2 du 11-12-2026, décision du Chat à confirmer par Jean-Luc), faux s'il a tourné.
      [rend: 2]
    ⑥ TRAITEMENT — ① règle None → « NON FAIT — <motif> », en échec · ② `jouer_en_supposant_le_pire` puis
      `ligne_du_pire` · ③ si des positions ont été gardées à leur dernier cours parce que leur série s'arrête le dernier
      jour d'un passage dans l'indice (absorption, A-1396 corrigé par A-1400), la même fonction rejouée avec
      `absorptions_au_dernier_cours=False` (l'ancienne règle, stop) et la ligne complétée : « dont N position(s)
      absorbee(s) ou sortie(s) de l'indice le jour ou la serie s'arrete, vendue(s) au dernier cours (A-1396, A-1400) ;
      avec l'ancienne regle (stop) : total <total ancienne règle> EUR au lieu de <total règle en vigueur> EUR, verdict
      inchange|CHANGE (verdict = signe du total : gagnante si > 0, perdante sinon, A-1388) » — les éléments pour
      détricoter demandés par Jean-Luc · ④ toute exception de ② ou ③ → « EN ÉCHEC — <type> : <message> », en échec,
      sans arrêter les autres fiches.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — PB-3 du relu préparatoire de Cowork (11-12-2026) : quand la règle du pire ne se lisait pas dans
      SEUILS, le juge écrivait « NON FAIT » mais sortait en code 0, contre R-734 (un contrôle qui n'a pas pu tourner
      rend un code non nul) ; et `jouer_en_supposant_le_pire`, appelée hors du `try` de la fiche, arrêtait `main`
      entier par une trace sur la première exception (« touche un seuil avant la séance manquante », « date d'entrée
      absente »), si bien que toutes les fiches du lancement tombaient. Le test du pire est celui d'A-1388 (Jean-Luc,
      10-12-2026 à 23h26) : une position détenue quand le cours disparaît est vendue au stop, un achat un jour sans
      cours est impossible.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux de `jouer_en_supposant_le_pire` (lecture de la table des dividendes).
    ⑪ TERMINAISON — Rend la main ; aucune exception ne sort. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    regle, motif = regle_lue
    if regle is None:
        return "    TEST EN SUPPOSANT LE PIRE (A-1388) : NON FAIT — " + motif, True
    try:
        ops_p, det_p = jouer_en_supposant_le_pire(fiche, ops, cours, lecture, mod_positions, regle)
        ligne = ligne_du_pire(ops, ops_p, det_p)
        if ops_p is None and det_p.get("non_fait"):
            return ligne, True                     # P-2 : sans stop, position détenue quand le cours disparaît
        # A-1396 et A-1400, ÉLÉMENTS POUR DÉTRICOTER (demande explicite de Jean-Luc) : la même fonction, les
        # absorptions (séries coupées le dernier jour d'un passage dans l'indice) remises au stop (la règle d'avant),
        # et les deux totaux côte à côte ; « verdict » y veut dire le SIGNE du total (convention d'A-1388)
        if ops_p is not None and det_p.get("absorptions_ou_sorties_le_dernier_jour"):
            ops_s, _det_s = jouer_en_supposant_le_pire(fiche, ops, cours, lecture, mod_positions, regle,
                                                       absorptions_au_dernier_cours=False)
            a, b = total_du_gain_juge(ops_p), total_du_gain_juge(ops_s)   # le gain jugé (P-1, R-708)
            ligne += (" . dont %d position(s) absorbee(s) ou sortie(s) de l'indice le jour ou la serie s'arrete, "
                      "vendue(s) au dernier cours (A-1396, A-1400) ; avec l'ancienne regle (stop) : total {:+,.2f} EUR "
                      "au lieu de {:+,.2f} EUR, verdict %s (verdict = signe du total : gagnante si > 0, perdante "
                      "sinon, A-1388)").format(b, a) % (
                          len(det_p["absorptions_ou_sorties_le_dernier_jour"]),
                          "inchange" if (a > 0) == (b > 0) else "CHANGE")
        return ligne, False
    except Exception as e:   # noqa: BLE001 — R-734 : dit, compté en échec, les autres fiches continuent
        return "    TEST EN SUPPOSANT LE PIRE (A-1388) : EN ÉCHEC — %s : %s" % (type(e).__name__, e), True


def ligne_du_pire(ops, ops_pire, detail):
    """Écrit la ligne du verdict qui dit le test « en supposant le pire », et si le verdict change.

    ① RÔLE — SIGNALER dans le verdict ce que le pire change (A-1388).
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `ops` : les opérations jouées · `ops_pire`, `detail` : le rendu de `jouer_en_supposant_le_pire`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la ligne (texte). Exemple : « TEST EN SUPPOSANT LE PIRE (A-1388) : 62 operations →
      61 (achat impossible un jour sans cours : 1 gagnante(s) retiree(s), 0 perdante(s) gardee(s) avec leur perte ;
      1 ramenee(s) au stop) . +120 046.63 EUR → +118 200.00 EUR . VERDICT INCHANGE (gagnante) » (exemple de forme,
      chiffres non mesurés).
      [rend: 1]
    ⑥ TRAITEMENT — `resumer` (le résumé du juge, R-708) sur les deux listes pour les comptes ; le verdict comparé est
      le SIGNE du total du GAIN JUGÉ (`total_du_gain_juge`, clé MODULE_JUGEMENT.CLE_DU_GAIN_JUGE, P-1 du 11-12-2026 ;
      gagnante si > 0, perdante sinon), et ce sont ces deux totaux qui s'affichent.
    ⑦ UNITÉ — Euros ; opérations.
    ⑧ POURQUOI — A-1388 : « le juge rejoue la stratégie sous cette hypothèse et SIGNALE dans le verdict si celui-ci
      change ».
    ⑨ CE QUI CLOCHE — Le verdict comparé est le signe du gain net, pas l'ensemble des contrôles de `juger` (hasard,
      70/30, époques) : rejouer tout le jugement sur la liste du pire n'est pas fait (BACKLOG).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if ops_pire is None:
        return "    TEST EN SUPPOSANT LE PIRE (A-1388) : %s" % detail["motif"]
    a, b = resumer(ops), resumer(ops_pire)
    # P-1 du relu préparatoire 4 de Cowork (11-12-2026) : le verdict comparé et les deux totaux affichés sont ceux du
    # GAIN JUGÉ par la porte (MODULE_JUGEMENT.CLE_DU_GAIN_JUGE, le gain glissement payé), lus par `total_du_gain_juge`,
    # jamais le `net` sans glissement : avant, net = +100 et gain jugé = −200 donnaient « VERDICT INCHANGE (gagnante) ».
    ga, gb = total_du_gain_juge(ops), total_du_gain_juge(ops_pire)
    va, vb = ("gagnante" if ga > 0 else "perdante"), ("gagnante" if gb > 0 else "perdante")
    return ("    TEST EN SUPPOSANT LE PIRE (A-1388) : %d operations → %d (achat impossible un jour sans cours : %d "
            "gagnante(s) retiree(s), %d perdante(s) gardee(s) avec leur perte ; %d ramenee(s) au stop) . "
            "{:+,.2f} EUR → {:+,.2f} EUR (gain juge, glissement paye) . %s" % (
                a["n"], b["n"], len(detail["retirees"]), len(detail.get("perdantes_gardees", ())),
                len(detail["au_stop"]),
                "VERDICT INCHANGE (%s)" % va if va == vb else "LE VERDICT CHANGE : %s → %s" % (va, vb))
            ).format(ga, gb)


def total_du_gain_juge(ops):
    """Rend le total du gain que la porte juge, sur une liste d'opérations.

    ① RÔLE — La seule lecture, pour le test du pire, du gain sur lequel la porte juge (R-708).
    ② CONTEXTE D'APPEL — `ligne_du_pire` ; `test_du_pire_de_la_fiche` (la ligne des absorptions).
    ③ ENTRÉE — `ops` : une liste d'opérations (dictionnaires du juge).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la somme (float ; 0.0 pour une liste vide ; NaN si un gain est illisible, `gain_juge_de`).
      [rend: 1]
    ⑥ TRAITEMENT — sommer `gain_juge_de` de chaque opération (P5-4 : la lecture passe par la porte).
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — P-1 du relu préparatoire 4 de Cowork (11-12-2026) : le test du pire jugeait sur le signe du `net`
      (frais et taxe payés, SANS glissement) quand la porte juge sur `net_glissement_paye` ; deux lectures d'un même
      gain divergent toujours (R-708). La clé est LUE au module de la porte, jamais recopiée.
    ⑨ CE QUI CLOCHE — Le test ne rejoue pas la grille (BACKLOG A-1394). (Le remplacement au stop compare le gain jugé
      depuis P5-1, 12-12-2026.)
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    return float(sum(gain_juge_de(o) for o in ops))


def gain_juge_de(o):
    """Rend le gain jugé d'UNE opération, lu par la seule définition de la porte ; NaN s'il est illisible.

    ① RÔLE — La seule lecture du gain jugé dans le test du pire (P5-4 du relu préparatoire 5 de Cowork, 12-12-2026).
    ② CONTEXTE D'APPEL — `total_du_gain_juge` ; `jouer_en_supposant_le_pire` (règle ② et remplacement au stop).
    ③ ENTRÉE — `o` : une opération du juge (dictionnaire), brute ou déjà au gain jugé.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le gain jugé (float) ; NaN si la case MODULE_JUGEMENT.CLE_DU_GAIN_JUGE manque, n'est pas un
      nombre fini, est un booléen, ou si `o` n'est pas un dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — `MODULE_JUGEMENT.operation_au_gain_juge(o, exiger=True)` (refuse case absente, NaN, infini,
      booléen : ValueError → NaN), puis son `net` contrôlé encore (une opération déjà convertie est recopiée sans
      contrôle par la porte).
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — P5-4 : `total_du_gain_juge` relisait la clé lui-même ; une valeur NaN donnait « +nan EUR → +nan EUR
      … VERDICT INCHANGE », test compté comme fait, et True se lisait +1 €. Deux lectures d'un même gain divergent
      toujours (R-708) : la lecture passe par la fonction de la porte. Le NaN rendu ici n'est jamais jugé :
      `refus_de_l_invariant_du_pire` le voit dans le total et rend le test « NON FAIT » → NON TRANCHÉE.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import math
    import MODULE_JUGEMENT as _MJ
    if not isinstance(o, dict):
        return float("nan")
    try:
        g = _MJ.operation_au_gain_juge(o, exiger=True)["net"]
    except ValueError:
        return float("nan")
    if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
        return float("nan")
    return float(g)


def refus_de_l_invariant_du_pire(ops, ops_pire):
    """Dit si la liste du pire viole l'invariant d'A-1388 (« le pire ne peut que dégrader »), avec les deux totaux.

    ① RÔLE — Garder dans le code la propriété du test du pire, pour toute la famille de P5-1, y compris les cas pas
      encore trouvés.
    ② CONTEXTE D'APPEL — `jouer_en_supposant_le_pire`, après le calcul du pire ; l'épreuve du pire (P23, P25).
    ③ ENTRÉE — `ops` : les opérations réelles · `ops_pire` : la liste du pire.
    ④ CONDITIONS D'ENTRÉE — deux listes d'opérations.
    ⑤ SORTIE — UNE valeur : « » si l'invariant tient ; sinon le motif « NON FAIT — … » qui donne les deux totaux.
      [rend: 1]
    ⑥ TRAITEMENT — totaux par `total_du_gain_juge` ; NaN (ou infini) d'un côté → refus ; total du pire > total réel
      (+ 1e-6 € d'arrondi) → refus.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — P5-1 du relu préparatoire 5 de Cowork (12-12-2026) : sur de vraies barres d'ALO, « -50.00 EUR →
      +150.00 EUR … LE VERDICT CHANGE : perdante → gagnante » ; consigne du coordinateur du 12-12-2026 vers 00h10 :
      réparer par une propriété dans le code. Un refus rend le test NON FAIT, compté en échec → NON TRANCHÉE.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import math
    ta, tb = total_du_gain_juge(ops), total_du_gain_juge(ops_pire)
    if not (math.isfinite(ta) and math.isfinite(tb)):
        return ("NON FAIT — gain juge illisible (NaN) : total reel %s EUR, total du pire %s EUR ; verdict NON TRANCHE "
                "(A-1388, P5-4)" % (ta, tb))
    if tb > ta + 1e-6:
        return ("NON FAIT — le pire AMELIORE le resultat : total reel {:+,.2f} EUR, total du pire {:+,.2f} EUR ; le "
                "pire ne peut que degrader (invariant d'A-1388, P5-1) ; verdict NON TRANCHE").format(ta, tb)
    return ""


def achat_admis(v, serie, j, lecture):
    """Dit si la séance `j` de la série d'une valeur peut être une séance d'achat.

    ① RÔLE — La seule règle qui dit si un achat est permis ce jour-là : la valeur doit être dans le CAC 40 le
      jour de l'ACHAT, quand la lecture le demande.
    ② CONTEXTE D'APPEL — `jouer_une_entree`, à chaque entrée ; l'étalon de hasard (`MODULE_JUGEMENT.etalon_hasard`),
      par la fonction que `juger` lui passe, pour ne tirer que parmi les achats permis.
    ③ ENTRÉE — `v` : la valeur · `serie` : sa série entière de séances · `j` : le rang de la séance d'achat dans
      `serie` · `lecture` : le second rendu de `lire_par_le_lecteur`, ou None.
    ④ CONDITIONS D'ENTRÉE — `0 <= j < len(serie)`.
    ⑤ SORTIE — UNE valeur : vrai si l'achat est permis. [rend: 1]
      [rend: 1]
    ⑥ TRAITEMENT — sans lecture, ou si la lecture ne demande pas la composition : vrai ; sinon, le jour de l'achat
      doit tomber dans un passage de la valeur (`dans_l_indice`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le 27-10-2026, le juge a appris à n'acheter que dans l'indice ; l'étalon de hasard tirait encore
      hors de l'indice : sur C5E10-QA-V1, 306 achats possibles, dont 42 hors de l'indice (relecteur du 27-10-2026,
      point 2). Une seule écriture de la règle, pour les deux (R-708). Décision de Jean-Luc du 28-10-2026 à 23h03 :
      réparer tout de suite.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if lecture is None or not lecture.get("composition"):
        return True
    return dans_l_indice(lecture["passages"].get(v, []), serie[j]["date"])


def calendrier_pour_la_vente(cours, lecture, mod_positions):
    """Rend le calendrier des séances sur lequel `vendre` compte l'horizon, ou None si le module ne le donne pas.

    ① RÔLE — Donner à `jouer` et à l'étalon de hasard de `juger` le MÊME calendrier pour l'échéance (R-112).
    ② CONTEXTE D'APPEL — `jouer`, une fois par fiche ; `juger`, une fois, avant l'étalon de hasard.
    ③ ENTRÉE — `cours` : valeur → séances · `lecture` : le second rendu de `lire_par_le_lecteur`, ou None ·
      `mod_positions` : le module des positions.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste triée des séances (AAAA-MM-JJ), ou None quand le module des positions n'expose
      pas `calendrier_des_seances` (un module factice d'épreuve) — `vendre` compte alors en lignes.
      [rend: 1]
    ⑥ TRAITEMENT — appeler `mod_positions.calendrier_des_seances` avec la lecture si elle porte « seances », sans
      elle sinon (réunion des dates des cours).
    ⑦ UNITÉ — Des jours de bourse.
    ⑧ POURQUOI — Défaut A-950 (lot L2, 27-11-2026) : l'échéance se comptait en lignes de la valeur ; le calendrier
      vit dans le module des positions, une seule définition (R-708).
    ⑨ CE QUI CLOCHE — Une lecture fabriquée sans « seances » (épreuves) retombe sur la réunion des dates des cours.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; aucun de ses appels ne peut ne pas revenir.
      [sort: non]
    """
    _cds = getattr(mod_positions, "calendrier_des_seances", None)
    if not callable(_cds):
        return None
    return _cds(cours, lecture if (lecture or {}).get("seances") is not None else None)


def chiffrer_la_vente(v, serie, j, _vente, _div, mod_positions, bareme):
    """Chiffre une opération dont la vente est décidée : quantité, frais des deux ordres, dividende, glissement, gain.

    ① RÔLE — LE chiffrage d'une opération du juge, à UN SEUL endroit : `jouer_une_entree` (le juge, la moulinette,
      l'étalon de hasard) et `jouer_en_supposant_le_pire` (la vente au stop d'une position dont le cours disparaît)
      l'appellent.
    ② CONTEXTE D'APPEL — `jouer_une_entree`, après `MODULE_POSITIONS.vendre` ; `jouer_en_supposant_le_pire`.
    ③ ENTRÉE — `v` : la valeur · `serie` : sa série (au moins jusqu'à la séance de vente, que `cout_du_glissement`
      cherche par sa date) · `j` : le rang de la séance d'achat · `_vente` : le rendu de `vendre` (`pe`, `px`, `motif`,
      `date_sortie`, `dividende` en euros PAR TITRE) · `_div` : le rendu de `MODULE_POSITIONS.dividendes_de_la_position`
      · `mod_positions` : le module des positions · `bareme` : le barème déjà choisi (`bareme_des_verdicts`).
    ④ CONDITIONS D'ENTRÉE — `serie` porte une séance datée `_vente["date_sortie"]` après `j` ; `mod_positions` expose
      `frais_aller_retour`.
    ⑤ SORTIE — UNE valeur : le dictionnaire de l'opération (pe, px, motif, net, date_sortie, frais, date_entree,
      glissement, net_glissement_paye, glissement_estime, dividende, dividendes_inconnus, dividendes_couverts).
      [rend: 1]
    ⑥ TRAITEMENT — Le bloc qui vivait à la fin de `jouer_une_entree`, déplacé sans changement le 11-12-2026.
    ⑦ UNITÉ — Euros (100 000 € par opération) ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — Deux implémentations d'une même chose divergent toujours (R-708) : le test du pire recalculait la
      quantité, le prix et les frais à sa façon, et laissait faux le glissement et le dividende de l'opération
      (superviseur R-759 du 11-12-2026). Une seule écriture du chiffrage pour les deux.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit la table du glissement de `MODULE_GLISSEMENT` (calcul seul) ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève RuntimeError (module sans `frais_aller_retour`) ou ValueError (date de vente
      absente de `serie`, `cout_du_glissement`). Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    pe, px, motif, d_sortie = _vente["pe"], _vente["px"], _vente["motif"], _vente["date_sortie"]
    q = 100000.0 / pe
    # le dividende en EUROS pour la position : quantité × somme des montants par titre détachés pendant la position
    _dividende = q * _vente["dividende"]
    _far = getattr(mod_positions, "frais_aller_retour", None)
    if callable(_far):
        # les DEUX ordres, chacun au jour où il est passé (A-550) : la taxe ne frappe que l'achat,
        # et pas un achat revendu le jour même (BOFiP, BOI-TCA-FIN-10-10, § 60)
        f_tot = _far(q, pe, px, v, serie[j]["date"], d_sortie, bareme)["total"]
    else:
        raise RuntimeError("MODULE_POSITIONS n'expose pas frais_aller_retour : "
                           "le juge des stratégies ne recopie pas un taux de frais")
    # LE GLISSEMENT MESURÉ (A-1068, décision de Jean-Luc du 27-11-2026 à 13h33 ; lots W2e et W2e-FIX) : la
    # demi-fourchette estimée avec les seules séances d'AVANT chaque ordre, calculée à UN SEUL endroit
    # (MODULE_GLISSEMENT, R-708) : estimateur principal EDGE (Ardia, Guidotti et Kroencke, 2024), l'achat à l'enchère
    # d'ouverture ne paie rien (R-601), seules les ventes en séance paient ; la sensibilité (Corwin-Schultz, « les deux
    # ordres paient ») est calculée par `jouer` pour les seules opérations jouées. `net` reste le gain frais et taxe payés, INCHANGÉ (les chiffres de référence
    # figés ne bougent pas) ; `net_glissement_paye` est le gain frais, taxe ET glissement payés, en euros.
    import MODULE_GLISSEMENT
    _g = MODULE_GLISSEMENT.cout_du_glissement(serie, j, _vente)
    net = q * (px - pe) + _dividende - f_tot
    import bisect as _ft_bisect
    return {"pe": pe, "px": px, "motif": motif, "net": net, "date_sortie": d_sortie,
            "frais": f_tot, "date_entree": serie[j]["date"],
            "glissement": _g["glissement_eur"], "net_glissement_paye": net - _g["glissement_eur"],
            "glissement_estime": _g["estime"],
            # R-113, lot D : ce qui est crédité, ce qui ne l'est pas, et si la table couvrait la position (fragment DIV :
            # au-delà de la couverture, l'absence de ligne veut dire « on ne sait pas »)
            "dividende": _dividende,
            # sans boucle dans cette fonction (épreuve de la sortie réglable, E8 : la vente vit dans `vendre`) :
            # les dates inconnues sont triées, on compte celles d'avant la sortie comprise
            "dividendes_inconnus": _ft_bisect.bisect_right(_div["inconnus"], d_sortie),
            "dividendes_couverts": bool(_div["couverte_jusqu_au"]) and d_sortie <= _div["couverte_jusqu_au"]}


def jouer_une_entree(v, serie, j, tp, sl, h, mod_positions, lecture=None, bareme=None, recu=None, seances=None, achat=None):
    """Joue UNE entrée : achat à l'ouverture de la séance `j`, puis sortie ; la seule mécanique d'achat-sortie.

    ① RÔLE — Rendre l'opération qu'aurait faite un achat à l'ouverture de la séance `j` de la série d'une valeur :
      seuils testés dès la séance d'achat, échéance à la h-ième séance après l'achat, frais des deux ordres.
    ② CONTEXTE D'APPEL — `jouer`, à chaque signal retenu ; l'étalon de hasard (`MODULE_JUGEMENT.etalon_hasard`),
      par la fonction que `juger` lui passe, à chaque achat tiré au sort.
    ③ ENTRÉE — `v` : la valeur · `serie` : sa série entière · `j` : le rang de la séance d'achat · `tp`, `sl` : les
      seuils en FRACTIONS (`tp` peut être une vente sur signal, `COMMUN.VenteSurSignal`, A-645, ou `COMMUN.OBJECTIF_AUCUN`, A-1666) · `h` : l'horizon en séances, ou `COMMUN.HORIZON_AUCUNE` (aucune durée maximale, depuis le
      11-11-2026, plan V7 bloc 4 : `vendre` ne vend alors que sur l'objectif, le stop ou la fin des données) ·
      `mod_positions` : le module des positions (`vendre`,
      `frais_aller_retour`) · `recu` : (racine, nom) d'un préenregistrement poussé, EXIGÉ si l'entrée touche la fenêtre
      du regard unique (relecteur REGARD, R-D4), ou None · `lecture` : le second rendu de `lire_par_le_lecteur`, ou None ·
      `seances` : le calendrier des séances sur lequel l'échéance se compte (R-112 ; `calendrier_pour_la_vente`,
      depuis le 27-11-2026, lot L2), ou None : celui de la lecture s'il y en a une, sinon les lignes de la série · `bareme` : le nom d'un barème
      de `donnees/BAREME_FRAIS.csv`, None pour le barème des trades vécus (« REEL ») ; un autre nom rejoue un chiffre
      ancien sous le régime qui l'a produit (A-550) · `achat` : None, l'achat à l'ouverture ; ou un `COMMUN.AchatAPrixFixe`
      (A-1666, 27-12-2026), dont le prix se compte sous la clôture de `serie[j - 1]`, la séance du signal.
    ④ CONDITIONS D'ENTRÉE — `0 <= j < len(serie)` ; le module des positions expose `vendre` et `frais_aller_retour` ;
      chaque séance porte sa `date` ; sous le barème réel, la valeur et l'année de l'achat figurent dans
      `donnees/VALEURS_TTF.csv`.
    ⑤ SORTIE — UNE valeur : None si l'achat n'est pas permis (`achat_admis`), si un ordre à prix fixé ne s'exécute pas, ou s'il tombe sur la DERNIÈRE séance
      sans qu'un seuil y soit touché (aucune séance après lui pour l'échéance) ; un achat suivi de moins de h séances
      est vendu à la dernière clôture, motif HORIZON ; sinon un dictionnaire de dix cases : `pe`, `px`, `motif`, `net`
      (euros, frais payés), `date_sortie`, `frais` (euros, les deux ordres), `date_entree` (le jour de l'achat, celui
      où la taxe frappe), et depuis le 27-11-2026 (lot W2e, A-1068) `glissement` (euros, la demi-fourchette des ordres,
      `MODULE_GLISSEMENT.cout_du_glissement`), `net_glissement_paye` (euros, `net` moins `glissement`) et
      `glissement_estime` (vrai si les demi-fourchettes payées ont pu être estimées) ; depuis le 03-12-2026 (lot D,
      R-113) `dividende` (euros, brut, déjà compris dans `net`), `dividendes_inconnus` (nombre de détachements au
      montant inconnu pendant la position, non crédités) et `dividendes_couverts` (faux si la position finit après le
      dernier jour que la table des dividendes couvre pour la valeur, ou si la table n'a aucune ligne pour elle).
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser un achat non permis ; à prix fixé, demander le prix à `MODULE_POSITIONS.prix_d_achat_fixe` · ①bis lire les détachements après la séance d'achat
      (`MODULE_POSITIONS.dividendes_de_la_position`, R-113) · ② demander la vente à `MODULE_POSITIONS.vendre` (fin des
      données : `"vendre"`), qui entre à l'ouverture de `serie[j]`, teste les séances jusqu'à l'échéance, séance
      d'achat comprise (R-608), sort à la première qui touche un seuil, sinon à la clôture de la h-ième séance DU
      CALENDRIER après l'achat (R-112, lot L2 du 27-11-2026 ; à l'ouverture de la séance cotée suivante si l'échéance
      n'a pas de cours), objectif et stop baissés du montant de chaque détachement (R-113) · ③ ajouter le dividende
      brut, retrancher les frais des deux ordres.
    ⑦ UNITÉ — Seuils en FRACTIONS du prix d'entrée ; horizon en SÉANCES ; prix et gains en EUROS, pour 100 000 €
      engagés.
    ⑧ POURQUOI — Ce corps vivait dans `jouer`, et l'étalon de hasard en avait sa copie ; le superviseur R-759 du
      28-10-2026 a jugé « rustine » de seulement partager le test de l'indice : les deux copies avaient déjà divergé
      deux fois le 28-09-2026 (A-435 ④ sur les frais, R-608 sur la séance d'achat). Le code est celui de `jouer`,
      déplacé sans changement : les opérations du juge restent identiques à l'octet (empreinte avant et après).
      Le 07-11-2026 (lot ①a de J1, superviseur R-759 du même jour), la boucle de vente est partie, à son tour sans
      changement, dans `MODULE_POSITIONS.vendre`, pour que la décision « quand vendre » vive à un seul endroit
      (R-708) : les 100 opérations de l'étalon gardent leur empreinte complète, `788dc3a04cddc988` sous le barème réel.
      LES FRAIS NE S'ÉCRIVENT PAS EN DUR : leur propriétaire est MODULE_POSITIONS, qui les lit dans le barème daté —
      courtage de 0,15 % de la valeur échangée à l'entrée ET à la sortie, et, depuis le 29-10-2026 (A-550), la taxe
      sur les transactions financières à l'achat d'une valeur taxée, au taux de la date (0,3 % puis 0,4 % depuis le
      01-04-2025). Exemple : achat de 100 000 € de Bouygues le 30-04-2026, 150 € de courtage et 400 € de taxe.
    ⑨ CE QUI CLOCHE — Le capital de 100 000 € est écrit ici, comme il l'était dans `jouer` : MODULE_POSITIONS porte le
      sien. Ne pas le changer garde les opérations identiques ; consigné au BACKLOG. · (lot D) Une position qui dépasse
      la couverture de la table des dividendes n'est pas refusée : elle est DITE (`dividendes_couverts` faux) et
      `resumer` ne la compte pas encore — refuser ou signaler n'est pas tranché (question du lot D). Le soir n'applique
      pas R-113 (A-555) : le juge et le soir peuvent diverger le jour d'un détachement (A-644).
    ⑩ EFFET — Appelle le module des positions.
    ⑪ TERMINAISON — Rend la main ; lève RegardNonInscrit (garde du regard unique, avant tout calcul), RuntimeError si le module des positions n'expose pas `vendre` ou
      `frais_aller_retour`, ce que lève `vendre` (une séance sans l'une de ses clés de prix), et ce que lève `frais_aller_retour` (une date absente du calendrier, une valeur ou une année absente de la liste des valeurs taxées : un juge qui rejoue
      2000-2023 sous le barème réel s'arrête là, faute des listes de ces années — voulu, pas de taxe supposée).
      [sort: non]
    """
    # LA GARDE DU REGARD UNIQUE, ici aussi : l'étalon de hasard appelle cette fonction directement (relecteur REGARD,
    # R-D4). Hors fenêtre, deux comparaisons de dates, rien d'autre.
    _garde_du_regard_unique(None, str(serie[j]["date"]), str(serie[-1]["date"]),
                            (str(serie[j]["date"]), str(serie[j]["date"])), recu)
    bareme = bareme_des_verdicts(bareme, mod_positions)   # le barème des verdicts, sauf barème donné (D2)
    if not achat_admis(v, serie, j, lecture):
        return None
    # LA VENTE SE DÉCIDE DANS `MODULE_POSITIONS.vendre`, ET NULLE PART AILLEURS (R-708 ; lot ①a de J1, superviseur
    # R-759 du 07-11-2026) : la boucle qui vivait ici y est déplacée sans changement. Pas de copie de repli : un module
    # des positions sans `vendre` arrête le juge, comme un module sans `frais_aller_retour`.
    _vendre = getattr(mod_positions, "vendre", None)
    if not callable(_vendre):
        raise RuntimeError("MODULE_POSITIONS n'expose pas vendre : "
                           "le juge des stratégies ne recopie pas la décision de vente")
    # L'HORIZON EN SÉANCES DU CALENDRIER (R-112, A-950, lot L2) : le calendrier reçu, sinon celui de la lecture, lié à
    # la vente ; aucun : `vendre` compte encore en lignes (un appelant sans calendrier, son ⑨).
    _cal = seances if seances is not None else (lecture or {}).get("seances")
    # L'ACHAT À PRIX FIXÉ (A-1666) : le prix, ou aucun achat, se décide dans le module des positions, comme la vente.
    _prix = None if achat is None else mod_positions.prix_d_achat_fixe(serie, j, achat, _cal)
    if achat is not None and _prix is None:
        return None
    if _cal is not None:
        import functools
        _vendre = functools.partial(_vendre, seances=_cal)
    # LE DIVIDENDE PENDANT LA POSITION (R-113 ; lot D du 03-12-2026, décision A-656 de Jean-Luc du 31-10-2026 à 18h49,
    # « 1 ») : les détachements après la séance d'achat, lus à UN SEUL endroit (`MODULE_POSITIONS.dividendes_de_la_position`),
    # baissent l'objectif et le stop dans `vendre`, et le dividende s'ajoute BRUT au gain. Pas de repli : un module des
    # positions sans cette lecture arrête le juge, comme un module sans `vendre` (un juge sans R-113 rendrait des chiffres
    # que la loi dit faux, R-505 v2 étape 3, n°46).
    _div_de = getattr(mod_positions, "dividendes_de_la_position", None)
    if not callable(_div_de):
        raise RuntimeError("MODULE_POSITIONS n'expose pas dividendes_de_la_position : "
                           "le juge des stratégies ne joue pas sans R-113")
    _div = _div_de(v, serie[j]["date"])
    import functools as _ft
    _vendre = _ft.partial(_vendre, dividendes=_div["detachements"])
    # DURÉE 0 (lot V, A-1081 ③) : la revente au hasard rejoue une vente du jour même ; elle passe par l'échéance
    # DATÉE du jour d'achat, la seule forme que `vendre` admet pour cela (l'horizon 0 y reste refusé). `juger` refuse
    # toujours une fiche d'horizon 0 (épreuve V14 de la vente unique).
    _duree = {"echeance": serie[j]["date"]} if (type(h) is int and h == 0) else {"horizon": h}
    if achat is not None:
        _duree["prix_d_achat"] = _prix
    _vente = _vendre(serie, j, dict({"tp": tp, "sl": sl}, **_duree), "vendre")
    if _vente is None:
        return None
    # LE CHIFFRAGE (quantité, frais, dividende, glissement, gain) VIT DANS `chiffrer_la_vente`, mot pour mot, pour que
    # le test « en supposant le pire » chiffre sa vente au stop par la même écriture (R-708, superviseur R-759 du
    # 11-12-2026).
    return chiffrer_la_vente(v, serie, j, _vente, _div, mod_positions, bareme)


# LE REFUS NOMMÉ D'UNE FICHE « AUCUNE » PAR `juger` (11-11-2026) EST RETIRÉ LE 02-12-2026 (lot A645, décision de
# Jean-Luc du 02-12-2026 à 13h20 : « sans stop » et « horizon aucune » sont des réglages VOULUS, le circuit les TRAITE) :
# l'embargo était tranché depuis le 27-11-2026 (A-1106, la purge, déjà codée dans `MODULE_JUGEMENT.coupure_70_30`).

# LE MOTIF « SANS STOP » N'EST PLUS LEVÉ PAR `juger` DEPUIS LE 02-12-2026 (lot A645) : `juger` dit « point mort non
# défini » et rend ses autres mesures (A-541 ④, 19-10-2026 : « le juge doit le dire pour ces versions, ne pas appeler
# ce calcul […] et ne pas rendre de verdict des fenêtres glissantes, plutôt qu'un chiffre faux »). Le texte reste :
# le juge à 8 critères (`JUGER_SUR_8_CRITERES.py`) le lève encore.
MOTIF_SANS_STOP_NON_JUGEABLE = (
    "NON JUGEABLE — stop « sans stop » : le point mort suppose qu'une perte s'arrête au stop, il n'est pas défini "
    "(A-541 ④) ; la fiche se JOUE (`jouer`, la moulinette), elle ne se JUGE pas")


# CE QUE `juger` AFFICHE À LA PLACE DU POINT MORT D'UNE VERSION SANS STOP (lot A645, 02-12-2026 ; A-541 ④).
TEXTE_POINT_MORT_SANS_STOP = ("NON DEFINI — stop « sans stop » : le point mort suppose qu'une perte s'arrete au stop "
                              "(A-541 ④) ; aucun verdict face au point mort n'est rendu")


TEXTE_POINT_MORT_VENTE_SUR_SIGNAL = ("NON DEFINI — vente sur signal : le point mort suppose un gain fixe a l'objectif, il "
                                     "n'y en a pas (A-645) ; aucun verdict face au point mort n'est rendu")


MOTIF_PRIX_FIXE_NON_JUGEABLE_ICI = ("NON JUGEABLE par les 8 criteres — achat a prix fixe : il n'a ni objectif ni stop, donc pas "
                                    "de point mort, et son jour au hasard n'est pas decide (A-1666)")
TEXTE_POINT_MORT_SANS_OBJECTIF = ("NON DEFINI — « sans objectif » : le point mort suppose un gain fixe a l'objectif, il n'y en a "
                                  "pas (A-1666) ; aucun verdict face au point mort n'est rendu")


def texte_point_mort_absent(tp, sl):
    """Rend la phrase qui dit pourquoi une fiche n'a pas de point mort, ou "" si elle en a un.

    ① RÔLE — Dire à un seul endroit quelles sorties n'ont pas de point mort, et pourquoi.
    ② CONTEXTE D'APPEL — `juger` ; `JUGER_UNE_FICHE` (la raison du contrôle face au point mort).
    ③ ENTRÉE — `tp`, `sl` : lus par `seuil_de_la_fiche_ou_aucun`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte.
      [rend: 1]
    ⑥ TRAITEMENT — « sans stop » d'abord, puis « sans objectif », puis vente sur signal.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le point mort suppose un gain fixe ET une perte fixe : sans l'un des deux, il n'est pas défini.
    ⑨ CE QUI CLOCHE — Avec les deux à la fois, seul « sans stop » est nommé.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if sl is STOP_AUCUN:
        return TEXTE_POINT_MORT_SANS_STOP
    if tp is OBJECTIF_AUCUN:
        return TEXTE_POINT_MORT_SANS_OBJECTIF
    return TEXTE_POINT_MORT_VENTE_SUR_SIGNAL if isinstance(tp, VenteSurSignal) else ""


def duree_d_embargo_sans_horizon(ops, seances, frontiere):
    """Rend la plus longue détention, en séances, des opérations d'APPRENTISSAGE d'une stratégie sans durée maximale.

    ① RÔLE — Donner un nombre de séances à l'embargo de la coupure 70/30 quand la fiche n'a AUCUNE durée maximale.
      PROPOSITION de l'agent A, non tranchée ; `juger` ne l'emploie pas tant que Jean-Luc n'a pas décidé.
    ② CONTEXTE D'APPEL — L'épreuve de la vente unique (V12) ; aucun programme du circuit au 11-11-2026.
    ③ ENTRÉE — `ops` : les opérations jouées (`date_signal`, `date_entree`, `date_sortie`, `motif`) · `seances` : les
      séances de bourse, dates AAAA-MM-JJ · `frontiere` : la date de la frontière 70/30, celle que rend
      `MODULE_JUGEMENT.coupure_70_30` (qui la calcule sans dépendre de l'embargo).
    ④ CONDITIONS D'ENTRÉE — Les opérations d'une fiche « aucune » : chez elles, la FIN DES DONNÉES porte le motif
      `FIN_DES_DONNEES` depuis le 13-11-2026 (`vendre`, décision de Jean-Luc du 12-11-2026 à 09h18), `HORIZON` avant ;
      les deux sont écartés.
    ⑤ SORTIE — UNE valeur : un entier >= 1, le plus grand nombre de séances entre l'achat (exclu) et la vente (incluse)
      parmi les opérations signalées au plus tard à la frontière et vendues sur un seuil ; 1 s'il n'y en a aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① écarter les opérations signalées après la frontière (les 30 % jamais vus) · ② écarter les ventes
      `FIN_DES_DONNEES` ou `HORIZON` (fin des données) · ③ compter les séances de chacune, garder le maximum, au moins 1.
    ⑦ UNITÉ — Des SÉANCES de bourse.
    ⑧ POURQUOI — Mesurer l'embargo sur les opérations des 30 % ferait dépendre la coupure des données de test (une
      fuite) ; une vente forcée par la fin des données n'est pas une durée de la stratégie : le relecteur neuf du
      11-11-2026 a montré qu'une seule opération gardée jusqu'à la fin donnait un embargo de 698 séances et vidait la
      partie 70 % (n_70 = 0). Le plancher de 21 séances reste celui de `coupure_70_30`.
    ⑨ CE QUI CLOCHE — Aucun plafond : une stratégie qui tient une position d'apprentissage très longtemps reçoit un
      très long embargo. Le plafond, et le choix maximum ou quantile, reviennent à Jean-Luc.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève KeyError si une opération n'a pas ses dates ou son motif.
      [sort: non]
    """
    import bisect
    cal = sorted(seances)
    plus_longue = 1
    for o in ops:
        if o["date_signal"] > frontiere or o["motif"] in ("HORIZON", MOTIF_FIN_DES_DONNEES):
            continue
        n = bisect.bisect_right(cal, o["date_sortie"]) - bisect.bisect_right(cal, o["date_entree"])
        plus_longue = max(plus_longue, n)
    return plus_longue


def juger(fiche, ops, cours, seances, J, S, mod_pos, mnemo=None,
          _bornes=None, mod_pos_sig=None, lecture=None, bareme=None, racine=None, jeton=None):
    """Rend les mesures qui disent si le gain veut dire quelque chose.

    AUCUN SEUIL N'EST ECRIT EN DUR : le point mort se calcule depuis les
    reglages de la fiche, le nombre effectif se mesure sur les operations.
    Un taux de 55 % est excellent a +5/-2 et ruineux a +1,2/-1 — juger toutes
    les strategies sur le meme nombre n'a aucun sens (A-280).

    ① RÔLE — Afficher, sous les gains d'une stratégie, les mesures qui disent si
      ces gains veulent dire quelque chose : le taux de réussite au-dessous duquel
      la stratégie perd de l'argent, la tenue sur la partie jamais vue, la tenue sur
      trois fenêtres successives, la sensibilité aux réglages voisins, le pire creux
      et la comparaison au hasard. Sans ce passage, le juge des stratégies rendrait des gains nus
      en les faisant passer pour un jugement.
    ② CONTEXTE D'APPEL — `main`, une fois par fiche jouée, et seulement si le
      module de jugement a pu être chargé. Jamais appelée ailleurs : recherche du
      nom dans les 34 fichiers de `programmes/` le 20-09-2026, un seul appel.
    ③ ENTRÉE — `fiche` : la ligne de stratégie, où sont lus `tp`, `sl`, `horizon`
      et `univers` · `ops` : la liste des opérations rendue par `jouer` · `cours` :
      les séries par valeur · `seances` : l'ensemble de toutes les dates de séance
      connues · `J` : le module de jugement · `S` : le module de statistiques, qui
      peut valoir `None` · `mod_pos` : le module de positions · `mnemo` : la table
      des codes courts, vide par défaut · `_bornes` : le couple des bornes de
      période rendu par la porte 0 · `mod_pos_sig` : un tuple d'un seul élément,
      le signal de la fiche (un `SignalNomme`, depuis le 30-10-2026, A-542 ; avant,
      le module de signal), dont seul le premier élément est employé · `lecture` : le
      second rendu de `lire_par_le_lecteur`, ou `None` ; il est passé tel quel à `jouer`
      quand la stabilité paramétrique rejoue la fiche (`_rejouer`), pour que les voisins se
      jouent comme la fiche (27-10-2026). L'étalon de hasard, lui, ne le reçoit pas (BACKLOG
      A-577, en attente de Jean-Luc).
      `bareme` : le nom d'un barème de `donnees/BAREME_FRAIS.csv`, ou None pour le barème des verdicts (`MODULE_POSITIONS.BAREME_DES_VERDICTS`) ; il chiffre le point mort et l'étalon de hasard (A-550, 29-10-2026).
      `jeton` : le jeton d'un essai déclaré (`jeton_d_essai`, A-863), passé comme reçu au voisinage et à l'étalon de
      hasard, ou None (aucun reçu, comme avant) ·
      `racine` : le dossier du dépôt, où le voisinage lit `donnees/combinatoires/VOISINAGE_DU_JUGE.csv` (ses
      réglages : depuis le 12-11-2026 ceux de R-505 ⑩ ; le 11-11-2026 il lisait aussi la grille de la moulinette,
      `VOISINAGE.csv`) ; None : le voisinage ne peut pas tourner, le rapport écrit « EN ÉCHEC » et la fonction lève
      à la fin (R-734).
    ④ CONDITIONS D'ENTRÉE — La fiche doit avoir passé la porte 0. Le module de
      jugement doit exposer les huit fonctions appelées ici ; le module de
      statistiques peut manquer, ses deux mesures étant alors perdues.
    ⑤ SORTIE — Ne rend rien. Tout passe par l'affichage.
      [rend: rien]
    ⑥ TRAITEMENT — ⓪ (02-12-2026, lot A645) relever les positions NON TERMINÉES
      (`MODULE_JUGEMENT.mettre_a_part_les_non_terminees`) : depuis A-1154 elles sont COMPTÉES
      au dernier cours dans toutes les mesures qui suivent, et affichées à part (nombre,
      résultat) · ① s'arrêter avec un message si moins de cinq opérations ont été
      produites · ② calculer le taux de réussite et le point mort (SAUF « sans stop » :
      point mort NON DÉFINI, calcul non appelé, aucun verdict face à lui, A-541 ④) — la moyenne des
      points morts des opérations jugées, chacune à sa valeur et à sa date d'achat
      (`point_mort_des_operations`, décision de Jean-Luc du 29-10-2026 à 21h28,
      « A ») —, et afficher la marge · ③ mesurer et afficher les observations indépendantes (`observations_independantes`, n°106, depuis le 05-11-2026 ; avant : les épisodes à 5 séances) · ④ couper la période en sept
      dixièmes appris et trois dixièmes jamais vus, avec un embargo entre les deux,
      et afficher le taux de la partie jamais vue avec sa borne basse · ⑤ découper
      la même période en trois fenêtres successives et dire si chacune tient face à
      son point mort · ⑥ rejouer la stratégie avec ses réglages voisins par pas
      réguliers (`grille_du_voisinage`, réglages lus dans `VOISINAGE_DU_JUGE.csv`,
      jamais au hasard depuis le 11-11-2026 ; à ±10 % de chaque réglage depuis le
      12-11-2026) et lever le DRAPEAU « voisinage » de R-505 ⑩ si un voisin ne gagne pas · ⑦ afficher le gain moyen et sa borne basse · ⑧ afficher
      la plus longue série de pertes et le pire creux · ⑨ tirer des opérations au
      hasard, par valeur puis par date, et dire où se situe la stratégie.
    ⑦ UNITÉ — Les taux de réussite, les points morts et les bornes basses sont des
      POURCENTS entre 0 et 100. Les marges sont des POINTS de pourcentage. Les
      seuils passés au module de jugement sont des FRACTIONS. Les gains et les creux
      sont des EUROS. Les embargos et l'horizon se comptent en SÉANCES ; le temps
      de sortie de creux se compte en JOURS de calendrier.
    ⑧ POURQUOI — AUCUN SEUIL DE STRATÉGIE N'EST ÉCRIT ICI. L'objectif de gain, la
      perte acceptée et l'horizon sont relus dans la fiche, donc dans la ligne du
      registre des stratégies `donnees/cac40_strategies.csv`. Le point mort en
      découle par calcul, au lieu d'être un nombre fixe : un taux de réussite de
      55 % est excellent avec un objectif de +5 % et une perte acceptée de −2 %, et
      ruineux avec +1,2 % et −1 %. Mesuré le 20-09-2026 : le point mort vaut 43,1 %
      pour `C5E10-QA-V1`, réglée à +4 %/−2,5 %, et 32,9 % pour `C5-EI-PARAMS`,
      réglée à +5 %/−2 %. Juger deux stratégies sur le même nombre n'aurait aucun
      sens.
      LA BORNE BASSE EST AFFICHÉE À CÔTÉ DU TAUX, jamais le taux seul : un taux nu
      sur douze opérations ne dit rien. Une mesure : 58,3 % sur 12 opérations a
      une borne basse de 32,0 %, SOUS un point mort de 32,9 % — le rapport affichait
      « +25,3 points de marge » et laissait croire à une marge confortable, alors
      que le cas défavorable est perdant.
      TROIS FENÊTRES, ET PAS UNE SEULE COUPURE : une coupure unique dit « tient-elle
      sur la fin ? », trois fenêtres disent « tient-elle à chaque fois ? ». Mesuré
      le 20-09-2026 sur `C5E10-QA-V1` : la coupure en sept dixièmes annonce 72,0 %
      sur la partie jamais vue, au-dessus du point mort, mais la première des trois
      fenêtres tombe à 66,7 % avec une borne basse de 35,4 %, sous le point mort de
      43,1 %.
      L'ÉTALON DE HASARD TIRE DANS L'UNIVERS DE LA FICHE, jamais dans tout le
      projet. Le juge des stratégies passait les 39 valeurs du projet là où la fiche en déclare
      neuf, et mesurait donc la sélection PLUS l'univers, alors que l'univers est le
      paramètre le plus puissant du système. Mesure de l'écart le 29-08-2026 : le
      hasard rendait +2 963 € avec les 39 valeurs et +22 153 € avec les neuf de la
      fiche. Il paraissait sept fois et demie plus mauvais qu'il ne l'est.
      ET IL SE LIT EN PROPORTION DE TIRAGES BATTUS, jamais sur le seul maximum :
      comparer à un maximum a fait conclure à tort, le 28-08-2026, que le signal
      n'apportait rien. Le seuil retenu par la littérature est 90 à 95 %.
      LA COUPURE DÉCOUPE LA PÉRIODE DE LA FICHE, PAS LE CALENDRIER ENTIER. Défaut
      trouvé le 29-08-2026 : la période avait été branchée sur `jouer` mais pas sur
      la coupure, qui recevait toujours le calendrier complet du projet. La
      frontière tombait au 2025-11-06 au lieu du 2025-08-19, et la partie jamais vue
      passait de 21 à 12 opérations : neuf opérations perdues sur la seule partie
      qui compte.
    ⑨ CE QUI CLOCHE —
      ① L'ABSENCE DU MODULE DE STATISTIQUES N'EST PAS ANNONCÉE. Mesuré le
      20-09-2026 en appelant `juger` avec ce module à `None` sur la fiche
      `C5E10-QA-V1` : le rapport garde ses quinze autres lignes et remplace deux
      mesures par « VOISINAGE non mesure : 'NoneType' object has no attribute
      'calculer_stabilite_parametrique' » et « CREUX non mesure : 'NoneType' object
      has no attribute 'calculer_time_underwater' ». Aucune alerte en tête, alors
      que `main` en affiche une quand c'est le module de jugement qui manque. Un
      lecteur pressé lit un rapport complet. DEPUIS LE 11-11-2026, le voisinage n'écrit plus « non mesure » dans ce
      cas : il écrit « EN ÉCHEC » et la fiche sort EN ÉCHEC, code 1 ; le creux, lui, reste muet.
      ② SIX BLOCS RATTRAPENT TOUTE ERREUR ET L'ÉCRIVENT « NON MESURÉ » (le septième, le
      voisinage, écrit « EN ÉCHEC » et fait lever `juger` à la fin depuis le 11-11-2026). Un module
      absent, une fonction renommée, une division par zéro et une faute dans le
      code du juge des stratégies produisent exactement la même ligne. Rien ne distingue « cette
      mesure n'existe pas ici » de « cette mesure s'est trompée ».
      ③ ELLE NE REND RIEN, DONC SON APPELANT NE SAIT PAS SI LE JUGEMENT A EU LIEU.
      Mesuré le 20-09-2026 : l'appel rend `None`, y compris quand la fonction
      s'arrête d'emblée faute d'opérations. `main` enchaîne sans distinguer un
      jugement complet d'un jugement qui ne s'est pas fait.
      ④ LE SEUIL DE CINQ OPÉRATIONS EST ÉCRIT DANS LE CODE, à deux endroits : une
      fois pour refuser de juger l'ensemble, une fois pour refuser de juger une
      fenêtre. Ce nombre ne vient d'aucun fichier de gouvernance, et le changer
      suppose de modifier le code à deux endroits.
      ⑤ LES BORNES DE LA PÉRIODE SONT RECALCULÉES DANS UNE ENVELOPPE DE SECOURS
      ET RÉUTILISÉES DANS LA SUIVANTE. L'ensemble des séances borné est construit à l'intérieur du bloc
      de la coupure, puis relu par le bloc des trois fenêtres, qui est un autre bloc
      de secours. Si le premier bloc venait à changer, le second lirait une valeur
      qu'il n'a pas posée.
      ⑥ LE DERNIER PARAMÈTRE S'APPELLE `mod_pos_sig` ET NE CONTIENT QUE LE MODULE
      DE SIGNAL. `main` lui passe un tuple d'un seul élément, et seul cet élément
      est employé, pour rejouer les variantes de réglages. Le nom laisse croire
      qu'il porte les positions ET le signal.
      ⑦ LES VARIANTES DE RÉGLAGES SONT DES ESSAIS ET NE SONT PAS ENCORE INSCRITES.
      Depuis le 11-11-2026, le voisinage rejoue des voisins par pas réguliers
      et affiche leur nombre comme « essais NON INSCRITS » : le registre
      des essais (BACKLOG A-226, lot L4) n'existe pas au dépôt, l'appel est préparé
      (paramètre `inscrire` de `calculer_voisinage_sur_grille`) mais rien n'est inscrit.
      ⑧ LE VOISINAGE SUIT R-505 ⑩ DEPUIS LE 12-11-2026 (26 voisins à ±10 %, tous
      gagnants, sinon DRAPEAU soumis à Jean-Luc) ; seule la règle d'arrondi de la durée
      reste provisoire, et le rapport le dit. Le drapeau est AFFICHÉ, il ne change pas
      le code de sortie : `juger` ne rend pas encore de verdict (bloc 5a du plan V7).
    ⑩ EFFET — N'écrit aucun fichier et ne touche pas au réseau. AFFICHE le bloc de
      jugement : 19 lignes mesurées le 20-09-2026 sur la fiche `C5E10-QA-V1`. Elle
      APPELLE le module de jugement, le module de statistiques et, par `_rejouer`,
      le module de signal et le module de positions. Elle ne modifie ni la fiche ni
      les opérations reçues.
    ⑪ TERMINAISON — Rend la main, sans valeur. Elle LÈVE ValueError, avant tout calcul, pour un horizon
      illisible. DEPUIS LE 02-12-2026 (lot A645, décision de Jean-Luc du 02-12-2026 à 13h20 : « sans stop » et
      « horizon aucune » sont des réglages voulus, le circuit les traite) elle NE LÈVE PLUS pour une fiche
      « sans stop » (MOTIF_SANS_STOP_NON_JUGEABLE, 11-11-2026) ni « aucune » (MOTIF_AUCUNE_NON_TRANCHEE, retiré) :
      sans stop, le point mort s'affiche NON DÉFINI et aucun verdict face à lui n'est rendu (A-541 ④) ; sans
      délai, la coupure et les fenêtres purgent (A-1106) ; les positions NON TERMINÉES sont comptées au dernier cours
      dans toutes les mesures et affichées (A-1154, qui remplace A-1108). Elle LÈVE RuntimeError À LA FIN DU RAPPORT quand le voisinage n'a
      pas pu tourner (depuis le 11-11-2026, R-734 : `main` met alors la fiche EN ÉCHEC et sort en 1). Hors de ces
      refus, ses calculs sont enveloppés d'une enveloppe de secours, sauf le point mort, dont l'échec arrêterait
      la fonction. Et un de ses appels peut ne pas revenir :
      l'étalon de hasard rejoue 120 tirages par mode, et le voisinage rejoue la
      stratégie entière une fois par voisin (26 au plus avec les réglages de
      R-505 ⑩), sans qu'aucun temps ne soit borné.
      [sort: non]
    ⑫ DÉFINITIONS
      l'horizon : le nombre de séances pendant lesquelles une position est
        tenue si ni l'objectif de gain ni la perte acceptée ne sont atteints
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      l'étalon de hasard : le résultat qu'obtiendraient des entrées tirées au
        sort jouées aux mêmes règles, et auquel la stratégie doit être
        comparée
      la borne basse : la valeur en dessous de laquelle ne tombe qu'un tirage
        sur vingt
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      la partie jamais vue : la fin de la période, celle sur laquelle la
        stratégie n'a pas été réglée, et donc la seule qui prouve quelque
        chose
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le module de jugement : `programmes/MODULE_JUGEMENT.py`, qui rend les
        mesures disant si un gain veut dire quelque chose.
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le module de statistiques : le programme qui porte le voisinage des
        réglages et le pire creux,
        `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
      le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a
        lieu à l'ouverture de la séance suivante
      le SL : la perte acceptée qui ferme la position, une fraction du prix
        d'entrée — 0,025 vaut −2,5 %.
      le taux de réussite : la part des opérations qui se sont refermées sur
        un gain, écrite en pourcent
      le TP : l'objectif de gain qui ferme la position, une fraction du prix
        d'entrée — 0,040 vaut +4 %.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    
      la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
"""
    bareme = bareme_des_verdicts(bareme, mod_pos)   # le barème des verdicts, sauf barème donné (D2, 29-10-2026)
    mnemo = mnemo or {}
    # SANS STOP, PAS DE POINT MORT, DONC PAS DE VERDICT FACE À LUI (A-541 ④) — MAIS UN JUGEMENT (lot A645, décision de
    # Jean-Luc du 02-12-2026 à 13h20) : le stop se lit par la lecture du laboratoire, qui rend STOP_AUCUN.
    tp = seuil_de_la_fiche_ou_aucun(fiche, "tp")   # une fraction, ou une vente sur signal (A-645, 25-12-2026)
    sl = seuil_de_la_fiche_ou_aucun(fiche, "sl")
    sans_stop = sl is STOP_AUCUN
    # pas d'objectif chiffré, vente sur signal (A-645) ou « sans objectif » (A-1666) : pas de point mort non plus
    sans_chiffre = isinstance(tp, VenteSurSignal) or tp is OBJECTIF_AUCUN
    # le mot court qui dit laquelle des deux, aux trois endroits où `juger` l'écrit
    _sortie_du_gain = MOT_DE_L_OBJECTIF_AUCUN if tp is OBJECTIF_AUCUN else "vente sur signal"
    _pas_de_point_mort = ("stop « sans stop », A-541 ④" if sans_stop else
                          "%s, %s" % (_sortie_du_gain, "A-1666" if tp is OBJECTIF_AUCUN else "A-645"))
    h = lire_horizon_ou_aucune(fiche["horizon"])
    # UN HORIZON ILLISIBLE N'OBTIENT PAS DE VERDICT (relecteur neuf du 11-11-2026, tour 2, N2) : `jouer` le refuse
    # déjà ; sans ce refus, `juger` le changeait en un embargo de 21 séances (« "" », None, 0, « 0 », « aucun »…).
    if h is None:
        raise ValueError("fiche %s non jugeable : horizon illisible %r" % (fiche.get("id") or "(sans identifiant)",
                                                                         fiche.get("horizon")))
    # LES POSITIONS NON TERMINÉES (A-1154, décision de Jean-Luc du 02-12-2026 à 16h04, qui remplace A-1108) : COMPTÉES
    # au dernier cours dans toutes les mesures, affichées à part, par la seule règle
    # (`MODULE_JUGEMENT.mettre_a_part_les_non_terminees`, R-708). Une version à durée chiffrée n'en a pas (sa fin des
    # données porte HORIZON) : rien ne change pour elle.
    ops, _non_terminees = J.mettre_a_part_les_non_terminees(ops)
    n = len(ops)
    if n < 5:
        print("    JUGEMENT : trop peu d'operations pour juger")
        return
    wr = round(100.0 * sum(1 for o in ops if o["net"] > 0) / n, 1)

    # SANS DURÉE MAXIMALE (« aucune ») : la coupure et les fenêtres PURGENT (A-1106 : toute opération non refermée
    # avant la bande sort de la partie qui précède, puis 21 séances d'embargo) — elles reçoivent HORIZON_AUCUNE et
    # appliquent la règle elles-mêmes (`MODULE_JUGEMENT.purgee_sans_delai`). Jusqu'au 02-12-2026 le juge refusait ici.
    _h_emb = h

    # LE POINT MORT DEPEND DES FRAIS, DONC DE LA VALEUR ET DE LA DATE (A-550, 29-10-2026) : la
    # taxe sur les transactions financieres frappe l'achat des valeurs taxees. DECISION DE
    # JEAN-LUC DU 29-10-2026, message recu a 21h28 : « A » — chaque operation compte la taxe
    # qu'elle a vraiment payee, a SA valeur et a SA date d'ACHAT (le jour ou la taxe frappe, pas
    # celui du signal, la veille : superviseur R-759, C11) ; le point mort est la MOYENNE de ces
    # points morts sur les operations jugees (`point_mort_des_operations`). Jusque-la, le pire
    # cas des valeurs achetees au bareme du dernier achat (`point_mort_pire_cas`, garde pour
    # comparaison).
    # SANS STOP : le calcul n'est PAS appelé (A-541 ④ : avec une valeur vide il s'arrête en erreur ; avec un très
    # grand stop il rend un chiffre faux, 96,4 % pour 99 %) ; pm vaut None et chaque verdict face à lui est tu.
    pm = None if sans_stop or sans_chiffre else J.point_mort_des_operations(tp, sl, ops, mod_pos, bareme)   # FRACTIONS, cf. Y1
    print("\n    ── JUGEMENT ─────────────────────────────────────────")
    if pm is None:
        print("    POINT MORT           %s  ·  reussite %s %%" % (texte_point_mort_absent(tp, sl), wr))
    else:
        print("    POINT MORT           {:.1f} %  ·  reussite {} %  ·  marge {:+.1f} pts"
              .format(pm, wr, wr - pm))
        print("    (point mort moyen des {} operations jouees, bareme {} : chacune a sa valeur et a sa date d'achat)"
              .format(n, bareme))
    if _non_terminees["n"]:
        print("    NON TERMINEES        {} position(s) encore ouverte(s) a la fin des donnees . comptee(s) au dernier "
              "cours dans toutes les mesures (A-1154) . resultat {:+,.2f} EUR".format(_non_terminees["n"],
                                                                     _non_terminees["resultat_latent_eur"])
              .replace(",", " "))

    # LES OBSERVATIONS INDÉPENDANTES SE MESURENT, ELLES NE SE COMPTENT PLUS PAR UN SEUIL DE SÉANCES (décision de
    # Jean-Luc du 01-11-2026 à 13h19, « 1 », n°106 : « A-304 S'APPLIQUE » ; R-505 ④ ; lot S_ep du 05-11-2026). L'ancien
    # appel regroupait les signaux distants de 5 séances ou moins en « épisodes » ; ce seuil fixe est retiré. Ce pas
    # AFFICHE la mesure ; la comparer au plancher (depuis le 14-11-2026, A-782 : le minimum calculé pour la stratégie,
    # `MODULE_JUGEMENT.minimum_d_observations`) revient au juge de la loi (lot JG), jamais à un nombre écrit ici. Une mesure impossible s'affiche INCONNUE, jamais comme un nombre.
    # LA MESURE EST CELLE DU CHEVAUCHEMENT RÉEL DES POSITIONS (lot S_ep, tour 2, 05-11-2026, avis du superviseur R-759
    # « ARRÊTER ET SIMPLIFIER ») : les paires d'opérations ouvertes en même temps, sans nombre de séances, sans règle à
    # choisir, sans test qui décide. Au tour 1, ce pas appelait la mesure avec la règle « prudente » écrite ici en dur et
    # renvoyait à la question Q-Sep1 ; règle et question sont SUPPRIMÉES. La probabilité sous le hasard est AFFICHÉE et
    # ne décide rien.
    # LE NOMBRE RETENU EST BORNÉ PAR LES PÉRIODES DISTINCTES (lot S_ep, tour 3, 05-11-2026, avis du superviseur R-759
    # « DE FOND ») : retenu = le plus petit des observations mesurées et de K, le nombre de positions deux à deux jamais
    # ouvertes en même temps, parce qu'une ressemblance à l'intérieur d'une même période ne peut pas se vérifier. La
    # ligne affiche les trois : retenu (ce que JG et n°107 liront), mesurées et K (affichés, ne décident pas).
    try:
        e = J.observations_independantes(ops)
        if e["n_observations"] is None:
            print("    OBSERVATIONS         INCONNUES : %s" % e["motif"])
        else:
            print("    OBSERVATIONS         {} operations . {:.1f} observations independantes retenues . groupes de "
                  "{:.2f} operation(s) . le plus petit de {:.1f} mesurees et {} periodes distinctes . {} paires de "
                  "positions ouvertes en meme temps . sous le hasard p = {} (affichee, ne decide pas ; A-304, n°106)"
                  .format(e["n_operations"], e["n_observations"], e["taille_des_groupes"],
                          e["observations_mesurees"], e["periodes_distinctes"],
                          e["paires_qui_se_chevauchent"],
                          "sans objet (aucune paire)" if e["p_hasard"] is None else "%.3f" % e["p_hasard"]))
    except Exception as ex:
        print("    OBSERVATIONS         non mesurees : %s" % ex)

    try:
        # LA COUPURE DECOUPE LA PERIODE DE LA FICHE, PAS LE CALENDRIER ENTIER.
        # Defaut trouve le 29/08 : la periode avait ete branchee sur jouer()
        # mais PAS sur la coupure, qui recevait toujours le calendrier complet
        # du projet. Frontiere au 2025-11-06 au lieu du 2025-08-19, et la partie
        # jamais vue tombait de 21 a 12 operations — on perdait neuf operations
        # sur la SEULE partie qui compte. Correction juste pour un appel, fausse
        # pour le voisin : c'est A-308 a l'identique.
        _sea = seances
        if _bornes:
            _sea = {d for d in seances if _bornes[0] <= d <= _bornes[1]}
        # LA FRONTIÈRE EST CELLE DE `frontiere_de_la_fiche`, LA SEULE FONCTION QUI L'ÉTABLIT (superviseur R-759 de la
        # mission TRI, 12-11-2026) : JOUER_LES_VERSIONS et le tri l'appellent aussi, et le tri refuse tout fichier
        # de résultats dont la frontière diffère. Même formule qu'avant : la frontière de C5 ne bouge pas.
        c = J.coupure_70_30(ops, _sea, horizon=_h_emb, frontiere=J.frontiere_de_la_fiche(fiche, seances, _bornes))
        a, b = c["res_70"], c["res_30"]
        print("    COUPURE 70/30        frontiere {} . embargo {} seances{}"
              .format(c["frontiere"], c["embargo_seances"],
                      " . %d operation(s) purgee(s) des 70 %% : non refermees avant la bande (sans delai, A-1106)"
                      % c["n_purgees"] if h is HORIZON_AUCUNE else ""))
        print("      apprentissage      {} op . {} %".format(a["n"], a.get("wr")))
        print("      JAMAIS VUE         {} op . {} %  <- c'est CE chiffre qui compte"
              .format(b["n"], b.get("wr")))
        if b.get("wr") is not None and pm is None:
            print("      verdict            NON RENDU — point mort non defini (%s)" % (
                _pas_de_point_mort))
        elif b.get("wr") is not None:
            print("      verdict            {} point mort de {:+.1f} pts"
                  .format("au-dessus du" if b["wr"] > pm else "sous le", b["wr"] - pm))
            # ET SURTOUT LA BORNE BASSE, exigee par l'ETUDE 11 et jamais branchee.
            # Un taux nu sur douze operations ne dit rien : 58,3 % sur 12 a une
            # borne basse de 32,0 %, SOUS le point mort de 32,9. Le rapport
            # affichait « +25,3 points de marge » et laissait croire a une marge
            # confortable, alors que le cas defavorable est perdant.
            _bb = J.wilson_bas(b["n"], b["wr_exact"] if b.get("wr_exact")
                               is not None else b["wr"])
            if _bb is not None and pm is None:
                print("      AU PIRE            {:.1f} %  (aucun point mort pour le comparer)".format(_bb))
            elif _bb is not None:
                print("      AU PIRE            {:.1f} %  ->  {}"
                      .format(_bb, "encore au-dessus du point mort" if _bb > pm
                              else "SOUS le point mort : cas defavorable PERDANT"))
    except Exception as ex:
        print("    COUPURE 70/30        non mesuree : %s" % ex)

    # TROIS FENETRES, PAS UNE SEULE COUPURE. La methode l'exige (ETUDE 11) et
    # le juge des stratégies ne rendait que la coupure 70/30. Une coupure unique dit « tient-elle
    # sur la fin ? » ; trois fenetres disent « tient-elle A CHAQUE FOIS ? ».
    try:
        fg = J.fenetres_glissantes(ops, _sea if _bornes else seances, n=3,
                                   horizon=_h_emb, point_mort_pct=pm)
        if fg.get("fenetres"):
            print("    TROIS FENETRES       embargo {} seances{}"
                  .format(fg["embargo_seances"],
                          " . %d operation(s) purgee(s) : non refermees avant la bande de leur fenetre (sans delai,"
                          " A-1106)" % fg["n_purgees"] if h is HORIZON_AUCUNE else ""))
            # ON DIT CE QUE L'EMBARGO LAISSE DEHORS. Sans cette ligne, un
            # lecteur qui additionne les trois fenetres trouve un compte
            # inferieur au total sans savoir pourquoi — jusqu'a une operation
            # sur cinq pour la candidate, mesure le 29/08.
            if fg.get("n_ecartees_embargo"):
                print("      {} operation(s) sur {} tombent dans les trous"
                      " d'embargo entre fenetres et ne sont comptees dans"
                      " aucune"
                      .format(fg["n_ecartees_embargo"], fg["n_operations"]))
            for x in fg["fenetres"]:
                if x["n"] < 5:
                    print("      {} {} -> {}  {} op — trop peu pour juger"
                          .format(x["n_fenetre"], x["debut"], x["fin"], x["n"]))
                else:
                    # LE CHIFFRE EST LIVRE AVEC CE QU'IL MESURE. « au pire
                    # 35,4 % » ne dit rien sans le point mort a cote.
                    _b = x.get("au_pire")
                    _t = x.get("tient")
                    print(("      {} {} -> {}  {:>2} op . {:>5} % . {:>+9,.0f} EUR . au pire {:.1f} %"
                           + (" (sans point mort)" if pm is None else " {} point mort {:.1f}"))
                          .format(x["n_fenetre"], x["debut"], x["fin"], x["n"],
                                  x["wr"], x["net"], _b,
                                  *(() if pm is None else ("AU-DESSUS du" if _t else "SOUS le", pm)))
                          .replace(",", " "))
            # LE VERDICT PORTE SUR LE POINT MORT, PAS SUR LE SEUL GAIN.
            _ns = fg.get("n_sous_le_point_mort", 0)
            if pm is None:
                print("      verdict            NON RENDU — point mort non defini (%s)" % (
                    _pas_de_point_mort))
            elif fg.get("toutes_tiennent") is not None:
                if fg["toutes_tiennent"]:
                    print("      verdict            les {} fenetres exploitables"
                          " TIENNENT face a leur point mort".format(fg["n_utiles"]))
                else:
                    print("      verdict            {} fenetre(s) sur {} SOUS le"
                          " point mort — gagnantes en euros, mais le cas"
                          .format(_ns, fg["n_utiles"]))
                    print("                         defavorable y est PERDANT")
    except Exception as ex:
        print("    TROIS FENETRES       non mesurees : %s" % ex)

    # LE VOISINAGE : COLLINE OU AIGUILLE. Exige par la methode (ETUDE 11), et
    # jamais execute — la fonction du module de statistiques n'etait appelee
    # nulle part. Depuis le 11-11-2026, elle rejoue des voisins par pas reguliers
    # (jamais plus au hasard) ; depuis le 12-11-2026, le critere est celui de
    # R-505 ⑩ : les 26 voisins a +-10 % doivent tous gagner, sinon DRAPEAU.
    # CE QU'ELLE DISTINGUE : une strategie posee sur une COLLINE tient encore
    # quand on bouge un peu ses reglages — le gain baisse sans disparaitre. Une
    # strategie posee sur une AIGUILLE s'effondre au premier pas de cote : elle
    # ne decrivait pas le marche, elle collait a un jeu de donnees precis.
    # ATTENTION AU COMPTAGE DES ESSAIS (A-226) : ces variantes sont des essais,
    # et elles doivent etre comptees comme tels.
    _echec_du_voisinage = None
    if jeton is not None:
        # A-866 — SOUS L'OPTION D'ESSAI, LE VOISINAGE N'EST PAS JOUÉ (décision de Jean-Luc du 16-11-2026 à 23h15, « 2 »,
        # pour « Non, l'essai joue seulement la C5 elle-même : c'est suffisant pour vérifier la lecture des 20 ans, et
        # ça ne touche pas à la protection »). Raison : les 26 voisins (±10 % de tp, sl, horizon) ne sont PAS les
        # réglages de la fiche autorisée ; joués avec le jeton, ils regarderaient la fenêtre 2000-2023 sans reçu
        # (mineur M4 du relecteur neuf du 16-11-2026). Seule la fiche d'essai la regarde. Ce n'est pas un échec.
        print("    VOISINAGE            NON JOUÉ sous l'option d'essai (A-866) : seule la fiche d'essai regarde"
              " 2000-2023")
    else:
        try:
            def _rejouer(p):
                """Rejoue la stratégie avec des réglages modifiés et rend son résultat.

                ① RÔLE — Répondre à une seule question, posée par le module de statistiques :
                  que devient le résultat si l'on bouge un peu les réglages ? Une stratégie
                  posée sur une colline tient encore quand on décale ses seuils — le gain
                  baisse sans disparaître. Une stratégie posée sur une aiguille s'effondre au
                  premier pas de côté : elle ne décrivait pas le marché, elle collait à un jeu
                  de données précis.
                ② CONTEXTE D'APPEL — Elle n'est jamais appelée par son nom. Elle est REMISE au
                  module de statistiques (`calculer_voisinage_sur_grille`), qui l'appelle une
                  fois pour le centre et une fois par voisin (`grille_du_voisinage` : depuis le
                  12-11-2026, chaque réglage à −10 %, 0, +10 %, croisés, R-505 ⑩ ; le 11-11-2026, la
                  grille de la moulinette ; avant : cinq variations tirées au hasard à plus ou moins 10 %).
                ③ ENTRÉE — `p` : un dictionnaire de réglages fabriqué par `juger` à partir de la
                  grille, portant `tp`, `sl` et, sauf durée « aucune », `horizon`.
                ④ CONDITIONS D'ENTRÉE — Les trois réglages doivent être présents et lisibles en
                  nombre. La fonction vit à l'intérieur de `juger` et réemploie la fiche, les
                  cours, la table des mnémoniques, les deux modules et les bornes de période de
                  l'appel en cours.
                ⑤ SORTIE — UNE valeur : un dictionnaire de deux cases, le gain total en euros
                  et le taux de réussite, tous deux à zéro si la variante n'a produit aucune
                  opération.
                  [rend: 1]
                ⑥ TRAITEMENT — ① copier la fiche en cours · ② y écrire les trois réglages de la
                  variante, l'horizon étant arrondi à la séance entière · ③ rejouer la stratégie
                  sur la même période · ④ résumer et rendre le gain et le taux.
                ⑦ UNITÉ — Les seuils reçus sont des FRACTIONS du prix d'entrée. L'horizon est
                  un NOMBRE DE SÉANCES, reçu en nombre à virgule et arrondi à l'entier. Le gain
                  est en EUROS, le taux en POURCENT entre 0 et 100.
                ⑧ POURQUOI — La fiche est COPIÉE avant d'être modifiée : la fiche d'origine est
                  celle que `main` affiche et que le jugement relit, et la modifier ferait
                  paraître, dans le rapport, les réglages de la dernière variante au lieu de
                  ceux de la stratégie. Mesuré le 20-09-2026 sur `C5E10-QA-V1` : le rapport
                  affiche bien « TP +4.0% . SL -2.5% . horizon 20 seances » après les cinq
                  variantes.
                ⑨ CE QUI CLOCHE —
                  ① LES VARIANTES SONT DES ESSAIS ET NE SONT PAS ENCORE INSCRITES. Chaque appel
                  rejoue une stratégie complète ; `juger` affiche leur nombre comme « NON
                  INSCRITS », le registre des essais (A-226) n'existant pas au dépôt.
                  ② UN HORIZON ARRONDI À ZÉRO PASSERAIT. L'arrondi porte sur le nombre reçu,
                  sans borne basse : une variation qui ferait descendre l'horizon au-dessous
                  d'une demi-séance donnerait zéro, et `jouer` ne produirait alors aucune
                  opération, ce que la fonction rendrait comme un gain de zéro euro. La grille
                  du voisinage (`COMMUN.grille_du_voisinage`, depuis le 12-11-2026 à ±10 %) ne garde
                  aucune durée sous 1 séance, et rend des séances entières.
                  ③ Elle réemploie le module de signal à travers un tuple d'un seul élément
                  passé à `juger` sous le nom `mod_pos_sig`, dont le nom laisse croire qu'il
                  porte les positions.
                ⑩ EFFET — Aucun sur le disque : ni lecture ni écriture de fichier, aucun accès
                  réseau. Elle APPELLE `jouer`, donc le module de signal et le module de
                  positions. Elle ne modifie pas la fiche d'origine, qu'elle copie.
                ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER si `jouer` lève ;
                  l'erreur est alors rattrapée par le enveloppe de secours du voisinage dans `juger`,
                  qui affiche « VOISINAGE non mesure ». Et un de ses appels peut ne pas
                  revenir : `jouer` appelle du code tiers dont le temps n'est pas borné.
                  [sort: non]
                ⑫ DÉFINITIONS
                  l'horizon : le nombre de séances pendant lesquelles une position est
                    tenue si ni l'objectif de gain ni la perte acceptée ne sont atteints
                  la fiche : la ligne d'une stratégie au registre des stratégies
                    `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
                    acceptée, son horizon et son univers
                  le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
                    stratégie sur l'historique des cours et rend la liste de ses
                    opérations
                  le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
                    barème des frais et des règles de sortie d'une position.
                  le module de signal : le programme qui décide quelles valeurs acheter
                  le module de statistiques : le programme qui porte le voisinage des
                    réglages et le pire creux,
                    `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
                  le registre des stratégies : le fichier `cac40_strategies.csv`, une
                    ligne par stratégie, qui porte leur état civil — identifiant,
                    réglages, résultats connus
                  le SL : la perte acceptée qui ferme la position, une fraction du prix
                    d'entrée — 0,025 vaut −2,5 %.
                  le taux de réussite : la part des opérations qui se sont refermées sur
                    un gain, écrite en pourcent
                  le TP : l'objectif de gain qui ferme la position, une fraction du prix
                    d'entrée — 0,040 vaut +4 %.
                  un mnémonique : le code court d'une valeur de bourse, `TTE` pour
                    TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
                  une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
                  une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
                  une séance : une journée de bourse pour une valeur, avec son ouverture,
                    son plus haut, son plus bas, sa clôture et son volume.
                  une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
                    dans les fichiers du projet
            
                  la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
    """
                f2 = dict(fiche)
                f2["tp"] = str(p["tp"]) if "tp" in p else fiche["tp"]   # ni une vente sur signal (A-645) ni « sans objectif » ne bougent
                f2["sl"] = str(p["sl"]) if "sl" in p else fiche["sl"]   # « sans stop » ne bouge pas (lot A645)
                # « aucune » ne varie pas : le voisinage ne bouge alors que l'objectif et la perte acceptée.
                f2["horizon"] = str(int(round(p["horizon"]))) if "horizon" in p else fiche["horizon"]
                # REGARD UNIQUE (R-505 ③) : le voisinage ne passe aucun reçu — refus dans la fenêtre.
                # ESSAI DÉCLARÉ (A-863) : le jeton voyage jusqu'aux voisins ; None sinon, comme avant.
                o2, _ = jouer(f2, cours, mnemo, mod_pos_sig[0], mod_pos,
                              periode=_bornes, lecture=lecture, **({} if jeton is None else {"recu": jeton}),
                              types_de_marche=decoupage_pour_la_fiche(racine, f2))   # A-1105 (lot W2e-FIX)
                r2 = resumer(o2)
                return {"net": r2.get("net", 0.0), "wr": r2.get("wr", 0.0)}
            # LE DRAPEAU « VOISINAGE » DE R-505 ⑩, PAR PAS RÉGULIERS, JAMAIS AU HASARD (décision de Jean-Luc du 11-11-2026 à
            # 19h08 ; BACKLOG A-220). R-505 ⑩ [CHOIX DÉLÉGUÉ DÉL-D13, DÉL-D36] : « les 26 voisins à ±10 % de chaque réglage
            # doivent tous gagner » ; un drapeau arrête la stratégie et la soumet à Jean-Luc, ce n'est pas un échec du juge.
            # Les valeurs voisines viennent de `voisins` (COMMUN.py, la même que la moulinette, R-708) ; les réglages, de
            # VOISINAGE_DU_JUGE.csv.
            if racine is None:
                raise RuntimeError("racine du dépôt non transmise : réglages du voisinage introuvables")
            import COMMUN as GRILLE
            _rv = GRILLE.lire_reglages_du_voisinage_du_juge(
                os.path.join(racine, "donnees", "combinatoires", "VOISINAGE_DU_JUGE.csv"))
            # Les voisins se calculent en POURCENTS ; `_rejouer` reçoit des FRACTIONS, comme la fiche lue.
            # un réglage ABSENT du centre ne bouge pas (`grille_du_voisinage`, ⑨ ①) : la durée « aucune », et depuis
            # le 02-12-2026 (lot A645) le stop « sans stop » — ni plus large ni plus serré qu'aucun stop
            _centre = {} if sans_chiffre else {"tp": round(tp * 100, 4)}
            if not sans_stop:
                _centre["sl"] = round(sl * 100, 4)
            if h is not HORIZON_AUCUNE:
                _centre["horizon"] = float(h)
            _g = GRILLE.grille_du_voisinage(_centre, _rv["bougent"], _rv["amplitude_relative"],
                                            _rv["pas_de_part_et_d_autre"], _rv["croisement"], _rv["arrondi_de_la_duree"])
            _en_fractions = lambda j: dict(j, **{p: round(j[p] / 100, 6) for p in ("tp", "sl") if p in j})
            st = S.calculer_voisinage_sur_grille(
                _rejouer, _en_fractions(_centre), [_en_fractions(j) for j in _g["jeux"]],
                _rv["gain_net_de_chaque_voisin_doit_depasser"], inscrire=None)
            _bougent = [p for p in _rv["bougent"] if p in _centre]
            print("    VOISINAGE            {} voisin(s) a +-{:g} % de chaque reglage ({} ; {} pas de part et d'autre ; {} ; R-505 ⑩)"
                  .format(st["n_voisins"], _rv["amplitude_relative"], " ".join(_bougent) or "aucun reglage",
                          _rv["pas_de_part_et_d_autre"], _rv["croisement"]))
            for _p in _rv["bougent"]:
                if _p not in _centre:
                    print("      ne bouge pas       %s : %s" % (_p, "stop « sans stop »" if _p == "sl"
                                                             else _sortie_du_gain if _p == "tp"
                                                             else "duree « aucune »"))
            for _c in _g["confondus"]:
                print("      CONFONDUS          %s" % _c)
            _seuil = _rv["gain_net_de_chaque_voisin_doit_depasser"]
            if st["verdict"] is None:
                print("      verdict            NON MESURE — %s" % st["motif_non_mesure"])
            else:
                print("      gain des voisins   de {:+,.0f} a {:+,.0f} EUR · centre {:+,.0f} EUR"
                      .format(st["net_min_voisins"], st["net_max_voisins"], st["net_base"]).replace(",", " "))
                print("      ecart relatif      %s (information, ne decide pas)"
                      % ("%.0f %%, centre compris" % (100 * st["ecart_relatif"]) if st["ecart_relatif"] is not None
                         else "indefini (gain moyen nul)"))
                if st["verdict"] == "PASSE":
                    print("      verdict            PASSE — les {} voisins gagnent (chacun au-dessus de {:+,.0f} EUR)"
                          .format(st["n_voisins"], _seuil).replace(",", " "))
                else:
                    print("      verdict            DRAPEAU « voisinage » — {} voisin(s) sur {} ne depasse(nt) pas {:+,.0f} EUR ;"
                          " la strategie est soumise a Jean-Luc : forcage trace ou archive (R-505 ⑩)"
                          .format(len(st["perdants"]), st["n_voisins"], _seuil).replace(",", " "))
                    for _d in st["perdants"]:
                        _q = _d["params"]
                        print("        perdant          TP {} . SL {} . horizon {} : {:+,.0f} EUR"
                              .format("%+.2f%%" % (100 * _q["tp"]) if "tp" in _q else fiche["tp"], "-%.2f%%" % (100 * _q["sl"]) if "sl" in _q else "sans stop",
                                      "%d seances" % int(_q["horizon"]) if "horizon" in _q else "aucune",
                                      _d["net"]).replace(",", " "))
            if _rv["provisoires"]:
                print("      reglages PROVISOIRES, A DECIDER PAR JEAN-LUC : %s (VOISINAGE_DU_JUGE.csv, colonne question)"
                      % ", ".join(_rv["provisoires"]))
            print("      essais             %d joue(s), %d NON INSCRIT(S) : le registre des essais n'existe pas au depot (A-226)"
                  % (st["n_voisins"], st["essais_non_inscrits"]))
        except Exception as ex:
            # UN VOISINAGE QUI N'A PAS PU TOURNER N'EST PAS « NON MESURÉ » (R-734 ; relecteur du 11-11-2026, D1) : rejeu en
            # panne, fichier de réglages absent, racine non transmise. Le rapport continue, puis `juger` lève à la fin :
            # `main` met la fiche EN ÉCHEC et sort en 1. « Aucun voisin » ou « gain moyen nul », eux, restent NON MESURÉ.
            _echec_du_voisinage = "%s : %s" % (type(ex).__name__, ex)
            print("    VOISINAGE            EN ÉCHEC — n'a pas pu tourner : %s" % _echec_du_voisinage)

    try:
        g = J.borne_basse_gain(ops)
        print("    GAIN MOYEN           {:+,.0f} EUR  ·  au pire {:+,.0f} EUR"
              .format(g["gain_moyen"], g["borne_basse_5pct"]).replace(",", " "))
    except Exception as ex:
        print("    GAIN MOYEN           non mesure : %s" % ex)

    try:
        print("    PIRE SERIE           {} pertes d'affilee"
              .format(J.plus_longue_serie_de_pertes(ops)))
        tu = S.calculer_time_underwater(
            [{"date": o["date_signal"], "gain": o["net"]} for o in ops])
        print("    PIRE CREUX           {:+,.0f} EUR  ·  {} jours pour en sortir"
              .format(-abs(tu.get("dd_max_eur", 0)),
                      tu.get("time_underwater_max_jours", "?")).replace(",", " "))
    except Exception as ex:
        print("    CREUX                non mesure : %s" % ex)

    # L'ETALON DE HASARD — un resultat ne vaut que par son ECART au hasard.
    # On lit la PROPORTION de tirages battus, JAMAIS un maximum : comparer a
    # un maximum a fait conclure a tort, le 28/08, que le signal n'apportait
    # rien. Le seuil retenu par la litterature est 90 a 95 %.
    try:
        # LE HASARD TIRE DANS L'UNIVERS DE LA FICHE, JAMAIS DANS TOUT LE PROJET.
        # Defaut trouve le 29/08 par relecture adverse : le juge des stratégies passait les 39
        # valeurs du projet la ou la fiche en declare 9. Le mode « valeur » ne
        # mesurait donc plus « la selection comptait-elle » mais selection PLUS
        # univers — or l'univers est le parametre le plus puissant du systeme,
        # 61 % de reussite dedans contre 40,8 % dehors.
        # MESURE DE L'ECART : le hasard rendait +2 963 EUR avec les 39 valeurs,
        # +22 153 EUR avec les 9 de la fiche. Il paraissait SEPT FOIS ET DEMIE
        # plus mauvais qu'il ne l'est, et le rapport concluait donc dans le sens
        # flatteur. La strategie reste devant, l'ecart reel est bien plus mince.
        univ = valeurs_jouees(fiche, cours, mnemo, lecture)[0]   # la traduction de `jouer` (R-708, 02-12-2026)
        _cal_vente = calendrier_pour_la_vente(cours, lecture, mod_pos)   # R-112 : le calendrier de `jouer` (lot L2)
        _achat = achat_de_la_fiche(fiche)
        if _achat is not None:   # A-1666 : le tirage n'est pas décidé pour un ordre à prix fixé, et cela se DIT
            raise ValueError(MOTIF_PRIX_FIXE_SANS_HASARD)
        for mode, lib in (("valeur", "l'ACTION au hasard"),
                          ("date", "les DATES au hasard")):
            # LE HASARD JOUE AVEC LA MÉCANIQUE DE LA STRATÉGIE ET SA RÈGLE D'ACHAT, SUR SA PÉRIODE (R-708 ; décision de
            # Jean-Luc du 28-10-2026 à 23h03 ; superviseur R-759) : jusque-là il tirait hors de l'indice, sur tout
            # l'historique, avec sa propre copie de l'achat-sortie.
            hz = J.etalon_hasard(ops, cours, univ, tp, sl, h, mod_pos,
                                 mode=mode, n_tirages=120,
                                 entree=lambda v, j: jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture,
                                                                      bareme, seances=_cal_vente,
                                                                      **({} if jeton is None else
                                                                         {"recu": jeton})),
                                 admis=lambda v, j: achat_admis(v, cours[v], j, lecture),
                                 periode=_bornes)
            if hz.get("n_tirages"):
                # UN ETALON SE LIT EN PROPORTION DE TIRAGES BATTUS, jamais sur
                # la seule mediane : le seuil retenu par la litterature est
                # 90 a 95 %. Afficher la mediane seule cache si la strategie
                # bat le 95e centile ou seulement la moitie des tirages.
                _net = sum(o["net"] for o in ops)
                print("    HASARD, {:<20} median {:+,.0f} . 95e {:+,.0f} . max {:+,.0f} EUR"
                      .format(lib, hz["gain_median"], hz["gain_95pct"],
                              hz["gain_max"]).replace(",", " "))
                print("      la strategie rend {:+,.0f} EUR -> {} 95e centile, {} maximum"
                      .format(_net,
                              "au-dessus du" if _net > hz["gain_95pct"] else "sous le",
                              "au-dessus du" if _net > hz["gain_max"] else "sous le")
                      .replace(",", " "))
                # L'EFFECTIF JOUÉ SE DIT (relecture du 28-10-2026) : un tirage qui joue moins d'opérations que la stratégie
                # n'est pas comparable au même gain total.
                print("      operations jouees par tirage : %s a %s, pour %s reelles"
                      % (hz.get("jouees_par_tirage_min"), hz.get("jouees_par_tirage_max"), hz.get("operations_reelles")))
    except Exception as ex:
        print("    HASARD               non mesure : %s" % ex)
    print("    ─────────────────────────────────────────────────────")
    if _echec_du_voisinage:
        raise RuntimeError("le voisinage n'a pas pu tourner (R-734) : %s" % _echec_du_voisinage)


def resumer(ops):
    """Résume une liste d'opérations en quatre chiffres.

    ① RÔLE — Réduire la liste des opérations d'une stratégie aux quatre chiffres
      qui la décrivent : combien d'opérations, quel taux de réussite, quel gain
      total, et comment les sorties se répartissent. C'est ce que le rapport affiche
      en tête de chaque fiche, et ce que le calibrage compare au golden.
    ② CONTEXTE D'APPEL — Quatre appelants, tous dans ce programme.
      · `main`, une fois par fiche jouée.
      · `calibrer`, une fois, sur les opérations de la fiche de calibrage.
      · `_rejouer`, à l'intérieur de `juger`, une fois par variante de réglages.
      · `juger`, indirectement, à travers `_rejouer`.
    ③ ENTRÉE — `ops` : la liste des opérations rendue par `jouer`, chacune portant
      au moins son gain net et son motif de sortie.
    ④ CONDITIONS D'ENTRÉE — Aucune. Une liste vide est une situation prévue.
    ⑤ SORTIE — UNE valeur, et elle a DEUX FORMES. Sur une liste vide, un
      dictionnaire d'UNE seule case, le compte à zéro. Sinon, un dictionnaire de
      CINQ cases : le compte, le taux de réussite arrondi à une décimale, le taux
      exact non arrondi, le gain total arrondi au centime, et le compte des motifs
      de sortie. LES POSITIONS ENCORE OUVERTES À LA FIN DES DONNÉES (motif
      `FIN_DES_DONNEES`, versions sans durée maximale) ENTRENT dans ces cinq cases,
      vendues au dernier cours (A-1154, décision de Jean-Luc du 02-12-2026 à 16h04,
      qui remplace A-1108 ; du 13-11 au 02-12-2026 elles en étaient exclues) : quand
      il y en a, une case de plus, `fin_des_donnees`, redit leur nombre (`n`) et
      leur résultat au dernier cours en euros (`net`, arrondi au centime) ; sans
      elles, la sortie est exactement celle d'avant le 13-11-2026. Exemple réel, mesuré le 20-09-2026 sur la fiche `C5E10-QA-V1` :
      62 opérations, 71,0 % de réussite, +120 046,63 €, et les motifs
      `{'HORIZON': 2, 'SL': 15, 'SL_GAP': 3, 'TP': 33, 'TP_GAP': 9}` — avant le
      28-09-2026 ; depuis que la séance d'achat compte (R-608), 62 opérations,
      66,1 % de réussite, +98 930,83 €.
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ relever les opérations NON TERMINÉES (`MODULE_JUGEMENT.est_non_terminee`, la règle
      unique depuis la réunion I1 du 28-11-2026 : `FIN_DES_DONNEES` ou sortie absente) pour la case à
      part, en les gardant dans les comptes (A-1154) · ① rendre le compte à zéro si la liste
      restante est vide · ② compter les
      opérations dont le gain net est strictement positif · ③ compter les motifs de
      sortie · ④ composer le dictionnaire, avec le taux arrondi ET le taux exact
      côte à côte.
    ⑦ UNITÉ — Le compte est un NOMBRE D'OPÉRATIONS. Le taux de réussite est un
      POURCENT entre 0 et 100. Le gain est en EUROS, arrondi au centime.
    ⑧ POURQUOI — LE TAUX EXACT EST GARDÉ À CÔTÉ DE L'ARRONDI D'AFFICHAGE. Le module
      de jugement écrit qu'un témoin nourri d'un arrondi mesure l'arrondi et non le
      calcul, et le juge des stratégies lui passait justement le taux déjà arrondi à une décimale.
      Mesure : 12 opérations gagnantes sur 21 donnent une borne basse de 36,5462 %
      quand le calcul part du taux exact, et 36,5079 % quand il part de 57,1 %.
      L'écart n'a pas changé le verdict ce jour-là, mais la règle était écrite au
      bon endroit et violée à l'appel — septième fois dans la même journée qu'une
      correction se trouvait juste chez celui qui la porte et absente chez le
      voisin, ce que le BACKLOG consigne sous l'action A-308.
    ⑨ CE QUI CLOCHE —
      ① LES DEUX FORMES DE SORTIE NE PORTENT PAS LES MÊMES CASES, ET RIEN NE LE
      SIGNALE. Sur une liste vide, les cases `wr`, `wr_exact`, `net` et `motifs`
      n'existent pas. `main` s'en protège en testant le compte avant de lire le
      reste, et `_rejouer` en demandant les cases avec une valeur de repli ; un
      appelant qui les lirait directement lèverait une erreur.
      ② UNE OPÉRATION DONT LE GAIN NET EST EXACTEMENT NUL EST COMPTÉE PERDANTE. Le
      test retient le gain strictement positif. Frais payés, un gain exactement nul
      est improbable, mais le choix n'est écrit nulle part.
      ③ LE GAIN TOTAL EST ARRONDI AU CENTIME ALORS QUE LE TAUX GARDE SA FORME
      EXACTE. Le calibrage compare ce gain arrondi à celui du golden : un écart
      inférieur au centime serait invisible. C'est sans effet aujourd'hui, l'écart
      mesuré le 20-09-2026 étant de +31 740,56 €.
    ⑩ EFFET — Aucun : elle ne lit ni n'écrit aucun fichier, ne touche pas au
      réseau, n'affiche rien, et ne modifie pas la liste reçue.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas sur une liste
      d'opérations bien formée. Aucun de ses appels ne termine le programme.
      [sort: non]
    ⑫ DÉFINITIONS
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et
        des actions du projet, où chaque ligne porte un identifiant en `A-`
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige
        de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
      le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
        chiffres de référence ; tout écart à données identiques est une
        régression.
      le module de jugement : `programmes/MODULE_JUGEMENT.py`, qui rend les
        mesures disant si un gain veut dire quelque chose.
      le taux de réussite : la part des opérations qui se sont refermées sur
        un gain, écrite en pourcent
      un saut : l'ouverture d'une séance au-delà du seuil de sortie, de sorte
        que la sortie ne se fait pas au prix prévu mais au prix d'ouverture
      un témoin : un jeu de chiffres dont on connaît d'avance le résultat,
        employé pour prouver qu'un instrument fonctionne avant de s'en
        servir
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    # LES POSITIONS ENCORE OUVERTES À LA FIN DES DONNÉES : du 13-11 au 02-12-2026 mises à part (décision de Jean-Luc du
    # 12-11-2026 à 09h18, puis A-1108) ; DEPUIS A-1154 (02-12-2026, 16h04) COMPTÉES au dernier cours et redites dans une
    # case à elles. Sans elles, la sortie est identique à celle d'avant (le golden, à durée chiffrée, n'en a aucune).
    # LA RÈGLE « NON TERMINÉE » EST UNIQUE (réunion I1 du 28-11-2026, contradiction C1 de la relecture V2, R-708) :
    # `MODULE_JUGEMENT.est_non_terminee` (motif FIN_DES_DONNEES ou sortie absente), chargé voisin de ce fichier.
    import importlib
    _ici = os.path.dirname(os.path.abspath(__file__))
    if _ici not in sys.path:
        sys.path.insert(0, _ici)
    _non_terminee = importlib.import_module("MODULE_JUGEMENT").est_non_terminee
    # A-1154 (02-12-2026, 16h04, remplace A-1108) : les positions NON TERMINÉES sont COMPTÉES au dernier cours dans
    # le compte, la réussite, le total et les motifs ; la case à part dit seulement leur nombre et leur résultat.
    ops, _a_part = importlib.import_module("MODULE_JUGEMENT").mettre_a_part_les_non_terminees(ops)
    ouvertes = [o for o in ops if _non_terminee(o)]
    a_part = ({"fin_des_donnees": {"n": len(ouvertes), "net": round(sum(o["net"] for o in ouvertes), 2)}}
              if ouvertes else {})
    if not ops:
        return dict({"n": 0}, **a_part)
    g = sum(1 for o in ops if o["net"] > 0)
    motifs = {}
    for o in ops:
        motifs[o["motif"]] = motifs.get(o["motif"], 0) + 1
    # ON GARDE LE TAUX EXACT A COTE DE L'ARRONDI D'AFFICHAGE.
    # Le module de jugement ecrit « un temoin nourri d'un arrondi mesure
    # l'arrondi, pas le calcul » — et le juge des stratégies lui passait justement « wr »,
    # deja arrondi a une decimale. Mesure : 12/21 exact donne une borne basse de
    # 36,5462 %, l'arrondi 57,1 % donne 36,5079 %. Sans effet sur ce verdict,
    # mais la regle est ecrite au bon endroit et violee a l'appel — septieme
    # fois dans la journee qu'une correction est juste chez celui qui la porte
    # et absente chez le voisin (A-308).
    # LE GAIN GLISSEMENT PAYÉ (A-1068, lot W2e) : rendu À CÔTÉ de `net`, jamais à sa place, et seulement quand chaque
    # opération le porte (celles de `jouer` depuis le 27-11-2026) ; sans lui, la sortie est celle d'avant.
    _gl = ({"glissement": round(sum(o["glissement"] for o in ops), 2),
            "net_glissement_paye": round(sum(o["net_glissement_paye"] for o in ops), 2)}
           if all("net_glissement_paye" in o for o in ops) else {})
    # LA SENSIBILITÉ DU GLISSEMENT (lot W2e-FIX) : la somme, combinaison par combinaison, quand chaque opération la porte.
    if _gl and all("glissement_sensibilite" in o for o in ops):
        _gl["glissement_sensibilite"] = {k: round(sum(o["glissement_sensibilite"][k] for o in ops), 2)
                                         for k in sorted(ops[0]["glissement_sensibilite"])}
    return {"n": len(ops), "wr": round(100.0 * g / len(ops), 1),
            "wr_exact": 100.0 * g / len(ops),
            "net": round(sum(o["net"] for o in ops), 2),
            "motifs": dict(sorted(motifs.items())), **a_part, **_gl}


# LE SIGNAL DU CALIBRAGE (A-542, 30-10-2026) : le calibrage rejoue la stratégie de référence du golden, C5-ETENDU-10,
# et le golden nomme lui-même le module qui l'a produit (`meta.module`). Ce n'est PAS un repli pour les fiches : seule
# la fiche de calibrage, construite par `calibrer`, porte ces trois valeurs, et elles passent par `signal_de_la_fiche`
# comme toute fiche. `calibrer` refuse si le module nommé ici n'est pas celui que le golden déclare.
SIGNAL_DU_CALIBRAGE = {"module_signal": "programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py",
                       "fonction_signal": "signaux_c5etendu10", "reglages_signal": ""}


def module_des_positions_du_calibrage(f_pos, etalonnage, mod_pos):
    """Rend le module des positions que le CALIBRAGE emploie, et la ligne qui l'annonce.

    ① RÔLE — Que le calibrage lise le barème des frais, la liste des valeurs taxées et la table des dividendes dans le
      dossier d'étalonnage désigné quand il les porte, sans que le jugement des fiches les y lise jamais.
    ② CONTEXTE D'APPEL — `main`, une fois, juste avant `calibrer`.
    ③ ENTRÉE — `f_pos` : le chemin de programmes/MODULE_POSITIONS.py · `etalonnage` : le dossier d'étalonnage désigné
      (`CONTRATS_DES_FICHIERS.dossier_d_etalonnage`), ou None · `mod_pos` : le module déjà chargé pour les fiches.
    ④ CONDITIONS D'ENTRÉE — `f_pos` se charge (`charger_module`).
    ⑤ SORTIE — DEUX valeurs : le module (`mod_pos` lui-même si `etalonnage` est None ou ne porte aucun tableau du
      module ; sinon une INSTANCE À PART) et la ligne d'annonce (texte vide si rien ne change).
      [rend: 2]
    ⑥ TRAITEMENT — ① sans étalon : (`mod_pos`, "") · ② lister les fichiers de `<étalon>/donnees` · ③ aucun : (`mod_pos`,
      une ligne qui dit que les tableaux se lisent sous la racine) · ④ sinon : charger une SECONDE instance de
      MODULE_POSITIONS sous un autre nom (son propre `_CACHE`), y poser `DOSSIER_DES_DONNEES_DU_CALIBRAGE` =
      `<étalon>/donnees`, et annoncer le dossier et ses fichiers.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 13h22 (« 1 » après « Que ferait un expert ? », BACKLOG A-1472) :
      un DOSSIER D'ÉTALONNAGE non tronqué, réservé au seul calibrage du juge, « avec explication autoportante totale ».
      Cause MESURÉE le 13-12-2026 : passage GitHub RepABT0 de 03h50 (branche travail-pa2-v2, pointe 996f13862), les 47
      tranches de la répétition à blanc s'arrêtent sur « CALIBRAGE PAR LE JUGE SEUL : ÉCHEC ». Rejoué dans une copie
      arrêtée au 2018-05-14 : le juge lève « FraisNonChiffrables : donnees/VALEURS_TTF.csv ne porte aucune liste pour
      2024 » ; ce fichier rendu, « sorties : 97/100 identiques » (dividendes 2024-2026 retirés) ; les deux rendus :
      « OK, l'instrument est calibre ». Et, mesuré par le crochet d'audit le même jour, avec l'étalon désigné le module
      lisait encore ces tableaux SOUS LA RACINE : l'étalon A-952 ne couvrait que le golden, son témoin, le tableau des
      100 trades et le référentiel. Une instance à part, et non la même : le jugement des fiches doit continuer à lire
      le monde de la racine (dans la répétition, le monde arrêté).
    ⑨ CE QUI CLOCHE — ① Un tableau absent de l'étalon se lit sous la racine (repli voulu pour les étalons A-952 qui ne
      portent que le golden) : l'annonce nomme ceux qui y sont, le reste se déduit. ② Les deux instances ne partagent pas
      leur `_CACHE` : chaque tableau est lu une fois de plus. ③ Une fonction du juge qui importerait MODULE_POSITIONS par
      son nom, au lieu de recevoir le module, lirait la racine : aucune dans `calibrer` au 13-12-2026 (le calibrage passe
      avec l'étalon, mesuré).
    ⑩ EFFET — Charge un module (exécute son code de chargement) ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main ; lève ce que `charger_module` lève. Aucun appel ne peut ne pas revenir.
      [sort: non]
    """
    if etalonnage is None:
        return mod_pos, ""
    d = os.path.join(etalonnage, "donnees")
    portes = sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f))) if os.path.isdir(d) else []
    if not portes:
        return mod_pos, ("  tableaux du module des positions du calibrage : sous la racine (l'etalon %s n'a pas de "
                         "donnees/)" % etalonnage)
    instance = charger_module(f_pos, "pos_du_calibrage")
    instance.DOSSIER_DES_DONNEES_DU_CALIBRAGE = d
    return instance, ("  tableaux du module des positions du calibrage (A-1472) : lus d'abord dans %s, qui porte : %s"
                      % (d, ", ".join(portes)))


def calibrer(cours, mnemo, base, mod_positions, golden, f_cours=None, table=None):
    """Calibre l'INSTRUMENT, pas la strategie : une strategie neuve n'a aucun
    chiffre de reference. LE NET N'EST PAS EXIGE — le golden a ete produit avec
    la mecanique de sortie theorique, le juge des stratégies emploie la mecanique reelle, et
    l'ecart mesure vaut plus 12 501 euros (A-290). C'est un changement DELIBERE
    de definition, que R-701 autorise expressement, pas une regression.

    ① RÔLE — Vérifier que le juge des stratégies retrouve un résultat déjà connu avant de juger
      quoi que ce soit. Si l'instrument ne retrouve pas ce qu'il a mesuré la
      dernière fois, rien de ce qu'il mesurera aujourd'hui ne vaut, et le programme
      s'arrête.
    ② CONTEXTE D'APPEL — `main`, une seule fois, après la porte 0 et avant de juger
      la moindre fiche, et seulement si un fichier de chiffres figés a été trouvé.
      Jamais appelée ailleurs.
    ③ ENTRÉE — `cours` : les séries par valeur sur lesquelles rejouer · `mnemo` :
      la table des codes courts · `base` : la racine du dépôt, où `signal_de_la_fiche` trouve
      le module de signal nommé par `SIGNAL_DU_CALIBRAGE` (avant le 30-10-2026 : le module de
      signal lui-même, chargé par `main` sous le motif « MODULE_C5_ETENDU_10 ») · `mod_positions` :
      le module de positions · `golden` : le contenu du fichier de chiffres figés,
      déjà lu · `f_cours` : le chemin du fichier de cours employé, pour en vérifier
      l'empreinte, `None` si l'appelant n'en donne pas. Mesuré le 20-09-2026,
      `main` passe le témoin du golden quand son empreinte est conforme, et le
      fichier de cours vivant sinon. `table` (depuis le 28-09-2026) : le chemin du
      tableau de référence des 100 trades, que `main` passe quand il calibre sur le
      témoin du golden, `None` sinon.
    ④ CONDITIONS D'ENTRÉE — Le golden doit porter une entrée `C5-ETENDU-10` avec
      sa comptabilité « jetons illimités », et le PREMIER MOT de son `meta.module`
      doit être ÉGAL au nom du fichier nommé par `SIGNAL_DU_CALIBRAGE` (le golden
      porte « MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py (inchange) » ; un chemin
      « programmes/MODULE_… » y ferait échouer le calibrage, ⑨ consigné). Ce module doit exposer la
      liste de valeurs `C5E10_UNIVERS` et la fonction `signaux_c5etendu10`. Les
      cours doivent couvrir la période de référence.
    ⑤ SORTIE — DEUX valeurs : un oui-ou-non qui dit si l'instrument est calibré, et
      la liste des lignes à afficher. Le oui-ou-non porte sur le nombre d'opérations
      retrouvé et, quand le tableau de référence est donné, sur chaque sortie
      (famille et date) comparée à ce tableau.
      [rend: 2]
    ⑥ TRAITEMENT — ① refuser si le golden ne porte aucun chiffre de référence ·
      ② comparer le nombre de lignes et l'empreinte du fichier de cours à ceux que
      le golden déclare, et le DIRE sans bloquer · ③ prendre la date de fin déclarée
      par le golden · ④ composer une fiche de calibrage et la faire passer par la
      porte 0 · ⑤ rejouer cette fiche sur la période qu'elle déclare · ⑥ comparer le
      nombre d'opérations au chiffre figé, et afficher le taux de réussite et le
      gain à titre d'information · ⑦ si le tableau de référence est donné,
      comparer chaque sortie, famille et date, trade par trade, et l'exiger.
    ⑦ UNITÉ — Le nombre d'opérations est un COMPTE, exigé au signal près. Le taux
      de réussite est un POURCENT, le gain en EUROS. Les empreintes sont des nombres
      hexadécimaux de 16 caractères. Les lignes du fichier de cours se comptent en
      LIGNES DE TEXTE.
    ⑧ POURQUOI — LE NOMBRE D'OPÉRATIONS ET CHAQUE SORTIE SONT EXIGÉS ; le gain ne
      l'est pas. Depuis le 28-09-2026 (défaut 4 de A-491), chaque sortie se compare
      au tableau de référence des 100 trades, famille et date : le compte seul était
      juste alors que le juge des stratégies ne testait pas la séance d'achat — 91 dates de sortie
      sur 100, 97 familles. Après la réparation : 100 sur 100, et le taux de
      réussite retrouve celui du golden, 61,0 %. Le gain ne peut pas être exigé : le golden a été produit avec la mécanique de
      sortie théorique, et le juge des stratégies emploie la mécanique réelle du module de
      positions, et un autre tarif de frais. Avant le 28-09-2026, trois opérations
      que le tableau compte perdantes étaient gagnantes chez le juge des stratégies (Bouygues et Eiffage
      du 30-04-2026, Renault du 20-05-2026) : elles venaient du défaut 4, pas d'un
      saut d'ouverture, et il n'y en a plus aucune (relecteur du Chat). Ce qui est
      calibré ici, c'est la DÉTECTION DES SIGNAUX ET CHAQUE SORTIE, famille et date.
      LE CALIBRAGE SE FAIT SUR LE PÉRIMÈTRE EXACT DU GOLDEN. Sans cette borne, les
      cours du jour ajoutent des signaux postérieurs à la fenêtre de référence et le
      calibrage échoue à tort : constaté le 26-08-2026, 103 opérations au lieu de
      100, trois signaux nés après le 2026-07-10.
      LA FICHE DE CALIBRAGE PASSE PAR LA PORTE 0, COMME TOUTES LES AUTRES. Elle
      était construite en dur sans période et bornait son périmètre par un autre
      chemin : l'exigence vivait à deux endroits sous deux formes, sans que rien ne
      garantisse qu'elles disent la même chose. Le calibrage prouve désormais la
      porte au lieu de la contourner.
      ET LA PÉRIODE JOUÉE EST CELLE QUI A ÉTÉ DÉCLARÉE. La borne basse ouverte
      vivait à deux endroits ; un seul avait été corrigé, et l'appel gardait la
      borne écrite en dur. Les deux disaient la même chose par accident, mais elles
      ne venaient pas du même endroit, et le calibrage serait passé si elles avaient
      divergé.
    ⑨ CE QUI CLOCHE —
      ① LES TROIS SEUILS DE LA STRATÉGIE DE RÉFÉRENCE SONT ÉCRITS DANS LE CODE DU
      JUGE DES STRATÉGIES. La fiche de calibrage porte `+4.0%`, `-2.5%` et `20` en clair. Les mêmes
      trois chiffres sont écrits au REGISTRE sous la règle R-201 : « TP +4 % ·
      SL −2,5 % · 20 séances ». Mesuré le 20-09-2026, le registre des stratégies
      `donnees/cac40_strategies.csv` ne porte AUCUNE ligne d'identifiant
      `C5-ETENDU-10` : ces seuils ne peuvent donc pas être lus dans le fichier
      d'état civil, et ils sont recopiés ici. Un chiffre qui existe ailleurs ne se
      recopie pas (R-708) : le jour où la règle R-201 changera, le calibrage
      continuera d'exiger les anciens seuils, et il passera au vert sur une
      stratégie qui n'existe plus.
      ② L'UNIVERS DE LA FICHE DE CALIBRAGE VIENT DU CODE DU MODULE DE SIGNAL. Il est
      lu dans la liste `C5E10_UNIVERS`, écrite ligne 188 de
      `programmes/MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py` : dix sociétés,
      exactement celles que la règle R-201 énumère. Deux écritures de la même liste,
      l'une au REGISTRE et l'autre dans le code, sans que rien ne les confronte.
      ③ LE COMPTAGE DES LIGNES DU FICHIER DE COURS INCLUT L'EN-TÊTE, ET LE GOLDEN
      NON. Mesuré le 20-09-2026 sur le témoin déposé : le fichier porte
      25 112 sauts de ligne et 25 111 lignes de données, le golden déclare
      25 111 lignes, et l'empreinte calculée vaut `e472c09da5679ec3`, exactement
      celle que le golden déclare. La sortie réelle du juge des stratégies est pourtant :
      « ATTENTION - LES DONNEES ONT CHANGE depuis le golden : 25112 lignes contre
      25111, empreinte e472c09da5679ec3 contre e472c09da5679ec3. » L'alerte se
      déclenche à chaque passage, sur les données exactes de la référence, et elle
      affiche deux empreintes identiques à l'appui d'un changement. Une alerte
      permanente apprend à ne plus regarder.
      ④ LE CALCUL D'EMPREINTE EST REFAIT À LA MAIN ALORS QUE LA FONCTION EXISTE. La
      fonction `empreinte` de ce même fichier fait exactement cela ; ce passage
      réimporte la bibliothèque et refait le calcul. Relevé le 20-09-2026 :
      `hexdigest()[:16]` apparaît 3 fois dans le fichier, l'appel `empreinte(`
      seulement 2.
      ⑤ (RÉPARÉ LE 30-10-2026, A-542) Le nom de la fonction de signal était écrit ici,
      réécrit dans `main` et dans `programmes/JUGER_SUR_8_CRITERES.py`. Il n'est plus
      écrit qu'ici, dans `SIGNAL_DU_CALIBRAGE`, pour la seule fiche de calibrage, et
      confronté au module que le golden déclare. Restent deux écritures du NOM DU
      FICHIER du module, celle-ci et `meta.module` du golden : c'est voulu, la seconde
      contrôle la première.
      ⑥ LA DATE DE FIN A UNE VALEUR DE REPLI ÉCRITE EN DUR, `2026-07-10`, employée
      si le golden ne déclare pas la sienne. Un golden muet ferait donc calibrer sur
      une fenêtre choisie ailleurs que dans le golden, sans qu'un mot ne soit dit.
      ⑦ L'ÉCHEC DE LECTURE DU FICHIER DE COURS EST RATTRAPÉ ET RÉDUIT À UNE LIGNE
      « donnees du golden non verifiables », sans bloquer. Le calibrage continue
      alors sans savoir sur quelles données il porte.
    ⑩ EFFET — LIT le fichier de cours en entier pour en calculer l'empreinte. N'écrit
      aucun fichier, ne touche pas au réseau, n'affiche rien elle-même : elle rend
      des lignes que `main` affiche. Elle APPELLE `jouer`, donc le module de signal
      et le module de positions.
    ⑪ TERMINAISON — Rend la main dans le cas normal, avec le verdict et les lignes.
      PEUT LEVER si `porte_0` rend deux valeurs au lieu de trois, ce qui
      arriverait si la période composée ici devenait illisible. Un signal
      introuvable rend un refus (faux et une ligne), il ne lève pas. Et un de ses appels peut ne pas
      revenir : `jouer` appelle du code tiers dont le temps n'est pas borné.
      [sort: non]
    ⑫ DÉFINITIONS
      jetons illimités : la seconde comptabilité, où toute position s'ouvre
        sans limite ; elle ne correspond à aucun portefeuille réel.
      l'empreinte : le nombre SHA-256 calculé sur le contenu d'un fichier ;
        deux fichiers de même empreinte ont le même contenu
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      la borne basse : la valeur en dessous de laquelle ne tombe qu'un tirage
        sur vingt
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      le backtest : le rejeu d'une stratégie sur des cours passés, pour
        estimer ce qu'elle aurait donné
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige
        de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
      le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
        chiffres de référence ; tout écart à données identiques est une
        régression.
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le SL : la perte acceptée qui ferme la position, une fraction du prix
        d'entrée — 0,025 vaut −2,5 %.
      le taux de réussite : la part des opérations qui se sont refermées sur
        un gain, écrite en pourcent
      le TP : l'objectif de gain qui ferme la position, une fraction du prix
        d'entrée — 0,040 vaut +4 %.
      le témoin du golden : la copie conservée des cours qui ont produit
        les chiffres figés,
        `temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv`.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      une fenêtre : un morceau de la période, jugé séparément des autres
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    
      C5-ETENDU-10 : le nom de la stratégie vivante ; ses seuils et son horizon sont lus dans `donnees/cac40_strategies.csv`.
      la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
"""
    ref = golden.get("C5-ETENDU-10", {}).get("jetons_illimites", {})
    if not ref:
        return False, ["    aucun chiffre de reference"]
    # LES DONNEES SONT-ELLES ENCORE CELLES QUI ONT PRODUIT LA REFERENCE ?
    # Defaut trouve le 29/08 : le golden declare le nombre de lignes et
    # l'empreinte du fichier de cours d'epoque, et le juge des stratégies ne lisait NI l'un NI
    # l'autre. Il pouvait donc annoncer « instrument calibre » sur des donnees
    # differentes de celles qui ont produit la reference — mesure : le golden
    # porte 25 111 lignes, les cours d'aujourd'hui en portent 25 117, les six
    # du trou d'octobre repare le 25/08. On ne BLOQUE pas, car ces six lignes
    # sont une correction voulue ; on le DIT, pour qu'aucun ecart de resultat
    # ne soit attribue au calcul alors qu'il vient des donnees.
    prealables = []
    _meta = golden.get("meta", {}) or {}
    if f_cours and _meta.get("nb_lignes_csv"):
        try:
            import hashlib
            _oct = open(f_cours, "rb").read()
            _n = _oct.count(b"\n") + (0 if _oct.endswith(b"\n") else 1)
            _h = hashlib.sha256(_oct).hexdigest()[:16]
            if _n != _meta["nb_lignes_csv"] or _h != _meta.get("hash_donnees_sha256_16"):
                prealables.append(
                    f"    ATTENTION - LES DONNEES ONT CHANGE depuis le golden : "
                    f"{_n} lignes contre {_meta['nb_lignes_csv']}, empreinte "
                    f"{_h} contre {_meta.get('hash_donnees_sha256_16')}. "
                    f"Tout ecart de resultat peut venir des DONNEES, pas du calcul.")
            else:
                prealables.append("    donnees identiques a celles du golden")
        except OSError:
            prealables.append("    donnees du golden non verifiables")
    # LE CALIBRAGE SE FAIT SUR LE PERIMETRE EXACT DU GOLDEN. Sans cette borne,
    # les cours du jour ajoutent des signaux posterieurs a la fenetre de
    # reference et le calibrage echoue a tort — constate le 26/08 : 103
    # operations au lieu de 100, trois signaux nes apres le 10-07-2026.
    fin = (golden.get("meta", {}) or {}).get("periode_fin") or "2026-07-10"
    # LA FICHE DE CALIBRAGE PASSE PAR LA PORTE 0, COMME TOUTES LES AUTRES.
    # Elle etait construite en dur SANS periode, et bornait son perimetre par un
    # autre chemin. L'exigence vivait donc a deux endroits sous deux formes, sans
    # que rien ne garantisse qu'elles disent la meme chose : la structure exacte
    # d'A-308, la regle juste chez celui qui la porte et absente chez le voisin.
    # Le calibrage PROUVE desormais la porte au lieu de la contourner.
    # LE MODULE DU CALIBRAGE EST CELUI QUE LE GOLDEN DÉCLARE (A-542, 30-10-2026), et il passe par la lecture unique.
    # (Le chemin se lit sur le signal rendu, jamais dans le dictionnaire : les colonnes du signal ne se lisent que dans
    # `manques_du_signal` et `signal_de_la_fiche`, ce que l'épreuve du signal nommé vérifie.)
    try:
        _sig_cal = signal_de_la_fiche(base, dict(SIGNAL_DU_CALIBRAGE, id="calibrage"))
    except ValueError as _e:
        return False, ["    " + str(_e)]
    _mod_golden = str((golden.get("meta", {}) or {}).get("module") or "").split(" ")[0]
    _mod_cal = os.path.basename(_sig_cal.chemin)
    if _mod_golden != _mod_cal:
        return False, ["    le golden declare le module %r, le calibrage nomme %r : rien n'est calibre"
                       % (_mod_golden or "(aucun)", _mod_cal)]
    fiche = {"tp": "+4.0%", "sl": "-2.5%", "horizon": "20",
             # C5 achète à l'ouverture du lendemain et ne lit que les cours (points 5 et 9, 31-10-2026)
             "entree": "Open J+1", "donnees_demandees": "cours",
             "univers": ",".join(getattr(_sig_cal.module, "C5E10_UNIVERS", [])),
             "indicateurs": "calibrage",
             # UNE BORNE OUVERTE S'ECRIT AVEC UNE VRAIE DATE. « 0000-00-00 »
             # n'existe pas dans le calendrier, et la porte 0 le refuse depuis
             # qu'elle valide les dates — elle a raison. On prend donc la
             # premiere seance de l'historique, qui est la vraie borne basse.
             "periode": (min(min(b["date"] for b in s) for s in cours.values())
                         + " -> " + fin)}
    fiche.update(SIGNAL_DU_CALIBRAGE)
    _ok0, _manq0, _bornes0 = porte_0(fiche)
    if not _ok0:
        return False, ["    la fiche de calibrage elle-meme est refusee a la "
                       "porte 0 : " + ", ".join(_manq0)]
    # LE CALIBRAGE JOUE LA PERIODE QU'IL A DECLAREE, PAS UNE AUTRE.
    # « 0000-00-00 » vivait a DEUX endroits ; un seul a ete corrige, et l'appel
    # gardait la borne en dur. Les deux disaient la meme chose par accident —
    # toute date reelle est superieure a « 0000-00-00 » — mais la periode
    # DECLAREE et la periode JOUEE ne venaient pas du meme endroit, et le
    # calibrage serait passe si elles avaient diverge. C'est le motif que la
    # correction precedente venait d'eliminer entre la porte et le jugement,
    # reste en place a l'etage du dessous. Une seule source, du controle au
    # calcul, dans les deux chemins.
    # LE BARÈME JOUÉ ET LE BARÈME AFFICHÉ SONT LA MÊME VARIABLE (superviseur R-759, tour 3, 29-10-2026) : le texte
    # disait « ici le bareme reel » alors que `jouer`, appelé sans barème, prend le barème des verdicts
    # (REEL depuis la décision de Jean-Luc du 29-10-2026 à 19h16, HIST_COURTAGE_SANS_TTF avant) — une réparation (D2)
    # avait rendu la phrase fausse.
    _bareme_cal = bareme_des_verdicts(None, mod_positions)
    # REGARD UNIQUE (R-505 ③) : le calibrage ne passe aucun reçu — refus dans la fenêtre (J3 en attente de Jean-Luc :
    # un calibrage compte-t-il comme regard ?).
    ops, _ = jouer(fiche, cours, mnemo, _sig_cal, mod_positions,
                   periode=_bornes0, bareme=_bareme_cal)
    r = resumer(ops)
    lignes, ok = list(prealables), True
    lignes.append("    perimetre : jusqu'au " + fin + " (borne du golden)")
    # SEUL LE NOMBRE D'OPERATIONS EST EXIGE, et il l'est au signal pres.
    # Le TAUX DE REUSSITE et le NET ne peuvent PAS etre exiges : le golden a
    # ete produit avec la mecanique de sortie theorique, le juge des stratégies emploie la
    # mecanique reelle. Trois operations que le backtest compte perdantes
    # deviennent gagnantes en sortie reelle, la seance ouvrant au-dessus de
    # l'objectif avant que le stop ne soit touche (A-289, A-290).
    # Ce qui est calibre ici, c'est la DETECTION DES SIGNAUX — le seul point
    # ou les deux mecaniques doivent coincider.
    e = abs(r.get("n", 0) - ref.get("n", 0))
    ok = (e == 0)
    lignes.append("    n   : obtenu %s . attendu %s . %s   <- EXIGE"
                  % (r.get("n"), ref.get("n"), "OK" if ok else "ECHEC"))
    lignes.append("    wr  : obtenu %s . golden %s . ecart %+.1f point(s) "
                  "(attendu : mecanique reelle)"
                  % (r.get("wr"), ref.get("wr"), r.get("wr") - ref.get("wr")))
    lignes.append("    net : obtenu {:+,.2f} . golden {:+,.2f} . ecart {:+,.2f} "
                  "(mecanique reelle) — le prix reel aux sauts d'ouverture (A-290) et "
                  "le bareme de frais (ici le bareme {}, A-550 ; forfait de 300 EUR au golden) ; "
                  "les sorties, elles, se comparent une a une ci-dessous.".replace("%%", "%").format(
                      r.get("net"), ref.get("net"), r.get("net") - ref.get("net"), _bareme_cal))
    # CHAQUE SORTIE SE COMPARE AU TABLEAU DE REFERENCE, TRADE PAR TRADE (defaut 4 de
    # A-491, 28-09-2026) : la famille (objectif, vente forcee, echeance) et la DATE.
    # C'est ce qui aurait vu le defaut 4 : le juge des stratégies ne testait pas la seance d'achat,
    # et 9 des 100 sorties de reference tombent ce jour-la. Le compte (n) etait juste,
    # les sorties non : 91 dates sur 100 seulement. EXIGE.
    if table:
        _ref = {}
        with open(table, encoding="utf-8-sig", newline="") as _fh:
            for _r in csv.DictReader(_fh, delimiter=";"):
                _ref[(cle_valeur(_r["valeur"]), _r["date_signal"])] = _r
        _fam = lambda m: (m or "").split("_")[0]
        _ecarts = []
        for _o in ops:
            _r = _ref.get((cle_valeur(_o["valeur"]), _o["date_signal"]))
            if _r is None or _fam(_o["motif"]) != _fam(_r["motif"]) or _o.get("date_sortie") != _r["date_sortie"]:
                _ecarts.append("%s %s : juge des stratégies %s %s, reference %s %s" % (
                    _o["valeur"], _o["date_signal"], _o["motif"], _o.get("date_sortie"),
                    _r["motif"] if _r else "-", _r["date_sortie"] if _r else "-"))
        _ok_t = not _ecarts and len(_ref) == len(ops)
        lignes.append("    sorties : %d/%d identiques au tableau de reference (famille et date) . %s"
                      "   <- EXIGE (R-608)" % (len(ops) - len(_ecarts), len(_ref), "OK" if _ok_t else "ECHEC"))
        for _e in _ecarts[:5]:
            lignes.append("      " + _e)
        ok = ok and _ok_t
    return ok, lignes


def main():
    """Déroule le rapport du juge des stratégies, du relevé des fichiers au dernier jugement.

    ① RÔLE — Enchaîner, dans l'ordre et sans que personne n'ait à s'en souvenir,
      les huit gestes qui font le rapport du juge des stratégies : relever les fichiers, alerter
      sur ce qui est ambigu, charger, trier les fiches, refuser les incomplètes,
      prouver que l'instrument retrouve un résultat connu, jouer, juger. C'est le
      seul point d'entrée du programme quand il est lancé à la main.
    ② CONTEXTE D'APPEL — Le lancement du programme, et lui seul. Sa valeur de
      retour est passée directement à la sortie du processus. Elle n'est jamais
      appelée depuis un autre programme : les trois programmes qui importent le juge des stratégies
      n'en prennent que des fonctions.
    ③ ENTRÉE — Aucun paramètre. Tout arrive par la ligne de commande : le premier
      argument est le dossier racine, `/mnt/project` s'il est absent ; le second est
      l'identifiant d'une seule fiche à juger, toutes les fiches recevables étant
      jouées s'il est absent.
      Option « --essai-sans-regard » (A-863, 16-11-2026) : un ESSAI DÉCLARÉ, sans regard
      unique consommé ; chaque ligne écrite commence par « ESSAI — NI RÉSULTAT NI SÉLECTION » ;
      refus en 2 si la racine porte .git, sans fiche visée, ou si la fiche visée n'est
      identique à aucune fiche de CONTRATS.FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE (`jeton_d_essai`).
      Option « --partie-de-reglage=<dernière séance lue>,<fin jouée> » (CONTRATS.OPTION_DE_LA_PARTIE_DE_REGLAGE,
      27-11-2026, lot L1-CORR, A-1078) : passée par JOUER_LES_VERSIONS pour son calibrage ; une fiche visée exigée ;
      la lecture doit rester dans les 70 % moins la bande de la fiche (`lecture_permise_pour_regler`, sinon la fiche
      est EN ÉCHEC, code 1) ; les cours sont coupés à la dernière séance lue, la fiche jouée jusqu'à la fin donnée,
      avec un jeton de réglage dans la fenêtre du regard unique (`jeton_de_reglage`, hors essai), et `juger` N'EST PAS
      appelé : rien de la bande ni des 30 % n'est lu ni affiché. Le calibrage sur le golden est inchangé.
      Variable d'environnement ETALONNAGE_DU_DEPOT (A-952, 20-11-2026) : absente, le golden, son témoin, le
      tableau des 100 trades et le référentiel du calibrage se cherchent sous la racine (le circuit) ; posée, dans
      le dossier qu'elle désigne (`CONTRATS_DES_FICHIERS.dossier_d_etalonnage`), annoncé ; désignant un dossier
      absent, ou vide : arrêt en 1, rien n'est jugé. Exemple : l'épreuve de bout en bout désigne un dossier qui
      porte les copies du golden du 01-08-2026, de son témoin (cours 2024-01-02 → 2026-07-10) et du tableau.
    ④ CONDITIONS D'ENTRÉE — Trois fichiers doivent exister sous la racine : le
      registre des stratégies, les cours et le module de positions. Depuis le
      30-10-2026 (A-542), le module de signal n'est plus cherché ici : chaque fiche
      nomme le sien, et une fiche dont le module est introuvable est refusée à la
      porte 0, sans arrêter les autres. Une fiche qui passe la porte 0 mais dont le
      JEU ou le JUGEMENT lève (par exemple un réglage de mauvaise valeur, graine
      « 7 » en texte) est mise « EN ÉCHEC », ce qui n'est pas un refus, et les
      fiches suivantes sont jugées (superviseur R-759 du 31-10-2026). Les cours sont ceux du fichier maître, `donnees/cours_maitre.csv` :
      s'il manque, le juge des stratégies s'arrête (A-442). Le référentiel des valeurs, le golden,
      le module de jugement et le module de statistiques peuvent manquer ; le
      rapport est alors plus pauvre, et il le dit pour le module de jugement.
    ⑤ SORTIE — UNE valeur : un entier passé à la sortie du processus. 0 quand le
      rapport est allé au bout, et 0 aussi quand aucune fiche n'était recevable,
      ce qui n'est pas un échec mais la porte 0 qui fait son travail. 1 quand un
      fichier indispensable manque, 1 quand le calibrage échoue, et 1 quand une
      fiche au moins est « EN ÉCHEC » : un contrôle qui n'a pas pu tourner ne rend
      pas 0 (R-734). 2 quand un essai déclaré (« --essai-sans-regard ») est refusé.
      [rend: 1]
    ⑥ TRAITEMENT — ① afficher la version et l'heure de Paris · ② relever les sept
      fichiers par leur nom réel · ③ alerter si l'un des trois noms surveillés
      répond sous plusieurs graphies · ④ afficher chaque fichier avec son empreinte
      · ⑤ désigner le fichier maître des cours par `fichiers_de_cours`, et
      s'arrêter s'il manque · ⑥ s'arrêter si un fichier indispensable manque · ⑦ charger les cours,
      la table des mnémoniques et les trois modules (positions, jugement,
      statistiques) · ⑧ lire le registre des
      stratégies par `fiches_du_registre` du contrat — une fiche par identifiant,
      sa DERNIÈRE ligne (n°83, depuis le 05-11-2026) — et n'y garder que les
      fiches à l'état LABO ou QA · ⑧bis pour une fiche MARQUÉE (A-921), poser sur
      elle le réglage « quand jouer » lu dans la combinatoire de sa chaîne
      (`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`, A-1163 ①, 02-12-2026) et le
      dire ; illisible ou en conflit → la fiche visée arrête tout (2), une autre
      est EN ÉCHEC ; chaîne absente → rien n'est posé, la porte refuse ;
      à la ligne du signal, une fiche « quand jouer » autre que « toujours » dit son
      réglage et le nombre d'opérations jouées · ⑨ passer chaque
      fiche restante par la porte 0, puis lire le signal qu'elle nomme
      (`signal_de_la_fiche`, A-542) et la refuser s'il est introuvable, et afficher
      le verdict ligne à ligne ·
      ⑩ calibrer l'instrument sur le témoin du golden si son empreinte est conforme,
      sur le fichier vivant sinon, et s'arrêter si le calibrage échoue · ⑪ pour
      chaque fiche recevable, afficher ses réglages et son signal, la jouer avec CE
      signal, la résumer, compter
      ses sorties sur saut, puis appeler le jugement ; une fiche dont le jeu ou le
      jugement lève (`SystemExit` compris) est mise « EN ÉCHEC » et la suivante est
      jugée ; depuis le 31-10-2026, une fiche dont le signal est refusé au jeu
      (`SignalRefuse` : sortie mal formée) est dite « REFUSÉE
      AU JEU », ce qui n'est pas une panne et ne change pas le code ; et chaque
      fiche jouée affiche, sous la ligne de son signal, « filtres non joués : »
      suivi du texte de sa colonne `filtres` quand elle n'est pas vide (décision de
      Jean-Luc du 31-10-2026 à 17h15, QJ-17) · ⑫ rappeler que le juge des stratégies ne conclut pas, lister les fiches
      EN ÉCHEC et rendre 1 s'il y en a.
      la table : `CRITERES_VALIDATION_EXPERTS`, lignes 1730 à 1740, qui porte les neuf seuils et le sens de comparaison de chacun
    ⑦ UNITÉ — Les fiches se comptent en LIGNES DE REGISTRE. Les opérations se
      comptent à l'unité. Les gains sont en EUROS. Les empreintes sont des nombres
      hexadécimaux de 16 caractères. L'heure affichée est celle de Paris.
    ⑧ POURQUOI — ON NE JUGE QUE CE QUI EST EN COURS DE ROUTE. Seules les lignes à
      l'état LABO — à l'étude, elle peut être mesurée — et QA — à l'épreuve du
      vivant, son compteur avance — passent devant le juge des stratégies. Une ligne close l'est, et une
      ligne en production se juge par sa vie et non par le juge des stratégies. Les états employés
      sont ceux que le BACKLOG a fixés le 13-08-2026 sous l'action A-194 : LABO, QA,
      PRODUCTION, SUSPENDUE, et les deux conventions historiques JAMAIS_VECUE et
      VECUE-PUIS-ARCHIVEE. Le Chat en avait inventé cinq autres le 29-08-2026 et les
      avait écrits par-dessus les officiels ; l'arbitrage de Jean-Luc du 30-08-2026
      a gardé les officiels.
      LE JUGE DES STRATÉGIES LIT LE REGISTRE DES STRATÉGIES ET PLUS LE SAS. Le sas,
      `registre_candidates.csv`, a été absorbé le 29-08-2026 : il dupliquait sept
      colonnes du registre sous d'autres identifiants, sans qu'aucune colonne ne
      relie les deux fichiers. Le lien se reconstruisait par ressemblance de noms,
      ce que la règle d'identité des valeurs interdit, et ce qui a coûté 26 % d'une
      mesure le 23-08-2026. Un objet, un nom, un registre, de la naissance à la
      mort.
      L'ABSENCE DES COURS DU JOUR EST UNE ALERTE, PAS UNE MENTION. Elle change le
      nombre d'opérations mesurées, donc le résultat : sans elle, deux lancements du
      même juge des stratégies rendraient des chiffres différents sans que rien ne l'annonce.
      UN NOM QUI RÉPOND DEUX FOIS EST UNE ALERTE, JAMAIS UN CHOIX SILENCIEUX.
      Mesure du 29-08-2026 : le registre des candidates existait deux fois au
      projet, l'un à jour et l'autre périmé du 23-08-2026 où tous les champs
      valaient « à renseigner ». Le juge des stratégies prenait le bon, mais par coïncidence de
      nommage.
      LES BORNES VIENNENT DE LA PORTE, QUI LES A DÉJÀ VALIDÉES. L'ancienne branche
      « aucune période déclarée » est devenue du code mort le jour où la période est
      passée obligatoire, et un garde-fou mort est pire qu'absent : il fait croire
      qu'une protection existe alors qu'elle a déménagé. La fonction lève désormais
      si une fiche passée arrive sans bornes.
    ⑨ CE QUI CLOCHE —
      ① UNE SEULE FICHE MAL REMPLIE ARRÊTE TOUT LE RAPPORT. `porte_0` rend deux
      valeurs sur une période mal formée et trois partout ailleurs, et le
      dépaquetage écrit ici en attend trois. Mesuré de bout en bout le 20-09-2026 en
      ajoutant au registre d'une copie une fiche `ZZ-TEST` de période « du 2 janvier
      au 10 juillet » : le juge des stratégies affiche les 36 premières fiches, puis s'arrête sur
      « ValueError: not enough values to unpack (expected 3, got 2) », ligne 831,
      code de sortie 1. Les trois fiches recevables n'ont pas été jugées.
      ② **[RÉGLÉ LE 24-09-2026, A-442 : plus aucun repli ; le maître seul, et son absence arrête.]** LE JUGE DES STRATÉGIES N'EMPLOIE PAS SA PROPRE FONCTION DE CHOIX DES COURS. Les cours sont
      cherchés ici par leur nom, `cac40_ohlcv.csv` et `claude_cours_nouveaux.csv`,
      alors que `fichiers_de_cours` désigne `donnees/cours_maitre.csv` et que trois
      autres programmes le lui demandent. Mesuré le 20-09-2026 : le rapport affiche
      « cours cac40_ohlcv.csv », et le fichier maître existe. Le périmètre est le
      même aujourd'hui, 40 valeurs et 694 dates du 2024-01-02 au 2026-09-18 des deux
      côtés, l'historique figé s'arrêtant au 2026-07-10 et le fichier du jour
      reprenant au 2026-07-13 sans un jour de recouvrement. Le jour où ce
      raccordement laissera un trou, le juge des stratégies jugera sur un historique amputé pendant
      que les programmes du soir liront le maître complet.
      ③ LE COMMENTAIRE QUI JUSTIFIE LE TRI DES FICHES COMPTE FAUX. Il annonce, au
      30-08-2026, « 68 lignes dont 30 VECUE-PUIS-ARCHIVEE, 1 JAMAIS_VECUE et
      1 PRODUCTION ». Mesuré le 20-09-2026 sur le fichier réel : 35 LABO,
      30 VECUE-PUIS-ARCHIVEE, 2 QA, 1 JAMAIS_VECUE, et AUCUNE ligne en PRODUCTION.
      Le commentaire se corrigeait déjà lui-même d'une erreur de vocabulaire ; il en
      porte maintenant une de comptage.
      ④ L'ABSENCE DU MODULE DE STATISTIQUES N'EST PAS ANNONCÉE, CELLE DU MODULE DE
      JUGEMENT L'EST. Mesuré le 20-09-2026 en passant ce module à `None` : le
      rapport perd le voisinage des réglages et le pire creux, remplacés par deux
      lignes « non mesure : 'NoneType' object has no attribute … » au milieu de
      quinze autres, sans alerte en tête.
      ⑤ TROIS NOMS SONT SURVEILLÉS CONTRE LES GRAPHIES MULTIPLES, NEUF SONT
      CHERCHÉS. La boucle d'alerte porte sur le registre des stratégies, les cours
      et le module de positions (le module de signal en est sorti le 30-10-2026 :
      chaque fiche le nomme par son chemin exact, A-542). Le golden, son témoin, le
      référentiel des valeurs, les cours du jour, le module de jugement et le module
      de statistiques ne sont pas surveillés : un doublon sur l'un d'eux serait
      tranché en silence.
      ⑥ LE CALCUL D'EMPREINTE DU TÉMOIN EST REFAIT À LA MAIN. La fonction
      `empreinte` existe dans ce même fichier et fait exactement cela ; ce passage
      réimporte la bibliothèque et recalcule. Relevé le 20-09-2026 :
      `hexdigest()[:16]` apparaît 3 fois, l'appel `empreinte(` 2 fois.
      ⑦ (RÉPARÉ LE 30-10-2026, A-542) Le nom de la fonction de signal était écrit ici
      en clair, `signaux_c5etendu10`, et imposé à toute fiche. Le registre porte
      désormais `module_signal`, `fonction_signal` et `reglages_signal`, lus par
      `signal_de_la_fiche` seule ; une fiche sans signal nommé est refusée.
      ⑧ LE GOLDEN EST LU SANS PROTECTION. Le fichier est ouvert et décodé
      directement ; un fichier tronqué ou mal formé arrêterait le programme sur une
      erreur brute, alors que tout le reste de cette fonction traite l'absence d'un
      fichier comme une situation prévue.
      ⑨ TROU ASSUMÉ DE LA PORTE DE LA CHAÎNE (A-921, décision de Jean-Luc du
      19-11-2026 à 12h31, « 1 ») : la porte reconnaît une version de moulinette à la
      MARQUE que l'enchaîneur écrit sur la fiche (CONTRATS.MARQUE_DE_MOULINETTE, dans
      la colonne `origine`). Une fiche fabriquée à la main SANS cette marque n'est pas
      gardée : elle est jugée comme toute fiche. Montré, vert, par le sabotage S17 de
      tests/EPREUVES_ENCHAINER_LA_MOULINETTE_Jeu_19-11-2026.py.
      ⑨bis LE RÉGLAGE « QUAND JOUER » D'UNE VERSION (A-1163 ①, 02-12-2026) est lu
      dans la combinatoire de la chaîne AVANT que la porte ne confronte l'empreinte
      de ce fichier à son témoin : une combinatoire changée fait refuser la fiche
      ensuite ; la ligne « QUAND JOUER (A-1163) » n'est écrite qu'APRÈS la porte
      (lot JQUAND2, 02-12-2026 : elle l'était avant). Une fiche
      NON marquée garde le réglage de sa case (le registre n'a pas de colonne
      `quand_jouer` : « toujours »). Éprouvé par
      tests/EPREUVES_DU_JUGE_QUAND_JOUER_Mer_02-12-2026.py.
      ⑩ LA PORTE N'EST QUE DANS `main`. Un programme qui importe ce module et appelle
      `jouer` ou `juger` lui-même (JOUER_LES_VERSIONS le fait pour chaque version, et
      c'est voulu) ne passe pas par la porte de la chaîne : aucune garde à l'import.
      · LES TROUS DE LA PORTE, CONSIGNÉS (superviseur R-759 du 19-11-2026, tour 3 ;
      à porter au BACKLOG) : (a) A-921 — une marque ABSENTE, ou mal écrite à la main
      autrement qu'en casse ou en espaces de bord (deux espaces intérieurs, une
      faute), n'est pas une marque : la fiche est jugée sans porte · (b) `--cours=`
      donné au juge n'est pas confronté : la porte confronte les cours que ② a
      joués (`cours_joues`), pas ceux que le juge lira · (c) le barème est confronté
      par son nom et le contenu de ses lignes, pas la liste des valeurs taxées
      (donnees/VALEURS_TTF.csv) · (d) le CODE de MODULE_POSITIONS (sorties, frais) n'est
      confronté à rien : `empreinte_des_reglages` porte le code du module de SIGNAL,
      pas celui des positions (lu dans `empreinte_des_reglages`, son ⑨ ①) · (e) la
      période jouée par ② après la fin ramenée par JOUER n'est pas recalculée ;
      les bornes de la fiche le sont, dans l'empreinte des réglages · (f) le juge se
      relance sur une version déjà jugée : l'enchaîneur écrit alors une seconde
      ligne « 4-juger-… » au journal, et la dernière fait foi (M1 du relecteur du
      19-11-2026) · (g) NON ÉPROUVÉS : la phase « bilan » de
      tests/CHAINE_C5_MOULINETTE_SUR_COPIE_Jeu_19-11-2026.py, `--tranche` avec
      `--cours=`, et une cible en minuscules sous `--essai-sans-regard` (le
      `.get(cible)` exact de l'essai déclaré, plus haut, la dit absente — lu dans le
      code, non lancé).
    ⑩ EFFET — N'ÉCRIT AUCUN FICHIER et ne touche pas au réseau : `git status` reste
      vide après un passage complet sur une copie du dépôt, mesuré le 20-09-2026.
      SAUF, depuis le 02-12-2026 (A-1148) : une fiche MARQUÉE de moulinette que la
      porte de la chaîne refuse ajoute ses motifs à rapports/FICHES_MISES_A_PART.csv
      (aucune fiche du registre réel n'est marquée au 02-12-2026).
      Elle LIT sept fichiers, EXÉCUTE le code des modules Python chargés
      depuis le disque (positions, jugement, statistiques, et le module de signal
      nommé par chaque fiche recevable), et AFFICHE le rapport : 167 lignes mesurées le 20-09-2026
      sur un passage complet.
    ⑪ TERMINAISON — Rend la main avec 0 ou 1 dans le cas normal. Une erreur levée
      par `jouer` ou `juger` pour UNE fiche, `SystemExit` compris, est rattrapée : la
      fiche est « EN ÉCHEC », les suivantes sont jugées, le code final est 1. Un module
      de signal non déclaré, illisible, ou qui lève ou sort au chargement est REFUSÉ à
      la porte 0 (`signal_de_la_fiche`), sans arrêter les autres. PEUT LEVER des
      erreurs non rattrapées qui arrêtent alors le programme : sur une fiche dont la
      période est mal formée, mesuré le 20-09-2026 — défaut ANTÉRIEUR au lot L3,
      `porte_0` rendant deux valeurs au lieu de trois (son ⑤), consigné au BACKLOG ; sur une fiche passée qui
      arriverait sans bornes, ce que le code signale lui-même et qui reste HORS de
      l'enveloppe, parce qu'elle dit une incohérence du juge et non de la fiche ;
      sur un fichier indispensable illisible ; et sur un golden mal formé. Et un de ses appels peut
      ne pas revenir : `charger_module` exécute le contenu des fichiers qu'il
      charge, et `jouer` comme `juger` appellent du code tiers dont le temps n'est
      pas borné.
      [sort: non]
    ⑫ DÉFINITIONS
      l'historique figé : donnees/cac40_ohlcv.csv, le fichier de cours de
        référence qui n'est jamais réécrit
      la fiche : la ligne d'une stratégie au registre des stratégies
        `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte
        acceptée, son horizon et son univers
      la porte 0 : le contrôle qui refuse une fiche incomplète avant tout calcul,
        sans consommer d'essai.
      la racine : le dossier reçu sur la ligne de commande, celui dont on
        classe les fichiers — en général un clone du dépôt.
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et
        des actions du projet, où chaque ligne porte un identifiant en `A-`
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une
        stratégie sur l'historique des cours et rend la liste de ses
        opérations
      le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige
        de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
      le circuit du soir : la suite de programmes lancés chaque soir à 20 h par GitHub Actions — collecte, versement, signaux, positions, mesure, surveillance.
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet
        n'en étant qu'une copie de lecture
      le golden : le fichier gouvernance/golden_tests_*.json, qui fige des
        chiffres de référence ; tout écart à données identiques est une
        régression.
      le maître : `donnees/cours_maitre.csv`, le fichier unique qui porte tout
        l'historique des cours et n'est jamais réécrit.
      le module de jugement : `programmes/MODULE_JUGEMENT.py`, qui rend les
        mesures disant si un gain veut dire quelque chose.
      le module de positions : `programmes/MODULE_POSITIONS.py`, propriétaire du
        barème des frais et des règles de sortie d'une position.
      le module de signal : le programme qui décide quelles valeurs acheter
      le module de statistiques : le programme qui porte le voisinage des
        réglages et le pire creux,
        `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
      le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte
        les règles numérotées du projet
      le registre des stratégies : le fichier `cac40_strategies.csv`, une
        ligne par stratégie, qui porte leur état civil — identifiant,
        réglages, résultats connus
      le référentiel des valeurs : donnees/REFERENTIEL_VALEURS_*.csv, la liste
        des valeurs à suivre, avec pour chacune son mnémonique et sa place
        de cotation.
      le témoin du golden : la copie conservée des cours qui ont produit
        les chiffres figés,
        `temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN_01-08-2026.csv`.
      un mnémonique : le code court d'une valeur de bourse, `TTE` pour
        TotalEnergies ; c'est la clé d'identité des valeurs, jamais leur nom.
      un saut : l'ouverture d'une séance au-delà du seuil de sortie, de sorte
        que la sortie ne se fait pas au prix prévu mais au prix d'ouverture
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une séance : une journée de bourse pour une valeur, avec son ouverture,
        son plus haut, son plus bas, sa clôture et son volume.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée
        dans les fichiers du projet
    """
    _args = [a for a in sys.argv[1:] if not a.startswith("--")]
    base = _args[0] if _args else "/mnt/project"
    cible = _args[1] if len(_args) > 1 else None
    # LA PORTE DE LA CHAÎNE (A-919 et A-921, décisions de Jean-Luc du 19-11-2026 ; superviseur R-759 du 19-11-2026) :
    # une fiche qui porte la MARQUE DE MOULINETTE (CONTRATS.MARQUE_DE_MOULINETTE, écrite par l'enchaîneur sur la fiche
    # qu'il ajoute ; jamais la forme du nom) ne se juge que si la moulinette ⓪ ① ② ③ est faite, témoins intacts, et si
    # ses réglages sont ceux que ② a joués (programmes/VERIFIER_LA_CHAINE.py, la seule définition). Le 19-11-2026, le
    # juge a été lancé sans ① ② ③ et rien ne l'a arrêté : la porte est ici, là où le saut a eu lieu. Elle s'applique
    # plus bas, dès le registre lu (fiche visée) ou fiche par fiche (aucune visée). Les fiches non marquées ne sont pas
    # touchées. LA FICHE VISÉE EST DÉSIGNÉE PAR `_VC.fiche_du_registre`, la seule définition (B1 du relecteur du
    # 19-11-2026 ; superviseur R-759, tour 3, ①) : plusieurs fiches pour la cible → arrêt en 2 ; ensuite, la fiche
    # visée se suit par IDENTITÉ (`is`), sans autre filtre d'identifiant ici.
    import VERIFIER_LA_CHAINE as _VC
    # L'ESSAI DÉCLARÉ (A-863, décision de Jean-Luc du 16-11-2026 à 20h46) : « --essai-sans-regard » marque chaque ligne
    # écrite, AVANT la première, et refuse en 2 un dépôt ou un jugement sans fiche visée ; l'identité de la fiche se
    # juge plus bas, au registre (`jeton_d_essai`). Sans l'option, rien ne change.
    # Sans l'option, rien de plus n'est importé ni lu qu'avant ; son texte est confronté au contrat dès qu'elle est lue.
    _essai = OPTION_ESSAI in sys.argv[1:]
    jeton = None
    if _essai:
        marquer_la_sortie()
        import CONTRATS_DES_FICHIERS as _CE
        if _CE.OPTION_D_ESSAI_SANS_REGARD != OPTION_ESSAI or sys.argv[1:].count(OPTION_ESSAI) > 1:
            print("ARRET (essai refusé) : option %s écrite deux fois, ou différente du contrat (%s). Rien n'est juge."
                  % (OPTION_ESSAI, _CE.OPTION_D_ESSAI_SANS_REGARD))
            return 2
        if os.path.lexists(os.path.join(base, ".git")):
            print("ARRET (essai refusé) : %s porte .git : c'est un dépôt, pas une copie jetable ; un essai ne s'y joue "
                  "jamais. Rien n'est juge." % base)
            return 2
        if not cible:
            print("ARRET (essai refusé) : un essai sans regard vise UNE fiche, nommée. Rien n'est juge.")
            return 2
    # --cours=<fichier, relatif à la racine> : juger sur un autre fichier de cours que le maître, par exemple
    # l'historique des 20 ans (A-577, étape 1). Sans l'option, le maître, comme avant.
    _autre = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--cours=")), None)
    print("JUGE DES STRATÉGIES . %s . %s\n" % (VERSION, horodatage()))
    # UNE OPTION INCONNUE OU MAL ÉCRITE ARRÊTE TOUT (relecture et superviseur du 27-10-2026) : « --cours fichier »,
    # sans « = », était ignoré, et « fichier » devenait la fiche visée — aucune fiche jugée, code 0.
    # LA PARTIE DE RÉGLAGE SEULE (27-11-2026, lot L1-CORR ; A-1078) : le texte de l'option vit au contrat ; elle n'est
    # lue que si elle est écrite — sans elle, rien de plus n'est importé ni lu qu'avant.
    _opt_reglage = None
    if any(a.startswith("--partie-de-reglage") for a in sys.argv[1:]):
        import CONTRATS_DES_FICHIERS as _CR
        _opt_reglage = _CR.OPTION_DE_LA_PARTIE_DE_REGLAGE
    _mal = [a for a in sys.argv[1:] if a.startswith("--") and not (a.startswith("--cours=") and len(a) > len("--cours="))
            and a != OPTION_ESSAI and not (_opt_reglage and a.startswith(_opt_reglage) and len(a) > len(_opt_reglage))]
    if _mal:
        print("ARRET : option inconnue ou mal ecrite : %s (seules « --cours=<fichier> » et « --essai-sans-regard » existent, "
              "et « --partie-de-reglage=<derniere>,<fin> » pour la moulinette). Rien n'est juge." % _mal)
        return 1
    _reglage = None
    if _opt_reglage:
        _textes = [a[len(_opt_reglage):] for a in sys.argv[1:] if a.startswith(_opt_reglage)]
        _morceaux = _textes[0].split(",") if len(_textes) == 1 else []
        if len(_morceaux) != 2 or not all(len(x) == 10 and x[4] == "-" and x[7] == "-" for x in _morceaux) \
                or _morceaux[1] > _morceaux[0] or not cible:
            print("ARRET : %s attend UNE fois « <dernière séance lue>,<fin de la période jouée> », deux dates AAAA-MM-JJ, "
                  "la fin au plus la dernière séance, et une fiche visée : %s. Rien n'est juge." % (_opt_reglage, _textes))
            return 1
        _reglage = tuple(_morceaux)

    # LE JUGE DES STRATÉGIES LIT LE REGISTRE DES STRATEGIES, PLUS LE SAS.
    # Le sas — registre_candidates.csv — a ete ABSORBE le 29-08-2026 : il
    # dupliquait sept colonnes du registre (id, nom, indicateurs, univers,
    # filtres, tp, sl, horizon) sous d'autres identifiants, sans qu'aucune
    # colonne ne relie les deux fichiers. Le lien se reconstruisait par
    # RESSEMBLANCE DE NOMS — exactement ce que le chapitre IDENTITE DES VALEURS
    # interdit, et qui a coute 26 % d'une mesure le 23/08.
    # Un objet, un nom, un registre, de la naissance a la mort.
    # LE NOM DU REGISTRE ET SA LECTURE VIVENT AU CONTRAT (n°83, 05-11-2026) : ce programme le cherche par son nom,
    # écrit une fois dans programmes/CONTRATS_DES_FICHIERS.py, et le lit par `fiches_du_registre` (la dernière ligne
    # d'un identifiant fait foi). Importé ici, au moment de lire, pour que les programmes qui chargent le juge comme
    # une bibliothèque (le soir, la moulinette, les épreuves) n'en dépendent pas.
    from CONTRATS_DES_FICHIERS import NOM_DU_REGISTRE_DES_STRATEGIES, fiches_du_registre
    f_sas = trouver(base, NOM_DU_REGISTRE_DES_STRATEGIES)
    if _essai:
        # L'IDENTITÉ DE LA FICHE D'ESSAI, AVANT TOUTE LECTURE DES COURS (A-863) : refus en 2, sans rien jouer ;
        # la dernière ligne de l'identifiant fait foi (n°83), comme pour le jugement.
        _fe = fiches_du_registre(f_sas).get(cible) if f_sas else None
        if _fe is None:
            print("ARRET (essai refusé) : la fiche %s est absente du registre. Rien n'est juge." % cible)
            return 2
        jeton, _motif_essai = jeton_d_essai(base, _fe, 1)
        if jeton is None:
            print("ARRET (essai refusé) : %s. Rien n'est juge." % _motif_essai)
            return 2
        print("ESSAI DÉCLARÉ (A-863) : %s, identique à une fiche déjà vue sur le regard unique "
              "(CONTRATS.FICHES_DEJA_VUES_SUR_LE_REGARD_UNIQUE) ; rien n'est inscrit ni compté.\n" % cible)
    # LES COURS VIENNENT DU SEUL FICHIER MAITRE, designe par `fichiers_de_cours` :
    # une seule facon de le trouver dans tout le systeme (A-442, R-708).
    try:
        f_cours = os.path.join(base, _autre) if _autre else fichiers_de_cours(base)[0]
    except FileNotFoundError as _e:
        print(_e)
        return 1
    f_ref = trouver(base, "REFERENTIEL_VALEURS")
    # LE MODULE DE SIGNAL N'EST PLUS CHERCHÉ ICI (A-542, 30-10-2026) : chaque fiche nomme le sien, par son chemin exact,
    # et `signal_de_la_fiche` le charge. Avant, le motif « MODULE_C5_ETENDU_10 » l'imposait à toutes les fiches.
    f_pos = trouver(base, "MODULE_POSITIONS.py")
    f_gold = trouver(base, "golden_tests_")
    # L'ÉTALON DU CALIBRAGE EST DÉSIGNABLE, JAMAIS RETIRÉ (A-952, 20-11-2026). Sans la variable ETALONNAGE_DU_DEPOT,
    # le golden, son témoin, le tableau des 100 trades et le référentiel du calibrage se cherchent sous la racine,
    # comme toujours. Posée (dépôt fabriqué de 2024 et après, A-945), ils se cherchent DANS le dossier qu'elle
    # désigne, et le calibrage tourne À L'IDENTIQUE sur eux : un étalon absent y fait le même arrêt qu'ici.
    from CONTRATS_DES_FICHIERS import dossier_d_etalonnage, EtalonnageIntrouvable, VARIABLE_D_ETALONNAGE
    try:
        _etalonnage = dossier_d_etalonnage(base)
    except EtalonnageIntrouvable as _e:
        print("ARRET : %s — l'instrument ne peut pas etre calibre, rien n'est juge." % _e)
        return 1
    _base_du_calibrage = base
    if _etalonnage is not None:
        _base_du_calibrage = _etalonnage
        f_gold = trouver(_etalonnage, "golden_tests_")
        print("ETALONNAGE DESIGNE (A-952, variable %s) : le calibrage lit le golden, son temoin, le tableau des "
              "100 trades et le referentiel dans %s\n" % (VARIABLE_D_ETALONNAGE, _etalonnage))

    # UN NOM QUI REPOND DEUX FOIS EST UNE ALERTE, jamais un choix silencieux.
    for _lib, _mot in (("le registre des strategies", NOM_DU_REGISTRE_DES_STRATEGIES),
                       ("les cours", "cours_maitre.csv"),
                       ("le module de positions", "MODULE_POSITIONS.py")):
        _tous = trouver_tous(base, _mot)
        if len(_tous) > 1:
            print("ALERTE - %s REPOND SOUS %d GRAPHIES :" % (_lib, len(_tous)))
            for _p in _tous:
                print("    %s" % os.path.relpath(_p, base))
            print("  Le juge des stratégies en prendra UN, et rien ne garantit que ce soit le")
            print("  bon : il essaie le motif tel qu'il est ecrit avant les")
            print("  autres graphies. Tranchez avant de juger quoi que ce soit.\n")

    print("FICHIERS RELEVES - noms reels, jamais supposes (R-719) :")
    for lib, ch in (("registre des strategies", f_sas), ("cours", f_cours),
                    ("referentiel", f_ref),
                    ("module de positions", f_pos),
                    ("chiffres figes", f_gold)):
        if ch:
            print("  %-22s %-46s %s" % (lib, os.path.basename(ch), empreinte(ch)))
        else:
            print("  %-22s INTROUVABLE" % lib)
    print()

    manquants = [l for l, c in (("registre des strategies", f_sas), ("cours", f_cours),
                                ("module de positions", f_pos)) if not c]
    if manquants:
        print("ARRET : introuvable - %s. Rien n'est produit." % ", ".join(manquants))
        return 1

    mnemo = table_mnemoniques(f_ref)
    # LES COURS PASSENT PAR LE LECTEUR UNIQUE (A-577, étape 1, 26-10-2026) : avec eux, les périodes de chaque
    # valeur dans le CAC 40 et ses trous. Une lecture qui a dû mettre des lignes à part ne juge rien.
    try:
        cours, lecture = lire_par_le_lecteur(base, os.path.relpath(f_cours, base), mnemo)
    except ValueError as _e:
        if not str(_e).startswith("le lecteur unique"):
            raise
        print("ARRET : %s" % _e)
        return 1
    # LE COMPTE VIENT DES MORCEAUX QUE REND `couper_aux_trous`, la règle même de la coupure (R-708) : compter les
    # séances sans cours d'une valeur, c'était compter aussi celles d'avant sa première séance et d'après sa
    # dernière, qui ne coupent rien (relecture du 27-10-2026 : 5 615 comptées, 221 coupaient une série).
    _morceaux = {v: couper_aux_trous(s, lecture["trous"].get(v, [])) for v, s in cours.items()}
    _coupures = sum(len(m) - 1 for m in _morceaux.values())
    _enjambees = sum(1 for v, m in _morceaux.items() for i in range(1, len(m)) for d in lecture["trous"].get(v, [])
                     if m[i - 1][-1]["date"] < d < m[i][0]["date"])
    print("LECTURE : par le lecteur unique ; achats limites aux valeurs du CAC 40 le jour de l'achat ;"
          " %d coupures des series, sur %d seances sans cours" % (_coupures, _enjambees))
    mod_pos = charger_module(f_pos, "pos")
    f_jug = trouver(base, "MODULE_JUGEMENT.py")
    f_sta = trouver(base, "MODULE_STATISTIQUES")
    mod_jug = charger_module(f_jug, "jug") if f_jug else None
    mod_stats = charger_module(f_sta, "sta") if f_sta else None
    if not mod_jug:
        print("ALERTE - LE MODULE DE JUGEMENT EST INTROUVABLE.")
        print("  Le juge des stratégies rendra les gains, mais PAS les mesures qui disent si")
        print("  ces gains veulent dire quelque chose. Ce n'est pas un jugement.\n")
    seances = {b["date"] for s in cours.values() for b in s}
    # UNE FICHE PAR IDENTIFIANT, SA DERNIÈRE LIGNE (décision de Jean-Luc n°83, 01-11-2026 à 12h33 : « La dernière
    # ligne ajoutée fait foi. Les précédentes restent comme historique. ») ; avant le 05-11-2026, chaque ligne était
    # jugée, l'ancienne ligne de C5-EI-PARAMS comprise (refusée à la porte 0).
    _registre = fiches_du_registre(f_sas)
    fiches = list(_registre.values())
    print("DONNEES : %d valeurs . %d mnemoniques . %d fiches au registre\n"
          % (len(cours), len(mnemo), len(fiches)))
    # LA FICHE VISÉE, UNE FOIS (B1) : aucune → None, et l'arrêt en 1 plus bas (fiche visée absente, comme avant).
    try:
        _visee = _VC.fiche_du_registre(os.path.abspath(base), cible, fiches=_registre, absente_permise=True) \
            if cible else None
    except _VC.Impossible as _e:
        print("ARRET : la fiche visée %s ne désigne pas UNE fiche : %s. Rien n'est juge." % (cible, _e))
        return 2
    # LE RÉGLAGE « QUAND JOUER » D'UNE VERSION DE MOULINETTE (A-1163 ①, décision déléguée au Chat le 02-12-2026 à
    # 18h24) : le registre n'a pas de colonne `quand_jouer`, et l'enchaîneur ne la recopie pas ; pour une fiche MARQUÉE
    # (A-921), le juge lit le réglage dans la combinatoire de SA chaîne (`_VC.quand_jouer_de_la_chaine`, la seule
    # définition) et le pose sur la fiche AVANT la porte de la chaîne et avant tout jeu : l'empreinte des réglages
    # confrontée à ② et le jeu sur la période (puis les 30 % de `juger`) portent alors le réglage joué par ②. Avant le
    # 02-12-2026, une version BAISSE_CALME était refusée (empreinte f22b… contre 2ab9…, mesure de l'agent QUAND).
    # Réglage illisible ou en conflit : la fiche visée arrête tout (2), une autre est EN ÉCHEC, plus bas. Chaîne absente,
    # version absente de ① ou marque mal formée : rien n'est posé, la porte de la chaîne refuse avec son motif (S0, S1
    # d'ENCHAINER ; P5 du lot JQUAND2). LA LIGNE « QUAND JOUER » N'EST ÉCRITE QU'APRÈS LA PORTE (lot JQUAND2,
    # 02-12-2026) : c'est la porte qui confronte la combinatoire à son témoin ; un réglage lu dans une combinatoire
    # changée ne s'annonce pas (`_qj_lu`, dit par `_dire_le_reglage` une fois la porte passée).
    _qj_refus, _qj_lu = {}, {}
    for _f in ([_visee] if _visee is not None else ([] if cible else fiches)):
        try:
            _qj_chaine = _VC.quand_jouer_de_la_chaine(os.path.abspath(base), _f)
        except _VC.Impossible as _e:
            _qj_refus[id(_f)] = "réglage « quand jouer » de la chaîne illisible ou en conflit (A-1163) : %s" % _e
            continue
        if _qj_chaine is not None:
            _f["quand_jouer"] = _qj_chaine
            _qj_lu[id(_f)] = _qj_chaine

    def _dire_le_reglage(_f):
        """Écrit la ligne « QUAND JOUER (A-1163) » d'une fiche dont la porte de la chaîne est passée.
        ① RÔLE — Dire le réglage joué, une fois.
        ② CONTEXTE D'APPEL — `main`, après la porte de la chaîne : la fiche visée, puis fiche par fiche.
        ③ ENTRÉE — `_f` : la fiche (dictionnaire du registre).
        ④ CONDITIONS D'ENTRÉE — Sa porte de la chaîne est passée.
        ⑤ SORTIE — Aucune.
          [rend: rien]
        ⑥ TRAITEMENT — Si `_qj_lu` porte la fiche, écrire la ligne et l'en retirer (pas de seconde ligne).
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Lot JQUAND2 (point 4, 02-12-2026) : la ligne était écrite avant que la porte ne confronte la
          combinatoire à son témoin ; une combinatoire falsifiée s'annonçait, puis était refusée.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Affiche.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        if id(_f) in _qj_lu:
            print("QUAND JOUER (A-1163) : %s joue « %s », lu dans la combinatoire de sa chaîne\n"
                  % (_f.get("id"), _qj_lu.pop(id(_f))))
    if _visee is not None and id(_visee) in _qj_refus:
        print("ARRET (A-1163) : %s. Rien n'est juge." % _qj_refus[id(_visee)])
        return 2
    # LA PORTE DE LA CHAÎNE POUR LA FICHE VISÉE (A-919, A-921), avant tout calcul : refus → 1, contrôle impossible → 2.
    for _f in ([_visee] if _visee is not None else []):
        try:
            _porte = _VC.porte_du_juge(os.path.abspath(base), _f, J=sys.modules[__name__], mod_pos=mod_pos)
        except _VC.Impossible as _e:
            print("ARRET (A-919) : la chaîne de %s n'a pas pu être vérifiée : %s. Rien n'est juge." % (cible, _e))
            return 2
        if _porte:
            print("ARRET (A-919) : %s est une version de moulinette (marquée) dont la chaîne n'est pas faite, a changé,"
                  " ou dont les réglages ne sont pas ceux joués :\n  %s\nRien n'est juge." % (cible, "\n  ".join(_porte)))
            # MISE À PART, NOMMÉE (A-1148, 02-12-2026) : une ligne par motif au fichier unique des mises à part.
            import CONTRATS_DES_FICHIERS as _CMP
            _CMP.mettre_a_part_les_refus(os.path.abspath(base), _f.get("id", ""), _porte, "JUGE ④ (porte de la chaîne)")
            return 1
        _dire_le_reglage(_f)

    print("PORTE 0 - une fiche incomplete est refusee AVANT tout calcul :")
    # ON NE JUGE QUE CE QUI EST EN COURS DE ROUTE. Au 30-08-2026 le registre
    # porte 68 lignes dont 30 VECUE-PUIS-ARCHIVEE, 1 JAMAIS_VECUE et
    # 1 PRODUCTION : les rejouer n'aurait aucun sens, et elles noieraient le
    # rapport. Une ligne close l'est (R-727), et une ligne en PRODUCTION se juge
    # par sa vie, pas par le juge des stratégies.
    # CE COMMENTAIRE A ETE CORRIGE LE 30/08 : il parlait encore le vocabulaire
    # invente la veille — « 31 ABANDONNEES et 1 VIVANTE » — alors que le code
    # filtrait deja sur A-194. La correction etait juste dans le code et fausse
    # dans son explication : un lecteur qui suit le commentaire recompte faux.
    # C'est A-308 entre un programme et sa propre documentation.
    # LES ETATS SONT CEUX D'A-194, DECIDES LE 13-08-2026. PAS D'AUTRES.
    # Le Chat en avait invente cinq le 29/08 en absorbant le sas — IDEE,
    # MESUREE, EN EPREUVE, VIVANTE, ABANDONNEE — et les avait ecrits par-dessus
    # les officiels SANS OUVRIR A-194. Le radar l'a denonce des le lendemain :
    # « etats de vie hors nomenclature ». Arbitrage de Jean-Luc le 30/08 : on
    # garde les officiels. Un vocabulaire decide ne se remplace pas sans etre
    # tranche explicitement — c'est ainsi que naissent les divergences.
    #   LABO      = a l'etude, elle peut etre mesuree
    #   QA        = a l'epreuve du vivant, son compteur avance
    #   PRODUCTION = jouable en vrai
    #   SUSPENDUE = alerte, en attente de diagnostic
    #   JAMAIS_VECUE et VECUE-PUIS-ARCHIVEE = conventions historiques, closes
    ETATS_JUGEABLES = ("LABO", "QA")
    n_total = len(fiches)
    hors = [f for f in fiches
            if (f.get("etat_vie") or "").strip().upper() not in ETATS_JUGEABLES]
    fiches = [f for f in fiches
              if (f.get("etat_vie") or "").strip().upper() in ETATS_JUGEABLES]
    if hors:
        from collections import Counter as _C
        _d = _C((f.get("etat_vie") or "?").strip().upper() for f in hors)
        print("  %d ligne(s) sur %d ecartees, ce n'est pas un refus : %s"
              % (len(hors), n_total,
                 " . ".join("%d %s" % (v, k) for k, v in _d.most_common())))

    passees = []
    for f in fiches:
        ok, manq, _b0 = porte_0(f)
        if ok:
            # LE SIGNAL NOMMÉ SE LIT DÈS LA PORTE (A-542, 30-10-2026) : un module ou une fonction introuvable refuse la
            # fiche ici, avec son motif, au lieu de lever au milieu du jeu.
            try:
                f["_signal"] = signal_de_la_fiche(base, f)
            except ValueError as _e:
                ok, manq = False, [str(_e)]
        if ok:
            f["_bornes"] = _b0
            passees.append(f)
            print("  %-9s PASSE   %s" % (f["id"], f["nom"][:44]))
        else:
            print("  %-9s refusee %-34s manque : %s"
                  % (f["id"], f["nom"][:34], ", ".join(manq)))
    print("\n  %d fiche(s) sur %d peuvent passer devant le juge des stratégies.\n" % (len(passees), len(fiches)))
    if not passees:
        print("Aucune fiche testable. Ce n'est pas un echec : c'est la porte 0")
        print("qui fait son travail (A-281).")
        return 0

    if f_gold:
        golden = json.load(open(f_gold, encoding="utf-8"))
        # LES CHIFFRES FIGES SE REJOUENT SUR LES DONNEES DE LEUR PRISE, JAMAIS
        # SUR CELLES D AUJOURD HUI. Cowork, 13-09 : le jeu du golden a ete
        # retrouve et depose en temoin. Cinq lignes le separaient du vivant,
        # toutes des AJOUTS du 29-10-2024 — zero modification, zero suppression.
        # LE TEMOIN N EST EMPLOYE QUE S IL EST LE BON : son empreinte doit valoir
        # celle que le golden DECLARE. Sinon on ne calibre pas sur un a-peu-pres,
        # on le dit et on garde le fichier vivant.
        _f_tem = trouver(_base_du_calibrage, "TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN")
        _cours_cal, _f_cal = cours, f_cours
        if _f_tem:
            import hashlib as _h
            _emp = _h.sha256(open(_f_tem, "rb").read()).hexdigest()[:16]
            _att = str((golden.get("meta", {}) or {}).get("hash_donnees_sha256_16", ""))
            if _att and _emp == _att:
                _cours_cal = charger_cours(_f_tem)
                _f_cal = _f_tem
                print("  calibrage sur le TEMOIN du golden : %s (%s)"
                      % (os.path.basename(_f_tem), _emp))
            else:
                print("  TEMOIN PRESENT MAIS NON CONFORME : empreinte %s, le golden"
                      " en declare %s — calibrage sur le fichier vivant." % (_emp, _att or "aucune"))
        else:
            print("  aucun temoin du golden : calibrage sur le fichier VIVANT,"
                  " tout ecart peut venir des donnees.")
        # le tableau de reference des 100 trades ne se compare qu'aux cours de SA prise
        _f_tab = trouver(_base_du_calibrage, "TABLEAU_100_TRADES_C5E10") if _f_cal == _f_tem else None
        if _f_cal == _f_tem and not _f_tab:
            print("  ARRET : le tableau de reference des 100 trades est introuvable — "
                  "les sorties ne peuvent pas etre comparees.")
            return 1
        # le référentiel du calibrage : celui de la racine, sauf si l'étalon désigné porte le sien (A-952)
        _f_ref_cal = trouver(_etalonnage, "REFERENTIEL_VALEURS") if _etalonnage is not None else None
        _mnemo_cal = table_mnemoniques(_f_ref_cal) if _f_ref_cal else mnemo
        # les tableaux du module des positions du calibrage : ceux de l'étalon désigné quand il les porte (A-1472)
        _mod_pos_cal, _annonce_pos = module_des_positions_du_calibrage(f_pos, _etalonnage, mod_pos)
        if _annonce_pos:
            print(_annonce_pos)
        ok, lignes = calibrer(_cours_cal, _mnemo_cal, base, _mod_pos_cal, golden, _f_cal, _f_tab)
        print("CALIBRAGE DE L'INSTRUMENT (9bis) - rejoue C5-ETENDU-10 :")
        for l in lignes:
            print(l)
        if not ok:
            print("\n  ARRET TOTAL : l'instrument n'est pas calibre, rien n'est juge.")
            return 1
        print("  -> OK, l'instrument est calibre.\n")

    if cible and not any(f is _visee for f in passees):
        # Une fiche visée qui n'existe pas, ou que la porte 0 refuse, ne se juge pas en silence (R-734, superviseur
        # du 27-10-2026) : une faute de frappe dans l'identifiant rendait 0 sans rien juger.
        print("ARRET : la fiche visee %s n'est pas parmi les fiches qui passent la porte 0. Rien n'est juge." % cible)
        return 1
    # UNE ERREUR AU CHARGEMENT DU SIGNAL, AU JEU OU AU JUGEMENT D'UNE FICHE N'ARRÊTE PAS LES SUIVANTES (superviseur R-759
    # du 31-10-2026, I1 ; tour 3 : `SystemExit` compris). Une fiche qui passe la porte 0 peut encore lever au jeu — un
    # réglage de mauvaise VALEUR, graine « 7 » en texte, que `bind` ne voit pas. Elle est mise « EN ÉCHEC », ce qui n'est
    # pas un refus (un refus dit qu'un champ manque), les suivantes sont jugées, et le code final est 1 (R-734).
    # CE QUI ARRÊTE ENCORE TOUT, ET C'EST ANTÉRIEUR AU LOT : une période mal formée, parce que `porte_0` rend alors deux
    # valeurs au lieu de trois (son ⑤ ; consigné au BACKLOG) ; et une fiche sans bornes après la porte, voulu. Mesuré par le superviseur : sans cette enveloppe, une telle fiche placée en tête
    # du registre arrêtait le juge, et aucune des trois fiches C5 n'était jugée.
    en_echec = []
    for f in passees:
        if cible and f is not _visee:
            continue
        # LA PORTE DE LA CHAÎNE, FICHE PAR FICHE quand aucune n'est visée (A-919, A-921) : une fiche marquée refusée, ou
        # dont la vérification n'a pas pu tourner, est EN ÉCHEC ; elle seule — les suivantes sont jugées.
        try:
            # un réglage « quand jouer » de la chaîne illisible ou en conflit (A-1163) : la fiche est EN ÉCHEC, sans autre porte
            _porte = [_qj_refus[id(f)]] if id(f) in _qj_refus else \
                None if cible else _VC.porte_du_juge(os.path.abspath(base), f, J=sys.modules[__name__], mod_pos=mod_pos)
        except _VC.Impossible as _e:
            _porte = ["vérification impossible : %s" % _e]
        if _porte:
            print("=== %s . REFUSÉE PAR LA PORTE DE LA CHAÎNE (A-919) :\n  %s" % (f["id"], "\n  ".join(_porte)))
            # MISE À PART, NOMMÉE (A-1148, 02-12-2026), puis la fiche suivante.
            import CONTRATS_DES_FICHIERS as _CMP
            _CMP.mettre_a_part_les_refus(os.path.abspath(base), f["id"], _porte, "JUGE ④ (porte de la chaîne)")
            en_echec.append(f["id"])
            continue
        _dire_le_reglage(f)
        # LE SIGNAL JOUÉ EST CELUI QUE LA FICHE NOMME, LU À LA PORTE (A-542, 30-10-2026) — plus aucun repli vers C5.
        mod_sig = f["_signal"]
        print("=== %s . %s" % (f["id"], f["nom"]))
        print("    %s" % f["indicateurs"][:88])
        print("    TP %s . SL %s . horizon %s seances" % (f["tp"], f["sl"], f["horizon"]))
        # LA PERIODE DE LA FICHE FAIT FOI. Sans elle, le juge des stratégies juge sur TOUT
        # l'historique disponible et rend des chiffres non comparables a ceux
        # de la porte 1 : 77 operations a 51,9 % contre 56 a 58,9 % annoncees.
        # Un jugement sans periode declaree n'est pas reproductible.
        # LES BORNES VIENNENT DE LA PORTE, QUI LES A DEJA VALIDEES. L'ancienne
        # branche « AUCUNE PERIODE declaree » est devenue du CODE MORT le jour
        # ou la periode est passee obligatoire. Un garde-fou mort est pire
        # qu'absent : il fait croire qu'une protection existe alors qu'elle a
        # demenage.
        _bornes = f.get("_bornes")
        if not _bornes:
            raise RuntimeError("fiche sans bornes apres la porte 0 : la porte "
                               "et le jugement ne lisent plus la meme chose")
        print("    periode de la fiche : %s -> %s" % _bornes)
        # LA GARDE M (superviseur R-759 du 14-11-2026, liste fermée ②), AVANT `jouer` et donc avant la garde du regard
        # unique : M > 0 borne le verdict à l'univers écrit ; dans la fenêtre du regard unique, M > 0 REFUSE la fiche (code
        # 1), sauf décision écrite de Jean-Luc au contrat (UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE).
        _s_lues = lecture.get("seances") if lecture else []
        _per = (max(str(_bornes[0]), _s_lues[0]), min(str(_bornes[1]), _s_lues[-1])) if _s_lues else None
        # LA PARTIE DE RÉGLAGE SEULE (27-11-2026, lot L1-CORR ; A-1078) : la lecture s'arrête à la dernière séance donnée,
        # si elle reste dans les 70 % moins la bande de CETTE fiche, mesurés sur les cours LUS EN ENTIER (`seances`) ;
        # les cours sont coupés là AVANT tout jeu ; dans la fenêtre du regard unique, le reçu est un jeton de réglage
        # (hors essai) ; `juger` n'est pas appelé plus bas.
        _cours_joues, _periode_jouee, _recu_joue = cours, _bornes, jeton
        if _reglage:
            if mod_jug is None:   # la frontière et la bande ne s'établissent qu'au module de jugement (R-708)
                en_echec.append(f["id"])
                print("    PARTIE DE RÉGLAGE REFUSÉE : module de jugement introuvable, la bande ne se mesure pas\n")
                continue
            import COMMUN as _COM
            _h_f = _COM.lire_horizon_ou_aucune(f.get("horizon"))
            _front, _motif_r = lecture_permise_pour_regler(f, seances, _bornes, _h_f, _reglage[0], mod_jug)
            if not _motif_r and jeton is None and _per and touche_la_fenetre_du_regard_unique(_per[0], _reglage[0]):
                _recu_joue, _motif_r = jeton_de_reglage(base, f, seances, _bornes, _h_f, _reglage[0], mod_jug)
            if _motif_r:
                en_echec.append(f["id"])
                print("    PARTIE DE RÉGLAGE REFUSÉE : %s\n" % _motif_r)
                continue
            _cours_joues = {v: [b for b in s_ if b["date"] <= _reglage[0]] for v, s_ in cours.items()}
            _periode_jouee = (_bornes[0], _reglage[1])
            _per = (_per[0], min(_per[1], _reglage[0])) if _per else None
            print("    PARTIE DE RÉGLAGE SEULE : cours lus jusqu'au %s, achats jusqu'au %s, frontière 70/30 %s ; ni la "
                  "bande ni les 30 %% ne sont lus, rien n'est jugé (A-1078)" % (_reglage[0], _reglage[1], _front))
        _ligne_m, _refus_m = garde_composition(base, f, _per, jeton, _cours_joues, mnemo, lecture)
        if _refus_m:
            en_echec.append(f["id"])
            print(_ligne_m)
            print(_refus_m + "\n")
            continue
        try:
            # REGARD UNIQUE (R-505 ③) : `main` n'inscrit rien, donc ne passe aucun reçu — refus dans la fenêtre.
            # LE DÉCOUPAGE DU JOUR MÊME pour une fiche « quand jouer » (A-1105) ; None pour « toujours », comme avant.
            _tm = decoupage_pour_la_fiche(base, f)
            ops, inconnus = jouer(f, _cours_joues, mnemo, mod_sig, mod_pos, periode=_periode_jouee, lecture=lecture,
                                  types_de_marche=_tm) \
                if _recu_joue is None else jouer(f, _cours_joues, mnemo, mod_sig, mod_pos, periode=_periode_jouee,
                                                 lecture=lecture, recu=_recu_joue, types_de_marche=_tm)
            # l'essai déclaré : le jeton tient lieu de reçu (A-863) ; la partie de réglage : le jeton de réglage
        except SignalRefuse as _refus_au_jeu:
            # UN REFUS NOMMÉ, PAS UNE PANNE (point 8 du plan du juge, 31-10-2026) : sortie du signal mal formée. La fiche
            # n'est pas jugée ; ce n'est pas « EN ÉCHEC », le code ne change pas.
            print("    REFUSÉE AU JEU (ce n'est pas une panne) : %s\n" % _refus_au_jeu)
            continue
        except (Exception, SystemExit) as _ex_jeu:
            en_echec.append(f["id"])
            print("    EN ÉCHEC (ce n'est pas un refus) : %s : %s\n" % (type(_ex_jeu).__name__, _ex_jeu))
            continue
        if inconnus:
            print("    ALERTE - valeurs demandees et absentes des cours : %s" % inconnus)
        _trous_nx = trous_non_expliques(f, lecture, mnemo, tuple(str(x) for x in _bornes))
        r = resumer(ops)
        # LE SIGNAL JOUÉ SE DIT, APRÈS LE RÉSULTAT (A-542) : la ligne du résultat reste à sa place, trois lignes au plus
        # après « === » — tests/EPREUVES_DU_JUGE_PAR_LE_LECTEUR (M3) et la moulinette la lisent là.
        _ligne_signal = "    signal : %s . empreinte du module %s" % (mod_sig.declaration, empreinte(mod_sig.module.__file__))
        # LES FILTRES SE DISENT, ILS NE SE JOUENT PAS (décision de Jean-Luc du 31-10-2026 à 17h15, QJ-17) : la colonne
        # `filtres` reste un texte affiché ; chaque verdict écrit ce qui n'a pas été joué.
        if _ligne_m:   # QE2 tour 2 : la garde M, dite après le résultat (la ligne du résultat garde sa place, M3)
            _ligne_signal += "\n" + _ligne_m
        # A-1388 : le test « en supposant le pire », dit ; la condition vit dans `ligne_du_pire_pour_main` (P5-3)
        _ligne_signal += ligne_du_pire_pour_main(base, f, ops, _cours_joues, lecture, mod_pos, en_echec)
        if _trous_nx:   # QE2 : dit après le résultat, la ligne du résultat garde sa place (M3)
            _ligne_signal += ("\n    ATTENTION - TROUS NON EXPLIQUES DANS L'UNIVERS (nature non decidee, R-111 ⑤) : %d seance(s) "
                              "sur %d valeur(s) — %s" % (sum(x[1] for x in _trous_nx), len(_trous_nx),
                                                         " . ".join("%s %d (%s..%s)" % x for x in _trous_nx[:6])))
        if _tm is not None:   # A-1163 : le réglage joué et le compte des opérations, dits après le résultat (M3)
            _ligne_signal += ("\n    quand jouer : « %s » · OPERATIONS JOUEES (A-1163) : %d"
                              % (f.get("quand_jouer"), len(ops)))
        _filtres = (f.get("filtres") or "").strip()
        if _filtres.lower() not in VIDE:
            _ligne_signal += "\n    filtres non joués : %s" % _filtres
        # LES POSITIONS ENCORE OUVERTES À LA FIN DES DONNÉES SE DISENT À PART, APRÈS LE RÉSULTAT (décision de Jean-Luc du
        # 12-11-2026 à 09h18 : « affichées séparément avec leur nombre et leur gain ou perte du moment ») ; `resumer`
        # les a déjà sorties du total.
        if "fin_des_donnees" in r:
            _ligne_signal += ("\n    à part, hors du total : %d position(s) encore ouverte(s) à la fin des données . "
                              "gain ou perte du moment {:+,.2f} EUR".format(r["fin_des_donnees"]["net"])
                              % r["fin_des_donnees"]["n"])
        if r["n"] == 0:
            print(_ligne_signal)
            print("    aucune operation produite.\n")
            continue
        print("    {} operations . {} % de reussite . {:+,.2f} EUR".format(
              r["n"], r["wr"], r["net"]))
        print(_ligne_signal)
        print("    motifs : %s" % r["motifs"])
        gaps = [o for o in ops if o["motif"].endswith("_GAP")]
        if gaps:
            print("    dont %d sorties sur GAP (%.0f %%) - glissement mesure, A-290"
                  % (len(gaps), 100.0 * len(gaps) / r["n"]))
        # LE GLISSEMENT MESURÉ, AFFICHÉ SANS DÉCIDER (A-1068, lot W2e-FIX) : aucun contrôle ne le lit encore (A-1067).
        if "glissement_sensibilite" in r:
            _sb = r["glissement_sensibilite"]
            print("    glissement mesure (A-1068, ne decide pas) : {:,.2f} EUR (EDGE, achat a l'enchere sans "
                  "fourchette) -> gain glissement paye {:+,.2f} EUR".format(r["glissement"], r["net_glissement_paye"]))
            print("      sensibilite : " + " . ".join("%s %s EUR" % (k, "{:,.2f}".format(_sb[k])) for k in _sb))

        # ── LE JUGEMENT ────────────────────────────────────────────────
        # Le juge des stratégies n'implemente AUCUNE de ces mesures : il APPELLE.
        # Sans ce branchement, tout ce qui a ete mesure le 28/08 ne vivait
        # que dans des scripts jetables — donc nulle part.
        if mod_jug and not _reglage:   # la partie de réglage seule ne juge jamais (rien des 30 %, A-1078)
            try:
                juger(f, ops, cours, seances, mod_jug, mod_stats, mod_pos, mnemo,
                      _bornes, (mod_sig,), lecture=lecture, racine=base, jeton=jeton)
            except (Exception, SystemExit) as _ex_jugement:
                en_echec.append(f["id"])
                print("    EN ÉCHEC (ce n'est pas un refus) : %s : %s\n"
                      % (type(_ex_jugement).__name__, _ex_jugement))
                continue
        print()

    print("Pas de verdict oui / non : la grille qui le rendra (A-210) n'est pas encore figée.")
    if en_echec:
        print("FICHES EN ÉCHEC (%d) : %s — code de sortie 1 (R-734)" % (len(en_echec), ", ".join(en_echec)))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
