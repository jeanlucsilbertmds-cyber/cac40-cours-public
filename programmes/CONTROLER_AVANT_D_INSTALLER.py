#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONTROLER_AVANT_D_INSTALLER.py — Sam 19-12-2026, revu Dim 20-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. « Ce programme dit, pour UNE branche « travail-… », si tout ce qui doit être vrai AVANT de lancer
programmes/INSTALLER.py l'est réellement, en le MESURANT (les contrôles de CONTROLES_MESURES : C2, C3, C4, C5, C7,
C8, C9, C12), et il imprime, pour les deux contrôles
qu'aucun programme du dépôt ne peut mesurer (C1 et C10, outils du Chat), le geste exact que le Chat doit faire ; il
sert à ce qu'aucune installation ne parte sur une vérification faite de mémoire. »

D'OÙ IL VIENT — mots de Jean-Luc, samedi 19-12-2026 : à 12h45, 12h47 et 12h49, tout doit être VÉRIFIÉ avant d'être
dit ou fait, sans échappatoire (« Non tu trouves encore le moyen de pouvoir te tromper : il n'y a pas de "Ce qui n'est
pas vérifié sera écrit « non vérifié » ou ne sera pas dit" puisque que tout doit etre verifié » ; « Nouvel
échappatoire : non pas de "Si je ne peux pas le vérifier, je ne le dis pas et je ne le fais pas" tu dois le
verifier ») ; à 12h54 : « Rend généralisable ces contrôles et insert les en autoportant partout ou necessaire mais
surtout danl'outil de planification ». « Ces contrôles » sont ceux que le Chat a faits à la main vers 12h52 avant une
installation, plus ceux dont l'absence a coûté du temps les 18 et 19-12-2026 (BACKLOG A-1554 ; REGISTRE R-775).

LES DIX CONTRÔLES, chacun avec l'incident qui l'a fait naître :
  C1  (GESTE DU CHAT) La relève Cowork est active et son prochain passage est connu. Incident : relève attendue sans
      vérifier.
  C2  L'installeur accepterait le RELU et les épreuves : C2 APPELLE INSTALLER.juger_le_relu (→ la pointe relue) puis
      INSTALLER.prouver_les_epreuves(racine, pointe relue) — refus → ROUGE avec le motif de l'installeur — après
      avoir vérifié que le clone porte tous les résultats du distant que l'installeur pourrait retenir. UN OU PLUSIEURS
      ENVOIS sont acceptés, s'ils prouvent ensemble tous les codes sur le même code (A-1617, décision de Jean-Luc du
      22-12-2026 à 11h08 ; « une seule série » était exigée du 19 au 22-12-2026). Incidents : trois séries séparées
      (19-12-2026, 11h43, 12h28, 12h36) mises en file, puis refusées (« la pointe demandée … n'est pas la pointe actuelle ») quand la note a été
      poussée ; deux faux verts construits par le superviseur R-759 du 19-12-2026 (« ARRÊTER ET SIMPLIFIER ») quand
      C2 RECOPIAIT la boucle de prouver_les_epreuves au lieu de l'appeler.
  C3  Aucun passage d'épreuves de la branche n'est en cours sans avoir fini son job « preparer » : tant qu'il en
      reste un, RIEN NE SE POUSSE sur la branche. Même incident, et celui du 18-12-2026 (passage 50302297659 refusé,
      environ 1 h 20 perdues).
  C4  Aucun circuit concurrent (circuit du soir, certification) ne tourne ni n'attend son tour (sinon ROUGE) ; un départ
      seulement prévu pendant la fenêtre AVERTIT (A-1680, 28-12-2026 ; avant, il refusait) : horaires
      lus dans les fiches du dépôt PUBLIC, jour de la semaine, retard possible de GitHub, passages en cours ou en
      file. Incident : certification de nuit du 18 au 19-12-2026 (18 places pendant 3 h).
  C5  Le clone local est à jour avec main, porte les références des envois retenus, et le disque a assez de place (sinon
      ROUGE) ; des références epreuves-longues anciennes AVERTISSENT (A-1680 ; avant, elles refusaient). Incidents : INSTALLER à plus de 20 min avec 4 773 références
      (A-1529) ; disque à 829 Mo le 18-12-2026.
  C6  RETIRÉ le 20-12-2026 (« les codes de la note sont exactement ceux de la série ») : couvert par C2, qui appelle
      prouver_les_epreuves (codes de la note relue, familles dépliées, chacun prouvé). Ce qui n'est plus signalé :
      un code joué EN PLUS de la note (INSTALLER ne le refuse pas).
  C7  Une épreuve longue que la note NOMME en l'écartant de la liste à jouer ne lit aucun fichier changé par la
      branche : « elle ne lit pas ce fichier » se PROUVE par programme (nom du fichier cherché dans le code de
      l'épreuve et de tout ce qu'elle charge), jamais ne s'affirme. Incident du 19-12-2026 à 12h33 : la note disait que TestDArrivee et RepetitionGenerale ne
      lisaient pas tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py ; c'était faux.
  C8  Aucun fichier de la branche qui part au dépôt public ne porte une ligne réelle de donnees/ (ni lien, ni jeton), ni
      n'ajoute un morceau d'une de ces lignes (30-12-2026, A-1690) ; les données lues sont celles de main ET de la pointe
      (A-1686 : une branche avait changé une ligne chez elle, et publié celle de main) :
      le contrôle du fabricant (FABRIQUER_LE_CIRCUIT_PUBLIC.refus_avant_publication, qui appelle
      ligne_de_donnees_publiee) est APPELÉ avant l'envoi, pas découvert à la publication. Incident du 19-12-2026 à
      11h42.
  C9  Chaque commit de code de la livraison (git log base..pointe -- tests programmes) est cité, ou couvert par un
      patch-id identique, dans un rapport de superviseur R-759 versé à echanges/RAPPORT_SUPERVISEUR_*. Incidents :
      Cowork RC-1 (18-12-2026 à 21h58) et RD-1 (23h32).
  C10 (GESTE DU CHAT) Le Chat n'appelle pas fire_trigger quand Jean-Luc peut être absent. Incident : session bloquée
      de 0h10 à 10h25. Ce n'est mesurable par aucun programme du dépôt ; le rendre IMPOSSIBLE demande un refus de
      l'outil dans les permissions, réglage que seul Jean-Luc peut poser (A-1550).
  C11 RETIRÉ le 20-12-2026 (« la liste lue par l'installeur à la pointe relue est celle de la pointe ») : couvert par
      C2 (prouver_les_epreuves lit la liste à la pointe RELUE, et origin/<branche> du clone est mise à jour et
      vérifiée par `lire_le_distant`). Il recopiait la lecture de la note de prouver_les_epreuves et lisait une
      référence locale non rafraîchie (faux vert du superviseur, cas 2).
  C12 Si la livraison change un chemin hors notes (INSTALLER.code_change_par : hors echanges/, archives/ et
      registre des travaux, ou exécutable), le résultat de l'épreuve du calibrage de k
      (CONTRATS_DES_FICHIERS.CODE_DU_CALIBRAGE_DE_K, EssaisRessemblance) que la porte retiendra pour la pointe de la
      branche — sélection de la porte APPELÉE (PORTES_DU_PREMIER_VERDICT.meme_code_du_calibrage puis
      resultat_qui_fait_foi), sur les résultats du distant — est vert (entier 0). Superviseur R-759 du 20-12-2026,
      BQ2 : la règle d'INSTALLER, employée avant, ne voyait pas un rejeu rouge sur la pointe de la branche.
      Incident A-1560 : après l'installation de travail-temoin-2 (19-12-2026 à 23h04),
      PORTES_DU_PREMIER_VERDICT.refus_du_calibrage refusait ; le contrôle était tout vert.

① RÔLE — Jouer les contrôles de CONTROLES_MESURES par programme sur une branche, imprimer les gestes C1 et C10, rendre un verdict et un code.
② CONTEXTE D'APPEL — Par programmes/INSTALLER.py lui-même, à chaque installation (`controler_avant`, A-1680, décision de
  Jean-Luc du 28-12-2026 à 23h40), comme programme à part ; à la main aussi, pour savoir avant, depuis la racine du clone :
  python3 -B programmes/CONTROLER_AVANT_D_INSTALLER.py travail-x [--racine=DOSSIER] [--fenetre-min=N]
  [--maintenant=AAAA-MM-JJTHH:MM] ; et, comme CONTRÔLE STANDARD de toute étape à installer, par l'outil de
  planification : programmes/ADAPTATEUR_PILOTAGE_CAC40.py l'ajoute aux CONTROLES_DU_PASSAGE de chaque étape rangée
  DÉPLOYABLE ; un planning sans cet adaptateur le déclare dans son controles.csv (ligne donnée au REGISTRE, R-775).
③ ENTRÉE — La branche. --racine : le clone privé (défaut : le dossier courant) dont « origin » est le dépôt privé.
  --fenetre-min : minutes pendant lesquelles aucun circuit concurrent ne doit partir (défaut FENETRE_MIN).
  --maintenant : heure de Paris imposée (épreuves). Variables de LIVRER : LIVRER_GH (le programme gh),
  LIVRER_REPO_PUBLIC (« propriétaire/nom » du dépôt public).
④ CONDITIONS D'ENTRÉE — git et gh fonctionnent ; LIVRER.py, INSTALLER.py, FABRIQUER_LE_CIRCUIT_PUBLIC.py et
  RESULTATS_DES_EPREUVES_LONGUES.py sont à côté de ce fichier. Sinon les contrôles concernés sont IMPOSSIBLES (code 4).
⑤ SORTIE — Des lignes « Cn VERT|AVERTI|ROUGE|IMPOSSIBLE — … » (lues par INSTALLER : ne pas changer leur forme), sous
  chaque refus « À FAIRE Cn — geste », deux lignes « Cn GESTE DU CHAT — … », puis UNE ligne VERDICT.
  UNE valeur : le code de sortie — 0 aucun contrôle mesuré ne refuse (verts ou avertis) · 3 au moins un ROUGE (convention ALERTE de
  PILOTER_UN_PLANNING.lancer_les_controles) · 4 au moins un IMPOSSIBLE et aucun ROUGE (R-734 : un contrôle qui n'a pas
  pu tourner ne rend jamais 0) · 2 appel mal formé. Le code 0 ne dit RIEN de C1 et C10 : la ligne VERDICT le répète.
⑥ TRAITEMENT — `lire_le_distant` (un ls-remote, un fetch qui met à jour origin/main et origin/<branche>) →
  `serie_retenue` (C2) → C3, C4, C5, C7, C8, C9, C12, chacun dans `jouer` qui transforme une exception en IMPOSSIBLE → `gestes_du_chat` → verdict.
⑦ UNITÉ — Minutes (fenêtre), octets (disque), heures UTC pour les horaires cron, heure de Paris à l'affichage.
⑧ POURQUOI — Voir « d'où il vient » et les incidents des dix contrôles. R-708 : chaque geste déjà écrit ailleurs est
  APPELÉ (INSTALLER.juger_le_relu, prouver_les_epreuves, code_change_par, meme_code ;
  PORTES_DU_PREMIER_VERDICT.meme_code_du_calibrage, resultat_qui_fait_foi ; LIVRER.codes_a_jouer,
  LIVRER.changes_hors_permis, LIVRER.gh_json ; FABRIQUER_LE_CIRCUIT_PUBLIC.code_a_publier, fiches_a_publier,
  refus_avant_publication). Jusqu'au 20-12-2026, C2 et C11 RECOPIAIENT prouver_les_epreuves : ce n'était pas le cas
  (superviseur R-759 du 19-12-2026). Reste une lecture doublée : la note relue lue par `codes_de_la_note` pour dire
  quels résultats le clone doit porter (elle ne juge rien) ; et `resultats_distants` (C12), qui lit les RESULTAT.json
  du distant par leurs objets parce que RESULTATS_DES_EPREUVES_LONGUES ne lit que les références du clone.
⑨ CE QUI CLOCHE — (a) C7 sur-approxime : un nom de fichier cité dans un texte explicatif compte comme lu ; le sens
  est sûr (une épreuve de trop est exigée, jamais une de moins). (b) C4 suppose qu'un réveil cron de GitHub arrive au
  plus RETARD_GITHUB_MIN minutes après son heure. (c) Entre ce contrôle et INSTALLER, un passage peut démarrer : le
  regard d'INSTALLER (A-818) reste la dernière défense. (d) C1 et C10 ne sont pas mesurés ici : seul le Chat a les
  outils (list_triggers) ; la ligne GESTE DU CHAT ne prouve pas qu'il les a faits. (e) Les fetch d'objets
  écrivent FETCH_HEAD ; `--refmap=` empêche qu'ils créent des références de résultats (N1 du superviseur). (f) C12
  n'est pas la porte du calibrage elle-même (⑨ de `controle_c12`).
⑩ EFFET — Lance git (ls-remote, fetch, lectures) et gh (lectures) ; écrit puis efface un dossier temporaire (C8).
  ÉCRIT deux références du clone, origin/main et origin/<branche> (`lire_le_distant`, depuis le 20-12-2026) ;
  aucune autre ; ne pousse rien.
⑪ TERMINAISON — Chaque appel git ou gh est borné (LIVRER.lancer). Un de mes appels peut-il ne pas revenir ? Non :
  tous passent par LIVRER.lancer, borné.
"""
import base64
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import LIVRER as L  # noqa: E402 — R-708 : les gestes git, gh, la lecture de la note
import INSTALLER as I  # noqa: E402 — R-708 : juger_le_relu, prouver_les_epreuves, code_change_par (C2, C12)
import RESULTATS_DES_EPREUVES_LONGUES as RL  # noqa: E402 — R-708 : où vivent les résultats
import CONTRATS_DES_FICHIERS as C  # noqa: E402 — R-708 : le code de l'épreuve du calibrage de k (C12)
import PORTES_DU_PREMIER_VERDICT as PO  # noqa: E402 — R-708 : la sélection de la porte du calibrage (C12)

PARIS = ZoneInfo("Europe/Paris")
UTC = datetime.timezone.utc
VERT, ROUGE, IMPOSSIBLE = "VERT", "ROUGE", "IMPOSSIBLE"
AVERTI = "AVERTI"   # constaté et dit, sans refuser (A-1680, 28-12-2026 : C4 pour un circuit prévu, C5 pour le rangement)
CODE_DE = {VERT: 0, AVERTI: 0, ROUGE: 3, IMPOSSIBLE: 4}
# Fenêtre par défaut : la borne de la republication qu'INSTALLER enchaîne, 7 200 s (INSTALLER.py, ⑦ de
# republier_apres_installation, « bornes : 7 200 pour publier »), arrondie en minutes.
FENETRE_MIN = 120
# Retard d'un réveil cron de GitHub tenu pour possible : « GitHub peut retarder un réveil de plusieurs heures »
# (commentaire de certifier_la_version.yml au dépôt public, lu le 19-12-2026) ; la certification du 18 au 19-12-2026
# a pris 18 places pendant 3 h. 180 min = ces 3 h.
RETARD_GITHUB_MIN = 180
# Les circuits qui prennent les places du dépôt public pendant une installation (consigne du 19-12-2026, C4).
CIRCUITS_CONCURRENTS = ("circuit_du_soir.yml", "certifier_la_version.yml")
# Place libre exigée : 2 Go. Une copie de travail du dépôt privé mesurait 800 Mo le 19-12-2026 (du -sh, hors .git),
# et INSTALLER clone en plus le public ; le disque à 829 Mo du 18-12-2026 a bloqué.
SEUIL_DISQUE_OCTETS = 2 * 1024 ** 3
PREFIXE_DES_RESULTATS_DISTANTS = "refs/heads/epreuves-longues/"
# Les contrôles que ce programme MESURE, dans l'ordre où `controler` les joue ; la ligne VERDICT les nomme d'ici.
# C6 et C11 ont été retirés le 20-12-2026 : C2 appelle désormais INSTALLER.juger_le_relu et prouver_les_epreuves, qui
# couvrent l'un (codes de la note = codes prouvés, familles dépliées) et l'autre (liste lue à la pointe RELUE).
CONTROLES_MESURES = ("C2", "C3", "C4", "C5", "C7", "C8", "C9", "C12")
JOB_DE_PREPARATION = "preparer"
JOB_D_UNE_EPREUVE = "jouer "   # « name: jouer ${{ matrix.code }} » du gabarit EPREUVES (FABRIQUER_LE_CIRCUIT_PUBLIC)
# Le geste qui répare, imprimé sous chaque contrôle qui refuse et repris par INSTALLER (A-1680).
GESTES = {
    "C2": "suivre le motif ci-dessus : relecture de Cowork à refaire, épreuves à rejouer, ou la commande git donnée",
    "C3": "attendre la fin du passage nommé, sans rien pousser sur la branche, puis relancer",
    "C4": "attendre la fin du circuit nommé, puis relancer",
    "C5": "lancer la commande donnée ; si le disque est plein, effacer ses propres copies de travail",
    "C7": "ajouter l'épreuve nommée à la liste « A JOUER SUR GITHUB » de la note, et la jouer",
    "C8": "retirer du fichier nommé la ligne de données, le lien ou le jeton, puis faire relire",
    "C9": "faire juger les commits nommés par un superviseur, et verser son rapport qui les cite dans echanges/",
    "C12": f"ajouter `{C.CODE_DU_CALIBRAGE_DE_K}` à la note et le jouer sur la pointe de la branche",
}
GESTE_GITHUB = "GitHub ne répond pas, ou sa réponse est illisible : réessayer"
GESTE_BRANCHE_ABSENTE = "vérifier le nom de la branche et la pousser, puis relancer"
GESTE_IMPOSSIBLE = "la mesure n'a pas pu se faire : lire le motif ci-dessus, puis relancer"
DOSSIERS_DES_COMMITS_DE_CODE = ("tests", "programmes")
MOTIF_DES_RAPPORTS = re.compile(r"^echanges/RAPPORT_SUPERVISEUR_[^/]*$")
MOTIF_SHA = re.compile(r"\b[0-9a-f]{7,40}\b")
MOTIF_CRON = re.compile(r"""^\s*-\s*cron\s*:\s*["']([^"']+)["']""", re.M)


class Rouge(Exception):
    """Un contrôle a mesuré une faute : porte le texte qui la nomme.

    ① RÔLE — Distinguer « mesuré faux » (ROUGE) de « pas pu mesurer » (IMPOSSIBLE).
    ② CONTEXTE D'APPEL — Levée par les contrôles ; attrapée par `jouer` et `controler`.
    ③ ENTRÉE — Le texte de la faute.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Celui d'Exception.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : une mesure impossible ne se confond ni avec un vert ni avec un rouge.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


class Averti(list):
    """Les lignes de constat d'un contrôle qui avertit sans refuser.

    ① RÔLE — Distinguer « rien à dire » (VERT) de « à savoir, sans empêcher d'installer » (AVERTI).
    ② CONTEXTE D'APPEL — Rendue par `controle_c4` et `controle_c5` ; reconnue par `jouer`.
    ③ ENTRÉE — Les lignes, comme une liste.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — Celui d'une liste.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Décision de Jean-Luc du 28-12-2026 à 23h40 (A-1680) : un avertissement écrit VERT ne serait pas vu.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


def git_ok(racine, *args):
    """Lance git et rend sa sortie, ou lève RuntimeError si git échoue.

    ① RÔLE — Un appel git dont l'échec ne passe jamais pour une réponse vide.
    ② CONTEXTE D'APPEL — Partout dans ce programme.
    ③ ENTRÉE — `racine` : le dépôt · `args` : les arguments de git.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la sortie standard (texte).
      [rend: 1]
    ⑥ TRAITEMENT — LIVRER.git (R-708) ; code non nul → RuntimeError, que `jouer` rend IMPOSSIBLE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu lire ne conclut pas « rien ». Le ⑨ de
      RESULTATS_DES_EPREUVES_LONGUES.resultats_d_une_epreuve dit qu'un for-each-ref en échec s'y confond avec
      « aucune branche » : ici, non.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de git.
    ⑪ TERMINAISON — Rend la main (LIVRER.git est borné), ou lève RuntimeError.
      [sort: non]
    """
    r = L.git(racine, *args)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:3])} : code {r.returncode} : {(r.stderr or '').strip()[:200]}")
    return r.stdout


def lire_le_distant(racine, branche):
    """Lit au distant la pointe de main, celle de la branche et les branches de résultats ; met à jour origin/main et
    origin/<branche> dans le clone, puis vérifie qu'elles égalent le distant lu.

    ① RÔLE — Donner à tous les contrôles UNE même photographie du distant, prise une fois, et mettre le clone dans
      l'état où INSTALLER le lira (origin/main, origin/<branche>).
    ② CONTEXTE D'APPEL — `controler`, une fois, avant les contrôles ; les épreuves.
    ③ ENTRÉE — `racine` : le clone privé · `branche` : « travail-… ».
    ④ CONDITIONS D'ENTRÉE — « origin » est le dépôt privé.
    ⑤ SORTIE — UNE valeur : dict {main: sha, pointe: sha, base: sha, resultats: {code: [(passage, sha)]}, branche}.
      [rend: 1]
    ⑥ TRAITEMENT — `git ls-remote origin` (une fois) ; branche absente → Rouge ; `git fetch origin
      +refs/heads/main:refs/remotes/origin/main +refs/heads/<branche>:refs/remotes/origin/<branche>` (destinations
      ÉCRITES, quel que soit le refspec du clone) ; puis origin/main et origin/<branche> du clone doivent égaler les
      pointes lues par ls-remote, sinon Rouge (le distant a bougé entre les deux lectures) ; base = merge-base.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — INSTALLER.juger_le_relu lit origin/<branche> et origin/main DU CLONE. Superviseur R-759 du
      19-12-2026, cas 2 : sur un clone au refspec étroit (« +refs/heads/main:refs/remotes/origin/main », celui de
      /tmp/lot-controles), le fetch sans destination ne mettait pas origin/travail-x à jour ; le contrôle jugeait une
      pointe ancienne et rendait 0 là où INSTALLER refusait (« 1 fichier(s) changé(s) depuis la pointe relue »).
    ⑨ CE QUI CLOCHE — Entre cette photographie et INSTALLER, le distant peut bouger. INSTALLER fait lui-même « git
      fetch origin » : sur un clone au refspec étroit, ce fetch-là ne met pas origin/<branche> à jour ; si la branche
      bouge entre ce contrôle et INSTALLER, INSTALLER juge la pointe que ce contrôle a posée (non éprouvé).
    ⑩ EFFET — Lit le distant ; ÉCRIT les deux références origin/main et origin/<branche> du clone (depuis le
      20-12-2026 ; avant, aucune) ; aucune autre référence.
    ⑪ TERMINAISON — Rend la main (appels bornés), ou lève Rouge ou RuntimeError.
      [sort: non]
    """
    refs = {}
    for ligne in git_ok(racine, "ls-remote", "origin").splitlines():
        sha, _, nom = ligne.partition("\t")
        refs[nom.strip()] = sha.strip()
    if f"refs/heads/{branche}" not in refs:
        raise Rouge(f"la branche {branche} n'existe pas au distant")
    if "refs/heads/main" not in refs:
        raise RuntimeError("main absente du distant")
    git_ok(racine, "fetch", "-q", "--no-tags", "origin", "+refs/heads/main:refs/remotes/origin/main",
           f"+refs/heads/{branche}:refs/remotes/origin/{branche}")
    main, pointe = refs["refs/heads/main"], refs[f"refs/heads/{branche}"]
    for locale, distante in (("refs/remotes/origin/main", main), (f"refs/remotes/origin/{branche}", pointe)):
        lue = L.git(racine, "rev-parse", "-q", "--verify", locale).stdout.strip()
        if lue != distante:
            raise Rouge(f"{locale} du clone {lue[:9] or 'absente'} ≠ pointe distante {distante[:9]} après le fetch : "
                        "le distant a bougé pendant la lecture — relancer le contrôle")
    resultats = {}
    for nom, sha in refs.items():
        if nom.startswith(PREFIXE_DES_RESULTATS_DISTANTS):
            morceaux = nom[len(PREFIXE_DES_RESULTATS_DISTANTS):].split("/")
            if len(morceaux) == 2 and morceaux[0].isdigit():
                resultats.setdefault(morceaux[1], []).append((int(morceaux[0]), sha))
    base = git_ok(racine, "merge-base", main, pointe).strip()
    return {"main": main, "pointe": pointe, "base": base, "resultats": resultats, "branche": branche}


def codes_de_la_note(racine, d, commit=None):
    """Rend les codes d'épreuves longues de la note à un commit (la pointe par défaut), familles dépliées, et la table.

    ① RÔLE — Lire QUOI devait être joué, par la seule lecture d'une note du dépôt (R-708 : LIVRER.codes_a_jouer).
    ② CONTEXTE D'APPEL — `serie_retenue` (à la pointe relue, pour `manquants_au_clone`) et `controle_c7` (à la pointe).
    ③ ENTRÉE — `racine` · `d` : la photographie de `lire_le_distant` · `commit` : None (la pointe) ou un sha.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : la liste des codes · l'état de la section (« liste », « aucune ») · la table
      epreuves_longues de tests/LANCEMENT_DES_EPREUVES.json au commit.
      [rend: 3]
    ⑥ TRAITEMENT — git show commit:note et commit:table ; LIVRER.codes_a_jouer avec les constantes du fabricant
      (dépliage des familles) ; section absente ou vide, ou nom sans code → Rouge.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « LivrerSabots » se déplie en LivrerSabotsT0 à T11, et seule LIVRER sait le faire.
    ⑨ CE QUI CLOCHE — Le fabricant lu est celui de `racine` (comme INSTALLER), pas celui du commit. À la pointe
      relue, cette lecture double celle de INSTALLER.prouver_les_epreuves (même fonction, mêmes entrées) : elle ne
      JUGE rien, elle dit seulement quels résultats le clone doit porter ; le jugement est celui d'INSTALLER, appelé.
    ⑩ EFFET — Lit git ; charge le fabricant.
    ⑪ TERMINAISON — Rend la main, ou lève Rouge.
      [sort: non]
    """
    commit = commit or d["pointe"]
    note = git_ok(racine, "show", f"{commit}:{L.NOTE}")
    table = json.loads(git_ok(racine, "show", f"{commit}:{L.TABLE}")).get("epreuves_longues", {})
    codes, sans, etat = L.codes_a_jouer(note, table, L.constantes_du_fabricant(racine))
    if etat in ("absente", "vide") or sans:
        raise Rouge(f"la note ne dit pas quoi jouer (section {etat}, sans code : {', '.join(sans) or '—'})")
    return codes, etat, table


def lire_un_resultat(racine, passage, code, sha, nom):
    """Lit un fichier (RESULTAT.json ou SORTIE.txt) d'une branche de résultats dont l'objet est récupéré.

    ① RÔLE — Lire un résultat par l'OBJET récupéré, sans référence locale.
    ② CONTEXTE D'APPEL — `manquants_au_clone`.
    ③ ENTRÉE — `racine` · `passage` (entier) · `code` · `sha` : le commit de la branche de résultats · `nom` : le
      fichier.
    ④ CONDITIONS D'ENTRÉE — L'objet `sha` est présent (fetch fait).
    ⑤ SORTIE — UNE valeur : le texte, ou None s'il ne se lit pas.
      [rend: 1]
    ⑥ TRAITEMENT — git show sha:DOSSIER_DES_RESULTATS/passage/code/nom (le chemin de RESULTATS_DES_EPREUVES_LONGUES).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : le dossier vient de RL.DOSSIER_DES_RESULTATS.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit git.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    r = L.git(racine, "show", f"{sha}:{RL.DOSSIER_DES_RESULTATS}/{passage}/{code}/{nom}")
    return r.stdout if r.returncode == 0 else None


def manquants_au_clone(racine, d, codes, relue):
    """Rend les résultats du distant qu'INSTALLER pourrait retenir et que le clone ne porte pas (ou porte autrement).

    ① RÔLE — Garantir que INSTALLER.prouver_les_epreuves, appelé ici sur les références LOCALES du clone, juge sur
      les mêmes résultats que le distant, sans recréer les références anciennes.
    ② CONTEXTE D'APPEL — `serie_retenue`, avant l'appel de prouver_les_epreuves.
    ③ ENTRÉE — `racine` · `d` (la photographie) · `codes` : les codes de la note relue · `relue` : la pointe relue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des noms « <passage>/<code> » à récupérer (vide : le clone suffit).
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque code : les passages du distant PLUS RÉCENTS que le plus récent du clone, et ceux que le
      clone porte sur un autre commit que le distant ; leurs objets sont récupérés SANS référence (`--refmap=`) ; un
      passage plus récent n'est exigé que si INSTALLER.meme_code(racine, pointe_jouee, relue) est vrai — la règle
      même par laquelle prouver_les_epreuves le retiendrait (R-708 : appelée, pas recopiée) ; RESULTAT.json
      illisible, ou « pointe_jouee » qui n'est pas un sha de 40 caractères → NON exigé (INSTALLER ne le retient pas :
      `isinstance(res, dict)` faux, ou meme_code rend faux sur un sha invalide). Un passage « porté autrement » reste
      exigé quel que soit son contenu.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — prouver_les_epreuves lit les références origin/epreuves-longues/… du clone ; le plus récent retenu
      fait foi. Un passage plus récent absent du clone peut changer son verdict. Superviseur R-759 du 19-12-2026, N1 :
      l'ancien fetch de C2 (sans destination, sur un clone au refspec par défaut) RECRÉAIT toutes les références
      anciennes — ce que C5 demande d'effacer ; `--refmap=` empêche cette mise à jour opportuniste. Superviseur R-759
      du 20-12-2026, BQ1 : le filtre recopiait une seule condition de meme_code (« ancêtre de la pointe relue ») ; un
      passage 101 de CodeA joué sur main (ancêtre, autre code) après la série 100 était exigé par C2, puis dit
      « ancien » par C5, puis exigé de nouveau : boucle construite, contrôle jamais à 0 alors qu'INSTALLER acceptait.
      Superviseur R-759 du 20-12-2026 (3e tour), N1 : la même boucle survivait pour un RESULTAT.json ILLISIBLE, gardé
      « exigé (sens sûr) » ; or INSTALLER ne retient pas un illisible (au tour 2 du montage, 101 illisible présent dans
      le clone, INSTALLER accepte la série 100). Le « sens sûr » fabriquait un rouge dont aucune commande ne sortait.
    ⑨ CE QUI CLOCHE — Les passages plus ANCIENS absents du clone ne sont pas exigés : si le plus récent du clone n'est
      pas retenu par l'installeur et qu'un plus ancien absent l'aurait été, le contrôle dit rouge là où INSTALLER
      (qui fait « git fetch origin ») pourrait accepter — faux rouge, le sens sûr. Une panne de meme_code (différence
      illisible, `LIVRER.Arret`) remonte : `jouer` en fait un IMPOSSIBLE, jamais un vert. Le test « illisible » est
      RECOPIÉ ici (sha de 40 caractères hexadécimaux, celui de INSTALLER.meme_code) au lieu d'appeler meme_code avec
      la valeur lue : meme_code lèverait TypeError sur un « pointe_jouee » non textuel (un nombre, une liste). Si
      INSTALLER se met un jour à retenir un illisible, ce contrôle ne suivra pas (R-708) — faux vert possible sur C2,
      au BACKLOG. Pour EssaisRessemblance, un illisible plus récent reste rouge par C12 (la porte le refuse).
    ⑩ EFFET — Récupère des objets (FETCH_HEAD) ; aucune référence.
    ⑪ TERMINAISON — Rend la main, ou lève RuntimeError (git).
      [sort: non]
    """
    locales = {}
    for ref in git_ok(racine, "for-each-ref", "--format=%(refname) %(objectname)", RL.BRANCHES_DES_RESULTATS).split("\n"):
        nom, _, sha = ref.partition(" ")
        morceaux = nom[len(RL.BRANCHES_DES_RESULTATS):].split("/")
        if len(morceaux) == 2 and morceaux[0].isdigit():
            locales[(int(morceaux[0]), morceaux[1])] = sha
    candidats = []
    for c in codes:
        plus_recent_local = max([p for p, code in locales if code == c], default=-1)
        for p, sha in d["resultats"].get(c, []):
            if (p, c) in locales and locales[(p, c)] != sha:
                candidats.append((p, c, sha, True))       # porté autrement : toujours exigé
            elif p > plus_recent_local:
                candidats.append((p, c, sha, False))      # plus récent : exigé s'il peut être retenu
    if not candidats:
        return []
    git_ok(racine, "fetch", "-q", "--no-tags", "--refmap=", "origin",
           *sorted({f"{PREFIXE_DES_RESULTATS_DISTANTS}{p}/{c}" for p, c, _, _ in candidats}))
    manquants, juges = [], {}
    for p, c, sha, toujours in sorted(candidats):
        if not toujours:
            texte = lire_un_resultat(racine, p, c, sha, "RESULTAT.json")
            try:
                jouee = (json.loads(texte) or {}).get("pointe_jouee", "") if texte else ""
            except (ValueError, AttributeError):
                jouee = ""
            if not isinstance(jouee, str) or not re.fullmatch(r"[0-9a-f]{40}", jouee):
                toujours = False   # illisible : INSTALLER ne le retient pas (meme_code rend faux) — N1 du 20-12-2026
            else:
                if jouee not in juges:
                    juges[jouee] = I.meme_code(racine, jouee, relue)   # la règle d'INSTALLER, appelée (BQ1, R-708)
                toujours = juges[jouee]
        if toujours:
            manquants.append(f"{p}/{c}")
    return manquants


def serie_retenue(racine, d):
    """C2 — L'installeur accepterait-il le RELU et les épreuves, en un ou plusieurs envois du même code ?

    ① RÔLE — Contrôle C2 : dire AVANT ce qu'INSTALLER dira à ses étapes ① et ②, en APPELANT ses fonctions ; et les
      passages qu'il retient (servis à C5).
    ② CONTEXTE D'APPEL — `controler`, par `jouer`, après `lire_le_distant`.
    ③ ENTRÉE — `racine` · `d` : la photographie (elle reçoit d["relue"], d["prouves"], d["codes"], d["series"]).
    ④ CONDITIONS D'ENTRÉE — origin/main et origin/<branche> du clone égalent le distant (`lire_le_distant`).
    ⑤ SORTIE — UNE valeur : la liste des lignes de constat (vert) ; lève Rouge sinon.
      [rend: 1]
    ⑥ TRAITEMENT — (1) INSTALLER.juger_le_relu(racine, branche) → la pointe relue ; refus → Rouge avec le motif de
      l'installeur. (2) Codes de la note à la pointe relue ; `manquants_au_clone` : des résultats du distant manquent
      au clone → Rouge avec la commande qui les récupère. (3) INSTALLER.prouver_les_epreuves(racine, relue) → les
      (code, passage) prouvés ; refus → Rouge avec son motif (tolérance du code 1 comprise : c'est la sienne).
      (4) Les numéros de passage des prouvés, un ou plusieurs, sont retenus (d["series"]) et imprimés.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — Superviseur R-759 du 19-12-2026, « ARRÊTER ET SIMPLIFIER » : l'ancien C2 RECOPIAIT la boucle de
      prouver_les_epreuves (autre lecture des résultats, autre cible : la pointe au lieu de la pointe relue, tolérance
      sans code_1_tolere ni entrees_des_tranches) ; faux vert construit (cas 1 : série jouée APRÈS la pointe relue,
      C2 vert, INSTALLER refuse « aucune preuve GitHub pour CodeA sur le code relu »). Deux implémentations d'une même
      chose divergent toujours (R-708) : on appelle. Le test « une seule série », né de l'incident du 19-12-2026
      (trois séries séparées, 11h43, 12h28, 12h36, mises en file puis refusées quand la note a été poussée), est RETIRÉ
      le 22-12-2026 (A-1617, décision de Jean-Luc à 11h08 : corriger ce contrôle dans la livraison suivante). Il
      refusait deux fois un travail prouvé (20-12-2026, deux envois forcés par la borne de 1 000 octets d'une demande,
      A-1579 ③ ; 22-12-2026, sept envois du même code). Ce qu'il gardait l'est ailleurs, par une propriété et non par un
      compte : un envoi refusé laisse un code sans preuve (3, « aucune preuve GitHub ») ; un envoi joué sur un autre
      code n'est pas retenu (INSTALLER.meme_code) ; un envoi encore en préparation, ou qui rejoue un code
      de la note, est vu par C3 (D1 du superviseur R-759 du 22-12-2026).
      Ce contrôle couvre ce que faisaient C6 (les codes de la note sont ceux prouvés, familles dépliées) et C11 (la
      liste est lue à la pointe RELUE) : ils sont retirés le 20-12-2026.
    ⑨ CE QUI CLOCHE — Ce que la série a joué EN PLUS de la note n'est plus signalé (C6 le faisait) : INSTALLER ne le
      refuse pas. Une note relue sans épreuve (« aucune », aucun code changé) laisse d["series"] à [].
    ⑩ EFFET — Récupère des objets (FETCH_HEAD) ; lit git ; aucune référence écrite.
    ⑪ TERMINAISON — Rend la main, ou lève Rouge.
      [sort: non]
    """
    try:
        relue = I.juger_le_relu(racine, d["branche"])
    except L.Arret as e:
        raise Rouge(f"l'installeur refuserait le RELU : {e.args[-1]}")
    d["relue"] = relue
    codes, _, _ = codes_de_la_note(racine, d, relue)
    manquent = manquants_au_clone(racine, d, codes, relue)
    if manquent:
        raise Rouge(f"{len(manquent)} résultat(s) du distant absent(s) du clone, qu'INSTALLER pourrait retenir : "
                    f"{', '.join(manquent[:6])} — git fetch origin " + " ".join(
                        f"'+refs/heads/epreuves-longues/{m}:refs/remotes/origin/epreuves-longues/{m}'"
                        for m in manquent))
    try:
        prouves = I.prouver_les_epreuves(racine, relue)
    except L.Arret as e:
        raise Rouge(f"l'installeur refuserait les épreuves (pointe relue {relue[:9]}) : {e.args[-1]}")
    d["prouves"] = prouves
    d["codes"] = [c for c, _ in prouves]   # lus par C7
    passages = sorted({p for _, p in prouves})
    d["series"] = passages
    if not prouves:
        return [f"pointe relue {relue[:9]} acceptée par l'installeur ; la note relue déclare « aucune » épreuve "
                "longue et le travail ne change aucun code qui s'exécute (INSTALLER.prouver_les_epreuves)"]
    return [f"pointe relue {relue[:9]} et {len(prouves)} épreuve(s) acceptées par l'installeur "
            f"(INSTALLER.juger_le_relu, prouver_les_epreuves), en {len(passages)} envoi(s) du même code : "
            + ", ".join(f"{p} ({sum(q == p for _, q in prouves)})" for p in passages)]


def passages_du_public(chemin_api):
    """Lit une liste de passages au dépôt public par l'API GitHub.

    ① RÔLE — Une lecture des passages, dont l'échec n'est jamais « aucun passage ».
    ② CONTEXTE D'APPEL — `controle_c3`, `controle_c4`.
    ③ ENTRÉE — `chemin_api` : la fin de « repos/<public>/… ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste « workflow_runs ».
      [rend: 1]
    ⑥ TRAITEMENT — LIVRER.gh_json (R-708) ; réponse sans liste → RuntimeError ; plus de passages annoncés que lus
      → RuntimeError (même prudence qu'INSTALLER.passages_en_cours).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — 100 passages au plus par appel.
    ⑩ EFFET — Lit GitHub.
    ⑪ TERMINAISON — Rend la main (gh borné), ou lève.
      [sort: non]
    """
    lu = L.gh_json("api", f"repos/{L.repo_public()}/{chemin_api}")
    passages = lu.get("workflow_runs") if isinstance(lu, dict) else None
    if not isinstance(passages, list):
        raise RuntimeError(f"{chemin_api} : réponse sans workflow_runs")
    if isinstance(lu.get("total_count"), int) and lu["total_count"] > len(passages) and "status=" in chemin_api:
        raise RuntimeError(f"{chemin_api} : {lu['total_count']} annoncés, {len(passages)} lus")
    return passages


def controle_c3(racine, d):
    """C3 — Un passage d'épreuves de la branche est-il en préparation, ou rejoue-t-il un code de la note ?

    ① RÔLE — Dire s'il est permis de POUSSER sur la branche maintenant (et donc d'installer, qui pousse la note).
    ② CONTEXTE D'APPEL — `controler`, par `jouer`.
    ③ ENTRÉE — `racine` · `d`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes de constat ; lève Rouge si un passage vivant n'a pas fini « preparer », ou
      si un code de la note y est encore en cours ou en attente.
      [rend: 1]
    ⑥ TRAITEMENT — Passages du public sur la branche (actions/runs?branch=) dont l'état n'est pas « completed » ;
      pour chacun, ses jobs (actions/runs/<id>/jobs) : un job nommé JOB_DE_PREPARATION (ou qui commence ainsi) dont
      l'état est « completed » libère ; aucun job de ce nom, ou pas fini → Rouge. Puis, dans ces mêmes jobs, un job
      « jouer <code> » pas fini dont le code est à jouer d'après la note (d["codes"] de C2, sinon la note) → Rouge.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « preparer » compare la pointe demandée à la pointe actuelle : une poussée pendant ce temps le fait
      refuser. Incidents du 19-12-2026 (séries refusées après la note poussée) et du 18-12-2026 (passage
      50302297659 refusé, environ 1 h 20 perdues). Le rejeu en cours : défaut D1 du superviseur R-759 du 22-12-2026,
      construit par lui — CodeA vert au passage 100, rejoué au passage 101 encore en cours, on installerait sur
      l'ancien vert alors que le nouveau peut finir rouge ; « une seule série » ne l'arrêtait que par accident.
    ⑨ CE QUI CLOCHE — Un passage en file n'a pas encore de job : il est Rouge, c'est le sens sûr.
    ⑩ EFFET — Lit GitHub.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    vivants = [p for p in passages_du_public(f"actions/runs?branch={d['branche']}&per_page=100")
               if isinstance(p, dict) and p.get("status") != "completed"]
    bloquants, en_rejeu = [], []
    codes = set(d["codes"] if "codes" in d else codes_de_la_note(racine, d)[0])
    for p in vivants:
        jobs = L.gh_json("api", f"repos/{L.repo_public()}/actions/runs/{p.get('id')}/jobs?per_page=100")
        jobs = jobs.get("jobs") if isinstance(jobs, dict) else None
        if not isinstance(jobs, list):
            raise RuntimeError(f"jobs du passage {p.get('id')} illisibles")
        prep = [j for j in jobs if isinstance(j, dict) and str(j.get("name", "")).startswith(JOB_DE_PREPARATION)]
        if not prep or any(j.get("status") != "completed" for j in prep):
            bloquants.append(f"{p.get('id')} ({p.get('path')}, {p.get('status')})")
        en_rejeu += [f"{c} ({p.get('id')})" for j in jobs if isinstance(j, dict) and j.get("status") != "completed"
                     for c in [str(j.get("name", ""))[len(JOB_D_UNE_EPREUVE):]]
                     if str(j.get("name", "")).startswith(JOB_D_UNE_EPREUVE) and c in codes]
    if bloquants:
        raise Rouge("« preparer » pas fini — NE RIEN POUSSER sur la branche : " + ", ".join(bloquants))
    if en_rejeu:
        raise Rouge("épreuve(s) de la note encore en cours ou en attente sur la branche, leur résultat peut changer — "
                    "attendre, ou annuler le passage s'il fait double emploi : " + ", ".join(en_rejeu))
    return [f"{len(vivants)} passage(s) vivant(s) sur la branche, tous au-delà de « preparer », aucun code de la "
            "note en cours"]


def champ_cron(champ, valeur, bas, haut):
    """Dit si `valeur` satisfait un champ cron (« * », « a-b », « */n », « a-b/n », listes « , »).

    ① RÔLE — Lire un champ d'horaire cron.
    ② CONTEXTE D'APPEL — `cron_correspond`.
    ③ ENTRÉE — `champ` (texte) · `valeur` (entier) · `bas`, `haut` : bornes du champ.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux ; lève ValueError sur un champ illisible.
      [rend: 1]
    ⑥ TRAITEMENT — Chaque élément de la liste : plage (ou « * ») et pas.
    ⑦ UNITÉ — Celle du champ.
    ⑧ POURQUOI — C4 lit les horaires des fiches du public ; aucun programme du dépôt ne les lisait (cherché :
      « def .*cron » dans programmes/, aucun résultat le 19-12-2026).
    ⑨ CE QUI CLOCHE — Les noms (« MON », « JAN ») ne sont pas lus : ValueError, donc IMPOSSIBLE.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for el in champ.split(","):
        plage, _, pas = el.partition("/")
        pas = int(pas) if pas else 1
        if plage == "*":
            a, b = bas, haut
        elif "-" in plage:
            a, b = (int(x) for x in plage.split("-"))
        else:
            a = b = int(plage)
        if a <= valeur <= b and (valeur - a) % pas == 0:
            return True
    return False


def cron_correspond(cron, t):
    """Dit si l'horaire cron `cron` part à la minute `t` (UTC).

    ① RÔLE — Juger une minute contre un horaire GitHub.
    ② CONTEXTE D'APPEL — `departs_dans`.
    ③ ENTRÉE — `cron` : « m h jm mois js » · `t` : datetime UTC.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux ; ValueError si l'horaire n'a pas cinq champs.
      [rend: 1]
    ⑥ TRAITEMENT — Cinq champs ; jour de semaine 0 ou 7 = dimanche ; si jour du mois ET jour de semaine sont
      restreints, l'un ou l'autre suffit (règle cron).
    ⑦ UNITÉ — Minutes UTC (GitHub lit ses horaires en UTC).
    ⑧ POURQUOI — Incident de la nuit du 18 au 19-12-2026 : la certification (cron « 0 21 * * 1-5 ») a pris 18
      places pendant 3 h.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    m, h, jm, mois, js = cron.split()
    js_val = (t.isoweekday() % 7)
    ok_js = champ_cron(js, js_val, 0, 7) or (js_val == 0 and champ_cron(js, 7, 0, 7))
    ok_jm = champ_cron(jm, t.day, 1, 31)
    jour = (ok_jm or ok_js) if (jm != "*" and js != "*") else (ok_jm and ok_js)
    return champ_cron(m, t.minute, 0, 59) and champ_cron(h, t.hour, 0, 23) and champ_cron(mois, t.month, 1, 12) and jour


def departs_dans(cron, debut, fin):
    """Rend les minutes UTC de [debut, fin] où l'horaire `cron` part.

    ① RÔLE — Lister les départs d'un horaire dans une fenêtre.
    ② CONTEXTE D'APPEL — `controle_c4`.
    ③ ENTRÉE — `cron` · `debut`, `fin` : datetime UTC.
    ④ CONDITIONS D'ENTRÉE — debut ≤ fin.
    ⑤ SORTIE — UNE valeur : la liste des datetime UTC.
      [rend: 1]
    ⑥ TRAITEMENT — Minute par minute.
    ⑦ UNITÉ — Minutes.
    ⑧ POURQUOI — Voir `cron_correspond`.
    ⑨ CE QUI CLOCHE — Coût linéaire : 300 minutes par défaut (RETARD_GITHUB_MIN + FENETRE_MIN).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Boucle bornée par la fenêtre.
      [sort: non]
    """
    t = debut.replace(second=0, microsecond=0)
    out = []
    while t <= fin:
        if cron_correspond(cron, t):
            out.append(t)
        t += datetime.timedelta(minutes=1)
    return out


def controle_c4(racine, d, maintenant, fenetre_min):
    """C4 — Un circuit concurrent tourne-t-il (refus), ou est-il prévu pendant la fenêtre (avertissement) ?

    ① RÔLE — Contrôle C4.
    ② CONTEXTE D'APPEL — `controler`, par `jouer`.
    ③ ENTRÉE — `racine` · `d` · `maintenant` : datetime aware · `fenetre_min` : minutes.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes de constat (Averti si un départ est prévu) ; lève Rouge si un circuit tourne ou attend.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque fiche de CIRCUITS_CONCURRENTS : son texte lu au dépôt PUBLIC (contents API, sur main) ;
      ses horaires « cron » ; ses passages (actions/workflows/<fiche>/runs) : un passage vivant → Rouge ; un départ
      prévu dans [maintenant, maintenant + fenêtre] → Averti ; un départ passé dans les RETARD_GITHUB_MIN dernières
      minutes sans passage « schedule » créé depuis → Averti (GitHub peut le lancer en retard).
    ⑦ UNITÉ — Minutes ; heures UTC (calcul) et de Paris (affichage).
    ⑧ POURQUOI — Incident de la nuit du 18 au 19-12-2026 : certification de nuit, 18 places pendant 3 h. Jusqu'au
      28-12-2026, un départ seulement PRÉVU refusait : cela interdisait des heures entières, contre A-818 (Jean-Luc,
      15-11-2026 : plus aucune heure interdite, on regarde ce qui tourne). Décision A-1680 : il avertit.
    ⑨ CE QUI CLOCHE — Voir ⑨ b du module. L'étape ③ d'INSTALLER refait le regard « qui tourne ? », juste avant la fusion,
      sur tous les circuits des deux dépôts : ce contrôle-ci n'en voit que deux, et sert quand il est lancé seul.
    ⑩ EFFET — Lit GitHub.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    t0 = maintenant.astimezone(UTC)
    fautes, prevus, vus = [], [], []
    for fiche in CIRCUITS_CONCURRENTS:
        lu = L.gh_json("api", f"repos/{L.repo_public()}/contents/.github/workflows/{fiche}?ref=main")
        contenu = lu.get("content") if isinstance(lu, dict) else None
        if not isinstance(contenu, str):
            raise RuntimeError(f"{fiche} illisible au dépôt public")
        texte = base64.b64decode(contenu).decode("utf-8")
        crons = MOTIF_CRON.findall(texte)
        passages = passages_du_public(f"actions/workflows/{fiche}/runs?per_page=30")
        for p in passages:
            if isinstance(p, dict) and p.get("status") != "completed":
                fautes.append(f"{fiche} : passage {p.get('id')} {p.get('status')}")
        crees = [datetime.datetime.fromisoformat(str(p.get("created_at")).replace("Z", "+00:00"))
                 for p in passages if isinstance(p, dict) and p.get("event") == "schedule" and p.get("created_at")]
        for cron in crons:
            for t in departs_dans(cron, t0 - datetime.timedelta(minutes=RETARD_GITHUB_MIN),
                                  t0 + datetime.timedelta(minutes=fenetre_min)):
                h = t.astimezone(PARIS).strftime("%a %d-%m %Hh%M")
                if t >= t0:
                    prevus.append(f"{fiche} : départ prévu {h} (cron « {cron} ») dans la fenêtre de {fenetre_min} min")
                elif not any(c >= t for c in crees):
                    prevus.append(f"{fiche} : départ de {h} (cron « {cron} ») pas encore parti, GitHub peut le lancer "
                                  f"jusqu'à {RETARD_GITHUB_MIN} min en retard")
        vus.append(f"{fiche} : {len(crons)} horaire(s)")
    if fautes:
        raise Rouge(" ; ".join(fautes + prevus))
    if prevus:
        return Averti(prevus + ["s'il part entre la fusion et la copie au dépôt public, ce circuit trouvera le public en "
                                "retard et refusera de tourner (A-629) : vérifier son passage après l'installation"])
    return [" · ".join(vus) + f" — aucun départ ni passage vivant d'ici {fenetre_min} min"]


def controle_c5(racine, d):
    """C5 — Clone à jour avec main, résultats retenus présents, disque suffisant ; vieux résultats : un avertissement.

    ① RÔLE — Contrôle C5.
    ② CONTEXTE D'APPEL — `controler`, par `jouer`, après C2 (il lit d["series"] et d["prouves"]).
    ③ ENTRÉE — `racine` · `d`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes de constat (Averti si le clone garde d'anciens résultats) ; lève Rouge avec les
      commandes de réparation.
      [rend: 1]
    ⑥ TRAITEMENT — origin/main locale = main distante ; références locales sous RL.BRANCHES_DES_RESULTATS : celles
      d'un autre passage que ceux retenus par C2 sont ANCIENNES (Averti) ; celle de chaque code prouvé, à son passage,
      doit exister (INSTALLER les lit, Rouge sinon) ; place libre ≥ SEUIL_DISQUE_OCTETS.
    ⑦ UNITÉ — Octets.
    ⑧ POURQUOI — Incidents : INSTALLER à plus de 20 min avec 4 773 références (A-1529) ; disque à 829 Mo le
      18-12-2026. Depuis le 28-12-2026 (A-1680), les anciennes références avertissent : elles ralentissent
      l'installation, elles ne la rendent pas fausse. Le manque de place refuse toujours.
    ⑨ CE QUI CLOCHE — Sans passage retenu (C2 rouge ou « aucune »), toute référence de résultats est ancienne.
      Une référence d'un passage retenu dont le code n'est pas prouvé par CE passage (rejoué plus tard) n'est pas dite
      ancienne : elle ne gêne pas INSTALLER, qui prend la plus récente.
      Depuis le 20-12-2026, `lire_le_distant` met origin/main à jour avant ce contrôle : sa première vérification
      (origin/main locale = main distante) ne rougit plus que si le distant bouge entre les deux ; gardée telle quelle.
    ⑩ EFFET — Lit git et le disque.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    fautes, rangement = [], []
    local = L.git(racine, "rev-parse", "-q", "--verify", "refs/remotes/origin/main").stdout.strip()
    if local != d["main"]:
        fautes.append(f"origin/main locale {local[:9] or 'absente'} ≠ main distante {d['main'][:9]} : git fetch origin main")
    refs = git_ok(racine, "for-each-ref", "--format=%(refname)", RL.BRANCHES_DES_RESULTATS).split()
    series = [str(p) for p in d.get("series") or []]
    anciennes = [r for r in refs if r[len(RL.BRANCHES_DES_RESULTATS):].split("/")[0] not in series]
    if anciennes and not series:
        # 19-12-2026 à 14h43 : le Chat a relevé « grep -v '/None/' » ; sans série retenue, rien n'est jugé ancien
        # ni nommé : C2 dit pourquoi, et C5 le dit au lieu de proposer d'effacer.
        rangement.append(f"{len(anciennes)} référence(s) epreuves-longues présente(s), mais aucune série retenue par C2 : "
                      "impossible de dire lesquelles sont anciennes (voir C2 : série incomplète, en cours ou absente)")
    elif anciennes:
        rangement.append(f"{len(anciennes)} référence(s) epreuves-longues ancienne(s) (autre passage que "
                      f"{', '.join(series)}) : git for-each-ref --format='delete %(refname)' {RL.BRANCHES_DES_RESULTATS} | "
                      f"grep -v -E '/({'|'.join(series)})/' | git update-ref --stdin")
    manquent = [(c, p) for c, p in d.get("prouves") or [] if f"{RL.BRANCHES_DES_RESULTATS}{p}/{c}" not in refs]
    if manquent:
        fautes.append(f"{len(manquent)} référence(s) des envois retenus absente(s) du clone (INSTALLER les lit) : "
                      "git fetch origin " + " ".join(
                          f"'+refs/heads/epreuves-longues/{p}/*:refs/remotes/origin/epreuves-longues/{p}/*'"
                          for p in sorted({p for _, p in manquent})))
    libre = shutil.disk_usage(racine).free
    if libre < SEUIL_DISQUE_OCTETS:
        fautes.append(f"disque : {libre // 1024 ** 2} Mo libres < {SEUIL_DISQUE_OCTETS // 1024 ** 2} Mo exigés")
    if fautes:
        raise Rouge(" ; ".join(fautes + rangement))
    if rangement:
        return Averti(rangement + [f"l'installation sera plus lente, pas fausse ; {libre // 1024 ** 2} Mo libres"])
    return [f"main à jour ({d['main'][:9]}), {len(refs)} référence(s) de résultats toutes des envois retenus, "
            f"{libre // 1024 ** 2} Mo libres"]


def resultats_distants(racine, d, code):
    """Rend chaque passage de `code` présent AU DISTANT, avec son RESULTAT.json lu par l'objet récupéré.

    ① RÔLE — Donner à C12 les résultats que la porte du calibrage lira APRÈS l'installation (elle lit le dépôt), et
      non ceux que le clone garde (C5 fait effacer tout ce qui n'est pas la série).
    ② CONTEXTE D'APPEL — `controle_c12`, une fois.
    ③ ENTRÉE — `racine` · `d` : la photographie de `lire_le_distant` (d["resultats"]) · `code` : un code d'épreuve
      (exemple réel : « EssaisRessemblance »).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste, triée par passage croissant, des couples (passage entier, dictionnaire lu ou
      None quand RESULTAT.json manque, ne se lit pas ou n'est pas un dictionnaire) — la forme de
      RESULTATS_DES_EPREUVES_LONGUES.resultats_d_une_epreuve.
      [rend: 1]
    ⑥ TRAITEMENT — Aucun passage au distant → [] ; sinon `git fetch --refmap=` des branches de résultats du code
      (objets seuls, aucune référence créée : N1 du superviseur du 19-12-2026) ; puis `lire_un_resultat` par sha
      distant.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — Superviseur R-759 du 20-12-2026, BQ2 : EssaisRessemblance rejoué ROUGE (passage 101) sur la pointe
      de la branche, après la série ; le clone n'en gardait pas la référence ; la porte, sur main fusionnée, l'a lu.
    ⑨ CE QUI CLOCHE — Double la lecture de `resultats_d_une_epreuve` (même chemin, RL.DOSSIER_DES_RESULTATS), parce
      que celle-ci ne lit que les références locales du clone. Un résultat publié entre la photographie et la porte
      n'est pas vu (⑨ (c) du programme).
    ⑩ EFFET — Récupère des objets (FETCH_HEAD) ; aucune référence.
    ⑪ TERMINAISON — Rend la main, ou lève RuntimeError (git). Un de mes appels peut-il ne pas revenir ? Non : git
      passe par LIVRER.lancer, borné.
      [sort: non]
    """
    distants = sorted(d["resultats"].get(code, []))
    if not distants:
        return []
    git_ok(racine, "fetch", "-q", "--no-tags", "--refmap=", "origin",
           *(f"{PREFIXE_DES_RESULTATS_DISTANTS}{p}/{code}" for p, _ in distants))
    lus = []
    for p, sha in distants:
        texte = lire_un_resultat(racine, p, code, sha, "RESULTAT.json")
        try:
            res = json.loads(texte) if texte else None
        except ValueError:
            res = None
        lus.append((p, res if isinstance(res, dict) else None))
    return lus


def controle_c12(racine, d):
    """C12 — Après l'installation, la porte du calibrage de k (EssaisRessemblance) restera-t-elle ouverte ?

    ① RÔLE — Contrôle C12 (A-1560) : refuser une installation qui changerait du code sans que la porte du calibrage
      de k, jugée par SA PROPRE sélection, trouve un résultat vert pour le code qui sera fusionné.
    ② CONTEXTE D'APPEL — `controler`, par `jouer`, après C2 (il lit d["relue"] et d["pointe"]).
    ③ ENTRÉE — `racine` · `d`.
    ④ CONDITIONS D'ENTRÉE — origin/<branche> du clone égale d["pointe"] (`lire_le_distant`).
    ⑤ SORTIE — UNE valeur : les lignes de constat ; lève Rouge.
      [rend: 1]
    ⑥ TRAITEMENT — (1) Sans pointe relue (C2 rouge) → Rouge. (2) INSTALLER.code_change_par(racine, relue) : les
      chemins changés depuis la base avec origin/main qui ne sont pas des notes (echanges/, archives/, registre des
      travaux) ou qui sont exécutables (R-708) ; aucun → vert. (3) Les résultats de
      CONTRATS_DES_FICHIERS.CODE_DU_CALIBRAGE_DE_K AU DISTANT (`resultats_distants`). (4) La sélection de la porte,
      APPELÉE : garder ceux dont « pointe_jouee » vaut pour la pointe de la branche — d["pointe"], celle
      qu'INSTALLER.fusionner fusionne (« merge --no-ff origin/<branche> ») — selon
      PORTES_DU_PREMIER_VERDICT.meme_code_du_calibrage ; aucun → Rouge ; puis
      PORTES_DU_PREMIER_VERDICT.resultat_qui_fait_foi (un descendant l'emporte ; entre branches, un rouge l'emporte).
      (5) Un résultat illisible PLUS RÉCENT que celui qui fait foi → Rouge (la porte refuse de même). (6) Son
      « code_de_sortie » doit être l'ENTIER 0 (la porte : pas de tolérance du code 1), sinon Rouge.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — A-1560 (19-12-2026, 23h04) : après l'installation de travail-temoin-2 (main 89170d06a),
      PORTES_DU_PREMIER_VERDICT.refus_du_calibrage rendait « aucun résultat GitHub de EssaisRessemblance joué sur le
      même code que le code jugé » ; le contrôle d'avant installation était tout vert. Superviseur R-759 du
      20-12-2026, BQ2 : la version précédente jugeait avec la règle d'INSTALLER (plus grand passage parmi les
      ancêtres de la pointe relue) ; EssaisRessemblance rejoué ROUGE sur la pointe de la branche (commit du RELU,
      notes seules) → C12 vert, INSTALLER installait, la porte de main fusionnée refusait. Deux implémentations d'une
      même chose divergent toujours (R-708) : on appelle la sélection de la porte. Pourquoi pas refus_du_calibrage
      entier : il juge le HEAD d'un clone propre (`_refus_du_code_juge`) ; le commit de fusion n'existe pas avant
      l'installation, et la pointe de la branche est le code qu'il fusionne.
    ⑨ CE QUI CLOCHE — (a) La boucle autour des deux appels (lisibles, illisibles, plus récent illisible, entier 0)
      recopie celle de refus_du_calibrage : seules la notion de « même code » et la désignation sont appelées.
      (b) La porte juge le commit de fusion, pas la pointe de la branche : si main a reçu du code depuis la base,
      la porte peut refuser là où ce contrôle est vert ; INSTALLER (G1, G2) juge ces changements, pas ce contrôle.
      (c) Une livraison qui ne change aucun chemin hors notes est dite verte même si la porte de main est DÉJÀ fermée :
      ce n'est pas cette livraison qui la ferme (non éprouvé contre la vraie porte). (d) `meme_code_du_calibrage`
      peut lire le fichier des cours de `racine` (JUGE_DES_STRATEGIES) ; une panne devient IMPOSSIBLE par `jouer`.
      (e) Plus large que la porte sur (2) : un chemin de robot (ecrits_sur_main) changé par la branche exige aussi
      le calibrage — faux rouge, sens sûr.
    ⑩ EFFET — Lit git ; récupère des objets (FETCH_HEAD), aucune référence.
    ⑪ TERMINAISON — Rend la main, ou lève Rouge.
      [sort: non]
    """
    if "relue" not in d:
        raise Rouge("aucune pointe relue acceptée par l'installeur (voir C2) : rien ne dit quel code s'installera")
    change = I.code_change_par(racine, d["relue"])
    k = C.CODE_DU_CALIBRAGE_DE_K
    if not change:
        return [f"la livraison ne change aucun chemin hors notes (INSTALLER.code_change_par) : le calibrage {k} "
                "de main n'est pas touché par elle"]
    tete = d["pointe"]   # la pointe qu'INSTALLER.fusionner fusionne
    retenus, illisibles = [], []
    for passage, res in resultats_distants(racine, d, k):
        jouee = res.get("pointe_jouee") if isinstance(res, dict) else None
        if not isinstance(jouee, str) or not re.fullmatch(r"[0-9a-f]{40}", jouee):
            illisibles.append(passage)
        elif PO.meme_code_du_calibrage(racine, jouee, tete):        # la règle de la porte, appelée (BQ2, R-708)
            retenus.append((passage, res))
    quoi = f"la livraison change {len(change)} chemin(s) hors notes ({', '.join(change[:3])})"
    if not retenus:
        raise Rouge(f"{quoi} et aucun résultat de {k} au distant ne vaut pour la pointe {tete[:9]} selon la porte "
                    f"(PORTES_DU_PREMIER_VERDICT.meme_code_du_calibrage) : après l'installation, refus_du_calibrage "
                    f"refusera (A-1560) — ajouter `{k}` à la note et rejouer la série")
    passage, res = PO.resultat_qui_fait_foi(racine, retenus, L.git)   # la désignation de la porte, appelée
    plus_recents = [p for p in illisibles if p > passage]
    if plus_recents:
        raise Rouge(f"résultat(s) de {k} plus récent(s) que le passage {passage}, illisible(s) : "
                    f"{', '.join(map(str, plus_recents))} — la porte refusera")
    sortie = res.get("code_de_sortie")
    if type(sortie) is not int or sortie != 0:
        raise Rouge(f"{quoi} ; le résultat de {k} qui fera foi pour la porte (le plus proche du code fusionné) : "
                    f"passage {passage}, code de sortie {sortie!r}, commit {res['pointe_jouee'][:9]} — pas vert : "
                    "après l'installation, refus_du_calibrage refusera")
    return [f"{k} vert au passage {passage} sur {res['pointe_jouee'][:9]}, retenu par la sélection de la porte pour la "
            f"pointe {tete[:9]} ; {quoi}"]


def textes_python(racine, pointe):
    """Rend le texte de chaque fichier .py du dépôt à la pointe.

    ① RÔLE — Lire en une fois le code que C7 parcourt.
    ② CONTEXTE D'APPEL — `controle_c7`.
    ③ ENTRÉE — `racine` · `pointe`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : dict chemin → texte.
      [rend: 1]
    ⑥ TRAITEMENT — git ls-tree -r ; un seul « git cat-file --batch » pour tous les .py.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Des centaines de « git show » un par un seraient lents.
    ⑨ CE QUI CLOCHE — Un fichier non UTF-8 est lu avec remplacement.
    ⑩ EFFET — Lit git.
    ⑪ TERMINAISON — Rend la main (cat-file borné à 300 s).
      [sort: non]
    """
    chemins = [c for c in git_ok(racine, "ls-tree", "-r", "--name-only", pointe).splitlines() if c.endswith(".py")]
    entree = "".join(f"{pointe}:{c}\n" for c in chemins).encode()
    p = subprocess.run(["git", "-C", racine, "cat-file", "--batch"], input=entree, capture_output=True, timeout=300)
    if p.returncode != 0:
        raise RuntimeError("git cat-file --batch a échoué")
    out, i = {}, 0
    for c in chemins:
        fin = p.stdout.index(b"\n", i)
        entete = p.stdout[i:fin].split()
        taille = int(entete[2])
        out[c] = p.stdout[fin + 1:fin + 1 + taille].decode("utf-8", "replace")
        i = fin + 1 + taille + 1
    return out


def ce_que_charge(depart, textes):
    """Rend les fichiers .py qu'un fichier charge, de proche en proche, par leur NOM cité dans le texte.

    ① RÔLE — La fermeture de ce qu'une épreuve peut lire.
    ② CONTEXTE D'APPEL — `controle_c7`.
    ③ ENTRÉE — `depart` : chemin d'un .py · `textes` : `textes_python`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble des chemins atteints (départ compris).
      [rend: 1]
    ⑥ TRAITEMENT — Chaque mot du texte égal au nom (sans .py) d'un fichier du dépôt ajoute ce fichier ; jusqu'à
      fermeture.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une épreuve charge ses programmes par « import X », « charger(…X.py) » ou un chemin : tous portent
      le NOM. Un mot qui le cite sans le charger compte aussi (⑨ a du module : sens sûr).
    ⑨ CE QUI CLOCHE — Un nom construit par morceaux (« X" + ".py ») n'est pas vu.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Boucle bornée par le nombre de fichiers.
      [sort: non]
    """
    par_nom = {}
    for c in textes:
        par_nom.setdefault(os.path.basename(c)[:-3], []).append(c)
    vus, pile = set(), [depart]
    while pile:
        c = pile.pop()
        if c in vus or c not in textes:
            continue
        vus.add(c)
        for mot in set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", textes[c])):
            pile.extend(par_nom.get(mot, ()))
    return vus


def controle_c7(racine, d):
    """C7 — Une épreuve que la note NOMME sans la mettre dans la liste à jouer lit-elle un fichier changé ?

    ① RÔLE — Contrôle C7 : toute épreuve écartée par la note (nommée dans son texte, absente de la liste « à jouer
      sur GitHub ») porte une affirmation implicite « elle ne lit rien de ce qui change » ; le programme la PROUVE ou
      la casse.
    ② CONTEXTE D'APPEL — `controler`, par `jouer`.
    ③ ENTRÉE — `racine` · `d`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes de constat ; lève Rouge en nommant chaque épreuve écartée et le fichier
      changé qu'elle lit.
      [rend: 1]
    ⑥ TRAITEMENT — Fichiers changés base..pointe hors notes (LIVRER.changes_hors_permis, R-708). Épreuves écartées :
      chaque code de la table cité ENTRE ACCENTS GRAVES dans la note (`TestDArrivee`), ou dont le chemin du fichier
      y figure, qui n'est ni dans les codes à jouer ni une famille dont la tranche 0 y est. Accents graves et pas mot
      nu : mesuré le 19-12-2026, « E1 » (une famille de la table) figure en mot nu dans la note de travail-temoin
      comme numéro d'un défaut (« Trou d'épreuve E1 ») — faux rouge ; la note de 12h33 citait `TestDArrivee` entre
      accents graves. Pour chacune : sa fermeture (`ce_que_charge`) ; si un
      texte de la fermeture porte le nom d'un fichier changé (nom complet, ou nom sans .py pour un .py), ou si la
      fermeture contient ce fichier, Rouge.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Incident du 19-12-2026 à 12h33 : la note (commit 0304896bd) écartait TestDArrivee et
      RepetitionGenerale (« seul un fichier d'épreuve sans lien change ») ; ils chargeaient
      tests/EPREUVES_J_PORTE_D_ENTREE_Mer_11-11-2026.py. « Ne lit pas » se prouve, ne s'affirme pas. Pourquoi les
      seules épreuves NOMMÉES et pas toute la table : mesuré le 19-12-2026 sur travail-temoin, 91 épreuves de la
      table « lisent » un fichier changé (CONTRATS_DES_FICHIERS.py est chargé presque partout, BACKLOG_DECISIONS.md
      est cité dans les textes) : exiger les 91 rendrait le contrôle toujours rouge, donc inutile.
    ⑨ CE QUI CLOCHE — Voir ⑨ a du module (sur-approximation). Une épreuve écartée sans être NOMMÉE dans la note
      n'est pas jugée : l'affirmation n'existe alors pas, et le choix des épreuves reste au relecteur.
    ⑩ EFFET — Lit git.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    change = [c for c in L.changes_hors_permis(racine, d["base"], d["pointe"]) if c]
    if not change:
        return ["aucun fichier changé hors des notes"]
    codes = d["codes"] if "codes" in d else codes_de_la_note(racine, d)[0]
    note = git_ok(racine, "show", f"{d['pointe']}:{L.NOTE}")
    table = json.loads(git_ok(racine, "show", f"{d['pointe']}:{L.TABLE}")).get("epreuves_longues", {})
    forme = L.constantes_du_fabricant(racine).get("forme_de_tranche")
    cites = {m.strip() for m in re.findall(r"`([^`\n]+)`", note)}
    textes = None
    ecartees, fautes = [], []
    for code, e in sorted(table.items()):
        chemin = e.get("chemin") if isinstance(e, dict) else None
        if code in codes or (forme and isinstance(e, dict) and isinstance(e.get("tranches"), int)
                             and (forme % (code, 0)) in codes):
            continue
        if code not in cites and (not chemin or chemin not in note):
            continue
        ecartees.append(code)
        textes = textes if textes is not None else textes_python(racine, d["pointe"])
        if not chemin or chemin not in textes:
            fautes.append(f"{code} : son fichier {chemin} est introuvable à la pointe, rien ne prouve qu'il ne lit rien")
            continue
        ferme = ce_que_charge(chemin, textes)
        lus = [c for c in change if c in ferme or any(
            os.path.basename(c) in textes[f] or (c.endswith(".py") and re.search(
                r"\b" + re.escape(os.path.basename(c)[:-3]) + r"\b", textes[f])) for f in ferme)]
        lus.sort(key=lambda c: (c not in ferme, c))   # d'abord les fichiers CHARGÉS, puis les noms seulement cités
        if lus:
            fautes.append(f"{code} est écartée par la note mais lit {', '.join(lus[:3])}{' …' if len(lus) > 3 else ''}")
    if fautes:
        raise Rouge(" ; ".join(fautes))
    return [f"{len(change)} fichier(s) changé(s) ; {len(ecartees)} épreuve(s) nommée(s) et écartée(s) par la note"
            + (f" ({', '.join(ecartees)})" if ecartees else "") + " : aucune ne lit un fichier changé"]


def controle_c8(racine, d):
    """C8 — Un fichier de la branche qui part au public porte-t-il une ligne de donnees/, un lien ou un jeton ?

    ① RÔLE — Contrôle C8, par le contrôle même du fabricant, appelé avant l'envoi.
    ② CONTEXTE D'APPEL — `controler`, par `jouer`.
    ③ ENTRÉE — `racine` (ses donnees/ sont lues) · `d` : ses commits « main » et « pointe » (leurs donnees/ aussi).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes de constat ; lève Rouge avec les refus du fabricant.
      [rend: 1]
    ⑥ TRAITEMENT — Les fichiers changés base..pointe (git diff, sans les supprimés) sont posés VIDES dans un dossier
      temporaire ; FABRIQUER_LE_CIRCUIT_PUBLIC.code_a_publier et fiches_a_publier sur ce dossier disent lesquels
      partent au public ; ceux-là seuls sont extraits à la pointe ; refus_avant_publication(racine, ces chemins, source=dossier, main, pointe)
      les juge : la même fonction, et les mêmes commits, qu'à la publication.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Incident du 19-12-2026 à 11h42 : une ligne réelle de donnees/ dans un fichier à publier ; le refus
      venait à la publication, après l'envoi. R-708 : ligne_de_donnees_publiee est appelée par
      refus_avant_publication, jamais recopiée. Main ET la pointe : A-1686 (29-12-2026).
    ⑨ CE QUI CLOCHE — Seuls les fichiers CHANGÉS par la branche sont jugés. Le reste : ⑨ de refus_avant_publication.
    ⑩ EFFET — Écrit puis efface un dossier temporaire.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    F = L.charger(os.path.join(ICI, "FABRIQUER_LE_CIRCUIT_PUBLIC.py"), "FABRICANT_POUR_LE_CONTROLE")
    changes = [c for c in git_ok(racine, "diff", "--no-renames", "--name-only", "--diff-filter=d", "-z",
                                 d["base"], d["pointe"]).split("\0") if c]
    tmp = tempfile.mkdtemp(prefix="controle_c8_")
    try:
        # ① un SQUELETTE (fichiers vides) de tout ce qui change : le fabricant dit lesquels partent au public, par sa
        # propre propriété (R-708) ; ② seuls ceux-là sont extraits en entier. Mesuré le 19-12-2026 à 14h50 : extraire
        # tous les fichiers changés (gros témoins sous archives/) dépassait 300 s sur travail-temoin.
        for c in changes:
            p = os.path.join(tmp, c)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "wb").close()
        chemins = F.code_a_publier(tmp) + [F.FICHES_PRIVEES.replace(os.sep, "/") + "/" + f for f in F.fiches_a_publier(tmp)]
        for c in chemins:
            r = subprocess.run(["git", "-C", racine, "show", f"{d['pointe']}:{c}"], capture_output=True, timeout=120)
            if r.returncode != 0:
                raise RuntimeError(f"{c} illisible à la pointe")
            with open(os.path.join(tmp, c), "wb") as f:
                f.write(r.stdout)
        refus = F.refus_avant_publication(racine, chemins, source=tmp, main=d["main"], pointe=d["pointe"])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if refus:
        raise Rouge(" ; ".join(refus))
    return [f"{len(chemins)} fichier(s) changé(s) partent au public ; aucun refus du fabricant"]


def patch_id(racine, sha):
    """Rend le patch-id stable d'un commit, ou None.

    ① RÔLE — Reconnaître un même changement sous deux commits (rebâti, cherry-pick).
    ② CONTEXTE D'APPEL — `controle_c9`, pour les commits non cités.
    ③ ENTRÉE — `racine` · `sha`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le patch-id (texte), ou None (FUSION — commit à plus d'un parent —, commit sans
      différence, ou git en échec).
      [rend: 1]
    ⑥ TRAITEMENT — Une fusion rend None sans calcul ; sinon git show sha | git patch-id --stable.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne du 19-12-2026, C9 : « cité, ou couvert par un patch-id identique » ; la même méthode que la
      PARTIE A de echanges/REPRISE.md (piège 2 : patch-id IDENTIQUE après un rebâti). Pas de patch-id pour une
      fusion : git patch-id ignore les morceaux d'un diff combiné (@@@) et ne hache que les en-têtes de fichier ; deux
      fusions à conflit sur le même fichier avaient donc le même patch-id, et une fusion NON citée, qui ajoutait une
      ligne jamais relue, passait au vert par celui d'une fusion citée (cassure 4.1 du superviseur R-759 du
      20-12-2026, tour 4, piège T).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit git.
    ⑪ TERMINAISON — Rend la main (borné à 120 s).
      [sort: non]
    """
    if len(git_ok(racine, "rev-list", "--parents", "-n", "1", sha).split()) != 2:   # une fusion : jamais de patch-id
        return None
    s = L.git(racine, "show", sha)
    p = subprocess.run(["git", "-C", racine, "patch-id", "--stable"], input=s.stdout, capture_output=True,
                       text=True, timeout=120)
    return (p.stdout.split() or [None])[0]


def controle_c9(racine, d):
    """C9 — Chaque commit de code de la livraison est-il couvert par un rapport de superviseur R-759 ?

    ① RÔLE — Contrôle C9.
    ② CONTEXTE D'APPEL — `controler`, par `jouer`.
    ③ ENTRÉE — `racine` · `d`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes de constat ; lève Rouge en nommant les commits non couverts.
      [rend: 1]
    ⑥ TRAITEMENT — Commits = git log --full-history --format=%H base..pointe -- tests programmes (--full-history :
      sans lui, git écarte une fusion identique à UN de ses parents sur ces dossiers — défaut 1.4 du superviseur
      R-759 du 20-12-2026, piège N : une fusion qui reprend tout le lot et jette une garde de main n'était jamais vue). Rapports = fichiers
      echanges/RAPPORT_SUPERVISEUR_* à la pointe. Un commit est COUVERT si un rapport cite un préfixe (7 à 40
      caractères hexadécimaux) de son sha, ou si un commit cité a le même patch-id (git patch-id --stable).
      UNE FUSION EST UN COMMIT COMME LES AUTRES : elle n'a pas de patch-id, elle doit donc être CITÉE par un rapport.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-759 : toute retouche d'épreuve ou de contrôle a un superviseur. Incidents : Cowork RC-1
      (18-12-2026 à 21h58) et RD-1 (23h32) — du code livré sans superviseur sur son sha. Les fusions : RK-2 du RELU
      de Cowork du 20-12-2026 (04h12) — trois fusions vides (caf9096a8, a8af83168, 2288400ec) comptées comme code
      sans rapport, car leur patch-id est None. Trois réparations qui ÉCARTAIENT les fusions « sans apport »
      (--cc, puis --remerge-diff, puis --full-history) ont chacune laissé une porte : une fusion qui jette du code
      relu, une fusion élaguée par git log, un renommage venu de l'extérieur qui porte une ligne jamais relue
      (superviseurs R-759 du 20-12-2026, tours 1 à 3, rapports echanges/RAPPORT_SUPERVISEUR_C9_ET_TAILLE_*). Verdict
      du tour 3 suivi : ARRÊTER ET SIMPLIFIER — aucune fusion n'est écartée ; chacune se fait citer (coût mesuré sur
      cette livraison : 4 fusions).
    ⑨ CE QUI CLOCHE — Le rapport prouve qu'un superviseur a VU le sha, pas son verdict (DE FOND, RUSTINE…). Une
      fusion automatique PROPRE peut réunir deux côtés relus chacun en un ensemble cassé (défaut 1.5 du superviseur :
      un côté importe un nom que l'autre renomme) : C9 ne le voit pas, seules les épreuves jouées à la pointe le
      rattrapent.
    ⑩ EFFET — Lit git.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    commits = git_ok(racine, "log", "--full-history", "--format=%H", f"{d['base']}..{d['pointe']}", "--",
                     *DOSSIERS_DES_COMMITS_DE_CODE).split()
    if not commits:
        return ["aucun commit de code (tests, programmes) dans la livraison"]
    rapports = [c for c in git_ok(racine, "ls-tree", "-r", "--name-only", d["pointe"], "--", "echanges/").splitlines()
                if MOTIF_DES_RAPPORTS.match(c)]
    cites = set()
    for r in rapports:
        cites.update(MOTIF_SHA.findall(git_ok(racine, "show", f"{d['pointe']}:{r}")))

    nus = [c for c in commits if not any(c.startswith(t) for t in cites)]
    if not nus:
        return [f"{len(commits)} commit(s) de code, tous cités dans {len(rapports)} rapport(s)"]
    cites_commits = set()
    for t in cites:
        v = L.git(racine, "rev-parse", "-q", "--verify", f"{t}^{{commit}}")
        if v.returncode == 0:
            cites_commits.add(v.stdout.strip())
    ids_cites = {patch_id(racine, c) for c in cites_commits} - {None}
    nus = [c for c in nus if patch_id(racine, c) not in ids_cites]
    if nus:
        raise Rouge(f"{len(nus)} commit(s) de code sans rapport de superviseur ({len(rapports)} rapport(s) lus) : "
                    + ", ".join(c[:9] for c in nus))
    return [f"{len(commits)} commit(s) de code, tous cités ou de même patch-id dans {len(rapports)} rapport(s)"]


def gestes_du_chat():
    """Rend les deux lignes GESTE DU CHAT (C1, C10), que ce programme ne peut pas mesurer.

    ① RÔLE — Dire au Chat le geste exact, sans prétendre l'avoir fait.
    ② CONTEXTE D'APPEL — `controler`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des deux lignes.
      [rend: 1]
    ⑥ TRAITEMENT — Texte fixe.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — C1 : relève attendue sans vérifier. C10 : session bloquée de 0h10 à 10h25 après un fire_trigger.
      Les outils list_triggers et fire_trigger sont ceux du Chat, hors du dépôt.
    ⑨ CE QUI CLOCHE — Voir ⑨ d du module.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return [
        "C1 GESTE DU CHAT — NON MESURÉ PAR CE PROGRAMME. Appeler list_triggers et afficher, pour la relève Cowork : "
        "enabled vrai, next_run_at (converti en heure de Paris), dernier passage SUCCEEDED. Sans cet affichage dans le "
        "même message, ne rien annoncer qui dépende de la relève.",
        "C10 GESTE DU CHAT — NON MESURABLE DANS LE DÉPÔT. Ne jamais appeler fire_trigger quand Jean-Luc peut être "
        "absent (incident : session bloquée de 0h10 à 10h25). Le rendre impossible : refuser l'outil fire_trigger "
        "dans les permissions — réglage que seul Jean-Luc peut poser (A-1550).",
    ]


def jouer(nom, fonction, *args):
    """Joue un contrôle et rend (nom, statut, texte) ; une exception imprévue devient IMPOSSIBLE.

    ① RÔLE — Une seule façon de jouer chaque contrôle.
    ② CONTEXTE D'APPEL — `controler`, une fois par contrôle.
    ③ ENTRÉE — `nom` (« C2 ») · `fonction` · `args`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : le nom reçu, le statut (VERT, AVERTI, ROUGE ou IMPOSSIBLE) et le texte (les lignes rendues par
      `fonction`, jointes par « ; », ou le message de l'exception).
      [rend: 3]
    ⑥ TRAITEMENT — Lignes de type Averti → AVERTI ; Rouge → ROUGE ; toute autre exception (git, gh via LIVRER.Arret, lecture) → IMPOSSIBLE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner ne passe jamais pour vert.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux du contrôle.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        lignes = fonction(*args)
        return nom, AVERTI if isinstance(lignes, Averti) else VERT, " ; ".join(lignes)
    except Rouge as e:
        return nom, ROUGE, str(e)
    except Exception as e:  # noqa: BLE001 — R-734 : tout le reste est « pas pu mesurer »
        return nom, IMPOSSIBLE, f"{type(e).__name__} : {e}"


def geste_qui_repare(nom, statut, texte):
    """Rend le geste à faire quand un contrôle refuse.

    ① RÔLE — Un geste juste : on ne demande pas d'attendre un circuit que personne n'a pu voir.
    ② CONTEXTE D'APPEL — `controler`, sous chaque contrôle ROUGE ou IMPOSSIBLE.
    ③ ENTRÉE — `nom` : « C4 » · `statut` : ROUGE ou IMPOSSIBLE · `texte` : le motif du contrôle.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le geste, en une phrase.
      [rend: 1]
    ⑥ TRAITEMENT — Motif « distant : » (rien n'a été lu) : branche absente si ROUGE, GitHub muet si IMPOSSIBLE. Sinon,
      IMPOSSIBLE : GitHub muet pour C3 et C4, qui ne lisent que lui ; la mesure à refaire pour les autres. ROUGE : GESTES.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur du 29-12-2026, défaut D2 : GitHub muet, le programme disait « attendre la fin du circuit
      nommé » alors qu'aucun circuit n'était nommé.
    ⑨ CE QUI CLOCHE — Un horaire illisible dans la fiche d'un circuit (C4) reçoit aussi le geste « GitHub ».
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if texte.startswith("distant : "):
        return GESTE_BRANCHE_ABSENTE if statut == ROUGE else GESTE_GITHUB
    if statut == IMPOSSIBLE:
        return GESTE_GITHUB if nom in ("C3", "C4") else GESTE_IMPOSSIBLE
    return GESTES[nom]


def controler(racine, branche, maintenant, fenetre_min):
    """Joue les contrôles mesurés (CONTROLES_MESURES) dans l'ordre ; rend les lignes et le code de sortie.

    ① RÔLE — Le passage complet.
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `racine` · `branche` · `maintenant` (datetime aware) · `fenetre_min`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des lignes · le code de sortie (0, 3 ou 4).
      [rend: 2]
    ⑥ TRAITEMENT — `lire_le_distant` (en échec : tous les contrôles mesurés prennent son statut) ; C2
      (`serie_retenue`), C3, C4, C5, C7, C8, C9, C12 ; gestes C1, C10 ; verdict : ROUGE l'emporte (3), puis
      IMPOSSIBLE (4), sinon 0 (AVERTI compris). Sous chaque contrôle qui refuse, une ligne « À FAIRE Cn — geste »
      (`geste_qui_repare`). La ligne VERDICT nomme les contrôles par CONTROLES_MESURES (N3 du superviseur du
      19-12-2026 : le texte « C2 à C9 » était resté après l'ajout de C11).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir le module.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux des contrôles.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    noms = CONTROLES_MESURES
    d, statut, texte = None, VERT, ""
    try:
        d = lire_le_distant(racine, branche)
    except Rouge as e:
        statut, texte = ROUGE, str(e)
    except Exception as e:  # noqa: BLE001 — R-734
        statut, texte = IMPOSSIBLE, f"{type(e).__name__} : {e}"
    if d is None:
        resultats = [(n, statut, f"distant : {texte}") for n in noms]
    else:
        resultats = [jouer("C2", serie_retenue, racine, d),
                     jouer("C3", controle_c3, racine, d),
                     jouer("C4", controle_c4, racine, d, maintenant, fenetre_min),
                     jouer("C5", controle_c5, racine, d),
                     jouer("C7", controle_c7, racine, d),
                     jouer("C8", controle_c8, racine, d),
                     jouer("C9", controle_c9, racine, d),
                     jouer("C12", controle_c12, racine, d)]
    lignes = []
    for n, s, t in resultats:
        lignes.append(f"{n} {s} — " + " ".join(t.split()))   # une ligne par contrôle : INSTALLER les lit
        if CODE_DE[s]:
            lignes.append(f"À FAIRE {n} — {geste_qui_repare(n, s, t)}")
    lignes += gestes_du_chat()
    statuts = {s for _, s, _ in resultats}
    avertis = [n for n, s, _ in resultats if s == AVERTI]
    code = 3 if ROUGE in statuts else 4 if IMPOSSIBLE in statuts else 0
    verts = (f"{', '.join(n for n in CONTROLES_MESURES if n not in avertis)} VERTS"
             + (f", {', '.join(avertis)} avec AVERTISSEMENT" if avertis else ""))
    lignes.append("VERDICT : " + {0: f"{verts} — installer est permis SI les gestes C1 et C10 sont faits et "
                                     "affichés", 3: "NE PAS INSTALLER — un contrôle est ROUGE",
                                  4: "NE PAS INSTALLER — un contrôle n'a pas pu se faire (R-734)"}[code]
                  + f" ({branche}, {maintenant.astimezone(PARIS).strftime('%d-%m-%Y %Hh%M')} Paris)")
    return lignes, code


def main(argv):
    """Lit la ligne de commande, joue les contrôles, imprime, sort.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D'APPEL — Ligne de commande (voir ② du module).
    ③ ENTRÉE — `argv` sans le nom du programme.
    ④ CONDITIONS D'ENTRÉE — Une branche « travail-… » ; options connues.
    ⑤ SORTIE — UNE valeur : le code de sortie (2 si l'appel est mal formé).
      [rend: 1]
    ⑥ TRAITEMENT — Options (une valeur mal formée de --fenetre-min ou --maintenant → code 2, jamais une trace) ;
      `controler` ; impression.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — N4 du superviseur du 19-12-2026 : une valeur mal formée finissait en trace Python, code 1.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    racine, fenetre, maintenant, branches = os.getcwd(), FENETRE_MIN, datetime.datetime.now(PARIS), []
    for a in argv:
        if a.startswith("--racine="):
            racine = a.split("=", 1)[1]
        elif a.startswith("--fenetre-min="):
            try:
                fenetre = int(a.split("=", 1)[1])
            except ValueError:
                print(f"ARRET — --fenetre-min attend un nombre entier de minutes : {a}")
                return 2
        elif a.startswith("--maintenant="):
            try:
                maintenant = datetime.datetime.strptime(a.split("=", 1)[1], "%Y-%m-%dT%H:%M").replace(tzinfo=PARIS)
            except ValueError:
                print(f"ARRET — --maintenant attend AAAA-MM-JJTHH:MM : {a}")
                return 2
        elif a.startswith("--"):
            print(f"ARRET — option inconnue : {a}")
            return 2
        else:
            branches.append(a)
    if len(branches) != 1 or not branches[0].startswith("travail-"):
        print("ARRET — usage : CONTROLER_AVANT_D_INSTALLER.py travail-… [--racine=…] [--fenetre-min=N] "
              "[--maintenant=AAAA-MM-JJTHH:MM]")
        return 2
    lignes, code = controler(os.path.abspath(racine), branches[0], maintenant, fenetre)
    print("\n".join(lignes))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
