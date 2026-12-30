#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MODULE_CONTROLE_2_DU_HASARD — Sam 28-11-2026 (Paris), lot W2a du plan R505. SIMULATION UNIQUEMENT : aucun ordre réel.

À QUOI SERT CE MODULE, EN FRANÇAIS SIMPLE. Gagner ne suffit pas : en marché qui monte, presque tout achat gagne. Le
contrôle 2 de la loi R-505 version 2 demande si la version CHOISIT mieux que le hasard. DEPUIS LE 28-12-2026 (A-1668, accord de
Jean-Luc à 23h02), aucun jour n'est tiré au sort : chaque séance, le gain de la version est comparé à celui d'un placement sans
idée, fait dans la MÊME MÉTÉO du marché, connue la veille (hausse ou baisse, calme ou agitée). Le calcul vit dans
`MODULE_JUGEMENT.comparer_a_meteo_egale`. Il dit deux choses dans la fiche : il est trop sévère pour qui n'achète que dans
l'agitation, et il ne prouve rien pour un achat à prix fixé.
AVANT : le hasard était tiré au sort — par opération (A-1072), par journée d'achat (A-1380 ③, 10-12-2026), puis par motif décalé
(A-1471, 13-12-2026). Le dernier laissait passer 7 à 22 fausses stratégies sur 100 au seuil de 5 pour quatre règles du livre
(A-1673) et ne mesurait pas celles qui achètent presque sans arrêt.

SUR QUELLES DÉCISIONS IL REPOSE (BACKLOG) :
- A-1072 (Jean-Luc, 27-11-2026 à 13h50, « 1 ») : le hasard est tiré dans le MÊME TYPE DE MARCHÉ que chaque vrai achat
  (hausse calme, hausse agitée, baisse calme, baisse agitée), et non plus dans la même année (remplace DÉL-D38).
- A-1105 (Jean-Luc, 27-11-2026 à 22h15, « Alors le 1 ») : ce type de marché est celui MESURÉ LE JOUR MÊME, jamais le
  découpage daté après coup de l'étape 2 — un expert ne compare une décision qu'à ce qui était possible au moment de la
  prendre. Le découpage vient de `MODULE_QUAND_JOUER.decoupage_par_defaut` (lot W2e-FIX), importé, jamais recopié
  (R-708 : deux écritures d'une même chose divergent toujours).
- A-1081 (Jean-Luc, 27-11-2026 à 16h40, « c'est le 1 ») : DEUX BARRES. Sur les 70 %, un FILTRE LARGE (« faire mieux
  que le hasard ») ; sur les 30 %, la PREUVE STRICTE. « La largeur du filtre des 70 % est à fixer par programme et à
  éprouver par simulation (fausses stratégies sans avantage) avant de servir » : elle n'est PAS fixée ; tant qu'elle
  ne l'est pas, ce module rend le filtre large INCONNU (garde-fou A-1067 : aucun verdict sur un critère non branché).
- A-1070 (Jean-Luc, 27-11-2026 à 13h40, « 1 oui ») et A-1095 corrigée le 27-11-2026 à 21h19 : « le contrôle 2 (jour
  au hasard) garde 0,05 ÷ k ». Le seuil se lit à la table de la loi (`MODULE_JUGEMENT.seuil_de_la_loi`, clé
  `seuil_du_hasard`, « 0,05 ÷ k ») ; k vient de `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.compter_les_essais` (lot W2c),
  passé en paramètre par l'appelant.
- Loi R-505 v2, étape 5 : « le nombre de tirages au hasard doit être assez grand pour que 1 ÷ (nombre de tirages) passe
  sous 0,05 ÷ k », sinon le contrôle est INCONNU (DÉL-D38) : sans objet pour ce contrôle depuis le 28-12-2026, qui ne tire
  rien ; vaut encore pour les deux hasards AFFICHÉS (l'action et la revente).

LE CALCUL N'EST PAS RECOPIÉ : c'est celui du juge, `MODULE_JUGEMENT.etalon_hasard`, en mode « meme_type », avec la règle d'achat
de la stratégie (`admis`) que passe le juge.

UN TYPE DE MARCHÉ SANS OPÉRATION DE LA VERSION : rien à tirer ; il est AFFICHÉ (« aucune opération »), il ne bloque
pas (même logique qu'A-1113, Jean-Luc 28-11-2026 à 12h12 : « il est simplement affiché »).
"""
import math
import os
import sys

_ICI = os.path.dirname(os.path.abspath(__file__))
if _ICI not in sys.path:
    sys.path.insert(0, _ICI)

import MODULE_JUGEMENT as J          # noqa: E402  le tirage du juge et la part des tirages battus (R-708)
import MODULE_QUAND_JOUER as QJ      # noqa: E402  le découpage du jour même (lot W2e-FIX, A-1105)

CLE_DU_SEUIL_STRICT = "seuil_du_hasard"            # la ligne de la table de la loi : « 0,05 ÷ k »
CLE_DU_FILTRE_LARGE = "hasard_filtre_large_70"     # la ligne attendue dans les seuils en attente ; ABSENTE à ce jour
# A-1133 (Jean-Luc, 28-11-2026 à 22h57) : le plafond du nombre de tirages, 1 000 000 ; au-delà, INCONNU, dit. La valeur
# vit dans donnees/SEUILS_DE_R505_V2_EN_ATTENTE_DU_REGISTRE.csv (contrat CLES_DES_SEUILS_EN_ATTENTE), jamais ici (R-728).
CLE_DU_PLAFOND = "tirages_du_hasard_maximum"
# E4-2 (lot essai-e42, 05-12-2026 ; superviseur R-759 du 05-12-2026, condition ⑥) : le NOMBRE FIXE de tirages du jour au
# hasard sur les 70 % (filtre large), le MÊME au banc qui calibre la largeur et dans la moulinette qui l'applique — écrit
# ICI une fois (R-708 : deux écritures d'une même chose divergent toujours), lu par BANC_DES_STRATEGIES_SIMULEES et
# JOUER_LES_VERSIONS. Raison du nombre (expert E4-2, §③ 6) : `nombre_de_tirages(L)` ne donne que le MINIMUM (3 tirages
# pour L = 0,50), trop grossier pour un tri ; avec 199 tirages, la résolution 1 ÷ 199 ≈ 0,005 passe sous la plus petite
# largeur comparée (0,05) et l'erreur de Monte-Carlo vaut √(0,2 × 0,8 ÷ 199) ≈ 0,028 à p = 0,2. CHOIX TECHNIQUE (le
# banc B1 tirait déjà 199 fois, `TIRAGES_DU_HASARD_70` d'avant ce lot), ce n'est pas un seuil de la loi.
TIRAGES_DU_FILTRE_LARGE = 199
# LA BARRE QUI DIT SI CE CONTRÔLE EST BIEN RÉGLÉ : un contrôle annoncé au seuil α est acceptable si sa part réelle de stratégies SANS talent
# acceptées est entre BRADLEY_BAS × α et BRADLEY_HAUT × α, bornes comprises (critère « libéral » de Bradley, 1978, « Robustness? », Br. J.
# Math. Stat. Psychol. 31, 144-152). Décision de Jean-Luc du 16-12-2026 à 14h08 (A-1482). Écrite ici seulement (R-708) ; lue par l'essai
# etudes/METEO_EGALE_2026-12-28/ESSAI_SUR_VRAIS_COURS.py. Elle vivait dans le PLACEBO, retiré le 28-12-2026 avec l'ancien tirage (A-1668).
BRADLEY_BAS, BRADLEY_HAUT = 0.5, 1.5


def nombre_de_tirages(seuil):
    """Rend le plus petit nombre de tirages dont l'inverse passe sous le seuil.

    ① RÔLE — Dire combien de tirages il faut pour que le contrôle puisse conclure (loi R-505 v2, étape 5 : « 1 ÷
      (nombre de tirages) passe sous 0,05 ÷ k », sinon INCONNU, DÉL-D38).
    ② CONTEXTE D'APPEL — `tirer_le_jour_au_hasard`, avant le 28-12-2026 (A-1668) ;
      `compter_les_tirages_avec_marge` (son plancher, lot de la marge du 17-12-2026) ; le banc ; les épreuves du lot W2a.
    ③ ENTRÉE — `seuil` : un nombre dans ]0, 1].
    ④ CONDITIONS D'ENTRÉE — Un seuil hors de ]0, 1], non fini, ou si petit que 1 ÷ seuil n'est pas fini (seuil
      sous-normal, 5e-324), lève ValueError (lot I1FIX2, D6 : avant, OverflowError).
    ⑤ SORTIE — UNE valeur : un entier ≥ 2.
      [rend: 1]
    ⑥ TRAITEMENT — ① partir de la partie entière de 1 ÷ seuil (au moins 1) · ② tant que 1 ÷ n ne passe pas
      STRICTEMENT sous le seuil en nombres flottants, n + 1 : le premier n qui passe est rendu, donc le plus petit
      (W2a-N3, lot I1FIX du 28-11-2026 : 0,05 ÷ 21 s'inverse en 419,999…, « partie entière plus un » donnait 420
      tirages, et 1 ÷ 420 n'est pas sous la barre : le contrôle était INCONNU par DÉL-D38 pour k = 21, 42, 49, 83… ;
      la même formule donnait 141 pour k = 7, un de trop — la propriété est désormais vérifiée par la même inégalité
      que `controle_2`).
    ⑦ UNITÉ — Des tirages.
    ⑧ POURQUOI — Un chiffre qui se calcule ne s'écrit pas à la main (R-728) : `n_tirages=120` écrit dans le juge rend
      le contrôle INCONNU dès que k dépasse 6 (loi R-505 v2, étape 5).
    ⑨ CE QUI CLOCHE — Cette fonction ne plafonne pas : elle dit le nombre EXIGÉ ; le plafond d'A-1133 (Jean-Luc,
      28-11-2026 à 22h57 : 1 000 000, au-delà INCONNU) est confronté par `plafond_des_tirages`,
      dans la porte du juge AVANT de tirer (lot I1FIX3, I1-11). (La seconde écriture de `JUGER_UNE_FICHE` a été réunie
      à la réunion I1.)
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; la boucle s'arrête car seuil > 0 (1 ÷ n tend vers 0 ; en pratique un tour au plus).
      [sort: non]
    """
    if isinstance(seuil, bool) or not isinstance(seuil, (int, float)) or not math.isfinite(seuil) \
            or not 0.0 < seuil <= 1.0:
        raise ValueError("nombre_de_tirages : seuil hors de ]0, 1] : %r" % (seuil,))
    inverse = 1.0 / seuil
    if not math.isfinite(inverse):
        # D6 du relecteur neuf de I1FIX : un seuil sous-normal (5e-324) passait la garde puis levait OverflowError
        raise ValueError("nombre_de_tirages : seuil %r trop petit, 1 ÷ seuil n'est pas fini" % (seuil,))
    n = max(1, int(inverse))
    while 1.0 / n >= seuil:   # W2a-N3 : la même inégalité que `controle_2` (DÉL-D38), en flottants
        n += 1
    return n


# LA MARGE DU PRATICIEN (décidé par délégation de Jean-Luc (16-12-2026 07h22, rappelée le 17-12-2026 07h22) :
# « Tu as délégation pour terminer tout les traitements selon les avis de l'expert… » ; « Tu avais délégation pour
# faire ce que préconise l'expert, pourquoi tu as bloqué ? ») : la plus petite p atteignable doit
# valoir au plus la MOITIÉ de la barre. Écrite ICI une fois (R-708), lue par le juge (`JUGER_UNE_FICHE`).
DIVISEUR_DE_LA_MARGE = 2


def compter_les_tirages_avec_marge(seuil):
    """Rend le nombre de tirages du juge : assez pour que la plus petite p atteignable vaille au plus la moitié du seuil.

    ① RÔLE — Dire combien de tirages le juge fait au contrôle 2, pour que 1 ÷ (tirages + 1) ≤ seuil ÷ 2 (exigence de
      l'expert Praticien, revue des experts du 16-12-2026, passe 2 ligne 39 et maintenue en passe 3 : « nombre de tirages
      + 1 ≥ k ÷ 0,05 × 2 » ; décidé par délégation de Jean-Luc (16-12-2026 07h22, rappelée le 17-12-2026 07h22),
      BACKLOG A-1504).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._hasard` (le nombre tiré) et `JUGER_UNE_FICHE._apres_le_regard` (la porte du
      plafond d'A-1133, AVANT de tirer) ; les épreuves du lot.
    ③ ENTRÉE — `seuil` : la barre du contrôle 2 (0,05 ÷ k sur les 30 %), un nombre dans ]0, 1].
    ④ CONDITIONS D'ENTRÉE — Les mêmes que `nombre_de_tirages` : un seuil hors de ]0, 1], non fini ou sous-normal lève
      ValueError (levée par `nombre_de_tirages`, appelée d'abord).
    ⑤ SORTIE — UNE valeur : un entier ≥ 2.
      [rend: 1]
    ⑥ TRAITEMENT — ① `nombre_de_tirages(seuil)`, le minimum de DÉL-D38 (1 ÷ n < seuil) : la marge ne descend jamais
      sous lui · ② partir de la partie entière de 2 ÷ seuil moins 1, puis tant que 1 ÷ (n + 1) > seuil ÷ 2 en nombres
      flottants, n + 1 (la même inégalité que la propriété, comme W2a-N3 pour `nombre_de_tirages`) · ③ rendre le plus
      grand des deux. Exemple : k = 21, seuil 0,05 ÷ 21 ≈ 0,00238 : minimum 421, avec marge 839 (1 ÷ 840 ≈ 0,00119 ≤
      0,00119).
    ⑦ UNITÉ — Des tirages.
    ⑧ POURQUOI — p = (1 + tirages au moins aussi bons) ÷ (1 + tirages) (`MODULE_JUGEMENT.p_du_hasard`) : avec le seul
      minimum, la plus petite p possible est collée sous la barre, et un tirage chanceux de plus suffit à faire basculer
      une version réellement meilleure que le hasard en BLOQUE ; le Praticien exige que la barre soit atteignable avec
      du jeu, pas sur le fil.
    ⑨ CE QUI CLOCHE — ⓪ Depuis le 28-12-2026 (A-1668), le contrôle 2 ne tire plus rien : ce nombre ne sert qu'aux deux hasards
      AFFICHÉS (l'action, la revente). ① `juger_la_barre` exige encore le seul minimum (DÉL-D38) : un rendu tiré sans
      marge y reste jugé ; le banc (`BANC_DES_STRATEGIES_SIMULEES`, `n30`) tire encore le minimum (BACKLOG, ligne du
      lot). ② Le contrôle 2 du juge tire environ deux fois plus : durée mesurée à la livraison (echanges/A_RELIRE.md).
      ③ Le plafond d'A-1133 (1 000 000) est atteint dès k > 25 000 au lieu de k > 50 000.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; la boucle s'arrête car seuil > 0 (en pratique un tour au plus).
      [sort: non]
    """
    minimum = nombre_de_tirages(seuil)
    demi = seuil / DIVISEUR_DE_LA_MARGE
    n = max(1, int(DIVISEUR_DE_LA_MARGE / seuil) - 1)
    while 1.0 / (n + 1) > demi:   # la propriété elle-même : 1 ÷ (n + 1) ≤ seuil ÷ 2
        n += 1
    return max(minimum, n)


def plafond_des_tirages(table):
    """Rend le plafond du nombre de tirages d'A-1133, lu à la table, ou None et la raison.

    ① RÔLE — Lire à UN seul endroit le plafond décidé par Jean-Luc le 28-11-2026 à 22h57 (A-1133 : « 1 000 000 ; au-delà,
      le contrôle rend INCONNU et le dit, il n'est jamais déclaré réussi »).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._apres_le_regard`, avant de tirer les deux hasards affichés ; les épreuves.
    ③ ENTRÉE — `table` : une table au format de `MODULE_JUGEMENT.table_de_la_loi`, recouverte des seuils en attente
      (`MODULE_JUGEMENT.table_des_seuils_en_attente`), ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le plafond (un entier ≥ 1) ou None, et la raison (vide si lu).
      [rend: 2]
    ⑥ TRAITEMENT — `MODULE_JUGEMENT.seuil_de_la_loi(table, "tirages_du_hasard_maximum")` ; un nombre non entier est
      refusé.
    ⑦ UNITÉ — Des tirages.
    ⑧ POURQUOI — Un chiffre décidé vit dans un fichier de données, jamais dans le code (R-728) ; un plafond illisible
      rend None, donc INCONNU — jamais « pas de plafond ».
    ⑨ CE QUI CLOCHE — À l'installation de R-505 v2 au REGISTRE (I1), la ligne passe au REGISTRE (comme les autres seuils
      en attente).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not isinstance(table, dict) or CLE_DU_PLAFOND not in table:
        return None, "plafond du nombre de tirages illisible (ligne « %s » absente de la table) : A-1133" % CLE_DU_PLAFOND
    v, r = J.seuil_de_la_loi(table, CLE_DU_PLAFOND)
    if v is None:
        return None, "plafond du nombre de tirages illisible (%s) : A-1133" % r
    if v < 1 or v != int(v):
        return None, "plafond du nombre de tirages %r n'est pas un entier ≥ 1 : A-1133" % (v,)
    return int(v), ""


def tirer_le_jour_au_hasard(ops, cours, univers, entree, admis, periode, decoupage, n_tirages, graine=None, reglage=None):
    """Compare la version à un placement sans idée dans la même météo du marché ; plus rien n'est tiré au sort (A-1668).

    ① RÔLE — Donner au contrôle 2 sa mesure, par le calcul du juge. Le nom date d'avant le 28-12-2026 : il est gardé, ses
      appelants étant nombreux.
    ② CONTEXTE D'APPEL — `JOUER_LES_VERSIONS.condition_e4_2_70` (les 70 %) ; le banc ; les épreuves.
    ③ ENTRÉE — `ops` : les opérations réelles de la version (cases `date_signal`, `net`,
      `date_sortie`, `valeur`, `px`, `motif`) · `cours`, `univers`,
      `entree`, `admis`, `periode` : comme pour `MODULE_JUGEMENT.etalon_hasard` (la mécanique et la règle d'achat du
      juge, `JUGE_DES_STRATEGIES.jouer_une_entree` et `achat_admis`) · `decoupage` : un `MODULE_QUAND_JOUER.Decoupage`
      du jour même, en pratique `QJ.decoupage_par_defaut(racine)` · `n_tirages`, `graine` : non lus depuis le
      28-12-2026, gardés pour ne pas changer la signature · `reglage` : l'historique de l'examen à météo égale (A-1668), ou None.
    ④ CONDITIONS D'ENTRÉE — `decoupage.jour_meme` vrai, sinon ValueError (levée par `comparer_a_meteo_egale`).
    ⑤ SORTIE — UNE valeur : le rendu de `MODULE_JUGEMENT.comparer_a_meteo_egale`.
      [rend: 1]
    ⑥ TRAITEMENT — appel d'`etalon_hasard(mode="meme_type")` ; objectif, stop, horizon et module des positions ne sont
      pas lus par l'étalon (ils voyagent dans `entree`), d'où None.
    ⑦ UNITÉ — Gains en EUROS.
    ⑧ POURQUOI — Un seul calcul dans le dépôt (R-708) : le juge, la moulinette et le banc comparent de la même façon.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun : `entree` n'est pas appelée, seul son achat à prix fixé est lu.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return J.etalon_hasard(ops, cours, univers, None, None, None, None, mode="meme_type", n_tirages=n_tirages,
                           graine=J.GRAINE if graine is None else graine, entree=entree, admis=admis,
                           periode=periode, decoupage=decoupage, reglage=reglage)


def mecanique_du_tirage(juge, cours, tp, sl, h, mod_pos, lecture=None, recu=None, bareme=None, memoire=None,
                        seances=None, achat=None):
    """Rend la mécanique d'achat-sortie et la règle d'achat que le jour au hasard rejoue : (entree, admis).

    ① RÔLE — Écrire UNE fois (R-708) l'achat imaginaire du jour au hasard : le même achat, la même sortie, les mêmes
      frais et le même glissement que la version (lot V, A-1068 (c) : « le coût mesuré est AJOUTÉ au calcul des
      gains »). Avant ce lot (05-12-2026), il était écrit trois fois : le juge (`JUGER_UNE_FICHE._hasard`, deux lambdas),
      le banc (`entree_de`, avec mémoire) et, demain, la moulinette (superviseur R-759 du 05-12-2026, condition ⑤).
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._hasard` (les 30 %, sans mémoire) ; `JOUER_LES_VERSIONS.condition_e4_2_70`
      (les 70 %, mémoire partagée entre les versions d'un passage) ; `BANC_DES_STRATEGIES_SIMULEES._jouer_une_idee`
      (mémoire par idée) ; les épreuves du lot E4-2 (E3, E4, E10).
    ③ ENTRÉE — `juge` : le module JUGE_DES_STRATEGIES de l'appelant (il porte `jouer_une_entree` et `achat_admis` ; passé
      en paramètre pour que ce module n'importe pas le juge, qui ne l'importe pas non plus) · `cours` : {clé : séances}
      — pour la moulinette, les cours COUPÉS à la dernière séance de la partie de réglage (A-1078 : jamais les cours
      entiers) · `tp`, `sl`, `h` : objectif, stop (fractions) et horizon (séances, ou `COMMUN.HORIZON_AUCUNE`) de la
      version · `mod_pos` : le module des positions · `lecture` : la lecture du lecteur unique (None au banc, monde
      fictif) · `recu` : le reçu du jeu (jeton d'essai ou de réglage) — EXIGÉ par `jouer_une_entree` dans la fenêtre du
      regard unique 2000-2023 (mesuré par le superviseur le 05-12-2026, M0 : sans reçu, RegardNonInscrit) · `bareme` :
      None pour le barème des verdicts (celui des résultats), sinon un nom · `memoire` : None (aucune) ou un
      dictionnaire que l'appelant garde vivant le temps où `cours`, `lecture` et `recu` ne changent pas · `seances` :
      le calendrier passé à `jouer_une_entree` (le banc : les dates du monde fictif), sinon None · `achat` : l'achat à
      prix fixé de la version (`COMMUN.AchatAPrixFixe`, A-1666), ou None : le hasard achète avec le MÊME ordre.
    ④ CONDITIONS D'ENTRÉE — Une même `memoire` servie avec d'autres `cours`, `lecture` ou `recu` lève ValueError au
      premier appel d'`entree` : la mémoire ne vaut que pour UN jeu de données.
    ⑤ SORTIE — DEUX valeurs : `entree(v, j)` → l'opération au GAIN JUGÉ (`MODULE_JUGEMENT.operation_au_gain_juge`,
      glissement payé), ou None (achat non joué : dernière séance) ; `admis(v, j)` → vrai si l'achat est permis
      (`juge.achat_admis`, dans l'indice ce jour-là quand la lecture le demande).
      [rend: 2]
    ⑥ TRAITEMENT — ① sans mémoire : `entree` appelle `juge.jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture,
      bareme, recu[, seances=…])` puis `operation_au_gain_juge` · ② avec mémoire : la case de la mémoire est
      `memoire[(tp, sl, h, bareme)][(v, j)]` — un achat (v, j) d'une version de mêmes (objectif, stop, horizon, barème)
      donne la même opération (la mécanique ne lit rien d'autre de la version) ; la mémoire porte aussi, sous la clé
      `MEMOIRE_DU_CONTEXTE`, l'identité de (cours, lecture, recu) du premier appel, confrontée à chaque appel d'`entree`.
    ⑦ UNITÉ — Euros pour 100 000 € par opération ; rangs de séance.
    ⑧ POURQUOI — R-708 (une seule mécanique) ; mesuré par le superviseur le 05-12-2026 (M1) : la mémoire ne change AUCUN
      gain (« mêmes gains True ») et ramène 199 tirages de 16,1 s à 0,94 s sur 400 opérations ; partagée par (tp, sl,
      h), elle sert toutes les versions de mêmes réglages de sortie d'un passage de la moulinette.
      LA VENTE SUR SIGNAL (A-645, 25-12-2026) voyage dans `tp` : l'achat tiré au hasard est revendu par la MÊME règle, et
      deux ventes différentes ont deux clés.
    ⑨ CE QUI CLOCHE — ① La mémoire n'est jamais vidée : sa taille croît avec le nombre d'achats distincts tirés (au plus
      valeurs × séances par réglage de sortie) ; un achat à prix fixé a sa propre clé ; aujourd'hui `etalon_hasard` ne le tire pas,
      la règle du tirage n'étant pas décidée (A-1666) ; sa mémoire vive n'est PAS mesurée (superviseur §3.6, à mesurer à
      l'épreuve ChronoEssai). ② La clé suppose que `jouer_une_entree` ne lit de la version que (tp, sl, h) et le barème :
      si sa signature grandissait (un réglage de vente de plus), la clé devrait grandir avec elle — l'épreuve E10
      rougit quand la clé perd un champ, pas quand la signature en gagne un. ③ La règle d'achat `admis` n'est pas mise
      en mémoire (elle ne coûte presque rien).
    ⑩ EFFET — `entree` remplit la mémoire ; exécute le module des positions.
    ⑪ TERMINAISON — Rend la main ; `entree` et `admis` rendent la main (la mécanique du juge est bornée par l'horizon et
      les séances).
      [sort: non]
    """
    sup = {} if seances is None else {"seances": seances}
    if achat is not None:
        sup["achat"] = achat
    contexte = (id(cours), id(lecture), id(recu))
    case = None
    if memoire is not None:
        case = memoire.setdefault((tp, sl, h, bareme), {})
        if achat is not None:   # un prix fixé change l'opération : sa propre case (A-1666)
            case = memoire.setdefault((tp, sl, h, bareme, achat), {})

    def entree(v, j):
        """Rend l'achat imaginaire (v, j) au gain jugé, ou None.

        ① RÔLE — Un achat du jour au hasard, par la mécanique de la version.
        ② CONTEXTE D'APPEL — `MODULE_JUGEMENT.etalon_hasard` (une fois par achat tiré) ; les épreuves.
        ③ ENTRÉE — `v` : la clé de la valeur dans `cours` · `j` : le rang de la séance d'ACHAT (le signal est j − 1).
        ④ CONDITIONS D'ENTRÉE — `v` est une clé de `cours` ; avec mémoire, le contexte n'a pas changé (sinon ValueError).
        ⑤ SORTIE — UNE valeur : l'opération (dictionnaire, `net` = gain jugé) ou None.
          [rend: 1]
        ⑥ TRAITEMENT — confronter le contexte ; chercher en mémoire ; sinon jouer, convertir, ranger.
        ⑦ UNITÉ — Euros.
        ⑧ POURQUOI — Les tirages reviennent souvent sur les mêmes achats (M1 du superviseur : 9 950 appels pour 3 235
          achats distincts sur 50 opérations).
        ⑨ CE QUI CLOCHE — L'opération rangée est rendue telle quelle à chaque appel (même objet) : `etalon_hasard` ne la
          modifie pas (lu le 05-12-2026 : il ne lit que `net` et `est_non_terminee`).
        ⑩ EFFET — Remplit la mémoire.
        ⑪ TERMINAISON — Rend la main, ou lève ValueError, RegardNonInscrit (garde du regard unique, sans reçu).
          [sort: non]
        """
        if case is not None:
            vu = memoire.setdefault(MEMOIRE_DU_CONTEXTE, contexte)
            if vu != contexte:
                raise ValueError("mecanique_du_tirage : la mémoire a servi à d'autres cours, une autre lecture ou un "
                                 "autre reçu : elle ne vaut que pour un jeu de données")
            if (v, j) in case:
                return case[(v, j)]
        o = J.operation_au_gain_juge(juge.jouer_une_entree(v, cours[v], j, tp, sl, h, mod_pos, lecture, bareme, recu,
                                                           **sup))
        if case is not None:
            case[(v, j)] = o
        return o

    def admis(v, j):
        """Dit si l'achat (v, j) est permis par la règle d'achat du juge.

        ① RÔLE — La règle d'achat de la version, pour le tirage.
        ② CONTEXTE D'APPEL — `MODULE_JUGEMENT.etalon_hasard` ; les épreuves.
        ③ ENTRÉE — `v` : clé de la valeur · `j` : rang de la séance d'achat.
        ④ CONDITIONS D'ENTRÉE — `v` est une clé de `cours`.
        ⑤ SORTIE — UNE valeur : un booléen.
          [rend: 1]
        ⑥ TRAITEMENT — `juge.achat_admis(v, cours[v], j, lecture)`.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — R-708 : la règle du juge, jamais recopiée.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return juge.achat_admis(v, cours[v], j, lecture)

    entree.achat_a_prix_fixe = achat   # lu par `MODULE_JUGEMENT.etalon_hasard`
    return entree, admis


# La clé de la mémoire de `mecanique_du_tirage` où se range l'identité du jeu de données (aucun quadruplet de réglages
# ne peut lui être égal : c'est un texte).
MEMOIRE_DU_CONTEXTE = "contexte (cours, lecture, reçu)"


# LA BORNE DE LA MÉMOIRE DES REVENTES : au-delà, elle est vidée et se remplit de nouveau ; aucun chiffre ne change. Environ
# 200 octets par revente (superviseur, 30-12-2026), donc environ 600 Mo pour chaque prix d'achat fixé (626 mesurés) : cinq prix en demanderaient environ 3 Go. Choix technique, pas une règle de jugement.
REVENTES_RETENUES_AU_PLUS = 3_000_000


def mecanique_de_la_revente(juge, cours, mod_pos, lecture=None, recu=None, achat=None, memoire=None):
    """Rend `revendre(v, j, d)`, la revente au hasard que joue le mode « revente » de `MODULE_JUGEMENT.etalon_hasard`.

    ① RÔLE — Écrire UNE fois (R-708 : deux écritures d'une même chose divergent toujours) la vente de la REVENTE AU
      HASARD (A-1081 ③, Jean-Luc, 27-11-2026 à 16h40 : « mêmes achats, revente à une durée tirée parmi les durées
      réellement observées ») : avant le lot des manques du juge (05-12-2026), elle était écrite dans la porte seule
      (`JUGER_UNE_FICHE._hasard`, une lambda) ; la moulinette en a besoin à son tour pour le côté 70 % du tableau
      « D'OÙ VIENT LE GAIN », joué DES DEUX CÔTÉS de la coupure.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._hasard` (les 30 %) ; `JOUER_LES_VERSIONS.origine_du_gain_70` (les 70 %,
      cours COUPÉS) ; l'épreuve tests/EPREUVES_DES_MANQUES_DU_JUGE_Sam_05-12-2026.py (M5) et celle du lot A (P5).
    ③ ENTRÉE — `juge` : le module JUGE_DES_STRATEGIES de l'appelant (il porte `jouer_une_entree` ; passé en paramètre
      comme pour `mecanique_du_tirage`) · `cours` : {clé : séances} · `mod_pos` : le module des positions ·
      `lecture` : la lecture du lecteur unique, ou None · `recu` : le reçu du jeu, ou None · `achat` : l'achat à prix fixé
      de la version, ou None (A-1666) : les achats rejoués sont les vrais, donc au même prix · `memoire` : None (aucune,
      le juge) ou un dictionnaire que l'appelant garde d'une version à l'autre (la moulinette, 30-12-2026).
    ④ CONDITIONS D'ENTRÉE — `v` est une clé de `cours` à l'appel de `revendre`. Une `memoire` servie avec d'autres `cours`,
      `lecture`, `recu`, modules ou tables (frais, taxe, dividendes) lève ValueError.
    ⑤ SORTIE — UNE valeur : la fonction `revendre(v, j, d)` → l'opération au GAIN JUGÉ
      (`MODULE_JUGEMENT.operation_au_gain_juge`, glissement payé), ou None.
      [rend: 1]
    ⑥ TRAITEMENT — `juge.jouer_une_entree(v, cours[v], j, float("inf"), COMMUN.STOP_AUCUN, d, mod_pos, lecture, None,
      recu)` : un objectif infini (qu'aucun prix n'atteint), aucun stop, l'échéance de d séances, le barème des
      verdicts (None) ; puis `operation_au_gain_juge`. AVEC `memoire` : le GAIN de (v, j, d) est retenu, à la case du prix
      d'achat fixé et du barème (rien d'autre de la version n'entre dans ce calcul), et la
      fonction rendue rend {« net » : ce gain}, la seule case que lit `MODULE_JUGEMENT._etalon_revente` ; garder l'opération entière prendrait bien plus de mémoire vive.
    ⑦ UNITÉ — Euros pour 100 000 € par opération ; séances pour d.
    ⑧ POURQUOI — Le texte de la lambda de la porte, déplacé tel quel : la MÊME mécanique que la stratégie, au MÊME gain
      jugé (réunion 2, lot A × lot V, A-1068 (c)). `COMMUN` est importé PAR SON NOM, comme le fait MODULE_POSITIONS
      (une autre copie du module ne porterait pas le même objet `STOP_AUCUN`).
    ⑨ CE QUI CLOCHE — La revente se fait à la CLÔTURE de la d-ième séance ; une vente sur signal ou sur un saut se fait à son
      OUVERTURE : une demi-séance d'écart, non mesurée (A-645). · `juge.jouer_une_entree` est lu À L'APPEL de `revendre` (pas à la création) : un remplacement fait
      entre les deux est vu — c'est ce que fait l'épreuve P5 du lot A.
    ⑩ EFFET — `revendre` exécute le module des positions.
    ⑪ TERMINAISON — Rend la main ; `revendre` rend la main (la mécanique du juge est bornée par l'échéance et les
      séances).
      [sort: non]
    """
    import COMMUN

    def revendre(v, j, d):
        """Rend la revente au hasard de l'achat (v, j) à la d-ième séance, au gain jugé, ou None.

        ① RÔLE — Une revente de la revente au hasard.
        ② CONTEXTE D'APPEL — `MODULE_JUGEMENT._etalon_revente`, une fois par (v, j, d) non encore en cache.
        ③ ENTRÉE — `v` : clé de la valeur · `j` : rang de la séance d'achat · `d` : la durée tirée, en séances.
        ④ CONDITIONS D'ENTRÉE — `v` est une clé de `cours`.
        ⑤ SORTIE — UNE valeur : l'opération (dictionnaire, `net` = gain jugé) ou None.
          [rend: 1]
        ⑥ TRAITEMENT — ⑥ de `mecanique_de_la_revente`.
        ⑦ UNITÉ — Euros.
        ⑧ POURQUOI — ⑧ de `mecanique_de_la_revente`.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Exécute le module des positions.
        ⑪ TERMINAISON — Rend la main, ou lève ce que lève `jouer_une_entree` (RegardNonInscrit sans reçu dans la
          fenêtre du regard unique).
          [sort: non]
        """
        return J.operation_au_gain_juge(
            juge.jouer_une_entree(v, cours[v], j, float("inf"), COMMUN.STOP_AUCUN, d, mod_pos, lecture, None, recu,
                                  **({} if achat is None else {"achat": achat})))

    if memoire is None:
        return revendre
    # tout ce que lit une revente : les objets eux-mêmes sont gardés, un numéro d'objet libéré peut resservir à un autre
    contexte = (juge, cours, mod_pos, lecture, recu) + mod_pos.tables_du_gain()
    vu = memoire.setdefault(MEMOIRE_DU_CONTEXTE, contexte)
    if any(a is not b for a, b in zip(vu, contexte)):
        raise ValueError("mecanique_de_la_revente : la mémoire a servi à d'autres cours, une autre lecture, un autre reçu, un "
                         "autre module ou d'autres tables (frais, taxe, dividendes) : elle ne vaut que pour un jeu de données")
    gains = memoire.setdefault((achat, mod_pos.BAREME_DES_VERDICTS), {})

    def revendre_une_fois(v, j, d):
        """Rend le gain de `revendre(v, j, d)`, calculé une seule fois.

        ① RÔLE — Resservir à une version la revente déjà chiffrée pour une autre.
        ② CONTEXTE D'APPEL — `MODULE_JUGEMENT._etalon_revente`, à la place de `revendre`, quand la moulinette donne `memoire`.
        ③ ENTRÉE — `v`, `j`, `d` : ceux de `revendre`, transmis tels quels.
        ④ CONDITIONS D'ENTRÉE — Celles de `revendre`.
        ⑤ SORTIE — UNE valeur : {« net » : gain jugé}, ou None.
          [rend: 1]
        ⑥ TRAITEMENT — Chercher le gain ; sinon appeler `revendre` et le ranger. Au-delà de REVENTES_RETENUES_AU_PLUS, vider.
        ⑦ UNITÉ — Euros.
        ⑧ POURQUOI — ⑥ de `mecanique_de_la_revente`.
        ⑨ CE QUI CLOCHE — Un cours modifié SUR PLACE n'est pas vu : l'ancien gain sort. La moulinette n'en modifie aucun
          pendant un passage. La borne vaut pour chaque prix d'achat fixé, pas pour leur somme.
        ⑩ EFFET — Remplit la mémoire.
        ⑪ TERMINAISON — Celle de `revendre` ; un refus n'est pas retenu.
          [sort: non]
        """
        question = (v, j, d)
        if question not in gains:
            o = revendre(v, j, d)
            if len(gains) >= REVENTES_RETENUES_AU_PLUS:
                gains.clear()
            gains[question] = None if o is None else o["net"]
        net = gains[question]
        return None if net is None else {"net": net}

    return revendre_une_fois


def types_sans_operation(rendu):
    """Rend les types de marché où la version n'a aucune opération : rien à tirer, affiché.

    ① RÔLE — Garder l'information qu'un type n'a jamais été éprouvé (A-1113, même logique : « il est simplement
      affiché »).
    ② CONTEXTE D'APPEL — `controle_2`.
    ③ ENTRÉE — `rendu` : un rendu de `tirer_le_jour_au_hasard`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste, dans l'ordre de `MODULE_QUAND_JOUER.TYPES_DE_MARCHE`, des types sans opération.
      [rend: 1]
    ⑥ TRAITEMENT — les types de `QJ.TYPES_DE_MARCHE` absents d'`operations_par_type` (tous si la case manque).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un type sans opération ne se tire pas ; le taire laisserait croire que la version y a été éprouvée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    par = rendu.get("operations_par_type") if isinstance(rendu, dict) else None
    par = par if isinstance(par, dict) else {}
    return [t for t in QJ.TYPES_DE_MARCHE if not par.get(t)]


def largeur_du_filtre_large(racine):
    """Lit la largeur du filtre large des 70 % aux seuils en attente ; None tant qu'elle n'est pas fixée.

    ① RÔLE — Lire, jamais écrire, la barre du filtre large (A-1081).
    ② CONTEXTE D'APPEL — `controle_2` sur les 70 %, quand l'appelant ne la passe pas.
    ③ ENTRÉE — `racine` : la racine d'un dépôt ou d'une copie.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la largeur (une probabilité dans ]0, 1[) ou None, et la raison (vide si la largeur est
      rendue).
      [rend: 2]
    ⑥ TRAITEMENT — `MODULE_JUGEMENT.table_des_seuils_en_attente(racine)` puis `seuil_de_la_loi` sur
      `hasard_filtre_large_70` ; depuis le lot E4-2 (05-12-2026), une valeur lue hors de ]0, 1[ est refusée (None et la
      raison) : la table ne connaît pas le domaine de cette clé (`DOMAINES_DES_CLES_DE_LA_TABLE` la lit « positif »), et
      une largeur de 1 ou plus ne filtre rien.
    ⑦ UNITÉ — Une probabilité.
    ⑧ POURQUOI — A-1081 : « la largeur du filtre des 70 % est à fixer par programme et à éprouver par simulation
      (fausses stratégies sans avantage) avant de servir ». Elle ne s'invente pas dans le code (R-728, R-754). A-1301
      (Jean-Luc, 05-12-2026 vers 01h05) : sa VALEUR est calculée par le banc (`BANC_DES_STRATEGIES_SIMULEES
      --fixer-la-largeur`), seul écrivain de la ligne.
    ⑨ CE QUI CLOCHE — Depuis le lot E4-2 la ligne existe et porte « EN ATTENTE DU BANC (A-1301) » : `seuil_de_la_loi` la
      refuse (« n'est pas un nombre ») ; le filtre reste INCONNU et le tri s'arrête (code 1) tant que le banc n'a pas
      écrit la valeur.
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        table = J.table_des_seuils_en_attente(racine)
    except (OSError, ValueError) as ex:
        return None, "seuils en attente illisibles : %s" % ex
    if not isinstance(table, dict) or CLE_DU_FILTRE_LARGE not in table:
        return None, ("largeur du filtre large des 70 %% non fixée (ligne « %s » absente) : « à fixer par programme "
                      "et à éprouver par simulation (fausses stratégies sans avantage) avant de servir » (A-1081)"
                      % CLE_DU_FILTRE_LARGE)
    largeur, raison = J.seuil_de_la_loi(table, CLE_DU_FILTRE_LARGE)
    if largeur is not None and not 0.0 < largeur < 1.0:
        return None, "largeur du filtre large %r hors de ]0, 1[ : refusée (A-1301)" % (largeur,)
    return largeur, raison


def mesurer_le_hasard(ops, rendu, calculer=True):
    """Lit la mesure du hasard à météo égale, avec ses gardes, sans la juger à une barre.

    ① RÔLE — La MESURE du contrôle 2 « mieux que le hasard », séparée du jugement (superviseur R-759 du 05-12-2026, condition ① : la
      moulinette doit ÉCRIRE p sans connaître la barre).
    ② CONTEXTE D'APPEL — `controle_2` ; `JOUER_LES_VERSIONS.condition_e4_2_70` (la case `p_hasard_70`) ;
      `BANC_DES_STRATEGIES_SIMULEES._jouer_une_idee` ; `BANC_DES_TRICHEURS.taux_du_controle_2` ; les épreuves.
    ③ ENTRÉE — `ops` : les opérations réelles de la version (case `date_signal`) · `rendu` : celui de `tirer_le_jour_au_hasard` sur ces mêmes
      opérations · `calculer` : faux pour ne rendre que les cases affichées (raison « non calculé »).
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `date_signal`.
    ⑤ SORTIE — UNE valeur : {valeur : p ou None ; tirages : toujours None, rien n'est tiré ; raison : vide si p vaut preuve, sinon la garde qui
      l'empêche ; cases : les cases affichées par `controle_2`}.
      [rend: 1]
    ⑥ TRAITEMENT — ① exclure et compter les opérations un jour SANS TYPE (A-1117, A-1118 (a)) ; compter celles un jour ABSENT du découpage
      (A-1118 (b)) · ② dans cet ordre, rendre une raison si : aucune opération ne reste ; le rendu ne vient pas de la comparaison à météo égale
      (un rendu tiré au sort est refusé) ; une opération tombe un jour absent ; le calcul est impossible, ou n'a pas comparé toutes les
      opérations ; il ne prouve rien (achat à prix fixé, actions trop remuantes : A-1668) ; p n'est pas une
      probabilité · ③ sinon p.
    ⑦ UNITÉ — p : une probabilité.
    ⑧ POURQUOI — R-708 : une seule mesure, lue par le juge (30 %), la moulinette et le banc (70 %).
    ⑨ CE QUI CLOCHE — Quand le contrôle ne prouve rien, la note et p restent dans la case `a_meteo_egale` : affichées, jamais jugées.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = rendu if isinstance(rendu, dict) else {}
    meteo = r.get("a_meteo_egale")
    sans_type, absents = r.get("signaux_sans_type"), r.get("signaux_absents_du_decoupage")
    absentes = exclues = None
    if isinstance(absents, (list, tuple)):
        dates = set(absents)
        absentes = sum(1 for o in (ops or []) if o.get("date_signal") in dates)
    if isinstance(sans_type, (list, tuple)):
        dates = set(sans_type)
        gardees = [o for o in (ops or []) if o.get("date_signal") not in dates]
        exclues, ops = len(ops or []) - len(gardees), gardees
    cases = {"types_sans_operation": types_sans_operation(rendu),
             "operations_par_type": r.get("operations_par_type"),
             "operations_sans_type": r.get("operations_sans_type"),
             "operations_exclues_sans_type": exclues,
             "operations_absentes_du_decoupage": absentes,
             "operations_de_la_version": len(ops or []),
             "tirages": r.get("n_tirages", 0),
             "a_meteo_egale": meteo}

    def fin(raison, p=None):
        """Rend la mesure : p et sa raison, avec les cases affichées.

        ① RÔLE — Écrire la sortie en un seul endroit, pour que chaque sortie porte les mêmes cases.
        ② CONTEXTE D'APPEL — `mesurer_le_hasard`, à chacune de ses sorties.
        ③ ENTRÉE — `raison` : la garde qui empêche p de valoir preuve, ou un texte vide · `p` : la probabilité, ou None.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le dictionnaire décrit au ⑤ de `mesurer_le_hasard`.
          [rend: 1]
        ⑥ TRAITEMENT — réunir p, la raison et les cases ; `tirages` vaut toujours None.
        ⑦ UNITÉ — p : une probabilité.
        ⑧ POURQUOI — Rien n'est tiré à météo égale (A-1668) : la case `tirages` reste, vide, pour ses lecteurs.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return {"valeur": p, "tirages": None, "raison": raison, "cases": cases}

    if not calculer:
        return fin("non calculé")
    if not ops:
        return fin("aucune opération")
    if not isinstance(meteo, dict):
        return fin("le hasard reçu n'est pas une comparaison à météo égale (mode %r) : l'ancien tirage au sort ne décide plus (A-1668)"
                   % (r.get("mode"),))
    if exclues is None or absentes is None:
        return fin("le rendu du hasard ne dit pas quels signaux sont sans type ou absents du découpage (A-1117, A-1118)")
    if absentes:
        return fin("%d opération(s) un jour absent du fichier de l'indice (A-1118) : le contrôle attend l'allongement "
                   "du fichier" % absentes)
    if meteo["impossible"]:
        return fin(meteo["impossible"])
    if meteo["operations_comparees"] != len(ops):
        return fin("à météo égale : %d opérations comparées sur %d" % (meteo["operations_comparees"], len(ops)))
    if meteo["ne_prouve_rien"]:
        return fin(meteo["ne_prouve_rien"])
    p = meteo["p"]
    if isinstance(p, bool) or not isinstance(p, (int, float)) or not 0.0 <= p <= 1.0:      # NaN compris
        return fin("à météo égale : la probabilité reçue n'en est pas une (%r)" % (p,))
    return fin("", p)


def juger_la_barre(p, tirages, seuil):
    """Juge une probabilité à une barre : PASSE si p est STRICTEMENT sous la barre, sinon BLOQUE ; INCONNU si l'un manque.

    ① RÔLE — LA comparaison « p < barre » du hasard et de p70, écrite une fois (R-708 ; superviseur R-759 du 05-12-2026,
      conditions ① et ⑥ : avant ce lot, le banc recopiait `e4["p70"] < s70`).
    ② CONTEXTE D'APPEL — `controle_2` (barre stricte des 30 %, filtre large des 70 %) ; `TRIER_LES_VARIANTES.
      passe_le_critere` (p70 < 1/N et p_hasard_70 < largeur) ; `BANC_DES_STRATEGIES_SIMULEES` ; les épreuves (E1, E5).
    ③ ENTRÉE — `p` : une probabilité ou None · `tirages` : le nombre de tirages qui a donné p (contrôle DÉL-D38), ou
      None quand p ne vient pas de tirages comptés (p70 par rééchantillonnage, dont la résolution est gardée par
      `probabilite_que_le_gain_soit_du_hasard` elle-même) · `seuil` : la barre (probabilité) ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'état (« PASSE », « BLOQUE » ou « INCONNU ») et la raison (vide sauf INCONNU).
      [rend: 2]
    ⑥ TRAITEMENT — ① barre absente → INCONNU · ② p absent → INCONNU · ③ tirages donnés : moins d'un tirage, ou
      1 ÷ tirages ≥ barre → INCONNU (DÉL-D38 : « le nombre de tirages doit être assez grand pour que 1 ÷ (nombre de
      tirages) passe sous la barre ») · ④ p < barre → PASSE, sinon BLOQUE (une p ÉGALE à la barre ne passe pas).
    ⑦ UNITÉ — Probabilités.
    ⑧ POURQUOI — « p70 < 1/N » (A-781, décision de Jean-Luc du 14-11-2026 à 16h52) et « PASSE si p < barre » (contrôle 2)
      sont des inégalités STRICTES ; une seule écriture les garde strictes partout.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if seuil is None:
        return "INCONNU", "barre absente"
    if p is None:
        return "INCONNU", "probabilité non mesurée"
    if tirages is not None:
        if isinstance(tirages, bool) or not isinstance(tirages, int) or tirages < 1:
            return "INCONNU", "nombre de tirages illisible : %r (DÉL-D38)" % (tirages,)
        if 1.0 / tirages >= seuil:
            return "INCONNU", ("%d tirages : 1 ÷ tirages = %.6f ne passe pas sous la barre %.6f (DÉL-D38)"
                               % (tirages, 1.0 / tirages, seuil))
    return ("PASSE" if p < seuil else "BLOQUE"), ""


def controle_2(ops, rendu, part, k=None, table=None, largeur=None, raison_largeur=""):
    """Rend l'état du contrôle 2 « mieux que le hasard » sur les 70 % (filtre large) ou les 30 % (preuve stricte).

    ① RÔLE — Juger la probabilité mesurée à météo égale, à la barre de la partie (A-1081) ; afficher les types sans opération. C'est la
      composition de `mesurer_le_hasard` (la mesure) et de `juger_la_barre` (la comparaison).
    ② CONTEXTE D'APPEL — Le juge : `MODULE_JUGEMENT.grille_de_validation`, contrôle ⑥, `part="30"` (branché à la
      réunion I1 du 28-11-2026) ; le banc ; les épreuves. La moulinette (étape 4) ne l'appelle PAS : elle écrit p par
      `mesurer_le_hasard` et le tri le juge par `juger_la_barre` (A-1301).
    ③ ENTRÉE — `ops` : les opérations réelles (case `net`, en euros) · `rendu` : celui de `tirer_le_jour_au_hasard`
      sur ces mêmes opérations · `part` : « 70 » ou « 30 » · `k` : le nombre d'essais de
      `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.compter_les_essais` (clé « k »), exigé sur les 30 % · `table` : la table de
      la loi (`MODULE_JUGEMENT.table_de_la_loi`), exigée sur les 30 % · `largeur` : la barre du filtre large (de
      `largeur_du_filtre_large`), exigée sur les 70 % ; `raison_largeur` : la raison rendue avec une largeur None.
    ④ CONDITIONS D'ENTRÉE — `part` hors de {« 70 », « 30 »} lève ValueError.
    ⑤ SORTIE — UNE valeur : un dictionnaire {etat : PASSE, BLOQUE ou INCONNU ; valeur : p ou None ; seuil ; raison ; barre : « filtre
      large (70 %) » ou « preuve stricte 0,05 ÷ k (30 %) »}, et les cases de `mesurer_le_hasard` (dont `a_meteo_egale` : la note, ce
      qu'elle juge, ses limites, ses avertissements).
      [rend: 1]
    ⑥ TRAITEMENT — ① la barre : sur les 30 %, `seuil_de_la_loi(table, "seuil_du_hasard", k)` ; sur les 70 %, `largeur` ; absente →
      INCONNU · ② `mesurer_le_hasard` · ③ sur les 30 %, un rendu sans l'historique du réglage → INCONNU · ④ une raison → INCONNU · ⑤
      `juger_la_barre` : PASSE si p < barre, sinon BLOQUE. Rien n'étant tiré, ni le plafond des tirages (A-1133), ni DÉL-D38, ni la règle
      des placements (A-1471) n'ont plus d'objet ici.
    ⑦ UNITÉ — p et barres sont des probabilités ; gains en EUROS.
    ⑧ POURQUOI — Deux barres (A-1081) : sur les 70 %, une barre stricte éliminerait de vraies bonnes versions avant le
      juge ; sur les 30 %, la preuve stricte est la seule qui décide. 0,05 ÷ k sur les 30 % (A-1070, A-1095 corrigée).
    ⑨ CE QUI CLOCHE — Un achat à prix fixé, ou des actions trop remuantes, rendent INCONNU : la version ne peut donc jamais être « Validée »
      grâce à ce contrôle (A-1668).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if part not in ("70", "30"):
        raise ValueError("controle_2 : part « 70 » ou « 30 », reçu %r" % (part,))
    barre = "filtre large (70 %)" if part == "70" else "preuve stricte 0,05 ÷ k (30 %)"
    if part == "30":
        seuil, r = J.seuil_de_la_loi(table, CLE_DU_SEUIL_STRICT, k)
    else:
        seuil, r = largeur, (raison_largeur or "largeur du filtre large non fournie (A-1081)")
    # une barre absente rend INCONNU avant toute mesure : seules les cases sont lues
    mesure = mesurer_le_hasard(ops, rendu, calculer=False)

    def fin(etat, raison="", valeur=None, seuil=None):
        """Rend le dictionnaire de sortie du contrôle.

        ① RÔLE — Écrire la sortie en un seul endroit, pour que chaque sortie porte les mêmes cases.
        ② CONTEXTE D'APPEL — `controle_2`, à chacune de ses sorties.
        ③ ENTRÉE — `etat` : PASSE, BLOQUE ou INCONNU · `raison` · `valeur` : p ou None · `seuil` : la barre ou None.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le dictionnaire décrit au ⑤ de `controle_2`.
          [rend: 1]
        ⑥ TRAITEMENT — réunir les quatre cases reçues, la barre et les cases de la mesure.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Une sortie qui oublierait les types sans opération les tairait (A-1113).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return {"etat": etat, "valeur": valeur, "seuil": seuil, "raison": raison, "barre": barre, **mesure["cases"]}

    if seuil is None:
        return fin("INCONNU", r)
    mesure = mesurer_le_hasard(ops, rendu)
    meteo = mesure["cases"].get("a_meteo_egale")
    if part == "30" and isinstance(meteo, dict) and not meteo["historique_du_reglage"]:
        # contre-expertise du 28-12-2026 : à l'examen, la moyenne des séances passées part du début du réglage, jamais de zéro
        return fin("INCONNU", "à météo égale : à l'examen, il faut l'historique du réglage (A-1668)", seuil=seuil)
    if mesure["raison"]:
        return fin("INCONNU", mesure["raison"], seuil=seuil)
    etat, r_b = juger_la_barre(mesure["valeur"], mesure["tirages"], seuil)
    return fin(etat, r_b, valeur=mesure["valeur"], seuil=seuil)
