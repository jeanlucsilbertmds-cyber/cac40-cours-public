#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TRANSFÉRER LES CAUSES DÉCIDÉES DES SÉANCES SANS COURS DANS LA TABLE UNIQUE QUE LISENT LE LECTEUR ET LA GARDE M.

Simulation uniquement, jamais d'ordre réel.

① RÔLE — Recopier, par programme et jamais à la main (R-728), les causes « source perdue » et « suspension » de
  donnees/CAUSES_DES_SEANCES_SANS_COURS.csv (table par NOM de valeur et par PÉRIODE, règle n°48 du 31-10-2026) dans
  donnees/NATURE_DES_TROUS.csv (table par MNÉMONIQUE et par SÉANCE, R-111 ⑤), la seule que lise le lecteur unique
  (`LIRE_LES_COURS.lire_les_natures`) et, par lui, la garde M du juge.
② CONTEXTE D'APPEL — À la main : `python3 -I programmes/TRANSFERER_LES_CAUSES_DES_TROUS.py <racine> [--ecrire]`. Sans
  --ecrire : imprime ce qui serait écrit et les écarts. Une fois, le 10-12-2026 (A-1386 ②) ; relancé, il redonne le
  même fichier (aucune ligne en double : la table refuse un couple écrit deux fois).
③ ENTRÉE — La racine d'un dépôt ; `--ecrire`.
④ CONDITIONS D'ENTRÉE — Les deux tables existent avec leur en-tête du contrat ; chaque NOM de la table des causes
  se traduit en un mnémonique par `LIRE_LES_COURS.table_des_ecritures` (la traduction du lecteur, R-708) ; chaque
  séance d'une période est une séance du calendrier (`CALENDRIER_DE_LA_BOURSE`). Sinon : code 2, rien n'est écrit.
⑤ SORTIE — Code 0 (écrit ou à écrire sans écart), 1 (la table des natures porte déjà une ligne différente pour un même
  couple), 2 (entrée illisible, nom intraduisible, séance hors calendrier — R-734). Avec --ecrire : réécrit
  donnees/NATURE_DES_TROUS.csv, lignes existantes gardées, nouvelles lignes ajoutées, triées par mnémonique et date.
⑥ TRAITEMENT — ① lire les causes ; garder « source perdue » → DONNEE_PERDUE et « suspension » → SUSPENSION (la
  correspondance des deux listes, CORRESPONDANCE ci-dessous) · ② traduire le nom en mnémonique · ③ développer la
  période en séances du calendrier · ④ preuve = la preuve ET les sources cherchées de la ligne d'origine, avec son
  numéro de ligne ; `decide_par`, `le` = DECIDE_PAR, LE · ⑤ confronter aux lignes déjà écrites · ⑥ écrire.
⑦ UNITÉ — Des séances × valeurs.
⑧ POURQUOI — A-1386 ② (décision de Jean-Luc du 10-12-2026 à 23h17, « 1 » à « … et je fais lire votre table des
  trous par le juge ? ») : une seule table des causes, par société et par séance, lue par le lecteur des cours ET par
  la garde M. L'enquête du 10-12-2026 (§ 1.1 et § 4) l'a mesuré : la table des causes de la règle n°48 n'était lue que
  par `CONTROLER_LES_CAUSES_DES_TROUS.py`, que rien ne lance, et la table que le lecteur lit vraiment,
  NATURE_DES_TROUS.csv, était VIDE ; 32 séances classées étaient donc comptées comme « trou » par la garde. Deux tables
  qui ne se parlent pas divergent toujours (R-708).
⑨ CE QUI CLOCHE — Les trois autres causes de la règle n°48 (« pas encore cotée », « plus cotée », « hors indice ») ne
  se transfèrent pas : la liste fermée du contrat NATURES_DES_TROUS (R-111 ⑤) ne les a pas, et ce ne sont pas des
  trous pour le lecteur (avant la première barre, après la dernière) ni pour la garde (hors de la présence dans
  l'indice). CAUSES_DES_SEANCES_SANS_COURS.csv reste donc en place, et les deux tables portent les mêmes 29 + 1 lignes
  sous deux formes tant que Jean-Luc n'a pas dit s'il faut l'archiver (QUESTION au BACKLOG) : c'est un défaut R-708
  déclaré, pas une intention. `decide_par` dit que le transfert est du Chat et la décision des causes de la règle
  n°48 ; aucune ligne n'a été tranchée une à une par Jean-Luc.
⑩ EFFET — Lit trois fichiers ; avec --ecrire, réécrit donnees/NATURE_DES_TROUS.csv.
⑪ TERMINAISON — Rend la main ; aucun de mes appels ne peut ne pas revenir.
"""
import csv
import os
import sys

CAUSES = os.path.join("donnees", "CAUSES_DES_SEANCES_SANS_COURS.csv")
NATURES = os.path.join("donnees", "NATURE_DES_TROUS.csv")
CORRESPONDANCE = {"source perdue": "DONNEE_PERDUE", "suspension": "SUSPENSION"}
DECIDE_PAR = ("Chat, transfert par programme de donnees/CAUSES_DES_SEANCES_SANS_COURS.csv (règle n°48 : Jean-Luc, "
              "31-10-2026 21h08, « 1 » ; A-1386 ② : Jean-Luc, 10-12-2026 23h17, « 1 ») — ligne non tranchée une à une")
LE = "2026-12-10"


def lignes_a_ecrire(racine):
    """Rend les lignes de la table des natures qui viennent de la table des causes.

    ① RÔLE — Le transfert, sans écrire.
    ② CONTEXTE D'APPEL — `main` ; l'épreuve tests/EPREUVES_DU_TRANSFERT_DES_CAUSES_Ven_11-12-2026.py.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Celles du programme (④ en tête du fichier).
    ⑤ SORTIE — DEUX valeurs : la liste des lignes (dict du contrat NATURE_DES_TROUS) ; la liste des erreurs (textes).
      [rend: 2]
    ⑥ TRAITEMENT — Les étapes ① à ④ du ⑥ du programme.
    ⑦ UNITÉ — Des séances.
    ⑧ POURQUOI — Séparer la lecture de l'écriture : l'épreuve et `main` confrontent le même rendu (R-708).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit trois fichiers (causes, référentiel, calendrier).
    ⑪ TERMINAISON — Rend la main ou lève (module introuvable). Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CALENDRIER_DE_LA_BOURSE as CAL
    import COMMUN
    import LIRE_LES_COURS as L
    table, _ = L.table_des_ecritures(racine)
    sc = CAL.lire_les_seances(racine)
    out, erreurs = [], []
    with open(os.path.join(racine, CAUSES), encoding="utf-8") as f:
        for n, r in enumerate(csv.DictReader(f), start=2):
            nature = CORRESPONDANCE.get(r["cause"])
            if nature is None:
                continue
            m = table.get(COMMUN.norm_valeur(r["valeur"]))
            if m is None:
                erreurs.append("ligne %d : nom « %s » sans mnémonique au référentiel" % (n, r["valeur"]))
                continue
            try:
                jours = [d for d, _ in CAL.seances_entre(CAL._date_stricte(r["debut"]), CAL._date_stricte(r["fin"]), sc)]
            except Exception as e:   # noqa: BLE001 — hors calendrier : une erreur nommée, jamais un silence
                erreurs.append("ligne %d : période %s..%s illisible (%s)" % (n, r["debut"], r["fin"], e))
                continue
            if not jours:
                erreurs.append("ligne %d : période %s..%s sans aucune séance" % (n, r["debut"], r["fin"]))
            for d in jours:
                out.append({"mnemonique": m, "date": d.isoformat(), "nature": nature,
                            "preuve": "%s, ligne %d : %s — sources cherchées : %s" % (
                                CAUSES.replace(os.sep, "/"), n, r["preuve"].strip(),
                                r["sources_cherchees"].strip() or "—"),
                            "decide_par": DECIDE_PAR, "le": LE})
    return out, erreurs


def main(argv):
    """Le programme.

    ① RÔLE — Porter la ligne de commande : transférer, confronter, écrire.
    ② CONTEXTE D'APPEL — Le bloc final ; l'épreuve.
    ③ ENTRÉE — `argv` : le nom du programme, la racine, et « --ecrire » facultatif.
    ④ CONDITIONS D'ENTRÉE — Celles du programme.
    ⑤ SORTIE — UNE valeur : le code de sortie, 0, 1 ou 2 (⑤ du programme).
      [rend: 1]
    ⑥ TRAITEMENT — `lignes_a_ecrire` ; refus sur erreur ; confronter aux lignes écrites ; écrire avec --ecrire.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un programme qui n'a pas pu tourner ne rend jamais 0 (R-734).
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime ; écrit donnees/NATURE_DES_TROUS.csv avec --ecrire.
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    if len(argv) < 2:
        print("usage : TRANSFERER_LES_CAUSES_DES_TROUS.py <racine> [--ecrire]")
        return 2
    racine = argv[1]
    sys.path.insert(0, os.path.join(racine, "programmes"))
    import CONTRATS_DES_FICHIERS as C
    nouvelles, erreurs = lignes_a_ecrire(racine)
    for e in erreurs:
        print("ERREUR", e)
    if erreurs:
        return 2
    with open(os.path.join(racine, NATURES), encoding="utf-8") as f:
        lu = csv.DictReader(f)
        if lu.fieldnames != C.NATURE_DES_TROUS:
            print("ERREUR en-tête de %s : %s" % (NATURES, lu.fieldnames))
            return 2
        existantes = list(lu)
    par_cle = {(x["mnemonique"], x["date"]): x for x in existantes}
    conflits, ajout = [], []
    for x in nouvelles:
        k = (x["mnemonique"], x["date"])
        if k in par_cle:
            if par_cle[k]["nature"] != x["nature"]:
                conflits.append("%s %s : déjà « %s », la table des causes dit « %s »" % (k + (par_cle[k]["nature"],
                                                                                          x["nature"])))
            continue
        par_cle[k] = x
        ajout.append(x)
    print("TRANSFERT : %d séance(s) issues de %s (%s) ; déjà écrites : %d ; à ajouter : %d ; conflits : %d" % (
        len(nouvelles), CAUSES, ", ".join("%s → %s" % kv for kv in CORRESPONDANCE.items()),
        len(nouvelles) - len(ajout), len(ajout), len(conflits)))
    for c in conflits:
        print("CONFLIT", c)
    if conflits:
        return 1
    if "--ecrire" in argv:
        with open(os.path.join(racine, NATURES), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=C.NATURE_DES_TROUS, lineterminator="\n")
            w.writeheader()
            w.writerows(sorted(par_cle.values(), key=lambda x: (x["mnemonique"], x["date"])))
        print("ÉCRIT : %s, %d ligne(s)" % (NATURES, len(par_cle)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
