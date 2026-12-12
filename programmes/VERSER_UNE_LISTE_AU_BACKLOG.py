#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VERSER UNE LISTE D'ACTIONS AU BACKLOG — une action par ligne, numérotée par programme.

Simulation uniquement : ce programme range des actions de travail, il ne passe aucun ordre, réel ou fictif.

LE SENS EN TÊTE — Le 12-12-2026 à 13h46, Jean-Luc a décidé d'installer travail-objectif tout de suite et de réparer
juste après, en demandant : « Est-ce que tu es certain à 200% que toutes les réparations seront bien faites […] ou
c'est des paroles en l'air ? Je veux que ce soit professionnel et que tout soit fait au millimètre. » Les réparations
ont été écrites, numérotées A0, A1… E6, dans echanges/A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md. Une liste
hors du BACKLOG n'est lue par rien : le PILOTE est fabriqué depuis le tableau de la SECTION 0 du BACKLOG. Ce
programme fait l'action A0 de cette liste : il verse chaque ligne au tableau, sous un numéro A-n libre.

① RÔLE — Ajouter au tableau de la SECTION 0 de BACKLOG_DECISIONS.md une ligne par action d'une liste écrite en
  « ## BLOC X — titre » puis « X1. texte » et ses puces « - … », sans jamais réutiliser un numéro déjà pris.
② CONTEXTE D APPEL — À la main, depuis la racine d'une copie de travail du dépôt (jamais sur main directement) :
    python3 -B programmes/VERSER_UNE_LISTE_AU_BACKLOG.py <racine> [--liste <chemin>] [--premier <N>] [--essai]
  Par défaut la liste est echanges/A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md. `--premier N` impose le
  premier numéro (refusé s'il est déjà pris) ; `--essai` affiche les lignes sans rien écrire. Épreuves :
  tests/EPREUVES_DE_VERSER_UNE_LISTE_AU_BACKLOG_Sam_12-12-2026.py.
③ ENTRÉE — La racine d'un dépôt git qui porte BACKLOG_DECISIONS.md et la liste ; les branches
  refs/remotes/origin/* de ce dépôt, lues par `git grep`.
④ CONDITIONS D ENTRÉE — git dans le PATH ; Python 3.9+ (zoneinfo) ; le BACKLOG porte la ligne d'en-tête
  « | ID | Action | Statut·MAJ | … » suivie du tableau.
⑤ SORTIE — Une ligne par action (VERSÉE, DÉJÀ VERSÉE), puis « VERDICT ». UNE valeur : le code de sortie —
  0 fait (ou rien à faire : tout était déjà versé) · 2 refus, rien n'est écrit (numéro déjà pris, action déjà versée
  sur une autre branche mais pas ici, barre verticale dans un texte, liste ou tableau introuvable, git en échec).
⑥ TRAITEMENT — ① lire la liste · ② écarter les actions déjà versées ici (repère trouvé dans la colonne Origine) ·
  ③ refuser une action versée sur une autre branche et absente ici · ④ relever le plus haut numéro de ligne de
  tableau sur toutes les branches et dans le fichier de travail · ⑤ attribuer les numéros suivants, refuser tout
  numéro cité où que ce soit · ⑥ insérer les lignes à la fin du tableau, en une seule écriture.
⑦ UNITÉ — Des numéros d'action (entiers) ; des lignes de texte.
⑧ POURQUOI — Les numéros A-1401 à A-1431 se chevauchent sur quatre branches (relevé de la liste, action A0) :
  A-1414 désigne la troncature sur travail-pa2-troncature et une autre action sur travail-optimisable-gestes. Ce
  qu'un programme peut faire, un programme le fait (R-754) : il compte toutes les branches, une main en oublie.
⑨ CE QUI CLOCHE — Le plus haut numéro se lit sur les DÉBUTS de lignes de tableau (« | A-n | »), pas sur toute
  mention : le BACKLOG cite « A-999999 » dans le texte d'A-1014 comme exemple, et la commande « tout A-n cité »
  rendrait ce nombre. Une mention plus haute que tout numéro de ligne n'est donc pas un numéro pris ; elle n'est
  refusée que si l'on tombe exactement dessus. Les branches sont celles que le dernier `git fetch` a rapportées :
  une branche créée ailleurs depuis n'est pas vue. Les colonnes Responsable et Déclencheur sont déduites du titre
  du bloc, pas du texte de chaque action. Deux exécutions simultanées sur deux branches tireraient les mêmes
  numéros : rien ne les verrouille.
⑩ EFFET — Réécrit BACKLOG_DECISIONS.md de la racine (lignes ajoutées seulement, rien d'autre ne change), sauf
  avec `--essai` ou en cas de refus.
⑪ TERMINAISON — Rend un code de sortie ; un appel à git peut attendre le disque, aucun ne lit le réseau.
"""
import os
import re
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

LISTE_PAR_DEFAUT = "echanges/A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md"
BACKLOG = "BACKLOG_DECISIONS.md"
ENTETE_DU_TABLEAU = "| ID | Action | Statut·MAJ | Responsable | Origine | Déclencheur / échéance | Preuve (si close) ou renvoi |"
# A0 est l'action « verser cette liste » : ce programme la fait ; son critère se vérifie par son propre rejeu.
ACTIONS_EXCLUES = ("A0",)
SI_ON_LE_FAIT = ("la ligne de la liste du 12-12-2026 est tenue, close par une preuve (commit, épreuve verte, "
                 "décision écrite de Jean-Luc), jamais par une phrase.")
SI_ON_NE_LE_FAIT_PAS = ("elle reste une parole : Jean-Luc a demandé le 12-12-2026 à 13h46 « Je veux que ce soit "
                        "professionnel et que tout soit fait au millimètre ».")


class Refus(Exception):
    """Refus motivé : rien n'est écrit, le programme rend 2.

    ① RÔLE — Porter le motif d'un refus jusqu'à `main`.
    ② CONTEXTE D APPEL — Levée par les fonctions de ce programme.
    ③ ENTRÉE — Le motif, en français.
    ④ CONDITIONS D ENTRÉE — —
    ⑤ SORTIE — —
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un refus doit se distinguer d'une panne du programme (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
    """


def lire_la_liste(texte):
    """Rend les actions d'une liste « ## BLOC X — titre » / « X1. texte » / « - puce ».

    ① RÔLE — Découper la liste en actions, chacune avec son bloc.
    ② CONTEXTE D APPEL — `verser`, une fois.
    ③ ENTRÉE — `texte` : le contenu de la liste.
    ④ CONDITIONS D ENTRÉE — Une action ouvre sa ligne par une lettre majuscule, un nombre et un point.
    ⑤ SORTIE — UNE valeur : la liste, dans l'ordre du fichier, de dictionnaires {repere, bloc, texte}.
      [rend: 1]
    ⑥ TRAITEMENT — ① suivre le titre du bloc courant · ② ouvrir une action à chaque « X1. » · ③ lui rattacher les
      puces « - » qui suivent · ④ fermer à la ligne vide ou au titre suivant · ⑤ joindre les morceaux par « · ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La forme est celle de la liste du 12-12-2026 : les actions du bloc A portent des puces (raison,
      exemple, critère « Fait quand »), celles des blocs B à E tiennent en une ligne.
    ⑨ CE QUI CLOCHE — Une action écrite sur deux lignes sans puce perd sa seconde ligne (aucune dans la liste du
      12-12-2026). Les actions écartées par ACTIONS_EXCLUES sont retirées ici.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    actions, bloc, courante = [], "", None
    for ligne in texte.splitlines():
        m_bloc = re.match(r"^## (BLOC .*)$", ligne)
        m_act = re.match(r"^([A-Z]\d+)\. (.+)$", ligne)
        if m_bloc:
            bloc, courante = m_bloc.group(1).strip(), None
        elif m_act and bloc:
            courante = {"repere": m_act.group(1), "bloc": bloc, "morceaux": [m_act.group(2).strip()]}
            actions.append(courante)
        elif courante is not None and ligne.startswith("- "):
            courante["morceaux"].append(ligne[2:].strip())
        elif not ligne.strip() or ligne.startswith("#"):
            courante = None
    for a in actions:
        a["texte"] = " · ".join(a.pop("morceaux"))
    return [a for a in actions if a["repere"] not in ACTIONS_EXCLUES]


def renvoi_de_la_liste(texte):
    """Rend les numéros d'action que la liste dit servir, lus sur sa ligne « SERT : ».

    ① RÔLE — Donner la colonne « renvoi » de chaque ligne versée.
    ② CONTEXTE D APPEL — `verser`, une fois.
    ③ ENTRÉE — `texte` : le contenu de la liste.
    ④ CONDITIONS D ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « A-1378 » (les numéros joints par « · »), ou « — » sans ligne SERT.
      [rend: 1]
    ⑥ TRAITEMENT — Chercher la première ligne qui commence par « SERT : » et en relever les A-n.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une action versée garde son lien avec l'action qui l'a fait naître (A-1378 : installer
      travail-objectif).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    m = re.search(r"(?m)^SERT : (.*)$", texte)
    if not m:
        return "—"
    numeros = []
    for n in re.findall(r"A-\d+", m.group(1)):
        if n not in numeros:
            numeros.append(n)
    return " · ".join(numeros) or "—"


def repere_dans_l_origine(nom_liste, repere):
    """Rend le repère écrit dans la colonne Origine, qui rend le versement rejouable sans doublon.

    ① RÔLE — Fabriquer la clé qui dit « cette action de cette liste est déjà versée ».
    ② CONTEXTE D APPEL — `verser` et `ligne_du_tableau`.
    ③ ENTRÉE — `nom_liste` : le nom du fichier de la liste · `repere` : « A1 », « D0 »…
    ④ CONDITIONS D ENTRÉE — —
    ⑤ SORTIE — UNE valeur : par exemple « A_FAIRE_APRES_L_INSTALLATION_DE_TRAVAIL-OBJECTIF.md, repère A1 (».
      [rend: 1]
    ⑥ TRAITEMENT — Joindre le nom et le repère ; la parenthèse ouvrante qui suit empêche « A1 » de se lire dans
      « A10 ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Relancé, le programme ne doit rien ajouter (épreuve V2).
    ⑨ CE QUI CLOCHE — Une ligne versée puis éditée à la main dans sa colonne Origine ne serait plus reconnue.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return f"{nom_liste}, repère {repere} ("


def ligne_du_tableau(numero, action, nom_liste, chemin_liste, renvoi, jour):
    """Rend la ligne de tableau, au format des 7 colonnes de la SECTION 0.

    ① RÔLE — Écrire une action de la liste comme une ligne du BACKLOG.
    ② CONTEXTE D APPEL — `verser`, une fois par action à verser.
    ③ ENTRÉE — `numero` : l'entier n de A-n · `action` : {repere, bloc, texte} · `nom_liste` et `chemin_liste` :
      le nom et le chemin relatif de la liste · `renvoi` : les A-n de la ligne SERT · `jour` : « 12/12 ».
    ④ CONDITIONS D ENTRÉE — Aucun texte ne porte de barre verticale (vérifié par `verser`).
    ⑤ SORTIE — UNE valeur : la ligne, sans retour à la ligne final.
      [rend: 1]
    ⑥ TRAITEMENT — ① EN BREF = le texte de tête de l'action ; SI ON LE FAIT et SI ON NE LE FAIT PAS communs,
      tirés du sens de la liste ; puis « — » et les puces · ② statut « À DÉCIDER » si le titre du bloc parle de
      DÉCISIONS, « À FAIRE » sinon · ③ origine = chemin, repère, date · ④ déclencheur = titre du bloc.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Depuis A-502, une ligne commence par ses trois éléments (verif_backlog.trois_elements, R-757
      proposée) ; les 7 colonnes sont celles de l'en-tête « | ID | Action | Statut·MAJ | … ».
    ⑨ CE QUI CLOCHE — Les deux éléments SI ON LE FAIT / SI ON NE LE FAIT PAS sont les mêmes pour toutes les
      lignes : ils disent l'enjeu de la liste, pas celui de chaque action. Le responsable est déduit du bloc.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    morceaux = action["texte"].split(" · ", 1)
    tete = morceaux[0]
    suite = morceaux[1] if len(morceaux) > 1 else ""
    texte = (f"**EN BREF** : {action['repere']} — {tete} **SI ON LE FAIT** : {SI_ON_LE_FAIT} "
             f"**SI ON NE LE FAIT PAS** : {SI_ON_NE_LE_FAIT_PAS} —" + (f" {suite}" if suite else " (rien de plus)"))
    decision = "DÉCISIONS" in action["bloc"].upper()
    statut = ("À DÉCIDER" if decision else "À FAIRE") + "·" + jour
    responsable = "Jean-Luc (décide) · Chat (propose)" if decision else "Chat (fait) · Cowork (relit)"
    dossier = os.path.dirname(chemin_liste)
    origine = ((dossier + "/" if dossier else "") + repere_dans_l_origine(nom_liste, action["repere"])
               + "liste du 12-12-2026, versée par programmes/VERSER_UNE_LISTE_AU_BACKLOG.py)")
    return (f"| A-{numero} | {texte} | {statut} | {responsable} | {origine} | {action['bloc']} | — · {renvoi} |")


def git(racine, *arguments):
    """Rend la sortie d'une commande git lancée dans la racine.

    ① RÔLE — Appeler git une fois.
    ② CONTEXTE D APPEL — `releve_des_branches`.
    ③ ENTRÉE — `racine` : le dossier du dépôt · `arguments` : les arguments de git.
    ④ CONDITIONS D ENTRÉE — git dans le PATH.
    ⑤ SORTIE — UNE valeur : la sortie standard, texte. `git grep` qui ne trouve rien (code 1) rend « ».
      [rend: 1]
    ⑥ TRAITEMENT — Lancer git ; code 0 → la sortie ; code 1 de grep → vide ; autre code → Refus.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un git en échec ne doit pas se lire « aucun numéro pris » (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun : git ne fait que lire.
    ⑪ TERMINAISON — Rend la main ou lève Refus ; git peut attendre le disque.
      [sort: non]
    """
    r = subprocess.run(["git", "-C", racine] + list(arguments), capture_output=True, text=True)
    if r.returncode == 0:
        return r.stdout
    if r.returncode == 1 and arguments and arguments[0] == "grep":
        return ""
    raise Refus(f"git {' '.join(arguments[:2])} a échoué (code {r.returncode}) : {r.stderr.strip()[:200]}")


def releve_des_branches(racine, cles):
    """Rend ce que le BACKLOG de chaque branche distante porte : numéros de ligne, numéros cités, repères versés.

    ① RÔLE — Lire une seule fois le BACKLOG de toutes les branches refs/remotes/origin/*.
    ② CONTEXTE D APPEL — `verser`, une fois.
    ③ ENTRÉE — `racine` : le dépôt · `cles` : les repères à chercher (voir `repere_dans_l_origine`).
    ④ CONDITIONS D ENTRÉE — git dans le PATH.
    ⑤ SORTIE — UNE valeur : un dictionnaire {"lignes": numéros de début de ligne « | A-n | », "cites": tous les n
      de « A-n » cités, "cles": {repère trouvé: première branche qui le porte}, "branches": nombre de branches,
      "versions": nombre de contenus distincts lus}.
      [rend: 1]
    ⑥ TRAITEMENT — ① demander à git l'objet BACKLOG_DECISIONS.md de chaque branche (`cat-file --batch-check`) ·
      ② ne lire qu'une fois chaque contenu distinct (`cat-file blob`) · ③ y relever lignes, citations et repères.
    ⑦ UNITÉ — Des numéros d'action (entiers).
    ⑧ POURQUOI — Les chevauchements A-1401 à A-1431 venaient de branches non regardées. Le 12-12-2026, 4 336
      références ne portent que 125 contenus distincts du BACKLOG : un `git grep` sur toutes les références
      rendait chaque ligne autant de fois que de branches, et la machine a tué le programme faute de mémoire
      (premier jet, mesuré le 12-12-2026 vers 16h50).
    ⑨ CE QUI CLOCHE — Ne voit que ce que le dernier `git fetch` a rapporté. Une branche sans BACKLOG est ignorée.
    ⑩ EFFET — Aucun : git ne fait que lire.
    ⑪ TERMINAISON — Rend la main ou lève Refus ; git peut attendre le disque.
      [sort: non]
    """
    refs = [r for r in git(racine, "for-each-ref", "--format=%(refname)", "refs/remotes/origin").split()
            if not r.endswith("/HEAD")]
    demande = "".join(f"{r}:{BACKLOG}\n" for r in refs)
    r = subprocess.run(["git", "-C", racine, "cat-file", "--batch-check"], input=demande,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise Refus(f"git cat-file --batch-check a échoué (code {r.returncode})")
    premiere_branche = {}
    for ref, ligne in zip(refs, r.stdout.splitlines()):
        morceaux = ligne.split()
        if len(morceaux) >= 2 and morceaux[1] == "blob":
            premiere_branche.setdefault(morceaux[0], ref)
    releve = {"lignes": set(), "cites": set(), "cles": {}, "branches": len(refs),
              "versions": len(premiere_branche)}
    for objet, ref in premiere_branche.items():
        texte = git(racine, "cat-file", "blob", objet)
        releve["lignes"] |= {int(n) for n in re.findall(r"(?m)^\| A-(\d+) \|", texte)}
        releve["cites"] |= {int(n) for n in re.findall(r"A-(\d+)", texte)}
        for cle in cles:
            if cle in texte:
                releve["cles"].setdefault(cle, ref)
    return releve


def controle_des_trois_elements():
    """Rend la fonction `trois_elements` de programmes/verif_backlog.py, importée sans lancer ce programme.

    ① RÔLE — Juger chaque ligne fabriquée avec le contrôle même du BACKLOG, pas une copie.
    ② CONTEXTE D APPEL — `verser`, une fois, avant toute écriture.
    ③ ENTRÉE — —
    ④ CONDITIONS D ENTRÉE — verif_backlog.py se trouve à côté de ce programme.
    ⑤ SORTIE — UNE valeur : la fonction, qui prend le texte de la deuxième case et rend True ou False.
      [rend: 1]
    ⑥ TRAITEMENT — Charger le module par son chemin ; son `main` n'est pas appelé (il est gardé par
      « if __name__ == "__main__" »), donc rien n'est écrit.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Deux implémentations d'une même chose divergent toujours (R-708). verif_backlog.py, LANCÉ,
      réécrit l'en-tête du BACKLOG (A-1435, ancienne action A4 de la liste) : seul l'import d'une fonction pure
      est fait ici.
    ⑨ CE QUI CLOCHE — L'import exécute le haut du module (constantes, date du jour) : s'il se mettait un jour à
      écrire au chargement, ce programme écrirait aussi.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; l'import peut lever.
      [sort: non]
    """
    import importlib.util
    ici = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location("verif_backlog_lu", os.path.join(ici, "verif_backlog.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.trois_elements


def verser(racine, liste_rel=LISTE_PAR_DEFAUT, premier=None, essai=False):
    """Verse la liste au BACKLOG de la racine et rend le bilan.

    ① RÔLE — Faire l'action A0 : une ligne de BACKLOG par action de la liste.
    ② CONTEXTE D APPEL — `main`, et les épreuves.
    ③ ENTRÉE — `racine` : le dépôt · `liste_rel` : le chemin relatif de la liste · `premier` : un premier
      numéro imposé, ou None · `essai` : True pour ne rien écrire.
    ④ CONDITIONS D ENTRÉE — Voir l'en-tête du fichier.
    ⑤ SORTIE — UNE valeur : la liste des messages (une ligne par action). Lève Refus, sans rien écrire, sur tout
      motif de refus.
      [rend: 1]
    ⑥ TRAITEMENT — Les six pas de l'en-tête du fichier.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir l'en-tête du fichier.
    ⑨ CE QUI CLOCHE — Voir l'en-tête du fichier.
    ⑩ EFFET — Réécrit BACKLOG_DECISIONS.md, sauf essai ou refus.
    ⑪ TERMINAISON — Rend la main ou lève Refus.
      [sort: non]
    """
    chemin_liste = os.path.join(racine, liste_rel)
    chemin_backlog = os.path.join(racine, BACKLOG)
    if not os.path.isfile(chemin_liste):
        raise Refus(f"liste introuvable : {liste_rel}")
    texte_liste = open(chemin_liste, encoding="utf-8").read()
    backlog = open(chemin_backlog, encoding="utf-8").read()
    nom_liste = os.path.basename(liste_rel)
    actions = lire_la_liste(texte_liste)
    if not actions:
        raise Refus(f"aucune action lue dans {liste_rel}")
    for a in actions:
        if "|" in a["texte"] or "|" in a["bloc"]:
            raise Refus(f"{a['repere']} porte une barre verticale : elle décalerait les colonnes du tableau")
    lignes = backlog.split("\n")
    if ENTETE_DU_TABLEAU not in lignes:
        raise Refus("en-tête du tableau de la SECTION 0 introuvable dans le BACKLOG")
    fin = lignes.index(ENTETE_DU_TABLEAU) + 1
    while fin < len(lignes) and lignes[fin].startswith("|"):
        fin += 1
    cles = {a["repere"]: repere_dans_l_origine(nom_liste, a["repere"]) for a in actions}
    releve = releve_des_branches(racine, list(cles.values()))
    messages, a_verser = [], []
    for a in actions:
        cle = cles[a["repere"]]
        if cle in backlog:
            messages.append(f"DÉJÀ VERSÉE  {a['repere']} (repère trouvé dans ce BACKLOG)")
            continue
        if cle in releve["cles"]:
            raise Refus(f"{a['repere']} est déjà versée sur {releve['cles'][cle]} mais pas ici : la reprendre de là-bas")
        a_verser.append(a)
    if not a_verser:
        return messages
    pris = {int(n) for n in re.findall(r"(?m)^\| A-(\d+) \|", backlog)} | releve["lignes"]
    cites = {int(n) for n in re.findall(r"A-(\d+)", backlog)} | releve["cites"]
    plus_haut = max(pris) if pris else 0
    depart = plus_haut + 1 if premier is None else premier
    numeros = list(range(depart, depart + len(a_verser)))
    for n in numeros:
        if n in pris or n in cites:
            raise Refus(f"le numéro A-{n} est déjà pris ou cité (plus haut numéro de ligne relevé : A-{plus_haut}, "
                        f"sur {releve['branches']} branches, {releve['versions']} versions du BACKLOG)")
    messages.append(f"RELEVÉ       plus haut numéro de ligne : A-{plus_haut} — {releve['branches']} branches, "
                    f"{releve['versions']} versions distinctes du BACKLOG, plus le fichier de travail")
    jour = datetime.now(ZoneInfo("Europe/Paris")).strftime("%d/%m")
    renvoi = renvoi_de_la_liste(texte_liste)
    nouvelles = [ligne_du_tableau(n, a, nom_liste, liste_rel, renvoi, jour) for n, a in zip(numeros, a_verser)]
    trois_elements = controle_des_trois_elements()
    for n, l in zip(numeros, nouvelles):
        if not trois_elements(l.split(" | ")[1]):
            raise Refus(f"A-{n} ne commence pas par ses trois éléments courts (verif_backlog.trois_elements)")
    for n, a in zip(numeros, a_verser):
        messages.append(f"VERSÉE       {a['repere']} → A-{n}")
    if not essai:
        lignes[fin:fin] = nouvelles
        open(chemin_backlog, "w", encoding="utf-8").write("\n".join(lignes))
    return messages


def main():
    """Lit la ligne de commande, verse, affiche le bilan et rend le code de sortie.

    ① RÔLE — Point d'entrée.
    ② CONTEXTE D APPEL — La ligne de commande (voir l'en-tête du fichier).
    ③ ENTRÉE — —
    ④ CONDITIONS D ENTRÉE — Un premier argument : la racine.
    ⑤ SORTIE — UNE valeur : 0 fait ou rien à faire · 2 refus ou ligne de commande fausse.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire les options · ② appeler `verser` · ③ afficher.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — —
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Celui de `verser`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    args = sys.argv[1:]
    if not args or args[0].startswith("--"):
        print(__doc__.split("\n\n")[0])
        print("VERDICT : REFUS — la racine manque")
        return 2
    racine, liste, premier, essai = args[0], LISTE_PAR_DEFAUT, None, "--essai" in args
    try:
        if "--liste" in args:
            liste = args[args.index("--liste") + 1]
        if "--premier" in args:
            premier = int(args[args.index("--premier") + 1])
        messages = verser(racine, liste, premier, essai)
    except (Refus, IndexError, ValueError) as e:
        print(f"VERDICT : REFUS — {e} — rien n'est écrit")
        return 2
    for m in messages:
        print(m)
    versees = sum(1 for m in messages if m.startswith("VERSÉE"))
    deja = sum(1 for m in messages if m.startswith("DÉJÀ VERSÉE"))
    print("VERDICT : " + ("ESSAI, rien n'est écrit" if essai else "fait") + f" — {versees} versée(s), {deja} déjà versée(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
