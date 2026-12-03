#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VERSER_LES_FRAGMENTS_DE_LA_GRILLE — verse dans la grille R-505 v2 les fragments écrits par les lots, sans main.
Écrit le Jeu 03-12-2026 (Paris), réunion M1 (A-1230). Simulation uniquement : aucun ordre réel, jamais.

LE SENS EN TÊTE. Les lots du plan R505 (D, T, A, J…) ne touchent pas la grille donnees/GRILLE_R505_V2.csv sur leur
branche : chacun écrit un FRAGMENT hors du dépôt (/home/claude/PLAN_R505/preuves/GRILLE_<lot>.csv) qui dit, pour ses
lignes, l'état, la fonction, l'épreuve et le constat. La réunion les verse. Ce programme fait ce versement, pour qu'il
soit refait à l'identique (R-754 : ce qu'un programme peut faire, un programme le fait) et qu'un désaccord entre deux
lots ARRÊTE tout au lieu d'être tranché en silence par l'ordre de versement.

① RÔLE — Lire la grille et les fragments ; pour chaque ligne d'un fragment, remplacer dans la grille les cases que le
  fragment remplit ; recaler l'empreinte des lignes portée par le constat de LOI-EMPREINTE ; écrire la grille.
② CONTEXTE D'APPEL — À la main, par le Chat, à la réunion des lots :
  `python3 -B programmes/VERSER_LES_FRAGMENTS_DE_LA_GRILLE.py --racine R F1.csv F2.csv …` (`--essai` : rien n'est
  écrit, le bilan seul).
③ ENTRÉE — la racine du dépôt ; les chemins des fragments (csv « ; », colonne `identifiant` obligatoire ; les autres
  colonnes qui sont aussi des colonnes de la grille sont versées ; `etat` peut manquer, voir ⑥).
④ CONDITIONS D'ENTRÉE — La grille se lit et porte l'en-tête du contrat (CONTRATS.GRILLE_R505_V2). Sinon code 3.
⑤ SORTIE — La grille réécrite (même en-tête, même ordre des lignes) et UN code : 0 = versé ; 2 = arrêté (une même
  case diffère entre deux fragments, un identifiant inconnu de la grille, un état illisible) — rien n'est écrit ;
  3 = le programme n'a pas pu tourner.
⑥ TRAITEMENT — ① lire chaque fragment ; ② pour chaque (identifiant, colonne) remplie par deux fragments avec deux
  valeurs différentes : ARRÊT ; ③ l'état d'un fragment sans colonne `etat` se lit dans son constat : la PREMIÈRE
  mention en capitales de « NON BRANCHÉ(E) » ou de « BRANCHÉ(E) » (« PROPOSÉ BRANCHÉ » compris) ; aucune → ARRÊT ;
  ④ une case VIDE d'un fragment ne remplace rien (« rien touché ») ; ⑤ l'empreinte « lignes=<64 hex> » du constat de
  la ligne CONTRATS…LIGNE_D_EMPREINTE est recalculée par `CONTROLER_LA_GRILLE.empreintes` et `cle_d_empreinte` (le
  calcul du contrôleur, R-708), puis affichée ; ⑥ écrire.
⑦ UNITÉ — Des lignes et des cases de la grille.
⑧ POURQUOI — Une copie à la main d'environ trente cases longues se trompe sans bruit ; et deux lots qui disent deux
  choses d'une même ligne posent une question à Jean-Luc, pas un choix à l'ordre du versement.
⑨ CE QUI CLOCHE — (1) L'état lu dans le constat est une lecture de MOTS : un constat qui commencerait par « la ligne
  n'est pas NON BRANCHÉE » serait mal lu ; le bilan affiche chaque état lu, pour la relecture de Cowork. (2) Le
  recalage de l'empreinte des lignes est le geste que la faute du contrôle demande (attaque N1 du superviseur R-759) :
  il atteste un versement, pas une relecture. (3) Les colonnes d'un fragment qui ne sont pas dans la grille (sabotage,
  sortie_du_prouveur) sont ignorées et nommées au bilan.
⑩ EFFET — Écrit donnees/GRILLE_R505_V2.csv (sauf --essai, sauf arrêt).
⑪ TERMINAISON — Sort du programme. Un de mes appels peut-il ne pas revenir ? Non : lectures de fichiers seulement.
"""
import csv
import importlib.util
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
MOTIF_ETAT = re.compile(r"NON BRANCHÉE?|BRANCHÉE?")


def _charger(nom):
    """Charge un programme voisin. ① RÔLE — lire le contrat et le contrôleur. ② CONTEXTE D'APPEL — `verser`.
    ③ ENTRÉE — le nom du programme. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le module. [rend: 1]
    ⑥ TRAITEMENT — importlib. ⑦ UNITÉ — —. ⑧ POURQUOI — R-708 : les colonnes et l'empreinte vivent là.
    ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le module chargé. ⑪ TERMINAISON — rend la main. [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def etat_lu_dans_le_constat(constat):
    """Rend l'état d'une ligne lu dans son constat, ou "" s'il ne se lit pas.
    ① RÔLE — ③ du programme. ② CONTEXTE D'APPEL — `verser`, pour un fragment sans colonne `etat`.
    ③ ENTRÉE — le constat (texte). ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : « BRANCHÉ »,
    « DÉCIDÉ_NON_BRANCHÉ » ou "". [rend: 1] ⑥ TRAITEMENT — la première mention en capitales. ⑦ UNITÉ — —.
    ⑧ POURQUOI — les fragments des lots A et J n'ont pas de colonne `etat` ; leur constat l'écrit en tête.
    ⑨ CE QUI CLOCHE — ⑨ (1) du programme. ⑩ EFFET — —. ⑪ TERMINAISON — rend la main. [sort: non]"""
    m = MOTIF_ETAT.search(constat or "")
    if not m:
        return ""
    return "DÉCIDÉ_NON_BRANCHÉ" if m.group(0).startswith("NON") else "BRANCHÉ"


def verser(racine, fragments, ecrire=True, dire=print):
    """Verse les fragments ; rend le code de sortie.
    ① RÔLE — ① du programme. ② CONTEXTE D'APPEL — `main`. ③ ENTRÉE — la racine, la liste des fragments, `ecrire`,
    `dire`. ④ CONDITIONS D'ENTRÉE — ④ du programme. ⑤ SORTIE — UNE valeur : 0 ou 2. [rend: 1]
    ⑥ TRAITEMENT — ⑥ du programme. ⑦ UNITÉ — —. ⑧ POURQUOI — ⑧ du programme. ⑨ CE QUI CLOCHE — ⑨ du programme.
    ⑩ EFFET — écrit la grille (si `ecrire` et rien d'arrêté). ⑪ TERMINAISON — rend la main ; lève si la grille ne
    se lit pas. [sort: non]"""
    C, G = _charger("CONTRATS_DES_FICHIERS"), _charger("CONTROLER_LA_GRILLE")
    chemin = os.path.join(racine, C.GRILLE_R505)
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        col = list(lecteur.fieldnames or [])
        lignes = list(lecteur)
    if col != list(C.GRILLE_R505_V2):
        raise ValueError("en-tête de la grille hors du contrat")
    par_id = {l["identifiant"]: l for l in lignes}
    voulu, source, arrets, ignorees = {}, {}, [], set()
    for frag in fragments:
        nom = os.path.basename(frag)
        with open(frag, encoding="utf-8", newline="") as f:
            lec = csv.DictReader(f, delimiter=";")
            cols = list(lec.fieldnames or [])
            rangs = list(lec)
        ignorees |= {"%s:%s" % (nom, c) for c in cols if c not in col}
        for r in rangs:
            ident = r.get("identifiant", "")
            if ident not in par_id:
                arrets.append("%s : identifiant %r inconnu de la grille" % (nom, ident))
                continue
            cases = {c: r[c] for c in cols if c in col and c != "identifiant" and (r.get(c) or "").strip()}
            if "etat" not in cols:
                e = etat_lu_dans_le_constat(r.get("constat"))
                if not e:
                    arrets.append("%s : %s — état illisible dans le constat" % (nom, ident))
                    continue
                cases["etat"] = e
            if cases.get("etat") and cases["etat"] not in C.ETATS_DE_LA_GRILLE:
                arrets.append("%s : %s — état %r hors du contrat" % (nom, ident, cases["etat"]))
                continue
            for c, v in cases.items():
                cle = (ident, c)
                if cle in voulu and voulu[cle] != v:
                    arrets.append("%s : %s — la case %s diffère de %s" % (nom, ident, c, source[cle]))
                voulu[cle], source[cle] = v, nom
    if arrets:
        for a in arrets:
            dire("ARRÊT : " + a)
        return 2
    changees = {}
    for (ident, c), v in voulu.items():
        if par_id[ident][c] != v:
            changees.setdefault(ident, []).append(c)
            par_id[ident][c] = v
    for ident in sorted(changees):
        dire("VERSÉ %-26s %-20s cases : %s (%s)" % (ident, par_id[ident]["etat"], ", ".join(sorted(changees[ident])),
                                                    source[(ident, sorted(changees[ident])[0])]))
    for x in sorted(ignorees):
        dire("COLONNE IGNORÉE (absente de la grille) : " + x)
    e = G.empreintes("", [l["identifiant"] for l in lignes], {l["identifiant"]: G.cle_d_empreinte(l) for l in lignes})[1]
    le = par_id.get(G.LIGNE_D_EMPREINTE)
    if le is not None and re.search(r"lignes=[0-9a-f]{64}", le["constat"]):
        avant = re.search(r"lignes=([0-9a-f]{64})", le["constat"]).group(1)
        le["constat"] = re.sub(r"lignes=[0-9a-f]{64}", "lignes=" + e, le["constat"])
        dire("EMPREINTE DES LIGNES (%s) : %s → %s" % (G.LIGNE_D_EMPREINTE, avant[:12], e[:12]))
    dire("BILAN : %d ligne(s) changée(s) ; %d BRANCHÉE(S) dans la grille" % (
        len(changees), sum(l["etat"] == "BRANCHÉ" for l in lignes)))
    if ecrire:
        with open(chemin, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=col, delimiter=";", lineterminator="\n")
            w.writeheader()
            w.writerows(lignes)
    return 0


def main():
    """La ligne de commande. ① RÔLE — ② du programme. ② CONTEXTE D'APPEL — la ligne de commande. ③ ENTRÉE — argv.
    ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — le code (⑤ du programme). [rend: rien] ⑥ TRAITEMENT — options, `verser`.
    ⑦ UNITÉ — —. ⑧ POURQUOI — R-734. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — celui de `verser`. ⑪ TERMINAISON — sort.
    [sort: oui]"""
    a, racine, essai, frags = sys.argv[1:], os.path.dirname(ICI), False, []
    while a:
        x = a.pop(0)
        if x == "--racine" and a:
            racine = a.pop(0)
        elif x == "--essai":
            essai = True
        else:
            frags.append(x)
    if not frags:
        print("usage : [--racine R] [--essai] FRAGMENT.csv …")
        sys.exit(3)
    try:
        code = verser(os.path.abspath(racine), frags, ecrire=not essai)
    except Exception as ex:
        print("VERSER_LES_FRAGMENTS_DE_LA_GRILLE : N'A PAS PU TOURNER (%s) : %s" % (type(ex).__name__, ex))
        sys.exit(3)
    sys.exit(code)


if __name__ == "__main__":
    main()
