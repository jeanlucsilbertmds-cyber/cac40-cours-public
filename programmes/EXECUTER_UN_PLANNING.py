#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EXECUTER_UN_PLANNING.py — l'EXÉCUTANT du programme de pilotage, CŒUR GÉNÉRIQUE. Ven 27-11-2026 (Paris).
Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. « Ce programme fait, à chaque appel, un passage du pilote (programmes/PILOTER_UN_PLANNING.py) puis
EXÉCUTE chaque lancement que le pilote vient d'annoncer, quand le planning déclare pour cette étape une action
qu'un programme sait faire ; sinon il écrit « À LANCER PAR <exécutant> » ; il guette aussi la fin des travaux
lancés chez un autre exécutant et l'écrit en preuve pour le pilote. Il sert à ce que la fin d'une étape lance la
suivante sans que quelqu'un relise une liste. » Décisions du propriétaire du projet d'origine : « tout chaîner pour
que dès qu'une action dépendante de l'autre finit, l'autre reprend. Et le tout en parallèle » (18-11-2026, A-898) ;
un réveil à la fin de chaque tâche, quel que soit l'exécutant (15-11-2026, A-823) ; exécutant et réveils programmés
en parallèle du plan en cours (27-11-2026 22h37, « 1 », A-1110). Ce cœur ne connaît aucun projet, ni git, ni
GitHub (A-1017) : ce qui en dépend vit dans un ADAPTATEUR D'EXÉCUTION nommé dans planning.csv.

① RÔLE — Un passage : prendre le verrou de l'exécutant ; relire sa mémoire ; interroger les DÉTECTEURS des
  lancements en cours (fin observée → preuve écrite) ; faire un passage du pilote ; pour chaque lancement vivant non
  démarré que l'exécutant n'a pas encore traité, l'inscrire AVANT d'agir, puis lancer son action (LANCÉE ou ÉCHEC)
  ou l'écrire À LANCER PAR <exécutant> ; dire s'il faut réveiller celui qui pilote.
② CONTEXTE D'APPEL — À la place du pilote, à chaque passage (à la main, par une tâche planifiée, ou par le réveil
  de celui qui pilote) : python3 -I programmes/EXECUTER_UN_PLANNING.py <dossier du planning> --etat=DOSSIER
  [--maintenant=AAAA-MM-JJTHH:MM] [--param=CLE=VALEUR ...] [--liberer=ETAPE ...]. Les options vont au pilote telles
  quelles. Les épreuves appellent `passage_d_execution`.
③ ENTRÉE — le dossier du planning (celui du pilote) et, facultatifs, dans ce dossier (séparateur « ; », UTF-8) :
  actions.csv  « etape;lanceur;argument » — une ligne par étape AUTOMATISABLE. lanceur : « commande » (intégré :
               argument découpé comme un shell, {racine} {dossier} {etape} remplacés, lancé sans shell, borné par le
               paramètre delai_d_action_s, 300 s par défaut ; code 0 = LANCÉE) ou un nom de LANCEURS de l'adaptateur.
               Une étape absente d'actions.csv n'est JAMAIS lancée : elle est écrite À LANCER PAR <exécutant>.
  reveils.csv  « etape;detecteur;argument » — une ligne par étape dont la fin se guette (un nom de DETECTEURS de
               l'adaptateur).
  planning.csv clé adaptateur_d_execution : chemin d'un fichier Python (relatif au dossier du planning) qui
               définit LANCEURS = {nom: f(argument, ctx) → (statut, texte)} avec statut « lancee », « echec » ou
               « manuel » (le programme ne peut pas faire ce geste ; texte = qui doit le faire et comment), et
               DETECTEURS = {nom: f(argument, ctx) → {"signature": texte, "verdict": "LIVRÉ"|"NON LIVRÉ"|"",
               "detail": texte}} ; ctx = {racine, dossier, etape, params, maintenant}.
  Pourquoi des fichiers à part et pas une colonne de etapes.csv : le pilote exige l'en-tête exact de etapes.csv
  (une colonne de plus casserait tout planning déjà écrit) et décider (le pilote) se sépare d'agir (l'exécutant).
④ CONDITIONS D'ENTRÉE — celles du pilote ; dossier d'état hors de tout dépôt git ; aucun autre exécutant sur le
  même dossier d'état (verrou EXECUTANT.lock, en plus de celui du pilote) ; chaque lanceur et détecteur nommé existe ;
  chaque étape d'actions.csv et reveils.csv existe au planning, une fois au plus par fichier. Sinon ARRET, code 2.
⑤ SORTIE — EN TÊTE, chaque ligne « DÉCISION POUR JEAN-LUC [étape] : » des preuves (R-764) ; puis les lignes du
  pilote, puis celles de l'exécutant : TERMINÉ · LANCÉE · ÉCHEC · À LANCER PAR · INCERTAIN ·
  ANTÉRIEURE · MESURE IMPOSSIBLE · puis UNE ligne « RÉVEILLER CELUI QUI PILOTE : oui|non — raisons ». Écrit aussi
  EXECUTIONS.txt et REVEIL.txt dans le dossier d'état ; REVEIL.txt garde tout « oui » non lu (`ecrire_le_reveil` :
  lire un réveil, c'est effacer le fichier). Code de sortie, UNE valeur : 0 passage fait · 3 le pilote a
  rendu 3 (contrôle en ALERTE) · 4 une action a échoué à CE passage, ou une mesure n'a pas pu se faire, ou le pilote
  a rendu 4 (R-734) · 2 rien n'a pu être conclu.
⑥ TRAITEMENT — `lire_les_declarations` → `detecter_les_fins` → `PILOTE.passage` → `traiter_les_lancements` →
  `raisons_de_reveiller` → écriture.
⑦ UNITÉ — heures de Paris ; secondes (délai d'une action).
⑧ POURQUOI — Voir le sens en tête. Le 27-11-2026, faits donnés au propriétaire à 22h36 (A-1110) : chaque lancement,
  chaque contrôle toutes les 20 minutes et chaque lecture de rapport était un tour de conversation ; un redémarrage
  de la machine à 20h56 a coupé quatre travaux. D'où trois propriétés : la mémoire est écrite AVANT d'agir (un
  redémarrage au milieu ne relance rien deux fois) ; un lancement se reconnaît à l'heure que le pilote lui a donnée
  (étape + heure = une seule exécution) ; un échec reste un échec (jamais « lancée »), jamais relancé de lui-même.
⑨ CE QUI CLOCHE — (a) RIEN dans ce programme ne réveille une conversation : il écrit REVEIL.txt ; ce qui le lit
  (un réveil programmé de celui qui pilote, une tâche planifiée, une personne) décide. (b) Un lanceur Python de
  l'adaptateur n'est pas borné par ce cœur : son propre ⑪ doit l'être. (c) Une action lancée puis un redémarrage
  avant l'écriture de son résultat → INCERTAIN, jamais relancé : il faut le geste --liberer du pilote (après sa ligne
  À VÉRIFIER) pour une nouvelle tentative. (d) Un lancement annoncé par le pilote AVANT le premier passage de
  l'exécutant sur ce dossier d'état n'est pas lancé (ANTÉRIEURE) : il a pu être fait à la main. (e) La signature de
  départ d'un détecteur est prise au premier passage qui voit le lancement ; une fin survenue avant ce passage ne
  se voit pas. (f) La mémoire vit dans le dossier d'état, sur la machine : une machine neuve (autre conteneur) repart
  sans mémoire et prendrait tout lancement en cours pour ANTÉRIEURE.
⑩ EFFET — Ceux du pilote ; EXECUTIONS.json, EXECUTIONS.txt, REVEIL.txt et sorties/<étape>_<heure>.log dans le
  dossier d'état ; les preuves des étapes terminées (jamais réécrites si elles existent) ; les effets des actions.
⑪ TERMINAISON — Chaque « commande » est bornée ; un lanceur ou détecteur de l'adaptateur peut ne pas revenir (⑨ b).
"""
import datetime
import fcntl
import importlib.util
import json
import os
import shlex
import subprocess
import sys

_ICI = os.path.dirname(os.path.abspath(__file__))


def _charger(nom, chemin):
    """① RÔLE — Charger un module Python par son chemin (le pilote, l'adaptateur d'exécution).
    ② CONTEXTE D'APPEL — au chargement de ce fichier (le pilote) et par `lire_les_declarations` (l'adaptateur).
    ③ ENTRÉE — `nom` : nom donné au module ; `chemin` : chemin absolu du fichier.
    ④ CONDITIONS D'ENTRÉE — le fichier existe.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib ; le dossier du fichier est mis en tête des imports le temps du chargement.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — lancé avec -I, Python n'ajoute pas le dossier du programme aux imports ; R-708 : on importe le
      pilote, on ne le recopie pas.
    ⑨ CE QUI CLOCHE — le code chargé s'exécute avec les droits du programme.
    ⑩ EFFET — exécute le module.
    ⑪ TERMINAISON — revient, sauf si le module boucle.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(chemin))
    try:
        spec.loader.exec_module(m)
    finally:
        sys.path.pop(0)
    return m


PILOTE = _charger("pilote_du_planning", os.path.join(_ICI, "PILOTER_UN_PLANNING.py"))
Arret = PILOTE.Arret
PARIS = PILOTE.PARIS
NOM_MEMOIRE = "EXECUTIONS.json"
NOM_RAPPORT = "EXECUTIONS.txt"
NOM_REVEIL = "REVEIL.txt"
NOM_VERROU = "EXECUTANT.lock"
DELAI_D_ACTION_S = 300
COL_ACTIONS = ("etape", "lanceur", "argument")
COL_REVEILS = ("etape", "detecteur", "argument")
STATUTS = ("en_lancement", "lancee", "echec", "manuel", "incertain", "anterieure", "terminee")


def ecrire_durablement(chemin, texte):
    """① RÔLE — Remplacer un fichier d'un coup ET le pousser sur le disque avant de rendre la main.
    ② CONTEXTE D'APPEL — chaque écriture de la mémoire, du rapport, du réveil et des preuves.
    ③ ENTRÉE — `chemin` ; `texte`.
    ④ CONDITIONS D'ENTRÉE — le dossier existe.
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — `PILOTE.remplacer` (fichier temporaire puis os.replace), puis fsync du fichier et du dossier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — la mémoire inscrite AVANT une action doit survivre à un redémarrage de la machine juste après :
      sans fsync, os.replace peut être perdu par une coupure (A-1110 : redémarrage de 20h56 le 27-11-2026).
    ⑨ CE QUI CLOCHE — le remplacement du pilote, lui, ne pousse pas sur le disque (consigné, non corrigé ici).
    ⑩ EFFET — écrit un fichier.
    ⑪ TERMINAISON — revient ou lève OSError.
      [sort: non]
    """
    PILOTE.remplacer(chemin, texte)
    fd = os.open(chemin, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    fd = os.open(os.path.dirname(chemin), os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def lancer_une_commande(argument, ctx):
    """① RÔLE — Le lanceur intégré « commande » : exécuter une commande, sans shell, bornée dans le temps.
    ② CONTEXTE D'APPEL — `traiter_les_lancements`, pour une étape dont actions.csv dit « commande ».
    ③ ENTRÉE — `argument` : la commande ; `ctx` : {racine, dossier, etape, params, maintenant, journal}.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : « lancee » (code 0) ou « echec » (code non nul, délai dépassé, programme absent) ; un
      texte court (code, fin de la sortie).
      [rend: 2]
    ⑥ TRAITEMENT — {racine}, {dossier}, {etape} remplacés EN UN PASSAGE ; découpe shlex ; sorties vers le fichier
      journal (pas de tuyau : un travail détaché par la commande ne la fait pas attendre) ; délai delai_d_action_s.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — un code non nul est un ÉCHEC, jamais « lancée » (épreuve du mandat OUT1, 27-11-2026).
    ⑨ CE QUI CLOCHE — « lancée » dit que la commande a rendu 0, pas que le travail est bon : seule la preuve le dit.
    ⑩ EFFET — ceux de la commande ; écrit son journal.
    ⑪ TERMINAISON — bornée par le délai (le processus est tué au-delà).
      [sort: non]
    """
    valeurs = {"racine": ctx["racine"], "dossier": ctx["dossier"], "etape": ctx["etape"]}
    texte = PILOTE.MOTIF_SUBSTITUTION.sub(lambda m: valeurs.get(m.group(1), m.group(0)), argument)
    try:
        mots = shlex.split(texte)
    except ValueError as e:
        return "echec", f"commande illisible : {e}"
    if not mots:
        return "echec", "commande vide"
    try:
        delai = float(ctx["params"].get("delai_d_action_s", DELAI_D_ACTION_S))
    except ValueError:
        return "echec", "delai_d_action_s illisible"
    try:
        with open(ctx["journal"], "w", encoding="utf-8") as j:
            r = subprocess.run(mots, cwd=ctx["racine"], stdin=subprocess.DEVNULL, stdout=j, stderr=subprocess.STDOUT,
                               timeout=delai)
    except subprocess.TimeoutExpired:
        return "echec", f"délai de {delai:g} s dépassé, processus arrêté (journal : {ctx['journal']})"
    except OSError as e:
        return "echec", f"{type(e).__name__} : {e}"
    with open(ctx["journal"], encoding="utf-8", errors="replace") as j:
        fin = " ".join(j.read()[-200:].split())
    if r.returncode != 0:
        return "echec", f"code {r.returncode} — {fin}"
    return "lancee", f"code 0 — {fin}"


def lire_les_declarations(dossier, planning):
    """① RÔLE — Lire actions.csv, reveils.csv et l'adaptateur d'exécution, et refuser ce qui ne tient pas.
    ② CONTEXTE D'APPEL — `passage_d_execution`, une fois.
    ③ ENTRÉE — `dossier` du planning ; `planning` (valeur de PILOTE.lire_planning).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : {etape: (lanceur, argument)} · {etape: (detecteur, argument)} · {nom: fonction} des
      lanceurs (dont « commande ») et des détecteurs réunis sous deux clés « lanceurs » et « detecteurs », plus
      « qui_lance » : {exécutant de etapes.csv: qui fait le geste} (QUI_LANCE de l'adaptateur, facultatif — défaut 4
      du lot ACTIONS, 02-12-2026 : « À LANCER PAR GitHub » quand c'est le Chat qui envoie).
      [rend: 3]
    ⑥ TRAITEMENT — `PILOTE.lire_table` (en-tête exact, facultatif) ; étapes connues et uniques ; noms existants.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — une action déclarée pour une étape inconnue, ou un lanceur introuvable, ne doit pas se découvrir
      au moment de lancer (R-734 : rien n'est conclu plutôt qu'un passage à moitié).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — charge l'adaptateur d'exécution s'il est nommé.
    ⑪ TERMINAISON — revient ou lève Arret.
      [sort: non]
    """
    fonctions = {"lanceurs": {"commande": lancer_une_commande}, "detecteurs": {}, "qui_lance": {}}
    nom = planning["params"].get("adaptateur_d_execution", "")
    if nom:
        chemin = nom if os.path.isabs(nom) else os.path.normpath(os.path.join(dossier, nom))
        if not os.path.isfile(chemin):
            raise Arret(f"adaptateur d'exécution absent : {chemin}")
        m = _charger("adaptateur_d_execution", chemin)
        for cle, attr in (("lanceurs", "LANCEURS"), ("detecteurs", "DETECTEURS")):
            d = getattr(m, attr, {})
            if not isinstance(d, dict) or not all(callable(f) for f in d.values()):
                raise Arret(f"l'adaptateur {chemin} : {attr} doit être un dictionnaire de fonctions")
            fonctions[cle].update(d)
        q = getattr(m, "QUI_LANCE", {})
        if not isinstance(q, dict) or not all(isinstance(k, str) and isinstance(x, str) for k, x in q.items()):
            raise Arret(f"l'adaptateur {chemin} : QUI_LANCE doit être un dictionnaire texte → texte")
        fonctions["qui_lance"] = dict(q)
    lus = []
    for fichier, cols, cle in (("actions.csv", COL_ACTIONS, "lanceurs"), ("reveils.csv", COL_REVEILS, "detecteurs")):
        table = {}
        for l in PILOTE.lire_table(os.path.join(dossier, fichier), cols, obligatoire=False) or []:
            e, quoi = l[cols[0]], l[cols[1]]
            if e not in planning["etapes"]:
                raise Arret(f"{fichier} : étape inconnue du planning : « {e} »")
            if e in table:
                raise Arret(f"{fichier} : étape en double : « {e} »")
            if quoi not in fonctions[cle]:
                raise Arret(f"{fichier} : {cols[1]} inconnu pour {e} : « {quoi} » (connus : "
                            f"{', '.join(sorted(fonctions[cle])) or 'aucun'})")
            table[e] = (quoi, l[cols[2]])
        lus.append(table)
    return lus[0], lus[1], fonctions


def chemin_de_la_preuve(planning, racine, etape):
    """① RÔLE — Dire où vit la preuve d'une étape, si le cœur du pilote la lit comme un fichier.
    ② CONTEXTE D'APPEL — `detecter_les_fins`, avant d'écrire la preuve d'une étape terminée.
    ③ ENTRÉE — `planning` ; `racine` ; `etape`.
    ④ CONDITIONS D'ENTRÉE — l'étape existe.
    ⑤ SORTIE — UNE valeur : le chemin absolu, ou "" si le préfixe n'est pas un préfixe intégré du pilote.
      [rend: 1]
    ⑥ TRAITEMENT — préfixes `PILOTE.PREUVES_INTEGREES` (lus, jamais recopiés : R-708), chemin relatif à la racine.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — la preuve écrite doit être celle que le pilote lit, au même endroit.
    ⑨ CE QUI CLOCHE — une preuve d'un préfixe propre à un adaptateur de pilotage n'est pas écrite (dit à la ligne).
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    p = planning["etapes"][etape]["preuve"]
    for prefixe in PILOTE.PREUVES_INTEGREES:
        if p.startswith(prefixe):
            c = p[len(prefixe):].strip()
            return c if os.path.isabs(c) else os.path.join(racine, c)
    return ""


MARQUEUR_DE_DECISION = "DÉCISION POUR JEAN-LUC :"


def decisions_pour_jean_luc(planning, racine):
    """① RÔLE — Relever, dans les preuves présentes du planning, chaque ligne qui commence EXACTEMENT par
      « DÉCISION POUR JEAN-LUC : », pour l'afficher EN TÊTE du passage et réveiller celui qui pilote une fois.
    ② CONTEXTE D'APPEL — `passage_sous_verrou`, après le passage du pilote.
    ③ ENTRÉE — `planning` ; `racine`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste ordonnée (ordre du planning, puis ordre du fichier) des (étape, ligne).
      [rend: 1]
    ⑥ TRAITEMENT — chemin de chaque preuve par `chemin_de_la_preuve` (préfixes intégrés du pilote) ; fichier absent
      ou non UTF-8 → ignoré (le pilote le dit déjà ILLISIBLE) ; lignes comparées au marqueur sans retouche.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Définition de l'étape OUT1 du plan R505 (etapes.csv) : « le pilote affiche EN TÊTE de chaque
      passage toute ligne « DÉCISION POUR JEAN-LUC : » d'une preuve ou d'une relecture non tranchée (R-764) » ;
      R-764 (28-11-2026) : une décision écrite autrement peut rester sans réponse.
    ⑨ CE QUI CLOCHE — (a) « non tranchée » n'a AUCUNE marque lisible par un programme : le statut vit dans un
      fichier tenu à la main (DECISIONS_EN_ATTENTE.md). Ici, une ligne est ouverte tant qu'elle porte le marqueur ;
      la trancher, c'est réécrire la ligne — convention à faire valider par Jean-Luc. (b) Les relectures ne sont pas
      lues (le cœur ne connaît que les preuves ; un RELU vit chez l'adaptateur). (c) Une preuve hors préfixe
      intégré n'est pas lue.
    ⑩ EFFET — lit des fichiers.
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    out = []
    for e in planning["etapes"]:
        c = chemin_de_la_preuve(planning, racine, e)
        if not c or not os.path.isfile(c):
            continue
        try:
            with open(c, encoding="utf-8") as f:
                out += [(e, x.rstrip("\n")) for x in f if x.startswith(MARQUEUR_DE_DECISION)]
        except (OSError, UnicodeDecodeError):
            continue
    return out


def echeance_du_lancement_passee(planning, lancement, maintenant):
    """① RÔLE — Dire si l'échéance d'un lancement guetté est passée, par LA règle du pilote (A-1021).
    ② CONTEXTE D'APPEL — `marquer_en_cours`, à chaque pose ou maintien de la marque (réunion 2, OUT2-1).
    ③ ENTRÉE — `planning` (de `PILOTE.lire_planning` : `etapes`, `attendues`) ; `lancement` : une entrée de la mémoire
      de l'exécutant (`etape`, `heure_du_pilote` ISO avec fuseau) ; `maintenant` (heure avec fuseau).
    ④ CONDITIONS D'ENTRÉE — l'étape est au planning.
    ⑤ SORTIE — UNE valeur : vrai si l'âge du lancement, en minutes entières tronquées, dépasse la durée prévue
      (`attendues` de la ressource de l'étape, sinon `duree_h` × 60) ; faux sinon, et faux pour une durée nulle ou
      une heure illisible.
      [rend: 1]
    ⑥ TRAITEMENT — APPELLE la règle du pilote, `PILOTE.echeancier` (R-708) : le lancement lui est présenté comme un
      lancement vivant démarré de l'étape (heure = heure_du_pilote, ressource = celle de l'étape) ; sa réponse
      « depassee » est rendue telle quelle.
    ⑦ UNITÉ — minutes entières (celles de `PILOTE.echeancier`).
    ⑧ POURQUOI — OUT2-1 (RELU Cowork du 02-12-2026, 17h05, BLOQUANT) : la marque reposée à chaque passage gardait
      l'étape DÉMARRÉE pour toujours ; le pilote ne la signalait jamais À VÉRIFIER, et --liberer était refusé (sur OUT1,
      le même cas se libérait). Passée l'échéance, la marque n'a plus de raison d'être : l'ENQUÊTER a sonné, la
      suite est le geste humain, que le pilote n'accepte qu'après À VÉRIFIER.
    ⑨ CE QUI CLOCHE — jusqu'au 09-12-2026 (relecteur neuf, tour 2), c'était une seconde écriture de la règle ; elle
      appelle désormais celle du pilote. La ressource présentée est celle de l'ÉTAPE : la mémoire de l'exécutant ne
      garde pas celle de l'ORDRE de lancement, que le pilote prend quand l'ordre en porte une ; sur un tel ordre, les
      deux échéances peuvent différer.
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    e = lancement.get("etape")
    l = planning["etapes"].get(e)
    if not l:
        return False
    try:
        depart = datetime.datetime.fromisoformat(lancement["heure_du_pilote"])
    except (KeyError, TypeError, ValueError):
        return False
    if depart.tzinfo is None:
        return False
    vu = PILOTE.echeancier({"etapes": {e: l}, "attendues": planning.get("attendues", {})}, {e: {"etat": "en_cours"}},
                           {e: {"heure": depart, "ressource": l.get("ressource"), "demarre": True}}, {e: {}}, maintenant)
    return bool(vu) and vu[0]["depassee"]


MARQUE_DE_L_EXECUTANT = "marque posée par l'exécutant : "


def marquer_en_cours(planning, racine, etape, lancement=None, maintenant=None):
    """① RÔLE — Poser la marque « <preuve>.en_cours » d'une étape lancée dont la fin est guettée, pour que le pilote
      la voie DÉMARRÉE.
    ② CONTEXTE D'APPEL — `traiter_les_lancements` (au lancement) et `detecter_les_fins` (lancements plus anciens).
    ③ ENTRÉE — `planning` ; `racine` ; `etape` ; `lancement` (son entrée de mémoire) et `maintenant`, facultatifs :
      donnés, la marque n'est plus posée au-delà de l'échéance du lancement, et celle de l'exécutant est retirée
      (OUT2-1, réunion 2 du 02-12-2026, `echeance_du_lancement_passee`).
    ④ CONDITIONS D'ENTRÉE — le lancement est au statut « lancee » et l'étape a un détecteur (reveils.csv).
    ⑤ SORTIE — UNE valeur : le chemin de la marque posée, ou "" (déjà posée, preuve déjà là, ou préfixe non lu
      comme un fichier).
      [rend: 1]
    ⑥ TRAITEMENT — `chemin_de_la_preuve` ; ni preuve ni marque → marque vide écrite durablement (le texte dit qui
      l'a posée).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Mesuré sur le vrai plan le 02-12-2026 (OUT2, passages de 16h06 à 16h36) : les étapes suivies
      restaient « LANCÉE NON CONFIRMÉE » ; au délai de confirmation (45 min), le pilote les aurait signalées À
      VÉRIFIER et la boucle aurait réveillé le Chat pour rien, alors que l'exécutant les guette. La marque est le
      moyen du pilote lui-même (adaptateur intégré : « EN COURS quand une marque <preuve>.en_cours existe ») ; son
      échéance (ENQUÊTER) continue de valoir.
    ⑨ CE QUI CLOCHE — la marque reste après la preuve (le pilote lit la preuve d'abord ; sans effet).
    ⑩ EFFET — écrit un fichier à côté de la preuve.
    ⑪ TERMINAISON — revient toujours, ou lève OSError.
      [sort: non]
    """
    c = chemin_de_la_preuve(planning, racine, etape)
    if not c or os.path.exists(c):
        return ""
    if lancement is not None and maintenant is not None and echeance_du_lancement_passee(planning, lancement, maintenant):
        # OUT2-1 (réunion 2) : passée l'échéance, la marque de l'EXÉCUTANT est retirée et jamais reposée, pour que le
        # pilote signale l'étape À VÉRIFIER et accepte --liberer ; une marque posée par un autre n'est pas touchée
        try:
            with open(c + ".en_cours", encoding="utf-8") as f:
                if f.read().startswith(MARQUE_DE_L_EXECUTANT):
                    os.remove(c + ".en_cours")
        except (OSError, UnicodeDecodeError):
            pass
        return ""
    if os.path.exists(c + ".en_cours"):
        return ""
    os.makedirs(os.path.dirname(c), exist_ok=True)
    ecrire_durablement(c + ".en_cours", f"{MARQUE_DE_L_EXECUTANT}{etape} lancée, fin guettée\n")
    return c + ".en_cours"


def appeler_detecteur(f, argument, ctx):
    """① RÔLE — Appeler un détecteur et vérifier la forme de sa réponse.
    ② CONTEXTE D'APPEL — `detecter_les_fins` et `traiter_les_lancements` (signature de départ).
    ③ ENTRÉE — `f` : la fonction ; `argument` ; `ctx`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la réponse ({signature, verdict, detail}) ou None ; la raison de l'impossibilité ("").
      [rend: 2]
    ⑥ TRAITEMENT — appel ; toute exception ou réponse mal formée → None et raison. « fini » (facultatif) doit être un
      booléen, et « fini » vrai sans verdict est mal formé (une fin absolue tranche toujours).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : une mesure impossible se dit, et ne vaut ni « fini » ni « pas fini ».
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — ceux du détecteur.
    ⑪ TERMINAISON — celle du détecteur.
      [sort: non]
    """
    try:
        r = f(argument, ctx)
    except Exception as e:
        return None, f"{type(e).__name__} : {e}"
    if not isinstance(r, dict) or not isinstance(r.get("signature"), str) or \
            r.get("verdict", "") not in ("", PILOTE.VERDICT_FAIT, PILOTE.VERDICT_RATE) or \
            not isinstance(r.get("fini", False), bool) or (r.get("fini") and not r.get("verdict")):
        return None, f"réponse mal formée : {r!r}"[:300]
    return r, ""


def detecter_les_fins(memoire, reveils, fonctions, planning, racine, dossier, maintenant, lignes):
    """① RÔLE — Pour chaque lancement en mémoire qui attend sa fin chez un autre exécutant, demander au détecteur si
      ce qu'il guette a changé depuis le lancement ; si oui, écrire la preuve de l'étape et dire TERMINÉ.
    ② CONTEXTE D'APPEL — `passage_sous_verrou`, AVANT le passage du pilote, pour qu'il voie la preuve au même passage.
    ③ ENTRÉE — `memoire` (modifiée sur place) ; `reveils` ; `fonctions` ; `planning` ; `racine` ; `dossier` ;
      `maintenant` ; `lignes` (liste complétée).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des étapes terminées à ce passage ; vrai si une mesure a été impossible.
      [rend: 2]
    ⑥ TRAITEMENT — lancements au statut lancee ou manuel, à détecteur déclaré, non terminés ; réponse « fini » vraie
      → fin, quelle que soit la signature (cas d'une étape SUIVIE dont la fin est survenue avant le premier passage,
      ⑨ e de l'en-tête — OUT2, 02-12-2026) ; sinon signature de départ absente → prise maintenant ; signature
      différente → preuve écrite (première ligne « VERDICT : LIVRÉ »,
      « VERDICT : NON LIVRÉ », ou « VERDICT : À VÉRIFIER » si le détecteur ne tranche pas — que le pilote lit À
      VÉRIFIER), jamais par-dessus une preuve existante ; statut « terminee ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-823 (15-11-2026) : ni la fin d'un passage de Cowork ni celle d'une demande GitHub ne réveillaient
      celui qui pilote ; le détecteur la transforme en preuve, que le pilote lit, et qui libère la suite.
    ⑨ CE QUI CLOCHE — une signature qui change pour une raison sans rapport (un autre travail sur la même branche)
      termine à tort : c'est au détecteur de guetter un objet propre à l'étape (voir son ⑨).
    ⑩ EFFET — écrit des preuves ; modifie `memoire`.
    ⑪ TERMINAISON — celle des détecteurs.
      [sort: non]
    """
    finies, impossible = [], False
    # OUT2-1 (réunion 2) : seul le DERNIER lancement « lancee » d'une étape tient sa marque ; un lancement plus ancien
    # (libéré par --liberer puis relancé) ne la pose ni ne la retire plus
    dernier = {}
    for v in memoire["lancements"].values():
        if v["statut"] == "lancee" and str(v.get("heure_du_pilote", "")) > dernier.get(v["etape"], ""):
            dernier[v["etape"]] = str(v.get("heure_du_pilote", ""))
    for cle, v in sorted(memoire["lancements"].items()):
        e = v["etape"]
        if v["statut"] not in ("lancee", "manuel") or e not in reveils or e not in planning["etapes"]:
            continue
        if v["statut"] == "lancee" and str(v.get("heure_du_pilote", "")) == dernier.get(e):
            marquer_en_cours(planning, racine, e, v, maintenant)
        nom, argument = reveils[e]
        ctx = {"racine": racine, "dossier": dossier, "etape": e, "params": planning["params"], "maintenant": maintenant}
        r, pourquoi = appeler_detecteur(fonctions["detecteurs"][nom], argument, ctx)
        if r is None:
            lignes.append(f"MESURE IMPOSSIBLE {e} — détecteur {nom} : {pourquoi} — rien n'est conclu pour cette étape")
            impossible = True
            continue
        fini = r.get("fini") is True   # fin ABSOLUE (OUT2) : se lit sans signature de départ
        if v.get("signature_de_depart") is None and not fini:
            v["signature_de_depart"] = r["signature"]
            continue
        if not fini and r["signature"] == v["signature_de_depart"]:
            continue
        verdict = r.get("verdict") or "À VÉRIFIER"
        chemin = chemin_de_la_preuve(planning, racine, e)
        if not chemin:
            quoi = "preuve non écrite : son préfixe n'est pas lu comme un fichier par le pilote"
        elif os.path.exists(chemin):
            quoi = f"preuve déjà présente, non réécrite : {chemin}"
        else:
            os.makedirs(os.path.dirname(chemin), exist_ok=True)
            ecrire_durablement(chemin, f"VERDICT : {verdict}\n# {e} — fin observée par le détecteur « {nom} » le "
                                       f"{maintenant.astimezone(PARIS):%d-%m-%Y à %Hh%M} (Paris)\n\n{r.get('detail', '')}\n")
            quoi = f"preuve écrite « VERDICT : {verdict} » : {chemin}"
        v["statut"], v["fin"], v["texte"] = "terminee", maintenant.isoformat(), f"{r.get('detail', '')} — {quoi}"
        lignes.append(f"TERMINÉ {e} — {r.get('detail', '')} — {quoi}")
        finies.append(e)
    return finies, impossible


def lancements_du_pilote(r, dossier_etat, maintenant):
    """① RÔLE — Dire TOUS les lancements que le pilote garde après son passage : ceux des passages précédents encore
      vivants ET ceux qu'il vient d'annoncer LANCER à ce passage, chacun avec l'heure que le pilote lui a donnée.
    ② CONTEXTE D'APPEL — `traiter_les_lancements`, juste après `PILOTE.passage` (écriture faite).
    ③ ENTRÉE — `r` : la valeur rendue par PILOTE.passage ; `dossier_etat` ; `maintenant`.
    ④ CONDITIONS D'ENTRÉE — le pilote vient d'écrire son état (ETAT_DU_PILOTAGE.json) dans `dossier_etat`.
    ⑤ SORTIE — UNE valeur : {étape: {"heure": datetime, "demarre": booléen}}.
      [rend: 1]
    ⑥ TRAITEMENT — l'état écrit est relu par le lecteur du pilote (`PILOTE.lire_l_etat_precedent`, R-708 : un seul
      lecteur) ; « demarre » vient de r["vivants"] (faux pour un lancement de ce passage, que le pilote n'a pas
      encore pu voir démarrer).
    ⑦ UNITÉ — heures de Paris.
    ⑧ POURQUOI — Mesure du 29-11-2026 à 20h47 et relevé du 02-12-2026 vers 02h20 : r["vivants"] ne porte que les
      lancements des passages PRÉCÉDENTS. L'exécutant ne lançait donc une étape qu'au passage APRÈS son annonce :
      la suite d'une étape finie ne partait pas au même passage (X5, X18), le passage unique en sous-processus ne
      lançait rien (X11 rendait 0 au lieu de 9), et la coupure se produisait au passage suivant, dans le processus
      d'épreuve lui-même. Le cœur du rôle (A-898 : « dès qu'une action dépendante de l'autre finit, l'autre
      reprend ») demande le lancement au passage même de l'annonce.
    ⑨ CE QUI CLOCHE — relit un fichier que le pilote vient d'écrire : un autre écrivain entre les deux est exclu par
      les deux verrous (pilote et exécutant), sur une même machine seulement.
    ⑩ EFFET — lit un fichier.
    ⑪ TERMINAISON — revient, ou lève Arret (état illisible).
      [sort: non]
    """
    etat = PILOTE.lire_l_etat_precedent(os.path.join(dossier_etat, PILOTE.NOM_ETAT), maintenant)
    return {e: {"heure": v["heure"], "demarre": bool(r["vivants"].get(e, {}).get("demarre", False))}
            for e, v in etat.get("lancements", {}).items()}


def traiter_les_lancements(r, memoire, actions, reveils, fonctions, planning, racine, dossier, dossier_etat,
                           maintenant, lignes):
    """① RÔLE — Pour chaque lancement que le pilote garde en vie et que l'exécutant n'a pas encore traité : l'inscrire
      AVANT d'agir, puis lancer son action, ou l'écrire À LANCER PAR <exécutant> ; redire l'état des lancements déjà
      traités qui demandent quelqu'un (ÉCHEC, INCERTAIN, À LANCER PAR).
    ② CONTEXTE D'APPEL — `passage_sous_verrou`, juste après le passage du pilote.
    ③ ENTRÉE — `r` : la valeur rendue par PILOTE.passage (vivants, etats ; les lancements eux-mêmes sont relus
      par `lancements_du_pilote`, y compris ceux annoncés à CE passage) ; `memoire` (modifiée et écrite à chaque
      inscription) ; `actions` ; `reveils` ; `fonctions` ; `planning` ; `racine` ; `dossier` ; `dossier_etat` ;
      `maintenant` ; `lignes`.
    ④ CONDITIONS D'ENTRÉE — le pilote a écrit son état (ses lancements portent leur heure).
    ⑤ SORTIE — UNE valeur : la liste des (étape, statut) traités À CE passage.
      [rend: 1]
    ⑥ TRAITEMENT — clé d'un lancement = « étape@heure du pilote » ; clé connue au statut en_lancement (passage
      précédent coupé entre l'inscription et le résultat) → INCERTAIN, jamais relancé ; clé connue → rien ; clé
      neuve d'un lancement non démarré : heure antérieure au premier passage de l'exécutant → ANTÉRIEURE ; sinon
      signature de départ du détecteur, inscription en_lancement ÉCRITE SUR LE DISQUE, puis action (commande ou
      lanceur de l'adaptateur) → lancee / echec / manuel, écrite aussitôt ; sans action déclarée → manuel.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — épreuves du mandat OUT1 (27-11-2026) : double lancement impossible ; redémarrage au milieu sans
      rien relancer deux fois ; une action qui échoue rend ÉCHEC, pas « lancée » ; une étape non automatisable n'est
      jamais lancée en silence.
    ⑨ CE QUI CLOCHE — un lancement observé « démarré » par le pilote (marque en cours) sans inscription n'est pas
      inscrit : quelqu'un l'a lancé à la main, l'exécutant n'y touche pas.
    ⑩ EFFET — écrit la mémoire ; effets des actions.
    ⑪ TERMINAISON — celle des actions (voir `lancer_une_commande` et le ⑪ de l'adaptateur).
      [sort: non]
    """
    faits = []
    chemin = os.path.join(dossier_etat, NOM_MEMOIRE)
    depuis = datetime.datetime.fromisoformat(memoire["depuis"])
    for e, v in sorted(lancements_du_pilote(r, dossier_etat, maintenant).items()):
        cle = f"{e}@{v['heure'].isoformat()}"
        connu = memoire["lancements"].get(cle)
        if connu is not None:
            if connu["statut"] == "en_lancement":
                connu["statut"] = "incertain"
                connu["texte"] = ("passage précédent coupé entre l'inscription et le résultat : l'action a peut-être "
                                  "été lancée ; non relancée")
                ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")
                faits.append((e, "incertain"))
            continue
        if v["demarre"]:
            continue
        executant = r["etats"][e]["executant"] or "?"
        qui = fonctions.get("qui_lance", {}).get(executant, executant)
        n = {"etape": e, "heure_du_pilote": v["heure"].isoformat(), "inscrit": maintenant.isoformat(),
             "executant": executant, "lance_par": qui, "lanceur": "", "argument": "", "statut": "", "texte": "",
             "signature_de_depart": None, "fin": None}
        if v["heure"] < depuis:
            n.update(statut="anterieure", texte="annoncé par le pilote avant le premier passage de l'exécutant : "
                                                "peut-être déjà fait à la main ; non lancé")
            memoire["lancements"][cle] = n
            ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")
            faits.append((e, "anterieure"))
            continue
        ctx = {"racine": racine, "dossier": dossier, "etape": e, "params": planning["params"], "maintenant": maintenant}
        if e in reveils:
            rep, _ = appeler_detecteur(fonctions["detecteurs"][reveils[e][0]], reveils[e][1], ctx)
            n["signature_de_depart"] = rep["signature"] if rep else None
        if e not in actions:
            n.update(statut="manuel", texte=f"aucune action automatisable déclarée (actions.csv) : à lancer par "
                                            f"{qui} — {r['etats'][e]['action']}")
            memoire["lancements"][cle] = n
            ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")
            faits.append((e, "manuel"))
            continue
        lanceur, argument = actions[e]
        n.update(lanceur=lanceur, argument=argument, statut="en_lancement")
        memoire["lancements"][cle] = n
        ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")   # AVANT d'agir
        os.makedirs(os.path.join(dossier_etat, "sorties"), exist_ok=True)
        ctx["journal"] = os.path.join(dossier_etat, "sorties", f"{e}_{maintenant.astimezone(PARIS):%Y-%m-%d_%Hh%M}.log")
        try:
            statut, texte = fonctions["lanceurs"][lanceur](argument, ctx)
        except Exception as x:
            statut, texte = "echec", f"le lanceur a levé {type(x).__name__} : {x}"
        if statut not in ("lancee", "echec", "manuel"):
            statut, texte = "echec", f"statut inconnu rendu par le lanceur {lanceur} : {statut!r} — {texte}"
        n.update(statut=statut, texte=str(texte)[:500], fin=None)
        ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")
        if statut == "lancee" and e in reveils:
            marquer_en_cours(planning, racine, e, n, maintenant)
        faits.append((e, statut))
    return faits


def lignes_de_l_executant(memoire, faits, maintenant):
    """① RÔLE — Rédiger les lignes de l'exécutant : ce qui vient d'être fait, et ce qui attend encore quelqu'un.
    ② CONTEXTE D'APPEL — `passage_sous_verrou`.
    ③ ENTRÉE — `memoire` ; `faits` (liste (étape, statut) de ce passage) ; `maintenant`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des lignes.
      [rend: 1]
    ⑥ TRAITEMENT — une ligne par lancement en mémoire non terminé dont le statut n'est pas « lancee » ou dont le
      statut vient de changer ; « (NOUVEAU) » pour ceux de ce passage.
    ⑦ UNITÉ — heures de Paris.
    ⑧ POURQUOI — un échec ou un geste manuel redit à chaque passage ne se perd pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    mots = {"lancee": "LANCÉE", "echec": "ÉCHEC", "manuel": "À LANCER PAR", "incertain": "INCERTAIN",
            "anterieure": "ANTÉRIEURE", "en_lancement": "EN LANCEMENT"}
    neufs = {e for e, _ in faits}
    L = []
    for cle, v in sorted(memoire["lancements"].items()):
        if v["statut"] == "terminee" or (v["statut"] == "lancee" and v["etape"] not in neufs):
            continue
        h = datetime.datetime.fromisoformat(v["heure_du_pilote"]).astimezone(PARIS)
        tete = mots[v["statut"]] + (f" {v.get('lance_par') or v['executant']}" if v["statut"] == "manuel" else "")
        quoi = f" — {v['lanceur']} « {v['argument']} »" if v["lanceur"] else ""
        suite = ""
        if v["statut"] in ("echec", "incertain"):
            suite = (f" — jamais relancé de lui-même ; nouvelle tentative : après la ligne À VÉRIFIER du pilote, "
                     f"--liberer={v['etape']}")
        L.append(f"{tete} {v['etape']}{' (NOUVEAU)' if v['etape'] in neufs else ''} — lancement du pilote du "
                 f"{h:%d-%m-%Y à %Hh%M}{quoi} — {v['texte']}{suite}")
    return L


def raisons_de_reveiller(r, faits, finies, impossible, memoire, decisions=()):
    """① RÔLE — Dire s'il faut réveiller celui qui pilote, et pourquoi, sans le réveiller pour du déjà dit.
    ② CONTEXTE D'APPEL — `passage_sous_verrou`, en dernier.
    ③ ENTRÉE — `r` (passage du pilote) ; `faits` ; `finies` ; `impossible` ; `memoire` (sa clé « deja_dit ») ;
      `decisions` (valeur de `decisions_pour_jean_luc`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des raisons NOUVELLES (vide = ne pas réveiller).
      [rend: 1]
    ⑥ TRAITEMENT — raisons candidates : un lancement de ce passage au statut manuel, echec, incertain ou
      anterieure ; une étape TERMINÉE ; une mesure impossible ; une étape signalée À VÉRIFIER par le pilote ; une
      étape ENQUÊTER (échéance dépassée, A-1021 — ajout du 02-12-2026 : l'essai saboté d'A-1146 « relecteur muet »
      affichait ENQUÊTER R sans réveiller personne) ; une étape dont la preuve est À VÉRIFIER ; le verdict PEUT
      S'ARRÊTER ; une ligne « DÉCISION POUR JEAN-LUC : » nouvelle (R-764). Une raison déjà dite (même texte) n'est
      pas redite ; la mémoire « deja_dit » ne garde que les raisons encore vraies.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-823 : réveiller à la fin de chaque tâche ; A-1110 : chaque réveil coûte un tour de conversation,
      donc seulement quand il y a une décision ou un geste à faire par quelqu'un.
    ⑨ CE QUI CLOCHE — ce programme ne réveille personne : il écrit la raison (⑨ a de l'en-tête).
    ⑩ EFFET — modifie memoire["deja_dit"].
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    candidates = [f"{s} {e}" for e, s in faits if s in ("manuel", "echec", "incertain", "anterieure")]
    candidates += [f"terminee {e}" for e in finies]
    candidates += ["mesure impossible"] if impossible else []
    candidates += [f"a_verifier {e}" for e in r["a_verifier"]]
    candidates += [f"enqueter {e}" for e in r["enqueter"]]   # échéance dépassée (A-1021), dite une fois
    candidates += [f"decision {e} : {x[len(MARQUEUR_DE_DECISION):].strip()[:120]}" for e, x in decisions]
    candidates += [f"preuve_a_verifier {e}" for e, v in r["etats"].items() if v["etat"] == "a_verifier"]
    candidates += [f"verdict {r['verdict']}"] if r["verdict"] != "RESTER ÉVEILLÉ" else []
    deja = set(memoire.get("deja_dit", []))
    neuves = [c for c in candidates if c not in deja]
    memoire["deja_dit"] = sorted(set(candidates) | {c for c in deja if c.split(" ")[0] in
                                                    ("manuel", "echec", "incertain", "anterieure", "terminee")})   # les autres : tant que vraies
    return neuves


TETE_DU_REVEIL = "RÉVEILLER CELUI QUI PILOTE : oui"


def ecrire_le_reveil(chemin, reveil):
    """① RÔLE — Écrire REVEIL.txt sans jamais effacer un réveil que personne n'a encore lu.
    ② CONTEXTE D'APPEL — `passage_sous_verrou`, en dernier.
    ③ ENTRÉE — `chemin` : REVEIL.txt du dossier d'état ; `reveil` : la ligne « RÉVEILLER CELUI QUI PILOTE : oui|non — … »
      de ce passage.
    ④ CONDITIONS D'ENTRÉE — verrou de l'exécutant tenu.
    ⑤ SORTIE — UNE valeur : « écrit », « ajouté » ou « gardé ».
      [rend: 1]
    ⑥ TRAITEMENT — lignes « oui » déjà dans le fichier = réveils NON LUS ; ce passage dit « oui » → ses lignes non lues
      gardées et la nouvelle ajoutée ; ce passage dit « non » et des lignes non lues existent → fichier inchangé ;
      sinon le fichier prend la ligne de ce passage. LIRE un réveil, c'est EFFACER REVEIL.txt (celui qui pilote, ou la
      boucle qui le réveille, après l'avoir affiché).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Défaut 2 du lot ACTIONS (02-12-2026 15h43) : REVEIL.txt était réécrit à chaque passage ; un réveil
      produit par un passage (par exemple après --liberer) était effacé par le « non » du passage suivant de la boucle
      (essai : 1 « oui », 40 « non », boucle jamais sortie).
    ⑨ CE QUI CLOCHE — un lecteur qui n'efface pas le fichier laisse le « oui » vivant : la boucle s'arrête à nouveau
      au passage suivant (préférable à un réveil perdu).
    ⑩ EFFET — écrit REVEIL.txt (écriture durable).
    ⑪ TERMINAISON — revient toujours, ou lève OSError.
      [sort: non]
    """
    try:
        with open(chemin, encoding="utf-8") as f:
            non_lus = [l for l in f.read().splitlines() if l.startswith(TETE_DU_REVEIL)]
    except FileNotFoundError:
        non_lus = []
    if not reveil.startswith(TETE_DU_REVEIL):
        if non_lus:
            return "gardé"
        ecrire_durablement(chemin, reveil + "\n")
        return "écrit"
    ecrire_durablement(chemin, "\n".join(non_lus + [reveil]) + "\n")
    return "ajouté" if non_lus else "écrit"


def passage_d_execution(dossier, maintenant, params=None, dossier_etat=None, liberer=()):
    """① RÔLE — Un passage complet de l'exécutant (voir ① de l'en-tête).
    ② CONTEXTE D'APPEL — `main` ; les épreuves.
    ③ ENTRÉE — `dossier` du planning ; `maintenant` (heure avec fuseau) ; `params` ; `dossier_etat` ; `liberer`.
    ④ CONDITIONS D'ENTRÉE — dossier d'état donné, hors de tout dépôt git.
    ⑤ SORTIE — UNE valeur : {lignes, code, faits, finies, reveil, pilote}.
      [rend: 1]
    ⑥ TRAITEMENT — verrou EXECUTANT.lock (refus immédiat s'il est pris) puis `passage_sous_verrou`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — deux exécutants à la fois liraient la même mémoire et lanceraient deux fois.
    ⑨ CE QUI CLOCHE — le verrou ne vaut que sur une même machine (comme celui du pilote).
    ⑩ EFFET — voir ⑩ de l'en-tête.
    ⑪ TERMINAISON — celle de `passage_sous_verrou` ; lève Arret.
      [sort: non]
    """
    if not dossier_etat:
        raise Arret("--etat=DOSSIER est obligatoire")
    dossier, dossier_etat = os.path.abspath(dossier), os.path.abspath(dossier_etat)
    git = PILOTE.depot_git_englobant(dossier_etat)
    if git:
        raise Arret(f"le dossier d'état {dossier_etat} est dans le dépôt git {git} : choisir un dossier hors dépôt")
    os.makedirs(dossier_etat, exist_ok=True)
    f = open(os.path.join(dossier_etat, NOM_VERROU), "a", encoding="utf-8")
    try:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Arret("un autre exécutant tient le verrou de ce dossier d'état : rien n'est lancé deux fois")
        return passage_sous_verrou(dossier, maintenant, params or {}, dossier_etat, liberer)
    finally:
        f.close()


def passage_sous_verrou(dossier, maintenant, params, dossier_etat, liberer):
    """① RÔLE — Le passage, verrou tenu.
    ② CONTEXTE D'APPEL — `passage_d_execution`.
    ③ ENTRÉE — `dossier`, `maintenant`, `params` (dictionnaire, jamais None ici), `dossier_etat`, `liberer` : les
      mêmes que l'appelant, chemins déjà absolus.
    ④ CONDITIONS D'ENTRÉE — verrou tenu.
    ⑤ SORTIE — UNE valeur : {lignes, code, faits, finies, reveil, pilote}.
      [rend: 1]
    ⑥ TRAITEMENT — mémoire lue (absente → neuve, « depuis » = maintenant ; illisible → Arret) ; planning lu par le
      pilote ; déclarations ; `detecter_les_fins` ; PILOTE.passage ; `traiter_les_lancements` ; lignes ; réveil ;
      écritures.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — voir l'en-tête.
    ⑨ CE QUI CLOCHE — le planning est lu deux fois (ici et par le pilote) : un fichier modifié entre les deux
      lectures serait vu différemment ; le pilote le dirait au passage suivant (empreinte).
    ⑩ EFFET — voir ⑩ de l'en-tête.
    ⑪ TERMINAISON — celle des actions et détecteurs ; lève Arret.
      [sort: non]
    """
    chemin = os.path.join(dossier_etat, NOM_MEMOIRE)
    if os.path.exists(chemin):
        try:
            with open(chemin, encoding="utf-8") as f:
                memoire = json.load(f)
            datetime.datetime.fromisoformat(memoire["depuis"])
            assert isinstance(memoire["lancements"], dict)
            assert all(v["statut"] in STATUTS for v in memoire["lancements"].values())
        except Exception as e:
            raise Arret(f"mémoire de l'exécutant illisible ({chemin}) : {type(e).__name__} {e} — rien n'est lancé")
    else:
        memoire = {"depuis": maintenant.isoformat(), "lancements": {}, "deja_dit": []}
    planning = PILOTE.lire_planning(dossier, params)
    racine = planning["params"].get("racine") or dossier
    racine = racine if os.path.isabs(racine) else os.path.normpath(os.path.join(dossier, racine))
    actions, reveils, fonctions = lire_les_declarations(dossier, planning)
    L_exec = []
    finies, impossible = detecter_les_fins(memoire, reveils, fonctions, planning, racine, dossier, maintenant, L_exec)
    ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")
    r = PILOTE.passage(dossier, maintenant, params, dossier_etat, True, liberer=liberer)
    faits = traiter_les_lancements(r, memoire, actions, reveils, fonctions, planning, racine, dossier, dossier_etat,
                                   maintenant, L_exec)
    L_exec += lignes_de_l_executant(memoire, faits, maintenant)
    decisions = decisions_pour_jean_luc(planning, racine)
    neuves = raisons_de_reveiller(r, faits, finies, impossible, memoire, decisions)
    ecrire_durablement(chemin, json.dumps(memoire, ensure_ascii=False, indent=1) + "\n")
    reveil = ("RÉVEILLER CELUI QUI PILOTE : oui — " + " · ".join(neuves)) if neuves else \
        "RÉVEILLER CELUI QUI PILOTE : non — rien de neuf qui demande quelqu'un"
    L = [f"{MARQUEUR_DE_DECISION[:-2]} [{e}] :{x[len(MARQUEUR_DE_DECISION):]}" for e, x in decisions] + \
        r["lignes"] + [f"EXÉCUTANT {maintenant.astimezone(PARIS):%d-%m-%Y %Hh%M} (Paris)"] + L_exec + [reveil]
    ecrire_durablement(os.path.join(dossier_etat, NOM_RAPPORT), "\n".join(L) + "\n")
    ecrire_le_reveil(os.path.join(dossier_etat, NOM_REVEIL), reveil)
    echec = any(s == "echec" for _, s in faits)
    code = 3 if r["code"] == 3 else 4 if (r["code"] == 4 or echec or impossible) else 0
    return {"lignes": L, "code": code, "faits": faits, "finies": finies, "reveil": neuves, "pilote": r}


def main(argv):
    """① RÔLE — Lire la ligne de commande, faire un passage, afficher, rendre le code.
    ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — `argv` : <dossier> --etat=DOSSIER [--maintenant=AAAA-MM-JJTHH:MM] [--param=CLE=VALEUR ...]
      [--liberer=ETAPE ...].
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code de sortie (voir ⑤ de l'en-tête).
      [rend: 1]
    ⑥ TRAITEMENT — options ; `passage_d_execution` ; Arret ou exception imprévue → code 2.
    ⑦ UNITÉ — heure de Paris.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — affiche.
    ⑪ TERMINAISON — revient.
      [sort: non]
    """
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = [a for a in argv[1:] if a.startswith("--")]
    if len(args) != 1:
        print("USAGE : EXECUTER_UN_PLANNING.py <dossier du planning> --etat=DOSSIER [--maintenant=AAAA-MM-JJTHH:MM]"
              " [--param=CLE=VALEUR ...] [--liberer=ETAPE ...]")
        return 2
    maintenant, etat, params, liberer = datetime.datetime.now(PARIS), None, {}, []
    try:
        for o in opts:
            if o.startswith("--maintenant="):
                maintenant = datetime.datetime.strptime(o.split("=", 1)[1], "%Y-%m-%dT%H:%M").replace(tzinfo=PARIS)
            elif o.startswith("--etat="):
                etat = o.split("=", 1)[1]
            elif o.startswith("--param=") and "=" in o[len("--param="):]:
                k, v = o[len("--param="):].split("=", 1)
                params[k] = v
            elif o.startswith("--liberer=") and o[len("--liberer="):]:
                liberer.append(o[len("--liberer="):])
            else:
                raise Arret(f"option inconnue : {o}")
        r = passage_d_execution(args[0], maintenant, params, etat, liberer)
    except Arret as e:
        print(f"ARRET {maintenant:%d-%m-%Y %Hh%M} — {e} — rien n'est conclu")
        return 2
    except Exception as e:
        print(f"ARRET {maintenant:%d-%m-%Y %Hh%M} — erreur imprévue : {type(e).__name__} {e} — rien n'est conclu")
        return 2
    print("\n".join(r["lignes"]))
    return r["code"]


if __name__ == "__main__":
    sys.exit(main(sys.argv))
