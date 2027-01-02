#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ENCHAINER_LA_MOULINETTE.py — Jeu 19-11-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. UNE STRATÉGIE PASSE DEUX ÉPREUVES, TOUJOURS DANS CET ORDRE, PAR UN SEUL CHEMIN.
  L'ENTRAÎNEMENT — la moulinette (A-541), sur les 70 % les plus anciens des 20 ans : on y CHOISIT des réglages, rien
  n'y est jugé. ⓪ PREPARER propose des réglages, Jean-Luc les valide, et LES COURS DE LA CHAÎNE sont fixés (A-1076) ·
  ① DECLINER les croise en versions · ② JOUER rejoue chaque version (par tranches, puis assemblées, le tout DANS
  JOUER_LES_VERSIONS) · ③ TRIER garde les versions au-dessus du seuil (les « RETENUES AU TRI », qui ne valident rien)
  · ④ le juge de la chaîne (JUGE_DES_STRATEGIES) examine chaque version retenue — il ne rend pas le verdict de R-505.
  L'EXAMEN FINAL — ⑤ VERDICT (A-1375, décision de Jean-Luc du Jeu 10-12-2026 à 13h01 : « 1 et explication partout ou
  necessaire en autoportant total », réponse « 1 » à « Ajouter l'examen à la fin de l'entraînement (recommandé) : dès
  que la moulinette a fini, le juge est lancé automatiquement, sur les mêmes cours. Toute stratégie suit ce chemin,
  toujours le même ») : la porte du juge R-505 (programmes/JUGER_UNE_FICHE.py, `juger_un_envoi`) juge TOUTES les
  versions retenues, ensemble, sur les 30 % jamais vus, UNE SEULE FOIS (le regard unique, R-505 ③ : « ne regarder
  qu'une seule fois les années d'examen », Jean-Luc, 31-10-2026 à 19h46), avec les MÊMES COURS que l'entraînement
  (témoin « 0-cours-de-la-chaine ») ; c'est elle qui rend le VERDICT. Hors de ce chemin, la porte REFUSE, nommé,
  avant tout regard (JUGER_UNE_FICHE.REFUS_HORS_CHAINE).
  Ce programme ne fait QU'APPELER ces programmes dans l'ordre et écrire, après chaque étape réussie, son témoin au
  journal de la chaîne. La garde vit dans programmes/VERIFIER_LA_CHAINE.py, que le JUGE appelle lui-même (A-919 ;
  superviseur R-759 du 19-11-2026) ; la garde propre à ⑤ vit ici (`motifs_du_verdict`).
  POURQUOI ⑤ ICI : le 10-12-2026, aucun programme du circuit n'appelait la porte ; seules des épreuves le faisaient.
  Une stratégie traversait l'entraînement sans jamais passer l'examen (A-1375, « le trou constaté »).

USAGE
    python3 -B programmes/ENCHAINER_LA_MOULINETTE.py <racine> <STRATÉGIE> <ESSAI> <étape> [arguments]
    étapes dans l'ordre : preparer [--cours-du-maitre] · decliner · jouer <k> <N> (k = 0 … N-1) · assembler · trier ·
    juger <id_version> (une fois par version retenue) · verdict <dépôt jugé>
    verdict (A-1375) : l'EXAMEN FINAL, UNE fois par envoi ; <dépôt jugé> est le dépôt git, sur sa branche principale,
    où J1PREP (programmes/PREPARER_J1PREP.py, A-1200) a posé la chaîne, les fiches marquées, les relevés des séries et
    les déclarations des versions. Exemple : … /dev/shm/x/copie IND-001-RETEST E01 verdict /dev/shm/x/depot
    LES COURS DE LA CHAÎNE (A-1076, 27-11-2026) : fixés UNE fois, à preparer, et écrits au journal (témoin
    « 0-cours-de-la-chaine ») ; jouer, assembler et juger les reçoivent tous par « --cours= ». Par défaut, LES 20 ANS
    (PREPARER_LA_MOULINETTE_D_ESSAI.COURS_DES_VINGT_ANS, lu et non recopié) ; « --cours-du-maitre » (à preparer
    seulement) : le fichier maître, défaut du juge et de JOUER, pour les épreuves qui ne lisent que 2024 et après
    (A-952).
    à tout moment avant juger : declarer "<qui, quand, mots de la décision>" — la déclaration explicite qui permet de
    juger une famille déjà jouée sur 2000-2023 (A-777, C12 ; VERIFIER_LA_CHAINE.garde_de_famille)

① RÔLE — Lancer les étapes de la moulinette dans l'ordre, sans en sauter, puis l'examen final, et en garder la trace.
② CONTEXTE D'APPEL — À la main, une étape par appel ; programmes/LANCER_UNE_STRATEGIE.py (le lanceur unique, A-965)
  l'appelle étape après étape, ⑤ compris quand il connaît le dépôt jugé ; programmes/DECOUPER_LA_MOULINETTE.py.
  Aucune tâche automatique.
③ ENTRÉE — `<racine>` : une COPIE du dépôt sans .git ; `<STRATÉGIE>` `<ESSAI>` : exemple réel C5E10-OBS-V1 E01 ;
  l'étape et ses arguments ; à preparer seulement, l'option « --cours-du-maitre ». Lus dans la racine : donnees/combinatoires/VARIABLES_DE_DECLINAISON_<STRATÉGIE>_<ESSAI>.csv
  (les réglages validés), VOISINAGE.csv, TEMOIN_RESULTATS_<STRATÉGIE>_<ESSAI>.csv s'il existe, le registre.
④ CONDITIONS D'ENTRÉE — La racine ne porte pas .git (l'étape juger ajoute une fiche au registre ; jamais dans un dépôt,
  A-861). Avant chaque étape, `VERIFIER_LA_CHAINE.motifs` exige les témoins intacts des étapes précédentes. La
  validation des réglages est exigée par DECLINER (colonne `valide_par`) puis par la porte du juge — c'est une
  mention écrite, rien de plus. La version jugée est donnée par l'appelant : la règle du choix n'est pas décidée
  (A-775) ; une version absente du tri est refusée ; une version d'une famille déjà jouée sur 2000-2023 est refusée
  sans déclaration (`V.motifs`, garde de famille). « jouer k N » est refusé si une tranche déjà témoignée n'est pas
  celle du découpage en N (`V.decoupage_mele`, L-3 du RELU Cowork du 25-11-2026). « verdict » exige les témoins ⓪ à ③
  et TOUS les fichiers témoignés intacts (`V.motifs`), le témoin ④ de CHAQUE version retenue, aucun verdict déjà
  inscrit et aucune tentative restée ouverte (`motifs_du_verdict`) ; puis, dans le dépôt jugé, la même chaîne
  (`ecarts_de_la_chaine_du_depot`).
⑤ SORTIE — UNE valeur, le code : 0 l'étape a tenu · 1 refus ou programme de la chaîne en échec · 2 un contrôle n'a
  pas pu tourner (R-734) · 4 (CONTRATS.CODE_RESULTAT_AUCUNE_OPERATION, depuis le 02-12-2026, E1-D5) à l'étape jouer :
  la fiche ne produit aucune opération — un résultat nommé, pas une panne. Fichiers sous <racine>/CHAINE_<STRATÉGIE>_<ESSAI>/ (journal, e0 … e5, sorties .txt).
  À l'étape verdict : 0 un verdict est rendu sous un regard inscrit (témoin « 5-verdict » → e5/verdict_<n>.json) ;
  1 refus, dont l'envoi refusé par la porte AVANT tout regard (témoin « 5-sans-regard-<n> », relance permise).
⑥ TRAITEMENT — garde · lancement du programme de l'étape · témoin si et seulement si le programme a rendu 0.
⑦ UNITÉ — secondes (délais ; DELAI_DE_JOUER : son calcul est écrit à côté de lui).
⑧ POURQUOI — A-919 : le 19-11-2026, le juge a été lancé sans ① ② ③. A-1375 : le 10-12-2026, aucun programme ne
  lançait l'examen final. Rien n'est recalculé ici (R-708). A-1076 (⛔,
  27-11-2026) : le 26-11-2026, JOUER (l.~194-196), l'assemblage et le juge étaient lancés SANS « --cours= » et lisaient
  donc donnees/cours_maitre.csv (2024-01-02 → 2026-11-25) : IND-001-RETEST, déclarée 2000-2026, a été jouée sur 742
  séances. La loi R-505 version 2, étape 3 : « la moulinette joue toutes les versions […] sur les 70 % les plus anciens
  des 20 ans ».
⑨ CE QUI CLOCHE — ① Trois gestes de fichier restent ici : recopier le tableau validé dans le dossier de la chaîne
  (pour le figer par son empreinte), poser le témoin de résultats à côté de la combinatoire (JOUER le cherche là),
  ajouter au registre de la copie la fiche de la version jugée, MARQUÉE (CONTRATS.MARQUE_DE_MOULINETTE, A-921 ; une
  fois : rien si la dernière ligne de l'identifiant est déjà celle-là) ; et, à preparer, écrire le fichier des cours de
  la chaîne. ② L'étape ④ juge la version sur la PARTIE DE RÉGLAGE jouée par JOUER (option CONTRATS.OPTION_DE_LA_PARTIE_DE_REGLAGE) : aucun regard consommé, rien de la bande ni des 30 % lu (corrigé le 18-12-2026 : avant, ④ lisait les 20 ans et levait RegardNonInscrit). ③ Une chaîne commencée avant le
  27-11-2026 n'a pas de témoin des cours : jouer, assembler et juger la refusent (code 2), elle est à refaire.
  ④ L'enchaîneur ne vérifie pas que le fichier des 20 ans existe dans la racine : JOUER le refuse s'il manque.
  ⑥ (A-1375) ⑤ ne suit ④ AUTOMATIQUEMENT que si l'appelant connaît le dépôt jugé ; depuis A-1377 ③ (décision de
  Jean-Luc du 10-12-2026 à 17h33 : J1PREP devient automatique), le lanceur pose J1PREP sur ce dépôt par
  programmes/POSER_J1PREP_SUR_MAIN.py juste avant ⑤ ; ni l'un ni l'autre ne tourne encore sur GitHub.
  DELAI_DU_VERDICT n'est pas mesuré.
  ⑤ Le délai du juge (580 s, écrit à l'appel de l'étape juger) n'est pas DELAI_DE_JOUER : il n'a pas été mesuré
  le 04-12-2026 et reste l'ancien chiffre. Deux bornes AU-DESSUS de DELAI_DE_JOUER le lisent ici :
  DECOUPER_LA_MOULINETTE.DELAI_D_UNE_ETAPE et LANCER_UNE_STRATEGIE.DELAI.
⑩ EFFET — Écrit sous le dossier de la chaîne ; verdict : la porte inscrit et pousse le regard et le verdict sur la
  branche des regards du dépôt jugé ; juger ajoute au plus une ligne au registre de la racine et, depuis le
  28-11-2026 (lot SERIESK), écrit au chemin CONTRATS.SERIES_DES_VERSIONS_ENVOYEES de la version jugée — depuis A-1294
  (05-12-2026), le RELEVÉ des morceaux de séries de la chaîne (`COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.
  ecrire_le_releve_des_morceaux`), et non plus une copie de l'assemblé (écrase un relevé antérieur de la même version).
⑪ TERMINAISON — Chaque programme est borné (DELAI_DE_JOUER pour JOUER, son calcul écrit à côté de lui — 580 s
  avant le 04-12-2026 au soir ; 580 s le juge ; DELAI_DU_VERDICT l'examen final ; 300 s les autres).
  [sort: oui — code]
"""
import csv
import io
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import VERIFIER_LA_CHAINE as V  # noqa: E402  la garde et le journal vivent là (R-708)

import CONTRATS_DES_FICHIERS as C  # noqa: E402  le registre est nommé au contrat, une fois (R-708)
import PREPARER_LA_MOULINETTE_D_ESSAI as P  # noqa: E402  le chemin des 20 ans y vit, une fois (R-708)

REG = C.REGISTRE_DES_STRATEGIES
# L'EXAMEN FINAL, ÉTAPE ⑤ « VERDICT » (A-1375, décision de Jean-Luc du Jeu 10-12-2026 à 13h01 : « 1 et explication
# partout ou necessaire en autoportant total », réponse « 1 » à « Ajouter l'examen à la fin de l'entraînement
# (recommandé) : dès que la moulinette a fini, le juge est lancé automatiquement, sur les mêmes cours. Toute stratégie
# suit ce chemin, toujours le même »). Son témoin, écrit quand la porte du juge a rendu un verdict sous un regard
# inscrit ; et la forme du témoin d'une TENTATIVE (écrit AVANT d'appeler la porte) et de sa clôture SANS REGARD (écrit
# quand la porte a refusé l'envoi avant tout regard). Ces noms vivent ici, une fois (R-708).
TEMOIN_DU_VERDICT = "5-verdict"
TEMOIN_D_UNE_TENTATIVE = "5-tentative-%d"
TEMOIN_SANS_REGARD = "5-sans-regard-%d"
# LA PARTIE DE RÉGLAGE REDITE PAR JOUER (31-12-2026), quand les tranches viennent de GitHub sans elle : `partie_de_reglage_jouee`
TEMOIN_DE_LA_PARTIE = "2-partie-de-reglage"
FAITE = {"preparer": "0-proposition", "decliner": "1-decliner", "assembler": "2-assembler", "trier": "3-trier"}
EXIGEES = {"preparer": 0, "decliner": 2, "jouer": 3, "assembler": 3, "trier": 4, "juger": 5, "declarer": 0,
           "verdict": 5}
NB_ARGS = {"jouer": 2, "juger": 1, "declarer": 1, "verdict": 1}
# LE CAS DE R-505 D'UNE VERSION DE MOULINETTE : « Cas 2 — on règle la stratégie sur les 20 ans (exemple : les versions
# de C5 sorties de la moulinette) : les réglages se choisissent sur 70 % des années, le jugement se fait sur les 30 %
# jamais regardées » (gouvernance/REGISTRE_REGLES.md, R-505 ; décision de Jean-Luc du 01-11-2026 à 00h12, n°61). La
# porte ne CROIT ce cas que s'il est celui de la déclaration de la version (`JUGER_UNE_FICHE._avant_le_regard`, ③).
CAS_DE_LA_MOULINETTE = "2"
# LE DÉLAI DE L'EXAMEN FINAL — en secondes. NON MESURÉ : aucun envoi réel n'a encore été jugé de bout en bout (le test
# d'arrivée, A-1372, s'arrête aujourd'hui à la cause 8, garde M). Choisi LARGE exprès : une coupure APRÈS l'inscription
# du regard le dépense sans verdict (R-505 ③), et la tentative reste alors ouverte (relance refusée, voir
# `motifs_du_verdict`). Trois heures : c'était 7,5 fois DELAI_DE_JOUER quand celui-ci valait 1 440 s ; ce lien est
# rompu depuis que DELAI_DE_JOUER a été relevé (6 000 s le 16-12-2026, 15 000 s le 21-12-2026 : 10 800 s n'en vaut plus
# que 0,72 fois). Le chiffre n'a pas été touché le 21-12-2026 : borner l'examen final est l'action A-1499 (BACKLOG),
# à mesurer avant tout vrai premier verdict. À remplacer par une mesure dès le premier envoi réel.
DELAI_DU_VERDICT = 10800
# LE PROGRAMME DE L'EXAMEN FINAL, lancé par `lancer` dans un processus à part, À LA RACINE DU DÉPÔT JUGÉ : il charge la
# porte DE CE DÉPÔT (son chemin, relatif au dépôt, est le premier argument ; il est écrit UNE fois, dans la branche
# « verdict » de `faire`) — le code jugé est celui du dépôt, jamais celui de la copie : deux modules du même nom ne se
# mêlent pas dans un processus —, appelle `juger_un_envoi` une fois, et écrit un résumé JSON par version. Arguments :
# porte, stratégie, essai, cas, versions (JSON), fichier de sortie. Code 0 : la porte a rendu ; toute exception sort
# par une trace et un code non nul (aucune clôture n'est alors écrite) — depuis le 10-12-2026 (superviseur R-759 sur
# 4b7de7e17, point 2 (c)), une exception de la porte est d'abord lue par sa NOTE (JUGER_UNE_FICHE.LIGNE_REGARD_DEPENSE,
# NOTE_REGARD_INCERTAIN, NOTE_AUCUN_REGARD_INSCRIT) et écrite dans la sortie avec son « issue » : code 0 si AUCUN regard
# n'a été inscrit (la tentative se clôt « sans regard »), 3 sinon (elle reste ouverte).
PROGRAMME_DU_VERDICT = r"""
import json, os, sys
sys.dont_write_bytecode = True
porte, sid, essai, cas, versions, sortie = (sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], json.loads(sys.argv[5]),
                                            sys.argv[6])
sys.path.insert(0, os.path.dirname(os.path.join(os.getcwd(), porte)))
PORTE = __import__(os.path.splitext(os.path.basename(porte))[0])
try:
    rendus = PORTE.juger_un_envoi(os.getcwd(), (sid, essai), versions, cas)
except BaseException as e:
    notes = list(getattr(e, "__notes__", None) or [])
    issue = ("aucun regard" if PORTE.NOTE_AUCUN_REGARD_INSCRIT in notes else
             "regard dépensé" if any(n.startswith(PORTE.LIGNE_REGARD_DEPENSE) for n in notes) else "regard incertain")
    with open(sortie, "w", encoding="utf-8") as fh:
        json.dump({"versions": versions, "regard": None, "issue": issue, "exception": "%s: %s" % (type(e).__name__, e),
                   "notes": notes, "rendus": {}}, fh, ensure_ascii=False, indent=1, default=str)
    print("EXCEPTION DE LA PORTE (%s) : %s: %s" % (issue, type(e).__name__, e))
    sys.exit(0 if issue == "aucun regard" else 3)
resume = {}
for v, r in rendus.items():
    lu = r.get("lu") or {}
    resume[v] = {"verdict": r.get("verdict"), "motif": r.get("motif"),
                 "premier_controle_bloquant": r.get("premier_controle_bloquant"),
                 "regard": (lu.get("envoi") or {}).get("regard"), "refus": (lu.get("envoi") or {}).get("refus"),
                 "verdict_inscrit": lu.get("verdict_inscrit"), "raisons": lu.get("raisons")}
    # CE QUE LE CONTRÔLE DU HASARD NE PEUT PAS DIRE (A-1668, 29-12-2026) : sa raison s'il ne conclut pas, et ses avertissements
    # (« trop sévère ici ») ; sans eux, l'écran dit « NE BAT PAS LE HASARD » d'une stratégie que ce contrôle juge mal
    c = (r.get("controles") or {}).get("bat_le_hasard") or {}
    meteo = ((c.get("detail") or {}) if isinstance(c.get("detail"), dict) else {}).get("a_meteo_egale") or {}
    resume[v]["contre_le_hasard"] = ([c["raison"]] if c.get("etat") == "INCONNU" and c.get("raison") else []) + list(meteo.get("avertissements") or [])
regards = sorted({x["regard"] for x in resume.values() if x["regard"]})
with open(sortie, "w", encoding="utf-8") as fh:
    json.dump({"versions": versions, "regard": regards[0] if len(regards) == 1 else (regards or None),
               "rendus": resume}, fh, ensure_ascii=False, indent=1, default=str)
for v in versions:
    x = resume.get(v) or {}
    print("VERDICT %s : %s — %s (regard %s)" % (v, x.get("verdict"), x.get("motif"), x.get("regard")))
    for t in x.get("contre_le_hasard") or []:
        print("  contre un placement sans idée : %s" % t)
"""
# LES COURS DE LA CHAÎNE (A-1076) : le fichier des 20 ans, défini à UN endroit (PREPARER_LA_MOULINETTE_D_ESSAI) ; le mot
# écrit au journal quand la chaîne joue le fichier maître (aucun « --cours= » : le défaut du juge et de JOUER).
COURS_DES_VINGT_ANS = P.COURS_DES_VINGT_ANS
OPTION_DU_MAITRE = "--cours-du-maitre"
MOT_DU_MAITRE = "MAITRE (aucune option --cours= : le fichier maître, défaut de JUGE_DES_STRATEGIES.fichiers_de_cours)"
TEMOIN_DES_COURS = "0-cours-de-la-chaine"
FICHIER_DES_COURS = "cours_de_la_chaine.txt"
# LE CALCUL DE LA MOULINETTE PASSE SUR GITHUB (ligne E3-SUR-GITHUB de la grille R-505 v2 ; lot P, 03-12-2026).
# La loi R-505 v2, étape 3 : « les calculs doivent passer sur GitHub (A-835, A-840, A-965) ». A-835 (Jean-Luc,
# 15-11-2026 à 22h09) : « Donc ça veut dire qu'il faut mettre tout au maximum des possibilités sur GitHub » ; le
# même texte : « chaque exception se dit avec sa raison ». A-965 (Jean-Luc, 21-11-2026 à 14h43, « 1 ») : le lanceur
# « répartit l'étape "jouer" sur la file des 18 places ». A-1120 (Jean-Luc, 28-11-2026 à 17h10) : on reprend le
# circuit qui a déjà tourné — les tranches de DECOUPER_LA_MOULINETTE jouées sur les machines de GitHub.
# GitHub pose VARIABLE_DE_GITHUB à « true » sur chacune de ses machines ; le joueur des épreuves longues
# (tests/outils/jouer_une_epreuve_longue.py) et DECOUPER_LA_MOULINETTE.enchainer la transmettent telle quelle.
VARIABLE_DE_GITHUB = "GITHUB_ACTIONS"
VALEUR_SUR_GITHUB = "true"
# L'exception DITE (A-835) : hors de GitHub, l'étape de calcul ne tourne que si cette variable renvoie à l'accord de Jean-Luc,
# « <action du BACKLOG>|<clone privé> » ; l'accord est affiché en tête de la sortie. Jusqu'au 30-12-2026, une phrase écrite par le
# Chat suffisait (A-1696).
VARIABLE_D_EXCEPTION = "MOULINETTE_HORS_GITHUB"
REF_OFFICIELLE = "refs/remotes/origin/main"
# Ce que la ligne du BACKLOG doit porter, mot pour mot. Exemple : « ACCORD HORS GITHUB : CONNORS-RSI-CUMULE-LIVRE E02, Jean-Luc le
# 31-12-2026 à 10h05 ».
FORME_DE_L_ACCORD = r"ACCORD HORS GITHUB : %s %s, Jean-Luc le ([0-9]{2}-[0-9]{2}-[0-9]{4}) à ([0-9]{2}h[0-9]{2})(?![0-9])"
ETAPES_DE_LA_LISTE_COMMUNE = ("decliner", "jouer")
# L'étape de calcul : celle que le circuit décidé répartit sur les machines de GitHub (A-965, A-1120). Les autres
# étapes (assembler, trier, juger) se font au centre dans ce circuit : voir ⑨ de `motif_hors_github`.
ETAPE_DE_CALCUL = "jouer"
# LE DÉLAI DE JOUER — en secondes, écrit ICI une fois (R-708 : deux implémentations d'une même chose divergent
# toujours) ; DECOUPER_LA_MOULINETTE et LANCER_UNE_STRATEGIE le LISENT pour borner leur propre appel à l'enchaîneur
# au-dessus de lui (c'est l'enchaîneur qui doit couper d'abord : il dit « CONTRÔLE IMPOSSIBLE (R-734) … délai … »).
# POURQUOI CE CHIFFRE (mesure du 04-12-2026, passages publics 47431824317 et 47440521445, 175 versions par tranche,
# IND-001-RETEST E01, 18 tranches) : l'ancien délai, 580 s, a fait tomber 13 tranches sur 17 (T1, T3 à T6, T9 à T14,
# T16, T17 : toutes à 580-581 s de « duree_secondes » dans RESULTAT.json, sortie de T6 : « délai de 580 s dépassé »).
# Les tranches tenues ont duré, préparer et décliner compris (environ 1 s : 581 − 580 sur les rouges) : T0 432 s,
# T2 449 s, T7 522 s, T8 431 s, T15 576 s. JOUER n'affiche pas sa propre durée : ces chiffres la bornent par au-dessus.
# Calcul : 2,5 × 576 s (la plus longue tenue) = 1 440 s. Plafond : la tranche entière (préparer ≤ 300 s, décliner
# ≤ 300 s, jouer ≤ DECOUPER_LA_MOULINETTE.DELAI_D_UNE_ETAPE = 1 440 + 320 s) reste ≤ 2 360 s, très sous les
# 19 144 s que le joueur des épreuves longues laissait à T6 (« delai_secondes », soit 330 min du job − 10 min
# d'écriture − le démarrage). LIMITE : 13 tranches sur 17 ont été coupées, leur vraie durée n'est pas connue — les
# vertes sont les plus rapides ; l'écart mesuré entre machines (431 → 576 s, × 1,34) laisse la marge de 2,5 large,
# mais une tranche qui dépasserait 1 440 s tomberait de la même façon (code 2, « délai … dépassé »).
# RELEVÉ LE 16-12-2026 À 6 000 s (A-1478, décision de Jean-Luc du 16-12-2026 à 13h45, « 1 » : « relever le délai à la
# durée mesurée » ; la même règle de 2,5 × la plus longue tranche tenue). POURQUOI : depuis le contrôle 2 par MOTIF
# DÉCALÉ (A-1471, 13-12-2026), JOUER est plus lent — la répétition à blanc à taille réelle (A-1380 ②, IND-001-RETEST,
# 3 150 versions, 47 tranches) a vu 13 tranches sur 17 coupées à 1 440 s (passage public 49783400356, pointe
# f4724c3ca, sortie de RepABT0 : « délai de 1440 s dépassé »). MESURE : la même répétition rejouée avec un délai
# provisoire de 4 000 s (branche travail-mesure-delai-epreuves, jamais installée, passage 49796629166) : 18 tranches
# finies, toutes code 0, durées TOTALES de 1 257 à 2 398 s (RepABT3) — préparer et décliner compris, donc une borne
# par au-dessus de JOUER. CALCUL : 2,5 × 2 398 s = 5 995 s, arrondi à 6 000 s. PLAFOND : une tranche reste ≤ 300 +
# 300 + 6 000 + 320 = 6 920 s, très sous les 19 122 s que le joueur des épreuves longues laisse à une tranche
# (« delai_secondes » de RepABT0 du 16-12-2026). LIMITE : 29 tranches sur 47 n'étaient pas finies quand le délai a été
# écrit ; la répétition rejouée avec ce délai dira si l'une d'elles dépasse (code 2, « délai … dépassé », jamais un
# silence). L'accélération du tirage (tirer parmi les actions achetables) est l'étude A-1479.
# FIXÉ LE 21-12-2026 À 15 000 s (A-1609, Q1 TRANCHÉE). LA DÉCISION : Jean-Luc, le 21-12-2026 à 20h14, a écrit
# « 1 avec explication autoportante partout ou necessaire ». Il répondait à la question posée à 19h53 : « Quelle limite
# par morceau ? 1. 15 000 s (environ 4 h 10), votre règle appliquée telle quelle · 2. 16 300 s (environ 4 h 30), le
# maximum sûr d'après le temps que GitHub laisse à chaque morceau ». « Morceau » = une tranche de la moulinette ; la
# « règle » est la sienne, A-1478 (décision du 16-12-2026 à 13h45) : le délai de JOUER vaut 2,5 × la plus longue tranche
# TENUE (finie en code 0). L'avis d'expert joint à la question : la règle a été décidée à froid ; elle laisse aux
# tranches coupées 2,5 fois le temps qu'elles ont déjà tenu ; 16 300 s serrerait la marge laissée par GitHub alors qu'un
# démarrage lent de machine existe (1 893 s pour MoulGenT39) ; si une tranche dépasse encore, le relevé le dira et la
# règle se réappliquera. POURQUOI UN NOUVEAU DÉLAI : au lancement de C-53 (fiche IND-003-RETEST, Stochastique, 3 150
# versions, 63 tranches MoulGen de 50 versions), des tranches ont été coupées au délai précédent de 6 000 s (code 2,
# « délai de 6000 s dépassé »). LA MESURE ET SA SOURCE : echanges/RELEVE_DES_TRANCHES_DE_C53_2026-12-21_19h13.md,
# relevé versé au dépôt (RESULTAT.json des quatre passages publics 50791159992, 50791274478, 50791340310 et
# 50791435214, pointe jouée 1e2ac391e, les 63 tranches, dernier passage fini) : NEUF tranches coupées à 6 001 s (T35,
# T41, T43, T44, T51, T56, T59, T61, T62), une en code 1 (T53, perte totale de Dexia, cause ① d'A-1609), 53 vertes de
# 1 719 à 5 966 s. La plus longue tenue est MoulGenT58 : 5 966 s au total, préparation et déclinaison comprises (34 s
# sous la coupure). LES COMPTES NE S'ÉCRIVENT PAS ICI : ils vivent dans ce relevé. CALCUL : 2,5 × 5 966 s = 14 915 s,
# arrondi à la centaine de secondes au-dessus, 15 000 s (même geste que 2,5 × 2 398 = 5 995 → 6 000 le 16-12-2026). PLAFOND D'UNE TRANCHE : préparer ≤ 300 s + décliner ≤ 300 s + JOUER ≤ 15 000 s
# + 320 s de marge de DECOUPER_LA_MOULINETTE = 15 920 s, sous les 17 307 s que le joueur des épreuves longues a laissés
# à la tranche la moins servie de C-53 (« delai_secondes » de MoulGenT39, passage 50791340310 ; les 62 autres ont reçu
# de 19 093 à 19 146 s). 17 307 s est un MINIMUM OBSERVÉ, PAS UNE BORNE : le joueur laisse 330 − 10 minutes
# (FABRIQUER_LE_CIRCUIT_PUBLIC.DUREE_D_UNE_EPREUVE_LONGUE et MARGE_D_ECRITURE) = 19 200 s moins le démarrage de sa
# machine — de 54 à 107 s pour 62 tranches, 1 893 s pour T39 ; une machine qui démarrerait en plus de 19 200 − 15 920 =
# 3 280 s couperait la tranche. LIMITE : l'échantillon est TRONQUÉ — les neuf tranches coupées ont duré PLUS de
# 6 001 s, de combien on ne sait pas, et ce sont justement les plus longues ; 15 000 s leur laisse 2,5 fois le temps
# qu'elles ont déjà tenu (15 000 ÷ 6 001 ≈ 2,50). SI UNE TRANCHE DÉPASSE ENCORE : l'enchaîneur la coupe à 15 000 s et
# la machine rend le code 2 (« CONTRÔLE IMPOSSIBLE (R-734) … délai de 15000 s dépassé ») — jamais un silence ni un
# vert ; un nouveau relevé le montre, et la règle d'A-1478 se réapplique à la nouvelle plus longue tranche tenue.
# HISTOIRE DU MÊME JOUR : une première version de ce délai (14 400 s = 2,5 × 5 753 s, MoulGenT49, la plus longue tenue
# aux relevés de 17h03 et 18h54, avant l'arrivée de MoulGenT58) a été préparée sur cette même branche et jamais
# installée ; au relevé de 19h13 elle ne satisfaisait plus la règle, d'où la question de 19h53.
DELAI_DE_JOUER = 15000
# LA MARGE DU DÉLAI — sans unité (un facteur) : « 2,5 × la plus longue tranche tenue » (A-1478, A-1498, décision de
# Jean-Luc du 16-12-2026 à 13h45 ; la même règle qu'au 04-12-2026). Écrite ICI une fois, à côté du délai qu'elle a
# servi à fixer (R-708) : DELAI_DE_JOUER = 2,5 × 5 966 s (MoulGenT58, la plus longue tenue de C-53) = 14 915 s,
# arrondi à 15 000 s (A-1609, Q1 tranchée par Jean-Luc le 21-12-2026 à 20h14). Dans l'autre sens, une tranche ne doit
# pas être PLANIFIÉE au-delà de DELAI_DE_JOUER / MARGE_DU_DELAI (15 000 ÷ 2,5 = 6 000 s) : LANCER_UNE_STRATEGIE la lit pour calculer N
# (superviseur R-759 du 20-12-2026, B1 : un plan au budget entier de 6 000 s faisait des tranches de 98 à 103 % du
# délai, coupure probable).
MARGE_DU_DELAI = 2.5
# LE COÛT DE RÉFÉRENCE D'UNE VERSION — secondes par version, BORNE HAUTE (préparation et déclinaison comprises dans la
# durée divisée). DEPUIS LE 21-12-2026 (A-1609, Q2) : 5 966 ÷ 50 ≈ 119,32 s. CE N'EST PAS UNE DÉCISION DE PLUS : c'est
# l'exécution de la décision de Jean-Luc du 21-12-2026 à 20h14 (« 1 », la règle d'A-1478 appliquée telle quelle, voir
# DELAI_DE_JOUER ci-dessus) — la même mesure, la plus longue tranche TENUE de C-53 (MoulGenT58, Stochastique
# IND-003-RETEST, 5 966 s pour 50 versions, préparation comprise ; source : echanges/RELEVE_DES_TRANCHES_DE_C53_
# 2026-12-21_19h13.md), divisée par ses 50 versions. POURQUOI LE COÛT SUIT LE DÉLAI : LANCER_UNE_STRATEGIE refuse une
# stratégie de plus de capacité × ⌊(DELAI_DE_JOUER / MARGE_DU_DELAI) ÷ ce coût⌋ versions et découpe en tranches de
# ⌈versions ÷ capacité⌉ versions. CALCUL : budget 15 000 ÷ 2,5 = 6 000 s ; ⌊6 000 ÷ 119,32⌋ = 50 versions par tranche
# (50 × 119,32 = 5 966 s ≤ 6 000 s) ; plafond 64 × 50 = 3 200 versions ; C-53 (3 150 versions) reste à
# ⌈3 150 ÷ 64⌉ = 50 versions, 63 tranches. LE PIÈGE ÉVITÉ : relever le délai en gardant l'ancien coût d'IND-001
# (2 538 ÷ 68 ≈ 37,3 s) aurait porté le plafond à 64 × ⌊6 000 ÷ 37,32⌋ = 64 × 160 = 10 240 versions, des tranches de
# 160 versions qui, au coût de la Stochastique (160 × 119,32 ≈ 19 091 s), dépasseraient le délai de 15 000 s et
# seraient coupées (code 2). LIMITE : les neuf tranches coupées de C-53 coûtent PLUS de 6 001 ÷ 50 ≈ 120,02 s par
# version ; à ce coût, ⌊6 000 ÷ 120,02⌋ = 49 et le plafond serait 64 × 49 = 3 136 versions, sous les 3 150 de C-53 :
# le coût réel de ces tranches est inconnu (échantillon tronqué), et un nouveau relevé, s'il en donne un plus lourd,
# fera réappliquer la règle (délai et coût ensemble). HISTOIRE DU MÊME JOUR : une première version, jamais installée,
# portait 5 753 ÷ 50 ≈ 115,06 s (MoulGenT49, relevé de 18h54).
# ANCIENNE ORIGINE, jusqu'au 21-12-2026 : A-1498 (BACKLOG, consigné le 17-12-2026) : « le Chat a relevé 2 538 s sur les 47 tranches
# rejouées du passage 49805421637 (non revérifié) » — la plus longue tranche mesurée ; ces tranches sont celles du
# découpage MoulIND001 (tests/LANCEMENT_DES_EPREUVES.json : « 47 tranches de 68 versions sur les 3 150 »), d'où
# 2 538 ÷ 68 ≈ 37,3 s. Sert à LANCER_UNE_STRATEGIE (superviseur R-759 du 20-12-2026, B1-bis) : une stratégie dont
# ⌈versions ÷ capacité de MoulGen⌉ × ce coût dépasserait DELAI_DE_JOUER / MARGE_DU_DELAI est refusée avant tout envoi.
# LIMITE : coût de la stratégie mesurée (IND-001-RETEST jusqu'au 21-12-2026, IND-003-RETEST depuis), pas de la
# stratégie lancée ; une stratégie plus lourde par version reste exposée à la
# coupure de JOUER (code 2 de la machine, tranche À REJOUER, jamais un vert).
COUT_DE_REFERENCE_D_UNE_VERSION = 5966 / 50


def accord_hors_github(texte, sid, essai):
    """Lit au BACKLOG de la version officielle l'accord de Jean-Luc pour jouer CETTE stratégie, CET essai, hors de GitHub.

    ① RÔLE — Le second verrou d'A-1696 : l'exception est un renvoi vérifié, plus une phrase.
    ② CONTEXTE D'APPEL — `motif_hors_github`.
    ③ ENTRÉE — `texte` : le contenu de VARIABLE_D_EXCEPTION, « <action>|<clone privé> », exemple « A-1700|/home/claude/depot » ·
      `sid`, `essai` : la stratégie et l'essai lancés, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'accord tel qu'il est écrit, ou « » ; le motif du refus, ou « ».
      [rend: 2]
    ⑥ TRAITEMENT — ① la forme · ② `git show` de BACKLOG_DECISIONS.md sur la branche principale DISTANTE telle que le clone la connaît
      (REF_OFFICIELLE), sans rien rapporter : un accord écrit seulement ici, non poussé, n'y est pas · ③ la ligne de l'action · ④ dans
      cette ligne, FORME_DE_L_ACCORD avec cette stratégie et cet essai, à une date et une heure qui existent et sont passées.
    ⑦ UNITÉ — heure de Paris.
    ⑧ POURQUOI — Le 30-12-2026, le Chat avait écrit lui-même la phrase qui ouvrait la sortie. Une phrase générale (« on joue ici ») ne
      suffit pas : elle servirait à toutes les stratégies.
    ⑨ CE QUI CLOCHE — ① Le Chat écrit aussi le BACKLOG : le verrou exige une trace publique, datée et précise ; il ne prouve pas que
      Jean-Luc a parlé (même limite que l'accord du séquenceur). ② Un clone fabriqué exprès passerait ; les épreuves s'en servent
      (tests/outils/PREPARER_UNE_CHAINE_D_EPREUVE.accord_hors_github). Le clone lu est donc affiché. ③ L'heure écrite n'est pas
      confrontée à celle du commit.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main ; git est borné à 60 s.
      [sort: non]
    """
    from datetime import datetime
    from zoneinfo import ZoneInfo
    action, _barre, clone = (x.strip() for x in texte.partition("|"))
    if not re.fullmatch(r"A-[0-9]+", action) or not clone:
        return "", "%s = %r n'est pas « A-<numéro>|<clone privé> » : une phrase ne suffit plus (A-1696)" % (VARIABLE_D_EXCEPTION, texte)
    try:
        p = subprocess.run(["git", "-C", clone, "show", REF_OFFICIELLE + ":BACKLOG_DECISIONS.md"], capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        return "", "le BACKLOG officiel ne se lit pas par %s : %s" % (clone, type(e).__name__)
    if p.returncode:
        return "", "le BACKLOG officiel ne se lit pas par %s (git : code %d)" % (clone, p.returncode)
    siennes = [l for l in p.stdout.decode("utf-8", "replace").splitlines() if l.startswith("| %s |" % action)]
    if len(siennes) != 1:
        return "", "%s est %d fois au BACKLOG officiel : une ligne attendue" % (action, len(siennes))
    for m in re.finditer(FORME_DE_L_ACCORD % (re.escape(str(sid)), re.escape(str(essai))), siennes[0]):
        try:
            quand = datetime.strptime(m.group(1) + m.group(2), "%d-%m-%Y%Hh%M").replace(tzinfo=ZoneInfo("Europe/Paris"))
        except ValueError:
            continue
        if quand <= datetime.now(ZoneInfo("Europe/Paris")):
            return "%s, %s (lu par %s)" % (action, m.group(0), clone), ""
    return "", ("%s ne porte pas « ACCORD HORS GITHUB : %s %s, Jean-Luc le JJ-MM-AAAA à HHhMM », à une date réelle et passée" % (
        action, sid, essai))


def motif_hors_github(etape, environ, sid=None, essai=None):
    """Rend les motifs de refus d'une étape de calcul lancée hors de GitHub sans accord de Jean-Luc : [] ou [une phrase].

    ① RÔLE — Garder la règle « les calculs de la moulinette passent sur GitHub, jamais en local » (R-505 v2, étape 3 ;
      ligne E3-SUR-GITHUB de la grille).
    ② CONTEXTE D'APPEL — `main`, avant toute écriture (aucun dossier de chaîne n'est créé pour une étape refusée) ;
      LANCER_UNE_STRATEGIE.ou_jouer.
    ③ ENTRÉE — `etape` : le nom de l'étape (« jouer », « assembler »…) ; `environ` : un dictionnaire de variables
      d'environnement (os.environ dans `main`). Exemple réel : sur une machine de GitHub, {"GITHUB_ACTIONS": "true", …} ·
      `sid`, `essai` : la stratégie et l'essai ; sans eux, aucun accord ne peut convenir.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste, vide si l'étape peut tourner, sinon une phrase de refus.
      [rend: 1]
    ⑥ TRAITEMENT — ① une étape autre que ETAPE_DE_CALCUL → [] · ② VARIABLE_DE_GITHUB vaut exactement
      VALEUR_SUR_GITHUB → [] · ③ VARIABLE_D_EXCEPTION renvoie à un accord que `accord_hors_github` trouve → la ligne « EXCEPTION
      HORS GITHUB DITE (A-835) : <l'accord> » est affichée, puis [] · ④ sinon → [la phrase de refus, et ce qui manque].
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Cas fondateur d'A-1067 (grille) : le 26-11-2026, le lanceur tournait en local. A-835 : « chaque
      exception se dit avec sa raison ». Depuis le 30-12-2026 (A-1696), une raison écrite par le Chat n'ouvre plus rien.
    ⑨ CE QUI CLOCHE — ① La garde protège de l'ERREUR, pas d'un agent qui tricherait : poser GITHUB_ACTIONS=true à la
      main la passe (même limite que le registre des essais, A-708). ② Seule l'étape « jouer » est gardée : le circuit
      décidé (A-1120, programmes/TRANSPORTER_LA_MOULINETTE.py) rassemble, trie et juge au centre ; A-835 cite aussi
      « juge sur l'historique » parmi les calculs lourds — question posée dans la note du lot P. ③ JOUER_LES_VERSIONS
      lancé directement, sans l'enchaîneur, n'est pas gardé. ④ Les épreuves locales qui lancent « jouer » par l'enchaîneur se
      fabriquent un BACKLOG officiel factice ; celles qui retirent les variables GITHUB_* le doivent aussi sur GitHub.
    ⑩ EFFET — Affiche la ligne de l'exception, s'il y en a une ; lance git en lecture.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if etape != ETAPE_DE_CALCUL or environ.get(VARIABLE_DE_GITHUB) == VALEUR_SUR_GITHUB:
        return []
    texte = (environ.get(VARIABLE_D_EXCEPTION) or "").strip()
    accord, manque = accord_hors_github(texte, sid, essai) if texte else ("", "aucun accord donné")
    if accord:
        print("EXCEPTION HORS GITHUB DITE (A-835) : %s" % accord)
        return []
    return ["l'étape %s est un calcul de la moulinette : elle passe sur GitHub, jamais en local (R-505 v2 étape 3 ; "
            "A-835, A-840, A-965) — ici %s ne vaut pas « %s ». Une exception demande l'accord de Jean-Luc, écrit AVANT au BACKLOG "
            "officiel pour cette stratégie et cet essai (A-1696) : %s=<A-numéro>|<clone privé>. Ce qui manque : %s"
            % (etape, VARIABLE_DE_GITHUB, VALEUR_SUR_GITHUB, VARIABLE_D_EXCEPTION, manque)]


def tableau_d_une_autre_chaine(lignes, sid, essai):
    """Dit si un tableau de réglages n'est pas celui de cette stratégie et de cet essai : une liste de motifs, vide s'il l'est.

    ① RÔLE — Qu'un tableau ne passe pas pour un autre (A-1703 ②).
    ② CONTEXTE D'APPEL — LANCER_UNE_STRATEGIE.reglages_non_valides, avant tout départ ; `liste_commune_incomplete`, avant de décliner et avant de jouer.
    ③ ENTRÉE — `lignes` : celles du tableau ; `sid`, `essai` : ceux de la chaîne (exemple : « CONNORS-RSI-CUMULE-LIVRE », « E02 »).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des motifs.
      [rend: 1]
    ⑥ TRAITEMENT — Les couples (stratégie, essai) écrits dans les lignes, toutes lues ; tout autre que celui de la chaîne : un motif.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Cowork, 31-12-2026 (LC-2 à LC-4) : l'exception « le réglage du livre seul » vaut pour E01 et se lisait dans le tableau ; un
      E01 recopié sous le nom d'un E02 la gardait, et échappait à la liste commune.
      Écrite ici et non dans PREPARER : PREPARER fait partie de l'empreinte du calcul (TENIR_LE_CARNET_DES_RESULTATS) ; y toucher aurait
      fait passer tous les résultats du carnet pour joués par un autre calcul.
    ⑨ CE QUI CLOCHE — Un tableau recopié ET réécrit à la main, essai compris, n'est pas vu ici : il perd alors l'exception d'E01.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    lus = {(l.get("strategie"), l.get("essai")) for l in lignes}
    return [] if lus == {(sid, essai)} else ["ce tableau de réglages n'est pas celui de %s %s : il porte %s (A-1703)" % (
        sid, essai, ", ".join(sorted("%s %s" % x for x in lus)) or "aucune ligne")]


def liste_commune_incomplete(racine, sid, essai):
    """Rend les valeurs de la liste commune qui manquent au tableau validé de la chaîne : une liste de motifs, vide si tout y est.

    ① RÔLE — Le premier verrou d'A-1696, au moment de décliner et de jouer : un tableau écrit à la main ne passe pas par ⓪.
    ② CONTEXTE D'APPEL — `main`, étapes ETAPES_DE_LA_LISTE_COMMUNE, quand les témoins sont intacts ; sur GitHub aussi.
    ③ ENTRÉE — `racine`, `sid`, `essai`.
    ④ CONDITIONS D'ENTRÉE — ⓪ fait : le tableau validé est témoigné.
    ⑤ SORTIE — UNE valeur : la liste des motifs.
      [rend: 1]
    ⑥ TRAITEMENT — le tableau témoigné, la dernière fiche du registre de la racine et son VOISINAGE.csv, confrontés par
      PREPARER.valeurs_communes_absentes. Avant tout : ce tableau est-il celui de cette chaîne ? Des valeurs manquent, mais la racine est DÉCLARÉE JETABLE par l'épreuve qui l'a fabriquée
      (BANC_DES_STRATEGIES_SIMULEES.racine_jetable) : c'est affiché, et rien n'est refusé.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve joue 1 à 8 versions, pas des centaines. Son monde ne sert qu'à elle : LANCER_UNE_STRATEGIE refuse une racine
      jetable, donc rien n'en va au carnet ; et la marque ne voyage pas vers GitHub (elle n'entre jamais dans un commit).
    ⑨ CE QUI CLOCHE — JOUER_LES_VERSIONS lancé directement, sans l'enchaîneur, n'est pas gardé.
    ⑩ EFFET — Lit ; affiche.
    ⑪ TERMINAISON — Rend la main, ou lève OSError, KeyError (fichier absent : code 2 de `main`).
      [sort: non]
    """
    import PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES as PREPARER
    tableau = PREPARER.lire_tableau(os.path.join(V.dossier(racine, sid, essai), V.temoins(V.dossier(racine, sid, essai))["0-variables-validees"][0]))
    fiche = C.fiches_du_registre(os.path.join(racine, REG))[sid]
    commune = {r["parametre"]: r for r in PREPARER.lire_tableau(os.path.join(racine, "donnees", "combinatoires", "VOISINAGE.csv"))}
    autre = tableau_d_une_autre_chaine(tableau, sid, essai)   # A-1703 ② : refusé partout, monde d'épreuve compris
    if autre:
        return autre
    motifs = PREPARER.valeurs_communes_absentes(tableau, fiche, commune)
    if motifs:
        import BANC_DES_STRATEGIES_SIMULEES as B
        if B.racine_jetable(racine)[0] is True:
            print("MONDE D'ÉPREUVE (racine déclarée jetable) : liste commune incomplète, permise ici seulement ; rien n'en va au carnet")
            return []
    return motifs


def ecrire_les_cours(ch, maitre):
    """Fixe les cours de la chaîne : écrit leur fichier et son témoin au journal, une fois, à preparer.

    ① RÔLE — Établir UNE fois, pour toute la chaîne, le fichier de cours que jouer, assembler et juger recevront.
    ② CONTEXTE D'APPEL — `faire`, à l'étape preparer, après la réussite de PREPARER.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `maitre` : vrai si l'option « --cours-du-maitre » a été donnée.
    ④ CONDITIONS D'ENTRÉE — `ch` existe ; le témoin des cours n'est pas encore au journal (preparer ne se refait pas).
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — une ligne écrite dans `<ch>/cours_de_la_chaine.txt` : COURS_DES_VINGT_ANS, ou MOT_DU_MAITRE ; puis
      `V.temoigner` (empreinte au journal : tout changement ultérieur du fichier fait refuser `V.motifs`).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1076 : les étapes sont des appels séparés ; une option répétée à chaque appel pourrait changer d'un
      appel à l'autre et mêler deux fichiers de cours dans une même chaîne. Écrit une fois et gardé par son empreinte,
      il ne le peut pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — écrit un fichier et une ligne du journal de la chaîne.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible si le témoin ne peut pas s'écrire.
    [sort: non]
    """
    with open(os.path.join(ch, FICHIER_DES_COURS), "w", encoding="utf-8") as fh:
        fh.write((MOT_DU_MAITRE if maitre else COURS_DES_VINGT_ANS) + "\n")
    V.temoigner(ch, TEMOIN_DES_COURS, FICHIER_DES_COURS)


def options_de_cours(ch):
    """Rend la liste des options de cours à passer à jouer, assembler et juger : [« --cours=<20 ans> »] ou [].

    ① RÔLE — Lire, au journal de la chaîne, les cours fixés à preparer.
    ② CONTEXTE D'APPEL — `faire`, aux étapes jouer, assembler et juger ; LANCER_UNE_STRATEGIE, à la reprise.
    ③ ENTRÉE — `ch` : le dossier de la chaîne.
    ④ CONDITIONS D'ENTRÉE — `V.motifs` a vérifié l'empreinte des témoins (le fichier des cours n'a pas changé).
    ⑤ SORTIE — UNE liste : [« --cours=temoins/TEMOIN_VINGT_ANS_…_Jeu_10-12-2026_17h47.csv »] pour les 20 ans, [] pour le maître.
    [rend: 1]
    ⑥ TRAITEMENT — témoin cherché au journal ; contenu lu ; comparé aux deux seules valeurs permises.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1076 : « --cours= » manquait à jouer, à l'assemblage et au juge.
    ⑨ CE QUI CLOCHE — une chaîne commencée avant le 27-11-2026 n'a pas ce témoin : refus (⑨ ③ de l'en-tête).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible (témoin absent, contenu inconnu).
    [sort: non]
    """
    t = V.temoins(ch)
    if TEMOIN_DES_COURS not in t:
        raise V.Impossible("aucun témoin %s au journal de %s : les cours de la chaîne n'ont pas été fixés à preparer "
                           "(chaîne commencée avant le 27-11-2026, A-1076) — la chaîne est à refaire"
                           % (TEMOIN_DES_COURS, ch))
    with open(os.path.join(ch, t[TEMOIN_DES_COURS][0]), encoding="utf-8") as fh:
        texte = fh.read().strip()
    if texte == MOT_DU_MAITRE:
        return []
    if texte == COURS_DES_VINGT_ANS:
        return ["--cours=" + COURS_DES_VINGT_ANS]
    raise V.Impossible("cours de la chaîne inconnus dans %s : %r" % (FICHIER_DES_COURS, texte))


def afficher_les_cours_lus(ch, nom):
    """Affiche la ligne « COURS LUS » que JOUER a écrite dans sa sortie (période et séances réellement lues).

    ① RÔLE — Montrer à chaque lancement de jouer la période et le nombre de séances réellement lus (A-1076 ②).
    ② CONTEXTE D'APPEL — `faire`, après chaque tranche jouée (réussie ou non).
    ③ ENTRÉE — `ch` ; `nom` : la sortie relative à `ch`, sans .txt (exemple : « e2/sortie_0 »).
    ④ CONDITIONS D'ENTRÉE — `lancer` a écrit `<ch>/<nom>.txt`.
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — les lignes commençant par « COURS LUS » ou contenant « COUVERTURE DES COURS », affichées ; aucune →
      « COURS LUS : ligne absente de la sortie de JOUER ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `lancer` n'affiche que les six dernières lignes : la ligne des cours lus, écrite tôt, n'y est pas.
    ⑨ CE QUI CLOCHE — le texte « COURS LUS » est recopié de JOUER_LES_VERSIONS.main ; s'il change là-bas, l'affichage
      dit « ligne absente », jamais un faux.
    ⑩ EFFET — affiche.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    with open(os.path.join(ch, nom + ".txt"), encoding="utf-8") as fh:
        lignes = [l.rstrip("\n") for l in fh if l.startswith("COURS LUS") or "COUVERTURE DES COURS" in l]
    print("\n".join("  " + l for l in lignes) if lignes else "  COURS LUS : ligne absente de la sortie de JOUER")


def lancer(racine, ch, nom, *args, delai=300):
    """Lance un programme de la racine ; rend son code de sortie.

    ① RÔLE — Lancer un programme de la chaîne par son chemin réel dans la racine, et garder sa sortie.
    ② CONTEXTE D'APPEL — `faire`, une fois par étape (preparer, decliner, jouer, assembler, trier, juger) ;
      `faire_le_verdict` (⑤, A-1375), une fois par tentative, avec le DÉPÔT JUGÉ pour racine et « -c » pour programme.
    ③ ENTRÉE — `racine` : la copie (à ⑤ : le dépôt jugé) ; `ch` : le dossier de la chaîne ; `nom` : la sortie,
      relative à `ch`, sans .txt ; `args` : le programme, relatif à la racine, et ses arguments (à ⑤ : « -c », le texte
      PROGRAMME_DU_VERDICT et ses arguments) ; `delai` : en secondes (300 ; DELAI_DE_JOUER pour JOUER ; 580 pour le
      juge ; DELAI_DU_VERDICT pour ⑤). Exemple réel : `lancer(racine, ch, "e3/sortie", "programmes/TRIER_LES_VARIANTES.py", …)`.
    ④ CONDITIONS D'ENTRÉE — le sous-dossier de `nom` existe sous `ch` (créé par `faire` avant l'appel).
    ⑤ SORTIE — UNE valeur : le code de sortie du programme lancé.
    [rend: 1]
    ⑥ TRAITEMENT — ① environnement nettoyé des variables GITHUB_* et DEPOT_*, puis DEPOT_CAC40 pointé sur la racine et
      GITHUB_OUTPUT dans le dossier de la chaîne · ② `python3 -B`, dans la racine, sous le délai · ③ sortie et erreurs
      écrites dans `<ch>/<nom>.txt` · ④ les six dernières lignes affichées, plus toute ligne de calibrage
      (`lignes_a_montrer`, A-1506).
    ⑦ UNITÉ — secondes (le délai).
    ⑧ POURQUOI — un programme lancé depuis la copie lit la copie, jamais le dépôt (relecteur du 19-11-2026, I4 : sans
      ce nettoyage, DEPOT_CAC40 hérité aurait fait lire le vrai dépôt).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — le programme lancé écrit ce qu'il écrit ; ici, `<ch>/<nom>.txt`.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible au-delà du délai (le processus est alors tué par `subprocess.run`) ;
      aucun appel ne peut ne pas revenir.
    [sort: non]
    """
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "DEPOT_"))}
    env.update(DEPOT_CAC40=racine, GITHUB_OUTPUT=os.path.join(ch, "github_output"))
    try:
        p = subprocess.run([sys.executable, "-B"] + list(args), cwd=racine, capture_output=True, text=True,
                           timeout=delai, env=env)
    except subprocess.TimeoutExpired:
        raise V.Impossible("%s : délai de %d s dépassé" % (args[0], delai))
    with open(os.path.join(ch, nom + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(p.stdout + p.stderr)
    print("%s → code %d\n%s" % (args[0], p.returncode,
                                "\n".join("  " + l for l in lignes_a_montrer(p.stdout + p.stderr))))
    return p.returncode


# Le début des lignes que l'enchaîneur montre TOUJOURS, où qu'elles soient dans la sortie d'une étape (A-1506).
# Écrit une fois (R-708) ; lu par `lignes_a_montrer` et par les épreuves de la répétition à blanc (EN1).
DEBUT_DES_LIGNES_TOUJOURS_MONTREES = "CALIBRAGE"


def lignes_a_montrer(texte, fin=6):
    """Rend les lignes de la sortie d'une étape que l'enchaîneur affiche : les `fin` dernières, plus toute ligne de
    calibrage, dans l'ordre de la sortie, sans doublon.

    ① RÔLE — Que la ligne « CALIBRAGE PAR LE JUGE SEUL : OK/ÉCHEC » de JOUER_LES_VERSIONS (imprimée tôt, avant le jeu des
      versions) reste visible dans la sortie de l'enchaîneur, donc dans la sortie d'une tranche de la répétition à blanc.
    ② CONTEXTE D'APPEL — `lancer`, une fois par étape ; les épreuves EN1/EN1s de
      tests/REPETITION_A_BLANC_DU_JUGE_Jeu_10-12-2026.py.
    ③ ENTRÉE — `texte` : la sortie entière du programme lancé (sortie et erreurs) ; `fin` : le nombre de dernières lignes
      gardées (6, la valeur d'avant). Exemple réel : la sortie de JOUER d'IND-001-RETEST (48 lignes,
      etudes/IND-001-RETEST/moulinette_a_blanc_2024-2026/SORTIE_DE_JOUER_LES_VERSIONS.txt), ligne 1 « CALIBRAGE PAR
      LE JUGE SEUL : OK ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes, sans le retour à la ligne.
    [rend: 1]
    ⑥ TRAITEMENT — rangs gardés = les `fin` derniers ∪ ceux des lignes qui commencent par
      DEBUT_DES_LIGNES_TOUJOURS_MONTREES (une PROPRIÉTÉ du texte, jamais un numéro de ligne) ; rendus dans l'ordre.
    ⑦ UNITÉ — lignes.
    ⑧ POURQUOI — A-1506 (décision par délégation de Jean-Luc du 16-12-2026 à 07h22 : « Tu as délégation pour terminer
      tout les traitements selon les avis de l'expert… Il faut terminer tres vite maintenant », rappelée le 17-12-2026
      à 07h22 : « Tu avais délégation pour faire ce que préconise l'expert, pourquoi tu as bloqué ? ») : la mesure du
      passage 49920226543 disait « CALIBRAGE DU JUGE : aucune ligne de calibrage dans les 48 sorties lues » parce que
      seules les 6 dernières lignes de JOUER étaient gardées ; l'Économètre exige la ligne RÉELLEMENT imprimée, pas
      une déduction (plan STRICT).
    ⑨ CE QUI CLOCHE — une ligne indentée (« ␣␣CALIBRAGE… ») n'est pas prise : JOUER imprime la sienne en colonne 1.
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main ; aucun appel ne peut ne pas revenir.
    [sort: non]
    """
    lignes = texte.splitlines()
    garder = set(range(max(0, len(lignes) - fin), len(lignes)))
    garder |= {i for i, l in enumerate(lignes) if l.startswith(DEBUT_DES_LIGNES_TOUJOURS_MONTREES)}
    return [lignes[i] for i in sorted(garder)]


def partie_dite(ch, k):
    """Rend les bornes de la partie de réglage dites par JOUER pour la tranche k (« derniere,fin »), ou None.

    ① RÔLE — Lire la ligne CONTRATS.LIGNE_DE_LA_PARTIE_JOUEE d'une tranche, jouée ici ou reçue de GitHub.
    ② CONTEXTE D'APPEL — `partie_de_reglage_jouee` ; DECOUPER_LA_MOULINETTE (`bloc_de_tranche`, `rassembler`).
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `k` : le numéro de la tranche. Lus : e2/sortie_<k>.txt (la sortie de JOUER,
      tranche jouée ici) et e2/partie_jouee_<k>.txt (CONTRATS.FICHIER_DE_LA_PARTIE_RECUE, tranche reçue).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte « AAAA-MM-JJ,AAAA-MM-JJ », ou None si aucune ligne n'est là. Exemple :
      « 2018-09-07,2018-08-02 ».
      [rend: 1]
    ⑥ TRAITEMENT — les lignes qui commencent par le préfixe du contrat, dans les deux fichiers ; plus d'une valeur →
      ValueError ; forme refusée → ValueError (`partie_bien_formee`).
    ⑦ UNITÉ — dates.
    ⑧ POURQUOI — un seul lecteur de cette ligne (R-708). Avant le 31-12-2026, seule la sortie était lue : aucune stratégie
      calculée sur GitHub ne pouvait être jugée (C-104, 23 versions retenues, arrêtée le 31-12-2026 à 00h25).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main, ou lève ValueError.
    [sort: non]
    """
    dites = set()
    for nom in ("sortie_%s.txt" % k, C.FICHIER_DE_LA_PARTIE_RECUE % k):
        chemin = os.path.join(ch, "e2", nom)
        if os.path.isfile(chemin):
            with open(chemin, encoding="utf-8") as fh:
                dites |= {l[len(C.LIGNE_DE_LA_PARTIE_JOUEE):].strip() for l in fh if l.startswith(C.LIGNE_DE_LA_PARTIE_JOUEE)}
    if len(dites) > 1:
        raise ValueError("la tranche %s dit plusieurs parties de réglage : %s" % (k, " ; ".join(sorted(dites))))
    if not dites:
        return None
    return partie_bien_formee(dites.pop())


def partie_bien_formee(texte):
    """Rend `texte` s'il est « AAAA-MM-JJ,AAAA-MM-JJ », la seconde date au plus tard à la première ; lève ValueError sinon.

    ① RÔLE — La forme des bornes, écrite une fois.
    ② CONTEXTE D'APPEL — `partie_dite` ; DECOUPER_LA_MOULINETTE.lire_les_blocs, pour chaque bloc qui les porte.
    ③ ENTRÉE — `texte` : la dernière séance lue, une virgule, la fin des achats. Exemple : « 2018-09-07,2018-08-02 ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte reçu.
      [rend: 1]
    ⑥ TRAITEMENT — ① un texte de la forme attendue · ② deux dates du calendrier · ③ leur ordre.
    ⑦ UNITÉ — dates AAAA-MM-JJ.
    ⑧ POURQUOI — les achats finissent avant la dernière séance lue (JOUER_LES_VERSIONS, `fin_utilisable`) ; un bloc abîmé se
      refuse à l'accueil, pas au moment de juger.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — rend la main, ou lève ValueError.
    [sort: non]
    """
    from datetime import date
    if not isinstance(texte, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2},[0-9]{4}-[0-9]{2}-[0-9]{2}", texte):
        raise ValueError("partie de réglage mal formée : %r" % (texte,))
    derniere, fin = texte.split(",")
    try:
        jours = date.fromisoformat(derniere), date.fromisoformat(fin)
    except ValueError as e:
        raise ValueError("partie de réglage mal formée : %r (%s)" % (texte, e))
    if jours[1] > jours[0]:
        raise ValueError("partie de réglage mal formée : la fin des achats %s dépasse la dernière séance lue %s" % (fin, derniere))
    return texte


def partie_de_reglage_jouee(racine, ch, t):
    """Rend les bornes « derniere,fin » que JOUER a jouées, à passer au juge de l'étape ④ ; lève ValueError sinon.

    ① RÔLE — Donner au juge EXACTEMENT la partie de réglage du jeu, que les tranches aient été jouées ici ou sur GitHub.
    ② CONTEXTE D'APPEL — `faire`, à l'étape juger.
    ③ ENTRÉE — `racine` : la copie ; `ch` : la chaîne ; `t` : ses témoins (`V.temoins`).
    ④ CONDITIONS D'ENTRÉE — la garde a passé : tranches et assemblage témoignés, intacts.
    ⑤ SORTIE — UNE valeur : le texte des bornes.
      [rend: 1]
    ⑥ TRAITEMENT — ① `partie_dite` de chaque tranche, et le fichier témoigné TEMOIN_DE_LA_PARTIE s'il existe · ② si une
      tranche ne dit rien et qu'aucun témoin n'existe : JOUER, sous CONTRATS.OPTION_DIRE_LA_PARTIE, sur la combinatoire et les
      cours de la chaîne ; il s'arrête avant de jouer · ③ une seule valeur au total, sinon refus · ④ la fin des achats doit
      être la colonne `periode_fin` de TOUTES les lignes du fichier assemblé, et la dernière séance lue venir avant leur
      `frontiere_70_30`, sinon refus · ⑤ si ② a servi, témoin TEMOIN_DE_LA_PARTIE : les versions suivantes ne le refont pas.
    ⑦ UNITÉ — dates.
    ⑧ POURQUOI — les bornes ne se calculent qu'à un endroit, `JOUER_LES_VERSIONS.main` (R-708). Les six stratégies du livre
      calculées dans la nuit du 30 au 31-12-2026 n'ont pas rapporté la ligne ; les recalculer prendrait des heures de
      machines. ④ est la preuve que le JOUER d'aujourd'hui rend la borne de celui qui a joué : `periode_fin` a été écrite,
      ligne par ligne, par le code du jeu, et elle est couverte par le témoin de l'assemblage.
    ⑨ CE QUI CLOCHE — la dernière séance lue n'est pas une colonne des résultats : elle n'est recoupée qu'indirectement (la fin
      des achats s'en déduit, à horizon égal). Une valeur trop tardive est refusée par le juge lui-même
      (`lecture_permise_pour_regler`), jamais une année d'examen n'est lue.
    ⑩ EFFET — au plus une fois par chaîne : e2/sortie_partie.txt et une ligne au journal.
    ⑪ TERMINAISON — rend la main, lève ValueError (refus) ou V.Impossible (délai de `lancer`).
    [sort: non]
    """
    rangs = sorted((e[len("2-tranche-"):] for e in t if e.startswith("2-tranche-")), key=int)
    dites = {k: partie_dite(ch, k) for k in rangs}
    valeurs = {v for v in dites.values() if v}
    a_demander = (not dites or None in dites.values()) and TEMOIN_DE_LA_PARTIE not in t
    if a_demander:
        muettes = [k for k in rangs if dites[k] is None]
        print("PARTIE DE RÉGLAGE : %d tranche(s) sur %d sans leur ligne (calculées ailleurs) — redemandée à JOUER, qui ne joue "
              "rien" % (len(muettes), len(rangs)))
        jamais = os.path.join(ch, "e2", "JAMAIS_ECRIT_LES_BORNES_SEULES.csv")
        code = lancer(racine, ch, "e2/sortie_partie", "programmes/JOUER_LES_VERSIONS.py", ".",
                      os.path.join(ch, t["1-decliner"][0]), jamais, C.OPTION_DIRE_LA_PARTIE, *options_de_cours(ch),
                      C.OPTION_TYPES_DE_LA_DECLARATION)
        if code or os.path.exists(jamais):
            raise ValueError("introuvable — JOUER n'a pas pu la redire (code %d, e2/sortie_partie.txt)" % code)
    if a_demander or TEMOIN_DE_LA_PARTIE in t:
        redite = partie_dite(ch, "partie")
        if redite is None:
            raise ValueError("introuvable dans les sorties de JOUER (ligne « %s »)" % C.LIGNE_DE_LA_PARTIE_JOUEE.strip())
        valeurs.add(redite)
    if len(valeurs) != 1:
        raise ValueError("les tranches ne disent pas la même : %s" % " ; ".join(sorted(valeurs)))
    partie = valeurs.pop()
    derniere, fin = partie.split(",")
    lignes = V.lire(os.path.join(ch, t["2-assembler"][0]), ["periode_fin", "frontiere_70_30"])
    fins, frontieres = ({l[c] for l in lignes} for c in ("periode_fin", "frontiere_70_30"))
    if fins != {fin} or not all(derniere < f for f in frontieres):
        raise ValueError("%s ne s'accorde pas avec les résultats assemblés (fin des achats %s, frontière 70/30 %s)"
                         % (partie, sorted(fins), sorted(frontieres)))
    if a_demander:
        V.temoigner(ch, TEMOIN_DE_LA_PARTIE, "e2/sortie_partie.txt")
    return partie


def ajouter_la_fiche(racine, sid, essai, v):
    """Ajoute au registre de la copie la fiche de la version `v` (ligne du tri), une fois, MARQUÉE.

    ① RÔLE — Écrire la fiche que le juge lira pour la version retenue.
    ② CONTEXTE D'APPEL — `faire`, à l'étape juger, juste avant de lancer le juge.
    ③ ENTRÉE — `racine` : la copie ; `sid`, `essai` : exemple réel C5E10-OBS-V1, E01 ; `v` : une ligne du fichier trié
      ③ (id_version, tp, sl, horizon, univers).
    ④ CONDITIONS D'ENTRÉE — la racine ne porte pas .git (vérifié par `main`) ; le registre porte une ligne de `sid`.
    ⑤ SORTIE — aucune.
    [rend: rien]
    ⑥ TRAITEMENT — ① la dernière ligne de la stratégie (décision n°83 : la dernière ligne d'un identifiant fait foi) ·
      ② huit cases changées : id, tp, sl, horizon, univers, etat_vie, statut, et LA MARQUE DE MOULINETTE
      (CONTRATS.COLONNE_DE_LA_MARQUE_DE_MOULINETTE ← « MARQUE_DE_MOULINETTE <STRATÉGIE> <ESSAI> ») · ③ rien si la
      dernière ligne de la version est déjà celle-là (M2) · ④ sinon, une ligne ajoutée, fin de ligne du fichier gardée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-921 (décision de Jean-Luc du 19-11-2026 à 12h31) : la porte du juge reconnaît une version à cette
      marque, écrite ici et nulle part à la main.
    ⑨ CE QUI CLOCHE — voir ⑨ ① de l'en-tête : un geste de fichier reste ici, hors des programmes de la moulinette.
    ⑩ EFFET — écrit (ajoute une ligne) au registre de la copie.
    ⑪ TERMINAISON — rend la main ; lève IndexError si le registre n'a aucune ligne de `sid` (`main` la convertit en
      code 2).
    [sort: non]
    """
    reg = os.path.join(racine, REG)
    with open(reg, "rb") as fh:
        octets = fh.read()
    lignes = list(csv.reader(io.StringIO(octets.decode("utf-8-sig"), newline="")))
    ent = lignes[0]
    neuve = list([l for l in lignes[1:] if l and l[ent.index("id")] == sid][-1])
    import COMMUN   # un seuil de 100 % ou plus garde sa valeur dans la fiche (02-12-2026, A-1150)
    for col, val in (("id", v["id_version"]), ("tp", COMMUN.seuil_de_version_pour_la_fiche(v["tp"])),
                     ("sl", COMMUN.seuil_de_version_pour_la_fiche(v["sl"])), ("horizon", v["horizon"]),
                     ("univers", v["univers"]), ("etat_vie", "LABO"),
                     ("statut", "ESSAI (A-919) : version retenue par la moulinette, copie jetable"),
                     (C.COLONNE_DE_LA_MARQUE_DE_MOULINETTE, "%s %s %s" % (C.MARQUE_DE_MOULINETTE, sid, essai)),
                     # le signal de CETTE version (A-542, 25-12-2026) ; sans lui, le juge jouerait celui de la mère
                     # et son achat à prix fixé (A-1666, 27-12-2026)
                     *((c, v[c]) for c in ("reglages_signal", "entree") if c in v)):
        neuve[ent.index(col)] = val
    deja = [l for l in lignes[1:] if l and l[ent.index("id")] == v["id_version"]]
    if deja and deja[-1] == neuve:
        return
    with open(reg, "a", encoding="utf-8", newline="") as fh:
        csv.writer(fh, lineterminator="\r\n" if octets.endswith(b"\r\n") else "\n").writerow(neuve)


def versions_de_l_envoi(ch, t):
    """Rend les versions que l'examen final juge : TOUTES celles que le tri ③ a retenues, dans l'ordre du tri.

    ① RÔLE — Dire, à UN endroit, quelles versions partent à l'examen final (l'envoi).
    ② CONTEXTE D'APPEL — `motifs_du_verdict` (la garde) et `faire_le_verdict` (l'appel de la porte), une fois chacun.
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `t` : ses témoins (`V.temoins`). Exemple réel : la chaîne
      CHAINE_IND-001-RETEST_E01, dont le tri ③ témoigné est e3/TRI_IND-001-RETEST_E01.csv.
    ④ CONDITIONS D'ENTRÉE — le témoin « 3-trier » est au journal (exigé par la garde, `V.motifs` avec EXIGEES).
    ⑤ SORTIE — UNE valeur : la liste des identifiants (colonne `id_version` du tri), telle qu'écrite, ordre du tri.
      [rend: 1]
    ⑥ TRAITEMENT — `V.lire` du fichier témoigné « 3-trier », colonne `id_version` exigée.
    ⑦ UNITÉ — des versions.
    ⑧ POURQUOI — UNE SEULE SOURCE (R-708 : deux implémentations d'une même chose divergent toujours) : le tri ③
      témoigné. La règle « toutes les retenues » est celle de Jean-Luc : « rejouer TOUTES les sélectionnées sur les
      30 % » (méthode du 14-11-2026 à 14h39, A-775) et R-505 v2, étape 4 : « partent au juge TOUTES les versions
      bonnes sur les 70 % — leur nombre est le résultat des critères, jamais un chiffre fixé » ; c'est aussi ce que
      la porte exige (`JUGER_UNE_FICHE._refus_de_l_envoi` ② : l'envoi porte TOUTES les versions de la marque) et ce
      que le lanceur fait à ④ (`LANCER_UNE_STRATEGIE.juger_les_retenues`). Ce qui N'EST PAS décidé (A-775, EN COURS) :
      les CRITÈRES du tri ③ eux-mêmes (TRIER_LES_VARIANTES) — question nommée dans la note de livraison.
    ⑨ CE QUI CLOCHE — Le choix de la version que ④ examine reste donné par l'appelant de « juger » (⑨ ① de `faire`) :
      la garde exige seulement que CHAQUE retenue ait son témoin ④.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible (fichier illisible).
      [sort: non]
    """
    return [r["id_version"] for r in V.lire(os.path.join(ch, t[FAITE["trier"]][0]), ["id_version"])]


def tentatives_du_verdict(t):
    """Rend (tentatives, closes sans regard) : les numéros des tentatives d'examen final écrites au journal.

    ① RÔLE — Lire au journal combien de fois l'examen final a été tenté, et lesquelles se sont closes SANS regard.
    ② CONTEXTE D'APPEL — `motifs_du_verdict`, `faire_le_verdict`.
    ③ ENTRÉE — `t` : les témoins de la chaîne (`V.temoins`). Exemple : {« 5-tentative-1 », « 5-sans-regard-1 »} → ([1], [1]).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste triée des numéros de tentative ; la liste triée des numéros clos sans regard.
      [rend: 2]
    ⑥ TRAITEMENT — chaque témoin de la forme TEMOIN_D_UNE_TENTATIVE (ou TEMOIN_SANS_REGARD) dont le numéro est écrit
      en chiffres ASCII sans zéro de tête ; tout autre nom est ignoré.
    ⑦ UNITÉ — des numéros de tentative.
    ⑧ POURQUOI — Le regard unique est un acte grave (R-505 ③, décision de Jean-Luc du 31-10-2026 à 19h46 : « ne regarder
      qu'une seule fois les années d'examen ») : une tentative est ÉCRITE AVANT d'appeler la porte, pour qu'une coupure
      (délai, panne, machine éteinte) ne laisse jamais croire qu'aucun regard n'a eu lieu.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — aucun.
    ⑪ TERMINAISON — rend la main.
      [sort: non]
    """
    def numeros(forme):
        """Rend les numéros des témoins d'une forme.

        ① RÔLE — Lire, au journal, les numéros d'une forme de témoin.
        ② CONTEXTE D'APPEL — `tentatives_du_verdict`, deux fois.
        ③ ENTRÉE — `forme` : TEMOIN_D_UNE_TENTATIVE ou TEMOIN_SANS_REGARD (exemple : « 5-tentative-%d »).
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : la liste triée des entiers.
          [rend: 1]
        ⑥ TRAITEMENT — le préfixe avant « %d » ; les témoins qui le portent, suivis de chiffres ASCII sans zéro de tête.
        ⑦ UNITÉ — des numéros de tentative.
        ⑧ POURQUOI — une seule graphie par nombre (L-10 du RELU Cowork du 25-11-2026).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — aucun.
        ⑪ TERMINAISON — rend la main.
          [sort: non]
        """
        tete = forme.split("%d")[0]
        return sorted(int(e[len(tete):]) for e in t if e.startswith(tete) and e[len(tete):].isascii()
                      and e[len(tete):].isdigit() and e[len(tete):] == str(int(e[len(tete):])))
    return numeros(TEMOIN_D_UNE_TENTATIVE), numeros(TEMOIN_SANS_REGARD)


def motifs_du_verdict(ch, t):
    """Rend les motifs de refus de l'étape ⑤ « verdict » (vide : l'examen final peut être lancé).

    ① RÔLE — LA GARDE PROPRE À L'EXAMEN FINAL, en plus de celle de toute étape (`V.motifs` : les témoins de préparer à
      trier présents, et TOUS les fichiers témoignés intacts, ceux de juger compris).
    ② CONTEXTE D'APPEL — `main`, avant `faire`, quand l'étape est « verdict ».
    ③ ENTRÉE — `ch` : le dossier de la chaîne ; `t` : ses témoins.
    ④ CONDITIONS D'ENTRÉE — `V.motifs` n'a rien rendu (le tri est témoigné et intact).
    ⑤ SORTIE — UNE valeur : une liste de phrases.
      [rend: 1]
    ⑥ TRAITEMENT — ① un verdict déjà inscrit (témoin TEMOIN_DU_VERDICT) → refus : l'envoi a déjà eu son regard unique ·
      ② une tentative sans clôture (témoin « 5-tentative-n » sans « 5-sans-regard-n ») → refus : un regard a pu être
      dépensé, Jean-Luc décide · ③ aucune version retenue au tri → refus : rien à examiner · ④ une version retenue sans
      son témoin ④ « 4-juger-<version> » (comparé après `V.norme`) → refus, les versions nommées : l'examen final suit
      l'entraînement entier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1375 (Jean-Luc, 10-12-2026 à 13h01) : l'examen final suit l'étape ④ ; R-505 ③ (Jean-Luc, 31-10-2026
      à 19h46 : « ne regarder qu'une seule fois les années d'examen ») : UNE fois par envoi ; A-919 (19-11-2026, le
      juge lancé sans ① ② ③) : aucune étape ne se saute.
    ⑨ CE QUI CLOCHE — ① La garde protège de l'ERREUR, pas d'un agent qui réécrirait le journal (même limite que
      `V.motifs`, ⑨ ② de VERIFIER_LA_CHAINE). ② Une tentative close « sans regard » est rouverte sans décision : c'est
      voulu, la porte n'a rien inscrit (elle l'a dit dans son rendu). ③ Une tentative tombée AVANT le regard par une
      exception (pas par un refus rendu) reste ouverte : relance refusée, le côté strict.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible (tri illisible).
      [sort: non]
    """
    m = []
    if TEMOIN_DU_VERDICT in t:
        m.append("l'examen final de cet envoi a déjà rendu son verdict (témoin %s → %s) : le regard unique est dépensé "
                 "(R-505 ③, « ne regarder qu'une seule fois les années d'examen ») — une relance est refusée"
                 % (TEMOIN_DU_VERDICT, t[TEMOIN_DU_VERDICT][0]))
    tentees, closes = tentatives_du_verdict(t)
    ouvertes = [n for n in tentees if n not in closes]
    if ouvertes:
        m.append("tentative(s) d'examen final %s sans verdict ni clôture « sans regard » au journal : la porte a pu "
                 "inscrire le regard unique avant de tomber (délai, panne) — relance refusée, la décision revient à "
                 "Jean-Luc (R-505 ③)" % ", ".join(TEMOIN_D_UNE_TENTATIVE % n for n in ouvertes))
    retenues = versions_de_l_envoi(ch, t)
    if not retenues:
        m.append("aucune version retenue par le tri ③ (%s) : rien à envoyer à l'examen final" % t[FAITE["trier"]][0])
    sans_quatre = [v for v in retenues if not any(V.norme(e) == V.norme("4-juger-%s" % v) for e in t)]
    if sans_quatre:
        m.append("l'examen final suit l'entraînement ENTIER (A-1375) : l'étape ④ n'a pas examiné %d version(s) retenue(s)"
                 " — %s (lancer « juger <version> » pour chacune)" % (len(sans_quatre), ", ".join(sans_quatre)))
    return m


def ecarts_de_la_chaine_du_depot(ch, depot, sid, essai):
    """Rend les écarts entre la chaîne de la copie (l'entraînement) et celle que le dépôt jugé porte (vide : la même).

    ① RÔLE — Garantir que l'examen final juge la chaîne même qui a été entraînée, AVEC LES MÊMES COURS.
    ② CONTEXTE D'APPEL — `faire_le_verdict`, avant d'écrire la tentative.
    ③ ENTRÉE — `ch` : la chaîne de la copie ; `depot` : la racine du dépôt jugé (absolue) ; `sid`, `essai`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de phrases.
      [rend: 1]
    ⑥ TRAITEMENT — ① le dossier de la chaîne sous `depot` (`V.dossier`) et son journal ; absents → un écart · ② pour
      chaque témoin de la copie dont l'étape est dans `V.ORDRE`, est TEMOIN_DES_COURS ou une tranche « 2-tranche-<k> » :
      le même (fichier, empreinte sha256) au journal du dépôt, sinon un écart nommé · ③ le fichier des cours de la
      chaîne du dépôt est à l'empreinte de son témoin (`V.sha`), sinon un écart.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1375 : « avec LES MÊMES COURS QUE LA MOULINETTE (témoin « 0-cours-de-la-chaine ») » ; A-1076 (le
      26-11-2026, IND-001-RETEST, déclarée 2000-2026, jouée sur 742 séances du fichier maître) ; cause 7 du test
      d'arrivée (A-1372, 10-12-2026 : la porte lisait un fichier commençant en 2024, 0 séance d'examen). La porte lit
      les cours au journal de la chaîne DU DÉPÔT (`JUGER_UNE_FICHE._cours_de_la_porte`) : celui-ci doit être celui de
      la copie. La chaîne arrive au dépôt par J1PREP (programmes/PREPARER_J1PREP.py, A-1200), qui la recopie sauf
      l'assemblé des séries.
    ⑨ CE QUI CLOCHE — ① Les témoins ④ (« 4-juger-… ») ne sont pas comparés : J1PREP peut avoir posé la chaîne avant ④.
      ② « 2-assembler » est comparé par son empreinte seulement : J1PREP ne pose pas l'assemblé des séries, mais
      le fichier de résultats assemblé (témoigné) est posé.
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible (journal illisible).
      [sort: non]
    """
    chd = V.dossier(depot, sid, essai)
    if not os.path.exists(os.path.join(chd, V.JOURNAL)):
        return ["le dépôt jugé %s ne porte pas la chaîne %s (journal absent) : J1PREP ne l'y a pas posée (A-1200)"
                % (depot, os.path.relpath(chd, depot))]
    tc, td, e = V.temoins(ch), V.temoins(chd), []
    for nom in sorted(tc):
        if nom in V.ORDRE or nom == TEMOIN_DES_COURS or nom.startswith("2-tranche-"):
            if td.get(nom) != tc[nom]:
                e.append("témoin %s : copie %s, dépôt %s" % (nom, tc[nom][0] + " " + tc[nom][1][:12],
                                                             (td[nom][0] + " " + td[nom][1][:12]) if nom in td
                                                             else "ABSENT"))
    if TEMOIN_DES_COURS in td and V.sha(os.path.join(chd, td[TEMOIN_DES_COURS][0])) != td[TEMOIN_DES_COURS][1]:
        e.append("le fichier des cours de la chaîne du dépôt a changé depuis son témoin")
    return e


def faire_le_verdict(racine, sid, essai, ch, depot, porte):
    """L'étape ⑤ « verdict » : appelle UNE fois la porte du juge sur l'envoi ; rend le code de l'étape.

    ① RÔLE — L'EXAMEN FINAL (la porte R-505, programmes/JUGER_UNE_FICHE.py, `juger_un_envoi` : le regard UNIQUE sur les
      30 % jamais vus) à la suite de l'ENTRAÎNEMENT (la moulinette, ⓪ à ④, sur les 70 % les plus anciens).
    ② CONTEXTE D'APPEL — `faire`, à l'étape verdict, après `main` (garde `V.motifs` à EXIGEES["verdict"], puis
      `motifs_du_verdict`) ; programmes/LANCER_UNE_STRATEGIE.py l'enchaîne après ④ quand il connaît le dépôt jugé.
    ③ ENTRÉE — `racine` : la copie de l'entraînement ; `sid`, `essai` : exemple réel IND-001-RETEST, E01 ; `ch` : sa
      chaîne ; `depot` : la racine du dépôt jugé — un dépôt git sur la branche principale, où J1PREP a posé la chaîne,
      les fiches marquées, les relevés des séries et les déclarations des versions (A-1200) ; `porte` : le chemin de
      la porte du juge, relatif au dépôt (« programmes/JUGER_UNE_FICHE.py », écrit dans la branche « verdict » de
      `faire`, où la carte du circuit le lit — programmes/FABRIQUER_LA_CARTE_DU_CIRCUIT.py).
    ④ CONDITIONS D'ENTRÉE — la garde a passé (témoins ⓪ à ④ intacts, aucun verdict, aucune tentative ouverte).
    ⑤ SORTIE — UNE valeur : 0 un verdict est rendu sous un regard inscrit (témoin TEMOIN_DU_VERDICT) · 1 refus : dépôt
      sans .git, chaîne du dépôt autre que celle de la copie, envoi refusé par la porte AVANT tout regard (tentative
      close « sans regard », relance permise), ou porte tombée (tentative OUVERTE, relance refusée).
      [rend: 1]
    ⑥ TRAITEMENT — ① `depot` porte .git et `porte` sous lui, sinon refus · ② `ecarts_de_la_chaine_du_depot`, sinon refus · ③ la tentative
      n (= la dernière + 1) écrite AVANT l'appel : `e5/tentative_<n>.txt` (versions, dépôt, cas, heure) et son témoin
      TEMOIN_D_UNE_TENTATIVE · ④ PROGRAMME_DU_VERDICT par `lancer`, dans `depot`, borné par DELAI_DU_VERDICT, sortie
      `e5/verdict_<n>.json` · ⑤ code 0 et un regard dans la sortie → témoin TEMOIN_DU_VERDICT sur ce fichier, 0 ·
      ⑥ code 0 sans regard (l'envoi refusé avant le regard, ou une exception de la porte tombée AVANT tout
      préenregistrement, issue « aucun regard ») → `e5/sans_regard_<n>.txt` et son témoin TEMOIN_SANS_REGARD, 1 ·
      ⑥bis code 3, issue « regard dépensé » ou « regard incertain » → la ligne « REGARD UNIQUE DÉPENSÉ SANS VERDICT »
      (ou « PEUT-ÊTRE DÉPENSÉ ») affichée, tentative ouverte, 1 · ⑦ sinon (sortie absente, code et issue en désaccord)
      → rien de plus : la tentative reste ouverte, 1.
    ⑦ UNITÉ — secondes (le délai).
    ⑧ POURQUOI — A-1375 (décision de Jean-Luc du Jeu 10-12-2026 à 13h01, « 1 et explication partout ou necessaire en
      autoportant total ») : « dès que la moulinette a fini, le juge est lancé automatiquement, sur les mêmes cours.
      Toute stratégie suit ce chemin, toujours le même ». LE TROU CONSTATÉ le même jour : aucun programme du circuit
      n'appelait la porte ; une stratégie traversait l'entraînement sans jamais passer l'examen. ENTRAÎNEMENT ET
      EXAMEN FINAL : la moulinette choisit les réglages sur les 70 % et ne rend PAS de verdict ; la porte juge sur les
      30 %, UNE fois (R-505 ③), et rend le verdict.
    ⑨ CE QUI CLOCHE — ① Le dépôt jugé est DONNÉ par l'appelant. Depuis A-1377 ③ (Jean-Luc, 10-12-2026 à 17h33),
      J1PREP n'est plus fait à la main : le lanceur muni de --depot= le pose par programmes/POSER_J1PREP_SUR_MAIN.py
      (ses contrôles, commit, poussée sur la branche principale) juste avant d'appeler cette étape ; appelée à la
      main, l'étape suppose J1PREP déjà posé et le vérifie (`ecarts_de_la_chaine_du_depot`). ② Le code jugé est celui du dépôt, pas celui de la copie. ③ DELAI_DU_VERDICT n'est pas mesuré.
      ④ Le résumé JSON garde verdict, motif, premier contrôle bloquant, regard, refus, raisons ; le verdict complet est
      celui que la porte inscrit (verdicts/ de la branche des regards, A-1341).
    ⑩ EFFET — écrit sous `ch/e5/` et au journal de la chaîne ; la porte inscrit et pousse son regard et son verdict sur
      la branche des regards du dépôt jugé.
    ⑪ TERMINAISON — rend la main ; lève V.Impossible au-delà de DELAI_DU_VERDICT (`lancer` tue le processus ; la
      tentative reste ouverte) ; un appel de git ou du module de signal dans la porte peut ne pas revenir avant ce délai.
      [sort: non]
    """
    import json
    from datetime import datetime
    from zoneinfo import ZoneInfo
    if not os.path.isdir(os.path.join(depot, ".git")):
        print("REFUS ⑤ : le dépôt jugé %s n'est pas un dépôt git — la porte du juge exige la branche principale et un "
              "arbre propre (JUGER_UNE_FICHE._head_est_la_branche) ; la chaîne y arrive par J1PREP (A-1200)" % depot)
        return 1
    if not os.path.isfile(os.path.join(depot, porte)):
        print("REFUS ⑤ : la porte du juge %s est absente du dépôt jugé %s" % (porte, depot))
        return 1
    ecarts = ecarts_de_la_chaine_du_depot(ch, depot, sid, essai)
    if ecarts:
        print("REFUS ⑤ : le dépôt jugé ne porte pas la chaîne entraînée — l'examen final se fait sur les MÊMES cours et "
              "la MÊME chaîne que l'entraînement (A-1375, A-1076) :\n  %s" % "\n  ".join(ecarts))
        return 1
    t = V.temoins(ch)
    versions = versions_de_l_envoi(ch, t)
    tentees, _closes = tentatives_du_verdict(t)
    n = (tentees[-1] + 1) if tentees else 1
    os.makedirs(os.path.join(ch, "e5"), exist_ok=True)
    rel_t, rel_v = "e5/tentative_%d.txt" % n, "e5/verdict_%d.json" % n
    with open(os.path.join(ch, rel_t), "w", encoding="utf-8") as fh:
        fh.write("TENTATIVE %d D'EXAMEN FINAL (A-1375) — %s\ndépôt jugé : %s\ncas : %s\nversions : %s\n" % (
            n, datetime.now(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%d %Hh%M:%S"), depot, CAS_DE_LA_MOULINETTE,
            json.dumps(versions, ensure_ascii=False)))
    V.temoigner(ch, TEMOIN_D_UNE_TENTATIVE % n, rel_t)
    print("EXAMEN FINAL — tentative %d : %d version(s) envoyée(s) à la porte R-505, dépôt %s" % (n, len(versions), depot))
    code = lancer(depot, ch, "e5/sortie_%d" % n, "-c", PROGRAMME_DU_VERDICT, porte, sid, essai, CAS_DE_LA_MOULINETTE,
                  json.dumps(versions), os.path.join(ch, rel_v), delai=DELAI_DU_VERDICT)
    sortie = None
    if code in (0, 3) and os.path.exists(os.path.join(ch, rel_v)):
        with open(os.path.join(ch, rel_v), encoding="utf-8") as fh:
            sortie = json.load(fh)
    if sortie is None or (code == 3) != (sortie.get("issue") in ("regard dépensé", "regard incertain")):
        print("ÉCHEC ⑤ : la porte n'a rien rendu (code %d, sortie e5/sortie_%d.txt) — la tentative %d reste OUVERTE : "
              "le regard unique a pu être inscrit ; relance refusée, la décision revient à Jean-Luc" % (code, n, n))
        return 1
    if sortie.get("issue") in ("regard dépensé", "regard incertain"):
        print("REGARD UNIQUE %s SANS VERDICT — tentative %d (%s ; %s) : la porte a inscrit l'échec quand elle l'a pu "
              "(registre des essais du dépôt jugé) ; la tentative reste OUVERTE, relance refusée, la décision revient à "
              "Jean-Luc (R-505 ③)" % ("DÉPENSÉ" if sortie["issue"] == "regard dépensé" else "PEUT-ÊTRE DÉPENSÉ", n,
                                      sortie.get("exception"), " | ".join(sortie.get("notes") or [])[:600]))
        return 1
    if not sortie.get("regard"):
        refus = sorted({str((x or {}).get("refus") or "") for x in sortie.get("rendus", {}).values()} - {""})
        refus += ["exception avant tout regard : %s" % sortie["exception"]] if sortie.get("exception") else []
        with open(os.path.join(ch, "e5/sans_regard_%d.txt" % n), "w", encoding="utf-8") as fh:
            fh.write("TENTATIVE %d CLOSE SANS REGARD : la porte a refusé l'envoi avant tout regard ; rien n'est inscrit"
                     "\n%s\n" % (n, "\n".join(refus) or json.dumps(sortie.get("rendus"), ensure_ascii=False)[:2000]))
        V.temoigner(ch, TEMOIN_SANS_REGARD % n, "e5/sans_regard_%d.txt" % n)
        print("REFUS ⑤ AVANT TOUT REGARD (la porte n'a rien inscrit ; une relance est permise après réparation) :\n  %s"
              % "\n  ".join(refus or ["voir %s" % rel_v]))
        return 1
    V.temoigner(ch, TEMOIN_DU_VERDICT, rel_v)
    print("EXAMEN FINAL RENDU — regard %s ; verdicts : %s" % (sortie["regard"], rel_v))
    return 0


def faire(racine, sid, essai, etape, args, maitre=False):
    """Fait une étape de la chaîne ; rend son code.

    ① RÔLE — L'aiguillage : lancer le programme de l'étape, puis écrire son témoin s'il a rendu 0.
    ② CONTEXTE D'APPEL — `main`, une fois, après la garde.
    ③ ENTRÉE — `racine`, `sid`, `essai` ; `etape` : preparer, decliner, jouer, assembler, trier, juger, verdict ou
      declarer ; `args` : (k, N) pour jouer, (id_version,) pour juger, (dépôt jugé,) pour verdict, (texte,) pour
      declarer, vide sinon ; `maitre` : l'option
      « --cours-du-maitre » (preparer seulement).
    ④ CONDITIONS D'ENTRÉE — la garde de `main` (`V.motifs`) n'a rien rendu.
    ⑤ SORTIE — UNE valeur : 0 l'étape a tenu, 1 le programme de l'étape a échoué ou la tranche est déjà jouée ; à
      verdict, le code de `faire_le_verdict`.
      [rend: 1]
    ⑥ TRAITEMENT — selon l'étape : preparer (e0, le tableau validé recopié dans valide/, et LES COURS DE LA CHAÎNE
      fixés, `ecrire_les_cours`) · decliner (e1, et le témoin de résultats recopié s'il existe) · jouer (une tranche,
      e2, avec `options_de_cours`, puis la ligne « COURS LUS » affichée) · assembler (e2, avec `options_de_cours` :
      JOUER refuse une tranche jouée sur d'autres cours) · trier (e3) · juger (la fiche ajoutée au registre, MARQUÉE,
      le relevé des morceaux de séries de la chaîne posé pour elle au chemin du contrat — lot SERIESK, A-1294 —, puis le juge sur cette fiche avec `options_de_cours`, e4) · verdict (`faire_le_verdict`, e5 : l'EXAMEN
      FINAL, A-1375 ; il écrit lui-même ses témoins) · declarer (`V.declarer_la_famille`, une
      fois : une seconde déclaration ne change rien et le dit) ; le témoin au journal après un code 0.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-919 : une étape n'existe pour la suite que si son témoin est écrit, et il ne l'est qu'après réussite.
      A-1375 : l'examen final (⑤) est une étape de la chaîne, gardée comme les autres.
    ⑨ CE QUI CLOCHE — ① la version jugée à ④ est donnée par l'appelant (A-775 non décidée) ; à ⑤, ce sont TOUTES les
      retenues du tri (`versions_de_l_envoi`) · ② l'étape juger se relance
      tant que son témoin n'existe pas, et peut se relancer après : deux lignes « 4-juger-… » au journal, la dernière
      fait foi (M1 du relecteur du 19-11-2026, consigné).
    ⑩ EFFET — écrit sous le dossier de la chaîne ; juger ajoute au plus une ligne au registre de la copie.
    ⑪ TERMINAISON — rend la main, ou lève V.Impossible (délai, témoin impossible) ; chaque programme lancé est borné
      par `lancer`.
    [sort: non]
    """
    ch = V.dossier(racine, sid, essai)
    t = V.temoins(ch)
    variables, comb = "VARIABLES_DE_DECLINAISON_%s_%s.csv" % (sid, essai), "COMBINATOIRE_%s_%s.csv" % (sid, essai)
    if etape == "declarer":
        print("DÉCLARATION DE FAMILLE %s : %s" % ("écrite" if V.declarer_la_famille(ch, args[0]) else
                                                 "déjà au journal, inchangée (la première fait foi)",
                                                 open(os.path.join(ch, V.FICHIER_DE_FAMILLE), encoding="utf-8").read().strip()))
    elif etape == "preparer":
        for d in ("e0", "valide"):
            os.makedirs(os.path.join(ch, d))
        if lancer(racine, ch, "e0/sortie", "programmes/PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES.py", REG,
                  sid, "donnees/combinatoires/VOISINAGE.csv", essai, os.path.join(ch, "e0")):
            return 1
        shutil.copyfile(os.path.join(racine, "donnees/combinatoires", variables), os.path.join(ch, "valide", variables))
        ecrire_les_cours(ch, maitre)
        print("COURS DE LA CHAÎNE : %s" % (" ".join(options_de_cours(ch)) or MOT_DU_MAITRE))
        V.temoigner(ch, "0-variables-validees", "valide/" + variables)
        V.temoigner(ch, "0-proposition", "e0/" + variables)
    elif etape == "decliner":
        os.makedirs(os.path.join(ch, "e1"))
        if lancer(racine, ch, "e1/sortie", "programmes/DECLINER_LES_STRATEGIES.py", REG,
                  os.path.join(ch, t["0-variables-validees"][0]), os.path.join(ch, "e1")):
            return 1
        tem = "TEMOIN_RESULTATS_%s_%s.csv" % (sid, essai)
        if os.path.exists(os.path.join(racine, "donnees/combinatoires", tem)):
            shutil.copyfile(os.path.join(racine, "donnees/combinatoires", tem), os.path.join(ch, "e1", tem))
            V.temoigner(ch, "1-temoin-de-resultats", "e1/" + tem)
        V.temoigner(ch, "1-decliner", "e1/" + comb)
    elif etape == "jouer":
        k, n = args
        if "2-tranche-%s" % k in t:
            print("REFUS : la tranche %s est déjà jouée" % k)
            return 1
        os.makedirs(os.path.join(ch, "e2"), exist_ok=True)
        code = lancer(racine, ch, "e2/sortie_%s" % k, "programmes/JOUER_LES_VERSIONS.py", ".",
                      os.path.join(ch, t["1-decliner"][0]), os.path.join(ch, "e2", "tranche_%s.csv" % k),
                      "--tranche=%s/%s" % (k, n), *options_de_cours(ch),
                      # lot R3A (A-1197, E2-5) : le figé des types de marché est celui que nomme la déclaration de la
                      # mère, la case que le juge lit ; sans case, JOUER refuse (DÉLÉGUÉ — À REVOIR PAR JEAN-LUC)
                      C.OPTION_TYPES_DE_LA_DECLARATION, delai=DELAI_DE_JOUER)
        afficher_les_cours_lus(ch, "e2/sortie_%s" % k)
        if code == C.CODE_RESULTAT_AUCUNE_OPERATION:   # E1-D5 (02-12-2026) : un résultat nommé, pas une panne
            print("RÉSULTAT : AUCUNE OPÉRATION — la fiche ne produit aucune opération dans la partie de réglage ; la "
                  "chaîne de %s s'arrête là, la fiche est au fichier des mises à part (%s)" % (sid, C.FICHES_MISES_A_PART))
            return code
        if code:
            return 1
        V.temoigner(ch, "2-tranche-%s" % k, "e2/tranche_%s.csv" % k)
    elif etape == "assembler":
        noms = sorted((e for e in t if e.startswith("2-tranche-")), key=lambda e: int(e[len("2-tranche-"):]))
        if lancer(racine, ch, "e2/sortie_assembler", "programmes/JOUER_LES_VERSIONS.py", "--assembler",
                  os.path.join(ch, t["1-decliner"][0]), os.path.join(ch, "e2", "RESULTATS_%s_%s.csv" % (sid, essai)),
                  *[os.path.join(ch, t[e][0]) for e in noms], *options_de_cours(ch)):
            return 1
        V.temoigner(ch, "2-assembler", "e2/RESULTATS_%s_%s.csv" % (sid, essai))
    elif etape == "trier":
        os.makedirs(os.path.join(ch, "e3"))
        if lancer(racine, ch, "e3/sortie", "programmes/TRIER_LES_VARIANTES.py", ".",
                  os.path.join(ch, "e3", "TRI_%s_%s.csv" % (sid, essai)), os.path.join(ch, t["2-assembler"][0])):
            return 1
        V.temoigner(ch, "3-trier", "e3/TRI_%s_%s.csv" % (sid, essai))
    elif etape == "verdict":    # ⑤ L'EXAMEN FINAL (A-1375) : ses témoins sont écrits par `faire_le_verdict` lui-même
        return faire_le_verdict(racine, sid, essai, ch, os.path.abspath(args[0]), "programmes/JUGER_UNE_FICHE.py")
    else:   # juger : la garde a déjà dit que la version est parmi les retenues ; le juge le revérifie lui-même
        ident = args[0]
        retenue = [r for r in V.lire(os.path.join(ch, t["3-trier"][0])) if V.norme(r["id_version"]) == V.norme(ident)]
        ajouter_la_fiche(racine, sid, essai, retenue[0])
        # LES SÉRIES QUOTIDIENNES DES VERSIONS ENVOYÉES AU JUGE (lot SERIESK, 28-11-2026 ; A-1082) : depuis A-1294
        # (05-12-2026 ; superviseur R-759, §1 point 4), le chemin du contrat porte le RELEVÉ des morceaux de séries de la
        # chaîne (les séries à côté des tranches), écrit par LA fonction que PREPARER_J1PREP appelle aussi (R-708) ;
        # avant, l'assemblé y était recopié. Jamais refaites ; un morceau absent ou mal formé → refus.
        import COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE as KR
        try:
            KR.ecrire_le_releve_des_morceaux(racine, ch, [ident])
        except (ValueError, OSError) as e:
            print("REFUS ④ : séries quotidiennes des tranches en morceaux impossibles à relever (%s) — k par "
                  "ressemblance incalculable" % e)
            return 1
        # ④ SUR LA PARTIE DE RÉGLAGE SEULE (avis d'expert du 18-12-2026, cas (b), décision de Jean-Luc du 18-12-2026 à
        # 13h14 : « 1 », plan de l'expert) : lancé sur les 20 ans, le juge lisait les années d'examen sans reçu et
        # levait RegardNonInscrit (R-505 ③) pour toute fiche qui les couvre — toute vraie stratégie jouée sur les
        # 20 ans tombait ici depuis A-1076. Les bornes sont celles que JOUER a passées au juge, dites par sa ligne
        # CONTRATS.LIGNE_DE_LA_PARTIE_JOUEE : une seule source (R-708). Absentes ou en désaccord → refus.
        try:
            partie = partie_de_reglage_jouee(racine, ch, t)
        except ValueError as e:
            print("REFUS ④ : partie de réglage jouée : %s — le juge ne peut pas être lancé sans lire les années d'examen" % e)
            return 1
        os.makedirs(os.path.join(ch, "e4"), exist_ok=True)
        if lancer(racine, ch, "e4/juge_%s" % ident, "programmes/JUGE_DES_STRATEGIES.py", racine, ident,
                  *options_de_cours(ch), C.OPTION_DE_LA_PARTIE_DE_REGLAGE + partie, delai=580):
            print("REFUS ④ : le juge a échoué — aucun témoin ④ n'est écrit")
            return 1
        V.temoigner(ch, "4-juger-%s" % ident, "e4/juge_%s.txt" % ident)
    return 0


def main(argv):
    """Rend le code de sortie de la ligne de commande.

    ① RÔLE — Lire les arguments, refuser un dépôt, garder, aiguiller.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` : exemple réel `[…, "/dev/shm/x/depot", "C5E10-OBS-V1", "E01", "jouer", "0", "5"]` ; l'option
      « --cours-du-maitre », à preparer seulement, n'importe où après le programme.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : 0 l'étape a tenu · 1 refus · 2 usage faux, racine avec .git, ou contrôle impossible
      (R-734).
    [rend: 1]
    ⑥ TRAITEMENT — ⓪ l'option « --cours-du-maitre » ôtée de la ligne, refusée (usage, 2) hors de preparer ou écrite
      deux fois · ① arguments (nombre, étape connue ; pour « jouer » : k et N entiers ASCII écrits sans zéro de tête,
      0 ≤ k < N — L-10 et L-7 du RELU Cowork du 25-11-2026) · ② .git refusé (A-861) · ②bis l'étape de calcul hors
      de GitHub sans accord au BACKLOG est refusée (`motif_hors_github`, code 1, rien n'est écrit ; lot P, A-1696) · ③ garde :
      `V.motifs` exige les témoins des étapes précédentes (et, à juger, la garde de famille), une étape déjà faite est
      refusée, et « jouer k N » est refusé si les tranches déjà jouées sont d'un autre découpage (`V.decoupage_mele`)
      ; à decliner et à jouer, `liste_commune_incomplete` (A-1696) ; à verdict, `motifs_du_verdict` (④ fait pour chaque retenue, aucun verdict, aucune tentative ouverte) · ④ `faire` · ⑤ les erreurs de fichier et de contrôle converties en code 2.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-919 : la chaîne ⓪ ① ② ③ ④ ne se saute pas ; A-1375 : ⑤ non plus, et une seule fois. L-10 du RELU Cowork du 25-11-2026 (14h20) : `k` était
      le TEXTE de l'argument ; « jouer 0 3 » puis « jouer 00 3 » écrivaient deux témoins (2-tranche-0, 2-tranche-00),
      la tranche 0 jouée deux fois, puis l'assemblage refusait et la chaîne était perdue (cas B2). Une seule graphie
      par nombre ferme ce chemin. L-7 du même RELU : « jouer 5 3 » passait le contrôle et ne tombait qu'au vrai JOUER
      (`JOUER_LES_VERSIONS.lire_la_tranche` exige 0 ≤ k < N) ; refusé ici, avant tout écrit.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — voir l'en-tête du fichier ; affiche.
    ⑪ TERMINAISON — rend la main ; c'est `__main__` qui passe le code à `sys.exit`.
    [sort: non]
    """
    maitre = argv.count(OPTION_DU_MAITRE)
    argv = [a for a in argv if a != OPTION_DU_MAITRE]
    if maitre > 1 or (maitre and argv[4:5] != ["preparer"]) or \
            len(argv) < 5 or argv[4] not in EXIGEES or len(argv) != 5 + NB_ARGS.get(argv[4], 0) or \
            (argv[4] == "jouer" and not (all(a.isascii() and a.isdigit() and a == str(int(a)) for a in argv[5:]) and
                                         0 <= int(argv[5]) < int(argv[6]))):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine, sid, essai, etape, args = os.path.abspath(argv[1]), argv[2], argv[3], argv[4], argv[5:]
    if os.path.lexists(os.path.join(racine, ".git")):
        print("ARRÊT : %s porte .git — la moulinette ne tourne que sur une copie (A-861)" % racine)
        return 2
    hors_github = motif_hors_github(etape, os.environ, sid, essai)
    if hors_github:
        print("REFUS de l'étape %s — le calcul passe sur GitHub :\n  %s" % (etape, "\n  ".join(hors_github)))
        return 1
    try:
        os.makedirs(V.dossier(racine, sid, essai), exist_ok=True)
        m = V.motifs(racine, sid, essai, EXIGEES[etape], args[0] if etape == "juger" else None)
        if FAITE.get(etape) in V.temoins(V.dossier(racine, sid, essai)):
            m.append("étape %s déjà faite : un essai ne se refait pas" % etape)
        if etape == "jouer" and not m:
            m += V.decoupage_mele(V.dossier(racine, sid, essai), int(args[1]))
        if etape in ETAPES_DE_LA_LISTE_COMMUNE and not m:
            incomplete = liste_commune_incomplete(racine, sid, essai)
            if incomplete:
                print("REFUS de l'étape %s — le tableau des réglages n'a pas toute la liste commune :\n  %s" % (etape, "\n  ".join(incomplete)))
                return 1
        if etape == "verdict" and not m:    # ⑤ : la garde propre à l'examen final (A-1375, R-505 ③)
            m += motifs_du_verdict(V.dossier(racine, sid, essai), V.temoins(V.dossier(racine, sid, essai)))
        if m:
            print("REFUS de l'étape %s — la chaîne ⓪ ① ② ③ ④ ⑤ ne se saute pas (A-919, A-1375) :\n  %s"
                  % (etape, "\n  ".join(m)))
            return 1
        return faire(racine, sid, essai, etape, args, maitre=bool(maitre))
    except (V.Impossible, OSError, ValueError, KeyError, IndexError) as e:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(e).__name__, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
