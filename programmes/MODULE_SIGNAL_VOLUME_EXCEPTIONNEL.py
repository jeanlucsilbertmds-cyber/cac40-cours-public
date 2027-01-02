#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_VOLUME_EXCEPTIONNEL.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat « volume exceptionnel » : acheter une action le lendemain d'un soir où elle s'est échangée bien plus que d'habitude, seule (idée C-138) ou avec une forte hausse dans une tendance de hausse (idée C-316).
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_VOLUME_EXCEPTIONNEL.py
    fonction_signal   = signaux_volume_exceptionnel
    reglages_signal   = {"periode": 50, "part": 0.1, "fois": 0, "hausse": 0, "tendance": 0, "echeances": "ecartees", "presence": 0.95, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs
Ce réglage est celui de C-138. Pour C-316 : part 0, fois 3, hausse 0.05, tendance 200, echeances « gardees ».

① RÔLE — Signaler chaque soir où toutes les conditions demandées sont vraies ; une condition à 0 n'est pas demandée. Achat à
  l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; `signaux_volume_exceptionnel` est
  appelée par `jouer`, une fois par morceau de série de chaque action.
③ ENTRÉE — Voir la fonction. ④ CONDITIONS D'ENTRÉE — `MODULE_SIGNAL_FENETRES.py` et `MODULE_SIGNAL_ABSORPTION.py` sont à côté.
⑤ SORTIE — Le module expose `signaux_volume_exceptionnel` et `memoire_signaux_volume_exceptionnel`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — Des nombres d'actions échangées ; `part`, `hausse` : fractions ; les durées en SÉANCES de la bourse.
⑧ POURQUOI — C-138 : ÉTUDE 23, prédiction 1, « une valeur dont le volume du jour est dans les 10 % les plus hauts de ses 50
  dernières séances […] en écartant les dates de calendrier connues ». Gervais, Kaniel et Mingelgrin (version de 1998) : rangs 46
  à 50 sur 50, le jour compris. Donc 5 séances au plus sur 50, ce soir compté. C-316 : fiche G-01 de
  echanges/SOURCE_GITHUB_PASSAGES.md : hausse d'au moins 5 %, volume d'au moins 3 fois la moyenne de 50 séances, clôture au-dessus
  de la moyenne 200. CHOIX DU CHAT : ① le volume est un NOMBRE D'ACTIONS (mots du catalogue), et non des euros comme chez Gervais ;
  ② la moyenne de C-316 porte sur les `periode` séances d'AVANT, sans le soir du bond, qui la gonflerait ; ③ les échéances
  mensuelles sont écartées pour C-138 seulement, car la source de C-316 ne le demande pas (R-708 : la date vient de
  `est_une_echeance_mensuelle` de MODULE_SIGNAL_ABSORPTION).
⑨ CE QUI CLOCHE — ① Les jours de révision d'indice et de détachement de dividende, que l'ÉTUDE 23 écarte aussi, ne le sont PAS.
  Une table des détachements existe (donnees/TABLE_DES_DIVIDENDES.csv), mais elle ne couvre que 38 des 75 actions : filtrer avec elle
  traiterait les actions différemment. Mesuré : 128 des 15 378 achats de C-138 ont leur soir de signal un jour de détachement connu. ② Le volume est celui de Paris. ③ Un gros volume peut accompagner une forte baisse :
  C-138 ne regarde pas le sens du cours. ④ L'étude mesure un écart entre deux paniers, et il est plus faible sur les grandes
  sociétés : ce n'est pas le gain d'un achat. ⑤ C-316 est une variante de C-138 : 136 de ses 145 achats y sont déjà.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py et MODULE_SIGNAL_ABSORPTION.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_volume", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

_ABSORPTION = F.charger_voisin("MODULE_SIGNAL_ABSORPTION.py")
QUI = "signaux_volume_exceptionnel"


def _controler_reglages(periode, part, fois, hausse, tendance, echeances, presence, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture de ce contrôle. ② CONTEXTE D'APPEL — Les deux fonctions publiques. ③ ENTRÉE — `periode`, `part`,
    `fois`, `hausse`, `tendance`, `echeances`, `presence`, `exclues` : lus dans la fiche. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur. [rend: rien]
    ⑥ TRAITEMENT — `periode` ≥ 2 ; `part` de 0 à 0,5 ; `fois` 0 ou de 1 à 100 ; `hausse` de 0 à 0,5 ; `tendance` ≥ 0 ; `echeances`
    « ecartees » ou « gardees » ; `part` ou `fois` demandé. ⑦ UNITÉ — Voir l'en-tête.
    ⑧ POURQUOI — Sans condition de volume, ce module achèterait tous les soirs sans le dire. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    F.controler_entier(QUI, "periode", periode, 2)
    F.controler_entier(QUI, "tendance", tendance, 0)
    F.controler_nombre(QUI, "part", part, 0, 0.5)
    F.controler_nombre(QUI, "hausse", hausse, 0, 0.5)
    F.controler_nombre(QUI, "fois", fois, 0, 100)
    if 0 < fois < 1 or not (part or fois):
        raise ValueError("%s : il faut part, ou fois d'au moins 1 (lu part %r, fois %r)" % (QUI, part, fois))
    if echeances not in ("ecartees", "gardees"):
        raise ValueError("%s : echeances doit valoir « ecartees » ou « gardees » (lu %r)" % (QUI, echeances))
    F.controler_communs(QUI, presence, exclues)


def signaux_volume_exceptionnel(ohlcv, marche, periode, part, fois, hausse, tendance, echeances, presence, exclues):
    """Rend les soirs de volume exceptionnel d'une action.

    ① RÔLE — Décider les achats de C-138 et de C-316. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE action · `marche` : la vue du juge · `periode` : la fenêtre du volume · `part` : ce soir
    est parmi cette part des plus forts volumes de la fenêtre, lui compris · `fois` : le volume vaut au moins `fois` la moyenne de
    la fenêtre d'AVANT ce soir · `hausse` : variation minimale depuis la séance d'avant · `tendance` : clôture au-dessus de la
    moyenne de tant de séances · `echeances` · `presence` · `exclues`. ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. Exemple, periode 50, part 0,1 : si 4 des 50 volumes dépassent celui de ce
    soir, il est 5e, et 5 ≤ 0,1 × 50 : signal ; si 5 le dépassent, non. [rend: 1]
    ⑥ TRAITEMENT — Dans l'ordre : un volume ce soir ; le rang ; la moyenne d'avant ; la hausse ; l'échéance ; la tendance.
    ⑦ UNITÉ — Rang dans la série reçue. ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — Une séance sans volume est sautée, et la
    fenêtre se tait si trop de volumes manquent. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(periode, part, fois, hausse, tendance, echeances, presence, exclues)
    serie = F.cours_connus(QUI, ohlcv, marche, exclues, ("close", "volume"))

    def volumes(k, seances):
        """Les volumes non nuls de la fenêtre qui finit au rang k, ou None. ① RÔLE — une fenêtre de volumes. ② CONTEXTE D'APPEL —
        `etat`. ③ ENTRÉE — `k`, `seances`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une liste, ou None. [rend: 1]
        ⑥ TRAITEMENT — la présence se compte sur les volumes, pas sur les cours. ⑦ UNITÉ — actions. ⑧ POURQUOI — — ⑨ CE QUI
        CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        d = F.debut_de_fenetre(serie, k, seances, periode, presence) if k >= 0 else None
        lus = [] if d is None else [w for w in serie.volume[d:k + 1] if w > 0]
        return lus if len(lus) >= presence * periode - F.TOLERANCE else None

    def bondit(k):
        """Dit si la clôture a assez monté depuis le cours d'avant. ① RÔLE — la hausse, écrite une fois. ② CONTEXTE D'APPEL — `etat`,
        `possibles`. ③ ENTRÉE — `k` ≥ 1. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1] ⑥ TRAITEMENT — —
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        return not hausse or serie.close[k] >= serie.close[k - 1] * (1 + hausse) * (1 - F.TOLERANCE)

    def etat(k, seances):
        """La règle au rang k. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`, `seances`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — voir la fonction.
        ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        soir = serie.volume[k]
        if not soir:
            return None
        if part:
            lus = volumes(k, seances)
            if lus is None:
                return None
            if sum(1 for w in lus if w > soir) + 1 > part * len(lus) + F.TOLERANCE:
                return False
        if fois:
            lus = volumes(k - 1, seances[:-1])
            if lus is None:
                return None
            if soir < fois * sum(lus) / len(lus) * (1 - F.TOLERANCE):
                return False
        if hausse:
            if not k or len(seances) < 2 or serie.dates[k - 1] != seances[-2]:
                return None
            if not bondit(k):
                return False
        if echeances == "ecartees" and _ABSORPTION.est_une_echeance_mensuelle(serie.dates[k]):
            return False
        if tendance:
            m = F.moyenne(serie, k, seances, tendance, presence)
            return None if m is None else serie.close[k] > m
        return True
    exiges, suivis = F.cours_exiges(periode, presence), F.sans_long_trou(serie) if serie and part else []

    def possibles(k):
        """Dit si le volume du soir peut être exceptionnel. ① RÔLE — le raccourci lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : (l'état peut être vrai, il peut être faux). [rend: 1] ⑥ TRAITEMENT —
        un volume ; la hausse ; puis le rang, sur les seuls cours que la fenêtre contient à coup sûr : trop de plus forts
        volumes parmi eux pour une fenêtre pleine, c'est non. ⑦ UNITÉ — — ⑧ POURQUOI — voir MODULE_SIGNAL_FENETRES, LA VITESSE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        fort = serie.volume[k]
        if not fort or k and not bondit(k):
            return False, True
        if not part or suivis[k] < min(periode, k) + 1:
            return True, True
        return sum(1 for w in serie.volume[max(0, k + 1 - exiges):k + 1] if fort < w) <= part * periode + F.LARGE, True
    return F.parcourir(serie, max(periode + 1, tendance), etat, possibles=possibles)


def memoire_signaux_volume_exceptionnel(periode, part, fois, hausse, tendance, echeances, presence, exclues):
    """Rend la mémoire du signal sur la série de SON action : une séance, le passé venant de la vue du marché.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom.
    ③ ENTRÉE — `periode`, `part`, `fois`, `hausse`, `tendance`, `echeances`, `presence`, `exclues` :
    les réglages. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1]
    ⑥ TRAITEMENT — Contrôler, rendre 1. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler_reglages(periode, part, fois, hausse, tendance, echeances, presence, exclues)
    return 1
