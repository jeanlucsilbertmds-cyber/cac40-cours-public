#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ENCHAINER_LES_STRATEGIES.py — LE SÉQUENCEUR. Mer 23-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE. Ce programme fait avancer, à chaque appel, la première stratégie non finie d'une FILE écrite au dépôt :
la vérifier, l'envoyer sur GitHub, attendre ses morceaux, les faire rassembler, juger et ranger au carnet des tests, puis
passer à la suivante. Il sert à ce que l'enchaînement ne repose plus sur la mémoire du Chat (A-1494 ; question de
Jean-Luc du 23-12-2026 à 18h19 : « Comment tu sais que tu vas pas oublier […] ? »).
Il ne joue, ne juge et ne range rien lui-même : il lance programmes/LANCER_UNE_STRATEGIE.py (R-708). Quatre étapes, toujours
dans le même ordre : AUTORISER, ENVOYER, ATTENDRE, JUGER ; une stratégie à la fois, dans l'ordre de la file.

OÙ VIT L'ÉTAT : sur la branche « sequenceur » du dépôt privé, en ajout seul. FILE.csv : les demandes. JOURNAL.csv : ce qui
est arrivé. La DERNIÈRE ligne d'une demande au journal dit tout de sa situation (`situation`). Rien d'utile ne vit sur la
machine, neuve à chaque appel.

AU MOINDRE DOUTE, LA FILE S'ARRÊTE. Avant chaque étape, une ligne COMMENCÉE ; après, une ligne avec le résultat. Une étape
commencée et jamais finie (appel coupé), ou finie sur un résultat INCONNU, arrête la file. Rien n'est refait tout seul :
Jean-Luc ou le Chat relance l'étape une fois, ou abandonne la demande. Attendre des morceaux qui tournent n'est pas un échec.

USAGE
    python3 -B programmes/ENCHAINER_LES_STRATEGIES.py <clone privé> [--travail=<dossier hors dépôt>]     un passage
    … --etat                    lire où on en est, sans rien déclencher ni rien écrire
    … --ajouter="<stratégie>|<essai>[|<accordé par>|<action>[|<famille accordée par>|<action>[|<commentaire>]]]"
          accordé par : exactement « Jean-Luc le JJ-MM-AAAA » ; action : le numéro du BACKLOG où l'accord est écrit
    … --relancer=<demande> --raison="…"      file arrêtée : le passage suivant refait l'étape arrêtée, UNE fois
    … --abandonner=<demande> --raison="…"    la file passe à la suivante ; l'accord reste valable, même si un résultat est
          déjà rangé au carnet : l'état le dit alors, le lire avant d'abandonner.
          Pour prendre un code corrigé : abandonner, puis --ajouter une nouvelle demande
    … --tranchee=<demande>      le refus ou le verdict est vu, ou Jean-Luc a répondu sur l'examen final : ne plus le redire

① RÔLE — Voir le sens en tête.
② CONTEXTE D'APPEL — Une tâche planifiée, toutes les heures ; ou à la main. Le radar du soir (programmes/audit_ecosysteme.py)
  appelle `pour_le_radar`. Éprouvé par tests/EPREUVES_DU_SEQUENCEUR_Mer_23-12-2026.py.
③ ENTRÉE — un clone ENTIER du dépôt privé, avec le droit de pousser ; ses réglages, donnees/REGLAGES_DU_SEQUENCEUR.csv.
④ CONDITIONS D'ENTRÉE — `controler_la_machine` ; la branche « sequenceur » créée par un premier --ajouter.
⑤ SORTIE — UNE valeur, le code : 0 la file a avancé ou attend GitHub · 2 la machine ou le dépôt ne permettent pas de
  conclure (R-734) · 3 RIEN N'A TOURNÉ : file finie, ou autre appel en cours · 4 quelque chose à dire : file arrêtée,
  question sur l'examen final, refus du verrou, attente trop longue. L'état (`etat_lisible`) est imprimé avant de travailler,
  et à la fin. Aux codes 2 et 4, la DERNIÈRE ligne est « À ENVOYER : … » : la même tant que la situation ne change pas.
⑥ TRAITEMENT — `passer`.
⑦ UNITÉ — minutes ; heure de Paris.
⑧ POURQUOI CETTE FORME — un choix par ligne ; l'histoire, ce qui a été écarté et quand rouvrir : BACKLOG, A-1494.
  Aucune relance automatique : trois relectures neuves ont chacune trouvé un défaut bloquant dans « que faire quand ça rate » ;
  condition d'arrêt du superviseur (R-759, 23-12-2026 à 22h22). Le dernier : un appel coupé net recommençait sans fin.
  L'état au dépôt : la machine du Chat a redémarré le 23-12-2026 vers 18h05 pendant qu'il enchaînait à la main.
  La version figée au départ : main avance plusieurs fois par jour, et le lanceur rejouerait alors les 63 morceaux.
  Quatre étapes en boucle, sans outil de planning : décision de Jean-Luc, 23-12-2026 à 21h03, « 1 » (« suite simple, avec
  l'état lisible ») ; rien à croiser, et deux suivis se contrediraient.
  Un seul appel à la fois : le 20-12-2026, 63 morceaux ont été envoyés deux fois (A-1583).
  L'accord, une date et un numéro d'action : une phrase libre laissait passer « REFUSÉ par Jean-Luc le 45-13-2026 ».
  NOUVELLE ou REJEU constaté, jamais déclaré : une grille ou un signal changés sous le même essai passaient pour un rejeu.
  La fiche complète exigée : sans elle, « aucune retenue » n'apprend rien à Jean-Luc (A-787).
  Aucune cause devinée : le lanceur rend 1 pour une panne comme pour un refus, et un lanceur tué rend -9.
  L'examen final jamais ouvert (R-505) : `--depot=` n'est jamais passé.
⑨ CE QUI CLOCHE — ① Une panne passagère arrête la file jusqu'à ce que quelqu'un réponde : c'est le prix. ② Un appel coupé se
  voit au premier appel qui suit la fin de sa réservation (bail_min). ③ Coupé entre le rangement au carnet et l'écriture du
  journal, un jugement RELANCÉ est refait : le carnet porte deux lignes, la seconde avec la raison de la relance. ④ Une étape
  relancée passe cette raison au lanceur : son refus « déjà jouée » ne protège plus, cette fois-là. ⑤ La place GitHub se
  choisit dans le relais public (A-1616), pas ici. ⑥ La fin prévue est la médiane des attentes déjà finies au journal, vues à
  l'heure près de l'appel qui les constate. ⑦ « A changé sur main » (`version_du_code`) ne regarde que les fichiers du calcul
  de départ, textes explicatifs compris. ⑧ Le verrou vérifie qu'un accord daté renvoie à une action qui existe, pas que
  Jean-Luc l'a prononcé, ni pour quelle stratégie. ⑨ Le lanceur n'a pas de borne de durée ici : les siennes valent ; s'il
  meurt avec le séquenceur, un programme que LUI a lancé peut finir son calcul, sans que rien ne l'enchaîne. ⑩ Une NOUVELLE
  rangée au carnet sans verdict, puis abandonnée, devient un rejeu : il lui faut un accord. ⑪ Des résultats effacés de GitHub
  entre ATTENDRE et JUGER seraient renvoyés par le lanceur ; l'étape finit alors INCONNU.
⑩ EFFET — Pousse la branche « sequenceur » ; ceux du lanceur ; écrit puis efface <travail>/<demande>.
⑪ TERMINAISON — Un appel finit quand la file attend GitHub, est finie, ou s'arrête. SIGTERM : le lanceur est tué, puis le
  programme sort. [sort: oui — code]
"""
import argparse
import csv
import ctypes
import datetime
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import uuid

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import LANCER_UNE_STRATEGIE as L  # noqa: E402  la validation des réglages, les noms de la branche de jeu (R-708)
import TENIR_LE_CARNET_DES_RESULTATS as K  # noqa: E402  git borné et masqué, tables, index du carnet (R-708)

REGLAGES = os.path.join(os.path.dirname(ICI), "donnees", "REGLAGES_DU_SEQUENCEUR.csv")
BRANCHE = "sequenceur"
REF, SUIVI = "refs/heads/" + BRANCHE, "refs/remotes/origin/" + BRANCHE
MAIN = "refs/remotes/origin/main"
TABLES = {"FILE.csv": ["demande", "strategie", "essai", "accorde_par", "action", "famille_accordee_par", "famille_action",
                       "commentaire"],
          "JOURNAL.csv": ["heure", "demande", "etape", "etat", "detail"]}
ETAPES = {"AUTORISER": "vérification", "ENVOYER": "envoi sur GitHub", "ATTENDRE": "calcul sur GitHub", "JUGER": "jugement"}
EN_FILE, COMMENCEE, ATTEND, RELANCEE = "EN FILE", "COMMENCÉE", "EN ATTENTE", "RELANCÉE"   # ce que le journal dit d'une étape
FAIT, INCONNU, REFUS, ABANDON, TRANCHE = "LIVRÉ", "INCONNU", "REFUSÉE", "ABANDONNÉE", "TRANCHÉ"
A_FAIRE, TENUE, ARRETEE, CLOSE = "à faire", "tenue par un appel", "arrêtée", "close"   # ce qu'on en conclut (`situation`)
ARRIVE, CALCULE, ABSENT = "arrivé", "en calcul", "absent"   # le tableau de résultats de la première (`tableau_de_la_premiere`)
RENOUVELER_S = 300   # secondes entre deux prolongations de la réservation (bail_min aux réglages)
PAS_S = 2   # secondes entre deux lectures de l'état du lanceur
SILENCE_DU_DEPART = 15   # minutes après l'envoi : GitHub n'a peut-être pas encore créé le passage (⑨ de T.passages_vivants)
NOM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


class PasLaMain(BaseException):
    """L'étape n'est pas, ou plus, à cet appel : il s'arrête sans rien écrire. ①–⑪ : levée par `noter` ; BaseException, pour
    qu'aucune étape ne la prenne pour son échec. [sort: non]"""


def maintenant():
    """L'heure de Paris.

    ① RÔLE — La seule horloge du programme
    ② CONTEXTE D'APPEL — Toute heure écrite ou comparée
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un moment daté
      [rend: 1]
    ⑥ TRAITEMENT — L'horloge du système, à Paris
    ⑦ UNITÉ — Heure de Paris
    ⑧ POURQUOI — Les épreuves la remplacent
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    return datetime.datetime.now(K.PARIS)


def depuis(texte):
    """Les minutes écoulées depuis une heure du journal.

    ① RÔLE — Mesurer un âge
    ② CONTEXTE D'APPEL — `situation`, `alerte_de`, `attendre`, `etat_lisible`
    ③ ENTRÉE — `texte` : une heure écrite au journal, avec son fuseau
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur, négative si l'heure est à venir
      [rend: 1]
    ⑥ TRAITEMENT — L'heure d'à présent moins celle-ci
    ⑦ UNITÉ — Minutes
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève ValueError si l'heure est illisible
      [sort: non]
    """
    return (maintenant() - datetime.datetime.fromisoformat(texte)).total_seconds() / 60


def heure_dite(moment):
    """Une heure lisible : « 23h02 », ou « 24-12 à 01h10 » si ce n'est pas aujourd'hui.

    ① RÔLE — Dire une heure sur un téléphone
    ② CONTEXTE D'APPEL — `etat_lisible`, pour la fin prévue
    ③ ENTRÉE — `moment` : un moment daté
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « 23h02 », ou « 24-12 à 01h10 » un autre jour
      [rend: 1]
    ⑥ TRAITEMENT — Comparer la date à celle du jour
    ⑦ UNITÉ — Heure de Paris
    ⑧ POURQUOI — Relecteur 3, p2 : pas de date après minuit
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    return moment.strftime("%Hh%M" if moment.date() == maintenant().date() else "%d-%m à %Hh%M")


def insister(faire, *args):
    """Refait une lecture ratée avant de conclure.

    ① RÔLE — Qu'un seul raté du réseau ne tue rien
    ② CONTEXTE D'APPEL — Toute lecture de GitHub ou du dépôt distant
    ③ ENTRÉE — `faire` : une fonction qui ne fait que LIRE ; `args` : ses arguments
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la sienne
      [rend: 1]
    ⑥ TRAITEMENT — Trois essais, un peu plus espacés à chaque fois ; le dernier échec remonte
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecture du 23-12-2026 : une lecture ratée tuait un jugement de plusieurs minutes
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux de `faire`
    ⑪ TERMINAISON — Trois fois celle de `faire`
      [sort: non]
    """
    for essai in range(3):
        try:
            return faire(*args)
        except Exception:  # noqa: BLE001 — quelle qu'elle soit, la troisième remonte
            if essai == 2:
                raise
            time.sleep(K.ATTENTE_ENTRE_POUSSEES * (essai + 1))


def lire_la_branche(depot):
    """Rend (sommet, file, journal) lus au dépôt distant.

    ① RÔLE — L'état réel, le même pour toute machine
    ② CONTEXTE D'APPEL — `ecrire`, `passer`, `etat_lisible`, `pour_le_radar`
    ③ ENTRÉE — `depot` : le clone privé
    ④ CONDITIONS D'ENTRÉE — origin répond
    ⑤ SORTIE — TROIS valeurs ; branche absente : « », [], []
      [rend: 1 ou 3]
    ⑥ TRAITEMENT — ls-remote, fetch SANS forçage (une branche réécrite fait échouer), git show
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : dépôt injoignable → V.Impossible, jamais « file vide »
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Met à jour la référence suivie
    ⑪ TERMINAISON — Bornée par K.DELAI_DU_RESEAU ; rend ou lève
      [sort: non]
    """
    def lue():
        """Rapporte la branche ; rend 0, ou 2 si elle n'existe pas ; lève sinon.

        ① RÔLE — Rapporter la branche, ou constater son absence
        ② CONTEXTE D'APPEL — `insister`, dans `lire_la_branche`
        ③ ENTRÉE — —
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : 0, ou 2 si elle n'existe pas
          [rend: 1]
        ⑥ TRAITEMENT — ls-remote, puis fetch
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Absente et injoignable ne se confondent pas
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Met à jour la référence suivie
        ⑪ TERMINAISON — Rend, ou lève V.Impossible
          [sort: non]
        """
        code, _s, err = K.REGISTRE.lancer_git(depot, ["ls-remote", "--exit-code", "origin", REF], delai=K.DELAI_DU_RESEAU)
        if code not in (0, 2):
            raise L.V.Impossible("branche %s illisible (code %d) : %s" % (BRANCHE, code, K.masquer(err.strip())[:200]))
        if code == 0:
            K.git(depot, "fetch", "--quiet", "--no-tags", "origin", "%s:%s" % (REF, SUIVI), delai=K.DELAI_DU_RESEAU)
        return code
    if insister(lue) == 2:
        return "", [], []
    haut = K.git(depot, "rev-parse", SUIVI).decode().strip()
    return (haut,) + tuple(K.lire_table(K.git(depot, "show", "%s:%s" % (haut, n)), c, n) for n, c in TABLES.items())


def lire_les_reglages():
    """Rend {clé : valeur} des réglages.

    ① RÔLE — Les seuils vivent dans un fichier, pas dans le code
    ② CONTEXTE D'APPEL — `passer`, `tenir`, `alerte_de`, `etat_lisible`
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — REGLAGES existe, avec son en-tête exact
    ⑤ SORTIE — UNE valeur : {clé : valeur}, en texte
      [rend: 1]
    ⑥ TRAITEMENT — K.lire_table
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Changer un seuil sans toucher au programme
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève si le fichier manque ou est mal formé
      [sort: non]
    """
    with open(REGLAGES, "rb") as fh:
        return {l["cle"]: l["valeur"] for l in K.lire_table(fh.read(), ["cle", "valeur", "statut", "source"], REGLAGES)}


def ecrire(depot, composer):
    """Ajoute des lignes à la file et au journal, d'une poussée sans forçage.

    ① RÔLE — La SEULE écriture de l'état
    ② CONTEXTE D'APPEL — `noter`, `geste`
    ③ ENTRÉE — `depot` ; `composer` : reçoit (file, journal), rend (lignes de file, lignes de journal) ; rappelée sur
      l'état RELU à chaque essai ; elle peut lever pour renoncer
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : les lignes écrites
      [rend: 1]
    ⑥ TRAITEMENT — Lire, composer, un commit, pousser ; refusé → recommencer, cinq fois ; une poussée coupée mais arrivée
      est reconnue à ses lignes (chacune porte l'heure et l'appel)
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux appels ne peuvent pas commencer une étape ensemble : la seconde poussée est refusée, et la relecture
      la fait renoncer
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Pousse la branche
    ⑪ TERMINAISON — Rend, ou lève V.Impossible
      [sort: non]
    """
    voulues = None
    for essai in range(5):
        time.sleep(K.ATTENTE_ENTRE_POUSSEES * essai)
        haut, file, journal = lire_la_branche(depot)
        if voulues and all(l in file + journal for l in voulues):
            return voulues
        f, j = composer(file, journal)
        voulues = f + j
        arbre = ""
        for (nom, champs), lignes in zip(TABLES.items(), (file + f, journal + j)):
            objet = K.git(depot, "hash-object", "-w", "--stdin", entree=K.ecrire_table(lignes, champs)).decode().strip()
            arbre += "100644 blob %s\t%s\n" % (objet, nom)
        commit = K.git(depot, "-c", "user.name=séquenceur", "-c", "user.email=sequenceur@simulation", "commit-tree",
                       K.git(depot, "mktree", entree=arbre.encode()).decode().strip(), *(["-p", haut] if haut else []), "-m",
                       "Séquenceur : " + " · ".join("%s %s %s" % (l["demande"], l.get("etape", "ajoutée"), l.get("etat", ""))
                                                    for l in voulues)).decode().strip()
        code, _s, err = K.REGISTRE.lancer_git(depot, ["push", "--quiet", "origin", "%s:%s" % (commit, REF)],
                                              delai=K.DELAI_DU_RESEAU)
        if code == 0:
            return voulues
    raise L.V.Impossible("branche %s : poussée refusée cinq fois : %s" % (BRANCHE, K.masquer(err.strip())[:200]))


def ligne(demande, etape, etat, detail):
    """Rend une ligne du journal.

    ① RÔLE — Une seule forme pour le journal
    ② CONTEXTE D'APPEL — `noter`, `geste`
    ③ ENTRÉE — `demande`, `etape`, `etat` ; `detail` : un dictionnaire
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la ligne, un dictionnaire
      [rend: 1]
    ⑥ TRAITEMENT — L'heure d'à présent ; `detail` en JSON, clés triées
    ⑦ UNITÉ — Heure de Paris
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    return {"heure": maintenant().isoformat(timespec="seconds"), "demande": demande, "etape": etape, "etat": etat,
            "detail": json.dumps(detail, ensure_ascii=False, sort_keys=True)}


def noter(depot, demande, etape, etat, detail, appel=None):
    """Écrit une ligne au journal, si l'étape est encore à cet appel ; sinon PasLaMain.

    ① RÔLE — Un seul appel agit, et n'écrit que ce qui lui revient
    ② CONTEXTE D'APPEL — `tenir`, `faire_l_etape`
    ③ ENTRÉE — `depot`, `demande`, `etape`, `etat` ; `detail` : un dictionnaire ; `appel` : l'identifiant de l'appel qui a commencé l'étape, ou None pour la
      commencer
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — Sur le journal RELU : pour commencer, l'étape doit être encore à faire (ni prise par un autre, ni
      abandonnée entre-temps) ; ensuite, la dernière ligne de la demande doit être la COMMENCÉE de cet appel
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur 3, M4 : une stratégie abandonnée pendant la prise repartait
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Pousse
    ⑪ TERMINAISON — Rend ou lève
      [sort: non]
    """
    def composer(_file, journal):
        """Compose la ligne, ou renonce.

        ① RÔLE — Composer la ligne, ou renoncer
        ② CONTEXTE D'APPEL — `ecrire`, à chaque essai
        ③ ENTRÉE — `_file`, `journal` relus
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — DEUX valeurs : aucune ligne de file ; la ligne du journal
          [rend: 2]
        ⑥ TRAITEMENT — La condition du ⑥ de `noter`
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend, ou lève PasLaMain
          [sort: non]
        """
        lignes = siennes(demande, journal)
        if not (lignes[-1]["etat"] == COMMENCEE and json.loads(lignes[-1]["detail"])["appel"] == appel if appel
                else situation(lignes) == (A_FAIRE, etape)):
            raise PasLaMain
        return [], [ligne(demande, etape, etat, detail)]
    ecrire(depot, composer)


def tenir(p, debut=False):
    """Écrit COMMENCÉE, qui réserve l'étape à cet appel, ou prolonge la réservation.

    ① RÔLE — Qu'une coupure se voie, et que deux appels ne fassent pas la même chose
    ② CONTEXTE D'APPEL — `faire_l_etape` (au début), `lancer_la_commande` (toutes les RENOUVELER_S)
    ③ ENTRÉE — `p` ; `debut`
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — La ligne porte l'appel, l'heure du début et l'heure jusqu'à laquelle elle vaut
    ⑦ UNITÉ — Minutes
    ⑧ POURQUOI — Sans cette heure, l'appel suivant ne distinguerait pas un jugement long d'un appel coupé
    ⑨ CE QUI CLOCHE — ⑨ ② de l'en-tête
    ⑩ EFFET — Pousse
    ⑪ TERMINAISON — Rend ou lève
      [sort: non]
    """
    fin = maintenant() + datetime.timedelta(minutes=float(lire_les_reglages()["bail_min"]))
    noter(p["depot"], p["demande"], p["etape"], COMMENCEE, {"appel": p["appel"], "depuis": p["depuis"],
          "jusqu_a": fin.isoformat(timespec="seconds")}, None if debut else p["appel"])


def siennes(demande, journal):
    """Rend les lignes d'une demande, sans « TRANCHÉ ».

    ① RÔLE — Isoler l'histoire d'une demande
    ② CONTEXTE D'APPEL — Tout ce qui appelle `situation`
    ③ ENTRÉE — `demande` ; `journal`
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : ses lignes, dans l'ordre ; vide si elle est inconnue
      [rend: 1]
    ⑥ TRAITEMENT — Écarter les autres demandes, et « TRANCHÉ »
    ⑦ UNITÉ — —
    ⑧ POURQUOI — « TRANCHÉ » dit qu'on a lu, pas où en est l'étape
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    return [l for l in journal if l["demande"] == demande and l["etat"] != TRANCHE]


def situation(lignes):
    """Dit où en est une demande, et sur quelle étape.

    ① RÔLE — LA définition de « arrêtée », une fois
    ② CONTEXTE D'APPEL — Tout ce qui lit la file
    ③ ENTRÉE — `lignes` : celles de la demande, au moins une
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : A_FAIRE, TENUE, ARRETEE ou CLOSE ; l'étape
      [rend: 2]
    ⑥ TRAITEMENT — La dernière ligne seule : COMMENCÉE qui vaut encore → tenue ; livrée → l'étape suivante est à faire
      (JUGER livré : close) ; refusée ou abandonnée → close ; mise en file, en attente de GitHub, relancée → à faire ; TOUT
      LE RESTE → arrêtée
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Ce qu'on ne reconnaît pas arrête, jamais l'inverse
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    etape, etat, noms = lignes[-1]["etape"], lignes[-1]["etat"], list(ETAPES)
    if etat == COMMENCEE and depuis(json.loads(lignes[-1]["detail"])["jusqu_a"]) < 0:
        return TENUE, etape
    if etat in (REFUS, ABANDON) or (etape, etat) == ("JUGER", FAIT):
        return CLOSE, etape
    if etat == FAIT:
        return A_FAIRE, noms[noms.index(etape) + 1]
    return (A_FAIRE if etat in (EN_FILE, ATTEND, RELANCEE) else ARRETEE), etape


def premiere(file, journal):
    """Rend la première demande non close, ou None.

    ① RÔLE — Une stratégie à la fois, dans l'ordre de la file
    ② CONTEXTE D'APPEL — `passer`, `alerte_de`, `etat_lisible`, `pour_le_radar`
    ③ ENTRÉE — `file`, `journal`
    ④ CONDITIONS D'ENTRÉE — Chaque demande a sa ligne EN FILE au journal
    ⑤ SORTIE — UNE valeur : la première demande non close, ou None
      [rend: 1]
    ⑥ TRAITEMENT — `situation` de chacune, dans l'ordre ; si elle est arrêtée parce qu'elle attend la première, et que la
      première a été mise en file derrière, c'est la première
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur du 24-12-2026, S-3 : remise en file derrière celle qui l'attend, elle ne serait jamais repartie
    ⑨ CE QUI CLOCHE — Une ligne ajoutée à la main dans FILE.csv, sans sa ligne au journal, fait lever : l'appel ne conclut
      pas (code 2)
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève IndexError
      [sort: non]
    """
    ouvertes = [x for x in file if situation(siennes(x["demande"], journal))[0] != CLOSE]
    if ouvertes and situation(siennes(ouvertes[0]["demande"], journal))[0] == ARRETEE:
        attendue = json.loads(siennes(ouvertes[0]["demande"], journal)[-1]["detail"]).get("attend")
        return next((x for x in ouvertes if x["strategie"] == attendue), ouvertes[0])
    return ouvertes[0] if ouvertes else None


def alerte_de(file, journal):
    """Dit que la file est arrêtée, ou que plus personne ne l'appelle ; « » sinon.

    ① RÔLE — LA phrase d'alerte, la même au téléphone et au radar
    ② CONTEXTE D'APPEL — `etat_lisible`, `pour_le_radar`
    ③ ENTRÉE — `file`, `journal`
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur
      [rend: 1]
    ⑥ TRAITEMENT — La première demande non close : arrêtée → l'étape, l'heure et ce qui s'est passé ; sinon, dernière ligne
      du journal plus vieille que silence_max_min → aucun passage
    ⑦ UNITÉ — Minutes, heures
    ⑧ POURQUOI — Relecteur 3, M6 : si la tâche planifiée cessait de tourner, rien ne le disait
    ⑨ CE QUI CLOCHE — Un geste à la main écrit aussi au journal : il retarde cette alerte d'autant
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    d = premiere(file, journal)
    if not d:
        return ""
    (statut, etape), l, nom = situation(siennes(d["demande"], journal)), siennes(d["demande"], journal)[-1], nom_de(d)
    if statut == ARRETEE and "attend" in json.loads(l["detail"]):
        return "FILE ARRÊTÉE. %s %s." % (nom, json.loads(l["detail"])["message"])
    if statut == ARRETEE:
        return "FILE ARRÊTÉE le %s : %s, %s. Ce qui s'est passé : %s." % (
            datetime.datetime.fromisoformat(l["heure"]).strftime("%d-%m à %Hh%M"), nom, ETAPES[etape],
            "l'appel qui y travaillait a été coupé, sans dire s'il avait fini" if l["etat"] == COMMENCEE
            else json.loads(l["detail"]).get("message", l["etat"]))
    muet = depuis(journal[-1]["heure"])
    return "LE SÉQUENCEUR NE PASSE PLUS : rien depuis %.1f h, et %s attend." % (muet / 60, nom) if muet > float(
        lire_les_reglages()["silence_max_min"]) else ""


def pour_le_radar(depot):
    """Rend l'alerte du soir, ou « », et ce que dit le ✅.

    ① RÔLE — Qu'un arrêt se voie même si personne ne lit la sortie du séquenceur
    ② CONTEXTE D'APPEL — `_maillon_du_sequenceur` de programmes/audit_ecosysteme.py
    ③ ENTRÉE — `depot` : la racine auditée, un clone
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : `alerte_de` ; une phrase
      [rend: 2]
    ⑥ TRAITEMENT — Lit la branche ; absente → aucune file
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `alerte_de`
    ⑨ CE QUI CLOCHE — Une branche effacée ressemble à une file jamais ouverte : la phrase du ✅ le dit
    ⑩ EFFET — Met à jour la référence suivie
    ⑪ TERMINAISON — Rend, ou lève V.Impossible
      [sort: non]
    """
    haut, file, journal = lire_la_branche(depot)
    d = premiere(file, journal)
    return alerte_de(file, journal), "la file n'est pas arrêtée ; en cours : %s" % (nom_de(d) if d else "rien") if haut else \
        "aucune file (la branche « %s » n'existe pas : jamais ouverte, ou effacée)" % BRANCHE


def nom_de(d):
    """La stratégie et l'essai d'une demande.

    ① RÔLE — Nommer une demande comme Jean-Luc la nomme
    ② CONTEXTE D'APPEL — Les phrases de l'état, `geste`
    ③ ENTRÉE — `d` : une ligne de FILE.csv
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « IND-003-RETEST E01 »
      [rend: 1]
    ⑥ TRAITEMENT — Les deux champs, une espace
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    return "%s %s" % (d["strategie"], d["essai"])


def rapporter_main(depot):
    """Rapporte la version officielle du dépôt distant.

    ① RÔLE — Travailler sur la version officielle du moment
    ② CONTEXTE D'APPEL — `controler_la_machine`, `main` (--etat)
    ③ ENTRÉE — `depot`
    ④ CONDITIONS D'ENTRÉE — origin répond
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — git fetch, insisté
    ⑦ UNITÉ — —
    ⑧ POURQUOI — `version_du_code` compare à cette référence
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Met à jour la référence suivie
    ⑪ TERMINAISON — Rend, ou lève après trois essais ; bornée par L.DELAI_GIT
      [sort: non]
    """
    insister(lambda: K.git(depot, "fetch", "--quiet", "--no-tags", "origin", "+refs/heads/main:" + MAIN, delai=L.DELAI_GIT))


def controler_la_machine(depot, travail, reglages):
    """Lève si cette machine ne peut pas travailler.

    ① RÔLE — LA MACHINE N'EST PAS LA STRATÉGIE : une panne d'ici ne s'écrit contre aucune
    ② CONTEXTE D'APPEL — `passer`, UNE fois, avant tout
    ③ ENTRÉE — `depot`, `travail` : les dossiers ; `reglages`
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — Clone entier ; place libre ; gh autorisé et circuits lisibles (T.passages_vivants) ; le dépôt répond
    ⑦ UNITÉ — Go
    ⑧ POURQUOI — Relecture du 23-12-2026 : un clone superficiel arrêtait toute la file
    ⑨ CE QUI CLOCHE — Le droit de pousser ne se voit qu'à la première COMMENCÉE
    ⑩ EFFET — Lit GitHub
    ⑪ TERMINAISON — Lève V.Impossible, ReleveImpossible ou OSError
      [sort: non]
    """
    if K.git(depot, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise L.V.Impossible("clone superficiel : lancer « git fetch --unshallow » dans %s" % depot)
    os.makedirs(travail, exist_ok=True)
    if shutil.disk_usage(travail).free < float(reglages["place_libre_go"]) * 1e9:
        raise L.V.Impossible("moins de %s Go libres dans %s" % (reglages["place_libre_go"], travail))
    rapporter_main(depot)
    insister(L.T.passages_vivants, depot, [BRANCHE])


# ——— Les étapes : chacune reçoit `p` (la demande, ce que les étapes faites ont écrit) et rend son état et son détail ———

def accord(par, action, backlog):
    """Contrôle un accord ; rend (son texte, le motif de refus).

    ① RÔLE — Un accord est un renvoi vérifié, pas une phrase
    ② CONTEXTE D'APPEL — `autoriser`, pour le rejeu et pour la famille
    ③ ENTRÉE — `par` : « Jean-Luc le JJ-MM-AAAA » ; `action` : « A-1624 » ; `backlog` : le texte de main au départ
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs ; vides si rien n'est donné
      [rend: 2]
    ⑥ TRAITEMENT — La forme (DECLINER.VALIDATION, R-708), une date qui existe et n'est pas future, une ligne du BACKLOG à ce
      numéro
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecture du 23-12-2026 : « REFUSÉ par Jean-Luc le 45-13-2026 » passait
    ⑨ CE QUI CLOCHE — ⑨ ⑧ de l'en-tête
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main
      [sort: non]
    """
    if not par and not action:
        return "", ""
    try:
        jour = datetime.datetime.strptime(par, "Jean-Luc le %d-%m-%Y").date()
    except ValueError:
        jour = None
    if not jour or jour > maintenant().date() or not L.DECLINER.VALIDATION.fullmatch(par):
        return "", "« %s » n'est pas « Jean-Luc le JJ-MM-AAAA » à une date réelle et passée" % par
    if not re.fullmatch(r"A-\d+", action) or "\n| %s |" % action not in "\n" + backlog:
        return "", "« %s » n'est pas une action du BACKLOG de main" % action
    return "%s, %s" % (par, action), ""


def autoriser(p):
    """LE VERROU : dit si la stratégie peut partir, et fixe tout ce que la suite lira.

    ① RÔLE — Refuser ce que Jean-Luc n'a pas validé
    ② CONTEXTE D'APPEL — `faire_l_etape`
    ③ ENTRÉE — `p`
    ④ CONDITIONS D'ENTRÉE — Main rapporté par `controler_la_machine`
    ⑤ SORTIE — DEUX valeurs : l'état ; le détail (strategie, essai, accord, famille, base, nature), ou les motifs du refus
      [rend: 2]
    ⑥ TRAITEMENT — Sur main : la fiche est au registre ; l'idée d'une stratégie nouvelle a sa fiche complète
      (TENIR_LES_FICHES_DES_IDEES.motif_sans_fiche, 26-12-2026) ; ses réglages sont les siens et validés par Jean-Luc
      (L.reglages_non_valides) ; son signal a passé l'épreuve « ne voit pas l'avenir » (L.arrivee_non_prouvee, 01-01-2027) ;
      sa famille n'a pas été jouée sur 2000-2023 (V.famille_deja_jouee, celle du lanceur), ou un accord de famille est donné
      ; les accords donnés sont bons et n'ont pas servi : un accord sert quand la demande qui l'a présenté est JUGÉE ; sinon
      il reste entier. REJEU : un lancement rangé au carnet avait la même fiche, les mêmes réglages et le même code de
      signal ; il exige un accord. Sinon NOUVELLE. LA PREMIÈRE, nommée au réglage « premiere_strategie », passe
      toujours ; toute autre attend son tableau de résultats (`tableau_de_la_premiere`). Sinon INCONNU, et non un refus : la file
      s'arrête et garde les suivantes
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1494, A-787 ; la nature se constate, elle ne se déclare pas ; une grille ou un signal changés sous le
      même essai font une stratégie nouvelle ; A-1653, Jean-Luc le 24-12-2026 à 16h39 : l'essai de la fiche vaut autant avec
      une stratégie nouvelle ; relecteur 3, M3 et M5 : un accord était consommé sans verdict, et une famille
      oubliée arrêtait la file au lieu d'un refus
    ⑨ CE QUI CLOCHE — La file ne voit la première que par son nom : un nom changé au réglage vaut décision, sans être vérifié
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    depot, sid, essai = p["depot"], p["strategie"], p["essai"]
    base = K.git(depot, "rev-parse", MAIN).decode().strip()

    def au_commit(commit, chemin):
        """Rend le texte d'un fichier à un commit, « » s'il n'y est pas.

        ① RÔLE — Lire un fichier à une version passée
        ② CONTEXTE D'APPEL — `definition`, `autoriser`
        ③ ENTRÉE — `commit`, `chemin`
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — UNE valeur : le texte, « » s'il n'y est pas
          [rend: 1]
        ⑥ TRAITEMENT — git show
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — Une erreur de git se lit comme une absence
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main
          [sort: non]
        """
        code, sortie, _err = K.REGISTRE.lancer_git(depot, ["show", "%s:%s" % (commit, chemin)])
        return sortie.decode("utf-8-sig") if code == 0 else ""

    def definition(commit):
        """Rend ce qui fait la stratégie à un commit : (fiche au registre, tableau des réglages, {module de signal : empreinte de son code}).

        ① RÔLE — Dire ce qui fait la stratégie à une version
        ② CONTEXTE D'APPEL — `autoriser`, pour main et pour chaque lancement du carnet
        ③ ENTRÉE — `commit`
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — TROIS valeurs : sa fiche au registre, son tableau de réglages, {module de signal : empreinte de
          son code}
          [rend: 3]
        ⑥ TRAITEMENT — Le module de la fiche et ceux de signal qu'il nomme (L.code_du_signal)
        ⑦ UNITÉ — —
        ⑧ POURQUOI — A-1494, « nouvelle ou rejeu : cela se constate » : une grille ou un signal changés font une stratégie
          nouvelle
        ⑨ CE QUI CLOCHE — Un module d'un autre nom que MODULE_SIGNAL_… n'est pas suivi
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main
          [sort: non]
        """
        fiche = [l for l in csv.DictReader(io.StringIO(au_commit(commit, L.C.REGISTRE_DES_STRATEGIES))) if l["id"] == sid]
        import JUGE_DES_STRATEGIES as JS   # ici seulement : LA lecture du signal (R-708, SIGNAL_NOMME E7, 28-12-2026)
        modules = L.code_du_signal(lambda f: au_commit(commit, f), JS.declaration_du_signal(fiche[-1])[0]) if fiche else {}
        return fiche, au_commit(commit, L.TABLEAU_VALIDE % (sid, essai)), modules
    fiche, _reglages, _modules = ici = definition(base)
    motifs = [] if fiche else ["absente du registre des stratégies de main"]
    with tempfile.TemporaryDirectory(dir=p["travail"]) as copie:
        extraire(depot, base, copie, "programmes", L.C.REGISTRE_DES_STRATEGIES, os.path.dirname(L.TABLEAU_VALIDE))
        motifs += L.reglages_non_valides(os.path.join(copie, L.TABLEAU_VALIDE % (sid, essai)), sid, essai)
        deja = L.V.famille_deja_jouee(copie, sid) if fiche else []
        for chemin in (L.C.CATALOGUE_DES_IDEES, L.C.DOSSIER_DES_FICHES_DES_IDEES):   # git refuse un chemin absent
            if K.REGISTRE.lancer_git(depot, ["cat-file", "-e", "%s:%s" % (base, chemin)])[0] == 0:
                extraire(depot, base, copie, chemin)
        sans_fiche = L.FICHES.motif_sans_fiche(copie, sid) if fiche else ""
        motifs += [sans_fiche] if sans_fiche else []
    if deja and not p["famille_accordee_par"]:
        motifs.append("famille déjà jouée sur 2000-2023 (%s) : il faut un accord de famille" % " · ".join(deja))
    sans_preuve = insister(L.arrivee_non_prouvee, depot, base, sid, essai) if fiche else ""
    motifs += [sans_preuve] if sans_preuve else []
    backlog = au_commit(base, "BACKLOG_DECISIONS.md")
    accorde, refus = accord(p["accorde_par"], p["action"], backlog)
    famille, refus_2 = accord(p["famille_accordee_par"], p["famille_action"], backlog)
    motifs += [m for m in (refus, refus_2) if m]
    haut = insister(K.sommet, depot)
    index = [l for l in K.index_au_commit(depot, haut) if l["resultat"] != L.C.CARNET_ABANDONNE]
    du_meme = [l for l in index if (l["strategie"], l["essai"]) == (sid, essai)]
    journal = lire_la_branche(depot)[2]
    jugees = {l["demande"] for l in journal if (l["etape"], l["etat"]) == ("JUGER", FAIT)}
    for l in journal:
        d = json.loads(l["detail"]) if (l["etape"], l["etat"]) == ("AUTORISER", FAIT) and l["demande"] in jugees else {}
        servi = {d.get("accord"), d.get("famille")} & {accorde, famille} - {""}
        if servi and (d["strategie"], d["essai"]) == (sid, essai):
            motifs.append("l'accord « %s » a servi : %s est jugée" % (servi.pop(), l["demande"]))
    rejeu = any(definition(l["commit_du_code"]) == ici for l in du_meme)
    if rejeu and not accorde:
        motifs.append("déjà au carnet avec la même fiche, les mêmes réglages et le même signal : un rejeu exige un accord daté et "
                      "son action")
    if motifs:
        return REFUS, {"message": " · ".join(motifs)}
    elle = lire_les_reglages()["premiere_strategie"]
    if elle not in {l["id"] for l in csv.DictReader(io.StringIO(au_commit(base, L.C.REGISTRE_DES_STRATEGIES)))}:
        return INCONNU, {"message": "le réglage « premiere_strategie » nomme « %s », qui n'est pas une stratégie connue : le nom est à corriger" % elle}
    if sid != elle and tableau_de_la_premiere(depot, haut)[0] != ARRIVE:
        return INCONNU, {"attend": elle, "message": "attend les résultats de %s, jouée la première pour vérifier que le tableau de "
                         "résultats sort bien (réussite, nombre de jours)" % elle}
    return FAIT, {"strategie": sid, "essai": essai, "accord": accorde, "famille": famille, "base": base,
                  "nature": "REJEU" if rejeu else "NOUVELLE"}


def tableaux_de_fiche(depot, haut):
    """Rend les chemins des tableaux de fiche rangés au carnet.

    ① RÔLE — Dire une seule fois ce qu'est une fiche : un tableau FICHE_….csv dans le dossier d'un lancement
    ② CONTEXTE D'APPEL — `avec_fiche`, `tableau_de_la_premiere`
    ③ ENTRÉE — `depot` ; `haut` : le sommet du carnet
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : la liste des chemins « <lancement>/FICHE_….csv »
      [rend: 1]
    ⑥ TRAITEMENT — git ls-tree
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Constatée par ses fichiers : un mot dans le code y suffisait avant ; superviseur du 24-12-2026, D1 : une fiche
      déclarée impossible, un texte, passait pour une fiche complète
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    return [n for n in K.git(depot, "ls-tree", "-r", "--name-only", haut).decode().splitlines()
            if n.count("/") == 1 and n.split("/")[1].startswith(L.C.PREFIXE_DE_LA_FICHE) and n.endswith(".csv")]


def avec_fiche(depot, haut):
    """Rend les lancements du carnet qui ont leur fiche complète.

    ① RÔLE — Savoir quels lancements ont leur fiche complète
    ② CONTEXTE D'APPEL — `travailler`
    ③ ENTRÉE — `depot` ; `haut` : le sommet du carnet
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : l'ensemble de leurs identifiants
      [rend: 1]
    ⑥ TRAITEMENT — Les dossiers de `tableaux_de_fiche`
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une stratégie jugée doit avoir SA fiche
    ⑨ CE QUI CLOCHE — Le contenu n'est pas lu, et c'est voulu : « aucune opération » est un vrai résultat
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    return {n.split("/")[0] for n in tableaux_de_fiche(depot, haut)}


def tableau_de_la_premiere(depot, haut):
    """Dit où en est le tableau de résultats de la stratégie jouée la première.

    ① RÔLE — Constater que le circuit sait rendre des chiffres, avant de laisser partir les autres
    ② CONTEXTE D'APPEL — `autoriser` ; `etat_lisible`, quand la file l'attend
    ③ ENTRÉE — `depot` ; `haut` : le sommet du carnet
    ④ CONDITIONS D'ENTRÉE — Main rapporté
    ⑤ SORTIE — TROIS valeurs : ARRIVE, CALCULE ou ABSENT ; les tableaux d'elle qu'on ne sait pas lire ; l'heure où son calcul est
      parti, « » s'il n'y en a pas
      [rend: 3]
    ⑥ TRAITEMENT — ARRIVE : un lancement D'ELLE, « VERSIONS JOUÉES », par un commit ancêtre de main qui porte le programme de la
      fiche ; une même ligne de son tableau compte une opération au moins, un taux de réussite et un nombre de jours. CALCULE :
      sa branche de jeu la plus récente n'est pas encore au carnet
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1653. Son NOM est écrit au réglage : deux superviseurs, le 24-12-2026, ont trouvé des portes ouvertes ou
      fermées à tort par un programme qui devinait la première
    ⑨ CE QUI CLOCHE — Un calcul mort sur GitHub se lit « CALCULE » : `etat_lisible` le dit à regarder après alerte_min
    ⑩ EFFET — git fetch de ses branches de jeu
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    elle, illisibles = lire_les_reglages()["premiere_strategie"], []
    siens = {l["id_lancement"]: l for l in K.index_au_commit(depot, haut) if l["strategie"] == elle}
    for nom in tableaux_de_fiche(depot, haut):
        l = siens.get(nom.split("/")[0])
        if not l or l["resultat"] != L.C.CARNET_VERSIONS_JOUEES or any(K.REGISTRE.lancer_git(depot, x)[0] for x in (
                ["cat-file", "-e", l["commit_du_code"] + ":programmes/FAIRE_LA_FICHE_COMPLETE.py"],
                ["merge-base", "--is-ancestor", l["commit_du_code"], MAIN])):
            continue
        try:
            if any(x["operations"] != L.C.NON_MESURE_A_PRIX_FIXE and float(x["operations"] or 0) > 0 and x["taux_reussite_pct"] and x[L.C.jours_pour_atteindre_l_objectif]
                   for x in K.lire_table(K.git(depot, "show", "%s:%s" % (haut, nom)), L.C.FICHE_COMPLETE, nom)):
                return ARRIVE, illisibles, ""
        except (L.V.Impossible, ValueError):
            illisibles.append(nom)
    jeu = L.BRANCHE_DE_JEU.split("%s")[0] + elle + "-*"
    insister(lambda: K.git(depot, "fetch", "--quiet", "--no-tags", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (jeu, jeu),
                           delai=L.DELAI_GIT))
    derniere = K.git(depot, "for-each-ref", "--sort=-committerdate", "--count=1", "--format=%(objectname) %(committerdate:iso-strict)",
                     "refs/remotes/origin/" + jeu[:-1] + "E[0-9][0-9]-*").decode().split()
    if derniere and derniere[0] not in {l["pointe_des_tranches"] for l in siens.values()}:
        return CALCULE, illisibles, derniere[1]
    return ABSENT, illisibles, ""


def extraire(depot, commit, dossier, *chemins):
    """Pose dans `dossier` les fichiers d'une version, sans .git (tout, ou les seuls `chemins`).

    ① RÔLE — Poser une version du dépôt sans .git (A-861)
    ② CONTEXTE D'APPEL — `geler` (tout), `autoriser` (quelques dossiers)
    ③ ENTRÉE — `depot` ; `commit` ; `dossier` ; `chemins` : rien = tout
    ④ CONDITIONS D'ENTRÉE — Les chemins existent à ce commit
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — git archive, puis tar
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une seule façon de le faire
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit dans `dossier`
    ⑪ TERMINAISON — Rend, ou lève si l'un échoue ; bornée
      [sort: non]
    """
    os.makedirs(dossier, exist_ok=True)
    archive = os.path.join(dossier, "copie.tar")
    K.git(depot, "archive", "--output=" + archive, commit, *chemins)
    subprocess.run(["tar", "-xf", archive, "-C", dossier], check=True, timeout=L.DELAI_GIT)
    os.remove(archive)


def geler(depot, base, dossier):
    """Fabrique le clone figé et la copie de travail à la version `base`.

    ① RÔLE — Que main n'avance pas pour cette stratégie
    ② CONTEXTE D'APPEL — `lancer_la_commande`
    ③ ENTRÉE — `depot`, `base` : 40 caractères, `dossier` : absent
    ④ CONDITIONS D'ENTRÉE — `depot` entier, qui connaît `base`
    ⑤ SORTIE — DEUX valeurs : clone, copie (sans .git, A-861)
      [rend: 2]
    ⑥ TRAITEMENT — Un dépôt neuf qui emprunte les objets de `depot`, la même adresse, les mêmes identifiants ; « origin/main
      » posé sur `base`, et ABSENT de ce que « git fetch » rapporte ; copie par `extraire`
    ⑦ UNITÉ — —
    ⑧ POURQUOI — LANCER.poser_la_branche_de_jeu compare la base des morceaux à « origin/main » : figé, il reprend ; sinon il
      rejouerait les 63 morceaux
    ⑨ CE QUI CLOCHE — Le clone cesse de valoir si `depot` est effacé
    ⑩ EFFET — Écrit environ 1,6 Go
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    clone, copie = os.path.join(dossier, "clone"), os.path.join(dossier, "copie")
    os.makedirs(clone)
    K.git(clone, "init", "--quiet")
    objets = os.path.join(depot, K.git(depot, "rev-parse", "--git-path", "objects").decode().strip())
    with open(os.path.join(clone, ".git", "objects", "info", "alternates"), "w", encoding="utf-8") as fh:
        fh.write(os.path.realpath(objets) + "\n")
    for reglage in K.git(depot, "config", "--local", "--null", "--list").decode().split("\0"):
        cle, _, valeur = reglage.partition("\n")
        if cle == "remote.origin.url" or cle.split(".")[0] in ("user", "http", "credential", "url"):
            K.git(clone, "config", "--add", cle, valeur)
    K.git(clone, "config", "remote.origin.fetch", "+refs/heads/travail-*:refs/remotes/origin/travail-*")
    K.git(clone, "update-ref", MAIN, base)
    K.git(clone, "checkout", "--quiet", "--detach", base)
    extraire(clone, base, copie)
    return clone, copie


def mourir_avec_le_sequenceur():
    """Demande au système de tuer ce processus si celui qui l'a lancé meurt.

    ① RÔLE — Que le lanceur ne survive pas au séquenceur
    ② CONTEXTE D'APPEL — Dans le lanceur, juste avant qu'il démarre (`lancer_la_commande`)
    ③ ENTRÉE — —
    ④ CONDITIONS D'ENTRÉE — Linux
    ⑤ SORTIE — —
      [rend: rien]
    ⑥ TRAITEMENT — Prctl(PR_SET_PDEATHSIG = 1, SIGKILL)
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur 3, M1 : un lanceur orphelin avait envoyé les morceaux 8 secondes après la mort du séquenceur ; un
      `finally` ne joue pas quand on est tué net
    ⑨ CE QUI CLOCHE — ⑨ ⑨ de l'en-tête
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; un échec est levé dans `lancer_la_commande`
      [sort: non]
    """
    if ctypes.CDLL(None, use_errno=True).prctl(1, signal.SIGKILL):
        raise OSError(ctypes.get_errno(), "prctl")


def lancer_la_commande(p):
    """Lance LANCER_UNE_STRATEGIE.py dans une copie figée, et l'arrête dès qu'il ne fait plus qu'attendre GitHub.

    ① RÔLE — Le seul geste sur une stratégie
    ② CONTEXTE D'APPEL — `travailler`
    ③ ENTRÉE — `p`
    ④ CONDITIONS D'ENTRÉE — AUTORISER fait
    ⑤ SORTIE — TROIS valeurs : le code, ou None si arrêté pendant l'attente ; l'état du lanceur ; la fin de sa sortie
      [rend: 3]
    ⑥ TRAITEMENT — `geler` ; la commande ; toutes les deux secondes, son fichier d'état : « EN COURS » et une de
      L.PHRASES_D_ATTENTE → tout est envoyé, on l'arrête ; la réservation est prolongée toutes les RENOUVELER_S ; perdue →
      le lanceur est tué ; impossible à prolonger → on continue, `noter` revérifie avant d'écrire ; il meurt aussi si le
      séquenceur est tué ; le dossier est effacé dans tous les cas
    ⑦ UNITÉ — Secondes
    ⑧ POURQUOI — Le lanceur attendrait des heures dans une machine qui peut disparaître ; arrêté là, rien n'est en vol de
      son côté et la même commande reprend (A-1583)
    ⑨ CE QUI CLOCHE — ⑨ ⑨ de l'en-tête
    ⑩ EFFET — Ceux du lanceur
    ⑪ TERMINAISON — Celle du lanceur
      [sort: non]
    """
    dossier = os.path.join(p["travail"], p["demande"])
    shutil.rmtree(dossier, ignore_errors=True)
    os.makedirs(dossier)
    try:
        clone, copie = geler(p["depot"], p["base"], dossier)
        commande = [sys.executable, "-B", os.path.join(clone, "programmes", "LANCER_UNE_STRATEGIE.py"), copie, p["strategie"],
                    p["essai"], L.SUR_GITHUB + clone]
        commande += [L.DECLARER + p["famille"]] if p["famille"] else []
        # une étape relancée le dit au carnet : coupée après le rangement, elle serait refusée « déjà jouée »
        relance = "relance de %s au séquenceur : %s" % (p["demande"], p["relance"]) if p["relance"] else ""
        rejeu = " ; ".join(x for x in (p["accord"], relance) if x)
        commande += [L.REJEU + rejeu] if rejeu else []
        chaine, journal = L.V.dossier(copie, p["strategie"], p["essai"]), os.path.join(dossier, "sortie.txt")
        etat, code, renouvele = {}, None, time.monotonic()
        with open(journal, "w", encoding="utf-8") as fh:
            lance = subprocess.Popen(commande, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT,
                                     start_new_session=True, preexec_fn=mourir_avec_le_sequenceur,
                                     env=K.REGISTRE.environnement_sans_lieu())
        try:
            while True:
                code = lance.poll()
                if os.path.exists(os.path.join(chaine, L.ETAT)):
                    with open(os.path.join(chaine, L.ETAT), encoding="utf-8") as fh:
                        etat = json.load(fh)
                if code is not None or (etat.get("statut") == "EN COURS"
                                        and any(m in etat.get("message", "") for m in L.PHRASES_D_ATTENTE)):
                    break
                if time.monotonic() - renouvele > RENOUVELER_S:
                    try:
                        tenir(p)
                    except L.V.Impossible:
                        pass
                    renouvele = time.monotonic()
                time.sleep(PAS_S)
        finally:
            if lance.poll() is None:
                os.killpg(lance.pid, signal.SIGKILL)
                lance.wait()
        with open(journal, encoding="utf-8", errors="replace") as fh:
            sortie = K.masquer(" ".join(fh.read().split())[-300:])
        return code, etat, sortie
    finally:
        shutil.rmtree(dossier, ignore_errors=True)


def version_du_code(depot, base, fichiers):
    """Dit de quel commit de main vient un verdict, sa date, et si le calcul a changé sur main depuis.

    ① RÔLE — Que Jean-Luc sache sur quel code il décide
    ② CONTEXTE D'APPEL — `etat_lisible`, pour chaque verdict affiché
    ③ ENTRÉE — `depot` ; `base` : 40 caractères ; `fichiers` : le code de calcul, ses données et les cours
    ④ CONDITIONS D'ENTRÉE — Main rapporté par `controler_la_machine`
    ⑤ SORTIE — UNE valeur : une phrase
      [rend: 1]
    ⑥ TRAITEMENT — Les fichiers qui diffèrent entre les deux commits
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La version est figée au départ : on AFFICHE, on ne refuse pas (superviseur R-759 du 23-12-2026)
    ⑨ CE QUI CLOCHE — ⑨ ⑦ de l'en-tête
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    date = datetime.datetime.fromisoformat(K.git(depot, "show", "-s", "--format=%cI", base).decode().strip())
    texte = "version du code : %s du %s" % (base[:9], date.astimezone(K.PARIS).strftime("%d-%m-%Y %Hh%M"))
    if not fichiers:
        return texte + " ; fichiers du calcul INCONNUS, comparaison avec main impossible"
    changes = [c for c in K.git(depot, "diff", "--name-only", "-z", "--no-renames", base, MAIN, "--", *fichiers).decode().split("\0") if c]
    return texte + (" ; depuis, sur main, %d fichier(s) du calcul ou des cours ONT CHANGÉ : %s" % (
        len(changes), ", ".join(changes[:5])) if changes else " ; depuis, ni le calcul ni les cours n'ont changé sur main")


def travailler(p):
    """Les étapes ENVOYER et JUGER sont la MÊME commande : elle envoie ce qui manque, ou rassemble, range et juge.

    ① RÔLE — Le geste, et ce qui en est PROUVÉ
    ② CONTEXTE D'APPEL — `faire_l_etape` (ENVOYER), `juger`
    ③ ENTRÉE — `p`
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : l'état ; le détail
      [rend: 2]
    ⑥ TRAITEMENT — Arrêtée pendant l'attente → LIVRÉ : tout est parti, avec la branche de jeu, sa pointe et le nombre de
      morceaux ; sinon, le lancement est-il AU CARNET ? « aucune opération » → verdict ; juge fini (« examen_final » dans
      l'état du lanceur) → verdict, si la fiche complète est rangée ou si c'est un rejeu ; tout le reste → INCONNU, quel que
      soit le code
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le lanceur rend 1 pour une panne comme pour un refus, -9 s'il est tué, et dit « ÉCHEC » pour « aucune
      opération »
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux du lanceur
    ⑪ TERMINAISON — Celle du lanceur
      [sort: non]
    """
    code, etat, sortie = lancer_la_commande(p)
    jeu = etat.get("branche_de_jeu", {})
    parti = {"branche": jeu["branche"], "pointe": jeu["pointe"], "morceaux": etat["tranches"]} if jeu else {}
    if code is None:
        return FAIT, parti
    carnet, haut = etat.get("carnet", {}), insister(K.sommet, p["depot"])
    rangee = next((l for l in K.index_au_commit(p["depot"], haut) if l["id_lancement"] == carnet.get("id_lancement")), None)
    vide = rangee and rangee["resultat"] == L.C.RESULTAT_AUCUNE_OPERATION
    fiche = bool(rangee) and rangee["id_lancement"] in avec_fiche(p["depot"], haut)
    message = str(etat.get("message") or sortie or "le lanceur n'a rien écrit")[:500]
    if not rangee or not (vide or "examen_final" in etat) or not (fiche or p["nature"] == "REJEU"):
        refusees = {"versions_refusees": etat["versions_refusees"]} if etat.get("versions_refusees") else {}   # le dossier est effacé
        return INCONNU, dict(parti, **refusees, message="code %s — %s%s" % (code, message, " — FICHE ABSENTE" if rangee and not fiche else ""))
    vues = carnet.get("empreintes", {})
    fichiers = [f for nature, f, _e in vues.get("detail", []) if nature != "lecture"]
    return FAIT, {"retenues": int(rangee["retenues_par_le_tri"] or 0), "carnet": rangee["id_lancement"], "fiche": fiche,
                  "resultat": "aucune opération" if vide else "", "fichiers": fichiers + [vues["cours_joues"]] if fichiers else []}


def attendre(p):
    """L'étape ATTENDRE : regarde GitHub, sans rien y faire.

    ① RÔLE — Savoir si tout est calculé
    ② CONTEXTE D'APPEL — `faire_l_etape`
    ③ ENTRÉE — `p`
    ④ CONDITIONS D'ENTRÉE — ENVOYER fait
    ⑤ SORTIE — DEUX valeurs : l'état ; le détail
      [rend: 2]
    ⑥ TRAITEMENT — Les passages vivants, PUIS les résultats sur la pointe, un morceau compté UNE fois même joué par
      plusieurs passages ; tous verts → LIVRÉ, même si un passage vit encore : il ne porte que des doublons ; sinon, passage
      vivant ou envoi de moins de SILENCE_DU_DEPART → EN ATTENTE ; sinon INCONNU : c'est ENVOYER qui est à refaire, et rien
      n'est renvoyé d'ici ; le message nomme les morceaux rendus en erreur, avec leur dernier code
    ⑦ UNITÉ — Minutes
    ⑧ POURQUOI — 23-12-2026 : des morceaux renvoyés sur « -b2- » et « -b3- » pendant que les originaux tournaient
    ⑨ CE QUI CLOCHE — Des morceaux manquants attendent la fin de tout passage vivant, doublons compris
    ⑩ EFFET — fetch des résultats
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    codes = L.T.famille(p["depot"], L.FAMILLE_GENERIQUE)[2][:p["morceaux"]]
    jumelles = insister(L.branches_supplementaires_existantes, p["depot"], p["branche"], p["pointe"], p["strategie"], p["essai"])
    vivants = insister(L.T.passages_vivants, p["depot"], [p["branche"]] + jumelles)
    resultats = insister(L.T.resultats_de_la_pointe, p["depot"], L.FAMILLE_GENERIQUE, codes, p["pointe"])
    verts = {c for _p, c, s in resultats if s == 0}
    detail = {"attente_min": round(depuis(p["envoye_le"])), "message": "%d morceaux finis sur %d" % (len(verts), len(codes))}
    if len(verts) == len(codes):
        return FAIT, detail
    if vivants or depuis(p["envoye_le"]) < SILENCE_DU_DEPART:
        return ATTEND, detail
    erreurs = {c: "%s (code %s, passage %s)" % (c, s, n) for n, c, s in sorted(resultats, key=lambda x: int(x[0])) if c not in verts}
    return INCONNU, {"a_refaire": "ENVOYER", "message": detail["message"] + ", et plus rien ne tourne : les autres sont tombés "
                     "ou ne sont jamais partis" + (" ; rendus en erreur : " + ", ".join(erreurs[c] for c in sorted(erreurs)) if erreurs else "")}


def juger(p):
    """L'étape JUGER : la même commande, dont on attend cette fois un verdict.

    ① RÔLE — Obtenir le verdict
    ② CONTEXTE D'APPEL — `faire_l_etape`
    ③ ENTRÉE — `p`
    ④ CONDITIONS D'ENTRÉE — ATTENDRE livré
    ⑤ SORTIE — UNE valeur, un couple : l'état, le détail
      [rend: 1]
    ⑥ TRAITEMENT — `travailler` ; s'il s'est arrêté pour attendre GitHub, rien n'est jugé : INCONNU
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La même commande que l'envoi, dont on attend cette fois un verdict
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux de `travailler`
    ⑪ TERMINAISON — Celle de `travailler`
      [sort: non]
    """
    etat, detail = travailler(p)
    return (etat, detail) if etat != FAIT or "retenues" in detail else (INCONNU, {"message": "le lanceur attend encore des morceaux"})


# ——— L'appel ———

def faire_l_etape(depot, travail, d, etape, journal):
    """Fait UNE étape d'une demande, et l'écrit.

    ① RÔLE — Le seul endroit où une étape commence et finit
    ② CONTEXTE D'APPEL — `passer`
    ③ ENTRÉE — `depot`, `travail` ; `d` : sa ligne de FILE.csv ; `etape` ; `journal`
    ④ CONDITIONS D'ENTRÉE — L'étape est à faire
    ⑤ SORTIE — DEUX valeurs : l'état ; une phrase
      [rend: 2]
    ⑥ TRAITEMENT — `p` : la demande, puis ce que les étapes livrées ont écrit, qui la remplace ; COMMENCÉE ; l'étape rend
      son état et son détail ; une exception → INCONNU ; la ligne va au journal
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Jamais de silence
    ⑨ CE QUI CLOCHE — La ligne finale porte l'étape à refaire, ou JUGER si un envoi relancé est allé jusqu'au verdict : elle
      peut différer de la COMMENCÉE qui la précède
    ⑩ EFFET — Ceux de l'étape
    ⑪ TERMINAISON — Rend, ou lève
      [sort: non]
    """
    lignes, appel = siennes(d["demande"], journal), uuid.uuid4().hex
    p = dict(d, depot=depot, travail=travail, etape=etape, appel=appel, depuis=maintenant().isoformat(timespec="seconds"),
             relance=json.loads(lignes[-1]["detail"])["raison"] if lignes[-1]["etat"] == RELANCEE else "")
    for l in lignes:   # ce qui a été AUTORISÉ remplace la ligne de FILE.csv, qui a pu changer depuis
        if l["etat"] == FAIT:
            p.update(json.loads(l["detail"]), envoye_le=l["heure"])
    tenir(p, debut=True)
    try:
        etat, detail = {"AUTORISER": autoriser, "ENVOYER": travailler, "ATTENDRE": attendre, "JUGER": juger}[etape](p)
    except Exception as e:  # noqa: BLE001 — dit, écrit au journal, jamais tu
        etat, detail = INCONNU, {"message": K.masquer("%s : %s" % (type(e).__name__, e))[:500]}
    etape = "JUGER" if "retenues" in detail else detail.pop("a_refaire", etape)
    noter(depot, d["demande"], etape, etat, detail, appel)
    return etat, "%s, %s : %s%s" % (d["demande"], ETAPES[etape], etat, " — " + detail["message"] if "message" in detail else "")


def etat_lisible(depot):
    """Rend l'état de la file, en mots simples ; ne déclenche et n'écrit rien.

    ① RÔLE — Que Jean-Luc voie où on en est, ce qu'on attend et de qui, sur son téléphone
    ② CONTEXTE D'APPEL — `passer` (avant, et à la fin), `main` (--etat)
    ③ ENTRÉE — `depot`
    ④ CONDITIONS D'ENTRÉE — Main rapporté
    ⑤ SORTIE — DEUX valeurs : les lignes ; ce qui est à envoyer à Jean-Luc, en une phrase, « » s'il n'y a rien
      [rend: 2]
    ⑥ TRAITEMENT — PREMIÈRE LIGNE : l'alerte (`alerte_de`), ou la stratégie en cours et ce qu'elle attend, avec la fin
      prévue (médiane des attentes au journal ; aucune → « non connue ») ; si la file est arrêtée, ce qu'il y a à répondre, et
      si le carnet porte déjà des résultats de cet envoi ; puis les questions sur l'examen final (jusqu'à « TRANCHÉ »), la suite
      de la file, les refusées (jusqu'à « TRANCHÉ » ou une demande plus récente), les verdicts (jusqu'à « TRANCHÉ » ou
      verdicts_affiches_jours). À ENVOYER : l'arrêt et ce qu'il y a à répondre, ou l'attente trop longue ; les questions ; les
      refus ; sans durée ni version du code, qui changeraient à chaque appel
    ⑦ UNITÉ — Minutes, jours
    ⑧ POURQUOI — Décision de Jean-Luc du 23-12-2026 à 21h03 ; un verdict dit une seule fois, la nuit, n'est lu par personne ;
      relecteur 4, M3 : un jugement coupé APRÈS le rangement était abandonné sans savoir que des versions étaient retenues
    ⑨ CE QUI CLOCHE — ⑨ ⑥ de l'en-tête ; file arrêtée et carnet illisible : lève, donc code 2
    ⑩ EFFET — Met à jour la référence suivie
    ⑪ TERMINAISON — Rend, ou lève V.Impossible si la branche n'existe pas
      [sort: non]
    """
    haut, file, journal = lire_la_branche(depot)
    if not haut:
        raise L.V.Impossible("la branche « %s » n'existe pas : --ajouter la crée" % BRANCHE)
    a_envoyer, questions, finies, reglages = [], [], [], lire_les_reglages()
    tranchees = {l["demande"] for l in journal if l["etat"] == TRANCHE}
    for i, x in enumerate(file):
        lignes = siennes(x["demande"], journal)
        fin, nom = lignes[-1], nom_de(x)
        if situation(lignes)[0] != CLOSE or x["demande"] in tranchees or fin["etat"] == ABANDON:
            continue
        detail = json.loads(fin["detail"])
        if fin["etat"] == REFUS:
            if nom not in map(nom_de, file[i + 1:]):
                finies.append("REFUSÉE PAR LE VERROU : %s — %s (demande %s)" % (nom, detail["message"], x["demande"]))
                a_envoyer.append(finies[-1])
            continue
        base = json.loads(next(l for l in lignes if (l["etape"], l["etat"]) == ("AUTORISER", FAIT))["detail"])["base"]
        suite = "%s ; %s (demande %s)" % ("fiche complète au carnet" if detail["fiche"] else "FICHE ABSENTE",
                                          version_du_code(depot, base, detail["fichiers"]), x["demande"])
        if detail["retenues"]:
            a_envoyer.append("QUESTION POUR JEAN-LUC : %s a %d version(s) retenue(s) ; faut-il ouvrir l'examen final (les 30 %% jamais "
                             "vus, une seule fois) ?" % (nom, detail["retenues"]))
            questions.append(a_envoyer[-1] + " Le séquenceur ne l'ouvre jamais. " + suite)
        elif depuis(fin["heure"]) < 1440 * float(reglages["verdicts_affiches_jours"]):
            finies.append("VERDICT du %s : %s — %s ; %s" % (fin["heure"][:16].replace("T", " à "), nom,
                          detail["resultat"] or "aucune version retenue", suite))
    d, alerte = premiere(file, journal), alerte_de(file, journal)
    if not d:
        return ["FILE FINIE. ON ATTEND %s." % ("JEAN-LUC : question ci-dessous" if questions else "une nouvelle stratégie")] + questions + finies, \
            " · ".join(a_envoyer)
    statut, etape = situation(siennes(d["demande"], journal))
    detail, minutes, reponses = json.loads(siennes(d["demande"], journal)[-1]["detail"]), 0, []
    tete = "EN COURS : %s, %s" % (nom_de(d), ETAPES[etape])
    if statut == ARRETEE:
        tete = alerte + " ON ATTEND JEAN-LUC OU LE CHAT."
        pointes = {json.loads(l["detail"]).get("pointe") for l in siennes(d["demande"], journal)} - {None}
        rangees = [l for l in K.index_au_commit(depot, insister(K.sommet, depot)) if l["pointe_des_tranches"] in pointes
                   and l["resultat"] != L.C.CARNET_ABANDONNE] if pointes else []
        reponses = ["À RÉPONDRE AU CHAT : « relance » (la même étape est refaite, une fois) ou « abandonne » (la file passe à la "
                    "suivante), et pourquoi. " + ("DES RÉSULTATS SONT DÉJÀ AU CARNET, %s version(s) retenue(s) : « relance » une fois ; "
                    "sinon noter au BACKLOG les versions retenues et la question d'examen, puis « abandonne »." % (rangees[-1]["retenues_par_le_tri"] or 0) if rangees else "En cas de doute : « relance », "
                    "une fois."), "LE CHAT TAPE : --relancer=%s --raison=\"…\" ou --abandonner=%s --raison=\"…\"" % (
                        (d["demande"],) * 2)]
        if "attend" in detail:
            ou, illisibles, parti = tableau_de_la_premiere(depot, insister(K.sommet, depot))
            elle = reglages["premiere_strategie"]
            tete, relance = alerte, "LE CHAT TAPE : --relancer=%s --raison=\"…\"" % d["demande"]
            refaire = ["À RÉPONDRE AU CHAT : « refais %s » (conseillé : elle passera devant ; si elle a déjà été jouée, il faut l'accord de Jean-Luc, "
                       "daté) ou « continue sans » (une autre devient la première, sur décision de Jean-Luc)." % elle, "LE CHAT TAPE : "
                       "--ajouter=\"%s|<essai>|<accordé par>|<action>\" ; ou il écrit le nom de la nouvelle première dans "
                       "donnees/REGLAGES_DU_SEQUENCEUR.csv, avec la décision, puis --relancer=%s --raison=\"…\"" % (elle, d["demande"])]
            if d["strategie"] == elle:
                reponses = ["C'est elle, maintenant, la première. À RÉPONDRE AU CHAT : « relance », et elle part.", relance]
            elif ou == ARRIVE:
                reponses = ["Ce tableau est arrivé. À RÉPONDRE AU CHAT : « relance », et la file repart.", relance]
            elif ou == ABSENT:
                reponses = ["Ce tableau n'est pas arrivé, et rien ne calcule. " + refaire[0], refaire[1]]
            else:
                reponses = ["Ses calculs sont partis le %s." % datetime.datetime.fromisoformat(parti).astimezone(K.PARIS).strftime("%d-%m à %Hh%M")]
                if depuis(parti) > float(reglages["alerte_min"]):
                    reponses = [reponses[0] + " C'EST TROP LONG, à regarder par le Chat. S'ils sont morts : " + refaire[0], refaire[1]]
                else:
                    reponses[0] += " RIEN À RÉPONDRE pour l'instant."
            reponses += ["TABLEAU ILLISIBLE, non compté : " + ", ".join(illisibles)] if illisibles else []
    elif alerte:
        tete = alerte + " ON ATTEND LE CHAT : la tâche planifiée est à regarder."
    elif statut == TENUE:
        minutes = depuis(detail["depuis"])
        tete += ", commencé il y a %d min. ON ATTEND cet appel" % minutes
    elif "attente_min" in detail and etape == "ATTENDRE":
        minutes = detail["attente_min"]
        durees = sorted(json.loads(l["detail"])["attente_min"] for l in journal if (l["etape"], l["etat"]) == ("ATTENDRE", FAIT))
        fin = maintenant() + datetime.timedelta(minutes=durees[len(durees) // 2] - minutes) if durees else None
        tete += ", %s, envoyés il y a %d min ; fin prévue : %s. ON ATTEND GITHUB" % (detail["message"], minutes,
            "non connue" if not fin else ("vers " if fin >= maintenant() else "dépassée, c'était ") + heure_dite(fin))
    else:
        tete += ". ON ATTEND le prochain passage du séquenceur"
    longue = minutes > float(reglages["alerte_min"])
    trop = "PLUS DE %g H, à regarder par le Chat." % (float(reglages["alerte_min"]) / 60)
    if alerte or longue:
        a_envoyer.insert(0, " ".join([tete] + reponses[:1]) if alerte else "%s, %s : %s" % (nom_de(d), ETAPES[etape], trop))
    if not alerte:
        tete += " ; " + (trop if longue else "rien à faire.")
    suivantes = [nom_de(x) for x in file if x is not d and situation(siennes(x["demande"], journal))[0] != CLOSE]
    return [tete] + reponses + questions + ["ENSUITE : " + (", ".join(suivantes) or "rien d'autre dans la file")] + finies, " · ".join(a_envoyer)


def passer(depot, travail):
    """Un appel complet du séquenceur.

    ① RÔLE — Faire avancer la file
    ② CONTEXTE D'APPEL — `main`, les épreuves
    ③ ENTRÉE — `depot`, `travail` absolus
    ④ CONDITIONS D'ENTRÉE — La branche existe
    ⑤ SORTIE — DEUX valeurs : les lignes, l'état lisible en tête, « À ENVOYER » à la fin ; le code (⑤ de l'en-tête)
      [rend: 2]
    ⑥ TRAITEMENT — `controler_la_machine` ; l'état est IMPRIMÉ ; puis, relue à chaque tour, la première demande non close :
      arrêtée ou tenue par un autre → fini ; sinon une étape ; EN ATTENTE ou INCONNU → fini ; l'état de nouveau
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relecteur 3, B1 : l'état ne s'imprimait qu'à la fin, un appel coupé ne montrait rien ; relecteur 4,
      M2 : la question de l'examen final n'alertait personne
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux de `faire_l_etape`
    ⑪ TERMINAISON — Chaque tour livre une étape ou s'arrête
      [sort: non]
    """
    dites, code = [], 3
    controler_la_machine(depot, travail, lire_les_reglages())
    print("\n".join(["AVANT CE PASSAGE :"] + etat_lisible(depot)[0] + [""]), flush=True)
    try:
        while True:
            _haut, file, journal = lire_la_branche(depot)
            d = premiere(file, journal)
            statut, etape = situation(siennes(d["demande"], journal)) if d else (CLOSE, "")
            if statut == TENUE:
                raise PasLaMain
            if statut != A_FAIRE:
                break
            etat, dite = faire_l_etape(depot, travail, d, etape, journal)
            dites.append(dite)
            code = 0
            if etat in (ATTEND, INCONNU):   # INCONNU : `situation` l'arrête déjà ; redit ici, pour qu'aucune erreur là-bas ne boucle
                break
    except PasLaMain:
        dites.append("UN AUTRE APPEL TRAVAILLE, ou la demande a changé : cet appel n'écrit plus rien")
    lignes, a_envoyer = etat_lisible(depot)
    return lignes + ["", "CE QUE CET APPEL A FAIT :"] + (dites or ["rien n'a tourné"]) + (
        ["À ENVOYER : " + " ".join(a_envoyer.split())] if a_envoyer else []), 4 if a_envoyer else code


def geste(depot, option, valeur, raison=""):
    """Les gestes à la main : ajouter, relancer, abandonner, trancher.

    ① RÔLE — Écrire dans la file ou le journal sans éditer un fichier
    ② CONTEXTE D'APPEL — `main`
    ③ ENTRÉE — `depot` ; `option`, `valeur`, `raison` (voir USAGE)
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une ligne à dire
      [rend: 1]
    ⑥ TRAITEMENT — `ecrire` ; refus (ValueError) : nom mal formé, déjà en file, raison absente, demande inconnue ou pas dans
      cet état, un appel en cours ; un abandon après l'envoi se déclare aussi au carnet (K.abandonner)
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Sans cette déclaration, le radar du soir dirait le lancement « à vérifier »
    ⑨ CE QUI CLOCHE — Si les résultats sont déjà rangés, le carnet refuse la déclaration, et c'est dit : rien ne manque
    ⑩ EFFET — Pousse
    ⑪ TERMINAISON — Rend ou lève
      [sort: non]
    """
    if option in ("--relancer", "--abandonner") and not raison.strip():
        raise ValueError("%s exige --raison=\"…\"" % option)
    if option == "--ajouter":
        m = [x.strip() for x in valeur.split("|", len(TABLES["FILE.csv"]) - 2)]
        if len(m) < 2 or not all(NOM.fullmatch(x) for x in m[:2]):
            raise ValueError("--ajouter mal formé, voir USAGE : « %s »" % valeur)
        valeur = "%s_%s_%s" % (m[0], m[1], maintenant().strftime("%Y-%m-%d_%Hh%Mm%S"))
        neuve = dict(zip(TABLES["FILE.csv"], [valeur] + m + [""] * 6))
    pointes = []

    def composer(file, journal):
        """Compose la ligne du geste, ou le refuse.

        ① RÔLE — Composer la ligne du geste, ou le refuser
        ② CONTEXTE D'APPEL — `ecrire`, à chaque essai
        ③ ENTRÉE — `file`, `journal` relus
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — DEUX valeurs : les lignes de file ; les lignes du journal
          [rend: 2]
        ⑥ TRAITEMENT — --ajouter : refus si déjà en file ; les autres : l'état permis par geste
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — `pointes` se remplit une fois par essai : la dernière seule sert
        ⑩ EFFET — Remplit `pointes`
        ⑪ TERMINAISON — Rend, ou lève ValueError
          [sort: non]
        """
        if option == "--ajouter":
            if any(nom_de(x) == nom_de(neuve) and situation(siennes(x["demande"], journal))[0] != CLOSE for x in file):
                raise ValueError("%s attend déjà dans la file" % nom_de(neuve))
            return [neuve], [ligne(valeur, "AUTORISER", EN_FILE, {})]
        lignes = siennes(valeur, journal)
        statut, etape = situation(lignes) if lignes else ("inconnue", "")
        permis, etat = {"--relancer": ([ARRETEE], RELANCEE), "--abandonner": ([A_FAIRE, ARRETEE], ABANDON),
                        "--tranchee": ([CLOSE], TRANCHE)}[option]
        if statut not in permis:
            raise ValueError("%s : impossible, la demande « %s » est %s" % (option, valeur, statut))
        if etat == ABANDON:
            pointes.extend(d["pointe"] for d in (json.loads(l["detail"]) for l in lignes) if "pointe" in d)
        return [], [ligne(valeur, etape, etat, {"raison": raison})]
    ecrire(depot, composer)
    if not pointes:
        return "FAIT : %s %s" % (option, valeur)
    try:
        K.git(depot, "fetch", "--quiet", "--no-tags", "origin", pointes[-1], delai=L.DELAI_GIT)
        K.abandonner(depot, pointes[-1], "demande %s abandonnée au séquenceur : %s" % (valeur, raison))
        suite = "déclaré au carnet"
    except (L.V.Impossible, ValueError) as e:
        suite = "NON déclaré au carnet : %s" % K.masquer(str(e))[:200]
    return "FAIT : %s %s ; %s" % (option, valeur, suite)


def main(argv):
    """La ligne de commande.

    ① RÔLE — Lire les options, rendre le code
    ② CONTEXTE D'APPEL — `__main__`
    ③ ENTRÉE — `argv`, voir USAGE
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : ⑤ de l'en-tête
      [rend: 1]
    ⑥ TRAITEMENT — SIGTERM devient une sortie ordinaire, qui tue le lanceur au passage ; un geste au plus, ou --etat, sinon
      `passer` ; tout ce qui empêche de conclure → code 2
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Affiche
    ⑪ TERMINAISON — Rend la main, ou sort en 143 sur SIGTERM
      [sort: non]
    """
    lecteur = argparse.ArgumentParser(usage=__doc__.split("USAGE")[1].split("① RÔLE")[0], allow_abbrev=False)
    lecteur.add_argument("depot", type=os.path.abspath)
    lecteur.add_argument("--travail", type=os.path.abspath, default=os.path.join(tempfile.gettempdir(), "sequenceur_travail"))
    lecteur.add_argument("--raison", default="")
    un_seul = lecteur.add_mutually_exclusive_group()
    un_seul.add_argument("--etat", action="store_true")
    for option in ("--ajouter", "--relancer", "--abandonner", "--tranchee"):
        un_seul.add_argument(option, dest="geste", type=lambda valeur, o=option: (o, valeur))
    a = lecteur.parse_args(argv[1:])
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    print("SÉQUENCEUR — %s (Paris)" % maintenant().strftime("%d-%m-%Y %Hh%M"), flush=True)
    try:
        if a.geste:
            print(geste(a.depot, *a.geste, a.raison))
            return 0
        if a.etat:
            rapporter_main(a.depot)
            lignes, a_envoyer = etat_lisible(a.depot)
            lignes, code = lignes + (["À ENVOYER : " + " ".join(a_envoyer.split())] if a_envoyer else []), 4 if a_envoyer else 0
        else:
            lignes, code = passer(a.depot, a.travail)
    except Exception as e:  # noqa: BLE001 — rien n'est conclu, et c'est dit
        print("ARRÊT, rien n'est conclu (R-734) — %s : %s" % (type(e).__name__, K.masquer(str(e))))
        print("À ENVOYER : le séquenceur n'a rien pu conclure. ON ATTEND LE CHAT : la sortie de cet appel dit pourquoi.")
        return 2
    print("\n".join(lignes))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
