#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_BAISSES_DE_SUITE.py — Dim 27-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « N clôtures en baisse de suite » du livre de Connors, sans filtre.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — trois colonnes de `donnees/cac40_strategies.csv` :
    module_signal   = programmes/MODULE_SIGNAL_BAISSES_DE_SUITE.py
    fonction_signal = signaux_baisses_de_suite
    reglages_signal = {"baisses": 3}
Le JSON reste seul sur sa ligne : l'épreuve d'arrivée des signaux la lit, et un mot derrière lui la rend illisible.

① RÔLE — L'achat de l'idée C-102 du catalogue. La vente (au bout de quelques séances) s'écrit dans la fiche, pas ici.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py`, pour une fiche qui le nomme ;
  `signaux_baisses_de_suite` est appelée par `jouer`, une fois par morceau de série de chaque valeur. Chargé aussi par
  `programmes/MODULE_SIGNAL_FIN_DE_MOIS.py`, qui lui demande si une séance finit une suite de baisses (R-708).
③ ENTRÉE — Voir `signaux_baisses_de_suite`.
④ CONDITIONS D'ENTRÉE — —
⑤ SORTIE — Le module expose `finit_une_suite_de_baisses`, `signaux_baisses_de_suite` et `memoire_signaux_baisses_de_suite`.
  [rend: 3]
⑥ TRAITEMENT — Voir les trois fonctions.
⑦ UNITÉ — Des clôtures, en euros ; les durées en SÉANCES.
⑧ POURQUOI — Connors et Alvarez, « Short Term Trading Strategies That Work » (2009), chapitre 3 : après trois jours de baisse
  d'affilée, l'indice S&P 500 a monté plus de quatre fois son gain moyen d'une semaine.
⑨ CE QUI CLOCHE — ① Une clôture ÉGALE à la veille interrompt la suite : le livre ne le dit pas ; choix à valider par Jean-Luc.
  ② Le livre mesure un INDICE, pas des actions, et ne donne aucun exemple daté dans nos fiches : règle non calibrée.
⑩ EFFET — Aucun.
⑪ TERMINAISON — Rend la main. [sort: non]
"""


def _controler_les_baisses(baisses):
    """Refuse un nombre de baisses mal formé.

    ① RÔLE — La seule écriture de ce contrôle, partagée par les deux fonctions nommées par une fiche.
    ② CONTEXTE D'APPEL — `signaux_baisses_de_suite` et `memoire_signaux_baisses_de_suite`, à leur entrée.
    ③ ENTRÉE — `baisses` : lu dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — un entier ≥ 1, jamais un booléen.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Zéro baisse exigée achèterait chaque jour, sans le dire.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if type(baisses) is not int or baisses < 1:
        raise ValueError("signaux_baisses_de_suite : baisses doit etre un entier >= 1 (lu %r)" % (baisses,))


def finit_une_suite_de_baisses(clotures, i, baisses):
    """Dit si les `baisses` dernières clôtures, jour `i` compris, sont chacune plus basses que celle de la veille.

    ① RÔLE — La seule écriture de « tant de baisses de suite » pour les signaux du livre (R-708).
    ② CONTEXTE D'APPEL — `signaux_baisses_de_suite`, et `signaux_fin_de_mois` de MODULE_SIGNAL_FIN_DE_MOIS, une fois par séance.
    ③ ENTRÉE — `clotures` : la liste des clôtures d'UNE valeur, dans l'ordre du temps · `i` : le rang du jour · `baisses` :
      combien de baisses.
    ④ CONDITIONS D'ENTRÉE — `0 <= i < len(clotures)` ; `baisses` entier ≥ 0 (0 : aucune baisse exigée).
    ⑤ SORTIE — UNE valeur : un booléen. Clôtures 12, 11, 10, 9 : rang 3, 3 baisses → vrai ; rang 2, 3 baisses → faux.
      [rend: 1]
    ⑥ TRAITEMENT — faux s'il n'y a pas assez de clôtures avant `i` ; sinon comparer strictement chaque jour à sa veille.
    ⑦ UNITÉ — Rang dans la liste ; séances.
    ⑧ POURQUOI — N baisses demandent N + 1 clôtures.
    ⑨ CE QUI CLOCHE — Un détachement de dividende compte comme une baisse : les cours n'en sont pas corrigés.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return i >= baisses and all(clotures[k] < clotures[k - 1] for k in range(i - baisses + 1, i + 1))


def signaux_baisses_de_suite(ohlcv, baisses):
    """Rend les séances qui finissent une suite d'au moins `baisses` clôtures en baisse.

    ① RÔLE — Décider les achats « après N baisses de suite », pour UNE valeur.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur, triées, chacune portant `close` · `baisses` : combien de baisses de suite,
      jour compris. Nommé par la fiche, aucun par défaut.
    ④ CONDITIONS D'ENTRÉE — `baisses` entier ≥ 1.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}, vide si aucune. Exemple à la main : clôtures 12, 11, 10, 9, 8, 8, 7,
      3 baisses → rangs 3 et 4 ; le rang 6 non, la clôture égale du rang 5 a interrompu la suite.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler · ② interroger `finit_une_suite_de_baisses` pour chaque séance.
    ⑦ UNITÉ — `i` : rang dans `ohlcv`.
    ⑧ POURQUOI — La quatrième baisse donne encore un signal : trois jours de baisse d'affilée viennent bien d'avoir lieu. Le
      livre ne dit pas s'il rachète ; choix à valider par Jean-Luc.
    ⑨ CE QUI CLOCHE — ① Aucun filtre : elle achète aussi une action en chute durable. ② Le juge coupe les séries aux trous de
      cotation : le compte des baisses y repart de zéro.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un réglage mal formé.
      [sort: non]
    """
    _controler_les_baisses(baisses)
    clotures = [float(b["close"]) for b in ohlcv]
    return [{"i": i} for i in range(len(clotures)) if finit_une_suite_de_baisses(clotures, i, baisses)]


def memoire_signaux_baisses_de_suite(baisses):
    """Rend la mémoire de `signaux_baisses_de_suite` : le nombre de séances, jour décidé compris, dont elle a besoin.

    ① RÔLE — Déclarer combien de passé lit le signal, pour l'épreuve d'arrivée des signaux.
    ② CONTEXTE D'APPEL — `memoire_declaree` de tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py, par son nom.
    ③ ENTRÉE — `baisses` : le réglage de `signaux_baisses_de_suite`, combien de baisses de suite.
    ④ CONDITIONS D'ENTRÉE — `baisses` entier ≥ 1.
    ⑤ SORTIE — UNE valeur : un entier. 3 → 4.
      [rend: 1]
    ⑥ TRAITEMENT — une clôture de plus que de baisses.
    ⑦ UNITÉ — Des séances de bourse.
    ⑧ POURQUOI — La première baisse se compare à la clôture d'avant elle.
    ⑨ CE QUI CLOCHE — Si la fonction se met à lire plus loin, ce chiffre ne suit pas de lui-même.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_les_baisses(baisses)
    return baisses + 1
