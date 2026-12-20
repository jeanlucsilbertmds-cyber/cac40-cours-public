#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ETAT_DES_TRAVAUX.py — Ven 20-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. « Ce programme dit, pour chaque version en attente (branche travail-*), où elle en est et ce qu'il
faut faire ensuite, en ne lisant que des PREUVES (git et GitHub) ; il sert à ce que le pilotage ne se fasse plus de
mémoire. » Demande de Jean-Luc du 20-11-2026 entre 19h42 et 22h00 : « tout doit être sous forme de programme et
tourner, optimisé » ; « il y a des machines entières qui ne travaillent pas alors qu'il y a un énorme boulot à faire ».
Conception : etudes/ORDONNANCEUR_CONCEPTION_Ven_20-11-2026.md (branche travail-ordonnanceur), § 4 « chaque statut est
tiré d'une preuve extérieure » et livraison L1 « l'observateur, qui ne lance rien ». Ce programme est cet observateur,
réduit aux branches : il ne lance rien et n'écrit rien au dépôt.

① RÔLE — Ranger chaque branche travail-* du dépôt privé dans UN état, et dire sa PROCHAINE ACTION :
  ÉCRITURE · À ÉPROUVER · EN ÉPREUVE · ÉPREUVE ROUGE · À RELIRE · DÉPLOYABLE · INSTALLÉE.
② CONTEXTE D'APPEL — À la main par le Chat, ou par programmes/ALARME_DES_MACHINES_OISIVES.py qui l'importe :
  python3 -B programmes/ETAT_DES_TRAVAUX.py [--depot=CHEMIN] [--gh=PROGRAMME] [--public=PROPRIETAIRE/NOM]
                                           [--sans-fetch] [--json] [--tout]
③ ENTRÉE — Un clone git du dépôt privé (par défaut le dossier parent de programmes/) et le programme gh. Lus :
  les branches origin/travail-* ; sur chacune echanges/A_RELIRE.md (date, codes « ## À JOUER SUR GITHUB ») et
  echanges/RELU.md (date, ligne « ## VERDICT : … ») ; les branches de résultats origin/*/<passage>/<CODE> et leur
  RESULTAT.json ; dans origin/main, le dernier journal du circuit public où le fabricant a IMPRIMÉ la largeur qu'il a
  calculée (largeur et fiches des circuits longs — LUES, jamais recopiées, R-708) ; les passages GitHub du dépôt
  public par « gh run list » (titres « places p+n »), « gh workflow list » et « gh run view ».
④ CONDITIONS D'ENTRÉE — git et gh lancés sans invite ; gh authentifié pour le dépôt public.
⑤ SORTIE — Un tableau lisible, ou du JSON avec --json. Code de sortie : 0 l'état est rendu · 2 IMPOSSIBLE, une source
  n'a pas pu être lue (git ou gh) et RIEN n'est rangé (R-734) · 5 PLANTAGE (exception imprévue, jamais un verdict).
⑥ TRAITEMENT — fetch (sauf --sans-fetch) · lire la largeur publiée · relever les résultats d'épreuves longues et la pointe
  jouée de chacun · relever les passages GitHub vivants · pour chaque branche : relever les faits, puis `ranger`.
⑦ UNITÉ — Heures de Paris à l'affichage ; secondes depuis l'époque Unix dans le JSON ; des fils (machines GitHub).
⑧ POURQUOI — Le 20-11-2026, trois faits : Cowork a rejoué des épreuves que GitHub jouait au même moment ; des étapes
  étaient « en cours » sans travail réel ; le Chat ne voit l'état qu'à ses réveils. Un état tiré des preuves, recalculé
  à chaque appel, ne dépend d'aucune mémoire.
⑨ CE QUI CLOCHE — (a) Un verdict autre que « DÉPLOYABLE » tout court ou « DÉPLOYABLE (défauts acceptés : règle A-1057 —
  <liste>) » (par exemple « DÉPLOYABLE APRÈS CORRECTIONS »), ou un RELU qui pose une QUESTION POUR JEAN-LUC, renvoie
  la branche en ÉCRITURE : règle la plus stricte ; le juge est `est_deployable`, le même qu'INSTALLER (R-708). (b) Une branche née de
  main sans aucun commit, ou qui n'ajoute que la note, le RELU et archives/, est rangée INSTALLÉE. (c) Un passage vivant est rattaché à une
  branche par son nom (headBranch), pas par sa pointe. (d) Épreuves, relecture et installation valent tant que le
  CODE est le même (`meme_code` : la différence ne touche que echanges/ et archives/) ; la relecture est rattachée à
  la « pointe relue » écrite dans l'en-tête du RELU. (e) Le registre etudes/REGISTRE_DES_TRAVAUX/ de travail-livrer-2 est
  un JOURNAL DE LANCEMENTS (étape, branche, exécutant, identifiant, lancé, fini, résultat) : il ne range pas une
  branche, il n'est donc pas lu ici. (f) Le dépôt public est nommé par défaut ici : le fabricant ne l'écrit pas en
  constante.
⑩ EFFET — Lit git et GitHub ; « git fetch » met à jour les références distantes du clone. N'écrit aucun fichier.
⑪ TERMINAISON — Sort du programme par sys.exit ; chaque appel à git ou gh est borné (DELAI_S secondes).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
DELAI_S = 120
PUBLIC_PAR_DEFAUT = "jeanlucsilbertmds-cyber/cac40-cours-public"
JOURNAUX = "rapports/journal_du_circuit/"
# La ligne que le fabricant IMPRIME pour chaque fiche publiée (« largeur : <fiche> : famille … · groupe … · largeur N »),
# relevée au journal du 21-11-2026 (passage 44846586835).
MOTIF_LARGEUR = re.compile(r"(?m)^largeur : (\S+\.ya?ml) : famille (.+?) · groupe (.+?) · largeur (\d+)\s*$")
# Le titre qu'un passage des circuits longs porte depuis l'étape FILE-2 : « … places <première>+<nombre> ».
# La ligne de TOTAL que le fabricant imprime après les lignes par fiche : la largeur de CHAQUE GROUPE compté
# (« … : circuit-du-soir 1 + demande-de-serie 1 + series-longues 18 = 20 (limite du compte : 20) »).
MOTIF_TOTAL = re.compile(r"(?m)^largeur : circuits qui peuvent tourner ensemble sans attendre : (.+?) = (\d+)\b")
# Ancré en fin de titre, comme le relais du fabricant le lit (RELU Cowork L3 du 21-11-2026, 02h15).
MOTIF_PLACES = re.compile(r" places (\d+)\+(\d+)$")
JOURNAUX_LUS_AU_PLUS = 50
NOTE, RELU = "echanges/A_RELIRE.md", "echanges/RELU.md"
ETATS = ("ÉCRITURE", "À ÉPROUVER", "EN ÉPREUVE", "ÉPREUVE ROUGE", "À RELIRE", "DÉPLOYABLE", "INSTALLÉE")
RENDU, IMPOSSIBLE, PLANTAGE = 0, 2, 5
MOTIF_POINTE_DU_JOURNAL = re.compile(r"source de la publication : le commit ([0-9a-f]{7,40}) du dépôt privé")
MOTIF_VERDICT = re.compile(r"^\s*(#{1,6}\s*)?(\d+\s*·\s*)?\**VERDICT( EN UNE LIGNE)?\**\s*(:|$)")
MOTIF_POINTE_RELUE = re.compile(r"(?i)pointe relue\W{0,12}([0-9a-f]{7,40})")
# La seule valeur de verdict qui s'installe, avec ou sans la liste des défauts acceptés d'office (A-1057) ; lue par
# `est_deployable`, le seul juge (R-708).
MOTIF_DEPLOYABLE = re.compile(r"^DÉPLOYABLE(\s*\(\s*(?i:défauts acceptés)\s*:\s*(?i:règle) A-1057\s*[—–-]\s*[^()\s][^()]*\))?$")
# La BASE RELUE (R-767, décision de Jean-Luc du 09-12-2026 à 19h06) : la ligne exacte « base relue : <sha de 40
# caractères> » que Cowork écrit dans l'en-tête de chaque RELU — le commit DEPUIS lequel il a relu
# (« git diff <base>..<pointe relue> », <base> = « git merge-base origin/main origin/<branche> »). Mise en forme
# Markdown tolérée autour (puce, gras, code), le reste de la ligne non. Lue par INSTALLER.verifier_la_base_relue ;
# écrite ici une seule fois, à côté des autres motifs du RELU (R-708).
MOTIF_BASE_RELUE = re.compile(r"(?im)^[\s>*_`-]*base relue\s*:\s*[*_`]*([0-9a-f]{40})[*_`]*\s*$")
# Une question laissée à Jean-Luc par le relecteur (A-1057 ①) ; lue par `question_pour_jean_luc`.
MOTIF_QUESTION = re.compile(r"(?i)^[\s#*_-]*QUESTION POUR JEAN-LUC\b")
# HORS DU CODE : ce que le relecteur et l'auteur écrivent sans changer le programme éprouvé (la note, le RELU, les
# archives). Une différence limitée à ces dossiers ne rend caduques ni les épreuves, ni la relecture, ni l'installation.
HORS_CODE = ("echanges/", "archives/")
TABLE_DES_EPREUVES = "tests/LANCEMENT_DES_EPREUVES.json"


class Impossible(Exception):
    """Une source n'a pas pu être lue.

    ① RÔLE — Porter jusqu'à `main` le fait qu'une source (git, gh, le fabricant) est illisible.
    ② CONTEXTE D'APPEL — Levée par `commande` et par les lecteurs ; attrapée par `main` et par l'alarme.
    ③ ENTRÉE — Le message, en français.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : un contrôle qui n'a pas pu tourner rend un code non nul, jamais un état partiel.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


def commande(arguments, dossier=None, tolere=False):
    """Lance une commande et rend sa sortie.

    ① RÔLE — Le seul endroit où ce programme lance git ou gh.
    ② CONTEXTE D'APPEL — Tous les lecteurs de ce programme.
    ③ ENTRÉE — `arguments` : la liste des mots de la commande · `dossier` : le dossier courant, ou None ·
      `tolere` : vrai si un code non nul est une réponse attendue (par exemple « merge-base --is-ancestor »).
    ④ CONDITIONS D'ENTRÉE — Le premier mot est un programme trouvable.
    ⑤ SORTIE — UNE valeur : le couple n'est pas rendu ; avec `tolere`, le code de sortie (entier) ; sinon le texte
      de la sortie standard.
      [rend: 1]
    ⑥ TRAITEMENT — Lancer avec un délai de DELAI_S secondes ; lever Impossible si le programme manque, si le délai
      passe, ou si le code est non nul sans `tolere`.
    ⑦ UNITÉ — Secondes pour le délai.
    ⑧ POURQUOI — Un appel qui échoue en silence rendrait un état faux (R-734).
    ⑨ CE QUI CLOCHE — La sortie d'erreur n'est montrée que tronquée.
    ⑩ EFFET — Lance un processus.
    ⑪ TERMINAISON — Rend la main ou lève ; l'appel est borné par le délai.
      [sort: non]
    """
    try:
        r = subprocess.run(arguments, cwd=dossier, capture_output=True, text=True, errors="replace",
                           timeout=DELAI_S)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Impossible(f"{arguments[0]} {arguments[1] if len(arguments) > 1 else ''} : {type(e).__name__}")
    if tolere:
        return r.returncode
    if r.returncode != 0:
        raise Impossible(f"« {' '.join(arguments[:4])} … » rend {r.returncode} : {r.stderr.strip()[:200]}")
    return r.stdout


def git(depot, *arguments):
    """Lance git dans le dépôt.

    ① RÔLE — Raccourci de `commande` pour git.
    ② CONTEXTE D'APPEL — Les lecteurs de git de ce programme.
    ③ ENTRÉE — `depot` : le clone · `arguments` : les mots après « git ».
    ④ CONDITIONS D'ENTRÉE — `depot` est un clone git.
    ⑤ SORTIE — UNE valeur : le texte de la sortie.
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `commande` avec « git -C depot ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un seul chemin vers git.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    return commande(["git", "-C", depot] + list(arguments))


def heure_paris(secondes):
    """Écrit une date en heure de Paris.

    ① RÔLE — Afficher une date lisible.
    ② CONTEXTE D'APPEL — L'affichage du tableau.
    ③ ENTRÉE — `secondes` : secondes depuis l'époque Unix, ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « JJ-MM HHhMM », ou « — ».
      [rend: 1]
    ⑥ TRAITEMENT — Conversion par zoneinfo Europe/Paris.
    ⑦ UNITÉ — Heure de Paris.
    ⑧ POURQUOI — Les instructions du projet datent tout en heure de Paris.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if secondes is None:
        return "—"
    return datetime.fromtimestamp(secondes, PARIS).strftime("%d-%m %Hh%M")


def largeur_publiee(depot):
    """Lit la largeur des circuits longs que le fabricant a CALCULÉE et IMPRIMÉE à sa dernière publication.

    ① RÔLE — Donner la largeur des circuits longs, leur groupe et le nom de leurs fiches, sans recopier un chiffre ni
      dépendre d'un nom de constante du fabricant.
    ② CONTEXTE D'APPEL — `etat_des_travaux`, une fois.
    ③ ENTRÉE — `depot` : le clone.
    ④ CONDITIONS D'ENTRÉE — origin/main porte des journaux du circuit public (rapports/journal_du_circuit/) dont l'un
      au moins contient les lignes « largeur : … » imprimées par le fabricant.
    ⑤ SORTIE — UNE valeur : un dict {largeur, groupe, fiches_longues, largeurs_par_fiche, journal}.
      [rend: 1]
    ⑥ TRAITEMENT — Remonter les commits de origin/main qui touchent les journaux (au plus JOURNAUX_LUS_AU_PLUS) ; dans
      le premier qui porte des lignes MOTIF_LARGEUR, regrouper les fiches par groupe ; les circuits longs sont LE
      groupe que PLUSIEURS fiches partagent (propriété : ils se partagent les places) ; sa largeur est celle que la
      LIGNE DE TOTAL (MOTIF_TOTAL) donne pour ce groupe — le fabricant y compte chaque groupe pour la plus large de
      ses fiches. Refus (Impossible) : aucun groupe partagé · plusieurs groupes partagés · groupe absent de la ligne
      de total.
    ⑦ UNITÉ — Des fils (jobs GitHub simultanés).
    ⑧ POURQUOI — R-708. Le 21-11-2026 à 01h41, l'installation de travail-file-2 a supprimé GROUPE_DES_MACHINES_LONGUES
      et fait de PARTS_EN_MEME_TEMPS une expression : la lecture par noms de constantes du tour 2 a rendu « fabricant
      illisible » (passage 44845541079). Ce que le fabricant imprime survit à un renommage interne.
    ⑨ CE QUI CLOCHE — La largeur est celle de la DERNIÈRE PUBLICATION journalisée, pas celle du code de main tant
      qu'aucun passage n'a publié. Un changement du texte des lignes imprimées rend Impossible (voulu, R-734).
      Tour 4 (RELU Cowork L1, 21-11-2026, 02h15) : les fiches d'un même groupe n'impriment PAS toutes la même
      largeur — journal réel 508221965 (20-11-2026, 23h03 UTC) : certifier_la_version.yml 15, les deux autres 18,
      groupe series-longues compté 18 au total ; l'égalité exigée au tour 3 rendait Impossible sur tout journal
      d'avant le 21-11-2026 à 01h52.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    commits = git(depot, "log", f"-{JOURNAUX_LUS_AU_PLUS}", "--format=%H", "origin/main", "--", JOURNAUX).split()
    for c in commits:
        lignes, totaux = [], []
        for f in git(depot, "show", "--name-only", "--format=", c).splitlines():
            if f.startswith(JOURNAUX) and f.endswith(".log"):
                texte = git(depot, "show", f"{c}:{f}")
                lignes += MOTIF_LARGEUR.findall(texte)
                totaux += MOTIF_TOTAL.findall(texte)
        if not lignes:
            continue
        par_groupe = {}
        for fiche, _famille, groupe, largeur in lignes:
            par_groupe.setdefault(groupe, {})[fiche] = int(largeur)
        partages = {g: f for g, f in par_groupe.items() if len(f) >= 2}
        if not partages:
            raise Impossible(f"journal {c[:9]} : aucun groupe partagé par plusieurs fiches")
        if len(partages) > 1:
            raise Impossible(f"journal {c[:9]} : plusieurs groupes partagés {sorted(partages)}")
        groupe, fiches = next(iter(partages.items()))
        largeur_du_groupe = None
        for detail, _somme in totaux:
            for morceau in detail.split(" + "):
                nom, _, n = morceau.strip().rpartition(" ")
                if nom == groupe and n.isdigit():
                    largeur_du_groupe = int(n)
        if largeur_du_groupe is None:
            raise Impossible(f"journal {c[:9]} : la ligne de total ne donne pas la largeur du groupe « {groupe} »")
        return {"largeur": largeur_du_groupe, "groupe": groupe, "fiches_longues": sorted(fiches),
                "largeurs_par_fiche": fiches, "journal": c}
    raise Impossible(f"aucune ligne « largeur : » dans les {len(commits)} derniers journaux de origin/main")


def table_des_codes(depot, ref):
    """Rend la table des épreuves longues de la branche : le dict « epreuves_longues » (code → entrée).

    ① RÔLE — Donner la liste fermée des codes qu'une note peut demander, et pour chaque famille son N de tranches
      (lot TRANCHES-GÉNÉRIQUES, 09-12-2026 : la lecture de la note déplie les familles avec la table de LA MÊME
      pointe que la note).
    ② CONTEXTE D'APPEL — `faits_d_une_branche`.
    ③ ENTRÉE — `depot` : le clone · `ref` : la branche.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le dict « epreuves_longues » de tests/LANCEMENT_DES_EPREUVES.json sur la branche ; vide
      ({}) si la table manque ou ne porte pas cette section.
      [rend: 1]
    ⑥ TRAITEMENT — « git cat-file -e » puis « git show », lecture JSON.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un code est ce que la table connaît : une propriété, pas une forme d'écriture (RELU Cowork I1 du
      20-11-2026, 22h25 : « - **File** — … » n'était pas lu).
    ⑨ CE QUI CLOCHE — Une table qui n'est pas du JSON est traitée comme vide : la note sera alors « illisible ».
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    if commande(["git", "-C", depot, "cat-file", "-e", f"{ref}:{TABLE_DES_EPREUVES}"], tolere=True) != 0:
        return {}
    try:
        table = json.loads(git(depot, "show", f"{ref}:{TABLE_DES_EPREUVES}"))
    except ValueError:
        return {}
    longues = table.get("epreuves_longues") if isinstance(table, dict) else None
    return longues if isinstance(longues, dict) else {}


_LECTURE = []   # (module LIVRER, constantes du fabricant), chargés une fois par `lecture_des_notes`


def lecture_des_notes():
    """Rend (LIVRER, constantes du fabricant) : la seule lecture des notes, chargée à côté de ce fichier.

    ① RÔLE — Donner à `codes_a_jouer` la lecture de LIVRER (LIVRER.codes_a_jouer) et le fabricant qu'elle consulte
      (forme des codes de tranche, dépliage des familles), sans recopier une ligne (R-708).
    ② CONTEXTE D'APPEL — `codes_a_jouer`, une fois (le résultat est gardé dans _LECTURE).
    ③ ENTRÉE — — (LIVRER.py et FABRIQUER_LE_CIRCUIT_PUBLIC.py à côté de ce fichier).
    ④ CONDITIONS D'ENTRÉE — Les deux fichiers sont à côté de celui-ci et s'importent ; sinon Impossible (R-734 : une
      note qu'on ne sait pas lire ne passe jamais pour « rien à jouer »).
    ⑤ SORTIE — DEUX valeurs : le module LIVRER ; le dict de LIVRER.constantes_du_fabricant.
      [rend: 2]
    ⑥ TRAITEMENT — importlib par le chemin ; LIVRER.constantes_du_fabricant avec le chemin du fabricant voisin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Lot TRANCHES-GÉNÉRIQUES (09-12-2026) : ETAT avait sa propre lecture des notes, qui divergeait de
      celle de LIVRER qu'INSTALLER applique (superviseur R-759 du lot : note « LivrerSabotsT0, LivrerSabotsT1 » → LIVRER
      2 codes, ETAT 0 code et 2 lignes illisibles ; et la note réelle de origin/main, titrée « ÉPREUVES LONGUES A JOUER
      SUR GITHUB », n'était pas reconnue ici). Chargement paresseux : les épreuves qui posent ETAT_DES_TRAVAUX.py SEUL
      dans un dossier et ne lisent aucune note n'en dépendent pas.
    ⑨ CE QUI CLOCHE — REPLI SILENCIEUX : un fabricant voisin sans `deplier_les_familles` (d'avant le 09-12-2026) donne
      « deplier » = None, et la lecture ne déplie ni n'exige alors les familles entières, sans le dire — ici comme
      dans LIVRER et INSTALLER (même lecture). · Le fabricant voisin est celui de la version qui tourne, la table celle de la branche lue : une
      branche dont le fabricant change FORME_D_UNE_TRANCHE serait lue avec l'ancienne forme (même réserve que LIVRER
      et INSTALLER, qui lisent le fabricant de leur racine).
    ⑩ EFFET — Exécute LIVRER et le fabricant comme modules (constantes, une lecture de CONTRATS_DES_FICHIERS).
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    if not _LECTURE:
        import importlib.util
        ici = os.path.dirname(os.path.abspath(__file__))
        try:
            sp = importlib.util.spec_from_file_location("LIVRER_POUR_ETAT", os.path.join(ici, "LIVRER.py"))
            livrer = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(livrer)
            fab = livrer.constantes_du_fabricant(None, os.path.join(ici, "FABRIQUER_LE_CIRCUIT_PUBLIC.py"))
        except Exception as e:   # une lecture absente n'est jamais « rien à jouer »
            raise Impossible(f"lecture des notes (LIVRER.py et le fabricant à côté d'ETAT_DES_TRAVAUX) illisible : "
                             f"{type(e).__name__} : {e}")
        _LECTURE.append((livrer, fab))
    livrer, fab = _LECTURE[0]
    return livrer, fab


def codes_a_jouer(note, table):
    """Relève les codes de la section « À JOUER SUR GITHUB » d'une note, par la SEULE lecture, celle de LIVRER.

    ① RÔLE — Dire quelles épreuves longues la note demande, et ce qui, dans la section, ne se lit pas — exactement
      comme INSTALLER le jugera (il applique la même lecture).
    ② CONTEXTE D'APPEL — `faits_d_une_branche` (donc INSTALLER, l'alarme, PUBLIER_LES_VERSIONS_EN_ATTENTE) ; les
      épreuves.
    ③ ENTRÉE — `note` : le texte de echanges/A_RELIRE.md · `table` : le dict « epreuves_longues » de la table de la
      MÊME branche (`table_des_codes`).
    ④ CONDITIONS D'ENTRÉE — `lecture_des_notes` se charge ; sinon Impossible.
    ⑤ SORTIE — DEUX valeurs : la liste des codes à demander, dans l'ordre, sans doublon, familles dépliées en leurs
      tranches · la liste de ce qui ne se lit pas : les noms sans code de LIVRER.codes_a_jouer (dont le refus
      « FAMILLE INCOMPLÈTE — … »), et, pour une section vide (prose seule, ou rien), une phrase qui le dit.
      [rend: 2]
    ⑥ TRAITEMENT — LIVRER.codes_a_jouer(note, table, fabricant) ; « vide » → une ligne illisible ; « absente » et
      « aucune » → aucun code et rien d'illisible (comme avant ce lot).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Lot TRANCHES-GÉNÉRIQUES (09-12-2026), R-708 : deux lectures d'une même note divergeaient (voir ⑧ de
      `lecture_des_notes`). Une section vide fait refuser INSTALLER : elle est illisible ici aussi (une section en prose
      seule l'était déjà ; une section sans aucune ligne rendait « rien »).
    ⑨ CE QUI CLOCHE — Une note SANS la section rend « rien » ici (branche rangée À RELIRE, cas E3 de l'épreuve), alors
      qu'INSTALLER la refuserait (« section absente ») : écart gardé tel quel, consigné. · La lecture de LIVRER ne lit
      qu'un code par puce : « - **A, B** — … » (forme relevée le
      20-11-2026), que l'ancienne lecture d'ici acceptait, est désormais illisible ici comme dans INSTALLER. · Réserve du
      ⑨ de FABRIQUER_LE_CIRCUIT_PUBLIC.deplier_les_familles (famille de moulinette déposée en bloc).
    ⑩ EFFET — Aucun (hors le premier chargement de la lecture).
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    livrer, fab = lecture_des_notes()
    codes, sans, etat = livrer.codes_a_jouer(note, table, fab)
    if etat == "vide":
        sans = sans + ["section « À JOUER SUR GITHUB » vide (ni code, ni « aucune »)"]
    return codes, sans


def lignes_hors_des_blocs(texte):
    """Rend les lignes d'un texte qui sont hors des blocs de code, avec leur rang.

    ① RÔLE — Écrire une seule fois le saut des blocs de code d'un RELU (R-708).
    ② CONTEXTE D'APPEL — `verdict_du_relu`, `question_pour_jean_luc`.
    ③ ENTRÉE — `texte` : le texte entier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des (rang dans texte.splitlines(), ligne), dans l'ordre.
      [rend: 1]
    ⑥ TRAITEMENT — Une ligne qui commence (après ses blancs) par « ``` » ouvre ou ferme un bloc, et n'est pas
      rendue ; les lignes d'un bloc ne sont pas rendues.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — RELU Cowork L4, 21-11-2026, 02h15 : un RELU qui CITE « VERDICT : DÉPLOYABLE » d'un ancien RELU dans
      un bloc de code était rangé à installer ; la question à Jean-Luc citée dans un bloc ne doit pas non plus compter.
    ⑨ CE QUI CLOCHE — Un bloc ouvert et jamais fermé avale la fin du texte.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    rendu, dans_un_bloc = [], False
    for i, ligne in enumerate(texte.splitlines()):
        if ligne.lstrip().startswith("```"):
            dans_un_bloc = not dans_un_bloc
            continue
        if not dans_un_bloc:
            rendu.append((i, ligne))
    return rendu


def verdict_du_relu(relu):
    """Relève le verdict d'un RELU.

    ① RÔLE — Lire la ligne « ## VERDICT : … ».
    ② CONTEXTE D'APPEL — `faits_d_une_branche`.
    ③ ENTRÉE — `relu` : le texte de echanges/RELU.md.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte du verdict, ou "" s'il n'y en a pas.
      [rend: 1]
    ⑥ TRAITEMENT — Hors des blocs de code (`lignes_hors_des_blocs`), première ligne qui OUVRE par « VERDICT »
      (précédé ou non de « # », d'un numéro et de « ** ») suivi de « : » ou de la fin de ligne ; le texte après « : »,
      ou, s'il n'y en a pas, la première ligne non vide qui suit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relevé du 20-11-2026 sur les RELU des branches travail-* : 10 écrivent « ## VERDICT » seul, le
      verdict à la ligne suivante ; celui de travail-file-2 écrit « VERDICT : À REPRENDRE » sans « ## » ; travail-e3b
      « ## 0 · VERDICT : … » ; travail-e4 et travail-livrer « ## VERDICT EN UNE LIGNE », le verdict dessous.
      Les blocs de code sont sautés (RELU Cowork L4, 21-11-2026, 02h15) : un RELU qui CITE « VERDICT : DÉPLOYABLE »
      d'un ancien RELU avant son propre verdict était rangé à installer.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    lignes = relu.splitlines()
    for i, ligne in lignes_hors_des_blocs(relu):
        if MOTIF_VERDICT.match(ligne):
            reste = ligne.split(":", 1)[1].strip() if ":" in ligne else ""
            if reste:
                return reste
            suite = [x.strip() for x in lignes[i + 1:] if x.strip()]
            return suite[0] if suite else ""
    return ""


def est_deployable(verdict):
    """Dit si une valeur de verdict autorise l'installation — LE SEUL JUGE de cette valeur (R-708).

    ① RÔLE — Trancher DÉPLOYABLE contre tout le reste, pour tous les programmes qui lisent un RELU de Cowork.
    ② CONTEXTE D'APPEL — `ranger` (ici) ; programmes/INSTALLER.py (`juger_le_relu`, étape ①) ; le détecteur « relu »
      de programmes/ADAPTATEUR_EXECUTION_CAC40.py (branche travail-r505-OUT1, pas encore sur main).
    ③ ENTRÉE — `verdict` : la valeur de la ligne de verdict, telle que l'appelant l'a lue (`verdict_du_relu` ici, la
      valeur du titre unique « ## VERDICT : » dans INSTALLER).
    ④ CONDITIONS D'ENTRÉE — Une chaîne (vide permise : elle est refusée).
    ⑤ SORTIE — UNE valeur : vrai si, une fois retirés les signes de mise en forme « * », « ` », « _ » et les blancs
      des deux bouts, la valeur est exactement « DÉPLOYABLE », ou exactement « DÉPLOYABLE (défauts acceptés : règle
      A-1057 — <liste non vide>) » ; faux pour tout le reste.
      [rend: 1]
    ⑥ TRAITEMENT — Retirer la mise en forme ; comparer à MOTIF_DEPLOYABLE, ancré au début et à la fin : après le mot
      DÉPLOYABLE, seule la parenthèse A-1057 peut suivre, fermée en fin de valeur, sans autre parenthèse dedans.
      Refusés, entre autres : « DÉPLOYABLE APRÈS CORRECTIONS », « NON DÉPLOYABLE… », « PAS DÉPLOYABLE… »,
      « DÉPLOYABLE ? », « DÉPLOYABLE. <réserve> », « DÉPLOYABLE · CLORE … », une parenthèse sans « règle A-1057 »
      ou sans liste.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1057 (décision de Jean-Luc du 26-11-2026 à 16h09, « 1 ») : un défaut non bloquant qui ne fausse
      le verdict d'aucune stratégie est accepté d'office, et le relecteur écrit alors « DÉPLOYABLE (défauts acceptés :
      règle A-1057 — <liste>) ». INSTALLER n'acceptait que « DÉPLOYABLE » seul et a refusé cette forme le 29-11-2026
      à 03h48 (A-1136) puis le 02-12-2026 (« verdict « DÉPLOYABLE (défauts acceptés : règle A-1057 — E8-1, E8-2,
      E8-3, E8-4, E8-5) » : seul « DÉPLOYABLE » s'installe ») ; décision de Jean-Luc du 02-12-2026 à 11h40 :
      « Corriger INSTALLER ». Deux juges existaient (celui-ci, qui acceptait en plus « DÉPLOYABLE. … » et
      « · CLORE … », et la comparaison exacte d'INSTALLER) : deux écritures d'une même règle divergent toujours
      (R-708) ; il n'en reste qu'une, ici. « DÉPLOYABLE. <réserve> » accepté était le défaut OUT1-6 du RELU de Cowork
      du 02-12-2026 ; la règle la plus stricte prime.
    ⑨ CE QUI CLOCHE — (a) Une liste de défauts qui contient elle-même une parenthèse (« N-99 (important) ») est
      refusée : refus du bon côté, le relecteur réécrit sans parenthèse. (b) « défauts acceptés » et « règle » sont
      comparés sans tenir compte de la casse ; le mot DÉPLOYABLE, lui, exactement. (c) La présence d'une question à
      Jean-Luc dans le RELU n'est PAS jugée ici (la valeur seule) : c'est `question_pour_jean_luc`, que chaque
      appelant doit appeler aussi.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return MOTIF_DEPLOYABLE.match(re.sub(r"[*`_]", "", verdict).strip()) is not None


def question_pour_jean_luc(relu):
    """Rend la première ligne du RELU qui pose une QUESTION POUR JEAN-LUC, ou "".

    ① RÔLE — Dire qu'un RELU attend une décision de Jean-Luc : il ne s'installe pas, quel que soit son verdict.
    ② CONTEXTE D'APPEL — `faits_d_une_branche` (ici) ; programmes/INSTALLER.py (`juger_le_relu`).
    ③ ENTRÉE — `relu` : le texte entier de echanges/RELU.md.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la ligne trouvée, sans ses blancs de bout, ou "" s'il n'y en a pas.
      [rend: 1]
    ⑥ TRAITEMENT — Hors des blocs de code (`lignes_hors_des_blocs`), première ligne qui OUVRE, après d'éventuels
      « # », « - », « * », « _ » et blancs, par « QUESTION POUR JEAN-LUC » (casse ignorée).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1057, geste ① : si un défaut est bloquant ou peut fausser le verdict d'une stratégie, « pas de
      DÉPLOYABLE et la question va à Jean-Luc ». Les RELU de Cowork l'écrivent en tête, sous la forme « QUESTION POUR
      JEAN-LUC (R5-39, …) : … » (echanges/RELU_PRECEDENT_travail-r505-INDICE_second_RELU_Cowork_29-11-2026_17h02.md,
      ligne 5). Consigne du Chat du 02-12-2026 (lot INSTFIX) : une ligne « QUESTION POUR JEAN-LUC » en tête du RELU
      est refusée. La ligne est cherchée dans TOUT le RELU, pas seulement en tête : la règle la plus stricte prime.
    ⑨ CE QUI CLOCHE — Une ligne « ## QUESTION POUR JEAN-LUC : aucune » est comptée comme une question (refus du bon
      côté). Une question écrite autrement (« Décision pour Jean-Luc », « à trancher par Jean-Luc ») n'est pas vue.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    for _, ligne in lignes_hors_des_blocs(relu):
        if MOTIF_QUESTION.match(ligne):
            return ligne.strip()
    return ""


def resultats_github(depot):
    """Relève tous les résultats d'épreuves longues rendus au dépôt privé.

    ① RÔLE — Dire, pour chaque pointe jouée, le code de sortie de chaque épreuve.
    ② CONTEXTE D'APPEL — `etat_des_travaux`, une fois.
    ③ ENTRÉE — `depot` : le clone.
    ④ CONDITIONS D'ENTRÉE — Une branche de résultat est une référence origin/<x>/<passage>/<CODE> (passage en
      chiffres) qui porte rapports/epreuves_longues/<passage>/<CODE>/RESULTAT.json : c'est ce fichier qui la désigne,
      pas le nom <x>.
    ⑤ SORTIE — DEUX valeurs : un dict {pointe complète : {code : {sortie, passage, heure}}} où, pour un même code et
      une même pointe, le résultat le plus récent l'emporte · la liste des branches de résultats (RESULTAT.json
      présent) sans pointe lisible.
      [rend: 2]
    ⑥ TRAITEMENT — Lister les branches ; lire RESULTAT.json ; la pointe jouée vient de son champ « pointe_jouee »
      ou « pointe » s'il existe, sinon de la ligne « source de la publication : le commit … du dépôt privé » du
      journal rapports/journal_du_circuit/circuit_<passage>_*_jouer_<CODE>.log ; l'abréviation se résout en pointe
      complète par git.
    ⑦ UNITÉ — Secondes Unix pour l'heure (celle du commit de la branche de résultat).
    ⑧ POURQUOI — RESULTAT.json du passage 44804954374 ne porte pas la pointe ; son journal la porte (0787558b1e26).
    ⑨ CE QUI CLOCHE — Une pointe abrégée que le clone ne connaît pas est rangée sans pointe.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    refs = git(depot, "for-each-ref", "--format=%(refname:short) %(committerdate:unix)", "refs/remotes/origin/*/*/*")
    par_pointe, sans_pointe = {}, []
    for ligne in refs.splitlines():
        ref, heure = ligne.rsplit(" ", 1)
        morceaux = ref.split("/")
        if len(morceaux) != 4 or not morceaux[2].isdigit():
            continue
        passage, code = morceaux[2], morceaux[3]
        fichiers = git(depot, "ls-tree", "-r", "--name-only", ref).splitlines()
        chemin = f"rapports/epreuves_longues/{passage}/{code}/RESULTAT.json"
        if chemin not in fichiers:
            continue
        try:
            resultat = json.loads(git(depot, "show", f"{ref}:{chemin}"))
        except ValueError:
            sans_pointe.append(ref)
            continue
        pointe = resultat.get("pointe_jouee") or resultat.get("pointe") or ""
        if not pointe:
            for f in fichiers:
                if f.startswith(f"rapports/journal_du_circuit/circuit_{passage}_") and f.endswith(f"_jouer_{code}.log"):
                    m = MOTIF_POINTE_DU_JOURNAL.search(git(depot, "show", f"{ref}:{f}"))
                    if m:
                        pointe = m.group(1)
                        break
        complete = ""
        if pointe and commande(["git", "-C", depot, "cat-file", "-e", pointe + "^{commit}"], tolere=True) == 0:
            complete = git(depot, "rev-parse", pointe + "^{commit}").strip()
        if not complete:
            sans_pointe.append(ref)
            continue
        deja = par_pointe.setdefault(complete, {}).get(code)
        if deja is None or int(heure) >= deja["heure"]:
            par_pointe[complete][code] = {"sortie": resultat.get("code_de_sortie"), "passage": passage,
                                          "heure": int(heure)}
    return par_pointe, sans_pointe


def passages_github(gh, public, fiches_longues, par_fiche=False):
    """Relève les passages GitHub vivants et les places qu'ils occupent.

    ① RÔLE — Dire ce qui tourne sur GitHub, et combien de places des circuits longs sont prises.
    ② CONTEXTE D'APPEL — `etat_des_travaux`, une fois.
    ③ ENTRÉE — `gh` : le programme gh · `public` : « propriétaire/nom » du dépôt public · `fiches_longues` : les noms
      de fichier des fiches longues, lus au journal du fabricant · `par_fiche` : vrai → une liste par fiche longue
      (« --workflow <fiche> », 100 passages chacune) au lieu des 100 derniers passages de tous les circuits.
    ④ CONDITIONS D'ENTRÉE — gh authentifié.
    ⑤ SORTIE — DEUX valeurs : la liste des passages vivants (dicts : passage, circuit, branche, statut, places) · le
      nombre de places occupées (« épreuves en cours »).
      [rend: 2]
    ⑥ TRAITEMENT — « gh run list --limit 100 » (avec `par_fiche` : une fois par fiche longue, « --workflow ») ; vivant = statut autre que « completed » ; un passage vivant d'une
      FICHE LONGUE dont le titre FINIT par « places p+n » occupe n places (le nouveau relais les a réservées ; même
      lecture que le relais du fabricant : circuits longs seulement, motif ancré — RELU Cowork L3) ; un autre passage
      vivant n'occupe aucune place ; un passage vivant d'une fiche
      longue sans ce titre (circuit d'avant FILE-2, ou lancé à la main) occupe ses jobs non finis
      (« gh run view --json jobs ») ; la fiche d'un passage se lit par « gh workflow list » (nom → chemin).
    ⑦ UNITÉ — Des places (une place = une machine).
    ⑧ POURQUOI — Depuis l'étape FILE-2 (installée le 21-11-2026 à 01h36), le relais choisit les places de chaque
      demande et les écrit dans le titre ; trois passages tournaient ensemble à 01h41 (places 1+3, 4+3, 7+2).
    ⑨ CE QUI CLOCHE — Au-delà de 100 passages récents (de tous les circuits, ou de la fiche avec `par_fiche`), un
      passage vivant plus ancien ne serait pas vu ; programmes/ALIMENTER_GITHUB.py passe `par_fiche` (96 passages par
      jour à lui seul, D4 de son relecteur). Un passage en
      file compte ses places comme prises : prudent pour l'alarme (moins de fils libres annoncés).
    ⑩ EFFET — Lance gh.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    try:
        champs = ["--json", "databaseId,workflowName,status,headBranch,createdAt,displayTitle"]
        if par_fiche:   # D4 du relecteur d'ALIMENTER (28-11-2026) : une liste PAR fiche longue, comme le relais
            passages = []
            for fiche in sorted(fiches_longues):
                passages += json.loads(commande([gh, "run", "list", "-R", public, "--workflow", fiche, "--limit",
                                                 "100"] + champs))
        else:
            passages = json.loads(commande([gh, "run", "list", "-R", public, "--limit", "100"] + champs))
        fiches = json.loads(commande([gh, "workflow", "list", "-R", public, "--all", "--json", "name,path"]))
    except ValueError:
        raise Impossible("gh run list ou gh workflow list : réponse qui n'est pas du JSON")
    longs = {f.get("name") for f in fiches if os.path.basename(f.get("path", "")) in fiches_longues}
    vivants, occupees = [], 0
    for p in passages:
        if p.get("status") == "completed":
            continue
        m = MOTIF_PLACES.search(p.get("displayTitle") or "") if p.get("workflowName") in longs else None
        if m:
            places = int(m.group(2))
        elif p.get("workflowName") in longs:
            try:
                vue = json.loads(commande([gh, "run", "view", str(p["databaseId"]), "-R", public, "--json", "jobs"]))
            except ValueError:
                raise Impossible(f"gh run view {p['databaseId']} : réponse qui n'est pas du JSON")
            places = sum(1 for j in vue.get("jobs", []) if j.get("status") != "completed")
        else:
            places = 0
        occupees += places
        vivants.append({"passage": p["databaseId"], "circuit": p.get("workflowName"), "branche": p.get("headBranch"),
                        "statut": p.get("status"), "places": places})
    return vivants, occupees


def meme_code(depot, a, b):
    """Dit si deux commits portent le même code.

    ① RÔLE — La propriété unique qui dit si une épreuve, une relecture ou une installation vaut encore.
    ② CONTEXTE D'APPEL — `faits_d_une_branche`.
    ③ ENTRÉE — `depot` : le clone · `a`, `b` : deux commits.
    ④ CONDITIONS D'ENTRÉE — Les deux commits existent dans le clone.
    ⑤ SORTIE — UNE valeur : vrai si « git diff --name-only a b » ne touche que des chemins sous HORS_CODE.
      [rend: 1]
    ⑥ TRAITEMENT — Un appel à git.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — RELU Cowork du 20-11-2026, 22h25 : B1 (un code changé après le RELU restait DÉPLOYABLE), I2
      (travail-enchainer, dont seuls la note, le RELU et archives/ diffèrent de main, était « à installer »), I3 (une
      note réécrite après l'épreuve la rendait caduque). Une seule propriété répond aux trois.
    ⑨ CE QUI CLOCHE — Un fichier de données ou d'étude hors HORS_CODE compte comme du code.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    if a == b:
        return True
    return all(f.startswith(HORS_CODE) for f in git(depot, "diff", "--name-only", a, b).splitlines() if f.strip())


def pointe_relue(depot, relu):
    """Rend la pointe que le RELU déclare avoir relue.

    ① RÔLE — Rattacher une relecture au code qu'elle a lu.
    ② CONTEXTE D'APPEL — `faits_d_une_branche`.
    ③ ENTRÉE — `depot` : le clone · `relu` : le texte de echanges/RELU.md.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la pointe complète, ou "" si l'en-tête ne la porte pas ou si le clone ne la connaît pas.
      [rend: 1]
    ⑥ TRAITEMENT — Dans les 20 premières lignes, « pointe relue » suivi d'au plus 12 signes puis d'un identifiant
      hexadécimal ; résolu par « git rev-parse --verify ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relevé du 20-11-2026 : 116 RELU de travail-* sur 125 l'écrivent (« pointe relue **d9b84bf6e** »,
      « pointe relue f14bc3e72d33… »). Un RELU qui ne le dit pas ne prouve pas ce qu'il a relu.
    ⑨ CE QUI CLOCHE — Les 9 RELU sans cette mention sont traités comme non rattachés (À RELIRE).
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    m = MOTIF_POINTE_RELUE.search("\n".join(relu.splitlines()[:20]))
    if not m:
        return ""
    if commande(["git", "-C", depot, "cat-file", "-e", m.group(1) + "^{commit}"], tolere=True) != 0:
        return ""
    return git(depot, "rev-parse", m.group(1) + "^{commit}").strip()


def date_du_dernier_commit(depot, base, pointe, chemin):
    """Rend la date du dernier commit de la branche qui touche un fichier.

    ① RÔLE — Dater la note ou le RELU de la branche, et seulement s'ils ont été écrits SUR la branche.
    ② CONTEXTE D'APPEL — `faits_d_une_branche`, deux fois.
    ③ ENTRÉE — `depot` : le clone · `base` : le départ de la branche · `pointe` : sa pointe · `chemin` : le fichier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : secondes Unix, ou None si aucun commit de base..pointe ne touche le fichier.
      [rend: 1]
    ⑥ TRAITEMENT — « git log -1 --format=%ct base..pointe -- chemin ».
    ⑦ UNITÉ — Secondes Unix.
    ⑧ POURQUOI — Une note héritée de main n'est pas la note de la branche.
    ⑨ CE QUI CLOCHE — La date est celle du commit, pas celle de l'écriture.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    sortie = git(depot, "log", "-1", "--format=%ct", f"{base}..{pointe}", "--", chemin).strip()
    return int(sortie) if sortie else None


def ranger(faits):
    """Range une branche dans UN état et dit sa prochaine action.

    ① RÔLE — Le cœur du programme : des faits à l'état, sans rien lire.
    ② CONTEXTE D'APPEL — `etat_des_travaux`, une fois par branche ; les épreuves l'appellent directement.
    ③ ENTRÉE — `faits` : un dict {installee, note_heure, codes, illisibles, passages_vivants, resultats, relu_heure,
      relu_pointe, relu_meme_code, verdict, pointe} ; facultatif : question (absente = aucune).
    ④ CONDITIONS D'ENTRÉE — `resultats` ne porte que les résultats joués sur un commit de MÊME CODE que la pointe.
    ⑤ SORTIE — DEUX valeurs : l'état (un des ETATS) · la prochaine action, en français.
      [rend: 2]
    ⑥ TRAITEMENT — Dans cet ordre, le premier qui s'applique : même code que main → INSTALLÉE · pas de note écrite
      sur la branche → ÉCRITURE · section « À JOUER » illisible → ÉCRITURE (réécrire la section) · un passage GitHub
      vivant sur la branche → EN ÉPREUVE · un code demandé rendu non nul → ÉPREUVE ROUGE · un code demandé sans
      résultat → À ÉPROUVER · pas de RELU, RELU sans pointe relue, code changé depuis la pointe relue, ou note plus
      récente que le RELU → À RELIRE · question pour Jean-Luc dans le RELU → ÉCRITURE (attendre sa réponse, lot
      INSTFIX du 02-12-2026) · verdict DÉPLOYABLE au sens d'`est_deployable` → DÉPLOYABLE · sinon ÉCRITURE.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Cet ordre suit la conception (§ 2.4 ②) : la relecture Cowork ne devient prête qu'une fois
      l'épreuve longue du MÊME code verte ; c'est ce qui supprime le doublon du 20-11-2026.
    ⑨ CE QUI CLOCHE — Une note sans section « ## À JOUER SUR GITHUB » passe droit à la relecture.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if faits["installee"]:
        return "INSTALLÉE", "rien — même code que main (branche supprimable sur accord de Jean-Luc)"
    if faits["note_heure"] is None:
        return "ÉCRITURE", "écrire et pousser echanges/A_RELIRE.md sur la branche"
    if faits["illisibles"]:
        return "ÉCRITURE", ("réécrire « ## À JOUER SUR GITHUB » en puces « - Code » : illisible « "
                            + faits["illisibles"][0] + " »")
    if faits["passages_vivants"]:
        return "EN ÉPREUVE", "attendre la fin du passage " + ", ".join(str(p) for p in faits["passages_vivants"])
    resultats = faits["resultats"]
    rouges = [c for c in faits["codes"] if c in resultats and resultats[c]["sortie"] != 0]
    if rouges:
        return "ÉPREUVE ROUGE", ("lire SORTIE.txt et réparer : " + ", ".join(
            f"{c} (code {resultats[c]['sortie']}, passage {resultats[c]['passage']})" for c in rouges))
    manquants = [c for c in faits["codes"] if c not in resultats]
    if manquants:
        return "À ÉPROUVER", (f"déposer la demande d'épreuves longues sur {faits['pointe'][:9]} : "
                              + ", ".join(manquants))
    relire = "lancer la relecture Cowork (épreuves longues à lire sur GitHub, ne pas les rejouer)"
    if faits["relu_heure"] is None:
        return "À RELIRE", relire
    if not faits["relu_pointe"]:
        return "À RELIRE", relire + " — le RELU présent ne nomme pas de pointe relue lisible"
    elif not faits["relu_meme_code"]:
        return "À RELIRE", relire + f" — le code a changé depuis la pointe relue {faits['relu_pointe'][:9]}"
    if faits["relu_heure"] < faits["note_heure"]:
        return "À RELIRE", relire + " — la note est plus récente que le RELU"
    if faits.get("question"):
        return "ÉCRITURE", f"question du RELU à Jean-Luc, rien ne s'installe avant sa réponse : « {faits['question'][:70]} »"
    if est_deployable(faits["verdict"]):
        return "DÉPLOYABLE", "installer sur main, quand rien ne tourne sur GitHub (A-818), puis republier"
    return "ÉCRITURE", f"reprendre selon le RELU (verdict : « {faits['verdict'][:70]} »)"


def faits_d_une_branche(depot, branche, resultats, vivants):
    """Relève les faits d'une branche.

    ① RÔLE — Rassembler ce que `ranger` attend, pour une branche.
    ② CONTEXTE D'APPEL — `etat_des_travaux`, une fois par branche.
    ③ ENTRÉE — `depot` : le clone · `branche` : le nom sans « origin/ » · `resultats` : la première valeur de
      `resultats_github` · `vivants` : la première valeur de `passages_github`.
    ④ CONDITIONS D'ENTRÉE — origin/<branche> existe.
    ⑤ SORTIE — UNE valeur : le dict des faits, plus « branche », « pointe », « pointe_heure ».
      [rend: 1]
    ⑥ TRAITEMENT — pointe ; départ = merge-base avec origin/main ; INSTALLÉE si `meme_code(départ, pointe)` (rien
      d'autre n'est lu alors) ; sinon dates de la note et du RELU écrits sur la branche, codes lus contre la table de
      la branche, verdict, pointe relue et `meme_code(pointe relue, pointe)` ; résultats : pour chaque code, le plus
      récent parmi les commits de départ..pointe de même code que la pointe ; passages vivants de même nom.
    ⑦ UNITÉ — Secondes Unix.
    ⑧ POURQUOI — Séparer la lecture (ici) du rangement (`ranger`), pour éprouver le rangement sans git.
    ⑨ CE QUI CLOCHE — Une épreuve jouée sur un commit qui n'est pas dans l'histoire de la branche n'est pas comptée.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    ref = "origin/" + branche
    pointe = git(depot, "rev-parse", ref).strip()
    faits = {"branche": branche, "pointe": pointe, "pointe_heure": int(git(depot, "log", "-1", "--format=%ct", ref)),
             "installee": False, "note_heure": None, "codes": [], "illisibles": [], "passages_vivants": [],
             "resultats": {}, "relu_heure": None, "relu_pointe": "", "relu_meme_code": False, "verdict": "", "question": ""}
    base = git(depot, "merge-base", pointe, "origin/main").strip()
    faits["installee"] = meme_code(depot, base, pointe)
    if faits["installee"]:
        return faits
    faits["note_heure"] = date_du_dernier_commit(depot, base, pointe, NOTE)
    faits["relu_heure"] = date_du_dernier_commit(depot, base, pointe, RELU)
    if faits["note_heure"] is not None:
        faits["codes"], faits["illisibles"] = codes_a_jouer(git(depot, "show", f"{ref}:{NOTE}"),
                                                            table_des_codes(depot, ref))
    if faits["relu_heure"] is not None:
        relu = git(depot, "show", f"{ref}:{RELU}")
        faits["verdict"] = verdict_du_relu(relu)
        faits["question"] = question_pour_jean_luc(relu)
        faits["relu_pointe"] = pointe_relue(depot, relu)
        if faits["relu_pointe"]:
            faits["relu_meme_code"] = meme_code(depot, faits["relu_pointe"], pointe)
    histoire = set(git(depot, "rev-list", f"{base}..{pointe}").split())
    for p in sorted(histoire & set(resultats)):
        if not meme_code(depot, p, pointe):
            continue
        for code, r in resultats[p].items():
            if code not in faits["resultats"] or r["heure"] >= faits["resultats"][code]["heure"]:
                faits["resultats"][code] = r
    faits["passages_vivants"] = [v["passage"] for v in vivants if v["branche"] == branche]
    return faits


def branche_de_jeu(nom):
    """Rend vrai si `nom` est une branche de jeu du lanceur (travail-jouer-<S>-<E>…-tranches), jamais un travail.

    ① RÔLE — Écarter les branches où LANCER_UNE_STRATEGIE pose les DONNÉES d'une stratégie jouée sur GitHub : tirées
      de main, elles héritent de sa note et ne sont jamais supprimées.
    ② CONTEXTE D'APPEL — `etat_des_travaux`, pour chaque branche travail-*.
    ③ ENTRÉE — `nom` : le nom court. Exemples : « travail-jouer-IND-001-RETEST-E01-tranches » → vrai ;
      « travail-shb1-tranches », « travail-b » → faux.
    ④ CONDITIONS D'ENTRÉE — programmes/CONTRATS_DES_FICHIERS.py à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : un booléen.
    [rend: 1]
    ⑥ TRAITEMENT — CONTRATS_DES_FICHIERS.branche_de_jeu, chargé UNE fois par son chemin (importlib), voisin de ce fichier,
      comme BOUCLE_DE_CHECK.branche_de_jeu.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — RJ-4 du RELU Cowork du 20-12-2026 : ETAT_DES_TRAVAUX lisait chaque branche de jeu comme un travail. La
      reconnaissance vit UNE fois, dans CONTRATS_DES_FICHIERS (R-708 : deux implémentations d'une même chose divergent
      toujours).
    ⑨ CE QUI CLOCHE — ① Le chargement exécute CONTRATS_DES_FICHIERS (aucun chargement à lui ; ALIMENTER_GITHUB, qui charge le
      fabricant de main, n'est plus chargé depuis le 20-12-2026 : chargé par ETAT_DES_TRAVAUX, que lit le juge, il
      rendait l'empreinte du juge incalculable) ; s'il échoue, l'erreur
      remonte de `etat_des_travaux`.
      ② Le chargeur (six lignes) est le même que celui de BOUCLE_DE_CHECK, recopié : la reconnaissance, elle, ne
      l'est pas.
    ⑩ EFFET — Charge un module voisin la première fois.
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur de chargement. Un de mes appels peut-il ne pas revenir ? Non.
    [sort: non]
    """
    global _ALIMENTER
    if _ALIMENTER is None:
        import importlib.util
        voisin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CONTRATS_DES_FICHIERS.py")
        sp = importlib.util.spec_from_file_location("contrats_pour_l_etat", voisin)
        module = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(module)
        _ALIMENTER = module
    return _ALIMENTER.branche_de_jeu(nom)


_ALIMENTER = None   # CONTRATS_DES_FICHIERS (nom gardé), chargé à la première question de `branche_de_jeu`


def etat_des_travaux(depot, gh="gh", public=PUBLIC_PAR_DEFAUT, fetch=True):
    """Rend l'état de toutes les branches travail-*.

    ① RÔLE — Le point d'entrée commun au tableau, au JSON et à l'alarme.
    ② CONTEXTE D'APPEL — `main` ; programmes/ALARME_DES_MACHINES_OISIVES.py.
    ③ ENTRÉE — `depot` : le clone · `gh` : le programme gh · `public` : le dépôt public · `fetch` : faire
      « git fetch origin » d'abord.
    ④ CONDITIONS D'ENTRÉE — Voir le module.
    ⑤ SORTIE — UNE valeur : un dict {heure, largeur_publiee, fils, passages, branches, branches_de_jeu,
      resultats_sans_pointe} ; `branches_de_jeu` : les noms courts écartés.
      [rend: 1]
    ⑥ TRAITEMENT — fetch · largeur publiée · résultats · passages · faits et rangement de chaque origin/travail-*,
      sauf les branches de jeu (`branche_de_jeu`, RJ-4 du RELU Cowork du 20-12-2026), nommées à part ·
      fils libres = largeur − places occupées, jamais sous 0.
    ⑦ UNITÉ — Fils ; secondes Unix.
    ⑧ POURQUOI — Voir le module.
    ⑨ CE QUI CLOCHE — Les branches de jeu écartées ne sont pas affichées par `tableau` (seulement rendues sous
      `branches_de_jeu`) ; leurs passages comptent toujours dans les fils occupés (lus par `passages_github`).
    ⑩ EFFET — « git fetch » met à jour les références distantes ; lance gh ; charge CONTRATS_DES_FICHIERS la première fois.
    ⑪ TERMINAISON — Rend la main ou lève Impossible.
      [sort: non]
    """
    if fetch:
        git(depot, "fetch", "-q", "origin")
    lu = largeur_publiee(depot)
    resultats, sans_pointe = resultats_github(depot)
    vivants, en_cours = passages_github(gh, public, lu["fiches_longues"])
    branches = []
    de_jeu = []
    for ligne in git(depot, "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/travail-*").splitlines():
        if branche_de_jeu(ligne[len("origin/"):]):
            de_jeu.append(ligne[len("origin/"):])
            continue
        faits = faits_d_une_branche(depot, ligne[len("origin/"):], resultats, vivants)
        faits["etat"], faits["action"] = ranger(faits)
        branches.append(faits)
    return {"heure": int(time.time()), "largeur_publiee": lu,
            "fils": {"largeur": lu["largeur"], "epreuves_en_cours": en_cours,
                     "libres": max(0, lu["largeur"] - en_cours)},
            "passages": vivants, "branches": branches, "branches_de_jeu": de_jeu,
            "resultats_sans_pointe": len(sans_pointe)}


def tableau(etat, tout=False):
    """Écrit l'état en texte lisible.

    ① RÔLE — L'affichage pour Jean-Luc et le Chat.
    ② CONTEXTE D'APPEL — `main` sans --json.
    ③ ENTRÉE — `etat` : la valeur de `etat_des_travaux` · `tout` : montrer aussi, une par ligne, les branches
      INSTALLÉE (sinon elles sont seulement comptées).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte.
      [rend: 1]
    ⑥ TRAITEMENT — En-tête (heure, fils, passages vivants) ; une ligne par branche, rangées dans l'ordre des ETATS
      puis par pointe la plus récente ; compte par état.
    ⑦ UNITÉ — Heure de Paris.
    ⑧ POURQUOI — Une lecture mobile : l'état et l'action d'abord.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    f = etat["fils"]
    out = [f"ÉTAT DES TRAVAUX — {heure_paris(etat['heure'])} (Paris)",
           f"fils GitHub des circuits longs : largeur {f['largeur']} (imprimée par le fabricant, journal "
           f"{etat['largeur_publiee']['journal'][:9]}) − places occupées "
           f"{f['epreuves_en_cours']} = {f['libres']} libre(s)"]
    for p in etat["passages"]:
        out.append(f"  tourne : passage {p['passage']} · {p['circuit']} · {p['branche']} · {p['statut']}"
                   f" · {p['places']} place(s)")
    if not etat["passages"]:
        out.append("  rien ne tourne sur GitHub")
    rang = {e: i for i, e in enumerate(ETATS)}
    compte = {e: 0 for e in ETATS}
    for b in sorted(etat["branches"], key=lambda x: (rang[x["etat"]], -x["pointe_heure"])):
        compte[b["etat"]] += 1
        if b["etat"] == "INSTALLÉE" and not tout:
            continue
        out.append(f"- {b['branche']} [{b['pointe'][:9]}, {heure_paris(b['pointe_heure'])}] {b['etat']} → {b['action']}")
    out.append("compte : " + " · ".join(f"{e} {n}" for e, n in compte.items()))
    out.append(f"résultats d'épreuves longues sans pointe lisible : {etat['resultats_sans_pointe']}")
    return "\n".join(out)


def main():
    """Lit la ligne de commande, rend l'état, sort.

    ① RÔLE — Le programme en ligne de commande.
    ② CONTEXTE D'APPEL — `python3 -B programmes/ETAT_DES_TRAVAUX.py …`.
    ③ ENTRÉE — La ligne de commande (voir le module).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Le code de sortie : 0 rendu · 2 IMPOSSIBLE · 5 PLANTAGE.
      [rend: rien]
    ⑥ TRAITEMENT — Analyser les options ; appeler `etat_des_travaux` ; afficher le tableau ou le JSON.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit sur la sortie standard.
    ⑪ TERMINAISON — Sort par sys.exit.
      [sort: oui]
    """
    p = argparse.ArgumentParser(description="État des versions en attente (branches travail-*).")
    p.add_argument("--depot", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    p.add_argument("--gh", default="gh")
    p.add_argument("--public", default=PUBLIC_PAR_DEFAUT)
    p.add_argument("--sans-fetch", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--tout", action="store_true")
    a = p.parse_args()
    try:
        etat = etat_des_travaux(a.depot, a.gh, a.public, fetch=not a.sans_fetch)
    except Impossible as e:
        print(f"IMPOSSIBLE — {e} — rien n'est rangé (R-734)")
        sys.exit(IMPOSSIBLE)
    except Exception as e:  # PLANTAGE : jamais lu comme un verdict
        print(f"PLANTAGE — {type(e).__name__} : {e}")
        sys.exit(PLANTAGE)
    print(json.dumps(etat, ensure_ascii=False, indent=1) if a.json else tableau(etat, a.tout))
    sys.exit(RENDU)


if __name__ == "__main__":
    main()
