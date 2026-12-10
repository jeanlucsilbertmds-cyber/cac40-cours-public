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
    python3 -B tests/EPREUVES_DE_L_ECLATEMENT_ONC_Mer_09-12-2026.py <racine>             E1 à E8e (environ 3 min 30)
    … <racine> --long        E1 COMPLET en plus : ONC refait sur les 2 450 versions de C5 (environ 4 min)
    … <racine> --saboter     S1 à S16, chacun sur une copie, dans un processus neuf, qui ne lance que les groupes
                             d'épreuves qu'il vise (`groupe_de` ; environ 12 min)
    … <racine> <S1…S16>      un seul sabotage
    … <racine> [--cas|--long] --seulement=E6,E8b   les seuls groupes nommés (GROUPES), en dernier argument
    … <copie> --cas          usage interne des sabotages
  Durées des groupes MESURÉES le 10-12-2026 sur la machine du Chat (2 processeurs) : E1 30 s, E2 4 s, E3 2 s, E4 12 s,
  E5 1 s, E6 51 s, E7 1 s, E8 39 s, E8b 3 s, E8c 1 s, E8d 0 s ; E8e environ 25 s depuis l'ajout de (d) et (e)
  (A-1373, 10-12-2026 ; durée mesurée : voir la note de livraison).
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
     liens significatifs + éclatement des 12 groupes d'ONC du témoin → 22 groupes (A-1368, A-1369 et A-1373, lot ONC-KENDALL
     du 10-12-2026 ; valeur MESURÉE par l'épreuve ; 12 avant le lot, 132 avec Kendall sans l'identité), chacun inclus
     dans un groupe d'ONC. Avec --long : `regrouper_en_disant_la_methode` refait tout → 22 groupes, méthode
     ONC_ECLATE, et ce sont les groupes du témoin éclatés.
  E2 VERSIONS INDÉPENDANTES CREUSES (9 % de jours actifs, loi de Student à 3 degrés, 407 séances) : 60 et 200
     versions → N ≥ 0,95 × m ; calibrage : ONC brut au plafond 30 en rend moins (sinon l'épreuve ne prouverait rien).
  E3 FAMILLES : 12 × 5 DENSES (corrélation 0,65) → EXACTEMENT les 12 familles ; 12 × 5 CREUSES → une PROPRIÉTÉ, pas
     un compte : aucun groupe ne mêle deux familles (pureté) et 12 ≤ N < 60 (au moins un vrai lien trouvé ; A-1368 :
     sur environ 37 jours communs, Kendall exact ne rattache pas toutes les versions d'une famille, 27 groupes MESURÉS
     le 10-12-2026).
  E4 PLANCHER : (a) 20 tirages variés, N éclaté ≥ N d'ONC au plafond 30 ; (b) un éclatement simulé qui FUSIONNE
     (rend moins de groupes qu'ONC) → le repli Bonferroni joue, la raison dit « plancher violé ».
  E5 MÉTHODE AU VERDICT : le mot est au contrat ; les groupes et la méthode de `regrouper_en_disant_la_methode`
     passent par le mesureur du juge (`JUGER_UNE_FICHE._sharpe_degonfle`) puis la grille (contrôle 1) : le détail porte
     « ONC_ECLATE » et sa raison, le contrôle est décidé (pas INCONNU).
  E6 RÉPARATION R-a (détail au ⑥ de `e6`) : E6.0 M exact contre un calcul en fractions · E6.1 banc nul 400 × 407 à
     1 / 2 / 3 % → 0 faux lien · E6.2 60 et 200 indépendantes à 1 % → N = m · E6.3 12 × 5 creuses ρ 0,65 à 9 % et 3 % →
     groupes purs et 12 ≤ N < 60 (propriété ; 27 et 57 MESURÉS le 10-12-2026) · E6.4 C5 réel → 22 (= E1) · E6.5 C5
     permuté → 0 lien hors vraies copies (séries entières identiques ; R-732 ; A-1373) · E6.6 liens ⊆ liens de Spearman
     ∪ séries entières identiques, sur tous les bancs, dont
     « ordre commun, signes opposés » où Kendall seul lierait · E6.7 risque lu à la loi · E6.8 banc nul DENSE à queues
     épaisses (Student 2,5 degrés) → 0 faux lien à l'étape de Spearman et au lien final, Pearson en a à cette étape ·
     E6.9 le chevauchement garde un rôle : même ordre sur des jours communs trop peu nombreux → pas de lien.
  E8 LE CAS ONC-9 DE COWORK (RELU du 10-12-2026, 03h00) : 18 cas de pur hasard co-actifs → N ≥ 0,95 m et contrôle 1
     BLOQUE ; calibrage Kendall neutralisé → N effondré. E8b banc nul co-actif 200 × 407 (18 bancs) → au plus 3 faux
     liens au total. E8c crit(n) = énumération des permutations (n ≤ 8) et fractions exactes (n ≤ 12). E8d un ex aequo
     compte contre le lien. E8e copies exactes (un jour, dix jours) liées, hasard co-actif jamais identique (A-1369) ;
     (d) FLUX DE TRADES COMMUN (défaut B1, A-1373) : 60 et 200 versions puisant au hasard dans un même flux de trades,
     à 3 et 9 % des séances, graines 1 à 3 → N = m et contrôle 1 BLOQUE dans les 12 cas ; (e) deux versions qui ne
     partagent qu'UN trade et diffèrent ailleurs → pas de lien.
  E7 LE CAS DE COWORK (ONC-2, RELU f40cb1f72) : la meilleure de 60 versions de pur hasard → contrôle 1 BLOQUE avec les
     groupes du juge (N = 60) ; calibrage : PASSE avec les groupes d'ONC brut (N = 2).
  SABOTAGES (chacun doit faire rougir TOUTES les épreuves nommées) : S1 Spearman remplacé par Pearson → E6.8 (E2@200
  avant R-a) ·
  S2 éclatement retiré → E2 et E7 · S3 plancher retiré → E4b · S4a liens finaux forcés VRAIS → E2 · S4b liens de Spearman
  forcés FAUX → E3 dense et E1 · S5 méthode « ONC » au lieu de « ONC_ECLATE » → E5 · S6 filtre du chevauchement retiré
  → E6.1, E6.2 et E6.5 · S7 M fixé à 1 → E6.1 · S8 ET remplacé par OU → E6.6 · S9 risque au lieu de risque ÷ paires
  dans le seuil du chevauchement → E6.1 · LOT ONC-KENDALL (10-12-2026) : S4a RECIBLÉ sur le lien final, S6 et S7
  RECIBLÉS sur E6.9 (le test de Kendall retire à lui seul les faux liens d'E6.1, E6.2 et E6.5 : MESURÉ, S6 / S7 y
  restaient verts) · S10 z de Fisher √(n − 3) à la place de la loi exacte → E8b · S11 la loi prise sur les T séances au
  lieu des n jours communs → E8 · S12 crit = −1 traité comme un lien → E8b · S13 ex aequo comptés pour le lien → E8d ·
  S14 Kendall seul, sans le ET, sur toutes les paires → E6.6 · S15 sans l'égalité exacte (A-1369) → E8e · S16
  identité sur les seuls jours COMMUNS (la première écriture d'A-1369, défaut B1) → E8e (d) et E8e (e).
⑦ UNITÉ — Gains : euros (C5 ; fictifs creux et co-actifs, × CAPITAL lu dans programmes/MODULE_POSITIONS.py depuis le
  lot ONC-KENDALL) ou fractions par séance (fictifs denses ; rendements des 30 %) ; corrélations sans unité ;
  probabilités : fractions.
⑧ POURQUOI — R-731 (tout code éprouvé, sabotages), R-732 (une vraie ligne), R-740 (sorties capturées) ; lot
  ONC-KENDALL : BACKLOG A-1368 (une version qu'aucun test exact ne rattache compte pour un essai à part), A-1369
  (décision de Jean-Luc du 10-12-2026 à 08h53 : des gains identiques au centime sont le même essai) et A-1373
  (décision de Jean-Luc du 10-12-2026 à 12h41, « 1 » : seulement si la SÉRIE ENTIÈRE est identique, mêmes jours de
  trade et mêmes gains au centime). Un garde-fou porte sur une propriété, jamais sur un compte (instructions du
  projet, § 7) : E3 et E6.3 jugent la pureté et des bornes, plus un nombre de groupes recalé.
⑨ CE QUI CLOCHE — ① Le témoin a été FABRIQUÉ le 09-12-2026 à 20h01 par l'agent du Chat à partir de
  /tmp/mesure_c5_X.npy (superviseur, 02h25) ; sa provenance est écrite dans le témoin, pas refaite ici depuis les
  séries du dépôt (ce serait l'épreuve longue EssaisRessemblance, rouge pour une autre cause, ONC-1). ② Les cas
  fabriqués suivent le générateur du superviseur ; les comptes exacts dépendent du tirage (graines fixes). ③ E1 sans
  --long n'éprouve pas ONC lui-même sur C5 : il part des étiquettes du témoin. ④ S11 suit la consigne « Kendall sur
  toutes les séances » au sens de « la loi des T séances au lieu des n jours communs » : le sens littéral (I compté sur
  les T séances, ex aequo contre) ne lie plus rien — les jours à zéro sont presque tous ex aequo — et laisserait E8
  VERT ; il ferait rougir E1 et E6.3 (raisonnement, non mesuré). ⑤ S8 et S14 dépassent 2 minutes sur la machine du
  Chat (C5 entier sans filtre) : leur morsure n'y a été prouvée que sur le banc « ordre commun, signes opposés », par
  une copie sabotée hors de l'épreuve.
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
# le capital d'une position, en euros, LU dans programmes/MODULE_POSITIONS.py par `modules` (R-708) : les gains fictifs
# creux sont rendus en euros, l'unité du juge, pour que l'égalité au centime d'A-1369 / A-1373 ait un sens (lot ONC-KENDALL)
CAPITAL = None
ROUGES = []

# LES SABOTAGES : nom → (fichier de programmes/, texte exact, remplacement, préfixe de l'épreuve qui DOIT rougir)
SABOTAGES = {
    # S1 visait E2@200 avant la réparation R-a ; depuis, le chevauchement retire aussi les faux liens de Pearson sur les
    # séries creuses (S1 restait VERT, mesuré le 09-12-2026) : il vise le banc nul DENSE à queues épaisses (E6.8)
    "S1": (FIC, "        rs = np.corrcoef(_rangs_moyens(X))\n", "        rs = np.corrcoef(X)\n", "E6.8"),
    "S2": (FIC, "            eclates = eclater_les_groupes(trouves, liens_significatifs(X[vivantes], risque))\n",
           "            eclates = [list(g) for g in trouves]\n", ("E2@60", "E7 la meilleure")),
    "S3": (FIC, "            if len(eclates) < len(trouves):\n", "            if False:\n", "E4b"),
    # S4a RECIBLÉ au lot ONC-KENDALL (10-12-2026) : sur « liens = base & assez », le test de Kendall qui suit filtrait
    # les liens forcés et S4a restait VERT (MESURÉ) ; il force désormais le lien FINAL
    "S4a": (FIC, "    liens = liens & (kendall | kendall.T)\n", "    liens = np.ones_like(liens)\n", "E2@60"),
    "S4b": (FIC, "    liens = z > seuil\n", "    liens = np.zeros_like(z, dtype=bool)\n", "E3 denses"),
    "S5": (FIC, "                methode = METHODE_ECLATE\n", "                methode = METHODE_ONC\n", "E5"),
    # réparation R-a (09-12-2026, superviseur R-759 vers 21h) : chaque sabotage nomme TOUTES les épreuves qui doivent rougir
    # S6 et S7 RECIBLÉS au lot ONC-KENDALL (10-12-2026) : le test exact de Kendall retire à lui seul les faux liens des
    # bancs nuls E6.1, E6.2 et E6.5, et S6 / S7 y restaient VERTS (MESURÉ) ; ils visent E6.9, où seul le chevauchement
    # refuse le lien
    "S6": (FIC, "    liens = base & assez\n", "    liens = base\n", "E6.9"),
    "S7": (FIC, "            table[p, q] = table[q, p] = chevauchement_minimal(int(valeurs[p]), int(valeurs[q]), T, seuil)\n",
           "            table[p, q] = table[q, p] = 1\n", "E6.9"),
    "S8": (FIC, "    liens = base & assez\n", "    liens = base | assez\n", "E6.6"),
    "S9": (FIC, "    seuil = risque / (m * (m - 1) / 2.0)\n", "    seuil = risque\n", "E6.1"),
    # lot ONC-KENDALL (10-12-2026, consigne du superviseur R-759 de 03h17-03h50, défaut ONC-9, A-1368)
    "S10": (FIC, "    garde = inversions <= crit[n]\n",
            "    garde = np.arctanh(np.clip(1.0 - 4.0 * inversions / np.maximum(n * (n - 1), 1), -1 + 1e-12, 1 - 1e-12))"
            " * np.sqrt(np.maximum(n - 3, 0)) > NormalDist().inv_cdf(1.0 - seuil)\n", "E8b"),
    "S11": (FIC, "    garde = inversions <= crit[n]\n",
            "    garde = inversions <= seuils_de_kendall(X.shape[1], seuil)[X.shape[1]]\n", "E8 "),
    "S12": (FIC, "    garde = inversions <= crit[n]\n", "    garde = (inversions <= crit[n]) | (crit[n] < 0)\n", "E8b"),
    "S13": (FIC, "            contre = (sx * sy <= 0) & haut\n", "            contre = (sx * sy < 0) & haut\n", "E8d"),
    "S14": (FIC, ("    paires = np.argwhere(np.triu(liens, 1))\n", "    liens = liens & (kendall | kendall.T)\n"),
            ("    paires = np.argwhere(np.triu(np.ones_like(liens), 1))\n", "    liens = kendall | kendall.T\n"), "E6.6"),
    # A-1369 (Jean-Luc, 10-12-2026 08h53) : sans l'égalité exacte, les copies ne sont plus liées
    "S15": (FIC, "    liens = liens | liens_par_gains_identiques(X)\n", "    liens = liens\n", "E8e"),
    # A-1373 (Jean-Luc, 10-12-2026 12h41) : l'identité sur les seuls jours COMMUNS (première écriture, défaut B1 du
    # relecteur neuf) doit faire rougir le flux de trades commun et le cas « un seul trade partagé »
    "S16": (FIC, "    identiques = (etiquettes[:, None] == etiquettes[None, :]) & actifs.any(axis=1)[:, None]\n",
            "    identiques = (actifs[:, None, :] & actifs[None, :, :]).any(axis=2) & ~((actifs[:, None, :] & "
            "actifs[None, :, :]) & (centimes[:, None, :] != centimes[None, :, :])).any(axis=2)\n",
            ("E8e (d)", "E8e (e)")),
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
    import MODULE_POSITIONS as MP
    global CAPITAL
    CAPITAL = MP.CAPITAL
    return CE, CT, J, JF


def creuses(np, familles, par, T, rho, graine, actif=0.09):
    """Rend des gains FICTIFS creux : `familles` × `par` versions (générateur du superviseur R-759 du 09-12-2026).
    ① RÔLE — données d'épreuve (aucun cours réel) · ② E2, E3, E4 · ③ familles, versions par famille, séances,
    corrélation dans la famille, graine, part de jours actifs · ④ numpy · ⑤ UNE valeur : tableau (familles × par) × T
    [rend: 1] · ⑥ par famille : un facteur commun de Student à 3 degrés et des jours actifs communs tirés à `actif` ;
    chaque version = √ρ × facteur + √(1 − ρ) × bruit de Student, mise à zéro hors des jours actifs, × 0,01 × CAPITAL ·
    ⑦ euros (CAPITAL lu par `modules` ; lot ONC-KENDALL, A-1369 : l'égalité au centime n'a de sens qu'en euros) · ⑧ gains creux et à queues épaisses comme ceux de C5 (91 % de zéros) · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(graine)
    out = []
    for _f in range(familles):
        c = rng.standard_t(3, T)
        jours = rng.random(T) < actif
        for _j in range(par):
            x = np.sqrt(rho) * c + np.sqrt(1 - rho) * rng.standard_t(3, T)
            out.append(np.where(jours, x, 0.0) * 0.01 * CAPITAL)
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
    """E1 — C5 RÉEL : 12 groupes d'ONC, 22 après éclatement (R-732, une vraie ligne ; A-1368 et A-1369).
    ① RÔLE — la réparation ne change pas le N de la vraie stratégie · ② `suite` · ③ racine, CE, numpy, booléen --long ·
    ④ le témoin existe · ⑤ aucune [rend: 0] · ⑥ empreinte ; forme 2 450 × 407 ; part de zéros ; éclatement des
    étiquettes d'ONC du témoin ; avec --long, tout refait par `regrouper_en_disant_la_methode` · ⑦ euros · ⑧ mesure du
    superviseur (09-12-2026) : C5 → 12 groupes avec ONC ; lot ONC-KENDALL (10-12-2026) : 22 après l'éclatement par
    Kendall exact et l'identité au centime (A-1368, A-1369 ; MESURÉ par cette épreuve, le superviseur annonçait
    environ 22) · ⑨ voir ⑨ ① et ③ de l'en-tête · ⑩ lit le témoin · ⑪ rend ; environ 30 s, --long : environ 4 min.
    [sort: non]"""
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
    # A-1368 (10-12-2026) : une version qu'aucun test exact ne rattache à une autre compte pour un essai à part ; le
    # test exact de Kendall sur les jours communs (superviseur R-759 du 10-12-2026, ONC-9) faisait passer C5 de 12 à 132
    # groupes ; A-1369 (Jean-Luc, 10-12-2026 08h53) précisée par A-1373 (12h41) : une série entière identique (mêmes
    # jours, mêmes gains au centime) est le même essai — 22 groupes, MESURÉS par cette épreuve le 10-12-2026, avant et
    # après A-1373 (les 8 760 paires de copies de C5 sont des séries entières identiques)
    ok("E1 C5 réel : ONC du témoin 12 groupes → éclatés en 22 (A-1368, A-1369, A-1373), chacun inclus dans un groupe d'ONC",
       len(groupes) == 12 and len(eclates) == 22 and inclus, (len(groupes), len(eclates), inclus))
    if long:
        t = time.time()
        ids, gains = en_dict(X)
        g, m, r = CE.regrouper_en_disant_la_methode(ids, gains, None)
        refait = sorted(sorted(ids[i] for i in h) for h in eclates)
        ok("E1 --long : `regrouper_en_disant_la_methode` sur les 2 450 versions → 22 groupes (A-1368, A-1369), ONC_ECLATE, "
           "« ONC rend 12 groupes », les groupes du témoin éclatés (%.0f s)" % (time.time() - t),
           len(g) == 22 and m == "ONC_ECLATE" and "ONC rend 12 groupes" in r and g == refait, (len(g), m, r[:100]))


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
    ⑥ 12 × 5 denses ρ 0,65 (graine 1) → exactement les 12 familles ; 12 × 5 creuses ρ 0,65 (graine 1) → PROPRIÉTÉ :
    aucun groupe ne mêle deux familles (pureté) et 12 ≤ N < 60 (au moins un vrai lien trouvé) · ⑦ — · ⑧ mesures du
    superviseur (12 → 12 ; creuses 2 → 15, ici 12 avant le lot ONC-KENDALL, 27 depuis, MESURÉ le 10-12-2026) ; le
    relecteur neuf du 10-12-2026 (m3) : « == 27 » était un compte recalé, un garde-fou porte sur une propriété · ⑨ une
    famille creuse aux liens faibles peut se couper (côté sévère, permis) ; la borne N < 60 ne mord que si TOUS les vrais
    liens disparaissent · ⑩ — · ⑪ rend. [sort: non]"""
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
    # A-1368 (10-12-2026) : sur environ 37 jours communs, Kendall exact au risque ÷ 1 770 paires ne rattache pas toutes
    # les versions d'une famille (27 groupes MESURÉS le 10-12-2026, 12 avant le test de Kendall) ; l'épreuve juge la
    # PROPRIÉTÉ — pureté, et des bornes : au moins les 12 familles (pureté), moins de 60 (un vrai lien au moins)
    ok("E3 creuses 12 × 5 ρ 0,65 → groupes purs (aucun ne mêle deux familles), 12 ≤ N < 60 (N = %d)" % len(g),
       purs and 12 <= len(g) < 60 and meth == "ONC_ECLATE", (len(g), purs, meth, r[:90]))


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
    X = creuses(np, 2, 4, 120, 0.6, 3) / CAPITAL + 0.0005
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
    ρ 0,65 à 9 % et 3 % (graine 1) → PROPRIÉTÉ : groupes tous purs et 12 ≤ N < 60 (27 et 57 MESURÉS le 10-12-2026 ;
    exactement les 12 familles avant le lot ONC-KENDALL) · E6.4 C5 réel → 22 groupes (c'est E1, rappelé ici) · E6.5 C5
    PERMUTÉ (chaque version mélangée dans le temps, marges réelles, graine 11 ; R-732) → 0 lien hors VRAIES COPIES
    (séries entières identiques, calculées par l'épreuve elle-même ; A-1373), calibrage : Spearman seul en a ·
    E6.6 propriété liens ⊆ liens(Spearman) ∪ séries entières identiques (A-1373) sur TOUS les bancs, y compris des
    séries denses (12 × 5 ρ 0,65), un banc mêlé (200 denses + 200 à 1 %) et « ordre commun, signes opposés » (où
    Kendall seul lierait hors de Spearman : la cible de S8 et S14) · E6.9 deux versions de même ordre sur des jours
    communs trop peu nombreux au risque ÷ P → pas de lien (la cible de S6 et S7) · E6.7 le risque des liens est celui de la
    loi : aucune écriture ONC_RISQUE_DES_LIENS, la raison porte le risque lu · E6.8 banc nul dense à queues épaisses
    (Student 2,5 degrés, graine 1) → 0 faux lien à l'étape de Spearman et au lien final ; calibrage : Pearson (rangs
    retirés le temps d'un appel) en a à l'étape de Spearman (depuis Kendall, plus au lien final : MESURÉ) · ⑦ séances ; probabilités · ⑧ décision
    du superviseur R-759 du 09-12-2026 vers 21h (R-a hypergéométrique, mesures 0 faux lien partout ; N = m ; 12 ; C5
    12 ; C5 permuté 0) · ⑨ comptes exacts dépendants des graines (fixes) ; E6.0 ne couvre que T = 30 ; les familles CO-ACTIVES
    de gains indépendants (défaut ONC-9) sont éprouvées par E8 et E8b depuis le lot ONC-KENDALL ·
    ⑩ lit le témoin et la loi ; remplace `_rangs_moyens` le temps d'un appel (E6.8), remis même en cas d'erreur · ⑪ rend ; environ 50 s (C5 deux fois). [sort: non]"""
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
    identiques = {}   # lot ONC-KENDALL (A-1369, A-1373) : les liens par série entière identique, ajoutés par décision
    # E6.1 — banc nul
    for act in (0.01, 0.02, 0.03):
        X = creuses(np, 400, 1, 407, 0.0, 7, act)
        X = X[X.max(axis=1) > X.min(axis=1)]
        base, ra = CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque)
        bancs["nul %d %%" % round(act * 100)] = (base, ra)
        identiques["nul %d %%" % round(act * 100)] = CE.liens_par_gains_identiques(X)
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
        identiques["indépendantes %d" % m] = CE.liens_par_gains_identiques(viv)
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
        identiques["12 × 5 à %d %%" % round(act * 100)] = CE.liens_par_gains_identiques(X)
        # A-1368 (10-12-2026) : chaque groupe pur (inclus dans une vraie famille) ; 27 groupes à 9 % et 57 à 3 % MESURÉS
        # le 10-12-2026 (avant le test de Kendall : exactement les 12 familles aux deux) ; l'épreuve juge la PROPRIÉTÉ
        # (relecteur neuf du 10-12-2026, m3) : pureté, au moins les 12 familles, moins de 60 (un vrai lien au moins)
        purs = all(len({fam[v] for v in h}) == 1 for h in g)
        ok("E6.3 12 × 5 creuses ρ 0,65 à %d %% → groupes purs, 12 ≤ N < 60 (N = %d), ONC_ECLATE" % (round(act * 100), len(g)),
           purs and 12 <= len(g) < 60 and meth == "ONC_ECLATE", (len(g), purs, meth, r[:120]))
    # E6.5 — C5 permuté (et C5 réel pour E6.6)
    d = np.load(os.path.join(racine, TEMOIN), allow_pickle=False)
    X = d["gains"]
    bancs["C5 réel"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    identiques["C5 réel"] = CE.liens_par_gains_identiques(X)
    rng = np.random.default_rng(11)
    Xp = np.array([rng.permutation(x) for x in X])
    base, ra = CE._liens_de_spearman(Xp, risque), CE.liens_significatifs(Xp, risque)
    bancs["C5 permuté"] = (base, ra)
    identiques["C5 permuté"] = CE.liens_par_gains_identiques(Xp)
    # A-1373 (Jean-Luc, 10-12-2026 12h41) : seules les VRAIES COPIES (série entière identique) peuvent être liées sans
    # preuve de ressemblance ; l'épreuve les calcule ELLE-MÊME (lignes égales au centime sur les 407 séances, au moins
    # un jour actif), sans passer par le code éprouvé. Avant A-1373, l'identité sur les jours communs liait ici 1 335
    # paires de versions DIFFÉRENTES (défaut B1) ; MESURÉ après A-1373 le 10-12-2026 : 0 lien
    _u, etiq = np.unique(np.rint(Xp * 100.0).astype(np.int64), axis=0, return_inverse=True)
    etiq = np.asarray(etiq).ravel()
    copies = (etiq[:, None] == etiq[None, :]) & (Xp != 0).any(axis=1)[:, None]
    np.fill_diagonal(copies, False)
    faux = int(np.triu(ra & ~copies, 1).sum())
    ok("E6.5 C5 permuté (2 450 versions, marges réelles, graine 11) : 0 lien hors vraies copies (A-1373 ; %d paires de "
       "copies) (Spearman seul : %d, l'épreuve mord)" % (int(np.triu(copies, 1).sum()), int(np.triu(base, 1).sum())),
       faux == 0 and np.triu(base, 1).sum() > 0, (faux, int(np.triu(copies, 1).sum()), int(np.triu(base, 1).sum())))
    # E6.6 — sous-ensemble, partout
    X = denses(np, 12, 5, 407, 0.65, 1)
    bancs["denses 12 × 5"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    identiques["denses 12 × 5"] = CE.liens_par_gains_identiques(X)
    X = np.vstack([denses(np, 200, 1, 407, 0.0, 8), creuses(np, 200, 1, 407, 0.0, 9, 0.01)])
    X = X[X.max(axis=1) > X.min(axis=1)]
    bancs["mêlé denses + 1 %"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    identiques["mêlé denses + 1 %"] = CE.liens_par_gains_identiques(X)
    # lot ONC-KENDALL (10-12-2026, A-1368) : un banc où Kendall SEUL lierait HORS de Spearman (S14 le vise) — deux
    # versions actives les mêmes 20 jours, dans le même ordre mais de signes opposés : sur toutes les séances, Spearman
    # les voit opposées (pas de lien) ; sur les jours communs, Kendall ne voit aucune inversion (I = 0). MESURÉ le
    # 10-12-2026 : aucun des autres bancs hors C5 ne fait rougir S14 (lien de Kendall seul toujours dans Spearman)
    X = np.zeros((2, 407))
    jours = np.arange(20) * 20 + 3
    X[0, jours] = np.arange(1, 21) * 0.001
    X[1, jours] = (np.arange(1, 21) - 21) * 0.001
    bancs["ordre commun, signes opposés"] = (CE._liens_de_spearman(X, risque), CE.liens_significatifs(X, risque))
    identiques["ordre commun, signes opposés"] = CE.liens_par_gains_identiques(X)
    n, inv = CE.inversions_sur_les_jours_communs(X, np.array([[0, 1]]))
    ok("E6.6 calibrage du banc « ordre commun, signes opposés » : Spearman ne lie pas, Kendall seul lierait (n = 20, "
       "I = 0)", not bancs["ordre commun, signes opposés"][0][0, 1] and int(n[0]) == 20 and int(inv[0]) == 0,
       (bool(bancs["ordre commun, signes opposés"][0][0, 1]), int(n[0]), int(inv[0])))
    # A-1369 et A-1373 : le lien par série entière identique s'ajoute par décision ; la propriété devient « liens ⊆
    # Spearman ∪ identiques »
    hors = {k: int((r & ~b & ~identiques[k]).sum()) for k, (b, r) in bancs.items() if (r & ~b & ~identiques[k]).any()}
    retires = {k: int(np.triu(b & ~r, 1).sum()) for k, (b, r) in bancs.items()}
    ok("E6.6 liens(R-a) ⊆ liens(Spearman) ∪ séries entières identiques (A-1373) sur les %d bancs (liens retirés par banc : %s)" % (len(bancs), retires),
       not hors, hors)
    # E6.7 — le risque des liens est lu à la loi
    with open(os.path.join(racine, "programmes", FIC), encoding="utf-8") as f:
        source = f.read()
    ids, gains = en_dict(creuses(np, 2, 4, 120, 0.6, 3))
    _g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    # E6.8 — banc nul DENSE à queues épaisses : là, le chevauchement est forcé (aucun jour à zéro) et ne filtre rien ;
    # seul Spearman protège (Pearson, rangs retirés le temps d'un appel, en a)
    # lot ONC-KENDALL (10-12-2026, A-1368) : le test exact de Kendall retire AUSSI les faux liens de Pearson sur ce banc
    # (MESURÉ : 0 lien final avec Pearson) ; l'épreuve juge donc l'étape de Spearman elle-même (`_liens_de_spearman`),
    # et le lien final à part
    X = np.random.default_rng(1).standard_t(2.5, (400, 407)) * 0.01
    ra = CE.liens_significatifs(X, risque)
    sp = CE._liens_de_spearman(X, risque)
    vrai = CE._rangs_moyens
    try:
        CE._rangs_moyens = lambda Y: Y
        pearson = CE._liens_de_spearman(X, risque)
    finally:
        CE._rangs_moyens = vrai
    ok("E6.8 banc nul DENSE 400 × 407, Student 2,5 degrés (graine 1) : 0 faux lien à l'étape de Spearman et au lien final "
       "(Pearson à cette étape : %d, l'épreuve mord)" % int(np.triu(pearson, 1).sum()),
       int(np.triu(sp, 1).sum()) == 0 and int(np.triu(ra, 1).sum()) == 0 and np.triu(pearson, 1).sum() > 0,
       (int(np.triu(sp, 1).sum()), int(np.triu(ra, 1).sum()), int(np.triu(pearson, 1).sum())))
    # E6.9 — lot ONC-KENDALL (10-12-2026) : le chevauchement garde un rôle propre — deux versions de 100 jours actifs,
    # gains dans le MÊME ORDRE sur leurs jours communs (doubles, donc pas identiques au sens d'A-1369 ; Spearman et
    # Kendall les lient), chevauchement au M du risque seul mais
    # sous le M du risque ÷ P ; 391 versions nulles à 1 % (E6.1) pour que P soit grand
    pad = creuses(np, 398, 1, 407, 0.0, 7, 0.01)
    pad = pad[pad.max(axis=1) > pad.min(axis=1)]
    P = (len(pad) + 2) * (len(pad) + 1) / 2.0
    k, k_p = CE.chevauchement_minimal(100, 100, 407, risque), CE.chevauchement_minimal(100, 100, 407, risque / P)
    X = np.zeros((2, 407))
    rng = np.random.default_rng(5)
    X[0, :100] = rng.standard_t(3, 100) * 0.01 * CAPITAL
    X[1, 100 - k:200 - k] = rng.standard_t(3, 100) * 0.01 * CAPITAL
    X[1, 100 - k:100] = 2.0 * X[0, 100 - k:100]   # même ordre, gains différents : ni identiques (A-1369) ni inversés
    Y = np.vstack([X, pad])
    n, inv = CE.inversions_sur_les_jours_communs(Y, np.array([[0, 1]]))
    lien, sp = bool(CE.liens_significatifs(Y, risque)[0, 1]), bool(CE._liens_de_spearman(Y, risque)[0, 1])
    crit = CE.seuils_de_kendall(int(n[0]), risque / P)[int(n[0])]
    ok("E6.9 chevauchement de %d jours (M au risque : %d, au risque ÷ P : %d), gains dans le même ordre sur ces jours : "
       "Spearman lie, Kendall lierait (I = %d ≤ crit = %d), le lien final NON" % (int(n[0]), k, k_p, int(inv[0]), crit),
       k < k_p and int(n[0]) == k and sp and int(inv[0]) <= crit and not lien, (k, k_p, int(n[0]), sp, int(inv[0]), crit, lien))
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


def coactives(np, m, actif, graine, T70=400, T30=172):
    """Rend les gains FICTIFS du scénario de Cowork (ONC-9) : m versions de pur hasard, toutes actives les MÊMES jours.
    ① RÔLE — données d'épreuve (aucun cours réel) · ② E8, E8b · ③ numpy, nombre de versions, part de jours actifs,
    graine, séances des 70 % et des 30 % · ④ numpy · ⑤ DEUX valeurs : tableaux m × T70 et m × T30 [rend: 2] · ⑥ jours
    actifs COMMUNS tirés une fois à `actif` sur T70 + T30 séances ; chaque version = bruit de Student à 3 degrés
    indépendant, mis à zéro hors de ces jours, × 0,01 ; coupé en 70 % (× CAPITAL : gains en euros, l'unité du juge)
    puis 30 % (fractions : les rendements du Sharpe) · ⑦ euros pour les 70 %, fraction par séance pour les 30 % · ⑧ RELU de
    Cowork du 10-12-2026 03h00, ONC-9 (« m versions de bruit de Student à 3 degrés, toutes actives les mêmes jours ») ;
    son script (scripts/coactif.py) n'est pas au dépôt : ce générateur en suit la description, pas le code · ⑨ — ·
    ⑩ — · ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(graine)
    jours = rng.random(T70 + T30) < actif
    G = np.where(jours, rng.standard_t(3, (m, T70 + T30)), 0.0) * 0.01
    return G[:, :T70] * CAPITAL, G[:, T70:]


def flux_commun(np, m, actif, graine, T70=400, T30=172):
    """Rend les gains FICTIFS du défaut B1 : m versions DIFFÉRENTES qui puisent chacune au hasard dans UN MÊME flux de trades.
    ① RÔLE — données d'épreuve (aucun cours réel) · ② E8e (d) · ③ numpy, nombre de versions, part des séances prises
    par chaque version, graine, séances des 70 % et des 30 % · ④ numpy · ⑤ DEUX valeurs : tableaux m × T70 et m × T30
    [rend: 2] · ⑥ un flux commun : un gain de Student à 3 degrés × 0,01 par séance ; chaque version prend chaque séance
    avec la probabilité `actif`, indépendamment des autres, et porte ce jour-là le gain du flux, sinon zéro ; coupé en
    70 % (× CAPITAL : euros, l'unité du juge) puis 30 % (fractions : les rendements du Sharpe) · ⑦ euros pour les 70 %,
    fraction par séance pour les 30 % · ⑧ scénario du relecteur neuf du 10-12-2026 (/tmp/relu_scripts/pool.py, pointe
    ea41f15c8) : deux versions qui partagent un trade ont FORCÉMENT le même gain ce jour-là ; avec l'identité sur les
    jours communs, la plupart des paires de 1 à 3 jours communs étaient liées et la meilleure PASSAIT le contrôle 1
    (12 cas sur 12) · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    rng = np.random.default_rng(graine)
    flux = rng.standard_t(3, T70 + T30) * 0.01
    choix = rng.random((m, T70 + T30)) < actif
    G = np.where(choix, flux[None, :], 0.0)
    return G[:, :T70] * CAPITAL, G[:, T70:]


def e8(racine, CE, J, JF, np):
    """E8 — LE CAS ONC-9 DE COWORK : des versions de pur hasard CO-ACTIVES comptent chacune pour un essai, et la
    meilleure BLOQUE au contrôle 1.
    ① RÔLE — éprouver la réparation ONC-9 jusqu'au verdict · ② `suite` · ③ racine, modules, numpy · ④ la loi lisible ·
    ⑤ aucune [rend: 0] · ⑥ m = 60 et 200, jours actifs communs à 3 / 9 / 20 %, graines 1 à 3 (18 cas, `coactives`) ;
    la meilleure = le plus grand Sharpe des 30 % ; groupes du juge (`regrouper_en_disant_la_methode`) puis
    `JUGER_UNE_FICHE._sharpe_degonfle` et la grille (cas 2, k = m), comme E7 → N ≥ 0,95 m et contrôle 1 BLOQUE dans
    les 18 ; calibrage sur un cas (m = 200, 9 %, graine 1) : le test de Kendall neutralisé le temps d'un appel
    (`seuils_de_kendall` rend des bornes infinies), N retombe sous 0,95 m — l'épreuve mord sur le défaut · ⑦ fractions
    par séance · ⑧ RELU de Cowork du 10-12-2026 03h00 : sur la branche avant la réparation, 11 cas sur 18 PASSAIENT
    (200 versions à 9 % → N = 2, Sharpe dégonflé 1,0) ; consigne du superviseur R-759 du 10-12-2026 ; A-1368 · ⑨ le
    générateur suit la description de Cowork, pas son script · ⑩ lit la loi ; remplace `seuils_de_kendall` le temps
    d'un appel, remis même en cas d'erreur · ⑪ rend. [sort: non]"""
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        t = dict(J.table_de_la_loi(f.read()))
    t.update(J.table_des_seuils_en_attente(racine))
    fautes, vus = [], []
    for m in (60, 200):
        for actif in (0.03, 0.09, 0.20):
            for graine in (1, 2, 3):
                X70, X30 = coactives(np, m, actif, graine)
                ids, gains = en_dict(X70)
                r30 = {i: X30[k].tolist() for k, i in enumerate(ids)}
                meilleure = ids[int(np.argmax(X30.mean(axis=1) / X30.std(axis=1)))]
                g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
                envoi = {"versions": ids, "jouees": ids, "plates": 0, "rendements_30": r30, "groupes": g,
                         "methode_du_nombre_d_essais": meth, "raison_de_la_methode": r, "raison": ""}
                mes, raison = JF._sharpe_degonfle(racine, {"id": meilleure}, [], envoi=envoi)
                c = J.grille_de_validation(t, "2", len(ids), mesures_externes={"sharpe_degonfle": mes})["controles"][
                    "sharpe_degonfle"]
                etat = (m, actif, graine, len(g), meth, c.get("etat"))
                vus.append(etat[3])
                if not (len(g) >= 0.95 * m and c.get("etat") == "BLOQUE"):
                    fautes.append(etat + (raison,))
    ok("E8 ONC-9 : 18 cas co-actifs de pur hasard (m = 60 et 200 ; 3 / 9 / 20 %% ; graines 1-3) → N ≥ 0,95 m et "
       "contrôle 1 BLOQUE partout (N vus : %s)" % vus, not fautes, fautes[:4])
    vrai = CE.seuils_de_kendall
    X70, _X30 = coactives(np, 200, 0.09, 1)
    ids, gains = en_dict(X70)
    try:
        CE.seuils_de_kendall = lambda n_max, seuil: [10 ** 12] * (int(n_max) + 1)
        g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
    finally:
        CE.seuils_de_kendall = vrai
    ok("E8 calibrage : Kendall neutralisé, 200 co-actives à 9 %% (graine 1) → N = %d < 0,95 × 200 (l'épreuve mord)"
       % len(g), len(g) < 0.95 * 200, (len(g), meth, r[:90]))


def e8b(racine, CE, np):
    """E8b — BANC NUL CO-ACTIF : au plus 3 faux liens au total sur 18 bancs.
    ① RÔLE — prouver que le test exact de Kendall ne lie pas des versions de pur hasard actives les mêmes jours ·
    ② `suite` · ③ racine, CE, numpy · ④ la loi lisible · ⑤ aucune [rend: 0] · ⑥ 200 versions × 407 séances, jours
    actifs communs à 1 / 1,5 / 2 / 3 / 5 / 9 %, graines 1 à 3 (`coactives`, 407 + 0 séances) ; somme des liens de
    `liens_significatifs` ≤ 3 ; calibrage : les mêmes bancs avec le test de Kendall neutralisé (Spearman ET
    chevauchement seuls) en ont beaucoup · ⑦ — · ⑧ consigne du superviseur R-759 du 10-12-2026 (« au plus 3 faux liens
    au total ») ; 18 bancs de 19 900 paires au risque 0,05 ÷ 19 900 : 0,9 faux lien attendu au total · ⑨ — · ⑩ lit la
    loi ; remplace `seuils_de_kendall` le temps d'un appel, remis même en cas d'erreur · ⑪ rend. [sort: non]"""
    risque = CE.risque_global(CE.lire_les_seuils(racine))
    total, avant, detail = 0, 0, []
    vrai = CE.seuils_de_kendall
    for actif in (0.01, 0.015, 0.02, 0.03, 0.05, 0.09):
        for graine in (1, 2, 3):
            X, _ = coactives(np, 200, actif, graine, 407, 0)
            X = X[X.max(axis=1) > X.min(axis=1)]
            n = int(np.triu(CE.liens_significatifs(X, risque), 1).sum())
            try:
                CE.seuils_de_kendall = lambda n_max, seuil: [10 ** 12] * (int(n_max) + 1)
                avant += int(np.triu(CE.liens_significatifs(X, risque), 1).sum())
            finally:
                CE.seuils_de_kendall = vrai
            total += n
            detail.append((actif, graine, n))
    ok("E8b banc nul co-actif 200 × 407 (1 / 1,5 / 2 / 3 / 5 / 9 %%, graines 1-3) : %d faux lien(s) au total ≤ 3 "
       "(sans Kendall : %d, l'épreuve mord)" % (total, avant), total <= 3 and avant > 3,
       [d for d in detail if d[2]])


def e8c(CE):
    """E8c — crit(n) EXACT : `seuils_de_kendall` contre l'énumération des permutations (n de 2 à 8) et contre un calcul
    en fractions (n ≤ 12), trois seuils.
    ① RÔLE — prouver la loi des inversions de la récurrence en probabilités · ② `suite` · ③ CE · ④ — · ⑤ aucune
    [rend: 0] · ⑥ seuils 1/20, 1/1 000, 1/10⁷ (passés en flottants ; l'attendu compare à la fraction EXACTE de ce
    flottant) ; énumération : `itertools.permutations`, inversions comptées une à une ; fractions : nombres de
    Mahonian par récurrence ENTIÈRE, répartition ÷ n! ; crit attendu = plus grand i tel que P(I ≤ i) < seuil, −1
    sinon ; n = 0 et 1 → −1 · ⑦ paires · ⑧ consigne du superviseur R-759 du 10-12-2026 · ⑨ ne couvre pas n > 12
    (au-delà, seule la récurrence fait foi) · ⑩ — · ⑪ rend ; environ 1 s (8! permutations). [sort: non]"""
    import itertools
    import math
    from fractions import Fraction
    faux = []
    for s in (1 / 20, 1 / 1000, 1e-7):
        S = Fraction(s)
        obtenu = CE.seuils_de_kendall(12, s)
        for n in range(0, 13):
            if n <= 8 and n >= 2:
                compte = [0] * (n * (n - 1) // 2 + 1)
                for p in itertools.permutations(range(n)):
                    compte[sum(1 for a in range(n) for b in range(a + 1, n) if p[a] > p[b])] += 1
            else:
                compte = [1]
                for k in range(2, n + 1):
                    neuf = [0] * (len(compte) + k - 1)
                    for i, c in enumerate(compte):
                        for j in range(k):
                            neuf[i + j] += c
                    compte = neuf
            total, cumul, attendu = math.factorial(n), 0, -1
            for i, c in enumerate(compte):
                cumul += c
                if Fraction(cumul, total) < S:
                    attendu = i
            if obtenu[n] != attendu:
                faux.append((s, n, obtenu[n], attendu))
    ok("E8c crit(n) = énumération des permutations (n de 2 à 8) et calcul en fractions (n ≤ 12), 3 seuils", not faux,
       faux[:5])


def e8d(racine, CE, np):
    """E8d — UN EX AEQUO COMPTE CONTRE LE LIEN (cas fabriqué).
    ① RÔLE — prouver la convention de la consigne · ② `suite` · ③ racine, CE, numpy · ④ la loi lisible · ⑤ aucune
    [rend: 0] · ⑥ deux versions sur 407 séances, actives les MÊMES 20 jours, ailleurs à zéro, gains en euros : (a)
    gains EN PALIERS (10 jours à 1 % du capital puis 10 à 2 %, la seconde version au double — pas identiques, A-1369) :
    90 couples de jours ex aequo, 100 concordants, aucun discordant —
    Spearman (ρ = 1) et le chevauchement les lient, Kendall NON (I = 90 > crit(20)) ; (b) calibrage : gains
    strictement croissants identiques (I = 0) → liés · ⑦ — · ⑧ consigne du superviseur R-759 du 10-12-2026 (« un ex
    aequo compte CONTRE le lien ») · ⑨ — · ⑩ lit la loi · ⑪ rend. [sort: non]"""
    risque = CE.risque_global(CE.lire_les_seuils(racine))
    jours = np.arange(20) * 20 + 3
    paliers = np.zeros((2, 407))
    paliers[0, jours] = np.r_[np.full(10, 0.01), np.full(10, 0.02)] * CAPITAL
    paliers[1, jours] = 2.0 * paliers[0, jours]   # mêmes paliers, gains doubles : pas identiques au sens d'A-1369
    croissants = np.zeros((2, 407))
    croissants[:, jours] = np.arange(1, 21) * 0.001 * CAPITAL
    n, inv = CE.inversions_sur_les_jours_communs(paliers, np.array([[0, 1]]))
    lien = bool(CE.liens_significatifs(paliers, risque)[0, 1])
    base = bool(CE._liens_de_spearman(paliers, risque)[0, 1])
    ok("E8d (a) paliers ex aequo : n = 20, I = 90 (ex aequo contre), Spearman lie, le lien final NON",
       int(n[0]) == 20 and int(inv[0]) == 90 and base and not lien, (int(n[0]), int(inv[0]), base, lien))
    ok("E8d (b) calibrage : gains strictement croissants identiques → liés",
       bool(CE.liens_significatifs(croissants, risque)[0, 1]))


def e8e(racine, CE, J, JF, np):
    """E8e — DES COPIES EXACTES SONT LE MÊME ESSAI (A-1369) ; du hasard co-actif ne l'est jamais ; des versions
    DIFFÉRENTES tirées d'un même flux de trades non plus (A-1373).
    ① RÔLE — éprouver la preuve d'identité · ② `suite` · ③ racine, modules, numpy · ④ la loi lisible · ⑤ aucune [rend: 0] ·
    ⑥ deux copies exactes (mêmes jours, mêmes gains en euros) ajoutées à 391 versions nulles à 1 % (E6.1, pour que P
    soit grand) : (a) un seul jour actif → liées ; (b) dix jours actifs dont deux de même gain (un ex aequo : Kendall
    seul ne les lierait pas, crit(10) mesuré < I) → liées ; (c) 200 versions de pur hasard co-actives à 1 / 3 / 9 %,
    graines 1 à 3 (`coactives`) : aucune paire identique au centime ; (d) FLUX DE TRADES COMMUN (`flux_commun`) :
    m = 60 et 200, 3 et 9 % des séances, graines 1 à 3 (12 cas) ; la meilleure = le plus grand Sharpe des 30 % ;
    groupes du juge puis `JUGER_UNE_FICHE._sharpe_degonfle` et la grille (cas 2, k = m), comme E8 → N = m et contrôle 1
    BLOQUE dans les 12 ; (e) deux versions qui partagent UN trade (même jour, même gain) et en ont chacune un autre à
    des jours différents, parmi les 391 versions nulles → PAS de lien · ⑦ euros · ⑧ A-1369, décision de Jean-Luc du
    10-12-2026 à 08h53, PRÉCISÉE par A-1373, décision du 10-12-2026 à 12h41 (« 1 » : série entière identique, mêmes
    jours, mêmes gains) ; défaut B1 du relecteur neuf du 10-12-2026 (pointe ea41f15c8) : avec l'identité sur les jours
    communs, (d) PASSAIT dans 12 cas sur 12 ; sabotage S16 (cette identité-là) → (d) et (e) rougissent · ⑨ (d) ne
    prend pas de calibrage interne : c'est S16 qui prouve qu'elle mord · ⑩ lit la loi · ⑪ rend ; environ 25 s.
    [sort: non]"""
    risque = CE.risque_global(CE.lire_les_seuils(racine))
    pad = creuses(np, 398, 1, 407, 0.0, 7, 0.01)
    pad = pad[pad.max(axis=1) > pad.min(axis=1)]
    P = (len(pad) + 2) * (len(pad) + 1) / 2.0
    for nom, jours, valeurs in (("(a) un jour commun", [200], [0.0123]),
                                ("(b) dix jours communs, un ex aequo", [10 * j + 5 for j in range(10)],
                                 [0.011, -0.004, 0.023, 0.011, -0.017, 0.031, 0.002, -0.009, 0.015, 0.027])):
        X = np.zeros((2, 407))
        X[:, jours] = np.array(valeurs) * CAPITAL
        Y = np.vstack([X, pad])
        n, inv = CE.inversions_sur_les_jours_communs(Y, np.array([[0, 1]]))
        crit = CE.seuils_de_kendall(int(n[0]), risque / P)[int(n[0])]
        ok("E8e %s : copies exactes liées (n = %d, I = %d, crit = %d : Kendall seul ne les lie pas)"
           % (nom, int(n[0]), int(inv[0]), crit), bool(CE.liens_significatifs(Y, risque)[0, 1]) and int(inv[0]) > crit,
           (int(n[0]), int(inv[0]), crit))
    vus = []
    for actif in (0.01, 0.03, 0.09):
        for graine in (1, 2, 3):
            X, _ = coactives(np, 200, actif, graine, 407, 0)
            vus.append(int(np.triu(CE.liens_par_gains_identiques(X), 1).sum()))
    ok("E8e (c) 200 versions de hasard co-actives (1 / 3 / 9 %, graines 1-3) : aucune paire identique au centime",
       sum(vus) == 0, vus)
    # (d) — A-1373 : le flux de trades commun (défaut B1) doit BLOQUER
    with open(os.path.join(racine, "gouvernance", "REGISTRE_REGLES.md"), encoding="utf-8") as f:
        t = dict(J.table_de_la_loi(f.read()))
    t.update(J.table_des_seuils_en_attente(racine))
    fautes, vus = [], []
    for m in (60, 200):
        for actif in (0.03, 0.09):
            for graine in (1, 2, 3):
                X70, X30 = flux_commun(np, m, actif, graine)
                ids, gains = en_dict(X70)
                r30 = {i: X30[k].tolist() for k, i in enumerate(ids)}
                ecart = X30.std(axis=1)
                meilleure = ids[int(np.argmax(X30.mean(axis=1) / np.where(ecart > 0, ecart, np.inf)))]
                g, meth, r = CE.regrouper_en_disant_la_methode(ids, gains)
                envoi = {"versions": ids, "jouees": ids, "plates": 0, "rendements_30": r30, "groupes": g,
                         "methode_du_nombre_d_essais": meth, "raison_de_la_methode": r, "raison": ""}
                mes, raison = JF._sharpe_degonfle(racine, {"id": meilleure}, [], envoi=envoi)
                c = J.grille_de_validation(t, "2", len(ids), mesures_externes={"sharpe_degonfle": mes})["controles"][
                    "sharpe_degonfle"]
                vus.append(len(g))
                if not (len(g) == m and c.get("etat") == "BLOQUE"):
                    fautes.append((m, actif, graine, len(g), meth, c.get("etat"), raison))
    ok("E8e (d) flux de trades commun (A-1373, défaut B1) : 12 cas (m = 60 et 200 ; 3 et 9 %% ; graines 1-3) → N = m "
       "et contrôle 1 BLOQUE partout (N vus : %s)" % vus, not fautes, fautes[:4])
    # (e) — A-1373 : UN trade partagé ne fait pas une copie
    X = np.zeros((2, 407))
    X[:, 200] = 0.0123 * CAPITAL
    X[0, 50] = 0.017 * CAPITAL
    X[1, 300] = -0.009 * CAPITAL
    Y = np.vstack([X, pad])
    ok("E8e (e) un seul trade partagé (même jour, même gain), un autre trade chacun à des jours différents : pas de lien",
       not bool(CE.liens_significatifs(Y, risque)[0, 1]) and not bool(CE.liens_par_gains_identiques(Y)[0, 1]))


GROUPES = ("E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E8b", "E8c", "E8d", "E8e")


def groupe_de(prefixe):
    """Rend le groupe d'épreuves qui porte un préfixe de nom (« E6.6 » → « E6 », « E8b » → « E8b », « E8 » → « E8 »).
    ① RÔLE — ne lancer, sous un sabotage, que les épreuves visées · ② `saboter` · ③ un préfixe · ④ — · ⑤ UNE valeur :
    le nom du groupe, ou None [rend: 1] · ⑥ le plus long nom de GROUPES qui commence le préfixe · ⑦ — · ⑧ machine à
    2 processeurs : la suite entière sous chaque sabotage dépasserait 2 minutes · ⑨ — · ⑩ — · ⑪ rend. [sort: non]"""
    cands = [g for g in GROUPES if prefixe.strip().startswith(g)]
    return max(cands, key=len) if cands else None


def suite(racine, long, seulement=None):
    """Enchaîne E1 à E5.
    ① RÔLE — la suite · ② `main` · ③ racine, booléen --long, `seulement` : None (toutes) ou l'ensemble des groupes à
    lancer (GROUPES) · ④ — · ⑤ UNE valeur : le code (0, 1, 2) [rend: 1] · ⑥ chaque épreuve retenue ; une qui plante
    est un ROUGE dit ; une donnée manquante → 2 · ⑦ — · ⑧ R-734 · ⑨ — · ⑩ imprime · ⑪ rend. [sort: non]"""
    try:
        import numpy as np
        CE, CT, J, JF = modules(racine)
        for nom, f in (("E1", lambda: e1(racine, CE, np, long)), ("E2", lambda: e2(CE, np)), ("E3", lambda: e3(CE, np)),
                       ("E4", lambda: e4(CE, np)), ("E5", lambda: e5(racine, CE, CT, J, JF, np)),
                       ("E6", lambda: e6(racine, CE, np)), ("E7", lambda: e7(racine, CE, J, JF, np)),
                       ("E8", lambda: e8(racine, CE, J, JF, np)), ("E8b", lambda: e8b(racine, CE, np)),
                       ("E8c", lambda: e8c(CE)), ("E8d", lambda: e8d(racine, CE, np)),
                       ("E8e", lambda: e8e(racine, CE, J, JF, np))):
            if seulement is not None and nom not in seulement:
                continue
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
    le dossier [rend: 1] · ⑥ copier programmes/, le REGISTRE, le fichier des seuils, le témoin ; remplacer l'ancre, ou
    chaque ancre d'un tuple (S14 en a deux), chacune présente une fois ·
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
    avants, apres_ = ((avant,), (apres,)) if isinstance(avant, str) else (avant, apres)
    for a, b in zip(avants, apres_):
        if texte.count(a) != 1:
            shutil.rmtree(d, ignore_errors=True)
            raise FileNotFoundError("ancre du sabotage %s introuvable ou en double dans %s" % (nom, fichier))
        texte = texte.replace(a, b)
    with open(p, "w", encoding="utf-8") as f:
        f.write(texte)
    return d


def saboter(racine, noms):
    """Joue chaque sabotage dans un processus neuf et exige le rouge de l'épreuve qu'il vise.
    ① RÔLE — R-731 · ② `main` · ③ racine, noms · ④ — · ⑤ UNE valeur : le code [rend: 1] · ⑥ copie sabotée,
    sous-processus « --cas --seulement=<groupes visés> » (`groupe_de`, lot ONC-KENDALL : la suite entière sous chaque
    sabotage dépasserait 2 minutes), code 1 ET un rouge dont le nom commence par le préfixe attendu · ⑦ — · ⑧ une épreuve qui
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
            vise = SABOTAGES[nom][3]
            groupes = sorted({groupe_de(v) for v in (vise if isinstance(vise, tuple) else (vise,))})
            p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), d, "--cas",
                                "--seulement=" + ",".join(groupes)], capture_output=True, text=True, timeout=900)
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
    seulement = None
    if reste and reste[-1].startswith("--seulement="):
        seulement = set(reste[-1].split("=", 1)[1].split(","))
        if not seulement <= set(GROUPES):
            print("groupe inconnu : %r" % (sorted(seulement - set(GROUPES)),))
            return 2
        reste = reste[:-1]
    if reste in ([], ["--cas"], ["--long"]):
        c = suite(racine, reste == ["--long"], seulement)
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
