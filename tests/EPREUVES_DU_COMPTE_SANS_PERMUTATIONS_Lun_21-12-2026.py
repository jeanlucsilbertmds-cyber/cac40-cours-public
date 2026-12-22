#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPREUVES DU COMPTE SANS PERMUTATIONS — A-1611, Lun 21-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE — Pour savoir si une stratégie perd « à coup sûr » dans un type de marché (contrôle E4-3), il faut son
nombre d'observations indépendantes. Jusqu'au 21-12-2026, la fonction qui le compte mélangeait en plus 2 000 fois les
gains pour calculer une probabilité (`p_hasard`) que ce contrôle ne lit jamais : la moitié du temps d'une tranche lente
de C-53. A-1611 sépare le compte (`compte_des_observations_independantes`) des mélanges (`observations_independantes`,
qui appelle le compte puis mélange). Cette épreuve dit que RIEN d'autre n'a changé :
  (a) le compte est exactement celui de l'ancienne fonction, à l'octet, sur de vraies opérations, sur des listes tirées
      au hasard et sur les cas limites, erreurs comprises ;
  (b) le contrôle « perte à coup sûr » ne fait plus aucun mélange, et rend les mêmes jugements ;
  (c) `observations_independantes` rend toujours le dictionnaire entier d'avant, `p_hasard` compris.

USAGE : python3 -B tests/EPREUVES_DU_COMPTE_SANS_PERMUTATIONS_Lun_21-12-2026.py <racine> [--saboter]
CODE : 0 si tous les cas sont verts (et, avec --saboter, si chaque sabotage fait rougir le cas qu'il vise) ; 1 sinon ; 2 si
un contrôle n'a pas pu tourner : usage, fichier absent, texte à saboter introuvable (R-734).

① RÔLE — Prouver que la séparation d'A-1611 ne change aucun résultat, par des cas qui savent rougir (R-731).
② CONTEXTE D'APPEL — À la main avant livraison ; la certification de nuit (racine en seul argument, puis --saboter).
③ ENTRÉE — argv : la racine ; --saboter facultatif. Lus sous la racine : programmes/MODULE_JUGEMENT.py,
  programmes/CONTRATS_DES_FICHIERS.py (chargé par le module) et TABLEAU, les 100 vraies opérations étalons de C5.
④ CONDITIONS D'ENTRÉE — Ces trois fichiers existent.
⑤ SORTIE — UNE valeur, le code dit en « CODE » ; une ligne par cas et par sabotage. [rend: 1]
⑥ TRAITEMENT — ① charger le module de la racine · ② construire le témoin (TEXTE_DE_L_ANCIENNE) · ③ jouer les cas ·
  ④ avec --saboter : pour chaque sabotage, écrire dans un dossier temporaire une copie du module où UN texte est
  remplacé, la charger, rejouer les cas, exiger que le cas visé rougisse.
⑦ UNITÉ — Gains en euros ; observations et mélanges en nombres.
⑧ POURQUOI — Décision de Jean-Luc du 21-12-2026 à 22h05 (« Donc fais la recommandation de expert ») : l'accélération
  n'entre dans la livraison que si les résultats sont identiques à l'octet près. Le TÉMOIN est l'ancien code, recopié
  ici EXPRÈS, tel qu'il était au commit 1c1d6a1b03 : une référence figée, jamais appelée par un programme et jamais à
  corriger ; ce n'est pas une seconde implémentation à entretenir (R-708). Si la règle du compte change un jour par
  décision, cette épreuve se retire, elle ne s'adapte pas.
⑨ CE QUI CLOCHE — ① Les listes tirées au hasard s'arrêtent à 300 opérations : au-delà, l'ancienne fonction est trop lente
  pour une épreuve courte ; les vraies versions de C-53 (des milliers d'opérations) ont été comparées à part, fichiers
  de résultats entiers (BACKLOG A-1611). ② L'espion compte les objets `random.Random` créés et les mélanges faits par
  eux ou par `random.shuffle` ; un hasard tiré autrement (numpy, os.urandom) lui échapperait.
⑩ EFFET — Écrit et efface un dossier temporaire ; rien dans la racine.
⑪ TERMINAISON — Rend la main : boucles bornées, aucun sous-processus, aucun réseau. [sort: oui — code de sortie]
"""
import copy
import csv
import importlib.util
import os
import random
import shutil
import sys
import tempfile

MODULE = "programmes/MODULE_JUGEMENT.py"
TABLEAU = "donnees/TABLEAU_100_TRADES_C5E10_Sam_01-08-2026_23h35.csv"
SEUIL = 0.05                # seuil d'épreuve du contrôle « perte à coup sûr » ; la loi lit le sien à la table
MELANGES = 2000             # le nombre écrit le 05-11-2026 (n°106) ; l'épreuve le redit pour qu'un changement se voie

# LE TÉMOIN FIGÉ : le code d'`observations_independantes` au commit 1c1d6a1b03 (avant A-1611), sans sa fiche. NE PAS CORRIGER.
TEXTE_DE_L_ANCIENNE = r'''
def ancienne(ops):
    import datetime
    import math
    import random
    tirages, graine = 2000, 20261105   # constantes de CALCUL de la probabilité affichée, qui ne décide rien (⑧)
    methode = ("chevauchement reel des positions : facteur = 1 + 2 x (somme, sur les paires d'operations ouvertes en "
               "meme temps, bornes comprises, du produit des ecarts de gain a la moyenne) / (somme des carres des "
               "ecarts), ramene a 1 s'il est plus petit ; observations mesurees = operations / facteur ; observations "
               "retenues = le plus petit des observations mesurees et du nombre K de periodes distinctes (positions "
               "deux a deux jamais ouvertes en meme temps) ; probabilite sous le hasard par %d permutations des gains "
               "(graine %d), affichee, ne decide pas" % (tirages, graine))
    rendu = {"n_operations": len(ops), "n_observations": None, "observations_mesurees": None,
             "periodes_distinctes": None, "taille_des_groupes": None,
             "paires_qui_se_chevauchent": None, "p_hasard": None, "methode": methode, "motif": None}
    illisibles, lues = [], []
    for i, o in enumerate(ops):
        if "net" not in o:
            raise ValueError("operation n°%d : case 'net' absente (%r)" % (i, o))
        g = o["net"]
        if isinstance(g, bool) or not isinstance(g, (int, float)) or not math.isfinite(g):
            raise ValueError("operation n°%d (%s, entree %s) : gain net %r, pas un nombre fini"
                             % (i, o.get("valeur", "valeur inconnue"), o.get("date_entree"), g))
        bornes = []
        for cle in ("date_entree", "date_sortie"):
            t = o.get(cle)
            try:
                if not isinstance(t, str) or len(t) != 10 or t[4] != "-" or t[7] != "-":
                    raise ValueError(t)
                bornes.append(datetime.date.fromisoformat(t))
            except ValueError:
                illisibles.append("operation n°%d (%s, gain %r) : %s %s"
                                  % (i, o.get("valeur", "valeur inconnue"), g, cle,
                                     "absente" if cle not in o else "%r illisible (attendu AAAA-MM-JJ)" % (t,)))
                break
        if len(bornes) == 2:
            if bornes[1] < bornes[0]:
                raise ValueError("operation n°%d (%s) : sortie %s avant l'entree %s"
                                 % (i, o.get("valeur", "valeur inconnue"), bornes[1], bornes[0]))
            lues.append((bornes[0], bornes[1], float(g)))
    if illisibles:
        rendu["motif"] = ("%d operation(s) sans date d'entree ou de sortie lisible, la mesure est INCONNUE : %s"
                          % (len(illisibles), " ; ".join(illisibles[:3]) + (" ; ..." if len(illisibles) > 3 else "")))
        return rendu
    n = len(lues)
    if n <= 1:
        rendu.update(n_observations=float(n), observations_mesurees=float(n), periodes_distinctes=n,
                     taille_des_groupes=1.0, paires_qui_se_chevauchent=0)
        return rendu
    lues.sort()
    periodes, fin = 0, None   # K : positions deux a deux jamais ouvertes ensemble, par date de sortie croissante
    for debut, sortie, _ in sorted(lues, key=lambda x: x[1]):
        if fin is None or debut > fin:
            periodes += 1
            fin = sortie
    rendu["periodes_distinctes"] = periodes
    paires = [(i, j) for i in range(n) for j in range(i + 1, n)
              if not (lues[i][1] < lues[j][0] or lues[j][1] < lues[i][0])]
    rendu["paires_qui_se_chevauchent"] = len(paires)
    gains = [g for _, _, g in lues]
    moyenne = sum(gains) / n
    ecart = [g - moyenne for g in gains]
    somme_carres = sum(e * e for e in ecart)
    if somme_carres == 0.0:
        rendu["motif"] = ("les %d gains sont tous egaux : leur ressemblance n'a pas de sens, "
                          "la mesure est INCONNUE" % n)
        return rendu
    facteur = 1.0 + 2.0 * sum(ecart[i] * ecart[j] for i, j in paires) / somme_carres
    taille = max(facteur, 1.0)
    observations_mesurees = n / taille
    retenu = min(observations_mesurees, float(periodes))
    rendu.update(n_observations=retenu, observations_mesurees=observations_mesurees,
                 taille_des_groupes=n / retenu)
    if paires:
        hasard = random.Random(graine)
        melange = list(ecart)
        atteint = 0
        for _ in range(tirages):
            hasard.shuffle(melange)
            if 1.0 + 2.0 * sum(melange[i] * melange[j] for i, j in paires) / somme_carres >= facteur - 1e-12:
                atteint += 1
        rendu["p_hasard"] = atteint / tirages
    return rendu
'''

# LES SABOTAGES : nom → (texte présent UNE fois dans le module, remplacement, début du nom du cas qui DOIT rougir)
SABOTAGES = {
    "S01_compte_sans_la_borne_K": ("    retenu = min(observations_mesurees, float(periodes))\n",
                                   "    retenu = observations_mesurees\n", "A1"),
    # S02 et S03 : le même calcul en mathématiques, un autre arrondi au dernier chiffre. Renverser l'ordre des paires ou
    # passer par math.fsum ne changeait rien sous Python 3.13 (mesuré le 21-12-2026 : depuis la version 3.12, sum
    # compense les arrondis) ; GitHub joue la 3.11, qui ne le fait pas. Ces deux-ci mordent sous les deux.
    "S02_division_dans_la_somme": ("sum(ecart[i] * ecart[j] for i, j in paires) / somme_carres\n    taille",
                                   "sum(ecart[i] * ecart[j] / somme_carres for i, j in paires)\n    taille", "A2"),
    "S03_division_par_l_inverse": ("    observations_mesurees = n / taille\n",
                                   "    observations_mesurees = n * (1.0 / taille)\n", "A2"),
    "S04_date_illisible_ignoree": ("    if illisibles:\n        rendu[\"motif\"]", "    if False:\n        rendu[\"motif\"]", "A3"),
    "S05_une_seule_operation_mesuree": ("    if n <= 1:\n        rendu.update(n_observations=float(n)",
                                        "    if n < 1:\n        rendu.update(n_observations=float(n)", "A3"),
    "S06_gains_egaux_mesures": ("    if somme_carres == 0.0:\n        rendu[\"motif\"]",
                                "    if False:\n        rendu[\"motif\"]", "A3"),
    "S07_sortie_avant_entree_acceptee": ("            if bornes[1] < bornes[0]:", "            if False:", "A3"),
    "S08_melanges_remis_pour_le_type": ("compte_des_observations_independantes(ops_t)[0][",
                                        "observations_independantes(ops_t)[", "B1"),
    "S09_melanges_remis_pour_la_strategie": ("compte_des_observations_independantes(tous)[0][",
                                             "observations_independantes(tous)[", "B1"),
    "S10_melanges_caches_dans_le_compte": ("    return rendu, ((ecart, paires, somme_carres, facteur) if paires else None)\n",
                                           "    import random\n    random.Random(1).shuffle(list(ecart))\n"
                                           "    return rendu, ((ecart, paires, somme_carres, facteur) if paires else None)\n",
                                           "B1"),
    "S11_le_total_remplace_par_le_type": ("compte_des_observations_independantes(tous)[0][",
                                          "compte_des_observations_independantes(ops_t)[0][", "B2"),
    "S12_p_hasard_oubliee": ("        rendu[\"p_hasard\"] = atteint / TIRAGES_DU_HASARD_DES_OBSERVATIONS\n", "", "C1"),
    "S13_un_melange_de_moins": ("TIRAGES_DU_HASARD_DES_OBSERVATIONS = 2000\n",
                                "TIRAGES_DU_HASARD_DES_OBSERVATIONS = 1999\n", "C2"),
    "S14_autre_graine": ("GRAINE_DU_HASARD_DES_OBSERVATIONS = 20261105\n",
                         "GRAINE_DU_HASARD_DES_OBSERVATIONS = 20261106\n", "C1"),
    "S15_liste_recue_retournee": ("        return rendu, None\n    lues.sort()\n",
                                  "        return rendu, None\n    ops.reverse()\n    lues.sort()\n", "A4"),
}


def charger(racine, chemin, nom):
    """Charge un module Python par son chemin.
    ① RÔLE — donner le module éprouvé, celui de la racine ou une copie sabotée · ② CONTEXTE D'APPEL — `main`, une fois par
    état · ③ ENTRÉE — `racine` : ses programmes/ sont ajoutés à sys.path (le module charge le contrat) ; `chemin` ; `nom` ·
    ④ CONDITIONS D'ENTRÉE — le fichier existe · ⑤ SORTIE — le module [rend: 1] · ⑥ TRAITEMENT — spec_from_file_location puis
    exécution · ⑦ UNITÉ — — · ⑧ POURQUOI — par chemin : jamais un module déjà importé · ⑨ CE QUI CLOCHE — — ·
    ⑩ EFFET — allonge sys.path · ⑪ TERMINAISON — rend la main ou lève ce que le fichier lève [sort: non]"""
    p = os.path.join(racine, "programmes")
    if p not in sys.path:
        sys.path.insert(0, p)
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def temoin():
    """Rend l'ancienne fonction, construite depuis TEXTE_DE_L_ANCIENNE.
    ① RÔLE — la référence figée · ② CONTEXTE D'APPEL — `main`, une fois · ③ ENTRÉE — — · ④ CONDITIONS D'ENTRÉE — — ·
    ⑤ SORTIE — la fonction [rend: 1] · ⑥ TRAITEMENT — exec du texte dans un espace neuf · ⑦ UNITÉ — — · ⑧ POURQUOI — un TEXTE,
    et non une fonction de ce fichier : personne ne peut l'appeler par mégarde · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — ·
    ⑪ TERMINAISON — rend la main [sort: non]"""
    espace = {}
    exec(compile(TEXTE_DE_L_ANCIENNE, "<ancienne fonction, 1c1d6a1b03>", "exec"), espace)
    return espace["ancienne"]


def rendu_ou_erreur(f, ops):
    """Rend le texte exact de ce qu'une fonction rend, ou de l'erreur qu'elle lève.
    ① RÔLE — comparer à l'octet, erreurs comprises · ② CONTEXTE D'APPEL — les cas A et C · ③ ENTRÉE — `f`, `ops` ·
    ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — un texte [rend: 1] · ⑥ TRAITEMENT — repr (chaque nombre à virgule s'écrit avec
    tous ses chiffres, les cases dans leur ordre) · ⑦ UNITÉ — — · ⑧ POURQUOI — « == » laisserait passer 1 pour 1.0 et un
    autre ordre des cases · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main ; n'attrape que les erreurs
    ordinaires [sort: non]"""
    try:
        return repr(f(ops))
    except Exception as ex:
        return "LEVE %s: %s" % (type(ex).__name__, ex)


def jour(k):
    """Le k-ième jour après le 03-01-2000, AAAA-MM-JJ.
    ① RÔLE — des dates valides · ② CONTEXTE D'APPEL — les listes fabriquées · ③ ENTRÉE — `k` entier ≥ 0 ·
    ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — un texte [rend: 1] · ⑥ TRAITEMENT — addition de jours · ⑦ UNITÉ — jours du
    calendrier · ⑧ POURQUOI — un calendrier vrai · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main
    [sort: non]"""
    import datetime
    return (datetime.date(2000, 1, 3) + datetime.timedelta(days=k)).isoformat()


def operation(entree, duree, net):
    """Fabrique une opération.
    ① RÔLE — une liste d'épreuve lisible · ② CONTEXTE D'APPEL — les cas · ③ ENTRÉE — `entree` : jour d'achat (rang) ; `duree`
    en jours ; `net` en euros · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — un dictionnaire [rend: 1] · ⑥ TRAITEMENT — — ·
    ⑦ UNITÉ — euros, jours · ⑧ POURQUOI — — · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main [sort: non]"""
    return {"date_entree": jour(entree), "date_sortie": jour(entree + duree), "valeur": "V", "net": net}


def vraies_operations(racine):
    """Lit les 100 opérations étalons de C5 (R-732 : un cas au moins vient d'une vraie ligne).
    ① RÔLE — de vraies opérations · ② CONTEXTE D'APPEL — `main`, une fois · ③ ENTRÉE — la racine · ④ CONDITIONS D'ENTRÉE —
    TABLEAU existe · ⑤ SORTIE — la liste [rend: 1] · ⑥ TRAITEMENT — csv, virgule décimale lue · ⑦ UNITÉ — euros ·
    ⑧ POURQUOI — — · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — lit un fichier · ⑪ TERMINAISON — rend la main ou lève OSError
    [sort: non]"""
    with open(os.path.join(racine, TABLEAU), encoding="utf-8") as f:
        return [{"date_entree": t["date_entree"], "date_sortie": t["date_sortie"], "valeur": t["valeur"],
                 "net": float(t["net_eur"].replace(",", "."))} for t in csv.DictReader(f, delimiter=";")]


def listes_au_hasard():
    """Rend 122 listes d'opérations tirées au hasard, graine fixe : 120 de 2 à 25 opérations, puis 150 et 300.
    ① RÔLE — couvrir des chevauchements de toutes sortes · ② CONTEXTE D'APPEL — `main`, une fois · ③ ENTRÉE — — ·
    ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — une liste de listes [rend: 1] · ⑥ TRAITEMENT — étalement et durées tirés ; gains
    normaux, entiers (une liste sur trois) ou d'échelles très différentes (une sur trois) · ⑦ UNITÉ — euros, jours ·
    ⑧ POURQUOI — des échelles différentes : c'est là que l'ordre des additions se voit au dernier chiffre · ⑨ CE QUI CLOCHE —
    ⑨ ① du programme · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main [sort: non]"""
    r = random.Random(1611)
    listes = []
    for k, n in enumerate([r.randint(2, 25) for _ in range(120)] + [150, 300]):
        etendue = r.choice((5, 40, 400)) if n <= 25 else 900
        ops = []
        for _ in range(n):
            net = (r.gauss(0, 2000), r.randint(-3000, 3000), r.gauss(0, 1) * 10 ** r.randint(-3, 5))[k % 3]
            ops.append(operation(r.randint(0, etendue), r.randint(0, 25), net))
        listes.append(ops)
    return listes


def cas_limites():
    """Rend les cas limites : (nom, liste d'opérations).
    ① RÔLE — 0 et 1 opération, dates illisibles, gains égaux, aucune paire, entrées refusées · ② CONTEXTE D'APPEL — `main`,
    une fois · ③ ENTRÉE — — · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — une liste de couples [rend: 1] · ⑥ TRAITEMENT — — ·
    ⑦ UNITÉ — — · ⑧ POURQUOI — les sorties anticipées de la fonction sont là où une séparation se trompe · ⑨ CE QUI CLOCHE —
    — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main [sort: non]"""
    bon = [operation(3 * k, 5, 100.0 * (k % 4) - 130) for k in range(8)]
    sans_date = {"date_sortie": jour(9), "valeur": "X", "net": 5.0}
    return [("aucune opération", []), ("une opération", [operation(0, 3, -12.5)]),
            ("une opération à gain entier", [operation(0, 3, 7)]), ("deux opérations, une paire", bon[:2]),
            ("entrée absente", bon + [sans_date]),
            ("cinq dates illisibles", bon + [dict(sans_date, date_entree=x) for x in ("", None, "05/11/2024", "20240105",
                                                                                      "2024-13-01")]),
            ("sortie illisible", bon + [{"date_entree": jour(1), "date_sortie": "2024-02-30", "net": 1.0}]),
            ("gains tous égaux", [operation(k, 3, 300.0) for k in range(7)]),
            ("gains tous nuls", [operation(k, 3, 0) for k in range(7)]),
            ("aucune paire", [operation(10 * k, 3, 50.0 * k - 90) for k in range(9)]),
            ("toutes ensemble", [operation(0, 9, 50.0 * k * k - 90) for k in range(9)]),
            ("sortie le jour d'une entrée", [operation(3 * k, 3, 50.0 * k - 90) for k in range(9)]),
            ("sortie avant l'entrée", bon + [operation(9, -2, 1.0)]), ("gain absent", bon + [{"date_entree": jour(1)}]),
            ("gain non fini", bon + [operation(1, 2, float("nan"))]), ("gain booléen", bon + [operation(1, 2, True)]),
            ("gain en texte", bon + [operation(1, 2, "12")]),
            ("date illisible puis gain absent", bon + [sans_date, {"date_entree": jour(1)}])]


class Espion(random.Random):
    """Un `random.Random` qui se compte.
    ① RÔLE — dire combien de générateurs et de mélanges un appel fait · ② CONTEXTE D'APPEL — `espionner` · ③ ENTRÉE — celle de
    `random.Random` · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — — [rend: rien] · ⑥ TRAITEMENT — incrémente deux compteurs de
    classe, puis fait ce que fait `random.Random` · ⑦ UNITÉ — nombres · ⑧ POURQUOI — (b) se prouve en exécutant, pas en
    lisant le code · ⑨ CE QUI CLOCHE — ⑨ ② du programme · ⑩ EFFET — compteurs · ⑪ TERMINAISON — rend la main [sort: non]"""
    crees = melanges = 0

    def __init__(self, *a):
        Espion.crees += 1
        super().__init__(*a)

    def shuffle(self, x):
        Espion.melanges += 1
        return super().shuffle(x)


def espionner(f):
    """Exécute `f()` avec le hasard espionné ; rend (générateurs créés, mélanges, ce que f rend).
    ① RÔLE — compter les mélanges · ② CONTEXTE D'APPEL — B1 et C2 · ③ ENTRÉE — `f`, sans argument · ④ CONDITIONS D'ENTRÉE — —
    · ⑤ SORTIE — trois valeurs [rend: 3] · ⑥ TRAITEMENT — remplacer `random.Random` et `random.shuffle` le temps de l'appel,
    comparer l'état du générateur commun (un tirage direct compte pour un mélange), remettre · ⑦ UNITÉ — nombres ·
    ⑧ POURQUOI — — · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — rétabli à la sortie · ⑪ TERMINAISON — celle de `f` [sort: non]"""
    vrai, vrai_melange, etat = random.Random, random.shuffle, random.getstate()
    Espion.crees = Espion.melanges = 0
    commun = Espion(0)
    Espion.crees = 0
    random.Random, random.shuffle = Espion, commun.shuffle
    try:
        r = f()
    finally:
        random.Random, random.shuffle = vrai, vrai_melange
    return Espion.crees, Espion.melanges + (random.getstate() != etat), r


def jouer_les_cas(J, ancienne, vraies, hasard, limites):
    """Joue les huit cas sur un module ; rend la liste (nom, vert, détail).
    ① RÔLE — les preuves (a), (b), (c) · ② CONTEXTE D'APPEL — `main`, une fois par état · ③ ENTRÉE — `J` : le module ;
    `ancienne` : couple (la fonction témoin, ses rendus déjà calculés par identité de liste) ; `vraies`, `hasard`, `limites` :
    les listes · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — une liste de triplets [rend: 1] · ⑥ TRAITEMENT — A1 vraies opérations
    (les 100, puis des tranches de 30, puis une valeur à la fois), A2 listes au hasard, A3 cas limites : le compte = l'ancien
    sans p_hasard ; A4 liste reçue intacte ; B1 aucun mélange dans perte_a_coup_sur_d_un_type ; B2 mêmes jugements qu'avec l'ancienne fonction ; C1
    dictionnaire entier = l'ancien ; C2 exactement 2 000 mélanges · ⑦ UNITÉ — — · ⑧ POURQUOI — un cas qui lève est ROUGE,
    jamais muet · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — remplace puis rétablit deux noms du module (B2) · ⑪ TERMINAISON — rend la
    main [sort: non]"""
    res = []
    vieille, connus = ancienne
    vraies, hasard, limites = copy.deepcopy((vraies, hasard, limites))   # un sabotage qui modifie une liste ne gâte pas la suite

    def avant(ops):
        """L'ancien rendu, calculé une fois par liste. ① RÔLE — ne pas refaire 2 000 mélanges à chaque sabotage ·
        ② CONTEXTE D'APPEL — les cas · ③ ENTRÉE — `ops` · ④ CONDITIONS D'ENTRÉE — la liste vit pendant toute l'épreuve ·
        ⑤ SORTIE — le texte [rend: 1] · ⑥ TRAITEMENT — mémoire par repr de la liste · ⑦ UNITÉ — — · ⑧ POURQUOI — — ·
        ⑨ CE QUI CLOCHE — — · ⑩ EFFET — remplit la mémoire · ⑪ TERMINAISON — rend la main [sort: non]"""
        cle = repr(ops)
        if cle not in connus:
            connus[cle] = rendu_ou_erreur(vieille, ops)
        return connus[cle]

    def sans_p(texte):
        """Le rendu ancien, sa probabilité effacée. ① RÔLE — « toutes les cases sauf p_hasard » · ② CONTEXTE D'APPEL — A1 à A3 ·
        ③ ENTRÉE — un texte de `rendu_ou_erreur` · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — un texte [rend: 1] ·
        ⑥ TRAITEMENT — la valeur entre « 'p_hasard': » et la virgule devient None · ⑦ UNITÉ — — · ⑧ POURQUOI — — ·
        ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main [sort: non]"""
        debut, milieu, fin = texte.partition("'p_hasard': ")
        return debut + milieu + ("None" + fin[fin.index(","):] if milieu else "")

    def un(nom, f):
        """Joue un cas. ① RÔLE — une exception rend le cas ROUGE · ② CONTEXTE D'APPEL — ce programme · ③ ENTRÉE — nom, fonction
        rendant (vert, détail) · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — aucune valeur [rend: rien] · ⑥ TRAITEMENT — appeler,
        attraper, ranger · ⑦ UNITÉ — — · ⑧ POURQUOI — R-734 · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — allonge `res` ·
        ⑪ TERMINAISON — rend la main [sort: non]"""
        try:
            v, d = f()
        except Exception as ex:
            v, d = False, "LEVE %s: %s" % (type(ex).__name__, ex)
        res.append((nom, bool(v), d))

    def comparer(listes, apres, attendu):
        """Compare deux rendus sur des listes nommées. ① RÔLE — le corps commun d'A1 à A3 et de C1 · ② CONTEXTE D'APPEL — ces cas ·
        ③ ENTRÉE — couples (nom, liste) ; les deux façons de rendre · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — (vert, détail)
        [rend: 2] · ⑥ TRAITEMENT — égalité de textes · ⑦ UNITÉ — — · ⑧ POURQUOI — — · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — ·
        ⑪ TERMINAISON — rend la main [sort: non]"""
        ecarts = [n for n, ops in listes if apres(ops) != attendu(ops)]
        return not ecarts, "%d liste(s) comparée(s), %d écart(s) %s" % (len(listes), len(ecarts), ecarts[:3])

    compte = (lambda ops: rendu_ou_erreur(lambda o: J.compte_des_observations_independantes(o)[0], ops))
    entier = (lambda ops: rendu_ou_erreur(J.observations_independantes, ops))
    par_valeur = {}
    for o in vraies:
        par_valeur.setdefault(o["valeur"], []).append(o)
    reelles = [("les 100", vraies)] + [("rangs %d à %d" % (k, k + 30), vraies[k:k + 30]) for k in range(0, 71, 10)]
    reelles += sorted(par_valeur.items())
    au_hasard = [("tirée n°%d" % k, ops) for k, ops in enumerate(hasard)]
    un("A1 compte = ancienne fonction, vraies opérations de C5", lambda: comparer(reelles, compte, lambda o: sans_p(avant(o))))
    un("A2 compte = ancienne fonction, listes tirées au hasard", lambda: comparer(au_hasard, compte, lambda o: sans_p(avant(o))))
    un("A3 compte = ancienne fonction, cas limites et erreurs", lambda: comparer(limites, compte, lambda o: sans_p(avant(o))))

    def a4():
        """A4. ① RÔLE — la liste reçue n'est pas modifiée (superviseur R-759 d'A-1611, § 5) · ② CONTEXTE D'APPEL — `un` ·
        ③ ENTRÉE — — · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — (vert, détail) [rend: 2] · ⑥ TRAITEMENT — texte exact de chaque
        liste avant et après l'appel du compte · ⑦ UNITÉ — — · ⑧ POURQUOI — l'appelant relit la même liste pour le type
        suivant : un tri sur place changerait l'ordre de ses additions · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON —
        rend la main [sort: non]"""
        changees = []
        for nom, ops in reelles + au_hasard:
            texte = repr(ops)
            J.compte_des_observations_independantes(ops)
            if repr(ops) != texte:
                changees.append(nom)
        return not changees, "%d liste(s), %d modifiée(s) %s" % (len(reelles + au_hasard), len(changees), changees[:3])
    un("A4 la liste reçue n'est pas modifiée", a4)

    # LES TYPES D'ÉPREUVE : un vrai type par valeur, des pertes certaines, des gains égaux ; la stratégie = le type + le reste
    pertes = [operation(2 * k, 5, -900.0 - 40 * (k % 7)) for k in range(40)]
    egaux = [operation(k, 3, 300.0) for k in range(7)]
    types = [(n, ops, vraies) for n, ops in reelles] + [("pertes", pertes, pertes), ("égaux", egaux, vraies + egaux),
                                                         ("vide", [], vraies), ("égaux seuls", egaux, egaux)]

    def jugements():
        """Juge chaque type. ① RÔLE — l'appelant éprouvé, exécuté · ② CONTEXTE D'APPEL — B1, B2 · ③ ENTRÉE — — · ④ CONDITIONS
        D'ENTRÉE — — · ⑤ SORTIE — une liste de textes [rend: 1] · ⑥ TRAITEMENT — statut, raison et ligne d'affichage entière ·
        ⑦ UNITÉ — — · ⑧ POURQUOI — — · ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main [sort: non]"""
        rendus = []
        for _n, ops, tous in types:
            ligne = {}
            rendus.append(repr((J.perte_a_coup_sur_d_un_type(ops, SEUIL, ligne, tous), ligne)))
        return rendus

    def b1():
        """B1. ① RÔLE — (b), aucun mélange · ② CONTEXTE D'APPEL — `un` · ③ ENTRÉE — — · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE —
        (vert, détail) [rend: 2] · ⑥ TRAITEMENT — espionner ; l'espion est CALIBRÉ sur un cas qu'il doit voir (l'ancienne
        fonction) · ⑦ UNITÉ — mélanges · ⑧ POURQUOI — un espion aveugle rendrait zéro partout · ⑨ CE QUI CLOCHE — — · ⑩ EFFET
        — — · ⑪ TERMINAISON — rend la main [sort: non]"""
        vu = espionner(lambda: vieille(vraies))[:2]
        c, m, rendus = espionner(jugements)
        return vu == (1, MELANGES) and (c, m) == (0, 0), \
            "%d types jugés : %d générateur(s), %d mélange(s) (attendu 0, 0) · calibrage, l'ancienne fonction : %r (attendu %r)" \
            % (len(rendus), c, m, vu, (1, MELANGES))

    def b2():
        """B2. ① RÔLE — (b), mêmes jugements · ② CONTEXTE D'APPEL — `un` · ③ ENTRÉE — — · ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE —
        (vert, détail) [rend: 2] · ⑥ TRAITEMENT — juger, puis rejuger chaque type à la main avec l'ancien compte (les deux
        nombres d'observations viennent du témoin) · ⑦ UNITÉ — — · ⑧ POURQUOI — les deux nombres peuvent être justes et mal
        branchés (S11) · ⑨ CE QUI CLOCHE — le reste du jugement (Student, signe) est celui du module · ⑩ EFFET — le compte du
        module remplacé puis rétabli · ⑪ TERMINAISON — rend la main [sort: non]"""
        faits = []
        for _n, ops, tous in types:
            if not ops:
                continue
            ligne = {}
            J.perte_a_coup_sur_d_un_type(ops, SEUIL, ligne, tous)
            n_type, n_tous = vieille(ops)["n_observations"], vieille(tous)["n_observations"]
            attendu = J.probabilite_epoque_perdante([o["net"] for o in ops], n_type, [o["net"] for o in tous], n_tous)
            faits.append(repr(ligne["observations_retenues"]) == repr(n_type)
                         and (ligne.get("p_perdante") is None or repr(ligne["p_perdante"]) == repr(attendu["p_perdante"]))
                         and (ligne.get("p_perdante") is None) == bool(attendu["motif"]))
        statuts = [r.split("'")[1] for r in jugements()]
        return all(faits) and {"PASSE", "PERDANT", "INCONNU"} <= set(statuts), \
            "%d types, %d conformes ; statuts vus %s (les trois sont exigés)" % (len(faits), sum(faits), sorted(set(statuts)))
    un("B1 perte à coup sûr : aucun mélange", b1)
    un("B2 perte à coup sûr : mêmes nombres, mêmes probabilités", b2)
    un("C1 observations_independantes = l'ancienne fonction, p_hasard comprise",
       lambda: comparer(reelles + au_hasard[:60] + limites, entier, avant))

    def c2():
        """C2. ① RÔLE — (c), la probabilité est là et vient de 2 000 mélanges · ② CONTEXTE D'APPEL — `un` · ③ ENTRÉE — — ·
        ④ CONDITIONS D'ENTRÉE — — · ⑤ SORTIE — (vert, détail) [rend: 2] · ⑥ TRAITEMENT — espionner sur les 100 vraies
        opérations · ⑦ UNITÉ — mélanges, probabilité · ⑧ POURQUOI — le verdict final affiche cette probabilité (A-304) ·
        ⑨ CE QUI CLOCHE — — · ⑩ EFFET — — · ⑪ TERMINAISON — rend la main [sort: non]"""
        c, m, r = espionner(lambda: J.observations_independantes(vraies))
        return (c, m) == (1, MELANGES) and isinstance(r["p_hasard"], float), \
            "%d générateur, %d mélanges, p_hasard %r" % (c, m, r["p_hasard"])
    un("C2 observations_independantes mélange 2 000 fois et rend p_hasard", c2)
    return res


def main():
    """Programme principal : les cas sur la racine, puis les sabotages demandés.
    ① RÔLE — enchaîner l'épreuve · ② CONTEXTE D'APPEL — le lancement · ③ ENTRÉE — argv · ④ CONDITIONS D'ENTRÉE — ④ du programme
    · ⑤ SORTIE — le code [rend: 1] · ⑥ TRAITEMENT — ⑥ du programme · ⑦ UNITÉ — — · ⑧ POURQUOI — ⑧ du programme · ⑨ CE QUI
    CLOCHE — ⑨ du programme · ⑩ EFFET — un dossier temporaire, effacé · ⑪ TERMINAISON — rend le code ; le bas du fichier sort
    [sort: non]"""
    if len(sys.argv) < 2 or sys.argv[2:] not in ([], ["--saboter"]):
        print("USAGE : python3 -B %s <racine> [--saboter]" % os.path.basename(__file__))
        return 2
    racine = os.path.abspath(sys.argv[1])
    try:
        with open(os.path.join(racine, MODULE), encoding="utf-8") as f:
            texte = f.read()
        J = charger(racine, os.path.join(racine, MODULE), "jugement_a1611")
        donnees = (temoin(), {}), vraies_operations(racine), listes_au_hasard(), cas_limites()
    except Exception as ex:
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s: %s" % (type(ex).__name__, ex))
        return 2
    code = 0
    print("Z0 — la racine telle quelle")
    for nom, v, d in jouer_les_cas(J, *donnees):
        print("  %s %s — %s" % ("VERT " if v else "ROUGE", nom, d))
        code = code if v else 1
    if sys.argv[2:]:
        dossier = tempfile.mkdtemp(prefix="a1611_")
        try:
            for sab, (avant, apres, vise) in SABOTAGES.items():
                if texte.count(avant) != 1:
                    print("ARRÊT : %s, le texte visé est présent %d fois" % (sab, texte.count(avant)))
                    return 2
                chemin = os.path.join(dossier, sab + ".py")
                with open(chemin, "w", encoding="utf-8") as f:
                    f.write(texte.replace(avant, apres))
                rouges = [n for n, v, _d in jouer_les_cas(charger(racine, chemin, sab), *donnees) if not v]
                mord = any(n.startswith(vise) for n in rouges)
                print("  %s %s (visé %s) — rouges : %s" % ("MORD " if mord else "MUET ", sab, vise,
                                                           ", ".join(n.split(" ")[0] for n in rouges) or "aucun"))
                code = code if mord else 1
        finally:
            shutil.rmtree(dossier, ignore_errors=True)
    print("CODE %d" % code)
    return code


if __name__ == "__main__":
    sys.exit(main())
