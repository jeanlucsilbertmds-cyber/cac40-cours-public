#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""POSER_DES_SERIES_EN_MORCEAUX.py — Sam 05-12-2026 (Paris). Simulation uniquement : aucun ordre réel.

LE SENS EN TÊTE — Depuis A-1294 (décision de Jean-Luc, option ① ; conception du superviseur R-759 du 05-12-2026,
PLAN_R505/preuves/SUPERVISEUR_SERIES.md, jugée « DE FOND »), le juge ne lit plus un fichier unique de séries au chemin
`CONTRATS_DES_FICHIERS.SERIES_DES_VERSIONS_ENVOYEES` : il y lit un RELEVÉ des morceaux, et les morceaux vivent à côté
des tranches dans la chaîne (`CHAINE_<STRATÉGIE>_<ESSAI>/e2/tranche_<k>_SERIES_QUOTIDIENNES.csv`). Les épreuves qui
posaient un fichier unique doivent donc poser des morceaux. Cet outil est LA façon de le faire dans un dépôt d'épreuve
(superviseur, §3 point 3 : « une fonction d'outil unique […] qui appelle l'écrivain officiel : aucune épreuve ne
fabrique un relevé à la main »).

① RÔLE — `poser` : écrire dans une chaîne d'épreuve les morceaux de séries (et, au besoin, les tranches témoignées
  qu'ils accompagnent), puis le relevé des morceaux par `COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE.ecrire_le_releve_des_morceaux`
  au chemin de chaque version ; `decouper` : couper des lignes de séries en morceaux par blocs contigus de versions.
② CONTEXTE D'APPEL — Les épreuves : EPREUVES_DES_SERIES_EN_MORCEAUX, DE_LA_REUNION_I1, J_PORTE_D_ENTREE,
  DES_SERIES_QUOTIDIENNES, DU_LOT_M2, DU_LOT_R3B, DE_LA_REUNION_3 ; importé par chemin.
③ ENTRÉE — Voir chaque fonction.
④ CONDITIONS D'ENTRÉE — Les modules passés en argument sont ceux de la racine éprouvée (une copie sabotée doit être
  celle qu'on appelle).
⑤ SORTIE — Voir chaque fonction.
⑥ TRAITEMENT — Définir les fonctions.
⑦ UNITÉ — Euros par séance (les gains des lignes).
⑧ POURQUOI — R-708 : une seule façon de poser des séries, celle du circuit ; une épreuve qui écrirait son propre relevé
  pourrait s'accorder avec un lecteur faux.
⑨ CE QUI CLOCHE — ① Les fichiers de tranche créés par l'outil (quand la chaîne n'en témoigne pas) ne portent que la
  colonne id_version : ils suffisent au journal et à `morceaux_temoignes`, pas à `VERIFIER_LA_CHAINE.decoupage_mele`.
  ② Les morceaux s'écrivent au format de `JOUER_LES_VERSIONS.ecrire_les_series` (csv, « \\n », repr du gain) sans
  l'importer : un changement de ce format devra être reporté ici.
⑩ EFFET — Écrit sous la chaîne et au chemin des relevés.
⑪ TERMINAISON — Rend la main.
"""
import csv
import os


def ecrire_un_morceau(chemin, lignes, C):
    """Écrit un morceau de séries au format du contrat.
    ① RÔLE — un morceau, comme la moulinette l'écrit. ② CONTEXTE D'APPEL — `poser`. ③ ENTRÉE — le chemin, les lignes
    [id_version, date, gain], le contrat. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — aucune. [rend: 0] ⑥ TRAITEMENT —
    en-tête SERIE_D_UNE_VERSION_ENVOYEE, « \\n », repr(float(gain)) (`JOUER_LES_VERSIONS.ecrire_les_series`).
    ⑦ UNITÉ — euros. ⑧ POURQUOI — les mêmes octets que la moulinette. ⑨ CE QUI CLOCHE — ⑨ ② de l'en-tête.
    ⑩ EFFET — écrit. ⑪ TERMINAISON — Rend la main. [sort: non]"""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as s:
        w = csv.writer(s, lineterminator="\n")
        w.writerow(list(C.SERIE_D_UNE_VERSION_ENVOYEE))
        for vid, d, g in lignes:
            w.writerow([vid, d, repr(float(g))])


def decouper(lignes, tailles):
    """Coupe des lignes de séries en morceaux par blocs CONTIGUS de versions (l'ordre des lignes est gardé).
    ① RÔLE — fabriquer n morceaux d'un fichier unique. ② CONTEXTE D'APPEL — les épreuves. ③ ENTRÉE — `lignes`
    [id_version, date, gain] groupées par version (comme l'écrit la moulinette) ; `tailles` : le nombre de versions de
    chaque morceau, dans l'ordre (exemple : [30, 5, 41, …]) ; la dernière taille peut être None (le reste).
    ④ CONDITIONS D'ENTRÉE — les lignes d'une version sont contiguës. ⑤ SORTIE — UNE valeur : la liste des morceaux
    (listes de lignes). [rend: 1] ⑥ TRAITEMENT — parcourir, changer de morceau quand le compte de versions est
    atteint. ⑦ UNITÉ — versions. ⑧ POURQUOI — l'écrivain par tranche coupe par blocs de versions. ⑨ CE QUI CLOCHE —
    une version dont les lignes ne sont pas contiguës lève ValueError. ⑩ EFFET — aucun. ⑪ TERMINAISON — Rend la main.
    [sort: non]"""
    morceaux, vues, courant, i = [[]], set(), None, 0
    for l in lignes:
        if l[0] != courant:
            if l[0] in vues:
                raise ValueError("lignes de %s non contiguës" % l[0])
            if courant is not None and tailles[i] is not None and len({x[0] for x in morceaux[-1]}) >= tailles[i]:
                morceaux.append([])
                i += 1
            courant = l[0]
            vues.add(courant)
        morceaux[-1].append(l)
    return morceaux


def poser(racine, ch, morceaux, fiche_ids, KR, VC, C):
    """Pose des morceaux de séries dans une chaîne d'épreuve et leur relevé au chemin de chaque version ; rend les relevés.

    ① RÔLE — Mettre une épreuve dans la forme A-1294. ② CONTEXTE D'APPEL — les épreuves listées dans l'en-tête.
    ③ ENTRÉE — `racine` : la racine d'épreuve · `ch` : le dossier de la chaîne, sous `racine` · `morceaux` : la liste,
      dans l'ordre de k, des lignes [id_version, date, gain] de chaque morceau · `fiche_ids` : les versions sous
      lesquelles poser le relevé · `KR`, `VC`, `C` : COMPTER_LES_ESSAIS_PAR_RESSEMBLANCE, VERIFIER_LA_CHAINE et
      CONTRATS_DES_FICHIERS de la racine éprouvée.
    ④ CONDITIONS D'ENTRÉE — Si la chaîne témoigne déjà « 2-tranche-<k> », ses rangs sont 0 … n − 1 avec n = le nombre
      de morceaux donnés.
    ⑤ SORTIE — UNE valeur : la liste des chemins relatifs des relevés écrits.
      [rend: 1]
    ⑥ TRAITEMENT — pour chaque k : ① si le journal ne témoigne pas « 2-tranche-<k> », écrire `e2/tranche_<k>.csv`
      (colonne id_version, les versions du morceau) et le témoigner (`VC.temoigner`) · ② écrire le morceau à
      `C.chemin_des_series_a_cote` du fichier témoigné · puis ③ `KR.ecrire_le_releve_des_morceaux(racine, ch, fiche_ids)`.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir le sens en tête.
    ⑨ CE QUI CLOCHE — Voir l'en-tête.
    ⑩ EFFET — Écrit sous la chaîne et au chemin des relevés.
    ⑪ TERMINAISON — Rend la main ; lève ce que lève l'écrivain (ValueError, OSError).
      [sort: non]
    """
    os.makedirs(ch, exist_ok=True)
    for k, lignes in enumerate(morceaux):
        t = VC.temoins(ch)
        etape = "2-tranche-%d" % k
        if etape not in t:
            rel = "e2/tranche_%d.csv" % k
            os.makedirs(os.path.join(ch, "e2"), exist_ok=True)
            with open(os.path.join(ch, rel), "w", encoding="utf-8", newline="") as f:
                vus = []
                for l in lignes:
                    if l[0] not in vus:
                        vus.append(l[0])
                f.write("id_version\n" + "".join(v + "\n" for v in vus))
            VC.temoigner(ch, etape, rel)
            t = VC.temoins(ch)
        ecrire_un_morceau(os.path.join(ch, C.chemin_des_series_a_cote(t[etape][0])), lignes, C)
    return KR.ecrire_le_releve_des_morceaux(racine, ch, fiche_ids)
