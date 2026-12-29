#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_RSI_CUMULE.py — Sam 26-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « RSI cumulé » de Connors — acheter quand la somme des RSI(2) des deux dernières séances est sous un seuil, dans une action au-dessus de sa moyenne longue.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — trois colonnes de `donnees/cac40_strategies.csv` :
    module_signal   = programmes/MODULE_SIGNAL_RSI_CUMULE.py
    fonction_signal = signaux_rsi_cumule
    reglages_signal = {"periode": 2, "seances": 2, "seuil": 10, "tendance": 200}

① RÔLE — L'achat de l'idée C-104 du catalogue. La vente du livre (« RSI2 > 65 ») s'écrit dans la case `tp` de la fiche.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py`, pour une fiche qui le nomme ;
  `signaux_rsi_cumule` est appelée par `jouer`, une fois par morceau de série de chaque valeur.
③ ENTRÉE — Voir `signaux_rsi_cumule`.
④ CONDITIONS D'ENTRÉE — `programmes/MODULE_SIGNAL_RSI2_CONNORS.py` est à côté de ce fichier.
⑤ SORTIE — Le module expose `signaux_rsi_cumule` et `memoire_signaux_rsi_cumule`. [rend: 2]
⑥ TRAITEMENT — Voir les deux fonctions.
⑦ UNITÉ — Une somme de RSI, chacun de 0 à 100 ; les durées en SÉANCES.
⑧ POURQUOI — Connors et Alvarez, « Short Term Trading Strategies That Work » (2009), chapitre 9, stratégie 2. Sur des actions, le
  livre prend un seuil de 10, plus strict que sur un indice (35, 40 ou 50) : une action peut s'effondrer, pas un indice.
  Le même module joue la stratégie 4 du chapitre 12 : {"periode": 3, "seances": 2, "seuil": 45, "tendance": 200}.
  UN MODULE À CÔTÉ de celui du RSI(2), jamais modifié : l'empreinte d'une fiche contient celle du code de son module.
⑨ CE QUI CLOCHE — ① Pour les actions, le livre ne redit pas combien de séances il additionne ; 2 est notre lecture (fiche du
  chapitre 9, § 3). ② RSI de Wilder, comme pour C-103 : la formule imprimée du livre est à moyennes simples, mais ses trois
  exemples datés de C-103 ne se retrouvent qu'avec Wilder. Aucun exemple daté du RSI CUMULÉ n'est dans nos fiches : cette
  règle-ci n'est pas calibrée sur le livre. ③ Si MODULE_SIGNAL_RSI2_CONNORS change, l'empreinte de CE module ne bouge pas (N7 du
  BACKLOG).
⑩ EFFET — LIT et exécute MODULE_SIGNAL_RSI2_CONNORS.py au chargement (il ne fait que définir des fonctions).
⑪ TERMINAISON — Rend la main ; lève l'erreur de chargement si ce module manque. [sort: non]
"""
import importlib.util
import os

_CHEMIN_RSI2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_RSI2_CONNORS.py")
_spec = importlib.util.spec_from_file_location("module_signal_rsi2_pour_rsi_cumule", _CHEMIN_RSI2)
_RSI2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_RSI2)


def _controler_les_seances(seances, tendance):
    """Refuse un nombre de séances additionnées mal formé, ou une moyenne d'une seule clôture.

    ① RÔLE — La seule écriture de ce contrôle, partagée par les deux fonctions publiques.
    ② CONTEXTE D'APPEL — `signaux_rsi_cumule` et `memoire_signaux_rsi_cumule`, à leur entrée.
    ③ ENTRÉE — `seances`, `tendance` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — `seances` : un entier ≥ 1, jamais un booléen ; `tendance` : pas 1 (le reste est contrôlé par `signaux_rsi2`).
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Zéro séance donnerait une somme nulle, toujours sous le seuil : un achat chaque jour, sans le dire.
      Une clôture n'est jamais au-dessus d'elle-même : une moyenne de 1 n'achèterait jamais, sans le dire non plus.
    ⑨ CE QUI CLOCHE — `signaux_rsi2`, lui, accepte toujours une moyenne de 1 : y toucher changerait l'empreinte de ses fiches.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if isinstance(seances, bool) or not isinstance(seances, int) or seances < 1:
        raise ValueError("signaux_rsi_cumule : seances doit etre un entier >= 1 (lu %r)" % (seances,))
    if tendance == 1:
        raise ValueError("signaux_rsi_cumule : tendance doit etre 0 ou un entier >= 2 (lu %r)" % (tendance,))


def signaux_rsi_cumule(ohlcv, periode, seances, seuil, tendance):
    """Rend les séances où la somme des RSI des dernières séances est sous le seuil, au-dessus de la moyenne longue.

    ① RÔLE — Décider les achats du RSI cumulé, pour UNE valeur.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur, triées, chacune portant `close` · `periode` : celle du RSI · `seances` :
      combien de RSI on additionne, jour compris · `seuil` : la somme doit être en dessous · `tendance` : la longueur de la
      moyenne longue, 0 = sans filtre. Tous nommés par la fiche, aucun par défaut.
    ④ CONDITIONS D'ENTRÉE — Celles de `signaux_rsi2` : `periode` entier ≥ 1, `seuil` dans ]0, 100[, `tendance` 0 ou
      entier ≥ 2 ; `seances` entier ≥ 1.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "rsi_cumule": somme}, vide si aucune. Exemple à la main : clôtures 10, 11,
      10, 9, période 2 → RSI 50 au rang 2, 25 au rang 3 ; 2 séances, seuil 80, sans filtre → [{"i": 3, "rsi_cumule": 75.0}].
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler · ② demander à `signaux_rsi2` les séances où le RSI du JOUR est sous le seuil et la clôture
      au-dessus de la moyenne (R-708 : ni le RSI ni le filtre ne sont recopiés) · ③ n'en garder que celles dont la somme des
      RSI est STRICTEMENT sous le seuil ; un RSI pas encore défini dans la somme : pas de signal.
    ⑦ UNITÉ — `i` : rang dans `ohlcv` ; somme de RSI.
    ⑧ POURQUOI — Aucun achat n'est perdu à l'étape ② : un RSI n'est jamais négatif, donc une somme sous le seuil exige un RSI du
      jour sous le seuil. Le livre achète tant que la somme EST sous le seuil : pas seulement le jour où elle y passe.
    ⑨ CE QUI CLOCHE — ① Un seuil de 100 ou plus est refusé, alors qu'une somme peut dépasser 100 : le livre s'arrête à 50. ② Le
      juge coupe les séries aux trous de cotation : le RSI et la moyenne y repartent de zéro. ③ Voir l'en-tête, ⑨.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un réglage mal formé.
      [sort: non]
    """
    _controler_les_seances(seances, tendance)
    trouves = _RSI2.signaux_rsi2(ohlcv, periode, seuil, tendance, "etat")
    if not trouves:
        return []
    rsi = _RSI2.rsi_wilder([float(b["close"]) for b in ohlcv], periode)
    out = []
    for i in (s["i"] for s in trouves):
        termes = rsi[i - seances + 1:i + 1] if i + 1 >= seances else [None]
        if None not in termes and sum(termes) < seuil:
            out.append({"i": i, "rsi_cumule": sum(termes)})
    return out


def memoire_signaux_rsi_cumule(periode, seances, seuil, tendance):
    """Rend la mémoire de `signaux_rsi_cumule` : le nombre de séances, jour décidé compris, dont elle a besoin.

    ① RÔLE — Déclarer combien de passé lit le signal, pour l'épreuve d'arrivée des signaux.
    ② CONTEXTE D'APPEL — `memoire_declaree` de tests/EPREUVES_DE_L_ARRIVEE_DES_SIGNAUX_Sam_31-10-2026.py, par son nom.
    ③ ENTRÉE — `periode`, `seances`, `seuil`, `tendance` : les réglages de `signaux_rsi_cumule`.
    ④ CONDITIONS D'ENTRÉE — Celles de `signaux_rsi_cumule`.
    ⑤ SORTIE — UNE valeur : un entier. (2, 2, 10, 200) → 200 ; (2, 2, 10, 0) → 68 ; (2, 5, 10, 0) → 71.
      [rend: 1]
    ⑥ TRAITEMENT — le plus grand de `tendance` et de la mémoire du RSI, allongée des séances additionnées au-delà de deux.
    ⑦ UNITÉ — Des séances de bourse.
    ⑧ POURQUOI — La mémoire de `signaux_rsi2` compte déjà le RSI du jour ET celui de la veille.
    ⑨ CE QUI CLOCHE — ① Mémoire pratique : le lissage de Wilder n'oublie jamais tout à fait (voir `memoire_signaux_rsi2`). ② Si la
      fonction se met à lire plus loin, ce chiffre ne suit pas de lui-même.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_les_seances(seances, tendance)
    return max(tendance, _RSI2.memoire_signaux_rsi2(periode, seuil, 0, "etat") + max(seances - 2, 0))
