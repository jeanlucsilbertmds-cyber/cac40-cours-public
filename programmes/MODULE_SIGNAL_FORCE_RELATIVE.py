#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_FORCE_RELATIVE.py — Mar 22-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-35 du catalogue, « la force relative » (« momentum ») : au début de chaque mois, acheter les actions de l'indice qui ont le plus monté sur une longue période passée.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_FORCE_RELATIVE.py
    fonction_signal   = signaux_force_relative
    reglages_signal   = {"periode": 252, "saut": 21, "nombre": 8}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — À la PREMIÈRE séance de chaque mois, classer les actions qui sont dans l'indice ce jour-là selon leur hausse
  sur `periode` séances, les `saut` dernières non comptées, et signaler la valeur si elle est parmi les `nombre`
  premières ; on achète à l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du
  juge, une fois par morceau de série de chaque valeur, avec `marche`, la vue des cours des autres valeurs bornée au
  jour demandé (`VueDuMarche`).
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge · trois réglages lus dans
  la fiche, sans valeur par défaut : `periode`, `saut`, `nombre`.
④ CONDITIONS D'ENTRÉE — `periode` et `nombre` entiers ≥ 1, `saut` entier ≥ 0 ; dates AAAA-MM-JJ strictement croissantes ;
  clôtures finies et positives. Tout manquement LÈVE ValueError : le juge met alors la fiche « EN ÉCHEC » (R-734).
⑤ SORTIE — Le module expose `signaux_force_relative`, `memoire_signaux_force_relative` et `classement`. [rend: 3]
⑥ TRAITEMENT — Hausse d'une valeur le jour t = clôture(t − saut) ÷ clôture(t − saut − periode) − 1, en séances de cette
  valeur.
⑦ UNITÉ — `periode` et `saut` en SÉANCES ; la hausse est une fraction (0,18 vaut +18 %).
⑧ POURQUOI — L'idée vient des dix familles que ChatGPT a données à Jean-Luc le 31-07-2026 (F7, BACKLOG A-58). LES
  RÉGLAGES 252, 21 ET 8 sont ceux d'un mémoire sur le CAC 40 de 2002 à 2016 (Manigault, 2017 : douze mois de passé, le
  dernier non compté, les 8 meilleures sur 40, un nouveau classement chaque mois), la seule étude trouvée sur notre
  indice ; le saut vient de ce que, sur un mois, les cours reviennent souvent en arrière (Jegadeesh et Titman, 1993).
  Toutes les sources, pour et contre : etudes/ETUDE_10, fiche C-35.
  LA PREMIÈRE SÉANCE DU MOIS, ET NON LA DERNIÈRE : le soir, on sait que la séance ouvre un mois nouveau (la veille était
  du mois d'avant) ; on ne sait pas, dans nos fichiers de cours, qu'elle est la dernière du mois.
  LES MEMBRES DU JOUR : la vue du juge ne rend que les valeurs dans l'indice ce jour-là. Classer les membres
  d'aujourd'hui avantagerait ce qui achète la hausse, puisqu'on entre dans l'indice en montant.
⑨ CE QUI CLOCHE — ① Une valeur qui n'a pas `periode + saut + 1` séances sans long trou n'est pas classée : une société
  récente, ou revenue dans l'indice après des mois sans cours, ne peut pas être achetée la première année. ② Les clôtures ne comptent pas les dividendes : une action qui en verse beaucoup
  est classée un peu trop bas. ③ Une valeur sans cours à la première séance du mois est jugée à sa première séance
  suivante, avec le classement de ce jour-là. ④ Une division
  d'actions que la courbe des calculs ne corrigerait pas se lirait comme une chute : la valeur tomberait en bas du
  classement pendant un an. Dix divisions de sociétés sorties de l'indice ont été ajoutées pour cela le 22-12-2026
  (`divisions_des_sorties` de programmes/COURBE_DES_CALCULS.py, BACKLOG A-1624) ; leurs autres opérations (distributions,
  droits) restent inconnues. ⑤ Le début d'une série, ou d'un morceau après un trou, n'est jamais un
  signal : la séance d'avant manque pour savoir si le mois est nouveau.
⑩ EFFET — Aucun : bibliothèque standard seule ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main. [sort: non]
"""
import math
import re


def _controler_reglages(periode, saut, nombre):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_force_relative` et `memoire_signaux_force_relative`, à leur entrée.
    ③ ENTRÉE — `periode`, `saut`, `nombre` : les réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — entiers, pas des booléens ; `periode` ≥ 1, `saut` ≥ 0, `nombre` ≥ 1.
    ⑦ UNITÉ — Séances ; nombre d'actions.
    ⑧ POURQUOI — Une valeur mal tapée dans la fiche doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, lu, bas in (("periode", periode, 1), ("saut", saut, 0), ("nombre", nombre, 1)):
        if isinstance(lu, bool) or not isinstance(lu, int) or lu < bas:
            raise ValueError("signaux_force_relative : %s doit être un entier d'au moins %d (lu %r)" % (nom, bas, lu))


def _cloture(b, valeur):
    """Rend la clôture d'une séance, ou refuse une clôture inutilisable.

    ① RÔLE — Lire un cours sans jamais laisser passer un nombre faux dans un classement.
    ② CONTEXTE D'APPEL — `classement`, deux fois par valeur classée.
    ③ ENTRÉE — `b` : une séance · `valeur` : la clé de sa valeur, pour le message.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : un nombre fini et strictement positif, en euros.
      [rend: 1]
    ⑥ TRAITEMENT — convertir, puis exiger fini et > 0.
    ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — Un cours vide ou nul placerait la valeur tout en haut ou tout en bas sans qu'une erreur le dise.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    try:
        c = float(b["close"])
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("signaux_force_relative : clôture illisible de %s le %s (%s: %s)"
                         % (valeur, b.get("date"), type(e).__name__, e))
    if not math.isfinite(c) or c <= 0:
        raise ValueError("signaux_force_relative : clôture inutilisable de %s le %s (lu %r)" % (valeur, b.get("date"), c))
    return c


def classement(membres, periode, saut):
    """Classe les valeurs de l'indice, un jour donné, de la plus forte hausse à la plus faible.

    ① RÔLE — Le classement, écrit une seule fois.
    ② CONTEXTE D'APPEL — `signaux_force_relative`, une fois par jour de classement (gardé par `marche.une_fois`).
    ③ ENTRÉE — `membres` : {valeur: ses séances, la dernière étant le jour du classement} · `periode`, `saut`.
    ④ CONDITIONS D'ENTRÉE — Séances triées par date ; réglages contrôlés.
    ⑤ SORTIE — UNE valeur : la liste des (valeur, hausse), la plus forte d'abord. Exemple, période 2, saut 1 : clôtures
      100, 110, 118, 50 → 118 ÷ 100 − 1 = 0,18 (le 50 du dernier jour n'est pas compté).
      [rend: 1]
    ⑥ TRAITEMENT — écarter les valeurs de moins de `periode + saut + 1` séances ; hausse entre les clôtures de rangs
      −1 − saut − periode et −1 − saut ; tri par hausse décroissante, puis par nom à égalité.
    ⑦ UNITÉ — Fraction.
    ⑧ POURQUOI — À égalité, l'ordre alphabétique : le même fichier doit donner le même classement (comme R-207bis).
    ⑨ CE QUI CLOCHE — Voir ⑨ ① et ② de l'en-tête.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur une clôture inutilisable.
      [sort: non]
    """
    hausses = []
    for v, s in membres.items():
        if len(s) < periode + saut + 1:
            continue
        hausses.append((v, _cloture(s[-1 - saut], v) / _cloture(s[-1 - saut - periode], v) - 1))
    return sorted(hausses, key=lambda x: (-x[1], x[0]))


def signaux_force_relative(ohlcv, marche, periode, saut, nombre):
    """Rend les premières séances de mois où la valeur est parmi les plus fortes hausses de l'indice.

    ① RÔLE — Décider les achats de l'idée C-35.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur ; l'épreuve du module ; l'épreuve d'arrivée des signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur` (attribut `valeur`, fonctions
      `membres(jour, seances)` et `une_fois(cle, calcul)`) · `periode`, `saut`, `nombre` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "rang": place au classement, à partir de 1, "hausse": fraction},
      vide si aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les réglages et les dates · ② pour chaque séance, sauf la première, dont le mois diffère
      de celui de la veille : demander à `marche` les membres CE JOUR-LÀ, classer, et signaler si la valeur est parmi
      les `nombre` premières.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête. Le jour demandé est toujours la séance décidée, jamais une autre : c'est ce que
      vérifie l'épreuve du module, en coupant toutes les séries à ce jour.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Le classement du jour est gardé dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, saut, nombre)
    if marche is None:
        raise ValueError("signaux_force_relative : les cours des autres valeurs manquent (marche vaut None) ; la fiche "
                         "doit demander « cours de toutes les valeurs »")
    dates = []
    for k, b in enumerate(ohlcv):
        d = b.get("date")
        if not isinstance(d, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            raise ValueError("signaux_force_relative : la séance de rang %d n'a pas de date AAAA-MM-JJ (lu %r)" % (k, d))
        if dates and not d > dates[-1]:
            raise ValueError("signaux_force_relative : dates non strictement croissantes au rang %d (%s après %s)"
                             % (k, d, dates[-1]))
        dates.append(d)
    out = []
    for i in range(1, len(dates)):
        jour = dates[i]
        if jour[:7] == dates[i - 1][:7]:
            continue
        places = marche.une_fois(("force_relative", jour, periode, saut),
                                 lambda: {v: (k + 1, h) for k, (v, h) in enumerate(
                                     classement(marche.membres(jour, periode + saut + 1), periode, saut))})
        place = places.get(marche.valeur)
        if place is not None and place[0] <= nombre:
            out.append({"i": i, "rang": place[0], "hausse": place[1]})
    return out


def memoire_signaux_force_relative(periode, saut, nombre):
    """Rend la mémoire de `signaux_force_relative` sur la série de SA valeur : deux séances.

    ① RÔLE — Déclarer combien de séances de `ohlcv` la décision lit, pour l'épreuve d'arrivée des signaux (décision de
      Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — `periode`, `saut`, `nombre` : les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : 2.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, puis rendre 2.
    ⑦ UNITÉ — Des séances, le jour décidé compris.
    ⑧ POURQUOI — La série reçue ne sert qu'à voir si le mois change entre la veille et le jour. Les cours du classement,
      `periode + saut + 1` séances, viennent de `marche`, que cette épreuve donne entière jusqu'au jour décidé.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, saut, nombre)
    return 2
