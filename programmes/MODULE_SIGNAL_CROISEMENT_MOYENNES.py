#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_CROISEMENT_MOYENNES.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « croisement de moyennes » : acheter une action le lendemain du soir où sa moyenne courte passe au-dessus de sa moyenne longue (idées C-199, 50 et 200 séances, et C-206, 60 et 260 séances).
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_CROISEMENT_MOYENNES.py
    fonction_signal   = signaux_croisement_moyennes
    reglages_signal   = {"courte": 50, "longue": 200, "presence": 0.95, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs
Ce réglage est celui de C-199. Pour C-206 : courte 60, longue 260.

① RÔLE — Signaler le soir t si moyenne courte(t) > moyenne longue(t) ET moyenne courte(t−1) ≤ moyenne longue(t−1). Achat à
  l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; `signaux_croisement_moyennes` est
  appelée par `jouer`, une fois par morceau de série de chaque action.
③ ENTRÉE — Voir la fonction. ④ CONDITIONS D'ENTRÉE — `MODULE_SIGNAL_FENETRES.py` est à côté.
⑤ SORTIE — Le module expose `signaux_croisement_moyennes` et `memoire_signaux_croisement_moyennes`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — Euros ; les durées en SÉANCES de la bourse.
⑧ POURQUOI — BACKLOG A-1650 ⑤ : « le jour où la moyenne 50 jours passe au-dessus de la moyenne 200 jours ». C-206 dit « quand la
  moyenne des 60 derniers jours est au-dessus de celle des 260 » et mélange plusieurs durées sans les chiffrer. CHOIX DU CHAT :
  ① C-206 est joué au PASSAGE, comme C-199 : « est au-dessus » achèterait presque chaque soir pendant des mois ; ② 60 et 260 seuls,
  sans mélange, puisque la source ne donne pas les autres durées.
⑨ CE QUI CLOCHE — ① La source vend au croisement inverse ; le juge ne sait pas le faire. ② Peu d'achats par action et par an.
  ③ A-1650 demande UN seul essai pour C-199, C-206 et les moyennes 20 et 50 : les compter comme un seul sujet. ④ Étude contraire :
  Bajgrowicz et Scaillet (2012).
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_croisement", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

QUI = "signaux_croisement_moyennes"


def _controler_reglages(courte, longue, presence, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle. ② CONTEXTE D'APPEL — Les deux fonctions publiques. ③ ENTRÉE — `courte`, `longue`,
    `presence`, `exclues` : lus dans la fiche. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien]
    ⑥ TRAITEMENT — Deux entiers, `courte` ≥ 1, `longue` plus grande. ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Deux moyennes inversées achèteraient la baisse sans le dire. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    F.controler_entier(QUI, "courte", courte, 1)
    F.controler_entier(QUI, "longue", longue, courte + 1)
    F.controler_communs(QUI, presence, exclues)


def signaux_croisement_moyennes(ohlcv, marche, courte, longue, presence, exclues):
    """Rend les soirs où la moyenne courte passe au-dessus de la moyenne longue.

    ① RÔLE — Décider les achats de C-199 et de C-206. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE action · `marche` : la vue du juge · `courte`, `longue` : les deux durées, soir compris ·
    `presence` · `exclues`. ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. Exemple, 1 et 3 séances, clôtures 12, 9, 9, 12 : la veille 9 ≤ 10, ce soir
    12 > 10 → rang 3. [rend: 1]
    ⑥ TRAITEMENT — L'état : courte > longue ; `parcourir` cherche le premier soir où il devient vrai. ⑦ UNITÉ — Rang dans la série.
    ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — Une action absente la veille ne signale pas ce soir-là, et le passage est perdu.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(courte, longue, presence, exclues)
    serie = F.cours_connus(QUI, ohlcv, marche, exclues, ("close",))

    def etat(k, seances):
        """Dit si la courte est au-dessus de la longue. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`.
        ③ ENTRÉE — `k`, `seances`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1]
        ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — deux moyennes égales à l'arrondi près : voir l'épreuve E1.
        ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        c, l = (F.moyenne(serie, k, seances, n, presence) for n in (courte, longue))
        return None if c is None or l is None else c > l
    de_la_courte, de_la_longue = [F.bornes_de_moyenne(serie, x, presence) for x in (courte, longue)]

    def possibles(k):
        """Dit de quel côté la courte peut être. ① RÔLE — le raccourci lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : (l'état peut être vrai, il peut être faux). [rend: 1] ⑥ TRAITEMENT —
        comparer les bornes des deux moyennes. ⑦ UNITÉ — — ⑧ POURQUOI — voir MODULE_SIGNAL_FENETRES, LA VITESSE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        (c_bas, c_haut), (l_bas, l_haut) = de_la_courte(k), de_la_longue(k)
        return c_haut >= l_bas, c_bas <= l_haut
    return F.parcourir(serie, longue, etat, "passage", possibles=possibles)


def memoire_signaux_croisement_moyennes(courte, longue, presence, exclues):
    """Rend la mémoire du signal sur la série de SON action : une séance, le passé venant de la vue du marché.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom.
    ③ ENTRÉE — `courte`, `longue`, `presence`, `exclues` :
    les réglages. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1]
    ⑥ TRAITEMENT — Contrôler, rendre 1. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(courte, longue, presence, exclues)
    return 1
