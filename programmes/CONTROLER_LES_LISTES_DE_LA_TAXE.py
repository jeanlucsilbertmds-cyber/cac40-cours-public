#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONTROLER_LES_LISTES_DE_LA_TAXE — Jeu 03-12-2026 (Paris). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. La loi (R-505 v2, étape 5, conditions de calcul) dit : « les listes de valeurs taxées de 2012 à 2023
doivent y être versées avant tout jugement sur ces années (n°92, n°78) ». Ce programme vérifie cette phrase par une
PROPRIÉTÉ, sans liste de sociétés écrite ici : chaque société présente dans le CAC 40 un jour où la taxe sur les
transactions financières s'applique doit avoir, cette année-là, UNE ligne dans donnees/VALEURS_TTF.csv — sinon l'achat
de cette société ce jour-là ne se chiffre pas, et le juge s'arrête en plein calcul (`MODULE_POSITIONS.valeur_taxee`).
Il rend la liste des trous, année par année, pour que Cowork aille lire les listes du BOFiP à l'octet.

① RÔLE — Dire, pour chaque année d'une période, quelles sociétés de la composition historique du CAC 40 n'ont pas de
  ligne de taxe dont l'achat se chiffre.
② CONTEXTE D'APPEL — À la main (« python3 -I programmes/CONTROLER_LES_LISTES_DE_LA_TAXE.py <racine> [--debut=AAAA-MM-JJ]
  [--fin=AAAA-MM-JJ] ») ; l'épreuve tests/EPREUVES_DU_LOT_D_Jeu_03-12-2026.py (cas D3) appelle `trous_des_listes`.
  Aucune tâche du soir (à décider : voir ⑨ ③).
③ ENTRÉE — La racine du dépôt ; « --debut » (défaut : le premier jour où une ligne de taxe du barème des verdicts
  s'applique, lu dans donnees/BAREME_FRAIS.csv — 2012-08-01 au 03-12-2026) ; « --fin » (défaut : la dernière date où
  l'indice est publié, `CALENDRIER_DE_LA_BOURSE.lire_les_seances` — 2026-10-02 au 03-12-2026 : les séances d'après ne
  sont que prévues).
④ CONDITIONS D'ENTRÉE — La racine porte programmes/JUGE_DES_STRATEGIES.py, programmes/MODULE_POSITIONS.py,
  programmes/CONTRATS_DES_FICHIERS.py, programmes/LIRE_LES_COURS.py, les tables de la composition (identités, passages)
  et le calendrier des séances, donnees/BAREME_FRAIS.csv et donnees/VALEURS_TTF.csv.
⑤ SORTIE — Le code de sortie : 0 contrôle fait, aucun trou · 1 contrôle fait, au moins un trou · 2 le contrôle n'a pas
  pu tourner (R-734 : un contrôle qui n'a pas pu tourner rend un code non nul). Une ligne par trou affichée.
  [rend: 1]
⑥ TRAITEMENT — ① lire les bornes · ② `JUGE_DES_STRATEGIES.presence_des_societes` (la seule écriture de « qui était
  dans l'indice, et quels jours », R-708) · ③ pour chaque société et chaque année, prendre son DERNIER jour de présence
  de l'année dans la période · ④ demander à `CONTRATS_DES_FICHIERS.frais_non_chiffrables` (la seule boucle « l'achat se
  chiffre-t-il ? », R-708) si l'achat de 100 000 € ce jour-là, sous le barème des verdicts, se chiffre par l'un de ses
  mnémoniques ou son nom · ⑤ rendre les trous.
⑦ UNITÉ — Des années ; des séances du calendrier.
⑧ POURQUOI — Plan des 57 critères (03-12-2026), ligne E5-TTF-LISTES : « Il faut un contrôle par programme : chaque
  valeur de la COMPOSITION DU JOUR, chaque année, a une ligne TTF ». A-1172 (02-12-2026) a relevé des trous à la main
  (Teleperformance en 2024 et 2025, Alstom, Vivendi, Edenred) ; un relevé à la main ne se refait pas. Le dernier jour de
  présence de l'année, parce que c'est celui où la taxe s'applique le plus sûrement (une année qui commence avant le
  début de la taxe, 2012, la porte en août) ; un seul jour par année, parce que la liste est annuelle.
⑨ CE QUI CLOCHE — Consigné, non corrigé (R-752) : ① un seul jour par société et par année : une ligne dont
  `taxee_jusqu_au` serait illisible sur un autre jour n'est pas vue ici (`valeur_taxee` la refuse au jeu) ; ② une
  société dont aucun mnémonique ni nom ne rapproche une ligne pourtant présente est comptée comme trou (faux positif
  possible, jamais un faux négatif) ; ③ aucune tâche ne le lance : la décision de le mettre au circuit du soir ou à la
  porte appartient à Jean-Luc ; ④ la composition elle-même (PASSAGES) n'est pas vérifiée ici (A-583).
⑩ EFFET — Lit les fichiers nommés ; n'écrit rien ; aucun réseau.
⑪ TERMINAISON — Sort par sys.exit. Un de mes appels peut-il ne pas revenir ? Non : tout est borné par le nombre de
  sociétés et d'années.
  [sort: oui]
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True


def charger(racine, nom):
    """Charge un programme de `racine`/programmes comme un module.

    ① RÔLE — Atteindre les fonctions du dépôt contrôlé, jamais une copie (R-708).
    ② CONTEXTE D'APPEL — `trous_des_listes`.
    ③ ENTRÉE — `racine`, `nom` (nom de fichier sans « .py »).
    ④ CONDITIONS D'ENTRÉE — le fichier existe.
    ⑤ SORTIE — UNE valeur : le module.
    [rend: 1]
    ⑥ TRAITEMENT — importlib, le dossier des programmes en tête du chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — l'épreuve passe une COPIE sabotée ; il faut charger celle-là.
    ⑨ CE QUI CLOCHE — le chemin d'import reste modifié.
    ⑩ EFFET — exécute le haut du fichier.
    ⑪ TERMINAISON — Lève ce que lève l'import.
    [sort: non]
    """
    d = os.path.join(racine, "programmes")
    if d not in sys.path:
        sys.path.insert(0, d)
    sp = importlib.util.spec_from_file_location("%s_%x" % (nom, abs(hash(racine))), os.path.join(d, nom + ".py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def debut_de_la_taxe(mod_pos):
    """Rend le premier jour où une ligne de taxe du barème des verdicts s'applique aux actions.

    ① RÔLE — Lire la borne basse par défaut, jamais l'écrire ici (R-708).
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `mod_pos` : le module des positions chargé.
    ④ CONDITIONS D'ENTRÉE — le barème a au moins une ligne de taxe datée pour « action » sous `BAREME_DES_VERDICTS`.
    ⑤ SORTIE — UNE valeur : AAAA-MM-JJ.
    [rend: 1]
    ⑥ TRAITEMENT — le plus petit `debut` des lignes `nature` « ttf », instrument « action », barème des verdicts.
    ⑦ UNITÉ — une date.
    ⑧ POURQUOI — une date recopiée diverge (R-708).
    ⑨ CE QUI CLOCHE — lit une fonction privée du module (`_lire_un_tableau`), comme l'épreuve des dates du barème.
    ⑩ EFFET — lit le barème.
    ⑪ TERMINAISON — Rend la main ; lève ValueError s'il n'y a aucune ligne.
    [sort: non]
    """
    lignes = [l for l in mod_pos._lire_un_tableau("BAREME_FRAIS.csv", "BAREME_FRAIS")
              if l["nature"] == "ttf" and l["instrument"] == "action" and l["nom_bareme"] == mod_pos.BAREME_DES_VERDICTS
              and l["debut"]]
    if not lignes:
        raise ValueError("aucune ligne de taxe datée pour les actions sous le barème %s" % mod_pos.BAREME_DES_VERDICTS)
    return min(l["debut"] for l in lignes)


def trous_des_listes(racine, debut, fin):
    """Rend les trous des listes de la taxe : [(société, mnémoniques, [années])], dans l'ordre des sociétés.

    ① RÔLE — Le cœur du contrôle (fiche en tête).
    ② CONTEXTE D'APPEL — `main` ; l'épreuve du lot D (D3).
    ③ ENTRÉE — `racine` : le dépôt (ou une copie) · `debut`, `fin` : AAAA-MM-JJ, bornes comprises.
    ④ CONDITIONS D'ENTRÉE — voir la fiche en tête.
    ⑤ SORTIE — UNE valeur : la liste des (nom de la société, ses mnémoniques triés, années AAAA sans ligne qui se
      chiffre), vide si aucun trou.
    [rend: 1]
    ⑥ TRAITEMENT — fiche en tête, ② à ⑤.
    ⑦ UNITÉ — années.
    ⑧ POURQUOI — fiche en tête.
    ⑨ CE QUI CLOCHE — fiche en tête.
    ⑩ EFFET — lit des fichiers.
    ⑪ TERMINAISON — Rend la main, ou lève ContratImpossible (frais illisibles : le contrôle n'a pas tourné), OSError
      ou ValueError (lecture de la composition). Aucun de mes appels ne peut ne pas revenir.
    [sort: non]
    """
    J = charger(racine, "JUGE_DES_STRATEGIES")
    P = charger(racine, "MODULE_POSITIONS")
    C = charger(racine, "CONTRATS_DES_FICHIERS")
    presence = J.presence_des_societes(racine, debut, fin)
    a_chiffrer, mnemos = [], {}
    for cle in sorted(presence, key=lambda k: str(presence[k]["societe"])):
        s = presence[cle]
        par_annee = {}
        for d in s["jours"]:
            if d > par_annee.get(d[:4], ""):
                par_annee[d[:4]] = d
        if not par_annee:
            continue
        nom = "%s [%s]" % (s["societe"], cle)
        alternatives = sorted(s["mnemoniques"]) + [s["societe"]]
        mnemos[nom] = sorted(s["mnemoniques"])
        a_chiffrer.append((nom, alternatives, sorted(par_annee.values())))
    trous = C.frais_non_chiffrables(P, P.BAREME_DES_VERDICTS, a_chiffrer)
    return [(nom, mnemos[nom], annees) for nom, annees in trous]


def main():
    """Lance le contrôle et sort par son code.

    ① RÔLE — fiche en tête.
    ② CONTEXTE D'APPEL — ligne de commande.
    ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : le code (0, 1, 2), par sys.exit.
    [rend: rien]
    ⑥ TRAITEMENT — bornes, `trous_des_listes`, affichage.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — fiche en tête.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — affiche.
    ⑪ TERMINAISON — sys.exit.
    [sort: oui]
    """
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    racine = os.path.abspath(args[0]) if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
    try:
        P = charger(racine, "MODULE_POSITIONS")
        debut = opt.get("debut") or debut_de_la_taxe(P)
        cal = charger(racine, "CALENDRIER_DE_LA_BOURSE")
        _fin = cal.lire_les_seances(racine)["fin"]   # la dernière date où l'indice est publié (constatée)
        fin = opt.get("fin") or (_fin.isoformat() if hasattr(_fin, "isoformat") else str(_fin))
        trous = trous_des_listes(racine, debut, fin)
    except Exception as e:   # noqa: BLE001 — R-734 : un contrôle qui n'a pas pu tourner rend 2, avec la cause
        print("ARRÊT : le contrôle des listes de la taxe n'a pas pu tourner : %s: %s" % (type(e).__name__, e))
        sys.exit(2)
    print("LISTES DE LA TAXE (donnees/VALEURS_TTF.csv) — composition du CAC 40 du %s au %s" % (debut, fin))
    for nom, m, annees in trous:
        print("  TROU %s (mnémoniques : %s) : aucune ligne qui se chiffre en %s" % (nom, ", ".join(m) or "aucun",
                                                                                 ", ".join(annees)))
    print("VERDICT : %s" % ("aucun trou" if not trous else "%d société(s) avec au moins un trou — listes BOFiP à "
                                                            "relever par Cowork" % len(trous)))
    sys.exit(1 if trous else 0)


if __name__ == "__main__":
    main()
