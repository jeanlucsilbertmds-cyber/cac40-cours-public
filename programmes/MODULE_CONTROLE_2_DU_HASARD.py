#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MODULE_CONTROLE_2_DU_HASARD — Sam 28-11-2026 (Paris), lot W2a du plan R505. SIMULATION UNIQUEMENT : aucun ordre réel.

À QUOI SERT CE MODULE, EN FRANÇAIS SIMPLE. Gagner ne suffit pas : en marché qui monte, presque tout achat gagne. Le
contrôle 2 de la loi R-505 version 2 demande si la version CHOISIT mieux que le hasard : pour chaque vrai achat, des
achats imaginaires — une action et un jour tirés au hasard parmi les jours du MÊME TYPE DE MARCHÉ, MESURÉ LE JOUR MÊME,
mêmes sorties, mêmes frais — et l'on compte la part des tirages qui font aussi bien ou mieux (exemple de la loi :
3 sur 1 000 → 0,3 %). Depuis A-1380 ③ (Jean-Luc, 10-12-2026 à 18h44), le hasard se tire PAR JOURNÉE D'ACHAT : les
vrais achats d'une même date de signal sont remplacés ensemble par autant d'actions différentes achetées un même jour
du même type (le tirage vit dans `MODULE_JUGEMENT.etalon_hasard`). Depuis A-1471 (Jean-Luc, 13-12-2026 à 12h51, « 1 »),
il se tire par MOTIF DÉCALÉ : les vrais achats dont les détentions se chevauchent ou se touchent (une GRAPPE) sont
déplacés ENSEMBLE, en gardant leurs écarts de jours, vers un départ du type de marché de leur PREMIER jour, et chaque
action distincte de la grappe est remplacée par une action tirée sans remise. Raison : tirés jour par jour, des achats
de plusieurs jours de suite faisaient valider à tort 14,5 % à 22,5 % des stratégies sans talent au seuil de 5 %.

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
  sous 0,05 ÷ k », sinon le contrôle est INCONNU (DÉL-D38).

LE TIRAGE N'EST PAS RECOPIÉ : c'est celui du juge, `MODULE_JUGEMENT.etalon_hasard`, en mode « meme_type » (ajouté par
ce lot), avec la mécanique d'achat-sortie de la stratégie (`entree`) et sa règle d'achat (`admis`) que passe le juge.
La part des tirages battus est `MODULE_JUGEMENT.p_du_hasard`.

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
import CONTRATS_DES_FICHIERS as CT  # noqa: E402  le nom de la case des grappes non placées (superviseur 17-12-2026, A2)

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


def nombre_de_tirages(seuil):
    """Rend le plus petit nombre de tirages dont l'inverse passe sous le seuil.

    ① RÔLE — Dire combien de tirages il faut pour que le contrôle puisse conclure (loi R-505 v2, étape 5 : « 1 ÷
      (nombre de tirages) passe sous 0,05 ÷ k », sinon INCONNU, DÉL-D38).
    ② CONTEXTE D'APPEL — `tirer_le_jour_au_hasard`, quand l'appelant ne fixe pas le nombre ; `controle_2` (le plafond) ;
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
      28-11-2026 à 22h57 : 1 000 000, au-delà INCONNU) est confronté par `plafond_des_tirages`, dans `controle_2` et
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
    ⑨ CE QUI CLOCHE — ① `controle_2` et `juger_la_barre` exigent encore le seul minimum (DÉL-D38) : un rendu tiré sans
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
    ② CONTEXTE D'APPEL — `controle_2` ; `JUGER_UNE_FICHE._hasard`, avant de tirer ; les épreuves.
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


def tirer_le_jour_au_hasard(ops, cours, univers, entree, admis, periode, decoupage, n_tirages, graine=None):
    """Tire, pour chaque vrai achat, des achats au hasard dans le même type de marché mesuré le jour même.

    ① RÔLE — Fabriquer la distribution du hasard du contrôle 2 (A-1072, A-1105), par le tirage du juge : PAR MOTIF
      DÉCALÉ depuis A-1471 (13-12-2026 ; avant : par journée d'achat, A-1380 ③ du 10-12-2026). Chaque grappe de la
      version (achats dont les détentions réelles se chevauchent) est décalée en bloc vers un départ du type de marché
      de son premier jour, ses actions permutées (fiche de `MODULE_JUGEMENT._tirer_le_motif_decale`).
    ② CONTEXTE D'APPEL — `controle_2` ; les épreuves du lot W2a. À venir : le juge (30 %) et la moulinette (70 %), au
      branchement (A-1067).
    ③ ENTRÉE — `ops` : les opérations réelles de la version (cases `date_signal`, `net`, et depuis A-1471
      `date_sortie` et `valeur`, qui forment les grappes) · `cours`, `univers`,
      `entree`, `admis`, `periode` : comme pour `MODULE_JUGEMENT.etalon_hasard` (la mécanique et la règle d'achat du
      juge, `JUGE_DES_STRATEGIES.jouer_une_entree` et `achat_admis`) · `decoupage` : un `MODULE_QUAND_JOUER.Decoupage`
      du jour même, en pratique `QJ.decoupage_par_defaut(racine)` · `n_tirages` : un entier ≥ 1 · `graine` : None pour
      la graine du juge (`MODULE_JUGEMENT.GRAINE`).
    ④ CONDITIONS D'ENTRÉE — `decoupage.jour_meme` vrai, sinon ValueError (levée par `etalon_hasard`).
    ⑤ SORTIE — UNE valeur : le rendu d'`etalon_hasard` en mode « meme_type » (seize cases, ou deux si rien n'est tiré).
      [rend: 1]
    ⑥ TRAITEMENT — appel d'`etalon_hasard(mode="meme_type")` ; objectif, stop, horizon et module des positions ne sont
      pas lus par l'étalon (ils voyagent dans `entree`), d'où None.
    ⑦ UNITÉ — Gains en EUROS.
    ⑧ POURQUOI — Un seul tirage dans le dépôt (R-708) : le juge et ce contrôle tirent de la même façon.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux d'`entree` (le module des positions).
    ⑪ TERMINAISON — Rend la main ; le nombre d'appels à `entree` est borné par n_tirages × nombre d'opérations.
      [sort: non]
    """
    return J.etalon_hasard(ops, cours, univers, None, None, None, None, mode="meme_type", n_tirages=n_tirages,
                           graine=J.GRAINE if graine is None else graine, entree=entree, admis=admis,
                           periode=periode, decoupage=decoupage)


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


def mecanique_de_la_revente(juge, cours, mod_pos, lecture=None, recu=None, achat=None):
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
      de la version, ou None (A-1666) : les achats rejoués sont les vrais, donc au même prix.
    ④ CONDITIONS D'ENTRÉE — `v` est une clé de `cours` à l'appel de `revendre`.
    ⑤ SORTIE — UNE valeur : la fonction `revendre(v, j, d)` → l'opération au GAIN JUGÉ
      (`MODULE_JUGEMENT.operation_au_gain_juge`, glissement payé), ou None.
      [rend: 1]
    ⑥ TRAITEMENT — `juge.jouer_une_entree(v, cours[v], j, float("inf"), COMMUN.STOP_AUCUN, d, mod_pos, lecture, None,
      recu)` : un objectif infini (qu'aucun prix n'atteint), aucun stop, l'échéance de d séances, le barème des
      verdicts (None) ; puis `operation_au_gain_juge`.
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

    return revendre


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
    """Mesure p, la part des tirages du jour au hasard qui font aussi bien que la version, sans la juger à une barre.

    ① RÔLE — La MESURE du contrôle 2 « mieux que le hasard », séparée du jugement (superviseur R-759 du 05-12-2026,
      condition ① : avant ce lot, `controle_2` rendait INCONNU AVANT de calculer p dès que la barre manquait ; la
      moulinette, qui doit ÉCRIRE p sans connaître la largeur, ne pouvait pas l'obtenir sans passer une largeur
      factice — une rustine). Toutes les gardes d'avant y sont, dans le même ordre.
    ② CONTEXTE D'APPEL — `controle_2` ; `JOUER_LES_VERSIONS.condition_e4_2_70` (la case `p_hasard_70`) ;
      `BANC_DES_STRATEGIES_SIMULEES._jouer_une_idee` ; les épreuves (E1).
    ③ ENTRÉE — `ops` : les opérations réelles de la version (cases `date_signal`, `net` en euros) · `rendu` : celui de
      `tirer_le_jour_au_hasard` sur ces mêmes opérations · `calculer` : vrai par défaut ; faux pour ne rendre que les
      cases affichées (raison « non calculé »), sans garde ni p — ce que `controle_2` affiche quand la barre manque,
      comme avant le lot E4-2 (il ne calculait rien alors).
    ④ CONDITIONS D'ENTRÉE — Chaque opération porte `date_signal` et, si le rendu passe les gardes, `net`.
    ⑤ SORTIE — UNE valeur : {valeur : p ou None ; tirages : le nombre de tirages exploités par `p_du_hasard` ou None ;
      raison : vide si p est mesuré, sinon la garde qui l'empêche ; cases : les cases affichées par `controle_2` (les
      types sans opération, les opérations exclues sans type (A-1117), absentes du découpage (A-1118 (b)), les achats
      tirés non terminés, la borne d'A-1128, les opérations comparées, la moyenne par tirage, les tirages du rendu ;
      depuis A-1471 : les opérations sans départ, l'étendue de la plus longue grappe, `placements_log10` ; depuis le
      17-12-2026 : CT.CASE_SANS_ACTIONS_PERMISES)}.
      [rend: 1]
    ⑥ TRAITEMENT — ① compter les opérations un jour ABSENT du découpage (A-1118 (b)), AVANT l'exclusion · ② exclure les
      opérations un jour SANS TYPE (A-1117, A-1118 (a)), compter les exclues · ③ dans cet ordre, rendre une raison si :
      aucune opération ne reste ; le rendu n'est pas tiré dans le même type (mode autre que « meme_type ») ; il ne dit
      pas ses signaux sans type ; il ne dit pas ses signaux absents du découpage ; une opération tombe un jour absent
      (A-1118 (b), Jean-Luc 28-11-2026 à 15h48) ; il ne dit pas la borne d'A-1128 ; la borne n'est pas nulle (A-1128,
      Jean-Luc 28-11-2026 à 19h30) ; `operations_sans_depart` n'est pas nul (A-1471,
      Jean-Luc 13-12-2026 à 12h51 : une grappe trop longue pour être décalée rend INCONNU, jamais « réussi ») ;
      la case CT.CASE_SANS_ACTIONS_PERMISES n'est pas nulle (superviseur R-759 du 17-12-2026, A2 : une grappe non
      placée faute d'actions permises, jamais retirée en silence) ; une
      opération typée n'a rien à tirer dans son type (DÉL-D26) · ④ sinon p par
      `MODULE_JUGEMENT.p_du_hasard` sur le gain net des opérations GARDÉES.
    ⑦ UNITÉ — p : une probabilité ; gains en EUROS.
    ⑧ POURQUOI — R-708 : une seule mesure, lue par le juge (30 %), la moulinette et le banc (70 %).
    ⑨ CE QUI CLOCHE — ① La garde « aucune opération après l'exclusion » d'avant ce lot n'était jamais atteinte (la
      première garde « aucune opération » porte déjà sur les opérations GARDÉES) : elle est retirée, sans effet — le
      témoin figé d'E1 le prouve (263 cas, mêmes sorties). ② RÉPARÉ LE 10-12-2026 (A-1380 ③) : le tirage par opération
      indépendante était indulgent quand les achats sont groupés (économètre, /tmp/eco3/sim_c2.py : seuil 5 % → 15 à
      22 % de rejets à tort ; reproduit sur ce code avant la réparation : 0,120 et 0,237 avec 5 et 10 achats par
      journée) ; l'étalon tire désormais par JOURNÉE d'achat (après : 0,030 et 0,070). ③ RÉPARÉ LE 13-12-2026
      (A-1471) : les journées CONSÉCUTIVES restaient tirées indépendamment (économètre neuf du 13-12-2026 : 14,5 % à
      22,5 % de rejets à tort au seuil de 5 %) ; l'étalon tire désormais par MOTIF DÉCALÉ
      (`MODULE_JUGEMENT._tirer_le_motif_decale`), calibré au dépôt par tests/EPREUVES_DU_MOTIF_DECALE_Dim_13-12-2026.py
      (E1). Le type de marché n'est plus respecté que pour le PREMIER jour de chaque grappe (choix de Jean-Luc).
      ④ Un rendu SANS la case `operations_sans_depart` passe la garde d'A-1471 (les rendus fabriqués à la main des
      épreuves d'avant) : `etalon_hasard` la rend toujours en mode « meme_type », mais un appelant qui fabriquerait
      son propre rendu y échapperait. ⑤ De même pour CT.CASE_SANS_ACTIONS_PERMISES (17-12-2026).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    sans = types_sans_operation(rendu)
    sans_type = (rendu or {}).get("signaux_sans_type") if isinstance(rendu, dict) else None
    absents = (rendu or {}).get("signaux_absents_du_decoupage") if isinstance(rendu, dict) else None
    # A-1118 (b) (décision de Jean-Luc du 28-11-2026 à 15h48, « 1 ») : une opération dont le jour MANQUE dans le
    # découpage (fichier de l'indice trop court) rend le contrôle INCONNU ; compté AVANT l'exclusion d'A-1118 (a)
    absentes = None
    if isinstance(absents, (list, tuple)):
        _abs = set(absents)
        absentes = sum(1 for o in (ops or []) if o.get("date_signal") in _abs)
    exclues = None
    if isinstance(sans_type, (list, tuple)):
        # A-1117 : une opération au jour SANS TYPE mesuré le jour même est EXCLUE du contrôle, et comptée (affichée)
        dates_sans_type = set(sans_type)
        gardees = [o for o in (ops or []) if o.get("date_signal") not in dates_sans_type]
        exclues = len(ops or []) - len(gardees)
        ops = gardees
    cases = {"types_sans_operation": sans,
             "operations_par_type": (rendu or {}).get("operations_par_type"),
             "operations_sans_type": (rendu or {}).get("operations_sans_type"),
             "operations_exclues_sans_type": exclues,
             "operations_absentes_du_decoupage": absentes,
             # D4 du relecteur neuf de I1FIX (lot I1FIX2) : le nombre « compté à part » est AFFICHÉ, jusqu'au verdict
             "achats_tires_non_termines": (rendu or {}).get("achats_tires_non_termines"),
             # A-1128 (décision de Jean-Luc du 28-11-2026 à 19h30) : la borne, et la mesure demandée — le nombre moyen
             # d'opérations d'un tirage à côté de celui de la version (opérations gardées, après l'exclusion d'A-1117)
             "operations_sans_achat_termine": (rendu or {}).get("operations_sans_achat_termine"),
             # superviseur R-759 du 17-12-2026, A2 : les grappes non placées faute d'actions permises, AFFICHÉES
             CT.CASE_SANS_ACTIONS_PERMISES: (rendu or {}).get(CT.CASE_SANS_ACTIONS_PERMISES),
             # A-1471 (Jean-Luc, 13-12-2026 à 12h51) : les opérations des grappes sans départ possible (trop longues)
             "operations_sans_depart": (rendu or {}).get("operations_sans_depart"),
             "etendue_max_du_motif": (rendu or {}).get("etendue_max_du_motif"),
             # A-1471 (Jean-Luc, 13-12-2026 à 14h24) : le nombre de placements distincts, en logarithme décimal
             "placements_log10": (rendu or {}).get("placements_log10"),
             "operations_de_la_version": len(ops or []),
             "operations_moyennes_par_tirage": (rendu or {}).get("operations_moyennes_par_tirage"),
             "tirages": (rendu or {}).get("n_tirages", 0)}

    def fin(raison, p=None, n_t=None):
        """Rend la mesure.

        ① RÔLE — Écrire la sortie de la mesure en un seul endroit.
        ② CONTEXTE D'APPEL — `mesurer_le_hasard`, à chacune de ses sorties.
        ③ ENTRÉE — `raison` (vide si mesuré) · `p` · `n_t` : tirages exploités.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le dictionnaire décrit au ⑤ de `mesurer_le_hasard`.
          [rend: 1]
        ⑥ TRAITEMENT — réunir.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Chaque sortie porte les mêmes cases.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        return {"valeur": p, "tirages": n_t, "raison": raison, "cases": cases}

    if not calculer:
        return fin("non calculé")
    if not ops:
        return fin("aucune opération")
    if isinstance(rendu, dict) and rendu.get("non_mesure"):   # l'étalon dit pourquoi il n'a rien tiré (A-1666)
        return fin(rendu["non_mesure"])
    if not isinstance(rendu, dict) or (rendu.get("mode") is not None and rendu.get("mode") != "meme_type"):
        return fin("le hasard reçu n'est pas tiré dans le même type de marché (mode %r)" % ((rendu or {}).get("mode"),))
    if rendu.get("operations_sans_depart") and rendu.get("signaux_sans_type") is None:
        # A-1471 : aucune grappe tirable (toutes trop longues) — l'étalon rend la cause sans les autres cases
        return fin("%d opération(s) dans une grappe sans départ possible — trop longue pour être décalée vers un "
                   "départ du même type de marché, ou plus d'actions distinctes que l'univers (A-1471) : la plus "
                   "longue grappe dure %s séances" % (rendu["operations_sans_depart"],
                                                                         rendu.get("etendue_max_du_motif")))
    if exclues is None:
        return fin("le rendu du hasard ne dit pas quels signaux sont sans type (`signaux_sans_type`) : l'exclusion "
                   "d'A-1117 ne peut pas se faire")
    if absentes is None:
        return fin("le rendu du hasard ne dit pas quels signaux manquent au découpage (`signaux_absents_du_decoupage`) "
                   ": A-1118 (b) ne peut pas se vérifier")
    if absentes:
        return fin("%d opération(s) un jour absent du fichier de l'indice (A-1118) : le contrôle attend l'allongement "
                   "du fichier" % absentes)
    if rendu.get("operations_sans_achat_termine") is None:
        return fin("le rendu du hasard ne dit pas combien d'opérations n'ont trouvé aucun achat qui se termine "
                   "(`operations_sans_achat_termine`) : la borne d'A-1128 ne peut pas se vérifier")
    if rendu["operations_sans_achat_termine"]:
        return fin("%d opération(s) tirée(s) dans un type de marché qui n'a plus aucun achat qui se termine avant la fin "
                   "des données (A-1128)" % rendu["operations_sans_achat_termine"])
    # superviseur R-759 du 17-12-2026, A2 (délégation de Jean-Luc du 16-12-2026 à 07h22) : une grappe non placée faute
    # d'actions permises rend INCONNU — jamais retirée en silence. Un rendu qui ne dit pas ce nombre (rendus fabriqués
    # à la main des épreuves d'avant) passe cette garde, comme celle d'A-1471 (⑨ ⑤) : `etalon_hasard` la rend toujours
    if rendu.get(CT.CASE_SANS_ACTIONS_PERMISES):
        return fin("%d opération(s) dans une grappe non placée faute d'actions permises : en %d essais, aucun tirage "
                   "d'actions toutes permises (dans l'indice) aux jours de leurs étiquettes (motif décalé d'A-1471 ; "
                   "superviseur R-759 du 17-12-2026, A2)" % (rendu[CT.CASE_SANS_ACTIONS_PERMISES], J.ESSAIS_DU_MOTIF))
    # A-1471 (décision de Jean-Luc du 13-12-2026 à 12h51, « 1 ») : une grappe de la version (achats dont les détentions
    # se chevauchent) trop longue pour être décalée vers un départ du même type rend le contrôle INCONNU — jamais
    # « réussi ». Un rendu qui ne dit pas ce nombre (rendus fabriqués à la main par les épreuves d'avant A-1471) passe
    # cette garde : `etalon_hasard` le rend toujours en mode « meme_type » (⑨ ④ de la fiche)
    if rendu.get("operations_sans_depart"):
        return fin("%d opération(s) dans une grappe sans départ possible — trop longue pour être décalée vers un "
                   "départ du même type de marché, ou plus d'actions distinctes que l'univers (A-1471) : la plus "
                   "longue grappe dure %s séances" % (rendu["operations_sans_depart"],
                                                                         rendu.get("etendue_max_du_motif")))
    if rendu.get("operations_sans_achat_tirable"):
        return fin("%d opération(s) d'un type de marché sans achat tirable dans ce type (DÉL-D26)"
                   % rendu["operations_sans_achat_tirable"])
    p, n_t, r = J.p_du_hasard(math.fsum(o["net"] for o in ops), rendu)
    if p is None:
        return fin(r)
    return fin("", p, n_t)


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


def ecrire_les_placements(log10_placements):
    """Écrit un nombre de placements lisiblement : en entier jusqu'au million, en puissance de 10 au-delà.

    ① RÔLE — L'affichage du nombre de placements distincts du hasard (A-1471, décision de Jean-Luc du 13-12-2026 à
      14h24 : « le verdict affiche le nombre de placements, en puissance de 10 s'il est grand, et la barre »).
    ② CONTEXTE D'APPEL — `juger_les_placements`, `controle_2`.
    ③ ENTRÉE — `log10_placements` : le logarithme décimal du nombre de placements, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte (« 1 024 », « 10^37,2 », ou « inconnu »).
      [rend: 1]
    ⑥ TRAITEMENT — < 6 : arrondi de 10^x en entier, espaces des milliers ; sinon « 10^x » à une décimale.
    ⑦ UNITÉ — Un nombre de placements.
    ⑧ POURQUOI — Le produit des départs dépasse vite tout nombre écrit en clair (20 grappes de 100 départs : 10^40).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if log10_placements is None:
        return "inconnu"
    if log10_placements < 6:
        return "{:,}".format(int(round(10 ** log10_placements))).replace(",", " ")
    return ("10^%.1f" % log10_placements).replace(".", ",")


# Marge de la comparaison des placements, en logarithme décimal (défaut M-1, voir `juger_les_placements` ⑥ ②) :
# absorbe l'erreur d'arrondi de la somme des logarithmes, jamais un vrai manque d'un placement.
MARGE_DES_PLACEMENTS_LOG10 = 1e-9


def juger_les_placements(log10_placements, seuil):
    """Dit si la version a assez de placements distincts pour que p PUISSE passer sous la barre ; sinon INCONNU.

    ① RÔLE — La règle « combinaisons » du contrôle 2 (A-1471, décision de Jean-Luc du 13-12-2026 à 14h24, « 1 », après
      « Que ferait un expert après analyse approfondie ? ») : INCONNU si le nombre TOTAL de placements distincts de la
      version est inférieur à 1 ÷ (la barre réellement appliquée) ; au-dessus, le jugement se fait normalement.
    ② CONTEXTE D'APPEL — `controle_2`, après la mesure et avant `juger_la_barre` ; `TRIER_LES_VARIANTES.
      passe_le_critere` (le tri des 70 %, défaut M-2, décision de Jean-Luc du 13-12-2026 à 18h05, « 1 », après l'avis
      d'expert) ; les épreuves (E6, E7).
    ③ ENTRÉE — `log10_placements` : la case `placements_log10` du rendu d'`etalon_hasard` (logarithme décimal du
      produit, sur les grappes de la version, du nombre de départs de chacune), ou None · `seuil` : la barre appliquée
      (0,05 ÷ k sur les 30 %, k lu par le juge et passé à `controle_2` ; la largeur du filtre large sur les 70 %).
    ④ CONDITIONS D'ENTRÉE — `seuil` > 0.
    ⑤ SORTIE — TROIS valeurs : None (assez de placements) ou « INCONNU » ; la raison (vide si None) ; le texte
      affiché « placements N, barre des placements 1 ÷ seuil ».
      [rend: 3]
    ⑥ TRAITEMENT — ① log10_placements None (rendu qui ne vient pas du motif décalé) → None, rien à juger ici ·
      ② comparer en LOGARITHME, avec une MARGE de 1e-9 : log10(placements) < log10(1 ÷ seuil) − 1e-9 → INCONNU
      (égalité : jugé). Pourquoi la marge (défaut M-1 relevé par Cowork le 13-12-2026, RELU f001408cb) : la somme des
      logarithmes des départs n'est pas exacte ; avec k = 6 et une grappe de 120 départs (120 = 1 ÷ (0,05 ÷ 6)
      exactement), log10(120) = 2,0791812460476247 et −log10(0,05 ÷ 6) = 2,079181246047625 : sans marge, l'égalité
      tombait du côté INCONNU (9 % des décompositions d'un produit égal à 20 × k, k de 1 à 200). La marge ne peut
      pas avaler un vrai manque : le nombre entier juste sous la barre, 20 × k − 1, en est à 1 ÷ (20 × k × ln 10)
      en logarithme, soit plus de 1e-9 tant que k reste sous dix millions.
    ⑦ UNITÉ — Nombres de placements ; seuil : une probabilité.
    ⑧ POURQUOI — Décision de Jean-Luc du 13-12-2026 à 14h24. Dans un test par permutation, la plus petite p-valeur
      possible vaut environ 1 ÷ (nombre de placements distincts) : en dessous de la barre, un « BLOQUE » serait un
      artefact arithmétique, pas une mesure. Compter par grappe ne mesure pas la bonne chose : 10 grappes à 2 départs
      font 2^10 = 1 024 placements. Elle remplace le minimum de 2 départs par grappe (choix du Chat du 13-12-2026,
      matin). Calcul en logarithme : le produit déborde les nombres flottants au-delà de 10^308.
    ⑨ CE QUI CLOCHE — ① Les permutations d'actions ne sont pas comptées : la règle est prudente (INCONNU plus tôt).
      ② Un rendu sans la case passe sans jugement des placements (rendus fabriqués des épreuves d'avant A-1471).
      ③ (réparé le 13-12-2026, M-2) le tri des 70 % appelle cette fonction ; les BANCS (BANC_DES_STRATEGIES_SIMULEES,
      BANC_DES_TRICHEURS) jugent encore leur hasard des 70 % par `juger_la_barre` seule — la décision du 13-12-2026 à
      18h05 ne vise que le tri : consigné au BACKLOG.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if log10_placements is None or seuil is None or seuil <= 0:
        return None, "", ""
    barre_log10 = -math.log10(seuil)
    texte = "placements %s, barre des placements %s (1 ÷ %.3g)" % (ecrire_les_placements(log10_placements),
                                                                   ecrire_les_placements(barre_log10), seuil)
    if log10_placements < barre_log10 - MARGE_DES_PLACEMENTS_LOG10:
        return ("INCONNU", "trop peu de placements distincts du hasard : %s — la plus petite p possible ne peut pas "
                "passer sous la barre (A-1471, Jean-Luc 13-12-2026 à 14h24)" % texte, texte)
    return None, "", texte


def controle_2(ops, rendu, part, k=None, table=None, largeur=None, raison_largeur=""):
    """Rend l'état du contrôle 2 « mieux que le hasard » sur les 70 % (filtre large) ou les 30 % (preuve stricte).

    ① RÔLE — Juger la part des tirages du même type, mesuré le jour même, qui font aussi bien que la version, à la
      barre de la partie (A-1081) ; afficher les types sans opération. Depuis le lot E4-2 (05-12-2026) : la COMPOSITION
      de `mesurer_le_hasard` (la mesure) et de `juger_la_barre` (la comparaison), sorties IDENTIQUES à celles d'avant
      (épreuve E1, témoin figé de 263 cas).
    ② CONTEXTE D'APPEL — Le juge : `MODULE_JUGEMENT.grille_de_validation`, contrôle ⑥, `part="30"` (branché à la
      réunion I1 du 28-11-2026) ; le banc ; les épreuves. La moulinette (étape 4) ne l'appelle PAS : elle écrit p par
      `mesurer_le_hasard` et le tri le juge par `juger_la_barre` (A-1301).
    ③ ENTRÉE — `ops` : les opérations réelles (case `net`, en euros) · `rendu` : celui de `tirer_le_jour_au_hasard`
      sur ces mêmes opérations · `part` : « 70 » ou « 30 » · `k` : le nombre d'essais de
      `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.compter_les_essais` (clé « k »), exigé sur les 30 % · `table` : la table de
      la loi (`MODULE_JUGEMENT.table_de_la_loi`), exigée sur les 30 % · `largeur` : la barre du filtre large (de
      `largeur_du_filtre_large`), exigée sur les 70 % ; `raison_largeur` : la raison rendue avec une largeur None.
    ④ CONDITIONS D'ENTRÉE — `part` hors de {« 70 », « 30 »} lève ValueError.
    ⑤ SORTIE — UNE valeur : un dictionnaire {etat : PASSE, BLOQUE ou INCONNU ; valeur : p ou None ; seuil ; raison ;
      barre : « filtre large (70 %) » ou « preuve stricte 0,05 ÷ k (30 %) » ; tirages ; types_sans_operation ;
      operations_par_type ; operations_sans_type ; operations_exclues_sans_type : le nombre d'opérations EXCLUES parce
      que leur jour n'a pas de type mesuré le jour même (A-1117), AFFICHÉ ; None si le rendu ne le dit pas ;
      operations_absentes_du_decoupage : le nombre d'opérations dont le jour MANQUE dans le découpage (A-1118 (b)) ;
      None si le rendu ne le dit pas ; depuis le lot I1FIX2 (28-11-2026) : achats_tires_non_termines (achats tirés
      encore ouverts, remplacés, D4), operations_sans_achat_termine (la borne d'A-1128), operations_de_la_version
      (opérations comparées, après l'exclusion d'A-1117) et operations_moyennes_par_tirage (A-1128, « à mesurer »)}.
      [rend: 1]
    ⑥ TRAITEMENT — ① la barre : sur les 30 %, `seuil_de_la_loi(table, "seuil_du_hasard", k)` ; sur les 70 %, `largeur`
      ; absente → INCONNU, sans mesure (comme avant : seules les cases affichées, `mesurer_le_hasard(…, calculer=False)`)
      · ② la table passée (toujours sur les 30 %) : le plafond d'A-1133
      (`plafond_des_tirages`) ; illisible, ou la barre exige plus de tirages que lui → INCONNU (lot I1FIX3) ·
      ③ `mesurer_le_hasard(ops, rendu)` : ses gardes (A-1117, A-1118 (a)(b), mode, A-1128, DÉL-D26) → INCONNU avec sa
      raison · ③bis `juger_les_placements` (A-1471, Jean-Luc 13-12-2026 à 14h24) : moins de placements distincts que
      1 ÷ barre → INCONNU ; le texte des placements et de la barre est rendu dans `placements_affiches` ·
      ④ `juger_la_barre(p, tirages, barre)` : DÉL-D38, puis PASSE si p < barre, sinon BLOQUE.
    ⑦ UNITÉ — p et barres sont des probabilités ; gains en EUROS.
    ⑧ POURQUOI — Deux barres (A-1081) : sur les 70 %, une barre stricte éliminerait de vraies bonnes versions avant le
      juge ; sur les 30 %, la preuve stricte est la seule qui décide. 0,05 ÷ k sur les 30 % (A-1070, A-1095 corrigée).
    ⑨ CE QUI CLOCHE — ① Un tirage qui joue moins d'opérations que la version a une somme plus petite, ce qui avantage
      la version. Depuis le lot I1FIX3 (I1-10, 29-11-2026), en mode « meme_type », l'achat tiré à la dernière séance
      est remplacé comme tout achat non terminé (`MODULE_JUGEMENT.etalon_hasard`) : chaque tirage joue chacune des
      opérations comparées, ou le contrôle est INCONNU (sans type exclu des deux côtés, jour absent, type sans achat
      tirable, borne d'A-1128) ; la moyenne par tirage reste AFFICHÉE, non confrontée. Sur les 70 %, le plafond
      d'A-1133 n'est confronté que si la table est passée. ② La largeur du filtre large attend le banc (A-1301 : ligne
      « EN ATTENTE ») ; le tri s'arrête tant qu'elle n'est pas chiffrée. ③ A-1117 était une application par le Chat de
      la règle de Jean-Luc d'A-1113 ; A-1118 (Jean-Luc, 28-11-2026 à 15h48) la confirme pour la première année et la
      refuse pour les jours absents du fichier de l'indice.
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
    # les cases affichées d'abord, sans rien calculer : une barre absente ou un plafond dépassé rendent INCONNU AVANT
    # toute mesure, comme avant le lot E4-2 (une opération sans `net` n'y fait donc pas tomber le contrôle)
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
    if table is not None or part == "30":
        # A-1133 (lot I1FIX3, I1-11) : au-delà du plafond, INCONNU et dit ; un plafond illisible aussi (jamais « sans »)
        plafond, r_pl = plafond_des_tirages(table)
        if plafond is None:
            return fin("INCONNU", r_pl, seuil=seuil)
        exige = nombre_de_tirages(seuil)
        if exige > plafond:
            return fin("INCONNU", "la barre %.3g exige %d tirages, au-delà du plafond de %d (A-1133) : le contrôle ne "
                       "conclut pas" % (seuil, exige, plafond), seuil=seuil)
    mesure = mesurer_le_hasard(ops, rendu)
    if mesure["raison"]:
        return fin("INCONNU", mesure["raison"], seuil=seuil)
    # A-1471 (décision de Jean-Luc du 13-12-2026 à 14h24) : assez de placements distincts pour que p PUISSE passer
    # sous la barre réellement appliquée, sinon INCONNU — un BLOQUE y serait un artefact arithmétique
    etat_pl, r_pl, texte_pl = juger_les_placements(mesure["cases"].get("placements_log10"), seuil)
    mesure["cases"]["placements_affiches"] = texte_pl
    if etat_pl:
        return fin(etat_pl, r_pl, valeur=mesure["valeur"], seuil=seuil)
    etat, r_b = juger_la_barre(mesure["valeur"], mesure["tirages"], seuil)
    return fin(etat, r_b, valeur=mesure["valeur"], seuil=seuil)
