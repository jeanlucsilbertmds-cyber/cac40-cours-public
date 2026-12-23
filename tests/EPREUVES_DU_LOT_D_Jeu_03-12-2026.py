#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EPREUVES_DU_LOT_D_Jeu_03-12-2026.py — Jeu 03-12-2026 (Paris)
EN ESSAI · épreuve · Rôle : prouver, par des cas qui NOMMENT leur fonction et par des sabotages qui les font rougir, les
quatre lignes du lot D de la grille R-505 v2 (dividendes et taxe ; plan /home/claude/PLAN_R505/preuves/
PLAN_DES_57_CRITERES.md, partie 3). Simulation uniquement : aucun ordre réel.

USAGE
    python3 -B tests/EPREUVES_DU_LOT_D_Jeu_03-12-2026.py <racine> [--sans-sabotages]
    python3 -B tests/EPREUVES_DU_LOT_D_Jeu_03-12-2026.py --un-cas <CAS> <racine>      (protocole du prouveur)
    La racine peut être le dépôt lui-même : rien n'y est écrit. Chaque sabotage vit dans une racine faite de liens
    symboliques vers la racine, où seul le fichier saboté est une vraie copie, sous un dossier temporaire effacé à la fin.

LE SENS EN TÊTE — Les cas, chacun pour une ligne de la grille (donnees/GRILLE_R505_V2.csv) :
  D1  E3-JUGE-FIABLE   VRAIE LIGNE (R-732), fichier maître : Bureau Veritas achetée le 2025-06-20, détachement de 0,90 €
                       le 2025-07-01 (l'exemple de R-113 au REGISTRE). `JUGE_DES_STRATEGIES.jouer_une_entree` ne vend pas
                       au stop le 2025-07-01 ; le dividende crédité = quantité × rendement × clôture de la veille (lue
                       par `MODULE_POSITIONS.dividendes_de_la_position`) ; `net` = gain de prix + dividende − frais ;
                       `MODULE_POSITIONS.vendre` rend un stop baissé du montant.
  D2  E3-JUGE-FIABLE   VRAIE LIGNE, Engie, détachement du 2025-04-25 (le cas qu'A-656 demande : « une épreuve sur Engie
                       (25-04-2025) rougit si R-113 est retirée ») : la première séance d'achat d'avril 2025 dont la
                       position traverse le 2025-04-25 a ce détachement appliqué par `vendre`, au montant de la règle.
  D3  E3-JUGE-FIABLE   séries FABRIQUÉES, `MODULE_POSITIONS.vendre` : un détachement le jour de l'achat ne se crédite pas ;
                       un détachement un jour sans séance s'applique à la séance suivante, montant pris sur la clôture de
                       la séance d'avant ; « sans stop » reste « sans stop » ; sans `dividendes`, la vente d'avant.
  D4  E3-JUGE-FIABLE   VRAIES LIGNES : ArcelorMittal (MT, au maître depuis le 2026-07-31), la première position qui
                       traverse un détachement au montant inconnu (2026-08-06) → `dividendes_inconnus` ≥ 1, rien crédité ; une position du maître qui finit après la
                       couverture de la table des dividendes → `dividendes_couverts` faux.
  D5  E3-JUGE-FIABLE   `JUGE_DES_STRATEGIES.calibrer` sur le témoin du golden, avec le tableau des 100 trades et le golden
                       REFAITS avec les dividendes (lot D) : calibré, 100/100 sorties identiques.
  D6  E5-TTF-LISTES    `CONTROLER_LES_LISTES_DE_LA_TAXE.trous_des_listes` (qui passe par
                       `CONTRATS_DES_FICHIERS.frais_non_chiffrables` et `MODULE_POSITIONS.valeur_taxee`) : sur une
                       copie des listes privée des lignes de Teleperformance 2024 et 2025 (le VRAI trou d'A-1172, comblé le
                       17-12-2026, refabriqué ; A-1614 ④), le trou est vu, et ne l'est pas sur les vraies listes ; une ligne
                       2015 retirée d'une copie (une société présente en 2015) est vue.
  D7  E3-FRAIS-ET-TAXE et E5-TTF-TAUX  `MODULE_POSITIONS.frais_ordre` : pour chaque ligne de taxe datée du barème réel,
                       le jour de son début, la taxe prélevée sur l'achat de 100 000 € d'une valeur assujettie (VRAIE ligne
                       de VALEURS_TTF.csv) moins celle d'une valeur non assujettie = le TAUX ÉCRIT DANS LE TEXTE OFFICIEL
                       CITÉ par la ligne (« à 0,4 % ») × 100 000 € ; la veille, le taux de la ligne d'avant (0 avant le
                       2012-08-01). ET (C9-43, 05-12-2026) la DATE de début est confrontée à la phrase de sa source
                       (« à compter du 1er avril 2025 ») par la fonction `proprietes` (P1) de l'épreuve des dates,
                       IMPORTÉE (R-708 : deux définitions d'une même chose divergent toujours). Aucun taux ni aucune date
                       n'est écrit ici.
  D8  E5-TTF-TAUX      l'épreuve tests/EPREUVES_DES_DATES_DU_BAREME_Jeu_12-11-2026.py (P1, P2 et P3 : chaque taux cité
                       dans sa propre source), avec ses sabotages, rend 0.

① RÔLE — Jouer D1 à D8 sur la racine, puis chaque SABOTAGE sur les cas qu'il vise : chacun doit en faire tomber un.
② CONTEXTE D'APPEL — À la main (l'auteur, le superviseur, Cowork) ; épreuve courte du lot D.
③ ENTRÉE — La racine ; `--sans-sabotages` ; `--interne <racine> <travail> <cas,…>` est l'appel de soi-même ;
  `--un-cas <CAS> <racine>` est le PROTOCOLE D'UN CAS du prouveur des lignes branchées
  (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS) : CE cas seul, dans CE processus, par le même chemin que `--interne`
  (`jouer_dans_ce_processus`), code 0 vert · 1 rouge (une exception est un rouge) · 2 cas inconnu ou arguments faux.
  Ajouté le Ven 04-12-2026 (dette DETTE_UNCAS) : sans lui, le prouveur ne lançait jamais ce fichier et laissait
  E3-FRAIS-ET-TAXE, E3-JUGE-FIABLE, E5-TTF-LISTES et E5-TTF-TAUX NON_ÉPROUVÉES.
④ CONDITIONS D'ENTRÉE — La racine porte programmes/, tests/EPREUVES_DES_DATES_DU_BAREME_Jeu_12-11-2026.py, donnees/
  (cours_maitre.csv, TABLE_DES_DIVIDENDES.csv, BAREME_FRAIS.csv, VALEURS_TTF.csv, la composition et le calendrier),
  gouvernance/ (golden) et temoins/ (son témoin).
⑤ SORTIE — Le code de sortie : 0 si tous les cas tiennent ET si chaque sabotage fait tomber un cas qu'il vise ; 1 sinon ;
  2 si l'épreuve n'a pas pu tourner (ancre de sabotage introuvable ou non unique — R-734).
  [rend: 1]
⑥ TRAITEMENT — ① les cas, dans un processus neuf (`--interne`) · ② pour chaque sabotage : une racine de liens, le fichier
  visé recopié faussé, les cas visés rejoués dans un processus neuf · ③ verdict.
⑦ UNITÉ — Séances, dates AAAA-MM-JJ, euros.
⑧ POURQUOI — CONTROLER_LA_GRILLE n'accepte BRANCHÉ qu'avec une fonction et une épreuve qui existent et se nomment ; il ne
  prouve pas que l'épreuve rougit sans la fonction. « Une épreuve qui reste verte quand on retire ce qu'elle teste n'est
  pas une preuve, c'est une décoration » (instructions du projet, §7).
⑨ CE QUI CLOCHE — ① D1, D2, D4 lisent le fichier maître (2024 et après), qui grandit chaque soir : D4 cherche la position
  non couverte au lieu de la nommer. ② D5 suppose le golden et le tableau REFAITS par le lot D (sinon il tombe, à bon
  droit). ③ D6 ne prouve pas que les listes 2012-2023 sont COMPLÈTES : il prouve que le contrôle voit un trou ; les trous
  réels sont affichés (TechnipFMC 2017-2020 sans ligne, mesuré le 03-12-2026). ④ D7 prouve que le taux prélevé est le
  taux cité, et que la date de début est celle que la source écrit ; que la citation (taux et date) soit exacte repose
  sur le relevé à la main du texte officiel. ⑤ Aucun cours de 2000-2023 n'est lu (maître 2024+, témoin 2024-2026).
  ⑥ (C9-43) D7 lit P1 dans tests/EPREUVES_DES_DATES_DU_BAREME_Jeu_12-11-2026.py, fichier qui n'est pas une fonction de
  programmes/ : le prouveur des lignes, qui neutralise des fonctions de programmes/, ne peut pas retirer P1 ; une P1
  affaiblie dans ce fichier affaiblit D7 en silence (D8, qui joue les sabotages de ce fichier, tomberait).
⑩ EFFET — Écrit et efface un dossier temporaire (sous /dev/shm s'il existe) ; lance des sous-processus.
⑪ TERMINAISON — Sort par sys.exit ; chaque sous-processus est borné à 300 s. Un de mes appels peut-il ne pas revenir ? Non.
  [sort: oui]
"""
import csv
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
MP_, JS, CT, CL = ("programmes/MODULE_POSITIONS.py", "programmes/JUGE_DES_STRATEGIES.py",
                   "programmes/CONTRATS_DES_FICHIERS.py", "programmes/CONTROLER_LES_LISTES_DE_LA_TAXE.py")
BAR, TTF = "donnees/BAREME_FRAIS.csv", "donnees/VALEURS_TTF.csv"
DATES = "tests/EPREUVES_DES_DATES_DU_BAREME_Jeu_12-11-2026.py"

# LES SABOTAGES : (nom, ce qu'il retire, fichier visé, texte d'origine, texte saboté, cas visés) ; texte d'origine et texte
# saboté sont deux textes, ou deux tuples de textes remplacés dans l'ordre (`saboter_le_texte`, C9-43)
SABOTAGES = [
    ("SD1", "R-113 retirée de `vendre` (aucun détachement appliqué)", MP_,
     '    _a_detacher = [x for x in (dividendes or []) if x["date"] > serie[j]["date"]]',
     '    _a_detacher = []', ("D1", "D2", "D3", "D5")),
    ("SD2", "le dividende n'est plus ajouté au gain", JS,
     "    net = q * (px - pe) + _dividende - f_tot", "    net = q * (px - pe) - f_tot", ("D1",)),
    ("SD3", "montant pris sur la clôture du jour du détachement", MP_,
     '            _montant = _x["rendement"] * serie[k - 1]["close"]', '            _montant = _x["rendement"] * serie[k]["close"]',
     ("D1", "D2", "D3")),
    ("SD4", "un détachement le jour de l'achat est crédité", MP_,
     '    _a_detacher = [x for x in (dividendes or []) if x["date"] > serie[j]["date"]]',
     '    _a_detacher = [x for x in (dividendes or []) if x["date"] >= serie[j]["date"]]', ("D3",)),
    ("SD5", "le stop n'est plus baissé (l'objectif seul)", MP_,
     "                stop = round(stop - _montant, 5)\n", "                stop = round(stop - 0.0, 5)\n", ("D1", "D3")),
    ("SD6", "toute position est dite couverte", JS,
     '            "dividendes_couverts": bool(_div["couverte_jusqu_au"]) and d_sortie <= _div["couverte_jusqu_au"]}',
     '            "dividendes_couverts": True}', ("D4",)),
    ("SD7", "les dividendes au montant inconnu ne sont plus comptés", MP_,
     "            inconnus.append(l[\"date_detachement\"])", "            pass", ("D4",)),
    ("SD8", "la boucle « l'achat se chiffre-t-il ? » ne rend plus rien", CT,
     "        if manquent:\n            out.append((c, manquent))", "        if False:\n            out.append((c, manquent))",
     ("D6",)),
    ("SD9", "une valeur absente de la liste passe pour non taxée", MP_,
     '        raise FraisNonChiffrables(f"donnees/VALEURS_TTF.csv : {len(trouvees)} ligne(s) pour {valeur!r} en {annee} "',
     '        return False\n        raise FraisNonChiffrables(f"donnees/VALEURS_TTF.csv : {len(trouvees)} ligne(s) pour {valeur!r} en {annee} "',
     ("D6", "D7")),
    ("SD10", "début du 0,3 % décalé d'un jour dans le barème (donnée)", BAR,
     ",0.003,,,,2017-01-01,2025-03-31,", ",0.003,,,,2017-01-02,2025-03-31,", ("D7", "D8")),
    ("SD11", "taux de 0,4 % porté à 0,5 % dans le barème (donnée)", BAR,
     ",0.004,,,,2025-04-01,,", ",0.005,,,,2025-04-01,,", ("D7", "D8")),
    ("SD12", "toute valeur passe pour taxée", MP_,
     '    return drapeau == "OUI"\n', '    return True\n', ("D7",)),
    ("SD13", "la propriété P3 (taux cité dans sa source) retirée de l'épreuve des dates", DATES,
     "        ok3 = taux in l[\"source\"]", "        ok3 = True", ("D8",)),
    # C9-43 (RELU de Cowork du 05-12-2026, scénarios B1 et B3, recopiés) : une date de début déplacée AVEC la fin de la
    # ligne d'avant (le barème reste sans trou ni chevauchement, le taux reste juste) ; seul D7 est visé : D7 SEUL doit
    # tomber (D8 tomberait aussi, mais ne prouve pas la ligne pour le prouveur)
    ("SD14", "B1 : début du 0,4 % déplacé du 2025-04-01 au 2025-05-01, fin du 0,3 % au 2025-04-30 (donnée)", BAR,
     (",0.003,,,,2017-01-01,2025-03-31,", ",0.004,,,,2025-04-01,,"),
     (",0.003,,,,2017-01-01,2025-04-30,", ",0.004,,,,2025-05-01,,"), ("D7",)),
    ("SD15", "B3 : début du 0,3 % déplacé du 2017-01-01 au 2018-01-01, fin du 0,2 % au 2017-12-31 (donnée)", BAR,
     (",0.003,,,,2017-01-01,2025-03-31,", ",0.002,,,,2012-08-01,2016-12-31,"),
     (",0.003,,,,2018-01-01,2025-03-31,", ",0.002,,,,2012-08-01,2017-12-31,"), ("D7",)),
]


def saboter_le_texte(texte, avant, apres):
    """Applique un sabotage à un texte : un remplacement, ou plusieurs dans l'ordre.

    ① RÔLE — Fausser le fichier visé d'un sabotage. ② CONTEXTE D'APPEL — `main`, une fois par sabotage.
    ③ ENTRÉE — `texte` : le fichier visé · `avant`, `apres` : deux textes, ou deux tuples de même longueur (C9-43 : B1
      et B3 déplacent une date de début ET la fin de la ligne d'avant, deux lignes non voisines du barème).
    ④ CONDITIONS D'ENTRÉE — chaque `avant` figure une fois exactement dans `texte` (vérifié par `main` avant tout jeu).
    ⑤ SORTIE — UNE valeur : le texte faussé. [rend: 1]
    ⑥ TRAITEMENT — remplacer chaque `avant` par son `apres`, dans l'ordre.
    ⑦ UNITÉ — —. ⑧ POURQUOI — garder la table SABOTAGES lisible : une entrée, un sabotage, même s'il touche deux lignes.
    ⑨ CE QUI CLOCHE — deux tuples de longueurs différentes lèvent ValueError (zip strict).
    ⑩ EFFET — Aucun. ⑪ TERMINAISON — Rend la main ou lève. [sort: non]
    """
    if isinstance(avant, str):
        return texte.replace(avant, apres)
    for a, b in zip(avant, apres, strict=True):
        texte = texte.replace(a, b)
    return texte


def _module(racine, rel, nom):
    """Charge un fichier de la racine comme module. ① RÔLE — atteindre le code éprouvé, jamais une copie (R-708).
    ② CONTEXTE D'APPEL — les cas. ③ ENTRÉE — `racine`, `rel` (chemin relatif), `nom`. ④ CONDITIONS D'ENTRÉE — le
    fichier existe ; programmes/ de la racine est en tête de sys.path (`interne`). ⑤ SORTIE — UNE valeur : le module.
    [rend: 1] ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — — ⑧ POURQUOI — une racine saboteuse se charge comme la vraie.
    ⑨ CE QUI CLOCHE — — ⑩ EFFET — exécute le haut du fichier. ⑪ TERMINAISON — lève ce que lève l'import. [sort: non]
    """
    if nom in sys.modules:
        return sys.modules[nom]
    sp = importlib.util.spec_from_file_location(nom, os.path.join(racine, rel))
    m = importlib.util.module_from_spec(sp)
    sys.modules[nom] = m
    sp.loader.exec_module(m)
    return m


def _serie(J, cours, nom, date):
    """Rend (clé, série) de la valeur `nom` dont la série porte `date`. ① RÔLE — le maître porte deux graphies par
    valeur (« BUREAU VERITAS », « BUREAU_VERITAS ») : prendre celle qui a la séance. ② CONTEXTE D'APPEL — D1, D2, D4.
    ③ ENTRÉE — le juge, les cours, un nom, une date. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs : la clé, la
    série (None, None si aucune). [rend: 2] ⑥ TRAITEMENT — rapprochement par `cle_valeur` du juge. ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : la clé du juge. ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    for k, s in sorted(cours.items()):
        if J.cle_valeur(k) == J.cle_valeur(nom) and any(b["date"] == date for b in s):
            return k, s
    return None, None


def _maitre(racine, J):
    """Les cours du fichier maître (2024 et après) par le lecteur du juge. ① RÔLE — une lecture. ② CONTEXTE D'APPEL —
    D1, D2, D4. ③ ENTRÉE — racine, juge. ④ CONDITIONS D'ENTRÉE — donnees/cours_maitre.csv. ⑤ SORTIE — UNE valeur :
    {valeur : séances}. [rend: 1] ⑥ TRAITEMENT — `charger_cours`. ⑦ UNITÉ — — ⑧ POURQUOI — interdit du lot : aucun cours
    de 2000-2023. ⑨ CE QUI CLOCHE — — ⑩ EFFET — lit un fichier. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    return J.charger_cours(os.path.join(racine, "donnees", "cours_maitre.csv"))


def d1(racine):
    """E3-JUGE-FIABLE — Bureau Veritas, R-113 sur une vraie ligne. ① RÔLE — fiche en tête, D1. ② CONTEXTE D'APPEL —
    `interne`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — le maître porte BV le 2025-06-20 ; la table porte le
    détachement du 2025-07-01. ⑤ SORTIE — DEUX valeurs : vert ?, détail. [rend: 2] ⑥ TRAITEMENT — `jouer_une_entree`
    (barème du forfait historique, sans taxe à chiffrer), `dividendes_de_la_position`, `vendre`. ⑦ UNITÉ — euros.
    ⑧ POURQUOI — l'exemple écrit sous R-113 au REGISTRE. ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    J = _module(racine, JS, "JUGE_DES_STRATEGIES"); P = _module(racine, MP_, "MODULE_POSITIONS")
    v, s = _serie(J, _maitre(racine, J), "BUREAU_VERITAS", "2025-06-20")
    j = [b["date"] for b in s].index("2025-06-20")
    op = J.jouer_une_entree(v, s, j, 0.04, 0.025, 20, P, None, "HIST_FORFAIT_300")
    div = P.dividendes_de_la_position(v, "2025-06-20")
    x = [d for d in div["detachements"] if d["date"] == "2025-07-01"]
    k = max(i for i, b in enumerate(s) if b["date"] < "2025-07-01")
    montant = x[0]["rendement"] * s[k]["close"] if x else None
    q = 100000.0 / op["pe"]
    vente = P.vendre(s, j, {"tp": 0.04, "sl": 0.025, "horizon": 20}, "vendre", dividendes=div["detachements"])
    _, stop0 = P.seuils_de_vente(op["pe"], 0.04, 0.025)
    ok = (bool(x) and op["date_sortie"] != "2025-07-01" and abs(op["dividende"] - q * montant) < 1e-6
          and abs(op["net"] - (q * (op["px"] - op["pe"]) + op["dividende"] - op["frais"])) < 1e-6
          and op["dividendes_couverts"] and abs(vente["stop"] - round(stop0 - montant, 5)) < 1e-9)
    return ok, "BV 2025-06-20 : sortie %s %s, dividende %.2f € (montant %s par titre), net %.2f, stop %s (avant %s)" % (
        op["motif"], op["date_sortie"], op["dividende"], montant, op["net"], vente["stop"], stop0)


def d2(racine):
    """E3-JUGE-FIABLE — Engie, 2025-04-25 (A-656). ① RÔLE — fiche en tête, D2. ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — le maître porte Engie en avril 2025. ⑤ SORTIE — DEUX valeurs. [rend: 2]
    ⑥ TRAITEMENT — première séance d'avril 2025 dont la vente (avec dividendes) finit le 2025-04-25 ou après ; le
    détachement doit y être appliqué au montant de la règle. ⑦ UNITÉ — euros par titre. ⑧ POURQUOI — A-656, « à faire ».
    ⑨ CE QUI CLOCHE — la séance n'est pas écrite : elle est cherchée. ⑩ EFFET — — ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    J = _module(racine, JS, "JUGE_DES_STRATEGIES"); P = _module(racine, MP_, "MODULE_POSITIONS")
    v, s = _serie(J, _maitre(racine, J), "ENGIE", "2025-04-24")
    dates = [b["date"] for b in s]
    k = max(i for i, d in enumerate(dates) if d < "2025-04-25")
    for j, d in enumerate(dates):
        if not ("2025-04-01" <= d < "2025-04-25"):
            continue
        div = P.dividendes_de_la_position(v, d)
        vente = P.vendre(s, j, {"tp": 0.04, "sl": 0.025, "horizon": 20}, "vendre", dividendes=div["detachements"])
        if vente and vente["date_sortie"] >= "2025-04-25":
            r = [x for x in div["detachements"] if x["date"] == "2025-04-25"]
            attendu = r[0]["rendement"] * s[k]["close"] if r else None
            ok = bool(r) and any(dd == "2025-04-25" and abs(m - attendu) < 1e-9 for dd, m in vente["detachements"])
            return ok, "Engie achetée le %s, sortie %s %s, détachements appliqués %s (attendu %.4f le 2025-04-25)" % (
                d, vente["motif"], vente["date_sortie"], vente["detachements"], attendu or -1)
    return False, "aucune position d'avril 2025 ne traverse le 2025-04-25"


def d3(racine):
    """E3-JUGE-FIABLE — séries fabriquées, `vendre`. ① RÔLE — fiche en tête, D3. ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — quatre ventes,
    attendus écrits à la main : (a) détachement le jour d'achat, rien appliqué ; (b) détachement un jour sans séance
    (2030-01-06), appliqué le 2030-01-07, montant 0,03 × 100 (clôture du 2030-01-03) = 3, stop 97,5 → 94,5, pas de vente
    au saut du 2030-01-07 ; (c) « sans stop » : le stop rendu reste la sentinelle ; (d) sans `dividendes` : la vente
    d'avant, sans clé « dividende ». ⑦ UNITÉ — euros. ⑧ POURQUOI — les bords de R-113. ⑨ CE QUI CLOCHE — — ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    P = _module(racine, MP_, "MODULE_POSITIONS"); C = _module(racine, "programmes/COMMUN.py", "COMMUN")
    def b(d, o, h, l, c):
        return {"date": "2030-01-%02d" % d, "open": o, "high": h, "low": l, "close": c, "volume": 1}
    s = [b(1, 100, 100, 100, 100), b(2, 100, 101, 99, 100), b(3, 100, 101, 99, 100), b(7, 97, 98, 96.5, 97)] + \
        [b(8 + i, 97, 98, 96.5, 97) for i in range(20)]
    v = {"tp": 0.04, "sl": 0.025, "horizon": 20}
    a = P.vendre(s, 1, v, "vendre", dividendes=[{"date": "2030-01-02", "rendement": 0.03}])
    bb = P.vendre(s, 1, v, "vendre", dividendes=[{"date": "2030-01-06", "rendement": 0.03}])
    c = P.vendre(s, 1, {"tp": 0.04, "sl": C.STOP_AUCUN, "horizon": 20}, "vendre",
                 dividendes=[{"date": "2030-01-06", "rendement": 0.03}])
    d = P.vendre(s, 1, v, "vendre")
    ok_a = a["dividende"] == 0 and a["detachements"] == [] and a["motif"].startswith("SL")
    ok_b = (bb["detachements"] == [("2030-01-06", 3.0)] and abs(bb["stop"] - 94.5) < 1e-9 and bb["motif"] == "HORIZON"
            and abs(bb["dividende"] - 3.0) < 1e-12)
    ok_c = c["stop"] is C.STOP_AUCUN and abs(c["dividende"] - 3.0) < 1e-12
    ok_d = "dividende" not in d and d["motif"].startswith("SL") and d["date_sortie"] == "2030-01-07"
    return ok_a and ok_b and ok_c and ok_d, "a %s · b %s · c %s · d %s" % (
        (a["motif"], a["dividende"]), (bb["motif"], bb["stop"], bb["detachements"]), (c["stop"], c["dividende"]),
        (d["motif"], d["date_sortie"]))


def d4(racine):
    """E3-JUGE-FIABLE — inconnus et couverture, vraies lignes. ① RÔLE — fiche en tête, D4. ② CONTEXTE D'APPEL —
    `interne`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — MT au maître (2026-08-03) ; le maître dépasse la
    couverture de la table. ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — la première position de MT qui traverse un
    détachement au montant inconnu ; puis la
    première position du maître dont la sortie dépasse `couverte_jusqu_au`. ⑦ UNITÉ — — ⑧ POURQUOI — fragment DIV :
    « une ligne MONTANT INCONNU ne se crédite pas, et cela se dit » ; « au-delà, l'absence de ligne veut dire on ne sait
    pas ». ⑨ CE QUI CLOCHE — — ⑩ EFFET — — ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    J = _module(racine, JS, "JUGE_DES_STRATEGIES"); P = _module(racine, MP_, "MODULE_POSITIONS")
    cours = _maitre(racine, J)
    v, s = _serie(J, cours, "ARCELORMITTAL", "2026-08-03")
    inc = P.dividendes_de_la_position(v, s[0]["date"])["inconnus"]
    op = None
    for j, b in enumerate(s):      # la première position du maître qui traverse un détachement au montant inconnu
        o = J.jouer_une_entree(v, s, j, 0.04, 0.025, 20, P, None, "HIST_FORFAIT_300") if j < len(s) - 1 else None
        if o and any(b["date"] < d <= o["date_sortie"] for d in inc):
            op = dict(o, date_entree=b["date"]); break
    ok1 = op is not None and op["dividendes_inconnus"] >= 1 and op["dividende"] == 0
    hors = None
    v2, s2 = _serie(J, cours, "VINCI", "2026-10-20")
    couv = P.dividendes_de_la_position(v2, "2026-10-20")["couverte_jusqu_au"]
    for j2, b2 in enumerate(s2):
        if b2["date"] < "2026-10-01":
            continue
        o2 = J.jouer_une_entree(v2, s2, j2, 0.04, 0.025, 20, P, None, "HIST_FORFAIT_300")
        if o2 and o2["date_sortie"] > couv:
            hors = (b2["date"], o2["date_sortie"], o2["dividendes_couverts"])
            break
    ok2 = hors is not None and hors[2] is False
    return ok1 and ok2, "MT (inconnus %s) : %s · Vinci couverte jusqu'au %s : %s" % (
        inc, op and (op["date_entree"], op["date_sortie"], op["dividendes_inconnus"], op["dividende"]), couv, hors)


def d5(racine):
    """E3-JUGE-FIABLE — le calibrage sur l'étalon refait. ① RÔLE — fiche en tête, D5. ② CONTEXTE D'APPEL — `interne`.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — golden, témoin, tableau des 100 trades, référentiel. ⑤ SORTIE — DEUX
    valeurs. [rend: 2] ⑥ TRAITEMENT — `calibrer` du juge, comme `main` l'appelle sur le témoin. ⑦ UNITÉ — — ⑧ POURQUOI —
    « chiffres de référence refaits avec les dividendes » (loi, étape 3 ; n°46 ; A-656). ⑨ CE QUI CLOCHE — `calibrer` ne
    compare pas les gains (son ⑧) : D1 et D2 le font. ⑩ EFFET — lit le témoin. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    J = _module(racine, JS, "JUGE_DES_STRATEGIES"); P = _module(racine, MP_, "MODULE_POSITIONS")
    # chemins par motif, sans `trouver` : `trouver` parcourt par os.walk, qui ne suit pas les dossiers liés d'une racine
    # de sabotage (un premier jet tombait là par une exception, pas par le calibrage)
    import glob
    un = lambda motif: (lambda l: l[0] if len(l) == 1 else None)(sorted(glob.glob(os.path.join(racine, motif))))
    golden = json.load(open(un("gouvernance/golden_tests_*.json"), encoding="utf-8"))
    tem, tab = un("temoins/TEMOIN_cac40_ohlcv_JEU_DU_GOLDEN*.csv"), un("donnees/TABLEAU_100_TRADES_C5E10_*.csv")
    mnemo = J.table_mnemoniques(un("donnees/REFERENTIEL_VALEURS*.csv"))
    ok, lignes = J.calibrer(J.charger_cours(tem), mnemo, racine, P, golden, tem, tab)
    vert = ok and any("100/100" in l for l in lignes)
    # vert : la ligne des sorties ; rouge : toutes les lignes, pour que la raison de la chute se lise
    cles = [l for l in lignes if "sorties :" in l or "juge des strat" in l]
    return vert, " | ".join(l.strip() for l in (cles if (vert or cles) else lignes))[:600]


def d6(racine):
    """E5-TTF-LISTES — le contrôle des listes voit un trou de deux ans et un trou d'un an. ① RÔLE — fiche en tête, D6.
    ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — composition, calendrier, listes.
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — `trous_des_listes` sur 2012-08-01 → 2025-12-31, sur une racine
    de liens où VALEURS_TTF.csv perd les lignes TEP de 2024 et 2025 : c'est le trou RÉEL d'avant le 17-12-2026 (relevé
    comblé par A-550), refabriqué ; la racine telle quelle ne doit pas le voir ; puis sur une seconde
    racine de liens où VALEURS_TTF.csv perd la ligne 2015 d'une société présente en 2015 (la première ligne « OUI »
    de 2015 dont le mnémonique est porté par une société de la composition de 2015), sur 2015 seule. ⑦ UNITÉ — années.
    ⑧ POURQUOI — plan, ligne E5-TTF-LISTES : « un contrôle par programme ». Le trou de TEP était attendu dans les VRAIES
    listes jusqu'au 22-12-2026 : comblé le 17-12-2026, il a fait rougir D6 sans défaut du contrôle (A-1614 ④) ; une
    épreuve ne s'appuie plus sur un défaut des données qui a vocation à disparaître. ⑨ CE QUI CLOCHE — fiche en tête, ⑨ ③.
    ⑩ EFFET — un dossier sous le travail. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    CLm = _module(racine, CL, "CONTROLER_LES_LISTES_DE_LA_TAXE")
    trous = CLm.trous_des_listes(racine, "2012-08-01", "2025-12-31")
    J = _module(racine, JS, "JUGE_DES_STRATEGIES")
    pres = J.presence_des_societes(racine, "2015-01-01", "2015-12-31")
    portes = {m for s in pres.values() if s["jours"] for m in s["mnemoniques"]}
    texte = open(os.path.join(racine, TTF), encoding="utf-8", newline="").read()
    sans_tep = [l for l in texte.splitlines(keepends=True) if not l.startswith(("2024,TEP,", "2025,TEP,"))]
    retirees = len(texte.splitlines()) - len(sans_tep)
    avant = os.path.join(TRAVAIL, "racine_d6_tep")
    _racine_de_liens(racine, avant, TTF, "".join(sans_tep))
    tep = [list(a) for n, m, a in CLm.trous_des_listes(avant, "2012-08-01", "2025-12-31") if "TEP" in m]
    ok1 = retirees == 2 and tep == [["2024", "2025"]] and not [a for n, m, a in trous if "TEP" in m]
    cible = next(l for l in texte.splitlines(keepends=True) if l.startswith("2015,") and ",OUI," in l
                 and l.split(",")[1].upper() in portes)
    autre = os.path.join(TRAVAIL, "racine_d6")
    _racine_de_liens(racine, autre, TTF, texte.replace(cible, ""))
    trous2 = CLm.trous_des_listes(autre, "2015-01-01", "2015-12-31")
    vu = [a for n, m, a in trous2 if cible.split(",")[1].upper() in m]
    ok2 = vu == [["2015"]] or vu == [("2015",)] or (len(vu) == 1 and list(vu[0]) == ["2015"])
    return ok1 and ok2, "trous réels : %s · TEP 2024-2025 retirée (%d lignes) → vue : %s · ligne 2015 retirée %s → vue : %s" % (
        [(n, a) for n, m, a in trous], retirees, tep, cible.split(",")[1], vu)


def _taux_cite(source):
    """Rend le taux (fraction) que la source cite sous la forme « à 0,4 % », ou None. ① RÔLE — lire le taux dans le
    TEXTE OFFICIEL cité, jamais dans `taux_fraction`. ② CONTEXTE D'APPEL — D7. ③ ENTRÉE — le texte de la source.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : une fraction, ou None si la source cite zéro ou plusieurs taux
    différents. [rend: 1] ⑥ TRAITEMENT — expression « à <n>,<n> % ». ⑦ UNITÉ — fraction. ⑧ POURQUOI — E5-TTF-TAUX :
    taux vérifiés sur le texte. ⑨ CE QUI CLOCHE — un taux sans virgule (« à 1 % ») n'est pas lu. ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    t = {m.group(1) for m in re.finditer(r"à (\d+,\d+) %", source)}
    return float(t.pop().replace(",", ".")) / 100 if len(t) == 1 else None


def d7(racine):
    """E3-FRAIS-ET-TAXE et E5-TTF-TAUX — la taxe prélevée par `frais_ordre` est le taux cité, à la date que cite la source.
    ① RÔLE — fiche en tête, D7. ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — le
    barème réel a des lignes de taxe datées ; VALEURS_TTF porte, l'année de chaque début, une valeur OUI et une NON ;
    la racine porte tests/EPREUVES_DES_DATES_DU_BAREME_Jeu_12-11-2026.py (DATES).
    ⑤ SORTIE — DEUX valeurs. [rend: 2] ⑥ TRAITEMENT — pour chaque ligne datée (par début croissant) : ① la DATE — la
    fonction `proprietes` de DATES (P1 : « à compter du <début en lettres> » dans SA source ; P3 : son taux dans sa
    source), importée et appelée sur CETTE ligne seule, ne doit rendre aucune faute ; ② le jour du début et la veille,
    taxe = frais_ordre(OUI) − frais_ordre(NON) sur 100 000 € ; attendu le jour du début : taux cité × 100 000 ; la
    veille : taux cité de la ligne d'avant (0 pour la première). ⑦ UNITÉ — euros, au centime ; dates AAAA-MM-JJ.
    ⑧ POURQUOI — n°78, R-708, A-1078 ; A-635. C9-43 (RELU de Cowork du 05-12-2026, 949295b93 ; superviseur C9,
    05h53, DE FOND ; A-1309) : sans ①, une date de début déplacée au barème avec la fin de la ligne d'avant (B1 :
    2025-04-01 → 2025-05-01 ; B3 : 2017 → 2018) laissait D7 VERT et le prouveur rendait « PROUVÉE E5-TTF-TAUX », alors
    que la loi dit « taux et dates … VÉRIFIÉS sur les textes officiels … jour exact compris ». La fonction est
    IMPORTÉE de DATES, pas recopiée (R-708 : deux définitions d'une même chose divergent toujours). Une ligne seule
    est passée : P2 (la suite des lignes) ne s'y applique pas, il reste à D8.
    ⑨ CE QUI CLOCHE — les valeurs OUI et NON sont les premières de la liste de l'année (ordre du fichier) ; ① dépend
    d'un fichier de tests/ (⑨ ⑥ de l'en-tête). ⑩ EFFET — lit le barème et les listes ; exécute le haut de DATES
    (définitions, et `RACINE` lu dans sys.argv sans effet). ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    import datetime
    P = _module(racine, MP_, "MODULE_POSITIONS")
    dates_du_bareme = _module(racine, DATES, "EPREUVES_DES_DATES_DU_BAREME")
    lignes = sorted((l for l in P._lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS")
                     if l["nom_bareme"] == "REEL" and l["nature"] == "ttf" and l["instrument"] == "action" and l["debut"]),
                    key=lambda l: l["debut"])
    listes = P._lire_un_tableau("VALEURS_TTF.csv", "VALEURS_TTF")
    def deux(annee):
        """Une valeur assujettie et une non assujettie d'une année. ① RÔLE — les deux valeurs dont la différence de frais
        est la taxe. ② CONTEXTE D'APPEL — `taxe`. ③ ENTRÉE — `annee` : « AAAA ». ④ CONDITIONS D'ENTRÉE — VALEURS_TTF
        porte une ligne OUI (non radiée) et une NON cette année-là (sinon StopIteration). ⑤ SORTIE — DEUX valeurs : les
        mnémoniques OUI et NON. [rend: 2] ⑥ TRAITEMENT — la première de chaque sorte, dans l'ordre du fichier.
        ⑦ UNITÉ — —. ⑧ POURQUOI — de VRAIES lignes de la liste (R-732). ⑨ CE QUI CLOCHE — ⑨ de `d7`. ⑩ EFFET — —.
        ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
        oui = next(l["mnemonique"] for l in listes if l["annee"] == annee and l["assujettie"] == "OUI"
                   and not l["taxee_jusqu_au"])
        non = next(l["mnemonique"] for l in listes if l["annee"] == annee and l["assujettie"] == "NON")
        return oui, non
    def taxe(date):
        """La taxe prélevée sur un achat de 100 000 € à une date. ① RÔLE — le chiffre que D7 confronte au taux cité.
        ② CONTEXTE D'APPEL — la boucle de `d7`. ③ ENTRÉE — `date` : AAAA-MM-JJ. ④ CONDITIONS D'ENTRÉE — celles de
        `deux`. ⑤ SORTIE — TROIS valeurs : la taxe au centime, la valeur OUI, la valeur NON. [rend: 3]
        ⑥ TRAITEMENT — frais_ordre(OUI) − frais_ordre(NON), 1 000 titres à 100 €, barème REEL. ⑦ UNITÉ — euros.
        ⑧ POURQUOI — la taxe seule, les frais de courtage s'annulant. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit le barème.
        ⑪ TERMINAISON — Rend la main ou lève. [sort: non]"""
        oui, non = deux(date[:4])
        f = lambda v: P.frais_ordre(1000.0, 100.0, v, date, "achat", "REEL")
        return round(f(oui) - f(non), 2), oui, non
    det, ok, avant = [], bool(lignes), 0.0
    for l in lignes:
        cite = _taux_cite(l["source"])
        fautes_de_date, _ = dates_du_bareme.proprietes([l])
        veille = (datetime.date.fromisoformat(l["debut"]) - datetime.timedelta(days=1)).isoformat()
        t_j, oui, non = taxe(l["debut"])
        t_v, _, _ = taxe(veille) if int(veille[:4]) >= 2012 else (0.0, "", "")
        ok = (ok and not fautes_de_date and cite is not None and t_j == round(cite * 100000, 2)
              and t_v == round(avant * 100000, 2))
        det.append("%s : date dans sa source %s, cité %s, prélevé %s (%s/%s), veille %s" % (
            l["debut"], "oui" if not fautes_de_date else "NON (%s)" % " · ".join(fautes_de_date), cite, t_j, oui, non,
            t_v))
        avant = cite or 0.0
    return ok, " · ".join(det)


def d8(racine):
    """E5-TTF-TAUX — l'épreuve des dates du barème, P3 comprise, rend 0 avec ses sabotages. ① RÔLE — fiche en tête, D8.
    ② CONTEXTE D'APPEL — `interne`. ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — l'épreuve existe. ⑤ SORTIE — DEUX
    valeurs. [rend: 2] ⑥ TRAITEMENT — sous-processus, `--saboter`. ⑦ UNITÉ — — ⑧ POURQUOI — R-708 : la réutiliser.
    ⑨ CE QUI CLOCHE — son verdict est le sien. ⑩ EFFET — un processus. ⑪ TERMINAISON — borné à 120 s. [sort: non]
    """
    p = subprocess.run([sys.executable, "-I", os.path.join(racine, DATES), racine, "--saboter"], capture_output=True,
                       text=True, timeout=120)
    return p.returncode == 0 and "P3" in p.stdout, "code %d · %s" % (p.returncode, p.stdout.strip().splitlines()[-1:])


CAS = (("D1", d1), ("D2", d2), ("D3", d3), ("D4", d4), ("D5", d5), ("D6", d6), ("D7", d7), ("D8", d8))
TRAVAIL = None


def _racine_de_liens(source, cible, rel, texte):
    """Fabrique une racine faite de liens vers `source`, où seul `rel` est un vrai fichier, au contenu `texte`.

    ① RÔLE — Saboter un fichier sans copier le dépôt (une seule copie à la fois, consigne du lot). ② CONTEXTE D'APPEL —
    `main` (sabotages), D6. ③ ENTRÉE — `source`, `cible` (dossier à créer), `rel` (chemin relatif à un niveau sous la
    racine : « programmes/X.py », « donnees/X.csv », « tests/X.py »), `texte`. ④ CONDITIONS D'ENTRÉE — `cible` n'existe
    pas. ⑤ SORTIE — aucune valeur. [rend: rien] ⑥ TRAITEMENT — un lien par entrée de la racine (sauf .git) ; programmes/
    toujours recopié pour de vrai (le juge résout le chemin du module de signal et refuse ce qui sort de la racine) ; le
    dossier de `rel` recréé avec un lien par entrée ; `rel` écrit. ⑦ UNITÉ — — ⑧ POURQUOI — les programmes trouvent leurs voisins
    par le chemin NON résolu de leur fichier (`os.path.abspath(__file__)`) : la racine de liens est vue comme une racine.
    ⑨ CE QUI CLOCHE — un programme qui résoudrait ses liens (`realpath`) lirait la vraie racine : le sabotage ne
    mordrait pas, et l'épreuve le dirait (AUCUN CAS NE TOMBE). ⑩ EFFET — écrit sous `cible`. ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    haut, nom = rel.split("/", 1)
    os.makedirs(cible)
    for e in os.listdir(source):
        if e not in (".git", haut, "programmes"):
            os.symlink(os.path.join(source, e), os.path.join(cible, e))
    # programmes/ est TOUJOURS une vraie copie (11 Mo) : le juge refuse un module de signal dont le chemin RÉSOLU sort
    # de la racine (un premier jet faisait tomber D5 par ce refus, pas par le calibrage)
    shutil.copytree(os.path.join(source, "programmes"), os.path.join(cible, "programmes"), symlinks=False,
                    ignore=shutil.ignore_patterns("__pycache__"))
    if haut != "programmes":
        os.makedirs(os.path.join(cible, haut))
        for e in os.listdir(os.path.join(source, haut)):
            if e != nom:
                os.symlink(os.path.join(source, haut, e), os.path.join(cible, haut, e))
    open(os.path.join(cible, rel), "w", encoding="utf-8", newline="").write(texte)


def jouer_dans_ce_processus(racine, travail, noms):
    """Joue les cas nommés dans CE processus et rend leurs résultats. ① RÔLE — le seul endroit qui joue un cas : `interne`
    (sous-processus de `main`) et le protocole « --un-cas » (prouveur) passent par ici (R-708). ② CONTEXTE D'APPEL —
    `interne`, `main`. ③ ENTRÉE — `racine`, `travail`, `noms`. ④ CONDITIONS D'ENTRÉE — un processus neuf (les modules
    chargés par `_module` restent en cache dans sys.modules). ⑤ SORTIE — UNE valeur : la liste [(nom, vert, détail)],
    dans l'ordre de CAS. [rend: 1] ⑥ TRAITEMENT — programmes/ de la racine en tête de sys.path ; dossier courant = la
    racine ; chaque cas sous try (une exception rend le cas faux, nommée — R-734). ⑦ UNITÉ — — ⑧ POURQUOI — les modules
    d'une racine saboteuse ne se mêlent pas aux vrais. ⑨ CE QUI CLOCHE — un nom inconnu est ignoré ici (l'appelant le
    refuse avant). ⑩ EFFET — écrit sous `travail` ; change le dossier courant. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    global TRAVAIL
    TRAVAIL = travail
    os.makedirs(travail, exist_ok=True)
    os.chdir(racine)
    sys.path.insert(0, os.path.join(racine, "programmes"))
    r = []
    for nom, f in CAS:
        if nom not in noms:
            continue
        try:
            ok, detail = f(racine)
        except Exception as e:   # noqa: BLE001 — une exception rend le cas faux, nommée
            ok, detail = False, "EXCEPTION %s: %s" % (type(e).__name__, e)
        r.append((nom, bool(ok), str(detail)))
    return r


def interne(racine, travail, noms):
    """Joue les cas nommés dans ce processus et les écrit en JSON. ① RÔLE — isoler une racine. ② CONTEXTE D'APPEL —
    `main`, par sous-processus. ③ ENTRÉE — `racine`, `travail`, `noms`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — aucune
    valeur ; une ligne « @@RESULTATS@@ ». [rend: rien] ⑥ TRAITEMENT — `jouer_dans_ce_processus`, puis JSON.
    ⑦ UNITÉ — — ⑧ POURQUOI — les modules d'une racine saboteuse ne se mêlent pas aux vrais. ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit sous `travail`. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    r = jouer_dans_ce_processus(racine, travail, noms)
    print("@@RESULTATS@@" + json.dumps(r, ensure_ascii=False))


def jouer_les_cas(racine, travail, noms):
    """Lance `interne` dans un processus neuf ; rend [(nom, vert, détail)]. ① RÔLE — un processus par racine.
    ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — `racine`, `travail`, `noms`. ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE
    liste. [rend: 1] ⑥ TRAITEMENT — sous-processus borné ; une sortie illisible rend un cas faux. ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — voir `interne`. ⑨ CE QUI CLOCHE — — ⑩ EFFET — un processus. ⑪ TERMINAISON — délai 300 s. [sort: non]
    """
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--interne", racine, travail, ",".join(noms)],
                       capture_output=True, text=True, timeout=300)
    for l in p.stdout.splitlines():
        if l.startswith("@@RESULTATS@@"):
            return [tuple(x) for x in json.loads(l[len("@@RESULTATS@@"):])]
    return [("sortie illisible", False, (p.stdout + p.stderr)[-400:])]


def main(argv):
    """Verdict. ① RÔLE — cas vrais, puis sabotages. ② CONTEXTE D'APPEL — le bas du fichier. ③ ENTRÉE — `argv`.
    ④ CONDITIONS D'ENTRÉE — — ⑤ SORTIE — UNE valeur : 0, 1 ou 2. [rend: 1] ⑥ TRAITEMENT — ⓪ « --un-cas CAS RACINE » :
    ce cas seul par `jouer_dans_ce_processus`, dossier de travail temporaire effacé, 0/1 (2 : cas inconnu) · ① cas D1 à D8 · ② si tous
    verts et sans --sans-sabotages : chaque sabotage, dans une racine de liens, rejoue ses cas visés ; au moins un doit
    tomber. ⑦ UNITÉ — — ⑧ POURQUOI — instructions §7. ⑨ CE QUI CLOCHE — un sabotage ne rejoue que ses cas visés.
    ⑩ EFFET — dossier temporaire, effacé. ⑪ TERMINAISON — rend la main. [sort: non]
    """
    if argv[1:2] == ["--interne"]:
        interne(argv[2], argv[3], argv[4].split(","))
        return 0
    if argv[1:2] == ["--un-cas"]:
        # PROTOCOLE_D_UN_CAS (CONTRATS_DES_FICHIERS.OPTION_D_UN_CAS ; lot M1FUS12, A-1160)
        if len(argv) != 4 or argv[2] not in dict(CAS):
            print("UN CAS : cas inconnu ou arguments faux : %s" % argv[2:])
            return 2
        travail = tempfile.mkdtemp(prefix="lot_d_un_cas_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
        try:
            ((nom, ok, detail),) = jouer_dans_ce_processus(os.path.abspath(argv[3]), travail, [argv[2]])
        finally:
            shutil.rmtree(travail, ignore_errors=True)
        print("%s %s : %s" % ("VERT " if ok else "ROUGE", nom, detail[:400]))
        return 0 if ok else 1
    opts = [a for a in argv[1:] if a.startswith("--")]
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if len(pos) != 1 or set(opts) - {"--sans-sabotages"}:
        print(__doc__.split("LE SENS")[0])
        return 2
    source = os.path.abspath(pos[0])
    for nom, quoi, cible, avant, apres, vises in SABOTAGES:
        for a in ((avant,) if isinstance(avant, str) else avant):
            n = open(os.path.join(source, cible), encoding="utf-8").read().count(a)
            if n != 1:
                print("❌ IMPOSSIBLE — ancre du sabotage %s trouvée %d fois dans %s" % (nom, n, cible))
                return 2
    travail = tempfile.mkdtemp(prefix="lot_d_", dir="/dev/shm" if os.path.isdir("/dev/shm") else None)
    rouge = False
    try:
        for nom, ok, detail in jouer_les_cas(source, os.path.join(travail, "vrai"), [c for c, _ in CAS]):
            rouge |= not ok
            print("%s %s : %s" % ("✅" if ok else "❌", nom, detail[:400]))
        if rouge or "--sans-sabotages" in opts:
            return 1 if rouge else 0
        for nom, quoi, cible, avant, apres, vises in SABOTAGES:
            sab = os.path.join(travail, "racine_" + nom)
            texte = open(os.path.join(source, cible), encoding="utf-8", newline="").read()
            _racine_de_liens(source, sab, cible, saboter_le_texte(texte, avant, apres))
            vus = jouer_les_cas(sab, os.path.join(travail, nom), list(vises))
            tombes = [n for n, ok, _ in vus if not ok]
            rouge |= not tombes
            print("%s %s %s (%s) → %s" % ("✅" if tombes else "❌", nom, quoi, cible,
                                          "tombe(nt) : " + " · ".join(tombes) if tombes else "AUCUN CAS NE TOMBE"))
            for n, ok, d in vus:
                if not ok:
                    print("      %s : %s" % (n, d[:220]))
            shutil.rmtree(sab, ignore_errors=True)
        return 1 if rouge else 0
    finally:
        shutil.rmtree(travail, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
