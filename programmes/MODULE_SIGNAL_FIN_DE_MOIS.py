#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_FIN_DE_MOIS.py — Dim 27-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « derniers jours du mois » du livre de Connors, au-dessus de la moyenne longue, avec ou sans baisse exigée.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — trois colonnes de `donnees/cac40_strategies.csv` :
    module_signal   = programmes/MODULE_SIGNAL_FIN_DE_MOIS.py
    fonction_signal = signaux_fin_de_mois
    reglages_signal = {"premier_jour": 24, "dernier_jour": 30, "baisses": 0, "tendance": 200}
Le JSON reste seul sur sa ligne : l'épreuve d'arrivée des signaux la lit, et un mot derrière lui la rend illisible.

① RÔLE — L'achat de l'idée C-100 du catalogue. La vente (au bout de quelques séances) s'écrit dans la fiche, pas ici.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py`, pour une fiche qui le nomme ;
  `signaux_fin_de_mois` est appelée par `jouer`, une fois par morceau de série de chaque valeur.
③ ENTRÉE — Voir `signaux_fin_de_mois`.
④ CONDITIONS D'ENTRÉE — `MODULE_POSITIONS.py` et `MODULE_SIGNAL_BAISSES_DE_SUITE.py` sont à côté de ce fichier.
⑤ SORTIE — Le module expose `signaux_fin_de_mois` et `memoire_signaux_fin_de_mois`. [rend: 2]
⑥ TRAITEMENT — Voir les deux fonctions.
⑦ UNITÉ — Des jours du CALENDRIER (1 à 31) pour la fenêtre ; des SÉANCES pour la moyenne et les baisses.
⑧ POURQUOI — Connors et Alvarez, « Short Term Trading Strategies That Work » (2009), chapitre 11 : du 24 au 30 du mois, les
  actions au-dessus de leur moyenne 200 montent plus qu'un autre jour. Son tableau compte en jours du calendrier.
⑨ CE QUI CLOCHE — ① Le livre donne trois tableaux (aucune baisse exigée, une, deux) et pas de règle unique : 0 est notre choix,
  à valider par Jean-Luc. ② Le jour lu est celui du SIGNAL ; notre achat se fait à la séance suivante, parfois le mois d'après.
  ③ Le filtre de volume du livre (250 000 titres par jour) n'est pas appliqué. ④ Si l'un des deux modules appelés change,
  l'empreinte de CE module ne bouge pas (N7 du BACKLOG).
⑩ EFFET — LIT et exécute les deux modules au chargement (ils ne font que définir des fonctions et des constantes).
⑪ TERMINAISON — Rend la main ; lève l'erreur de chargement si l'un d'eux manque. [sort: non]
"""
import importlib.util
import os


def _charger(fichier, nom):
    """Charge un programme voisin par son chemin.

    ① RÔLE — Réemployer une fonction du dépôt au lieu de la recopier (R-708).
    ② CONTEXTE D'APPEL — Ce module, deux fois, à son chargement.
    ③ ENTRÉE — `fichier` : le nom du programme, dans le dossier de celui-ci · `nom` : le nom donné au module chargé.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib, par le chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le juge charge ce module par son chemin : son dossier n'est pas forcément dans le chemin d'import.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le fichier chargé.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur de chargement.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, os.path.join(os.path.dirname(os.path.abspath(__file__)), fichier))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_POSITIONS = _charger("MODULE_POSITIONS.py", "module_positions_pour_fin_de_mois")
_BAISSES = _charger("MODULE_SIGNAL_BAISSES_DE_SUITE.py", "module_baisses_pour_fin_de_mois")


def _controler_reglages(premier_jour, dernier_jour, baisses, tendance):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle, partagée par les deux fonctions publiques.
    ② CONTEXTE D'APPEL — `signaux_fin_de_mois` et `memoire_signaux_fin_de_mois`, à leur entrée.
    ③ ENTRÉE — `premier_jour`, `dernier_jour`, `baisses`, `tendance` : les quatre réglages, lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — quatre entiers, jamais des booléens ; 1 ≤ premier ≤ dernier ≤ 31 ; `baisses` ≥ 0 ; `tendance` 0 ou ≥ 2.
    ⑦ UNITÉ — Jours du mois ; séances.
    ⑧ POURQUOI — Une fenêtre à l'envers n'achèterait jamais, sans le dire ; une moyenne de 1 non plus.
    ⑨ CE QUI CLOCHE — Une fenêtre à cheval sur deux mois (du 28 au 3) est refusée : le livre n'en a pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    lus = (premier_jour, dernier_jour, baisses, tendance)
    if any(type(x) is not int for x in lus) or not 1 <= premier_jour <= dernier_jour <= 31 or baisses < 0 or tendance < 0 or tendance == 1:
        raise ValueError("signaux_fin_de_mois : attendu 1 <= premier_jour <= dernier_jour <= 31, baisses >= 0, tendance 0 ou "
                         ">= 2, en entiers (lu %r)" % (lus,))


def signaux_fin_de_mois(ohlcv, premier_jour, dernier_jour, baisses, tendance):
    """Rend les séances des derniers jours du mois, au-dessus de la moyenne longue, après `baisses` baisses de suite.

    ① RÔLE — Décider les achats « fin de mois », pour UNE valeur.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur, triées, chacune portant `date` (AAAA-MM-JJ) et `close` · `premier_jour`,
      `dernier_jour` : la fenêtre, bornes comprises · `baisses` : combien de clôtures en baisse de suite, jour compris, 0 = aucune
      exigée · `tendance` : la longueur de la moyenne longue, 0 = sans filtre. Nommés par la fiche, aucun par défaut.
    ④ CONDITIONS D'ENTRÉE — Voir `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}, vide si aucune. Exemple à la main : séances des 23, 24, 25 et 31 d'un mois,
      fenêtre 24 à 30, sans baisse ni filtre → rangs 1 et 2.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler · ② lire le jour du mois dans la date de la séance · ③ exiger les baisses par
      `finit_une_suite_de_baisses` · ④ exiger la clôture au-dessus de sa moyenne par `_cloture_au_dessus_de_sa_moyenne` de
      MODULE_POSITIONS (R-708).
    ⑦ UNITÉ — `i` : rang dans `ohlcv` ; jours du calendrier.
    ⑧ POURQUOI — La date de la séance est connue d'avance : la lire n'est pas lire l'avenir. Le module ne cherche JAMAIS « la
      dernière séance du mois », qui demanderait la séance suivante.
    ⑨ CE QUI CLOCHE — ① Une même action donne un signal à chaque séance de la fenêtre. ② Le 31 n'est pas compris : le livre
      arrête sa fenêtre au 30.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un réglage ou une date mal formés.
      [sort: non]
    """
    _controler_reglages(premier_jour, dernier_jour, baisses, tendance)
    serie = [{"close": float(b["close"])} for b in ohlcv]
    clotures = [b["close"] for b in serie]
    return [{"i": i} for i, b in enumerate(ohlcv)
            if premier_jour <= int(str(b["date"])[8:10]) <= dernier_jour
            and _BAISSES.finit_une_suite_de_baisses(clotures, i, baisses)
            and (not tendance or _POSITIONS._cloture_au_dessus_de_sa_moyenne(serie, i, tendance))]


def memoire_signaux_fin_de_mois(premier_jour, dernier_jour, baisses, tendance):
    """Rend la mémoire de `signaux_fin_de_mois` : le nombre de séances, jour décidé compris, dont elle a besoin.

    ① RÔLE — Déclarer combien de passé lit le signal, pour l'épreuve d'arrivée des signaux.
    ② CONTEXTE D'APPEL — `memoire_declaree` de tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py, par son nom.
    ③ ENTRÉE — `premier_jour`, `dernier_jour`, `baisses`, `tendance` : les réglages de `signaux_fin_de_mois` ; les deux jours
      n'entrent pas dans le calcul.
    ④ CONDITIONS D'ENTRÉE — Voir `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : un entier. (24, 30, 0, 200) → 200 ; (24, 30, 2, 0) → 3.
      [rend: 1]
    ⑥ TRAITEMENT — le plus grand de la moyenne et des baisses plus une clôture.
    ⑦ UNITÉ — Des séances de bourse.
    ⑧ POURQUOI — Les deux fenêtres finissent le même jour.
    ⑨ CE QUI CLOCHE — Si la fonction se met à lire plus loin, ce chiffre ne suit pas de lui-même.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(premier_jour, dernier_jour, baisses, tendance)
    return max(tendance, baisses + 1)
