#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_PLUS_BAS.py — Sam 26-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « clôture au plus bas de N séances », avec ou sans filtre de moyenne longue (Double 7 et plus bas de 10 jours du livre de Connors).
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — trois colonnes de `donnees/cac40_strategies.csv` :
    module_signal   = programmes/MODULE_SIGNAL_PLUS_BAS.py
    fonction_signal = signaux_plus_bas
    reglages_signal = {"nombre": 7, "tendance": 200}
Ce réglage est celui de C-107, Double 7 (vente : « clôture = plus haut de 7 »). Le JSON reste seul sur sa ligne : l'épreuve
d'arrivée des signaux la lit, et un mot derrière lui la rend illisible (26-12-2026). Pour C-110, plus bas de 10 jours sans
filtre (vente : « clôture > MM10 ») : nombre 10, tendance 0.

① RÔLE — L'achat des idées C-107 et C-110 du catalogue : une seule règle, deux réglages. La vente s'écrit dans la fiche.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py`, pour une fiche qui le nomme ;
  `signaux_plus_bas` est appelée par `jouer`, une fois par morceau de série de chaque valeur.
③ ENTRÉE — Voir `signaux_plus_bas`.
④ CONDITIONS D'ENTRÉE — `programmes/MODULE_POSITIONS.py` est à côté de ce fichier.
⑤ SORTIE — Le module expose `signaux_plus_bas` et `memoire_signaux_plus_bas`. [rend: 2]
⑥ TRAITEMENT — Voir les deux fonctions.
⑦ UNITÉ — Des clôtures, en euros ; les durées en SÉANCES.
⑧ POURQUOI — Connors et Alvarez, « Short Term Trading Strategies That Work » (2009), chapitres 10 (Double 7) et 2 (plus bas de 10
  jours). La même condition, avec la moyenne 200, ouvre aussi l'achat du chapitre 8 (C-105) : {"nombre": 10, "tendance": 200}.
⑨ CE QUI CLOCHE — ① Une clôture ÉGALE au plus bas compte comme plus bas : le livre ne dit rien de l'égalité ; choix annoncé, à
  valider par Jean-Luc, le même que pour le plus haut à la vente. ② Le livre joue ces deux règles sur un INDICE. ③ Si
  MODULE_POSITIONS change, l'empreinte de CE module ne bouge pas (N7 du BACKLOG).
⑩ EFFET — LIT et exécute MODULE_POSITIONS.py au chargement (il ne fait que définir des fonctions et des constantes).
⑪ TERMINAISON — Rend la main ; lève l'erreur de chargement si ce module manque. [sort: non]
"""
import importlib.util
import os

_CHEMIN_POSITIONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MODULE_POSITIONS.py")
_spec = importlib.util.spec_from_file_location("module_positions_pour_plus_bas", _CHEMIN_POSITIONS)
_POSITIONS = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_POSITIONS)


def _controler_reglages(nombre, tendance):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle, partagée par les deux fonctions publiques.
    ② CONTEXTE D'APPEL — `signaux_plus_bas` et `memoire_signaux_plus_bas`, à leur entrée.
    ③ ENTRÉE — `nombre`, `tendance` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — `nombre` entier ≥ 2 ; `tendance` nulle, ou entier ≥ 2 ; jamais un booléen.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Une clôture est toujours la plus basse d'une seule, et n'est jamais au-dessus d'elle-même : 1 achèterait chaque
      jour, ou jamais, sans le dire.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, x, admis in (("nombre", nombre, "un entier >= 2"), ("tendance", tendance, "0 ou un entier >= 2")):
        if type(x) is not int or (x < 2 and not (nom == "tendance" and x == 0)):
            raise ValueError("signaux_plus_bas : %s doit etre %s (lu %r)" % (nom, admis, x))


def signaux_plus_bas(ohlcv, nombre, tendance):
    """Rend les séances dont la clôture est la plus basse des `nombre` dernières, au-dessus de la moyenne longue s'il y en a une.

    ① RÔLE — Décider les achats « plus bas de N jours », pour UNE valeur.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur, triées, chacune portant `close` · `nombre` : combien de clôtures, jour
      compris · `tendance` : la longueur de la moyenne longue, 0 = sans filtre. Nommés par la fiche, aucun par défaut.
    ④ CONDITIONS D'ENTRÉE — `nombre` entier ≥ 2 ; `tendance` 0 ou entier ≥ 2.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}, vide si aucune. Exemple à la main : clôtures 10, 12, 11, 11, 13, nombre 3,
      sans filtre → rang 3 (11 égale le plus bas de 12, 11, 11) ; le rang 2 non (10 est plus bas).
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler · ② à partir de la `nombre`-ième clôture, retenir celle qui est ≤ au minimum des `nombre`
      dernières ; des CLÔTURES, jamais les plus bas de séance · ③ avec un filtre, exiger la clôture au-dessus de la moyenne des
      `tendance` dernières, par `_cloture_au_dessus_de_sa_moyenne` de MODULE_POSITIONS (R-708).
    ⑦ UNITÉ — `i` : rang dans `ohlcv`.
    ⑧ POURQUOI — Le livre achète à chaque clôture qui remplit la règle, pas seulement à la première d'une suite.
    ⑨ CE QUI CLOCHE — ① Un cours immobile est un plus bas chaque jour : sans filtre, il achète chaque jour ; avec, jamais (il
      n'est pas au-dessus de sa moyenne). ② Le filtre demande un dépassement d'un milliardième, celui de `signaux_rsi2` non : ils
      ne diffèrent que sur un cours égal à sa moyenne. ③ Cours non corrigés du dividende : un détachement fabrique un plus bas.
      ④ Le juge coupe les séries aux trous : le compte des clôtures y repart de zéro.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un réglage mal formé.
      [sort: non]
    """
    _controler_reglages(nombre, tendance)
    serie = [{"close": float(b["close"])} for b in ohlcv]
    return [{"i": i} for i in range(nombre - 1, len(serie))
            if serie[i]["close"] <= min(b["close"] for b in serie[i - nombre + 1:i + 1])
            and (not tendance or _POSITIONS._cloture_au_dessus_de_sa_moyenne(serie, i, tendance))]


def memoire_signaux_plus_bas(nombre, tendance):
    """Rend la mémoire de `signaux_plus_bas` : le nombre de séances, jour décidé compris, dont elle a besoin.

    ① RÔLE — Déclarer combien de passé lit le signal, pour l'épreuve d'arrivée des signaux.
    ② CONTEXTE D'APPEL — `memoire_declaree` de tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py, par son nom.
    ③ ENTRÉE — `nombre`, `tendance` : les réglages de `signaux_plus_bas`.
    ④ CONDITIONS D'ENTRÉE — `nombre` entier ≥ 2 ; `tendance` 0 ou entier ≥ 2.
    ⑤ SORTIE — UNE valeur : un entier. (7, 200) → 200 ; (10, 0) → 10.
      [rend: 1]
    ⑥ TRAITEMENT — le plus grand des deux.
    ⑦ UNITÉ — Des séances de bourse.
    ⑧ POURQUOI — Les deux fenêtres finissent le même jour.
    ⑨ CE QUI CLOCHE — Si la fonction se met à lire plus loin, ce chiffre ne suit pas de lui-même.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(nombre, tendance)
    return max(nombre, tendance)
