#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DE L'ÉCLATEMENT DES GROUPES D'ONC (lot ONC-ECLATE, Mer 09-12-2026). Simulation uniquement : on mesure des
gains passés ou fictifs, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Le contrôle 1 du juge (Sharpe dégonflé de Bailey et López de Prado, 2014) compte N ESSAIS
INDÉPENDANTS : N = le nombre de groupes de versions semblables. Défaut ONC-2 (RELU de Cowork du 09-12-2026 à 18h55,
NON DÉPLOYABLE) : sur 60 versions INDÉPENDANTES, ONC rendait 2 groupes (il n'essaie jamais K = 1 et coupe le bruit en
deux paquets), et la meilleure de 60 versions de pur hasard passait le Sharpe dégonflé (0,954 avec N = 2, contre 0,485
avec N = 60). Réparation (avis du superviseur R-759 « DE FOND, à une condition : Spearman » ; décision du Chat sous la
délégation de Jean-Luc du 06-12-2026 à 00h19, « je te donne délégation sur les decisions qui seront données par
l'expert » ; la réparation ne peut que rendre le juge PLUS SÉVÈRE) : chaque groupe d'ONC est ÉCLATÉ en composantes
connexes du graphe « corrélation de Spearman significativement positive », z de Fisher = atanh(ρs)·√(T − 3) au-dessus du
quantile 1 − 0,05 ÷ (nombre de paires) de la loi normale ; jamais moins de groupes qu'ONC ; méthode « ONC_ECLATE » dite au
verdict. RÉPARATION R-a (même soir, superviseur R-759 vers 21h, « DE FOND ») : Spearman seul crée des faux liens sur des
séries très creuses (586 à 1 % de jours actifs) ; un lien exige AUSSI un nombre de jours actifs communs que le hasard
(loi hypergéométrique, jours permutés) n'atteint qu'avec une probabilité < risque ÷ nombre de paires ; le risque est lu à
la loi (une seule écriture, R-708). Ces épreuves prouvent les propriétés, sur une VRAIE ligne (C5 réel, R-732) et sur des cas fabriqués, et chaque
sabotage doit les faire rougir.

① RÔLE — Éprouver `_liens_de_spearman`, `chevauchement_minimal`, `liens_significatifs`, `eclater_les_groupes` et `regrouper_en_disant_la_methode` (plafond None, le
  chemin du juge) de programmes/COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py, et la méthode portée jusqu'au contrôle 1.
② CONTEXTE D'APPEL — À la main :
    python3 -B tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py <racine>             E1 à E7 (environ 30 s)
    … <racine> --long        E1 COMPLET en plus : ONC refait sur les 2 450 versions de C5 (environ 3 min, mesuré 163 s)
    … <racine> --saboter     S1 à S9, chacun sur une copie, dans un processus neuf (environ 10 min)
    … <racine> <S1…S9>       un seul sabotage
    … <copie> --cas          usage interne des sabotages
  AUCUNE entrée dans tests/LANCEMENT_DES_EPREUVES.json : la table des épreuves longues ne change que sur décision de
  Jean-Luc (A-1317).
③ ENTRÉE — La racine d'un dépôt : programmes/ (le risque des liens est lu à sa loi), gouvernance/REGISTRE_REGLES.md, donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv,
  le témoin temoins/TEMOIN_GAINS_C5_2450_VERSIONS_70_POURCENT_Mer_09-12-2026_20h01.npz.
④ CONDITIONS D'ENTRÉE — Python 3.9+, numpy.
⑤ SORTIE — Une ligne VERT/ROUGE par cas, puis « VERDICT ». UNE valeur : le code de sortie — 0 tout est vert (avec
  --saboter : chaque sabotage a fait rougir l'épreuve qu'il vise) · 1 un rouge, ou un sabotage resté vert · 2 l'épreuve
  n'a pas pu tourner (donnée manquante, ancre de sabotage introuvable, option inconnue — R-734).
⑥ TRAITEMENT —
  E1 C5 RÉEL (R-732) : le témoin porte les gains des 70 % des 2 450 versions avec opérations de C5E10-OBS-V1 E01 (407
     séances, médiane 91 % de jours à zéro) et les étiquettes d'ONC au plafond 30 ; empreinte du témoin vérifiée ;
     liens de Spearman + éclatement des 12 groupes d'ONC du témoin → 12 groupes, chacun inclus dans un groupe d'ONC.
     Avec --long : `regrouper_en_disant_la_methode` refait tout → 12 groupes, méthode ONC_ECLATE, et les groupes d'ONC
     refaits sont ceux du témoin.
  E2 VERSIONS INDÉPENDANTES CREUSES (9 % de jours actifs, loi de Student à 3 degrés, 407 séances) : 60 et 200
     versions → N ≥ 0,95 × m ; calibrage : ONC brut au plafond 30 en rend moins (sinon l'épreuve ne prouverait rien).
  E3 FAMILLES : 12 × 5 DENSES (corrélation 0,65) → EXACTEMENT les 12 familles ; 12 × 5 CREUSES → N ≥ 12 et aucun groupe
     ne mêle deux familles.
  E4 PLANCHER : (a) 20 tirages variés, N éclaté ≥ N d'ONC au plafond 30 ; (b) un éclatement simulé qui FUSIONNE
     (rend moins de groupes qu'ONC) → le repli Bonferroni joue, la raison dit « plancher violé ».
  E5 MÉTHODE AU VERDICT : le mot est au contrat ; les groupes et la méthode de `regrouper_en_disant_la_methode`
     passent par le mesureur du juge (`JUGER_UNE_FICHE._sharpe_degonfle`) puis la grille (contrôle 1) : le détail porte
     « ONC_ECLATE » et sa raison, le contrôle est décidé (pas INCONNU).
  E6 RÉPARATION R-a (détail au ⑥ de `e6`) : E6.0 M exact contre un calcul en fractions · E6.1 banc nul 400 × 407 à
     1 / 2 / 3 % → 0 faux lien · E6.2 60 et 200 indépendantes à 1 % → N = m · E6.3 12 × 5 creuses ρ 0,65 à 9 % et 3 % →
     exactement 12 · E6.4 C5 réel → 12 (= E1) · E6.5 C5 permuté → 0 faux lien (R-732) · E6.6 liens R-a ⊆ liens de
     Spearman sur tous les bancs · E6.7 risque lu à la loi · E6.8 banc nul DENSE à queues épaisses (Student 2,5
     degrés) → 0 faux lien, Pearson en a (ce qui justifie Spearman depuis R-a).
  E7 LE CAS DE COWORK (ONC-2, RELU f40cb1f72) : la meilleure de 60 versions de pur hasard → contrôle 1 BLOQUE avec les
     groupes du juge (N = 60) ; calibrage : PASSE avec les groupes d'ONC brut (N = 2).
  SABOTAGES (chacun doit faire rougir TOUTES les épreuves nommées) : S1 Spearman remplacé par Pearson → E6.8 (E2@200
  avant R-a) ·
  S2 éclatement retiré → E2 et E7 · S3 plancher retiré → E4b · S4a liens finaux forcés VRAIS → E2 · S4b liens de Spearman
  forcés FAUX → E3 dense et E1 · S5 méthode « ONC » au lieu de « ONC_ECLATE » → E5 · S6 filtre du chevauchement retiré
  → E6.1, E6.2 et E6.5 · S7 M fixé à 1 → E6.1 · S8 ET remplacé par OU → E6.6 · S9 risque au lieu de risque ÷ paires
  dans le seuil du chevauchement → E6.1.
⑦ UNITÉ — Gains : euros (C5) ou fractions par séance (fictifs) ; corrélations sans unité ; probabilités : fractions.
⑧ POURQUOI — R-731 (tout code éprouvé, sabotages), R-732 (une vraie ligne), R-740 (sorties capturées).
⑨ CE QUI CLOCHE — ① Le témoin a été FABRIQUÉ le 09-12-2026 à 20h01 par l'agent du Chat à partir de
  /tmp/mesure_c5_X.npy (superviseur, 02h25) ; sa provenance est écrite dans le témoin, pas refaite ici depuis les
  séries du dépôt (ce serait l'épreuve longue EssaisRessemblance, rouge pour une autre cause, ONC-1). ② Les cas
  fabriqués suivent le générateur du superviseur ; les comptes exacts dépendent du tirage (graines fixes). ③ E1 sans
  --long n'éprouve pas ONC lui-même sur C5 : il part des étiquettes du témoin.
⑩ EFFET — Écrit des copies temporaires (sabotages), effacées à la fin ; n'écrit rien dans la racine.
⑪ TERMINAISON — Rend un code de sortie ; chaque sous-processus de sabotage est borné à 900 s.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

TEMOIN = "temoins/TEMOIN_GAINS_C5_2450_VERSIONS_70_POURCENT_Mer_09-12-2026_20h01.npz"
# empreinte sha256 du fichier témoin, relevée le 09-12-2026 (lot ONC-ECLATE, entre 20h20 et 20h44) sur le fichier écrit à 20h04
EMPREINTE_ATTENDUE = "0c937d0deb6ddddb9b57f2ab0ee9c9ccc09791f4942fe7da359de9f319224af5"
SEUILS = "donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv"
FIC = "COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.py"
ROUGES = []

# LES SABOTAGES : nom → (fichier de programmes/, texte exact, remplacement, préfixe de l'épreuve qui DOIT rougir)
SABOTAGES = {
    # S1 visait E2@200 avant la réparation R-a ; depuis, le chevauchement retire aussi les faux liens de Pearson sur les
    # séries creuses (S1 restait VERT, mesuré le 09-12-2026) : il vise le banc nul DENSE à queues épaisses (E6.8)
    "S1": (FIC, "        rs = np.corrcoef(_rangs_moyens(X))\n", "        rs = np.corrcoef(X)\n", "E6.8"),
    "S2": (FIC, "            eclates = eclater_les_groupes(trouves, liens_significatifs(X[vivantes], risque))\n",
           "            eclates = [list(g) for g in trouves]\n", ("E2@60", "E7 la meilleure")),
    "S3": (FIC, "            if len(eclates) < len(trouves):\n", "            if False:\n", "E4b"),
    "S4a": (FIC, "    liens = base & assez\n", "    liens = np.ones_like(base)\n", "E2@60"),
    "S4b": (FIC, "    liens = z > seuil\n", "    liens = np.zeros_like(z, dtype=bool)\n", "E3 denses"),
    "S5": (FIC, "                methode = METHODE_ECLATE\n", "                methode = METHODE_ONC\n", "E5"),
    # réparation R-a (09-12-2026, superviseur R-759 vers 21h) : chaque sabotage nomme TOUTES les épreuves qui doivent rougir
    "S6": (FIC, "    liens = base & assez\n", "    liens = base\n", ("E6.1", "E6.2", "E6.5")),
    "S7": (FIC, "            table[p, q] = table[q, p] = chevauchement_minimal(int(valeurs[p]), int(valeurs[q]), T, seuil)\n",
           "            table[p, q] = table[q, p] = 1\n", "E6.1"),
    "S8": (FIC, "    liens = base & assez\n", "    liens = base | assez\n", "E6.6"),
    "S9": (FIC, "    seuil = risque / (m * (m - 1) / 2.0)\n", "    seuil = risque\n", "E6.1"),
}


def ok(nom, cond, detail=""):
    """Écrit une ligne VERT ou ROUGE et retient les rouges.
    ① RÔLE — le verdict d'un cas · ② CONTEXTE D'APPEL — chaque épreuve · ③ ENTRÉE — nom, condition, détail ·
    ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — UNE valeur : la condition, en booléen [rend: 1] · ⑥ TRAITEMENT — imprimer ·
    ⑦ UNITÉ — — · ⑧ POURQUOI — sortie capturée (R-740) · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — imprime, modifie ROUGES ·
    ⑪ TERMINAISON — rend. [sort: non]"""
    print("  %s %s%s" % ("VERT " if cond else "ROUGE", nom, ("  — %s" % (detail,))[:300] if detail != "" else ""),
          flush=True)
    if not cond:
        ROUGES.append(nom)
    return bool(cond)


def modules(racine):
    """Importe les modules depuis la racine.
    ① RÔLE — un seul chargement · ② `suite` · ③ la racine · ④ racine/programmes existe · ⑤ UNE valeur : (CE, CT, J, JF)
    [rend: 1] · ⑥ chemin d'import en tête, import · ⑦ — · ⑧ les sabotages tournent dans un processus neuf par copie ·
    ⑨ un module déjà importé d'une autre racine ne se recharge pas (un processus par racine) · ⑩ modifie sys.path ·
    ⑪ rend ou lève ImportError. [sort: non]"""
    p = os.path.join(os.path.abspath(racine), "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as CE
    import CONTRATS_DES_FICHIERS as CT
    import MODULE_JUGEMENT as J
    import JUGER_UNE_FICHE as JF
    return CE, CT, J, JF


def creuses(np, familles, par, T, rho, graine, actif=0.09):
    """Rend des gains FICTIFS creux : `familles` × `par` versions (générateur du superviseur R-759 du 09-12-2026).
    ① RÔLE — données d'épreuve (aucun cours réel) · ② E2, E3, E4 · ③ familles, versions par famille, séances,
    corrélation dans la famille, graine, part de jours actifs · ④ numpy · ⑤ UNE valeur : tableau (familles × par) × T
    [rend: 1] · ⑥ par famille : un facteur commun de Student à 3 degrés et des jours actifs communs tirés à `actif` ;
    chaque version = √ρ × facteur + √(1 − ρ) × bruit de Student, mise à zéro hors des jours actifs, × 0,01 · ⑦ fraction
    par séance · ⑧ gains creux et à queues épaisses comme ceux de C5 (91 % de zéros) · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(graine)
    out = []
    for _f in range(familles):
        c = rng.standard_t(3, T)
        jours = rng.random(T) < actif
        for _j in range(par):
            x = np.sqrt(rho) * c + np.sqrt(1 - rho) * rng.standard_t(3, T)
            out.append(np.where(jours, x, 0.0) * 0.01)
    return np.array(out)


def denses(np, familles, par, T, rho, graine):
    """Rend des gains FICTIFS denses (loi normale), `familles` × `par` versions de corrélation `rho` dans la famille.
    ① RÔLE — données d'épreuve · ② E3, E4 · ③ comme `creuses`, sans jours actifs · ④ numpy · ⑤ UNE valeur : tableau
    [rend: 1] · ⑥ facteur commun normal répété, plus un bruit normal · ⑦ fraction par séance · ⑧ le cas où ONC voit
    juste : l'éclatement ne doit rien casser · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(graine)
    c = np.repeat(rng.standard_normal((familles, T)), par, axis=0)
    return (np.sqrt(rho) * c + np.sqrt(1 - rho) * rng.standard_normal((familles * par, T))) * 0.01


def en_dict(X):
    """Rend (identifiants, {identifiant : liste de gains}) pour `regrouper_en_disant_la_methode`.
    ① RÔLE — adapter · ② les épreuves · ③ tableau m × T · ④ — · ⑤ DEUX valeurs [rend: 2] · ⑥ « v0000 »… ·
    ⑦ — · ⑧ l'appelant réel passe un dictionnaire de listes · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    ids = ["v%04d" % i for i in range(len(X))]
    return ids, {i: X[k].tolist() for k, i in enumerate(ids)}


def famille_de(ids, par):
    """Rend {identifiant : numéro de famille} pour des versions rangées par familles de `par`.
    ① RÔLE — vérité des cas fabriqués · ② E3 · ③ identifiants, taille des familles · ④ — · ⑤ UNE valeur [rend: 1] ·
    ⑥ position ÷ par · ⑦ — · ⑧ — · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    return {v: k // par for k, v in enumerate(ids)}


def e1(racine, CE, np, long):
    """E1 — C5 RÉEL : 12 groupes, avec ONC et après éclatement (R-732, une vraie ligne).
    ① RÔLE — la réparation ne change pas le N de la vraie stratégie · ② `suite` · ③ racine, CE, numpy, booléen --long ·
    ④ le témoin existe · ⑤ aucune [rend: 0] · ⑥ empreinte ; forme 2 450 × 407 ; part de zéros ; éclatement des
    étiquettes d'ONC du témoin ; avec --long, tout refait par `regrouper_en_disant_la_methode` · ⑦ euros · ⑧ mesure du
    superviseur : C5 → 12 groupes avec ONC et avec l'éclatement · ⑨ voir ⑨ ① et ③ de l'en-tête · ⑩ lit le témoin ·
    ⑪ rend ; --long : environ 3 min. [sort: non]"""
    import time
    chemin = os.path.join(racine, TEMOIN)
    with open(chemin, "rb") as f:
        emp = hashlib.sha256(f.read()).hexdigest()
    ok("E1 empreinte du témoin (sha256 relevée au lot)", emp == EMPREINTE_ATTENDUE, emp)
    d = np.load(chemin, allow_pickle=False)
    X, onc = d["gains"], d["onc_brut"]
    zeros = float(np.median((X == 0).mean(axis=1)))
    ok("E1 forme du témoin : 2 450 versions × 407 séances, médiane des jours à zéro ≥ 0,85, aucune ligne constante",
       X.shape == (2450, 407) and zeros >= 0.85 and bool((X.max(axis=1) > X.min(axis=1)).all()), (X.shape, zeros))
    groupes = [list(np.flatnonzero(onc == e)) for e in np.unique(onc)]
    eclates = CE.eclater_les_groupes(groupes, CE.liens_significatifs(X, CE.risque_global(CE.lire_les_seuils(racine))))
    inclus = all(any(set(g) <= set(h) for h in groupes) for g in eclates)
    ok("E1 C5 réel : ONC du témoin 12 groupes → éclatés en 12, chacun inclus dans un groupe d'ONC",
       len(groupes) == 12 and len(eclates) == 12 and inclus, (len(groupes), len(eclates), inclus))
    if long:
        t = time.time()
        ids, gains = en_dict(X)
        g, m, r = CE.regrouper_en_disant_la_methode(ids, gains, None)
        refait = sorted(sorted(ids[i] for i in h) for h in groupes)
        ok("E1 --long : `regrouper_en_disant_la_methode` sur les 2 450 versions → 12 groupes, ONC_ECLATE, « ONC rend 12 "
           "groupes », les groupes du témoin (%.0f s)" % (time.time() - t),
           len(g) == 12 and m == "ONC_ECLATE" and "ONC rend 12 groupes" in r and g == refait, (len(g), m, r[:100]))


def e2(CE, np):
    """E2 — VERSIONS INDÉPENDANTES CREUSES : N ≥ 0,95 × m (le défaut ONC-2 réparé).
    ① RÔLE — prouver la propriété « deux versions sans lien sont deux essais » · ② `suite` · ③ CE, numpy · ④ — ·
    ⑤ aucune [rend: 0] · ⑥ 60 (graine 1) et 200 (graine 1) versions indépendantes creuses, 407 séances ;
    `regrouper_en_disant_la_methode` → méthode ONC_ECLATE et N ≥ 0,95 m ; calibrage : ONC brut (plafond 30) en rend
    moins de 0,95 m · ⑦ — · ⑧ RELU de Cowork, ONC-2 : 60 versions de hasard jugées avec N = 2 · ⑨ 0,95 laisse au
    plus 5 % de faux liens fusionnés (mesuré : aucun à ces graines) · ⑩ — · ⑪ rend. [sort: non]"""
    for m in (60, 200):
        ids, gains = en_dict(creuses(np, m, 1, 407, 0.0, 1))
        g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
        brut = CE.grouper_les_versions_semblables(ids, gains, CE.ONC_PLAFOND_DES_GROUPES)
        ok("E2@%d indépendantes creuses : N ≥ 0,95 × %d, méthode ONC_ECLATE" % (m, m),
           len(g) >= 0.95 * m and meth == "ONC_ECLATE", (len(g), meth, r[:90]))
        ok("E2@%d calibrage : ONC brut en rend moins de 0,95 × %d (l'épreuve mord sur le défaut)" % (m, m),
           len(brut) < 0.95 * m, len(brut))


def e3(CE, np):
    """E3 — FAMILLES CORRÉLÉES : l'éclatement garde les vraies familles et n'en mêle jamais deux.
    ① RÔLE — l'éclatement ne casse pas le cas où ONC voit juste · ② `suite` · ③ CE, numpy · ④ — · ⑤ aucune [rend: 0] ·
    ⑥ 12 × 5 denses ρ 0,65 (graine 1) → exactement les 12 familles ; 12 × 5 creuses ρ 0,65 (graine 1) → N ≥ 12, aucun
    groupe ne mêle deux familles · ⑦ — · ⑧ mesures du superviseur (12 → 12 ; creuses 2 → 15, ici 12) · ⑨ une famille
    creuse aux liens faibles peut se couper (côté sévère, permis) · ⑩ — · ⑪ rend. [sort: non]"""
    ids, gains = en_dict(denses(np, 12, 5, 407, 0.65, 1))
    fam = famille_de(ids, 5)
    vraies = sorted(sorted(v for v in ids if fam[v] == f) for f in range(12))
    g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    ok("E3 denses 12 × 5 ρ 0,65 → exactement les 12 familles, ONC_ECLATE", g == vraies and meth == "ONC_ECLATE",
       (len(g), meth, r[:90]))
    ids, gains = en_dict(creuses(np, 12, 5, 407, 0.65, 1))
    fam = famille_de(ids, 5)
    g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    purs = all(len({fam[v] for v in h}) == 1 for h in g)
    ok("E3 creuses 12 × 5 ρ 0,65 → N ≥ 12, aucun groupe ne mêle deux familles", len(g) >= 12 and purs
       and meth == "ONC_ECLATE", (len(g), purs, meth, r[:90]))


def e4(CE, np):
    """E4 — LE PLANCHER : jamais moins de groupes qu'ONC.
    ① RÔLE — la réparation ne peut que rendre le juge plus sévère · ② `suite` · ③ CE, numpy · ④ — · ⑤ aucune
    [rend: 0] · ⑥ (a) 20 tirages (graines 100 à 119 ; tailles, familles, densité, corrélation au hasard) : N éclaté ≥ N
    d'ONC brut au plafond 30 (même graine d'ONC) ; (b) `eclater_les_groupes` remplacé le temps d'un appel par une
    fonction qui FUSIONNE tout en un groupe → méthode REPLI_BONFERRONI, chaque version seule, raison « plancher violé » ·
    ⑦ — · ⑧ décision : « plancher N ≥ N_ONC » · ⑨ (b) simule la fusion, impossible par construction : il éprouve la
    garde, pas l'éclatement · ⑩ remplace `eclater_les_groupes` le temps d'un appel, remis même en cas d'erreur ·
    ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(100)
    ecarts = []
    for k in range(20):
        f = int(rng.integers(2, 13))
        par = int(rng.integers(1, 6))
        rho = float(rng.uniform(0.0, 0.8))
        X = (creuses(np, f, par, 407, rho, 100 + k) if k % 2 == 0 else denses(np, f, par, 300, rho, 100 + k))
        ids, gains = en_dict(X)
        g, meth, _r = CE.regrouper_en_disant_la_methode(ids, gains)
        brut = CE.grouper_les_versions_semblables(ids, gains, CE.ONC_PLAFOND_DES_GROUPES)
        if len(g) < len(brut):
            ecarts.append((k, len(g), len(brut), meth))
    ok("E4a 20 tirages : N éclaté ≥ N d'ONC brut à chaque tirage", not ecarts, ecarts)
    vrai = CE.eclater_les_groupes
    ids, gains = en_dict(creuses(np, 12, 5, 407, 0.65, 1))
    try:
        CE.eclater_les_groupes = lambda groupes, liens: [sorted(i for h in groupes for i in h)]
        g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    finally:
        CE.eclater_les_groupes = vrai
    ok("E4b un éclatement qui fusionne → REPLI_BONFERRONI, chaque version seule, raison « plancher violé »",
       meth == "REPLI_BONFERRONI" and len(g) == len(ids) and "plancher violé" in r, (meth, len(g), r[:90]))


def e5(racine, CE, CT, J, JF, np):
    """E5 — LA MÉTHODE AU VERDICT : « ONC_ECLATE » et sa raison montent jusqu'au détail du contrôle 1.
    ① RÔLE — « rien de silencieux » : un N éclaté ne se lit jamais comme un N d'ONC · ② `suite` · ③ racine, modules,
    numpy · ④ le REGISTRE et le fichier des seuils lisibles · ⑤ aucune [rend: 0] · ⑥ le mot est au contrat et égal à
    METHODE_ECLATE ; 8 versions creuses (2 familles de 4, graine 3) regroupées ; envoi fabriqué avec ces groupes et
    leur méthode ; `JUGER_UNE_FICHE._sharpe_degonfle` ; grille cas 2, k = 8 ; le détail du contrôle 1 porte
    « ONC_ECLATE », la même raison, et le contrôle n'est pas INCONNU · ⑦ rendements des 30 % : les mêmes gains, fictifs ·
    ⑧ lot ONC-REPLI : la méthode est rendue au verdict · ⑨ le chemin `_donnees_du_sharpe_de_l_envoi` est éprouvé par
    l'épreuve des séries en morceaux (④bis) et la répétition générale · ⑩ lit deux fichiers · ⑪ rend. [sort: non]"""
    ok("E5 le mot ONC_ECLATE est au contrat et c'est METHODE_ECLATE",
       CE.METHODE_ECLATE == "ONC_ECLATE" and "ONC_ECLATE" in CT.METHODES_DU_NOMBRE_D_ESSAIS,
       CT.METHODES_DU_NOMBRE_D_ESSAIS)
    X = creuses(np, 2, 4, 120, 0.6, 3) + 0.0005
    ids, gains = en_dict(X)
    g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    envoi = {"versions": ids, "jouees": ids, "plates": 0, "rendements_30": gains, "groupes": g,
             "methode_du_nombre_d_essais": meth, "raison_de_la_methode": r, "raison": ""}
    m, raison = JF._sharpe_degonfle(racine, {"id": ids[0]}, [], envoi=envoi)
    ok("E5 le mesureur du juge porte ONC_ECLATE et sa raison", m is not None
       and m.get("methode_du_nombre_d_essais") == "ONC_ECLATE" and m.get("raison_de_la_methode") == r and r != "",
       (raison, (m or {}).get("methode_du_nombre_d_essais"), r[:80]))
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        t = dict(J.table_de_la_loi(f.read()))
    t.update(J.table_des_seuils_en_attente(racine))
    c = J.grille_de_validation(t, "2", len(ids), mesures_externes={"sharpe_degonfle": m})["controles"]["sharpe_degonfle"]
    d = c.get("detail") or {}
    ok("E5 la grille : détail du contrôle 1 = ONC_ECLATE et sa raison, contrôle décidé (pas INCONNU)",
       d.get("methode_du_nombre_d_essais") == "ONC_ECLATE" and d.get("raison_de_la_methode") == r
       and c.get("etat") in ("PASSE", "BLOQUE"), (c.get("etat"), d.get("methode_du_nombre_d_essais"), c.get("raison")))


def e6(racine, CE, np):
    """E6 — RÉPARATION R-a : un lien exige AUSSI un chevauchement des jours actifs plus grand que le hasard.
    ① RÔLE — prouver que les faux liens de Spearman sur des séries très creuses disparaissent, sans perdre les vrais ·
    ② `suite` · ③ racine, CE, numpy · ④ le témoin C5 et la loi lisibles · ⑤ aucune [rend: 0] · ⑥ E6.0 M exact :
    `chevauchement_minimal` contre un calcul en FRACTIONS (math.comb) sur T = 30, tous les couples (a, b) de 0 à 30 et
    trois seuils ; cas forcé → 0 ; inatteignable → min(a, b) + 1 · E6.1 banc nul 400 × 407 (graine 7) à 1 / 2 / 3 % de
    jours actifs → 0 faux lien, calibrage : Spearman seul en a (l'épreuve mord) · E6.2 indépendantes 60 et 200 à 1 %
    (graine 1) → N = m exactement, ONC_ECLATE ; calibrage : les liens de Spearman seuls en lient · E6.3 12 × 5 creuses
    ρ 0,65 à 9 % et 3 % (graine 1) → exactement les 12 familles · E6.4 C5 réel → 12 groupes (c'est E1, rappelé ici) ·
    E6.5 C5 PERMUTÉ (chaque version mélangée dans le temps, marges réelles, graine 11 ; R-732) → 0 faux lien,
    calibrage : Spearman seul en a · E6.6 propriété liens(R-a) ⊆ liens(Spearman) sur TOUS les bancs, y compris des
    séries denses (12 × 5 ρ 0,65) et un banc mêlé (200 denses + 200 à 1 %) · E6.7 le risque des liens est celui de la
    loi : aucune écriture ONC_RISQUE_DES_LIENS, la raison porte le risque lu · E6.8 banc nul dense à queues épaisses
    (Student 2,5 degrés, graine 1) → 0 faux lien ; calibrage : Pearson (rangs retirés le temps d'un appel) en a · ⑦ séances ; probabilités · ⑧ décision
    du superviseur R-759 du 09-12-2026 vers 21h (R-a hypergéométrique, mesures 0 faux lien partout ; N = m ; 12 ; C5
    12 ; C5 permuté 0) · ⑨ comptes exacts dépendants des graines (fixes) ; E6.0 ne couvre que T = 30 ; AUCUNE épreuve
    des familles CO-ACTIVES de gains indépendants (faux liens mesurés, ⑨ ③ de `liens_significatifs`) : limite non réparée ·
    ⑩ lit le témoin et la loi ; remplace `_rangs_moyens` le temps d'un appel (E6.8), remis même en cas d'erreur · ⑪ rend ; environ 30 s (C5 deux fois). [sort: non]"""
    import math
    from fractions import Fraction
    risque = CE.risque_global(CE.lire_les_seuils(racine))
    # E6.0 — M exact
    faux = []
    T = 30
    for s in (Fraction(1, 20), Fraction(1, 1000), Fraction(1, 10 ** 7)):
        for a in range(T + 1):
            for b in range(T + 1):
                bas, haut = max(0, a + b - T), min(a, b)
                if bas == haut:
                    attendu = 0
                else:
                    attendu = haut + 1
                    for k in range(bas, haut + 1):
                        q = Fraction(sum(math.comb(a, j) * math.comb(T - a, b - j) for j in range(k, haut + 1)),
                                     math.comb(T, b))
                        if q < s:
                            attendu = k
                            break
                obtenu = CE.chevauchement_minimal(a, b, T, float(s))
                if obtenu != attendu:
                    faux.append((a, b, float(s), obtenu, attendu))
    ok("E6.0 M(a, b) égal au calcul exact en fractions (T = 30, 3 seuils, 2 883 cas ; forcé → 0, inatteignable → min + 1)",
       not faux, faux[:5])
    bancs = {}
    # E6.1 — banc nul
    for act in (0.01, 0.02, 0.03):
        X = creuses(np, 400, 1, 407, 0.0, 7, act)
        X = X[X.max(axis=1) > X.min(axis=1)]
        base, ra = CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque)
        bancs["nul %d %%" % round(act * 100)] = (base, ra)
        nb, nr = int(np.triu(base, 1).sum()), int(np.triu(ra, 1).sum())
        ok("E6.1 banc nul %d × 407 à %d %% de jours actifs : 0 faux lien (Spearman seul : %d, l'épreuve mord)"
           % (len(X), round(act * 100), nb), nr == 0 and nb > 0, (nr, nb))
    # E6.2 — indépendantes très creuses
    for m in (60, 200):
        X = creuses(np, m, 1, 407, 0.0, 1, 0.01)
        ids, gains = en_dict(X)
        g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
        viv = X[X.max(axis=1) > X.min(axis=1)]
        base = CE._liens_de_spearman(viv, risque)
        bancs["indépendantes %d" % m] = (base, CE.liens_significatifs(viv, risque))
        ok("E6.2@%d indépendantes à 1 %% : N = %d exactement, ONC_ECLATE (Spearman seul lie %d paires)"
           % (m, m, int(np.triu(base, 1).sum())), len(g) == m and meth == "ONC_ECLATE"
           and np.triu(base, 1).sum() > 0, (len(g), meth, r[:120]))
    # E6.3 — familles creuses
    for act in (0.09, 0.03):
        X = creuses(np, 12, 5, 407, 0.65, 1, act)
        ids, gains = en_dict(X)
        fam = famille_de(ids, 5)
        vraies = sorted(sorted(v for v in ids if fam[v] == f) for f in range(12))
        g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
        bancs["12 × 5 à %d %%" % round(act * 100)] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
        ok("E6.3 12 × 5 creuses ρ 0,65 à %d %% → exactement les 12 familles, purs, ONC_ECLATE" % round(act * 100),
           g == vraies and meth == "ONC_ECLATE", (len(g), meth, r[:120]))
    # E6.5 — C5 permuté (et C5 réel pour E6.6)
    d = np.load(os.path.join(racine, TEMOIN), allow_pickle=False)
    X = d["gains"]
    bancs["C5 réel"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    rng = np.random.default_rng(11)
    Xp = np.array([rng.permutation(x) for x in X])
    base, ra = CE._liens_de_spearman(Xp, risque), CE.liens_significatifs(Xp, risque)
    bancs["C5 permuté"] = (base, ra)
    ok("E6.5 C5 permuté (2 450 versions, marges réelles, graine 11) : 0 faux lien (Spearman seul : %d, l'épreuve mord)"
       % int(np.triu(base, 1).sum()), int(np.triu(ra, 1).sum()) == 0 and np.triu(base, 1).sum() > 0,
       (int(np.triu(ra, 1).sum()), int(np.triu(base, 1).sum())))
    # E6.6 — sous-ensemble, partout
    X = denses(np, 12, 5, 407, 0.65, 1)
    bancs["denses 12 × 5"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    X = np.vstack([denses(np, 200, 1, 407, 0.0, 8), creuses(np, 200, 1, 407, 0.0, 9, 0.01)])
    X = X[X.max(axis=1) > X.min(axis=1)]
    bancs["mêlé denses + 1 %"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    hors = {k: int((r & ~b).sum()) for k, (b, r) in bancs.items() if (r & ~b).any()}
    retires = {k: int(np.triu(b & ~r, 1).sum()) for k, (b, r) in bancs.items()}
    ok("E6.6 liens(R-a) ⊆ liens(Spearman) sur les %d bancs (liens retirés par banc : %s)" % (len(bancs), retires),
       not hors, hors)
    # E6.7 — le risque des liens est lu à la loi
    with open(os.path.join(racine, "programmes", FIC), encoding="utf-8") as f:
        source = f.read()
    ids, gains = en_dict(creuses(np, 2, 4, 120, 0.6, 3))
    _g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    # E6.8 — banc nul DENSE à queues épaisses : là, le chevauchement est forcé (aucun jour à zéro) et ne filtre rien ;
    # seul Spearman protège (Pearson, rangs retirés le temps d'un appel, en a)
    X = np.random.default_rng(1).standard_t(2.5, (400, 407)) * 0.01
    ra = CE.liens_significatifs(X, risque)
    vrai = CE._rangs_moyens
    try:
        CE._rangs_moyens = lambda Y: Y
        pearson = CE.liens_significatifs(X, risque)
    finally:
        CE._rangs_moyens = vrai
    ok("E6.8 banc nul DENSE 400 × 407, Student 2,5 degrés (graine 1) : 0 faux lien (Pearson : %d, l'épreuve mord)"
       % int(np.triu(pearson, 1).sum()), int(np.triu(ra, 1).sum()) == 0 and np.triu(pearson, 1).sum() > 0,
       (int(np.triu(ra, 1).sum()), int(np.triu(pearson, 1).sum())))
    ok("E6.7 risque des liens lu à la loi (%s) : aucune constante ONC_RISQUE_DES_LIENS, la raison le porte" % risque,
       "ONC_RISQUE_DES_LIENS" not in source and meth == "ONC_ECLATE" and ("risque %s lu à la loi" % risque) in r, r[:160])


def e7(racine, CE, J, JF, np):
    """E7 — LE CAS DE COWORK (ONC-2, RELU f40cb1f72) : la meilleure de 60 versions de PUR HASARD doit BLOQUER au contrôle 1.
    ① RÔLE — éprouver le défaut ONC-2 jusqu'au verdict, pas seulement jusqu'à N · ② `suite` · ③ racine, modules, numpy ·
    ④ la loi lisible · ⑤ aucune [rend: 0] · ⑥ 60 versions de bruit normal (graine 2) : 400 séances pour les 70 %
    (groupes), 172 pour les 30 % (mesure) ; la meilleure = le plus grand Sharpe des 30 % ; groupes du juge
    (`regrouper_en_disant_la_methode`) → N = 60, ONC_ECLATE ; `JUGER_UNE_FICHE._sharpe_degonfle` puis la grille (cas 2,
    k = 60) → contrôle 1 BLOQUE ; calibrage : les mêmes données avec les groupes d'ONC brut (N = 2, ce que la branche
    rendait avant l'éclatement) → PASSE, sinon l'épreuve ne mordrait pas · ⑦ fractions par séance · ⑧ Cowork : 0,954 avec
    N = 2 (PASSE), 0,485 avec N = 60 (BLOQUE) ; question (a) du RELU, tranchée par le Chat sous la délégation du
    06-12-2026 : le filtre R-a y répond · ⑨ le générateur de Cowork (script psr.py) n'est pas au dépôt : ses chiffres
    exacts ne sont pas reproduits, seul le sens (mesuré ici, graine 2 : N = 60 → 0,613 BLOQUE ; N = 2 → 0,993 PASSE ;
    graines 1 et 4 : N = 2 bloque déjà, d'où la graine 2) · ⑩ lit la loi · ⑪ rend. [sort: non]"""
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        t = dict(J.table_de_la_loi(f.read()))
    t.update(J.table_des_seuils_en_attente(racine))
    rng = np.random.default_rng(2)
    X70, X30 = rng.standard_normal((60, 400)) * 0.01, rng.standard_normal((60, 172)) * 0.01
    ids, gains = en_dict(X70)
    r30 = {i: X30[k].tolist() for k, i in enumerate(ids)}
    meilleure = ids[int(np.argmax(X30.mean(axis=1) / X30.std(axis=1)))]
    etats = {}
    for nom, (g, meth, r) in (("juge", CE.regrouper_en_disant_la_methode(ids, gains)),
                              ("ONC brut", (CE.grouper_les_versions_semblables(ids, gains, CE.ONC_PLAFOND_DES_GROUPES),
                                            "ONC", ""))):
        envoi = {"versions": ids, "jouees": ids, "plates": 0, "rendements_30": r30, "groupes": g,
                 "methode_du_nombre_d_essais": meth, "raison_de_la_methode": r, "raison": ""}
        m, raison = JF._sharpe_degonfle(racine, {"id": meilleure}, [], envoi=envoi)
        c = J.grille_de_validation(t, "2", len(ids), mesures_externes={"sharpe_degonfle": m})["controles"]["sharpe_degonfle"]
        etats[nom] = (len(g), meth, round((m or {}).get("sharpe_degonfle", float("nan")), 3), c.get("etat"), raison)
    ok("E7 la meilleure de 60 versions de pur hasard : N = 60, ONC_ECLATE, contrôle 1 BLOQUE (Cowork ONC-2)",
       etats["juge"][:2] == (60, "ONC_ECLATE") and etats["juge"][3] == "BLOQUE", etats["juge"])
    ok("E7 calibrage : les mêmes données avec les groupes d'ONC brut (N = 2) PASSENT (l'épreuve mord sur le défaut)",
       etats["ONC brut"][0] == 2 and etats["ONC brut"][3] == "PASSE", etats["ONC brut"])


def suite(racine, long):
    """Enchaîne E1 à E5.
    ① RÔLE — la suite · ② `main` · ③ racine, booléen --long · ④ — · ⑤ UNE valeur : le code (0, 1, 2) [rend: 1] ·
    ⑥ chaque épreuve ; une qui plante est un ROUGE dit ; une donnée manquante → 2 · ⑦ — · ⑧ R-734 · ⑨ — ·
    ⑩ imprime · ⑪ rend. [sort: non]"""
    try:
        import numpy as np
        CE, CT, J, JF = modules(racine)
        for nom, f in (("E1", lambda: e1(racine, CE, np, long)), ("E2", lambda: e2(CE, np)), ("E3", lambda: e3(CE, np)),
                       ("E4", lambda: e4(CE, np)), ("E5", lambda: e5(racine, CE, CT, J, JF, np)),
                       ("E6", lambda: e6(racine, CE, np)), ("E7", lambda: e7(racine, CE, J, JF, np))):
            try:
                f()
            except (FileNotFoundError, OSError):
                raise
            except Exception as x:   # une épreuve qui plante est un ROUGE dit, jamais un arrêt muet (R-734)
                ok("%s a planté" % nom, False, "%s: %s" % (type(x).__name__, x))
    except (FileNotFoundError, OSError, ImportError) as x:
        print("DONNÉE MANQUANTE : %s" % x)
        return 2
    print("== %d rouge(s)%s" % (len(ROUGES), (" : " + " ; ".join(ROUGES)) if ROUGES else ""))
    return 1 if ROUGES else 0


def copie_sabotee(racine, nom):
    """Rend une copie minimale de la racine où le sabotage `nom` est posé.
    ① RÔLE — saboter sans toucher la racine · ② `saboter` · ③ racine, nom · ④ l'ancre existe une fois · ⑤ UNE valeur :
    le dossier [rend: 1] · ⑥ copier programmes/, le REGISTRE, le fichier des seuils, le témoin ; remplacer l'ancre ·
    ⑦ — · ⑧ R-731 · ⑨ — · ⑩ écrit un dossier temporaire · ⑪ rend ou lève FileNotFoundError. [sort: non]"""
    fichier, avant, apres, _ = SABOTAGES[nom]
    d = tempfile.mkdtemp(prefix="onc_eclate_sab_")
    shutil.copytree(os.path.join(racine, "programmes"), os.path.join(d, "programmes"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    for f in ("gouvernance/REGISTRE_REGLES.md", SEUILS, TEMOIN):
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        shutil.copy(os.path.join(racine, f), os.path.join(d, f))
    p = os.path.join(d, "programmes", fichier)
    with open(p, encoding="utf-8") as f:
        texte = f.read()
    if texte.count(avant) != 1:
        shutil.rmtree(d, ignore_errors=True)
        raise FileNotFoundError("ancre du sabotage %s introuvable ou en double dans %s" % (nom, fichier))
    with open(p, "w", encoding="utf-8") as f:
        f.write(texte.replace(avant, apres))
    return d


def saboter(racine, noms):
    """Joue chaque sabotage dans un processus neuf et exige le rouge de l'épreuve qu'il vise.
    ① RÔLE — R-731 · ② `main` · ③ racine, noms · ④ — · ⑤ UNE valeur : le code [rend: 1] · ⑥ copie sabotée,
    sous-processus « --cas », code 1 ET un rouge dont le nom commence par le préfixe attendu · ⑦ — · ⑧ une épreuve qui
    reste verte sabotée est une décoration ; un rouge ailleurs ne prouve pas que l'épreuve visée mord · ⑨ — · ⑩ efface
    ses copies · ⑪ chaque sous-processus borné à 900 s. [sort: non]"""
    code = 0
    for nom in noms:
        try:
            d = copie_sabotee(racine, nom)
        except (FileNotFoundError, OSError) as x:
            print("ANCRE OU DONNÉE MANQUANTE : %s" % x)
            return 2
        try:
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), d, "--cas"], capture_output=True,
                               text=True, timeout=900)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        rouges = [l.strip()[6:] for l in p.stdout.splitlines() if l.strip().startswith("ROUGE")]
        vise = SABOTAGES[nom][3]
        vises = vise if isinstance(vise, tuple) else (vise,)
        mord = p.returncode == 1 and all(any(r.startswith(v) for r in rouges) for v in vises)
        print("  %s %s (vise %s) — code %d, %d rouge(s)%s" % (
            "MORD " if mord else "TAIT ", nom, " ET ".join(vises), p.returncode, len(rouges),
            (" : " + " | ".join(r[:90] for r in rouges)) if rouges else (p.stdout[-300:] + p.stderr[-300:])),
            flush=True)
        if not mord:
            code = 1
    return code



def main(argv):
    """Le chef d'orchestre.
    ① RÔLE — lire la ligne de commande · ② `__main__` · ③ argv · ④ — · ⑤ UNE valeur : le code [rend: 1] · ⑥ voir ② de
    l'en-tête · ⑦ — · ⑧ — · ⑨ — · ⑩ imprime · ⑪ rend. [sort: non]"""
    if not argv:
        print(__doc__.split("② CONTEXTE D'APPEL")[1].split("③ ENTRÉE")[0])
        return 2
    racine = os.path.abspath(argv[0])
    reste = argv[1:]
    if reste in ([], ["--cas"], ["--long"]):
        c = suite(racine, reste == ["--long"])
        if reste != ["--cas"]:
            print("VERDICT : %s" % ("conforme" if c == 0 else "NON CONFORME"))
        return c
    if reste == ["--saboter"]:
        c = saboter(racine, list(SABOTAGES))
        print("VERDICT : %s" % ("chaque sabotage mord" if c == 0 else "NON CONFORME"))
        return c
    if len(reste) == 1 and reste[0] in SABOTAGES:
        return saboter(racine, reste)
    print("option inconnue : %r" % (reste,))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
