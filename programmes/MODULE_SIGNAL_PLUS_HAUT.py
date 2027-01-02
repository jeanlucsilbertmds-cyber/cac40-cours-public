#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_PLUS_HAUT.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « plus haut de N séances » : acheter une action le lendemain du soir où sa clôture dépasse tout ce qu'elle a fait depuis N séances (idées C-115, 20 séances, et C-292, 252 séances).
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_PLUS_HAUT.py
    fonction_signal   = signaux_plus_haut
    reglages_signal   = {"nombre": 20, "mesure": "cloture", "calme": 0, "presence": 0.95, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs
Ce réglage est celui de C-115. Pour C-292 : nombre 252, mesure « plus_haut », calme 21.

① RÔLE — Signaler le soir où la clôture dépasse strictement le maximum des `nombre` séances d'AVANT, et, si `calme` n'est pas
  nul, où aucun autre soir des `calme` séances précédentes ne remplissait la même condition. Achat à l'ouverture du lendemain
  (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; `signaux_plus_haut` est appelée
  par `jouer`, une fois par morceau de série de chaque action.
③ ENTRÉE — Voir `signaux_plus_haut`. ④ CONDITIONS D'ENTRÉE — `programmes/MODULE_SIGNAL_FENETRES.py` est à côté.
⑤ SORTIE — Le module expose `signaux_plus_haut` et `memoire_signaux_plus_haut`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — Euros ; les durées en SÉANCES de la bourse.
⑧ POURQUOI — C-115 : la règle `breakout_20d` du dépôt day-trader-fr, « la clôture du jour est au-dessus de CHACUNE des 20
  clôtures précédentes » (ÉTUDE 10, famille J) ; elle achète chaque soir où c'est vrai. C-292 : « clôture au-dessus du plus haut
  des 252 dernières séances, sans autre plus haut depuis un mois » (BACKLOG A-1650 ⑥). CHOIX DU CHAT pour C-292 : « plus haut »
  est le prix le plus haut touché EN SÉANCE, et non la plus haute clôture ; « un mois » fait 21 séances, comme le saut de la
  force relative ; « autre plus haut » veut dire un autre soir remplissant la même condition. L'autre version de C-292, le plus
  haut de tout le passé, n'est pas écrite : nos cours commencent en 2000, « tout le passé » y serait faux.
⑨ CE QUI CLOCHE — ① Les études favorables (George et Hwang, 2004) gardent l'action 6 mois, pas 20 séances. ② Les soirs de plus haut
  se suivent et se groupent quand tout le marché monte : des achats nombreux ne sont pas autant d'essais séparés. ③ Le cours d'un
  détachement de dividende baisse : le plus haut suivant arrive un peu trop tard.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si ce module manque. [sort: non]
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_plus_haut", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

QUI = "signaux_plus_haut"
COLONNES = {"cloture": "close", "plus_haut": "high"}


def _controler_reglages(nombre, mesure, calme, presence, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle. ② CONTEXTE D'APPEL — Les deux fonctions publiques. ③ ENTRÉE — `nombre`,
    `mesure`, `calme`, `presence`, `exclues` : lus dans la fiche. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur.
    [rend: rien] ⑥ TRAITEMENT — `nombre` entier ≥ 1, `calme` entier ≥ 0, `mesure` « cloture » ou « plus_haut ».
    ⑦ UNITÉ — Séances. ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    F.controler_entier(QUI, "nombre", nombre, 1)
    F.controler_entier(QUI, "calme", calme, 0)
    if mesure not in COLONNES:
        raise ValueError("%s : mesure doit valoir « cloture » ou « plus_haut » (lu %r)" % (QUI, mesure))
    F.controler_communs(QUI, presence, exclues)


def signaux_plus_haut(ohlcv, marche, nombre, mesure, calme, presence, exclues):
    """Rend les soirs où la clôture dépasse le maximum des `nombre` séances d'avant.

    ① RÔLE — Décider les achats de C-115 et de C-292. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE action · `marche` : la vue du juge · `nombre` : combien de séances avant ce soir ·
    `mesure` : « cloture », comparer aux clôtures, ou « plus_haut », aux prix les plus hauts en séance · `calme` : séances sans
    autre plus haut, 0 pour ne rien exiger · `presence` : part des séances qui doivent avoir un cours · `exclues`.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. Exemple, nombre 3, clôtures 10, 12, 11, 12, 13 → rang 4 seulement : 13
    dépasse 12 ; le rang 3 égale 12 sans le dépasser. [rend: 1]
    ⑥ TRAITEMENT — L'état : la clôture du soir > maximum de la fenêtre qui finit la veille ; puis, soir par soir, les `calme`
    séances d'avant : une seule qui le remplissait annule, une seule qu'on ne peut pas dire annule aussi.
    ⑦ UNITÉ — Rang dans la série reçue. ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — Un soir sans cours parmi les `calme`
    est sauté. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(nombre, mesure, calme, presence, exclues)
    serie = F.cours_connus(QUI, ohlcv, marche, exclues, ("close", "high"))

    def depasse(k, seances):
        """Dit si la clôture de rang k dépasse la fenêtre d'avant. ① RÔLE — la condition. ② CONTEXTE D'APPEL — `etat`.
        ③ ENTRÉE — `k` · `seances`, la dernière étant celle de k. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux,
        ou None. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        d = F.debut_de_fenetre(serie, k - 1, seances[:-1], nombre, presence) if k else None
        return None if d is None else serie.close[k] > max(getattr(serie, COLONNES[mesure])[d:k])

    def etat(k, seances):
        """La règle entière au rang k. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`,
        `seances`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — voir la
        fonction. ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        ce_soir = depasse(k, seances)
        for recul in range(1, calme + 1) if ce_soir else ():
            if recul >= len(seances):
                return None
            q = F.rang_de_la_seance(serie, k, seances[-1 - recul])
            avant = False if q is None else depasse(q, seances[:-recul])
            if avant is not False:
                return None if avant is None else False
        return ce_soir
    exiges = F.cours_exiges(nombre, presence)

    def possibles(k):
        """Dit si le soir peut dépasser. ① RÔLE — le raccourci lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : (l'état peut être vrai, il peut être faux). [rend: 1] ⑥ TRAITEMENT —
        la fenêtre contient au moins les `exiges` derniers cours d'avant ce soir : en rester sous un seul tranche. ⑦ UNITÉ — — ⑧ POURQUOI — voir MODULE_SIGNAL_FENETRES, LA VITESSE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        return k >= exiges and serie.close[k] >= max(getattr(serie, COLONNES[mesure])[k - exiges:k]), True
    return F.parcourir(serie, nombre + 1 + calme, etat, possibles=possibles)


def memoire_signaux_plus_haut(nombre, mesure, calme, presence, exclues):
    """Rend la mémoire du signal sur la série de SON action : une séance, le passé venant de la vue du marché.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom.
    ③ ENTRÉE — `nombre`, `mesure`, `calme`, `presence`, `exclues` : les réglages. ④ CONDITIONS D'ENTRÉE — Bien formés.
    ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — Contrôler, rendre 1. ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(nombre, mesure, calme, presence, exclues)
    return 1
