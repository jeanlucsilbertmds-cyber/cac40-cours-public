#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_PEU_LIQUIDES.py — Jeu 24-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-282 du catalogue, « les actions les moins faciles à revendre » : au début de chaque mois, acheter les actions de l'indice dont le cours bouge le plus pour peu d'argent échangé.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_PEU_LIQUIDES.py
    fonction_signal   = signaux_peu_liquides
    reglages_signal   = {"periode": 60, "minimum": 57, "nombre": 4, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — À la PREMIÈRE séance de bourse de chaque mois, classer les actions qui sont dans l'indice ce jour-là, hors
  `exclues`, selon la moyenne sur `periode` séances, jour compris, de |variation du jour| ÷ (clôture × volume), et
  signaler la valeur si elle est parmi les `nombre` plus élevées ; on achète à l'ouverture du lendemain (c'est le juge qui
  le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du
  juge, une fois par morceau de série de chaque valeur, avec `marche`, la vue des cours des autres valeurs bornée au
  jour demandé (`VueDuMarche`).
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge · quatre réglages lus dans
  la fiche, sans valeur par défaut : `periode`, `minimum`, `nombre`, `exclues`.
④ CONDITIONS D'ENTRÉE — `periode` et `nombre` entiers ≥ 1 ; `minimum` entier de 1 à `periode` ; `exclues` liste de clés de
  valeurs ; dates AAAA-MM-JJ strictement croissantes ; clôtures finies et positives, volumes finis et non négatifs ou
  vides. Tout manquement LÈVE ValueError : le juge met alors la fiche « EN ÉCHEC » (R-734).
⑤ SORTIE — Le module expose `signaux_peu_liquides`, `memoire_signaux_peu_liquides` et `classement`. [rend: 3]
⑥ TRAITEMENT — Voir `classement` et `signaux_peu_liquides`.
⑦ UNITÉ — `periode` et `minimum` en SÉANCES de la bourse ; le rapport est une fraction par euro échangé : 0,000000001 veut
  dire qu'un million d'euros échangés accompagne une variation de 0,1 %.
⑧ POURQUOI — Règle écrite et figée le 24-12-2026 à 17h02 AVANT tout comptage (BACKLOG A-1659). L'idée : qui accepte de
  garder ce qui se revend mal doit être payé pour cela. La mesure est celle d'Amihud (2002). CHOIX DU
  CHAT, À VALIDER PAR JEAN-LUC : 60 séances, 4 actions, chaque mois (adaptation, BACKLOG A-1650 ㉑) ; 57 rapports sur 60 suffisent (95 %),
  les séances absentes étant sautées ; la première séance du mois, comme la force relative (C-35), parce que nos fichiers
  de cours ne disent pas, le soir, qu'une séance est la dernière du mois.
  LES BANQUES : R-204 les exclut des signaux ; le juge ne le fait pas, donc la fiche nomme leurs clés dans `exclues`.
  Elles sont écartées AVANT le classement : une banque parmi les 4 ne prend pas la place d'une autre action.
⑨ CE QUI CLOCHE — ① Amihud calcule sur l'année et sur toute la bourse américaine ; nos 40 valeurs sont toutes faciles à
  revendre. ② Le volume est celui de Paris : une action échangée surtout ailleurs paraît moins facile à revendre qu'elle
  ne l'est (STMicroelectronics arrive en tête des 892 achats comptés le 24-12-2026). ③ Une valeur sans cours à la première
  séance du mois n'est pas achetée ce mois-là. ④ Une clé mal écrite dans `exclues` n'exclut rien et rien ne le dit ici :
  l'épreuve du module confronte les clés de la fiche au référentiel. ⑤ Une division d'actions que la courbe des calculs ne
  corrigerait pas se lirait comme une énorme variation d'un jour et placerait la valeur en tête pendant 60 séances.
⑩ EFFET — LIT et exécute `programmes/MODULE_SIGNAL_RETOUR_MOYENNE.py` au chargement (il ne fait que définir des
  fonctions) ; sinon aucun : n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si l'autre module manque. [sort: non]
"""
import importlib.util
import math
import os

# TROIS LECTURES COMMUNES AUX DEUX SIGNAUX, ÉCRITES UNE FOIS (R-708), chargées par leur chemin comme le fait
# programmes/MODULE_SIGNAL_RSI_REBOND.py : le juge charge un module de signal hors du chemin d'import.
_spec = importlib.util.spec_from_file_location("module_signal_retour_moyenne_pour_peu_liquides", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_RETOUR_MOYENNE.py"))
_COMMUN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_COMMUN)


def _controler_reglages(periode, minimum, nombre, exclues):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_peu_liquides` et `memoire_signaux_peu_liquides`, à leur entrée.
    ③ ENTRÉE — `periode`, `minimum`, `nombre`, `exclues` : les réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — trois entiers ≥ 1, pas des booléens ; `minimum` ≤ `periode` ; puis `controler_exclues`.
    ⑦ UNITÉ — Séances ; nombre d'actions.
    ⑧ POURQUOI — Une valeur mal tapée dans la fiche doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, lu in (("periode", periode), ("minimum", minimum), ("nombre", nombre)):
        if isinstance(lu, bool) or not isinstance(lu, int) or lu < 1:
            raise ValueError("signaux_peu_liquides : %s doit être un entier d'au moins 1 (lu %r)" % (nom, lu))
    if minimum > periode:
        raise ValueError("signaux_peu_liquides : minimum (%d) dépasse periode (%d)" % (minimum, periode))
    _COMMUN.controler_exclues("signaux_peu_liquides", exclues)


def _nombres(s, champ, valeur):
    """Rend les clôtures ou les volumes d'une série, ou refuse un nombre inutilisable.

    ① RÔLE — Lire des cours ou des volumes sans jamais laisser passer un nombre faux dans un classement.
    ② CONTEXTE D'APPEL — `classement`, deux fois par valeur.
    ③ ENTRÉE — `s` : des séances · `champ` : « close » ou « volume » · `valeur` : la clé de la valeur, pour le message.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des clôtures, strictement positives ; ou des volumes, zéro quand la case est vide ou
      absente.
      [rend: 1]
    ⑥ TRAITEMENT — convertir, puis exiger que tout soit fini (une somme finie le dit d'un coup), et > 0 pour une clôture,
      ≥ 0 pour un volume.
    ⑦ UNITÉ — Euros ; nombre d'actions.
    ⑧ POURQUOI — Un volume vide ou nul est une séance sans mesure, que la règle saute ; une clôture nulle est une erreur.
      D'un coup et non un par un : le classement se refait des dizaines de milliers de fois dans l'épreuve d'arrivée.
    ⑨ CE QUI CLOCHE — Le message nomme la valeur et la période, pas la séance fautive.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    try:
        lus = [float(b["close"]) for b in s] if champ == "close" else [float(b.get("volume") or 0) for b in s]
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("signaux_peu_liquides : %s illisible de %s du %s au %s (%s: %s)"
                         % (champ, valeur, s[0].get("date"), s[-1].get("date"), type(e).__name__, e))
    if lus and (not math.isfinite(sum(lus)) or min(lus) < 0 or (champ == "close" and 0 in lus)):
        raise ValueError("signaux_peu_liquides : %s inutilisable de %s du %s au %s (nul, négatif ou infini)"
                         % (champ, valeur, s[0].get("date"), s[-1].get("date")))
    return lus


def classement(membres, seances, minimum, exclues):
    """Classe les valeurs de l'indice, un jour donné, de la moins facile à revendre à la plus facile.

    ① RÔLE — Le classement, écrit une seule fois.
    ② CONTEXTE D'APPEL — `signaux_peu_liquides`, une fois par première séance de mois (gardé par `marche.une_fois`).
    ③ ENTRÉE — `membres` : {valeur: ses séances, la dernière étant le jour du classement} · `seances` : les dates des
      `periode` + 1 dernières séances de la bourse · `minimum` · `exclues`.
    ④ CONDITIONS D'ENTRÉE — Séances triées par date ; réglages contrôlés.
    ⑤ SORTIE — UNE valeur : la liste des (valeur, rapport), le plus élevé d'abord. Exemple, deux séances mesurées : clôtures
      100, 110, 99 et volumes 1, 10, 10 → (0,1 ÷ 1 100 + 0,1 ÷ 990) ÷ 2 = 0,0000959….
      [rend: 1]
    ⑥ TRAITEMENT — écarter les `exclues` ; pour chaque séance de la période où la valeur a un cours, un volume et un cours
      à la séance de bourse d'avant : |clôture ÷ clôture d'avant − 1| ÷ (clôture × volume) ; écarter une valeur qui en a
      moins de `minimum` ; moyenne ; tri par rapport décroissant, puis par nom à égalité.
    ⑦ UNITÉ — Fraction par euro échangé.
    ⑧ POURQUOI — La variation d'un cours à travers une séance absente n'est pas une variation d'un jour : elle est sautée. À
      égalité, l'ordre alphabétique : le même fichier doit donner le même classement (comme R-207bis).
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un nombre inutilisable.
      [sort: non]
    """
    veille = dict(zip(seances[1:], seances))
    rapports = []
    for v, s in membres.items():
        if v in exclues:
            continue
        c, w, jours = _nombres(s, "close", v), _nombres(s, "volume", v), [b["date"] for b in s]
        # les rangs dont le cours d'avant n'est pas celui de la séance de bourse d'avant
        sautes = () if jours == seances[-len(s):] else {k for k in range(1, len(s)) if veille.get(jours[k]) != jours[k - 1]}
        mesures = [abs(y / x - 1) / (y * z) for k, (x, y, z) in enumerate(zip(c, c[1:], w[1:]), 1)
                   if z > 0 and k not in sautes]
        if len(mesures) >= minimum:
            rapports.append((v, math.fsum(mesures) / len(mesures)))
    return sorted(rapports, key=lambda x: (-x[1], x[0]))


def signaux_peu_liquides(ohlcv, marche, periode, minimum, nombre, exclues):
    """Rend les premières séances de mois où la valeur est parmi les moins faciles à revendre de l'indice.

    ① RÔLE — Décider les achats de l'idée C-282.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur ; l'épreuve du module ; l'épreuve d'arrivée des signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur` (attribut `valeur`, fonctions
      `membres(jour, seances)` et `une_fois(cle, calcul)`) · `periode`, `minimum`, `nombre`, `exclues` : lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "rang": place au classement, à partir de 1, "rapport": fraction par
      euro}, vide si aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les réglages et les dates ; valeur exclue → aucun signal · ② pour chaque séance dont le mois
      diffère de celui du cours d'avant de la valeur, et pour la première du morceau : demander à `marche` les séances de
      la bourse ; garder celles dont la séance de bourse d'avant est d'un autre mois et qui ont `periode` + 1 séances
      connues · ③ classer, et signaler si la valeur est parmi les `nombre` premières.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête. Le jour demandé est toujours la séance décidée, jamais une autre : c'est ce que vérifie
      l'épreuve du module, en coupant toutes les séries à ce jour.
    ⑨ CE QUI CLOCHE — Que la valeur soit encore dans l'indice à la séance d'achat n'est pas vérifié ici : le soir du
      signal, on ne le sait pas ; `achat_admis` du juge le fait, et la place laissée n'est pas donnée à la suivante.
    ⑩ EFFET — Le classement du jour est gardé dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, minimum, nombre, exclues)
    if marche is None:
        raise ValueError("signaux_peu_liquides : les cours des autres valeurs manquent (marche vaut None) ; la fiche doit "
                         "demander « cours de toutes les valeurs »")
    dates = _COMMUN.dates_controlees("signaux_peu_liquides", ohlcv)
    if marche.valeur in exclues:
        return []
    out = []
    for i, jour in enumerate(dates):
        if i and jour[:7] == dates[i - 1][:7]:
            continue
        seances = _COMMUN.seances_du_marche(marche, jour, periode + 1)
        if len(seances) < periode + 1 or seances[-1] != jour or seances[-2][:7] == jour[:7]:
            continue
        places = marche.une_fois(("peu_liquides", jour, periode, minimum, tuple(exclues)),
                                 lambda: {v: (k + 1, r) for k, (v, r) in enumerate(
                                     classement(marche.membres(jour, periode + 1), seances, minimum, exclues))})
        place = places.get(marche.valeur)
        if place is not None and place[0] <= nombre:
            out.append({"i": i, "rang": place[0], "rapport": place[1]})
    return out


def memoire_signaux_peu_liquides(periode, minimum, nombre, exclues):
    """Rend la mémoire de `signaux_peu_liquides` sur la série de SA valeur : une séance.

    ① RÔLE — Déclarer combien de séances de `ohlcv` la décision lit, pour l'épreuve d'arrivée des signaux (décision de
      Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — `periode`, `minimum`, `nombre`, `exclues` : les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : 1.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, puis rendre 1.
    ⑦ UNITÉ — Des séances, le jour décidé compris.
    ⑧ POURQUOI — Le changement de mois et le classement se lisent sur les séances rendues par `marche`, que cette épreuve
      donne entières jusqu'au jour décidé ; la séance d'avant de la valeur ne sert qu'à éviter un calcul inutile.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, minimum, nombre, exclues)
    return 1
