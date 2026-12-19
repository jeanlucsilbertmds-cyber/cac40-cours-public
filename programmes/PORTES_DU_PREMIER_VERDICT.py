#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PORTES_DU_PREMIER_VERDICT — les deux conditions que la loi R-505 v2 pose AVANT le premier verdict réel du juge.
Écrit le Jeu 10-12-2026 (Paris), branche travail-portes-du-premier-verdict (A-1371 ①). Simulation uniquement : aucun
ordre réel, jamais.

LE SENS EN TÊTE. Le juge refuse tout verdict tant qu'un critère décidé de la loi n'est pas branché (A-1067, Jean-Luc le
27-11-2026 à 13h25 : « si on fait tout ça et qu'à la fin, le circuit ne fonctionne pas […] ça n'a pas de sens »). Le
10-12-2026, il ne refusait plus que pour deux lignes de la grille donnees/GRILLE_R505_V2.csv, toutes deux de la forme
« avant le premier verdict réel, telle chose est vraie » :
  · E5-K-CALIBRAGE-VERT — « l'épreuve EssaisRessemblance (calibrage du compte des essais k) est verte » (A-1349, décision
    de Jean-Luc du 05-12-2026 à 23h47 : « Oui et tu notes toutes les decisions en autoportant… » ; A-1057, A-1082). Le
    nombre d'essais k entre dans la correction pour essais multiples du Sharpe dégonflé : un k mal calibré fausse tout
    verdict. L'épreuve tourne sur GitHub (code CODE_DU_CALIBRAGE_DE_K du contrat) ; ce programme LIT son dernier
    résultat, il ne la rejoue pas.
  · P-BANC — « la méthode entière passe le banc des stratégies simulées, puis les experts et Cowork » (A-1094, décision
    de Jean-Luc du 27-11-2026 à 18h53 : « tu appelles les experts qu'il faut, tu fais challenger comme tu l'as proposé
    via Cowork […] pour s'assurer qu'on a bien un ensemble cohérent » ; A-1093, A-1095 ; banc « tricheurs » d'A-1379).
    Ce que « passer » veut dire en chiffres n'est écrit dans aucune décision : ce programme ne le juge donc pas ; il LIT
    un CONSTAT DATÉ (CONTRATS.DOSSIER_DES_CONSTATS_DU_BANC) où le Chat écrit, pour chacune des trois conditions (banc,
    experts, Cowork), si elle est remplie, d'où vient la preuve et qui l'atteste. Tant qu'une condition manque, la porte
    refuse en la nommant.
Ces deux fonctions transforment deux lignes DÉCIDÉ_NON_BRANCHÉ (qui refusaient par leur seul état) en deux contrôles
qui refusent par ce qu'ils lisent, et qui OUVRIRONT quand la condition sera vraie.

① RÔLE — Rendre la liste des raisons de refuser le premier verdict réel au titre de ces deux lignes ; vide = ouvert.
② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._refus_de_la_grille`, avant tout regard ; à la main :
  `python3 -B programmes/PORTES_DU_PREMIER_VERDICT.py [--racine D]` ; l'épreuve
  tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py.
③ ENTRÉE — La racine d'un clone git du dépôt (défaut : le parent de programmes/).
④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient une raison de refuser (R-734).
⑤ SORTIE — Le programme : UN code de sortie. 0 = les deux portes sont ouvertes ; 1 = au moins une raison de refuser
  (affichée) ; 3 = la ligne de commande est fausse.
⑥ TRAITEMENT — Voir `refus_du_calibrage`, `refus_du_banc`, `motifs_des_portes_du_premier_verdict` ; les chiffres d'un
  banc passent par UN seul test d'entrée, `_raison_contre_les_chiffres` (porte et affichage, R-708).
⑦ UNITÉ — Numéros de passage GitHub ; dates AAAA-MM-JJ_HHhMM (heure de Paris).
⑧ POURQUOI — Une décision notée n'est pas une décision exécutée (A-1067). Fermé par défaut : un résultat ou un
  constat introuvable, illisible ou incomplet refuse, jamais il n'ouvre (R-734) — y compris un chiffre NaN ou infini,
  que `json.load` accepte (superviseur R-759 du 10-12-2026, point 1).
⑨ CE QUI CLOCHE — (1) « Dernier résultat » se lit ici « parmi les passages joués sur le MÊME CODE que le code jugé
  (`meme_code_du_calibrage` : HEAD lui-même, ou un ancêtre dont seuls echanges/, archives/, le registre des travaux,
  BACKLOG_DECISIONS.md ou des fichiers déclarés écrits sur main par les robots ont changé depuis, sans exécutable, le
  fichier des cours n'ayant fait que grandir vers l'avant — A-1535, 19-12-2026), celui du commit le plus proche de HEAD ». Depuis le 12-12-2026 (A-1433, décision de
  Jean-Luc à 13h46 : « installe maintenant et répare juste après ») : avant, un ancêtre suffisait, même si du code
  avait changé depuis (R8-2 du RELU de Cowork du 12-12-2026 à 11h15). Conséquence : tout autre changement — un
  programme, une donnée qui n'est pas déclarée écrite par un robot, une séance du passé réécrite — referme la porte jusqu'à ce que
  l'épreuve soit rejouée sur le nouveau code. (2) Le constat du banc est écrit à la main par le Chat : ce programme vérifie sa
  FORME et sa complétude, pas la vérité de la preuve citée — c'est la relecture de Cowork. (3) L'ordre « le banc, PUIS
  les experts, PUIS Cowork » n'est pas vérifié : les trois sont exigées, dans n'importe quel ordre de remplissage.
⑩ EFFET — Lit des fichiers ; lance git en lecture.
⑪ TERMINAISON — `main` sort du programme ; les fonctions rendent la main. Un de mes appels peut-il ne pas revenir ?
  git est lancé sans délai par le lanceur du juge (`TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`, ⑨ « aucun délai posé ») :
  seulement des lectures locales, jamais le réseau.
"""
import json
import math
import os
import re
import sys
import types
from datetime import datetime
from zoneinfo import ZoneInfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import CONTRATS_DES_FICHIERS as C  # noqa: E402
import MODULE_JUGEMENT as MJ  # noqa: E402  la seule fourchette de Wilson numérique (`bornes_de_wilson`, R-708, A-1381)
import RESULTATS_DES_EPREUVES_LONGUES as RL  # noqa: E402  la lecture unique des RESULTAT.json (R-708)
import TENIR_LE_REGISTRE_DES_ESSAIS as TR  # noqa: E402  le lanceur git unique du juge (R-708)
# La seule définition de « le même code » (`meme_code`), celle de l'installation (R-708 ; A-1433, R8-2 du RELU de Cowork du
# 12-12-2026 à 11h15). Aucun cycle : INSTALLER n'importe ni ce module ni le juge. Effet mesuré le 12-12-2026 : la
# fermeture des imports du juge (`DECLARER_UNE_STRATEGIE.programmes_du_juge`, l'empreinte A-1257) passe de 42 à 47
# fichiers (INSTALLER, LIVRER, ETAT_DES_TRAVAUX, FABRIQUER_LE_CIRCUIT_PUBLIC, FORME_D_UN_JETON).
import INSTALLER as INS  # noqa: E402

LIGNE_DU_CALIBRAGE = "E5-K-CALIBRAGE-VERT"   # l'identifiant de sa ligne dans la grille, pour nommer le refus
LIGNE_DU_BANC = "P-BANC"
PARIS = ZoneInfo("Europe/Paris")              # l'heure des noms de constats (⑦ du programme)
FORMAT_DE_LA_DATE_D_UN_CONSTAT = "%Y-%m-%d_%Hh%M"   # la forme du groupe daté de CONTRATS.NOM_D_UN_CONSTAT_DU_BANC


def _git_du_juge(racine, *arguments):
    """Lance git dans `racine` par le lanceur unique du juge, et rend le résultat sous la forme qu'attend le lecteur.

    ① RÔLE — Adapter `TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git` (trois valeurs, octets) à la forme de `LIVRER.git`
      (un objet `returncode`, `stdout` texte), que lit `RESULTATS_DES_EPREUVES_LONGUES.resultats_d_une_epreuve`.
    ② CONTEXTE D'APPEL — `refus_du_calibrage`, comme git par défaut.
    ③ ENTRÉE — `racine` : le clone · `arguments` : les arguments de git.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un objet portant `returncode` (entier), `stdout` (texte UTF-8, caractères fautifs
      remplacés) et `stderr` (texte).
      [rend: 1]
    ⑥ TRAITEMENT — Appeler `lancer_git(racine, liste des arguments)` et emballer ses trois valeurs.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : le juge n'a qu'un lanceur git (environnement purgé de ses variables de lieu) ; le lecteur des
      résultats reçoit son git de l'appelant.
    ⑨ CE QUI CLOCHE — Aucun délai posé (⑨ de `lancer_git`).
    ⑩ EFFET — Lance git.
    ⑪ TERMINAISON — Rend la main ; git peut ne pas revenir (aucun délai).
      [sort: non]
    """
    code, sortie, erreur = TR.lancer_git(racine, list(arguments))
    return types.SimpleNamespace(returncode=code, stdout=sortie.decode("utf-8", "replace"), stderr=erreur)


def _refus(ligne, raison):
    """Écrit une raison de refus sous la forme commune des deux portes.

    ① RÔLE — Une seule forme pour toutes les raisons rendues ici.
    ② CONTEXTE D'APPEL — `refus_du_calibrage`, `refus_du_banc`, `motifs_des_portes_du_premier_verdict`.
    ③ ENTRÉE — `ligne` : l'identifiant de la ligne de la grille · `raison` : le texte.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : « <PREFIXE_DES_PORTES_DU_PREMIER_VERDICT><ligne> — <raison> ».
      [rend: 1]
    ⑥ TRAITEMENT — Assembler, sans retoucher `raison`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les épreuves qui lisent les raisons de la porte reconnaissent ces refus par le préfixe du contrat, et
      le test d'arrivée par l'identifiant de la ligne. Le séparateur des raisons du juge
      (C.SEPARATEUR_DES_RAISONS_DU_JUGE, « ; » entouré d'espaces) n'est PAS neutralisé ici : du 11-12-2026 (commit
      aa443b42e) au même jour, il l'était, chez ce seul producteur ; le superviseur R-759 a jugé cette réparation
      « RUSTINE, À REPRENDRE » (les fautes de la grille et les messages d'exception le portent aussi). Il l'est
      désormais UNE fois, sur toutes les raisons, par `JUGER_UNE_FICHE._refus_de_la_grille` (R-708).
    ⑨ CE QUI CLOCHE — Une raison rendue ici peut contenir le séparateur : tout autre lecteur que la porte du juge
      doit le savoir.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    return "%s%s — %s" % (C.PREFIXE_DES_PORTES_DU_PREMIER_VERDICT, ligne, raison)


def _refus_du_code_juge(racine):
    """Dit pourquoi le code de `racine` n'est PAS exactement le commit HEAD de son propre dépôt ; None s'il l'est.

    ① RÔLE — Garantir que « le code jugé », dont `refus_du_calibrage` cherche le dernier calibrage dans l'histoire, est
      bien le HEAD de la racine jugée et rien d'autre (superviseur R-759 du 10-12-2026, défauts BLOQUANTS 1 et 2).
    ② CONTEXTE D'APPEL — `refus_du_calibrage`, juste après la lecture de HEAD ; l'épreuve des portes (C8, C9).
    ③ ENTRÉE — `racine` : le dossier jugé.
    ④ CONDITIONS D'ENTRÉE — HEAD s'y lit déjà (sinon `refus_du_calibrage` a refusé avant).
    ⑤ SORTIE — UNE valeur : None (le code jugé EST HEAD) ou le texte de la raison de refuser.
      [rend: 1]
    ⑥ TRAITEMENT — ① `git rev-parse --show-toplevel` par le lanceur du juge (`TENIR_LE_REGISTRE_DES_ESSAIS.lancer_git`) :
      code non nul, sortie vide, ou sommet (chemin résolu, `os.path.realpath`) DIFFÉRENT de la racine (chemin résolu)
      → raison « pas le sommet » ; ② `JUGER_UNE_FICHE._arbre_de_travail_propre(racine)` — le seul test « arbre propre »
      du juge, réutilisé (R-708) — faux → raison « arbre de travail », suivie de la sienne, ses sauts de ligne
      remplacés par « · » (une raison tient sur une ligne) ; ③ sinon None.
    ⑦ UNITÉ — Des chemins.
    ⑧ POURQUOI — Défaut 1 : git REMONTE les dossiers ; une racine sans .git posée sous un autre dépôt faisait lire le
      HEAD de ce parent (mesuré par le superviseur : /tmp/sup_pv/parent/sous, la porte citait le HEAD 8e4169368ec8 du
      parent). Défaut 2 : seul HEAD était lu ; un fichier modifié et non commité était jugé sous un calibrage vert
      obtenu par un autre code. Fermé par défaut (R-734).
    ⑨ CE QUI CLOCHE — ① Le sommet se compare ici, par une lecture courte, et non par
      `BANC_DES_STRATEGIES_SIMULEES._lieu_git_de_la_racine` qui le lit déjà : importer le banc le ferait entrer dans
      la fermeture des imports du juge (l'empreinte du juge, A-1198 / A-1257) — deux lectures du même fait, à unifier
      (proposition au BACKLOG, note du 10-12-2026). ② `JUGER_UNE_FICHE` est importé DANS la fonction : il importe ce
      module à son chargement (import circulaire sinon) ; lancé à la main, ce programme charge donc le juge entier
      (environ 0,2 s). ③ Ces deux contrôles passent par le lanceur du juge, jamais par le `git` injecté de
      `refus_du_calibrage`. ④ Dans le juge, `_head_est_la_branche` a déjà exigé l'arbre propre : le second test est
      redondant là, utile à la main et à toute autre racine.
    ⑩ EFFET — Lance git en lecture (deux fois) ; importe JUGER_UNE_FICHE s'il ne l'est pas.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? git (aucun délai posé), lecture locale.
      [sort: non]
    """
    code, sortie, err = TR.lancer_git(racine, ["rev-parse", "--show-toplevel"])
    sommet = sortie.decode("utf-8", "replace").strip()
    if code != 0 or not sommet or os.path.realpath(sommet) != os.path.realpath(racine):
        return ("la racine jugée %s n'est pas le sommet de son dépôt git (sommet : %s ; git code %s%s) : HEAD et "
                "l'histoire lus seraient ceux d'un AUTRE dépôt" % (os.path.realpath(racine), sommet or "illisible",
                                                                   code, (" " + str(err).strip()[:120]).rstrip()))
    import JUGER_UNE_FICHE as JF  # noqa: E402  ici : JUGER_UNE_FICHE importe ce module (⑨ ②)
    propre, raison = JF._arbre_de_travail_propre(racine)
    if not propre:
        return "arbre de travail : %s — le code jugé n'est pas le commit HEAD" % raison.replace("\n", " · ")
    return None



def resultat_qui_fait_foi(racine, dans_l_histoire, git):
    """Désigne, parmi les résultats d'une épreuve joués sur l'histoire du code jugé, celui qui fait foi.

    ① RÔLE — Que la porte E5-K-CALIBRAGE-VERT juge le calibrage sur le code le PLUS PROCHE du code jugé, et non sur
      le passage lancé le plus tard.
    ② CONTEXTE D'APPEL — `refus_du_calibrage`, une fois ; l'épreuve
      tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py (C3, C11).
    ③ ENTRÉE — `racine` · `dans_l_histoire` : la liste des (numéro de passage, RESULTAT.json lu) dont le commit joué
      (« pointe_jouee ») est HEAD ou un ancêtre de HEAD · `git` : le lanceur git de l'appelant.
    ④ CONDITIONS D'ENTRÉE — La liste n'est pas vide ; chaque résultat porte un commit de 40 caractères.
    ⑤ SORTIE — UNE valeur : le couple (numéro du passage qui fait foi, son résultat), un élément de `dans_l_histoire`.
      [rend: 1]
    ⑥ TRAITEMENT — ① garder les commits joués qui ne sont l'ancêtre d'aucun autre commit joué de la liste (les plus
      proches de HEAD : un passage sur un descendant l'emporte sur un passage sur son ancêtre, quel que soit l'ordre de
      lancement) · ② pour chacun, le passage au plus grand numéro (à commit égal, le plus récent fait foi) · ③ s'il en
      reste plusieurs (deux branches fusionnées dans HEAD), un rouge l'emporte : le passage rouge au plus grand numéro,
      sinon le passage au plus grand numéro.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — PA-1 du relu préparatoire de Cowork (11-12-2026, IMPORTANT) : la porte prenait le plus grand NUMÉRO de
      passage parmi les commits de l'histoire ; le numéro dit QUAND le passage a été lancé, pas QUEL code il a joué.
      Scénario prouvé par Cowork : calibrage ROUGE sur HEAD (passage 11), puis relancé VERT sur un commit plus ancien
      (passage 12) → la porte prenait le 12 et s'ouvrait, alors que le code qui juge avait échoué. Or k (le nombre
      effectif d'essais calibré par l'épreuve EssaisRessemblance) entre dans le Sharpe dégonflé (contrôle 1) et dans
      le seuil 0,05 ÷ k (contrôle 2) : une porte ouverte à tort laisserait juger avec un k non prouvé. La règle de la
      porte (A-1371 ①, R-517 : « le calibrage de k est vert sur le code jugé ») reste la même ; seul l'ordre change.
      Fermé par défaut : entre deux branches, un rouge ferme.
    ⑨ CE QUI CLOCHE — La liste reçue ne porte plus que des passages joués sur le même code que HEAD
      (`INSTALLER.meme_code`, appliqué par `refus_du_calibrage` depuis le 12-12-2026, A-1433) : les deux définitions de
      « le même code » déclarées le 11-12-2026 par le superviseur R-759 n'en font plus qu'une (R-708). Cette fonction
      ne revérifie pas cette condition : appelée avec une autre liste, elle choisirait parmi des ancêtres quelconques.
    ⑩ EFFET — Lance git en lecture (`merge-base --is-ancestor`, une fois par paire de commits distincts).
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    pointes = sorted({res["pointe_jouee"] for _p, res in dans_l_histoire})
    proches = [p for p in pointes if not any(q != p and git(racine, "merge-base", "--is-ancestor", p, q).returncode == 0
                                             for q in pointes)]
    derniers = [max((x for x in dans_l_histoire if x[1]["pointe_jouee"] == p), key=lambda x: x[0]) for p in proches]
    rouges = [x for x in derniers if type(x[1].get("code_de_sortie")) is not int or x[1].get("code_de_sortie") != 0]
    return max(rouges or derniers, key=lambda x: x[0])


def _cours_reecrits(racine, avant, apres):
    """Rend la raison pour laquelle le fichier des cours n'a pas seulement GRANDI VERS L'AVANT d'`avant` à `apres` ; ""
    s'il a seulement grandi (ou n'a pas changé).

    ① RÔLE — Distinguer, dans le fichier des cours écrit sur main par les robots, les séances NOUVELLES (qui ne changent
      pas le calibrage de k) d'une RÉVISION du passé ou d'un rattrapage d'une séance ancienne (qui peuvent le changer).
    ② CONTEXTE D'APPEL — `meme_code_du_calibrage`, une fois par passage du calibrage joué sur un ancêtre de HEAD.
    ③ ENTRÉE — `racine` : le clone jugé · `avant` : le commit joué par le calibrage · `apres` : HEAD (40 caractères).
    ④ CONDITIONS D'ENTRÉE — Les deux commits sont connus du clone ; le fichier des cours existe sous `racine` (sinon
      `JUGE_DES_STRATEGIES.fichiers_de_cours` lève, et la porte refuse par son « except »).
    ⑤ SORTIE — UNE valeur : une phrase (non vide = le fichier a été réécrit, ou ne se lit pas) ou "".
      [rend: 1]
    ⑥ TRAITEMENT — ① le fichier des cours est celui que nomme `JUGE_DES_STRATEGIES.fichiers_de_cours` (le seul point de
      décision, R-708 ; donnees/cours_maitre.csv le 19-12-2026) · ② « git diff -U0 » de ce seul chemin ; vide → "" ·
      ③ une ligne RETIRÉE (« - ») → raison : une séance du passé a changé · ④ la plus grande date (2e colonne) du
      fichier à `avant` ; chaque ligne AJOUTÉE (« + ») doit porter une date AAAA-MM-JJ STRICTEMENT plus grande → sinon
      raison : une séance ancienne a été ajoutée · ⑤ git illisible, fichier absent à `avant` → raison.
    ⑦ UNITÉ — Dates AAAA-MM-JJ.
    ⑧ POURQUOI — A-1535, mesure du 19-12-2026 : le calibrage rejoue C5E10-OBS-V1 sur le fichier des cours du jour,
      mais BORNÉ par la période de sa fiche (2024-01-02 -> 2026-07-10, cac40_strategies.csv) et comparé à des chiffres
      figés (REFK : 407 séances, k 127,01 ± 5 %) ; la frontière 70/30 se calcule sur les seules séances dans ces bornes
      (`MODULE_JUGEMENT.frontiere_de_la_fiche`). Une séance PLUS RÉCENTE que tout le fichier ne change donc pas k. Une
      révision du passé, elle, peut le changer, et elle arrive : le commit 519cedd01 du 08-10-2026 a corrigé à la main
      la ligne AIR LIQUIDE du 2026-06-08, DANS la période de la fiche. Fermé par défaut : une telle réécriture rouvre
      l'épreuve, plutôt que de la croire encore valable.
    ⑨ CE QUI CLOCHE — Plus stricte que nécessaire : une révision HORS de la période de la fiche referme aussi la porte
      (la période n'est pas lue ici, pour ne pas recopier la lecture du juge). Les autres fichiers des robots ne sont
      pas lus : vérifié le 19-12-2026 par recherche de leurs noms, ni JOUER_LES_VERSIONS, ni JUGE_DES_STRATEGIES, ni
      MODULE_JUGEMENT, ni COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE ne les lisent, sauf claude_cours_nouveaux.csv, que le
      juge ne lit plus depuis A-442 (le maître seul) ; une recherche de noms ne prouve pas l'absence d'une lecture
      indirecte. Lit le fichier entier à `avant` (1,8 Mo le 19-12-2026).
    ⑩ EFFET — Lance git en lecture (LIVRER.git, comme `INSTALLER.meme_code`) ; importe JUGE_DES_STRATEGIES.
    ⑪ TERMINAISON — Rend la main. Un de mes appels peut-il ne pas revenir ? Seulement si git ne revient pas (borné par
      LIVRER.git).
      [sort: non]
    """
    import JUGE_DES_STRATEGIES as JS
    chemin = os.path.relpath(JS.fichiers_de_cours(racine)[0], racine).replace(os.sep, "/")
    d = INS.L.git(racine, "diff", "--no-renames", "-U0", avant, apres, "--", chemin)
    if d.returncode != 0:
        return "différence de %s illisible (git code %s)" % (chemin, d.returncode)
    ajouts, retraits = [], 0
    for ligne in d.stdout.splitlines():
        if ligne.startswith(("+++", "---")):
            continue
        if ligne.startswith("-"):
            retraits += 1
        elif ligne.startswith("+"):
            ajouts.append(ligne[1:])
    if retraits:
        return "%s : %d ligne(s) du passé retirée(s) ou changée(s) depuis %s" % (chemin, retraits, avant[:12])
    if not ajouts:
        return ""
    v = INS.L.git(racine, "show", "%s:%s" % (avant, chemin))
    if v.returncode != 0:
        return "%s illisible au commit joué %s" % (chemin, avant[:12])
    dates = [x.split(",")[1] for x in v.stdout.splitlines()[1:] if x.count(",") >= 1]
    dates = [x for x in dates if re.fullmatch(r"\d{4}-\d\d-\d\d", x)]
    if not dates:
        return "%s sans date lisible au commit joué %s" % (chemin, avant[:12])
    derniere = max(dates)
    for x in ajouts:
        champs = x.split(",")
        if len(champs) < 2 or not re.fullmatch(r"\d{4}-\d\d-\d\d", champs[1]) or champs[1] <= derniere:
            return "%s : ligne ajoutée qui n'est pas une séance nouvelle (dernière séance au commit joué : %s) : %s" % (
                chemin, derniere, x[:80])
    return ""


def meme_code_du_calibrage(racine, pointe, head):
    """Dit si le calibrage joué sur `pointe` vaut pour le code jugé `head` (porte E5-K-CALIBRAGE-VERT).

    ① RÔLE — La définition de « le même code » pour la porte du calibrage : celle de l'installation, élargie aux seuls
      fichiers que les robots écrivent sur main, sans que le fichier des cours ait été réécrit.
    ② CONTEXTE D'APPEL — `refus_du_calibrage`, pour chaque passage du calibrage dont le commit est lisible ;
      l'épreuve tests/EPREUVES_DES_PORTES_DU_PREMIER_VERDICT_Jeu_10-12-2026.py (C12 à C16).
    ③ ENTRÉE — `racine` : le clone jugé · `pointe` : « pointe_jouee » du RESULTAT.json · `head` : HEAD (40 caractères).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : vrai ou faux.
      [rend: 1]
    ⑥ TRAITEMENT — ① `INSTALLER.meme_code(racine, pointe, head)` (la règle d'A-1433 : égalité, ou ancêtre dont seuls
      echanges/, archives/ et le registre des travaux ont changé) vrai → vrai, sans lire le fichier des cours ·
      ② `INSTALLER.meme_code(racine, pointe, head, ecrits_sur_main=True)` : ancêtre dont les seuls changements sont des
      notes, NOTES_ECRITES_SUR_MAIN ou des fichiers déclarés écrits sur main par les robots
      (CONTRATS_DES_FICHIERS.ECRITS_SUR_MAIN_PAR_LES_ROBOTS), aucun exécutable (`code_entre`, la propriété unique,
      R-708) ; faux → faux · ③ sinon, vrai si le fichier des cours n'a fait que grandir vers l'avant (`_cours_reecrits`
      vide). L'ordre ① puis ② : C13 de l'épreuve (notes seules, dépôt sans fichier des cours) tombait en panne quand
      le fichier des cours était lu d'office.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — A-1535 (BACKLOG) : 50 des 54 passages de l'épreuve étaient périmés par les commits du circuit du soir.
      Mesuré le 19-12-2026 à 11h00 sur main d64dca64e : la porte refusait « aucun résultat … joué sur le même code »
      alors que le calibrage a été joué VERT au passage 50399002899 sur c754d5884 ; `code_entre(c754d5884, d64dca64e)`
      rend 56 chemins avec ecrits_sur_main faux (cours, signaux, PILOTE, rapports, certificats, journaux du circuit,
      tous déclarés écrits par les robots), 0 avec ecrits_sur_main vrai. Sans ce changement, une vraie stratégie ne
      pouvait JAMAIS recevoir de verdict sur main après une nuit. INSTALLER garde sa règle (ecrits_sur_main faux) :
      seule la porte change.
    ⑨ CE QUI CLOCHE — Le contenu des fichiers des robots autres que les cours n'est pas jugé (voir ⑨ de
      `_cours_reecrits`). Un fichier qu'on ajouterait à la liste des robots et que le calibrage lirait ne rouvrirait pas
      l'épreuve : la liste se tient dans CONTRATS_DES_FICHIERS, et c'est là qu'un tel ajout doit être pesé.
    ⑩ EFFET — Lance git en lecture.
    ⑪ TERMINAISON — Rend la main ; une panne de git (`LIVRER.Arret`) remonte à l'appelant, qui refuse.
      [sort: non]
    """
    if INS.meme_code(racine, pointe, head):                         # A-1433 : la règle de l'installation, inchangée
        return True
    if not INS.meme_code(racine, pointe, head, ecrits_sur_main=True):  # A-1535 : plus les fichiers des robots
        return False
    return not _cours_reecrits(racine, pointe, head)


def refus_du_calibrage(racine, git=None):
    """Rend les raisons de refuser le premier verdict au titre d'E5-K-CALIBRAGE-VERT ; [] si le calibrage de k est vert.

    ① RÔLE — Appliquer « avant le premier verdict réel, l'épreuve EssaisRessemblance (calibrage du compte des essais k)
      est verte » (A-1349, A-1057, A-1082 ; ligne E5-K-CALIBRAGE-VERT de la grille R-505 v2).
    ② CONTEXTE D'APPEL — `motifs_des_portes_du_premier_verdict` ; l'épreuve des portes (C1 à C6, sabotages).
    ③ ENTRÉE — `racine` : le clone git jugé · `git` : None (le lanceur du juge, `_git_du_juge`) ou une fonction de même
      forme (l'épreuve seule s'en sert).
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient une raison.
    ⑤ SORTIE — UNE valeur : une liste de phrases (au plus une) ; vide = le calibrage est vert.
      [rend: 1]
    ⑥ TRAITEMENT — ① HEAD lisible (`git rev-parse --verify HEAD^{commit}`), sinon refus ; ①bis le code jugé EST ce
      HEAD (`_refus_du_code_juge` : la racine est le sommet de son dépôt, l'arbre de travail est propre), sinon refus
      (superviseur R-759 du 10-12-2026, défauts 1 et 2) ; ② clone superficiel
      (`git rev-parse --is-shallow-repository` vaut « true ») → refus : l'histoire n'y est pas entière ; ③ lire chaque
      passage du code CONTRATS.CODE_DU_CALIBRAGE_DE_K (`RESULTATS_DES_EPREUVES_LONGUES.resultats_d_une_epreuve`) ;
      ④ garder ceux dont « pointe_jouee » (40 caractères hexadécimaux) porte le MÊME CODE que HEAD
      (`meme_code_du_calibrage` : égalité, ou ancêtre dont seuls des notes ou des fichiers écrits sur main par les
      robots ont changé depuis, sans exécutable, et dont le fichier des cours n'a fait que grandir ; A-1433, A-1535) ;
      ⑤ aucun → refus, qui compte les passages joués sur un ancêtre dont le code a
      changé depuis (`git merge-base --is-ancestor`) ; ⑥ le plus récent (numéro de passage le plus grand) fait foi : un résultat plus
      ancien vert ne rattrape pas un plus récent rouge (règle d'INSTALLER, ⑨ de `prouver_les_epreuves`) ; ⑦ un résultat
      PLUS RÉCENT que lui dont le commit ne se lit pas (RESULTAT.json illisible, pointe absente ou mal formée) → refus :
      il pourrait être le vrai dernier ; ⑧ « code_de_sortie » doit être l'ENTIER 0 (un « false » de JSON vaut 0 en
      Python et ne doit pas passer pour vert), sinon refus qui nomme passage, code et commit.
    ⑦ UNITÉ — Numéros de passage GitHub.
    ⑧ POURQUOI — Fermé par défaut (R-734). Pourquoi l'histoire du code jugé et non n'importe quelle branche : un
      calibrage vert sur une branche non fusionnée (mesuré le 10-12-2026 : les passages 48400512402 à 48588502945, verts,
      ont joué travail-essai-banc et travail-refk-dividendes) ne dit rien du code qui juge. Pourquoi les fichiers des
      robots ne périment plus le calibrage : A-1535, mesure du 19-12-2026 (⑧ de `meme_code_du_calibrage`).
    ⑨ CE QUI CLOCHE — Voir ⑨ (1) du programme : tout changement de code referme la porte. Les
      branches de résultat non récupérées dans le clone ne sont pas vues : elles font refuser (« aucun résultat »),
      jamais ouvrir. Le `git` injecté ne sert ni au ①bis (⑨ ③ de `_refus_du_code_juge`) ni au ④ :
      `meme_code_du_calibrage` lance git par `LIVRER.git`, et non par le lanceur du juge (`TENIR_LE_REGISTRE_DES_ESSAIS.
      lancer_git`, environnement purgé de ses variables de lieu) ; le ①bis a déjà vérifié, par ce lanceur, que la
      racine est le sommet de son dépôt. Une panne de `meme_code` (`LIVRER.Arret` : différence illisible) refuse.
    ⑩ EFFET — Lance git en lecture ; importe JUGER_UNE_FICHE (①bis).
    ⑪ TERMINAISON — Rend la main. Un de mes appels peut-il ne pas revenir ? Seulement si git ne revient pas.
      [sort: non]
    """
    git = git or _git_du_juge
    code = C.CODE_DU_CALIBRAGE_DE_K
    try:
        h = git(racine, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")
        head = h.stdout.strip()
        if h.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40}", head):
            return [_refus(LIGNE_DU_CALIBRAGE, "HEAD illisible dans %s (git code %s) : rien ne dit quel code est jugé"
                           % (racine, h.returncode))]
        lieu = _refus_du_code_juge(racine)
        if lieu is not None:
            return [_refus(LIGNE_DU_CALIBRAGE, lieu)]
        s = git(racine, "rev-parse", "--is-shallow-repository")
        if s.returncode != 0 or s.stdout.strip() != "false":
            return [_refus(LIGNE_DU_CALIBRAGE, "clone superficiel ou illisible (« %s ») : l'histoire du code jugé n'est "
                           "pas entière, le dernier résultat de %s ne peut pas être désigné" % (s.stdout.strip(), code))]
        passages = RL.resultats_d_une_epreuve(racine, code, git)
        dans_l_histoire, illisibles, perimes = [], [], []
        for passage, res in passages:
            pointe = res.get("pointe_jouee") if isinstance(res, dict) else None
            if not isinstance(pointe, str) or not re.fullmatch(r"[0-9a-f]{40}", pointe):
                illisibles.append(passage)
            elif meme_code_du_calibrage(racine, pointe, head):   # « le même code », A-1433 et A-1535 (R-708)
                dans_l_histoire.append((passage, res))
            elif git(racine, "merge-base", "--is-ancestor", pointe, head).returncode == 0:
                perimes.append(passage)
        if not dans_l_histoire:
            return [_refus(LIGNE_DU_CALIBRAGE, "aucun résultat GitHub de %s joué sur le même code que le code jugé "
                           "(HEAD %s ; %d passage(s) de ce code au dépôt, dont %d sur un ancêtre dont le code a changé "
                           "depuis : l'épreuve est à rejouer) : le calibrage de k n'est pas prouvé vert"
                           % (code, head[:12], len(passages), len(perimes)))]
        passage, res = resultat_qui_fait_foi(racine, dans_l_histoire, git)
        plus_recents = [p for p in illisibles if p > passage]
        if plus_recents:
            return [_refus(LIGNE_DU_CALIBRAGE, "résultat(s) de %s plus récent(s) que le passage %d, illisible(s) ou "
                           "sans commit joué : %s — le dernier résultat ne peut pas être désigné"
                           % (code, passage, ", ".join(str(p) for p in plus_recents)))]
        sortie = res.get("code_de_sortie")
        if type(sortie) is not int or sortie != 0:
            return [_refus(LIGNE_DU_CALIBRAGE, "résultat qui fait foi de %s (le plus proche du code jugé) : passage %d, code "
                           "de sortie %r, commit %s — pas vert" % (code, passage, sortie, res["pointe_jouee"][:12]))]
        return []
    except Exception as ex:  # noqa: BLE001 — fermé par défaut : une panne refuse, jamais elle n'ouvre
        return [_refus(LIGNE_DU_CALIBRAGE, "lecture impossible (%s) : %s" % (type(ex).__name__, ex))]


def _fini(x):
    """Dit si un nombre lu d'un constat est fini.

    ① RÔLE — Le test de finitude des chiffres d'un banc, pour `_raison_contre_les_chiffres`.
    ② CONTEXTE D'APPEL — `_raison_contre_les_chiffres`, pour chaque chiffre de type int ou float.
    ③ ENTRÉE — `x` : un int ou un float lu par `json.load`.
    ④ CONDITIONS D'ENTRÉE — `x` est un int ou un float (pas un booléen : l'appelant l'écarte).
    ⑤ SORTIE — UNE valeur : vrai si `math.isfinite(x)`, faux pour NaN, ±Infinity, ou un entier trop grand pour un
      float (`math.isfinite` lève alors OverflowError, mesuré le 10-12-2026 sur 10**400).
      [rend: 1]
    ⑥ TRAITEMENT — `math.isfinite`, OverflowError → faux.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 du 10-12-2026, point 1 : `json.load` accepte NaN et Infinity ; un entier géant ferait
      lever la fourchette de Wilson, et l'exception deviendrait un refus sans nom.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    try:
        return math.isfinite(x)
    except OverflowError:
        return False


def _raison_contre_les_chiffres(ch, banc):
    """Dit pourquoi les chiffres d'UN banc ne se lisent pas ; None s'ils se lisent. Le SEUL test d'entrée des chiffres.

    ① RÔLE — Le test d'entrée unique des chiffres d'un banc du constat P-BANC (R-708) : la porte
      (`_refus_des_chiffres_du_banc`) et l'affichage (`chiffres_du_banc`) l'appellent tous les deux.
    ② CONTEXTE D'APPEL — `_refus_des_chiffres_du_banc` (un refus nommé par banc) ; `chiffres_du_banc` (une ligne
      « chiffres absents ou illisibles » qui donne la raison) ; l'épreuve des portes (B8, B9, B10, W2).
    ③ ENTRÉE — `ch` : la valeur lue au constat pour un banc (n'importe quoi : None, un dictionnaire…) · `banc` : le nom
      du banc (une clé de CONTRATS.BANCS_DU_CONSTAT_DU_BANC, ex. « tricheurs »).
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : None (les chiffres attendus de ce banc se lisent) ou le texte de la raison, sans préfixe ni
      nom de banc.
      [rend: 1]
    ⑥ TRAITEMENT — Les chiffres ATTENDUS : CONTRATS.CHIFFRES_D_UN_BANC, plus CONTRATS.CHIFFRES_DES_VRAIES si `banc` est
      dans CONTRATS.BANCS_QUI_JOUENT_DES_VRAIES. Dans l'ordre, la première raison trouvée : ① `ch` n'est pas un
      dictionnaire → « chiffres absents » ; ② il manque un chiffre attendu → « chiffre(s) manquant(s) » qui les nomme ;
      ②bis un banc qui ne joue AUCUNE vraie stratégie porte un chiffre de CHIFFRES_DES_VRAIES (même nul) → « chiffre(s)
      de vraies stratégies sur un banc qui n'en joue aucune » qui les nomme ; ②ter (A-1477, 16-12-2026) `denominateur`
      différent de CONTRATS.DENOMINATEUR_DU_BANC[banc] (ou banc absent de cette table) → « dénominateur … contraire au
      contrat » ; ③ un chiffre attendu de
      type int ou float non fini (`_fini` : NaN, ±Infinity, entier trop grand) → « chiffre(s) non fini(s) » qui les
      nomme ; ④ `n` et `validees` : des ENTIERS (pas un booléen, pas 96.0), 1 ≤ n, 0 ≤ validees ≤ n ; ⑤ pour un banc
      qui joue des vraies stratégies seulement : `vraies_jugees` et `vraies_reconnues` des ENTIERS, 1 ≤ vraies_jugees,
      0 ≤ vraies_reconnues ≤ vraies_jugees ; ⑥ `borne_haute` un int ou un float (pas un booléen) et `reglage` un
      texte non vide ; ⑦ (A-1477 ①) `par_derive` — EXIGÉ (dans les attendus, donc « manquant » s'il n'y est pas) pour
      un banc de CONTRATS.BANCS_CHIFFRES_PAR_DERIVE, vérifié s'il est présent ailleurs — par
      `_raison_contre_les_derives` (forme, et le détail recompose le total) ; sinon None. Exemple réel (assemblage du banc des tricheurs, passage GitHub 48680599922, code
      932a19b92) : {« n » : 176, « validees » : 0, « borne_haute » : 0.0214, « reglage » : …} pour « tricheurs » → None.
    ⑦ UNITÉ — `n`, `validees`, `vraies_jugees`, `vraies_reconnues` : des comptes de stratégies ; `borne_haute` : une
      FRACTION.
    ⑧ POURQUOI — Trois points du superviseur R-759 du 10-12-2026 (verdict « DE FOND »), à fermer sur place :
      (point 1) `json.load` accepte NaN et Infinity, et `abs(haut − NaN) > tolérance` vaut faux : une borne écrite NaN
      ouvrait la porte (mesuré le 10-12-2026, épreuve B9 a, avant réparation : « rendu : [] (ouvert) ») — chaque
      chiffre lu doit être fini, sinon refus nommé ; (point 2) A-1381 — décision de Jean-Luc du Jeu 10-12-2026 à
      19h05 (BACKLOG, branche principale), à la question du Chat posée de 19h04 à 19h05 (« explique… », « Que ferait
      un expert ? », puis sa réponse « 1 ») ; le texte d'A-1381 : « Le taux de VRAIES stratégies reconnues est
      affiché SANS seuil : Jean-Luc le juge. » Le constat v2 ne portait pas ces chiffres ; ils sont désormais exigés
      (un chiffre manquant → refus nommé) et affichés, et AUCUN seuil ne porte sur eux ; vraies_jugees ≥ 1 parce
      qu'un taux sur zéro stratégie ne peut pas s'afficher ; (point 3) R-708, « deux implémentations d'une même
      chose divergent toujours » : `chiffres_du_banc` recopiait le test d'entrée de `_refus_des_chiffres_du_banc`
      (seulement n et validees) ; avec une borne NaN, l'affichage montrait « 0/96 » quand la porte devait refuser
      (épreuve W2 ①, rouge avant réparation). (point 4, 11-12-2026, défaut PC-4 du RELU PRÉPARATOIRE de Cowork,
      BLOQUANT selon A-1057) Le banc des tricheurs ne joue que des idées sans talent (A-1379 ③) : il n'a aucune vraie
      stratégie et n'écrit pas `vraies_jugees` ; les exiger de lui fermait la porte pour toujours, ou obligeait à
      inventer le chiffre ou à le recopier du banc ordinaire (R-708, R-728). Ce que chaque banc mesure est déclaré
      au contrat (BANCS_QUI_JOUENT_DES_VRAIES) ; un chiffre de vraies stratégies sur un banc qui n'en joue aucune est
      refusé, parce qu'il ne peut être qu'inventé ou recopié. (point 5, A-1477 — décision de Jean-Luc du Mer
      16-12-2026 à 12h25, « 1 », après l'objection B3 de l'expert neuf statisticien : « Au banc ordinaire B2, 8 idées
      sans talent seulement sont arrivées au juge. Avec 0 validée sur 8, la borne vaut 0,32 : la condition est
      inatteignable ») Le taux du banc ordinaire se compte sur TOUTES les idées sans talent essayées (filtres des
      70 % + juge), celui des tricheurs sur les seules arrivées au juge : le constat DÉCLARE son dénominateur, et la
      porte refuse celui qui ne suit pas le contrat — sans ce champ, un même « n » pouvait se lire des deux façons et
      rien ne disait laquelle ; le banc ordinaire porte aussi ses chiffres par dérive (le monde à forte tendance
      surtout : 1/32, borne haute 15,7 %, au banc B1 du passage GitHub 49736591481). (point 6, A-1481 — décision de
      Jean-Luc du Mer 16-12-2026 à 13h53, « 1 » à la question « Je retiens « les deux bancs doivent passer » ? »,
      après le défaut PB-1 du RELU de Cowork 2855b563) Le « banc ordinaire » est DEUX bancs nommés, « B1 » et « B2 » :
      rien ne disait lequel des deux donnait ses chiffres, et celui qui écrit le constat pouvait prendre le plus
      favorable ; les deux sont désormais exigés, chacun avec ses chiffres de vraies stratégies, son dénominateur
      « toutes les idées sans talent » et ses chiffres par dérive — ce test n'a pas changé : il lit ces listes au
      contrat (BANCS_QUI_JOUENT_DES_VRAIES, DENOMINATEUR_DU_BANC, BANCS_CHIFFRES_PAR_DERIVE).
    ⑨ CE QUI CLOCHE — ① Les chiffres sont crus : le rapport du banc qui les a comptés n'est pas relu (⑨ ③ de
      `_refus_des_chiffres_du_banc`). ② Une seule raison est rendue par banc, la première : un banc qui a deux défauts
      n'en montre qu'un. ③ Le texte de `reglage` n'est pas confronté au réglage en service. ④ Le dénominateur déclaré
      est cru : la porte vérifie le MOT, pas que `n` compte vraiment ce que le mot dit (la source et Cowork en répondent).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    joue_des_vraies = banc in C.BANCS_QUI_JOUENT_DES_VRAIES
    attendus = tuple(C.CHIFFRES_D_UN_BANC) + (tuple(C.CHIFFRES_DES_VRAIES) if joue_des_vraies else ())
    if banc in C.BANCS_CHIFFRES_PAR_DERIVE:        # A-1477 ① : les chiffres par type de marché, exigés
        attendus += (C.CHIFFRE_PAR_DERIVE,)
    if not isinstance(ch, dict):
        return "chiffres absents (attendu un dictionnaire portant %s, lu %s)" % (list(attendus), type(ch).__name__)
    manquent = [k for k in attendus if k not in ch]
    if manquent:
        return "chiffre(s) manquant(s) %s" % manquent
    en_trop = [k for k in C.CHIFFRES_DES_VRAIES if k in ch and not joue_des_vraies]
    if en_trop:
        return ("chiffre(s) de vraies stratégies %s sur un banc qui n'en joue aucune (il ne joue que des stratégies "
                "sans talent) : un tel chiffre ne peut être qu'inventé ou recopié d'un autre banc (R-708, R-728)"
                % en_trop)
    attendu_den = C.DENOMINATEUR_DU_BANC.get(banc)
    if attendu_den is None or ch["denominateur"] != attendu_den:
        return ("dénominateur %r contraire au contrat : attendu %r pour le banc « %s » "
                "(CONTRATS.DENOMINATEUR_DU_BANC, A-1477 du 16-12-2026) — un taux compté sur un autre dénominateur "
                "ne se compare pas au seuil" % (ch["denominateur"], attendu_den, banc))
    non_finis = [k for k in attendus if type(ch[k]) in (int, float) and not _fini(ch[k])]
    if non_finis:
        return "chiffre(s) non fini(s) (NaN, infini ou trop grand) %s : %s" % (
            non_finis, ", ".join("%s %r" % (k, ch[k]) for k in non_finis)[:200])
    n, v = ch["n"], ch["validees"]
    if not (type(n) is int and n >= 1 and type(v) is int and 0 <= v <= n):
        return "n %r et validees %r doivent être des entiers, 1 ≤ n et 0 ≤ validees ≤ n" % (n, v)
    j, r = ch.get("vraies_jugees"), ch.get("vraies_reconnues")
    if joue_des_vraies and not (type(j) is int and j >= 1 and type(r) is int and 0 <= r <= j):
        return ("vraies_jugees %r et vraies_reconnues %r doivent être des entiers, 1 ≤ vraies_jugees et "
                "0 ≤ vraies_reconnues ≤ vraies_jugees (A-1381 : leur taux est toujours affiché)" % (j, r))
    borne, reglage = ch["borne_haute"], ch["reglage"]
    if type(borne) not in (int, float) or not (isinstance(reglage, str) and reglage.strip()):
        return "borne_haute %r (un nombre attendu) ou reglage %r (un texte non vide attendu) manquant" % (borne, reglage)
    if C.CHIFFRE_PAR_DERIVE in ch:                 # exigé (attendus) pour B1 et B2, vérifié partout où il est
        raison = _raison_contre_les_derives(ch[C.CHIFFRE_PAR_DERIVE], n, v)
        if raison is not None:
            return raison
    return None


def _cle_de_derive(cle):
    """Lit une clé de dérive annuelle (« 0.06 ») ; None si elle ne se lit pas comme un nombre fini.

    ① RÔLE — Lire la dérive annuelle, écrite en texte, d'une entrée du chiffre `par_derive` d'un banc (A-1477 ①).
    ② CONTEXTE D'APPEL — `_raison_contre_les_derives` (le test) et `chiffres_du_banc` (le tri de l'affichage).
    ③ ENTRÉE — `cle` : une clé du dictionnaire `par_derive` lu au constat (un texte en JSON).
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la dérive en nombre (float), ou None si `cle` n'est pas un texte lisible comme un nombre fini.
      [rend: 1]
    ⑥ TRAITEMENT — `float(cle)` sur un texte seulement ; NaN et ±infini → None. Exemple : « 0.12 » → 0.12 ; « forte » → None.
    ⑦ UNITÉ — une dérive ANNUELLE en FRACTION (0,12 = 12 % par an de hausse moyenne du monde simulé).
    ⑧ POURQUOI — Les clés JSON sont toujours des textes ; un texte illisible ne dirait pas de quel marché il s'agit.
    ⑨ CE QUI CLOCHE — Deux textes d'une même valeur (« 0.1 », « 0.10 », « 0 » et « 0.0 ») se lisent comme le même
      nombre : ce n'est pas elle qui les refuse, c'est `_raison_contre_les_derives` qui compare les valeurs lues
      (fermé le 16-12-2026, PB-4 de Cowork et trou du superviseur R-759 sur PB-7).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    if not isinstance(cle, str):
        return None
    try:
        x = float(cle)
    except ValueError:
        return None
    return x if math.isfinite(x) else None


def _raison_contre_les_derives(par_derive, n, validees):
    """Dit pourquoi les chiffres par type de marché d'un banc ne se lisent pas ; None s'ils se lisent et recomposent le total.

    ① RÔLE — Le test d'entrée du chiffre `par_derive` (A-1477 ①, décision de Jean-Luc du Mer 16-12-2026 à 12h25 : « le
      verdict et le constat affichent les chiffres PAR TYPE DE MARCHÉ (dérive), en particulier le monde à forte
      tendance »), appelé par le SEUL test d'entrée des chiffres, `_raison_contre_les_chiffres` (R-708).
    ② CONTEXTE D'APPEL — `_raison_contre_les_chiffres`, quand le banc porte `par_derive` (exigé des bancs B1 et B2
      depuis A-1481, CONTRATS.BANCS_CHIFFRES_PAR_DERIVE) ; l'épreuve des portes (B12).
    ③ ENTRÉE — `par_derive` : la valeur lue (n'importe quoi) · `n`, `validees` : les deux entiers du total du banc, déjà
      vérifiés (1 ≤ n, 0 ≤ validees ≤ n).
    ④ CONDITIONS D'ENTRÉE — `n` et `validees` sont des entiers vérifiés par l'appelant.
    ⑤ SORTIE — UNE valeur : None, ou le texte de la raison (sans préfixe ni nom de banc).
      [rend: 1]
    ⑥ TRAITEMENT — Dans l'ordre, la première raison : ① pas un dictionnaire non vide → « par_derive absent ou vide » ;
      ② une clé illisible comme dérive (`_cle_de_derive`) → la nomme ; ②bis (16-12-2026) une clé de même VALEUR
      qu'une clé déjà lue (« 0 » et « 0.0 », « 0.06 » et « 0.060 ») → « même dérive écrite deux fois », qui nomme les
      deux clés ; ③ une entrée qui n'est pas {"n": entier ≥ 1,
      "validees": entier, 0 ≤ validees ≤ n} (booléens et flottants refusés) → la nomme ; ④ somme des n ≠ n du banc, ou
      somme des validées ≠ validees du banc → donne les deux sommes. Exemple réel (banc B1, passage GitHub 49736591481,
      réglage en service) : {"0": {"n": 80, "validees": 0}, "0.06": {"n": 80, "validees": 0}, "0.12": {"n": 32,
      "validees": 1}} avec n 192 et validees 1 → None ; la même avec la dérive 0 coupée en {"0": 40/0, "0.0": 40/0}
      (la sonde du superviseur R-759, 16-12-2026) → « même dérive écrite deux fois ».
    ⑦ UNITÉ — des comptes d'idées sans talent ; les clés : des dérives annuelles en fraction.
    ⑧ POURQUOI — A-1477 : le total sur toutes les idées sans talent (192 dans l'exemple) peut cacher un monde où le
      circuit se trompe plus souvent (forte tendance : 1/32, borne haute 15,7 %) ; Jean-Luc l'a exigé à l'affichage. La
      somme est vérifiée parce qu'un détail qui ne recompose pas le total dit que l'un des deux est faux. Le refus des
      clés de même valeur (②bis, 16-12-2026) : une dérive est UN type de marché ; l'écrire deux fois coupe un même
      marché en deux lignes, ce que rien ne mesure. Mesuré le 16-12-2026 avant la réparation : la sonde du
      superviseur R-759 (verdict « RUSTINE, À REPRENDRE » sur la réparation PB-7, commit 7bd2e3c6) recopiait le vrai B1
      sous « B2 » en coupant la dérive « 0 » (80/0) en « 0 » : 40/0 et « 0.0 » : 40/0, sans changer aucun compte
      total, et la porte s'ouvrait (« derive scindee meme valeur (['0', '0.0', '0.06', '0.12']) -> OUVERT ») ; Cowork
      avait relevé la même faiblesse (PB-4). Fermer ici, au SEUL test d'entrée (R-708 : « deux implémentations d'une
      même chose divergent toujours »), ferme les deux d'un geste : la porte et l'affichage lisent ce test.
    ⑨ CE QUI CLOCHE — ① Aucun seuil sur une dérive (voulu : A-1477 demande l'AFFICHAGE). ② Les chiffres sont crus : le
      rapport du banc n'est pas relu (comme le total). ③ La liste des dérives attendues n'est pas imposée : un constat
      qui regroupe deux dérives en une seule passe, tant que la somme tient ; et un détail REDÉCOUPÉ entre dérives
      distinctes (80/80 devenu 79/81) passe aussi : seule la provenance du banc le dirait (A-1484).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    if not isinstance(par_derive, dict) or not par_derive:
        return ("chiffre %r absent ou vide (A-1477 : les chiffres par type de marché, {dérive : {n, validees}}, "
                "sont exigés ; lu %s)" % (C.CHIFFRE_PAR_DERIVE, type(par_derive).__name__))
    somme_n = somme_v = 0
    deja_lues = {}                                 # valeur de la dérive → la clé qui l'a écrite la première
    for cle, e in par_derive.items():
        valeur = _cle_de_derive(cle)
        if valeur is None:
            return "%s : clé %r illisible comme dérive annuelle (attendu un nombre en texte, ex. « 0.06 »)" % (
                C.CHIFFRE_PAR_DERIVE, cle)
        if valeur in deja_lues:
            return ("%s : même dérive écrite deux fois — les clés %r et %r valent toutes les deux %r : une dérive est "
                    "UN type de marché et s'écrit UNE fois ; la couper en deux clés ne mesure rien (PB-4 de Cowork, "
                    "trou du superviseur R-759 du 16-12-2026)" % (C.CHIFFRE_PAR_DERIVE, deja_lues[valeur], cle, valeur))
        deja_lues[valeur] = cle
        dn = e.get("n") if isinstance(e, dict) else None
        dv = e.get("validees") if isinstance(e, dict) else None
        if not (type(dn) is int and dn >= 1 and type(dv) is int and 0 <= dv <= dn):
            return ("%s, dérive %s : %r — attendu {\"n\": entier ≥ 1, \"validees\": entier, 0 ≤ validees ≤ n}"
                    % (C.CHIFFRE_PAR_DERIVE, cle, e))
        somme_n += dn
        somme_v += dv
    if somme_n != n or somme_v != validees:
        return ("%s ne recompose pas le total : somme des dérives %d/%d, total du banc %d/%d (validées/n)"
                % (C.CHIFFRE_PAR_DERIVE, somme_v, somme_n, validees, n))
    return None


def _refus_des_chiffres_du_banc(entree, nom):
    """Rend les raisons de ne pas prendre la condition « banc » dite remplie : chiffres absents, faux, ou au-dessus du seuil.

    ① RÔLE — Appliquer A-1381 (décision de Jean-Luc du 10-12-2026 à 19h05) : « passer le banc » veut dire que la borne
      HAUTE à 95 % (Wilson, z = 1,96) du taux de stratégies sans talent validées vaut AU PLUS 5 %, sur CHAQUE banc
      de CONTRATS.BANCS_DU_CONSTAT_DU_BANC — depuis A-1481 (décision de Jean-Luc du 16-12-2026 à 13h53) : B1, B2 ET
      le banc des tricheurs, tous exigés ; la porte RECALCULE la borne au lieu de croire celle qui est écrite.
    ② CONTEXTE D'APPEL — `refus_du_banc`, pour la condition « banc » seulement, quand elle est dite remplie avec source
      et attestant ; l'épreuve des portes (B2, B8, B13 et leurs sabotages ; B13 k, k2, k3 et l pour la garde des
      bancs identiques, sabotages S53 et S54 ; B13 k4, k5 et m, sabotages S55 à S57, depuis la reprise à la racine
      du 16-12-2026 : dérive coupée en deux clés de même valeur, liste des comptes au contrat).
    ③ ENTRÉE — `entree` : l'entrée « banc » du constat (un dictionnaire) · `nom` : le nom du fichier du constat.
    ④ CONDITIONS D'ENTRÉE — `entree` est un dictionnaire (vérifié par l'appelant).
    ⑤ SORTIE — UNE valeur : une liste de phrases ; vide = tous les bancs du contrat passent (B1, B2, tricheurs) et
      aucun des bancs qui jouent des vraies stratégies n'est la copie d'un autre.
      [rend: 1]
    ⑥ TRAITEMENT — ① `bancs` doit être un dictionnaire aux clés exactement CONTRATS.BANCS_DU_CONSTAT_DU_BANC, sinon UN
      refus ; ② pour chaque banc, dans l'ordre du contrat : `_raison_contre_les_chiffres` — le SEUL test d'entrée,
      partagé avec l'affichage (R-708) : les chiffres attendus de CE banc présents (CHIFFRES_D_UN_BANC, plus
      CHIFFRES_DES_VRAIES pour un banc de BANCS_QUI_JOUENT_DES_VRAIES ; aucun chiffre de vraies sur un autre banc),
      tous FINIS, `n`, `validees` (et les vraies, quand elles sont attendues) des ENTIERS bornés, `borne_haute` un
      nombre, `reglage` un texte non vide, `denominateur` celui du contrat (A-1477), `par_derive` lisible et qui
      recompose le total (exigé de B1 et B2, A-1477 ① et A-1481) — sa raison devient un refus qui nomme le banc ; ③ recalculer la borne haute par `MODULE_JUGEMENT.bornes_de_wilson(validees, n, Z_DU_BANC)` ;
      ④ écart avec la borne écrite au-delà de TOLERANCE_DE_LA_BORNE_ECRITE → refus qui donne les deux ; ⑤ borne
      recalculée au-dessus de SEUIL_DE_LA_BORNE_DU_BANC → refus qui donne le taux, la borne et le seuil ; ⑥ (garde du
      16-12-2026) les bancs de CONTRATS.BANCS_QUI_JOUENT_DES_VRAIES dont les chiffres se lisent sont comparés DEUX À
      DEUX sur leurs seuls COMPTES, ceux que déclare UNE fois CONTRATS.COMPTES_COMPARES_ENTRE_BANCS (16-12-2026,
      point ③ du superviseur R-759 ; aujourd'hui `n`, `validees`, `vraies_jugees`, `vraies_reconnues` et
      CHIFFRE_PAR_DERIVE), CHIFFRE_PAR_DERIVE lu comme des NOMBRES (liste triée de (dérive lue par `_cle_de_derive`,
      n, validées) : « 0.06 » et « 0.060 » sont la même dérive — et deux clés de même valeur dans un banc sont
      refusées avant, au test d'entrée ; une clé ajoutée dans une entrée ne compte pas) ; JAMAIS `borne_haute` (réparation PB-7 du
      16-12-2026 : elle se recalcule depuis n et validées, deux bancs aux mêmes comptes ont la même borne
      recalculée), ni `reglage` ni `denominateur` (des textes) : tous égaux → UN refus qui nomme les deux bancs et
      les comptes comparés. Exemple : le vrai B1 (1/192, borne 0,0289, par dérive 0/80 · 0/80 · 1/32) recopié sous
      la clé « B2 » → refusé, même avec la borne écrite 0.02891 (PB-7) ; vrai B1 1/192 et B2 0/96 → ouvert.
    ⑦ UNITÉ — `n`, `validees` : des comptes de stratégies ; bornes, seuil, tolérance : des FRACTIONS (0,05 = 5 %).
    ⑧ POURQUOI — A-1381 (décision de Jean-Luc du 10-12-2026 à 19h05, BACKLOG de la branche principale) : « passer le banc »
      veut dire que, sur 100 stratégies SANS talent, il en laisse passer 5 AU PLUS, preuve à l'appui — comptées,
      depuis A-1477 (décision de Jean-Luc du Mer 16-12-2026 à 12h25), sur TOUTES les idées sans talent essayées
      (filtres des 70 % + juge) pour le banc ordinaire et sur les seules idées ARRIVÉES AU JUGE pour le banc des
      tricheurs (CONTRATS.DENOMINATEUR_DU_BANC ; avant A-1477 : « arrivées au juge » pour les deux, ce qui rendait le
      seuil inatteignable au banc ordinaire, 8 arrivées sur 96 au banc B2) — la borne HAUTE à 95 % (Wilson, z = 1,96) du taux de validées vaut au plus 0,05, sur le banc ordinaire
      ET sur le banc des tricheurs, au réglage en service ; le vrai chiffre (taux et borne) est TOUJOURS affiché, et
      le taux de vraies stratégies reconnues aussi, sans seuil (« Le taux de VRAIES stratégies reconnues est affiché
      SANS seuil : Jean-Luc le juge », texte d'A-1381 ; Jean-Luc a répondu « 1 » à la question du Chat posée de
      19h04 à 19h05, après « explique… » et « Que ferait un expert ? ») : ses deux comptes sont donc EXIGÉS ici
      (refus nommé s'ils manquent), jamais comparés à un seuil — ajout du 10-12-2026, point 2 du superviseur R-759,
      qui a relevé leur absence du constat v2 — mais SEULEMENT d'un banc qui joue des vraies stratégies : le banc des
      tricheurs n'en joue aucune, et un chiffre de vraies y est refusé (PC-4, 11-12-2026, CONTRATS « CE QUE MESURE
      CHAQUE BANC »). Avec 0 validée sur n, la borne vaut 3,84 ÷ (n + 3,84) :
      il faut n ≥ 73 (0,0507 à 72). 5 % et non 1 % (A-1381, « Que ferait un expert ? ») : norme statistique pour
      juger une méthode ; le juge n'est pas seule protection (au banc B2, 8 idées sans talent sur 96 arrivent au
      juge) ; au seuil 1 %, il faudrait 381 stratégies. A-1481 (décision de Jean-Luc du Mer 16-12-2026 à 13h53,
      « 1 » à « Je retiens « les deux bancs doivent passer » ? ») : le « banc ordinaire » est devenu B1 ET B2, exigés
      ensemble (défaut PB-1 de Cowork : rien ne disait lequel des deux fournissait les chiffres, celui qui écrit le
      constat pouvait choisir le plus favorable ; la règle la plus stricte prime). Exemple du jour : B1 1/192, borne
      2,89 % ; B2 0/96, borne 3,8 % (passage GitHub 49736591481) — les deux passent.
      (Précision du 16-12-2026 : ce chiffre B1 est celui du contrôle 1 « dsr_groupes » ; au calcul EN VIGUEUR
      « dsr_a1239 » (A-1239, décision de Jean-Luc du 03-12-2026 à 21h15), même passage, filtre large 0,5, PBO ≤ 0,3,
      B1 donne 0/192, borne haute 1,96 % — c'est le chiffre du constat ; B2 au même réglage : 0/96, borne 3,85 %.)
      GARDE DES BANCS IDENTIQUES
      (traitement ⑥, ajoutée le 16-12-2026 après la relecture à mandat inversé d'A-1481) : recopier les chiffres du
      vrai B1 sous la clé « B2 » ouvrait la porte (mesuré le 16-12-2026, avant la garde : sortie True) ; la raison
      même d'A-1481 est qu'un constat ne choisisse ni ne fabrique ses bancs — la garde en est l'application. Par
      PROPRIÉTÉ (tous les bancs du contrat deux à deux, aucun nom épelé), pour qu'un troisième banc ajouté au contrat
      soit couvert sans toucher à la porte. LES COMPTES SEULS (réparation PB-7, 16-12-2026, RELU de Cowork
      6f407f898) : la première garde comparait aussi la borne ÉCRITE à la main ; le vrai B1 recopié sous « B2 » avec
      sa borne écrite 0.02891 au lieu de 0.0289 — écart 0,00001, sous TOLERANCE_DE_LA_BORNE_ECRITE (0,00005) —
      ouvrait la porte. Une borne n'est pas une mesure : elle se déduit des comptes, et la retoucher ne fabrique
      aucune mesure nouvelle. LA LISTE AU CONTRAT (16-12-2026, superviseur R-759, verdict « RUSTINE, À REPRENDRE » sur
      la réparation PB-7) : la garde choisissait ses comptes par leur TYPE (`type(...) is int`), une propriété de
      l'écriture et non du sens ; la liste est désormais déclarée une fois au contrat, qu'on lit et qu'on éprouve.
      Fermé par défaut (R-734) : un chiffre manquant ou non fini refuse (point 1 du même superviseur : une borne NaN,
      que `json.load` accepte, passait l'écart `abs(haut − NaN) > tolérance`, faux). Recalculer plutôt que croire : une borne mal calculée
      (ou une borne BASSE écrite à la place de la haute) ouvrirait la porte. Les deux bancs : A-1381 les exige
      ensemble ; le banc des tricheurs (A-1379) est celui qui piège l'empilement des filtres. Règle : R-517 ⑤.
    ⑨ CE QUI CLOCHE — ① « Au réglage en service » n'est pas vérifié : `reglage` est un texte, lu et affiché, jamais
      comparé au réglage réel (la vérité de la preuve reste à la relecture de Cowork, ⑨ (2) du programme). ② Les
      vraies stratégies reconnues sont exigées et affichées (bancs B1 et B2 seulement), mais ce que « vraie » veut dire (quel talent simulé,
      combien) n'est pas défini par une décision : le Chat l'écrira au constat, Cowork le relira. ③ `n`, `validees`,
      `vraies_jugees` et `vraies_reconnues` sont crus : la porte ne relit pas le rapport du banc qui les a comptés.
      ④ La garde des bancs identiques n'attrape que la copie aux COMPTES EXACTS (borne, réglage, dénominateur et
      écriture des clés de dérive libres depuis PB-7 ; une dérive coupée en deux clés de même valeur est refusée au
      test d'entrée depuis le 16-12-2026) : une copie dont UN compte est retouché (une vraie stratégie reconnue de
      moins — mesuré par la sonde du superviseur R-759 : « vraies_reconnues -1 -> OUVERT » — ou 80/80 redécoupé en
      79/81 entre deux dérives distinctes) passe encore. Depuis la correction (a) du superviseur R-759 (tour 7,
      16-12-2026, verdict « RUSTINE, À REPRENDRE ») le détail par dérive se compare SANS ses clés (liste triée des
      couples (n, validées)) : renommer une clé (« 0 » → « 1e-300 ») ou permuter les comptes de deux dérives ne
      trompe plus la garde. LA GARDE EST DÉSORMAIS UN FILET CONTRE LA COPIE PARESSEUSE, ELLE N'EST PLUS RÉPARÉE CAS
      PAR CAS (A-1481) : une égalité de chiffres autodéclarés ne prouvera jamais rien, chaque tour fermait UNE
      écriture de la copie et la suivante passait. La vraie preuve serait la PROVENANCE de chaque banc (un lien
      vers le rapport de son passage, relu par la porte) : question ouverte à Jean-Luc (A-1484). Deux vraies mesures aux comptes tous égaux seraient refusées à tort : improbable (n, validées, vraies
      et détail par dérive tous égaux), et le refus le dit en clair.
    ⑩ EFFET — Aucun : elle lit le dictionnaire et calcule.
    ⑪ TERMINAISON — Rend la main ; un de mes appels peut-il ne pas revenir ? Non.
      [sort: non]
    """
    bancs = entree.get("bancs")
    if not isinstance(bancs, dict) or set(bancs) != set(C.BANCS_DU_CONSTAT_DU_BANC):
        return [_refus(LIGNE_DU_BANC, "condition « banc » dite remplie au constat %s SANS les chiffres des bancs "
                       "(clé « bancs » : attendu exactement %s, lu %s) : non prise"
                       % (nom, list(C.BANCS_DU_CONSTAT_DU_BANC),
                          sorted(bancs) if isinstance(bancs, dict) else type(bancs).__name__))]
    refus = []
    for b in C.BANCS_DU_CONSTAT_DU_BANC:
        ch = bancs[b]
        raison = _raison_contre_les_chiffres(ch, b)     # le seul test d'entrée (R-708)
        if raison is not None:
            refus.append(_refus(LIGNE_DU_BANC, "banc « %s » du constat %s : %s" % (b, nom, raison)))
            continue
        n, v, borne = ch["n"], ch["validees"], ch["borne_haute"]
        haut = MJ.bornes_de_wilson(v, n, C.Z_DU_BANC)[1]
        if abs(haut - borne) > C.TOLERANCE_DE_LA_BORNE_ECRITE:
            refus.append(_refus(LIGNE_DU_BANC, "banc « %s » du constat %s : borne haute écrite %r, recalculée %.5f "
                                "(Wilson, z = %s, %d validée(s) sur %d) : elles diffèrent" % (b, nom, borne, haut,
                                                                                   C.Z_DU_BANC, v, n)))
        if haut > C.SEUIL_DE_LA_BORNE_DU_BANC:
            refus.append(_refus(LIGNE_DU_BANC, "banc « %s » du constat %s : %d validée(s) sans talent sur %d (taux "
                                "%.4f), borne haute à 95 %% %.4f AU-DESSUS du seuil %s (A-1381) : le banc n'est pas "
                                "passé" % (b, nom, v, n, v / n, haut, C.SEUIL_DE_LA_BORNE_DU_BANC)))
    # Traitement ⑥ — deux bancs qui jouent des vraies stratégies ne portent jamais les mêmes comptes (garde du
    # 16-12-2026, application d'A-1481 : un constat ne fabrique pas un banc en recopiant l'autre). Par propriété : tous
    # les bancs du contrat comparés deux à deux, sur leurs seuls COMPTES — les chiffres du contrat que le test d'entrée
    # exige ENTIERS (n, validées, vraies jugées, vraies reconnues) et le détail par dérive lu comme des NOMBRES
    # (dérive → (n, validées)). Jamais la borne écrite (défaut PB-7, RELU 6f407f898 : 0.02891 au lieu de 0.0289,
    # dans la tolérance, faisait passer la copie — elle se recalcule depuis les comptes), ni le réglage ni le
    # dénominateur (des textes qui se réécrivent sans rien mesurer) ; aucun nom de banc épelé ici.
    # Les comptes comparés sont déclarés UNE fois au contrat (CONTRATS.COMPTES_COMPARES_ENTRE_BANCS, 16-12-2026, point
    # ③ du superviseur R-759) ; le détail par dérive se compare SANS SES CLÉS, en liste triée des couples
    # (n, validées) : correction (a) du superviseur R-759 (tour 7, 16-12-2026, « RUSTINE, À REPRENDRE ») — l'étiquette
    # de dérive est libre (« 0.12 » réécrite « 0.13 », « 0 » réécrite « 1e-300 », comptes de deux dérives permutés :
    # la copie ouvrait la porte), la garde ne s'en sert plus pour identifier. FILET contre la copie paresseuse, plus
    # réparé cas par cas (A-1481) ; la preuve est la provenance (A-1484, à décider par Jean-Luc).
    lisibles = [b for b in C.BANCS_QUI_JOUENT_DES_VRAIES if _raison_contre_les_chiffres(bancs.get(b), b) is None]
    comptes = {}
    for b in lisibles:
        comptes[b] = {}
        for k in C.COMPTES_COMPARES_ENTRE_BANCS:
            if k not in bancs[b]:
                continue
            if k == C.CHIFFRE_PAR_DERIVE:
                comptes[b][k] = sorted((e["n"], e["validees"]) for e in bancs[b][k].values())   # SANS les clés
            else:
                comptes[b][k] = bancs[b][k]
    for i, a in enumerate(lisibles):
        for b in lisibles[i + 1:]:
            if comptes[a] == comptes[b]:
                refus.append(_refus(LIGNE_DU_BANC, "bancs « %s » et « %s » du constat %s : chiffres IDENTIQUES %s — "
                                    "deux mesures distinctes ne donnent pas les mêmes comptes ; l'un est recopié de "
                                    "l'autre, et A-1481 (décision de Jean-Luc du 16-12-2026 à 13h53) exige que les "
                                    "DEUX bancs passent, chacun par SA mesure : non pris"
                                    % (a, b, nom, sorted(comptes[a]))))
    return refus


def chiffres_du_banc(racine, dossier=None):
    """Rend les lignes qui AFFICHENT les chiffres des bancs du dernier constat, qu'ils passent ou non.

    ① RÔLE — A-1381 : « le vrai chiffre (le taux et sa borne) est toujours affiché », et le taux de vraies stratégies
      reconnues aussi, sans seuil.
    ② CONTEXTE D'APPEL — `main`, après les raisons de refuser ; l'épreuve (B8 h, B10 e et f, W2).
    ③ ENTRÉE — `racine` : le dépôt · `dossier` : comme `refus_du_banc`.
    ④ CONDITIONS D'ENTRÉE — Aucune : un constat illisible ou sans chiffres rend une ligne qui le dit.
    ⑤ SORTIE — UNE valeur : une liste de lignes de texte (au moins une).
      [rend: 1]
    ⑥ TRAITEMENT — Le dernier constat par son nom (même tri que `refus_du_banc`) ; pour chaque banc, le test d'entrée
      de la porte, `_raison_contre_les_chiffres` (R-708) : aucune raison → « banc <b> : v/n validée(s) sans talent,
      taux, borne haute recalculée, seuil, réglage ; vraies stratégies reconnues r/j, taux (SANS seuil) » pour un
      banc qui joue des vraies stratégies, « vraies stratégies : sans objet » pour un autre (PC-4, 11-12-2026) — la
      ligne dit aussi le DÉNOMINATEUR en clair (CONTRATS.SENS_DES_DENOMINATEURS, A-1477) ; puis, si le banc porte
      `par_derive`, UNE ligne de plus « PAR TYPE DE MARCHÉ » : chaque dérive, v/n et sa fourchette de Wilson à 95 %
      rognée à [0 ; 100] %, SANS seuil (A-1477 ①). Exemple réel (banc B1, passage 49736591481) : « dérive 0.12 : 1/32,
      borne [0.6 ; 15.7] % » ; sinon « chiffres absents ou illisibles — <la raison> ». Depuis A-1481 (16-12-2026),
      UNE ligne par banc de CONTRATS.BANCS_DU_CONSTAT_DU_BANC (B1, B2, tricheurs), qui dit aussi D'OÙ viennent les
      chiffres de ce banc (CONTRATS.PROVENANCE_DES_BANCS : programme et mode d'assemblage), pour qu'on voie que B1 et
      B2 sont deux mesures distinctes.
    ⑦ UNITÉ — Taux et bornes affichés en pourcents (×100), deux décimales.
    ⑧ POURQUOI — A-1381 (décision de Jean-Luc du 10-12-2026 à 19h05) : « Le VRAI chiffre mesuré (taux observé et sa
      borne) est TOUJOURS AFFICHÉ, jamais seulement "passé / pas passé" ». Un refus seul cache le chiffre ; le taux
      et sa borne se lisent même quand la porte s'ouvre (R-517 ⑤). Le même texte d'A-1381 : « Le taux de VRAIES
      stratégies reconnues est affiché SANS seuil : Jean-Luc le juge » (ajouté ici le 10-12-2026, point 2 du
      superviseur R-759). Le test d'entrée est celui de la porte (point 3, R-708) : avant, il était recopié ici, en
      plus court (n et validees seulement), et une borne NaN s'affichait « 0/96 » quand la porte devait la refuser.
      A-1477 (décision de Jean-Luc du Mer 16-12-2026 à 12h25) : « le verdict et le constat affichent les chiffres PAR
      TYPE DE MARCHÉ (dérive), en particulier le monde à forte tendance » ; et le dénominateur est dit, parce qu'un
      taux ne se lit pas sans savoir sur quoi il est compté (toutes les idées sans talent, ou les seules arrivées).
      A-1481 (décision de Jean-Luc du Mer 16-12-2026 à 13h53) : B1 et B2 sont exigés ensemble ; l'affichage dit de
      quel programme vient chacun, sinon deux lignes aux chiffres voisins ne se distinguent pas.
    ⑨ CE QUI CLOCHE — La provenance affichée vient du contrat, pas du constat : elle dit d'où les chiffres DEVRAIENT
      venir, elle ne prouve pas qu'ils en viennent (la source et Cowork en répondent). Le verdict du JUGE (`JUGER_UNE_FICHE`) n'appelle pas cet affichage : seul `main` de ce programme
      l'imprime (A-1477 dit « le verdict et le constat affichent » — à brancher, BACKLOG A-1477). Le tri et la lecture du dernier constat sont refaits ici, en plus court, au lieu d'être partagés
      avec `refus_du_banc` (deux lectures du même fichier : à réunir — le test d'entrée des chiffres, lui, est
      partagé depuis le 10-12-2026) ; ce tri-ci ne vérifie ni la date réelle ni le futur (②bis de `refus_du_banc`) :
      il peut afficher un autre constat que celui qui fait foi ; une erreur d'affichage ne ferme rien (elle est dite,
      la porte décide ailleurs).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        dossier = dossier or os.path.join(racine, C.DOSSIER_DES_CONSTATS_DU_BANC)
        noms = sorted(n for n in (os.listdir(dossier) if os.path.isdir(dossier) else [])
                      if re.fullmatch(C.NOM_D_UN_CONSTAT_DU_BANC, n))
        if not noms:
            return ["P-BANC — chiffres des bancs : aucun constat"]
        with open(os.path.join(dossier, noms[-1]), encoding="utf-8") as f:
            bancs = (json.load(f).get("conditions") or {}).get("banc", {}).get("bancs")
        lignes = []
        for b in C.BANCS_DU_CONSTAT_DU_BANC:
            ch = bancs.get(b) if isinstance(bancs, dict) else None
            raison = _raison_contre_les_chiffres(ch, b)     # le même test que la porte (R-708)
            if raison is None:
                n, v = ch["n"], ch["validees"]
                haut = MJ.bornes_de_wilson(v, n, C.Z_DU_BANC)[1]
                if b in C.BANCS_QUI_JOUENT_DES_VRAIES:
                    j, r = ch["vraies_jugees"], ch["vraies_reconnues"]
                    vraies = ("vraies stratégies reconnues %d/%d, taux %.2f %% (SANS seuil : Jean-Luc juge, A-1381)"
                              % (r, j, 100 * r / j))
                else:
                    vraies = ("vraies stratégies : sans objet, ce banc ne joue que des stratégies sans talent "
                              "(CONTRATS.BANCS_QUI_JOUENT_DES_VRAIES)")
                den = C.SENS_DES_DENOMINATEURS.get(ch["denominateur"], ch["denominateur"])
                lignes.append("P-BANC — banc « %s » (%s ; chiffres de %s) : %d/%d validée(s) sans talent, %s (A-1477), "
                              "taux %.2f %%, borne haute à 95 %% %.2f %% (seuil %.2f %%), réglage %s ; %s"
                              % (b, noms[-1], C.PROVENANCE_DES_BANCS.get(b, "provenance non déclarée au contrat"),
                                 v, n, den, 100 * v / n, 100 * haut, 100 * C.SEUIL_DE_LA_BORNE_DU_BANC,
                                 ch["reglage"], vraies))
                if C.CHIFFRE_PAR_DERIVE in ch:             # A-1477 ① : par type de marché, SANS seuil
                    det = []
                    for cle in sorted(ch[C.CHIFFRE_PAR_DERIVE], key=_cle_de_derive):
                        e = ch[C.CHIFFRE_PAR_DERIVE][cle]
                        bas_d, haut_d = MJ.bornes_de_wilson(e["validees"], e["n"], C.Z_DU_BANC)
                        det.append("dérive %s : %d/%d, borne [%.1f ; %.1f] %%" % (
                            cle, e["validees"], e["n"], max(0.0, 100 * bas_d), min(100.0, 100 * haut_d)))
                    lignes.append("P-BANC — banc « %s », PAR TYPE DE MARCHÉ (dérive annuelle ; affiché SANS seuil, "
                                  "Jean-Luc juge, A-1477) : %s" % (b, " · ".join(det)))
            else:
                lignes.append("P-BANC — banc « %s » (%s) : chiffres absents ou illisibles — %s" % (b, noms[-1], raison))
        return lignes
    except Exception as ex:  # noqa: BLE001 — affichage seulement
        return ["P-BANC — chiffres des bancs illisibles (%s) : %s" % (type(ex).__name__, ex)]


def refus_du_banc(racine, dossier=None):
    """Rend les raisons de refuser le premier verdict au titre de P-BANC ; [] si le constat daté dit les trois remplies.

    ① RÔLE — Appliquer « avant le premier verdict réel : la méthode entière passe le banc des stratégies simulées, puis
      les experts et Cowork » (A-1094, A-1093, A-1095 ; ligne P-BANC de la grille R-505 v2), en LISANT le constat que
      le Chat écrit — jamais en jugeant le banc lui-même (ce que « passer » veut dire n'est pas décidé : question à
      Jean-Luc, note echanges/A_RELIRE.md du 10-12-2026).
    ② CONTEXTE D'APPEL — `motifs_des_portes_du_premier_verdict` ; l'épreuve des portes (B1 à B6, sabotages).
    ③ ENTRÉE — `racine` : le dépôt · `dossier` : None (CONTRATS.DOSSIER_DES_CONSTATS_DU_BANC sous la racine) ou un
      autre dossier (l'épreuve seule s'en sert).
    ④ CONDITIONS D'ENTRÉE — Aucune : toute impossibilité devient une raison.
    ⑤ SORTIE — UNE valeur : une liste de phrases ; vide = les trois conditions sont remplies au dernier constat.
      [rend: 1]
    ⑥ TRAITEMENT — ① lister le dossier ; garder les fichiers dont le nom répond EN ENTIER à
      CONTRATS.NOM_D_UN_CONSTAT_DU_BANC ; aucun (ou dossier absent) → refus ; ② le plus récent par la date de son nom
      fait foi (AAAA-MM-JJ_HHhMM se trie comme du texte) ; ②bis sa date doit être une vraie date-heure
      (`datetime.strptime`, FORMAT_DE_LA_DATE_D_UN_CONSTAT : « 25h99 » ou un mois 13 → refus) et pas dans le FUTUR
      par rapport à l'horloge de Paris (→ refus) — non-bloquant 4 du superviseur R-759 du 10-12-2026 ; ③ le lire en JSON : illisible, pas un dictionnaire, clés
      différentes de CLES_DU_CONSTAT_DU_BANC, `forme` différente de FORME_DU_CONSTAT_DU_BANC, `date` différente de
      celle du nom, `conditions` pas un dictionnaire aux clés exactement CONDITIONS_DU_CONSTAT_DU_BANC → UN refus qui
      dit lequel ; ④ pour chaque condition, dans l'ordre du contrat : remplie seulement si l'entrée est un dictionnaire
      qui porte CLES_D_UNE_CONDITION_DU_BANC, `remplie` est le booléen vrai (un « 1 » ou « "oui" » ne suffit pas),
      `source` et `par` des textes non vides ; sinon une raison qui nomme la condition et ce qui manque ; ⑤ forme v2
      (A-1381, 10-12-2026) : la condition « banc » ainsi remplie doit EN PLUS porter les chiffres des deux bancs, dont
      la borne haute recalculée ne dépasse pas 0,05 (`_refus_des_chiffres_du_banc`) ; un constat v1 est refusé par
      sa forme.
    ⑦ UNITÉ — Dates AAAA-MM-JJ_HHhMM, heure de Paris.
    ⑧ POURQUOI — Les trois conditions viennent des mots d'A-1094 (« le banc des stratégies simulées », « des experts
      neufs », « puis par Cowork ») ; fermé par défaut (R-734) ; un constat ne se remplace pas, un plus récent
      s'ajoute (R-713), et l'ancien reste lisible pour la relecture. ②bis : un nom daté dans le futur, ou d'une heure
      impossible qui se trie après les vraies, gagnerait le tri pour toujours et masquerait tout constat réel.
    ⑨ CE QUI CLOCHE — ⑨ (2) et (3) du programme : la vérité de la preuve citée et l'ordre des trois ne sont pas
      vérifiés. Un fichier au nom presque juste (« constat_p_banc_… ») est ignoré, comme s'il n'existait pas. ②bis ne
      contrôle que le constat qui fait foi : un nom impossible trié AVANT lui n'est pas vu (il ne fait pas foi). Une
      horloge de la machine en avance ferait passer un constat futur.
    ⑩ EFFET — Lit des fichiers ; lit l'horloge.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        dossier = dossier or os.path.join(racine, C.DOSSIER_DES_CONSTATS_DU_BANC)
        try:
            noms = os.listdir(dossier)
        except FileNotFoundError:
            noms = []
        dates = sorted((m.group(1), n) for n in noms for m in [re.fullmatch(C.NOM_D_UN_CONSTAT_DU_BANC, n)] if m)
        if not dates:
            return [_refus(LIGNE_DU_BANC, "aucun constat daté dans %s (nom attendu : %s) : le banc, les experts et "
                           "Cowork ne sont pas attestés" % (C.DOSSIER_DES_CONSTATS_DU_BANC, C.NOM_D_UN_CONSTAT_DU_BANC))]
        date, nom = dates[-1]
        try:
            quand = datetime.strptime(date, FORMAT_DE_LA_DATE_D_UN_CONSTAT).replace(tzinfo=PARIS)
        except ValueError:
            return [_refus(LIGNE_DU_BANC, "constat %s : date impossible dans son nom (%s) : il ne peut pas faire foi"
                           % (nom, date))]
        if quand > datetime.now(PARIS):
            return [_refus(LIGNE_DU_BANC, "constat %s daté dans le futur (%s, heure de Paris ; il est %s) : il "
                           "masquerait tout constat réel" % (nom, date,
                                                            datetime.now(PARIS).strftime(FORMAT_DE_LA_DATE_D_UN_CONSTAT)))]
        try:
            with open(os.path.join(dossier, nom), encoding="utf-8") as f:
                constat = json.load(f)
        except (OSError, ValueError) as ex:
            return [_refus(LIGNE_DU_BANC, "constat %s illisible (%s)" % (nom, type(ex).__name__))]
        if not isinstance(constat, dict) or set(constat) != set(C.CLES_DU_CONSTAT_DU_BANC):
            return [_refus(LIGNE_DU_BANC, "constat %s hors du contrat : clés %s, attendu %s" % (
                nom, sorted(constat) if isinstance(constat, dict) else type(constat).__name__,
                list(C.CLES_DU_CONSTAT_DU_BANC)))]
        if constat["forme"] != C.FORME_DU_CONSTAT_DU_BANC or constat["date"] != date:
            return [_refus(LIGNE_DU_BANC, "constat %s hors du contrat : forme %r (attendu %r), date %r (le nom dit %s)"
                           % (nom, constat["forme"], C.FORME_DU_CONSTAT_DU_BANC, constat["date"], date))]
        conditions = constat["conditions"]
        if not isinstance(conditions, dict) or set(conditions) != set(C.CONDITIONS_DU_CONSTAT_DU_BANC):
            return [_refus(LIGNE_DU_BANC, "constat %s : conditions %s, attendu exactement %s" % (
                nom, sorted(conditions) if isinstance(conditions, dict) else type(conditions).__name__,
                list(C.CONDITIONS_DU_CONSTAT_DU_BANC)))]
        refus = []
        for cond in C.CONDITIONS_DU_CONSTAT_DU_BANC:
            e = conditions[cond]
            if not isinstance(e, dict) or set(C.CLES_D_UNE_CONDITION_DU_BANC) - set(e):
                refus.append(_refus(LIGNE_DU_BANC, "condition « %s » hors du contrat au constat %s (clés attendues : %s)"
                                    % (cond, nom, list(C.CLES_D_UNE_CONDITION_DU_BANC))))
            elif e["remplie"] is not True:
                refus.append(_refus(LIGNE_DU_BANC, "condition « %s » NON REMPLIE au constat %s" % (cond, nom)))
            elif not (isinstance(e["source"], str) and e["source"].strip()
                      and isinstance(e["par"], str) and e["par"].strip()):
                refus.append(_refus(LIGNE_DU_BANC, "condition « %s » dite remplie au constat %s SANS source ou sans "
                                    "attestant : non prise" % (cond, nom)))
            elif cond == "banc":
                refus.extend(_refus_des_chiffres_du_banc(e, nom))
        return refus
    except Exception as ex:  # noqa: BLE001 — fermé par défaut
        return [_refus(LIGNE_DU_BANC, "lecture impossible (%s) : %s" % (type(ex).__name__, ex))]


def motifs_des_portes_du_premier_verdict(racine):
    """Rend toutes les raisons de refuser le premier verdict réel au titre des deux portes ; [] si les deux sont ouvertes.

    ① RÔLE — Le point d'appel unique des deux portes pour le juge.
    ② CONTEXTE D'APPEL — `JUGER_UNE_FICHE._refus_de_la_grille`, une fois par fiche (une fois par version d'un envoi),
      avant tout regard ; `main`. La répétition générale (grille simulée) remplace la première ligne de son corps par
      « return [] » dans son dépôt jetable (tests/REPETITION_GENERALE_DU_CHEMIN_JUSQU_AU_JUGE_Jeu_03-12-2026.py,
      `poser_la_grille`) : une grille simulée « entièrement branchée » ouvre aussi ces portes.
    ③ ENTRÉE — `racine` : le clone jugé.
    ④ CONDITIONS D'ENTRÉE — Aucune.
    ⑤ SORTIE — UNE valeur : la liste des raisons, celles du calibrage puis celles du banc.
      [rend: 1]
    ⑥ TRAITEMENT — `refus_du_calibrage(racine)` puis `refus_du_banc(racine)` ; une exception devient une raison.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les deux portes sont vérifiées ENSEMBLE : la liste dit tout ce qui manque, pas seulement le premier.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Ceux des deux fonctions.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    try:
        motifs = refus_du_calibrage(racine) + refus_du_banc(racine)
    except Exception as ex:  # noqa: BLE001 — fermé par défaut
        motifs = [_refus("PORTES", "non contrôlées (%s) : %s" % (type(ex).__name__, ex))]
    return motifs


def main():
    """Affiche les raisons des deux portes et sort avec son code.

    ① RÔLE — Rendre les portes visibles au Chat, à Cowork et au relecteur, sans lancer le juge.
    ② CONTEXTE D'APPEL — La ligne de commande (② du programme).
    ③ ENTRÉE — sys.argv : `--racine D` (facultatif).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur : le code 0, 1 ou 3 (⑤ du programme).
      [rend: rien]
    ⑥ TRAITEMENT — Lire l'option ; appeler `motifs_des_portes_du_premier_verdict` ; afficher une ligne par raison, puis
      les chiffres des bancs (`chiffres_du_banc`, A-1381 : toujours affichés), puis le bilan ; sortir.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-734 : « fermé » (1) ne se confond pas avec une commande fausse (3).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Écrit à l'écran.
    ⑪ TERMINAISON — Sort du programme, toujours.
      [sort: oui]
    """
    args = sys.argv[1:]
    racine = os.path.dirname(ICI)
    if args[:1] == ["--racine"] and len(args) == 2:
        racine = os.path.abspath(args[1])
    elif args:
        print("PORTES_DU_PREMIER_VERDICT : usage : [--racine D]")
        sys.exit(3)
    motifs = motifs_des_portes_du_premier_verdict(racine)
    for m in motifs:
        print(m)
    for ligne in chiffres_du_banc(racine):      # A-1381 : le vrai chiffre est toujours affiché
        print(ligne)
    print("PORTES DU PREMIER VERDICT : %s" % ("OUVERTES" if not motifs else "%d raison(s) de refuser" % len(motifs)))
    sys.exit(0 if not motifs else 1)


if __name__ == "__main__":
    main()
