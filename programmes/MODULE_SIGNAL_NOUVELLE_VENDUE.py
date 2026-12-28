#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_NOUVELLE_VENDUE.py — Jeu 24-12-2026 (Paris)
EN ESSAI · module de signal · Rôle : le signal d'achat de l'idée C-256 du catalogue, « la bonne nouvelle vendue trop tôt » : une action bondit sur une nouvelle, ceux qui gagnaient déjà encaissent, le cours recule un peu puis repart.
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

ÉTAT AU 24-12-2026 : PRÉPARÉ, NON JOUÉ. Aucun gain n'a été calculé ni regardé pour cette idée. La fiche n'est PAS au
registre des stratégies : Jean-Luc n'a donné son accord pour aucun test (BACKLOG A-1647 ⑦).

COMMENT UNE FICHE LE NOMME (A-542, 30-10-2026) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_NOUVELLE_VENDUE.py
    fonction_signal   = signaux_nouvelle_vendue
    reglages_signal   = {"periode": 252, "ecarts": 2, "volume": 2, "moyenne_volume": 20, "attente": 20, "banques": 1, "seances_minimum": 240, "volumes_minimum": 19, "avis_seances_apres": 1}
    donnees_demandees = cours + cours de toutes les valeurs + avis des banques

① RÔLE — Signaler le soir où le cours repart, quand les six conditions de la déclaration du 24-12-2026 (version 3, 03h37,
  écrite avant tout calcul de gain) sont vraies. S est la séance du saut.
    1. la veille de S, les porteurs gagnent : clôture(S−1) > prix moyen payé, somme(clôture × volume) ÷ somme(volume) sur
       les `periode` séances d'avant S ;
    2. le saut dépasse le marché : variation(S) − médiane du CAC 40(S) > `ecarts` × écart-type de cet écart sur les
       `periode` − 1 variations d'avant S ;
    3. volume(S) ≥ `volume` × la moyenne des `moyenne_volume` séances d'avant ;
    4. `banques` banque(s) au moins en parlent : avis publié du jour S à la séance S + `avis_seances_apres`, et connu au
       soir du signal ;
    5. le cours recule sans tout perdre : une clôture en baisse et sous celle de S, toutes au-dessus de celle de S−1 ;
    6. première clôture au-dessus de la veille après ce recul : c'est le soir du signal, `attente` séances après S au plus.
  L'achat est à l'ouverture du lendemain ; c'est le juge qui le fait (R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; appelé par `jouer` du juge,
  une fois par morceau de série de chaque valeur. Épreuves : tests/EPREUVES_DES_SIGNAUX_DES_AVIS_Jeu_24-12-2026.py.
③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : un `MarcheVuParUneValeur` du juge (cours des autres valeurs, et
  avis soir par soir) · neuf réglages lus dans la fiche, sans valeur par défaut.
④ CONDITIONS D'ENTRÉE — `periode`, `moyenne_volume`, `attente`, `banques`, `seances_minimum`, `volumes_minimum` entiers ≥ 1,
  `periode` ≥ 3 ; `avis_seances_apres` entier ≥ 0 ; `ecarts` et `volume` nombres > 0 ; `seances_minimum` ≤ `periode` ;
  `volumes_minimum` ≤ `moyenne_volume` ≤ `periode`. Tout manquement LÈVE ValueError.
⑤ SORTIE — Le module expose `signaux_nouvelle_vendue` et `memoire_signaux_nouvelle_vendue`. [rend: 2]
⑥ TRAITEMENT — Voir les fonctions.
⑦ UNITÉ — Séances du marché ; variations en fractions.
⑧ POURQUOI —
  L'IDÉE. Les porteurs qui gagnaient vendent la bonne nouvelle pour encaisser. Quand ils ont fini, la nouvelle est toujours
  là. Celui qui perd est le porteur pressé.
  LES CHIFFRES 2 (écarts-types), 2 (volume), 20 (attente), 240 et 19 sont des CHOIX faits au vu du nombre d'achats, jamais
  d'un gain ; 252 (un an) vient de l'idée ; l'avis d'une banque est exigé par l'expert.
  LE PASSÉ SE LIT DANS LA VUE DU MARCHÉ, PAS DANS LA SÉRIE REÇUE. Le juge coupe la série d'une valeur à chaque séance
  absente : après un seul cours manquant, l'action serait écartée un an. La déclaration admet au contraire 12 séances
  absentes sur 252 (« la version 1 écartait une action pendant un an pour un seul cours absent »). `marche.membres(S, …)`
  rend le passé de l'action elle-même, jusqu'à S et jamais après.
  LE CALENDRIER EST CELUI DU MARCHÉ : les 252 séances se comptent sur les jours où une action de l'indice a un cours ; une
  séance absente de l'action se voit donc, au lieu d'être sautée en silence.
  PENDANT L'ATTENTE, UN COURS QUI MANQUE FAIT ABANDONNER : le juge coupe la série à cet endroit, l'attente s'arrête avec elle.
  DEUX SAUTS QUI MÈNENT AU MÊME SOIR : la déclaration dit « le dernier compte ». Le cas ne peut pas arriver. Un second saut
  pendant l'attente du premier est soit en hausse, et c'est déjà la reprise du premier ; soit pas en hausse, et il lui
  faudrait ensuite rester au-dessus de sa veille sans jamais dépasser son propre cours, plus bas qu'elle : abandon.
  LES BANQUES : BNP Paribas, Société Générale, Crédit Agricole et AXA sont exclues (R-204). Le juge ne les écarte pas ; leur
  liste vient de la LOI et non de la fiche. Elles comptent dans la médiane : c'est le marché. NATIXIS RESTE ICI (1 achat
  sur 110), à trancher par Jean-Luc : R-204 ne la nomme pas.
⑨ CE QUI CLOCHE — ① L'avis dit qu'il y a une nouvelle, pas qu'elle est bonne. ② Sans heure, un avis daté du jour S a pu
  paraître avant le saut et le causer. ③ Le prix moyen payé est une estimation. ④ La table des avis s'arrête en octobre
  2026 : le signal ne sait pas vivre en direct. ⑤ La lecture de R-207 est à confirmer par Jean-Luc (A-1647). ⑥ Le juge
  vérifie l'appartenance à l'indice au jour de l'achat ; ici elle l'est au jour du saut.
⑩ EFFET — Aucun : bibliothèque standard seule ; n'ouvre aucun fichier.
⑪ TERMINAISON — Rend la main. [sort: non]
"""
import math
import statistics

# Les quatre valeurs de R-204, sous la clé que le juge donne à chaque valeur ; l'épreuve les confronte à la ligne du REGISTRE.
EXCLUES_PAR_R204 = frozenset({"BNP_PARIBAS", "SOCIETE_GENERALE", "CREDIT_AGRICOLE_SA", "AXA"})


def _controler_reglages(periode, ecarts, volume, moyenne_volume, attente, banques, seances_minimum, volumes_minimum,
                        avis_seances_apres):
    """Refuse des réglages mal formés.

    ① RÔLE — La seule écriture du contrôle des réglages.
    ② CONTEXTE D'APPEL — `signaux_nouvelle_vendue`, `memoire_signaux_nouvelle_vendue`.
    ③ ENTRÉE — `periode`, `ecarts`, `volume`, `moyenne_volume`, `attente`, `banques`, `seances_minimum`,
      `volumes_minimum`, `avis_seances_apres` : les réglages de la fiche.
    ④ CONDITIONS D'ENTRÉE — Aucune : c'est elle qui les vérifie.
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — voir ④ de l'en-tête ; un booléen est refusé partout.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Une valeur mal tapée doit arrêter le jeu, pas être devinée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    for nom, lu, bas in (("periode", periode, 3), ("moyenne_volume", moyenne_volume, 1), ("attente", attente, 1),
                         ("banques", banques, 1), ("seances_minimum", seances_minimum, 1),
                         ("volumes_minimum", volumes_minimum, 1), ("avis_seances_apres", avis_seances_apres, 0)):
        if isinstance(lu, bool) or not isinstance(lu, int) or lu < bas:
            raise ValueError("signaux_nouvelle_vendue : %s doit être un entier d'au moins %d (lu %r)" % (nom, bas, lu))
    for nom, lu in (("ecarts", ecarts), ("volume", volume)):
        if isinstance(lu, bool) or not isinstance(lu, (int, float)) or not 0 < lu < math.inf:
            raise ValueError("signaux_nouvelle_vendue : %s doit être un nombre positif (lu %r)" % (nom, lu))
    if seances_minimum > periode or not volumes_minimum <= moyenne_volume <= periode:
        raise ValueError("signaux_nouvelle_vendue : il faut seances_minimum ≤ periode et volumes_minimum ≤ moyenne_volume ≤ "
                         "periode (lu %r, %r, %r, %r)" % (seances_minimum, periode, volumes_minimum, moyenne_volume))


def _nombre(b, cle, valeur):
    """Rend un nombre d'une séance ; zéro veut dire « ce jour-là, il manque ».

    ① RÔLE — Lire une clôture ou un volume sans laisser passer un nombre faux.
    ② CONTEXTE D'APPEL — `signaux_nouvelle_vendue`, `_marche_du_jour`, `_saut`.
    ③ ENTRÉE — `b` : une séance · `cle` : « close » ou « volume » · `valeur` : pour le message.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : un nombre fini, ≥ 0.
      [rend: 1]
    ⑥ TRAITEMENT — convertir, puis exiger fini et ≥ 0.
    ⑦ UNITÉ — Euros ou titres.
    ⑧ POURQUOI — Un volume nul est une suspension, un cas réel ; un texte ou un NaN est un fichier abîmé : on s'arrête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    try:
        x = float(b[cle])
    except (KeyError, TypeError, ValueError) as e:
        raise ValueError("signaux_nouvelle_vendue : %s illisible de %s le %s (%s)" % (cle, valeur, b.get("date"), e))
    if not math.isfinite(x) or x < 0:
        raise ValueError("signaux_nouvelle_vendue : %s inutilisable de %s le %s (lu %r)" % (cle, valeur, b.get("date"), x))
    return x


def _marche_du_jour(marche, jour):
    """Rend la séance d'avant du marché, et la variation médiane du CAC 40 un jour donné.

    ① RÔLE — Donner le marché de la condition 2, et le calendrier.
    ② CONTEXTE D'APPEL — `_dernieres_seances`, par `marche.une_fois` : une fois par jour et par fiche.
    ③ ENTRÉE — `marche` · `jour` : AAAA-MM-JJ, jamais après le soir décidé.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la date de la séance d'avant, ou None au début du fichier ; la médiane, 0 si aucune variation
      ne se calcule.
      [rend: 2]
    ⑥ TRAITEMENT — les membres de l'indice CE jour-là ; variation de ceux qui ont un cours ce jour et à la séance d'avant.
    ⑦ UNITÉ — Fraction.
    ⑧ POURQUOI — Les membres du jour, jamais ceux d'aujourd'hui. Une action sans cours la veille n'a pas de variation du jour.
    ⑨ CE QUI CLOCHE — Une séance où aucun membre n'a de cours ne se verrait pas (aucune jusqu'au 12-10-2018 : épreuve E3).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    membres = marche.membres(jour, 2)
    veille = max((s[-2]["date"] for s in membres.values() if len(s) > 1), default=None)
    variations = []
    for v, s in membres.items():
        if len(s) > 1 and s[-2]["date"] == veille:
            avant, apres = _nombre(s[-2], "close", v), _nombre(s[-1], "close", v)
            if avant and apres:
                variations.append(apres / avant - 1)
    return veille, statistics.median(variations) if variations else 0


def _dernieres_seances(marche, jour, combien):
    """Rend les `combien` séances du marché d'avant un jour, la plus récente d'abord, et la médiane de chaque jour.

    ① RÔLE — Le calendrier du marché, tel qu'on le connaît ce soir-là.
    ② CONTEXTE D'APPEL — `_saut`.
    ③ ENTRÉE — `marche` · `jour` · `combien`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des dates (plus courte au début du fichier) ; {date : médiane}, `jour` compris.
      [rend: 2]
    ⑥ TRAITEMENT — remonter de veille en veille ; chaque jour n'est calculé qu'une fois par fiche.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Compter les lignes de l'action ferait passer une séance absente pour une séance.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Garde les jours dans la vue.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    dates, medianes, d = [], {}, jour
    while True:
        veille, medianes[d] = marche.une_fois(("nouvelle_vendue", d), lambda: _marche_du_jour(marche, d))
        if veille is None or len(dates) == combien:
            return dates, medianes
        dates.append(veille)
        d = veille


def _saut(marche, jour, periode, ecarts, volume, moyenne_volume, seances_minimum, volumes_minimum):
    """Dit si une séance est un saut, et si les porteurs gagnaient la veille.

    ① RÔLE — Les conditions 1, 2 et 3.
    ② CONTEXTE D'APPEL — `signaux_nouvelle_vendue`, le soir de la reprise.
    ③ ENTRÉE — `marche` · `jour` · six réglages de la fiche : `periode`, `ecarts`, `volume`, `moyenne_volume`,
      `seances_minimum`, `volumes_minimum`.
    ④ CONDITIONS D'ENTRÉE — `jour` n'est pas après le soir décidé.
    ⑤ SORTIE — UNE valeur : None, pas de saut ; vrai, saut et porteurs gagnants ; faux, saut et porteurs perdants.
      [rend: 1]
    ⑥ TRAITEMENT — ① le passé de l'action par la vue, rangé par date · ② l'écart au marché ce jour, et le volume, sur
      `moyenne_volume` séances ; la plupart des jours s'arrêtent là · ③ les `periode` séances du marché d'avant, assez de
      séances complètes · ④ l'écart-type, somme divisée par le nombre · ⑤ le prix moyen payé.
    ⑦ UNITÉ — Fractions, euros, titres.
    ⑧ POURQUOI — Faux se distingue de None pour qui voudrait compter le témoin « porteurs perdants » de la déclaration.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    sienne = marche.membres(jour, periode + 1).get(marche.valeur)
    if sienne is None:                                          # hors de l'indice le jour du saut
        return None
    c = {b["date"]: _nombre(b, "close", marche.valeur) for b in sienne}
    w = {b["date"]: _nombre(b, "volume", marche.valeur) for b in sienne}
    avant, medianes = _dernieres_seances(marche, jour, moyenne_volume)
    if not avant or not c[jour] or not c.get(avant[0]) or not w[jour]:
        return None
    exces = c[jour] / c[avant[0]] - 1 - medianes[jour]
    volumes = [w[d] for d in avant if w.get(d)]
    if exces <= 0 or len(volumes) < volumes_minimum or w[jour] < volume * statistics.mean(volumes):
        return None
    avant, medianes = _dernieres_seances(marche, jour, periode)
    if len(avant) < periode:
        return None
    pleines = [d for d in avant if c.get(d) and w.get(d)]
    ecart = [c[d] / c[veille] - 1 - medianes[d] for d, veille in zip(avant, avant[1:]) if c.get(d) and c.get(veille)]
    if len(pleines) < seances_minimum or not ecart or exces <= ecarts * statistics.pstdev(ecart):
        return None
    return c[avant[0]] > sum(c[d] * w[d] for d in pleines) / sum(w[d] for d in pleines)


def signaux_nouvelle_vendue(ohlcv, marche, periode, ecarts, volume, moyenne_volume, attente, banques, seances_minimum,
                            volumes_minimum, avis_seances_apres):
    """Rend les séances où une action repart après avoir reculé d'un bond dû à une nouvelle.

    ① RÔLE — Décider les achats de l'idée C-256.
    ② CONTEXTE D'APPEL — `jouer` du juge, à travers le `SignalNomme` rendu par `signal_de_la_fiche` ; les épreuves.
    ③ ENTRÉE — `ohlcv` : les séances d'UNE valeur · `marche` : `MarcheVuParUneValeur`, horloge ouverte sur cette série · les
      neuf réglages de la fiche : `periode`, `ecarts`, `volume`, `moyenne_volume`, `attente`, `banques`, `seances_minimum`,
      `volumes_minimum`, `avis_seances_apres`.
    ④ CONDITIONS D'ENTRÉE — Celles de l'en-tête ; `marche` n'est pas None.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang, "saut": date de S, "banques": celles qui ont parlé}, vide si aucune.
      [rend: 1]
    ⑥ TRAITEMENT — ① contrôler ; une valeur de R-204 : liste vide · ② chaque soir, suivre les gros volumes qui
      attendent : abandonner si le cours revient à celui de S−1, s'il dépasse celui de S avant tout recul, ou après
      `attente` séances ; noter le recul · ③ à la reprise, voir si assez de banques ont
      parlé, d'après les avis connus CE soir-là, puis si c'était un saut et si ses porteurs gagnaient (`_saut`) ; signaler ·
      ④ si ce soir est lui-même un gros volume, il attend à son tour.
    ⑦ UNITÉ — `i` : rang dans la série reçue.
    ⑧ POURQUOI — Le volume est essayé d'abord sur la série reçue : si le jour ne vaut pas `volume` fois la somme des séances
      présentes divisée par leur nombre maximal, il ne vaut pas non plus la vraie moyenne. Ce raccourci évite de lire un an
      de marché pour chaque séance, il n'écarte aucun saut. Pour la même raison, `_saut` n'est calculé qu'à la reprise, après les avis : il
      ne lit que le passé de S, sa réponse est la même que le soir de S.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Avance l'horloge du marché.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, ecarts, volume, moyenne_volume, attente, banques, seances_minimum, volumes_minimum,
                        avis_seances_apres)
    if marche is None:
        raise ValueError("signaux_nouvelle_vendue : les cours des autres valeurs et les avis manquent (marche vaut None)")
    if marche.valeur in EXCLUES_PAR_R204:
        return []
    c = [_nombre(b, "close", marche.valeur) for b in ohlcv]
    w = [_nombre(b, "volume", marche.valeur) for b in ohlcv]
    en_attente = []                                             # [rang de S, a déjà reculé]
    for i in marche.soirs():
        reprise, suite = None, []
        for s in en_attente:
            n, recul = s
            if i - n > attente or c[i] <= c[n - 1] or (c[i] > c[n] and not recul):
                continue
            if c[i] < c[i - 1] and c[i] < c[n]:
                s[1] = True
            elif recul and c[i] > c[i - 1]:                     # sans recul, une hausse a déjà fait abandonner
                reprise = n
                continue
            suite.append(s)
        en_attente = suite
        if reprise is not None:
            saut, fin = ohlcv[reprise]["date"], ohlcv[min(reprise + avis_seances_apres, i)]["date"]
            ont_parle = {a["banque"] for a in marche.avis(saut) if saut <= a["date_publication"] <= fin}
            if len(ont_parle) >= banques and _saut(marche, saut, periode, ecarts, volume, moyenne_volume, seances_minimum,
                                                   volumes_minimum):
                marche.signaler(saut=saut, banques=sorted(ont_parle))
        if i and w[i] * moyenne_volume >= volume * sum(w[max(0, i - moyenne_volume + 1):i]):
            en_attente.append([i, False])
    return marche.signaux


def memoire_signaux_nouvelle_vendue(periode, ecarts, volume, moyenne_volume, attente, banques, seances_minimum,
                                    volumes_minimum, avis_seances_apres):
    """Rend le nombre de séances, jour décidé compris, que la décision lit.

    ① RÔLE — Déclarer la mémoire du signal, pour l'épreuve d'arrivée des signaux (décision de Jean-Luc du 06-11-2026 à 19h41).
    ② CONTEXTE D'APPEL — `memoire_declaree` de cette épreuve, qui la trouve par son nom.
    ③ ENTRÉE — Les neuf réglages de la fiche : `periode`, `ecarts`, `volume`, `moyenne_volume`, `attente`, `banques`,
      `seances_minimum`, `volumes_minimum`, `avis_seances_apres`.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler_reglages`.
    ⑤ SORTIE — UNE valeur. Aux réglages de la fiche : 273 = 252 séances, le saut, 20 séances d'attente.
      [rend: 1]
    ⑥ TRAITEMENT — contrôler ; `periode` + 1 + `attente`.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Le passé d'avant le saut se lit dans la vue du marché, qui s'arrête au soir décidé ; il est compté ici.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    _controler_reglages(periode, ecarts, volume, moyenne_volume, attente, banques, seances_minimum, volumes_minimum,
                        avis_seances_apres)
    return periode + 1 + attente
