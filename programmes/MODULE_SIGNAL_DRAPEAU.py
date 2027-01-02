#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_DRAPEAU.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « le drapeau » (idée C-118) : acheter une action qui vient de monter fort puis de s'arrêter dans un écart serré, en pariant que la hausse reprend.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_DRAPEAU.py
    fonction_signal   = signaux_drapeau
    reglages_signal   = {"mat": 10, "pause": 5, "hausse": 0.1, "ecart": 0.05, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — Signaler chaque soir J où ① clôture(J − pause) > clôture(J − pause − mat) × (1 + hausse), et ② sur les `pause`
  dernières clôtures, la plus haute moins la plus basse < `ecart` × clôture(J). Achat à l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; `signaux_drapeau` est appelée par `jouer`,
  une fois par morceau de série de chaque action.
③ ENTRÉE — Voir la fonction. ④ CONDITIONS D'ENTRÉE — `MODULE_SIGNAL_FENETRES.py` est à côté.
⑤ SORTIE — Le module expose `signaux_drapeau` et `memoire_signaux_drapeau`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — `hausse` et `ecart` : des fractions ; les durées en SÉANCES de la bourse.
⑧ POURQUOI — Règle `bull_flag` du dépôt day-trader-fr, recopiée de son code dans l'ÉTUDE 10 (famille J) : plus de 10 % entre J−15 et
  J−5, puis cinq clôtures dans moins de 5 % de la clôture du jour. Les deux comparaisons sont strictes, et chaque soir où la règle est
  vraie achète, comme chez l'auteur. CHOIX DU CHAT : les cours des séances lues doivent tous exister, sans quoi rien n'est signalé.
⑨ CE QUI CLOCHE — ① Aucune étude vérifiée n'appuie cette figure ; les seuils ne sont justifiés nulle part. ② Quatre réglages : c'est
  l'idée qui peut coûter le plus d'essais (A-606) ; seule la version de l'auteur est proposée. ③ L'auteur s'en sert pour choisir des
  actions à suivre le lendemain en séance, pas pour acheter à l'ouverture. ④ Le même drapeau signale plusieurs soirs de suite.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_drapeau", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

QUI = "signaux_drapeau"


def _controler_reglages(mat, pause, hausse, ecart, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle. ② CONTEXTE D'APPEL — Les fonctions publiques. ③ ENTRÉE — `mat`, `pause`, `hausse`, `ecart`, `exclues` : lus
    dans la fiche. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien] ⑥ TRAITEMENT — `mat` ≥ 1, `pause` ≥ 2, `hausse` de 0 à 1, `ecart` de 0 à 1.
    ⑦ UNITÉ — Séances, fractions. ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    F.controler_entier(QUI, "mat", mat, 1)
    F.controler_entier(QUI, "pause", pause, 2)
    F.controler_nombre(QUI, "hausse", hausse, 0, 1)
    F.controler_nombre(QUI, "ecart", ecart, 0, 1)
    F.controler_communs(QUI, 1, exclues)


def signaux_drapeau(ohlcv, marche, mat, pause, hausse, ecart, exclues):
    """Rend les soirs où une forte hausse est suivie d'une pause serrée.

    ① RÔLE — Décider les achats de C-118. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv` : les
    séances d'UNE action · `marche` : la vue du juge · `mat` : la durée de la hausse · `pause` : celle de l'arrêt · `hausse`, `ecart` :
    les deux seuils · `exclues`. ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. Exemple de l'ÉTUDE 10 : 100 € il y a 15 séances, 112 € il y a 5, puis cinq
    clôtures de 110 à 114 €, 112 € ce soir : 4 ÷ 112 = 3,6 % → signal. [rend: 1]
    ⑥ TRAITEMENT — Lire les deux bouts du mât à leur date exacte, puis les clôtures de la pause. ⑦ UNITÉ — Rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — Voir l'en-tête. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(mat, pause, hausse, ecart, exclues)
    serie = F.cours_connus(QUI, ohlcv, marche, exclues, ("close",))

    def etat(k, seances):
        """Dit si le drapeau est formé. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`, `seances`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        if len(seances) < mat + pause + 1:
            return None
        haut, pied = (F.rang_de_la_seance(serie, k, seances[-1 - n]) for n in (pause, pause + mat))
        debut = F.debut_de_fenetre(serie, k, seances, pause, 1)
        if haut is None or pied is None or debut is None:
            return None
        c = serie.close[debut:k + 1]
        return (serie.close[haut] > serie.close[pied] * (1 + hausse) * (1 + F.TOLERANCE)
                and max(c) - min(c) < ecart * c[-1] * (1 - F.TOLERANCE))
    suivis = F.sans_long_trou(serie) if serie else []

    def possibles(k):
        """Dit si le drapeau peut être formé. ① RÔLE — le raccourci lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : (l'état peut être vrai, il peut être faux). [rend: 1] ⑥ TRAITEMENT —
        la pause contient au moins les `pause` derniers cours ; sans long trou, le haut du mât est le cours d'avant, et son pied
        l'un des `mat` précédents. ⑦ UNITÉ — — ⑧ POURQUOI — voir MODULE_SIGNAL_FENETRES, LA VITESSE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        c = serie.close[max(0, k + 1 - pause):k + 1]
        if max(c) - min(c) > ecart * c[-1] * (1 + F.LARGE):
            return False, True
        if suivis[k] < min(mat + pause + 1, k) + 1:
            return True, True
        return k >= pause + 1 and serie.close[k - pause] >= min(serie.close[max(0, k - pause - mat):k - pause]) * (
            1 + hausse) * (1 - F.LARGE), True
    return F.parcourir(serie, mat + pause + 1, etat, possibles=possibles)


def memoire_signaux_drapeau(mat, pause, hausse, ecart, exclues):
    """Rend la mémoire du signal sur la série de SON action : une séance, le passé venant de la vue du marché.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom.
    ③ ENTRÉE — `mat`, `pause`, `hausse`, `ecart`, `exclues` :
    les réglages. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1]
    ⑥ TRAITEMENT — Contrôler, rendre 1. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(mat, pause, hausse, ecart, exclues)
    return 1
