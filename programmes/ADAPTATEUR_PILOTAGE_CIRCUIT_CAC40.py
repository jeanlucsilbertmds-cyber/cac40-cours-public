#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ADAPTATEUR_PILOTAGE_CIRCUIT_CAC40.py — adaptateur de PILOTAGE du projet CAC 40 pour les plannings à étapes FINES
(un geste vérifiable par étape). Mer 09-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. « Ce fichier dit au cœur générique (programmes/PILOTER_UN_PLANNING.py) si un GESTE précis est fait,
en le LISANT dans le dépôt à chaque passage : branche installée, relecture Cowork favorable sur le code actuel,
épreuves vertes sur le code actuel, entrée écrite au BACKLOG, version installée d'une branche contenue dans une
autre ; il sert à ce que la fin d'un geste fait HORS du pilote (par un agent, par Cowork, par GitHub, à la main) soit
vue sans que personne n'écrive de preuve, et à ce que le pilote ne relance jamais ce qui est déjà fait. »
Décision de Jean-Luc du 09-12-2026 à 19h42 : mettre le plan FAIRE_PASSER_TOUTES_LES_STRATEGIES_DANS_LE_CIRCUIT
« sur les rails » de l'outil de planification, étapes fines, dépendances réelles, parallélisme maximal.

① RÔLE — Fournir PREUVES_LUES, CONTROLES_DU_PASSAGE et observer(planning, racine, params) (contrat du cœur, son
  `observer` ④). Préfixes lus, en plus de « branche: » (délégué tel quel à programmes/ADAPTATEUR_PILOTAGE_CAC40.py) :
  « installee:<branche> » · « relu:<branche> » · « epreuves:<branche>|Code1,Code2 » · « backlog:<A-n ou texte> » ·
  « contient:<branche cible>|<branche source> » · « apres_installation:<branche>[+<branche>…]|Code1,Code2 ». Une ressource dont la colonne « mesure » de ressources.csv dit
  « installation » est mesurée ici : capacité 0 (BLOQUÉE) tant que programmes/INSTALLER.py voit un passage qui
  interdit l'installation (A-818).
② CONTEXTE D'APPEL — Chargé par le cœur quand planning.csv porte « adaptateur;<chemin de ce fichier> » ; jamais
  lancé seul. Exemple réel : planning/FAIRE_PASSER_TOUTES_LES_STRATEGIES_DANS_LE_CIRCUIT/planning.csv.
③ ENTRÉE — Paramètres (planning.csv ou --param) : depot (le clone du dépôt privé ; défaut : racine) · gh ·
  public (ceux de l'adaptateur délégué) · backlog_au_depot (chemin du BACKLOG lu sur origin/main ; défaut
  BACKLOG_DECISIONS.md).
④ CONDITIONS D'ENTRÉE — Les références origin/* du clone sont à jour (le cœur ne fait pas de fetch : celui qui
  pilote le fait avant chaque passage, A-1016) ; ETAT_DES_TRAVAUX.py, ADAPTATEUR_PILOTAGE_CAC40.py,
  ADAPTATEUR_EXECUTION_CAC40.py et INSTALLER.py sont dans le même dossier que ce fichier.
⑤ SORTIE — DEUX valeurs (contrat du cœur) : {étape: {etat, detail, action?, depuis?}} (depuis : départ réel
  d'épreuves en cours, création du plus ancien passage de la pointe, vivant ou fini — `depart_reel`) · {ressource: {occupees, capacite?,
  refus?, detail}} ; et la liste de module CONTROLES_DU_PASSAGE remplie (celle de l'adaptateur délégué).
⑥ TRAITEMENT — L'adaptateur délégué observe les étapes « branche: » et mesure les ressources machines, relais,
  relecture (sur une copie du planning privée des ressources « installation », qu'il refuserait) ; puis chaque
  préfixe de ce fichier est observé par sa fonction (voir chacune) ; puis la ressource « installation ».
⑦ UNITÉ — Places (ressources) ; aucune durée ici.
⑧ POURQUOI — Les détecteurs existants (ADAPTATEUR_EXECUTION_CAC40 : relu, github) sont des détecteurs d'ÉVÉNEMENT :
  ils ne voient la fin que d'un lancement que l'exécutant a fait lui-même, après une signature de départ (son ⑨ d,
  ⑨ e) ; un geste lancé à la main avant le premier passage reste ANTÉRIEURE et sa fin n'est jamais vue. Le 09-12-2026
  à 19h40, tous les gestes en cours du plan avaient été lancés à la main. Un détecteur d'ÉTAT (Luigi : une tâche est
  faite quand sa cible existe) voit la fin quel que soit le lanceur. Les règles ne sont PAS recopiées : signature
  et validité d'un RELU (ADAPTATEUR_EXECUTION_CAC40.ne_compte_pas), verdict et déployabilité, pointe relue, même code,
  résultats des épreuves (ETAT_DES_TRAVAUX), passages qui interdisent l'installation (INSTALLER.passages_en_cours) —
  deux implémentations d'une même chose divergent toujours (R-708).
⑨ CE QUI CLOCHE — (a) « installee: » d'une branche SUPPRIMÉE se lit dans le message du commit d'installation sur
  main (« Installation de <branche> (pointe relue <x> », écrit par INSTALLER.fusionner) : un message écrit
  autrement n'est pas reconnu (l'étape reste à faire, sens sûr). (b) « epreuves: » applique le code de sortie brut :
  le « code 1 toléré » d'INSTALLER (code_1_tolere) n'est pas appliqué, l'étape est À VÉRIFIER et c'est à celui qui
  pilote de trancher. Une branche installée rend ses épreuves « faites » (étape dépassée) sans les relire.
  (c) « backlog: » avec un texte (pas un A-n) est une recherche de texte : une simple MENTION le rend fait ; c'est
  une convention d'écriture à faire valider par Jean-Luc (THÉORIQUE — à tester). (d) Sans gh, une étape d'épreuves
  sans tous ses résultats est « à faire » même si un passage tourne : sa ressource (relais) est alors « mesure
  impossible » et le cœur n'y lance rien. (e) La version d'INSTALLER lue est celle du clone : avant l'installation
  de travail-installer-pendant-les-epreuves, TOUT passage vivant bloque ; après, seuls ceux qu'elle classe bloquants
  (les deux formes de sa sortie sont lues). (f) resultats_github est lu deux fois par passage (ici et dans
  l'adaptateur délégué) : coût en temps, sans effet sur le résultat.
⑩ EFFET — Lance git et gh en lecture (ceux de l'adaptateur délégué et d'INSTALLER) ; aucune écriture au dépôt.
⑪ TERMINAISON — Chaque appel git est borné par ETAT_DES_TRAVAUX.DELAI_S ; INSTALLER.passages_en_cours borne ses
  appels gh par son propre délai (son ⑪) ; revient toujours.
"""
import datetime
import importlib.util
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import ETAT_DES_TRAVAUX as E  # noqa: E402  (appelé, jamais recopié — R-708)

PREUVES_LUES = ("branche:", "installee:", "relu:", "epreuves:", "backlog:", "contient:", "apres_installation:")
CONTROLES_DU_PASSAGE = []
ROLE_INSTALLATION = "installation"
PARIS = ZoneInfo("Europe/Paris")
MOTIF_INSTALLATION = re.compile(r"^Installation de (\S+) \(pointe relue ([0-9a-f]{7,40})")


def _charger(fichier, nom):
    """① RÔLE — Charger un programme du dépôt posé à côté de ce fichier.
    ② CONTEXTE D'APPEL — `observer`, une fois par module.
    ③ ENTRÉE — `fichier` : nom du fichier ; `nom` : nom du module chargé.
    ④ CONDITIONS D'ENTRÉE — le fichier est dans ICI.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib, par chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : on importe, on ne recopie pas.
    ⑨ CE QUI CLOCHE — charger INSTALLER exécute ses définitions de tête (aucun geste).
    ⑩ EFFET — exécute le module.
    ⑪ TERMINAISON — revient, ou lève l'erreur d'import (le cœur en fait un ARRET).
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, fichier))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def existe(depot, branche):
    """① RÔLE — Dire si origin/<branche> existe.
    ② CONTEXTE D'APPEL — chaque observation de ce fichier.
    ③ ENTRÉE — `depot` ; `branche` (sans « origin/ »).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — git for-each-ref (vide si absente, sans erreur).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — une étape dont la branche n'est pas encore poussée est à faire, pas une erreur.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S.
      [sort: non]
    """
    return bool(E.git(depot, "for-each-ref", "--format=%(refname)", f"refs/remotes/origin/{branche}").strip())


def ancetre(depot, a, b):
    """① RÔLE — Dire si le commit `a` est dans l'histoire de `b`.
    ② CONTEXTE D'APPEL — `installation_dans_main`, `observer_contient`.
    ③ ENTRÉE — `depot` ; `a`, `b` : commits ou références.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — git merge-base --is-ancestor (code 0 = oui).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « installée » se définit par l'histoire de main, jamais par une déclaration.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S.
      [sort: non]
    """
    return E.commande(["git", "-C", depot, "merge-base", "--is-ancestor", a, b], tolere=True) == 0


def installation_dans_main(depot, branche):
    """① RÔLE — Dire si la version RELUE d'une branche est installée sur main, et laquelle.
    ② CONTEXTE D'APPEL — `observer_installee`, `observer_epreuves`, `observer_contient`.
    ③ ENTRÉE — `depot` ; `branche`.
    ④ CONDITIONS D'ENTRÉE — origin/main à jour.
    ⑤ SORTIE — DEUX valeurs : la pointe relue installée ("" si non installée) ; le détail en une phrase.
      [rend: 2]
    ⑥ TRAITEMENT — Le dernier commit de main dont le message commence par « Installation de <branche> (pointe
      relue <x> » (nom EXACT : travail-ok-2 ne répond pas à travail-ok) ; installée si <x> est ancêtre de
      origin/main ET, si la branche existe encore, si son code n'a pas changé depuis <x> (ETAT_DES_TRAVAUX.meme_code).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Définition donnée le 09-12-2026 (consigne du Chat) : « branche installée = pointe relue ancêtre de
      origin/main ». La pointe relue se lit dans le message d'installation, JAMAIS dans le RELU de la branche : main
      porte le RELU de la dernière branche installée, et une branche neuve qui n'a encore que des notes en hérite —
      sa pointe relue est dans main et son code égal : elle était vue « installée » (épreuve du 09-12-2026, cas
      travail-vide). Le code changé depuis : une branche installée puis reprise porte du code non installé.
    ⑨ CE QUI CLOCHE — voir ⑨ a du module.
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par appel.
      [sort: non]
    """
    for ligne in E.git(depot, "log", "origin/main", "--format=%s", "--grep", f"Installation de {branche} (").splitlines():
        m = MOTIF_INSTALLATION.match(ligne)
        if not (m and m.group(1) == branche):
            continue
        if E.commande(["git", "-C", depot, "cat-file", "-e", m.group(2) + "^{commit}"], tolere=True) != 0:
            return "", f"{branche} : pointe relue {m.group(2)} du message d'installation inconnue"
        relue = E.git(depot, "rev-parse", m.group(2) + "^{commit}").strip()
        if not ancetre(depot, relue, "origin/main"):
            return "", f"{branche} : pointe relue {relue[:9]} du message d'installation hors de main"
        if not existe(depot, branche):
            return relue, f"{branche} supprimée : installée (pointe relue {relue[:9]})"
        pointe = E.git(depot, "rev-parse", f"origin/{branche}").strip()
        if not E.meme_code(depot, relue, pointe):
            return "", f"{branche} : installée en {relue[:9]}, mais le code a changé depuis (pointe {pointe[:9]})"
        return relue, f"{branche} : installée (pointe relue {relue[:9]}), code inchangé"
    return "", f"{branche} : aucune installation dans main" + ("" if existe(depot, branche) else " (branche absente)")


def observer_installee(depot, branche):
    """① RÔLE — Observer une étape « installee:<branche> ».
    ② CONTEXTE D'APPEL — `observer`.
    ③ ENTRÉE — `depot` ; `branche`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {etat : fait ou a_faire, detail}.
      [rend: 1]
    ⑥ TRAITEMENT — `installation_dans_main`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — voir ⑧ du module.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — celle de `installation_dans_main`.
      [sort: non]
    """
    relue, detail = installation_dans_main(depot, branche)
    return {"etat": "fait" if relue else "a_faire", "detail": detail}


def observer_relu(depot, branche, X, I):
    """① RÔLE — Observer une étape « relu:<branche> » : une relecture Cowork qui COMPTE et dont le verdict est favorable.
    ② CONTEXTE D'APPEL — `observer`.
    ③ ENTRÉE — `depot` ; `branche` ; `X` : ADAPTATEUR_EXECUTION_CAC40 ; `I` : INSTALLER.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {etat, detail}. fait : RELU qui compte, verdict DÉPLOYABLE (ETAT_DES_TRAVAUX.est_deployable)
      ou LIVRÉ, sans question pour Jean-Luc · a_verifier : RELU qui compte mais verdict défavorable, absent, ou
      question pour Jean-Luc (quelqu'un doit agir : réparer ou répondre) · a_faire : branche absente, ou RELU qui ne
      compte pas (absent, non signé Cowork, pointe relue illisible ou hors histoire, code changé depuis).
      [rend: 1]
    ⑥ TRAITEMENT — branche installée (`installation_dans_main`) → fait ; RELU dont le commit est dans main (hérité
      de la dernière installation) → a_faire ; sinon mêmes conditions que le détecteur « relu » de l'exécutant
      (X.ne_compte_pas, appelée) et que le rangement (E.verdict_du_relu, E.est_deployable, E.question_pour_jean_luc).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — OUT1-1 et OUT1-4 (RELU de Cowork du 02-12-2026) : un RELU défavorable ou périmé ne libère jamais la
      suite (A-1146). Ici l'état se LIT, il ne dépend pas d'un lancement fait par l'exécutant (⑧ du module).
    ⑨ CE QUI CLOCHE — un verdict défavorable sur le code actuel reste À VÉRIFIER jusqu'à ce que le code change (la
      réparation le fait repasser « à faire »).
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par appel.
      [sort: non]
    """
    if not existe(depot, branche):
        return {"etat": "a_faire", "detail": f"origin/{branche} absente"}
    ref = f"origin/{branche}"
    sig = E.git(depot, "log", "-1", "--format=%H", ref, "--", "echanges/RELU.md").strip()
    try:
        relu = E.git(depot, "show", f"{ref}:echanges/RELU.md") if sig else ""
    except E.Impossible:
        relu = ""
    installee, _ = installation_dans_main(depot, branche)
    if installee:
        return {"etat": "fait", "detail": f"{branche} installée (pointe relue {installee[:9]}) : relecture favorable acquise"}
    if sig and ancetre(depot, sig, "origin/main"):
        return {"etat": "a_faire", "detail": f"{branche} : relecture à faire — le RELU {sig[:9]} est hérité de main"}
    pourquoi = X.ne_compte_pas(E, I, depot, ref, sig, relu)
    if pourquoi:
        return {"etat": "a_faire", "detail": f"{branche} : relecture à faire — {pourquoi}"}
    v = E.verdict_du_relu(relu)
    q = E.question_pour_jean_luc(relu)
    if q:
        return {"etat": "a_verifier", "detail": f"{branche} : RELU {sig[:9]} pose une question à Jean-Luc : « {q[:80]} »"}
    if v and (E.est_deployable(v) or v.strip("* ").upper() == "LIVRÉ"):
        return {"etat": "fait", "detail": f"{branche} : RELU Cowork {sig[:9]} « {v[:60]} » sur le code actuel"}
    return {"etat": "a_verifier", "detail": f"{branche} : RELU Cowork {sig[:9]} sur le code actuel, verdict « {v[:70] or 'aucun'} »"}


def observer_epreuves(depot, argument, resultats, vivants, creations=None):
    """① RÔLE — Observer une étape « epreuves:<branche>|Code1,Code2 » : chaque code a un résultat sur le CODE actuel.
    ② CONTEXTE D'APPEL — `observer`.
    ③ ENTRÉE — `depot` ; `argument` : « branche|Code1,Code2 » ; `resultats` : première valeur de
      E.resultats_github ; `vivants` : première valeur de E.passages_github, ou None si illisible ; `creations` :
      {numéro de passage en texte : createdAt}, rempli par E.passages_github (`tous`), passages finis compris.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {etat, detail, depuis?}. fait : tous les codes rendus 0 sur un commit de même code que la pointe,
      ou branche installée (étape dépassée) · a_verifier : un code rendu non nul · en_cours : un passage vivant sur
      la branche · a_faire : sinon (codes sans résultat, branche absente ; une branche sans code hors de main n'a
      aucun résultat lu par faits_d_une_branche, donc tous ses codes manquent).
      [rend: 1]
    ⑥ TRAITEMENT — E.faits_d_une_branche (la règle « même code » du tableau des travaux, appelée) ; codes de
      l'argument comparés à ses résultats.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — les codes sont ceux de la note de la branche, recopiés dans le planning : la section « À JOUER »
      n'est lisible par ETAT_DES_TRAVAUX de main que sous un titre exact (travail-tranches-generiques le corrige,
      son « NON ÉPROUVÉ » 29).
    ⑨ CE QUI CLOCHE — voir ⑨ b et ⑨ d du module. Une liste de codes recopiée diverge de la note si la note change
      (par exemple LivrerSabots → ses 9 tranches après l'installation de travail-tranches-generiques) : le planning
      doit alors être réécrit, et c'est un changement notifié (empreinte du planning).
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par appel ; lève ValueError sur un argument sans codes.
      [sort: non]
    """
    branche, _, liste = argument.partition("|")
    branche = branche.strip()
    codes = [c.strip() for c in liste.split(",") if c.strip()]
    if not branche or not codes:
        raise ValueError(f"epreuves: « {argument} » — attendu « branche|Code1,Code2 »")
    if not existe(depot, branche):
        return {"etat": "a_faire", "detail": f"origin/{branche} absente"}
    relue, _ = installation_dans_main(depot, branche)
    if relue:
        return {"etat": "fait", "detail": f"{branche} installée (pointe relue {relue[:9]}) : étape dépassée"}
    f = E.faits_d_une_branche(depot, branche, resultats, vivants or [])
    res = f["resultats"]
    rouges = {c: res[c]["sortie"] for c in codes if c in res and res[c]["sortie"] != 0}
    manque = [c for c in codes if c not in res]
    if rouges:
        return {"etat": "a_verifier", "detail": f"{branche} {f['pointe'][:9]} : ROUGE {rouges}"
                + (f", sans résultat : {', '.join(manque)}" if manque else "")}
    if not manque:
        return {"etat": "fait", "detail": f"{branche} {f['pointe'][:9]} : {len(codes)}/{len(codes)} codes à 0 sur le code actuel"}
    if vivants and f["passages_vivants"]:
        return {"etat": "en_cours", "depuis": depart_reel(vivants, branche, [res[c]["passage"] for c in codes if c in res],
                                                          creations),
                "detail": f"{branche} : passage(s) {f['passages_vivants']} en cours, "
                          f"{len(codes) - len(manque)}/{len(codes)} vert(s)"}
    lu = "" if vivants is not None else " (passages vivants illisibles)"
    return {"etat": "a_faire", "detail": f"{branche} {f['pointe'][:9]} : {len(codes) - len(manque)}/{len(codes)} "
                                         f"vert(s), sans résultat : {', '.join(manque)}{lu}"}


def depart_reel(vivants, branche, finis=(), creations=None):
    """① RÔLE — Le départ RÉEL des épreuves d'une branche : l'heure de création du plus ancien passage DE SA POINTE,
      vivant ou fini.
    ② CONTEXTE D'APPEL — `observer_epreuves`, quand la branche a un passage vivant.
    ③ ENTRÉE — `vivants` (liste de ETAT_DES_TRAVAUX.passages_github, clé « cree » = createdAt de gh) ; `branche` ;
      `finis` : numéros des passages dont un résultat compte pour la pointe (E.faits_d_une_branche, « même code ») ;
      `creations` : {numéro en texte : createdAt} de tous les passages listés par gh (finis compris), ou None.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'heure ISO avec fuseau (« Z » écrit « +00:00 ») du plus ancien passage, parmi les
      vivants de la branche et les finis de la pointe, qui porte une heure lisible, ou None s'il n'y en a aucune.
      [rend: 1]
    ⑥ TRAITEMENT — créations des vivants de la branche, puis des passages finis de la pointe lues dans `creations`,
      gardés seulement s'ils sont créés le même JOUR (Paris) qu'un passage vivant ; heures illisibles ou sans fuseau
      ignorées ; la plus ancienne. Le pilote garde ensuite le minimum déjà vu (son `suivre`).
    ⑦ UNITÉ — heure ISO.
    ⑧ POURQUOI — constat du pilote à blanc du 09-12-2026 à 20h30 : un passage GitHub créé à 18h32 était compté depuis
      la première observation du pilote ; le cœur lit désormais la clé `depuis` de l'observation (son `echeancier`).
      Relecteur neuf du 09-12-2026 (tour 2) : pour une étape à passages SUCCESSIFS (LivrerSabots, puis Pilotage, puis
      ContratNuit), le plus ancien passage VIVANT est le dernier lancé ; l'étape a commencé avec le premier passage
      de sa pointe, même fini. Superviseur R-759 (tour 2 jugé) : un passage fini d'un AUTRE JOUR sur la même pointe
      (une épreuve d'hier, rejouée aujourd'hui) faisait remonter le départ à hier — il est écarté.
    ⑨ CE QUI CLOCHE — la création d'un passage précède son départ sur une machine (attente en file) : l'échéance vient
      plutôt tôt que tard (sens prudent). Un passage fini sorti des 100 derniers listés par gh n'a pas d'heure de
      création connue : il est ignoré, et le départ vient trop tard (sens imprudent, nommé). Les vivants sont pris
      par BRANCHE (gh ne rend pas leur commit ici) : un passage vivant d'une pointe plus ancienne compte.
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    def lire(textes):
        """① RÔLE — Les heures lisibles, avec fuseau, d'une liste de textes ISO.
        ② CONTEXTE D'APPEL — `depart_reel`, deux fois (vivants, finis).
        ③ ENTRÉE — `textes` : liste de textes ISO (« Z » permis) ou de valeurs quelconques.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : la liste des datetime avec fuseau.
          [rend: 1]
        ⑥ TRAITEMENT — non-textes, textes illisibles et heures sans fuseau écartés.
        ⑦ UNITÉ — heure.
        ⑧ POURQUOI — même lecture pour les deux sources (R-708).
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — revient toujours.
          [sort: non]
        """
        out = []
        for t in textes:
            if not isinstance(t, str):
                continue
            try:
                h = datetime.datetime.fromisoformat(t.replace("Z", "+00:00"))
            except ValueError:
                continue
            if h.tzinfo is not None:
                out.append(h)
        return out
    vivantes = lire([v.get("cree") for v in vivants or [] if v.get("branche") == branche])
    jours = {h.astimezone(PARIS).date() for h in vivantes}
    finies = [h for h in lire([(creations or {}).get(str(n)) for n in finis]) if h.astimezone(PARIS).date() in jours]
    heures = vivantes + finies
    return min(heures).isoformat() if heures else None


def commit_d_installation(depot, branche):
    """① RÔLE — Rendre le commit de main qui a installé une branche ("" s'il n'y en a pas).
    ② CONTEXTE D'APPEL — `observer_apres_installation`.
    ③ ENTRÉE — `depot` ; `branche`.
    ④ CONDITIONS D'ENTRÉE — origin/main à jour.
    ⑤ SORTIE — UNE valeur : le commit complet, ou "".
      [rend: 1]
    ⑥ TRAITEMENT — dernier commit de origin/main dont le message est « Installation de <branche> (pointe relue … »
      (même motif et même nom exact que `installation_dans_main`), à condition que `installation_dans_main` la dise
      installée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — la RepetitionGenerale se joue « sur le commit installé de main » (avis d'expert validé par Jean-Luc
      le 09-12-2026 à 20h00, « si c'est validé par un expert, oui, vas-y »).
    ⑨ CE QUI CLOCHE — voir ⑨ a du module.
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par appel.
      [sort: non]
    """
    relue, _ = installation_dans_main(depot, branche)
    if not relue:
        return ""
    for ligne in E.git(depot, "log", "origin/main", "--format=%H%x09%s", "--grep", f"Installation de {branche} (").splitlines():
        sha, _, sujet = ligne.partition("\t")
        m = MOTIF_INSTALLATION.match(sujet)
        if m and m.group(1) == branche:
            return sha
    return ""


def jobs_des_passages(gh, public, vivants_longs):
    """① RÔLE — Lire les JOBS de chaque passage long vivant : combien tournent, combien attendent, quels codes.
    ② CONTEXTE D'APPEL — `observer`, une fois par passage du pilote.
    ③ ENTRÉE — `gh` ; `public` (« propriétaire/nom ») ; `vivants_longs` : passages vivants de E.passages_github qui
      prennent des places (fiches longues).
    ④ CONDITIONS D'ENTRÉE — gh authentifié.
    ⑤ SORTIE — UNE valeur : {numéro du passage en texte : {en_cours, en_file, codes_en_jeu (ensemble), sans_job}}.
      [rend: 1]
    ⑥ TRAITEMENT — un « gh run view <id> --json jobs » par passage ; en_cours = jobs in_progress ; en_file = jobs
      non finis et pas in_progress ; codes_en_jeu = X des jobs NON FINIS nommés « jouer X » (« preparer » exclu) ;
      sans_job = aucun job rendu (passage en attente, pas encore démarré).
    ⑦ UNITÉ — jobs.
    ⑧ POURQUOI — superviseur R-759 du 09-12-2026 (tour 4, « simplifier la mesure seulement ») : la somme des n des
      titres « places p+n » compte des jobs ANNONCÉS (70 à 22h38) ; 23 seulement étaient non finis, 13 tournaient.
      Les codes en jeu disent aussi QUEL code un passage joue (relecteur neuf, tour 4 : une branche à la pointe de
      main qui joue un autre code était prise pour la RG).
    ⑨ CE QUI CLOCHE — un appel gh par passage long vivant.
    ⑩ EFFET — lance gh.
    ⑪ TERMINAISON — chaque appel borné par E.DELAI_S ; lève E.Impossible sur une réponse illisible.
      [sort: non]
    """
    out = {}
    for v in vivants_longs:
        try:
            vue = json.loads(E.commande([gh, "run", "view", str(v["passage"]), "-R", public, "--json", "jobs"]))
        except ValueError:
            raise E.Impossible(f"gh run view {v['passage']} : réponse qui n'est pas du JSON")
        js = vue.get("jobs", [])
        vivants = [j for j in js if j.get("status") != "completed"]
        out[str(v["passage"])] = {
            "en_cours": sum(1 for j in vivants if j.get("status") == "in_progress"),
            "en_file": sum(1 for j in vivants if j.get("status") != "in_progress"),
            "codes_en_jeu": {j["name"][len("jouer "):] for j in vivants if str(j.get("name", "")).startswith("jouer ")},
            "sans_job": not js}
    return out


def mesurer_le_reservoir(vivants, jobs):
    """① RÔLE — La mesure du réservoir des places longues, en JOBS qui tournent.
    ② CONTEXTE D'APPEL — `observer`, pour la ressource dont la mesure est « machines ».
    ③ ENTRÉE — `vivants` (E.passages_github, clé « places » = n du titre) ; `jobs` (`jobs_des_passages`).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {occupees, detail} (la capacité, largeur publiée, reste celle de l'adaptateur délégué).
      [rend: 1]
    ⑥ TRAITEMENT — occupées = somme des jobs in_progress ; détail « en cours X · en file Y + passages en attente Z
      (n annoncés) » (Z : passages sans job ; n : somme de leurs titres).
    ⑦ UNITÉ — jobs.
    ⑧ POURQUOI — voir ⑧ de `jobs_des_passages`. Le cœur garde l'invariant occupé > capacité → ENQUÊTER.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    en_cours = sum(j["en_cours"] for j in jobs.values())
    en_file = sum(j["en_file"] for j in jobs.values())
    attente = [v for v in vivants or [] if jobs.get(str(v["passage"]), {}).get("sans_job")]
    annonces = sum(v.get("places") or 0 for v in attente)
    return {"occupees": en_cours, "detail": f"en cours {en_cours} · en file {en_file} + passages en attente "
                                            f"{len(attente)} ({annonces} annoncés)"}


def observer_apres_installation(depot, argument, resultats, vivants=None, jobs=None):
    """① RÔLE — Observer une étape « apres_installation:<branche>[+<branche>…]|Code1,Code2 » : chaque code joué sur
      GitHub sur un commit de main qui DESCEND de l'installation de chaque branche nommée.
    ② CONTEXTE D'APPEL — `observer`.
    ③ ENTRÉE — `depot` ; `argument` ; `resultats` : première valeur de E.resultats_github ; `vivants` : première
      valeur de E.passages_github, ou None ; `jobs` : valeur de `jobs_des_passages`, ou None.
    ④ CONDITIONS D'ENTRÉE — origin/main à jour.
    ⑤ SORTIE — UNE valeur : {etat, detail, depuis?, passage_du_depart?}. fait : tous les codes à 0 · a_verifier : un
      code non nul, ou un passage en attente SANS JOB sur une pointe qui compte (« passage en attente, codes
      illisibles avant démarrage ») · en_cours : un passage vivant dont la pointe compte ET dont les codes en jeu
      contiennent un code encore sans résultat (depuis = la création de CE passage, passage_du_depart = son numéro)
      · a_faire : une branche pas installée, ou un code sans résultat et rien qui le joue.
      [rend: 1]
    ⑥ TRAITEMENT — `commit_d_installation` de chaque branche ; une pointe jouée COMPTE si elle descend de chacun de
      ces commits ET appartient à origin/main (`descend_du_lot`, git merge-base --is-ancestor) ; pour chaque code, le
      résultat le plus récent parmi les pointes qui comptent.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — RG sur « le commit installé de main » (avis d'expert validé par Jean-Luc le 09-12-2026 à 20h00).
      Superviseur R-759 du 09-12-2026 (tour 2 jugé, ARRÊTER ET SIMPLIFIER) : exiger le commit EXACT (même code)
      demandait une RG par installation ; une RG sur un commit de main qui descend de TOUTES les installations du lot
      les couvre toutes — UNE étape RG pour le lot. Cas réel : RG lancée sur 2f11ce211 (passage public 48402490807,
      branche travail-rg-main), qui descend des quatre installations du soir.
    ⑨ CE QUI CLOCHE — tour 4 : un passage ne compte que s'il JOUE un code encore sans résultat (`jobs_des_passages`,
      relecteur neuf : une branche à la pointe de main qui jouait un autre code était prise pour la RG) ; tant qu'il
      n'a pas démarré, ses codes sont illisibles → à vérifier. Une pointe de branche qui AVANCE pendant le passage
      est lue au moment du pilote, pas à celui du passage, et un revert sur main n'est pas vu (tous deux au BACKLOG). Chaque pointe
      jouée qui porte un code demandé coûte deux à cinq appels git (mémorisés par pointe).
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée ; lève ValueError sur un argument sans branche ou sans codes.
      [sort: non]
    """
    tete, _, liste = argument.partition("|")
    branches = [b.strip() for b in tete.split("+") if b.strip()]
    codes = [c.strip() for c in liste.split(",") if c.strip()]
    if not branches or not codes:
        raise ValueError(f"apres_installation: « {argument} » — attendu « branche[+branche…]|Code1,Code2 »")
    shas = {b: commit_d_installation(depot, b) for b in branches}
    manquent = [b for b, x in shas.items() if not x]
    if manquent:
        return {"etat": "a_faire", "detail": f"{', '.join(manquent)} pas encore installée(s)"}
    lot = ", ".join(f"{b} ({x[:9]})" for b, x in shas.items())
    memo = {}

    def compte(pointe):
        """① RÔLE — Dire si une pointe compte pour le lot, en mémorisant la réponse par pointe.
        ② CONTEXTE D'APPEL — `observer_apres_installation`, pour chaque pointe jouée et chaque passage vivant.
        ③ ENTRÉE — `pointe` : commit ou référence ; lit `memo`, `depot` et `shas` de l'appelant.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : vrai ou faux.
          [rend: 1]
        ⑥ TRAITEMENT — `descend_du_lot` au premier appel pour cette pointe, puis la valeur gardée.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — une même pointe porte plusieurs codes : la filiation ne se calcule qu'une fois.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — remplit `memo` ; lance git au premier appel.
        ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par appel git.
          [sort: non]
        """
        if pointe not in memo:
            memo[pointe] = descend_du_lot(depot, pointe, shas.values())
        return memo[pointe]
    vus = {}
    for pointe, par_code in resultats.items():
        for c in codes:
            r = par_code.get(c)
            if r and (c not in vus or r["heure"] >= vus[c]["heure"]) and compte(pointe):
                vus[c] = r
    rouges = {c: vus[c]["sortie"] for c in codes if c in vus and vus[c]["sortie"] != 0}
    manque = [c for c in codes if c not in vus]
    if rouges:
        return {"etat": "a_verifier", "detail": f"après {lot} : ROUGE {rouges}"}
    if not manque:
        return {"etat": "fait", "detail": f"après {lot} : {len(codes)}/{len(codes)} codes à 0"}
    sur_le_lot = [v for v in vivants or [] if v.get("branche") and existe(depot, v["branche"])
                  and compte(f"origin/{v['branche']}")]
    jeu = lambda v: (jobs or {}).get(str(v["passage"]), {})   # noqa: E731
    tournent = sorted((v for v in sur_le_lot if set(manque) & jeu(v).get("codes_en_jeu", set())),
                      key=lambda v: str(v.get("cree")))
    if tournent:
        v = tournent[0]
        return {"etat": "en_cours", "depuis": v["cree"].replace("Z", "+00:00") if isinstance(v.get("cree"), str) else None,
                "passage_du_depart": str(v["passage"]),
                "detail": f"après {lot} : passage {v['passage']} joue {sorted(set(manque) & jeu(v)['codes_en_jeu'])} "
                          f"sur une pointe qui descend du lot ; sans résultat : {', '.join(manque)}"}
    attente = [v for v in sur_le_lot if jeu(v).get("sans_job")]
    if attente:
        return {"etat": "a_verifier", "detail": f"après {lot} : passage en attente, codes illisibles avant démarrage "
                                                f"({attente[0]['passage']}) ; sans résultat : " + ", ".join(manque)}
    return {"etat": "a_faire", "detail": f"après {lot} : sans résultat : {', '.join(manque)}"}


def descend_du_lot(depot, pointe, installations):
    """① RÔLE — LA règle « une épreuve compte pour le lot » : la pointe jouée descend de chaque commit d'installation
      du lot ET appartient à origin/main.
    ② CONTEXTE D'APPEL — `observer_apres_installation`, une fois par pointe (mémorisé par l'appelant).
    ③ ENTRÉE — `depot` ; `pointe` (commit ou référence) ; `installations` (commits d'installation).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — `ancetre(installation, pointe)` pour chacune, puis `ancetre(pointe, origin/main)`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — voir ⑧ de `observer_apres_installation` (filiation, et non même code sur le commit exact).
    ⑨ CE QUI CLOCHE — une pointe de main postérieure qui aurait RETIRÉ une installation (revert) compte encore.
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par appel.
      [sort: non]
    """
    return all(ancetre(depot, x, pointe) for x in installations) and ancetre(depot, pointe, "origin/main")


def observer_backlog(texte_du_backlog, motif):
    """① RÔLE — Observer une étape « backlog:<A-n ou texte> » : l'entrée est écrite au BACKLOG de main.
    ② CONTEXTE D'APPEL — `observer`.
    ③ ENTRÉE — `texte_du_backlog` : le BACKLOG lu sur origin/main ; `motif` : « A-1354 » ou un texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {etat : fait ou a_faire, detail}.
      [rend: 1]
    ⑥ TRAITEMENT — « A-n » : une LIGNE DE TABLEAU qui commence par « | A-n | » (A-135 ne répond pas à A-1354) ;
      sinon : le texte présent tel quel.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — une décision n'existe que consignée (R-735 pour les règles ; les décisions datées vivent au BACKLOG).
    ⑨ CE QUI CLOCHE — voir ⑨ c du module.
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient toujours.
      [sort: non]
    """
    motif = motif.strip()
    if re.fullmatch(r"A-\d+", motif):
        ok = re.search(rf"(?m)^\|\s*{re.escape(motif)}\s*\|", texte_du_backlog) is not None
        quoi = f"ligne « | {motif} | »"
    else:
        ok = motif in texte_du_backlog
        quoi = f"texte « {motif} »"
    return {"etat": "fait" if ok else "a_faire", "detail": f"BACKLOG de main : {quoi} {'présente' if ok else 'absente'}"}


def observer_contient(depot, argument):
    """① RÔLE — Observer une étape « contient:<cible>|<source> » : la version installée de <source> est dans <cible>.
    ② CONTEXTE D'APPEL — `observer`.
    ③ ENTRÉE — `depot` ; `argument`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {etat : fait ou a_faire, detail}.
      [rend: 1]
    ⑥ TRAITEMENT — `installation_dans_main(source)` ; puis la pointe relue installée est-elle ancêtre de
      origin/<cible> ?
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « fusion de main dans travail-onc après H » (plan du 09-12-2026) : le geste est fait quand la cible
      contient ce que H a installé, quel que soit le commit de fusion.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée ; lève ValueError sur un argument incomplet.
      [sort: non]
    """
    cible, _, source = (x.strip() for x in argument.partition("|"))
    if not cible or not source:
        raise ValueError(f"contient: « {argument} » — attendu « cible|source »")
    relue, detail = installation_dans_main(depot, source)
    if not relue:
        return {"etat": "a_faire", "detail": f"source pas installée — {detail}"}
    if not existe(depot, cible):
        return {"etat": "a_faire", "detail": f"origin/{cible} absente"}
    ok = ancetre(depot, relue, f"origin/{cible}")
    return {"etat": "fait" if ok else "a_faire",
            "detail": f"{cible} {'contient' if ok else 'ne contient pas'} {source} installée ({relue[:9]})"}


def mesurer_l_installation(I, depot):
    """① RÔLE — Mesurer la ressource « installation » : BLOQUÉE tant qu'un passage interdit l'installation (A-818).
    ② CONTEXTE D'APPEL — `observer`, une fois par ressource de mesure « installation ».
    ③ ENTRÉE — `I` : INSTALLER ; `depot`.
    ④ CONDITIONS D'ENTRÉE — gh authentifié (sinon mesure impossible).
    ⑤ SORTIE — UNE valeur : {occupees, capacite?, detail} — capacite 0 s'il y a un bloquant ; occupees None si
      INSTALLER n'a pas pu lire GitHub.
      [rend: 1]
    ⑥ TRAITEMENT — I.passages_en_cours(depot) : une liste (version de main au 09-12-2026) = tous bloquants ; un
      couple (version de travail-installer-pendant-les-epreuves) = (bloquants, tolérés).
    ⑦ UNITÉ — places.
    ⑧ POURQUOI — A-818 : « installer seulement quand rien ne tourne ni n'attend son tour, vérifié par un programme
      juste avant chaque installation » ; le programme qui le vérifie est appelé, pas recopié.
    ⑨ CE QUI CLOCHE — voir ⑨ e du module. INSTALLER revérifie au moment d'installer : ceci n'est qu'un regard.
    ⑩ EFFET — lance gh.
    ⑪ TERMINAISON — celle d'INSTALLER.passages_en_cours.
      [sort: non]
    """
    try:
        r = I.passages_en_cours(depot)
    except (Exception, SystemExit) as e:  # INSTALLER lève son Arret, ou sort : mesure impossible, jamais 0
        return {"occupees": None, "detail": f"INSTALLER.passages_en_cours illisible : {type(e).__name__} {e}"}
    bloquants = r[0] if isinstance(r, tuple) else r
    if bloquants:
        return {"occupees": 0, "capacite": 0, "detail": f"A-818 : {len(bloquants)} passage(s) bloquant(s), dont {bloquants[0]}"}
    return {"occupees": 0, "detail": "A-818 : aucun passage bloquant"}


def observer(planning, racine, params):
    """Rend l'état réel des étapes du planning et la mesure des ressources, pour le cœur.
    ① RÔLE — Voir ① du module.
    ② CONTEXTE D'APPEL — le cœur (PILOTER_UN_PLANNING.observer), une fois par passage.
    ③ ENTRÉE — `planning` (valeur de lire_planning du cœur) ; `racine` ; `params`.
    ④ CONDITIONS D'ENTRÉE — voir ④ du module.
    ⑤ SORTIE — DEUX valeurs : observations, mesures (voir ⑤ du module).
      [rend: 2]
    ⑥ TRAITEMENT — voir ⑥ du module.
    ⑦ UNITÉ — places.
    ⑧ POURQUOI — voir ⑧ du module.
    ⑨ CE QUI CLOCHE — voir ⑨ du module.
    ⑩ EFFET — voir ⑩ du module.
    ⑪ TERMINAISON — voir ⑪ du module.
      [sort: non]
    """
    depot = params.get("depot") or racine
    A = _charger("ADAPTATEUR_PILOTAGE_CAC40.py", "adaptateur_pilotage_cac40")
    a_moi = {r for r, l in planning["ressources"].items() if l.get("mesure", "").split()[:1] == [ROLE_INSTALLATION]}
    copie = dict(planning, ressources={r: l for r, l in planning["ressources"].items() if r not in a_moi})
    obs, mes = A.observer(copie, racine, params)
    del CONTROLES_DU_PASSAGE[:]
    CONTROLES_DU_PASSAGE.extend(A.CONTROLES_DU_PASSAGE)
    etapes = {e: l for e, l in planning["etapes"].items() if not l["preuve"].startswith("branche:")}
    X = I = None
    if any(l["preuve"].startswith("relu:") for l in etapes.values()) or a_moi:
        X = _charger("ADAPTATEUR_EXECUTION_CAC40.py", "adaptateur_execution_cac40")
        I = X._installer()
    resultats = vivants = None
    creations, jobs = {}, None
    reservoir = [r for r, l in planning["ressources"].items() if l.get("mesure", "").split()[:1] == ["machines"]]
    if reservoir or any(l["preuve"].startswith(("epreuves:", "apres_installation:")) for l in etapes.values()):
        resultats, _ = E.resultats_github(depot)
        gh, public = params.get("gh", "gh"), params.get("public", E.PUBLIC_PAR_DEFAUT)
        try:
            vivants, _ = E.passages_github(gh, public, E.largeur_publiee(depot)["fiches_longues"], tous=creations)
            jobs = jobs_des_passages(gh, public, [v for v in vivants if v.get("places")])
        except E.Impossible as x:
            vivants, jobs = None, None
            for r in reservoir:
                mes[r] = {"occupees": None, "detail": f"jobs des passages illisibles : {x}"}
        for r in reservoir:
            if jobs is not None:
                mes[r] = dict(mes.get(r, {}), **mesurer_le_reservoir(vivants, jobs))
    backlog = None
    for e, l in etapes.items():
        prefixe, _, arg = l["preuve"].partition(":")
        arg = arg.strip()
        if prefixe == "installee":
            obs[e] = observer_installee(depot, arg)
        elif prefixe == "relu":
            obs[e] = observer_relu(depot, arg, X, I)
        elif prefixe == "epreuves":
            obs[e] = observer_epreuves(depot, arg, resultats, vivants, creations)
        elif prefixe == "apres_installation":
            obs[e] = observer_apres_installation(depot, arg, resultats, vivants, jobs)
        elif prefixe == "contient":
            obs[e] = observer_contient(depot, arg)
        elif prefixe == "backlog":
            if backlog is None:
                backlog = E.git(depot, "show", f"origin/main:{params.get('backlog_au_depot', 'BACKLOG_DECISIONS.md')}")
            obs[e] = observer_backlog(backlog, arg)
    for r in a_moi:
        mes[r] = mesurer_l_installation(I, depot)
    return obs, mes
