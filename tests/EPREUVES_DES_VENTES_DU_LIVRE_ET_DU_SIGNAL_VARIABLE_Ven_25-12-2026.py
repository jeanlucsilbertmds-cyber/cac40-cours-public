#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_VENTES_DU_LIVRE_ET_DU_SIGNAL_VARIABLE_Ven_25-12-2026.py — Ven 25-12-2026 (Paris). Simulation uniquement.

LE SENS EN TÊTE. Éprouve le « temps 2 » de Connors (BACKLOG A-1656, A-645, A-542) : ① les autres ventes du livre — moyenne des
10 dernières clôtures, plus haut des 7 dernières, RSI sur 2 séances au-dessus de 65, 70, 75 — et ② les réglages du SIGNAL
essayés par la moulinette, dont le nouveau « nombre de séances de suite au-dessus de la moyenne » ; et, depuis le 27-12-2026, ③ la vente
à date fixe « sans objectif » (A-1666, cas G01 à G13, sabotages U01 à U28), sur des cours inventés seulement ; et ④ l'ACHAT à prix fixé
(A-1666, C-105, cas H01 à H16, sabotages W01 à W57) : il est rangé ici pour que la nuit le joue sans délai de plus. AUCUNE STRATÉGIE RÉELLE N'EST
JOUÉE : les vrais cours ne servent qu'à des DATES et des PRIX de vente ; tout gain vient de cours fabriqués.

USAGE
    python3 -B tests/EPREUVES_DES_VENTES_DU_LIVRE_ET_DU_SIGNAL_VARIABLE_Ven_25-12-2026.py <racine> [--saboter]

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — À la main ; par la certification.
③ ENTRÉE — `<racine>` : la copie éprouvée.
④ CONDITIONS D'ENTRÉE — Celles de tests/EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py, dont ce programme emprunte la copie,
  le sabotage et l'affichage (R-708).
⑤ SORTIE — UNE valeur, le code : 0 tout tient · 1 une épreuve rouge ou un sabotage muet · 2 usage ou cible introuvable.
⑥ TRAITEMENT — Remplacer CODE et SABOTAGES du programme emprunté, puis appeler son `main`.
⑦ UNITÉ — euros ; séances ; fractions pour les seuils ; points de RSI.
⑧ POURQUOI — R-731, R-732.
⑨ CE QUI CLOCHE — La chaîne entière n'est pas jouée ici (deux minutes par passage) : elle l'a été à la main sur vingt ans de
  cours fabriqués, voir etudes/CONCEPTION_TEMPS_2_CONNORS_2026-12-25.md.
⑩ EFFET — dossiers temporaires, effacés.
⑪ TERMINAISON — chaque sous-processus est borné à 600 s. [sort: oui — code]
"""
import importlib.util
import os
import sys

MP, CO, FC = "programmes/MODULE_POSITIONS.py", "programmes/COMMUN.py", "programmes/FAIRE_LA_FICHE_COMPLETE.py"
PR, DE = "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", "programmes/DECLINER_LES_STRATEGIES.py"
JV, EN = "programmes/JOUER_LES_VERSIONS.py", "programmes/ENCHAINER_LA_MOULINETTE.py"
HT, AV, JF = "programmes/MODULE_SIGNAL_RSI2_HAUSSE_TENUE.py", "programmes/AFFICHER_LE_VERDICT.py", "programmes/JUGER_UNE_FICHE.py"
C2_ = "programmes/MODULE_CONTROLE_2_DU_HASARD.py"
MT = "programmes/MESURER_LE_TEMOIN_COMME_LE_LIVRE.py"
JU, CT = "programmes/JUGE_DES_STRATEGIES.py", "programmes/CONTRATS_DES_FICHIERS.py"
SABOTAGES = {
    "T01 RSI au seuil pile accepté": (MP, "rsi > seuil + 1e-9", "rsi >= seuil"),
    "T02 mémoire du lissage trop courte": (MP, "debut = max(0, k + 1 - R.memoire_signaux_rsi2(2, seuil, 0))", "debut = max(0, k + 1 - 4)"),
    "T03 plus haut sans l'égalité": (MP, 'serie[k]["close"] >= max(serie[i]["close"] for i in range(k - nombre + 1, k + 1))', 'serie[k]["close"] > max(serie[i]["close"] for i in range(k - nombre + 1, k))'),
    "T04 plus haut de séance au lieu de clôture": (MP, '>= max(serie[i]["close"] for i', '>= max(serie[i]["high"] for i'),
    "T05 plus haut sans assez de clôtures": (MP, "return k + 1 >= nombre and serie", "return serie"),
    "T06 plus haut d'une séance de trop": (MP, "for i in range(k - nombre + 1, k + 1))\n\n\ndef _rsi", "for i in range(max(0, k - nombre), k + 1))\n\n\ndef _rsi"),
    "T07 deux règles, une calcul": (MP, '"plus haut": _cloture_au_plus_haut', '"plus haut": _cloture_au_dessus_de_sa_moyenne'),
    "T08 la règle hors de la clé": (CO, "(autre.regle, autre.nombre) == (self.regle, self.nombre)", "autre.nombre == self.nombre"),
    "T31 un seuil de RSI lu comme une période": (CO, "        if self.regle != MOYENNE:", "        if False:"),
    "T09 RSI2 > 100 accepté": (CO, "([0-9]{1,3})$\"), 1, 99,", "([0-9]{1,3})$\"), 1, 999,"),
    "T10 la fiche complète dit toujours la moyenne": (FC, '"le matin qui suit la %s" % signal.en_francais()', '"le matin qui suit la première clôture au-dessus de la moyenne des %d dernières" % signal.nombre'),
    "T11 séances de suite : une de moins suffit": (HT, 'de_suite[s["i"]] >= seances_au_dessus]', 'de_suite[s["i"]] >= seances_au_dessus - 1]'),
    "T12 séances de suite : jamais remises à zéro": (HT, "            de_suite[i] = (de_suite[i - 1] if i else 0) + 1\n", "            de_suite[i] = max(de_suite[:i] or [0]) + 1\n"),
    "T13 séances de suite ignorées": (HT, "    if seances_au_dessus == 1 or not trouves:", "    if True:"),
    "T14 mémoire déclarée trop courte": (HT, "tendance + seances_au_dessus - 1)", "tendance)"),
    "T15 PREPARER accepte un réglage inconnu": (PR, "for n in voulus if n not in lus]\n    lignes, ecrire", "for n in () if n not in lus]\n    lignes, ecrire"),
    "T16 PREPARER touche les tableaux d'avant": (PR, "    varie = any(p.startswith(PREFIXE_DU_SIGNAL) for p in voisinage)", "    varie = bool(fiche.get('reglages_signal'))"),
    "T17 PREPARER oublie la valeur de la fiche": (PR, "            lues.insert(0, sienne)\n", "            pass\n"),
    "T18 DECLINER n'éprouve pas les combinaisons": (DE, "    for combinaison in itertools.product(*listes.values()):", "    for combinaison in ():"),
    "T19 DECLINER accepte un nom inconnu": (DE, "for n in siennes if n not in lus]", "for n in ()]"),
    "T20 réglage défaut nommé dans la version": (DE, "for n, x in choisis.items() if x[0] != valeur_au_registre(PREFIXE_DU_SIGNAL + n, fiche)}", "for n, x in choisis.items()}"),
    "T21 le jeu ignore le signal de la version": (JV, 'REGLAGES_FACULTATIFS = ("quand_jouer", "reglages_signal", "entree")', 'REGLAGES_FACULTATIFS = ("quand_jouer", "entree")'),
    "T22 fusion fausse acceptée": (JV, '    if "reglages_signal" in version and', '    if False and'),
    "T23 la version jugée garde le signal de la mère": (EN, 'for c in ("reglages_signal", "entree") if c in v)', 'for c in ("entree",) if c in v)'),
    "T24 signal non déclaré accepté": (DE, "        if COLONNE_DU_SIGNAL in v:\n", "        if False:\n"),
    "T25 la fiche complète tait le signal": (FC, '    if "reglages_signal" in v:', "    if False:"),
    "T26 un voisin pris dans un autre signal": (AV, '"quand_jouer", "reglages_signal", "entree")}', '"quand_jouer", "entree")}'),
    "T27 la porte ne lit pas le signal des versions": (JF, " if _sig else lignes\n", " if False else lignes\n"),
    "T28 deux écritures d'un nombre, deux versions": (PR, '        return ("nombre", float(v)), v\n', '        return ("nombre", repr(v)), v\n'),
    "T30 l'affichage tait les valeurs à essayer": (PR, 'l["valeurs_a_essayer"] or (\n', '(\n'),
    "T32 une ligne inconnue du voisinage ignorée": (PR, "for p in voisinage if p not in connus and", "for p in () if p not in connus and"),
    "T33 des ventes pour une fiche à objectif ignorées": (PR, "    if VENTES_AU_VOISINAGE in voisinage and COMMUN", "    if False and COMMUN"),
    "T34 le témoin accepte une fiche à stop": (MT, " or not COMMUN.est_le_mot_du_stop_aucun(f[\"sl\"])", ""),
    "T29 les ventes du voisinage ignorées": (PR, "            if VENTES_AU_VOISINAGE in voisinage:", "            if False:"),
    # LA VENTE À DATE FIXE (A-1666, 27-12-2026)
    "U01 vendu un jour trop tôt": (MP, "echeance = seance_d_echeance(seances, serie[j][\"date\"], h)", "echeance = seance_d_echeance(seances, serie[j][\"date\"], max(1, h - 1))"),
    "U02 vendu un jour trop tard": (MP, "echeance = seance_d_echeance(seances, serie[j][\"date\"], h)", "echeance = seance_d_echeance(seances, serie[j][\"date\"], h + 1)"),
    "U03 vendu à l'ouverture": (MP, '"px": b["close"], "motif": "HORIZON"', '"px": b["open"], "motif": "HORIZON"'),
    "U04 cours manquant : vendu à la clôture qui suit": (MP, '"px": b["open"], "motif": "HORIZON"', '"px": b["close"], "motif": "HORIZON"'),
    "U05 un objectif de 50 % glissé": (MP, "            raise ValueError(\"vendre : \" + COMMUN.MOTIF_NE_VENDRAIT_JAMAIS)\n        objectif = float(\"inf\")", "            raise ValueError(\"vendre : \" + COMMUN.MOTIF_NE_VENDRAIT_JAMAIS)\n        objectif = pe * 1.5"),
    "U06 la vente accepte une règle sans vente": (MP, "        if aucune and stop <= 0.0:", "        if False:"),
    "U07 le mot rendu comme l'infini": (MP, "    sans_objectif = objectif if objectif is _objectif_aucun() else None\n    if sans_objectif is not None:", "    sans_objectif = None\n    if objectif is _objectif_aucun():"),
    "U08 la porte accepte une règle sans vente": (JU, "    if not manq and ne_vendrait_jamais(", "    if False and ne_vendrait_jamais("),
    "U09 le contrat accepte une règle sans vente": (CT, ' or _COMMUN.est_le_mot_de_l_objectif_aucun(_lu("tp")))', ")"),
    "U10 un stop de 100 % passe pour un stop": (CO, "(isinstance(sl, float) and sl >= STOP_MAXIMUM_EN_FRACTION)", "False"),
    "U11 l'exception étendue aux fiches à stop": (CO, '(fiche.get("tp")) and est_le_mot_du_stop_aucun(fiche.get("sl"))', '(fiche.get("tp"))'),
    "U12 l'exception étendue aux fiches à objectif": (CO, 'return est_le_mot_de_l_objectif_aucun(fiche.get("tp")) and', "return"),
    "U13 PREPARER sans exception": (PR, "    if COMMUN.seule_la_duree_vend(lignes):", "    if False:"),
    "U27 PREPARER propose encore « aucune »": (PR, " in ecrites and COMMUN.seule_la_duree_vend(lignes):", " in ecrites and False:"),
    "U14b DECLINER : l'exception suit la fiche, pas chaque version": (DE, "            if autres:\n", "            if False:\n"),
    "U14c la fiche dit « à la date prévue » sans réserve": (FC, "prévue, ou au plus près (action suspendue, fin des cours),", "prévue"),
    "U14 DECLINER sans exception": (DE, "        if not COMMUN.seule_la_duree_vend(lignes):", "        if True:"),
    "U15 PREPARER croise une version sans vente": (PR, "    if sans_vente:", "    if False:"),
    "U16 DECLINER croise une version sans vente": (DE, "    if sans_vente:", "    if False:"),
    "U17 le soir accepte": (JU, "        raise ValueError(MOTIF_SANS_OBJECTIF_AU_SOIR)\n", "        fiche = dict(fiche, tp='+4.0%')\n"),
    "U18 l'empreinte ne voit pas le mot": (JU, "            return [\"mot\", MOT_DE_L_OBJECTIF_AUCUN]", "            return [\"nombre\", \"0.04\"]"),
    "U19 un point mort inventé": (JU, "sans_chiffre = isinstance(tp, VenteSurSignal) or tp is OBJECTIF_AUCUN", "sans_chiffre = isinstance(tp, VenteSurSignal)"),
    "U20 fusion fausse acceptée": (JV, "            ecart = not all(mots)", "            ecart = False"),
    "U21 la fiche parle d'un objectif": (FC, "    elif sans_objectif:\n", "    elif False:\n"),
    "U22 le détail parle d'un objectif": (FC, '    elif COMMUN.est_le_mot_de_l_objectif_aucun(m.get("tp")):', "    elif False:"),
    "U23 témoin : vendu un soir trop tôt": (MT, "        vente, h = h + 1, COMMUN.HORIZON_AUCUNE", "        vente, h = h, COMMUN.HORIZON_AUCUNE"),
    "U28 témoin : racheté le jour de la vente": (MT, "or (i < libre + date_fixe and not tous)", "or (i < libre and not tous)"),
    "U24 témoin : une règle qui lit la date passe": (MT, "    return [x[\"i\"] for x in acheter(serie)] != [", "    return False and [x[\"i\"] for x in acheter(serie)] != ["),
    "U25 le mot se laisse calculer": (CO, "    __int__ = __index__ = __float__ = _refuser_le_calcul_de_l_objectif\n", "    __int__ = __index__ = __float__ = lambda self: 9.0\n"),
    "U26 le juge à 8 critères joue avant de refuser": ("programmes/JUGER_SUR_8_CRITERES.py", '        if banc.est_le_mot_de_l_objectif_aucun(fiche.get("tp")):', "        if False:"),
    # L'ACHAT À PRIX FIXÉ (A-1666, 27-12-2026)
    "W01 acheté à l'ouverture": (MP, '        pe = vente["prix_d_achat"]\n', ""),
    "W02 l'ouverture déjà dessous ignorée": (MP, '    if b["open"] <= fixe:\n        return b["open"]\n', ""),
    "W03 acheté même si le prix n'est pas touché": (MP, 'return fixe if b["low"] <= fixe else None', "return fixe"),
    "W04 touché pile refusé": (MP, 'return fixe if b["low"] <= fixe else None', 'return fixe if b["low"] < fixe else None'),
    "W05 le prix compté sous la clôture du jour même": (MP, 'achat.prix(serie[j - 1]["close"])', 'achat.prix(serie[j]["close"])'),
    "W06 le prix compté sous le plus bas du signal": (MP, 'achat.prix(serie[j - 1]["close"])', 'achat.prix(serie[j - 1]["low"])'),
    "W07 un ordre qui survit à un jour sans cours": (MP, '    if seances is not None and seance_d_echeance(seances, serie[j - 1]["date"], 1) != serie[j]["date"]:', "    if False:"),
    "W08 la vente accepte un objectif ou un stop": (MP, '    if "prix_d_achat" in vente and (objectif != float("inf") or stop != float("-inf")):', "    if False:"),
    "W09 la vente accepte un prix au-dessus de l'ouverture": (MP, '        if not 0.0 < pe <= serie[j]["open"]:', "        if False:"),
    "W10 5 % écrit dans le code": (CO, "return AchatAPrixFixe(p) if p > 0.0 else None", "return AchatAPrixFixe(5.0) if p > 0.0 else None"),
    "W11 le prix sans arrondi": (CO, 'return float("%.5f" % (cloture * (1.0 - self.pourcent / 100.0)))', "return cloture * (1.0 - self.pourcent / 100.0)"),
    "W12 le mot se laisse calculer": (CO, "__add__ = __radd__ = __sub__ = __rsub__ = _refuser\n", "__add__ = __radd__ = __sub__ = __rsub__ = lambda self, *a: 5.0\n"),
    "W13 la porte accepte un objectif ou un stop": (JU, '        if not (est_le_mot_du_stop_aucun(fiche.get("sl")) and (', "        if False and (True or ("),
    "W14 le jeu oublie le prix fixé": (JU, "bareme, recu, seances=_cal, achat=_achat)", "bareme, recu, seances=_cal)"),
    "W15 l'empreinte ne voit pas le pourcentage": (JU, '            moment_d_achat(fiche["entree"].strip()),', '            str(moment_d_achat(fiche["entree"].strip()))[:9],'),
    "W16 le soir accepte": (JU, "        raise ValueError(MOTIF_PRIX_FIXE_AU_SOIR)\n", "        pass\n"),
    "W17 le juge tire des jours au hasard à l'ouverture": (JU, "            raise ValueError(MOTIF_PRIX_FIXE_SANS_HASARD)", "            pass"),
    "W18 l'étalon tire quand même": ("programmes/MODULE_JUGEMENT.py", '    if getattr(entree, "achat_a_prix_fixe", None) is not None:', "    if False:"),
    "W19 le hasard achète à l'ouverture": (C2_, '        sup["achat"] = achat\n', "        pass\n"),
    "W20 la mémoire du hasard mélange les achats": (C2_, "memoire.setdefault((tp, sl, h, bareme, achat), {})", "memoire.setdefault((tp, sl, h, bareme), {})"),
    "W21 la revente au hasard part de l'ouverture": (C2_, '**({} if achat is None else {"achat": achat})', "**{}"),
    "W22 la raison du hasard se perd": (C2_, '    if meteo["ne_prouve_rien"]:', "    if False:"),
    "W23 le jeu ignore le prix de la version": (JV, '"reglages_signal", "entree")\n', '"reglages_signal")\n'),
    "W24 fusion fausse acceptée": (JV, '    if "entree" in version and (', "    if False and ("),
    "W25 la version jugée garde le prix de la mère": (EN, 'for c in ("reglages_signal", "entree") if c in v)', 'for c in ("reglages_signal",) if c in v)'),
    "W26 la porte du juge oublie l'achat": (JF, "    achat = JS.achat_de_la_fiche(fiche)", "    achat = None"),
    "W41 la porte tire à l'ouverture": (JF, 'lecture, jeu["recu"], achat=jeu.get("achat"))\n', 'lecture, jeu["recu"])\n'),
    "W42 la porte revend depuis l'ouverture": (JF, 'mod_pos, lecture, jeu["recu"], achat=jeu.get("achat")),', 'mod_pos, lecture, jeu["recu"]),'),
    "W27 PREPARER : la ligne reste non jouable": (PR, '        if p == "entree" and achat is not None:', "        if False:"),
    "W28 PREPARER : le voisinage ignoré": (PR, "achat, voisinage.get(ACHAT_AU_VOISINAGE))", "achat, None)"),
    "W29 PREPARER : les stops de la grille commune restent": (PR, '            if p == "sl" and achat is not None and len(ecrites) > 1', '            if False and len(ecrites) > 1'),
    "W30 PREPARER : une ligne ignorée pour les autres fiches": (PR, '    if COMMUN.lire_achat_a_prix_fixe(fiche.get("entree")) is not None:   # pour', "    if True:   # pour"),
    "W31 DECLINER : le prix non validé passe": (DE, " \\\n                and not est_l_achat_a_prix_fixe(l):", ":"),
    "W32 DECLINER : la ligne peut manquer": (DE, " is not None and ACHAT not in params:", " is not None and False:"),
    "W33 DECLINER : la ligne peut être non jouable": (DE, '            if j != "OUI":\n                motifs.append("ligne « %s » : un achat', '            if False:\n                motifs.append("ligne « %s » : un achat'),
    "W34 DECLINER : stop ou objectif croisés": (DE, "    if COMMUN.prix_fixe_avec_seuil(lignes):", "    if False:"),
    "W35 DECLINER : un prix non déclaré passe": (DE, "        if ACHAT in v:   #", "        if False:   #"),
    "W36 DECLINER : le prix n'est pas croisé": (DE, "FACULTATIFS + (ACHAT,) + tuple(", "FACULTATIFS + tuple("),
    "W37 la fiche complète tait le prix": (FC, "    if achat:\n", "    if False:\n"),
    "W38 le témoin joue une règle à prix fixé": (MT, '    if COMMUN.lire_achat_a_prix_fixe((f or {}).get("entree")) is not None:', "    if False:"),
    "W39 le juge à 8 critères joue avant de refuser": ("programmes/JUGER_SUR_8_CRITERES.py", '        if banc.lire_achat_a_prix_fixe(fiche.get("entree")) is not None:', "        if False:"),
    "W43 une position calculée parmi les ordres passés": (FC, 'fixe = COMMUN.lire_achat_a_prix_fixe(v.get("entree")) is not None', "fixe = False"),
    "W44 non mesuré écrit zéro": (FC, '{"operations": C.NON_MESURE_A_PRIX_FIXE} if ops is None', '{"operations": 0} if ops is None'),
    "W45 le message court tait la raison": (FC, "        if a_prix_fixe(m):\n            o.append(UNE_POSITION_A_PRIX_FIXE)\n            if v[", "        if a_prix_fixe(m):\n            if v["),
    "W46 le détail tait la raison": (FC, "            o.append(UNE_POSITION_A_PRIX_FIXE)\n            continue\n", "            continue\n"),
    "W47 un classement en une position, sans mesure": (FC, "rangs = list(cinq) if a_prix_fixe(fiches[0][2][C.UN_JETON]) else classer(", "rangs = classer("),
    "W48 la liste cherche un nombre": ("programmes/JOUER_UNE_LISTE_DE_REGLES.py", ' else "non mesuré" if x == C.NON_MESURE_A_PRIX_FIXE', ""),
    "W49 la fourchette vide se lit « période trop courte »": (FC, '"departs_perdants_pct"), C.NON_MESURE_A_PRIX_FIXE), duree_ans=a)', '"departs_perdants_pct"), None), duree_ans=a)'),
    "W50 le prix permis lu dans le fichier des versions": (DE, "[normaliser(ACHAT, str((fiche or {}).get(ACHAT) or \"\"))]) if x is not None]", "[normaliser(ACHAT, x.get(ACHAT, \"\")) for x in versions if (x.get(\"version_de_la_fiche\") or \"\").strip()]) if x is not None]"),
    "W51 JOUER ne donne pas la fiche du registre": (JV, "versions_hors_de_la_declaration(versions, grille, fiche),\n", "versions_hors_de_la_declaration(versions, grille),\n"),
    "W52 l'achat perdu entre le jeu de l'examen et le hasard": (JF, '"achat": prep.get("achat"), ', ""),
    "W53 la moulinette revend au hasard depuis l'ouverture": (JV, 'achat=getattr(entree, "achat_a_prix_fixe", None)', "achat=None"),
    "W54 la moulinette tire au hasard à l'ouverture": (JV, "achat=J.achat_de_la_fiche(fusion))", "achat=None)"),
    "W55 la carte ne reçoit pas l'achat des versions": (JF, " if _ent else lignes\n", " if False else lignes\n"),
    "W56 un voisin pris à un autre pourcentage": (AV, '"quand_jouer", "reglages_signal", "entree")}', '"quand_jouer", "reglages_signal")}'),
    "W57 la porte refuse le prix fixé vendu sous la moyenne": (JU, 'or lire_vente_sur_signal(fiche.get("tp")) is not None)):', 'or getattr(lire_vente_sur_signal(fiche.get("tp")), "regle", None) in ("moyenne", "plus haut", "RSI 2"))):'),
    "W40 le catalogue refuse encore ce moment d'achat": ("programmes/TENIR_LE_CATALOGUE_DES_IDEES.py", " | {COMMUN.MOMENT_DU_PRIX_FIXE}", ""),
}

CODE = r'''
import contextlib, csv, datetime, hashlib, io, itertools, json, os, random, shutil, sys, tempfile
from fractions import Fraction
sys.path.insert(0, "programmes")
import COMMUN, MODULE_POSITIONS as P, JUGE_DES_STRATEGIES as B, MODULE_CONTROLE_2_DU_HASARD as C2
import CONTRATS_DES_FICHIERS as K, JOUER_LES_VERSIONS as JV, FAIRE_LA_FICHE_COMPLETE as FC, VERIFIER_LA_CHAINE as VC
import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PR, DECLINER_LES_STRATEGIES as DE
import MODULE_SIGNAL_RSI2_CONNORS as R2, MODULE_SIGNAL_RSI2_HAUSSE_TENUE as HT
S, A, V = COMMUN.STOP_AUCUN, COMMUN.HORIZON_AUCUNE, COMMUN.lire_vente_sur_signal
VENTES = ["clôture > MM5", "clôture > MM10", "clôture = plus haut de 7", "RSI2 > 65", "RSI2 > 70", "RSI2 > 75"]
res = {}
def cas(nom):
    """Joue un cas ; une exception le rend rouge. [rend: 1] [sort: non]"""
    def deco(f):
        """Lance f et note son rendu. [rend: 1] [sort: non]"""
        try:
            ok, det = f()
        except Exception as e:
            ok, det = False, "lève %s : %s" % (type(e).__name__, e)
        res[nom] = [bool(ok), str(det)[:400]]
        return f
    return deco
def b(d, o, c=None):
    """Une séance de janvier 2026. [rend: 1] [sort: non]"""
    c = o if c is None else c
    return {"date": "2026-01-%02d" % d, "open": float(o), "high": float(max(o, c)), "low": float(min(o, c)), "close": float(c), "volume": 1000}
def vente(s, j, t, sl=S, h=A, fin="vendre", **k):
    """(motif, date, prix) d'une vente. [rend: 1] [sort: non]"""
    r = P.vendre(s, j, {"tp": V(t), "sl": sl, "horizon": h}, fin, **k)
    return r and (r["motif"], r["date_sortie"], r["px"])
REELS = {}
for l in csv.DictReader(open("donnees/cours_maitre.csv", encoding="utf-8-sig")):
    REELS.setdefault(l["valeur"], []).append(l)
FLOTTANTS = {v: [dict(x, **{c: float(x[c]) for c in ("open", "high", "low", "close")}) for x in s] for v, s in REELS.items()}
FICHES = K.fiches_du_registre(K.REGISTRE_DES_STRATEGIES)
TENUE = {"periode": 2, "seuil": 5, "tendance": 200, "achat": "etat", "seances_au_dessus": 1}
FICHE = dict(FICHES["CONNORS-RSI2-LIVRE"], id="EPREUVE-TENUE", module_signal="programmes/MODULE_SIGNAL_RSI2_HAUSSE_TENUE.py",
             fonction_signal="signaux_rsi2_hausse_tenue", reglages_signal=json.dumps(TENUE))
VOIS = {r["parametre"]: r for r in csv.DictReader(open("donnees/combinatoires/VOISINAGE.csv", encoding="utf-8"))}
def voisinage(**listes):
    """Le voisinage commun plus des lignes ; « signal_x » se lit « signal.x ». [rend: 1] [sort: non]"""
    d = dict(VOIS)
    for p, l in listes.items():
        p = p.replace("signal_", "signal.", 1) if p.startswith("signal_") else p
        d[p] = dict(d.get(p, {"unite": "", "raison": "épreuve"}), liste=l)
    return d
def valides(lignes):
    """Le tableau validé, ramené à un seul stop, une durée, un moment. [rend: 1] [sort: non]"""
    un = {"sl": "sans stop", "horizon": "aucune", "quand_jouer": "toujours"}
    return [dict(l, valide_par="Jean-Luc le 25-12-2026" if l["jouable"] == "OUI" else "", valeurs_a_essayer=un.get(l["parametre"], l["valeurs_a_essayer"])) for l in lignes]
def tableau(fiche=FICHE, **listes):
    """Le tableau validé et ses manques. [rend: 2] [sort: non]"""
    lignes, manques = PR.preparer(fiche, voisinage(**listes), "E01", "2026-12-25 15h00 Paris", set())
    return valides(lignes), manques
GRILLE = dict(vente_sur_signal=";".join(VENTES), signal_seuil="10;5;2;1", signal_tendance="100;150;200", signal_seances_au_dessus="1;20;50;100")

@cas("F01 le mot de chaque vente : lu exactement, écrit pareil, jamais deviné ; la table du calcul a les mêmes règles")
def _():
    lus = [str(V(x)) for x in VENTES + ["  Cloture = Plus Haut  de 7 ", "rsi2>65", "RSI 2 > 65"]]
    non = [V(x) for x in ("plus haut de 7", "clôture = plus haut de 1", "RSI2 > 0", "RSI2 > 100", "RSI14 > 70", "RSI2 < 65", "RSI2 >= 65", "RSI2 > 65,5", "clôture > plus haut de 7")]
    distinctes = len({V(x) for x in VENTES} | {V("clôture = plus haut de 10")})
    lever = []
    for f in (lambda: COMMUN.VenteSurSignal(7, "inconnue"), lambda: COMMUN.VenteSurSignal(1, COMMUN.PLUS_HAUT), lambda: COMMUN.VenteSurSignal(True)):
        with contextlib.suppress(ValueError):
            f(); lever.append(1)
    ok = lus == VENTES + ["clôture = plus haut de 7", "RSI2 > 65", "RSI2 > 65"] and non == [None] * 9 and distinctes == 7 and not lever and V("RSI2 > 65") != V("clôture = plus haut de 65") \
        and V("clôture > MM5").periode == 5 and not hasattr(V("RSI2 > 65"), "periode")
    return ok and set(P.SIGNAUX_DE_VENTE) == set(COMMUN.FAMILLES_DE_VENTE_SUR_SIGNAL), (lus, non, distinctes, lever)

@cas("F02 Safran, avril 2025, calculé à la main : la date et le prix de chaque vente")
def _():
    s = FLOTTANTS["SAFRAN"]
    d = [x["date"] for x in s]
    j, i = d.index("2025-04-07"), d.index("2025-04-16")
    c = [x["close"] for x in s]
    # à la main, au 15-04 : clôture 215,5 ; les dix dernières font 2152,1 (moyenne 215,21) ; les six d'avant plafonnent à 212,0
    k = d.index("2025-04-15")
    main = c[k] == 215.5 and round(sum(c[k - 9:k + 1]), 6) == 2152.1 and max(c[k - 6:k]) == 212.0
    # RSI du 15-04, à la main : chaque variation compte deux fois moins que la suivante. Hausses 4,7/2 + 6,1/4 + 11,5/16 + 10,1/64
    # = 4,7516 ; baisses 7,3/8 + 10,9/32 + 17/128 + 14,9/256 + 11,2/512 = 1,4660 ; 100 x 4,7516 / 6,2176 = 76,4 : au-dessus de 75
    h, bb = 4.7 / 2 + 6.1 / 4 + 11.5 / 16 + 10.1 / 64, 7.3 / 8 + 10.9 / 32 + 17 / 128 + 14.9 / 256 + 11.2 / 512
    main = main and 76.3 < 100 * h / (h + bb) < 76.5
    un = [vente(s, j, t) for t in VENTES]
    deux = [vente(s, i, t) for t in VENTES[2:]]
    ok = un == [("SIGNAL", "2025-04-11", 213.9)] + [("SIGNAL", "2025-04-16", 214.9)] * 5
    # acheté le 16-04 (RSI du soir 65,8) : vendu dès le 17 au seuil 65 ; à 70 et 75, comme au plus haut de 7, après le 23-04 (219,4)
    return main and ok and deux == [("SIGNAL", "2025-04-24", 219.4), ("SIGNAL", "2025-04-17", 214.3), ("SIGNAL", "2025-04-24", 219.4), ("SIGNAL", "2025-04-24", 219.4)], (main, un, deux)

@cas("F03 tous les achats possibles des vrais cours, cinq ventes : mêmes dates et prix qu'un second calcul, en fractions exactes")
def _():
    n, faux, motifs = 0, [], {}
    for v, s in FLOTTANTS.items():
        ex = [Fraction(x["close"]) for x in REELS[v]]
        def rsi(k):
            """RSI de Wilder, écrit autrement : une somme pondérée par des demis. [rend: 1] [sort: non]"""
            h = q = Fraction(0)
            for m in range(max(1, k - 45), k + 1):      # les deux premières variations pèsent pareil : la moyenne de départ
                e, w = ex[m] - ex[m - 1], Fraction(1, 2 ** (k - max(m, 2) + 1))
                h, q = (h + e * w, q) if e > 0 else (h, q - e * w)
            return None if h + q == 0 else 100 * h / (h + q)
        s = s[:260]
        ex = ex[:260]
        r = [rsi(k) if k >= 2 else None for k in range(len(s))]
        regles = {"clôture > MM10": [k >= 9 and ex[k] * 10 > sum(ex[k - 9:k + 1]) for k in range(len(s))],
                  "clôture = plus haut de 7": [k >= 6 and all(ex[k] >= ex[m] for m in range(k - 6, k)) for k in range(len(s))]}
        for t in (65, 70, 75):
            regles["RSI2 > %d" % t] = [x is not None and x > t for x in r]
        for t, oui in regles.items():
            for j in range(0, len(s) - 1, 3):
                k = next((k for k in range(j, len(s)) if oui[k]), None)
                a = ("FIN_DES_DONNEES", s[-1]["date"], s[-1]["close"]) if k is None or k + 1 == len(s) else ("SIGNAL", s[k + 1]["date"], s[k + 1]["open"])
                n += 1
                motifs[a[0]] = motifs.get(a[0], 0) + 1
                if vente(s, j, t) != a:
                    faux.append((v, t, s[j]["date"]))
    return n > 15000 and motifs["SIGNAL"] > 15000 and not faux, "%d achats, %s, %d faux %s" % (n, motifs, len(faux), faux[:3])

@cas("F04 la mémoire du lissage : la vente ne dépend ni du début ni de la fin de la série reçue, et traverse un trou")
def _():
    s = FLOTTANTS["SAFRAN"]
    ref = [vente(s, j, "RSI2 > 70") for j in range(200, 300)]
    debut = [vente(s[100:], j - 100, "RSI2 > 70") for j in range(200, 300)]
    fin = [vente(s[:400], j, "RSI2 > 70") for j in range(200, 300)]
    # un trou après la 4e séance : pour la vente, le RSI continue (43,3 au 22-01) ; pour l'achat, il repart de zéro (33,3)
    q = [b(1, 100), b(2, 90), b(3, 80), b(4, 70), b(20, 72), b(21, 60), b(22, 66), b(23, 67)]
    c = [x["close"] for x in q]
    entier, coupe = R2.rsi_wilder(c, 2)[6], R2.rsi_wilder(c[4:], 2)[2]
    trou = (round(entier, 2), round(coupe, 2), vente(q, 3, "RSI2 > 40"))
    return ref == debut == fin and trou == (43.33, 33.33, ("SIGNAL", "2026-01-23", 67.0)), (ref == debut, ref == fin, trou)

@cas("F05 les bords : pile au seuil, égalité au plus haut, cours immobile, historique court, signal du dernier jour, séance d'achat")
def _():
    s = [b(i + 1, c) for i, c in enumerate((10, 11, 10, 11, 12))]            # RSI : 50, 75 pile, 87,5 (à la main)
    pile = R2.rsi_wilder([x["close"] for x in s], 2)[2:] == [50.0, 75.0, 87.5]
    a = vente(s + [b(6, 13)], 3, "RSI2 > 75"), vente(s + [b(6, 13)], 3, "RSI2 > 74")
    egal = [b(i + 1, c) for i, c in enumerate((9, 12, 10, 11, 12, 8))]
    e = vente(egal, 3, "clôture = plus haut de 4"), vente([b(i, 100) for i in range(1, 9)], 5, "clôture = plus haut de 7"), vente([b(i, 100) for i in range(1, 9)], 5, "RSI2 > 65")
    court = vente([b(1, 10), b(2, 11), b(3, 12), b(4, 13)], 0, "clôture = plus haut de 3"), vente([b(1, 10), b(2, 11), b(3, 12), b(4, 13)], 0, "RSI2 > 65")
    dernier = [vente(s, 3, t, fin=f, sl=.2, h=9) for t in ("clôture = plus haut de 5", "RSI2 > 75") for f in ("vendre", "garder")]
    ok = a == (("SIGNAL", "2026-01-06", 13.0), ("SIGNAL", "2026-01-05", 12.0)) and e == (("SIGNAL", "2026-01-06", 8.0), ("SIGNAL", "2026-01-08", 100.0), ("FIN_DES_DONNEES", "2026-01-08", 100.0))
    return pile and ok and court == (("SIGNAL", "2026-01-04", 13.0),) * 2 and dernier == [("FIN_DES_DONNEES", "2026-01-05", 12.0), None] * 2, (pile, a, e, court, dernier)

r_ = random.Random(25122026)
jours = [str(datetime.date(2024, 1, 2) + datetime.timedelta(days=k)) for k in range(530) if (datetime.date(2024, 1, 2) + datetime.timedelta(days=k)).weekday() < 5]
FICTIFS = {}
for v in ("BOUYGUES", "SAFRAN"):
    x, FICTIFS[v] = 100.0, []
    for d in jours:
        o = x * (1 + r_.gauss(0, .006)); x = o * (1.0006 + r_.gauss(0, .012))
        FICTIFS[v].append({"date": d, "open": o, "high": max(o, x) * 1.004, "low": min(o, x) * .996, "close": x, "volume": 1000})
MN = {"EN": "BOUYGUES", "SAF": "SAFRAN"}

@cas("F06 le jour au hasard : chaque vente a sa mémoire, revendue par la même règle")
def _():
    mem, dates, faux, vus = {}, P.calendrier_des_seances(FICTIFS), 0, []
    e = {t: C2.mecanique_du_tirage(B, FICTIFS, V(t), .10, A, P, None, None, None, mem, seances=dates)[0] for t in VENTES + ["clôture = plus haut de 65"]}
    for j in range(60, 330, 6):
        ligne = []
        for t in e:
            o, seul = e[t]("SAFRAN", j), B.jouer_une_entree("SAFRAN", FICTIFS["SAFRAN"], j, V(t), .10, A, P, None, seances=dates)
            faux += (seul["date_sortie"], seul["px"]) != (o["date_sortie"], o["px"])
            ligne.append(o["date_sortie"])
        vus.append(tuple(ligne))
    differents = all(any(x[p] != x[q] for x in vus) for p in range(6) for q in range(p))
    return not faux and differents and len([k for k in mem if isinstance(k, tuple) and len(k) == 4]) == 7, (faux, differents, len(mem))

@cas("F07 les séances de suite : à 1, le signal du livre à l'identique ; au-delà, un second calcul ; rien ne lit l'avenir")
def _():
    n, faux, tot = 0, [], {}
    for v, s in list(FLOTTANTS.items()) + list(FICTIFS.items()):
        c = [x["close"] for x in s]
        for seuil, mm, suite in ((10, 100, 1), (10, 200, 20), (25, 50, 20), (25, 20, 50), (25, 20, 3)):
            livre = R2.signaux_rsi2(s, 2, seuil, mm, "etat")
            lu = HT.signaux_rsi2_hausse_tenue(s, 2, seuil, mm, "etat", suite)
            attendu = livre if suite == 1 else [x for x in livre if x["i"] - suite + 1 >= mm - 1 and all(c[k] > sum(c[k - mm + 1:k + 1]) / mm for k in range(x["i"] - suite + 1, x["i"] + 1))]
            n += len(livre); tot[suite] = tot.get(suite, 0) + len(lu)
            if lu != attendu:
                faux.append((v, seuil, mm, suite))
            m = HT.memoire_signaux_rsi2_hausse_tenue(2, seuil, mm, "etat", suite)
            for x in lu[-3:]:
                if x["i"] + 1 >= m and [y["i"] for y in HT.signaux_rsi2_hausse_tenue(s[x["i"] + 1 - m:x["i"] + 1], 2, seuil, mm, "etat", suite)][-1:] != [m - 1]:
                    faux.append(("mémoire", v, suite))
    lever = 0
    for z in ({"seances_au_dessus": 0}, {"seances_au_dessus": True}, {"seances_au_dessus": 20, "tendance": 0}, {"seuil": 200}, {"seances_au_dessus": 2.5}):
        try:
            HT.signaux_rsi2_hausse_tenue([], **dict(TENUE, **z))
        except ValueError:
            lever += 1
    exemple = [[x["i"] for x in HT.signaux_rsi2_hausse_tenue([{"close": z} for z in (10, 9, 11, 12, 14, 13)], 2, 99, 2, "etat", k)] for k in (1, 2, 3)]
    return n > 3000 and min(tot.values()) > 20 and not faux and lever == 5 and exemple == [[2, 3, 4], [3, 4], [4]], (n, tot, faux[:4], lever, exemple)

@cas("F08 sans ligne « signal. », rien ne change : tableau et combinatoire de six fiches, à l'octet, empreinte prise avant ce lot")
def _():
    h = hashlib.sha256()
    codes = {(l.get("mnemonique") or "").strip().upper() for l in csv.DictReader(open([x for x in __import__("glob").glob("donnees/REFERENTIEL_VALEURS*.csv")][0], encoding="utf-8-sig")) if not (l.get("hors_univers") or "").strip()} - {""}
    for f in ("CONNORS-RSI2-SOUS5", "CONNORS-RSI2-LIVRE", "IND-001-RETEST", "IND-003-RETEST", "FORCE-REL-252", "C5E10-QA-V1"):
        lignes, manques = PR.preparer(FICHES[f], VOIS, "E01", "h", codes)
        h.update(json.dumps([lignes, manques], ensure_ascii=False).encode())
        lignes = [dict(l, prepare_le="2026-12-25", valide_par="Jean-Luc le 25-12-2026" if l["jouable"] == "OUI" else "") for l in lignes]
        h.update(json.dumps([DE.verifier(lignes, FICHES[f], codes), DE.decliner(lignes)], ensure_ascii=False).encode())
    return h.hexdigest()[:16] == "37e2dd581ba1b58c", h.hexdigest()[:16]

@cas("F09 PREPARER : la grille du temps 2, chaque réglage du signal montré, valeur de la fiche ajoutée, refus nommés")
def _():
    t, manques = tableau(**GRILLE)
    par = {l["parametre"]: l for l in t}
    vus = {p: (par[p]["jouable"], par[p]["valeurs_a_essayer"]) for p in par if p.startswith("signal.") or p == "tp"}
    attendu = {"tp": ("OUI", "RSI2 > 65;RSI2 > 70;RSI2 > 75;clôture = plus haut de 7;clôture > MM10;clôture > MM5"), "signal.periode": ("NON", ""), "signal.seuil": ("OUI", "10;5;2;1"),
               "signal.tendance": ("OUI", "100;150;200"), "signal.achat": ("NON", ""), "signal.seances_au_dessus": ("OUI", "1;20;50;100")}
    ajout = {l["parametre"]: l for l in tableau(signal_seuil="10;2")[0]}["signal.seuil"]["valeurs_a_essayer"]
    refus = [len(tableau(**x)[1]) for x in ({"signal_seuill": "10"}, {"signal_seuil": "10;5,5"}, {"signal_seuil": "5;5.0"}, {"signal_seuil": ""}, {"vente_sur_signal": "clôture > MM5;RSI2 > 200"})]
    ok = vus == attendu and not manques and PR.nombre_de_versions(t) == 288 and ajout == "5;10;2" and refus == [1] * 5 and not any(p.startswith("duree_c") for p in par)
    return ok, (manques, vus, PR.nombre_de_versions(t), ajout, refus)

@cas("F10 DECLINER : refuse avant le jeu un nom inconnu, une valeur ou une combinaison que le signal refuserait, un tableau qui ment")
def _():
    t, _m = tableau(**GRILLE)
    change = lambda p, **z: [dict(l, **z) if l["parametre"] == p else l for l in t]
    mauvais = [change("signal.seuil", valeurs_a_essayer="5;200"), change("signal.tendance", valeurs_a_essayer="200;0"), change("signal.seuil", parametre="signal.seuill"),
               change("signal.periode", valeur_fiche="3"), change("signal.seuil", valeur_fiche="10"), change("signal.seuil", valide_par=""), [l for l in t if l["parametre"] != "signal.achat"],
               change("signal.seuil", valeurs_a_essayer="10;2"), change("signal.seuil", valeurs_a_essayer="5;5.0")]
    en_trop = DE.verifier(t + [dict(change("signal.periode", parametre="signal.seuill")[[l["parametre"] for l in t].index("signal.periode")])], FICHE, set())
    return DE.verifier(t, FICHE, set()) == [] and len(en_trop) == 1 and "pas de réglage « seuill »" in en_trop[0] and all(DE.verifier(x, FICHE, set()) for x in mauvais), [(DE.verifier(x, FICHE, set()) or ["RIEN"])[0][:90] for x in [t] + mauvais]

def versions_de(**listes):
    """Les versions d'une grille. [rend: 2] [sort: non]"""
    return DE.decliner(tableau(**listes)[0], FICHE)

@cas("F11 288 versions, 288 empreintes ; celle de la fiche garde son texte et son empreinte ; fusion relue sans écart")
def _():
    col, vs = versions_de(**GRILLE)
    lire = B.lire_module_du_jour(".")
    emp = [JV.empreinte_de_la_version(B, FICHE, v, lire) for v in vs]
    marque = [v for v in vs if v["version_de_la_fiche"]]
    ecarts = sum(bool(JV.controler_fusion(B, JV.fusionner(FICHE, v), v)) for v in vs)
    faux = JV.controler_fusion(B, dict(JV.fusionner(FICHE, vs[0]), reglages_signal=FICHE["reglages_signal"]), vs[0])
    refus = JV.refus_des_versions(K, B, P, ".", dict(FICHE, univers="SAF"), [dict(v, univers="SAF") for v in vs[:3]])
    ok = len(vs) == len(set(emp)) == len({v["id_version"] for v in vs}) == 288 and len(marque) == 1 and marque[0]["reglages_signal"] == FICHE["reglages_signal"] \
        and JV.empreinte_de_la_version(B, FICHE, marque[0], lire) == B.empreinte_des_reglages(FICHE, lire)[0] and not ecarts and len(faux) == 1 and refus == []
    return ok and col[-3:] == ["reglages_signal", "versions_dans_l_essai", "version_de_la_fiche"], (len(set(emp)), col, marque, ecarts, faux, refus)

@cas("F12 un réglage non nommé par la fiche (« achat » par défaut) varie, sans changer l'empreinte de la version identique")
def _():
    f = FICHES["CONNORS-RSI2-SOUS5"]
    lignes, m = PR.preparer(f, voisinage(signal_achat="passage;etat"), "E01", "2026-12-25 15h00 Paris", set())
    t = [dict(l, valide_par="Jean-Luc le 25-12-2026" if l["jouable"] == "OUI" else "") for l in lignes]
    vs = DE.decliner(t, f)[1]
    marque = [v for v in vs if v["version_de_la_fiche"]]
    lire = B.lire_module_du_jour(".")
    ok = not m and DE.verifier(t, f, set()) == [] and len(vs) == 6300 and len(marque) == 1 and marque[0]["reglages_signal"] == f["reglages_signal"]
    return ok and JV.empreinte_de_la_version(B, f, marque[0], lire) == B.empreinte_des_reglages(f, lire)[0] and {v["reglages_signal"] for v in vs} == {f["reglages_signal"], '{"periode": 2, "seuil": 5, "tendance": 200, "achat": "etat"}'}, (m, len(vs), marque)

@cas("F13 le jeu : deux versions qui ne diffèrent que par le signal n'achètent pas aux mêmes dates ; chacune achète là où SON signal le dit")
def _():
    _c, vs = versions_de(signal_seuil="30;5;10", signal_tendance="20;200", signal_seances_au_dessus="1;5")
    f0, vus = dict(FICHE, periode="2024-01-02 -> 2026-06-01"), {}
    for v in vs:
        f = JV.fusionner(f0, dict(v, univers="EN,SAF"))
        ops, inconnus = B.jouer(f, FICTIFS, MN, B.signal_de_la_fiche(".", f), P)
        g = json.loads(v["reglages_signal"])
        attendu = sorted((w, s[x["i"]]["date"]) for w, s in FICTIFS.items() for x in HT.signaux_rsi2_hausse_tenue(s, **g) if x["i"] + 1 < len(s))
        vus[v["reglages_signal"]] = (sorted((o["valeur"], o["date_signal"]) for o in ops), attendu)
    joues = {k: tuple(a) for k, (a, _b) in vus.items()}
    return len(vs) == 12 and all(set(a) <= set(q) and len(q) - len(a) <= 2 for a, q in vus.values()) and len(set(joues.values())) >= 10, {k: len(a) for k, a in joues.items()}

@cas("F14 la déclaration datée : le signal varié sans être déclaré est refusé, valeur par valeur")
def _():
    _c, vs = versions_de(signal_seuil="10;5;2", signal_tendance="100;200")
    g = {"tp": ["clôture > MM5"], "sl": ["sans stop"], "horizon": ["aucune"], "univers": "COMPOSITION DU JOUR"}
    n = lambda **z: len(DE.versions_hors_de_la_declaration(vs, dict(g, **{"signal." + k: x for k, x in z.items()})))
    lus = (n(), n(seuil=[10, 5, 2]), n(seuil=[10, 5], tendance=[100, 200]), n(seuil=[10, 5.0, 2], tendance=[100, 200]))
    sans = [{k: x for k, x in v.items() if k != "reglages_signal"} for v in vs]
    return lus == (5, 3, 2, 0) and DE.versions_hors_de_la_declaration(sans, g) == [], lus

@cas("F15 le carnet : deux lancements qui ne diffèrent que par le signal, deux empreintes ; la même grille, une seule")
def _():
    import TENIR_LE_CARNET_DES_RESULTATS as TC
    e = lambda **z: TC.empreinte_des_reglages_du_lancement("a" * 16, versions_de(**z)[1])
    x = [e(signal_seuil="5;10"), e(signal_seuil="5;2"), e(signal_seuil="5;10"), e(signal_tendance="200;10")]
    return len(set(x)) == 3 and x[0] == x[2], x

@cas("F16 la version jugée porte SON signal au registre, et son empreinte est celle du jeu")
def _():
    import ENCHAINER_LA_MOULINETTE as EM
    d = tempfile.mkdtemp()
    try:
        reg = os.path.join(d, EM.REG); os.makedirs(os.path.dirname(reg)); shutil.copyfile(EM.REG, reg)
        with open(reg, encoding="utf-8-sig", newline="") as fh:
            champs = next(csv.reader(fh))
        with open(reg, "a", encoding="utf-8", newline="") as fh:
            csv.DictWriter(fh, champs, lineterminator="\n").writerow(FICHE)
        _c, vs = versions_de(signal_seuil="5;1", signal_seances_au_dessus="1;50")
        lire, faux = B.lire_module_du_jour("."), []
        for v in vs:
            EM.ajouter_la_fiche(d, FICHE["id"], "E01", v)
            f = K.fiches_du_registre(reg)[v["id_version"]]
            faux += [v["id_version"]] * (B.empreinte_des_reglages(f, lire)[0] != JV.empreinte_de_la_version(B, FICHE, v, lire))
        return len(vs) == 4 and not faux, faux
    finally:
        shutil.rmtree(d)

@cas("F17 la fiche complète : chaque vente en français, et les réglages de l'achat quand ils varient, jamais sinon")
def _():
    v = {"sl": "0.1", "horizon": "aucune", "quand_jouer": "toujours"}
    t = [FC.reglage(dict(v, tp=x))[0] for x in VENTES[1:4]]
    ok = ["moyenne des 10 dernières ou à" in t[0], "la plus haute des 7 dernières ou à" in t[1], "RSI sur 2 séances dépasse 65 ou à" in t[2]]
    deux = [FC.reglage(dict(v, tp="RSI2 > 65", reglages_signal=json.dumps(dict(TENUE, seances_au_dessus=n)))) for n in (1, 50)]
    return all(ok) and deux[0] != deux[1] and "seances au dessus 50" in " ".join(deux[1]) and "Réglages" not in " ".join(FC.reglage(dict(v, tp="0.04"))), (t, deux[1])

@cas("F18 la carte des voisins : seulement parmi les versions du même signal, lues par la porte dans la combinatoire")
def _():
    import AFFICHER_LE_VERDICT as AF, JUGER_UNE_FICHE as JF
    regl = [json.dumps(dict(TENUE, seuil=s)) for s in (5, 2)]
    lignes = [{"id_version": "S-E01-%04d" % n, "tp": tp, "sl": sl, "horizon": h, "univers": "AC", "operations_70": "10", "gain_net_euros_70": "1.00", "reglages_signal": g}
              for n, (g, tp, sl, h) in enumerate(itertools.product(regl, ("0.03", "0.04", "0.05"), ("0.02", "0.025", "0.03"), ("5", "10", "15")), 1)]
    juge = COMMUN.lire_reglages_du_voisinage_du_juge("donnees/combinatoires/VOISINAGE_DU_JUGE.csv")
    rang = {l["id_version"]: l["reglages_signal"] for l in lignes}
    c, r = AF.carte_des_reglages_voisins(lignes, "S-E01-0041", VOIS, juge)
    ok = c and c["trouves"] == 26 and {rang[x["id_version"]] for x in c["voisins"]} == {regl[1]}
    d = tempfile.mkdtemp()
    try:
        ch = VC.dossier(d, "S", "E01"); os.makedirs(ch); os.makedirs(d + "/donnees/combinatoires")
        for x in ("VOISINAGE.csv", "VOISINAGE_DU_JUGE.csv"):
            shutil.copyfile("donnees/combinatoires/" + x, d + "/donnees/combinatoires/" + x)
        for nom, l in (("comb.csv", lignes), ("res.csv", [{k: x for k, x in l.items() if k != "reglages_signal"} for l in lignes])):
            with open(os.path.join(ch, nom), "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, list(l[0])); w.writeheader(); w.writerows(l)
        VC.temoigner(ch, "1-decliner", "comb.csv"); VC.temoigner(ch, "2-assembler", "res.csv")
        vu = []
        AF.carte_des_reglages_voisins, vrai = (lambda l, *a: (vu.extend(l), vrai(l, *a))[1]), AF.carte_des_reglages_voisins
        try:
            JF.mesures_des_70_pour_l_affichage(d, {"id": "S-E01-0041", K.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: K.MARQUE_DE_MOULINETTE + " S E01"})
        finally:
            AF.carte_des_reglages_voisins = vrai
        porte = [l.get("reglages_signal") for l in vu] == [l["reglages_signal"] for l in lignes]
    finally:
        shutil.rmtree(d)
    return ok and porte, (r, c and c["trouves"], porte, len(vu))

@cas("F19 le tri : un nouvel essai qui varie le signal compte ses versions, et se voit refusé s'il ne rejoue pas l'essai d'avant")
def _():
    import TRIER_LES_VARIANTES as TR
    d = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(d, TR.DOSSIER_DES_DECLINAISONS))
        def poser(essai, **z):
            """Écrit le tableau d'un essai. [rend: 1] [sort: non]"""
            t = [dict(l, essai=essai) for l in tableau(**z)[0]]
            with open(os.path.join(d, TR.DOSSIER_DES_DECLINAISONS, "%s%s_%s.csv" % (TR.PREFIXE_DES_DECLINAISONS, FICHE["id"], essai)), "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, list(t[0])); w.writeheader(); w.writerows(t)
            return PR.nombre_de_versions(t)
        poser("E01", signal_seuil="5;10")
        n = poser("E02", signal_seuil="5;10;2")
        plus = TR.essais_de_l_idee_non_rejoues(d, FICHE["id"], ["E02"], n)
        n3 = poser("E02", signal_seuil="5;2")
        moins = TR.essais_de_l_idee_non_rejoues(d, FICHE["id"], ["E02"], n3)
        return n == 3 and plus == [] and len(moins) == 1 and "1 de ses versions manquent" in moins[0], (n, plus, moins)
    finally:
        shutil.rmtree(d)

@cas("F20 le soir refuse aussi les nouvelles ventes ; l'empreinte les distingue ; le contrat les admet au laboratoire")
def _():
    lire, refus = B.lire_module_du_jour("."), 0
    for t in VENTES:
        try:
            B.lecture_du_soir(".", dict(FICHE, tp=t, sl="-10%", horizon="20"))
        except ValueError as e:
            refus += "vendue sur signal" in str(e)
    e = {B.empreinte_des_reglages(dict(FICHE, tp=t), lire) for t in VENTES}
    m = [K.manques_du_contrat(dict(FICHE, tp=t), ".") for t in VENTES]
    return refus == 6 and len(e) == 6 and all(x[1] for x in e) and m == [[]] * 6, (refus, len(e), m)
@cas("F21 ce que PREPARER affiche : les valeurs à essayer comme avant, et les réglages du signal qui pourraient varier")
def _():
    d, s = tempfile.mkdtemp(), io.StringIO()
    try:
        with contextlib.redirect_stdout(s):
            code = PR.main([K.REGISTRE_DES_STRATEGIES, "CONNORS-RSI2-SOUS5", "donnees/combinatoires/VOISINAGE.csv", "E77", d])
    finally:
        shutil.rmtree(d)
    t = s.getvalue()
    return code == 0 and "essayer=2;3;4;5;6;7;8\n" in t and t.count("NON JOUABLE (A-542)") == 3 and t.count("NON JOUABLE (A-546)") == 2 \
        and "au voisinage) : periode 2 · seuil 5 · tendance 200 · achat passage" in t and "FABRIQUERA : 3150" in t, (code, t[:350])

@cas("F22 le voisinage : une ligne inconnue est refusée et nommée ; des ventes, pour une fiche à objectif, aussi ; le reste passe")
def _():
    m = lambda f, *noms: PR.preparer(f, dict(VOIS, **{n: {"liste": "RSI2 > 65", "unite": "", "raison": "épreuve"} for n in noms}), "E01", "h", set())[1]
    a_objectif, vendue = FICHES["CONNORS-RSI2-SOUS5"], FICHES["CONNORS-RSI2-LIVRE"]
    inconnus = {n: m(vendue, n) for n in ("Signal.seuil", "signal_seuil", "univers", "tP", "", "Vente_sur_signal")}
    ventes = m(a_objectif, PR.VENTES_AU_VOISINAGE)
    ok = all(len(x) == 1 and "« %s »" % n in x[0] and "ignorée" in x[0] for n, x in inconnus.items())
    return ok and len(ventes) == 1 and PR.VENTES_AU_VOISINAGE in ventes[0] and "ignorée" in ventes[0] and m(vendue, PR.VENTES_AU_VOISINAGE) == m(vendue) == m(a_objectif) == [], (inconnus, ventes)

@cas("F23 le témoin « comme le livre » lit chaque vente du livre pour ce qu'elle est, et refuse nommément objectif, stop ou durée")
def _():
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
    livre, dits = FICHES["CONNORS-RSI2-LIVRE"], []
    for change in ({"tp": "+4.0%"}, {"sl": "-5.0%"}, {"horizon": "10j"}):
        try:
            dits.append(str(MT.lire_la_regle(".", dict(livre, **change))[1]))
        except ValueError as e:
            dits.append("règle du livre" in str(e))
    lues = [str(MT.lire_la_regle(".", dict(livre, tp=t))[1]) for t in VENTES]
    return dits == [True] * 3 and lues == [str(MT.COMMUN.lire_vente_sur_signal(t)) for t in VENTES] and len(set(lues)) == len(VENTES), (dits, lues)
# ── LA VENTE À DATE FIXE, « SANS OBJECTIF » (A-1666, Jean-Luc le 27-12-2026 à 19h00) : AUCUN VRAI COURS, tout est inventé ─────
O = COMMUN.OBJECTIF_AUCUN
C102, C100 = FICHES["CONNORS-TROIS-BAISSES-LIVRE"], FICHES["CONNORS-FIN-DE-MOIS-LIVRE"]
MANUEL = "HIST_COURTAGE_SANS_TTF"
def dv(s, j, h=4, sl=S, fin="vendre", **k):
    """(motif, date, prix) d'une vente sans objectif. [rend: 1] [sort: non]"""
    r = P.vendre(s, j, {"tp": O, "sl": sl, "horizon": h}, fin, **k)
    return r and (r["motif"], r["date_sortie"], r["px"])
# quatre clôtures en baisse ou presque, puis l'achat. Signal le 5 au soir (trois baisses : 3, 4, 5) ; achat le 6 à 90 ; vente le 10 au soir
SEMAINE = [b(1, 100), b(2, 101), b(3, 101, 99), b(4, 99, 95), b(5, 95, 91), b(6, 90, 92), b(7, 93, 80), b(8, 81, 140), b(9, 139, 96), b(10, 97, 99), b(11, 120, 70), b(12, 60, 61)]

@cas("G01 calculé à la main : acheté le 6 à 90, vendu le 10 à la clôture, 99 ; ni +55 % ni −11 % en route ne vendent ; frais comptés")
def _():
    sg = B.signal_de_la_fiche(".", C102)
    signaux = [x["i"] for x in sg(SEMAINE)]
    # à la main : 100 000 / 90 = 1 111,1111 titres ; gain brut 1 111,1111 × 9 = 10 000,00 ; courtage 0,15 % de 100 000 et de 110 000 = 315,00
    o = B.jouer_une_entree("SAFRAN", SEMAINE, 5, O, S, 4, P, None, MANUEL)
    r = P.vendre(SEMAINE, 5, {"tp": O, "sl": S, "horizon": 4}, "vendre")
    ok = signaux[0] == 4 and (o["date_entree"], o["pe"], o["date_sortie"], o["px"], o["motif"]) == ("2026-01-06", 90.0, "2026-01-10", 99.0, "HORIZON")
    return ok and abs(o["frais"] - 315.0) < .01 and abs(o["net"] - o["dividende"] - 9685.0) < .01 and r["objectif"] is O and r["stop"] is S and str(r["objectif"]) == "sans objectif", (signaux, o, r)

@cas("G02 cours manquant le jour de la vente : vendu à la première ouverture qui suit ; manquant avant, le jour compte quand même")
def _():
    cal = ["2026-01-%02d" % d for d in range(1, 13)]
    sans = lambda *d: [x for x in SEMAINE if int(x["date"][-2:]) not in d]
    lus = [dv(sans(10), 5, seances=cal), dv(sans(10, 11), 5, seances=cal), dv(sans(8), 5, seances=cal), dv(sans(7, 8, 9), 5, seances=cal)]
    return lus == [("HORIZON", "2026-01-11", 120.0), ("HORIZON", "2026-01-12", 60.0), ("HORIZON", "2026-01-10", 99.0), ("HORIZON", "2026-01-10", 99.0)], lus

@cas("G03 position ouverte à la fin des cours : comptée à la dernière clôture ; achetée le dernier jour, pas jouée ; « garder » la garde")
def _():
    lus = [dv(SEMAINE[:8], 5), dv(SEMAINE[:6], 5), dv(SEMAINE[:8], 5, fin="garder"), dv(SEMAINE[:10], 5, fin="garder")]
    return lus == [("HORIZON", "2026-01-08", 140.0), None, None, ("HORIZON", "2026-01-10", 99.0)], lus

@cas("G04 avec un stop, le stop vend d'abord ; sans stop ni durée, refus ; un stop de 100 % ne sauve rien ; une durée suffit")
def _():
    stop = [dv(SEMAINE, 5, sl=.1), dv(SEMAINE, 5, h=A, sl=.1), dv(SEMAINE, 5, sl=1.0)]
    refus = []
    for sl in (S, 1.0):
        try:
            refus.append(dv(SEMAINE, 5, h=A, sl=sl))
        except ValueError as e:
            refus.append(COMMUN.MOTIF_NE_VENDRAIT_JAMAIS in str(e))
    f = lambda **z: dict(C102, id="EPREUVE-DATE", **z)
    porte = [(COMMUN.MOTIF_NE_VENDRAIT_JAMAIS in B.porte_0(f(**z))[1], B.porte_0(f(**z))[0]) for z in ({}, {"horizon": "aucune"}, {"horizon": "aucune", "sl": "-100%"}, {"horizon": "aucune", "sl": "-10%"})]
    contrat = [[x[0] for x in K.criteres_impossibles(f(**z), J=B)] for z in ({}, {"horizon": "aucune"}, {"horizon": "aucune", "sl": "-10%"})]
    return stop == [("SL", "2026-01-07", 81.0)] * 2 + [("HORIZON", "2026-01-10", 99.0)] and refus == [True, True] \
        and porte == [(False, True), (True, False), (True, False), (False, True)] and contrat == [[], ["A2"], []] and K.manques_du_contrat(C102, ".") == [] == K.manques_du_contrat(C100, "."), (stop, refus, porte, contrat)

@cas("G05 le mot : lu exactement, jamais deviné ; aucun calcul possible ; jamais un nombre")
def _():
    lus = [COMMUN.est_le_mot_de_l_objectif_aucun(x) for x in ("sans objectif", " Sans Objectif ", "sans_objectif", "aucun", "", None, "+1000%", "sans stop")]
    leves = 0
    for f in (lambda: float(O), lambda: 1 + O, lambda: O * 2, lambda: O > 0, lambda: 100 / O):
        with contextlib.suppress(TypeError):
            f(); leves -= 1
        leves += 1
    croise = [B.seuil_de_la_fiche_ou_aucun(dict(C102, tp="sans objectif"), "tp") is O]
    for champ, mot in (("sl", "sans objectif"), ("tp", "sans stop")):
        try:
            croise.append(B.seuil_de_la_fiche_ou_aucun(dict(C102, **{champ: mot}), champ))
        except ValueError:
            croise.append("refus")
    return lus == [True, True] + [False] * 6 and leves == 5 and croise == [True, "refus", "refus"], (lus, leves, croise)

@cas("G06 tous les achats de cours inventés et troués : mêmes ventes, jour et prix, qu'un second calcul")
def _():
    r, n, faux, motifs = random.Random(27), 0, [], {}
    cal = P.calendrier_des_seances(FICTIFS)
    for v, plein in FICTIFS.items():
        s = [x for x in plein if r.random() > .07]
        d = [x["date"] for x in s]
        for h in (1, 4, 9):
            for j in range(len(s)):
                fin = cal.index(d[j]) + h
                k = next((k for k in range(j, len(s)) if fin < len(cal) and d[k] >= cal[fin]), None)
                a = None if j == len(s) - 1 and k is None else ("HORIZON", d[-1], s[-1]["close"]) if k is None else ("HORIZON", d[k], s[k]["close" if d[k] == cal[fin] else "open"])
                n += 1
                motifs[a and (k is None, k is not None and d[k] != cal[fin])] = 1
                if dv(s, j, h, seances=cal) != a:
                    faux.append((v, h, d[j]))
    return n > 1500 and len(motifs) == 4 and not faux, (n, motifs, faux[:3])

@cas("G07 le juge entier, sur des cours inventés : signal pendant la détention joué si tout est joué, ignoré en une position ; frais ; pas de point mort")
def _():
    import MODULE_JUGEMENT as MJ
    f = dict(C102, univers="EN,SAF", periode="2024-01-02 -> 2026-06-01")
    sg = B.signal_de_la_fiche(".", f)
    ops = B.jouer(f, FICTIFS, MN, sg, P)[0]
    dates, faux = P.calendrier_des_seances(FICTIFS), 0
    for o in ops:
        i, k = dates.index(o["date_entree"]), dates.index(o["date_sortie"])
        s = {x["date"]: x for x in FICTIFS[o["valeur"]]}
        faux += not (k == min(i + 4, len(dates) - 1) and o["px"] == s[o["date_sortie"]]["close"] and o["pe"] == s[o["date_entree"]]["open"] and o["frais"] > 0 and o["motif"] == "HORIZON")
    attendus = sum(x["i"] + 2 < len(s) for s in FICTIFS.values() for x in sg(s))   # l'achat du tout dernier jour n'est pas joué
    chevauche = sum(p["valeur"] == q["valeur"] and p["date_entree"] < q["date_entree"] <= p["date_sortie"] for p in ops for q in ops)
    import MODULE_PARCOURS_A_UN_JETON as UJ
    pris = UJ.prendre_en_un_jeton([dict(o, cci=0.0) for o in ops], jours[0], UJ.ORDRE_R207BIS, ".")
    pris, ignores = pris["pris"], pris["ignores"]
    # une position à la fois ; un signal ignoré l'est toujours parce qu'une position était attendue ou ouverte ce soir-là
    seules = all(p["date_sortie"] <= q["date_signal"] for p, q in zip(pris, pris[1:])) and len(pris) + len(ignores) == len(ops) \
        and all(c == "jeton occupé" and any(p["date_signal"] <= o["date_signal"] < p["date_sortie"] for p in pris) for o, c in ignores)
    st, t = B.charger_module(B.trouver(".", "MODULE_STATISTIQUES"), "sta"), io.StringIO()
    with contextlib.redirect_stdout(t):
        B.juger(f, ops, FICTIFS, set(dates), MJ, st, P, mnemo=MN, mod_pos_sig=(sg,), racine=".")
    t = t.getvalue()
    bouge = [l.strip() for l in t.splitlines() if "MORT" in l or "VOISIN" in l or "ne bouge" in l or "NON RENDU" in l]
    ok = len(ops) == attendus > 60 and not faux and chevauche > 5 and 20 < len(pris) < len(ops) and seules
    dit = B.texte_point_mort_absent(O, .1), B.texte_point_mort_absent(O, S), "tp : sans objectif" in t, "EN ÉCHEC" in t
    return ok and "sans objectif" in dit[0] and "sans stop" in dit[1] and dit[2:] == (True, False), (len(ops), attendus, faux, chevauche, len(pris), seules, dit, bouge)

@cas("G08 le jour au hasard : revendu à la même date fixe, dans sa propre mémoire")
def _():
    mem, dates = {}, P.calendrier_des_seances(FICTIFS)
    e = [C2.mecanique_du_tirage(B, FICTIFS, t, S, h, P, None, None, None, mem, seances=dates)[0] for t, h in ((O, 4), (O, 9), (.04, 4))]
    lus = [[x("SAFRAN", j)["date_sortie"] for j in range(30, 300, 9)] for x in e]
    return lus[0] == [dates[j + 4] for j in range(30, 300, 9)] and lus[1] == [dates[j + 9] for j in range(30, 300, 9)] and lus[2] != lus[0] and len([k for k in mem if isinstance(k, tuple) and len(k) == 4]) == 3, lus[0][:3]

@cas("G09 PREPARER et DECLINER : l'exception ne vaut QUE sans objectif ni stop ; toute autre grille exige encore « aucune » ; aucune version sans vente")
def _():
    un = lambda **z: {p: {"liste": l, "unite": "", "raison": "épreuve", "pas": ""} for p, l in dict({"sl": "sans stop", "horizon": "4", "quand_jouer": "toujours"}, **z).items()}
    def lire(f, v):
        """(manques, motifs, versions) d'une grille. [rend: 3] [sort: non]"""
        lignes, m = PR.preparer(f, v, "E01", "2026-12-27 19h30 Paris", set())
        t = [dict(l, valide_par="Jean-Luc le 27-12-2026" if l["jouable"] == "OUI" else "") for l in lignes]
        return m, DE.verifier(t, f, set()), DE.decliner(t)[1]
    m, d, v = lire(C102, un())
    une = [(x["tp"], x["sl"], x["horizon"], x["quand_jouer"], bool(x["version_de_la_fiche"])) for x in v]
    deux = lire(C102, un(horizon="4;9"))
    # LA GRILLE COMMUNE, que l'enchaîneur fait toujours proposer : « aucune » en sort, dit dans la raison ; toutes ses versions vendent
    commune = PR.preparer(C102, VOIS, "E01", "h", set())
    durees = [l for l in commune[0] if l["parametre"] == "horizon"][0]
    commune = commune[1] == [] and "aucune" not in durees["valeurs_a_essayer"].split(";") and "4" in durees["valeurs_a_essayer"].split(";") and "« aucune » retirée" in durees["raison"] \
        and not COMMUN.combinaison_sans_vente(commune[0]) and lire(C102, un(horizon="4;aucune"))[2] == v
    menteur = [dict(l, valide_par="Jean-Luc le 27-12-2026" if l["jouable"] == "OUI" else "", valeurs_a_essayer="4;aucune" if l["parametre"] == "horizon" else l["valeurs_a_essayer"]) for l in PR.preparer(C102, un(), "E01", "2026-12-27", set())[0]]
    refus = {"écrit à la main": ([], DE.verifier(menteur, C102, set())), "une fiche à stop": lire(dict(C102, sl="-5%"), un(sl="5"))[:2], "à stop, grille commune": lire(dict(C102, sl="-5%"), VOIS)[:2],
             "un objectif": lire(dict(C102, tp="+4%"), dict(un(), tp={"liste": "4", "unite": "", "raison": "é"}))[:2], "un signal": lire(dict(C102, tp="clôture > MM5"), un())[:2]}
    dits = {k: (len(a), len(x), any(COMMUN.MOTIF_NE_VENDRAIT_JAMAIS in z for z in a + x)) for k, (a, x) in refus.items()}
    fusion = [JV.controler_fusion(B, JV.fusionner(C102, x), x) for x in v], len(JV.controler_fusion(B, dict(JV.fusionner(C102, v[0]), tp="0.04"), v[0]))
    ok = (m, d) == ([], []) and une == [("sans objectif", "sans stop", "4", "toujours", True)] and deux[:2] == ([], []) and len(deux[2]) == 2
    return ok and commune and fusion == ([[]], 1) and dits == {"écrit à la main": (0, 1, True), "une fiche à stop": (2, 1, False), "à stop, grille commune": (1, 1, True), "un objectif": (1, 1, False), "un signal": (1, 1, False)}, (m, d, une, commune, dits, fusion)

@cas("G09b DECLINER : l'exception vaut pour chaque version ; un objectif ou un signal écrit à la main à côté la fait tomber, la grille commune passe")
def _():
    base = [dict(l, valide_par="Jean-Luc le 27-12-2026" if l["jouable"] == "OUI" else "") for l in PR.preparer(C102, VOIS, "E01", "2026-12-27", set())[0]]
    avec = lambda tp: DE.soeurs_manquantes([dict(l, valeurs_a_essayer=tp) if l["parametre"] == "tp" else l for l in base], C102)
    lus = [avec(x) for x in ("sans objectif", "sans objectif;4;8", "sans objectif;clôture > MM5")]
    return DE.verifier(base, C102, set()) == [] and lus[0] == [] and [len(x) for x in lus[1:]] == [1, 1] and "4 ; 8" in lus[1][0] and "clôture > MM5" in lus[2][0], lus

@cas("G10 les tableaux du livre à date fixe : une seule version chacun, validés par Jean-Luc le 27-12-2026")
def _():
    vus = []
    for f in (C102, C100):
        l = list(csv.DictReader(open("donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_E01.csv" % f["id"], encoding="utf-8-sig")))
        v = DE.decliner(l)[1]
        vus.append((DE.verifier(l, f, set()), [(x["tp"], x["sl"], x["horizon"], x["quand_jouer"], x["univers"]) for x in v], {x["valide_par"] for x in l if x["jouable"] == "OUI"}))
    return vus == [([], [("sans objectif", "sans stop", "4", "toujours", "COMPOSITION DU JOUR")], {"Jean-Luc le 27-12-2026"})] * 2, vus

@cas("G11 l'empreinte distingue « sans objectif » ; le soir et le juge à 8 critères refusent par leur nom")
def _():
    lire = B.lire_module_du_jour(".")
    e = [B.empreinte_des_reglages(dict(C102, tp=t), lire) for t in ("sans objectif", "Sans  objectif".replace("  ", " "), "+4%", "clôture > MM5")]
    f, motifs = dict(C102, sl="-10%", horizon="20", univers="SAF", etat_vie="QA"), []
    try:
        B.lecture_du_soir(".", f); motifs.append("acceptée")
    except ValueError as x:
        motifs.append(str(x))
    motifs += [str(B.fiche_suivie(".", f, {"SAF": "SAFRAN"})[2]), " ; ".join(K.manques_du_contrat(f, "."))]
    import ast, JUGER_SUR_8_CRITERES as J8
    src = open(J8.__file__, encoding="utf-8").read()
    i, k = src.find('if banc.est_le_mot_de_l_objectif_aucun(fiche.get("tp"))'), src.find("= banc.jouer(fiche")
    return all(x[1] for x in e) and e[0] == e[1] and len({x[0] for x in e}) == 3 and all("le soir ne sait pas tenir une position sans objectif" in m for m in motifs) and 0 < i < k, (e, motifs, i, k)

@cas("G12 la fiche complète le dit en français, sans parler d'objectif ; avec un stop, les deux")
def _():
    v = lambda **z: " ".join(FC.reglage(dict({"tp": "sans objectif", "sl": "sans stop", "horizon": "4", "quand_jouer": "toujours"}, **z)))
    m = dict.fromkeys(K.FICHE_COMPLETE, 1.0)
    m.update({"tp": "sans objectif", K.jours_pour_atteindre_l_objectif: None, "sorties_duree_pct": 97.0, "sorties_stop_pct": 3.0, "sorties_autres_pct": 0.0, "pire_creux_rattrape": "OUI", "gagnantes_en_fin_de_duree": 5})
    court = " ".join(FC.bloc_court(m, "sans objectif"))
    long = " ".join(FC.bloc(m))
    jamais = ""
    try:
        v(horizon="aucune")
    except ValueError as x:
        jamais = str(x)
    t = v() + court + long
    return "Il vend à la clôture, 4 jours de bourse après celui de l'achat, qu'il gagne ou qu'il perde." in v() and "Il vend à −10 % ou après 4 jours de bourse." in v(sl="0.1") and "bjectif" not in t \
        and "Vendu à la date prévue, ou au plus près (action suspendue, fin des cours), 97 fois sur 100." in court \
        and "Vendu à la date prévue, ou au plus près (action suspendue, fin des cours), 97 fois sur 100, au stop 3 fois" in long and jamais == COMMUN.MOTIF_NE_VENDRAIT_JAMAIS, (v(), v(sl="0.1"), court, long, jamais)

@cas("G13 les témoins « comme le livre » : achat à la clôture du signal, vente cinq séances après, à la clôture ; une règle qui lit la date n'a pas de témoin 2")
def _():
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT
    acheter, n = MT.lire_la_regle(".", C102)
    c = [x["close"] for x in SEMAINE]
    main = MT.jouer_a_la_cloture([x["date"] for x in SEMAINE], c, acheter, n)          # signal le 5 à 91 ; cinq séances après, le 10 à 99
    ops = MT.temoin_de_l_indice([x["date"] for x in SEMAINE], c, acheter, n, "2026-01-31", False, False)
    f = dict(C102, univers="EN,SAF", periode="2024-01-02 -> 2026-06-01")
    jouees = B.jouer(f, {v: MT.decaler(s) for v, s in FICTIFS.items()}, MN, B.signal_de_la_fiche(".", f), P)[0]
    veille = {q: p for p, q in zip(jours, jours[1:])}
    deux = {(o["valeur"], o["date_entree"], o["pe"], o["date_sortie"], o["px"]) for o in jouees if jours[5] < o["date_entree"] and o["date_sortie"] < jours[-2]}   # les cours décalés perdent la première clôture
    livre = {(v, a, pa, veille[z], pz) for v, s in FICTIFS.items() for a, pa, z, pz, vendu in MT.jouer_a_la_cloture([x["date"] for x in s], [x["close"] for x in s], acheter, n, True) if vendu and jours[5] < a and z < jours[-1]}
    lit = [MT.lit_la_date(B.signal_de_la_fiche(".", x), FICTIFS["SAFRAN"]) for x in (C102, C100, dict(C100, reglages_signal='{"premier_jour": 24, "dernier_jour": 30, "baisses": 0, "tendance": 20}'))]
    # une baisse par jour : un signal chaque soir dès le 4 ; en une position, vendu le 7, celui du 7 ne rachète pas, celui du 8 oui
    q = [b(i + 1, 100 - i) for i in range(12)]
    plats = [MT.jouer_a_la_cloture([x["date"] for x in q], [x["close"] for x in q], acheter, 3, t) for t in (False, True)]
    une = [(x[0][-2:], x[2][-2:]) for x in plats[0]] == [("04", "07"), ("08", "11")] and len(plats[1]) == 8
    return une and n == 5 and main[0] == ("2026-01-05", 91.0, "2026-01-10", 99.0, True) and ops[0]["motif"] == "HORIZON" and len(livre) > 60 and deux == livre and lit[0] is False and lit[2] is True, (n, main, len(deux), len(livre), sorted(deux ^ livre)[:3], lit, plats[0])
# ── L'ACHAT À PRIX FIXÉ (A-1666, Jean-Luc le 27-12-2026 à 19h48) : gains sur cours inventés seulement ; vrais cours d'avant le 15-10-2018, prix d'achat et comptes seulement
L = COMMUN.lire_achat_a_prix_fixe
C105 = FICHES["CONNORS-BAISSE-DE-PLUS-LIVRE"]
CINQ, MOT = L(C105["entree"]), "prix fixé %s %% sous la clôture"
def q(d, o, h, l, c):
    """Une séance de janvier 2026, quatre prix donnés. [rend: 1] [sort: non]"""
    return {"date": "2026-01-%02d" % d, "open": float(o), "high": float(h), "low": float(l), "close": float(c), "volume": 1000}
# signal le 5 au soir, clôture 100 : prix fixé 95 pour le 6 seulement ; achat le 6 ; vente le 11 au soir, cinquième séance suivante
FIXE = [q(4, 103, 104, 101, 102), q(5, 102, 102, 99, 100), q(6, 98, 99, 94, 96), q(7, 96, 150, 40, 97), q(8, 97, 99, 96, 98), q(9, 98, 99, 97, 98), q(10, 98, 101, 97, 100), q(11, 101, 105, 100, 104.5), q(12, 90, 91, 80, 85)]
CAL = ["2026-01-%02d" % d for d in range(4, 13)]
def refuse(f, dit):
    """Vrai si f lève une ValueError qui dit ce texte. [rend: 1] [sort: non]"""
    try:
        f()
    except ValueError as e:
        return dit in str(e)
    return False

@cas("H01 calculé à la main : prix fixé 95, acheté le 6 à 95, vendu le 11 à la clôture 104,50 ; +10 000,00 brut, 315,00 de frais, 9 685,00 net")
def _():
    # 100 000 / 95 = 1 052,6316 titres ; × 9,50 = 10 000,00 ; courtage 0,15 % de 100 000 et de 110 000 = 315,00. Le +50 % et le −60 % du 7 ne vendent pas
    o = B.jouer_une_entree("SAFRAN", FIXE, 2, O, S, 5, P, None, MANUEL, achat=CINQ)
    ouverture = B.jouer_une_entree("SAFRAN", FIXE, 2, O, S, 5, P, None, MANUEL)
    ok = (o["date_entree"], o["pe"], o["date_sortie"], o["px"], o["motif"]) == ("2026-01-06", 95.0, "2026-01-11", 104.5, "HORIZON")
    return ok and abs(o["frais"] - 315.0) < .01 and abs(o["net"] - o["dividende"] - 9685.0) < .01 and ouverture["pe"] == 98.0, (o, ouverture)

@cas("H02 le prix : rien au-dessus, touché pile, ouverture déjà dessous, ouverture pile, un seul jour, arrondi, cours absent, première séance")
def _():
    prix = lambda *j, **k: P.prix_d_achat_fixe([FIXE[1]] + [q(6 + n, *x) for n, x in enumerate(j)], 1, CINQ, **k)
    lus = [prix((98, 99, 95.01, 96)), prix((98, 99, 95, 96)), prix((93, 96, 92, 94)), prix((95, 96, 92, 94)), prix((98, 99, 96, 97), (90, 91, 80, 85))]
    pas = P.prix_d_achat_fixe([q(5, 21, 21, 20, 20.2), q(6, 20, 20, 19.19, 19.5)], 1, CINQ)
    troue = [FIXE[1]] + FIXE[3:]                                          # pas de cours le 6 ; le 7, le plus bas est à 40
    absent = P.prix_d_achat_fixe(troue, 1, CINQ, CAL), P.prix_d_achat_fixe(troue, 1, CINQ), B.jouer_une_entree("SAFRAN", troue, 1, O, S, 5, P, None, MANUEL, seances=CAL, achat=CINQ)
    return lus == [None, 95.0, 93.0, 95.0, None] and pas == 19.19 and absent == (None, 95.0, None) and P.prix_d_achat_fixe(FIXE, 0, CINQ) is None, (lus, pas, absent)

@cas("H03 le mot : lu exactement, écrit pareil, jamais deviné ; aucun calcul possible ; le pourcentage est un réglage")
def _():
    lus = [str(L(x)) for x in (MOT % "5", " PRIX FIXÉ 5% sous la cloture ", MOT % "7,50", MOT % "0.5")]
    non = [L(x) for x in (MOT % "0", MOT % "100", MOT % "-5", "5 % sous la clôture", "prix fixé 5 sous la clôture", "prix fixé 5 % sous l'ouverture", "Open J+1", "", None)]
    leves = 0
    for f in (lambda: float(CINQ), lambda: 1 - CINQ, lambda: CINQ * 2, lambda: CINQ > 0, lambda: 100 / CINQ):
        with contextlib.suppress(TypeError):
            f(); leves -= 1
        leves += 1
    autres = [B.moment_d_achat(x) for x in ("Open J+1", "OPEN_J+1", "DÉFAUT", "CLOSE", "INTRADAY")]
    return lus == [MOT % "5", MOT % "5", MOT % "7.5", MOT % "0.5"] and non == [None] * 9 and leves == 5 and CINQ == L(MOT % "5,0") != L(MOT % "7") and B.moment_d_achat(MOT % "3") == L(MOT % "3") \
        and autres == ["ouverture du lendemain"] * 3 + [None] * 2 and B.achat_de_la_fiche(C102) is None and B.achat_de_la_fiche(C105) == CINQ, (lus, non, leves, autres)

@cas("H04 objectif ou stop avec un prix fixé : refusés par la porte, le jeu, le contrat, la vente ; une vente sur signal passe ; chaque lecteur non adapté refuse par son nom")
def _():
    f = lambda **z: dict(C105, id="EPREUVE-PRIX", **z)
    dit = COMMUN.MOTIF_PRIX_FIXE_AVEC_SEUIL
    mauvais = ({"tp": "+4%"}, {"sl": "-5%"}, {"sl": "-100%"}, {"tp": "+4%", "sl": "-5%"}, {"tp": "clôture > MM5", "sl": "-5%"})
    porte = [any(dit in m for m in B.porte_0(f(**z))[1]) for z in mauvais]
    jeu = [refuse(lambda: B.jouer(f(**z), {}, {}, None, P), dit) for z in mauvais]
    contrat = [[c for c, _m in K._refus_par_case(f(**z), ".")] if hasattr(K, "_refus_par_case") else any(dit in m and "entree" in m for m in K.manques_du_contrat(f(**z), ".")) for z in mauvais]
    v = lambda **z: P.vendre(FIXE, 2, dict({"tp": O, "sl": S, "horizon": 5, "prix_d_achat": 95.0}, **z), "vendre")
    vente_ = [refuse(lambda: v(**z), dit) for z in ({"tp": .04}, {"sl": .05}, {"sl": 1.0})] + [refuse(lambda: v(prix_d_achat=98.5), "au-dessus de l'ouverture")]
    passe = [B.porte_0(f(**z))[0] for z in ({}, {"tp": "clôture > MM5", "horizon": "aucune"}, {"horizon": "10"})] + [K.manques_du_contrat(C105, ".") == []]
    soir = refuse(lambda: B.lecture_du_soir(".", dict(C102, tp="+4%", sl="-3%", horizon="20", entree=C105["entree"])), "ordre à prix fixé")
    import MESURER_LE_TEMOIN_COMME_LE_LIVRE as MT, JUGER_SUR_8_CRITERES as J8
    src = open(J8.__file__, encoding="utf-8").read()
    huit = 0 < src.find('banc.lire_achat_a_prix_fixe(fiche.get("entree")) is not None') < src.find("= banc.jouer(fiche")
    temoin = refuse(lambda: MT.lire_la_regle(".", C105), "achat à prix fixé")
    presque = B.porte_0(f(entree="5 % sous la clôture"))[1]
    return porte == jeu == contrat == [True] * 5 and vente_ == [True] * 4 and all(passe) and soir and huit and temoin and len(presque) == 1 and "écrit « prix fixé" in presque[0], (porte, jeu, contrat, vente_, passe, soir, huit, temoin, presque)

ANCIENS = {}
with open([x for x in os.listdir("temoins") if x.startswith("TEMOIN_VINGT_ANS_2000_2026") and x.endswith(".csv")] and "temoins/" + sorted(x for x in os.listdir("temoins") if x.startswith("TEMOIN_VINGT_ANS_2000_2026") and x.endswith(".csv"))[-1], encoding="utf-8-sig") as fh:
    for l in csv.DictReader(fh):
        if l["valeur"] in ("THALES", "L'OREAL") and l["date"] < "2018-10-15":
            ANCIENS.setdefault(l["valeur"], []).append(dict(l, **{c: float(l[c]) for c in ("open", "high", "low", "close")}))

@cas("H05 deux vraies lignes d'avant le 15-10-2018 : Thales, 14-11-2000, acheté 48,45 ; L'Oréal, 13-07-2011, acheté à l'ouverture, 83,00")
def _():
    def le(v, d):
        """Le prix d'achat ce jour-là. [rend: 1] [sort: non]"""
        s = ANCIENS[v]; j = [x["date"] for x in s].index(d)
        return P.prix_d_achat_fixe(s, j, CINQ), s[j - 1]["close"], s[j]["open"], s[j]["low"]
    lus = [le("THALES", "2000-11-14"), le("L'OREAL", "2011-07-13"), le("THALES", "2000-11-13")[0]]
    # à la main : 51,00 × 0,95 = 48,45, plus bas 48,25 ; 87,89 × 0,95 = 83,4955, ouverture 83,00 déjà dessous
    return lus[0] == (48.45, 51.0, 51.75, 48.25) and lus[1] == (83.0, 87.89, 83.0, 82.1) and max(x[-1]["date"] for x in ANCIENS.values()) < "2018-10-15", lus

@cas("H06 CALIBRAGE : les 171 achats à 5 % comptés à part le 27-12-2026 ; un seul de moins, Lafarge, 22-01-2010, pas de cours la veille. Aucun gain")
def _():
    # à 1 %, 4 513 et non 4 512 : Carrefour, 05-06-2013, ouvre sous le prix fixé, mais son plus bas est faux dans le fichier (365,30 pour 21,47)
    import MODULE_SIGNAL_PLUS_BAS as PB, PREPARER_LA_MOULINETTE_D_ESSAI as PM
    mn = B.table_mnemoniques(B.trouver(".", "REFERENTIEL_VALEURS"))
    cours, lec = B.lire_par_le_lecteur(".", PM.COURS_DES_VINGT_ANS, mn)
    cal, n, perdus = [d for d in lec["seances"] if d < "2018-10-13"], {}, []
    for v, s in cours.items():
        s = [x for x in s if x["date"] < "2018-10-13"]
        rang = {x["date"]: k for k, x in enumerate(s)}
        for m in B.couper_aux_trous(s, lec["trous"].get(v, [])):
            for x in PB.signaux_plus_bas(m, 10, 200):
                j = rang[m[x["i"]]["date"]] + 1
                if j < len(s) and B.achat_admis(v, s, j, lec):
                    n["ordres"] = n.get("ordres", 0) + 1
                    for p in (1, 3, 5, 7, 10):
                        a, sans = P.prix_d_achat_fixe(s, j, L(MOT % p), cal), P.prix_d_achat_fixe(s, j, L(MOT % p))
                        n[p] = n.get(p, 0) + (a is not None); n[-p] = n.get(-p, 0) + (sans is not None)
                        perdus += [(v, s[j]["date"])] if p == 5 and (a is None) != (sans is None) else []
    return n["ordres"] == 10344 and [n[-p] for p in (1, 3, 5, 7, 10)] == [4513, 816, 171, 48, 9] and n[5] == 170 and perdus == [("LG", "2010-01-22")], (n, perdus)

PF = dict(C105, id="EPREUVE-PRIX", univers="EN,SAF", periode="2024-01-02 -> 2026-06-01", reglages_signal='{"nombre": 3, "tendance": 5}', entree=MOT % "0.3")
@cas("H07 le juge entier, sur des cours inventés : mêmes achats, jour et prix, qu'un second calcul en fractions exactes ; vendus cinq séances après ; le hasard dit « non mesuré »")
def _():
    import MODULE_JUGEMENT as MJ
    dates, sg, attendus = P.calendrier_des_seances(FICTIFS), B.signal_de_la_fiche(".", PF), []
    ops = B.jouer(PF, FICTIFS, MN, sg, P)[0]
    for v, s in FICTIFS.items():
        for x in sg(s):
            i = x["i"]
            if i + 1 >= len(s) - 1 or dates.index(s[i + 1]["date"]) != dates.index(s[i]["date"]) + 1:
                continue
            fixe, l = Fraction(str(s[i]["close"])) * 997 / 1000, s[i + 1]
            if Fraction(str(l["low"])) > fixe:
                continue
            k = min(dates.index(l["date"]) + 5, len(dates) - 1)
            attendus.append((v, l["date"], float(min(fixe, Fraction(str(l["open"])))), dates[k]))
    lus = [(o["valeur"], o["date_entree"], o["pe"], o["date_sortie"]) for o in ops]
    a_louverture = sum(o["pe"] == {x["date"]: x for x in FICTIFS[o["valeur"]]}[o["date_entree"]]["open"] for o in ops)
    signaux = sum(len(sg(s)) for s in FICTIFS.values())
    st, t = B.charger_module(B.trouver(".", "MODULE_STATISTIQUES"), "sta"), io.StringIO()
    with contextlib.redirect_stdout(t):
        B.juger(PF, ops, FICTIFS, set(dates), MJ, st, P, mnemo=MN, mod_pos_sig=(sg,), racine=".")
    dit = [l for l in t.getvalue().splitlines() if "HASARD" in l]
    proches = len(lus) == len(attendus) and all(a[:2] + a[3:] == z[:2] + z[3:] and abs(a[2] - z[2]) < 1e-5 for a, z in zip(sorted(lus), sorted(attendus)))
    ok = proches and 20 < len(ops) < signaux and 0 < a_louverture < len(ops) and all(o["frais"] > 0 and o["motif"] == "HORIZON" for o in ops)
    return ok and len(dit) == 1 and COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD in dit[0] and "EN ÉCHEC" not in t.getvalue(), (len(ops), signaux, a_louverture, sorted(set(lus) ^ set(attendus))[:4], dit)

@cas("H08 le jour au hasard : même ordre, même mémoire à part ; rien n'est tiré ; à météo égale la note est calculée mais NE PROUVE RIEN, et c'est dit ; la revente au hasard garde le prix fixé")
def _():
    import MODULE_JUGEMENT as MJ
    from types import SimpleNamespace as NS
    dates, mem = P.calendrier_des_seances(FICTIFS), {}
    un = L(MOT % "1")
    e, admis = C2.mecanique_du_tirage(B, FICTIFS, O, S, 5, P, None, None, None, mem, seances=dates, achat=un)
    e0, _a = C2.mecanique_du_tirage(B, FICTIFS, O, S, 5, P, None, None, None, mem, seances=dates)
    s = FICTIFS["SAFRAN"]
    memes = [(e("SAFRAN", j) or {}).get("pe") == P.prix_d_achat_fixe(s, j, un, dates) for j in range(30, 200)]
    ouverts = [e0("SAFRAN", j)["pe"] == s[j]["open"] for j in range(30, 200)]
    ops = B.jouer(PF, FICTIFS, MN, B.signal_de_la_fiche(".", PF), P)[0]
    decoupage = NS(jour_meme=True, types={d: "HAUSSE_CALME" for d in dates}, nom="inventé")
    r = [MJ.etalon_hasard(ops, FICTIFS, list(FICTIFS), O, S, 5, P, mode=m, n_tirages=3, entree=x, admis=admis, decoupage=decoupage) for x in (e, e0) for m in ("valeur", "date", "meme_type")]
    e3, _a = C2.mecanique_du_tirage(B, FICTIFS, O, S, 5, P, None, None, None, None, seances=dates, achat=L(PF["entree"]))   # l'ordre de ces achats-là
    r[2] = MJ.etalon_hasard(ops, FICTIFS, list(FICTIFS), O, S, 5, P, mode="meme_type", n_tirages=3, entree=e3, admis=admis, decoupage=decoupage)
    vide = [(x["n_tirages"], x.get("motif") == COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD) for x in r]
    m = C2.mesurer_le_hasard(ops, r[2])
    p = MJ.p_du_hasard(1.0, r[0])
    revendre = C2.mecanique_de_la_revente(B, FICTIFS, P, None, None, achat=L(PF["entree"]))
    o = next(x for x in ops if x["valeur"] == "SAFRAN" and x["pe"] != {y["date"]: y for y in s}[x["date_entree"]]["open"])
    j = [x["date"] for x in s].index(o["date_entree"])
    gardes = [revendre("SAFRAN", j, d)["pe"] == o["pe"] for d in (0, 3)]
    # RECALÉ LE 28-12-2026 (A-1668, Jean-Luc à 23h02) : le hasard du même type est mesuré, et ne prouve rien pour un prix fixé
    a = r[2]["a_meteo_egale"]
    ok = all(memes) and all(ouverts) and vide[:2] == [(0, True)] * 2 and all(n > 0 and not z for n, z in vide[3:5]) and a["p"] is not None and m["valeur"] is None and m["raison"] == a["ne_prouve_rien"] == MJ.PRIX_FIXE_NE_PROUVE_RIEN and "ne prouve rien" in m["raison"] and len(m["raison"]) <= 151 and p[0] is None and COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD in p[2]
    return ok and all(gardes) and sorted(len(k) for k in mem if isinstance(k, tuple)) == [4, 5], (sum(memes), sum(ouverts), vide, m["raison"], p, gardes)

@cas("H09 PREPARER, DECLINER : le pourcentage varie ; trois versions, trois empreintes ; grille commune sans stop ; refus nommés ; les autres fiches gardent leur ligne non jouable")
def _():
    un = lambda **z: {p: {"liste": l, "unite": "", "raison": "épreuve", "pas": ""} for p, l in dict({"sl": "sans stop", "horizon": "5", "quand_jouer": "toujours"}, **z).items()}
    def signe(f, v, **z):
        """(tableau signé, manques). [rend: 2] [sort: non]"""
        lignes, m = PR.preparer(f, v, "E01", "2026-12-27 21h00 Paris", set())
        return [dict(l, valide_par="Jean-Luc le 27-12-2026" if l["jouable"] == "OUI" else "") for l in lignes], m
    t, m = signe(C105, un(entree="%s;%s" % (MOT % "7", MOT % "3")))
    col, vs = DE.decliner(t)
    lire = B.lire_module_du_jour(".")
    emp = [JV.empreinte_de_la_version(B, C105, v, lire) for v in vs]
    ok = (m, DE.verifier(t, C105, set())) == ([], []) and [v["entree"] for v in vs] == [MOT % n for n in (3, 5, 7)] and [bool(v["version_de_la_fiche"]) for v in vs] == [False, True, False] and PR.nombre_de_versions(t) == 3 \
        and len(set(emp)) == 3 and emp[1] == B.empreinte_des_reglages(C105, lire)[0] and B.empreinte_des_reglages(dict(C105, entree="Open J+1"), lire)[0] not in emp and B.empreinte_des_reglages(C105, lire)[1]
    fusion = [JV.controler_fusion(B, JV.fusionner(C105, v), v) for v in vs], len(JV.controler_fusion(B, dict(JV.fusionner(C105, vs[0]), entree=MOT % "5"), vs[0])), len(JV.controler_fusion(B, dict(JV.fusionner(C105, vs[0]), entree="Open J+1"), dict(vs[0], entree="Open J+1")))
    versions_jouables = JV.refus_des_versions(K, B, P, ".", dict(C105, univers="SAF"), [dict(v, univers="SAF") for v in vs])
    change = lambda p, **z: [dict(l, **z) if l["parametre"] == p else l for l in t]
    mauvais = {"non jouable": change("entree", jouable="NON", valeurs_a_essayer=""), "absente": [l for l in t if l["parametre"] != "entree"], "non signée": change("entree", valide_par=""), "ouverture": change("entree", valeurs_a_essayer="Open J+1;" + MOT % "5"),
               "menteuse": change("entree", valeur_fiche=MOT % "3"), "sans la fiche": change("entree", valeurs_a_essayer=MOT % "3"), "en double": change("entree", valeurs_a_essayer=MOT % "5" + ";" + MOT % "5,0"), "un stop": change("sl", valeurs_a_essayer="sans stop;5"), "un objectif": change("tp", valeurs_a_essayer="sans objectif;4")}
    refus = {k: len(DE.verifier(x, C105, set())) for k, x in mauvais.items()}
    prep = [len(signe(C105, un(entree=x))[1]) for x in ("Open J+1", MOT % "3" + ";" + MOT % "3,0")] + [len(signe(C102, un(horizon="4", entree=MOT % "3"))[1])]
    commune, mc = signe(C105, VOIS)
    sl = [l for l in commune if l["parametre"] == "sl"][0]
    autre = [l for l in signe(C102, un(horizon="4"))[0] if l["parametre"] == "entree"][0]
    grille = {"tp": ["sans objectif"], "sl": ["sans stop"], "horizon": ["5"], "univers": "COMPOSITION DU JOUR"}
    declare = [len(DE.versions_hors_de_la_declaration(vs, dict(grille, **z), C105)) for z in ({}, {"entree": [MOT % "3", MOT % "5"]}, {"entree": [MOT % n for n in (3, 5, 7)]})]
    ecrit = list(csv.DictReader(open("donnees/combinatoires/VARIABLES_DE_DECLINAISON_%s_E01.csv" % C105["id"], encoding="utf-8-sig")))
    e01 = DE.verifier(ecrit, C105, set()) == [] and [(v["tp"], v["sl"], v["horizon"], v["entree"]) for v in DE.decliner(ecrit)[1]] == [("sans objectif", "sans stop", "5", MOT % "5")] and {l["valide_par"] for l in ecrit if l["jouable"] == "OUI"} == {"Jean-Luc le 27-12-2026"}
    return ok and fusion == ([[]] * 3, 1, 1) and versions_jouables == [] and all(refus.values()) and prep == [1, 1, 1] and mc == [] and sl["valeurs_a_essayer"] == "sans stop" and "stops retirés" in sl["raison"] and (autre["jouable"], autre["valeurs_a_essayer"]) == ("NON", "") \
        and declare == [2, 1, 0] and e01 and "entree" in col, (m, DE.verifier(t, C105, set()), [v["entree"] for v in vs], fusion, versions_jouables, refus, prep, mc, sl["valeurs_a_essayer"], declare, e01)

@cas("H10 le jeu des versions : 1 % achète plus que 2 %, chacune à SON prix ; la version jugée porte SON prix au registre ; la porte lit l'achat")
def _():
    import ENCHAINER_LA_MOULINETTE as EM, JUGER_UNE_FICHE as JF
    n = []
    for p in ("1", "2"):
        f = JV.fusionner(PF, {"tp": "sans objectif", "sl": "sans stop", "horizon": "5", "univers": "EN,SAF", "entree": MOT % p})
        n.append(B.jouer(f, FICTIFS, MN, B.signal_de_la_fiche(".", f), P)[0])
    commun_ = [(a["pe"], b_["pe"]) for a in n[0] for b_ in n[1] if (a["valeur"], a["date_entree"]) == (b_["valeur"], b_["date_entree"])]
    d = tempfile.mkdtemp()
    try:
        reg = os.path.join(d, EM.REG); os.makedirs(os.path.dirname(reg)); shutil.copyfile(EM.REG, reg)
        EM.ajouter_la_fiche(d, C105["id"], "E01", {"id_version": "EPREUVE-V1", "tp": "sans objectif", "sl": "sans stop", "horizon": "5", "univers": "SAF", "entree": MOT % "7"})
        porte = K.fiches_du_registre(reg)["EPREUVE-V1"]["entree"]
    finally:
        shutil.rmtree(d)
    r = JF._reglages_du_jeu(C105), JF._reglages_du_jeu(C102)
    return len(n[0]) > len(n[1]) > 3 and len(commun_) == len(n[1]) and any(a > b_ for a, b_ in commun_) and all(a >= b_ for a, b_ in commun_) and porte == MOT % "7" and r[0][0]["achat"] == CINQ and set(r[1][0]) == {"tp", "sl", "h"}, (len(n[0]), len(n[1]), commun_[:3], porte, r)

@cas("H11 la fiche complète le dit en français ; sans prix fixé, pas un mot de plus ; le catalogue des idées admet ce moment d'achat, et lui seul")
def _():
    import TENIR_LE_CATALOGUE_DES_IDEES as TC
    v = {"tp": "sans objectif", "sl": "sans stop", "horizon": "5", "quand_jouer": "toujours"}
    t, sans = FC.reglage(dict(v, entree=MOT % "7.5")), FC.reglage(v)
    moments = {m: TC.moment_jouable({"moment_d_achat": m}) for m in K.MOMENTS_D_ACHAT_DU_CATALOGUE}
    return "Prix d'achat : le lendemain du signal, seulement si le cours descend 7,5 % sous la clôture de la veille ; sinon l'ordre est annulé le soir même." in t and [x for x in t if not x.startswith("Prix d'achat")] == sans \
        and [m for m, oui in moments.items() if oui] == ["ouverture du lendemain", COMMUN.MOMENT_DU_PRIX_FIXE], (t, moments)
@cas("H12 la porte du juge : le jour au hasard et la revente reçoivent l'achat de la fiche ; la raison tient dans sa case")
def _():
    import JUGER_UNE_FICHE as JF
    vus, vrais = [], (C2.mecanique_du_tirage, C2.mecanique_de_la_revente, JF.QJ.decoupage_par_defaut, JF.J.etalon_hasard)
    C2.mecanique_du_tirage = lambda *a, **k: (vus.append(k.get("achat")), (None, None))[1]
    C2.mecanique_de_la_revente = lambda *a, **k: vus.append(k.get("achat"))
    JF.QJ.decoupage_par_defaut, JF.J.etalon_hasard = (lambda r: None), (lambda *a, **k: {})
    try:
        for f in (C105, C102):
            JF._hasard(".", dict(JF._reglages_du_jeu(f)[0], cours={}, lecture=None, mod_pos=None, recu=None, ops=[], univ=[], periode=None), .05)
    finally:
        C2.mecanique_du_tirage, C2.mecanique_de_la_revente, JF.QJ.decoupage_par_defaut, JF.J.etalon_hasard = vrais
    n = len(vus) // 2
    return n >= 2 and vus[:n] == [CINQ] * n and vus[n:] == [None] * n and len(COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD) <= 160, (vus, len(COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD))

@cas("H13 la fiche complète, cours inventés : une position, fourchette et limites en direct jamais calculées, la raison dite ; le carnet et la liste les lisent")
def _():
    import MODULE_JUGEMENT as MJ, MESURER_LES_INDICATEURS as MI, TENIR_LE_CARNET_DES_RESULTATS as TK, JOUER_UNE_LISTE_DE_REGLES as LR
    dates, dit, non = P.calendrier_des_seances(FICTIFS), io.StringIO(), K.NON_MESURE_A_PRIX_FIXE
    def fiche(prix, d):
        """La vraie fiche, le jeu et la chaîne remplacés ; rend (code, tableau, fourchette, court, détail, fichiers). [rend: 6] [sort: non]"""
        vs = {"V%s" % n: {"id_version": "V%s" % n, "strategie": C105["id"], "essai": "E01", "tp": "sans objectif", "sl": "sans stop", "horizon": "5", "quand_jouer": "toujours", "entree": MOT % x, "version_de_la_fiche": "oui" if n == 1 else ""}
              for n, x in enumerate(prix, 1)}
        jeux = {i: [dict(o, taxe=0.0) for o in B.jouer(dict(PF, entree=v["entree"]), FICTIFS, MN, B.signal_de_la_fiche(".", PF), P)[0] if o["date_sortie"] < "2025-12-01"] for i, v in vs.items()}
        lignes = {i: {"id_version": i, "operations_70": str(len(o)), "gain_net_euros_70": {"V1": "1.00", "V2": "2.00", "V3": "3.00"}[i], "reussite_pourcents_exacte_70": "50", "periode_debut": dates[0], "cours_joues": "", "frontiere_70_30": "2026-01-01",
                      "p70": "", "p_hasard_70": "", "tirages_hasard_70": "", "types_perdants_70": "", "raison_e4_2_70": ""} for i, o in jeux.items()}
        vrais = FC.lire_la_chaine, FC.rejouer, FC.confronter, FC.en_un_jeton, FC.fourchettes, MI.mesurer_les_indicateurs
        def jamais(*a, **k):
            """Ne doit pas être appelée. [rend: rien] [sort: non]"""
            raise AssertionError("une position calculée")
        FC.lire_la_chaine = lambda ch, vide: {"sid": C105["id"], "essai": "E01", "versions": vs, "resultats": lignes, "retenues": list(vs) if len(vs) > 1 else [], "combinatoire": "", "empreinte": "e" * 64, "sortie_du_tri": None}
        FC.rejouer = lambda JV_, racine, comb, cj, idv, travail: {"ops": jeux[idv], "cours": FICTIFS, "seances": [x for x in dates if x < "2025-12-01"], "derniere": "2025-11-28", "frontiere": "2026-01-01", "MJ": MJ}
        FC.confronter, FC.en_un_jeton, FC.fourchettes = (lambda *a: None), jamais, jamais
        MI.mesurer_les_indicateurs = lambda *a, **k: vrais[5](*a, **dict(k, tirages_du_seuil=1))
        try:
            with contextlib.redirect_stdout(dit):
                code = FC.main(["fiche", ".", d])
        finally:
            FC.lire_la_chaine, FC.rejouer, FC.confronter, FC.en_un_jeton, FC.fourchettes, MI.mesurer_les_indicateurs = vrais
        if code:
            raise ValueError(dit.getvalue()[-300:])
        nom = lambda x: os.path.join(d, x % C105["id"])
        lu = lambda x: open(nom(x), encoding="utf-8").read()
        fichiers = TK.fiche_de_la_chaine(d, neuve=True)
        tables = [TK.lire_table(fichiers[x % C105["id"]], c, x) for x, c in (("FICHE_%s_E01.csv", K.FICHE_COMPLETE), ("FOURCHETTE_%s_E01.csv", K.FOURCHETTE_SELON_LE_DEPART))]
        return tables[0], tables[1], lu("FICHE_%s_E01.txt"), lu("FICHE_%s_E01_DETAIL.txt"), fichiers, len(jeux["V1"])
    vrais = TK.lire_l_index, TK.inscrire
    d = [tempfile.mkdtemp() for _x in (1, 2)]
    try:
        t, f, court, detail, fichiers, n = fiche(["0.3"], d[0])
        t3, f3, court3, detail3, _f, _n = fiche(["0.3", "0.5", "0.2"], d[1])
        TK.lire_l_index = lambda depot: [{"id_lancement": "L", "resultat": K.CARNET_VERSIONS_JOUEES, "empreinte_des_resultats": "e" * 64}]
        TK.inscrire = lambda depot, ligne, fs, complement: (ligne, sorted(fs))
        range_ = TK.completer("", "L", fichiers)
    finally:
        TK.lire_l_index, TK.inscrire = vrais
        for x in d:
            shutil.rmtree(x)
    une, tous = [l for l in t if l["comptabilite"] == K.UN_JETON], [l for l in t if l["comptabilite"] == K.JETONS_ILLIMITES]
    mesures = K.FICHE_COMPLETE[K.FICHE_COMPLETE.index("operations") + 1:-1]
    cases = len(une) == len(tous) == 1 and une[0]["operations"] == non and not any(une[0][c] for c in mesures) and tous[0]["operations"] == str(n) and tous[0]["taux_reussite_pct"] != ""
    depart = len(f) == 2 and len(f3) == 6 and all([l[c] for c in ("mauvais_eur", "normal_eur", "bon_eur", "departs_perdants_pct", "departs_essayes", "periodes_separees")] == [non] * 4 + [""] * 2 for l in f + f3)
    interdits = ("aurait vécu", "Selon le jour où", "Vos limites", "Limites de Jean-Luc", "Pertes d'affilée : ", "SEULE POSITION À LA FOIS —", "None")
    textes = all(x.count(FC.UNE_POSITION_A_PRIX_FIXE) == k and not any(i in x for i in interdits) for x, k in ((court, 1), (detail, 1), (court3, 2), (detail3, 3)))
    # trois réglages retenus : l'ordre de la présélection (le plus fort gain), dit, et l'avertissement « après coup »
    ordre = [l["id_version"] for r in "123" for l in t3 if l["rang_du_choix"] == r and l["comptabilite"] == K.UN_JETON] == ["V3", "V2", "V1"]
    choix = court3.count("⚠️ Choisi après coup") == 1 and court.count("après coup") == 0 and "Aucun classement en une seule position" in detail3 and "classés en une seule position" not in detail3
    liste = LR.avec_le_depart(une, f)[0]
    lue = [liste[c] for _t, c in LR.COLONNES_DU_DEPART] == ["non mesuré"] * 4 and non in LR.tableau([("S", LR.FAITE, {"id_lancement": "L", "resultat": K.CARNET_VERSIONS_JOUEES, "retenues_par_le_tri": "0"}, "")], [], {"L": [dict(x, sortie_du_tri=None) for x in [liste] + tous]})
    # sans prix fixé, la question ne se pose jamais
    autres = not FC.a_prix_fixe({"operations": 0}) and not FC.a_prix_fixe({"operations": 12})
    return cases and depart and textes and ordre and choix and lue and range_ and autres and n > 5, (cases, depart, textes, ordre, choix, lue, range_, autres, n, court[-900:] if not textes else "")

@cas("H14 le prix permis se lit à la fiche DU REGISTRE : 7 % écrit à la main sur C-105, prix fixé ajouté à C-102 qui achète à l'ouverture : refusés")
def _():
    from types import SimpleNamespace as NS
    base = {"tp": "sans objectif", "sl": "sans stop", "univers": "COMPOSITION DU JOUR", "quand_jouer": "toujours", "version_de_la_fiche": "oui"}
    def lu(f, h, prix, **z):
        """Les refus, par la vraie lecture de JOUER_LES_VERSIONS ; seule la déclaration datée est inventée. [rend: 1] [sort: non]"""
        grille = dict({"tp": ["sans objectif"], "sl": ["sans stop"], "horizon": [h], "univers": "COMPOSITION DU JOUR"}, **z)
        contrat = NS(declaration_de_la_fiche=lambda *a: {"reglages": json.dumps({"grille": grille}), "date_declaration": "inventée"}, fiches_du_registre=K.fiches_du_registre, REGISTRE_DES_STRATEGIES=K.REGISTRE_DES_STRATEGIES)
        return JV.versions_non_declarees(".", f["id"], [dict(base, id_version="X-V1", horizon=h, **({} if prix is None else {"entree": prix}))], contrat, DE, "2026-12-27T23:00:00+01:00")[0]
    refus = lu(C105, "5", MOT % "7"), lu(C102, "4", MOT % "5")
    admis = lu(C105, "5", MOT % "5,0"), lu(C102, "4", None), lu(C105, "5", MOT % "7", entree=[MOT % "5", MOT % "7"])
    autres = lu(C105, "5", "Open J+1"), lu(C102, "4", ""), lu(C105, "5", MOT % "7", entree=[MOT % "5"]), DE.versions_hors_de_la_declaration([dict(base, id_version="X-V1", horizon="5", entree=MOT % "5")], {"tp": ["sans objectif"], "sl": ["sans stop"], "horizon": ["5"], "univers": "COMPOSITION DU JOUR"})
    return refus == (["X-V1 — entree=%s hors de la grille déclarée" % (MOT % "7")], ["X-V1 — entree=%s hors de la grille déclarée" % (MOT % "5")]) and admis == ([], [], []) and [len(x) for x in autres] == [1] * 4, (refus, admis, autres)

@cas("H15 l'achat à prix fixé ne se perd en route ni à l'examen, ni pour la revente au hasard des 70 %, ni pour les réglages voisins")
def _():
    import ast, JUGER_UNE_FICHE as JF
    from types import SimpleNamespace as NS
    dates, sg, achat = P.calendrier_des_seances(FICTIFS), B.signal_de_la_fiche(".", PF), L(PF["entree"])
    # ① L'EXAMEN, sur cours inventés : les vraies fonctions, du jeu au hasard ; le hasard doit recevoir l'achat de la fiche
    prep = dict(JF._reglages_du_jeu(PF)[0], cours=FICTIFS, mnemo=MN, signal=sg, mod_pos=P, periode=("2024-01-02", "2026-06-01"), lecture=None, types_de_marche=None, univ=["BOUYGUES", "SAFRAN"], couverture={"seances_d_examen_lues": len(dates)}, annees_d_examen=(dates[0], dates[-1]))
    vus, vrais = [], (C2.mecanique_du_tirage, C2.mecanique_de_la_revente, JF.QJ.decoupage_par_defaut, JF.J.etalon_hasard)
    jeu, motif = JF._jouer_les_annees_d_examen(PF, prep, None)
    C2.mecanique_du_tirage = lambda *a, **k: (vus.append(k.get("achat")), (None, None))[1]
    C2.mecanique_de_la_revente = lambda *a, **k: vus.append(k.get("achat"))
    JF.QJ.decoupage_par_defaut, JF.J.etalon_hasard = (lambda r: None), (lambda *a, **k: {})
    try:
        JF._hasard(".", jeu, .05)
    finally:
        C2.mecanique_du_tirage, C2.mecanique_de_la_revente, JF.QJ.decoupage_par_defaut, JF.J.etalon_hasard = vrais
    examen = motif == "" and len(jeu["ops"]) > 20 and len(vus) >= 2 and set(vus) == {achat}
    # ② LA REVENTE AU HASARD DES 70 % : le prix d'achat exact d'une opération passée au prix fixé, sous l'ouverture
    s = FICTIFS["SAFRAN"]
    o = next(x for x in jeu["ops"] if x["valeur"] == "SAFRAN" and x["pe"] < {y["date"]: y for y in s}[x["date_entree"]]["open"])
    j, pris = [x["date"] for x in s].index(o["date_entree"]), {}
    faux = NS(operations_au_gain_juge=lambda ops: ops, coupure_70_30=lambda *a, **k: {"operations_70": [o], "embargo_seances": 5}, p_du_hasard=lambda net, r: (None, 0, "inventé"),
              etalon_hasard=lambda *a, **k: pris.update({k["mode"]: k.get("revendre")}))
    e, admis = C2.mecanique_du_tirage(B, FICTIFS, O, S, 5, P, None, None, None, {}, seances=dates, achat=achat)
    JV.origine_du_gain_70(faux, C2, B, jeu["ops"], set(dates), 5, dates[-60], (dates[0], dates[-1]), FICTIFS, ["BOUYGUES", "SAFRAN"], (O, S), P, e, admis, None, None, K)
    revente = [pris["revente"]("SAFRAN", j, d)["pe"] == o["pe"] for d in (0, 3)]
    # ③ LA CARTE DES VOISINS, lignes inventées : trois pourcentages, trois durées ; les voisins de 5 % et 5 jours sont à 5 %
    d = tempfile.mkdtemp()
    try:
        os.makedirs(d + "/donnees/combinatoires")
        for x in os.listdir("donnees"):
            if x != "combinatoires":
                os.symlink(os.path.abspath("donnees/" + x), d + "/donnees/" + x)
        shutil.copyfile("donnees/combinatoires/VOISINAGE_DU_JUGE.csv", d + "/donnees/combinatoires/VOISINAGE_DU_JUGE.csv")
        ch = VC.dossier(d, C105["id"], "E01"); os.makedirs(ch)
        def ecrire(f, lignes):
            """Un CSV. [rend: rien] [sort: non]"""
            with open(f, "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, list(lignes[0])); w.writeheader(); w.writerows(lignes)
        colonnes = list(next(iter(VOIS.values())))
        ecrire(d + "/donnees/combinatoires/VOISINAGE.csv", [dict(dict.fromkeys(colonnes, ""), parametre=p, liste=l) for p, l in (("tp", "sans objectif"), ("sl", "sans stop"), ("horizon", "4;5;6"))])
        vs = [dict(id_version="V%s%d" % (p, h), tp="sans objectif", sl="sans stop", horizon=str(h), univers="COMPOSITION DU JOUR", quand_jouer="toujours", entree=MOT % p) for p in "357" for h in (4, 5, 6)]
        ecrire(ch + "/C.csv", vs)
        ecrire(ch + "/R.csv", [dict({c: x for c, x in v.items() if c != "entree"}, operations_70="10", gain_net_euros_70=v["id_version"][1:]) for v in vs])
        ecrire(os.path.join(ch, VC.JOURNAL), [dict(dict.fromkeys(VC.CHAMPS, ""), etape=e_, fichier=f) for e_, f in (("1-decliner", "C.csv"), ("2-assembler", "R.csv"))])
        m = JF.mesures_des_70_pour_l_affichage(d, dict(C105, id="V55", **{K.COLONNE_DE_LA_MARQUE_DE_MOULINETTE: "%s %s E01" % (K.MARQUE_DE_MOULINETTE, C105["id"])}))
    finally:
        shutil.rmtree(d)
    voisins = [(x["id_version"], x["gain_net_euros_70"]) for x in (m["carte_des_voisins"] or {"voisins": []})["voisins"]]
    # ④ LA MOULINETTE, lue dans son code (la jouer prend deux minutes : la chaîne `--a-prix-fixe` le fait) : le tirage reçoit l'achat de LA version
    appels = [{k.arg: ast.unparse(k.value) for k in x.keywords} for x in ast.walk(ast.parse(open(JV.__file__, encoding="utf-8").read())) if isinstance(x, ast.Call) and getattr(x.func, "attr", "") == "mecanique_du_tirage"]
    moulinette = [x.get("achat") for x in appels] == ["J.achat_de_la_fiche(fusion)"]
    return examen and all(revente) and voisins == [("V54", "54"), ("V56", "56")] and moulinette, (examen, vus, revente, voisins, m["raisons"]["carte_des_voisins"], appels)

@cas("H16 les deux nouveautés ensemble (28-12-2026) : acheté au prix fixé, vendu le matin après la première clôture SOUS la moyenne ; à la main, au laboratoire, à la moulinette, au jugement")
def _():
    import MODULE_JUGEMENT as MJ
    # ① À LA MAIN, moyenne de 3. Signal le 5 à 100 ; acheté 95 le 6. Clôtures 101 le 6 et 102 le 7, au-dessus ; le 8, 99 contre (101 + 102 + 99) / 3 = 100,67 :
    # vendu le 9 à l'ouverture, 98,50. 1 052,6316 titres × 3,50 = 3 684,21 ; courtage 0,15 % de 100 000 et de 103 684,21 = 305,53 ; net 3 378,68
    s = [q(4, 100, 101, 99, 100), q(5, 100, 101, 99, 100), q(6, 98, 102, 94, 101), q(7, 101, 103, 60, 102), q(8, 102, 102, 98, 99), q(9, 98.5, 150, 97, 120), q(10, 120, 121, 119, 120)]
    sous, dessus = V("clôture < MM3"), V("clôture > MM3")
    o, sens, rien = [B.jouer_une_entree("SAFRAN", z, 2, t, S, A, P, None, MANUEL, achat=CINQ) for z, t in ((s, sous), (s, dessus), (s[:2] + [q(6, 98, 102, 95.5, 101)] + s[3:], sous))]
    # le soir même de l'achat compte : dans FIXE, 96 le 6 est déjà sous (102 + 100 + 96) / 3 ; vendu le 7 à l'ouverture
    vite = B.jouer_une_entree("SAFRAN", FIXE, 2, sous, S, A, P, None, MANUEL, achat=CINQ)
    main = (o["date_entree"], o["pe"], o["date_sortie"], o["px"], o["motif"]) == ("2026-01-06", 95.0, "2026-01-09", 98.5, "SIGNAL") and abs(o["net"] - o["dividende"] - 3378.68) < .01 \
        and rien is None and sens["date_sortie"] == "2026-01-07" and (vite["pe"], vite["date_sortie"], vite["px"]) == (95.0, "2026-01-07", 96.0)
    # ② LE LABORATOIRE L'ADMET ; un stop, un objectif ou le soir : refusés par leur nom ; quatre fiches, quatre empreintes
    f, lire = dict(C105, tp="clôture < MM200", horizon="aucune"), B.lire_module_du_jour(".")
    admis = B.manques_du_jeu(f) == [] and K.manques_du_contrat(f, ".") == []
    nommes = all(any(COMMUN.MOTIF_PRIX_FIXE_AVEC_SEUIL in m for m in B.manques_du_jeu(dict(f, **z))) for z in ({"sl": "-10%"}, {"tp": "+4.0%"})) and refuse(lambda: B.lecture_du_soir(".", f), B.MOTIF_PRIX_FIXE_AU_SOIR)
    emp = {B.empreinte_des_reglages(x, lire)[0] for x in (f, dict(f, entree="Open J+1"), dict(f, tp="clôture > MM200"), dict(f, entree=MOT % "7"))}
    # ③ LA MOULINETTE croise les pourcentages et les deux sens de vente ; la fiche en français dit l'achat et la vente
    un = {p: {"liste": l, "unite": "", "raison": "épreuve", "pas": ""} for p, l in {"sl": "sans stop", "horizon": "aucune", "quand_jouer": "toujours", "entree": MOT % "7", "vente_sur_signal": "clôture < MM200;clôture > MM5"}.items()}
    t, manques = PR.preparer(f, un, "E01", "2026-12-28 02h00 Paris", set())
    t = [dict(l, valide_par="Jean-Luc le 28-12-2026" if l["jouable"] == "OUI" else "") for l in t]
    vs = DE.decliner(t)[1]
    grille = manques == [] and DE.verifier(t, f, set()) == [] and {(v["tp"], v["entree"]) for v in vs} == {(a, MOT % p) for a in ("clôture < MM200", "clôture > MM5") for p in "57"} and len(vs) == 4 and not any(JV.controler_fusion(B, JV.fusionner(f, v), v) for v in vs)
    phrase = " ".join(FC.reglage({"tp": f["tp"], "sl": "sans stop", "horizon": "aucune", "quand_jouer": "toujours", "entree": f["entree"]}))
    dite = "seulement si le cours descend 5 % sous la clôture de la veille" in phrase and "première clôture sous la moyenne des 200 dernières" in phrase
    # ④ LE JUGE ENTIER, cours inventés : chaque prix d'achat et chaque jour de vente refaits à part
    g = dict(PF, tp="clôture < MM10", horizon="aucune")
    sg, faux = B.signal_de_la_fiche(".", g), []
    ops = B.jouer(g, FICTIFS, MN, sg, P)[0]
    for x in ops:
        z = FICTIFS[x["valeur"]]; d = [y["date"] for y in z]; j = d.index(x["date_entree"])
        k = next((k for k in range(j, len(z)) if k > 8 and z[k]["close"] * 10 < sum(y["close"] for y in z[k - 9:k + 1]) - 1e-6), None)
        fini = k is None or k + 1 >= len(z)
        attendu = (z[-1]["date"], z[-1]["close"]) if fini else (z[k + 1]["date"], z[k + 1]["open"])
        faux += [] if (x["date_sortie"], x["px"]) == attendu and (x["motif"] == "SIGNAL") != fini and abs(x["pe"] - min(z[j]["open"], z[j - 1]["close"] * .997)) < 1e-4 else [(x["date_entree"], x["date_sortie"], attendu)]
    st, ecrit = B.charger_module(B.trouver(".", "MODULE_STATISTIQUES"), "sta"), io.StringIO()
    with contextlib.redirect_stdout(ecrit):
        B.juger(g, ops, FICTIFS, set(P.calendrier_des_seances(FICTIFS)), MJ, st, P, mnemo=MN, mod_pos_sig=(sg,), racine=".")
    ecrit = ecrit.getvalue()
    juge = len(ops) > 20 and not faux and "POINT MORT           NON DEFINI — stop « sans stop »" in ecrit and COMMUN.MOTIF_PRIX_FIXE_SANS_HASARD in ecrit and "EN ÉCHEC" not in ecrit
    return main and admis and nommes and len(emp) == 4 and grille and dite and juge, (main, o, vite, admis, nommes, len(emp), grille, manques, dite, juge, len(ops), faux[:3])
print("RESULTATS " + json.dumps(res, ensure_ascii=False))
'''


def main(argv):
    """La ligne de commande : le programme du temps 1, avec les cas et les sabotages d'ici. [rend: 1] ①–⑪ : voir l'en-tête.
    [sort: non]"""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EPREUVES_DE_LA_VENTE_SUR_SIGNAL_Ven_25-12-2026.py")
    spec = importlib.util.spec_from_file_location("epreuves_du_temps_1", chemin)
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    base.CODE, base.SABOTAGES, base.__doc__ = CODE, SABOTAGES, __doc__
    return base.main(argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
