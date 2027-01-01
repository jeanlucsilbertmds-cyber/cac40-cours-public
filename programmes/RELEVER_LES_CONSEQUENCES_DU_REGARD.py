#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RELEVER_LES_CONSEQUENCES_DU_REGARD.py — Jeu 03-12-2026 (Paris). EN ESSAI · outil. Simulation uniquement : aucun
ordre réel.

LE SENS EN TÊTE. Regarder les années d'examen (les 30 %) n'est nuisible que parce qu'on risque ensuite de MODIFIER la
stratégie ou la méthode d'après ce qu'on a vu. La loi R-505 v2 (« CE QUE VEUT DIRE "NE PAS REGARDER" ») : « quand un
regard a eu lieu, on liste ses conséquences possibles (réglages de la fiche, liste des versions, choix de la version
jugée, règles de la méthode), on vérifie chacune par les dates du dépôt et du BACKLOG, et s'il n'y en a aucune on
efface les fichiers du regard et on repart de zéro ; s'il y en a, on annule la conséquence ou on exclut les années
vues ». Décision de Jean-Luc du 27-11-2026, 17h52-18h03 (A-1083) : « si on les regarde, on va faire un certain nombre
d'actions. Donc analyse […] regarde les conséquences […] et supprime ces conséquences » ; « il n'y a pas de
conséquence, donc […] efface-le et on repart de zéro ». Ce geste précise l'exception des années déjà regardées de la
version 1 de la loi (DÉL-D26) : « l'analyse des conséquences en est désormais la preuve écrite ».
Ce programme fait la partie mécanique : il LISTE, pour un regard daté, les commits du dépôt et les entrées du BACKLOG
POSTÉRIEURS qui touchent la fiche regardée ou la méthode, et marque chacun « CONSÉQUENCE POSSIBLE ». Il ne décide pas
si c'en est une, n'annule rien et n'efface rien : RIEN NE SE SUPPRIME SANS L'ACCORD DE JEAN-LUC (instructions §2).

USAGE
    python3 -B programmes/RELEVER_LES_CONSEQUENCES_DU_REGARD.py <clone git> --recu=<16 hex> [--branche=<réf>]
        [--backlog=<chemin>] [--aussi=ID,ID]
    python3 -B programmes/RELEVER_LES_CONSEQUENCES_DU_REGARD.py <clone git> --fiche=<ID> --moment=<AAAA-MM-JJTHH:MM+01:00>
        [--branche=<réf>] [--backlog=<chemin>] [--aussi=ID,ID]
    --recu : le nom d'une entrée PREENREGISTREMENT du registre des essais (le reçu du regard), lue sur la référence de
    suivi de la branche des regards (un « git fetch » préalable est à la charge de l'appelant) ; --branche : la branche
    dont l'histoire est lue (défaut HEAD) ; --backlog : défaut <clone>/BACKLOG_DECISIONS.md ; --aussi : d'autres
    identifiants à chercher (une lignée connue de l'appelant).

① RÔLE — Lister les conséquences POSSIBLES d'un regard sur les années d'examen, vérifiées par les dates du dépôt et du
  BACKLOG (ligne P-CONSEQUENCES-DU-REGARD de la grille R-505 v2).
② CONTEXTE D'APPEL — À la main (le Chat, Cowork), après qu'un regard a eu lieu ; l'épreuve du lot P
  (tests/EPREUVES_DU_LOT_P_Jeu_03-12-2026.py, cas P1 et P2).
③ ENTRÉE — Voir USAGE. Exemple réel : `--fiche=C5E10-OBS-V1 --moment=2026-10-30T00:00+01:00` sur le dépôt.
④ CONDITIONS D'ENTRÉE — Un clone git (l'histoire est lue) ; le BACKLOG lisible en UTF-8.
⑤ SORTIE — UNE valeur, le code : 0 AUCUNE conséquence possible (la loi dit alors d'effacer les fichiers du regard et
  de repartir de zéro — rien n'est effacé ici) · 1 au moins une conséquence possible, listée · 2 le relevé n'a pas pu
  se faire (R-734 : moment illisible, clone sans git, branche inconnue, BACKLOG illisible, reçu introuvable).
⑥ TRAITEMENT — ① le moment et les fiches : donnés, ou lus au reçu (`moment_et_fiches_du_recu`) · ② les commits
  postérieurs (`commits_posterieurs`) · ③ les entrées postérieures du BACKLOG (`entrees_posterieures_du_backlog`) ·
  ④ le relevé affiché, chaque élément marqué « CONSÉQUENCE POSSIBLE — à annuler, ou années vues à exclure (décision
  de Jean-Luc) ».
⑦ UNITÉ — Des dates : le moment à la minute, avec son décalage ; les dates du BACKLOG au jour.
⑧ POURQUOI — Le plan des 57 lignes (03-12-2026) : « rien ne relève les conséquences » ; le geste a été fait à la main
  le 27-11-2026 (A-1076 ③). « Ce qu'un programme peut faire, un programme le fait » (R-754).
⑨ CE QUI CLOCHE — ① Le programme sur-détecte exprès (le côté strict) : tout commit qui touche un fichier de décision
  mentionnant la fiche, toute entrée du BACKLOG qui la nomme avec une date postérieure ; c'est au lecteur de dire si
  c'est une conséquence. ② La lignée n'est pas lue (le registre des essais la tient : `lignee_de_la_fiche`) : seules la
  fiche, les versions d'un reçu d'envoi et les identifiants de --aussi sont cherchés — consigné pour le BACKLOG.
  ③ « git log --since » lit la date du COMMITTEUR, qu'un rebase change, et s'arrête au premier commit trop ancien dans
  l'ordre de l'histoire. ④ Une entrée du BACKLOG sans aucune date complète est listée « date illisible ». ⑤ Un
  identifiant est cherché avec une borne à GAUCHE seulement : « C5E10-OBS-V1 » trouve aussi « C5E10-OBS-V10 ».
⑩ EFFET — Lit ; lance git en lecture.
⑪ TERMINAISON — Sort avec 0, 1 ou 2 ; chaque appel à git est borné à 120 s : aucun appel ne peut ne pas revenir.
"""
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CONTRATS_DES_FICHIERS as C  # noqa: E402  les noms de fichiers vivent au contrat (R-708)
import JUGER_UNE_FICHE as J  # noqa: E402  le chemin du REGISTRE des règles y vit (R-708), lu, jamais recopié
import DECLARER_UNE_STRATEGIE as D  # noqa: E402  LA liste des programmes du juge, `programmes_du_juge` (R-708, A-1257)
import TENIR_LE_REGISTRE_DES_ESSAIS as T  # noqa: E402  la branche des regards et les reçus d'envoi y vivent (R-708)

BACKLOG = "BACKLOG_DECISIONS.md"
DELAI_GIT = 120
MARQUE = "CONSÉQUENCE POSSIBLE — à annuler, ou années vues à exclure (décision de Jean-Luc)"
# LES FICHIERS DE LA MÉTHODE (« règles de la méthode » de la loi) : la loi R-505 v2 (le dossier où elle a
# vécu avant le REGISTRE), le REGISTRE des règles, les programmes du juge (R-505 ① « la règle figée ») et le fichier des
# seuils que la porte pose par-dessus la loi. LES PROGRAMMES DU JUGE sont TOUS ceux que couvre l'empreinte du juge,
# relevés par LA MÊME fonction, `DECLARER_UNE_STRATEGIE.programmes_du_juge` (décision de Jean-Luc du 04-12-2026 à 20h20,
# A-1257 ; R-723 : une règle nouvelle traite dans le même geste chaque règle qu'elle touche ; superviseur R-759 du
# 04-12-2026, point ⑦) — avant, les trois racines seules : un commit sur MODULE_SHARPE_DEGONFLE après un regard
# n'était pas classé « règles de la méthode ». Calculés à l'appel, sur la racine lue (`fichiers_de_la_methode`).
# LE DOSSIER OÙ LA LOI A VÉCU AVANT LE REGISTRE, écrit en clair depuis le 01-01-2027 (A-1679) : il était déduit de l'adresse de
# la loi au contrat ; l'adresse menant au REGISTRE, le calcul rendait « / », et plus aucun commit de ce dossier ne comptait.
DOSSIER_DE_LA_LOI = "etudes/R505_V2/"


def fichiers_de_la_methode(racine):
    """Rend les fichiers de la méthode d'une racine : le REGISTRE des règles, les seuils en attente, et TOUS les
    programmes du juge.

    ① RÔLE — Le critère « règles de la méthode » de `commits_posterieurs`.
    ② CONTEXTE D'APPEL — `commits_posterieurs` ; l'épreuve EMPREINTE_DU_JUGE (E9).
    ③ ENTRÉE — `racine` : le clone lu.
    ④ CONDITIONS D'ENTRÉE — `programmes/` de la racine s'analyse (`programmes_du_juge`).
    ⑤ SORTIE — UNE valeur : un frozenset de chemins relatifs.
    [rend: 1]
    ⑥ TRAITEMENT — les deux fichiers de gouvernance, plus `DECLARER_UNE_STRATEGIE.programmes_du_juge(racine)`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Voir le commentaire au-dessus : une seule liste des programmes du juge (R-708, R-723).
    ⑨ CE QUI CLOCHE — La fermeture est celle de la racine AUJOURD'HUI, pas celle du jour du regard : un module sorti
      du juge depuis n'est plus compté (un module entré depuis l'est).
    ⑩ EFFET — Lit les programmes de la racine.
    ⑪ TERMINAISON — Rend la main, ou lève Impossible si la fermeture ne se calcule pas (R-734).
    [sort: non]"""
    try:
        juge = D.programmes_du_juge(racine)
    except (ValueError, OSError, SyntaxError) as e:
        raise Impossible("les programmes du juge ne se calculent pas (%s: %s)" % (type(e).__name__, e))
    return frozenset((J.REGISTRE_DES_REGLES.replace(os.sep, "/"), C.SEUILS_EN_ATTENTE_DU_REGISTRE) + tuple(juge))
# LES FICHIERS DE DÉCISION D'UNE FICHE (« réglages de la fiche, liste des versions, choix de la version jugée ») : tout
# fichier sous le dossier des données dont le chemin ou une ligne changée nomme la fiche, plus le module de son signal.
DOSSIER_DES_DONNEES = os.path.dirname(C.REGISTRE_DES_STRATEGIES) + "/"


class Impossible(Exception):
    """Le relevé n'a pas pu se faire (R-734) : `main` rend 2."""


def git(racine, *args):
    """Rend la sortie d'une commande git en lecture, ou lève Impossible.

    ① RÔLE — Lancer git en lecture sur le clone.
    ② CONTEXTE D'APPEL — toutes les fonctions qui lisent l'histoire.
    ③ ENTRÉE — `racine` ; `args` : la commande git.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le texte.
    [rend: 1]
    ⑥ TRAITEMENT — `git -C racine …`, borné ; code non nul → Impossible.
    ⑦ UNITÉ — secondes (délai).
    ⑧ POURQUOI — R-734 : un git qui échoue ne rend jamais « aucune conséquence ».
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — bornée à DELAI_GIT.
    [sort: non]
    """
    try:
        p = subprocess.run(["git", "-C", racine] + list(args), capture_output=True, text=True, timeout=DELAI_GIT)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Impossible("git %s : %s" % (args[0], e))
    if p.returncode != 0:
        raise Impossible("git %s : code %d — %s" % (args[0], p.returncode, p.stderr.strip()[:200]))
    return p.stdout


def lire_le_moment(texte):
    """Rend le moment du regard, un datetime AVEC son décalage, ou lève Impossible.

    ① RÔLE — Lire « AAAA-MM-JJTHH:MM[:SS]+HH:MM ».
    ② CONTEXTE D'APPEL — `main`, `moment_et_fiches_du_recu`.
    ③ ENTRÉE — `texte`. Exemple réel : « 2026-10-30T00:00+01:00 ».
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur.
    [rend: 1]
    ⑥ TRAITEMENT — `datetime.fromisoformat` ; sans décalage → Impossible.
    ⑦ UNITÉ — minute.
    ⑧ POURQUOI — sans décalage, une heure de Paris et une heure UTC se confondent d'une à deux heures.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    try:
        m = datetime.fromisoformat(texte)
    except (TypeError, ValueError):
        raise Impossible("moment du regard illisible : %r" % (texte,))
    if m.tzinfo is None:
        raise Impossible("moment du regard sans décalage horaire : %r" % (texte,))
    return m


def moment_et_fiches_du_recu(racine, nom):
    """Rend (moment, fiches) d'un reçu de regard lu sur la branche des regards.

    ① RÔLE — Dater un regard inscrit au registre des essais et dire quelles fiches il a regardées.
    ② CONTEXTE D'APPEL — `main`, option --recu.
    ③ ENTRÉE — `racine` : le clone ; `nom` : le nom de l'entrée, 16 caractères hexadécimaux, sans .json.
    ④ CONDITIONS D'ENTRÉE — la référence de suivi de la branche des regards est à jour (fetch de l'appelant).
    ⑤ SORTIE — DEUX valeurs : le moment (le PLUS TÔT de l'horodatage écrit dans l'entrée et de la date du commit qui
      l'a ajoutée) ; la liste des fiches (la fiche du reçu, puis les versions d'un reçu d'envoi).
      [rend: 2]
    ⑥ TRAITEMENT — ① `git show <suivi>:<dossier><nom>.json` · ② nature PREENREGISTREMENT exigée · ③ `git log
      --diff-filter=A` pour la date d'ajout · ④ `T.versions_d_un_recu_d_envoi` (R-708).
    ⑦ UNITÉ — minute.
    ⑧ POURQUOI — Le plus tôt des deux : le côté strict (une fenêtre plus large ne fait que lister plus).
    ⑨ CE QUI CLOCHE — Le reçu est lu tel quel ; son empreinte n'est pas recontrôlée ici (`T.lire_le_registre` le fait).
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — rend la main, ou lève Impossible.
      [sort: non]
    """
    if not re.fullmatch(r"[0-9a-f]{16}", nom or ""):
        raise Impossible("nom de reçu illisible : %r (16 caractères hexadécimaux)" % (nom,))
    suivi = T._depot_des_regards()[2]
    chemin = T.DOSSIER + nom + ".json"
    try:
        e = json.loads(git(racine, "show", "%s:%s" % (suivi, chemin)))
    except ValueError as x:
        raise Impossible("reçu %s illisible : %s" % (nom, x))
    if e.get("nature") != "PREENREGISTREMENT":
        raise Impossible("reçu %s : nature %r, PREENREGISTREMENT attendu" % (nom, e.get("nature")))
    dates = [lire_le_moment(e.get("horodatage_paris"))]
    ajout = git(racine, "log", "--format=%cI", "--diff-filter=A", suivi, "--", chemin).split()
    if not ajout:
        raise Impossible("commit d'ajout du reçu %s introuvable sur %s" % (nom, suivi))
    dates.append(lire_le_moment(ajout[-1]))
    fiches = [e.get("fiche_id")] + list(T.versions_d_un_recu_d_envoi(e) or ())
    return min(dates), [f for f in fiches if f]


def motif_des_identifiants(ids):
    """Rend l'expression régulière qui trouve l'un des identifiants, borné à gauche seulement (⑨ ⑤ de l'en-tête).

    ① RÔLE — Une seule façon de reconnaître une fiche dans un texte.
    ② CONTEXTE D'APPEL — `commits_posterieurs`, `entrees_posterieures_du_backlog`.
    ③ ENTRÉE — `ids` : liste non vide.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le motif (texte).
    [rend: 1]
    ⑥ TRAITEMENT — identifiants échappés, joints par « | », précédés d'une borne « ni lettre, ni chiffre, ni _ ni - ».
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — sans borne à gauche, « OBS-V1 » trouverait « C5E10-OBS-V1 ».
    ⑨ CE QUI CLOCHE — pas de borne à droite (voulu, côté strict).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    return r"(?<![A-Za-z0-9_-])(?:%s)" % "|".join(re.escape(i) for i in ids)


def modules_des_fiches(racine, ids):
    """Rend les chemins des modules de signal des fiches (case `module_signal` du registre des stratégies).

    ① RÔLE — Le code du signal d'une fiche est un de ses réglages : un commit qui le change est une conséquence
      possible.
    ② CONTEXTE D'APPEL — `consequences_du_regard`.
    ③ ENTRÉE — `racine`, `ids`.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un ensemble de chemins (vide si le registre manque).
    [rend: 1]
    ⑥ TRAITEMENT — lecture du registre par le contrat (`C.fiches_du_registre`, {identifiant : ligne} : la dernière
      ligne fait foi, n°83).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708 : une seule lecture du registre.
    ⑨ CE QUI CLOCHE — un registre absent rend un ensemble vide, sans alerte (les commits sur le registre lui-même
      restent cherchés).
    ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    chemin = os.path.join(racine, C.REGISTRE_DES_STRATEGIES)
    if not os.path.isfile(chemin):
        return set()
    fiches = C.fiches_du_registre(chemin)
    # par LA lecture du signal, celle du juge que la porte importe déjà (28-12-2026 ; R-708, SIGNAL_NOMME E7)
    return {J.JS.declaration_du_signal(fiches[i])[0] for i in ids if i in fiches} - {""}


def commits_posterieurs(racine, branche, moment, ids, modules=()):
    """Rend les commits de `branche` postérieurs au moment qui touchent la fiche ou la méthode.

    ① RÔLE — La vérification « par les dates du dépôt » de la loi.
    ② CONTEXTE D'APPEL — `consequences_du_regard`.
    ③ ENTRÉE — `racine` ; `branche` (exemple : « HEAD ») ; `moment` (datetime avec décalage) ; `ids` : les fiches ;
      `modules` : les modules de leur signal.
    ④ CONDITIONS D'ENTRÉE — un clone git.
    ⑤ SORTIE — UNE valeur : une liste de dictionnaires {commit, date, sujet, quoi, fichiers}, du plus récent au plus
      ancien ; `quoi` nomme les catégories touchées (« règles de la méthode », « fiche »).
      [rend: 1]
    ⑥ TRAITEMENT — ① `git log --since=<moment> --name-only` : un commit qui touche un fichier de la méthode
      (FICHIERS_DE_LA_METHODE, ou sous DOSSIER_DE_LA_LOI), un module des fiches, ou un fichier sous DOSSIER_DES_DONNEES
      dont le CHEMIN nomme une fiche · ② `git log --since -G<identifiants> -- <dossier des données>` : un commit dont
      une LIGNE changée sous les données nomme une fiche (expression POSIX étendue : sans borne, côté strict) · ③ l'union,
      dans l'ordre de l'histoire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — La loi nomme quatre conséquences : réglages de la fiche, liste des versions, choix de la version
      jugée (tous dans les données ou le code du signal), règles de la méthode.
    ⑨ CE QUI CLOCHE — ⑨ ③ de l'en-tête (date du committeur).
    ⑩ EFFET — lance git.
    ⑪ TERMINAISON — rend la main, ou lève Impossible.
      [sort: non]
    """
    motif = motif_des_identifiants(ids)
    FICHIERS_DE_LA_METHODE = fichiers_de_la_methode(racine)     # noqa: N806 — le nom que lit l'épreuve du lot P (P1)
    since = "--since=" + moment.isoformat()
    sortie = git(racine, "log", branche, since, "--format=@@%H%x09%cI%x09%s", "--name-only")
    commits, ordre = {}, []
    for bloc in sortie.split("@@")[1:]:
        lignes = bloc.strip("\n").split("\n")
        h, d, s = (lignes[0].split("\t", 2) + ["", ""])[:3]
        fichiers = [f for f in lignes[1:] if f]
        ordre.append(h)
        commits[h] = {"commit": h, "date": d, "sujet": s, "quoi": set(), "fichiers": fichiers}
        for f in fichiers:
            if f in FICHIERS_DE_LA_METHODE or f.startswith(DOSSIER_DE_LA_LOI):
                commits[h]["quoi"].add("règles de la méthode")
            if f in modules or (f.startswith(DOSSIER_DES_DONNEES) and re.search(motif, f)):
                commits[h]["quoi"].add("fiche")
    ere = "|".join(re.sub(r"([.\[\]()*+?{}|^$\\])", r"\\\1", i) for i in ids)   # -G lit une expression POSIX étendue
    for h in git(racine, "log", branche, since, "--format=%H", "-G" + ere, "--", DOSSIER_DES_DONNEES).split():
        if h in commits:
            commits[h]["quoi"].add("fiche")
    return [dict(commits[h], quoi=sorted(commits[h]["quoi"])) for h in ordre if commits[h]["quoi"]]


def dates_d_une_entree(texte):
    """Rend les dates complètes (« JJ-MM-AAAA » ou « JJ/MM/AAAA ») écrites dans un texte, en objets date.

    ① RÔLE — Dater une entrée du BACKLOG par ce qu'elle écrit.
    ② CONTEXTE D'APPEL — `entrees_posterieures_du_backlog`.
    ③ ENTRÉE — `texte`. Exemple réel (A-655) : « … du 31-10-2026 à 18h35 … ».
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : la liste des dates valides (une date impossible est ignorée).
    [rend: 1]
    ⑥ TRAITEMENT — motif JJ-MM-AAAA ou JJ/MM/AAAA, années 2000 à 2099.
    ⑦ UNITÉ — jour.
    ⑧ POURQUOI — une entrée reçoit des AJOUTS datés après son ouverture : sa date la plus récente dit si elle a pu
      bouger après le regard.
    ⑨ CE QUI CLOCHE — les dates abrégées (« 27/11 », « 27-11 18h06 ») sont ignorées (année inconnue).
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    r = []
    for j, m, a in re.findall(r"(?<!\d)(\d{2})[-/](\d{2})[-/](20\d{2})(?!\d)", texte):
        try:
            r.append(date(int(a), int(m), int(j)))
        except ValueError:
            pass
    return r


def entrees_posterieures_du_backlog(texte, moment, ids):
    """Rend les entrées du BACKLOG qui nomment une fiche et portent une date postérieure (ou aucune date lisible).

    ① RÔLE — La vérification « par les dates du BACKLOG » de la loi.
    ② CONTEXTE D'APPEL — `consequences_du_regard`.
    ③ ENTRÉE — `texte` : le BACKLOG entier ; `moment` ; `ids`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : une liste de dictionnaires {entree, date (AAAA-MM-JJ ou « date illisible »), extrait}.
      [rend: 1]
    ⑥ TRAITEMENT — chaque ligne de tableau « | <ID> | … » ; gardée si elle nomme une fiche (`motif_des_identifiants`)
      ET si sa date la plus récente est le jour du regard ou après, ou si elle n'en porte aucune.
    ⑦ UNITÉ — jour (le jour même du regard compte : côté strict).
    ⑧ POURQUOI — Une décision prise après le regard sur la fiche regardée peut en être une conséquence.
    ⑨ CE QUI CLOCHE — Voir ⑨ ④ de l'en-tête.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
      [sort: non]
    """
    motif = re.compile(motif_des_identifiants(ids))
    jour = moment.date()
    r = []
    for ligne in texte.splitlines():
        m = re.match(r"^\| *([A-ZÉ]+-[0-9A-Z]+) *\|", ligne)
        if not m or not motif.search(ligne):
            continue
        dates = dates_d_une_entree(ligne)
        if dates and max(dates) < jour:
            continue
        i = motif.search(ligne).start()
        r.append({"entree": m.group(1), "date": max(dates).isoformat() if dates else "date illisible",
                  "extrait": ligne[max(0, i - 80):i + 120].replace("\n", " ")})
    return r


def consequences_du_regard(racine, ids, moment, branche="HEAD", chemin_backlog=None):
    """Rend le relevé des conséquences possibles d'un regard : {commits, backlog}.

    ① RÔLE — Le relevé complet, en un appel.
    ② CONTEXTE D'APPEL — `main` ; l'épreuve du lot P (P1, P2).
    ③ ENTRÉE — `racine` (clone git) ; `ids` : liste non vide de fiches ; `moment` ; `branche` ; `chemin_backlog`
      (défaut <racine>/BACKLOG_DECISIONS.md).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : {"commits": […], "backlog": […]} ; deux listes vides = AUCUNE conséquence possible.
      [rend: 1]
    ⑥ TRAITEMENT — `modules_des_fiches`, `commits_posterieurs`, `entrees_posterieures_du_backlog`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — voir l'en-tête.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — lit ; lance git.
    ⑪ TERMINAISON — rend la main, ou lève Impossible (BACKLOG illisible, git en échec, aucune fiche).
      [sort: non]
    """
    if not ids:
        raise Impossible("aucune fiche à chercher")
    chemin_backlog = chemin_backlog or os.path.join(racine, BACKLOG)
    try:
        with open(chemin_backlog, encoding="utf-8") as fh:
            texte = fh.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Impossible("BACKLOG illisible (%s) : %s" % (chemin_backlog, e))
    return {"commits": commits_posterieurs(racine, branche, moment, ids, modules_des_fiches(racine, ids)),
            "backlog": entrees_posterieures_du_backlog(texte, moment, ids)}


def main(argv):
    """Rend le code de sortie (⑤ de l'en-tête).

    ① RÔLE — Lire la ligne de commande, relever, afficher.
    ② CONTEXTE D'APPEL — `__main__`.
    ③ ENTRÉE — `argv` (USAGE).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2.
    [rend: 1]
    ⑥ TRAITEMENT — options ; --recu XOR (--fiche et --moment) ; .git exigé ; relevé ; affichage, chaque élément
      marqué MARQUE ; toute panne imprévue rend 2 (R-734).
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — voir l'en-tête.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — affiche ; lance git.
    ⑪ TERMINAISON — rend la main.
    [sort: non]
    """
    pos = [a for a in argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv[1:] if a.startswith("--") and "=" in a)
    inconnues = [a for a in argv[1:] if a.startswith("--") and ("=" not in a or a[2:].split("=", 1)[0] not in
                                                                ("recu", "fiche", "moment", "branche", "backlog", "aussi"))]
    if len(pos) != 1 or inconnues or ("recu" in opts) == ("fiche" in opts or "moment" in opts):
        print(__doc__.split("① RÔLE")[0])
        return 2
    racine = os.path.abspath(pos[0])
    try:
        if not os.path.lexists(os.path.join(racine, ".git")):
            raise Impossible("%s n'est pas un clone git : les dates du dépôt ne se lisent pas" % racine)
        if "recu" in opts:
            moment, ids = moment_et_fiches_du_recu(racine, opts["recu"])
        else:
            if not opts.get("fiche") or not opts.get("moment"):
                raise Impossible("--fiche et --moment vont ensemble")
            moment, ids = lire_le_moment(opts["moment"]), [opts["fiche"]]
        ids += [i for i in opts.get("aussi", "").split(",") if i]
        git(racine, "rev-parse", "--verify", "--quiet", opts.get("branche", "HEAD") + "^{commit}")
        r = consequences_du_regard(racine, ids, moment, opts.get("branche", "HEAD"), opts.get("backlog"))
    except Impossible as e:
        print("RELEVÉ IMPOSSIBLE (R-734) : %s" % e)
        return 2
    except Exception as e:   # noqa: BLE001 — une panne imprévue n'est jamais « aucune conséquence » ni « 1 » (R-734)
        print("RELEVÉ IMPOSSIBLE (R-734) : panne %s : %s" % (type(e).__name__, e))
        return 2
    print("REGARD DU %s — fiches cherchées : %s" % (moment.isoformat(), ", ".join(ids)))
    for c in r["commits"]:
        print("%s · commit %s du %s (%s) : %s — fichiers : %s"
              % (MARQUE, c["commit"][:9], c["date"], " + ".join(c["quoi"]), c["sujet"][:120], ", ".join(c["fichiers"][:6])))
    for b in r["backlog"]:
        print("%s · BACKLOG %s (%s) : …%s…" % (MARQUE, b["entree"], b["date"], b["extrait"]))
    if not r["commits"] and not r["backlog"]:
        print("AUCUNE CONSÉQUENCE POSSIBLE TROUVÉE — la loi dit alors d'effacer les fichiers du regard et de repartir de "
              "zéro (A-1083) ; RIEN N'EST EFFACÉ ICI : l'effacement attend l'accord de Jean-Luc.")
        return 0
    print("%d commit(s) et %d entrée(s) du BACKLOG à examiner : pour chacune, la loi dit d'annuler la conséquence ou "
          "d'exclure les années vues (A-1083) — décision de Jean-Luc." % (len(r["commits"]), len(r["backlog"])))
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
