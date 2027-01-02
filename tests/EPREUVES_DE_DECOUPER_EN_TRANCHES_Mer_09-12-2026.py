#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EPREUVES_DE_DECOUPER_EN_TRANCHES — Mer 09-12-2026 (Paris), lot TRANCHES-GÉNÉRIQUES. Simulation uniquement : aucun
ordre réel.

LE SENS EN TÊTE. Jean-Luc, le 09-12-2026 à 16h59, à propos de l'épreuve LivrerSabots (environ 1 h 30 d'un tenant sur
GitHub) : « tu vas le découper pour passer de 1h30 à 20 minutes… est-ce que tout est carré ? ». Découper n'est
« carré » que si AUCUN sabotage ne se perd et qu'aucun n'est joué deux fois : une tranche oubliée reste verte, et rien
ne le dit. La découpe vit en UN endroit, programmes/DECOUPER_EN_TRANCHES.py ; cette épreuve prouve qu'elle couvre tout,
sans doublon, refuse ce qu'elle doit refuser, et que CHAQUE épreuve qui l'importe est lancée par la table en famille de
tranches dont la réunion, telle que le VRAI programme la montre, est exactement sa liste SABOTAGES.

① RÔLE — Juger la découpe en tranches (le module) et chaque famille d'épreuves qui s'en sert.
② CONTEXTE D'APPEL — À la main avant toute livraison qui touche la découpe, une épreuve découpée ou leur famille dans la
  table (R-731) : python3 -B tests/EPREUVES_DE_DECOUPER_EN_TRANCHES_Mer_09-12-2026.py [<racine>] [--saboter].
  Environ 10 s sans --saboter, une minute avec (machine du Chat, 09-12-2026).
③ ENTRÉE — La racine (défaut : le parent de tests/) : programmes/DECOUPER_EN_TRANCHES.py,
  tests/LANCEMENT_DES_EPREUVES.json, et chaque programme de la table.
④ CONDITIONS D'ENTRÉE — Le module et la table se lisent ; sinon : FAUTE, code 1 (R-734).
⑤ SORTIE — Le code de sortie : 0 si chaque cas est vert et, avec --saboter, si chaque sabotage fait rougir les cas
  qu'il vise ; 1 sinon ; 2 si le texte visé par un sabotage n'est plus unique.
  [rend: rien]
⑥ TRAITEMENT — D1 la fonction `elements_de_la_tranche`, sur des listes de 0, 1, 2, 5, 29 et 78 éléments (29 et 78 :
  les tailles réelles des SABOTAGES de la grille et de LIVRER le 09-12-2026), pour N de 1 à taille + 3 : la réunion
  des N tranches = la liste, chaque élément une fois, ordre gardé dans chaque tranche, tailles égales à un près,
  liste reçue intacte · D2 les refus : K = N, K = -1, N = 0, booléens → TrancheRefusee ; « --tranche » sans ses deux
  mots, avec « x », ou donnée deux fois → TrancheRefusee ; tranche vide → TrancheRefusee par `choisir_la_tranche` ;
  sans l'option → (None, None, arguments intacts) ; avec → les trois mots retirés · D3 les familles : chaque
  programme de la table dont le texte appelle la découpe par rang (MARQUES ; propriété, pas liste de noms) doit être le
  chemin d'une FAMILLE (« tranches » = N ≥ 2, arguments « --tranche {k} {n} » qui se suivent) ; pour chaque k de 0 à
  N-1, le programme est lancé en sous-processus avec les arguments de la table (« {copie} », « {k} », « {n} »
  remplacés comme FABRIQUER_LE_CIRCUIT_PUBLIC le fait) plus « --montrer-la-tranche », doit sortir en 0 et imprimer
  la ligne du module ; la réunion des lignes = les premiers mots des noms de SABOTAGES du programme (lus par l'arbre
  syntaxique, sans l'exécuter), chacun UNE fois ; puis K = N et une tranche vide → code 2. Au moins UNE famille
  doit être trouvée (R-734 : rien d'éprouvé n'est jamais vert) · D4 le dimensionnement : pour chaque famille qui porte
  « dimensionnement » (budget, mise en route, passage des cas, en secondes, mesures datées dans son « pourquoi »),
  S = nombre de lignes de SABOTAGES recompté dans le programme ; il faut « tranches » ≥ N minimum
  = ⌈S ÷ (⌊(budget − mise en route) ÷ passage⌋ − 1)⌉ (demande du relecteur, 09-12-2026, D-C : la table écrivait S = 78
  quand l'épreuve en portait 81) ; au moins une famille dimensionnée (R-734).
  Les familles de la table qui découpent SANS le module sont nommées à l'écran (« HORS MODULE »), sans rougir.
  Avec --saboter : copier le module, la table et les programmes des familles dans un dossier jetable, y remplacer
  UNE fois le texte visé, rejouer les cas, exiger que les cas visés rougissent.
⑦ UNITÉ — Secondes (délai de 120 s par sous-processus).
⑧ POURQUOI — R-731 : une épreuve qui reste verte quand on retire ce qu'elle garde est une décoration. La découpe est le
  seul point où un sabotage peut disparaître sans bruit.
⑨ CE QUI CLOCHE — « --montrer-la-tranche » sort AVANT de jouer : D3 prouve ce que le programme ANNONCE jouer (la
  variable que sa boucle lit), pas que sa boucle joue bien cette liste. · La durée des tranches n'est pas jugée ici
  (l'équilibre est en nombre de sabotages, ⑨ du module). · Les découpes hors module (« HORS MODULE ») ne sont pas
  éprouvées par ce programme.
⑩ EFFET — Lance des programmes en sous-processus (sans rien jouer) ; dossiers jetables.
⑪ TERMINAISON — Sort du programme. Un sous-processus est borné à 120 s.
"""
import ast
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
MODULE = "programmes/DECOUPER_EN_TRANCHES.py"
TABLE = "tests/LANCEMENT_DES_EPREUVES.json"
# Un programme dont le texte porte un de ces appels se sert de la découpe PAR RANG (propriété). Jusqu'au 02-01-2027, la marque était le nom du
# module ; depuis DR-2, l'épreuve d'arrivée des signaux y prend la seule lecture de « --tranche K N » et la ligne de fin, et répartit des
# SIGNAUX par durée, pas des sabotages : tests/EPREUVES_DES_TRANCHES_DE_L_ARRIVEE_Sam_02-01-2027.py l'éprouve.
MARQUES = ("choisir_la_tranche(", "elements_de_la_tranche(")

SABOTAGES = [
    ("SA un élément retiré", MODULE, "    return [x for i, x in enumerate(elements) if i % n == k]",
     "    return [x for i, x in enumerate(elements) if i % n == k and i != 1]", {"D1", "D3"}),
    ("SB un élément doublé", MODULE, "    return [x for i, x in enumerate(elements) if i % n == k]",
     "    return [x for i, x in enumerate(elements) if i % n == k or i == 0]", {"D1", "D3"}),
    ("SC K hors bornes accepté", MODULE, "    if not (_entier(k) and _entier(n)) or n < 1 or not 0 <= k < n:",
     "    if not (_entier(k) and _entier(n)) or n < 1:", {"D2"}),
    ("SD tranche vide jouée", MODULE, "    if not choisis:\n        raise TrancheRefusee",
     "    if False:\n        raise TrancheRefusee", {"D2", "D3"}),
    ("SE option en double acceptée", MODULE, "    if arguments.count(OPTION) > 1:", "    if False:", {"D2"}),
    # SF et SI visent le texte SANS le nombre de tranches (17-12-2026, SC-9) : écrits avec « "tranches": 9 », ils
    # avaient perdu leur ancre quand N est passé à 12 (09-12-2026) et la série --saboter sortait en 2 sans rien éprouver.
    # SF : la clé « tranches » est renommée, l'option --tranche retirée ; SI : « tranches » vaut 1, l'ancienne valeur
    # part sous une clé que personne ne lit. Ni l'un ni l'autre ne dépend de la valeur de N.
    ("SF LivrerSabots redevient d'un tenant", TABLE, '"--saboter",\n    "--tranche",\n    "{k}",\n    "{n}"\n   ],\n   "tranches": ',
     '"--saboter"\n   ],\n   "tranches_retirees_par_sf": ', {"D3"}),
    ("SI LivrerSabots sous-dimensionnée", TABLE, '"--saboter",\n    "--tranche",\n    "{k}",\n    "{n}"\n   ],\n   "tranches": ',
     '"--saboter",\n    "--tranche",\n    "{k}",\n    "{n}"\n   ],\n   "tranches": 1, "tranches_avant_si": ', {"D4"}),
    ("SG LIVRER montre autre chose que la tranche", "tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py",
     "    choisis = de_la_tranche if tranche else", "    choisis = noms_sabotages if tranche else", {"D3"}),
    ("SH la grille montre autre chose que la tranche", "tests/EPREUVES_DE_LA_GRILLE_R505_Ven_27-11-2026.py",
     "        choisis = de_la_tranche\n", "        pass\n", {"D3"}),
]


def charger(chemin):
    """Charge un fichier Python sous un nom neuf.

    ① RÔLE — Lire LE module de la racine jugée (copie sabotée comprise), jamais un module déjà importé.
    ② CONTEXTE D'APPEL — D1, D2.
    ③ ENTRÉE — `chemin` : le fichier.
    ④ CONDITIONS D'ENTRÉE — Il se lit et s'exécute.
    ⑤ SORTIE — UNE valeur : le module.
      [rend: 1]
    ⑥ TRAITEMENT — importlib par le chemin.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Un `import` par nom prendrait le premier trouvé sur sys.path, peut-être pas la copie sabotée.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Exécute le haut du module.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    sp = importlib.util.spec_from_file_location("decoupe_%d" % abs(hash(os.path.abspath(chemin))), chemin)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def noms_des_sabotages(chemin):
    """Rend les premiers mots des noms de SABOTAGES d'un programme, lus par l'arbre syntaxique, dans l'ordre.

    ① RÔLE — Savoir ce que la réunion des tranches doit couvrir, sans exécuter le programme jugé.
    ② CONTEXTE D'APPEL — D3.
    ③ ENTRÉE — `chemin` : le programme (exemple réel : tests/EPREUVES_DE_LIVRER_ET_INSTALLER_Ven_20-11-2026.py, dont
      SABOTAGES est un tuple de tuples, et celui de la grille, une liste).
    ④ CONDITIONS D'ENTRÉE — Une affectation « SABOTAGES = » au niveau du module, liste ou tuple dont chaque élément
      commence par une chaîne ; sinon ValueError (le cas rougit).
    ⑤ SORTIE — UNE valeur : la liste.
      [rend: 1]
    ⑥ TRAITEMENT — ast ; premier mot du premier élément de chaque entrée.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — Une liste recopiée ici divergerait (R-708). Un nom de sabotage écrit par concaténation ne se lit pas
      ainsi : il fait rougir D3 au lieu de passer en silence.
    ⑨ CE QUI CLOCHE — —
    ⑩ EFFET — Lit le fichier.
    ⑪ TERMINAISON — Rend la main, ou lève.
      [sort: non]
    """
    for n in ast.parse(open(chemin, encoding="utf-8").read()).body:
        if isinstance(n, ast.Assign) and any(getattr(t, "id", None) == "SABOTAGES" for t in n.targets):
            return [ast.literal_eval(e.elts[0]).split()[0] for e in n.value.elts]
    raise ValueError("SABOTAGES introuvable dans %s" % chemin)


def les_cas(racine):
    """Joue D1 à D3 sur `racine` ; rend ({nom : (vert, détail)}, liste des familles hors module).

    ① RÔLE — Les cas (⑥ du programme).
    ② CONTEXTE D'APPEL — `main`, sur la racine puis sur chaque copie sabotée.
    ③ ENTRÉE — `racine` : la racine jugée.
    ④ CONDITIONS D'ENTRÉE — —
    ⑤ SORTIE — DEUX valeurs : le dictionnaire des cas ; la liste des codes de familles qui découpent sans le module.
      [rend: 2]
    ⑥ TRAITEMENT — ⑥ du programme ; un cas qui lève est rouge, avec l'exception pour détail.
    ⑦ UNITÉ — —
    ⑧ POURQUOI — ⑧ du programme.
    ⑨ CE QUI CLOCHE — ⑨ du programme.
    ⑩ EFFET — Sous-processus.
    ⑪ TERMINAISON — Rend la main ; un sous-processus est borné à 120 s.
      [sort: non]
    """
    res, hors = {}, []

    def cas(nom, f):
        try:
            res[nom] = f()
        except Exception as ex:   # un cas qui lève est rouge, jamais muet
            res[nom] = (False, "%s : %s" % (type(ex).__name__, ex))

    def d1():
        D = charger(os.path.join(racine, MODULE))
        essais = 0
        for taille in (0, 1, 2, 5, 29, 78):
            liste = ["e%d" % i for i in range(taille)]
            for n in range(1, taille + 4):
                parts = [D.elements_de_la_tranche(liste, k, n) for k in range(n)]
                tout = [x for p in parts for x in p]
                tailles = [len(p) for p in parts]
                ordre = all(p == sorted(p, key=liste.index) for p in parts)
                if (sorted(tout) != sorted(liste) or len(set(tout)) != len(tout) or not ordre
                        or max(tailles) - min(tailles) > 1 or liste != ["e%d" % i for i in range(taille)]):
                    return False, "taille %d, n=%d : %d rendus, tailles %s, ordre %s" % (taille, n, len(tout), tailles, ordre)
                essais += 1
        return True, "%d découpes : réunion exacte, sans doublon, ordre gardé, tailles à un près" % essais

    def d2():
        D = charger(os.path.join(racine, MODULE))
        fautes = []
        for k, n in ((5, 5), (-1, 5), (0, 0), (True, 2), (0, True), ("1", 2)):
            try:
                D.elements_de_la_tranche(list(range(10)), k, n)
                fautes.append("tranche %r/%r acceptée" % (k, n))
            except D.TrancheRefusee:
                pass
        for args in (["--tranche"], ["--tranche", "1"], ["--tranche", "x", "4"], ["--tranche", "1", "4", "--tranche", "2", "4"],
                     ["--tranche", "4", "4"], ["--tranche", "--5", "4"]):
            try:
                D.lire_la_tranche(args)
                fautes.append("%s accepté" % " ".join(args))
            except D.TrancheRefusee:
                pass
        try:
            D.choisir_la_tranche(["r", "--tranche", "9", "10"], list(range(5)))
            fautes.append("tranche vide 9/10 sur 5 acceptée")
        except D.TrancheRefusee:
            pass
        a = ["r", "--saboter"]
        if D.choisir_la_tranche(a, [1, 2]) != (None, None, a):
            fautes.append("sans option : %r" % (D.choisir_la_tranche(a, [1, 2]),))
        r = D.choisir_la_tranche(["r", "--tranche", "1", "3", "--saboter"], list("abcdefg"))
        if r != ((1, 3), ["b", "e"], ["r", "--saboter"]):
            fautes.append("avec option : %r" % (r,))
        return not fautes, "; ".join(fautes) or "refus et lectures conformes"

    def d3():
        table = json.load(open(os.path.join(racine, TABLE), encoding="utf-8"))["epreuves_longues"]
        familles = [(code, e) for code, e in table.items() if isinstance(e, dict) and isinstance(e.get("tranches"), int)]
        chemins = sorted({e["chemin"] for e in table.values() if isinstance(e, dict) and "chemin" in e})
        decoupes = [c for c in chemins if os.path.isfile(os.path.join(racine, c))
                    and any(m in open(os.path.join(racine, c), encoding="utf-8").read() for m in MARQUES)]
        hors.extend(code for code, e in familles if e["chemin"] not in decoupes)
        if not decoupes:
            return False, "aucun programme de la table ne se sert de la découpe : rien d'éprouvé (R-734)"
        sans = [c for c in decoupes if not any(e["chemin"] == c for _code, e in familles)]
        if sans:
            return False, "%s se sert de la découpe mais n'est le chemin d'aucune famille de la table" % ", ".join(sans)
        detail = []
        for code, e in familles:
            c = e["chemin"]
            if c not in decoupes:
                continue
            n, a = e["tranches"], e["arguments"]
            i = a.index("--tranche") if "--tranche" in a else -1
            if n < 2 or i < 0 or a[i:i + 3] != ["--tranche", "{k}", "{n}"]:
                return False, "%s : tranches=%r, arguments %r" % (code, n, a)
            attendus = noms_des_sabotages(os.path.join(racine, c))
            vus = []

            def lancer(k, m):
                args = [racine if x == "{copie}" else str(k) if x == "{k}" else str(m) if x == "{n}" else x for x in a]
                return subprocess.run([sys.executable, "-B", os.path.join(racine, c)] + args + ["--montrer-la-tranche"],
                                      capture_output=True, text=True, timeout=120)
            for k in range(n):
                p = lancer(k, n)
                m = re.search(r"(?m)^TRANCHE %d/%d : (\S+)$" % (k, n), p.stdout)
                if p.returncode != 0 or not m:
                    return False, "%s tranche %d/%d : code %d, sortie %r" % (code, k, n, p.returncode, p.stdout[-200:])
                vus += m.group(1).split(",")
            doublons = sorted({x for x in vus if vus.count(x) > 1})
            manquants = [x for x in attendus if x not in vus]
            if doublons or manquants or sorted(vus) != sorted(attendus):
                return False, "%s : %d vus pour %d attendus, doublons=%s, manquants=%s" % (
                    code, len(vus), len(attendus), doublons, manquants)
            for k, m in ((n, n), (len(attendus) + 1, len(attendus) + 2)):
                p = lancer(k, m)
                if p.returncode != 2:
                    return False, "%s tranche %d/%d : code %d (attendu 2)" % (code, k, m, p.returncode)
            detail.append("%s : %d tranches, %d sabotages, chacun une fois" % (code, n, len(attendus)))
        return True, " · ".join(detail)

    def d4():
        # le dimensionnement (D-C du relecteur, 09-12-2026) : N se calcule, il ne se recopie pas (R-728)
        table = json.load(open(os.path.join(racine, TABLE), encoding="utf-8"))["epreuves_longues"]
        vus = []
        for code, e in table.items():
            dim = e.get("dimensionnement") if isinstance(e, dict) else None
            if dim is None:
                continue
            n = e.get("tranches")
            s_ = len(noms_des_sabotages(os.path.join(racine, e["chemin"])))
            b, m, p = dim["budget_secondes"], dim["mise_en_route_secondes"], dim["passage_des_cas_secondes"]
            par_tranche = int((b - m) // p) - 1          # sabotages qu'une tranche peut jouer dans le budget
            if par_tranche < 1:
                return False, "%s : budget %s s trop court pour un sabotage" % (code, b)
            n_min = -(-s_ // par_tranche)
            duree = m + (1 + -(-s_ // n)) * p
            if n < n_min:
                return False, "%s : %d tranches pour %d sabotages → %.0f s par tranche > %s s ; il en faut %d" % (
                    code, n, s_, duree, b, n_min)
            vus.append("%s : S=%d, N=%d (minimum %d), %.0f s par tranche ≤ %s s" % (code, s_, n, n_min, duree, b))
        if not vus:
            return False, "aucune famille ne porte « dimensionnement » : rien d'éprouvé (R-734)"
        return True, " · ".join(vus)

    for nom, f in (("D1", d1), ("D2", d2), ("D3", d3), ("D4", d4)):
        cas(nom, f)
    return res, hors


def main():
    """Joue les cas, puis les sabotages ; sort avec le code.

    ① RÔLE — Le point d'entrée.
    ② CONTEXTE D'APPEL — La ligne de commande (② du programme).
    ③ ENTRÉE — sys.argv : `<racine>`, `--saboter`.
    ④ CONDITIONS D'ENTRÉE — ④ du programme.
    ⑤ SORTIE — Rien n'est rendu : le programme sort, avec le code dit au ⑤ du programme.
      [rend: rien]
    ⑥ TRAITEMENT — ⑥ du programme. La copie sabotée porte le module, la table, et TOUT le dossier tests/ et programmes/
      dont les épreuves découpées ont besoin pour démarrer jusqu'à « --montrer-la-tranche » (elles sortent avant de
      lire autre chose).
    ⑦ UNITÉ — —
    ⑧ POURQUOI — R-731.
    ⑨ CE QUI CLOCHE — Un sabotage qui fait rougir PLUS que les cas visés est accepté.
    ⑩ EFFET — Écran ; dossiers jetables.
    ⑪ TERMINAISON — Sort du programme.
      [sort: oui]
    """
    args = sys.argv[1:]
    saboter = "--saboter" in args
    pos = [a for a in args if a != "--saboter"]
    if len(pos) > 1 or [a for a in args if a.startswith("--") and a != "--saboter"]:
        print("FAUTE : arguments inconnus %s — rien n'est éprouvé" % args)
        sys.exit(2)
    racine = os.path.abspath(pos[0] if pos else os.path.dirname(ICI))
    for f in (MODULE, TABLE):
        if not os.path.isfile(os.path.join(racine, f)):
            print("FAUTE : %s ne se lit pas — rien n'est éprouvé" % f)
            sys.exit(1)
    res, hors = les_cas(racine)
    for n, (ok, r) in res.items():
        print("%s %s — %s" % ("VERT " if ok else "ROUGE", n, r))
    print("HORS MODULE (familles de la table qui découpent sans DECOUPER_EN_TRANCHES, non éprouvées ici) : %s"
          % (", ".join(hors) or "aucune"))
    rouges = [n for n, (ok, _r) in res.items() if not ok]
    print("%d/%d cas verts" % (len(res) - len(rouges), len(res)))
    if rouges:
        sys.exit(1)
    if not saboter:
        sys.exit(0)
    fautes = 0
    for nom, fichier, ancien, neuf, vises in SABOTAGES:
        d = tempfile.mkdtemp(prefix="sabotage_decoupe_")
        try:
            for sous in ("programmes", "tests"):
                shutil.copytree(os.path.join(racine, sous), os.path.join(d, sous),
                                ignore=shutil.ignore_patterns("__pycache__", "*.csv", "*.gz"))
            cible = os.path.join(d, fichier)
            src = open(cible, encoding="utf-8").read()
            if src.count(ancien) != 1:
                print("SABOTAGE %s : le texte visé n'est plus unique (%d)" % (nom, src.count(ancien)))
                sys.exit(2)
            open(cible, "w", encoding="utf-8").write(src.replace(ancien, neuf, 1))
            r, _h = les_cas(d)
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
