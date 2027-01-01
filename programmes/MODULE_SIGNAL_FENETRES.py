#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_FENETRES.py — Ven 01-01-2027 (Paris)
EN ESSAI · module commun · Rôle : lire le passé d'une action pour les signaux qui n'achètent pas une baisse : rassembler ses cours connus, compter les fenêtres en séances de la bourse, parcourir les soirs un par un.
Quand l'appeler : jamais directement ; les sept modules de signal écrits le 01-01-2027 le chargent.

SIMULATION UNIQUEMENT : aucun ordre réel. Ce module ne décide aucun achat.

① RÔLE — Écrire une seule fois (R-708) ce que MODULE_SIGNAL_PLUS_HAUT, _VOLUME_EXCEPTIONNEL, _CROISEMENT_MOYENNES,
  _ACTIONS_CALMES, _TENDANCE_PROPRE, _ELAN et _DRAPEAU ont en commun.
② CONTEXTE D'APPEL — Chargé par son chemin par ces sept modules, comme MODULE_SIGNAL_PEU_LIQUIDES charge celui du retour à
  la moyenne : le juge charge un module de signal hors du chemin d'import.
③ ENTRÉE — Voir les fonctions.
④ CONDITIONS D'ENTRÉE — `programmes/MODULE_SIGNAL_RETOUR_MOYENNE.py` est à côté de ce fichier.
⑤ SORTIE — Le module expose `charger_voisin`, `controler_entier`, `controler_nombre`, `controler_communs`, `cours_connus`,
  `debut_de_fenetre`, `rang_de_la_seance`, `moyenne`, `ouvre_un_mois`, `parcourir` et `TOLERANCE`. [rend: 11]
⑥ TRAITEMENT — Un module de signal écrit seulement son ÉTAT : une fonction qui dit, pour un soir, vrai, faux ou « je ne peux
  pas le dire » (None). `parcourir` s'occupe du reste : l'action est-elle dans l'indice ce soir-là, quelles séances la bourse a
  tenues, et, pour un achat « au passage », la condition était-elle fausse la veille.
⑦ UNITÉ — Les durées en SÉANCES DE LA BOURSE ; `presence` est une part entre 0 et 1.
⑧ POURQUOI — Le juge coupe la série d'une action à chaque séance manquante ; compter 200 ou 252 séances dans un morceau
  ferait taire l'action presque un an après un seul cours absent. Les cours d'avant le morceau sont donc relus dans la vue du
  marché, comme dans MODULE_SIGNAL_RETOUR_MOYENNE. `presence` 0,95 (choix du Chat) : c'est la proportion de ce module, 190
  cours sur 200. LE PASSAGE : R-201, « le signal est un événement, pas un état ».
⑨ CE QUI CLOCHE — ① Après un trou de plus de 20 séances, la vue du marché ne remonte pas plus loin : le passé repart de zéro.
  ② Les séances de la bourse sont celles où au moins un membre de l'indice a un cours. ③ Les cours ne comptent pas les
  dividendes. ④ SON NOM COMPTE : la file ne suit que les modules appelés
  MODULE_SIGNAL_… quand elle relève ce dont une stratégie dépend (`definition`, ENCHAINER_LES_STRATEGIES) ; sous son premier nom,
  MODULE_FENETRES_DU_SIGNAL, un changement ici lui échappait.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_RETOUR_MOYENNE.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si l'autre module manque. [sort: non]
"""
import bisect
import importlib.util
import math
import os
import types


def charger_voisin(fichier):
    """Charge un programme rangé à côté de celui-ci.

    ① RÔLE — Une seule écriture du chargement par le chemin. ② CONTEXTE D'APPEL — Ce module et les modules de signal, à leur
    chargement. ③ ENTRÉE — `fichier` : un nom de fichier, comme MODULE_POSITIONS.py. ④ CONDITIONS D'ENTRÉE — Il existe.
    ⑤ SORTIE — UNE valeur : le module chargé. [rend: 1]
    ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — Voir ② de l'en-tête. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute ce fichier. ⑪ TERMINAISON — Rend la main, ou lève l'erreur de chargement. [sort: non]
    """
    spec = importlib.util.spec_from_file_location("voisin_" + fichier[:-3].lower(), os.path.join(
        os.path.dirname(os.path.abspath(__file__)), fichier))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_COMMUN = charger_voisin("MODULE_SIGNAL_RETOUR_MOYENNE.py")
# LA MARGE D'ARRONDI DES SEUILS EN POURCENTAGE : 105 ÷ 100 doit valoir +5 % exactement, quel que soit l'arrondi machine.
TOLERANCE = 1e-12
TOUT_LE_PASSE = 10 ** 6
ACHATS_ADMIS = ("passage", "etat")   # le premier soir où la condition devient vraie ; chaque soir où elle est vraie


def controler_entier(qui, nom, lu, plancher):
    """Refuse un réglage qui n'est pas un entier d'au moins `plancher`.

    ① RÔLE — Un contrôle écrit une fois. ② CONTEXTE D'APPEL — Les modules de signal. ③ ENTRÉE — `qui` : le nom du signal ·
    `nom` : celui du réglage · `lu` : sa valeur · `plancher` : un entier. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur. [rend: rien]
    ⑥ TRAITEMENT — Un booléen est refusé. ⑦ UNITÉ — Celle du réglage. ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    if type(lu) is not int or lu < plancher:
        raise ValueError("%s : %s doit être un entier d'au moins %d (lu %r)" % (qui, nom, plancher, lu))


def controler_nombre(qui, nom, lu, bas, haut):
    """Refuse un réglage qui n'est pas un nombre de l'intervalle fermé [`bas`, `haut`].

    ① RÔLE — Un contrôle écrit une fois. ② CONTEXTE D'APPEL — Les modules de signal. ③ ENTRÉE — `qui`, `nom`, `lu` : comme
    `controler_entier` · `bas`, `haut` : les bornes. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien]
    ⑥ TRAITEMENT — Un booléen et un NaN sont refusés. ⑦ UNITÉ — Celle du réglage.
    ⑧ POURQUOI — Un seuil écrit « 5 » au lieu de « 0,05 » doit s'arrêter ici. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    if isinstance(lu, bool) or not isinstance(lu, (int, float)) or not bas <= lu <= haut:
        raise ValueError("%s : %s doit être un nombre de %s à %s (lu %r)" % (qui, nom, bas, haut, lu))


def controler_communs(qui, presence, exclues, achat="etat"):
    """Refuse des réglages communs mal formés.

    ① RÔLE — Le contrôle de `presence`, `exclues` et `achat`. ② CONTEXTE D'APPEL — Les modules de signal. ③ ENTRÉE — `qui` :
    le nom du signal · `presence` : la part des séances qui doivent avoir un cours · `exclues` : les actions jamais achetées ·
    `achat` : « passage » ou « etat ». ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien]
    ⑥ TRAITEMENT — `presence` de 0,5 à 1 ; `controler_exclues` du module voisin ; `achat` parmi deux mots. ⑦ UNITÉ — —
    ⑧ POURQUOI — Sous la moitié des cours, une moyenne ne veut plus rien dire. ⑨ CE QUI CLOCHE — Une clé inconnue dans
    `exclues` n'est pas vue ici : l'épreuve confronte les clés au référentiel. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    controler_nombre(qui, "presence", presence, 0.5, 1)
    _COMMUN.controler_exclues(qui, exclues)
    if achat not in ACHATS_ADMIS:
        raise ValueError("%s : achat doit valoir « passage » ou « etat » (lu %r)" % (qui, achat))


def _colonne(qui, barres, champ):
    """Rend une colonne de cours ou de volumes, ou refuse un nombre inutilisable.

    ① RÔLE — Ne jamais laisser un nombre faux entrer dans une moyenne. ② CONTEXTE D'APPEL — `cours_connus`.
    ③ ENTRÉE — `qui` : le nom du signal · `barres` : des séances · `champ` : close, high, low ou volume.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : la liste des nombres ; un volume vide vaut 0. [rend: 1]
    ⑥ TRAITEMENT — Convertir, exiger fini, > 0 pour un cours, ≥ 0 pour un volume. ⑦ UNITÉ — Euros ; nombre d'actions.
    ⑧ POURQUOI — Un volume absent est une séance sans mesure ; un cours nul est une erreur. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    lus = []
    for b in barres:
        try:
            x = float(b.get("volume") or 0) if champ == "volume" else float(b[champ])
        except (KeyError, TypeError, ValueError) as e:
            raise ValueError("%s : %s illisible le %s (%s: %s)" % (qui, champ, b.get("date"), type(e).__name__, e))
        if not math.isfinite(x) or x < 0 or (x == 0 and champ != "volume"):
            raise ValueError("%s : %s inutilisable le %s (lu %r)" % (qui, champ, b.get("date"), x))
        lus.append(x)
    return lus


def _membres_du_soir(marche, jour):
    """Rend les actions de l'indice qui ont un cours ce soir-là.

    ① RÔLE — Une lecture par soir pour toutes les actions. ② CONTEXTE D'APPEL — `cours_connus` et `parcourir`.
    ③ ENTRÉE — `marche` : la vue du juge · `jour` : AAAA-MM-JJ. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un ensemble de clés. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
    ⑧ POURQUOI — La composition du JOUR, jamais celle d'aujourd'hui : sinon un signal qui achète la hausse est avantagé.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Gardé dans la vue, sous la même clé que le module voisin, pour le même contenu.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return marche.une_fois(("membres_du_soir", jour), lambda: frozenset(marche.membres(jour, 1)))


def cours_connus(qui, ohlcv, marche, exclues, champs):
    """Rassemble les cours d'une action : ceux du morceau reçu et ceux d'avant.

    ① RÔLE — Donner à un signal tout le passé connu de SON action. ② CONTEXTE D'APPEL — Chaque signal, une fois par morceau.
    ③ ENTRÉE — `qui` : le nom du signal · `ohlcv` : les séances reçues du juge · `marche` : la vue bornée, ou None ·
    `exclues` : les actions jamais achetées · `champs` : les colonnes voulues, parmi close, high, low, volume.
    ④ CONDITIONS D'ENTRÉE — Réglages déjà contrôlés.
    ⑤ SORTIE — UNE valeur : None si l'action n'achètera jamais ici (exclue, ou hors de l'indice sur tout le morceau) ; sinon
    un objet portant `valeur`, `marche`, `barres`, `dates`, une liste par champ, `decalage` (le rang, dans ces listes, de la
    première séance reçue) et `recues` (combien de séances ont été reçues). [rend: 1]
    ⑥ TRAITEMENT — Au premier soir où l'action est dans l'indice, demander à la vue tout son passé jusqu'à ce soir, et le
    mettre devant le morceau. ⑦ UNITÉ — Euros, actions.
    ⑧ POURQUOI — Tout le passé, et non une longueur fixe : une moyenne qui se lisse depuis le début (MACD, TSI, ADX) donne
    alors le même nombre où que le morceau commence. ⑨ CE QUI CLOCHE — Voir ⑨ ① de l'en-tête.
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    if marche is None:
        raise ValueError("%s : les cours des autres valeurs manquent (marche vaut None) ; la fiche doit demander « cours de "
                         "toutes les valeurs »" % qui)
    dates = _COMMUN.dates_controlees(qui, ohlcv)
    if marche.valeur in exclues:
        return None
    premier = next((i for i, d in enumerate(dates) if marche.valeur in _membres_du_soir(marche, d)), None)
    if premier is None:
        return None
    passe = marche.membres(dates[premier], TOUT_LE_PASSE)[marche.valeur]
    avant = passe[:max(0, len(passe) - premier - 1)]
    barres = list(avant) + list(ohlcv)
    return types.SimpleNamespace(valeur=marche.valeur, marche=marche, barres=barres, decalage=len(avant), recues=len(ohlcv),
                                 dates=[b["date"] for b in avant] + dates, **{c: _colonne(qui, barres, c) for c in champs})


def debut_de_fenetre(serie, k, seances, nombre, presence):
    """Rend le rang où commence la fenêtre des `nombre` dernières séances de la bourse, ou None s'il manque trop de cours.

    ① RÔLE — La seule écriture du comptage d'une fenêtre. ② CONTEXTE D'APPEL — Les états des signaux.
    ③ ENTRÉE — `serie` : voir `cours_connus` · `k` : le rang du dernier cours de la fenêtre · `seances` : les dates de la
    bourse, la dernière fermant la fenêtre · `nombre` : sa longueur · `presence` : la part de cours exigée.
    ④ CONDITIONS D'ENTRÉE — Le cours de rang `k` est daté au plus de la dernière séance, et le suivant est après elle.
    ⑤ SORTIE — UNE valeur : un rang, ou None. Exemple : 20 séances, un cours absent, présence 0,95 → 19 cours suffisent.
    [rend: 1]
    ⑥ TRAITEMENT — Chercher la première séance de la fenêtre, compter les cours depuis elle. ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — « Les 20 dernières séances » veut dire les mêmes jours pour toutes les actions. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    if len(seances) < nombre:
        return None
    d = bisect.bisect_left(serie.dates, seances[-nombre], 0, k + 1)
    return d if k + 1 - d >= presence * nombre - TOLERANCE else None


def rang_de_la_seance(serie, k, jour):
    """Rend le rang du cours daté de `jour`, ou None s'il n'y en a pas jusqu'au rang `k`.

    ① RÔLE — Lire « la clôture d'il y a 5 séances » sans la confondre avec une autre. ② CONTEXTE D'APPEL — Les états des
    signaux. ③ ENTRÉE — `serie` · `k` : le rang à ne pas dépasser · `jour` : AAAA-MM-JJ. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un rang, ou None. [rend: 1] ⑥ TRAITEMENT — Recherche par dichotomie. ⑦ UNITÉ — —
    ⑧ POURQUOI — Un cours absent décalerait le compte. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    d = bisect.bisect_left(serie.dates, jour, 0, k + 1)
    return d if d <= k and serie.dates[d] == jour else None


def moyenne(serie, k, seances, nombre, presence):
    """Rend la moyenne des clôtures des `nombre` dernières séances, ou None s'il manque trop de cours.

    ① RÔLE — La moyenne simple. ② CONTEXTE D'APPEL — Croisement, volume exceptionnel, élan. ③ ENTRÉE — `serie`, `k`,
    `seances`, `nombre`, `presence` : voir `debut_de_fenetre`. ④ CONDITIONS D'ENTRÉE — `serie.close` existe.
    ⑤ SORTIE — UNE valeur : des euros, ou None. [rend: 1] ⑥ TRAITEMENT — Somme sans erreur d'arrondi, divisée par le nombre
    de cours présents. ⑦ UNITÉ — Euros. ⑧ POURQUOI — Un cours absent est sauté, jamais inventé. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    d = debut_de_fenetre(serie, k, seances, nombre, presence)
    return None if d is None else math.fsum(serie.close[d:k + 1]) / (k + 1 - d)


def ouvre_un_mois(seances):
    """Dit si la dernière séance est la première séance de bourse de son mois.

    ① RÔLE — Le calendrier des signaux mensuels. ② CONTEXTE D'APPEL — Actions calmes, tendance propre. ③ ENTRÉE — `seances` :
    les dates de la bourse. ④ CONDITIONS D'ENTRÉE — Triées. ⑤ SORTIE — UNE valeur : vrai ou faux. [rend: 1]
    ⑥ TRAITEMENT — Comparer le mois des deux dernières. ⑦ UNITÉ — — ⑧ POURQUOI — Le soir, rien ne dit qu'une séance est la
    DERNIÈRE du mois ; la première se voit (comme MODULE_SIGNAL_PEU_LIQUIDES). ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return len(seances) > 1 and seances[-1][:7] != seances[-2][:7]


def parcourir(serie, profondeur, etat, achat="etat", mensuel=False):
    """Parcourt les soirs d'une action et rend ceux qui achètent.

    ① RÔLE — La boucle commune. ② CONTEXTE D'APPEL — Chaque signal. ③ ENTRÉE — `serie` : voir `cours_connus`, ou None ·
    `profondeur` : combien de séances de bourse l'état lit, jour compris · `etat` : une fonction (rang, séances) qui rend
    vrai, faux, ou None quand elle ne peut pas le dire · `achat` : « etat » ou « passage » · `mensuel` : vrai si l'état n'est
    jamais vrai ailleurs qu'à la première séance d'un mois. ④ CONDITIONS D'ENTRÉE — `etat` ne lit rien après le rang reçu.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang dans la série reçue du juge}. [rend: 1]
    ⑥ TRAITEMENT — Pour chaque soir où l'action est dans l'indice : les séances de la bourse jusqu'à ce soir, l'état ; au
    « passage », exiger en plus un cours à la séance d'avant et un état FAUX ce soir-là (pas None). ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Le jour demandé au marché est toujours le soir décidé. `mensuel` évite de lire le calendrier 20 fois pour
    rien. ⑨ CE QUI CLOCHE — Que l'action soit encore dans l'indice le jour de l'achat est vérifié par le juge.
    ⑩ EFFET — Les séances d'un soir sont gardées dans la vue. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    out = []
    for i in range(serie.recues if serie is not None else 0):
        k = i + serie.decalage
        jour = serie.dates[k]
        if mensuel and k and serie.dates[k - 1][:7] == jour[:7]:
            continue
        if serie.valeur not in _membres_du_soir(serie.marche, jour):
            continue
        seances = _COMMUN.seances_du_marche(serie.marche, jour, profondeur + 1)
        if not etat(k, seances):
            continue
        if achat == "passage" and (len(seances) < 2 or not k or serie.dates[k - 1] != seances[-2]
                                   or etat(k - 1, seances[:-1]) is not False):
            continue
        out.append({"i": i})
    return out
