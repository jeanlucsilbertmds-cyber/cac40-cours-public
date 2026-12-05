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
  UN ÉTAT NE CHANGE JAMAIS EN SILENCE (réunion 3, 03-12-2026, défaut ⑨ (1) signalé par le lot R3A ; DÉLÉGUÉ — À REVOIR
  PAR JEAN-LUC) : l'état ainsi LU qui diffère de celui de la grille → ARRÊT (« changement d'état NON DÉCLARÉ ») ; seul
  un fragment AVEC la colonne `etat` change un état, et chaque changement est affiché (« ÉTAT CHANGÉ … ») ;
  ④ une case VIDE d'un fragment ne remplace rien (« rien touché ») ; ④bis RIEN NE DISPARAÎT D'UNE LIGNE EN SILENCE
  (N24 du superviseur R-759 de la réunion 3, 03-12-2026 ; R-751 ⑩ ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) : pour TOUTE case
  versée sauf les deux qui ont leur propre règle (CASES_A_REGLE_PROPRE : `constat` s'allonge, `etat` a sa colonne),
  chaque élément (texte entre « , », « · » ou « ; ») présent dans la grille et absent de la case versée est un
  RETRAIT ; il doit être nommé dans la colonne `retraits` du fragment, sinon ARRÊT ; un nom déclaré qui n'est retiré
  de rien ARRÊTE aussi ; chaque retrait déclaré s'affiche (« RETRAIT DÉCLARÉ … ») ; ⑤ l'empreinte « lignes=<64 hex> » du constat de
  la ligne CONTRATS…LIGNE_D_EMPREINTE est recalculée par `CONTROLER_LA_GRILLE.empreintes` et `cle_d_empreinte` (le
  calcul du contrôleur, R-708), puis affichée ; ⑥ écrire. LE CONSTAT NE SE REMPLACE PAS, IL S'ALLONGE (lot R3A,
  03-12-2026, Q-R2-4 de la réunion 2 ; R-751 ⑩ « rien ne se supprime sans accord » ; DÉLÉGUÉ — À REVOIR PAR JEAN-LUC) :
  `constat_garde` met l'ancien en tête, puis « · », puis celui du fragment — comme le faisait le lot P à la main.
  Avant ce lot, le constat était REMPLACÉ : les réunions M1 et 2 ont perdu des constats d'origine (restaurés depuis
  l'histoire git par le lot R3A).
⑦ UNITÉ — Des lignes et des cases de la grille.
⑧ POURQUOI — Une copie à la main d'environ trente cases longues se trompe sans bruit ; et deux lots qui disent deux
  choses d'une même ligne posent une question à Jean-Luc, pas un choix à l'ordre du versement.
⑨ CE QUI CLOCHE — (1) L'état lu dans le constat est une lecture de MOTS : un constat qui commencerait par « la ligne
  n'est pas NON BRANCHÉE » serait mal lu ; depuis la réunion 3 une mauvaise lecture ARRÊTE au lieu de changer l'état
  (incident du lot R3A : un fragment de restauration sans `etat` a passé 11 lignes de BRANCHÉ à non branché). (2) Le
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
# LES CASES QUI ONT LEUR PROPRE RÈGLE DE CHANGEMENT : `constat` ne fait que s'allonger (`constat_garde`) ; `etat` ne
# change que par la colonne etat du fragment, et le dit (« ÉTAT CHANGÉ »). Toute AUTRE case suit la règle des retraits.
CASES_A_REGLE_PROPRE = ("constat", "etat")
# N24 du superviseur de la réunion 3 : la colonne d'un fragment qui DÉCLARE les éléments retirés d'une ligne ; elle n'est
# pas une colonne de la grille (rien n'y est versé). SEPARATEURS : ceux des listes de la grille (« , » des cases
# fonction et epreuve, « · » des décisions, « ; ») — un élément est ce qui se trouve entre deux d'entre eux.
COLONNE_DES_RETRAITS = "retraits"
SEPARATEURS = re.compile(r"\s*[,;·]\s*")


def _charger(nom):
    """Charge un programme voisin.
    ① RÔLE — lire le contrat et le contrôleur.
    ② CONTEXTE D'APPEL — `verser`.
    ③ ENTRÉE — `nom` : le nom du programme.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le module.
    [rend: 1]
    ⑥ TRAITEMENT — importlib.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-708 : les colonnes et l'empreinte vivent là.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — exécute le module chargé.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules[nom] = m
    spec.loader.exec_module(m)
    return m


def etat_lu_dans_le_constat(constat):
    """Rend l'état d'une ligne lu dans son constat, ou "" s'il ne se lit pas.
    ① RÔLE — ③ du programme.
    ② CONTEXTE D'APPEL — `verser`, pour un fragment sans colonne `etat`.
    ③ ENTRÉE — `constat` : le constat (texte).
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : « BRANCHÉ », « DÉCIDÉ_NON_BRANCHÉ » ou "".
    [rend: 1]
    ⑥ TRAITEMENT — la première mention en capitales.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — les fragments des lots A et J n'ont pas de colonne `etat` ; leur constat l'écrit en tête.
    ⑨ CE QUI CLOCHE — ⑨ (1) du programme.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    m = MOTIF_ETAT.search(constat or "")
    if not m:
        return ""
    return "DÉCIDÉ_NON_BRANCHÉ" if m.group(0).startswith("NON") else "BRANCHÉ"


def elements(case):
    """Rend l'ensemble des éléments d'une case de la grille.
    ① RÔLE — N24 du superviseur de la réunion 3 : voir ce qui DISPARAÎT d'une case.
    ② CONTEXTE D'APPEL — `retraits`.
    ③ ENTRÉE — `case` : le texte de la case.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : un ensemble de textes non vides.
    [rend: 1]
    ⑥ TRAITEMENT — découpe sur SEPARATEURS, bouts ôtés de leurs espaces.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — les cases fonction et epreuve sont des listes « a, b, c » ; une case de texte (libellé) est un ou
      plusieurs éléments.
    ⑨ CE QUI CLOCHE — un texte qui porte une virgule se découpe aussi : changer un libellé est un retrait à déclarer.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return {x for x in SEPARATEURS.split((case or "").strip()) if x}


def retraits(ancien, nouveau):
    """Rend les éléments de `ancien` absents de `nouveau`, triés.
    ① RÔLE — N24 : la propriété « aucun élément d'une case ne disparaît sans être déclaré ».
    ② CONTEXTE D'APPEL — `verser`, pour CHAQUE case versée hors CASES_A_REGLE_PROPRE ; l'épreuve de la réunion 3 bis
      (tests/EPREUVES_DE_LA_REUNION_3_Jeu_03-12-2026.py, U10).
    ③ ENTRÉE — deux textes de case : `ancien`, `nouveau`.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : une liste.
    [rend: 1]
    ⑥ TRAITEMENT — différence d'ensembles.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — VERSER remplaçait les cases fonction et epreuve EN BLOC : une ligne BRANCHÉE passait de 7 épreuves à 1
      avec le code 0 (E3-GLISSEMENT, mesure du superviseur).
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    return sorted(elements(ancien) - elements(nouveau))


def constat_garde(ancien, nouveau):
    """Rend le constat d'une ligne après versement : l'ancien en tête, puis le nouveau — jamais l'un à la place de l'autre.
    ① RÔLE — Q-R2-4 (réunion 2, lot R3A) : rien ne se supprime (R-751 ⑩).
    ② CONTEXTE D'APPEL — `verser`, pour la case `constat` d'une ligne qu'un fragment remplit ; l'épreuve du lot R3A
      (cas R2).
    ③ ENTRÉE — `ancien` : le constat de la grille · `nouveau` : celui du fragment.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — UNE valeur : le texte.
    [rend: 1]
    ⑥ TRAITEMENT — ① ancien vide → le nouveau · ② l'ancien déjà CONTENU dans le nouveau (le fragment l'a recopié,
      comme le lot P ; ou une restauration) → le nouveau · ③ le nouveau déjà contenu dans l'ancien (versement
      refait) → l'ancien · ④ sinon « <ancien> · <nouveau> ».
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — Les réunions M1 et 2 ont remplacé des constats d'origine (exemple réel : E2-1, constat de la grille
      d'avant le lot M, perdu au versement 1c2c7e626).
    ⑨ CE QUI CLOCHE — Le texte ne fait que grandir ; « contenu » est une comparaison de texte exacte, bouts ôtés de
      leurs espaces.
    ⑩ EFFET — —.
    ⑪ TERMINAISON — rend la main.
    [sort: non]"""
    a, n = (ancien or "").strip(), (nouveau or "").strip()
    if not a or a in n:
        return nouveau
    if n in a:
        return ancien
    return "%s · %s" % (a, n)


def verser(racine, fragments, ecrire=True, dire=print):
    """Verse les fragments ; rend le code de sortie.
    ① RÔLE — ① du programme.
    ② CONTEXTE D'APPEL — `main`.
    ③ ENTRÉE — `racine` : la racine · `fragments` : la liste des fragments · `ecrire`, `dire`.
    ④ CONDITIONS D'ENTRÉE — ④ du programme.
    ⑤ SORTIE — UNE valeur : 0 ou 2.
    [rend: 1]
    ⑥ TRAITEMENT — ⑥ du programme.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — ⑨ du programme.
    ⑩ EFFET — écrit la grille (si `ecrire` et rien d'arrêté).
    ⑪ TERMINAISON — rend la main ; lève si la grille ne se lit pas.
    [sort: non]"""
    C, G = _charger("CONTRATS_DES_FICHIERS"), _charger("CONTROLER_LA_GRILLE")
    chemin = os.path.join(racine, C.GRILLE_R505)
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        col = list(lecteur.fieldnames or [])
        lignes = list(lecteur)
    if col != list(C.GRILLE_R505_V2):
        raise ValueError("en-tête de la grille hors du contrat")
    par_id = {l["identifiant"]: l for l in lignes}
    voulu, source, arrets, ignorees, declares = {}, {}, [], set(), {}
    for frag in fragments:
        nom = os.path.basename(frag)
        with open(frag, encoding="utf-8", newline="") as f:
            lec = csv.DictReader(f, delimiter=";")
            cols = list(lec.fieldnames or [])
            rangs = list(lec)
        ignorees |= {"%s:%s" % (nom, c) for c in cols if c not in col and c != COLONNE_DES_RETRAITS}
        for r in rangs:
            ident = r.get("identifiant", "")
            if ident not in par_id:
                arrets.append("%s : identifiant %r inconnu de la grille" % (nom, ident))
                continue
            cases = {c: r[c] for c in cols if c in col and c != "identifiant" and (r.get(c) or "").strip()}
            # N24 : les éléments retirés se DÉCLARENT, un par un, dans la colonne `retraits` du fragment
            declares.setdefault(ident, set()).update(elements(r.get(COLONNE_DES_RETRAITS)))
            if "etat" not in cols:
                e = etat_lu_dans_le_constat(r.get("constat"))
                if not e:
                    arrets.append("%s : %s — état illisible dans le constat" % (nom, ident))
                    continue
                if e != par_id[ident]["etat"]:                # réunion 3 : un état ne change JAMAIS en silence
                    arrets.append("%s : %s — changement d'état NON DÉCLARÉ (grille %s, lu %s dans le constat) : "
                                  "un changement d'état se déclare par la colonne etat" % (
                                      nom, ident, par_id[ident]["etat"], e))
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
    # N24 du superviseur de la réunion 3 — RIEN NE DISPARAÎT D'UNE LIGNE EN SILENCE (R-751 ⑩) : pour chaque case versée
    # (sauf CASES_A_REGLE_PROPRE : `constat` ne fait que s'allonger, `etat` a sa colonne), chaque élément de la grille
    # absent de la case versée est un RETRAIT ; un retrait non nommé dans la colonne `retraits` du fragment ARRÊTE ; un nom déclaré qui n'est
    # retiré d'aucune case de la ligne ARRÊTE aussi (une déclaration fausse ne passe pas).
    dits = []
    for ident in sorted({i for i, _c in voulu}):
        retires = {x for (i, c), v in voulu.items() if i == ident and c not in CASES_A_REGLE_PROPRE
                   for x in retraits(par_id[ident][c], v)}
        for (i, c), v in sorted(voulu.items()):
            if i != ident or c in CASES_A_REGLE_PROPRE:
                continue
            for x in retraits(par_id[ident][c], v):
                if x in declares.get(ident, set()):
                    dits.append("RETRAIT DÉCLARÉ %-26s %s : %s (%s)" % (ident, c, x, source[(i, c)]))
                else:
                    arrets.append("%s : %s — RETRAIT NON DÉCLARÉ dans la case %s : %r (ligne %s) ; un retrait se "
                                  "déclare par la colonne %s du fragment" % (source[(i, c)], ident, c, x,
                                                                             par_id[ident]["etat"], COLONNE_DES_RETRAITS))
        for x in sorted(declares.get(ident, set()) - retires):
            arrets.append("%s — retrait DÉCLARÉ mais absent : %r n'est retiré d'aucune case" % (ident, x))
    for ident in sorted(set(declares) - {i for i, _c in voulu}):
        if declares[ident]:
            arrets.append("%s — retraits déclarés sur une ligne dont aucune case n'est versée : %s" % (
                ident, sorted(declares[ident])))
    if arrets:
        for a in arrets:
            dire("ARRÊT : " + a)
        return 2
    for d in dits:
        dire(d)
    changees = {}
    for (ident, c), v in voulu.items():
        if c == "constat":                                   # lot R3A, Q-R2-4 : l'ancien reste en tête
            v = constat_garde(par_id[ident][c], v)
        if c == "etat" and par_id[ident][c] != v:            # réunion 3 : tout changement d'état se DIT
            dire("ÉTAT CHANGÉ %-26s %s → %s (déclaré par la colonne etat de %s)" % (
                ident, par_id[ident][c], v, source[(ident, c)]))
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
    """La ligne de commande.
    ① RÔLE — ② du programme.
    ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — argv.
    ④ CONDITIONS D'ENTRÉE — —.
    ⑤ SORTIE — le code (⑤ du programme).
    [rend: rien]
    ⑥ TRAITEMENT — options, `verser`.
    ⑦ UNITÉ — —.
    ⑧ POURQUOI — R-734.
    ⑨ CE QUI CLOCHE — —.
    ⑩ EFFET — celui de `verser`.
    ⑪ TERMINAISON — sort.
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
