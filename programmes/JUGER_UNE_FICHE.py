#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JUGER UNE FICHE — LA porte d'entrée du jugement d'une stratégie par R-505. Simulation uniquement : on rejoue des cours
passés, aucun ordre réel n'est jamais passé.

LE SENS EN TÊTE — Le superviseur R-759 du 11-11-2026 (lot B, 3e saisine, rapport
`etudes/PLAN_V7_SOUS_L_OUTIL_PLANNING/rapports_du_11-11-2026/SUPERVISEUR_LOT_B_TOUR4_Mer_11-11-2026.md`, point 3 ②) :
« écrire UNE seule porte d'entrée `juger_une_fiche(racine, fiche_id, cas)`. Cette porte lira elle-même la déclaration,
le calendrier, le registre des essais (avec la lignée) et k ». La grille de R-505 (`MODULE_JUGEMENT.grille_de_validation`,
GELÉE) ne lit aucun fichier : elle croit ce qu'on lui passe, et une liste vide ne distingue pas « j'ai lu et il n'y a
rien » de « je n'ai pas lu » (point 2 du même rapport). Cette porte est le seul appelant prévu de la grille : elle ne
reçoit AUCUN état de son appelant — ni époques, ni années, ni déclaration, ni regard, ni opérations — et lit tout
elle-même, sous la racine qu'on lui donne.

① RÔLE — `juger_une_fiche` : rendre le verdict de R-505 d'UNE fiche, en lisant elle-même tout ce que la grille croit ;
  `juger_un_envoi` (lot M1FUS4, 03-12-2026) : rendre celui de CHAQUE version d'un envoi de moulinette, sous UN regard.
② CONTEXTE D'APPEL — DEPUIS A-1375 (décision de Jean-Luc du 10-12-2026 à 13h01, « un seul chemin ») : `juger_un_envoi`
  est appelé par l'étape ⑤ « verdict » de programmes/ENCHAINER_LA_MOULINETTE.py, UNE fois par envoi, après
  l'entraînement ⓪ à ④ (l'EXAMEN FINAL suit l'ENTRAÎNEMENT) ; `juger_une_fiche` ne juge plus rien (hors chaîne :
  REFUS_HORS_CHAINE ; marquée : « se juge par envoi »). Les épreuves sur dépôts fabriqués
  (`tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py`, la répétition générale). Aucune ligne de commande : un
  jugement est un REGARD (R-505 ③), il ne se lance pas par mégarde ; l'étape « verdict » le lance dans un processus
  à part, sous sa garde (témoins ⓪-④ intacts, une seule fois par envoi).
③ ENTRÉE — Voir `juger_une_fiche`.
④ CONDITIONS D'ENTRÉE — Les programmes voisins (`CONTRATS_DES_FICHIERS`, `MODULE_JUGEMENT`, `JUGE_DES_STRATEGIES`,
  `TENIR_LE_REGISTRE_DES_ESSAIS`, `DECLARER_UNE_STRATEGIE`, `CALENDRIER_DE_LA_BOURSE`) sont dans le même dossier que
  ce fichier ; la racine est un dépôt git complet.
⑤ SORTIE — Voir `juger_une_fiche`.
⑥ TRAITEMENT — Définir les fonctions.
⑦ UNITÉ — Voir chaque fonction.
⑧ POURQUOI — Voir le sens en tête.
⑨ CE QUI CLOCHE — ① Le CODE vient du dossier de ce fichier, les DONNÉES de la racine : jugé sur un autre dépôt que
  celui qui porte ce fichier, le code n'est pas celui de la racine (comme `DECLARER_UNE_STRATEGIE`). ② Cinq mesures
  n'ont pas encore d'auteur (voir `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE` ; le surapprentissage en a un depuis le
  lot M1FUS3 du 03-12-2026, le Sharpe dégonflé depuis le lot M1FUS4, mesuré SEULEMENT par `juger_un_envoi`) : tant
  qu'une mesure qui décide manque, aucun « Validée » n'est possible, et c'est voulu (R-505, règle commune (a) : un contrôle INCONNU empêche la validation). ③ Le verdict n'est pas écrit dans un
  fichier (R-505 ⑫) : c'est le travail du juge.
⑩ EFFET — `juger_une_fiche` (et `juger_un_envoi`, pour tout l'envoi) INSCRIT deux entrées au registre des essais, sur la BRANCHE DES REGARDS du dépôt distant
  (le préenregistrement de son regard, puis son résultat), quand la déclaration permet de jouer ; rien n'est écrit sur
  le disque de travail (la porte exige un arbre propre) ; le reste lit.
⑪ TERMINAISON — Voir `juger_une_fiche`.
⑫ DÉFINITIONS
  la racine : le dossier d'un dépôt git complet (ou d'un dépôt fabriqué par une épreuve) qui en garde l'arborescence
  la fiche : la dernière ligne d'un identifiant au registre des stratégies `donnees/cac40_strategies.csv`
  la déclaration datée : la ligne de `donnees/DECLARATIONS_DATEES.csv` qui fixe, avant le regard, tout ce qui sera jugé
  le regard : le jeu de la fiche sur ses années d'examen pour la juger (R-505 ③) ; il se préenregistre
  une opération : un achat simulé et sa revente, avec son gain net en euros
"""

import functools
import os
import re
import sys
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import CALENDRIER_DE_LA_BOURSE as CAL  # noqa: E402
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import DECLARER_UNE_STRATEGIE as D  # noqa: E402
import DECLARER_LES_VERSIONS as DLV  # noqa: E402  la ligne de déclaration d'une version (T1, A-1199) — garde 5b
import JUGE_DES_STRATEGIES as JS  # noqa: E402
import MODULE_JUGEMENT as J  # noqa: E402
import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR  # noqa: E402  k du juge, par ressemblance (A-1082, réunion I1)
import MODULE_CONTROLE_2_DU_HASARD as C2  # noqa: E402  nombre de tirages du contrôle 2 (R-708)
import MODULE_QUAND_JOUER as QJ  # noqa: E402  le découpage du jour même (A-1105)
import TENIR_LE_REGISTRE_DES_ESSAIS as TR  # noqa: E402
import PORTES_DU_PREMIER_VERDICT as PV  # noqa: E402  E5-K-CALIBRAGE-VERT et P-BANC, avant le premier verdict (A-1371 ①)
import VERIFIER_LA_CHAINE as VC  # noqa: E402  le réglage « quand jouer » d'une version de moulinette (A-1163 ①)
import AFFICHER_LE_VERDICT as AV  # noqa: E402  ce que le verdict affiche, sans décider (lot A, 03-12-2026)
import COMMUN  # noqa: E402  STOP_AUCUN, importé par son NOM comme le fait MODULE_POSITIONS (revente au hasard ; depuis le
#                lot des manques du juge, 05-12-2026, la revente vit dans MODULE_CONTROLE_2_DU_HASARD, qui l'importe de même)

PARIS = ZoneInfo("Europe/Paris")
# LE REGISTRE DES RÈGLES, où vit la table « LES SEUILS DE CETTE LOI » de R-505 (instructions du projet, §11 : nom fixe,
# un seul exemplaire) ; la porte la lit SOUS LA RACINE, jamais dans le dossier de ce fichier.
REGISTRE_DES_REGLES = J.REGISTRE_DES_REGLES   # réunion 3 : le chemin vit UNE fois, au module de jugement (R-708)
# LES MODES DE L'ÉTALON DE HASARD JOUÉS PAR LA PORTE (réunion I1 du 28-11-2026, A-1081, décision de Jean-Luc du
# 27-11-2026 à 16h40) : « meme_type », le HASARD À MÉTÉO ÉGALE (A-1668 : plus aucun jour tiré au sort), le SEUL qui
# décide (grille, contrôle ⑥, par `MODULE_CONTROLE_2_DU_HASARD.controle_2`) ; « valeur », l'ACTION au hasard le même
# jour, AFFICHÉE sans décider. Le mode « date » n'est plus joué (A-1081 ne le compte pas parmi les trois comparaisons).
# LOT A (03-12-2026) : « revente », la REVENTE AU HASARD, troisième comparaison d'A-1081 (R-505 v2, « ce que le verdict
# affiche » ③) — mêmes achats, revente à une durée tirée parmi les durées observées —, AFFICHÉE sans décider (la grille
# ne fait décider que « meme_type »).
MODES_DU_HASARD = ("meme_type", "valeur", "revente")
# LE MOT « NON JUGEABLE », reconnu à son MOT et non à sa position dans CONTRATS.MOTS_DU_VERDICT (lot M1FUS7, non
# bloquant du superviseur R-759) : le même mot que compare `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees`
MOT_NON_JUGEABLE = "NON JUGEABLE"
# LA BRANCHE PRINCIPALE est UNE constante du contrat (`CONTRATS_DES_FICHIERS.BRANCHE_PRINCIPALE`), jamais un paramètre.


def _head_est_la_branche(racine):
    """Dit si le disque jugé EST la branche principale : HEAD au même commit qu'elle, et un arbre de travail propre.

    ① RÔLE — Exiger, une fois, en tête de la porte, que ce qui est jugé soit exactement la version officielle
      (superviseur J du 12-11-2026, réponse 3c : « en tête de la porte : HEAD = `C.BRANCHE_PRINCIPALE`, et `git status
      --porcelain` vide, sinon INCONNU »).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, en tête, avant toute lecture.
    ③ ENTRÉE — `racine` : le dossier du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai ou faux, et la raison (vide si vrai).
      [rend: 2]
    ⑥ TRAITEMENT — par le lanceur git unique (`TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`, variables de lieu retirées,
      configuration gardée) : ⓪ `git fetch --quiet --no-tags <distant> refs/heads/<branche>:refs/remotes/<distant>/
      <branche>`, distant et branche lus dans `C.BRANCHE_PRINCIPALE`, refspec étroite SANS « + » ; échec → faux (on
      ferme, jamais on continue) · ① `git rev-parse HEAD` et `git rev-parse <branche principale>` : deux commits lisibles et ÉGAUX · ② `git status
      --porcelain` : vide (ni fichier modifié, ni fichier non suivi hors de `.gitignore`), par `_arbre_de_travail_propre`
      (sorti d'ici le 10-12-2026, tel quel, pour la porte du premier verdict). Tout échec → faux.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le regard unique ne se dépense que si le disque jugé EST la branche principale DISTANTE au moment du
      regard : un poste en retard dépensait le regard sur une déclaration périmée (relecteur REGARD tour 3, T3-D1 ;
      superviseur POSTE EN RETARD, DE FOND : retour à la spécification « après fetch » du superviseur ANCRAGE). Un
      fetch en échec ferme : le regard exige le réseau de toute façon, et INCONNU ne dépense aucun regard. D'un même geste (superviseur J, réponse 3c) : un commit antidaté au-dessus de la branche ne choisit
      plus k ni la loi (relecteur J, D2, attaque A3) ; une table, un module ou un cours modifiés sur le disque ne sont
      plus jugés (D5) ; la fenêtre et la loi lues SONT celles de la branche (M3 de GITHUB). La porte n'écrit plus rien
      sur le disque (le regard est poussé sur la branche des regards) : la condition est tenable. « Contient la
      branche » (l'ancienne condition) laissait passer les commits posés au-dessus.
    ⑨ CE QUI CLOCHE — ① Fenêtre résiduelle, hors J1 : un autre poste qui pousse sur la branche principale ENTRE ce
      fetch et le préenregistrement du regard (quelques secondes) ; `sommet_principal` reste pris sans fetch, il égale
      alors le HEAD jugé (superviseur POSTE EN RETARD du 12-11-2026). ② Une branche `travail-*` ne peut plus être
      jugée : c'est voulu pour un vrai regard ; les épreuves fabriquent leur branche principale. ③ Un appelant du même
      processus peut réassigner `C.BRANCHE_PRINCIPALE` ou remplacer cette fonction : limite J1 (décidée par Jean-Luc le 12-11-2026 à 08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708),
      écrite, non défendue.
    ⑩ EFFET — Lance git en RÉSEAU (fetch de la seule branche principale ; met à jour sa référence de suivi), puis en
      lecture.
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir (réseau, aucun délai posé).
      [sort: non]
    """
    distant, branche = C.BRANCHE_PRINCIPALE.split("/", 1)
    code, _s, err = TR.lancer_git(racine, ["fetch", "--quiet", "--no-tags", distant,
                                           "refs/heads/%s:refs/remotes/%s/%s" % (branche, distant, branche)])
    if code != 0:
        return False, "branche principale non récupérée (fetch code %d %s) : on ne juge pas une version peut-être en " \
                      "retard" % (code, err.strip()[:120])
    shas = []
    for ref in ("HEAD", C.BRANCHE_PRINCIPALE):
        code, sortie, err = TR.lancer_git(racine, ["rev-parse", "--verify", "--quiet", ref + "^{commit}"])
        if code != 0:
            return False, "%s illisible (git rev-parse : code %d %s)" % (ref, code, err.strip()[:120])
        shas.append(sortie.decode().strip())
    if shas[0] != shas[1]:
        return False, "HEAD (%s) n'est pas %s (%s) : seule la branche principale se juge" % (
            shas[0][:12], C.BRANCHE_PRINCIPALE, shas[1][:12])
    return _arbre_de_travail_propre(racine)


def _arbre_de_travail_propre(racine):
    """Dit si l'arbre de travail de `racine` est propre : `git status --porcelain` répond et ne rend rien.

    ① RÔLE — Le SEUL test « arbre propre » du juge (R-708 : deux implémentations d'une même chose divergent toujours),
      sorti tel quel de `_head_est_la_branche` le 10-12-2026 pour que la porte du premier verdict le réutilise
      (superviseur R-759 du 10-12-2026, défaut bloquant 2 : « un arbre de travail MODIFIÉ passe »).
    ② CONTEXTE D'APPEL — `_head_est_la_branche`, en dernier ; `PORTES_DU_PREMIER_VERDICT._refus_du_code_juge`.
    ③ ENTRÉE — `racine` : le dossier du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : vrai ou faux, et la raison (vide si vrai).
      [rend: 2]
    ⑥ TRAITEMENT — `git status --porcelain` par le lanceur git unique (`TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`) :
      code non nul → faux (« git status illisible ») ; une sortie non vide (fichier modifié, ajouté, supprimé, ou non
      suivi hors de `.gitignore`) → faux (« arbre de travail non propre », les 160 premiers caractères) ; sinon vrai.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ce qui est jugé doit être exactement un commit : un fichier modifié sur le disque n'est pas le code
      que HEAD nomme (superviseur J du 12-11-2026, réponse 3c, D5).
    ⑨ CE QUI CLOCHE — Un fichier ignoré par `.gitignore` n'est pas vu (voulu : `__pycache__` et les traces) ; un
      `.gitignore` qui ignorerait un programme le laisserait modifié sans refus.
    ⑩ EFFET — Lance git en lecture (git status peut rafraîchir l'index sur le disque, comme tout git status).
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir (aucun délai posé, ⑨ de `lancer_git`), lecture locale.
      [sort: non]
    """
    code, sortie, err = TR.lancer_git(racine, ["status", "--porcelain"])
    if code != 0:
        return False, "git status illisible (code %d %s)" % (code, err.strip()[:120])
    if sortie.strip():
        return False, "arbre de travail non propre : %s" % sortie.decode("utf-8", "replace").strip()[:160]
    return True, ""


def _kelly(racine, fiche, ops):
    """Mesure le Kelly entier de R-505 ⑨ sur les gains réels nets des opérations jouées.

    ① RÔLE — Donner à la grille la mesure `kelly` du contrat (DETAILS_DES_CONTROLES["kelly"] : « le Kelly entier, sur
      les gains réels nets », lot S_kk), que personne n'écrit encore.
    ② CONTEXTE D'APPEL — `juger_une_fiche`, par `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE` (« JUGER_UNE_FICHE._kelly »),
      une fois.
    ③ ENTRÉE — `racine` : la racine · `fiche` : la fiche (non lue ici) · `ops` : les opérations jouées (`net` en euros).
    ④ CONDITIONS D'ENTRÉE — `ops` non vide.
    ⑤ SORTIE — DEUX valeurs : la mesure {kelly, gain_moyen_net_eur} ou None, et la raison (vide si mesurée).
      [rend: 2]
    ⑥ TRAITEMENT — ① charger le module de statistiques de la racine (`trouver`, comme `JUGE_DES_STRATEGIES.main`) ·
      ② taux de réussite, gain moyen des gagnantes, perte moyenne des perdantes · ③ `calculer_kelly_fractionnel`
      avec ces deux moyennes à la place de l'objectif et du stop, sans frais (ils sont déjà dans `net`) et sans
      fraction (1 : le Kelly ENTIER) · ④ rendre `kelly_brut`.
    ⑦ UNITÉ — Kelly : fraction du capital ; gain moyen : euros.
    ⑧ POURQUOI — R-708 : la formule existe (`MODULE_STATISTIQUES.calculer_kelly_fractionnel`, (p × b − q) ÷ b) ; elle
      prend un rapport gain ÷ perte, que les moyennes réelles donnent sans la réécrire.
    ⑨ CE QUI CLOCHE — ① Lecture de J : « gains réels » lus comme les moyennes des gagnantes et des perdantes ; à
      confirmer (le lot S_kk n'a rien écrit). ② Sans aucune perte, la formule refuse (perte nulle) : INCONNU, jamais
      1. ③ `kelly_brut` est arrondi à 4 décimales par la fonction réutilisée.
    ⑩ EFFET — Charge (exécute) le module de statistiques de la racine.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if not ops:
        return None, "aucune opération"
    f_sta = JS.trouver(racine, "MODULE_STATISTIQUES")
    if not f_sta:
        return None, "module de statistiques introuvable sous la racine"
    S = JS.charger_module(f_sta, "sta_porte")
    gains = [o["net"] for o in ops]
    gagnes, perdus = [g for g in gains if g > 0], [-g for g in gains if g <= 0]
    if not gagnes or not perdus:
        return None, "Kelly incalculable : %d gagnante(s), %d perdante(s)" % (len(gagnes), len(perdus))
    r = S.calculer_kelly_fractionnel(100.0 * len(gagnes) / len(gains), sum(gagnes) / len(gagnes),
                                     sum(perdus) / len(perdus), 0.0, fraction=1.0)
    if r.get("erreur"):
        return None, "Kelly : " + r["erreur"]
    return {"kelly": r["kelly_brut"], "gain_moyen_net_eur": sum(gains) / len(gains)}, ""


def series_de_toutes_les_versions_jouees(par_version, jouees):
    """Complète les séries des 70 % par une série PLATE pour chaque version jouée qui n'a aucune opération.

    ① RÔLE — E3-PBO-TOUTES : la probabilité de surapprentissage se calcule sur TOUTES les versions jouées (loi R-505
      v2, étape 3 : « elle calcule la probabilité de surapprentissage sur TOUTES les versions (A-654, A-1066) »), celles
      qui n'ont fait aucune opération comprises, comptées comme une série plate (un gain nul chaque séance).
    ② CONTEXTE D'APPEL — `_surapprentissage`, pour une fiche marquée de moulinette ; les épreuves du lot M2 (M2-P).
    ③ ENTRÉE — `par_version` : {version : {date : gain en euros}} lu dans le fichier des séries (seules y sont les
      versions qui ont des opérations) · `jouees` : la liste des identifiants de TOUTES les versions jouées (le
      fichier de résultats assemblé de la chaîne, une ligne par version, opérations ou non).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : le dictionnaire complété (une COPIE ; une version sans opération reçoit {}), le nombre de
      séries plates ajoutées, et le motif d'un refus (vide si tout va) : une série d'une version que la chaîne n'a pas
      jouée, ou aucune version jouée.
      [rend: 3]
    ⑥ TRAITEMENT — ① aucune version jouée → refus · ② une version des séries absente des versions jouées → refus (les
      séries ne viennent pas de cette chaîne) · ③ chaque version jouée absente des séries → {} ·
      ④ `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.aligner_sur_le_calendrier` rend ensuite 0 chaque séance pour {}.
    ⑦ UNITÉ — Des versions ; gains en euros.
    ⑧ POURQUOI — Décision technique par délégation (A-1160 ③, « DÉLÉGUÉ — À REVOIR PAR JEAN-LUC », consigne du Chat
      du 03-12-2026 pour le lot M2) : on garde le calcul existant à la porte (R-708 : pas de second calcul), sur les
      séries de toutes les versions jouées ; une version jouée sans opération est un ESSAI (A-541 n°25) : l'écarter
      rendrait la matrice plus petite que le nombre d'essais réels, et la PBO plus basse qu'elle n'est (Bailey,
      Borwein, López de Prado et Zhu, 2017 : la PBO monte avec le nombre de versions essayées). Le banc B2 qui a fixé le
      seuil 0,30 (A-1157) gardait ces versions en colonne nulle (⑨ ② de `_surapprentissage`, avant le 03-12-2026).
    ⑨ CE QUI CLOCHE — ① Une série plate a un écart-type nul : son Sharpe est celui que rend MODULE_SURAPPRENTISSAGE pour
      une colonne nulle (mesuré par M2-P, jamais lu dans l'article). ② Les versions jouées se lisent dans le fichier de
      résultats assemblé de la chaîne posé dans le dépôt : une fiche non marquée de moulinette n'a pas de chaîne, et
      garde le calcul d'avant.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    jouees = list(jouees or [])
    if not jouees:
        return None, 0, "aucune version jouée lue dans la chaîne : la PBO ne sait pas sur quelles versions porter"
    connues = set(jouees)
    etrangeres = sorted(v for v in par_version if v not in connues)
    if etrangeres:
        return None, 0, "%d série(s) de version(s) que la chaîne n'a pas jouées, dont %s" % (len(etrangeres),
                                                                                         etrangeres[:3])
    complet = {v: dict(s) for v, s in par_version.items()}
    plates = 0
    for v in jouees:
        if v not in complet:
            complet[v] = {}
            plates += 1
    return complet, plates, ""


def _versions_jouees_de_l_envoi(racine, fiche):
    """Rend les identifiants de TOUTES les versions jouées par la chaîne d'une fiche marquée, ou None.

    ① RÔLE — Donner à `_surapprentissage` la liste complète des versions jouées.
    ② CONTEXTE D'APPEL —
      `_surapprentissage`.
    ③ ENTRÉE — `racine` : la racine, `fiche` : la fiche jugée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste (ou None) et la raison (vide si lue).
    [rend: 2]
    ⑥ TRAITEMENT — ① `VERIFIER_LA_CHAINE.marque_de` : non marquée → (None, raison) · ② le dossier de la chaîne, son
      journal (`temoins`), le fichier témoigné « 2-assembler » (comme PREPARER_J1PREP.preparer) · ③ sa colonne
      `id_version`.
    ⑦ UNITÉ — Des versions.
    ⑧ POURQUOI — Le fichier de résultats assemblé porte une ligne par version
      jouée, opérations ou non ; le fichier des séries n'a que celles qui ont des opérations (contrat).
    ⑨ CE QUI CLOCHE — L'empreinte du fichier assemblé n'est pas confrontée ici à son témoin : la porte de la chaîne
      (`VERIFIER_LA_CHAINE.motifs`) le fait pour les fiches envoyées.
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    lignes, r = _resultats_assembles_de_l_envoi(racine, fiche)
    if lignes is None:
        return None, r
    return [l["id_version"] for l in lignes], ""


def _resultats_assembles_de_l_envoi(racine, fiche):
    """Rend les lignes du fichier de résultats ASSEMBLÉ de la chaîne d'une fiche marquée (une par version jouée), ou None.

    ① RÔLE — LA lecture du fichier témoigné « 2-assembler » (RESULTATS_DES_VERSIONS) par la porte, à un seul endroit
      (R-708) : sortie le 03-12-2026 (lot R3B) de `_versions_jouees_de_l_envoi`, sans changer un geste, pour que
      `mesures_des_70_pour_l_affichage` lise les mêmes lignes.
    ② CONTEXTE D'APPEL — `_versions_jouees_de_l_envoi` ; `mesures_des_70_pour_l_affichage`.
    ③ ENTRÉE — `racine` : la racine, `fiche` : la fiche jugée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des lignes (dictionnaires) ou None, et la raison (vide si lue).
    [rend: 2]
    ⑥ TRAITEMENT — ① `VERIFIER_LA_CHAINE.marque_de` : non marquée → (None, raison) · ② le dossier de la chaîne, son
      journal (`temoins`), le fichier témoigné « 2-assembler » (comme PREPARER_J1PREP.preparer) · ③ ses lignes, la
      colonne `id_version` exigée.
    ⑦ UNITÉ — Des versions.
    ⑧ POURQUOI — Le fichier de résultats assemblé porte une ligne par version jouée,
      opérations ou non.
    ⑨ CE QUI CLOCHE — L'empreinte du fichier n'est pas confrontée ici à son témoin (la porte de
      la chaîne le fait pour les fiches envoyées).
    ⑩ EFFET — Lit.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]
    """
    try:
        marque = VC.marque_de(fiche)
    except VC.Impossible as e:
        return None, "marque de moulinette illisible : %s" % e
    if marque is None:
        return None, "fiche non marquée de moulinette"
    ch = VC.dossier(racine, *marque)
    try:
        t = VC.temoins(ch)
        if "2-assembler" not in t:
            return None, "chaîne %s sans étape « 2-assembler » au journal" % os.path.relpath(ch, racine)
        lignes = VC.lire(os.path.join(ch, t["2-assembler"][0]), ["id_version"])
    except VC.Impossible as e:
        return None, "résultats assemblés de la chaîne illisibles : %s" % e
    return lignes, ""


def mesures_des_70_pour_l_affichage(racine, fiche):
    """Rend ce que le verdict AFFICHE des 70 % de la version jugée : le nombre retiré par la purge, la carte des voisins,
    l'origine du gain des 70 % et la taille d'effet des 70 % (avec la puissance visée).

    ① RÔLE — Lot R3B (03-12-2026) : AFF-RETIRES-PAR-LA-PURGE et AFF-7. Rien de ce qui est rendu ne décide : ces mesures
      ne vont QUE dans `etat["mesures_des_70"]`, lu par `AFFICHER_LE_VERDICT.mesures_de_la_porte` ; jamais dans les
      entrées de la grille ni dans MESUREURS_DU_JUGE.
    ② CONTEXTE D'APPEL — `_avant_le_regard`, une fois, avant le garde-fou de la grille (avant le regard : des chiffres
      des 70 %).
    ③ ENTRÉE — `racine` : la racine, `fiche` : la fiche jugée (clé `id` = l'identifiant de la version pour une fiche de moulinette).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {purge : {n_purgees, embargo_seances, n_ecartes} ou None, carte_des_voisins : la carte ou
      None, origine_du_gain_70 : {jour, action, revente} ou None, effet_des_70 : l'effet relu ou None,
      puissance_visee : la puissance ou None, raisons : {purge, carte_des_voisins, origine_du_gain_70, effet_des_70,
      puissance_visee} (vides si mesurées)}.
      [rend: 1]
    ⑥ TRAITEMENT — ① les lignes assemblées (`_resultats_assembles_de_l_envoi`) ; absentes → une raison par clé · ② la
      ligne de la version : la colonne CONTRATS.COLONNE_DES_RETIREES_PAR_LA_PURGE_70 lue comme un entier ≥ 0 (absente ou
      vide → raison) · ③ la carte : `AFFICHER_LE_VERDICT.carte_des_reglages_voisins(lignes, id, VOISINAGE.csv, réglages
      du voisinage du juge)`, les deux fichiers lus par leurs lecteurs (`PREPARER….lire_tableau`,
      `COMMUN.lire_reglages_du_voisinage_du_juge`) ; toute erreur → raison · ④ (lot des manques du juge, 05-12-2026)
      l'origine du gain des 70 % par `CONTRATS.origine_du_gain_70_de_la_ligne`, l'effet des 70 % par
      `CONTRATS.effet_70_de_la_ligne` (les lecteurs du contrat, que l'écrivain JOUER_LES_VERSIONS emploie aussi) ·
      ⑤ la puissance visée par `MODULE_COURBE_DU_COMPTE.puissance_visee(racine)` (lue AVANT la ligne : elle ne dépend
      pas de la version).
    ⑦ UNITÉ — Opérations ; euros.
    ⑧ POURQUOI — A-1106 (« leur nombre est affiché ») ; A-1066 (« la carte des voisins reste AFFICHÉE comme diagnostic,
      sans seuil couperet ») ; A-1081 (le jour, l'action et la revente au hasard « joués DES DEUX CÔTÉS de la
      coupure ») ; A-1103 (le nombre de séances nécessaire, mesuré sur le gain des 70 %, AFFICHÉ) ; ces chiffres
      naissent sur les 70 % (moulinette) : la porte ne joue que les 30 %.
    ⑨ CE QUI CLOCHE — ① `n_ecartes` est rendu None : la moulinette ne joue jamais la bande (`partie_de_reglage` le
      refuse) ; seul `n_purgees` voyage. ② L'embargo est celui de la colonne `embargo_seances` de la même ligne.
    ⑩ EFFET — Lit quatre fichiers (le fichier des seuils de R-505 v2 en attente, pour la puissance).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import MODULE_COURBE_DU_COMPTE as CC
    p_visee, r_p = CC.puissance_visee(racine)
    rendu = {"purge": None, "carte_des_voisins": None, "origine_du_gain_70": None, "effet_des_70": None,
             "puissance_visee": p_visee,
             "raisons": {"purge": "", "carte_des_voisins": "", "origine_du_gain_70": "", "effet_des_70": "",
                         "puissance_visee": r_p}}
    lignes, r = _resultats_assembles_de_l_envoi(racine, fiche)
    if lignes is None:
        rendu["raisons"].update(purge=r, carte_des_voisins=r, origine_du_gain_70=r, effet_des_70=r)
        return rendu
    ligne = next((l for l in lignes if l.get("id_version") == fiche.get("id")), None)
    if ligne is None:
        r = "version %s absente des résultats assemblés de sa chaîne" % fiche.get("id")
        rendu["raisons"].update(purge=r, carte_des_voisins=r, origine_du_gain_70=r, effet_des_70=r)
        return rendu
    # LOT DES MANQUES DU JUGE (05-12-2026) : l'origine du gain et la taille d'effet des 70 %, relues par les lecteurs du
    # contrat (l'écrivain, JOUER_LES_VERSIONS, emploie les écritures du même contrat)
    rendu["origine_du_gain_70"], rendu["raisons"]["origine_du_gain_70"] = C.origine_du_gain_70_de_la_ligne(ligne)
    rendu["effet_des_70"], rendu["raisons"]["effet_des_70"] = C.effet_70_de_la_ligne(ligne)
    texte = (ligne.get(C.COLONNE_DES_RETIREES_PAR_LA_PURGE_70) or "").strip()
    if texte.isdigit():
        rendu["purge"] = {"n_purgees": int(texte), "embargo_seances": ligne.get("embargo_seances"), "n_ecartes": None}
    else:
        rendu["raisons"]["purge"] = ("colonne %s absente ou illisible (%r) dans les résultats assemblés : fichier "
                                     "joué avant le lot R3B" % (C.COLONNE_DES_RETIREES_PAR_LA_PURGE_70, texte))
    try:
        import COMMUN as _COM
        import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as _PR
        vois = {x["parametre"]: x for x in _PR.lire_tableau(os.path.join(racine, "donnees", "combinatoires",
                                                                         "VOISINAGE.csv"))}
        juge = _COM.lire_reglages_du_voisinage_du_juge(os.path.join(racine, "donnees", "combinatoires",
                                                                    "VOISINAGE_DU_JUGE.csv"))
        # LE SIGNAL DE CHAQUE VERSION (A-542, 25-12-2026) : le tableau des résultats ne le porte pas, la combinatoire si ;
        # sans lui, un voisin serait pris parmi des versions d'un autre signal
        _marque = VC.marque_de(fiche)      # None : la fiche ne vient pas de la moulinette, elle n'a pas de combinatoire (26-12-2026)
        _ch = VC.dossier(racine, *_marque) if _marque else ""
        _comb = VC.temoins(_ch).get("1-decliner") if _marque else None
        _sig = {l["id_version"]: JS.declaration_du_signal(l)[2] for l in (VC.lire(os.path.join(_ch, _comb[0])) if _comb else ())
                if "reglages_signal" in l}
        lignes = [dict(l, **{"reglages_signal": _sig.get(l["id_version"], "")}) for l in lignes] if _sig else lignes
        # de même l'achat à prix fixé (A-1666) : un voisin se prend au même pourcentage
        _ent = {l["id_version"]: l["entree"] for l in (VC.lire(os.path.join(_ch, _comb[0])) if _comb else ()) if "entree" in l}
        lignes = [dict(l, entree=_ent.get(l["id_version"], "")) for l in lignes] if _ent else lignes
        carte, r_c = AV.carte_des_reglages_voisins(lignes, fiche.get("id"), vois, juge)
    except (OSError, ValueError, KeyError, VC.Impossible) as e:
        carte, r_c = None, "carte des voisins impossible : %s: %s" % (type(e).__name__, e)
    rendu["carte_des_voisins"] = carte
    rendu["raisons"]["carte_des_voisins"] = r_c
    return rendu


def representants_des_series_identiques(colonnes):
    """Rend, pour la PBO seulement, un représentant par groupe de versions dont la série entière est identique au centime.

    ① RÔLE — Réunir en un seul essai, AVANT la probabilité de surapprentissage et pour elle seule, les versions qui
      ont la même série de gains quotidiens, au centime près, sur les années de réglage (les 70 %) : le même gain,
      arrondi au centime, chaque séance (seuls les gains sont comparés, `KR.liens_par_gains_identiques`). Ce n'est
      pas « les mêmes opérations » : deux versions aux achats différents mais aux gains quotidiens égaux au centime
      sont réunies (phrase RC-5 ; docstring corrigée le 19-12-2026, défaut RD-4 de Cowork).
    ② CONTEXTE D'APPEL — `_surapprentissage`, une fois, sur les colonnes alignées des 70 % ; l'épreuve E12 de
      tests/EPREUVES_DU_SHARPE_DEGONFLE_ET_DE_LA_PBO_Ven_27-11-2026.py.
    ③ ENTRÉE — `colonnes` : une liste de séries, une par version (dans l'ordre trié des versions), chacune la liste des
      gains EN EUROS sur le même calendrier (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.aligner_sur_le_calendrier`).
    ④ CONDITIONS D'ENTRÉE — numpy ; toutes les séries de même longueur ; gains en EUROS (l'égalité au centime n'a de
      sens qu'en euros, ⑨ ① de `liens_par_gains_identiques`).
    ⑤ SORTIE — DEUX valeurs : la liste croissante des positions gardées (la PREMIÈRE version de chaque groupe), ou
      None ; et la raison (vide si rendue).
      [rend: 2]
    ⑥ TRAITEMENT — ① aucune colonne → [] · ② les liens d'identité par LE test unique
      `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.liens_par_gains_identiques` (A-1369 précisée par A-1373), sans en écrire
      un second (R-708) · ③ une position est gardée si aucune position plus petite ne lui est liée (l'identité est une
      relation d'équivalence : même clé entière au centime). Exemple : 4 versions identiques → [0] ; 2 identiques
      (0 et 1) et 2 différentes → [0, 2, 3] ; des versions qui diffèrent d'un centime un seul jour → toutes gardées.
    ⑦ UNITÉ — Positions de colonnes ; gains en euros.
    ⑧ POURQUOI — Décision de Jean-Luc du 18-12-2026 à 20h21, mot « 1 », à la question : « Le contrôle de
      surapprentissage bloque toujours quand des réglages font exactement les mêmes achats. Avis de l'expert : réunir
      en un seul les réglages identiques au centime près, pour ce seul contrôle. C'est étroit : des réglages seulement
      voisins restent jugés sévèrement. 1. Oui, avis de l'expert. 2. Ne rien changer. » La PBO classe les versions
      entre elles sur des moitiés du passé ; des copies exactes se partagent le premier rang à égalité, et la PBO de
      4 copies valait 1,0 (MESURÉ le 18-12-2026) : un blocage certain sans aucun surapprentissage. HISTORIQUE : à
      20h14, Jean-Luc avait répondu « 1 » à une première question qui disait à tort que le Sharpe dégonflé comptait
      déjà les réglages identiques comme un seul ; un agent a mesuré que c'est faux (ONC rend toujours au moins 2
      groupes) ; la décision de 20h14 est REMPLACÉE par celle de 20h21. Le N du Sharpe dégonflé ne change pas.
    ⑨ CE QUI CLOCHE — ① Deux versions SANS aucune opération (séries plates, E3-PBO-TOUTES) ne sont pas liées : le test
      d'A-1373 exige au moins un jour actif ; elles restent deux représentants (côté sévère). ② Une différence d'arrondi
      flottant au demi-centime pourrait séparer deux copies (⑨ ② de `liens_par_gains_identiques`) : côté sévère.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Aucune boucle Python au-delà des positions ; rend la main.
      [sort: non]
    """
    if not colonnes:
        return [], ""
    try:
        import numpy as np
    except ImportError as ex:
        return None, "numpy absent, identités au centime incalculables : %s" % ex
    liens = KR.liens_par_gains_identiques(np.asarray(colonnes, dtype=float))
    return [j for j in range(len(colonnes)) if not liens[:j, j].any()], ""


def _surapprentissage(racine, fiche, ops):
    """Mesure la probabilité de surapprentissage (PBO) de l'envoi de la fiche, sur les 70 %, toutes versions jouées.

    ① RÔLE — Donner à la grille la mesure `surapprentissage` du contrat (DETAILS_DES_CONTROLES : `pbo`,
      `nombre_d_essais`) — contrôle 5 de l'étape 5 de R-505 v2 : « LA PROBABILITÉ DE SURAPPRENTISSAGE, calculée sur les
      70 % sur toutes les versions, est reportée dans le verdict — EXIGÉE : au-dessus du seuil, la stratégie n'est pas
      validée » ; seuil 0,30 lu par la grille (clé `surapprentissage_maximum`, décision de Jean-Luc du 02-12-2026 à
      17h20, « Ok pour le 1, figé le 0,30 », A-1157).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, par `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE`
      (« JUGER_UNE_FICHE._surapprentissage »), une fois, après le jeu.
    ③ ENTRÉE — `racine` : le dépôt · `fiche` : la fiche jugée (clé `id`, et sa période pour la frontière) · `ops` :
      non lues (la PBO ne porte pas sur les 30 %).
    ④ CONDITIONS D'ENTRÉE — numpy installé (exigé par `MODULE_SURAPPRENTISSAGE`) ; le fichier des séries quotidiennes
      de l'envoi au chemin du contrat (`CONTRATS_DES_FICHIERS.SERIES_DES_VERSIONS_ENVOYEES`, posé par
      `PREPARER_J1PREP`) : depuis A-1294 (05-12-2026), le RELEVÉ des morceaux de séries de la chaîne, qui réunis
      redonnent à l'octet les séries de l'assemblage (une ligne par (version, séance), gains en euros, toutes les
      versions jouées qui ont des opérations).
    ⑤ SORTIE — DEUX valeurs : la mesure ou None ; et la raison (vide si mesurée). La mesure est : ① le dictionnaire de
      `MODULE_SURAPPRENTISSAGE.mesurer_le_surapprentissage` (dont `pbo`), `nombre_d_essais` RAMENÉ au nombre de
      versions jouées (chacune présente par son représentant), plus `representants_au_centime`, `frontiere_70_30`,
      `seances_70` et `unite` ; ou ② quand toutes les versions sont la même série au centime : SANS `pbo`,
      {`nombre_d_essais`, `representants_au_centime` = 1, `frontiere_70_30`, `seances_70`}, forme que lit
      `MODULE_JUGEMENT.pbo_sans_objet_au_centime` (SANS_OBJET en AFFICHAGE en cas 2).
      [rend: 2]
    ⑥ TRAITEMENT — ① la frontière 70/30 de la fiche au calendrier (`JUGE_DES_STRATEGIES.frontiere_au_calendrier`, la
      lecture de la porte au ⑤bis) ; aucune → None · ② les séries par LA lecture du contrat
      (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.lire_les_series_d_un_envoi`, relevé et morceaux vérifiés, A-1294) AVEC la
      frontière : une séance à la frontière ou après → refus (la PBO ne voit jamais les 30 %) · ③ calendrier = l'union triée des dates (forme creuse du
      contrat), chaque version alignée par `aligner_sur_le_calendrier` (0 les jours sans gain), versions triées ·
      ④ matrice séances × versions, chaque gain divisé par la mise d'un jeton (`MODULE_POSITIONS.CAPITAL`, lu dans le
      module de positions de la racine) : un RENDEMENT en fraction d'un jeton par séance · ④bis AVANT la matrice, les
      versions identiques au centime réunies (`representants_des_series_identiques`, sur les gains EN EUROS) : un seul
      représentant → la mesure ② de ⑤, sans PBO ; sinon la matrice ne porte que les représentants · ⑤
      `mesurer_le_surapprentissage` (CSCV, 16 blocs, `BLOCS_DE_LA_PBO`) ; `nombre_d_essais` ramené aux versions.
    ⑦ UNITÉ — Rendements : fraction de 100 000 € par séance ; PBO : fraction entre 0 et 1 ; versions.
    ⑧ POURQUOI — R-708 : l'algorithme existe (`MODULE_SURAPPRENTISSAGE.probabilite_de_surapprentissage`, CSCV de
      Bailey, Borwein, López de Prado et Zhu, « The Probability of Backtest Overfitting », Journal of Computational
      Finance 20(4), 2017, algorithme 2.3), et la matrice des 70 % aussi depuis le lot SERIESK (28-11-2026) : la
      raison de l'absence d'auteur (« tant que la moulinette ne rend pas le rendement quotidien du compte de chaque
      version », A-1071, W2b) est levée. Les MÊMES séries que k (`k_du_juge`) : une seule lecture des 70 %. La frontière
      est confrontée ici, alors que `k_du_juge` ne la passe pas (⑨ de `lire_les_series_par_version`). LA RÉUNION AU
      CENTIME (④bis) : décision de Jean-Luc du 18-12-2026 à 20h21, « 1 », à la question « Le contrôle de
      surapprentissage bloque toujours quand des réglages font exactement les mêmes achats. Avis de l'expert : réunir
      en un seul les réglages identiques au centime près, pour ce seul contrôle. C'est étroit : des réglages seulement
      voisins restent jugés sévèrement. » — 4 versions identiques donnaient une PBO de 1,0 (MESURÉ le 18-12-2026). Elle
      remplace la décision de 20h14, posée sur une question fausse (le Sharpe dégonflé ne réunit pas les identiques :
      ONC rend toujours au moins 2 groupes). La PBO sans objet est une EXCEPTION à R-505 ⑧ (SANS_OBJET en cas 1
      seulement). `nombre_d_essais` reste le nombre de versions : la garde de k (`ESSAIS_CONFRONTES_A_K`) mesure ce que
      la correction COUVRE, et chaque version est couverte par son représentant.
    ⑨ CE QUI CLOCHE — ① L'UNITÉ DIFFÈRE DU BANC B2 qui a fixé le seuil 0,30 (A-1157) : le banc découpe les rendements
      de `MODULE_COURBE_DU_COMPTE.courbe_du_compte` (gain ÷ capital ENGAGÉ ce jour-là) ; le fichier des séries ne porte
      que les gains en euros, divisés ici par UN jeton. Le classement des versions par Sharpe peut différer quand le
      nombre de positions ouvertes varie : QUESTION À JEAN-LUC (note M1FUS3). ② Une version sans aucune opération n'a
      pas de ligne dans le fichier (contrat) : elle n'entre pas dans la matrice, alors que le banc la gardait (colonne
      nulle). ③ La loi place ce calcul dans la moulinette (étape 3, « elle calcule la probabilité de surapprentissage sur
      TOUTES les versions ») ; il est fait ici, à la porte, sur ses séries — même nombre, un seul calcul (R-708).
      ④ `representants_au_centime` n'est pas au contrat (DETAILS_DES_CONTROLES ne porte que `pbo` et
      `nombre_d_essais`) : `MODULE_JUGEMENT._mesure` l'écarte quand la PBO est calculée, et le verdict ne dit pas sur
      combien de représentants elle l'a été (le champ `n_versions` du calcul non plus) — BACKLOG à ouvrir. ⑤ La forme
      « sans objet » n'est pas déclarée au contrat : elle vit ici (écrivain) et dans `pbo_sans_objet_au_centime`
      (lecteur), même noms de champs.
    ⑩ EFFET — Lit un fichier ; charge numpy et le module de positions de la racine.
    ⑪ TERMINAISON — Rend la main ; 12 870 coupures, bornées.
      [sort: non]
    """
    trente = JS.frontiere_au_calendrier(fiche, racine)
    if not trente:
        return None, "frontière 70/30 de la fiche illisible au calendrier : la PBO ne sait pas où s'arrêtent les 70 %"
    chemin = os.path.join(racine, C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=fiche.get("id")))
    par_version, r = KR.lire_les_series_d_un_envoi(racine, chemin, frontiere=trente[0])
    if par_version is None:
        return None, "séries des 70 %% : %s" % r.replace(chemin, os.path.relpath(chemin, racine))
    # E3-PBO-TOUTES (lot M2, 03-12-2026 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160 ③) : pour une fiche marquée de
    # moulinette, TOUTES les versions jouées entrent dans la matrice, celles sans opération comme une série plate.
    plates = None
    if VC.marque_de(fiche) is not None:
        jouees, r_j = _versions_jouees_de_l_envoi(racine, fiche)
        if jouees is None:
            return None, "PBO : %s" % r_j
        par_version, plates, r_c = series_de_toutes_les_versions_jouees(par_version, jouees)
        if par_version is None:
            return None, "PBO : %s" % r_c
    if len(par_version) < 2:
        return None, "PBO : %d version(s) dans les séries, il en faut au moins deux" % len(par_version)
    f_pos = JS.trouver(racine, "MODULE_POSITIONS.py")
    if not f_pos:
        return None, "module de positions introuvable sous la racine (la mise d'un jeton)"
    mise = float(JS.charger_module(f_pos, "pos_porte_pbo").CAPITAL)
    cal = sorted({d for v in par_version.values() for d in v})
    colonnes = [KR.aligner_sur_le_calendrier(par_version[v], cal) for v in sorted(par_version)]
    # décision de Jean-Luc du 18-12-2026 à 20h21 : AVANT la PBO SEULEMENT, les versions dont la série entière est
    # identique au centime comptent pour une (le test unique d'A-1373, sur les gains EN EUROS) ; un représentant par
    # groupe. Le N du Sharpe dégonflé n'en dépend pas (il a sa propre lecture des séries).
    garder, r_g = representants_des_series_identiques(colonnes)
    if garder is None:
        return None, "PBO : %s" % r_g
    if len(garder) == 1:
        return ({"nombre_d_essais": len(colonnes), "representants_au_centime": 1, "frontiere_70_30": trente[0],
                 "seances_70": len(cal)}, "")
    matrice = [[colonnes[j][i] / mise for j in garder] for i in range(len(cal))]
    try:
        import MODULE_SURAPPRENTISSAGE as SU
    except ImportError as ex:
        return None, "module de la PBO non chargé : %s" % ex
    m, r = SU.mesurer_le_surapprentissage(matrice)
    if m is None:
        return None, r
    # le nombre d'essais confronté à k (MODULE_JUGEMENT.ESSAIS_CONFRONTES_A_K) reste celui des VERSIONS couvertes :
    # chaque version est dans la matrice par son représentant
    m.update(nombre_d_essais=len(colonnes), frontiere_70_30=trente[0], seances_70=len(cal),
             unite="gain ÷ %.0f € par séance" % mise, representants_au_centime=len(garder))
    if plates is not None:
        m.update(versions_sans_operation_comptees_plates=plates)
    return m, ""


def _declaration_de_version_refusee(racine, fiche, decl):
    """Dit si la déclaration d'une version de moulinette n'est pas EXACTEMENT celle de sa mère (identifiant seul changé).

    ① RÔLE — Garder la date (et le contenu) de la déclaration d'une version : la porte ne juge une version que sur la
      ligne fabriquée depuis sa mère (T1, `DECLARER_LES_VERSIONS.ligne_de_la_version`), jamais sur une ligne datée
      autrement (défaut « 5b » de l'essai M1-FUSION2, 03-12-2026).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois, juste après la lecture de la déclaration (②bis), AVANT tout
      regard.
    ③ ENTRÉE — `racine` : le dépôt · `fiche` : la fiche jugée (ligne du registre) · `decl` : la déclaration rendue
      COMPLETE par `DECLARER_UNE_STRATEGIE.lire_la_declaration`.
    ④ CONDITIONS D'ENTRÉE — `decl` porte les champs de `CONTRATS_DES_FICHIERS.DECLARATION_DATEE`.
    ⑤ SORTIE — DEUX valeurs : la liste des champs qui diffèrent (dans l'ordre du contrat, `date_declaration` en tête
      s'il en est), vide si la fiche n'est pas marquée ou si tout est égal ; et la raison (vide si rien ne diffère).
      [rend: 2]
    ⑥ TRAITEMENT — ① `VERIFIER_LA_CHAINE.marque_de(fiche)` : None → ([], "") · ② `ligne_de_la_version(racine, id)` ;
      une ValueError, une OSError (fichier des déclarations absent) ou une marque mal formée → (["date_declaration"],
      la raison) : on ne juge pas une version dont
      la mère ne se relit pas · ③ chaque champ du contrat sauf `fiche_id` comparé, texte contre texte.
    ⑦ UNITÉ — Des champs.
    ⑧ POURQUOI — Décision de Jean-Luc du 03-12-2026 à 08h30 (A-1199, « 1 evidemment ») : chaque version reçoit SA ligne,
      « fabriquée depuis la déclaration de la fiche mère […] et écrite avant tout regard sur les 30 % ». La loi (R-505
      v2, étape 1) veut tout écrit et daté « AVANT tout calcul » : une version datée à sa fabrication (APRÈS la
      moulinette) paraîtrait déclarée avant le regard alors que ses réglages ont été choisis sur les 70 %. Avant ce
      geste, seule la répétition générale voyait l'écart (E5, sabotage S9) ; la lecture de la porte rendait COMPLETE.
    ⑨ CE QUI CLOCHE — ① La mère relue est sa DERNIÈRE déclaration (`ligne_de_la_version`, sans limite de date) : une
      mère redéclarée après la fabrication des versions rend toutes ses versions NON JUGEABLES (le côté strict).
      ② La garde vit dans la porte, pas dans `lire_la_declaration` : `DECLARER_UNE_STRATEGIE --controler` ne la voit
      pas.
    ⑩ EFFET — Lit le registre des stratégies et le fichier des déclarations.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        if VC.marque_de(fiche) is None:
            return [], ""
        attendue = DLV.ligne_de_la_version(racine, fiche.get("id"))
    except (ValueError, OSError, VC.Impossible) as ex:
        return ["date_declaration"], "déclaration de la mère illisible pour la version %s : %s: %s" % (
            fiche.get("id"), type(ex).__name__, ex)
    ecarts = [c for c in C.DECLARATION_DATEE if c != "fiche_id" and (decl.get(c) or "") != (attendue.get(c) or "")]
    ecarts.sort(key=lambda c: c != "date_declaration")
    if not ecarts:
        return [], ""
    return ecarts, ("la déclaration de la version %s n'est pas celle de sa mère, identifiant seul changé (A-1199) : "
                    "champs %s — par exemple date_declaration %r, celle de la mère %r"
                    % (fiche.get("id"), ecarts, decl.get("date_declaration"), attendue.get("date_declaration")))


def _mesureurs():
    """Rend les mesureurs DÉCLARÉS au contrat, résolus en fonctions : {clé : fonction ou None}, et leurs raisons.

    ① RÔLE — Lire `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE` (qui prend quelle mesure de la grille), sans le muter.
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois, après le jeu.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — Les modules nommés sont dans le dossier de ce fichier (sys.path).
    ⑤ SORTIE — DEUX valeurs : {clé : fonction} pour les mesureurs résolus ; {clé : raison} pour ceux dont le nom ne
      se résout pas (les mesures sans auteur n'y sont pas : la grille les nomme).
      [rend: 2]
    ⑥ TRAITEMENT — pour chaque clé du contrat : None → sautée ; « MODULE.fonction » → importer le module et
      prendre la fonction ; échec → la raison.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur J, D4 : le dictionnaire global de la porte était le canal par lequel un appelant faussait
      une mesure, et le SEUL chemin vers « Validée ». Déclarés au contrat, les mesureurs se branchent par un commit
      qui se relit (superviseur J, réponse 3d). Une copie neuve à chaque appel : la porte ne garde aucun état.
    ⑨ CE QUI CLOCHE — Ce n'est pas une défense : un appelant du même processus peut réassigner le dictionnaire du
      contrat (superviseur J, M4 ; limite J1, décidée par Jean-Luc le 12-11-2026 à 08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708).
    ⑩ EFFET — Importe les modules nommés (exécute leur code au premier import).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import importlib
    fonctions, raisons = {}, {}
    for cle, nom in dict(C.MESUREURS_DU_JUGE).items():
        if nom is None:
            continue                    # sans auteur : la grille rend le contrôle INCONNU et le nomme
        module, _p, fonction = str(nom).rpartition(".")
        try:
            fonctions[cle] = getattr(sys.modules.get(module) or importlib.import_module(module), fonction)
        except (ImportError, AttributeError, ValueError) as e:
            raisons[cle] = "mesureur %r introuvable : %s" % (nom, e)
    return fonctions, raisons


def _maintenant():
    """Rend l'instant présent, heure de Paris, en ISO avec son décalage.
    ① RÔLE — Dater le regard.
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « AAAA-MM-JJTHH:MM:SS+01:00 ».
      [rend: 1]
    ⑥ TRAITEMENT — lire l'horloge.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — `lire_la_declaration` exige un instant avec décalage.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]"""
    return datetime.now(PARIS).isoformat(timespec="seconds")


def _periodes_regardees(texte):
    """Lit le champ `part_regardee` de la déclaration en une liste de périodes (début, fin).

    ① RÔLE — Dire quelles années ont déjà été vues, selon la déclaration elle-même (CHAMPS_P0, `part_regardee` :
      « chaque période dont un résultat a été vu, avec la date du regard ; « aucune » s'écrit »).
    ② CONTEXTE D'APPEL — `_seances_hors_examen`, une fois par fiche de la lignée.
    ③ ENTRÉE — `texte` : la case telle qu'écrite.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des couples de dates (vide pour « aucune »), ou None ; et la raison.
      [rend: 2]
    ⑥ TRAITEMENT — ① « aucune » (casse et blancs ignorés) → [] · ② sinon relever chaque « AAAA-MM-JJ..AAAA-MM-JJ » et la
      lire par `TENIR_LE_REGISTRE_DES_ESSAIS._bornes` (la lecture des périodes du registre des essais, R-708) ·
      ③ aucune période lisible → None.
    ⑦ UNITÉ — Des jours.
    ⑧ POURQUOI — R-505, l'exception : « par défaut, une période dont un résultat a été vu ne prouve rien ».
    ⑨ CE QUI CLOCHE — ① Un texte libre sans période écrite « début..fin » (l'exemple du contrat, « 2000-2023, rejeu du
      28-10 ») rend None, donc INCONNU : plus strict, jamais plus large. ② `_bornes` est une fonction privée du
      registre des essais.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import re
    t = (texte or "").strip()
    if t.lower() == "aucune":
        return [], ""
    periodes = [TR._bornes(m) for m in re.findall(r"\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2}", t)]
    if not periodes or any(p is None for p in periodes):
        return None, "part_regardee sans période lisible « début..fin » : %r" % (t[:80],)
    return periodes, ""


def _seances_hors_examen(ops, decl, seances_d_examen, parts):
    """Compte les séances des opérations jugées qui ne sont pas des séances d'années jamais vues (R-505 ②).

    ① RÔLE — Donner à la grille `seances_hors_examen`, CALCULÉ sur les opérations (superviseur, point 3 ②), au lieu
      d'un zéro reçu.
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois, après le jeu.
    ③ ENTRÉE — `ops` : les opérations jouées (`date_entree`, `date_sortie`, AAAA-MM-JJ) · `decl` : la déclaration
      engagée · `seances_d_examen` : les séances du calendrier des années d'examen (textes AAAA-MM-JJ) · `parts` : les
      champs `part_regardee` de la fiche et de toute sa lignée (bilan de B2), ou None si la lignée est inconnue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le nombre (entier ≥ 0) ou None, et la raison.
      [rend: 2]
    ⑥ TRAITEMENT — Une séance d'achat ou de vente compte si ① elle n'est pas une séance d'examen du calendrier, ou
      ② elle tombe dans les années de réglage (`periode_conception`), ou ③ dans une période déjà regardée par la fiche
      OU sa lignée (`part_regardee` de chacune ; superviseur R-759, point 4 : le regard se compte sur la lignée). Une case illisible → None. L'exception « regard sans décision » n'est pas appliquée ici :
      une déclaration qui la porte rend None (voir ⑨).
    ⑦ UNITÉ — Des séances (une opération en apporte deux : son achat et sa vente).
    ⑧ POURQUOI — R-505 ② : « Refuser toute séance qui n'est pas une année d'examen » ; LE PRINCIPE : « une stratégie
      ne se prouve jamais sur les années qui ont servi à la trouver ou à la régler ». La VENTE compte : une opération
      revendue après la fin des années d'examen n'était vue ni par ② ni par ⑦ (note de B, tour 4, passe ①).
    ⑨ CE QUI CLOCHE — ① L'exception de R-505 (« une déclaration écrite et datée de Jean-Luc, pour une période et une
      fiche qu'elle nomme ») ne se lit pas par programme dans le champ `regard_sans_decision` d'aujourd'hui : la porte
      rend INCONNU plutôt que de l'appliquer ou de l'ignorer — question pour Jean-Luc (note J). Pour C5 (n°26), cela
      veut dire INCONNU tant que le champ n'a pas de forme lisible. ② La vente comptée hors examen est une lecture de
      J (la plus stricte) : à confirmer.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    from datetime import date
    if seances_d_examen is None:
        return None, "calendrier des années d'examen non lu"
    if (decl.get("regard_sans_decision") or "").strip():
        return None, ("exception « regard sans décision » déclarée : la porte ne sait pas la lire par programme "
                      "(question pour Jean-Luc)")
    reglage = TR._bornes((decl.get("periode_conception") or "").strip())
    if reglage is None:
        return None, "periode_conception illisible : %r" % (decl.get("periode_conception"),)
    if parts is None:
        return None, "lignée inconnue : les parts déjà regardées de la lignée ne sont pas lues"
    vues = []
    for texte in parts:
        v, raison = _periodes_regardees(texte)
        if v is None:
            return None, raison
        vues += v
    examen = set(seances_d_examen)
    interdites = [reglage] + vues
    n = 0
    for o in ops:
        for cle in ("date_entree", "date_sortie"):
            d = o.get(cle)
            if d not in examen or any(a <= date.fromisoformat(d) <= b for a, b in interdites):
                n += 1
    return n, ""


def _reglages_du_jeu(fiche):
    """Lit, sans rien jouer, les réglages de la fiche que le jeu des années d'examen lira : porte 0, seuils, horizon.

    ① RÔLE — LA lecture des réglages du jeu de la porte, à UN endroit, faite AVANT le regard pour qu'une fiche
      illisible soit refusée sans dépenser le regard unique ; le jeu reçoit ce qu'elle a lu (cause 7, 10-12-2026).
    ② CONTEXTE D'APPEL — `_preparer_le_jeu`, une fois par fiche (une fois par version d'un envoi), avant le regard ;
      l'épreuve P1 de la porte sans stop.
    ③ ENTRÉE — `fiche` : la fiche lue au registre des stratégies (un dictionnaire de cases, `quand_jouer` d'une version
      de moulinette déjà posé par `_avant_le_regard`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : {tp, sl, h} ou None ; la raison du refus en texte (vide si lisible). Exemples réels :
      C5E10-QA-V1 (`sl` « -2.5% ») → ({tp: 0,04, sl: 0,025, h: 20}, "") ; une version de moulinette à `sl`
      « sans stop » (la sœur qu'impose PREPARER, A-1225 ; ARRIVEE-FACTICE-FIXE-E01-0003 du test d'arrivée du
      10-12-2026) → ({…, sl: COMMUN.STOP_AUCUN, …}, "") ; `tp` « sans stop » → (None, « seuils illisibles : … »).
      [rend: 2]
    ⑥ TRAITEMENT — ① `JS.porte_0` (fiche incomplète → None) · ② `tp` et `sl` par
      `JS.seuil_de_la_fiche_ou_aucun` (« sans stop » → STOP_AUCUN ; « sans objectif » → OBJECTIF_AUCUN, A-1666 ; « clôture > MM5 » → une vente sur signal, A-645) ; une ValueError → None et son texte · ③ l'horizon
      par `JS.lire_horizon_ou_aucune` ; illisible → None.
    ⑦ UNITÉ — Seuils en FRACTIONS du prix d'entrée (ou STOP_AUCUN) ; horizon en séances (ou HORIZON_AUCUNE).
    ⑧ POURQUOI — Cause 6 du test d'arrivée (A-1372, mesurée le 10-12-2026 vers 10h47) : le jeu lisait `sl` par la
      lecture STRICTE (`seuil_de_la_fiche`), qui refuse « sans stop », alors que `porte_0` et `jouer` l'acceptent
      (`seuil_de_la_fiche_ou_aucun`, A-541, décision de Jean-Luc du 19-10-2026 à 20h22) : « ValueError: sl illisible :
      lu 'sans stop' », levée APRÈS l'inscription du regard unique — le regard était dépensé sans verdict. Deux
      lectures d'une même chose divergent toujours (R-708) : la lecture est ici, une fois, et la porte la fait AVANT
      le regard.
    ⑨ CE QUI CLOCHE — ① Le reste de ce que lit le jeu (cours, positions, signal) est préparé par `_preparer_le_jeu` ;
      `jouer`, le point mort et les mesureurs peuvent encore lever après le regard ; ce cas est dit en clair par
      `_echec_apres_le_regard`. ② « sans stop » n'a pas de point mort : le contrôle face au point mort
      est INCONNU pour une telle version (A-541 ④), comme dans `JUGE_DES_STRATEGIES.juger`.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    ok, manq, _b = (JS.porte_0(fiche) + (None,))[:3]
    if not ok:
        return None, "fiche refusée à la porte 0 : " + ", ".join(manq)
    try:
        tp, sl = JS.seuil_de_la_fiche_ou_aucun(fiche, "tp"), JS.seuil_de_la_fiche_ou_aucun(fiche, "sl")
    except ValueError as e:
        return None, "seuils illisibles : %s" % e
    h = JS.lire_horizon_ou_aucune(fiche.get("horizon"))
    if h is None:
        return None, "horizon illisible : lu %r" % (fiche.get("horizon"),)
    achat = JS.achat_de_la_fiche(fiche)   # A-1666 : une case de plus pour un achat à prix fixé seulement
    return dict({"tp": tp, "sl": sl, "h": h}, **({} if achat is None else {"achat": achat})), ""


# LE REFUS HORS CHAÎNE (A-1375, décision de Jean-Luc du Jeu 10-12-2026 à 13h01 : « 1 et explication partout ou
# necessaire en autoportant total », réponse « 1 » à « Ajouter l'examen à la fin de l'entraînement (recommandé) : dès que
# la moulinette a fini, le juge est lancé automatiquement, sur les mêmes cours. Toute stratégie suit ce chemin, toujours
# le même » ; option écartée : « Laisser aussi juger une stratégie sans entraînement, directement. Cela fait deux chemins
# à entretenir »). Une fiche sans chaîne de moulinette n'a ni entraînement ni cours fixés : la porte ne la juge pas, et
# le dit, AVANT tout regard. Ce texte remplace la question ouverte de la cause 7 (A-1372, 10-12-2026 : « sur quel fichier
# de cours la porte joue-t-elle une fiche qui n'a pas de chaîne ? ») : A-1375 l'a tranchée — sur aucun. Écrit UNE fois,
# lu par `_cours_de_la_porte` et les épreuves (R-708 : deux implémentations d'une même chose divergent toujours).
REFUS_HORS_CHAINE = (
    "HORS CHAÎNE, REFUSÉE AVANT TOUT REGARD (A-1375, décision de Jean-Luc du 10-12-2026 à 13h01, « un seul chemin ») : "
    "la fiche ne porte pas de marque de moulinette — toute stratégie passe d'abord par l'ENTRAÎNEMENT (la moulinette, "
    "sur les 70 % les plus anciens, programmes/ENCHAINER_LA_MOULINETTE.py) puis par l'EXAMEN FINAL (cette porte, sur "
    "les 30 % jamais vus, regard unique), lancé par l'étape « verdict » de la chaîne ; aucun regard n'est inscrit")


# L'UNIVERS « LISTE DE NOMS » REFUSÉ PAR RÈGLE À L'EXAMEN FINAL (A-1376, décision de Jean-Luc du Jeu 10-12-2026 à
# 13h42 : « Pas compris , pas le temps d'approfondir, mais je suis ta reco , note tout en autoportant partout ou
# necessaire », réponse à « 1. Refuser à l'examen les listes de noms fixées aujourd'hui, et accepter les listes écrites
# comme des règles (recommandé) · 2. Examiner quand même les listes de noms, avec un avertissement · 3. Attends »).
# POURQUOI : le biais du survivant — une liste de noms choisie aujourd'hui retient des sociétés dont on sait déjà
# qu'elles ont bien marché ; jouée sur le passé, elle « connaît les gagnants ». Le test honnête choisit, à chaque date,
# parmi les actions réellement dans le CAC 40 ce jour-là (A-780, Jean-Luc 14-11-2026 16h29 : « Les actions réellement
# dans le CAC 40 à chaque date ») : le mot CONTRATS.UNIVERS_COMPOSITION_DU_JOUR. Une liste écrite comme une RÈGLE
# applicable au passé (« les 5 plus grosses à chaque date ») passerait aussi, mais le contrat des fiches n'en connaît
# encore aucune (A-1376, RESTE OUVERT ②) : aujourd'hui, seul le mot passe. Le soir n'est pas concerné : une stratégie à
# liste de noms y garde sa liste. Écrit UNE fois (R-708), lu par `_preparer_le_jeu` et les épreuves ; « %s » reçoit la
# case univers telle qu'écrite.
REFUS_UNIVERS_LISTE_DE_NOMS = (
    "UNIVERS « %s » : LISTE DE NOMS, REFUSÉE PAR RÈGLE À L'EXAMEN FINAL, AVANT TOUT REGARD (A-1376, décision de "
    "Jean-Luc du 10-12-2026 à 13h42) — une liste de sociétés fixée aujourd'hui, jouée sur le passé, connaît déjà les "
    "gagnantes (biais du survivant) ; l'examen final ne juge que l'univers « COMPOSITION DU JOUR » (les actions "
    "réellement dans le CAC 40 à chaque date, A-780) ; aucune décision au contrat ne lève ce refus ; aucun regard "
    "n'est inscrit")


# LES TROIS ISSUES D'UNE EXCEPTION DE LA PORTE D'UN ENVOI, DITES PAR UNE NOTE SUR L'EXCEPTION (superviseur R-759 du
# 10-12-2026 sur 4b7de7e17, points 2 (a) et (c)) — écrites UNE fois, lues par l'étape ⑤ de la chaîne
# (programmes/ENCHAINER_LA_MOULINETTE.py, PROGRAMME_DU_VERDICT) : ① le regard a été inscrit, puis le jugement est tombé
# (`_echec_apres_le_regard`) ; ② le préenregistrement lui-même est tombé : on ne sait pas s'il a été poussé ; ③ rien
# n'a été préenregistré.
LIGNE_REGARD_DEPENSE = "REGARD UNIQUE DÉPENSÉ SANS VERDICT"
# LE MOTIF D'UNE VERSION JOUÉE SANS AUCUNE OPÉRATION (A-1377 ②, décision de Jean-Luc du 10-12-2026 à 17h33 :
# « NON TRANCHÉE — aucune opération », les autres versions de l'envoi gardant leur verdict). Il commence par
# « TROP PETIT », le motif de R-505 ⑫ pour trop peu d'observations (CONTRATS.MOTIFS_DE_NON_TRANCHEE, que le contrat
# VERDICT confronte par le début du texte) : zéro opération est le cas extrême de « trop petit ». Écrit UNE fois (R-708).
MOTIF_AUCUNE_OPERATION = "TROP PETIT — aucune opération"
NOTE_REGARD_INCERTAIN = ("REGARD INCERTAIN : le préenregistrement du regard unique est tombé ; il a pu être poussé — "
                         "toute relance attend la décision de Jean-Luc")
NOTE_AUCUN_REGARD_INSCRIT = "AUCUN REGARD INSCRIT : le jugement est tombé AVANT le préenregistrement du regard unique"


class RegardSansVerdict(RuntimeError):
    """Le jeu des années d'examen n'a rien rendu de jugeable APRÈS l'inscription du regard unique.

    ① RÔLE — Faire passer par `_echec_apres_le_regard` (inscription de l'échec, ligne « REGARD UNIQUE DÉPENSÉ SANS
      VERDICT ») un jeu qui rend None, ou zéro opération sur des années d'examen couvertes par les cours.
    ② CONTEXTE D'APPEL — Levée par `_apres_le_regard` ; attrapée par le `except` des deux portes.
    ③ ENTRÉE — Le texte de la cause.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Cause 7 du test d'arrivée (10-12-2026, A-1372 ; superviseur R-759, point 3 de son plan) : sur
      IND-001-RETEST, aucune séance d'examen dans les cours lus, « aucune opération », puis « NON TRANCHÉE » au motif
      « MESURE MANQUANTE », sans aucun message : le défaut d'A-1076 revenait en silence.
    ⑨ CE QUI CLOCHE — Le regard reste dépensé : l'exception le dit, elle ne le rend pas.
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
      [sort: non]
    """


def _cours_de_la_porte(racine, fiche):
    """Rend le fichier de cours sur lequel la porte joue les années d'examen d'une fiche : celui de SA chaîne.

    ① RÔLE — Donner à la porte les cours que la chaîne de la version a fixés à l'étape preparer, gardés par leur témoin
      — les mêmes que ceux des 70 % (`ENCHAINER_LA_MOULINETTE.options_de_cours`, lu, pas réécrit, R-708).
    ② CONTEXTE D'APPEL — `_preparer_le_jeu`, une fois par fiche (une fois par version d'un envoi), avant le regard.
    ③ ENTRÉE — `racine` : le dépôt jugé, qui porte la chaîne (posée par J1PREP) · `fiche` : la ligne du registre.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le chemin du fichier de cours relatif à `racine`, ou None ; la raison du refus ("" si
      rendu). Exemples : ARRIVEE-FACTICE-FIXE-E01-0003 (chaîne « 20 ans ») → (« temoins/TEMOIN_VINGT_ANS_…_18h50.csv »,
      "") ; une chaîne fixée « --cours-du-maitre » → (« donnees/cours_maitre.csv », "") ; IND-001-RETEST, non marquée
      → (None, REFUS_HORS_CHAINE).
      [rend: 2]
    ⑥ TRAITEMENT — ① `VERIFIER_LA_CHAINE.marque_de` : aucune marque → refus REFUS_HORS_CHAINE (A-1375) ; marque mal
      formée → refus · ② le dossier de la chaîne (`VERIFIER_LA_CHAINE.dossier`), son journal (`temoins`) : le témoin
      des cours (`ENCHAINER_LA_MOULINETTE.TEMOIN_DES_COURS`) absent, ou son fichier changé depuis le témoin
      (`VERIFIER_LA_CHAINE.sha`) → refus · ③ `options_de_cours` : [] → le fichier maître
      (`JUGE_DES_STRATEGIES.fichiers_de_cours`, son défaut, comme JOUER et le juge sans « --cours= ») ;
      [« --cours=<chemin> »] → ce chemin · toute Exception → refus nommé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Cause 7 du test d'arrivée (A-1372, mesurée le 10-12-2026) : la porte jouait les années d'examen sur
      `fichiers_de_cours(racine)[0]`, le maître (2024-01-02 → 2026-12-09), alors que la chaîne avait fixé les 20 ans
      (A-1076) : IND-001-RETEST, examen 2018-10-15 → 2023-12-29, 0 séance d'examen lue au maître, 1 336 aux 20 ans.
      Le superviseur R-759 (« DE FOND, MAIS INCOMPLET ») : un lecteur unique des cours pour la porte, aucun lecteur
      neuf ; hors chaîne, ne pas choisir en silence. A-1375 (Jean-Luc, 10-12-2026 à 13h01, « 1 » : « Toute stratégie
      suit ce chemin, toujours le même ») : hors chaîne, la porte REFUSE — l'examen final (les 30 %) ne se passe
      qu'après l'entraînement (les 70 %), sur les mêmes cours (R-505 v2, étapes 3 à 5).
    ⑨ CE QUI CLOCHE — ① Une fiche NON MARQUÉE est toujours refusée : `juger_une_fiche` ne juge plus aucune fiche
      (une fiche marquée s'y refuse déjà, « se juge par envoi ») ; c'est la décision A-1375 (un seul chemin), plus
      une question ouverte. Conséquence nommée dans la note de livraison : le cas 1 de R-505 (une stratégie figée,
      jugée sans réglage, sur toutes ses années d'examen) n'a plus de chemin.
      ② Le témoin est confronté au fichier, le journal à rien (même limite que `VERIFIER_LA_CHAINE.porte_du_juge`).
    ⑩ EFFET — Lit le journal et le fichier des cours de la chaîne.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import ENCHAINER_LA_MOULINETTE as ENCH     # les cours de la chaîne vivent là (A-1076, R-708)
    try:
        quoi = VC.marque_de(fiche)
        if quoi is None:
            return None, REFUS_HORS_CHAINE
        ch = VC.dossier(racine, *quoi)
        t = VC.temoins(ch)
        if ENCH.TEMOIN_DES_COURS in t:
            fichier, attendu = t[ENCH.TEMOIN_DES_COURS]
            vu = VC.sha(os.path.join(ch, fichier))
            if vu != attendu:
                return None, ("cours de la chaîne %s : le fichier %s a changé depuis son témoin (%s… attendu, %s… lu) "
                              "— les cours des 70 %% ne sont plus connus" % (ch, fichier, attendu[:12], (vu or "absent")[:12]))
        options = ENCH.options_de_cours(ch)     # lève Impossible sans témoin des cours (chaîne d'avant A-1076)
    except Exception as e:  # noqa: BLE001 — fermé par défaut, AVANT le regard : rien n'est inscrit ni joué
        return None, "cours de la chaîne illisibles (%s) : %s" % (type(e).__name__, e)
    if not options:
        return os.path.relpath(JS.fichiers_de_cours(racine)[0], racine), ""
    return options[0].split("=", 1)[1], ""


def _preparer_le_jeu(racine, fiche, bornes, delai_de_l_envoi=None):
    """Prépare, AVANT le regard, tout ce que le jeu des années d'examen lira ; rend None et la raison sinon.

    ① RÔLE — Que rien de ce que lit le jeu ne puisse échouer APRÈS l'inscription du regard unique : réglages, fichier
      de cours de la chaîne, univers (A-1376 : la composition du jour seule), couverture des années d'examen par ces
      cours, module des positions, signal, découpage, identité des valeurs, garde M de la composition du jour. Après le
      regard ne restent que `JUGE_DES_STRATEGIES.jouer` et les mesures.
    ② CONTEXTE D'APPEL — `_avant_le_regard` (⑤octies), une fois par fiche (une fois par version d'un envoi), avant le
      garde-fou de la grille ; les épreuves de la porte sans stop (P8, P9).
    ③ ENTRÉE — `racine` : le dépôt jugé · `fiche` : la ligne du registre (`quand_jouer` d'une version déjà posé par
      `_avant_le_regard`) · `bornes` : (début, fin) des années d'examen, en dates · `delai_de_l_envoi` : le délai
      chiffré le plus long des versions de l'envoi, en séances (`JOUER_LES_VERSIONS.delai_le_plus_long`, posé par
      `_juger_un_envoi_dans_la_fenetre`), ou None hors envoi (la fiche seule : son propre délai).
    ④ CONDITIONS D'ENTRÉE — `bornes` non None ; `delai_de_l_envoi` None ou un entier positif ou nul.
    ⑤ SORTIE — DEUX valeurs : {tp, sl, h, f_cours, cours, lecture, mnemo, mod_pos, signal, types_de_marche, univ,
      periode (la période des SIGNAUX : fin des achats reculée, `fin_des_achats_reculee`), annees_d_examen,
      recul_des_achats, couverture : {premiere, derniere, seances_d_examen_lues}} ou None ; la raison ("" si prêt). Exemple
      réel (mesuré le 10-12-2026) : IND-001-RETEST, examen 2018-10-15 → 2023-12-29 — sur le témoin des 20 ans,
      1 336 séances d'examen lues ; sur le maître, None, « la fiche commence le 2018-10-15, les cours lus le
      2024-01-02 — écart de plus d'un mois (A-1076) ».
      [rend: 2]
    ⑥ TRAITEMENT — ① `_reglages_du_jeu` · ② `_cours_de_la_porte` · ②bis (A-1376) la case univers : une liste de noms →
      None, REFUS_UNIVERS_LISTE_DE_NOMS (avant toute lecture de cours) ; le mot mêlé → None · ③ les cours par `lire_par_le_lecteur` (le lecteur
      unique du juge), avec la table des mnémoniques · ④ la couverture des années d'examen par
      `JOUER_LES_VERSIONS.couverture_des_cours` (le contrôle d'A-1076 ②, appelé, pas recopié) : un refus, ou aucune
      séance d'examen lue → None · ④ter les cours COUPÉS à la fin des années d'examen
      (`JOUER_LES_VERSIONS.cours_coupes_a`, décision de Jean-Luc du 18-12-2026 à 19h07 : une position encore ouverte
      ce jour-là est vendue à sa clôture, frais compris) · ④bis la fin des achats reculée (`fin_des_achats_reculee`, A-1100 appliquée à la
      porte, décision de Jean-Luc du 18-12-2026 à 16h30), du délai le plus long de l'ENVOI + 1 pour toutes ses versions
      (le plus long de `delai_de_l_envoi` et du délai de la fiche ; hors envoi, celui de la fiche) : un refus → None · ⑤ le module des positions (`trouver`, `charger_module`), le signal
      (`signal_de_la_fiche`), le découpage du jour même (`decoupage_pour_la_fiche`, A-1105) · ⑥ l'identité des valeurs
      par `valeurs_jouees` (la traduction de `jouer`, R-708) : un mnémonique absent des cours → None · ⑦ (A-1376) la
      garde M de la composition du jour, `JUGE_DES_STRATEGIES.garde_composition`, sur la période que `jouer` lui
      donne (première séance jouée, au plus tôt le début de l'examen, → dernière séance jouée) : un refus → None,
      « GARDE M AVANT LE REGARD (A-1376) : … » · toute Exception → None et sa raison.
    ⑦ UNITÉ — Seuils en fractions, horizon en séances ; des dates AAAA-MM-JJ ; des séances.
    ⑧ POURQUOI — Cause 7 du test d'arrivée (A-1372 ; superviseur R-759 du 10-12-2026, point 2) : le jeu lisait ses
      cours APRÈS le regard, et sur le maître ; « aucune opération » puis « NON TRANCHÉE » sans message. La propriété :
      tout ce qui peut échouer se vérifie avant le regard (cause 6 : les réglages, cause 7 : les cours, cause 8 : la
      garde M). A-1376 (Jean-Luc, 10-12-2026 à 13h42, « je suis ta reco ») : une liste de noms fixée aujourd'hui connaît
      déjà les gagnantes (biais du survivant) — refusée par RÈGLE, jamais par une ligne de code par stratégie
      (CONTRATS.UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE ne peut plus faire passer un verdict) ; la garde M de la
      composition du jour tombait APRÈS le regard (cause 8 du test d'arrivée, A-1372) : elle passe AVANT, seuil inchangé.
    ⑨ CE QUI CLOCHE — ① La garde M reste AUSSI dans `jouer`, après le regard, telle quelle : elle y refait la même
      mesure sur les mêmes cours et ne peut plus refuser ce que ⑦ a laissé passer (même fonction, même période) ; elle
      y garde l'exemption CONTRATS.UNIVERS_BORNES_ACCEPTES_SUR_LE_REGARD_UNIQUE, que plus aucune fiche à liste de noms
      n'atteint par cette porte. ①bis Une liste écrite comme une RÈGLE applicable au passé n'existe pas au contrat :
      elle est refusée comme une liste de noms (A-1376, RESTE OUVERT ②). ② Le nombre de séances n'est pas confronté au témoin figé
      (`JOUER_LES_VERSIONS.seances_qui_different_du_temoin`) : seuls les deux bouts et la présence de séances
      d'examen. ③ Les cours restent en mémoire, une copie par version d'un envoi, comme avant (ils l'étaient dans
      `etat["jeu"]`). ④ Le module de signal est chargé avant le regard, dans la fenêtre des chargements comme avant.
      ⑤ Les cours rendus (`cours`) sont COUPÉS à la fin des années d'examen : tout ce qui les lit après (le jeu, le
      test du pire, le hasard, la courbe du compte) ne voit plus aucune séance d'après ; la couverture
      (`couverture`) reste celle des cours lus en entier.
    ⑩ EFFET — Lit des fichiers ; charge le module des positions et le module de signal (leur code s'exécute).
    ⑪ TERMINAISON — Rend la main ; le chargement d'un module tiers peut ne pas revenir.
      [sort: non]
    """
    import JOUER_LES_VERSIONS as JV     # le contrôle de couverture d'A-1076 ② vit là (R-708)
    # A-1394 (Jean-Luc, 11-12-2026 à 12h20) : la règle du test « en supposant le pire » se lit EN PREMIER, avant le
    # regard ; illisible pour une fiche « composition du jour » → refus, aucun regard dépensé (superviseur R-759)
    try:
        _regle_du_pire = JS.regle_du_pire(racine)
    except Exception as e:  # noqa: BLE001 — une lecture impossible est une règle illisible
        _regle_du_pire = (None, "lecture impossible (%s : %s)" % (type(e).__name__, e))
    _refus_p = refus_du_pire_avant_le_regard(fiche, _regle_du_pire)
    if _refus_p:
        return None, _refus_p
    reglages, r_reglages = _reglages_du_jeu(fiche)
    if reglages is None:
        return None, r_reglages
    f_cours, r_cours = _cours_de_la_porte(racine, fiche)
    if f_cours is None:
        return None, r_cours
    # A-1376 : une liste de noms est refusée PAR RÈGLE, avant de lire les cours ; la lecture du mot est celle du juge
    # (`JUGE_DES_STRATEGIES.est_la_composition_du_jour`, R-708)
    try:
        composition = JS.est_la_composition_du_jour(fiche.get("univers") or "")
    except (ValueError, AttributeError) as e:
        return None, "univers illisible : %s" % e
    if not composition:
        return None, REFUS_UNIVERS_LISTE_DE_NOMS % (fiche.get("univers") or "").strip()
    periode = (bornes[0].isoformat(), bornes[1].isoformat())
    try:
        mnemo = JS.table_mnemoniques(JS.trouver(racine, "REFERENTIEL_VALEURS"))
        cours, lecture = JS.lire_par_le_lecteur(racine, f_cours, mnemo)
        seances = {b["date"] for serie in cours.values() for b in serie}
        premiere, derniere, dedans, refus = JV.couverture_des_cours(seances, periode)
        if refus or not dedans:
            return None, ("COUVERTURE DES COURS INSUFFISANTE (A-1076) : %s ; %s lu de %s à %s, %d séance(s) "
                          "d'examen %s → %s" % (refus or "aucune séance d'examen lue", f_cours, premiere, derniere,
                                                dedans, periode[0], periode[1]))
        # LES COURS S'ARRÊTENT À LA FIN DES ANNÉES D'EXAMEN. Décision de Jean-Luc du 18-12-2026 à 19h07, mot pour
        # mot : « Ok, fais le 1, mais tu mets tout les explications en autoportant partout où c'est nécessaire. » — le
        # « 1 » répondait à : « La stratégie détient encore une action quand la période de test se termine. 1. Vendre
        # au dernier cours de la période, frais compris, et l'écrire dans le verdict. » Le geste existait déjà : sur
        # des cours qui s'arrêtent, `jouer` vend une position encore ouverte à la DERNIÈRE CLÔTURE CONNUE, frais des
        # deux ordres payés (`MODULE_POSITIONS.vendre`, mode « vendre » ; A-1154, décision de Jean-Luc du 02-12-2026 à
        # 16h04 : comptée au dernier cours dans toutes les mesures). Couper les cours ici, AVANT le regard et avant la
        # garde M, fait que la garde M de la préparation et celle de `jouer` voient les MÊMES cours, et qu'aucune vente
        # ne tombe après la fin de l'examen (avant : SANOFI acheté le 2023-12-29, vendu le 2024-01-04, NON TRANCHÉE
        # (DONNÉES DE CHOIX), et le Sharpe dégonflé INCONNU pour tout l'envoi). La coupure est celle de la moulinette,
        # `JOUER_LES_VERSIONS.cours_coupes_a`, appelée et non recopiée (R-708 : deux implémentations divergent).
        cours_entiers = cours
        cours = JV.cours_coupes_a(cours, periode[1])
        f_pos = JS.trouver(racine, "MODULE_POSITIONS.py")
        if not f_pos:
            return None, "module de positions introuvable sous la racine"
        mod_pos = JS.charger_module(f_pos, "pos_porte")
        signal = JS.signal_de_la_fiche(racine, fiche)
        types_de_marche = JS.decoupage_pour_la_fiche(racine, fiche)
        univ, inconnus = JS.valeurs_jouees(fiche, cours, mnemo, lecture)   # la traduction de `jouer` (R-708)
        # LA FIN DES ACHATS RECULÉE AVANT LA FIN DES ANNÉES D'EXAMEN (décision de Jean-Luc du 18-12-2026 à 16h30,
        # « 1 », la règle d'A-1100 de la moulinette appliquée à la porte) : sans elle, un achat du dernier jour
        # d'examen revendait après (2023-12-29 → 2024-01-04 sur ARRIVEE-TEMOIN-FORT-E01-0001), `_seances_hors_examen`
        # comptait la vente et toute version tenant une position ce jour-là devenait NON TRANCHÉE (DONNÉES DE CHOIX).
        # Les années d'examen déclarées, leur calendrier et la garde `_seances_hors_examen` NE CHANGENT PAS : seule la
        # période des signaux passée à `jouer` (et au hasard) se termine plus tôt.
        # LE DÉLAI EST CELUI DE L'ENVOI, PAS CELUI DE LA VERSION (décision de Jean-Luc du 18-12-2026 à 16h30, « 1 » :
        # « délai + 1 », même règle qu'A-1100, où la moulinette prend le délai le plus long de TOUTES ses versions) :
        # une version « aucune » d'un envoi à 20 recule aussi de 21 séances, pas d'une (mesure de l'expert du
        # 18-12-2026 : SANOFI acheté le 2023-12-29, vendu le 2024-01-04 → NON TRANCHÉE (DONNÉES DE CHOIX)). Jamais
        # moins que le délai de la fiche elle-même ; hors envoi (None), le délai de la fiche.
        delai = reglages["h"] if delai_de_l_envoi is None else JV.delai_le_plus_long([reglages["h"], delai_de_l_envoi])
        periode_jouee, r_recul = fin_des_achats_reculee(cours, univ, periode, delai)
        # LA GARDE M DE LA COMPOSITION DU JOUR, AVANT LE REGARD (A-1376 ; cause 8 du test d'arrivée, A-1372 : dans
        # `JUGE_DES_STRATEGIES.jouer`, elle tombait APRÈS l'inscription du regard). LA fonction du juge,
        # `garde_composition` (R-708), sur la période que `jouer` lui donne : de la première séance jouée (au plus tôt
        # le début des années d'examen) à la dernière ; son seuil est le manque figé commun d'A-1382, sans dérogation
        # par fiche (A-1387, décision de Jean-Luc du 10-12-2026 à 23h21).
        _debuts = [str(cours[v][0]["date"]) for v in univ if cours[v]]
        _fins = [str(cours[v][-1]["date"]) for v in univ if cours[v]]
        _refus_m, _l_m = "", ""
        if _debuts:
            _l_m, _refus_m = JS.garde_composition(racine, fiche, (max(min(_debuts), periode[0]), max(_fins)), None,
                                                  cours, mnemo, lecture)
    except Exception as e:  # noqa: BLE001 — fermé par défaut, AVANT le regard : rien n'est inscrit ni joué
        return None, "préparation du jeu impossible (%s) : %s" % (type(e).__name__, e)
    if inconnus:
        return None, "valeur(s) de la fiche absente(s) des cours %s : %s (identité des valeurs)" % (
            f_cours, ", ".join(inconnus))
    if _refus_m:
        return None, "GARDE M AVANT LE REGARD (A-1376) : %s" % _refus_m.strip()
    if periode_jouee is None:
        return None, r_recul
    # LES FRAIS DE CHAQUE ACHAT POSSIBLE, AVANT LE REGARD (A-1504 ⑦ ; superviseur R-759 du 17-12-2026, TM-1 « RUSTINE,
    # À REPRENDRE ») : la stratégie et le hasard achètent la séance qui SUIT un signal de la période — le dernier signal
    # (2023-12-29) achète le 2024-01-02, hors de l'examen. Un achat que les frais ne chiffrent pas se voit ICI : NON
    # JUGEABLE, regard intact ; avant, il levait APRÈS le regard (regard dépensé pour rien).
    try:
        r_frais = frais_du_jeu_avant_le_regard(cours, univ, lecture, periode_jouee, mod_pos)
    except Exception as e:  # noqa: BLE001 — fermé par défaut, AVANT le regard (R-734) : rien n'est inscrit ni joué
        r_frais = MOTIF_FRAIS_AVANT_LE_REGARD % ("contrôle impossible (R-734) : %s: %s" % (type(e).__name__, e))
    if r_frais:
        return None, r_frais
    # L'HISTORIQUE DU RÉGLAGE, AVANT LE REGARD (A-1668) : le hasard à météo égale en a besoin à l'examen
    try:
        reglage, r_reglage = achats_du_reglage(racine, fiche, cours_entiers, lecture, mnemo, signal, mod_pos, types_de_marche)
    except Exception as e:  # noqa: BLE001 — fermé par défaut, AVANT le regard : rien n'est inscrit ni joué
        reglage, r_reglage = None, "%s : %s" % (type(e).__name__, e)
    if reglage is None:
        return None, "HISTORIQUE DU RÉGLAGE IMPOSSIBLE (A-1668), regard intact : %s" % r_reglage
    # A-1394, superviseur R-759 du 11-12-2026 : une fiche « composition du jour » dont la règle du pire ne se lit pas est
    # refusée AVANT le regard — aucun regard unique dépensé pour un verdict qui ne pourrait pas porter son test du pire
    return dict(reglages, f_cours=f_cours, cours=cours, lecture=lecture, mnemo=mnemo, mod_pos=mod_pos, signal=signal,
                types_de_marche=types_de_marche, univ=univ, periode=periode_jouee, annees_d_examen=periode,
                recul_des_achats=r_recul, ligne_m=_l_m, regle_du_pire=_regle_du_pire, reglage=reglage,
                couverture={"premiere": premiere, "derniere": derniere, "seances_d_examen_lues": dedans}), ""


def achats_du_reglage(racine, fiche, cours, lecture, mnemo, signal, mod_pos, types_de_marche):
    """Rejoue, AVANT le regard, la version sur ses années de réglage, et la confronte à la ligne de la moulinette.

    ① RÔLE — Donner au hasard « à météo égale » l'historique qu'il lui faut à l'examen (A-1668 ; relecteur du 28-12-2026, § 3).
    ② CONTEXTE D'APPEL — `_preparer_le_jeu`, une fois par fiche ; l'épreuve REGLAGE de la météo égale.
    ③ ENTRÉE — `racine` · `fiche` : la version jugée · `cours`, `lecture` : ceux de la chaîne, lus EN ENTIER (la frontière s'y calcule) ·
      `mnemo`, `signal`, `mod_pos`, `types_de_marche` : ceux du jeu.
    ④ CONDITIONS D'ENTRÉE — la fiche vient de la moulinette : elle a une ligne aux résultats assemblés de sa chaîne.
    ⑤ SORTIE — DEUX valeurs : {debut, fin, operations} ou None ; la raison ("" si prêt).
      [rend: 2]
    ⑥ TRAITEMENT — ① la ligne de la version ; les délais de TOUTES les versions de la chaîne, le plus long fixant la bande comme dans la
      moulinette · ② la dernière séance du réglage (`fin_de_la_partie_de_reglage`) · ③ `jeton_de_reglage` : il refuse la bande, l'examen,
      et une famille déjà jouée sur 2000-2023 · ④ `jouer`, cours COUPÉS à cette séance, sur la période de la ligne · ⑤ la même coupe que le
      tri : même nombre d'opérations, même gain au centime, sinon refus. Les chiffres ne sont pas affichés.
    ⑦ UNITÉ — Séances ; dates ; euros.
    ⑧ POURQUOI — Le reçu du regard ne change pas ; aucune année d'examen n'est lue ; toute panne arrive avant le regard, donc l'examen
      reste intact.
    ⑨ CE QUI CLOCHE — ① Une fiche hors moulinette, ou d'une famille déjà jouée (C5), est refusée : à dire à Jean-Luc. ② Toutes les
      opérations du réglage servent, celles que la purge retire comprises : l'argent y était investi.
    ⑩ EFFET — Exécute le signal et le module des positions.
    ⑪ TERMINAISON — Rend la main ; lève ce que lèvent ses appels (`_preparer_le_jeu` les rattrape, avant le regard).
      [sort: non]
    """
    import COMMUN
    import JOUER_LES_VERSIONS as JV
    lignes, r = _resultats_assembles_de_l_envoi(racine, fiche)
    ligne = next((l for l in lignes or [] if l.get("id_version") == fiche.get("id")), None)
    if ligne is None:
        return None, r or "version absente des résultats de sa chaîne"
    ok, manque, bornes = JS.porte_0(dict(fiche))
    if not ok:
        return None, "période de la fiche illisible : %s" % manque
    durees = [COMMUN.lire_horizon_ou_aucune(l["horizon"]) for l in lignes]
    chiffrees = [d for d in durees if d is not None and d is not COMMUN.HORIZON_AUCUNE]
    seances = {b["date"] for s in cours.values() for b in s}
    frontiere = J.frontiere_de_la_fiche(fiche, seances, bornes)
    dedans = {d for d in seances if bornes[0] <= d <= bornes[1]}
    fin, _ = J.fin_de_la_partie_de_reglage(dedans, max(chiffrees) if chiffrees else COMMUN.HORIZON_AUCUNE, frontiere)
    if frontiere != ligne["frontiere_70_30"]:
        return None, "la frontière %s n'est pas celle de la moulinette (%s)" % (frontiere, ligne["frontiere_70_30"])
    h = COMMUN.lire_horizon_ou_aucune(fiche.get("horizon"))
    jeton, motif = JS.jeton_de_reglage(racine, fiche, seances, bornes, h, fin, J)
    if jeton is None:
        return None, "jeton de réglage refusé : %s" % motif
    ops, inconnus = JS.jouer(fiche, JV.cours_coupes_a(cours, fin), mnemo, signal, mod_pos,
                             periode=(ligne["periode_debut"], ligne["periode_fin"]), lecture=lecture, recu=jeton,
                             types_de_marche=types_de_marche)
    if inconnus:
        return None, "valeurs absentes des cours : %s" % ", ".join(inconnus)
    r70 = J.coupure_70_30(J.operations_au_gain_juge(ops), dedans, horizon=h, frontiere=frontiere).get("res_70") or {"n": 0, "net": 0.0}
    if str(r70["n"]) != str(ligne["operations_70"]) or "%.2f" % r70["net"] != "%.2f" % float(ligne["gain_net_euros_70"]):
        return None, ("le réglage rejoué n'est pas celui de la moulinette : nombre d'opérations ou gain différent ; une table de frais, de taxes ou de "
                      "dividendes a peut-être changé depuis : rejouer la moulinette")
    return {"debut": ligne["periode_debut"], "fin": fin, "operations": ops}, ""


def fin_des_achats_reculee(cours, univ, periode, h):
    """Rend la période des SIGNAUX que la porte joue : du début des années d'examen à la fin des achats reculée.

    ① RÔLE — Qu'aucun achat de la porte ne puisse donner une vente après la fin des années d'examen (décision de
      Jean-Luc du 18-12-2026 à 16h30, « 1 » : « la porte recule la fin des achats avant la fin des années d'examen »).
    ② CONTEXTE D'APPEL — `_preparer_le_jeu`, une fois par fiche (une fois par version d'un envoi), AVANT le regard ;
      les épreuves P18 (sabotage S21) et P19 (sabotage S22) de tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py.
    ③ ENTRÉE — `cours` : {valeur : [barres {date, …}]} lus par le lecteur unique · `univ` : les valeurs jouées ·
      `periode` : (début, fin) des années d'examen, AAAA-MM-JJ · `h` : le délai à reculer, en séances, ou
      COMMUN.HORIZON_AUCUNE — dans un envoi, le délai le plus long de l'ENVOI (`_preparer_le_jeu`, décision de
      Jean-Luc du 18-12-2026 à 16h30) ; hors envoi, l'horizon de la fiche.
    ④ CONDITIONS D'ENTRÉE — Les cours couvrent les années d'examen (contrôle d'A-1076 ② déjà passé) · `h` n'est pas
      None (sinon ValueError, comme l'ancien `int(h)` : N1 du superviseur R-759 du 18-12-2026).
    ⑤ SORTIE — DEUX valeurs : (début, fin des achats) en AAAA-MM-JJ, ou None ; et le texte du recul (ou du refus).
      Exemple réel (mesuré le 18-12-2026, ARRIVEE-TEMOIN-FORT-E01-0001, examen 2018-10-15 → 2023-12-29, horizon 20,
      cours du témoin des 20 ans) → (("2018-10-15", "2023-11-28"), « FIN DES ACHATS RECULÉE : la stratégie n'a acheté
      que sur les signaux jusqu'au 2023-11-28, 21 séance(s) avant la fin des années d'examen (2023-12-29) … ») ; joué : 2 890 opérations, dernière vente le 2023-12-06, 0 séance
      hors examen (avant : 2 936 opérations, n°1979 2023-12-29 → 2024-01-04, NON TRANCHÉE).
      [rend: 2]
    ⑥ TRAITEMENT — ① le délai chiffré par `JOUER_LES_VERSIONS.delai_le_plus_long` : `h`, ou 0 pour « aucune » (le
      `h_max` de la moulinette, appelé, pas recopié) · ② pour
      chaque valeur jouée, ses dates de séance jusqu'à la fin des années d'examen ; seules les valeurs qui ont un cours
      à la dernière de ces séances comptent (comme `dates_fin` de JOUER_LES_VERSIONS : une valeur sortie de la cote
      tôt ne ramène pas la fin de toutes) · ③ la fin des achats par `JOUER_LES_VERSIONS.fin_utilisable` (le besoin
      « délai + 1 » séances après la fin), avec la fin des années d'examen comme fin de la fiche · ④ le recul par
      `recul_en_seances`, borné par `recul_maximum` (A-1100) : au-delà → None, en nommant la valeur qui limite.
    ⑦ UNITÉ — Des dates AAAA-MM-JJ ; des séances.
    ⑧ POURQUOI — Décision de Jean-Luc du 18-12-2026 à 16h30 (« 1 ») sur l'avis de l'expert du même jour (§3.2) : la
      porte laissait acheter jusqu'au dernier jour d'examen, la vente tombait après (opération n°1979, 2023-12-29 →
      2024-01-04), `_seances_hors_examen` la comptait (« La VENTE compte »), et un oracle à 100 % de réussite
      recevait NON TRANCHÉE (DONNÉES DE CHOIX). La même règle qu'A-1100 pour la moulinette (« le recul est calculé =
      le délai le plus long de la liste des versions + 1 (la séance d'achat) », Jean-Luc, 27-11-2026 à 19h29) : les
      quatre fonctions sont APPELÉES, pas recopiées (R-708 : deux implémentations d'une même chose divergent toujours).
      Le délai reçu est celui de l'envoi (décision de Jean-Luc du 18-12-2026 à 16h30, « 1 », « délai + 1 », même
      règle qu'A-1100) : toutes les versions d'un envoi reculent de la même façon, comme dans la moulinette.
    ⑨ CE QUI CLOCHE — ① Une version « sans délai » (horizon « aucune ») recule du délai le plus long de l'envoi + 1 ;
      seule dans son envoi (ou hors envoi), d'une séance. Ses positions encore ouvertes au-delà de ce recul ne
      sortent plus après la fin des années d'examen : depuis la décision de Jean-Luc du 18-12-2026 à 19h07, les cours
      s'y arrêtent (`_preparer_le_jeu`) et elles sont vendues à la clôture de la dernière séance, frais compris, et
      comptées dans le verdict (`positions_soldees_a_la_fin_de_l_examen`). ② Une valeur jouée avec un trou dans ses
      cours compte ses séances, pas celles du calendrier : sa vente peut tomber plus tard ; la garde la bloque alors.
      ③ La composition du jour n'est pas filtrée par `dans_l_indice` comme dans JOUER_LES_VERSIONS : toute valeur
      cotée à la dernière séance d'examen compte (plus de valeurs, jamais une fin plus tardive).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError si `h` est None. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    import JOUER_LES_VERSIONS as JV     # A-1100 vit là : `fin_utilisable`, `recul_en_seances`, `recul_maximum` (R-708)
    if h is None:
        # N1 du superviseur R-759 du 18-12-2026 : `delai_le_plus_long` ignore un délai illisible en silence (il le
        # doit, pour l'envoi) ; ici un délai illisible ferait reculer d'une seule séance sans le dire — l'ancien
        # `int(h)` levait, la garde le refait
        raise ValueError("fin des achats de la porte : délai illisible (None) — `_reglages_du_jeu` aurait dû le refuser")
    h_max = JV.delai_le_plus_long([h])     # 0 pour « aucune », comme le `h_max` de la moulinette (R-708)
    dates = {v: sorted({str(b["date"]) for b in cours.get(v) or [] if str(b["date"]) <= periode[1]}) for v in univ}
    dates = {v: ds for v, ds in dates.items() if ds}
    if not dates:
        return None, "FIN DES ACHATS DE LA PORTE : aucune valeur jouée n'a de cours dans les années d'examen"
    derniere = max(ds[-1] for ds in dates.values())
    dates = {v: ds for v, ds in dates.items() if ds[-1] == derniere}
    fin, limite = JV.fin_utilisable(dates, periode[0], periode[1], h_max)
    if fin is None:
        return None, ("FIN DES ACHATS DE LA PORTE IMPOSSIBLE : pas assez de séances d'examen pour %s et le délai %d "
                      "(A-1100)" % (limite, h_max))
    recul, recul_max = JV.recul_en_seances(dates, fin, periode[1]), JV.recul_maximum(h_max)
    if recul > recul_max:
        return None, ("FIN DES ACHATS DE LA PORTE REFUSÉE : elle recule de %d séances (au plus %d, %s), ramenée au %s "
                      "par %s" % (recul, recul_max, JV.DECISION_DU_RECUL, fin, limite))
    return (periode[0], fin), (TEXTE_DU_RECUL_DES_ACHATS % (fin, recul, periode[1], h_max, recul_max))


# LA PHRASE DU RECUL, ÉCRITE UNE FOIS (le verdict la porte telle quelle, `lignes_de_la_fin_de_l_examen`). Elle dit ce qui
# a été fait, pourquoi, et qui l'a décidé, sans rien supposer connu ; « %s » : la fin des achats, le nombre de séances
# de recul, la fin des années d'examen, le délai le plus long des versions jugées ensemble, le recul permis.
TEXTE_DU_RECUL_DES_ACHATS = (
    "FIN DES ACHATS RECULÉE : la stratégie n'a acheté que sur les signaux jusqu'au %s, %d séance(s) avant la fin des "
    "années d'examen (%s), pour que chaque achat ait le temps d'être revendu avant la fin de l'examen. Le recul vaut "
    "le délai le plus long des versions jugées ensemble plus la séance d'achat (délai %d + 1, au plus %d séances) : "
    "décision de Jean-Luc du 18-12-2026 à 16h30 (« 1 »), la même règle que la moulinette (A-1100, Jean-Luc, "
    "27-11-2026 à 19h29 : « le délai le plus long de la liste des versions + 1 »).")

# LA PHRASE DES POSITIONS SOLDÉES À LA FIN DE L'EXAMEN, ÉCRITE UNE FOIS ; « %s » : le nombre de positions, la fin des
# années d'examen.
TEXTE_DES_POSITIONS_SOLDEES = (
    "POSITIONS SOLDÉES À LA FIN DE L'EXAMEN : %d position(s) encore ouverte(s) à la dernière séance des années "
    "d'examen (%s) a/ont été vendue(s) à la clôture de cette séance, frais compris, et comptée(s) dans toutes les "
    "mesures comme une vente ordinaire ; les séances d'après ne sont pas jouées (leurs cours sont lus pour vérifier "
    "la couverture, puis écartés avant le jeu). Décision de Jean-Luc du 18-12-2026 à "
    "19h07 (« 1 ») : « Vendre au dernier cours de la période, frais compris, et l'écrire dans le verdict ».")


def positions_soldees_a_la_fin_de_l_examen(ops, prep):
    """Rend les opérations d'un jeu de la porte qui étaient ENCORE OUVERTES à la dernière séance des années d'examen,
    et que `jouer` a donc vendues à la clôture de cette séance.

    ① RÔLE — Compter, pour le verdict, les positions soldées par la fin des années d'examen (décision de Jean-Luc du
      18-12-2026 à 19h07 : « vendre au dernier cours de la période, frais compris, et l'écrire dans le verdict »).
    ② CONTEXTE D'APPEL — `_jouer_les_annees_d_examen`, une fois par fiche, juste après `jouer` ; l'épreuve P20 de
      tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py (sabotage S23) ; l'épreuve P21 (vrai chemin, sabotages
      S24 et S26).
    ③ ENTRÉE — `ops` : les opérations rendues par `jouer` (cases valeur, date_entree, date_sortie, motif) · `prep` :
      le rendu de `_preparer_le_jeu` (cours COUPÉS à la fin des années d'examen, `annees_d_examen`, tp, sl, h,
      lecture, mod_pos).
    ④ CONDITIONS D'ENTRÉE — `prep` porte `annees_d_examen` (sinon ValueError : `_preparer_le_jeu` la pose
      toujours, son absence est une préparation fausse) · chaque date d'entrée est une séance de la série de sa
      valeur (sinon ValueError de `JUGE_DES_STRATEGIES._encore_detenue`).
    ⑤ SORTIE — UNE valeur : la liste de ces opérations (mêmes objets, ordre gardé), vide s'il n'y en a aucune ;
      jamais None (D2 du superviseur R-759 du 18-12-2026 : un None faisait disparaître la phrase du verdict sans
      bruit ; il ne servait qu'aux préparations fabriquées des épreuves P12 et P26 du test du pire, complétées
      depuis). Exemple (épreuve P20, 18-12-2026) : une version « aucune » achetée le 2024-12-18 sur des cours qui ne touchent
      jamais l'objectif, examen jusqu'au 2024-12-31 → 1 opération, vendue le 2024-12-31 à la clôture, motif
      FIN_DES_DONNEES.
      [rend: 1]
    ⑥ TRAITEMENT — Une opération compte si : ① elle est vendue le jour de la DERNIÈRE séance des années d'examen
      présente dans les cours, et ce jour est la dernière barre de sa série ; ② elle n'est pas sortie sur un seuil
      (motif ni « SL » ni « TP ») ; ③ la seule décision de vente du dépôt, `MODULE_POSITIONS.vendre` en mode
      « garder », dit qu'elle était encore détenue (`JUGE_DES_STRATEGIES._encore_detenue`, appelée, pas recopiée) —
      ce qui distingue une vente à l'échéance ce jour-là d'une vente forcée par la fin des cours (le motif seul ne
      le dit pas : une version à délai chiffré forcée porte « HORIZON », une version « aucune » « FIN_DES_DONNEES »).
    ⑦ UNITÉ — Des opérations.
    ⑧ POURQUOI — Décision de Jean-Luc du 18-12-2026 à 19h07, mot pour mot : « Ok, fais le 1, mais tu mets tout les
      explications en autoportant partout où c'est nécessaire. » ; le « 1 » : « La stratégie détient encore une
      action quand la période de test se termine. 1. Vendre au dernier cours de la période, frais compris, et
      l'écrire dans le verdict. » La vente elle-même est faite par `jouer` sur les cours coupés (`_preparer_le_jeu`) ;
      cette fonction ne fait que COMPTER, pour que le verdict le dise.
    ⑨ CE QUI CLOCHE — ① Appelle une fonction privée du juge (`_encore_detenue`) : la seule qui sache poser la
      question à `vendre` ; un renommage chez le juge la casserait ici. ② Une valeur sans cours le dernier jour
      d'examen (trou, suspension) n'est pas comptée ici : sa position s'arrête à sa dernière barre d'avant, et c'est
      le test du pire (A-1388) qui la traite. ③ Rien n'est compté si les cours ne vont pas jusqu'au dernier jour
      d'examen (la couverture l'a vérifié avant le regard).
    ⑩ EFFET — Lit la table des dividendes (par `_encore_detenue`).
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (années d'examen absentes de `prep` ; date d'entrée absente
      de sa série) et ce que lève `vendre`.
      Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if not prep.get("annees_d_examen"):
        # D2 du superviseur R-759 du 18-12-2026 : `_preparer_le_jeu` pose TOUJOURS les années d'examen ; leur absence
        # est une préparation fausse (un contrat rompu), pas un cas de données — elle se dit par une erreur, jamais par
        # un silence qui retirerait du verdict la phrase exigée par Jean-Luc le 18-12-2026 à 19h07
        raise ValueError("positions soldées à la fin de l'examen : la préparation du jeu ne porte pas les années "
                         "d'examen (`annees_d_examen`), que `_preparer_le_jeu` pose toujours — rien ne se compte")
    cours, fin_examen = prep["cours"], prep["annees_d_examen"][1]
    derniere = max((str(s_[-1]["date"]) for s_ in cours.values() if s_), default="")
    if not derniere or derniere > fin_examen:
        return []
    soldees = []
    for o in ops or []:
        serie = cours.get(o["valeur"]) or []
        if (o.get("date_sortie") != derniere or not serie or str(serie[-1]["date"]) != derniere
                or str(o.get("motif")).startswith(("SL", "TP"))):
            continue
        dates = [str(b["date"]) for b in serie]
        if JS._encore_detenue(o, serie, dates, prep["tp"], prep["sl"], prep["h"], prep["lecture"], prep["mod_pos"]):
            soldees.append(o)
    return soldees


def lignes_de_la_fin_de_l_examen(jeu):
    """Rend les phrases que le verdict porte sur la fin des années d'examen : le recul de la fin des achats, et le
    nombre de positions soldées au dernier cours.

    ① RÔLE — Que le verdict DISE, en phrases complètes, les deux gestes de la porte sur la fin de l'examen (défaut
      B1 du superviseur R-759 du 18-12-2026 à 17h03 : le recul n'était ni dans le jeu ni dans le verdict ; décision
      de Jean-Luc du 18-12-2026 à 19h07 : « l'écrire dans le verdict »).
    ② CONTEXTE D'APPEL — `_rendre`, une fois par fiche ; l'épreuve P20.
    ③ ENTRÉE — `jeu` : le rendu de `_jouer_les_annees_d_examen` (cases `recul_des_achats`, `annees_d_examen`,
      `soldees_a_la_fin_de_l_examen`), ou un dictionnaire vide (aucun jeu).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de 0 à 2 textes (vide sans jeu ; la phrase du recul si elle est connue ; la
      phrase des positions soldées si leur nombre est connu, même à 0).
      [rend: 1]
    ⑥ TRAITEMENT — Recopier la phrase du recul (TEXTE_DU_RECUL_DES_ACHATS, remplie par `fin_des_achats_reculee`) ;
      remplir TEXTE_DES_POSITIONS_SOLDEES avec le nombre et la fin des années d'examen.
    ⑦ UNITÉ — Un nombre de positions ; des dates.
    ⑧ POURQUOI — Voir ①. Le nombre est dit même à zéro : « aucune position soldée » est une information, et son
      absence ferait croire que la question n'a pas été posée.
    ⑨ CE QUI CLOCHE — Les phrases n'apparaissent que si le jeu a eu lieu (après le regard) : une sortie anticipée
      n'en porte aucune.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    lignes = []
    if jeu.get("recul_des_achats"):
        lignes.append(jeu["recul_des_achats"])
    if jeu.get("soldees_a_la_fin_de_l_examen") is not None and jeu.get("annees_d_examen"):
        lignes.append(TEXTE_DES_POSITIONS_SOLDEES % (jeu["soldees_a_la_fin_de_l_examen"], jeu["annees_d_examen"][1]))
    return lignes


MOTIF_FRAIS_AVANT_LE_REGARD = ("FRAIS NON CHIFFRABLES AVANT LE REGARD (A-1504 ⑦, A-550) : %s — aucun frais n'est "
                               "inventé ; la liste se relève à la source (A-550). Le regard n'est pas consommé.")


def frais_du_jeu_avant_le_regard(cours, univ, lecture, periode, mod_pos):
    """Rend "" si chaque achat possible du jeu se chiffre, sinon le refus qui nomme chaque valeur et chaque année.

    ① RÔLE — Voir AVANT le regard unique un achat que les frais ne chiffrent pas (donnees/VALEURS_TTF.csv sans ligne
      pour la valeur cette année-là), pour la stratégie ET pour le hasard, au lieu de le découvrir au jeu, regard dépensé.
    ② CONTEXTE D'APPEL — `_preparer_le_jeu`, une fois par fiche (une fois par version d'un envoi), après la garde M ;
      l'épreuve tests/EPREUVES_DES_FRAIS_AVANT_LE_REGARD_Jeu_17-12-2026.py.
    ③ ENTRÉE — `cours` : {clé : séances} du lecteur unique · `univ` : les clés jouées (`valeurs_jouees`) · `lecture` :
      le second rendu de `lire_par_le_lecteur`, ou None · `periode` : (début, fin) des années d'examen, AAAA-MM-JJ ·
      `mod_pos` : le module des positions chargé.
    ④ CONDITIONS D'ENTRÉE — `periode` non None.
    ⑤ SORTIE — UNE valeur : "" si tout se chiffre ; sinon MOTIF_FRAIS_AVANT_LE_REGARD rempli, « EDEN en 2024 ; … ».
      Exemple réel (donnees/VALEURS_TTF.csv du dépôt, 17-12-2026) : 18 valeurs présentes en 2023 n'ont aucune ligne en
      2024 (ALO ALU ATO EDEN EDF FR GTO LG LI NOKIA SOLB SW TEC TEP UG VIV VK WLN) ; une version dont l'univers en
      contient une le 2023-12-29 rend « EDEN en 2024 ».
      [rend: 1]
    ⑥ TRAITEMENT — ① pour chaque valeur de `univ` présente dans `cours`, chaque séance d'achat j dont la veille (la
      séance du signal) tombe dans `periode` et que `JUGE_DES_STRATEGIES.achat_admis` permet — LA règle d'achat de
      `jouer` et du hasard (`MODULE_JUGEMENT.etalon_hasard`, R-708) ; ② garder la première séance de chaque mois, et
      TOUTE séance d'achat après la fin de la période (la première séance qui suit la fin) ; ③ la boucle du contrat,
      `CONTRATS_DES_FICHIERS.frais_non_chiffrables`, sous le barème des verdicts (`JUGE_DES_STRATEGIES.bareme_des_verdicts`,
      comme JOUER_LES_VERSIONS) ; ④ un manque → le refus ; ContratImpossible (frais illisibles : le contrôle n'a pas
      tourné, R-734) → le refus aussi, qui le dit.
    ⑦ UNITÉ — Des dates AAAA-MM-JJ ; des années.
    ⑧ POURQUOI — Superviseur R-759 du 17-12-2026 sur TM-1 : « on ne dépense pas un regard irréversible sur un manque
      qu'on peut voir avant ». Reprise appliquée par délégation de Jean-Luc (16-12-2026 07h22 : « Tu as délégation pour
      terminer tout les traitements selon les avis de l'expert », rappelée le 17-12-2026 07h22). La boucle existe déjà
      (R-708 : deux écritures d'une même chose divergent toujours) : elle est appelée, pas réécrite.
    ⑨ CE QUI CLOCHE — ① Une séance par mois : les listes de la taxe sont annuelles ; un barème qui changerait en cours de
      mois n'est vu qu'à sa première séance du mois (mais un barème illisible lève quel que soit le jour). ② La boucle
      du contrat compte « deux lignes ou plus » (VALEURS_TTF corrompu) comme un manque : refus ici aussi, regard intact,
      mais nommé « manque » (BACKLOG A-1504 ⑦). ③ L'action tirée au hasard (affichage) est achetée la même séance que la
      vraie : couverte ; une autre règle d'achat ajoutée au hasard ne le serait pas.
    ⑩ EFFET — Lit le barème et VALEURS_TTF par le module des positions ; n'écrit rien.
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    a_chiffrer = []
    for v in sorted(x for x in univ if x in cours):
        s, mois, apres = cours[v], {}, []
        for j in range(1, len(s)):
            d_sig, d_ach = str(s[j - 1]["date"]), str(s[j]["date"])
            if not (periode[0] <= d_sig <= periode[1]) or not JS.achat_admis(v, s, j, lecture):
                continue
            if d_ach > periode[1]:
                apres.append(d_ach)
            else:
                mois.setdefault(d_ach[:7], d_ach)
        dates = sorted(set(mois.values()) | set(apres))
        if dates:
            a_chiffrer.append((v, [v], dates))
    try:
        manque = C.frais_non_chiffrables(mod_pos, JS.bareme_des_verdicts(None, mod_pos), a_chiffrer)
    except C.ContratImpossible as e:
        return MOTIF_FRAIS_AVANT_LE_REGARD % ("contrôle impossible (R-734) : %s" % e)
    if not manque:
        return ""
    return MOTIF_FRAIS_AVANT_LE_REGARD % " ; ".join("%s en %s" % (v, ", ".join(a)) for v, a in manque)


def refus_du_pire_avant_le_regard(fiche, regle_lue):
    """Rend le refus, AVANT le regard, d'une fiche « composition du jour » dont la règle du pire ne se lit pas, ou "".

    ① RÔLE — Ne jamais dépenser le regard unique pour un verdict qui ne pourrait pas porter son test du pire.
    ② CONTEXTE D'APPEL — `_preparer_le_jeu`, avant le regard ; l'épreuve tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py
      (P16, sabotage X19).
    ③ ENTRÉE — `fiche` : la fiche · `regle_lue` : le rendu de `JUGE_DES_STRATEGIES.regle_du_pire` (règle ou None, motif).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte du refus, ou "" (fiche à univers écrit, ou règle lue).
      [rend: 1]
    ⑥ TRAITEMENT — composition du jour ET règle None → « RÈGLE DU PIRE ILLISIBLE AVANT LE REGARD … ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1394 (décision de Jean-Luc du Ven 11-12-2026 à 12h20, « 1 avec documentation en autoportant total
      partout ou il faut ») : le verdict de l'examen final porte le test « en supposant le pire » (A-1388). Superviseur
      R-759 du 11-12-2026 (BLOQUANT, défaut 3) : une règle illisible n'était découverte qu'APRÈS le regard ; le regard
      unique (les 30 % ne se regardent qu'une fois) était dépensé pour un verdict NON TRANCHÉE. Le refus avant le regard
      ne dépense rien ; on répare la règle et on rejuge.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if JS.est_la_composition_du_jour(fiche.get("univers", "")) and regle_lue[0] is None:
        return "RÈGLE DU PIRE ILLISIBLE AVANT LE REGARD (A-1394, A-1388) : %s" % regle_lue[1]
    return ""


def _echec_apres_le_regard(racine, nom, e):
    """Inscrit l'échec d'un jugement tombé APRÈS l'inscription du regard unique, et le DIT en clair.

    ① RÔLE — Qu'aucune erreur après le regard ne le dépense en silence : l'échec est inscrit au registre des essais
      sous le nom du regard, une ligne « REGARD UNIQUE DÉPENSÉ SANS VERDICT » part sur la sortie d'erreur, et la même
      phrase est attachée à l'exception (note), que l'appelant relève ensuite.
    ② CONTEXTE D'APPEL — `_juger_une_fiche_dans_la_fenetre` et `_juger_un_envoi_dans_la_fenetre`, dans leur `except`
      qui suit le préenregistrement, une fois ; l'appelant relève `e` juste après.
    ③ ENTRÉE — `racine` : le dépôt · `nom` : le nom du préenregistrement (le regard) · `e` : l'exception attrapée.
    ④ CONDITIONS D'ENTRÉE — Le regard `nom` est préenregistré (poussé) au registre des essais.
    ⑤ SORTIE — Aucune valeur ; `e` reçoit une note.
      [rend: rien]
    ⑥ TRAITEMENT — ① `TR.inscrire_le_resultat(racine, nom, echec=…)` ; s'il lève une Exception, la trace le dit
      (« ÉCHEC NON INSCRIT ») au lieu de masquer la cause première · ② écrire la ligne sur la sortie d'erreur ·
      ③ `e.add_note` de la même ligne.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Test d'arrivée du 10-12-2026 (A-1372, cause 6) : « ValueError: sl illisible : lu 'sans stop' » après
      le regard ; sur le vrai dépôt, le regard unique aurait été dépensé sans verdict, et la sortie ne nommait ni le
      regard ni sa perte. A-226 (« même une expérience sans résultat est enregistrée ») : l'échec s'inscrit ; il doit
      aussi se lire. Avant, une inscription qui levait remplaçait la cause première dans la sortie.
    ⑨ CE QUI CLOCHE — ① Le regard reste dépensé : cette fonction le dit, elle ne le rend pas. ② Une interruption
      (KeyboardInterrupt) pendant l'inscription n'est pas attrapée : elle remplace la cause, comme avant.
    ⑩ EFFET — Pousse une entrée RESULTAT (échec) sur la branche des regards ; écrit une ligne sur la sortie d'erreur ;
      ajoute une note à `e`.
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir (inscription).
      [sort: non]
    """
    cause = "%s: %s" % (type(e).__name__, e)
    try:
        TR.inscrire_le_resultat(racine, nom, echec=cause)
        trace = "échec inscrit au registre des essais sous ce regard"
    except Exception as e2:     # la cause première ne doit pas disparaître derrière l'inscription
        trace = "ÉCHEC NON INSCRIT (%s: %s) : le regard reste inscrit SANS résultat" % (type(e2).__name__, e2)
    ligne = "%s (cause : %s) — regard %s ; %s" % (LIGNE_REGARD_DEPENSE, cause[:400], nom, trace)
    print(ligne, file=sys.stderr, flush=True)
    e.add_note(ligne)


def _jouer_les_annees_d_examen(fiche, prep, recu):
    """Rejoue la fiche sur ses années d'examen, avec ce que `_preparer_le_jeu` a lu AVANT le regard.

    ① RÔLE — Produire les opérations jugées, sans jamais les recevoir d'un appelant.
    ② CONTEXTE D'APPEL — `_apres_le_regard`, une fois par fiche, après le préenregistrement du regard ; les
      épreuves P12 et P26 de tests/EPREUVES_DU_TEST_DU_PIRE_Ven_11-12-2026.py et P21 de
      tests/EPREUVES_DE_LA_PORTE_SANS_STOP_Jeu_10-12-2026.py (`jouer` remplacé).
    ③ ENTRÉE — `fiche` : la fiche lue au registre · `prep` : le rendu de `_preparer_le_jeu` (réglages, cours de la
      chaîne, module des positions, signal, découpage, univers, période, années d'examen, couverture) · `recu` : (racine, nom du
      préenregistrement poussé) — le reçu que `jouer` exige dans la fenêtre du regard unique.
    ④ CONDITIONS D'ENTRÉE — `_preparer_le_jeu` a rendu `prep` (non None) pour cette fiche, avant le regard.
    ⑤ SORTIE — DEUX valeurs : un dictionnaire {ops, cours, lecture, mnemo, mod_pos, tp, sl, h, univ, periode, recu,
      seances_d_examen_lues, ligne_m, ligne_du_pire, echec_du_pire, annees_d_examen, recul_des_achats (la phrase du
      recul), soldees_a_la_fin_de_l_examen (le NOMBRE de positions vendues à la clôture de la dernière séance
      d'examen, toujours un entier, 0 compris)} ou None, et la raison (vide si joué).
      [rend: 2]
    ⑥ TRAITEMENT — ① `jouer` avec la période des années d'examen et le découpage préparés, sur les cours COUPÉS à la
      fin des années d'examen (une position encore ouverte y est vendue à la clôture de la dernière séance, frais
      compris) · ② une valeur demandée absente des cours → None (alerte d'identité, déjà contrôlée avant le regard
      par `valeurs_jouees`) · ③ le test du pire (fiche « composition du jour ») · ④ le compte des positions soldées
      à la fin de l'examen (`positions_soldees_a_la_fin_de_l_examen`).
    ⑦ UNITÉ — Seuils en fractions, horizon en séances, gains en euros.
    ⑧ POURQUOI — Le compte des positions soldées : décision de Jean-Luc du 18-12-2026 à 19h07 (« 1 » : « Vendre au
      dernier cours de la période, frais compris, et l'écrire dans le verdict »).
      R-708 : jouer comme le juge, par ses fonctions, sinon la porte et le juge divergent. Cause 7 du test
      d'arrivée (A-1372, 10-12-2026) : les cours se lisaient ICI, APRÈS le regard, et sur le maître ; depuis, tout ce
      que lit le jeu est préparé avant le regard, sur les cours de la chaîne.
    ⑨ CE QUI CLOCHE — ① La période passée à `jouer` filtre la date du SIGNAL ; depuis le 18-12-2026 (décision de
      Jean-Luc à 16h30, A-1100) elle finit à la fin des achats reculée (`fin_des_achats_reculee`), du délai le plus
      long de l'envoi + 1 ; et depuis 19h07 les cours s'arrêtent à la fin des années d'examen : aucune vente ne peut
      tomber après ; `_seances_hors_examen` reste en garde. ② Le calibrage du juge (`calibrer`) n'est pas
      rejoué ici. ③ La garde M de `jouer` (reçu exigé) tombe encore après le regard (⑨ ① de `_preparer_le_jeu`).
    ⑩ EFFET — Exécute le module de positions et le module de signal nommé par la fiche.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError si `prep` ne porte pas les années d'examen (par
      `positions_soldees_a_la_fin_de_l_examen`, D2 du superviseur R-759 du 18-12-2026) ; `jouer` et le signal
      exécutent du code tiers non borné.
      [sort: non]
    """
    # LE DÉCOUPAGE DU JOUR MÊME d'une fiche « quand jouer » (A-1105), comme `JUGE_DES_STRATEGIES.main` ; None pour
    # « toujours » (réunion I1 du 28-11-2026 : la porte ne le passait pas, une fiche « quand jouer » levait ValueError)
    ops, inconnus = JS.jouer(fiche, prep["cours"], prep["mnemo"], prep["signal"], prep["mod_pos"],
                             periode=prep["periode"], lecture=prep["lecture"], recu=recu,
                             types_de_marche=prep["types_de_marche"])
    if inconnus:
        return None, "valeur(s) de la fiche absente(s) des cours : %s (identité des valeurs)" % ", ".join(inconnus)
    # A-1394 (décision de Jean-Luc du Ven 11-12-2026 à 12h20, « 1 avec documentation en autoportant total partout ou
    # il faut ») : à l'examen final aussi, le test « en supposant le pire » (A-1382 ③, défini par A-1388 : vente au
    # stop dès la première séance sans cours, pas d'achat un jour sans cours, aucun cours inventé, jamais mieux que le
    # réel) — par LA fonction du juge (R-708), `test_du_pire_de_la_fiche`, pour une fiche « composition du jour »
    ligne_p, echec_p = "", False
    if JS.est_la_composition_du_jour(fiche.get("univers", "")) and ops:
        ligne_p, echec_p = JS.test_du_pire_de_la_fiche(fiche, ops, prep["cours"], prep["lecture"], prep["mod_pos"],
                                                       prep.get("regle_du_pire") or (None, "règle non lue avant le regard"))
    # LES POSITIONS SOLDÉES À LA FIN DE L'EXAMEN, COMPTÉES POUR LE VERDICT (décision de Jean-Luc du 18-12-2026 à
    # 19h07, « 1 » : « Vendre au dernier cours de la période, frais compris, et l'écrire dans le verdict ») : `jouer`
    # les a vendues à la clôture de la dernière séance, parce que les cours s'y arrêtent (`_preparer_le_jeu`) ; ici on
    # les COMPTE, avec le recul de la fin des achats (défaut B1 du superviseur du 18-12-2026), pour `_rendre`
    soldees = positions_soldees_a_la_fin_de_l_examen(ops, prep)
    return {"ops": ops, "cours": prep["cours"], "lecture": prep["lecture"], "mnemo": prep["mnemo"],
            "mod_pos": prep["mod_pos"], "tp": prep["tp"], "sl": prep["sl"], "h": prep["h"], "achat": prep.get("achat"), "univ": prep["univ"],
            "periode": prep["periode"], "recu": recu, "reglage": prep.get("reglage"),
            "seances_d_examen_lues": prep["couverture"]["seances_d_examen_lues"],
            "ligne_m": prep.get("ligne_m", ""), "ligne_du_pire": ligne_p, "echec_du_pire": echec_p,
            "annees_d_examen": prep.get("annees_d_examen"), "recul_des_achats": prep.get("recul_des_achats", ""),
            "soldees_a_la_fin_de_l_examen": len(soldees)}, ""


def _operations_jugees(jeu):
    """Rend le jeu dont les opérations sont TOUTES comptées (non terminées au dernier cours), et leur relevé à part.

    ① RÔLE — Faire, à un endroit éprouvable, le relevé des non terminées (A-1154 : comptées au dernier cours, qui
      remplace la mise à part d'A-1108) AVANT le point mort, le hasard et les mesureurs
      (réunion I1 du 28-11-2026 : le sabotage « résultat de la mise à part jeté » restait vert, relecture V2, W2bFIX ②).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois ; les épreuves de la réunion I1.
    ③ ENTRÉE — `jeu` : le rendu de `_jouer_les_annees_d_examen` (case `ops`).
    ④ CONDITIONS D'ENTRÉE — Celles de `MODULE_JUGEMENT.mettre_a_part_les_non_terminees`.
    ⑤ SORTIE — DEUX valeurs : un NOUVEAU dictionnaire de jeu, `ops` = toutes les opérations (A-1154) ; l'affichage
      {n, resultat_latent_eur, role}.
      [rend: 2]
    ⑥ TRAITEMENT — ① mettre chaque opération au GAIN JUGÉ, glissement compris (`MODULE_JUGEMENT.operations_au_gain_juge`,
      exigé : une opération du juge sans glissement lève ValueError) · ② appeler `mettre_a_part_les_non_terminees` ;
      recopier le jeu avec les opérations qu'elle rend.
    ⑦ UNITÉ — Nombre de positions ; euros.
    ⑧ POURQUOI — A-1154 (Jean-Luc, 02-12-2026 à 16h04, « 1 », remplace A-1108 du 27-11-2026) : les positions non
      terminées sont comptées au dernier cours dans le Kelly, le hasard et le point mort, et affichées à part. A-1068
      (c) (Jean-Luc, 27-11-2026 à 13h33) : « le coût mesuré est AJOUTÉ au calcul des gains » — lot V, 03-12-2026 : tout
      ce qui lit `jeu["ops"]` après ce point (mesureurs, courbe du compte des 30 %, grille) juge le gain glissement
      payé ; `net_frais_et_taxe` garde l'ancien.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun : le jeu reçu n'est pas modifié.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError.
      [sort: non]
    """
    ops, a_part = J.mettre_a_part_les_non_terminees(J.operations_au_gain_juge(jeu["ops"]))
    return dict(jeu, ops=ops), a_part


def _hasard(racine, jeu, s_hasard):
    """Joue l'étalon de hasard de R-505 ⑥ avec assez de tirages pour que 1 ÷ tirages passe sous le seuil.

    ① RÔLE — Donner à la grille sa liste `hasard` (un rendu d'`etalon_hasard` par mode de MODES_DU_HASARD).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois.
    ③ ENTRÉE — `racine` : le dépôt (pour le découpage du jour même) · `jeu` : le rendu de `_operations_jugees` ·
      `s_hasard` : le seuil du hasard LU à la table (`seuil_de_la_loi`), sans unité.
    ④ CONDITIONS D'ENTRÉE — `s_hasard` dans ]0, 1].
    ⑤ SORTIE — UNE valeur : la liste des rendus, un par mode de MODES_DU_HASARD.
      [rend: 1]
    ⑥ TRAITEMENT — ① tirages = `MODULE_CONTROLE_2_DU_HASARD.compter_les_tirages_avec_marge(seuil)` (la seule formule,
      R-708 ; depuis le 17-12-2026, marge du Praticien : 1 ÷ (tirages + 1) ≤ seuil ÷ 2, le double du minimum) ·
      ② le découpage du jour même, `MODULE_QUAND_JOUER.decoupage_par_defaut(racine)` (A-1105) · ③ pour chaque mode,
      `etalon_hasard` avec l'achat et l'admission du juge rendus par `MODULE_CONTROLE_2_DU_HASARD.mecanique_du_tirage`
      (`jouer_une_entree` au gain jugé, `achat_admis` ; depuis le lot E4-2 du 05-12-2026, la seule écriture, sans
      mémoire ici), la période des années d'examen et, pour « meme_type », le découpage ; pour « revente » (lot A),
      `revendre` (la même mécanique sans objectif ni stop, échéance d séances) et le calendrier de la lecture.
    ⑦ UNITÉ — Des tirages ; des euros.
    ⑧ POURQUOI — R-505 ⑥ : « Il faut assez de tirages pour que 1 ÷ (nombre de tirages) passe sous le seuil, sinon le
      contrôle est INCONNU » (DÉL-D38) : le nombre se CALCULE depuis le seuil, il ne s'écrit pas. La marge (expert
      Praticien, revue du 16-12-2026) : la plus petite p atteignable vaut au plus la moitié du seuil.
    ⑨ CE QUI CLOCHE — ① `JUGE_DES_STRATEGIES.juger` (l'ancien juge) joue encore « valeur » et « date » : deux listes
      (BACKLOG). ② Pour k = 69, 0,05 ÷ 69 donne 1 381 tirages par mode sans marge, 2 759 avec : long sur les vraies
      données (durée mesurée au lot de la marge, echanges/A_RELIRE.md du 17-12-2026).
      ③ `revendre` vient de `MODULE_CONTROLE_2_DU_HASARD.mecanique_de_la_revente` (lot des manques du juge, 05-12-2026 :
      écrite une fois pour la porte et la moulinette) : une autre mécanique que l'achat-sortie de la version (objectif
      infini, stop « aucun », échéance d), hors du périmètre de `mecanique_du_tirage` (lot E4-2).
    ⑩ EFFET — Exécute le module de positions.
    ⑪ TERMINAISON — Rend la main ; le nombre de tirages est borné par le seuil.
      [sort: non]
    """
    # LA MARGE DU PRATICIEN (décidé par délégation de Jean-Luc (16-12-2026 07h22, rappelée le 17-12-2026 07h22) :
    # « Tu as délégation pour terminer tout les traitements selon les avis de l'expert… » ; « Tu avais délégation
    # pour faire ce que préconise l'expert, pourquoi tu as bloqué ? ») : 1 ÷ (tirages + 1) ≤ seuil ÷ 2
    n = C2.compter_les_tirages_avec_marge(s_hasard)
    cours, lecture, mod_pos = jeu["cours"], jeu["lecture"], jeu["mod_pos"]
    tp, sl, h = jeu["tp"], jeu["sl"], jeu["h"]
    decoupage = QJ.decoupage_par_defaut(racine)
    # LA MÉCANIQUE UNIQUE DU TIRAGE (lot E4-2, 05-12-2026 ; superviseur R-759, condition ⑤ ; R-708) : l'achat imaginaire
    # au MÊME gain jugé que la stratégie, glissement compris (lot V, A-1068 (c)), et la règle d'achat du juge ; sans
    # mémoire (une fiche, un jugement) — avant ce lot, deux lambdas écrites ici, une troisième écriture au banc
    entree, admis = C2.mecanique_du_tirage(JS, cours, tp, sl, h, mod_pos, lecture, jeu["recu"], achat=jeu.get("achat"))
    rendus = []
    for mode in MODES_DU_HASARD:
        rendus.append(J.etalon_hasard(
            jeu["ops"], cours, jeu["univ"], tp, sl, h, mod_pos, mode=mode, n_tirages=n,
            entree=entree, admis=admis, periode=jeu["periode"],
            decoupage=decoupage if mode == "meme_type" else None,
            # LA REVENTE AU HASARD (lot A) : la MÊME mécanique (`jouer_une_entree`, R-708), sans objectif (une cible
            # infinie, qu'aucun prix n'atteint) ni stop (`COMMUN.STOP_AUCUN`), vendue à la d-ième séance du calendrier ;
            # au MÊME gain jugé que la stratégie, glissement compris (réunion 2, lot A × lot V, A-1068 (c), R-708).
            # Lot des manques du juge (05-12-2026) : écrite UNE fois, `MODULE_CONTROLE_2_DU_HASARD.mecanique_de_la_revente`,
            # que la moulinette appelle aussi pour le côté 70 % du tableau « D'OÙ VIENT LE GAIN » (A-1081)
            revendre=C2.mecanique_de_la_revente(JS, cours, mod_pos, lecture, jeu["recu"], achat=jeu.get("achat")),
            seances=(lecture or {}).get("seances"),
            **({"reglage": jeu["reglage"]} if mode == "meme_type" and jeu.get("reglage") is not None else {})))
    return rendus


def _hasard_ou_sa_raison(racine, jeu, s_hasard):
    """Joue `_hasard` ; si un achat TIRÉ ne se chiffre pas (FraisNonChiffrables), rend la raison d'un contrôle INCONNU.

    ① RÔLE — Faire d'un achat imaginaire que les frais ne savent pas chiffrer un contrôle 2 INCONNU, dit, au lieu d'une
      exception qui dépense le regard sans verdict ; jamais un frais inventé.
    ② CONTEXTE D'APPEL — `_apres_le_regard`, une fois par fiche, à la place de l'appel direct de `_hasard` ;
      l'épreuve tests/EPREUVES_DE_LA_MARGE_DES_TIRAGES_Jeu_17-12-2026.py (M6).
    ③ ENTRÉE — `racine` : le dépôt · `jeu` : le rendu de `_operations_jugees` (porte `mod_pos`, le module des positions
      chargé) · `s_hasard` : le seuil du hasard lu à la table, sans unité.
    ④ CONDITIONS D'ENTRÉE — `s_hasard` dans ]0, 1].
    ⑤ SORTIE — DEUX valeurs : (la liste des rendus de `_hasard`, "") ; ou (None, la raison « INCONNU — … » qui cite le
      message des frais). Exemple réel (montage de mesure d'A-1504, IND-001-RETEST, k = 21, 839 tirages) : « INCONNU —
      un achat tiré au hasard ne se chiffre pas : donnees/VALEURS_TTF.csv : 0 ligne(s) pour 'EDEN' en 2024 … ».
      [rend: 2]
    ⑥ TRAITEMENT — ① appeler `_hasard` · ② une LookupError qui EST la `FraisNonChiffrables` du module des positions du
      jeu (`jeu["mod_pos"].FraisNonChiffrables`, la classe réellement levée) → (None, raison) · ③ toute autre exception
      (une autre LookupError comprise) remonte telle quelle.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1504 ⑥ (révélé par la mesure du 17-12-2026) : avec la marge, un tirage de plus atteint un achat
      d'EDEN en 2024, absent de donnees/VALEURS_TTF.csv ; tranché par délégation de Jean-Luc (16-12-2026 07h22,
      rappelée le 17-12-2026 07h22 : « Tu avais délégation pour faire ce que préconise l'expert, pourquoi tu as
      bloqué ? ») en appliquant la règle DÉJÀ écrite dans ce juge : un contrôle 2 qui ne peut pas se mesurer est
      INCONNU et le dit (A-1133, le plafond ; R-734 : jamais réussi), et un frais ne s'invente pas (A-550 : la liste
      se relève à la source, jamais ici).
    ⑨ CE QUI CLOCHE — ① FILET SEULEMENT depuis le 17-12-2026 (superviseur R-759, TM-1 « RUSTINE, À REPRENDRE ») : le
      manque connu d'avance est vu AVANT le regard par `frais_du_jeu_avant_le_regard` (NON JUGEABLE, regard intact) ;
      ce filet ne joue plus que pour un achat tiré hors de cette règle d'achat. S'il joue, le regard est dépensé et le
      verdict inscrit porte ce contrôle INCONNU, sa raison en tête de la case `bat_le_hasard` (`_rendre`). ② Les
      opérations de la STRATÉGIE ne passent pas ici ; leurs achats sont couverts par le même contrôle avant le regard.
      ③ Le côté 70 % (`JOUER_LES_VERSIONS.condition_e4_2_70`) et le banc ne passent pas ici. ④ La liste EDEN 2024-2025
      reste à relever (A-550) : tant qu'elle manque, toute version dont le hasard tire EDEN en 2024 a un contrôle 2
      INCONNU.
    ⑩ EFFET — Celui de `_hasard`.
    ⑪ TERMINAISON — Rend la main, ou relève ce que `_hasard` lève hors FraisNonChiffrables.
      [sort: non]
    """
    try:
        return _hasard(racine, jeu, s_hasard), ""
    except LookupError as e:
        frais = getattr(jeu.get("mod_pos"), "FraisNonChiffrables", None)
        if not (isinstance(frais, type) and isinstance(e, frais)):
            raise
        return None, ("INCONNU — un achat tiré au hasard ne se chiffre pas : %s (A-1504 ⑥ : aucun frais inventé ; "
                      "la liste se relève à la source, A-550)" % (e,))


def _examen_ferme(racine, fiches, fiche):
    """Dit si l'examen final d'une fiche est fermé, et pourquoi ; texte vide s'il peut s'ouvrir.

    ① RÔLE — LE VERROU DE L'EXAMEN : la seule lecture de CONTRATS.MARQUE_D_EXAMEN_FERME et de MOTIF_D_EXAMEN_ROUVERT.
    ② CONTEXTE D'APPEL — `_avant_le_regard` (①quinquies), une fois par fiche, donc une fois par version d'un envoi ;
      `juger_les_retenues` de programmes/LANCER_UNE_STRATEGIE.py, sur la mère, avant J1PREP ;
      tests/EPREUVES_DU_VERROU_DE_L_EXAMEN_Jeu_24-12-2026.py.
    ③ ENTRÉE — `racine` : la racine du dépôt jugé · `fiches` : son registre des stratégies, identifiant → dernière ligne
      (`CONTRATS_DES_FICHIERS.lire_les_fiches`) · `fiche` : la ligne jugée.
    ④ CONDITIONS D'ENTRÉE — Le registre et les modules de signal sont ceux de `racine`.
    ⑤ SORTIE — UNE valeur : la raison du refus, ou "". Exemple : la fiche mère ABSORPTION-5 porte « EXAMEN FERMÉ (A-1647) »
      → sa version ABSORPTION-5-E01-0007 rend « EXAMEN FERMÉ : la fiche ABSORPTION-5 porte … ».
      [rend: 1]
    ⑥ TRAITEMENT — ① LA FICHE QUI DÉCIDE : pour une version de moulinette (`VERIFIER_LA_CHAINE.marque_de`), sa MÈRE ;
      sinon elle-même ; mère absente du registre : la version, qui porte une copie de sa case ; marque de moulinette mal
      formée : fermé · ② L'ÉTAT D'UNE FICHE, `etat`, lu dans sa case CONTRATS.COLONNE_DE_L_EXAMEN_FERME : la marque y est :
      fermé ; sinon elle commence par le motif « ROUVERT » : ouvert ; sinon une ligne ancienne de la fiche portait la
      marque : fermé, marque perdue ; sinon le mot « examen » : refusé, illisible ; sinon rien à dire · ③ LES FICHES DU
      MÊME SIGNAL que la fiche qui décide ou que la fiche jugée, versions de moulinette exceptées : l'une est fermée ou
      illisible : refusé. Si la fiche qui décide est rouverte, son signal à elle n'est plus cherché ailleurs.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — BACKLOG A-1647 : C-209 est « à l'essai », années de réglage seulement ; or l'examen suit
      l'entraînement sans geste humain quand le lanceur reçoit --depot= (A-1375, A-1377 ③), et aucun contrôle du circuit ne savait le refuser à UNE
      stratégie (cherché le 24-12-2026 : les portes du premier verdict valent pour toutes). LA MÈRE DÉCIDE, pas la copie
      de sa case dans chaque version : une seule source, et rouvrir se fait à un seul endroit. SANS CASSE NI ACCENTS :
      « examen ferme » tapé vite doit fermer aussi ; une faute de frappe ne doit pas dépenser un examen unique.
      LE MÊME SIGNAL, C'EST LE MÊME PARI : une fiche fille ou jumelle écrite à la main, sans marque, ouvrirait les mêmes
      années à la même idée (relecteur neuf du 24-12-2026, moyen 1). IL SE RECONNAÎT À SON CODE, mesuré par
      `JUGE_DES_STRATEGIES.lire_module_du_jour`, et non au chemin écrit : « ./programmes/… » ou une copie sous un autre
      nom ouvraient (superviseur R-759 du 24-12-2026, réserve R2 ; même défaut que `famille_deja_jouee`, 25-11-2026).
      LE SIGNAL DE LA FICHE JUGÉE COMPTE AUSSI : une version rattachée à une autre mère ouvrait. Les versions de
      moulinette n'y comptent pas : leur case n'est qu'une copie de celle de la mère. OUVRIR EST UN GESTE ÉCRIT
      (réserve R1) : ajouter une ligne est le geste normal du registre (R-727), donc une marque oubliée et une décision
      d'ouvrir s'écrivaient pareil. « EXAMEN » SANS LA MARQUE EST REFUSÉ au lieu d'allonger une liste d'orthographes :
      « EXAMEN BLOQUÉ » se lisait fermé et ouvrait.
      LA MÈRE ABSENTE n'est pas refusée ici : `_juger_un_envoi_dans_la_fenetre` le fait déjà, avant tout regard (« mère
      de l'envoi inconnue du registre des stratégies ») ; un second refus du même cas divergerait du premier (R-708).
    ⑨ CE QUI CLOCHE — ① Une faute dans le mot « examen » lui-même (« EXAMNE FERMÉ ») n'est pas reconnue et laisse ouvert.
      ② Une copie du module dont UNE instruction change, ou un autre nom de fonction, n'est pas reconnue comme le même
      signal ; un module absent se compare à son chemin écrit. ③ Une ligne réécrite sur place, ou une fiche
      renommée, perd l'histoire de sa marque. ④ Rien ne vérifie que Jean-Luc a dit les mots écrits après « ROUVERT ».
      ⑤ Une fiche rouverte se referme si une ligne est ajoutée sans recopier « EXAMEN ROUVERT » (côté prudent). ⑥ Une
      ligne ancienne illisible (« EXAMEN BLOQUÉ ») ne compte pas comme une marque perdue.
    ⑩ EFFET — Lit le registre et des modules de signal.
    ⑪ TERMINAISON — Rend la main ; lève si le registre manque sous `racine` (FileNotFoundError) ou si un
      module de signal du registre ne s'analyse pas (ValueError) : dans les deux cas, rien ne s'ouvre.
      [sort: non]
    """
    try:
        marque = VC.marque_de(fiche)
    except VC.Impossible as e:
        return "EXAMEN FERMÉ : la fiche mère ne se lit pas (%s) — dans le doute, l'examen ne s'ouvre pas" % e
    decide = next((f for i, f in fiches.items() if marque and C.cle_d_identite(i) == C.cle_d_identite(marque[0])), fiche)
    code = functools.lru_cache(None)(lambda module: JS.lire_module_du_jour(racine)(module) or module)

    def nu(texte):
        """Rend un texte sans accents, en majuscules, blancs réduits, sans le mot « réexamen ».
        ① RÔLE — Comparer la case et la marque sous la même forme.
        ② CONTEXTE D'APPEL — `_examen_ferme`, `etat`.
        ③ ENTRÉE — `texte` : un texte, ou None.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le texte. Exemple : « Examen  fermé » → « EXAMEN FERME ».
          [rend: 1]
        ⑥ TRAITEMENT — décomposer les lettres accentuées, retirer les accents, majuscules, un seul blanc entre les mots,
          retirer « REEXAMEN ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — « Attend le réexamen du barème » ne parle pas de l'examen final (superviseur du 24-12-2026, §3).
        ⑨ CE QUI CLOCHE — « ré-examen », avec un trait d'union, est encore refusé comme illisible.
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        lettres = unicodedata.normalize("NFKD", texte or "")
        return " ".join("".join(x for x in lettres if not unicodedata.combining(x)).upper().split()).replace("REEXAMEN", "")

    def etat(f):
        """Rend l'état de l'examen d'UNE fiche, d'après sa case et l'histoire de sa case.
        ① RÔLE — Le ⑥ ② de `_examen_ferme`.
        ② CONTEXTE D'APPEL — `_examen_ferme`, une fois par fiche regardée.
        ③ ENTRÉE — `f` : une fiche.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le début de la raison du refus ; None si la fiche est rouverte ; "" si rien n'est dit.
          [rend: 1]
        ⑥ TRAITEMENT — dans l'ordre : marque, motif « ROUVERT », marque perdue, mot « examen ».
        ⑦ UNITÉ — —
        ⑧ POURQUOI — La marque passe avant « ROUVERT » : une case qui dit les deux reste fermée.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        case, ferme = nu(f.get(C.COLONNE_DE_L_EXAMEN_FERME)), nu(C.MARQUE_D_EXAMEN_FERME)
        if ferme in case:
            return C.MARQUE_D_EXAMEN_FERME
        if re.match(C.MOTIF_D_EXAMEN_ROUVERT, case):
            return None
        if any(ferme in nu(t) for t in C.cases_ecrites_au_registre(racine, f.get("id"), C.COLONNE_DE_L_EXAMEN_FERME)):
            return C.MARQUE_D_EXAMEN_FERME + ", MARQUE PERDUE (une ligne plus ancienne la portait)"
        return "EXAMEN REFUSÉ, CASE ILLISIBLE" if "EXAMEN" in case else ""

    def signal(f):
        """Rend le signal d'une fiche : le CODE de son module et le nom de sa fonction, ou None si elle n'en nomme pas.
        ① RÔLE — Dire si deux fiches font le même pari.
        ② CONTEXTE D'APPEL — `_examen_ferme`, une fois par fiche regardée.
        ③ ENTRÉE — `f` : une fiche.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : (empreinte du code, fonction), ou None.
          [rend: 1]
        ⑥ TRAITEMENT — `JUGE_DES_STRATEGIES.lire_module_du_jour`, une fois par chemin (`code`) ; absent : le chemin.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Voir ⑧ de `_examen_ferme`.
        ⑨ CE QUI CLOCHE — Voir ⑨ ② de `_examen_ferme`.
        ⑩ EFFET — Lit un module.
        ⑪ TERMINAISON — Rend la main, ou lève ValueError sur un module qui ne s'analyse pas : rien ne s'ouvre.
          [sort: non]
        """
        module, fonction, _reglages = JS.declaration_du_signal(f)      # LA lecture du signal (R-708, 28-12-2026)
        return (code(module), fonction) if module and fonction else None
    version = lambda f: nu(f.get(C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE)).startswith(nu(C.MARQUE_DE_MOULINETTE))
    signaux = {signal(fiche), signal(decide)} - {None} - ({signal(decide)} if etat(decide) is None else set())
    for f in [decide] + [f for f in fiches.values() if not version(f) and signal(f) in signaux]:
        if etat(f):
            return raison_sans_le_separateur(
                "%s : la fiche %s%s porte « %s » dans sa case %s. Rien n'est inscrit, aucune année d'examen n'est lue. Pour "
                "ouvrir, Jean-Luc décide, et la fiche %s reçoit une nouvelle ligne dont la case commence par « EXAMEN ROUVERT "
                "(Jean-Luc, date en JJ-MM-AAAA, ses mots) » ; pour fermer, « %s »"
                % (etat(f), f.get("id"), "" if f is decide else ", qui a le même signal que %s," % fiche.get("id"),
                   f.get(C.COLONNE_DE_L_EXAMEN_FERME) or "", C.COLONNE_DE_L_EXAMEN_FERME, decide.get("id"), C.MARQUE_D_EXAMEN_FERME))
    return ""


def _avant_le_regard(racine, fiche_id, cas, maintenant, etat):
    """Fait, pour une fiche, tous les gestes de la porte qui précèdent le regard ; rend None si le regard peut suivre.

    ① RÔLE — Les gestes ①bis à ⑤ter de `juger_une_fiche` (branche, loi, fiche, « quand jouer », déclaration, garde 5b,
      cas, séances d'examen, frontière, types de marché), à UN endroit pour la porte d'une fiche et celle d'un envoi
      (R-708 ; lot M1FUS4, 03-12-2026).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois ; `juger_un_envoi`, une fois par version, toutes AVANT le regard.
    ③ ENTRÉE — `racine` · `fiche_id` · `cas` : voir `juger_une_fiche` · `maintenant` : l'instant de la porte (ISO avec
      décalage) · `etat` : le dictionnaire du jugement de cette fiche, clés `lu`, `raisons`, `table` (rempli ici), et
      `delai_de_l_envoi` dans un envoi (le délai le plus long de ses versions, passé à `_preparer_le_jeu`).
    ④ CONDITIONS D'ENTRÉE — Celles de `juger_une_fiche`.
    ⑤ SORTIE — UNE valeur : None (le regard peut suivre ; `etat` porte alors `fiche`, `decl`, `bornes`,
      `seances_d_examen`, `entrees`, `prep`), ou le dictionnaire des entrées de la grille d'une sortie anticipée (aucun regard).
      [rend: 1]
    ⑥ TRAITEMENT — Le texte de `juger_une_fiche` (①bis à ⑤ter), déplacé tel quel ; ①quinquies (24-12-2026, A-1647) :
      l'examen fermé par une marque de la fiche (`_examen_ferme`), avant la déclaration ; ⑤sexies (lot J) : `_ou_la_version_joue` ; puis ⑤quinquies, LE GARDE-FOU DE LA
      GRILLE (`_refus_de_la_grille`, lot M1FUS8 : `etat["grille"]` posé, sortie anticipée), précédé de ⑤octies, tout
      ce que lit le jeu préparé par `_preparer_le_jeu` (réglages, cours de la chaîne et leur couverture, positions,
      signal, identité des valeurs ; un défaut → sortie anticipée, raison `preparation_du_jeu` ; sinon `etat["prep"]`
      posé, cause 7 du 10-12-2026) ; la fonction locale `rendre` y rend
      les entrées au lieu d'appeler la grille ; les années d'examen illisibles (`bornes` None) sont une sortie anticipée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un envoi n'inscrit son regard qu'après avoir vérifié TOUTES ses versions (décision du Chat par
      délégation du 03-12-2026 à 09h50) : ces gestes doivent pouvoir se faire sans regard, version par version.
    ⑨ CE QUI CLOCHE — Le fetch de `_head_est_la_branche` se refait pour chaque version d'un envoi (un aller réseau de
      plus par version).
    ⑩ EFFET — Celui des lectures de `juger_une_fiche` avant le regard (fetch de la branche principale ; fichiers lus).
    ⑪ TERMINAISON — Rend la main, ou lève (LookupError, ValueError) ; git peut ne pas revenir.
      [sort: non]
    """
    lu, raisons, table = etat["lu"], etat["raisons"], etat["table"]

    def rendre(**entrees):
        """Rend les entrées d'une sortie anticipée, sans appeler la grille.
        ① RÔLE — Marquer une sortie anticipée de `_avant_le_regard`.
        ② CONTEXTE D'APPEL — `_avant_le_regard`, à chacune de ses sorties anticipées.
        ③ ENTRÉE — `**entrees` : les entrées nommées de `grille_de_validation`, sauf la table.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le dictionnaire des entrées.
          [rend: 1]
        ⑥ TRAITEMENT — rendre tel quel.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Garder le texte des sorties anticipées tel qu'il était dans `juger_une_fiche` ; la grille est
          appelée par l'appelant, à un seul endroit (`_rendre`).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]"""
        return entrees

    # ①bis LE DISQUE EST LA BRANCHE PRINCIPALE (HEAD au même commit, arbre propre), sinon tout le jugement est INCONNU,
    # rien n'est lu ni joué (superviseur J du 12-11-2026, réponse 3c). Aux sorties anticipées, `cas=None` : le cas de
    # l'appelant n'est cru que s'il égale la déclaration, jamais avant de l'avoir lue (relecteur J, D7).
    est, r_branche = _head_est_la_branche(racine)
    if not est:
        raisons["branche"] = r_branche
        return rendre(cas=None, k="INCONNU", declaration_manquants=None)
    # ①ter LA TABLE DE LA LOI : un registre des règles ABSENT rend tout INCONNU (relecteur J, D8 : il levait
    # FileNotFoundError) ; une table illisible lève toujours ValueError (④).
    chemin_loi = os.path.join(racine, REGISTRE_DES_REGLES)
    if not os.path.isfile(chemin_loi):
        raisons["table"] = "registre des règles absent : %s" % REGISTRE_DES_REGLES
        return rendre(cas=None, k="INCONNU", declaration_manquants=None)
    # RÉUNION 3 (exigence 4 du superviseur de la réunion 2, R-708) : UNE SEULE composition de la table — celle de
    # `MODULE_JUGEMENT.table_de_la_loi_et_des_seuils_en_attente` (le REGISTRE, puis les seuils en attente par-dessus),
    # que la moulinette lit aussi (E4-3) ; la porte ne garde que sa vérification d'absence, ci-dessus
    table.update(J.table_de_la_loi_et_des_seuils_en_attente(racine))
    # LES SEUILS DE R-505 v2 PAS ENCORE AU REGISTRE (lot L3, 27-11-2026) : la PBO maximale, FIGÉE à 0,30 par Jean-Luc
    # le 02-12-2026 à 17h20 (« Ok pour le 1, figé le 0,30 », A-1157, qui remplace le départ 0,05 d'A-1093), se lit
    # dans ce fichier et RECOUVRE la ligne du REGISTRE (version 1, n°109) ; lot M1FUS9 : le fichier portait encore
    # 0,05, la porte comparait donc à 0,05 ; une lecture qui échoue rend la clé ILLISIBLE, donc le contrôle INCONNU,
    # jamais la ligne du REGISTRE. (Composés par l'appel ci-dessus depuis la réunion 3.)
    fiches = C.lire_les_fiches(racine)
    if fiche_id not in fiches:
        raise LookupError("fiche %r absente du registre des stratégies" % (fiche_id,))
    fiche = fiches[fiche_id]
    # ①quater LE RÉGLAGE « QUAND JOUER » D'UNE VERSION DE MOULINETTE (A-1163 ①, lot JQUAND2 du 02-12-2026) : lu dans la
    # combinatoire de SA chaîne par la seule lecture (`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`, R-708), sous
    # `exiger` — aucune porte de la chaîne ne suit ici : « je ne sais pas » n'est pas « toujours ». Inconnu, illisible
    # ou en conflit → tout INCONNU, AVANT la déclaration et le préenregistrement : rien n'est inscrit ni joué. Avant,
    # l'hypothèse du regard (son empreinte des réglages) et le jeu prenaient une version BAISSE_CALME pour « toujours ».
    try:
        _qj = VC.quand_jouer_de_la_chaine(racine, fiche, exiger=True)
    except VC.Impossible as e:
        raisons["quand_jouer"] = "réglage « quand jouer » de la chaîne inconnu, illisible ou en conflit (A-1163) : %s" % e
        return rendre(cas=None, k="INCONNU", declaration_manquants=None)
    if _qj is not None:
        fiche = dict(fiche, quand_jouer=_qj)
    # ①quinquies L'EXAMEN FERMÉ (A-1647, 24-12-2026) : une stratégie « à l'essai » n'ouvre pas son examen toute seule. ICI et
    # nulle part ailleurs : `juger_une_fiche` et `juger_un_envoi` passent tous deux par cette fonction, et rien des
    # années d'examen n'a encore été lu. Rien n'est inscrit ni joué.
    ferme = _examen_ferme(racine, fiches, fiche)
    if ferme:
        raisons["examen_ferme"] = ferme
        return rendre(cas=None, k="INCONNU", declaration_manquants=None)
    # ② LA DÉCLARATION : la lecture CONTRÔLÉE de B3 (`lire_la_declaration`) — champs en défaut calculés, empreintes du
    # code recalculées ; rien n'est joué sinon. L'ancrage par l'historique git est GARDÉ ET RÉPARÉ (décision de
    # Jean-Luc du 12-11-2026 à 09h04, « Reparer ») : la branche est lue dedans, l'instant est l'horloge de la porte.
    lecture = D.lire_la_declaration(racine, fiche_id, maintenant)
    decl = lecture["declaration"]
    lu["declaration"] = lecture
    if lecture["etat"] != C.ETATS_DE_LA_LECTURE_DE_LA_DECLARATION[0]:
        raisons["declaration"] = " ; ".join(lecture["raisons"])
        return rendre(cas=None, k="INCONNU", declaration_manquants=lecture["champs_en_defaut"])
    # ②bis LA DÉCLARATION D'UNE VERSION EST CELLE DE SA MÈRE, identifiant seul changé (A-1199 ; défaut « 5b » de l'essai
    # M1-FUSION2, 03-12-2026) : sinon NON JUGEABLE AVANT tout regard — rien n'est inscrit ni joué
    ecarts_v, r_v = _declaration_de_version_refusee(racine, fiche, decl)
    if ecarts_v:
        raisons["declaration_de_la_version"] = r_v
        return rendre(cas=None, k="INCONNU", declaration_manquants=ecarts_v)
    # ③ LE CAS : la déclaration le fixe
    lu["cas_declare"] = decl["cas"].strip()
    cas_retenu = lu["cas_declare"] if str(cas).strip() == lu["cas_declare"] else None
    if cas_retenu is None:
        raisons["cas"] = "l'appelant dit cas %r, la déclaration dit %r" % (cas, lu["cas_declare"])
    # ⑤ LES SÉANCES D'EXAMEN, AU CALENDRIER
    bornes = TR._bornes(decl["annees_d_examen"])
    seances_d_examen = None
    if bornes is None:
        raisons["annees_d_examen"] = "années d'examen illisibles : %r" % (decl["annees_d_examen"],)
    else:
        try:
            sc = CAL.lire_les_seances(racine)
            seances_d_examen = [d.isoformat() for d, _etat in CAL.seances_entre(bornes[0], bornes[1], sc)]
        except Exception as e:      # HorsCalendrier, fichier absent : le calendrier n'est pas lu, la grille le dira
            raisons["calendrier"] = "%s : %s" % (type(e).__name__, e)
    # ⑤bis LA FRONTIÈRE DÉCIDÉE (JQ-4, A-1196 ①, A-1197 ; A-1155 : la même pour toutes les stratégies) — cas 2 seulement,
    # le cas 1 n'a pas de 70/30. AVANT tout regard : une frontière autre rend NON JUGEABLE, rien n'est inscrit ni joué.
    # La frontière est lue par `frontiere_au_calendrier`, QUELLE QUE SOIT la période de la fiche (03-12-2026) : la
    # lecture par `trente_pour_cent_de_la_fiche` rendait None à toute fiche hors de 2000-2023 (« la fiche coupe au None »).
    if cas_retenu == "2":
        _trente = JS.frontiere_au_calendrier(fiche, racine)
        motif_fr = J.frontiere_refusee(_trente[0] if _trente else None,
                                       bornes[0].isoformat() if bornes is not None else None,
                                       bornes[1].isoformat() if bornes is not None else None)
        if motif_fr:
            raisons["frontiere_70_30"] = motif_fr
            return rendre(cas=None, k="INCONNU", declaration_manquants=["annees_d_examen"])
    # ⑤ter LES QUATRE TYPES DE MARCHÉ (A-1197) : la case `epoques` NOMME le découpage figé ; il est lu ICI (la grille ne
    # lit aucun fichier), et la grille reçoit le type de chaque séance d'examen. UNE CASE ILLISIBLE (format v1, empreinte
    # autre, figé absent ou changé) REND NON JUGEABLE AVANT LE REGARD, comme la frontière (exigence E1 du superviseur
    # R-759, 03-12-2026) : avant, le motif était noté puis la porte inscrivait le regard et jouait les 30 % — le seul
    # regard était dépensé pour un verdict qui ne pouvait être que « MESURE MANQUANTE epoques ».
    types_des_seances = non_terminees_tm = None
    if seances_d_examen is not None:
        types_des_seances, motif_tm = J.lire_la_case_des_types_de_marche(decl["epoques"], racine, seances_d_examen)
        if not motif_tm:
            # A-1232 (Jean-Luc, 03-12-2026 à 20h15) : les séances des phases NON TERMINÉES, exclues du contrôle ⑦ et
            # affichées à part ; lues au même découpage figé (lot V)
            non_terminees_tm, motif_tm = J.seances_des_phases_non_terminees(decl["epoques"], racine, seances_d_examen)
        if motif_tm:
            raisons["epoques"] = motif_tm
            return rendre(cas=None, k="INCONNU", declaration_manquants=["epoques"])
    entrees = dict(cas=cas_retenu, k="INCONNU", declaration_manquants=[], epoques_declarees=decl["epoques"],
                   annees_d_examen=decl["annees_d_examen"], seances_d_examen=seances_d_examen,
                   types_des_seances_d_examen=types_des_seances, seances_non_terminees_d_examen=non_terminees_tm)
    # ⑤sexies OÙ LA VERSION JOUE, MESURÉ LE JOUR MÊME (lot J, 03-12-2026 ; contrôle 3 de l'étape 5, A-1105, A-1220) :
    # le réglage « quand jouer » de la fiche (celui de ①quater pour une version de moulinette) et le découpage du jour
    # même, lus AVANT le regard (ils ne dépendent que de l'indice et des réglages) ; la grille range les opérations.
    # Illisible → la raison est notée et la grille rend le contrôle 3 INCONNU (pas de sortie anticipée : ⑨ de
    # `_ou_la_version_joue`).
    ou_joue, r_ou = _ou_la_version_joue(racine, fiche)
    if ou_joue is None:
        raisons["ou_la_version_joue"] = r_ou
    else:
        entrees["ou_la_version_joue"] = ou_joue
    # LOT R3B : ce que le verdict AFFICHE des 70 % (purge, voisins), lu AVANT le garde-fou de la grille pour qu'un
    # verdict retenu montre aussi ces affichages ; jamais une entrée de la grille (`mesures_des_70_pour_l_affichage`)
    etat["mesures_des_70"] = mesures_des_70_pour_l_affichage(racine, fiche)
    if bornes is None:
        return rendre(**entrees)
    # ⑤quinquies LE GARDE-FOU DE LA GRILLE (A-1067, réglé par A-1109 ; lot M1FUS8, défaut R4-1 du RELU Cowork du
    # 03-12-2026) : « le juge REFUSE de rendre un verdict tant qu'un critère décidé n'est pas branché ». À UN SEUL
    # ENDROIT, le dernier geste avant le regard, pour la porte d'une fiche et celle d'un envoi : rien n'est inscrit ni
    # joué. Placé APRÈS les refus NON JUGEABLE (déclaration, frontière, types…) : ceux-là disent un défaut de la fiche,
    # qui reste vrai quand la grille sera branchée ; le garde-fou dit un défaut du CODE.
    # ⑤octies CE QUE LIT LE JEU SE PRÉPARE AVANT LE REGARD (cause 6 du test d'arrivée du 10-12-2026, A-1372 : les
    # réglages, `_reglages_du_jeu` ; cause 7, superviseur R-759 du même jour : ÉLARGI à tout ce que lit le jeu,
    # `_preparer_le_jeu` — les cours de SA chaîne et leur couverture des années d'examen (A-1076), positions, signal,
    # découpage, identité des valeurs). Un défaut → NON JUGEABLE, rien n'est inscrit ni joué ; avant, « sl illisible :
    # lu 'sans stop' » (cause 6) et le maître lu à la place des 20 ans (cause 7 : 0 opération, « NON TRANCHÉE », sans
    # message) tombaient APRÈS le regard. Le jeu reçoit `etat["prep"]` : il ne relit rien (R-708).
    # Placé avant le garde-fou de la grille : c'est un défaut de la FICHE, il reste vrai quand la grille sera branchée.
    prep, r_prep = _preparer_le_jeu(racine, fiche, bornes, etat.get("delai_de_l_envoi"))
    if prep is None:
        raisons["preparation_du_jeu"] = r_prep
        return rendre(cas=None, k="INCONNU", declaration_manquants=None)
    etat["prep"] = prep
    motifs_g = _refus_de_la_grille(racine)
    if motifs_g:
        raisons["grille"] = C.SEPARATEUR_DES_RAISONS_DU_JUGE.join(motifs_g)
        etat["grille"] = list(motifs_g)
        return rendre(**entrees)
    etat.update(fiche=fiche, decl=decl, bornes=bornes, seances_d_examen=seances_d_examen, entrees=entrees)
    return None


def _ou_la_version_joue(racine, fiche):
    """Rend l'entrée `ou_la_version_joue` de la grille : le réglage « quand jouer » de la fiche et le découpage du
    jour même ; ou None et la raison.

    ① RÔLE — Donner au contrôle 3 de l'étape 5 (`MODULE_JUGEMENT.controle_ou_la_version_joue`) ce qu'il range : où la
      version JOUE, mesuré LE JOUR MÊME (A-1105), et seulement là (A-1220).
    ② CONTEXTE D'APPEL — `_avant_le_regard` (⑤sexies), une fois par fiche, et donc une fois par version d'un envoi ;
      l'épreuve tests/EPREUVES_DU_LOT_J_Jeu_03-12-2026.py (J3).
    ③ ENTRÉE — `racine` : le dépôt (indice et réglages des types de marché) · `fiche` : la ligne du registre des
      stratégies, avec le réglage « quand jouer » de sa chaîne posé par ①quater pour une version de moulinette.
    ④ CONDITIONS D'ENTRÉE — La racine porte ce que lit `MODULE_QUAND_JOUER.decoupage_par_defaut`.
    ⑤ SORTIE — DEUX valeurs : {« quand_jouer » : texte, « jour_meme » : vrai, « types_du_jour_meme » : {date : type}}
      ou None ; et la raison ("" si rendu).
      [rend: 2]
    ⑥ TRAITEMENT — ① le réglage : la case `quand_jouer` de la fiche, « toujours » si elle est vide — la même lecture
      que le jeu (`JUGE_DES_STRATEGIES`, ligne `fiche.get("quand_jouer") or MODULE_QUAND_JOUER.TOUJOURS`) — et il doit
      se lire (`MODULE_QUAND_JOUER.lire_quand_jouer`) · ② le découpage : `MODULE_QUAND_JOUER.decoupage_par_defaut`
      (celui que tire déjà le hasard du contrôle 2, `_hasard`), qui doit se dire « jour_meme » · ③ toute erreur → None
      et sa raison.
    ⑦ UNITÉ — Dates AAAA-MM-JJ ; noms de types.
    ⑧ POURQUOI — La grille ne lit aucun fichier : la porte lit, la grille juge (R-708 : le découpage du jour même n'est
      calculé qu'à un endroit, `decoupage_du_jour_meme`). Lu avant le regard : il ne dépend que de l'indice et des
      réglages, jamais des résultats.
    ⑨ CE QUI CLOCHE — ① Un découpage illisible ne retient pas le regard (pas de sortie anticipée) : le contrôle 3 sera
      INCONNU après un regard dépensé. Le contrôle 2 (`_hasard`) lit le même découpage APRÈS le regard et lève en cas
      d'échec ; rendre la porte stricte ici (sortie NON JUGEABLE) changerait des épreuves de la porte qui ne portent
      pas l'indice — proposé au superviseur, non fait. ② Le découpage rendu couvre toutes les séances de l'indice,
      les 30 % compris : c'est l'indice seul, permis (A-1064).
    ⑩ EFFET — Lit deux fichiers (par `decoupage_par_defaut`, gardé en mémoire par racine).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        texte = (fiche.get("quand_jouer") or QJ.TOUJOURS) if isinstance(fiche, dict) else QJ.TOUJOURS
        QJ.lire_quand_jouer(texte)
        decoupage = QJ.decoupage_par_defaut(racine)
    except Exception as e:  # noqa: BLE001 — fermé par défaut : la raison va à la grille, qui rend INCONNU
        return None, "où la version joue : %s : %s" % (type(e).__name__, e)
    if getattr(decoupage, "jour_meme", False) is not True:
        return None, "où la version joue : le découpage par défaut n'est pas celui du jour même (A-1105)"
    return {"quand_jouer": texte, "jour_meme": True, "types_du_jour_meme": dict(decoupage.types)}, ""


def _refus_de_la_grille(racine):
    """Rend les raisons, lues par le contrôle de la grille de R-505 v2, de refuser tout verdict ; [] si aucune.

    ① RÔLE — Le garde-fou décidé par Jean-Luc le 27-11-2026 à 13h25 (A-1067 : « le juge REFUSE de rendre un verdict
      tant qu'un critère décidé n'est pas branché », réglé par étape par A-1109), branché dans la porte (lot M1FUS8).
    ② CONTEXTE D'APPEL — `_avant_le_regard`, une fois par fiche (une fois par version d'un envoi), en dernier geste
      avant le regard. La répétition générale (étape E5G, sabotage S31).
    ③ ENTRÉE — `racine` : la racine du dépôt jugé.
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient une raison (fermé par défaut).
    ⑤ SORTIE — UNE valeur : la liste des raisons (phrases « critère décidé non branché : <identifiant> », fautes de la
      grille, « premier verdict refusé : <identifiant> — … » des deux portes, ou « grille non contrôlée … ») ; [] = le
      verdict peut sortir.
      [rend: 1]
    ⑥ TRAITEMENT — ① charger programmes/CONTROLER_LA_GRILLE.py par son chemin, à côté de ce programme · ② appeler
      `motifs_de_refus_du_verdict(racine, source_loi, source_backlog)` avec les deux chemins du contrat
      `LOI_R505_V2_EN_ATTENTE_D_I1` et `BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1` (None : le défaut du programme, le
      REGISTRE et le BACKLOG de la racine) · ③ y ajouter les raisons des deux portes du premier verdict réel
      (`PORTES_DU_PREMIER_VERDICT.motifs_des_portes_du_premier_verdict` : E5-K-CALIBRAGE-VERT, le dernier calibrage de
      k vert ; P-BANC, le constat daté du banc, des experts et de Cowork ; A-1371 ①, 10-12-2026) — ces deux lignes
      de la grille sont BRANCHÉES sur ces fonctions, c'est ICI qu'elles refusent · ④ toute exception (chargement
      compris) devient une raison · ⑤ dans CHAQUE raison de la liste, chaque fin de ligne et chaque
      C.SEPARATEUR_DES_RAISONS_DU_JUGE (« ; » entouré d'espaces) deviennent « · ».
    ⑦ UNITÉ — Des lignes de la grille.
    ⑧ POURQUOI — Défaut R4-1 du RELU Cowork du 03-12-2026 : la porte pouvait rendre « Validée » alors que 78 lignes de
      la grille étaient DÉCIDÉ_NON_BRANCHÉ ; le choix délégué de ne pas brancher ce garde-fou (A-1204) contredisait une
      décision écrite de Jean-Luc. Le contrôle existe déjà (CONTROLER_LA_GRILLE, lot L4) : il est APPELÉ, jamais
      recopié (R-708) ; ce qui retient le verdict (étapes 1 à 5, PRINCIPE, VERDICT, AFFICHAGE ; pas 6 ni DIRECT) est
      décidé par sa case `etape`, à un seul endroit.
      LE SÉPARATEUR (11-12-2026). Le juge met ces raisons bout à bout dans SA case « grille » (`_avant_le_regard`),
      séparées par C.SEPARATEUR_DES_RAISONS_DU_JUGE (« ; » entouré d'espaces), et tout lecteur de cette case la
      découpe par lui : une raison qui le CONTIENT est lue comme deux. C'est arrivé : au passage GitHub 48658236985
      (11-12-2026), le refus d'E5-K-CALIBRAGE-VERT (« … (HEAD 5bcd50181f4e ; 0 passage(s) de ce code au dépôt … »)
      a fait rougir l'étape E5G de la répétition générale. Une première réparation (commit aa443b42e) neutralisait
      le séparateur chez UN SEUL producteur, `PORTES_DU_PREMIER_VERDICT._refus` ; le superviseur R-759 l'a jugée
      « RUSTINE, À REPRENDRE » le 11-12-2026 : d'autres raisons le portent aussi — les fautes de la grille, qui
      recopient les 80 premiers signes de la case `phrase_de_la_loi` (CONTROLER_LA_GRILLE, « l'extrait n'est pas dans
      la loi ») et le contiennent pour trois lignes réelles (E2-3, E5-TIRAGES-MAXIMUM, AFF-RETIRES-PAR-LA-PURGE ; il
      l'a prouvé en changeant « 25 % » en « 26 % » dans E2-3 sur une copie : E5G rougissait de nouveau), les messages
      d'exception (« grille non contrôlée … : <message> »), peut-être les raisons du reçu. La neutralisation se fait
      donc ICI, UNE fois, sur TOUTE la liste rendue (propriété : « aucune raison rendue ne contient le séparateur »,
      quel que soit son producteur ; R-708 : un seul endroit). Épreuve : C10 de
      tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py, par cette fonction et une vraie faute de grille ;
      sabotage S33 (remplacement retiré).
    ⑨ CE QUI CLOCHE — ⓪ Le texte d'une raison n'est plus mot pour mot celui de son producteur (« ; » et les fins de
      ligne deviennent « · ») ; un « ; » sans espaces autour reste tel quel (il ne coupe pas). ① La loi lue est une COPIE datée de travail-carte, la loi n'étant pas installée (I1) ; la loi
      assemblée y est en retard sur son corps (CONTRATS, ⑨ de LOI_R505_V2_EN_ATTENTE_D_I1). ② « BRANCHÉ » veut dire
      « fonction et épreuve nommées, existantes » (⑨ (1) de CONTROLER_LA_GRILLE) : une ligne mal passée BRANCHÉ ouvre
      la porte ; c'est la relecture de la grille qui en répond. ③ Le contrôle relit la grille, la loi, le BACKLOG et
      l'arbre syntaxique des programmes et épreuves nommés à CHAQUE version d'un envoi : quelques secondes de plus par
      version. ④ Les épreuves de la porte dans un dépôt jetable doivent porter la grille, la loi, le BACKLOG et tests/,
      ou simuler une grille branchée (`fabriquer` de l'épreuve J) : sinon elles rendent toutes « grille non
      contrôlée ».
    ⑩ EFFET — Lit des fichiers ; peut lancer `git show` en lecture (sources « REF:CHEMIN »).
    ⑪ TERMINAISON — Rend la main, toujours ; `git show` est borné à 60 s par CONTROLER_LA_GRILLE.
      [sort: non]
    """
    try:
        import importlib.util
        sp = importlib.util.spec_from_file_location(
            "CONTROLER_LA_GRILLE_de_la_porte", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                            "CONTROLER_LA_GRILLE.py"))
        cg = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(cg)
        motifs = list(cg.motifs_de_refus_du_verdict(racine, source_loi=C.LOI_R505_V2_EN_ATTENTE_D_I1,
                                                    source_backlog=C.BACKLOG_DE_LA_LOI_R505_V2_EN_ATTENTE_D_I1))
        motifs += list(PV.motifs_des_portes_du_premier_verdict(racine))
    except Exception as e:  # noqa: BLE001 — fermé par défaut : une panne refuse, elle ne laisse jamais passer
        motifs = ["grille non contrôlée (%s) : %s" % (type(e).__name__, e)]
    # LE SÉPARATEUR, NEUTRALISÉ UNE FOIS, ICI, SUR TOUTE LA LISTE (⑧ « LE SÉPARATEUR ») : fautes de la grille, refus du
    # reçu, raisons des portes et messages d'exception
    return [raison_sans_le_separateur(x) for x in motifs]


def raison_sans_le_separateur(raison):
    """Rend une raison du juge sans le séparateur par lequel il met ses raisons bout à bout, ni fin de ligne.

    ① RÔLE — LA neutralisation du séparateur des raisons du juge, écrite une fois (R-708).
    ② CONTEXTE D'APPEL — `_refus_de_la_grille`, sur chaque raison qu'il rend ; les épreuves qui calculent la raison
      attendue d'un producteur (répétition générale, E5G).
    ③ ENTRÉE — `raison` : une raison, de n'importe quel producteur (texte, ou objet converti par `str`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, où chaque fin de ligne et chaque C.SEPARATEUR_DES_RAISONS_DU_JUGE (« ; »
      entouré d'espaces) sont devenus « · ». Exemple : « (HEAD 5bcd50181f4e ; 0 passage(s) … » → « (HEAD
      5bcd50181f4e · 0 passage(s) … ».
      [rend: 1]
    ⑥ TRAITEMENT — Deux remplacements.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ « LE SÉPARATEUR » de `_refus_de_la_grille` : une raison qui contient le séparateur est lue
      comme deux (E5G rouge au passage GitHub 48658236985 du 11-12-2026) ; le superviseur R-759 du 11-12-2026 a exigé
      que la neutralisation se fasse en un seul endroit, sur toutes les raisons.
    ⑨ CE QUI CLOCHE — Un « ; » sans espaces autour reste tel quel (il ne coupe pas la case).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return str(raison).replace("\n", " · ").replace(C.SEPARATEUR_DES_RAISONS_DU_JUGE, " · ")


def _apres_le_regard(racine, fiche_id, nom, etat):
    """Fait, pour une fiche dont le regard est préenregistré, le bilan, k, le jeu des années d'examen et les mesures.

    ① RÔLE — Les gestes ④, ⑦ et ⑧ de `juger_une_fiche`, à UN endroit pour la porte d'une fiche et celle d'un envoi
      (R-708 ; lot M1FUS4, 03-12-2026). La grille n'est PAS appelée ici.
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois, après le préenregistrement ; `juger_un_envoi`, une fois par
      version, après le préenregistrement du reçu d'envoi. Dans le `try` de l'appelant : une exception inscrit l'échec.
    ③ ENTRÉE — `racine` · `fiche_id` · `nom` : le nom du préenregistrement (le reçu ; pour un envoi, celui de l'envoi)
      · `etat` : le dictionnaire rempli par `_avant_le_regard`.
    ④ CONDITIONS D'ENTRÉE — `_avant_le_regard` a rendu None pour cette fiche.
    ⑤ SORTIE — Aucune valeur : `etat["entrees"]` est complété (k, regards, ops, mesures…) et `etat["jeu"]` reçoit le
      jeu (opérations toutes comptées, A-1154) ; un jeu qui n'a pas pu se faire lève `RegardSansVerdict` ; un jeu à
      ZÉRO opération sur des années couvertes pose `etat["aucune_operation"]` (A-1377 ②).
      [rend: rien]
    ⑥ TRAITEMENT — Le texte de `juger_une_fiche` (④ bilan et k, ⑦ jeu, ⑧ mesures), déplacé tel quel ; le jeu reçoit
      `etat["prep"]` (préparé avant le regard) ; un jeu None lève `RegardSansVerdict` (filet de la cause 7,
      10-12-2026) ; zéro opération sur des séances d'examen couvertes pose `etat["aucune_operation"]` et sa raison
      `jeu`, sans mesures — `_rendre` en fait « NON TRANCHÉE — TROP PETIT — aucune opération » pour CETTE version
      seule (A-1377 ②, Jean-Luc, 10-12-2026 à 17h33 ; avant : `RegardSansVerdict`, l'envoi entier sans verdict,
      relevé par le superviseur R-759 du 10-12-2026) ; le point mort
      n'est pas calculé pour une version « sans stop » (raison `point_mort`, A-541 ④, test d'arrivée du 10-12-2026) ; plus (lot V) la
      courbe du compte au cours des 30 % (`entrees["courbe_du_compte"]`, voie RÉFUTÉE de la grille, A-1071) ; les mesureurs
      d'un envoi (`CONTRATS_DES_FICHIERS.MESURES_D_UN_ENVOI`) sont appelés comme les autres, SANS `envoi` : ils rendent
      None et leur raison (l'envoi les reprend ensuite).
    ⑦ UNITÉ — Celles de la grille.
    ⑧ POURQUOI — Un envoi joue les 30 % de chaque version sous UN reçu, puis mesure le Sharpe dégonflé sur toutes :
      ces gestes doivent pouvoir se faire version par version avant la grille.
    ⑨ CE QUI CLOCHE — Le `sauf` du bilan est le nom du reçu : pour un envoi, le reçu commun est exclu des regards
      antérieurs de chacune de ses versions (c'est le regard en cours). Le même nom est passé à k (`recu=`, lot
      M1FUS6) : seul le jugement qui fermerait ce reçu est écarté de k.
    ⑩ EFFET — Celui du jeu (modules de positions, de signal, de statistiques exécutés) ; lectures, git en lecture.
    ⑪ TERMINAISON — Rend la main, ou lève ce que lèvent le bilan, k et le jeu, et `RegardSansVerdict` ; le module de
      signal peut ne pas revenir.
      [sort: non]
    """
    lu, raisons, table = etat["lu"], etat["raisons"], etat["table"]
    fiche, decl = etat["fiche"], etat["decl"]
    seances_d_examen, entrees = etat["seances_d_examen"], etat["entrees"]
    etat["jeu"] = None
    # ④ LE BILAN DU REGISTRE DES ESSAIS (B2) : k du registre (affiché), regards de la LIGNÉE, parts déclarées
    bilan = TR.bilan_de_la_fiche(racine, fiche_id, decl["annees_d_examen"], decl["date_declaration"],
                                 decl["temoins"], sauf=(nom,))
    raisons.update({"bilan " + c: r for c, r in bilan["raisons"].items()})
    # k DU JUGE = LE COMPTE PAR RESSEMBLANCE (réunion I1 du 28-11-2026, contradiction C3 de la relecture V2 ;
    # A-1082, Jean-Luc, 27-11-2026 à 16h46 : les versions RÉELLEMENT envoyées au juge, regroupées par ressemblance,
    # plus les stratégies déjà RÉELLEMENT jugées). Le compte du registre (`k_a_la_date`, dans le bilan) ne décide
    # plus : il est AFFICHÉ (`lu["k_du_registre"]`). Sans séries des versions envoyées, k est INCONNU.
    # L'INSTANT SE PASSE EN TEXTE ISO AVEC FUSEAU (lot I1FIX, 28-11-2026) : `strategies_deja_jugees` le lit par
    # `datetime.fromisoformat` (son ③) ; un objet datetime y levait TypeError dès que les séries existaient — masqué
    # jusque-là parce qu'aucune fiche n'avait de séries (épreuve J, V1 à V15)
    # LE MÊME ENVOI (lot M1FUS3, 03-12-2026 ; RESTREINT au lot M1FUS6, B1 (c) du superviseur R-759) : `k_du_juge`
    # n'écarte plus, parmi les « autres stratégies jugées », que le jugement qui ferme le reçu EN COURS ; un jugement
    # d'une sœur de la même marque sous un AUTRE reçu compte (attaque A6)
    # LE REÇU EN COURS (lot M1FUS6, B1 (c)) : seul le jugement qui fermerait CE reçu est écarté de k
    k_r, k_detail, r_k = KR.k_du_juge(racine, fiche_id, datetime.now(PARIS).isoformat(timespec="seconds"), recu=nom)
    lu["bilan"], lu["k"], lu["k_du_registre"] = bilan, k_detail, bilan["k"]
    if k_r is None:
        raisons["k"] = r_k
    k = k_r if k_r is not None else "INCONNU"
    entrees["k"] = k
    entrees["regards_anterieurs"] = bilan["regards"]
    parts = (None if bilan["lignee"] is None
             else [decl["part_regardee"]] + list(bilan["parts_regardees_declarees"].values()))
    # ⑦ LE JEU. POINT DE BRANCHEMENT ② (règle figée, J2, en attente de Jean-Luc) : si la photographie est retenue,
    # c'est ICI que la trace de ce que le jeu lit (fichiers ouverts, colonnes de la fiche consultées) se prend,
    # puis se confronte à la photographie de la déclaration — NON JUGEABLE en nommant ce qui a changé.
    # LE JEU REÇOIT CE QUE LA PORTE A PRÉPARÉ AVANT LE REGARD (`etat["prep"]`, cause 7 du test d'arrivée, A-1372)
    jeu, r_jeu = _jouer_les_annees_d_examen(fiche, etat.get("prep"), (racine, nom))
    # LE FILET APRÈS LE REGARD (superviseur R-759 du 10-12-2026, point 3) : un jeu qui ne rend rien, ou zéro opération
    # sur des années d'examen que les cours couvrent, n'est pas un verdict — le regard est dépensé sans verdict, et la
    # porte le DIT (`RegardSansVerdict` → `_echec_apres_le_regard`). Avant : « aucune opération », puis « NON TRANCHÉE »
    # au motif « MESURE MANQUANTE », sans message (A-1076 qui revenait).
    if jeu is None:
        raise RegardSansVerdict("le jeu des années d'examen n'a rien rendu après le regard : %s" % r_jeu)
    # ZÉRO OPÉRATION SUR DES ANNÉES COUVERTES : UN VERDICT NOMMÉ POUR CETTE VERSION SEULE (A-1377 ②, décision de
    # Jean-Luc du 10-12-2026 à 17h33, « 1 », sur la recommandation du Chat : « une version à ZÉRO opération sur ses
    # années d'examen reçoit « NON TRANCHÉE — aucune opération », et les autres versions de l'envoi GARDENT leur
    # verdict »). Raison : superviseur R-759 du 10-12-2026 sur travail-arrivee-juge — une seule version sans opération
    # levait `RegardSansVerdict` et l'ENVOI ENTIER perdait son verdict, regard unique dépensé. Ici : le jeu est gardé,
    # la raison est écrite, les mesures ne sont pas prises (rien à mesurer), et `_rendre` pose le verdict
    # MOTIF_AUCUNE_OPERATION. Le jeu qui ne rend RIEN (None, ci-dessus) reste un échec inscrit (`RegardSansVerdict`).
    if not jeu["ops"] and jeu.get("seances_d_examen_lues"):
        texte = ("aucune opération sur %d séance(s) d'examen couvertes par les cours lus (%s → %s)"
                 % (jeu["seances_d_examen_lues"], jeu["periode"][0], jeu["periode"][1]))
        raisons["jeu"] = texte
        etat["aucune_operation"] = texte
        entrees["ops"] = []
        etat["jeu"] = jeu
    else:
        ops = jeu["ops"]
        entrees["ops"] = ops
        # ⑧ LES MESURES
        n_hors, r_hors = _seances_hors_examen(ops, decl, seances_d_examen, parts)
        if r_hors:
            raisons["seances_hors_examen"] = r_hors
        entrees["seances_hors_examen"] = n_hors
        # LES POSITIONS NON TERMINÉES (A-1154, décision de Jean-Luc du 02-12-2026 à 16h04, qui remplace A-1108)
        # entrent au dernier cours dans le point mort, le hasard et les mesureurs (Kelly, Sharpe dégonflé…) ; la
        # grille les relève elle-même, par la même fonction (R-708), pour les AFFICHER.
        jeu, _non_terminees = _operations_jugees(jeu)
        ops = jeu["ops"]
        # RÉUNION 3 (exigence 2 du superviseur de la réunion 2) : la grille et les mesures d'un envoi reçoivent les
        # opérations CONVERTIES (gain jugé, glissement compris) — avant, `entrees["ops"]` gardait les brutes et le
        # mode souple de la grille portait la charge du chemin réel
        entrees["ops"] = ops
        # SANS STOP, PAS DE POINT MORT (A-541 ④, comme `JUGE_DES_STRATEGIES.juger`, lot A645) : le calcul n'est pas
        # appelé (STOP_AUCUN refuse tout calcul) ; la grille rend le contrôle face au point mort INCONNU et le dit
        # (UNE seule garde, celle de JS, qui sert aussi à la vente sur signal, sans objectif, A-645 : deux gardes de suite
        # se couvraient, et retirer la première ne se voyait plus, PorteSansStop S3, 26-12-2026)
        if ops and JS.texte_point_mort_absent(jeu["tp"], jeu["sl"]):
            raisons["point_mort"] = JS.texte_point_mort_absent(jeu["tp"], jeu["sl"])
        elif ops:
            entrees["point_mort_pct"] = J.point_mort_des_operations(jeu["tp"], jeu["sl"], ops, jeu["mod_pos"])
        s_hasard, r_s = J.seuil_de_la_loi(table, "seuil_du_hasard", k if isinstance(k, int) else None)
        # A-1133 (Jean-Luc, 28-11-2026 à 22h57 ; lot I1FIX3, I1-11) : au-delà du plafond, RIEN n'est tiré (un
        # calcul qui ne finirait pas) ; le contrôle 2 rend alors INCONNU et le dit (`controle_2` confronte le même
        # plafond, lu au même endroit)
        plafond, r_pl = C2.plafond_des_tirages(table)
        if s_hasard is not None and plafond is not None:
            # A-1668 : le contrôle ne tire plus rien ; seuls les deux affichages tirent encore, au plus jusqu'au plafond
            s_hasard = max(s_hasard, C2.DIVISEUR_DE_LA_MARGE / plafond)
        # la MÊME fonction que `_hasard` (R-708) : le plafond se confronte au nombre réellement tiré, marge comprise
        if s_hasard is not None and plafond is not None and C2.compter_les_tirages_avec_marge(s_hasard) > plafond:
            raisons["hasard"] = ("la barre %.3g exige %d tirages (marge du Praticien comprise), au-delà du plafond de "
                                 "%d (A-1133) : rien n'est tiré"
                                 % (s_hasard, C2.compter_les_tirages_avec_marge(s_hasard), plafond))
        elif s_hasard is not None and plafond is None:
            raisons["hasard"] = r_pl
        elif s_hasard is not None and ops:
            # UN ACHAT TIRÉ QUE LES FRAIS NE CHIFFRENT PAS → contrôle 2 INCONNU, dit (A-1504 ⑥, même règle que le
            # plafond ci-dessus : un contrôle qui n'a pas pu se mesurer n'est jamais réussi, R-734) ; aucun frais inventé
            rendus, r_frais = _hasard_ou_sa_raison(racine, jeu, s_hasard)
            if rendus is None:
                raisons["hasard"] = r_frais
            else:
                entrees["hasard"] = rendus
        else:
            raisons["hasard"] = r_s or "aucune opération"
        externes = {}
        fonctions, r_mes = _mesureurs()
        raisons.update(r_mes)
        for cle, mesurer in fonctions.items():
            m, r_m = mesurer(racine, fiche, ops)
            if m is None:
                raisons[cle] = r_m
            else:
                externes[cle] = m
        entrees["mesures_externes"] = externes
        # LA COURBE DU COMPTE AU JOUR LE JOUR, RÉÉVALUÉE AUX CLÔTURES (lot V, 03-12-2026 ; A-1071 (a), Jean-Luc,
        # 27-11-2026 à 13h46 ; R-505 v2 l. 67) : la voie RÉFUTÉE de la grille se juge sur elle, jamais opération par
        # opération. La fonction existe (MODULE_COURBE_DU_COMPTE.courbe_du_compte, mode AU_COURS) : appelée, pas
        # recopiée (R-708) ; mêmes opérations (gain jugé) et mêmes séances que le contrôle 1 d'un envoi. Une courbe
        # impossible ferme la voie RÉFUTÉE, et le dit.
        import MODULE_COURBE_DU_COMPTE as CC
        try:
            entrees["courbe_du_compte"] = CC.courbe_du_compte(ops, seances_d_examen,
                                                              CC.clotures_des_cours(jeu["cours"]))
        except (ValueError, KeyError, TypeError) as e:
            raisons["courbe_du_compte"] = "courbe du compte des 30 %% impossible : %s" % e
        etat["jeu"] = jeu


def juger_une_fiche(racine, fiche_id, cas):
    """Rend le verdict de R-505 d'une fiche, en lisant ELLE-MÊME tout ce que la grille croit.

    ① RÔLE — LA porte d'entrée du jugement (superviseur R-759 du 11-11-2026, lot B, point 3 ②). Elle lit la fiche, la
      déclaration engagée, k, la table de la loi, le calendrier, le registre des essais ; elle préenregistre son
      regard, joue la fiche sur ses années d'examen, mesure, appelle la grille gelée, et inscrit le résultat.
    ② CONTEXTE D'APPEL — L'épreuve de J (dépôt à vérité connue). Destinée au juge des stratégies et au laboratoire.
    ③ ENTRÉE — `racine` : un dépôt git complet · `fiche_id` : l'identifiant au registre des stratégies, tel qu'écrit ·
      `cas` : « 1 » ou « 2 », le cas de R-505 que l'appelant croit juger ; il n'est CRU que s'il est celui de la
      déclaration (la déclaration fixe le cas : contrat DECLARATION_DATEE, champ `cas`).
    ④ CONDITIONS D'ENTRÉE — La fiche existe au registre (sinon LookupError) ; la table de la loi est lisible au
      registre des règles de la racine (sinon ValueError de `table_de_la_loi` ; un registre ABSENT rend INCONNU) ;
      HEAD est la branche principale et l'arbre est propre (sinon INCONNU) ; le dépôt distant joignable (le regard se
      pousse avant le jeu ; sinon RuntimeError de l'inscription, et rien n'est joué).
    ⑤ SORTIE — UNE valeur : le rendu de `grille_de_validation` (sept clés : verdict, motif, premier_controle_bloquant,
      seuil_de_preuve, seuil_du_hasard, controles, non_terminees), plus `lu` : ce que la porte a lu et pourquoi elle s'est arrêtée
      ({fiche_id, cas_declare, declaration : le rendu de `lire_la_declaration`, k, regard, bilan : celui de B2, raisons}).
      [rend: 1]
    ⑥ TRAITEMENT — ① HEAD = la branche principale du contrat et arbre propre (`_head_est_la_branche`), sinon tout
      INCONNU (table vide, `cas=None`), et rien n'est lu ni joué · ①bis le registre des règles absent → tout INCONNU
      (relecteur J, D8) · ①ter la table de la loi, recouverte par les seuils de R-505 v2 pas encore au REGISTRE
      (`MODULE_JUGEMENT.table_des_seuils_en_attente`, A-1093), et la fiche · ①quater une fiche MARQUÉE (A-921) reçoit
      le réglage « quand jouer » de sa chaîne (`VERIFIER_LA_CHAINE.quand_jouer_de_la_chaine`, sous `exiger`, A-1163 ① ;
      lot JQUAND2) ; inconnu, illisible ou en conflit → tout INCONNU, rien n'est inscrit ni joué · ② la déclaration, par `DECLARER_UNE_STRATEGIE.lire_la_declaration`
      (B3) : COMPLETE → on continue ; NON_JUGEABLE (absente, incomplète, non engagée avant le premier regard, empreinte
      du code changée) → NON JUGEABLE avec ses champs ; ILLISIBLE → contrôle ① INCONNU ; dans ces deux cas RIEN n'est
      joué (aucun regard sans déclaration) · ②bis une version de moulinette (fiche marquée) dont la déclaration n'est
      pas EXACTEMENT celle de sa mère, identifiant seul changé (`_declaration_de_version_refusee`, A-1199) → NON
      JUGEABLE avec les champs qui diffèrent, `date_declaration` en tête, rien n'est inscrit ni joué (lot M1FUS3) · ③ le cas : celui de la déclaration ; l'appelant en dit un autre → cas inconnu ·
      ⑤ les séances d'examen au calendrier (`seances_entre`) · ⑤bis cas 2 : la frontière de la fiche et le début des
      années d'examen doivent être la frontière décidée (`MODULE_JUGEMENT.frontiere_refusee`, A-1155, JQ-4), sinon NON
      JUGEABLE, rien n'est inscrit ni joué · ⑤ter la case `epoques` nomme le découpage figé en quatre types de marché
      (`MODULE_JUGEMENT.lire_la_case_des_types_de_marche`, A-1197) ; illisible → NON JUGEABLE (champ epoques), rien
      n'est inscrit ni joué (E1 du superviseur R-759, 03-12-2026) · ⑤quater une fiche MARQUÉE ne se juge que par
      envoi (`_se_juge_par_envoi`, lot M1FUS6, B1 (b) du superviseur R-759) → NON JUGEABLE motif « envoi », rien
      n'est inscrit ni joué · ⑥ PRÉENREGISTRER le regard · ④ puis le BILAN de B2
      (`bilan_de_la_fiche`, en s'excluant par `sauf`) : k du registre (AFFICHÉ seulement), regards de la lignée,
      parts déjà regardées déclarées par la lignée ; k du juge par `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.k_du_juge`
      (A-1082, réunion I1), hors du seul jugement qui fermerait CE regard (lot M1FUS3, restreint au lot M1FUS6) · ⑦ jouer ·
      ⑧ séances hors examen (toutes les opérations), puis les positions NON TERMINÉES mises à part
      (`_operations_jugees`, A-1154 qui remplace A-1108 : comptées au dernier cours, relevées) avant le point mort, le hasard et les mesures externes des mesureurs du contrat (`_mesureurs`) · ⑨ la grille · ⑨ter TOUT
      CE QUI PRÉCÈDE SE FAIT DANS LA FENÊTRE DES CHARGEMENTS (`DECLARER_UNE_STRATEGIE.fenetre_des_chargements`) : un
      fichier réellement exécuté hors de l'empreinte du juge et du module de signal, un processus Python enfant →
      NON JUGEABLE, champ `empreinte_code_juge` (`_contre_verifier_les_chargements`) · ⑩ inscrire le
      résultat (ou l'échec, puis relever l'erreur). DEPUIS LE LOT M1FUS4 (03-12-2026), ① à ⑤ter vivent dans
      `_avant_le_regard` et ④, ⑦, ⑧ dans `_apres_le_regard`, partagés avec `juger_un_envoi` (R-708) ; le texte et
      l'ordre des gestes sont inchangés. Le Sharpe dégonflé (contrôle 1) ne se mesure que sur un envoi entier : ici,
      son mesureur rend None et le contrôle est INCONNU (« Validée » passe par `juger_un_envoi`).
    ⑦ UNITÉ — Celles de la grille : probabilités sans unité, point mort en POURCENTS, gains en EUROS.
    ⑧ POURQUOI — Point 2 du superviseur : une liste vide reçue ne distingue pas « lu et rien » de « pas lu ». Ici,
      chaque entrée de la grille est soit LUE par la porte, soit None avec sa raison (INCONNU) — jamais une valeur
      d'appelant. Le regard est préenregistré AVANT le jeu (A-226 : « même une expérience sans résultat est
      enregistrée ») : un second jugement des mêmes années voit le premier.
    ⑨ CE QUI CLOCHE — ① Le barème est celui des verdicts (`bareme=None`, comme `juger`) : le champ `bareme` de la
      déclaration n'est pas confronté (BACKLOG). ② La lignée se lit chez B2 (portée au fichier
      `donnees/REGLAGES_DU_REGISTRE_DES_ESSAIS.csv`) : la porte ne lui passe que la fiche, les années, la date, les
      témoins et son propre regard. ③ Un appel qui
      lève APRÈS le préenregistrement laisse un regard inscrit avec son échec : c'est voulu (A-226) ; depuis le
      10-12-2026 (`_echec_apres_le_regard`), il le dit aussi en clair, « REGARD UNIQUE DÉPENSÉ SANS VERDICT ». ④ LIMITE (e) DU
      SUPERVISEUR J, ÉCRITE ET NON DÉFENDUE : un appelant du même processus qui réassigne `C.BRANCHE_PRINCIPALE`,
      remplace une fonction, mute `C.MESUREURS_DU_JUGE` ou calcule à la main passe outre (M4) — périmètre « erreur
      d'agent, pas faussaire » (J1, décidée par Jean-Luc le 12-11-2026 à 08h58, « 1 · Empêcher l'erreur (recommandé) », BACKLOG A-708). ⑤ Deux jugements
      simultanés du même périmètre se BLOQUENT l'un l'autre (chacun voit le regard de l'autre) : le côté strict.
      ⑥ La porte de la chaîne (`VERIFIER_LA_CHAINE.porte_du_juge`) n'est PAS appelée ici : le réglage d'une version de
      moulinette est lu dans une combinatoire que rien ne confronte à son témoin dans cette porte (BACKLOG).
      ⑦ Cause 7 du test d'arrivée (10-12-2026) : les cours du jeu sont ceux de la chaîne (`_cours_de_la_porte`) ; une
      fiche NON MARQUÉE est refusée avant le regard (REFUS_HORS_CHAINE, A-1375 : un seul chemin, l'entraînement puis
      l'examen final), et une fiche marquée se juge par envoi : cette porte ne juge donc plus aucune fiche ; le seul
      chemin est `juger_un_envoi`, appelé par l'étape « verdict » de programmes/ENCHAINER_LA_MOULINETTE.py.
    ⑩ EFFET — Inscrit et POUSSE deux entrées sur la branche des regards quand la déclaration permet de jouer (aucun
      fichier du disque) ; lance git ; exécute les modules de positions, de statistiques et de signal.
    ⑪ TERMINAISON — Rend la main, ou lève (LookupError, ValueError, et ce que lèvent les lecteurs du juge) ; git et le
      module de signal peuvent ne pas revenir.
      [sort: non]
    """
    with D.fenetre_des_chargements(racine) as releve:      # ⑨ter : ce qui se charge au jugement est relevé
        return _juger_une_fiche_dans_la_fenetre(racine, fiche_id, cas, releve)


def _juger_une_fiche_dans_la_fenetre(racine, fiche_id, cas, releve):
    """Le corps de `juger_une_fiche`, exécuté dans la fenêtre des chargements (point ① (c) du superviseur R-759 du
    04-12-2026).
    ① RÔLE — juger une fiche, puis contre-vérifier ce qui a été chargé.
    ② CONTEXTE D'APPEL —
    `juger_une_fiche`, seule.
    ③ ENTRÉE — celles de `juger_une_fiche` (`racine`, `fiche_id`, `cas`), plus `releve` (`D.fenetre_des_chargements`).
    ④ CONDITIONS D'ENTRÉE — celles de `juger_une_fiche`.
    ⑤ SORTIE — UNE valeur : celle de `juger_une_fiche`.
    [rend: 1]
    ⑥ TRAITEMENT — celui de `juger_une_fiche` (⑥), ⑨ter compris.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — garder le texte des gestes
    tel quel (les épreuves J le sabotent mot pour mot) en ouvrant la fenêtre AVANT le premier geste.
    ⑨ CE QUI CLOCHE — Une sortie anticipée (refus avant le regard) n'est pas contre-vérifiée : rien n'a été joué.
    ⑩ EFFET — celui de `juger_une_fiche`.
    ⑪ TERMINAISON — celle de `juger_une_fiche`.
    [sort: non]
    """
    maintenant = _maintenant()
    raisons = {}
    lu = {"fiche_id": fiche_id, "cas_declare": None, "declaration": None, "k": None, "regard": None,
          "raisons": raisons}
    table = {}      # vide tant qu'elle n'est pas lue : la grille rend alors chaque contrôle INCONNU
    etat = {"lu": lu, "raisons": raisons, "table": table}
    # ①bis À ⑤ter : tout ce qui précède le regard (`_avant_le_regard`, partagé avec `juger_un_envoi`, lot M1FUS4)
    anticipee = _avant_le_regard(racine, fiche_id, cas, maintenant, etat)
    if anticipee is not None:
        return _rendre(etat, anticipee)
    # ⑤quater UNE FICHE MARQUÉE SE JUGE PAR ENVOI, JAMAIS SEULE (lot M1FUS6, bloquant B1 (b) du superviseur R-759 du
    # 03-12-2026, attaque A6) : AVANT tout regard, rien n'est inscrit ni joué
    r_envoi = _se_juge_par_envoi(racine, fiche_id, etat["fiche"])
    if r_envoi:
        raisons["envoi"] = r_envoi
        return _rendre(etat, dict(etat["entrees"], cas=None, declaration_manquants=["envoi"]))
    fiche, decl = etat["fiche"], etat["decl"]
    # ⑥ LE REGARD : préenregistré AVANT le jeu, puis les regards antérieurs de cette fiche, lui excepté
    # L'HYPOTHÈSE CONTIENT L'EMPREINTE DES RÉGLAGES (CARNET partie 1, 14-11-2026 ; superviseur R-759, §4.3) : la seule
    # définition des réglages, celle du juge, plus la période regardée et le barème — jamais les cases recopiées.
    hypothese = {"empreinte_des_reglages": JS.empreinte_des_reglages(fiche, JS.lire_module_du_jour(racine))[0],
                 "periode": decl["annees_d_examen"], "bareme": decl["bareme"]}
    nom = TR.preenregistrer(racine, fiche_id, hypothese, declaration=decl)
    lu["regard"] = nom
    try:
        # ④ LE BILAN, k, ⑦ LE JEU, ⑧ LES MESURES (`_apres_le_regard`, partagé avec `juger_un_envoi`, lot M1FUS4)
        _apres_le_regard(racine, fiche_id, nom, etat)
        # ⑨ LA GRILLE
        rendu = _rendre(etat, etat["entrees"])
        # ⑨ter LA CONTRE-VÉRIFICATION DES CHARGEMENTS (superviseur R-759 du 04-12-2026, point ① (c)) : un fichier
        # réellement chargé au jugement hors de l'empreinte du juge → NON JUGEABLE, champ empreinte_code_juge
        rendu = _contre_verifier_les_chargements(racine, etat, releve, rendu,
                                                 [JS.declaration_du_signal(fiche or {})[0]])
        # ⑩ LE RÉSULTAT DU REGARD — SOUS LE FILET depuis le 10-12-2026 (superviseur R-759 sur 4b7de7e17, point 2 (b) :
        # une exception à l'inscription dépensait le regard sans inscrire d'échec)
        # LE JOURNAL DES JUGEMENTS : les clés viennent du contrat (RESULTAT_D_UN_JUGEMENT), que le compte de k relit (A-1082)
        TR.inscrire_le_resultat(racine, nom, resultat={c: rendu[c] for c in C.RESULTAT_D_UN_JUGEMENT})
        return _inscrire_le_verdict(racine, etat, rendu)
    except BaseException as e:
        _echec_apres_le_regard(racine, nom, e)     # inscrit ET dit en clair que le regard est dépensé sans verdict
        raise


def _se_juge_par_envoi(racine, fiche_id, fiche):
    """Dit si une fiche ne peut se juger que par envoi (fiche marquée, au disque OU à J1PREP), et pourquoi ; vide si
    elle se juge seule.

    ① RÔLE — Le refus, par `juger_une_fiche`, de toute fiche qui porte une marque de moulinette (A-921), ou qui la
      portait au commit J1PREP (lot M1FUS7, E-T8).
    ② CONTEXTE D'APPEL — `juger_une_fiche`, une fois, après `_avant_le_regard`, AVANT le préenregistrement.
    ③ ENTRÉE — `racine` : le dépôt (HEAD = la branche principale, vérifié par `_avant_le_regard`) · `fiche_id` :
      l'identifiant tel que reçu · `fiche` : la ligne du registre des stratégies (dictionnaire), telle que la porte
      l'a lue au disque.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la raison du refus (texte non vide), ou "" (fiche non marquée, ni au disque ni à J1PREP).
      [rend: 1]
    ⑥ TRAITEMENT — ① `VERIFIER_LA_CHAINE.marque_de(fiche)` : une marque → refus « se juge par envoi » ; une marque mal
      formée (Impossible) → refus aussi · ② (lot M1FUS7) `_marque_au_commit_j1prep` : histoire ou registre figé
      illisibles → refus ; une marque au commit J1PREP → refus « portait la marque à J1PREP » ; sinon "".
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Bloquant B1 (b) du superviseur R-759 du 03-12-2026, attaque A6 mesurée : `juger_une_fiche` sur
      RG-MERE-E01-0001 seule dépensait un regard sur les 30 %, puis l'envoi [0001, 0002] rendait 0001 BLOQUE mais 0002
      « Validée » — les mêmes 30 % de la même marque regardés deux fois. R-505 v2, étape 4 : « partent au juge TOUTES
      les versions » ; étape 5 : « UNE SEULE FOIS ». La propriété : AUCUN regard ne s'inscrit au nom d'une seule
      fiche marquée ; le seul chemin est `juger_un_envoi`. ② (lot M1FUS7) attaque T8 du superviseur R-759, mesurée
      sur aba082222 : la colonne « origine » de RG-MERE-E01-0002 réécrite au disque (« copie manuelle »), commitée —
      0002 jugée seule était acceptée (regard inscrit, regard_unique PASSE) : la marque se lisait sur une colonne
      modifiable. Elle se lit aussi au registre FIGÉ du commit J1PREP (E-T8).
    ⑨ CE QUI CLOCHE — ① Les refus de `_avant_le_regard` (déclaration, frontière, types…) passent AVANT celui-ci : une
      fiche marquée mal déclarée garde son motif (les étapes E5bis, E7 et E8 de la répétition générale le lisent).
      ② Une fiche marquée sans commit J1PREP (séries jamais commitées) puis démarquée au disque n'est pas vue
      (`TENIR_LE_REGISTRE_DES_ESSAIS.commit_j1prep`, ⑨ ①). ③ Deux appels git de plus par fiche jugée seule (trois si
      elle a un commit J1PREP).
    ⑩ EFFET — Lance git en lecture ; écrit puis efface une copie temporaire (registre figé).
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir.
      [sort: non]
    """
    try:
        marque = VC.marque_de(fiche)
    except VC.Impossible as e:
        return "marque de moulinette mal formée, la fiche ne se juge ni seule ni par envoi : %s" % e
    if marque is None:
        pose, marque, r_fig = _marque_au_commit_j1prep(racine, fiche_id)
        if r_fig:
            return "marque figée de %s illisible (E-T8), la fiche ne se juge pas seule : %s" % (fiche_id, r_fig)
        if marque is None:
            return ""
        return ("la fiche %s portait la marque de moulinette %s %s au commit J1PREP %s et ne la porte plus au registre "
                "(démarquage, attaque T8) : elle se juge par envoi, jamais seule — aucun regard inscrit"
                % (fiche_id, marque[0], marque[1], pose[:12]))
    return ("la fiche %s porte la marque de moulinette %s %s : elle se juge par envoi (`juger_un_envoi`, R-505 v2, "
            "étapes 4 et 5), jamais seule — aucun regard inscrit" % (fiche.get("id"), marque[0], marque[1]))


def _marque_au_commit_j1prep(racine, fiche_id):
    """Rend la marque de moulinette qu'une fiche portait au registre des stratégies À SON COMMIT J1PREP.

    ① RÔLE — LA lecture de la marque à la source FIGÉE (lot M1FUS7, exigence E-T8 du superviseur R-759).
    ② CONTEXTE D'APPEL — `_se_juge_par_envoi` (porte d'une fiche) ; `_refus_de_l_envoi` (porte d'un envoi, ⑥).
    ③ ENTRÉE — `racine` : un dépôt git · `fiche_id` : l'identifiant (ramené à sa forme canonique ici).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : le commit J1PREP (40 hex, ou "" s'il n'y en a pas), la marque figée ((stratégie, essai)
      ou None) et la raison d'illisibilité ("" si tout se lit).
    [rend: 3]
    ⑥ TRAITEMENT — ① forme canonique (`CONTRATS.identite_de_la_fiche`, sinon l'identifiant tel quel) ·
      ② `TENIR_LE_REGISTRE_DES_ESSAIS.commit_j1prep` ; None → raison ; "" → ("", None, "") · ③ le registre à ce commit
      (`registre_et_declarations_au_commit`) ; la ligne de la fiche ; `VERIFIER_LA_CHAINE.marque_de` (mal formée → raison).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — E-T8 : « la marque et l'unité se lisent à une source FIGÉE […] Refuser, avant tout regard, une fiche
      qui porte une marque à J1PREP et qui ne la porte plus » ; T8 mesurée : un DictWriter qui réécrit le registre
      efface la marque sans le vouloir.
    ⑨ CE QUI CLOCHE — Voir `commit_j1prep` ⑨ (une fiche sans séries commitées n'a pas de commit J1PREP).
    ⑩ EFFET — Lance git en lecture ; écrit puis efface une copie temporaire.
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir.
      [sort: non]
    """
    canon, _r = C.identite_de_la_fiche(racine, fiche_id)
    canon = canon if canon is not None else fiche_id
    pose, raison = TR.commit_j1prep(racine, canon)
    if pose is None:
        return "", None, raison
    if not pose:
        return "", None, ""
    figees, _decls, raison = TR.registre_et_declarations_au_commit(racine, pose)
    if figees is None:
        return pose, None, raison
    try:
        return pose, VC.marque_de(figees.get(canon) or {"id": canon}), ""
    except VC.Impossible as e:
        return pose, None, "marque mal formée au commit J1PREP %s : %s" % (pose[:12], e)


def _verdict_de_tete(canons, rendus):
    """Rend la version dont le verdict porte en tête le résultat d'un envoi au journal : la MOINS favorable jugée.

    ① RÔLE — Choisir les clés RESULTAT_D_UN_JUGEMENT que le journal des jugements porte pour un envoi.
    ② CONTEXTE D'APPEL — `juger_un_envoi`, une fois, avant d'inscrire le résultat du reçu.
    ③ ENTRÉE — `canons` : les versions de l'envoi · `rendus` : {version : rendu de la grille (clé `verdict`)}.
    ④ CONDITIONS D'ENTRÉE — `canons` non vide, chaque version dans `rendus`.
    ⑤ SORTIE — UNE valeur : l'identifiant de la version de tête.
      [rend: 1]
    ⑥ TRAITEMENT — ① rang d'un verdict = son rang dans CONTRATS.MOTS_DU_VERDICT (0 = « Validée »), un mot hors du
      contrat après tous · ② les versions dont le verdict n'est PAS « NON JUGEABLE », s'il y en a, sinon toutes ·
      ③ parmi elles, le rang le PLUS GRAND (le moins favorable), puis l'identifiant le plus petit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Non bloquant N3 du superviseur R-759 du 03-12-2026 (sabotage X4, muet) : le journal portait le verdict
      le PLUS favorable ; un lecteur du journal qui ne lit que la tête (le compte de k, un tableau) verrait « Validée »
      pour un envoi dont une version est RÉFUTÉE. `par_version` fait foi pour chaque version. « NON JUGEABLE » n'est
      en tête que si aucune version n'a été jugée : `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees` ne
      compte pas un jugement « NON JUGEABLE », et un envoi dont une version a été jugée doit compter dans k.
      (lot M1FUS7, non bloquant du superviseur) « NON JUGEABLE » se reconnaît à son MOT (MOT_NON_JUGEABLE, le mot que
      `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.strategies_deja_jugees` compare), plus à sa position dans le contrat ; un
      contrat qui ne le porte plus lève ValueError.
    ⑨ CE QUI CLOCHE — L'ordre « moins favorable » est celui du contrat (Validée, RÉFUTÉE, NON TRANCHÉE, NON JUGEABLE) :
      NON TRANCHÉE passe après RÉFUTÉE. Choix de lot, signalé (aucune règle ne classe ces deux mots).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main, ou lève ValueError (mot absent du contrat).
      [sort: non]
    """
    def rang(v):
        """Rang d'un verdict dans le contrat ;
        ① RÔLE — classer ·
        ② `_verdict_de_tete` ·
        ③ `v` : une version ·
        ④ — ·
        ⑤ UNE valeur, un entier
        [rend: 1] ·
        ⑥ index dans MOTS_DU_VERDICT, sinon leur nombre ·
        ⑦ — ·
        ⑧ un mot inconnu
        est le moins favorable ·
        ⑨ — ·
        ⑩ aucun ·
        ⑪ rend la main
        [sort: non]"""
        return (C.MOTS_DU_VERDICT.index(rendus[v]["verdict"]) if rendus[v]["verdict"] in C.MOTS_DU_VERDICT
                else len(C.MOTS_DU_VERDICT))
    if MOT_NON_JUGEABLE not in C.MOTS_DU_VERDICT:
        raise ValueError("le mot %r n'est plus au contrat MOTS_DU_VERDICT" % MOT_NON_JUGEABLE)
    juges = [v for v in canons if rendus[v]["verdict"] != MOT_NON_JUGEABLE] or list(canons)
    return sorted(juges, key=lambda v: (-rang(v), v))[0]


def _series_fixees_au_commit_j1prep(racine, version, rel, empreinte):
    """Dit si les séries d'une version sont celles que le commit J1PREP a posées avec sa déclaration ; vide si oui.

    ① RÔLE — Fixer l'empreinte des séries AVANT le regard : au commit qui a posé la déclaration de la version.
    ② CONTEXTE D'APPEL — `_refus_de_l_envoi`, une fois par version, après la confrontation des séries entre elles.
    ③ ENTRÉE — `racine` : le dépôt (HEAD = la branche principale, arbre propre : vérifié par `_avant_le_regard`) ·
      `version` : l'identifiant canonique · `rel` : le chemin relatif des séries · `empreinte` : celle des octets lus
      sur le disque (16 hex).
    ④ CONDITIONS D'ENTRÉE — git ; une histoire superficielle est REFUSÉE ici (⓪).
    ⑤ SORTIE — UNE valeur : la raison du refus, ou "".
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ (lot M1FUS7, T7) l'histoire de HEAD entière (`TENIR_LE_REGISTRE_DES_ESSAIS.histoire_lisible`),
      sinon refus · ① le PREMIER commit de HEAD qui a AJOUTÉ le fichier des séries (`git log --diff-filter=A
      --reverse`) ; aucun → refus · ② les octets du fichier à ce commit : leur empreinte doit être celle du disque ·
      ③ la déclaration de la version (une ligne du fichier des déclarations dont `fiche_id` est la version) doit
      exister à ce commit et ne PAS exister à son parent : séries et déclaration posées au MÊME commit (J1PREP).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Bloquant B3 du superviseur R-759 du 03-12-2026, attaque A4 mesurée : une ligne sur deux des séries
      retirée APRÈS la déclaration, puis commitée — les deux versions sortaient « Validée », rien ne le voyait. Les
      séries décident k, la PBO et les groupes du Sharpe dégonflé : changées après la déclaration, elles changent le
      jugement sous la même déclaration. PROPRIÉTÉ : ce qui est lu = ce que J1PREP a posé avec la déclaration.
    ⑨ CE QUI CLOCHE — ① Un fichier changé puis remis à l'octet passe (ce qui est lu est bien ce qui a été posé).
      ② Une déclaration posée AVANT les séries, dans un commit à part, est refusée (le circuit J1PREP les pose
      ensemble : `PREPARER_J1PREP.preparer`, puis un commit, A-1200). ③ Quatre appels git par version.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir.
      [sort: non]
    """
    import csv
    import hashlib
    import io
    git = TR.git_de(racine)
    # (lot M1FUS7, T7) L'HISTOIRE ENTIÈRE, VÉRIFIÉE ICI : en clone superficiel, le commit racine « ajoute » tout fichier,
    # et la garde passait seule ; elle ne dépend plus d'une autre garde (la déclaration engagée) pour le voir
    sommet, r_h = TR.histoire_lisible(racine, "HEAD")
    if sommet is None:
        return "séries de %s non confrontables au commit J1PREP : %s" % (version, r_h)
    code, s = git("log", "--format=%H", "--diff-filter=A", "--reverse", "HEAD", "--", rel)
    commits = s.decode().split() if code == 0 else []
    if not commits:
        return "séries de %s jamais commitées sur la branche principale (J1PREP) : %s" % (version, rel)
    pose = commits[0]
    code, octets = git("show", "%s:%s" % (pose, rel))
    if code != 0:
        return "séries de %s illisibles au commit %s" % (version, pose[:12])
    if hashlib.sha256(octets).hexdigest()[:16] != empreinte:
        return ("séries de %s CHANGÉES depuis le commit %s qui les a posées (empreinte %s au commit, %s lue) : "
                "elles se fixent au commit J1PREP, avant le regard" % (
                    version, pose[:12], hashlib.sha256(octets).hexdigest()[:16], empreinte))

    def declaree(commit):
        """La version a-t-elle une ligne au fichier des déclarations de ce commit ?
        ① RÔLE — lire une révision ·
        ② `_series_fixees_au_commit_j1prep` ·
        ③ `commit` : un commit ·
        ④ — ·
        ⑤ UNE valeur, booléen
        [rend: 1] ·
        ⑥ git show,
        csv, `fiche_id` comparé tel quel ·
        ⑦ — ·
        ⑧ la date de pose ·
        ⑨ un fichier absent → False ·
        ⑩ git ·
        ⑪ rend la main
        [sort: non]"""
        c, o = git("show", "%s:%s" % (commit, C.DECLARATIONS_DATEES))
        if c != 0:
            return False
        return any((l.get("fiche_id") or "").strip() == version
                   for l in csv.DictReader(io.StringIO(o.decode("utf-8"))))
    code, s = git("rev-parse", "--verify", "-q", pose + "^")
    parent = s.decode().strip() if code == 0 else ""
    if not declaree(pose) or (parent and declaree(parent)):
        return ("séries de %s posées au commit %s, qui n'est pas celui de sa déclaration (J1PREP pose les deux "
                "ensemble)" % (version, pose[:12]))
    return ""


def _contre_verifier_les_chargements(racine, etat, releve, rendu, modules_signal):
    """Rend le rendu tel quel si tout ce qui a été chargé au jugement est dans l'empreinte, sinon un rendu NON JUGEABLE.

    ① RÔLE — Le geste ⑨ter de `juger_une_fiche` (point ① (c) du superviseur R-759 du 04-12-2026).
    ② CONTEXTE D'APPEL — `_juger_une_fiche_dans_la_fenetre`, `_juger_un_envoi_dans_la_fenetre`, après la grille, fenêtre ouverte.
    ③ ENTRÉE — `racine` · `etat` : l'état du jugement · `releve` : celui de `D.fenetre_des_chargements` · `rendu` : le
    rendu de la grille · `modules_signal` : les cases `module_signal` admises.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : `rendu`, ou un nouveau rendu de la grille avec `declaration_manquants=
    ["empreinte_code_juge"]` (verdict NON JUGEABLE).
    [rend: 1]
    ⑥ TRAITEMENT — `D.chargements_hors_empreinte` ; un écart → la raison `empreinte_code_juge` les nomme tous, et la
    grille est rappelée (`_rendre`, le seul appel de la grille).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — La déclaration fige l'empreinte de la liste calculée par analyse ; si le juge a chargé
    autre chose, ce qui a été jugé n'est pas la règle figée (R-505 ①), quel que soit le verdict de la grille.
    ⑨ CE QUI CLOCHE — Les limites de la fenêtre (`fenetre_des_chargements`, ⑨).
    ⑩ EFFET — écrit dans
    `etat["raisons"]`.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    hors = D.chargements_hors_empreinte(racine, releve, modules_signal)
    if not hors:
        return rendu
    etat["raisons"]["empreinte_code_juge"] = ("chargé au jugement HORS de l'empreinte du juge (le code jugé n'est pas "
                                              "la règle figée) : " + " ; ".join(hors))
    return _rendre(etat, dict(etat["entrees"], declaration_manquants=["empreinte_code_juge"]))


# A-1394 : le motif d'un verdict dont le test « en supposant le pire » n'a pas pu tourner (R-734)
# — écrit dans la forme « MESURE MANQUANTE <contrôle> » du contrat (CONTRATS.MOTIFS_DE_NON_TRANCHEE) : la première
# version (« TEST EN SUPPOSANT LE PIRE NON FAIT … ») était HORS CONTRAT et faisait lever `inscrire_un_verdict` après le
# regard (superviseur R-759 du 11-12-2026, BLOQUANT)
MOTIF_PIRE_NON_FAIT = "MESURE MANQUANTE pire (test en supposant le pire non fait, A-1394, A-1388, R-734)"


def _rendre(etat, entrees):
    """Appelle la grille gelée avec les entrées lues par la porte, et joint ce que la porte a lu.

    ① RÔLE — LE seul appel de la grille (`MODULE_JUGEMENT.grille_de_validation`), pour une fiche seule ou pour chaque
      version d'un envoi.
    ② CONTEXTE D'APPEL — `juger_une_fiche` et `juger_un_envoi`, à chacune de leurs sorties.
    ③ ENTRÉE — `etat` : le dictionnaire du jugement d'une fiche (clés `table`, `lu`) · `entrees` : les entrées nommées
      de `grille_de_validation`, sauf la table.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le rendu de la grille, avec les clés `affichages` (lot A) et `lu`.
      [rend: 1]
    ⑥ TRAITEMENT — appeler ; si la porte a dit une raison du hasard (`etat["raisons"]["hasard"]`) et que le contrôle
      `bat_le_hasard` est INCONNU, mettre cette raison en tête de sa case (superviseur R-759 du 17-12-2026, TM-1) ;
      si la version a été jouée sans AUCUNE opération sur des années couvertes
      (`etat["aucune_operation"]`, posé par `_apres_le_regard`), verdict NON TRANCHÉE, motif MOTIF_AUCUNE_OPERATION,
      premier contrôle bloquant « observations_independantes » (A-1377 ②, décision de Jean-Luc du 10-12-2026 à
      17h33) ; si le garde-fou de la grille a refusé (`etat["grille"]`, posé par `_avant_le_regard`),
      remplacer verdict, motif et premier contrôle bloquant par NON TRANCHÉE, CONTRATS.MOTIF_DU_REFUS_DE_LA_GRILLE et
      « grille » (lot M1FUS8) ; joindre les lignes de la garde M et du test du pire (clé « lignes_de_la_composition »,
      A-1394), et NON TRANCHÉE (MOTIF_PIRE_NON_FAIT) si ce test n'a pas pu tourner ; joindre les phrases de la fin
      des années d'examen (clé « lignes_de_la_fin_de_l_examen », `lignes_de_la_fin_de_l_examen` : le recul de la fin
      des achats, décision de Jean-Luc du 18-12-2026 à 16h30 ; les positions vendues à la clôture de la dernière
      séance d'examen, décision du même jour à 19h07) ; puis les affichages
      (`AFFICHER_LE_VERDICT.afficher_le_verdict`, sur une copie : ils ne changent ni le verdict ni rien du rendu) ;
      joindre.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un seul endroit appelle la grille (c'était la fonction locale `rendre` de `juger_une_fiche` jusqu'au
      lot M1FUS4). A-1377 ② : une version sans opération ne fait plus tomber l'envoi (superviseur R-759 du
      10-12-2026) ; son verdict se pose ici, au seul endroit qui rend un verdict.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = J.grille_de_validation(etat["table"], **entrees)
    # LA RAISON DU HASARD DITE PAR LA PORTE SURVIT JUSQU'AU VERDICT INSCRIT (superviseur R-759 du 17-12-2026, TM-1,
    # question 2) : la grille gelée ne lit que les rejets de son garde d'entrée ; un contrôle 2 INCONNU dont la PORTE
    # sait la cause (achat tiré non chiffrable, A-1504 ⑥ ; plafond des tirages, A-1133) écrivait « étalon de hasard non
    # reçu ». La case `bat_le_hasard` porte désormais la raison de la porte en tête ; l'état du contrôle n'est pas touché.
    _r_h = (etat.get("raisons") or {}).get("hasard")
    _c_h = (r.get("controles") or {}).get("bat_le_hasard")
    if _r_h and isinstance(_c_h, dict) and _c_h.get("etat") == "INCONNU" and _r_h not in str(_c_h.get("raison") or ""):
        _c_h["raison"] = C.SEPARATEUR_DES_RAISONS_DU_JUGE.join(x for x in (_r_h, _c_h.get("raison")) if x)
    if etat.get("aucune_operation"):
        # A-1377 ② : la version jouée sans AUCUNE opération sur des années couvertes — NON TRANCHÉE, motif nommé, quel
        # que soit le rendu de la grille sur des entrées vides (posé par `_apres_le_regard`)
        r.update(verdict=C.MOTS_DU_VERDICT[2], motif=MOTIF_AUCUNE_OPERATION,
                 premier_controle_bloquant="observations_independantes")
    if etat.get("grille"):
        # LE GARDE-FOU DE LA GRILLE A REFUSÉ (`_refus_de_la_grille`, lot M1FUS8) : quel que soit le rendu de la grille sur
        # des entrées sans regard, le verdict est NON TRANCHÉE avec le motif du contrat (mot PROVISOIRE)
        r.update(verdict=C.MOTS_DU_VERDICT[2], motif=C.MOTIF_DU_REFUS_DE_LA_GRILLE, premier_controle_bloquant="grille")
    # A-1394 (décision de Jean-Luc du Ven 11-12-2026 à 12h20) : le verdict de l'examen final porte, comme celui du
    # réglage, la ligne de la garde M (avec « <société> écartée (A-410) » d'A-1383 quand la composition en écarte une) et
    # la ligne du test « en supposant le pire » ; un test du pire qui n'a pas pu tourner rend NON TRANCHÉE (R-734)
    jeu = etat.get("jeu") or {}
    r["lignes_de_la_composition"] = [x for x in (jeu.get("ligne_m", ""), jeu.get("ligne_du_pire", "")) if x]
    # LA FIN DES ANNÉES D'EXAMEN DITE DANS LE VERDICT : le recul de la fin des achats (défaut B1 du superviseur R-759
    # du 18-12-2026 à 17h03 ; décision de Jean-Luc du 18-12-2026 à 16h30) et le nombre de positions vendues à la
    # clôture de la dernière séance d'examen (décision de Jean-Luc du 18-12-2026 à 19h07 : « l'écrire dans le verdict »)
    r["lignes_de_la_fin_de_l_examen"] = lignes_de_la_fin_de_l_examen(jeu)
    # DÉCISION DU CHAT du 11-12-2026 à 13h55, À CONFIRMER PAR JEAN-LUC (règle la plus stricte) : seul un verdict
    # VALIDÉ devient NON TRANCHÉE quand le test n'a pas tourné ; une stratégie RÉFUTÉE sur ses vraies opérations le reste
    # (le pire ne peut que dégrader, il ne la sauverait pas), une NON TRANCHÉE garde son motif
    if jeu.get("echec_du_pire") and r.get("verdict") == C.MOTS_DU_VERDICT[0]:
        r.update(verdict=C.MOTS_DU_VERDICT[2], motif=MOTIF_PIRE_NON_FAIT, premier_controle_bloquant="pire")
    # CE QUE LE VERDICT AFFICHE, SANS DÉCIDER (lot A, 03-12-2026 ; R-505 v2 ; A-1214) : APRÈS le verdict, sur une COPIE
    # (`afficher_le_verdict` ne touche ni le rendu ni les mesures). À FUSIONNER APRÈS LE LOT J (même fichier).
    r["affichages"] = AV.afficher_le_verdict(r, AV.mesures_de_la_porte(etat, entrees))
    r["lu"] = etat["lu"]
    return r


def regle_lue_au_registre(racine):
    """Rend le nom de la règle du juge LU au REGISTRE (« R-505 (RÉÉCRITE le 04-11-2026 …) »), ou None.
    ① RÔLE — Le champ `regle` du verdict (CONTRATS.VERDICT : « le nom de la règle, LU AU REGISTRE », DÉL-D24).
    ② CONTEXTE D'APPEL — `donnees_du_verdict`.
    ③ ENTRÉE — `racine` : la racine.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : « R-505 (<la parenthèse d'en-tête de la ligne **R-505** jusqu'au premier « — »>) », ou None
      (REGISTRE absent ou ligne introuvable).
    [rend: 1]
    ⑥ TRAITEMENT — la première ligne « - **R-505** ( » du REGISTRE.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — un verdict nomme sa règle (R-505 ⑫, R-743 ①).
    ⑨ CE QUI CLOCHE — La loi v2 n'est pas
      encore au REGISTRE (en attente d'I1) : le nom lu est celui de la ligne R-505 en vigueur au REGISTRE, pas « v2 ».
    ⑩ EFFET — Lit un fichier.
    ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    import re
    try:
        texte = open(os.path.join(racine, REGISTRE_DES_REGLES), encoding="utf-8").read()
    except OSError:
        return None
    m = re.search(r"^- \*\*R-505\*\* \(([^—)]*)", texte, re.M)
    return "R-505 (%s)" % m.group(1).strip() if m else None


def _inscrire_le_verdict(racine, etat, rendu):
    """Écrit le verdict d'un jugement dans un fichier, sur la branche des regards, et rend le rendu qui le nomme.

    ① RÔLE — Brancher la ligne VERDICT-FICHIER de la grille R-505 v2 (« le verdict s'écrit dans un fichier : date,
      « R-505 v2 du <date> », k, seuil, empreinte du code du juge, premier contrôle bloquant ») : composer l'objet
      VERDICT (`donnees_du_verdict`) et le pousser (`TENIR_LE_REGISTRE_DES_ESSAIS.inscrire_un_verdict`).
    ② CONTEXTE D'APPEL — `_juger_une_fiche_dans_la_fenetre`, une fois, après l'inscription du résultat du regard ;
      `juger_un_envoi`, une fois par version, après l'inscription du résultat de l'envoi. Jamais sur une sortie
      anticipée : sans regard, aucun verdict n'est rendu (R-505 ③).
    ③ ENTRÉE — `racine` · `etat` : l'état du jugement de cette fiche (`fiche`, `decl`) · `rendu` : le rendu de
      `_rendre` (avec `lu`).
    ④ CONDITIONS D'ENTRÉE — le regard a été préenregistré et son résultat inscrit (`rendu["lu"]["regard"]`).
    ⑤ SORTIE — UNE valeur : `rendu`, dont `lu["verdict_inscrit"]` porte le nom du fichier écrit (16 caractères).
      [rend: 1]
    ⑥ TRAITEMENT — `donnees_du_verdict` puis `inscrire_un_verdict` ; le nom est rangé dans `rendu["lu"]`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ligne VERDICT-FICHIER : lieu tranché au lot R3A (branche des regards, ajout seul ; DÉLÉGUÉ — À
      REVOIR PAR JEAN-LUC, A-1160 ③), écrivain et composition écrits et éprouvés à la réunion 3 (U5) ; seul l'appel
      manquait (A-1341, feu vert de Jean-Luc du 05-12-2026 à 18h08). R-708 : on appelle ce qui existe, rien n'est
      recopié.
    ⑨ CE QUI CLOCHE — ① Un verdict hors contrat ou déjà écrit lève (ValueError, FileExistsError) APRÈS l'inscription
      du résultat : le regard reste inscrit avec son résultat, le verdict manque, et l'appelant le voit (l'exception
      remonte, R-734). ② Deux verdicts identiques à l'octet auraient le même nom : la date à la seconde et la fiche
      les distinguent.
    ⑩ EFFET — Pousse une entrée `verdicts/<nom>.json` sur la branche des regards du dépôt distant.
    ⑪ TERMINAISON — Rend la main ; lève ce que lèvent les deux appelés ; git peut ne pas revenir.
      [sort: non]
    """
    verdict = donnees_du_verdict(racine, etat, rendu)
    rendu.setdefault("lu", {})["verdict_inscrit"] = TR.inscrire_un_verdict(racine, verdict)
    return rendu


def donnees_du_verdict(racine, etat, rendu, maintenant=None):
    """Lit ce que le verdict porte en plus du rendu, puis le fait composer (`AFFICHER_LE_VERDICT.composer_le_verdict`).

    ① RÔLE — Réunion 3, VERDICT-FICHIER (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : l'objet VERDICT d'un jugement, prêt pour
      `TENIR_LE_REGISTRE_DES_ESSAIS.inscrire_un_verdict`.
    ② CONTEXTE D'APPEL — `_inscrire_le_verdict`, après `_rendre` (branché le 05-12-2026, A-1341) ;
      l'épreuve de la réunion 3 (U5).
    ③ ENTRÉE — `racine` · `etat` : l'état du jugement (`fiche`, `decl` quand la déclaration a été lue) · `rendu` : le
      rendu de `_rendre` (avec `lu`) · `maintenant` : l'instant du verdict, ISO avec décalage (défaut : l'heure de
      Paris).
    ④ CONDITIONS D'ENTRÉE — `rendu["lu"]` porte `fiche_id`, `cas_declare`, `k`, `regard`.
    ⑤ SORTIE — UNE valeur : le verdict (CONTRATS.VERDICT).
      [rend: 1]
    ⑥ TRAITEMENT — regle (`regle_lue_au_registre`) · declaration = {date_declaration, empreinte : les 16 premiers
      caractères du sha256 de la ligne lue, JSON trié} ou None · k = `lu["k"]["k"]` (A-1082) · empreinte_code_juge =
      `DECLARER_UNE_STRATEGIE.empreintes_du_code` (la seule définition, A-1198) · preenregistrement = `lu["regard"]` ;
      puis `composer_le_verdict`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-505 ⑫ ; la lecture ici, la composition pure là-bas (épreuvable sans fichier).
    ⑨ CE QUI CLOCHE — ① Une empreinte du code illisible (module de signal absent) laisse `empreinte_code_juge` null.
      ② Un verdict hors contrat n'est pas refusé ici : `inscrire_un_verdict` le refuse.
    ⑩ EFFET — Lit le REGISTRE et les programmes du juge.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import hashlib
    import json
    lu = rendu.get("lu") or {}
    decl = etat.get("decl")
    declaration = None
    if isinstance(decl, dict):
        declaration = {"date_declaration": decl.get("date_declaration"),
                       "empreinte": hashlib.sha256(json.dumps(decl, sort_keys=True, ensure_ascii=False)
                                                   .encode("utf-8")).hexdigest()[:16]}
    k_detail = lu.get("k") if isinstance(lu.get("k"), dict) else {}
    try:
        emp = D.empreintes_du_code(racine, JS.declaration_du_signal(etat.get("fiche") or {})[0])[0]
    except Exception:  # noqa: BLE001 — ⑨ ① : dit par un null, jamais inventé
        emp = None
    quand = maintenant or datetime.now(PARIS).isoformat(timespec="seconds")
    return AV.composer_le_verdict(rendu, {
        "regle": regle_lue_au_registre(racine), "date_verdict": quand, "fiche_id": lu.get("fiche_id"),
        "cas": lu.get("cas_declare"), "declaration": declaration, "k": k_detail.get("k"),
        "empreinte_code_juge": emp, "preenregistrement": lu.get("regard")})


def _sharpe_degonfle(racine, fiche, ops, envoi=None):
    """Mesure le Sharpe dégonflé PAR GROUPES d'une version d'un envoi (contrôle 1 de l'étape 5 de R-505 v2).

    ① RÔLE — Donner à la grille la mesure `sharpe_degonfle` du contrat (DETAILS_DES_CONTROLES), déclarée dans
      `CONTRATS_DES_FICHIERS.MESUREURS_DU_JUGE`, par le calcul CONFIRMÉ sur le banc B2 (A-1156) : N = le nombre de
      groupes ONC des versions jouées (A-1152, A-1239) ; V = 1/(T − 1), T = séances des 30 % de la version, la variance
      du Sharpe sous le pur hasard (A-1385, Jean-Luc 10-12-2026 à 20h32 : elle remplace la variance des Sharpe de
      groupe, qui n'existait pas avec moins de deux groupes envoyés et rendait le contrôle INCONNU).
    ② CONTEXTE D'APPEL — `juger_un_envoi`, une fois par version, avec `envoi` ; `_apres_le_regard` (une fiche seule,
      ou chaque version avant que l'envoi ne la reprenne), sans `envoi`.
    ③ ENTRÉE — `racine` (non lue) · `fiche` : la version jugée (clé `id`) · `ops` (non lues : les rendements viennent
      de l'envoi) · `envoi` : None, ou le rendu de `_donnees_du_sharpe_de_l_envoi` {versions, rendements_30, groupes,
      raison}.
    ④ CONDITIONS D'ENTRÉE — Celles de `MODULE_JUGEMENT.mesurer_le_sharpe_degonfle_par_groupes`.
    ⑤ SORTIE — DEUX valeurs : la mesure (le rendu de `mesurer_le_sharpe_degonfle_par_groupes`, plus `groupes`,
      `unite`, et — lot ONC-REPLI — `methode_du_nombre_d_essais` et `raison_de_la_methode` de l'envoi), ou None ; et
      la raison (vide si mesurée).
      [rend: 2]
    ⑥ TRAITEMENT — ① sans envoi → None (« se mesure sur un envoi entier ») · ② l'envoi porte une raison (groupes non
      formés : séries manquantes ou fausses ; courbe impossible) → None et cette raison · ③ la version absente des
      rendements de l'envoi → None · ④ `mesurer_le_sharpe_degonfle_par_groupes(rendements de la version, [[rendements
      de chaque version du groupe] pour chaque groupe], versions_envoyees = nombre de versions de l'envoi)`.
    ⑦ UNITÉ — Rendements : fraction du capital ENGAGÉ par séance (`MODULE_COURBE_DU_COMPTE.courbe_du_compte`, comme le
      banc) ; probabilité : fraction entre 0 et 1.
    ⑧ POURQUOI — Décision du Chat par délégation (A-1160, A-1184), 03-12-2026 à 09h50, l'option 1 : la porte juge EN UN
      SEUL APPEL toutes les versions d'un envoi, parce que R-505 v2 le dit (étape 4 : « partent au juge TOUTES les
      versions bonnes sur les 70 % » ; étape 5 : « LE JUGE, UNE SEULE FOIS, SUR LES 30 % » ; A-1199 : une déclaration
      par version). Le banc B2 (`BANC_DES_STRATEGIES_SIMULEES`, `pv["r30"]`, groupes ONC sur les gains des 70 %) a
      fondé A-1156 : même calcul, même unité, une seule implémentation (R-708). V = 1/(T − 1) : DÉCISION DE JEAN-LUC du
      10-12-2026 à 20h32 (A-1385, « 1 et documente absolument en autoportant ») — mesurée sur les 1 à 3 groupes
      envoyés, la variance des Sharpe de groupe n'existait pas avec moins de deux groupes définis (contrôle INCONNU,
      stratégie NON TRANCHÉE) ; la valeur théorique du pur hasard (Lo 2002) la remplace (détail au ⑧ de
      `MODULE_SHARPE_DEGONFLE.variance_des_sharpe_du_hasard`). Le calcul refuse, avec une raison qui nomme les
      longueurs, des séries qui n'ont pas la longueur de la série jugée (point du superviseur R-759 d'A-1385).
    ⑨ CE QUI CLOCHE — ① DEPUIS A-1239 (lot R3B) : une version jouée sans aucune opération entre comme série PLATE ;
      `grouper_les_versions_semblables` range une série plate SEULE dans son groupe (aucune corrélation) : CHAQUE
      version sans opération ajoute UN groupe à N (côté sévère ; question au superviseur : les réunir en un groupe ?).
      Une version jouée mais non envoyée n'a pas de série des 30 % : elle compte dans N et dans les versions couvertes
      (V ne dépend d'aucune série de groupe depuis A-1385). ② Les groupes se forment sur les gains en EUROS des
      70 % (le fichier des séries), comme le banc (`g70`) : la corrélation ne dépend pas de l'échelle.
    ⑩ EFFET — Aucun (charge MODULE_SHARPE_DEGONFLE au premier appel).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if envoi is None:
        return None, ("le Sharpe dégonflé se mesure sur un ENVOI entier (`juger_un_envoi`, décision du Chat du "
                      "03-12-2026 à 09h50) : une fiche jugée seule ne le mesure pas")
    if envoi.get("raison"):
        return None, envoi["raison"]
    r30 = envoi["rendements_30"]
    if fiche.get("id") not in r30:
        return None, "version %s absente des rendements des 30 %% de l'envoi" % fiche.get("id")
    # A-1239 (lot R3B) : les groupes couvrent TOUTES les versions jouées ; seules les versions envoyées ont une série des
    # 30 % ; les autres comptent dans leur groupe (N, versions couvertes), sans série, donc hors du Sharpe du groupe,
    # rendu pour information. V n'en dépend pas : depuis A-1385 (Jean-Luc, 10-12-2026 à 20h32), V = 1/(T − 1), T = les
    # séances des 30 % de la version jugée, et chaque série reçue doit avoir cette longueur (refus nommé sinon).
    jouees = envoi.get("jouees") or envoi["versions"]
    m, r = J.mesurer_le_sharpe_degonfle_par_groupes(
        r30[fiche["id"]], [[r30[x] for x in g if x in r30] for g in envoi["groupes"]],
        versions_envoyees=len(jouees), membres_sans_serie=[sum(1 for x in g if x not in r30) for g in envoi["groupes"]])
    if m is None:
        return None, r
    m.update(groupes=envoi["groupes"], unite="rendement ÷ capital engagé, par séance des 30 %",
             versions_jouees=len(jouees), versions_jugees_sur_les_30=len(envoi["versions"]),
             versions_sans_operation_comptees_plates=envoi.get("plates"),
             # lot ONC-REPLI : la méthode de N, gardée au détail du contrôle (contrat CHAMPS_FACULTATIFS_DES_CONTROLES)
             methode_du_nombre_d_essais=envoi["methode_du_nombre_d_essais"],
             raison_de_la_methode=envoi["raison_de_la_methode"])
    return m, ""


def _donnees_du_sharpe_de_l_envoi(racine, versions, etats, chemin_des_series):
    """Rend, une fois pour tout l'envoi, les rendements des 30 % de chaque version et les groupes ONC des 70 %.

    ① RÔLE — Préparer ce que le Sharpe dégonflé par groupes prend de TOUTES les versions envoyées (A-1156, banc B2).
    ② CONTEXTE D'APPEL — `juger_un_envoi`, une fois, après le jeu de toutes les versions sous le reçu d'envoi.
    ③ ENTRÉE — `racine` · `versions` : les identifiants canoniques de l'envoi · `etats` : {version : état du jugement,
      clés `jeu` (le jeu des 30 %, opérations toutes comptées) et `seances_d_examen`, `fiche`} · `chemin_des_series` :
      le relevé des morceaux de séries des 70 % (une copie de J1PREP ; toutes sont égales, vérifié avant le regard ;
      A-1294).
    ④ CONDITIONS D'ENTRÉE — numpy (ONC).
    ⑤ SORTIE — UNE valeur : {versions, jouees, plates, rendements_30 : {version : liste}, groupes : liste de listes
      (sur les versions JOUÉES), methode_du_nombre_d_essais : « ONC_ECLATE » ou « REPLI_BONFERRONI » (lot ONC-ECLATE,
      09-12-2026 : plus jamais « ONC » seul au juge), raison_de_la_methode : texte non vide, raison : ""}, ou {versions, raison : la phrase} quand une donnée
      manque.
      [rend: 1]
    ⑥ TRAITEMENT — ① pour chaque version : son jeu existe ; clôtures {valeur : {date : clôture}} tirées de ses cours ;
      `MODULE_COURBE_DU_COMPTE.courbe_du_compte(opérations, séances d'examen, clôtures)` → `rendements` · ② les séries
      des 70 % par `lire_les_series_d_un_envoi` (A-1294) AVEC la frontière de la première version ; DEPUIS A-1239 (lot R3B) :
      la liste de TOUTES les versions jouées (`_versions_jouees_de_l_envoi`), chaque version de l'envoi doit y être,
      et la complétion par des séries plates (`series_de_toutes_les_versions_jouees`) ; alignement sur l'union des
      dates (`aligner_sur_le_calendrier`) · ③ groupes par `regrouper_en_disant_la_methode(versions JOUÉES, gains,
      None)` (plafond ONC_PLAFOND_DES_GROUPES, lu là ; lot ONC-REPLI : un échec d'ONC ou un N au plafond − 1 rend le
      repli Bonferroni, jamais une erreur ; lot ONC-ECLATE : sinon les groupes d'ONC éclatés par les liens
      significatifs, Spearman et chevauchement des jours actifs et Kendall exact sur les jours communs, ou série
      entière identique, mêmes jours de trade et mêmes gains au centime — lot ONC-KENDALL, A-1368, A-1369 et A-1373) ; la méthode et sa raison sont rendues avec les groupes ; une ValueError
      (données des séries fausses) devient la raison.
    ⑦ UNITÉ — Rendements : fraction du capital engagé par séance ; gains des 70 % : euros.
    ⑧ POURQUOI — Les groupes se forment UNE fois par envoi (ONC coûte jusqu'à 224 s à 2 695 versions, mesuré au lot
      ONC). A-1173 rendait le contrôle 1 INCONNU au-delà du plafond ; depuis le lot ONC-REPLI (09-12-2026, délégation
      de Jean-Luc du 06-12-2026, avis d'expert du 09-12-2026) le regroupement ne refuse plus : il passe au repli
      Bonferroni (N = nombre de versions), et le dit.
    ⑨ CE QUI CLOCHE — ① Une opération qui déborderait des séances d'examen (vente après leur fin) fait refuser la
      courbe (ValueError) : la mesure est alors INCONNUE pour tout l'envoi. ② Les clôtures sont celles des cours lus par
      le jeu de la version (le fichier maître), comme le jeu lui-même.
    ⑩ EFFET — Lit le relevé et les morceaux des séries.
    ⑪ TERMINAISON — Rend la main ; ONC est borné (voir `grouper_les_versions_semblables`).
      [sort: non]
    """
    import MODULE_COURBE_DU_COMPTE as CC
    r30 = {}
    for v in versions:
        jeu = etats[v].get("jeu")
        if jeu is None:
            return {"versions": versions, "raison": "la version %s n'a pas été jouée sur les 30 %% : %s"
                    % (v, etats[v]["raisons"].get("jeu", "?"))}
        clotures = {val: {b["date"]: b["close"] for b in serie} for val, serie in jeu["cours"].items()}
        try:
            r30[v] = list(CC.courbe_du_compte(jeu["ops"], etats[v]["seances_d_examen"], clotures)["rendements"])
        except ValueError as e:
            return {"versions": versions, "raison": "courbe du compte des 30 %% de %s impossible : %s" % (v, e)}
    trente = JS.frontiere_au_calendrier(etats[versions[0]]["fiche"], racine)
    if not trente:
        return {"versions": versions, "raison": "frontière 70/30 illisible : les groupes des 70 % ne se forment pas"}
    par_version, r = KR.lire_les_series_d_un_envoi(racine, chemin_des_series, frontiere=trente[0])
    if par_version is None:
        return {"versions": versions, "raison": "séries des 70 %% : %s" % r}
    # A-1239 (Jean-Luc, 03-12-2026 à 21h15, « 1 » ; lot R3B) : LES GROUPES ET N SUR TOUTES LES VERSIONS JOUÉES par la
    # moulinette, sur les 70 %, celles sans opération comme une série PLATE — la MÊME liste et la MÊME complétion que la
    # PBO (`_versions_jouees_de_l_envoi`, `series_de_toutes_les_versions_jouees`, lot M2 ; R-708, aucune seconde liste).
    jouees, r_j = _versions_jouees_de_l_envoi(racine, etats[versions[0]]["fiche"])
    if jouees is None:
        return {"versions": versions, "raison": "versions jouées par la moulinette illisibles (A-1239 : N compte "
                "toutes les versions jouées) : %s" % r_j}
    hors = [v for v in versions if v not in set(jouees)]
    if hors:
        return {"versions": versions, "raison": "version(s) de l'envoi absente(s) des versions jouées : %s" % hors}
    par_version, plates, r_c = series_de_toutes_les_versions_jouees(par_version, jouees)
    if par_version is None:
        return {"versions": versions, "raison": "séries des 70 %% : %s" % r_c}
    cal = sorted({d for v in jouees for d in par_version[v]})
    gains = {v: KR.aligner_sur_le_calendrier(par_version[v], cal) for v in jouees}
    try:
        # lots ONC-REPLI et ONC-ECLATE (09-12-2026) : la MÉTHODE de N (ONC éclaté ou repli Bonferroni) et sa raison voyagent avec les groupes
        groupes, methode, r_methode = KR.regrouper_en_disant_la_methode(list(jouees), gains, None)
    except ValueError as e:
        return {"versions": versions, "raison": "groupes des versions non formés (données des séries : le contrôle 1 "
                "est INCONNU) : %s" % e}
    return {"versions": versions, "jouees": list(jouees), "plates": plates, "rendements_30": r30, "groupes": groupes,
            "methode_du_nombre_d_essais": methode, "raison_de_la_methode": r_methode, "raison": ""}


def _refus_de_l_envoi(racine, marque, versions, etats):
    """Dit, AVANT tout regard, si l'envoi est mal formé ; rend la raison, vide s'il peut être jugé.

    ① RÔLE — Les conditions propres à un ENVOI (et non à une version) : une marque, toutes ses versions, leurs séries.
    ② CONTEXTE D'APPEL — `juger_un_envoi`, une fois, après `_avant_le_regard` de chaque version, avant le reçu.
    ③ ENTRÉE — `racine` · `marque` : (mère, essai) · `versions` : les identifiants canoniques reçus · `etats` :
      {version : état du jugement, avec `fiche` et `decl`}.
    ④ CONDITIONS D'ENTRÉE — Chaque version a passé `_avant_le_regard`.
    ⑤ SORTIE — DEUX valeurs : la raison du refus (vide si l'envoi peut être jugé) ; {version : [chemin relatif des
      séries, empreinte des octets (16 hex)]} (vide en cas de refus).
      [rend: 2]
    ⑥ TRAITEMENT — ① chaque version porte la marque (`VERIFIER_LA_CHAINE.marque_de`) égale à la marque reçue (mots
      ramenés par `norme`) · ② les versions reçues sont EXACTEMENT les fiches du registre qui portent cette marque
      (une marque mal formée ailleurs → refus) · ③ les années d'examen et la date de déclaration sont les mêmes pour
      toutes · ④ le fichier des séries de chaque version existe (posé par J1PREP), et toutes les copies ont les mêmes
      octets · ④bis (A-1294, 05-12-2026) ce fichier est un relevé des morceaux conforme, et ses morceaux sont ceux de
      la chaîne de la marque, tous, tels que son journal les témoigne (`_morceaux_de_l_envoi`) · ⑤ (lot M1FUS6, B3) chaque copie est, à l'octet, celle que le commit J1PREP a posée avec la déclaration
      de la version (`_series_fixees_au_commit_j1prep`) · ⑥ (lot M1FUS7, E-T8) chaque version portait la marque reçue
      au registre FIGÉ de son commit J1PREP (`_marque_au_commit_j1prep`), et les fiches marquées ainsi à ce(s)
      commit(s) sont EXACTEMENT les versions reçues · ⑦ (lot M1FUS7, E-T9) les déclarations de chaque version et de sa
      mère sont, à l'octet, celles du commit J1PREP (`_declarations_retouchees`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-505 v2, étape 4 : « partent au juge TOUTES les versions bonnes sur les 70 % » — un envoi partiel
      laisserait des versions à juger plus tard, sous un autre regard ; étape 5 : un seul regard. Les séries pinées au
      reçu servent à refaire le jugement (contrat, champ `octets`).
      ⑥ et ⑦ : attaques T8 (démarquage au disque, puis envoi [0001] : regard_unique PASSE) et T9 (déclarations
      retouchées après J1PREP : « Validée ») du superviseur R-759, mesurées sur aba082222.
    ⑨ CE QUI CLOCHE — ① Le registre entier est lu : une marque mal formée sur une autre fiche bloque l'envoi (côté
      strict). ② « Toutes les versions de la marque » suppose que J1PREP ne marque que les versions envoyées (c'est le
      cas : il marque les versions retenues par le tri ③). ③ ② (disque) et ⑥ (figé) se doublent pour une marque
      inchangée : ② garde le motif historique de l'envoi partiel (sabotage S18), ⑥ couvre le démarquage.
      ④ Environ cinq appels git de plus par version (⑥, ⑦).
    ⑩ EFFET — Lit le registre des stratégies et les fichiers des séries ; lance git en lecture (⑤, ⑥, ⑦) ; écrit puis
      efface des copies temporaires (⑥, ⑦).
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir (⑤, ⑥, ⑦).
      [sort: non]
    """
    import hashlib
    cible = (VC.norme(marque[0]), VC.norme(marque[1]))
    for v in versions:
        try:
            m = VC.marque_de(etats[v]["fiche"])
        except VC.Impossible as e:
            return "marque illisible sur %s : %s" % (v, e), {}
        if m is None or (VC.norme(m[0]), VC.norme(m[1])) != cible:
            return "la version %s ne porte pas la marque de l'envoi %s %s (elle porte %r)" % (v, cible[0], cible[1], m), {}
    marquees = []
    for fid, f in C.lire_les_fiches(racine).items():
        try:
            m = VC.marque_de(f)
        except VC.Impossible as e:
            return "registre des stratégies : marque illisible : %s" % e, {}
        if m is not None and (VC.norme(m[0]), VC.norme(m[1])) == cible:
            marquees.append(fid)
    if sorted(marquees) != sorted(versions):
        return ("l'envoi ne porte pas TOUTES les versions de la marque %s %s (R-505 v2, étape 4) : reçues %s, "
                "marquées au registre %s" % (cible[0], cible[1], sorted(versions), sorted(marquees))), {}
    for cle in ("annees_d_examen", "date_declaration"):
        vus = {etats[v]["decl"].get(cle) for v in versions}
        if len(vus) != 1:
            return "les versions de l'envoi n'ont pas les mêmes %s : %s" % (cle, sorted(map(str, vus))), {}
    series, empreintes = {}, set()
    for v in versions:
        rel = C.SERIES_DES_VERSIONS_ENVOYEES.format(fiche_id=v)
        try:
            with open(os.path.join(racine, rel), "rb") as f:
                e = hashlib.sha256(f.read()).hexdigest()[:16]
        except OSError as ex:
            return "séries de la version %s non posées (J1PREP) : %s" % (v, ex), {}
        series[v] = [rel, e]
        empreintes.add(e)
    if len(empreintes) != 1:
        return "les séries posées pour les versions de l'envoi diffèrent : %s" % series, {}
    # ④bis LES MORCEAUX SONT CEUX DE LA CHAÎNE DE LA MARQUE, ET TOUS (A-1294 ; superviseur R-759 du 05-12-2026, §1
    # point 6) : le relevé (le même pour toutes, vérifié ci-dessus) nomme la chaîne de cette marque, n morceaux = les n
    # tranches témoignées au journal, chacun les séries de sa tranche — AVANT le reçu
    r_m = _morceaux_de_l_envoi(racine, marque, series[versions[0]][0])
    if r_m:
        return r_m, {}
    # ⑤ LES SÉRIES SONT CELLES DU COMMIT J1PREP (lot M1FUS6, bloquant B3 du superviseur R-759, attaque A4)
    for v in versions:
        r_s = _series_fixees_au_commit_j1prep(racine, v, series[v][0], series[v][1])
        if r_s:
            return r_s, {}
    # ⑥ LA MARQUE ET L'UNITÉ SE LISENT AU REGISTRE FIGÉ DU COMMIT J1PREP (lot M1FUS7, E-T8, attaque T8) : chaque
    # version la porte à J1PREP, et les fiches marquées à J1PREP sont EXACTEMENT les versions reçues — une version
    # démarquée au disque après J1PREP ne sort ni de l'envoi ni de la marque
    poses, marquees_figees = {}, set()
    for v in versions:
        pose, m_fig, r_fig = _marque_au_commit_j1prep(racine, v)
        if r_fig or not pose:
            return "marque figée de %s illisible au commit J1PREP (E-T8) : %s" % (v, r_fig or "aucun commit J1PREP"), {}
        if m_fig is None or (VC.norme(m_fig[0]), VC.norme(m_fig[1])) != cible:
            return ("la version %s ne portait pas la marque de l'envoi %s %s au commit J1PREP %s (elle portait %r)"
                    % (v, cible[0], cible[1], pose[:12], m_fig)), {}
        poses[v] = pose
    for pose in sorted(set(poses.values())):
        figees, _decls, r_fig = TR.registre_et_declarations_au_commit(racine, pose)
        if figees is None:
            return "registre figé illisible au commit J1PREP %s : %s" % (pose[:12], r_fig), {}
        for fid, f in figees.items():
            try:
                m = VC.marque_de(f)
            except VC.Impossible as e:
                return "registre figé au commit J1PREP %s : marque illisible : %s" % (pose[:12], e), {}
            if m is not None and (VC.norme(m[0]), VC.norme(m[1])) == cible:
                marquees_figees.add(fid)
    if sorted(marquees_figees) != sorted(versions):
        return ("l'envoi ne porte pas TOUTES les versions marquées %s %s au commit J1PREP (E-T8 : une marque retirée "
                "au registre après J1PREP ne retire pas la version) : reçues %s, marquées à J1PREP %s"
                % (cible[0], cible[1], sorted(versions), sorted(marquees_figees))), {}
    # ⑦ LES DÉCLARATIONS LUES SONT CELLES DU COMMIT J1PREP, À L'OCTET (lot M1FUS7, E-T9, attaque T9) : versions et mère
    mere, r_mere = C.identite_de_la_fiche(racine, marque[0])
    if mere is None:
        return "mère de l'envoi inconnue du registre des stratégies : %s" % r_mere, {}
    for v in versions:
        r_d = _declarations_retouchees(racine, poses[v], [(v, etats[v]["decl"]), (mere, None)])
        if r_d:
            return r_d, {}
    return "", series


def _morceaux_de_l_envoi(racine, marque, rel):
    """Dit si le relevé des morceaux d'un envoi nomme la chaîne de la marque et TOUS ses morceaux ; rend la raison, vide si oui.

    ① RÔLE — Le ④bis de `_refus_de_l_envoi` (A-1294 ; superviseur R-759 du 05-12-2026, §1 point 6, « même chaîne, et
      n ancré au journal : à la porte ») : la seule place qui connaît la marque, avant le reçu.
    ② CONTEXTE D'APPEL — `_refus_de_l_envoi`, une fois, après la confrontation des relevés entre eux (④).
    ③ ENTRÉE — `racine` · `marque` : (mère, essai), tels que reçus par `juger_un_envoi` (exemple : (« IND-001-RETEST »,
      « E01 »)) · `rel` : le chemin relatif du relevé d'une version de l'envoi (tous sont égaux, vérifié au ④).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la raison du refus, ou "".
      [rend: 1]
    ⑥ TRAITEMENT — ① le relevé par `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.lire_le_releve_des_morceaux` (structure, rien
      d'autre, tailles) · ② `chaine` = le dossier de la chaîne de la marque (`VERIFIER_LA_CHAINE.dossier`), relatif à
      la racine · ③ n = le nombre de tranches témoignées au journal de cette chaîne, aux rangs 0 … n − 1
      (`morceaux_temoignes`) · ④ le `fichier` de rang k = les séries de la tranche témoignée k.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Piège P-C : un relevé réécrit avec un morceau de moins, cohérent avec lui-même, passerait le lecteur ;
      ses versions compteraient comme séries PLATES (PBO et N du Sharpe dégonflé faux, sans alerte). Le journal de la
      chaîne, posé au même commit J1PREP, dit combien il y en a.
    ⑨ CE QUI CLOCHE — Ne lit pas les octets des morceaux : les empreintes sont vérifiées à chaque lecture des séries
      (`lire_les_series_d_un_envoi`), après le reçu.
    ⑩ EFFET — Lit le relevé et le journal de la chaîne ; liste le dossier de la chaîne.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    releve, r = KR.lire_le_releve_des_morceaux(racine, os.path.join(racine, rel))
    if releve is None:
        return "relevé des morceaux de l'envoi refusé (%s) : %s" % (rel, r.replace(os.path.join(racine, rel), rel))
    ch = VC.dossier(racine, *marque)
    attendue = os.path.relpath(ch, racine).replace(os.sep, "/")
    if releve["chaine"] != attendue:
        return "le relevé des morceaux nomme la chaîne %s, celle de la marque de l'envoi est %s" % (releve["chaine"],
                                                                                                  attendue)
    temoignes, r_t = KR.morceaux_temoignes(ch)
    if temoignes is None:
        return "morceaux de la chaîne %s illisibles au journal : %s" % (attendue, r_t)
    if releve["n"] != len(temoignes):
        return ("le relevé annonce %d morceaux, le journal de la chaîne %s témoigne %d tranches (piège P-C : un morceau "
                "absent compterait ses versions comme plates)" % (releve["n"], attendue, len(temoignes)))
    for (k, f, _o, _h), (k_t, f_t) in zip(releve["morceaux"], temoignes):
        if (k, f) != (k_t, f_t):
            return "morceau %d du relevé : %s, la tranche %d témoignée a ses séries en %s" % (k, f, k_t, f_t)
    return ""


def _declarations_retouchees(racine, pose, fiches):
    """Dit si une déclaration lue par la porte n'est pas, À L'OCTET, celle que le commit J1PREP a posée ; vide sinon.

    ① RÔLE — Fixer les déclarations d'un envoi (versions ET mère) au commit J1PREP, avant le regard (lot M1FUS7,
      exigence E-T9 du superviseur R-759 du 03-12-2026).
    ② CONTEXTE D'APPEL — `_refus_de_l_envoi`, ⑦, une fois par version (avec sa mère), après ⑤ et ⑥.
    ③ ENTRÉE — `racine` : le dépôt (HEAD = la branche principale, arbre propre : vérifié par `_avant_le_regard`) ·
      `pose` : le commit J1PREP de la version (40 hex) · `fiches` : [(identifiant canonique, déclaration lue par la
      porte ou None)] — None : la ligne que lit `DECLARER_LES_VERSIONS.ligne_de_la_version` (la dernière de la fiche,
      sans limite de date, `CONTRATS.declaration_de_la_fiche`).
    ④ CONDITIONS D'ENTRÉE — Le fichier des déclarations se lit au disque et au commit.
    ⑤ SORTIE — UNE valeur : la raison du refus, ou "".
      [rend: 1]
    ⑥ TRAITEMENT — ① au commit `pose`, les lignes du fichier des déclarations
      (`TENIR_LE_REGISTRE_DES_ESSAIS.registre_et_declarations_au_commit`) ; au disque, `CONTRATS.declarations_du_fichier`
      · ② pour chaque fiche : la suite de SES lignes, chacune écrite en CSV par
      `DECLARER_UNE_STRATEGIE.ligne_csv_de_la_declaration`, doit être la même octet pour octet au disque et au commit
      (toute ligne ajoutée, retirée ou changée après J1PREP → refus) · ③ la déclaration lue (ou la dernière ligne du
      disque) doit être, octet pour octet, la DERNIÈRE ligne de la fiche au commit.
    ⑦ UNITÉ — Des lignes, comparées en octets.
    ⑧ POURQUOI — Attaque T9 du superviseur, mesurée sur aba082222 : une ligne de déclaration ajoutée pour la mère et
      pour chaque version, même date, champ « temoins » changé, commitée après J1PREP — les deux versions sortaient
      « Validée » (bilan k : « témoins illisibles : 'retouche T9' ») : B3 vérifiait qu'une ligne EXISTAIT au commit
      J1PREP, pas que la ligne LUE était celle-là. PROPRIÉTÉ : ce que la porte lit = ce que J1PREP a posé.
    ⑨ CE QUI CLOCHE — ① Une mère redéclarée APRÈS J1PREP (geste légitime pour un essai futur) rend NON JUGEABLES les
      versions de l'essai déjà posé : le côté strict, comme la garde 5b. ② Deux lectures du fichier par version (au
      commit, au disque).
    ⑩ EFFET — Lance git en lecture ; écrit puis efface une copie temporaire ; lit le fichier des déclarations.
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir.
      [sort: non]
    """
    _figees, au_commit, raison = TR.registre_et_declarations_au_commit(racine, pose)
    if au_commit is None:
        return "déclarations illisibles au commit J1PREP %s : %s" % (pose[:12], raison)
    try:
        au_disque = C.declarations_du_fichier(racine)
    except (OSError, ValueError) as e:
        return "déclarations du disque illisibles : %s" % e
    for fid, lue in fiches:
        posees = [D.ligne_csv_de_la_declaration(l) for l in au_commit if l["fiche_id"] == fid]
        lues = [D.ligne_csv_de_la_declaration(l) for l in au_disque if l["fiche_id"] == fid]
        if not posees:
            return "aucune déclaration de %s au commit J1PREP %s" % (fid, pose[:12])
        if lues != posees:
            return ("déclarations de %s RETOUCHÉES depuis le commit J1PREP %s (%d ligne(s) au commit, %d au disque, "
                    "E-T9) : elles se fixent au commit J1PREP, avant le regard" % (fid, pose[:12], len(posees),
                                                                                    len(lues)))
        octets = D.ligne_csv_de_la_declaration(lue) if lue is not None else lues[-1]
        if octets != posees[-1]:
            return ("la déclaration de %s lue par la porte n'est pas, à l'octet, celle posée au commit J1PREP %s (E-T9)"
                    % (fid, pose[:12]))
    return ""


def juger_un_envoi(racine, marque, versions, cas):
    """Rend le verdict de R-505 de CHAQUE version d'un envoi de moulinette, sous UN SEUL regard préenregistré.

    ① RÔLE — La porte d'un ENVOI : toutes les versions d'une même marque de moulinette (mère, essai), jugées en UN
      appel, pour que le Sharpe dégonflé (contrôle 1 de l'étape 5) prenne les 30 % de toutes (A-1156, banc B2).
    ② CONTEXTE D'APPEL — L'ÉTAPE ⑤ « VERDICT » DE LA CHAÎNE (programmes/ENCHAINER_LA_MOULINETTE.py, `faire_le_verdict`,
      A-1375 du 10-12-2026) : l'EXAMEN FINAL, lancé une fois par envoi, juste après l'ENTRAÎNEMENT ⓪ à ④, dans un
      processus à part dont la racine est le dépôt où J1PREP a posé la chaîne ; la répétition générale
      (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py, E5ter et E6) et les épreuves J. Aucune
      ligne de commande (un jugement est un REGARD).
    ③ ENTRÉE — `racine` : un dépôt git complet · `marque` : (identifiant de la mère, essai), tels que la marque de
      moulinette les écrit · `versions` : les identifiants des versions envoyées · `cas` : « 1 » ou « 2 », cru
      seulement s'il est celui de la déclaration (comme `juger_une_fiche`).
    ④ CONDITIONS D'ENTRÉE — Celles de `juger_une_fiche` pour chaque version ; `versions` non vide, sans doublon (sinon
      ValueError) ; la mère au registre des stratégies.
    ⑤ SORTIE — UNE valeur : {version : le rendu de la grille avec `lu`}, une entrée par version reçue (clé : l'identifiant
      tel que reçu). Chaque `lu` porte `envoi` : {marque, versions, regard, refus}.
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ le délai le plus long de l'envoi (`JOUER_LES_VERSIONS.delai_le_plus_long` sur l'horizon de
      chaque version au registre), posé dans l'état de chaque version : la fin des achats de TOUTES recule de ce délai
      + 1 (décision de Jean-Luc du 18-12-2026 à 16h30, A-1100) · ① `_avant_le_regard` pour CHAQUE version (aucun
      regard) · ② `_refus_de_l_envoi` (marque, toutes
      les versions, séries posées et égales) · ③ UN refus, d'une version ou de l'envoi → l'ENVOI ENTIER est rendu
      sans regard : la version refusée garde son rendu, chaque autre est NON JUGEABLE au motif « envoi » (raison
      `envoi`), RIEN n'est inscrit ni joué · ④ UN préenregistrement : `fiche_id` = la mère, famille
      FAMILLE_D_UN_ENVOI, `octets` = une clé LIBELLE_D_UNE_VERSION_DE_L_ENVOI + version par version (ses séries et leur
      empreinte), hypothèse = l'empreinte des réglages de TOUTES les versions, la période et le barème · ⑤ pour chaque
      version, `_apres_le_regard` sous ce reçu (bilan, k, jeu des 30 %, mesures) · ⑥ les mesures d'un envoi
      (CONTRATS.MESURES_D_UN_ENVOI) dont le contrat nomme un auteur : `_donnees_du_sharpe_de_l_envoi` une fois, puis
      le mesureur pour chaque version avec `envoi=` · ⑦ la grille pour chaque version · ⑧ UN résultat inscrit pour le
      reçu : les clés de RESULTAT_D_UN_JUGEMENT de la version au verdict le MOINS favorable parmi les versions jugées
      (`_verdict_de_tete`, lot M1FUS6, N3 du superviseur ; avant : le plus favorable), plus `par_version`, qui fait
      foi ; une exception après le reçu — y compris au verdict de tête et aux deux inscriptions, sous le filet depuis le
      10-12-2026 — inscrit l'échec, le dit en clair (`_echec_apres_le_regard`, note LIGNE_REGARD_DEPENSE) et se relève ·
      ⑨ (10-12-2026, superviseur R-759, point 2 (c)) toute exception sortante porte une note qui dit son issue : regard
      dépensé, NOTE_REGARD_INCERTAIN (le préenregistrement est tombé), ou NOTE_AUCUN_REGARD_INSCRIT (tombée avant).
    ⑦ UNITÉ — Celles de la grille.
    ⑧ POURQUOI — Décision du Chat par délégation (A-1160, A-1184), 03-12-2026 à 09h50, l'option 1, « car R-505 v2 le
      dit déjà » : étape 4, « partent au juge TOUTES les versions bonnes sur les 70 % » ; étape 5, « LE JUGE, UNE SEULE
      FOIS, SUR LES 30 % » ; A-1199, une déclaration par version. Une version sans déclaration rend l'envoi ENTIER
      NON JUGEABLE avant le regard : juger les autres dépenserait le regard unique de l'envoi sans la version
      manquante, qui ne pourrait plus jamais être jugée avec ses sœurs (son regard serait un second regard) et le
      Sharpe dégonflé serait pris sur un envoi amputé. Le délai de l'envoi (⓪) : décision de Jean-Luc du 18-12-2026 à
      16h30 (« 1 ») ; avant, chaque version reculait de SON délai, une version « aucune » d'une seule séance, et sa
      vente tombait hors examen (mesure de l'expert du 18-12-2026 : SANOFI acheté le 2023-12-29, vendu le 2024-01-04,
      NON TRANCHÉE (DONNÉES DE CHOIX), et le Sharpe dégonflé INCONNU pour tout l'envoi).
    ⑨ CE QUI CLOCHE — ① Le résultat inscrit porte UN verdict de tête pour l'envoi (le moins favorable jugé) : k le compte
      comme UN jugement (`strategies_deja_jugees` : « un jugement = 1 quelles que soient ses versions »), le détail
      est dans `par_version`. ①bis UNE version à zéro opération sur des années couvertes reçoit « NON TRANCHÉE »,
      motif MOTIF_AUCUNE_OPERATION, et les AUTRES versions gardent leur verdict (A-1377 ②, décision de Jean-Luc du
      10-12-2026 à 17h33) ; seul un jeu qui ne rend RIEN fait tomber l'envoi (échec inscrit, dit en clair). ② Les versions sont jouées l'une après l'autre dans le même processus : le reçu est lu
      une fois (`_RECUS_VERIFIES` de la garde). ③ L'empreinte d'hypothèse de l'envoi est une empreinte de plus (celle
      des empreintes des versions) : définie ici. ④ Une version jugée seule par `juger_une_fiche` après l'envoi voit le
      reçu d'envoi comme un regard antérieur (`TENIR_LE_REGISTRE_DES_ESSAIS._regards_dans`) : refus voulu. ⑤ Une version
      « aucune » encore en position au-delà du délai le plus long de l'envoi + 1 est vendue à la clôture de la
      dernière séance d'examen, frais compris, et le verdict le dit (décision de Jean-Luc du 18-12-2026 à 19h07,
      `_preparer_le_jeu` et `positions_soldees_a_la_fin_de_l_examen`) : elle ne bloque plus le Sharpe dégonflé de
      l'envoi. ⑥ Le registre des stratégies est lu une fois de plus (⓪), avant les lectures par version.
    ⑩ EFFET — Inscrit et POUSSE deux entrées sur la branche des regards quand l'envoi est jugeable ; lance git ;
      exécute les modules de positions, de statistiques et de signal.
    ⑪ TERMINAISON — Rend la main, ou lève (ValueError, LookupError, et ce que lèvent les lecteurs du juge) ; git et le
      module de signal peuvent ne pas revenir.
      [sort: non]
    """
    try:
        with D.fenetre_des_chargements(racine) as releve:      # ce qui se charge au jugement est relevé (point ① (c))
            return _juger_un_envoi_dans_la_fenetre(racine, marque, versions, cas, releve)
    except BaseException as e:
        # L'ISSUE D'UNE EXCEPTION, DITE PAR UNE NOTE (superviseur R-759 sur 4b7de7e17, point 2 (c)) : sans note de
        # regard dépensé (`_echec_apres_le_regard`) ni de préenregistrement incertain, l'exception est tombée AVANT tout
        # préenregistrement — l'étape ⑤ de la chaîne peut alors clore sa tentative « sans regard »
        notes = getattr(e, "__notes__", None) or []
        if not any(n.startswith((LIGNE_REGARD_DEPENSE, NOTE_REGARD_INCERTAIN)) for n in notes):
            e.add_note(NOTE_AUCUN_REGARD_INSCRIT)
        raise


def _juger_un_envoi_dans_la_fenetre(racine, marque, versions, cas, releve):
    """Le corps de `juger_un_envoi`, exécuté dans la fenêtre des chargements (point ① (c) du superviseur R-759 du
    04-12-2026).
    ① RÔLE — juger un envoi, puis contre-vérifier ce qui a été chargé.
    ② CONTEXTE D'APPEL —
    `juger_un_envoi`, seule.
    ③ ENTRÉE — celles de `juger_un_envoi` (`racine`, `marque`, `versions`, `cas`), plus `releve`.
    ④ CONDITIONS D'ENTRÉE — celles de
    `juger_un_envoi`.
    ⑤ SORTIE — UNE valeur : celle de `juger_un_envoi`.
    [rend: 1]
    ⑥ TRAITEMENT — celui de
    `juger_un_envoi` ; après les grilles, chaque version est contre-vérifiée (`_contre_verifier_les_chargements`,
    modules de signal de TOUTES les versions admis).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — voir `_juger_une_fiche_dans_la_fenetre`.
    ⑨ CE QUI CLOCHE — Un refus avant le regard n'est pas contre-vérifié : rien n'a été joué.
    ⑩ EFFET — celui de
    `juger_un_envoi`.
    ⑪ TERMINAISON — celle de `juger_un_envoi`.
    [sort: non]
    """
    import hashlib
    import json
    if not versions:
        raise ValueError("envoi vide : aucune version à juger")
    canons = []
    for v in versions:
        c, r = C.identite_de_la_fiche(racine, v)
        canons.append(c if c is not None else v)
    if len(set(canons)) != len(canons):
        raise ValueError("envoi : versions en double %r" % (list(versions),))
    maintenant = _maintenant()
    etats, anticipees = {}, {}
    info = {"marque": list(marque), "versions": canons, "regard": None, "refus": ""}
    # LE DÉLAI LE PLUS LONG DE L'ENVOI (décision de Jean-Luc du 18-12-2026 à 16h30, « 1 » : la fin des achats recule de
    # « délai + 1 » séances, même règle qu'A-1100) : la moulinette prend le délai le plus long de TOUTES ses versions ;
    # la porte fait de même, par LA fonction de la moulinette (R-708). Une version absente du registre ou d'horizon
    # illisible n'y compte pas : `_avant_le_regard` la refuse ensuite (LookupError, réglages illisibles).
    import JOUER_LES_VERSIONS as JV
    _fiches = C.lire_les_fiches(racine)
    delai_de_l_envoi = JV.delai_le_plus_long(
        [JS.lire_horizon_ou_aucune((_fiches.get(v) or {}).get("horizon")) for v in canons])
    for v in canons:
        etats[v] = {"lu": {"fiche_id": v, "cas_declare": None, "declaration": None, "k": None, "regard": None,
                           "raisons": {}, "envoi": info}, "raisons": None, "table": {},
                    "delai_de_l_envoi": delai_de_l_envoi}
        etats[v]["raisons"] = etats[v]["lu"]["raisons"]
        a = _avant_le_regard(racine, v, cas, maintenant, etats[v])
        if a is not None:
            anticipees[v] = a
    refus = ""
    if anticipees:
        premiere = next(v for v in canons if v in anticipees)
        refus = "la version %s est refusée avant le regard (%s) : l'envoi entier n'est pas jugé" % (
            premiere, "; ".join("%s: %s" % kv for kv in etats[premiere]["raisons"].items())[:300])
        series = {}
    else:
        refus, series = _refus_de_l_envoi(racine, marque, canons, etats)
    mere, r_mere = C.identite_de_la_fiche(racine, marque[0])
    if not refus and mere is None:
        refus = "mère de l'envoi inconnue du registre des stratégies : %s" % r_mere
    if refus:
        info["refus"] = refus
        rendus = {}
        for v, v_recu in zip(canons, versions):
            etats[v]["raisons"]["envoi"] = refus
            rendus[v_recu] = _rendre(etats[v], anticipees.get(v) or dict(cas=None, k="INCONNU",
                                                                         declaration_manquants=["envoi"]))
        return rendus
    decl0 = etats[canons[0]]["decl"]
    reglages = sorted((v, JS.empreinte_des_reglages(etats[v]["fiche"], JS.lire_module_du_jour(racine))[0])
                      for v in canons)
    hypothese = {"empreinte_des_reglages": hashlib.sha256(("envoi " + json.dumps(reglages)).encode("utf-8")
                                                          ).hexdigest()[:16],
                 "periode": decl0["annees_d_examen"], "bareme": decl0["bareme"]}
    octets = {C.LIBELLE_D_UNE_VERSION_DE_L_ENVOI + v: series[v] for v in canons}
    try:
        nom = TR.preenregistrer(racine, mere, hypothese, famille=C.FAMILLE_D_UN_ENVOI, octets=octets, declaration=decl0)
    except BaseException as e:      # le préenregistrement a pu être poussé avant de tomber : on ne sait pas
        e.add_note(NOTE_REGARD_INCERTAIN)
        raise
    info["regard"] = nom
    try:
        for v in canons:
            etats[v]["lu"]["regard"] = nom
            _apres_le_regard(racine, v, nom, etats[v])
        fonctions, _r = _mesureurs()
        a_mesurer = [cle for cle in C.MESURES_D_UN_ENVOI if cle in fonctions]
        if a_mesurer:
            donnees = _donnees_du_sharpe_de_l_envoi(racine, canons, etats, os.path.join(racine, series[canons[0]][0]))
            for v in canons:
                entrees = etats[v]["entrees"]
                if "mesures_externes" not in entrees:
                    continue                # le jeu n'a pas eu lieu : la grille dira INCONNU
                for cle in a_mesurer:
                    m, r_m = fonctions[cle](racine, etats[v]["fiche"], entrees.get("ops"), envoi=donnees)
                    if m is None:
                        etats[v]["raisons"][cle] = r_m
                    else:
                        entrees["mesures_externes"][cle] = m
                        etats[v]["raisons"].pop(cle, None)
        rendus = {v: _rendre(etats[v], etats[v]["entrees"]) for v in canons}
        signaux = [JS.declaration_du_signal(etats[v].get("fiche") or {})[0] for v in canons]
        rendus = {v: _contre_verifier_les_chargements(racine, etats[v], releve, rendus[v], signaux) for v in canons}
        # LE RÉSULTAT DU REGARD — SOUS LE FILET depuis le 10-12-2026 (superviseur R-759 sur 4b7de7e17, point 2 (b) : le
        # verdict de tête, l'inscription du résultat et celle des verdicts étaient hors du `try` ; une exception là
        # dépensait le regard sans inscrire d'échec)
        tete = _verdict_de_tete(canons, rendus)
        resultat = {c: rendus[tete][c] for c in C.RESULTAT_D_UN_JUGEMENT}
        resultat["par_version"] = {v: {c: rendus[v][c] for c in C.RESULTAT_D_UN_JUGEMENT} for v in canons}
        TR.inscrire_le_resultat(racine, nom, resultat=resultat)
        rendus = {v: _inscrire_le_verdict(racine, etats[v], rendus[v]) for v in canons}
    except BaseException as e:
        _echec_apres_le_regard(racine, nom, e)     # inscrit ET dit en clair que le regard est dépensé sans verdict
        raise
    return {v_recu: rendus[v] for v, v_recu in zip(canons, versions)}
