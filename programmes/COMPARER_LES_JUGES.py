#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMPARER_LES_JUGES.py — Sam 02-01-2027 (Paris). SIMULATION UNIQUEMENT : des stratégies FABRIQUÉES dans un marché
FABRIQUÉ ; aucun cours réel n'est lu, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Un « juge » est la règle qui dit si une stratégie est bonne. Au banc du 31-12-2026, le juge actuel
reconnaît 67 des 368 stratégies fabriquées au talent connu, et ne valide aucune des 288 sans talent (A-1722). Jean-Luc,
02-01-2027 : « pourquoi simplement tu ne peux pas […] garder les bonnes stratégies et supprimer totalement les
mauvaises ». Ce programme sépare deux gestes que le banc mélange :
  · JOUER (long, sur GitHub) : fabriquer des milliers d'idées NOUVELLES, les jouer, et écrire pour chaque version les
    MESURES BRUTES, sans rien décider ;
  · COMPARER (court, n'importe où) : relire ces mesures et faire voter chaque juge de la table JUGES.
Un juge nouveau s'essaie donc en ajoutant une ligne à JUGES, sans rien rejouer. Le programme NE TRANCHE RIEN : la règle
du juge appartient à Jean-Luc.
MOTS. IDÉE : une stratégie fabriquée. VERSION : un de ses réglages (16 par idée au banc B1, 32 à 96 au banc B2). MONDE : un
marché fabriqué ; 18 idées y jouent ensemble. NIVEAU : le talent fabriqué (nulle, perdante, zero, faible, moyenne, forte).
RÉGLAGE : les 70 premiers % des séances. EXAMEN : les 30 derniers %. CONTRÔLE 1 : « le gain est réel » (Sharpe dégonflé,
où N est le nombre d'essais). CONTRÔLE 2 : « mieux qu'un placement sans idée dans la même météo » (A-1668).

① RÔLE — Voir ci-dessus.
② CONTEXTE D'APPEL — ① sur GitHub, famille « Juges » de tests/LANCEMENT_DES_EPREUVES.json : `python3 -B
  programmes/COMPARER_LES_JUGES.py <racine> --tranche <k> <n> --idees=<m>` · ② à la main : `<racine> --comparer
  SORTIE1.txt …` (les SORTIE.txt rapatriés) · ③ avant tout envoi : `<racine> --calibrer SORTIE_DU_BANC.txt …
  [--graines=g1,g2]`. L'épreuve tests/EPREUVES_DE_COMPARER_LES_JUGES_Sam_02-01-2027.py l'importe.
③ ENTRÉE — La racine d'un dépôt ; le mode et ses fichiers.
④ CONDITIONS D'ENTRÉE — Celles de BANC_DES_STRATEGIES_SIMULEES (numpy, programmes/, donnees/, gouvernance/).
⑤ SORTIE — Le code : 0 fait · 1 une idée est tombée, un calibrage diffère, ou des tranches manquent (R-734) · 2 ligne de
  commande fausse. Sur la sortie standard : des lignes « MONDE {json} » et « IDEE {json} », ou un tableau.
⑥ TRAITEMENT — Le banc est IMPORTÉ et joue seul (R-708) : `jouer_et_mesurer` lui passe des modules enveloppés qui
  gardent une copie de ce qu'ils rendent (`Observateur`), puis complète les mêmes mesures sur les versions que le banc
  n'aurait pas envoyées à l'examen, par les mêmes fonctions.
⑦ UNITÉ — Euros pour 100 000 € par opération ; fractions ; séances.
⑧ POURQUOI — A-1717, A-1722 ; rapport de l'expert 3 (etudes/AUDIT_DE_LA_METHODE_2027-01-02/) : l'examen ferait payer deux
  fois les essais ; juger un groupe plutôt qu'une stratégie. Demande du Chat du 02-01-2027.
⑨ CE QUI CLOCHE — ① Le talent et le marché sont ceux du banc (⑨ ① et ② de son en-tête) : les nombres de bonnes reconnues valent
  pour CE talent. ② « Bonne » est jugé sur le gain moyen net de toutes les idées du même genre (`verite`), donc à une
  petite erreur de mesure près. ③ Le compte à 5 places n'est joué qu'avec UN tirage au sort
  par version. ④ Le jugement d'un groupe ne se fait qu'au banc B1, où les idées d'un monde ont le même marché
  sans idée. ⑤ Les longues séries ne sont gardées que pour une version par idée ; les autres ont une somme par 5 séances.
⑩ EFFET — Lit la racine et les sorties données ; écrit sur la sortie standard, et le fichier de « --csv » s'il est demandé.
⑪ TERMINAISON — Bornée par le nombre d'idées ou de tirages ; aucun réseau.
"""
import base64
import collections
import json
import math
import os
import random
import sys
import time
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import BANC_DES_STRATEGIES_SIMULEES as B   # noqa: E402

# LES IDÉES NOUVELLES — choix techniques de ce programme, aucun n'est un seuil de la loi.
GRAINE_NEUVE = 900_000_000        # loin des graines du banc, qui restent sous 30 000 000 : aucune idée n'est rejouée
PAS_DES_MONDES = 100              # graine d'un monde = GRAINE_NEUVE + 100 × son numéro ; ses idées prennent +1, +3, …
NIVEAUX = ("nulle", "perdante", "zero", "faible", "moyenne", "forte")
MAUVAISES, BONNES = NIVEAUX[:3], NIVEAUX[3:]
# Le talent θ de chaque niveau (choix technique : au B1 et au B2, celui du banc, et un entre-deux).
TALENTS = {"B1": (0.0, 0.0, 0.0, 0.20, 0.30, 0.40), "B2": (0.0, 0.0, 0.0, 0.35, 0.45, 0.60)}
# LES MAUVAISES DIFFICILES. Les idées θ = 0 perdent 240 à 470 € par opération après frais : un juge les refuse trop facilement
# (experts 1 et 4, 02-01-2027). « zero » et « perdante » n'ont aucun talent non plus, mais chaque opération reçoit une somme
# fixe qui amène son gain moyen VRAI, frais compris, à 0 € et à −100 €. Le contrôle 2, qui compare des prix, ne la voit pas :
# une idée « zero » est donc la limite exacte des deux contrôles, 5 fausses sur 100 attendues à 5 %.
GAIN_VISE = {"perdante": -100.0, "zero": 0.0}
# GAIN MOYEN VRAI D'UNE OPÉRATION SANS TALENT, MARCHÉ SANS DÉRIVE : (objectif, stop, horizon) → (jour calme, jour agité, séances tenues
# en jour calme, en jour agité). Sortie de `--mesurer-les-neutres` ; une dérive de d par an ajoute d ÷ 252 × séances × 100 000 €.
# Mesurée le 02-01-2027 à 00h53 : 60 mondes, 500 achats par monde, réglage et régime ; erreur de 11 à 28 € selon la case.
NEUTRES = {
    (0.03, 0.03, 3): (-290.6, -642.4, 3.3, 2.57),
    (0.03, 0.03, 5): (-290.7, -646.1, 4.14, 2.94),
    (0.03, 0.03, 10): (-334.8, -690.3, 5.1, 3.23),
    (0.03, 0.03, 20): (-342.1, -698.6, 5.45, 3.32),
    (0.03, 0.03, 30): (-328.0, -664.3, 5.48, 3.29),
    (0.03, 0.03, 40): (-335.8, -694.3, 5.46, 3.29),
    (0.03, 0.06, 3): (-334.6, -915.4, 3.61, 3.18),
    (0.03, 0.06, 5): (-369.3, -979.9, 4.93, 4.03),
    (0.03, 0.06, 10): (-346.5, -1069.2, 7.12, 5.13),
    (0.03, 0.06, 20): (-385.6, -1048.2, 9.06, 5.81),
    (0.03, 0.06, 30): (-336.0, -1081.7, 9.64, 6.02),
    (0.03, 0.06, 40): (-358.6, -1043.5, 9.75, 5.96),
    (0.05, 0.03, 3): (-219.4, -470.9, 3.6, 2.99),
    (0.05, 0.03, 5): (-180.2, -527.3, 4.86, 3.66),
    (0.05, 0.03, 10): (-201.3, -594.9, 6.71, 4.4),
    (0.05, 0.03, 20): (-207.2, -612.0, 8.02, 4.78),
    (0.05, 0.03, 30): (-182.5, -627.0, 8.28, 4.83),
    (0.05, 0.03, 40): (-181.0, -601.2, 8.41, 4.89),
    (0.05, 0.06, 3): (-215.4, -735.4, 3.92, 3.61),
    (0.05, 0.06, 5): (-241.2, -855.7, 5.62, 4.81),
    (0.05, 0.06, 10): (-175.9, -982.4, 8.85, 6.68),
    (0.05, 0.06, 20): (-193.4, -1068.1, 12.52, 8.24),
    (0.05, 0.06, 30): (-205.6, -1086.8, 14.06, 8.83),
    (0.05, 0.06, 40): (-206.9, -1074.7, 14.83, 8.96),
}
COPIES = 3                        # par niveau et par monde : 0 · 1, jumelle de 0 · 2, seule
PART_COMMUNE = 0.8                # part des signaux qu'une jumelle garde de son modèle : deux stratégies qui se ressemblent
IDEES_PAR_MONDE = len(NIVEAUX) * COPIES
DECALAGE_DE_LA_JUMELLE = 500_000_007
SEANCES_PAR_SEMAINE, SEANCES_PAR_MOIS = 5, 20
VERSIONS_EN_SERIE = 16            # au plus, celles de plus petit p70
CHAMPS = ("gain70", "n70", "p70", "p_meteo70", "types70", "gain30", "n30", "p_gain30", "p_meteo30", "types30", "kelly",
          "sharpe30", "asym30", "aplat30", "sharpe30e", "asym30e", "aplat30e", "sharpe70", "sharpe70e", "ecart70e",
          # les mêmes sur le COMPTE À 5 PLACES, une position par action (suffixe « c ») ; Sharpe sur les euros du jour
          "gain70c", "n70c", "p70c", "p_meteo70c", "gain30c", "n30c", "p_gain30c", "p_meteo30c", "sharpe30c", "asym30c", "aplat30c", "sharpe70c", "ecart70c")
PLACES = 5
MISE = 100000.0


class Relais:
    """Un module, avec quelques fonctions remplacées.
    ① RÔLE — Donner au banc un module qui observe ② `jouer_et_mesurer` ③ `module` ; `remplace` : {nom : fonction} ④ —
    ⑤ l'objet [rend: 1] ⑥ attributs posés, le reste lu dans le module ⑦ — ⑧ le vrai module n'est pas modifié ⑨ — ⑩ —
    ⑪ rend. [sort: non]"""

    def __init__(self, module, **remplace):
        """Range. ① construire ② la classe ③ voir la classe ④ — ⑤ — [rend: rien] ⑥ poser ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        self._module = module
        self.__dict__.update(remplace)

    def __getattr__(self, nom):
        """Lit le reste. ① relais ② Python ③ `nom` ④ — ⑤ l'attribut [rend: 1] ⑥ getattr ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend ou lève. [sort: non]"""
        return getattr(self._module, nom)


class Remplacer:
    """Remplace des fonctions de modules le temps d'un bloc, et les remet toujours.
    ① RÔLE — Observer et mémoriser sans toucher au banc ② `jouer_et_mesurer`, `Memoire` ③ `liste` : [(module, nom,
    fonction)] ④ — ⑤ l'objet [rend: 1] ⑥ poser à l'entrée, remettre à la sortie ⑦ — ⑧ même geste que B.EcartEnMemoire
    ⑨ borné au bloc ⑩ modifie des modules le temps du bloc ⑪ rend. [sort: non]"""

    def __init__(self, liste):
        """Range. ① construire ② la classe ③ `liste` ④ — ⑤ — [rend: rien] ⑥ ranger ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        self.liste, self.avant = liste, []

    def __enter__(self):
        """Pose. ① poser ② with ③ — ④ — ⑤ l'objet [rend: 1] ⑥ setattr ⑦ — ⑧ — ⑨ — ⑩ modifie ⑪ rend. [sort: non]"""
        for mod, nom, f in self.liste:
            self.avant.append((mod, nom, getattr(mod, nom)))
            setattr(mod, nom, f)
        return self

    def __exit__(self, *exc):
        """Remet. ① remettre ② with ③ l'exception ④ — ⑤ faux [rend: 1] ⑥ setattr à rebours ⑦ — ⑧ — ⑨ — ⑩ remet ⑪ rend. [sort: non]"""
        while self.avant:
            setattr(*self.avant.pop())
        return False


def memoires(M):
    """Rend les remplacements qui évitent de refaire un même calcul ; aucun résultat ne change.

    ① RÔLE — Gagner du temps : sur une idée, 190 des 263 s profilées refaisaient la même table de Kendall (02-01-2027).
    ② CONTEXTE D'APPEL — `jouer_une_tranche`, `calibrer`, l'épreuve. ③ ENTRÉE — `M` : les modules du banc.
    ④ CONDITIONS D'ENTRÉE — Un seul dépôt par processus. ⑤ SORTIE — la liste pour `Remplacer`. [rend: 1]
    ⑥ TRAITEMENT — ① `seuils_de_kendall(n, seuil)` : sa ligne n ne dépend que de n et du seuil ; une table plus longue
      commence par la plus courte, on garde donc la plus longue (arrondie à 300 au-dessus) · ② `seances_du_marche` :
      gardée tant que les cours sont les mêmes objets · ③ `trouver` : le chemin d'un fichier de la racine.
    ⑦ UNITÉ — — ⑧ POURQUOI — Le calibrage compare les sorties AVEC ces mémoires aux résultats connus, bit à bit.
    ⑨ CE QUI CLOCHE — `admis` n'entre pas dans la clé du marché : il ne dépend ici que des cours (aucune lecture).
    ⑩ EFFET — Garde un monde en mémoire. ⑪ TERMINAISON — Rend la main. [sort: non]
    """
    kendall, marches, chemins = {}, {}, {}
    k0, m0, t0 = M["CE"].seuils_de_kendall, M["J"].seances_du_marche, M["JS"].trouver

    def k(n_max, seuil):
        """Table de Kendall. ① mémoire ② le banc ③ `n_max`, `seuil` ④ — ⑤ la table [rend: 1] ⑥ ① de `memoires` ⑦ — ⑧ — ⑨ — ⑩ mémoire ⑪ rend. [sort: non]"""
        if len(kendall.get(seuil, ())) <= n_max:
            kendall[seuil] = k0(300 * (int(n_max) // 300 + 1), seuil)
        return kendall[seuil][:int(n_max) + 1]

    def m(cours, noms, cal, admis, types_du_jour, debut, fin):
        """Séances du marché. ① mémoire ② le juge ③ ceux de la fonction ④ — ⑤ son rendu [rend: 1] ⑥ ② de `memoires` ⑦ — ⑧ — ⑨ ⑨ de `memoires` ⑩ mémoire ⑪ rend. [sort: non]"""
        if marches.get("cours") is not cours:
            marches.clear()
            marches["cours"] = cours
        cle = (tuple(noms), debut, fin, len(cal), tuple(types_du_jour.values()).__hash__())
        if cle not in marches:
            marches[cle] = m0(cours, noms, cal, admis, types_du_jour, debut, fin)
        return marches[cle]

    def t(base, *motifs):
        """Chemin d'un fichier. ① mémoire ② le Kelly du juge ③ ceux de la fonction ④ — ⑤ le chemin [rend: 1] ⑥ ③ de `memoires` ⑦ — ⑧ — ⑨ — ⑩ mémoire ⑪ rend. [sort: non]"""
        if (base, motifs) not in chemins:
            chemins[(base, motifs)] = t0(base, *motifs)
        return chemins[(base, motifs)]
    return [(M["CE"], "seuils_de_kendall", k), (M["J"], "seances_du_marche", m), (M["JS"], "trouver", t)]


def idees_du_monde(num):
    """Rend la description des 18 idées d'un monde.
    ① RÔLE — Dire en un seul endroit quelles idées sont fabriquées ② `jouer_une_tranche`, l'épreuve ③ `num` : numéro du
    monde ④ num ≥ 0 ⑤ une liste de dictionnaires [rend: 1] ⑥ un monde sur trois au banc B2 ; dérive du marché 0 puis 6 %
    par an ; six niveaux × trois copies ; `graine_de_jeu` d'une jumelle = celle de son modèle (mêmes familles, mêmes
    univers) ⑦ fractions ⑧ des idées d'un même monde se ressemblent par le marché, des jumelles par leurs signaux ⑨ — ⑩ —
    ⑪ rend. [sort: non]"""
    banc = "B2" if num % 3 == 2 else "B1"
    derive = B.DERIVES_ANNUELLES[(num // 3) % len(B.DERIVES_ANNUELLES)]
    g0, out = GRAINE_NEUVE + PAS_DES_MONDES * num, []
    for i, niveau in enumerate(NIVEAUX):
        for c in range(COPIES):
            g = g0 + 1 + 2 * (COPIES * i + c)
            out.append({"monde": num, "graine_du_monde": g0, "graine": g, "graine_de_jeu": g - 2 if c == 1 else g,
                        "jumelle": c == 1, "banc": banc, "derive": derive, "niveau": niveau, "copie": c,
                        "talent": TALENTS[banc][i], "vise": GAIN_VISE.get(niveau)})
    return out


def gain_sans_talent(reglage, agite, derive):
    """Rend le gain moyen vrai d'une opération sans talent, selon le régime de la veille de l'achat.
    ① RÔLE — Savoir ce qu'il faut ajouter pour viser zéro ② `jouer_et_mesurer`, l'épreuve ③ `reglage` : (objectif, stop, horizon) ; `agite` : 0 calme, 1 agité ; `derive` par an ④ réglage de
    NEUTRES ⑤ des euros [rend: 1] ⑥ la table, plus la dérive × séances tenues ⑦ euros ⑧ par régime, et non en moyenne : le gain vrai reste zéro quels que soient les jours où la stratégie achète
    ⑨ erreur de la table : 11 à 28 € ⑩ — ⑪ rend ou lève KeyError. [sort: non]"""
    c = NEUTRES[tuple(reglage)]
    return c[agite] + derive / 252.0 * c[2 + agite] * MISE


def compte_a_places(ops, rang, graine, places):
    """Rend les opérations d'un compte à nombre de places fixe, une position par action.
    ① RÔLE — Juger l'argent que le compte peut vraiment placer (experts 1 et 4, 02-01-2027) ② `jouer_et_mesurer`, l'épreuve ③ `ops` : toutes les opérations d'une version ; `rang` : {date : rang} ; `graine` : du tirage
    au sort ; `places` ④ — ⑤ une liste, dans l'ordre des achats [rend: 1] ⑥ jour par jour, signaux du jour dans un ordre tiré au sort ; on achète si une place est libre et si l'action n'est pas déjà tenue ;
    une place vendue le jour j sert à partir de j + 1 (l'achat est à l'ouverture, la vente en séance) ⑦ rangs ⑧ les jetons illimités flattent les achats empilés ⑨ UN seul tirage au sort par version
    ⑩ — ⑪ rend. [sort: non]"""
    rng, tenues, out = random.Random(graine), {}, []
    for a, _, o in sorted(((rang[o["date_entree"]], rng.random(), o) for o in ops), key=lambda x: x[:2]):
        tenues = {v: k for v, k in tenues.items() if k >= a}
        if len(tenues) < places and o["valeur"] not in tenues:
            tenues[o["valeur"]] = rang[o["date_sortie"]]
            out.append(o)
    return out


def mesurer_les_neutres(racine, mondes=60, par_case=500):
    """Mesure la table NEUTRES, par la mécanique d'achat et de vente du banc.
    ① RÔLE — Donner aux mauvaises difficiles leur gain exact ② `main --mesurer-les-neutres` ③ `racine` ; `mondes` ; `par_case` : achats par monde, réglage et régime ④ — ⑤ la table
    [rend: 1] ⑥ achats au hasard, sans dérive, séparés selon le régime de la veille ; on retire de chaque gain le hasard du marché pendant les séances tenues (moyenne des actions moins sa moyenne vraie
    selon le régime du jour) ; moyenne par case ⑦ euros, séances ⑧ sans ce retrait, l'erreur d'un monde est d'environ 120 € ⑨ erreur restante : écrite à côté ⑩ — ⑪ bornée. [sort: non]"""
    M = B._charger(racine)
    tps = sorted({(tp, sl, h) for tp in B.OBJECTIFS for sl in B.STOPS for hs in B.HORIZONS_B2 for h in hs})
    s = {(r, g): [] for r in tps for g in (0, 1)}
    for w in range(mondes):
        monde = B.fabriquer_le_monde(GRAINE_NEUVE + 50_000_000 + w, 0.0)
        cours, reg, dates = monde["cours"], monde["regimes"], monde["dates"]
        rang, noms, rng = {d: i for i, d in enumerate(dates)}, sorted(cours), random.Random(w)
        cumul = [0.0]
        for t in range(len(dates)):
            m = sum(cours[v][t]["close"] / cours[v][t - 1]["close"] - 1.0 for v in noms) / len(noms) if t else 0.0
            cumul.append(cumul[-1] + m - (0.0003 if reg[t] == 0 else -0.0012))   # les deux moyennes de B.fabriquer_le_monde
        jours = [[j for j in range(1, len(dates) - 45) if reg[j - 1] == g] for g in (0, 1)]
        for r in tps:
            e = M["C2"].mecanique_du_tirage(M["JS"], cours, *r, M["MP"], None, None, None, {}, seances=dates)[0]
            for g in (0, 1):
                xs, ds = [], []
                for _ in range(par_case):
                    j = rng.choice(jours[g])
                    o = e(rng.choice(noms), j)
                    k = rang[o["date_sortie"]]
                    xs.append(o["net"] - MISE * (cumul[k + 1] - cumul[j]))
                    ds.append(k - j + 1)
                s[r, g].append((sum(xs) / par_case, sum(ds) / par_case))
    table = {}
    for r in tps:
        m = [[sum(x[i] for x in s[r, g]) / mondes for i in (0, 1)] for g in (0, 1)]
        err = [math.sqrt(sum((x[0] - m[g][0]) ** 2 for x in s[r, g]) / (mondes - 1) / mondes) for g in (0, 1)]
        table[r] = (round(m[0][0], 1), round(m[1][0], 1), round(m[0][1], 2), round(m[1][1], 2))
        print("    %r: %r,   # à ± %.0f € (calme), ± %.0f € (agité) près" % (r, table[r], err[0], err[1]), flush=True)
    return table


def signaux_d_une_jumelle(fabriquer):
    """Rend une fabrique de signaux qui garde 80 % de ceux du modèle.
    ① RÔLE — Deux stratégies qui se ressemblent ② `jouer_et_mesurer` ③ `fabriquer` : B.fabriquer_les_signaux ④ — ⑤ une
    fonction de même signature [rend: 1] ⑥ A = 80 % du modèle + 20 % d'un tirage neuf de même talent ; B = un signal de A
    sur deux + autant du tirage neuf ⑦ rangs ⑧ A-1717 : des stratégies qui se ressemblent ne sont pas autant de preuves
    ⑨ « avantage » est la moyenne pondérée, pas une mesure ⑩ — ⑪ rend. [sort: non]"""
    def f(monde, graine, talent, *a, **k):
        """Signaux mêlés. ① voir au-dessus ② le banc ③ ceux de B.fabriquer_les_signaux ④ — ⑤ même forme [rend: 1] ⑥ voir au-dessus ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        x, y = fabriquer(monde, graine, talent, *a, **k), fabriquer(monde, graine + DECALAGE_DE_LA_JUMELLE, talent, *a, **k)
        rng = random.Random(graine + DECALAGE_DE_LA_JUMELLE + 1)
        sa = sorted({s for s in x["A"] if rng.random() < PART_COMMUNE} | {s for s in y["A"] if rng.random() >= PART_COMMUNE})
        sb = sorted(set(sa[::2]) | set(rng.sample(y["A"], min(len(y["A"]), len(sa) // 2))))
        return {"A": sa, "B": sb, "n_bons": x["n_bons"],
                "avantage": PART_COMMUNE * x["avantage"] + (1 - PART_COMMUNE) * y["avantage"]}
    return f


def _arrondi(x, n=9):
    """Arrondit à n chiffres utiles. ① taille du texte ② `jouer_et_mesurer` ③ `x`, `n` ④ — ⑤ nombre, ou None si absent ou non fini [rend: 1]
    ⑥ format g ⑦ — ⑧ une sortie lisible par json partout ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return None if x is None or not math.isfinite(x) else float("%.*g" % (n, x))


def emballer(tableaux):
    """Rend des tableaux numpy en un texte compact. ① RÔLE — Écrire les séries dans une ligne ② `jouer_et_mesurer`, `jouer_une_tranche`
    ③ `tableaux` : {nom : tableau} ④ — ⑤ {table : [[nom, type, forme]], octets : texte} [rend: 1] ⑥ octets bout à bout, zlib, base85 ⑦ —
    ⑧ environ 10 ko par idée ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    t = [(n, a.dtype.str, list(a.shape)) for n, a in tableaux.items()]
    return {"table": t, "octets": base64.b85encode(zlib.compress(b"".join(a.tobytes() for a in tableaux.values()), 9)).decode()}


def deballer(paquet):
    """Inverse d'`emballer`. ① relire ② les juges, l'épreuve ③ `paquet` ④ — ⑤ {nom : tableau} [rend: 1] ⑥ inverse ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    import numpy as np
    brut, out, i = zlib.decompress(base64.b85decode(paquet["octets"])), {}, 0
    for nom, dt, forme in paquet["table"]:
        n = int(np.prod(forme)) * np.dtype(dt).itemsize
        out[nom] = np.frombuffer(brut[i:i + n], dtype=dt).reshape(forme)
        i += n
    return out


def dates_d_achat(series, version):
    """Rend les rangs de séance des achats d'une version. ① relire ② les juges, l'épreuve ③ `series` déballées ; `version` : son rang ④ — ⑤ un tableau [rend: 1] ⑥ la liste de la version, sommes cumulées ⑦ rangs ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    b, q = series["achats_bornes"], series["achats_de"][version]
    return series["achats"][b[q]:b[q + 1]].astype(int).cumsum()


def _par_paquets(series, taille):
    """Somme des séries par paquets de séances, sur un octet. ① RÔLE — Garder l'allure de toutes les versions ② `jouer_et_mesurer` ③ `series` : versions ×
    séances, en euros ; `taille` ④ — ⑤ DEUX valeurs : les entiers de −127 à 127, l'échelle de chaque version en euros [rend: 2] ⑥ somme, division
    par le plus grand ⑦ euros ⑧ la taille de la sortie ⑨ erreur d'au plus 0,4 % du plus grand ⑩ — ⑪ rend. [sort: non]"""
    import numpy as np
    s = np.add.reduceat(np.asarray(series), np.arange(0, len(series[0]), taille), axis=1)
    e = np.maximum(np.abs(s).max(axis=1), 1e-9) / 127.0
    return np.rint(s / e[:, None]).astype("i1"), e.astype("<f4")


def jouer_et_mesurer(racine, M, S, d, largeur, monde=None, colonnes=()):
    """Joue une idée PAR LE BANC et rend ses mesures brutes, version par version.

    ① RÔLE — Le cœur du mode long : tout ce qu'un juge peut demander, aucune décision.
    ② CONTEXTE D'APPEL — `jouer_une_tranche`, `calibrer`, l'épreuve.
    ③ ENTRÉE — `racine`, `M`, `S` : comme B.jouer_une_idee · `d` : une idée d'`idees_du_monde` (ou les mêmes clés, `case` en
      plus) · `largeur` : le filtre large en vigueur, tel qu'une colonne du banc le nomme (« 0.5 ») · `monde` : déjà
      fabriqué, ou None · `colonnes` : les colonnes que le banc doit juger lui-même ; aucune pour une idée nouvelle.
    ④ CONDITIONS D'ENTRÉE — Sous `Remplacer(memoires(M))` pour aller vite ; juste aussi sans.
    ⑤ SORTIE — TROIS valeurs : l'enregistrement (sérialisable), le rendu du banc, le monde joué.
      [rend: 3]
    ⑥ TRAITEMENT — ① le banc joue, avec des modules enveloppés qui gardent opérations, courbes, historiques, groupes, tirages ·
      ② pour CHAQUE version, les mesures de l'examen : celles du banc s'il les a faites, sinon les mêmes fonctions avec les
      mêmes arguments · ③ les versions que le juge actuel enverrait, et leur k · ④ les moments des séries · ⑤ les séries, si
      une version au moins gagne au réglage : par semaine et par mois pour 16 versions au plus, jour par jour pour la
      « championne » (plus petit p70).
    ⑦ UNITÉ — CHAMPS : euros, fractions, Sharpe par séance ; suffixe « e » : mesuré sur les euros du jour et non sur le
      rendement de l'argent placé (l'expert 1 a mesuré que 18 % des versions gagnantes y changent de signe).
    ⑧ POURQUOI — Demande du Chat du 02-01-2027 ; R-708.
    ⑨ CE QUI CLOCHE — La ligne qui arrondit k est celle du banc, recopiée (il ne l'expose pas) ; le calibrage la confronte.
    ⑩ EFFET — Remplace des fonctions le temps du jeu. ⑪ TERMINAISON — Bornée. [sort: non]
    """
    import numpy as np
    J, C2, CC, CE, SU, JF, SD = (M[x] for x in ("J", "C2", "CC", "CE", "SU", "JF", "SD"))
    vu = {"courbes": [], "histoires": [], "tirages": [], "groupes": {}, "serie": None, "monde": monde}

    def courbe(ops, seances, clotures=None, mise=None):
        """Observe la courbe. ① observer ② le banc ③ ceux de la fonction ④ — ⑤ son rendu [rend: 1] ⑥ appeler, garder ⑦ — ⑧ — ⑨ — ⑩ garde ⑪ rend. [sort: non]"""
        r = CC.courbe_du_compte(ops, seances, clotures, mise)
        vu["courbes"].append((ops, r))
        return r

    def tirer(*a, **k):
        """Observe le contrôle 2. ① observer ② le banc, et l'étape ② ③ ceux de la fonction ④ — ⑤ son rendu [rend: 1] ⑥ appeler, garder avec les séries notées ⑦ — ⑧ — ⑨ — ⑩ garde ⑪ rend. [sort: non]"""
        vu["serie"] = None
        r = C2.tirer_le_jour_au_hasard(*a, **k)
        vu["tirages"].append((a, r, vu["serie"]))
        return r

    def grouper(indices, gains, plafond=None):
        """Observe les groupes, une fois par liste. ① mémoire ② le banc ③ ceux de la fonction ④ — ⑤ les groupes [rend: 1] ⑥ appeler, garder ⑦ — ⑧ à idée fixée, la liste des rangs fixe les gains ⑨ — ⑩ garde ⑪ rend. [sort: non]"""
        c = (tuple(indices), plafond)
        if c not in vu["groupes"]:
            vu["groupes"][c] = CE.grouper_les_versions_semblables(indices, gains, plafond)
        return [list(g) for g in vu["groupes"][c]]
    def mecanique(juge, cours, tp, sl, h, *a, **k):
        """Ajoute à chaque opération la somme fixe d'une mauvaise difficile. ① viser un gain moyen ② le banc, une fois sans réglage puis une fois par version ③ ceux de la fonction ④ — ⑤ DEUX valeurs, les
        siennes [rend: 2] ⑥ copie de l'opération, `net` + la somme du régime de la veille ; les prix ne changent pas ⑦ euros ⑧ GAIN_VISE ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        entree, admis = C2.mecanique_du_tirage(juge, cours, tp, sl, h, *a, **k)
        if d.get("vise") is None or tp is None:
            return entree, admis
        plus = [d["vise"] - gain_sans_talent((tp, sl, h), g, d["derive"]) for g in (0, 1)]

        def entree_visee(v, j):
            """Une opération, somme ajoutée. ① voir `mecanique` ② le banc ③ valeur, rang ④ — ⑤ l'opération ou None [rend: 1] ⑥ copier ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
            o = entree(v, j)
            return None if o is None else dict(o, net=o["net"] + plus[vu["monde"]["regimes"][j - 1]])
        entree_visee.achat_a_prix_fixe = entree.achat_a_prix_fixe
        return entree_visee, admis
    note0, hist0, monde0, sig0 = J.noter_a_meteo_egale, B.historique_du_reglage, B.fabriquer_le_monde, B.fabriquer_les_signaux

    def note(*a, **k):
        """Observe les séries notées. ① observer ② le juge ③ ceux de la fonction ④ — ⑤ son rendu [rend: 1] ⑥ garder l'appel sans « attente » ⑦ — ⑧ — ⑨ — ⑩ garde ⑪ rend. [sort: non]"""
        if k.get("attente") is None:
            vu["serie"] = a
        return note0(*a, **k)

    def histoire(*a):
        """Observe l'historique. ① observer ② le banc ③ ceux de la fonction ④ — ⑤ son rendu [rend: 1] ⑥ appeler, garder ⑦ — ⑧ — ⑨ — ⑩ garde ⑪ rend. [sort: non]"""
        vu["histoires"].append((a, hist0(*a)))
        return vu["histoires"][-1][1]

    def faire_le_monde(*a, **k):
        """Rend le monde partagé. ① partager ② le banc ③ ceux de la fonction ④ — ⑤ le monde [rend: 1] ⑥ celui reçu, sinon fabriqué ⑦ — ⑧ — ⑨ — ⑩ garde ⑪ rend. [sort: non]"""
        if vu["monde"] is None:
            vu["monde"] = monde0(d["graine_du_monde"], *a[1:], **k)
        return vu["monde"]
    N2 = dict(M, CC=Relais(CC, courbe_du_compte=courbe), C2=Relais(C2, tirer_le_jour_au_hasard=tirer, mecanique_du_tirage=mecanique),
              CE=Relais(CE, grouper_les_versions_semblables=grouper))
    liste = [(J, "noter_a_meteo_egale", note), (B, "historique_du_reglage", histoire), (B, "fabriquer_le_monde", faire_le_monde),
             (B, "COLONNES_DU_FILTRE_LARGE", tuple(colonnes))]
    if d["jumelle"]:
        liste.append((B, "fabriquer_les_signaux", signaux_d_une_jumelle(sig0)))
    with Remplacer(liste):
        r = B.jouer_une_idee(racine, N2, S, d["graine_de_jeu"], d["talent"], d["derive"], banc=d["banc"], case=d.get("case", "base"))
        N = len(r["versions"])
        if len(vu["courbes"]) != 2 * N or len(vu["histoires"]) != N:
            raise RuntimeError("le banc n'a plus la forme observée : %d courbes, %d historiques, %d versions"
                               % (len(vu["courbes"]), len(vu["histoires"]), N))
        dates, rang, fr, _ = vu["histoires"][0][0][1:]
        periode30 = (dates[rang[fr] + 1], dates[-1])
        strict, _ = J.seuil_de_la_loi(S["table_loi"], "seuil_de_preuve", N)
        candidats = [i for i, v in enumerate(r["versions"]) if v["e4"]["base"]]
        tir70, tir30 = vu["tirages"][:N], dict(zip(candidats, vu["tirages"][N:]))
        lignes, series, jours_c = [], {}, {}
        for i, v in enumerate(r["versions"]):
            (o70, k70), (o30, k30), e4, e5 = vu["courbes"][2 * i], vu["courbes"][2 * i + 1], v["e4"], v["e5"]
            a = tir70[i][0]                      # ops, cours, univers, entree, admis, periode, decoupage, tirages
            if e5 is None:
                try:
                    p = J.probabilite_que_le_gain_soit_du_hasard(o30, strict)
                except ValueError:
                    p = None
                kel = JF._kelly(racine, None, o30)[0]
                e5 = {"p_gain30": p, "types30": B._etat_des_types(o30, a[6].types, J, S["epoque_perdante"]),
                      "kelly": None if kel is None else kel["kelly"]}
            if i not in tir30:
                tirer(o30, *a[1:5], periode30, a[6], a[7], reglage=vu["histoires"][i][1])
                tir30[i] = vu["tirages"][-1]
            m = C2.mesurer_le_hasard(o30, tir30[i][1])
            mom = {}
            for nom, s in (("30", k30["rendements"]), ("30e", [g / MISE for g in k30["gains_eur"]]),
                           ("70", k70["rendements"]), ("70e", [g / MISE for g in k70["gains_eur"]])):
                try:
                    mom[nom] = SD.moments_des_rendements(s)
                except ValueError:
                    mom[nom] = {}
            x = {"gain70": e4["gain70"], "n70": e4["n70"], "p70": e4["p70"], "types70": e4["types70"] == "PASSE",
                 "p_meteo70": None if e4["raison_hasard70"] else e4["p_hasard70"],
                 "gain30": math.fsum(o["net"] for o in o30), "n30": len(o30), "p_gain30": e5["p_gain30"],
                 "p_meteo30": None if m["raison"] else m["valeur"], "types30": e5["types30"] == "PASSE", "kelly": e5["kelly"],
                 "ecart70e": mom["70e"].get("ecart_type")}
            for s in ("30", "30e"):
                x.update({"sharpe" + s: mom[s].get("sharpe"), "asym" + s: mom[s].get("asymetrie"),
                          "aplat" + s: mom[s].get("aplatissement")})
            x["sharpe70"], x["sharpe70e"] = mom["70"].get("sharpe"), mom["70e"].get("sharpe")
            # le compte à 5 places : les mêmes mesures, par les mêmes fonctions, sur les seules opérations qu'il peut prendre
            tout = compte_a_places(vu["histoires"][i][0][0], rang, d["graine"] * 1000 + i, PLACES)
            la = {id(o) for o in tout}
            c70, c30 = [o for o in o70 if id(o) in la], [o for o in o30 if id(o) in la]
            reg = dict(vu["histoires"][i][1])
            reg["operations"] = [o for o in reg["operations"] if id(o) in la]
            for part, ops, seances, periode, histo in (("70c", c70, k70["dates"], a[5], None), ("30c", c30, k30["dates"], periode30, reg)):
                try:
                    p = J.probabilite_que_le_gain_soit_du_hasard(ops, strict)
                except ValueError:
                    p = None
                x.update({"gain" + part: math.fsum(o["net"] for o in ops), "n" + part: len(ops), ("p_gain30c" if part == "30c" else "p70c"): p})
                mh = C2.mesurer_le_hasard(ops, C2.tirer_le_jour_au_hasard(ops, *a[1:5], periode, a[6], a[7], reglage=histo))
                x["p_meteo" + part] = None if mh["raison"] else mh["valeur"]
                jour = CC.courbe_du_compte(ops, seances, vu["monde"]["clotures"])["gains_eur"]
                try:
                    mo = SD.moments_des_rendements([g / (PLACES * MISE) for g in jour])
                except ValueError:
                    mo = {}
                x.update({"sharpe" + part: mo.get("sharpe"), "asym" + part: mo.get("asymetrie"), "aplat" + part: mo.get("aplatissement"), "ecart" + part: mo.get("ecart_type")})
                if part == "30c":
                    jours_c[i] = jour
            lignes.append([int(x[c]) if isinstance(x[c], bool) else _arrondi(x[c], 12 if c.startswith("p") else 8) for c in CHAMPS])
            series[i] = (k70, k30, tir30[i][2])
        # ③ ce que le juge actuel enverrait, et son k (la ligne du banc)
        env = B.envoyees_de_la_colonne(candidats, [v["e4"] for v in r["versions"]], largeur)
        k_env = None
        if env:
            k_env = 1 if len(env) == 1 else max(1, min(len(env), int(math.ceil(CE.mesurer_le_nombre_effectif(
                np.array([list(series[i][0]["gains_eur"]) for i in env]), 0.05)["k_prudent"] - 1e-9))))
        groupes = vu["groupes"].get((tuple(range(N)), None))
        try:
            pbo_e = float(SU.probabilite_de_surapprentissage(np.array([series[i][0]["gains_eur"] for i in range(N)]).T)["pbo"])
        except (ValueError, ArithmeticError):
            pbo_e = None
    de_qui = [None] * N
    for g, membres in enumerate(groupes or ()):
        for i in membres:
            de_qui[i] = g
    p70 = [1.0 if x[2] is None else x[2] for x in lignes]
    rangs = sorted(range(N), key=lambda i: (p70[i], -lignes[i][0], i))
    rangs_c = sorted(range(N), key=lambda i: (1.0 if lignes[i][CHAMPS.index("p70c")] is None else lignes[i][CHAMPS.index("p70c")], -lignes[i][CHAMPS.index("gain70c")], i))
    rec = {c: d[c] for c in ("monde", "graine", "banc", "derive", "niveau", "copie", "talent")}
    rec.update({"case": d.get("case", "base"), "N": N, "T30": len(series[0][1]["gains_eur"]), "pbo": r["pbo"], "pbo_euros": pbo_e,
                "groupe": de_qui, "envoyees": env, "k": k_env, "championne": rangs[0], "championne_c": rangs_c[0], "versions": lignes,
                "reglages": [list(v["v"]) for v in r["versions"]],
                "quand": [f["quand"] for f in r["familles"]] if r.get("banc") == "B2" else None, "series": None})
    if max(x[0] for x in lignes) > 0:
        c, gardees = rangs[0], sorted(rangs[:VERSIONS_EN_SERIE])
        sem, e_sem = _par_paquets([series[i][1]["gains_eur"] for i in gardees], SEANCES_PAR_SEMAINE)
        mois, e_mois = _par_paquets([series[i][0]["gains_eur"] for i in gardees], SEANCES_PAR_MOIS)
        t = {"gardees": np.array(gardees, "u1"), "semaines30": sem, "echelle_semaines": e_sem, "mois70": mois, "echelle_mois": e_mois,
             "jour30": (np.array(series[c][1]["gains_eur"]) / 1000.0).astype("<f2"),
             "jour30c": (np.array(jours_c[rangs_c[0]]) / 1000.0).astype("<f2"),
             "ouvertes30": np.minimum(series[c][1]["positions_ouvertes"], 255).astype("u1")}
        # les dates d'achat, une seule fois par liste distincte (des réglages de vente différents partagent leurs achats)
        listes, vers = {}, []
        for i in range(N):
            z = tuple(sorted(rang[o["date_entree"]] for o in vu["courbes"][2 * i][0] + vu["courbes"][2 * i + 1][0]))
            vers.append(listes.setdefault(z, len(listes)))
        pas = np.array([x for z in listes for x in np.diff(z, prepend=0)], "<u2")   # l'écart au jour d'achat précédent ; `dates_d_achat` relit
        t["achats"] = pas.astype("u1") if pas.max(initial=0) < 256 else pas
        t["achats_bornes"], t["achats_de"] = np.cumsum([0] + [len(z) for z in listes]).astype("<u4"), np.array(vers, "u1")
        if d["banc"] == "B1" and series[c][2] is not None:
            g, e, _, ty, jug = series[c][2]
            t["brut30"], t["investi30"] = (g[jug] / 1000.0).astype("<f2"), (e[jug] / 1000.0).astype("<f2")
            t["passe"] = np.array([[y, ((ty == y) & ~jug).sum(), e[(ty == y) & ~jug].sum()] for y in sorted(set(ty.tolist()))], "<f8")
            vu["monde"].setdefault("marche30", (series[c][2][2][jug], ty[jug]))
        rec["series"] = emballer(t)
    return rec, r, vu["monde"]


def jouer_une_tranche(racine, k, n, m):
    """Joue les mondes de la tranche k sur n ; écrit les mesures.
    ① RÔLE — Le mode long ② `main` ③ `racine` ; `k`, `n` : la tranche ; `m` : idées au total, un multiple de 18 ④ 0 ≤ k < n ⑤ le
    code, 0 ou 1 [rend: 1] ⑥ les mondes ≡ k (mod n), un par un ; l'en-tête et la fin ont la forme que lit B.tranches_qui_manquent ⑦ secondes ⑧ une idée
    qui tombe est dite et rougit (R-734), sans cacher les autres ⑨ — ⑩ écrit ⑪ bornée. [sort: non]"""
    M = B._charger(racine)
    S = B.lire_les_seuils_du_banc(racine, M)
    largeur, raison = M["C2"].largeur_du_filtre_large(racine)
    if largeur is None:
        print("ÉCHEC filtre large illisible : %s" % raison)
        return 1
    print("BANC JUGES — tranche %d/%d, %d idées au total ; filtre large %r" % (k, n, m, largeur), flush=True)
    code = faites = 0
    with Remplacer(memoires(M)):
        for num in range(k, m // IDEES_PAR_MONDE, n):
            monde, dit = None, False
            for d in idees_du_monde(num):
                t0 = time.time()
                try:
                    rec, _, monde = jouer_et_mesurer(racine, M, S, d, str(largeur), monde)
                except Exception as x:   # noqa: BLE001 — dite, et le code devient 1
                    print("ÉCHEC graine %d : %s: %s" % (d["graine"], type(x).__name__, str(x)[:300]), flush=True)
                    code = 1
                    continue
                if "marche30" in monde and not dit:
                    i, ty = monde["marche30"]
                    print("MONDE " + json.dumps({"monde": num, "marche": emballer({"indice": i.astype("<f4"), "types": ty.astype("i1")})}), flush=True)
                    dit = True
                rec["duree_s"] = round(time.time() - t0, 1)
                print("IDEE " + json.dumps(rec, ensure_ascii=False, separators=(",", ":")), flush=True)
                faites += 1
    print("FIN DE TRANCHE %d/%d : %d idée(s) jouée(s), code %d" % (k, n, faites, code), flush=True)
    return code


# ─────────────────────────────── LES JUGES ───────────────────────────────

def bh(ps, risque):
    """Benjamini-Hochberg : rend la liste des acceptées.
    ① RÔLE — Une part `risque` au plus de fausses parmi les acceptées, en moyenne ② les juges, l'épreuve ③ `ps` : un p par stratégie de la
    liste FIXÉE d'avance ; `risque` ④ — ⑤ une liste de booléens [rend: 1] ⑥ le plus grand rang i dont p(i) ≤ risque × i ÷ m ; tous ceux d'avant
    passent ⑦ fractions ⑧ A-1717 ; Benjamini et Hochberg (1995) ⑨ la promesse suppose des stratégies sans lien, ou un lien positif ⑩ — ⑪ rend. [sort: non]"""
    o = sorted(range(len(ps)), key=lambda i: ps[i])
    fin = max([r + 1 for r, i in enumerate(o) if ps[i] <= risque * (r + 1) / len(ps)] or [0])
    pris = set(o[:fin])
    return [i in pris for i in range(len(ps))]


class Regles:
    """Les seuils de la loi et les formules du dépôt, pour les juges.
    ① RÔLE — Un juge ne recopie ni un seuil ni une formule (R-708) ② `comparer`, `calibrer`, l'épreuve ③ `racine` ④ celles du banc ⑤ l'objet [rend: 1]
    ⑥ charger, lire ⑦ fractions ⑧ — ⑨ — ⑩ lit ⑪ rend ou lève. [sort: non]"""

    def __init__(self, racine):
        """Charge. ① construire ② la classe ③ `racine` ④ — ⑤ — [rend: rien] ⑥ voir la classe ⑦ — ⑧ — ⑨ — ⑩ lit ⑪ rend ou lève. [sort: non]"""
        self.M = B._charger(racine)
        self.S = B.lire_les_seuils_du_banc(racine, self.M)
        self.largeur = self.M["C2"].largeur_du_filtre_large(racine)[0]
        self.pbo = self.S["pbo"]["attente"]
        self.has = self.M["J"].seuil_de_la_loi(self.S["table_loi"], "seuil_du_hasard", 1)[0]

    def p_du_gain(self, v, T, n_essais, suffixe="30"):
        """1 − Sharpe dégonflé d'une version. ① le contrôle 1, pour n'importe quel N ② les juges ③ `v` : version ; `T` : séances ; `n_essais` : N ; `suffixe` : « 30 » ou « 30e » (euros) ④ —
        ⑤ une probabilité, 1 si incalculable [rend: 1] ⑥ MODULE_SHARPE_DEGONFLE, V = 1 ÷ (T − 1) ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        SD = self.M["SD"]
        if v["sharpe" + suffixe] is None:
            return 1.0
        try:
            return 1.0 - SD.sharpe_degonfle(v["sharpe" + suffixe], n_essais, SD.variance_des_sharpe_du_hasard(T), T,
                                            v["asym" + suffixe], v["aplat" + suffixe])["probabilite"]
        except (ValueError, ArithmeticError):
            return 1.0


def n_actuel(e):
    """N du juge actuel : les groupes de TOUTES les versions essayées (A-1239). ① N ② JUGES ③ `e` ④ — ⑤ un entier [rend: 1] ⑥ compter ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return len(set(e["groupe"]))


def n_versions_envoyees(e):
    """N de l'expert 3 : les versions envoyées à l'examen. ① N ② JUGES ③ `e` ④ — ⑤ un entier [rend: 1] ⑥ compter ⑦ — ⑧ l'examen se fait sur des années neuves ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return max(1, len(e["envoyees"]))


def n_groupes_envoyes(e):
    """N de l'expert 3, compté en groupes : ceux qui ont une version envoyée. ① N ② JUGES ③ `e` ④ — ⑤ un entier [rend: 1] ⑥ compter ⑦ — ⑧ seize versions presque pareilles ne sont pas seize essais ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return max(1, len({e["groupe"][i] for i in e["envoyees"]}))


def examen_de_la_grille(R, e, n_essais):
    """Passe une idée à la grille du juge actuel, avec le N choisi ; rend son meilleur résultat au contrôle 2.
    ① RÔLE — Les juges actuel, N corrigé et Benjamini-Hochberg ne diffèrent que par N et par la décision finale ② JUGES ③ `R` : Regles ; `e` : une
    idée ; `n_essais` : fonction de l'idée ④ — ⑤ None si rien n'est envoyé, sinon {version, p, k, passees} ; p = k × p du contrôle 2 (1 si une autre porte
    bloque) [rend: 1] ⑥ PBO ; puis par version envoyée : contrôle 1, types, Kelly ; la plus petite p du contrôle 2 ⑦ — ⑧ « p du contrôle 2 < 0,05 ÷ k »
    est « k × p < 0,05 » ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    if not e["envoyees"] or not e["groupe"] or e["groupe"][0] is None:
        return None
    bons = []
    if e["pbo"] is not None and e["pbo"] <= R.pbo:
        n = n_essais(e)
        for i in e["envoyees"]:
            v = e["V"][i]
            if (v["types30"] and v["kelly"] is not None and v["kelly"] >= R.S["kelly_min"] and v["p_meteo30"] is not None
                    and R.p_du_gain(v, e["T30"], n) < R.S["dsr_risque"]):
                bons.append((v["p_meteo30"], i))
    if not bons:
        return {"version": e["envoyees"][0], "p": 1.0, "k": e["k"], "passees": []}
    return {"version": min(bons)[1], "p": min(1.0, e["k"] * min(bons)[0]), "k": e["k"], "passees": bons}


def la_zone(e, tri, c=""):
    """Les versions qui marchent au réglage : gain > 0 et p70 < tri. ① la liste avant l'examen ② les deux choix ③ `e` ; `tri` ; `c` : « c » pour le compte à 5 places, vide pour le compte actuel ④ — ⑤ des rangs [rend: 1] ⑥ filtrer ⑦ — ⑧ barre
    fixe : elle ne dépend pas du nombre de réglages essayés ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return [i for i, v in enumerate(e["V"]) if v["gain70" + c] > 0 and v["p70" + c] is not None and v["p70" + c] < tri]


def la_meilleure(e, tri, c=""):
    """La version de plus petit p70. ① choix fait au réglage ② `une_version` ③ ceux de `la_zone` ④ — ⑤ un rang, ou None si elle n'est pas dans la zone [rend: 1] ⑥ la championne ⑦ — ⑧ expert 1, point 2 ⑨ flattée :
    c'est la plus chanceuse du réglage ⑩ — ⑪ rend. [sort: non]"""
    i = e["championne_c" if c else "championne"]
    return i if i in la_zone(e, tri, c) else None


def le_milieu(e, tri, c=""):
    """La version au milieu de la zone qui marche.
    ① choix fait au réglage ② `une_version` ③ ceux de `la_zone` ④ — ⑤ un rang ou None [rend: 1] ⑥ deux versions sont voisines si UN seul réglage les sépare ; on prend celle qui a le plus de voisines dans la zone, et, à
    égalité, celle dont le p70 est au milieu ⑦ — ⑧ experts 3 et 4 : prendre le milieu, jamais le premier ⑨ choix technique ⑩ — ⑪ rend. [sort: non]"""
    z = la_zone(e, tri, c)
    if not z:
        return None
    reg = e["reglages"]
    n = {i: sum(sum(a != b for a, b in zip(reg[i], reg[j])) == 1 for j in z) for i in z}
    haut = sorted((i for i in z if n[i] == max(n.values())), key=lambda i: (e["V"][i]["p70" + c], i))
    return haut[len(haut) // 2]


def une_version(choix, tri=0.10, controle_1="blocs", compte="", grille=False):
    """Fabrique l'examen d'une SEULE version par stratégie.
    ① RÔLE — Les juges de l'expert 1 (RAPPORT_EXPERT_1_JUGE.md, 9 points) et du contradicteur (expert 4, points 1 et 2) ② JUGES ③ `choix` : `la_meilleure` ou `le_milieu` ; `tri` : p70 au plus pour être sur la liste ;
    `controle_1` : « blocs » (p « gain > 0 » par blocs, le calcul A du dépôt), « sharpe » (Sharpe dégonflé à N = 1, sur le rendement de l'argent placé) ou « euros » (le même sur les euros du jour) ; `compte` : « c » pour le
    compte à 5 places, vide pour le compte actuel ; `grille` : exiger aussi types de marché et Kelly ④ « sharpe » et `grille` n'existent que pour le compte actuel ⑤ une fonction (R, e) → None si la stratégie n'est pas
    sur la liste, sinon {version, p, k, passees, gagne} [rend: 1] ⑥ p = le plus grand des deux contrôles ; 1 si la grille bloque ⑦ — ⑧ une seule version part : N = 1 est alors juste ; la liste ne dépend que du réglage,
    elle peut donc s'écrire avant l'examen ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    if compte and (controle_1 == "sharpe" or grille):
        raise ValueError("« sharpe » et « grille » ne sont pas mesurés sur le compte à places")
    suffixe = compte and "30c" or ("30e" if controle_1 == "euros" else "30")

    def examen(R, e):
        """L'examen. ① voir `une_version` ② `juger` ③ `R`, `e` ④ — ⑤ voir `une_version` [rend: 1] ⑥ voir `une_version` ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        i = choix(e, tri, compte)
        if i is None:
            return None
        v = e["V"][i]
        p1 = v["p_gain30" + compte] if controle_1 == "blocs" else R.p_du_gain(v, e["T30"], 1, suffixe)
        p = max(1.0 if x is None else x for x in (p1, v["p_meteo30" + compte]))
        if grille and not (v["types30"] and v["kelly"] is not None and v["kelly"] >= R.S["kelly_min"]):
            p = 1.0
        return {"version": i, "p": p, "k": 1, "passees": [(p, i)], "gagne": v["gain30" + compte] > 0}
    return examen


examen_simple = une_version(la_meilleure)


def seule(R, liste):
    """Chaque idée jugée seule, comme au banc. ① décision ② JUGES ③ `R` ; `liste` : les examens ④ — ⑤ une liste d'états [rend: 1] ⑥ p < seuil de la loi ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return ["validée" if x["p"] < R.has else "rejetée" for x in liste]


def l_une_apres_l_autre(R, liste):
    """Le k de la loi, qui grandit avec les stratégies déjà jugées (A-1082). ① décision ② JUGES ③ ceux de `seule` ④ — ⑤ une liste d'états [rend: 1] ⑥ p × (k + déjà) ÷ k ⑦ — ⑧ A-1717 : les
    dernières sont désavantagées ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return ["validée" if x["p"] < 1.0 and x["p"] / x["k"] * (x["k"] + i) < R.has else "rejetée" for i, x in enumerate(liste)]


def bh10(R, liste):
    """Benjamini-Hochberg à 10 % sur la liste fixée. ① décision ② JUGES ③ ceux de `seule` ④ — ⑤ une liste d'états [rend: 1] ⑥ `bh` ⑦ — ⑧ A-1717 ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return ["validée" if x else "rejetée" for x in bh([x["p"] for x in liste], 0.10)]


def bh10_plafond(R, liste):
    """Benjamini-Hochberg à 10 %, jamais au-dessus de 5 % pour une stratégie. ① décision ② JUGES ③ ceux de `seule` ④ — ⑤ une liste d'états [rend: 1] ⑥ `bh`, et p < 0,05 ⑦ — ⑧ expert 1, points 7 et 8 : seule sur sa liste, une
    stratégie passerait à 10 % ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    return ["validée" if a == "validée" and x["p"] < 0.05 else "rejetée" for a, x in zip(bh10(R, liste), liste)]


def trois_classes(R, liste):
    """Validée ; à suivre si elle gagne à l'examen sans preuve ; sinon rejetée. ① décision ② JUGES ③ ceux de `seule`, avec « gagne » ④ — ⑤ une liste d'états [rend: 1] ⑥ `bh10_plafond`, puis le signe du gain ⑦ — ⑧ expert 1, « trois classes » ⑨ « à suivre »
    contient aussi des nulles ⑩ — ⑪ rend. [sort: non]"""
    return ["validée" if a == "validée" else "à suivre" if x["gagne"] else "rejetée" for a, x in zip(bh10_plafond(R, liste), liste)]


# LA TABLE DES JUGES : nom → (examen d'une idée, décision sur la liste envoyée). Ajouter un juge = ajouter une ligne.
JUGES = collections.OrderedDict([
    ("ACTUEL, chaque idée seule (banc)", (lambda R, e: examen_de_la_grille(R, e, n_actuel), seule)),
    ("ACTUEL, l'une après l'autre (loi)", (lambda R, e: examen_de_la_grille(R, e, n_actuel), l_une_apres_l_autre)),
    ("N = versions envoyées", (lambda R, e: examen_de_la_grille(R, e, n_versions_envoyees), l_une_apres_l_autre)),
    ("N = groupes envoyés", (lambda R, e: examen_de_la_grille(R, e, n_groupes_envoyes), l_une_apres_l_autre)),
    ("BH 10 %, N actuel", (lambda R, e: examen_de_la_grille(R, e, n_actuel), bh10)),
    ("BH 10 % et N = versions envoyées", (lambda R, e: examen_de_la_grille(R, e, n_versions_envoyees), bh10)),
    ("BH 10 % et N = groupes envoyés", (lambda R, e: examen_de_la_grille(R, e, n_groupes_envoyes), bh10)),
    ("EXPERT 1, compte à 5 places", (une_version(la_meilleure, compte="c"), trois_classes)),
    ("EXPERT 1, compte actuel", (une_version(la_meilleure), trois_classes)),
    ("EXPERT 1, 5 places, au milieu", (une_version(le_milieu, compte="c"), trois_classes)),
    ("EXPERT 4, meilleure, Sharpe N = 1", (une_version(la_meilleure, controle_1="sharpe"), bh10)),
    ("EXPERT 4, milieu, Sharpe N = 1", (une_version(le_milieu, controle_1="sharpe"), bh10)),
    ("EXPERT 4, milieu, Sharpe en euros", (une_version(le_milieu, controle_1="euros"), bh10)),
    ("EXPERT 4, milieu, avec types et Kelly", (une_version(le_milieu, controle_1="sharpe", grille=True), bh10)),
])


def verite(idees):
    """Rend le gain moyen VRAI d'une opération, par genre de version, et le pose sur chaque version.
    ① RÔLE — Savoir ce qui est bon ② `comparer`, l'épreuve ③ `idees` préparées ④ — ⑤ rien ; chaque idée reçoit « vrai » [rend: rien] ⑥ moyenne des
    gains ÷ opérations, réglage et examen réunis, sur toutes les idées de même banc, dérive, talent, réglages (et « quand jouer » au B2) ⑦ euros par opération ⑧ une idée seule dirait sa chance, pas son
    talent ⑨ au B2, l'univers de la famille n'entre pas dans le genre ⑩ modifie `idees` ⑪ rend. [sort: non]"""
    s = collections.defaultdict(lambda: [0.0, 0])

    def genre(e, i):
        """Clé du genre. ① clé ② `verite` ③ l'idée, le rang ④ — ⑤ un tuple [rend: 1] ⑥ réglages sans le numéro de famille ⑦ — ⑧ — ⑨ — ⑩ — ⑪ rend. [sort: non]"""
        r = e["reglages"][i]
        return (e["banc"], e["case"], e["derive"], e["niveau"], e["talent"], tuple(r[-4:]), e["quand"][r[0]] if e["quand"] else None)
    for e in idees:
        for i, v in enumerate(e["V"]):
            c = s[genre(e, i)]
            c[0] += v["gain70"] + v["gain30"]
            c[1] += v["n70"] + v["n30"]
    for e in idees:
        e["vrai"] = [s[genre(e, i)][0] / max(1, s[genre(e, i)][1]) for i in range(e["N"])]


def preparer(idees):
    """Pose « V », les versions en dictionnaires. ① lisibilité ② `comparer`, `calibrer` ③ `idees` lues ④ — ⑤ la même liste [rend: 1] ⑥ zip avec CHAMPS ⑦ — ⑧ — ⑨ — ⑩ modifie ⑪ rend. [sort: non]"""
    for e in idees:
        e["V"] = [dict(zip(CHAMPS, v)) for v in e["versions"]]
    return idees


def juger(R, nom, idees):
    """Fait juger une liste d'idées par un juge de la table.
    ① RÔLE — L'unique porte des juges ② `comparer`, `calibrer`, l'épreuve ③ `R`, `nom`, `idees` ④ nom de JUGES ⑤ une liste de (état, version) ; « non envoyée » si rien ne part à l'examen
    [rend: 1] ⑥ examens (gardés sur l'idée), puis la décision sur les seules envoyées ⑦ — ⑧ la liste de Benjamini-Hochberg est celle des envoyées ⑨ — ⑩ mémoire ⑪ rend. [sort: non]"""
    ex, dec = JUGES[nom]
    lus = []
    for e in idees:
        m = e.setdefault("_examens", {})
        if nom not in m:
            m[nom] = ex(R, e)
        lus.append(m[nom])
    etats = iter(dec(R, [x for x in lus if x]))
    return [("non envoyée", None) if x is None else (next(etats), x["version"]) for x in lus]


def juger_un_groupe(R, membres, marche):
    """Juge ENSEMBLE les championnes d'un même monde, une seule fois (proposition de l'expert 3).
    ① RÔLE — L'unité jugée est le groupe ② `comparer`, l'épreuve ③ `R` ; `membres` : idées du B1 d'un monde, avec leurs séries ; `marche` : {indice, types} de l'examen ④ au moins une ⑤ DEUX
    valeurs : p « gain > 0 », p « mieux que le hasard » [rend: 2] ⑥ chaque membre pesé par 1 ÷ son écart-type au RÉGLAGE ; gains additionnés ; Sharpe dégonflé à N = 1 ; `noter_a_meteo_egale` sur gains et
    euros investis additionnés, l'historique de chaque type de marché rendu par sa moyenne (la note ne lit que les cumuls) ⑦ — ⑧ la note est additive dans les gains et les
    investis ⑨ les séries sont écrites sur deux octets : p à quelques millièmes près ⑩ — ⑪ rend. [sort: non]"""
    import numpy as np
    paquets = [e.setdefault("_s", None) or e.__setitem__("_s", deballer(e["series"])) or e["_s"] for e in membres]
    poids = [1.0 / (MISE * e["V"][e["championne"]]["ecart70e"]) for e in membres]
    tot = sum(poids)
    poids = [x / tot for x in poids]
    net, brut, inv = (sum(w * s[c].astype(float) * 1000.0 for w, s in zip(poids, paquets)) for c in ("jour30", "brut30", "investi30"))
    try:
        m = R.M["SD"].moments_des_rendements((net / MISE).tolist())
        p1 = 1.0 - R.M["SD"].sharpe_degonfle(m["sharpe"], 1, None, m["n_observations"], m["asymetrie"], m["aplatissement"])["probabilite"]
    except ValueError:
        p1 = 1.0
    ty, e0 = [], []
    for j, (y, n, _) in enumerate(paquets[0]["passe"]):
        moy = sum(w * s["passe"][j][2] for w, s in zip(poids, paquets)) / max(n, 1)
        ty += [int(y)] * int(n)
        e0 += [moy] * int(n)
    h = len(ty)
    p2 = R.M["J"].noter_a_meteo_egale(np.concatenate([np.zeros(h), brut]), np.concatenate([e0, inv]), np.concatenate([np.zeros(h), marche["indice"].astype(float)]),
                                      np.concatenate([np.array(ty, int), marche["types"].astype(int)]), np.arange(h + len(brut)) >= h)[1]
    return p1, 1.0 if p2 is None else p2


def lire(chemins):
    """Lit des sorties du mode long. ① RÔLE — Réunir les tranches ② `main`, l'épreuve ③ chemins ④ lisibles ⑤ TROIS valeurs : les idées préparées, {monde : marché}, les échecs [rend: 3] ⑥ B.lire_les_idees
    (refuse un doublon), et les lignes MONDE ⑦ — ⑧ R-708 ⑨ — ⑩ lit ⑪ rend ou lève. [sort: non]"""
    idees, echecs = B.lire_les_idees(chemins)
    marches = {}
    for c in chemins:
        with open(c, encoding="utf-8") as f:
            for l in f:
                if l.startswith("MONDE "):
                    d = json.loads(l[6:])
                    marches[d["monde"]] = deballer(d["marche"])
    return preparer(idees), marches, echecs


GAIN_D_UNE_BONNE = 150.0
TAILLES, PARTS = (10, 40, 150), (0.0, 0.10, 0.30, 0.67)
MAUVAISES_DES_LISTES = ("zero", "perdante")


def comparer(R, idees, marches, tirages=200, graine=1, lignes=None):
    """Rend le tableau de comparaison des juges.

    ① RÔLE — Compter, pour chaque juge et chaque cas, les bonnes reconnues et les mauvaises validées.
    ② CONTEXTE D'APPEL — `main --comparer`, l'épreuve. ③ ENTRÉE — `R` ; `idees`, `marches` de `lire` ; `tirages` : listes tirées par cas ; `graine` ; `lignes` : une liste à remplir, une
      ligne par cas et par juge (le tableau complet), ou None.
    ④ CONDITIONS D'ENTRÉE — Au moins une idée. ⑤ SORTIE — le texte. [rend: 1]
    ⑥ TRAITEMENT — ① la qualité des idées fabriquées, par niveau, et le juge actuel, chaque idée seule · ② des listes tirées au sort : 10, 40 ou 150 stratégies ; 0, 10, 30 ou 67 % de bonnes ; talent faible, moyen ou
      fort ; mauvaises à gain vrai nul, ou un peu perdantes ; « séparées » (une par monde) ou « qui se ressemblent » (jumelles du même monde ensemble). Le texte montre le talent moyen et les mauvaises à zéro ; le PIRE cas de
      chaque juge est cherché dans tous · ③ le groupe, monde par monde, contre les mêmes idées jugées une à une.
      MAUVAISE validée : une idée sans talent. « Gain nul » : une idée de talent dont la version validée ne gagne rien en moyenne.
    ⑦ UNITÉ — Nombres moyens par liste ; euros par opération. ⑧ POURQUOI — Demandes du Chat du 02-01-2027 ; A-1717.
    ⑨ CE QUI CLOCHE — S'il y a moins de mondes que de stratégies à tirer, une liste « séparée » prend plusieurs idées d'un monde : c'est écrit dans le tableau. Une même idée revient dans plusieurs listes : la précision est celle
      du nombre d'idées, pas du nombre de tirages. ⑩ EFFET — Remplit `lignes`. ⑪ TERMINAISON — Bornée. [sort: non]
    """
    verite(idees)
    rng, out = random.Random(graine), []
    par = collections.defaultdict(list)
    for e in idees:
        # une VRAIE bonne gagne après frais : au moins la moitié de ses versions gagnent plus de 150 € par opération (critère de l'expert 1)
        if e["niveau"] in MAUVAISES or sum(x > GAIN_D_UNE_BONNE for x in e["vrai"]) * 2 >= e["N"]:
            par[e["niveau"]].append(e)
    mondes = len({e["monde"] for e in idees})
    out.append("COMPARER LES JUGES — %d idées fabriquées, %d mondes ; simulation uniquement" % (len(idees), mondes))
    out.append("\n1. LES IDÉES FABRIQUÉES (version championne : plus petit p70) et le juge ACTUEL, chaque idée seule")
    premier = next(iter(JUGES))
    for banc in ("B1", "B2"):
        for niv in NIVEAUX:
            L = [e for e in idees if e["niveau"] == niv and e["banc"] == banc]
            if not L:
                continue
            sh = sorted((e["V"][e["championne"]]["sharpe30e"] or 0.0) * math.sqrt(252) for e in L)
            val = sum(a == "validée" for a, _ in juger(R, premier, L))
            out.append("  %s %-8s %4d idées · gain vrai %+5.0f € par opération · Sharpe par an à l'examen, milieu %+.2f · vraies bonnes %4d · envoyées %4d · validées %4d (%.0f %%)" % (
                banc, niv, len(L), sum(e["vrai"][e["championne"]] for e in L) / len(L), sh[len(sh) // 2], 0 if niv in MAUVAISES else sum(e["banc"] == banc for e in par[niv]), sum(bool(e["envoyees"]) for e in L), val, 100.0 * val / len(L)))

    def tirer(niveau, combien, semblables):
        """Tire des idées. ① tirer ② `comparer` ③ niveau, nombre, jumelles ensemble ④ — ⑤ une liste [rend: 1] ⑥ mondes mélangés ; une idée par monde, ou les deux jumelles ; un second tour si les mondes manquent ⑦ — ⑧ — ⑨ — ⑩ avance le hasard ⑪ rend. [sort: non]"""
        g = collections.defaultdict(list)
        for e in par[niveau]:
            if not semblables or e["copie"] < 2:
                g[e["monde"]].append(e)
        pris, cles = [], sorted(g)
        for c in cles:
            rng.shuffle(g[c])
        while len(pris) < combien and any(g.values()):
            rng.shuffle(cles)
            for c in cles:
                pris += g[c][:2] if semblables else g[c][:1]
                g[c] = g[c][2:] if semblables else g[c][1:]
                if len(pris) >= combien:
                    break
        return pris[:combien]
    out.append("\n2. DES LISTES DE STRATÉGIES, moyennes sur %d tirages%s ; talent moyen, mauvaises à gain vrai nul" % (
        tirages, "" if mondes >= max(TAILLES) else " (ATTENTION : %d mondes seulement, des stratégies « séparées » partagent un marché)" % mondes))
    pire = {j: (0.0, 0.0, "", "") for j in JUGES}
    for semblables in (False, True):
        for taille in TAILLES:
            for part in PARTS:
                nb = int(round(taille * part))
                for force in (BONNES if nb else ("—",)):
                    for mauvaise in MAUVAISES_DES_LISTES:
                        compte = {j: [0.0] * 8 for j in JUGES}
                        for _ in range(tirages):
                            liste = (tirer(force, nb, semblables) if nb else []) + tirer(mauvaise, taille - nb, semblables)
                            rng.shuffle(liste)
                            for j in JUGES:
                                b = f = l = sb = sm = env = 0
                                for e, (etat, i) in zip(liste, juger(R, j, liste)):
                                    bonne, env = e["niveau"] in BONNES, env + (i is not None)
                                    if etat == "validée":
                                        if not bonne:
                                            f += 1
                                        elif e["vrai"][i] > 0:
                                            b += 1
                                        else:
                                            l += 1
                                    elif etat == "à suivre":
                                        sb, sm = sb + bonne, sm + (not bonne)
                                for x, v in enumerate((b, f, l, f > 0, f / max(1, b + f + l), sb, sm, env)):
                                    compte[j][x] += v / tirages
                        cas = "%s, %d stratégies, %d bonnes (%s), mauvaises « %s »" % ("qui se ressemblent" if semblables else "séparées", taille, nb, force, mauvaise)
                        montre = force in ("—", "moyenne") and mauvaise == "zero"
                        if montre:
                            out.append("\n  " + cas)
                        for j, (b, f, l, une, fausses, sb, sm, env) in compte.items():
                            if fausses > pire[j][0]:
                                pire[j] = (fausses, une, cas, j)
                            if lignes is not None:
                                lignes.append([j, int(semblables), taille, nb, force, mauvaise] + [round(x, 4) for x in compte[j]])
                            if montre:
                                out.append("    %-38s bonnes %5.1f/%d · mauvaises %5.2f/%d · au moins une mauvaise %3.0f %% · part de mauvaises %4.1f %%%s%s" % (
                                    j, b, nb, f, taille - nb, 100 * une, 100 * fausses, " · gain nul %.2f" % l if l else "", " · à suivre : %.1f bonnes, %.1f mauvaises" % (sb, sm) if sb + sm else ""))
    out.append("\n  LE PIRE CAS DE CHAQUE JUGE, tous talents et toutes mauvaises compris (part moyenne de mauvaises parmi les validées)")
    for j, (fausses, une, cas, _) in pire.items():
        out.append("    %-38s %5.1f %% (au moins une : %3.0f %%) — %s" % (j, 100 * fausses, 100 * une, cas or "aucune mauvaise validée"))
    out.append("\n3. LE GROUPE JUGÉ UNE FOIS, monde par monde (banc B1 ; championnes dont le gain au réglage est positif et p70 < 0,10)")
    dans = collections.defaultdict(list)
    for e in idees:
        if e["banc"] == "B1" and e["series"] and e["monde"] in marches and examen_simple(R, e) and deballer(e["series"]).get("brut30") is not None:
            dans[e["monde"]].append(e)
    for titre, niv in (("aucune bonne", MAUVAISES), ("faibles et mauvaises", MAUVAISES + ("faible",)), ("faibles seules", ("faible",)),
                       ("moyennes seules", ("moyenne",)), ("fortes seules", ("forte",)), ("tout le monde", NIVEAUX)):
        n = oui = une = taille = perd = 0
        for w, L in sorted(dans.items()):
            g = [e for e in L if e["niveau"] in niv]
            if not g:
                continue
            n, taille = n + 1, taille + len(g)
            ok = max(juger_un_groupe(R, g, marches[w])) < 0.05
            oui += ok
            perd += ok and sum(e["vrai"][e["championne"]] for e in g) <= 0
            une += any(a == "validée" for a, _ in juger(R, "ACTUEL, l'une après l'autre (loi)", g))
        out.append("  %-22s %3d groupes de %.1f en moyenne · groupe accepté %3.0f %% (dont gain vrai ≤ 0 : %d) · le juge actuel en valide au moins une %3.0f %%" % (
            titre, n, taille / max(1, n), 100.0 * oui / max(1, n), perd, 100.0 * une / max(1, n)))
    return "\n".join(out)


def differences(a, b, ou=""):
    """Rend les endroits où deux rendus du banc diffèrent, et le plus grand écart toléré.
    ① RÔLE — Comparer deux machines ② `calibrer`, l'épreuve ③ `a`, `b` ; `ou` : le chemin ④ — ⑤ DEUX valeurs : une liste de textes, l'écart relatif toléré le plus grand [rend: 2] ⑥ égalité stricte des textes, états, listes,
    comptes ; un nombre à virgule peut différer de TOLERANCE en relatif ⑦ — ⑧ MESURÉ le 02-01-2027 : le banc SEUL, sans ce programme, rend ici des sommes qui diffèrent de celles de GitHub au quinzième chiffre (processeur, et
    `sum` changé en Python 3.12) ⑨ — ⑩ — ⑪ rend. [sort: non]"""
    if isinstance(a, float) and isinstance(b, float):
        e = abs(a - b) / max(abs(a), abs(b), 1e-300)
        return ([] if e <= TOLERANCE else ["%s : %r contre %r" % (ou, a, b)]), (e if e <= TOLERANCE else 0.0)
    if isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b):
        paires = [(a[k], b[k], "%s/%s" % (ou, k)) for k in sorted(a)]
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        paires = [(x, y, "%s/%d" % (ou, i)) for i, (x, y) in enumerate(zip(a, b))]
    else:
        return ([] if a == b and type(a) is type(b) else ["%s : %r contre %r" % (ou, str(a)[:60], str(b)[:60])]), 0.0
    lus = [differences(*p) for p in paires]
    return [t for l, _ in lus for t in l], max([e for _, e in lus] or [0.0])


TOLERANCE = 1e-9


def calibrer(racine, chemins, graines):
    """Rejoue des idées du banc et confronte tout aux résultats connus.

    ① RÔLE — Prouver que ce programme mesure la même chose que le banc, avant de croire ses chiffres.
    ② CONTEXTE D'APPEL — `main --calibrer`. ③ ENTRÉE — `racine` ; `chemins` : des sorties du banc (lignes « IDEE ») ; `graines` : celles à rejouer.
    ④ CONDITIONS D'ENTRÉE — Sorties du même programme de banc. ⑤ SORTIE — 0 si tout est égal, 1 sinon. [rend: 1]
    ⑥ TRAITEMENT — pour chaque idée : ① le rendu du banc joué ICI (observé, avec les mémoires) égale le rendu connu, champ par champ (`differences`), sauf les durées · ② les versions envoyées, k et N de l'enregistrement
      égalent ceux du banc · ③ le juge « ACTUEL, seule » valide l'idée si et seulement si B.decider valide, et sur les mêmes versions · ④ rejouée comme une idée nouvelle (sans les
      colonnes du banc), elle donne le même enregistrement.
    ⑦ UNITÉ — — ⑧ POURQUOI — Demande du Chat : « s'il ne les redonne pas, arrête-toi et dis pourquoi ». ⑨ CE QUI CLOCHE — Ne voit que les idées rejouées. ⑩ EFFET — Écrit. ⑪ TERMINAISON — Bornée. [sort: non]
    """
    R = Regles(racine)
    connues, _ = B.lire_les_idees(chemins)
    faux = faites = 0
    with Remplacer(memoires(R.M)):
        for c in [c for c in connues if c["graine"] in graines]:
            t0 = time.time()
            d = {"monde": -1, "graine_du_monde": c["graine"], "graine": c["graine"], "graine_de_jeu": c["graine"], "jumelle": False, "banc": c.get("banc", "B1"),
                 "derive": c["derive"], "niveau": "banc", "copie": 0, "talent": c["talent"], "case": c["case"]}
            L = str(R.largeur)
            rec, r, _ = jouer_et_mesurer(racine, R.M, R.S, d, L, colonnes=B.COLONNES_DU_FILTRE_LARGE)
            r = json.loads(json.dumps(r))
            ecarts, tolere = differences(r, {k: v for k, v in c.items() if k not in ("duree_s", "pbo_seuils", "_sortie")})
            ecarts = ecarts[:5]
            t1 = time.time()
            rec2 = jouer_et_mesurer(racine, R.M, R.S, d, L)[0]
            t2 = time.time()
            if rec2 != rec:
                ecarts.append("sans les colonnes du banc, l'enregistrement change : %s" % [k for k in rec if rec[k] != rec2[k]])
            e = preparer([json.loads(json.dumps(rec))])[0]
            col = c["par_largeur"][L]
            ns = {j["n_a1239"] for j in col["juge"].values()}
            if (e["envoyees"], e["k"]) != (col["envoyees"], col["k"]) or (ns and ns != {n_actuel(e)}):
                ecarts.append("envoyées, k ou N")
            nom = next(iter(JUGES))
            x = JUGES[nom][0](R, e)
            miennes = sorted(i for p, i in (x["passees"] if x else ()) if e["k"] * p < R.has)
            siennes = B.decider(c, None, L, B.CALCUL_EN_VIGUEUR, R.pbo)
            if miennes != siennes or (juger(R, nom, [e])[0][0] == "validée") != bool(siennes):
                ecarts.append("versions validées : %r contre %r" % (miennes, siennes))
            faites += 1
            faux += bool(ecarts)
            print("%s graine %d %s talent %g : %d versions, validées %r ; écart de calcul toléré %.0e ; %.0f s comme au banc (%.0f s ce jour-là), %.0f s comme idée nouvelle%s" % (
                "ROUGE" if ecarts else "VERT ", c["graine"], d["banc"], c["talent"], len(c["versions"]), siennes, tolere, t1 - t0, c["duree_s"], t2 - t1, "".join("\n      · " + x for x in ecarts)), flush=True)
    print("CALIBRAGE : %d idée(s) rejouée(s), %d écart(s)" % (faites, faux))
    return 1 if faux or faites != len(graines) else 0


def main(argv):
    """Aiguille vers un des trois modes.
    ① RÔLE — Point d'entrée ② la ligne de commande ③ `argv` : voir ② de l'en-tête ④ — ⑤ le code de sortie [rend: 1] ⑥ lire, appeler ⑦ — ⑧ — ⑨ — ⑩ écrit ⑪ rend. [sort: non]"""
    usage = "usage : <racine> --tranche <k> <n> --idees=<multiple de 18> | <racine> --comparer SORTIE… [--tirages=200] [--csv=<fichier>] | <racine> --calibrer SORTIE_DU_BANC… --graines=g1,g2"
    try:
        racine, mode, reste = argv[0], argv[1], argv[2:]
        if mode == "--mesurer-les-neutres" and not reste:
            mesurer_les_neutres(racine)
            return 0
        opts = dict(a[2:].split("=", 1) for a in reste if a.startswith("--"))
        pos = [a for a in reste if not a.startswith("--")]
        if mode == "--tranche" and len(pos) == 2 and set(opts) == {"idees"}:
            k, n, m = int(pos[0]), int(pos[1]), int(opts["idees"])
            if 0 <= k < n and m > 0 and m % IDEES_PAR_MONDE == 0:
                return jouer_une_tranche(racine, k, n, m)
        elif mode == "--calibrer" and pos and set(opts) == {"graines"}:
            return calibrer(racine, pos, [int(g) for g in opts["graines"].split(",")])
        elif mode == "--comparer" and pos and not set(opts) - {"tirages", "csv"}:
            refus = B.tranches_qui_manquent(pos)
            if refus:
                print("COMPARAISON REFUSÉE — aucun tableau :\n  · " + "\n  · ".join(refus))
                return 1
            idees, marches, echecs = lire(pos)
            if not idees:
                print("aucune idée lue")
                return 1
            lignes = []
            print(comparer(Regles(racine), idees, marches, int(opts.get("tirages", 200)), lignes=lignes))
            if "csv" in opts:
                with open(opts["csv"], "w", encoding="utf-8") as f:
                    f.write("\n".join(";".join(map(str, l)) for l in [["juge", "se_ressemblent", "strategies", "bonnes", "talent", "mauvaises", "bonnes_validees", "mauvaises_validees", "gain_nul_valides",
                                                                       "au_moins_une_mauvaise", "part_de_mauvaises", "bonnes_a_suivre", "mauvaises_a_suivre", "envoyees"]] + lignes) + "\n")
            print("\nÉchecs relevés dans les sorties : %d" % echecs)
            return 1 if echecs else 0
    except (IndexError, ValueError) as x:
        print("%s : %s" % (type(x).__name__, x))
    print(usage)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
