#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TRIER_LES_VARIANTES.py — Mer 11-11-2026 (Paris)
EN ESSAI · outil · Rôle : écarter les versions jouées qui n'atteignent pas le seuil du tri et rendre les autres,
chacune avec le NOMBRE DE VERSIONS ESSAYÉES pour la trouver. Simulation uniquement.
Quand l'appeler : à la main, après JOUER_LES_VERSIONS, avant le jugement complet.

USAGE
    python3 programmes/TRIER_LES_VARIANTES.py <racine_du_depot> <fichier_trie> <resultats> [<resultats> ...]
    exemple :
    python3 programmes/TRIER_LES_VARIANTES.py . /tmp/TRI_C5E10-OBS-V1_E01.csv /tmp/RESULTATS_C5E10-OBS-V1_E01.csv
    (un fichier de résultats écrit par JOUER_LES_VERSIONS depuis le 11-11-2026 au soir : ceux d'avant n'ont pas la
    partie de réglage et sont refusés)

CE QUE CE PROGRAMME EST DANS LA CHAÎNE (action A-541 du BACKLOG, fonction ③ ; plan V7, bloc 5l ①)
    ⓪ PREPARER_LES_VARIABLES_DE_DECLINAISON_DES_STRATEGIES propose les réglages ; Jean-Luc valide ·
    ① DECLINER_LES_STRATEGIES fabrique les versions · ② JOUER_LES_VERSIONS les rejoue par le juge ·
    ③ CE PROGRAMME écarte celles qui n'atteignent pas le seuil · ④ `juger` mesure à fond celles qui restent.
    A-541 : « écarte les variantes qui n'atteignent pas un seuil et rend les autres, chacune avec le NOMBRE DE
    VARIANTES ESSAYÉES pour la trouver » ; « LE SEUIL N'EST PAS DANS LE CODE : il s'écrit au REGISTRE […] c'est
    Jean-Luc qui le fixe ».

① RÔLE — Réduire des milliers de versions jouées à celles qui méritent le jugement complet, sans perdre le compte
  de tout ce qui a été essayé.
② CONTEXTE D'APPEL — À la main, par le Chat. Aucune tâche automatique ne l'appelle.
③ ENTRÉE — La ligne de commande : la racine d'un dépôt (pour le REGISTRE des règles, le seuil provisoire et le
  contrat des fichiers) ; le chemin du fichier trié à écrire, qui ne doit pas exister ; un ou plusieurs fichiers
  de résultats écrits par JOUER_LES_VERSIONS, d'une même stratégie et d'essais différents.
④ CONDITIONS D'ENTRÉE — ① chaque fichier de résultats porte exactement les champs du contrat
  `RESULTATS_DES_VERSIONS`, dont la partie de réglage (colonnes « _70 ») · ② il n'est pas vide, ne porte qu'une
  stratégie et qu'un essai, des identifiants uniques, et autant de lignes que sa colonne `versions_dans_l_essai` ·
  ③ tous les fichiers portent la même stratégie, des essais différents, et UNE seule valeur pour chacune des
  `COLONNES_COMMUNES_A_UN_TRI` du contrat (période, fin, barème, cours et leur empreinte, frontière 70/30, et depuis
  le 14-11-2026 l'empreinte de la fiche de base, écrite par JOUER) ·
  ④ tout nombre est fini ; une version à zéro opération porte un gain « 0.00 » et une réussite vide ; une version à
  durée « aucune » d'avant A-1106 porte VIDES, toutes ensemble, les quatre `CASES_DE_LA_PARTIE_DE_REGLAGE`, et toute
  autre version (durée chiffrée, ou « aucune » jouée depuis A-1106) n'en laisse vide aucune (hors la réussite à zéro
  opération ; réunion 5, R6-1) ·
  ⑤ le critère du tri existe, au REGISTRE ou, à défaut, dans le fichier provisoire, marqué « À DÉCIDER PAR
  JEAN-LUC », et ne lit que les `COLONNES_DU_TRI` du contrat. Le moindre manquement arrête tout, sans rien écrire.
⑤ SORTIE — UNE valeur : le code de sortie, 0 quand le fichier trié est écrit (même vide de versions retenues :
  c'est un résultat), 1 si un fichier de résultats est refusé, ou (lot E4-2, 05-12-2026) si la largeur du filtre
  large n'est pas lisible — « EN ATTENTE DU BANC » compris — ou si N dépasse les versions pour lesquelles p70 a été
  calculé, ou (lot C9a, 05-12-2026) si un autre essai déclaré de la même stratégie n'est pas rejoué en entier, ou si la
  largeur est une largeur d'ESSAI hors d'une racine déclarée jetable, 2 si le critère est introuvable ou illisible (le contrôle n'a pas pu tourner, R-734).
  [rend: 1]
⑥ TRAITEMENT — ① lire la ligne de commande · ② lire le critère (`lire_le_critere`) · ③ lire et contrôler chaque
  fichier de résultats (`lire_les_resultats`) · ④ exiger des conditions de jeu communes · ④bis recalculer la
  frontière 70/30 depuis le registre des stratégies et les cours joués (`frontiere_attendue`, par la même fonction
  que le juge et JOUER) et refuser tout écart · ⑤ compter les versions essayées par leur EMPREINTE de réglages,
  la colonne `empreinte_des_reglages` que JOUER écrit au jeu (`JUGE_DES_STRATEGIES.empreinte_des_reglages` de la fiche
  fusionnée, la seule définition ; superviseur R-759 du 14-11-2026, CARNET partie 1, §4.2) : une même version recopiée sous un autre essai ne compte qu'une fois et n'est écrite
  qu'une fois si ses chiffres sont les mêmes ; des chiffres différents pour les mêmes réglages arrêtent tout ·
  ⑤bis (lot E4-2, A-1301) lire les deux barres de la ligne E4-2 de la grille — N = versions essayées, la largeur du
  filtre large aux seuils en attente — et s'arrêter (code 1) si l'une ne tient pas ; AFFICHER la source de la largeur
  (80 caractères : une largeur d'ESSAI d'épreuve s'y lit en clair ; lot essai-largeur, 05-12-2026) ; ⑤ter (lot C9a)
  s'arrêter si un autre essai déclaré de la stratégie n'est pas rejoué en entier (`essais_de_l_idee_non_rejoues`), ou
  si la largeur est une largeur d'ESSAI dans une racine que `BANC_DES_STRATEGIES_SIMULEES.racine_jetable` ne dit pas
  jetable · ⑥ écarter toute version sans
  opération dans la partie de réglage, quel que soit le critère, et garder chaque autre version qui passe TOUTES les
  conditions (`passe_le_critere`, conditions de loi E4-3 et E4-2 comprises) · ⑦ écrire le fichier trié, par un fichier provisoire renommé à la fin · ⑧ afficher le bilan, dont
  (superviseur R-759 REU10 §7, 05-12-2026) la ligne « ÉCARTÉES PAR BARRE » : chaque écartée comptée une fois, à la
  PREMIÈRE barre qui l'écarte (BARRES_DU_TRI) ; une somme qui n'est pas le nombre des écartées → code 1.
⑦ UNITÉ — Les colonnes gardent l'unité de JOUER_LES_VERSIONS : gains en EUROS pour 100 000 € par opération,
  réussite en POURCENTS, opérations en NOMBRE ; le compte des versions essayées en VERSIONS.
⑧ POURQUOI — Des milliers de versions ne peuvent pas toutes passer le jugement complet, et plus on en essaie, plus
  l'une paraît bonne par chance : le juge doit connaître ce nombre pour placer la barre plus haut (A-541). Le tri ne
  lit QUE la partie de réglage (les 70 % les plus anciens, coupés par le module de jugement) : choisir sur les 30 %
  gardés pour le jugement ferait du jugement un examen déjà vu (relecteur neuf du 11-11-2026, D1). Le seuil
  est une décision de Jean-Luc, pas un réglage du code (A-541, R-743 ②) : tant qu'il ne l'a pas écrit au REGISTRE,
  le tri tourne sur une valeur provisoire, lue dans un fichier, et chaque ligne écrite le dit.
⑨ CE QUI CLOCHE — ① Le compte des versions essayées ne voit que les fichiers donnés sur la ligne de commande ; depuis
  le lot C9a (05-12-2026, option 2 de C9-21), un essai DÉCLARÉ de la même stratégie (tableau des variables au dépôt)
  qui n'est pas rejoué en entier arrête le tri — un essai sans tableau au dépôt, ou d'une fiche mère, n'est pas vu. Le registre des expériences qui compterait tout (A-226) n'est pas fait. Les lignes
  du registre des stratégies (le « k » de R-505) ne sont pas ajoutées : elles comptent d'autres choses (question
  à Jean-Luc, echanges/A_RELIRE_TRI.md). ② Une version dont la case lue par le critère est vide (zéro opération
  pour la réussite) est ÉCARTÉE et comptée à part comme « non mesurable » : le tri ne laisse pas passer ce qu'il ne
  peut pas mesurer ; ce choix est soumis à Jean-Luc ; une version sans opération dans la partie de réglage est
  toujours écartée (D2) ; une version à durée « aucune » aussi, sa raison écrite au bilan, tant que l'embargo sans
  durée maximale n'est pas tranché (phase 2 d'E1F, M-1) — ses quatre cases de réglage doivent être vides ENSEMBLE. ③ Le critère ne lit que les colonnes de la partie de réglage :
  un critère qui demanderait un calcul (gain moyen par opération, point mort) n'est pas possible sans une colonne
  de plus. ④ Le fichier trié garde l'ordre des fichiers lus : classer est le travail du bloc 5m ④.
⑩ EFFET — Écrit le fichier trié, via un fichier provisoire `.en_cours` effacé en cas d'échec s'il a été créé par ce
  lancement. Rien d'autre.
⑪ TERMINAISON — Sort du programme avec le code 0, 1 ou 2. Un de mes appels peut-il ne pas revenir ? Non : rien n'est
  lancé, seuls des fichiers locaux sont lus.
  [sort: oui]
⑫ DÉFINITIONS
  une version : une ligne du fichier de résultats, une stratégie dont chaque réglage n'a qu'une valeur.
  le critère du tri : une ou plusieurs conditions « colonne, comparaison, valeur » ; une version est retenue si
    elle les passe TOUTES.
  le REGISTRE : `gouvernance/REGISTRE_REGLES.md`, la loi du projet ; le critère y vit dans le tableau qui suit la
    ligne portant `MARQUE_DU_REGISTRE`.
  le fichier provisoire : `donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv`, lu seulement quand le REGISTRE ne
    porte pas le critère ; chaque ligne y porte le statut « À DÉCIDER PAR JEAN-LUC ».
"""
import csv
import hashlib
import math
import os
import re
import sys

sys.dont_write_bytecode = True

REGISTRE = "gouvernance/REGISTRE_REGLES.md"
MARQUE_DU_REGISTRE = "LES SEUILS DU TRI DES VARIANTES"
PROVISOIRE = "donnees/combinatoires/SEUIL_DU_TRI_PROVISOIRE.csv"
STATUT_PROVISOIRE = "À DÉCIDER PAR JEAN-LUC"
STATUT_DECIDE = "DÉCIDÉ AU REGISTRE"
# Le statut d'une décision de Jean-Luc consignée au BACKLOG, en attendant son tableau au REGISTRE : sa date, son heure
# et le numéro de l'action, par exemple « DÉCIDÉ PAR JEAN-LUC LE 12-11-2026 À 09h10 (A-708) ». C'est une FORME
# exigée, jamais une date écrite dans le code.
FORME_D_UNE_DECISION = r"^DÉCIDÉ PAR JEAN-LUC LE \d{2}-\d{2}-\d{4} À \d{2}h\d{2} \(A-\d+\)$"
COMPARAISONS = {">": lambda a, b: a > b, ">=": lambda a, b: a >= b,
                "<": lambda a, b: a < b, "<=": lambda a, b: a <= b}
AJOUTS = ["variantes_essayees", "essais_comptes", "critere_du_tri", "statut_du_critere"]
# Les quatre cases de la partie de réglage que JOUER laisse vides, toutes ensemble, pour une durée « aucune ».
CASES_DE_LA_PARTIE_DE_REGLAGE = ("operations_70", "gain_net_euros_70", "reussite_pourcents_exacte_70", "embargo_seances")
# Les raisons d'une version non mesurable, écrites au bilan (relecteur neuf E1F phase 2, m-3).
# (28-11-2026) le texte est gardé tel quel : des épreuves le lisent ; il ne vaut plus que pour une ligne d'avant A-1106
RAISON_AUCUNE = "durée « aucune » : embargo non tranché"
RAISON_ZERO = "zéro opération dans la partie de réglage"
RAISON_CASE_VIDE = "case lue par le critère vide"
# E4-2 (lot essai-e42, 05-12-2026 ; A-1301 ; superviseur R-759 du 05-12-2026, §3.2) : les raisons propres des deux moitiés
RAISON_P70 = "p70 non mesurée (case vide ou hors de [0, 1])"
# A-1668 (28-12-2026) : une p mesurée par l'ancien tirage au sort n'est plus une preuve ; la version se rejoue, elle ne passe jamais.
RAISON_HASARD_70 = "comparaison au hasard des 70 % non mesurée à météo égale (case vide, ou ancien calcul à rejouer : A-1668)"
# LES BARRES DU TRI, DANS L'ORDRE OÙ `passe_le_critere` LES JUGE (superviseur R-759 REU10 §7, 05-12-2026 : « TRIER
# affiche au bilan le compte des écartées PAR BARRE — un programme le dit, pas une supposition »). Chaque version
# écartée est comptée UNE fois, à la PREMIÈRE barre qui l'écarte (ne passe pas, ou ne se mesure pas) : la somme des
# comptes est le nombre des écartées. « non mesurable » est la barre d'entrée (durée « aucune » d'avant A-1106, zéro
# opération dans la partie de réglage).
BARRE_NON_MESURABLE = "non mesurable"
BARRE_E4_3 = "E4-3 (type de marché perdant)"
BARRE_GAIN = "gain (critère du tri)"
BARRE_P70 = "p70 < 1/N"
BARRE_FILTRE_LARGE = "filtre large"
BARRES_DU_TRI = (BARRE_NON_MESURABLE, BARRE_E4_3, BARRE_GAIN, BARRE_P70, BARRE_FILTRE_LARGE)
MARQUE_DES_BARRES = "ÉCARTÉES PAR BARRE"
# LES ÉCARTÉES QUE LA COMPARAISON À MÉTÉO ÉGALE N'A PAS PU JUGER (29-12-2026, relecture D1) : comptées sous « filtre large » comme les
# refusées, elles se redisent à part avec leur raison, chiffres retirés pour les réunir. Lue par FAIRE_LA_FICHE_COMPLETE.
MARQUE_DU_FILTRE_NON_MESURE = "FILTRE LARGE NON MESURÉ"
# LES ESSAIS DÉCLARÉS D'UNE IDÉE (lot C9a, 05-12-2026 ; option 2 de C9-21, A-1309) : les tableaux des variables VALIDÉS
# par Jean-Luc, entrée de DECLINER_LES_STRATEGIES, un par essai (« VARIABLES_DE_DECLINAISON_<STRATÉGIE>_<ESSAI>.csv »).
DOSSIER_DES_DECLINAISONS = os.path.join("donnees", "combinatoires")
PREFIXE_DES_DECLINAISONS = "VARIABLES_DE_DECLINAISON_"


def nombre(texte):
    """Lit un nombre écrit à la française ou à l'anglaise.

    ① RÔLE — Une seule lecture des nombres du critère et des résultats.
    ② CONTEXTE D'APPEL — `lire_le_critere` (la valeur du seuil), `lire_les_resultats` et `passe_le_critere`.
    ③ ENTRÉE — `texte` : « 0 », « 0,05 », « -138375.20 », « 1 000 ».
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le nombre, ou None si le texte est vide, n'est pas un nombre, ou n'est pas fini
      (« nan », « inf »).
      [rend: 1]
    ⑥ TRAITEMENT — ① ôter les espaces, y compris insécables · ② la virgule devient un point · ③ convertir ·
      ④ refuser un nombre non fini (relecteur neuf du 11-11-2026, D3 : un gain « inf » était retenu, un seuil « nan »
      vidait le tri avec le code 0).
    ⑦ UNITÉ — Celle du texte.
    ⑧ POURQUOI — Le REGISTRE écrit « 0,05 » (table de R-505) ; JOUER écrit « 0.00 ».
    ⑨ CE QUI CLOCHE — « 1,000 » se lit 1,0 et non mille : le REGISTRE n'emploie pas la virgule des milliers.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    t = (texte or "").replace(" ", "").replace(" ", "").replace(" ", "").replace(",", ".")
    if not t:
        return None
    try:
        x = float(t)
    except ValueError:
        return None
    return x if math.isfinite(x) else None


def table_apres_la_marque(lignes, marque):
    """Rend les lignes du premier tableau qui suit la ligne portant une marque, dans un texte au format Markdown.

    ① RÔLE — Trouver le critère du tri au REGISTRE, sans dépendre de sa position dans le fichier.
    ② CONTEXTE D'APPEL — `lire_le_critere`, une fois.
    ③ ENTRÉE — `lignes` : les lignes du REGISTRE · `marque` : le texte qui annonce le tableau.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : None si la marque est absente ; sinon la liste des rangées du tableau, chacune une liste
      de cases sans espaces de bord, l'en-tête en premier et la ligne de tirets ôtée (vide si aucun tableau ne suit).
      [rend: 1]
    ⑥ TRAITEMENT — ① chercher la première ligne qui contient la marque · ② sauter jusqu'à la première ligne qui
      commence par « | » · ③ lire les lignes consécutives qui commencent par « | » · ④ ôter la ligne de tirets.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Les seuils de R-505 vivent dans un tableau du REGISTRE (« LES SEUILS DE CETTE LOI ») ; le critère
      du tri suit la même forme, pour que Jean-Luc l'écrive comme les autres.
    ⑨ CE QUI CLOCHE — ① Une marque écrite deux fois : seule la première compte, et rien ne le signale ici —
      `lire_le_critere` refuse ce cas. ② Une barre verticale dans une case casse le découpage ; une rangée qui n'a
      pas autant de cases que l'en-tête est refusée par `lire_le_critere` (D9).
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    debut = next((i for i, l in enumerate(lignes) if marque in l), None)
    if debut is None:
        return None
    rangees, dedans = [], False
    for l in lignes[debut + 1:]:
        s = l.strip()
        if s.startswith("|"):
            dedans = True
            cases = [c.strip() for c in s.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cases):
                rangees.append(cases)
        elif dedans:
            break
    return rangees


def lire_le_critere(racine):
    """Lit le critère du tri au REGISTRE, ou à défaut dans le fichier provisoire.

    ① RÔLE — Donner au tri ses conditions sans qu'aucune ne soit écrite dans le code (A-541, R-743 ②).
    ② CONTEXTE D'APPEL — `main`, une fois ; les épreuves du tri, par import.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — TROIS valeurs : la liste des conditions, chacune un triplet (colonne, comparaison, valeur) ; le
      statut, `STATUT_DECIDE`, `STATUT_PROVISOIRE` ou le texte d'une décision à la `FORME_D_UNE_DECISION` ; la
      source lue, en texte (fichier et lignes).
      [rend: 3]
    ⑥ TRAITEMENT — ① lire le REGISTRE ; la marque y figure-t-elle ? · ② si oui : exiger UNE seule marque, un tableau
      d'en-tête « colonne | comparaison | valeur | source », au moins une rangée ; statut DÉCIDÉ · ③ sinon : lire le
      fichier provisoire, exiger les colonnes « colonne, comparaison, valeur, statut, source », au moins une ligne,
      et UN seul statut, « À DÉCIDER PAR JEAN-LUC » ou une décision datée renvoyant au BACKLOG
      (`FORME_D_UNE_DECISION`) · ④ pour chaque condition : colonne parmi
      `COLONNES_DU_TRI` du contrat (la partie de réglage seule), comparaison parmi `COMPARAISONS`, valeur numérique
      finie.
    ⑦ UNITÉ — La valeur a l'unité de sa colonne (euros, pourcents, opérations).
    ⑧ POURQUOI — Le REGISTRE fait foi : un critère écrit des deux côtés n'en a qu'un, celui du REGISTRE, et
      l'écran dit que le provisoire est ignoré. Le fichier provisoire ne peut pas se faire passer pour une
      décision : un statut qui n'est ni « À DÉCIDER PAR JEAN-LUC » ni une décision datée renvoyant au BACKLOG
      l'arrête. Décision de Jean-Luc du 12-11-2026 à 09h10 (« 1 », BACKLOG A-708) : le critère est « gain net > 0
      sur la part de réglage » ; son tableau au REGISTRE s'écrira à l'installation, d'ici là le fichier la porte. Plusieurs conditions sont permises parce
      que les critères proposés à Jean-Luc en combinent (echanges/A_RELIRE_TRI.md).
    ⑨ CE QUI CLOCHE — Le REGISTRE est cherché à son chemin fixe ; un second exemplaire ailleurs ne serait pas vu.
    ⑩ EFFET — Lit deux fichiers au plus ; affiche si le provisoire est ignoré.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur tout critère absent ou mal écrit.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as contrat
    lignes = open(os.path.join(racine, REGISTRE), encoding="utf-8").read().splitlines()
    f_prov = os.path.join(racine, PROVISOIRE)
    table = table_apres_la_marque(lignes, MARQUE_DU_REGISTRE)
    if table is not None:
        if sum(MARQUE_DU_REGISTRE in l for l in lignes) != 1:
            raise ValueError("la marque « %s » figure plusieurs fois au REGISTRE" % MARQUE_DU_REGISTRE)
        if not table or [c.lower() for c in table[0]] != ["colonne", "comparaison", "valeur", "source"]:
            raise ValueError("le tableau qui suit « %s » au REGISTRE n'a pas l'en-tête « colonne | comparaison | "
                             "valeur | source »" % MARQUE_DU_REGISTRE)
        courtes = [r for r in table[1:] if len(r) != 4]
        if courtes:
            # UNE RANGÉE COURTE EST UN CRITÈRE ILLISIBLE, PAS UNE KeyError (relecteur neuf du 11-11-2026, D9)
            raise ValueError("le tableau « %s » au REGISTRE a une rangée de %d case(s) au lieu de 4 : %s"
                             % (MARQUE_DU_REGISTRE, len(courtes[0]), courtes[0]))
        brutes = [dict(zip(["colonne", "comparaison", "valeur", "source"], r)) for r in table[1:]]
        statut, source = STATUT_DECIDE, "%s, tableau « %s »" % (REGISTRE, MARQUE_DU_REGISTRE)
        if os.path.exists(f_prov):
            print("LE REGISTRE PORTE LE CRITÈRE : le fichier provisoire %s est IGNORÉ" % PROVISOIRE)
    else:
        if not os.path.exists(f_prov):
            raise ValueError("aucun critère du tri : ni « %s » au REGISTRE, ni %s" % (MARQUE_DU_REGISTRE, PROVISOIRE))
        lecteur = csv.DictReader(open(f_prov, encoding="utf-8-sig"))
        if lecteur.fieldnames != ["colonne", "comparaison", "valeur", "statut", "source"]:
            raise ValueError("%s : en-tête %s au lieu de colonne, comparaison, valeur, statut, source"
                             % (PROVISOIRE, lecteur.fieldnames))
        brutes = list(lecteur)
        if any(None in b or None in b.values() for b in brutes):
            raise ValueError("%s : une ligne n'a pas autant de cases que l'en-tête" % PROVISOIRE)
        statuts = {(b.get("statut") or "").strip() for b in brutes}
        mauvais = [x for x in statuts if x != STATUT_PROVISOIRE and not re.match(FORME_D_UNE_DECISION, x)]
        if mauvais or len(statuts) > 1:
            raise ValueError("%s : statut « %s » ; il faut UN seul statut, « %s » ou une décision datée renvoyant au "
                             "BACKLOG (« DÉCIDÉ PAR JEAN-LUC LE JJ-MM-AAAA À HHhMM (A-nnn) ») — une décision s'écrit "
                             "au REGISTRE ou se consigne au BACKLOG" % (PROVISOIRE, sorted(statuts), STATUT_PROVISOIRE))
        statut, source = (statuts.pop() if statuts else STATUT_PROVISOIRE), PROVISOIRE
    if not brutes:
        raise ValueError("le critère du tri (%s) n'a aucune condition" % source)
    conditions = []
    for b in brutes:
        col, comp, val = b["colonne"].strip(), b["comparaison"].strip(), nombre(b["valeur"])
        if col not in contrat.COLONNES_DU_TRI:
            raise ValueError("critère du tri (%s) : la colonne « %s » n'est pas une colonne de la partie de réglage "
                             "(permises : %s) — le tri ne lit jamais les 30 %% gardés pour le jugement"
                             % (source, col, ", ".join(contrat.COLONNES_DU_TRI)))
        if comp not in COMPARAISONS:
            raise ValueError("critère du tri (%s) : comparaison « %s » inconnue (permises : %s)"
                             % (source, comp, " ".join(COMPARAISONS)))
        if val is None:
            raise ValueError("critère du tri (%s) : la valeur « %s » n'est pas un nombre fini" % (source, b["valeur"]))
        conditions.append((col, comp, val))
    return conditions, statut, source


def lire_les_resultats(chemin, contrat):
    """Lit un fichier de résultats de JOUER_LES_VERSIONS et refuse ce qui ne tient pas.

    ① RÔLE — Garantir que le tri compte et compare sur un fichier complet et cohérent.
    ② CONTEXTE D'APPEL — `main`, une fois par fichier de résultats ; les épreuves du tri, par import.
    ③ ENTRÉE — `chemin` : le fichier · `contrat` : le module `CONTRATS_DES_FICHIERS`.
    ④ CONDITIONS D'ENTRÉE — Le fichier existe.
    ⑤ SORTIE — UNE valeur : la liste des lignes, chacune un dictionnaire.
      [rend: 1]
    ⑥ TRAITEMENT — ⓪ refuser un fichier d'ESSAI (A-863) : il porte la colonne CONTRATS.COLONNE_DU_STATUT_D_ESSAI, ou
      une case qui contient CONTRATS.STATUT_D_ESSAI (« ESSAI — NI RÉSULTAT NI SÉLECTION ») ; un essai n'est ni un
      résultat ni une sélection · ① exiger exactement les champs du contrat (un fichier d'avant le 11-11-2026, sans partie de
      réglage, est refusé) · ② exiger au moins une ligne, une seule stratégie, un seul essai, des identifiants
      uniques, et `versions_dans_l_essai` égal au nombre de lignes · ③ pour la période entière ET pour la partie de
      réglage : un nombre entier positif ou nul d'opérations, un gain fini, et, à zéro opération, un gain nul et une
      réussite vide ; ailleurs une réussite finie · ④ durée « aucune » (lue par `COMMUN.lire_horizon_ou_aucune`) :
      les quatre cases de la partie de réglage vides ENSEMBLE, sinon ARRÊT (toutes remplies, ou en partie) ; durée
      chiffrée : `operations_70`, `gain_net_euros_70` et `embargo_seances` jamais vides, sinon ARRÊT, et
      `embargo_seances` un entier ≥ 0 (lu par isdigit, comme les opérations), sinon ARRÊT ; toute version :
      `empreinte_des_reglages` et `empreinte_de_la_fiche` en seize hexadécimaux, sinon ARRÊT (14-11-2026) ; la partie de
      réglage d'une version « aucune » n'est pas lue plus avant (superviseur R-759 E1F phase 2, M-1) ; depuis le
      27-11-2026 (lot L1-CORR, A-1078), une version « aucune » dont les trois colonnes de la période sont vides
      ENSEMBLE est une version NON JOUÉE (JOUER refuse de la jouer : largeur de bande non tranchée) : rien de ses
      chiffres n'est lu. DEPUIS LE 28-11-2026 (A-1106, lot L1CORR2), une version « aucune » est jouée et coupée par la
      purge : ses quatre cases remplies se lisent comme celles d'une durée chiffrée ; vides ensemble, c'est une ligne
      d'avant, lue comme avant ; remplies en partie, ARRÊT.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Le nombre de versions essayées est la moitié du travail du tri (A-541) : un fichier tronqué
      le fausserait sans bruit. JOUER annonce le nombre de versions de l'essai sur chaque ligne ; il est relu ici.
    ⑨ CE QUI CLOCHE — Le contenu des réglages (tp, sl, horizon, univers) n'est pas contrôlé : JOUER le fait. La
      colonnes `empreinte_des_reglages` et `empreinte_de_la_fiche` ne sont contrôlées que dans leur FORME (seize hexadécimaux), jamais recalculée : le
      tri ne relit pas la fiche (elle peut avoir changé depuis le jeu) ; une empreinte fausse écrite par JOUER passerait.
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur le premier défaut.
      [sort: non]
    """
    nom = os.path.basename(chemin)
    lecteur = csv.DictReader(open(chemin, encoding="utf-8-sig"))
    champs = lecteur.fieldnames or []
    # UN ESSAI N'EST NI UN RÉSULTAT NI UNE SÉLECTION (A-863, décision de Jean-Luc du 16-11-2026 à 20h46) : refusé avant
    # toute autre lecture, par sa colonne ou par sa marque dans une case quelconque.
    _marque = contrat.STATUT_D_ESSAI
    if contrat.COLONNE_DU_STATUT_D_ESSAI in champs or any(
            _marque in (c or "") for c in champs) or any(
            _marque in (x or "") for l in csv.reader(open(chemin, encoding="utf-8-sig")) for x in l):
        raise ValueError("%s : fichier d'ESSAI (%s) : %s, jamais trié" % (nom, contrat.COLONNE_DU_STATUT_D_ESSAI, _marque))
    exiges = list(contrat.RESULTATS_DES_VERSIONS)
    manquants = [c for c in exiges if c not in champs]
    hors = [c for c in champs if c not in contrat.RESULTATS_DES_VERSIONS]
    if manquants or hors:
        raise ValueError("%s : champs absents %s, champs hors contrat %s" % (nom, manquants, hors))
    lignes = list(lecteur)
    if not lignes:
        raise ValueError("%s : aucune version" % nom)
    if len({l["strategie"] for l in lignes}) != 1 or len({l["essai"] for l in lignes}) != 1:
        raise ValueError("%s : plusieurs stratégies ou essais" % nom)
    ids = [l["id_version"] for l in lignes]
    if len(set(ids)) != len(ids):
        raise ValueError("%s : identifiants de version en double" % nom)
    annonces = {l["versions_dans_l_essai"] for l in lignes}
    if annonces != {str(len(lignes))}:
        raise ValueError("%s : annonce %s versions et en porte %d" % (nom, sorted(annonces), len(lignes)))
    import COMMUN   # chargé depuis la racine, comme le contrat (`lire_le_critere` a placé `programmes/` en tête)
    for l in lignes:
        # LA PARTIE DE RÉGLAGE D'UNE DURÉE « AUCUNE » EST VIDE, ET TOUTE VIDE (superviseur R-759 E1F phase 2, M-1) :
        # JOUER laisse vides les quatre cases tant que Jean-Luc n'a pas tranché l'embargo sans durée maximale. La
        # durée se lit par le lecteur de JOUER (`lire_horizon_ou_aucune`), jamais par une comparaison de texte.
        aucune = COMMUN.lire_horizon_ou_aucune(l["horizon"]) is COMMUN.HORIZON_AUCUNE
        remplies = [c for c in CASES_DE_LA_PARTIE_DE_REGLAGE if (l[c] or "").strip()]
        # DEPUIS LE 28-11-2026 (A-1106) une durée « aucune » est JOUÉE et coupée par la purge : sa partie de réglage est
        # chiffrée comme celle d'une durée chiffrée. La ligne d'avant (cases vides ENSEMBLE, version non jouée) reste lue.
        ancienne_aucune = aucune and not remplies
        # RÉUNION 5 (04-12-2026, R6-1 du RELU Cowork c2db2c4d5 ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC, A-1160) : une durée
        # « aucune » chiffrée suit la règle de toute version, écrite au ④ de l'en-tête — « une version à zéro opération
        # porte un gain « 0.00 » et une réussite vide » (JOUER_LES_VERSIONS l'écrit ainsi pour toutes les durées).
        # Sans opération dans la partie de réglage, la réussite est donc la SEULE case attendue vide ; avant, l'arrêt
        # exigeait les quatre et refusait la vraie ligne C5E10-OBS-V1-E01-0061 (« aucune », 0 opération, réussite
        # vide : Enchainer, passage 47219395336). Une réussite ÉCRITE à zéro opération reste refusée plus bas.
        attendues = [c for c in CASES_DE_LA_PARTIE_DE_REGLAGE
                     if not (c == "reussite_pourcents_exacte_70" and (l["operations_70"] or "").strip().isdigit()
                             and int(l["operations_70"].strip()) == 0)]
        if aucune and remplies and any(c not in remplies for c in attendues):
            raise ValueError("%s : %s, durée « aucune » dont les cases de la partie de réglage sont vides en partie "
                             "seulement (remplies : %s) : vides toutes ensemble, ou c'est un défaut d'écriture"
                             % (nom, l["id_version"], ", ".join(remplies)))
        vides = [c for c in ("operations_70", "gain_net_euros_70", "embargo_seances") if not (l[c] or "").strip()]
        if not ancienne_aucune and vides:
            raise ValueError("%s : %s, case(s) vide(s) %s sur une version à durée chiffrée : seule une durée « aucune » "
                             "laisse la partie de réglage vide" % (nom, l["id_version"], ", ".join(vides)))
        # L'EMBARGO D'UNE VERSION CHIFFRÉE EST UN NOMBRE DE SÉANCES, ENTIER ≥ 0 (relecture Cowork du 14-11-2026, N-4 ;
        # superviseur R-759 E1F) : lu comme les opérations (isdigit), sinon le fichier trié recopierait « abc ».
        # LES DEUX EMPREINTES ÉCRITES PAR JOUER (CARNET partie 1, 14-11-2026) : seize caractères hexadécimaux, sinon
        # ARRÊT — `empreinte_des_reglages` est la clé du compte des versions ; `empreinte_de_la_fiche` est une colonne
        # commune, et une case VIDE partout y ferait une seule valeur qui passe (relecture Cowork du 14-11-2026, D-4 :
        # deux fichiers à case vide, module au code changé, le tri mêlait 6 versions, code 0).
        for col in ("empreinte_des_reglages", "empreinte_de_la_fiche"):
            if not re.fullmatch(r"[0-9a-f]{16}", l[col] or ""):
                raise ValueError("%s : %s, %s illisible « %s » : seize caractères hexadécimaux, écrits par JOUER au jeu, "
                                 "sont attendus" % (nom, l["id_version"], col, l[col]))
        if not ancienne_aucune and not l["embargo_seances"].strip().isdigit():
            raise ValueError("%s : %s, embargo_seances illisible « %s » sur une version à durée chiffrée : un nombre "
                             "entier de séances, positif ou nul, est attendu" % (nom, l["id_version"], l["embargo_seances"]))
        # UNE VERSION « SANS DÉLAI » JAMAIS JOUÉE (27-11-2026, lot L1-CORR ; R-505 v2, étape 3 ⑥ ; A-764) : JOUER écrit
        # sa ligne SANS AUCUN CHIFFRE ; ses colonnes de la période vides ENSEMBLE se lisent « non jouée », et rien de plus
        # n'est lu. Une seule case remplie parmi les trois retombe dans le contrôle d'avant, qui l'arrête.
        non_jouee = ancienne_aucune and not any((l[c] or "").strip() for c in ("operations", "reussite_pourcents_exacte",
                                                                               "gain_net_euros"))
        for suffixe in (() if non_jouee else ("",) if ancienne_aucune else ("", "_70")):
            ops = l["operations" + suffixe].strip()
            if not ops.isdigit():
                raise ValueError("%s : %s, nombre d'opérations%s illisible « %s »" % (nom, l["id_version"], suffixe, ops))
            gain = nombre(l["gain_net_euros" + suffixe])
            if gain is None:
                raise ValueError("%s : %s, gain%s illisible ou non fini « %s »"
                                 % (nom, l["id_version"], suffixe, l["gain_net_euros" + suffixe]))
            reussite = l["reussite_pourcents_exacte" + suffixe].strip()
            if int(ops) == 0 and (gain != 0 or reussite):
                raise ValueError("%s : %s, zéro opération%s mais un gain ou une réussite écrits"
                                 % (nom, l["id_version"], suffixe))
            if int(ops) > 0 and nombre(reussite) is None:
                raise ValueError("%s : %s, réussite%s illisible ou non finie « %s »"
                                 % (nom, l["id_version"], suffixe, reussite))
    return lignes


def raison_du_hasard_non_mesure(ligne):
    """Rend pourquoi la comparaison à météo égale d'une version n'a rien conclu, sans ses chiffres.

    ① RÔLE — Réunir les versions écartées pour la même raison.
    ② CONTEXTE D'APPEL — `trier`, pour une version que cette comparaison écarte sans l'avoir jugée ; `FAIRE_LA_FICHE_COMPLETE.limites_du_hasard`.
    ③ ENTRÉE — `ligne` : une ligne de résultats de JOUER_LES_VERSIONS (cases raison_e4_2_70, tirages_hasard_70).
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte. Exemple : « hasard : pas assez d'achats comparables : 12, il en faut 20 » → « pas assez
      d'achats comparables : …, il en faut … ».
      [rend: 1]
    ⑥ TRAITEMENT — la case raison_e4_2_70 après « hasard : » ; chaque nombre isolé remplacé par « … » ; case vide : ancien calcul s'il y a un
      nombre de tirages, sinon « raison non écrite ».
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Avec leurs chiffres, cent réglages donneraient cent raisons.
    ⑨ CE QUI CLOCHE — JOUER coupe la raison à 160 signes.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as _C
    texte = (ligne.get(_C.COLONNE_RAISON_E4_2_70) or "").partition("hasard : ")[2]
    if not texte:
        return "ancien calcul, à rejouer" if (ligne.get(_C.COLONNE_TIRAGES_HASARD_70) or "").strip().isdigit() else "raison non écrite"
    return re.sub(r"(?<![\w-])\d+(?:,\d+)?(?![\w-])", "…", texte)


def _premiere_barre(barre, nom):
    """Note `nom` dans la liste `barre` si elle est donnée et encore vide : la PREMIÈRE barre qui écarte une version.

    ① RÔLE — Le compte par barre du bilan (BARRES_DU_TRI).
    ② CONTEXTE D'APPEL — `passe_le_critere`, à chaque point où une version cesse de passer.
    ③ ENTRÉE — `barre` : None, ou une liste que l'appelant passe vide · `nom` : un des noms de BARRES_DU_TRI.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Aucune valeur.
      [rend: rien]
    ⑥ TRAITEMENT — Ajouter `nom` si la liste existe et est vide.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Superviseur R-759 REU10 §7 : le tri dit quelle barre a vidé un tri ; UNE barre par version, pour que
      la somme fasse le nombre des écartées.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Modifie `barre`.
    ⑪ TERMINAISON — Rend la main.
      [sort: non]
    """
    if barre is not None and not barre:
        barre.append(nom)


def passe_le_critere(ligne, conditions, barres, barre=None):
    """Dit si une version passe toutes les conditions du critère.

    ① RÔLE — La seule comparaison d'une version au seuil.
    ② CONTEXTE D'APPEL — `main`, une fois par version ; les épreuves du tri.
    ③ ENTRÉE — `ligne` : une version · `conditions` : la liste rendue par `lire_le_critere` · `barres` : les deux
      barres d'E4-2 (lot essai-e42, 05-12-2026), un dictionnaire {« N » : le nombre de versions ESSAYÉES (entier ≥ 1),
      « largeur » : la largeur du filtre large lue par `MODULE_CONTROLE_2_DU_HASARD.largeur_du_filtre_large`
      (probabilité dans ]0, 1[)} — OBLIGATOIRE : la condition est de LOI, aucun appel ne s'en passe · `barre`
      (superviseur R-759 REU10 §7) : None, ou une liste VIDE qui reçoit le nom de la PREMIÈRE barre (BARRES_DU_TRI)
      qui écarte la version ; elle reste vide si la version passe, et AUSSI aux deux sorties d'entrée (durée
      « aucune » d'avant A-1106, zéro opération) : `main` les range alors en BARRE_NON_MESURABLE.
    ④ CONDITIONS D'ENTRÉE — La ligne a passé `lire_les_resultats` ; `barres` bien formé, sinon ValueError.
    ⑤ SORTIE — TROIS valeurs : vrai si TOUTES les conditions sont passées ; vrai si la version est « non
      mesurable » (elle ne passe pas) ; la RAISON, en texte (RAISON_AUCUNE, RAISON_ZERO, RAISON_CASE_VIDE, RAISON_P70,
      RAISON_HASARD_70, plusieurs jointes par « ; » dans cet ordre), vide quand la version
      est mesurable.
      [rend: 3]
    ⑥ TRAITEMENT — ⓪ durée « aucune » (lue par `COMMUN.lire_horizon_ou_aucune`) dont la partie de réglage est VIDE (ligne
      d'avant le 28-11-2026 : depuis A-1106 elle est jouée et chiffrée, et se trie comme les autres) → non mesurable,
      RAISON_AUCUNE, AVANT toute condition : sa partie de réglage n'existe pas tant que l'embargo n'est pas tranché (superviseur
      R-759 E1F phase 2, M-1 : ne pas compter sur une case vide, une condition sur une autre colonne passerait) ·
      ① zéro opération dans la partie de réglage → non mesurable, ne passe JAMAIS, quel que soit le
      critère (relecteur neuf du 11-11-2026, D2 : « gain_net_euros >= 0 » retenait une version sans opération) ·
      ①bis (réunion 2, E4-3) la case `types_perdants_70` : plus de zéro → ne passe pas ; vide, ou autre chose qu'un
      entier ≥ 0 écrit en chiffres (réunion 3, N19 : « −1 », « −0 », « 0.5 ») → non mesurable ·
      ①ter (lot E4-2, ligne E4-2 de la grille, A-1301) : p70 (case vide ou hors de [0, 1] → non mesurable, RAISON_P70)
      jugée par `MODULE_CONTROLE_2_DU_HASARD.juger_la_barre(p70, None, 1 ÷ N)` ; p_hasard_70 jugée par
      `juger_la_barre(p_hasard_70, None, largeur)` si tirages_hasard_70 porte le mot SANS_TIRAGE_A_METEO_EGALE ; vide, illisible, ou
      mesurée par l'ancien tirage (un nombre) → non mesurable, RAISON_HASARD_70 (A-1668) ; BLOQUE → ne passe pas · UNE p70 NON MESURÉE (RAISON_P70) note la barre BARRE_NON_MESURABLE,
      jamais « p70 < 1/N », qu'elle n'a pas affrontée (condition 4 de l'économètre, passe 5 des experts du 17-12-2026,
      A-1518 : 21 p70 vides comptées sous « p70 < 1/N » au passage 50092219395) ; si une barre précédente l'a déjà
      écartée, celle-là reste · LE HASARD NON MESURÉ (RAISON_HASARD_70) reste compté
      sous « filtre large » ; le changer est une décision à part (A-1518, ⑨) ·
      ② pour chaque condition : lire la case ; vide → non mesurable, ne passe pas ; sinon comparer.
    ⑦ UNITÉ — Celle de chaque colonne ; p70, p_hasard_70 et la largeur sont des probabilités.
    ⑧ POURQUOI — « Toutes » plutôt qu'« une » : chaque condition est une exigence ; ce choix est soumis à
      Jean-Luc avec les critères (echanges/A_RELIRE_TRI.md). E4-2 : A-781 (Jean-Luc, 14-11-2026 à 16h52, p70 < 1/N,
      N = nombre de versions essayées) et A-1081 / A-1301 (filtre large, largeur calculée par le banc) — conditions de
      LOI, comme E4-3, pas des seuils du critère A-708 ; les inégalités strictes vivent dans `juger_la_barre` (R-708).
    ⑨ CE QUI CLOCHE — Voir ⑨ ② de l'en-tête : la case vide écarte. E4-2 : p70 a été calculé par JOUER au seuil
      1 ÷ versions de SON essai ; `main` s'arrête si N dépasse ce nombre (essais réunis), cette fonction ne le revoit pas.
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    import COMMUN
    # une durée « aucune » n'est non mesurable que sur une ligne d'avant A-1106 (28-11-2026), partie de réglage vide
    if (COMMUN.lire_horizon_ou_aucune(ligne.get("horizon")) is COMMUN.HORIZON_AUCUNE
            and not any((ligne.get(c) or "").strip() for c in CASES_DE_LA_PARTIE_DE_REGLAGE)):
        return False, True, RAISON_AUCUNE
    ops70 = (ligne.get("operations_70") or "").strip()
    if ops70.isdigit() and int(ops70) == 0:      # le NOMBRE, pas le texte : « 00 » est zéro (relecteur, tour 2, N4)
        return False, True, RAISON_ZERO
    passe, non_mesurable = True, False
    # LA CONDITION 3 DE L'ÉTAPE 4 (réunion 2, 03-12-2026 ; ligne E4-3, loi R-505 v2 : « pas de perte à coup sûr dans un
    # type de marché OÙ LA VERSION JOUE », A-1079, A-1220) : une condition de la LOI, pas un seuil choisi — elle ne vit
    # pas dans le critère du REGISTRE. Plus de zéro type perdant → ne passe pas ; case vide (contrôle INCONNU) → non
    # mesurable, ne passe pas.
    import CONTRATS_DES_FICHIERS as _C
    perdants = nombre(ligne.get(_C.COLONNE_DES_TYPES_PERDANTS_70))
    # RÉUNION 3 (N19 du superviseur de la réunion 2) : un COMPTE est un entier ≥ 0 ; « −1 », « −0 », « 0.5 » ne sont
    # pas des comptes → non mesurable (avant : « −1 » et « −0 » passaient)
    texte_p = str(ligne.get(_C.COLONNE_DES_TYPES_PERDANTS_70) or "").strip()
    if perdants is None or not texte_p.isdigit():
        passe, non_mesurable = False, True
    elif perdants > 0:
        passe = False
    if not passe:
        _premiere_barre(barre, BARRE_E4_3)
    for col, comp, val in conditions:
        x = nombre(ligne.get(col))
        if x is None:
            passe, non_mesurable = False, True
        elif not COMPARAISONS[comp](x, val):
            passe = False
    if not passe:
        _premiere_barre(barre, BARRE_GAIN)
    raisons = [RAISON_CASE_VIDE] if non_mesurable else []
    # E4-2 (lot essai-e42, 05-12-2026 ; ligne E4-2 de la grille R-505 v2 : « gain net et pas de justesse : p70 < 1/N, et
    # meilleur que le jour au hasard avec un filtre LARGE » ; A-781, A-1081, A-1301) : deux conditions de LOI, jugées par
    # la seule comparaison `juger_la_barre` (R-708 ; superviseur R-759 du 05-12-2026, condition ⑥)
    import MODULE_CONTROLE_2_DU_HASARD as _C2
    if not isinstance(barres, dict) or isinstance(barres.get("N"), bool) or not isinstance(barres.get("N"), int) \
            or barres["N"] < 1 or not isinstance(barres.get("largeur"), float) or not 0.0 < barres["largeur"] < 1.0:
        raise ValueError("passe_le_critere : barres d'E4-2 mal formées : %r" % (barres,))
    p70 = nombre(ligne.get(_C.COLONNE_P70))
    if p70 is None or not 0.0 <= p70 <= 1.0:
        passe, non_mesurable = False, True
        raisons.append(RAISON_P70)
        # CONDITION 4 DE L'ÉCONOMÈTRE (passe 5 des experts, 17-12-2026 ; A-1518) : une p70 non mesurée n'a jamais affronté
        # la barre 1/N ; elle se compte sous « non mesurable », pas sous « p70 < 1/N » (21 versions sur 168 mal rangées
        # au passage 50092219395). Sans effet sur l'issue : elle ne passe pas, comme avant.
        _premiere_barre(barre, BARRE_NON_MESURABLE)
    elif _C2.juger_la_barre(p70, None, 1.0 / barres["N"])[0] != "PASSE":
        passe = False
    if not passe:
        _premiere_barre(barre, BARRE_P70)
    p_h = nombre(ligne.get(_C.COLONNE_P_HASARD_70))
    t_h = str(ligne.get(_C.COLONNE_TIRAGES_HASARD_70) or "").strip()
    etat_h = "INCONNU"
    if p_h is not None and 0.0 <= p_h <= 1.0 and t_h == _C.SANS_TIRAGE_A_METEO_EGALE:
        etat_h = _C2.juger_la_barre(p_h, None, barres["largeur"])[0]      # A-1668 : sans tirage
    if etat_h == "INCONNU":
        passe, non_mesurable = False, True
        raisons.append(RAISON_HASARD_70)
    elif etat_h != "PASSE":
        passe = False
    if not passe:
        _premiere_barre(barre, BARRE_FILTRE_LARGE)
    return passe, non_mesurable, " ; ".join(raisons)


def texte_du_critere(conditions):
    """Écrit le critère en une ligne lisible, recopiée dans chaque ligne du fichier trié.

    ① RÔLE — Que chaque version retenue dise sous quel critère elle l'a été (R-743 ① : un verdict nomme sa grille).
    ② CONTEXTE D'APPEL — `main`, une fois.
    ③ ENTRÉE — `conditions` : la liste rendue par `lire_le_critere`.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le texte, conditions jointes par « ET ».
      [rend: 1]
    ⑥ TRAITEMENT — « colonne comparaison valeur » pour chaque condition.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un fichier trié lu dans six mois doit dire son critère sans rien ouvrir d'autre.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend toujours la main.
      [sort: non]
    """
    return " ET ".join("%s %s %s" % (c, o, repr(v)) for c, o, v in conditions)


# Les chiffres que deux versions de mêmes réglages doivent porter à l'identique pour n'être comptées qu'une fois. Les
# deux colonnes « à part » (positions encore ouvertes à la fin des cours) en sont depuis la phase 2 d'E1F (relecteur
# neuf, m-1) : deux jeux qui ne mettent pas à part les mêmes positions ne sont pas le même jeu.
CHIFFRES_D_UNE_VERSION = ("operations", "reussite_pourcents_exacte", "gain_net_euros", "operations_70",
                          "reussite_pourcents_exacte_70", "gain_net_euros_70",
                          "operations_a_part_fin_des_donnees", "gain_net_euros_a_part_fin_des_donnees",
                          # E4-2 (lot essai-e42, 05-12-2026 ; superviseur R-759, §3.2) : les noms vivent au contrat
                          # (COLONNE_P70, COLONNE_P_HASARD_70, COLONNE_TIRAGES_HASARD_70) ; recopiés ici en texte parce
                          # que ce tuple se lit avant l'import du contrat de la racine — l'épreuve E5 les confronte ;
                          # M-2 (13-12-2026) : COLONNE_PLACEMENTS_HASARD_70, confrontée par l'épreuve E7 du motif
                          "p70", "p_hasard_70", "tirages_hasard_70", "placements_log10_hasard_70")


def frontiere_attendue(racine, ligne):
    """Recalcule, depuis le registre des stratégies et les cours nommés, la frontière que le juge appliquera.

    ① RÔLE — Garantir que les colonnes « _70 » d'un fichier de résultats sont bien les années de réglage de la
      fiche TELLE QU'ELLE EST AU REGISTRE AUJOURD'HUI, et non celles d'une période changée depuis le jeu.
    ② CONTEXTE D'APPEL — `main`, une fois (toutes les lignes portent les mêmes conditions communes) ; les épreuves.
    ③ ENTRÉE — `racine` : la racine du dépôt · `ligne` : une ligne du fichier de résultats (stratégie, cours joués
      et leur empreinte, début de période, fin écrite dans la fiche).
    ④ CONDITIONS D'ENTRÉE — Sous la racine : le juge, le module de jugement, le contrat, le registre des
      stratégies, le référentiel et le fichier de cours nommé.
    ⑤ SORTIE — UNE valeur : la frontière attendue, AAAA-MM-JJ.
      [rend: 1]
    ⑥ TRAITEMENT — ① lire la DERNIÈRE ligne de la fiche (n°83) par `fiches_du_registre` du contrat · ② ses bornes
      par `porte_0` du juge, qui doivent être le début et la fin écrits dans le fichier · ③ exiger que le fichier de
      cours existe et que ses séances jusqu'à la fin de la fiche portent l'empreinte écrite
      (`empreinte_des_cours_jusqu_a` de JOUER ; une séance ajoutée après la fin ne compte pas, M2) · ④ lire ses séances par `lire_par_le_lecteur` du juge, comme JOUER
      et le juge · ⑤ demander la frontière à `frontiere_de_la_fiche` du module de jugement, la seule fonction qui
      l'établit.
    ⑦ UNITÉ — Des dates.
    ⑧ POURQUOI — Relecteur neuf de la mission TRI, tour 2, N1 MAJEUR : un fichier joué avant un changement de la
      période de la fiche, ou sur d'autres cours, faisait choisir sur les 30 % du juge ; superviseur R-759 du
      12-11-2026 : le tri recalcule depuis le registre et REFUSE tout écart, par la même fonction que le juge et
      JOUER (R-708) — et non par une comparaison de plus entre fichiers.
    ⑨ CE QUI CLOCHE — ① Le juge n'est lancé que comme bibliothèque : si son `main` lisait autrement les cours, ce
      contrôle ne le verrait pas ; l'épreuve J10 compare la frontière écrite par JOUER à celle que le juge imprime.
      ② Lit tout le fichier de cours (quelques secondes sur le maître, davantage sur 20 ans).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; lève ValueError sur tout écart.
      [sort: non]
    """
    import CONTRATS_DES_FICHIERS as contrat
    import JUGE_DES_STRATEGIES as J
    sid = ligne["strategie"]
    fiche = contrat.fiches_du_registre(os.path.join(racine, contrat.REGISTRE_DES_STRATEGIES)).get(sid)
    if fiche is None:
        raise ValueError("fiche %s absente du registre des stratégies : frontière impossible à vérifier" % sid)
    ok, manques, bornes = J.porte_0(fiche)
    if not ok:
        raise ValueError("la porte 0 refuse la fiche %s : %s" % (sid, manques))
    if (ligne["periode_debut"], ligne["fin_ecrite_dans_la_fiche"]) != tuple(bornes):
        raise ValueError("la fiche %s a changé de période depuis le jeu : %s -> %s au registre, %s -> %s dans les "
                         "résultats" % (sid, bornes[0], bornes[1], ligne["periode_debut"],
                                        ligne["fin_ecrite_dans_la_fiche"]))
    f_cours = os.path.join(racine, ligne["cours_joues"])
    if not os.path.isfile(f_cours):
        raise ValueError("fichier de cours joué introuvable : %s" % ligne["cours_joues"])
    import JOUER_LES_VERSIONS as jouer_
    # L'EMPREINTE PORTE SUR LES SÉANCES JUSQU'À LA FIN DE LA FICHE (M2, 12-11-2026), calculée par la fonction de JOUER
    emp = jouer_.empreinte_des_cours_jusqu_a(f_cours, bornes[1])
    if emp != ligne["empreinte_des_cours"]:
        # LE MESSAGE NE DIT QUE CE QUI EST MESURÉ (relecteur du tour 4, m2 ; superviseur R-759 du tour 5) : deux causes
        # possibles, un seul remède. Ni version ni détection d'un ancien format : il n'a jamais existé sur main.
        raise ValueError("l'empreinte des cours %s jusqu'à la fin de la fiche (%s) diffère de celle des résultats (%s) "
                         ": soit les cours de la période ont changé, soit le fichier a été écrit par une version "
                         "antérieure de JOUER — à rejouer" % (ligne["cours_joues"], emp, ligne["empreinte_des_cours"]))
    mnemo = J.table_mnemoniques(J.trouver(racine, "REFERENTIEL_VALEURS"))
    cours, _ = J.lire_par_le_lecteur(racine, os.path.relpath(f_cours, racine), mnemo)
    mod_jug = J.charger_module(os.path.join(racine, "programmes", "MODULE_JUGEMENT.py"), "jug_tri")
    return mod_jug.frontiere_de_la_fiche(fiche, {b["date"] for s in cours.values() for b in s}, bornes)


def essais_de_l_idee_non_rejoues(racine, strategie, essais, essayees):
    """Rend les motifs d'arrêt si un essai déjà fait de la même idée n'est pas rejoué EN ENTIER par les essais triés.

    ① RÔLE — Option 2 de C9-21 (RELU de Cowork 949295b93 ; A-1309, DÉLÉGUÉ A-1302, « CHOISIE, recommandation du
      superviseur ») : « un nouvel essai d'une idée rejoue toutes les versions déjà essayées, TRIER refuse sinon ». Ainsi
      la barre 1/N d'A-781 (« N = NOMBRE DE VERSIONS ESSAYÉES ») compte TOUTES les versions essayées de l'idée, même
      quand les essais se trient un par un (la garde « essais réunis » d'E4-2 interdit de les trier ensemble).
    ② CONTEXTE D'APPEL — `main`, une fois, avant les barres d'E4-2 ; l'épreuve E11 de
      tests/EPREUVES_DU_FILTRE_LARGE_E4_2_Sam_05-12-2026.py.
    ③ ENTRÉE — `racine` : la racine du dépôt · `strategie` : l'identifiant trié · `essais` : les essais des fichiers
      triés (textes « E01 »…) · `essayees` : le nombre de versions essayées distinctes des fichiers triés.
    ④ CONDITIONS D'ENTRÉE — `DECLINER_LES_STRATEGIES` s'importe (programmes/ au chemin, posé par `lire_le_critere`).
    ⑤ SORTIE — UNE valeur : la liste des motifs (vide : rien n'arrête le tri).
      [rend: 1]
    ⑥ TRAITEMENT — ① lire chaque tableau `VARIABLES_DE_DECLINAISON_*.csv` de `DOSSIER_DES_DECLINAISONS` (les essais
      VALIDÉS par Jean-Luc, entrée de DECLINER) par `DECLINER_LES_STRATEGIES.lire_tableau` ; garder ceux de la
      stratégie (case `strategie`, jamais le nom du fichier) ; un tableau mêlant stratégies ou essais, ou un essai
      déclaré deux fois → motif · ② les essais déclarés HORS des essais triés : aucun → rien à vérifier, liste vide ·
      ③ sinon, chaque essai trié doit avoir son tableau (sinon on ne peut pas vérifier : motif, R-734) · ④ les versions
      de chaque tableau = le produit des valeurs NORMALISÉES des réglages croisés (`croises_du_tableau`,
      `normaliser` : la clé de comparaison, « 2 » = « 2.0 »), plus les réglages non croisés (valeur de la fiche) ; des
      réglages croisés différents d'un essai à l'autre → motif (on ne sait pas comparer) · ⑤ les versions des essais
      triés réunies doivent être `essayees` (sinon le tableau ne décrit pas ce qui a été joué : motif) · ⑥ chaque
      essai déclaré non trié : ses versions absentes des versions triées → motif, avec leur nombre.
    ⑦ UNITÉ — Des versions.
    ⑧ POURQUOI — Exemple mesuré par Cowork (C9-21) : deux essais de 3 versions ; E1-V2 à p70 = 0,20 est RETENUE sous la
      barre 1/3 = 0,333 de son essai, et serait écartée sous 1/6 = 0,1667 (les deux essais). Couper une idée en essais
      ne doit pas relâcher la barre (littérature citée en A-1301 : White 2000, Harvey-Liu-Zhu 2016, Bailey-López de
      Prado 2014). Le banc joue déjà chaque idée en un essai (BANC_DES_STRATEGIES_SIMULEES l. 871, `s70 = 1.0 / N`, N = toutes les
      versions de l'idée) : conforme. Hors des
      39 fichiers du juge : JOUER et le contrat ne changent pas.
    ⑨ CE QUI CLOCHE — ① La « lignée » est ici L'IDENTIFIANT de la stratégie : une fiche mère ou sœur (champ `lignee`
      des déclarations) n'est pas comptée. Question gardée pour Jean-Luc dans A-1309 : « l'idée archivée IND-001
      compte-t-elle dans la lignée d'IND-001-RETEST ? » — tant qu'elle n'est pas tranchée, seul l'identifiant compte.
      ② Seuls les tableaux du dossier des déclinaisons de la racine sont vus : un essai joué sans tableau validé au
      dépôt n'est pas compté (la chaîne ne joue que des tableaux validés, ENCHAINER l. 349). ③ Le motif du nom
      « VARIABLES_DE_DECLINAISON_<STRATÉGIE>_<ESSAI>.csv » est aussi écrit dans ENCHAINER_LA_MOULINETTE (l. 349) :
      deux écritures (R-708), consigné. ④ Aujourd'hui (05-12-2026) chaque stratégie du dépôt n'a qu'UN essai déclaré
      (IND-001-RETEST E01, C5E10-OBS-V1 E01) : la garde n'arrête aucun tri réel.
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ; aucun appel qui puisse ne pas revenir.
      [sort: non]
    """
    import glob
    import itertools
    try:
        import DECLINER_LES_STRATEGIES as DECL
    except ImportError as e:
        return ["DECLINER_LES_STRATEGIES ne s'importe pas : %s (on ne peut pas vérifier les essais de l'idée)" % e]
    motifs, par_essai = [], {}
    for f in sorted(glob.glob(os.path.join(racine, DOSSIER_DES_DECLINAISONS, PREFIXE_DES_DECLINAISONS + "*.csv"))):
        try:
            lignes = DECL.lire_tableau(f)
        except OSError as e:
            motifs.append("tableau %s illisible : %s" % (os.path.basename(f), e))
            continue
        siennes = [l for l in lignes if (l.get("strategie") or "").strip() == strategie]
        if not siennes:
            continue
        if len(siennes) != len(lignes) or len({(l.get("essai") or "").strip() for l in siennes}) != 1:
            motifs.append("tableau %s : plusieurs stratégies ou essais" % os.path.basename(f))
            continue
        e = siennes[0]["essai"].strip()
        if e in par_essai:
            motifs.append("essai %s de %s déclaré deux fois (%s, %s)" % (e, strategie, par_essai[e][0],
                                                                       os.path.basename(f)))
            continue
        par_essai[e] = (os.path.basename(f), siennes)
    autres = sorted(set(par_essai) - set(essais))
    if motifs or not autres:
        return motifs

    def versions(nom, lignes):
        """Rend (réglages croisés, réglages fixes, ensemble des versions) d'un tableau, ou lève ValueError.

        ① RÔLE — L'identité des versions d'un essai.
        ② CONTEXTE D'APPEL — La fonction englobante, `essais_de_l_idee_non_rejoues`, une fois par essai déclaré.
        ③ ENTRÉE — `nom` : le nom du fichier du tableau, pour les messages · `lignes` : ses lignes lues par
          `lire_tableau` de DECLINER.
        ④ CONDITIONS D'ENTRÉE — —
        ⑤ SORTIE — TROIS valeurs : les réglages croisés, les réglages fixes (couples triés), l'ensemble des versions.
          [rend: 3]
        ⑥ TRAITEMENT — `croises_du_tableau`, puis `normaliser` de DECLINER (R-708) sur chaque valeur à essayer, puis le
          produit des clés.
        ⑦ UNITÉ — —
        ⑧ POURQUOI — Deux écritures d'une même valeur (« 2 », « 2.0 ») sont une même version.
        ⑨ CE QUI CLOCHE — —
        ⑩ EFFET — Aucun.
        ⑪ TERMINAISON — Rend la main, ou lève ValueError.
          [sort: non]
        """
        par = {(l.get("parametre") or "").strip(): l for l in lignes}
        croises = DECL.croises_du_tableau(par)
        listes = []
        for p in croises:
            if p not in par:
                raise ValueError("%s : réglage obligatoire « %s » absent" % (nom, p))
            vals = [DECL.normaliser(p, v) for v in (par[p].get("valeurs_a_essayer") or "").split(";") if v.strip()]
            if not vals or any(x is None for x in vals):
                raise ValueError("%s : valeur illisible pour « %s »" % (nom, p))
            listes.append(sorted({x[0] for x in vals}, key=repr))
        fixes = tuple(sorted((p, (l.get("valeur_fiche") or "").strip()) for p, l in par.items() if p not in croises))
        return croises, fixes, set(itertools.product(*listes))

    try:
        lus = {e: versions(*par_essai[e]) for e in par_essai}
    except ValueError as e:
        return ["%s" % e]
    sans = [e for e in essais if e not in par_essai]
    if sans:
        return ["l'idée %s a d'autres essais déclarés (%s) mais l'essai trié %s n'a pas de tableau des variables dans %s : "
                "on ne peut pas vérifier qu'il rejoue leurs versions (R-734)" % (strategie, ", ".join(autres),
                                                                                 ", ".join(sans),
                                                                                 DOSSIER_DES_DECLINAISONS)]
    formes = {(lus[e][0], lus[e][1]) for e in lus}
    if len(formes) != 1:
        return ["les essais de %s ne croisent pas les mêmes réglages (ou leurs réglages fixes diffèrent) : %s — on ne "
                "sait pas les comparer" % (strategie, sorted((e, lus[e][0], lus[e][1]) for e in lus))]
    triees = set().union(*(lus[e][2] for e in essais))
    if len(triees) != essayees:
        return ["les tableaux des essais triés (%s) décrivent %d versions, les résultats en portent %d : ce ne sont pas "
                "les versions jouées" % ("+".join(essais), len(triees), essayees)]
    for e in autres:
        manquent = lus[e][2] - triees
        if manquent:
            motifs.append("l'essai %s de %s (%d versions, %s) n'est pas rejoué : %d de ses versions manquent aux essais "
                          "triés %s — A-781 : N = versions ESSAYÉES de l'idée ; A-1309 (option 2 de C9-21) : un nouvel "
                          "essai rejoue toutes les versions déjà essayées" % (e, strategie, len(lus[e][2]),
                                                                            par_essai[e][0], len(manquent),
                                                                            "+".join(essais)))
    return motifs


def main():
    """Lit le critère et les résultats, trie, écrit.

    ① RÔLE — Point d'entrée du programme.
    ② CONTEXTE D'APPEL — Le lancement, et lui seul.
    ③ ENTRÉE — La ligne de commande (voir l'en-tête).
    ④ CONDITIONS D'ENTRÉE — Voir l'en-tête, ④.
    ⑤ SORTIE — UNE valeur : 0, 1 ou 2, passée à la sortie du processus.
      [rend: 1]
    ⑥ TRAITEMENT — Voir l'en-tête, ⑥.
    ⑦ UNITÉ — Voir l'en-tête, ⑦.
    ⑧ POURQUOI — Voir l'en-tête, ⑧.
    ⑨ CE QUI CLOCHE — Voir l'en-tête, ⑨.
    ⑩ EFFET — Écrit le fichier trié.
    ⑪ TERMINAISON — Rend la main ; une exception imprévue efface le fichier provisoire puis remonte.
      [sort: non]
    """
    if len(sys.argv) < 4 or any(a.startswith("--") for a in sys.argv[1:]):
        print(__doc__.split("①")[0])
        return 1
    racine, f_out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    fichiers = [os.path.abspath(a) for a in sys.argv[3:]]
    if os.path.exists(f_out):
        print("ARRÊT : le fichier trié existe déjà : %s" % f_out)
        return 1
    if len(set(fichiers)) != len(fichiers):
        print("ARRÊT : un fichier de résultats est donné deux fois : ses versions seraient comptées deux fois")
        return 1
    try:
        conditions, statut, source = lire_le_critere(racine)
    except (ValueError, OSError) as e:
        # UN CRITÈRE ILLISIBLE EST UN CONTRÔLE QUI N'A PAS PU TOURNER : code 2 (R-734 ; relecteur neuf, D3)
        print("ARRÊT (critère illisible) : %s" % e)
        return 2
    import CONTRATS_DES_FICHIERS as contrat   # chargé depuis la racine par `lire_le_critere`
    try:
        par_fichier = [lire_les_resultats(f, contrat) for f in fichiers]
    except (ValueError, OSError) as e:
        print("ARRÊT : %s" % e)
        return 1
    strategies = {l[0]["strategie"] for l in par_fichier}
    essais = [l[0]["essai"] for l in par_fichier]
    if len(strategies) != 1 or len(set(essais)) != len(essais):
        print("ARRÊT : les fichiers doivent porter UNE stratégie et des essais différents : %s %s"
              % (sorted(strategies), essais))
        return 1
    # DES VERSIONS JOUÉES DANS DES CONDITIONS DIFFÉRENTES NE SE TRIENT PAS ENSEMBLE (relecteur neuf, D4).
    for c in contrat.COLONNES_COMMUNES_A_UN_TRI:
        valeurs = {l[c] for lignes in par_fichier for l in lignes}
        if len(valeurs) != 1:
            print("ARRÊT : les versions n'ont pas été jouées dans les mêmes conditions — « %s » prend %d valeurs : %s"
                  % (c, len(valeurs), sorted(valeurs)[:4]))
            return 1
    # LA FRONTIÈRE DES FICHIERS EST CELLE QUE LE JUGE APPLIQUERA, recalculée depuis le registre (N1, 12-11-2026).
    try:
        attendue = frontiere_attendue(racine, par_fichier[0][0])
    except (ValueError, OSError) as e:
        print("ARRÊT : %s" % e)
        return 1
    if attendue != par_fichier[0][0]["frontiere_70_30"]:
        print("ARRÊT : frontière 70/30 des résultats %s, frontière de la fiche au registre %s : les colonnes « _70 » "
              "ne sont pas les années de réglage que le juge retiendra ; rien n'est trié"
              % (par_fichier[0][0]["frontiere_70_30"], attendue))
        return 1
    try:
        vues, doublons, uniques = {}, 0, []
        for f, lignes in zip(fichiers, par_fichier):
            for l in lignes:
                # LA COLONNE ÉCRITE PAR JOUER (CARNET partie 1, 14-11-2026) : le tri ne recalcule plus d'empreinte ;
                # la sienne ne voyait que quatre réglages et pas le signal (relecteur neuf du 14-11-2026, D2).
                e = l["empreinte_des_reglages"]
                if e in vues:
                    # MÊMES RÉGLAGES : mêmes chiffres -> comptée une fois ; chiffres différents -> ARRÊT, en nommant
                    # les deux fichiers (relecteur, tour 2, N3 ; lecture la plus stricte, à confirmer par Jean-Luc)
                    f0, l0 = vues[e]
                    if any(l0[c] != l[c] for c in CHIFFRES_D_UNE_VERSION):
                        print("ARRÊT : mêmes réglages, chiffres différents : %s dans %s et %s dans %s — un défaut de "
                              "jeu, pas un choix à faire" % (l0["id_version"], os.path.basename(f0), l["id_version"],
                                                              os.path.basename(f)))
                        return 1
                    doublons += 1
                    continue
                vues[e] = (f, l)
                uniques.append(l)
    except ValueError as e:
        print("ARRÊT : %s" % e)
        return 1
    essayees = len(uniques)
    # LES ESSAIS DÉJÀ FAITS DE L'IDÉE (lot C9a, 05-12-2026 ; option 2 de C9-21, A-1309) : un essai trié doit rejouer
    # TOUTES les versions des autres essais déclarés de la même stratégie, sinon la barre 1/N ne compterait que lui.
    non_rejoues = essais_de_l_idee_non_rejoues(racine, next(iter(strategies)), essais, essayees)
    if non_rejoues:
        for m in non_rejoues:
            print("ARRÊT (E4-2, A-781) : %s" % m)
        print("RIEN N'EST TRIÉ")
        return 1
    # E4-2 (lot essai-e42, 05-12-2026 ; A-1301 ; superviseur R-759 du 05-12-2026, §3.2) : LES DEUX BARRES, AVANT TOUT
    # ÉCRIT. ① N = les versions ESSAYÉES (uniques, A-781 « chaque jeu de réglages une fois ») ; p70 a été calculé par JOUER
    # au seuil 1 ÷ versions de son essai : des essais réunis (N plus grand) le rendent trop grossier → arrêt, à rejouer.
    # ② La largeur du filtre large, lue aux seuils en attente ; illisible ou « EN ATTENTE » → arrêt, code 1 (R-734 : un
    # contrôle qui n'a pas pu tourner) — la garantie STRUCTURELLE d'A-1301, « avant toute application à IND-001 ».
    trop_petits = sorted({l["versions_dans_l_essai"] for l in uniques
                          if not str(l["versions_dans_l_essai"]).isdigit() or int(l["versions_dans_l_essai"]) < essayees})
    if trop_petits:
        print("ARRÊT (E4-2) : %d versions essayées, mais p70 a été calculé pour %s versions (essais réunis) : la barre "
              "1/N exige un p70 calculé pour N, à rejouer ; rien n'est trié" % (essayees, ", ".join(trop_petits)))
        return 1
    import MODULE_CONTROLE_2_DU_HASARD as C2
    largeur, raison_l = C2.largeur_du_filtre_large(racine)
    if largeur is None:
        print("ARRÊT (E4-2) : la largeur du filtre large n'est pas lisible : %s. Le tri attend que le banc l'écrive "
              "(BANC_DES_STRATEGIES_SIMULEES --fixer-la-largeur, A-1301) ; rien n'est trié" % raison_l)
        return 1
    # UNE LARGEUR D'ESSAI HORS D'UNE RACINE JETABLE ARRÊTE LE TRI (lot C9a, 05-12-2026 ; C9-20 du RELU de Cowork
    # 949295b93, superviseur R-759 SUPERVISEUR_C9.md) : la marque `racine_jetable` dit enfin à TRIER s'il tourne dans une
    # copie d'épreuve ; la production, sans marque, refuse une largeur d'essai qui aurait fui — ce qui ferme le résiduel
    # « un tri d'IND-001 le même jour qu'une fuite poussée, avant l'audit de 22h ». Une ligne illisible arrête aussi (R-734).
    import BANC_DES_STRATEGIES_SIMULEES as B
    essai_l, texte_l = B.largeur_d_essai_presente(racine)
    if essai_l is not False:
        jetable, texte_j = B.racine_jetable(racine)
        if essai_l is None or jetable is not True:
            print("ARRÊT (E4-2) : %s (%s) dans une racine NON déclarée jetable (%s) : une largeur d'essai ne sert "
                  "qu'aux épreuves ; rien n'est trié" % ("une largeur d'ESSAI" if essai_l else "une largeur illisible",
                                                         texte_l, texte_j))
            return 1
    barres = {"N": essayees, "largeur": float(largeur)}
    critere = texte_du_critere(conditions)
    print("CRITÈRE DU TRI : %s · %s · lu dans %s · sur la PARTIE DE RÉGLAGE seule (frontière %s)"
          % (critere, statut, source, par_fichier[0][0]["frontiere_70_30"]))
    print("CONDITIONS DE LOI E4-2 : p70 < 1/N = 1/%d = %.6g · placement sans idée, à météo égale, sur les 70 %% : p < largeur %.6g (lue dans %s)"
          % (essayees, 1.0 / essayees, largeur, contrat.SEUILS_EN_ATTENTE_DU_REGISTRE))
    if essayees == 1:   # A-1656, 25-12-2026 : dit, la loi ne change pas
        print("  UNE SEULE VERSION ESSAYÉE : p70 < 1 n'écarte presque rien ; restent le gain, les types de marché perdants et la "
              "comparaison à météo égale. La fiche complète montre p70 face au repère %.2f, qui ne décide pas" % contrat.REPERE_DE_LA_CHANCE)
    # LA SOURCE DE LA LARGEUR, AFFICHÉE (lot essai-largeur, 05-12-2026 ; superviseur R-759 du 05-12-2026 à 03h58,
    # condition ④) : tout rapport de tri porte en clair la source de la largeur. Depuis le lot C9a (05-12-2026), une
    # largeur d'essai hors d'une racine déclarée jetable a déjà ARRÊTÉ le tri plus haut ; ici, dans une copie d'épreuve,
    # la marque se lit. Le radar du soir (audit_ecosysteme, maillon 10quater) reste le filet du vrai dépôt.
    print("  SOURCE DE LA LARGEUR : %s" % (C2.J.table_des_seuils_en_attente(racine).get(C2.CLE_DU_FILTRE_LARGE, {})
                                          .get("source", "")[:80]))
    if statut == STATUT_PROVISOIRE:
        print("  ⚠ CE SEUIL EST PROVISOIRE — %s (A-541 : « c'est Jean-Luc qui le fixe »)" % STATUT_PROVISOIRE)
    if doublons:
        print("  %d version(s) en double (mêmes réglages sous un autre essai ou identifiant) : comptée(s) une fois"
              % doublons)
    gardees, non_mesurables, raisons, sans_mesure = [], 0, {}, {}
    par_barre = dict.fromkeys(BARRES_DU_TRI, 0)
    for l in uniques:
        barre = []
        passe, nm, raison = passe_le_critere(l, conditions, barres, barre)
        if not passe:          # les deux sorties d'entrée (« aucune », zéro opération) ne notent pas de barre :
            _premiere_barre(barre, BARRE_NON_MESURABLE)      # leur ancre de sabotage (S39 de Tri) reste à l'octet
        if barre:
            par_barre[barre[0]] += 1
        non_mesurables += nm
        if barre[:1] == [BARRE_FILTRE_LARGE] and RAISON_HASARD_70 in raison.split(" ; "):
            r = raison_du_hasard_non_mesure(l)
            sans_mesure[r] = sans_mesure.get(r, 0) + 1
        if raison:
            raisons[raison] = raisons.get(raison, 0) + 1
        if passe:
            gardees.append(l)
    zero = raisons.get(RAISON_ZERO, 0)
    champs = list(contrat.RESULTATS_DES_VERSIONS) + AJOUTS
    provisoire = f_out + ".en_cours"
    cree = False
    try:
        with open(provisoire, "x", encoding="utf-8", newline="") as s:
            cree = True
            w = csv.DictWriter(s, fieldnames=champs)
            w.writeheader()
            for l in gardees:
                w.writerow(dict({c: l.get(c, "") for c in contrat.RESULTATS_DES_VERSIONS},
                                variantes_essayees=essayees, essais_comptes="+".join(essais),
                                critere_du_tri=critere, statut_du_critere=statut))
    except BaseException:
        if cree and os.path.exists(provisoire):
            os.remove(provisoire)
        raise
    os.replace(provisoire, f_out)
    print("VERSIONS ESSAYÉES : %d (%s, essais %s) · RETENUES : %d · ÉCARTÉES : %d, dont %d non mesurables"
          " · versions sans opération dans la partie de réglage : %d"
          % (essayees, strategies.pop(), "+".join(essais), len(gardees), essayees - len(gardees), non_mesurables,
             zero))
    for raison, n in sorted(raisons.items()):
        print("  NON MESURABLE — %s : %d version(s)" % (raison, n))
    # LE COMPTE PAR BARRE (superviseur R-759 REU10 §7, 05-12-2026) : chaque écartée UNE fois, à la première barre qui
    # l'écarte ; la somme est contrôlée ici (une version écartée sans barre, ou une barre de trop, est une faute du tri)
    somme = sum(par_barre.values())
    print("%s (la première qui écarte, dans l'ordre du jugement) : %s · somme %d · écartées %d" % (
        MARQUE_DES_BARRES, " · ".join("%s %d" % (b, par_barre[b]) for b in BARRES_DU_TRI), somme,
        len(uniques) - len(gardees)))
    for raison, n in sorted(sans_mesure.items()):
        print("  %s — %s : %d version(s)" % (MARQUE_DU_FILTRE_NON_MESURE, raison, n))
    if somme != len(uniques) - len(gardees):
        print("ARRÊT : la somme des écartées par barre (%d) n'est pas le nombre des écartées (%d)" % (
            somme, len(uniques) - len(gardees)))
        return 1
    print("ÉCRIT : %s" % f_out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
