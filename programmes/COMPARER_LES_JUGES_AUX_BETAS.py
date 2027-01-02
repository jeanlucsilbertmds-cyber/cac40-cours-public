#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMPARER_LES_JUGES_AUX_BETAS.py — Sam 02-01-2027 (Paris). SIMULATION UNIQUEMENT : stratégies FABRIQUÉES dans un marché FABRIQUÉ,
aucun ordre réel, jamais.

LE SENS EN TÊTE — COMPARER_LES_JUGES.py a comparé des juges sur 5 040 stratégies fabriquées. Le relecteur du 02-01-2027 (05h43) y a trouvé deux
faiblesses : ① les mauvaises « portées par le marché » recevaient d'office un gain parfait, ce qui favorise le juge simple ; ② toutes les actions
bougeaient pareil, alors que les actions remuantes trompent le contrôle B. Ce programme rejoue LE MÊME BANC, par les mêmes fonctions, en changeant
seulement ce qu'on lui donne. Il NE TRANCHE RIEN : la règle du juge appartient à Jean-Luc.
MOTS. BÊTA : de combien une action bouge quand l'ensemble des actions bouge de 1. CONTRÔLE A : elle gagne. CONTRÔLE B : elle fait mieux que quelqu'un
qui ne choisit rien, dans la même météo. MARCHÉ PORTEUR : le même marché, mêmes hasards, avec une hausse plus forte. TALENT θ : part des achats
choisis en connaissant l'avenir. RÉGLAGE : les 70 premiers % des séances. EXAMEN : les 30 derniers %. N : le nombre d'essais du Sharpe dégonflé.
CE QUI CHANGE : des bêtas répartis comme ceux des vraies actions (BETAS) · 1 336 séances d'examen, 5,2 ans · trois sortes de mauvaises, aux gains
simulés, jamais donnés (SORTES) · des bonnes dont le talent baisse de 20 % à l'examen · N compté comme le juge en service : les groupes de versions
semblables parmi TOUTES les versions jouées (A-1239).

① RÔLE — Voir ci-dessus.
② CONTEXTE D'APPEL — ① sur GitHub, famille « JugesBeta » de tests/LANCEMENT_DES_EPREUVES.json : `<racine> --tranche <k> <n> --idees=<multiple de 18>` ·
  ② ensuite, n'importe où : `<racine> --comparer SORTIE.txt … --juge-simple=<chemin de JUGER_LA_LISTE.py> [--tirages=200]` · ③ `<racine> --mesurer-les-betas` refait BETAS.
③ ENTRÉE — La racine d'un dépôt ; le juge simple se lit là où il est : il n'est pas installé. ④ CONDITIONS D'ENTRÉE — Celles de COMPARER_LES_JUGES.
⑤ SORTIE — Le code : 0 fait · 1 une idée est tombée, ou une tranche manque (R-734) · 2 ligne de commande fausse. Sur la sortie standard : des lignes « IDEE {json} », ou un tableau.
⑥ TRAITEMENT — COMPARER_LES_JUGES.jouer_une_tranche joue (R-708) ; `reglages_du_banc` remplace, le temps de la tranche, la liste des idées, le marché, les signaux et la durée.
⑦ UNITÉ — Celles de COMPARER_LES_JUGES. ⑧ POURQUOI — A-1717, A-1722 ; RAPPORT_RELECTEUR_REPARATION.md, « une hypothèse favorise », « le bêta est l'angle mort » ; demande du Chat du 02-01-2027.
⑨ CE QUI CLOCHE — Voir LIMITES, écrites en tête du tableau. ⑩ EFFET — Lit ; écrit sur la sortie standard. ⑪ TERMINAISON — Bornée ; aucun réseau.
"""
import collections
import hashlib
import importlib.util
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import COMPARER_LES_JUGES as C   # noqa: E402
B = C.B

# LES BÊTAS DES VRAIES ACTIONS. SOURCE : donnees/sources_yahoo/historique_long_repare.csv, clôtures du 03-01-2000 au 15-10-2018 SEULEMENT, 38 valeurs du CAC 40 ;
# bêta = covariance ÷ variance avec la moyenne des actions cotées ce jour-là. Sortie de `--mesurer-les-betas`, le 02-01-2027. Aucun document du dépôt ne
# portait cette répartition : le marché d'essai de la barre du bêta (etudes/METEO_EGALE_2026-12-28/BARRE_DU_BETA) tirait les siens sans source.
BETAS = (0.546, 0.603, 0.610, 0.611, 0.696, 0.714, 0.743, 0.775, 0.793, 0.838, 0.838, 0.850, 0.852, 0.855, 0.873, 0.914, 0.918, 0.941, 0.946, 0.959,
         0.987, 0.998, 1.038, 1.048, 1.071, 1.107, 1.116, 1.124, 1.141, 1.151, 1.287, 1.302, 1.314, 1.322, 1.349, 1.385, 1.472, 1.578)
COURS_DES_BETAS, FIN_DU_REGLAGE = os.path.join("donnees", "sources_yahoo", "historique_long_repare.csv"), "2018-10-15"

# CHOIX TECHNIQUES de ce programme, aucun n'est un seuil de la loi.
GRAINE_DES_BETAS = 2_000_000_000      # loin des graines du banc et de COMPARER_LES_JUGES : aucune idée n'est rejouée
N_SEANCES = 4455                      # 30 % = 1 336 séances d'examen, celles de chez nous (A-1487 : T = 1 336)
# LE MARCHÉ PORTEUR, un marché sur deux chacun : nom → (hausse par an, gain moyen visé en euros, ou None). Mesuré ici le 02-01-2027 : à 12 % par an, acheter sans choisir
# PERD encore 150 € par opération, frais payés. Deux façons de faire gagner une mauvaise : une hausse de 24 %, sans rien ajouter ; ou 12 %, une hausse possible pour le CAC 40,
# et la somme fixe par opération de COMPARER_LES_JUGES (`vise`), réglée pour le gain d'une bonne faible. Dans les deux cas, chaque gain est simulé, et le Sharpe est mesuré.
PORTEURS = collections.OrderedDict([("hausse 24 %", (B.DERIVES_FORTES_ESSAYEES[1], None)), ("hausse 12 %, gain relevé", (B.DERIVES_FORTES_ESSAYEES[0], 300.0))])
PART_REMUANTE = 0.25                  # « les plus remuantes » : le quart des actions au plus fort bêta
BETA_A_LA_LIMITE = 1.05               # juste sous la barre du dépôt (MODULE_JUGEMENT.BETA_MAXIMUM_A_METEO_EGALE, 1,06)
TALENT_RESTANT = 0.8                  # une bonne « usée » garde 80 % de son talent à l'examen
# sorte → (combien par marché, niveau de talent de COMPARER_LES_JUGES.TALENTS, marché porteur, usée)
SORTES = collections.OrderedDict([
    ("nulle", (2, "nulle", False, False)), ("marche", (3, "nulle", True, False)), ("remuante", (2, "nulle", True, False)), ("limite", (2, "nulle", True, False)),
    ("faible", (2, "faible", False, False)), ("moyenne", (2, "moyenne", False, False)), ("forte", (1, "forte", False, False)),
    ("faible_usee", (2, "faible", False, True)), ("moyenne_usee", (1, "moyenne", False, True)), ("forte_usee", (1, "forte", False, True))])
NOMS = {"nulle": "sans talent", "marche": "portées par le marché", "remuante": "actions les plus remuantes", "limite": "remuantes sous la barre", "faible": "faible", "moyenne": "moyen", "forte": "fort",
        "faible_usee": "faible, −20 % à l'examen", "moyenne_usee": "moyen, −20 % à l'examen", "forte_usee": "fort, −20 % à l'examen", "melange": "mélangées (un tiers de chaque sorte)"}
MAUVAISES = ("nulle", "marche", "remuante", "limite")
LIMITES = """À LIRE AVANT LES CHIFFRES
  · Une stratégie sans talent perd, frais payés, même dans un marché qui monte de 12 % par an : le contrôle A l'arrête. Pour éprouver le contrôle B, les « portées par le marché » et les
    remuantes gagnent, de deux façons : « hausse 24 % », rien d'ajouté, mais une hausse trop forte, qui grossit l'erreur du contrôle B sur les actions remuantes ; « hausse 12 %, gain
    relevé », une hausse possible, plus une somme fixe par opération. Lire les deux à part. Les autres stratégies achètent dans le même marché, à 0 ou 6 % par an.
  · « Bonne » : la version au plus petit p70, celle que le juge simple envoie, gagne en moyenne vraie plus de 150 € par opération. COMPARER_LES_JUGES demandait que la moitié des versions le
    fassent : pour le talent faible à hausse nulle, cette moitié tombait juste à la limite, et un tiers des faibles pouvait disparaître d'un coup.
  · Une bonne « usée » compte parmi les bonnes si la même, non usée, en est une ; la valider est une faute si sa version ne gagne plus rien à l'examen, en moyenne vraie.
  · « Remuantes sous la barre » : des achats mêlés pour un bêta moyen de 1,05. C'est le pire cas que la barre du dépôt (1,06) laisse passer, pas un cas courant.
  · Seul le bêta change d'une action à l'autre ; le bruit propre reste le même pour toutes (1,2 % par séance ; 1,1 à 2,6 % pour les vraies).
  · Le réglage dure 12,2 ans (chez nous 18,8) : chez nous, plus de bonnes passeraient le tri.
  · N est compté comme le juge en service, sur 16 à 96 versions. IND-001 en avait 3 150 et N = 34 (A-1487) : pour elle, le juge actuel serait plus sévère qu'ici.
  · « k » est approché à la barre 1 ÷ 450. La part de bonnes dans nos listes est inconnue : les listes montrent plusieurs cas.
  · Entre crochets : 95 fois sur 100, en retirant au sort les MARCHÉS."""


def mesurer_les_betas(racine):
    """Refait la table BETAS, sur les seules années de réglage.
    ① RÔLE — Une source qui se vérifie ② `main --mesurer-les-betas`, l'épreuve ③ `racine` ④ le fichier de cours ⑤ les bêtas triés, arrondis à 3 chiffres [rend: 1] ⑥ une ligne datée après FIN_DU_REGLAGE est sautée AVANT que son cours soit lu ;
    rendements de clôture à clôture ; ensemble = moyenne des actions cotées, 20 au moins ⑦ sans unité ⑧ R-517 : l'examen ne se regarde pas ⑨ 38 valeurs d'aujourd'hui : celles qui ont quitté l'indice manquent ⑩ lit ⑪ rend. [sort: non]"""
    import csv
    clot = collections.defaultdict(dict)
    with open(os.path.join(racine, COURS_DES_BETAS), encoding="utf-8") as f:
        for l in csv.DictReader(f):
            if l["date"] <= FIN_DU_REGLAGE:
                clot[l["valeur"]][l["date"]] = float(l["close"])
    gains, jours = {}, collections.defaultdict(list)
    for v, c in clot.items():
        ds = sorted(c)
        gains[v] = {b: c[b] / c[a] - 1.0 for a, b in zip(ds, ds[1:])}
        for d, x in gains[v].items():
            jours[d].append(x)
    ens = {d: sum(x) / len(x) for d, x in jours.items() if len(x) >= 20}
    out = []
    for g in gains.values():
        p = [(ens[d], y) for d, y in g.items() if d in ens]
        mx, my = (sum(z[i] for z in p) / len(p) for i in (0, 1))
        out.append(round(sum((x - mx) * (y - my) for x, y in p) / sum((x - mx) ** 2 for x, _ in p), 3))
    return sorted(out)


def betas_du_monde(graine, n):
    """Rend le bêta de chacune des n actions d'un marché.
    ① RÔLE — La répartition des vraies, quel que soit n ② `fabriquer_le_monde_aux_betas` ③ `graine` ; `n` ④ n ≥ 2 ⑤ une liste, moyenne 1 [rend: 1] ⑥ n rangs régulièrement espacés dans BETAS, entre deux valeurs voisines si besoin ; mêlés au sort ; divisés par leur moyenne ⑦ sans unité
    ⑧ des rangs réguliers plutôt qu'un tirage : chaque marché a la vraie répartition ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    out = []
    for i in range(n):
        x = min(max((i + 0.5) / n * len(BETAS) - 0.5, 0.0), len(BETAS) - 1.0)
        a = min(int(x), len(BETAS) - 2)
        out.append(BETAS[a] + (x - a) * (BETAS[a + 1] - BETAS[a]))
    random.Random(graine + 7).shuffle(out)
    return [b * n / sum(out) for b in out]


def fabriquer_le_monde_aux_betas(graine, derive, n_valeurs, betas=None):
    """Fabrique le marché du banc, puis donne à chaque action son bêta.
    ① RÔLE — Le seul changement de marché, sans réécrire le banc (R-708) ② `jouer_et_mesurer_aux_betas`, l'épreuve ③ `graine`, `derive`, `n_valeurs` : ceux du banc ; `betas` : imposés, ou None pour ceux de `betas_du_monde` ④ B.fabriquer_le_monde tire
    la hausse de chaque séance avant tout autre nombre gaussien (vérifié par l'épreuve) ⑤ le monde du banc, avec « betas » : {valeur : bêta} [rend: 1] ⑥ le banc fabrique ; un tirage observé garde la hausse du marché m de chaque séance ; clôture ÷ ouverture devient
    clôture ÷ ouverture + (bêta − 1) × m ; ouverture, plus haut et plus bas gardent leurs rapports ; indice refait ⑦ euros fictifs ⑧ la hausse moyenne se multiplie aussi par le bêta : c'est ce qui trompe le contrôle B ⑨ — ⑩ — ⑪ bornée. [sort: non]"""
    marche = []

    class Observe(random.Random):
        """Un tirage dont on garde les premiers nombres gaussiens. ① observer ② le banc ③ comme random.Random ④ — ⑤ — ⑥ — ⑦ — ⑧ — ⑨ — ⑩ remplit `marche` ⑪ —"""

        def gauss(self, mu=0.0, sigma=1.0):
            """Tire et garde. ① observer ② le banc ③ comme random ④ — ⑤ un nombre [rend: 1] ⑥ celui de random ⑦ — ⑧ — ⑨ — ⑩ remplit ⑪ rend. [sort: non]"""
            x = super().gauss(mu, sigma)
            if len(marche) < B.N_SEANCES:
                marche.append(x)
            return x
    with C.Remplacer([(B, "random", C.Relais(random, Random=Observe))]):
        monde = B.fabriquer_le_monde(graine, derive, n_valeurs=n_valeurs)
    noms = sorted(monde["cours"])
    monde["betas"] = dict(zip(noms, betas_du_monde(graine, len(noms)) if betas is None else betas))
    for v, beta in monde["betas"].items():
        avant = apres = monde["cours"][v][0]["open"]
        for b, m in zip(monde["cours"][v], marche):
            o, c, haut, bas = b["open"], b["close"], max(b["open"], b["close"]), min(b["open"], b["close"])
            b["open"] = apres * (o / avant)
            b["close"] = max(b["open"] * (c / o + (beta - 1.0) * m), 0.01)
            b["high"], b["low"] = max(b["open"], b["close"]) * (b["high"] / haut), min(b["open"], b["close"]) * (b["low"] / bas)
            avant, apres = c, b["close"]
        monde["clotures"][v] = {b["date"]: b["close"] for b in monde["cours"][v]}
    monde["indice"] = {d: sum(monde["cours"][v][t]["close"] for v in noms) / len(noms) for t, d in enumerate(monde["dates"])}
    return monde


def idees_du_monde(num):
    """Rend la description des 18 idées d'un marché.
    ① RÔLE — Dire en un seul endroit quelles idées sont fabriquées ② COMPARER_LES_JUGES.jouer_une_tranche, l'épreuve ③ `num` ④ num ≥ 0 ⑤ une liste, mêmes clés que COMPARER_LES_JUGES.idees_du_monde, plus « sorte », « porteuse » [rend: 1] ⑥ un marché sur trois au banc B2 ; hausse ordinaire et hausse
    porteuse changent de marché en marché ; une bonne usée reprend les signaux de réglage de la bonne de même rang ⑦ fractions ⑧ comparer une bonne et la même, usée, sans changer de hasard ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    banc, g0, out = "B2" if num % 3 == 2 else "B1", GRAINE_DES_BETAS + C.PAS_DES_MONDES * num, []
    derive, porteuse = B.DERIVES_ANNUELLES[num // 3 % 2], list(PORTEURS)[num // 6 % 2]
    jeu = {}
    for sorte, (combien, niveau, portee, usee) in SORTES.items():
        for c in range(combien):
            g = g0 + 1 + 2 * len(out)
            jeu[sorte, c] = jeu[niveau, c] if usee else g
            out.append({"monde": num, "graine_du_monde": g0, "graine": g, "graine_de_jeu": jeu[sorte, c], "jumelle": False, "banc": banc, "derive": PORTEURS[porteuse][0] if portee else derive, "niveau": niveau, "copie": c,
                        "talent": C.TALENTS[banc][C.NIVEAUX.index(niveau)], "vise": PORTEURS[porteuse][1] if portee else None, "sorte": sorte, "porteuse": porteuse})
    return sorted(out, key=lambda d: SORTES[d["sorte"]][2])      # un marché puis l'autre : les mémoires ne se vident qu'une fois


def signaux_de_la_sorte(sorte, fabriquer, frontiere):
    """Rend la fabrique de signaux d'une sorte d'idée.
    ① RÔLE — Dire ce que chaque sorte choisit ② `jouer_et_mesurer_aux_betas`, l'épreuve ③ `sorte` ; `fabriquer` : B.fabriquer_les_signaux ; `frontiere` : rang de la séance qui sépare réglage et examen ④ monde avec « betas » pour les remuantes ⑤ une fonction de même signature [rend: 1]
    ⑥ remuante : seulement le quart des actions permises au plus fort bêta, avec autant d'achats au total ; limite : un mélange de ces achats et d'achats au hasard, pour un bêta moyen de BETA_A_LA_LIMITE ; usée : les signaux de la bonne au réglage, ceux d'un talent réduit à l'examen ; sinon le
    banc tel quel ⑦ rangs ⑧ demandes ② et ③ du Chat ⑨ « avantage » est celui du premier jeu de signaux ⑩ — ⑪ rend. [sort: non]"""
    def meler(x, y, garder):
        """Réunit deux jeux de signaux. ① mêler ② les sortes ③ deux rendus du banc ; `garder` : (signal, vient de x) → booléen ④ — ⑤ même forme [rend: 1] ⑥ filtrer ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        return dict(x, **{k: sorted({s for s in x[k] if garder(s, True)} | {s for s in y[k] if garder(s, False)}) for k in ("A", "B")})

    def remuantes(monde, graine, talent, signaux_par_valeur=None, valeurs=None, jours_permis=None):
        """Les actions au plus fort bêta. ① voir au-dessus ② le banc ③ ceux de B.fabriquer_les_signaux ④ — ⑤ même forme [rend: 1] ⑥ voir au-dessus ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        be = monde["betas"]
        permises = sorted(valeurs or be, key=lambda v: -be[v])
        hautes = permises[:max(1, round(PART_REMUANTE * len(permises)))]
        n = B.SIGNAUX_PAR_VALEUR if signaux_par_valeur is None else signaux_par_valeur
        y = fabriquer(monde, graine + 1, talent, round(n * len(permises) / len(hautes)), set(hautes), jours_permis)
        if sorte == "remuante":
            return y
        moyen = lambda vs: sum(be[v] for v in vs) / len(vs)
        part = min(1.0, (BETA_A_LA_LIMITE - 1.0) / (moyen(hautes) / moyen(permises) - 1.0))
        rng = random.Random(graine + 2)
        return meler(fabriquer(monde, graine, talent, signaux_par_valeur, valeurs, jours_permis), y, lambda _, de_x: (rng.random() >= part) == de_x)

    def usee(monde, graine, talent, *a, **k):
        """Un talent qui baisse. ① voir au-dessus ② le banc ③ ceux de B.fabriquer_les_signaux ④ — ⑤ même forme [rend: 1] ⑥ voir au-dessus ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        return meler(fabriquer(monde, graine, talent, *a, **k), fabriquer(monde, graine + C.DECALAGE_DE_LA_JUMELLE, talent * TALENT_RESTANT, *a, **k), lambda s, de_x: (s[1] <= frontiere) == de_x)
    return remuantes if sorte in ("remuante", "limite") else usee if sorte.endswith("_usee") else fabriquer


def reglages_du_banc():
    """Rend les remplacements qui font du banc de COMPARER_LES_JUGES celui-ci.
    ① RÔLE — La liste entière de ce qui change ② `main --tranche`, l'épreuve ③ — ④ — ⑤ une liste pour COMPARER_LES_JUGES.Remplacer [rend: 1] ⑥ la durée, et la même fréquence d'achats par an ; les idées ; le jeu d'une idée ; le compte à 5 places vide ⑦ — ⑧ hors de ce bloc, l'ancien banc est intact
    ⑨ le compte à 5 places n'est pas mesuré ici : aucun des juges comparés ne le lit, et il coûte du temps ⑩ — ⑪ rend. [sort: non]"""
    jouer, mondes = C.jouer_et_mesurer, {}

    def jouer_et_mesurer_aux_betas(racine, M, S, d, largeur, monde=None, colonnes=()):
        """Joue une idée dans son marché. ① un marché par couple (graine, hausse) ② COMPARER_LES_JUGES.jouer_une_tranche ③ ceux de C.jouer_et_mesurer ; `monde` n'est pas lu ④ — ⑤ TROIS valeurs, celles de C.jouer_et_mesurer ; le monde rendu est vide : aucune ligne « MONDE » [rend: 3]
        ⑥ marché fabriqué ou repris ; signaux de la sorte ; « case » = la sorte, pour que COMPARER_LES_JUGES.verite les sépare ; séries retirées ⑦ — ⑧ — ⑨ — ⑩ garde un marché ⑪ rend. [sort: non]"""
        cle = (d["graine_du_monde"], d["derive"])
        if cle not in mondes:
            mondes.clear()
            mondes[cle] = fabriquer_le_monde_aux_betas(*cle, B.N_VALEURS_B2 if d["banc"] == "B2" else B.N_VALEURS)
        w = mondes[cle]
        fr = w["dates"].index(M["J"].frontiere_de_la_fiche({}, w["dates"], None))
        with C.Remplacer([(B, "fabriquer_les_signaux", signaux_de_la_sorte(d["sorte"], B.fabriquer_les_signaux, fr))]):
            rec, r, _ = jouer(racine, M, S, d, largeur, w, colonnes)
        rec.update({"case": d["sorte"], "sorte": d["sorte"], "porteuse": d["porteuse"], "series": None})
        return rec, r, {}
    plus = N_SEANCES / B.N_SEANCES
    return [(B, "N_SEANCES", N_SEANCES), (B, "SIGNAUX_PAR_VALEUR", round(B.SIGNAUX_PAR_VALEUR * plus)), (B, "SIGNAUX_PAR_VALEUR_B2", round(B.SIGNAUX_PAR_VALEUR_B2 * plus)),
            (C, "idees_du_monde", idees_du_monde), (C, "jouer_et_mesurer", jouer_et_mesurer_aux_betas), (C, "compte_a_places", lambda *_: [])]


# ─────────────────────────────── LA COMPARAISON ───────────────────────────────

def les_juges(R, L):
    """Rend les juges comparés.
    ① RÔLE — Une ligne par juge ② `comparer`, l'épreuve ③ `R` : COMPARER_LES_JUGES.Regles ; `L` : le module JUGER_LA_LISTE ④ — ⑤ {nom : (examen d'une idée, décision sur la liste)} [rend: 1] ⑥ actuel : sa grille, N mesuré, puis le k de la loi, qui grandit ; simple : L.choisir_la_version, L.familles_de et L.classer, seuls les deux
    seuils comparés changent ⑦ — ⑧ R-708 ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    def simple(liste, hasard):
        """Un réglage du juge simple. ① fabriquer ② `les_juges` ③ part permise, seuil du contrôle B ④ — ⑤ (examen, décision) [rend: 1] ⑥ les autres seuils sont ceux de L.valeurs ⑦ — ⑧ — ⑨ les longueurs de liste et la règle « 30 achats à attendre » ne sont pas jouées ⑩ — ⑪ rend. [sort: non]"""
        s = dict(L.valeurs(), juge_simple_liste=liste, juge_simple_hasard=hasard)

        def examen(e):
            """La version envoyée. ① — ② `comparer` ③ une idée ④ — ⑤ None, ou les mesures et « version » [rend: 1] ⑥ L.choisir_la_version ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
            i, refus = L.choisir_la_version([(v["p70"], v["gain70"]) for v in e["V"]], s)
            v = e["V"][i]
            return None if refus else {"version": i, "gain": v["gain30"], "p_gain": v["p_gain30"], "p_hasard": v["p_meteo30"],
                                       "strategie": e["graine"], "achats_au_reglage": v["n70"], "gain_au_reglage_euros": v["gain70"]}

        def decision(lus):
            """La liste entière. ① — ② `comparer` ③ les rendus d'`examen` ④ — ⑤ des booléens [rend: 1] ⑥ L.classer, les copies réunies par L.familles_de comme dans L.verdict_de_la_liste ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
            return [x["groupe"] == L.VALIDEE for x in L.classer(lus, s, L.familles_de({"strategies": lus, "ressemblances": {}}))]
        return examen, decision
    actuel = lambda lus: [x == "validée" for x in C.l_une_apres_l_autre(R, lus)]

    def chez_nous(e):
        """Le juge actuel, tri à 1 ÷ 450. ① — ② `comparer` ③ une idée ④ « part_de_k » posée ⑤ comme C.examen_de_la_grille [rend: 1] ⑥ C.envoi, C.k_approche, N mesuré ⑦ — ⑧ — ⑨ k approché ⑩ — ⑪ rend. [sort: non]"""
        env = C.envoi(R, e, 1.0 / 450.0)
        return C.examen_de_la_grille(R, dict(e, envoyees=env, k=C.k_approche(e, len(env))), C.n_actuel)
    return collections.OrderedDict([
        ("ACTUEL, N mesuré", (lambda e: C.examen_de_la_grille(R, e, C.n_actuel), actuel)), ("ACTUEL, N mesuré, tri à 1 ÷ 450", (chez_nous, actuel)),
        ("SIMPLE 10 % par liste, B 5 %", simple(0.10, 0.05)), ("SIMPLE 10 % par liste, B 2,5 %", simple(0.10, 0.025)), ("SIMPLE 5 % par liste, B 2,5 %", simple(0.05, 0.025))])


def comparer(R, L, idees, tirages=200, graine=1):
    """Rend le tableau.
    ① RÔLE — Compter les bonnes reconnues et les mauvaises validées ② `main --comparer`, l'épreuve ③ `R`, `L` ; `idees` : COMPARER_LES_JUGES.lire ; `tirages` : fois où les marchés sont retirés au sort, 20 listes chacune ④ des idées de CE banc ⑤ le texte [rend: 1]
    ⑥ ① gain vrai (celui d'une usée : l'examen seul) · ② une stratégie seule, par sorte, puis par hausse porteuse et par banc · ③ le contrôle B seul, sur la version que le juge simple envoie · ④ des listes de 10, marchés différents, mêmes listes pour tous · ⑤ une liste par bonne, avec
    les 9 mauvaises de son marché ⑦ % ⑧ demande du Chat du 02-01-2027 ⑨ voir LIMITES ⑩ pose des clés sur `idees` ⑪ bornée. [sort: non]"""
    import numpy as np
    C.verite(idees)
    usees = [dict(e, V=[dict(v, gain70=0.0, n70=0) for v in e["V"]]) for e in idees if e["sorte"].endswith("_usee")]
    C.verite(usees)
    vrais = {e["graine"]: e["vrai"] for e in usees}
    for b in ("B1", "B2"):                     # la part de k, comme COMPARER_LES_JUGES.comparer : le milieu, sur les fortes du même banc
        q = sorted(e["k"] / len(e["envoyees"]) for e in idees if e["banc"] == b and e["sorte"] == "forte" and len(e["envoyees"]) > 1)
        for e in idees:
            if e["banc"] == b:
                e["part_de_k"] = q[len(q) // 2] if q else 1.0 / 3.0
    juges, P = les_juges(R, L), {s: [] for s in SORTES}
    for e in idees:
        e["vrai"] = vrais.get(e["graine"], e["vrai"])
        e["x"] = {j: ex(e) for j, (ex, _) in juges.items()}
    saines = {(e["monde"], e["niveau"], e["copie"]) for e in idees if e["sorte"] == e["niveau"] and e["niveau"] in C.BONNES and e["vrai"][e["championne"]] > C.GAINS_D_UNE_BONNE[0]}
    for e in idees:
        if e["sorte"] in MAUVAISES or (e["monde"], e["niveau"], e["copie"]) in saines:
            P[e["sorte"]].append(e)

    def decider(j, liste):
        """Juge une liste. ① l'unique porte ② partout ③ juge, idées ④ — ⑤ par idée : 1 bien validée, −1 validée à tort, 0 sinon [rend: 1] ⑥ la décision ne voit que les envoyées ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        lus = [e for e in liste if e["x"][j]]
        oui = {e["graine"]: o for e, o in zip(lus, juges[j][1]([e["x"][j] for e in lus]) if lus else ())}
        return [(-1 if C.fausse(e, e["x"][j]["version"]) else 1) if oui.get(e["graine"]) else 0 for e in liste]

    def part(L1, oui):
        """Une part et sa fourchette. ① compter par marché ② les tableaux ③ idées ; `oui` : idée → booléen ④ — ⑤ un texte [rend: 1] ⑥ C.fourchette ⑦ % ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        m = collections.defaultdict(lambda: [0, 0])
        for e in L1:
            m[e["monde"]][0] += bool(oui(e))
            m[e["monde"]][1] += 1
        t = C.fourchette(m)
        return "—" if t[0] != t[0] else "%.1f [%.1f ; %.1f]" % t
    mondes = sorted({e["monde"] for e in idees})
    out = ["COMPARER LES JUGES AUX BÊTAS — %d idées fabriquées, %d marchés ; simulation uniquement" % (len(idees), len(mondes)), "", LIMITES, "\n1. LES IDÉES FABRIQUÉES"]
    groupes = [("", lambda e: True)] + [(h, lambda e, h=h: e["porteuse"] == h) for h in PORTEURS]
    for s in SORTES:
        for b in ("B1", "B2"):
            for titre, garde in (groupes[1:] if SORTES[s][2] else groupes[:1]):
                X = [e for e in idees if e["sorte"] == s and e["banc"] == b and garde(e)]
                if X:
                    champ = [e["V"][e["championne"]] for e in X]
                    ns = sorted(C.n_actuel(e) for e in X)
                    out.append("  %s %-28s %-25s %4d idées, %4d gardées · gain vrai %+5.0f € par opération · achats à l'examen %4.0f · N : milieu %d, plus grand %d" % (
                        b, NOMS[s], titre, len(X), len({e["graine"] for e in P[s]} & {e["graine"] for e in X}), sum(e["vrai"][e["championne"]] for e in X) / len(X), sum(v["n30"] for v in champ) / len(X), ns[len(ns) // 2], ns[-1]))
    out.append("\n2. UNE STRATÉGIE SEULE : validées sur 100. Bonnes : reconnues ; mauvaises : fausses (limite 5)")
    for s, X in P.items():
        for titre, garde in ((groupes + [("banc B1", lambda e: e["banc"] == "B1"), ("banc B2", lambda e: e["banc"] == "B2")]) if s in MAUVAISES else groupes[:1]):
            Y = [e for e in X if garde(e)]
            if Y and not (s == "nulle" and titre.startswith("hausse")):
                out.append("  %s%s (%d)" % (NOMS[s], ", " + titre if titre else "", len(Y)))
                out += ["    %-34s %s" % (j, part(Y, lambda e: decider(j, [e])[0] == (-1 if s in MAUVAISES else 1))) for j in juges]
    out.append("\n3. LE CONTRÔLE B SEUL, sur la version au plus petit p70 des mauvaises : passe à tort, sur 100 ; « sans réponse » : surtout la barre du bêta, 1,06")
    for s in MAUVAISES:
        for titre, garde in groupes[1:] if s != "nulle" else groupes[:1]:
            Y = [e for e in P[s] if garde(e)]
            p = lambda e: e["V"][e["championne"]]["p_meteo30"]
            if Y:
                out.append("  %-28s %-25s à 5 %% : %-20s à 2,5 %% : %-20s sans réponse : %s" % (NOMS[s], titre, *[part(Y, lambda e: p(e) is not None and p(e) < q) for q in (0.05, 0.025)], part(Y, lambda e: p(e) is None)))
    rng = random.Random(graine)

    def ligne(j, T, nb):
        """Une ligne de liste. ① écrire ② les listes ③ juge ; T : tirages × (bien validées, fausses, listes avec une fausse, listes) ; `nb` : bonnes par liste ④ — ⑤ un texte [rend: 1] ⑥ valeur : tout ensemble ; crochets : 2,5 % et 97,5 % des tirages ⑦ % ⑧ — ⑨ un tirage sans validée compte 0 % de fausses ⑩ — ⑪ rend. [sort: non]"""
        T = np.array(T, float)
        c = []
        for num, den in ((T[:, 0], T[:, 3] * nb), (T[:, 1], T[:, 0] + T[:, 1]), (T[:, 2], T[:, 3])):
            c.append("—" if not den.sum() else "%.1f [%.1f ; %.1f]" % (100 * num.sum() / den.sum(), *np.percentile(100 * num / np.maximum(den, 1e-9), [2.5, 97.5])))
        return "    %-34s %-22s %-22s %-22s %.3f" % (j, *c, T[:, 1].sum() / T[:, 3].sum())
    tete = "    %-34s %-22s %-22s %-22s %s" % ("", "bonnes reconnues", "fausses / validées", "listes avec une fausse", "fausses par liste")
    out.append("\n4. DES LISTES DE 10, marchés différents ; %d tirages des marchés, 20 listes chacun ; les mêmes listes pour tous les juges" % tirages)
    res = {s: C.ranger(X) for s, X in P.items()}
    for mauvaise in MAUVAISES + ("melange",):
        for bonne, nb in [(None, 0)] + [(b, n) for b in ("faible", "faible_usee", "moyenne", "moyenne_usee", "forte", "forte_usee") for n in (1, 3)]:
            if (bonne and not P[bonne]) or not all(P[s] for s in (MAUVAISES if mauvaise == "melange" else (mauvaise,))):
                continue
            T = {j: [] for j in juges}
            for _ in range(tirages):
                la = [rng.choice(mondes) for _ in mondes]
                n = {j: [0, 0, 0, 0] for j in juges}
                for _ in range(20):
                    nm = 10 - nb
                    compo = {mauvaise: nm} if mauvaise != "melange" else {"nulle": nm // 3, "marche": nm - 2 * (nm // 3), "remuante": nm // 3 // 2, "limite": nm // 3 - nm // 3 // 2}
                    liste = [e for s, q in [(bonne, nb)] + list(compo.items()) if q for e in C.tirer(res[s], q, False, la, rng)]
                    rng.shuffle(liste)             # le juge actuel dépend de l'ordre
                    for j in juges:
                        r = decider(j, liste)
                        n[j] = [a + b for a, b in zip(n[j], (r.count(1), r.count(-1), -1 in r, 1))]
                for j in juges:
                    T[j].append(n[j])
            out += ["  %s · mauvaises %s" % ("%d bonne(s) de talent %s" % (nb, NOMS[bonne]) if nb else "aucune bonne", NOMS[mauvaise]), tete] + [ligne(j, T[j], nb) for j in juges]
    out.append("\n5. UN SEUL MARCHÉ : une bonne et les 9 mauvaises de son marché ; une liste par bonne")
    for bonne in [s for s in SORTES if s not in MAUVAISES and P[s]]:
        par = {j: collections.defaultdict(lambda: np.zeros(4)) for j in juges}
        for e in P[bonne]:
            liste = [e] + [m for s in MAUVAISES for m in P[s] if m["monde"] == e["monde"]]
            rng.shuffle(liste)
            for j in juges:
                r = decider(j, liste)
                par[j][e["monde"]] += (r.count(1), r.count(-1), -1 in r, 1)
        poids = np.random.default_rng(7).multinomial(len(par[j]), [1.0 / len(par[j])] * len(par[j]), 1000)
        out += ["  une bonne de talent %s (%d listes)" % (NOMS[bonne], len(P[bonne])), tete] + [ligne(j, poids @ np.array([par[j][w] for w in sorted(par[j])]), 1) for j in juges]
    return "\n".join(out)


def main(argv):
    """Aiguille vers un des trois modes.
    ① RÔLE — Point d'entrée ② la ligne de commande ③ `argv` : voir ② de l'en-tête ④ — ⑤ le code [rend: 1] ⑥ --tranche : la ligne est vérifiée et jouée par COMPARER_LES_JUGES.main, sous `reglages_du_banc` ⑦ — ⑧ R-708 ⑨ — ⑩ écrit ⑪ rend. [sort: non]"""
    pos, opts = [a for a in argv if not a.startswith("--")], dict(a[2:].partition("=")[::2] for a in argv if a.startswith("--"))
    if "tranche" in opts and len(pos) == 3:
        with C.Remplacer(reglages_du_banc()):
            return C.main(argv)
    if set(opts) == {"mesurer-les-betas"} and len(pos) == 1:
        b = mesurer_les_betas(pos[0])
        print(b, "égale à BETAS" if b == sorted(BETAS) else "DIFFÉRENTE DE BETAS")
        return 0 if b == sorted(BETAS) else 1
    if "comparer" in opts and len(pos) > 1 and os.path.isfile(opts.get("juge-simple", "")) and not set(opts) - {"comparer", "juge-simple", "tirages"}:
        refus = B.tranches_qui_manquent(pos[1:])
        idees, _, echecs = C.lire(pos[1:])
        if refus or not idees or any("sorte" not in e for e in idees):
            print("COMPARAISON REFUSÉE — aucun tableau :\n  · " + "\n  · ".join(refus or ["aucune idée de ce banc, ou des idées d'un autre banc"]))
            return 1
        spec = importlib.util.spec_from_file_location("JUGER_LA_LISTE", opts["juge-simple"])
        L = importlib.util.module_from_spec(spec)
        chemins = list(sys.path)
        spec.loader.exec_module(L)
        sys.path[:] = chemins                 # le juge simple ajoute son dossier en tête : les autres modules restent ceux d'ici
        print("Juge simple lu dans %s, empreinte %s" % (os.path.abspath(opts["juge-simple"]), hashlib.sha256(open(opts["juge-simple"], "rb").read()).hexdigest()[:16]))
        print(comparer(C.Regles(pos[0]), L, idees, int(opts.get("tirages", 200))) + "\n\nÉchecs relevés dans les sorties : %d" % echecs)
        return 1 if echecs else 0
    print("usage : <racine> --tranche <k> <n> --idees=<multiple de 18> | <racine> --comparer SORTIE… --juge-simple=<JUGER_LA_LISTE.py> [--tirages=200] | <racine> --mesurer-les-betas")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
