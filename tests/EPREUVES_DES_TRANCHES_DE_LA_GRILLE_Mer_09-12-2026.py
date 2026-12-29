#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DES_TRANCHES_DE_LA_GRILLE — Mer 09-12-2026 (Paris), lot TRANCHES-GRILLE. Simulation uniquement : aucun ordre
réel.

LE SENS EN TÊTE. L'épreuve longue « GrilleR505Sabot » (tests/LANCEMENT_DES_EPREUVES.json) durait environ 2 h 40 d'un
tenant sur GitHub ; elle est désormais une FAMILLE de tranches jouées en parallèle (« --tranche K N » de
tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py). Découper n'a de valeur que si AUCUN sabotage ne se perd : cette
épreuve prouve que l'union des tranches, telles que la table les lance, est exactement la liste SABOTAGES, sans
doublon — et, avec --saboter, qu'elle rougit quand on sabote la répartition.

① RÔLE — Juger la répartition des sabotages de l'épreuve de la grille entre les tranches de la famille.
② CONTEXTE D'APPEL — À la main avant toute livraison qui touche la répartition ou la famille (R-731) :
  python3 -B tests/EPREUVES_DES_TRANCHES_DE_LA_GRILLE_Mer_09-12-2026.py [<racine>] [--saboter].
③ ENTRÉE — La racine (défaut : le parent de tests/) : tests/LANCEMENT_DES_EPREUVES.json,
  tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py et programmes/DECOUPER_EN_TRANCHES.py (la découpe, que la grille
  importe depuis le lot TRANCHES-GÉNÉRIQUES du 09-12-2026 ; les sabotages S1, S2 et S4 la visent).
④ CONDITIONS D'ENTRÉE — Les trois fichiers se lisent ; sinon : FAUTE, code 1 (R-734).
⑤ SORTIE — Le code de sortie : 0 si chaque cas est vert et, avec --saboter, si chaque sabotage fait rougir ; 1 sinon ;
  2 si un sabotage ne s'applique plus.
  [rend: rien]
⑥ TRAITEMENT — T1 la famille « GrilleR505Sabot » existe dans la table, porte « tranches » = N ≥ 2, et ses arguments
  « --saboter --tranche {k} {n} » · T2 pour chaque k de 0 à N-1, le VRAI programme, lancé en sous-processus avec les
  arguments de la table (k et N remplacés comme le fait FABRIQUER_LE_CIRCUIT_PUBLIC.tranches_du_circuit) plus
  « --montrer-la-tranche », imprime sa ligne « TRANCHE k/N : … » (ce que sa boucle jouera) et sort en 0 ;
  l'union de ces lignes = les premiers mots des noms de SABOTAGES, chacun UNE fois (lus par l'arbre syntaxique
  du programme, sans l'exécuter) · T3 la fonction `sabotages_de_la_tranche`, de N = 1 à len(SABOTAGES) + 2, couvre une liste fictive sans doublon et
  équilibre à un près · T4 une tranche hors bornes (k = N, k = -1, N = 0) lève ValueError dans la fonction, et
  le programme refuse k = N en code 2.
  Avec --saboter : copier les trois fichiers dans un dossier jetable, y remplacer UNE fois le texte visé, rejouer les
  cas, exiger que les cas visés rougissent.
⑦ UNITÉ — —
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle garde est une décoration ; la répartition
  est le seul point où un sabotage peut disparaître sans bruit (une tranche oubliée reste verte).
⑨ CE QUI CLOCHE — Le mode « --montrer-la-tranche » sort AVANT de jouer : T2 prouve la sélection, pas que la boucle
  des sabotages joue bien `choisis` (la boucle est inchangée : `choisis or SABOTAGES`).
⑩ EFFET — Lance le programme de la grille en sous-processus (sans rien jouer) ; dossiers jetables.
⑪ TERMINAISON — Sort du programme.
"""
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
TABLE = "tests/LANCEMENT_DES_EPREUVES.json"
GRILLE = "tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py"
FAMILLE = "GrilleR505Sabot"
# La découpe vit dans ce module depuis le lot TRANCHES-GÉNÉRIQUES (09-12-2026) : la grille le charge par son chemin, à
# côté d'elle (ICI/../programmes) ; il est copié et sabotable comme les deux autres fichiers.
DECOUPE = "programmes/DECOUPER_EN_TRANCHES.py"

SABOTAGES = [
    ("S1 une tranche oubliée", "    return [x for i, x in enumerate(elements) if i % n == k]",
     "    return [x for i, x in enumerate(elements) if i % n == k and k != n - 1]", DECOUPE, {"T2", "T3"}),
    ("S2 un doublon", "    return [x for i, x in enumerate(elements) if i % n == k]",
     "    return [x for i, x in enumerate(elements) if i % n == k or i == 0]", DECOUPE, {"T2", "T3"}),
    ("S3 la tranche ignorée par main", "        choisis = de_la_tranche", "        pass", GRILLE, {"T2"}),
    ("S4 bornes non gardées", "    if not (_entier(k) and _entier(n)) or n < 1 or not 0 <= k < n:",
     "    if not (_entier(k) and _entier(n)) or n < 1:", DECOUPE, {"T4"}),
    # S5 vise la ligne de la GRILLE par son option propre « --loi-en-attente », sans le nombre de tranches (28-12-2026) :
    # une seconde famille de 6 tranches, dans la même table depuis le 12-12-2026, rendait l'ancien texte double.
    ("S5 la famille redevient une épreuve d'un tenant",
     '"--loi-en-attente", "--saboter", "--tranche", "{k}", "{n}"], "tranches": ',
     '"--loi-en-attente", "--saboter"], "tranches_retirees_par_s5": ',
     TABLE, {"T1", "T2"}),
]


def noms_des_sabotages(chemin):
    """Rend les premiers mots des noms de SABOTAGES du programme de la grille, lus par l'arbre syntaxique.

    ① RÔLE — Savoir ce que l'union des tranches doit couvrir, sans exécuter le programme jugé. ② CONTEXTE D'APPEL —
    `les_cas`. ③ ENTRÉE — le chemin du programme. ④ CONDITIONS D'ENTRÉE — il se lit et porte « SABOTAGES = [ … ] ».
    ⑤ SORTIE — UNE valeur : la liste, dans l'ordre. [rend: 1] ⑥ TRAITEMENT — ast, premier élément de chaque tuple.
    ⑦ UNITÉ — —. ⑧ POURQUOI — une liste recopiée ici divergerait (R-708). ⑨ CE QUI CLOCHE — —. ⑩ EFFET — lit.
    ⑪ TERMINAISON — rend la main ou lève. [sort: non]"""
    arbre = ast.parse(open(chemin, encoding="utf-8").read())
    for n in arbre.body:
        if isinstance(n, ast.Assign) and any(getattr(t, "id", None) == "SABOTAGES" for t in n.targets):
            return [ast.literal_eval(e.elts[0]).split()[0] for e in n.value.elts]
    raise ValueError("SABOTAGES introuvable dans %s" % chemin)


def charger(chemin):
    """Charge le programme de la grille sous un nom neuf. ① RÔLE — lire SA fonction de répartition (copie sabotée
    comprise). ② CONTEXTE D'APPEL — T3, T4. ③ ENTRÉE — le chemin. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur :
    le module. [rend: 1] ⑥ TRAITEMENT — importlib ; son `main` ne tourne pas (garde « __main__ »). ⑦ UNITÉ — —.
    ⑧ POURQUOI — rester dans la copie jugée. ⑨ CE QUI CLOCHE — —. ⑩ EFFET — exécute le haut du module.
    ⑪ TERMINAISON — rend la main ou lève. [sort: non]"""
    import importlib.util
    sp = importlib.util.spec_from_file_location("grille_%d" % abs(hash(chemin)), chemin)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def les_cas(racine):
    """Joue T1 à T4 sur `racine` ; rend {nom : (vert, détail)}.

    ① RÔLE — Les cas (⑥ du programme). ② CONTEXTE D'APPEL — `main`, sur la racine puis sur chaque copie sabotée.
    ③ ENTRÉE — la racine. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — UNE valeur : le dict. [rend: 1] ⑥ TRAITEMENT — ⑥ du
    programme ; une exception dans un cas le rend rouge. ⑦ UNITÉ — —. ⑧ POURQUOI — ⑧ du programme. ⑨ CE QUI CLOCHE — ⑨
    du programme. ⑩ EFFET — sous-processus. ⑪ TERMINAISON — rend la main ; un sous-processus est borné à 120 s.
    [sort: non]"""
    res = {}
    grille = os.path.join(racine, GRILLE)

    def cas(nom, f):
        try:
            res[nom] = f()
        except Exception as ex:   # un cas qui lève est rouge, jamais muet
            res[nom] = (False, "%s : %s" % (type(ex).__name__, ex))

    def famille():
        e = json.load(open(os.path.join(racine, TABLE), encoding="utf-8"))["epreuves_longues"].get(FAMILLE)
        if not isinstance(e, dict) or e.get("chemin") != GRILLE:
            raise ValueError("famille %s absente ou sur un autre chemin" % FAMILLE)
        return e

    def t1():
        e = famille()
        n, a = e.get("tranches"), e.get("arguments")
        ok = (isinstance(n, int) and not isinstance(n, bool) and n >= 2
              and a[-4:] == ["--saboter", "--tranche", "{k}", "{n}"])
        return ok, "tranches=%r arguments=%r" % (n, a)

    def t2():
        e = famille()
        n = e["tranches"]
        attendus = noms_des_sabotages(grille)
        vus = []
        for k in range(n):
            args = [racine if x == "{copie}" else str(k) if x == "{k}" else str(n) if x == "{n}" else x
                    for x in e["arguments"]]
            p = subprocess.run([sys.executable, "-B", grille] + args + ["--montrer-la-tranche"],
                               capture_output=True, text=True, timeout=120)
            m = re.search(r"(?m)^TRANCHE %d/%d : (\S+)$" % (k, n), p.stdout)
            if p.returncode != 0 or not m:
                return False, "tranche %d/%d : code %d, sortie %r" % (k, n, p.returncode, p.stdout[-200:])
            vus += m.group(1).split(",")
        doublons = sorted({x for x in vus if vus.count(x) > 1})
        manquants = [x for x in attendus if x not in vus]
        ok = not doublons and not manquants and sorted(vus) == sorted(attendus)
        return ok, "%d tranches, %d sabotages vus pour %d attendus, doublons=%s, manquants=%s" % (
            n, len(vus), len(attendus), doublons, manquants)

    def t3():
        g = charger(grille)
        liste = list(range(len(g.SABOTAGES)))
        for n in range(1, len(liste) + 3):
            parts = [g.sabotages_de_la_tranche(liste, k, n) for k in range(n)]
            tout = [x for p in parts for x in p]
            tailles = [len(p) for p in parts]
            if sorted(tout) != liste or max(tailles) - min(tailles) > 1:
                return False, "n=%d : %d éléments rendus pour %d, tailles %s" % (n, len(tout), len(liste), tailles)
        return True, "n de 1 à %d : couverture exacte, écart de taille ≤ 1" % (len(liste) + 2)

    def t4():
        n = famille()["tranches"]
        g = charger(grille)
        for k, m in ((n, n), (-1, n), (0, 0)):
            try:
                g.sabotages_de_la_tranche(list(range(3 * n)), k, m)
                return False, "tranche %d/%d acceptée par la fonction" % (k, m)
            except ValueError:
                pass
        p = subprocess.run([sys.executable, "-B", grille, racine, "--saboter", "--tranche", str(n), str(n),
                            "--montrer-la-tranche"], capture_output=True, text=True, timeout=120)
        return p.returncode == 2, "k=N=%d : code %d" % (n, p.returncode)

    for nom, f in (("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4)):
        cas(nom, f)
    return res


def main():
    """Joue les cas, puis les sabotages. ① RÔLE — le point d'entrée. ② CONTEXTE D'APPEL — la ligne de commande.
    ③ ENTRÉE — sys.argv : `<racine>`, `--saboter`. ④ CONDITIONS D'ENTRÉE — —. ⑤ SORTIE — le code de sortie (⑤ du
    programme). [rend: rien] ⑥ TRAITEMENT — ⑥ du programme. ⑦ UNITÉ — —. ⑧ POURQUOI — R-731. ⑨ CE QUI CLOCHE — un
    sabotage qui rougit PLUS que les cas visés est accepté. ⑩ EFFET — écran, dossiers jetables. ⑪ TERMINAISON — sort.
    [sort: oui]"""
    args = sys.argv[1:]
    saboter = "--saboter" in args
    pos = [a for a in args if a != "--saboter"]
    racine = os.path.abspath(pos[0] if pos else os.path.dirname(ICI))
    for f in (TABLE, GRILLE, DECOUPE):
        if not os.path.isfile(os.path.join(racine, f)):
            print("FAUTE : %s ne se lit pas — rien n'est éprouvé" % f)
            sys.exit(1)
    res = les_cas(racine)
    for n, (ok, r) in res.items():
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", n, r))
    rouges = [n for n, (ok, _r) in res.items() if not ok]
    print("%d/%d cas verts" % (len(res) - len(rouges), len(res)))
    if rouges:
        sys.exit(1)
    if not saboter:
        sys.exit(0)
    fautes = 0
    for nom, ancien, neuf, fichier, vises in SABOTAGES:
        d = tempfile.mkdtemp(prefix="sabotage_tranches_")
        try:
            os.makedirs(os.path.join(d, "tests"))
            os.makedirs(os.path.join(d, "programmes"))
            for f in (TABLE, GRILLE, DECOUPE):
                shutil.copy(os.path.join(racine, f), os.path.join(d, f))
            cible = os.path.join(d, fichier)
            src = open(cible, encoding="utf-8").read()
            if src.count(ancien) != 1:
                print("SABOTAGE %s : le texte visé n'est plus unique (%d)" % (nom, src.count(ancien)))
                sys.exit(2)
            open(cible, "w", encoding="utf-8").write(src.replace(ancien, neuf, 1))
            r = les_cas(d)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        rg = {n for n, (ok, _x) in r.items() if not ok}
        bon = vises <= rg
        fautes += not bon
        print("%s %s — rouges : %s (visés : %s)" % ("SABOTAGE MORD " if bon else "SABOTAGE MUET ", nom,
                                                    ",".join(sorted(rg)) or "aucun", ",".join(sorted(vises))))
    print("%d/%d sabotages mordent" % (len(SABOTAGES) - fautes, len(SABOTAGES)))
    sys.exit(1 if fautes else 0)


if __name__ == "__main__":
    main()
