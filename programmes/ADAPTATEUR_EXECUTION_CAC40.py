#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ADAPTATEUR_EXECUTION_CAC40.py — l'adaptateur d'exécution du projet CAC 40 pour programmes/EXECUTER_UN_PLANNING.py.
Ven 27-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. « Ce fichier dit à l'exécutant générique comment, DANS CE PROJET, on lance une épreuve GitHub, ce
qu'on peut faire d'une relecture Cowork, et comment on voit qu'un passage d'épreuves ou une relecture est fini ; il
sert à ce que le cœur ne connaisse ni git, ni GitHub, ni Cowork (A-1017, décision du 25-11-2026 20h52). »
Nommé dans planning.csv par la clé adaptateur_d_execution. Aucun geste n'est recopié : l'envoi passe par
programmes/ENVOYER_LES_EPREUVES_SUR_GITHUB.py, la lecture des résultats et du verdict d'un RELU par
programmes/ETAT_DES_TRAVAUX.py (R-708 : deux implémentations d'une même chose divergent toujours).

① RÔLE — Fournir LANCEURS (github, cowork, suivre_github), DETECTEURS (relu, github) et QUI_LANCE.
② CONTEXTE D'APPEL — chargé par EXECUTER_UN_PLANNING.lire_les_declarations ; ses fonctions sont appelées par le cœur.
③ ENTRÉE — paramètre de planning depot_prive : un clone COMPLET du dépôt privé (origin = le privé).
④ CONDITIONS D'ENTRÉE — git sans invite ; identifiants de poussée au public pour le lanceur github.
⑤ SORTIE — —
⑥ TRAITEMENT — voir chaque fonction.
⑦ UNITÉ — secondes (délai de l'envoi).
⑧ POURQUOI — A-823 (15-11-2026) : « un passage de Cowork tourne dans une autre session et ne prévient pas le Chat ;
  une demande GitHub non plus » ; A-898 : lancer la suite dès qu'une étape finit.
⑨ CE QUI CLOCHE — (a) Aucun programme ne peut déclencher une tâche planifiée Cowork : c'est un geste d'agent (outil
  de tâches planifiées de la conversation) ou de Jean-Luc ; le lanceur cowork rend donc « manuel », jamais « lancée ».
  (b) Les détecteurs lancent « git fetch » : sans réseau, MESURE IMPOSSIBLE (code 4), rien n'est conclu.
⑩ EFFET — ceux des programmes appelés.
⑪ TERMINAISON — chaque commande est bornée (DELAI_ENVOI_S ; ETAT_DES_TRAVAUX.DELAI_S pour git).
"""
import importlib.util
import json
import os
import subprocess
import sys

_ICI = os.path.dirname(os.path.abspath(__file__))
DELAI_ENVOI_S = 900


def _etat_des_travaux():
    """① RÔLE — Charger programmes/ETAT_DES_TRAVAUX.py (lecteur des résultats GitHub et des verdicts de RELU).
    ② CONTEXTE D'APPEL — les détecteurs.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — le fichier est à côté de celui-ci.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : on importe, on ne recopie pas.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — exécute le module (sans effet à l'import).
    ⑪ TERMINAISON — revient.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location("etat_des_travaux", os.path.join(_ICI, "ETAT_DES_TRAVAUX.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _installer():
    """① RÔLE — Charger programmes/INSTALLER.py (motif de signature « RELU PAR : Cowork », et LIVRER.est_cowork).
    ② CONTEXTE D'APPEL — `detecter_relu`.
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — INSTALLER.py et LIVRER.py à côté de ce fichier.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib, depuis le dossier de ce fichier (INSTALLER importe LIVRER par son propre chemin).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : la signature d'un RELU de Cowork se lit à un seul endroit, celui de l'installation.
    ⑨ CE QUI CLOCHE — charger INSTALLER exécute ses définitions de tête (aucun geste) ; il ajoute son dossier aux
      chemins d'import.
    ⑩ EFFET — exécute le module.
    ⑪ TERMINAISON — revient.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location("installer_du_depot", os.path.join(_ICI, "INSTALLER.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _depot(ctx):
    """① RÔLE — Rendre le clone privé désigné par le paramètre depot_prive.
    ② CONTEXTE D'APPEL — chaque fonction de ce fichier.
    ③ ENTRÉE — `ctx` (params).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le chemin.
      [rend: 1]
    ⑥ TRAITEMENT — lire, vérifier que c'est un dossier git.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — le cœur ne connaît pas git : le chemin vient du planning.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient ou lève ValueError.
      [sort: non]
    """
    d = ctx["params"].get("depot_prive", "")
    if not d or not os.path.isdir(os.path.join(d, ".git")) and not os.path.isfile(os.path.join(d, ".git")):
        raise ValueError(f"paramètre depot_prive absent ou pas un clone git : « {d} »")
    return d


def lancer_github(argument, ctx):
    """① RÔLE — Déposer une demande d'épreuves longues sur GitHub pour « branche|Code1,Code2 ».
    ② CONTEXTE D'APPEL — l'exécutant, pour une étape dont actions.csv dit « github ».
    ③ ENTRÉE — `argument` : « branche|Code1,Code2 » ; `ctx` (params.depot_prive, journal).
    ④ CONDITIONS D'ENTRÉE — branche déjà poussée au privé ; clone complet.
    ⑤ SORTIE — DEUX valeurs : « lancee » si ENVOYER_LES_EPREUVES_SUR_GITHUB.py rend 0 ET écrit « ENVOYÉ », sinon
      « echec » ; le texte de sa dernière ligne.
      [rend: 2]
    ⑥ TRAITEMENT — sous-processus borné, sorties au journal, PRIVE=depot_prive.
    ⑦ UNITÉ — secondes.
    ⑧ POURQUOI — l'envoi existe déjà (R-708) ; son code 1 (REFUSÉ) et 5 (PLANTAGE) sont des échecs.
    ⑨ CE QUI CLOCHE — « ENVOYÉ » ne dit pas que le relais a accepté la demande (⑨ du programme d'envoi) : la fin se
      voit au détecteur github.
    ⑩ EFFET — pousse au dépôt public (voir le programme d'envoi).
    ⑪ TERMINAISON — bornée par DELAI_ENVOI_S.
      [sort: non]
    """
    depot = _depot(ctx)
    env = dict(os.environ, PRIVE=depot)
    try:
        with open(ctx["journal"], "w", encoding="utf-8") as j:
            r = subprocess.run([sys.executable, "-B", os.path.join(_ICI, "ENVOYER_LES_EPREUVES_SUR_GITHUB.py"), argument],
                               cwd=depot, env=env, stdin=subprocess.DEVNULL, stdout=j, stderr=subprocess.STDOUT,
                               timeout=DELAI_ENVOI_S)
    except subprocess.TimeoutExpired:
        return "echec", f"envoi au-delà de {DELAI_ENVOI_S} s, arrêté"
    with open(ctx["journal"], encoding="utf-8", errors="replace") as j:
        lignes = [x for x in j.read().splitlines() if x.strip()]
    fin = lignes[-1][:300] if lignes else "(rien écrit)"
    if r.returncode == 0 and any(" ENVOYÉ " in x for x in lignes):
        return "lancee", fin
    return "echec", f"code {r.returncode} — {fin}"


def lancer_cowork(argument, ctx):
    """① RÔLE — Dire, pour une relecture Cowork, qui doit la lancer : un programme ne le peut pas.
    ② CONTEXTE D'APPEL — l'exécutant, pour une étape dont actions.csv dit « cowork ».
    ③ ENTRÉE — `argument` : le nom de la tâche planifiée Cowork à déclencher, ou la branche à relire ; `ctx` :
      le contexte de l'exécutant (non lu).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : « manuel » ; le geste à faire.
      [rend: 2]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — ⑨ (a) de l'en-tête : déclencher une tâche planifiée est un outil de conversation, pas un
      programme ; le dire vaut mieux que d'écrire « lancée » en silence.
    ⑨ CE QUI CLOCHE — THÉORIQUE — à tester : que le connecteur de tâches planifiées de la conversation déclenche
      une tâche Cowork.
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient.
      [sort: non]
    """
    return "manuel", (f"relecture Cowork « {argument} » : à déclencher par le Chat (outil de tâches planifiées — "
                      "THÉORIQUE, à tester) ou par Jean-Luc ; la note echanges/A_RELIRE.md doit être poussée avant")


def detecter_relu(argument, ctx):
    """① RÔLE — Guetter la fin d'une relecture Cowork : le dernier commit qui touche echanges/RELU.md sur la branche.
    ② CONTEXTE D'APPEL — l'exécutant, pour une étape dont reveils.csv dit « relu ».
    ③ ENTRÉE — `argument` : la branche (sans « origin/ ») ; `ctx` (params.depot_prive).
    ④ CONDITIONS D'ENTRÉE — la branche existe à origin.
    ⑤ SORTIE — UNE valeur : un RELU qui ne compte pas (`ne_compte_pas` : non signé Cowork, sans pointe relue, pointe
      hors de l'histoire, code changé depuis) rend {signature : "", verdict : "", detail : la raison} — il ne termine
      pas l'étape, qui attend une vraie relecture (et ENQUÊTE à l'échéance). Sinon {signature : le commit, verdict :
      « LIVRÉ » si la ligne de verdict du RELU dit
      DÉPLOYABLE (au sens de ETAT_DES_TRAVAUX.est_deployable : « DÉPLOYABLE APRÈS CORRECTIONS » ne l'est pas) ou
      LIVRÉ, « NON LIVRÉ » pour toute autre ligne de verdict (« NON DÉPLOYABLE », « À REPRENDRE »…), "" sans ligne
      de verdict ; detail}.
      [rend: 1]
    ⑥ TRAITEMENT — git fetch ; git log -1 sur echanges/RELU.md ; ETAT_DES_TRAVAUX.verdict_du_relu (la ligne de
      verdict exacte, blocs de code sautés) puis ETAT_DES_TRAVAUX.est_deployable (R-708 : le classement existe).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-823 : la fin d'un passage de Cowork est la poussée de son RELU. OUT1-1 (RELU Cowork du
      02-12-2026, 03h52, sur 04debbf1d) : tout RELU, même « NON DÉPLOYABLE — À REPRENDRE », rendait « LIVRÉ » ; l'étape
      de relecture était comptée faite et la suite libérée. Un refus du relecteur ne libère jamais la suite (A-1146).
    ⑨ CE QUI CLOCHE — voir `ne_compte_pas` ; OUT1-5 et OUT1-6 (classement hérité d'ETAT_DES_TRAVAUX) acceptés d'office.
    ⑩ EFFET — git fetch.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par commande ; lève Impossible.
      [sort: non]
    """
    E, I = _etat_des_travaux(), _installer()
    depot = _depot(ctx)
    E.git(depot, "fetch", "-q", "origin")
    ref = f"origin/{argument}"
    sig = E.git(depot, "log", "-1", "--format=%H", ref, "--", "echanges/RELU.md").strip()
    try:
        relu = E.git(depot, "show", f"{ref}:echanges/RELU.md") if sig else ""
    except E.Impossible:
        relu = ""
    v = E.verdict_du_relu(relu)
    pourquoi = ne_compte_pas(E, I, depot, ref, sig, relu)
    if pourquoi:
        return {"signature": "", "verdict": "",
                "detail": f"RELU {sig[:9] or 'absent'} sur {argument} NON COMPTÉ : {pourquoi} — verdict lu « {v or 'aucun'} »"}
    favorable = E.est_deployable(v) or v.strip("* ").upper() == "LIVRÉ"
    return {"signature": sig, "verdict": ("LIVRÉ" if favorable else "NON LIVRÉ") if v else "",
            "detail": f"RELU {sig[:9]} de Cowork sur {argument} — verdict du relecteur : « {v or 'aucun'} »"}


def ne_compte_pas(E, I, depot, ref, sig, relu):
    """① RÔLE — Dire pourquoi un RELU ne compte PAS comme la relecture du code actuel de la branche ("" s'il compte).
    ② CONTEXTE D'APPEL — `detecter_relu`.
    ③ ENTRÉE — `E` : ETAT_DES_TRAVAUX ; `I` : INSTALLER ; `depot` : le clone ; `ref` : « origin/<branche> » ; `sig` : le
      dernier commit qui touche echanges/RELU.md ("" sans RELU) ; `relu` : son texte.
    ④ CONDITIONS D'ENTRÉE — `ref` lu (fetch fait).
    ⑤ SORTIE — UNE valeur : la raison, ou "" si le RELU compte.
      [rend: 1]
    ⑥ TRAITEMENT — dans l'ordre : RELU absent ; ligne « RELU PAR : Cowork » absente (I.MOTIF_RELU_PAR_COWORK) ; auteur
      git du commit du RELU hors de la liste fermée des noms de Cowork (I.L.est_cowork, LIVRER.NOMS_DE_COWORK) ; pointe relue illisible (E.pointe_relue) ; pointe
      relue hors de l'histoire de la branche ; code changé depuis la pointe relue (E.meme_code : seuls echanges/ et
      archives/ ne comptent pas).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — OUT1-4 (RELU de Cowork du 02-12-2026, 05h14, sur 4b40e338e) : un RELU « DÉPLOYABLE » non signé
      Cowork, sans pointe relue, ou sur une pointe dont le code a changé depuis, était compté LIVRÉ, et la suite
      libérée. Mêmes conditions que l'installation (INSTALLER.juger_le_relu) et que le rangement
      (ETAT_DES_TRAVAUX.ranger), par leurs propres fonctions (R-708).
    ⑨ CE QUI CLOCHE — l'auteur git se déclare (même limite qu'INSTALLER, son ⑨) ; un code changé APRÈS qu'un RELU
      favorable a terminé l'étape ne la rouvre pas (la preuve écrite reste ; l'installation revérifie).
    ⑩ EFFET — lance git en lecture.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par commande ; lève Impossible.
      [sort: non]
    """
    if not sig:
        return "aucun RELU sur la branche"
    if not I.MOTIF_RELU_PAR_COWORK.search(relu):
        return "le RELU ne porte pas « RELU PAR : Cowork »"
    auteur = E.git(depot, "log", "-1", "--format=%an", sig).strip()
    if not I.L.est_cowork(auteur):
        return f"le commit du RELU n'est pas de Cowork (auteur : {auteur or 'aucun'})"
    relue = E.pointe_relue(depot, relu)
    if not relue:
        return "le RELU ne nomme pas de pointe relue lisible"
    if E.commande(["git", "-C", depot, "merge-base", "--is-ancestor", relue, ref], tolere=True) != 0:
        return f"pointe relue {relue[:9]} hors de l'histoire de {ref}"
    pointe = E.git(depot, "rev-parse", ref).strip()
    if not E.meme_code(depot, relue, pointe):
        return f"le code a changé depuis la pointe relue {relue[:9]} (pointe actuelle {pointe[:9]})"
    return ""


def lire_l_argument_github(argument):
    """① RÔLE — Découper l'argument d'une étape GitHub : « branche|Code1,Code2 » ou « branche|Code1,Code2|apres=AAAA-MM-JJTHH:MM ».
    ② CONTEXTE D'APPEL — `detecter_github`, `suivre_github`.
    ③ ENTRÉE — `argument` : le texte de la 3e colonne de actions.csv ou de reveils.csv.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : la branche ; la liste des codes ; l'heure « apres » (datetime de Paris) ou None.
      [rend: 3]
    ⑥ TRAITEMENT — découpe sur « | » puis « , » ; « apres= » lu à l'heure de Paris.
    ⑦ UNITÉ — heure de Paris, à la minute.
    ⑧ POURQUOI — une étape SUIVIE (envoi fait hors de l'exécutant, sans relance) doit dire à partir de quand un
      résultat est le sien : avant cette heure, c'est le résultat d'un envoi plus ancien (OUT2, 02-12-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — revient ou lève ValueError (branche vide, aucun code, morceau inconnu, heure illisible).
      [sort: non]
    """
    import datetime
    from zoneinfo import ZoneInfo
    morceaux = argument.split("|")
    branche = morceaux[0].strip()
    codes = [c.strip() for c in (morceaux[1] if len(morceaux) > 1 else "").split(",") if c.strip()]
    apres = None
    for m in morceaux[2:]:
        if not m.strip().startswith("apres="):
            raise ValueError(f"morceau inconnu « {m} » dans « {argument} » (seul « apres=AAAA-MM-JJTHH:MM » est lu)")
        apres = datetime.datetime.strptime(m.strip()[len("apres="):], "%Y-%m-%dT%H:%M").replace(
            tzinfo=ZoneInfo("Europe/Paris"))
    if not branche or not codes:
        raise ValueError(f"argument sans branche ou sans codes : « {argument} »")
    return branche, codes, apres


def suivre_github(argument, ctx):
    """① RÔLE — « Lancer » une étape GitHub dont les épreuves ont DÉJÀ été envoyées hors de l'exécutant (par le Chat
      ou un agent) : ne rien relancer, vérifier que la branche existe, et laisser le détecteur github guetter la fin.
    ② CONTEXTE D'APPEL — l'exécutant, pour une étape dont actions.csv dit « suivre_github ».
    ③ ENTRÉE — `argument` : « branche|Code1,Code2|apres=AAAA-MM-JJTHH:MM » (apres = heure de l'envoi, lue dans la
      preuve de l'agent, par exemple « 15h37 ENVOYÉ travail-r505-REUNION 4fa6e45a9 : … ») ; `ctx` (params.depot_prive).
    ④ CONDITIONS D'ENTRÉE — clone complet du dépôt privé.
    ⑤ SORTIE — DEUX valeurs : « lancee » si la branche existe à origin et que « apres= » est donné, sinon « echec » ;
      le texte dit que RIEN n'a été envoyé.
      [rend: 2]
    ⑥ TRAITEMENT — `lire_l_argument_github` ; git fetch ; git rev-parse origin/<branche>.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — OUT2 (Jean-Luc, 02-12-2026 15h49, « 1 ») : sur le vrai plan, OUT1 ne lançait rien et ne suivait rien,
      parce que les épreuves en cours avaient été envoyées à la main. Les renvoyer occuperait deux fois les places
      GitHub (A-896) et le préambule interdit de relancer ce qui tourne ; les ignorer laisse la suite sans réveil.
    ⑨ CE QUI CLOCHE — ce lanceur ne prouve pas que l'envoi a eu lieu : s'il n'a pas eu lieu, aucun résultat n'arrive
      et le pilote écrit ENQUÊTER à l'échéance (duree_h de etapes.csv).
    ⑩ EFFET — git fetch.
    ⑪ TERMINAISON — bornée par ETAT_DES_TRAVAUX.DELAI_S par commande.
      [sort: non]
    """
    branche, codes, apres = lire_l_argument_github(argument)
    if apres is None:
        return "echec", f"« apres=AAAA-MM-JJTHH:MM » obligatoire pour suivre un envoi (sinon un ancien résultat ferait foi) : « {argument} »"
    E = _etat_des_travaux()
    depot = _depot(ctx)
    E.git(depot, "fetch", "-q", "origin")
    if E.commande(["git", "-C", depot, "rev-parse", "--verify", "-q", f"origin/{branche}^{{commit}}"], tolere=True) != 0:
        return "echec", f"branche origin/{branche} introuvable : rien à suivre"
    return "lancee", (f"RIEN N'EST ENVOYÉ : épreuves {','.join(codes)} de {branche} envoyées hors de l'exécutant, "
                      f"suivies à partir du {apres:%d-%m-%Y %Hh%M} par le détecteur github")


def detecter_github(argument, ctx):
    """① RÔLE — Guetter la fin d'un passage d'épreuves GitHub : chaque code demandé a un résultat sur le CODE actuel de
      la branche, quel que soit le commit qui l'a joué (la pointe relue, ou toute pointe de même code).
    ② CONTEXTE D'APPEL — l'exécutant, pour une étape dont reveils.csv dit « github ».
    ③ ENTRÉE — `argument` : « branche|Code1,Code2 » ou « branche|Code1,Code2|apres=AAAA-MM-JJTHH:MM » ; `ctx`
      (params.depot_prive).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : {signature : « incomplet » tant qu'un code manque (texte FIXE : ni la pointe ni les
      résultats partiels n'y entrent), sinon les codes avec leur passage et leur code de sortie en JSON ; verdict :
      « LIVRÉ » si tous valent 0, « NON LIVRÉ » sinon, "" si incomplet ; fini : vrai si « apres= » est donné et que
      tous les codes ont un résultat postérieur à cette heure, OU qu'un code déjà revenu après cette heure est rouge
      (la fin se lit alors sans signature de départ, verdict « NON LIVRÉ », sans attendre les autres) ; detail}.
      [rend: 1]
    ⑥ TRAITEMENT — `lire_l_argument_github` ; git fetch ; ETAT_DES_TRAVAUX.resultats_github puis
      ETAT_DES_TRAVAUX.faits_d_une_branche, qui garde pour chaque code le résultat le plus récent parmi les commits de
      la branche de MÊME CODE que la pointe (ETAT_DES_TRAVAUX.meme_code : seuls echanges/ et archives/ diffèrent) —
      R-708, la règle est celle du tableau des travaux ; résultats antérieurs à « apres » écartés.
    ⑦ UNITÉ — heure du commit de la branche de résultat (secondes Unix), comparée à « apres ».
    ⑧ POURQUOI — Défaut 1 du lot ACTIONS (02-12-2026 15h43) : ce détecteur lisait les résultats de la seule TÊTE de
      branche ; le commit de RELU de Cowork, qui ne touche que echanges/, déplace la tête : E1b, E1FIX, GRILLE
      restaient « résultats manquants » à 15h38 alors que leurs épreuves avaient joué. Et la signature « incomplet
      <pointe> » changeait au même déplacement : l'étape se serait terminée À VÉRIFIER sans aucun résultat.
    ⑨ CE QUI CLOCHE — (a) une branche déjà installée (même code que main) n'a plus de résultats lisibles ici
      (faits_d_une_branche s'arrête) : l'étape reste incomplète et ENQUÊTE à l'échéance. (b) Sans « apres », des
      résultats plus anciens de même code comptent : la fin se lit alors au changement de signature (un nouveau
      passage change le numéro), et un premier résultat neuf parmi plusieurs anciens termine l'étape trop tôt —
      d'où « apres » pour toute étape suivie. (c) Un code poussé après l'envoi rend les résultats caducs : l'étape
      attend des épreuves qui ne viendront qu'à un nouvel envoi.
    ⑩ EFFET — git fetch.
    ⑪ TERMINAISON — bornée par commande ; lève Impossible ou ValueError.
      [sort: non]
    """
    E = _etat_des_travaux()
    depot = _depot(ctx)
    branche, codes, apres = lire_l_argument_github(argument)
    E.git(depot, "fetch", "-q", "origin")
    par_pointe, _ = E.resultats_github(depot)
    faits = E.faits_d_une_branche(depot, branche, par_pointe, [])
    seuil = apres.timestamp() if apres else None
    res = {c: r for c, r in faits["resultats"].items() if seuil is None or r["heure"] >= seuil}
    manque = [c for c in codes if c not in res]
    depuis = f" (après le {apres:%d-%m-%Y %Hh%M})" if apres else ""
    rouges = {c: res[c]["sortie"] for c in codes if c in res and res[c]["sortie"] != 0}
    if manque and rouges and apres is not None:   # un rouge sur ce code, après l'envoi, ne redeviendra pas vert
        return {"signature": json.dumps({c: [res[c]["passage"], res[c]["sortie"]] for c in rouges}, sort_keys=True),
                "verdict": "NON LIVRÉ", "fini": True,
                "detail": f"{branche} {faits['pointe'][:9]} : ROUGE{depuis} {rouges} — encore sans résultat : {', '.join(manque)}"}
    if manque:
        return {"signature": "incomplet", "verdict": "", "fini": False,
                "detail": f"{branche} {faits['pointe'][:9]} : résultats manquants{depuis} pour {', '.join(manque)}"}
    vus = {c: res[c]["sortie"] for c in codes}
    return {"signature": json.dumps({c: [res[c]["passage"], res[c]["sortie"]] for c in codes}, sort_keys=True),
            "verdict": "LIVRÉ" if all(s == 0 for s in vus.values()) else "NON LIVRÉ", "fini": apres is not None,
            "detail": f"{branche} {faits['pointe'][:9]} (résultats du même code{depuis}) : codes de sortie {vus}"}


# Qui fait le geste quand une étape n'a pas d'action automatisable : l'exécutant d'une étape (colonne executant de
# etapes.csv) n'est pas toujours celui qui la LANCE. Défaut 4 du lot ACTIONS (02-12-2026 15h43) : M1 s'écrivait
# « À LANCER PAR GitHub », alors que GitHub ne lance rien de lui-même : c'est le Chat qui envoie (A-1130).
QUI_LANCE = {"GitHub": "le Chat (programmes/ENVOYER_LES_EPREUVES_SUR_GITHUB.py ou TRANSPORTER_LA_MOULINETTE.py)",
             "Cowork": "le Chat ou Jean-Luc (« check » Cowork, note echanges/A_RELIRE.md poussée avant)",
             "agent": "le Chat (lancer un agent)"}


LANCEURS = {"github": lancer_github, "cowork": lancer_cowork, "suivre_github": suivre_github}
DETECTEURS = {"relu": detecter_relu, "github": detecter_github}
