#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_TENDANCE_PROPRE.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « la tendance propre de l'action » (idée C-67) : au début de chaque mois, acheter chaque action de l'indice qui vaut plus cher qu'il y a un an, sans la comparer aux autres.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_TENDANCE_PROPRE.py
    fonction_signal   = signaux_tendance_propre
    reglages_signal   = {"periode": 252, "hausse": 0, "presence": 0.95, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — À la PREMIÈRE séance de bourse de chaque mois, signaler l'action si clôture du soir ÷ clôture d'il y a `periode` séances
  − 1 > `hausse`. Achat à l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; `signaux_tendance_propre` est appelée par `jouer`,
  une fois par morceau de série de chaque action.
③ ENTRÉE — Voir la fonction. ④ CONDITIONS D'ENTRÉE — `MODULE_SIGNAL_FENETRES.py` est à côté.
⑤ SORTIE — Le module expose `signaux_tendance_propre` et `memoire_signaux_tendance_propre`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — `hausse` : une fraction ; les durées en SÉANCES de la bourse.
⑧ POURQUOI — C-67 ne donne qu'une référence : Moskowitz, Ooi et Pedersen (2012), « Time Series Momentum ». La règle : le signe du
  gain des 12 derniers mois, gardé un mois. Deux appuis : la page de données d'AQR, société de deux des trois auteurs (lue par le
  contrôleur par recherche web, le 01-01-2027), et la transcription V198_kwaant (00:13 à 00:17), « higher than it was 12 months ago,
  you go long ». L'article lui-même n'a pas été relu. CHOIX DU CHAT : ① 252 séances pour 12
  mois ; ② la première séance du mois, comme la force relative (C-35) ; ③ le gain brut, sans retirer le taux sans risque, que le
  signal ne reçoit pas ; ④ le seul côté achat, le système ne vendant pas à découvert ;
  ⑤ une mise fixe, alors que l'étude réduit la mise quand l'action est plus agitée (V198 aussi, 01:05).
⑨ CE QUI CLOCHE — ① L'étude porte sur 58 contrats (indices, devises, matières premières, obligations), pas sur des actions seules, et
  prend aussi le côté vente. ② Quand le marché monte, presque toutes les actions signalent le même jour : ce ne sont pas des essais
  séparés. ③ Le dividende n'est pas compté : une action stable qui verse 4 % paraît en baisse. ④ Une action sans cours à la séance
  exacte d'il y a un an ne signale pas ce mois-là.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_tendance", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

QUI = "signaux_tendance_propre"


def _controler_reglages(periode, hausse, presence, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle. ② CONTEXTE D'APPEL — Les fonctions publiques. ③ ENTRÉE — `periode`, `hausse`, `presence`, `exclues` : lus
    dans la fiche. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien] ⑥ TRAITEMENT — `periode` ≥ 1, `hausse` de −0,5 à 5.
    ⑦ UNITÉ — Séances, fractions. ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    F.controler_entier(QUI, "periode", periode, 1)
    F.controler_nombre(QUI, "hausse", hausse, -0.5, 5)
    F.controler_communs(QUI, presence, exclues)


def signaux_tendance_propre(ohlcv, marche, periode, hausse, presence, exclues):
    """Rend les premières séances de mois où l'action est en hausse sur `periode` séances.

    ① RÔLE — Décider les achats de C-67. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv` : les
    séances d'UNE action · `marche` : la vue du juge · `periode`, `hausse`, `presence`, `exclues` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`. ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. Exemple, periode 2,
    hausse 0 : clôtures 10, 9, 11 et un mois qui s'ouvre au rang 2 → 11 ÷ 10 > 1 → rang 2. [rend: 1]
    ⑥ TRAITEMENT — Premier soir du mois ; assez de cours dans la période ; un cours à la séance exacte d'il y a `periode` séances ;
    comparer. ⑦ UNITÉ — Rang dans la série reçue. ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(periode, hausse, presence, exclues)
    serie = F.cours_connus(QUI, ohlcv, marche, exclues, ("close",))

    def etat(k, seances):
        """Dit si l'action est en hausse, un premier soir de mois. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`, `seances`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        if not F.ouvre_un_mois(seances) or F.debut_de_fenetre(serie, k, seances, periode + 1, presence) is None:
            return False
        avant = F.rang_de_la_seance(serie, k, seances[-1 - periode])
        return avant is not None and serie.close[k] > serie.close[avant] * (1 + hausse)
    return F.parcourir(serie, periode, etat, mensuel=True)


def memoire_signaux_tendance_propre(periode, hausse, presence, exclues):
    """Rend la mémoire du signal sur la série de SON action : une séance, le passé venant de la vue du marché.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom.
    ③ ENTRÉE — `periode`, `hausse`, `presence`, `exclues` :
    les réglages. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1]
    ⑥ TRAITEMENT — Contrôler, rendre 1. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(periode, hausse, presence, exclues)
    return 1
