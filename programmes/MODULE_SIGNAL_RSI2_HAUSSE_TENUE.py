#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_RSI2_HAUSSE_TENUE.py — Ven 25-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat RSI(2) de Connors, avec un réglage de plus : depuis combien de séances de suite l'action doit être au-dessus de sa moyenne longue.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — trois colonnes de `donnees/cac40_strategies.csv` :
    module_signal   = programmes/MODULE_SIGNAL_RSI2_HAUSSE_TENUE.py
    fonction_signal = signaux_rsi2_hausse_tenue
    reglages_signal = {"periode": 2, "seuil": 5, "tendance": 200, "achat": "etat", "seances_au_dessus": 1}

① RÔLE — Répondre à la question de Jean-Luc du 25-12-2026 : « depuis combien de temps il doit être au-dessus de sa moyenne
  des 200 jours ? ». Le livre ne demande que le jour même (1) ; 20, 50 ou 100 séances de suite s'essaient ici.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py`, pour une fiche qui le nomme ;
  `signaux_rsi2_hausse_tenue` est appelée par `jouer`, une fois par morceau de série de chaque valeur.
③ ENTRÉE — Voir `signaux_rsi2_hausse_tenue`.
④ CONDITIONS D'ENTRÉE — `programmes/MODULE_SIGNAL_RSI2_CONNORS.py` est à côté de ce fichier.
⑤ SORTIE — Le module expose `signaux_rsi2_hausse_tenue` et `memoire_signaux_rsi2_hausse_tenue`. [rend: 2]
⑥ TRAITEMENT — Voir les deux fonctions.
⑦ UNITÉ — Le RSI va de 0 à 100 ; les durées se comptent en SÉANCES.
⑧ POURQUOI — UN MODULE À CÔTÉ, ET NON UN RÉGLAGE DE PLUS DANS MODULE_SIGNAL_RSI2_CONNORS : l'empreinte d'une fiche contient
  celle du code de son module. Toucher à celui de Connors changerait l'empreinte de CONNORS-RSI2-SOUS5 et de
  CONNORS-RSI2-LIVRE, et la porte du juge refuserait alors un résultat du temps 1 pas encore examiné.
⑨ CE QUI CLOCHE — ① Si MODULE_SIGNAL_RSI2_CONNORS change, l'empreinte de CE module ne bouge pas (défaut N7 du BACKLOG, déjà
  vrai de MODULE_SIGNAL_RSI_REBOND). ② Une moyenne longue suivie de nombreuses séances de suite demande un long passé : 300
  séances pour 200 et 100. Une action entrée tard en Bourse, ou reprise après un trou, ne signale rien avant.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_RSI2_CONNORS.py au chargement (il ne fait que définir des fonctions).
⑪ TERMINAISON — Rend la main ; lève l'erreur de chargement si le module de Connors manque. [sort: non]
"""
import importlib.util
import os

_CHEMIN_RSI2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_RSI2_CONNORS.py")
_spec = importlib.util.spec_from_file_location("module_signal_rsi2_pour_hausse_tenue", _CHEMIN_RSI2)
_RSI2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_RSI2)


def _controler_les_seances(tendance, seances_au_dessus):
    """Refuse un nombre de séances de suite mal formé.

    ① RÔLE — La seule écriture de ce contrôle, partagée par les deux fonctions publiques.
    ② CONTEXTE D'APPEL — `signaux_rsi2_hausse_tenue` et `memoire_signaux_rsi2_hausse_tenue`, à leur entrée.
    ③ ENTRÉE — `tendance`, `seances_au_dessus` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — ① un entier ≥ 1, jamais un booléen · ② au-delà de 1, il faut une moyenne (`tendance` non nulle).
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — « 20 séances au-dessus » d'une moyenne qui n'existe pas serait joué comme « 1 » sans le dire.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if isinstance(seances_au_dessus, bool) or not isinstance(seances_au_dessus, int) or seances_au_dessus < 1:
        raise ValueError("signaux_rsi2_hausse_tenue : seances_au_dessus doit etre un entier >= 1 (lu %r)" % (seances_au_dessus,))
    if seances_au_dessus > 1 and not tendance:
        raise ValueError("signaux_rsi2_hausse_tenue : seances_au_dessus = %d sans moyenne (tendance = 0)" % seances_au_dessus)


def signaux_rsi2_hausse_tenue(ohlcv, periode, seuil, tendance, achat, seances_au_dessus):
    """Rend les achats de `signaux_rsi2` dont l'action est au-dessus de sa moyenne depuis assez de séances de suite.

    ① RÔLE — Décider les achats de la famille RSI(2), avec la durée de la hausse en réglage.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur, triées, chacune portant `close` · `periode`, `seuil`, `tendance`,
      `achat` : ceux de `signaux_rsi2` · `seances_au_dessus` : le nombre de séances de suite, jour du signal compris, où
      la clôture dépasse la moyenne de SON jour. Tous nommés par la fiche, aucun par défaut.
    ④ CONDITIONS D'ENTRÉE — Celles de `signaux_rsi2` ; `seances_au_dessus` entier ≥ 1, et 1 si `tendance` vaut 0.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "rsi": valeur} retenus. À 1 : exactement ce que rend `signaux_rsi2`.
      Exemple à la main : clôtures 10, 9, 11, 12, 14, 13, période 2, seuil 99, moyenne de 2, achat « etat ». Les rangs 2,
      3 et 4 dépassent leur moyenne (10 ; 11,5 ; 13), le rang 5 non (13,5). À 1 → rangs 2, 3, 4 ; à 2 → 3, 4 ; à 3 → 4.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler · ② appeler `signaux_rsi2` (R-708) : il exige déjà le jour même · ③ au-delà de 1, ne garder
      que les séances précédées d'assez de clôtures STRICTEMENT au-dessus de la moyenne de leur jour ; un jour dont la
      moyenne n'existe pas encore ne compte pas.
    ⑦ UNITÉ — `i` : rang dans `ohlcv` ; durées en séances COTÉES du morceau reçu.
    ⑧ POURQUOI — Voir l'en-tête, ① et ⑧. La comparaison « > somme ÷ tendance » est celle de `signaux_rsi2`, à l'identique :
      un arrondi différent ferait diverger le jour même.
    ⑨ CE QUI CLOCHE — Voir l'en-tête, ⑨ ②.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un réglage mal formé.
      [sort: non]
    """
    _controler_les_seances(tendance, seances_au_dessus)
    trouves = _RSI2.signaux_rsi2(ohlcv, periode, seuil, tendance, achat)
    if seances_au_dessus == 1 or not trouves:
        return trouves
    clotures, de_suite = [float(b["close"]) for b in ohlcv], [0] * len(ohlcv)
    for i in range(tendance - 1, len(clotures)):
        if clotures[i] > sum(clotures[i - tendance + 1:i + 1]) / tendance:
            de_suite[i] = (de_suite[i - 1] if i else 0) + 1
    return [s for s in trouves if de_suite[s["i"]] >= seances_au_dessus]


def memoire_signaux_rsi2_hausse_tenue(periode, seuil, tendance, achat, seances_au_dessus):
    """Rend la mémoire de `signaux_rsi2_hausse_tenue` : le nombre de séances, jour décidé compris, dont elle a besoin.

    ① RÔLE — Déclarer combien de passé lit le signal, pour l'épreuve d'arrivée des signaux.
    ② CONTEXTE D'APPEL — `memoire_declaree` de tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py, par son nom.
    ③ ENTRÉE — `periode`, `seuil`, `tendance`, `achat`, `seances_au_dessus` : les réglages de `signaux_rsi2_hausse_tenue`.
    ④ CONDITIONS D'ENTRÉE — Celles de `signaux_rsi2_hausse_tenue`.
    ⑤ SORTIE — UNE valeur : un entier. (2, 5, 200, « etat », 1) → 200 ; avec 100 séances de suite → 299.
      [rend: 1]
    ⑥ TRAITEMENT — le plus grand de la mémoire de `signaux_rsi2` et de `tendance` + `seances_au_dessus` − 1.
    ⑦ UNITÉ — Des séances de bourse.
    ⑧ POURQUOI — La plus ancienne des séances de suite demande elle-même `tendance` clôtures.
    ⑨ CE QUI CLOCHE — Si la fonction se met à lire plus loin, ce chiffre ne suit pas de lui-même.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_les_seances(tendance, seances_au_dessus)
    return max(_RSI2.memoire_signaux_rsi2(periode, seuil, tendance, achat), tendance + seances_au_dessus - 1)
