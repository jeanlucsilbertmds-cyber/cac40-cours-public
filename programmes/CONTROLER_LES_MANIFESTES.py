#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONTRÔLER QUE LE MANIFESTE DE CHAQUE TÉMOIN FIGÉ DIT ENCORE CE QUE LE LECTEUR UNIQUE EN MESURE AUJOURD'HUI.

Simulation uniquement, jamais d'ordre réel.

① RÔLE — Rougir TÔT, avec le remède écrit, dès que la mesure qu'un manifeste porte (`lecture_par_le_lecteur_unique` :
  trous et leur nature, séances sans cours, lignes mises à part, noms inconnus, barres rangées, doublons, lignes
  écartées) n'est plus celle que le lecteur unique des cours rend sur le même témoin. Un témoin figé est un fichier de
  cours qu'on ne réécrit plus (le fichier des 20 ans sur lequel les stratégies sont réglées et jugées) ; son
  manifeste, posé à côté sous `<témoin sans .csv>_MANIFESTE.json`, dit ce que le lecteur en mesurait au gel.
② CONTEXTE D'APPEL — `programmes/CONTROLER_MA_LIVRAISON.py` (le garde-fou que le Chat lance avant tout dépôt, et
  après chaque fusion), qui refuse la livraison si ce contrôle rougit ou ne peut pas tourner ; à la main :
  `python3 -B programmes/CONTROLER_LES_MANIFESTES.py <racine>` ; l'épreuve
  tests/EPREUVES_DES_MANIFESTES_A_JOUR_Ven_11-12-2026.py.
③ ENTRÉE — La racine d'un dépôt.
④ CONDITIONS D'ENTRÉE — programmes/CONTRATS_DES_FICHIERS.py déclare les témoins figés (FICHIERS_DE_COURS_FIGES) ;
  programmes/ASSEMBLER_LES_VINGT_ANS.py est à côté de ce programme. Sinon : code 2 (R-734).
⑤ SORTIE — Un code de sortie : 0 chaque manifeste trouvé est à jour (le nombre de manifestes confrontés est imprimé ;
  aucun manifeste trouvé est dit, et rend 0) · 1 au moins un manifeste PÉRIMÉ (imprimé : le témoin, les champs qui
  diffèrent, un aperçu des écarts, la commande qui le remet à jour) · 2 le contrôle n'a pas pu tourner.
  [rend: rien]
⑥ TRAITEMENT — Pour chaque témoin du contrat dont le manifeste est posé à côté : la mesure refaite par
  `ASSEMBLER_LES_VINGT_ANS.mesurer_les_trous` (LA fonction qui a écrit le manifeste, R-708 : deux implémentations
  d'une même chose divergent toujours), confrontée champ par champ, TOUS les champs, à celle du manifeste.
⑦ UNITÉ — Les unités du lecteur : des séances, des lignes.
⑧ POURQUOI — DÉCISION DE JEAN-LUC DU VEN 11-12-2026 À 10H38 (BACKLOG A-1390, règle R-118), « 1 + regle ». CE QUI
  S'EST PASSÉ : le témoin des 20 ans en vigueur
  (temoins/TEMOIN_VINGT_ANS_2000_2026_COUPURE_2026-11-11_FIGE_Jeu_10-12-2026_17h47.csv) a été figé le 10-12-2026 à
  17h47, AVANT que la table des causes des séances sans cours (donnees/NATURE_DES_TROUS.csv) ne soit remplie le même
  soir à 23h17 (A-1386 ② : une seule table des causes, lue par le lecteur et la garde M du juge). Son manifeste
  disait 32 séances « NON DÉCIDÉE » ; le lecteur leur donnait désormais une nature (DONNEE_PERDUE, SUSPENSION), total
  inchangé, 4 507 séances. Rien n'a rougi avant les épreuves longues de GitHub (passage 48695727904, épreuve VingtAns,
  P5 : « champs du manifeste différents du lecteur : ['trous'] »), plusieurs heures et une fusion plus tard. Jean-Luc
  a choisi de remettre le manifeste à jour par le programme officiel (`ASSEMBLER_LES_VINGT_ANS.py --remesurer`) et
  d'ajouter une règle, sur la recommandation du coordinateur : « dès que la table des natures change, une épreuve
  exige le refigeage immédiat, pour que le cas de cette nuit ne revienne plus en silence ». Ce qu'un programme peut
  faire, un programme le fait (R-754) : ce contrôle-ci.
  UNE PROPRIÉTÉ, PAS UNE LISTE : il ne nomme aucune table. Toute entrée du lecteur qui change sa mesure — la table des
  natures, le référentiel, les identités, les passages dans l'indice, le calendrier, le lecteur lui-même — fait
  rougir ; renommer un fichier ne change pas son avis.
  POUR LE REMETTRE EN CAUSE, L'OPTIMISER, LE SIMPLIFIER (consigne générale de Jean-Luc du 10-12-2026 à 19h17) :
  l'épreuve P5 de tests/EPREUVES_DU_FICHIER_DES_VINGT_ANS_Jeu_12-11-2026.py fait la même confrontation sur sept
  champs, mais seulement dans les épreuves longues ; si elle venait à appeler ce contrôle, il n'y aurait plus qu'une
  écriture de la comparaison. La mesure prend environ 3 s par témoin (2,3 s mesurées le 11-12-2026).
⑨ CE QUI CLOCHE — Un manifeste rangé ailleurs qu'à côté de son témoin (les manifestes archivés sous un autre nom)
  n'est pas confronté : il n'est plus la référence de rien. TROU CONNU (superviseur R-759 du 11-12-2026) : un manifeste
  RETIRÉ ou RENOMMÉ fait sortir son témoin du contrôle, qui rend « aucun manifeste posé à côté … », code 0 ; exiger un
  manifeste pour chaque témoin écrit par ASSEMBLER demanderait de savoir quels témoins il a écrits, ce que le contrat ne
  dit pas aujourd'hui. Une TROISIÈME voie (PD-5 du relu préparatoire 2 de Cowork) : un témoin RETIRÉ du contrat
  (FICHIERS_DE_COURS_FIGES), manifeste laissé en place, sort aussi du contrôle (code 0). PARADE qui existe : le cas M1
  de tests/EPREUVES_DES_MANIFESTES_A_JOUR exige au moins un manifeste confronté ; il rougit sur ces voies tant qu'un
  seul témoin a un manifeste (le cas au 11-12-2026 : un sur les cinq du contrat). À inscrire au BACKLOG. Le contrôle dit QUE la mesure a changé, pas POURQUOI : la
  raison (une décision voulue, ou un défaut) reste à établir par celui qui le lit, avant de remesurer.
⑩ EFFET — Lit des fichiers ; n'écrit rien.
⑪ TERMINAISON — Sort par sys.exit (0, 1 ou 2). Aucun de mes appels ne peut ne pas revenir.
  [sort: oui]
"""
import importlib.util
import json
import os
import sys

REGLE = "R-118 (A-1390, décision de Jean-Luc du 11-12-2026 à 10h38)"


def _charger(racine, nom):
    """Charge un programme de programmes/ de la racine, par son chemin, sous un nom neuf.

    ① RÔLE — Appeler les VRAIES fonctions du dépôt examiné, jamais une copie.
    ② CONTEXTE D'APPEL — `manifestes_perimes`, une fois par passage.
    ③ ENTRÉE — `racine` : la racine · `nom` : le nom du programme, sans « .py ».
    ④ CONDITIONS D'ENTRÉE — Le fichier existe ; son dossier est mis en tête du chemin d'import (le programme chargé
      importe ses voisins).
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — sys.path, importlib.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-708 : la mesure est celle du programme qui écrit le manifeste ; la charger par chemin évite de
      lire le programme d'un autre dépôt importé plus tôt dans le même processus.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le fichier chargé (des définitions).
    ⑪ TERMINAISON — Rend la main, ou lève l'erreur d'import. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    dossier = os.path.join(racine, "programmes")
    if dossier not in sys.path:
        sys.path.insert(0, dossier)
    spec = importlib.util.spec_from_file_location("%s_manifestes_%d" % (nom, id(racine)),
                                                  os.path.join(dossier, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def apercu(lu, ecrit, champ, nombre=3):
    """Rend un aperçu court des écarts d'un champ entre la mesure du jour et celle du manifeste.

    ① RÔLE — Que le message dise QUOI a changé, pas seulement le nom du champ.
    ② CONTEXTE D'APPEL — `manifestes_perimes`, une fois par champ différent.
    ③ ENTRÉE — `lu` : la mesure du jour · `ecrit` : celle du manifeste · `champ` : le nom du champ · `nombre` : le
      nombre d'écarts montrés.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — UNE valeur : un texte.
      [rend: 1]
    ⑥ TRAITEMENT — Pour deux dictionnaires : les clés dont la valeur diffère, « clé manifeste → lecteur » ; sinon les
      deux valeurs, tronquées.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Exemple réel du 11-12-2026 : « trous : AIR {'NON DÉCIDÉE': 1} → {'DONNEE_PERDUE': 1} » dit tout de
      suite que c'est la nature qui a changé, pas le nombre de trous.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Aucun.
    ⑪ TERMINAISON — Rend la main. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    a, b = ecrit.get(champ), lu.get(champ)
    if isinstance(a, dict) and isinstance(b, dict):
        cles = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        return "%s : %d écart(s), dont %s" % (champ, len(cles), " · ".join(
            "%s %s → %s" % (k, a.get(k), b.get(k)) for k in cles[:nombre]))
    return "%s : %s → %s" % (champ, str(a)[:80], str(b)[:80])


def manifestes_perimes(racine):
    """Rend les manifestes périmés d'un dépôt, et le nombre de manifestes confrontés.

    ① RÔLE — Le contrôle de R-118, sans rien imprimer ni écrire.
    ② CONTEXTE D'APPEL — `main` ; `programmes/CONTROLER_MA_LIVRAISON.py` ; l'épreuve
      tests/EPREUVES_DES_MANIFESTES_A_JOUR_Ven_11-12-2026.py.
    ③ ENTRÉE — `racine` : la racine du dépôt.
    ④ CONDITIONS D'ENTRÉE — Celles du programme (④ en tête du fichier).
    ⑤ SORTIE — DEUX valeurs : la liste des défauts (un texte par manifeste périmé ou illisible : le témoin, les champs
      qui diffèrent, l'aperçu, le remède) et le nombre de manifestes confrontés.
      [rend: 2]
    ⑥ TRAITEMENT — ① les témoins de CONTRATS.FICHIERS_DE_COURS_FIGES (le contrat de la racine, chargé neuf) · ② pour
      chacun dont le manifeste est posé à côté : la mesure de `mesurer_les_trous` · ③ chaque champ de l'une ou de
      l'autre qui diffère · ④ un défaut par manifeste, avec la commande qui le remet à jour.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ en tête du fichier : le manifeste du témoin des 20 ans est resté périmé une nuit, sans alerte,
      après A-1386 (32 séances « NON DÉCIDÉE » devenues DONNEE_PERDUE ou SUSPENSION). Un manifeste illisible est un
      défaut, jamais un manifeste sauté (R-734).
    ⑨ CE QUI CLOCHE — Un témoin dont l'empreinte ne correspond plus au contrat : le lecteur ne lève pas, il rend
      « fige_modifie » ; le défaut dit alors « TÉMOIN FIGÉ MODIFIÉ … NE RIEN REMESURER » (PD-4 du relu préparatoire 2 de
      Cowork, 11-12-2026 : l'ancien texte de ce ⑨ disait « lève », et le remède imprimé envoyait vers `--remesurer`,
      qui refuse ce cas). Seul `lecture_par_le_lecteur_unique` est confronté : l'empreinte du manifeste (« sha256 »),
      « lignes » et « trous_des_societes_sorties » ne le sont pas (PD-7 ; `--remesurer` refuse un manifeste dont
      l'empreinte ne colle pas au témoin, le défaut se verrait au remesurage suivant).
    ⑩ EFFET — Lit des fichiers.
    ⑪ TERMINAISON — Rend la main ou lève. Aucun de mes appels ne peut ne pas revenir.
      [sort: non]
    """
    contrats = _charger(racine, "CONTRATS_DES_FICHIERS")
    assembleur = _charger(racine, "ASSEMBLER_LES_VINGT_ANS")
    defauts, confrontes = [], 0
    for chemin in sorted(contrats.FICHIERS_DE_COURS_FIGES):
        f_m = os.path.join(racine, chemin[:-4] + "_MANIFESTE.json")
        if not chemin.endswith(".csv") or not os.path.isfile(f_m):
            continue
        confrontes += 1
        try:
            ecrit = json.load(open(f_m, encoding="utf-8"))["lecture_par_le_lecteur_unique"]
        except (OSError, ValueError, KeyError, TypeError) as e:
            defauts.append("%s : manifeste illisible (%s : %s)" % (f_m, type(e).__name__, e))
            continue
        lu = assembleur.mesurer_les_trous(racine, chemin)
        if lu.get("fige_modifie"):
            # PD-4 (relu préparatoire 2 de Cowork, 11-12-2026) : le TÉMOIN lui-même (ou son empreinte au contrat) a
            # changé ; remesurer serait refusé par ASSEMBLER (« pas un témoin figé intact ») et masquerait la vraie cause
            defauts.append("TÉMOIN FIGÉ MODIFIÉ (%s) — %s : empreinte lue %s, déclarée au contrat différente. CE QU'IL "
                           "FAUT FAIRE : NE RIEN REMESURER ; établir qui a changé le témoin ou son empreinte, et pourquoi"
                           % (REGLE, chemin, str(lu["fige_modifie"])[:16]))
            continue
        champs = sorted(k for k in set(lu) | set(ecrit) if lu.get(k) != ecrit.get(k))
        if champs:
            defauts.append(
                "MANIFESTE PÉRIMÉ (%s) — %s : champs différents du lecteur %s ; %s. CE QU'IL FAUT FAIRE : établir "
                "d'abord POURQUOI la mesure a changé (une décision voulue, ou un défaut) ; si elle est voulue, archiver "
                "l'ancien manifeste dans archives/ sous un nom qui dit pourquoi, puis lancer « python3 -B "
                "programmes/ASSEMBLER_LES_VINGT_ANS.py . --remesurer=%s » et commiter le manifeste dans le MÊME "
                "commit que le changement qui l'a rendu périmé" % (
                    REGLE, chemin, champs, " ; ".join(apercu(lu, ecrit, c) for c in champs[:3]), chemin))
    return defauts, confrontes


def main():
    """Le point d'entrée : imprime le verdict et sort.

    ① RÔLE — La ligne de commande du contrôle.
    ② CONTEXTE D'APPEL — `python3 -B programmes/CONTROLER_LES_MANIFESTES.py <racine>`.
    ③ ENTRÉE — sys.argv.
    ④ CONDITIONS D'ENTRÉE — Exactement un argument, un dossier ; sinon code 2.
    ⑤ SORTIE — Ne rend rien : sort par le code 0, 1 ou 2 (⑤ en tête du fichier).
      [rend: rien]
    ⑥ TRAITEMENT — `manifestes_perimes` ; toute exception → code 2 (R-734 : un contrôle qui n'a pas pu tourner ne
      passe jamais pour vert).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Voir ⑧ en tête du fichier.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Imprime.
    ⑪ TERMINAISON — Sort par sys.exit. Aucun de mes appels ne peut ne pas revenir.
      [sort: oui]
    """
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        print("USAGE : CONTROLER_LES_MANIFESTES.py <racine>")
        sys.exit(2)
    try:
        defauts, n = manifestes_perimes(os.path.abspath(sys.argv[1]))
    except Exception as e:   # noqa: BLE001 — R-734
        print("CONTRÔLE IMPOSSIBLE (R-734) : %s : %s" % (type(e).__name__, e))
        sys.exit(2)
    for d in defauts:
        print(d)
    if defauts:
        print("VERDICT : %d manifeste(s) périmé(s) sur %d" % (len(defauts), n))
        sys.exit(1)
    print("VERDICT : %d manifeste(s) confronté(s), tous à jour" % n if n else
          "VERDICT : aucun manifeste posé à côté d'un témoin du contrat")
    sys.exit(0)


if __name__ == "__main__":
    main()
