#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LIRE_AU_CARNET_DE_PROVENANCE.py — Jeu 24-12-2026 (Paris). Simulation uniquement, aucun ordre réel.

① RÔLE — Lire un fichier source en vérifiant qu'il est au carnet de provenance (donnees/PROVENANCE_DES_FICHIERS.csv), à son
  empreinte.
② CONTEXTE D'APPEL — Importé, jamais lancé : FABRIQUER_LA_TABLE_DES_DIVIDENDES, FABRIQUER_LES_AVIS_DES_BANQUES,
  LIRE_LES_AVIS_DES_BANQUES.
③ ENTRÉE — Voir `verifier_au_carnet`.
④ CONDITIONS D'ENTRÉE — Le carnet existe sous la racine.
⑤ SORTIE — Le module expose `CARNET`, `Refus` et `verifier_au_carnet`. [rend: 3]
⑥ TRAITEMENT — Voir la fonction.
⑦ UNITÉ — Des octets.
⑧ POURQUOI — Ces deux objets vivaient dans FABRIQUER_LA_TABLE_DES_DIVIDENDES. Le lecteur des avis, que le juge importe, y
  prenait la fonction, et toute la chaîne des dividendes entrait dans l'empreinte du juge et dans celle du carnet des
  résultats (superviseur R-759 du 24-12-2026, M1).
⑨ CE QUI CLOCHE — —
⑩ EFFET — Lit deux fichiers.
⑪ TERMINAISON — Rend la main ou lève. [sort: non]
"""
import csv
import hashlib
import os

CARNET = os.path.join("donnees", "PROVENANCE_DES_FICHIERS.csv")


class Refus(Exception):
    """Un refus voulu : une source n'est pas celle du carnet, une valeur ou une unité est inconnue, un dividende est
    mal formé ou en double.

    ① RÔLE — Distinguer un refus décidé (code 1) d'une panne (code 2).
    ② CONTEXTE D'APPEL — Levée par `verifier_au_carnet`, et par les programmes qui l'importent : FABRIQUER_LA_TABLE_DES_DIVIDENDES,
      FABRIQUER_LES_AVIS_DES_BANQUES, LIRE_LES_AVIS_DES_BANQUES ; attrapée par leur `main`.
    ③ ENTRÉE — Le texte du refus.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — Rien.
      [rend: rien]
    ⑥ TRAITEMENT — —
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Même distinction que FABRIQUER_LE_COURS_PROPRE_DE_YAHOO (superviseur R-759 du 22-10-2026).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — —
    ⑪ TERMINAISON — —
      [sort: non]
    """


def verifier_au_carnet(racine, chemin, sortes):
    """Rend les octets d'un fichier source, après avoir vérifié son inscription au carnet de provenance.

    ① RÔLE — Une seule propriété pour toute source lue : « exactement une ligne au carnet, à son empreinte ».
    ② CONTEXTE D'APPEL — FABRIQUER_LA_TABLE_DES_DIVIDENDES, FABRIQUER_LES_AVIS_DES_BANQUES, LIRE_LES_AVIS_DES_BANQUES.
    ③ ENTRÉE — `racine` : la racine du dépôt · `chemin` : le fichier, relatif à la racine · `sortes` : les valeurs de
      `produit_par` admises (exemple : (ECRIT_A_LA_MAIN,)), ou None pour toute sorte.
    ④ CONDITIONS D'ENTRÉE — Le carnet existe.
    ⑤ SORTIE — UNE valeur : les octets du fichier.
      [rend: 1]
    ⑥ TRAITEMENT — Lire le fichier ; chercher au carnet les lignes de ce chemin ; il en faut une ; sa sorte doit être
      admise ; son empreinte doit être celle du fichier.
    ⑦ UNITÉ — Des octets.
    ⑧ POURQUOI — Superviseur R-759 du 05-11-2026 : « lire le fichier figé, avec son empreinte ». Même propriété que
      `FABRIQUER_LE_COURS_PROPRE_DE_YAHOO.lire_les_sources`, étendue aux autres sources (une source changée sans le carnet est refusée).
    ⑨ CE QUI CLOCHE — L'empreinte dit qu'on lit le fichier inscrit, pas que son contenu est juste.
    ⑩ EFFET — —
    ⑪ TERMINAISON — Rend la main ; lève Refus, ou OSError si le fichier manque.
      [sort: non]
    """
    p = os.path.join(racine, chemin)
    if not os.path.isfile(p):
        raise OSError(f"source absente : {chemin}")
    octets = open(p, "rb").read()
    with open(os.path.join(racine, CARNET), encoding="utf-8", newline="") as f:
        lignes = [r for r in csv.DictReader(f) if r["fichier"] == chemin.replace(os.sep, "/")]
    if len(lignes) != 1:
        raise Refus(f"{chemin} : inscrit {len(lignes)} fois au carnet, au lieu d'une")
    if sortes is not None and lignes[0]["produit_par"] not in sortes:
        raise Refus(f"{chemin} : inscrit au carnet comme « {lignes[0]['produit_par']} », pas comme {sortes}")
    if hashlib.sha256(octets).hexdigest() != lignes[0]["sha256"]:
        raise Refus(f"{chemin} : empreinte différente de celle du carnet")
    return octets
