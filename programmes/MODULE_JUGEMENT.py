#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DÉCIDÉ · outil · v1.0 · 28-08-2026 · Rôle : rendre les onze mesures qui disent
si une stratégie vaut quelque chose. Quand l'appeler : par le juge des stratégies,
jamais directement.

CE QU'IL NE FAIT PAS
    Il rend des chiffres. Pas de verdict oui / non : la grille qui le rendra (A-210) n'est pas encore figée.
    Il n'implemente AUCUNE des neuf fonctions qui existent deja dans le module
    de statistiques — Wilson, creux maximal, Sharpe, mirage, Kelly, voisinage,
    fenetres glissantes. Il les APPELLE (R-708).

CE QU'IL AJOUTE, ET QUI MANQUAIT
    le point mort · les observations independantes (mesurees, n°106 ; ex-episodes)
    · la coupure 70/30 avec nettoyage
    de la frontiere · la borne basse du gain moyen · l'etalon de hasard · la
    courbe de capital QUOTIDIENNE · le glissement · le temoin miroir.

① RÔLE — Porter à un seul endroit les mesures qui disent si le gain d'une
  STRATÉGIE veut dire quelque chose. Le juge des stratégies rejoue une stratégie sur
  l'historique des cours et rend la liste des opérations qu'elle aurait faites,
  chacune avec son gain net en euros. Ce gain ne suffit pas à juger : il peut
  venir d'un seul épisode de marché, reposer sur trop peu d'opérations, ou être
  battu par des entrées tirées au sort. Ce module rend les chiffres qui
  répondent à ces objections, et il ne conclut jamais lui-même. Mesuré le
  19-09-2026 en lançant `python3 programmes/MODULE_JUGEMENT.py` dans une copie
  du dépôt : 23 contrôles de calibrage affichés, tous en OK, code de sortie 0.
② CONTEXTE D'APPEL — Il est chargé par deux programmes, et un seul des deux
  tourne sans intervention humaine.
  ① `programmes/JUGE_DES_STRATEGIES.py`, lancé à la main, appelle huit de ses fonctions —
  relevé le 19-09-2026 : `point_mort_en_fractions`, `episodes` (remplacée le 05-11-2026 par
  `observations_independantes`, n°106), `coupure_70_30`,
  `wilson_bas`, `fenetres_glissantes`, `borne_basse_gain`,
  `plus_longue_serie_de_pertes` et `etalon_hasard`.
  Depuis la décision de Jean-Luc du 29-10-2026 à 21h28 (« A »), le juge demande son
  point mort à `point_mort_des_operations`, qui appelle `point_mort_en_fractions`
  une fois par opération.
  ② `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py` n'appelle que
  `point_mort_des_operations` (donc `point_mort_en_fractions`), à travers sa propre
  `point_mort_en_pourcents` qui convertit des pourcents en fractions puis délègue,
  parce que le calcul du point mort ne doit vivre qu'à un seul endroit (R-708). Ce programme-là TOURNE
  CHAQUE SOIR : `.github/workflows/collecte_abc.yml` le lance à sa ligne 223,
  dans le passage automatique déclenché à 18h UTC du lundi au vendredi.
  Lancé directement en ligne de commande, le module ne fait que son calibrage.
③ ENTRÉE — Aucune. C'est une bibliothèque : chaque fonction reçoit ses données
  de son appelant. Lancé en ligne de commande, il n'accepte aucun argument, et
  ceux qu'on lui donnerait seraient ignorés.
④ CONDITIONS D'ENTRÉE — Python 3, avec `random`, `statistics`, `collections`,
  `math` et `datetime`, tous fournis par le langage. Aucun fichier à lire,
  aucun accès réseau : une recherche de `open(`, `os.`, `csv`, `json`,
  `requests`, `socket` et `subprocess` dans ce fichier, le 19-09-2026, rend
  zéro occurrence.
⑤ SORTIE — Deux formes selon l'usage. Chargé comme bibliothèque : il ne rend
  rien et expose quinze fonctions (05-11-2026, lot S_per : six s'ajoutent pour R-505 ⑦ et ⑪ —
  `lire_les_epoques`, `loi_de_student_inferieure`, `probabilite_epoque_perdante`,
  `minimum_d_epoques_gagnantes`, `controle_des_epoques`, `afficher_le_groupe_temoin` ; leur seul
  appelant aujourd'hui est `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py`, le juge de la loi (lot JG)
  les branchera). Le 14-11-2026 (A-782, A-786), deux s'ajoutent pour R-505 ④ et ⑤ :
  `probabilite_que_le_gain_soit_du_hasard` et `minimum_d_observations`, appelées par
  `grille_de_validation`. Le 04-12-2026 (A-1252), `beta_incomplete_regularisee` SORT de
  `loi_de_student_inferieure` pour être partagée avec le test du signe (R-708 ; le compte de
  quinze n'a pas été tenu à jour par les lots suivants). Lancé en ligne de commande : il SORT DU
  PROGRAMME avec 0 si tous les contrôles de calibrage passent, 1 si l'un
  échoue, après avoir affiché une ligne par contrôle.
⑥ TRAITEMENT — ① poser le capital simulé, les frais de repli et la graine de
  tirage · ② définir les quinze fonctions · ③ lancé en ligne de commande
  seulement : exécuter `_calibrage`, afficher ses lignes, afficher le verdict,
  et sortir avec 0 ou 1.
⑦ UNITÉ — Les objectifs de gain et les pertes acceptées sont des FRACTIONS,
  jamais des pourcents : 0,040 vaut 4 %. Les taux de réussite et les points
  morts sont des POURCENTS entre 0 et 100. Les gains sont des EUROS, sur un
  capital de 100 000 € par opération. Les durées sont des SÉANCES de bourse,
  sauf la courbe de capital quotidienne qui compte en JOURS DE CALENDRIER.
  Le taux de frais est une FRACTION : 0,0015 vaut 0,15 % de la valeur échangée.
⑧ POURQUOI — Ce module existe pour deux raisons, et la seconde est une règle
  du projet. D'abord, ces mesures avaient déjà été produites le 28-08-2026,
  mais dans des scripts jetables : elles ne vivaient donc nulle part et
  n'étaient pas rejouables. Ensuite, un chiffre qui existe ailleurs ne se
  recopie pas (R-708) : ce module n'écrit aucune des mesures que porte déjà
  `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`, et il va chercher
  le taux de frais chez son propriétaire, `programmes/MODULE_POSITIONS.py`,
  plutôt que de le réécrire.
  Ce module juge des STRATÉGIES et jamais des CONDUITES. Le vocabulaire a été
  figé par Jean-Luc le 22-08-2026 : une STRATÉGIE dit QUOI acheter — ses
  signaux, son univers, son objectif de gain, sa perte acceptée, son horizon —
  tandis qu'une CONDUITE dit QUELLE STRATÉGIE ÉCOUTER quand on ne peut tenir
  qu'une position à la fois (R-509). Aucune fonction de ce fichier ne reçoit
  ni ne compare deux stratégies : elles reçoivent toutes les opérations d'UNE
  seule. Le mot « conduite » n'apparaît nulle part dans ce fichier — vérifié le
  19-09-2026.
  ET LES SEUILS D'UNE STRATÉGIE NE SONT PAS ÉCRITS ICI. L'objectif de gain, la
  perte acceptée et l'horizon arrivent toujours en paramètres, et ce module ne
  lit aucun fichier pour les obtenir : recherche de `cac40_strategies`, de
  `REGISTRE` et de `.csv` dans ce fichier le 19-09-2026, zéro occurrence. Ils
  viennent du registre des stratégies, `donnees/cac40_strategies.csv`, que le
  juge des stratégies lit pour composer la fiche qu'il passe ici, et que
  `programmes/TENIR_LES_POSITIONS.py` désigne comme la source qui fait autorité.
  Exemple : la stratégie C5-ETENDU-10 porte au REGISTRE, règle R-201, un
  objectif de +4 %, une perte acceptée de −2,5 % et 20 séances d'horizon.
⑨ CE QUI CLOCHE —
  ① Le texte d'en-tête annonce « le temoin miroir » parmi ce que le module
  ajoute, et ce témoin n'existe pas. Un témoin miroir est une comparaison à un
  placement exposé au marché exactement quand la stratégie l'est, telle que la
  décrit `etudes/CAHIER_DES_CHARGES_v3_Dim_16-08-2026_16h16.md` ligne 138.
  Mesuré le 19-09-2026 : le mot « miroir » apparaît UNE seule fois dans les
  730 lignes du fichier, dans cette ligne d'annonce, et aucune fonction ne le
  calcule. Un lecteur qui cherche cette mesure dans le module ne la trouvera
  jamais, et il ne saura pas si elle a été retirée ou jamais écrite.
  ② Le capital et les frais sont recopiés d'un module qui les possède. Relevé
  le 19-09-2026 : ce fichier porte `CAPITAL = 100_000.0` et `FRAIS = 300.0`,
  tandis que `programmes/MODULE_POSITIONS.py` porte `CAPITAL = 100_000.0` et
  `FRAIS_TAUX = 0.0015`. Les frais réels ne sont pas un forfait : sur une
  sortie à +4 % avec un capital de 100 000 €, `MODULE_POSITIONS.frais_ordre`
  appelée à l'entrée puis à la sortie rend 306,00 € quand ce fichier en
  retranche 300,00 €, soit 6,00 € d'écart par opération. La fonction
  `point_mort_en_fractions` a été corrigée le 29-08-2026 pour aller chercher
  le taux chez son propriétaire, mais `etalon_hasard` retranchait encore le
  forfait (RÉGLÉ LE 28-09-2026, A-435 ④ : il appelait `mod_positions.pnl_net` ; depuis le 28-10-2026, il joue par `JUGE_DES_STRATEGIES.jouer_une_entree`, qui demande `MODULE_POSITIONS.frais_ordre` pour les deux ordres, comme la stratégie) : mesuré, un aller-retour de 100,00 € à 104,00 € rend 3 694,00 €
  par `MODULE_POSITIONS.pnl_net` et 3 700,00 € par la formule d'`etalon_hasard`.
  L'étalon de hasard était donc comparé à une stratégie dont les gains avaient
  été calculés avec une autre convention de frais (RÉGLÉ LE 28-09-2026). Un chiffre qui existe ailleurs
  ne se recopie pas (R-708).
  ③ Six des quinze fonctions ne sont couvertes par aucun contrôle de calibrage.
  Mesuré le 19-09-2026 en cherchant chaque nom de fonction dans le corps de
  `_calibrage` : `episodes`, `borne_basse_gain`, `etalon_hasard`,
  `courbe_quotidienne`, `_exiger_des_fractions` et `_impossible` n'y
  apparaissent pas, `point_mort` non plus. C'est exactement le défaut que le
  texte de `_calibrage` dit avoir fermé le 29-08-2026 : le texte d'`episodes`
  annonce « 33 episodes retrouves exactement » et ce résultat n'est rejouable
  par aucun contrôle du fichier. (05-11-2026 : `episodes` est retirée (n°106) ;
  sa remplaçante, `observations_independantes` (et, depuis le 21-12-2026, A-1611,
  `compte_des_observations_independantes`, qui en porte le calcul), est éprouvée à vérité connue
  et sur les 100 opérations étalons de C5 par
  `tests/EPREUVES_DES_OBSERVATIONS_INDEPENDANTES_Jeu_05-11-2026.py`, pas par `_calibrage`.)
  ④ Deux fonctions ne sont appelées par personne. Mesuré le 19-09-2026 en
  cherchant chaque nom dans tous les fichiers `.py` de `programmes/` hors ce
  fichier : `courbe_quotidienne` et `glissement` rendent zéro appelant, alors
  que le texte d'en-tête les compte parmi ce que le module apporte. Elles sont
  écrites, elles sont justes, et aucun rapport ne les affiche.
  ⑤ Les seuils de la méthode de jugement sont écrits dans le code et nulle part
  ailleurs. Les 21 séances d'embargo entre deux morceaux de période, les 5
  séances qui séparent deux épisodes (retirées le 05-11-2026 : n°106, lot S_ep), la coupure au sept dixièmes de la période
  et les 5 opérations minimales pour juger une fenêtre vivent tous ici.
  Recherche du mot « embargo » dans `gouvernance/REGISTRE_REGLES.md` le
  19-09-2026 : zéro occurrence. Les seuils PROPRES À UNE STRATÉGIE, eux, sont
  bien reçus en paramètres et jamais écrits ici. Les seuils de la MÉTHODE, non :
  les changer se fait en modifiant ce fichier, sans trace au REGISTRE.
⑩ EFFET — N'ÉCRIT AUCUN FICHIER et ne touche pas au réseau : recherche de
  `open(`, `os.`, `csv`, `json`, `requests`, `socket` et `subprocess` le
  19-09-2026, zéro occurrence. Lancé en ligne de commande, il AFFICHE 26 lignes.
  Aucune de ses fonctions ne modifie les données qu'on lui donne.
⑪ TERMINAISON — Chargé comme bibliothèque, il rend la main après avoir défini
  ses fonctions. Lancé en ligne de commande, il SORT DU PROGRAMME avec le code
  0 si le calibrage passe, 1 sinon. Et un de ses appels peut ne pas revenir :
  `_calibrage` appelle `point_mort_en_fractions`, qui lève une erreur non
  rattrapée quand un seuil reçu n'est pas une fraction.
⑫ DÉFINITIONS
  une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
  une stratégie : une règle qui dit QUOI acheter, avec son objectif de gain, sa perte acceptée et son horizon
  une conduite : la règle qui dit QUELLE STRATÉGIE écouter quand on ne peut
    tenir qu'une position à la fois ; ce module n'en traite aucune
  le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie
    sur l'historique des cours et rend la liste de ses opérations
  le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
  une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
  l'horizon : le nombre de séances pendant lesquelles une position est tenue
    si ni l'objectif de gain ni la perte acceptée ne sont atteints
  l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
    d'acheter, désignées par leur mnémonique
  le registre des stratégies : le fichier `cac40_strategies.csv`, une ligne par stratégie, qui porte leur état civil — identifiant, réglages, résultats connus
  le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, le document qui porte les
    règles numérotées du projet
  le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
  C5-ETENDU-10 : le nom de la stratégie vivante ; ses seuils et son horizon sont lus dans `donnees/cac40_strategies.csv`.
  l'étalon de hasard : le résultat qu'obtiendraient des entrées tirées au sort jouées aux mêmes règles, et auquel la stratégie doit être comparée
  la borne basse : la valeur en dessous de laquelle ne tombe qu'un tirage sur vingt
  la courbe de capital : la valeur qu'aurait eue le portefeuille à la fin de chaque séance de bourse, positions ouvertes comprises
  la fiche : la ligne d'une stratégie au registre des stratégies `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte acceptée, son horizon et son univers
  la graine : le nombre qui fixe la suite de tirages, pour qu'un calcul fondé sur le hasard donne toujours le même résultat
  le calibrage : le contrôle qui rejoue une stratégie déjà mesurée et exige de retrouver son résultat connu avant que le juge des stratégies ne juge quoi que ce soit.
  le glissement : l'écart entre le prix de sortie prévu et le prix réellement obtenu
  un témoin : un jeu de chiffres dont on connaît d'avance le résultat, employé pour prouver qu'un instrument fonctionne avant de s'en servir
  une fenêtre : un morceau de la période, jugé séparément des autres
  une fraction : la façon d'écrire un pourcentage entre 0 et 1 — 0,040 pour +4 % — par opposition au pourcent, qui écrirait 4.0
"""

import random
import statistics
from collections import defaultdict

CAPITAL = 100_000.0
# Le forfait de 300 € (`FRAIS = 300.0`) vivait ici jusqu'au 29-10-2026 : il a disparu (A-550, ÉTUDE 18 S5).
# Les frais se lisent dans le barème daté, par `MODULE_POSITIONS.frais_ordre` ; le forfait historique
# s'y nomme « HIST_FORFAIT_300 ».
GRAINE = 20260828


# ─────────────────────────────────────────────────────────────────────
# LE POINT MORT — le seuil qui remplace tout seuil fixe
# ─────────────────────────────────────────────────────────────────────

def point_mort_en_fractions(tp, sl, mod_positions, valeur, date, bareme=None, capital=CAPITAL):
    """Taux de reussite en dessous duquel la strategie PERD, quoi qu'il arrive.

    CALIBRE sur les deux valeurs de l'ETUDE 11, retrouvees au centieme :
      +4,0 % / -2,5 %  ->  43,08 %   (documente 43,1 %)
      +1,2 % / -1,0 %  ->  59,09 %   (documente 59,1 %)

    POURQUOI IL REMPLACE UN SEUIL FIXE : un taux de 55 % est excellent a
    +5 %/-2 % et ruineux a +1,2 %/-1 %. Juger toutes les strategies sur le meme
    nombre n'a aucun sens — c'est le defaut qu'A-280 a revele.

    ① RÔLE — Donner à chaque stratégie SON propre seuil de réussite, calculé
      depuis ses réglages, pour remplacer le seuil unique qui servait avant. Sans
      ce chiffre, un taux de réussite nu ne veut rien dire : 55 % de réussite est
      excellent avec un objectif de +5 % et une perte acceptée de −2 %, et
      ruineux avec +1,2 % et −1 %. Mesuré le 19-09-2026 : les mêmes frais
      forfaitaires donnent 43,08 % pour le couple +4,0 % / −2,5 % et 59,09 %
      pour le couple +1,2 % / −1,0 %.
    ② CONTEXTE D'APPEL — Trois appelants depuis la décision de Jean-Luc du
      29-10-2026 à 21h28 (« A » : le point mort moyen des opérations jouées).
      ① `point_mort_des_operations`, ci-dessous, une fois par opération qu'on lui
      donne ; elle-même est appelée par `juger` de
      `programmes/JUGE_DES_STRATEGIES.py` (une fois par stratégie jugée) et par
      `point_mort_en_pourcents` de
      `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py`, qui convertit
      des pourcents en fractions ; ce programme TOURNE CHAQUE SOIR (pas « Mesurer
      la performance » de `.github/workflows/collecte_abc.yml`). Le calcul ne vit
      qu'à un seul endroit (R-708).
      ② `point_mort_pire_cas`, une fois par valeur de l'univers qu'on lui donne ;
      elle n'est plus appelée que par `_calibrage` (gardée pour comparaison).
      ③ `_calibrage`, pour vérifier que les résultats connus sont toujours
      retrouvés.
    ③ ENTRÉE — `tp` : l'objectif de gain, en FRACTION, 0.040 pour +4 % ·
      `sl` : la perte acceptée, en FRACTION et en valeur positive, 0.025 pour
      −2,5 % · `mod_positions` : `programmes/MODULE_POSITIONS.py`, qui chiffre les
      frais (`frais_ordre`) · `valeur` et `date` : la valeur achetée et le jour de
      l'achat, parce que la taxe sur les transactions financières dépend de l'une et
      de l'autre (A-550) · `bareme` : le nom d'un barème, None pour le barème réel ·
      `capital` : la somme engagée par opération, 100 000 € par défaut, aucun
      appelant ne la change.
    ④ CONDITIONS D'ENTRÉE — `tp` et `sl` doivent être des fractions strictement
      inférieures à 1 en valeur absolue, sans quoi la fonction lève. Le résultat
      doit tomber entre 0 et 100, sans quoi elle lève aussi. `mod_positions` doit
      porter `frais_ordre(quantite, prix, valeur, date, sens, bareme)`.
    ⑤ SORTIE — UNE valeur : le point mort, un pourcentage entre 0 et 100.
      Exemples relevés le 29-10-2026 : 43,08 pour 0.040 et 0.025 sous le forfait
      historique de 300 € ; 32,86 pour 0.05 et 0.02 au courtage seul de 0,15 % ;
      49,25 pour 0.040 et 0.025 sous le barème réel, sur une valeur taxée en 2026
      (ÉTUDE 18, S3).
      [rend: 1]
    ⑥ TRAITEMENT — ① faire respecter le contrat d'unité annoncé par le nom ·
      ② calculer les frais SÉPARÉMENT pour la sortie au gain et pour la sortie au
      stop, puisqu'ils sont proportionnels à la valeur échangée, l'achat et la vente
      le même jour (la taxe se lit à l'achat) · ③ rendre la part que la perte
      représente dans la somme du gain et de la perte, exprimée en pourcents ·
      ④ refuser un résultat hors de l'intervalle 0 à 100.
    ⑦ UNITÉ — `tp` et `sl` sont des FRACTIONS. `capital` et les frais sont des
      EUROS. Le résultat est un POURCENTAGE entre 0 et 100.
    ⑧ POURQUOI — Le nom porte l'unité, et ce n'est pas de la décoration. Deux
      fonctions ont porté le nom `point_mort`, pris les deux mêmes arguments, et
      attendu des unités OPPOSÉES : celle-ci en fractions, celle de
      `MESURER_LA_PERFORMANCE` en pourcents. Croisées, elles rendaient 38,51 %
      au lieu de 43,08 % — un chiffre plausible, silencieux et faux. Cowork a
      reproduit le croisement le 13-09-2026, et le nom a été allongé ce jour-là.
      Les deux branches de frais existent parce qu'une sortie au gain coûte plus
      cher qu'une sortie au stop : les frais sont proportionnels à la valeur
      échangée, et appliquer ceux de la branche gagnante aux deux donnait
      32,96 % au lieu de 32,86 %. Ce défaut a été trouvé le 29-08-2026, alors
      que 300 € étaient écrits en dur ici pendant que `MODULE_POSITIONS`
      appliquait 0,15 % à l'entrée et à la sortie.
    ⑨ CE QUI CLOCHE —
      ① (RÉGLÉ LE 29-10-2026, A-550) Le repli muet sur un forfait de 300 € quand
      aucun module de positions n'était donné a disparu : le module est exigé.
      ② Le paramètre `capital` ne sert à rien au résultat. Il apparaît au
      numérateur et au dénominateur de la même fraction : mesuré le 19-09-2026,
      le couple 0.040 et 0.025 rend 43,08 % avec 100 000 € et 43,08 % avec
      10 000 €, frais forfaitaires identiques. Un lecteur qui voit ce paramètre
      croit pouvoir régler quelque chose qui ne bouge pas.
      ③ (RÉGLÉ LE 29-10-2026, A-550) Le forfait de 300 € recopié ici a disparu ; il
      se nomme « HIST_FORFAIT_300 » dans le barème, et ne sert qu'à refaire les
      chiffres anciens.
      ④ Le point mort se calcule pour UNE valeur à UNE date : une stratégie qui
      achète des valeurs taxées et d'autres non a un point mort par valeur.
      `point_mort_pire_cas` choisit la plus chère ; `point_mort_des_operations`
      fait la moyenne des opérations jouées, chacune à sa valeur et à sa date —
      la méthode choisie par Jean-Luc le 29-10-2026 à 21h28 (« A »).
    ⑩ EFFET — Aucun : elle calcule. Aucun fichier, aucun réseau, aucune donnée
      modifiée par elle. Elle EXÉCUTE la fonction `frais_ordre` du module qu'on
      lui passe, trois fois par appel (l'achat, la vente au gain, la vente au
      stop) ; au premier appel, ce module lit le barème des frais.
    ⑪ TERMINAISON — Rend la main avec un pourcentage dans le cas normal. PEUT
      LEVER, et dans les deux cas l'erreur remonte à l'appelant : sur un seuil
      qui n'est pas une fraction, sur un résultat hors de 0 à 100, sur un module
      sans `frais_ordre` (`RuntimeError`), et ce que lève `frais_ordre`
      (`ValueError`, `LookupError` : barème inconnu, valeur ou année absente de la
      liste des valeurs taxées). Un de ses appels peut ne pas revenir :
      `_exiger_des_fractions` et `_impossible` lèvent toutes deux.
      [sort: non]
    ⑫ DÉFINITIONS
      le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
      une fraction : la façon d'écrire un pourcentage entre 0 et 1 — 0,040 pour
        +4 % — par opposition au pourcent, qui écrirait 4.0
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      une stratégie : une règle qui dit QUOI acheter, avec son objectif de gain,
        sa perte acceptée et son horizon
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
    
      Cowork : le relecteur du projet, qui clone le dépôt, casse le code et rend ses cassures par écrit
      PRODUCTION : l etat d une strategie dont le seuil d operations est atteint et les resultats conformes, donc exploitee.
      l'objectif de gain : le pourcentage de hausse à partir duquel la position se referme sur un gain
      la perte acceptée : le pourcentage de baisse à partir duquel la position se referme sur une perte
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    _exiger_des_fractions(tp, sl)
    # LES FRAIS VIENNENT DU MODULE QUI LES POSSEDE, jamais d'un nombre recopie (R-708).
    # LES DEUX BRANCHES N'ONT PAS LES MEMES FRAIS : une sortie au gain coute plus cher
    # qu'une sortie au stop, puisque les frais sont proportionnels a la valeur echangee
    # (29-08-2026 : appliquer les frais de la branche gagnante aux deux donnait 32,96 % au
    # lieu de 32,86). Depuis le 29-10-2026 (A-550), la taxe sur les transactions
    # financieres s'ajoute a l'achat d'une valeur taxee : le point mort depend donc de la
    # valeur et de la date.
    # Le point mort passe par `frais_ordre`, ordre par ordre, et non par `frais_aller_retour` :
    # il suppose une revente un AUTRE jour que l'achat, donc la taxe payée — le cas le plus
    # cher. Un achat revendu le jour même (exonéré) coûte moins : le point mort est prudent.
    _fo = getattr(mod_positions, "frais_ordre", None)
    if not callable(_fo):
        raise RuntimeError("point_mort_en_fractions : le module des positions doit exposer frais_ordre "
                           "(aucun forfait de repli : A-550, ÉTUDE 18 S5)")
    q = capital / 100.0                      # prix d'entree normalise
    f_achat = _fo(q, 100.0, valeur, date, "achat", bareme)
    f_gain = f_achat + _fo(q, 100.0 * (1 + tp), valeur, date, "vente", bareme)
    f_perte = f_achat + _fo(q, 100.0 * (1 - sl), valeur, date, "vente", bareme)
    gain = capital * tp - f_gain
    perte = capital * sl + f_perte
    return _impossible(100.0 * perte / (gain + perte), tp, sl)


def point_mort_pire_cas(tp, sl, univers, date, mod_positions, bareme=None):
    """Le point mort de la valeur la plus chère d'un univers, à une date.

    ① RÔLE — Donner UN point mort à une stratégie dont les valeurs ne coûtent pas
      toutes la même chose : depuis la taxe sur les transactions financières (A-550),
      acheter Bouygues coûte 400 € de plus qu'acheter Airbus.
    ② CONTEXTE D'APPEL — PLUS APPELÉE PAR LE JUGE NI PAR LA MESURE DEPUIS LA DÉCISION
      DU 29-10-2026 ; GARDÉE POUR COMPARAISON. Jean-Luc a répondu « A » (message reçu à
      21h28) à la question « Avec quel point mort juger les stratégies aux vrais frais ?
      A : chaque trade compte la taxe qu'il a vraiment payée (barre 48,70 % pour
      C5E10-QA-V1) ; B : on suppose que chaque trade a payé la taxe la plus chère,
      400 € (49,25 %) » : `juger` de `programmes/JUGE_DES_STRATEGIES.py` et
      `point_mort_en_pourcents` de
      `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py` appellent désormais
      `point_mort_des_operations`. Seul appelant restant : `_calibrage`, qui vérifie
      qu'elle retient la valeur taxée. Rien ne se supprime sans accord.
    ③ ENTRÉE — `tp`, `sl` : en FRACTIONS · `univers` : les valeurs de la stratégie
      (mnémoniques ou noms) · `date` : « AAAA-MM-JJ », le jour dont on prend le
      barème · `mod_positions` : `programmes/MODULE_POSITIONS.py` · `bareme` : None
      pour le barème réel.
    ④ CONDITIONS D'ENTRÉE — `univers` n'est pas vide ; chaque valeur figure dans la
      liste des valeurs taxées de l'année de `date`.
    ⑤ SORTIE — DEUX valeurs : le point mort le plus haut, en pourcents, et la valeur
      qui le donne.
      [rend: 2]
    ⑥ TRAITEMENT — ① calculer le point mort de chaque valeur à la date ·
      ② garder le plus haut, et la première valeur qui l'atteint dans l'ordre de
      l'univers.
    ⑦ UNITÉ — Seuils en FRACTIONS ; résultat en POURCENTS.
    ⑧ POURQUOI — Choix de méthode PESSIMISTE, dans l'esprit de R-602 (on suppose le
      pire) : le verdict C7 compare la borne basse du taux de réussite à ce point mort,
      et une stratégie qui ne passe qu'avec les frais de ses valeurs les moins chères
      ne passe pas. Exemple : C5-ETENDU-10, +4 % / −2,5 %, univers de dix valeurs dont
      neuf taxées en 2026 — 49,25 % (taxée) au lieu de 43,08 % (forfait d'avant).
      CE CHOIX N'A PAS ÉTÉ RETENU : le 29-10-2026 à 21h28, Jean-Luc a choisi l'autre
      méthode, les frais des opérations réellement jouées (`point_mort_des_operations`).
    ⑨ CE QUI CLOCHE — La date fixe le barème de TOUTES les opérations : une stratégie
      jugée sur 2024-2026 au barème de 2026 compte 0,4 % de taxe là où ses achats de
      2024 n'en payaient que 0,3 %. Le point mort est donc un peu plus haut que celui
      des opérations d'avant le 01-04-2025.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` sur un univers vide, et ce que lève
      `point_mort_en_fractions`.
      [sort: non]
    """
    if not univers:
        raise ValueError("point_mort_pire_cas : univers vide")
    pire, qui = None, None
    for v in univers:
        pm = point_mort_en_fractions(tp, sl, mod_positions, v, date, bareme)
        if pire is None or pm > pire:
            pire, qui = pm, v
    return pire, qui


def point_mort_des_operations(tp, sl, operations, mod_positions, bareme=None):
    """Le point mort moyen des opérations jouées, chacune à SA valeur et à SA date d'achat.

    ① RÔLE — Donner UN point mort à une stratégie dont les opérations n'ont pas toutes
      coûté la même chose : depuis la taxe sur les transactions financières (A-550),
      acheter Bouygues coûte 400 € de plus qu'acheter Airbus, et la taxe valait 0,3 %
      avant le 01-04-2025 et 0,4 % depuis. Chaque opération compte la taxe qu'elle a
      payée ; le point mort de la stratégie est la moyenne de ces points morts.
    ② CONTEXTE D'APPEL — `juger` de `programmes/JUGE_DES_STRATEGIES.py`, une fois par
      stratégie jugée, sur les opérations jugées ; `point_mort_en_pourcents` de
      `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py`, chaque soir, une fois
      par stratégie et par comptabilité, sur les lignes du journal des trades de cette
      stratégie et de cette comptabilité ; `_calibrage`, une fois.
    ③ ENTRÉE — `tp`, `sl` : l'objectif de gain et la perte acceptée, en FRACTIONS
      (0.040 et 0.025 pour +4 % et −2,5 %) · `operations` : une liste d'opérations, chacune
      un dictionnaire qui porte au moins `valeur` (mnémonique ou nom, « BOUYGUES »,
      « UNIBAIL_RODAMCO ») et `date_entree` (« AAAA-MM-JJ », le jour de l'ACHAT, celui où
      la taxe frappe) — les autres clés sont ignorées · `mod_positions` :
      `programmes/MODULE_POSITIONS.py` · `bareme` : le nom d'un barème, None pour le
      barème réel.
    ④ CONDITIONS D'ENTRÉE — `operations` n'est pas vide ; chaque opération porte
      `valeur` et `date_entree` ; chaque valeur figure dans la liste des valeurs taxées
      de l'année de sa date d'achat.
    ⑤ SORTIE — UNE valeur : le point mort moyen, un pourcentage entre 0 et 100.
      Exemples recalculés à la main le 29-10-2026, +4 % / −2,5 %, barème réel :
      Airbus le 27-07-2026 (non taxée) 43,08 % et Bureau Veritas le même jour (taxée
      0,4 %) 49,25 % donnent 46,17 % ; les 51 opérations de C5E10-QA-V1 rejouées par la
      remesure du 29-10-2026 donnent 48,7031 %, les 89 de C5E10-OBS-V1 47,9832 %.
      [rend: 1]
    ⑥ TRAITEMENT — ① refuser une liste vide · ② pour chaque opération, demander à
      `point_mort_en_fractions` le point mort à sa valeur et à sa date d'achat, sous le
      barème donné (le calcul n'est jamais recopié ici, R-708) · ③ rendre la moyenne
      arithmétique, chaque opération pesant autant.
    ⑦ UNITÉ — Seuils en FRACTIONS ; résultat en POURCENTS.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC DU 29-10-2026, message reçu à 21h28 : « A » à la
      question « Avec quel point mort juger les stratégies aux vrais frais ? A : chaque
      trade compte la taxe qu'il a vraiment payée (barre 48,70 % pour C5E10-QA-V1) ; B :
      on suppose que chaque trade a payé la taxe la plus chère, 400 € (49,25 %). »
      Jusque-là, `point_mort_pire_cas` prenait la valeur la plus chère de l'univers au
      barème du dernier achat : une opération de 2024 (taxe 0,3 %) ou sur Airbus (pas
      de taxe) y était jugée comme si elle avait payé 400 €. La moyenne est juste
      parce que le point mort est, à une opération près, une moyenne lui-même : la
      stratégie ne perd pas d'argent tant que son taux de réussite dépasse la part
      moyenne de la perte dans gain + perte. Mesuré sur la remesure du 29-10-2026
      (C5E10-QA-V1, 51 opérations, 32 gagnantes, borne basse de Wilson 49,02 % —
      49,02496 rendu par `wilson_borne_basse` de la mesure, relecture de Cowork du
      29-10-2026, tour 3, défaut 3) : pire cas 49,25 % (ne passe
      pas), moyenne 48,70 % (passe).
    ⑨ CE QUI CLOCHE —
      ① L'exonération d'un achat revendu le jour même (pas de taxe) n'entre PAS dans ce
      point mort : `point_mort_en_fractions` suppose toujours la taxe payée à l'achat
      d'une valeur taxée. Cette exonération est déjà dans les gains de l'opération
      (`MODULE_POSITIONS.frais_aller_retour`) ; le point mort reste un peu prudent pour
      ces opérations-là.
      ② Une stratégie SANS opération n'a pas de point mort : la fonction lève, et c'est
      à l'appelant de ne pas en écrire (la mesure laisse la case vide et dit
      « echantillon insuffisant »).
      ③ Chaque opération pèse autant, ce qui suppose la même somme engagée (100 000 €)
      et les mêmes seuils pour toutes. Sous cette condition, la moyenne des points
      morts est EXACTEMENT le point mort des frais d'achat moyens : les frais d'achat
      s'annulent dans gain + perte, qui ne dépend donc pas de la valeur. Mesuré le
      29-10-2026 : Airbus et Bureau Veritas au 27-07-2026 donnent 46,16540194907746 par
      les deux chemins. Ce n'est plus vrai si un barème faisait dépendre les frais de
      VENTE de la valeur.
      ④ Le barème est celui que l'appelant donne (le barème des verdicts), pas celui
      que le journal des trades écrit dans sa colonne `bareme_reel` : la première ligne
      du journal (Bureau Veritas, 27-07-2026, payée au forfait historique de 300 €) est
      jugée comme si elle avait payé le barème des verdicts.
    ⑩ EFFET — Aucun : elle calcule. Elle EXÉCUTE `frais_ordre` du module des positions
      trois fois par opération, à travers `point_mort_en_fractions`.
    ⑪ TERMINAISON — Rend la main ; lève `ValueError` sur une liste vide ou une opération
      sans `valeur` ou sans `date_entree`, et ce que lève `point_mort_en_fractions`
      (dont `FraisNonChiffrables`, un cas de `LookupError`, quand une valeur manque à
      la liste de son année). Un de ses appels peut ne pas revenir :
      `point_mort_en_fractions` lève.
      [sort: non]
    ⑫ DÉFINITIONS
      le point mort : le taux de réussite en dessous duquel une stratégie perd de l'argent
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ;
        aucun ordre réel n'est jamais passé
      la taxe sur les transactions financières : 0,3 % puis 0,4 % (depuis le 01-04-2025)
        de la somme achetée, à l'achat d'une valeur française de plus d'un milliard
        d'euros de capitalisation, listée chaque année
      l'impôt sur les opérations de bourse : jusqu'au 31-12-2007 (A-1645), 0,3 % de l'ordre
        moins 23 €, à l'achat ET à la vente, pour toute action. Il relève le point mort : à
        +4 % / −2,5 % sur Renault, 51,66 % en 2005 contre 43,08 % en 2008
    """
    if not operations:
        raise ValueError("point_mort_des_operations : aucune opération — une stratégie sans opération "
                         "n'a pas de point mort (décision de Jean-Luc du 29-10-2026, méthode A)")
    pms = []
    for o in operations:
        v, d = o.get("valeur"), o.get("date_entree")
        if not v or not d:
            raise ValueError(f"point_mort_des_operations : opération sans valeur ou sans date d'achat : {o!r}")
        pms.append(point_mort_en_fractions(tp, sl, mod_positions, v, d, bareme))
    return sum(pms) / len(pms)


def _exiger_des_fractions(tp, sl):
    """LE NOM DECLARE DES FRACTIONS — ON LE FAIT RESPECTER.

    Y1 de Cowork, 13-09-2026 : le nom ferme la moitie silencieuse **par
    convention**, et une convention ne leve pas. `point_mort_en_fractions(4.0,
    2.5)` rendait encore 38,51 % — plausible, faux, muet.
    Ce n est pas un seuil arbitraire : c est le CONTRAT que la signature annonce.
    Un objectif exprime en fraction vaut 0,040 pour +4 % ; 4.0 signifierait
    +400 %, qu aucune strategie de ce systeme n emploie. **Faire respecter un
    contrat declare n est pas poser un seuil.**

    ① RÔLE — Faire tomber tout de suite un appel dont les seuils sont écrits
      dans la mauvaise unité, au lieu de le laisser rendre un chiffre plausible
      et faux. Sans elle, `point_mort_en_fractions(4.0, 2.5)` rendait 38,51 %
      quand la bonne réponse est 43,08 % : cinq points d'écart, aucune erreur
      affichée, et un rapport qui se lit comme les autres.
    ② CONTEXTE D'APPEL — Un seul appelant : `point_mort_en_fractions`, en toute
      première ligne, avant le moindre calcul. Aucun appel depuis un autre
      programme — recherche dans tous les fichiers `.py` de `programmes/` le
      19-09-2026, zéro ligne hors de ce fichier.
    ③ ENTRÉE — `tp` : l'objectif de gain tel que l'appelant l'a reçu ·
      `sl` : la perte acceptée telle que l'appelant l'a reçue. L'unique appelant
      transmet les deux sans les modifier.
    ④ CONDITIONS D'ENTRÉE — Aucune. Une valeur `None` est acceptée et ignorée ;
      une valeur non convertible en nombre fait lever la conversion elle-même.
    ⑤ SORTIE — Ne rend rien. Elle lève, ou elle laisse passer.
      [rend: rien]
    ⑥ TRAITEMENT — ① prendre tour à tour `tp` puis `sl` · ② ignorer la valeur
      si elle vaut `None` · ③ la convertir en nombre et prendre sa valeur
      absolue · ④ lever si cette valeur atteint ou dépasse 1,0, en nommant le
      paramètre fautif et en indiquant la fonction à employer pour des
      pourcents. Depuis le 02-12-2026 (A-1150) : la perte acceptée seule, et
      seulement au-delà de 1,0.
    ⑦ UNITÉ — Elle contrôle que les valeurs reçues sont des FRACTIONS, c'est-à-dire
      strictement comprises entre −1 et 1 hors bornes.
    ⑧ POURQUOI — Un nom de fonction est une convention, et une convention ne
      lève pas. Deux fonctions du dépôt ont porté le même nom `point_mort`, pris
      les deux mêmes arguments et attendu des unités opposées ; Cowork a croisé
      les deux le 13-09-2026 et obtenu 38,51 %, un chiffre que rien n'aurait
      arrêté. Allonger le nom rendait l'erreur moins probable ; cette fonction
      la rend impossible au-dessus de 1,0.
    ⑨ CE QUI CLOCHE —
      ⓪ (02-12-2026, A-1150, E1-D4) ELLE NE GARDE PLUS L'OBJECTIF : un objectif
      de 100 % ou plus est une décision de Jean-Luc, pas une erreur d'unité ; un
      appel qui passerait 4.0 pour +4 % en objectif n'est plus arrêté ici. La
      perte acceptée n'est refusée qu'au-delà de 1,0 (100 % pile admis).
      ① Elle ne ferme que la moitié bruyante, et le fichier le dit déjà en
      commentaire sans que ce soit fermé. Un objectif de +0,9 % écrit `0.9` au
      lieu de `0.009` ne déclenche rien. Mesuré le 19-09-2026 avec les frais
      forfaitaires : le couple `0.9` et `0.5` rend 35,93 % là où le couple
      `0.009` et `0.005` rend 57,14 %. Vingt et un points d'écart, aucun mot.
      ② Elle n'est appelée que par une seule des trois fonctions qui reçoivent
      un objectif et une perte. Mesuré le 19-09-2026 : `etalon_hasard(ops,
      cours, univers, 4.0, 2.5, 5, module)` est acceptée sans broncher et rend
      un taux de réussite médian de 100,0 %, parce qu'un objectif de +400 % avec
      une perte acceptée de 250 % ne se touche jamais. Le contrat d'unité est
      donc fermé pour le point mort et ouvert pour l'étalon de hasard.
      ③ Aucun contrôle de calibrage ne la fait tomber. Recherche du nom
      `_exiger_des_fractions` dans le corps de `_calibrage` le 19-09-2026 :
      absent. Le jour où la comparaison serait retirée, les 23 contrôles
      passeraient toujours.
    ⑩ EFFET — Aucun : elle lit deux nombres. Aucun fichier, aucun réseau,
      aucune donnée modifiée, rien d'affiché.
    ⑪ TERMINAISON — Rend la main sans rien rendre quand les deux valeurs sont
      des fractions. LÈVE sinon, et l'erreur remonte telle quelle jusqu'à
      l'appelant du point mort. Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      une fraction : la façon d'écrire un pourcentage entre 0 et 1 — 0,040 pour
        +4 % — par opposition au pourcent, qui écrirait 4.0
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      une stratégie : une règle qui dit QUOI acheter, avec son objectif de gain,
        sa perte acceptée et son horizon
    
      Cowork : le relecteur du projet, qui clone le dépôt, casse le code et rend ses cassures par écrit
      l'objectif de gain : le pourcentage de hausse à partir duquel la position se referme sur un gain
      l'étalon de hasard : le résultat qu'obtiendraient des entrées tirées au sort jouées aux mêmes règles, et auquel la stratégie doit être comparée
      la perte acceptée : le pourcentage de baisse à partir duquel la position se referme sur une perte
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    # LA LIMITE DE CETTE GARDE, NOMMEE PAR COWORK LE 13-09-2026 ET NON FERMEE :
    # elle n attrape qu un croisement AU-DESSUS de 1,0. En dessous, rien ne se
    # declenche — un objectif ecrit « +0,8 % » passe pour une fraction et rend
    # 43,07 % au lieu de 64,32 %. **Vingt et un points d ecart, sans un mot.**
    # ET LE DETAIL QUI REND CE CAS VICIEUX : 43,07 est le voisinage exact du
    # point mort des strategies vivantes, 43,08. **La valeur fausse tombe sur le
    # chiffre que tout le monde reconnait comme normal.**
    # Le voisinage est habite : six strategies du registre portent deja un seuil
    # sous 1 %. Aucune n est vivante aujourd hui, et aucun appel croise n existe
    # dans le code — c est une limite nommee, pas un defaut actif.
    # CE QUI LA FERMERAIT VRAIMENT : que l unite voyage DANS LA VALEUR, pas
    # seulement dans le nom de la fonction. Ce n est pas une ligne, c est un
    # changement de type, et il n a pas ete fait.
    # DEPUIS LE 02-12-2026 (BACKLOG A-1150, décision de Jean-Luc à 13h29 : « Aucune borne haute pour l'objectif ; le
    # stop limité à 100 % » ; défaut E1-D4 : un objectif de +150 % faisait lever la mesure du soir pour TOUTES les
    # fiches) : l'OBJECTIF n'est plus contrôlé ici — 1,5 est une fraction légitime (+150 %), et la garde ne peut plus
    # distinguer « +150 % » de « 1.5 écrit pour 1,5 % ». La PERTE ACCEPTÉE reste gardée, au-delà de 1,0 seulement :
    # 1,0 (100 %, qui vaut « sans stop ») est admis ; au-delà, la fiche est refusée à l'entrée (critère A5 du contrat).
    for nom, v in (("sl", sl),):
        if v is not None and abs(float(v)) > 1.0:
            raise ValueError(
                f"{nom}={v} n est pas une FRACTION : cette fonction attend 0.040 "
                f"pour +4 %, pas 4.0. Pour des seuils en POURCENTS, employer "
                f"MESURER_LA_PERFORMANCE.point_mort_en_pourcents().")


class PointMortImpossible(ValueError):
    """Le point mort calculé sort de [0 ; 100] : la stratégie est impossible à chiffrer (objectif sous les frais).

    ① RÔLE — Distinguer « point mort impossible » de toute autre ValueError (barème corrompu, nature inconnue…).
    ② CONTEXTE D'APPEL — Levée par `_impossible` (ce module) et par `_refuser_l_impossible` de MESURER_LA_PERFORMANCE ;
      attrapée par `ligne` de MESURER (stratégie mise à part) et par `objectif_sous_les_frais` du contrat (critère A8).
    ③ ENTRÉE — Le motif, en texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune (exception).
      [rend: 0]
    ⑥ TRAITEMENT — Celui de ValueError, dont elle hérite : tout appelant qui attrapait ValueError l'attrape encore.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — 02-12-2026, épreuve longue BaremeFrais (passage 46901992055, E11bis) : la mesure du lot SORTIR attrapait
      TOUTE ValueError ; un barème corrompu était alors écrit « non chiffrable » au lieu de lever (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — —
      [sort: non]
    """


def _impossible(r, tp, sl):
    """Un point mort hors de [0 ; 100] est impossible — Y1 de Cowork, 13-09-2026.
    ICI, tp et sl sont des FRACTIONS : 0.040 et 0.025. Passer 4.0 et 2.5 rend
    38,51 — plausible, silencieux, et faux. La garde est la meme des deux cotes.

    ① RÔLE — Refuser un point mort qui ne peut pas exister, au lieu de le
      laisser descendre dans un rapport. Un point mort est un taux de réussite :
      il vit entre 0 et 100. Un croisement d'unités peut en produire un à
      500,69 %, et ce chiffre-là doit arrêter le calcul plutôt que s'afficher.
    ② CONTEXTE D'APPEL — Un seul appelant, `point_mort_en_fractions`, sur ses
      deux branches de sortie : celle qui calcule les frais chez le module des
      positions et celle qui retombe sur le forfait. Aucun appel depuis un autre
      programme — recherche dans tous les fichiers `.py` de `programmes/` le
      19-09-2026, zéro ligne hors de ce fichier.
    ③ ENTRÉE — `r` : le point mort qui vient d'être calculé, en pourcents ·
      `tp` : l'objectif de gain, repris tel quel pour pouvoir le nommer dans le
      message d'erreur · `sl` : la perte acceptée, pour la même raison.
      L'unique appelant transmet les trois sans les modifier.
    ④ CONDITIONS D'ENTRÉE — Aucune. Une valeur `None` est acceptée et rendue
      telle quelle.
    ⑤ SORTIE — UNE valeur, et sous deux formes selon la branche : `None` si on
      lui a passé `None`, sinon le nombre reçu, inchangé.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre `None` si la valeur reçue est `None` · ② lever si
      la valeur sort de l'intervalle 0 à 100, en affichant le point mort avec
      deux décimales, les deux seuils reçus, et le rappel que les seuils sont
      ici des fractions · ③ sinon rendre la valeur telle quelle.
    ⑦ UNITÉ — `r` est un POURCENTAGE entre 0 et 100. `tp` et `sl` sont des
      FRACTIONS, et ne servent qu'à composer le message d'erreur.
    ⑧ POURQUOI — Un croisement d'unités produit deux sortes de fautes, et une
      seule se voit. Cowork l'a mesuré le 13-09-2026 en croisant les deux
      fonctions homonymes du dépôt : dans un sens le résultat est 500,69 %,
      absurde, et il crie ; dans l'autre il est 38,51 %, plausible, et il se
      tait. Cette garde ferme la moitié bruyante. La moitié silencieuse est
      fermée ailleurs, par le contrôle d'unité des seuils.
      La même garde existe à l'identique dans
      `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py` sous le nom
      `_refuser_l_impossible`, parce que les deux chemins de calcul devaient
      être fermés des deux côtés.
    ⑨ CE QUI CLOCHE —
      ① La garde est écrite deux fois dans le dépôt. Relevé le 19-09-2026 :
      `_impossible` ici et `_refuser_l_impossible` dans
      `MESURER_LA_PERFORMANCE`, même intervalle, même levée, messages
      différents. Deux implémentations d'une même chose divergent toujours
      (R-708) : corriger l'intervalle ici ne le corrigerait pas là-bas.
      ② L'intervalle accepté est plus large que ce qui a un sens. Un point mort
      de 0 % ou de 100 % passe, alors qu'aucune stratégie du projet n'en
      approche : les deux points morts documentés de l'ÉTUDE 11 valent 43,08 %
      et 59,09 %, mesurés le 19-09-2026. La garde attrape les fautes d'un
      facteur cent, pas celles d'un facteur dix.
      ③ Aucun contrôle de calibrage ne la fait tomber. Recherche du nom
      `_impossible` dans le corps de `_calibrage` le 19-09-2026 : absent. Les 23
      contrôles passeraient toujours si la comparaison était retirée.
    ⑩ EFFET — Aucun : elle compare un nombre. Aucun fichier, aucun réseau,
      aucune donnée modifiée, rien d'affiché.
    ⑪ TERMINAISON — Rend la main dans le cas normal. LÈVE quand la valeur sort
      de 0 à 100, et l'erreur remonte jusqu'à l'appelant du point mort. Aucun
      de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      une fraction : la façon d'écrire un pourcentage entre 0 et 1 — 0,040 pour
        +4 % — par opposition au pourcent, qui écrirait 4.0
    
      Cowork : le relecteur du projet, qui clone le dépôt, casse le code et rend ses cassures par écrit
      l'objectif de gain : le pourcentage de hausse à partir duquel la position se referme sur un gain
      l'ÉTUDE 11 : l'étude datée du projet qui fixe la méthode de jugement des stratégies
      la perte acceptée : le pourcentage de baisse à partir duquel la position se referme sur une perte
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    if r is None:
        return None
    if not (0.0 <= r <= 100.0):
        raise PointMortImpossible(
            f"point mort impossible : {r:.2f} % pour tp={tp} sl={sl}. "
            f"ICI les seuils sont des FRACTIONS (0.040), pas des pourcents (4.0).")
    return r


def wilson_bas(n, wr_pct, z=1.96):
    """Borne basse de l'intervalle de Wilson : ce qu'on peut affirmer AU PIRE.

    ELLE VIT ICI ET NON DANS LE JUGE DES STRATÉGIES. Ecrite d'abord dans l'orchestrateur le
    29/08, alors que son propre en-tete dit « le juge des stratégies n'implemente aucune de ces
    mesures : il APPELLE » (R-708). Une mesure statistique n'a rien a faire dans
    le programme qui orchestre — et ici elle a de surcroit un calibrage.

    POURQUOI ELLE EST OBLIGATOIRE : un taux nu ne dit rien sans le nombre
    d'operations qui le porte. 58,3 % sur DOUZE operations, c'est sept gagnantes
    sur douze — borne basse 32,0 %, SOUS un point mort de 32,9. Le meme taux sur
    vingt-et-une operations donne 36,5 %, au-dessus. Le rapport affichait
    « +25,3 points de marge » et laissait croire a une marge confortable, alors
    que le cas defavorable etait perdant.
    L'ETUDE 11 l'exige — « la borne basse de Wilson confrontee au point mort de
    la strategie » — et elle n'etait pas branchee.

    ① RÔLE — Transformer un taux de réussite nu en un taux qu'on peut affirmer
      au pire, compte tenu du nombre d'opérations qui le porte. C'est ce chiffre,
      et non le taux observé, qui se compare au point mort. Mesuré le
      19-09-2026 : sept opérations gagnantes sur douze donnent 58,33 % de
      réussite et une borne basse de 31,95 %, sous un point mort de 32,86 % ;
      le même taux sur vingt et une opérations donne une borne basse de 36,47 %,
      au-dessus.
    ② CONTEXTE D'APPEL — Trois appelants. ① `fenetres_glissantes`, une fois par
      fenêtre jugeable, pour dire si cette fenêtre tient face au point mort.
      ② `programmes/JUGE_DES_STRATEGIES.py`, à la main, une fois sur la partie jamais vue
      de la coupure en deux. ③ `_calibrage`, quatre fois.
    ③ ENTRÉE — `n` : le nombre d'opérations sur lequel le taux a été calculé ·
      `wr_pct` : le taux de réussite en pourcents, et il faut lui passer la
      valeur EXACTE et non l'arrondi d'affichage · `z` : le nombre d'écarts
      types qui fixe le niveau de confiance, 1.96 par défaut ; aucun appelant ne
      le change.
    ④ CONDITIONS D'ENTRÉE — Aucune : un nombre d'opérations nul ou négatif rend
      `None` au lieu de lever. Mais le taux doit être EXACT, sinon la borne est
      fausse d'un dixième : sept sur douze vaut 58,333 et non 58,3.
    ⑤ SORTIE — UNE valeur, et sous deux formes selon la branche : `None` quand
      le nombre d'opérations est nul, absent ou inférieur à 1 ; sinon la borne
      basse en pourcents. Exemples mesurés le 19-09-2026 : 31,95 pour sept sur
      douze, 36,47 pour douze sur vingt et un, 20,65 pour une seule opération
      gagnante.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre `None` si le nombre d'opérations est nul ou
      inférieur à 1 · ② ramener le taux entre 0 et 1 · ③ calculer le centre
      corrigé de l'intervalle de Wilson · ④ calculer sa demi-largeur ·
      ⑤ rendre la différence des deux, en pourcents.
    ⑦ UNITÉ — `n` est un NOMBRE D'OPÉRATIONS. `wr_pct` et la valeur rendue sont
      des POURCENTS entre 0 et 100. `z` est un nombre d'écarts types : 1,96
      correspond à un niveau de confiance de 95 %.
    ⑧ POURQUOI — L'intervalle de Wilson est retenu plutôt que l'intervalle
      simple parce qu'il reste correct sur de petits nombres d'opérations, et
      c'est exactement le cas ici : une fenêtre est jugée dès cinq opérations.
      Cette fonction vit dans ce module et non dans le juge des stratégies parce que le
      juge des stratégies déclare lui-même n'implémenter aucune mesure et se contenter
      d'appeler ; elle y avait pourtant été écrite le 29-08-2026, et elle a été
      déplacée ici.
    ⑨ CE QUI CLOCHE —
      ① Elle peut rendre un taux négatif. Mesuré le 19-09-2026 : cinq
      opérations toutes perdantes, donc un taux de 0 %, rendent
      −2,78 dix-millièmes de milliardième au lieu de 0. La valeur est
      négligeable en soi, mais un affichage qui la formate rendrait « −0,0 % »,
      et une comparaison à zéro écrite ailleurs pourrait basculer.
      ② Rien n'oblige l'appelant à passer le taux exact. La fonction reçoit un
      nombre et ne peut pas savoir s'il a été arrondi. Le fichier porte déjà la
      trace de ce piège : la correction qui produit le taux exact avait été
      posée dans le mauvais fichier le 29-08-2026, et la borne continuait d'être
      calculée sur l'arrondi 57,1 sans que rien ne le dise.
      ③ Le niveau de confiance est écrit dans la signature et nulle part
      ailleurs. La valeur 1,96 vaut 95 %, et ce choix ne figure pas au REGISTRE :
      recherche du mot « Wilson » dans `gouvernance/REGISTRE_REGLES.md` à faire
      avant tout changement. Le changer ici changerait silencieusement le
      verdict de chaque fenêtre.
    ⑩ EFFET — Aucun : elle calcule. Aucun fichier, aucun réseau, aucune donnée
      modifiée, rien d'affiché. Elle importe `math` à chaque appel.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas dans les cas que
      ses appelants lui donnent. Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      la borne basse de Wilson : le taux de réussite le plus défavorable qui reste compatible avec ce qui a été observé
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      l'ÉTUDE 11 : l'étude datée du projet qui fixe la méthode de jugement des
        stratégies
    
      la partie jamais vue : la fin de la période, celle sur laquelle la stratégie n'a pas été réglée, et donc la seule qui prouve quelque chose
      une fenêtre : un morceau de la période, jugé séparément des autres
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    import math
    if not n or n < 1:
        return None
    p = wr_pct / 100.0
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    e = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100.0 * (c - e)


def bornes_de_wilson(x, n, z=1.96):
    """Rend les deux bornes de l'intervalle de Wilson d'une proportion x ÷ n, en NOMBRES (fractions entre 0 et 1).

    ① RÔLE — La seule fourchette de Wilson NUMÉRIQUE à deux bornes du dépôt (R-708 : deux implémentations d'une même
      chose divergent toujours). Écrite le 10-12-2026 pour A-1381 (décision de Jean-Luc, 19h05 : « passer le banc »
      veut dire que la borne HAUTE à 95 % (Wilson, z = 1,96) du taux de stratégies sans talent validées vaut AU PLUS
      5 %) : la porte du premier verdict RECALCULE cette borne. Le banc (`BANC_DES_STRATEGIES_SIMULEES._wilson` et la
      `wilson` interne d'`assembler`) l'appelle pour ses affichages, au lieu de ses deux copies de la formule.
    ② CONTEXTE D'APPEL — `PORTES_DU_PREMIER_VERDICT._refus_des_chiffres_du_banc`, une fois par banc du constat ;
      `BANC_DES_STRATEGIES_SIMULEES._wilson` et `assembler` (wilson), à chaque case affichée ; l'épreuve des portes (W1).
    ③ ENTRÉE — `x` : le nombre de succès (ici : de stratégies sans talent validées) · `n` : le nombre d'essais ·
      `z` : le nombre d'écarts types (1,96 : 95 %).
    ④ CONDITIONS D'ENTRÉE — n ≥ 1 et 0 ≤ x ≤ n. Hors de là : n < 1 rend None ; x hors de [0, n] rend une racine
      carrée de nombre négatif (ValueError) ou des bornes sans sens — l'appelant vérifie (la porte le fait).
    ⑤ SORTIE — UNE valeur (None) si n < 1 ; sinon DEUX valeurs, le couple (borne basse, borne haute), en fractions,
      NON rognées à [0 ; 1] (le rognage est un choix d'affichage, fait par l'appelant).
      [rend: 1 ou 2]
    ⑥ TRAITEMENT — p = x ÷ n ; d = 1 + z² ÷ n ; centre c = (p + z² ÷ (2n)) ÷ d ; demi-largeur
      e = z × √(p(1 − p) ÷ n + z² ÷ (4n²)) ÷ d ; rendre (c − e, c + e). C'est la formule de Wilson (1927), dans
      l'ordre exact des deux copies du banc qu'elle remplace (mêmes opérations, mêmes résultats).
    ⑦ UNITÉ — x et n : des comptes ; les bornes : des FRACTIONS (0,038 = 3,8 %), jamais des pourcents.
    ⑧ POURQUOI — Un taux nu ne dit rien sur un petit compte : 0 sans talent validée sur 96 ne veut pas dire 0 %, la
      borne haute vaut 3,85 %. A-1381 (décision de Jean-Luc du 10-12-2026 à 19h05, BACKLOG de la branche principale) : « passer le banc »
      veut dire que, sur 100 stratégies SANS talent, il en laisse passer 5 AU PLUS, preuve à l'appui — comptées,
      depuis A-1477 (décision de Jean-Luc du Mer 16-12-2026 à 12h25), sur TOUTES les idées sans talent essayées
      (filtres des 70 % + juge) au banc ordinaire et sur les seules idées ARRIVÉES AU JUGE au banc des tricheurs
      (CONTRATS.DENOMINATEUR_DU_BANC, REGISTRE R-517 ⑤) — la borne HAUTE à 95 % (Wilson, z = 1,96) du taux de validées vaut au plus 0,05, sur le banc ordinaire
      (depuis A-1481, décision de Jean-Luc du 16-12-2026 à 13h53 : les DEUX bancs B1 et B2, exigés ensemble)
      ET sur le banc des tricheurs, au réglage en service ; le vrai chiffre (taux et borne) est TOUJOURS affiché, et
      le taux de vraies stratégies reconnues aussi, sans seuil. Avec 0 validée sur n, la borne vaut 3,84 ÷ (n + 3,84) :
      il faut n ≥ 73 (0,0507 à 72). 5 % et non 1 % (A-1381, « Que ferait un expert ? ») : norme statistique pour
      juger une méthode ; le juge n'est pas seule protection (au banc B2, 8 idées sans talent sur 96 arrivent au
      juge) ; au seuil 1 %, il faudrait 381 stratégies.
      `_wilson` du banc rendait un TEXTE arrondi au dixième de point, inutilisable pour comparer à 0,05 (R-517 ⑤).
    ⑨ CE QUI CLOCHE — ① `wilson_bas`, juste au-dessus, est une AUTRE copie de la même formule (elle prend un taux en
      pourcents et ne rend que la borne basse) : laissée telle quelle, car le sabotage S6 de
      tests/EPREUVES_D_VERITE_CONNUE_DU_JUGE_Mar_10-11-2026.py vise son texte (« return 100.0 * (c - e) ») ; à
      unifier (BACKLOG). ② Une troisième copie vit dans programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py
      (`wilson_borne_basse`), hors du juge. ③ La borne haute peut dépasser 1 d'un epsilon de calcul, la basse passer
      sous 0 (⑨ ① de `wilson_bas`).
    ⑩ EFFET — Aucun : elle calcule.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    import math
    if not n or n < 1:
        return None
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - m, c + m


# ─────────────────────────────────────────────────────────────────────
# LES OBSERVATIONS INDÉPENDANTES — combien d'occasions VRAIMENT distinctes, MESURÉ
# ─────────────────────────────────────────────────────────────────────

# LES DEUX CONSTANTES DE CALCUL DE LA PROBABILITÉ AFFICHÉE `p_hasard` : elles ne décident rien (⑧ de la fiche
# d'`observations_independantes`). Écrites ici une fois (R-708), parce que deux fonctions les lisent depuis A-1611 :
# `compte_des_observations_independantes` (la phrase `methode`) et `observations_independantes` (les permutations).
# Avant le 21-12-2026, elles étaient locales à `observations_independantes`.
TIRAGES_DU_HASARD_DES_OBSERVATIONS = 2000
GRAINE_DU_HASARD_DES_OBSERVATIONS = 20261105


def compte_des_observations_independantes(ops):
    """Compte les observations indépendantes d'une liste d'opérations, SANS les 2 000 permutations de `p_hasard`.

    ① RÔLE — Porter à UN SEUL endroit (R-708 : deux implémentations d'une même chose divergent toujours) tout le calcul
      du nombre d'observations indépendantes : le contrôle des gains et des dates, les périodes distinctes, les paires
      qui se chevauchent, le facteur, le nombre retenu. Qui n'a besoin que du nombre l'appelle directement ; qui veut
      aussi la probabilité affichée passe par `observations_independantes`, qui appelle cette fonction-ci puis tire.
    ② CONTEXTE D'APPEL — `observations_independantes`, à chaque appel ; `perte_a_coup_sur_d_un_type`, deux fois par
      type de marché qui porte une opération (les opérations du type, puis toutes celles de la stratégie), donc
      plusieurs fois par version de la moulinette (contrôle E4-3, par
      `JOUER_LES_VERSIONS.types_perdants_70`) ; `tests/EPREUVES_DU_COMPTE_SANS_PERMUTATIONS_Lun_21-12-2026.py`.
    ③ ENTRÉE — `ops` : la liste des opérations, celle d'`observations_independantes` (③ de sa fiche) : `date_entree` et
      `date_sortie` (AAAA-MM-JJ), `net` (euros), `valeur` facultative.
    ④ CONDITIONS D'ENTRÉE — Celles d'`observations_independantes` (④ de sa fiche) : gain absent ou non fini, ou sortie
      avant l'entrée → `ValueError` ; date absente ou illisible → mesure INCONNUE avec son motif ; liste vide acceptée.
    ⑤ SORTIE — DEUX valeurs : ① le dictionnaire à neuf cases décrit au ⑤ d'`observations_independantes`, complet sauf
      `p_hasard`, qui vaut TOUJOURS `None` ici · ② ce qu'il faut pour tirer le hasard, le quadruplet (écarts des gains à
      la moyenne, paires qui se chevauchent, somme des carrés des écarts, facteur), ou `None` quand il n'y a rien à
      tirer (mesure INCONNUE, 0 ou 1 opération, aucune paire).
      [rend: 2]
    ⑥ TRAITEMENT — Les pas ① à ⑧ du ⑥ d'`observations_independantes`, dans le même ordre et avec les mêmes additions ;
      le pas ⑨ (les permutations) n'est pas fait ici.
    ⑦ UNITÉ — Des nombres d'opérations ; les écarts en euros, la somme de leurs carrés en euros au carré ; le facteur
      sans unité.
    ⑧ POURQUOI — A-1611 (décision de Jean-Luc du 21-12-2026 à 22h05 : « Donc fais la recommandation de expert »). Les
      permutations, écrites le 05-11-2026 pour UN affichage par stratégie jugée, étaient refaites depuis le 03-12-2026
      pour chaque type de marché de chaque version de la moulinette, où personne ne lit leur résultat : 28 % du temps
      d'une tranche rapide de C-53, 49 % d'une tranche lente
      (echanges/RESULTAT_DE_LA_MESURE_DU_TEMPS_DE_CALCUL_2026-12-21.md).
      Une fonction, et non une option de l'ancienne : `observations_independantes` garde un seul argument, sans
      valeur par défaut (cas E7 de tests/EPREUVES_DES_OBSERVATIONS_INDEPENDANTES_Jeu_05-11-2026.py).
    ⑨ CE QUI CLOCHE — ① La case `methode` nomme encore les permutations, que cette fonction ne fait pas : la phrase est
      gardée à la lettre pour qu'`observations_independantes` rende exactement ce qu'elle rendait ; l'appelant du seul
      compte ne la lit pas. ② La liste des paires se construit en n² ÷ 2 : ce coût-là demeure. ③ Pour une version
      « toujours », le compte de toute la stratégie est refait à l'identique pour chaque type (BACKLOG A-1611, reste).
    ⑩ EFFET — Aucun : elle lit, et ne consomme aucun hasard.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError` (④). Un de mes appels peut-il ne pas revenir ? Non : dates et tri
      de la bibliothèque standard ; toutes les boucles sont bornées par le nombre d'opérations.
      [sort: non]
    """
    import datetime
    import math
    methode = ("chevauchement reel des positions : facteur = 1 + 2 x (somme, sur les paires d'operations ouvertes en "
               "meme temps, bornes comprises, du produit des ecarts de gain a la moyenne) / (somme des carres des "
               "ecarts), ramene a 1 s'il est plus petit ; observations mesurees = operations / facteur ; observations "
               "retenues = le plus petit des observations mesurees et du nombre K de periodes distinctes (positions "
               "deux a deux jamais ouvertes en meme temps) ; probabilite sous le hasard par %d permutations des gains "
               "(graine %d), affichee, ne decide pas" % (TIRAGES_DU_HASARD_DES_OBSERVATIONS,
                                                         GRAINE_DU_HASARD_DES_OBSERVATIONS))
    rendu = {"n_operations": len(ops), "n_observations": None, "observations_mesurees": None,
             "periodes_distinctes": None, "taille_des_groupes": None,
             "paires_qui_se_chevauchent": None, "p_hasard": None, "methode": methode, "motif": None}
    illisibles, lues = [], []
    for i, o in enumerate(ops):
        if "net" not in o:
            raise ValueError("operation n°%d : case 'net' absente (%r)" % (i, o))
        g = o["net"]
        if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
            raise ValueError("operation n°%d (%s, entree %s) : gain net %r, pas un nombre fini"
                             % (i, o.get("valeur", "valeur inconnue"), o.get("date_entree"), g))
        bornes = []
        for cle in ("date_entree", "date_sortie"):
            t = o.get(cle)
            try:
                if not isinstance(t, str) or len(t) != 10 or t[4] != "-" or t[7] != "-":
                    raise ValueError(t)
                bornes.append(datetime.date.fromisoformat(t))
            except ValueError:
                illisibles.append("operation n°%d (%s, gain %r) : %s %s"
                                  % (i, o.get("valeur", "valeur inconnue"), g, cle,
                                     "absente" if cle not in o else "%r illisible (attendu AAAA-MM-JJ)" % (t,)))
                break
        if len(bornes) == 2:
            if bornes[1] < bornes[0]:
                raise ValueError("operation n°%d (%s) : sortie %s avant l'entree %s"
                                 % (i, o.get("valeur", "valeur inconnue"), bornes[1], bornes[0]))
            lues.append((bornes[0], bornes[1], float(g)))
    if illisibles:
        rendu["motif"] = ("%d operation(s) sans date d'entree ou de sortie lisible, la mesure est INCONNUE : %s"
                          % (len(illisibles), " ; ".join(illisibles[:3]) + (" ; ..." if len(illisibles) > 3 else "")))
        return rendu, None
    n = len(lues)
    if n <= 1:
        rendu.update(n_observations=float(n), observations_mesurees=float(n), periodes_distinctes=n,
                     taille_des_groupes=1.0, paires_qui_se_chevauchent=0)
        return rendu, None
    lues.sort()
    periodes, fin = 0, None   # K : positions deux a deux jamais ouvertes ensemble, par date de sortie croissante
    for debut, sortie, _ in sorted(lues, key=lambda x: x[1]):
        if fin is None or debut > fin:
            periodes += 1
            fin = sortie
    rendu["periodes_distinctes"] = periodes
    paires = [(i, j) for i in range(n) for j in range(i + 1, n)
              if not (lues[i][1] < lues[j][0] or lues[j][1] < lues[i][0])]
    rendu["paires_qui_se_chevauchent"] = len(paires)
    gains = [g for _, _, g in lues]
    moyenne = sum(gains) / n
    ecart = [g - moyenne for g in gains]
    somme_carres = sum(e * e for e in ecart)
    if somme_carres == 0.0:
        rendu["motif"] = ("les %d gains sont tous egaux : leur ressemblance n'a pas de sens, "
                          "la mesure est INCONNUE" % n)
        return rendu, None
    facteur = 1.0 + 2.0 * sum(ecart[i] * ecart[j] for i, j in paires) / somme_carres
    taille = max(facteur, 1.0)
    observations_mesurees = n / taille
    retenu = min(observations_mesurees, float(periodes))
    rendu.update(n_observations=retenu, observations_mesurees=observations_mesurees,
                 taille_des_groupes=n / retenu)
    return rendu, ((ecart, paires, somme_carres, facteur) if paires else None)


def observations_independantes(ops):
    """Mesure le nombre d'observations indépendantes d'une liste d'opérations, par le chevauchement réel des positions.

    ① RÔLE — Dire combien d'occasions VRAIMENT distinctes portent le gain moyen
      d'une stratégie, en le MESURANT pour chaque stratégie, et non en le
      supposant. Deux opérations dont les positions sont ouvertes en même temps
      subissent les mêmes séances de marché : si leurs gains s'écartent de la
      moyenne dans le même sens, elles n'apportent pas deux informations
      distinctes. Cent opérations qui ne se chevauchent jamais valent cent
      observations ; cent opérations rangées en vingt groupes de cinq copies
      ouvertes ensemble en valent vingt. C'est la mesure que demande R-505 ④
      (loi G, non figée) : « Le nombre se mesure pour chaque stratégie, par la
      ressemblance des opérations proches comparée au hasard ; jamais par un
      nombre fixe de séances » (décision de Jean-Luc du 01-11-2026 à 13h19,
      « 1 », n°106 : « A-304 S'APPLIQUE »). « Proches » veut dire ici : ouvertes
      en même temps, ce que disent les propres positions de la stratégie ; aucun
      nombre de séances, aucun seuil, aucune règle à choisir n'y entre.
      HISTOIRE, POUR NE RIEN SUPPRIMER SANS LE DIRE : elle remplace `episodes`
      (signaux distants de 5 séances ou moins regroupés), retirée le 05-11-2026
      (lot S_ep, tour 1, n°106). Au tour 1, elle mesurait la ressemblance des
      opérations voisines DANS L'ORDRE DES NUMÉROS, avec deux règles au choix
      (« prudente », « si_le_hasard_est_battu », constante `REGLES_DE_DEPENDANCE`),
      la troncature de Geyer, le test de Ljung et Box et sa fonction
      `_khi2_au_dela`. Tout cela est SUPPRIMÉ au tour 2 (05-11-2026, avis du
      superviseur R-759 « ARRÊTER ET SIMPLIFIER ») : le rangement par numéro
      mélangeait voisins d'un jour et d'un an, ce qui fabriquait une fausse
      question à Jean-Luc (Q-Sep1, retirée), un réglage en trop et un test sans
      dent. Au tour 3 (05-11-2026, avis du superviseur R-759 « DE FOND ») : la
      mesure du tour 2 est GARDÉE et BORNÉE par le nombre de périodes de marché
      distinctes (voir ⑥ ⑧) — rien n'est supprimé, deux cases s'ajoutent.
      Au tour 4 (05-11-2026, n°194, avis du superviseur R-759 « ARRÊTER ET
      SIMPLIFIER ») : une mesure qui verrait aussi la ressemblance entre
      opérations successives a été éprouvée et N'A PAS été écrite (voir ⑨ ①) ;
      rien n'est supprimé. Le même jour, Jean-Luc a rendu la borne K
      DÉFINITIVE (décision du 05-11-2026 à 18h33, « 1 », n°197 : « le nombre
      d'observations indépendantes retenu = le plus petit de la mesure de
      ressemblance (④, n°106) et du nombre d'opérations qui ne se recouvrent
      pas (K) ; prudence décidée ») : elle n'est plus un choix provisoire du
      Chat (n°194). La méthode entière est expliquée pas à pas dans
      `gouvernance/COMMENT_UNE_STRATEGIE_EST_REGLEE_PUIS_JUGEE.md`, partie 9
      (décision de Jean-Luc du 05-11-2026 à 18h08, « 1 », n°195).
    ② CONTEXTE D'APPEL — REMIS À JOUR LE 21-12-2026 (A-1611), relevé par
      recherche du nom dans `programmes/` : (a) `programmes/JUGE_DES_STRATEGIES.py`,
      fonction `juger`, une fois par stratégie jugée, pour l'AFFICHER · (b)
      `controle_des_epoques` de ce module, une fois par époque qui porte une
      opération · (c) `grille_de_validation` de ce module, une fois par appel
      (contrôle n°4 de R-505) · (d) `_types_perdants` de
      `programmes/BANC_DES_STRATEGIES_SIMULEES.py`, une fois par type de
      marché. (b), (c) et (d) ne lisent pas `p_hasard` : ils paient les permutations
      pour rien, laissés tels quels et consignés (BACKLOG A-1611). DEPUIS LE
      21-12-2026, `perte_a_coup_sur_d_un_type` ne l'appelle PLUS : elle appelle
      `compte_des_observations_independantes`, sans permutations. CE QUI ÉTAIT
      ÉCRIT ICI LE 05-11-2026, gardé pour l'histoire : le juge, une fois par
      stratégie jugée ; puis le juge de la loi (lot JG), qui comparera
      `n_observations` au plancher — depuis le
      14-11-2026 (A-782), le minimum calculé pour la stratégie par
      `minimum_d_observations`, et non plus `plancher_observations` lu dans la
      table de R-505 (jamais écrit ici) ; puis le tirage par groupes de n°107, qui lira
      `taille_des_groupes`. JG et n°107 lisent ces deux cases-là, JAMAIS
      `observations_mesurees`, qui est affichée et ne décide pas. JG et n°107 sont À VENIR : relevé le 05-11-2026 par
      recherche du nom dans `programmes/` et `tests/`, les seuls appelants
      CE JOUR-LÀ étaient le juge (affichage) et l'épreuve
      `tests/EPREUVES_DES_OBSERVATIONS_INDEPENDANTES_Jeu_05-11-2026.py`.
    ③ ENTRÉE — `ops` : la liste des opérations, chacune étant un dictionnaire
      dont trois cases sont lues : `date_entree` et `date_sortie` (textes
      « AAAA-MM-JJ », le jour de l'achat et le jour de la revente) et `net` (le
      gain net en euros). La case `valeur`, si elle existe, ne sert qu'à nommer
      l'opération dans un motif. AUCUN AUTRE ARGUMENT : ni règle, ni seuil, ni
      nombre de séances.
    ④ CONDITIONS D'ENTRÉE — `net` présent et nombre fini, sinon `ValueError`
      qui nomme l'opération. Une date absente, vide, d'un autre type qu'un texte
      ou mal écrite (autre chose que AAAA-MM-JJ, ou un jour qui n'existe pas)
      rend la mesure INCONNUE avec un motif qui nomme l'opération — jamais un
      rangement silencieux (défaut D6 du tour 1). Une date de sortie antérieure
      à la date d'entrée : `ValueError`, une telle opération est impossible.
      Une liste vide est acceptée.
    ⑤ SORTIE — UNE valeur : un dictionnaire, toujours avec les mêmes neuf
      cases : `n_operations` (entier, les opérations reçues) ·
      `n_observations` (le nombre RETENU : le plus petit de
      `observations_mesurees` et `periodes_distinctes` ; nombre à virgule,
      jamais arrondi ici, ou `None` quand la mesure est INCONNUE) ·
      `observations_mesurees` (opérations ÷ facteur, la mesure du tour 2,
      AFFICHÉE, ne décide pas ; ou `None`) · `periodes_distinctes` (K, entier :
      le plus grand nombre de positions deux à deux jamais ouvertes en même
      temps ; `None` si les dates sont illisibles) · `taille_des_groupes`
      (combien d'opérations valent une observation RETENUE : opérations ÷
      `n_observations`, 1,0 au moins, ou `None`) ·
      `paires_qui_se_chevauchent` (entier, ou `None` si les dates sont
      illisibles) · `p_hasard` (la part des tirages au hasard dont le facteur
      atteint celui mesuré, ou `None` sans paire ou sans mesure — AFFICHÉE,
      ELLE NE DÉCIDE RIEN) · `methode` (une phrase qui nomme la méthode) ·
      `motif` (`None`, ou la raison en clair d'une mesure INCONNUE).
      [rend: 1]
    ⑥ TRAITEMENT — Les pas ① à ⑧ se font dans
      `compte_des_observations_independantes` (depuis A-1611, 21-12-2026) ; le
      pas ⑨ ici. ① contrôler le gain et lire les deux dates de chaque
      opération ; noter chaque date illisible ; refuser une sortie avant
      l'entrée · ② si une date est illisible, rendre INCONNU avec son motif ·
      ③ à 0 ou 1 opération, rendre ce nombre · ④ ranger les opérations par
      (entrée, sortie, gain), pour que la probabilité affichée ne dépende pas
      de l'ordre où l'appelant les donne · ④bis compter K, les périodes
      distinctes : parcourir les positions par date de sortie croissante et
      garder chacune dont l'entrée est APRÈS la sortie de la dernière gardée
      (bornes comprises : une entrée le jour même de cette sortie n'est pas
      gardée) ; ce parcours rend exactement le plus grand nombre de positions
      deux à deux jamais ouvertes en même temps. Raison : une ressemblance
      commune à un paquet de positions ouvertes ensemble ne se voit qu'en
      COMPARANT des paquets entre eux ; avec deux paquets, la moyenne tombe
      entre les deux et la ressemblance disparaît (deux paquets de 50 à
      ressemblance vraie 0,5 : vérité 3,9, la mesure seule rend 100 une fois
      sur dix — relecture du tour 2, R-1). Les données ne peuvent donc pas
      garantir plus d'observations indépendantes que de périodes distinctes ·
      ⑤ lister les paires dont les
      positions sont ouvertes en même temps, BORNES COMPRISES (une sortie le
      jour même d'une entrée compte : les deux positions vivent cette séance) ·
      ⑥ calculer l'écart de chaque gain à la moyenne et leur somme des carrés ;
      si elle est nulle (tous les gains égaux), rendre INCONNU avec son motif ·
      ⑦ facteur = 1 + 2 × (somme, sur les paires du ⑤, du produit des deux
      écarts) ÷ (somme des carrés) · ⑧ le facteur est ramené à 1 s'il est
      plus petit ; observations mesurées = opérations ÷ facteur ; observations
      RETENUES (`n_observations`) = le plus petit des observations mesurées et
      de K ; taille des groupes = opérations ÷ observations retenues · ⑨ s'il y
      a au moins une paire : rebattre les écarts 2 000 fois (graine 20261105)
      sur la même liste de paires et compter la part des tirages dont le
      facteur atteint celui mesuré (elle porte sur le facteur, pas sur K).
    ⑦ UNITÉ — `n_operations`, `n_observations`, `observations_mesurees` et
      `periodes_distinctes` sont des NOMBRES d'opérations ; les dates sont des jours du calendrier ; le facteur et
      `p_hasard` sont sans unité. Le gain lu est en euros, mais le résultat ne
      dépend pas de l'unité (multiplier tous les gains par un même nombre ne
      change pas le facteur).
    ⑧ POURQUOI — R-505 ⑤ teste le gain MOYEN ; l'incertitude de cette moyenne
      vaut (variance ÷ n) × (1 + 2 × somme des covariances de toutes les
      paires ÷ (n × variance)). Deux positions qui ne sont jamais ouvertes
      ensemble ne partagent aucune séance de marché : leur covariance est
      supposée nulle, et seules les paires qui se chevauchent comptent. C'est
      le raisonnement classique des rendements qui se chevauchent (Hansen et
      Hodrick, Journal of Political Economy 88(5), 1980 ; Newey et West,
      Econometrica 55(3), 1987, pour la forme pondérée). Une dépendance
      négative n'est jamais créditée — jamais plus d'observations que
      d'opérations — parce que la règle la plus stricte prime. A-304 (BACKLOG,
      28-08-2026) a écrit « 96 À 100 OBSERVATIONS » pour les 100 opérations
      étalons de C5, en comptant les paires « qui font la même chose »
      (gagnant ou perdant) ; cette proportion ne voit pas qu'une période
      entière peut tirer les gains vers le bas (24-04 au 10-06-2026 : 8
      gagnantes sur 20, contre 61 sur 100, sur le tableau du 01-08-2026 ; 7
      sur 20 contre 60 sur 100 sur les opérations rejouées par le juge au
      barème réel — une opération, ENGIE du 27-05-2026, change de signe).
      CHAQUE NOMBRE DE C5 ET SA SOURCE : sur le tableau du 01-08-2026
      (`donnees/TABLEAU_100_TRADES_C5E10_Sam_01-08-2026_23h35.csv`),
      observations mesurées 68,82 (mesure du superviseur R-759 du
      05-11-2026, recalculée en fractions exactes par le relecteur du tour 2) ;
      sur les opérations rejouées par le juge (calibrage, barème réel),
      observations mesurées 70,585 (relevé au tour 2, recalculé à
      l'identique par le relecteur) ; les deux sur 143 paires, mêmes dates,
      seuls les gains diffèrent ; périodes distinctes K = 52 (superviseur
      R-759, avant le tour 3, `superviseur_nuit/sep_t3/sortie_disjointes.txt`,
      mêmes dates donc même K pour les deux) ; RETENU : 52, le plus petit.
      Tous les quatre sont rejoués par l'épreuve E3. A-304 comptait la
      dépendance mesurée SANS test qui décide (ρ = 0,024, non significatif,
      porté quand même) : la probabilité sous le hasard est donc AFFICHÉE et
      ne décide pas ; c'est pourquoi le nombre de tirages et la graine,
      constantes de calcul, peuvent vivre ici sans être une règle de la loi.
      Deux références vérifiées s'ajoutent au tour 4 (05-11-2026) : Newey et
      West (1994), « Automatic Lag Selection in Covariance Matrix
      Estimation », Review of Economic Studies 61(4), p. 631-653,
      https://ideas.repec.org/a/oup/restud/v61y1994i4p631-653..html (la
      règle qui choisit par les données la largeur de la fenêtre, essayée au
      ⑨ ①) ; Britten-Jones, Neuberger et Nolte (2011), Journal of Business
      Finance & Accounting,
      https://openaccess.city.ac.uk/id/eprint/15212/1/JBFA%20Overlapping%20observations%20with%20BrittenJones.pdf
      (« Hansen-Hodrick and Newey-West standard errors tend to be severely
      biased down », cité au ⑨ ①).
    ⑨ CE QUI CLOCHE —
      ⓪ LE PRIX DE LA BORNE K : quand des positions ouvertes ensemble sont en
      réalité indépendantes, K les sous-compte (dix paquets de dix positions
      indépendantes : vérité 100, rendu 10 ; trente positions toutes ouvertes
      ensemble : rendu 1 — superviseur R-759, sortie_disjointes.txt). C'est
      voulu : dans une seule période, l'indépendance des positions ne peut pas
      se vérifier. En mode « un jeton » (positions jamais simultanées), K vaut
      le nombre d'opérations et la borne ne mord jamais.
      Ce que vaut la borne, mesuré dans un monde simulé aux dates de C5
      (superviseur R-759 du 05-11-2026, `mesure_complete/sortie_final.txt`,
      300 mondes par cas, médiane) : sans régime de marché, le plus petit de
      la mesure et de K vaut 52 pour une vérité de 59,2 (prudent) ; avec un
      régime, 52 pour une vérité de 44,1 et 50,3 pour une vérité de 26,4
      (optimiste dans 87 % et 99 % des tirages). K ne mesure aucune
      ressemblance : c'est une prudence. Elle est DÉCIDÉE par Jean-Luc,
      définitivement (05-11-2026 à 18h33, « 1 », n°197), et n'est plus
      provisoire ; les régimes de marché sont confiés à R-505 ⑦ (tenir dans
      chaque époque), selon la même décision. Pour C5, la borne décide :
      52 < 70,585.
      ① La mesure ne voit pas toute la dépendance : une ressemblance commune à
      un paquet de positions ouvertes ensemble n'est mesurable qu'avec
      beaucoup de paquets (c'est pourquoi K la borne, ⑥ ④bis), et une
      dépendance entre positions qui ne se chevauchent pas (un régime de
      marché qui dure plus longtemps qu'une position) est supposée nulle et
      n'est pas vue. C'est une limite à afficher, pas à corriger par un nombre
      de séances.
      Éprouvé au tour 4 (05-11-2026, superviseur R-759, n°194 et n°196) dans
      un monde simulé aux dates de C5, avec un régime commun qui persiste
      d'une séance à l'autre (AR(1), φ = 0,97) ; médianes sur 300 mondes :
      vérité 27,2 ; cette fonction 48,9 ; la même mesure étendue aux paires
      qui ne se chevauchent pas, avec une largeur choisie par la règle de
      Newey et West (1994), 47,2 ; le portefeuille quotidien avec
      Newey-West 97,0 SANS régime, pour une vérité de 60,3
      (`mesure_complete/sortie_etalon.txt`) ; aucune largeur fixe ne descend
      sous 42,6 pour une vérité de 27,3
      (`mesure_complete/sortie_balayage_m.txt`). Aucune n'a donc été écrite.
      La cause : une ressemblance qui dure une part notable de la période se
      confond avec la moyenne estimée (Britten-Jones, Neuberger et Nolte,
      2011 : « Hansen-Hodrick and Newey-West standard errors tend to be
      severely biased down »). Même sans régime, aux durées de C5, cette
      mesure est optimiste : 70,4 en médiane pour une vérité de 60,3
      (`sortie_etalon.txt`). Sur C5 réelle, avec une largeur choisie par les
      données (m = 8), la ressemblance des opérations disjointes est à la
      limite du hasard : p = 0,055 ; la mesure étendue donnerait 62,067
      (`mesure_complete/sortie_final.txt`). Ces fichiers sont dans le
      dossier de travail du Chat du 05-11-2026, pas au dépôt.
      ② Sur une cinquantaine d'opérations, le facteur est bruité ; le bruit
      mesuré sur C5E10-QA-V1 (51 opérations) est déclaré au RAPPORT du lot
      S_ep, tour 2 ; aucun contrôle de ce fichier ne le rejoue.
      ③ Toute paire qui se chevauche pèse autant, qu'elle partage une séance
      ou vingt ; la forme pondérée par la part de séances communes rend 72,1
      au lieu de 68,8 sur le tableau de C5 (superviseur, même sortie). Le
      choix « non pondéré » est celui du superviseur ; non éprouvé au-delà.
      ④ Le calcul des paires est en n² ÷ 2 et la probabilité en 2 000 × (nombre
      de paires) : quelques dixièmes de seconde sur cent opérations ; mesuré le
      21-12-2026 sur de vraies versions de C-53 : la moitié du temps d'une
      tranche lente (A-1611), d'où `compte_des_observations_independantes`.
      ⑤ `p_hasard` dépend de la graine : une autre graine donne un autre
      chiffre, à quelques centièmes près ; c'est pourquoi il ne décide rien.
    ⑩ EFFET — Aucun : elle lit. Aucun fichier, aucun réseau, aucune donnée
      modifiée, rien d'affiché. Elle construit une copie triée des dates et
      des gains (dans `compte_des_observations_independantes`).
    ⑪ TERMINAISON — Rend la main, ou LÈVE `ValueError` (gain absent ou non
      fini, sortie avant l'entrée) ; l'erreur remonte à l'appelant (le juge
      l'enveloppe et affiche « non mesurées »). Toutes ses boucles sont bornées
      par le nombre d'opérations et le nombre de tirages. Aucun de ses appels
      ne peut ne pas revenir : elle n'appelle que
      `compte_des_observations_independantes` et des fonctions de la
      bibliothèque standard (dates, tri, tirage au hasard), qui reviennent
      toutes.
      [sort: non]
    ⑫ DÉFINITIONS
      les périodes distinctes (K) : le plus grand nombre de positions deux à
        deux jamais ouvertes en même temps (bornes comprises) ; dans une même
        période, le mouvement commun du marché n'est tiré qu'une fois
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      une observation indépendante : une opération dont l'issue n'apprend
        rien sur celle d'une autre ; n opérations dont le facteur vaut τ
        valent n ÷ τ observations
      ouvertes en même temps : la date d'entrée de chacune n'est pas après la
        date de sortie de l'autre (bornes comprises)
      le hasard : les mêmes gains, redistribués au hasard sur les mêmes
        positions ; seule la place des gains change, pas les dates
      le plancher : le nombre minimal d'observations indépendantes sous lequel
        R-505 ④ rend NON TRANCHÉE (TROP PETIT) ; depuis le 14-11-2026 (A-782)
        il est calculé pour chaque stratégie par `minimum_d_observations` (la
        clé `plancher_observations` de la table n'est plus lue) et n'entre pas
        dans cette fonction
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et des
        actions du projet, où chaque ligne porte un identifiant en `A-`
      C5-ETENDU-10 : le nom de la stratégie vivante ; ses seuils et son horizon sont lus dans `donnees/cac40_strategies.csv`.
"""
    import random
    rendu, a_tirer = compte_des_observations_independantes(ops)
    if a_tirer is not None:
        ecart, paires, somme_carres, facteur = a_tirer
        hasard = random.Random(GRAINE_DU_HASARD_DES_OBSERVATIONS)
        melange = list(ecart)
        atteint = 0
        for _ in range(TIRAGES_DU_HASARD_DES_OBSERVATIONS):
            hasard.shuffle(melange)
            if 1.0 + 2.0 * sum(melange[i] * melange[j] for i, j in paires) / somme_carres >= facteur - 1e-12:
                atteint += 1
        rendu["p_hasard"] = atteint / TIRAGES_DU_HASARD_DES_OBSERVATIONS
    return rendu

# ─────────────────────────────────────────────────────────────────────
# LA COUPURE 70 / 30 — avec nettoyage de la frontière
# ─────────────────────────────────────────────────────────────────────

def frontiere_de_la_fiche(fiche, seances, bornes, part=0.70):
    """Rend LA frontière 70/30 d'une fiche : la date qui sépare les années de réglage des années d'examen.

    ① RÔLE — Être le SEUL endroit où la frontière 70/30 s'établit, pour le juge, pour JOUER_LES_VERSIONS et
      pour le tri (superviseur R-759 de la mission TRI, tour 3, 12-11-2026 : « la frontière doit être UNE
      donnée, établie une fois, lue partout, jamais recalculée »).
    ② CONTEXTE D'APPEL — `programmes/JUGE_DES_STRATEGIES.py` (`juger`, avant la coupure) ; `_calibrage` de ce
      module (une fois) ; `programmes/JOUER_LES_VERSIONS.py`
      (`main`, une fois) ; `programmes/TRIER_LES_VARIANTES.py` (`frontiere_attendue`, une fois).
    ③ ENTRÉE — `fiche` : la ligne du registre des stratégies (un dictionnaire, éventuellement vide) ·
      `seances` : les dates de séance des cours lus (AAAA-MM-JJ), toutes valeurs réunies · `bornes` : le
      couple (début, fin) de la fiche rendu par la porte 0 du juge, ou None pour tout le calendrier ·
      `part` : la fraction du temps qui va aux années de réglage, 0,70.
    ④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ.
    ⑤ SORTIE — UNE valeur : la date de la frontière (AAAA-MM-JJ), ou None si aucune séance ne tombe dans les
      bornes.
      [rend: 1]
    ⑥ TRAITEMENT — ① si la fiche porte une frontière DÉCLARÉE (case `frontiere_70_30` non vide) : la rendre,
      après avoir exigé une date AAAA-MM-JJ comprise dans les bornes ET qui soit une séance du calendrier reçu
      (relecteur de la mission TRI, tour 3, M1 : la coupure coupe à une séance ; une date sans séance ferait
      écrire une frontière et couper à une autre) · ② sinon : trier les séances comprises
      dans les bornes, et rendre celle de rang `int(nombre × part)` (la dernière si ce rang déborde) — SANS
      regarder les opérations.
    ⑦ UNITÉ — Des dates ; `part` est une FRACTION du temps.
    ⑧ POURQUOI — Jusqu'au 12-11-2026, la frontière se calculait dans `coupure_70_30` à partir du calendrier
      reçu, et trois programmes lui passaient chacun leur calendrier : rien ne garantissait qu'ils parlaient de
      la même date (relecteur neuf de la mission TRI, tour 2, N1 et N2). La formule est celle que
      `coupure_70_30` appliquait (`cal[min(int(len(cal) * part), len(cal) - 1)]`), déplacée ici sans
      changement : la frontière de C5 ne bouge pas. La frontière DÉCLARÉE est une question posée à Jean-Luc
      (superviseur R-759, point A) : sa lecture est prévue, rien ne l'exige ; aucune fiche n'en porte le
      12-11-2026.
    ⑨ CE QUI CLOCHE — ① Une frontière déclarée qui n'est pas une séance est REFUSÉE (depuis le 12-11-2026) :
      Jean-Luc devra déclarer une date de séance. ② Le nom de la case déclarée, `frontiere_70_30`, est
      celui de la colonne des fichiers de résultats ; si Jean-Luc décide qu'elle vit dans la déclaration datée
      de R-505, c'est cette fonction qui changera, et elle seule.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur une frontière déclarée illisible, hors des bornes, ou qui
      n'est pas une séance des cours lus.
      [sort: non]
    """
    declaree = (fiche.get("frontiere_70_30") or "").strip() if fiche else ""
    if declaree:
        if len(declaree) != 10 or declaree[4] != "-" or declaree[7] != "-" \
                or not (declaree[:4] + declaree[5:7] + declaree[8:]).isdigit():
            raise ValueError("frontière 70/30 déclarée illisible : %r" % declaree)
        if bornes and not (bornes[0] <= declaree <= bornes[1]):
            raise ValueError("frontière 70/30 déclarée hors des bornes de la fiche : %s pour %s" % (declaree, bornes))
        if declaree not in set(seances):
            raise ValueError("frontière 70/30 déclarée %s : ce n'est pas une séance des cours lus" % declaree)
        return declaree
    cal = sorted(d for d in seances if not bornes or bornes[0] <= d <= bornes[1])
    if not cal:
        return None
    return cal[min(int(len(cal) * part), len(cal) - 1)]


# LA LARGEUR PUBLIÉE DE L'EMBARGO, ÉCRITE ICI UNE FOIS (R-708) : 21 séances (A-305 ②, validé par Jean-Luc le 28-08-2026 :
# « sa valeur est PUBLIÉE : 21 jours » ; Lopez de Prado 2018, chapitres 7 et 12). `coupure_70_30` la lit pour les
# horizons fixes (le plus grand de 21 et de l'horizon) et pour la version « sans délai » (21, après la purge, A-1106).
EMBARGO_PUBLIE_SEANCES = 21


def deborde(o, limite):
    """Dit si une opération se revend à la séance `limite` ou après : elle déborde de la partie où on l'a rangée.

    ① RÔLE — Porter EN UN SEUL ENDROIT (R-708 : deux implémentations d'une même chose divergent toujours) la propriété
      « une position rangée d'un côté d'une coupure se revend AVANT la première séance de l'autre côté », quel que
      soit l'horizon. La coupure 70/30 et les fenêtres glissantes la demandent ici.
    ② CONTEXTE D'APPEL — `coupure_70_30` (horizon chiffré : limite = la séance de la frontière) ; `fenetres_glissantes`
      (limite = la première séance de la fenêtre suivante) ; les épreuves de la coupure. Depuis le 02-12-2026 (A-1144,
      lot COUPURE du plan R505).
    ③ ENTRÉE — `o` : une opération, un dictionnaire ; seule sa case `date_sortie` (AAAA-MM-JJ) est lue · `limite` : une
      date AAAA-MM-JJ, la première séance que l'opération n'a pas le droit de toucher.
    ④ CONDITIONS D'ENTRÉE — Dates écrites de la même façon (AAAA-MM-JJ), qui se comparent donc comme des textes.
    ⑤ SORTIE — UNE valeur : vrai si l'opération porte une date de sortie et que cette date n'est pas strictement avant
      `limite` ; faux sinon, y compris quand la date de sortie manque.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire `date_sortie` · ② absente ou vide → faux · ③ sinon vrai si elle n'est pas avant `limite`.
    ⑦ UNITÉ — Des dates de séance.
    ⑧ POURQUOI — Banc B2 du plan R505 (02-12-2026, passage GitHub 46905037473, tranches T0 et T1) : 4 idées sur 240
      tombaient sur « entrée ou sortie hors des séances de la période jugée ». Cause prouvée le 02-12-2026 : l'achat
      se fait le lendemain du signal (R-601) et la vente à l'horizon tombe h séances après l'achat
      (`MODULE_POSITIONS.seance_d_echeance`) ; la bande retirée de la coupure, le plus grand de 21 séances et de
      l'horizon, range dans les 70 % un signal posé h + 1 séances avant la frontière, dont la vente tombe SUR la
      frontière dès que h ≥ 21 (cas fictif : frontière au rang 140, h = 30, signal 109, achat 110, vente 140 ; cas du
      banc : achat 1987-12-08, vente 1988-01-19 = la frontière). Élargir la bande d'une séance réparerait ce cas et pas
      les autres : une valeur qui ne cote pas le jour de l'échéance se revend à l'ouverture de sa séance suivante
      (`MODULE_POSITIONS.vendre`), plus tard encore. La propriété ne dépend ni de l'horizon ni du calendrier.
    ⑨ CE QUI CLOCHE — Une opération SANS date de sortie n'est jamais dite débordante : les épreuves anciennes passent des
      opérations réduites à `date_signal` et `net`, et le juge, la moulinette et le banc écrivent toujours la date de
      sortie. Une opération réelle qui la perdrait passerait sans bruit (proposé au BACKLOG par la note du lot COUPURE).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun appel.
      [sort: non]
    """
    sortie = o.get("date_sortie")
    return bool(sortie) and not sortie < limite


def coupure_70_30(ops, seances_projet, embargo_seances=None, horizon=None, frontiere=None, rendre_les_operations=False):
    """Coupe le TEMPS en deux, avec PURGE et EMBARGO. Aucun chiffre invente.

    LA METHODE VIENT DE LA LITTERATURE, elle n'est pas de nous : purge et
    embargo, Lopez de Prado 2018, chapitres 7 et 12. « Le purge retire du jeu
    d'apprentissage les observations qui se chevauchent avec le jeu de test ;
    l'embargo elargit l'ecart entre les deux. »

    LES 21 SEANCES SONT UNE VALEUR PUBLIEE, pas un choix arbitraire : « pour les
    periodes de purge et d'embargo nous avons retenu 21 jours, ce qui correspond
    approximativement a un mois de bourse » (Hopfield Networks for Asset
    Allocation, 2024). Un autre travail retient 30 jours. Le Chat avait d'abord
    invente « 20, 30 ou 40 jours » sans source — corrige le 28/08.

    ON COUPE SUR LE TEMPS, JAMAIS SUR LE NOMBRE D'OPERATIONS. Toute la
    litterature procede ainsi — « fenetre d'apprentissage 4 ans, fenetre de
    validation 2 ans ». Le motif est explicite : « les strategies doivent faire
    leurs preuves a travers differentes CONDITIONS DE MARCHE ». Or les conditions
    de marche suivent le TEMPS, pas le compte d'operations. Couper sur le nombre
    peut placer les deux moities dans le meme regime de marche : on ne teste plus
    rien. Defaut commis le 28/08 avant correction.

    CE QUE CETTE FONCTION NE FAIT PAS : elle ne coupe qu'UNE fois. La litterature
    dit qu'il existe mieux — la validation croisee combinatoire purgee, qui coupe
    des dizaines de fois et rend la PROBABILITE que le resultat soit un mirage,
    « nettement superieure pour limiter le sur-ajustement ». Cette mesure existe
    deja dans le module de statistiques du projet, calibree le 24/08, et n'a
    jamais servi.

    ① RÔLE — Séparer la période en une partie sur laquelle la stratégie a été
      mise au point et une partie qu'elle n'a jamais vue, puis rendre le
      résultat de chacune. C'est le second chiffre qui compte : une stratégie
      qui gagne sur la période où on l'a réglée n'a rien prouvé. Entre les deux
      parties, une zone est retirée des deux côtés pour qu'aucune opération
      ouverte avant la frontière ne déborde dans la partie jamais vue.
    ② CONTEXTE D'APPEL — Trois appelants. ① `programmes/JUGE_DES_STRATEGIES.py`, à la
      main, une fois par stratégie jugée, en lui passant l'horizon de la fiche,
      le calendrier réduit à la période que la fiche déclare et la frontière de
      `frontiere_de_la_fiche`. ② `_calibrage`, deux fois, pour vérifier que la
      zone retirée ne peut pas être plus courte que l'horizon. ③
      `partie_de_reglage` de `programmes/JOUER_LES_VERSIONS.py`, une fois par
      version jouée (12-11-2026).
    ③ ENTRÉE — `ops` : la liste des opérations, dont seules les cases
      `date_signal` et `net` sont lues · `seances_projet` : toutes les dates de
      séance de la période à couper · `embargo_seances` : la largeur en séances
      de la zone retirée, `None` par défaut, et l'appelant de production laisse
      ce défaut · `horizon` : le nombre de séances pendant lesquelles une
      position est tenue, que le juge des stratégies lit sur la fiche de la stratégie ·
      `frontiere` : la date rendue par `frontiere_de_la_fiche`, EXIGÉE, non
      vide et comprise entre la première et la dernière séance du calendrier
      (depuis le 15-11-2026, A-751 ②). Le
      paramètre `part` et le repli « sans frontière, la calculer sur tout le
      calendrier » sont retirés le 12-11-2026 (relecteur de la mission TRI,
      tour 3, M1) : ce repli ignorait une frontière déclarée dans la fiche, et
      un appelant qui oubliait `frontiere=` faisait fuir les 30 % sans bruit.
      CONTRAT DU LOT 0 (09-11-2026) — `horizon` est un entier > 0, None (non
      fourni), ou `COMMUN.HORIZON_AUCUNE` (aucune durée maximale). DEPUIS LE
      28-11-2026 (A-1106, lot L1CORR2), « aucune » est COUPÉ PAR LA PURGE : les
      opérations doivent alors porter aussi `date_sortie` (et `motif`). Rien n'y
      lit « aucune » en texte. `rendre_les_operations` : faux par défaut ; vrai, le
      rendu porte en plus la case `operations_70`, les opérations que la coupe range
      dans les 70 % (réunion 2, 03-12-2026, ligne E4-3 de la grille).
    ④ CONDITIONS D'ENTRÉE — Les dates doivent s'écrire de la même façon dans
      les opérations, dans le calendrier et dans la frontière (AAAA-MM-JJ). Le
      calendrier ne doit pas être vide, sans quoi la recherche de la frontière tombe.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend TROIS formes
      différentes. Sur une liste d'opérations vide, trois cases seulement :
      les deux effectifs et le nombre d'écartées, tous à zéro (plus `n_purgees` à zéro en « sans délai ») — mesuré le
      19-09-2026 — MAIS SEULEMENT SI LA FRONTIÈRE EST ACCEPTÉE : depuis le
      15-11-2026 son contrôle passe AVANT, et une frontière manquante ou hors
      d'un calendrier non vide LÈVE même sur une liste vide (relecture de
      Cowork du 15-11-2026, 5/N-4 : « '2030-01-01' vide -> ValueError … hors du
      calendrier »). Quand aucune date n'est reconnue au calendrier : une seule
      case, un motif en clair. Dans le cas normal : huit cases, dont la date de
      frontière, la largeur retenue de la zone retirée, les trois effectifs, le
      nombre d'opérations PURGÉES (`n_purgees` ; pour un horizon chiffré, depuis le
      02-12-2026, celles des 70 % revendues sur la frontière ou après, A-1144)
      et les deux résumés chiffrés des deux parties.
      [rend: 1]
    ⑥ TRAITEMENT — ① si aucune largeur n'est imposée, prendre la plus grande des
      deux valeurs entre 21 séances et l'horizon, et 21 pour un horizon « aucune »
      (EMBARGO_PUBLIE_SEANCES) · ② rendre trois zéros si la
      liste est vide · ③ numéroter les séances dans l'ordre · ④ ne garder que
      les opérations dont la date de signal est au calendrier, et rendre un
      motif s'il n'en reste aucune · ⑤ prendre la frontière reçue (refus si elle
      manque ou n'est faite que de blancs, AVANT tout autre geste ; refus si elle
      tombe avant la première séance ou après la dernière d'un calendrier non
      vide, juste après le tri du calendrier) et la situer dans le calendrier (rang de la première séance qui ne
      la précède pas) ; la case `frontiere` rendue est la séance où la coupure a
      RÉELLEMENT coupé, que l'appelant compare à celle qu'il écrit · ⑥ ranger chaque opération avant la zone retirée, après la
      frontière, ou dans la zone retirée · ⑥bis HORIZON « AUCUNE » SEULEMENT, LA
      PURGE (A-1106) : retirer des 70 % toute opération qui n'est pas refermée
      AVANT la première séance de la bande (motif FIN_DES_DONNEES, sortie absente,
      ou sortie dans la bande ou après), quelle que soit sa durée · ⑥ter HORIZON
      CHIFFRÉ, LA PURGE À LA FRONTIÈRE (A-1144, 02-12-2026) : retirer des 70 % toute
      opération revendue sur la séance de la frontière ou après (`deborde`) ·
      ⑦ rendre les effectifs et le résumé de chaque côté.
    ⑦ UNITÉ — Les largeurs et les positions se comptent en SÉANCES de bourse.
      La part de 70 % est une FRACTION du temps (dans `frontiere_de_la_fiche`), jamais un nombre d'opérations. Les
      résumés portent un taux de réussite en POURCENTS et un gain en EUROS.
    ⑧ POURQUOI — La coupure se fait sur le TEMPS et jamais sur le nombre
      d'opérations, parce qu'une stratégie doit faire ses preuves sur des
      CONDITIONS DE MARCHÉ différentes, et que les conditions de marché suivent
      le temps. Couper sur le nombre peut mettre les deux moitiés dans le même
      régime de marché, et alors plus rien n'est testé. Ce défaut a été commis
      le 28-08-2026 avant correction.
      La largeur de la zone retirée ne peut pas être plus courte que l'horizon
      de détention. Écrite en dur à 21 séances, elle laissait déborder toute
      opération ouverte moins de 22 séances avant la frontière sur une fiche
      d'horizon 30 : le nettoyage était incomplet par construction, et l'écart
      grandissait avec l'horizon. Défaut trouvé le 29-08-2026, et corrigé en
      prenant la plus grande des deux valeurs.
      LA VERSION « SANS DÉLAI » N'A PAS D'HORIZON qui borne sa détention : aucune
      largeur fixe ne suffit. A-1106 (27-11-2026, application d'A-305 ② validé par
      Jean-Luc le 28-08-2026, « purge et embargo — Lopez de Prado 2018, chapitres 7
      et 12 ») : on RETIRE des 70 % toute opération encore ouverte à la frontière,
      puis on laisse vide une bande de 21 séances posée AVANT la frontière, comme
      pour les horizons fixes : les 30 % commencent à la même date pour toutes les
      versions. « Encore ouverte » se lit ici « pas refermée avant le début de la
      bande » : une opération refermée DANS la bande lirait des séances que la
      bande laisse vides, et la moulinette, qui ne lit pas la bande, la voit
      ouverte (FIN_DES_DONNEES) ; ainsi le juge et la moulinette, qui appellent
      cette même fonction (R-708), purgent les mêmes opérations (lecture du lot
      L1CORR2, signalée dans sa note).
      LA BANDE NE SUFFIT PAS À UN HORIZON CHIFFRÉ DE 21 SÉANCES OU PLUS (banc B2,
      02-12-2026, A-1144) : la bande se range sur la date du SIGNAL, l'achat se fait
      le lendemain (R-601) et la vente h séances après l'achat ; un signal posé
      h + 1 séances avant la frontière passe la bande et se revend SUR la frontière
      (prouvé : h = 30, achat 1987-12-08, vente 1988-01-19 = la frontière du monde
      fictif ; 4 idées sur 240 du banc tombaient). La purge à la frontière (⑥ter)
      tient pour tout horizon et toute séance sans cours ; pour un horizon de 20
      séances au plus, sans séance manquante, elle ne retire rien (la vente tombe
      au plus tard la veille de la frontière).
    ⑨ CE QUI CLOCHE —
      ① Les deux formes courtes du dictionnaire rendu font tomber le seul
      appelant de production. Le juge des stratégies lit les cases `res_70` et `res_30`
      juste après l'appel ; ces cases n'existent ni sur une liste vide, ni quand
      aucune date n'est reconnue. Mesuré le 19-09-2026 : la lecture rend
      `KeyError: 'res_70'`, que le juge des stratégies rattrape et affiche sous la forme
      « COUPURE 70/30 non mesuree : 'res_70' ». Un lecteur voit un nom de case
      Python, pas la raison, qui est que la période ne portait aucune opération
      reconnue.
      ② La zone retirée n'est retirée que d'un seul côté de la frontière. Les
      opérations rangées avant le sont si leur rang est inférieur à la frontière
      MOINS la largeur, et celles rangées après si leur rang dépasse la
      frontière — sans largeur. La littérature citée décrit deux gestes, la
      purge et l'embargo ; seul le premier est appliqué.
      ③ La frontière est prise sur le CALENDRIER et non sur les opérations. Si
      les opérations sont concentrées dans le premier tiers de la période, la
      partie jamais vue peut n'en contenir aucune, et la fonction rendra deux
      résumés dont l'un porte zéro opération sans qu'aucun avertissement ne le
      dise.
      ④ Les seuils de la méthode vivent ici et nulle part ailleurs : 21 séances
      et sept dixièmes. Recherche du mot « embargo » dans
      `gouvernance/REGISTRE_REGLES.md` le 19-09-2026 : zéro occurrence. Les 21
      séances portent leur source publiée dans ce texte, la coupure aux sept
      dixièmes n'en porte aucune.
    ⑩ EFFET — Aucun : elle lit. Aucun fichier, aucun réseau, aucune donnée
      modifiée, rien d'affiché. Elle construit une copie triée du calendrier et
      trois listes d'opérations.
    ⑪ TERMINAISON — Rend la main dans tous les cas que son appelant lui donne,
      calendrier vide compris (mesuré le 12-11-2026 : elle rend alors le motif
      « aucune date de signal reconnue au calendrier »). LÈVE ValueError si la
      frontière manque (« la frontière est exigée ») ; depuis le 28-11-2026
      (A-1106), un horizon « aucune » ne lève plus : il est coupé par la purge ;
      le juge des stratégies rattrape et affiche « COUPURE 70/30 non mesuree ».
      LÈVE aussi ValueError (15-11-2026, A-751 ②, RT-2 de Cowork du 13-11-2026)
      si la frontière est vide ou faite de blancs (« la frontière est exigée »),
      ou si elle tombe hors du calendrier non vide reçu (« hors du calendrier ») :
      avant ce geste, « » coupait à la première séance et « 2030-01-01 » rangeait
      toutes les opérations avant la frontière, sans bruit. Aucun appelant de
      production n'atteint ces cas le 15-11-2026 (la frontière vient de
      `frontiere_de_la_fiche`, sur le calendrier des mêmes bornes).
      Un de ses appels peut ne pas revenir : `_resume` rend toujours la main.
      [sort: non]
    ⑫ DÉFINITIONS
      la purge : le retrait, du côté apprentissage, des opérations qui
        chevauchent la partie jamais vue
      l'embargo : l'élargissement de l'écart entre les deux parties, ici la zone
        de séances retirée des comptes
      la partie jamais vue : la fin de la période, celle sur laquelle la
        stratégie n'a pas été réglée, et donc la seule qui prouve quelque chose
      une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
      l'horizon : le nombre de séances pendant lesquelles une position est tenue
        si ni l'objectif de gain ni la perte acceptée ne sont atteints
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      la fiche : la ligne d'une stratégie au registre des stratégies `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte acceptée, son horizon et son univers
    
      PRODUCTION : l etat d une strategie dont le seuil d operations est atteint et les resultats conformes, donc exploitee.
      la raison : le texte court qui dit pourquoi une lecture a échoué, retenu sous le nom `motif`
      le Chat : la conversation qui rédige la gouvernance du projet et dépose ses versions
      le module de statistiques : le programme qui porte le voisinage des réglages et le pire creux, `programmes/MODULE_STATISTIQUES_Lun_24-08-2026_22h00.py`.
      le résumé : le fichier `registre_experiences_resume.csv`, une ligne par balayage — une série d'essais faits d'un coup sur une même stratégie
      un motif : un morceau de nom passé à une fonction de recherche, par exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du fichier.
      une fiche : la ligne qui décrit une stratégie dans le registre des stratégies, `donnees/cac40_strategies.csv` — son identifiant, ses réglages et ce qu'elle déclare.
      une fraction : la façon d'écrire un pourcentage entre 0 et 1 — 0,040 pour +4 % — par opposition au pourcent, qui écrirait 4.0
"""
    # L'EMBARGO NE PEUT PAS ETRE PLUS COURT QUE L'HORIZON DE DETENTION.
    # Defaut trouve le 29/08 : 21 seances etaient ecrites en dur alors que la
    # fiche jugee portait un horizon de 30. Une operation ouverte 22 seances
    # avant la frontiere debordait donc dans la partie « jamais vue » — le
    # nettoyage etait incomplet PAR CONSTRUCTION, et l'ecart grandit avec
    # l'horizon. Les 21 seances de la litterature valent pour un horizon plus
    # court ; on prend donc le PLUS GRAND des deux.
    aucune = horizon is _commun().HORIZON_AUCUNE
    if embargo_seances is None:
        embargo_seances = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))
    if frontiere is None or not str(frontiere).strip():
        raise ValueError("coupure_70_30 : la frontière est exigée (frontiere=, rendue par frontiere_de_la_fiche)")
    cal = sorted(seances_projet)
    # UNE FRONTIÈRE HORS DU CALENDRIER NE COUPE RIEN (RT-2 de Cowork, 13-11-2026 ; réparé le 15-11-2026, A-751 ②) :
    # après la dernière séance, toutes les opérations tombaient avant elle et la partie jamais vue restait vide sans
    # bruit ; avant la première, c'est la partie de réglage qui restait vide. Un calendrier vide garde son motif.
    if cal and not (cal[0] <= frontiere <= cal[-1]):
        raise ValueError("coupure_70_30 : frontière %s hors du calendrier (%s -> %s)" % (frontiere, cal[0], cal[-1]))
    if not ops:
        # SANS OPÉRATION, LA BANDE A QUAND MÊME UNE LARGEUR (réunion I1 du 28-11-2026 : la moulinette écrivait alors
        # `embargo_seances` vide, et le tri arrêtait 245 versions à durée chiffrée de C5E10-OBS-V1, épreuves GitHub du
        # 28-11, passage 46146140308) : la largeur ne dépend que de l'horizon, elle est rendue pour toute version.
        # LE NOMBRE RETIRÉ PAR LA PURGE EST TOUJOURS RENDU (lot A, 03-12-2026, AFF-RETIRES-PAR-LA-PURGE ; R-505 v2 ⑥,
        # A-1106 : « leur nombre est affiché ») : zéro, pour tout horizon, quand il n'y a aucune opération — jusque-là
        # la clé manquait pour un horizon chiffré, et un afficheur aurait lu « absent » là où il y a « zéro ».
        vide = {"n_70": 0, "n_30": 0, "n_ecartes": 0, "embargo_seances": embargo_seances, "n_purgees": 0}
        # LES OPÉRATIONS DES 70 %, SUR DEMANDE (réunion 2, 03-12-2026, ligne E4-3) : la liste vide
        return dict(vide, operations_70=[]) if rendre_les_operations else vide
    rang = {d: i for i, d in enumerate(cal)}
    connues = [o for o in ops if o["date_signal"] in rang]
    if not connues:
        return {"motif": "aucune date de signal reconnue au calendrier"}
    # LA FRONTIÈRE N'EST PLUS CALCULÉE ICI (superviseur R-759 de la mission TRI, 12-11-2026) : elle est REÇUE de
    # `frontiere_de_la_fiche`, la seule fonction qui l'établit. Son rang est celui de la première séance qui ne la
    # précède pas : pour une frontière calculée, c'est exactement l'ancien `int(len(cal) * part)` (borné). La date
    # rendue est la séance où l'on coupe RÉELLEMENT (M1, 12-11-2026).
    i_frontiere = next((i for i, d in enumerate(cal) if d >= frontiere), len(cal))
    frontiere = cal[i_frontiere] if i_frontiere < len(cal) else frontiere

    avant, apres, ecartes = [], [], []
    for o in connues:
        r = rang[o["date_signal"]]
        if r < i_frontiere - embargo_seances:
            avant.append(o)
        elif r > i_frontiere:
            apres.append(o)
        else:
            ecartes.append(o)          # la zone d'embargo, retiree des deux cotes
    # LA PURGE DE LA VERSION « SANS DÉLAI » (A-1106) : hors des 70 % toute opération qui n'est pas refermée avant la
    # première séance de la bande, quelle que soit sa durée.
    purgees = []
    if aucune:
        debut_bande = cal[max(i_frontiere - embargo_seances, 0)]
        # une position NON TERMINÉE se reconnaît par la seule règle `est_non_terminee` (réunion I1, R-708)
        purgees = [o for o in avant if purgee_sans_delai(o, debut_bande)]
    elif i_frontiere < len(cal):
        # HORIZON CHIFFRÉ : AUCUNE POSITION DES 70 % NE SE REVEND SUR LA FRONTIÈRE OU APRÈS (A-1144, banc B2 du
        # 02-12-2026) — la bande, rangée sur la date du SIGNAL, laisse passer la vente d'un signal posé h + 1 séances
        # avant la frontière dès que h ≥ 21, et toute vente retardée par une séance sans cours (`deborde`, ⑧).
        purgees = [o for o in avant if deborde(o, cal[i_frontiere])]
    _p = {id(o) for o in purgees}
    avant = [o for o in avant if id(o) not in _p]
    rendu = {"frontiere": frontiere, "embargo_seances": embargo_seances,
             "n_70": len(avant), "n_30": len(apres), "n_ecartes": len(ecartes), "n_purgees": len(purgees),
             "res_70": _resume(avant), "res_30": _resume(apres)}
    # LES OPÉRATIONS DES 70 %, SUR DEMANDE (réunion 2, 03-12-2026 ; ligne E4-3 de la grille) : la moulinette juge
    # « pas de perte à coup sûr dans un type de marché où la version joue » sur CES opérations-là, celles que la coupe
    # garde (la seule coupe, R-708) ; la case n'existe que si on la demande — les autres appelants ne changent pas.
    if rendre_les_operations:
        rendu["operations_70"] = list(avant)
    return rendu


def fin_de_la_partie_de_reglage(seances_de_la_fiche, horizon, frontiere):
    """Rend la DERNIÈRE séance des 70 % qui reste après le retrait de la bande, et la largeur de cette bande.

    ① RÔLE — Dire jusqu'où la moulinette a le droit de LIRE des cours : les 70 % les plus anciens, moins la bande
      retirée entre les deux parties (R-505 v2, étape 3 : « la moulinette joue toutes les versions […] sur les 70 % les
      plus anciens » ; ⑥ « LA COUPURE ET SA BANDE RETIRÉE (PURGE ET EMBARGO) »).
    ② CONTEXTE D'APPEL — `programmes/JOUER_LES_VERSIONS.py` (`main`, une fois, avec l'horizon chiffré le plus long de la
      combinatoire) ; `JUGE_DES_STRATEGIES.jeton_de_reglage` (l'horizon de la fiche). Depuis le 27-11-2026 (lot L1-CORR
      du plan R505, A-1078).
    ③ ENTRÉE — `seances_de_la_fiche` : les dates de séance des cours lus comprises dans les bornes de la fiche, toutes
      valeurs réunies (le calendrier que `coupure_70_30` reçoit du juge) · `horizon` : un horizon chiffré, entier > 0,
      en séances, ou `COMMUN.HORIZON_AUCUNE` (bande de 21 séances, A-1106) · `frontiere` : la date rendue par `frontiere_de_la_fiche`.
    ④ CONDITIONS D'ENTRÉE — Celles de `coupure_70_30`. Un horizon « aucune » est admis depuis le 28-11-2026 (A-1106 :
      la version « sans délai » est coupée par la purge, puis 21 séances d'embargo avant la frontière).
    ⑤ SORTIE — DEUX valeurs : la dernière séance gardée dans les 70 % (AAAA-MM-JJ), ou None si aucune séance ne l'est ;
      la largeur de la bande, en séances. Exemple : calendrier de 100 séances, frontière au rang 70, horizon 5 →
      bande de 21, dernière séance gardée = la séance de rang 48.
      [rend: 2]
    ⑥ TRAITEMENT — ① fabriquer une opération fictive par séance (date de signal et de sortie = la séance, gain nul) · ② les passer à
      `coupure_70_30` avec l'horizon et la frontière · ③ les séances rangées « avant » sont les `n_70` premières du
      calendrier trié (la coupure range par rang) : rendre la dernière et `embargo_seances`.
    ⑦ UNITÉ — Des séances de bourse ; des dates.
    ⑧ POURQUOI — LA RÈGLE DE LA BANDE VIT DANS `coupure_70_30` ET NULLE PART AILLEURS (R-708 : deux implémentations
      d'une même chose divergent toujours) : cette fonction ne recopie ni le « plus grand de 21 et de l'horizon », ni le
      « rang < rang de la frontière − largeur » ; elle DEMANDE à la coupure où tombe chaque séance. RELU de Cowork sur
      lot-r505-L1, défaut L1-2 (27-11-2026) : la moulinette jouait et écrivait la période entière, 30 % compris.
    ⑨ CE QUI CLOCHE — ① La bande n'est posée qu'avant la frontière (⑨ ② de `coupure_70_30`) : c'est la loi, les 30 %
      étant à la fin. ② Un trade dont le signal tombe sur la dernière séance gardée a besoin de séances APRÈS elle pour
      se revendre : c'est l'appelant qui recule la fin des achats (recul calculé, A-1100), cette fonction ne le fait pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève `coupure_70_30` (frontière absente ou hors du calendrier),
      et ValueError si la coupure ne rend pas de partie de réglage.
      [sort: non]
    """
    cal = sorted(set(seances_de_la_fiche))
    # une opération fictive par séance, refermée le jour même : la purge d'un horizon « aucune » (A-1106) n'en retire
    # aucune avant la bande, et la bande se lit comme pour un horizon fixe
    c = coupure_70_30([{"date_signal": d, "date_sortie": d, "net": 0.0} for d in cal], cal, horizon=horizon,
                      frontiere=frontiere)
    if "n_70" not in c or "embargo_seances" not in c:
        raise ValueError("fin_de_la_partie_de_reglage : la coupure ne rend pas de partie de réglage (%s)"
                         % c.get("motif", sorted(c)))
    return (cal[c["n_70"] - 1] if c["n_70"] else None), c["embargo_seances"]


def _resume(ops):
    """Rend le taux EXACT a cote de l'arrondi d'affichage.

    LA CORRECTION ETAIT ALLEE DANS LA FONCTION HOMONYME DU MAUVAIS FICHIER.
    `wr_exact` avait ete ajoute a `resumer()` du JUGE DES STRATÉGIES le 29/08 — mais la valeur
    qui part a `wilson_bas` vient d'ICI, `_resume()` du module, qui alimente
    `coupure_70_30`. Deux noms quasi identiques dans deux programmes : le
    `b.get("wr_exact", b["wr"])` du juge des stratégies retombait donc sur l'arrondi 57,1 et
    l'ecart de 0,0383 point subsistait, inchange.
    Huitieme fois dans la journee qu'une correction est juste chez celui qui la
    porte et absente chez le voisin — la famille nommee en A-308.

    ① RÔLE — Réduire une liste d'opérations à trois nombres, en rendant le taux
      de réussite SOUS DEUX FORMES : l'arrondi qui sera affiché, et la valeur
      exacte qui sera calculée. La borne basse de Wilson se déplace d'un
      dixième selon qu'on lui donne l'un ou l'autre : douze gagnantes sur vingt
      et une valent 57,142857 et non 57,1.
    ② CONTEXTE D'APPEL — Deux appelants, tous deux dans ce fichier :
      `coupure_70_30`, deux fois par appel, une par partie de la période ; et
      `fenetres_glissantes`, une fois par fenêtre. Aucun appel depuis un autre
      programme — recherche dans tous les fichiers `.py` de `programmes/` le
      19-09-2026, zéro ligne hors de ce fichier.
    ③ ENTRÉE — `ops` : une liste d'opérations, dont seule la case `net` est lue.
      Les deux appelants lui passent un sous-ensemble des opérations qu'ils ont
      eux-mêmes reçues.
    ④ CONDITIONS D'ENTRÉE — Chaque opération doit porter une case `net`. Une
      liste vide est acceptée.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend DEUX formes
      différentes. Sur une liste vide, une seule case, l'effectif à zéro —
      mesuré le 19-09-2026. Sinon quatre cases : l'effectif, le taux de
      réussite arrondi au dixième, le taux exact, et le gain net arrondi au
      centime.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre l'effectif à zéro si la liste est vide · ② compter
      les opérations dont le gain net est strictement positif · ③ rendre
      l'effectif, le taux arrondi, le taux exact et la somme des gains nets.
    ⑦ UNITÉ — L'effectif est un NOMBRE D'OPÉRATIONS. Les deux taux sont des
      POURCENTS entre 0 et 100. Le gain est en EUROS.
    ⑧ POURQUOI — Les deux taux coexistent parce qu'ils servent à deux choses
      qui ne se confondent pas : l'arrondi se lit dans un rapport, l'exact
      alimente un calcul. Un témoin nourri d'un arrondi mesure l'arrondi et non
      le calcul.
      Le fichier porte la trace de ce que coûte la confusion : la même
      correction avait été posée le 29-08-2026 dans une fonction presque
      homonyme d'un autre programme, `resumer` du juge des stratégies, alors que la
      valeur qui part au calcul vient d'ici. Le juge des stratégies lisait donc toujours
      l'arrondi 57,1 et l'écart de 0,0383 point restait entier. C'est la
      huitième occurrence en un jour d'une même famille de défaut, consignée au
      BACKLOG sous l'action A-308 : un correctif juste chez celui qui le porte
      et absent chez son voisin.
    ⑨ CE QUI CLOCHE —
      ① Une opération dont le gain net est exactement nul est comptée comme
      perdante, et rien ne le dit. La condition retenue est « strictement
      positif ». Sur une stratégie dont l'objectif et les frais s'annulent, le
      taux de réussite serait sous-estimé sans qu'aucune case rendue ne permette
      de s'en apercevoir, puisque le nombre d'opérations nulles n'est pas rendu.
      ② Les deux formes du dictionnaire n'ont pas les mêmes cases, et un
      appelant qui lit le taux sur la forme courte ne trouve rien. Le fichier
      s'en protège par des lectures prudentes dans `fenetres_glissantes`, mais
      rien dans la fonction n'impose cette prudence à un futur appelant.
      ③ Le nom prête à confusion avec `resumer` du juge des stratégies, qui fait
      presque la même chose et rend des cases différentes. Deux
      implémentations d'une même chose divergent toujours (R-708) : c'est
      exactement ce qui est arrivé le 29-08-2026, et les deux fonctions vivent
      toujours toutes les deux.
    ⑩ EFFET — Aucun : elle lit. Aucun fichier, aucun réseau, aucune donnée
      modifiée, rien d'affiché.
    ⑪ TERMINAISON — Rend toujours la main. Elle lèverait sur une opération sans
      case `net`, cas qu'aucun appelant ne produit. Aucun de ses appels ne se
      termine.
      [sort: non]
    ⑫ DÉFINITIONS
      le taux de réussite : la part des opérations qui se sont refermées sur un gain, écrite en pourcent
      la borne basse de Wilson : le taux de réussite le plus défavorable qui
        reste compatible avec ce qui a été observé
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et des
        actions du projet, où chaque ligne porte un identifiant en `A-`
    
      la trace : la liste des sources avec leur etat — LU, ABSENT ou ILLISIBLE — et un detail chiffre, affichee en pied de page.
      un témoin : un jeu de chiffres dont on connaît d'avance le résultat, employé pour prouver qu'un instrument fonctionne avant de s'en servir
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    if not ops:
        return {"n": 0}
    g = sum(1 for o in ops if o["net"] > 0)
    return {"n": len(ops), "wr": round(100 * g / len(ops), 1),
            "wr_exact": 100.0 * g / len(ops),
            "net": round(sum(o["net"] for o in ops), 2)}


def fenetres_glissantes(ops, seances_projet, n=3, embargo=None, horizon=None,
                        point_mort_pct=None):
    """Decoupe la periode en N fenetres successives et juge chacune.

    LA METHODE L'EXIGE — ETUDE 11 : « trois fenetres glissantes (walk-forward) ».
    Le juge des stratégies n'en faisait qu'UNE, la coupure 70/30, et la fonction
    `calculer_walk_forward` du module de statistiques n'etait appelee nulle part.
    Defaut releve par Jean-Luc le 29-08-2026, apres que le Chat lui eut pose une
    question dont la reponse etait ecrite dans sa propre methode.

    POURQUOI TROIS PLUTOT QU'UNE : une coupure unique repond « la strategie
    tient-elle sur la fin ? ». Trois fenetres repondent « tient-elle A CHAQUE
    FOIS ? » — et c'est la seule facon de distinguer une strategie robuste d'une
    strategie qui a eu de la chance sur une periode. Une fenetre qui s'effondre
    quand les deux autres tiennent est un signal que la coupure 70/30 masque
    entierement, puisqu'elle moyenne tout.

    ON DECOUPE LE TEMPS, JAMAIS LE NOMBRE D'OPERATIONS, et chaque frontiere
    porte son embargo, pour les memes raisons que la coupure 70/30.

    ① RÔLE — Répondre à « la stratégie tient-elle À CHAQUE FOIS ? » plutôt qu'à
      « tient-elle sur la fin ? ». La période est découpée en morceaux
      successifs de même durée, chacun est jugé séparément, et chacun est
      comparé à son point mort et non à son seul gain. Une fenêtre qui
      s'effondre pendant que les deux autres tiennent est invisible pour une
      coupure unique, qui moyenne tout.
    ② CONTEXTE D'APPEL — Deux appelants. ① `programmes/JUGE_DES_STRATEGIES.py`, à la
      main, une fois par stratégie jugée, en demandant trois fenêtres et en
      passant le point mort de la stratégie. ② `_calibrage`, cinq fois, pour
      vérifier le découpage, le verdict par point mort, la fin réellement jugée
      et le comptage des opérations écartées.
    ③ ENTRÉE — `ops` : la liste des opérations, dont les cases `date_signal` et
      `net` sont lues · `seances_projet` : toutes les dates de séance de la
      période à découper · `n` : le nombre de fenêtres, 3 par défaut, et le juge des stratégies
      passe 3 explicitement · `embargo` : la largeur en séances de la
      zone retirée en fin de chaque fenêtre, `None` par défaut · `horizon` : le
      nombre de séances pendant lesquelles une position est tenue, lu sur la
      fiche de la stratégie · `point_mort_pct` : le point mort de la stratégie
      en pourcents, `None` par défaut ; sans lui, aucun verdict n'est rendu.
      `horizon` est un entier > 0, None (non fourni), ou `COMMUN.HORIZON_AUCUNE`
      (aucune durée maximale), reconnu par identité, jamais par son texte.
      DEPUIS LE 02-12-2026 (lot A645) « aucune » ne lève plus de TypeError (contrat du
      lot 0 du 09-11-2026, retiré) : la largeur vaut alors 21 séances si `embargo`
      n'est pas donné, et chaque fenêtre PURGE ses opérations non refermées avant
      le début de sa zone retirée (`purgee_sans_delai`, la règle d'A-1106, la même
      que `coupure_70_30`).
    ④ CONDITIONS D'ENTRÉE — Les dates doivent s'écrire de la même façon dans les
      opérations et dans le calendrier. Le nombre de fenêtres demandé doit être
      au moins 1. Le calendrier doit porter au moins autant de séances que de
      fenêtres, sans quoi les premières fenêtres sont vides.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend DEUX formes
      différentes. Quand la liste ou le calendrier sont vides, ou qu'aucune date
      n'est reconnue : deux cases, un nombre de fenêtres à zéro et un motif en
      clair. Dans le cas normal : onze cases, dont la liste des fenêtres, le
      nombre d'opérations écartées par les zones retirées, le point mort employé
      et trois verdicts d'ensemble.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre un motif si la liste ou le calendrier sont vides ·
      ② si aucune largeur n'est imposée, prendre la plus grande des deux valeurs
      entre la largeur publiée (`EMBARGO_PUBLIE_SEANCES`, 21 séances) et l'horizon ;
      pour « aucune », la largeur publiée seule (loi `bande_retiree_sans_delai`,
      A-1106) — lue et non recopiée depuis la réunion 2 du 02-12-2026 (COUP-5,
      R-708 : le 21 était écrit en dur) · ③ numéroter les séances dans l'ordre ·
      ④ ne garder que les opérations reconnues au calendrier · ⑤ découper le
      calendrier en morceaux de même longueur, le dernier prenant le reste ·
      ⑥ pour chaque morceau, garder les opérations nées entre son début et sa
      fin moins la zone retirée ; pour « aucune », retirer en plus (purge) celles
      que `purgee_sans_delai` désigne, comptées dans `n_purgees` ; puis en retirer
      toute opération revendue sur la première séance de la fenêtre suivante ou
      après (`deborde`, A-1144, 02-12-2026 : même défaut que la coupure 70/30 pour
      un horizon de 21 séances ou plus) · ⑦ noter pour chaque fenêtre la fin RÉELLEMENT
      jugée et la fin du découpage, qui diffèrent de la largeur retirée ·
      ⑧ pour chaque fenêtre portant au moins 5 opérations, calculer la borne
      basse de Wilson et dire si elle passe le point mort · ⑨ compter les
      opérations qui ne sont dans aucune fenêtre · ⑩ rendre l'ensemble avec les
      verdicts.
    ⑦ UNITÉ — Les largeurs, les positions et les fins se comptent en SÉANCES de
      bourse. Les taux et le point mort sont des POURCENTS entre 0 et 100. Les
      gains sont en EUROS.
    ⑧ POURQUOI — Une fenêtre se juge contre SON point mort, jamais sur son seul
      gain. La première version ne regardait que le gain, et le juge des stratégies
      imprimait « les trois fenetres sont GAGNANTES » alors que la première
      fenêtre était SOUS le point mort pour les trois stratégies mesurées le
      29-08-2026 : 35,4 contre 43,1, 38,7 contre 43,1, 25,4 contre 32,9. La
      règle était écrite vingt lignes plus haut, dans le bloc de la coupure en
      deux, et absente ici — la famille de défaut consignée au BACKLOG sous
      l'action A-308 — et cette fois elle produisait une phrase fausse en gras
      dans un rapport qu'on lit vite.
      La fin affichée est la fin RÉELLEMENT jugée et non celle du découpage,
      parce que la zone retirée ampute chaque fenêtre de 21 séances : afficher la
      fin entière faisait chercher une opération du 15-10-2024 dans une fenêtre
      qui s'arrêtait au 01-10, sans que rien ne le dise.
      Et les opérations tombées dans les zones retirées sont COMPTÉES : sans
      cette case, un lecteur qui additionne les trois fenêtres trouve un total
      inférieur au nombre d'opérations sans savoir pourquoi — jusqu'à 12 sur 56
      pour la stratégie mesurée le 29-08-2026, soit une sur cinq.
    ⑨ CE QUI CLOCHE —
      ① Le verdict d'ensemble ne porte que sur les fenêtres jugeables, et le
      nombre de fenêtres écartées n'est pas rendu séparément. Une période où
      deux fenêtres sur trois porteraient moins de 5 opérations rendrait
      « toutes tiennent » sur la foi d'une seule fenêtre, et seule la lecture
      du détail permettrait de s'en apercevoir.
      ② Le seuil de 5 opérations qui rend une fenêtre jugeable est écrit dans
      le code et nulle part ailleurs, et il n'a pas de source citée,
      contrairement aux 21 séances de la zone retirée qui portent la leur dans
      ce texte.
      ③ Le découpage en morceaux de même longueur jette les séances restantes
      dans la dernière fenêtre. Sur un calendrier de 100 séances découpé en 3,
      les deux premières fenêtres en portent 33 et la dernière 34 : les fenêtres
      ne sont pas comparables à durée égale, et rien ne le signale.
      ④ Un nombre de fenêtres supérieur au nombre de séances rend des fenêtres
      vides sans avertissement : la longueur d'un morceau devient zéro, et
      toutes les fenêtres sauf la dernière commencent et finissent au même
      point.
    ⑩ EFFET — Aucun : elle lit. Aucun fichier, aucun réseau, aucune donnée
      modifiée, rien d'affiché. Elle construit une copie triée du calendrier et
      une liste par fenêtre.
    ⑪ TERMINAISON — Rend la main dans tous les cas que ses appelants lui
      donnent. PEUT LEVER sur un nombre de fenêtres nul, la division tombant
      alors ; le juge des stratégies rattrape et affiche « TROIS FENETRES non
      mesurees ». Deux de ses appels peuvent ne pas revenir en théorie :
      `_resume` et `wilson_bas` rendent toutes deux toujours la main.
      [sort: non]
    ⑫ DÉFINITIONS
      une fenêtre : un morceau de la période, jugé séparément des autres
      l'embargo : l'élargissement de l'écart entre les deux parties, ici la zone de séances retirée des comptes
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      la borne basse de Wilson : le taux de réussite le plus défavorable qui
        reste compatible avec ce qui a été observé
      une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
      l'horizon : le nombre de séances pendant lesquelles une position est tenue
        si ni l'objectif de gain ni la perte acceptée ne sont atteints
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et des
        actions du projet, où chaque ligne porte un identifiant en `A-`
    
      le Chat : la conversation qui rédige la gouvernance du projet et dépose ses versions
      un motif : un morceau de nom passé à une fonction de recherche, par exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du fichier.
      un signal : le repérage, sur la dernière séance connue, d'une configuration de cours qui déclenche une simulation d'achat.
"""
    if not ops or not seances_projet:
        return {"n_fenetres": 0, "motif": "operations ou calendrier absents"}
    aucune = horizon is _commun().HORIZON_AUCUNE
    if embargo is None:
        # « aucune » : la largeur publiée seule (A-1106, loi `bande_retiree_sans_delai`), la durée étant tenue par la
        # purge plus bas ; la largeur publiée est LUE, jamais recopiée (R-708 ; COUP-5, réunion 2 du 02-12-2026)
        embargo = EMBARGO_PUBLIE_SEANCES if aucune else max(EMBARGO_PUBLIE_SEANCES, int(horizon or 0))
    cal = sorted(seances_projet)
    rang = {d: i for i, d in enumerate(cal)}
    connues = [o for o in ops if o["date_signal"] in rang]
    if not connues:
        return {"n_fenetres": 0, "motif": "aucune date reconnue"}
    n_purgees = 0

    taille = len(cal) // n
    fenetres = []
    for k in range(n):
        i_debut = k * taille
        i_fin = (k + 1) * taille if k < n - 1 else len(cal)
        # l'embargo retire les operations nees juste avant la fin de la fenetre,
        # qui deborderaient sur la suivante
        dedans = [o for o in connues
                  if i_debut <= rang[o["date_signal"]] < i_fin - embargo]
        # SANS DÉLAI, UNE POSITION PEUT ENJAMBER LA FENÊTRE SUIVANTE (lot A645, 02-12-2026) : la règle d'A-1106,
        # celle de la coupure, s'applique à chaque fin de fenêtre ; sinon une fenêtre serait jugée sur les cours de
        # la suivante ; la dernière aussi, pour qu'aucune fenêtre ne lise un cours après la fin qu'elle affiche.
        if aucune:
            _debut_bande = cal[min(max(i_fin - embargo, 0), len(cal) - 1)]
            _p = [o for o in dedans if purgee_sans_delai(o, _debut_bande)]
            n_purgees += len(_p)
            dedans = [o for o in dedans if not any(o is q for q in _p)]
        # AUCUNE POSITION D'UNE FENÊTRE NE SE REVEND SUR LA PREMIÈRE SÉANCE DE LA SUIVANTE (A-1144, même propriété que
        # la coupure 70/30, `deborde`) : elle va alors avec les écartées, que `n_ecartees_embargo` compte.
        if i_fin < len(cal):
            dedans = [o for o in dedans if not deborde(o, cal[i_fin])]
        # LA FENETRE AFFICHE LA FIN QU'ELLE JUGE, PAS CELLE DU DECOUPAGE.
        # L'embargo retire les operations nees dans les dernieres seances ; la
        # fin REELLEMENT jugee est donc anterieure a la fin du decoupage — de
        # 21 seances a chaque fenetre, mesure le 29/08. Afficher la fin entiere
        # faisait chercher une operation du 15-10-2024 dans une fenetre qui
        # s'arretait au 01-10, sans que rien ne le dise. Un chiffre ne s'emploie
        # qu'avec ce qu'il mesure — ici sur une date.
        r = _resume(dedans)
        _i_jugee = max(i_debut, min(i_fin - embargo, len(cal)) - 1)
        fenetres.append({
            "n_fenetre": k + 1,
            "debut": cal[i_debut],
            "fin": cal[_i_jugee],
            "fin_decoupage": cal[min(i_fin - 1, len(cal) - 1)],
            "embargo_seances": embargo,
            "n": r["n"],
            "wr": r.get("wr"),
            "wr_exact": r.get("wr_exact"),
            "net": r.get("net"),
        })
    # UNE FENETRE SE JUGE CONTRE SON POINT MORT, PAS SUR SON SEUL GAIN.
    # Premiere version : « toutes_positives » ne regardait que le net. Le juge des stratégies
    # imprimait donc « les trois fenetres sont GAGNANTES » alors que la premiere
    # fenetre est SOUS le point mort pour les trois strategies mesurees le
    # 29/08 — QA-V1 35,4 contre 43,1 · OBS-V1 38,7 contre 43,1 · C5-EI-PARAMS
    # 25,4 contre 32,9. La regle « un taux se juge contre son point mort » etait
    # juste dans le bloc de la coupure et absente vingt lignes plus loin :
    # A-308 a l'identique, et cette fois elle produisait une phrase FAUSSE en
    # gras dans un rapport qu'on lit vite.
    utiles = [f for f in fenetres if f["n"] >= 5]
    for f in utiles:
        f["au_pire"] = wilson_bas(f["n"], f.get("wr_exact") if f.get("wr_exact")
                                  is not None else f["wr"])
        if point_mort_pct is not None and f["au_pire"] is not None:
            f["tient"] = f["au_pire"] > point_mort_pct
        else:
            f["tient"] = None
    # ON DIT CE QUE L'EMBARGO LAISSE DEHORS.
    # Les fenetres affichent leur vraie fin depuis le 29/08 — mais les
    # operations qui tombent dans les trous d'embargo n'etaient comptees NULLE
    # PART. Mesure du jour : 12 operations sur 56 pour la candidate, une sur
    # cinq. Un lecteur qui additionne les trois fenetres trouve un compte faux
    # sans savoir pourquoi. Le retrait est juste, son silence ne l'etait pas.
    _dans = sum(f["n"] for f in fenetres)
    _dehors = len(connues) - _dans
    return {"n_fenetres": n, "embargo_seances": embargo,
            "fenetres": fenetres,
            "n_utiles": len(utiles),
            "n_operations": len(connues),
            "n_dans_fenetres": _dans,
            "n_ecartees_embargo": _dehors,
            "point_mort": point_mort_pct,
            "toutes_gagnantes": all(f["net"] and f["net"] > 0 for f in utiles)
                                if utiles else None,
            "toutes_tiennent": (all(f["tient"] for f in utiles)
                                if utiles and point_mort_pct is not None
                                else None),
            "n_sous_le_point_mort": sum(1 for f in utiles if f.get("tient") is False),
            **({"n_purgees": n_purgees} if aucune else {})}


def purgee_sans_delai(o, debut_bande):
    """Dit si UNE opération d'une version « sans délai » est PURGÉE d'une partie qui s'arrête avant `debut_bande`.

    ① RÔLE — L'endroit UNIQUE (R-708 : deux implémentations d'une même chose divergent toujours) de la règle d'A-1106 :
      une opération qui n'est pas refermée AVANT la première séance de la bande retirée sort de la partie qui précède
      la bande ; elle n'est comptée nulle part.
    ② CONTEXTE D'APPEL — `coupure_70_30` (la bande avant la frontière 70/30) et `fenetres_glissantes` (la bande en fin
      de chaque fenêtre), pour un horizon « aucune » seulement. Depuis le 02-12-2026 (lot A645).
    ③ ENTRÉE — `o` : une opération (cases `motif`, `date_sortie`, AAAA-MM-JJ) · `debut_bande` : la date de la première
      séance de la bande (AAAA-MM-JJ).
    ④ CONDITIONS D'ENTRÉE — Les dates s'écrivent AAAA-MM-JJ, comparables comme textes.
    ⑤ SORTIE — UNE valeur : vrai si l'opération n'a pas de date de sortie ou si celle-ci n'est pas strictement
      antérieure à `debut_bande` ; faux sinon. Depuis A-1154 (02-12-2026) une position NON TERMINÉE est vendue au
      dernier cours : sa date de sortie (la dernière séance) la purge d'elle-même, sans règle à part.
      [rend: 1]
    ⑥ TRAITEMENT — ① sortie absente → vrai · ② sinon comparer la date de sortie au début de la bande.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — A-1106 (APPLIQUÉ le 27-11-2026, application d'A-305 ② validé par Jean-Luc le 28-08-2026, purge de
      López de Prado 2018) et R-505 v2, table, ligne `bande_retiree_sans_delai`. La règle retenue est LA PLUS STRICTE
      des deux lectures possibles (« ouverte à la frontière » ou « ouverte au début de la bande ») : une partie n'est
      jamais jugée sur un cours qui lui est postérieur, ni sur un cours de la bande. Exemple réel : la coupure de C5 ;
      une opération signalée avant la bande et vendue dans la bande est retirée des 70 %.
    ⑨ CE QUI CLOCHE — ① La loi écrit « encore ouverte à la frontière » ; le code (depuis le 28-11-2026) retire aussi
      celles qui se referment DANS la bande : plus strict que le texte, consigné pour le Chat (note du lot A645).
      ② Une opération purgée n'est comptée NI dans la partie qui précède NI dans la suivante : son résultat est perdu
      pour le jugement (seul son nombre est rendu).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; ne lève pas sur une opération sans `date_sortie` (elle est non terminée, vrai).
      [sort: non]
    """
    return not o.get("date_sortie") or not o["date_sortie"] < debut_bande


# ─────────────────────────────────────────────────────────────────────
# LES ÉPOQUES — R-505 ⑦ — et LE GROUPE TÉMOIN — R-505 ⑪ (lot S_per, étape D, 05-11-2026)
# ─────────────────────────────────────────────────────────────────────

def lire_les_epoques(texte, annees_d_examen, seances):
    """Lit le champ « epoques » d'une déclaration datée et rend les époques, avec leur part des séances.

    ① RÔLE — Transformer le découpage écrit dans la déclaration (« AAAA-MM-JJ..AAAA-MM-JJ ; … ») en
      une liste d'époques vérifiée, et dire, pour chacune, quelle part des séances des années d'examen
      elle porte. R-505 ⑦ exige que les époques soient « fixées d'avance » : le découpage vient donc de
      la déclaration et de nulle part ailleurs ; s'il manque ou s'il est faux, rien ne le remplace.
    ② CONTEXTE D'APPEL — Le juge de la loi (lot JG, À VENIR) une fois par verdict, avec le champ
      `epoques` et le champ `annees_d_examen` de la déclaration datée (contrat DECLARATION_DATEE) et les
      séances du calendrier (`programmes/CALENDRIER_DE_LA_BOURSE.py`, `seances_entre`). Relevé le
      05-11-2026 : seule l'épreuve `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py` l'appelle aujourd'hui.
    ③ ENTRÉE — `texte` : le champ `epoques`, des morceaux « début..fin » séparés par « ; » ·
      `annees_d_examen` : le champ du même nom, un seul morceau « début..fin » · `seances` : les
      séances de bourse qui couvrent les années d'examen, des dates (`datetime.date`) ou des textes
      AAAA-MM-JJ, dans n'importe quel ordre.
    ④ CONDITIONS D'ENTRÉE — Aucune sur `texte` et `annees_d_examen` : tout défaut y est RENDU comme un
      motif, jamais levé. `seances` doit être itérable ; un élément qui n'est ni une date ni un texte
      AAAA-MM-JJ lève `ValueError`.
    ⑤ SORTIE — UNE valeur : un dictionnaire à trois cases. `epoques` : la liste, dans l'ordre du temps,
      de {"debut", "fin" (textes AAAA-MM-JJ), "seances" (entier)}, ou `None` · `parts_des_seances` : la
      liste des parts (séances de l'époque ÷ séances des années d'examen), même ordre, ou `None` ·
      `motif` : `None`, ou « NON JUGEABLE — <champ> : <raison> », qui nomme le champ de la déclaration
      en défaut (`epoques`, ou `annees_d_examen` s'il est illisible).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire les années d'examen ; illisibles → motif qui nomme `annees_d_examen` ·
      ② champ `epoques` vide ou absent → motif « champ vide » · ③ lire chaque morceau ; date illisible,
      séparateur absent ou début après la fin → motif · ④ ranger par début ; un début qui n'est pas
      APRÈS la fin de l'époque précédente → motif « chevauchement » · ⑤ une époque qui sort des années
      d'examen → motif « débordement » · ⑥ compter les séances de chaque époque ; une séance des années
      d'examen qui n'est dans aucune époque → motif « trou », qui nomme la première ; une époque sans
      séance → motif · ⑦ rendre les époques et leurs parts.
    ⑦ UNITÉ — Les dates sont des jours du calendrier ; `seances` se compte en SÉANCES ; les parts sont
      des fractions sans unité dont la somme vaut 1.
    ⑧ POURQUOI — R-505 ⑦ : « le découpage exact est fixé dans la déclaration, avant de regarder »
      (décision de Jean-Luc du 31-10-2026 à 22h49, n°58) ; « ces 4 époques sont fixées avant le test »
      (n°80). Un découpage écrit en repli dans le code serait choisi par le programme, pas déclaré :
      c'est pourquoi un champ vide rend NON JUGEABLE et n'est jamais complété. Le trou se compte en
      SÉANCES et non en jours : entre une époque qui finit le 31-12 et une qui commence le 02-01, le
      1er janvier n'est pas un trou, puisque la Bourse est fermée (R-110 : une séance se lit dans un
      calendrier, jamais dans les cours). Les parts servent au minimum calculé
      (`minimum_d_epoques_gagnantes`) : une époque longue a plus de chances d'être gagnante qu'une
      courte, à avantage égal.
    ⑨ CE QUI CLOCHE — ① Si le calendrier reçu ne couvre pas toutes les années d'examen (il commence
      après leur début, par exemple), les parts sont calculées sur ce qu'il porte, sans le dire : la
      couverture est l'affaire de l'appelant (`seances_entre` lève hors couverture). ② Les époques sont
      rangées par leur début : un champ écrit dans le désordre est accepté s'il est par ailleurs juste.
      ③ Le séparateur « .. » et « ; » est celui du commentaire du contrat (DECLARATION_DATEE) ; aucun
      autre n'est lu.
    ⑩ EFFET — Aucun : elle lit ses arguments, n'écrit rien, n'affiche rien.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError` sur une séance mal formée. Ses boucles sont
      bornées par le nombre de morceaux et de séances. Aucun de ses appels ne peut ne pas revenir : elle
      n'appelle que la bibliothèque standard (dates).
      [sort: non]
    ⑫ DÉFINITIONS
      une époque : un morceau des années d'examen, fixé dans la déclaration avant de regarder
      une séance : un jour où la Bourse de Paris tient séance, lu au calendrier
    """
    import datetime
    rendu = {"epoques": None, "parts_des_seances": None, "motif": None}
    morceaux_examen = annees_d_examen.split("..") if isinstance(annees_d_examen, str) else []
    dates_examen = []
    for morceau in morceaux_examen:
        m = morceau.strip()
        try:
            lue = datetime.date.fromisoformat(m)
            if lue.isoformat() != m:
                raise ValueError(m)
            dates_examen.append(lue)
        except ValueError:
            break
    if len(morceaux_examen) != 2 or len(dates_examen) != 2 or dates_examen[0] > dates_examen[1]:
        rendu["motif"] = "NON JUGEABLE — annees_d_examen : %r illisible (attendu AAAA-MM-JJ..AAAA-MM-JJ)" % (
            annees_d_examen,)
        return rendu
    debut_examen, fin_examen = dates_examen
    if not isinstance(texte, str) or not texte.strip():
        rendu["motif"] = ("NON JUGEABLE — epoques : champ vide, aucune époque déclarée ; le découpage se fixe "
                          "dans la déclaration, avant de regarder (R-505 ⑦), il n'est jamais complété ici")
        return rendu
    lues = []
    for morceau in texte.split(";"):
        bornes = morceau.strip().split("..")
        dates = []
        for b in bornes:
            b = b.strip()
            try:
                lue = datetime.date.fromisoformat(b)
                if lue.isoformat() != b:
                    raise ValueError(b)
                dates.append(lue)
            except ValueError:
                break
        if len(bornes) != 2 or len(dates) != 2:
            rendu["motif"] = ("NON JUGEABLE — epoques : morceau %r illisible (attendu AAAA-MM-JJ..AAAA-MM-JJ, "
                              "morceaux séparés par « ; »)" % (morceau.strip(),))
            return rendu
        if dates[0] > dates[1]:
            rendu["motif"] = "NON JUGEABLE — epoques : époque %r, le début est après la fin" % (morceau.strip(),)
            return rendu
        lues.append((dates[0], dates[1]))
    lues.sort()
    for precedente, suivante in zip(lues, lues[1:]):
        if suivante[0] <= precedente[1]:
            rendu["motif"] = ("NON JUGEABLE — epoques : chevauchement, l'époque qui commence le %s commence "
                              "avant la fin de la précédente (%s)" % (suivante[0], precedente[1]))
            return rendu
    if lues[0][0] < debut_examen or lues[-1][1] > fin_examen:
        rendu["motif"] = ("NON JUGEABLE — epoques : débordement, les époques vont du %s au %s et les années "
                          "d'examen du %s au %s" % (lues[0][0], lues[-1][1], debut_examen, fin_examen))
        return rendu
    jours = set()
    for s in seances:
        if isinstance(s, datetime.date):
            jours.add(s if not isinstance(s, datetime.datetime) else s.date())
        else:
            try:
                lue = datetime.date.fromisoformat(s) if isinstance(s, str) else None
            except ValueError:
                lue = None
            if lue is None or lue.isoformat() != s:
                raise ValueError("seance %r : ni une date ni un texte AAAA-MM-JJ" % (s,))
            jours.add(lue)
    jours_examen = sorted(j for j in jours if debut_examen <= j <= fin_examen)
    comptes = [0] * len(lues)
    for j in jours_examen:
        place = [i for i, (a, b) in enumerate(lues) if a <= j <= b]
        if not place:
            rendu["motif"] = ("NON JUGEABLE — epoques : trou, la séance du %s est dans les années d'examen et "
                              "dans aucune époque déclarée" % (j,))
            return rendu
        comptes[place[0]] += 1
    for (a, b), c in zip(lues, comptes):
        if c == 0:
            rendu["motif"] = "NON JUGEABLE — epoques : l'époque %s..%s ne porte aucune séance" % (a, b)
            return rendu
    total = sum(comptes)
    rendu["epoques"] = [{"debut": a.isoformat(), "fin": b.isoformat(), "seances": c}
                        for (a, b), c in zip(lues, comptes)]
    rendu["parts_des_seances"] = [c / total for c in comptes]
    return rendu


def beta_incomplete_regularisee(x, a, b):
    """Rend la fonction bêta incomplète régularisée I_x(a, b), par sa fraction continue : la SEULE implémentation du
    dépôt, partagée par la loi de Student et le test du signe (A-1252).

    ① RÔLE — Calculer I_x(a, b) = P(B ≤ x) pour B de loi bêta(a, b). Deux usages : la loi de Student
      (`loi_de_student_inferieure`, avec a = ddl ÷ 2 et b = ½) et la queue de la loi binomiale du test du signe
      (`probabilite_de_perte_par_le_signe` : P(X ≥ k) = I_q(k, n − k + 1), q = fréquence de perte), qui accepte des
      nombres À VIRGULE (décision de Jean-Luc du 04-12-2026 à 19h30, A-1252, « 1 » à « Garder la virgule »).
    ② CONTEXTE D'APPEL — `loi_de_student_inferieure` (une fois par appel) ; `probabilite_de_perte_par_le_signe` (une
      fois par type de marché jugé) ; l'épreuve tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py (J5 : ≥ 20 queues binomiales
      entières exactes, calculées en fractions, écart < 1e-12).
    ③ ENTRÉE — `x` : un réel · `a`, `b` : deux réels (les paramètres de la loi bêta ; ils peuvent avoir une virgule).
    ④ CONDITIONS D'ENTRÉE — `x`, `a`, `b` finis ; 0 < x < 1 ; a > 0 ; b > 0 ; sinon `ValueError`. Un booléen est
      refusé. Les bords (x = 0 ou 1, a = 0) sont à traiter par l'appelant, qui sait ce qu'ils veulent dire pour lui.
    ⑤ SORTIE — UNE valeur : I_x(a, b), entre 0 et 1.
      [rend: 1]
    ⑥ TRAITEMENT — ① tête = x^a (1 − x)^b ÷ B(a, b), en logarithmes (`math.lgamma`) · ② la fraction continue de
      Numerical Recipes (betacf, méthode de Lentz modifiée) se calcule sur (a, b, x) si x < (a + 1) ÷ (a + b + 2), sinon
      sur (b, a, 1 − x), le côté où elle converge vite · ③ I = tête × fraction ÷ a, ou 1 − tête × fraction ÷ b.
    ⑦ UNITÉ — Sans unité : x et la sortie sont des probabilités ; a et b des nombres (d'observations pour le signe).
    ⑧ POURQUOI — Ce calcul vivait DANS `loi_de_student_inferieure` (écrit le 05-11-2026 : scipy n'est pas dans le
      circuit — .github/workflows n'installe que coverage, numpy, pyflakes, cryptography, pyyaml, relu le 04-12-2026).
      A-1252 demande la même fonction pour le test du signe : elle en est SORTIE telle quelle plutôt que réécrite une
      seconde fois (R-708 : deux implémentations d'une même chose divergent toujours). Le code est celui qui était
      dans la loi de Student, aux noms près ; la loi de Student rend les MÊMES nombres au bit près (mesuré le
      04-12-2026 sur une grille de valeurs, SIGNE3). Formule : Press et al., « Numerical Recipes », §6.4 ;
      Abramowitz et Stegun, 26.5.8 ; I_q(k, n − k + 1) = P(X ≥ k) pour X binomiale (n, q) : Abramowitz et Stegun
      26.5.24.
    ⑨ CE QUI CLOCHE — ① Le plafond d'itérations est un nombre de calcul (100 fois la racine entière de a + b, plus
      100) ; s'il est atteint, elle lève au lieu de rendre une valeur fausse. ② Le critère d'arrêt (2 epsilon machine)
      est celui de la loi de Student ; précision éprouvée à 1e-12 contre des queues binomiales exactes (J5) et contre
      scipy hors du circuit (SIGNE3), pas au-delà ; non éprouvée pour a + b au-delà de quelques centaines.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError` (entrée invalide) ou `ArithmeticError` (fraction continue non
      convergée au plafond). La boucle est bornée par le plafond. Aucun de ses appels ne peut ne pas revenir : `math`
      et `sys` seulement.
      [sort: non]
    """
    import math
    import sys
    for nom, v in (("x", x), ("a", a), ("b", b)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise ValueError("bêta incomplète : %s = %r, pas un nombre fini" % (nom, v))
    if not 0 < x < 1 or a <= 0 or b <= 0:
        raise ValueError("bêta incomplète : x = %r, a = %r, b = %r — il faut 0 < x < 1, a > 0, b > 0" % (x, a, b))
    tete = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    symetrique = x >= (a + 1) / (a + b + 2)
    aa, bb, xx = (b, a, 1 - x) if symetrique else (a, b, x)
    minuscule, eps = sys.float_info.min, sys.float_info.epsilon
    c, d = 1.0, 1 - (aa + bb) * xx / (aa + 1)
    d = 1 / (d if abs(d) >= minuscule else minuscule)
    h = d
    plafond = (math.isqrt(int(aa + bb)) + 1) * 100
    m = 1
    while True:
        if m > plafond:
            raise ArithmeticError("bêta incomplète : fraction continue non convergée (x=%r, a=%r, b=%r)" % (x, a, b))
        num = m * (bb - m) * xx / ((aa - 1 + 2 * m) * (aa + 2 * m))
        d = 1 + num * d
        d = 1 / (d if abs(d) >= minuscule else minuscule)
        c = 1 + num / c
        c = c if abs(c) >= minuscule else minuscule
        h *= d * c
        num = -(aa + m) * (aa + bb + m) * xx / ((aa + 2 * m) * (aa + 1 + 2 * m))
        d = 1 + num * d
        d = 1 / (d if abs(d) >= minuscule else minuscule)
        c = 1 + num / c
        c = c if abs(c) >= minuscule else minuscule
        h *= d * c
        if abs(d * c - 1) <= 2 * eps:
            break
        m += 1
    return 1 - tete * h / aa if symetrique else tete * h / aa


def loi_de_student_inferieure(t, ddl):
    """Rend la probabilité qu'une variable de Student à `ddl` degrés de liberté soit inférieure ou égale à `t`.

    ① RÔLE — Donner la probabilité d'un résultat aussi bas que `t` sous la loi de Student, celle de la
      moyenne d'un petit échantillon dont l'écart-type est estimé. Elle sert à dire si une époque est
      « perdante à coup sûr » (R-505 ⑦).
    ② CONTEXTE D'APPEL — `probabilite_epoque_perdante`, une fois par époque ; l'épreuve
      `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py` (E4, valeurs connues).
    ③ ENTRÉE — `t` : un nombre réel · `ddl` : le nombre de degrés de liberté, un nombre réel strictement
      positif (il peut avoir une virgule : le nombre d'observations retenu en a souvent une).
    ④ CONDITIONS D'ENTRÉE — `t` fini, `ddl` fini et > 0 ; sinon `ValueError`. Un booléen est refusé.
    ⑤ SORTIE — UNE valeur : la probabilité, entre 0 et 1.
      [rend: 1]
    ⑥ TRAITEMENT — ① t = 0 rend un demi · ② sinon x = ddl ÷ (ddl + t²) et la fonction bêta incomplète
      régularisée I_x(ddl ÷ 2, ½) se calcule par sa fraction continue (méthode de Lentz modifiée), sur
      x ou sur 1 − x selon le côté où elle converge vite — `beta_incomplete_regularisee`, SORTIE d'ici le
      04-12-2026 pour être partagée avec le test du signe (A-1252, R-708), mêmes nombres au bit près ·
      ③ P(T ≤ t) = ½ I_x pour t < 0, 1 − ½ I_x sinon.
    ⑦ UNITÉ — Sans unité : `t` est un nombre d'écarts-types, la sortie une probabilité.
    ⑧ POURQUOI — Sur une époque de peu d'observations, la loi normale rend des probabilités trop
      petites et déclarerait « perdante » une époque saine (superviseur R-759 du 05-11-2026, lot S_per,
      §3). Aucune loi de Student n'existait dans `programmes/` (seule `phi_inv`, enfermée dans le module
      de statistiques), et scipy n'est pas dans le circuit. La formule est celle des manuels :
      Abramowitz et Stegun, 26.7.1 et 26.5.8 ; fraction continue de la bêta incomplète, Press et al.,
      « Numerical Recipes », §6.4.
    ⑨ CE QUI CLOCHE — ① Le plafond d'itérations est un nombre de calcul (100 fois la racine de
      ddl ÷ 2 + ½, plus 100) ; s'il est atteint, elle lève au lieu de rendre une valeur fausse.
      ② Précision éprouvée à 10⁻³ près sur trois valeurs de table (E4), pas au-delà.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError` (entrée invalide) ou laisse remonter `ArithmeticError`
      de `beta_incomplete_regularisee` (fraction continue non convergée au plafond). Aucun de ses appels ne
      peut ne pas revenir : `beta_incomplete_regularisee` est bornée par son plafond.
      [sort: non]
    """
    import math
    for nom, v in (("t", t), ("ddl", ddl)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise ValueError("%s = %r : pas un nombre fini" % (nom, v))
    if ddl <= 0:
        raise ValueError("ddl = %r : doit être strictement positif" % (ddl,))
    if t == 0:
        return 0.5
    x = ddl / (ddl + t * t)
    a, b = ddl / 2, 0.5
    if x >= 1:
        return 0.5
    i_x = beta_incomplete_regularisee(x, a, b)
    return 0.5 * i_x if t < 0 else 1 - 0.5 * i_x


def probabilite_epoque_perdante(gains_eur, n_retenu, gains_de_la_strategie=None, n_retenu_de_la_strategie=None):
    """Rend la probabilité qu'une époque aussi mauvaise vienne d'une stratégie qui ne perd pas, par Student.

    ① RÔLE — Dire si une époque est « perdante à coup sûr » au sens de R-505 ⑦ : la probabilité p de
      voir un gain moyen aussi bas si le vrai gain moyen était nul ; p petit = perdante à coup sûr.
      La comparaison au seuil est faite par l'appelant (`controle_des_epoques`), qui lit le seuil.
    ② CONTEXTE D'APPEL — `controle_des_epoques`, une fois par époque qui porte au moins une opération ;
      l'épreuve `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py` (E5, E9).
    ③ ENTRÉE — `gains_eur` : les gains nets des opérations de l'époque, en euros · `n_retenu` : le
      nombre d'observations indépendantes RETENU pour ces opérations
      (`observations_independantes(ops_de_l_epoque)["n_observations"]`), ou `None` s'il est INCONNU ·
      `gains_de_la_strategie`, `n_retenu_de_la_strategie` (A-1241, réunion 3) : les gains de TOUS les trades de la
      stratégie et leur nombre d'observations retenu ; donnés ENSEMBLE, l'écart-type est le leur et les degrés de
      liberté ceux du total (Student à VARIANCE REGROUPÉE) ; absents (None), l'ancien calcul sur les seuls gains reçus.
    ④ CONDITIONS D'ENTRÉE — Chaque gain est un nombre fini, sinon `ValueError` ; `n_retenu` est `None`
      ou un nombre fini, sinon `ValueError`.
    ⑤ SORTIE — UNE valeur : un dictionnaire {"p_perdante", "t", "ddl", "motif"} ; `p_perdante`, `t` et
      `ddl` valent `None` et `motif` dit pourquoi quand la probabilité ne se calcule pas.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les gains · ② `n_retenu` absent → motif « mesure manquante » ;
      `n_retenu` < 2 → motif (aucun degré de liberté) ; moins de deux gains → motif · ③ s = écart-type
      des gains (diviseur n − 1) ; s nul → motif · ④ t = moyenne ÷ (s ÷ √n_retenu), ddl = n_retenu − 1
      · ⑤ p = `loi_de_student_inferieure(t, ddl)`, unilatéral.
    ⑦ UNITÉ — Gains en EUROS ; `t` sans unité ; `ddl` en observations ; `p_perdante` probabilité.
    ⑧ POURQUOI — Le nombre qui divise l'écart-type est le nombre RETENU et pas le nombre d'opérations :
      des opérations ouvertes ensemble n'apportent pas autant d'information qu'elles sont nombreuses ;
      c'est la décision de Jean-Luc du 05-11-2026 à 18h33 (« 1 », n°197 : « le nombre d'observations
      indépendantes retenu = le plus petit de la mesure de ressemblance (④, n°106) et du nombre
      d'opérations qui ne se recouvrent pas (K) »). Compter les opérations ferait passer pour
      « perdante à coup sûr » une époque qui n'a que quelques occasions vraiment distinctes (E5 : 20
      opérations en 4 paquets → p 0,003 à n = 20, 0,15 à n = 4). Student plutôt que la loi normale :
      voir `loi_de_student_inferieure`, ⑧.
    ⑨ CE QUI CLOCHE — ① L'écart-type est celui des opérations, pas celui des observations retenues :
      c'est l'écart-type d'une opération, divisé par la racine du nombre retenu (formule du superviseur,
      §3). ② Le test suppose des gains à peu près normaux ; non éprouvé sur des gains très asymétriques.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`, ou laisse remonter `ArithmeticError` de
      `loi_de_student_inferieure`. Aucune boucle hors de la lecture des gains. Aucun de ses appels ne
      peut ne pas revenir : `loi_de_student_inferieure` est bornée par son plafond.
      [sort: non]
    """
    import math
    import statistics
    gains = list(gains_eur)
    for i, g in enumerate(gains):
        if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
            raise ValueError("gain n°%d = %r : pas un nombre fini" % (i, g))
    rendu = {"p_perdante": None, "t": None, "ddl": None, "motif": None}
    if n_retenu is None:
        rendu["motif"] = "MESURE MANQUANTE : nombre d'observations indépendantes retenu INCONNU"
        return rendu
    if isinstance(n_retenu, bool) or not isinstance(n_retenu, (int, float)) or not math.isfinite(n_retenu):
        raise ValueError("n_retenu = %r : pas un nombre fini" % (n_retenu,))
    if n_retenu < 2:
        rendu["motif"] = ("NON TRANCHÉE : %s observation(s) retenue(s), il en faut au moins 2 pour un écart-type"
                          % (n_retenu,))
        return rendu
    if len(gains) < 2:
        rendu["motif"] = "NON TRANCHÉE : %d gain(s), il en faut au moins 2 pour un écart-type" % len(gains)
        return rendu
    regroupee = gains_de_la_strategie is not None or n_retenu_de_la_strategie is not None
    if regroupee:
        # A-1241 (Jean-Luc, 03-12-2026 à 21h47, « 1 ») : VARIANCE REGROUPÉE — l'écart-type de TOUS les trades de la
        # stratégie et les degrés de liberté du total ; la moyenne reste celle des gains reçus (le type)
        tous = list(gains_de_la_strategie or [])
        for i, g in enumerate(tous):
            if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
                raise ValueError("gain de la stratégie n°%d = %r : pas un nombre fini" % (i, g))
        if n_retenu_de_la_strategie is None:
            rendu["motif"] = ("MESURE MANQUANTE : nombre d'observations indépendantes retenu de la stratégie INCONNU "
                              "(variance regroupée, A-1241)")
            return rendu
        if len(tous) < 2 or n_retenu_de_la_strategie < 2:
            rendu["motif"] = ("NON TRANCHÉE : %d trade(s), %s observation(s) retenue(s) pour toute la stratégie : il en "
                              "faut au moins 2 pour l'écart-type regroupé (A-1241)" % (len(tous), n_retenu_de_la_strategie))
            return rendu
        s = statistics.stdev(tous)
        ddl = n_retenu_de_la_strategie - 1
    else:
        s = statistics.stdev(gains)
        ddl = n_retenu - 1
    if s == 0:
        rendu["motif"] = "NON TRANCHÉE : les %d gains sont égaux, écart-type nul" % len(gains)
        return rendu
    t = (math.fsum(gains) / len(gains)) / (s / math.sqrt(n_retenu))
    rendu.update(t=t, ddl=ddl, p_perdante=loi_de_student_inferieure(t, ddl))
    return rendu

def probabilite_de_perte_par_le_signe(gains_du_type_eur, gains_de_la_strategie_eur, n_retenu):
    """Rend la probabilité de voir AU MOINS autant de trades perdants dans un type de marché si ce type perdait aussi
    souvent que toute la stratégie : le TEST DU SIGNE du contrôle « perte à coup sûr » d'un type (A-1246).

    ① RÔLE — Le second test du contrôle « perte à coup sûr » d'un type de marché (contrôle 3 de l'étape 5, ligne E4-3
      de la grille R-505 v2 ; contrôle après coup A-1096) : il ne regarde pas les montants, seulement si chaque trade
      du type a gagné ou perdu. Décision de Jean-Luc du 04-12-2026 à 00h13 (A-1246, « 1 » à l'option « Ajouter le test
      du signe ») : « si l'un des deux tests dit "perte à coup sûr", le type est bloqué » ; le premier test (Student à
      variance regroupée, A-1241) n'est pas touché. DEPUIS A-1255 (Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement
      l'afficher ») : CE TEST NE BLOQUE PLUS ; sa probabilité est AFFICHÉE dans la colonne « pertes plus fréquentes
      qu'ailleurs » de la ligne du type, avec ⚠️ sous le seuil. La comparaison au seuil est faite par l'appelant.
    ② CONTEXTE D'APPEL — `perte_a_coup_sur_d_un_type`, une fois par type qui porte au moins une opération (donc par
      ses deux appelants, `controle_ou_la_version_joue` et `controle_des_types_de_marche`) ; l'épreuve
      tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py (J5, J6).
    ③ ENTRÉE — `gains_du_type_eur` : les gains nets des trades du type, en euros · `gains_de_la_strategie_eur` : les
      gains nets de TOUS les trades de la stratégie (le type compris), en euros — ceux que l'appelant donne déjà à la
      variance regroupée d'A-1241 · `n_retenu` : le nombre d'observations indépendantes RETENU pour les trades du type
      (`compte_des_observations_independantes(ops_du_type)[0]["n_observations"]`, n°197, A-1611 — le même que Student),
      nombre à virgule,
      ou None s'il est INCONNU. OBLIGATOIRE : aucun appel ne retombe en silence sur le compte des trades un par un.
    ④ CONDITIONS D'ENTRÉE — Chaque gain est un nombre fini, sinon `ValueError` ; un booléen est refusé ; `n_retenu`
      est None ou un nombre fini strictement positif, sinon `ValueError`.
    ⑤ SORTIE — UNE valeur : un dictionnaire {"p_signe", "pertes", "n", "pertes_retenues", "n_retenu",
      "frequence_de_perte", "motif"} ; `p_signe` vaut None et `motif` dit pourquoi quand la probabilité ne se calcule
      pas (aucun trade dans le type ou dans la stratégie ; `n_retenu` INCONNU) ; sinon `motif` vaut None.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les gains · ② aucun trade → motif « NON TRANCHÉE » · ③ `n_retenu` None → motif
      « MESURE MANQUANTE » : le signe ne tranche pas (A-1252, A-1113) · ④ `pertes` = nombre de trades du type dont le
      gain est STRICTEMENT négatif, `n` = nombre de trades du type · ⑤ `frequence_de_perte` = part des trades de TOUTE
      la stratégie dont le gain est strictement négatif (hypothèse nulle : le type perd aussi souvent que la
      stratégie) · ⑥ À L'ÉCHELLE DES OBSERVATIONS INDÉPENDANTES (A-1252) : `pertes_retenues` = pertes × n_retenu ÷ n,
      total = `n_retenu` — nombres à virgule, JAMAIS arrondis · ⑦ p = P(X ≥ pertes_retenues) pour X « binomiale »
      (n_retenu, frequence_de_perte), par sa forme qui accepte les virgules : I_q(k, n_retenu − k + 1)
      (`beta_incomplete_regularisee`) — sur des entiers, c'est EXACTEMENT la queue binomiale (J5 : ≥ 20 cas à 1e-12) ;
      test UNILATÉRAL (seul l'excès de pertes compte) ; aucune perte (k = 0) → p = 1 ; fréquence 1 → p = 1 ;
      fréquence 0 → p = 0 s'il y a une perte.
    ⑦ UNITÉ — Gains en EUROS (seul leur signe sert) ; `pertes` et `n` en trades ; `pertes_retenues` et `n_retenu` en
      observations indépendantes (à virgule) ; `frequence_de_perte` et `p_signe` sans unité (des probabilités).
    ⑧ POURQUOI — Défaut mesuré par la réunion 3 et confirmé par le superviseur (SUPERVISEUR_REU3.md, N18, piste (a)) :
      une stratégie qui gagne 18 fois +3 700 € et perd 12 fois −2 800 € et qui, dans un type, perd 30 fois sur 30
      entre −300 et −503 € PASSE le test de Student à variance regroupée (p = 0,18) : les gros montants des autres
      trades noient les petites pertes régulières ; le test du signe, qui ne regarde pas l'écart-type, la voit
      (A-1246 la bloquait ; depuis A-1255, elle s'AFFICHE avec ⚠️ et passe).
      HYPOTHÈSE NULLE = LA FRÉQUENCE DE PERTE DE LA STRATÉGIE, PAS UN DEMI : avec un demi, une stratégie qui perd
      souvent PARTOUT (60 % de trades perdants et un gain positif par des gains plus gros que les pertes) serait
      bloquée dans chaque type assez fourni, alors que ce type ne perd pas plus souvent qu'ailleurs. UN TRADE À
      EXACTEMENT 0 € N'EST PAS UNE PERTE, ni dans le type ni dans la fréquence de la stratégie : « perte à coup sûr »
      exige la PREUVE d'une perte (R-505 v2 ⓔ, A-1107), un trade nul n'en est pas une ; le compter de la même façon
      aux deux endroits garde l'hypothèse nulle cohérente (un zéro ne gonfle ni le compte du type ni la fréquence).
      Le seuil n'est pas ici : l'appelant compare p, pour l'alerte ⚠️, au MÊME seuil que le premier test, la clé
      `epoque_perdante` de la table de la loi (n°58), lue par la porte — jamais recopié (R-708) ; A-1255 : « un signal
      ⚠️ sous 5 % ».
      À L'ÉCHELLE DES OBSERVATIONS INDÉPENDANTES, AVEC LA VIRGULE (A-1252, Jean-Luc, 04-12-2026 à 19h30, « 1 » à
      « Garder la virgule ») : compter les trades un par un rendait p trop petit sur des trades qui se chevauchent (N°1
      du superviseur R-759 de l'essai signe : 52 observations pour 100 trades de C5-ETENDU-10 ; blocage à tort de
      10,4 % en grappes de 6) ; la loi a déjà tranché que le nombre qui compte est le nombre RETENU (n°197) ; la
      taille d'échantillon efficace de Rao et Scott (1992) ramène pertes et total par n_retenu ÷ n. Le nombre étant à
      virgule, aucun arrondi n'est choisi (chacun faisait basculer des verdicts au seuil) : la forme exacte qui
      accepte les virgules, la bêta incomplète régularisée, REMPLACE la somme binomiale (une seule implémentation,
      R-708). Exemple présenté à Jean-Luc : 30 trades tous perdants valant 4,6 observations, fréquence 0,5 →
      I_0,5(4,6 ; 1) = 0,5^4,6 ≈ 0,041 < 0,05 ; l'arrondi prudent (4 sur 5) aurait donné 0,19.
      INCONNU NE DEVIENT PAS PERDANT (A-1252, condition du superviseur ; A-1113, Jean-Luc, 28-11-2026 : « je peux pas
      décider, j'ai pas l'information ») : sans nombre retenu, le signe ne tranche pas.
    ⑨ CE QUI CLOCHE — ① L'ÉCHELLE SUPPOSE DES GRAPPES DE MÊME SIGNE : ramener pertes et total par le même rapport
      (Rao et Scott) est exact pour des grappes homogènes ; des grappes mêlées (gains et pertes ouverts ensemble) ne
      sont pas éprouvées. Le nombre retenu est celui de la règle en vigueur (n°197), en attente de l'épreuve A-1251.
      ② LA FRÉQUENCE DE LA STRATÉGIE
      COMPREND LE TYPE JUGÉ (« TOUS les trades », comme l'écart-type d'A-1241) : un type très perdant relève lui-même
      la fréquence et se masque en partie (sens prudent ; même effet que N21) ; elle est traitée comme connue alors
      qu'elle est estimée. ③ CE TEST COMPTE DES PERTES, PAS DES EUROS (superviseur SIGNE3, point ⑤ ; A-1255) : il
      répond à « perd-il plus SOUVENT qu'ailleurs ? », pas à « perd-il de l'ARGENT ? » ; un type rentable qui perd
      souvent de petites sommes (26 × −300 €, 4 × +1 500 €) a p = 0,00016 : bloquant, il bloquait à tort 9 à 35 % des
      types sains de ce genre ; c'est pourquoi il n'est plus qu'AFFICHÉ. Le seuil de l'alerte est le même que celui
      de Student (5 %, A-1255 : « ⚠️ sous 5 % »). ④ CETTE FONCTION N'A AUCUN
      MINIMUM : seule, elle rendrait p = q pour un seul trade perdant (q = fréquence de perte). Le minimum vit chez
      l'appelant (`perte_a_coup_sur_d_un_type`, A-1252, A-1255) : pas d'alerte ⚠️ là où Student dit « trop peu »
      (R-505 v2 ⓔ), ni pour un type de gain moyen positif ou nul (N25 : le test du signe porte sur la médiane, pas
      sur la moyenne). ⑤ La population « tous les trades » est celle de l'appelant : elle diffère entre les deux appelants
      (A-1232 retire les phases non terminées d'un côté, A-1117 garde les opérations sans type de l'autre — écart
      R-708 déjà nommé par le superviseur de la réunion 3).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`, ou laisse remonter `ArithmeticError` de
      `beta_incomplete_regularisee`. Aucune boucle hors de la lecture des gains. Aucun de ses appels ne peut ne pas
      revenir : `beta_incomplete_regularisee` est bornée par son plafond.
      [sort: non]
    """
    import math
    rendu = {"p_signe": None, "pertes": None, "n": None, "pertes_retenues": None, "n_retenu": None,
             "frequence_de_perte": None, "motif": None}
    listes = []
    for nom, valeurs in (("du type", gains_du_type_eur), ("de la stratégie", gains_de_la_strategie_eur)):
        lus = list(valeurs or [])
        for i, g in enumerate(lus):
            if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
                raise ValueError("gain %s n°%d = %r : pas un nombre fini" % (nom, i, g))
        listes.append(lus)
    du_type, de_la_strategie = listes
    if not du_type or not de_la_strategie:
        rendu["motif"] = ("NON TRANCHÉE : %d trade(s) dans le type, %d dans la stratégie : le test du signe ne se "
                          "calcule pas (A-1246)" % (len(du_type), len(de_la_strategie)))
        return rendu
    if n_retenu is None:
        rendu["motif"] = ("MESURE MANQUANTE : nombre d'observations indépendantes retenu du type INCONNU, le test du "
                          "signe ne tranche pas (A-1252, A-1113)")
        return rendu
    if isinstance(n_retenu, bool) or not isinstance(n_retenu, (int, float)) or not math.isfinite(n_retenu) \
            or n_retenu <= 0:
        raise ValueError("n_retenu = %r : pas un nombre fini strictement positif" % (n_retenu,))
    n = len(du_type)
    pertes = sum(1 for g in du_type if g < 0)
    frequence = sum(1 for g in de_la_strategie if g < 0) / len(de_la_strategie)
    # A-1252 (Jean-Luc, 04-12-2026 à 19h30, « 1 ») : pertes et total À L'ÉCHELLE des observations retenues, à virgule
    pertes_retenues = pertes * n_retenu / n
    if pertes == 0 or frequence >= 1:
        p = 1.0
    elif frequence <= 0:
        p = 0.0
    else:
        # P(X ≥ k) = I_q(k, n − k + 1) : la queue binomiale, sous sa forme qui accepte les virgules
        p = beta_incomplete_regularisee(frequence, pertes_retenues, max(0.0, n_retenu - pertes_retenues) + 1)
        p = min(1.0, max(0.0, p))
    rendu.update(p_signe=p, pertes=pertes, n=n, pertes_retenues=pertes_retenues, n_retenu=n_retenu,
                 frequence_de_perte=frequence)
    return rendu


def _raison_de_la_perte(proba, signe, seuil_epoque, alerte):
    """Écrit la raison d'un type « perdant à coup sûr » : la p de Student qui a bloqué, et, à côté, la colonne
    « pertes plus fréquentes qu'ailleurs » (le test du signe, AFFICHÉ seulement depuis A-1255).

    ① RÔLE — Dire, dans la raison que le contrôle affiche, que le type est bloqué par le SEUL test qui bloque (Student à
      variance regroupée, A-1241), avec sa probabilité, et rappeler la p du test du signe et son alerte, pour que
      Jean-Luc les voie au même endroit.
    ② CONTEXTE D'APPEL — `perte_a_coup_sur_d_un_type`, quand Student dit « perdant » (au plus une fois par type).
    ③ ENTRÉE — `proba` : le rendu de `probabilite_epoque_perdante` (p calculée) · `signe` : le rendu de
      `probabilite_de_perte_par_le_signe` · `seuil_epoque` : le seuil `epoque_perdante` · `alerte` : la valeur de
      `alerte_pertes_plus_frequentes` déjà décidée par l'appelant (jamais recalculée ici).
    ④ CONDITIONS D'ENTRÉE — `proba["p_perdante"]` est un nombre.
    ⑤ SORTIE — UNE valeur : le texte, qui commence par « perdant à coup sûr, bloqué par le test de Student » (les
      appelants le préfixent par « type <nom> »).
      [rend: 1]
    ⑥ TRAITEMENT — ① la partie Student : p et sa comparaison au seuil · ② la partie signe, sous l'intitulé du contrat
      (INTITULE_DES_PERTES_PLUS_FREQUENTES) : l'alerte, p, pertes sur trades, échelle retenue, fréquence de perte de la
      stratégie ; ou son motif quand p ne se calcule pas.
    ⑦ UNITÉ — Probabilités ; trades ; observations.
    ⑧ POURQUOI — A-1255 (Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement l'afficher ») : « Seul le premier contrôle
      (Student à variance regroupée, A-1241) bloque » ; le test du signe est affiché dans une colonne. Avant A-1255
      (A-1246), cette raison disait lequel des DEUX tests avait bloqué.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; aucun appel ne boucle.
      [sort: non]
    """
    student = "p = %.4g < %s" % (proba["p_perdante"], seuil_epoque)
    if signe.get("p_signe") is None:
        du_signe = "%s (%s)" % (alerte or "non mesurée", signe.get("motif"))
    else:
        du_signe = ("%sp = %.4g, %d perte(s) sur %d trade(s), soit %.4g sur %.4g observation(s) retenue(s) (A-1252), "
                    "fréquence de perte de la stratégie %.4g"
                    % (alerte + " " if alerte else "", signe["p_signe"], signe["pertes"], signe["n"],
                       signe["pertes_retenues"], signe["n_retenu"], signe["frequence_de_perte"]))
    return ("perdant à coup sûr, bloqué par le test de Student (variance regroupée, A-1241) : %s ; %s (test du signe, "
            "affiché seulement, A-1255) : %s" % (student, _contrat("INTITULE_DES_PERTES_PLUS_FREQUENTES"), du_signe))


# ─────────────────────────────────────────────────────────────────────
# LE HASARD DES GAINS — bootstrap-t par blocs (A-782, A-786) et minimum d'observations par stratégie (A-782)
# ─────────────────────────────────────────────────────────────────────
# Constantes de CALCUL de `probabilite_que_le_gain_soit_du_hasard` (pas des règles de la loi : elles fixent la
# précision et la reproductibilité du calcul, la loi fixe le seuil). Chacune est justifiée au ⑧ de la fonction.
GRAINE_DU_HASARD_DES_GAINS = 20261114      # graine fixe déclarée : même entrée → même p, à l'octet
DEPASSEMENTS_POUR_CONCLURE = 40            # h de Besag et Clifford (1991) ; tirages ≥ 40 ÷ seuil (⑧ ④)
TIRAGES_MINIMUM = 1999                     # jamais moins, même pour un seuil large
TIRAGES_MAXIMUM = 4_000_000                # au-delà (seuil < 0,00001), le calcul refuse : INCONNU, jamais un faux p
LONGUEUR_MINIMALE_DES_BLOCS_JOURS = 28     # 4 semaines de calendrier ≈ 20 séances, l'horizon de C5
BLOCS_MINIMUM = 5                          # en dessous, la période est trop courte pour des blocs (⑨ ③)


def probabilite_que_le_gain_soit_du_hasard(ops, seuil, longueur_des_blocs_jours=None,
                                           graine=GRAINE_DU_HASARD_DES_GAINS):
    """Rend la probabilité qu'une stratégie sans aucun talent fasse aussi bien que celle-ci, par bootstrap-t par blocs.

    ① RÔLE — Répondre à la question de R-505 ⑤ : « le gain moyen par opération bat-il zéro, ou peut-il venir du
      hasard ? ». Elle rend p, la probabilité qu'une stratégie SANS AUCUN TALENT, qui aurait exactement la même FORME de
      gains que celle-ci (mêmes objectifs, mêmes stops, mêmes pertes rares et lourdes) et le même rythme d'opérations,
      affiche par pure chance un gain moyen au moins aussi bon. Un p petit dit « le hasard fait rarement aussi bien » ;
      la comparaison au seuil est faite par l'appelant. Le nom a été choisi par Jean-Luc (A-786, ⑧ ⑦).
    ② CONTEXTE D'APPEL — `grille_de_validation`, contrôle ⑤ (« le gain bat zéro »), une fois par stratégie jugée, à la
      place de la loi de Student ; `programmes/CALIBRER_LE_HASARD_DES_GAINS.py` (l'épreuve de calibrage, des milliers
      de fois) ; l'épreuve `tests/EPREUVES_DU_HASARD_DES_GAINS_Sam_14-11-2026.py`. Elle servira aussi au tri des
      versions sur les 70 % (A-781, « p70 < 1/N ») : aucun programme ne le fait encore (relevé le 14-11-2026).
    ③ ENTRÉE — `ops` : les opérations de la stratégie, chacune un dictionnaire dont trois cases sont lues : `net` (le
      gain net en euros, frais et taxe payés), `date_entree` et `date_sortie` (textes « AAAA-MM-JJ ») · `seuil` : le
      seuil LE PLUS STRICT auquel le p rendu sera comparé (pour ⑤ : le seuil de preuve 0,05 ÷ k), dans ]0, 1[ ; il fixe
      le nombre de tirages, jamais le résultat de la comparaison · `longueur_des_blocs_jours` : la longueur d'un bloc
      en jours de calendrier, entier ≥ 1, ou `None` pour la règle par défaut (⑥ ③) · `graine` : la graine des tirages,
      un entier ; par défaut `GRAINE_DU_HASARD_DES_GAINS`.
    ④ CONDITIONS D'ENTRÉE — Au moins 2 opérations ; chaque `net` un nombre fini (pas un booléen) ; chaque date lisible,
      la sortie pas avant l'entrée ; `seuil` un nombre dans ]0, 1[ ; `longueur_des_blocs_jours` `None` ou un entier
      ≥ 1 ; `graine` un entier ; 40 ÷ seuil ne dépasse pas `TIRAGES_MAXIMUM` (4 000 000, soit un seuil d'au moins
      0,00001, c'est-à-dire k ≤ 5 000 au seuil 0,05 ÷ k). Sinon `ValueError`, avec un message qui nomme le défaut.
      La période couverte par les dates d'entrée doit contenir au moins `BLOCS_MINIMUM` (5) blocs, et l'incertitude
      par blocs ne doit pas être nulle (gains tous égaux, ou chaque bloc qui compense exactement ses gains et ses
      pertes) : sinon `ValueError` aussi (le calcul n'a pas de sens ; l'appelant en fait un contrôle INCONNU, jamais
      un PASSE).
    ⑤ SORTIE — UNE valeur : le nombre p, entre 0 et 1 (exclus 0). Rien d'autre : ni t, ni nombre de tirages.
      [rend: 1]
    ⑥ TRAITEMENT —
      ① Lire chaque opération : gain, jour d'entrée, durée de détention en jours (sortie − entrée + 1).
      ② Recentrer : retrancher à chaque gain le gain moyen m. Les gains recentrés ont une moyenne nulle : c'est la
         stratégie « sans talent », avec exactement la même forme de gains (le monde où l'hypothèse « le gain moyen
         vaut zéro » est vraie, tout le reste étant gardé).
      ③ Longueur des blocs L (jours) : celle reçue, sinon la plus grande de `LONGUEUR_MINIMALE_DES_BLOCS_JOURS` (28) et
         de la plus longue détention. La période D va du premier au dernier jour d'entrée ; si D ÷ L < `BLOCS_MINIMUM`,
         `ValueError`.
      ④ Ranger chaque gain recentré dans son jour d'entrée (la période est un cercle de D jours, Politis et Romano
         1992) et préparer, pour chacun des D débuts possibles, la somme des L jours qui le suivent : nombre
         d'opérations c, somme des écarts S ; et les produits S², S × c, c² dont le ⑤ a besoin.
      ⑤ Le t observé, STUDENTISÉ PAR BLOCS : couper la période en blocs consécutifs de L jours ; erreur du gain moyen
         e = √(Σ S_bloc²) ÷ n ; t = m ÷ e. C'est l'écart-type « par paquets » : des opérations du même bloc qui ont
         gagné ou perdu ensemble comptent pour ce qu'elles valent, un seul paquet.
      ⑥ Tirer, avec la graine, b = arrondi supérieur de D ÷ L débuts de blocs au hasard (avec remise) ; mettre bout à
         bout les b blocs : c'est une période « rejouée » où les opérations voisines restent ensemble. Y calculer, de
         la même façon qu'au ⑤, t* = m* ÷ e*, m* étant le gain moyen recentré du tirage et e* son erreur par blocs
         (√(Σ (S_bloc − c_bloc × m*)²) ÷ n*). Un tirage de moins de 2 opérations, ou d'erreur nulle avec m* ≥ 0,
         compte comme « aussi bien » (prudence : il ne peut pas aider la stratégie).
      ⑦ Compter les tirages où t* ≥ t (« le hasard fait aussi bien »). S'arrêter dès que ce compte atteint
         h = `DEPASSEMENTS_POUR_CONCLURE` (40) au tirage l < M : p = h ÷ l (Besag et Clifford 1991). Sinon, après
         M = le plus grand de `TIRAGES_MINIMUM` (1 999) et de l'arrondi supérieur de 40 ÷ seuil :
         p = (compte + 1) ÷ (M + 1).
    ⑦ UNITÉ — Gains en EUROS (le résultat ne dépend pas de l'unité : multiplier tous les gains par un même nombre ne
      change pas p) ; longueurs de blocs et durées en JOURS DE CALENDRIER, pas en séances ; p est une probabilité,
      sans unité.
    ⑧ POURQUOI —
      ① LE PRINCIPE, EN UN EXEMPLE. Une stratégie a fait 100 opérations et gagne 1 113 € en moyenne (C5-ETENDU-10,
         tableau du 01-08-2026). Question : une stratégie sans talent, avec ses propres gains, ferait-elle aussi bien
         par chance ? On retranche 1 113 € à chacun des 100 gains : la stratégie a désormais un gain moyen nul — aucun
         talent — mais exactement ses gains : ses +3 700 €, ses −2 800 €, ses sorties à l'échéance. On rejoue cette
         stratégie sans talent des milliers de fois, en tirant au hasard des morceaux de sa propre histoire, et on
         compte à quelle fréquence le hasard affiche un résultat aussi bon que les 1 113 € réels. Mesuré le 14-11-2026
         sur ces 100 opérations, au seuil 0,05 ÷ 69 : p = 0,0128 (40 tirages « aussi bien » sur 3 127) — « avec ses
         propres gains mais sans talent, le hasard ferait aussi bien environ 128 fois sur 10 000 ». La loi de Student
         du juge donnait 0,0067 (B.1 du rapport cité au ③). C'est le rééchantillonnage d'Efron (« bootstrap », Annals of Statistics 7, 1979, 1-26).
      ② POURQUOI LE « t » (bootstrap-t) ET NON LE GAIN MOYEN BRUT. On compare non pas le gain moyen, mais le gain moyen
         divisé par son incertitude (le « t »), dans la réalité et dans chaque tirage. Ce rapport varie beaucoup moins
         d'une forme de gains à l'autre que le gain lui-même : c'est ce qui rend le calcul juste au second ordre, son
         erreur décroissant comme 1 ÷ n au lieu de 1 ÷ √n, et ce qui le rend adapté aux gains dissymétriques. Source :
         Hall, « Theoretical Comparison of Bootstrap Confidence Intervals », The Annals of Statistics 16 (1988),
         927-953 ; Hall et Wilson, « Two Guidelines for Bootstrap Hypothesis Testing », Biometrics 47 (1991), 757-762
         (rééchantillonner dans le monde où l'hypothèse est vraie, d'où le recentrage du ⑥ ②).
      ③ POURQUOI PAS LA LOI DE STUDENT. Student suppose des gains « en cloche ». Les nôtres ne le sont pas : un objectif
         petit et un stop large (+1 % / −3 %) donnent beaucoup de petits gains et quelques grosses pertes. Mesuré le
         14-11-2026 (collège « terminer », `etudes/PLAN_V7_SOUS_L_OUTIL_PLANNING/rapports_du_11-11-2026/
         TERMINER_BRUIT_PLANCHER_EPOQUES_Sam_14-11-2026.md`, B.2) sur les vraies formes de gains 2024-2026 : au seuil
         de la loi (0,05 ÷ 69), Student déclare « pas du hasard » 80 fois plus souvent que promis à 10 observations
         (+1 % / −3 %), 15 fois à 30, et encore 1,3 à 2,1 fois à 500 observations, C5 compris. Le « 30 » qui devait
         rendre Student sûr ne le fait pas : Hesterberg, « It's Time To Retire the "n >= 30" Rule », JSM Proceedings
         2008 (« a relic of the pre-computer era »).
      ④ POURQUOI PAR BLOCS DE JOURS VOISINS. Cinq achats faits la même semaine de krach ne sont pas cinq hasards
         indépendants : c'est UN seul hasard, le krach, vu cinq fois. Rééchantillonner les opérations une par une les
         séparerait et ferait croire à cinq preuves. On rééchantillonne donc des MORCEAUX DE CALENDRIER entiers (Künsch,
         « The Jackknife and the Bootstrap for General Stationary Observations », The Annals of Statistics 17 (1989),
         1217-1241), sur un cercle pour ne pas défavoriser les bords (Politis et Romano, « A circular block-resampling
         procedure for stationary data », in LePage et Billard (dir.), Exploring the Limits of Bootstrap, Wiley, 1992,
         263-270), de longueur fixe plutôt qu'aléatoire (le « stationnaire » de Politis et Romano, Journal of the
         American Statistical Association 89 (1994), 1303-1313, est moins précis à longueur égale : Lahiri, « Theoretical
         comparisons of block bootstrap methods », The Annals of Statistics 27 (1999), 386-404). Et l'incertitude du ⑥ ⑤
         se calcule elle aussi par blocs, dans la réalité comme dans chaque tirage (Götze et Künsch, « Second-order
         correctness of the blockwise bootstrap for stationary observations », The Annals of Statistics 24 (1996),
         1914-1933) : sans cela, mesuré le 14-11-2026 sur 800 stratégies sans talent par cas (+1 % / −3 %, 100
         opérations, paquets de 10 achats liés — le scénario « régime » de la contre-expertise du 14-11 ; mesure
         exploratoire de l'auteur, script hors dépôt), le risque promis de 5 % devient 6,5 % ; avec, 4,3 % ; la loi de
         Student avec le nombre d'observations du juge donne 10,9 %. L'épreuve de calibrage du dépôt
         (`programmes/CALIBRER_LE_HASARD_DES_GAINS.py`, 4 000 stratégies sans talent par case, 14-11-2026, code 0)
         mesure pour ce même scénario 2,8 % à 5,6 % au seuil 0,05 et 8 faux sur 12 000 au seuil 0,05 ÷ 69 (8,7
         attendus au risque promis) ; sur les trois formes et les trois scénarios exigés, 0,0182 à 0,0602 au seuil
         0,05 et 5 à 9 faux sur 12 000 au seuil 0,05 ÷ 69.
         LONGUEUR DES BLOCS : au moins 28 jours de calendrier (4 semaines, environ 20 séances, l'horizon de C5), et au
         moins la plus longue détention de la stratégie, pour que deux positions ouvertes en même temps tombent le plus
         souvent dans le même bloc. Choix déclaré, éprouvé par l'épreuve de calibrage, pas optimisé.
      ⑤ POURQUOI LE NOMBRE D'OBSERVATIONS DU JUGE N'ENTRE PAS DANS p. Le juge mesure n_observations (R-505 ④, n°106,
         n°197) et Student l'utilisait pour l'écart-type. Ici, la dépendance entre opérations est portée par les BLOCS,
         dans la réalité et dans chaque tirage ; un même n figé multiplierait t et chaque t* par le même nombre et ne
         changerait pas p. n_observations reste celui du juge et sert au contrôle ④ (minimum d'observations) et à la
         borne de Wilson ; il n'est ni changé ni recalculé ici.
      ⑥ POURQUOI CE NOMBRE DE TIRAGES, CETTE GRAINE, CET ARRÊT. Le plus petit p possible après M tirages est 1 ÷ (M + 1) :
         il faut M + 1 > 1 ÷ seuil pour pouvoir seulement passer le seuil. Au seuil, on veut en moyenne 40 tirages
         « aussi bien » : l'incertitude due aux tirages est alors d'environ 1 ÷ √40 ≈ 16 % de p ; d'où M = 40 ÷ seuil
         (55 200 tirages au seuil 0,05 ÷ 69). La dispersion réellement obtenue d'une graine à l'autre est MESURÉE par
         `programmes/CALIBRER_LE_HASARD_DES_GAINS.py` (partie « précision des tirages »). L'arrêt dès 40 tirages
         « aussi bien » (Besag et Clifford, « Sequential Monte Carlo p-values », Biometrika 78 (1991), 301-304) rend
         une probabilité tout aussi valable et évite des dizaines de milliers de tirages quand le hasard fait souvent
         aussi bien — le cas de presque toutes les versions qu'on trie (A-781). La graine fixe rend le calcul
         rejouable à l'identique, comme la loi l'exige d'un verdict.
      ⑦ LES DÉCISIONS. A-782, Jean-Luc, samedi 14-11-2026 à 16h56 : « OK pour ce nouveau calcul » — la probabilité que
         le gain soit dû au hasard se calcule par rééchantillonnage des gains de la stratégie (bootstrap-t) et non plus
         par la loi de Student ; il exige une fonction nommée selon la nomenclature, les onze éléments R-752 et
         l'explication du principe. A-786, Jean-Luc, samedi 14-11-2026 à 17h08 : « Je choisis le 1 » — le nom
         `probabilite_que_le_gain_soit_du_hasard` (écarté : `p_du_gain_par_reechantillonnage`) ; il demande une méthode
         validée par la littérature, fiable, expliquée de façon autoportante, « pour que dans 6 mois on n'ait pas à se
         reposer des questions sur la méthodologie, qu'on puisse la challenger, voire l'améliorer » (ses mots, rapportés
         par le Chat dans le mandat du 14-11-2026). A-782 rend l'épreuve de calibrage obligatoire avant le regard
         (« Non éprouvé : le bootstrap-t au seuil le plus strict et avec opérations liées »).
    ⑨ CE QUI CLOCHE — CE QUI RESTE INCERTAIN, à challenger :
      ① UNE DÉPENDANCE QUI DURE PLUS LONGTEMPS QU'UN BLOC N'EST PAS VUE. Un « régime » de marché qui relie des paquets
         d'opérations distants de plusieurs mois fait encore passer des stratégies sans talent bien plus souvent que
         promis : mesuré le 14-11-2026 par l'épreuve de calibrage (paquets de 10 achats liés à 0,36, régime qui
         persiste à 0,8 d'un paquet au suivant, 900 jours), 7 % à 24 % au lieu de 5 % au seuil 0,05, et 212 à 259 faux
         sur 12 000 au lieu de 8,7 au seuil 0,05 ÷ 69 (25 à 70 fois le promis à 100 et 250 opérations) ; Student avec
         le nombre d'observations du juge, mesure exploratoire à 100 opérations : 32,6 % au seuil 0,05 (le bootstrap-t
         par blocs : 20,6 %). Aucune méthode qui ne regarde qu'une période ne peut voir un régime aussi long qu'elle ; c'est le rôle
         de R-505 ⑦ (tenir dans chaque époque fixée d'avance). Le calibrage l'affiche, sans l'exiger.
      ② LA LONGUEUR DES BLOCS EST UN CHOIX (28 jours au moins). Une règle tirée des données (Politis et White,
         Econometric Reviews 23 (2004), 53-70) n'a pas été essayée.
      ③ À PETIT NOMBRE DE BLOCS, LE CALCUL EST PRUDENT, DONC PEU PUISSANT : mesuré, 30 opérations en paquets de 10
         donnent 0,1 % à 0,3 % de faux au lieu de 5 % — il rejette trop rarement, y compris de vraies bonnes
         stratégies. Sous 5 blocs (`BLOCS_MINIMUM`), il refuse de calculer. Mesuré le 14-11-2026 (800 stratégies sans
         talent par cas, 60 opérations, seuil 0,05) : 4 blocs → 5,5 % (+1 % / −3 %) et 4,6 % (C5) ; 6 blocs → 5,4 %,
         4,9 %, et 4,6 % en paquets de 10 liés ; 8 blocs → 4,3 %, 4,6 %, 6,8 % en paquets ; 10 blocs → 5,6 %, 5,4 %,
         5,2 % (incertitude de chaque taux ± 0,8 point). Le 5 est donc prudent par rapport au mesuré, pas optimisé ;
         sous 5, les tirages n'ont presque plus rien à mélanger. LE PRIX, MESURÉ (14-11-2026) : une même série très
         gagnante (30 × +900 €, 10 × −300 €, Student t ≈ 7) rend p = 0,013 étalée sur 7 blocs, 0,000018 sur 14 blocs,
         0,00016 sur 31 blocs, au seuil 0,05 ÷ 69 : à moins d'une dizaine de blocs, même une excellente stratégie ne
         peut pas passer le seuil de la loi.
      ④ La période est mesurée du premier au DERNIER JOUR D'ENTRÉE, en jours de calendrier : les week-ends et jours
         fériés sont des jours vides ; les tirages ne sont donc pas les mêmes pour deux versions dont les dates
         extrêmes diffèrent (la méthode des 30 % veut les mêmes tirages pour toutes les versions, ARBITRAGE du 14-11,
         C4 : non fait ici, à faire dans le tri de Romano-Wolf).
      ⑤ Le p rendu dépend du seuil reçu dès qu'il est petit (sa précision est réglée pour ce seuil) : le comparer à un
         seuil PLUS STRICT que celui reçu n'a pas de sens.
      ⑥ La RÉFUTATION de R-505 et les époques (⑦) calculent encore leur p par Student (`probabilite_epoque_perdante`) :
         hors du mandat A-782 / A-786, signalé.
    ⑩ EFFET — Aucun : ni fichier, ni réseau, ni affichage ; les données reçues ne sont pas modifiées.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`. La boucle des tirages est bornée par M ; toutes les autres par
      le nombre d'opérations ou de jours. Aucun de ses appels ne peut ne pas revenir : elle n'appelle que la
      bibliothèque standard (dates, `math`, tirage au hasard, `operator.itemgetter`).
      [sort: non]
    ⑫ DÉFINITIONS
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      sans talent : dont le vrai gain moyen par opération est nul ; on la fabrique en retranchant à chaque gain le gain moyen
      un bloc : L jours de calendrier consécutifs, avec toutes les opérations entrées ces jours-là
      un tirage : une période rejouée faite de blocs tirés au hasard, avec remise
      le t : le gain moyen divisé par son incertitude (erreur), calculée par blocs
      le seuil : la probabilité sous laquelle p dit « pas du hasard » ; pour R-505 ⑤, 0,05 ÷ k
      k : le nombre de stratégies jugées (R-505), 69 au 01-11-2026
    """
    import datetime
    import math
    import random
    from operator import itemgetter
    if isinstance(seuil, bool) or not isinstance(seuil, (int, float)) or not (0.0 < seuil < 1.0):
        raise ValueError("seuil = %r : il faut un nombre dans ]0, 1[" % (seuil,))
    if longueur_des_blocs_jours is not None and (isinstance(longueur_des_blocs_jours, bool)
                                                 or not isinstance(longueur_des_blocs_jours, int)
                                                 or longueur_des_blocs_jours < 1):
        raise ValueError("longueur des blocs = %r : il faut un entier >= 1 ou None" % (longueur_des_blocs_jours,))
    if isinstance(graine, bool) or not isinstance(graine, int):
        raise ValueError("graine = %r : il faut un entier (une graine fixe, déclarée)" % (graine,))
    ops = list(ops)
    if len(ops) < 2:
        raise ValueError("%d opération(s) : il en faut au moins 2" % len(ops))
    gains, jours, tenues = [], [], []
    for i, o in enumerate(ops):
        g = o.get("net") if isinstance(o, dict) else None
        if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
            raise ValueError("opération n°%d : gain net %r, pas un nombre fini" % (i, g))
        try:
            e = datetime.date.fromisoformat(o["date_entree"])
            s = datetime.date.fromisoformat(o["date_sortie"])
        except (KeyError, TypeError, ValueError):
            raise ValueError("opération n°%d : date d'entrée ou de sortie absente ou illisible (attendu AAAA-MM-JJ)" % i)
        if s < e:
            raise ValueError("opération n°%d : sortie %s avant l'entrée %s" % (i, s, e))
        gains.append(float(g))
        jours.append(e.toordinal())
        tenues.append((s - e).days + 1)
    n = len(gains)
    m = math.fsum(gains) / n
    longueur = longueur_des_blocs_jours or max(LONGUEUR_MINIMALE_DES_BLOCS_JOURS, max(tenues))
    j0 = min(jours)
    D = max(jours) - j0 + 1
    if D < BLOCS_MINIMUM * longueur:
        raise ValueError("période de %d jours pour des blocs de %d jours : moins de %d blocs, le calcul n'a pas de sens"
                         % (D, longueur, BLOCS_MINIMUM))
    compte, somme = [0] * D, [0.0] * D
    for g, j in zip(gains, jours):
        compte[j - j0] += 1
        somme[j - j0] += g - m
    # l'erreur observée, par blocs consécutifs (⑥ ⑤)
    e2 = math.fsum(math.fsum(somme[a:a + longueur]) ** 2 for a in range(0, D, longueur))
    if e2 <= 0.0:
        raise ValueError("incertitude par blocs nulle (les %d gains sont tous égaux, ou chaque bloc compense exactement "
                         "ses gains et ses pertes) : p n'a pas de sens" % n)
    t_observe = m / (math.sqrt(e2) / n)

    def fenetres(valeurs):
        """Rend, pour chaque jour de début, la somme des `longueur` jours qui le suivent, sur le cercle des D jours.
        ① RÔLE — Préparer les sommes de chaque bloc possible, pour qu'un tirage se calcule par simple addition.
        ② CONTEXTE D'APPEL — `probabilite_que_le_gain_soit_du_hasard`, deux fois (comptes, sommes des écarts).
        ③ ENTRÉE — `valeurs` : une liste de D nombres, un par jour de la période.
        ④ CONDITIONS D'ENTRÉE — `len(valeurs)` vaut D ; `longueur` ≤ D (garanti par le contrôle des 5 blocs).
        ⑤ SORTIE — UNE valeur : la liste des D sommes.
          [rend: 1]
        ⑥ TRAITEMENT — doubler la liste (le cercle), cumuler, différence de deux cumuls distants de `longueur`.
        ⑦ UNITÉ — Celle des valeurs reçues (opérations ou euros).
        ⑧ POURQUOI — Blocs circulaires (Politis et Romano 1992) : chaque jour peut ouvrir un bloc, aucun bord n'est
          défavorisé ; les sommes précalculées rendent chaque tirage rapide (6 s par million mesurées le 14-11-2026).
        ⑨ CE QUI CLOCHE — Sommes en flottants : écarts d'arrondi de l'ordre de 1e-12 en relatif, sans effet mesuré.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main ; deux boucles bornées par 2 D. Aucun appel ne peut ne pas revenir.
          [sort: non]
        """
        double = valeurs + valeurs
        cumul = [0.0] * (2 * D + 1)
        for i, v in enumerate(double):
            cumul[i + 1] = cumul[i] + v
        return [cumul[a + longueur] - cumul[a] for a in range(D)]
    c_f, s_f = fenetres(compte), fenetres(somme)
    ss_f = [x * x for x in s_f]
    sc_f = [x * y for x, y in zip(s_f, c_f)]
    cc_f = [y * y for y in c_f]
    b = -(-D // longueur)
    tirages = max(TIRAGES_MINIMUM, math.ceil(DEPASSEMENTS_POUR_CONCLURE / seuil))
    if tirages > TIRAGES_MAXIMUM:
        raise ValueError("seuil %r : il faudrait %d tirages, plus que le maximum de %d (environ 6 s par million, mesuré le 14-11-2026 sur 100 opérations)"
                         % (seuil, tirages, TIRAGES_MAXIMUM))
    hasard = random.Random(graine)
    au_hasard = hasard.random
    aussi_bien = 0
    for l in range(1, tirages + 1):
        prendre = itemgetter(*[int(au_hasard() * D) for _ in range(b)])   # b >= BLOCS_MINIMUM : des tuples
        n_t = sum(prendre(c_f))
        s_t = sum(prendre(s_f))
        if n_t < 2:
            aussi_bien += 1
        else:
            m_t = s_t / n_t
            v_t = sum(prendre(ss_f)) - 2.0 * m_t * sum(prendre(sc_f)) + m_t * m_t * sum(prendre(cc_f))
            if v_t <= 1e-12 * (s_t * s_t + 1e-300):
                aussi_bien += m_t >= 0.0
            elif m_t / (math.sqrt(v_t) / n_t) >= t_observe:
                aussi_bien += 1
        if aussi_bien >= DEPASSEMENTS_POUR_CONCLURE and l < tirages:
            return DEPASSEMENTS_POUR_CONCLURE / l
    return (aussi_bien + 1) / (tirages + 1)


def minimum_d_observations(gains_eur, seuil):
    """Calcule, pour une stratégie, le nombre minimal d'observations sous lequel son p ne peut pas être cru (A-782).

    ① RÔLE — Rendre le plancher du contrôle ④ de R-505, propre à la stratégie, à la place du « 30 » fixe : sous ce
      nombre d'observations indépendantes, la stratégie est NON TRANCHÉE (TROP PETIT). La comparaison est faite par
      l'appelant.
    ② CONTEXTE D'APPEL — `grille_de_validation`, contrôle ④, une fois par stratégie jugée ; l'épreuve
      `tests/EPREUVES_DU_HASARD_DES_GAINS_Sam_14-11-2026.py`.
    ③ ENTRÉE — `gains_eur` : les gains nets des opérations de la stratégie, en euros · `seuil` : le seuil de preuve
      auquel le p du ⑤ sera comparé (0,05 ÷ k), dans ]0, 1[.
    ④ CONDITIONS D'ENTRÉE — Au moins 2 gains, chacun un nombre fini (pas un booléen) ; `seuil` dans ]0, 1[ ; au moins
      une opération perdante (sans elle, le minimum est infini). Sinon `ValueError`, avec un message qui nomme le
      défaut (la grille en fait un contrôle INCONNU, qui ne valide jamais).
    ⑤ SORTIE — UNE valeur : un entier ≥ 1, le minimum d'observations.
      [rend: 1]
    ⑥ TRAITEMENT — ① q = part des opérations PERDANTES, c'est-à-dire de gain net strictement négatif (A-782, ⑧) ·
      ② minimum = arrondi supérieur de ln(seuil) ÷ ln(1 − q) ; toutes perdantes (q = 1) : 1.
    ⑦ UNITÉ — Gains en EUROS (sans effet : seul leur signe compte) ; seuil et q sans unité ;
      le minimum est un NOMBRE D'OBSERVATIONS, comparé à `n_observations` du juge (R-505 ④, n°106, n°197).
    ⑧ POURQUOI — Un rééchantillonnage ne sait rien de ce qu'il n'a jamais vu. Si une stratégie sans talent fait une
      perte une fois sur 1 ÷ q, la probabilité de n'en voir AUCUNE en n observations est
      (1 − q)ⁿ ; tant qu'elle n'est pas sous le seuil, le seul fait de n'avoir vu que des gains suffirait à passer le
      seuil par chance. D'où n ≥ ln(seuil) ÷ ln(1 − q) : c'est un calcul exact, propre à chaque stratégie, pas une
      règle du pouce. Exemples calculés par programme le 14-11-2026 au seuil 0,05 ÷ 69, q = part des opérations
      perdantes : C5 réelle (les 100 opérations du 01-08-2026, +4 % / −2,5 %, q = 0,39) → 14,63 → 15 ; +1 % / −3 %
      (28 530 entrées 2024-2026, q = 0,2509) → 25,02 → 26 ; +1,2 % / −1 % (28 557 entrées, q = 0,555) → 8,93 → 9.
      ERRATUM : A-782 et le collège « terminer » (B.4) écrivaient « +1 % / −3 % → 25 » ; ln(0,05 ÷ 69) ÷ ln(0,75)
      = 25,13, l'arrondi supérieur est 26 (relecteur neuf du 14-11-2026, D1). DÉCISION : A-782, Jean-Luc, samedi
      14-11-2026 à 16h56, « OK pour ce nouveau calcul » : « le minimum d'opérations est calculé pour chaque
      stratégie : n ≥ ln(seuil) ÷ ln(1 − q), q = part d'opérations perdantes » — appliqué tel qu'approuvé. Le tour 1
      comptait q SOUS LA MOYENNE (note de B.4 du collège) : c'est moins strict pour une stratégie gagnante, dont les
      gains entre 0 et la moyenne comptaient comme des pertes (exemple du relecteur : 25 % à −3, 20 % à +0,2, 55 % à
      +2 → 13 sous la moyenne, 26 en perdantes) ; retiré au tour 2 (relecteur neuf, D2). Le « 30 » qu'il remplace était un choix délégué
      (DÉL-D35) dont Jean-Luc doutait dès le 01-11-2026 à 12h31 : « faut-il toujours prendre 30 pour toutes les
      stratégies, ou ça se recalcule à chaque fois ? ». Hesterberg (2008, « It's Time To Retire the "n >= 30" Rule »).
    ⑨ CE QUI CLOCHE — ① La borne suppose des observations indépendantes ; avec des opérations liées, ce sont des BLOCS
      qui sont tirés, et le nombre de blocs peut être plus petit que n_observations : non éprouvé. ② C'est une borne
      NÉCESSAIRE, pas suffisante : la puissance (trouver une vraie bonne stratégie) n'y entre pas. ③ Un quotient qui
      tombe sur un entier à l'arrondi des flottants près peut donner un de plus : sans effet sur la prudence.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`. Une boucle sur les gains. Aucun de ses appels ne peut ne pas
      revenir : `math` seulement.
      [sort: non]
    """
    import math
    gains = list(gains_eur)
    for i, g in enumerate(gains):
        if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
            raise ValueError("gain n°%d = %r : pas un nombre fini" % (i, g))
    if len(gains) < 2:
        raise ValueError("%d gain(s) : il en faut au moins 2" % len(gains))
    if isinstance(seuil, bool) or not isinstance(seuil, (int, float)) or not (0.0 < seuil < 1.0):
        raise ValueError("seuil = %r : il faut un nombre dans ]0, 1[" % (seuil,))
    q = sum(1 for g in gains if g < 0.0) / len(gains)      # part des opérations PERDANTES (A-782)
    if q == 0.0:
        raise ValueError("aucune des %d opérations n'est perdante : le minimum est infini, la stratégie ne peut pas "
                         "être tranchée" % len(gains))
    if q == 1.0:      # toutes perdantes : une perte est vue à coup sûr, ln(0) n'existe pas
        return 1
    return max(1, math.ceil(math.log(seuil) / math.log(1.0 - q)))


def minimum_d_epoques_gagnantes(parts_des_seances, seuil_de_preuve, seuil_epoque):
    """Calcule, avant tout regard, le nombre minimal d'époques gagnantes qu'exige R-505 ⑦.

    ① RÔLE — Rendre le « minimum calculé par programme » de R-505 ⑦ (table : clé
      `epoques_gagnantes_minimum`), pour une stratégie, à partir de ce que sa déclaration fixe : le
      seuil de preuve de ⑤ (0,05 ÷ k) et la part de séances de chaque époque. ELLE NE REÇOIT AUCUNE
      OPÉRATION NI AUCUN GAIN : le minimum se calcule dès la déclaration, avant le regard.
    ② CONTEXTE D'APPEL — `controle_des_epoques` ; plus tard le juge de la loi (lot JG, À VENIR), qui
      peut l'appeler dès la déclaration pour afficher le minimum avant de jouer ; l'épreuve
      `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py` (E1, E2, E3).
    ③ ENTRÉE — `parts_des_seances` : la part de séances de chaque époque (`lire_les_epoques`) ·
      `seuil_de_preuve` : le seuil de ⑤, 0,05 ÷ k, calculé par l'appelant avec la valeur lue dans la
      table de R-505 (clé `seuil_de_preuve`) · `seuil_epoque` : la clé `epoque_perdante` de la table.
      AUCUN ARGUMENT N'A DE VALEUR PAR DÉFAUT.
    ④ CONDITIONS D'ENTRÉE — Au moins une part ; chaque part dans ]0, 1] ; leur somme vaut 1 (à
      l'arrondi près) ; les deux seuils dans ]0, 1[. Sinon `ValueError`.
    ⑤ SORTIE — UNE valeur : un dictionnaire {"minimum" (entier entre 0 et le nombre d'époques),
      "probabilites_attendues" (la probabilité que chaque époque soit gagnante pour une stratégie juste
      assez bonne pour passer ⑤), "methode" (une phrase)}.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les entrées · ② z = le point de la loi normale sous lequel tombe
      1 − seuil_de_preuve · ③ p_e = Φ(z × √part_e) pour chaque époque · ④ la loi du nombre d'époques
      gagnantes (somme de tirages à pile ou face de probabilités p_e : loi de Poisson-binomiale), par
      convolution · ⑤ minimum = le plus grand m tel que P(nombre < m) ≤ seuil_epoque.
    ⑦ UNITÉ — Le minimum est un NOMBRE D'ÉPOQUES ; les parts et les probabilités sont sans unité.
    ⑧ POURQUOI — La propriété (n°58 : « la part de périodes gagnantes n'est pas nettement plus basse
      qu'attendu ») : une stratégie dont l'avantage est le même dans chaque époque, et qui passe ⑤,
      n'est refusée par ce minimum qu'au plus seuil_epoque fois (5 fois sur 100). La stratégie la plus
      faible qui passe ⑤ a un gain moyen μ* = z × σ ÷ √N ; dans une époque de n_e = part_e × N
      observations, son gain moyen est positif avec la probabilité Φ(μ* √n_e ÷ σ) = Φ(z √part_e) :
      σ et N s'annulent, AUCUN GAIN N'ENTRE. Toute stratégie homogène plus forte a des p_e plus grands,
      donc la propriété tient pour elle aussi. Le minimum dépend de k, du nombre d'époques et de leurs
      séances : ce n'est jamais un chiffre fixe (décision de Jean-Luc du 01-11-2026 à 12h28, « 3 »,
      n°80 : « Un seuil calculé par programme, à partir des propres chiffres de C5 »). Étalonnage
      (superviseur R-759 du 05-11-2026, lot S_per, §2) : 4 époques 8/5/7/4 ans, k = 69 → 3 ; refus des
      stratégies homogènes qui passent ⑤ : 0,0 à 0,2 % ; un minimum fixé à 4, ou calculé sur les
      années de réglage, en refuse 7,6 à 8,0 %. « Nettement » est lu au seuil `epoque_perdante` de la
      table, faute d'une clé propre (lecture du Chat, consignée au BACKLOG).
    ⑨ CE QUI CLOCHE — ① Ce minimum ne protège pas seul contre une stratégie sans avantage : même
      « toutes les époques gagnantes » laisse passer 1 ÷ 2^E des stratégies nulles (6,25 % pour 4
      époques) ; c'est ⑤ qui donne cette protection (⑤ et ⑦ ensemble : 0,06 %, superviseur §2).
      ② Une stratégie qui ne gagne que dans une époque sur quatre et passe ⑤ n'est refusée par ⑦
      qu'une fois sur trois environ (33,6 %, superviseur §2) : les régimes de marché, que n°197 confie
      à ⑦, ne sont couverts qu'en partie. ③ Le calcul suppose que la part d'observations retenues d'une
      époque suit sa part de séances ; mesuré dans le monde simulé du superviseur, un écart d'un facteur
      trois sur une époque ne change pas le minimum (0,2 % de refus) ; non éprouvé au-delà.
      ④ La loi normale remplace celle de Student pour z : N n'est pas connu avant le regard.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`. Boucles bornées par le nombre d'époques.
      Aucun de ses appels ne peut ne pas revenir : `math` et `statistics.NormalDist` seulement.
      [sort: non]
    """
    import math
    import statistics
    parts = list(parts_des_seances)
    if not parts:
        raise ValueError("aucune part de séances : aucune époque")
    for i, p in enumerate(parts):
        if isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 < p <= 1:
            raise ValueError("part n°%d = %r : hors de ]0, 1]" % (i, p))
    if not math.isclose(math.fsum(parts), 1):
        raise ValueError("les parts de séances font %r, pas 1" % (math.fsum(parts),))
    for nom, s in (("seuil_de_preuve", seuil_de_preuve), ("seuil_epoque", seuil_epoque)):
        if isinstance(s, bool) or not isinstance(s, (int, float)) or not 0 < s < 1:
            raise ValueError("%s = %r : hors de ]0, 1[" % (nom, s))
    loi = statistics.NormalDist()
    z = loi.inv_cdf(1 - seuil_de_preuve)
    probabilites = [loi.cdf(z * math.sqrt(p)) for p in parts]
    loi_du_nombre = [1.0]
    for p in probabilites:
        suivante = [0.0] * (len(loi_du_nombre) + 1)
        for j, q in enumerate(loi_du_nombre):
            suivante[j] += q * (1 - p)
            suivante[j + 1] += q * p
        loi_du_nombre = suivante
    minimum, sous_m = 0, 0.0
    for m in range(1, len(parts) + 1):
        sous_m += loi_du_nombre[m - 1]
        if sous_m > seuil_epoque:
            break
        minimum = m
    return {"minimum": minimum, "probabilites_attendues": probabilites,
            "methode": ("plus grand m tel que P(epoques gagnantes < m) <= seuil_epoque pour une strategie "
                        "d'avantage egal partout, juste assez bonne pour passer le gain moyen au seuil de "
                        "preuve : p_e = Phi(z(1 - seuil_de_preuve) x racine(part de seances de l'epoque)), "
                        "loi de Poisson-binomiale ; aucun gain n'entre (superviseur R-759, lot S_per, methode C)")}


def controle_des_epoques(ops, epoques, parts_des_seances, seuil_de_preuve, seuil_epoque):
    """Juge R-505 ⑦ : aucune époque perdante à coup sûr, et assez d'époques gagnantes.

    ① RÔLE — Rendre le contrôle ⑦ du verdict : répartir les opérations dans les époques déclarées,
      dire pour chacune si elle est gagnante et si elle est perdante à coup sûr, et comparer le nombre
      d'époques gagnantes au minimum calculé avant le regard.
    ② CONTEXTE D'APPEL — Le juge de la loi (lot JG, À VENIR), une fois par verdict, avec les époques
      et les parts rendues par `lire_les_epoques` et les deux seuils lus dans la table de R-505.
      Relevé le 05-11-2026 : seule l'épreuve `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py` l'appelle.
      Elle ne reçoit pas le groupe témoin : le témoin informe, il ne décide pas (n°79).
    ③ ENTRÉE — `ops` : les opérations, des dictionnaires dont sont lues `date_entree`, `date_sortie`
      et `net` (gain net en euros), comme `observations_independantes` · `epoques` : la liste
      {"debut", "fin", …} de `lire_les_epoques` (ou `None`) · `parts_des_seances` : la liste de même
      longueur · `seuil_de_preuve` : 0,05 ÷ k · `seuil_epoque` : la clé `epoque_perdante`.
      AUCUN ARGUMENT N'A DE VALEUR PAR DÉFAUT.
    ④ CONDITIONS D'ENTRÉE — `parts_des_seances` de même longueur que `epoques`, sinon `ValueError` ;
      les conditions de `minimum_d_epoques_gagnantes` ; `net` comme `observations_independantes`.
    ⑤ SORTIE — UNE valeur : un dictionnaire au contrat CONTROLE_DU_VERDICT : `etat` (PASSE, BLOQUE ou
      INCONNU), `valeur` (le nombre d'époques gagnantes, ou `None`), `seuil` (le minimum, ou `None`),
      `raison`, `role` (« CONDITION »), `detail` ({} ou {"epoques", "epoques_gagnantes",
      "minimum_d_epoques_gagnantes", "parts_des_seances"} ; chaque époque porte EPOQUE_DU_VERDICT et
      `observations_retenues`). Un défaut de la déclaration rend INCONNU avec une raison qui commence
      par « NON JUGEABLE — epoques : ».
      [rend: 1]
    ⑥ TRAITEMENT — ① aucune époque reçue → INCONNU, « NON JUGEABLE — epoques » · ② calculer le
      minimum (`minimum_d_epoques_gagnantes`, sans aucun gain) · ③ ranger les opérations par
      `date_entree` et placer chacune dans l'époque qui contient sa date d'entrée ; une date illisible
      ou hors de toute époque → INCONNU, « NON JUGEABLE — epoques », qui nomme l'opération · ④ pour
      chaque époque : nombre d'opérations, gain moyen, observations retenues
      (`observations_independantes(ops_de_l_epoque)["n_observations"]`), p perdante
      (`probabilite_epoque_perdante`) ; gagnante si le gain moyen est > 0 ; perdante à coup sûr si
      p < seuil_epoque ; une époque sans opération n'est ni gagnante ni perdante et compte dans le
      total · ⑤ BLOQUE si une époque est perdante à coup sûr ou si les gagnantes sont moins que le
      minimum ; sinon INCONNU si une époque n'a pas pu être mesurée (nommée) ; sinon PASSE.
    ⑦ UNITÉ — Gains en EUROS ; époques et minimum en NOMBRE D'ÉPOQUES ; observations en nombre
      d'observations ; p probabilité ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — R-505 ⑦ : « Exiger qu'aucune époque fixée d'avance ne soit perdante à coup sûr (seuil
      de 5 %), et que le nombre d'époques gagnantes atteigne un minimum calculé par programme »
      (n°58, n°80). Une opération appartient à l'époque de son ACHAT : son gain est décidé par le
      signal de ce jour-là. Une opération hors de toute époque prouve que le découpage déclaré ne
      couvre pas ce qui est jugé : l'écarter en silence changerait le résultat sans le dire. Un
      contrôle qui n'a pas pu se mesurer ne rend jamais PASSE (R-734). BLOQUE passe avant INCONNU
      quand le refus est déjà certain avec les époques mesurées : ce qui manque ne peut pas le lever.
    ⑨ CE QUI CLOCHE — ① Quatre tests « perdante » au seuil de 5 % chacun, sans correction : une
      stratégie nulle est refusée environ 18 fois sur 100 (1 − 0,95⁴) par cette moitié ; la loi dit
      « seuil de 5 % » par époque, appliqué tel quel (BACKLOG). ② « NON JUGEABLE » n'est pas un état
      d'un contrôle au contrat (ETATS_D_UN_CONTROLE) : il voyage dans la raison d'un INCONNU, que le
      juge de la loi devra lire (fragment remis au lot C). ③ Une époque d'une seule opération rend
      tout le contrôle INCONNU, sauf refus déjà certain.
    ⑩ EFFET — Aucun : elle lit, n'écrit rien, n'affiche rien.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError` (entrées hors conditions) ou laisse remonter
      celles de ses appels. Boucles bornées par le nombre d'opérations et d'époques. Aucun de ses
      appels ne peut ne pas revenir : `observations_independantes` et `loi_de_student_inferieure` sont
      bornées.
      [sort: non]
    """
    import datetime
    import math
    rendu = {"etat": "INCONNU", "valeur": None, "seuil": None, "raison": "", "role": "CONDITION", "detail": {}}
    if not epoques:
        rendu["raison"] = ("NON JUGEABLE — epoques : aucune époque reçue (la déclaration n'en porte pas, ou "
                           "lire_les_epoques l'a refusée) ; aucun découpage n'est choisi ici")
        return rendu
    parts = list(parts_des_seances)
    if len(parts) != len(epoques):
        raise ValueError("%d parts de séances pour %d époques" % (len(parts), len(epoques)))
    minimum = minimum_d_epoques_gagnantes(parts, seuil_de_preuve, seuil_epoque)["minimum"]
    rendu["seuil"] = minimum
    rangees, illisibles = [], []
    for i, o in enumerate(ops):
        d = o.get("date_entree")
        try:
            if not isinstance(d, str) or datetime.date.fromisoformat(d).isoformat() != d:
                raise ValueError(d)
            rangees.append((d, i, o))
        except ValueError:
            illisibles.append("operation n°%d (%s) : date_entree %r illisible" % (i, o.get("valeur", "?"), d))
    if illisibles:
        rendu["raison"] = "NON JUGEABLE — epoques : " + " ; ".join(illisibles)
        return rendu
    rangees.sort()
    groupes = [[] for _ in epoques]
    hors = []
    for d, i, o in rangees:
        place = [e for e, ep in enumerate(epoques) if ep["debut"] <= d <= ep["fin"]]
        if not place:
            hors.append("operation n°%d (%s, achat %s)" % (i, o.get("valeur", "?"), d))
            continue
        groupes[place[0]].append(o)
    if hors:
        rendu["raison"] = ("NON JUGEABLE — epoques : %d opération(s) hors de toute époque déclarée : %s"
                           % (len(hors), " ; ".join(hors)))
        return rendu
    lignes, inconnues, perdantes = [], [], []
    for ep, ops_e in zip(epoques, groupes):
        nom = "%s..%s" % (ep["debut"], ep["fin"])
        ligne = {"debut": ep["debut"], "fin": ep["fin"], "n_operations": len(ops_e), "gain_moyen_eur": None,
                 "p_perdante": None, "gagnante": False, "observations_retenues": 0}
        if ops_e:
            gains = [o["net"] for o in ops_e]
            mesure = observations_independantes(ops_e)
            n_retenu = mesure["n_observations"]
            ligne["observations_retenues"] = n_retenu
            ligne["gain_moyen_eur"] = math.fsum(gains) / len(gains)
            ligne["gagnante"] = ligne["gain_moyen_eur"] > 0
            if n_retenu is None:
                inconnues.append("époque %s : observations INCONNUES (%s)" % (nom, mesure["motif"]))
            else:
                proba = probabilite_epoque_perdante(gains, n_retenu)
                if proba["motif"]:
                    inconnues.append("époque %s : %s" % (nom, proba["motif"]))
                else:
                    ligne["p_perdante"] = proba["p_perdante"]
                    if proba["p_perdante"] < seuil_epoque:
                        perdantes.append("époque %s perdante à coup sûr (p = %.4g < %s)"
                                         % (nom, proba["p_perdante"], seuil_epoque))
        lignes.append(ligne)
    gagnantes = sum(1 for ligne in lignes if ligne["gagnante"])
    rendu["valeur"] = gagnantes
    rendu["detail"] = {"epoques": lignes, "epoques_gagnantes": gagnantes, "minimum_d_epoques_gagnantes": minimum,
                       "parts_des_seances": parts}
    # LE MINIMUM D'ÉPOQUES GAGNANTES EST SEULEMENT AFFICHÉ (R-505 v2, table des seuils, ligne epoques_gagnantes_minimum :
    # « retiré comme condition, AFFICHÉ » ; décision de Jean-Luc du 27-11-2026 à 19h04, « 1 », BACKLOG A-1096) : il reste
    # dans `detail` (minimum_d_epoques_gagnantes, epoques_gagnantes) et ne fait plus BLOQUER (lot GRILLE, 28-11-2026).
    raisons = list(perdantes)
    if raisons:
        rendu["etat"] = "BLOQUE"
        rendu["raison"] = " ; ".join(raisons + (["non mesurées : " + " ; ".join(inconnues)] if inconnues else []))
    elif inconnues:
        rendu["etat"] = "INCONNU"
        rendu["raison"] = "MESURE MANQUANTE — " + " ; ".join(inconnues)
    else:
        rendu["etat"] = "PASSE"
    return rendu


# ─────────────────────────────────────────────────────────────────────
# LES QUATRE TYPES DE MARCHÉ REGROUPÉS (R-505 v2, étape 2 ; A-1078, A-1197) et LA FRONTIÈRE DÉCIDÉE (A-1155, JQ-4)
# lot essai-m1-juge, Jeu 03-12-2026
# ─────────────────────────────────────────────────────────────────────

def frontiere_refusee(frontiere, debut_d_examen, fin_d_examen):
    """Dit pourquoi une frontière 70/30 ou des années d'examen sont refusées, ou rend "" si elles sont celles décidées.

    ① RÔLE — La SEULE comparaison à la frontière ET à la fin des années d'examen décidées par Jean-Luc (A-1155 :
      « Examen du 15-10-2018 au 29-12-2023 », la même pour toutes les stratégies), pour que le juge refuse, NON
      JUGEABLE avec ce motif, toute autre frontière, tout autre début et toute autre fin (JQ-4, A-1196 ①, A-1197 ;
      R4-2 du RELU Cowork du 03-12-2026 pour la fin).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._avant_le_regard`, une fois, pour une déclaration du cas 2, avant tout regard ;
      l'épreuve tests/EPREUVES_M1JUGE_Jeu_03-12-2026.py (cas F1 à F4, F7 et F8) ; la répétition générale (E7, E7bis).
    ③ ENTRÉE — `frontiere` : la frontière de la fiche rendue par `frontiere_de_la_fiche` (AAAA-MM-JJ) ou None ·
      `debut_d_examen` : la première date de la case `annees_d_examen` de la déclaration (AAAA-MM-JJ) ou None ·
      `fin_d_examen` : la dernière date de cette case (AAAA-MM-JJ) ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : "" si les trois valent les dates décidées ; sinon la raison, qui commence par
      « NON JUGEABLE — frontière 70/30 : ».
      [rend: 1]
    ⑥ TRAITEMENT — lire `CONTRATS_DES_FICHIERS.FRONTIERE_70_30_DECIDEE` et `FIN_DES_ANNEES_D_EXAMEN_DECIDEE` · comparer
      la frontière, puis le début des années d'examen, puis leur fin ; None compte comme différent.
    ⑦ UNITÉ — Des dates de séance.
    ⑧ POURQUOI — Question JQ-4 (A-1196 ①) : une frontière différente ferait-elle « une autre stratégie », donc une
      entrée de `empreinte_des_reglages` et de k ? Jean-Luc a rappelé le 03-12-2026 à 08h22 que la frontière est LA
      MÊME pour toutes les stratégies (A-1155) : en refusant toute autre valeur, la question ne se pose plus, et la
      frontière n'a pas à entrer dans l'empreinte. Le début des années d'examen est contrôlé aussi : c'est lui que
      la porte du regard joue (`annees_d_examen` de la déclaration), et une déclaration qui l'écrirait ailleurs
      jugerait d'autres 30 %. LA FIN AUSSI (R4-2, 03-12-2026) : la même décision fixe la fin au 29-12-2023 ; une fin
      plus tôt jugerait une partie des 30 % (moins d'opérations, un autre verdict), une fin plus tard jugerait des
      séances qui ne sont pas des années d'examen décidées.
    ⑨ CE QUI CLOCHE — ① Une seule frontière et une seule fin pour tout le cas 2 : une stratégie réglée sur une autre
      période (mode court 2024 et après, A-952) ne peut plus être jugée au cas 2 sans une décision nouvelle. ② Le cas 1
      n'a pas de 70/30 (R-505, LES DEUX CAS) : l'appelant ne l'appelle pas pour lui. ③ La fin décidée est une date de
      séance (29-12-2023, dernier jour de bourse de 2023) : elle est comparée telle quelle à la case de la déclaration,
      jamais ramenée au calendrier.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun appel ne boucle.
      [sort: non]
    """
    decidee = _contrat("FRONTIERE_70_30_DECIDEE")
    fin_decidee = _contrat("FIN_DES_ANNEES_D_EXAMEN_DECIDEE")
    if frontiere != decidee:
        return ("NON JUGEABLE — frontière 70/30 : la fiche coupe au %s, la frontière décidée est le %s (A-1155, la même "
                "pour toutes les stratégies)" % (frontiere, decidee))
    if debut_d_examen != decidee:
        return ("NON JUGEABLE — frontière 70/30 : les années d'examen déclarées commencent le %s, la frontière décidée "
                "est le %s (A-1155)" % (debut_d_examen, decidee))
    if fin_d_examen != fin_decidee:
        return ("NON JUGEABLE — frontière 70/30 : les années d'examen déclarées finissent le %s, la fin décidée est le "
                "%s (A-1155, la même pour toutes les stratégies)" % (fin_d_examen, fin_decidee))
    return ""


def lire_la_case_des_types_de_marche(texte, racine, seances_d_examen):
    """Lit la case `epoques` d'une déclaration, qui NOMME le découpage figé en quatre types de marché, et rend le type
    de chaque séance d'examen.

    ① RÔLE — La seule lecture de la case `epoques` au format de R-505 v2 (A-1197 : « MODULE_JUGEMENT lit les QUATRE
      TYPES DE MARCHÉ REGROUPÉS de R-505 v2 (A-1078), et non plus des époques chronologiques contiguës »).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.juger_une_fiche`, une fois, avant la grille (la grille ne lit aucun
      fichier) ; l'épreuve tests/EPREUVES_M1JUGE_Jeu_03-12-2026.py.
    ③ ENTRÉE — `texte` : la case, « TYPES DE MARCHÉ FIGÉS : <chemin relatif à la racine> @ <16 hex> » (la marque vient
      de `CONTRATS_DES_FICHIERS.MARQUE_DES_TYPES_DE_MARCHE_FIGES`) · `racine` : la racine du dépôt · `seances_d_examen` :
      les séances des années d'examen, textes AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : {séance : type} (un de TYPES_DE_MARCHE_ADMIS, « INCONNU » compris) ou None, et le motif
      (vide si lu), qui commence par « NON JUGEABLE — epoques : ».
      [rend: 2]
    ⑥ TRAITEMENT — ① la case doit commencer par la marque, sinon motif (une case « début..fin ; … » de R-505 v1 est
      REFUSÉE : A-1197) · ② le reste se coupe sur le DERNIER « @ » : chemin, empreinte de 16 hex · ③ le chemin reste
      sous la racine · ④ `DATER_LES_TYPES_DE_MARCHE.lire_le_fige(chemin, racine)` : CSV conforme à sa fiche, séances
      de l'indice inchangées depuis le figeage · ⑤ `empreinte_sortie` de la fiche égale à l'empreinte déclarée ·
      ⑥ `types_aux_dates` sur les séances d'examen : une séance sans type reste « INCONNU » (jamais rangée d'office).
    ⑦ UNITÉ — Des dates ; des types.
    ⑧ POURQUOI — R-505 v2 étape 2 ⑤ : le découpage est « FIGÉ AVANT de regarder les résultats d'une stratégie » ; la
      fiche de `figer` le date, la déclaration le NOMME avec son empreinte (⑨ de `figer` : « c'est la déclaration de la
      stratégie qui doit nommer le fichier figé »). Lire par `lire_le_fige` et `types_aux_dates` et non recopier :
      deux lectures d'une même chose divergent (R-708).
    ⑨ CE QUI CLOCHE — ① Aucun découpage figé n'existe encore au dépôt le 03-12-2026 : il est à figer (DATER_LES_TYPES_
      DE_MARCHE.py figer) et à nommer dans D1BIS. ② Le fichier de l'indice s'arrête au 2026-10-02 : sans effet pour
      l'examen d'IND-001 (fin 2023-12-29), à vérifier au figeage.
    ⑩ EFFET — Lit le CSV figé, sa fiche et l'indice (par `lire_le_fige`).
    ⑪ TERMINAISON — Rend la main. Les exceptions de lecture deviennent un motif ; aucun appel ne boucle.
      [sort: non]
    """
    lignes, motif = _decoupage_de_la_case(texte, racine)
    if motif:
        return None, motif
    types, _motifs = _module_des_types_de_marche().types_aux_dates(lignes, list(seances_d_examen))
    return types, ""


def _decoupage_de_la_case(texte, racine):
    """Rend les lignes du découpage figé que NOMME la case `epoques`, contrôlées, ou None et le motif.

    ① RÔLE — La lecture UNIQUE de la case `epoques` et de son découpage figé (R-708), partagée par
      `lire_la_case_des_types_de_marche` (le type de chaque séance) et `seances_des_phases_non_terminees` (A-1232).
      Lot V, 03-12-2026 : le corps de `lire_la_case_des_types_de_marche` jusqu'à `lire_le_fige`, déplacé tel quel.
    ② CONTEXTE D'APPEL — Ces deux fonctions.
    ③ ENTRÉE — `texte` : la case · `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des lignes (dictionnaires au contrat TYPES_DE_MARCHE) ou None ; le motif (vide
      si lu), qui commence par « NON JUGEABLE — epoques : ».
      [rend: 2]
    ⑥ TRAITEMENT — Les étapes ① à ⑤ de `lire_la_case_des_types_de_marche`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir `lire_la_case_des_types_de_marche`.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le CSV figé, sa fiche et l'indice.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import os
    import re
    marque = _contrat("MARQUE_DES_TYPES_DE_MARCHE_FIGES")
    tete = "NON JUGEABLE — epoques : "
    if not isinstance(texte, str) or not texte.strip().startswith(marque):
        return None, tete + ("la case doit nommer le découpage figé en quatre types de marché, « %s <chemin> @ "
                             "<empreinte> » (A-1197) ; reçu %r" % (marque, texte))
    reste = texte.strip()[len(marque):]
    if "@" not in reste:
        return None, tete + "empreinte du découpage absente (« @ <16 hex> »)"
    chemin, empreinte = (x.strip() for x in reste.rsplit("@", 1))
    if not re.fullmatch(r"[0-9a-f]{16}", empreinte):
        return None, tete + "empreinte %r : pas 16 caractères hexadécimaux" % (empreinte,)
    complet = os.path.realpath(os.path.join(racine, chemin))
    if not chemin or os.path.isabs(chemin) or not complet.startswith(os.path.realpath(racine) + os.sep):
        return None, tete + "chemin %r hors de la racine" % (chemin,)
    dater = _module_des_types_de_marche()
    try:
        lignes, fiche = dater.lire_le_fige(complet, racine)
    except (OSError, ValueError, KeyError) as e:
        return None, tete + "découpage figé %s illisible ou changé : %s" % (chemin, e)
    if fiche.get("empreinte_sortie") != empreinte:
        return None, tete + ("le découpage %s a l'empreinte %s, la déclaration dit %s : changé depuis la déclaration"
                             % (chemin, fiche.get("empreinte_sortie"), empreinte))
    return lignes, ""


def seances_des_phases_non_terminees(texte, racine, seances_d_examen):
    """Rend les séances d'examen qui tombent dans une phase « non terminée » du découpage figé, ou None et le motif.

    ① RÔLE — Donner au contrôle « aucune époque perdante à coup sûr » (A-1096) les séances à EXCLURE : décision de
      Jean-Luc A-1232 (03-12-2026 à 20h15, « 1 », « On exclut ces bouts de ce contrôle et on les affiche à part ») — les
      phases aux deux bouts des données, dont la datation de Pagan et Sossounov ne peut pas confirmer le sommet ou le
      creux (8 mois de chaque côté, A-1219 R1 ; exemple réel : la hausse de janvier à août 2000 rangée dans la baisse
      qui suit).
    ② CONTEXTE D'APPEL — La porte du juge (`JUGER_UNE_FICHE`), une fois, à côté de `lire_la_case_des_types_de_marche`.
    ③ ENTRÉE — `texte` : la case `epoques` · `racine` · `seances_d_examen` : textes AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : un ensemble de séances (vide s'il n'y en a pas) ou None ; le motif (vide si lu).
      [rend: 2]
    ⑥ TRAITEMENT — ① `_decoupage_de_la_case` · ② chaque ligne que `DATER_LES_TYPES_DE_MARCHE.phase_non_terminee` dit
      non terminée et dont la date est une séance d'examen · ③ une ligne sans `phase_terminee` lisible (ni 0 ni 1,
      ValueError de cette lecture) → None et motif.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Le champ `phase_terminee` est écrit par DATER_LES_TYPES_DE_MARCHE (lot T, A-1222 ; contrat
      TYPES_DE_MARCHE) : lu, jamais recalculé ici (R-708).
    ⑨ CE QUI CLOCHE — ① Réuni (réunion 2, 03-12-2026) : la lecture du champ vit une fois,
      `DATER_LES_TYPES_DE_MARCHE.phase_non_terminee`, partagée avec la lecture PAR ÉPOQUE du lot T
      (`epoques_non_terminees`) ; ici le regroupement est PAR SÉANCE, celui dont la grille a besoin. ② Le découpage figé est relu une seconde fois (une fois par la case des types) : quelques
      millisecondes.
    ⑩ EFFET — Lit le CSV figé, sa fiche et l'indice.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    lignes, motif = _decoupage_de_la_case(texte, racine)
    if motif:
        return None, motif
    examen = set(seances_d_examen or [])
    lire = _module_des_types_de_marche().phase_non_terminee      # LA seule lecture du champ (réunion 2, R-708)
    hors = set()
    for l in lignes:
        try:
            non_terminee = lire(l)
        except ValueError as e:
            return None, "NON JUGEABLE — epoques : %s (A-1232)" % e
        if non_terminee and l.get("date") in examen:
            hors.add(l["date"])
    return hors, ""


def _module_des_types_de_marche():
    """Charge programmes/DATER_LES_TYPES_DE_MARCHE.py, voisin de ce module, par son chemin.
    ① RÔLE — La seule porte de ce module vers le programme des types de marché (R-708 : lire_le_fige et
      types_aux_dates n'y vivent qu'une fois).
    ② CONTEXTE D'APPEL — `lire_la_case_des_types_de_marche` ; l'épreuve M1JUGE la remplace pour éprouver la lecture
      sans fichier de l'indice.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — Le programme est voisin de ce module.
    ⑤ SORTIE — UNE valeur : le module chargé.
      [rend: 1]
    ⑥ TRAITEMENT — importlib, par chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le programme des types n'est pas importable par son nom depuis toutes les racines de copie.
    ⑨ CE QUI CLOCHE — Rechargé à chaque appel (un appel par jugement).
    ⑩ EFFET — Exécute le haut du module chargé (définitions seulement).
    ⑪ TERMINAISON — Rend la main ou lève ce que lève le chargement.
      [sort: non]"""
    import importlib.util
    import os
    spec = importlib.util.spec_from_file_location("dater_pour_le_juge",
                                                  os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                               "DATER_LES_TYPES_DE_MARCHE.py"))
    dater = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dater)
    return dater


def perte_a_coup_sur_d_un_type(ops_t, seuil_epoque, ligne, ops_de_la_strategie):
    """Juge UN type de marché : « perdant à coup sûr », « pas de preuve d'une perte », ou « mesure manquante » ; et
    remplit la colonne AFFICHÉE « pertes plus fréquentes qu'ailleurs » (test du signe, A-1255).

    ① RÔLE — Le jugement d'un type de marché, à UN SEUL endroit (R-708 : deux implémentations d'une même chose
      divergent toujours), pour les deux contrôles qui le font : « aucune époque perdante à coup sûr » dans le
      découpage APRÈS COUP (`controle_des_types_de_marche`, A-1096) et « elle ne perd à coup sûr dans aucun type de
      marché où elle joue » dans le découpage DU JOUR MÊME (`controle_ou_la_version_joue`, contrôle 3 de l'étape 5,
      A-1064, A-1079, A-1105, A-1220).
    ② CONTEXTE D'APPEL — `controle_des_types_de_marche` et `controle_ou_la_version_joue`, une fois par type ;
      l'épreuve tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py (J4 ; J5 et J6 pour le test du signe, A-1246, A-1255).
    ③ ENTRÉE — `ops_t` : les opérations rangées dans ce type (case `net`, en euros ; `date_entree`, `date_sortie`
      pour les observations indépendantes) · `seuil_epoque` : la clé `epoque_perdante` de la table de la loi, déjà
      contrôlée par l'appelant · `ligne` : la ligne d'affichage du type (EPOQUE_DU_VERDICT), complétée ici ·
      `ops_de_la_strategie` : TOUTES les opérations jugées de la stratégie (tous types), qui donnent l'écart-type et
      les degrés de liberté (A-1241, réunion 3) — OBLIGATOIRE : aucun appel ne retombe en silence sur la variance du
      seul type.
    ④ CONDITIONS D'ENTRÉE — `seuil_epoque` dans ]0, 1[ (contrôlé par l'appelant).
    ⑤ SORTIE — DEUX valeurs : le statut (« PASSE », « PERDANT » ou « INCONNU ») et sa raison (texte, vide pour
      PASSE ; pour PERDANT, la p de Student et, à côté, la colonne du signe, `_raison_de_la_perte`).
      `ligne` est complétée : `gain_moyen_eur`, `gagnante`, `observations_retenues`, `p_perdante` (celle de Student),
      `note`, `p_pertes_plus_frequentes` et `alerte_pertes_plus_frequentes` (A-1255, contrat
      CONTRATS_DES_FICHIERS.ALERTES_DES_PERTES_PLUS_FREQUENTES).
      [rend: 2]
    ⑥ TRAITEMENT — ① aucune opération → PASSE, note « aucune opération » (A-1113), colonne du signe vide (p null,
      alerte « ») · ② gain moyen, observations retenues (`compte_des_observations_independantes`, sans
      permutations depuis A-1611), p (`probabilite_epoque_perdante`, Student à VARIANCE REGROUPÉE : moyenne du type,
      écart-type de TOUS les trades de la stratégie, degrés de liberté du total — A-1241, Jean-Luc, 03-12-2026 à
      21h47, « 1 » ; défaut N18 du
      superviseur de la réunion 2 : deux stops presque égaux, −2 105 et −2 110 €, rendaient p = 0,0004 et une
      stratégie saine était déclarée perdante 14,9 % du temps) · ③ LA COLONNE DU SIGNE, CALCULÉE TOUJOURS, JAMAIS
      BLOQUANTE (A-1255, Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement l'afficher » : « le test du signe NE BLOQUE
      PLUS un type de marché ; il est seulement AFFICHÉ […] avec sa probabilité et un signal ⚠️ sous 5 % ») :
      `probabilite_de_perte_par_le_signe` (A-1246 ; à l'échelle des observations RETENUES du type, à virgule,
      A-1252) ; p dans `p_pertes_plus_frequentes` ; alerte « ⚠️ » si p < `seuil_epoque` (frontière stricte, N26) ET
      gain moyen du type STRICTEMENT négatif (N25), sinon « » ; p non calculable (nombre retenu du type INCONNU,
      A-1113) → alerte « INCONNU » · ④ Student motif « NON TRANCHÉE » (trop peu pour un écart-type) → PASSE, note
      « trop peu pour prouver une perte » (R-505 v2 ⓔ, A-1107 : « à coup sûr » exige la PREUVE d'une perte) ; pas
      d'alerte ⚠️ non plus (condition A-1252 gardée), la p reste affichée · ⑤ autre motif (« MESURE MANQUANTE »,
      pour le type ou pour la SEULE stratégie) → INCONNU ; la colonne aussi : p null, alerte « INCONNU » (cas manquant
      du superviseur SIGNE3, point ④ : une donnée cassée dans la stratégie se voit comme une mesure manquante, A-1255
      ③) · ⑥ p de Student < seuil → PERDANT ; sinon PASSE, quelle que soit la colonne du signe · ⑦ avant chaque sortie
      qui suit le calcul du signe, la colonne est confrontée au contrat (`_confronter_la_colonne_du_signe`, qui lit
      `CONTRATS_DES_FICHIERS.ecarts_des_pertes_plus_frequentes`) ; un écart lève `ValueError` (l'écrivain se
      confronte au contrat).
    ⑦ UNITÉ — Gains en EUROS ; p probabilité.
    ⑧ POURQUOI — A-1107 (application des mots de la règle validée par Jean-Luc le 27-11-2026 à 16h03) : « un type de
      marché où la version a trop peu de jours pour prouver quoi que ce soit ne prouve pas de perte, le contrôle passe
      donc pour ce type, et le nombre de jours et d'opérations de chaque type est AFFICHÉ » ; A-1113 (Jean-Luc,
      28-11-2026 à 12h12, « 1 ») : aucune opération → le contrôle passe, « aucune opération » s'affiche. Le texte de
      ce jugement vivait dans `controle_des_types_de_marche` ; il en est SORTI tel quel (lot J) pour être partagé.
      A-1255 : le superviseur du 04-12 (SUPERVISEUR_SIGNE3.md, 4 000 tirages par case sur la vraie fonction) a mesuré
      que le test du signe, bloquant, bloquait À TORT des types RENTABLES qui perdent souvent de petites sommes et
      gagnent parfois beaucoup, de 9 à 35 % du temps (26 pertes de −300 € et 4 gains de +1 500 € : signe p = 0,00016,
      Student p = 0,45) ; il répond à « perd-il plus SOUVENT qu'ailleurs ? », pas à « perd-il de l'ARGENT ? ».
    ⑨ CE QUI CLOCHE — « Trop peu » veut dire ce que dit `probabilite_epoque_perdante` : moins de deux gains ou de deux
      observations retenues dans le type, moins de deux pour la stratégie, ou un écart-type nul. La variance regroupée
      suppose que la dispersion d'un trade est la même dans chaque type (hypothèse du test à variance commune) ; un
      type plus agité que les autres est jugé avec un écart-type trop petit, un type plus calme avec un trop grand.
      LE PRIX D'A-1255, DIT À JEAN-LUC : le cas N18 (30 petites pertes régulières noyées par la variance des autres
      trades, Student p = 0,18) n'est plus bloqué automatiquement ; il apparaît avec ⚠️ ; un test qui regarde
      l'ARGENT perdu de façon robuste reste à chercher (A-1255 ④). Le test du signe porte ses propres limites,
      consignées au ⑨ de `probabilite_de_perte_par_le_signe`.
    ⑩ EFFET — Modifie `ligne`.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError` (colonne hors contrat) ; aucun de ses appels ne boucle
      (`compte_des_observations_independantes` : bornée par le nombre d'opérations ;
      `probabilite_de_perte_par_le_signe` : `beta_incomplete_regularisee`, bornée par son plafond).
      [sort: non]
    """
    import math
    ligne["note"] = "aucune opération" if not ops_t else ""
    ligne["p_pertes_plus_frequentes"], ligne["alerte_pertes_plus_frequentes"] = None, ""
    if not ops_t:
        return "PASSE", ""
    gains = [o["net"] for o in ops_t]
    ligne["gain_moyen_eur"] = math.fsum(gains) / len(gains)
    ligne["gagnante"] = ligne["gain_moyen_eur"] > 0
    # A-1611 : le compte SEUL ; les 2 000 permutations de `p_hasard` ne sont pas faites, personne ne les lit ici
    n_retenu = compte_des_observations_independantes(ops_t)[0]["n_observations"]
    ligne["observations_retenues"] = n_retenu
    tous = list(ops_de_la_strategie or [])
    n_total = compte_des_observations_independantes(tous)[0]["n_observations"] if tous else 0
    proba = probabilite_epoque_perdante(gains, n_retenu, [o["net"] for o in tous], n_total)
    # A-1255 (Jean-Luc, 04-12-2026 à 20h14, « 1 » à « Seulement l'afficher ») : le test du signe (A-1246, à virgule par
    # A-1252) est CALCULÉ et AFFICHÉ, il NE BLOQUE PLUS ; ⚠️ sous le seuil `epoque_perdante` (R-708), seulement pour un
    # type de gain moyen STRICTEMENT négatif (N25) ; INCONNU quand il ne se mesure pas (A-1113)
    signe = probabilite_de_perte_par_le_signe(gains, [o["net"] for o in tous], n_retenu)
    alerte = signe["p_signe"] is not None and signe["p_signe"] < seuil_epoque
    alerte = alerte and ligne["gain_moyen_eur"] < 0
    ligne["p_pertes_plus_frequentes"] = signe["p_signe"]
    ligne["alerte_pertes_plus_frequentes"] = "INCONNU" if signe["p_signe"] is None else ("⚠️" if alerte else "")
    # Student « trop peu » : pas de preuve d'une perte, pas d'alerte ⚠️ non plus (R-505 v2 ⓔ, A-1107 ; A-1252)
    if proba["motif"] and proba["motif"].startswith("NON TRANCHÉE"):
        if ligne["alerte_pertes_plus_frequentes"] == "⚠️":
            ligne["alerte_pertes_plus_frequentes"] = ""
        _confronter_la_colonne_du_signe(ligne)
        ligne["note"] = "trop peu pour prouver une perte : %s" % proba["motif"]
        return "PASSE", ""
    if proba["motif"]:
        # MESURE MANQUANTE, pour le type ou pour la SEULE stratégie : la colonne aussi est INCONNUE (A-1255 ③)
        ligne["p_pertes_plus_frequentes"], ligne["alerte_pertes_plus_frequentes"] = None, "INCONNU"
        _confronter_la_colonne_du_signe(ligne)
        return "INCONNU", proba["motif"]
    ligne["p_perdante"] = proba["p_perdante"]
    _confronter_la_colonne_du_signe(ligne)
    # SEUL STUDENT BLOQUE (A-1255) : la colonne du signe ne change jamais le statut
    if proba["p_perdante"] < seuil_epoque:
        return "PERDANT", _raison_de_la_perte(proba, signe, seuil_epoque, ligne["alerte_pertes_plus_frequentes"])
    return "PASSE", ""


def _confronter_la_colonne_du_signe(ligne):
    """Confronte la colonne « pertes plus fréquentes qu'ailleurs » d'une ligne de type au contrat, ou lève.
    ① RÔLE — l'écrivain se confronte au contrat (A-1255 ; « ce qui se partage se déclare ») ·
    ② CONTEXTE D'APPEL —
    `perte_a_coup_sur_d_un_type`, avant chaque sortie qui suit le calcul du signe ·
    ③ ENTRÉE — `ligne` : la ligne
    EPOQUE_DU_VERDICT du type ·
    ④ CONDITIONS D'ENTRÉE — — ·
    ⑤ SORTIE — aucune valeur
    [rend: rien] ·
    ⑥ TRAITEMENT —
    `CONTRATS_DES_FICHIERS.ecarts_des_pertes_plus_frequentes` (la seule confrontation, R-708) ; un écart → ValueError ·
    ⑦ UNITÉ — — ·
    ⑧ POURQUOI — une colonne qui se contredit (« ⚠️ » sans p, p à côté d'« INCONNU ») ne doit jamais
    sortir du juge ·
    ⑨ CE QUI CLOCHE — — ·
    ⑩ EFFET — aucun ·
    ⑪ TERMINAISON — rend la main ou lève ValueError
    [sort: non]"""
    ecarts = _contrat("ecarts_des_pertes_plus_frequentes")("type %s" % ligne.get("type_de_marche"), ligne)
    if ecarts:
        raise ValueError("colonne « %s » hors contrat : %s" % (_contrat("INTITULE_DES_PERTES_PLUS_FREQUENTES"),
                                                                 " ; ".join(ecarts)))


def controle_des_types_de_marche(ops, types_des_seances, seuil_epoque, seuil_de_preuve=None, seances_non_terminees=None):
    """Juge « aucun type de marché perdant à coup sûr, découpage APRÈS COUP » (A-1096 ; ligne E2-AUCUNE-EPOQUE-PERDANTE de la grille) sur les QUATRE TYPES REGROUPÉS (R-505 v2) — CE N'EST PAS le contrôle 3 de l'étape 5.

    ① RÔLE — Remplacer, dans le contrôle ⑦ de la grille, les époques chronologiques par les quatre types de marché
      regroupés (A-1197) : ranger chaque opération dans le type de la séance de son ACHAT, et dire pour chaque type
      s'il est perdant à coup sûr.
    ② CONTEXTE D'APPEL — `_epoques_calculees`, une fois ; l'épreuve tests/EPREUVES_M1JUGE_Jeu_03-12-2026.py.
    ③ ENTRÉE — `ops` : les opérations jugées (`date_entree` AAAA-MM-JJ, `net` en euros) · `types_des_seances` :
      {séance d'examen : type} rendu par `lire_la_case_des_types_de_marche` · `seuil_epoque` : la clé
      `epoque_perdante` de la table de la loi, lue par l'appelant · `seuil_de_preuve` : 0,05 ÷ k (clé `seuil_de_preuve`),
      ou None : il ne sert qu'au minimum AFFICHÉ · `seances_non_terminees` : les séances des phases « non terminées »
      (`seances_des_phases_non_terminees`, A-1232), ou None (aucune connue).
    ④ CONDITIONS D'ENTRÉE — `seuil_epoque` dans ]0, 1[ ; sinon ValueError.
    ⑤ SORTIE — UNE valeur : un contrôle au contrat CONTROLE_DU_VERDICT (PASSE, BLOQUE ou INCONNU) ; `valeur` : le
      nombre de types gagnants ; `detail` aux champs de DETAILS_DES_CONTROLES["epoques"], une ligne par type
      (EPOQUE_DU_VERDICT : `type_de_marche`, `debut` et `fin` = première et dernière séance d'examen du type,
      `n_seances` = son nombre de séances d'examen, `observations_retenues` — R-505 v2 ⓔ, A-1107 : jours et opérations
      de chaque type AFFICHÉS ; E3 du superviseur R-759, 03-12-2026 ; `p_pertes_plus_frequentes` et
      `alerte_pertes_plus_frequentes`, la colonne « pertes plus fréquentes qu'ailleurs », A-1255 : affichée, jamais
      bloquante).
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ (lot V, A-1232) une opération ACHETÉE une séance de phase non terminée est MISE À PART : hors
      des quatre types, comptée et sommée dans `detail.epoques_non_terminees` (AFFICHAGE : n_operations, gain_eur) ·
      ① une opération dont l'achat n'a pas de type connu (absent, ou « INCONNU ») → INCONNU, qui la
      nomme · ② pour chacun des quatre types, dans l'ordre du contrat : opérations, gain moyen, observations
      retenues (`compte_des_observations_independantes`, sans permutations depuis A-1611), p
      (`probabilite_epoque_perdante`) · ③ aucune opération → le type
      PASSE et « aucune opération » s'affiche (A-1113) · ④ trop peu pour un écart-type (motif « NON TRANCHÉE ») → le
      type PASSE et la raison s'affiche (ⓔ de R-505 v2 : « à coup sûr » exige la PREUVE d'une perte) · ⑤ observations
      INCONNUES (motif « MESURE MANQUANTE ») → INCONNU · ⑥ p < seuil_epoque → perdant à coup sûr → BLOQUE. Les
      pas ③ à ⑥ se font, type par type, dans `perte_a_coup_sur_d_un_type` (lot J, 03-12-2026 : partagé avec le
      contrôle 3 du jour même, R-708).
    ⑦ UNITÉ — Gains en EUROS ; p probabilité ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — A-1096 : le contrôle « aucune époque perdante à coup sûr » se fait dans le découpage APRÈS COUP de
      l'étape 2 (A-1105 : l'après coup ne sert plus qu'à l'affichage des époques et à ce contrôle). Le contrôle 3 de
      l'étape 5, « ELLE NE PERD À COUP SÛR DANS AUCUN TYPE DE MARCHÉ OÙ ELLE JOUE » (A-1064, A-1079), se mesure dans
      le découpage du JOUR MÊME (A-1105, ligne E5-OU-LA-VERSION-JOUE) : il N'EST PAS BRANCHÉ (lignes E5-3 et
      E5-OU-LA-VERSION-JOUE de la grille, DÉCIDÉ_NON_BRANCHÉ ; renommage exigé par le superviseur R-759, E2,
      03-12-2026 : ces fiches l'appelaient « contrôle 3 ») ; étape 2 : les moments agités et calmes sont REGROUPÉS, parce qu'un contrôle par épisode
      « n'aurait aucun pouvoir » (A-1078) ; le minimum d'époques gagnantes n'est plus qu'AFFICHÉ (A-1096) : il n'est
      plus que montré : `minimum_d_epoques_gagnantes` sur la part des séances d'examen de chaque type, None sans
      seuil de preuve. Un jour sans type n'est jamais rangé d'office (étape 3). « À coup sûr » garde le test
      de la v1, Student sur les observations retenues au seuil `epoque_perdante` lu à la table (n°197).
    ⑨ CE QUI CLOCHE — ① Le découpage lu ici est celui de l'étape 2, daté APRÈS COUP : ce contrôle n'est donc PAS le
      contrôle 3 du jour même (A-1105), qui reste à brancher ; « où elle joue » est lu ici comme « où elle a au moins
      une opération » — question Q1 du superviseur R-759 à Jean-Luc, pour une version « quand jouer » autre que
      « toujours ». ② Quatre tests au seuil de 5 % sans correction, comme la v1.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; boucles bornées par les opérations et les quatre types. Aucun appel ne boucle.
      [sort: non]
    """
    import math
    if isinstance(seuil_epoque, bool) or not isinstance(seuil_epoque, (int, float)) or not 0 < seuil_epoque < 1:
        raise ValueError("seuil_epoque = %r : hors de ]0, 1[" % (seuil_epoque,))
    rendu = {"etat": "INCONNU", "valeur": None, "seuil": seuil_epoque, "raison": "", "role": "CONDITION",
             "detail": {}}
    quatre = [t for t in _contrat("TYPES_DE_MARCHE_ADMIS") if t != "INCONNU"]
    groupes = {t: [] for t in quatre}
    sans_type = []
    # A-1232 (Jean-Luc, 03-12-2026 à 20h15, « 1 ») : les époques NON TERMINÉES aux deux bouts des données sont EXCLUES de
    # ce contrôle et AFFICHÉES à part (nombre de trades, gain) ; elles comptent partout ailleurs (gain, hasard, Sharpe).
    hors = set(seances_non_terminees or ())
    a_part = [o for o in ops if o.get("date_entree") in hors]
    ops = [o for o in ops if o.get("date_entree") not in hors]
    non_terminees = {"n_operations": len(a_part), "gain_eur": math.fsum(o["net"] for o in a_part),
                     "n_seances": len(hors), "role": "AFFICHAGE", "regle": "A-1232"}
    for i, o in enumerate(ops):
        t = types_des_seances.get(o.get("date_entree"))
        if t not in groupes:
            sans_type.append("operation n°%d (%s, achat %s) : type %s" % (i, o.get("valeur", "?"), o.get("date_entree"),
                                                                          t or "absent"))
        else:
            groupes[t].append(o)
    if sans_type:
        rendu["raison"] = ("INCONNU — un jour sans type de marché n'est jamais rangé d'office (R-505 v2 étape 3) : "
                           + " ; ".join(sans_type))
        return rendu
    lignes, inconnues, perdantes = [], [], []
    for t in quatre:
        jours = sorted(d for d, x in types_des_seances.items() if x == t)
        ops_t = groupes[t]
        ligne = {"type_de_marche": t, "debut": jours[0] if jours else None, "fin": jours[-1] if jours else None,
                 "n_seances": len(jours), "n_operations": len(ops_t), "gain_moyen_eur": None, "p_perdante": None, "gagnante": False,
                 "observations_retenues": 0, "note": "aucune opération" if not ops_t else "",
                 "p_pertes_plus_frequentes": None, "alerte_pertes_plus_frequentes": ""}   # A-1255
        # LE JUGEMENT D'UN TYPE vit à UN endroit (`perte_a_coup_sur_d_un_type`, lot J, 03-12-2026 ; R-708) : le
        # contrôle 3 du jour même (`controle_ou_la_version_joue`) le partage
        statut, raison_t = perte_a_coup_sur_d_un_type(ops_t, seuil_epoque, ligne, ops)   # A-1241 : tous les trades
        if statut == "INCONNU":
            inconnues.append("type %s : %s" % (t, raison_t))
        elif statut == "PERDANT":
            perdantes.append("type %s %s" % (t, raison_t))
        lignes.append(ligne)
    gagnants = sum(1 for ligne in lignes if ligne["gagnante"])
    rendu["valeur"] = gagnants
    # LE MINIMUM EST AFFICHÉ, JAMAIS UNE CONDITION (A-1096) : parts des séances d'examen des types qui en portent
    comptes = [sum(1 for x in types_des_seances.values() if x == t) for t in quatre]
    parts = [c / sum(comptes) for c in comptes if c] if sum(comptes) else []
    minimum = (minimum_d_epoques_gagnantes(parts, seuil_de_preuve, seuil_epoque)["minimum"]
               if parts and seuil_de_preuve is not None else None)
    rendu["detail"] = {"epoques": lignes, "epoques_gagnantes": gagnants, "minimum_d_epoques_gagnantes": minimum,
                       "epoques_non_terminees": non_terminees}
    if perdantes:
        rendu["etat"] = "BLOQUE"
        rendu["raison"] = " ; ".join(perdantes + (["non mesurés : " + " ; ".join(inconnues)] if inconnues else []))
    elif inconnues:
        rendu["raison"] = "MESURE MANQUANTE — " + " ; ".join(inconnues)
    else:
        rendu["etat"] = "PASSE"
    return rendu


def controle_ou_la_version_joue(ops, ou_la_version_joue, seuil_epoque, seances_d_examen=None):
    """Juge le contrôle 3 de l'étape 5 : « ELLE NE PERD À COUP SÛR DANS AUCUN TYPE DE MARCHÉ OÙ ELLE JOUE », dans le
    découpage DU JOUR MÊME.

    ① RÔLE — Ranger chaque opération jugée dans le type de marché MESURÉ LE JOUR MÊME au jour de son SIGNAL, ne juger
      que les types où le réglage « quand jouer » de la version la fait acheter, et dire pour chacun s'il est perdant
      à coup sûr. Les types où elle ne joue pas sont AFFICHÉS, jamais jugés.
    ② CONTEXTE D'APPEL — `grille_de_validation`, contrôle `types_ou_elle_joue` (CONTRATS_DES_FICHIERS.
      CONTROLES_DU_VERDICT), une fois par fiche jugée ; l'épreuve tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py (J1, J2,
      J4).
    ③ ENTRÉE — `ops` : les opérations jugées (`date_signal` AAAA-MM-JJ, `net` en euros, `date_entree`, `date_sortie`)
      · `ou_la_version_joue` : {« quand_jouer » : le texte du réglage de la version (« toujours », « AGITE »,
      « HAUSSE+CALME »…), « types_du_jour_meme » : {date : type} du découpage du jour même, « jour_meme » : vrai}
      — fabriqué par la porte (`JUGER_UNE_FICHE._ou_la_version_joue`) · `seuil_epoque` : la clé `epoque_perdante`
      de la table de la loi (la v2 l'appelle `type_de_marche_perdant`, « perte à coup sûr au seuil de 5 % », même
      source n°58) · `seances_d_examen` : les séances des années d'examen, ou None — elles ne servent qu'à AFFICHER
      le nombre de jours de chaque type.
    ④ CONDITIONS D'ENTRÉE — `seuil_epoque` dans ]0, 1[, sinon ValueError ; le reste est contrôlé ici et rend INCONNU.
    ⑤ SORTIE — UNE valeur : un contrôle au contrat CONTROLE_DU_VERDICT (PASSE, BLOQUE ou INCONNU) ; `valeur` : le
      nombre de types perdants à coup sûr parmi ceux où elle joue ; `detail` aux champs de
      DETAILS_DES_CONTROLES["types_ou_elle_joue"] : `quand_jouer`, `types_ou_elle_joue` (liste), `types` (une ligne
      EPOQUE_DU_VERDICT par type de marché, les quatre, dans l'ordre du contrat ; `note` « hors du réglage » pour un
      type où elle ne joue pas, colonne « pertes plus fréquentes qu'ailleurs » vide ; A-1255 : cette colonne est
      AFFICHÉE et ne bloque jamais).
      [rend: 1]
    ⑥ TRAITEMENT — ① « jour_meme » doit être vrai (A-1105 : jamais le découpage après coup), sinon INCONNU · ② le
      réglage se lit par `MODULE_QUAND_JOUER.lire_quand_jouer` (la seule lecture, R-708) ; « toujours » → les quatre
      types (A-1220) ; illisible → INCONNU · ③ chaque opération : le type de son `date_signal` ; date de signal
      absente ou jour ABSENT du découpage → INCONNU, qui nomme l'opération ; jour de type INCONNU (première année des
      données) → opération EXCLUE et COMPTÉE (`operations_exclues_sans_type`, affiché), INCONNU si toutes le sont ;
      type où le réglage ne la fait pas jouer → INCONNU (le jeu n'a pas appliqué son réglage) · ④ pour
      chaque type où elle joue : `perte_a_coup_sur_d_un_type` (aucune opération ou trop peu → PASSE, affiché ;
      mesure manquante → INCONNU ; perdant → BLOQUE) · ⑤ BLOQUE s'il y a un type perdant ; sinon INCONNU s'il y a une
      mesure manquante ; sinon PASSE.
    ⑦ UNITÉ — Gains en EUROS ; p probabilité ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — R-505 v2, étape 5, contrôle 3 (A-1064, A-1079). A-1105 (Jean-Luc, 27-11-2026 à 22h15, « Alors le
      1 ») : le jour même pour tout ce qui dit où la version joue ; « lecture du Chat » : « les jours OÙ LA VERSION
      JOUE sont ceux que son réglage « quand jouer » autorise, mesurés le jour même ». A-1220 (Jean-Luc, 03-12-2026 à
      14h23) la confirme : « Je veux dire bien sûr qu'on la juge seulement là où elle achète ». Le type est celui du
      JOUR DU SIGNAL, celui que lit `MODULE_QUAND_JOUER.admis` quand la version décide (l'achat suit à l'ouverture
      J+1, R-601). A-1107 et A-1113 : voir `perte_a_coup_sur_d_un_type`. Un jour ABSENT du découpage rend INCONNU,
      comme au contrôle 2 (A-1118 (b), Jean-Luc, 28-11-2026 à 15h48 : exclure un jour de la période jugée peut cacher
      une perte).
    ⑨ CE QUI CLOCHE — ① Un jour de type INCONNU (la première année des données, 2000) : A-1117 et A-1118 (a) ne
      parlent que du contrôle 2 ; le lot J leur applique la même règle (EXCLUE et AFFICHÉE), pour que deux contrôles
      traitent le même fait de la même façon, avec la logique de Jean-Luc d'A-1113 (« je peux pas décider, j'ai pas
      l'information […] il faut pas qu'on perde ce type d'information ») — APPLICATION PAR UN AGENT, À REVOIR par
      Jean-Luc ; la lecture plus stricte (INCONNU) rendait INCONNU la porte de l'épreuve J, dont l'indice fabriqué
      commence en 2024. Sans effet sur une fiche réelle dont l'examen commence après 2000.
      ② Le seuil lu est `epoque_perdante` (v1, n°58) : la table v2 nomme la même valeur `type_de_marche_perdant`,
      pas encore au REGISTRE. ③ Quatre tests à 5 % sans correction, comme `controle_des_types_de_marche`. ④ Ce que la
      version « aurait fait ailleurs » (sa sœur « toujours », A-1220 ①②) n'est pas ici : c'est la moulinette (lot M).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; boucles bornées par les opérations et les quatre types ; aucun appel ne boucle.
      [sort: non]
    """
    if isinstance(seuil_epoque, bool) or not isinstance(seuil_epoque, (int, float)) or not 0 < seuil_epoque < 1:
        raise ValueError("seuil_epoque = %r : hors de ]0, 1[" % (seuil_epoque,))
    rendu = {"etat": "INCONNU", "valeur": None, "seuil": seuil_epoque, "raison": "", "role": "CONDITION",
             "detail": {}}
    _commun()
    import MODULE_QUAND_JOUER as QJ
    o_j = ou_la_version_joue if isinstance(ou_la_version_joue, dict) else {}
    types_jm = o_j.get("types_du_jour_meme")
    if o_j.get("jour_meme") is not True or not isinstance(types_jm, dict):
        rendu["raison"] = ("INCONNU — le découpage DU JOUR MÊME n'a pas été reçu (A-1105 : où la version joue se "
                           "mesure le jour même, jamais après coup)")
        return rendu
    try:
        ens = QJ.lire_quand_jouer(o_j.get("quand_jouer"))
    except (ValueError, AttributeError, TypeError) as ex:
        rendu["raison"] = "INCONNU — réglage « quand jouer » illisible : %s" % ex
        return rendu
    quatre = [t for t in _contrat("TYPES_DE_MARCHE_ADMIS") if t != "INCONNU"]
    joue = [t for t in quatre if ens is None or t in ens]
    groupes = {t: [] for t in joue}
    hors, exclues = [], 0
    for i, o in enumerate(ops or []):
        d = o.get("date_signal")
        t = types_jm.get(d) if isinstance(d, str) else None
        nom = "opération n°%d (%s, signal %s)" % (i, o.get("valeur", "?"), d)
        if t is None:
            hors.append("%s : jour absent du découpage du jour même" % nom)
        elif t not in quatre:
            # le jour existe au découpage mais n'a pas de type (première année des données) : EXCLUE et COMPTÉE,
            # comme au contrôle 2 (A-1117, A-1118 (a)) — application au contrôle 3 par le lot J, ⑨ ①
            exclues += 1
        elif t not in groupes:
            hors.append("%s : type %s, où le réglage « %s » ne la fait pas jouer" % (nom, t, o_j.get("quand_jouer")))
        else:
            groupes[t].append(o)
    if not ops or exclues == len(ops):
        rendu["raison"] = ("INCONNU — aucune opération" if not ops else
                           "INCONNU — aucune opération jugeable : les %d ont leur signal un jour sans type mesuré le "
                           "jour même (A-1117)" % exclues)
        return rendu
    if hors:
        rendu["raison"] = "INCONNU — " + " ; ".join(hors[:5]) + (" ; …(%d)" % len(hors) if len(hors) > 5 else "")
        return rendu
    examen = set(seances_d_examen) if seances_d_examen else None
    lignes, inconnues, perdants = [], [], []
    for t in quatre:
        jours = sorted(d for d, x in types_jm.items() if x == t and (examen is None or d in examen))
        ligne = {"type_de_marche": t, "debut": jours[0] if jours else None, "fin": jours[-1] if jours else None,
                 "n_seances": len(jours), "n_operations": len(groupes.get(t, [])), "observations_retenues": 0,
                 "gain_moyen_eur": None, "p_perdante": None, "gagnante": False, "note": "",
                 "p_pertes_plus_frequentes": None, "alerte_pertes_plus_frequentes": ""}   # A-1255 : colonne vide
        if t not in groupes:
            ligne["note"] = "hors du réglage « quand jouer » : la version n'y joue pas, ce type n'est pas jugé (A-1220)"
        else:
            statut, raison_t = perte_a_coup_sur_d_un_type(groupes[t], seuil_epoque, ligne, ops)   # A-1241
            if statut == "INCONNU":
                inconnues.append("type %s : %s" % (t, raison_t))
            elif statut == "PERDANT":
                perdants.append("type %s %s" % (t, raison_t))
        lignes.append(ligne)
    rendu["valeur"] = len(perdants)
    rendu["detail"] = {"quand_jouer": o_j.get("quand_jouer"), "types_ou_elle_joue": joue, "types": lignes,
                       "operations_exclues_sans_type": exclues}
    if perdants:
        rendu["etat"] = "BLOQUE"
        rendu["raison"] = " ; ".join(perdants + (["non mesurés : " + " ; ".join(inconnues)] if inconnues else []))
    elif inconnues:
        rendu["raison"] = "MESURE MANQUANTE — " + " ; ".join(inconnues)
    else:
        rendu["etat"] = "PASSE"
    return rendu


def afficher_le_groupe_temoin(ops_strategie, ops_temoin, epoques):
    """Montre, sans rien décider, la stratégie à côté de son groupe témoin, sur le tout et par époque.

    ① RÔLE — Porter l'affichage de R-505 ⑪ : « le même signal, mêmes réglages, sur TOUTES les actions
      du CAC 40 à chaque date » (n°57), mis à côté de la stratégie, pour que Jean-Luc voie si l'avantage
      vient du choix des valeurs ou du moment. Le nom est « groupe témoin » : « TEMOIN » désigne déjà
      dans le juge le jeu de données du golden.
    ② CONTEXTE D'APPEL — Le juge de la loi (lot JG, À VENIR), après `controle_des_epoques`, avec les
      opérations du groupe témoin s'il a pu être joué. Relevé le 05-11-2026 : seule l'épreuve
      `tests/EPREUVES_DES_EPOQUES_Jeu_05-11-2026.py` l'appelle.
    ③ ENTRÉE — `ops_strategie`, `ops_temoin` : des opérations (`date_entree`, `net` lus) ; `ops_temoin`
      vaut `None` quand le groupe témoin n'a pas pu être joué · `epoques` : la liste de
      `lire_les_epoques`, ou `None` (seul le tout est montré).
    ④ CONDITIONS D'ENTRÉE — `net` est un nombre fini, sinon `ValueError`.
    ⑤ SORTIE — UNE valeur : un dictionnaire au contrat CONTROLE_DU_VERDICT : `role` « AFFICHAGE » ;
      `etat` « PASSE » (montré) ou « INCONNU » (avec sa raison), JAMAIS « BLOQUE » ; `valeur` le gain
      moyen du groupe témoin en euros, ou `None` ; `seuil` `None` ; `detail` {"strategie",
      "groupe_temoin", "par_epoque"}, chaque résumé portant `n_operations`, `gain_moyen_eur`,
      `part_gagnante`.
      [rend: 1]
    ⑥ TRAITEMENT — ① témoin absent → INCONNU, raison « composition du CAC 40 à chaque date absente
      (I-8) » · ② résumer chaque groupe sur le tout · ③ si des époques sont données, résumer chaque
      groupe dans chaque époque (par date d'achat) · ④ rendre PASSE.
    ⑦ UNITÉ — Gains en EUROS ; parts gagnantes en fraction ; opérations en nombre.
    ⑧ POURQUOI — « le TÉMOIN INFORME, il ne fait pas échouer C5 » (décision de Jean-Luc du 01-11-2026 à
      12h27, « 2 », n°79). L'état ne dépend donc d'aucune comparaison : il dit seulement si le témoin a
      pu être montré. Le témoin compte dans k (n°57), ce que fait le compteur de k (lot S_kk), pas
      cette fonction.
    ⑨ CE QUI CLOCHE — ① La table « membres du CAC 40 à chaque date » (I-8) n'existe pas au 05-11-2026 :
      le groupe témoin ne peut pas être joué, cette fonction rend donc INCONNU sur données réelles.
      ② Le contrat porte déjà un affichage nommé `temoin` (AFFICHAGES_DU_VERDICT, forme AFFICHAGE_DU_VERDICT)
      ; ce rendu suit CONTROLE_DU_VERDICT avec le rôle AFFICHAGE, comme le demande la consigne du lot :
      le choix entre les deux formes revient au lot C (fragment).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève `ValueError`. Boucles bornées par le nombre d'opérations et
      d'époques. Aucun de ses appels ne peut ne pas revenir : `math` seulement.
      [sort: non]
    """
    import math
    rendu = {"etat": "INCONNU", "valeur": None, "seuil": None, "raison": "", "role": "AFFICHAGE", "detail": {}}
    if ops_temoin is None:
        rendu["raison"] = ("composition du CAC 40 à chaque date absente (I-8) : le groupe témoin n'est pas joué ; "
                           "il informe, il ne décide pas (n°79)")
        return rendu
    tranches = [("tout", None, None)]
    for ep in epoques or []:
        tranches.append(("%s..%s" % (ep["debut"], ep["fin"]), ep["debut"], ep["fin"]))
    resumes = {}
    for nom_groupe, ops in (("strategie", ops_strategie), ("groupe_temoin", ops_temoin)):
        for nom_tranche, debut, fin in tranches:
            gains = []
            for o in ops:
                g = o.get("net")
                if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
                    raise ValueError("%s : gain %r, pas un nombre fini" % (nom_groupe, g))
                d = o.get("date_entree")
                if debut is None or (isinstance(d, str) and debut <= d <= fin):
                    gains.append(g)
            resumes[(nom_groupe, nom_tranche)] = {
                "n_operations": len(gains),
                "gain_moyen_eur": math.fsum(gains) / len(gains) if gains else None,
                "part_gagnante": sum(1 for g in gains if g > 0) / len(gains) if gains else None}
    rendu["detail"] = {"strategie": resumes[("strategie", "tout")],
                       "groupe_temoin": resumes[("groupe_temoin", "tout")],
                       "par_epoque": [{"epoque": nom, "strategie": resumes[("strategie", nom)],
                                       "groupe_temoin": resumes[("groupe_temoin", nom)]}
                                      for nom, _, _ in tranches[1:]]}
    rendu["valeur"] = resumes[("groupe_temoin", "tout")]["gain_moyen_eur"]
    rendu["etat"] = "PASSE"
    return rendu


# ─────────────────────────────────────────────────────────────────────
# LA BORNE BASSE DU GAIN MOYEN — par rééchantillonnage
# ─────────────────────────────────────────────────────────────────────

def valeur_au_rang(triee, part):
    """Rend la valeur d'une liste triée située à la part demandée, par son rang, sans interpolation.

    ① RÔLE — LA convention de rang des quantiles tirés au sort, écrite une fois : `borne_basse_gain` (ce fichier) et
      `MESURER_LES_INDICATEURS.seuils_1_sur_20_sur_5_ans` l'appellent (R-708 : deux implémentations divergent toujours).
    ② CONTEXTE D'APPEL — `borne_basse_gain`, deux fois (5 % et 95 %) ; `programmes/MESURER_LES_INDICATEURS.py`.
    ③ ENTRÉE — `triee` : une liste de nombres déjà rangée du plus petit au plus grand · `part` : la part voulue,
      une fraction entre 0 et 1 (0,95 pour « dépassée par 5 % des tirages »).
    ④ CONDITIONS D'ENTRÉE — La liste n'est pas vide et elle est triée ; 0 ≤ part < 1.
    ⑤ SORTIE — UNE valeur : l'élément de rang `int(part × longueur)`, compté depuis zéro.
      [rend: 1]
    ⑥ TRAITEMENT — rang = partie entière de part × longueur ; rendre l'élément de ce rang.
    ⑦ UNITÉ — Celle des nombres de la liste.
    ⑧ POURQUOI — Cette convention était écrite deux fois dans `borne_basse_gain` (`int(0.05·T)`, `int(0.95·T)`), et
      une troisième fois dans le lot INDIC du 14-11-2026. Le superviseur R-759 du 14-11-2026 (rapport
      `SUPERVISEUR_INDIC_Sam_14-11-2026.md`, D5) : « sortir le choix du rang dans une fonction pure (liste triée →
      valeur), l'éprouver sur une liste fixe (1..100), et la faire partager par `borne_basse_gain` ». Exemple : sur
      la liste 1, 2, …, 100, la part 0,95 rend 96 et la part 0,05 rend 6. Ce que rend `borne_basse_gain` ne change pas.
    ⑨ CE QUI CLOCHE — Aucune interpolation : c'est la convention d'origine de `borne_basse_gain` (son ⑨ ③), gardée
      telle quelle. Le tri n'est pas vérifié ici (coût) ; une liste non triée rend une valeur sans sens.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; lève `IndexError` sur une liste vide ou une part ≥ 1.
      [sort: non]
    """
    return triee[int(part * len(triee))]


def borne_basse_gain(ops, n_tirages=2000, graine=GRAINE):
    """Rend l'intervalle du gain moyen par reechantillonnage.

    POURQUOI : un gain moyen de +940 EUR sur 89 operations ne dit rien tant
    qu'on ne sait pas s'il tiendrait sur un autre echantillon. La borne basse
    repond a : au pire, combien ?

    ① RÔLE — Dire ce que vaudrait le gain moyen d'une stratégie sur un autre
      tirage des mêmes opérations, et donc jusqu'où il peut descendre. Un gain
      moyen nu ne dit rien : il peut tenir à deux ou trois opérations
      exceptionnelles. La méthode consiste à retirer au hasard, avec remise,
      autant d'opérations qu'il y en a, deux mille fois, et à regarder comment
      se distribuent les deux mille moyennes obtenues.
    ② CONTEXTE D'APPEL — Un seul appelant : `programmes/JUGE_DES_STRATEGIES.py`, à la
      main, une fois par stratégie jugée, sans rien préciser d'autre que la
      liste des opérations. Aucun autre appel dans le dépôt — recherche dans
      tous les fichiers `.py` de `programmes/` le 19-09-2026, une seule ligne.
    ③ ENTRÉE — `ops` : la liste des opérations, dont seule la case `net` est
      lue · `n_tirages` : le nombre de rééchantillonnages, 2000 par défaut, et
      l'unique appelant laisse ce défaut · `graine` : le nombre qui fixe la
      suite de tirages, 20260828 par défaut, pour que deux passages sur les
      mêmes données rendent exactement le même résultat.
    ④ CONDITIONS D'ENTRÉE — Chaque opération doit porter une case `net`. Moins
      de 5 opérations rend un motif au lieu d'un calcul.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend DEUX formes
      différentes. En dessous de 5 opérations : trois cases, l'effectif, une
      borne basse à `None` et le motif « trop peu d'operations ». Sinon cinq
      cases : l'effectif, le gain moyen observé, la borne basse au cinquième
      centile, la borne haute au quatre-vingt-quinzième, et la graine employée.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre un motif en dessous de 5 opérations · ② relever les
      gains nets · ③ fixer la suite de tirages avec la graine · ④ deux mille
      fois, tirer autant de gains qu'il y en a, AVEC REMISE, et noter leur
      moyenne · ⑤ trier les deux mille moyennes · ⑥ rendre le gain moyen
      observé et les deux moyennes situées au vingtième et au dix-neuf
      vingtièmes de la liste triée, lues par `valeur_au_rang` (depuis le
      14-11-2026, lot INDIC-1 ; même rang qu'avant, même résultat).
    ⑦ UNITÉ — Les gains et les bornes sont en EUROS. `n_tirages` et l'effectif
      sont des NOMBRES. La graine n'a pas d'unité.
    ⑧ POURQUOI — Le tirage AVEC REMISE est ce qui fait le sens de la mesure :
      il fabrique des échantillons de même taille que l'original, dans lesquels
      une opération peut apparaître deux fois et une autre pas du tout. C'est
      ainsi qu'on voit ce que pèse chaque opération dans la moyenne.
      La graine est fixée et RENDUE dans le résultat pour que deux passages sur
      les mêmes données donnent exactement le même chiffre, et pour qu'un
      lecteur puisse refaire le calcul. Sans graine fixée, la borne basse
      bougerait d'un passage à l'autre et deux rapports du même jour
      différeraient sans raison.
    ⑨ CE QUI CLOCHE —
      ① Aucun contrôle de calibrage ne la couvre. Recherche du nom
      `borne_basse_gain` dans le corps de `_calibrage` le 19-09-2026 : absent.
      Les 23 contrôles du fichier passeraient toujours si le tirage était fait
      sans remise, ou si les deux centiles étaient échangés.
      ② Le seuil de 5 opérations et le nombre de 2000 tirages sont écrits dans
      la signature et nulle part ailleurs, sans source citée. Sur de très
      petites listes, 5 opérations suffisent à déclencher un calcul dont
      l'intervalle sera très large, et rien dans le résultat ne signale cette
      largeur autrement que par les deux bornes elles-mêmes.
      ③ Les deux centiles sont pris par leur position dans la liste triée, sans
      interpolation : la borne basse est la moyenne de rang 100 sur 2000. Avec
      un nombre de tirages plus petit, l'écart entre le centile demandé et le
      rang employé grandirait sans que le nom de la case change.
      ④ Le rééchantillonnage traite les opérations comme indépendantes, alors
      que la fonction `episodes` du même fichier existe précisément pour dire
      qu'elles ne le sont pas : cent opérations peuvent ne valoir que 33
      observations. La borne basse est donc plus étroite que la réalité, dans
      le sens qui flatte la stratégie. (05-11-2026 : `episodes` est remplacée
      par `observations_independantes`, qui rend `taille_des_groupes` ; le
      tirage par groupes de cette taille (n°107) n'est pas branché ici.)
    ⑩ EFFET — Aucun sur les données reçues : elle lit. Aucun fichier, aucun
      réseau, rien d'affiché. Elle construit deux mille échantillons en mémoire.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas dans les cas que son
      appelant lui donne. Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      le rééchantillonnage avec remise : le tirage, dans une liste, d'autant de
        valeurs qu'elle en compte, chaque valeur pouvant être tirée plusieurs
        fois ou pas du tout
      la borne basse : la valeur en dessous de laquelle ne tombe qu'un tirage
        sur vingt
      la graine : le nombre qui fixe la suite de tirages, pour qu'un calcul
        fondé sur le hasard donne toujours le même résultat
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
    
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
      un motif : un morceau de nom passé à une fonction de recherche, par exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du fichier.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    if len(ops) < 5:
        return {"n": len(ops), "borne_basse": None, "motif": "trop peu d'operations"}
    nets = [o["net"] for o in ops]
    r = random.Random(graine)
    moyennes = []
    for _ in range(n_tirages):
        ech = [nets[r.randrange(len(nets))] for _ in nets]
        moyennes.append(sum(ech) / len(ech))
    moyennes.sort()
    return {"n": len(ops),
            "gain_moyen": round(sum(nets) / len(nets), 2),
            "borne_basse_5pct": round(valeur_au_rang(moyennes, 0.05), 2),
            "borne_haute_95pct": round(valeur_au_rang(moyennes, 0.95), 2),
            "graine": graine}


# ─────────────────────────────────────────────────────────────────────
# LE MOTIF DÉCALÉ — le tirage du contrôle 2 « mieux que le jour au hasard » (A-1471, 13-12-2026)
# ─────────────────────────────────────────────────────────────────────
# Le nombre maximal d'essais pour placer UNE grappe à UN tirage. Un essai échoue quand une action tirée n'a pas d'achat
# permis un des jours décalés (hors de l'indice, hors de la période) ou qu'un achat placé ne se termine jamais. Au-delà,
# la grappe compte à la borne d'A-1128 et le contrôle rend INCONNU, jamais « réussi ». 1 000 : choisi, pas mesuré
# optimal ; sur le banc du 13-12-2026 (actions toutes permises), le premier essai réussit presque toujours.
ESSAIS_DU_MOTIF = 1000
# (13-12-2026, 14h24) PLUS DE MINIMUM DE DÉPARTS PAR GRAPPE : décision de Jean-Luc (« 1 ») — la règle est calculée
# sur les COMBINAISONS, au contrôle 2 (`MODULE_CONTROLE_2_DU_HASARD.juger_les_placements`) : le nombre TOTAL de
# placements distincts de la version (produit, sur ses grappes, du nombre de départs de chacune) doit atteindre
# 1 ÷ (la barre réellement appliquée). Une grappe qui n'a que son propre départ compte pour 1 dans ce produit.


def grappes_du_motif(intervalles):
    """Range les opérations d'une version en GRAPPES : celles dont les périodes de détention se chevauchent ou se touchent.

    ① RÔLE — Dire quelles opérations le hasard du contrôle 2 doit déplacer ENSEMBLE (A-1471, le « motif décalé »).
    ② CONTEXTE D'APPEL — `_tirer_le_motif_decale`, une fois par appel d'`etalon_hasard` en mode « meme_type » ; les
      épreuves tests/EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py (E2, et ses sabotages qui la remplacent).
    ③ ENTRÉE — `intervalles` : une liste de couples (début, fin) en RANGS DE SÉANCE du calendrier commun, un par
      opération : début = rang de la date du SIGNAL, fin = rang de la date de SORTIE RÉELLE (objectif, stop, horizon,
      ou la dernière séance pour une position non terminée).
    ④ CONDITIONS D'ENTRÉE — début ≤ fin pour chaque couple (l'appelant le garantit).
    ⑤ SORTIE — UNE valeur : une liste de grappes, chaque grappe étant la liste des INDICES (dans `intervalles`) de ses
      opérations, rangées par début croissant ; chaque indice figure dans exactement une grappe.
      [rend: 1]
    ⑥ TRAITEMENT — ① trier les opérations par début · ② ouvrir une grappe ; une opération dont le début est ≤ à la plus
      grande fin de la grappe en cours la rejoint (« se chevauchent ou se touchent » : vendre un jour et recevoir un
      signal le même jour compte comme se toucher), sinon elle ouvre une nouvelle grappe.
    ⑦ UNITÉ — Rangs de séance.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 12h51 (« 1 », à la question « Que ferait un expert ? ») : le
      motif décalé du superviseur R-759 du 13-12-2026. La grappe vient des détentions RÉELLES et jamais d'un paramètre
      d'horizon H : avec « aucune durée maximale » (HORIZON_AUCUNE), H n'existe pas, et une sortie au stop rend deux
      achats rapprochés indépendants (superviseur, « pourquoi c'est une rustine », point 3).
    ⑨ CE QUI CLOCHE — ① « Se touchent » englobe une vente à la séance du signal suivant ; une vente la veille du
      signal suivant ne la touche pas : la frontière est un choix, pas une mesure. ② Une version qui achète sans
      cesse forme UNE grappe géante, qui ne trouve pas de départ : le contrôle rend alors INCONNU (borne voulue, A-1471 ⑤).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main : une seule passe sur la liste triée.
      [sort: non]
    """
    ordre = sorted(range(len(intervalles)), key=lambda i: (intervalles[i][0], i))
    grappes, fin = [], None
    for i in ordre:
        debut, f = intervalles[i]
        if grappes and debut <= fin:
            grappes[-1].append(i)
            fin = max(fin, f)
        else:
            grappes.append([i])
            fin = f
    return grappes


def etiquettes_du_motif(places):
    """Donne à chaque opération d'une grappe l'ÉTIQUETTE de son action : même action → même étiquette.

    ① RÔLE — Garder, dans le motif décalé (A-1471), « la même action plusieurs jours » et « des actions différentes le
      même jour » : chaque étiquette recevra UNE action tirée au hasard, sans remise.
    ② CONTEXTE D'APPEL — `_tirer_le_motif_decale`, une fois par grappe ; les épreuves (E1, sabotage 2, qui la remplace
      par une étiquette par jour).
    ③ ENTRÉE — `places` : la liste des couples (décalage en séances depuis le premier jour de la grappe, valeur
      réelle) des opérations de la grappe, dans l'ordre de la grappe.
    ④ CONDITIONS D'ENTRÉE — Les valeurs se comparent par égalité (mnémoniques ; une opération sans valeur reçoit de
      l'appelant une valeur unique, donc une étiquette à elle).
    ⑤ SORTIE — UNE valeur : la liste des étiquettes, des entiers 0, 1, 2… dans l'ordre de première apparition, une
      par opération.
      [rend: 1]
    ⑥ TRAITEMENT — une étiquette neuve par valeur distincte ; le décalage n'est pas lu (le sabotage 2 le lit).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 13-12-2026 : tirer une action neuve chaque jour (la proposition de l'économètre)
      efface la dépendance d'un signal qui reste vrai sur une valeur ; mesure, stratégies SANS talent, seuil 0,05 : 5 jours
      même action 0,095, 10 jours 0,110 ; avec les actions permutées : 0,055 et 0,033.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    rang = {}
    return [rang.setdefault(v, len(rang)) for _, v in places]


def actions_permises_au_depart(dispo, permis, cal, p, jours):
    """Rend les valeurs où le motif décalé pioche, pour UN départ : celles permises à AU MOINS UN jour de la grappe.

    ① RÔLE — Donner au tirage du motif décalé (A-1471) la BONNE population : les valeurs que la stratégie pouvait
      acheter (dans l'indice ce jour-là, quand la lecture le demande) à l'un des jours où la grappe achète, et non
      tout l'univers des séries.
    ② CONTEXTE D'APPEL — `_tirer_le_motif_decale`, une fois par couple (départ, jours de la grappe) — le résultat est
      gardé en mémoire ; les épreuves tests/EPREUVES_DU_MOTIF_PERMIS_Jeu_17-12-2026.py (E1-COMPOSITION, épreuve « vrai
      motif atteignable », et leurs sabotages qui la remplacent).
    ③ ENTRÉE — `dispo` : les valeurs de l'univers présentes dans les cours, dans leur ordre · `permis` : (valeur, date
      de signal) → séance d'achat permise · `cal` : le calendrier commun (dates triées) · `p` : le rang du départ dans
      `cal` · `jours` : les décalages DISTINCTS de la grappe, en séances depuis son premier jour.
    ④ CONDITIONS D'ENTRÉE — p + max(jours) < len(cal) (les départs de `_tirer_le_motif_decale` le garantissent).
    ⑤ SORTIE — UNE valeur : la liste des valeurs de `dispo` (même ordre) qui ont un achat permis à au moins une des
      dates cal[p + d], d dans `jours`.
      [rend: 1]
    ⑥ TRAITEMENT — un filtre de `dispo`, dans son ordre.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Superviseur R-759 du 17-12-2026, verdict DE FOND sous amendement A1 (délégation de Jean-Luc du
      16-12-2026 à 07h22 : « Tu as délégation pour terminer tout les traitements selon les avis de l'expert »).
      Le tirage piochait parmi environ 73 valeurs puis rejetait l'essai si une valeur n'était pas permise (environ 40
      dans l'indice) : réussite d'un essai ≈ C(40,k) ÷ C(73,k), échec après 1 000 essais 0,26 pour k = 10, 0,97 pour
      k = 15 (calcul du superviseur) ; aucune des 3 150 versions d'IND-001-RETEST n'avait de p_hasard_70. Le rejet
      depuis un ensemble qui CONTIENT tous les candidats valides garde la loi du tirage accepté (uniforme sur les
      k-uplets valides) : seule la population change. LA RÉUNION, JAMAIS L'INTERSECTION SUR TOUTE LA GRAPPE : une
      valeur sortie de l'indice au milieu de la grappe reste valide pour l'étiquette qui l'achète avant sa sortie ;
      l'intersection l'exclurait, et le vrai motif deviendrait impossible à son propre départ. L'ORDRE DE `dispo` :
      quand tout est permis, la liste vaut `dispo` et `random.sample` consomme le générateur à l'identique (E1 rend
      les mêmes sorties qu'au 13-12-2026).
    ⑨ CE QUI CLOCHE — ① Une valeur de la réunion peut ne pas être permise aux jours de SON étiquette : l'essai est
      alors rejeté par l'appelant (la boucle de rejet reste). ② Le poids des départs change : un départ est retenu en
      proportion de N_valides(p) ÷ C(|U(p)|, k) au lieu de N_valides(p) ÷ C(73, k) — plus proche du « départ tiré
      uniformément » d'A-1471, non mesuré à part.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main : une passe sur `dispo` × `jours`.
      [sort: non]
    """
    dates = [cal[p + d] for d in jours]
    return [v for v in dispo if any((v, d) in permis for d in dates)]


def _tirer_le_motif_decale(ops, cours, dispo, par_date, par_type, types_du_jour, entree, n_tirages, graine):
    """Tire le hasard du contrôle 2 par le MOTIF DÉCALÉ : chaque grappe déplacée en bloc, ses actions permutées.

    ① RÔLE — LE tirage du mode « meme_type » d'`etalon_hasard` depuis A-1471 (13-12-2026). Il REMPLACE les deux voies
      d'avant, « un achat tiré par opération » (A-1072, A-1105) et « une journée tirée par date de signal » (A-1380 ③),
      qui en sont des cas particuliers : une opération isolée est une grappe d'un jour et d'une action ; une journée de
      m achats isolée est une grappe d'un jour et de m actions.
    ② CONTEXTE D'APPEL — `etalon_hasard`, mode « meme_type », seulement (donc `MODULE_CONTROLE_2_DU_HASARD.
      tirer_le_jour_au_hasard`, le juge, la moulinette, le banc B2, le banc des tricheurs, les épreuves).
    ③ ENTRÉE — `ops` : les opérations réelles (cases `date_signal`, `date_sortie`, `valeur` ; `net` n'est pas lu ici) ·
      `cours` : séries par valeur (case `date` de chaque séance, textes comparables AAAA-MM-JJ) · `dispo` : les valeurs
      de l'univers présentes dans `cours` · `par_date` : date de signal → liste des achats permis (valeur, séance
      d'achat), bâtie par `etalon_hasard` (règle `admis` et période) · `par_type` : type → achats permis ·
      `types_du_jour` : date → type de marché MESURÉ LE JOUR MÊME (`MODULE_QUAND_JOUER.Decoupage.types`, la définition
      existante, R-708) · `entree` : la mécanique de la stratégie · `n_tirages` : entier ≥ 1 · `graine` : entier.
    ④ CONDITIONS D'ENTRÉE — `dispo` non vide ; `ops` non vide.
    ⑤ SORTIE — UNE valeur : un dictionnaire de onze cases — `taux` (liste, %), `gains` (liste, euros), `joues`
      (liste, opérations jouées par tirage exploité), `non_termines` (achats tirés non terminés, comptés à part),
      `placements_log10` (logarithme décimal du nombre total de placements distincts : Σ log10(départs) des grappes
      tirées ; décision de Jean-Luc du 13-12-2026 à 14h24) ·
      `sans_achat_termine` (opérations, cumulées sur les tirages, dont la grappe n'a pas pu être placée faute de
      départ restant — la FIN DES DONNÉES : la borne d'A-1128) · `sans_actions_permises` (opérations, cumulées sur
      les tirages, dont la grappe n'a pas pu être placée en ESSAIS_DU_MOTIF essais faute d'actions permises aux jours
      de leurs étiquettes : superviseur R-759 du 17-12-2026, A2) · `sans_depart` (opérations des grappes qui n'ont
      AUCUN départ possible : trop longues), `grappes` (nombre de grappes tirées), `etendue_max` (la plus longue
      grappe, du premier signal à la dernière sortie réelle d'une position TERMINÉE, en séances), `essais_max`.
      [rend: 1]
    ⑥ TRAITEMENT — ① le calendrier commun : toutes les dates des séries de l'univers, triées · ② garder les opérations
      dont la date de signal a un type connu (ni absent, ni « INCONNU ») qui a des achats permis — les autres sont
      comptées par `etalon_hasard` et rendent le contrôle INCONNU ou en sont exclues (A-1117, A-1118), comme avant ·
      ③ intervalle de chaque opération : du rang du signal au rang de sa sortie réelle (sortie absente → dernière
      séance) · ④ grappes par `grappes_du_motif`, étiquettes par `etiquettes_du_motif` · ⑤ pour chaque grappe, les
      DÉPARTS possibles : les dates de signal permises dont le type, mesuré le jour même, est celui du PREMIER jour de
      la grappe, et assez tôt pour que toute la grappe tienne dans le calendrier (le vrai premier jour en est
      toujours un) ; aucun départ → `sans_depart` ; le logarithme décimal
      du nombre de départs s'ajoute à `placements_log10` (le PRODUIT des départs, calculé en logarithme pour ne jamais
      déborder : 300 grappes de 1 000 départs font 10^900, hors des nombres flottants) ·
      ⑥ à chaque tirage et pour chaque grappe : tirer un départ ; la population U = les valeurs permises à AU MOINS
      UN jour de la grappe pour ce départ (`actions_permises_au_depart`, dans l'ordre de `dispo`, gardée en mémoire) ;
      moins de valeurs que d'étiquettes → essai raté ; sinon tirer dans U sans remise autant d'actions que
      d'étiquettes (`random.sample`), placer chaque opération au même décalage avec l'action de son étiquette ; un achat non
      permis ce jour-là → nouvel essai ; un achat qui ne se termine jamais (`entree` rend None : dernière séance) →
      compté (`non_termines`), son départ RETIRÉ pour toutes les grappes de même type et même étendue (comme le
      remplacement d'A-1128), nouvel essai ; plus aucun départ restant → `sans_achat_termine` (fin des données) ;
      ESSAIS_DU_MOTIF essais épuisés avec des départs restants → `sans_actions_permises`
      · ⑦ cumuler gain, gagnantes et nombre joué ; une opération tirée encore ouverte (`est_non_terminee`) est GARDÉE
      au dernier cours et comptée à part (A-1154).
    ⑦ UNITÉ — Gains en EUROS ; taux en POURCENTS ; décalages et étendues en SÉANCES du calendrier commun.
    ⑧ POURQUOI — DÉCISION DE JEAN-LUC du 13-12-2026 à 12h51, réponse « 1 avec explication autoportante totale partout
      où nécessaire » à « Que ferait un expert ? » : réparer le contrôle 2 par le motif décalé, en respectant le type de
      marché du PREMIER jour de chaque suite d'achats. Les FAITS : l'économètre neuf du 13-12-2026 a mesuré que le tirage
      par journée, appliqué à des achats tombés plusieurs jours de suite (jetons illimités, positions qui se
      chevauchent), validait à tort 14,5 % (grappes de 5 jours) à 22,5 % (10 jours) des stratégies SANS talent au seuil
      annoncé de 5 %. Sa réparation (grappe décalée, action tirée chaque jour) a été jugée RUSTINE par le superviseur
      R-759 : avec la même action plusieurs jours, encore 0,095 à 0,110. Le motif décalé, mesuré par le superviseur :
      0,03 à 0,07 dans tous ses cas. Mesure sur CE code : voir tests/EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py (E1).
      C'est le principe des tirages par blocs (Politis et Romano, 1994 ; White, 2000) : la loi du hasard garde la
      structure de dépendance des achats de la version.
    ⑨ CE QUI CLOCHE — ① DOCTRINE (A-1105 voulait le type mesuré le jour même pour CHAQUE achat) : seul le PREMIER jour
      de la grappe garde son type ; les jours suivants ont le type qu'ils ont. Exigence et dépendance ne peuvent pas
      être tenues ensemble exactement (superviseur) ; Jean-Luc a choisi le premier jour le 13-12-2026. ② Une grappe
      très longue (version qui achète sans cesse) n'a pas de départ : INCONNU, jamais « réussi ». ③ Le départ est tiré
      uniformément parmi les jours permis du type, puis l'essai est rejeté si une action n'est pas permise : le
      tirage favorise donc légèrement les jours où beaucoup d'actions sont permises. Depuis le 17-12-2026 (A1 du
      superviseur), la pioche se fait dans U(p) et non dans tout `dispo` : le poids d'un départ devient
      N_valides(p) ÷ C(|U(p)|, k), presque uniforme quand la composition est stable ; la loi du k-uplet à départ donné
      ne change pas. Avant, la pioche dans environ 73 valeurs dont environ 40 permises faisait échouer 1 000 essais
      de suite à 26 % (k = 10) et 97 % (k = 15) : aucune des 3 150 versions d'IND-001-RETEST n'était mesurée.
      ⑧ Un essai épuisé dont certains rejets venaient d'un achat sans lendemain (dernière séance) est compté
      `sans_actions_permises` si des départs restent : les deux causes ne se séparent pas, les deux rendent INCONNU. ④ Retirer un départ dont un achat ne se termine pas le retire pour TOUTES les actions : prudent,
      il n'arrive qu'aux dernières séances. ⑤ Le motif tiré peut retomber sur le vrai motif. ⑥ Les grappes
      d'opérations exclues (jour sans type) ne relient pas les grappes voisines : elles sont retirées avant.
      ⑦ Le nombre de placements ne compte que les DÉPARTS (pas les permutations d'actions) : il sous-estime la
      variété du hasard, donc il rend INCONNU plus tôt qu'il ne faudrait — l'erreur est du côté prudent. Il est compté
      AVANT les retraits des départs sans lendemain (qui en ôtent quelques-uns aux dernières séances).
    ⑩ EFFET — Exécute `entree` (le module des positions) ; aucun fichier, aucun réseau.
    ⑪ TERMINAISON — Rend la main : au plus n_tirages × grappes × ESSAIS_DU_MOTIF essais, chacun fini ; ses appels
      à `entree` rendent la main.
      [sort: non]
    """
    import bisect as _bisect
    import math
    cal = sorted({sc["date"] for v in dispo for sc in cours[v]})
    rang = {d: i for i, d in enumerate(cal)}
    dernier = len(cal) - 1
    permis = {}
    for d, achats in par_date.items():
        for v, j in achats:
            permis[(v, d)] = j
    gardees = []
    for o in ops:
        t = types_du_jour.get(o["date_signal"])
        if t is None or t == "INCONNU" or not par_type.get(t):
            continue
        gardees.append(o)
    intervalles, fins_pour_depart = [], []
    for o in gardees:
        d = o["date_signal"]
        p0 = rang[d] if d in rang else max(0, _bisect.bisect_right(cal, d) - 1)
        ds = o.get("date_sortie")
        p1 = dernier if not ds else _bisect.bisect_right(cal, ds) - 1
        intervalles.append((p0, max(p0, p1)))
        # pour la place à trouver, une position NON TERMINÉE (ouverte à la fin des données) ne compte que son signal :
        # sinon toute version qui finit avec une position ouverte aurait une grappe « trop longue » (épreuve R15 de la
        # réunion I1) ; ses achats décalés sortent où ils sortent, comptés à part s'ils restent ouverts (A-1154)
        fins_pour_depart.append(p0 if est_non_terminee(o) else max(p0, p1))
    # les rangs des dates de signal PERMISES, par type mesuré le jour même : les départs possibles
    rangs_du_type = {}
    for d in par_date:
        t = types_du_jour.get(d)
        if t is not None and t != "INCONNU" and d in rang:
            rangs_du_type.setdefault(t, []).append(rang[d])
    for t in rangs_du_type:
        rangs_du_type[t].sort()
    grappes, departs, sans_depart, etendue_max = [], {}, 0, 0
    log10_placements = 0.0
    for g in grappes_du_motif(intervalles):
        p_premier = intervalles[g[0]][0]
        t0 = types_du_jour.get(gardees[g[0]]["date_signal"])
        decalages = [intervalles[i][0] - p_premier for i in g]
        places = [(dec, gardees[i].get("valeur") if gardees[i].get("valeur") is not None else ("sans valeur", i))
                  for dec, i in zip(decalages, g)]
        etiquettes = etiquettes_du_motif(places)
        k = max(etiquettes) + 1
        # l'étendue compte les DÉTENTIONS réelles (du premier signal à la dernière sortie) : un départ n'est possible
        # que si la grappe entière, sorties comprises, tient dans les données
        etendue = max(fins_pour_depart[i] for i in g) - p_premier + 1
        etendue_max = max(etendue_max, etendue)
        cle = (t0, etendue)
        if cle not in departs:
            departs[cle] = [p for p in rangs_du_type.get(t0, []) if p + etendue - 1 <= dernier]
        if not departs[cle]:
            sans_depart += len(g)
            continue
        # A-1471, décision de Jean-Luc du 13-12-2026 à 14h24 : le PRODUIT des départs, en logarithme décimal
        log10_placements += math.log10(len(departs[cle]))
        grappes.append({"cle": cle, "decalages": decalages, "etiquettes": etiquettes, "k": k, "n": len(g),
                        "jours": tuple(sorted(set(decalages)))})
    r = random.Random(graine)
    taux, gains, joues = [], [], []
    non_termines = sans_achat_termine = sans_actions_permises = 0
    deja_u = {}
    for _ in range(n_tirages):
        g = n = 0
        somme = 0.0
        for gr in grappes:
            tirees = None
            liste = departs[gr["cle"]]
            for _essai in range(ESSAIS_DU_MOTIF):
                if not liste:
                    break
                i = r.randrange(len(liste))
                p = liste[i]
                # A1 du superviseur R-759 du 17-12-2026 : piocher parmi les valeurs permises à AU MOINS UN jour décalé
                # de la grappe pour ce départ (dans l'ordre de `dispo`), jamais parmi tout l'univers ; trop peu → essai raté
                cle_u = (p, gr["jours"])
                if cle_u not in deja_u:
                    deja_u[cle_u] = actions_permises_au_depart(dispo, permis, cal, p, gr["jours"])
                population = deja_u[cle_u]
                if len(population) < gr["k"]:
                    continue
                actions = r.sample(population, gr["k"])
                achats = []
                for dec, e in zip(gr["decalages"], gr["etiquettes"]):
                    j = permis.get((actions[e], cal[p + dec]))
                    if j is None:
                        break
                    achats.append((actions[e], j))
                else:
                    jouees = [entree(v, j) for v, j in achats]
                    nonnes = sum(1 for x in jouees if x is None)
                    if not nonnes:
                        tirees = jouees
                        break
                    # achat sans lendemain (dernière séance) : il ne se terminera à aucun tirage — compté, départ retiré
                    non_termines += nonnes
                    liste[i] = liste[-1]
                    liste.pop()
            if tirees is None:
                if liste:
                    # A2 du superviseur R-759 du 17-12-2026 : ESSAIS_DU_MOTIF essais sans actions toutes permises —
                    # compté à part, jamais retiré en silence ; le contrôle 2 rendra INCONNU
                    sans_actions_permises += gr["n"]
                else:
                    sans_achat_termine += gr["n"]     # la borne d'A-1128 (fin des données) : le contrôle 2 rendra INCONNU
                continue
            for op in tirees:
                if est_non_terminee(op):
                    non_termines += 1             # A-1154 : gardée au dernier cours, comptée à part
                net = op["net"]
                n += 1
                g += 1 if net > 0 else 0
                somme += net
        if n:
            taux.append(100.0 * g / n)
            gains.append(somme)
            joues.append(n)
    return {"taux": taux, "gains": gains, "joues": joues, "non_termines": non_termines,
            "sans_achat_termine": sans_achat_termine, "sans_actions_permises": sans_actions_permises,
            "sans_depart": sans_depart, "grappes": len(grappes),
            "placements_log10": log10_placements,
            "etendue_max": etendue_max, "essais_max": ESSAIS_DU_MOTIF}


# ─────────────────────────────────────────────────────────────────────
# L'ÉTALON DE HASARD — des entrées tirées au sort, au même rythme
# ─────────────────────────────────────────────────────────────────────

def etalon_hasard(ops, cours, univers, tp, sl, horizon, mod_positions,
                  mode="valeur", n_tirages=200, graine=GRAINE, entree=None, admis=None, periode=None,
                  decoupage=None, revendre=None, seances=None):
    """Rejoue le MEME nombre d'operations au hasard, et rend la distribution.

    MODE « revente » (lot A du plan R505, 03-12-2026 ; R-505 v2, « ce que le verdict affiche » ③ ; A-1081 ③) : les
    MÊMES ACHATS que la stratégie, chacun revendu à une durée tirée au sort parmi les durées réellement observées de
    la stratégie. Il AFFICHE le poids des sorties, il ne décide jamais (la grille ne fait décider que « meme_type »).
    Il est délégué à `_etalon_revente` (voir sa fiche) : `revendre(v, j, d)` est OBLIGATOIRE dans ce mode, `entree`
    et `admis` n'y sont pas lus ; `seances` (le calendrier, textes AAAA-MM-JJ) sert à compter les durées observées.

    TROIS MODES, ET LA LITTERATURE DIT DE FAIRE LES TROIS :
      « date »   — on garde les VALEURS reelles, on tire les DATES au hasard.
                   Teste si le MOMENT comptait. C'est le « random-entry
                   gauntlet » : cent tirages a dates aleatoires, un vrai
                   avantage doit battre la distribution.
      « valeur » — on garde les DATES reelles, on tire la VALEUR au hasard.
                   Teste si la SELECTION comptait. « Le tirage Monte Carlo teste
                   si la selection comptait ; pour evaluer un signal, la
                   selection est le souci le plus pertinent. »
      « les_deux »— on tire les deux. C'est le test de Jaffray Woodriff :
                   « donnees aleatoires avec vrais signaux, signaux aleatoires
                   avec vraies donnees, une combinaison ou un melange des deux ;
                   l'objectif est d'obtenir de meilleurs resultats que la
                   MEILLEURE strategie aleatoire. »

    DEFAUT CORRIGE LE 28/08 : la premiere version ne faisait que le mode
    « date », en tirant sur TOUTE la periode. Elle comparait donc une strategie
    qui entre APRES UNE BAISSE a un tirage uniforme — deux choses differentes.

    PIEGE A CONNAITRE, ET IL TOUCHE DIRECTEMENT CETTE STRATEGIE : « si vous
    entrez au hasard avec un stop a 9 points et un objectif a 1 point, vous
    obtiendrez un taux de reussite de 90 %, et vous ne gagneriez pas d'argent ».
    Un objectif et un stop ASYMETRIQUES fabriquent mecaniquement un taux eleve.
    C'est pourquoi on rend AUSSI le gain, jamais le seul taux de reussite.
    Verification du 28/08 : le hasard rend 43 % la ou le point mort est a
    43,1 % — le hasard tombe exactement au point mort, comme la theorie le veut.

    ① RÔLE — Mesurer ce que vaut la stratégie PAR RAPPORT au hasard, en rejouant
      le même nombre d'opérations avec des entrées tirées au sort et les mêmes
      règles de sortie. Un gain ne vaut que par son écart au hasard : si des
      entrées aléatoires rendent autant, le signal n'apporte rien.
    ② CONTEXTE D'APPEL — Un seul appelant : `programmes/JUGE_DES_STRATEGIES.py`, à la
      main, DEUX fois par stratégie jugée, une fois en mode « valeur » et une
      fois en mode « date », avec 120 tirages chacune et l'univers déclaré par
      la fiche de la stratégie. Aucun autre appel dans le dépôt — recherche dans
      tous les fichiers `.py` de `programmes/` le 19-09-2026, une seule ligne.
      Depuis le 28-10-2026, ce juge lui passe aussi sa mécanique (`entree`), sa règle
      d'achat (`admis`) et la période de la fiche ; les épreuves de `tests/` l'appellent
      de même (frais du hasard, séance d'achat, étalon dans l'indice). DEUX ÉTUDES CLOSES
      l'appellent encore à l'ancienne, sans `entree` ni `admis` : `etudes/PLAN_REBOND_APRES_PIC_EXCEPTIONNEL_DE_BAISSE_
      Mer_28-10-2026/programmes/rebond.py` et `etudes/PLAN_REBOND_CHUTE_BRUTE_HORS_KRACH_Mer_28-10-2026/programmes/
      rebond_brut.py` ; elles s'arrêtent en le disant (ValueError), et se rejouent au commit de leur gel : 09e43c2 (et
      cec1b96) pour la première, 812e705 pour la seconde (superviseur R-759 du 29-10-2026 ; leurs GEL.md ne sont pas
      touchés, ils appartiennent à une autre conversation).
    ③ ENTRÉE — `ops` : les opérations réelles ; en mode « valeur », seule la case
      `date_signal` est lue, en mode « date », seule la case `valeur` ; leur NOMBRE fixe
      combien d'entrées seront tirées ·
      `cours` : l'historique, une liste de séances par valeur, chaque séance
      portant sa date, son ouverture, son plus haut, son plus bas et sa clôture ·
      `univers` : les valeurs dans lesquelles tirer · `tp` : l'objectif de gain
      en FRACTION · `sl` : la perte acceptée en FRACTION et en valeur positive ·
      `horizon` : le nombre de séances pendant lesquelles la position est tenue ·
      `mod_positions` : le module des positions, que le juge des stratégies passe
      (`programmes/MODULE_POSITIONS.py`) ; depuis le 28-10-2026 il n'est plus lu ici,
      la mécanique `entree` le porte · `mode` : « valeur » par
      défaut · `n_tirages` : 200 par défaut, et l'appelant passe 120 ·
      `graine` : 20260828 par défaut · `entree` : la mécanique de la
      stratégie, qui rend l'opération d'un achat à la séance `j` de la valeur `v`
      ou None (`JUGE_DES_STRATEGIES.jouer_une_entree`), appelée `entree(v, j)` · `admis` : sa règle
      d'achat, vrai si l'achat est permis (`JUGE_DES_STRATEGIES.achat_admis`) ·
      `periode` : le couple des bornes de la fiche, ou None. `mod_positions` n'est
      plus lu ici depuis le 28-10-2026 : la mécanique le porte ·
      `decoupage` (lot W2a, 28-11-2026) : en mode « meme_type » SEULEMENT, un
      `MODULE_QUAND_JOUER.Decoupage` MESURÉ LE JOUR MÊME (`jour_meme` vrai), qui
      donne le type de marché de chaque date de signal ; ignoré dans les autres modes ·
      `revendre` : en mode « revente » SEULEMENT, la revente `revendre(v, j, d)` passée
      telle quelle à `_etalon_revente` (voir sa fiche), ignorée dans les autres modes ·
      `seances` : en mode « revente », le calendrier (textes AAAA-MM-JJ), ou None.
      MODE « meme_type » (A-1072, A-1105, loi R-505 v2 étape 5 contrôle 2) : pour
      chaque opération réelle, l'action ET le jour sont tirés au hasard parmi les
      achats permis dont la date de signal est du MÊME type de marché, mesuré le
      jour même, que la date de signal de l'opération réelle. DEPUIS A-1471
      (décision de Jean-Luc du 13-12-2026 à 12h51, « 1 »), PAR LE MOTIF DÉCALÉ
      (`_tirer_le_motif_decale`) : les opérations dont les détentions réelles se
      chevauchent ou se touchent forment une grappe, décalée en bloc vers un départ
      du type de son PREMIER jour, ses actions permutées. Les opérations doivent
      donc porter `date_sortie` (absente : position ouverte jusqu'à la fin) et
      `valeur` (absente : une action à elle). Ce mode remplace la voie par journée
      d'A-1380 ③ (10-12-2026) et la voie par opération, qui en sont des cas
      particuliers.
      CONTRAT DU LOT 0 (09-11-2026) — `horizon` est un entier > 0, None (non
      fourni), ou `COMMUN.HORIZON_AUCUNE` (aucune durée maximale). Ce dernier
      refuse tout calcul par une TypeError. ICI le corps ne lit PAS `horizon`
      (vérifié le 09-11-2026) : la durée voyage dans `entree`, construite par le
      juge ; c'est elle (agent A) qui doit savoir traiter « aucune ».
    ④ CONDITIONS D'ENTRÉE — L'univers passé doit être celui de la FICHE et non
      celui du projet entier. Chaque valeur retenue doit porter plus de séances
      que l'horizon plus trois (exigence levée le 28-10-2026 : un achat sans assez
      de séances n'est plus écarté d'avance : comme dans `jouer`, un achat tombé sur la
      dernière séance sans seuil touché rend None et n'est pas joué, et un achat suivi de
      moins de h séances est vendu à la dernière clôture, motif HORIZON). `entree` et
      `admis` sont obligatoires : sans eux, ValueError. En mode « date », chaque
      opération doit porter sa case `valeur`.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend DEUX formes
      différentes. Quand l'univers ou les opérations sont insuffisants, ou
      qu'aucun tirage n'a pu être exploité : deux cases, un nombre de tirages à
      zéro et un motif en clair. Sinon, jusqu'au 28-10-2026, neuf cases : le mode, le nombre de
      tirages retenus, trois taux de réussite — médian, au quatre-vingt-quinzième
      centile, maximal — trois gains aux mêmes rangs, et la graine ; depuis le
      28-10-2026, douze cases : s'y ajoutent le nombre d'opérations réelles et le
      plus petit et le plus grand nombre d'opérations jouées par un tirage ; depuis
      le 11-11-2026, treize : `gains_des_tirages`, la liste triée des gains totaux
      de chaque tirage, en euros, que lit `p_du_hasard` (R-505 ⑥) ; en mode
      « meme_type » SEULEMENT (lot W2a, 28-11-2026), seize : s'y ajoutent
      `operations_par_type` (type → nombre d'opérations réelles), `achats_permis_par_type`
      (type → nombre d'achats tirables) et `operations_sans_type` (nombre d'opérations
      réelles dont la date de signal n'a pas de type connu ou aucun achat tirable dans
      son type : non tirées, et c'est à l'appelant de rendre son contrôle INCONNU) ; depuis
      le 28-11-2026 (lot I1FIX), en mode « meme_type » encore : `signaux_sans_type` (dates
      de signal typées « INCONNU » dans le découpage, A-1118 (a) : exclues, affichées),
      `operations_absentes_du_decoupage` et `signaux_absents_du_decoupage` (dates de signal
      qui MANQUENT dans le découpage, A-1118 (b) : le contrôle 2 rend INCONNU) et
      `achats_tires_non_termines` (achats tirés encore ouverts au dernier jour des
      données, sortis des sommes, W2bFIX-1) : vingt et une cases en tout (mesuré le
      28-11-2026 ; les « seize » dites plus haut omettaient `operations_sans_achat_tirable`
      et `signaux_sans_type`) ; depuis le lot I1FIX2 (A-1128, 28-11-2026), vingt-trois :
      `operations_sans_achat_termine` (la borne) et `operations_moyennes_par_tirage`
      (le nombre moyen d'opérations jouées par un tirage, à comparer à la version) ;
      depuis A-1471 (13-12-2026), vingt-six : `operations_sans_depart` (opérations
      des grappes sans départ possible : `controle_2` rend INCONNU),
      `grappes_du_motif` et `etendue_max_du_motif` (séances) ; vingt-sept depuis la règle des placements
      (Jean-Luc, 13-12-2026 à 14h24) : `placements_log10`. Les modes « valeur » et « date » gardent leurs treize cases.
      [rend: 1]
    ⑥ TRAITEMENT (depuis le 28-10-2026) — ① refuser sans `entree` ni `admis` ·
      ② dresser les achats que la stratégie aurait pu faire : une séance d'achat
      `j` permise par `admis`, dont la veille — la séance du signal — tombe dans la
      période, rangés par date de signal et par valeur · ③ fixer la suite de
      tirages avec la graine · ④ répéter autant de fois que demandé : pour chaque
      opération réelle, tirer un achat — en mode « valeur », la date du signal
      réel est gardée et la valeur est tirée parmi les achats permis ce jour-là ;
      en mode « meme_type », l'action et le jour sont tirés parmi les achats permis
      dont la date de signal a le même type, mesuré le jour même, que celle de
      l'opération réelle (refus d'un découpage absent ou fait après coup) ; depuis
      A-1471 (13-12-2026), tout ce mode est délégué à `_tirer_le_motif_decale`
      (une GRAPPE de la version à la fois, décalée en bloc, actions permutées ;
      voir sa fiche) ; la voie par journée d'A-1380 ③ et la voie par opération
      sont retirées (cas particuliers du motif) ;
      sinon, la valeur réelle est gardée et la date est tirée parmi ses achats
      permis dans la période · ⑤ le jouer par `entree`, la mécanique de la
      stratégie ; None = non joué, et compté ; en mode « meme_type », un achat
      tiré NON TERMINÉ (`est_non_terminee`, la seule règle) est sorti de la somme,
      compté à part (W2bFIX-1, 28-11-2026 : comme les non terminées de la
      stratégie, A-1100), retiré des achats tirables de son type et REMPLACÉ par un
      autre achat tiré au sort dans le même type (A-1128, décision de Jean-Luc du
      28-11-2026 à 19h30, « 1 ») — y compris l'achat tiré à la dernière séance, pour
      lequel `entree` rend None (I1-10, lot I1FIX3 du 29-11-2026 : il était sauté) ;
      un type qui n'a plus aucun achat qui se termine
      laisse l'opération non tirée, comptée (`operations_sans_achat_termine`) ·
      ⑥ cumuler le gain net, le nombre de
      gagnantes et le nombre joué · ⑦ trier les taux et les gains, rendre trois
      rangs de chacun. Jusqu'au 28-10-2026, l'étalon jouait avec sa propre copie de
      l'achat-sortie, tirait hors de l'indice et hors de la période, et le mode
      « date » tirait aussi la valeur.
    ⑦ UNITÉ — `tp` et `sl` sont des FRACTIONS. Les taux sont des POURCENTS entre
      0 et 100. Les gains sont en EUROS. L'horizon est un nombre de SÉANCES.
    ⑧ POURQUOI — On rend le GAIN et pas seulement le taux de réussite, parce
      qu'un objectif et un stop asymétriques fabriquent mécaniquement un taux
      élevé sans faire gagner d'argent : entrer au hasard avec un stop neuf fois
      plus large que l'objectif donne 90 % de réussite et aucun gain.
      L'univers passé est celui de la FICHE et non celui du projet, et l'écart
      est considérable. Défaut trouvé le 29-08-2026 : le juge des stratégies passait les 39
      valeurs du projet là où la fiche en déclare 9, et l'étalon rendait alors
      +2 963 € au lieu de +22 153 €. Le hasard paraissait sept fois et demie
      plus mauvais qu'il ne l'est, et le rapport concluait donc dans le sens
      flatteur. L'univers est le paramètre le plus puissant du système, avec
      61 % de réussite dedans contre 40,8 % dehors.
      Les sorties viennent du module des positions et jamais d'un calcul écrit
      ici, pour que l'étalon et la stratégie sortent selon les mêmes règles.
    ⑨ CE QUI CLOCHE —
      ① Le mode « les_deux » est annoncé dans ce texte et n'existe pas dans le
      code. Deux branches seulement sont écrites : « valeur », et tout le reste.
      Mesuré le 19-09-2026 sur un jeu fabriqué de trois valeurs et six
      opérations, graine 99 : le mode « date » rend un taux médian de 33,3 % et
      un gain médian de −3 800 €, le mode « les_deux » rend EXACTEMENT les
      mêmes deux valeurs, et le mode « valeur » rend 16,7 % et −10 300 €. Pire,
      la case `mode` du résultat renvoie « les_deux » : un appelant qui la lit
      croit avoir obtenu le troisième test alors qu'il a obtenu le deuxième.
      Aucun appelant d'aujourd'hui ne demande ce mode, le juge des stratégies n'appelant que
      « valeur » et « date ».
      ② RÉGLÉ LE 28-09-2026 (A-435 ④) : le gain net se calculait par
      `mod_positions.pnl_net` ; depuis le 28-10-2026, par la mécanique même de la stratégie
      (`jouer_une_entree`, frais par `MODULE_POSITIONS.frais_aller_retour`) ; épreuve dans
      tests/EPREUVES_DES_FRAIS_DU_HASARD_Lun_28-09-2026.py. Ce qui était mesuré :
      les frais sont un forfait de 300 € écrit dans ce fichier, alors que la
      stratégie à laquelle l'étalon sera comparé paie 0,15 % de la valeur
      échangée à l'entrée ET à la sortie. Mesuré le 19-09-2026 sur un
      aller-retour de 100,00 € à 104,00 € avec 100 000 € engagés :
      `MODULE_POSITIONS.pnl_net` rend 3 694,00 € quand la formule employée ici
      rend 3 700,00 €, soit 6,00 € d'écart sur ce gain ; sur une perte à −2,5 %
      l'écart s'inverse, −3,75 € (relecteur du Chat, 28-09-2026 : il vaut 1,50 € par
      point de pourcentage de rendement). Un chiffre qui existe ailleurs ne se recopie
      pas (R-708) : les frais vivent dans `MODULE_POSITIONS` (`frais_aller_retour`, qui lit le
      barème daté depuis le 29-10-2026, A-550).
      ③ Aucun contrôle d'unité sur l'objectif et la perte acceptée. Mesuré le
      19-09-2026 : un appel avec 4.0 et 2.5, c'est-à-dire des pourcents au lieu
      de fractions, est accepté sans broncher et rend un taux de réussite médian
      de 100,0 %, parce qu'un objectif de +400 % ne se touche jamais et que la
      sortie se fait alors à la clôture. La fonction `_exiger_des_fractions` du
      même fichier ferme ce contrat pour le point mort, pas ici.
      ④ EN PARTIE LE 28-10-2026 (le nombre joué par tirage est rendu ; le gain, lui, n'est toujours pas ramené à
      l'effectif joué : consigné au BACKLOG) — Des tirages sont abandonnés en silence. Une entrée tirée sur la dernière
      séance d'une valeur, ou une date sans aucun achat permis, n'est pas jouée ;
      depuis le 28-10-2026 le nombre joué par tirage est rendu et affiché, mais deux
      tirages qui auraient joué 6 et 3 opérations restent comparés sur leur gain total,
      et seul le taux de réussite est ramené à l'effectif, pas le gain.
      ⑤ Aucun contrôle de calibrage ne la couvre. Recherche du nom
      `etalon_hasard` dans le corps de `_calibrage` le 19-09-2026 : absent. La
      vérification citée dans ce texte — le hasard rend 43 % là où le point mort
      est à 43,1 % — n'est rejouable par rien.
      ⑥ A-1471 (13-12-2026) : le motif décalé remplace le tirage par journée
      d'A-1380 ③, qui laissait fuir les journées CONSÉCUTIVES (économètre du
      13-12-2026 : 14,5 % à 22,5 % de rejets à tort au seuil de 5 %). Son calibrage
      est REJOUÉ au dépôt (tests/EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py, E1) ;
      ses limites (type du seul premier jour, grappe géante → INCONNU) sont dans la
      fiche ⑨ de `_tirer_le_motif_decale`.
    ⑩ EFFET — Aucun sur les données reçues : elle lit. Aucun fichier, aucun
      réseau, rien d'affiché. Elle EXÉCUTE `entree` une fois par opération et par
      tirage, et `admis` une fois par séance de l'univers dont la veille tombe dans la
      période. Elle construit en mémoire l'index des achats permis, par date de signal et
      par valeur.
    ⑪ TERMINAISON — Rend toujours la main dans les cas que son appelant lui
      donne. La boucle de remplacement d'A-1128 finit toujours : chaque
      tour garde un achat ou en retire un de la liste finie de son type ; celle
      du motif décalé (A-1471) est bornée par ESSAIS_DU_MOTIF par grappe et par
      tirage. PEUT LEVER : ValueError sans `entree` ni `admis` ; et tout ce que lève
      `entree` (le module des positions sans `vendre` ou `frais_aller_retour`) ; le
      juge des stratégies rattrape et affiche « HASARD non mesure ». Ses appels à
      `entree` et `admis` rendent la main : ils ne lisent que la série reçue.
      [sort: non]
    ⑫ DÉFINITIONS
      l'étalon de hasard : le résultat qu'obtiendraient des entrées tirées au
        sort jouées aux mêmes règles, et auquel la stratégie doit être comparée
      l'univers : la liste des valeurs sur lesquelles une stratégie a le droit
        d'acheter, désignées par leur mnémonique
      la fiche : la ligne d'une stratégie au registre des stratégies `donnees/cac40_strategies.csv`, avec son objectif de gain, sa perte acceptée, son horizon et son univers
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      l'horizon : le nombre de séances pendant lesquelles une position est tenue
        si ni l'objectif de gain ni la perte acceptée ne sont atteints
      une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      la graine : le nombre qui fixe la suite de tirages, pour qu'un calcul
        fondé sur le hasard donne toujours le même résultat
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
    
      le dépôt : le dépôt GitHub où vivent les fichiers du système, le projet n'en étant qu'une copie de lecture
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a lieu à l'ouverture de la séance suivante
      un motif : un morceau de nom passé à une fonction de recherche, par exemple trouve("REGISTRE_REGLES"), au lieu du nom complet du fichier.
      un signal : le repérage, sur la dernière séance connue, d'une configuration de cours qui déclenche une simulation d'achat.
"""
    # LE MODE « revente » (lot A, 03-12-2026, A-1081 ③) : mêmes achats, durée tirée ; une fonction à part
    if mode == "revente":
        return _etalon_revente(ops, cours, n_tirages, graine, revendre, seances)
    # UN ACHAT À PRIX FIXÉ (A-1666, 27-12-2026) : la plupart des jours tirés n'achèteraient pas, et la façon de tirer n'est pas
    # décidée par Jean-Luc. Rien n'est tiré, et la raison voyage dans le rendu.
    if getattr(entree, "achat_a_prix_fixe", None) is not None:
        import COMMUN
        return {"n_tirages": 0, "motif": COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD, "non_mesure": COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD}
    # DEPUIS LE 28-10-2026, L'ÉTALON NE JOUE PLUS LUI-MÊME : il tire au sort, et la mécanique d'achat-sortie est
    # celle de la stratégie, `JUGE_DES_STRATEGIES.jouer_une_entree`, que `juger` lui passe (R-708 ; superviseur
    # R-759 du 28-10-2026). Sans elle, il refuse plutôt que de garder une seconde mécanique.
    if entree is None or admis is None:
        raise ValueError("etalon_hasard : il faut la mécanique de la stratégie (entree) et sa règle d'achat (admis), "
                         "passées par le juge des stratégies — l'étalon ne recopie pas la mécanique (R-708). Une étude "
                         "close qui l'appelle encore à l'ancienne se rejoue au commit de son gel (09e43c2, 812e705 : "
                         "voir la fiche ② de cette fonction)")
    # LE MODE « meme_type » EXIGE LE DÉCOUPAGE DU JOUR MÊME (A-1105, décision de Jean-Luc du 27-11-2026 à 22h15) : un
    # découpage daté après coup connaît l'avenir et comparerait la version à des jours où elle n'avait pas le droit de
    # jouer. Refus explicite plutôt qu'un tirage faux en silence.
    types_du_jour = None
    if mode == "meme_type":
        if decoupage is None or getattr(decoupage, "jour_meme", None) is not True \
                or not isinstance(getattr(decoupage, "types", None), dict):
            raise ValueError("etalon_hasard, mode « meme_type » : il faut un découpage MESURÉ LE JOUR MÊME "
                             "(MODULE_QUAND_JOUER.decoupage_par_defaut) ; reçu %r — un découpage fait après coup "
                             "est refusé (A-1105)" % (getattr(decoupage, "nom", decoupage),))
        types_du_jour = decoupage.types
    dispo = [v for v in univers if v in cours]
    if not dispo or not ops:
        return {"n_tirages": 0, "motif": "univers ou operations insuffisants"}
    # LES ACHATS QUE LA STRATÉGIE AURAIT PU FAIRE : une séance d'achat j permise (dans l'indice ce jour-là, quand la
    # lecture le demande), dont la veille — la séance du signal — tombe dans la période de la fiche, comme dans `jouer`.
    par_date, par_valeur, par_type = {}, {}, {}
    for v in dispo:
        s = cours[v]
        for j in range(1, len(s)):
            d_sig = s[j - 1]["date"]
            if periode and not (periode[0] <= d_sig <= periode[1]):
                continue
            if not admis(v, j):
                continue
            par_date.setdefault(d_sig, []).append((v, j))
            par_valeur.setdefault(v, []).append(j)
            if types_du_jour is not None:
                t = types_du_jour.get(d_sig)
                if t is not None and t != "INCONNU":
                    par_type.setdefault(t, []).append((v, j))
    taux, gains, joues = [], [], []
    non_termines_tires = 0
    sans_achat_termine = 0
    sans_actions_permises = 0
    motif = None
    if mode == "meme_type":
        # A-1471 (décision de Jean-Luc du 13-12-2026 à 12h51, « 1 ») : LE MOTIF DÉCALÉ remplace les deux voies d'avant
        # (un achat tiré par opération ; une journée tirée par date de signal, A-1380 ③). Chaque GRAPPE de la version
        # (opérations dont les détentions réelles se chevauchent ou se touchent) est décalée EN BLOC vers un départ du
        # type de marché de son PREMIER jour, ses actions PERMUTÉES. Raison mesurée : tirées jour par jour, des achats
        # de plusieurs jours de suite faisaient valider à tort 14,5 % à 22,5 % des stratégies sans talent au seuil de
        # 5 % (économètre du 13-12-2026) ; voir la fiche de `_tirer_le_motif_decale`.
        motif = _tirer_le_motif_decale(ops, cours, dispo, par_date, par_type, types_du_jour, entree, n_tirages, graine)
        taux, gains, joues = motif["taux"], motif["gains"], motif["joues"]
        non_termines_tires = motif["non_termines"]
        sans_achat_termine = motif["sans_achat_termine"]
        sans_actions_permises = motif["sans_actions_permises"]
    r = random.Random(graine)
    for _ in range(n_tirages if mode != "meme_type" else 0):
        g = n = 0
        somme = 0.0
        for o in ops:
            if mode == "valeur":
                # mode « valeur » : la DATE réelle du signal est gardée, la VALEUR est tirée parmi les achats permis ce jour-là
                cands = par_date.get(o["date_signal"], [])
                if not cands:
                    continue
                v, j = cands[r.randrange(len(cands))]
            else:
                # mode « date » : la VALEUR réelle est gardée, la DATE est tirée parmi ses achats permis dans la période
                # (jusqu'au 28-10-2026, ce mode tirait aussi la valeur, contrairement à ce texte : superviseur R-759)
                v = o["valeur"]
                js = par_valeur.get(v, [])
                if not js:
                    continue
                j = js[r.randrange(len(js))]
            op = entree(v, j)
            if op is None:          # achat non permis, ou tombé sur la dernière séance sans seuil touché : non joué, et compté
                continue
            net = op["net"]
            n += 1
            g += 1 if net > 0 else 0
            somme += net
        if n:
            taux.append(100.0 * g / n)
            gains.append(somme)
            joues.append(n)
    en_plus = {}
    if types_du_jour is not None:
        # A-1117 (28-11-2026, application par le Chat de la règle de Jean-Luc d'A-1113) : une opération dont le jour est
        # typé « INCONNU » (pas de type mesurable le jour même : la première année) est EXCLUE du contrôle 2 et son nombre AFFICHÉ ; ses dates de signal sont
        # rendues (`signaux_sans_type`) pour que le contrôle retire ces opérations du gain comparé. Une opération
        # TYPÉE sans aucun achat tirable dans son type reste comptée à part (`operations_sans_achat_tirable`) : elle
        # rend le contrôle INCONNU (A-1117 ne vise que l'absence de type).
        # A-1118 (décision de Jean-Luc du 28-11-2026 à 15h48, « 1 ») DISTINGUE DEUX CAS : (a) le jour est DANS le
        # découpage mais typé « INCONNU » (première année des données, historique insuffisant) → exclu et affiché, comme
        # A-1117 ; (b) le jour MANQUE dans le découpage (le fichier de l'indice s'arrête avant) → rendu à part
        # (`signaux_absents_du_decoupage`) : `controle_2` rend alors le contrôle INCONNU, jamais une exclusion — exclure
        # un jour de la période jugée permettrait d'y cacher une perte (épreuve M1 de Cowork : −89 950 € passaient).
        par_op = {}
        sans_type, sans_achat, signaux_sans_type, signaux_absents = 0, 0, [], []
        for o in ops:
            t = types_du_jour.get(o["date_signal"])
            if t is None:
                signaux_absents.append(o["date_signal"])
            elif t == "INCONNU":
                sans_type += 1
                signaux_sans_type.append(o["date_signal"])
            elif not par_type.get(t):
                sans_achat += 1
            else:
                par_op[t] = par_op.get(t, 0) + 1
        en_plus = {"operations_par_type": par_op,
                   "achats_permis_par_type": {t: len(c) for t, c in sorted(par_type.items())},
                   "operations_sans_type": sans_type, "operations_sans_achat_tirable": sans_achat,
                   "signaux_sans_type": sorted(set(signaux_sans_type)),
                   "operations_absentes_du_decoupage": len(signaux_absents),
                   "signaux_absents_du_decoupage": sorted(set(signaux_absents)),
                   # W2bFIX-1 puis A-1128 : le nombre d'achats tirés NON TERMINÉS (encore ouverts au dernier jour),
                   # retirés et REMPLACÉS par un autre achat du même type (chacun une fois : reconnu, il n'est plus tiré)
                   "achats_tires_non_termines": non_termines_tires,
                   # A-1128, la borne : opérations (cumulées sur les tirages) dont le type n'avait plus aucun achat qui
                   # se termine ; `controle_2` rend INCONNU si ce nombre n'est pas nul
                   "operations_sans_achat_termine": sans_achat_termine,
                   # superviseur R-759 du 17-12-2026, A2 : les opérations (cumulées sur les tirages) dont la grappe n'a
                   # pas été placée faute d'actions permises ; `mesurer_le_hasard` rend INCONNU si ce nombre n'est pas
                   # nul — jamais de grappe retirée en silence. Le nom vit au contrat (R-708).
                   _contrat("CASE_SANS_ACTIONS_PERMISES"): sans_actions_permises,
                   # A-1471 : les opérations des grappes qui n'ont AUCUN départ possible (trop longues) ; `controle_2`
                   # rend INCONNU si ce nombre n'est pas nul — jamais « réussi »
                   "operations_sans_depart": motif["sans_depart"],
                   # A-1471 (Jean-Luc, 13-12-2026 à 14h24) : le nombre de placements distincts, en logarithme décimal
                   "placements_log10": motif["placements_log10"],
                   "grappes_du_motif": motif["grappes"],
                   "etendue_max_du_motif": motif["etendue_max"],
                   # A-1128, À MESURER : le nombre moyen d'opérations jouées par un tirage, que `controle_2` affiche à
                   # côté de celui de la version
                   "operations_moyennes_par_tirage": sum(joues) / len(joues) if joues else None}
    if not taux:
        if motif is not None and motif["sans_depart"]:
            # A-1471 : toutes les grappes sans départ — le rendu le DIT, avec les cases du mode, pour que
            # `mesurer_le_hasard` rende INCONNU avec la bonne raison (et pas « aucun tirage » sans cause)
            return {**en_plus, "n_tirages": 0, "motif": "aucun tirage exploitable : grappe(s) trop longue(s) (A-1471)",
                    "mode": mode}
        if motif is not None and motif["sans_actions_permises"]:
            # superviseur R-759 du 17-12-2026, A2 : toutes les grappes non placées faute d'actions permises — même
            # geste, pour que `mesurer_le_hasard` rende INCONNU avec cette raison-là
            return {**en_plus, "n_tirages": 0, "mode": mode,
                    "motif": "aucun tirage exploitable : grappe(s) non placée(s) faute d'actions permises (A-1471)"}
        return {"n_tirages": 0, "motif": "aucun tirage exploitable"}
    taux.sort()
    gains.sort()
    return {**en_plus, "mode": mode, "n_tirages": len(taux),
            "taux_median": round(taux[len(taux) // 2], 1),
            "taux_95pct": round(taux[int(0.95 * len(taux))], 1),
            "taux_max": round(taux[-1], 1),
            "gain_median": round(gains[len(gains) // 2], 0),
            "gain_95pct": round(gains[int(0.95 * len(gains))], 0),
            "gain_max": round(gains[-1], 0),
            "graine": graine,
            "operations_reelles": len(ops),
            "jouees_par_tirage_min": min(joues), "jouees_par_tirage_max": max(joues),
            # LA PART DE TIRAGES BATTUS se lit sur tous les gains, pas sur trois rangs (A-305 ⑤ ; R-505 ⑥ ;
            # `p_du_hasard`, 11-11-2026) : la liste triée des gains totaux de chaque tirage, en euros.
            "gains_des_tirages": list(gains)}


def duree_observee(o, serie, seances=None):
    """Rend la durée d'une opération réelle, en séances après l'achat, comptée comme le module des positions compte
    l'horizon.

    ① RÔLE — Mesurer « les durées réellement observées de la stratégie » (R-505 v2, « ce que le verdict affiche » ③,
      A-1081 ③), à UN endroit, pour la revente au hasard.
    ② CONTEXTE D'APPEL — `_etalon_revente`, une fois par opération réelle ; l'épreuve du lot A.
    ③ ENTRÉE — `o` : une opération (`date_entree`, `date_sortie`, textes AAAA-MM-JJ) · `serie` : la série de sa
      valeur (séances à clé `date`) · `seances` : le calendrier des séances (textes AAAA-MM-JJ triés), ou None.
    ④ CONDITIONS D'ENTRÉE — `date_entree` ≤ `date_sortie`.
    ⑤ SORTIE — UNE valeur : un entier ≥ 0 (0 = revendue le jour de l'achat), ou None si une date n'est ni au
      calendrier ni dans la série.
      [rend: 1]
    ⑥ TRAITEMENT — avec calendrier : le nombre de séances du calendrier STRICTEMENT après `date_entree` et jusqu'à
      `date_sortie` comprise (`bisect`) ; sans calendrier : l'écart des rangs des deux dates dans la série.
    ⑦ UNITÉ — Des séances de bourse.
    ⑧ POURQUOI — `MODULE_POSITIONS.vendre` compte l'échéance en séances DU CALENDRIER après l'achat (R-112, A-950) :
      une durée mesurée autrement serait rejouée à une autre date que celle observée (une séance sans cours pour la
      valeur décalerait tout). Sans calendrier, `vendre` compte en lignes : on mesure en lignes.
    ⑨ CE QUI CLOCHE — La durée d'une position NON TERMINÉE (fin des données) n'est pas une durée observée : c'est
      l'appelant qui l'écarte (`est_non_terminee`).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun appel ne boucle.
      [sort: non]
    """
    import bisect
    a, b = str(o.get("date_entree") or ""), str(o.get("date_sortie") or "")
    if not a or not b or b < a:
        return None
    if seances is not None:
        i, k = bisect.bisect_right(seances, a), bisect.bisect_right(seances, b)
        if a not in seances[max(i - 1, 0):i] or b not in seances[max(k - 1, 0):k]:
            return None
        return k - i
    dates = [s["date"] for s in serie]
    if a not in dates or b not in dates:
        return None
    return dates.index(b) - dates.index(a)


def _etalon_revente(ops, cours, n_tirages, graine, revendre, seances):
    """Rejoue les MÊMES ACHATS que la stratégie, chacun revendu à une durée tirée parmi ses durées observées.

    ① RÔLE — Le mode « revente » d'`etalon_hasard` : la REVENTE AU HASARD de R-505 v2 (« ce que le verdict affiche »
      ③ : « mêmes achats, revente à une durée tirée parmi les durées réellement observées de la stratégie », outil de
      compréhension du poids des sorties ; A-1081 ③, décision de Jean-Luc du 27-11-2026 à 16h40).
    ② CONTEXTE D'APPEL — `etalon_hasard(mode="revente")`, appelé par la porte du juge
      (`JUGER_UNE_FICHE._hasard`, MODES_DU_HASARD) ; l'épreuve du lot A.
    ③ ENTRÉE — `ops` : les opérations jugées (`valeur`, `date_entree`, `date_sortie`, `net`, `motif`) · `cours` :
      {valeur : série} · `n_tirages` : entier > 0 · `graine` : entier · `revendre` : `revendre(v, j, d)` rend
      l'opération d'un achat à l'ouverture de la séance `j` de `v` revendu à la clôture de la `d`-ième séance après
      l'achat, SANS objectif ni stop, ou None (la porte y passe `JUGE_DES_STRATEGIES.jouer_une_entree`, la seule
      mécanique) · `seances` : le calendrier, ou None.
    ④ CONDITIONS D'ENTRÉE — `revendre` appelable, sinon ValueError.
    ⑤ SORTIE — UNE valeur : un dictionnaire. Deux cases (`n_tirages` = 0, `motif`) si rien n'est tirable ; sinon les
      treize cases des modes « valeur » et « date » (mode, n_tirages, taux et gains médian / 95e / max, graine,
      operations_reelles, jouees_par_tirage_min et max, gains_des_tirages), plus `durees_observees` (liste triée, en
      séances), `operations_sans_achat_retrouve` (achat absent de la série), `durees_nulles_rejouees_a_zero`
      (tirages d'une durée 0, rejouée à 0 : vente à la clôture du jour d'achat, lot V) et
      `non_terminees_ecartees_des_durees`.
      [rend: 1]
    ⑥ TRAITEMENT — ① les durées observées : `duree_observee` de chaque opération TERMINÉE (`est_non_terminee`) ·
      ② le rang d'achat de chaque opération dans sa série (par `date_entree`) · ③ pour chaque tirage, chaque achat
      retrouvé reçoit une durée tirée (`random.Random(graine)`), 0 gardé (lot V) · ④ `revendre(v, j, d)`, mis en
      cache par (v, j, d) : la même revente rend toujours la même opération · ⑤ somme des `net`, gagnantes, jouées.
    ⑦ UNITÉ — Durées en séances ; gains en EUROS ; taux en POURCENTS.
    ⑧ POURQUOI — Tom Basso (rapporté par Van Tharp) et Katz et McCormick (« Testing Exit Strategies », 1998) :
      garder les entrées et changer la sortie isole le poids de la sortie. La revente passe par la mécanique de la
      stratégie (R-708 : aucune seconde mécanique de vente ici).
    ⑨ CE QUI CLOCHE — ① Une durée 0 (vente le jour de l'achat) est rejouée à 0 depuis le lot V (A-1081 ③ : « durées
      réellement observées ») : `jouer_une_entree` la passe à `vendre` en échéance DATÉE du jour d'achat ; comptée
      (`durees_nulles_rejouees_a_zero`). DÉLÉGUÉ — À REVOIR PAR JEAN-LUC (A-1160 ③). ② Les durées des positions
      NON TERMINÉES sont écartées du tirage (elles ne sont pas observées) ; leurs ACHATS sont rejoués.
    ⑩ EFFET — Exécute `revendre`.
    ⑪ TERMINAISON — Rend la main ; boucles bornées par n_tirages × opérations ; `revendre` rend la main (série finie).
      [sort: non]
    """
    if not callable(revendre):
        raise ValueError("etalon_hasard, mode « revente » : il faut `revendre(v, j, d)`, la mécanique de la stratégie "
                         "sans objectif ni stop (R-708)")
    durees, ecartees = [], 0
    achats, sans_achat = [], 0
    for o in ops:
        serie = cours.get(o.get("valeur"))
        if est_non_terminee(o):
            ecartees += 1
        elif serie is not None:
            d = duree_observee(o, serie, seances)
            if d is not None:
                durees.append(d)
        dates = [s["date"] for s in serie] if serie is not None else []
        if o.get("date_entree") in dates:
            achats.append((o["valeur"], dates.index(o["date_entree"])))
        else:
            sans_achat += 1
    if not durees or not achats:
        return {"n_tirages": 0, "motif": "aucune durée observée ou aucun achat retrouvé dans les séries"}
    durees.sort()
    r = random.Random(graine)
    cache = {}
    taux, gains, joues, nulles = [], [], [], 0
    for _ in range(n_tirages):
        g = n = 0
        somme = 0.0
        for v, j in achats:
            d = durees[r.randrange(len(durees))]
            if d == 0:
                nulles += 1      # rejouée à 0 : vendue à la clôture du jour d'achat (lot V, A-1081 ③)
            if (v, j, d) not in cache:
                cache[(v, j, d)] = revendre(v, j, d)
            op = cache[(v, j, d)]
            if op is None:
                continue
            n += 1
            g += 1 if op["net"] > 0 else 0
            somme += op["net"]
        if n:
            taux.append(100.0 * g / n)
            gains.append(somme)
            joues.append(n)
    if not taux:
        return {"n_tirages": 0, "motif": "aucun tirage exploitable"}
    taux.sort()
    gains.sort()
    return {"mode": "revente", "n_tirages": len(taux),
            "taux_median": round(taux[len(taux) // 2], 1), "taux_95pct": round(taux[int(0.95 * len(taux))], 1),
            "taux_max": round(taux[-1], 1),
            "gain_median": round(gains[len(gains) // 2], 0), "gain_95pct": round(gains[int(0.95 * len(gains))], 0),
            "gain_max": round(gains[-1], 0), "graine": graine, "operations_reelles": len(ops),
            "jouees_par_tirage_min": min(joues), "jouees_par_tirage_max": max(joues),
            "gains_des_tirages": list(gains), "durees_observees": durees,
            "operations_sans_achat_retrouve": sans_achat, "durees_nulles_rejouees_a_zero": nulles,
            "non_terminees_ecartees_des_durees": ecartees}


# ─────────────────────────────────────────────────────────────────────
# LA COURBE DE CAPITAL QUOTIDIENNE — et non par opération
# ─────────────────────────────────────────────────────────────────────

def courbe_quotidienne(ops):
    """Rend le gain cumule JOUR PAR JOUR, pas operation par operation.

    POURQUOI CETTE DISTINCTION EST EXIGEE PAR L'ETUDE 11 : la regularite du gain
    calculee sur les operations ignore les jours sans position. Une strategie qui
    gagne bien mais ne travaille qu'un jour sur dix parait bien plus reguliere
    qu'elle ne l'est.

    ① RÔLE — Mesurer la régularité d'une stratégie en comptant TOUS les jours,
      y compris ceux où elle ne fait rien. Calculée sur les seules opérations,
      la régularité ignore les jours sans position, et une stratégie qui ne
      travaille qu'un jour sur dix paraît bien plus régulière qu'elle ne l'est.
      La fonction reconstruit donc la suite des gains cumulés jour après jour,
      sans trou, du premier au dernier signal.
    ② CONTEXTE D'APPEL — AUCUN APPELANT. Recherche du nom `courbe_quotidienne`
      dans tous les fichiers `.py` de `programmes/` hors ce fichier, le
      19-09-2026 : zéro ligne. Elle n'est pas non plus dans `_calibrage`. Elle
      est écrite, elle n'est jamais exécutée, et le texte d'en-tête du fichier
      la compte pourtant parmi ce que le module apporte.
    ③ ENTRÉE — `ops` : la liste des opérations, dont les cases `date_signal` et
      `net` sont lues. Aucun autre paramètre.
    ④ CONDITIONS D'ENTRÉE — Chaque opération doit porter une date de signal
      écrite en année, mois puis jour séparés par des traits, faute de quoi la
      conversion en date tombe. Une liste vide est acceptée.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend DEUX formes
      différentes. Sur une liste vide, une seule case, un nombre de jours à
      zéro — mesuré le 19-09-2026. Sinon cinq cases : le nombre de jours, le
      gain final, le gain moyen par jour, une régularité, et la suite complète
      des gains cumulés. La régularité vaut `None` quand la suite ne varie pas.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre un nombre de jours à zéro si la liste est vide ·
      ② additionner les gains nets par date de signal · ③ prendre la première et
      la dernière de ces dates · ④ parcourir tous les jours de calendrier entre
      les deux, ajouter le gain du jour au cumul et noter le cumul · ⑤ calculer
      les variations d'un jour au suivant · ⑥ rendre le nombre de jours, le
      cumul final, la variation moyenne, et le rapport de cette moyenne à
      l'écart type des variations multiplié par la racine de 252.
    ⑦ UNITÉ — Les gains et la suite sont en EUROS. Le nombre de jours est un
      nombre de JOURS DE CALENDRIER, week-ends et jours fériés compris. La
      régularité n'a pas d'unité : c'est un rapport, ramené à l'année.
    ⑧ POURQUOI — Le parcours se fait jour après jour et non d'un signal au
      suivant, parce que c'est exactement ce que la mesure sert à corriger : un
      jour sans position est un jour à variation nulle, et il doit peser dans
      l'écart type. Sauter les jours vides reviendrait à ne mesurer que les
      jours travaillés, c'est-à-dire à refaire le calcul par opération que
      cette fonction remplace.
    ⑨ CE QUI CLOCHE —
      ① La mise à l'échelle annuelle emploie la racine de 252, qui est le nombre
      de SÉANCES de bourse dans une année, sur une suite qui compte des JOURS DE
      CALENDRIER. Mesuré le 19-09-2026 sur deux opérations, l'une au 05-01 et
      l'autre au 05-03 : la fonction rend 60 jours — ce qui est bien le nombre
      de jours de calendrier entre les deux dates, bornes comprises — et une
      régularité de 2,08. Avec la racine de 365, qui correspond à l'unité
      réellement employée, la même suite donnerait 2,50. Le chiffre rendu est
      donc 20 % trop bas, et son nom ne dit pas lequel des deux il est. Un
      chiffre ne s'emploie qu'avec ce qu'il mesure.
      ② Le gain entier d'une opération est porté au jour du SIGNAL, alors que la
      position est tenue jusqu'à l'horizon. Vérifié le 19-09-2026 : la seule
      case de date lue dans cette fonction est `date_signal`, et aucune case de
      date de sortie n'y apparaît. Une opération ouverte le 5 janvier et fermée
      le 2 février fait donc un saut de tout son gain au 5 janvier et rien
      ensuite. La suite rendue n'est pas la courbe de capital d'un compte : c'est
      la suite des gains rangés à la date d'entrée.
      ③ Aucun contrôle de calibrage ne la couvre, et personne ne l'appelle. Les
      deux faits se renforcent : un défaut introduit ici ne serait vu par rien.
      ④ La suite complète des gains cumulés est rendue avec le reste. Sur deux
      ans de données, cela fait environ 730 nombres dans un dictionnaire dont
      les autres cases en portent quatre. Un appelant qui afficherait le
      dictionnaire entier noierait les quatre mesures.
    ⑩ EFFET — Aucun sur les données reçues : elle lit. Aucun fichier, aucun
      réseau, rien d'affiché. Elle construit en mémoire une suite d'un nombre
      par jour de calendrier de la période.
    ⑪ TERMINAISON — Rend la main dans le cas normal. PEUT LEVER sur une date de
      signal mal formée, la conversion en date tombant alors, et l'erreur
      remonterait telle quelle à l'appelant — qui n'existe pas aujourd'hui.
      Aucun de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      la courbe de capital : la valeur qu'aurait eue le portefeuille à la fin de chaque séance de bourse, positions ouvertes comprises
      la régularité : le rapport du gain moyen à sa dispersion, ramené à
        l'année ; plus il est grand, moins le gain dépend de quelques jours
      une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a
        lieu à l'ouverture de la séance suivante
      l'horizon : le nombre de séances pendant lesquelles une position est tenue
        si ni l'objectif de gain ni la perte acceptée ne sont atteints
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      l'ÉTUDE 11 : l'étude datée du projet qui fixe la méthode de jugement des
        stratégies
    
      la racine : le dossier reçu sur la ligne de commande, celui dont on classe les fichiers — en général un clone du dépôt.
      un saut : l'ouverture d'une séance au-delà du seuil de sortie, de sorte que la sortie ne se fait pas au prix prévu mais au prix d'ouverture
      un signal : le repérage, sur la dernière séance connue, d'une configuration de cours qui déclenche une simulation d'achat.
      une stratégie : une règle qui dit QUOI acheter, avec son objectif de gain, sa perte acceptée et son horizon
"""
    if not ops:
        return {"n_jours": 0}
    par_jour = defaultdict(float)
    for o in ops:
        par_jour[o["date_signal"]] += o["net"]
    jours = sorted(par_jour)
    from datetime import date, timedelta
    d0 = date(*(int(x) for x in jours[0].split("-")))
    d1 = date(*(int(x) for x in jours[-1].split("-")))
    serie, cum = [], 0.0
    d = d0
    while d <= d1:
        cum += par_jour.get(d.isoformat(), 0.0)
        serie.append(cum)
        d += timedelta(days=1)
    var = [serie[i] - serie[i - 1] for i in range(1, len(serie))]
    ec = statistics.pstdev(var) if len(var) > 1 else 0.0
    moy = sum(var) / len(var) if var else 0.0
    return {"n_jours": len(serie),
            "gain_final": round(serie[-1], 2),
            "gain_moyen_par_jour": round(moy, 2),
            "regularite": round(moy / ec * (252 ** 0.5), 2) if ec else None,
            "serie": serie}


def plus_longue_serie_de_pertes(ops):
    """La plus longue suite d'operations perdantes, dans l'ordre du temps.

    ① RÔLE — Dire combien d'opérations perdantes se sont enchaînées sans
      interruption, au pire moment de la période. C'est le chiffre qui dit ce
      qu'il faudrait supporter pour tenir la stratégie : une stratégie gagnante
      sur deux ans peut avoir aligné huit pertes de suite, et personne ne le
      voit dans un gain total.
    ② CONTEXTE D'APPEL — Deux appelants. ① `programmes/JUGE_DES_STRATEGIES.py`, à la
      main, une fois par stratégie jugée, affiché sous l'intitulé « PIRE SERIE ».
      ② `_calibrage`, une fois, sur une suite fabriquée de sept opérations dont
      on sait que la plus longue série vaut 3.
    ③ ENTRÉE — `ops` : la liste des opérations, dont les cases `date_signal` et
      `net` sont lues. Aucun autre paramètre. Les deux appelants passent la
      liste entière.
    ④ CONDITIONS D'ENTRÉE — Chaque opération doit porter une date de signal et
      un gain net. Une liste vide est acceptée.
    ⑤ SORTIE — UNE valeur : un entier, le nombre d'opérations perdantes
      consécutives de la plus longue série. Zéro sur une liste vide, et zéro
      aussi si aucune opération n'est perdante.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre zéro si la liste est vide · ② ranger les opérations
      par date de signal croissante · ③ les parcourir en tenant deux compteurs,
      la série en cours et la plus longue vue · ④ allonger la série en cours à
      chaque gain net négatif ou nul, et la remettre à zéro dès qu'un gain est
      positif · ⑤ rendre la plus longue vue.
    ⑦ UNITÉ — Un NOMBRE D'OPÉRATIONS consécutives. Ni des jours, ni des séances.
    ⑧ POURQUOI — Le tri par date est indispensable et il est fait ici plutôt que
      laissé à l'appelant : la notion même de série n'a de sens que dans l'ordre
      du temps, et une liste d'opérations peut arriver dans n'importe quel
      ordre selon la façon dont elle a été construite.
      Une opération dont le gain net est exactement nul est comptée comme
      perdante, ce qui est le choix prudent : après frais, une opération qui ne
      rapporte rien a coûté quelque chose.
    ⑨ CE QUI CLOCHE —
      ① Le tri se fait sur la date d'ENTRÉE alors que les séries se vivent dans
      l'ordre des SORTIES. Deux opérations ouvertes le même jour, ou ouvertes
      dans un ordre et fermées dans l'autre, sont comptées dans l'ordre des
      entrées. Le système ne tient qu'une position à la fois par stratégie, donc
      le cas ne se produit pas aujourd'hui, mais rien dans cette fonction ne
      l'empêche.
      ② Deux opérations portant la même date de signal sont rangées dans un
      ordre que rien ne fixe. Le tri employé conserve l'ordre d'arrivée à
      égalité de date, ce qui rend le résultat dépendant de la façon dont la
      liste a été construite plutôt que des faits.
      ③ Le chiffre rendu ne dit ni QUAND la série a eu lieu, ni combien elle a
      coûté. Une série de huit pertes au tout début de la période et la même à
      la fin ne se distinguent pas, alors qu'elles ne veulent pas dire la même
      chose sur une stratégie qu'on envisage de faire vivre.
    ⑩ EFFET — Aucun : elle lit. Aucun fichier, aucun réseau, rien d'affiché.
      Elle construit une copie triée de la liste reçue, sans modifier
      l'originale.
    ⑪ TERMINAISON — Rend toujours la main. Elle lèverait sur une opération sans
      date de signal ou sans gain net, cas qu'aucun appelant ne produit. Aucun
      de ses appels ne se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      une série de pertes : une suite d'opérations perdantes qui se succèdent
        sans qu'aucune gagnante vienne l'interrompre
      le signal : le jour où la stratégie dit d'acheter ; l'achat lui-même a
        lieu à l'ouverture de la séance suivante
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
    
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    if not ops:
        return 0
    suite = max_suite = 0
    for o in sorted(ops, key=lambda x: x["date_signal"]):
        if o["net"] <= 0:
            suite += 1
            max_suite = max(max_suite, suite)
        else:
            suite = 0
    return max_suite


# ─────────────────────────────────────────────────────────────────────
# LE GLISSEMENT — mesurable depuis les motifs de sortie
# ─────────────────────────────────────────────────────────────────────

def glissement(ops):
    """Compte les sorties sur saut et ce qu'elles pesent.

    L'ETUDE 11 declarait cette mesure ABSENTE — « la sortie s'execute exactement
    au prix theorique, ce qui n'existe pas dans la vraie vie ». Elle devient
    gratuite depuis que les sorties viennent du module des positions, qui nomme
    les sauts (A-289, A-290).

    ① RÔLE — Dire quelle part des sorties ne s'est PAS faite au prix prévu,
      parce que le marché a ouvert au-delà du seuil. Une mesure qui suppose que
      la sortie s'exécute exactement au prix théorique décrit un monde qui
      n'existe pas. Le module des positions nomme déjà ces sorties : cette
      fonction les compte.
    ② CONTEXTE D'APPEL — Un seul appelant, `_calibrage`, une fois, sur trois
      opérations fabriquées dont on sait que deux sont des sauts. AUCUN APPELANT
      EN PRODUCTION : recherche du nom `glissement` dans tous les fichiers `.py`
      de `programmes/` hors ce fichier, le 19-09-2026, zéro ligne. Le juge des stratégies
      affiche bien un compte de sorties sur saut, mais il le calcule
      lui-même au lieu d'appeler cette fonction.
    ③ ENTRÉE — `ops` : la liste des opérations, dont seule la case `motif` est
      lue — le motif étant le nom que le module des positions donne à la sortie.
      Aucun autre paramètre.
    ④ CONDITIONS D'ENTRÉE — Aucune : une opération sans case `motif` est traitée
      comme n'ayant pas sauté, la lecture étant prudente. Une liste vide est
      acceptée.
    ⑤ SORTIE — UNE valeur : un dictionnaire, et il prend DEUX formes
      différentes. Sur une liste vide, une seule case, l'effectif à zéro —
      mesuré le 19-09-2026. Sinon cinq cases : le nombre d'opérations, le nombre
      de sorties sur saut, leur part en pourcents arrondie au dixième, et le
      détail des sauts à la hausse et à la baisse.
      [rend: 1]
    ⑥ TRAITEMENT — ① rendre l'effectif à zéro si la liste est vide · ② retenir
      les opérations dont le motif de sortie se termine par la marque de saut ·
      ③ séparer les sauts à la hausse des sauts à la baisse · ④ rendre les
      comptes et la part.
    ⑦ UNITÉ — Les effectifs sont des NOMBRES D'OPÉRATIONS. La part est un
      POURCENTAGE entre 0 et 100.
    ⑧ POURQUOI — La mesure est devenue possible sans effort le jour où les
      sorties ont cessé d'être calculées par chaque module de signal pour venir
      d'un seul endroit, le module des positions, qui nomme le cas où le marché
      ouvre au-delà du seuil. Ce déplacement est consigné au BACKLOG sous les
      actions A-289 et A-290 : deux mécaniques de sortie coexistaient, l'une
      sortait au prix théorique et l'autre au prix réellement disponible, et
      l'écart mesuré le 26-08-2026 valait 19 opérations sur 100 et plus de
      12 501 € sur un étalon, soit 11,2 %.
    ⑨ CE QUI CLOCHE —
      ① La fonction épelle des noms de motif au lieu de porter sur une
      propriété. Elle retient les motifs qui se terminent par la marque de saut,
      puis compare à deux noms écrits en toutes lettres pour trier hausse et
      baisse. Le critère qui tranche tient en une question : si je renomme un
      motif dans le module des positions, mon contrôle change-t-il d'avis ? Ici
      oui, et rien ici ne le signalerait — le compte tomberait simplement à
      zéro.
      ② Le titre annonce « et ce qu'elles pesent », et le poids n'est pas
      calculé. Aucune case rendue ne porte d'euros : la fonction rend des
      comptes et une part, jamais le coût des sauts. Le chiffre qui manque est
      précisément celui qui a justifié la mesure, les 12 501 € d'écart mesurés
      le 26-08-2026.
      ③ La forme courte du dictionnaire porte la case `n` quand la forme longue
      porte `n_operations`. Un appelant qui lirait `n_operations` sans
      précaution tomberait sur une liste vide.
      ④ Personne ne l'appelle, et le juge des stratégies calcule le même compte de son
      côté. Deux implémentations d'une même chose divergent toujours (R-708) :
      celle du juge des stratégies est affichée dans les rapports, celle-ci ne l'est jamais, et
      rien ne garantit qu'elles comptent la même chose.
    ⑩ EFFET — Aucun : elle lit. Aucun fichier, aucun réseau, rien d'affiché,
      aucune donnée modifiée.
    ⑪ TERMINAISON — Rend toujours la main. Elle ne lève pas : la lecture du
      motif est prudente et retombe sur un texte vide. Aucun de ses appels ne
      se termine.
      [sort: non]
    ⑫ DÉFINITIONS
      un saut : l'ouverture d'une séance au-delà du seuil de sortie, de sorte
        que la sortie ne se fait pas au prix prévu mais au prix d'ouverture
      le glissement : l'écart entre le prix de sortie prévu et le prix
        réellement obtenu
      le motif de sortie : le nom que le module des positions donne à la raison
        pour laquelle une position s'est fermée
      une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
      le juge des stratégies : `programmes/JUGE_DES_STRATEGIES.py`, le programme qui rejoue une stratégie sur l'historique des cours et rend la liste de ses opérations
      le BACKLOG : `BACKLOG_DECISIONS.md`, le tableau daté des décisions et des
        actions du projet, où chaque ligne porte un identifiant en `A-`
      l'ÉTUDE 11 : l'étude datée du projet qui fixe la méthode de jugement des
        stratégies
    
      PRODUCTION : l etat d une strategie dont le seuil d operations est atteint et les resultats conformes, donc exploitee.
      une valeur : une entreprise cotée du CAC 40, telle qu'elle est nommée dans les fichiers du projet
"""
    if not ops:
        return {"n": 0}
    sauts = [o for o in ops if o.get("motif", "").endswith("_GAP")]
    h = [o for o in sauts if o["motif"] == "TP_GAP"]
    b = [o for o in sauts if o["motif"] == "SL_GAP"]
    return {"n_operations": len(ops), "n_sauts": len(sauts),
            "part_pct": round(100 * len(sauts) / len(ops), 1),
            "sauts_hausse": len(h), "sauts_baisse": len(b)}


# ─────────────────────────────────────────────────────────────────────
# LA GRILLE DE VALIDATION — R-505 (plan V7, bloc 5a, agent B, Mer 11-11-2026 ; reprise de 03h00 sur l'avis du
# superviseur R-759 « À REPRENDRE EN PROPRIÉTÉ » : verdict par INCLUSION, une seule garde d'entrée, rôles lus par la
# grille et jamais chez l'appelant, domaines des seuils, NaN refusés)
# Elle LIT ses seuils et les rôles discutés dans la table « LES SEUILS DE CETTE LOI » de R-505, au REGISTRE ; aucun
# seuil n'est écrit ici. Le juge des stratégies (propriétaire : agent A) l'appelle ; elle ne lit aucun fichier.
# ─────────────────────────────────────────────────────────────────────

# LES CLÉS QUE LA GRILLE LIT DANS LA TABLE DE R-505, avec le DOMAINE de chaque nombre. Une clé absente, illisible ou
# hors de son domaine rend le contrôle qui la lit INCONNU, jamais une valeur par défaut (grille, règle commune (b) :
# « un contrôle non calculable est INCONNU et empêche la validation », DÉL-D26). « proba » = dans ]0, 1] ; « positif » =
# strictement > 0 ; « entier » = entier ≥ 1 ; « rôle » = exactement « condition » ou « affichage ». Les six dernières
# n'existent pas au REGISTRE le 11-11-2026 à 03h : elles sont demandées à l'agent A, qui écrit le REGISTRE mercredi.
DOMAINES_DES_CLES_DE_LA_TABLE = {
    "seuil_de_preuve": "proba",          # ⑤ : « 0,05 ÷ k » au 11-11 (n°42)
    "seuil_du_hasard": "proba",          # ⑥ : « 0,05 ÷ k » (décision de Jean-Luc du 31-10-2026 à 19h46, n°42)
    # « plancher_observations » (④, « 30 », n°81, DÉL-D35) N'EST PLUS LU depuis le 14-11-2026 : le minimum est calculé
    # pour chaque stratégie (A-782, `minimum_d_observations`) ; la ligne reste au REGISTRE tant que Jean-Luc n'a pas
    # inscrit le texte proposé dans echanges/A_RELIRE.md.
    "kelly_minimum": "positif",          # ⑨ : « 0,05 » (n°88)
    "epoque_perdante": "proba",          # ⑦ : « 0,05 » (n°58) — lu par l'appelant pour `controle_des_epoques`
    "taux_face_au_point_mort": "rôle",   # ancien C7 (Q-G3 ; n°352 : condition) — À ÉCRIRE PAR A
    "borne_basse_du_gain": "rôle",       # ancien C8 (Q-G3 ; n°352 : condition) — À ÉCRIRE PAR A
    "gain_un_jeton": "rôle",             # Q-G2 (en attendant : affichage) — À ÉCRIRE PAR A
    "creux_un_jeton": "rôle",            # Q-G2 (en attendant : affichage) — À ÉCRIRE PAR A
    "refutation_borne_haute": "proba",   # RÉFUTÉE : DÉL-D40 (« 95 % » → 0,05) ; lue au fichier des seuils en attente (M1FUS10, B1)
    "embargo_sans_duree": "texte",       # embargo d'une stratégie sans durée (« non tranché » ⑤) — À ÉCRIRE PAR A
    "surapprentissage_maximum": "proba", # ⑧ : « 0,30 » (n°109 ; FIGÉ par A-1157, Jean-Luc 02-12-2026 17h20)
    "sharpe_degonfle_risque_maximum": "proba",  # étape 5, contrôle 1 de R-505 v2 : « 0,05 », sans ÷ k (A-1095 corrigée le 27-11 à 21h19)
    "ressemblance_correlation_minimum": "proba",    # étape 6 ⑤ de R-505 v2 : « 0,5 » (A-791 ; lot W2c)
    "ressemblance_chevauchement_minimum": "proba",  # étape 6 ⑤ de R-505 v2 : « 0,5 » (A-791 ; lot W2c)
    "voisins": "texte",                  # ⑩ : « 26 voisins à ±10 %, tous gagnants » (DÉL-D13, DÉL-D36)
    "frais_doubles": "texte",            # ⑩ : « courtage et taxe × 2, gain > 0 » (DÉL-D13, DÉL-D36)
}

# LA RÉFÉRENCE DE STRICTESSE DE CHAQUE SEUIL (superviseur R-759, 3e saisine, N-D) : un seuil lu à la table n'est accepté
# que s'il est AU MOINS AUSSI STRICT que cette référence ; sinon le contrôle est INCONNU. Chaque référence est la valeur
# qu'une DÉCISION DE JEAN-LUC a fixée (sa source à côté). « ÷ k » se calcule avec le k du jugement.
# ⚠ Le contrat (gelé) ne porte pas ces références : elles sont ici en attendant que le Chat les y porte (note de B).
# Elles RÉPÈTENT volontairement la décision que la table porte aussi : une référence qui se lirait dans la table qu'elle
# contrôle ne contrôlerait rien (une table retouchée se validerait elle-même).
# LE SEUIL DU HASARD est 0,05 ÷ k, k compté sur TOUT le registre des stratégies : décisions de Jean-Luc du 31-10-2026 à
# 19h46 (n°42 : « on valide si le gain frais payés bat zéro ET l'achat au hasard au seuil 0,05 ÷ k ») et à 16h05 (n°26,
# rapportée par R-505 : « seuil sur tout le registre »). Le 0,00135 (choix n°352 du Chat, jamais accepté par Jean-Luc) est RETIRÉ ; écrit à
# la table, il est refusé dès que k > 37 (0,05 ÷ 38 = 0,001316 < 0,00135), donc toujours aujourd'hui (k = 68 ou 69).
REFERENCES_DE_STRICTESSE = {
    "seuil_de_preuve": ("<=", "0,05 ÷ k", "n°42"),
    "seuil_du_hasard": ("<=", "0,05 ÷ k", "n°42"),
    "kelly_minimum": (">=", "0,05", "n°88"),
    "epoque_perdante": (">=", "0,05", "n°58"),
    "surapprentissage_maximum": ("<=", "0,30", "A-1157"),   # Jean-Luc 02-12-2026 17h20, « figé le 0,30 » (n°109)
    # contrôle 1 de R-505 v2 (Sharpe dégonflé, N = k) : 0,05 SANS division par k — le Sharpe dégonflé compte déjà les
    # k essais ; diviser encore par k les compterait deux fois (A-1095, correction du 27-11-2026 à 21h19)
    "sharpe_degonfle_risque_maximum": ("<=", "0,05", "A-1095"),
    "refutation_borne_haute": ("<=", "0,05", "DÉL-D40"),
    "embargo_sans_duree": (">=", "21", "A-305 ②"),
}

# LES RÉFÉRENCES DES DEUX DRAPEAUX DE R-505 ⑩ (relecteur du tour 3, D4 : « 1 voisin à ±10 %, tous gagnants » avec un
# voisin validait). Leurs cases sont du texte : elles se lisent par `_voisins_exiges` et `_frais_exiges`, et chaque
# nombre lu est confronté ici. Source : DÉL-D36, un CHOIX DÉLÉGUÉ AU CHAT (« les 26 voisins à ±10 % de chaque réglage
# doivent tous gagner ; le gain doit survivre au courtage et à la taxe multipliés par deux »), pas une décision de
# Jean-Luc : la référence est la valeur écrite au REGISTRE le 04-11-2026. Plus de voisins, un écart plus large, un
# multiplicateur plus grand sont plus stricts.
REFERENCES_DES_DRAPEAUX = {
    "voisins_nombre": (">=", "26", "DÉL-D36"),
    "voisins_ecart_pct": (">=", "10", "DÉL-D36"),
    "frais_multiplicateur": (">=", "2", "DÉL-D36"),
}

# LES MESURES QUE LA GRILLE ATTEND, PAR CONTRÔLE MESURÉ HORS D'ELLE (simplification 1 du superviseur : la grille ne
# reçoit JAMAIS d'état, seulement des mesures, et calcule l'état). Pour les clés que le contrat déclare
# (DETAILS_DES_CONTROLES : époques, surapprentissage, Sharpe dégonflé, Kelly), les champs sont LUS au contrat ; pour les
# quatre autres, le contrat n'a rien : PROPOSITION DE B, à porter au contrat par le Chat (note de B).
MESURES_PROPOSEES_HORS_CONTRAT = {
    "voisins": ["n_voisins", "n_voisins_gagnants", "ecart_pct"],
    "frais_doubles": ["gain_moyen_frais_doubles_eur", "multiplicateur_des_frais"],
    "gain_un_jeton": ["gain_un_jeton_eur"],
    "creux_un_jeton": ["creux_un_jeton_eur"],
}
CLES_DE_LA_TABLE_LUES_PAR_LA_GRILLE = tuple(DOMAINES_DES_CLES_DE_LA_TABLE)

# LE RÔLE DES CONTRÔLES ① À ⑩ : des CONDITIONS, par la loi elle-même (R-505, « CE QUE FAIT LE JUGE, DANS L'ORDRE » ①
# à ⑩, chacun « exiger » ou « lever un drapeau qui arrête » ; DÉL-D40 : « tous les contrôles ① à ⑨ passés, aucun
# INCONNU, aucun drapeau levé »). Les quatre autres contrôles du contrat (Q-G2, Q-G3) ont leur rôle à la table.
# Le rôle n'est JAMAIS pris chez l'appelant : un `role` écrit dans les époques ou dans une mesure externe est ignoré.
ROLE_DONNE_PAR_LA_LOI = {cle: "CONDITION" for cle in (
    "declaration", "annees_d_examen", "regard_unique", "observations_independantes", "gain_bat_zero",
    "bat_le_hasard", "types_ou_elle_joue", "epoques", "surapprentissage", "sharpe_degonfle", "kelly", "voisins",
    "frais_doubles")}
# LES AFFICHAGES DE R-505 v2 (lot GRILLE du plan R505, 28-11-2026) — ils sont calculés et montrés, ils ne décident pas :
# · `taux_face_au_point_mort` : ancien C7, « AFFICHÉ DANS LE VERDICT […] MAIS N'EST PAS UNE CONDITION DE VALIDATION »
#   (affichage ④ ; Jean-Luc, 27-11-2026 à 16h59, « 1 », A-1084) ;
# · `borne_basse_du_gain` : ancien C8, le pire cas en argent, « c'est un affichage, il ne décide rien » (affichage ⑤ ;
#   Jean-Luc, 27-11-2026 à 17h01, A-1085).
# (`voisins` et `frais_doubles`, retirés par la loi v2 — A-1066, A-1068 —, passent en AFFICHAGE en cas 2 seulement, par
# RETIRES_EN_CAS_2 du lot I1FIX3 ci-dessous ; leur sort en cas 1 est une décision pour Jean-Luc, note d'I1FIX3.)
# Avant ce lot, ces deux-là avaient leur rôle « à lire à la table », que le REGISTRE (version 1) ne porte pas :
# rôle inconnu, donc INCONNU et CONDITION — aucune stratégie ne pouvait être validée.
ROLE_DONNE_PAR_LA_LOI.update({cle: "AFFICHAGE" for cle in ("taux_face_au_point_mort", "borne_basse_du_gain")})
# LES CONTRÔLES QUI NE FONT PLUS PARTIE DU VERDICT (lot GRILLE, 28-11-2026) : calculés s'ils sont mesurés, AFFICHÉS, et
# SANS_OBJET quand ils ne le sont pas — jamais un INCONNU qui retiendrait « Validée ». Raison, par clé (le texte voyage
# dans la case `raison`) : le verdict exige « tous les contrôles de l'étape 5 passés, aucun INCONNU » (R-505 v2, LES
# QUATRE VERDICTS, A-1074) ; ces deux-là ne sont pas de l'étape 5 (le frais doublés, retiré, vit dans RETIRES_EN_CAS_2).
HORS_DU_VERDICT = {
    "gain_un_jeton": "le jeu en un jeton décide la MISE EN DIRECT, sur les parcours (étape 6 ; A-1092) ; le verdict "
                     "n'attend pas l'étape 6 (Jean-Luc, 28-11-2026 à 12h25, A-1114)",
    "creux_un_jeton": "le creux en un jeton décide la MISE EN DIRECT (étape 6 ②, creux_maximum_direct ; A-796, A-1092) ; "
                      "le verdict n'attend pas l'étape 6 (Jean-Luc, 28-11-2026 à 12h25, A-1114)",
}
ROLE_DONNE_PAR_LA_LOI.update({cle: "AFFICHAGE" for cle in HORS_DU_VERDICT})
ROLE_LU_A_LA_TABLE = ()
# LES SEULS CONTRÔLES QUI PEUVENT ÊTRE SANS OBJET, et quand : la grille le décide elle-même (R-505 ⑧, cas 1).
SANS_OBJET_EN_CAS_1 = ("surapprentissage", "sharpe_degonfle")
# LES CONTRÔLES QUI PASSENT EN AFFICHAGE EN CAS 2 (R-505 version 2, étape 5, contrôle 1 ; décision de Jean-Luc du
# 27-11-2026 à 19h00, « OK pour le 1 » à « Garder pour l'instant un seul calcul, le B », BACKLOG A-1095) : en cas 2,
# « la stratégie gagne » se calcule par le SHARPE DÉGONFLÉ SEUL, N = k, au seuil 0,05 SANS ÷ k (contrôle `sharpe_degonfle`,
# clé `sharpe_degonfle_risque_maximum` ; A-1095, correction du 27-11-2026 à 21h19) ; le
# calcul « gain > 0 à 0,05 ÷ k » (`gain_bat_zero`, `probabilite_que_le_gain_soit_du_hasard`) est GARDÉ, calculé et
# affiché, pour que le banc (A-1094) compare les deux — il ne décide plus. Raison de la loi : « deux tests pour une
# question, c'est une chance de plus de rejeter une bonne stratégie par malchance » (A-1081, A-1094). En cas 1 (stratégie
# figée), la loi v2 ne change rien (« LES DEUX CAS — inchangés ») : `gain_bat_zero` y reste une CONDITION.
# LE CONTRÔLE ④ (« ASSEZ DE DONNÉES ») PASSE LUI AUSSI EN AFFICHAGE EN CAS 2 (décision de Jean-Luc du 27-11-2026 à
# 22h04, « 1 », BACKLOG A-1103 : le contrôle « assez de données » est calculé et AFFICHÉ, il ne bloque plus ; « le
# minimum d'A-782 (14-11) ne décide plus »). Raison de la loi : quand le contrôle 1 passe, il y avait assez de données
# par définition ; quand il échoue, la fourchette du gain dit RÉFUTÉE ou NON TRANCHÉE (A-1074) ; un contrôle de plus pour
# la même question est une chance de plus de rejeter une bonne stratégie (A-1094). En cas 2, son ÉTAT ne dépend donc
# plus du minimum : PASSE dès que les observations sont mesurées, le minimum et sa comparaison restant AFFICHÉS dans le
# détail (`minimum_a_782`, `au_dessus_du_minimum`). En cas 1, la loi v2 ne change rien (« LES DEUX CAS » gardés) : il
# reste une CONDITION — lecture du lot W2bFIX, signalée dans sa note.
AFFICHAGE_EN_CAS_2 = ("gain_bat_zero", "observations_independantes")
# LES DRAPEAUX RETIRÉS PAR R-505 VERSION 2 (lot I1FIX3, 29-11-2026, défaut L4-3 de Cowork) : la loi, « CE QUI A ÉTÉ
# RETIRÉ, ET POURQUOI » et sa table de correspondance, « ⑩ drapeaux voisins et frais doublés (DÉL-D13, DÉL-D36) :
# retirés (A-1066, A-1068) ». A-1066 (Jean-Luc, 27-11-2026 à 13h25, « Au cas suivant ») : « la carte des voisins reste
# AFFICHÉE comme diagnostic, sans seuil couperet » ; A-1068 (Jean-Luc, 27-11-2026 à 13h33, « Très bien, oui, fait comme
# ça ») : le contrôle des frais doublés est « ABANDONNÉ et remplacé par une MESURE du GLISSEMENT […] ajoutée au calcul
# des gains ». En cas 2 (la loi v2), ces deux contrôles ne décident donc plus : leur état est SANS_OBJET, leur rôle
# AFFICHAGE, la mesure reçue reste dans le détail. Avant : ils restaient des CONDITIONS, et une stratégie bonne était
# refusée par un critère retiré (sans auteur à la porte : « MESURE MANQUANTE voisins »). En cas 1, inchangés : la loi
# v2 garde « LES DEUX CAS » sans dire si le retrait vaut aussi pour une stratégie figée (décision pour Jean-Luc, note).
RETIRES_EN_CAS_2 = ("voisins", "frais_doubles")
# LA PBO SANS OBJET QUAND TOUS LES RÉGLAGES SONT LA MÊME SÉRIE AU CENTIME (décision de Jean-Luc du 18-12-2026 à 20h21,
# « 1 », à la question : « Le contrôle de surapprentissage bloque toujours quand des réglages font exactement les mêmes
# achats. Avis de l'expert : réunir en un seul les réglages identiques au centime près, pour ce seul contrôle. C'est
# étroit : des réglages seulement voisins restent jugés sévèrement. 1. Oui, avis de l'expert. 2. Ne rien changer. »).
# Le mesureur (`JUGER_UNE_FICHE._surapprentissage`) réunit, AVANT la PBO seulement, les versions dont la série entière
# est identique au centime (le test unique `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.liens_par_gains_identiques`, A-1369
# précisée par A-1373 : deux versions ne comptent pour un essai que si leurs gains sont EXACTEMENT identiques) ; quand
# il ne reste qu'UN représentant, la PBO n'a rien à comparer (elle classe des versions entre elles ; 4 copies d'une
# même série donnaient une PBO de 1,0, MESURÉ le 18-12-2026, donc un blocage certain). Le contrôle est alors SANS_OBJET
# en AFFICHAGE, sur le modèle de RETIRES_EN_CAS_2 : il ne bloque pas et n'est pas compté comme manquant.
# EXCEPTION À R-505 ⑧, qui n'admet SANS_OBJET que pour une stratégie figée (cas 1, SANS_OBJET_EN_CAS_1) ; étroite :
# seule la mesure qui dit « un seul représentant » (`pbo_sans_objet_au_centime`) l'ouvre, jamais un rôle donné par
# l'appelant. HISTORIQUE : à 20h14, Jean-Luc avait répondu « 1 » à une première question qui disait à tort que le
# Sharpe dégonflé comptait déjà les réglages identiques comme un seul ; un agent a mesuré que c'est faux (ONC rend
# toujours au moins 2 groupes) : la décision de 20h14 est REMPLACÉE par celle de 20h21. Le N du Sharpe dégonflé ne
# change pas.
SANS_OBJET_EN_CAS_2_AU_CENTIME = ("surapprentissage",)

# LE MOTIF D'UNE NON TRANCHÉE, PAR CONTRÔLE QUI BLOQUE (R-505 ⑫, DÉL-D40 ; mots lus au contrat MOTIFS_DE_NON_TRANCHEE).
# Les anciens C7 et C8 n'ont pas de mot à eux au contrat gelé : ils portent « NE BAT PAS ZÉRO », le contrôle étant nommé
# dans `premier_controle_bloquant` ; un mot propre est demandé au Chat (note de B).
MOTIF_DU_CONTROLE_QUI_BLOQUE = {
    "annees_d_examen": "DONNÉES DE CHOIX",
    "regard_unique": "DONNÉES DE CHOIX",     # des années déjà regardées ne sont plus jamais vues (R-505, principe)
    "observations_independantes": "TROP PETIT",
    "gain_bat_zero": "NE BAT PAS ZÉRO",
    "bat_le_hasard": "NE BAT PAS LE HASARD",
    "types_ou_elle_joue": "ÉPOQUE PERDANTE",   # lot J : contrôle 3 du jour même ; le contrat n'a pas de mot plus proche
    "epoques": "ÉPOQUE PERDANTE",
    "surapprentissage": "TROP D'ESSAIS",
    "sharpe_degonfle": "TROP D'ESSAIS",
    "kelly": "KELLY",
    "voisins": "DRAPEAU",
    "frais_doubles": "DRAPEAU",
    "taux_face_au_point_mort": "NE BAT PAS ZÉRO",
    "borne_basse_du_gain": "NE BAT PAS ZÉRO",
    "gain_un_jeton": "NE BAT PAS ZÉRO",
    "creux_un_jeton": "MESURE MANQUANTE",
}


def _nombre_fini(x):
    """Dit si `x` est un nombre fini qui n'est pas un booléen.
    ① RÔLE — Le test de type de la garde d'entrée et des valeurs reçues.
    ② CONTEXTE D'APPEL — `_garde_d_entree`, `grille_de_validation`, `p_du_hasard`, `seuil_de_la_loi`.
    ③ ENTRÉE — `x` : n'importe quelle valeur.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un booléen.
      [rend: 1]
    ⑥ TRAITEMENT — entier ou flottant, pas booléen, et fini.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `nan >= x` vaut faux : un NaN abaissait p et favorisait le passage (superviseur, point 8).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import math
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def table_de_la_loi(texte_du_registre):
    """Lit la table « LES SEUILS DE CETTE LOI » de R-505 dans le texte du REGISTRE et la rend clé par clé.

    ① RÔLE — Donner à la grille de validation les seuils de la loi, là où ils vivent : R-743 ② (« le juge les lit ici »)
      et R-708 (un chiffre qui existe ailleurs ne se recopie pas). Aucun seuil de la grille n'est écrit dans ce module.
    ② CONTEXTE D'APPEL — Le juge des stratégies, une fois par jugement, avec le texte de `gouvernance/REGISTRE_REGLES.md`
      qu'il a lu ; l'épreuve `tests/EPREUVES_B_DU_BLOC_5A_Mer_11-11-2026.py`.
    ③ ENTRÉE — `texte_du_registre` : le texte entier du REGISTRE (une chaîne).
    ④ CONDITIONS D'ENTRÉE — Le texte porte la ligne « **LES SEUILS DE CETTE LOI** », suivie (après des lignes blanches
      seulement) de la table en Markdown dont chaque ligne commence par « | » et porte quatre cases : clé, valeur, sens,
      source.
    ⑤ SORTIE — UNE valeur : un dictionnaire {clé : {"valeur": texte, "sens": texte, "source": texte}}. Exemple réel au
      11-11-2026 : table["plancher_observations"]["valeur"] == "30".
      [rend: 1]
    ⑥ TRAITEMENT — ① trouver la ligne du titre · ② lire les lignes suivantes qui commencent par « | », jusqu'à la
      première qui n'en commence pas ; un texte entre le titre et la table est refusé · ③ sauter l'en-tête (« clé ») et
      la ligne de séparation · ④ ranger chaque ligne sous sa clé.
    ⑦ UNITÉ — Des textes ; aucun nombre n'est converti ici (voir `seuil_de_la_loi`).
    ⑧ POURQUOI — Le juge appliquait des seuils écrits dans son code (« 5 opérations », « 21 séances » : ⑨ ⑤ de l'en-tête
      de ce module) ; une loi dont les seuils changent sans que le code change exige que le code les lise.
    ⑨ CE QUI CLOCHE — ① Le titre est cherché par son texte exact : renommé, la table devient introuvable (la fonction
      lève, elle ne rend pas une table vide). ② Une case qui contient « | » couperait la ligne : aucune ne le fait au
      11-11-2026.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (titre absent, table vide, clé écrite deux fois, ligne qui n'a pas
      quatre cases, texte entre le titre et la table).
      [sort: non]
    """
    lignes = texte_du_registre.splitlines()
    debut = None
    for i, l in enumerate(lignes):
        if "**LES SEUILS DE CETTE LOI**" in l:
            debut = i
            break
    if debut is None:
        raise ValueError("table de la loi introuvable : la ligne « **LES SEUILS DE CETTE LOI** » manque au REGISTRE")
    table, vue = {}, False
    for l in lignes[debut + 1:]:
        s = l.strip()
        if not s.startswith("|"):
            if vue:
                break                      # la table est finie
            if s:
                raise ValueError("table de la loi : texte entre le titre et la table : « %s »" % s[:80])
            continue                       # ligne blanche avant la table
        vue = True
        cases = [c.strip() for c in s.strip("|").split("|")]
        if len(cases) != 4:
            raise ValueError("table de la loi : ligne à %d case(s), il en faut 4 : « %s »" % (len(cases), s))
        if cases[0] in ("clé", "cle") or set(cases[0]) <= set("-: "):
            continue
        if cases[0] in table:
            raise ValueError("table de la loi : la clé « %s » est écrite deux fois" % cases[0])
        table[cases[0]] = {"valeur": cases[1], "sens": cases[2], "source": cases[3]}
    if not table:
        raise ValueError("table de la loi : aucune ligne lue sous le titre")
    return table


# LE CHEMIN DU REGISTRE DES RÈGLES, UNE FOIS (réunion 3, exigence 4 ; R-708) : lu par la porte du juge
# (JUGER_UNE_FICHE.REGISTRE_DES_REGLES) et par `table_de_la_loi_et_des_seuils_en_attente`.
REGISTRE_DES_REGLES = "gouvernance/REGISTRE_REGLES.md"


def table_de_la_loi_et_des_seuils_en_attente(racine):
    """Rend la table de la loi telle que la porte du juge la compose : le REGISTRE, puis les seuils en attente par-dessus.

    ① RÔLE — Donner à la moulinette (étape 4, ligne E4-3) LE MÊME seuil que la porte du juge (étape 5, contrôle 3).
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.seuil_du_type_perdant`, une fois par passage ; la porte du juge
      (`JUGER_UNE_FICHE`, ①ter), une fois par jugement (réunion 3).
    ③ ENTRÉE — `racine` : le dépôt.
    ④ CONDITIONS D'ENTRÉE — gouvernance/REGISTRE_REGLES.md existe (sinon OSError).
    ⑤ SORTIE — UNE valeur : {clé : case}, comme `table_de_la_loi`.
      [rend: 1]
    ⑥ TRAITEMENT — `table_de_la_loi` du REGISTRE, puis `table_des_seuils_en_attente` par-dessus (même ordre que
      `JUGER_UNE_FICHE.juger_une_fiche`, ①ter).
    ⑦ UNITÉ — Celle de chaque case.
    ⑧ POURQUOI — Un seuil lu deux fois de deux façons diverge (R-708).
    ⑨ CE QUI CLOCHE — Depuis la réunion 3 (exigence 4 du superviseur de la réunion 2), la porte du juge l'APPELLE
      (JUGER_UNE_FICHE ①ter) après sa propre vérification d'absence du REGISTRE : une seule composition (R-708) ; le
      chemin du REGISTRE vit une fois, REGISTRE_DES_REGLES de ce module.
    ⑩ EFFET — Lit deux fichiers.
    ⑪ TERMINAISON — Rend la main ou lève (OSError, ValueError de `table_de_la_loi`).
      [sort: non]
    """
    import os
    table = {}
    with open(os.path.join(racine, REGISTRE_DES_REGLES), encoding="utf-8") as f:
        table.update(table_de_la_loi(f.read()))
    table.update(table_des_seuils_en_attente(racine))
    return table


def seuil_de_la_loi(table, cle, k=None):
    """Rend le nombre que la table de la loi porte pour une clé, k appliqué s'il le faut, ou la raison qui l'empêche.

    ① RÔLE — Convertir une case de la table de R-505 en nombre, sans jamais inventer de valeur, et refuser un nombre
      hors du domaine que DOMAINES_DES_CLES_DE_LA_TABLE déclare pour la clé.
    ② CONTEXTE D'APPEL — `grille_de_validation`, une fois par seuil ; `embargo_de_la_strategie`.
    ③ ENTRÉE — `table` : le rendu de `table_de_la_loi` · `cle` : une clé de la table · `k` : le nombre d'essais (un
      entier ≥ 1, pas un booléen), ou autre chose s'il n'a pas pu se compter.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le nombre (ou None) et la raison (vide si le nombre est rendu). Exemple : sur la table du
      11-11-2026, ("seuil_de_preuve", k=69) → (0,000724…, "").
      [rend: 2]
    ⑥ TRAITEMENT — ① clé absente → None · ② lire un nombre décimal (virgule ou point), suivi ou non de « ÷ k » ; ou
      (lot I1FIX3) la forme de la table v2 : un nombre aux milliers séparés par une espace, suivi ou non de « ÷ k »,
      puis « ; » et une explication (« 1 000 000 ; au-delà, … ») ; toute autre écriture (« 0,05 / k », « 1/20 »,
      « 0,05 ÷ k, k d'A-1082 ») → None · ③ « ÷ k » sans k entier ≥ 1 → None · ④ vérifier le domaine :
      « proba » dans ]0, 1], « positif » > 0, « entier » entier ≥ 1 ; hors domaine → None · ⑤ vérifier la STRICTESSE :
      au moins aussi strict que REFERENCES_DE_STRICTESSE (un « <= » : le seuil lu ne dépasse pas la référence ; un
      « >= » : il ne lui est pas inférieur) ; moins strict → None.
    ⑦ UNITÉ — Celle de la case : une probabilité, un nombre d'observations, une fraction de capital, des séances.
    ⑧ POURQUOI — Les deux écritures d'un seuil se lisent : un nombre (« 0,30 ») ou un nombre divisé par k
      (« 0,05 ÷ k », le seuil du hasard et le seuil de preuve, décision de Jean-Luc du 31-10-2026 à 19h46, n°42). Le domaine seul ne suffisait pas : « 5 ÷ k » avec k = 69 vaut 0,072, une probabilité
      valable, et faisait valider (relecteur du tour 2, N-D). C'est la STRICTESSE qui l'attrape : 0,072 dépasse la
      référence 0,05 ÷ 69. Le domaine attrape encore un filet nul (« kelly_minimum 0 »).
    ⑨ CE QUI CLOCHE — Une case en prose (« calculé par programme ») rend None avec sa raison : c'est voulu.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import re
    if not isinstance(table, dict) or cle not in table:
        return None, "ligne « %s » absente de la table de R-505" % cle
    texte = table[cle].get("valeur", "") if isinstance(table[cle], dict) else ""
    m = re.match(r"^\s*(\d+(?:[.,]\d+)?)\s*(÷\s*k)?\s*$", texte or "")
    if not m:
        # (lot I1FIX3, 29-11-2026) LA FORME DE LA TABLE DE LA LOI V2 : un nombre, ses milliers séparés par une espace,
        # puis « ; » et une explication — « 1 000 000 ; au-delà, le contrôle 2 rend INCONNU et le dit (jamais
        # réussi) » (tirages_du_hasard_maximum, A-1133). Sans cette lecture, la ligne passée au REGISTRE à
        # l'installation serait illisible, et le contrôle 2 toujours INCONNU. Le « ; » est exigé : « 0,05 ÷ k, k
        # d'A-1082 » (une virgule) reste illisible, comme toute prose.
        m = re.match(r"^\s*(\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+(?:[.,]\d+)?)\s*(÷\s*k)?\s*;\s*\S", texte or "")
    if not m:
        return None, "la case « %s » de la table de R-505 n'est pas un nombre : « %s »" % (cle, texte)
    nombre = float(re.sub(r"[ \u00a0\u202f]", "", m.group(1)).replace(",", "."))
    if m.group(2):
        if isinstance(k, bool) or not isinstance(k, int) or k < 1:
            return None, "k inconnu (%r) : « %s » ne se calcule pas" % (k, texte)
        nombre = nombre / k
    domaine = DOMAINES_DES_CLES_DE_LA_TABLE.get(cle, "positif")
    dans = {"proba": 0.0 < nombre <= 1.0, "positif": nombre > 0.0,
            "entier": nombre >= 1.0 and nombre == int(nombre), "texte": nombre >= 1.0 and nombre == int(nombre)}
    if not dans.get(domaine, False):
        return None, "« %s » = %r hors de son domaine (%s)" % (cle, nombre, domaine)
    if cle in REFERENCES_DE_STRICTESSE:
        r = _au_moins_aussi_strict(cle, nombre, REFERENCES_DE_STRICTESSE[cle], k)
        if r:
            return None, r
    return nombre, ""


def _reference(texte, k):
    """Calcule une référence de strictesse écrite « 0,05 » ou « 0,05 ÷ k ».
    ① RÔLE — Donner le nombre auquel un seuil lu est comparé.
    ② CONTEXTE D'APPEL — `seuil_de_la_loi`.
    ③ ENTRÉE — `texte` : la référence · `k` : le nombre d'essais.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le nombre ou None, et la raison.
      [rend: 2]
    ⑥ TRAITEMENT — lire le nombre, diviser par k si « ÷ k » (k entier ≥ 1 non booléen, sinon None).
    ⑦ UNITÉ — celle du seuil.
    ⑧ POURQUOI — une seule écriture pour les références et la table.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    import re
    m = re.match(r"^\s*(\d+(?:[.,]\d+)?)\s*(÷\s*k)?\s*$", texte)
    nombre = float(m.group(1).replace(",", "."))
    if m.group(2):
        if isinstance(k, bool) or not isinstance(k, int) or k < 1:
            return None, "k inconnu"
        return nombre / k, ""
    return nombre, ""


def _module_du_sharpe_degonfle():
    """Charge `programmes/MODULE_SHARPE_DEGONFLE.py`, voisin de ce module, comme `_commun` charge COMMUN.
    ① RÔLE — Atteindre la formule du Sharpe dégonflé sans la recopier (R-708).
    ② CONTEXTE D'APPEL — `mesurer_le_sharpe_degonfle`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — MODULE_SHARPE_DEGONFLE.py dans le même dossier que ce module.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — ajouter le dossier de ce module au chemin d'import s'il manque, puis l'importer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le même chemin que `_commun` : un seul chargement, sous un seul nom.
    ⑨ CE QUI CLOCHE — modifie `sys.path` au premier appel.
    ⑩ EFFET — peut ajouter un dossier à `sys.path`.
    ⑪ TERMINAISON — Rend la main ; lève ImportError.
      [sort: non]"""
    import os
    import sys
    ici = os.path.dirname(os.path.abspath(__file__))
    if ici not in sys.path:
        sys.path.insert(0, ici)
    import MODULE_SHARPE_DEGONFLE
    return MODULE_SHARPE_DEGONFLE


def mesurer_le_sharpe_degonfle(rendements, k, sharpes_des_essais):
    """Rend la mesure `sharpe_degonfle` que la grille attend (contrôle 1 de l'étape 5 de R-505 v2), ou la raison.

    ① RÔLE — Le mesureur du contrôle 1 : la stratégie gagne, frais, taxe et glissement payés, au-dessus de zéro —
      CALCULÉ PAR LE SHARPE DÉGONFLÉ, UN SEUL CALCUL, « N vaut k » (R-505 v2, étape 5 ; décision de Jean-Luc du
      27-11-2026 à 19h00, A-1095). La grille compare ensuite 1 − Sharpe dégonflé au seuil 0,05, SANS division par k
      (clé `sharpe_degonfle_risque_maximum` ; A-1095, correction du 27-11-2026 à 21h19 : « contrôle 1 = Sharpe dégonflé
      avec k essais, au seuil 0,05, sans division par k ; le contrôle 2 (jour au hasard) garde 0,05 ÷ k »).
    ② CONTEXTE D'APPEL — Au 27-11-2026 : les épreuves `tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py`
      et le banc (A-1094). PAS ENCORE la porte du juge : le contrat `MESUREURS_DU_JUGE` attend un mesureur
      (racine, fiche, ops), et la série du compte au jour le jour (A-1071) que ce mesureur demande n'est pas fabriquée
      (lot W2b) ; voir ⑨.
    ③ ENTRÉE — `rendements` : le rendement QUOTIDIEN DU COMPTE de la version sur ses séances d'examen (A-1071), une
      FRACTION par séance · `k` : le nombre d'essais du juge (entier ≥ 1 ; A-774, A-772, A-1082) · `sharpes_des_essais` :
      les Sharpe PAR SÉANCE des essais comptés dans k, sur la même période (ignorés si k = 1).
    ④ CONDITIONS D'ENTRÉE — Celles de `MODULE_SHARPE_DEGONFLE.sharpe_degonfle_d_une_serie`.
    ⑤ SORTIE — DEUX valeurs : la mesure (un dictionnaire qui porte les champs du contrat DETAILS_DES_CONTROLES
      ["sharpe_degonfle"] — `sharpe_degonfle`, la probabilité NON ARRONDIE, et `nombre_d_essais` = k — plus le détail
      du calcul), ou None ; et la raison (vide si mesurée).
      [rend: 2]
    ⑥ TRAITEMENT — appeler `sharpe_degonfle_d_une_serie(rendements, k, sharpes_des_essais)` ; une ValueError ou une
      erreur numérique (ArithmeticError : débordement, division par zéro), ou une probabilité qui n'est pas un nombre
      fini entre 0 et 1, devient (None, sa raison) ; sinon recopier sa probabilité sous le nom du contrat.
    ⑦ UNITÉ — Probabilité : fraction entre 0 et 1 ; Sharpe : par séance.
    ⑧ POURQUOI — La grille ne reçoit jamais d'état, seulement des mesures (simplification 1 du superviseur R-759 du
      11-11-2026) : ce mesureur rend la mesure, la grille la compare au seuil qu'elle lit.
    ⑨ CE QUI CLOCHE — ① La série A-1071 n'existe pas : tant que W2b ne la fabrique pas, aucun appelant réel.
      ② Le Sharpe dégonflé est conçu pour « la meilleure parmi N » ; le juge l'applique à CHAQUE version envoyée
      (réserve de la loi, étape 5) ; lequel des deux calculs rejette le moins de bonnes stratégies se mesure au banc
      (A-1094). ③ Des rendements absurdes (au-delà de 1e154 par séance) débordent : rendus (None, raison), jamais un
      plantage (relecture V1 du lot L3, D7).
    ⑩ EFFET — Charge MODULE_SHARPE_DEGONFLE au premier appel.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    # NB2 (lot M1FUS10) : le post-traitement vit dans `_mesure_du_sharpe_degonfle`, une fois (R-708)
    return _mesure_du_sharpe_degonfle(
        lambda: _module_du_sharpe_degonfle().sharpe_degonfle_d_une_serie(rendements, k, sharpes_des_essais))


# CE QUE LA GRILLE CONFRONTE À k, PAR CONTRÔLE (défaut D2 du relecteur du tour 3 : une correction qui couvre moins
# d'essais que de stratégies jugées corrige moins que promis). Surapprentissage : le nombre d'essais de la mesure.
# Sharpe dégonflé : les VERSIONS COUVERTES par les groupes, parce que depuis A-1152 (Jean-Luc, 02-12-2026 à 13h43,
# « Oui, prends la façon publiée ») son nombre d'essais N est le NOMBRE DE GROUPES, plus petit que k par construction.
ESSAIS_CONFRONTES_A_K = {"surapprentissage": "nombre_d_essais", "sharpe_degonfle": "versions_couvertes"}


def mesurer_le_sharpe_degonfle_par_groupes(rendements, series_par_groupe, *, versions_envoyees, membres_sans_serie=None):
    """Rend la mesure `sharpe_degonfle` du contrôle 1 À LA FAÇON DES AUTEURS (A-1152), ou la raison.

    ① RÔLE — Le mesureur du contrôle 1 de l'étape 5 de R-505 v2 : la stratégie gagne plus que le meilleur des essais
      sans talent ne ferait par chance — calculé par le Sharpe dégonflé, N = le NOMBRE DE GROUPES de versions
      semblables (décision de Jean-Luc du 02-12-2026 à 13h43, A-1152, qui remplace « N = k » d'A-1137 ; R-505 v2,
      ligne `sharpe_degonfle_ecart_des_essais`) et V = 1/(T − 1), la variance du Sharpe sous le pur hasard (décision
      de Jean-Luc du 10-12-2026 à 20h32, A-1385, qui remplace « V sur les groupes » ; plus jamais INCONNU faute de
      deux Sharpe de groupe). La grille compare ensuite 1 − Sharpe dégonflé au seuil
      qu'elle LIT (clé `sharpe_degonfle_risque_maximum`, 0,05, SANS division par k ; A-1095 corrigée le 27-11-2026 à
      21h19 ; Bailey et López de Prado 2014 comparent la probabilité à 0,95).
    ② CONTEXTE D'APPEL — Le juge (pas encore : `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE["sharpe_degonfle"]` reste
      None tant que la série du compte au jour le jour, A-1071, n'existe pas) ; les épreuves
      tests/EPREUVES_DU_SHARPE_DEGONFLE_PAR_GROUPES_Mer_02-12-2026.py.
    ③ ENTRÉE — `rendements` : la série quotidienne du compte de la version jugée, une FRACTION par séance, sur les
      séances d'examen · `series_par_groupe` : les groupes de versions semblables envoyées au juge (formés par
      `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.grouper_les_versions_semblables`), chaque groupe étant la liste des séries
      de ses versions sur les MÊMES séances · `versions_envoyees` (nommé, obligatoire) : le nombre de versions envoyées
      au juge, celui sur lequel k est mesuré ; transmis tel quel au calcul, qui refuse des groupes qui ne les couvrent
      pas toutes (lot SHFIX, défaut SH-2).
      · `membres_sans_serie` (lot R3B, A-1239) : transmis tel quel (voir `MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes`).
    ④ CONDITIONS D'ENTRÉE — Celles de `MODULE_SHARPE_DEGONFLE.sharpe_degonfle_par_groupes`.
    ⑤ SORTIE — DEUX valeurs : la mesure (le dictionnaire de `sharpe_degonfle_par_groupes`, avec les champs du contrat
      DETAILS_DES_CONTROLES["sharpe_degonfle"] : `sharpe_degonfle`, la probabilité NON ARRONDIE ; `nombre_d_essais` =
      N = nombre de groupes ; `versions_couvertes`), ou None ; et la raison (vide si mesurée).
      [rend: 2]
    ⑥ TRAITEMENT — appeler `sharpe_degonfle_par_groupes` ; une ValueError ou une ArithmeticError, ou une probabilité
      hors de [0, 1] ou non finie, devient (None, sa raison) ; sinon recopier la probabilité sous le nom du contrat.
    ⑦ UNITÉ — Probabilité : fraction entre 0 et 1 ; Sharpe : par séance.
    ⑧ POURQUOI — Même forme que `mesurer_le_sharpe_degonfle` (la grille ne reçoit que des mesures) ; le calcul vit à
      UN seul endroit, `MODULE_SHARPE_DEGONFLE`, appelé aussi par le banc (R-708).
    ⑨ CE QUI CLOCHE — ① Voir ⑨ de `sharpe_degonfle_par_groupes` (sur le banc B1, un seul groupe par idée : N = 1, aucun
      dégonflage). ② `mesurer_le_sharpe_degonfle` (N = k) reste en place, appelée par MODULE_COURBE_DU_COMPTE et des
      épreuves ; elle ne porte pas `versions_couvertes` : sa mesure rend désormais le contrôle 1 INCONNU à la grille.
      La retirer ou la garder revient au relecteur et à Jean-Luc (R-751 ⑩ : rien ne se supprime sans accord).
    ⑩ EFFET — Charge MODULE_SHARPE_DEGONFLE au premier appel.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    # NB2 (lot M1FUS10) : le post-traitement vit dans `_mesure_du_sharpe_degonfle`, une fois (R-708)
    return _mesure_du_sharpe_degonfle(
        lambda: _module_du_sharpe_degonfle().sharpe_degonfle_par_groupes(rendements, series_par_groupe,
                                                                         versions_envoyees=versions_envoyees,
                                                                         membres_sans_serie=membres_sans_serie))


def _mesure_du_sharpe_degonfle(calcul):
    """Rend la mesure `sharpe_degonfle` à partir d'un calcul du module du Sharpe dégonflé, ou la raison de son refus.

    ① RÔLE — Le post-traitement COMMUN des deux mesureurs du contrôle 1 (`mesurer_le_sharpe_degonfle`,
      `mesurer_le_sharpe_degonfle_par_groupes`), écrit une fois : exigence NB2 du superviseur R-759 du 03-12-2026
      (R-708 : deux implémentations d'une même chose divergent toujours ; les deux copies rendaient introuvables les
      sabotages S16, S22 et S23 de l'épreuve du Sharpe dégonflé, présents deux fois depuis 868eab81e).
    ② CONTEXTE D'APPEL — Les deux mesureurs, une fois par mesure.
    ③ ENTRÉE — `calcul` : une fonction sans argument qui rend le dictionnaire du module (clé `probabilite`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le dictionnaire du module augmenté de `sharpe_degonfle` (la probabilité), et "" ; ou
      None et la raison.
      [rend: 2]
    ⑥ TRAITEMENT — ① appeler `calcul` ; ValueError ou ArithmeticError → (None, raison) · ② la probabilité doit être un
      flottant fini dans [0, 1], jamais un booléen · ③ copier le dictionnaire et y poser `sharpe_degonfle`.
    ⑦ UNITÉ — Une probabilité.
    ⑧ POURQUOI — Un débordement (rendements au-delà de 1e154) ou une probabilité absurde ne doit jamais devenir un chiffre
      (relecture V1 du lot L3, D7).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `calcul` (charge MODULE_SHARPE_DEGONFLE au premier appel).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import math
    try:
        r = calcul()
    except (ValueError, ArithmeticError) as e:
        return None, "Sharpe dégonflé non calculable : %s: %s" % (type(e).__name__, e)
    p = r.get("probabilite")
    if isinstance(p, bool) or not isinstance(p, float) or not math.isfinite(p) or not 0.0 <= p <= 1.0:
        return None, "Sharpe dégonflé non calculable : probabilité %r hors de [0, 1] ou non finie" % (p,)
    m = dict(r)
    m["sharpe_degonfle"] = r["probabilite"]
    return m, ""


def table_des_seuils_en_attente(racine):
    """Rend, au format de `table_de_la_loi`, les seuils de R-505 v2 que le REGISTRE ne porte pas encore.

    ① RÔLE — Lire à UN seul endroit (R-708 : deux écritures d'une même chose divergent toujours) les seuils de R-505 v2
      que le REGISTRE ne porte pas encore, dont celui de la PBO, FIGÉ à 0,30 (décision de Jean-Luc du 02-12-2026 à
      17h20, « Ok pour le 1, figé le 0,30 », A-1157, qui remplace le départ 0,05 d'A-1093 du 27-11-2026 à 18h53),
      tant que R-505 v2 n'est pas installée au REGISTRE (étape I1 du plan R505). La porte du juge RECOUVRE la table du
      REGISTRE (version 1, n°109) par celle-ci. La VALEUR vit dans le fichier, jamais ici.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.juger_une_fiche`, juste après `table_de_la_loi` ; les épreuves.
    ③ ENTRÉE — `racine` : la racine du dépôt (les DONNÉES viennent de la racine).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {clé : {"valeur", "sens", "source"}} pour CHAQUE clé de
      `CONTRATS_DES_FICHIERS.CLES_DES_SEUILS_EN_ATTENTE`. Fichier absent ou illisible, clé absente, en double ou
      inconnue du contrat : CHAQUE clé porte la valeur « ILLISIBLE » et la raison dans « sens » — `seuil_de_la_loi` la
      refuse alors (« n'est pas un nombre ») et le contrôle est INCONNU, jamais l'ancien 0,30.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire `CONTRATS_DES_FICHIERS.SEUILS_EN_ATTENTE_DU_REGISTRE` sous la racine · ② sauter les lignes
      vides et celles qui commencent par « # » · ③ en-tête = `SEUIL_EN_ATTENTE` exactement · ④ une ligne par clé
      déclarée, aucune autre.
    ⑦ UNITÉ — Des textes (la conversion est celle de `seuil_de_la_loi`).
    ⑧ POURQUOI — Consigne du mandat L3 (27-11-2026) : « lu à UN seul endroit […] lis-le d'un fichier de données unique
      que tu déclares au contrat, jamais en dur dans le code ». Une lecture qui échoue ne rend JAMAIS une table vide :
      le 0,30 du REGISTRE reprendrait la main en silence.
    ⑨ CE QUI CLOCHE — À l'installation de R-505 v2 (I1), la ligne passe au REGISTRE ; ce fichier doit alors être archivé
      et sa lecture retirée de la porte : sinon deux endroits (R-708).
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import csv
    import io
    import os
    import CONTRATS_DES_FICHIERS as CT
    cles = tuple(CT.CLES_DES_SEUILS_EN_ATTENTE)
    chemin = os.path.join(racine, CT.SEUILS_EN_ATTENTE_DU_REGISTRE)

    def illisible(raison):
        """Rend la table où chaque clé déclarée porte « ILLISIBLE » et la raison.
        ① RÔLE — La seule sortie d'échec de la lecture.
        ② CONTEXTE D'APPEL — `table_des_seuils_en_attente`, à chacun de ses refus.
        ③ ENTRÉE — `raison` : le texte du refus.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : la table, une ligne par clé déclarée, valeur « ILLISIBLE ».
          [rend: 1]
        ⑥ TRAITEMENT — une ligne par clé de `CLES_DES_SEUILS_EN_ATTENTE`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Une table vide laisserait le 0,30 du REGISTRE en place (⑧ de la fonction).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        return {c: {"valeur": "ILLISIBLE", "sens": raison, "source": CT.SEUILS_EN_ATTENTE_DU_REGISTRE} for c in cles}

    try:
        with open(chemin, encoding="utf-8", newline="") as f:
            texte = f.read()
    except (OSError, UnicodeDecodeError) as e:
        return illisible("seuils en attente illisibles (%s) : %s" % (type(e).__name__, chemin))
    lignes = [l for l in texte.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    rangs = list(csv.reader(io.StringIO("\n".join(lignes))))
    if not rangs or rangs[0] != list(CT.SEUIL_EN_ATTENTE):
        return illisible("en-tête %r, le contrat dit %r" % (rangs[0] if rangs else None, CT.SEUIL_EN_ATTENTE))
    table = {}
    for r in rangs[1:]:
        if len(r) != len(CT.SEUIL_EN_ATTENTE):
            return illisible("ligne à %d case(s) : %r" % (len(r), r))
        cle = r[0].strip()
        if cle not in cles:
            return illisible("clé %r inconnue du contrat CLES_DES_SEUILS_EN_ATTENTE" % cle)
        if cle in table:
            return illisible("clé %r écrite deux fois" % cle)
        table[cle] = {"valeur": r[1].strip(), "sens": r[2].strip(), "source": r[3].strip()}
    manque = [c for c in cles if c not in table]
    if manque:
        return illisible("clé(s) absente(s) : %s" % ", ".join(manque))
    return table


def role_du_controle(table, cle):
    """Rend le rôle d'un contrôle — CONDITION (il fait le verdict) ou AFFICHAGE (il est montré).

    ① RÔLE — Répondre aux questions Q-G2 et Q-G3 par une VALEUR lue à la table, jamais par le code ni par l'appelant
      (contrat du verdict, ROLES_D_UN_CONTROLE : « se répondent donc par une VALEUR que le juge lit »).
    ② CONTEXTE D'APPEL — `grille_de_validation`, pour chaque contrôle.
    ③ ENTRÉE — `table` : le rendu de `table_de_la_loi` · `cle` : la clé du contrôle.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : « CONDITION », « AFFICHAGE » ou None, et la raison (vide si un rôle est rendu).
      [rend: 2]
    ⑥ TRAITEMENT — ① contrôle ① à ⑩ → le rôle de la loi (ROLE_DONNE_PAR_LA_LOI) · ② contrôle de ROLE_LU_A_LA_TABLE :
      la case, en minuscules, sans espaces autour, vaut EXACTEMENT « condition » ou « affichage » ; toute autre écriture
      (« conditionnel à Q-G3 : affichage en attendant ») ou une ligne absente → None · ③ autre clé → None.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une lecture par début de mot faisait de « conditionnel … affichage en attendant » une CONDITION
      (sonde du relecteur, P18). Absente, une ligne ne reçoit plus de rôle « en attendant » : le plus strict prime.
    ⑨ CE QUI CLOCHE — « Condition (n°352) » est refusé aussi : la case porte le mot seul, la source va dans sa colonne.
      Depuis le lot GRILLE (28-11-2026), ROLE_LU_A_LA_TABLE est VIDE : les quatre clés qui y vivaient ont leur rôle dans
      la loi v2 (ROLE_DONNE_PAR_LA_LOI, HORS_DU_VERDICT) ; la lecture à la table reste pour une clé future.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if cle in ROLE_DONNE_PAR_LA_LOI:
        return ROLE_DONNE_PAR_LA_LOI[cle], ""
    if cle not in ROLE_LU_A_LA_TABLE:
        return None, "contrôle « %s » inconnu de la grille" % cle
    if isinstance(table, dict) and cle in table:
        v = str(table[cle].get("valeur", "")).strip().lower() if isinstance(table[cle], dict) else ""
        if v == "condition":
            return "CONDITION", ""
        if v == "affichage":
            return "AFFICHAGE", ""
        return None, "rôle illisible à la table de R-505 : « %s »" % table[cle]["valeur"]
    return None, "rôle de « %s » absent de la table de R-505 (Q-G2 / Q-G3 ; ligne à écrire)" % cle


def embargo_de_la_strategie(horizon, ops, seances, table):
    """Rend l'embargo à passer à `coupure_70_30` et `fenetres_glissantes` pour une stratégie SANS durée maximale.

    ① RÔLE — Donner la valeur que le contrat du lot 0 exige d'un appelant quand l'horizon est « aucune » : ces deux
      fonctions refusent HORIZON_AUCUNE sans embargo explicite (TypeError), parce qu'un embargo ne peut pas être plus
      court que la détention et que « aucune » n'en donne pas.
    ② CONTEXTE D'APPEL — Le juge des stratégies, avant la coupure et les fenêtres, quand `lire_horizon_ou_aucune` a
      rendu HORIZON_AUCUNE ; l'épreuve de B.
    ③ ENTRÉE — `horizon` : un entier > 0, None ou `COMMUN.HORIZON_AUCUNE` · `ops` : les opérations, avec `date_entree`
      et `date_sortie` · `seances` : le calendrier des séances de la période · `table` : le rendu de `table_de_la_loi`.
    ④ CONDITIONS D'ENTRÉE — Les dates des opérations s'écrivent comme celles du calendrier.
    ⑤ SORTIE — DEUX valeurs : l'embargo en séances (entier) ou None, et la raison. Pour un horizon qui n'est pas
      « aucune », (None, "") : la coupure garde sa propre règle.
      [rend: 2]
    ⑥ TRAITEMENT — ① horizon ≠ « aucune » → (None, "") · ② lire la case `embargo_sans_duree` : un entier ≥ 1 → ce
      nombre ; un texte qui contient « plus longue détention » → la plus longue détention observée, en séances du
      calendrier (rang de sortie − rang d'entrée), et si le texte porte « au moins N », le plus grand des deux ·
      ③ autre chose ou ligne absente → (None, raison) : l'appelant ne coupe pas (la coupure lèvera, c'est le contrat).
    ⑦ UNITÉ — Des SÉANCES de bourse.
    ⑧ POURQUOI — La valeur est à décider avec Jean-Luc (« non tranché » ⑤ de PROPRIETAIRES_DES_FICHIERS.md, « par
      exemple la plus longue détention observée ») : elle se lit, elle ne s'écrit pas ici.
    ⑨ CE QUI CLOCHE — ① La plus longue détention se mesure sur les opérations jugées : une opération future plus longue
      déborderait. ② Une date absente du calendrier fait rendre None.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import re
    if not _est_aucune(horizon):
        return None, ""
    if "embargo_sans_duree" not in table:
        return None, "ligne « embargo_sans_duree » absente de la table de R-505 : pas d'embargo pour « aucune »"
    texte = table["embargo_sans_duree"]["valeur"]
    nombre, _r = seuil_de_la_loi(table, "embargo_sans_duree")
    if nombre is not None:
        return int(nombre), ""
    if "plus longue détention" not in texte.lower():
        return None, "case « embargo_sans_duree » illisible : « %s »" % texte
    rang = {d: i for i, d in enumerate(sorted(seances))}
    if not ops:
        return None, "aucune opération : la plus longue détention ne se mesure pas"
    durees = []
    for o in ops:
        if o.get("date_entree") not in rang or o.get("date_sortie") not in rang:
            return None, "date d'entrée ou de sortie hors calendrier (%s → %s)" % (o.get("date_entree"),
                                                                                  o.get("date_sortie"))
        durees.append(rang[o["date_sortie"]] - rang[o["date_entree"]])
    m = re.search(r"au moins\s+(\d+)", texte.lower())
    return max([max(durees)] + ([int(m.group(1))] if m else [])), ""


def _est_aucune(horizon):
    """Dit si `horizon` est la valeur HORIZON_AUCUNE de COMMUN, par identité (jamais par son texte ni son type).
    ① RÔLE — La reconnaissance prescrite par le contrat du lot 0 (« horizon is HORIZON_AUCUNE »).
    ② CONTEXTE D'APPEL — `embargo_de_la_strategie`.
    ③ ENTRÉE — `horizon` : n'importe quelle valeur.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un booléen.
      [rend: 1]
    ⑥ TRAITEMENT — comparer par `is`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — le texte « aucune » écrit à la main ne doit pas passer.
    ⑨ CE QUI CLOCHE — une copie de l'objet (pickle) ne serait pas reconnue (⑨ de `_HorizonAucune`).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    return horizon is _commun().HORIZON_AUCUNE


def _commun():
    """Charge `programmes/COMMUN.py`, voisin de ce module, une seule fois.
    ① RÔLE — Atteindre HORIZON_AUCUNE et son mot sans les recopier.
    ② CONTEXTE D'APPEL — `_est_aucune`, `_contrat`.
    ③ ENTRÉE — —.
    ④ CONDITIONS D'ENTRÉE — COMMUN.py dans le même dossier que ce module.
    ⑤ SORTIE — UNE valeur : le module COMMUN.
      [rend: 1]
    ⑥ TRAITEMENT — ajouter le dossier de ce module au chemin
    d'import s'il manque, puis `import COMMUN` (le module déjà chargé est réutilisé par Python).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — le juge charge déjà COMMUN par ce nom : un second chargement sous un autre nom ferait
    deux HORIZON_AUCUNE, que `is` ne reconnaîtrait pas.
    ⑨ CE QUI CLOCHE — modifie `sys.path` au premier appel.
    ⑩ EFFET — peut ajouter un dossier à `sys.path`.
    ⑪ TERMINAISON — Rend la main ; lève ImportError.
      [sort: non]"""
    import os
    import sys
    ici = os.path.dirname(os.path.abspath(__file__))
    if ici not in sys.path:
        sys.path.insert(0, ici)
    import COMMUN
    return COMMUN


def p_du_hasard(net_strategie, hasard):
    """Rend la part des tirages au hasard qui font AU MOINS aussi bien que la stratégie — sa probabilité sous le hasard.

    ① RÔLE — Lire la comparaison au hasard en PROPORTION de tirages battus, jamais contre un maximum (A-305 ⑤, validé
      le 28-08-2026 ; R-505 ⑥).
    ② CONTEXTE D'APPEL — `grille_de_validation`, une fois par mode de l'étalon de hasard.
    ③ ENTRÉE — `net_strategie` : le gain net total de la stratégie, en euros · `hasard` : un rendu d'`etalon_hasard`
      qui porte `gains_des_tirages` (depuis le 11-11-2026).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : p (ou None), le nombre de tirages, la raison (vide si p est rendu).
      [rend: 3]
    ⑥ TRAITEMENT — ① refuser un gain de stratégie ou un gain de tirage qui n'est pas un nombre fini (NaN compris) ·
      ② p = (1 + nombre de tirages dont le gain ≥ celui de la stratégie) ÷ (1 + nombre de tirages).
    ⑦ UNITÉ — p est une probabilité ; les gains des EUROS.
    ⑧ POURQUOI — Le « + 1 » compte la stratégie parmi les tirages : un p ne vaut jamais zéro, et la plus petite valeur
      atteignable est 1 ÷ (tirages + 1). Un NaN rendait « g >= net » faux et abaissait p (superviseur, point 8).
    ⑨ CE QUI CLOCHE — Le tirage de l'étalon se fait sur toute la période, pas « dans la même année » (DÉL-D38) ; un
      tirage qui joue moins d'opérations que la stratégie a une somme plus petite, ce qui avantage la stratégie :
      écarts consignés dans la note de B, la mécanique du tirage est dans `etalon_hasard`.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not isinstance(hasard, dict) or not isinstance(hasard.get("gains_des_tirages"), list) \
            or not hasard["gains_des_tirages"]:
        motif = hasard.get("motif") if isinstance(hasard, dict) else None
        return None, 0, "étalon de hasard sans tirages (%s)" % (motif or "gains des tirages absents")
    gains = hasard["gains_des_tirages"]
    if not _nombre_fini(net_strategie) or not all(_nombre_fini(g) for g in gains):
        return None, len(gains), "gain non fini (NaN ou texte) dans la stratégie ou les tirages"
    au_moins = sum(1 for g in gains if g >= net_strategie)
    return (1 + au_moins) / (1 + len(gains)), len(gains), ""


def _controle(etat, valeur=None, seuil=None, raison="", role="CONDITION", detail=None):
    """Fabrique un contrôle au contrat CONTROLE_DU_VERDICT.
    ① RÔLE — Une seule forme de contrôle dans la grille.
    ② CONTEXTE D'APPEL — `grille_de_validation`, `_epoques_calculees`.
    ③ ENTRÉE — `etat`, `valeur`, `seuil`, `raison`, `role`, `detail` : les six champs du contrat.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — assembler.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — le rôle posé ici est provisoire : `grille_de_validation` le remplace par celui de la loi.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    return {"etat": etat, "valeur": valeur, "seuil": seuil, "raison": raison, "role": role, "detail": detail or {}}


def _controle_2():
    """Charge `programmes/MODULE_CONTROLE_2_DU_HASARD.py`, voisin de ce module, à la demande.

    ① RÔLE — Atteindre `controle_2`, la seule règle du contrôle 2 de l'étape 5, sans la recopier (R-708).
    ② CONTEXTE D'APPEL — `grille_de_validation`, au contrôle ⑥ « bat le hasard ».
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — MODULE_CONTROLE_2_DU_HASARD.py dans le même dossier que ce module.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — ajouter le dossier de ce module au chemin s'il n'y est pas, puis importer.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ce module importe MODULE_JUGEMENT : l'importer en tête ferait une boucle ; à la demande, elle n'existe
      pas (les deux modules sont alors chargés).
    ⑨ CE QUI CLOCHE — Le module chargé est celui du dossier de CE fichier : une copie sabotée l'est aussi (voulu).
    ⑩ EFFET — Modifie sys.path une fois ; charge un module.
    ⑪ TERMINAISON — Rend la main ; lève ImportError si le fichier manque.
      [sort: non]
    """
    import importlib
    import os
    import sys
    ici = os.path.dirname(os.path.abspath(__file__))
    if ici not in sys.path:
        sys.path.insert(0, ici)
    return importlib.import_module("MODULE_CONTROLE_2_DU_HASARD")


def est_non_terminee(o):
    """Dit si UNE opération est une position NON TERMINÉE (encore ouverte au dernier jour des données) — LA seule règle.

    ① RÔLE — L'endroit UNIQUE (R-708 : deux implémentations d'une même chose divergent toujours) où se reconnaît une
      position « NON TERMINÉE » (A-1100, A-1108) : avant la réunion I1 du 28-11-2026, trois façons coexistaient (motif
      seul ici ; motif ou sortie absente dans le parcours à un jeton et dans la purge ; HORIZON ou FIN_DES_DONNEES dans
      la plus longue opération du juge), contradiction C1 de la relecture neuve V2 (preuves/V2_RELU.md).
    ② CONTEXTE D'APPEL — `mettre_a_part_les_non_terminees` (donc la grille, la porte du juge `JUGER_UNE_FICHE` et la
      courbe du compte) ; la purge « sans délai » de `coupure_70_30` ; `JUGE_DES_STRATEGIES.resumer` ;
      `MODULE_PARCOURS_A_UN_JETON._non_terminee` (W2d).
    ③ ENTRÉE — `o` : une opération, un dictionnaire (cases `motif`, `date_sortie`).
    ④ CONDITIONS D'ENTRÉE — `o` porte une méthode `get` (dictionnaire).
    ⑤ SORTIE — UNE valeur : vrai si le motif de sortie est `COMMUN.MOTIF_FIN_DES_DONNEES` OU si la date de sortie est
      absente ou vide ; faux sinon.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire le motif, le comparer au motif de COMMUN (lu, pas recopié) · ② lire la date de sortie.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décisions de Jean-Luc A-1100 (27-11-2026 à 19h29 : « NON TERMINÉES », comptées à part, jamais
      inventées) et A-1154 (02-12-2026 à 16h04, « 1 », qui remplace A-1108 : comptées au dernier cours dans toutes les
      mesures, avec la marque « non terminée », affichées à part) : cette fonction ne dit plus que la MARQUE. Le critère le plus large des deux lots qui en avaient un (W2d, L1CORR2) est gardé :
      une opération sans date de sortie n'est pas terminée, quel que soit son motif.
    ⑨ CE QUI CLOCHE — ① Une version À DURÉE CHIFFRÉE forcée par la fin des données porte le motif HORIZON
      (MODULE_POSITIONS) : elle n'est PAS reconnue ici (aveu ⑨② du lot W2bFIX, à porter en Section 0 du BACKLOG). ② La
      plus longue opération du juge (`JUGE_DES_STRATEGIES`, mesure de la bande) écarte encore HORIZON et
      FIN_DES_DONNEES par sa propre règle : c'est une autre question (durée mesurable), laissée telle quelle.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return o.get("motif") == _commun().MOTIF_FIN_DES_DONNEES or not o.get("date_sortie")


def mettre_a_part_les_non_terminees(ops):
    """Rend TOUTES les opérations — les positions NON TERMINÉES comptées au dernier cours — et le relevé à part de celles-ci.

    ① RÔLE — L'endroit UNIQUE (R-708 : deux implémentations d'une même chose divergent toujours) où se fait la règle
      d'A-1154 : décision de Jean-Luc du 02-12-2026 à 16h04, « 1 » : « oui, il remplace le A 1108, compté au dernier
      cours partout, avec la marque non terminée » — une position encore ouverte au dernier jour des données est
      COMPTÉE comme vendue au dernier cours connu, frais de vente compris, dans TOUTES les mesures (gain jugé, taux de
      réussite, courbe du compte, creux, séries, Kelly, hasard) ; elle garde la marque « NON TERMINÉE » et reste
      AFFICHÉE à part : leur nombre et leur résultat au dernier cours. JUSQU'AU 02-12-2026 (A-1108, 27-11-2026 à 22h29,
      « 2 ») elle était EXCLUE de ces mesures ; le nom de la fonction est gardé pour ne pas toucher ses appelants.
    ② CONTEXTE D'APPEL — `grille_de_validation` (gain jugé, taux de réussite) ; `JUGER_UNE_FICHE.juger_une_fiche` avant
      le hasard, le point mort et les mesureurs (dont le Kelly) ; `MODULE_COURBE_DU_COMPTE.courbe_du_compte` (la courbe).
    ③ ENTRÉE — `ops` : une liste d'opérations, chacune un dictionnaire portant `motif` (motif de sortie) et `net` (gain
      net en euros, frais d'achat et de vente payés).
    ④ CONDITIONS D'ENTRÉE — `ops` itérable de dictionnaires ; une opération NON TERMINÉE doit porter un `net` fini, sinon
      ValueError (un résultat latent illisible ne s'affiche pas en silence). `ops` None ou vide : rendu vide.
    ⑤ SORTIE — DEUX valeurs : la liste de TOUTES les opérations, non terminées comprises (ordre gardé, mêmes objets,
      depuis A-1154 ; avant : les seules terminées) ; le dictionnaire d'affichage {`n` : nombre de positions non
      terminées, `resultat_latent_eur` : somme de leurs `net`, euros non arrondis, `role` : « AFFICHAGE »}.
      [rend: 2]
    ⑥ TRAITEMENT — ① reconnaître une position non terminée par `est_non_terminee` (la seule règle, réunion I1 du
      28-11-2026 : motif FIN_DES_DONNEES OU sortie absente) · ② exiger d'elle un `net` fini · ③ sommer leurs `net`
      pour l'affichage · ④ rendre la liste entière, inchangée.
    ⑦ UNITÉ — Nombre de positions ; euros.
    ⑧ POURQUOI — A-1154 (02-12-2026, 16h04) : le défaut A645-1 de la relecture de Cowork du 02-12-2026 — une version
      « sans stop » et « sans délai » ne réalise jamais de perte (elle ne vend qu'à son objectif) ; exclure ses positions
      restées ouvertes la faisait juger « réussite 100 %, creux nul ». Les logiciels de test professionnels ferment ou
      comptent les positions ouvertes en fin de test (RealTest « EndOfTestExits », NinjaTrader, AmiBroker ; vérification
      d'expert rapportée par le Chat). Le juge vend une telle position à la DERNIÈRE CLÔTURE CONNUE, sous le motif
      FIN_DES_DONNEES (`MODULE_POSITIONS`, décision de Jean-Luc du 12-11-2026 à 09h18) : son `net` est exactement
      « vendue au dernier cours connu, frais de vente compris ». Le relevé à part est TOUJOURS rendu, même à zéro.
    ⑨ CE QUI CLOCHE — ① La loi dit « NON TERMINÉES » ; le code n'a qu'un motif, FIN_DES_DONNEES : aucun motif « NON
      TERMINÉE » n'existe au 28-11-2026 (recherche dans programmes/). ② Une version À DURÉE CHIFFRÉE forcée par la fin des
      données porte le motif HORIZON (MODULE_POSITIONS, ⑨) : elle n'est pas reconnue ici, comme avant (A-1100 ne vise que
      les versions « sans délai »).
    ⑩ EFFET — Aucun : ne modifie ni la liste ni les opérations.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    import math
    toutes = list(ops or [])
    a_part = [o for o in toutes if est_non_terminee(o)]
    latent = 0.0
    for o in a_part:
        net = o.get("net")
        if isinstance(net, bool) or not isinstance(net, (int, float)) or not math.isfinite(net):
            raise ValueError("position non terminée au gain latent illisible : %r" % (net,))
        latent += net
    return toutes, {"n": len(a_part), "resultat_latent_eur": latent, "role": "AFFICHAGE"}


# LE GAIN JUGÉ, GLISSEMENT COMPRIS (lot V, 03-12-2026 ; A-1068 (c), décision de Jean-Luc du 27-11-2026 à 13h33, « Très
# bien, oui, fait comme ça » : « le coût mesuré est AJOUTÉ au calcul des gains de chaque stratégie »). Les deux noms
# vivent ICI une fois (R-708) : la case qui porte le gain glissement payé, écrite par
# `JUGE_DES_STRATEGIES.jouer_une_entree`, et la case où l'ancien `net` (frais et taxe seuls) reste lisible.
CLE_DU_GAIN_JUGE = "net_glissement_paye"
CLE_DU_GAIN_FRAIS_ET_TAXE_SEULS = "net_frais_et_taxe"


def operation_au_gain_juge(o, exiger=True):
    """Rend une COPIE de l'opération dont `net` est le gain jugé : frais, taxe ET glissement payés.

    ① RÔLE — LA seule définition du gain jugé ou trié (R-708 : deux implémentations d'une même chose divergent
      toujours) : R-505 v2 dit « GLISSEMENT compris (A-1068) » (étape 3), « gain positif, frais et glissement payés »
      (étape 4, condition 1) et « frais, taxe et glissement payés » (étape 5, contrôle 1).
    ② CONTEXTE D'APPEL — `operations_au_gain_juge` ; l'étalon de hasard de la porte du juge
      (`JUGER_UNE_FICHE._hasard`, une fois par achat tiré) ; le banc (`BANC_DES_STRATEGIES_SIMULEES`).
    ③ ENTRÉE — `o` : une opération de `JUGE_DES_STRATEGIES.jouer_une_entree` (cases `net`, `net_glissement_paye`), ou
      None (achat non joué) · `exiger` : vrai pour un appelant qui ne reçoit QUE des opérations du juge.
    ④ CONDITIONS D'ENTRÉE — Une opération SANS `net_glissement_paye`, ou dont cette case n'est pas un nombre fini :
      ValueError si `exiger` ; sinon aucune — la case absente laisse l'opération telle quelle (copiée, voir ⑨), une case
      illisible est recopiée dans `net`, où la garde de la grille (`_garde_d_entree`, « liste d'opérations au gain
      fini ») la refuse : le contrôle devient INCONNU, jamais jugé sur l'ancien `net`.
    ⑤ SORTIE — UNE valeur : None si `o` est None ; sinon un NOUVEAU dictionnaire, `net` = le gain glissement payé et
      `net_frais_et_taxe` = l'ancien `net` ; une opération DÉJÀ convertie (case `net_frais_et_taxe` présente) est
      recopiée sans changement — la fonction est idempotente ; une valeur qui n'est pas un dictionnaire est rendue
      telle quelle (la garde de la grille la refuse ensuite).
      [rend: 1]
    ⑥ TRAITEMENT — ① None, non-dictionnaire ou déjà convertie → rendre · ② case absente → ValueError ou copie telle
      quelle · ③ case non finie et `exiger` → ValueError · ④ copier, `net` remplacé, l'ancien gardé à côté.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — `net` reste, dans `jouer_une_entree`, le gain frais et taxe payés : les chiffres de référence figés
      (golden) sont pris sur lui et ne bougent pas (R-701 : une définition nouvelle est un étalon nouveau, pas une
      régression ; R-713 : l'ancien chiffre se garde). Remplacer `net` dans une COPIE fait que tous les lecteurs de
      `net` en aval (gain, réussite, hasard, époques, courbe du compte, RÉFUTÉE) jugent le même gain, sans toucher
      chacun d'eux — le geste que le banc faisait seul depuis le lot W2e (`dict(o, net=o["net_glissement_paye"])`).
    ⑨ CE QUI CLOCHE — ① Avec `exiger` faux, une opération sans la case est jugée sur son `net` tel quel : c'est le cas
      des opérations FABRIQUÉES des épreuves ; toute opération jouée par le juge porte la case (`jouer_une_entree`
      l'écrit toujours). ② Une opération gagnante d'un euro avant glissement peut devenir perdante : le taux de
      réussite jugé change aussi — c'est voulu (« gain jugé »).
    ⑩ EFFET — Aucun : l'opération reçue n'est pas modifiée.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    import math
    if o is None or not isinstance(o, dict) or CLE_DU_GAIN_FRAIS_ET_TAXE_SEULS in o:
        return dict(o) if isinstance(o, dict) else o
    if CLE_DU_GAIN_JUGE not in o:
        if exiger:
            raise ValueError("opération %s %s sans « %s » : le gain jugé (glissement compris, A-1068) n'est pas "
                             "calculable" % (o.get("valeur"), o.get("date_signal"), CLE_DU_GAIN_JUGE))
        return dict(o)
    g = o[CLE_DU_GAIN_JUGE]
    if exiger and (isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g)):
        raise ValueError("opération %s %s : « %s » illisible %r" % (o.get("valeur"), o.get("date_signal"),
                                                                    CLE_DU_GAIN_JUGE, g))
    return dict(o, net=g, **{CLE_DU_GAIN_FRAIS_ET_TAXE_SEULS: o.get("net")})


def operations_au_gain_juge(ops, exiger=True):
    """Rend la liste des opérations au gain jugé (`operation_au_gain_juge`, une par une), ordre gardé.

    ① RÔLE — Appliquer la seule définition du gain jugé à une liste.
    ② CONTEXTE D'APPEL — `grille_de_validation` (avant sa garde d'entrée, `exiger` VRAI depuis la réunion 3 : mode
      strict, un refus devient le rejet de l'entrée `ops`, jamais levé) ; la porte du juge
      (`JUGER_UNE_FICHE._operations_jugees`) ; le tri (`JOUER_LES_VERSIONS.partie_de_reglage`).
    ③ ENTRÉE — `ops` : une liste ou un tuple d'opérations, ou autre chose · `exiger` : voir `operation_au_gain_juge`.
    ④ CONDITIONS D'ENTRÉE — Celles de `operation_au_gain_juge`.
    ⑤ SORTIE — UNE valeur : une NOUVELLE liste ; `ops` qui n'est ni liste ni tuple est rendu tel quel (la garde de la
      grille le refuse ensuite).
      [rend: 1]
    ⑥ TRAITEMENT — une copie par opération.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Voir `operation_au_gain_juge`.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if not isinstance(ops, (list, tuple)):
        return ops
    return [operation_au_gain_juge(o, exiger) for o in ops]


def _garde_d_entree(cas, k, ops, point_mort_pct, declaration_manquants, seances_hors_examen, regards_anterieurs,
                    hasard, epoques_declarees, annees_d_examen, seances_d_examen, mesures_externes,
                    types_des_seances_d_examen=None, ou_la_version_joue=None):
    """LA SEULE GARDE D'ENTRÉE DE LA GRILLE : rend les entrées dont le type est strictement celui du contrat, et None
    à la place de toute autre, avec la raison par entrée.

    ① RÔLE — Faire qu'une entrée mal formée (« False » en texte, NaN, nombre négatif, dictionnaire au lieu d'une liste)
      ne soit jamais LUE comme une entrée valable : elle devient « absente », donc INCONNU, donc pas de validation
      (superviseur R-759, point 1 : « tests d'entrée stricts dans une seule garde, au bord de la grille »).
    ② CONTEXTE D'APPEL — `grille_de_validation`, une fois, avant tout calcul.
    ③ ENTRÉE — `cas`, `k`, `ops`, `point_mort_pct`, `declaration_manquants`, `seances_hors_examen`,
      `regards_anterieurs`, `hasard`, `epoques_declarees`, `annees_d_examen`, `seances_d_examen`, `mesures_externes`,
      `types_des_seances_d_examen`, `ou_la_version_joue` : les entrées de `grille_de_validation`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : un dictionnaire {nom d'entrée : valeur gardée ou None} et un dictionnaire {nom d'entrée :
      raison du rejet}.
      [rend: 2]
    ⑥ TRAITEMENT — `cas` dans CAS_DE_LA_LOI exactement · `k` entier ≥ 1 non booléen (sinon None) · `ops` liste non
      vide de dictionnaires dont `net` est un nombre fini · `point_mort_pct` nombre fini dans [0, 100] (des POURCENTS ;
      le nom porte l'unité) · `declaration_manquants` liste de textes · `seances_hors_examen` entier ≥ 0 non booléen ·
      `regards_anterieurs` liste de textes (les noms d'entrées rendus par
      `TENIR_LE_REGISTRE_DES_ESSAIS.regards_sur_les_annees`) · `hasard` liste non vide de dictionnaires ·
      `epoques_declarees` et `annees_d_examen` textes · `seances_d_examen` liste non vide de textes · `mesures_externes`
      dictionnaire de dictionnaires.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les sondes du relecteur : `regard_unique="False"` (texte lu d'un CSV) validait ; `seances_hors_examen`
      NaN ou −5 validait ; `hasard` en dictionnaire seul était parcouru clé par clé.
    ⑨ CE QUI CLOCHE — Le point mort en FRACTION (0,40, la valeur que rend aujourd'hui le juge de A) est dans [0, 100] :
      la garde ne peut pas deviner l'unité (superviseur, point 2 : deviner est une rustine) ; c'est le NOM qui la porte,
      et la conversion se fait au branchement (note de B).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    rejets = {}

    def garder(nom, valeur, ok, pourquoi):
        """Garde une entrée si `ok`, sinon la note.
        ① RÔLE — un pas de la garde.
        ② CONTEXTE D'APPEL — `_garde_d_entree`.
        ③ ENTRÉE — `nom`, `valeur`, `ok` : le test, `pourquoi` : la forme attendue.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : `valeur` ou None.
          [rend: 1]
        ⑥ TRAITEMENT — None reste None sans rejet ; sinon `ok` décide.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — une seule forme de refus.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — modifie `rejets`.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        if valeur is None:
            return None
        if ok:
            return valeur
        rejets[nom] = "entrée « %s » hors contrat (%s) : %r" % (nom, pourquoi, valeur if not isinstance(valeur, list)
                                                                 else "liste de %d" % len(valeur))
        return None

    entier = lambda x, mini: isinstance(x, int) and not isinstance(x, bool) and x >= mini
    textes = lambda x: isinstance(x, list) and all(isinstance(t, str) for t in x)
    g = {
        "cas": garder("cas", cas, isinstance(cas, str) and cas in _contrat("CAS_DE_LA_LOI"), "« 1 » ou « 2 »"),
        "k": garder("k", k, entier(k, 1), "entier ≥ 1") if k != "INCONNU" else None,
        "ops": garder("ops", ops, isinstance(ops, list) and len(ops) > 0
                      and all(isinstance(o, dict) and _nombre_fini(o.get("net")) for o in ops),
                      "liste d'opérations au gain fini"),
        "point_mort_pct": garder("point_mort_pct", point_mort_pct,
                                 _nombre_fini(point_mort_pct) and 0.0 <= point_mort_pct <= 100.0, "pourcent fini"),
        "declaration_manquants": garder("declaration_manquants", declaration_manquants, textes(declaration_manquants),
                                        "liste de champs"),
        "seances_hors_examen": garder("seances_hors_examen", seances_hors_examen, entier(seances_hors_examen, 0),
                                      "entier ≥ 0"),
        "regards_anterieurs": garder("regards_anterieurs", regards_anterieurs, textes(regards_anterieurs),
                                     "liste de noms d'entrées du registre des essais"),
        "hasard": garder("hasard", hasard, isinstance(hasard, list) and len(hasard) > 0
                         and all(isinstance(h, dict) for h in hasard), "liste de rendus d'etalon_hasard"),
        "epoques_declarees": garder("epoques_declarees", epoques_declarees, isinstance(epoques_declarees, str),
                                    "le champ « epoques » de la déclaration, un texte"),
        "annees_d_examen": garder("annees_d_examen", annees_d_examen, isinstance(annees_d_examen, str),
                                  "le champ « annees_d_examen » de la déclaration, un texte"),
        "seances_d_examen": garder("seances_d_examen", seances_d_examen, textes(seances_d_examen)
                                   and len(seances_d_examen) > 0, "liste des séances AAAA-MM-JJ des années d'examen"),
        "mesures_externes": garder("mesures_externes", mesures_externes, isinstance(mesures_externes, dict)
                                   and all(isinstance(v, dict) for v in mesures_externes.values()),
                                   "dictionnaire de contrôles"),
        # A-1197 (lot essai-m1-juge) : le type de chaque séance d'examen, lu par `lire_la_case_des_types_de_marche`
        "types_des_seances_d_examen": garder("types_des_seances_d_examen", types_des_seances_d_examen,
                                             isinstance(types_des_seances_d_examen, dict)
                                             and all(isinstance(a, str) and isinstance(b, str)
                                                     for a, b in types_des_seances_d_examen.items()),
                                             "dictionnaire {séance : type de marché}"),
        # lot J (03-12-2026, contrôle 3 du jour même, A-1105, A-1220) : le réglage et le découpage du jour même
        "ou_la_version_joue": garder("ou_la_version_joue", ou_la_version_joue,
                                    isinstance(ou_la_version_joue, dict)
                                    and isinstance(ou_la_version_joue.get("quand_jouer"), str)
                                    and ou_la_version_joue.get("jour_meme") is True
                                    and isinstance(ou_la_version_joue.get("types_du_jour_meme"), dict)
                                    and all(isinstance(a, str) and isinstance(b, str)
                                            for a, b in ou_la_version_joue["types_du_jour_meme"].items()),
                                    "{quand_jouer : texte, jour_meme : vrai, types_du_jour_meme : {date : type}}"),
    }
    return g, rejets


def rendements_de_la_courbe(courbe):
    """Rend la série des rendements quotidiens d'une courbe du compte AU COURS, ou None et la raison.

    ① RÔLE — Donner à la voie RÉFUTÉE de `grille_de_validation` la série d'observations voulue par la loi : la COURBE
      DU COMPTE AU JOUR LE JOUR, réévaluée aux clôtures (A-1071 (a), Jean-Luc, 27-11-2026 à 13h46, « 1 » : « la
      stratégie est jugée sur la COURBE DU COMPTE AU JOUR LE JOUR (méthode du portefeuille en temps calendaire, Fama
      1998) » ; R-505 v2, l. 67 : RÉFUTÉE, « fourchette calculée, comme tout jugement, sur la COURBE DU COMPTE AU JOUR
      LE JOUR et non opération par opération »).
    ② CONTEXTE D'APPEL — `grille_de_validation`, voie RÉFUTÉE, une fois par stratégie jugée.
    ③ ENTRÉE — `courbe` : le rendu de `MODULE_COURBE_DU_COMPTE.courbe_du_compte`, ou None.
    ④ CONDITIONS D'ENTRÉE — — (toute entrée hors de sa forme rend None et sa raison, jamais une exception).
    ⑤ SORTIE — DEUX valeurs : la liste des rendements (fractions par séance) ou None ; la raison (vide si rendue).
      [rend: 2]
    ⑥ TRAITEMENT — ① None → None, « courbe du compte non reçue » · ② pas un dictionnaire, ou mode autre que AU_COURS
      (lu à MODULE_COURBE_DU_COMPTE, jamais recopié) → None · ③ `rendements` pas une liste de nombres finis → None ·
      ④ la liste.
    ⑦ UNITÉ — Fraction du capital engagé, par séance.
    ⑧ POURQUOI — Fama (1998, §4.2.2 p. 294, cité au module de la courbe) : le portefeuille réévalué à chaque période,
      positions ouvertes comprises — donc AU COURS, la même courbe que le contrôle 1 (Sharpe dégonflé). Le mode LISSÉ
      étale le gain à taux constant, baisse l'écart-type et rendrait la fourchette trop étroite : refusé, comme au
      contrôle 1. La moyenne des rendements a le signe du gain moyen : « borne haute du gain moyen sous zéro » se lit
      sur elle sans changer le sens.
    ⑨ CE QUI CLOCHE — ① Le test de Student traite les séances comme indépendantes ; une courbe de positions tenues
      plusieurs séances est autocorrélée (Lo 2002, rapporté au module de la courbe) — non corrigé, consigné. ② Les
      séances sans position valent zéro et restent dans la série (choix du module de la courbe, son ⑧).
    ⑩ EFFET — Importe MODULE_COURBE_DU_COMPTE au premier appel avec une courbe.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if courbe is None:
        return None, "courbe du compte non reçue : la voie RÉFUTÉE est fermée (A-1071)"
    if not isinstance(courbe, dict):
        return None, "courbe du compte hors contrat : %r" % (type(courbe).__name__,)
    import MODULE_COURBE_DU_COMPTE as CC
    if courbe.get("mode") != CC.AU_COURS:
        return None, "courbe du compte en mode %r : seule la courbe au cours juge (A-1071)" % (courbe.get("mode"),)
    r = courbe.get("rendements")
    if not isinstance(r, (list, tuple)) or not all(_nombre_fini(x) for x in r):
        return None, "rendements de la courbe illisibles"
    return list(r), ""


def grille_de_validation(table, cas, k, ops=None, point_mort_pct=None, declaration_manquants=None,
                         seances_hors_examen=None, regards_anterieurs=None, hasard=None, epoques_declarees=None,
                         annees_d_examen=None, seances_d_examen=None, mesures_externes=None,
                         types_des_seances_d_examen=None, ou_la_version_joue=None, courbe_du_compte=None,
                         seances_non_terminees_d_examen=None):
    """Rend le verdict de R-505 et tous les contrôles de CONTROLES_DU_VERDICT, à partir des mesures du juge et des seuils lus dans la loi.

    ① RÔLE — Décider si une stratégie est réelle ou due au hasard (plan V7, bloc 5 : « un verdict « validée » qui veut
      dire quelque chose »). Elle range TOUS les contrôles de CONTROLES_DU_VERDICT, puis rend le mot du verdict et le
      premier contrôle qui bloque (grille, règle commune (a), DÉL-D26). Elle ne lit aucun fichier.
    ② CONTEXTE D'APPEL — Le juge des stratégies (`juger`, propriété de l'agent A), une fois par fiche jugée ; l'appel
      exact est écrit dans echanges/A_RELIRE_B.md. L'épreuve `tests/EPREUVES_B_DU_BLOC_5A_Mer_11-11-2026.py`.
    ③ ENTRÉE — `table` : `table_de_la_loi(texte du REGISTRE)` · `cas` : « 1 » ou « 2 » (CAS_DE_LA_LOI) · `k` : la
      valeur de k (entier) ou « INCONNU » · `ops` : les opérations jugées (`net`, `date_entree`, `date_sortie` ; le gain jugé est
      `net_glissement_paye` quand l'opération le porte, par `operations_au_gain_juge`, lot V, A-1068) ·
      `point_mort_pct` : le point mort en POURCENTS (0 à 100) · `declaration_manquants` : la liste rendue par
      `CONTRATS_DES_FICHIERS.champs_de_la_declaration_manquants`, ou None si non lue · `seances_hors_examen` : le
      nombre de séances jugées qui ne sont pas des années d'examen (R-505 ②), ou None · `regards_anterieurs` : la liste
      des entrées du registre des essais qui ont déjà joué ces années pour CETTE FICHE, rendue par
      `TENIR_LE_REGISTRE_DES_ESSAIS.regards_sur_les_annees(racine, annees, fiche_id)` (R-505 ③), ou None · `hasard` :
      une liste de rendus d'`etalon_hasard` (un par mode), ou None · `epoques_declarees` : le champ `epoques` de la
      déclaration datée, tel quel (« début..fin ; … »), ou None · `annees_d_examen` : le champ du même nom de la
      déclaration (« début..fin »), ou None · `types_des_seances_d_examen` : {séance : type de marché} rendu par
      `lire_la_case_des_types_de_marche` (A-1197), ou None · `ou_la_version_joue` : {quand_jouer, jour_meme,
      types_du_jour_meme} fabriqué par la porte (`JUGER_UNE_FICHE._ou_la_version_joue`), pour le contrôle 3 du jour
      même (`controle_ou_la_version_joue`, lot J), ou None · `seances_d_examen` : les séances de bourse des années d'examen, textes
      AAAA-MM-JJ, lues au calendrier (`CALENDRIER_DE_LA_BOURSE.seances_entre`), ou None · `courbe_du_compte` : le
      rendu de `MODULE_COURBE_DU_COMPTE.courbe_du_compte` en mode AU_COURS sur les séances d'examen, opérations au gain
      jugé (lot V, A-1071), ou None — sans elle, la voie RÉFUTÉE est FERMÉE · `seances_non_terminees_d_examen` : les
      séances d'examen des phases non terminées (`seances_des_phases_non_terminees`, A-1232), exclues du contrôle ⑦ et
      affichées à part, ou None (aucune connue) · `mesures_externes` : {clé de
      contrôle : MESURE} — pour `surapprentissage`, `sharpe_degonfle` et `kelly`, les champs de DETAILS_DES_CONTROLES du
      contrat ; pour `voisins`, `frais_doubles`, `gain_un_jeton`, `creux_un_jeton`, ceux de
      MESURES_PROPOSEES_HORS_CONTRAT. AUCUN ÉTAT N'EST REÇU : un champ `etat` ou `role` donné par l'appelant est ignoré ;
      une mesure absente ou mal typée rend le contrôle INCONNU ; LES ÉPOQUES SE CALCULENT ICI (`lire_les_epoques`, puis
      `controle_des_epoques` avec le seuil de preuve et le seuil d'époque lus à la table).
    ④ CONDITIONS D'ENTRÉE — Aucune : toute entrée hors de sa forme est écartée par `_garde_d_entree` et devient INCONNU.
    ⑤ SORTIE — UNE valeur : un dictionnaire de sept clés : `verdict` (un mot de MOTS_DU_VERDICT), `motif`,
      `premier_controle_bloquant` (une clé, ou vide), `seuil_de_preuve`, `seuil_du_hasard` (nombres ou None),
      `controles` ({clé de CONTROLES_DU_VERDICT : CONTROLE_DU_VERDICT}) et `non_terminees` (AFFICHAGE, A-1154 : nombre
      et résultat latent des positions encore ouvertes au dernier jour, rendu de `mettre_a_part_les_non_terminees`). Le juge y ajoute ce que le contrat VERDICT
      demande d'autre (règle, date, fiche, déclaration, k, affichages, empreinte, préenregistrement).
      [rend: 1]
    ⑥ TRAITEMENT — ① la garde d'entrée, puis les positions NON TERMINÉES relevées (A-1154, qui remplace A-1108 : dans
      le gain jugé et le taux de réussite au dernier cours, affichées) · ② lire les seuils (`seuil_de_la_loi`, domaines compris) · ③ ranger chaque
      contrôle (dont, depuis le lot J, le contrôle 3 du jour même `types_ou_elle_joue`, par
      `controle_ou_la_version_joue`), PASSE / BLOQUE / INCONNU / SANS_OBJET (⑧ en cas 1 ; et la PBO en cas 2 quand sa mesure dit « un seul représentant au centime », `pbo_sans_objet_au_centime`, alors en AFFICHAGE : décision de Jean-Luc du 18-12-2026 à 20h21, exception à R-505 ⑧), l'état étant CALCULÉ depuis la mesure et
      le seuil (strictesse comprise) · ④ imposer à chaque contrôle le rôle de la loi ou de la table (`role_du_controle`), jamais celui de l'appelant ; en cas 2, `gain_bat_zero` est un AFFICHAGE (AFFICHAGE_EN_CAS_2 : R-505 v2, étape 5, A-1095 — le contrôle 1 y est le Sharpe dégonflé), et `observations_independantes` aussi (A-1103 : PASSE dès qu'elles sont mesurées, le minimum d'A-782 affiché sans décider) · ⑤ NON JUGEABLE si la déclaration manque un
      champ (motif : le premier champ) · ⑥ RÉFUTÉE si la déclaration, les années et le regard passent, si les
      observations atteignent le plancher (en cas 2 : si elles sont mesurées, A-1103) et si la borne haute du gain moyen, au niveau `refutation_borne_haute`, est
      sous zéro (DÉL-D40 : « seule voie ») — gain moyen QUOTIDIEN de la COURBE DU COMPTE réévaluée aux clôtures
      (`rendements_de_la_courbe`, lot V : A-1071, R-505 v2 l. 67), jamais la suite des gains par opération ; le niveau
      est la queue d'UN côté d'une fourchette bilatérale (0,025 pour 95 %, A-1074, DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) · ⑦ « Validée … » PAR INCLUSION (`verdict_par_inclusion`) · ⑧ sinon NON
      TRANCHÉE, avec le motif du premier contrôle qui empêche l'inclusion.
    ⑦ UNITÉ — Probabilités sans unité ; point mort et bornes de taux en POURCENTS ; gains en EUROS ; observations en
      nombre d'observations indépendantes.
    ⑧ POURQUOI — Les seuils et les rôles se LISENT (R-743 ②, R-708). Le verdict se calcule par INCLUSION, pas par
      exclusion : au tour 1, tout ce qui n'était ni INCONNU ni CONDITION+BLOQUE validait, donc une époque à l'état
      « ROUGE » ou un rôle « AFFICHAGE » écrit par l'appelant validait (superviseur R-759 du 11-11-2026, cause commune
      des défauts 1, 3, 6 et 8). Les anciens C7 (borne basse de Wilson du taux, au-dessus du point mort, R-502) et C8
      (borne basse à 95 % du gain moyen > 0, R-502bis) se mesurent ici avec `wilson_bas` et `borne_basse_gain`. La
      borne de Wilson se calcule sur le nombre d'observations indépendantes RETENU (④), pas sur le nombre d'opérations
      (relecteur du tour 3, D5) : R-502 C7 ne dit pas sur quel nombre (« la borne basse à 95 % du taux de réussite se
      calcule par la formule de WILSON ») ; le statisticien du 01-11-2026 (fiche PROBA, 12h52) le pose « sur le nombre
      effectif d'observations » ; c'est aussi la lecture la plus stricte (une borne plus basse) — lecture de B, à
      confirmer par Jean-Luc. Le nombre d'essais d'une mesure de cas 2 inférieur à k rend ⑧ INCONNU (D2, lecture de B).
      LA PBO SANS OBJET EN CAS 2 (décision de Jean-Luc du 18-12-2026 à 20h21, « 1 » : « réunir en un seul les réglages
      identiques au centime près, pour ce seul contrôle. C'est étroit : des réglages seulement voisins restent jugés
      sévèrement ») : quand toutes les versions sont la même série au centime, le mesureur ne rend qu'un représentant et
      pas de PBO (4 copies donnaient 1,0, MESURÉ le 18-12-2026) ; la grille rend SANS_OBJET en AFFICHAGE avec la
      phrase de `pbo_sans_objet_au_centime`, la garde de k restant appliquée. Exception à R-505 ⑧ (SANS_OBJET en cas 1
      seulement), modèle RETIRES_EN_CAS_2. Elle remplace la décision de 20h14, posée sur une question fausse (le
      Sharpe dégonflé ne réunit pas les identiques : ONC rend toujours au moins 2 groupes).
    ⑨ CE QUI CLOCHE — ① « Aucun INCONNU, affichages compris » est la lecture la plus stricte de DÉL-D40. ② Le seuil est
      franchi par p < seuil, strictement. ③ C7 et C8 portent le motif « NE BAT PAS ZÉRO », faute d'un mot au contrat
      gelé. ④ Le Kelly, le surapprentissage, le Sharpe dégonflé, les voisins et les frais doublés ne sont pas mesurés
      ici (Sharpe dégonflé : `mesurer_le_sharpe_degonfle` ; PBO : `MODULE_SURAPPRENTISSAGE.mesurer_le_surapprentissage`, hors du circuit du soir parce qu'il exige numpy). ⑤ Hasard (réunion I1, 28-11-2026, A-1081) : seul le rendu « meme_type » décide, par `MODULE_CONTROLE_2_DU_HASARD.controle_2` ; les autres modes s'affichent. ⑥ Aucun « Validée » n'est à tenir pour vrai tant que
      les épreuves de JONCTION avec `juger` et `jouer` n'existent pas (superviseur).
    ⑩ EFFET — Aucun : elle ne lit ni n'écrit de fichier.
    ⑪ TERMINAISON — Rend la main ; aucun de ses appels ne peut ne pas revenir : `borne_basse_gain` fait 2 000 tirages,
      `observations_independantes` 2 000 permutations, bornés.
      [sort: non]
    """
    import math
    # LE GAIN JUGÉ EST GLISSEMENT COMPRIS (lot V, 03-12-2026 ; A-1068 (c) ; R-505 v2, étape 5, contrôle 1 : « frais, taxe
    # et glissement payés ») : la seule définition, `operations_au_gain_juge`, AVANT la garde, qui vérifie ce gain-là.
    # RÉUNION 3 (exigence 2 du superviseur de la réunion 2) : MODE STRICT — une opération sans `net_glissement_paye`
    # n'est plus jugée sur ses frais seuls en silence : `ops` est REJETÉ (INCONNU, avec le motif), jamais levé
    refus_du_glissement = None
    try:
        ops = operations_au_gain_juge(ops, exiger=True)
    except ValueError as e:
        refus_du_glissement, ops = "opérations refusées (gain jugé, mode strict) : %s" % e, None
    g, rejets = _garde_d_entree(cas, k, ops, point_mort_pct, declaration_manquants, seances_hors_examen,
                                regards_anterieurs, hasard, epoques_declarees, annees_d_examen, seances_d_examen,
                                mesures_externes, types_des_seances_d_examen, ou_la_version_joue)
    if refus_du_glissement:
        rejets["ops"] = refus_du_glissement
    cas, ops, point_mort_pct = g["cas"], g["ops"] or [], g["point_mort_pct"]
    # LES POSITIONS NON TERMINÉES SONT COMPTÉES AU DERNIER COURS (A-1154, décision de Jean-Luc du 02-12-2026 à 16h04,
    # qui remplace A-1108) : dans le gain jugé et le taux de réussite, et relevées dans `non_terminees` (nombre, résultat).
    ops, non_terminees = mettre_a_part_les_non_terminees(ops)
    declaration_manquants, seances_hors_examen = g["declaration_manquants"], g["seances_hors_examen"]
    regards_anterieurs, hasard = g["regards_anterieurs"], g["hasard"]
    externes = dict(g["mesures_externes"] or {})
    kk = g["k"]
    s_preuve, r_preuve = seuil_de_la_loi(table, "seuil_de_preuve", kk)
    s_hasard, r_hasard = seuil_de_la_loi(table, "seuil_du_hasard", kk)
    rejet = lambda *noms: " ; ".join(rejets[n] for n in noms if n in rejets)
    c = {}

    # ① LA DÉCLARATION DATÉE
    if declaration_manquants is None:
        c["declaration"] = _controle("INCONNU", raison=rejet("declaration_manquants") or "déclaration non lue par le juge")
    elif declaration_manquants:
        c["declaration"] = _controle("BLOQUE", valeur=len(declaration_manquants),
                                     raison="champ(s) manquant(s) : " + ", ".join(declaration_manquants))
    else:
        c["declaration"] = _controle("PASSE")
    # ② AUCUNE SÉANCE HORS DES ANNÉES D'EXAMEN
    if seances_hors_examen is None:
        c["annees_d_examen"] = _controle("INCONNU", raison=rejet("seances_hors_examen")
                                         or "séances jugées non confrontées aux années d'examen")
    elif seances_hors_examen > 0:
        c["annees_d_examen"] = _controle("BLOQUE", valeur=seances_hors_examen, seuil=0,
                                         raison="%d séance(s) jugée(s) hors des années d'examen" % seances_hors_examen)
    else:
        c["annees_d_examen"] = _controle("PASSE", valeur=0, seuil=0)
    # ③ UN SEUL REGARD — lu au registre des essais (superviseur, défaut 4)
    if regards_anterieurs is None:
        c["regard_unique"] = _controle("INCONNU", raison=rejet("regards_anterieurs")
                                       or "regards antérieurs non lus au registre des essais")
    elif regards_anterieurs:
        c["regard_unique"] = _controle("BLOQUE", valeur=len(regards_anterieurs),
                                       raison="ces années ont déjà été jouées pour cette fiche (R-505 ③) : "
                                       + ", ".join(regards_anterieurs[:3]))
    else:
        c["regard_unique"] = _controle("PASSE", valeur=0)
    # ④ LES OBSERVATIONS INDÉPENDANTES
    n_obs = None
    if not ops:
        c["observations_independantes"] = _controle("INCONNU", raison=rejet("ops") or "aucune opération")
    else:
        e = observations_independantes(ops)
        n_obs = e["n_observations"] if _nombre_fini(e["n_observations"]) else None
        detail = {"n_operations": e["n_operations"], "observations_independantes": n_obs,
                  "taille_des_groupes": e["taille_des_groupes"], "methode": e["methode"]}
        # LE MINIMUM EST CALCULÉ POUR LA STRATÉGIE (A-782, 14-11-2026 16h56) : n ≥ ln(seuil) ÷ ln(1 − q), au seuil de
        # preuve ; il remplace le « 30 » fixe de la table (DÉL-D35), qui n'est plus lu. La MESURE n_obs ne change pas.
        plancher, r_plancher = None, r_preuve or rejet("k") or "seuil de preuve inconnu"
        if n_obs is not None and s_preuve is not None:
            try:
                plancher, r_plancher = minimum_d_observations([o["net"] for o in ops], s_preuve), ""
            except ValueError as ex:
                r_plancher = str(ex)
        # LES TROIS CHAMPS DU MINIMUM SONT ÉCRITS DANS LES DEUX CAS (05-12-2026) : le verdict écrit dans un fichier est
        # confronté à son contrat (CONTRATS.DETAILS_DES_CONTROLES, égalité des clés) ; le cas 2 les ajoutait seul, et
        # l'écriture du verdict refusait le détail (RepetitionGenerale E6, passage 47576567583 : « 3 champ(s) HORS
        # CONTRAT »). Un seul détail, déclaré une fois, quel que soit le cas.
        if n_obs is not None:
            detail = dict(detail, minimum_a_782=plancher, raison_du_minimum=r_plancher,
                          au_dessus_du_minimum=None if plancher is None else n_obs >= plancher)
        if n_obs is None:
            c["observations_independantes"] = _controle("INCONNU", raison=e["motif"] or "mesure impossible")
        elif cas == "2":
            # A-1103 : affiché, ne décide plus — l'état ne dépend pas du minimum, qui reste montré.
            c["observations_independantes"] = _controle("PASSE", valeur=n_obs, seuil=plancher, detail=detail,
                                                        raison="affiché, ne décide pas (A-1103)")
        elif plancher is None:
            c["observations_independantes"] = _controle("INCONNU", valeur=n_obs, raison=r_plancher)
        else:
            c["observations_independantes"] = _controle("PASSE" if n_obs >= plancher else "BLOQUE", valeur=n_obs,
                                                        seuil=plancher, detail=detail,
                                                        raison="" if n_obs >= plancher else "TROP PETIT")
    gains = [o["net"] for o in ops]
    # ⑤ LE GAIN BAT ZÉRO, DÉPENDANCE COMPRISE : p = probabilité qu'une stratégie sans talent, avec les mêmes gains,
    # fasse aussi bien — bootstrap-t par blocs (A-782, A-786), à la place de la loi de Student. Le seuil fixe la
    # précision du calcul : sans seuil, pas de p.
    p_gain = None
    if not ops:
        c["gain_bat_zero"] = _controle("INCONNU", raison=rejet("ops") or "aucune opération")
    elif s_preuve is None:
        c["gain_bat_zero"] = _controle("INCONNU", raison=r_preuve or rejet("k"))
    else:
        try:
            p_gain = probabilite_que_le_gain_soit_du_hasard(ops, s_preuve)
        except ValueError as ex:
            c["gain_bat_zero"] = _controle("INCONNU", raison="p du gain non calculable : %s" % ex)
        else:
            c["gain_bat_zero"] = _controle("PASSE" if p_gain < s_preuve else "BLOQUE", valeur=p_gain, seuil=s_preuve,
                                           detail={"methode": "bootstrap-t par blocs (A-782, A-786)",
                                                   "graine": GRAINE_DU_HASARD_DES_GAINS})
    # ⑥ LE HASARD — CONTRÔLE 2 DE L'ÉTAPE 5 (A-1081, décision de Jean-Luc du 27-11-2026 à 16h40, « c'est le 1 ») :
    # SEUL LE JOUR AU HASARD DU MÊME TYPE DE MARCHÉ (mode « meme_type », mesuré le jour même, A-1105) DÉCIDE, à la barre
    # 0,05 ÷ k, par `MODULE_CONTROLE_2_DU_HASARD.controle_2` (l'endroit unique, R-708 ; A-1117 et A-1118 (a) : opérations
    # de la première année, sans type, exclues et comptées ; A-1118 (b) : un jour absent du fichier de l'indice rend
    # le contrôle INCONNU). Les autres modes reçus (l'action au hasard…) s'AFFICHENT avec leur p, sans décider.
    # Réunion I1 du 28-11-2026 : remplace « le plus grand p de tous les modes décide » (modes « valeur » et « date »).
    if not hasard or not ops:
        c["bat_le_hasard"] = _controle("INCONNU", raison=rejet("hasard", "ops") or "étalon de hasard non reçu")
    elif s_hasard is None:
        c["bat_le_hasard"] = _controle("INCONNU", raison=r_hasard)
    else:
        net = math.fsum(gains)
        decideurs = [h for h in hasard if h.get("mode") == "meme_type"]
        affiches = {}
        for h in hasard:
            if h.get("mode") != "meme_type":
                p_a, n_a, r_a = p_du_hasard(net, h)
                affiches[str(h.get("mode"))] = {"p": p_a, "tirages": n_a, "raison": r_a}
        sans_mode = sum(1 for h in hasard if not h.get("mode"))
        if sans_mode:
            # un rendu SANS MODE n'est pas un rendu d'`etalon_hasard` (qui écrit toujours son mode quand il a tiré) :
            # entrée hors contrat, jamais lue comme un affichage inoffensif
            c["bat_le_hasard"] = _controle("INCONNU", seuil=s_hasard, detail={"affiches": affiches},
                                           raison="%d rendu(s) du hasard sans mode : hors contrat" % sans_mode)
        elif len(decideurs) != 1:
            c["bat_le_hasard"] = _controle("INCONNU", seuil=s_hasard, detail={"affiches": affiches},
                                           raison="il faut UN rendu du jour au hasard du même type de marché "
                                                  "(mode « meme_type », A-1081) ; reçu %d" % len(decideurs))
        else:
            r2 = _controle_2().controle_2(ops, decideurs[0], "30", k=kk, table=table)
            c["bat_le_hasard"] = _controle(r2["etat"], valeur=r2["valeur"], seuil=r2["seuil"], raison=r2["raison"],
                                           detail={"tirages": r2["tirages"],
                                                   "operations_exclues_sans_type": r2["operations_exclues_sans_type"],
                                                   "operations_absentes_du_decoupage":
                                                       r2["operations_absentes_du_decoupage"],
                                                   # D4 du relecteur neuf de I1FIX, A-1128 (lot I1FIX2)
                                                   "achats_tires_non_termines": r2["achats_tires_non_termines"],
                                                   "operations_sans_achat_termine":
                                                       r2["operations_sans_achat_termine"],
                                                   # superviseur R-759 du 17-12-2026, A2 : AFFICHÉ
                                                   _contrat("CASE_SANS_ACTIONS_PERMISES"):
                                                       r2.get(_contrat("CASE_SANS_ACTIONS_PERMISES")),
                                                   "operations_de_la_version": r2["operations_de_la_version"],
                                                   "operations_moyennes_par_tirage":
                                                       r2["operations_moyennes_par_tirage"],
                                                   "types_sans_operation": r2["types_sans_operation"],
                                                   # A-1471 (Jean-Luc, 13-12-2026 à 14h24) : placements et barre
                                                   "placements_du_hasard": r2.get("placements_affiches"),
                                                   "affiches": affiches})
    # ⑦ À ⑩ ET Q-G2 : DES MESURES, JAMAIS UN ÉTAT (simplification 1 du superviseur) — la grille calcule l'état
    s_epoque, r_epoque = seuil_de_la_loi(table, "epoque_perdante")
    # ⑥bis LE CONTRÔLE 3 DE L'ÉTAPE 5 (lot J, 03-12-2026) : « ELLE NE PERD À COUP SÛR DANS AUCUN TYPE DE MARCHÉ OÙ ELLE
    # JOUE » (A-1064, A-1079), DANS LE DÉCOUPAGE DU JOUR MÊME (A-1105), seulement dans les types où son réglage « quand
    # jouer » la fait acheter (A-1220, Jean-Luc, 03-12-2026 à 14h23) ; même seuil que ⑦ (n°58, `type_de_marche_perdant`
    # de la v2). Ce n'est PAS ⑦ (`epoques`), qui juge le découpage APRÈS COUP (A-1096).
    if not ops:
        c["types_ou_elle_joue"] = _controle("INCONNU", raison=rejet("ops") or "aucune opération")
    elif g["ou_la_version_joue"] is None:
        c["types_ou_elle_joue"] = _controle("INCONNU", raison=rejet("ou_la_version_joue")
                                            or "réglage « quand jouer » et découpage du jour même non reçus")
    elif s_epoque is None:
        c["types_ou_elle_joue"] = _controle("INCONNU", raison=r_epoque)
    else:
        c["types_ou_elle_joue"] = controle_ou_la_version_joue(ops, g["ou_la_version_joue"], s_epoque,
                                                              g["seances_d_examen"])
    c["epoques"] = _epoques_calculees(ops, g["epoques_declarees"], g["types_des_seances_d_examen"], s_epoque, r_epoque,
                                      rejet("ops", "epoques_declarees", "types_des_seances_d_examen",
                                            "seances_d_examen", "annees_d_examen"), s_preuve,
                                      g["seances_d_examen"], g["annees_d_examen"],
                                      seances_non_terminees=seances_non_terminees_d_examen)
    # ⑧ CAS 2 SEULEMENT
    s_pbo, r_pbo = seuil_de_la_loi(table, "surapprentissage_maximum")
    # contrôle 1 de R-505 v2 : son seuil est 0,05 SANS ÷ k (A-1095, correction du 27-11-2026 à 21h19), une clé à part
    s_dsr, r_dsr = seuil_de_la_loi(table, "sharpe_degonfle_risque_maximum")
    for cle in ("surapprentissage", "sharpe_degonfle"):
        if cas is None:
            c[cle] = _controle("INCONNU", raison=rejet("cas") or "cas de la loi inconnu")
        elif cas == "1":
            c[cle] = _controle("SANS_OBJET", raison="cas 1 : stratégie figée (R-505 ⑧)")
        else:
            # décision de Jean-Luc du 18-12-2026 à 20h21 : une mesure de PBO qui dit « un seul représentant au centime »
            # ne porte pas de PBO ; elle est lue ici, et la garde de k ci-dessous vaut pour elle comme pour les autres
            sans_objet = (pbo_sans_objet_au_centime(externes.get(cle)) if cle in SANS_OBJET_EN_CAS_2_AU_CENTIME
                          else "")
            m, r = ((dict(nombre_d_essais=externes[cle]["nombre_d_essais"], representants_au_centime=1), "")
                    if sans_objet else _mesure(externes.get(cle), cle))
            if m is None:
                c[cle] = _controle("INCONNU", raison=r)
            elif kk is None or m[ESSAIS_CONFRONTES_A_K[cle]] < kk:
                # D2 (relecteur du tour 3) : une correction qui compte moins d'essais que de stratégies jugées corrige
                # moins que le seuil 0,05 ÷ k ; lecture de B, la plus stricte (R-505 ⑧ ne dit pas comment se compte
                # le nombre d'essais : A-226). Pour le Sharpe dégonflé, A-1152 (Jean-Luc, 02-12-2026 13h43) fait de N
                # le NOMBRE DE GROUPES, plus petit que k par construction : ce sont alors les VERSIONS COUVERTES par
                # les groupes qui doivent couvrir k (ESSAIS_CONFRONTES_A_K)
                n_ess = ESSAIS_CONFRONTES_A_K[cle]
                c[cle] = _controle("INCONNU", valeur=m[n_ess], seuil=kk, detail=m,
                                   raison="%s %r inférieur à k = %r (ou k inconnu) : la correction du "
                                   "nombre d'essais ne couvre pas toutes les stratégies jugées" % (n_ess, m[n_ess], kk))
            elif sans_objet:
                c[cle] = _controle("SANS_OBJET", raison=sans_objet, detail=m)
            elif cle == "surapprentissage":
                # « au-dessus du seuil, la stratégie n'est pas validée » (R-505 v2, étape 5) ; l'article : « reject
                # models for which PBO is estimated to be greater than 0.05 » — une PBO ÉGALE au seuil PASSE
                c[cle] = (_controle("INCONNU", raison=r_pbo) if s_pbo is None else
                          _controle("PASSE" if m["pbo"] <= s_pbo else "BLOQUE", valeur=m["pbo"], seuil=s_pbo, detail=m))
            else:   # la probabilité que le vrai Sharpe dépasse la barre dégonflée ; échec = 1 − elle, sous 0,05 SANS ÷ k
                c[cle] = (_controle("INCONNU", raison=r_dsr) if s_dsr is None else
                          _controle("PASSE" if 1.0 - m["sharpe_degonfle"] < s_dsr else "BLOQUE",
                                    valeur=m["sharpe_degonfle"], seuil=s_dsr, detail=m))
    # ⑨ KELLY
    kmin, r_kmin = seuil_de_la_loi(table, "kelly_minimum")
    m, r = _mesure(externes.get("kelly"), "kelly")
    if m is None:
        c["kelly"] = _controle("INCONNU", raison=r)
    elif kmin is None:
        c["kelly"] = _controle("INCONNU", valeur=m["kelly"], raison=r_kmin)
    else:
        c["kelly"] = _controle("PASSE" if m["kelly"] >= kmin else "BLOQUE", valeur=m["kelly"], seuil=kmin, detail=m)
    # ⑩ LES DEUX DRAPEAUX
    m, r = _mesure(externes.get("voisins"), "voisins")
    n_exige, ecart_exige, r_exige = _voisins_exiges(table)
    if m is None:
        c["voisins"] = _controle("INCONNU", raison=r)
    elif n_exige is None:
        c["voisins"] = _controle("INCONNU", raison=r_exige)
    elif m["ecart_pct"] != ecart_exige:
        c["voisins"] = _controle("INCONNU", valeur=m["ecart_pct"], seuil=ecart_exige, detail=m,
                                 raison="voisins mesurés à ±%r %%, la table de R-505 dit ±%r %%" % (m["ecart_pct"],
                                                                                                   ecart_exige))
    else:
        ok_v = m["n_voisins"] == n_exige and m["n_voisins_gagnants"] == m["n_voisins"]
        c["voisins"] = _controle("PASSE" if ok_v else "BLOQUE", valeur=m["n_voisins_gagnants"], seuil=n_exige, detail=m)
    m, r = _mesure(externes.get("frais_doubles"), "frais_doubles")
    mult, r_mult = _frais_exiges(table)
    if m is None:
        c["frais_doubles"] = _controle("INCONNU", raison=r)
    elif mult is None:
        c["frais_doubles"] = _controle("INCONNU", raison=r_mult)
    elif not m["multiplicateur_des_frais"] >= mult:
        c["frais_doubles"] = _controle("INCONNU", valeur=m["multiplicateur_des_frais"], seuil=mult, detail=m,
                                       raison="frais mesurés × %r, la table de R-505 dit × %r"
                                       % (m["multiplicateur_des_frais"], mult))
    else:
        c["frais_doubles"] = _controle("PASSE" if m["gain_moyen_frais_doubles_eur"] > 0 else "BLOQUE",
                                       valeur=m["gain_moyen_frais_doubles_eur"], seuil=0, detail=m)
    # ANCIEN C7 : borne basse de Wilson du taux de réussite au-dessus du point mort (R-502, C7 révisée), calculée sur
    # le nombre d'observations indépendantes RETENU (④), pas sur le nombre d'opérations (relecteur du tour 3, D5)
    if not ops or point_mort_pct is None:
        c["taux_face_au_point_mort"] = _controle("INCONNU", raison=rejet("ops", "point_mort_pct")
                                                 or "opérations ou point mort absents")
    elif n_obs is None:
        c["taux_face_au_point_mort"] = _controle("INCONNU", raison="observations indépendantes inconnues")
    else:
        wr = 100.0 * sum(1 for x in gains if x > 0) / len(gains)
        bas = wilson_bas(n_obs, wr)
        etat = "PASSE" if (bas is not None and bas > point_mort_pct) else "BLOQUE"
        c["taux_face_au_point_mort"] = _controle(etat, valeur=bas, seuil=point_mort_pct,
                                                 detail={"taux_pct": wr, "n_wilson": n_obs})
    # ANCIEN C8 : borne basse à 95 % du gain moyen au-dessus de zéro (R-502bis)
    bb = borne_basse_gain(ops) if ops else {"motif": "aucune opération"}
    basse = bb.get("borne_basse_5pct")
    if not _nombre_fini(basse):
        c["borne_basse_du_gain"] = _controle("INCONNU", raison=bb.get("motif") or "borne basse non calculée")
    else:
        c["borne_basse_du_gain"] = _controle(("PASSE" if basse > 0 else "BLOQUE"), valeur=basse, seuil=0)
    # Q-G2 : gain et creux en un jeton, mesurés ailleurs
    m, r = _mesure(externes.get("gain_un_jeton"), "gain_un_jeton")
    c["gain_un_jeton"] = (_controle("INCONNU", raison=r) if m is None else
                          _controle("PASSE" if m["gain_un_jeton_eur"] > 0 else "BLOQUE", valeur=m["gain_un_jeton_eur"],
                                    seuil=0, detail=m))
    m, r = _mesure(externes.get("creux_un_jeton"), "creux_un_jeton")
    role_creux, _rc = role_du_controle(table, "creux_un_jeton")
    if m is None:
        c["creux_un_jeton"] = _controle("INCONNU", raison=r)
    elif role_creux == "AFFICHAGE":
        c["creux_un_jeton"] = _controle("PASSE", valeur=m["creux_un_jeton_eur"], raison="mesuré, affiché", detail=m)
    else:   # en CONDITION, il faudrait une limite (« risque DANS LA LIMITE », Q-G2) : elle n'est pas à la table
        c["creux_un_jeton"] = _controle("INCONNU", valeur=m["creux_un_jeton_eur"],
                                        raison="limite du creux en un jeton absente de la table de R-505", detail=m)

    # LES RÔLES : la loi ou la table, jamais l'appelant (superviseur, point 1 (b))
    role8, r8 = role_du_controle(table, "borne_basse_du_gain")
    for cle, x in c.items():
        role, r = (role8, r8) if cle == "borne_basse_du_gain" else role_du_controle(table, cle)
        if role is None:
            x["etat"], x["raison"] = "INCONNU", r
            role = "CONDITION"       # un rôle inconnu compte comme le plus strict : il empêche la validation
        if cas == "2" and cle in AFFICHAGE_EN_CAS_2:
            role = "AFFICHAGE"       # A-1095 : en cas 2, le contrôle 1 est le Sharpe dégonflé ; celui-ci s'affiche
        if cas == "2" and cle in RETIRES_EN_CAS_2:
            # L4-3 (lot I1FIX3) : retirés par la loi v2 (A-1066, A-1068) — affichés, ils ne décident plus
            role = "AFFICHAGE"
            x["raison"] = ("retiré par R-505 v2 (A-1066, A-1068) : affiché, ne décide pas ; état mesuré : %s%s"
                           % (x["etat"], (" — " + x["raison"]) if x.get("raison") else ""))
            x["etat"] = "SANS_OBJET"
        if (cas == "2" and cle in SANS_OBJET_EN_CAS_2_AU_CENTIME and x["etat"] == "SANS_OBJET"
                and pbo_sans_objet_au_centime(x.get("detail"))):
            # décision de Jean-Luc du 18-12-2026 à 20h21 : un seul représentant au centime — affiché, ne décide pas
            # (exception à R-505 ⑧, modèle RETIRES_EN_CAS_2)
            role = "AFFICHAGE"
        x["role"] = role
        if cle in HORS_DU_VERDICT and x["etat"] == "INCONNU":
            # lot GRILLE : non mesuré, il n'est pas un contrôle du verdict — SANS_OBJET, avec la raison de la loi
            x["etat"], x["raison"] = "SANS_OBJET", "hors du verdict : %s ; %s" % (HORS_DU_VERDICT[cle], x["raison"])
    if cas != "1":
        for cle in SANS_OBJET_EN_CAS_1:
            if cle in SANS_OBJET_EN_CAS_2_AU_CENTIME and pbo_sans_objet_au_centime(c[cle].get("detail")):
                continue    # décision de Jean-Luc du 18-12-2026 à 20h21 : un seul représentant au centime
            if c[cle]["etat"] == "SANS_OBJET":
                c[cle]["etat"], c[cle]["raison"] = "INCONNU", "SANS_OBJET n'est admis qu'en cas 1"

    # LE VERDICT
    ordre = _contrat("CONTROLES_DU_VERDICT")
    controles = {cle: c[cle] for cle in ordre}
    rendu = {"verdict": None, "motif": "", "premier_controle_bloquant": "", "seuil_de_preuve": s_preuve,
             "seuil_du_hasard": s_hasard, "controles": controles, "non_terminees": non_terminees}
    mots = _contrat("MOTS_DU_VERDICT")
    if c["declaration"]["etat"] == "BLOQUE":
        rendu.update(verdict=mots[3], motif=declaration_manquants[0], premier_controle_bloquant="declaration")
        return rendu
    if c["declaration"]["etat"] != "PASSE":
        rendu.update(verdict=mots[2], motif="MESURE MANQUANTE declaration", premier_controle_bloquant="declaration")
        return rendu
    # RÉFUTÉE — seule voie (DÉL-D40) : années, regard, plancher atteint, borne haute du gain moyen sous zéro
    niveau, _rn = seuil_de_la_loi(table, "refutation_borne_haute")
    # En cas 2, le minimum d'A-782 ne décide plus (A-1103) : la voie RÉFUTÉE n'exige que des observations MESURÉES
    # (n_obs sert au calcul de la borne haute) ; en cas 1, elle exige toujours le plancher atteint.
    obs_ok = (n_obs is not None) if cas == "2" else c["observations_independantes"]["etat"] == "PASSE"
    if (niveau is not None and c["annees_d_examen"]["etat"] == "PASSE" and c["regard_unique"]["etat"] == "PASSE"
            and obs_ok):
        # LA FOURCHETTE SE CALCULE SUR LA COURBE DU COMPTE AU JOUR LE JOUR (lot V, 03-12-2026 ; A-1071 (a), Jean-Luc,
        # 27-11-2026 à 13h46 ; R-505 v2, « LES QUATRE VERDICTS » : « et non opération par opération ») : une séance =
        # une observation, vingt achats nés de la même chute n'en font qu'une. Sans courbe : aucun rr, voie fermée.
        jours, _rc = rendements_de_la_courbe(courbe_du_compte)
        rr = (probabilite_epoque_perdante(jours, len(jours)) if jours is not None
              else {"p_perdante": None, "motif": _rc})
        if _nombre_fini(rr["p_perdante"]) and rr["p_perdante"] < niveau:
            rendu.update(verdict=mots[1], motif="", premier_controle_bloquant="gain_bat_zero")
            return rendu
    premier = verdict_par_inclusion(controles, ordre, cas)
    if not premier:
        rendu.update(verdict=mots[0], motif="")
        return rendu
    rendu["premier_controle_bloquant"] = premier
    if controles[premier]["etat"] == "BLOQUE" and premier in MOTIF_DU_CONTROLE_QUI_BLOQUE:
        motif = MOTIF_DU_CONTROLE_QUI_BLOQUE[premier]
    else:
        motif = "MESURE MANQUANTE " + premier     # INCONNU, état hors contrat, ou contrôle sans mot à lui
    rendu.update(verdict=mots[2], motif=motif)
    return rendu


def pbo_sans_objet_au_centime(detail):
    """Rend la phrase du verdict quand la mesure de PBO dit « un seul représentant au centime », sinon "".

    ① RÔLE — Le SEUL lecteur de la forme « PBO sans objet » (R-708) : la grille la lit sur la mesure reçue, sur le
      détail du contrôle (rôle, cas 2) et dans `verdict_par_inclusion`. Une mesure qui ne porte pas EXACTEMENT cette
      forme rend "" et suit le chemin ordinaire (`_mesure`, qui exige une `pbo`).
    ② CONTEXTE D'APPEL — `grille_de_validation` (deux fois) et `verdict_par_inclusion` ; l'épreuve E12 de
      tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py.
    ③ ENTRÉE — `detail` : la mesure de `JUGER_UNE_FICHE._surapprentissage`, ou le détail d'un contrôle, ou n'importe
      quoi d'autre (None compris).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la phrase autoportante (texte non vide) ou "".
      [rend: 1]
    ⑥ TRAITEMENT — un dictionnaire SANS clé `pbo`, dont `representants_au_centime` est l'entier 1 (pas un booléen)
      et `nombre_d_essais` un entier ≥ 2 (pas un booléen) → la phrase, avec ce nombre ; sinon "".
    ⑦ UNITÉ — Des réglages (versions).
    ⑧ POURQUOI — Décision de Jean-Luc du 18-12-2026 à 20h21, « 1 », à la question : « Le contrôle de surapprentissage
      bloque toujours quand des réglages font exactement les mêmes achats. Avis de l'expert : réunir en un seul les
      réglages identiques au centime près, pour ce seul contrôle. C'est étroit : des réglages seulement voisins restent
      jugés sévèrement. 1. Oui, avis de l'expert. 2. Ne rien changer. » La PBO classe des versions ENTRE ELLES : sur
      un seul représentant, il n'y a rien à classer ; sur 4 copies d'une même série, elle valait 1,0 (MESURÉ le
      18-12-2026), un blocage certain sans aucun surapprentissage. Historique : la décision de 20h14 (« 1 ») reposait
      sur une question fausse (« le Sharpe dégonflé compte déjà les identiques comme un seul » ; mesuré : ONC rend
      toujours au moins 2 groupes) ; elle est REMPLACÉE par celle de 20h21. EXCEPTION À R-505 ⑧ (SANS_OBJET admis en
      cas 1 seulement), sur le modèle de RETIRES_EN_CAS_2.
    ⑨ CE QUI CLOCHE — ① La forme est fabriquée par UN seul écrivain (`JUGER_UNE_FICHE._surapprentissage`) mais n'est
      pas déclarée au contrat (DETAILS_DES_CONTROLES exige `pbo`) : elle vit ici et chez l'écrivain — BACKLOG à ouvrir.
      ② Un appelant de `grille_de_validation` peut FABRIQUER cette forme à la main : la grille croit la mesure, comme
      elle croit une `pbo` reçue (simplification 1 : elle ne lit aucun fichier).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not isinstance(detail, dict) or "pbo" in detail:
        return ""
    rep, n = detail.get("representants_au_centime"), detail.get("nombre_d_essais")
    if (isinstance(rep, bool) or not isinstance(rep, int) or rep != 1 or isinstance(n, bool) or not isinstance(n, int)
            or n < 2):
        return ""
    return ("Contrôle de surapprentissage sans objet : les %d réglages ont la même série de gains quotidiens, au "
            "centime près, sur les années de réglage (70 %%), et comptent pour un seul (décision de Jean-Luc du 18-12-2026, 20h21)" % n)


def verdict_par_inclusion(controles, ordre, cas):
    """Rend le premier contrôle qui empêche « Validée », ou "" si TOUS l'autorisent — le verdict par INCLUSION.

    ① RÔLE — Écrire une fois la condition de « Validée sur des années jamais utilisées pour la régler (R-505) » :
      CHAQUE clé du contrat est présente, son état est dans ETATS_D_UN_CONTROLE, son rôle dans ROLES_D_UN_CONTROLE ;
      une CONDITION est exactement PASSE, ou SANS_OBJET pour ⑧ en cas 1 ; un AFFICHAGE n'est jamais INCONNU ; en cas 2,
      les drapeaux retirés par la loi v2 (RETIRES_EN_CAS_2, A-1066, A-1068) sont SANS_OBJET en AFFICHAGE (lot I1FIX3) ;
      en cas 2, la PBO est SANS_OBJET en AFFICHAGE quand son détail dit « un seul représentant au centime »
      (`pbo_sans_objet_au_centime`, SANS_OBJET_EN_CAS_2_AU_CENTIME ; Jean-Luc, 18-12-2026 à 20h21).
    ② CONTEXTE D'APPEL — `grille_de_validation` ; l'épreuve de B (cas générés depuis le contrat) ; l'épreuve E12 de
      tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py.
    ③ ENTRÉE — `controles` : {clé : contrôle} · `ordre` : CONTROLES_DU_VERDICT · `cas` : « 1 », « 2 » ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la clé du premier contrôle qui empêche, dans l'ordre du contrat, ou "".
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque clé de `ordre` : absente, pas un dictionnaire, état ou rôle hors contrat → elle ;
      SANS_OBJET hors de ⑧ en cas 1, des retirés en cas 2 (I1FIX3), de la PBO à un seul représentant au centime en
      cas 2 et en AFFICHAGE (`pbo_sans_objet_au_centime`, 18-12-2026) et de HORS_DU_VERDICT en AFFICHAGE (lot GRILLE,
      28-11-2026 : gain et creux en un jeton, étape 6, A-1092, A-1114) → elle ; CONDITION dont l'état n'est pas
      PASSE → elle ; AFFICHAGE INCONNU → elle.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 (11-11-2026), point 1 (a) : « Validée seulement si CHAQUE clé … ; tout autre cas
      donne INCONNU ». Un état « ROUGE », « passe » ou NaN ne fait plus jamais valider. La PBO sans objet en cas 2
      (décision de Jean-Luc du 18-12-2026 à 20h21, « 1 » : « réunir en un seul les réglages identiques au centime près,
      pour ce seul contrôle ») est une EXCEPTION à R-505 ⑧, qui n'admet SANS_OBJET qu'en cas 1 : 4 réglages identiques
      donnaient une PBO de 1,0, un blocage certain ; la décision de 20h14, posée sur une question fausse (le Sharpe
      dégonflé ne réunit pas les identiques : ONC rend toujours au moins 2 groupes), est remplacée par celle de 20h21.
    ⑨ CE QUI CLOCHE — ① L'exception de la PBO se lit sur le DÉTAIL du contrôle, que la grille fabrique ; un appelant
      qui passe ses propres contrôles à cette fonction peut fabriquer ce détail (comme il peut fabriquer un PASSE).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    etats, roles = _contrat("ETATS_D_UN_CONTROLE"), _contrat("ROLES_D_UN_CONTROLE")
    for cle in ordre:
        x = controles.get(cle)
        if not isinstance(x, dict):
            return cle
        etat, role = x.get("etat"), x.get("role")
        if not isinstance(etat, str) or etat not in etats or not isinstance(role, str) or role not in roles:
            return cle
        if etat == "SANS_OBJET":
            if cas == "1" and cle in SANS_OBJET_EN_CAS_1:
                continue
            if cas == "2" and cle in RETIRES_EN_CAS_2 and role == "AFFICHAGE":
                continue                 # L4-3 (lot I1FIX3) : drapeaux retirés par la loi v2 (A-1066, A-1068)
            if (cas == "2" and cle in SANS_OBJET_EN_CAS_2_AU_CENTIME and role == "AFFICHAGE"
                    and pbo_sans_objet_au_centime(x.get("detail"))):
                continue                 # Jean-Luc, 18-12-2026 20h21 : un seul représentant au centime (R-505 ⑧ excepté)
            if cle in HORS_DU_VERDICT and role == "AFFICHAGE":
                continue                 # lot GRILLE : hors du verdict (HORS_DU_VERDICT), jamais une CONDITION
            return cle                   # sinon SANS_OBJET n'est admis que pour ⑧ en cas 1, quel que soit le rôle
        if role == "CONDITION":
            if etat == "PASSE":
                continue
            return cle
        if etat == "INCONNU":
            return cle
    return ""


def _mesure(detail, cle):
    """Contrôle une mesure reçue : tous les champs attendus présents (vérificateur du contrat), chacun un nombre fini.

    ① RÔLE — La seule porte des mesures faites hors de la grille (simplification 1 : la grille ne reçoit jamais d'état).
    ② CONTEXTE D'APPEL — `grille_de_validation`, pour ⑧, ⑨, ⑩ et Q-G2.
    ③ ENTRÉE — `detail` : le dictionnaire de la mesure, ou None · `cle` : le contrôle.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le dictionnaire des champs attendus (et d'eux seuls, plus les champs facultatifs du
      contrat qui sont présents), ou None ; et la raison.
      [rend: 2]
    ⑥ TRAITEMENT — ① les champs attendus : `DETAILS_DES_CONTROLES[cle]` du contrat, sinon
      MESURES_PROPOSEES_HORS_CONTRAT · ② les champs absents, nommés par `CONTRATS_DES_FICHIERS._ecarts_de_cles`
      (le vérificateur du contrat, l.1826, réutilisé et non recopié : R-708) · ③ chaque champ : nombre fini non
      booléen ; `nombre_d_essais`, `n_voisins`, `n_voisins_gagnants` : entiers ≥ 0 (≥ 1 pour `nombre_d_essais`) ;
      `pbo` et `sharpe_degonfle` : dans [0, 1] · ④ (lot ONC-REPLI, 09-12-2026) les champs FACULTATIFS du contrat
      (`CHAMPS_FACULTATIFS_DES_CONTROLES` : pour `sharpe_degonfle`, la méthode du nombre d'essais et sa raison) :
      confrontés par `CONTRATS_DES_FICHIERS.ecarts_des_champs_facultatifs` (un écart → None et la raison), puis gardés
      s'ils sont présents.
    ⑦ UNITÉ — Celle de chaque champ (euros pour `_eur`, probabilités, nombres).
    ⑧ POURQUOI — Relecteur du tour 2, N-A : un {"etat": "PASSE"} vide faisait valider des contrôles NON MESURÉS. Un
      champ en trop n'est pas une mesure manquante : seuls les champs attendus sont gardés.
    ⑨ CE QUI CLOCHE — La grille ne refait pas la mesure : elle exige qu'elle soit entière et bien typée.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as CT
    attendus = list(_contrat("DETAILS_DES_CONTROLES").get(cle) or MESURES_PROPOSEES_HORS_CONTRAT[cle])
    if not isinstance(detail, dict):
        return None, "%s : mesure non reçue" % cle
    ecarts = CT._ecarts_de_cles("mesure %s" % cle, "mesure de %s" % cle,
                                [c for c in detail if c in attendus], attendus)
    if ecarts:
        return None, " ; ".join(ecarts)
    entiers = {"nombre_d_essais": 1, "versions_couvertes": 1, "n_voisins": 0, "n_voisins_gagnants": 0}
    for c in attendus:
        v = detail[c]
        if c in entiers:
            if isinstance(v, bool) or not isinstance(v, int) or v < entiers[c]:
                return None, "%s : %s = %r n'est pas un entier ≥ %d" % (cle, c, v, entiers[c])
        elif not _nombre_fini(v):
            return None, "%s : %s = %r n'est pas un nombre fini" % (cle, c, v)
        elif c in ("pbo", "sharpe_degonfle") and not 0.0 <= v <= 1.0:
            return None, "%s : %s = %r hors de [0, 1]" % (cle, c, v)
    # lot ONC-REPLI (09-12-2026) : les champs FACULTATIFS du contrat (la méthode du nombre d'essais et sa raison) sont
    # GARDÉS quand ils sont présents, après la règle unique du contrat ; une méthode hors contrat ou un repli sans raison
    # rend la mesure refusée (INCONNU), jamais gardée en silence
    ecarts = CT.ecarts_des_champs_facultatifs("mesure %s" % cle, cle, detail)
    if ecarts:
        return None, " ; ".join(ecarts)
    gardes = list(attendus) + [c for c in (CT.CHAMPS_FACULTATIFS_DES_CONTROLES.get(cle) or {}) if c in detail]
    return {c: detail[c] for c in gardes}, ""


def _epoques_calculees(ops, epoques_declarees, types_des_seances, s_epoque, r_epoque, rejet_d_entree, s_preuve=None,
                       seances_d_examen=None, annees_d_examen=None, seances_non_terminees=None):
    """Calcule le contrôle ⑦ DANS la grille : « aucun type de marché perdant à coup sûr, découpage APRÈS COUP » (A-1096 ; ligne E2-AUCUNE-EPOQUE-PERDANTE de la grille).

    ① RÔLE — Aucun des QUATRE TYPES DE MARCHÉ regroupés de l'étape 2, datés APRÈS COUP, n'est perdant à coup sûr
      (A-1096). CE N'EST PAS le contrôle 3 de l'étape 5 (« où la version joue », découpage du JOUR MÊME, A-1105), qui
      N'EST PAS BRANCHÉ (grille : E5-3, E5-OU-LA-VERSION-JOUE). Sur les quatre types regroupés de l'étape 2 (décision de Jean-Luc du 03-12-2026 à 08h25, A-1197 : « MODULE_JUGEMENT lit
      les QUATRE TYPES DE MARCHÉ REGROUPÉS de R-505 v2 (A-1078), et non plus des époques chronologiques contiguës »).
      Rien de ce contrôle ne vient de l'appelant : ni l'état, ni le booléen « gagnant ».
    ② CONTEXTE D'APPEL — `grille_de_validation`, une fois.
    ③ ENTRÉE — `ops` : les opérations gardées (liste, vide si absentes) · `epoques_declarees` : la case `epoques` de la
      déclaration (texte, ou None) · `types_des_seances` : {séance d'examen : type}, rendu par
      `lire_la_case_des_types_de_marche` (ou None) · `s_epoque`, `r_epoque` : la clé `epoque_perdante` et la raison
      s'il manque · `rejet_d_entree` : la raison de la garde si une de ces entrées a été écartée · `s_preuve` : le seuil
      de preuve (0,05 ÷ k), pour le minimum AFFICHÉ seulement, ou None · `seances_d_examen`, `annees_d_examen` : les
      séances du calendrier des années d'examen et la case de la déclaration, gardées par la grille (ou None) ·
      `seances_non_terminees` : les séances des phases non terminées (A-1232, lot V), ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un contrôle, dont le détail ne garde que les champs du contrat (DETAILS_DES_CONTROLES
      ["epoques"], EPOQUE_DU_VERDICT).
      [rend: 1]
    ⑥ TRAITEMENT — ① opérations absentes → INCONNU · ② case `epoques` qui ne porte pas la marque des types figés
      (`CONTRATS_DES_FICHIERS.MARQUE_DES_TYPES_DE_MARCHE_FIGES`) → INCONNU « NON JUGEABLE — epoques » : le format
      chronologique de R-505 v1 n'est plus lu · ③ types non reçus, séances ou années d'examen non reçues → INCONNU ·
      ③bis les types ne portent pas EXACTEMENT les séances d'examen (une séance sans type, ou un type hors des séances)
      → INCONNU « NON JUGEABLE — epoques », qui nomme la première : la garde « trou » et « débordement » de la v1
      reste · ④ seuil absent → INCONNU ·
      ⑤ `controle_des_types_de_marche` ; ValueError ou TypeError → INCONNU · ⑥ garder les champs du contrat.
    ⑦ UNITÉ — Des types de marché ; des probabilités ; gains en EUROS.
    ⑧ POURQUOI — Avant le 03-12-2026, ce contrôle lisait des époques chronologiques contiguës (R-505 v1 ⑦,
      `lire_les_epoques`) ; R-505 v2 les a remplacées par quatre types regroupés et a écarté le contrôle par épisode
      (A-1078). Écrire une époque par épisode réintroduisait ce contrôle, une seule le neutralisait (A-1196 ②) : c'est
      le juge qui s'adapte (A-1197). La grille ne lit aucun fichier : le découpage figé est lu par l'appelant.
    ⑨ CE QUI CLOCHE — ① `lire_les_epoques` et `controle_des_epoques` restent dans ce module (épreuves des époques) mais
      ne sont plus appelés par la grille. ② Voir le ⑨ de `controle_des_types_de_marche` (« où elle joue »).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; `controle_des_types_de_marche` est borné.
      [sort: non]
    """
    if not ops:
        return _controle("INCONNU", raison=rejet_d_entree or "types de marché : opérations non reçues")
    marque = _contrat("MARQUE_DES_TYPES_DE_MARCHE_FIGES")
    if not isinstance(epoques_declarees, str) or not epoques_declarees.strip().startswith(marque):
        return _controle("INCONNU", raison=rejet_d_entree or (
            "NON JUGEABLE — epoques : la case ne nomme pas le découpage figé en quatre types de marché (« %s <chemin> @ "
            "<empreinte> », A-1197) ; reçu %r" % (marque, epoques_declarees)))
    if types_des_seances is None or seances_d_examen is None or annees_d_examen is None:
        return _controle("INCONNU", raison=rejet_d_entree or "types de marché, séances ou années d'examen non reçus")
    bornes = annees_d_examen.split("..") if isinstance(annees_d_examen, str) else []
    if len(bornes) != 2 or not all(len(b.strip()) == 10 and b.strip()[4] == "-" for b in bornes) \
            or not all(bornes[0].strip() <= s <= bornes[1].strip() for s in seances_d_examen):
        return _controle("INCONNU", raison=("NON JUGEABLE — annees_d_examen : %r illisible, ou des séances d'examen en "
                                            "sortent" % (annees_d_examen,)))
    manquent = sorted(set(seances_d_examen) - set(types_des_seances))
    en_trop = sorted(set(types_des_seances) - set(seances_d_examen))
    if manquent or en_trop:
        return _controle("INCONNU", raison=("NON JUGEABLE — epoques : le découpage ne porte pas exactement les séances "
                                            "d'examen (%d sans type, première %s ; %d hors des séances, première %s)"
                                            % (len(manquent), manquent[:1], len(en_trop), en_trop[:1])))
    if s_epoque is None:
        return _controle("INCONNU", raison="types de marché : %s" % r_epoque)
    try:
        if seances_non_terminees is not None and (
                isinstance(seances_non_terminees, (str, bytes))
                or not all(isinstance(d, str) for d in seances_non_terminees)):
            raise TypeError("séances non terminées %r : une collection de dates AAAA-MM-JJ" % (seances_non_terminees,))
        x = controle_des_types_de_marche(ops, types_des_seances, s_epoque, s_preuve,
                                         seances_non_terminees=seances_non_terminees)
    except (ValueError, TypeError) as ex:
        return _controle("INCONNU", raison="types de marché non calculables : %s" % ex)
    attendus = list(_contrat("DETAILS_DES_CONTROLES")["epoques"])
    champs = list(_contrat("EPOQUE_DU_VERDICT"))
    detail = None
    if x["detail"]:
        detail = {c: x["detail"][c] for c in attendus if c != "epoques"}
        detail["epoques"] = [{c: e[c] for c in champs} for e in x["detail"]["epoques"]]
    return _controle(x["etat"], valeur=x["valeur"], seuil=x["seuil"], raison=x["raison"], detail=detail)

def _voisins_exiges(table):
    """Lit dans la table de R-505 le nombre de voisins qui doivent tous gagner et leur écart (« 26 voisins à ±10 %, tous
    gagnants »), confrontés à leurs références.
    ① RÔLE — Le seuil du drapeau des voisins (R-505 ⑩), lu et jamais écrit ici, et refusé s'il est moins strict que sa
      référence (REFERENCES_DES_DRAPEAUX).
    ② CONTEXTE D'APPEL — `grille_de_validation`, une fois.
    ③ ENTRÉE — `table` : le rendu de `table_de_la_loi`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : le nombre de voisins (entier) ou None, l'écart en POURCENTS (nombre) ou None, et la
      raison (vide si les deux nombres sont rendus). Exemple : table du 11-11-2026 → (26, 10.0, "").
      [rend: 3]
    ⑥ TRAITEMENT — ① la case `voisins` doit s'écrire « N voisins à ±E %, … tous gagnants » ; sinon None · ② N au moins
      la référence `voisins_nombre`, E au moins la référence `voisins_ecart_pct` (`_au_moins_aussi_strict`) ; sinon
      None.
    ⑦ UNITÉ — des voisins ; l'écart en POURCENTS du réglage.
    ⑧ POURQUOI — Relecteur du tour 3, D4 : sans référence, « 1 voisin à ±10 %, tous gagnants » avec un voisin
      validait. Le critère : un seuil lu n'est accepté que s'il est au moins aussi strict que sa référence (superviseur
      R-759, 3e saisine, N-D), comme les seuils numériques de `seuil_de_la_loi`.
    ⑨ CE QUI CLOCHE — La référence est un choix délégué au Chat (DÉL-D36), pas une décision de Jean-Luc.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    import re
    v = table.get("voisins", {}).get("valeur", "") if isinstance(table, dict) else ""
    m = re.match(r"^\s*(\d+)\s+voisins\s+à\s+±\s*(\d+(?:[.,]\d+)?)\s*%.*\btous gagnants\b", v or "")
    if not m:
        return None, None, "case « voisins » absente ou illisible à la table de R-505 : « %s »" % v
    n, ecart = int(m.group(1)), float(m.group(2).replace(",", "."))
    for nom, x in (("voisins_nombre", n), ("voisins_ecart_pct", ecart)):
        r = _au_moins_aussi_strict(nom, x, REFERENCES_DES_DRAPEAUX[nom])
        if r:
            return None, None, r
    return n, ecart, ""


def _frais_exiges(table):
    """Lit dans la table de R-505 le multiplicateur des frais du drapeau « frais doublés » (« courtage et taxe × 2, gain
    > 0 »), confronté à sa référence.
    ① RÔLE — Le seuil du second drapeau de R-505 ⑩, lu et jamais écrit ici.
    ② CONTEXTE D'APPEL — `grille_de_validation`, une fois.
    ③ ENTRÉE — `table` : le rendu de `table_de_la_loi`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le multiplicateur (nombre) ou None, et la raison. Exemple : table du 11-11-2026 → (2.0, "").
      [rend: 2]
    ⑥ TRAITEMENT — ① la case `frais_doubles` doit porter « × M » et « gain > 0 » ; sinon None · ② M au moins la
      référence `frais_multiplicateur` ; sinon None.
    ⑦ UNITÉ — un multiplicateur sans unité.
    ⑧ POURQUOI — Jusqu'au tour 3, la grille ne lisait pas cette case : une mesure faite à frais × 1 passait pour une
      mesure à frais doublés (même défaut que D4, relecteur du tour 3).
    ⑨ CE QUI CLOCHE — La référence est un choix délégué au Chat (DÉL-D36).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    import re
    v = table.get("frais_doubles", {}).get("valeur", "") if isinstance(table, dict) else ""
    m = re.search(r"×\s*(\d+(?:[.,]\d+)?)\b", v or "")
    if not m or "gain > 0" not in v:
        return None, "case « frais_doubles » absente ou illisible à la table de R-505 : « %s »" % v
    mult = float(m.group(1).replace(",", "."))
    r = _au_moins_aussi_strict("frais_multiplicateur", mult, REFERENCES_DES_DRAPEAUX["frais_multiplicateur"])
    if r:
        return None, r
    return mult, ""


def _au_moins_aussi_strict(nom, valeur, reference, k=None):
    """Dit si un seuil lu est au moins aussi strict que sa référence, et sinon pourquoi.
    ① RÔLE — L'UNIQUE comparaison d'un seuil lu à sa référence (superviseur R-759, 3e saisine, N-D), pour les seuils
      numériques (`seuil_de_la_loi`) et ceux des drapeaux (`_voisins_exiges`, `_frais_exiges`).
    ② CONTEXTE D'APPEL — `seuil_de_la_loi`, `_voisins_exiges`, `_frais_exiges`.
    ③ ENTRÉE — `nom` : la clé, pour la raison · `valeur` : le nombre lu · `reference` : (sens « <= » ou « >= », texte
      « 0,05 » ou « 0,05 ÷ k », source) · `k` : le nombre de stratégies jugées, si la référence le divise.
    ④ CONDITIONS D'ENTRÉE — `reference` vient de REFERENCES_DE_STRICTESSE ou REFERENCES_DES_DRAPEAUX.
    ⑤ SORTIE — UNE valeur : "" si le seuil est accepté, sinon la raison du refus.
      [rend: 1]
    ⑥ TRAITEMENT — calculer la référence (`_reference`) ; « <= » : la valeur ne la dépasse pas ; « >= » : elle ne lui est
      pas inférieure ; l'égalité est acceptée.
    ⑦ UNITÉ — celle du seuil.
    ⑧ POURQUOI — Une seule écriture de la comparaison : deux implémentations d'une même chose divergent (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    sens, ref_texte, source = reference
    ref, r = _reference(ref_texte, k)
    if ref is None:
        return "référence de « %s » non calculable : %s" % (nom, r)
    if (sens == "<=" and not valeur <= ref) or (sens == ">=" and not valeur >= ref):
        return "« %s » = %r MOINS STRICT que la référence %s %s (%s)" % (nom, valeur, sens, ref_texte, source)
    return ""


def _contrat(nom):
    """Lit une liste du contrat `programmes/CONTRATS_DES_FICHIERS.py` (R-708 : les mots et l'ordre n'y vivent qu'une fois).
    ① RÔLE — Donner à la grille l'ordre des contrôles, les états, les rôles et les mots du verdict.
    ② CONTEXTE D'APPEL — `grille_de_validation`, `verdict_par_inclusion`, `_garde_d_entree` ; `etalon_hasard` (le nom
      de la case des grappes non placées faute d'actions permises, superviseur R-759 du 17-12-2026, A2).
    ③ ENTRÉE — `nom` : un nom de ce module.
    ④ CONDITIONS D'ENTRÉE — le contrat est voisin
    de ce module.
    ⑤ SORTIE — UNE valeur : l'objet nommé.
      [rend: 1]
    ⑥ TRAITEMENT — importer, lire.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — peut ajouter un dossier à `sys.path` (`_commun`).
    ⑪ TERMINAISON — Rend la main ; lève ImportError ou AttributeError.
      [sort: non]"""
    _commun()
    import CONTRATS_DES_FICHIERS
    return getattr(CONTRATS_DES_FICHIERS, nom)


# ─────────────────────────────────────────────────────────────────────
# CALIBRAGE — ce module se prouve lui-meme, comme le socle commun
# ─────────────────────────────────────────────────────────────────────

def _calibrage():
    """Reproduit des resultats DEJA CONNUS. Rend (ok, lignes).

    POURQUOI CE BLOC EXISTE : les docstrings de ce fichier annoncaient des
    calibrages — « 33 episodes retrouves exactement », « 43,08 % et 59,09 % au
    centieme » — mais AUCUN n'etait executable. Un calibrage qu'on ne peut pas
    rejouer n'est pas un calibrage, c'est une affirmation. Defaut releve le
    29/08 par relecture adverse, sur un fichier livre la meme nuit qu'un socle
    qui, lui, se prouvait.

    ① RÔLE — Rendre les affirmations du fichier REJOUABLES. Les textes de ce
      module annonçaient des résultats retrouvés au centième sans qu'aucune
      commande ne permette de le vérifier. Cette fonction refait ces calculs sur
      des données dont on connaît la réponse, et dit si chacun tombe juste.
      Mesuré le 19-09-2026 dans une copie du dépôt : 23 contrôles affichés, tous
      en OK, code de sortie 0.
    ② CONTEXTE D'APPEL — Un seul appelant : le lancement du programme en ligne
      de commande, une fois. Elle n'est jamais appelée par un autre programme —
      recherche dans tous les fichiers `.py` de `programmes/` le 19-09-2026,
      zéro ligne hors de ce fichier.
    ③ ENTRÉE — Aucun paramètre. Toutes les données de contrôle sont fabriquées
      dans son corps : deux calendriers de 300 et 90 séances, un de 120, des
      listes d'opérations construites pour donner un résultat connu, et un faux
      module de positions qui applique un taux de frais de 0,15 %.
    ④ CONDITIONS D'ENTRÉE — Aucune. Elle ne lit ni fichier ni réglage, et ne
      dépend d'aucune donnée réelle : elle tourne à l'identique sur un dépôt
      vide.
    ⑤ SORTIE — DEUX valeurs (2) dans le cas normal, UNE seule (1) quand un contrôle
      s'arrête tôt : d'abord un booléen, vrai si tous les contrôles
      sont passés ; ensuite la liste des lignes à afficher, une par contrôle,
      chacune portant son intitulé et la mention OK ou ECHEC, et pour un échec
      la valeur obtenue et celle attendue.
      [rend: 2]
    ⑥ TRAITEMENT — ① préparer une fonction interne qui compare une valeur
      obtenue à une valeur attendue, avec une tolérance, et compose la ligne ·
      ② vérifier les deux points morts documentés de l'ÉTUDE 11 · ③ vérifier le
      calcul des frais à deux branches contre un faux module, et que les deux
      branches diffèrent bien · ④ vérifier le découpage en trois fenêtres et sa
      couverture du calendrier · ⑤ vérifier qu'une fenêtre sous son point mort
      est dénoncée, et qu'une fenêtre au-dessus tient · ⑥ vérifier que la fin
      affichée d'une fenêtre est la séance exacte une fois la zone retirée
      déduite, et qu'elle diffère de la fin du découpage · ⑦ vérifier que les
      opérations écartées par cette zone sont comptées et ne valent pas zéro ·
      ⑧ vérifier que le résumé rend bien le taux exact et non l'arrondi ·
      ⑨ vérifier les deux bornes de Wilson, et que le même taux sur deux tailles
      d'échantillon donne deux verdicts opposés · ⑩ vérifier que la zone retirée
      ne peut pas être plus courte que l'horizon, et qu'elle a un plancher de
      21 séances · ⑪ vérifier la plus longue série de pertes et le comptage des
      sorties sur saut · ⑫ rendre le verdict et les lignes.
    le résumé : le fichier `registre_experiences_resume.csv`, une ligne par balayage — une série d'essais faits d'un coup sur une même stratégie
    une fenêtre : un morceau de la période, jugé séparément des autres
    ⑦ UNITÉ — Les tolérances sont dans l'unité de ce qui est comparé : au
      centième de POURCENT pour les points morts, au dixième pour les bornes de
      Wilson, au dix-millième pour le taux exact, exacte pour les comptes.
    ⑧ POURQUOI — Un contrôle s'écrit sur ce qu'on vient de CHANGER, pas sur ce
      qu'on vient de voir, et ce fichier porte quatre traces de cette règle
      apprise en une journée. Les deux premiers contrôles de point mort
      appellent la branche de repli aux frais forfaitaires : ils ne touchent
      jamais le calcul à deux branches ajouté le 29-08-2026, et le sabotage fait
      le jour même — remettre les frais du gain sur les deux branches — les
      laissait passer. Le contrôle du verdict par point mort a été ajouté pour
      la même raison : les seize autres appelaient la fonction SANS point mort,
      donc le chemin neuf n'était jamais parcouru.
      Le contrôle de la zone retirée comparait au départ deux nombres écrits en
      dur, 30 et 30, sans lire ce que la fonction rend : le sabotage du
      29-08-2026, qui remettait une largeur de 1 en dur, le laissait passer
      toujours. Un témoin qui ne peut pas tomber ne garde rien.
      Et le contrôle de la fin affichée vérifie LA SÉANCE EXACTE et pas seulement
      qu'elle diffère de la fin du découpage, parce qu'un décalage d'une séance
      passerait autrement.
    ⑨ CE QUI CLOCHE —
      ① Six des quinze fonctions du fichier ne sont couvertes par aucun
      contrôle. Recherche de chaque nom dans le corps de cette fonction le
      19-09-2026 : `episodes`, `borne_basse_gain`, `etalon_hasard`,
      `courbe_quotidienne`, `_exiger_des_fractions` et `_impossible` sont
      absents, `point_mort` aussi. Les deux dernières sont les gardes d'unité
      ajoutées le 13-09-2026 : rien ne prouve qu'elles lèvent encore.
      ② Le texte de cette fonction cite « 33 episodes retrouves exactement »
      comme exemple de ce qu'elle a rendu rejouable, et ce calibrage-là est
      justement celui qui ne l'est pas. Un lecteur qui lit ce texte croit que le
      défaut a été fermé partout. (05-11-2026 : `episodes` est retirée, n°106 ;
      voir le ⑨③ de l'en-tête du fichier.)
      ③ Les contrôles sont écrits en dur dans le corps de la fonction, dont les
      trois calendriers fabriqués qui attribuent 28 jours à chaque mois. Ces
      dates ne sont pas de vraies séances de bourse : elles suffisent pour
      vérifier un découpage, elles ne vérifient rien de ce qui dépend du
      calendrier réel.
      ④ La fonction interne de comparaison exige une soustraction entre la
      valeur obtenue et la valeur attendue. Un contrôle qui compare deux valeurs
      non numériques doit donc se ramener à un booléen, ce que font six des
      contrôles écrits ici ; sur un booléen, la tolérance n'a plus de sens et
      vaut zéro par défaut, ce que rien ne dit.
    ⑩ EFFET — N'écrit aucun fichier, ne touche pas au réseau, et n'affiche rien
      elle-même : elle rend des lignes que son appelant affiche. Elle EXÉCUTE
      cinq fonctions du fichier sur des données fabriquées.
    ⑪ TERMINAISON — Rend toujours la main dans l'état d'aujourd'hui. PEUT NE PAS
      REVENIR si une fonction contrôlée se met à lever : `point_mort_en_fractions`
      lève sur un seuil qui n'est pas une fraction, et l'erreur remonterait
      jusqu'au lancement du programme, qui s'arrêterait sans afficher le verdict.
      Aucun rattrapage n'est posé ici.
      [sort: non]
    ⑫ DÉFINITIONS
      un calibrage : la vérification qu'un programme retrouve un résultat déjà
        connu ; s'il ne le retrouve plus, on n'utilise pas ce qu'il produit
      un sabotage : le retrait, dans une copie du socle, de la ligne de correction qu'une épreuve donnée est censée surveiller.
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      la borne basse de Wilson : le taux de réussite le plus défavorable qui
        reste compatible avec ce qui a été observé
      l'embargo : l'élargissement de l'écart entre les deux parties, ici la zone de séances retirée des comptes
      une séance : une journée de bourse pour une valeur, avec son ouverture, son plus haut, son plus bas, sa clôture et son volume.
      l'horizon : le nombre de séances pendant lesquelles une position est tenue
        si ni l'objectif de gain ni la perte acceptée ne sont atteints
      l'ÉTUDE 11 : l'étude datée du projet qui fixe la méthode de jugement des
        stratégies
      le socle : le programme programmes/FABRIQUER_LE_SOCLE.py et le fichier qu'il écrit, qui rangent chaque fichier d'une racine en VIVANT quand une chaîne d'appels y mène, en PRÉSUMÉ quand aucun lien n'est détecté dans un dossier qui fait autorité, et en DORMANT quand aucun lien n'est détecté ailleurs.
    """
    L, ok = [], True

    def dire(lib, obtenu, attendu, tol=0.0):
        """Compare un chiffre obtenu au chiffre attendu et enregistre le verdict.

        ① RÔLE — Porter un cas de calibrage : dire si une fonction du module rend encore
        ce qu'elle rendait quand le calibrage a été écrit. Sans elle, chaque cas devrait
        écrire sa propre comparaison, et la moindre différence de rédaction ferait
        diverger les verdicts.
        ② CONTEXTE D'APPEL — Définie dans `_calibrage` et appelée par elle seule, une
        fois par cas.
        ③ ENTRÉE — `lib` : le libellé du cas, affiché sur 52 caractères · `obtenu` : le
        chiffre que la fonction vient de rendre · `attendu` : le chiffre de référence,
        écrit dans le calibrage · `tol` : l'écart toléré, zéro par défaut, employé pour
        les calculs à virgule.
        ④ CONDITIONS D'ENTRÉE — `obtenu` et `attendu` doivent être des nombres : la
        soustraction est faite sans protection. La liste `L` et la variable `ok` doivent
        exister dans `_calibrage`.
        ⑤ SORTIE — Ne rend rien.
          [rend: rien]
        ⑥ TRAITEMENT — ① mesurer l'écart absolu entre l'obtenu et l'attendu · ② le
        comparer à la tolérance · ③ éteindre `ok` dès qu'un cas tombe, sans jamais le
        rallumer · ④ ajouter au compte rendu une ligne « OK » ou « ECHEC », et dans le
        second cas les deux chiffres.
        ⑦ UNITÉ — Celle de l'appelant : un pourcent, un euro ou un compte, selon le cas
        éprouvé. Elle ne la connaît pas et ne la vérifie pas.
        ⑧ POURQUOI — Le verdict d'ensemble est un ET : un seul cas tombé fait tomber le
        calibrage entier. Écrire `ok = ok and passe` plutôt que `ok = passe` est ce qui
        l'assure — sinon le dernier cas effacerait les précédents.
        ⑨ CE QUI CLOCHE — Elle ne connaît pas l'unité de ce qu'elle compare : une
        tolérance de 0,01 vaut un centime sur un euro et un point de pourcentage sur un
        taux. Un chiffre ne s'emploie qu'avec ce qu'il mesure, et ici il voyage sans son
        unité (R-708). Et un `obtenu` qui n'est pas un nombre lève une erreur de type
        plutôt que de faire tomber le cas. Relevé par lecture du code le 20-09-2026.
        ⑩ EFFET — AJOUTE une ligne à la liste `L` de `_calibrage` et modifie sa variable
        `ok`, toutes deux par effet de bord.
        ⑪ TERMINAISON — Rend la main, sauf si `obtenu` ou `attendu` n'est pas un nombre :
        la soustraction lève alors et l'erreur remonte à `_calibrage`. Aucun de ses
        appels ne se termine.
          [sort: non]
        """
        nonlocal ok
        passe = abs(obtenu - attendu) <= tol
        ok = ok and passe
        L.append(f"  {lib:<52} {'OK' if passe else 'ECHEC'}"
                 + ("" if passe else f"  obtenu {obtenu} attendu {attendu}"))

    # LE VRAI MODULE DES POSITIONS, A COTE DE CE FICHIER (A-550, 29-10-2026). Jusque-la, ce
    # calibrage employait un forfait de 300 € ecrit ici, et une fausse fonction de frais a
    # 0,0015 ecrite en dur : deux copies d'un tarif. Il rejoue desormais les chiffres
    # connus sous le bareme qui les a produits, nomme dans donnees/BAREME_FRAIS.csv.
    import importlib.util as _ilu, os as _os
    _sp = _ilu.spec_from_file_location(
        "_positions_du_calibrage", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "MODULE_POSITIONS.py"))
    _mp = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_mp)
    # les deux points mort documentes dans l'ETUDE 11, sous le forfait historique de 300 €
    dire("point mort +4,0/-2,5 = 43,08 % (forfait historique)",
         round(point_mort_en_fractions(0.040, 0.025, _mp, "AIRBUS", "2026-07-27", "HIST_FORFAIT_300"), 2), 43.08, 0.01)
    dire("point mort +1,2/-1,0 = 59,09 % (forfait historique)",
         round(point_mort_en_fractions(0.012, 0.010, _mp, "AIRBUS", "2026-07-27", "HIST_FORFAIT_300"), 2), 59.09, 0.01)
    # ON ECRIT LE CONTROLE DE CE QU'ON VIENT DE CHANGER, PAS DE CE QU'ON VIENT DE VOIR.
    # Les deux controles ci-dessus passent par un forfait egal sur les deux branches : ils
    # ne touchent jamais la difference entre sortie au gain et sortie au stop (29/08 : en
    # remettant les frais du gain sur les deux branches, le calibrage passait TOUJOURS).
    _pm = point_mort_en_fractions(0.05, 0.02, _mp, "AIRBUS", "2026-07-27", "HIST_COURTAGE_SANS_TTF")
    dire("point mort a deux branches de frais = 32,86 %", round(_pm, 2), 32.86, 0.01)
    # une sortie au stop coute MOINS cher qu'une sortie au gain : si les deux
    # branches etaient confondues, le point mort remonterait a 32,96
    dire("les deux branches different bien", round(_pm, 2) != 32.96, True)
    # LA TAXE (A-550) : +4 % / -2,5 % sur une valeur taxee en 2026, bareme reel — 49,25 %
    # (ETUDE 18, S3, calcul du 08-10-2026 aux frais exacts de chaque issue) ; sur Airbus,
    # non taxee, le courtage seul : 43,08 % (100 x 2 796,25 / 6 490,25 ; recalcule le 29-10-2026,
    # le texte disait 43,25 %).
    dire("point mort +4,0/-2,5 = 49,25 % sur une valeur taxee (bareme reel)",
         round(point_mort_en_fractions(0.040, 0.025, _mp, "BUREAU_VERITAS", "2026-07-27"), 2), 49.25, 0.01)
    _pc, _qui = point_mort_pire_cas(0.040, 0.025, ["AIR", "BVI"], "2026-07-27", _mp)
    dire("le pire cas d'un univers retient la valeur taxee (BVI)", 1.0 if _qui == "BVI" else 0.0, 1.0)
    # LE POINT MORT DES OPERATIONS JOUEES (decision de Jean-Luc du 29-10-2026 a 21h28, « A ») :
    # la MOYENNE, et non le pire cas. A la main, +4 % / -2,5 %, bareme reel, 100 000 € :
    #   Airbus (non taxee) : achat 150, vente au gain 156, vente au stop 146,25
    #     100 x (2 500 + 150 + 146,25) / ((4 000 - 150 - 156) + (2 500 + 150 + 146,25)) = 43,0839 %
    #   Bureau Veritas (taxee 0,4 %) : achat 150 + 400 = 550
    #     100 x (2 500 + 550 + 146,25) / ((4 000 - 550 - 156) + (2 500 + 550 + 146,25)) = 49,2469 %
    #   moyenne des deux : (43,0839 + 49,2469) / 2 = 46,1654 % — le pire cas rendrait 49,25.
    dire("point mort des operations : moyenne AIR + BVI = 46,17 %",
         round(point_mort_des_operations(0.040, 0.025, [{"valeur": "AIR", "date_entree": "2026-07-27"},
                                                        {"valeur": "BVI", "date_entree": "2026-07-27"}], _mp), 2),
         46.17, 0.01)

    # LES FENETRES GLISSANTES DECOUPENT LE TEMPS EN PARTS EGALES.
    _cal2 = {f"2026-{1 + i // 28:02d}-{1 + i % 28:02d}" for i in range(300)}
    _ops2 = [{"date_signal": d, "net": 1.0} for d in sorted(_cal2)]
    _f = fenetres_glissantes(_ops2, _cal2, n=3, embargo=0)
    dire("trois fenetres rendues", _f["n_fenetres"], 3)
    dire("les trois couvrent tout le calendrier",
         sum(x["n"] for x in _f["fenetres"]), len(_cal2))

    # LE VERDICT DES FENETRES DOIT PORTER SUR LE POINT MORT, PAS SUR LE GAIN.
    # Sans ce temoin, la correction du 29/08 — celle qui a supprime la phrase
    # « les trois fenetres sont GAGNANTES » alors qu'une etait sous son point
    # mort — n'etait gardee par rien : les seize autres controles appelaient la
    # fonction SANS point mort, donc le chemin neuf n'etait jamais parcouru.
    # Quatrieme correction sans filet dans la meme journee.
    # On fabrique une fenetre dont on SAIT qu'elle est sous son point mort.
    _cal3 = {f"2026-{1 + i // 28:02d}-{1 + i % 28:02d}" for i in range(90)}
    _j3 = sorted(_cal3)
    _o3 = ([{"date_signal": d, "net": 1.0} for d in _j3[:12]]
           + [{"date_signal": d, "net": -1.0} for d in _j3[12:30]])
    _f3 = fenetres_glissantes(_o3, _cal3, n=1, embargo=0, point_mort_pct=90.0)
    dire("une fenetre sous son point mort est DENONCEE",
         _f3.get("n_sous_le_point_mort"), 1)
    dire("et le verdict d'ensemble ne dit pas qu'elles tiennent",
         _f3.get("toutes_tiennent"), False)
    _f4 = fenetres_glissantes(_o3, _cal3, n=1, embargo=0, point_mort_pct=1.0)
    dire("au-dessus du point mort, elle TIENT", _f4.get("toutes_tiennent"), True)
    # la fin affichee est celle REELLEMENT jugee, embargo deduit
    # IL FAUT AU MOINS DEUX FENETRES POUR QU'UN TROU D'EMBARGO EXISTE.
    # Avec une seule fenetre, l'embargo ne mord que sur la toute fin ; le
    # premier temoin ecrit ici comparait donc a zero et tombait a juste titre.
    # LES OPERATIONS DOIVENT COUVRIR TOUT LE CALENDRIER pour que l'embargo
    # morde : avec des operations groupees au debut, il ne retire rien et le
    # temoin comparait a zero.
    _o5 = [{"date_signal": d, "net": 1.0} for d in sorted(_cal3)]
    _f5 = fenetres_glissantes(_o5, _cal3, n=2, embargo=10, point_mort_pct=50.0)
    # le temoin verifie la BONNE seance, pas seulement qu'elle differe :
    # un decalage d'une seance passerait sinon.
    _cal5 = sorted(_cal3)
    _t2 = len(_cal5) // 2
    dire("la fin affichee est la seance exacte, embargo deduit",
         _f5["fenetres"][0]["fin"] == _cal5[_t2 - 10 - 1], True)
    dire("et elle differe bien de la fin du decoupage",
         _f5["fenetres"][0]["fin"] != _f5["fenetres"][0]["fin_decoupage"], True)
    # ce que l'embargo ecarte est COMPTE, jamais tu
    dire("les operations ecartees par l'embargo sont comptees",
         _f5["n_ecartees_embargo"], _f5["n_operations"] - _f5["n_dans_fenetres"])
    dire("et elles ne sont pas zero quand l'embargo mord",
         _f5["n_ecartees_embargo"] > 0, True)

    # _resume DOIT RENDRE LE TAUX EXACT, sinon la correction de l'arrondi est
    # inerte : c'est cette fonction, et non `resumer()` du juge des stratégies, qui alimente
    # `wilson_bas`. Temoin exige par Cowork le 29/08, sans quoi la correction
    # retombera — elle est deja tombee une fois.
    _r = _resume([{"net": 1.0}] * 12 + [{"net": -1.0}] * 9)
    dire("_resume rend wr_exact", "wr_exact" in _r, True)
    dire("_resume : wr_exact n'est PAS l'arrondi",
         round(_r.get("wr_exact", 0), 4), round(100 * 12 / 21, 4), 0.0001)

    # LA BORNE BASSE DE WILSON, sur les deux cas mesures le 29/08.
    # On passe le taux EXACT, jamais l'arrondi d'affichage : 7/12 vaut
    # 58,333... et non 58,3, et l'ecart deplace la borne d'un dixieme. Un
    # temoin nourri d'un arrondi mesure l'arrondi, pas le calcul.
    dire("Wilson 7 sur 12 = 32,0 %", round(wilson_bas(12, 100 * 7 / 12), 1), 32.0, 0.05)
    dire("Wilson 12 sur 21 = 36,5 %", round(wilson_bas(21, 100 * 12 / 21), 1), 36.5, 0.05)
    # et le cas qui fonde la mesure : le meme taux, deux tailles, deux verdicts
    dire("meme taux, 12 op -> SOUS le point mort de 32,86",
         wilson_bas(12, 100 * 7 / 12) < 32.86, True)
    dire("meme taux, 21 op -> AU-DESSUS",
         wilson_bas(21, 100 * 12 / 21) > 32.86, True)

    # L'EMBARGO NE PEUT PAS ETRE PLUS COURT QUE L'HORIZON.
    # La premiere version de ce controle comparait DEUX LITTERAUX — 30 et 30 —
    # sans jamais lire ce que la fonction rend. Preuve par sabotage le 29/08 :
    # en remettant embargo_seances=1 en dur, le calibrage passait TOUJOURS.
    # Un temoin qui ne peut pas tomber ne garde rien.
    _cal = {f"2026-0{1+i//28}-{1+i%28:02d}" for i in range(120)}
    _faux = [{"date_signal": d, "net": 1.0} for d in sorted(_cal)[:40]]
    _fr = frontiere_de_la_fiche({}, _cal, None)     # la frontière est exigée depuis le 12-11-2026 (M1)
    _r = coupure_70_30(_faux, _cal, horizon=30, frontiere=_fr)
    dire("embargo >= horizon (30 -> 30)", _r.get("embargo_seances"), 30)
    _r21 = coupure_70_30(_faux, _cal, horizon=5, frontiere=_fr)
    dire("embargo plancher a 21 si horizon court", _r21.get("embargo_seances"), 21)

    # la plus longue serie de pertes
    faux = [{"date_signal": f"2026-01-{i:02d}", "net": n}
            for i, n in enumerate([1, -1, -1, -1, 1, -1, -1], start=1)]
    dire("plus longue serie de pertes = 3", plus_longue_serie_de_pertes(faux), 3)

    # le glissement compte les sorties sur saut
    g = glissement([{"motif": "TP"}, {"motif": "TP_GAP"}, {"motif": "SL_GAP"}])
    dire("glissement : 2 sauts sur 3", g["n_sauts"], 2)
    return ok, L


if __name__ == "__main__":
    import sys
    print("MODULE_JUGEMENT — calibrage\n")
    ok, lignes = _calibrage()
    for l in lignes:
        print(l)
    print("\n  " + ("CALIBRAGE OK." if ok
                    else "CALIBRAGE ECHOUE — ne rien construire dessus."))
    sys.exit(0 if ok else 1)


def point_mort(*a, **k):
    """L ANCIEN NOM REFUSE — Y1 de Cowork, 13-09-2026.

    Deux fonctions portaient ce nom, prenaient les deux memes arguments, et les
    attendaient dans des unites OPPOSEES. Cowork a reproduit ma quasi-faute du
    12-09 en les croisant : `JUGEMENT.point_mort(4.0, 2.5)` rend 38,51 %.
    **Plausible, silencieux, et faux — aucun controle de sortie ne l attrape.**
    La garde [0 ; 100] ne ferme que la moitie bruyante, celle qui rend 500 %.
    **SEUL LE NOM FERME LA MOITIE SILENCIEUSE.** On ne supprime pas l ancien nom
    sans bruit : il leve, et il dit ou aller.

    ① RÔLE — Empêcher qu'un appel écrit avec l'ancien nom continue de marcher en
      silence, et dire où aller. Le nom `point_mort` a désigné deux fonctions
      différentes dans le dépôt, qui prenaient les deux mêmes arguments dans des
      unités opposées. Supprimer purement et simplement l'ancien nom aurait fait
      tomber l'appelant sur un message de Python qui ne dit rien ; le garder
      comme piège nommé fait tomber l'appelant sur un message qui dit quelle
      fonction employer selon l'unité qu'il a en main.
    ② CONTEXTE D'APPEL — Aucun appelant, et c'est le but. Recherche du nom
      `point_mort(` dans tous les fichiers `.py` de `programmes/` le
      19-09-2026 : aucun appel de cette fonction, les deux appelants du calcul
      passant par `point_mort_en_fractions`. Elle est faite pour être appelée
      par erreur, par du code écrit avant le 13-09-2026.
    ③ ENTRÉE — `a` reçu comme `*a` : tous les arguments positionnels, quels qu'ils soient ·
      `**k` : tous les arguments nommés. Aucun n'est lu : la fonction accepte
      n'importe quel appel pour pouvoir le refuser plutôt que de laisser Python
      se plaindre d'un nombre d'arguments.
      `k`
④ CONDITIONS D'ENTRÉE — Aucune. Tout appel est accepté, et tout appel est
      refusé.
    ⑤ SORTIE — Ne rend rien : elle lève toujours, sans exception.
      [rend: rien]
    ⑥ TRAITEMENT — ① lever une erreur portant trois lignes : que ce nom n'existe
      plus parce que l'unité doit voyager avec le nom, que des seuils en
      fractions appellent `point_mort_en_fractions`, et que des seuils en
      pourcents appellent `point_mort_en_pourcents` de
      `programmes/MESURER_LA_PERFORMANCE_Lun_17-08-2026_19h30.py`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un nom retiré sans bruit laisse le code qui l'employait tomber
      sur un message générique, à un endroit qui ne dit pas quoi faire. Un nom
      retiré AVEC bruit dit trois choses au même endroit : que le nom a disparu,
      pourquoi, et lequel employer selon ce qu'on a en main. Le danger qui a
      justifié ce retrait est mesuré : croisées, les deux fonctions homonymes
      rendaient 38,51 % au lieu de 43,08 %, un chiffre plausible qu'aucun
      contrôle de sortie n'attrape, parce que la garde sur l'intervalle 0 à 100
      ne ferme que la moitié bruyante.
    ⑨ CE QUI CLOCHE —
      ① Elle est définie APRÈS le bloc de lancement en ligne de commande, qui se
      termine par une sortie du programme. Vérifié le 19-09-2026 : à l'import,
      la fonction existe bien et lève comme prévu ; lancé en ligne de commande,
      le programme sort avant d'atteindre sa définition. Le piège ne vaut donc
      que pour le module importé. Aucun appelant n'est concerné aujourd'hui,
      mais un lecteur qui parcourt le fichier de haut en bas voit du code après
      la sortie du programme et ne sait pas s'il s'exécute.
      ② L'erreur levée est du type qui signale un attribut manquant, alors que
      l'attribut existe. Un appelant qui se protégerait en cherchant si le
      module porte ce nom le trouverait, et croirait pouvoir l'appeler.
      ③ Aucun contrôle de calibrage ne vérifie qu'elle lève encore. Recherche du
      nom `point_mort` dans le corps de `_calibrage` le 19-09-2026 : absent. Le
      jour où la levée serait remplacée par un calcul, les 23 contrôles
      passeraient toujours.
    ⑩ EFFET — Aucun : elle lève. Aucun fichier, aucun réseau, rien d'affiché,
      aucune donnée modifiée.
    ⑪ TERMINAISON — Elle ne rend jamais la main : elle lève systématiquement. Si
      l'appelant ne rattrape pas, le programme appelant s'arrête. Aucun de ses
      appels ne se termine, puisqu'elle n'en fait aucun.
      [sort: oui]
    ⑫ DÉFINITIONS
      le point mort : le taux de réussite en dessous duquel une stratégie perd
        de l'argent
      une fraction : la façon d'écrire un pourcentage entre 0 et 1 — 0,040 pour
        +4 % — par opposition au pourcent, qui écrirait 4.0
      Cowork : le relecteur du projet, qui clone le dépôt, casse le code et rend
        ses cassures par écrit
    """
    raise AttributeError(
        "point_mort() n existe plus : l unite doit voyager avec le nom.\n"
        "  · seuils en FRACTIONS (0.040, 0.025) -> point_mort_en_fractions()\n"
        "  · seuils en POURCENTS (4.0, 2.5)     -> "
        "MESURER_LA_PERFORMANCE.point_mort_en_pourcents()")
