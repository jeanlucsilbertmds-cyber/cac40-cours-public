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
  (le figé du contrat posé en vrais fichiers dans une racine faite de liens).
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
  (DATER_LES_TYPES_DE_MARCHE figer, comme la répétition générale) et le déclarer.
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
