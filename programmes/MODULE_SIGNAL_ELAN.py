#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE_SIGNAL_ELAN.py — Ven 01-01-2027 (Paris)
EN ESSAI · module de signal · Rôle : quatre signaux d'achat « élan » : C-42 (TSI positif et achats qui dominent), C-43 (MACD qui accélère et flux d'argent fort), C-48 (tendance forte, ADX), C-51 (le MACD redevient positif).
Quand l'appeler : jamais directement ; une fiche du registre des stratégies le nomme, et le juge le joue.

SIMULATION UNIQUEMENT : ce module dit quelles séances déclencheraient un achat simulé. Aucun ordre réel.

COMMENT UNE FICHE LE NOMME (A-542) — quatre colonnes de `donnees/cac40_strategies.csv` :
    module_signal     = programmes/MODULE_SIGNAL_ELAN.py
    fonction_signal   = signaux_macd
    reglages_signal   = {"rapide": 12, "lente": 26, "signal": 9, "chauffe": 250, "presence": 0.95, "exclues": ["AXA", "BNP_PARIBAS", "CREDIT_AGRICOLE_SA", "SOCIETE_GENERALE"]}
    donnees_demandees = cours + cours de toutes les valeurs
Ce réglage est celui de C-51. Les trois autres fonctions : `signaux_tsi_accumulation` (C-42), `signaux_macd_flux` (C-43),
`signaux_adx_hausse` (C-48) ; leurs réglages sont à leur fiche et dans l'épreuve du module.

① RÔLE — Dire quatre règles sur les mêmes calculs d'élan. Achat à l'ouverture du lendemain (c'est le juge qui le fait, R-601).
② CONTEXTE D'APPEL — Chargé par `signal_de_la_fiche` de `programmes/JUGE_DES_STRATEGIES.py` ; la fonction nommée par la fiche est
  appelée par `jouer`, une fois par morceau de série de chaque action.
③ ENTRÉE — Voir les fonctions. ④ CONDITIONS D'ENTRÉE — `MODULE_SIGNAL_FENETRES.py` et le module de C5-ETENDU-10 sont à côté.
⑤ SORTIE — Le module expose les quatre fonctions de signal, leurs quatre mémoires, et `moyenne_exponentielle`, `macd`, `tsi`, `adx`.
  [rend: 12]
⑥ TRAITEMENT — Chaque calcul part du premier cours connu de l'action et avance séance par séance ; les `chauffe` premières séances
  ne signalent rien.
⑦ UNITÉ — TSI de −100 à 100 ; ADX de 0 à 100 ; MACD en euros ; flux d'argent de −1 à 1 ; les durées en SÉANCES de la bourse.
⑧ POURQUOI — C-42 : « TSI(25,13) > 0 + variation accumulation/distribution sur 20 jours > +5 % + clôture au-dessus de la moyenne 200 »
  (ÉTUDE 10, E.1). C-43 : fiche MA200-S2, « MACD(12,26,9) histo > 0 croissant + CMF(14) > 0,2 + filtre MA200 ». Les
  filtres « Phase haussière, Résultats proches, Annonce macro » de ces deux anciennes fiches ne sont PAS joués ici. C-48 : fiche IND-010,
  « ADX(14) > 25 + close > close[-5] ». C-51 : fiche IND-002, « histogramme croise 0 vers le haut ». Formules : Blau (1995) pour le
  TSI, Appel pour le MACD, Wilder (1978) pour l'ADX ; l'ancien monolithe partait, pour ses moyennes, de la moyenne simple des
  premières valeurs (inventaire A-192), ici aussi.
  CHOIX DU CHAT. ① L'ACCUMULATION DE C-42 EST UNE ADAPTATION : la ligne accumulation/distribution est un cumul, et « +5 % en 20 jours »
  change avec le jour où le cumul a commencé (elle peut même être négative) ; aucun texte ne dit ce jour. À la place : les achats nets
  des 20 dernières séances dépassent 5 % du volume de ces 20 séances, c'est-à-dire CMF(20) > 0,05, la même somme rapportée au volume.
  ② Achat au PREMIER soir où la règle devient vraie pour C-42, C-43 et C-48 (`achat` = « passage ») : R-201, « le signal est un
  événement, pas un état » ; « etat » achèterait chaque soir. ③ `chauffe` 250 : après 250 séances, le départ ne pèse plus rien.
⑨ CE QUI CLOCHE — ① Le nombre d'achats n'est pas comparable à celui des anciennes fiches : autres années, autres actions, autre façon
  de compter. ② MA200-S2 a été recalée « pas robuste », et l'ADX « gagne par le nombre ». ③ Une séance absente est sautée par les
  moyennes exponentielles. ④ Tout le passé est recalculé à chaque appel : l'épreuve d'arrivée des signaux, qui appelle soir par soir,
  sera lente. ⑤ Six mois de signaux de C-48 sur Carrefour (juin à novembre
  2013) dépendent d'un cours faux, le plus bas du 05-06-2013 (365,30 €) ; aucune donnée n'est corrigée ici. ⑥ Le flux d'argent vient de `_c5e10_cmf` (R-708), une fonction au nom privé du module de C5.
⑩ EFFET — LIT et exécute MODULE_SIGNAL_FENETRES.py et le module de C5-ETENDU-10 au chargement ; n'écrit rien, pas de réseau.
⑪ TERMINAISON — Rend la main, ou lève au chargement si un module voisin manque. [sort: non]
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("fenetres_pour_elan", os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "MODULE_SIGNAL_FENETRES.py"))
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)
_C5 = F.charger_voisin("MODULE_C5_ETENDU_10_Sam_11-07-2026_19h32.py")


def moyenne_exponentielle(valeurs, periode):
    """Rend la moyenne exponentielle d'une liste.

    ① RÔLE — La brique du MACD et du TSI. ② CONTEXTE D'APPEL — `macd`, `tsi`. ③ ENTRÉE — `valeurs` : des nombres, None au début
    seulement · `periode`. ④ CONDITIONS D'ENTRÉE — `periode` ≥ 1. ⑤ SORTIE — UNE valeur : une liste de même longueur, None tant
    qu'il manque des valeurs. Exemple, periode 3 : 1, 2, 3, 5 → None, None, 2, 3,5. [rend: 1]
    ⑥ TRAITEMENT — Départ : moyenne simple des `periode` premières ; puis poids 2 ÷ (periode + 1) pour la nouvelle. ⑦ UNITÉ — Celle
    reçue. ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    vides = sum(1 for x in valeurs if x is None)
    lues = valeurs[vides:]
    if len(lues) < periode:
        return [None] * len(valeurs)
    m = sum(lues[:periode]) / periode
    rendu, poids = [None] * (vides + periode - 1) + [m], 2 / (periode + 1)
    for x in lues[periode:]:
        m = x * poids + m * (1 - poids)
        rendu.append(m)
    return rendu


def macd(clotures, rapide, lente, signal):
    """Rend l'histogramme du MACD.

    ① RÔLE — L'élan de C-43 et de C-51. ② CONTEXTE D'APPEL — `signaux_macd`, `signaux_macd_flux` ;
    MODULE_SIGNAL_INDICATEURS, qui l'importe (R-708). ③ ENTRÉE — `clotures` · `rapide`,
    `lente`, `signal` : les trois durées. ④ CONDITIONS D'ENTRÉE — `rapide` < `lente`. ⑤ SORTIE — UNE valeur : une liste de même
    longueur, None au début. [rend: 1]
    ⑥ TRAITEMENT — Écart entre les deux moyennes exponentielles, moins la moyenne exponentielle de cet écart. ⑦ UNITÉ — Euros.
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    ecart = [None if b is None else a - b for a, b in zip(moyenne_exponentielle(clotures, rapide),
                                                          moyenne_exponentielle(clotures, lente))]
    return [None if s is None else e - s for e, s in zip(ecart, moyenne_exponentielle(ecart, signal))]


def tsi(clotures, longue, courte):
    """Rend l'indice de force vraie (TSI) de Blau.

    ① RÔLE — L'élan de C-42. ② CONTEXTE D'APPEL — `signaux_tsi_accumulation`. ③ ENTRÉE — `clotures` · `longue`, `courte` : les deux
    lissages, dans cet ordre. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une liste de même longueur, None au début ou si le
    cours n'a pas bougé. [rend: 1]
    ⑥ TRAITEMENT — 100 × variations lissées deux fois ÷ leurs valeurs absolues lissées deux fois. ⑦ UNITÉ — De −100 à 100.
    ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    v = [None] + [b - a for a, b in zip(clotures, clotures[1:])]
    haut, bas = (moyenne_exponentielle(moyenne_exponentielle(l, longue), courte) for l in (v, [None] + [abs(x) for x in v[1:]]))
    return [100 * a / b if b else None for a, b in zip(haut, bas)][:len(clotures)]


def adx(hauts, bas, periode):
    """Rend la force de la tendance (ADX) de Wilder.

    ① RÔLE — La tendance de C-48. ② CONTEXTE D'APPEL — `signaux_adx_hausse`. ③ ENTRÉE — `hauts`, `bas` : même longueur ·
    `periode`. ④ CONDITIONS D'ENTRÉE — `periode` ≥ 1. ⑤ SORTIE — UNE valeur : une liste de même longueur, None au début. Exemple :
    un cours qui monte de 1 chaque jour sans jamais descendre → 100. [rend: 1]
    ⑥ TRAITEMENT — Chaque jour : le mouvement vers le haut ou vers le bas, le plus grand des deux seulement ; les deux
    lissés par Wilder (départ : moyenne des `periode` premiers ; puis (ancien × (periode − 1) + nouveau) ÷ periode) ; l'écart
    relatif des deux sens, en % ; lissé de la même façon. ⑦ UNITÉ — De 0 à 100. ⑧ POURQUOI — Wilder divise chaque sens par l'amplitude
    vraie ; dans l'écart relatif elle se simplifie, elle n'est donc pas calculée. ⑨ CE QUI CLOCHE — Aucun mouvement : 0. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    def lisser(l):
        """Le lissage de Wilder. ① RÔLE — une seule écriture. ② CONTEXTE D'APPEL — `adx`. ③ ENTRÉE — `l`. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : une liste plus courte de `periode` − 1. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        if len(l) < periode:
            return []
        r = [sum(l[:periode]) / periode]
        for x in l[periode:]:
            r.append((r[-1] * (periode - 1) + x) / periode)
        return r
    plus, moins = [], []
    for k in range(1, len(hauts)):
        h, b = hauts[k] - hauts[k - 1], bas[k - 1] - bas[k]
        plus.append(h if h > b and h > 0 else 0.0)
        moins.append(b if b > h and b > 0 else 0.0)
    fini = lisser([100 * abs(p - q) / (p + q) if p + q else 0.0 for p, q in zip(lisser(plus), lisser(moins))])
    return [None] * (len(hauts) - len(fini)) + fini


def _controler(qui, durees, nombres, chauffe, presence, exclues, achat="passage"):
    """Refuse des réglages mal formés.

    ① RÔLE — Le contrôle commun aux quatre signaux. ② CONTEXTE D'APPEL — Les quatre signaux et leurs mémoires. ③ ENTRÉE — `qui` : le
    nom du signal · `durees` : {nom : valeur} · `nombres` : {nom : (valeur, bas, haut)} · `chauffe`, `presence`, `exclues`, `achat`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — Aucune valeur. [rend: rien] ⑥ TRAITEMENT — Durées entières ≥ 1 ; `chauffe` ≥ leur somme ;
    `rapide` < `lente`. ⑦ UNITÉ — Séances. ⑧ POURQUOI — Une chauffe trop courte signalerait sur un calcul pas encore défini.
    ⑨ CE QUI CLOCHE — La moyenne longue n'entre pas dans la somme : elle a sa propre fenêtre. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    for nom, lu in durees.items():
        F.controler_entier(qui, nom, lu, 1)
    for nom, (lu, bas, haut) in nombres.items():
        F.controler_nombre(qui, nom, lu, bas, haut)
    F.controler_entier(qui, "chauffe", chauffe, sum(v for n, v in durees.items() if n != "tendance") + 1)
    if durees.get("rapide", 0) >= durees.get("lente", 1):
        raise ValueError("%s : rapide doit être plus courte que lente" % qui)
    F.controler_communs(qui, presence, exclues, achat)


def _au_dessus(serie, k, seances, tendance, presence):
    """Dit si la clôture est au-dessus de sa moyenne longue.

    ① RÔLE — Le filtre de C-42 et de C-43. ② CONTEXTE D'APPEL — Leurs états. ③ ENTRÉE — `serie`, `k`, `seances`, `tendance`,
    `presence` : voir MODULE_SIGNAL_FENETRES. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1]
    ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    m = F.moyenne(serie, k, seances, tendance, presence)
    return None if m is None else serie.close[k] > m


def _joindre(serie, k, seances, chauffe, presence, *conditions):
    """Réunit des conditions : None si l'une ne peut pas se dire, sinon vrai quand toutes le sont.

    ① RÔLE — La seule écriture du « et ». ② CONTEXTE D'APPEL — Les quatre états. ③ ENTRÉE — `serie`, `k`, `seances`, `chauffe`,
    `presence` · `conditions` : vrai, faux ou None. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1]
    ⑥ TRAITEMENT — D'abord la chauffe : assez de cours dans les `chauffe` dernières séances. ⑦ UNITÉ — —
    ⑧ POURQUOI — Un None pris pour « faux » ferait un faux passage le lendemain. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    if None in conditions or F.debut_de_fenetre(serie, k, seances, chauffe, presence) is None:
        return None
    return all(conditions)


def _possibles(siennes, serie=None, bornes=None):
    """Fabrique le raccourci de `parcourir` depuis les conditions que l'action tranche seule.

    ① RÔLE — Ne pas lire le marché un soir où la règle ne peut pas signaler. ② CONTEXTE D'APPEL — Les quatre signaux.
    ③ ENTRÉE — `siennes` : (rang) → les conditions lues sur ses seuls cours, celles mêmes de l'état, ou None · `serie`, `bornes` :
    si la règle exige en plus une clôture au-dessus d'un repère, (rang) → ses bornes. ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la fonction (rang) → (l'état peut être vrai, il peut être faux). [rend: 1]
    ⑥ TRAITEMENT — Une condition inconnue : ni l'un ni l'autre. Sinon vrai seulement si toutes le sont et si la clôture atteint la
    borne basse ; faux si l'une l'est, ou si la clôture ne dépasse pas la borne haute. ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir MODULE_SIGNAL_FENETRES, LA VITESSE ; les conditions ne sont écrites qu'une fois. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    def possibles(k):
        """Le raccourci au rang k. ① RÔLE — voir la fonction. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`. ④ CONDITIONS
        D'ENTRÉE — — ⑤ SORTIE — UNE valeur : deux booléens. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI
        CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        c = siennes(k)
        if c is None:
            return False, False
        if not all(c):
            return False, True
        if bornes is None:
            return True, False
        bas, haut = bornes(k)
        return serie.close[k] >= bas, serie.close[k] <= haut
    return possibles


def signaux_macd(ohlcv, marche, rapide, lente, signal, chauffe, presence, exclues):
    """Rend les soirs où l'histogramme du MACD redevient positif.

    ① RÔLE — Décider les achats de C-51. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv` : les séances
    d'UNE action · `marche` : la vue du juge · `rapide`, `lente`, `signal` : les durées du MACD · `chauffe`, `presence`, `exclues`.
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler`. ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. [rend: 1]
    ⑥ TRAITEMENT — L'état : histogramme > 0 ; achat au passage. ⑦ UNITÉ — Rang dans la série. ⑧ POURQUOI — Voir l'en-tête.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler("signaux_macd", {"rapide": rapide, "lente": lente, "signal": signal}, {}, chauffe, presence, exclues)
    serie = F.cours_connus("signaux_macd", ohlcv, marche, exclues, ("close",))
    h = macd(serie.close, rapide, lente, signal) if serie else []
    siennes = lambda k: None if h[k] is None else (h[k] > 0,)
    return F.parcourir(serie, chauffe, lambda k, s: _joindre(serie, k, s, chauffe, presence, *siennes(k) or (None,)),
                       "passage", possibles=_possibles(siennes))


def signaux_macd_flux(ohlcv, marche, rapide, lente, signal, flux, seuil_flux, tendance, achat, chauffe, presence, exclues):
    """Rend les soirs où le MACD accélère avec un flux d'argent fort, au-dessus de la moyenne longue.

    ① RÔLE — Décider les achats de C-43. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv`, `marche`,
    `rapide`, `lente`, `signal`, `chauffe`, `presence`, `exclues` : comme `signaux_macd` · `flux` : durée du flux d'argent ·
    `seuil_flux` : il doit le dépasser · `tendance` : la moyenne longue · `achat` : « passage » ou « etat ».
    ④ CONDITIONS D'ENTRÉE — Celles de `_controler`. ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. [rend: 1]
    ⑥ TRAITEMENT — L'état : histogramme > 0, plus haut que la séance d'avant, flux > seuil, clôture > moyenne. ⑦ UNITÉ — Rang.
    ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler("signaux_macd_flux", {"rapide": rapide, "lente": lente, "signal": signal, "flux": flux, "tendance": tendance},
               {"seuil_flux": (seuil_flux, -1, 1)}, chauffe, presence, exclues, achat)
    serie = F.cours_connus("signaux_macd_flux", ohlcv, marche, exclues, ("close", "high", "low", "volume"))
    h = macd(serie.close, rapide, lente, signal) if serie else []
    w = _Flux(serie, flux)
    # le flux n'est calculé que si le reste est vrai : une condition fausse rend déjà l'ensemble faux
    siennes = lambda k: None if k < max(1, flux - 1) or h[k - 1] is None else (
        h[k] > 0, h[k] > h[k - 1]) + ((w[k] > seuil_flux,) if h[k] > max(0, h[k - 1]) else ())

    def etat(k, seances):
        """La règle au rang k. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`, `seances`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        c = siennes(k)
        return None if c is None else _joindre(serie, k, seances, chauffe, presence, *c, _au_dessus(
            serie, k, seances, tendance, presence))
    return F.parcourir(serie, max(chauffe, tendance), etat, achat, possibles=_possibles(
        siennes, serie, F.bornes_de_moyenne(serie, tendance, presence)))


def signaux_tsi_accumulation(ohlcv, marche, longue, courte, flux, seuil_flux, tendance, achat, chauffe, presence, exclues):
    """Rend les soirs où l'élan est positif et où les achats dominent, au-dessus de la moyenne longue.

    ① RÔLE — Décider les achats de C-42. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv`, `marche`,
    `tendance`, `achat`, `chauffe`, `presence`, `exclues` : comme `signaux_macd_flux` · `longue`, `courte` : les lissages du TSI ·
    `flux`, `seuil_flux` : la durée et le seuil des achats nets rapportés au volume. ④ CONDITIONS D'ENTRÉE — Celles de `_controler`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. [rend: 1]
    ⑥ TRAITEMENT — L'état : TSI > 0, flux > seuil, clôture > moyenne. ⑦ UNITÉ — Rang. ⑧ POURQUOI — Voir l'en-tête, CHOIX ①.
    ⑨ CE QUI CLOCHE — Ce n'est pas mot pour mot la règle d'avril 2026. ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler("signaux_tsi_accumulation", {"longue": longue, "courte": courte, "flux": flux, "tendance": tendance},
               {"seuil_flux": (seuil_flux, -1, 1)}, chauffe, presence, exclues, achat)
    serie = F.cours_connus("signaux_tsi_accumulation", ohlcv, marche, exclues, ("close", "high", "low", "volume"))
    t = tsi(serie.close, longue, courte) if serie else []
    w = _Flux(serie, flux)
    siennes = lambda k: None if t[k] is None or k < flux - 1 else (t[k] > 0,) + ((w[k] > seuil_flux,) if t[k] > 0 else ())
    return F.parcourir(serie, max(chauffe, tendance), lambda k, s: None if siennes(k) is None else _joindre(
        serie, k, s, chauffe, presence, *siennes(k), _au_dessus(serie, k, s, tendance, presence)), achat, possibles=_possibles(
            siennes, serie, F.bornes_de_moyenne(serie, tendance, presence)))


def signaux_adx_hausse(ohlcv, marche, periode, seuil, recul, achat, chauffe, presence, exclues):
    """Rend les soirs où la tendance est forte et le cours plus haut qu'il y a quelques séances.

    ① RÔLE — Décider les achats de C-48. ② CONTEXTE D'APPEL — `jouer` du juge ; l'épreuve du module. ③ ENTRÉE — `ohlcv`, `marche`,
    `achat`, `chauffe`, `presence`, `exclues` : comme `signaux_macd_flux` · `periode` : celle de l'ADX · `seuil` : il doit le
    dépasser · `recul` : la clôture est comparée à celle d'il y a tant de séances. ④ CONDITIONS D'ENTRÉE — Celles de `_controler`.
    ⑤ SORTIE — UNE valeur : la liste des {"i": rang}. [rend: 1]
    ⑥ TRAITEMENT — L'état : ADX > seuil ET clôture > clôture d'il y a `recul` séances de bourse. ⑦ UNITÉ — Rang.
    ⑧ POURQUOI — Voir l'en-tête. ⑨ CE QUI CLOCHE — L'ADX ne dit pas le SENS de la tendance. Sans cours à la séance exacte d'il y a
    `recul` séances, la règle ne peut pas se dire. ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    _controler("signaux_adx_hausse", {"periode": periode, "recul": recul}, {"seuil": (seuil, 1, 99)}, chauffe, presence, exclues, achat)
    serie = F.cours_connus("signaux_adx_hausse", ohlcv, marche, exclues, ("close", "high", "low"))
    a = adx(serie.high, serie.low, periode) if serie else []

    def etat(k, seances):
        """La règle au rang k. ① RÔLE — l'état lu par `parcourir`. ② CONTEXTE D'APPEL — `parcourir`. ③ ENTRÉE — `k`, `seances`.
        ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : vrai, faux, ou None. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — —
        ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend. [sort: non]
        """
        q = F.rang_de_la_seance(serie, k, seances[-1 - recul]) if len(seances) > recul else None
        if q is None or a[k] is None:
            return None
        return _joindre(serie, k, seances, chauffe, presence, *siennes(k), serie.close[k] > serie.close[q])
    siennes = lambda k: None if a[k] is None else (a[k] > seuil,)
    suivis = F.sans_long_trou(serie) if serie else []

    def bornes(k):
        """Entre quoi tombe la clôture d'il y a `recul` séances. ① RÔLE — le raccourci. ② CONTEXTE D'APPEL — `_possibles`.
        ③ ENTRÉE — `k`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : des euros. [rend: 2] ⑥ TRAITEMENT — sans long trou, c'est
        l'un des `recul` cours d'avant. ⑦ UNITÉ — euros. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun. ⑪ TERMINAISON — rend.
        [sort: non]
        """
        if not k or suivis[k] < min(recul, k) + 1:
            return float("-inf"), float("inf")
        c = serie.close[max(0, k - recul):k]
        return min(c), max(c)
    return F.parcourir(serie, chauffe, etat, achat, possibles=_possibles(siennes, serie, bornes))


class _Flux:
    """Le flux d'argent de Chaikin d'une action, par la fonction de C5-ETENDU-10, calculé seulement aux soirs demandés.

    ① RÔLE — Importer le calcul, jamais le recopier (R-708). ② CONTEXTE D'APPEL — C-42 et C-43. ③ ENTRÉE — `serie` : voir
    `cours_connus`, ou None · `periode`. ④ CONDITIONS D'ENTRÉE — high, low, close et volume y sont déjà contrôlés.
    ⑤ SORTIE — L'objet ; `flux[k]` rend UNE valeur, ou None avant le `periode`-ième cours. [rend: 0]
    ⑥ TRAITEMENT — la fonction de C5 sur les `periode` cours qui finissent à k ; sa dernière valeur. ⑦ UNITÉ — De −1 à 1.
    ⑧ POURQUOI — Les nombres contrôlés sont repassés, car un volume peut être vide dans la série reçue. C5 refait chaque soir depuis
    ses `periode` derniers cours : le même calcul, le même résultat ; le faire pour vingt ans à chaque soir coupé prenait les trois
    quarts du temps de l'épreuve d'arrivée (DR-2, 02-01-2027). ⑨ CE QUI CLOCHE — Si aucun volume n'existe sur la fenêtre, C5 rend 0.
    ⑩ EFFET — Garde chaque valeur. ⑪ TERMINAISON — Rend la main. [sort: non]
    """

    def __init__(self, serie, periode):
        """Garde les deux. ① RÔLE — construire. ② CONTEXTE D'APPEL — C-42, C-43. ③ ENTRÉE — voir la classe. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — aucune. [rend: rien] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend. [sort: non]
        """
        self.serie, self.periode, self.faits = serie, periode, {}

    def __getitem__(self, k):
        """Le flux au rang k. ① RÔLE — voir la classe. ② CONTEXTE D'APPEL — les états. ③ ENTRÉE — `k` ≥ 0. ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur, ou None. [rend: 1] ⑥ TRAITEMENT — — ⑦ UNITÉ — — ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET —
        garde. ⑪ TERMINAISON — rend. [sort: non]
        """
        if k not in self.faits:
            s, d = self.serie, k + 1 - self.periode
            self.faits[k] = None if d < 0 else _C5._c5e10_cmf([{"high": h, "low": b, "close": c, "volume": w} for h, b, c, w in zip(
                s.high[d:k + 1], s.low[d:k + 1], s.close[d:k + 1], s.volume[d:k + 1])], self.periode)[-1]
        return self.faits[k]


def _memoire(f, **reglages):
    """Contrôle des réglages en jouant le signal sur une série vide, puis rend 1.

    ① RÔLE — La mémoire commune : une séance, le passé venant de la vue du marché. ② CONTEXTE D'APPEL — Les quatre mémoires.
    ③ ENTRÉE — `f` : la fonction de signal · `reglages` : les siens. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : 1. [rend: 1]
    ⑥ TRAITEMENT — Le contrôle des réglages vient avant celui du marché : une série vide le fait seul. ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — Comme MODULE_SIGNAL_RETOUR_MOYENNE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    import types
    f([], types.SimpleNamespace(valeur=""), **reglages)
    return 1


def memoire_signaux_macd(rapide, lente, signal, chauffe, presence, exclues):
    """Rend la mémoire de `signaux_macd` sur la série de SON action : une séance.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom. ③ ENTRÉE
    — `rapide`, `lente`, `signal`, `chauffe`, `presence`, `exclues` : les réglages de la fiche. ④ CONDITIONS D'ENTRÉE — Bien
    formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — Voir `_memoire`. ⑦ UNITÉ — Séances. ⑧ POURQUOI — — ⑨ CE QUI
    CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    return _memoire(signaux_macd, rapide=rapide, lente=lente, signal=signal, chauffe=chauffe, presence=presence,
                    exclues=exclues)


def memoire_signaux_macd_flux(rapide, lente, signal, flux, seuil_flux, tendance, achat, chauffe, presence, exclues):
    """Rend la mémoire de `signaux_macd_flux` sur la série de SON action : une séance.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom. ③ ENTRÉE
    — `rapide`, `lente`, `signal`, `flux`, `seuil_flux`, `tendance`, `achat`, `chauffe`, `presence`, `exclues` : les réglages
    de la fiche. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — Voir `_memoire`. ⑦
    UNITÉ — Séances. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError.
    [sort: non]
    """
    return _memoire(signaux_macd_flux, rapide=rapide, lente=lente, signal=signal, flux=flux, seuil_flux=seuil_flux,
                    tendance=tendance, achat=achat, chauffe=chauffe, presence=presence, exclues=exclues)


def memoire_signaux_tsi_accumulation(longue, courte, flux, seuil_flux, tendance, achat, chauffe, presence, exclues):
    """Rend la mémoire de `signaux_tsi_accumulation` sur la série de SON action : une séance.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom. ③ ENTRÉE
    — `longue`, `courte`, `flux`, `seuil_flux`, `tendance`, `achat`, `chauffe`, `presence`, `exclues` : les réglages de la
    fiche. ④ CONDITIONS D'ENTRÉE — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — Voir `_memoire`. ⑦ UNITÉ —
    Séances. ⑧ POURQUOI — — ⑨ CE QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    return _memoire(signaux_tsi_accumulation, longue=longue, courte=courte, flux=flux, seuil_flux=seuil_flux,
                    tendance=tendance, achat=achat, chauffe=chauffe, presence=presence, exclues=exclues)


def memoire_signaux_adx_hausse(periode, seuil, recul, achat, chauffe, presence, exclues):
    """Rend la mémoire de `signaux_adx_hausse` sur la série de SON action : une séance.

    ① RÔLE — La déclaration lue par l'épreuve d'arrivée des signaux. ② CONTEXTE D'APPEL — Cette épreuve, par son nom. ③ ENTRÉE
    — `periode`, `seuil`, `recul`, `achat`, `chauffe`, `presence`, `exclues` : les réglages de la fiche. ④ CONDITIONS D'ENTRÉE
    — Bien formés. ⑤ SORTIE — UNE valeur : 1. [rend: 1] ⑥ TRAITEMENT — Voir `_memoire`. ⑦ UNITÉ — Séances. ⑧ POURQUOI — — ⑨ CE
    QUI CLOCHE — — ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main, ou lève ValueError. [sort: non]
    """
    return _memoire(signaux_adx_hausse, periode=periode, seuil=seuil, recul=recul, achat=achat, chauffe=chauffe,
                    presence=presence, exclues=exclues)
