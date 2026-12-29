#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ESSAI SUR VRAIS COURS DU HASARD À MÉTÉO ÉGALE (A-1668) — ESSAIS A ET B LUS LE 28-12-2026 À 21H23 ; ESSAI B2 PRÉPARÉ, JAMAIS LANCÉ. SIMULATION UNIQUEMENT.

LE SENS : combien de stratégies SANS talent passent à tort au seuil de 5 sur 100, sur les vrais cours du 03-01-2000 au 12-10-2018 ?
Essais A et B du superviseur R-759 du 28-12-2026 (ROUE_METHODE.md), méthode D (CONDITIONS_DE_MARCHE.md) corrigée :
la plus faible de deux notes (CONTRE_EXPERTISE_METEO_EGALE.md). Le calcul est celui du dépôt
(`MODULE_JUGEMENT.comparer_a_meteo_egale`), rien n'est recopié ; il ne tire rien au sort.
  ESSAI A — achats au hasard sur vrais cours, 1 000 fausses stratégies par forme.
    A1 : environ 20 000 achats en 40 suites, gardés 5 séances après le signal, vendus à la clôture (forme de C-102).
    A2 : 14 000 achats, durées de 2 à 30 séances, vendus à l'ouverture (forme de C-107).
    A3 : 170 achats à prix fixé 5 % sous la clôture, exécutés, gardés 5 séances après l'achat, vendus à la clôture (forme de C-105).
    A4 : achats au hasard les seuls jours où l'agitation du marché sur 21 séances est dans son quart le plus haut, gardés jusqu'à son
      retour sous la médiane.
  ESSAI B — le sens de chaque séance tiré à pile ou face, le même pour toutes les actions, hausse moyenne retirée ; les quatre règles
    C-102, C-105, C-107, C-110 y sont jouées avec les signaux et les ventes du dépôt, 1 500 tirages. AJOUT : une fausse stratégie de
    chaque forme A1 à A4 y est jouée aussi, à chaque tirage (« A1-B » à « A4-B »).
  ESSAI B2 (préparé le 29-12-2026, PAS lancé) — le même pile ou face, sur 1 500 histoires NEUVES, pour les quatre règles du livre déjà
    passées au tri et jamais essayées sur des vrais cours : C-103, C-104, C-327, C-328, telles que leurs fiches les décrivent. À LIRE
    AVANT leurs nouvelles notes : une note vue d'abord pousserait à lire l'essai comme elle arrange. MÊME RÈGLE DE LECTURE QUE B, écrite
    ici avant tout lancement : pour chaque règle et chaque durée, au-dessus de 7,5 sur 100, REFUS ; de 2,5 à 7,5, ACCEPTÉ ; au-dessous
    de 2,5, ARRÊT ET QUESTION À JEAN-LUC. Un seul refus : aucune des quatre ne se note, et Jean-Luc décide de la suite.
POURQUOI L'ESSAI A SEUL NE CONCLUT PAS (mesuré le 28-12-2026, 300 mondes inventés de 1 200 séances, 5 fausses stratégies chacun) : sur une
seule histoire, les fausses stratégies d'une même forme partagent leur chance. Elle fait 99 % de la variance de la note pour A4, 82 %
pour A3, 13 % pour A2, 7 % pour A1. En moyenne sur les mondes, 4,7 à 8,1 passent au seuil 5 ; sur UN monde, A4 donne souvent 0 ou 100.
La vraie bourse n'a qu'une histoire. Seul B, qui en fabrique 1 500, se lit comme un taux.
DEUX DURÉES à chaque fois : toute la période, puis « /ex », la durée de l'examen : seules les 1 329 dernières séances avant le 12-10-2018
sont jugées, les précédentes font l'historique du réglage. C'est là que la contre-expertise trouvait les plus gros écarts.

LECTURE FIXÉE D'AVANCE (28-12-2026, avant tout vrai cours), faite UNE fois par `--assembler`, sur TOUS les tirages réunis, jamais avant :
  · INCONNU, code 2 : une tranche ou un tirage manque, aucune mesure, ou plus de 1 tirage sur 100 impossible.
    Les impossibles se lisent FORME PAR FORME (règle fixée le 28-12-2026 à 18h38, voir RESULTATS/REGLE_FIXEE_AVANT_LANCEMENT.txt ;
    entrée dans ce programme à 18h42, essai déjà lancé, avant toute lecture) : C-105 et A3-B, trop peu mesurées, ne rendent
    INCONNU qu'elles-mêmes (code 5 si tout le reste est accepté : les achats à prix fixé restent fermés, faute de réponse).
  · ESSAI B, part au seuil 5 : au-dessus de 7,5 sur 100, REFUS ; de 2,5 à 7,5, ACCEPTÉ ; au-dessous de 2,5, ARRÊT ET QUESTION À JEAN-LUC (sa
    condition du 28-12-2026 à 13h54 : « sinon on ne l'emploie pas »), jamais « accepté ».
  · C-105 et A3-B (achat à prix fixé) : acceptés, ils sont INDICATIFS seulement, car le rebond entre le plus bas et la clôture d'une séance
    survit au pile ou face ; un refus de l'un d'eux ferme les SEULS achats à prix fixé.
  · ESSAI A, toute la période : A1 au-dessus de 12 ou A2 au-dessus de 16, ALARME : arrêt et question. A3, A4 et les durées d'examen :
    information seule.
  · Aucun tirage ne s'ajoute après la lecture : elle laisse un fichier LECTURE_FAITE.json, et les tranches refusent alors de tourner. Un
    essai refusé ne se rejoue pas avec d'autres réglages.
LIMITE : B a la même ampleur, séance par séance, que la vraie histoire ; il n'a ni hausse de fond, ni agitation renforcée après une baisse.
Il ne dit donc rien d'un défaut qui viendrait de l'une ou de l'autre (contre-expertise : actions remuantes dans un marché qui monte).
N'AFFICHE QUE DES PARTS ET DES COMPTES : ni gain, ni note, ni probabilité. Une tranche n'affiche aucune part.

① RÔLE — Mesurer les fausses alertes de la méthode avant tout emploi.
② CONTEXTE D'APPEL — à la main, après l'accord de Jean-Luc. Hors de tests/ exprès : aucune nuit ne le lance.
③ ENTRÉE — `<racine> --dossier=D --forme=A1|A2|A3|A4|B|B2`, puis `--tranche k n` avec `--vrais-cours` (l'essai) ou `--invente[=séances]` (un
  monde inventé ; seul lui admet `--nombre=N`) ; ou `--assembler`.
④ CONDITIONS D'ENTRÉE — numpy ; le témoin des vingt ans pour `--vrais-cours` ; le dossier D existe.
⑤ SORTIE — tranche : 0 finie. Lecture : 0 accepté · 1 REFUS · 3 arrêt et question · 4 refus des seuls achats à prix fixé · 5 achats
  à prix fixé INCONNUS, le reste accepté. 2 partout :
  INCONNU, usage, ou contrôle qui n'a pas pu tourner (R-734).
  [rend: 1]
⑥ TRAITEMENT — lire et couper au 12-10-2018 ; fabriquer ; comparer ; écrire, après chaque tirage, une lettre par forme : P passe au seuil 5,
  T sous 0,50 seulement, N au-dessus, X impossible. Une tranche coupée reprend aux tirages non écrits : chacun a sa propre graine.
⑦ UNITÉ — Parts sur 100.
⑧ POURQUOI — La condition de Jean-Luc du 28-12-2026 à 13h54 : un essai sur vrais cours avant de jouer une stratégie.
⑨ CE QUI CLOCHE — ① Choix faits ici, la spécification ne les disant pas : A4 achète 5 000 fois et lit l'agitation de l'INDICE ; A2 et A4
  vendent à l'ouverture. ② Une variation de plus de 90 % dans une séance est ramenée à 90 % (inversée, elle rendrait un cours négatif) ;
  leur nombre est affiché. ③ La marge par blocs d'A-1482 est « non mesurable » pour A : chaque fausse stratégie couvre toute la période.
  ④ Un autre dossier permettrait de relancer : le fichier de lecture arrête l'oubli, pas la fraude.
  ⑤ Ajouter B2 a changé l'empreinte du programme : les essais A et B du 28-12-2026 portent celle du commit c121d71cc.
⑩ EFFET — Lit des fichiers ; n'écrit que dans le dossier donné.
⑪ TERMINAISON — Bornée ; durée affichée.
  [sort: non]
"""
import gc
import glob
import hashlib
import importlib
import json
import math
import os
import random
import sys
import time

FIN_DE_L_ESSAI = "2018-10-12"
SEUIL, BARRE_DU_TRI = 0.05, 0.50
SEANCES_D_UN_EXAMEN = 1329      # celles des essais du superviseur et de la contre-expertise
NOMBRES = {"A1": 1000, "A2": 1000, "A3": 1000, "A4": 1000, "B": 1500, "B2": 1500}
PILE_OU_FACE = ("B", "B2")                            # les deux seuls essais qui se lisent comme un taux
A_PRIX_FIXE = ("C-105", "A3-B")                       # indicatifs s'ils sont acceptés
ALARMES_DE_L_ESSAI_A = {"A1": 0.12, "A2": 0.16}       # au-dessus : arrêt et question
IMPOSSIBLES_AU_PLUS = 0.01
PLUS_GRANDE_VARIATION = 0.90
CODES = {"ACCEPTÉ": 0, "INDICATIF": 0, "INFORMATION": 0, "REFUS": 1, "INCONNU": 2, "ARRÊT ET QUESTION À JEAN-LUC": 3, "PRIX FIXÉ FERMÉ": 4,
         "PRIX FIXÉ INCONNU": 5}
MODULES_LUS = ("MODULE_JUGEMENT", "MODULE_QUAND_JOUER", "MODULE_POSITIONS", "MODULE_SIGNAL_PLUS_BAS", "MODULE_SIGNAL_BAISSES_DE_SUITE",
               "MODULE_SIGNAL_RSI2_CONNORS", "MODULE_SIGNAL_RSI_CUMULE",
               "COMMUN", "DATER_LES_TYPES_DE_MARCHE", "LIRE_LES_COURS", "COURBE_DES_CALCULS", "JUGE_DES_STRATEGIES")
SIGNAUX = {"BAISSES": ("MODULE_SIGNAL_BAISSES_DE_SUITE", "signaux_baisses_de_suite"), "PLUS_BAS": ("MODULE_SIGNAL_PLUS_BAS", "signaux_plus_bas"),
           "RSI2": ("MODULE_SIGNAL_RSI2_CONNORS", "signaux_rsi2"), "RSI_CUMULE": ("MODULE_SIGNAL_RSI_CUMULE", "signaux_rsi_cumule")}
REGLES = {   # signal du dépôt, réglages, vente : le mot de la fiche, ou une durée après l'achat ; ordre à prix fixé ou non
    "C-102": ("BAISSES", {"baisses": 3}, 4, False), "C-105": ("PLUS_BAS", {"nombre": 10, "tendance": 200}, 5, True),
    "C-107": ("PLUS_BAS", {"nombre": 7, "tendance": 200}, "clôture = plus haut de 7", False),
    "C-110": ("PLUS_BAS", {"nombre": 10, "tendance": 0}, "clôture > MM10", False),
    "C-103": ("RSI2", {"periode": 2, "seuil": 5, "tendance": 200, "achat": "etat"}, "clôture > MM5", False),
    "C-104": ("RSI_CUMULE", {"periode": 2, "seances": 2, "seuil": 10, "tendance": 200}, "RSI2 > 65", False),
    "C-327": ("PLUS_BAS", {"nombre": 10, "tendance": 200}, "clôture > MM10", False),
    "C-328": ("RSI_CUMULE", {"periode": 3, "seances": 2, "seuil": 45, "tendance": 200}, "RSI2 > 65", False)}
REGLES_DE_L_ESSAI = {"B": ("C-102", "C-105", "C-107", "C-110"), "B2": ("C-103", "C-104", "C-327", "C-328")}


def lire_les_vrais_cours(racine):
    """Lit les cours corrigés, l'indice et les passages par les lecteurs du dépôt, coupés à FIN_DE_L_ESSAI. [rend: 4] [sort: non]"""
    import DATER_LES_TYPES_DE_MARCHE as D
    import JUGE_DES_STRATEGIES as JS
    import PREPARER_LA_MOULINETTE_D_ESSAI as PM
    cours, lecture = JS.lire_par_le_lecteur(racine, PM.COURS_DES_VINGT_ANS, JS.table_mnemoniques(
        JS.trouver(racine, "REFERENTIEL_VALEURS")))
    hors = set(lecture["hors_univers_par_decision"])
    cours = {v: [s for s in l if s["date"] <= FIN_DE_L_ESSAI] for v, l in cours.items() if v not in hors}
    dates, prix, _ = D.lire_l_indice(racine, jusqu_au=FIN_DE_L_ESSAI)
    return ({v: l for v, l in cours.items() if l}, dict(zip(dates, prix)),
            lambda v, jour: JS.dans_l_indice(lecture["passages"].get(v, []), jour), D.lire_les_reglages(racine))


def inventer_un_monde(np, n_t, reglages, n_v=63, graine=20261228):
    """Fabrique 63 actions, 40 dans l'indice, sans aucun talent possible ; agitation par périodes. [rend: 4] [sort: non]"""
    g = np.random.default_rng(graine)
    agite = np.repeat(g.random(n_t // 40 + 1) < 0.3, 40)[:n_t]
    marche = g.normal(0, 1, (n_t, 2)) * np.where(agite, 0.012, 0.006)[:, None]
    propre = g.normal(0, 0.009, (n_v, n_t, 2))
    r = marche[None] + propre
    c = 100 * np.exp(np.cumsum(r.sum(axis=2), axis=1))
    o = np.hstack([np.full((n_v, 1), 100.0), c[:, :-1]]) * np.exp(r[:, :, 0])
    ecart = np.abs(g.normal(0, 0.006, (n_v, n_t)))
    h, b = np.maximum(o, c) * np.exp(ecart), np.minimum(o, c) * np.exp(-ecart)
    dates = ["%04d-%02d-%02d" % (2000 + i // 336, 1 + i % 336 // 28, 1 + i % 28) for i in range(n_t)]
    cours = {"V%02d" % v: [{"date": dates[t], "open": float(o[v, t]), "high": float(h[v, t]), "low": float(b[v, t]),
                            "close": float(c[v, t])} for t in range(n_t)] for v in range(n_v)}
    rang = {d: i for i, d in enumerate(dates)}
    indice = dict(zip(dates, (3000 * np.exp(np.cumsum(marche.sum(axis=1)))).tolist()))
    return cours, indice, lambda v, jour: (int(v[1:]) + rang[jour] // 200) % n_v < 40, reglages


class Jeu:
    """Un jeu de cours et tout ce qui s'y mesure une fois pour toutes. [rend: rien] [sort: non]"""

    def __init__(self, np, J, QJ, cours, indice, dedans, reglages):
        """Bâtit types, achats permis et séances, par les fonctions du dépôt. [rend: rien] [sort: non]"""
        self.J, self.cours, self.noms = J, cours, sorted(cours)
        self.cal = sorted({s["date"] for l in cours.values() for s in l})
        self.rang = {d: i for i, d in enumerate(self.cal)}
        self.decoupage = QJ.decoupage_du_jour_meme(indice, reglages["fenetre_de_volatilite"], reglages["centile_d_agitation"])
        self.permis = {(v, j) for v in self.noms for j in range(1, len(cours[v])) if dedans(v, cours[v][j]["date"])}
        self.admis = lambda v, j: (v, j) in self.permis
        types = self.decoupage.types
        self.marche = J.seances_du_marche(cours, self.noms, self.cal, self.admis, types, None, self.cal[-1])
        # les achats possibles, météo connue, par date de signal puis par action : (rang du signal, valeur, séance d'achat)
        self.places = sorted((self.rang[cours[v][j - 1]["date"]], v, j) for v, j in self.permis
                             if types.get(cours[v][j - 1]["date"]) not in (None, "INCONNU"))
        self.signal = np.array([x[0] for x in self.places])
        self._ordre = self._fixes = None

    def fixes(self):
        """Rend l'ordre à 5 % sous la clôture, et les places où il s'exécute selon le module des positions. [rend: 2] [sort: non]"""
        if self._fixes is None:
            import COMMUN
            import MODULE_POSITIONS as MP
            self._ordre = COMMUN.AchatAPrixFixe(5)
            self._fixes = [x for x in self.places if MP.prix_d_achat_fixe(self.cours[x[1]], x[2], self._ordre, self.cal) is not None]
        return self._ordre, self._fixes

    def vendre(self, place, seance, ouvre):
        """Écrit une position comme le juge : vendue à la première séance cotée dès `seance`, sinon à la dernière. [rend: 1] [sort: non]"""
        _, v, j = place
        s = self.cours[v]
        k = max(j, min(j + max(0, seance - self.rang[s[j]["date"]]), len(s) - 1))
        while k > j and self.rang[s[k - 1]["date"]] >= seance:
            k -= 1
        ouvre = ouvre and k > j and self.rang[s[k]["date"]] >= seance
        return {"date_signal": s[j - 1]["date"], "valeur": v, "date_sortie": s[k]["date"], "px": s[k]["open" if ouvre else "close"],
                "motif": "SIGNAL" if ouvre else "SL"}

    def probabilites(self, ops, ordre):
        """Rend p sur toute la période, puis à la durée d'examen ; None si non mesuré ; jamais affichées. [rend: 2] [sort: non]"""
        def p(jugees, **k):
            return self.J.comparer_a_meteo_egale(jugees, self.cours, self.noms, self.admis, k.pop("periode", None), self.decoupage, ordre,
                                                 self.marche, **k)["a_meteo_egale"]["p"]
        if len(self.cal) <= 2 * SEANCES_D_UN_EXAMEN:
            return p(ops), None
        juge = self.cal[-SEANCES_D_UN_EXAMEN - 1]
        return p(ops), p([o for o in ops if o["date_signal"] >= juge], periode=(juge, self.cal[-1]), reglage={
            "debut": self.cal[0], "operations": [o for o in ops if o["date_signal"] < juge]})


def fausse_strategie(np, D, jeu, indice, forme, g):
    """Fabrique les achats au hasard d'une forme de l'essai A, et son ordre d'achat. [rend: 2] [sort: non]"""
    if forme == "A3":
        ordre, p = jeu.fixes()
        choix = g.choice(len(p), min(170, len(p) // 2), replace=False)
        return [jeu.vendre(p[i], jeu.rang[jeu.cours[p[i][1]][p[i][2]]["date"]] + 5, False) for i in choix], ordre
    p, n = jeu.places, len(jeu.places)
    if forme == "A2":
        choix = g.choice(n, round(14000 * n / 173700), replace=False)
        return [jeu.vendre(p[i], p[i][0] + d, True) for i, d in zip(choix, g.integers(2, 31, len(choix)).tolist())], None
    if forme == "A1":                                    # 40 suites séparées d'au moins 8 jours, des achats chaque jour
        debuts = np.append(np.flatnonzero(np.diff(jeu.signal, prepend=-1)), n)
        jours = len(debuts) - 1
        vides = 8 + g.multinomial(max(0, jours // 4 - 8 * 40), np.ones(40) / 40) if jours >= 1600 else np.full(40, 8)
        pleins = 1 + g.multinomial(jours - int(vides.sum()) - 40, np.ones(40) / 40)
        actif, t = np.zeros(jours, dtype=bool), 0
        for a, b in zip(pleins, vides):
            actif[t:t + a] = True
            t += a + b
        actifs = np.flatnonzero(actif)
        combien = 1 + g.multinomial(round(20000 * n / 173700) - len(actifs), np.ones(len(actifs)) / len(actifs))
        choix = [i for j, m in zip(actifs, combien) for i in debuts[j] + g.choice(debuts[j + 1] - debuts[j], min(
            int(m), int(debuts[j + 1] - debuts[j])), replace=False)]
        return [jeu.vendre(p[i], p[i][0] + 5, False) for i in choix], None
    vols = dict(zip(indice, D.volatilites(list(indice.values()), 21)))
    agitation = np.array([vols[d] if vols.get(d) is not None else np.nan for d in jeu.cal])
    haut, milieu = np.nanpercentile(agitation, 75), np.nanpercentile(agitation, 50)
    possibles = np.flatnonzero(agitation[jeu.signal] >= haut)
    calme = np.append(np.flatnonzero(agitation < milieu), len(jeu.cal))
    ops = []
    for i in g.choice(possibles, min(round(5000 * n / 173700), len(possibles) // 2), replace=False):
        achat = jeu.rang[jeu.cours[p[i][1]][p[i][2]]["date"]]
        ops.append(jeu.vendre(p[i], int(calme[np.searchsorted(calme, achat)]) + 1, True))
    return ops, None


def pile_ou_face(np, cours, indice, g):
    """Tire le sens de chaque séance, le même pour toutes les actions : +1 ou −1. [rend: 1] [sort: non]"""
    return {d: 1.0 if g.random() < 0.5 else -1.0 for d in sorted({s["date"] for l in cours.values() for s in l} | set(indice))}


def retourner(np, cours, indice, sens):
    """Rend les cours et l'indice, chaque variation SIMPLE x devenue +x ou −x, hausse moyenne retirée ; et le nombre de variations bornées.

    En euros, +x et −x se compensent ; en logarithmes, non : l'action gagnerait la moitié du carré de ses mouvements (1 à 4 % par an).
    De clôture à clôture il reste le produit nuit × jour, que le signe ne retourne pas : sa moyenne est retirée du jour.
    [rend: 3] [sort: non]
    """
    rendu, bornees = {}, 0
    borner = lambda x: np.clip(x, -PLUS_GRANDE_VARIATION, PLUS_GRANDE_VARIATION)  # noqa: E731
    for v, l in cours.items():
        o, h, b, c = (np.array([s[k] for s in l], dtype=float) for k in ("open", "high", "low", "close"))
        e = np.array([sens[s["date"]] for s in l])
        nuit, jour = np.append(0.0, o[1:] / c[:-1] - 1.0), c / o - 1.0
        bornees += int((np.abs(nuit) > PLUS_GRANDE_VARIATION).sum() + (np.abs(jour) > PLUS_GRANDE_VARIATION).sum())
        nuit, jour = borner(nuit), borner(jour)
        nuit[1:] -= nuit[1:].mean() if len(l) > 1 else 0.0
        jour -= jour.mean()
        jour = jour * e - (nuit * jour).mean()
        nuit = nuit * e
        haut, bas = np.where(e > 0, h / o - 1.0, 1.0 - b / o), np.where(e > 0, b / o - 1.0, 1.0 - h / o)
        haut, bas = np.maximum(haut, np.maximum(jour, 0.0)), np.maximum(np.minimum(bas, np.minimum(jour, 0.0)), -0.99)
        clo = l[0]["open"] * np.cumprod((1.0 + nuit) * (1.0 + jour))
        ouv = clo / (1.0 + jour)
        haut, bas = np.maximum(np.maximum(ouv * (1.0 + haut), ouv), clo), np.minimum(np.minimum(ouv * (1.0 + bas), ouv), clo)
        rendu[v] = [{"date": s["date"], "open": a, "high": x, "low": y, "close": z} for s, a, x, y, z in zip(
            l, ouv.tolist(), haut.tolist(), bas.tolist(), clo.tolist())]
    d = list(indice)
    prix = np.array([indice[x] for x in d])
    r = prix[1:] / prix[:-1] - 1.0
    r = (r - r.mean()) * np.array([sens[x] for x in d[1:]])
    return rendu, dict(zip(d, (prix[0] * np.append(1.0, np.cumprod(1.0 + r))).tolist())), bornees


def jouer_la_regle(np, jeu, nom, controler=False):
    """Joue une règle du livre avec les signaux et les ventes du dépôt ; au contrôle, 200 ventes contre `vendre`. [rend: 2] [sort: non]"""
    import COMMUN
    import MODULE_POSITIONS as MP
    signal, reglages, vente, fixe = REGLES[nom]
    signaux = getattr(importlib.import_module(SIGNAUX[signal][0]), SIGNAUX[signal][1])
    ordre, possibles = jeu.fixes() if fixe else (None, jeu.places)
    possibles = {(v, j): x for x in possibles for _, v, j in [x]}
    regle = COMMUN.lire_vente_sur_signal(vente) if isinstance(vente, str) else None
    ops, places = [], []
    for v in jeu.noms:
        s = jeu.cours[v]
        t = [jeu.rang[x["date"]] for x in s]
        vend = [i for i in range(len(s)) if MP._signal_de_vente(s, i, regle)] if regle is not None else []
        for x in signaux(s, **reglages):
            place = possibles.get((v, x["i"] + 1))
            if place is None:
                continue
            j = place[2]
            if regle is None:
                o = jeu.vendre(place, t[j] + vente, False)
                if jeu.rang[o["date_sortie"]] > t[j] + vente:       # l'échéance n'a pas de cours : l'ouverture de la reprise (R-112 ②)
                    o = jeu.vendre(place, t[j] + vente, True)
            else:
                a = int(np.searchsorted(vend, j))
                o = jeu.vendre(place, t[vend[a]] + 1 if a < len(vend) else len(jeu.cal), True)
            ops.append(o)
            places.append(place)
    if controler:
        for i in random.Random(1).sample(range(len(ops)), min(200, len(ops))):
            _, v, j = places[i]
            m = {"tp": regle or COMMUN.OBJECTIF_AUCUN, "sl": COMMUN.STOP_AUCUN,
                 "horizon": COMMUN.HORIZON_AUCUNE if regle is not None else vente}
            if fixe:
                m["prix_d_achat"] = MP.prix_d_achat_fixe(jeu.cours[v], j, ordre, jeu.cal)
            x = MP.vendre(jeu.cours[v], j, m, "vendre", jeu.cal)
            if x is not None and (x["date_sortie"], x["px"]) != (ops[i]["date_sortie"], ops[i]["px"]):
                raise ValueError("essai B, %s : une vente diffère de celle du module des positions" % nom)
    return ops, ordre


def verdict_d_une_forme(PL, nom, lettres):
    """Lit une forme d'après ses lettres, selon la règle fixée d'avance : (verdict, part au seuil 5 ou None). [rend: 2] [sort: non]"""
    n = sum(x != "X" for x in lettres)
    if not n or (len(lettres) - n) > IMPOSSIBLES_AU_PLUS * len(lettres):
        return ("PRIX FIXÉ INCONNU" if nom.split("/")[0] in A_PRIX_FIXE else "INCONNU"), None
    part, forme = lettres.count("P") / n, nom.split("/")[0]
    if forme in NOMBRES:                                       # l'essai A : une seule histoire, jamais un taux
        return ("ARRÊT ET QUESTION À JEAN-LUC" if part > ALARMES_DE_L_ESSAI_A.get(nom, 2.0) + 1e-12 else "INFORMATION"), part
    if part > PL.BRADLEY_HAUT * SEUIL + 1e-12:
        return ("PRIX FIXÉ FERMÉ" if forme in A_PRIX_FIXE else "REFUS"), part
    if part < PL.BRADLEY_BAS * SEUIL - 1e-12:
        return "ARRÊT ET QUESTION À JEAN-LUC", part
    return ("INDICATIF" if forme in A_PRIX_FIXE else "ACCEPTÉ"), part


def assembler(PL, dossier, forme):
    """Réunit les tranches et lit l'essai, une seule fois ; rend le code (⑤ de l'en-tête). [rend: 1] [sort: non]"""
    def inconnu(raison):
        print("INCONNU — %s" % raison)
        return 2
    fichiers = sorted(glob.glob(os.path.join(dossier, "%s_tranche_*.json" % forme)))
    if not fichiers:
        return inconnu("aucune tranche dans %s" % dossier)
    lus = []
    for f in fichiers:
        with open(f, encoding="utf-8") as x:
            lus.append(json.load(x))
    s = lus[0]["signature"]
    if any(x["signature"] != s for x in lus):
        return inconnu("les tranches ne viennent pas du même essai (programme, cours ou réglages différents)")
    if s["cours"] == "vrais" and s["total"] != NOMBRES[forme]:
        return inconnu("%d tirages prévus au lieu de %d" % (s["total"], NOMBRES[forme]))
    if sorted(x["tranche"] for x in lus) != list(range(s["tranches"])):
        return inconnu("tranches présentes %s, %d attendues" % (sorted(x["tranche"] for x in lus), s["tranches"]))
    tirages = [(int(i), t) for x in lus for i, t in x["tirages"].items()]
    if sorted(i for i, _ in tirages) != list(range(s["total"])):
        return inconnu("%d tirages écrits, %d attendus : une tranche n'est pas finie" % (len(tirages), s["total"]))
    noms = list(tirages[0][1])
    if any(list(t) != noms for _, t in tirages):
        return inconnu("des formes manquent à certains tirages")
    codes = set()
    print("ESSAI %s · %s · %d tirages réunis" % (forme, "VRAIS COURS" if s["cours"] == "vrais" else "MONDE INVENTÉ, aucune conclusion", s["total"]))
    for nom in noms:
        lettres = "".join(t[nom] for _, t in tirages)
        v, part = verdict_d_une_forme(PL, nom, lettres)
        codes.add(CODES[v])
        n = len(lettres) - lettres.count("X")
        print("%-9s %d mesurées, %d impossibles · seuil 5 : %s sur 100 (%d) · sous 0,50 : %s sur 100 · %s" % (
            nom, n, lettres.count("X"), "—" if part is None else ("%.1f" % (100 * part)).replace(".", ","), lettres.count("P"),
            "—" if not n else "%.0f" % (100 * (lettres.count("P") + lettres.count("T")) / n), v))
    code = next(c for c in (2, 1, 3, 4, 5, 0) if c in codes)
    print("LECTURE : %s (code %d)" % ({2: "INCONNU, rien n'est conclu", 1: "REFUS, aucune stratégie n'est jouée", 0: "ACCEPTÉ",
          3: "ARRÊT ET QUESTION À JEAN-LUC", 4: "ACCEPTÉ pour les achats à l'ouverture, FERMÉ pour les achats à prix fixé",
          5: "ACCEPTÉ pour les achats à l'ouverture, INCONNU pour les achats à prix fixé"}[code]
          if forme in PILE_OU_FACE else {3: "ALARME : ARRÊT ET QUESTION À JEAN-LUC", 2: "INCONNU"}.get(code, "INFORMATION, aucun verdict"), code))
    ecrire(os.path.join(dossier, "%s_LECTURE_FAITE.json" % forme), {"signature": s, "code": code})
    return code


def ecrire(chemin, contenu):
    """Écrit un fichier JSON d'un seul coup : coupé au milieu, l'ancien reste. [rend: rien] [sort: non]"""
    with open(chemin + ".en_cours", "w", encoding="utf-8") as f:
        json.dump(contenu, f, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(chemin + ".en_cours", chemin)


def signature(racine, forme, total, n, source):
    """Dit de quel essai vient une tranche : programme, modules, cours, réglages. [rend: 1] [sort: non]"""
    h = hashlib.sha256()
    for c in [os.path.abspath(__file__)] + [os.path.join(racine, "programmes", m + ".py") for m in MODULES_LUS]:
        with open(c, "rb") as f:
            h.update(hashlib.sha256(f.read()).digest())
    return {"forme": forme, "total": total, "tranches": n, "cours": source, "programmes": h.hexdigest()[:16]}


def principal(argv):
    """Lit la commande, joue une tranche ou assemble, rend le code (⑤ de l'en-tête). [rend: 1] [sort: non]"""
    argv, k, n = list(argv), 0, 1
    if "--tranche" in argv:
        i = argv.index("--tranche")
        k, n = int(argv[i + 1]), int(argv[i + 2])
        del argv[i:i + 3]
    pos, opts = [a for a in argv if not a.startswith("--")], [a for a in argv if a.startswith("--")]
    lire = lambda mot: next((o[len(mot):] for o in opts if o.startswith(mot)), None)  # noqa: E731
    forme, dossier, invente, nombre = lire("--forme="), lire("--dossier="), lire("--invente"), lire("--nombre=")
    vrais, reunir = "--vrais-cours" in opts, "--assembler" in opts
    if len(pos) != 1 or forme not in NOMBRES or not dossier or not os.path.isdir(dossier) or not 0 <= k < n \
            or vrais + reunir + (invente is not None) != 1 or (nombre is not None and invente is None):
        print("usage : <racine> --dossier=D --forme=A1|A2|A3|A4|B|B2 (--vrais-cours | --invente[=séances] [--nombre=N]) [--tranche k n]\n"
              "        <racine> --dossier=D --forme=… --assembler     (D : un dossier qui existe)")
        return 2
    racine = os.path.abspath(pos[0])
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import numpy as np
    import MODULE_CONTROLE_2_DU_HASARD as PL     # les bornes de Bradley y vivent depuis le 28-12-2026, le PLACEBO étant retiré
    if reunir:
        return assembler(PL, dossier, forme)
    if os.path.exists(os.path.join(dossier, "%s_LECTURE_FAITE.json" % forme)):
        print("REFUSÉ — l'essai %s de ce dossier a déjà été lu : aucun tirage ne s'ajoute après la lecture" % forme)
        return 2
    import resource
    import DATER_LES_TYPES_DE_MARCHE as D
    import MODULE_JUGEMENT as J
    import MODULE_QUAND_JOUER as QJ
    total, debut = int(nombre or NOMBRES[forme]), time.time()
    chemin = os.path.join(dossier, "%s_tranche_%d_sur_%d.json" % (forme, k, n))
    etat = {"signature": signature(racine, forme, total, n, "vrais" if vrais else "inventés %s" % (invente[1:] or 1200)), "tranche": k, "tirages": {}}
    if os.path.exists(chemin):
        with open(chemin, encoding="utf-8") as f:
            ancien = json.load(f)
        if ancien["signature"] != etat["signature"]:
            print("REFUSÉ — %s vient d'un autre essai (programme, cours ou réglages différents)" % chemin)
            return 2
        etat = ancien
    restent = [i for i in range(k, total, n) if str(i) not in etat["tirages"]]
    print("ESSAI %s, tranche %d sur %d : %d tirages déjà écrits, %d à faire" % (forme, k, n, len(etat["tirages"]), len(restent)), flush=True)
    if not restent:
        return 0
    cours, indice, dedans, reglages = lire_les_vrais_cours(racine) if vrais else inventer_un_monde(
        np, int(invente[1:] or 1200), D.lire_les_reglages(racine))
    jeu = Jeu(np, J, QJ, cours, indice, dedans, reglages) if forme not in PILE_OU_FACE else None
    prepare = time.time() - debut
    for i in restent:
        g = np.random.default_rng([20261228, sorted(NOMBRES).index(forme), i])
        if forme not in PILE_OU_FACE:
            essais = [(forme,) + fausse_strategie(np, D, jeu, indice, forme, g)]
        else:
            c, ind, bornees = retourner(np, cours, indice, pile_ou_face(np, cours, indice, g))
            if i == restent[0]:
                print("variations ramenées à 90 %% : %d" % bornees, flush=True)
            jeu = Jeu(np, J, QJ, c, ind, dedans, reglages)
            essais = [(r,) + jouer_la_regle(np, jeu, r, controler=i == restent[0]) for r in REGLES_DE_L_ESSAI[forme]]
            essais += [(f + "-B",) + fausse_strategie(np, D, jeu, ind, f, g) for f in NOMBRES if forme == "B" and f not in PILE_OU_FACE]
        etat["tirages"][str(i)] = {nom + duree: "X" if p is None else "P" if p < SEUIL else "T" if p < BARRE_DU_TRI else "N"
                                   for nom, ops, ordre in essais for duree, p in zip(("", "/ex"), jeu.probabilites(ops, ordre))}
        ecrire(chemin, etat)
        if forme in PILE_OU_FACE:                   # un jeu se tient lui-même en mémoire : le rendre avant le tirage suivant
            jeu = essais = c = None
            gc.collect()
    duree = time.time() - debut
    print("TRANCHE FINIE en %.0f s : préparation %.0f s, puis %.2f s par tirage · mémoire au plus haut %d Mo. Aucune part n'est lue ici."
          % (duree, prepare, (duree - prepare) / len(restent), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024))
    return 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
# Copie transportée sur GitHub, branche de calcul b15 seulement (29-12-2026) : la copie jouée n'a pas les programmes d'etudes/.
