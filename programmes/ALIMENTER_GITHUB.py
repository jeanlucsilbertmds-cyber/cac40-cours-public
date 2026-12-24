#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ALIMENTER_GITHUB.py — Sam 28-11-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. « Ce programme garde GitHub alimenté tout seul : à chaque passage, il prend chaque version en
attente travail-r505-* du dépôt privé, cherche les épreuves longues de sa table qui n'ont encore AUCUN résultat sur
sa pointe, et les envoie au relais du dépôt public, jusqu'à remplir les places libres, la branche la plus récente
d'abord. Il sert à ce que les épreuves partent sans conversation ni agent. »
ÉLARGI LE 09-12-2026 (demande de Jean-Luc du 09-12-2026 à 16h08 : « utiliser au maximum les 18 places parallèles de
GitHub ») : il prend AUSSI chaque version en attente travail-* dont la note echanges/A_RELIRE.md porte une section
« ÉPREUVES LONGUES A JOUER SUR GITHUB » (lue par LIVRER.codes_a_jouer, importé et jamais recopié, R-708), et joue ce
que cette section demande — épreuves simples ou tranches d'une famille — en plus de la table des travail-r505-*.
Fait qui fonde l'élargissement : le 09-12-2026, travail-tranches-grille (GrilleR505SabotT0 … T5) et
travail-essais-ressemblance échappaient au programme, et le Chat devait envoyer à la main.
CE PROGRAMME EST UNE PIÈCE DU « RÉPARTITEUR DE TRAVAUX » : nom donné par Jean-Luc le 09-12-2026 (demande à 16h08, nom
à 16h19) à l'ensemble qui répartit les travaux sur GitHub, sur Cowork et sur le Chat, pour utiliser au maximum les 18
places parallèles de GitHub sans risque sur la qualité (jamais deux fois la même épreuve sur la même pointe, seul le
code de main tourne avec le jeton). Sa part : remplir seul, toutes les 15 minutes, les places libres avec les épreuves
longues que les versions en attente demandent. L'autre pièce de ce lot, CHOISIR_LES_PLACES du fabricant, dit sur
quelles places chaque demande tourne.
Demande de Jean-Luc du 28-11-2026 à 22h44 : « à chaque fois que je ne te redemande pas, tu fais retomber le
traitement de GitHub […] change-le impérativement. » Faits qui fondent le programme : (1) jusqu'ici une épreuve longue
ne partait que si un agent ou le Chat lançait programmes/ENVOYER_LES_EPREUVES_SUR_GITHUB.py ; (2) deux fois le
28-11-2026 (18h29, 20h52), un passage n'a pas joué parce qu'une note avait été poussée après l'envoi (« la pointe
demandée n'est pas la pointe actuelle ») ; (3) le geste « publier avec le fabricant de main, puis déposer une demande »
existe déjà et a été relu six tours : programmes/PUBLIER_LES_VERSIONS_EN_ATTENTE.py (A-1012). Il est IMPORTÉ ici et
jamais recopié (deux implémentations d'une même chose divergent toujours, R-708) ; de même les lecteurs de
programmes/ETAT_DES_TRAVAUX.py (résultats et pointe jouée, places occupées, « même code »).

LA DEMANDE DU WEEK-END (23-12-2026, A1 de Jean-Luc à 14h09, point ④ d'A-1370) : le samedi ou le dimanche, UNE demande sur
main joue tous les codes de R, les épreuves longues que la certification de nuit ne joue plus (`demander_le_week_end`). Elle
part d'ici parce que ce programme tourne déjà seul au dépôt public, avec le droit d'y pousser une demande.

CE QUI CHANGE PAR RAPPORT À PUBLIER_LES_VERSIONS_EN_ATTENTE.py (qui reste tel quel, jamais installé) :
  · les épreuves à jouer sont celles de la TABLE de la branche (ce que joue « toutes »), et non la section « À JOUER
    SUR GITHUB » de sa note (vide sur les 22 branches travail-r505-* le 28-11-2026 à 22h55) ;
  · « déjà joué » se lit, épreuve par épreuve, sur deux preuves extérieures, sans mémoire : un RÉSULTAT rendu au dépôt
    privé (branche epreuves-longues/<passage>/<code>, RESULTAT.json, champ pointe_jouee) sur la pointe ou sur un
    ancêtre qui porte le même code (une note poussée ne relance donc rien), ou une DEMANDE déjà déposée au dépôt
    public pour CETTE pointe exacte (fichier demandes/DEMANDE_*.txt de la branche publique, clés pointe= et
    epreuves=) — d'où « jamais deux fois la même épreuve sur la même pointe », même pour un envoi fait à la main ;
  · autant de demandes par passage qu'il y a de places libres, et non une seule.

LA NOTE POUSSÉE JUSTE APRÈS UN ENVOI (« la pointe demandée n'est pas la pointe actuelle ») — comportement, mesuré par
les épreuves E3 et E21. Le pas « version » du circuit des épreuves refuse un passage dont la pointe demandée n'est plus
la pointe du privé ; ce contrôle tourne au DÉPART du passage (job « preparer »), qui peut attendre sa place. Deux cas :
  · la note arrive AVANT ce contrôle : le passage est refusé, aucun résultat ; la nouvelle pointe porte le même code
    (seule echanges/ change, ETAT_DES_TRAVAUX.meme_code) ; dès qu'AUCUN passage long de la branche ne vit plus, elle
    est envoyée au passage suivant (rien n'est perdu, une demande l'est) ;
  · la note arrive APRÈS ce contrôle : le passage joue l'ancienne pointe et rendra ses résultats, qui vaudront pour la
    nouvelle (même code). Avant le 09-12-2026, le programme renvoyait aussitôt la nouvelle pointe : la même épreuve
    tournait deux fois sur le même code. Désormais, une demande déposée sur un ANCÊTRE de même code compte comme EN
    VOL tant qu'un passage long de la branche vit (E.passages_github, champ branche) : rien ne repart avant la fin du
    passage ; s'il a rendu ses résultats, rien ne repart jamais ; sinon (refusé), la nouvelle pointe part.
  Ce que cela ne fait pas : une note poussée pendant que le passage attend encore sa place fait perdre ce passage (il
  sera refusé) ; seul le Chat peut l'éviter, en poussant sa note AVANT l'envoi.

① RÔLE — Un passage : lire les pointes, les résultats, les demandes et les places ; choisir les envois ; publier et
  demander ; écrire un journal court au dépôt privé.
② CONTEXTE D'APPEL — Le circuit public circuits_publics_a_installer/alimenter_github.yml (toutes les 15 minutes ;
  NON INSTALLÉ : accord de Jean-Luc nécessaire), ou à la main :
    python3 -B programmes/ALIMENTER_GITHUB.py --prive=<clone privé COMPLET> --travail=<dossier>
        [--public=<propriétaire/nom>] [--depot-public=<adresse de clonage>] [--gh=<programme gh>]
        [--fabricant-main=<chemin du fabricant de main>] [--motif=<regex des branches dont la TABLE entière se
        joue>] [--codes=A,B]
        [--seulement=<branche>[,<branche>…]] [--places=<n>] [--journal=<fichier détaillé>]
        [--journal-court=<fichier>] [--ranger] [--sans-fetch] [--a-blanc] [--commit-file-2=<commit>]
        [--heure=HH:MM[,HH:MM…]]   (heures de Paris lues successivement par les gardes du soir ; par défaut
        l'horloge ; réglage des épreuves)
③ ENTRÉE — Le clone privé (ses branches distantes refs/remotes/origin/*) ; le dépôt public (cloné sous --travail) ;
  gh (les passages vivants des circuits longs du public) ; le fabricant de main (par défaut, celui posé à côté de ce
  fichier : au dépôt public, c'est le code de main).
④ CONDITIONS D'ENTRÉE — git sans invite ; les droits de lecture du privé et d'écriture du public donnés à git par
  l'environnement (dans le circuit : l'en-tête du secret JETON_DEPOTS, comme publication_automatique.yml) ; gh
  authentifié en lecture des passages du public ; PUBLIER_LES_VERSIONS_EN_ATTENTE.py, ETAT_DES_TRAVAUX.py, LIVRER.py et
  CONTRATS_DES_FICHIERS.py (que LIVRER charge) à côté de ce fichier.
⑤ SORTIE — Le code de sortie : 0 rien de rouge · 1 au moins une branche en ÉCHEC · 2 IMPOSSIBLE (une source commune
  illisible : rien n'est envoyé, R-734) · 5 PLANTAGE. À l'écran (journal PUBLIC de GitHub) : une ligne de bilan et
  une ligne par branche déjà publique ; le détail va au fichier --journal ; le journal court (heure, pointe, épreuves
  envoyées, places libres) va au fichier --journal-court et, avec --ranger, sur la branche alimenter/journal du privé.
⑥ TRAITEMENT — `main`.
⑦ UNITÉ — Places (une place = une machine de GitHub) ; secondes Unix ; heure de Paris dans le journal.
⑧ POURQUOI — R-754 : ce qu'un programme peut faire, un programme le fait. A-543 (Jean-Luc, 08-10-2026, « Non pas
  question de prendre ces risques ») : seul le code de main tourne avec le jeton — repris de
  PUBLIER_LES_VERSIONS_EN_ATTENTE (une branche qui modifie le fabricant ou le module du jeton « ATTEND
  L'INSTALLATION »).
⑨ CE QUI CLOCHE — (a) Une branche dont le fabricant ou le module du jeton n'est pas celui de main ne s'alimente pas
  seule (A-543). Installer ce programme CHANGE le fabricant de main (une entrée de famille) : juste après, aucune
  branche existante ne porte le nouveau fabricant (D3 de la relecture neuve du 28-11-2026 : 24 branches
  travail-r505-*, toutes « ATTEND L'INSTALLATION ») ; une branche est nourrie dès qu'elle a repris le nouveau main
  sans toucher au fabricant (décision de Jean-Luc sur le moment de l'installation, preuve du lot). (b) Une demande
  déposée puis refusée par le relais, ou un passage annulé, compte comme « déjà joué » pour cette pointe : elle n'est
  jamais renvoyée seule (règle « jamais deux fois », la plus stricte) ; le journal la dit « DEMANDÉE SANS RÉSULTAT »
  tant qu'aucun résultat n'arrive. (c) Les places occupées viennent des titres « places p+n » (ETAT_DES_TRAVAUX) :
  un passage dont une partie des jobs est finie compte encore n places (prudent : moins d'envois). (d) La
  « plus récemment poussée » est lue à la date du commit de pointe (git ne garde pas l'heure de poussée). (e) Une
  pointe qui change pendant le passage : la demande part avec l'ancienne, le circuit des épreuves la refuse, la
  nouvelle est prise au passage suivant, une fois fini le passage long de la branche (« LA NOTE POUSSÉE JUSTE APRÈS
  UN ENVOI » ci-dessus). (f) Une branche hors du motif de la table n'est examinée que si sa pointe a moins de
  P.FRAICHEUR_S et que sa note demande au moins une épreuve : les autres ne sont pas écrites au journal court (elles
  n'y étaient pas avant le 09-12-2026). (g) Un nom de la note que le relais ne connaît pas (ni épreuve simple ni
  tranche de la table de la branche) ne part pas ; il est écrit au journal court (« HORS DU RELAIS »). (h) EN VOL
  vaut pour TOUT passage long vivant de la branche, même lancé pour une autre demande : au pire, un envoi attend la
  fin de ce passage (jamais un envoi en double).
⑩ EFFET — Sans --a-blanc : pousse au dépôt public (publication par le fabricant de main, puis une demande par
  branche) ; avec --ranger, pousse un commit sur alimenter/journal du privé. Crée et retire des dossiers sous
  --travail.
⑪ TERMINAISON — Sort par sys.exit ; chaque commande est bornée (délais de PUBLIER_LES_VERSIONS_EN_ATTENTE et
  d'ETAT_DES_TRAVAUX) ; aucune attente active.
"""
import argparse
import importlib.util
import json
import os
import re
import sys
import time
import traceback
from datetime import datetime

ICI = os.path.dirname(os.path.abspath(__file__))


def _charger(nom, fichier):
    """Importe un programme voisin de ce fichier.

    ① RÔLE — Charger PUBLIER_LES_VERSIONS_EN_ATTENTE, ETAT_DES_TRAVAUX et LIVRER sans recopier une ligne (R-708).
    ② CONTEXTE D'APPEL — Le haut de ce module, deux fois ; `main` (le fabricant de main).
    ③ ENTRÉE — `nom` : le nom du module chargé · `fichier` : son chemin.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib.util.spec_from_file_location puis exec_module.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les deux voisins se chargent ainsi entre eux (charger_l_etat) : même manière.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le code de tête du module (définitions et constantes).
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur d'import.
      [sort: non]
    """
    spec = importlib.util.spec_from_file_location(nom, fichier)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P = _charger("publier_pour_alimenter", os.path.join(ICI, "PUBLIER_LES_VERSIONS_EN_ATTENTE.py"))
E = P.charger_l_etat()
L = _charger("livrer_pour_alimenter", os.path.join(ICI, "LIVRER.py"))   # codes_a_jouer et NOTE (R-708)

OK, ROUGE, IMPOSSIBLE, PLANTAGE = P.OK, P.ROUGE, P.IMPOSSIBLE, P.PLANTAGE
MOTIF_PAR_DEFAUT = r"^travail-r505-[A-Za-z0-9._-]+$"   # consigne du 28-11-2026 à 22h44 : branches dont la TABLE se joue
# Les autres travail-* (P.MOTIF_BRANCHE) jouent ce que leur note demande (demande de Jean-Luc du 09-12-2026 à 16h08).
# LES BRANCHES DE JEU (A-1559, décision de Jean-Luc du 19-12-2026 à 22h22 : lancer une stratégie d'une seule commande) :
# programmes/LANCER_UNE_STRATEGIE.py pousse « travail-jouer-<S>-<E>-tranches » depuis origin/main et y envoie lui-même
# ses tranches ; tirée de main, elle hérite de la note echanges/A_RELIRE.md de main, et ce programme y ferait jouer les
# codes de cette note, en prenant des places (risque §4.4 de la conception du 19-12-2026). Elles sont donc écartées.
# La forme (motif) vit dans CONTRATS_DES_FICHIERS.MOTIF_DES_BRANCHES_DE_JEU depuis le 20-12-2026 ; elle exige le préfixe
# ET le suffixe : « travail-shb1-tranches » (une vraie version en attente, 12-12-2026) reste
# examinée ; « travail-tranches-grille » aussi.
CONTRAT = _charger("contrats_pour_alimenter", os.path.join(ICI, "CONTRATS_DES_FICHIERS.py"))   # branche_de_jeu (R-708)


def branche_de_jeu(nom):
    """Rend vrai si `nom` est une branche de jeu du lanceur, que ce programme n'examine jamais.

    ① RÔLE — Écarter les branches où LANCER_UNE_STRATEGIE pose les données d'une stratégie jouée sur GitHub.
    ② CONTEXTE D'APPEL — `codes_de_la_branche`, les lecteurs de branches de ce programme.
    ③ ENTRÉE — `nom` : le nom court.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un booléen.
      [rend: 1]
    ⑥ TRAITEMENT — CONTRATS_DES_FICHIERS.branche_de_jeu, la seule reconnaissance (depuis le 20-12-2026).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Commentaire de MOTIF_DES_BRANCHES_DE_JEU dans CONTRATS_DES_FICHIERS.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return CONTRAT.branche_de_jeu(nom)
BRANCHE_DU_JOURNAL = "alimenter/journal"               # deux morceaux : jamais lue comme un résultat (*/<passage>/<code>)
FICHIER_DU_JOURNAL = "JOURNAL_COURT.txt"
LIGNES_GARDEES = 3000                                  # le journal court garde ses dernières lignes (≈ 10 jours)
ENVOYE, RESTE, RIEN_A_JOUER = "ENVOYÉ", "RESTE", "TOUT EST JOUÉ OU DEMANDÉ"
SANS_PLACE = "PAS DE PLACE"
# LE CIRCUIT DU SOIR ET LA CERTIFICATION PASSENT D'ABORD (A1 et A2 de la seconde relecture neuve, 28-11-2026 vers
# 23h50). Le circuit du soir public est réveillé à 18h07 Paris, été comme hiver (FAUT_IL_TOURNER.py, gabarit de
# circuit_du_soir.yml), avec un secours plus tard ; la certification de nuit passe vers 22h. Deux gardes : ① une pause
# de 17h50 à 18h50, heure de Paris (ZoneInfo : vraie l'hiver comme l'été), autour du réveil de 18h07, retard compris ;
# ② un passage de circuit_du_soir.yml OU de certifier_la_version.yml en file ou en cours → rien n'est envoyé (une
# PROPRIÉTÉ : elle suit les secours et les retards de GitHub, qu'aucune heure fixe ne suit). Les deux sont relues avant
# CHAQUE publication. Bornes de la pause en minutes depuis minuit : [début, fin).
PAUSE_DU_SOIR = (17 * 60 + 50, 18 * 60 + 50)
PASSAGES_LUS = "5"            # passages récents lus par fiche prioritaire (un passage vivant est parmi les derniers)


class Horloge:
    """Rend l'heure de Paris (heures, minutes) à chaque lecture.

    ① RÔLE — Une seule source de l'heure pour les gardes du soir, réglable par les épreuves.
    ② CONTEXTE D'APPEL — `main` (une Horloge par passage), `garde_du_soir`.
    ③ ENTRÉE — `reglage` : None (l'horloge réelle) ou « HH:MM[,HH:MM…] » (option --heure).
    ④ CONDITIONS D'ENTRÉE — Chaque valeur du réglage est « HH:MM ».
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — `lire` : sans réglage, datetime.now(Europe/Paris) ; avec, la valeur suivante de la liste, la
      dernière se répétant.
    ⑦ UNITÉ — Heures et minutes de Paris.
    ⑧ POURQUOI — A2 : l'heure se relit avant chaque publication ; une liste permet d'éprouver une heure qui change
      pendant le passage.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """

    def __init__(self, reglage):
        """Retient le réglage.

        ① RÔLE — Construire l'horloge.
        ② CONTEXTE D'APPEL — `main`, une fois par passage.
        ③ ENTRÉE — `self` : l'horloge · `reglage` : None ou « HH:MM[,HH:MM…] ».
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — Rien.
          [rend: rien]
        ⑥ TRAITEMENT — Coupe le réglage aux virgules, valeurs vides écartées.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — —
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — —
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        self.valeurs = [v for v in (reglage or "").split(",") if v]

    def lire(self):
        """Rend (heures, minutes) de Paris.

        ① RÔLE — Une lecture de l'heure.
        ② CONTEXTE D'APPEL — `en_pause`.
        ③ ENTRÉE — `self` : l'horloge.
        ④ CONDITIONS D'ENTRÉE — Chaque valeur du réglage est « HH:MM ».
        ⑤ SORTIE — DEUX valeurs : heures, minutes (entiers).
          [rend: 2]
        ⑥ TRAITEMENT — Sans réglage, datetime.now(Europe/Paris) ; avec, la valeur suivante, la dernière se répétant.
        ⑦ UNITÉ — Heure de Paris.
        ⑧ POURQUOI — A2 : une heure qui change pendant le passage doit pouvoir s'éprouver.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Consomme une valeur du réglage.
        ⑪ TERMINAISON — Rend la main.
          [sort: non]
        """
        if not self.valeurs:
            maintenant = datetime.now(P.PARIS)
            return maintenant.hour, maintenant.minute
        v = self.valeurs.pop(0) if len(self.valeurs) > 1 else self.valeurs[0]
        hh, mm = v.split(":")
        return int(hh), int(mm)


def en_pause(horloge):
    """Dit si l'heure de Paris est dans la pause du soir ; rend le motif, ou None.

    ① RÔLE — La garde ① du soir.
    ② CONTEXTE D'APPEL — `main`, au départ ; `garde_du_soir`, avant chaque publication.
    ③ ENTRÉE — `horloge` : une Horloge.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le motif (texte) ou None.
      [rend: 1]
    ⑥ TRAITEMENT — Une lecture de l'horloge, comparée à PAUSE_DU_SOIR.
    ⑦ UNITÉ — Minutes depuis minuit, heure de Paris.
    ⑧ POURQUOI — Voir le commentaire de PAUSE_DU_SOIR (A1).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Une lecture de l'horloge.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    hh, mm = horloge.lire()
    if PAUSE_DU_SOIR[0] <= hh * 60 + mm < PAUSE_DU_SOIR[1]:
        return f"PAUSE DU SOIR (17h50-18h50, Paris, lu {hh:02d}h{mm:02d})"
    return None


def passage_prioritaire(gh, public, fiches):
    """Dit si un passage d'une fiche prioritaire est en file ou en cours ; rend le motif, ou None.

    ① RÔLE — La garde ② du soir.
    ② CONTEXTE D'APPEL — `main`, au départ ; `garde_du_soir`.
    ③ ENTRÉE — `gh` · `public` : « propriétaire/nom » · `fiches` : noms de fichier (circuit_du_soir.yml, certifier_la_version.yml, lus sur le fabricant de main).
    ④ CONDITIONS D'ENTRÉE — gh authentifié en lecture des passages du public.
    ⑤ SORTIE — UNE valeur : le motif ou None.
      [rend: 1]
    ⑥ TRAITEMENT — Par fiche, « gh run list --workflow <fiche> --limit PASSAGES_LUS --json status » ; un statut autre que « completed » → motif.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A1 : une propriété plutôt qu'une heure ; elle suit les secours et les retards de GitHub.
    ⑨ CE QUI CLOCHE — Un passage vivant plus vieux que les PASSAGES_LUS derniers de sa fiche ne serait pas vu.
    ⑩ EFFET — Lance gh.
    ⑪ TERMINAISON — Rend la main ou lève P.Impossible (gh illisible : rien n'est envoyé) ; chaque gh est borné par ETAT_DES_TRAVAUX.commande.
      [sort: non]
    """
    for fiche in fiches:
        try:
            passages = json.loads(E.commande([gh, "run", "list", "-R", public, "--workflow", fiche, "--limit",
                                              PASSAGES_LUS, "--json", "status"]))
        except (ValueError, E.Impossible) as e:
            raise P.Impossible(f"passages de {fiche} illisibles : {e}")
        if any(x.get("status") != "completed" for x in passages):
            return f"passage de {fiche} en file ou en cours : il passe d'abord"
    return None


def garde_du_soir(horloge, gh, public, fiches):
    """Les deux gardes du soir, dans l'ordre ; rend le premier motif, ou None.

    ① RÔLE — Une seule question, posée avant chaque publication (A2).
    ② CONTEXTE D'APPEL — `main`, dans la boucle des publications.
    ③ ENTRÉE — `horloge`, `gh`, `public`, `fiches` : comme `en_pause` et `passage_prioritaire`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le motif ou None.
      [rend: 1]
    ⑥ TRAITEMENT — `en_pause`, puis `passage_prioritaire`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir le commentaire de PAUSE_DU_SOIR.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit l'horloge, lance gh.
    ⑪ TERMINAISON — Rend la main ou lève P.Impossible.
      [sort: non]
    """
    return en_pause(horloge) or passage_prioritaire(gh, public, fiches)


def places_de_l_alimentation(fabricant):
    """Rend le nombre de places que l'alimentation peut occuper, et les fiches des circuits longs.

    ① RÔLE — Dire « 18 » sans l'écrire : le lire sur le fabricant de main.
    ② CONTEXTE D'APPEL — `main`, une fois par passage ; les épreuves.
    ③ ENTRÉE — `fabricant` : le module du fabricant de main, chargé.
    ④ CONDITIONS D'ENTRÉE — Il porte PLACES_LONGUES et CIRCUITS_DU_GROUPE_LONG.
    ⑤ SORTIE — DEUX valeurs : le plafond (entier, places) · les noms de fichier des fiches longues (tuple).
      [rend: 2]
    ⑥ TRAITEMENT — Plafond = PLACES_LONGUES du fabricant (18 le 28-11-2026).
    ⑦ UNITÉ — Places.
    ⑧ POURQUOI — A-896 (Jean-Luc, 18-11-2026 à 12h25) : « une file unique de 18 places + 2 laissées libres au
      circuit du soir » ; les 2 places du soir et du relais sont HORS du réservoir (TACHES_EN_MEME_TEMPS_DU_COMPTE 20 −
      LARGEUR_DES_CIRCUITS_LONGS 18, A-888). Consigne du Chat du 28-11-2026 après la relecture : « le plafond passe à
      18 places longues (A-896) ». Un chiffre qui existe ailleurs ne se recopie pas (R-708).
    ⑨ CE QUI CLOCHE — Réservoir plein (18) + relais + ce circuit = 20 : le circuit du soir attendrait une machine
      (D5 de la relecture) ; d'où les gardes du soir (`garde_du_soir`).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return fabricant.PLACES_LONGUES, tuple(fabricant.CIRCUITS_DU_GROUPE_LONG)


def lire_une_demande(texte):
    """Lit un fichier de demande au format du relais ; rend (pointe, codes) d'une demande d'épreuves, sinon None.

    ① RÔLE — Savoir quelles épreuves une demande déjà déposée a demandées, et pour quelle pointe.
    ② CONTEXTE D'APPEL — `demandes_publiques`, une fois par fichier ; les épreuves.
    ③ ENTRÉE — `texte` : le contenu du fichier.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur (None : pas une demande d'épreuves, ou sans pointe) ou DEUX (la pointe de 40 caractères,
      l'ensemble des codes ; « toutes » y reste tel quel).
      [rend: 1 ou 2]
    ⑥ TRAITEMENT — Une clé par ligne « cle=valeur » ; lignes vides et « # » ignorées ; circuit=epreuve exigé ;
      pointe au motif du relais (40 hexadécimaux minuscules) ; epreuves coupées aux virgules.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le relais (FABRIQUER_LE_CIRCUIT_PUBLIC.py, RELAIS) lit ces mêmes clés ; une demande sans pointe ne
      vient que de main, hors du motif de ce programme.
    ⑨ CE QUI CLOCHE — Une demande que le relais a REFUSÉE (clé inconnue, a_blanc=oui) est lue quand même comme
      demandée : prudent (rien ne part deux fois), et dit au journal (« DEMANDÉE SANS RÉSULTAT »). Une demande
      « a_blanc=oui » n'a rien lancé : elle est écartée ici.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    cles = {}
    for ligne in texte.splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#") or "=" not in ligne:
            continue
        cle, _, valeur = ligne.partition("=")
        cles[cle.strip()] = valeur.strip()
    if cles.get("circuit") != "epreuve" or cles.get("a_blanc") == "oui":
        return None
    pointe = cles.get("pointe", "")
    if not re.fullmatch(r"[0-9a-f]{40}", pointe):
        return None
    return pointe, {c for c in cles.get("epreuves", "").split(",") if c}


def demandes_publiques(base, branches, journal):
    """Relève, sur les branches publiques nommées, toutes les demandes d'épreuves jamais déposées.

    ① RÔLE — La seconde preuve de « déjà joué » : ce qui a été demandé, pour quelle pointe exacte.
    ② CONTEXTE D'APPEL — `main`, une fois par passage.
    ③ ENTRÉE — `base` : le clone du public (branches en refs/remotes/origin/*) · `branches` : les noms à lire ·
      `journal` : le Journal de PUBLIER_LES_VERSIONS_EN_ATTENTE.
    ④ CONDITIONS D'ENTRÉE — Le clone porte les objets des branches (clone complet, comme le fait `main`).
    ⑤ SORTIE — UNE valeur : {pointe : ensemble des codes demandés (avec « toutes » s'il a été demandé)}.
      [rend: 1]
    ⑥ TRAITEMENT — Pour chaque branche présente au public : « git log --diff-filter=A --name-only -- demandes/ »
      (chaque fichier de demande AJOUTÉ, même s'il a disparu depuis de la pointe) ; chaque fichier lu dans le commit
      qui l'a ajouté, par `lire_une_demande`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une demande est un fichier ajouté seul dans son commit (règle du relais) : l'historique le garde
      même quand la publication suivante réécrit l'arbre.
    ⑨ CE QUI CLOCHE — L'historique d'une branche publique contient celui de main du public : ses demandes sont lues
      aussi (sans effet : leur pointe n'est pas celle d'une branche travail-r505-*).
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève P.Impossible (git illisible).
      [sort: non]
    """
    rendu = {}
    for branche in branches:
        ref = f"refs/remotes/origin/{branche}"
        if P.lancer(["git", "-C", base, "rev-parse", "-q", "--verify", ref], journal, tolere=True)[0] != 0:
            continue
        _, sortie = P.lancer(["git", "-C", base, "log", "--format=@%H", "--diff-filter=A", "--name-only", ref,
                              "--", "demandes/"], journal)
        commit = None
        for ligne in sortie.splitlines():
            if ligne.startswith("@"):
                commit = ligne[1:]
            elif ligne.strip() and commit:
                _, texte = P.lancer(["git", "-C", base, "show", f"{commit}:{ligne.strip()}"], journal)
                lue = lire_une_demande(texte)
                if lue:
                    rendu.setdefault(lue[0], set()).update(lue[1])
    return rendu


def deja_joue(code, pointe, pointes_du_meme_code, resultats, demandes, simples):
    """Dit si une épreuve a déjà un résultat, ou déjà une demande, pour cette pointe.

    ① RÔLE — Le contrôle « déjà joué » : il empêche d'envoyer deux fois la même épreuve sur la même pointe.
    ② CONTEXTE D'APPEL — `manquantes`, une fois par code ; les épreuves (dont le sabotage qui le neutralise).
    ③ ENTRÉE — `code` · `pointe` (40 caractères) · `pointes_du_meme_code` : la pointe et ses ancêtres qui portent le
      même code (ETAT_DES_TRAVAUX.meme_code) et ont des résultats · `resultats` : {pointe : {code : …}}
      (ETAT_DES_TRAVAUX.resultats_github) · `demandes` : {pointe : codes} (`demandes_publiques`) · `simples` : les
      codes que « toutes » joue.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — Vrai si le code a un résultat sur l'une des `pointes_du_meme_code`, ou si une demande pour CETTE
      pointe exacte le nomme (ou nomme « toutes » et le code en fait partie).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Consigne ② et ④ du 28-11-2026. Le « même code » ne vaut que pour les résultats : une demande sur une
      ancienne pointe est refusée par le circuit des épreuves dès que la pointe a bougé, elle ne prouve rien.
    ⑨ CE QUI CLOCHE — Un résultat rouge compte comme joué (la consigne dit « résultat », pas « vert »).
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if any(code in resultats.get(q, {}) for q in pointes_du_meme_code):
        return True
    demande = demandes.get(pointe, set())
    return code in demande or ("toutes" in demande and code in simples)


def manquantes(prive, pointe, codes, resultats, demandes, simples=None, vivante=False):
    """Rend, dans l'ordre de la table, les codes sans résultat ni demande pour cette pointe, et ceux demandés sans
    résultat.

    ① RÔLE — La liste des envois possibles d'une branche.
    ② CONTEXTE D'APPEL — `main`, une fois par branche examinée.
    ③ ENTRÉE — `prive` : le clone privé · `pointe` · `codes` : les codes à jouer (table, puis note) ·
      `resultats`, `demandes` : comme `deja_joue` · `simples` : les codes que « toutes » joue (None : `codes`) ·
      `vivante` : vrai si un passage long de la branche est en file ou en cours.
    ④ CONDITIONS D'ENTRÉE — La pointe est un commit du clone.
    ⑤ SORTIE — DEUX valeurs : la liste des codes à envoyer · la liste des codes demandés pour cette pointe et encore
      sans résultat.
      [rend: 2]
    ⑥ TRAITEMENT — Les ancêtres de la pointe (« git rev-list ») qui ont des résultats et le même code
      (ETAT_DES_TRAVAUX.meme_code) ; si `vivante`, les demandes des ancêtres de même code s'ajoutent à celles de la
      pointe (EN VOL : « LA NOTE POUSSÉE JUSTE APRÈS UN ENVOI », en-tête) ; puis `deja_joue` pour chaque code.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Seuls les ancêtres : un résultat d'une autre lignée ne dit rien de ce code-ci, et les comparer tous
      coûterait une différence git par pointe jouée (plus de 600 résultats le 28-11-2026).
    ⑨ CE QUI CLOCHE — Une branche réécrite (rebase) perd ses anciens résultats : tout est rejoué.
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ou lève E.Impossible.
      [sort: non]
    """
    ancetres = set(E.git(prive, "rev-list", pointe).split())
    memes = [q for q in resultats if q in ancetres and E.meme_code(prive, q, pointe)]
    simples = set(codes if simples is None else simples)
    vues = set(demandes.get(pointe, set()))
    if vivante:   # 09-12-2026 : un passage de la branche vit encore, une demande d'un ancêtre de même code est en vol
        for q in demandes:
            if q != pointe and q in ancetres and E.meme_code(prive, q, pointe):
                vues |= demandes[q]
    demandes = {pointe: vues}
    a_envoyer = [c for c in codes if not deja_joue(c, pointe, memes, resultats, demandes, simples)]
    en_vol = [c for c in codes if c not in a_envoyer and not any(c in resultats.get(q, {}) for q in memes)]
    return a_envoyer, en_vol


def choisir(candidats, libres):
    """Répartit les places libres entre les branches, la plus récente d'abord.

    ① RÔLE — Le cœur de la décision, sans rien lire : qui part maintenant, qui attend le passage suivant.
    ② CONTEXTE D'APPEL — `main` ; les épreuves (« plus de 16 demandées → 16 parties »).
    ③ ENTRÉE — `candidats` : liste de dicts {branche, pointe, heure (secondes Unix du commit de pointe), codes (à
      envoyer, ordre de la table)} · `libres` : places libres (entier, peut être négatif).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : la liste des envois [(branche, pointe, codes)] · {branche : nombre de codes laissés au
      passage suivant}.
      [rend: 2]
    ⑥ TRAITEMENT — Tri par heure décroissante (puis nom, pour un ordre stable) ; chaque branche prend
      min(ses codes, places restantes) codes, dans l'ordre de sa table ; le reste est compté.
    ⑦ UNITÉ — Places (un code = un job = une place).
    ⑧ POURQUOI — Consigne ③ du 28-11-2026 : « au plus les places libres […], la branche la plus récemment poussée
      d'abord ».
    ⑨ CE QUI CLOCHE — Une branche ancienne n'est servie que quand les récentes n'ont plus rien à jouer.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    restant = max(0, libres)
    envois, reste = [], {}
    for c in sorted(candidats, key=lambda x: (-x["heure"], x["branche"])):
        pris = c["codes"][:restant]
        if pris:
            envois.append((c["branche"], c["pointe"], pris))
            restant -= len(pris)
        if len(c["codes"]) > len(pris):
            reste[c["branche"]] = len(c["codes"]) - len(pris)
    return envois, reste


ATTENTE_DU_RELAIS_S = 3600      # une demande de moins d'une heure peut encore attendre le relais ou son passage


def demander_le_week_end(a, base, fabricant, jour, journal):
    """Dépose sur main la demande nommée de la semaine, qui joue tous les codes de R, tant qu'aucun passage ne l'a jouée.

    ① RÔLE — Donner chaque semaine un juge aux épreuves que la nuit ne joue pas.
    ② CONTEXTE D'APPEL — `main`, le samedi et le dimanche ; tests/EPREUVES_DU_WEEK_END_Mer_23-12-2026.py (D1, D4 à D6).
    ③ ENTRÉE — `a` : les options · `base` : le clone du public · `fabricant` : celui de main · `jour` · `journal`.
    ④ CONDITIONS D'ENTRÉE — `a.prive` est un clone entier, placé sur main ; les gardes du soir sont relues.
    ⑤ SORTIE — TROIS valeurs : la phrase du journal court · le nombre de codes envoyés · vrai s'il faut rougir.
      [rend: 3]
    ⑥ TRAITEMENT — ① le nom (JUGER_LE_WEEK_END) · ② un passage GitHub porte ce nom dans son titre, et il est vivant, annulé,
      ou a rendu au moins un RESULTAT.json sans refus au privé → déjà demandé, rien · ③ une demande de ce nom a moins d'ATTENTE_DU_RELAIS_S →
      attendre · ④ les codes de R ; un code que le relais public ne connaît pas → rien n'est demandé, rouge · ⑤ une demande
      pour tous, sans pointe (la pointe actuelle de main), déposée par P.deposer_la_demande.
    ⑦ UNITÉ — Des codes ; des secondes.
    ⑧ POURQUOI — Tous d'un coup, sans compter les places libres : les jobs attendent la leur (A-1619), et GitHub n'honore
      que quelques réveils par jour. ② regarde le SORT et non le dépôt : une demande refusée par le relais, ou un passage
      tombé avant de jouer (code public différent), brûlait la semaine (relecteur du 23-12-2026, M2).
    ⑨ CE QUI CLOCHE — Un refus qui dure est redemandé au plus une fois par heure, en rouge à chaque fois. Un passage annulé
      n'est pas renvoyé : le radar le dit, et une relance se dépose à la main, sous le même nom : une demande
      NEUVE, avec les codes du week-end calculés ce jour-là (`codes_de_r` de JUGER_LE_WEEK_END), jamais l'ancienne, dont
      la liste de codes est figée. Aucun programme ne compose cette demande : elle s'écrit à la main.
    ⑩ EFFET — Lance gh en lecture. Sauf à blanc, pousse un fichier de demande sur main du dépôt public.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    W = _charger("week_end_pour_alimenter", os.path.join(ICI, "JUGER_LE_WEEK_END.py"))
    nom = W.nom_de_la_semaine(jour)
    for p in json.loads(P.lancer([a.gh, "run", "list", "-R", a.public, "--workflow", os.path.basename(fabricant.CIRCUIT_EPREUVES),
                                  "--branch", "main", "--limit", "100", "--json", "databaseId,status,conclusion,displayTitle"],
                                 journal)[1]):
        if nom not in p["displayTitle"].split():
            continue
        # le circuit dépose toujours une branche, même quand l'épreuve n'a pas démarré (passage 50675046019 : huit branches,
        # aucun RESULTAT.json), et il écrit ce fichier même pour un refus avant lancement (clé « refus ») : seul un
        # RESULTAT.json sans refus prouve qu'une épreuve a été jouée
        refs = P.lancer(["git", "-C", a.prive, "for-each-ref", "--format=%(refname)",
                         f"{W.I.RL.BRANCHES_DES_RESULTATS}{p['databaseId']}"], journal)[1].split()
        if p["status"] != "completed" or p.get("conclusion") == "cancelled" or any(rendu[0] == 0 and not json.loads(rendu[1]).get("refus")
                for rendu in (P.lancer(["git", "-C", a.prive, "cat-file", "-p", f"{r}:{W.I.RL.DOSSIER_DES_RESULTATS}/{p['databaseId']}/"
                 f"{r.rsplit('/', 1)[1]}/RESULTAT.json"], journal, tolere=True) for r in refs)):
            return f"{nom} : déjà demandé, passage {p['databaseId']}", 0, False
    deja = P.lancer(["git", "-C", base, "log", "--format=%ct", "--diff-filter=A", "-S", "nom=" + nom, "refs/remotes/origin/main",
                     "--", "demandes/"], journal)[1].split()
    if deja and time.time() - int(deja[0]) < ATTENTE_DU_RELAIS_S:
        return f"{nom} : demande déposée, son passage est attendu", 0, False
    codes = sorted({c for v in W.codes_de_r(a.prive).values() for c in v})
    if not codes or a.a_blanc:
        return f"{nom} : {'à blanc, ' if codes else 'R est vide, '}rien n'est envoyé ({len(codes)} codes)", 0, False
    inconnus = set(codes) - set((P.codes_du_relais(a.fabricant_main, journal) or []) + P.tranches_du_relais(a.fabricant_main, journal))
    if inconnus:
        return f"{nom} : NON DEMANDÉ, inconnus du relais public : {', '.join(sorted(inconnus))}", 0, True
    texte = fabricant.texte_de_la_demande(codes, "", nom)
    clone = os.path.join(a.travail, "public_du_week_end")
    P.shutil.rmtree(clone, ignore_errors=True)
    try:
        url = P.lancer(["git", "-C", base, "remote", "get-url", "origin"], journal)[1].strip()
        tete = P.lancer(["git", "-C", base, "rev-parse", "refs/remotes/origin/main"], journal)[1].strip()
        P.lancer(["git", "clone", "-q", "--shared", "--no-checkout", base, clone], journal)
        P.lancer(["git", "-C", clone, "remote", "set-url", "origin", url], journal)
        P.lancer(["git", "-C", clone, "checkout", "-q", "--detach", tete], journal)
        action, motif = P.deposer_la_demande(clone, "main", codes, "", journal, texte)
    finally:
        P.shutil.rmtree(clone, ignore_errors=True)
    return (f"{nom} : {action} — {motif}" + (" ; REDEMANDÉ : aucun passage visible n'a rendu de résultat pour la demande précédente" if deja else ""),
            len(codes) if action == P.FAITE else 0, bool(deja) or action == P.ECHEC)


def codes_de_la_branche(prive, pointe, fabricant_main, travail, branche, journal):
    """Rend les codes d'épreuves longues que le relais publié pour cette branche connaîtra (simples, tranches), ou None.

    ① RÔLE — Lire « la liste » de la branche comme le relais la lira : par le fabricant de main, table de la branche.
    ② CONTEXTE D'APPEL — `main`, une fois par branche examinée.
    ③ ENTRÉE — `prive`, `pointe`, `fabricant_main`, `travail`, `branche`, `journal`.
    ④ CONDITIONS D'ENTRÉE — Celles de P.composer_le_fabricant.
    ⑤ SORTIE — UNE valeur (None : table absente ou refusée) ou DEUX (la liste des codes simples, ordre de la table ·
      la liste des codes de tranche, 09-12-2026).
      [rend: 1 ou 2]
    ⑥ TRAITEMENT — P.composer_le_fabricant (table de la branche) puis P.codes_du_relais et P.tranches_du_relais ; le
      dossier est retiré.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : c'est la liste que P.publier_la_branche filtrera ; la lire autrement divergerait.
    ⑨ CE QUI CLOCHE — Le fabricant composé est chargé deux fois par branche envoyée (ici, puis à la publication).
    ⑩ EFFET — Crée et retire un dossier sous `travail` ; lance un Python isolé.
    ⑪ TERMINAISON — Rend la main ou lève P.Impossible.
      [sort: non]
    """
    dossier = os.path.join(travail, "liste_" + branche)
    P.shutil.rmtree(dossier, ignore_errors=True)
    try:
        fabricant, posee = P.composer_le_fabricant(prive, pointe, fabricant_main, dossier, False, journal)
        simples = P.codes_du_relais(fabricant, journal) if posee else None
        return None if simples is None else (simples, P.tranches_du_relais(fabricant, journal))
    finally:
        P.shutil.rmtree(dossier, ignore_errors=True)


def codes_de_la_note(prive, pointe, fabricant, journal):
    """Rend ce que la note de la branche demande de jouer sur GitHub.

    ① RÔLE — Lire, à la pointe, la section « ÉPREUVES LONGUES A JOUER SUR GITHUB » de echanges/A_RELIRE.md.
    ② CONTEXTE D'APPEL — `main`, une fois par branche fraîche hors du motif de la table, et pour celles du motif.
    ③ ENTRÉE — `prive` : le clone privé · `pointe` · `fabricant` : le dictionnaire des constantes du fabricant de
      main, tel que L.constantes_du_fabricant le rend (clés lues par L.codes_a_jouer : forme_de_tranche, deplier)
      · `journal`.
    ④ CONDITIONS D'ENTRÉE — La pointe est un commit du clone.
    ⑤ SORTIE — DEUX valeurs : la liste des codes (ordre de la note, sans doublon) · la liste des noms sans code.
      [rend: 2]
    ⑥ TRAITEMENT — « git show pointe:echanges/A_RELIRE.md » et « git show pointe:tests/LANCEMENT_DES_EPREUVES.json »
      (absente ou illisible : table vide) ; puis L.codes_a_jouer(note, epreuves_longues, fabricant). Pas de
      note : deux listes vides.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Demande de Jean-Luc du 09-12-2026 à 16h08 ; R-708 : la section se lit comme INSTALLER et LIVRER la
      lisent, par leur fonction, jamais par une copie de leurs règles.
    ⑨ CE QUI CLOCHE — Un élément sur deux lignes n'est lu que par sa première (⑨ de L.codes_a_jouer). La table lue
      ici est celle de la branche ; le relais publié la relira par le fabricant de main (`codes_de_la_branche`) : un
      nom admis ici et refusé là ne part pas (« HORS DU RELAIS »). · Le dictionnaire `fabricant` est bâti par `main` avec les
      deux clés de L.constantes_du_fabricant recopiées (forme_de_tranche, deplier) : si LIVRER en ajoute une, `main`
      ne la donnera pas (12-12-2026, à verser au BACKLOG).
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ; chaque git borné (P.lancer).
      [sort: non]
    """
    code, note = P.lancer(["git", "-C", prive, "show", f"{pointe}:{L.NOTE}"], journal, tolere=True)
    if code != 0:
        return [], []
    code, texte = P.lancer(["git", "-C", prive, "show", f"{pointe}:{P.TABLE}"], journal, tolere=True)
    try:
        table = (json.loads(texte).get("epreuves_longues") if code == 0 else None) or {}
    except (ValueError, AttributeError):
        table = {}
    codes, sans, _ = L.codes_a_jouer(note, table if isinstance(table, dict) else {}, fabricant)
    return codes, sans


def ranger_le_journal(prive, lignes, journal, essais=3):
    """Ajoute les lignes du journal court au fichier de la branche alimenter/journal du dépôt privé, et pousse.

    ① RÔLE — Écrire au dépôt privé, et nulle part ailleurs, ce qu'a fait le passage.
    ② CONTEXTE D'APPEL — `main`, en fin de passage, avec --ranger.
    ③ ENTRÉE — `prive` : le clone privé · `lignes` : les lignes du passage · `journal` · `essais` : poussées tentées.
    ④ CONDITIONS D'ENTRÉE — Droit d'écriture au privé.
    ⑤ SORTIE — UNE valeur : vrai si la poussée a réussi.
      [rend: 1]
    ⑥ TRAITEMENT — Jusqu'à `essais` fois : fetch de la branche (absente : départ sans parent) ; ancien fichier lu,
      lignes ajoutées, dernières LIGNES_GARDEES gardées ; commit par la plomberie (index à part, aucun dossier de
      travail touché), parent = l'ancienne pointe ; poussée sans force.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Même manière que le pas « Ranger le journal » de publication_automatique.yml, mais dans un
      programme qu'une épreuve peut lancer (R-754). Sans force : deux passages ne s'écrasent jamais, le second
      refait son commit sur le premier.
    ⑨ CE QUI CLOCHE — Trois refus de suite : les lignes du passage sont perdues pour le dépôt privé (elles restent à
      l'écran et au fichier --journal-court) ; le code de sortie ne rougit pas pour autant (voir `main`).
    ⑩ EFFET — Écrit des objets git dans le clone privé ; pousse un commit sur alimenter/journal.
    ⑪ TERMINAISON — Rend la main ; chaque commande bornée.
      [sort: non]
    """
    ref = "refs/remotes/origin/" + BRANCHE_DU_JOURNAL
    index = os.path.join(prive, ".git", "index_alimenter")
    for _ in range(essais):
        P.lancer(["git", "-C", prive, "fetch", "-q", "origin",
                  f"+refs/heads/{BRANCHE_DU_JOURNAL}:{ref}"], journal, tolere=True)
        code, parent = P.lancer(["git", "-C", prive, "rev-parse", "-q", "--verify", ref], journal, tolere=True)
        parent = parent.strip() if code == 0 else ""
        ancien = ""
        if parent:
            c, ancien = P.lancer(["git", "-C", prive, "show", f"{parent}:{FICHIER_DU_JOURNAL}"], journal, tolere=True)
            ancien = ancien if c == 0 else ""
        texte = "\n".join((ancien.splitlines() + lignes)[-LIGNES_GARDEES:]) + "\n"
        chemin = os.path.join(prive, ".git", "journal_alimenter.txt")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte)
        env = dict(os.environ, GIT_INDEX_FILE=index)
        try:
            os.remove(index)
        except FileNotFoundError:
            pass
        blob = P.subprocess.run(["git", "-C", prive, "hash-object", "-w", chemin], capture_output=True, text=True,
                                timeout=P.DELAI_S).stdout.strip()
        P.subprocess.run(["git", "-C", prive, "update-index", "--add", "--cacheinfo",
                          f"100644,{blob},{FICHIER_DU_JOURNAL}"], env=env, capture_output=True, timeout=P.DELAI_S)
        arbre = P.subprocess.run(["git", "-C", prive, "write-tree"], env=env, capture_output=True, text=True,
                                 timeout=P.DELAI_S).stdout.strip()
        commit = P.subprocess.run(["git", "-C", prive, "-c", "user.name=alimenter-github",
                                   "-c", "user.email=alimenter-github@users.noreply.github.com", "commit-tree", arbre]
                                  + (["-p", parent] if parent else [])
                                  + ["-m", "journal court de l'alimentation de GitHub [skip ci]"],
                                  capture_output=True, text=True, timeout=P.DELAI_S).stdout.strip()
        if blob and arbre and commit and P.lancer(["git", "-C", prive, "push", "-q", "origin",
                                                   f"{commit}:refs/heads/{BRANCHE_DU_JOURNAL}"],
                                                  journal, tolere=True)[0] == 0:
            return True
    return False


def main():
    """Lit la ligne de commande, fait un passage, sort.

    ① RÔLE — Voir l'en-tête.
    ② CONTEXTE D'APPEL — La ligne de commande (le circuit, une épreuve, ou à la main).
    ③ ENTRÉE — Les options de l'en-tête.
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête.
    ⑤ SORTIE — Rien : sort du programme (0, 1, 2 ou 5).
      [rend: rien]
    ⑥ TRAITEMENT — Dans l'ordre : ⓪ de 17h50 à 18h50 (Paris, PAUSE_DU_SOIR) : une ligne, sortie 0, rien d'autre ;
      puis, le fabricant chargé, un passage du circuit du soir ou de la certification en file ou en cours : une ligne
      « ATTENTE », sortie 0 ; et les deux gardes (`garde_du_soir`) relues avant CHAQUE publication ;
      ① sources COMMUNES — fetch du privé (sauf --sans-fetch), fabricant de main chargé
      et contrôlé (P.controler_le_fabricant_de_main), clone ou fetch du public, sonde d'écriture à blanc (sauf
      --a-blanc), places occupées (E.passages_github, une liste par fiche longue), résultats (E.resultats_github), branches du motif et leurs
      pointes, demandes publiques ; une seule illisible → IMPOSSIBLE, rien n'est envoyé ; ② pour chaque branche :
      faits (P.relever_les_faits : base FILE-2, marque EN_COURS, code de main), fraîcheur (P.FRAICHEUR_S), codes de
      la table (branches du motif) puis ceux de la note (`codes_de_la_note`, toute travail-* fraîche), réduits aux
      codes que le relais connaît, `manquantes` (EN VOL si un passage long de la branche vit) ; ③ `choisir` ; ④ pour chaque envoi : P.publier_la_branche ; ⑤ journal court.
    ⑦ UNITÉ — Voir l'en-tête.
    ⑧ POURQUOI — Les sources communes d'abord, comme PUBLIER_LES_VERSIONS_EN_ATTENTE (N-46, N-89) : une panne
      commune ne se déguise jamais en échec d'une branche.
    ⑨ CE QUI CLOCHE — Voir l'en-tête. Un refus de ranger le journal ne rougit pas le passage : les envois sont faits,
      ils se lisent au public ; il est écrit à l'écran.
    ⑩ EFFET — Voir l'en-tête.
    ⑪ TERMINAISON — Sort du programme par sys.exit.
      [sort: oui]
    """
    p = argparse.ArgumentParser(description="Alimentation automatique de GitHub (épreuves longues des versions en attente).")
    p.add_argument("--prive", required=True)
    p.add_argument("--travail", required=True)
    p.add_argument("--public", default=P.PUBLIC_PAR_DEFAUT)
    p.add_argument("--depot-public", default=None)
    p.add_argument("--gh", default="gh")
    p.add_argument("--fabricant-main", default=os.path.join(ICI, os.path.basename(P.FABRICANT)))
    p.add_argument("--motif", default=MOTIF_PAR_DEFAUT)
    p.add_argument("--codes", default="")
    p.add_argument("--seulement", default="")
    p.add_argument("--places", type=int, default=None)
    p.add_argument("--journal", default=None)
    p.add_argument("--journal-court", default=None)
    p.add_argument("--ranger", action="store_true")
    p.add_argument("--sans-fetch", action="store_true")
    p.add_argument("--a-blanc", action="store_true")
    p.add_argument("--commit-file-2", default=P.COMMIT_FILE_2)
    p.add_argument("--heure", default=None)
    p.add_argument("--jour", default=None)   # AAAA-MM-JJ, réglage des épreuves
    a = p.parse_args()
    journal = P.Journal(a.journal)
    heure = datetime.now(P.PARIS).strftime("%Y-%m-%d %Hh%M")
    court, rouge, week_end = [], False, ""
    horloge = Horloge(a.heure)
    pause = en_pause(horloge)
    if pause:
        court.append(f"{heure} · {pause} : rien n'est lu ni envoyé")
        print(court[0], flush=True)
        if a.journal_court:
            with open(a.journal_court, "a", encoding="utf-8") as f:
                f.write(court[0] + "\n")
        sys.exit(OK)
    try:
        motif = re.compile(a.motif)
        restreints = [c for c in a.codes.split(",") if c]
        seulement = [b for b in a.seulement.split(",") if b]
        os.makedirs(a.travail, exist_ok=True)
        if not a.sans_fetch:
            P.lancer(["git", "-C", a.prive, "fetch", "-q", "--prune", "origin"], journal)
        fabricant = _charger("fabricant_de_main_pour_alimenter", a.fabricant_main)
        plafond, fiches_longues = places_de_l_alimentation(fabricant)
        prioritaires = (os.path.basename(fabricant.CIRCUIT_PUBLIC), os.path.basename(fabricant.CIRCUIT_CERTIFICATION))
        attente = passage_prioritaire(a.gh, a.public, prioritaires)
        if attente:
            court.append(f"{heure} · ATTENTE : {attente} ; rien n'est envoyé")
            print(court[-1], flush=True)
            _finir(a, court, journal)
            sys.exit(OK)
        if a.places is not None:
            plafond = a.places
        P.lancer(["git", "-C", a.prive, "cat-file", "-e", a.commit_file_2 + "^{commit}"], journal)
        P.controler_le_fabricant_de_main(a.fabricant_main, a.travail, journal)
        base = os.path.join(a.travail, "public_base")
        if not os.path.isdir(os.path.join(base, ".git")):
            P.lancer(["git", "clone", "-q", "--no-checkout", a.depot_public or f"https://github.com/{a.public}.git",
                      base], journal)
        else:
            P.lancer(["git", "-C", base, "fetch", "-q", "--prune", "origin"], journal)
        if not a.a_blanc:
            P.lancer(["git", "-C", base, "push", "--dry-run", "-q", "origin",
                      "refs/remotes/origin/main:refs/heads/" + P.SONDE_D_ECRITURE], journal)
        try:
            vivants, occupees = E.passages_github(a.gh, a.public, fiches_longues, par_fiche=True)
            resultats, _ = E.resultats_github(a.prive)
            refs = E.git(a.prive, "for-each-ref", "--format=%(refname:lstrip=3) %(objectname) %(committerdate:unix)",
                         "refs/remotes/origin/")
        except E.Impossible as e:
            raise P.Impossible(f"ETAT_DES_TRAVAUX : {e}")
        branches_vivantes = {v.get("branche") for v in vivants}
        # 12-12-2026 : codes_a_jouer attend depuis le 09-12-2026 (lot TRANCHES-GÉNÉRIQUES, commit 4bd72a8ad) le
        # dictionnaire du fabricant et non plus sa seule forme de tranche ; lui passer la forme (un texte) faisait
        # tomber chaque passage en PLANTAGE depuis le 10-12-2026 à 06h54 (« 'str' object has no attribute 'get' »).
        # Les deux clés sont celles que rend L.constantes_du_fabricant ; ce dictionnaire est bâti du fabricant déjà
        # chargé, car constantes_du_fabricant exige aussi les noms de circuits, que le faux fabricant de l'épreuve
        # n'a pas (écart R-708 consigné au ⑨ de codes_de_la_note).
        constantes = {"forme_de_tranche": getattr(fabricant, "FORME_D_UNE_TRANCHE", None),
                      "deplier": getattr(fabricant, "deplier_les_familles", None)}
        maintenant = int(time.time())
        branches, notes = [], {}
        for ligne in refs.splitlines():
            nom, pointe, date = ligne.split(" ")
            if not P.MOTIF_BRANCHE.match(nom) or branche_de_jeu(nom) or (seulement and nom not in seulement):
                continue
            if motif.match(nom):
                branches.append({"branche": nom, "pointe": pointe, "heure": int(date), "table": True})
            elif maintenant - int(date) <= P.FRAICHEUR_S:   # 09-12-2026 : toute travail-* fraîche dont la note demande
                notes[nom] = codes_de_la_note(a.prive, pointe, constantes, journal)
                if notes[nom][0] or notes[nom][1]:
                    branches.append({"branche": nom, "pointe": pointe, "heure": int(date), "table": False})
        if [b for b in seulement if b not in {x["branche"] for x in branches}]:
            raise P.Impossible("--seulement nomme une branche inconnue ou hors du motif")
        _, publiques = P.lancer(["git", "-C", base, "for-each-ref", "--format=%(refname:lstrip=3)",
                                 "refs/remotes/origin/"], journal)
        publiques = set(publiques.split())
        demandes = demandes_publiques(base, [b["branche"] for b in branches], journal)
        libres = plafond - occupees
        jour = datetime.strptime(a.jour, "%Y-%m-%d").date() if a.jour else datetime.now(P.PARIS).date()
        if jour.weekday() >= 5 and not seulement and not garde_du_soir(horloge, a.gh, a.public, prioritaires):
            try:
                week_end, n, rouge = demander_le_week_end(a, base, fabricant, jour, journal)
            except Exception as e:   # noqa: BLE001 — dit et rouge, sans priver les versions en attente
                journal.ecrire("WEEK-END :\n" + traceback.format_exc())
                week_end, n, rouge = f"ÉCHEC — {type(e).__name__}", 0, True
            libres -= n
        candidats, etats = [], {}
        for b in branches:
            branche, pointe = b["branche"], b["pointe"]
            try:
                faits = P.relever_les_faits(a.prive, {"branche": branche, "pointe": pointe, "heure": b["heure"]},
                                            a.fabricant_main, a.commit_file_2, journal)
                if not faits["base_file_2"]:
                    etats[branche] = (P.RIEN, "base sans FILE-2")
                elif faits["en_cours"]:
                    etats[branche] = (P.ATTENTE, "marque EN_COURS")
                elif maintenant - b["heure"] > P.FRAICHEUR_S:
                    etats[branche] = (P.RIEN, f"pointe de plus de {P.FRAICHEUR_S // 86400} jours")
                elif not faits["code_de_main"]:
                    etats[branche] = (P.ATTEND_INSTALLATION, "fabricant ou module du jeton différent de main (A-543)")
                else:
                    connus = codes_de_la_branche(a.prive, pointe, a.fabricant_main, a.travail, branche, journal)
                    if connus is None:
                        etats[branche] = (P.ATTEND_INSTALLATION, "table de la branche refusée par le fabricant de main")
                    else:
                        simples, tranches = connus
                        de_la_note, sans = notes.get(branche) or codes_de_la_note(a.prive, pointe, constantes, journal)
                        codes = list(simples) if b["table"] else []
                        codes += [c for c in de_la_note if c not in codes and (c in simples or c in tranches)]
                        hors = [c for c in de_la_note if c not in simples and c not in tranches] + list(sans)
                        if restreints:
                            codes = [c for c in codes if c in restreints]
                        a_envoyer, en_vol = manquantes(a.prive, pointe, codes, resultats, demandes, simples=simples,
                                                       vivante=branche in branches_vivantes)
                        motif_vol = (" ; DEMANDÉES SANS RÉSULTAT : " + ",".join(en_vol)) if en_vol else ""
                        motif_vol += (" ; HORS DU RELAIS : " + ",".join(hors)) if hors else ""
                        etats[branche] = (RIEN_A_JOUER, motif_vol.lstrip(" ;"))
                        if a_envoyer:
                            candidats.append(dict(b, codes=a_envoyer, en_vol=motif_vol))
            except (P.Impossible, E.Impossible) as e:
                etats[branche] = (P.ECHEC, "source de CETTE branche illisible : " + str(e))
        envois, reste = choisir(candidats, libres)
        par_branche = {c["branche"]: c for c in candidats}
        for c in candidats:
            if c["branche"] in reste:
                etats[c["branche"]] = (SANS_PLACE if c["branche"] not in {e[0] for e in envois} else RESTE,
                                       f"{reste[c['branche']]} épreuve(s) au passage suivant" + c["en_vol"])
        arret = None
        for branche, pointe, codes in envois:
            try:   # A2 : relue avant chaque publication ; illisible → plus rien n'est envoyé à ce passage
                arret = arret or garde_du_soir(horloge, a.gh, a.public, prioritaires)
            except P.Impossible as e:
                arret = "gardes du soir illisibles (" + str(e) + ")"
                rouge = True
            if arret:
                etats[branche] = (P.ATTENTE, arret + " ; au passage suivant")
                continue
            try:
                action, motif_court = P.publier_la_branche(a.prive, base, a.travail, branche, pointe, codes,
                                                           a.fabricant_main, a.a_blanc, journal)
            except P.Impossible as e:
                action, motif_court = P.ECHEC, "source de CETTE branche illisible : " + str(e)
            if action == P.FAITE:
                suite = f" ; {reste[branche]} au passage suivant" if branche in reste else ""
                etats[branche] = (ENVOYE, ",".join(codes) + f" ({len(codes)})" + suite + par_branche[branche]["en_vol"])
            else:
                etats[branche] = (action, motif_court)
        envoyes = sum(len(c) for br, _, c in envois if etats[br][0] == ENVOYE)
        court.append(f"{heure} · pointes vues {len(branches)} · places occupées {occupees}/{plafond} · libres "
                     f"{max(0, libres)} · épreuves envoyées {envoyes}{' (à blanc)' if a.a_blanc else ''}")
        pointes = {b["branche"]: b["pointe"] for b in branches}
        for branche in sorted(etats, key=lambda x: -next(b["heure"] for b in branches if b["branche"] == x)):
            action, motif_court = etats[branche]
            rouge = rouge or action in P.ROUGES
            court.append(f"  {branche} {pointes[branche][:9]} : {action}{' — ' + motif_court if motif_court else ''}")
            if branche in publiques:
                print(f"{branche} {pointes[branche][:9]} : {action}", flush=True)
        if week_end:
            court.append("  main, épreuves du week-end " + week_end)
        print(court[0], flush=True)
    except P.Impossible as e:
        journal.ecrire("IMPOSSIBLE : " + str(e))
        court.append(f"{heure} · IMPOSSIBLE — une source commune n'a pas pu être lue ; rien n'est envoyé")
        print(court[-1], flush=True)
        _finir(a, court, journal)
        sys.exit(IMPOSSIBLE)
    except Exception:  # PLANTAGE : jamais un verdict ; le détail ne va qu'au journal privé
        journal.ecrire("PLANTAGE :\n" + traceback.format_exc())
        court.append(f"{heure} · PLANTAGE — exception imprévue (détail au journal privé)")
        print(court[-1], flush=True)
        _finir(a, court, journal)
        sys.exit(PLANTAGE)
    _finir(a, court, journal)
    sys.exit(ROUGE if rouge else OK)


def _finir(a, court, journal):
    """Écrit le journal court au fichier demandé et, avec --ranger, au dépôt privé.

    ① RÔLE — Une seule fin pour les trois issues de `main` (verdict, IMPOSSIBLE, PLANTAGE).
    ② CONTEXTE D'APPEL — `main`, juste avant chaque sys.exit.
    ③ ENTRÉE — `a` : les options · `court` : les lignes · `journal`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — Ajout au fichier --journal-court ; avec --ranger et hors --a-blanc, `ranger_le_journal`, et une
      ligne à l'écran s'il échoue.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un passage IMPOSSIBLE ou PLANTÉ se lit au journal court comme les autres.
    ⑨ CE QUI CLOCHE — Le fichier --journal-court s'allonge sans fin (c'est un fichier de passage, sur la machine).
    ⑩ EFFET — Écrit un fichier ; pousse au privé (avec --ranger).
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if a.journal_court:
        with open(a.journal_court, "a", encoding="utf-8") as f:
            f.write("\n".join(court) + "\n")
    if a.ranger and not a.a_blanc and not ranger_le_journal(a.prive, court, journal):
        print("journal court : poussée au dépôt privé refusée 3 fois", flush=True)


if __name__ == "__main__":
    main()
