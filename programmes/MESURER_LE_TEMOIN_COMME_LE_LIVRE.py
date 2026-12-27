#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MESURER_LE_TEMOIN_COMME_LE_LIVRE.py — Ven 25-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Joue une règle du livre de Connors avec les prix DU LIVRE : achat et vente à la clôture du jour même. Personne ne peut
le faire : on ne connaît la clôture qu'une fois la Bourse fermée. Ce sont donc des TÉMOINS, JAMAIS RETENUS. Ils disent d'où
vient l'écart entre le livre et notre version (demande acceptée par Jean-Luc le 25-12-2026 à 16h51 ; BACKLOG A-1656) :
  TÉMOIN 1, l'indice CAC 40 ............. comme le livre, qui joue l'indice américain ;
  TÉMOIN 2, les actions du CAC 40 ....... de 1 à 2, l'effet des actions à la place de l'indice ;
  notre version (la fiche, à côté) ...... de 2 à elle, l'effet d'attendre l'ouverture du lendemain, à l'achat et à la vente.

LA RÈGLE est celle de la fiche jouée, lue dans sa chaîne, jamais recopiée : d'abord le RSI 2 jours (C-103), et depuis le 26-12-2026
toute règle du livre qui achète sur les seules clôtures et vend sur un signal (ou, depuis le 27-12-2026, à date fixe : C-102), dont les trois écrites pour un INDICE : C-107, C-110, C-328. LA PÉRIODE est la sienne : les années de réglage.
LES FRAIS. Témoin 1 : les deux, SANS FRAIS (le livre n'en compte pas) puis AVEC les frais d'un fonds qui suit l'indice
(courtage, sans taxe sur les actions). Témoin 2 : les mêmes frais, taxes et dividendes que notre version. Pour lire l'effet des
actions, prendre le témoin 1 avec frais.

USAGE
    python3 -B programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py <racine> --calibrer
        rejoue les trois exemples de 2007 du livre, sur le S&P 500, avec la règle du RSI 2 jours ; ne lit aucun cours du CAC 40
    python3 -B programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py <racine> <dossier de chaîne> --sortie=<fichier.csv>
        après le passage de la stratégie : se calibre, refait notre version, puis mesure les deux témoins
    ranger ensuite : python3 -B programmes/TENIR_LE_CARNET_DES_RESULTATS.py <dépôt> --temoin <fichier.csv>

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main, une fois, à côté du passage de la fiche. Aucune tâche automatique.
③ ENTRÉE — `<racine>` : la copie où la stratégie a été jouée ; `<dossier de chaîne>` : celui de ce passage.
④ CONDITIONS D'ENTRÉE — La chaîne est triée et ne porte qu'UNE version, sans stop : vendue sur signal sans durée, ou « sans objectif » à date fixe.
⑤ SORTIE — UNE valeur, le code : 0 fait · 1 le calibrage ne retrouve pas le livre, rien n'est mesuré · 2 empêchement (R-734).
⑥ TRAITEMENT — ① la règle et le calibrage · ② `FAIRE_LA_FICHE_COMPLETE.rejouer` refait notre version, confrontée au tableau des
  résultats ; l'appel exact fait au juge est retenu · ③ témoin 2 : LE MÊME appel, sur les cours décalés (`decaler`) · ④ témoin 1 :
  l'indice · ⑤ les mesures de la fiche (`mesurer`), en une position à la fois et tous les signaux joués.
⑦ UNITÉ — celles de la fiche complète.
⑧ POURQUOI — Un programme à part : le circuit n'achète qu'à l'ouverture du lendemain (R-601), et doit le rester. Rien n'est
  recalculé ici : signaux, ventes, frais, taxes, dividendes, composition, départage et mesures sont ceux du circuit (R-708).
⑨ CE QUI CLOCHE — ⓪ Le livre ne donne des exemples datés que pour le RSI 2 jours : le calibrage prouve le jeu commun (acheter et
  vendre à la clôture du signal), pas l'achat ni la vente des autres règles, qui ont leurs épreuves. C-104 et C-327 sont écrites pour des
  actions : leur témoin 1 joue leur seuil d'action sur l'indice, ce n'est pas une règle du livre. ① L'indice ne compte pas les dividendes ; les actions, si. ② Le témoin 1 ne connaît ni types de marché ni
  hasard. ③ Le jour qui précède un trou de cotation, `decaler` voit la clôture d'après le trou : un signal de ce jour n'achète
  qu'après lui ; la moyenne 200 commence une séance plus tard après chaque trou. ④ Vente à date fixe (A-1666), témoin 2 : le prix est
  celui de la clôture voulue, mais la vente est datée de la séance d'avant ; un dividende détaché le jour même de la vente n'est donc pas
  compté. ⑤ Un achat qui dépend de la DATE (C-100, la fin du mois) n'a pas de témoin 2 : les cours décalés d'une séance changeraient le
  jour du mois ; la mesure est refusée.
⑩ EFFET — Écrit le fichier demandé, qui ne doit pas exister ; affiche.
⑪ TERMINAISON — Sort avec 0, 1 ou 2. [sort: oui — code]
"""
import csv
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import COMMUN  # noqa: E402
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import MODULE_POSITIONS as P  # noqa: E402
import JUGE_DES_STRATEGIES as J  # noqa: E402

FICHE, INDICE = "CONNORS-RSI2-LIVRE", "CAC 40"
CALIBRAGE = "tests/temoins/SP500_CLOTURES_2006-07-20_2007-10-31.csv"   # Yahoo, par le paquet Python « arch »
# Les trois exemples consécutifs du livre (chapitre 9, stratégie 1) : achat, prix, vente, prix.
DU_LIVRE = [("2007-06-07", 1490.72, "2007-06-13", 1515.67), ("2007-07-27", 1458.95, "2007-08-02", 1472.20),
            ("2007-10-19", 1500.63, "2007-10-25", 1514.40)]


def jouer_a_la_cloture(jours, clotures, acheter, vente, tous=False):
    """Rend les achats de la règle sur UNE série, achat et vente à la clôture du signal.

    ① RÔLE — LE jeu du livre, écrit simplement : il sert au calibrage, à l'indice, et de second calcul au témoin 2.
    ② CONTEXTE D'APPEL — `calibrer`, `temoin_de_l_indice`, les épreuves.
    ③ ENTRÉE — `jours`, `clotures` : deux listes de même longueur, triées · `acheter` : le signal de la fiche, qui
      reçoit la série et rend les rangs d'achat · `vente` : sa `COMMUN.VenteSurSignal`, ou un entier, le nombre de séances après l'achat · `tous` : vrai, chaque signal achète, même en position.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des (jour d'achat, prix, jour de vente, prix, vendu), `vendu` faux si la série finit avant.
      [rend: 1]
    ⑥ TRAITEMENT — un signal achète à sa clôture ; la première clôture SUIVANTE qui donne le signal de vente vend, ou celle de la
      `vente`-ième séance suivante ; sans `tous`, un
      signal reçu en position est ignoré ; jamais vendu : le dernier cours.
    ⑦ UNITÉ — prix.
    ⑧ POURQUOI — Les deux signaux sont ceux du circuit, appelés et non recopiés (R-708) : calibrer le témoin calibre aussi le circuit.
    ⑨ CE QUI CLOCHE — À date fixe, sans `tous`, un signal tombé le jour même de la vente est ignoré : les mesures refusent un achat daté du
      jour de la vente précédente. Notre version, elle, le prend, le lendemain matin. Sans objet pour une vente sur signal du livre.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    serie = [{"date": d, "close": float(c)} for d, c in zip(jours, clotures)]
    faites, libre, date_fixe = [], -1, type(vente) is int
    for x in acheter(serie):
        i = x["i"]
        if i + 1 >= len(serie) or (i < libre + date_fixe and not tous):
            continue
        if date_fixe:   # A-1666
            k = i + vente if i + vente < len(serie) else None
        else:
            k = next((k for k in range(i + 1, len(serie)) if P._signal_de_vente(serie, k, vente)), None)
        fin = len(serie) - 1 if k is None else k
        libre = fin
        faites.append((serie[i]["date"], serie[i]["close"], serie[fin]["date"], serie[fin]["close"], k is not None))
    return faites


def decaler(serie):
    """Rend la série où chaque OUVERTURE est la clôture du jour, et le reste, celui de la séance d'après.

    ① RÔLE — Faire jouer « achat et vente à la clôture du signal » par le circuit, qui ne sait qu'acheter et vendre à une
      ouverture, sans changer une ligne du circuit.
    ② CONTEXTE D'APPEL — `temoin_des_actions`, pour chaque action ; les épreuves.
    ③ ENTRÉE — `serie` : les séances d'une action, triées, déjà coupées aux années de réglage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une série de même longueur, aux mêmes dates.
      [rend: 1]
    ⑥ TRAITEMENT — séance k : ouverture = clôture de k ; plus haut, plus bas, clôture et volume = ceux de k + 1. Le circuit voit
      donc le signal de k à la séance k − 1, et achète ou vend à « l'ouverture » de k : c'est la clôture de k, à la date de k.
      Dernière séance : elle garde ses propres valeurs.
    ⑦ UNITÉ — prix.
    ⑧ POURQUOI — Les dates restent vraies : taxe, dividende détaché le lendemain de l'achat et composition de l'indice sont justes.
      Aucune séance d'après les années de réglage n'entre : la série est coupée AVANT d'être décalée.
    ⑨ CE QUI CLOCHE — ③ du ⑨ de l'en-tête. Sans stop ni objectif, plus haut et plus bas ne servent qu'au départage (CCI du signal).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [dict(serie[min(k + 1, len(serie) - 1)], date=b["date"], open=b["close"]) for k, b in enumerate(serie)]


def lire_la_regle(racine, f):
    """Rend la règle d'une fiche : son signal d'achat, sa vente sur signal ou à date fixe.

    ① RÔLE — Que les témoins jouent la règle de la FICHE, jamais une copie.
    ② CONTEXTE D'APPEL — `main`, pour la fiche jouée et pour celle du calibrage.
    ③ ENTRÉE — `racine` ; `f` : une fiche du registre, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : un `SignalNomme` ; une `VenteSurSignal`, ou un entier (séances après l'achat à la clôture).
      [rend: 2]
    ⑥ TRAITEMENT — « sans objectif » à N séances : N + 1, car le livre achète un soir plus tôt et vend le même soir que nous ; sinon la
      case `tp` par `lire_vente_sur_signal`. L'achat par `signal_de_la_fiche`. Refus d'un objectif, d'un stop, d'une durée ajoutée à
      un signal de vente, d'un achat à prix fixé (A-1666), ou d'un signal qui compare les valeurs entre elles, que ces témoins ne savent pas jouer sur un indice.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    if COMMUN.lire_achat_a_prix_fixe((f or {}).get("entree")) is not None:   # A-1666
        raise ValueError("achat à prix fixé : ces témoins achètent à la clôture du signal, ils ne savent pas jouer un ordre valable le lendemain")
    vente = COMMUN.lire_vente_sur_signal((f or {}).get("tp"))
    h = COMMUN.lire_horizon_ou_aucune((f or {}).get("horizon"))
    if COMMUN.est_le_mot_de_l_objectif_aucun((f or {}).get("tp")) and type(h) is int:   # la vente à date fixe (A-1666)
        vente, h = h + 1, COMMUN.HORIZON_AUCUNE
    if vente is None or not COMMUN.est_le_mot_du_stop_aucun(f["sl"]) or J.demande_les_autres(f) or \
            h is not COMMUN.HORIZON_AUCUNE:
        raise ValueError("la fiche est absente, ou n'est pas une règle du livre (vente sur signal, sans objectif, stop ni durée ; ou vente à date fixe, sans objectif ni stop)")
    return J.signal_de_la_fiche(racine, f), vente


def lit_la_date(acheter, serie):
    """Dit si un signal d'achat change quand on décale les dates d'une séance, cours inchangés.

    ① RÔLE — Reconnaître les règles que `decaler` fausserait : il garde les dates et avance les clôtures.
    ② CONTEXTE D'APPEL — `mesurer`, pour chaque action, avant le témoin 2.
    ③ ENTRÉE — `acheter` : le signal · `serie` : les séances d'une action.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux. Trois baisses de suite → faux ; du 24 au 30 du mois → vrai.
      [rend: 1]
    ⑥ TRAITEMENT — comparer les rangs d'achat avec les vraies dates, puis avec celles de la séance d'avant.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une propriété du signal, jamais une liste de noms.
    ⑨ CE QUI CLOCHE — Une série trop courte pour donner un signal rend faux.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    avant = [dict(b, date=serie[max(k - 1, 0)]["date"]) for k, b in enumerate(serie)]
    return [x["i"] for x in acheter(serie)] != [x["i"] for x in acheter(avant)]


def calibrer(racine, acheter, vente):
    """Dit si la règle retrouve les trois exemples du livre, dates et prix, et eux seuls entre le premier et le dernier.

    ① RÔLE — Prouver l'instrument avant toute mesure.
    ② CONTEXTE D'APPEL — `main`, toujours.
    ③ ENTRÉE — `racine` ; `acheter`, `vente` : ceux de `lire_la_regle`, pour FICHE, la seule règle à exemples datés.
    ④ CONDITIONS D'ENTRÉE — CALIBRAGE existe.
    ⑤ SORTIE — DEUX valeurs : vrai ou faux ; les opérations trouvées.
      [rend: 2]
    ⑥ TRAITEMENT — jouer ; comparer à DU_LIVRE, prix au centime.
    ⑦ UNITÉ — points d'indice.
    ⑧ POURQUOI — Les trois exemples sont CONSÉCUTIFS dans le livre : une quatrième opération entre eux serait un écart.
    ⑨ CE QUI CLOCHE — Trois exemples ; les 49 opérations du livre ne sont pas publiées une à une.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    with open(os.path.join(racine, CALIBRAGE), encoding="utf-8", newline="") as fh:
        l = list(csv.DictReader(fh))
    faites = jouer_a_la_cloture([x["date"] for x in l], [x["close"] for x in l], acheter, vente)
    trouvees = [(a, round(pa, 2), v, round(pv, 2)) for a, pa, v, pv, _vendu in faites if DU_LIVRE[0][0] <= a <= DU_LIVRE[-1][0]]
    return trouvees == DU_LIVRE, trouvees


def clotures_de_l_indice(racine, fin):
    """Rend les séances et les clôtures de l'indice CAC 40 jusqu'à `fin` comprise.

    ① RÔLE — Le seul endroit où ce programme lit le vrai indice : une épreuve le remplace par un indice inventé.
    ② CONTEXTE D'APPEL — `mesurer`, une fois.
    ③ ENTRÉE — `racine` ; `fin` : la dernière séance de notre version.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : deux listes.
      [rend: 2]
    ⑥ TRAITEMENT — `DATER_LES_TYPES_DE_MARCHE.lire_l_indice`.
    ⑦ UNITÉ — points d'indice.
    ⑧ POURQUOI — R-708. Le fichier de l'indice sert aussi à dater les types de marché : le changer arrête tout le jeu.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    import DATER_LES_TYPES_DE_MARCHE as DT
    jours, prix, _bnains = DT.lire_l_indice(racine, fin)
    return jours, prix


def mesurer(racine, lue, F, acheter, vente, travail):
    """Refait notre version, puis mesure les deux témoins ; rend les lignes du fichier.

    ① RÔLE — Mettre les témoins dans les conditions exactes de notre version.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` ; `lue` : la chaîne, par `F.lire_la_chaine` ; `F` : FAIRE_LA_FICHE_COMPLETE ; `acheter`, `vente` ;
      `travail` : un dossier où rien ne reste.
    ④ CONDITIONS D'ENTRÉE — Une seule version.
    ⑤ SORTIE — UNE valeur : six dictionnaires au contrat C.TEMOIN_COMME_LE_LIVRE.
      [rend: 1]
    ⑥ TRAITEMENT — ① `F.rejouer`, en retenant le dernier appel fait à `jouer` et à `partie_de_reglage` ; `F.confronter` au tableau ·
      ② le MÊME appel à `jouer`, cours décalés, puis la même coupe · ③ l'indice, jusqu'à la même séance · ④ `F.mesurer`.
    ⑦ UNITÉ — celles de la fiche.
    ⑧ POURQUOI — Retenir l'appel plutôt que le refaire : aucun argument (composition, reçu, période, barème) ne peut diverger.
    ⑨ CE QUI CLOCHE — `JUGE_DES_STRATEGIES.jouer` est enveloppé pendant le rejeu, puis remis.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ou lève.
      [sort: non]
    """
    import JOUER_LES_VERSIONS as JV
    (idv, version), = lue["versions"].items()
    r, vu, vrais = lue["resultats"][idv], {}, (J.jouer, JV.partie_de_reglage)

    def jouer(*a, **k):
        """Retient l'appel et le passe au vrai `jouer`.

        ① RÔLE — Garder les arguments exacts de notre version.
        ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.main`, à la place de `JUGE_DES_STRATEGIES.jouer`.
        ③ ENTRÉE — `a`, `k` : les arguments reçus.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le couple que rend le vrai `jouer`.
          [rend: 1]
        ⑥ TRAITEMENT — noter, puis appeler.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit `vu`.
        ⑪ TERMINAISON — Celle du vrai `jouer`.
          [sort: non]
        """
        vu["jouer"] = (a, k)
        return vrais[0](*a, **k)

    def partie(*a):
        """Retient l'appel et le passe à la vraie coupe.

        ① RÔLE — Garder le calendrier et la frontière de notre version.
        ② CONTEXTE D'APPEL — `FAIRE_LA_FICHE_COMPLETE.operations_de_reglage`, à la place de `partie_de_reglage`.
        ③ ENTRÉE — `a` : les cinq arguments reçus.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : celle de la vraie fonction.
          [rend: 1]
        ⑥ TRAITEMENT — noter, puis appeler.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Remplit `vu`.
        ⑪ TERMINAISON — Celle de la vraie fonction.
          [sort: non]
        """
        vu["partie"] = a
        return vrais[1](*a)
    J.jouer, JV.partie_de_reglage = jouer, partie
    try:
        notre = F.rejouer(JV, racine, lue["combinatoire"], r["cours_joues"], idv, travail)
    finally:
        J.jouer, JV.partie_de_reglage = vrais
    F.confronter(idv, notre["ops"], r)
    a, k = vu["jouer"]
    if any(lit_la_date(acheter, s) for s in a[1].values()):
        raise ValueError("le signal d'achat dépend de la date : les cours décalés d'une séance en changeraient le jour (⑨ ⑤ de l'en-tête)")
    cours = {v: decaler(s) for v, s in a[1].items()}
    mj, _ops, seances, horizon, frontiere = vu["partie"]
    actions = F.operations_de_reglage(vrais[1], mj, J.jouer(a[0], cours, *a[2:], **k)[0], seances, horizon, frontiere)
    un, _sans = F.en_un_jeton(actions, cours, notre["seances"], racine)
    bornes = (r["periode_debut"], notre["derniere"])
    indice = [(d, p) for d, p in zip(*clotures_de_l_indice(racine, notre["derniere"])) if d >= bornes[0]]
    if indice[-1][0] >= frontiere:
        raise ValueError("l'indice lu entre dans les années d'examen")
    un_indice = lambda tous, avec: temoin_de_l_indice(*zip(*indice), acheter, vente, r["periode_fin"], tous, avec)
    T1, T2 = "témoin 1, l'indice CAC 40", "témoin 2, les actions du CAC 40"
    lignes = []
    for temoin, actif, frais, ops, compta in (
            (T1, INDICE, "sans frais", un_indice(False, False), C.UN_JETON), (T1, INDICE, "sans frais", un_indice(True, False), C.JETONS_ILLIMITES),
            (T1, INDICE, "frais d'un fonds", un_indice(False, True), C.UN_JETON), (T1, INDICE, "frais d'un fonds", un_indice(True, True), C.JETONS_ILLIMITES),
            (T2, "composition du jour", "frais, taxes et dividendes de notre version", un, C.UN_JETON),
            (T2, "composition du jour", "frais, taxes et dividendes de notre version", actions, C.JETONS_ILLIMITES)):
        l = dict.fromkeys(C.TEMOIN_COMME_LE_LIVRE)
        l.update(F.mesurer(notre["MJ"], ops, compta, bornes, notre["seances"], racine))
        l.update({c: version.get(c) or "" for c in ("strategie", "essai", "tp", "sl", "horizon", "quand_jouer")}, nature=C.CARNET_TEMOIN,
                 temoin=temoin, actif=actif, prix="clôture du jour du signal, achat et vente", frais_comptes=frais, id_version="", comptabilite=compta,
                 periode_debut=bornes[0], periode_fin=bornes[1], frontiere_70_30=frontiere)
        lignes.append(l)
    return lignes


def temoin_de_l_indice(jours, prix, acheter, vente, fin, tous, avec_frais):
    """Rend les opérations du témoin 1, au format que lit la fiche complète.

    ① RÔLE — Acheter l'indice comme le livre.
    ② CONTEXTE D'APPEL — `main`, quatre fois.
    ③ ENTRÉE — `jours`, `prix` : l'indice, coupé à la dernière séance de notre version · `acheter`, `vente` : ceux de
      `lire_la_regle` · `fin` : le dernier jour où elle achète ·
      `tous`, `avec_frais`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — `jouer_a_la_cloture` ; 100 000 € par achat ; les frais d'un fonds, par `frais_aller_retour`.
    ⑦ UNITÉ — euros.
    ⑧ POURQUOI — Un indice ne s'achète pas ; un fonds qui le suit, si : courtage, aucune taxe sur les actions.
    ⑨ CE QUI CLOCHE — Ni les dividendes, ni les frais annuels du fonds.
    ⑩ EFFET — Lit le barème.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ops = []
    for a, pa, v, pv, vendu in jouer_a_la_cloture(jours, prix, acheter, vente, tous):
        if a > fin:
            continue
        q = P.CAPITAL / pa
        frais = P.frais_aller_retour(q, pa, pv, INDICE, a, v, instrument="etf")["total"] if avec_frais else 0.0
        ops.append({"valeur": INDICE, "date_signal": a, "date_entree": a, "date_sortie": v, "pe": pa, "px": pv, "frais": frais,
                    "motif": ("HORIZON" if type(vente) is int else "SIGNAL") if vendu else COMMUN.MOTIF_FIN_DES_DONNEES, "net": q * (pv - pa) - frais})
    return ops


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, enchaîner, convertir les empêchements en code 2.
    ② CONTEXTE D'APPEL — `__main__` ; les épreuves.
    ③ ENTRÉE — `argv` : voir l'usage.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
      [rend: 1]
    ⑥ TRAITEMENT — ⑥ de l'en-tête.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit le fichier demandé ; affiche.
    ⑪ TERMINAISON — Rend la main ; `__main__` passe le code à `sys.exit`.
      [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    options = [a for a in argv[1:] if a.startswith("--")]
    sortie = options[0][len("--sortie="):] if len(options) == 1 and options[0].startswith("--sortie=") else ""
    if len(options) != 1 or not ((options == ["--calibrer"] and len(pos) == 1) or (sortie and len(pos) == 2)):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine, sortie = os.path.abspath(pos[0]), sortie and os.path.abspath(sortie)
    try:
        if sortie and os.path.exists(sortie):
            raise ValueError("%s existe déjà : rien n'est écrasé" % sortie)
        import FAIRE_LA_FICHE_COMPLETE as F
        lue = F.lire_la_chaine(os.path.abspath(pos[1])) if sortie else {"sid": FICHE, "versions": {FICHE: {}}}
        registre = C.fiches_du_registre(os.path.join(racine, *C.REGISTRE_DES_STRATEGIES.split("/")))
        if len(lue["versions"]) != 1:
            raise ValueError("%d versions dans la chaîne : ces témoins n'en suivent qu'une" % len(lue["versions"]))
        acheter, vente = lire_la_regle(racine, registre.get(lue["sid"]))
        juste, trouvees = calibrer(racine, *lire_la_regle(racine, registre.get(FICHE)))
        if lue["sid"] != FICHE:
            print("LE LIVRE NE DONNE AUCUN EXEMPLE DATÉ DE CETTE RÈGLE : le calibrage se fait sur le RSI 2 jours (%s)" % FICHE)
        print("CALIBRAGE SUR LE LIVRE (S&P 500, 2007) : %s\n  trouvé : %s" % ("OK, 3 sur 3" if juste else "ÉCHEC, rien n'est mesuré", trouvees))
        if not juste or not sortie:
            return 0 if juste else 1
        lignes = mesurer(racine, lue, F, acheter, vente, os.path.dirname(sortie))
        with open(sortie, "x", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, C.TEMOIN_COMME_LE_LIVRE, lineterminator="\n")
            w.writeheader()
            w.writerows({c: "" if x is None else x for c, x in l.items()} for l in lignes)
        for l in lignes:
            print("\n%s — %s, %s, %s\n%s" % (C.CARNET_TEMOIN, l["temoin"], "une position à la fois" if l["comptabilite"] == C.UN_JETON else
                                            "tous les signaux joués", l["frais_comptes"], "\n".join(F.bloc_court(l, l["tp"]))))
        print("\nÉCRIT : %s" % sortie)
        return 0
    except Exception as e:   # noqa: BLE001  R-734 : un empêchement, prévu ou non, ne passe jamais pour une mesure faite
        print("IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
