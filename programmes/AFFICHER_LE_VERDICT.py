#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AFFICHER LE VERDICT — ce que le verdict de R-505 v2 AFFICHE, SANS DÉCIDER. Simulation uniquement : on lit des
opérations rejouées sur des cours passés ; aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — R-505 v2 (etudes/R505_V2/R505_v2_corps.md, origin/travail-carte), « CE QUE LE VERDICT AFFICHE, SANS
DÉCIDER » : ① la raison de la stratégie · ② l'action au hasard (le « témoin ») et la phrase « l'avantage vient du
moment — à comparer au fonds indiciel » · ③ la revente au hasard · ④ le taux de réussite face au point mort, avec la
borne basse de Wilson · ⑤ le pire cas en argent · ⑥ la comparaison à l'achat-conservation du CAC 40 · ⑦ la carte des
réglages voisins · ⑧ le gain moyen par opération et la probabilité de gain, avec leur confiance · ⑨ le résultat par type
de marché et la probabilité de surapprentissage · ⑩ Sortino et Calmar · ⑪ le nombre d'opérations nécessaire pour
conclure ; plus le tableau « D'OÙ VIENT LE GAIN » (A-1081), les deux probabilités (A-1078), le nombre retiré par la
purge (A-1106) et les jours et opérations par type (A-1107). La loi : « Chaque affichage qui deviendrait une condition
doublerait un test déjà fait et augmenterait le risque de rejeter une bonne stratégie par malchance (A-1081, A-1084,
A-1085) ». Décision de Jean-Luc du 03-12-2026 à 14h01 (A-1214, réponse « 1 ») : les 14 affichages RETIENNENT le
verdict tant qu'ils ne sont pas construits et branchés — c'est le garde-fou de la grille qui le fait ; ICI, rien ne
décide : la fonction lit le rendu de la grille et ne le modifie jamais.

① RÔLE — `afficher_le_verdict(rendu, mesures)` : rendre les affichages du contrat AFFICHAGES_DU_VERDICT (version 2),
  un objet AFFICHAGE_DU_VERDICT par clé. `mesures_de_la_porte(etat, entrees)` : rassembler, dans la porte du juge, ce
  que les afficheurs lisent.
② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._rendre`, une fois par verdict rendu (fiche seule ou version d'un envoi) ;
  l'épreuve tests/EPREUVES_DU_LOT_A_AFFICHAGES_Jeu_03-12-2026.py.
③ ENTRÉE — Voir chaque fonction.
④ CONDITIONS D'ENTRÉE — `CONTRATS_DES_FICHIERS`, `MODULE_JUGEMENT` et `MESURER_LES_INDICATEURS` dans le même dossier.
⑤ SORTIE — Voir chaque fonction.
⑥ TRAITEMENT — Définir les afficheurs (un par clé du contrat), la table AFFICHEURS, et les deux fonctions.
⑦ UNITÉ — Voir chaque afficheur.
⑧ POURQUOI — Plan des 57 critères (PLAN_R505/preuves/PLAN_DES_57_CRITERES.md, « AFFICHAGE ET VERDICT ») : « AUCUN
  programme n'écrit un affichage. Un seul lot doit donc poser le contrat v2 […] et UNE fonction
  `afficher_le_verdict(rendu, mesures)` appelée par `JUGER_UNE_FICHE._rendre` ».
⑨ CE QUI CLOCHE — ① Écrit au lot A (03-12-2026) : « quatre affichages ne sont PAS branchés, et le disent (état
  NON_BRANCHE) : ⑥ l'achat-conservation (la SOURCE de la série « CAC 40 dividendes réinvestis » sur 20 ans n'est pas
  décidée — question Q10), ⑦ les réglages voisins (aucun mesureur : `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE["voisins"]`
  vaut None), le côté 70 % du tableau « D'où vient le gain » (lot M2) et le nombre retiré par la purge (il naît dans la
  moulinette, sur les 70 % ; RESULTATS_DES_VERSIONS ne le porte pas — lot M) ». Depuis : la purge et les voisins sont
  lus par le lot R3B, le côté 70 % du tableau et l'analyse de puissance (« assez de données », E4-4, E5-4) par le lot
  des manques du juge (05-12-2026), tous depuis RESULTATS_DES_VERSIONS ; l'achat-conservation reste INCONNU (série
  PX1GR absente). ② Le fichier du verdict (VERDICT-FICHIER) n'est PAS écrit ici :
  son emplacement n'est pas décidé (note du lot A). ③ Sortino et Calmar se calculent par
  `MESURER_LES_INDICATEURS.mesurer_les_indicateurs` chargé depuis le dossier de CE fichier (le code), comme la porte.
⑩ EFFET — Aucun fichier écrit ; lit le code voisin.
⑪ TERMINAISON — Voir chaque fonction ; aucune boucle non bornée.
⑫ DÉFINITIONS
  le rendu : le dictionnaire rendu par `MODULE_JUGEMENT.grille_de_validation` (verdict, motif, premier contrôle
    bloquant, seuils, contrôles, non terminées)
  un afficheur : une fonction (rendu, mesures) → (etat, valeur, confiance, raison) pour UNE clé du contrat
  une opération : un achat simulé suivi de sa revente, avec son gain net en euros ; aucun ordre réel n'est jamais passé
"""

import copy
import math
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import MODULE_JUGEMENT as J  # noqa: E402

MONTRE, INCONNU, NON_BRANCHE = C.ETATS_D_UN_AFFICHAGE
# Le nombre de tirages du seuil de creux passé à `mesurer_les_indicateurs` par l'afficheur de Sortino et Calmar, qui
# ne lit pas ce seuil (voir `afficher_sortino_et_calmar`)
TIRAGES_DU_SEUIL_NON_LU = 1
# LA PHRASE DE R-505 v2 ② (DÉL-D14), copiée TELLE QUELLE de la loi
PHRASE_DE_L_AVANTAGE_DU_MOMENT = "l'avantage vient du moment — à comparer au fonds indiciel"


def _controle(rendu, cle):
    """Rend le contrôle `cle` du rendu de la grille, ou {}.
    ① RÔLE — lire un contrôle sans lever ·
    ② les afficheurs ·
    ③ `rendu` : le rendu, `cle` : une clé de CONTROLES_DU_VERDICT ·
    ④ — ·
    ⑤ UNE valeur, un dictionnaire
    [rend: 1] ·
    ⑥ lire `controles[cle]` ·
    ⑦ — ·
    ⑧ un rendu de sortie anticipée peut ne
    pas porter tous les contrôles ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    c = (rendu.get("controles") or {}).get(cle)
    return c if isinstance(c, dict) else {}


def _net(mesures):
    """Rend la somme des gains nets des opérations jugées, en euros, ou None.
    ① RÔLE — le gain de la stratégie, comparé aux tirages ·
    ② les afficheurs du hasard ·
    ③ `mesures` : les mesures ·
    ④ — ·
    ⑤ UNE valeur
    [rend: 1] ·
    ⑥ `math.fsum` des `net` ·
    ⑦ euros ·
    ⑧ la grille compare la même somme (contrôle ⑥) ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    ops = mesures.get("ops") or []
    return math.fsum(o["net"] for o in ops) if ops else None


def _hasard_du_mode(mesures, mode):
    """Rend le rendu d'`etalon_hasard` du mode demandé, ou None.
    ① RÔLE — retrouver un mode parmi les rendus de la porte ·
    ② les afficheurs du hasard ·
    ③ `mesures` : les mesures, `mode` : un mode ·
    ④ — ·
    ⑤ UNE valeur
    [rend: 1] ·
    ⑥ premier rendu dont `mode` est le mode ·
    ⑦ — ·
    ⑧ la porte joue un rendu par
    mode (MODES_DU_HASARD) ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    for h in mesures.get("hasard") or []:
        if isinstance(h, dict) and h.get("mode") == mode:
            return h
    return None


def _p_du_mode(mesures, mode):
    """Rend (p, tirages, raison, rendu du mode) : la part des tirages qui font au moins aussi bien que la stratégie.
    ① RÔLE — la probabilité sous le hasard d'un mode ·
    ② les afficheurs ② ③ et le tableau « D'où vient le gain » ·
    ③ `mesures` : les mesures, `mode` : un mode ·
    ④ — ·
    ⑤ QUATRE valeurs
    [rend: 4] ·
    ⑥ `MODULE_JUGEMENT.p_du_hasard` (la seule
    formule, R-708) sur la somme des gains ·
    ⑦ sans unité ·
    ⑧ la grille lit la même formule pour décider (mode
    « meme_type ») ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    h = _hasard_du_mode(mesures, mode)
    net = _net(mesures)
    if h is None:
        return None, 0, "étalon de hasard « %s » non joué par la porte" % mode, None
    if net is None:
        return None, 0, "aucune opération jugée", h
    m = h.get("a_meteo_egale")
    if m is not None:      # A-1668 : sans tirage, p est déjà mesurée ; elle se tait quand elle ne vaut pas preuve
        r = m["impossible"] or m["ne_prouve_rien"]
        return None if r else m["p"], 0, r, h
    p, n, r = J.p_du_hasard(net, h)
    return p, n, r, h


def afficher_la_raison(rendu, mesures):
    """① La RAISON de la stratégie (R-505 v2 ①, A-1090), recopiée de la déclaration datée.
    ① RÔLE — AFF-1 ·
    ② `afficher_le_verdict` ·
    ③ `rendu` : non lu · `mesures` : `mesures["declaration"]` : la ligne lue de DECLARATIONS_DATEES ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, valeur (le texte), confiance (None), raison
    [rend: 4] ·
    ⑥ lire la case `raison`
    ·
    ⑦ texte ·
    ⑧ A-1090 : la raison est obligatoire à la déclaration, le verdict la montre ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    decl = mesures.get("declaration")
    if not isinstance(decl, dict):
        return INCONNU, None, None, "déclaration non lue par la porte"
    texte = str(decl.get("raison") or "").strip()
    if not texte:
        return INCONNU, None, None, "case `raison` vide dans la déclaration"
    return MONTRE, texte, None, ""


def afficher_le_temoin(rendu, mesures):
    """② L'ACTION AU HASARD le même jour (mode « valeur » de l'étalon), le « témoin ».
    ① RÔLE — AFF-2 (n°57, n°79 : « le TÉMOIN INFORME, il ne fait pas échouer ») ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu), `mesures` (`hasard`, `ops`) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, p (sans unité), confiance {tirages,
    gain_strategie_eur, gain_median_eur, gain_95pct_eur}, raison
    [rend: 4] ·
    ⑥ `_p_du_mode(…, "valeur")` ·
    ⑦ p sans
    unité, gains en euros ·
    ⑧ R-505 v2 ② ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    p, n, r, h = _p_du_mode(mesures, "valeur")
    if p is None:
        return INCONNU, None, None, r
    return MONTRE, p, {"tirages": n, "gain_strategie_eur": _net(mesures), "gain_median_eur": h.get("gain_median"),
                       "gain_95pct_eur": h.get("gain_95pct")}, ""


def afficher_l_avantage_du_moment(rendu, mesures):
    """② LA PHRASE « l'avantage vient du moment — à comparer au fonds indiciel » (DÉL-D14), quand la stratégie ne bat
    pas une autre valeur achetée le même jour.
    ① RÔLE — AFF-2, la phrase ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (`seuil_du_hasard`), `mesures` ·
    ④ — ·
    ⑤ QUATRE
    valeurs : etat, valeur (vrai = la phrase s'affiche), confiance {p, seuil}, raison (la phrase, ou « »)
    [rend: 4]
    ·
    ⑥ « ne bat pas » = p de l'action au hasard ≥ la barre du hasard du verdict (`seuil_du_hasard`, 0,05 ÷ k) ·
    ⑦ — ·
    ⑧ R-505 v2 ② ·
    ⑨ LECTURE DU LOT A, à confirmer : la loi ne dit pas comment se mesure « ne bat pas » ; on
    prend le sens de « battre le hasard » du contrôle 2 (même barre), jamais un autre seuil ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    p, _n, r, _h = _p_du_mode(mesures, "valeur")
    seuil = rendu.get("seuil_du_hasard")
    if p is None:
        return INCONNU, None, None, r
    if not isinstance(seuil, (int, float)):
        return INCONNU, None, {"p": p, "seuil": None}, "barre du hasard inconnue (k inconnu)"
    montre = p >= seuil
    return MONTRE, montre, {"p": p, "seuil": seuil}, PHRASE_DE_L_AVANTAGE_DU_MOMENT if montre else ""


def afficher_la_revente_au_hasard(rendu, mesures):
    """③ La REVENTE AU HASARD : mêmes achats, revente à une durée tirée parmi les durées observées.
    ① RÔLE — AFF-3 (A-1081 ③) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu), `mesures` (`hasard`, le rendu du mode
    « revente », `ops`) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, p, confiance {tirages, gain_strategie_eur, gain_median_eur,
    durees_observees, durees_nulles_rejouees_a_zero}, raison
    [rend: 4] ·
    ⑥ `_p_du_mode(…, "revente")` ·
    ⑦ p sans
    unité ; euros ; séances ·
    ⑧ outil de compréhension du poids des sorties (Basso, Katz et McCormick) ·
    ⑨ voir
    `MODULE_JUGEMENT._etalon_revente` ⑨ ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    p, n, r, h = _p_du_mode(mesures, "revente")
    if p is None:
        return INCONNU, None, None, r
    return MONTRE, p, {"tirages": n, "gain_strategie_eur": _net(mesures), "gain_median_eur": h.get("gain_median"),
                       "durees_observees": h.get("durees_observees"),
                       "durees_nulles_rejouees_a_zero": h.get("durees_nulles_rejouees_a_zero")}, ""


def afficher_le_taux_face_au_point_mort(rendu, mesures):
    """④ Le taux de réussite face au point mort, avec sa borne basse de Wilson — lu dans le contrôle de la grille.
    ① RÔLE — AFF-4 (A-1084) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, borne basse de
    Wilson en POURCENTS, confiance {taux_pct, point_mort_pct, n_wilson}, raison
    [rend: 4] ·
    ⑥ lire
    `controles.taux_face_au_point_mort` ·
    ⑦ pourcents ·
    ⑧ la grille le calcule déjà (R-708 : pas de second calcul) ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    c = _controle(rendu, "taux_face_au_point_mort")
    if c.get("valeur") is None:
        return INCONNU, None, None, c.get("raison") or "contrôle non calculé"
    d = c.get("detail") or {}
    return MONTRE, c["valeur"], {"taux_pct": d.get("taux_pct"), "point_mort_pct": c.get("seuil"),
                                 "n_wilson": d.get("n_wilson")}, ""


def afficher_le_pire_cas_en_argent(rendu, mesures):
    """⑤ Le pire cas en argent : le bas de la fourchette à 95 % du gain moyen par trade — lu dans la grille.
    ① RÔLE — AFF-5 (A-1085) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, euros, None,
    raison
    [rend: 4] ·
    ⑥ lire `controles.borne_basse_du_gain` ·
    ⑦ euros par opération ·
    ⑧ R-708 ·
    ⑨ calculé
    opération par opération, sa fourchette est trop étroite (la loi le dit) ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    c = _controle(rendu, "borne_basse_du_gain")
    if c.get("valeur") is None:
        return INCONNU, None, None, c.get("raison") or "contrôle non calculé"
    return MONTRE, c["valeur"], None, ""


# LA RAISON DE L'INCONNU D'AFF-6 (lot R3B, 03-12-2026), écrite une fois : la SOURCE est tranchée (A-210 décision 4,
# validée le 15-08-2026 : « PX1GR est la bonne référence » ; A-315 ; tri des questions du 03-12-2026, ligne 8, A-1231),
# la SÉRIE n'est pas au dépôt (recherche du 03-12-2026 dans donnees/ et etudes/ : aucun fichier de données ne porte
# « PX1GR », « CAC 40 GR » ni « dividendes réinvestis » ; donnees/sources_indice/INDICE_CAC40.csv est l'indice des COURS).

def lire_px1gr_mensuel(racine=None):
    """La série MENSUELLE de l'indice CAC 40 dividendes réinvestis (PX1GR), lue dans les fichiers du contrat.
    ① RÔLE — fournir à AFF-6 les clôtures mensuelles de l'indice avec dividendes (A-1352) ·
    ② `afficher_l_achat_conservation` ; l'épreuve du lot A des affichages ·
    ③ `racine` : le dossier du dépôt (None : le parent de ce fichier) ·
    ④ les fichiers de `C.SERIES_PX1GR_MENSUELLES`, exports Investing (en-tête « Date,Cours,… ») ·
    ⑤ UNE valeur : {« AAAA-MM » : clôture du mois (float)} ; lève ValueError si deux fichiers disent deux valeurs pour
    un même mois
    [rend: 1] ·
    ⑥ lire chaque ligne datée « AAAA-MM-01 », convertir « 15.436,40 » en 15436.40, confronter les mois en double ·
    ⑦ points d'indice ·
    ⑧ une série écrite à un seul endroit (R-708) ; un désaccord entre fichiers est une panne, jamais un choix ·
    ⑨ la ligne du mois EN COURS n'est pas une clôture : c'est l'appelant qui l'écarte ·
    ⑩ lit des fichiers ·
    ⑪ rend la main ou lève
    [sort: non]"""
    import csv
    racine = racine or os.path.dirname(ICI)
    serie = {}
    for rel in C.SERIES_PX1GR_MENSUELLES:
        with open(os.path.join(racine, rel), encoding="utf-8-sig", newline="") as f:
            for ligne in csv.reader(f):
                if not ligne or len(ligne[0]) != 10 or not ligne[0][:4].isdigit():
                    continue
                mois, cours = ligne[0][:7], float(ligne[1].replace(".", "").replace(",", "."))
                if mois in serie and serie[mois] != cours:
                    raise ValueError("PX1GR : %s vaut %s et %s selon les fichiers" % (mois, serie[mois], cours))
                serie[mois] = cours
    return serie


def _mois_precedent(mois):
    """« AAAA-MM » → le mois d'avant. ⑤ UNE valeur, « AAAA-MM »."""
    a, m = int(mois[:4]), int(mois[5:7])
    return "%04d-%02d" % ((a - 1, 12) if m == 1 else (a, m - 1))


def afficher_l_achat_conservation(rendu, mesures, serie=None, aujourd_hui=None):
    """⑥ La comparaison à l'achat-conservation du CAC 40, dividendes réinvestis, frais compris — une INFORMATION.
    ① RÔLE — AFF-6 (A-1088, A-783, A-1352) : ce qu'auraient rapporté 100 000 € placés dans l'indice avec dividendes
    sur la même période que la stratégie, à côté de ce que la stratégie a rapporté ; rôle AFFICHE, ne décide jamais ·
    ② `afficher_le_verdict` ; l'épreuve du lot A des affichages ·
    ③ `rendu` non lu · `mesures` : « periode » (début, fin « AAAA-MM-JJ ») et « ops » (champ « net », euros) ·
    `serie` : {mois : clôture} (None : `lire_px1gr_mensuel()`) · `aujourd_hui` : « AAAA-MM-JJ » (None : la date du jour) ·
    ④ — ·
    ⑤ QUATRE valeurs : MONTRE, {gain_strategie_eur, gain_achat_conservation_eur, indice_achat, mois_achat,
    indice_vente, mois_vente, frais_eur, precision}, None, "" ; ou INCONNU, None, None, la raison
    [rend: 4] ·
    ⑥ achat à la clôture du mois PRÉCÉDANT le début (le dernier cours connu avant d'entrer), vente à la clôture du
    mois de la fin ; 100 000 € × (vente / achat − 1), moins le courtage d'un achat et d'une vente lus par
    `MODULE_POSITIONS.cout_d_un_ordre` (instrument « etf », barème REEL) ; le gain de la stratégie est la somme des
    « net » de ses opérations ·
    ⑦ euros ; points d'indice ·
    ⑧ point ⑥ de la loi R-505 v2 : « cette comparaison montre en plus l'argent qui dort entre deux trades, choix de
    placement et non preuve » ; la série est mensuelle (A-1352) : les bornes tombent à la fin d'un mois, jamais au
    jour exact — l'écart est déclaré dans « precision » ·
    ⑨ approximation mensuelle des deux bornes, d'au plus un mois chacune ; un mois de fin non clos (le mois en cours)
    rend INCONNU ·
    ⑩ lit la série si elle n'est pas fournie ·
    ⑪ rend la main
    [sort: non]"""
    import datetime
    import MODULE_POSITIONS as MP
    periode = (mesures or {}).get("periode")
    ops = (mesures or {}).get("ops")
    if not periode or not periode[0] or not periode[1] or ops is None:
        return INCONNU, None, None, "INCONNU — période ou opérations absentes des mesures"
    aujourd_hui = aujourd_hui or datetime.date.today().isoformat()
    mois_achat, mois_vente = _mois_precedent(periode[0][:7]), periode[1][:7]
    if mois_vente >= aujourd_hui[:7]:
        return INCONNU, None, None, "INCONNU — le mois de fin %s n'est pas clos" % mois_vente
    try:
        serie = lire_px1gr_mensuel() if serie is None else serie
    except (OSError, ValueError) as e:
        return INCONNU, None, None, "INCONNU — série PX1GR illisible : %s" % e
    if mois_achat not in serie or mois_vente not in serie:
        return INCONNU, None, None, ("INCONNU — PX1GR sans clôture pour %s ou %s (série du %s au %s)"
                                     % (mois_achat, mois_vente, min(serie), max(serie)))
    achat, vente = serie[mois_achat], serie[mois_vente]
    mise = 100000.0
    fin_valeur = mise * vente / achat
    frais = sum(MP.cout_d_un_ordre("PX1GR", d, sens, m, instrument="etf")["courtage"]
                for d, sens, m in ((periode[0], "achat", mise), (periode[1], "vente", fin_valeur)))
    comparaison = {"gain_strategie_eur": round(sum(float(o["net"]) for o in ops), 2),
              "gain_achat_conservation_eur": round(fin_valeur - mise - frais, 2),
              "indice_achat": achat, "mois_achat": mois_achat, "indice_vente": vente, "mois_vente": mois_vente,
              "frais_eur": round(frais, 2),
              "precision": "série mensuelle : achat à la clôture de %s, vente à la clôture de %s (période %s → %s)"
                           % (mois_achat, mois_vente, periode[0], periode[1])}
    return MONTRE, comparaison, None, ""


def carte_des_reglages_voisins(lignes, id_version, voisinage, reglages_du_juge):
    """La CARTE DES RÉGLAGES VOISINS d'une version, sur les 70 %, lue dans les résultats de TOUTES les versions jouées.

    ① RÔLE — Le mesureur d'AFF-7 (lot R3B, 03-12-2026) : un DIAGNOSTIC affiché, sans seuil couperet (A-1066).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`, une fois par fiche jugée ; l'épreuve
      tests/EPREUVES_DU_LOT_R3B_Jeu_03-12-2026.py (cas VO1).
    ③ ENTRÉE — `lignes` : les lignes du fichier RESULTATS_DES_VERSIONS assemblé de la chaîne (une par version jouée) ·
      `id_version` : la version jugée · `voisinage` : {paramètre : ligne} de donnees/combinatoires/VOISINAGE.csv (la
      grille que la moulinette joue : `pas`, `minimum`, `maximum`, `liste`) · `reglages_du_juge` : le rendu de
      `COMMUN.lire_reglages_du_voisinage_du_juge` sur donnees/combinatoires/VOISINAGE_DU_JUGE.csv (`bougent`,
      `pas_de_part_et_d_autre`, `croisement`).
    ④ CONDITIONS D'ENTRÉE — Les lignes portent les colonnes du contrat RESULTATS_DES_VERSIONS.
    ⑤ SORTIE — DEUX valeurs : la carte, ou None ; la raison (vide si la carte est faite). La carte : {centre, bougent,
      pas_de_part_et_d_autre, croisement, attendus (nombre de voisins de la grille), trouves (joués), gagnants_70
      (voisins au gain des 70 % > 0 €, COMPTÉ pour information, aucun seuil), voisins [{id_version, tp, sl, horizon,
      operations_70, gain_net_euros_70}], manquants [« tp=… sl=… horizon=… »]}.
      [rend: 2]
    ⑥ TRAITEMENT — ① la ligne de la version jugée · ② pour chaque réglage qui bouge : la GRILLE ORDONNÉE de VOISINAGE.csv
      (la `liste` si elle est écrite ; sinon les valeurs de `COMMUN.voisins`, la seule fonction qui entoure une valeur,
      R-708, avec `pas_de_part_et_d_autre` pas de chaque côté), lue par `DECLINER_LES_STRATEGIES.normaliser` ; les
      valeurs à au plus `pas_de_part_et_d_autre` crans de celle de la version · ③ les combinaisons (produit, ou un
      réglage à la fois), la version elle-même exclue · ④ chaque combinaison cherchée parmi les lignes de MÊME univers
      et de MÊME « quand jouer » et de MÊMES réglages du signal (25-12-2026), chaque réglage lu par `DECLINER_LES_STRATEGIES.reglage_d_une_version` (la lecture du
      contrôle de la déclaration) · ⑤ trouvée → ses chiffres des 70 % ; sinon nommée parmi les manquants.
    ⑦ UNITÉ — Euros (gain des 70 %, frais, taxe et glissement payés : colonne `gain_net_euros_70`) ; opérations ; crans
      de la grille.
    ⑧ POURQUOI — A-1066 (Jean-Luc, 27-11-2026 à 13h25) : la règle « tous les réglages voisins doivent gagner » est
      remplacée par la probabilité de surapprentissage ; « la carte des voisins reste AFFICHÉE comme diagnostic, sans
      seuil couperet ». Les voisins sont ceux de la GRILLE JOUÉE (VOISINAGE.csv) : seuls eux ont des résultats ; le
      nombre de crans et le croisement viennent du réglage du juge (VOISINAGE_DU_JUGE.csv, R-505 ⑩ : « les 26 voisins »
      = un cran, produit), jamais du code.
    ⑨ CE QUI CLOCHE — ① L'amplitude « ±10 % » de VOISINAGE_DU_JUGE.csv (DÉL-D36) N'EST PAS appliquée : des valeurs à
      ±10 % ne sont pas jouées par la moulinette, elles n'ont aucun résultat ; la carte montre les crans de la grille
      jouée. ② « gagnants_70 » compte au-dessus de 0 € : c'est un compte affiché, pas un seuil (la loi n'en fixe
      aucun). ③ La version jugée doit être dans les lignes : une fiche non marquée de moulinette n'a pas de carte.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import itertools
    import COMMUN
    import DECLINER_LES_STRATEGIES as D
    centre = next((l for l in lignes if l.get("id_version") == id_version), None)
    if centre is None:
        return None, "version %s absente des résultats assemblés" % id_version
    bougent = list(reglages_du_juge["bougent"])
    n = int(reglages_du_juge["pas_de_part_et_d_autre"])
    autour = {}
    for p in bougent:
        regle = voisinage.get(p)
        if regle is None:
            return None, "réglage %s absent de VOISINAGE.csv" % p
        _b, lu = D.reglage_d_une_version(centre, p)
        if lu is None:
            return None, "réglage %s de la version illisible : %r" % (p, centre.get(p))
        liste = [x.strip() for x in (regle.get("liste") or "").split(";") if x.strip()]
        if liste:
            grille = [D.normaliser(p, x) for x in liste]
            if any(g is None for g in grille):
                return None, "liste de VOISINAGE.csv illisible pour %s" % p
            cles = [g[0] for g in grille]
            if lu[0] not in cles:
                return None, "réglage %s=%s hors de la liste de VOISINAGE.csv" % (p, centre.get(p))
            i = cles.index(lu[0])
            autour[p] = cles[max(0, i - n): i + n + 1]
        else:
            if not isinstance(lu[0], (int, float)):
                return None, "réglage %s=%s : un mot, sans liste écrite à VOISINAGE.csv" % (p, centre.get(p))
            vals = COMMUN.voisins(float(lu[0]), dict(regle, de_part_et_d_autre=n))
            autour[p] = [D.normaliser(p, repr(v))[0] for v in vals]
    fixes = {p: D.reglage_d_une_version(centre, p)[1] for p in ("univers", "quand_jouer", "reglages_signal", "entree")}
    index = {}
    for l in lignes:
        if any(D.reglage_d_une_version(l, p)[1] != fixes[p] for p in fixes):
            continue
        cle = tuple((D.reglage_d_une_version(l, p)[1] or (None,))[0] for p in bougent)
        index.setdefault(cle, l)
    moi = tuple(D.reglage_d_une_version(centre, p)[1][0] for p in bougent)
    if reglages_du_juge["croisement"] == "produit":
        combinaisons = [c for c in itertools.product(*(autour[p] for p in bougent)) if c != moi]
    else:
        combinaisons = [tuple(v if q == p else moi[j] for j, q in enumerate(bougent))
                        for p in bougent for v in autour[p] if v != moi[bougent.index(p)]]
    voisins, manquants = [], []
    for c in combinaisons:
        l = index.get(c)
        if l is None:
            manquants.append(" ".join("%s=%s" % (p, v) for p, v in zip(bougent, c)))
            continue
        voisins.append({"id_version": l.get("id_version"), "tp": l.get("tp"), "sl": l.get("sl"),
                        "horizon": l.get("horizon"), "operations_70": l.get("operations_70"),
                        "gain_net_euros_70": l.get("gain_net_euros_70")})

    def _gain(v):
        """Rend le gain des 70 % d'un voisin, en nombre, ou None s'il ne se lit pas.

        ① RÔLE — Lire la case `gain_net_euros_70` d'un voisin pour compter les `gagnants_70` de la carte.
        ② CONTEXTE D'APPEL — `carte_des_reglages_voisins`, dont elle est imbriquée, une fois par voisin trouvé.
        ③ ENTRÉE — `v` : un voisin de la liste `voisins` (dictionnaire bâti juste au-dessus, clé `gain_net_euros_70`).
        ④ CONDITIONS D'ENTRÉE — `v` porte la clé `gain_net_euros_70` (toujours vrai : le dictionnaire est bâti avec).
        ⑤ SORTIE — UNE valeur : le gain en nombre (float), ou None si la case est vide ou illisible.
          [rend: 1]
        ⑥ TRAITEMENT — `float` de la case ; une TypeError ou une ValueError rend None.
        ⑦ UNITÉ — Euros (gain net des 70 %).
        ⑧ POURQUOI — Une case vide ou illisible ne doit pas faire tomber la carte : elle n'est simplement pas comptée
          parmi les gagnants (l'appelant écrit `(_gain(v) or 0.0) > 0.0`).
        ⑨ CE QUI CLOCHE — Une KeyError n'est pas rattrapée (impossible ici, la clé est toujours posée).
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        try:
            return float(v["gain_net_euros_70"])
        except (TypeError, ValueError):
            return None
    return {"centre": id_version, "bougent": bougent, "pas_de_part_et_d_autre": n,
            "croisement": reglages_du_juge["croisement"], "attendus": len(combinaisons), "trouves": len(voisins),
            "gagnants_70": sum(1 for v in voisins if (_gain(v) or 0.0) > 0.0), "voisins": voisins,
            "manquants": manquants}, ""


def afficher_les_reglages_voisins(rendu, mesures):
    """⑦ La carte des réglages voisins, sans seuil couperet, sur les 70 % (lot R3B).
    ① RÔLE — AFF-7 (A-1066) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu) · `mesures` (`carte_des_voisins`, `raisons_des_70`, posés par
    `mesures_de_la_porte` depuis `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat,
    la carte (voir `carte_des_reglages_voisins`), None, raison
    [rend: 4] ·
    ⑥ la carte reçue → MONTRE ; absente →
    INCONNU avec la raison de la porte ·
    ⑦ euros ; opérations ·
    ⑧ A-1066 : affichée, jamais un contrôle — la carte ne
    passe PAS par `MESUREURS_DU_JUGE["voisins"]` (qui nourrit le drapeau ⑩ de la grille, encore une condition en cas 1)
    ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    carte = mesures.get("carte_des_voisins")
    if not isinstance(carte, dict):
        return INCONNU, None, None, ((mesures.get("raisons_des_70") or {}).get("carte_des_voisins")
                                     or "carte des voisins non reçue de la porte")
    return MONTRE, carte, None, ""


def afficher_le_gain_moyen(rendu, mesures):
    """⑧ Le GAIN MOYEN PAR OPÉRATION, avec sa fourchette à 90 % (rééchantillonnage).
    ① RÔLE — AFF-8 (n°94, n°98) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu) · `mesures` (`ops`) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat,
    euros, confiance {borne_basse_5pct, borne_haute_95pct, n}, raison
    [rend: 4] ·
    ⑥ `MODULE_JUGEMENT.borne_basse_gain`
    (la seule, R-708 ; même graine que la grille, même résultat) ·
    ⑦ euros par opération ·
    ⑧ n°98 ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    ops = mesures.get("ops") or []
    if not ops:
        return INCONNU, None, None, "aucune opération jugée"
    bb = J.borne_basse_gain(ops)
    moyenne = math.fsum(o["net"] for o in ops) / len(ops)
    if bb.get("borne_basse_5pct") is None:
        return MONTRE, moyenne, None, bb.get("motif") or "fourchette non calculée"
    return MONTRE, moyenne, {"borne_basse_5pct": bb["borne_basse_5pct"], "borne_haute_95pct": bb["borne_haute_95pct"],
                             "n": bb["n"]}, ""


def afficher_la_probabilite_de_gain(rendu, mesures):
    """⑧ La PROBABILITÉ DE GAIN (taux de réussite), avec sa borne basse de Wilson sur les observations indépendantes.
    ① RÔLE — AFF-8 (n°94) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, pourcents,
    confiance {wilson_bas_pct, n}, raison
    [rend: 4] ·
    ⑥ lire le détail du contrôle « taux face au point mort » (la
    grille calcule taux et Wilson, R-708) ·
    ⑦ pourcents ·
    ⑧ n°94 ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    c = _controle(rendu, "taux_face_au_point_mort")
    d = c.get("detail") or {}
    if d.get("taux_pct") is None:
        return INCONNU, None, None, c.get("raison") or "taux non calculé"
    return MONTRE, d["taux_pct"], {"wilson_bas_pct": c.get("valeur"), "n": d.get("n_wilson")}, ""


def afficher_les_types_de_marche(rendu, mesures):
    """⑨ Le résultat par TYPE DE MARCHÉ, avec la colonne « pertes plus fréquentes qu'ailleurs », et la probabilité de
    surapprentissage.
    ① RÔLE — AFF-9 (A-1064, A-1066) ; colonne du test du signe (A-1255, Jean-Luc, 04-12-2026 à 20h14, « 1 » à
    « Seulement l'afficher ») ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, valeur
    {par_type : [{type_de_marche, gain_moyen_eur, p_perdante, gagnante, note, p_pertes_plus_frequentes,
    alerte_pertes_plus_frequentes}] (après coup, contrôle ⑦), types_ou_elle_joue : la même liste pour le contrôle 3 du
    jour même (None s'il n'a pas de lignes), intitules : {p_pertes_plus_frequentes : l'intitulé du contrat}, pbo}, None,
    raison
    [rend: 4] ·
    ⑥ lire `controles.epoques.detail.epoques` et `controles.types_ou_elle_joue.detail.types`
    (EPOQUE_DU_VERDICT), puis `controles.surapprentissage.valeur` ; chaque ligne lue est confrontée au contrat de la
    colonne (`CONTRATS_DES_FICHIERS.ecarts_des_pertes_plus_frequentes`) : un écart → INCONNU, qui le nomme (le lecteur
    se confronte au contrat) ·
    ⑦ euros ; sans unité ·
    ⑧ R-708 ; A-1255 : « une colonne nouvelle du tableau du verdict
    (une ligne par type de marché), intitulée "pertes plus fréquentes qu'ailleurs", avec sa probabilité et un signal
    ⚠️ sous 5 % » ; le signal est lu, jamais recalculé ici ·
    ⑨ en cas 1, la PBO est sans objet (None, dit) ; le
    contrôle 3 du jour même n'avait pas d'affichage avant A-1255 : ses lignes sont ajoutées ici, sous une clé à part,
    sans rien changer à `par_type` ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    ep = (_controle(rendu, "epoques").get("detail") or {}).get("epoques")
    if not isinstance(ep, list) or not ep:
        return INCONNU, None, None, _controle(rendu, "epoques").get("raison") or "types de marché non calculés"
    colonnes = ("type_de_marche", "gain_moyen_eur", "p_perdante", "gagnante", "note") + C.COLONNES_DES_PERTES_PLUS_FREQUENTES
    par_type = [{k: e.get(k) for k in colonnes} for e in ep]
    jm = (_controle(rendu, "types_ou_elle_joue").get("detail") or {}).get("types")
    jour_meme = [{k: e.get(k) for k in colonnes} for e in jm] if isinstance(jm, list) and jm else None
    ecarts = []
    for nom, lignes in (("après coup", par_type), ("jour même", jour_meme or [])):
        for i, e in enumerate(lignes):
            ecarts += C.ecarts_des_pertes_plus_frequentes("%s, ligne %d" % (nom, i), e)
    if ecarts:
        return INCONNU, None, None, "colonne « %s » hors contrat : %s" % (C.INTITULE_DES_PERTES_PLUS_FREQUENTES,
                                                                         " ; ".join(ecarts))
    s = _controle(rendu, "surapprentissage")
    return MONTRE, {"par_type": par_type, "types_ou_elle_joue": jour_meme,
                    "intitules": {"p_pertes_plus_frequentes": C.INTITULE_DES_PERTES_PLUS_FREQUENTES},
                    "pbo": s.get("valeur")}, None, (
        "" if s.get("valeur") is not None else "probabilité de surapprentissage : %s" % (s.get("raison") or "absente"))


def afficher_sortino_et_calmar(rendu, mesures):
    """⑩ Sortino et Calmar, par `MESURER_LES_INDICATEURS` (R-502ter, DÉL-D27).
    ① RÔLE — AFF-10 ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu) · `mesures` (`ops`, `periode`) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat,
    {sortino, calmar}, None, raison
    [rend: 4] ·
    ⑥ `mesurer_les_indicateurs(ops, JETONS_ILLIMITES, periode, racine du
    code, un seul tirage du seuil de creux, non lu)` ; la comptabilité des jetons illimités est celle du juge (toutes les opérations jugées) ·
    ⑦ sans unité,
    Sortino par opération, Calmar par an ·
    ⑧ R-708 : « l'appeler sur la courbe des 30 % », pas de second calcul ·
    ⑨ la racine passée est celle du CODE (le dossier parent de ce fichier) : `mesurer_les_indicateurs` y charge ses
    briques ; toute erreur rend INCONNU avec sa raison ·
    ⑩ charge des modules ·
    ⑪ rend la main
    [sort: non]"""
    ops = mesures.get("ops") or []
    periode = mesures.get("periode")
    if not ops or not periode:
        return INCONNU, None, None, "opérations ou période d'examen absentes"
    import MESURER_LES_INDICATEURS as MI
    # UN SEUL TIRAGE POUR LE SEUIL DE CREUX, QUE CET AFFICHEUR NE LIT PAS : Sortino et Calmar n'en dépendent pas
    # (épreuve A10 : mêmes valeurs qu'avec les tirages par défaut) ; avec les 200 000 tirages par défaut, l'appel
    # coûtait environ 15 s par verdict (mesuré le 03-12-2026 sur 60 opérations), et la répétition générale passait
    # de 1 min 25 à 3 min 44.
    m = MI.mesurer_les_indicateurs(ops, C.JETONS_ILLIMITES, periode, os.path.dirname(ICI),
                                   tirages_du_seuil=TIRAGES_DU_SEUIL_NON_LU)
    return MONTRE, {"sortino": m.get("sortino"), "calmar": m.get("calmar")}, None, ""


def afficher_les_operations_necessaires(rendu, mesures):
    """⑪ Le nombre d'opérations nécessaire pour conclure, à côté du verdict (DÉL-D39), lu dans la grille.
    ① RÔLE — AFF-11 ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, nombre, confiance
    {observations_independantes}, raison
    [rend: 4] ·
    ⑥ cas 2 : `detail.minimum_a_782` du contrôle ④ ; sinon son
    `seuil` (même calcul, `minimum_d_observations`) ·
    ⑦ des observations indépendantes ·
    ⑧ R-708 ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    c = _controle(rendu, "observations_independantes")
    d = c.get("detail") or {}
    n = d.get("minimum_a_782", c.get("seuil"))
    if n is None:
        return INCONNU, None, None, d.get("raison_du_minimum") or c.get("raison") or "minimum non calculé"
    return MONTRE, n, {"observations_independantes": c.get("valeur")}, ""


def afficher_l_origine_du_gain(rendu, mesures):
    """Le tableau « D'OÙ VIENT LE GAIN » : le jour, l'action et la revente au hasard, des deux côtés de la coupure.
    ① RÔLE — AFF-ORIGINE-DU-GAIN (A-1081, Jean-Luc, 27-11-2026 à 16h40 : « joués DES DEUX CÔTÉS de la coupure ») ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu) · `mesures` (clés « hasard » et « ops » : les 30 % ; « origine_du_gain_70 » et
    « raisons_des_70 » : les 70 %, posées par `mesures_de_la_porte` depuis
    `JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`) ·
    ④ — ·
    ⑤ QUATRE
    valeurs : etat, {"30": {jour, action, revente}, "70": {jour, action, revente} ou None}, None, raison
    [rend: 4] ·
    ⑥ côté 30 % : `_p_du_mode` pour
    « meme_type », « valeur », « revente » ; côté 70 % : la mesure relue du fichier de résultats de la moulinette ;
    les SIX p présents → MONTRE ; un seul manque → INCONNU, et la raison nomme chaque p manquant (côté 70 % : la
    raison écrite par la moulinette ou par la porte) ; les avertissements de la météo égale ouvrent la raison, même quand tout est montré ·
    ⑦ p sans unité ·
    ⑧ A-1081 ; lot des manques du juge (05-12-2026) : avant
    lui, le côté 70 % n'existait nulle part et l'état était NON_BRANCHE ·
    ⑨ le côté 70 % est tiré 199 fois (CHOIX TECHNIQUE du
    lot, `JOUER_LES_VERSIONS.origine_du_gain_70` ⑧), le côté 30 % selon 0,05 ÷ k : deux résolutions ; le jour au
    hasard des 70 % passe par les gardes de `mesurer_le_hasard`, celui des 30 % non (⑨ de
    `CONTRATS.origine_du_gain_70_de_la_ligne`) ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    trente, raisons = {}, []
    for nom, mode in (("jour", "meme_type"), ("action", "valeur"), ("revente", "revente")):
        p, _n, r, h = _p_du_mode(mesures, mode)
        trente[nom] = p
        if nom == "jour":      # A-1668 : « contrôle trop sévère » se lit au verdict, là où un refus peut frapper une bonne stratégie
            a_lire = list(((h or {}).get("a_meteo_egale") or {}).get("avertissements") or [])
        if p is None:
            raisons.append("30 %% %s : %s" % (nom, r))
    soixante_dix = mesures.get("origine_du_gain_70")
    r70 = (mesures.get("raisons_des_70") or {}).get("origine_du_gain_70") or ""
    if not isinstance(soixante_dix, dict):
        soixante_dix = None
        raisons.append("70 %% : %s" % (r70 or "origine du gain des 70 % non reçue de la porte"))
    else:
        manque = [nom for nom in ("jour", "action", "revente") if soixante_dix.get(nom) is None]
        if manque:
            raisons.append("70 %% %s : %s" % (", ".join(manque), r70 or "non mesuré"))
    valeur = {"30": trente, "70": soixante_dix}
    if raisons:
        return INCONNU, valeur, None, " ; ".join(a_lire + raisons)
    return MONTRE, valeur, None, " ; ".join(a_lire)


def afficher_assez_de_donnees(rendu, mesures):
    """« ASSEZ DE DONNÉES » : le nombre de séances qu'il faudrait pour voir sur les 30 % le gain mesuré sur les 70 %.
    ① RÔLE — E5-4 et E4-4 (A-1071, A-1103 : « le nombre de séances qu'il faudrait pour voir le gain mesuré sur les
    70 % […] est calculé et AFFICHÉ, pour information ; il ne décide plus ») ·
    ② `afficher_le_verdict` ·
    ③ `rendu`
    (clé « seuil_de_preuve », 0,05 ÷ k) · `mesures` (clés « effet_des_70 », « puissance_visee », « raisons_des_70 » :
    posées par `mesures_de_la_porte` ; « seances_des_30 » : les séances de la courbe du compte des 30 % ;
    « mesures_externes » [« sharpe_degonfle »] : SR0 et N du contrôle 1) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, le nombre de séances
    nécessaire (entier, ou None si aucune longueur ne suffit), confiance : le rendu entier de
    `MODULE_COURBE_DU_COMPTE.assez_de_donnees_de_l_effet` (treize clés, rôle AFFICHAGE), raison
    [rend: 4] ·
    ⑥ ① un des
    ingrédients absent (effet des 70 %, puissance, séances des 30 %, contrôle 1 non mesuré) → INCONNU, qui le nomme ·
    ② `assez_de_donnees_de_l_effet(effet, séances des 30 %, SR0, N, seuil_de_preuve, puissance)` · ③ étiquette
    INCONNU → INCONNU et sa raison ; sinon MONTRE, la raison de l'étiquette (« TROP PETIT … » ou vide) ·
    ⑦ séances ·
    ⑧ A-1103 : un affichage, jamais un contrôle — rien de ce rendu n'entre dans la grille (l'afficheur travaille sur
    une copie, `afficher_le_verdict`) ·
    ⑨ en cas 1 (fiche seule), le contrôle 1 ne se mesure pas : l'affichage est
    INCONNU et le dit ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    import MODULE_COURBE_DU_COMPTE as CC
    raisons_70 = mesures.get("raisons_des_70") or {}
    effet, puissance = mesures.get("effet_des_70"), mesures.get("puissance_visee")
    seances = mesures.get("seances_des_30")
    sd = (mesures.get("mesures_externes") or {}).get("sharpe_degonfle")
    manque = []
    if not isinstance(effet, dict):
        manque.append("effet des 70 %% : %s" % (raisons_70.get("effet_des_70") or "non reçu de la porte"))
    if puissance is None:
        manque.append("puissance visée : %s" % (raisons_70.get("puissance_visee") or "non lue"))
    if seances is None:
        manque.append("séances des 30 % : courbe du compte des 30 % absente")
    if not isinstance(sd, dict) or sd.get("sharpe_du_meilleur_hasard") is None:
        manque.append("barre du hasard SR0 : contrôle 1 (Sharpe dégonflé) non mesuré")
    if manque:
        return INCONNU, None, None, " ; ".join(manque)
    a = CC.assez_de_donnees_de_l_effet(effet, seances, sd["sharpe_du_meilleur_hasard"], sd.get("nombre_d_essais"),
                                       rendu.get("seuil_de_preuve"), puissance)
    if a["constat"] == CC.INCONNU:
        return INCONNU, None, a, a["raison"]
    return MONTRE, a["seances_necessaires"], a, a["raison"]


def afficher_les_deux_probabilites(rendu, mesures):
    """La probabilité que le gain soit dû au hasard ET la probabilité de surapprentissage, toutes deux affichées.
    ① RÔLE — AFF-DEUX-PROBABILITES (A-1078) ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat,
    {gain_du_au_hasard, surapprentissage}, None, raison
    [rend: 4] ·
    ⑥ lire `gain_bat_zero.valeur` et
    `surapprentissage.valeur` ·
    ⑦ sans unité ·
    ⑧ R-708 ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    g, s = _controle(rendu, "gain_bat_zero"), _controle(rendu, "surapprentissage")
    valeur = {"gain_du_au_hasard": g.get("valeur"), "surapprentissage": s.get("valeur")}
    if valeur["gain_du_au_hasard"] is None and valeur["surapprentissage"] is None:
        return INCONNU, valeur, None, "aucune des deux mesurée : %s ; %s" % (g.get("raison"), s.get("raison"))
    manque = [k for k, v in valeur.items() if v is None]
    return MONTRE, valeur, None, ("non mesurée : " + ", ".join(manque)) if manque else ""


def afficher_les_retires_par_la_purge(rendu, mesures):
    """Le nombre d'opérations retirées par la purge (A-1106), lu dans `mesures["purge"]` (rendu de `coupure_70_30`).
    ① RÔLE — AFF-RETIRES-PAR-LA-PURGE ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu) · `mesures` (`purge`, `raisons_des_70`) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat, n_purgees, confiance {n_ecartes, embargo_seances}, raison
    [rend: 4] ·
    ⑥ lire ·
    ⑦ des
    opérations ·
    ⑧ R-505 v2 ⑥ : « leur nombre est affiché » ·
    ⑨ la purge se fait sur les 70 % (moulinette) : depuis le
    lot R3B, JOUER écrit le nombre dans RESULTATS_DES_VERSIONS (CONTRATS.COLONNE_DES_RETIREES_PAR_LA_PURGE_70) et la
    porte le lit (`JUGER_UNE_FICHE.mesures_des_70_pour_l_affichage`) ; non reçu (fiche non marquée de moulinette,
    fichier sans la colonne) → INCONNU avec la raison de la porte ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    p = mesures.get("purge")
    if not isinstance(p, dict) or "n_purgees" not in p:
        return INCONNU, None, None, ((mesures.get("raisons_des_70") or {}).get("purge")
                                     or "nombre retiré par la purge non reçu de la porte")
    return MONTRE, p["n_purgees"], {"n_ecartes": p.get("n_ecartes"), "embargo_seances": p.get("embargo_seances")}, ""


def afficher_les_jours_par_type(rendu, mesures):
    """Le nombre de jours et d'opérations de chaque type de marché (A-1107), lu dans le contrôle ⑦ de la grille.
    ① RÔLE — AFF-JOURS-PAR-TYPE ·
    ② `afficher_le_verdict` ·
    ③ `rendu` · `mesures` (non lu) ·
    ④ — ·
    ⑤ QUATRE valeurs : etat,
    [{type_de_marche, n_seances, n_operations, observations_retenues}], None, raison
    [rend: 4] ·
    ⑥ lire
    `controles.epoques.detail.epoques` (EPOQUE_DU_VERDICT) ·
    ⑦ séances ; opérations ·
    ⑧ R-708 ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    ep = (_controle(rendu, "epoques").get("detail") or {}).get("epoques")
    if not isinstance(ep, list) or not ep:
        return INCONNU, None, None, _controle(rendu, "epoques").get("raison") or "types de marché non calculés"
    return MONTRE, [{k: e.get(k) for k in ("type_de_marche", "n_seances", "n_operations", "observations_retenues")}
                    for e in ep], None, ""


def afficher_le_nombre_d_essais(rendu, mesures):
    """N, le nombre d'essais compté par le registre des essais (version 1 des affichages, grille C-9), affiché.
    ① RÔLE — garder l'affichage de la version 1 ·
    ② `afficher_le_verdict` ·
    ③ `rendu` (non lu) · `mesures` (`k_du_registre`) ·
    ④ — ·
    ⑤ QUATRE valeurs
    [rend: 4] ·
    ⑥ lire ·
    ⑦ des essais ·
    ⑧ la porte l'affiche déjà (`lu["k_du_registre"]`) ; le k
    qui décide est celui par ressemblance (A-1082) ·
    ⑨ — ·
    ⑩ aucun ·
    ⑪ rend la main
    [sort: non]"""
    k = mesures.get("k_du_registre")
    if k is None or k == "INCONNU":
        return INCONNU, None, None, "k du registre non lu"
    return MONTRE, k, None, ""


# LA TABLE DES AFFICHEURS : une clé du contrat AFFICHAGES_DU_VERDICT → (ligne de la grille, afficheur). La table et le
# contrat doivent porter EXACTEMENT les mêmes clés : `afficher_le_verdict` rend INCONNU pour une clé sans afficheur, et
# l'épreuve du lot A confronte les deux ensembles (propriété, pas énumération).
AFFICHEURS = {
    "raison": ("AFF-1", afficher_la_raison),
    "temoin": ("AFF-2", afficher_le_temoin),
    "avantage_du_moment": ("AFF-2", afficher_l_avantage_du_moment),
    "revente_au_hasard": ("AFF-3", afficher_la_revente_au_hasard),
    "taux_face_au_point_mort": ("AFF-4", afficher_le_taux_face_au_point_mort),
    "pire_cas_en_argent": ("AFF-5", afficher_le_pire_cas_en_argent),
    "achat_conservation_du_cac40": ("AFF-6", afficher_l_achat_conservation),
    "reglages_voisins": ("AFF-7", afficher_les_reglages_voisins),
    "gain_moyen_par_operation": ("AFF-8", afficher_le_gain_moyen),
    "probabilite_de_gain": ("AFF-8", afficher_la_probabilite_de_gain),
    "types_de_marche_et_surapprentissage": ("AFF-9", afficher_les_types_de_marche),
    "sortino_et_calmar": ("AFF-10", afficher_sortino_et_calmar),
    "operations_necessaires": ("AFF-11", afficher_les_operations_necessaires),
    "origine_du_gain": ("AFF-ORIGINE-DU-GAIN", afficher_l_origine_du_gain),
    # lot des manques du juge (05-12-2026) : E5-4, et E4-4 qui affiche le même nombre (A-1103)
    "assez_de_donnees": ("E5-4", afficher_assez_de_donnees),
    "deux_probabilites": ("AFF-DEUX-PROBABILITES", afficher_les_deux_probabilites),
    "retires_par_la_purge": ("AFF-RETIRES-PAR-LA-PURGE", afficher_les_retires_par_la_purge),
    "jours_par_type": ("AFF-JOURS-PAR-TYPE", afficher_les_jours_par_type),
    "nombre_d_essais": ("C-9", afficher_le_nombre_d_essais),
}


def afficher_le_verdict(rendu, mesures):
    """Rend les affichages du verdict, un objet AFFICHAGE_DU_VERDICT par clé du contrat ; ne modifie jamais le rendu.

    ① RÔLE — LA fonction d'affichage de R-505 v2 (plan des 57 critères, lot A).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._rendre`, une fois par verdict ; l'épreuve du lot A.
    ③ ENTRÉE — `rendu` : le rendu de `grille_de_validation` · `mesures` : le dictionnaire de `mesures_de_la_porte`
      (clés lues : ops, hasard, declaration, periode, mesures_externes, k_du_registre, purge ; toutes facultatives).
    ④ CONDITIONS D'ENTRÉE — `rendu` est un dictionnaire.
    ⑤ SORTIE — UNE valeur : {clé de AFFICHAGES_DU_VERDICT : {etat, valeur, confiance, raison}}, dans l'ordre du
      contrat.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque clé du contrat : ① copier en profondeur le rendu et les mesures, une copie PAR
      afficheur (aucun afficheur ne touche l'original ni ce que lit le suivant) · ② l'afficheur de AFFICHEURS ; clé sans afficheur → INCONNU « aucun afficheur » ; un
      afficheur qui lève → INCONNU avec l'erreur.
    ⑦ UNITÉ — Celle de chaque afficheur.
    ⑧ POURQUOI — « Les affichages informent sans jamais changer la décision » (consigne du lot A ; R-505 v2) : la
      copie le garantit par construction, et une erreur d'affichage ne peut ni changer ni empêcher le verdict.
    ⑨ CE QUI CLOCHE — Une erreur d'afficheur est RENDUE (INCONNU), pas levée : le verdict sort avec un affichage
      inconnu ; c'est le garde-fou de la grille (A-1214), pas cette fonction, qui retient un verdict incomplet.
    ⑩ EFFET — Aucun sur ses entrées.
    ⑪ TERMINAISON — Rend la main ; chaque afficheur rend la main.
      [sort: non]
    """
    sortie = {}
    for cle in C.AFFICHAGES_DU_VERDICT:
        # UNE COPIE PAR AFFICHEUR (épreuve P2b du lot A : une seule copie partagée laissait un afficheur qui la vide
        # fausser tous les suivants)
        r, m = copy.deepcopy(rendu), copy.deepcopy(mesures or {})
        ligne_et_fonction = AFFICHEURS.get(cle)
        if ligne_et_fonction is None:
            sortie[cle] = {"etat": INCONNU, "valeur": None, "confiance": None, "raison": "aucun afficheur pour cette clé"}
            continue
        try:
            etat, valeur, confiance, raison = ligne_et_fonction[1](r, m)
        except Exception as e:  # noqa: BLE001 — un affichage ne décide pas : sa panne se dit, elle n'arrête rien
            etat, valeur, confiance, raison = INCONNU, None, None, "%s : %s" % (type(e).__name__, e)
        sortie[cle] = {"etat": etat, "valeur": valeur, "confiance": confiance, "raison": raison}
    return sortie


def composer_le_verdict(rendu, lu_par_la_porte):
    """Compose l'objet VERDICT (contrat CONTRATS.VERDICT) d'un jugement, à partir du rendu et de ce que la porte a lu.

    ① RÔLE — Réunion 3 (VERDICT-FICHIER, DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : la composition, PURE, des 15 champs du
      contrat (le quinzième, « lignes_de_la_composition », depuis A-1394, 11-12-2026 ; le seizième,
      « lignes_de_la_fin_de_l_examen », depuis les décisions de Jean-Luc du 18-12-2026 à 16h30 et 19h07 : le verdict
      dit le recul de la fin des achats et le nombre de positions vendues à la clôture de la dernière séance d'examen) ; la porte du juge (`JUGER_UNE_FICHE.donnees_du_verdict`) lit les fichiers, cette fonction ne lit rien.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE.donnees_du_verdict`, une fois par verdict ; l'épreuve de la réunion 3 (U5).
    ③ ENTRÉE — `rendu` : le rendu de `JUGER_UNE_FICHE._rendre` (verdict, motif, premier_controle_bloquant,
      seuil_de_preuve, controles, affichages) · `lu_par_la_porte` : {regle, date_verdict, fiche_id, cas, declaration,
      k, k_detail, empreinte_code_juge, preenregistrement} (voir `donnees_du_verdict`).
    ④ CONDITIONS D'ENTRÉE — `rendu` porte `controles` et `affichages` (sinon KeyError).
    ⑤ SORTIE — UNE valeur : le dictionnaire, clés EXACTEMENT celles de CONTRATS.VERDICT, dans leur ordre.
      [rend: 1]
    ⑥ TRAITEMENT — ① recopier les champs ; ② composer k (CONTRATS.K_DU_VERDICT) : `valeur` = k d'A-1082 (le nombre
      qui divise la barre), `compte` = « versions_envoyees_par_ressemblance_et_strategies_jugees », `date_de_comptage`
      = la date du verdict, `n_du_sharpe_degonfle` et `versions_jouees_couvertes` = N d'A-1239 et ses versions, lus au
      détail du contrôle `sharpe_degonfle` (null s'il n'est pas mesuré) ; les champs du registre (lignes, fiches,
      versions, témoins) restent null : k ne les compte plus depuis A-1082.
    ⑦ UNITÉ — Celles du contrat.
    ⑧ POURQUOI — R-505 ⑫ ; A-1082 et A-1239 : deux nombres DISTINCTS (k divise la barre ; N fait la barre du Sharpe
      dégonflé), jamais confondus dans un même champ.
    ⑨ CE QUI CLOCHE — ① Un `k` non entier (« INCONNU ») est recopié tel quel : le contrat ne confronte pas sa valeur
      (⑨ ① de `_ecarts_d_un_verdict`). ② Les quatre champs du registre restent dans le contrat, null : à retirer sur
      décision (R-751 ⑩, rien ne se supprime sans accord).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sd = ((rendu.get("controles") or {}).get("sharpe_degonfle") or {})
    det = sd.get("detail") if sd.get("etat") in ("PASSE", "BLOQUE") and isinstance(sd.get("detail"), dict) else {}
    k = {c: None for c in C.K_DU_VERDICT}
    k.update(valeur=lu_par_la_porte.get("k"), date_de_comptage=lu_par_la_porte.get("date_verdict"),
             compte="versions_envoyees_par_ressemblance_et_strategies_jugees",
             n_du_sharpe_degonfle=det.get("nombre_d_essais"), versions_jouees_couvertes=det.get("versions_couvertes"))
    valeurs = {"regle": lu_par_la_porte.get("regle"), "date_verdict": lu_par_la_porte.get("date_verdict"),
               "fiche_id": lu_par_la_porte.get("fiche_id"), "cas": lu_par_la_porte.get("cas"),
               "declaration": lu_par_la_porte.get("declaration"), "verdict": rendu.get("verdict"),
               "motif": rendu.get("motif") or "", "premier_controle_bloquant": rendu.get("premier_controle_bloquant"),
               "k": k, "seuil_de_preuve": rendu.get("seuil_de_preuve"), "controles": rendu["controles"],
               "affichages": rendu["affichages"],
               # A-1394 : la ligne de la garde M et celle du test du pire, portées par `_rendre` ; liste vide sinon
               "lignes_de_la_composition": list(rendu.get("lignes_de_la_composition") or []),
               # 18-12-2026 : le recul de la fin des achats (Jean-Luc, 16h30) et les positions vendues à la clôture
               # de la dernière séance d'examen (Jean-Luc, 19h07), portés par `_rendre` ; liste vide sinon
               "lignes_de_la_fin_de_l_examen": list(rendu.get("lignes_de_la_fin_de_l_examen") or []),
               "empreinte_code_juge": lu_par_la_porte.get("empreinte_code_juge"),
               "preenregistrement": lu_par_la_porte.get("preenregistrement")}
    return {c: valeurs[c] for c in C.VERDICT}


def mesures_de_la_porte(etat, entrees):
    """Rassemble, dans la porte du juge, ce que les afficheurs lisent.

    ① RÔLE — Le seul pont entre l'état d'un jugement et `afficher_le_verdict`.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._rendre`, une fois par verdict.
    ③ ENTRÉE — `etat` : le dictionnaire du jugement (`decl`, `bornes`, `lu` quand ils existent) · `entrees` : les
      entrées de la grille (`ops`, `hasard`, `mesures_externes` quand elles existent).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {ops, hasard, mesures_externes, declaration, periode, k_du_registre, purge,
      carte_des_voisins, origine_du_gain_70, effet_des_70, puissance_visee, seances_des_30, raisons_des_70} ; une clé
      absente de l'état vaut None.
      [rend: 1]
    ⑥ TRAITEMENT — recopier les références ; la période = les deux bornes des années d'examen en texte AAAA-MM-JJ ;
      `purge`, `carte_des_voisins`, `origine_du_gain_70`, `effet_des_70`, `puissance_visee` et `raisons_des_70` depuis
      `etat["mesures_des_70"]` (lot R3B, élargi au lot des manques du juge : posé par `JUGER_UNE_FICHE._avant_le_regard`,
      rendu de `mesures_des_70_pour_l_affichage`) ; `seances_des_30` = `n_seances` de la courbe du compte des 30 %
      (`entrees["courbe_du_compte"]`, posée par `JUGER_UNE_FICHE._apres_le_regard`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `_rendre` ne reçoit que l'état et les entrées : la lecture se fait ici, à un endroit.
    ⑨ CE QUI CLOCHE — Une sortie ANTICIPÉE de la porte (avant le dernier geste de `_avant_le_regard`) n'a pas
      `mesures_des_70` : les affichages des 70 % sont alors INCONNU, dits.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    bornes = etat.get("bornes")
    periode = (bornes[0].isoformat(), bornes[1].isoformat()) if bornes else None
    m70 = etat.get("mesures_des_70") or {}
    courbe_30 = entrees.get("courbe_du_compte")
    anticipee = "mesures des 70 % non lues par la porte (sortie anticipée)"
    return {"ops": entrees.get("ops"), "hasard": entrees.get("hasard"),
            "mesures_externes": entrees.get("mesures_externes"), "declaration": etat.get("decl"),
            "periode": periode, "k_du_registre": (etat.get("lu") or {}).get("k_du_registre"),
            "purge": m70.get("purge"), "carte_des_voisins": m70.get("carte_des_voisins"),
            "origine_du_gain_70": m70.get("origine_du_gain_70"), "effet_des_70": m70.get("effet_des_70"),
            "puissance_visee": m70.get("puissance_visee"),
            "seances_des_30": courbe_30.get("n_seances") if isinstance(courbe_30, dict) else None,
            "raisons_des_70": m70.get("raisons") or {c: anticipee for c in ("purge", "carte_des_voisins",
                                                                            "origine_du_gain_70", "effet_des_70",
                                                                            "puissance_visee")}}
