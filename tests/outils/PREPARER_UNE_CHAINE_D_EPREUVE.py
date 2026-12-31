#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPARER_UNE_CHAINE_D_EPREUVE — l'outil commun des épreuves qui passent la chaîne par l'enchaîneur (réunion 3).
Écrit le Jeu 03-12-2026 (Paris), réunion 3 du plan R505. Simulation uniquement : aucun ordre réel, jamais.
DÉLÉGUÉ — À REVOIR PAR JEAN-LUC (A-1160).

LE SENS EN TÊTE. Depuis le lot M (03-12-2026), la chaîne exige deux choses que les racines d'épreuve fabriquées avant lui
n'ont pas : ① les SŒURS de chaque combinaison — durée « aucune » (A-1099, refus de DECLINER), « toujours » (A-1220 ①),
« sans stop » (A-1225, refus de PREPARER) ; ② le DÉCOUPAGE FIGÉ des types de marché, LU par la moulinette (E2-1, A-1197)
dans la racine même (la lecture du juge refuse un chemin dont le vrai chemin sort de la racine : une racine faite de
LIENS vers le dépôt le refuse). Le lot R3A proposait cet outil (note du lot R3A, §1) ; la réunion 3 a choisi la lecture
souple de « jouer sans déclaration » (JOUER_LES_VERSIONS.fige_du_jeu) : une racine sans déclaration joue sur le figé du
CONTRAT, qu'il faut donc trouver dans la racine, en vrai fichier.
① RÔLE — Trois gestes, appelés par chaque épreuve qui fabrique sa racine : `listes_avec_les_soeurs` (le voisinage ou
  une liste de valeurs), `tableau_avec_les_soeurs` (un tableau des variables déjà écrit), `fige_du_contrat_en_vrai`
  (le figé du contrat posé en vrais fichiers dans une racine faite de liens) ; et, pour une racine à indice FABRIQUÉ
  (A-1258), `figer_les_types_de_l_indice`, `grille_du_tableau`, `saisie_d_une_fiche_factice`,
  `declarer_une_fiche_factice` et `nommer_le_fige_au_contrat`.
② CONTEXTE D'APPEL — Importé par les épreuves de l'enchaîneur (liste dans la note PLAN_R505/preuves/NUIT_REU3.md).
③ ENTRÉE — Voir chaque fonction.
④ CONDITIONS D'ENTRÉE — La racine porte programmes/COMMUN.py, MODULE_QUAND_JOUER.py et CONTRATS_DES_FICHIERS.py.
⑤ SORTIE — Voir chaque fonction.
⑥ TRAITEMENT — Les mots des sœurs sont LUS dans les programmes de la racine (R-708), jamais recopiés ici.
⑦ UNITÉ — —
⑧ POURQUOI — Une épreuve qui fabrique sa racine avant une règle neuve rougit pour une raison qui n'est pas la sienne ;
  un seul outil la recale partout de la même façon (R-708 : deux recalages divergent).
⑨ CE QUI CLOCHE — ① Ajouter les sœurs MULTIPLIE les versions (×2 par paramètre qui n'avait pas la sienne) : une épreuve
  qui compte ses versions doit compter avec elles. ② `fige_du_contrat_en_vrai` ne vaut que pour une racine qui lit
  l'INDICE RÉEL (le figé du contrat est daté sur lui) ; une racine à indice fabriqué doit figer le sien
  (DATER_LES_TYPES_DE_MARCHE figer, comme la répétition générale) et le déclarer : c'est `figer_les_types_de_l_indice`
  puis `declarer_une_fiche_factice` (A-1258, ci-dessous).
LE CHEMIN DE LA VRAIE STRATÉGIE (A-1258, décision de Jean-Luc du 04-12-2026 à 20h21, « 1 » à « Faire comme pour
  IND-001 »). Une vraie stratégie (IND-001-RETEST) est DÉCLARÉE, et sa déclaration nomme un figé des types de marché
  présent au dépôt (case `epoques`, D1BIS du 03-12-2026) : JOUER lit ce figé-là. Une épreuve qui joue la chaîne sur un
  dépôt FABRIQUÉ doit prendre le même chemin, sinon elle prouve un chemin que la vraie stratégie n'emprunte pas :
  ① figer les types de l'indice FABRIQUÉ (`figer_les_types_de_l_indice`, le programme du dépôt, option `figer`) ;
  ② déclarer chaque fiche factice qui doit atteindre le juge avec ce figé (`declarer_une_fiche_factice`, LA saisie
  des fiches factices, celle de la répétition générale, R-708 : deux saisies divergent). Exemple réel : PROP-BEB,
  jouée sur 2024-2025 fabriqués, s'arrêtait le 04-12-2026 sur « TYPES DE MARCHÉ ILLISIBLES (E2-1) » faute du figé du
  contrat (…_AU_2026-10-30_….csv.fige.json), absent du dépôt fabriqué (réunions 6 et 7, NR-1 et NR-3).
  ③ Pour la seule fiche que l'épreuve laisse exprès SANS déclaration (sabotage S1 de la répétition générale, dont
  programmes/ est une vraie COPIE), la copie du contrat nomme ce figé (`nommer_le_fige_au_contrat`), comme elle y pose
  déjà SA frontière : la fiche lit alors, comme au dépôt réel, un figé du contrat qui EXISTE. Pas ailleurs : le
  sabotage S34 (option de la déclaration retirée) ne mord que parce que le figé du contrat est absent du dépôt
  fabriqué (mesuré le 04-12-2026 : nommé partout, S34 restait vert). DÉLÉGUÉ — À REVOIR PAR JEAN-LUC (A-1160) : ce ③
  est l'interprétation de l'agent pour S1.
⑩ EFFET — Écrit dans la racine d'épreuve reçue, jamais ailleurs.
⑪ TERMINAISON — Rend la main.
"""
import csv
import importlib.util
import os
import shutil


def _module(racine, nom):
    """Charge un programme de la racine. ① RÔLE — lire les mots des sœurs. ② CONTEXTE D'APPEL — les fonctions.
    ③ ENTRÉE — racine, nom. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur, le module. [rend: 1]
    ⑥ TRAITEMENT — importlib, sous un nom propre à la racine. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le module. ⑪ TERMINAISON — rend la main. [sort: non]"""
    spec = importlib.util.spec_from_file_location("_outil_%s_%d" % (nom, abs(hash(racine))),
                                                  os.path.join(racine, "programmes", nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def mots_des_soeurs(racine):
    """Rend {paramètre : mot de la sœur} : sl → « sans stop », horizon → « aucune », quand_jouer → « toujours ».
    ① RÔLE — la seule lecture des trois mots. ② CONTEXTE D'APPEL — les deux fonctions des sœurs.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — ④ de l'en-tête. ⑤ SORTIE — UNE valeur, le dictionnaire. [rend: 1]
    ⑥ TRAITEMENT — COMMUN.MOT_DU_STOP_AUCUN, COMMUN.MOT_DE_L_HORIZON_AUCUNE, MODULE_QUAND_JOUER.TOUJOURS.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-708. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import sys
    p = os.path.join(racine, "programmes")
    ajoute = p not in sys.path
    if ajoute:
        sys.path.insert(0, p)
    try:
        co, qj = _module(racine, "COMMUN"), _module(racine, "MODULE_QUAND_JOUER")
    finally:
        if ajoute:
            sys.path.remove(p)
    return {"sl": co.MOT_DU_STOP_AUCUN, "horizon": co.MOT_DE_L_HORIZON_AUCUNE, "quand_jouer": qj.TOUJOURS}


def _avec(valeurs, mot):
    """Rend « a;b » augmenté de `mot` s'il n'y est pas (casse et espaces ignorés). [rend: 1] [sort: non]"""
    morceaux = [v for v in (valeurs or "").split(";") if v.strip()]
    if any(v.strip().lower() == mot.lower() for v in morceaux):
        return ";".join(morceaux)
    return ";".join(morceaux + [mot])


def listes_avec_les_soeurs(listes, racine):
    """Rend une copie de {paramètre : « v1;v2 »} où sl, horizon et quand_jouer portent leur sœur.
    ① RÔLE — recaler un voisinage réduit (exemple réel : EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_DU_JOUR, LISTES
      {"tp": "4;5", "sl": "2.5", "horizon": "20", "quand_jouer": "toujours"} → sl « 2.5;sans stop », horizon
      « 20;aucune »). ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — le dictionnaire, la racine.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur, le dictionnaire neuf. [rend: 1]
    ⑥ TRAITEMENT — `_avec` sur chaque paramètre PRÉSENT (un absent n'est pas créé). ⑦ UNITÉ — —.
    ⑧ POURQUOI — en-tête ①. ⑨ CE QUI CLOCHE — ⑨ ① de l'en-tête. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    mots = mots_des_soeurs(racine)
    return {p: (_avec(v, mots[p]) if p in mots else v) for p, v in listes.items()}


def tableau_avec_les_soeurs(chemin, racine, colonne="valeurs_a_essayer", parametres=("sl", "horizon", "quand_jouer")):
    """Réécrit un tableau des variables (csv « , ») pour que sl, horizon et quand_jouer portent leur sœur ; rend les
    paramètres changés.
    ① RÔLE — recaler un tableau déjà écrit par une épreuve (exemple réel : EPREUVES_DU_JUGE_QUAND_JOUER, horizon
      « 20 » seul → « 20;aucune »). ② CONTEXTE D'APPEL — les épreuves, après l'écriture de leur tableau.
    ③ ENTRÉE — le chemin, la racine, la colonne des valeurs, les paramètres à recaler (par défaut les trois ; une
      épreuve sur une VRAIE combinatoire n'ajoute que ce que DECLINER exige — « horizon » — pour ne pas multiplier ses
      versions sans raison). ④ CONDITIONS D'ENTRÉE — colonnes `parametre` et
      `colonne`. ⑤ SORTIE — UNE valeur : la liste des paramètres changés. [rend: 1]
    ⑥ TRAITEMENT — lire, `_avec`, réécrire dans le même ordre de colonnes. ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ①.
    ⑨ CE QUI CLOCHE — ⑨ ① de l'en-tête ; un chemin qui est un LIEN est d'abord remplacé par une copie (jamais
      d'écriture à travers un lien vers le dépôt). ⑩ EFFET — écrit le tableau. ⑪ TERMINAISON — rend la main. [sort: non]"""
    mots = mots_des_soeurs(racine)
    with open(chemin, encoding="utf-8", newline="") as f:
        lec = csv.DictReader(f)
        champs, lignes = list(lec.fieldnames or []), list(lec)
    changes = []
    for l in lignes:
        p = l.get("parametre")
        if p in mots and p in parametres:
            n = _avec(l.get(colonne), mots[p])
            if n != (l.get(colonne) or ""):
                l[colonne] = n
                changes.append(p)
    if os.path.islink(chemin):
        os.unlink(chemin)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    return changes


def chemins_du_fige_du_contrat(racine):
    """Rend les chemins relatifs du figé du contrat et de sa fiche (« .fige.json »).
    ① RÔLE — nommer ce que la moulinette lit. ② CONTEXTE D'APPEL — `fige_du_contrat_en_vrai` ; les épreuves.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — CONTRATS.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE.
    ⑤ SORTIE — UNE valeur : (figé, fiche). [rend: 1] ⑥ TRAITEMENT — la case du contrat, marque ôtée, empreinte ôtée.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 : le chemin vit au contrat. ⑨ CE QUI CLOCHE — la fiche suit la convention
      « <figé>.fige.json » de DATER_LES_TYPES_DE_MARCHE. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import sys
    p = os.path.join(racine, "programmes")
    ajoute = p not in sys.path
    if ajoute:
        sys.path.insert(0, p)
    try:
        c = _module(racine, "CONTRATS_DES_FICHIERS")
    finally:
        if ajoute:
            sys.path.remove(p)
    case = c.TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE
    chemin = case[len(c.MARQUE_DES_TYPES_DE_MARCHE_FIGES):].rsplit("@", 1)[0].strip()
    return chemin, chemin + ".fige.json"


def fige_du_contrat_en_vrai(dossier, racine_source):
    """Pose dans `dossier` (racine d'épreuve faite de liens) le figé du contrat et sa fiche en VRAIS fichiers ; rend la
    liste des chemins posés.
    ① RÔLE — Une racine dont donnees/ relie le dépôt donne au figé un vrai chemin HORS de la racine : la lecture du juge
      le refuse (« chemin … hors de la racine », MODULE_JUGEMENT._decoupage_de_la_case ; exemple réel : C6 de
      EPREUVES_DE_LA_MOULINETTE_SUR_LA_COMPOSITION_DU_JOUR, réunion 3). ② CONTEXTE D'APPEL — les épreuves, après la
      fabrication de leur racine. ③ ENTRÉE — la racine d'épreuve, la racine source (le dépôt éprouvé, jamais écrit).
    ④ CONDITIONS D'ENTRÉE — la source porte les deux fichiers. ⑤ SORTIE — UNE valeur : la liste. [rend: 1]
    ⑥ TRAITEMENT — pour chaque dossier du chemin : un LIEN devient un vrai dossier dont chaque entrée relie la cible ;
      puis le fichier est COPIÉ (jamais un lien). ⑦ UNITÉ — —. ⑧ POURQUOI — en-tête ②.
    ⑨ CE QUI CLOCHE — ⑨ ② de l'en-tête. ⑩ EFFET — écrit sous `dossier` seulement. ⑪ TERMINAISON — rend la main ou lève
      OSError. [sort: non]"""
    poses = []
    for rel in chemins_du_fige_du_contrat(racine_source):
        morceaux = rel.split("/")
        courant = dossier
        for m in morceaux[:-1]:
            suivant = os.path.join(courant, m)
            if os.path.islink(suivant):
                cible = os.path.realpath(suivant)
                os.unlink(suivant)
                os.makedirs(suivant)
                for e in os.listdir(cible):
                    os.symlink(os.path.join(cible, e), os.path.join(suivant, e))
            elif not os.path.isdir(suivant):
                os.makedirs(suivant)
            courant = suivant
        f = os.path.join(courant, morceaux[-1])
        if os.path.lexists(f):
            os.unlink(f)
        shutil.copyfile(os.path.join(racine_source, rel), f)
        poses.append(rel)
    return poses


def temoin_perime_a_part(copie, sid, essai, dire=print):
    """Met à part, DANS LA COPIE, le témoin de résultats d'une vraie combinatoire devenu périmé ; rend le chemin neuf ou
    None s'il n'y avait pas de témoin.
    ① RÔLE — Le témoin de C5E10-OBS-V1 (E01, 08-10-2026) est PÉRIMÉ deux fois : les dividendes (A-1221, A-1235 — le
      nouvel étalon validé par Jean-Luc le 03-12-2026 à 20h36) changent ses gains ; la sœur « aucune » que DECLINER
      exige depuis le lot M (A-1099) décale les identifiants des versions (le produit cartésien gagne une valeur de
      durée). Une épreuve de la CHAÎNE qui le garde rougit sur « les résultats ne retrouvent pas le témoin », ce qui
      n'est pas ce qu'elle éprouve (exemple réel : EPREUVES_ENCHAINER_LA_MOULINETTE, réunion 3, « C5E10-OBS-V1-E01-0062
      gain_net_euros : 8384.25 au lieu de 12236.23 »). ② CONTEXTE D'APPEL — les épreuves de la chaîne sur une COPIE
      du dépôt (jamais le dépôt). ③ ENTRÉE — la copie, la stratégie, l'essai, `dire`. ④ CONDITIONS D'ENTRÉE — la copie
      n'a pas de .git (sinon ValueError). ⑤ SORTIE — UNE valeur : le chemin, ou None. [rend: 1]
    ⑥ TRAITEMENT — renommer « TEMOIN_RESULTATS_<S>_<E>.csv » en « …_PERIME_MIS_A_PART_PAR_L_EPREUVE.csv », et le DIRE.
    ⑦ UNITÉ — —. ⑧ POURQUOI — le témoin neuf se fige sur décision de Jean-Luc (⑨ de JOUER.comparer_au_temoin) ; il se
      prépare par REFAIRE_LE_TEMOIN_DES_RESULTATS (entrée TemoinC5E10 du circuit). DÉLÉGUÉ — À REVOIR PAR JEAN-LUC.
    ⑨ CE QUI CLOCHE — Tant que le témoin neuf n'est pas figé, ces épreuves ne protègent plus contre des frais doublés
      sur les versions hors réglages de la fiche (le calibrage du juge, lui, reste). À retirer dès le témoin neuf figé.
    ⑩ EFFET — renomme un fichier de la copie. ⑪ TERMINAISON — rend la main. [sort: non]"""
    if os.path.lexists(os.path.join(copie, ".git")):
        raise ValueError("%s porte .git : le témoin ne se met à part que dans une copie" % copie)
    t = os.path.join(copie, "donnees", "combinatoires", "TEMOIN_RESULTATS_%s_%s.csv" % (sid, essai))
    if not os.path.lexists(t):
        return None
    neuf = t[:-4] + "_PERIME_MIS_A_PART_PAR_L_EPREUVE.csv"
    os.rename(t, neuf)
    dire("TÉMOIN DE RÉSULTATS MIS À PART DANS LA COPIE (réunion 3, DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : %s — périmé par "
         "les dividendes (A-1235) et la sœur « aucune » (A-1099) ; le neuf se prépare par REFAIRE_LE_TEMOIN_DES_RESULTATS"
         % os.path.basename(t))
    return neuf


def _programmes(racine, *noms):
    """Charge des programmes de la racine, programmes/ en tête de sys.path le temps du chargement ; rend les modules.
    ① RÔLE — lire le contrat et la déclaration DE LA RACINE (R-708), jamais ceux du dépôt éprouvé. ② CONTEXTE D'APPEL —
    les fonctions d'A-1258. ③ ENTRÉE — la racine, les noms. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : la liste
    des modules, dans l'ordre des noms. [rend: 1] ⑥ TRAITEMENT — `_module`, comme `chemins_du_fige_du_contrat`.
    ⑦ UNITÉ — —. ⑧ POURQUOI — un programme de la racine importe ses voisins par leur nom. ⑨ CE QUI CLOCHE — un voisin
    déjà importé sous son nom par l'appelant (sys.modules) est celui que le programme chargé reçoit. ⑩ EFFET — exécute
    les modules. ⑪ TERMINAISON — rend la main. [sort: non]"""
    import sys
    p = os.path.join(racine, "programmes")
    ajoute = p not in sys.path
    if ajoute:
        sys.path.insert(0, p)
    try:
        return [_module(racine, n) for n in noms]
    finally:
        if ajoute:
            sys.path.remove(p)


def figer_les_types_de_l_indice(racine, dates, chemin, lancer):
    """Fige les quatre types de marché de l'indice FABRIQUÉ de la racine, par le programme du dépôt ; rend (case, fiche).
    ① RÔLE — A-1258 ① : donner au dépôt fabriqué SON figé, tiré de SON indice, comme la répétition générale (E0quater)
      le fait depuis le 03-12-2026. ② CONTEXTE D'APPEL — la répétition générale (E0quater) ; l'épreuve par propriétés
      (`beb`, après l'écriture de l'indice fabriqué et avant la moulinette).
    ③ ENTRÉE — `racine` : le dépôt fabriqué · `dates` : ses séances (AAAA-MM-JJ, dans l'ordre) · `chemin` : le chemin
      RELATIF du figé (exemple réel : « donnees/types_de_marche/TYPES_DE_MARCHE_FIGES_REPETITION.csv ») · `lancer` :
      une fonction (programme, *arguments) qui lance python DANS la racine et rend un n-uplet dont les deux premiers
      sont (code, sortie) — celle de l'épreuve (`lancer` de la répétition, `lancer_garde` de l'épreuve par propriétés).
    ④ CONDITIONS D'ENTRÉE — Celles de DATER_LES_TYPES_DE_MARCHE.py ④ : l'indice, le calendrier et
      donnees/REGLAGES_DES_TYPES_DE_MARCHE.csv sont dans la racine ; le figé n'y est pas encore.
    ⑤ SORTIE — DEUX valeurs : la case « epoques » (« TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> », la marque lue
      au contrat de la racine) ; la fiche « .fige.json » lue (dictionnaire). [rend: 2]
    ⑥ TRAITEMENT — ① `lancer` DATER_LES_TYPES_DE_MARCHE.py <racine> figer <dernière séance> <chemin absolu> · ② code
      non nul → RuntimeError, sortie citée · ③ la fiche relue doit couvrir EXACTEMENT les séances reçues (première,
      dernière, nombre), sinon RuntimeError.
    ⑦ UNITÉ — Séances.
    ⑧ POURQUOI — A-1258 : « une épreuve doit imiter le vrai cas, sinon elle prouve un chemin que la vraie stratégie
      n'emprunte pas ». Le contrôle ③ vient de la répétition générale (E0) et de l'épreuve J : un figé qui ne couvre
      pas l'indice fabriqué ferait juger des séances sans type.
    ⑨ CE QUI CLOCHE — ① L'épreuve J (EPREUVES_J_PORTE_D_ENTREE, `figer_les_types_du_depot`) fige encore par son propre
      appel : deux appels du même programme, à ramener ici (BACKLOG). ② Un indice fabriqué PLAT (l'épreuve par
      propriétés : 7500 à chaque séance) se fige sans erreur (mesuré le 04-12-2026 : 21 INCONNU, 415 HAUSSE_CALME,
      86 BAISSE_CALME, deux époques non terminées) : ses types ne disent rien d'un marché, ils servent la chaîne.
    ⑩ EFFET — Le programme écrit le figé, sa fiche et sa sensibilité sous la racine.
    ⑪ TERMINAISON — Rend la main ; le délai est celui de `lancer` ; lève RuntimeError. [sort: non]"""
    import json
    absolu = os.path.join(racine, chemin)
    os.makedirs(os.path.dirname(absolu), exist_ok=True)
    rendu = lancer("programmes/DATER_LES_TYPES_DE_MARCHE.py", racine, "figer", dates[-1], absolu)
    code, dit = rendu[0], rendu[1]
    if code != 0:
        raise RuntimeError("figer les types de l'indice fabriqué : code %d : %s" % (code, dit[-400:]))
    with open(absolu + ".fige.json", encoding="utf-8") as f:
        fiche = json.load(f)
    if (fiche["premiere_seance"], fiche["derniere_seance"], fiche["seances"]) != (dates[0], dates[-1], len(dates)):
        raise RuntimeError("figé de l'indice fabriqué : %s, attendu %s → %s, %d séances" % (
            {c: fiche[c] for c in ("premiere_seance", "derniere_seance", "seances")}, dates[0], dates[-1], len(dates)))
    c, = _programmes(racine, "CONTRATS_DES_FICHIERS")
    return "%s %s @ %s" % (c.MARQUE_DES_TYPES_DE_MARCHE_FIGES, chemin, fiche["empreinte_sortie"]), fiche


def grille_du_tableau(lignes):
    """Rend la grille d'une déclaration lue sur un tableau des variables : {paramètre : [valeurs à essayer]}.
    ① RÔLE — A-1258 ② : la grille déclarée est celle du tableau que la moulinette déclinera (E1-VERSIONS-DECLAREES,
      A-1199 : JOUER refuse une version absente de la grille). ② CONTEXTE D'APPEL — l'épreuve par propriétés, avant
      `declarer_une_fiche_factice`. ③ ENTRÉE — les lignes du tableau (colonnes `parametre`, `valeurs_a_essayer` ;
      exemple réel : tp « 3 », sl « 2 », horizon « 3;aucune », univers « FABB,FABC »). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le dictionnaire (exemple : {"tp": ["3"], "sl": ["2"], "horizon": ["3", "aucune"],
      "univers": ["FABB,FABC"]}). [rend: 1] ⑥ TRAITEMENT — couper chaque case sur « ; », blancs ôtés.
    ⑦ UNITÉ — Celles du tableau (pourcents, séances, mnémoniques). ⑧ POURQUOI — la répétition générale déclare « la
      grille du tableau des variables » (E1) ; un tableau, une grille. ⑨ CE QUI CLOCHE — quand_jouer absent du
      tableau est absent de la grille : DECLINER_LES_STRATEGIES.versions_hors_de_la_declaration le lit alors
      « toujours » seul. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    return {l["parametre"]: [v.strip() for v in (l.get("valeurs_a_essayer") or "").split(";") if v.strip()]
            for l in lignes}


# LES CASES QUE LA RÉPÉTITION GÉNÉRALE DONNE À TOUTE FICHE FACTICE (E1, 03-12-2026), écrites ICI une fois (R-708) :
# cas 2 de la loi, aucune part regardée, règle d'univers du 2026-11-01, sans lignée, un paramètre libre, aucun témoin.
CASES_D_UNE_FICHE_FACTICE = {"cas": "2", "part_regardee": "aucune", "date_regle_univers": "2026-11-01",
                             "lignee": "aucune", "parametres_libres": "1", "regard_sans_decision": "",
                             "temoins": "aucun"}


def saisie_d_une_fiche_factice(racine, fiche_id, motif, **cases):
    """Rend LA saisie d'une déclaration de fiche factice : chaque case décidée à `motif`, puis les cases factices
    communes, puis celles reçues.
    ① RÔLE — A-1258 ② : une seule façon de déclarer une fiche factice (R-708 : deux saisies divergent).
    ② CONTEXTE D'APPEL — la répétition générale (E1, la mère) ; `declarer_une_fiche_factice`.
    ③ ENTRÉE — la racine (son contrat), l'identifiant, le motif (texte : « répétition générale A-1077 »), les cases
      propres (exemple réel : periode_conception, annees_d_examen, reglages, epoques).
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : {champ de DECLARATION_DATEE : texte}, sans les champs calculés.
      [rend: 1] ⑥ TRAITEMENT — {champ : motif} hors CHAMPS_CALCULES_DE_LA_DECLARATION, CASES_D_UNE_FICHE_FACTICE,
      fiche_id, `cases`. ⑦ UNITÉ — —. ⑧ POURQUOI — c'est la saisie de la répétition générale (E1) depuis le
      03-12-2026, sortie de son code pour servir aussi l'épreuve par propriétés. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main. [sort: non]"""
    c, = _programmes(racine, "CONTRATS_DES_FICHIERS")
    saisie = {x: motif for x in c.DECLARATION_DATEE if x not in c.CHAMPS_CALCULES_DE_LA_DECLARATION}
    saisie.update(CASES_D_UNE_FICHE_FACTICE, fiche_id=fiche_id)
    saisie.update(cases)
    return saisie


def declarer_une_fiche_factice(racine, fiche_id, motif, grille, case_epoques, periode_conception, annees_d_examen):
    """Déclare une fiche factice avec le figé de l'indice fabriqué ; rend la ligne écrite.
    ① RÔLE — A-1258 ② : DÉCLARER chaque fiche factice avec le figé de son dépôt, comme la vraie stratégie (D1BIS
      d'IND-001-RETEST nomme le figé du 30-10, présent au dépôt). ② CONTEXTE D'APPEL — l'épreuve par propriétés
      (`beb`), pour chaque fiche conforme, juste après l'écriture de son tableau et avant ⓪.
    ③ ENTRÉE — la racine, l'identifiant, le motif, la grille (`grille_du_tableau`), la case « epoques »
      (`figer_les_types_de_l_indice`), la période de conception et les années d'examen (« début..fin »).
    ④ CONDITIONS D'ENTRÉE — Celles de DECLARER_UNE_STRATEGIE.preparer_une_declaration ④ (emp.py, le juge, le registre
      portant la fiche, son module de signal). Le fichier des déclarations peut manquer (dépôt fabriqué) : il est alors
      créé avec le seul en-tête du contrat.
    ⑤ SORTIE — UNE valeur : la ligne (dictionnaire). [rend: 1]
    ⑥ TRAITEMENT — ① en-tête posé si le fichier manque · ② `saisie_d_une_fiche_factice` avec reglages =
      {"grille": grille} et epoques = la case · ③ DECLARER_UNE_STRATEGIE.preparer_une_declaration (dates et empreintes
      calculées, R-728) puis ajouter_une_declaration (LA seule écriture du fichier) — ceux de la racine.
    ⑦ UNITÉ — —. ⑧ POURQUOI — A-1258. ⑨ CE QUI CLOCHE — ① JOUER retient la dernière déclaration STRICTEMENT avant
      son instant tronqué à la seconde. La fenêtre où un jeu ne verrait pas la ligne (à la minute : toute la première
      seconde de la minute, passage GitHub 47423978668, E1T2) est fermée par l'écrivain réel depuis le 04-12-2026 :
      date à la seconde et attente de la fin de cette seconde (A-1288, A-1289) ; aucune seconde attente ici (R-708).
      ② Les années d'examen et la période ne sont lues ni par JOUER ni par le juge de la chaîne (④) : elles
      remplissent la ligne. ⑩ EFFET — écrit donnees/DECLARATIONS_DATEES.csv de la racine.
    ⑪ TERMINAISON — rend la main ; lève ValueError (déclaration refusée) ou FileNotFoundError. [sort: non]"""
    import csv as _csv
    import json
    import sys
    p = os.path.join(racine, "programmes")
    ajoute = p not in sys.path
    if ajoute:                    # tout l'appel : preparer_une_declaration importe le juge À L'APPEL, par son nom
        sys.path.insert(0, p)
    try:
        c, ds = _programmes(racine, "CONTRATS_DES_FICHIERS", "DECLARER_UNE_STRATEGIE")
        f = os.path.join(racine, c.DECLARATIONS_DATEES)
        if not os.path.lexists(f):
            os.makedirs(os.path.dirname(f), exist_ok=True)
            with open(f, "w", encoding="utf-8", newline="") as h:
                _csv.writer(h, lineterminator="\n").writerow(c.DECLARATION_DATEE)
        ligne = ds.preparer_une_declaration(racine, saisie_d_une_fiche_factice(
            racine, fiche_id, motif, periode_conception=periode_conception, annees_d_examen=annees_d_examen,
            reglages=json.dumps({"grille": grille}), epoques=case_epoques))
        ds.ajouter_une_declaration(racine, ligne)
        return ligne
    finally:
        if ajoute:
            sys.path.remove(p)


def nommer_le_fige_au_contrat(racine, case):
    """Écrit, dans la COPIE du contrat d'un dépôt fabriqué, la case du figé que lit un jeu sans déclaration.
    ① RÔLE — A-1258 ③ (NR-3) : au dépôt réel, une fiche sans déclaration lit le figé du contrat, celui de l'indice
      réel ; au dépôt fabriqué, le contrat doit nommer le figé de l'indice fabriqué, comme la répétition générale y
      pose déjà SA frontière (`poser_la_frontiere`). ② CONTEXTE D'APPEL — la répétition générale, E0quater, juste après
      `figer_les_types_de_l_indice`, SOUS LE SABOTAGE S1 SEULEMENT (en-tête ③ : ailleurs, S34 cesserait de mordre). ③ ENTRÉE — la racine, la case (« TYPES DE MARCHÉ FIGÉS : <chemin> @ <empreinte> »).
    ④ CONDITIONS D'ENTRÉE — programmes/CONTRATS_DES_FICHIERS.py de la racine est un VRAI fichier à un seul nom (ni lien
      symbolique, ni lien dur : écrire à travers un lien écrirait le dépôt éprouvé — l'épreuve par propriétés lie ses
      programmes en dur, elle DÉCLARE au lieu de nommer) ; la constante y est écrite une fois.
    ⑤ SORTIE — Aucune. [rend: 0] ⑥ TRAITEMENT — ① refuser un lien · ② remplacer le seul bloc
      « TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE = ( … ) » · ③ relire par `chemins_du_fige_du_contrat` : le chemin lu
      doit être celui de la case. ⑦ UNITÉ — —. ⑧ POURQUOI — sans lui, le sabotage S1 (mère non déclarée) tombait à E2
      sur le figé du contrat absent au lieu d'atteindre E4 (réunion 6, NR-3). ⑨ CE QUI CLOCHE — DÉLÉGUÉ — À REVOIR PAR
      JEAN-LUC (A-1160) : interprétation de l'agent pour S1. ⑩ EFFET — écrit la copie du contrat.
    ⑪ TERMINAISON — rend la main ; lève RuntimeError. [sort: non]"""
    import re
    f = os.path.join(racine, "programmes", "CONTRATS_DES_FICHIERS.py")
    if os.path.islink(f) or os.stat(f).st_nlink != 1:
        raise RuntimeError("%s est un lien : le contrat ne s'écrit que dans une vraie copie" % f)
    texte = open(f, encoding="utf-8").read()
    texte, n = re.subn(r"(?ms)^TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE = \(.*?\)$",
                       lambda _m: "TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE = (%r)" % case, texte)
    if n != 1:
        raise RuntimeError("TYPES_DE_MARCHE_FIGES_DE_LA_MOULINETTE écrite %d fois dans la copie" % n)
    open(f, "w", encoding="utf-8").write(texte)
    attendu = case.split(":", 1)[1].rsplit("@", 1)[0].strip()
    if chemins_du_fige_du_contrat(racine)[0] != attendu:
        raise RuntimeError("contrat relu : %s, attendu %s" % (chemins_du_fige_du_contrat(racine)[0], attendu))


def accord_hors_github(couples, seuls=False):
    """Fabrique un BACKLOG officiel FACTICE qui accorde de jouer hors de GitHub les couples (stratégie, essai) donnés, et le désigne.
    ① RÔLE — une épreuve joue ici des fiches factices ; depuis A-1696 (30-12-2026), l'enchaîneur ne l'admet que sur un accord écrit au
      BACKLOG officiel pour cette stratégie et cet essai. ② CONTEXTE D'APPEL — les épreuves qui lancent « jouer » par l'enchaîneur, à
      leur chargement. ③ ENTRÉE — `couples` : [(stratégie, essai)] ; `seuls` : vrai, l'accord ne porte QUE ces couples ; faux (défaut),
      il garde ceux d'un accord factice déjà posé dans ce processus. ④ CONDITIONS D'ENTRÉE — git ; ce fichier est dans tests/outils/.
    ⑤ SORTIE — UNE valeur : le texte posé dans la variable, « A-1|<dépôt factice> ». [rend: 1]
    ⑥ TRAITEMENT — un dépôt git neuf dans un dossier temporaire, un commit sous la référence que l'enchaîneur lit, la variable posée
      pour ce processus et ses enfants ; noms de la variable et de la référence LUS dans l'enchaîneur (R-708).
    ⑦ UNITÉ — —. ⑧ POURQUOI — l'épreuve passe par la même porte que le Chat : l'enchaîneur ne porte aucune exception « épreuve ».
      AJOUTER, PAS REMPLACER : la répétition générale charge d'autres épreuves, dont chacune pose son accord ; la dernière chargée
      effaçait celui de RG-MERE, et tout le chemin rougissait à « E2 jouer » (30-12-2026, passage 52829340040).
    ⑨ CE QUI CLOCHE — c'est la preuve qu'un dépôt fabriqué exprès passe (⑨ ② de la porte). ⑩ EFFET — écrit un dossier temporaire,
      effacé à la fin du processus qui l'a créé ; change os.environ. ⑪ TERMINAISON — rend la main, ou lève. [sort: non]"""
    import atexit
    import re
    import subprocess
    import tempfile
    ench = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "programmes", "ENCHAINER_LA_MOULINETTE.py")
    with open(ench, encoding="utf-8") as f:
        code = f.read()
    variable, ref = (re.search(r'^%s = "([^"]+)"' % n, code, re.M).group(1) for n in ("VARIABLE_D_EXCEPTION", "REF_OFFICIELLE"))
    avant = os.environ.get(variable, "").partition("|")[2]
    if not seuls and os.path.basename(avant).startswith("accord_") and os.path.isfile(os.path.join(avant, "BACKLOG_DECISIONS.md")):
        with open(os.path.join(avant, "BACKLOG_DECISIONS.md"), encoding="utf-8") as f:
            deja = re.findall(r"ACCORD HORS GITHUB : (\S+) (\S+), Jean-Luc", f.read())
        couples = deja + [c for c in couples if tuple(c) not in deja]
    d, moi = tempfile.mkdtemp(prefix="accord_"), os.getpid()
    atexit.register(lambda: os.getpid() == moi and shutil.rmtree(d, ignore_errors=True))
    ligne = "| A-1 | FACTICE, épreuve. %s |\n" % " · ".join(
        "ACCORD HORS GITHUB : %s %s, Jean-Luc le 01-12-2026 à 10h00" % c for c in couples)
    with open(os.path.join(d, "BACKLOG_DECISIONS.md"), "w", encoding="utf-8") as f:
        f.write(ligne)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    for args in (["init", "-q"], ["add", "BACKLOG_DECISIONS.md"],
                 ["-c", "user.name=epreuve", "-c", "user.email=epreuve@invalide", "-c", "commit.gpgsign=false", "commit", "-q", "-m", "factice"],
                 ["update-ref", ref, "HEAD"]):
        subprocess.run(["git", "-C", d] + args, check=True, capture_output=True, timeout=60, env=env)
    os.environ[variable] = "A-1|" + d
    return os.environ[variable]


def monde_d_epreuve(racine, source=None):
    """Déclare une copie JETABLE : l'enchaîneur y accepte un tableau plus court que la liste commune (A-1696).
    ① RÔLE — une épreuve joue quelques versions, pas des centaines. ② CONTEXTE D'APPEL — l'épreuve qui vient de fabriquer la copie.
    ③ ENTRÉE — la copie ; `source` : la racine dont le programme du banc est lu (la copie par défaut). ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le chemin de la marque. [rend: 1] ⑥ TRAITEMENT — `declarer_une_racine_jetable` du banc (R-708), dans un
    processus neuf. ⑦ UNITÉ — —. ⑧ POURQUOI — LANCER_UNE_STRATEGIE refuse une telle racine : rien n'en va au carnet.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — écrit la marque. ⑪ TERMINAISON — bornée à 120 s ; lève si la marque est refusée. [sort: non]"""
    import subprocess
    import sys
    p = subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import BANC_DES_STRATEGIES_SIMULEES as B; "
                        "print(B.declarer_une_racine_jetable(sys.argv[2]))", os.path.join(source or racine, "programmes"), racine],
                       capture_output=True, text=True, timeout=120)
    if p.returncode:
        raise RuntimeError("racine jetable refusée : %s" % (p.stdout + p.stderr)[-400:])
    return p.stdout.strip().splitlines()[-1]
