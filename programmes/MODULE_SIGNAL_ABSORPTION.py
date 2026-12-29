#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_ABSORPTION.py — Jeu 24-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-209 du catalogue, « le gros volume qui n'arrive plus à faire baisser » : l'action baisse depuis une semaine, on en échange deux fois plus que d'habitude, et le cours ne bouge presque plus.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

ÉTAT AU 24-12-2026 : À L'ESSAI, NON JOUÉ. Aucun gain n'a été calculé ni regardé pour cette idée. La fiche n'est PAS au
registre des stratégies : Jean-Luc n'a donné son accord pour aucun test (BACKLOG A-1647 ⑦). L'examen final de cette
fiche doit rester fermé : voir « LE VERROU » en ⑧.

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_ABSORPTION.py
    fonction_signal   = signaux_absorption
    reglages_signal   = {"baisse": 5, "volume": 2, "moyenne_volume": 20, "variation_max": 0.005, "echeances": "mensuelles"}
    donnees_demandees = cours + cours de toutes les valeurs

① RÔLE — Signaler une séance quand, le même soir, les cinq conditions de la déclaration du 24-12-2026 (version 3, 03h37 ; la
  règle de C-209 y est celle de la version 2 de 01h51,
  écrite avant tout calcul de gain) sont vraies. On achète à l'ouverture du lendemain ; c'est le juge qui le fait (R-601).
    1. l'action baisse : clôture du jour < clôture d'il y a `baisse` séances ;
    2. le volume est très gros : volume du jour ≥ `volume` × la moyenne des `moyenne_volume` séances d'avant, le jour
       même non compté ;
    3. le cours ne bouge presque plus : variation du jour strictement entre −`variation_max` et +`variation_max` ;
    4. l'action fait mieux que le marché : sa variation est strictement au-dessus de la médiane des variations du jour
       des actions du CAC 40 ;
    5. ce n'est pas un jour d'échéance mensuelle : le 3e vendredi du mois, ou la séance d'avant quand il est fermé.
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du
  juge, une fois par morceau de série de chaque valeur, avec `marche`, la vue des cours des autres valeurs bornée au
  jour demandé (`VueDuMarche`). Épreuves : tests/EPREUVES_DU_SIGNAL_ABSORPTION_Jeu_24-12-2026.py.
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur (`date`, `close`, `volume`) · `marche` : un `MarcheVuParUneValeur` du
  juge · cinq réglages lus dans la fiche, sans valeur par défaut : `baisse`, `volume`, `moyenne_volume`,
  `variation_max`, `echeances`.
④ CONDITIONS D'ENTRÉE — `baisse` et `moyenne_volume` entiers ≥ 1 ; `volume` nombre > 0 ; `variation_max` dans ]0, 1[ ;
  `echeances` vaut « mensuelles », seule valeur admise ; dates AAAA-MM-JJ strictement croissantes ; clôtures et volumes
  finis et ≥ 0. Tout manquement LÈVE ValueError : le juge met alors la fiche « EN ÉCHEC » (R-734).
⑤ SORTIE — Le module expose `signaux_absorption`, `memoire_signaux_absorption` et `est_une_echeance_mensuelle`. [rend: 3]
⑥ TRAITEMENT — Voir les fonctions. Variation du jour = clôture du jour ÷ clôture de la séance d'avant − 1.
⑦ UNITÉ — `baisse` et `moyenne_volume` en SÉANCES DU MARCHÉ ; `variation_max` est une fraction (0,005 vaut 0,5 %).
⑧ POURQUOI —
  L'IDÉE. Quand beaucoup de titres s'échangent et que le cours cesse de baisser, quelqu'un achète tout ce qui se vend.
  Celui qui perd est le dernier vendeur.
  LES CHIFFRES 5, 2 et 0,5 % sont des CHOIX DE DÉPART, sans étude derrière eux (BACKLOG A-1642) : une semaine de bourse,
  un double qui se voit nettement, un quart du mouvement ordinaire d'une journée.
  MIEUX QUE LE MARCHÉ : sans cette condition, un jour où tout le marché s'arrête de baisser passerait pour une histoire
  propre à l'action. Exigée par l'expert, comme le retrait des échéances.
  LES ÉCHÉANCES : ces jours-là, des contrats se terminent et le volume gonfle sans raison propre à l'action.
  LE VENDREDI FERMÉ SE CALCULE, IL NE SE CONSTATE PAS. Entre le 15 et le 21 du mois, le seul vendredi où la bourse de
  Paris est fermée est le Vendredi saint, deux jours avant Pâques, connu des années d'avance. L'échéance tombe alors le
  jeudi. Le jeudi soir, les cours ne disent pas encore que le lendemain sera fermé : le déduire des cours serait lire
  l'avenir, et le signal changerait selon que la série s'arrête ce soir-là ou non. Cas réels : jeudis 20-04-2000,
  17-04-2003, 20-03-2008, 17-04-2014.
  UN COURS QUI MANQUE SE VOIT PAR LE MARCHÉ. Une séance absente n'a pas de ligne dans la série : compter des lignes
  ferait passer six lignes pour six séances. Le module compare donc les dates de l'action à celles du marché (toutes
  les dates où une action du CAC 40 a un cours). S'il manque une séance sur les `moyenne_volume` + 1 dernières, ou si un
  volume y est nul : pas de signal. C'est la déclaration : « il manque un cours sur les 6 dernières séances ou un volume
  sur les 21 : pas de signal » (une ligne de nos fichiers porte toujours le cours ET le volume).
  LES BANQUES : BNP Paribas, Société Générale, Crédit Agricole et AXA sont exclues des signaux de calcul (R-204). Le juge
  ne les écarte pas ; la déclaration dit, dans la partie propre à C-209 depuis sa version 3, que « le signal
  les écarte lui-même ». Leur liste vient de la LOI et non de la
  fiche : aucune case de la fiche ne la porte, et la moulinette ne doit pas pouvoir la faire varier.
  LES ÉGALITÉS : un cours à +0,5 % pile calculé en virgule flottante rend parfois 0,004999999999999 ; la comparaison
  dirait alors « moins de 0,5 % ». Deux nombres plus proches que TOLERANCE sont donc tenus pour égaux.
  LE VERROU. L'idée est « à l'essai » : années de réglage seulement (2000 au 12-10-2018). Sa fiche, le jour où elle sera
  inscrite, doit porter « EXAMEN FERMÉ » dans sa case `bloque_par` ; la porte du juge refuse alors l'examen avant toute
  lecture des années d'examen (`_examen_ferme` de programmes/JUGER_UNE_FICHE.py), et le lanceur s'arrête après
  l'entraînement. La marque ferme aussi toute autre fiche qui nomme ce même signal.
⑨ CE QUI CLOCHE — ① Une fermeture imprévue de la bourse un 3e vendredi (aucune depuis 2000) ne serait pas connue la
  veille : ce jeudi serait éprouvé comme un jour ordinaire. ② De 2000 à 2003, le volume ne gonfle pas nettement les
  jours d'échéance ; le filtre est gardé partout, car une règle qui change en route serait plus fragile. ③ La
  déclaration ne parle que de l'indice le jour de l'ACHAT ; ce module exige aussi qu'elle y soit le jour du SIGNAL, comme
  le programme de compte de la déclaration (« celles du CAC 40 ce jour-là »). ④ ArcelorMittal est hors de l'univers par
  décision (A-410) : le juge ne la donne pas, elle ne compte pas non plus dans la médiane. ⑤ L'achat n'est pas vérifié
  ici : un signal la veille d'une sortie de l'indice est rendu, et c'est le juge qui n'achète pas (Valeo, 07-08-2001).
⑩ EFFET — Aucun : bibliothèque standard seule ; n'écrit rien, ne touche pas au réseau.
⑪ TERMINAISON — Rend la main. [sort: non]
"""
import datetime
import math
import re
import statistics

# Les quatre valeurs de R-204 (« Banques exclues en permanence des signaux techniques : BNP PARIBAS, SOCIETE GENERALE,
# CREDIT AGRICOLE SA, AXA »), sous la clé que le juge donne à chaque valeur (`JUGE_DES_STRATEGIES.table_mnemoniques`).
# L'épreuve E8 du module confronte cette liste à la ligne R-204 du REGISTRE et au référentiel des valeurs.
EXCLUES_PAR_R204 = frozenset({"BNP_PARIBAS", "SOCIETE_GENERALE", "CREDIT_AGRICOLE_SA", "AXA"})

# Deux nombres plus proches que cela, en proportion, sont le même : l'arrondi du calcul est de l'ordre de 1e-16, et deux
# variations différentes tirées de cours à deux décimales s'écartent de 0,5 % d'au moins 5e-8 pour un cours de 1 000 €.
TOLERANCE = 1e-12


def _controler_reglages(baisse, volume, moyenne_volume, variation_max, echeances):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_absorption` et `memoire_signaux_absorption`, à leur entrée.
    ③ ENTRÉE — `baisse`, `volume`, `moyenne_volume`, `variation_max`, `echeances` : les réglages lus dans la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — voir ④ de l'en-tête ; un booléen est refusé partout (en Python, vrai vaut 1).
    ⑦ UNITÉ — Séances ; fraction pour `variation_max`.
    ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu, pas être devinée. `echeances` n'admet que « mensuelles » : la
      déclaration n'en prévoit pas d'autre, et un mot inconnu ne doit pas éteindre le filtre en silence.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, lu in (("baisse", baisse), ("moyenne_volume", moyenne_volume)):
        if isinstance(lu, bool) or not isinstance(lu, int) or lu < 1:
            raise ValueError("signaux_absorption : %s doit être un entier d'au moins 1 (lu %r)" % (nom, lu))
    for nom, lu, haut in (("volume", volume, math.inf), ("variation_max", variation_max, 1)):
        if isinstance(lu, bool) or not isinstance(lu, (int, float)) or not 0 < lu < haut:
            raise ValueError("signaux_absorption : %s doit être un nombre de ]0, %s[ (lu %r)" % (nom, haut, lu))
    if echeances != "mensuelles":
        raise ValueError("signaux_absorption : echeances doit valoir « mensuelles » (lu %r)" % (echeances,))


def _nombre(b, cle, valeur):
    """Rend un nombre d'une séance, ou refuse ce qui n'en est pas un.

    ① RÔLE — Lire une clôture ou un volume sans laisser passer un nombre faux.
    ② CONTEXTE D'APPEL — `signaux_absorption`, pour sa valeur ; `_variations_du_marche`, pour les autres.
    ③ ENTRÉE — `b` : une séance · `cle` : « close » ou « volume » · `valeur` : le nom de la valeur, pour le message.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : un nombre fini, ≥ 0 ; zéro veut dire « ce jour-là, il manque ».
      [rend: 1]
    ⑥ TRAITEMENT — convertir, puis exiger fini et ≥ 0.
    ⑦ UNITÉ — Euros ou titres.
    ⑧ POURQUOI — Un volume nul est le cas réel d'une suspension : la déclaration demande « pas de signal », pas un arrêt.
      Un texte ou un NaN est un fichier abîmé : on s'arrête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    try:
        x = float(b[cle])
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("signaux_absorption : %s illisible de %s le %s (%s: %s)"
                         % (cle, valeur, b.get("date"), type(e).__name__, e))
    if not math.isfinite(x) or x < 0:
        raise ValueError("signaux_absorption : %s inutilisable de %s le %s (lu %r)" % (cle, valeur, b.get("date"), x))
    return x


def _dimanche_de_paques(annee):
    """Rend la date de Pâques d'une année.

    ① RÔLE — Dire quel 3e vendredi est le Vendredi saint, sans lire un seul cours.
    ② CONTEXTE D'APPEL — `est_une_echeance_mensuelle`.
    ③ ENTRÉE — `annee` : un entier.
    ④ CONDITIONS D'ENTRÉE — Calendrier grégorien (après 1582).
    ⑤ SORTIE — UNE valeur : une date. Exemples : 2008 → 23-03-2008 ; 2014 → 20-04-2014.
      [rend: 1]
    ⑥ TRAITEMENT — L'algorithme publié de Meeus, Jones et Butcher.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Aucun programme du dépôt ne calcule Pâques (cherché le 24-12-2026), et la liste d'Euronext du dépôt
      (donnees/CALENDRIER_EURONEXT.csv) ne couvre que 2026.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    a, b, c = annee % 19, annee // 100, annee % 100
    d, e = divmod(b, 4)
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    m = (32 + 2 * e + 2 * i - h - k) % 7
    n = (a + 11 * h + 22 * m) // 451
    mois, jour = divmod(h + m - 7 * n + 114, 31)
    return datetime.date(annee, mois, jour + 1)


def est_une_echeance_mensuelle(jour):
    """Dit si un jour est l'échéance mensuelle des contrats : le 3e vendredi, ou le jeudi si ce vendredi est férié.

    ① RÔLE — La condition 5, écrite une seule fois.
    ② CONTEXTE D'APPEL — `signaux_absorption` ; l'épreuve du module.
    ③ ENTRÉE — `jour` : AAAA-MM-JJ.
    ④ CONDITIONS D'ENTRÉE — Une date qui existe.
    ⑤ SORTIE — UNE valeur : vrai ou faux. Exemples : 2005-04-15 → vrai ; 2008-03-20 → vrai (le 21 est le Vendredi
      saint) ; 2008-03-21 → faux (fermé).
      [rend: 1]
    ⑥ TRAITEMENT — ① le vendredi qui tombe du 15 au 21 du mois · ② s'il est deux jours avant Pâques, reculer d'un jour ·
      ③ comparer.
    ⑦ UNITÉ — Des jours.
    ⑧ POURQUOI — Voir l'en-tête, ⑧ « LE VENDREDI FERMÉ SE CALCULE ».
    ⑨ CE QUI CLOCHE — Voir l'en-tête, ⑨ ①.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (date impossible).
      [sort: non]
    """
    d = datetime.date.fromisoformat(jour)
    quinze = d.replace(day=15)
    vendredi = quinze + datetime.timedelta((4 - quinze.weekday()) % 7)
    if vendredi + datetime.timedelta(2) == _dimanche_de_paques(d.year):
        vendredi -= datetime.timedelta(1)
    return d == vendredi


def _marche_du_jour(marche, jour, memoire):
    """Rend ce que le marché montre un soir donné : ses dernières séances, et la variation médiane du jour.

    ① RÔLE — Donner la médiane de la condition 4, et le calendrier qui révèle une séance manquante.
    ② CONTEXTE D'APPEL — `signaux_absorption`, une fois par jour candidat (gardé par `marche.une_fois`).
    ③ ENTRÉE — `marche` : `MarcheVuParUneValeur` · `jour` : la séance décidée · `memoire` : combien de séances rendre.
    ④ CONDITIONS D'ENTRÉE — `memoire` ≥ 2.
    ⑤ SORTIE — TROIS valeurs : les `memoire` dernières dates du marché (moins au début du fichier) ; la médiane, ou None
      si aucune variation ne se calcule ; l'ensemble des valeurs de l'indice qui ont un cours ce jour-là.
      [rend: 3]
    ⑥ TRAITEMENT — ① les séances des membres du CAC 40 jusqu'à `jour` · ② la réunion de leurs dates · ③ la variation de
      chaque membre qui a un cours ce jour ET à la séance d'avant du marché · ④ la médiane.
    ⑦ UNITÉ — Fraction.
    ⑧ POURQUOI — Une action sans cours la veille n'a pas de variation du jour : la calculer sur sa dernière clôture connue
      mettrait plusieurs jours dans un seul. L'action jugée et les banques comptent dans la médiane : c'est le marché.
    ⑨ CE QUI CLOCHE — Une séance où AUCUN membre n'a de cours ne se verrait pas (aucune du 03-01-2000 au 12-10-2018 :
      épreuve E3).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError sur une clôture illisible.
      [sort: non]
    """
    membres = marche.membres(jour, memoire)
    dates = sorted({b["date"] for s in membres.values() for b in s})[-memoire:]
    variations = []
    for v, s in membres.items():
        if len(dates) > 1 and len(s) > 1 and s[-2]["date"] == dates[-2]:
            avant, apres = _nombre(s[-2], "close", v), _nombre(s[-1], "close", v)
            if avant and apres:
                variations.append(apres / avant - 1)
    return dates, statistics.median(variations) if variations else None, frozenset(membres)


def signaux_absorption(ohlcv, marche, baisse, volume, moyenne_volume, variation_max, echeances):
    """Rend les séances où un gros volume n'arrive plus à faire baisser l'action.

    ① RÔLE — Décider les achats de l'idée C-209.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche`, une fois par morceau
      de série de chaque valeur ; l'épreuve du module ; l'épreuve d'arrivée des signaux.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur` (attribut `valeur`, fonctions
      `membres(jour, seances)` et `une_fois(cle, calcul)`) · les cinq réglages de la fiche : `baisse`, `volume`,
      `moyenne_volume`, `variation_max`, `echeances`.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "variation": celle du jour, "mediane": celle du marché,
      "volume_relatif": volume ÷ moyenne}, vide si aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler les réglages et chaque séance · ② une valeur de R-204 : liste vide · ③ pour chaque séance
      qui a assez de passé, dans l'ordre : aucun volume ni clôture nul, conditions 1, 2, 3 et 5, puis, par `marche` :
      l'action est dans l'indice ce jour, ses dernières dates sont celles du marché, condition 4.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Voir l'en-tête. Le marché n'est interrogé qu'en dernier : c'est la lecture la plus longue. Le jour
      demandé est toujours la séance décidée, jamais une autre.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Le marché du jour est gardé dans la vue, le temps d'une fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(baisse, volume, moyenne_volume, variation_max, echeances)
    if marche is None:
        raise ValueError("signaux_absorption : les cours des autres valeurs manquent (marche vaut None) ; la fiche doit "
                         "demander « cours de toutes les valeurs »")
    dates, c, w = [], [], []
    for k, b in enumerate(ohlcv):
        d = b.get("date")
        if not isinstance(d, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            raise ValueError("signaux_absorption : la séance de rang %d n'a pas de date AAAA-MM-JJ (lu %r)" % (k, d))
        if dates and not d > dates[-1]:
            raise ValueError("signaux_absorption : dates non strictement croissantes au rang %d (%s après %s)"
                             % (k, d, dates[-1]))
        dates.append(d)
        c.append(_nombre(b, "close", marche.valeur))
        w.append(_nombre(b, "volume", marche.valeur))
    if marche.valeur in EXCLUES_PAR_R204:
        return []
    memoire = memoire_signaux_absorption(baisse, volume, moyenne_volume, variation_max, echeances)
    out = []
    for i in range(memoire - 1, len(dates)):
        if not c[i] or not c[i - baisse] or c[i] >= c[i - baisse] * (1 - TOLERANCE):
            continue
        avant = w[i - moyenne_volume:i]
        seuil = volume * sum(avant) / moyenne_volume
        if not w[i] or not all(avant) or w[i] < seuil * (1 - TOLERANCE):
            continue
        if not all(c[i - baisse:i]):
            continue
        variation = c[i] / c[i - 1] - 1
        if abs(variation) >= variation_max - TOLERANCE or est_une_echeance_mensuelle(dates[i]):
            continue
        seances, mediane, membres = marche.une_fois(("absorption", dates[i], memoire),
                                                    lambda: _marche_du_jour(marche, dates[i], memoire))
        if marche.valeur not in membres or dates[i - memoire + 1:i + 1] != seances:
            continue
        if variation > mediane + TOLERANCE:
            out.append({"i": i, "variation": variation, "mediane": mediane, "volume_relatif": w[i] * volume / seuil})
    return out


def memoire_signaux_absorption(baisse, volume, moyenne_volume, variation_max, echeances):
    """Rend le nombre de séances, jour décidé compris, que la décision lit.

    ① RÔLE — Déclarer la mémoire du signal, pour l'épreuve d'arrivée des signaux (décision de Jean-Luc du 06-11-2026 à
      19h41), et borner la lecture du passé dans `signaux_absorption`.
    ② CONTEXTE D'APPEL — `signaux_absorption` ; `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — Les cinq réglages de la fiche : `baisse`, `volume`, `moyenne_volume`, `variation_max`, `echeances`.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur : un entier. Aux réglages de la fiche : 21, le jour et les 20 séances d'avant.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler, puis rendre le plus grand de `baisse` et `moyenne_volume`, plus un.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Une seule écriture : la fonction qui déclare est celle dont le signal se sert, elles ne peuvent pas
      diverger (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(baisse, volume, moyenne_volume, variation_max, echeances)
    return max(baisse, moyenne_volume) + 1
