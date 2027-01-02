#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_ACTIONS_CALMES.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « les actions les plus calmes » (idée C-310) : au début de chaque mois, acheter les actions de l'indice dont le cours a le moins bougé d'un jour à l'autre depuis un an.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_ACTIONS_CALMES.py
    fonction_signal   = signaux_actions_calmes
    reglages_signal   = {"periode": 252, "minimum": 240, "nombre": 4, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — À la PREMIÈRE séance de bourse de chaque mois, classer les actions de l'indice ce jour-là, hors `exclues`, selon
  l'écart-type de leurs variations d'un jour sur `periode` séances, et signaler les `nombre` plus petites. Achat à l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; `signaux_actions_calmes` est appelée par `jouer`,
  une fois par morceau de série de chaque action.
③ ENTRÉE — Voir la fonction. ④ CONDITIONS D'ENTRÉE — `MODULE_SIGNAL_FENETRES.py` est à côté.
⑤ SORTIE — Le module expose `signaux_actions_calmes` et `memoire_signaux_actions_calmes`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — L'écart-type est une fraction par jour : 0,01 veut dire 1 % par jour. Les durées en SÉANCES de la bourse.
⑧ POURQUOI — Source S-023, 151 Trading Strategies, 3.4 : chaque mois, acheter celles dont le cours a le moins bougé sur 6 à 12 mois ;
  beaucoup d'acheteurs préfèrent les actions agitées et les paient trop cher. CHOIX DU CHAT : ① 252 séances, le haut de la
  fourchette du livre ; ② 4 actions et la première séance du mois, comme MODULE_SIGNAL_PEU_LIQUIDES ; ③ 240 variations sur 252
  suffisent (95 %) ; ④ les banques (R-204) sont écartées AVANT le classement.
⑨ CE QUI CLOCHE — ① Le livre garde l'action 6 à 12 mois. ② Une action calme atteint rarement +4 % en 20 séances : l'objectif de la
  fiche est à revoir pour elle. ③ Une action visée par une offre de rachat ne bouge presque plus et arrive en tête, sans rien
  avoir à gagner. ④ Le classement change peu d'un mois à l'autre : les mêmes actions reviennent, les achats ne sont pas indépendants.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import itertools
import math
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_calmes", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

QUI = "signaux_actions_calmes"


def _controler_reglages(periode, minimum, nombre, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle. ② CONTEXTE D'APPEL — Les fonctions publiques. ③ ENTRÉE — `periode`, `minimum`, `nombre`, `exclues` : lus
    dans la fiche. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien] ⑥ TRAITEMENT — `periode` ≥ 2, `minimum` de 2 à `periode`, `nombre` ≥ 1.
    ⑦ UNITÉ — Séances, fractions. ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    F.controler_entier(QUI, "periode", periode, 2)
    F.controler_entier(QUI, "minimum", minimum, 2)
    F.controler_entier(QUI, "nombre", nombre, 1)
    if minimum > periode:
        raise ValueError("%s : minimum (%d) dépasse periode (%d)" % (QUI, minimum, periode))
    F.controler_communs(QUI, 1, exclues)


def agitation(s, seances, veille, minimum):
    """Mesure l'écart-type des variations d'une action, un soir.

    ① RÔLE — La mesure, écrite une seule fois. ② CONTEXTE D'APPEL — `signaux_actions_calmes`. ③ ENTRÉE — `s` : ses séances, la
    dernière étant ce soir · `seances` : les `periode` + 1 dernières de la bourse · `veille` : {chacune : celle d'avant} · `minimum` : combien de
    variations il faut. ④ CONDITIONS D'ENTRÉE — Séances triées, réglages contrôlés. ⑤ SORTIE — UNE valeur : l'écart-type, ou None
    s'il manque des variations. Exemple : clôtures 100, 110, 99 → +10 %, −10 %, écart-type racine(0,02) = 0,1414. [rend: 1]
    ⑥ TRAITEMENT — Variations entre deux séances de bourse voisines seulement ; écart-type divisé par (n − 1).
    ⑦ UNITÉ — Fraction par jour. ⑧ POURQUOI — Une variation à travers une séance absente n'est pas celle d'un jour.
    ⑨ CE QUI CLOCHE — Voir l'en-tête. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un cours
    inutilisable. [sort: non]
    """
    c = F._colonne(QUI, s, "close")
    jours = [q["date"] for q in s]
    if jours == seances[-len(s):]:                           # aucune séance absente : toutes les variations comptent
        x = [b / a - 1 for a, b in zip(c, c[1:])]
    else:
        x = [b / a - 1 for a, b, p, q in zip(c, c[1:], jours, jours[1:]) if veille.get(q) == p]
    if len(x) < minimum:
        return None
    m = math.fsum(x) / len(x)
    return math.sqrt(math.fsum([(y - m) ** 2 for y in x]) / (len(x) - 1))


def signaux_actions_calmes(ohlcv, marche, periode, minimum, nombre, exclues):
    """Rend les premières séances de mois où l'action est parmi les plus calmes de l'indice.

    ① RÔLE — Décider les achats de C-310. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv` : les
    séances d'UNE action · `marche` : la vue du juge · `periode`, `minimum`, `nombre`, `exclues` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`. ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. [rend: 1]
    ⑥ TRAITEMENT — À chaque première séance de mois qui a `periode` + 1 séances de bourse derrière elle, compter les actions de
    l'indice, hors exclues, plus calmes que celle-ci (à égalité, le nom) ; s'arrêter à `nombre`. ⑦ UNITÉ — Rang dans la série reçue. ⑧ POURQUOI — Voir l'en-tête. Compter au lieu de tout
    classer : l'épreuve d'arrivée refait ce calcul à chaque coupe (DR-2, 02-01-2027).
    ⑨ CE QUI CLOCHE — Une action sans cours ce jour-là n'est pas achetée ce mois-là. Le cours inutilisable d'une AUTRE action n'est
    refusé que si elle est mesurée. ⑩ EFFET — Les mesures sont gardées dans la vue.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(periode, minimum, nombre, exclues)
    serie = F.cours_connus(QUI, ohlcv, marche, exclues, ("close",))

    def etat(k, seances):
        """Dit si l'action est parmi les plus calmes ce soir. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`, `seances`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — voir la fonction. ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        if not F.ouvre_un_mois(seances) or len(seances) < periode + 1:
            return False
        jour = seances[-1]
        membres, veille = marche.une_fois((QUI, jour, periode), lambda: (
            marche.membres(jour, periode + 1), dict(zip(seances[1:], seances))))
        mesure = lambda v: marche.une_fois((QUI, jour, periode, minimum, v), lambda: agitation(membres[v], seances, veille, minimum))
        la_sienne = mesure(marche.valeur)
        if la_sienne is None:
            return False
        devant = (v for v in membres if v not in exclues and mesure(v) is not None
                  and (mesure(v), v) < (la_sienne, marche.valeur))
        return len(list(itertools.islice(devant, nombre))) < nombre
    return F.parcourir(serie, periode, etat, mensuel=True)


def memoire_signaux_actions_calmes(periode, minimum, nombre, exclues):
    """Rend la mémoire du signal sur la série de SON action : une séance, le passé venant de la vue du marché.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom.
    ③ ENTRÉE — `periode`, `minimum`, `nombre`, `exclues` :
    les réglages. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1]
    ⑥ TRAITEMENT — Contrôler, rendre 1. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(periode, minimum, nombre, exclues)
    return 1
