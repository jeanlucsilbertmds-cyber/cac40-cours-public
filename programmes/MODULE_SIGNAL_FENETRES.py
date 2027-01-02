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
  `debut_de_fenetre`, `rang_de_la_seance`, `moyenne`, `ouvre_un_mois`, `seances_du_marche`, `sans_long_trou`, `cours_exiges`,
  `bornes_de_moyenne`, `parcourir` et `TOLERANCE`. [rend: 15]
⑥ TRAITEMENT — Un module de signal écrit seulement son ÉTAT : une fonction qui dit, pour un soir, vrai, faux ou « je ne peux
  pas le dire » (None). `parcourir` s'occupe du reste : l'action est-elle dans l'indice ce soir-là, quelles séances la bourse a
  tenues, et, pour un achat « au passage », la condition était-elle fausse la veille.
⑦ UNITÉ — Les durées en SÉANCES DE LA BOURSE ; `presence` est une part entre 0 et 1.
⑧ POURQUOI — Le juge coupe la série d'une action à chaque séance manquante ; compter 200 ou 252 séances dans un morceau
  ferait taire l'action presque un an après un seul cours absent. Les cours d'avant le morceau sont donc relus dans la vue du
  marché, comme dans MODULE_SIGNAL_RETOUR_MOYENNE. `presence` 0,95 (choix du Chat) : c'est la proportion de ce module, 190
  cours sur 200. LE PASSAGE : R-201, « le signal est un événement, pas un état ».
  LA VITESSE (DR-2, 02-01-2027) : l'épreuve « un signal ne voit pas l'avenir » rejoue chaque signal sur des centaines de séries
  coupées, et refaisait pour chaque soir la liste des séances depuis les cours de quarante actions ; elle a dépassé son délai sur
  GitHub. Deux raccourcis, qui ne changent aucun signal : ① la liste d'un soir se déduit de celle de la veille
  (`seances_du_marche`) ; ② un soir que les seuls cours de l'action excluent déjà n'est pas lu au marché (`possibles`, voir
  `parcourir`). RIEN N'EST GARDÉ D'UN APPEL À L'AUTRE, exprès : un résultat calculé sur une série coupée et resservi à la série
  entière cacherait à l'épreuve un signal qui lit le lendemain.
⑨ CE QUI CLOCHE — ① Après un trou de plus de 20 séances, la vue du marché ne remonte pas plus loin : le passé repart de zéro.
  ② Les séances de la bourse sont celles où au moins un membre de l'indice a un cours. ③ Les cours ne comptent pas les
  dividendes. ④ SON NOM COMPTE : la file ne suit que les modules appelés
  MODULE_SIGNAL_… quand elle relève ce dont une stratégie dépend (`definition`, ENCHAINER_LES_STRATEGIES) ; sous son premier nom,
  MODULE_FENETRES_DU_SIGNAL, un changement ici lui échappait.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_RETOUR_MOYENNE.py au chargement ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si l'autre module manque. [sort: non]
"""
import bisect
import datetime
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
# Plus de 20 séances manquantes entre deux cours (le trou où la vue du marché coupe une série) font au moins 22 jours.
JOURS_D_UN_LONG_TROU = 22
DEPUIS_AU_PLUS = 30   # au-delà, le calcul entier coûte moins que la déduction
# LA MARGE DES RACCOURCIS : ils ne doivent écarter un soir que s'il ne peut PAS signaler, arrondis des cumuls compris.
LARGE = 1e-7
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
    ⑥ TRAITEMENT — Convertir, exiger fini, > 0 pour un cours, ≥ 0 pour un volume ; la liste entière d'abord, puis, si elle a
    un défaut, séance par séance pour le nommer. ⑦ UNITÉ — Euros ; nombre d'actions.
    ⑧ POURQUOI — Un volume absent est une séance sans mesure ; un cours nul est une erreur. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    try:                                                     # le cas courant : tout est bon, sans boucle écrite
        lus = [float(b.get("volume") or 0) for b in barres] if champ == "volume" else [float(b[champ]) for b in barres]
        if not lus or (math.isfinite(math.fsum(lus)) and (min(lus) > 0 or champ == "volume" and min(lus) == 0)):
            return lus
    except (KeyError, TypeError, ValueError, OverflowError):
        pass                                                 # la boucle ci-dessous nomme la séance fautive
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
    return d if k + 1 - d >= cours_exiges(nombre, presence) else None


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


def seances_du_marche(marche, jour, nombre, avant, depuis):
    """Rend les dates des `nombre` dernières séances de la bourse, `jour` compris : celles du module voisin, plus vite.

    ① RÔLE — Ne pas réunir les dates de quarante actions à chaque soir. ② CONTEXTE D'APPEL — `parcourir`.
    ③ ENTRÉE — `marche` : la vue du juge · `jour` : AAAA-MM-JJ, le soir décidé · `nombre` · `avant` : la liste que cette fonction
    a rendue pour un soir d'avant, avec le même `nombre`, ou vide · `depuis` : combien de cours l'action a eus depuis ce soir-là. ④ CONDITIONS D'ENTRÉE — L'action décidée a un cours à `jour`
    et au soir d'`avant`. ⑤ SORTIE — UNE valeur : la liste triée des dates, plus courte au début des données. [rend: 1]
    ⑥ TRAITEMENT — Lire de chacun ses `depuis` + 1 derniers cours. Si les membres de ce soir sont ceux du soir d'avant, et que ces
    cours remontent pour chacun jusqu'à ce soir-là, aucun passé n'a changé : la liste d'avant, plus les dates venues depuis.
    Sinon, le calcul entier. ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Égal au calcul entier : celui-ci réunit les dates du morceau de chaque membre jusqu'à `jour` ; mêmes membres, mêmes
    morceaux (la vue ne rend jamais un cours d'avant un long trou), et toutes les dates venues depuis. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Gardé dans la vue, sous la clé du module voisin, même contenu.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    def calculer():
        """Le calcul. ① RÔLE — voir la fonction. ② CONTEXTE D'APPEL — `une_fois`. ③ ENTRÉE — — ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : la liste. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET —
        aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        if avant and depuis <= DEPUIS_AU_PLUS:
            recents, soir = marche.membres(jour, depuis + 1), avant[-1]
            if all(s[0]["date"] <= soir for s in recents.values()) and (
                    recents.keys() == _membres_du_soir(marche, soir)):
                return (avant + sorted({b["date"] for s in recents.values() for b in s if b["date"] > soir}))[-nombre:]
        return _COMMUN.seances_du_marche(marche, jour, nombre)
    return marche.une_fois(("seances_du_marche", jour, nombre), calculer)


def sans_long_trou(serie):
    """Rend, pour chaque rang, combien de cours se suivent jusqu'à lui sans long trou entre deux.

    ① RÔLE — Dire quand une fenêtre de n séances contient au plus n cours de l'action. ② CONTEXTE D'APPEL — Les raccourcis des
    signaux. ③ ENTRÉE — `serie` : voir `cours_connus`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une liste d'entiers ≥ 1.
    [rend: 1] ⑥ TRAITEMENT — Repartir à 1 après un écart de `JOURS_D_UN_LONG_TROU` jours ou plus. ⑦ UNITÉ — Cours.
    ⑧ POURQUOI — Sans long trou, ces cours sont dans le même morceau de la vue, donc leurs dates sont toutes des séances de la
    bourse : si n + 1 cours se suivent ainsi, une fenêtre de n séances n'en contient pas plus de n. ⑨ CE QUI CLOCHE — Un écart de
    22 jours peut n'être pas un long trou : le soir est alors lu au marché, sans raccourci. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    rendu, hier = [], None
    for j in map(datetime.date.toordinal, map(datetime.date.fromisoformat, serie.dates)):
        rendu.append(rendu[-1] + 1 if rendu and j - hier < JOURS_D_UN_LONG_TROU else 1)
        hier = j
    return rendu


def cours_exiges(nombre, presence):
    """Rend le plus petit nombre de cours qu'une fenêtre doit contenir.

    ① RÔLE — L'exigence de présence, écrite une fois. ② CONTEXTE D'APPEL — `debut_de_fenetre` et les raccourcis. ③ ENTRÉE — `nombre`, `presence`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : un entier ≥ 1. Exemple : 200 et 0,95 → 190. [rend: 1] ⑥ TRAITEMENT — —
    ⑦ UNITÉ — Cours. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return max(1, math.ceil(presence * nombre - TOLERANCE))


def bornes_de_moyenne(serie, nombre, presence):
    """Prépare, sans lire le marché, les bornes entre lesquelles tombe `moyenne` à chaque rang.

    ① RÔLE — Écarter les soirs où une comparaison à cette moyenne est déjà tranchée. ② CONTEXTE D'APPEL — Les raccourcis du
    croisement et de l'élan. ③ ENTRÉE — `serie`, ou None · `nombre`, `presence` : ceux de `moyenne`. ④ CONDITIONS D'ENTRÉE —
    `serie.close` existe. ⑤ SORTIE — UNE valeur : une fonction (rang) → (borne basse, borne haute) ; (+∞, −∞) si la moyenne ne peut
    pas se dire, (−∞, +∞) si rien n'est sûr. [rend: 1]
    ⑥ TRAITEMENT — La fenêtre contient de `cours_exiges` à `nombre` cours, les derniers : prendre la plus petite et la plus grande
    des moyennes possibles, élargies de `LARGE`. ⑦ UNITÉ — Euros. ⑧ POURQUOI — Combien de cours sont dans la fenêtre demande le
    marché ; les bornes, non. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    if serie is None:
        return None
    mini, suivis, cumul = cours_exiges(nombre, presence), sans_long_trou(serie), [0.0]
    for c in serie.close:
        cumul.append(cumul[-1] + c)

    def bornes(k):
        """Les bornes au rang k. ① RÔLE — voir la fonction. ② CONTEXTE D'APPEL — un raccourci. ③ ENTRÉE — `k`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : des euros. [rend: 2] ⑥ TRAITEMENT — — ⑦ UNITÉ — euros. ⑧ POURQUOI — — ⑨ CE QUI
        CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        if k + 1 < mini:
            return math.inf, -math.inf
        if suivis[k] < min(nombre, k) + 1:
            return -math.inf, math.inf
        fin = cumul[k + 1]
        m = [(fin - cumul[k + 1 - n]) / n for n in range(mini, min(nombre, k + 1) + 1)]
        return min(m) * (1 - LARGE), max(m) * (1 + LARGE)
    return bornes


def parcourir(serie, profondeur, etat, achat="etat", mensuel=False, possibles=None):
    """Parcourt les soirs d'une action et rend ceux qui achètent.

    ① RÔLE — La boucle commune. ② CONTEXTE D'APPEL — Chaque signal. ③ ENTRÉE — `serie` : voir `cours_connus`, ou None ·
    `profondeur` : combien de séances de bourse l'état lit, jour compris · `etat` : une fonction (rang, séances) qui rend
    vrai, faux, ou None quand elle ne peut pas le dire · `achat` : « etat » ou « passage » · `mensuel` : vrai si l'état n'est
    jamais vrai ailleurs qu'à la première séance d'un mois · `possibles` : None, ou une fonction (rang) qui, sur les seuls cours
    de l'action jusqu'à ce rang, rend deux booléens : l'état peut-il être vrai ? peut-il être faux (et non None) ? ④ CONDITIONS D'ENTRÉE — `etat` et `possibles` ne lisent rien après le rang reçu ;
    `possibles` ne dit « non » que s'il en est sûr : dans le doute, oui.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang dans la série reçue du juge}. [rend: 1]
    ⑥ TRAITEMENT — Pour chaque soir où l'action est dans l'indice : les séances de la bourse jusqu'à ce soir, l'état ; au
    « passage », exiger en plus un cours à la séance d'avant et un état FAUX ce soir-là (pas None). ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Le jour demandé au marché est toujours le soir décidé. `mensuel` évite de lire le calendrier 20 fois pour
    rien ; `possibles` évite de le lire aux soirs déjà tranchés (en-tête, LA VITESSE). ⑨ CE QUI CLOCHE — Que l'action soit encore dans l'indice le jour de l'achat est vérifié par le juge.
    ⑩ EFFET — Les séances d'un soir sont gardées dans la vue. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    out, seances, lu = [], [], 0
    for i in range(serie.recues if serie is not None else 0):
        k = i + serie.decalage
        jour = serie.dates[k]
        if mensuel and k and serie.dates[k - 1][:7] == jour[:7]:
            continue
        if possibles and not (possibles(k)[0] and (achat != "passage" or k and possibles(k - 1)[1])):
            continue
        if serie.valeur not in _membres_du_soir(serie.marche, jour):
            continue
        seances = seances_du_marche(serie.marche, jour, profondeur + 1, seances, k - lu)
        lu = k
        if not etat(k, seances):
            continue
        if achat == "passage" and (len(seances) < 2 or not k or serie.dates[k - 1] != seances[-2]
                                   or etat(k - 1, seances[:-1]) is not False):
            continue
        out.append({"i": i})
    return out
